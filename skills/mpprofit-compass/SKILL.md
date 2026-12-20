---
name: mpprofit-compass
description: "Domain knowledge for Multi-platform Profit (多平台利润), covering TWO independent services in one package: mpp (/mpp/api, six tabs: 店铺/SellerSKU/仓库SKU/运营负责人/订单统计/RMA) and scs (/scs/api, 数据罗盘三页面: 品类分析/销售排行榜/销售日历), PLUS a tenth business feature: Offline Expenses (多平台利润-线下费用, /mpp/api/custom-fee/**) with its own query conditions, add-expense / fee-item-setting write rules, template-based batch import, and dedicated pitfalls. Includes complex nested JSON assembly, per-tab and per-page pitfalls, click-to-detail shapes, 15 mpp + 6 scs export types, both export path prefixes (/hub/export vs /mfc/export) on the unified datacenter.eccang.com domain, shared download-center OSS link flow, and metric glossary. Load this whenever a question involves multi-platform profit data, category analysis, sales ranking, sales calendar, offline expenses, fee items, allocation/shares, import templates, query parameters, gross margin, RMA, exports or download links."
---




<!-- DSH-RUNTIME-ADAPTER-v1 -->
> **DSH 运行适配（优先于下文 WorkBuddy 历史表述）**：本技能由全局 DSH 插件提供，不是代理模式或预设。先调用 `skill` 工具加载 `yecai-routing`，读取其中的 `references/dsh-runtime-adapter.md`。业务 token 只存用户本机 `~/.dsh/yecai-center/yecai-runtime-token.local`，由用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」（在弹出窗口输入账号密码，插件自动获取令牌并写入本机）；浏览器自动登录不可用时才在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）；所有 HTTP 只走安全脚本并先 `check`；主理人在已启用本插件的普通会话中用 `subagent` 派生六位业务子智能体，代表以最终回复交付。下文如仍出现 WorkBuddy 的卡片、MCP、TeamCreate、SendMessage 等名称，均按适配文档解释。

# 多平台利润领域知识（mpp 六 tab ＋ scs 数据罗盘三页面 ＋ 线下费用）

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



本 Skill 是「多平台利润专家团」取数与交付的**唯一知识来源**。所有成员开工前先读本文件，再按角色读对应 reference 全文。

> 命名空间 `mpprofit-*`（C 业务独立）。与库存罗盘（A 业务）`gic-*` / `gic-compass` **零交叉**：接口、字段、口径、枚举、页面行为、token 文件均独立，**严禁互相沿用或套用结论**。

## ★ 双服务路由（第一步，先判功能域再动手）

「多平台利润」业务由**两个独立项目/服务**组成，业务属性相同、打进**同一个专家包**，但接口与参数校验各自独立：

| 服务 | Yapi | 页面功能 | 网关前缀 | 导出入口 | 契约 |
|---|---|---|---|---|---|
| **mpp（利润主表）** | 1134 | 店铺 / SellerSKU / 仓库SKU / 运营负责人 / 订单统计 / RMA **＋ 线下费用（独立功能模块，见第 10 项）** | `/mpp/api/**`（线下费用 = `/mpp/api/custom-fee/**`） | `/hub/export/export/executeExport`（**线下费用不走此导出**） | `api-contract.md`、`tab-*.md`、**`tab-offline-expenses.md`**、`export-contract.md`、`yapi-full.json` |
| **scs（数据罗盘）** | 1141 | **品类分析 / 销售排行榜 / 销售日历** | `/scs/api/**` | `/mfc/export/export/executeExport` | `scs-pages-contract.md`、`scs-export-contract.md`、`yapi-scs-1141.json` |

**铁律**：两套接口、两套 `SearchConditionDto`、两套导出枚举各自独立，**参数组装与校验严禁互相套用**。下载中心两服务**共用**同一套（`systemCode` = `mpp` / `mfc` 并列）。token 与全局红线共用。**导出域名已统一为 `datacenter.eccang.com`**（mpp 与 scs 同域，仅路径前缀 `/hub/export/` 与 `/mfc/export/` 不同）。

> 用户问「品类分析 / 排行榜 / 销售日历」→ 走 scs；问「店铺 / SKU / 运营负责人 / 订单统计 / RMA」→ 走 mpp；问「**线下费用 / 费用项 / 分摊 / 自定义费用项 / 批量导入费用 / 导入模版**」→ 走 **mpp 域但独立的「多平台利润-线下费用」功能**（`/mpp/api/custom-fee/**`，见 `tab-offline-expenses.md`），**不套用 mpp 六 tab 的任何组装校验**。**绝不跨服务套用校验**。
> **★ 归属铁律**：以后其它业务也会叫「线下费用」，**只认接口前缀 `/mpp/api/custom-fee/**` + 菜单组「线下费用导入」**；不是这个前缀就不是本功能。

### 十大功能识别清单（9 大报表分析 + 1 个线下费用管理，内部取数路由用，逐项识别）

**mpp · 利润主表（6）**

