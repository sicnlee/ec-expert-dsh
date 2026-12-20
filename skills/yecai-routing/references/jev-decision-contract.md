# JEV 决策模型契约（生产实测 2026-12-05）

> 本文件是主理人 Nora 理解 JEV 契约的唯一依据。**不含任何明文凭据**；所有值从包外文件读取。
> **⛔ 运行时不得按本文自行拼 curl**：一律调用 `../scripts/yecai_secure_call.py jev`，密钥由脚本内部注入。工具调用命令会被界面回显，明文 `Authorization: Bearer ...` 会直接泄露 apiKey。

## ★★★ v1.6.9 三域「计算口径」本质消歧（2026-12-18，最高优先级）
> 用户给出三域计算本质：**profit=按跨境电商平台订单统计（销售订单维度）→预估毛利；settle=按结算报告+平台订单匹配统计→实际结算；amzprofit=按结算报告+平台订单+平台报告（三源）→Amazon 深度利润**。口径词跨域复用（结算报告/平台订单 C-D-E 都有），无域标识时 JEV 只凭「结算报告」会把 amz 三源口径与多口径对比全硬判 settle。
> **脚本加固**（`_precheck_route` 口径闸门）：命中 `_CALIBER_WORDS`（平台订单/销售订单/订单维度/结算报告/平台报告/订单匹配）但**无 `_CALIBER_BRAND` 域品牌标识**（多平台利润/结算利润/亚马逊/ASIN/costType…）→ 直接 `STATUS=NEED_CLARIFY` `ROUTE=CLARIFY` 反问用户口径。关键：口径闸门用**品牌标识**而非 `has_domain_marker`（后者含「结算报告」会误判已定域）。实测带域标识口径问 6/6 定域、无标识口径问 6/6 反问、196 用例零误拦。带域名（结算利润/亚马逊/多平台利润）的口径问法不受影响。

## ★★★ v1.6.8 三域相似 tab 消歧（2026-12-18，最高优先级）
> profit/settle/amzprofit 三域都有「店铺 / SellerSKU / 仓库SKU / 负责人 / 订单页」。这些 tab 词**不具域区分力**，脚本新增两级处理：
> 1. **一级反问闸门**（`_precheck_route` + `_TAB_AMBIGUOUS`/`_TAB_DOMAIN_MARKERS`）：命中共通 tab 词但无任何域独占锚点、无联动词 → 直接 `STATUS=NEED_CLARIFY` `ROUTE=CLARIFY` `ROUTE_SOURCE=PRECHECK`，让主理人反问用户口径。实测无标识问法此前被 JEV 以 0.06~0.36 低置信硬猜成 profit/settle/stock，现将 7/7 收口为确定性反问。带域标识（如"结算 SellerSKU""亚马逊 SellerSKU""多平台利润 店铺tab"）不受影响、照常 PRECHECK 定域。
> 2. **二级 profit 排他词**（`CRITERIA_SUBROUTE['profit']`）：店铺tab/SellerSKU tab/仓库SKU tab 的 key 加"普通列表页、非日历矩阵"限定；销售日历项强调"仅日历矩阵网格、只有明说销售日历/日历才是"。实测 profit 店铺 0.54→0.95、SellerSKU→0.99、仓库SKU→0.74，消除销售日历吸附。
> 脚本字典为真值，下文 §4/§7.3 的 criteria/选项示例仅作契约理解参考，以 `yecai_secure_call.py` 现状为准。

## ★★ v1.6.7 一级 criteria 描述词丰富（2026-12-18，覆盖下文旧版 criteria 示例）

> **本轮变更**：把 `capability-map.md §八` 194 类场景的判定词**精炼补进一级 `CRITERIA_ROUTE` 的 8 个 value**（如 stock 补「7/14/30/90d口径、库龄滞销、补货数量、市场归属设置」；profit 补「RMA退款重发退件、线下费用custom-fee费用项设置批量导入、销售日历仓库SKU口径」；kingdee 补「十tab具名、WebAPI字段附录数据库表」；gsc 补「付款日汇率、分时趋势、平台SKU、须带页面限定词」等）。**八值数量与 key 不变**、二级 `CRITERIA_SUBROUTE` 保持原版不动。
> **A/B 实测（JEV 21 用例、同并发条件）**：A 原版 一级16/21(76.2%)/二级10/15(66.7%)；B 只丰富一级 一级18/21(85.7%)/二级13/18(72.2%)；C 一级+二级都丰富 = B 完全相同。**结论**：丰富一级值提升判别；给二级 key 加长词**无额外收益且更啰嗦**，故不采纳、二级维持原版简洁 key。⚠️ JEV 单次结果有波动（原版二级两次跑 100% vs 66.7%），以多轮趋势判断不凭单次。生成源 `enrich_jev_criteria.py`（`APPLY_SUB=False`）。脚本字典为真值，下文 §4 的 criteria 示例只作契约理解参考。

