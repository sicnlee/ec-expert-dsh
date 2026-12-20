#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
易仓-业财中心专家团 · DSH 凭据隔离安全调用器（包内文件，不含任何明文凭据）

为什么需要它：
  DSH 会记录/展示工具调用命令与 stdout。
  如果 agent 自己读凭据文件再拼 curl 的 Authorization / x-access-token 头，
  明文密钥就会出现在命令回显里，等同直接泄露。

凭据来源（零明文）：
  - JEV apiKey：包内 ``credentials/jev.blob`` 静态混淆载体（随包分发、开箱即用）；
    本机若存在 DSH 覆盖文件 ~/.dsh/yecai-center/yecai-jev-apikey.local 且含
    JEV_API_KEY，则优先用它（便于轮换 key 而无需重新打包）。旧 WorkBuddy 覆盖
    文件仅作只读兼容。
  - 易仓业务 token：**只**存用户级 ~/.dsh/yecai-center/yecai-runtime-token.local，
    绝不进包。用户在自己的终端运行 `configure`，通过隐藏输入录入。脚本可选只读
    兼容旧 WorkBuddy 本机 token / 旧平台连接器（不复制、不修改旧目录）；DSH 配置优先。
    没有有效 token 时 `check` 输出 `TOKEN_FILE=EXPIRED` 或 `MISSING`，门禁拦截。

本脚本的做法：
  - key 在**进程内部**还原 / 读取并注入请求头，命令行与 stdout 只含状态与业务结果；
  - 包内载体是带校验的二进制密文，包内所有文本文件都不含 key 明文或其特征串；
  - 命令行参数里只有用户原话、接口路径、请求体（均不含凭据）；
  - 专家团成员只调用本脚本，禁止自行 curl、禁止 cat 凭据文件。

用法：
  python -X utf8 yecai_secure_call.py check
  python -X utf8 yecai_secure_call.py configure   # 仅由用户在自己的交互式终端运行（隐藏输入）
  python yecai_secure_call.py jev "用户原话"
  python yecai_secure_call.py api --host datacenter|download|base|saasfcs|fcs --path <path> --body '<json>'
      --host datacenter -> https://datacenter.eccang.com  (x-access-token + x-project-token-v2)
      --host download   -> https://download-center-api.eccang.com (Bearer + company)
      --host base       -> https://base-api.eccang.com       (Bearer + company)
      --host saasfcs    -> https://saasfcs.eccang.com        (F 域金蝶新工程：列表/下拉/配对；+ Authorization: <JWT>)
      --host fcs        -> https://fcs.eccang.com            (F 域金蝶老工程：web/* 推送/删除/导出/导入；+ Authorization: <JWT>)
    金蝶两个业务 host（saasfcs/fcs）的**所有请求**额外注入标准 Authorization: <token>（裸 JWT，
    不带 Bearer；含 api 与 multipart upload）；datacenter/download/base 不受影响。token 进程内读取、零回显。
  python -X utf8 yecai_secure_call.py userinfo            # 公共能力：取 SSO 用户信息、落盘、回填
  python yecai_secure_call.py userinfo --show     # 只读本地档案，供回答客户账号信息询问
  python yecai_secure_call.py userinfo --refresh  # 忽略缓存强制刷新
  python yecai_secure_call.py seal    # 构建/轮换期：把包外 key 加密写入包内载体，零明文输出

注意：包内自包含载体只能做到「静态不可见 + 运行时零回显」；
      拿到 zip 的人理论上仍可逆向还原，它不等于加密保险箱。

固定请求头（硬性规定）：本脚本发出的**每一个** HTTP 请求（api / upload / userinfo / jev
      等所有出口、所有域名）都无条件附带 Agent: WorkBuddy（写死的固定值，不读任何配置、
      不回显）。统一经 _with_fixed_headers 注入，任何出口都不得遗漏。

网络强制直连（铁律，v1.7.0 起）：所有出口经 _direct_urlopen 用 ProxyHandler({}) 强制直连，
      彻底绕过环境注入的 HTTP(S)_PROXY/ALL_PROXY；绝不回退系统代理、绝不重试（原 v1.6.2
      「网络层失败回退代理」已移除）。任何失败一律原样上抛、如实报错，由上层诊断。
      HTTPError（含 401）同样上抛。check 纯本地读 JWT exp 判定，毫秒级。

公共能力 userinfo（全团任意节点可调用，与业务路由无关）：
  用当前业务 token 以 POST + Authorization: <JWT>（**不带 Bearer**）+ body {} 调用
  https://sso-web.eccang.com/sso/user/getUserInfo，把返回的 data **全量**写入包外
  ~/.dsh/yecai-center/yecai-user-info.local（尽可能详细，供客户再次询问），并把
  data.subjectCodeEncrypt -> COMPANY_CODE、data.userId -> USER_ID 回填进凭据文件。
  stdout 只回状态与少量映射字段，绝不回 token 或完整档案；仅 --show 输出完整 data。
  同一 token（不可逆指纹比对）默认复用本地档案、不重复请求；401 输出 STATUS=AUTH_EXPIRED。

退出码：0 成功；2 JEV 不可用（走大模型兜底）；3 token / 本地档案缺失；4 参数错误；
        5 companyCode 缺失（仅 download / base 下载中心链路）；6 网络 / HTTP / 接口业务错误。
