---
name: kingdee-compass
description: "金蝶云星空（Kingdee K3Cloud）域能力底座 for 易仓-业财中心专家团。覆盖金蝶授权管理、云星空配对五页签（店铺/产品/仓库/供应商/费用项目）、库存明细账十页签（采购入库/销售出库/销售退货/头程出库/头程入库/其他出库/其他入库/组装拆卸/标准应收/费用应收）、推送金蝶与删除金蝶单据、导出下载、账套切换，以及金蝶 WebAPI 契约、字段附录、数据库字典与业务/开发资料。触发词：金蝶、金蝶云星空、云星空、K3Cloud、云星空配对、库存明细账、推送金蝶、推单任务编号、删除金蝶单据、账套切换、金蝶授权、金蝶 WebAPI、金蝶字段、金蝶数据库表。"
agent_created: true
---




<!-- DSH-RUNTIME-ADAPTER-v1 -->
> **DSH 运行适配（优先于下文 WorkBuddy 历史表述）**：本技能由全局 DSH 插件提供，不是代理模式或预设。先调用 `skill` 工具加载 `yecai-routing`，读取其中的 `references/dsh-runtime-adapter.md`。业务 token 只存用户本机 `~/.dsh/yecai-center/yecai-runtime-token.local`，由用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」（在弹出窗口输入账号密码，插件自动获取令牌并写入本机）；浏览器自动登录不可用时才在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）；所有 HTTP 只走安全脚本并先 `check`；主理人在已启用本插件的普通会话中用 `subagent` 派生六位业务子智能体，代表以最终回复交付。下文如仍出现 WorkBuddy 的卡片、MCP、TeamCreate、SendMessage 等名称，均按适配文档解释。

# 金蝶云星空域 · kingdee-compass

<!-- QUERY-PARALLEL-v174 -->
## ⛔ 多接口并发（全团取数铁律 · v1.7.4）

> 适用「一轮任务需要请求多个接口」的场景（如「近30天各市场库存与可售天数」按市场分组 / 翻页、多 tab 汇总、大屏多模块、多维度对比）。**无数据依赖的多个查询接口必须并发发起，禁止 for 循环挨个串行等待。**

1. **并发发起**：同一轮里彼此独立（无数据依赖）的查询接口，**一次性并发发出**，再统一汇总分析；不要「请求 A → 等返回 → 请求 B → 等返回」逐个串行。多页翻页若总页数已知，各页也并发取，不逐页等待。
2. **只有真实依赖才串行**：仅当下一步入参依赖上一步返回（如下钻要用上一步的 id / 任务号、中文维度要先查 `optionValue` 映射）时才按依赖顺序请求；除此之外一律并发。
3. **并发 ≠ 重复**：并发只针对**不同**接口 / 不同参数；同一 body 仍不重复请求（接口最小化 v1.6.4 不变），不为了「可能用得上」预取无关接口。
4. **导出接口例外**：`executeExport` 短时连发偶发 `9999 登录失效`，**导出链路仍按契约串行 + ~1 秒退避重试**；本并发铁律只管**查询 / 取数**接口，不覆盖导出的限流退避规则。
5. **失败隔离**：并发中某个接口失败不影响其它已返回接口；失败项按对应契约排障后单独重试，不要因一个失败就把整批回滚重发。



<!-- QUERY-FIRST-ASYNC-DOWNLOAD-v173 -->
## ⛔ 查询优先 · 下载异步（全团交付时序铁律 · v1.7.3）

> 适用「查询 + 下载 / 导出」同时出现的任务。**先交付查询结果，下载异步请求、异步补回**，绝不让下载阻塞查询结果的返回。

1. **查询优先返回**：查询接口一取到数据并完成分析，**立即先把查询结果（数据结论 + 建议 + 行动路径）交付给用户**，不等导出、不等下载中心、不等 `fileOssUrl`。
2. **下载异步独立补回**：导出链（`executeExport → uniqueId → 下载中心 → fileOssUrl`）作为**独立异步链路**在后台推进，拿到当前任务链接后**单独补一次返回**给用户；查询结果的返回不以它完成为前提。
3. **严禁串行循环统一返回**：禁止「先查询 → for 循环逐个下载每个 tab / 每个文件 → 全部下载完成 → 把数据和文件统一打包返回」这种写法。多 tab / 多导出项时**不逐个串行等待**，能并行的并行发起、各自异步回填链接，**先出查询结论**。
4. **失败隔离**：某个导出失败 / 处理中不影响已交付的查询结果；下载失败只单独说明该项卡在哪步，不回滚、不再阻塞整轮查询结论。
5. **不改既有红线**：本条只改**时序与返回方式**——是否导出仍看用户原话明确意图（v1.6.4 闸门），交付仍只给 `fileOssUrl` 链接文本、不下载文件本体 / 不 present / attach（v1.6.4 交付红线），「先汇报再记日志」顺序不变（v1.6.4）。



