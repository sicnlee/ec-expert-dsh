---
name: amzprofit-compass
description: "亚马逊利润（Amazon Profit）域能力底座 for 易仓-业财中心专家团。覆盖六维利润报表（店铺/SellerSKU/ASIN/仓库SKU/运营负责人/订单汇总）、交易明细、店铺划款、财务分摊明细、22 类导出、商品成本配置与四套成本口径（costType 1/2/4/5）、线下费用与分摊任务、成本导入，以及利润公式/看板/关账/筛选列配置。所有数字带六要素口径，导出给可点链接，写操作走二次确认 + 前后对比。触发词：亚马逊利润、Amazon 利润、六维报表、SellerSKU/ASIN 利润、costType、商品成本、线下费用分摊、利润公式、关账、利润看板、亚马逊利润导出。"
agent_created: true
---




<!-- DSH-RUNTIME-ADAPTER-v1 -->
> **DSH 运行适配（优先于下文 WorkBuddy 历史表述）**：本技能由全局 DSH 插件提供，不是代理模式或预设。先调用 `skill` 工具加载 `yecai-routing`，读取其中的 `references/dsh-runtime-adapter.md`。业务 token 只存用户本机 `~/.dsh/yecai-center/yecai-runtime-token.local`，由用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」（在弹出窗口输入账号密码，插件自动获取令牌并写入本机）；浏览器自动登录不可用时才在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）；所有 HTTP 只走安全脚本并先 `check`；主理人在已启用本插件的普通会话中用 `subagent` 派生六位业务子智能体，代表以最终回复交付。下文如仍出现 WorkBuddy 的卡片、MCP、TeamCreate、SendMessage 等名称，均按适配文档解释。

# 亚马逊利润域 · amzprofit-compass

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



本 Skill 是业财中心总团**第四个业务域**的能力底座，承载原独立「亚马逊利润专家团」的三域能力（报表 / 成本费用 / 口径看板），现**压缩为单一业务代表** `yecai-amzprofit-representative` 承接。业务细节以 `references/` 契约为准，本文件只做能力摘要、意图识别与统一调用约定。

> **契约状态（v1.4.0 集成）**：15 份契约内化自 `amzprofit-center-v0.3.7`（报表/成本/口径三域 api-contract + pitfalls + field-dictionary + fee-item-map + 四类 operations 契约），已把其中的脚本调用统一改写为总团唯一脚本、引用路径改写为本 Skill。原团 141 端点全实测的结论、口径与陷阱原样保留。

## 1. 域归属判定键（硬判定，最高优先级）

> **只认网关前缀 `/ratel/api/**`（业务）+ `/ratel/export/**`（导出，独立服务 `ec-ratel-export`）**。接口路径在总团脚本里以 `--path /ratel/api/...` / `--path /ratel/export/...` 完整给出。

**与另外三域严格区分（同名术语靠前缀与语境判定，不得互串）**：

| 域 | 网关前缀 | 利润含义 | 关键判定词 |
|---|---|---|---|
| A 库存罗盘 | `/gic/api/**` | 不涉及利润 | 可售天数、周转、补货、滞销 |
| C 多平台利润 | `/mpp/api/**` + `/scs/api/**` | **预估毛利** | 毛利、销售额、品类、排行榜、销售日历、线下费用导入 |
| D 结算利润 | `/mpf/api/**` | **结算利润（平台实际结算单）** | 结算金额、dateType、对账、七页签、导入账单、费用项目映射 |
| **★ 亚马逊利润** | **`/ratel/api/**` + `/ratel/export/**`** | **亚马逊单平台深度利润（六开关口径）** | **亚马逊/Amazon、六维利润报表、SellerSKU/ASIN 利润、costType 1/2/4/5、chargeType、商品成本配置、FBA 进销存、ERP 先进先出、月末加权、费用分摊、利润公式、关账、利润看板、店铺划款、22 类导出** |