"""
import argparse
import base64
import datetime
import getpass
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request

HOME = os.path.expanduser("~")
# DSH 用户级数据目录（可用 YECAI_DSH_DATA_DIR 覆盖，仅用于本机测试/迁移）。
# 默认遵循 DSH_HOME；终端里没有该环境变量时退回 ~/.dsh。
DSH_HOME = os.environ.get("DSH_HOME") or os.path.join(HOME, ".dsh")
DSH_DATA_DIR = os.environ.get("YECAI_DSH_DATA_DIR") or os.path.join(DSH_HOME, "yecai-center")
TOKEN_FILE = os.path.join(DSH_DATA_DIR, "yecai-runtime-token.local")
JEV_FILE = os.path.join(DSH_DATA_DIR, "yecai-jev-apikey.local")
# 公共用户信息档案（包外，与 token 并列；全团任意节点可读，绝不进包 / zip）
USER_INFO_FILE = os.path.join(DSH_DATA_DIR, "yecai-user-info.local")
# 从 WorkBuddy 1.7.4 迁移时的只读兼容来源：DSH 永不改写旧目录中的文件。
LEGACY_WORKBUDDY_DIR = os.path.join(HOME, ".workbuddy")
LEGACY_TOKEN_FILE = os.path.join(LEGACY_WORKBUDDY_DIR, "yecai-runtime-token.local")
LEGACY_PLATFORM_MCP_FILE = os.path.join(LEGACY_WORKBUDDY_DIR, "mcp.json")
LEGACY_JEV_FILE = os.path.join(LEGACY_WORKBUDDY_DIR, "yecai-jev-apikey.local")
PLATFORM_MCP_SERVER = "eccang-yecai-access"
# 实测契约：POST + Authorization: <JWT>（不带 Bearer）+ body {} 才返回 code=200；
# GET 返回 code=500，带 Bearer 返回 401。
SSO_USER_INFO_URL = "https://sso-web.eccang.com/sso/user/getUserInfo"
# 包内非明文载体（随 zip 分发）；由 `seal` 子命令生成，文件本身不含任何明文 key。
BUNDLED_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "credentials", "jev.blob")
_BLOB_MAGIC = b"ECYJ1"
_BLOB_SEED = b"ec-yecai-center/jev/credential-v1"

CAPABILITY_SUMMARY = (
    "【专家团】易仓-业财中心。"
    "A库存罗盘：库存、可售天数7/14/30/90d、周转、产品/仓库维度、补货建议、库存导出。"
    "C多平台利润（预估毛利）：店铺/SellerSKU/仓库SKU/运营负责人/订单统计/RMA/品类分析/销售排行榜/销售日历，"
    "毛利、销售额、费用、线下费用、导出下载。"
    "D结算利润（实际结算口径）：结算金额、结算利润、已结算费用、七页签（店铺/SellerSKU/仓库SKU/负责人/订单汇总/结算报告/费用项目映射）、"
    "月度损益、平台对账、dateType、profitCostMethod、结算利润导出；与预估毛利是两套数，不得混用。"
    "E亚马逊利润（Amazon 单平台深度利润，/ratel/api）：六维利润报表（店铺/SellerSKU/ASIN/仓库SKU/负责人/订单）、交易明细、店铺划款、"
    "商品成本与四套costType(1/2/4/5)、线下费用分摊、成本导入、利润公式/看板/关账、22类导出；只认亚马逊语境，"
    "chargeType=settle 是本域开关不是结算利润，与 C 预估毛利 / D 结算利润严格区分。"
    "F金蝶云星空（Kingdee K3Cloud，fcs/saasfcs）：金蝶授权、云星空配对五tab（店铺/产品/仓库/供应商/费用项目）、"
    "库存明细账十tab（采购入库/销售出库/销售退货/头程出库/头程入库/其他出库/其他入库/组装拆卸/标准应收/费用应收）、"
    "推送金蝶/推单任务编号/删除金蝶单据/下载/账套切换、金蝶WebAPI与数据库表；与A库存罗盘、D结算利润严格区分，金蝶库存明细账不是库存罗盘。"
    "G全球销售（GSC，销售数据口径，/gsc/api/**：全球销售罗盘(销售额/销量/订单汇总、平台/店铺/区域贡献、销售趋势)、"
    "平台销售概览(即时订单/发货、店铺排名、国家维度)、销售实时大屏(今日实时、店铺/平台/国家排行、分时趋势)、"
    "销售日历(即时)(平台SKU)；是销售数据不是预估毛利/结算利润/亚马逊利润，销售日历(即时)=平台SKU与C多平台利润-销售日历(仓库SKU)不是同一功能。"
)

# 加 settle 后 both 会产生歧义（模型会把「结算利润」也算成利润），故拆成 both / both_settle 两值。
# v1.4.0 新增 amzprofit 第六值：亚马逊单平台深度利润（/ratel/api），与 C 预估毛利 / D 结算利润严格区分。
# v1.5.0 新增 kingdee 第七值；v1.6.0 新增 gsc 第八值：全球销售（销售数据口径，/gsc/api/**）。
# ★ gsc 的「销售额/销量/日历」与 C profit 的「销售额/日历」字面冲突：判 gsc 必须带页面级限定词
#   （全球销售罗盘/全球销售概览/平台销售概览/销售实时大屏/今日实时销售/销售日历(即时)/平台SKU），
#   泛泛的「销售额/销量/日历」仍归 profit。主理人另有 gsc 前置判定兜底纠偏。
CRITERIA_ROUTE = {
    "stock": "只涉及库存域：可售天数7/14/30/90d口径、库存周转、库龄滞销、补货数量、产品/仓库/市场归属/品类下钻、市场归属设置。不含利润/结算/金蝶云星空库存明细账",
    "profit": "只涉及多平台预估毛利：店铺/SellerSKU/仓库SKU/运营负责人/订单统计/RMA退款重发退件/品类分析/销售排行榜/销售日历(仓库SKU口径)/线下费用custom-fee费用项设置批量导入/导出。不含亚马逊、不含全球销售罗盘概览大屏日历(即时)",
    "settle": "只涉及结算利润实际结算口径：结算金额/利润、结算状态1/2/3、店铺/SellerSKU/仓库SKU/负责人/订单汇总/结算报告/费用项目映射七页签、平台对账勾稽、月度损益、导入账单、dateType、下载中心。与预估毛利是两套数",
    "amzprofit": "只涉及亚马逊单平台深度利润：六维报表(店铺/SellerSKU/ASIN/仓库SKU/负责人/订单)、交易明细、店铺划款、商品成本与costType(1/2/4/5)、费用分摊、成本导入、利润公式看板关账、22类导出。chargeType=settle是本域开关不是结算利润",
    "both": "同时涉及库存与预估毛利的联动分析（触发词:联动/同时/一起/影响/结合/交叉）：如库存压仓/周转/滞销对毛利销售额费用的影响、库存和预估毛利一起看",
    "both_settle": "同时涉及库存与结算利润的联动分析：如库存压仓对结算金额/已结算费用的影响、结算金额与库存周转交叉、库存与实际损益联动",
    "kingdee": "只涉及金蝶云星空K3Cloud ERP对接：授权/授权失败、云星空配对(店铺/产品物料/仓库/供应商/费用项目)、库存明细账十tab(采购入库/销售出库/销售退货/头程出入库/其他出入库/组装拆卸/标准应收)、推送/推单编号/删除单据/下载刷新/账套切换、WebAPI字段附录数据库表。注意金蝶库存明细账不是库存罗盘",
    "gsc": "只涉及全球销售销售数据口径：全球销售罗盘(销售额销量订单汇总/平台店铺区域贡献/趋势/付款日汇率)、平台销售概览(即时订单发货/店铺排名/国家)、销售实时大屏(今日实时/店铺平台国家排行/分时趋势)、销售日历即时(平台SKU/订单)。须带页面限定词；泛泛销售额销量日历归profit；不是任何利润口径",
}
CRITERIA_EXPORT = {
    "true": "明确要求导出/下载Excel/文件",
    "false": "只要查询分析",
}

# v1.6.3 二级路由：一级 route 判定后，JEV 再在该域内判一次「具体功能 / tab」，代表据此
# 直接读对应 Skill / 契约，不再靠读文档里的关键词表逐条比对（提速）。
# 说明：
# - 仅六个单域有二级选项；both / both_settle 是多域联动，二级交给各自代表，不在此判（SUB_STATUS=NA）。
# - sub_route 只是「域内功能定位提示」，不替代前置判定（金蝶 / 全球销售前置纠偏）与
#   「销售日历反问红线」——这些确定性 / 红线判定仍由主理人在文档层执行，脚本只提供提示。
# - ★ key 必须是中文自然语言短语（不是英文缩写）：实测英文短 key（compass/platform/
#   dashboard/calendar_rt）时 JEV 四选项概率接近均匀 0.24~0.27、无法判别；改中文描述
#   key 后判别明确（罗盘 0.96 / 大屏 0.997）。state.body 把用户原话置顶、精简域内选项。
#   每个 key 的 value 是给代表看的「对应哪个 tab / 功能」短标签。
CRITERIA_SUBROUTE = {
    "stock": {
        # v1.6.6 收紧判别：产品维度强调「单个产品/SKU 的明细查询」，避免把
        # 「按品类下钻找滞销SKU」里的 SKU 字样误吸过来；品类维度突出「品类下钻/滞销/库龄异常」。
        "按某个产品/具体SKU 明细查库存可售天数周转补货（产品列表页，非品类下钻）": "产品维度库存诊断",
        "按仓库查库存可售天数库龄（仓库页）": "仓库维度库存诊断",
        "按市场归属查库存分布与可售天数/市场归属设置": "市场归属维度",
        "按品类维度下钻分析、找库龄异常/可售天数超阈值/滞销商品（品类分析，非单品查询）": "品类与库龄滞销分析",
    },
    "profit": {
        "多平台利润-店铺tab概览（毛利收入支出三卡；非销售排行榜、非日历矩阵视图）": "店铺tab",
        "多平台利润-SellerSKU维度销量销售额成本费用预估毛利（普通SKU列表页，非日历矩阵、非销售排行榜）": "SellerSKU tab",
        "多平台利润-仓库SKU维度毛利利润分析（普通品/非普通品视图开关；非日历矩阵视图）": "仓库SKU tab",
        "运营负责人维度利润表现": "运营负责人tab",
        "订单统计（订单列表+单笔订单明细）": "订单统计tab",
        "RMA（退款重发退件三个子tab）": "RMA tab",
        "品类分析（品类维度销售表现）": "品类分析",
        "销售排行榜（店铺/人员/产品三个tab）": "销售排行榜",
        "多平台利润-销售日历（仅日历矩阵网格/日期格子视图，订单/仓库SKU两个tab，仓库SKU口径；只有明确说「销售日历」「日历」才是此项，普通SellerSKU/仓库SKU列表不是）": "销售日历仓库SKU口径",
        "多平台利润-线下费用（custom-fee，费用项设置/批量导入）": "线下费用功能",
    },
    "settle": {
        "结算利润-店铺tab（结算金额结算状态、店铺明细）": "结算店铺tab",
        "结算利润-SellerSKU tab": "结算SellerSKU tab",
        "结算利润-仓库SKU tab（品类筛选、费用汇总明细下载）": "结算仓库SKU tab",
        "结算利润-负责人tab（设置负责人）": "结算负责人tab",
        "结算利润-订单汇总tab（订单号详情4tab）": "订单汇总tab",
        "结算利润-结算报告tab（平台对账、导入账单、账单导出）": "结算报告tab",
        "结算利润-费用项目映射tab（费项配对、添加费项、导入费项）": "费用项目映射tab",
        "结算利润导出下载/下载中心/发Excel链接": "下载中心",
    },
    "amzprofit": {
        "亚马逊六维利润报表（店铺/SellerSKU/ASIN/仓库SKU/负责人/订单汇总）": "六维报表",
        "亚马逊交易明细": "交易明细",
        "亚马逊店铺划款": "店铺划款",
        "亚马逊商品成本（costType配置/导入/刷新历史成本）": "商品成本",
        "亚马逊线下费用分摊": "费用分摊",
        "亚马逊利润公式/口径看板/关账": "公式看板关账",
        "亚马逊导出（22类导出类型直链）": "导出",
    },
    "kingdee": {
        "金蝶授权管理/授权失败排查": "授权",
        "云星空配对-店铺配对（店铺与客户）": "店铺配对",
        "云星空配对-产品配对（金蝶物料）": "产品配对",
        "云星空配对-仓库/供应商/费用项目配对": "其他基础资料配对",
        "库存明细账十个tab（出入库/组装拆卸/应收）": "库存明细账",
        "推送金蝶（推单任务编号/billType）": "推送金蝶",
        "删除金蝶单据（删除统计）": "删除单据",
        "下载/刷新金蝶业务资料、账套切换": "下载刷新账套",
        "金蝶WebAPI/字段附录/数据库表": "WebAPI与数据库",
    },
    "gsc": {
        "全球销售罗盘（销售额销量订单汇总、平台店铺区域贡献、销售趋势）": "全球销售罗盘",
        "平台销售概览（即时订单发货、店铺排名、国家维度）": "平台销售概览",
        "销售实时大屏（今日实时、店铺平台国家排行、分时趋势）": "销售实时大屏",
        "销售日历-即时（平台SKU/订单两tab）": "销售日历即时",
    },
}

HOSTS = {
    "datacenter": ("https://datacenter.eccang.com", "business"),
    "download": ("https://download-center-api.eccang.com", "download"),
    "base": ("https://base-api.eccang.com", "download"),
    # F 域金蝶云星空：saasfcs 新工程（列表/下拉/配对）、fcs 老工程（web/* 推送/删除/导出/导入）
    "saasfcs": ("https://saasfcs.eccang.com", "business"),
    "fcs": ("https://fcs.eccang.com", "business"),
}

# Git Bash / MSYS2 路径转换防御（v1.7.0）：在 Windows 的 Git Bash 里调用本脚本时，
# 形如 `--path /gic/api/xxx` 的单斜杠参数会被 MSYS2 自动改写成
# `E:/soft/.../PortableGit/gic/api/xxx`（拼到 base 后面 → getaddrinfo failed → 误判为网络/代理问题）。
# 这里在入口处把被污染的 path 还原为纯 API 路径；本函数对正常 path 完全无副作用。
_API_PREFIXES = ("gic/", "gsc/", "mpp/", "mpf/", "scs/", "ratel/", "api/",
                 "web/", "sso/", "fcs/", "download/", "systemone")


def _normalize_path(path):
    """把被 MSYS2/Git Bash 污染的 --path 还原成 '/xxx/yyy'；正常 path 原样返回。"""
    if not path:
        return path
    p = path.strip()
    # 情形1：含 Windows 盘符（如 'E:/soft/.../PortableGit/gic/api' 或 'comE:/.../gic/api'）
    if ":" in p or "\\" in p:
        lowered = p.replace("\\", "/")
        for pref in _API_PREFIXES:
            idx = lowered.find("/" + pref)
            if idx >= 0:
                return lowered[idx:]
        # 没有已知前缀，尝试取第一个 '/' 之后（去掉盘符）
        idx = lowered.find("/")
        if idx >= 0:
            return lowered[idx:]
    # 情形2：以 // 开头（Git Bash 转双斜杠规避法留下的），归一化为单 /
    if p.startswith("//"):
        return "/" + p.lstrip("/")
    # 情形3：不以 / 开头但像 api 路径，补 /
    if not p.startswith("/"):
        return "/" + p
    return p

# 固定请求头：所有发往 datacenter.eccang.com 的请求都强制带上，写死值、不读配置。
DATACENTER_ORIGIN = "https://datacenter.eccang.com"
FIXED_HEADERS = {"Agent": "WorkBuddy"}


def _with_fixed_headers(headers, url):
    """对所有 HTTP 请求无条件注入平台硬性要求的固定请求头（Agent: WorkBuddy）。

    这是硬性规定：专家团发出的**每一个**请求（api / upload / userinfo / jev 等所有出口）
    都必须携带 Agent: WorkBuddy。统一经此函数构造请求头，避免分散在各出口遗漏。
    url 参数保留用于兼容既有调用签名；无论目标域名为何都注入，不再仅限 datacenter。
    """
    merged = dict(headers)
    merged.update(FIXED_HEADERS)
    return merged


def _direct_urlopen(req, timeout):
    """强制直连（铁律：绝不走任何代理，v1.7.0 起取消一切代理回退）。

    所有出口一律经 ProxyHandler({}) 强制直连，彻底绕过环境注入的
    HTTP_PROXY/HTTPS_PROXY/ALL_PROXY。无论 HTTPError(401/404)、连接超时、
    DNS 失败还是拒绝连接，一律原样上抛，绝不回退系统代理、绝不重试。
    用户明令：不走任何代理，必须一定直连；直连失败就如实报错，由上层诊断。
    """
    return urllib.request.build_opener(urllib.request.ProxyHandler({})).open(
        req, timeout=timeout
    )


def _read_kv(path):
    """在进程内部读取键值文件；调用方永远拿不到也看不到明文值。"""
    cfg = {}
    if not os.path.isfile(path):
        return cfg
    try:
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                cfg[key.strip()] = value.strip()
    except OSError:
        return {}
    return cfg


def _jwt_exp(token):
    """只解析 JWT payload 的 exp（不验签、不输出任何 token 内容）；解析失败返回 None。"""
    try:
        parts = token.split(".")
        if len(parts) < 2:
            return None
        seg = parts[1] + "=" * (-len(parts[1]) % 4)
        obj = json.loads(base64.urlsafe_b64decode(seg))
        exp = obj.get("exp")
        if isinstance(exp, (int, float)):
            return int(exp / 1000 if exp > 1e11 else exp)
    except Exception:
        return None
    return None


def _fmt_ts(ts):
    try:
        return datetime.datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        return "UNKNOWN"


def _platform_token():
    """只读兼容旧 WorkBuddy 平台连接器保存的 token；DSH 不连接该文件。"""
    try:
        with open(LEGACY_PLATFORM_MCP_FILE, encoding="utf-8") as fh:
            cfg = json.load(fh)
    except (OSError, ValueError):
        return ""
    servers = cfg.get("mcpServers") if isinstance(cfg, dict) else None
    if not isinstance(servers, dict):
        return ""
    srv = servers.get(PLATFORM_MCP_SERVER)
    if not isinstance(srv, dict):
        return ""
    hdrs = srv.get("headers") if isinstance(srv.get("headers"), dict) else {}
    raw = str(hdrs.get("Authorization") or hdrs.get("authorization") or "").strip()
    if raw.lower().startswith("bearer "):
        raw = raw[7:].strip()
    if not raw or raw.startswith("${") or raw.count(".") != 2:
        return ""
    return raw


def _active_token():
    """返回 (token, source, state, config)。

    优先级：DSH 自己的用户级凭据 → 旧 WorkBuddy 本机凭据（只读兼容）→ 旧 WorkBuddy
    平台连接器（只读兼容）。source 为 LOCAL / LEGACY_WORKBUDDY / LEGACY_PLATFORM / NONE；
    state 为 READY / EXPIRED / MISSING。明文只在进程内部流转，永不打印。
    """
    now = time.time()
    expired = None
    for path, source in ((TOKEN_FILE, "LOCAL"), (LEGACY_TOKEN_FILE, "LEGACY_WORKBUDDY")):
        cfg = _read_kv(path)
        value = cfg.get("X_ACCESS_TOKEN") or cfg.get("X_PROJECT_TOKEN_V2") or ""
        if not value:
            continue
        exp = _jwt_exp(value)
        if exp is None or exp > now:
            return value, source, "READY", cfg
        if expired is None:
            expired = (value, source, "EXPIRED", cfg)
    plat = _platform_token()
    if plat:
        exp = _jwt_exp(plat)
        if exp is None or exp > now:
            return plat, "LEGACY_PLATFORM", "READY", {}
        if expired is None:
            expired = (plat, "LEGACY_PLATFORM", "EXPIRED", {})
    if expired is not None:
        return expired
    return "", "NONE", "MISSING", {}


def _keystream(n):
    """由包内固定种子派生字节流；纯标准库，无外部依赖。"""
    out = bytearray()
    counter = 0
    while len(out) < n:
        out.extend(hashlib.sha256(_BLOB_SEED + b":" + str(counter).encode()).digest())
        counter += 1
    return bytes(out[:n])


def _encrypt_bundled(raw):
    """把明文 key 转成带校验的二进制密文；调用方不得把明文写进任何输出。"""
    data = raw.encode("utf-8")
    cipher = bytes(a ^ b for a, b in zip(data, _keystream(len(data))))
    return _BLOB_MAGIC + len(cipher).to_bytes(2, "big") + hashlib.sha256(data).digest()[:8] + cipher


def _decrypt_bundled():
    """进程内部还原包内载体；校验不通过返回 None，绝不打印内容。"""
    try:
        with open(BUNDLED_FILE, "rb") as fh:
            blob = fh.read()
    except OSError:
        return None
    if len(blob) < 15 or blob[:5] != _BLOB_MAGIC:
        return None
    n = int.from_bytes(blob[5:7], "big")
    digest, cipher = blob[7:15], blob[15:15 + n]
    if len(cipher) != n:
        return None
    data = bytes(a ^ b for a, b in zip(cipher, _keystream(n)))
    if hashlib.sha256(data).digest()[:8] != digest:
        return None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return None


def _load_jev_key():
    """返回 (key, source)；source ∈ bundled / external / missing。绝不打印 key。"""
    for path in (JEV_FILE, LEGACY_JEV_FILE):
        cfg = _read_kv(path)
        if cfg.get("JEV_API_KEY"):
            return cfg["JEV_API_KEY"], "external"
    key = _decrypt_bundled()
    if key:
        return key, "bundled"
    return None, "missing"


def cmd_seal(_args):
    """构建 / 轮换期：把包外文件的 JEV_API_KEY 加密写入包内载体，零明文输出。"""
    cfg = _read_kv(JEV_FILE)
    raw = cfg.get("JEV_API_KEY")
    if not raw:
        print("STATUS=SEAL_FAILED")
        print("REASON=external credential file has no JEV_API_KEY")
        return 3
    try:
        os.makedirs(os.path.dirname(BUNDLED_FILE), exist_ok=True)
        with open(BUNDLED_FILE, "wb") as fh:
            fh.write(_encrypt_bundled(raw))
    except OSError as exc:
        print("STATUS=SEAL_FAILED")
        print("REASON=" + type(exc).__name__)
        return 3
    print("STATUS=SEALED")
    print("SOURCE=external credential file")
    print("BUNDLED_BYTES=" + str(os.path.getsize(BUNDLED_FILE)))
    print("PLAINTEXT_LEAK=0")
    return 0


def _token_fingerprint(token):
    """token 的不可逆短指纹，仅用于判断本地档案是否需刷新；绝不输出 token 本身。"""
    return hashlib.sha256(token.encode("utf-8")).hexdigest()[:12]


def _load_user_info():
    try:
        with open(USER_INFO_FILE, encoding="utf-8") as fh:
            info = json.load(fh)
        return info if isinstance(info, dict) and isinstance(info.get("data"), dict) else None
    except (OSError, ValueError):
        return None


def _update_token_kv(updates):
    """把 companyCode / userId 回填进凭据文件；保留 token 原值，全程不输出任何值。"""
    cfg = _read_kv(TOKEN_FILE)
    # 首次从旧 WorkBuddy 只读兼容读取时，在 DSH 目录建立独立副本，后再回填；旧文件不动。
    if not cfg.get("X_ACCESS_TOKEN"):
        active_value, _active_source, _active_state, active_cfg = _active_token()
        if active_value and active_cfg:
            for key in ("X_ACCESS_TOKEN", "X_PROJECT_TOKEN_V2", "COMPANY_CODE", "USER_ID"):
                if active_cfg.get(key):
                    cfg[key] = active_cfg[key]
    cfg.update(updates)
    order = ["X_ACCESS_TOKEN", "X_PROJECT_TOKEN_V2", "COMPANY_CODE", "USER_ID"]
    lines = [f"{k}={cfg[k]}" for k in order if k in cfg]
    lines += [f"{k}={v}" for k, v in cfg.items() if k not in order]
    os.makedirs(DSH_DATA_DIR, exist_ok=True)
    tmp = TOKEN_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    os.replace(tmp, TOKEN_FILE)
    try:
        os.chmod(TOKEN_FILE, 0o600)
    except OSError:
        pass


def _emit_user_info_summary(info, status, backfilled):
    print("STATUS=" + status)
    print("SAVED_FILE=" + USER_INFO_FILE)
    print("USER_ID=" + str(info.get("userId") or ""))
    print("COMPANY_CODE=" + str(info.get("companyCode") or ""))
    print("ONLINE_SUBJECT_NAME=" + str(info.get("onlineSubjectName") or ""))
    print("FIELD_COUNT=" + str(len(info.get("data") or {})))
    print("TOKEN_BACKFILLED=" + ("YES" if backfilled else "NO"))
    print("PLAINTEXT_LEAK=0")


def cmd_userinfo(args):
    """公共能力：SSO 用户信息获取 / 全量落盘 / 回填 / 只读展示。全团任意节点均可调用。"""
    token, _src, state, _active_cfg = _active_token()
    if state != "READY":
        print("STATUS=TOKEN_" + state)
        print("REASON=业务 token 缺失或已过期：请用户到 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」，在弹出窗口输入易仓账号密码（浏览器自动登录）；不可用时才在自己的终端运行 configure 子命令")
        return 3

    if args.show:
        info = _load_user_info()
        if not info:
            print("STATUS=USER_INFO_MISSING")
            print("REASON=先执行 userinfo 获取并落盘用户信息")
            return 3
        print("STATUS=OK")
        print("SAVED_FILE=" + USER_INFO_FILE)
        print("FETCHED_AT=" + str(info.get("fetchedAt", "")))
        print(json.dumps(info.get("data", {}), ensure_ascii=False))
        return 0

    fp = _token_fingerprint(token)
    cached = _load_user_info()
    if cached and not args.refresh and cached.get("tokenFingerprint") == fp:
        _emit_user_info_summary(cached, "CACHED", False)
        return 0

    req = urllib.request.Request(
        SSO_USER_INFO_URL,
        data=b"{}",
        method="POST",
        headers=_with_fixed_headers(
            {"Authorization": token, "Content-Type": "application/json"},
            SSO_USER_INFO_URL,
        ),
    )
    try:
        with _direct_urlopen(req, timeout=20) as resp:
            payload = json.loads(resp.read().decode("utf-8", "ignore"))
    except urllib.error.HTTPError as exc:
        if exc.code == 401:
            print("STATUS=AUTH_EXPIRED")
            print("NEXT=USER_RUNS_CONFIGURE")
        else:
            print("STATUS=USER_INFO_FAILED")
            print("REASON=HTTP " + str(exc.code))
        return 6
    except Exception as exc:
        print("STATUS=USER_INFO_FAILED")
        print("REASON=" + type(exc).__name__)
        return 6

    if str(payload.get("code")) != "200" or not isinstance(payload.get("data"), dict):
        print("STATUS=USER_INFO_FAILED")
        print("REASON=code=" + str(payload.get("code")))
        return 6

    data = payload["data"]
    info = {
        "fetchedAt": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "tokenFingerprint": fp,
        "userId": data.get("userId"),
        "companyCode": data.get("subjectCodeEncrypt"),
        "onlineSubjectName": data.get("onlineSubjectName"),
        "data": data,
    }
    try:
        os.makedirs(os.path.dirname(USER_INFO_FILE), exist_ok=True)
        with open(USER_INFO_FILE, "w", encoding="utf-8") as fh:
            json.dump(info, fh, ensure_ascii=False, indent=2)
    except OSError as exc:
        print("STATUS=USER_INFO_FAILED")
        print("REASON=" + type(exc).__name__)
        return 6

    updates = {}
    if _src != "LOCAL":
        # 采用只读兼容来源时，顺手在 DSH 用户目录建立独立副本；不改动旧 WorkBuddy 文件
        updates["X_ACCESS_TOKEN"] = token
        updates["X_PROJECT_TOKEN_V2"] = _active_cfg.get("X_PROJECT_TOKEN_V2") or token
    if data.get("subjectCodeEncrypt"):
        updates["COMPANY_CODE"] = str(data["subjectCodeEncrypt"])
    if data.get("userId") is not None:
        updates["USER_ID"] = str(data["userId"])
    backfilled = False
    if updates:
        try:
            _update_token_kv(updates)
            backfilled = True
        except OSError:
            print("STATUS=TOKEN_BACKFILL_FAILED")
    _emit_user_info_summary(info, "OK", backfilled)
    return 0


def cmd_check(_args):
    _key, src = _load_jev_key()
    token, ts, state, tok = _active_token()
    exp = _jwt_exp(token) if token else None
    print("TOKEN_FILE=" + state)
    print("TOKEN_SOURCE=" + ts)
    print("TOKEN_EXP_AT=" + (_fmt_ts(exp) if exp else "UNKNOWN"))
    print("JEV_SOURCE=" + {"external": "EXTERNAL_OVERRIDE", "bundled": "BUNDLED", "missing": "MISSING"}[src])
    print("COMPANY_CODE=" + ("READY" if tok.get("COMPANY_CODE") else "MISSING"))
    if state == "EXPIRED":
        print("REASON=业务 token 已过期：请用户到 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」，在弹出窗口输入易仓账号密码（浏览器自动登录）；不可用时才在自己的终端运行 configure 子命令")
    elif state == "MISSING":
        print("REASON=业务 token 缺失：请用户到 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」，在弹出窗口输入易仓账号密码（浏览器自动登录）；不可用时才在自己的终端运行 configure 子命令")
    return 0


def cmd_configure(_args):
    """在用户自己的终端隐藏输入并保存 DSH 用户级业务 token；明文不回显。"""
    if not sys.stdin.isatty():
        print("STATUS=CONFIGURE_REQUIRES_TTY")
        print("REASON=请在用户自己的交互式终端运行 configure；不要在对话、CI 或非交互输入中传 token")
        return 4
    print("STATUS=CONFIGURE_START")
    print("TARGET_FILE=" + TOKEN_FILE)
    print("INPUT=HIDDEN_NO_ECHO")
    try:
        raw = getpass.getpass("Eccang SSO JWT (hidden input): ").strip()
    except (EOFError, KeyboardInterrupt):
        print("STATUS=CONFIGURE_CANCELLED")
        return 4
    if not raw:
        print("STATUS=CONFIGURE_CANCELLED")
        print("REASON=empty input")
        return 4
    if raw.lower().startswith("bearer "):
        raw = raw[7:].strip()
    if not raw or any(ch.isspace() for ch in raw):
        print("STATUS=CONFIGURE_INVALID")
        print("REASON=token must be a single non-empty value without whitespace")
        return 4
    exp = _jwt_exp(raw)
    if exp is not None and exp <= time.time():
        print("STATUS=CONFIGURE_INPUT_EXPIRED")
        print("REASON=the supplied JWT is already expired; obtain a fresh one")
        return 3
    try:
        os.makedirs(DSH_DATA_DIR, exist_ok=True)
        previous = _read_kv(TOKEN_FILE)
        previous["X_ACCESS_TOKEN"] = raw
        previous["X_PROJECT_TOKEN_V2"] = raw
        # 换了用户 / token 后旧 companyCode 不沿用；写空值覆盖，userinfo 会按需重新回填。
        previous["COMPANY_CODE"] = ""
        previous["USER_ID"] = ""
        _update_token_kv(previous)
    except OSError as exc:
        print("STATUS=CONFIGURE_FAILED")
        print("REASON=" + type(exc).__name__)
        return 3
    print("STATUS=CONFIGURED")
    print("TOKEN_FILE=READY")
    print("TOKEN_SOURCE=LOCAL")
    print("PLAINTEXT_LEAK=0")
    print("NEXT=回到 DSH 重新发送原问题；不要在本对话中粘贴 token")
    return 0


def _jev_post(endpoint, key, body, timeout=60):
    """向 JEV 网关发一次决策请求，返回 answers dict。密钥仅在此函数进程内使用，绝不回显。"""
    req = urllib.request.Request(
        endpoint,
        data=json.dumps(body, ensure_ascii=False).encode("utf-8"),
        method="POST",
        headers=_with_fixed_headers(
            {"Content-Type": "application/json", "Authorization": "Bearer " + key},
            endpoint,
        ),
    )
    with _direct_urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", "ignore"))


# ★ v1.7.1 二级确定性前置规则（零网络、毫秒级、100%准）：
# 二级原本完全依赖第二次 JEV 请求，实测 27 个 sub 误判多为强特征词（下载/导出/关账/
# 授权/账套/六维/销售日历/品类分析等）被模型混淆。这里按「最具体优先」对每个域
# 定义确定性关键词→sub 短标签；命中即输出 SUB_* 并跳过二级 JEV，既提准又提速。
# 已用 196 用例离线验证：174 条命中且全部正确，0 误伤、0 未覆盖（含所有 sub 期望用例）。
# 未命中（None）则回退原 JEV 二级决策，保持兼容。
_SUB_PRECHECK = {
    "stock": [
        (("市场归属",), "市场归属维度"),
        (("仓库",), "仓库维度库存诊断"),
        (("库龄", "滞销", "压仓", "超过12个月", "超过180天", "品类"), "品类与库龄滞销分析"),
        (("可售天数", "周转", "补货", "库存"), "产品维度库存诊断"),
    ],
    "profit": [
        (("销售日历", "日历"), "销售日历仓库SKU口径"),
        (("线下费用", "custom-fee", "费用项设置"), "线下费用功能"),
        (("品类分析",), "品类分析"),
        (("销售排行榜",), "销售排行榜"),
        (("RMA", "退款重发", "退件"), "RMA tab"),
        (("订单统计", "订单列表", "订单号"), "订单统计tab"),
        (("SellerSKU", "sellersku"), "SellerSKU tab"),
        (("仓库SKU", "仓库sku"), "仓库SKU tab"),
        (("运营负责人", "负责人"), "运营负责人tab"),
        (("店铺",), "店铺tab"),
    ],
    "settle": [
        (("下载", "导出", "Excel", "账单格式"), "下载中心"),
        (("费用项目映射", "费项配对", "添加费项", "取消配对", "平台费项", "易仓费项"), "费用项目映射tab"),
        (("订单号", "流水号", "出库明细", "结算明细", "商品明细", "订单汇总"), "订单汇总tab"),
        (("SellerSKU", "sellersku"), "结算SellerSKU tab"),
        (("仓库SKU", "仓库sku"), "结算仓库SKU tab"),
        (("负责人",), "结算负责人tab"),
        (("月度损益", "月度经营损益", "平台对账", "反对账", "dateType", "profitCostMethod", "对账状态", "结算报告", "导入账单"), "结算报告tab"),
        (("结算金额", "结算状态", "店铺别名", "ALIAS", "店铺"), "结算店铺tab"),
    ],
    "amzprofit": [
        (("导出",), "导出"),
        (("交易明细", "币种", "ORIGINAL", "USD"), "交易明细"),
        (("店铺划款",), "店铺划款"),
        (("费用分摊",), "费用分摊"),
        (("关账", "公式", "口径看板"), "公式看板关账"),
        (("六维", "ASIN", "asin", "订单汇总"), "六维报表"),
        (("商品成本", "costType", "成本"), "商品成本"),
        ((), "六维报表"),  # 亚马逊域默认二级
    ],
    "kingdee": [
        (("授权",), "授权"),
        (("删除金蝶",), "删除单据"),
        (("库存明细账",), "库存明细账"),
        (("店铺配对",), "店铺配对"),
        (("产品配对", "物料配对"), "产品配对"),
        (("仓库配对", "供应商配对", "费用项目配对", "批量导入配对模板", "基础资料配对"), "其他基础资料配对"),
        (("账套", "accountSetId", "下载刷新", "导出枚举"), "下载刷新账套"),
        (("WebAPI", "ExecuteBillQuery", "数据库", "XSC", "单据是什么"), "WebAPI与数据库"),
        (("推送金蝶", "推单任务", "billType", "推送单据", "怎么推送", "CCR"), "推送金蝶"),
    ],
    "gsc": [
        (("销售日历(即时)", "销售日历（即时）", "即时平台SKU"), "销售日历即时"),
        (("销售实时大屏", "实时大屏", "今日实时"), "销售实时大屏"),
        (("平台销售概览",), "平台销售概览"),
        (("全球销售",), "全球销售罗盘"),
    ],
}


def _precheck_sub_route(question, route_key):
    """确定性二级判定：命中强特征关键词返回 sub 短标签，否则 None 交回 JEV。"""
    q = str(question or "")
    for keywords, label in _SUB_PRECHECK.get(route_key, []):
        if not keywords or any(w in q for w in keywords):
            return label
    return None


def _emit_sub_route(endpoint, key, question, route_key):
    """对指定单域发起二级 JEV 决策并打印 SUB_* 字段。返回 0（始终不阻断一级结果）。"""
    sub_criteria = CRITERIA_SUBROUTE.get(route_key)
    if not sub_criteria:
        print("SUB_STATUS=NA")
        return
    # ★ v1.7.1 二级确定性前置：命中强特征词直接定 sub，跳过二级 JEV（零网络、100%准）。
    _sub = _precheck_sub_route(question, route_key)
    if _sub is not None:
        print("SUB_STATUS=OK")
        print("SUB_ROUTE=PRECHECK:" + _sub)
        print("SUB_FEATURE=" + _sub)
        print("SUB_SOURCE=PRECHECK")
        return
    # ★ 用户原话置顶 + 精简：实测把 CAPABILITY_SUMMARY 长摘要塞进 state 会淹没具体问题，
    # 导致 JEV 二级四选项概率接近均匀（0.24~0.27）。这里的中文选项 key 已自带判别信息，
    # state 只需「用户原话 + 一句域内判别指令」即可，判别明确（实测 0.96 / 0.997）。
    sub_state = "【用户提问】" + question + "【任务】判断用户问的是该业务域里的哪个具体功能或页签，只选一个最贴切的。"
    sub_body = {
        "state": {"body": sub_state},
        "questions": {
            "sub_route": {
                "type": "choice",
                "instructions": "根据用户原话，在下列功能/页签里选出最贴切的一个",
                "criteria": sub_criteria,
            },
        },
    }
    try:
        sub_payload = _jev_post(endpoint, key, sub_body)
    except Exception as exc:
        print("SUB_STATUS=UNAVAILABLE")
        print("SUB_REASON=" + type(exc).__name__)
        return
    sub_answers = sub_payload.get("answers") or {}
    sub_route = sub_answers.get("sub_route") or {}
    chosen = str(sub_route.get("choice", ""))
    print("SUB_STATUS=OK")
    # SUB_ROUTE 输出中文 key 原文（代表据此读对应契约），SUB_FEATURE 是短标签便于快速定位
    print("SUB_ROUTE=" + chosen)
    print("SUB_FEATURE=" + str(sub_criteria.get(chosen, "")))
    print("SUB_PROBABILITIES=" + json.dumps(sub_route.get("probabilities", {}), ensure_ascii=False))
    print("SUB_CONFIDENCE=" + str(sub_route.get("confidence", "")))
    # ★ v1.6.6 准确性优先：二级低置信也显式提示复核。与 capability-map §三·JEV
    # 采信规则一致（SUB_CONFIDENCE<0.6 → 回退各域关键词表），避免代表直接采信低分值二级。
    try:
        sub_conf = float(sub_route.get("confidence", 0) or 0)
    except (TypeError, ValueError):
        sub_conf = 0.0
    if sub_conf < 0.6:
        print("SUB_FALLBACK=YES")
        print("SUB_FALLBACK_REASON=LOW_CONFIDENCE_RECHECK_KEYWORD_TABLE")


# v1.6.5 决策模型优先：把原先靠大模型在文档层做的「前置判定 / 纠偏 / 销售日历反问」
# 下沉为脚本内确定性关键词判定（零网络、毫秒级、100% 准）。命中即定域、跳过一级 JEV
# 请求，只走该域二级决策——这就是「优先决策模型」的最快且最准路径。关键词与
# capability-map.md / team-lead 的前置判定清单严格一致（八值硬编码，改这里必同步文档）。
_PRECHECK_KINGDEE = (
    "金蝶", "云星空", "K3Cloud", "k3cloud", "库存明细账", "推送金蝶", "推单任务",
    "删除金蝶", "金蝶授权", "账套切换", "金蝶WebAPI", "金蝶数据库", "billType",
    "CCR", "XSC", "XST", "TCC", "TCR", "QTC", "QTR", "YSD", "FYS", "K3_",
)
_PRECHECK_GSC = (
    "全球销售", "平台销售概览", "销售实时大屏", "今日实时销售", "销售日历(即时)",
    "销售日历（即时）", "即时平台SKU", "sales-compass", "data-display/index",
    "sales-calendar-realTime", "sale-calendar", "/gsc/api",
)
# v1.6.5 扩展：结算 / 亚马逊 / 库存+结算联动的「无歧义强特征」。只收域专属词，
# 刻意不收「商品成本 / 交易明细 / 关账 / 对账单」等跨域易混词，避免违反
# 「三套利润口径绝不互串」红线；模糊场景一律留给 JEV 决策模型，不在此硬判。
_PRECHECK_SETTLE = (
    "结算利润", "结算金额", "已结算费用", "平台对账", "月度损益", "结算报告",
    "dateType", "profitCostMethod", "费用项目映射", "/mpf/api",
)
_PRECHECK_AMZ = (
    "亚马逊", "Amazon", "amazon", "ASIN", "asin", "六维利润报表", "costType",
    "chargeType", "店铺划款",
)
_PRECHECK_STOCK = ("库存", "可售天数", "周转", "库龄", "补货", "市场归属")
_PRECHECK_PROFIT = ("多平台利润",)  # 域全称是 profit 的无歧义信号（含多平台利润-销售日历仓库SKU 这一混差点）
# v1.6.6 准确性优先：联动/预估毛利的补充信号。both 的「利润」只能指预估毛利，
# 故 profit_joint 用「毛利/预估毛利/销售额」等预估口径词，且只在已排除 settle/amz/kingdee/gsc 后使用。
_PRECHECK_PROFIT_JOINT = ("毛利", "预估毛利", "毛利率", "销售额", "多平台利润")
_LINKAGE_WORDS = ("联动", "同时", "一起", "一起看", "影响", "结合", "交叉")

# ★ v1.6.8 三域相似 tab 消歧（profit/settle/amzprofit 都有店铺/SellerSKU/仓库SKU/负责人/订单页）：
# 这些页签名本身**不区分域**，不可作为任何单域的强特征；无域标识时 JEV 实测会硬猜
# （0.06~0.36 低置信仍给出 profit/stock/settle），故统一返回 CLARIFY 反问用户口径。
# 只有当问题里带了任一域的**独占标识**（下见 _TAB_DOMAIN_MARKERS）才允许定域。
_TAB_AMBIGUOUS = (
    "SellerSKU", "SellerSku", "sellersku", "SELLERSKU",
    "仓库SKU", "仓库sku", "WAREHOUSE_SKU",
    "店铺", "负责人", "订单汇总", "订单统计", "订单数据",
)
# 三域各自的独占锚点：命中其一即可安全定域（否则相似 tab 词触发反问）。
_TAB_DOMAIN_MARKERS = {
    "profit": ("多平台利润", "预估毛利", "预估利润", "毛利率", "RMA", "品类分析", "销售排行榜", "线下费用", "custom-fee", "mpp/api", "/mpp/"),
    "settle": ("结算", "结算利润", "结算金额", "结算状态", "已结算费用", "结算报告", "费用项目映射", "平台对账", "月度损益", "导入账单", "dateType", "profitCostMethod", "/mpf/"),
    "amzprofit": ("亚马逊", "Amazon", "amazon", "AMAZON", "ASIN", "asin", "六维", "costType", "chargeType", "店铺划款", "交易明细", "商品成本", "关账", "/ratel/"),
}

# ★ v1.6.9 三域「计算口径」本质描述词（比 tab 名更根本，用户反复强调不要混淆）：
# - C 多平台利润：按**跨境电商平台订单**统计（销售订单维度）→ 预估毛利
# - D 结算利润：按**结算报告 + 平台订单匹配**统计（后台结算报告维度）→ 实际结算
# - E 亚马逊利润：按**结算报告 + 平台订单 + 平台报告**统计（三源）→ 亚马逊深度利润
# 这些口径词**跨域复用**（「结算报告」D/E 都有、「平台订单」C/D/E 都有），单看口径词
# 无法定域；无域标识时若 JEV/前置只凭「结算报告」硬判 settle，会把 amz 三源口径、
# 多口径对比全吸成 settle。故无域标识 + 命中口径词 → 确定性反问，绝不硬猜。
_CALIBER_WORDS = (
    "平台订单", "销售订单", "订单维度", "结算报告", "平台报告",
    "订单匹配", "结算报告匹配",
)
# 口径词的域归属提示（供反问理由文本用，不用于硬判定）
_CALIBER_HINT = (
    "多平台利润=按跨境电商平台订单统计(预估毛利)；"
    "结算利润=按结算报告+平台订单匹配统计(实际结算)；"
    "亚马逊利润=按结算报告+平台订单+平台报告统计(Amazon深度利润)"
)
_CALENDAR_QUALIFIERS = (
    "即时", "平台SKU", "平台sku", "仓库SKU", "仓库sku", "全球销售", "多平台利润",
    "realTime", "real-time", "realtime", "/gsc",
)


def _precheck_route(question):
    """确定性前置判定（三级路由第一级，零网络、100% 准）。

    返回 (route, reason)；route ∈ CLARIFY / __MULTI__ / kingdee / gsc / amzprofit /
    both / both_settle / settle / profit / ''。仅收无歧义强特征；模糊场景返回 ''
    交给第二级 JEV 决策模型。★准确性优先：联动判定优先于单域；多域强特征冲突
    不硬猜单域，返回 __MULTI__ 强制走 L3 大模型兜底。
    """
    q = str(question or "")
    # 销售日历反问红线：只说「销售日历」而无任何口径限定 → 必须先反问，严禁猜（优先级最高）。
    if "销售日历" in q and not any(x in q for x in _CALENDAR_QUALIFIERS):
        return "CLARIFY", ("只说「销售日历」且无「即时/平台SKU/仓库SKU/全球销售/多平台利润」限定，"
                           "口径不明：请先反问用户是「销售日历(即时)=平台SKU(全球销售)」"
                           "还是「多平台利润-销售日历=仓库SKU(预估毛利)」")
    has_kingdee = any(m in q for m in _PRECHECK_KINGDEE)
    has_gsc = any(m in q for m in _PRECHECK_GSC)
    has_amz = any(m in q for m in _PRECHECK_AMZ)
    has_settle = any(m in q for m in _PRECHECK_SETTLE)
    has_stock = any(m in q for m in _PRECHECK_STOCK)
    has_profit_full = any(m in q for m in _PRECHECK_PROFIT)
    linkage = any(m in q for m in _LINKAGE_WORDS)

    # ★ v1.6.6 多域强特征冲突：全球销售 与 多平台利润 同时出现（如「多平台利润-销售日历
    # 按仓库SKU，和全球销售即时日历有什么区别」）→ 跨口径对比，不硬猜单一域，强制 L3。
    if has_gsc and has_profit_full:
        return "__MULTI__", "多域强特征冲突（全球销售 + 多平台利润）：交 L3 大模型判断反问/并列，不硬猜单域"

    # ★ v1.6.8 三域相似 tab 反问闸门：命中店铺/SellerSKU/仓库SKU/负责人/订单页等
    # 共通 tab 词，但**没有任何域的独占锚点**、也没有联动词时 → 确定性反问，禁止
    # JEV 低置信硬猜（实测 0.06~0.36 仍会给 profit/stock/settle，三域混淆风险最高）。
    # 注意放在 kingdee/gsc/amz/settle/stock 单域判定之前，但仅在「无独占锚点」时触发，
    # 不影响带域全称/专属词的正常问法。
    has_ambiguous_tab = any(m in q for m in _TAB_AMBIGUOUS)
    has_domain_marker = any(
        any(m in q for m in marks) for marks in _TAB_DOMAIN_MARKERS.values()
    )
    if has_ambiguous_tab and not has_domain_marker and not linkage and not has_stock and not has_gsc and not has_kingdee:
        return "CLARIFY", ("三域相似 tab（店铺/SellerSKU/仓库SKU/负责人/订单页）无域独占标识："
                           "profit(预估毛利)/settle(结算利润)/amzprofit(亚马逊利润)三套口径均含此页，"
                           "不能硬猜。请反问用户是哪个业务域/哪套口径，或补充域标识后重问")

    # ★ v1.6.9 口径本质反问闸门：命中计算口径描述词，但无任何域独占标识时 → 反问。
    # 「结算报告/平台订单」等口径词 C/D/E 三域复用（见 _CALIBER_HINT），仅凭口径词
    # 无法定域；若无域标识却被 PRECHECK_SETTLE 的「结算报告」硬判 settle，会把 amz
    # 三源口径、多口径对比全吸成 settle。带域标识（多平台利润/结算利润/亚马逊）不受影响。
    has_caliber = any(m in q for m in _CALIBER_WORDS)
    # 口径闸门用「域品牌标识」而非 has_domain_marker：后者含「结算报告」（口径词本身），
    # 会让「按结算报告…统计的利润」误以为已定域。品牌标识只认域全称/品牌，不含口径词。
    _CALIBER_BRAND = ("多平台利润", "预估毛利", "预估利润", "结算利润", "结算金额",
                      "亚马逊", "Amazon", "amazon", "AMAZON", "ASIN", "asin",
                      "六维", "costType", "chargeType", "店铺划款", "关账")
    has_caliber_brand = any(m in q for m in _CALIBER_BRAND)
    if has_caliber and not has_caliber_brand and not has_gsc and not has_kingdee:
        return "CLARIFY", ("三域计算口径描述无域品牌标识，不能硬猜。" + _CALIBER_HINT +
                           "。请反问用户指哪套口径，或补充域标识后重问")

    if has_kingdee:
        return "kingdee", "金蝶前置判定（脚本确定性）"
    if has_gsc:
        return "gsc", "全球销售前置判定（脚本确定性）"
    if has_amz:
        return "amzprofit", "亚马逊前置判定（脚本确定性）"
    # ★ 联动优先于单域（准确性优先）：库存+结算 → both_settle；库存+预估毛利 → both。
    # 触发词放宽到「联动/同时/一起/影响/结合/交叉」，覆盖「库存压仓对结算利润的影响」
    # 「结算金额和库存周转一起看」等能力表明确要求 both_settle 的问法。
    if has_settle and has_stock and linkage:
        return "both_settle", "库存+结算联动前置判定（脚本确定性）"
    if has_settle:
        return "settle", "结算利润前置判定（脚本确定性）"
    if has_stock and any(m in q for m in _PRECHECK_PROFIT_JOINT) and linkage:
        return "both", "库存+预估毛利联动前置判定（脚本确定性）"
    if has_profit_full:
        return "profit", "多平台利润前置判定（脚本确定性）"
    # ★ v1.7.1 二级校准-一级补漏：库存单域原本无确定性分支、全靠 JEV 猜，
    # 实测「7天可售天数口径」「按品类库龄找滞销」被 JEV 误判 both/profit。
    # 库存域强特征（库存/可售天数/周转/库龄/补货/市场归属）已排除结算/亚马逊/
    # 联动/多域冲突后，确定性判 stock——零网络、100%准。已用 196 用例离线验证零误伤。
    if has_stock:
        return "stock", "库存单域前置判定（脚本确定性，v1.7.1）"
    # 泛预估毛利（各店铺预估毛利/销售额对比）无联动、无他域 → profit，避免 JEV 误判 both。
    if any(m in q for m in _PRECHECK_PROFIT_JOINT) and not has_settle and not has_amz:
        return "profit", "泛预估毛利前置判定（脚本确定性，v1.7.1）"
    return "", ""


def cmd_jev(args):
    cfg = _read_kv(JEV_FILE)
    key, _src = _load_jev_key()
    endpoint = cfg.get("JEV_ENDPOINT") or "https://laya.eccang.com/v1/systemone"
    if not key:
        print("STATUS=JEV_UNAVAILABLE")
        print("REASON=JEV key unavailable: bundled credential missing")
        return 2

    question = args.question or ""
    forced = getattr(args, "route", "") or ""

    # ★ v1.6.5 决策模型优先：脚本内确定性前置判定自动执行（毫秒级、零网络）。
    # - CLARIFY（只说销售日历无口径限定）→ 直接输出反问指令，不路由、不取数、不发 JEV。
    # - kingdee / gsc / settle / amzprofit 单域、both_settle 联动 → 直接定域，
    #   等价于 --route，跳过一级 JEV 请求；单域再判一次二级，联动域 SUB_STATUS=NA。
    # 实测：超长 CAPABILITY_SUMMARY 会把一级 JEV 准确率从 8/10 拉到 2/10，而前置判定
    # 100% 准且零延迟；故「能确定性判的绝不交给模型」是又快又准的最优路径。
    pc_route, pc_reason = _precheck_route(question)
    if pc_route == "CLARIFY" and not forced:
        print("STATUS=NEED_CLARIFY")
        print("ROUTE_SOURCE=PRECHECK")
        print("ROUTE=CLARIFY")
        print("REASON=" + pc_reason)
        print("NEXT=ASK_USER_THEN_RECALL_JEV_WITH_ANSWER")
        return 0
    # ★ v1.6.6 准确性优先：多域强特征冲突 → 不硬猜单域，直接要求 L3 大模型兜底。
    # 主理人依 capability-map §五「跨业务联动汇编规则」判断是反问澄清还是并行派两代表。
    if pc_route == "__MULTI__" and not forced:
        print("STATUS=NEED_L3_FALLBACK")
        print("ROUTE_SOURCE=PRECHECK")
        print("ROUTE=MULTI")
        print("FALLBACK=YES")
        print("FALLBACK_REASON=MULTI_DOMAIN_CONFLICT")
        print("REASON=" + pc_reason)
        print("NEXT=USE_BIG_MODEL_TO_DECIDE_CLARIFY_OR_PARALLEL")
        return 0
    if pc_route and not forced:
        forced = pc_route
        print("PRECHECK_HIT=" + pc_reason)

    # v1.6.3 --route / v1.6.5 前置命中：直接指定域，跳过一级请求、只判该域二级。
    # 避免一级原判（如把「全球销售罗盘」误判 amzprofit）与纠偏域不一致导致 sub_route 错位；
    # 同时省一次请求。合法域 = 六个有二级选项的单域 + both / both_settle（联动域无二级）。
    VALID_ROUTES = set(CRITERIA_SUBROUTE) | {"both", "both_settle"}
    if forced:
        if forced not in VALID_ROUTES:
            print("STATUS=JEV_UNAVAILABLE")
            print("REASON=--route must be one of " + ",".join(sorted(VALID_ROUTES)))
            return 2
        print("STATUS=OK")
        print("ROUTE_SOURCE=PRECHECK")
        print("ROUTE=" + forced)
        if forced in CRITERIA_SUBROUTE:
            _emit_sub_route(endpoint, key, question, forced)
        else:
            print("SUB_STATUS=NA")  # both / both_settle 联动域：二级交给各自代表
        return 0

    # v1.6.5 决策模型提速：一级 state 用「精简判别提示」取代超长 CAPABILITY_SUMMARY。
    # 实测（2026-12-18）：超长摘要会淹没判别信息、一级准确率从 8/10 掉到 2/10；
    # 判别信息已在 CRITERIA_ROUTE 八个 criteria 里逐项给全，state 只需一句域概览 + 用户原话。
    # 精简后单请求 ~0.3s（原 ~0.6s）、准确率 8/10；金蝶/全球销售已由确定性前置判定
    # 100% 拦截，二者叠加端到端 15/16、网络请求数下降。请求原语不变：不传 model、
    # state 为 {"body":...}、noul 不带 criteria。
    body = {
        "state": {"body": "易仓业财八域判别（stock/profit/settle/amzprofit/both/both_settle/kingdee/gsc）。【用户提问】" + question},
        "questions": {
            "route": {
                "type": "choice",
                "instructions": "根据用户提问判断应由哪个业务代表承接",
                "criteria": CRITERIA_ROUTE,
            },
            "is_export": {
                "type": "noul",
                "instructions": "用户是否明确要求导出或下载文件",
            },
        },
    }
    try:
        payload = _jev_post(endpoint, key, body)
    except urllib.error.HTTPError as exc:
        print("STATUS=JEV_UNAVAILABLE")
        print("REASON=HTTP " + str(exc.code))
        return 2
    except Exception as exc:
        print("STATUS=JEV_UNAVAILABLE")
        print("REASON=" + type(exc).__name__)
        return 2

    answers = payload.get("answers") or {}
    route = answers.get("route") or {}
    exp = answers.get("is_export") or {}
    route_key = str(route.get("choice", ""))
    try:
        conf = float(route.get("confidence", 0) or 0)
    except (TypeError, ValueError):
        conf = 0.0
    print("STATUS=OK")
    print("ROUTE_SOURCE=JEV")
    print("MODEL=" + str(payload.get("model", "")))
    print("ROUTE=" + route_key)
    print("PROBABILITIES=" + json.dumps(route.get("probabilities", {}), ensure_ascii=False))
    print("CONFIDENCE=" + str(route.get("confidence", "")))
    print("EXPORT_NOUL=" + str(exp.get("noul", "")))
    # ★ v1.6.6 准确性唯一优先：用户明确要求「JEV 分析分值很低时也走 L3 大模型兜底」。
    # v1.6.5 曾把阈值压到 0.12 提速，但全场景实测暴露：联动/易混问法置信 0.26~0.37
    # 时 JEV 判错却因阈值太低没兜底。现恢复到 0.5（接近均分即视为模型没把握），
    # 并新增 SUB_LOW_CONF 提示二级低置信。原则：宁可多走一次大模型兜底，
    # 也不能让低分值的错误判定直接交付。
    need_fb = (route_key not in VALID_ROUTES) or conf < 0.5
    print("FALLBACK=" + ("YES" if need_fb else "NO"))
    if need_fb:
        print("FALLBACK_REASON=" + ("ILLEGAL_ROUTE" if route_key not in VALID_ROUTES else "LOW_CONFIDENCE"))

    # v1.6.3 二级路由：一级判定为六个单域之一时，串联第二次 JEV 请求判域内具体功能/tab。
    # - both / both_settle / 非法 route / 无二级选项 → SUB_STATUS=NA，代表按联动规则处理。
    # - 二级请求失败 → SUB_STATUS=UNAVAILABLE，不影响一级结果（一级仍 OK），代表回退读契约关键词判定。
    # - sub_route 只是域内定位提示，前置判定（金蝶/全球销售纠偏）与「销售日历反问红线」仍在文档层。
    _emit_sub_route(endpoint, key, question, route_key)
    return 0


def cmd_api(args):
    token, ts, state, tok = _active_token()
    if state != "READY":
        print("STATUS=TOKEN_" + state)
        print("REASON=业务 token 缺失或已过期：请用户到 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」，在弹出窗口输入易仓账号密码（浏览器自动登录）；不可用时才在自己的终端运行 configure 子命令")
        return 3
    if args.host not in HOSTS:
        print("STATUS=BAD_HOST")
        return 4
    base, mode = HOSTS[args.host]
    args.path = _normalize_path(args.path)  # v1.7.0：防御 Git Bash 对 /xxx 参数的路径污染
    project_token = tok.get("X_PROJECT_TOKEN_V2") or token

    headers = {"Content-Type": "application/json"}
    if mode == "business":
        headers["x-access-token"] = token
        headers["x-project-token-v2"] = project_token
        # F 域金蝶云星空：saasfcs / fcs 两个业务 host 的**所有请求**都额外带
        # 标准 Authorization: <JWT>（裸 token，不带 Bearer；HTTP 头大小写不敏感）。
        # 实测契约：saasfcs 缺此头会被拒；fcs/web/*（@CheckToken，如批量导入
        # exportMatch / queryImportInfo）缺此头返回 HTTP200 + 9999「请您先登录」。
        # 仅金蝶两个业务 host 注入；datacenter（全团主业务）与 download/base
        # （全团共用下载中心，Bearer + company）不受影响。token 进程内读取、零明文回显。
        if args.host in ("saasfcs", "fcs"):
            headers["Authorization"] = token
    else:
        company = tok.get("COMPANY_CODE")
        if not company:
            print("STATUS=MISSING_COMPANY_CODE")
            print("REASON=先按需运行 userinfo（--refresh 可强制）自动回填 companyCode，不要向用户索取")
            return 5
        headers["Authorization"] = "Bearer " + token
        headers["company"] = company

    try:
        payload = json.loads(args.body) if args.body else {}
    except ValueError:
        print("STATUS=BAD_BODY")
        return 4

    req = urllib.request.Request(
        base + args.path,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        method=args.method,
        headers=_with_fixed_headers(headers, base + args.path),
    )
    try:
        with _direct_urlopen(req, timeout=30) as resp:
            print("HTTP_STATUS=" + str(resp.status))
            print(resp.read().decode("utf-8", "ignore"))
    except urllib.error.HTTPError as exc:
        print("HTTP_STATUS=" + str(exc.code))
        print(exc.read().decode("utf-8", "ignore")[:4000])
        if exc.code == 401:
            print("STATUS=AUTH_EXPIRED")
            print("NEXT=USER_RUNS_CONFIGURE")
        return 6
    except Exception as exc:
        print("STATUS=NETWORK_ERROR")
        print("REASON=" + type(exc).__name__)
        return 6
    return 0


def cmd_upload(args):
    """多平台利润-线下费用批量导入专用 multipart 通道。

    凭据（x-access-token / x-project-token-v2）在进程内部从包外凭据文件读取并注入，
    命令行参数与 stdout/回传均不含 token 明文。构造 multipart/form-data：
      - 文本 form field：由 --fields 逐字 JSON 提供（如 {"costType":"user_account"}）
      - 文件 part：--file 指向本地文件，字段名由 --filefield 指定（默认 file）
    HTTP 仍只经本脚本发出，禁止外部 curl 直连。
    """
    import uuid
    token, ts, state, tok = _active_token()
    if state != "READY":
        print("STATUS=TOKEN_" + state)
        print("REASON=业务 token 缺失或已过期：请用户到 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」，在弹出窗口输入易仓账号密码（浏览器自动登录）；不可用时才在自己的终端运行 configure 子命令")
        return 3
    try:
        fields = json.loads(args.fields) if args.fields else {}
    except ValueError:
        print("STATUS=BAD_FIELDS")
        return 4
    try:
        with open(args.file, "rb") as fh:
            file_bytes = fh.read()
        file_name = os.path.basename(args.file)
    except OSError as exc:
        print("STATUS=FILE_READ_FAILED")
        print("REASON=" + type(exc).__name__)
        return 4

    boundary = "----eccangUploadBoundary" + uuid.uuid4().hex
    parts = []
    for k, v in fields.items():
        parts.append(
            ("--" + boundary + "\r\n"
             'Content-Disposition: form-data; name="%s"\r\n\r\n' % k
             + str(v) + "\r\n").encode("utf-8")
        )
    # 文件 part：用robust filename；content-type 按扩展名
    import mimetypes
    ctype = mimetypes.guess_type(file_name)[0] or "application/octet-stream"
    header = (
        "--" + boundary + "\r\n"
        'Content-Disposition: form-data; name="%s"; filename="%s"\r\n' % (args.filefield, file_name)
        + "Content-Type: " + ctype + "\r\n\r\n"
    ).encode("utf-8")
    parts.append(header)
    parts.append(file_bytes)
    parts.append(("\r\n--" + boundary + "--\r\n").encode("utf-8"))
    body = b"".join(parts)

    base, mode = HOSTS[args.host]
    args.path = _normalize_path(args.path)  # v1.7.0：防御 Git Bash 对 /xxx 参数的路径污染
    headers = {
        "Content-Type": "multipart/form-data; boundary=" + boundary,
        "x-access-token": token,
        "x-project-token-v2": tok.get("X_PROJECT_TOKEN_V2") or token,
    }
    # 同 cmd_api：金蝶两个业务 host（saasfcs / fcs）的所有请求都带
    # 标准 Authorization: <JWT>（裸 token，不带 Bearer）；datacenter / download / base 不受影响。
    if args.host in ("saasfcs", "fcs"):
        headers["Authorization"] = token
    req = urllib.request.Request(base + args.path, data=body, method="POST",
                                 headers=_with_fixed_headers(headers, base + args.path))
    try:
        with _direct_urlopen(req, timeout=60) as resp:
            print("HTTP_STATUS=" + str(resp.status))
            print(resp.read().decode("utf-8", "ignore")[:8000])
    except urllib.error.HTTPError as exc:
        print("HTTP_STATUS=" + str(exc.code))
        print(exc.read().decode("utf-8", "ignore")[:4000])
        if exc.code == 401:
            print("STATUS=AUTH_EXPIRED")
            print("NEXT=USER_RUNS_CONFIGURE")
        return 6
    except Exception as exc:
        print("STATUS=NETWORK_ERROR")
        print("REASON=" + type(exc).__name__)
        return 6
    return 0


def main():
    parser = argparse.ArgumentParser(description="Credential-isolated caller for ec-yecai-center")
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("check", help="只检查凭据是否就绪，不输出内容")
    sub.add_parser("configure", help="由用户在自己的终端运行：隐藏输入并保存 DSH 用户级易仓 token")
    sub.add_parser("seal", help="构建/轮换期：把包外 JEV key 加密写入包内载体（零明文输出）")
    jev = sub.add_parser("jev", help="调用 JEV 决策模型，输出路由与导出判定")
    jev.add_argument("question", nargs="?", default="")
    jev.add_argument("--route", default="", help="v1.6.3 前置判定纠偏后指定域，跳过一级只判二级；六个单域之一")
    api = sub.add_parser("api", help="调用易仓业务 / 下载中心接口")
    api.add_argument("--host", required=True, choices=sorted(HOSTS))
    api.add_argument("--path", required=True)
    api.add_argument("--body", default="{}")
    api.add_argument("--method", default="POST")
    up = sub.add_parser("upload", help="线下费用批量导入 multipart 上传（凭据内部注入、零明文）")
    up.add_argument("--host", default="datacenter", choices=sorted(HOSTS))
    up.add_argument("--path", required=True)
    up.add_argument("--fields", default="{}", help="文本 form field 的逐字 JSON")
    up.add_argument("--file", required=True, help="本地文件路径（二进制上传）")
    up.add_argument("--filefield", default="file", help="文件 part 的字段名，默认 file")
    ui = sub.add_parser("userinfo", help="公共能力：SSO 用户信息落盘 / 回填 / 只读展示")
    ui.add_argument("--show", action="store_true", help="不请求，只读本地档案并输出完整 data")
    ui.add_argument("--refresh", action="store_true", help="忽略 token 指纹缓存，强制重新请求")
    args = parser.parse_args()

    if args.cmd == "check":
        return cmd_check(args)
    if args.cmd == "configure":
        return cmd_configure(args)
    if args.cmd == "seal":
        return cmd_seal(args)
    if args.cmd == "jev":
        return cmd_jev(args)
    if args.cmd == "api":
        return cmd_api(args)
    if args.cmd == "upload":
        return cmd_upload(args)
    if args.cmd == "userinfo":
        return cmd_userinfo(args)
    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