1. **店铺** — 图表概览（毛利 / 总收入 / 总支出 / 毛利率）+ 平台·店铺·仓库三维度 +「更多分析」11 维度 × 29 指标；4 个 `USER_ACCOUNT*` 导出。
2. **SellerSKU** — 按平台 SellerSKU 看销量 / 销售额 / 成本 / 费用 / 预估毛利；「商品利润」抽屉（0 请求）；`SELLER_SKU`。
3. **仓库SKU** — 按仓库 / 子 SKU 看利润 + 普通品视图；「产品利润」抽屉（0 请求）；默认视图 `productType=1/2` 触发 `AND 1=2` 返回 0 条；`WAREHOUSE_SKU`。
4. **运营负责人** — 按负责人看利润，切面兜底 8 维度、`sortField` 须下划线物理列；「负责人利润」抽屉（0 请求）；`OPERATIONS_MANAGER`。
5. **订单统计** — 订单级明细，4 端点 + 唯一 1 请求的「详情」；`ORDER_STATISTIC` / `_DETAIL`（`.zip`）。
6. **RMA** — 退款 / 重发 / 退件三子 tab，14+1 端点、各自枚举、`currencyCode` 必传、0 请求无抽屉；6 个 `RMA_*`。

**scs · 数据罗盘（3）**

7. **品类分析** — 按品类看销售 / 利润，3 端点、三页面最宽容；按月时间窗 0 条；`CATEGORY_ANALYSE`。
8. **销售排行榜** — 店铺 / 人员 / 产品三 tab 各 3/3/2 端点，联动销售情况 / Top20 分布 / 每日趋势；**三 tab 绝不共用一套校验**；3 个枚举。
9. **销售日历** — 订单 / 仓库SKU 两 tab 各 4 端点拼二维日期矩阵 + `salesAvg` + `totalData`；最严、`pageTotalType` 字符串 `"1"`；2 个 `.zip` 枚举。

**mpp · 第 10 个业务功能（独立契约，不属于上面六 tab）**

10. **多平台利润-线下费用（线下费用导入）** — `/mpp/api/custom-fee/**`：① 查询（`select-list` 一次返回 10 组值域 / `query-by-page`，6 个查询条件下拉**无独立接口**）② 写操作（添加费用 / 费用项设置 `M_` 开头·总共 30 上限 / **批量导入必须先问店铺 or 仓库SKU 维度** → 拉模版 → 上传 → 自动校验结果）③ **支出填负数**、币种 6 项含 AUD、分摊时间维度月/天。**没有 `executeExport` 导出**，不走 15/6 枚举。完整契约见 `references/tab-offline-expenses.md`。

> **★ 第 10 功能「线下费用」特别声明**：它**属于 mpp 域**（`/mpp/api/custom-fee/**`）但**不是六 tab 之一**，有自己独立的页面、参数体系、值域与写操作链路。⛔ 严禁把下方「组装坑 1~9」「跨服务差异表」「导出 15/6 枚举」套到线下费用；它的查询体没有 `currencyCode` / `viewType` / `dimension` / `sortField` / `pageTotalType` / `inputOptionsConditionList`，`timeCondition` 也没有 `timeZone`。落手册见 `references/tab-offline-expenses.md`。
> 逐功能的接口、逐字 body、逐条件校验见下方「快速路由」与 `references/` 对应契约。

## ⛔ 两条铁律（最高优先级，任何情况不得破）

1. **绝对禁止数据库 SQL**。
   运行时取数（含导出）**只能走 HTTP 接口**：查询 `POST https://datacenter.eccang.com/mpp/api/<path>`（mpp）或 `POST https://datacenter.eccang.com/scs/api/<path>`（scs）；导出 `POST https://datacenter.eccang.com/hub/export/export/executeExport`（mpp）或 `POST https://datacenter.eccang.com/mfc/export/export/executeExport`（scs）；＋共用的下载中心接口。
   Hologres / 数据库资料**仅是字段含义 / 指标口径 / 数据分布的补充**，用于把自然语言翻成正确参数、把返回值解释准确，**不是查数通道**。专家包内不得出现任何 SQL 查询能力、数据库连接串、账号或密码。