> ⛔ **「利润 / 成本 / 费用 / 线下费用 / 关账」是跨域高频同名术语**：用户未点名「亚马逊 / Amazon / ASIN / costType / chargeType / 关账日志」等本域特征时，先判是不是 C 或 D；确认是本域才用 `/ratel/api/**`。**本域 `chargeType=settle` 是亚马逊内部的「结算口径下单/结算」开关，与 D 域「结算利润」不是一回事**。同一句「毛利」跨两域时先问一句，不得默认。

## 2. 六开关模型（解释任何「亚马逊利润」数字的唯一框架）

| # | 开关 | 取值 |
|---|---|---|
| 1 | 期间 | 起止时间（时区 Asia/Shanghai，`yyyy-MM-dd HH:mm:ss`）|
| 2 | 币种 | `ORIGINAL` / `rmb` / `usd` …（换算用小写，原币种大写 `ORIGINAL`）|
| 3 | `chargeType` | `ord` 下单 / `settle` 结算 —— **不问清就取数 = 埋雷** |
| 4 | `costType` | 1 商品成本配置 / 2 FBA 进销存 / 4 ERP 先进先出 / 5 月末加权 |
| 5 | 维度 | 店铺 / SellerSKU / ASIN / 仓库SKU / 负责人 / 订单 |
| 6 | 公式 | 默认系统公式 / 自定义公式（+模板）|

**两个数不可比，只可能是这六项里有不同。** 差异排查按 1→6 顺序逐条划掉，不给「大概是…」的结论。

## 3. 能力分块（三域 → 单一代表）

| 分块 | 覆盖 | 主要契约 |
|---|---|---|
| 报表 | 六维报表（店铺/SellerSKU/ASIN/仓库SKU/负责人/订单汇总）、交易明细、店铺划款、财务分摊明细、22 类导出执行 | `references/report-api-contract.md`（先读 `report-pitfalls.md`）、`field-dictionary.md`、`fee-item-map.md`、`report-export-contract.md` |
| 成本费用 | 商品成本配置与四口径、线下费用项、分摊任务与配置、FBA 批次成本、仓库SKU 成本开关、4 个成本导入入口 | `references/cost-api-contract.md`、`cost-import-contract.md` |
| 口径看板 | 利润公式、看板、关账状态与日志、勾选项/列配置、筛选方案、公司初始化状态 | `references/caliber-api-contract.md` |

四类操作（查询 / 导出 / 导入 / 编辑）的传输规则、回传标准、失败模式不同，各只有一份契约，见 `references/operations/{query,export,import,edit}-contract.md`。派单必须同时写清**分块 + 操作类型**。跨域协作（如「导成本类表」由成本供条件、报表发包）见 `references/operation-matrix.md`。

## 4. 统一调用约定（零第二套脚本 / token）

- **唯一 HTTP 通道**：`skills/yecai-routing/scripts/yecai_secure_call.py`，业务 token 走全团单一包外文件 `~/.dsh/yecai-center/yecai-runtime-token.local`。⛔ **不再使用** `amz_secure_call.py` 与 `amzprofit-runtime-token.local`（原独立脚本/token 已不集成）。
- **业务查询**：`python <包根>/skills/yecai-routing/scripts/yecai_secure_call.py api --host datacenter --path /ratel/api/<接口> --body '<json>'`（`--path` 带完整 `/ratel/api` 前缀；Git Bash 加 `MSYS_NO_PATHCONV=1`）。
- **导出**：`api --host datacenter --path /ratel/export/export/executeExport`（`command.url:true` 同步 OSS 直链；短时连发偶发 9999 → 串行 + ~1 秒退避）。22 类导出枚举见 `references/operations/export-contract.md` §1。
- **导入（multipart）**：`upload --host datacenter --path /ratel/api/<导入接口> --file <本地文件> --filefield <字段名> --fields '<文本字段 JSON>'`；模板可从导出入口下载。
- **写操作**：本包脚本**没有** `--allow-write` 参数（原独立脚本那套声明不继承）。写操作走总团红线：**先说明影响面 → 复述「改什么/能否回退」并停下等用户二次确认 → 确认后提交 → 回查 + 按编辑 6 项 / 导入 7 项回传**。关账、改价、删除类未说明影响面不得执行。
- **固定请求头（硬性规定）**：脚本发出的**所有** HTTP 请求（含 `/ratel/api/**`，以及 userinfo / jev / 下载等全部出口、全部域名）一律由脚本自动带 `Agent: WorkBuddy`，成员不自行拼头、不得遗漏。
- **公司码**：`companyCode` 选填，门禁只认 token；`resolve` 能力不集成，导出若需 company 头走 Phase 0.5 `userinfo --refresh` 自动回填。