<!-- SORT-FIELD-DISABLE-BY-DEFAULT-v172 -->
## ⛔ 排序字段默认关闭（全团统一铁律 · v1.7.2）

> 优先于所有 references 里的「黄金模板 / 页面默认请求体」示例。那些示例里的 `sortField` / `sortOrder` 只是页面默认态记录，**不是必传参数**。

1. **用户没明确说排序，请求体一律不带 `sortField` / `sortOrder`（导出 `exportCondition` 同样不带）**。服务端 `<otherwise>` 兜底即为页面默认排序（多为 `saleQty DESC` / `datePaidPlatform DESC` / `group_start_date_site DESC`），取数结果等价，且避免非法列名。
2. **只有用户明确说出**「按 X 排序 / 升序 / 降序 / 从高到低 / 排名 / 销量最高」等排序意图时才带；此时必须使用该 tab 的合法白名单字段（各域 / 各 tab 白名单不同，严禁跨 tab 复用），排序方向仅 `asc` / `desc`。拿不准字段就**不带**或直接反问，**禁止靠猜字段重试**。
3. **报错后禁止轮换排序字段重试**：出现 `9999` / `500` / `column does not exist` / `Failed to process, Error SQL` 且可能是排序字段引起时，第一步是**删掉 `sortField` / `sortOrder` 重新请求**，仍失败再按对应 tab 的排障表处理，不得连续换字段试错。
4. 停止无意义的重复请求：一次取数只发一次页面基准请求；排序需求在组装前就判断是否明确，不在失败后靠试错补齐。



本 Skill 是业财中心总团**第五个业务域（F 域：金蝶云星空 ERP 对接）**的能力底座，由单一业务代表 `yecai-kingdee-representative`（金砚）承接。它把易仓 ERP「财务 → 金蝶云星空」三个页面（金蝶授权 / 云星空配对 / 库存明细账）的**逐操作接口契约**，以及金蝶云星空 K3Cloud 的 WebAPI、字段、数据库表结构、业务与开发资料整合成域内单一底座。业务细节以 `references/` 为准，本文件只做能力摘要、意图识别、调用约定与红线。

> **契约状态（v1.5.0 集成）**：15 份逐 tab 实测契约（配对 5 + 库存明细账 10）+ 6 份基础资料（WebAPI 契约 / 字段附录 / catalog / 数据库笔记 / 授权 / 财务 + 开发资料）+ 34 分类数据库字典，全部来自本机逐项实测与熟读记录，原样保留实测细节（请求体、响应样本、推单任务编号、唯一 ID、坑点）；入口账号已泛化为 `<entryId>`，本机路径泛化为 `<资料目录>` / `<代码工程>`，凭据零明文。

## 1. 域归属判定键（硬判定，最高优先级）

> **只认**：易仓 ERP 财务模块下的**金蝶云星空页面**（前端路由 `#/kingdee/**`：`authorization-management` / `starry-sky-match` / `inventory-detail`）+ 网关前缀 **`saasfcs.eccang.com/fcs/api/**`** 与 **`fcs.eccang.com/fcs/api/**`**（含 `web/*`）+ 下载中心 `base-api.eccang.com/api/v1/download-center/task/{uniqueId}`；以及金蝶 K3Cloud WebAPI（`/K3Cloud/...common.kdsvc`）、金蝶云星空数据库表（T_ / TM_ 前缀）。

**与另四域严格区分（同名术语靠页面/前缀/语境判定，不得互串）**：