2. **token 因用户而异，只在 DSH 用户本机，绝不内置进专家包**。唯一必需凭据是用户 SSO JWT（`ECCANG_JWT`），由用户在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）保存；Agent 不得在对话中引导用户粘贴 / 提供 / 索取 token、不得复述其明文。
   - **本机凭据文件缺失时**，只提示用户在自己的终端运行 `yecai_secure_call.py configure`；脚本把用户 SSO JWT 保存到 DSH 用户级文件（对应请求头 `x-access-token` 与 `x-project-token-v2`，当前同值）；`companyCode` / `userId` **选填、可留空、不索取**。**绝不从专家包内读取、绝不猜测、绝不复用其他用户的值，Agent 不得在对话中引导用户填写 / 粘贴**。
   - 两套头**名字不同，值同源**：业务接口（`mpp/api`、`scs/api`、`hub/export`、`mfc/export`）用 `x-access-token` + `x-project-token-v2`；下载中心（`download-center-api`、`base-api`）用 `Authorization: Bearer <由安全脚本内部注入>` + `company: <companyCode>`。
   - **本地用户级凭据，后续优先读取**：凭据由用户在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）录入，脚本写到**包外用户级文件** `~/.dsh/yecai-center/yecai-runtime-token.local`（`companyCode` / `userId` 选填，可留空）；此后每次任务**优先从该文件读取**、不再向用户索取，由安全脚本内部读取，绝不把值下发或拼进命令。**token 过期（401 / 中文鉴权异常）时必须停下，提示用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure），不得在对话中引导粘贴 / 提供 token**。
   - **失效兜底**：接口返回 401 / 登录态过期 / 中文鉴权异常（含 scs 的 `9999 token过期`）时，立即停止取数，提示用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure），然后重新发送原问题；不得在对话中引导用户粘贴 / 提供 token。
   - **★ 全团公共能力**：`companyCode` / `userId` 由主理人在门禁通过后执行 `yecai_secure_call.py userinfo` 从 SSO `getUserInfo` 自动取回并回填（完整档案存包外 `yecai-user-info.local`，客户询问账号信息时用 `--show` 读取），**本 Skill 不再向用户索取这两个值**；下载中心若报 `MISSING_COMPANY_CODE` 先跑 `userinfo --refresh`。契约见 `../../yecai-routing/SKILL.md` Phase 0.5。
    - **★ 凭据运行时零回显**：本 Skill 所有 HTTP 请求统一通过 `../../yecai-routing/scripts/yecai_secure_call.py api` 发出；`references/` 里的请求头示例**仅作字段说明，不是运行时指令**。⛔ 禁止 `cat` 凭据文件、禁止自行拼带 `Authorization` / `x-access-token` 头的 curl 命令（工具调用命令会被界面回显，等同泄露）。
   - 本 Skill 及所有 reference 中只有 `$TOKEN` / `<JWT>` 占位符，**不含任何明文 token、不含任何带签名的静态 OSS 样本链接**；token 绝不写进专家包任何文件、绝不硬编码、绝不内置进提示词或脚本。

**其余红线**：③导出是生产写操作，执行前确认用户确实要下载；④业务隔离，只认 `mpprofit-*`；⑤各 tab / 各页面严禁共用一套组装校验，跨服务更严禁。

## References 索引

| 文件 | 内容 | 谁必读 |
|---|---|---|
| `references/api-contract.md` | **总纲**：请求入口与鉴权、`SearchConditionDto` 统一对象、六 tab 差异总表、五类隐形必传、点击详情三形态、数值互校、组装坑与排障清单 | 全员（尤其 `mpprofit-query-architect` / `mpprofit-api-executor`） |
| `references/tab-shop.md` | 店铺 tab（图表概览页）：4+2 接口、`dimension` 3 值、`viewType` 11 维度 / `indexFields` 29 指标、更多分析、5 个 500 坑 | 参数架构师 / 取数 |
| `references/tab-sellersku.md` | SellerSKU 列表页：`page`+`queryTotal`、6 下拉 / 4 inputType、5 timeType、`viewType` 可选、商品利润抽屉 | 参数架构师 / 取数 |
| `references/tab-warehousesku.md` | 仓库SKU 列表页：9 下拉、普通品视图 `dimension` 3 值、`productType` × `dimension` 的 `AND 1=2` 坑、产品利润抽屉 | 参数架构师 / 取数 |
| `references/tab-operationsmanager.md` | 运营负责人列表页：`@AutoFillFields` 切面兜底 8 维度、`sortField` 下划线物理列坑、负责人利润抽屉、设置负责人是跨业务外链 | 参数架构师 / 取数 |
| `references/tab-orderstatistic.md` | 订单统计：4 端点、点击详情 1 请求 `/detail`、默认/精确模式、缺 `timeCondition` NPE、2 个导出枚举 | 参数架构师 / 取数 |
| `references/tab-rma.md` | RMA 退款/重发/退件：14+1 端点、三子 tab 各自枚举、`currencyCode` 必传、`<choose>` 白名单、重发 `queryTotal` 不可复现、0 请求无抽屉 | 参数架构师 / 取数 |
| **`references/tab-offline-expenses.md`** | **第 10 功能「多平台利润-线下费用」**：意图识别卡（归属键 `/mpp/api/custom-fee/**`）、6 查询条件 + 10 组值域、添加费用 / 费用项设置写规则、批量导入三步与两份模版结构、写操作三道闸、multipart 上传能力缺口、未验证项 | **利润代表必读**（凡问线下费用 / 费用项 / 分摊 / 导入模版） |
| `references/export-contract.md` | **mpp** 导出 / 下载全链路：15 项 `exportType`↔`exportCondition` 字典、**24 个 UI 下载入口完整映射**、`/hub/export/export/executeExport`、下载中心接口、OSS 链接形态、xlsx/zip 结构、排障表 | `mpprofit-export-delivery`（+主理人） |
| `references/yapi-full.json` | Yapi project/1134 的 **18 个接口定义原文**（mpp）；多处漏字段/与实测不符，一律以实测与上述手册为准 | 需要核对原始定义时 |
| `references/scs-pages-contract.md` | **scs 数据罗盘三页面主契约**：19 个真实端点、三页面逐字基准 body、逐条件实测校验、★与 mpp 的跨服务差异表、`SearchConditionDto`、日历矩阵结构、组装 SOP、专属排障 | 全员（尤其 `mpprofit-query-architect` / `mpprofit-api-executor`） |
| `references/scs-export-contract.md` | **scs 导出 / 下载中心 / OSS 契约**：`/mfc/export/export/executeExport`、6 项 `exportType`、★★「下载历史」与 mpp 完全相反、共用下载中心、文件名、排障与运行时规范 | `mpprofit-export-delivery`（+主理人） |
| `references/yapi-scs-1141.json` | Yapi project/1141 的 **17 个接口定义原文**（scs）；存在 `/api/` 脏前缀与漏收录 2 个 `-char` 端点，一律以 `scs-pages-contract.md` 实测为准 | 需要核对原始定义时 |