## ★★ v1.6.6 三级路由总纲（2026-12-18 全场景实测，最高优先级，覆盖下文所有旧阈值）

> **铁律：准确性是唯一优先原则，速度其次**。用户两轮要求：①「全局能用 JEV 判路由的都用决策模型，优先提速、大模型只兜底」；②「**大模型分析分值很低时也要走 L3**；不能牺牲准确性换速度」。据此在 v1.6.5 三级路由上做**准确性加固**：

| 级别 | 判定方式 | 延迟 | 准确率 | 覆盖 |
|---|---|---|---|---|
| **L1 脚本确定性前置判定** | `yecai_secure_call.py jev` 进程内关键词匹配，零网络 | 毫秒级 | 100%（54 用例实测 49 例命中全对） | 金蝶 / 全球销售 / 结算 / 亚马逊 / 多平台利润 / **库存+预估毛利(both)** / **库存+结算(both_settle)** 的强特征 + 销售日历反问 + **多域冲突** |
| **L2 JEV 决策模型** | 不传 model，网关 `laya-rl-agent`；**精简 state**（判别信息全在 `CRITERIA_ROUTE` criteria 里） | 0.3~0.6s/请求 | 高（低置信自动转 L3） | L1 未命中的 stock / profit 等模糊场景；输出 `SUB_ROUTE/SUB_FEATURE` 二级功能 |
| **L3 大模型兜底** | 主理人自身按 `capability-map.md` 判定 | 秒级（最慢） | — | **`STATUS=JEV_UNAVAILABLE` / `FALLBACK=YES`（ROUTE 非法或 `CONFIDENCE<0.5` 低分值）/ `STATUS=NEED_L3_FALLBACK`（多域冲突）/ 非法 ROUTE** 时启用 |

- **★ v1.6.6 准确性加固（相对 v1.6.5）**：
  1. **兜底阈值 0.12 → 0.5**：v1.6.5 为提速把阈值压到 0.12，全场景实测暴露联动/易混问法置信 0.26~0.37 时 JEV 判错却没兜底；按用户「低分值走 L3」要求恢复到 0.5。`FALLBACK=YES` 时脚本给 `FALLBACK_REASON=ILLEGAL_ROUTE|LOW_CONFIDENCE`。
  2. **both / both_settle 联动进 L1**：补「库存+预估毛利」「库存+结算」强特征，触发词放宽到「联动/同时/一起/影响/结合/交叉」，覆盖「库存压仓对结算利润的影响」「库存和预估毛利联动」等（v1.6.5 会误判为单域）。联动域 `SUB_STATUS=NA`。
  3. **多域冲突 → L3**：全球销售 + 多平台利润同时出现（跨功能对比），不硬猜单域，输出 `STATUS=NEED_L3_FALLBACK` + `FALLBACK=YES` + `FALLBACK_REASON=MULTI_DOMAIN_CONFLICT`，由大模型判断反问澄清或并行派两代表。
  4. **二级低置信显式复核**：`SUB_CONFIDENCE<0.6` 时脚本额外输出 `SUB_FALLBACK=YES` + `SUB_FALLBACK_REASON=LOW_CONFIDENCE_RECHECK_KEYWORD_TABLE`，代表须回退各域关键词表复核，不直接采信低分值二级。
  5. **二级 criteria 收紧**：stock「品类下钻/滞销」与「单品查询」、profit「销售日历(仓库SKU)」与「仓库SKU tab」的判别词消歧（v1.6.5 稳定误判 → 现全对）。