| 域 | 判定键 | 与金蝶域的边界 |
|---|---|---|
| A 库存罗盘（`/gic/api/**`） | 可售天数 7/14/30/90d、周转、补货、滞销 | ★ 金蝶「**库存明细账**」是 ERP 单据对接流水（采购入库 / 销售出库 / …/ 应收 10 个 tab），**不是库存罗盘**；用户只说「库存」没提金蝶/明细账/推送/账套时先判 A |
| C 多平台利润（`/mpp/api/**`+`/scs/api/**`） | 预估毛利 | 金蝶侧的金额是单据金额（如应收 `salesRevenue`），不是利润口径 |
| D 结算利润（`/mpf/api/**`） | 结算金额、七页签、平台对账 | 金蝶「结算利润」数据源（`dataSource=settlement`）只是标准应收的一个数据源取值，**不是 D 域结算利润** |
| E 亚马逊利润（`/ratel/api/**`） | 六维利润报表、`costType` 1/2/4/5 | 无交集 |
| **★ F 金蝶云星空（本域）** | **金蝶 / 云星空 / K3Cloud、云星空配对（店铺/产品/仓库/供应商/费用项目）、库存明细账（10 tab）、推送金蝶 / 推单任务编号 / billType、删除金蝶单据、金蝶授权、账套切换（qiwai 等）、WebAPI `.common.kdsvc`、数据库 T_ 表** | 只认 `#/kingdee/**` 页面与 `fcs`/`saasfcs` 域名 |

> ⛔ **「库存」「费用」「应收」「配对」「授权」都是跨域同名词**：未出现 金蝶 / 云星空 / K3Cloud / 账套 / 推送金蝶 / 库存明细账 / 云星空配对 / 平台编码（K3_）等金蝶特征时，先判是不是 A/C/D/E；确认是本域才用 `saasfcs` / `fcs`。

## 2. 能力地图（三页面 · 三层知识）

| # | 页面 / 能力 | 覆盖 | 主要契约 |
|---|---|---|---|
| 1 | **金蝶授权管理**（`#/kingdee/authorization-management`） | 新增应用授权（星空版金蝶云授权）、公有云 / 私有云表单字段、授权列表 `GET /fcs/api/authorization/list`、实测失败报错与 4 条根因推测 | `references/kingdee-auth.md` |
| 2 | **云星空配对**（`#/kingdee/starry-sky-match`，5 tab） | 店铺配对（客户 / 结算组织 / 退货仓三项配对 + 3 个导入入口）、产品配对（金蝶物料）、仓库配对、供应商配对、费用项目配对；每 tab 的列表、全部筛选下拉及数据源接口、配对 / 取消配对、自动配对开关、批量导入与异常明细链接、筛选导出 | `references/tab-pairing-{shop,product,warehouse,supplier,fee-item}.md` |
| 3 | **库存明细账**（`#/kingdee/inventory-detail`，10 tab） | 采购入库、销售出库、销售退货、头程出库、头程入库、其他出库、其他入库、组装拆卸、标准应收、费用应收：查询条件逐框逐值、列表接口、**推送金蝶（billType / 推单任务编号）**、**删除金蝶单据**、下载列表 / 明细、明细弹窗、**账套切换** | `references/tab-inventory-*.md` ×10 |
| 4 | **金蝶 K3Cloud WebAPI 契约** | 协议外壳（`/K3Cloud/...common.kdsvc`）、5 种登录与签名算法、25 官方接口 + 53 Apipost 实测接口、错误码 0-15、28 条字段坑、检查清单、5 语言差异 | `references/kingdee-webapi-contract.md` + `kingdee-webapi-catalog.json` |
| 5 | **字段附录 / 数据库字典** | 10 单据表单 / 36 分组 / 1217 字段（View 去 F 前缀、ExecuteBillQuery 写带 F 全名）；6271 表 / 78137 字段 / 1807 外键，38 模块地图与主键启发式边界 | `references/kingdee-field-appendix.md`、`kingdee-db-notes.md`、`db-dictionary/*.md` |
| 6 | **业务与开发资料** | 财务模块业财一体（单据流决定账务流、审核开关、对账四口径）；BOS 分层 / 插件体系 / 动态表单与单据转换事件链 | `references/kingdee-finance-manual.md`、`kingdee-dev-integration.md` |
| — | **一页速查总表** | 15 tab 的列表 / 推送 / 删除 / 导出 / 下载 / 账套 / 数据窗口一表看全 | `references/operation-matrix.md`（**每次先读它**） |

## 3. 统一调用约定（零第二套脚本 / token / 门禁）