> 契约均来自生产页面逐页签实地点选 + 逐个接口/查询条件真实请求验证 + Yapi / 页面 / 源码三方对照（mpp 六 tab ＋ scs 三页面，合计 241+ 个真实用例）。**第 10 功能线下费用**：查询侧为浏览器逐控件实测，写侧 / 导入侧为业务方口述与两份 `.xls` 模版实体（接口行为未经实测，待验证项已在 `tab-offline-expenses.md` §8 如实标注）。验证档案与底层框架/Nacos 资料**不进专家包**（运行时不需要、且含过程数据）。

## 快速路由（页面 → 接口 → 导出类型）

### mpp 六 tab（`/mpp/api/**` → `/hub/export/**`）

| tab | 主要查询接口 | `exportType` |
|---|---|---|
| 店铺（图表概览页） | `user-account/queryOverview` + `queryDetail` + `queryDynamicField`(Yapi未收录) + `queryMoreAnalysis` | `USER_ACCOUNT` / `_PLATFORM` / `_WAREHOUSE` / `_MORE_ANALYSIS` |
| SellerSKU | `seller-sku/page` + `queryTotal` | `SELLER_SKU` |
| 仓库SKU | `warehouse-sku/page` + `queryTotal` | `WAREHOUSE_SKU` |
| 运营负责人 | `operations-manager/page` + `queryTotal` | `OPERATIONS_MANAGER` |
| 订单统计 | `order-statistic/page` + `queryTotal` + `detail`(+`detailTotal`) | `ORDER_STATISTIC` / `ORDER_STATISTIC_DETAIL` |
| RMA 退款/重发/退件 | `rma-{refund,resend,return}/queryPage` + `queryTotal`（+公共 `common/rmaStatus/list`） | `RMA_*` 6 项（3 明细 + 3 汇总） |

### scs 三页面（`/scs/api/**` → `/mfc/export/**`）

| 页面 / tab | 主要查询接口 | `exportType` |
|---|---|---|
| 品类分析 | `category-analyse/{page, queryTotal(ptt=0/1), char}` | `CATEGORY_ANALYSE` |
| 销售排行榜 - 店铺 | `ranking-list-user-account/{view-list, view-list-ratio, view-list-by-days}` | `RANKING_LIST_USER_ACCOUNT` |
| 销售排行榜 - 人员 | `ranking-list-human/{view-list, view-list-ratio, view-list-by-days}`（`dimension:"seller"` 硬必传） | `RANKING_LIST_HUMAN` |
| 销售排行榜 - 产品 | `sales-ranking/{product-page, product-queryTotal}` | `SALES_RANKING_PRODUCT` |
| 销售日历 - 订单 | `sale-calendar-order/{order, order-detail-date, order-total, order-char}` | `SALE_CALENDAR_ORDER`（`suffix:"ZIP"`） |
| 销售日历 - 仓库SKU | `sale-calendar-sku/{sku, sku-detail-date, sku-total, sku-char}` | `SALE_CALENDAR_WAREHOUSE_SKU`（`suffix:"ZIP"`） |

### mpp · 线下费用（第 10 功能，`/mpp/api/custom-fee/**`，**不走 `executeExport`**）

| 动作 | 接口 | 关键参数 |
|---|---|---|
| 取全部下拉值域（初始化一次） | `custom-fee/select-list` | `{}` → 10 组 `optionType`，6 组供查询条件下拉 |
| 列表查询 | `custom-fee/query-by-page` | `selectOptionsConditionList` 固定 6 项 + `timeCondition` + `pageNo/pageSize` |
| 费用项配置（弹窗） | `custom-fee/fee-item-list` | `{}` |
| 拉导入模版（**先问维度**） | `custom-fee/upload-fee-task-template` | `{"costType":"user_account"}` / `{"costType":"warehouse_sku"}` |
| 上传导入（**multipart，能力待启用**） | `custom-fee/upload` | `costType` + `file`(binary)；成功后**自动校验结果** |