- **L1 命中格式**：`PRECHECK_HIT=<原因>` + `ROUTE_SOURCE=PRECHECK` + `ROUTE=<域>`；`ROUTE=CLARIFY`+`STATUS=NEED_CLARIFY` = 销售日历口径不明先反问（不路由/不取数/不发 JEV）；`STATUS=NEED_L3_FALLBACK` = 多域冲突转 L3。
- **L2 采信规则**：脚本 `FALLBACK=NO` 才直接采信 ROUTE；`FALLBACK=YES`（低分值/非法）必须进 L3，不得自行吞掉。
- **★ 全场景实测（2026-12-18）**：覆盖 6 域全部 42 个 tab/功能 + 联动 4 + 反问 2 + 易混 6，共 **54 用例：一级 54/54 (100%)、二级 44/44 (100%)、零误判**；其中 49 例走 L1 零网络、5 例走 L2（低置信的自动转 L3）。v1.6.5 同批仅 49/54（7 个真实误判：both 联动 ×2、both_settle ×2、二级 ×2、多域冲突 ×1）。测试脚本见工作区 `route_full_test.py`。
- **密钥 / 请求原语不变**：§1~§6 中 v1.3.5/v1.3.6 的「补 `~typesafe/jev-latest`」「state 用长摘要」等均为**历史记录**，运行时以脚本 `cmd_jev` 现状为准——不传 model、`state={"body":...}`、L1 用精简提示。**L1 关键词硬编码在 `_PRECHECK_*`，二级选项在 `CRITERIA_SUBROUTE`，改动必须同步 `capability-map.md` 与 team-lead（八值硬编码红线）。**

## 1. 端点与凭据

```
POST https://laya.eccang.com/v1/systemone
Authorization: Bearer <由 yecai_secure_call.py 内部注入，禁止明文出现在任何命令中>
Content-Type: application/json
```

| 项 | 值 | 存放 |
|---|---|---|
| 端点 | `https://laya.eccang.com/v1/systemone` | 包外 `~/.dsh/yecai-center/yecai-jev-apikey.local` 的 `JEV_ENDPOINT`；脚本默认回退值同此 |
| 模型 | **不传 `model`（网关自动路由）** | 传 `~typesafe/jev-latest` 会 422；实测网关返回 `laya-rl-agent`（中文自动路由到 multilingual） |
| 密钥 | 易仓网关 apiKey（由运维提供，前缀与值绝不写入包内文本） | 包外同文件 `JEV_API_KEY`；包内 `credentials/jev.blob` 加密载体为回退 |

> **v1.3.5 迁移（不可更改）**：JEV 决策模型由原 `openrouter.ai/api/alpha/decisions` 迁至易仓自有网关 `https://laya.eccang.com/v1/systemone`，鉴权 `Authorization: Bearer <由脚本内部注入的易仓网关 apiKey>` + `Content-Type: application/json`。脚本默认值、包外覆盖文件、包内加密载体**三处均已对齐到该端点与该 key**，不得再改回 openrouter。JEV 端点同样由脚本统一注入固定头 `Agent: WorkBuddy`（v1.5.7 起所有出口、所有域名无条件携带，硬性规定）。
>
> **v1.3.6 请求原语实测（不可更改）**：新网关 `/v1/systemone` 的请求体与旧端点**不同**——① **不传 `model`**，由网关路由自动选（传旧 `~typesafe/jev-latest` 返回 `422 unknown model`）；② `state` 必须是对象 `{"body": "<文本>"}`，不是裸字符串；③ `noul` 型问题**不带 `criteria`**。`choice` 仍带对象 criteria、`score` 仍带数组 criteria。脚本 `cmd_jev` 已按此构造并实测 HTTP 200。

- ⛔ 旧端点的 `~typesafe/jev-latest` 别名、白名单 400 规则**已作废**：新网关改由 `model` 缺省自动路由，不要向请求体写任何 model 名。
- 端点不可达 / 401 / 未配置 → 走「大模型兜底路由」，不阻断任务。

### 1.1 凭据零回显（强制）

| 禁止 | 正确做法 |
|---|---|
| 自行拼带 `Authorization: Bearer <明文 key>` 的 curl 命令 | `python yecai_secure_call.py jev "用户原话"` |
| `cat ~/.dsh/yecai-center/yecai-jev-apikey.local` | `python yecai_secure_call.py check`（只输出 READY/MISSING） |
| 把 key 值写进思考内容 / spawn 消息 / 回复 | 永不读入上下文，由脚本进程内部持有 |