- **唯一 HTTP 通道**：`skills/yecai-routing/scripts/yecai_secure_call.py`，业务 token 沿用全团包外唯一文件 `~/.dsh/yecai-center/yecai-runtime-token.local`（同一 SSO JWT）。⛔ 不新建脚本、不新建 token 文件、不自行 curl、不读凭据文件。
- **三段域名（脚本 `--host` 已内置）**：
  - `--host saasfcs` → `https://saasfcs.eccang.com`（新工程：列表、下拉、配对保存 / 取消配对）→ `api --host saasfcs --path /fcs/api/<接口> --body '<json>'`
  - `--host fcs` → `https://fcs.eccang.com`（老工程：`web/*` 推送、删除、导出、导入、自动配对、明细弹窗）→ `api --host fcs --path /fcs/api/web/<接口> --body '<json>'`
  - `--host base` → `https://base-api.eccang.com`（下载中心）→ `api --host base --path /api/v1/download-center/task/{uniqueId} --body '{}'`
  - GET 下拉 / 配置接口用 `--method GET`（`--body` 省略），如 `api --host saasfcs --method GET --path /fcs/api/common/timeSearchType`。
  - **★ 金蝶两个业务 host（`saasfcs` / `fcs`）的所有请求**（`api` 与 `upload` 出口）由脚本统一注入 **`x-access-token` + `x-project-token-v2` + 标准 `Authorization: <JWT>`（裸 token，不带 Bearer）**；缺 `Authorization` 会被服务端拒绝（`fcs/web/*` 返回 HTTP200 + 9999「请您先登录」）。
  - 下载中心 `--host base` 按 `download` 模式注入 `Authorization: Bearer` + `company`（全团共用链路，**不**改裸 token）；`COMPANY_CODE` 缺失时先让主理人跑 Phase 0.5 `userinfo --refresh`，不向用户索取。
- **写操作**：本包脚本没有 `--allow-write`，一律走总团红线：**先说影响面 → 复述「改什么 / 影响哪些单据 / 能否回退」→ 停下等用户二次确认 → 确认后提交 → 回查 + 按下方契约回传**。
- **门禁沿用全团 Phase 0**：你**不接触 token**；脚本返回 `STATUS=AUTH_EXPIRED` / HTTP 401 或鉴权异常 → 立即停下回报主理人，由主理人退回门禁：主理会提示用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure）（v1.6.2 起授权有效性以本地 `check` 的 JWT exp 判定为准，不再每次调 `ssoGetUserInfo`）。

## 4. 意图识别总表（自然语言 → 契约手册）