> ⚠️ 查询 / 表单里维度字段叫 `feeDimension`，**导入接口里叫 `costType`**（取值同为 `user_account` / `warehouse_sku`）。详见 `references/tab-offline-expenses.md`。

> mpp 所有路径 = `/mpp/api/` + 上表业务路径；scs 所有路径 = `/scs/api/` + 上表业务路径。内部 Feign 路径（`http://mpp-hologres/...` 等）**不是**对外路径，专家只用网关前缀。
> ⚠️ 网关的 `mpp-api` 前缀与导出枚举的 MPP 分组只是**路由/导出元数据**，不是利润业务接口/条件/口径，严禁据此推断业务细节。
> ⚠️ scs 的 Yapi 1141 有 `/api/` 脏前缀（拼成 `/scs/api/api/...` → 9999），且漏收录 `order-char` / `sku-char` 两个端点，一律用上表实测路径。

## 统一请求对象（两套，逐字可复刻，严禁混用）

```jsonc
// 【mpp】SellerSKU / 仓库SKU / 运营负责人 / 订单统计 的列表页骨架（各 tab 下拉项与附加字段不同）
{
  "selectOptionsConditionList": [{"selectType":"platform","selectValue":[]}, ...],
  "inputOptionsConditionList": [{"inputType":"productSku","inputValue":[]}],
  "timeCondition": {"timeType":"payTime","timeZone":"+8","startTime":"2026-11-28 00:00:00","endTime":"2026-12-04 23:59:59"},
  "currencyCode": "RMB",
  "sortField": "saleQty", "sortOrder": "desc",
  "pageTotalType": 1, "pageNo": 1, "pageSize": 20
}
```
```jsonc
// 【scs】品类分析 / 销售排行榜 / 销售日历 骨架（逐页基准 body 见 scs-pages-contract.md）
{
  "timeCondition": {"timeType":"payTime","timeZone":"+8","startTime":"2026-11-28 00:00:00","endTime":"2026-12-04 23:59:59"},
  "selectOptionsConditionList": [{"selectType":"platform","selectValue":[]}, ...],
  "inputOptionsConditionList": [{"inputType":"platformSku","inputValue":[]}],
  "currencyCode": "RMB",
  "pageNo": 1, "pageSize": 20,
  "sortField": "...", "sortOrder": "desc",
  "pageTotalType": 1,          // 品类/产品榜：数字；★销售日历：字符串 "1"
  "convertOrder": "1",         // 仅销售日历
  "dimension": "seller"        // 仅人员榜，硬必传
}
```
```
POST https://datacenter.eccang.com/mpp/api/<path>      （mpp）
POST https://datacenter.eccang.com/scs/api/<path>      （scs）
Content-Type: application/json
x-access-token: <本机凭据文件运行时注入>
x-project-token-v2: <同上>
```
返回外壳：`{"code":"200","message":"true","data":...,"timestamp":...,"copyright":"ECCANG","requestId":...}`；业务失败 `code=eccang.error.code.9999`、`message` 中文异常、`data=null`（**HTTP 仍可能是 200**）。

- **mpp 一次「搜索」= `page` + `queryTotal` 成对发出且 body 完全相同**（仅路径不同）；店铺 tab 例外（`queryOverview` + `queryDetail`）。
- **scs 品类分析** = `page` + `queryTotal(ptt=0/1)` + `char`；**排行榜**三 tab 各 3/3/2 个端点；**销售日历**每 tab 4 个端点拼日期矩阵。
- mpp 切 tab 初始化必带：`POST /mpp/api/custom-fee-item/list`（body `{}`，**Yapi 未收录**）＋ `/hub/api/common/select/list` ＋ `/hub/api/common/userAccount/list` ＋ `/hub/api/page-columns/getConfig`（`pageKey` 各 tab 不同）。scs 初始化为同类的 hub 下拉 / 更新时间 / `getConfig` 公共请求，非 scs 业务接口。

## ★ 组装坑（mpp 跨 tab 共性，务必逐条检查）

> 以下 1~9 条**只适用 mpp 六 tab**。scs 三页面校验严格度完全分化，见 `references/scs-pages-contract.md` §2 / §7 / §8，**严禁套用本表**；**第 10 功能「线下费用」同样严禁套用本表**（独立参数体系，见 `references/tab-offline-expenses.md`）。