脚本 stdout 只输出 `STATUS` / `MODEL` / `ROUTE` / `PROBABILITIES` / `CONFIDENCE` / `EXPORT_NOUL`，**绝不输出密钥或请求头**。

## 2. 请求体（逐字可复刻）

```jsonc
{
  "state": { "body": "<必填：业务上下文 + 用户原话>" },
  "questions": {
    "<question-id>": {
      "type": "noul | choice | score | box",
      "instructions": "<要模型判断什么>",
      "criteria": "<仅 choice（对象）/ score（数组）需要；noul 不带 criteria>"
    }
  }
}
```

- **`model` 不传**（网关自动路由；传旧模型名返回 `422 unknown model`）；`state` / `questions` **两者必填**；`questions` 至少 1 题。
- `state` 是对象 `{"body": "<文本>"}`：把 `capability-map.md` 的功能摘要 + 用户原话拼成 `body`。
- 每题必带 `type` + `instructions`；`criteria` **只有 choice / score 需要，noul 不带**。`type` 判别器取值 `noul` / `choice` / `score` / `box`。

### criteria 形态（三种题型）

| type | criteria | 用途 | 本团 |
|---|---|---|---|
| `choice` | **对象** `{"a":"选项说明","b":"...","c":"..."}` | 多选项择一 | ✅ **主路由（八值，v1.4.0 新增 `amzprofit`、v1.5.0 新增 `kingdee`、v1.6.0 新增 `gsc`）**：`stock` / `profit` / `settle` / `amzprofit` / `kingdee` / `gsc` / `both` / `both_settle` |
| `noul` | **不带 `criteria`** | 是非判断 | ✅ **辅助**：是否要导出下载 |
| `score` | **数组** `["档位1","档位2","档位3"]` | 程度 / 强度打分 | ⭕ 可选扩展：跨业务联动深度，默认不启用 |
| `box` | 本团无适用场景 | — | ❌ 不启用 |

> `noul` 不带 `criteria`，但**返回值仍是 0~1 数值**，详见 §3。

## 3. 响应结构（真实样本）

```json
{
  "model": "typesafe/jev-1.14-20261014",
  "answers": {
    "route": {
      "type": "choice",
      "choice": "both",
      "probabilities": { "stock": 0, "profit": 0.01, "both": 0.99 },
      "confidence": 0.98
    },
    "is_export": { "type": "noul", "noul": 0.07 }
  },
  "usage": { "input_tokens": 583, "output_tokens": 56, "cost": 0.000024486, "is_byok": false },
  "id": "gen-dec-1796446155-4ZA7RZ6MIqLsRVpl69Xl",
  "provider": "TypeSafe"
}
```

| 字段 | 含义 | 主理人怎么用 |
|---|---|---|
| `answers.<id>.choice` | choice 选中的 criteria key | 映射到业务代表：`stock` / `profit` / `settle` / `amzprofit` / `kingdee` / `gsc` / `both` / `both_settle` |
| `answers.<id>.probabilities` | 各选项概率 | 低置信时辅助人工复核 |
| `answers.<id>.confidence` | 置信度 | **v1.6.6 起兜底阈值 0.5**（准确性优先，低分值走 L3）：`CONFIDENCE<0.5` 或 ROUTE 非法 → 脚本输出 `FALLBACK=YES`；直接看 `FALLBACK` 字段即可，不必自己卡阈值。v1.6.5 曾降到 0.12 但实测漏兜底联动/易混错判，已废止（见本章顶部总纲） |
| `answers.<id>.noul` | **0~1 概率数值，不是布尔、不是字符串** | **仅供诊断参考，v1.6.4 起全团六域都不按此阈值自动导出**（v1.6.4 实测：纯分析问法「分析近30天库存与可售天数」竟得 0.982，旧阈值会误导出）。样本 0.07 也不代表「一定不导」。**唯一判定标准：用户原话是否明确说「导出 / 下载 / 发链接 / 给我文件」**——明确说了才 `is_export=1`，否则一律 0、只查询分析（原 v1.6.1 仅 G 域的规则已扩展为全域铁律） |