| 用户问法关键词 | 归属 tab / 能力 | 立刻读 |
|---|---|---|
| 采购入库推送失败 / 采购入库金蝶单据 / `CCR` 单据 / `CcrStkInStock` | 库存明细账 · 采购入库 | `tab-inventory-purchase-in.md` |
| 销售出库 / `XSC` / `XscSalOutStock` / 发货通知单 | 库存明细账 · 销售出库 | `tab-inventory-sales-out.md` |
| 销售退货 / `XST` / `XstSalReturnStock` / 业务时间查不到退货 | 库存明细账 · 销售退货 | `tab-inventory-sales-return.md` |
| 头程出库 / `TCC` / 调拨出库单 / `TccStkTransferOut` | 库存明细账 · 头程出库 | `tab-inventory-first-leg-out.md` |
| 头程入库 / `TCR` / 分步式调入单 / 直接调拨单 | 库存明细账 · 头程入库 | `tab-inventory-first-leg-in.md` |
| 其他出库 / `QTC` / `QtcStkMisdelivery` / 杂项出库 | 库存明细账 · 其他出库 | `tab-inventory-other-out.md` |
| 其他入库 / `QTR` / `QtrStkMiscellaneous` | 库存明细账 · 其他入库 | `tab-inventory-other-in.md` |
| 组装拆卸 / `ZzcStkAssembleApp` / `pushByRecord` | 库存明细账 · 组装拆卸 | `tab-inventory-assemble.md` |
| 标准应收 / `YSD` / 按日汇总 / 应收明细弹窗 / `YsdArReceivable` | 库存明细账 · 标准应收 | `tab-inventory-standard-receivable.md` |
| 费用应收 / `FYS` / `FysCostReceivable` / FBM 配送费 | 库存明细账 · 费用应收 | `tab-inventory-fee-receivable.md` |
| 店铺配对 / 店铺没配上金蝶客户 / 结算组织 / 退货仓配对 | 云星空配对 · 店铺配对 | `tab-pairing-shop.md` |
| 产品配对 / 金蝶物料 / 物料匹配不到 | 云星空配对 · 产品配对 | `tab-pairing-product.md` |
| 仓库配对 / 金蝶仓库 / 运营类型 / 是否多组织 | 云星空配对 · 仓库配对 | `tab-pairing-warehouse.md` |
| 供应商配对 / 金蝶供应商 | 云星空配对 · 供应商配对 | `tab-pairing-supplier.md` |
| 费用项目配对 / 金蝶费用项目 / 费用类型（平台收入 / 平台支出 / 税费） | 云星空配对 · 费用项目配对 | `tab-pairing-fee-item.md` |
| 金蝶授权 / 新增应用授权 / 应用ID / 应用密钥 / 私有云服务Url / 授权失败 | 金蝶授权管理 | `kingdee-auth.md` |
| 推送金蝶 / 推单任务编号 / `add/task` / billType / 推送失败原因 | 库存明细账（先看总表再定位 tab） | `operation-matrix.md` §1 → 对应 tab |
| 删除金蝶单据 / 取消推送 / 删不掉 | 同上 | 对应 tab 的「删除」节 |
| 下载列表 / 下载明细 / 导出 xlsx / uniqueId / 下载中心 | 同上 | 对应 tab 的「下载」节 + `operation-matrix.md` §0 |
| 切换账套 / accountSetId / qiwai / 两个账套数据不一样 | 同上 | 对应 tab 的「切账套」节 |
| 金蝶 WebAPI / 登录 / ExecuteBillQuery / Save / 签名 / 错误码 | K3Cloud WebAPI 契约 | `kingdee-webapi-contract.md`、`kingdee-webapi-catalog.json` |
| 某单据有哪些字段 / FMATERIALID / FBillNo | 字段附录 | `kingdee-field-appendix.md` |
| 某张表结构 / T_ 表 / 外键 / 主键 | 数据库字典 | `kingdee-db-notes.md` → `db-dictionary/` 对应分类文件 |
| 金蝶业务怎么走账 / 审核 / 对账口径 / 插件开发 / 单据转换 | 业务 / 开发资料 | `kingdee-finance-manual.md`、`kingdee-dev-integration.md` |

> 大部分问法先读 `references/operation-matrix.md`（一页总表）即可定位到具体 tab，再读对应 `tab-*.md` 的逐字段细节。

## 5. 开工 SOP

1. **接任务**：读主理人转交的「用户原话 + is_export + 口径备注」，确认 `route=kingdee`；不自作主张改条件。
2. **判能力块**：先读 `operation-matrix.md`，判定是 授权 / 配对（哪个 tab）/ 库存明细账（哪个 tab）/ WebAPI / 字段 / 数据库 / 业务开发资料。
3. **读契约**：读对应 `tab-*.md` 或 `kingdee-*.md`；**字段名、接口路径、枚举、billType、删除条件键、导出枚举以契约为准，不臆造**。
4. **执行**：
   - 纯知识问答（接口怎么调、字段是什么、报错怎么排）→ 按契约作答，标注来源文件。
   - 取数（列表 / 下拉 / 明细 / 账套列表）→ `yecai_secure_call.py api --host saasfcs|fcs --path ... --body ...`；核对 `code=200` 与 `data.total` / `records.length`；空结果先排查**日期窗口 / `dateType` / `hideLimit` / `accountSetId`**（各 tab 坑见 `operation-matrix.md` §1.1），不要直接说「没有数据」。
   - 写操作（推送金蝶 / 删除金蝶单据 / 配对 / 取消配对 / 自动配对 / 刷新业务资料 / 批量导入）→ 停，按 §7 二次确认后用同一脚本提交。
   - 下载（`fcsExport` → 下载中心）→ 走完 `uniqueId` → `status=已完成` → `fileOssUrl`，不返回静态样本链接。
5. **成文 + 回传**：按 §6 契约回传主理人 Nora，不直接对用户发最终报告。

## 6. ★ 交付回传契约（缺一项即未交付）