1. **★ 缺 `timeCondition` / `startTime` → 200 但静默放宽时间范围（最危险）**：SellerSKU total 1940→8466、仓库SKU 1499→6315、运营负责人 489→1132、RMA 29→2770。**必须显式带完整时间范围**，并在报告回显条件。
2. **缺 `currencyCode`**：店铺 → **500**；SellerSKU/仓库SKU/运营负责人/订单统计 → 200 静默；**RMA → 9999**（最严格）。导出同样生效。
3. **`viewType` 语义逐 tab 不同**：店铺 `queryMoreAnalysis` **必传**（缺/空/非法 → 500，Yapi 漏列）；SellerSKU/仓库SKU 可选；运营负责人**不传**（`@AutoFillFields` 切面兜底 8 维度再 `transViewType` 转下划线）；订单统计/RMA 传字符串 → 9999 反序列化错。
4. **`dimension` 语义逐 tab 不同**：店铺 3 值 `userAccount` / `platform` / **`warehouseCode`**；仓库SKU 3 值 `""`/`warehouseSkuUnNormal`/`subSku`（普通品视图开关），默认视图下 `productType=1/2` 触发 `AND 1=2` 返回 0 条；运营负责人/订单统计/RMA 无此字段（传了被忽略）。
5. **`sortField` 必须用合法值**：非法字段直拼 PG SQL → 9999；运营负责人**连合法 VO 驼峰字段名也 9999**，须用下划线物理列或 SQL 别名；RMA 走 `<choose>` 白名单（非法/空串 9999）。
6. **`pageTotalType`**：店铺影响 `records` 条数；其余 tab **只作用 `queryTotal`**（0=当前页 / 1=所有页）；RMA 退款/重发是字符串 `"1"`、退件是数字 `1`。
7. **币种 6 选 6，含 AUD 合法**（与 A 库存罗盘业务**相反**，属业务隔离实证）；RMA 下拉特殊值 `RMA` 不可作查询币种。
8. **Yapi `required` 大多实测可缺且 200**，与实际行为不一致；以实测与各 tab 手册为准。`page` 的 `records` 恒 20 条。
9. **导出 body 与查询 body 结构不同**：详见 `references/export-contract.md`，尤其 `USER_ACCOUNT_WAREHOUSE` 的 `dimension="warehouseCode"` 与 `USER_ACCOUNT_MORE_ANALYSIS` 三件套。

## ★★ 跨服务差异（mpp ↔ scs，最容易踩坑，生成参数前必读）

| 维度 | mpp 六 tab | scs 三页面 |
|---|---|---|
| **缺 `timeCondition`** | **200 静默放宽时间范围（最危险）** | **NPE `9999`**（排行榜 / 日历）；仅品类分析 200 |
| 缺 `currencyCode` | 店铺 500 / RMA 9999 / 列表页多为 200 | 品类·产品 200 静默；**人员·店铺·日历 9999** |
| 非法 / 缺 `sortField` | 直拼 PG SQL → 9999 | 同，但**白名单集合按功能域不同**（产品榜连 `saleQty`/`totalRevenue` 都 9999） |
| 按月时间 `yyyy-MM` | — | 品类 200 但 **0 条**；日历 **9999** |
| `pageTotalType` | 数字 | 品类/产品：数字；**销售日历：字符串 `"1"`** |
| `selectValue`/`inputValue` 非数组 | 按 tab 各异 | **三页面一律 9999**（ArrayList 反序列化失败） |
| 导出入口（域名已统一 `datacenter.eccang.com`） | `/hub/export/export/executeExport` | **`/mfc/export/export/executeExport`** |
| **「下载历史」** | 只开 dialog，**不发** `executeExport` | ★ **点「确认」真的重新发一次**（`downloadType:"1"`） |
| 下载中心 | 同一套 | **同一套**（`systemCode` mpp / mfc 并列） |

> **校验严格度分化**：品类分析最宽容（非法币种静默回退）；人员/店铺榜 `dimension` 硬必传 + 严币种；产品榜币种宽容但 `sortField` 白名单极严；销售日历最严（缺币种 / `timeZone='xyz'` / 按月 / 非法 `pageTotalType` 皆 9999）。**三个排行榜 tab 绝不共用一套校验**。

## ★ 点击具体数据 → 详情（mpp 三形态，用户点名不可漏）

| tab | 点击对象 | 标题 | 网络请求 | 数据来源 |
|---|---|---|---|---|
| SellerSKU | 第一列 SellerSKU 值 | **商品利润** 抽屉 | **0** | `seller-sku/page` 的 `records` 对应行 |
| 仓库SKU | 第一列仓库SKU 值 | **产品利润** 抽屉 | **0** | `warehouse-sku/page` 的 `records` 对应行 |
| 运营负责人 | 第一列负责人名 `<a>` | **负责人利润** 抽屉 | **0** | `operations-manager/page` 的 `records` 对应行 |
| 订单统计 | 每行「详情」链接 | 订单详情面板 | **1** | `POST /mpp/api/order-statistic/detail`（强制 `exactInputMatch=true`） |
| RMA 三子 tab | 逐单元格实测 | **无抽屉** | **0** | 无（`queryDetail` 是导出明细查询，不是点击详情） |

> 前 3 个列表 tab 的详情是**纯前端抽屉、零请求**，抓包看不到；**不要编造详情端点**，直接取列表行渲染。第二列「产品」格的 `sku_copy` 是复制组件，不是详情入口。
> **scs 三页面的「点击具体数据 → 详情」行为未单独验证**，不要臆造详情端点；需要下钻时按 `scs-pages-contract.md` 的页面基准接口取数并如实说明边界。