## 5. 交付前置（回执不是结果）

- **导出（8 项）**：类型（枚举+中文）/ 六要素口径 / 任务 id+状态 / 文件名 / 大小 / **可点链接** / 有效期；压缩包附包内清单与行数。拿到链接且实际下载验证（HTTP 200 + 字节>0）才算交付。
- **导入（7 项）**：文件名 / 批次 / 状态 / 总·成功·失败行数 / **原文件直链** / **失败报告直链** + 失败原因 TOP N / **是否已落到成本配置页**。
- **编辑（6 项）**：接口 + 对象 id / **字段 before→after** / 回查时间+操作人 / 体检值前后 / 影响面 / **可回退方式**（不可逆须附删前快照）。
- **查询**：六要素齐全 + `total`/合计校验；页脚合计一律 `queryTotal` + `pageTotalType=1`，`*/queryPageTotal` 不纳管、不调、不报。

## 6. 关键实测边界（必须如实转达，详见 report-pitfalls.md 等）

- `costType` 四值（1/2/4/5）销售/数量/平台费/仓储费全等，仅成本列与毛利字段变；`2` 与 `5` 接近但不等，不互顶。
- 改成本/导入后报表**不会立即变**：配置即时生效，历史月报表要等 `refreshHistoryOrderCost` 异步刷新（同日限次，`code.0003`），只说「待刷新任务执行后回查」。
- 交易明细 `costType` 必填，`ORIGINAL` 会被静默切成 USD；订单汇总 ≠ 利润报表（同店同期间差 3.14×，业务确认非缺陷，并列给出不互顶）。
- 看板固定用自定义公式，与报表对比前先把报表切 `profitFormulaType=1`；看板四个端点必带 `inputOptionsConditionList: []`。
- `close-bill/list/{year}` 有状态；「关账是否锁定数据」「改公式是否重算历史」**未证实**，只能写未证实。
- 写/导入类端点原团**仅在 ratel-test 测试环境**验证，生产写需逐次授权；本域集成后按总团二次确认 + 影响面说明执行，未实测生产不得说「已确认」。

## 7. Resources 索引

| 文件 | 内容 | 何时读 |
|---|---|---|
| `references/amz-capability-map.md` | 三域功能摘要、判定词、141 端点覆盖表 | 判定域 / 端点归属 |
| `references/routing-contract.md` | 两步路由、Workflow、状态四档、打回判据 | 派单 / 校验 |
| `references/operation-matrix.md` | 操作 × 域归属、跨分块协作三种情况 | 跨域操作 |
| `references/operations/query-contract.md` | 鉴权、三件套、分页配对、空集判定 | 查询必读 |
| `references/operations/export-contract.md` | 导出入口、22 类型、交付 8 项 | 导出必读 |
| `references/operations/import-contract.md` | 3 入口、模板来源、交付 7 项 | 导入必读 |
| `references/operations/edit-contract.md` | 写前四项、六项回传、生效验证 | 写操作必读 |
| `references/report-api-contract.md` / `report-pitfalls.md` / `report-export-contract.md` | 报表端点/参数/陷阱/导出特化 | 报表取数（pitfalls 先读） |
| `references/field-dictionary.md` / `fee-item-map.md` | 字段字典、四套成本口径、费用项映射 | 口径解释 / 费用构成 |
| `references/cost-api-contract.md` / `cost-import-contract.md` | 成本端点、写影响面、导入模板 | 成本费用 |
| `references/caliber-api-contract.md` | 口径看板端点、冲突排查顺序 | 公式/关账/看板 |