- **知识问答**：结论 + 依据（引用 `references/` 文件与章节）+ 若为推测须写明「推测 / 未实测」。不把未实测的 billType、字段、端点说成已确认。
- **列表查询**：tab / 账套 `accountSetId` / 时间窗口 + `dateType` + `hideLimit` / `total` 与 `records` 校验 / 空结果原因判定（是数据窗口还是确实无数据）。
- **推送金蝶（6 项）**：tab + `billType`（中文单据类型）/ 请求接口 / `kdBillNos`（是否勾选、勾了哪些）/ **推单任务编号（必须原样回传）** / 备注「异步回写，稍后需回查 `sendStatus`」；回查时附 `sendStatus` 与 `failMessage`。
- **删除金蝶单据（5 项）**：tab / 删除接口 / 模式（按单据 `deleteList` 还是按条件 `xxxDeleteCondition` / 空选）/ 返回统计 `{total,success,fail,notExistCount}` / 提示语（如「已删除0条」）；勾选无成功单据时说明前端拦截未发请求。
- **下载（7 项）**：下载类型（列表 / 明细，或配对导出）/ `exportTypes` 枚举 / `uniqueId` / 任务状态 / `fileName` / 大小 / **可点 `fileOssUrl`**（注明有时效）。
- **账套切换**：切换前后账套名与 `accountSetId` / 切换本身不发请求 / 重新搜索后确认生效 / 两账套数据与推送状态差异；操作完切回原账套并说明。
- **配对 / 取消配对（编辑 6 项）**：接口 + 对象（`ecId` + `kdNumber`）/ 改前→改后 / 回查列表 `matchStatus`（或 `orgMatchStatus` / `warehouseMatchStatus`）/ 影响面 / 可回退方式（取消配对接口）/ 操作后是否已恢复原状。
- **批量导入（7 项）**：`importType` / 文件名 / `queryImportInfo` 记录 / 成功·失败行数 / 失败原因 TOP N / `importErrorOssUrl` 异常明细链接 / 是否已落到对应配对列表。

> **动作 ≠ 结果**：推送任务编号不是「推送成功」，要回查 `sendStatus`；删除接口 200 但 `total=0` 就是「删除 0 条」；导出 uniqueId 必须走到 `fileOssUrl` 并验证可下载才算交付。

## 7. 写操作红线（统一走总团二次确认）

写操作清单（均须先二次确认）：推送金蝶（`web/fcsBillTaskList/add/task`、`web/adsAssembleApp/pushByRecord`）、删除金蝶单据（`*/deleteK3DocNum`）、配对 / 取消配对（`*/matchK3*`、`*/cancelMatchK3*`）、自动配对开关（`/web/autoMatchConfig/getAutoMatch` 的写入）、刷新金蝶业务资料（`/web/basicDataTask/syncBasicDataByAccountSetId`）、下载金蝶业务资料（`K3_*` 导出）、批量导入（`/web/export/exportMatch`）。

1. 先说明影响面（影响哪个账套 / 哪些单据 / 是否会把已推送成功单据状态回退 / 是否删除金蝶侧单据）。
2. 复述「改哪条 → 改成什么 → 能否回退」并**停下等用户明确确认**。
3. 确认后才提交；提交后**立即回查**（列表 `sendStatus` / `matchStatus` / `queryImportInfo`）并回传上方证据。
4. **删除金蝶单据会删金蝶侧单据并回退推送状态**：只在用户明确要求时执行；有推送成功单据时优先 `deleteList` 精确指定 `kdBillNos`，不空选按条件删全部。
5. **不得承诺立即可见**：推送为异步任务，回写 `sendStatus` 有时间差；未回查不得说「已推送成功」。
6. 不重试已失败的授权表单提交（`kingdee-auth.md`）：参数矛盾未获用户确认前不擅自换环境类型重提。

## 8. 关键实测边界（如实转达，细节见对应契约）