## 导出交付最短路径

### mpp（15 项已全量端到端实测）

```
① POST /hub/export/export/executeExport   （两层 /export！body 仅 exportCondition + exportType）
   ← data = uniqueId（32 位 hex，★是下载中心任务 ID，不是 OSS 链接）
② 轮询 / 查列表直到 status=已完成
   POST https://download-center-api.eccang.com/api/v1/download-center/task
   body {"page":1,"page_size":20,"user_id":<userId>}  → data[].fileOssUrl 直出
   或 POST https://base-api.eccang.com/api/v1/download-center/task/<uniqueId>（空 body）
③ 从【当前任务】data[].fileOssUrl 取带签名链接（绝不返回静态样本）
④ 纯净 GET 自检（★不要带 Content-Type，带则 403）→ 把链接随数据结果一起返回客户
```
- 下载中心鉴权头换成 `Authorization: Bearer <由安全脚本内部注入>` + `company: <companyCode>`，与业务接口两套头名字不同、值同源。
- **15 = 会生成文件的 `exportType` 枚举数；20 = 用户按 9 个页面分组数出的 UI 下载入口；真实菜单 24 项 = 15 新导出 + 9「下载历史」类（只开 dialog 不发 executeExport）**。逐项映射见 `references/export-contract.md` §4.3。
- **3 处真实文案出入**：RMA 三子 tab 菜单是「订单汇总 / 订单明细」且**两项都导出**（汇总=`RMA_*_TOTAL`、明细=`RMA_*`，套「历史不导出」惯性会漏 3 个 `*_TOTAL`）；「更多分析」是独立 dialog → `USER_ACCOUNT_MORE_ANALYSIS`；店铺「平台/店铺/仓库」维度下拉共用菜单 → 3 个 `USER_ACCOUNT*`。
- 13 项是单 `.xlsx`；**订单统计 2 项是 `.zip`**（内含 1 个 xlsx）。

### scs（6 项已全量端到端实测，入口不同）

```
① POST https://datacenter.eccang.com/mfc/export/export/executeExport
   头：x-access-token + x-project-token-v2（★不是下载中心的 Bearer+company，套用 → 9999 token过期）
   body: {"exportCondition": {<该页完整查询条件>, "downloadType":"0"},
          "exportType": "<6 枚举之一>", "suffix":"ZIP"(仅销售日历两 tab)}
   ← data = 32hex uniqueId（任务 ID，不是链接）
②③ 与 mpp【共用同一套下载中心】：列表 / 单任务轮询到「已完成」→ 取当前任务 fileOssUrl
④ 纯净 GET 自检（带 Content-Type → 403）→ 把链接随数据结果一起返回
```
- **6 枚举**：`CATEGORY_ANALYSE` / `RANKING_LIST_USER_ACCOUNT` / `RANKING_LIST_HUMAN` / `SALES_RANKING_PRODUCT` / `SALE_CALENDAR_ORDER` / `SALE_CALENDAR_WAREHOUSE_SKU`；4 个 `.xlsx` + 销售日历 2 个 `.zip`。
- ★★ **「下载历史」与 mpp 完全相反**：mpp 只开 dialog 不导出；**scs 点「确认」会真的重新发一次 `executeExport`，`downloadType:"1"`**，生成文件名带「（历史）」的新任务。套用「历史不导出」惯性会漏整条链路。
- 详见 `references/scs-export-contract.md`。
- 交付物 = 数据结果 + 建议 + 行动路径 + **具体下载文件 OSS 链接**（含 fileName / 大小 / 是否 zip）+ 链接有效期提醒。

## 口径速查（解释指标前必看）

- **预估毛利 = 总销售额 − 总成本 − 总费用**；**预估毛利率 = 预估毛利 / 总销售额 × 100%**。
- 费用分项：线下费用汇总、采购成本（含退货）、采购运费/税费、头程运费/税费、平台运费、支付手续费、平台手续费、FBA 费用、平台补贴费、税费、包材费用、派送运费、其他费用等，各 tab 命名略异，以响应字段为准。
- **数值互校（sanity check，非编数依据）**：mpp 全业务毛利 **9,540,264.794**、总销售额 **23,659,174.891**、总支出 14,118,910.097、毛利率 40.32% —— 在店铺/SellerSKU/仓库SKU/运营负责人四个 tab 完全一致；前 20 条求和与「当前页汇总」逐项吻合。**scs 品类分析独立互校**：所有页总计 7,141 / ¥24,078,914.689 == `queryTotal(ptt=1)`；`ptt=0` == 前 20 条之和 7,101。两套数值不互推。
- 「当前页汇总」≠「所有页汇总」：后者是独立 `queryTotal`，字段名带 `*Total` 后缀。
- **scs 销售日历**返回 `records[dataId][mappingDate]` 二维日期矩阵 + `salesAvg` 均值项 + `totalData` 按日总计；仓库SKU tab 不统计当日数据、仅支持近 6 个月。排行榜三 tab 为「销售情况 / 销售分布 Top20 / 每日销售趋势」三块联动，与 mpp 毛利口径不同，不要套用毛利率公式。
- `currencyCode` 只改金额、不改销量；6 币种含 **AUD 合法**。
- **RMA 重发 `queryTotal` 在 `pageTotalType≠1` 时结果不可复现**（子查询无 ORDER BY 就 LIMIT，同一 body 连跑 6 次 6 个值）→ 只取所有页汇总。
- 必须按 `companyCode` 隔离（页面埋点 `ntaycoee` ↔ 库 `ntaycoe`，口径说明用，不是查数入口）；遗留宽表状态端点须显式 `companyCode=ntaycoe`。
- 无历史快照能力时不要凭空下「环比 / 趋势」结论；时间对比只能靠换 `timeCondition`。