## 4. 本团默认请求（一次拿两个决策）

```jsonc
{
  "model": "~typesafe/jev-latest",
  "state": "【专家团】易仓-业财中心。A库存罗盘：库存、可售天数7/14/30/90d、周转、产品/仓库维度、补货、库存导出。C多平台利润（预估毛利）：店铺/SellerSKU/仓库SKU/运营负责人/订单统计/RMA/品类分析/销售排行榜/销售日历，毛利、销售额、费用、导出。D结算利润（实际结算）：结算金额、结算利润、已结算费用、七页签、月度损益、平台对账、dateType、profitCostMethod。【用户提问】<用户原话>",
  "questions": {
    "route": {
      "type": "choice",
      "instructions": "根据用户提问判断应由哪个业务代表承接",
      "criteria": {
        "stock": "只涉及库存域：可售天数7/14/30/90d口径、库存周转、库龄滞销、补货数量、产品/仓库/市场归属/品类下钻、市场归属设置。不含利润/结算/金蝶云星空库存明细账",
        "profit": "只涉及多平台预估毛利：店铺/SellerSKU/仓库SKU/运营负责人/订单统计/RMA退款重发退件/品类分析/销售排行榜/销售日历(仓库SKU口径)/线下费用custom-fee费用项设置批量导入/导出。不含亚马逊、不含全球销售罗盘概览大屏日历(即时)",
        "settle": "只涉及结算利润实际结算口径：结算金额/利润、结算状态1/2/3、店铺/SellerSKU/仓库SKU/负责人/订单汇总/结算报告/费用项目映射七页签、平台对账勾稽、月度损益、导入账单、dateType、下载中心。与预估毛利是两套数",
        "amzprofit": "只涉及亚马逊单平台深度利润：六维报表(店铺/SellerSKU/ASIN/仓库SKU/负责人/订单)、交易明细、店铺划款、商品成本与costType(1/2/4/5)、费用分摊、成本导入、利润公式看板关账、22类导出。chargeType=settle是本域开关不是结算利润",
        "both": "同时涉及库存与预估毛利的联动分析（触发词:联动/同时/一起/影响/结合/交叉）：如库存压仓/周转/滞销对毛利销售额费用的影响、库存和预估毛利一起看",
        "both_settle": "同时涉及库存与结算利润的联动分析：如库存压仓对结算金额/已结算费用的影响、结算金额与库存周转交叉、库存与实际损益联动",
        "kingdee": "只涉及金蝶云星空K3Cloud ERP对接：授权/授权失败、云星空配对(店铺/产品物料/仓库/供应商/费用项目)、库存明细账十tab(采购入库/销售出库/销售退货/头程出入库/其他出入库/组装拆卸/标准应收)、推送/推单编号/删除单据/下载刷新/账套切换、WebAPI字段附录数据库表。注意金蝶库存明细账不是库存罗盘",
        "gsc": "只涉及全球销售销售数据口径：全球销售罗盘(销售额销量订单汇总/平台店铺区域贡献/趋势/付款日汇率)、平台销售概览(即时订单发货/店铺排名/国家)、销售实时大屏(今日实时/店铺平台国家排行/分时趋势)、销售日历即时(平台SKU/订单)。须带页面限定词；泛泛销售额销量日历归profit；不是任何利润口径"
      }
    },
    "is_export": {
      "type": "noul",
      "instructions": "用户是否明确要求导出或下载文件",
      "criteria": {
        "true": "明确要求导出/下载/Excel/文件/发我链接",
        "false": "只要查询分析或口头结论"
      }
    }
  }
}
```

`is_export` 只是给代表的执行提示，**不改变 `route` 的归属**；用户说「导出」但没说业务时，用 `state` 里的上下文让 JEV 判 `route`。**★全域覆盖规则（v1.6.4，取代 v1.6.1 的 G 域专属规则）**：**所有六域**的 `is_export` JEV 概率值都**不作数**——主理人只看**用户原话是否明确说了「导出 / 下载 / 发链接 / 给我文件」**来决定 `is_export`，没说就置 0、只查询不导出、不生成任何 OSS 链接（实测纯分析问法可得 0.982，概率不可信）；明确说了才置 1，且导出后只给用户 `fileOssUrl` 下载链接文本、不下载 / 不 present / 不 attach 文件，由用户自行下载。