- **各 tab 数据结构不同构**：标准应收 / 费用应收是「按日汇总」列表（一行 = 一天 × 店铺 × 交易类型），看明细要走「操作 → 明细」弹窗（`receivableDailySk` 定位）；其余 8 个 tab 是逐条单据。
- **账套**：演示环境 `accountSetId=663af71a38117c`（qiwai）与 `65684ab38fec9e` 数据同窗口相同但**推送状态独立**；产品配对实操在另一入口的账套 `1541398989142770688`。切换只换 `accountSetId`，不发接口。
- **日期 / 时间类型坑**：默认当前月多为 0 条（采购入库 / 销售出库在 2026-01；头程出库在 2024-04~05；其他出库/入库 2026-08 后为 0；组装拆卸全表 0；标准应收 6 条在 2023-10~2024-04；费用应收 9 条在 2024-04）。销售退货业务时间全年 0，必须 `dateType=4`（更新时间）；标准应收更新时间是 `dateType=3`。**同一字段在不同 tab 的 `dateType` 取值不一样，不得互套。**
- **推送**：多数走 `add/task`（响应 `result[0]` 为推单任务编号）；组装拆卸走 `pushByRecord`（空选返回 `code 9999` 空白 toast）；头程入库 3 个 billType、标准应收 2 个 billType、销售出库 2 个菜单项（发货通知单未实测）；费用应收无下拉、固定 `FysCostReceivable`。
- **删除**：条件键按单据族各不同（`ccr`=采购入库 / `xsc`=销售出库 / `xst`=销售退货 / `tcc`=头程出库 / `qtc`=其他出库 / `qtr`=其他入库 / `ysd`=标准应收 / `fys`=费用应收；头程入库与组装拆卸仅 `deleteList`，不支持按条件删）；`FcsAdsDeleteContainerPo` 同时含各单据族条件字段，按业务族取对应一个；头程出库 `tccDeleteCondition` 是对象非字符串。
- **下载**：`fcsExport` 的 `result` 即 `uniqueId`；`params` 是筛选 JSON 字符串；下载中心接口需 `authorization: <token>` 头（不是 `x-access-token`）；部分导出先「处理中」需轮询；导出与下载中心必须同一账号。
- **配对**：金蝶编码格式 `number` + `name`（下拉 text 常为 `编码 - 名称`）；退货仓 `kdNumber` 为 `"编码|名称"`；取消配对用 `linkId`；`importType` 7 值不可写错（错报 `CODE_0001`）。
- **WebAPI**：`LoginResultType===1` 成功；业务失败也返回 HTTP 200，要看 `Result.ResponseStatus.IsSuccess`；`MsgCode=1` 会话丢失需重登；`ExecuteBillQuery` 写带 F 全名字段（`FMATERIALID`），View 返回去 F 前缀。
- **数据库字典**：`FID` / `FENTRYID` 是主键启发式，部分单据表用表专属主键列（如 `T_GL_VOUCHER.FVoucherID`），需结合外键/语义判断；表名 `T_`/`t_` 大小写以库实际为准。

## 9. Resources 索引

| 文件 | 内容 | 何时读 |
|---|---|---|
| `references/operation-matrix.md` | 三页面 × 15 tab 接口总表、数据窗口速查、共性规则 | **每次先读** |
| `references/tab-pairing-shop.md` / `-product.md` / `-warehouse.md` / `-supplier.md` / `-fee-item.md` | 云星空配对 5 tab 逐操作契约（列表 / 全量下拉数据源 / 配对 / 取消配对 / 自动配对 / 批量导入 / 导出 / 请求响应样本） | 配对问题、配对写操作 |
| `references/tab-inventory-purchase-in.md` / `-sales-out.md` / `-sales-return.md` / `-first-leg-out.md` / `-first-leg-in.md` / `-other-out.md` / `-other-in.md` / `-assemble.md` / `-standard-receivable.md` / `-fee-receivable.md` | 库存明细账 10 tab 逐操作契约（查询条件逐框逐值 / 列表 / 推送 / 删除 / 下载 / 明细 / 账套） | 明细账查询、推送、删除、下载 |
| `references/kingdee-webapi-contract.md` | 金蝶云星空 WebAPI 协议、登录、25+53 接口、错误码、字段坑 | WebAPI 对接 / 报错 |
| `references/kingdee-webapi-catalog.json` | 机器可读：协议、官方 25 接口、Apipost 53 接口、FormId 表、错误码、字段坑、检查清单 | 批量查接口 / FormId |
| `references/kingdee-field-appendix.md` + `kingdee-webapi-field-appendix.json` | 10 表单 1217 字段全量附录 | 字段名查询 |
| `references/kingdee-db-notes.md` + `references/db-dictionary/` | 数据库熟读笔记 + 34 分类全量字典（6271 表 / 78137 字段 / 1807 外键） | 表结构 / 外键 / 主键 |
| `references/kingdee-finance-manual.md` | 财务模块业财一体业务知识 | 业务走账 / 对账口径 |
| `references/kingdee-dev-integration.md` | BOS 平台、插件体系、事件链、集成速查 | 二次开发 / 插件 |
| `references/kingdee-auth.md` | 授权表单字段、失败报错与原因分析 | 金蝶授权 |