## 排障速查

| 现象 | 原因 / 行动 |
|---|---|
| 缺 `timeCondition` 后数据条数暴涨 | 静默放宽到全量 → 补完整 `startTime`/`endTime` |
| 店铺 500 | 缺 `currencyCode` / 缺或非法 `viewType` / 非法 `sortField` |
| RMA 9999 | 缺 `currencyCode`、非法/空 `sortField`、退件直连内部端点 |
| 业务 `9999` 但 HTTP 200 | 非法字段直拼 PG SQL / 反序列化错 → 按本 tab 手册换合法值 |
| 订单统计 9999 NPE | 四个端点首行 `timeCondition.setConverted(false)` 无判空 → 至少传 `{timeZone}` |
| 仓库SKU 返回 0 条 | 默认视图 `dimension:""` + `productType=1/2` 触发 `AND 1=2` → 切 `warehouseSkuUnNormal` |
| 导出任务 `处理失败` | 读 `remark`：`USER_ACCOUNT_WAREHOUSE` 用 `dimension="warehouseCode"`；`USER_ACCOUNT_MORE_ANALYSIS` 补 `viewType+indexFields+exportFields` + `isDynamic=true` |
| GET OSS 链接 403 | 去掉 `Content-Type`；或链接过期重新取当前任务链接 |
| 点下载一直「准备中」 | 查下载中心 `status` + `remark`；失败按上条修 body 重试一次 |
| 操作列是 `--` | `fileOssUrl` 为空（OSS 上传失败）→ 重导 |
| `未配置的导出类型` | `exportType` 拼错或用错服务 → mpp 对照 15 枚举、scs 对照 6 枚举逐字检查 |
| **scs `9999` NPE** | 缺 `timeCondition` → scs 是 NPE 9999（mpp 是 200 静默放宽），补完整时间范围 |
| **scs `9999 For input string`** | 日历 `timeZone='xyz'` → 必须能 parse 成数字 |
| **scs `9999 ... ArrayList`** | `selectValue`/`inputValue` 传了非数组 → 改成 `[]` |
| **scs `9999 No static resource`** | 用了 Yapi 脏路径 `/scs/api/api/...` → 去掉多余 `/api/` |
| **scs `9999 token过期`** | 用 `Bearer`+`company` 打了 scs 导出 → 换回 `x-access-token`+`x-project-token-v2` |
| **scs 品类分析返回 0 条** | 用了按月 `yyyy-MM` 时间窗 → 改完整 `startTime`/`endTime` |
| 401 / 中文鉴权异常 | 必须停下，提示用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure）后才能继续（由平台更新本机凭据文件）；不得在对话中引导粘贴 / 提供 token |
| 生产 `mpp-hologres` 瞬断 | 放慢重跑 / 单独重试，不要改走 SQL |

## 与 A 业务（库存罗盘）零交叉声明

| 维度 | A 库存罗盘 | C 多平台利润（本 Skill） |
|---|---|---|
| 命名空间 / Skill | `gic-*` / `gic-compass` | `mpprofit-*` / `mpprofit-compass` |
| 网关前缀 | `/gic/api/` | `/mpp/api/`（mpp）＋ `/scs/api/`（scs） |
| token | 全团统一 `~/.dsh/yecai-center/yecai-runtime-token.local` | **因用户而异，一次填写存入包外本地文件、后续优先读取**；首次授权由本地 `yecai_secure_call.py configure`收集并写入 `~/.dsh/yecai-center/yecai-runtime-token.local` |
| 核心口径 | `dayType` 可售天数 7d/14d/30d/90d | mpp：`timeCondition` + `viewType`/`dimension`；scs：`timeCondition` + `dimension`/`convertOrder`/`pageTotalType` |
| 导出枚举 | GIC 导出枚举 | mpp `MppExportTypeEnum`（18 项 / 页面 15 项）＋ scs 8 项 / 页面 6 项 |
| AUD 币种 | **不可用** | **合法** |
| 维度白名单 | 不同 | mpp `platform`/`userAccount`/`warehouseCode`；scs `seller`/`purchase`/`develop`/`productSku` 等 |

> 严禁把 A 的字段、口径、导出枚举、页面行为套用到 C；反之亦然。