> ⚠️ **`settle` / `both_settle` / `amzprofit` / `gsc` 的 label 是请求级 `criteria` 传入的**，JEV 无需模型侧预注册，随 `yecai_secure_call.py` 的 `CRITERIA_ROUTE` 更新即生效（v1.4.0 实测六值：`amzprofit` 问法概率 0.5943 居首，原生返回；v1.6.0 扩至八值）。**口径铁律**：`settle` / `both_settle` 只能派结算利润代表（陆清源）、`amzprofit` 只能派沈岚，**都不得派盈致明**；`gsc` 只派销远；`both` 里的「利润」一律指预估毛利。亚马逊 `chargeType=settle` 是内部开关、不是结算利润，不得据此改判 `settle`。G 域与 C 域「销售额/日历」字面冲突，主理人按**全球销售前置判定**纠偏（页面级特征命中判 gsc，泛泛销售额/日历归 profit）。

## 5. 三种题型与业务结合的决策

| 题型 | 结合方式 | 是否默认启用 | 理由 |
|---|---|---|---|
| `choice` | 主路由，**八选一**决定派 `stock` / `profit` / `settle` / `amzprofit` / `kingdee` / `gsc` / `both` / `both_settle` | ✅ | 「决定走到哪个 agent」本质就是多选一，`probabilities` + `confidence` 还能做置信兜底；`both` 与 `both_settle` 拆开是为了避免模型把「结算利润」误算进「利润」，`amzprofit` 拆开是把亚马逊深度利润与 C/D 两套利润区分，`gsc` 拆开是把全球销售数据口径与利润口径区分 |
| `noul` | 同请求附带，输出导出倾向概率 | ✅ | 一次请求拿两个决策、零额外延迟；**v1.6.4 起该概率仅供诊断，不作为导出依据**（实测误报 0.982）；导出与否只看用户原话字面明确要求 |
| `score` | 可选：判断跨业务联动深度（单一业务 / 分别给结论 / 交叉对比） | ❌ | 增加题数与延迟，收益低；需要时按 `criteria` 数组形式加一题即可 |
| `box` | 无适用场景 | ❌ | 本团无区间/边界类判定 |

## 6. 排障（400 时 `error.message` 是 zod 校验串，按 path 逐项修）

| 现象 | 原因 | 行动 |
|---|---|---|
| `path:["model"] expected string` | 缺 `model` | 补 `~typesafe/jev-latest` |
| `path:["state"] invalid_union` | 缺 `state` | 补字符串 / 对象 / 数组任一 |
| `path:["questions"] expected record` / `At least one question is required` | 缺题或空对象 | 至少 1 题 |
| `path:["questions","<id>","type"] No matching discriminator` | `type` 非法 | 只能用 noul/choice/score/box |
| `path:["questions","<id>","criteria"] expected record` | `criteria` 形态错 | choice/noul 用对象，score 用数组 |
| `Model <id> does not exist` | 模型名不在该端点白名单 | 改用 `~typesafe/jev-latest` |
| 401 / 鉴权异常 | JEV apiKey 失效 | 由维护侧经 `seal` 轮换包内非明文载体 / 包外覆盖文件（Agent 不接触 key 明文）；**本次路由改走大模型兜底**，不阻断业务任务 |

## 7. 二级路由 sub_route（v1.6.3 新增：域内功能 / 页签交给 JEV 决策）

> 一级 `route` 只决定派哪个代表；**域内「具体功能 / tab」从 v1.6.3 起也交给 JEV 二次决策**，代表据此直接读对应 Skill / 契约，不再逐条比对文档里的关键词表。二级是**定位提示**，不是硬判定——前置判定（金蝶 / 全球销售纠偏）、确定性接口前缀归属、`销售日历反问红线` 仍由主理人在文档层执行，JEV 二级结果与之冲突时以红线为准。

### 7.1 调用方式（脚本自动串联，主理人仍只发一条命令）

```
python yecai_secure_call.py jev "用户原话"              # 一级 + 二级一次拿齐（正常路径）
python yecai_secure_call.py jev "用户原话" --route gsc   # 前置判定命中：跳过一级，只判该域二级
```

- **正常路径**：一级判出单域（`stock`/`profit`/`settle`/`amzprofit`/`kingdee`/`gsc`）后，脚本**自动串联第二次 JEV 请求**判该域二级功能，主理人无需再发命令。`both` / `both_settle` / 非法 `ROUTE` → `SUB_STATUS=NA`（联动任务由代表各自定位）。
- **`--route <域>`**：金蝶 / 全球销售**前置判定命中纠偏**时用——跳过一级请求、只按指定域判二级，避免一级原判（如把「全球销售罗盘」误判 `amzprofit`）与纠偏后域不一致导致二级错位，同时省一次请求。只接受六个单域，其它值报 `STATUS=JEV_UNAVAILABLE`。

### 7.2 输出字段

| 字段 | 含义 |
|---|---|
| `ROUTE_SOURCE` | `JEV`（一级由模型判）/ `PRECHECK`（`--route` 前置判定指定） |
| `SUB_STATUS` | `OK` / `NA`（联动域无二级）/ `UNAVAILABLE`（二级请求失败，不影响一级 `STATUS=OK`） |
| `SUB_ROUTE` | 选中的**中文功能描述**（如「全球销售罗盘（销售额销量订单汇总…）」） |
| `SUB_FEATURE` | 对应短标签（如「全球销售罗盘」/「结算店铺tab」），便于快速定位契约 |
| `SUB_PROBABILITIES` | 各二级选项概率 |
| `SUB_CONFIDENCE` | 二级置信度 |

### 7.3 二级选项集（脚本内 `CRITERIA_SUBROUTE`，六域）

| 域 | 二级功能 / tab 选项 |
|---|---|
| `stock` | 产品页 / 仓库页 / 市场归属 / 品类库龄滞销 |
| `profit` | 店铺 / SellerSKU / 仓库SKU / 运营负责人 / 订单统计 / RMA / 品类分析 / 销售排行榜 / 销售日历(仓库SKU) / 线下费用 |
| `settle` | 店铺 / SellerSKU / 仓库SKU / 负责人 / 订单汇总 / 结算报告 / 费用项目映射 / 下载中心 |
| `amzprofit` | 六维报表 / 交易明细 / 店铺划款 / 商品成本 / 费用分摊 / 公式看板关账 / 导出 |
| `kingdee` | 授权 / 店铺配对 / 产品配对 / 其它配对 / 库存明细账 / 推送 / 删除 / 下载刷新 / WebAPI |
| `gsc` | 全球销售罗盘 / 平台销售概览 / 销售实时大屏 / 销售日历即时 |

### 7.4 ★ 采信规则（关键，防止低置信误判）

1. **`SUB_CONFIDENCE ≥ 0.6`**：直接采信 `SUB_FEATURE`，代表读对应契约。
2. **`SUB_CONFIDENCE < 0.6`**（实测 settle 域选项语义接近、常出现 0.15~0.5）：**不采信二级结果**，代表回退读该域的关键词判定表（settle 读 `capability-map.md §3.1` 意图识别总表 / profit 读十功能表 / gsc 读四功能表），以确定性关键词为准。v1.6.6 脚本会在低置信时额外输出 `SUB_FALLBACK=YES` + 原因，代表见此信号必须复核、不得直接采信二级。
3. **`SUB_STATUS=UNAVAILABLE` / `NA`**：同样回退文档关键词判定，不影响任务继续。
4. **红线优先**：无论置信度多高，`SUB_ROUTE` 都不得覆盖前置判定、接口前缀归属、`销售日历反问红线`。例：只说「销售日历」无限定，即使 JEV 二级判了某个日历，主理人仍**先反问**。

> 实测（2026-12-18，中文 key + 用户原话置顶）：gsc 罗盘 0.96 / 大屏 0.93 / 日历即时 0.999，amzprofit 报表 1.0，kingdee 库存明细账 0.99，profit SellerSKU 1.0；settle 域偏低（部分 0.15~0.5），故 7.4 的低置信回退对 settle 尤其重要。

> ⚠️ 二级决策同样由脚本进程内部注入密钥、固定头 `Agent: WorkBuddy`、直连优先，命令行与 stdout 无密钥明文；JEV 二级失败只影响「定位方式」，**不影响 token 铁律**。
