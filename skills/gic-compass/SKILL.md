---
name: gic-compass
description: "Domain knowledge for the Inventory Compass (库存罗盘 / ec-saas-gic): API contracts, complex JSON parameter assembly rules, drill-down paths, export/download-center OSS link flow, and Hologres field glossary. Load this whenever a question involves inventory compass data, query parameters, exports or download links."
---




<!-- DSH-RUNTIME-ADAPTER-v1 -->
> **DSH 运行适配（优先于下文 WorkBuddy 历史表述）**：本技能由全局 DSH 插件提供，不是代理模式或预设。先调用 `skill` 工具加载 `yecai-routing`，读取其中的 `references/dsh-runtime-adapter.md`。业务 token 只存用户本机 `~/.dsh/yecai-center/yecai-runtime-token.local`，由用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」（在弹出窗口输入账号密码，插件自动获取令牌并写入本机）；浏览器自动登录不可用时才在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）；所有 HTTP 只走安全脚本并先 `check`；主理人在已启用本插件的普通会话中用 `subagent` 派生六位业务子智能体，代表以最终回复交付。下文如仍出现 WorkBuddy 的卡片、MCP、TeamCreate、SendMessage 等名称，均按适配文档解释。

# 库存罗盘（GIC）领域知识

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



本 Skill 是「库存罗盘专家团」取数与交付的**唯一知识来源**。所有成员开工前先读本文件，再按角色读对应 reference 全文。

## ⛔ 两条铁律（最高优先级，任何情况不得破）

1. **绝对禁止数据库 SQL**。
   运行时取数（含导出）**只能走 HTTP 接口**：`POST https://datacenter.eccang.com/gic/api/<path>`（查询）与 `POST https://datacenter.eccang.com/hub/export/export/executeExport`（导出）＋下载中心接口。
   Hologres 库表资料（`references/hologres-schema.md`）**仅是字段含义 / 指标口径 / 数据分布的补充**，用于把自然语言翻成正确参数、把返回值解释准确，**不是查数通道**。专家包内不得出现任何 SQL 查询能力、数据库连接串、账号或密码。
2. **DSH 本地凭据，运行时由安全脚本内部读取，绝不内置进专家包**。
   - 唯一必需凭据是用户 SSO JWT（`ECCANG_JWT`）。由用户在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）写入 DSH 用户级文件，仅存本机、不随专家包分发。Agent **不得在对话中引导用户粘贴 / 提供 / 索取 token、不得复述其明文**。
   - `gic/api`、`hub/export` → 两个头 `x-access-token` + `x-project-token-v2`（值相同，用户 SSO JWT）
   - `download-center-api`、`base-api` → `authorization: <同一 JWT>` + `company: <companyCode>`
   - 两套头名字不同，值同源。
   - **持久存储**：用户在自己的终端运行 `yecai_secure_call.py configure` 后，脚本把凭据写到**用户级文件** `~/.dsh/yecai-center/yecai-runtime-token.local`（`companyCode` / `userId` 选填，未提供则由 `userinfo` 回填）。该文件在专家包目录之外，**不会随 zip 分享包泄露**。
   - **复用**：此后每次任务自动读取该文件，不再向用户索取；由安全脚本内部读取，绝不把值下发或拼进命令。
   - **★ 全团公共能力**：`companyCode` / `userId` 由主理人在门禁通过后执行 `yecai_secure_call.py userinfo` 从 SSO `getUserInfo` 自动取回并回填（完整档案存包外 `yecai-user-info.local`，客户询问账号信息时用 `--show` 读取），**本 Skill 不再向用户索取这两个值**；下载中心若报 `MISSING_COMPANY_CODE` 先跑 `userinfo --refresh`。契约见 `../../yecai-routing/SKILL.md` Phase 0.5。
    - **★ 凭据运行时零回显**：本 Skill 所有 HTTP 请求统一通过 `../../yecai-routing/scripts/yecai_secure_call.py api` 发出；`references/` 里的请求头示例**仅作字段说明，不是运行时指令**。⛔ 禁止 `cat` 凭据文件、禁止自行拼带 `Authorization` / `x-access-token` 头的 curl 命令（工具调用命令会被界面回显，等同泄露）。
   - **失效兜底**：接口返回 401 / 登录态过期 / 中文鉴权异常时，立即停止取数；提示用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure），然后重新发送原问题。不得在对话中引导用户粘贴 / 提供 token。
   - 本 Skill 及所有 reference 中只有 `<持久文件复用值>` / `<JWT>` 占位符，**不含任何明文 token**；token 绝不写进专家包任何文件、绝不硬编码、绝不内置进提示词或脚本。

## References 索引

| 文件 | 内容 | 谁必读 |
|---|---|---|
| `references/api-contract.md` | 接口契约与复杂参数组装手册：页面→接口映射、统一请求对象黄金模板、参数字典、下拉数据源、sortField 字典、响应结构、三方对比、约 90 次请求验证矩阵、排障清单 | 全员（尤其 `query-architect` / `api-executor`） |
| `references/export-contract.md` | 导出 / 下载全链路：6 页面 `exportType`↔`exportCondition` 黄金样本、`executeExport`、下载中心接口、OSS 链接形态、xlsx 结构、排障表 | `export-delivery`（+主理人） |
| `references/hologres-schema.md` | Hologres ADS 宽表字段字典与口径说明（**仅供理解，非查数通道**）：105 列、动态列、`data_flag`、汇率列、数据质量 | `inventory-analyst`（解释指标时） |
| `references/yapi-full.json` | Yapi project/1164 的 **12 个接口定义原文**（title / path / method / req_body / res_body） | 需要核对原始定义时 |

## 快速路由（页面 → 接口 → 导出类型）

| 页面 | 主要查询接口 | `exportType` | `dayType` 位置 |
|---|---|---|---|
| 概览-总体情况 | `POST /inventory-summary/summary` | — | `selectOptionsConditionList` |
| 概览-市场归属 | `/inventory-overview/queryMarketPage` + `queryMarketDetail` + `queryTotal` | `INVENTORY_OVERVIEW_MARKET` | 同上，`dimension:"market"` |
| 概览-产品款式 | `/inventory-overview/queryProductStylePage` | `INVENTORY_OVERVIEW_PRODUCT_STYLE` | 同上，`dimension:"productStyle"` |
| 概览-品类 | `/inventory-overview/queryCategoryPage` + `queryCategoryDetail` | `INVENTORY_CATEGORY` | 同上，`dimension:"category"` |
| 概览-开发负责人 | `/inventory-overview/queryDevelopResponsiblePage` | `INVENTORY_DEVELOP_RESPONSIBLE` | 同上，`dimension:"developResponsible"` |
| 产品 | `/inventory-warehouse/queryProductPage` + `queryProductTotal` | `INVENTORY_PRODUCT` | **顶层字段** |
| 仓库 | `/inventory-warehouse/queryPage` + `queryTotal` | `INVENTORY_WAREHOUSE` | **不传**（固定 30d） |

> 接口路径完整写法以 `references/api-contract.md` 第 2 节与 `references/yapi-full.json` 为准；上表只做速查。

## 统一请求对象（概览类黄金模板，逐字可复刻）

```json
{"pageNo":1,"pageSize":20,"dimension":"market","selectOptionsConditionList":[{"selectType":"dayType","selectValue":["7d"]},{"selectType":"warehouse","selectValue":[]}],"currencyCode":"RMB","sortField":"marketBelong","sortOrder":"desc"}
```

```
POST https://datacenter.eccang.com/gic/api/<path>
Content-Type: application/json
x-access-token: <持久文件复用值>
x-project-token-v2: <同上>
```
返回外壳：`{"code":"200","message":"true","data":...,"timestamp":...,"copyright":"ECCANG","requestId":...}`；业务失败 `code=eccang.error.code.9999`、`message` 中文异常、`data=null`。

**一次「搜索」最多 = 3 个接口并发且 body 完全相同**：`summary` + `queryXxxPage` + `queryTotal`。**★ 接口最小化（v1.6.4，用户评测指出「请求了很多次接口」）：不要无脑三连发**——只问整体库存 / 可售天数 → 单 `summary`（或 `queryTotal`）即可；只有同时要「总量 + 分维度列表明细」才发三接口；用户没点名具体仓库 / SKU / 品类时**不查任何下拉**（下拉只用于把中文名映射成 `optionValue`）；同一 body 不重复请求。

## 组装五大坑（务必逐条检查）

1. **`dayType` 位置**：概览类在 `selectOptionsConditionList` 内；**产品页是顶层必填**；仓库页不传。
2. **`sortField` 按维度选合法字段**：仓库用 `warehouseSku` / `qty30dWarehouseSku`，产品用 `salesAmount`，概览用维度字段。跨维度复用 → SQL 非法列 → `records=null` → `Cannot invoke "java.util.List.iterator()"`。
3. **下拉值取 `optionValue` 不是 `optionLabel`**；SKU / 款式走 `inputOptionsConditionList`（`warehouseSku` / `ppSku`）；品类明细 `warehousePcId` 取列表行 `warehousePcName1Id`。
4. **币种 6 选 5**：RMB/USD/EUR/GBP/JPY 可用，**AUD 报错**（宽表缺 `sales_amount_*_aud` 列）。`currencyCode` 只改金额不改销量与可售天数。
5. **汇总两套命名**：列表 `totalData` = 当前页汇总；独立 `queryTotal` = 所有页汇总，字段名带 `Total` 后缀。明细接口返回**数组**不是对象。

## 导出交付最短路径

```
① POST /hub/export/export/executeExport   （两层 /export！）
   {"exportCondition":{...},"exportType":"INVENTORY_XXX"} → data = uniqueId（不是链接）
② POST base-api.../api/v1/download-center/task/<uniqueId>   （无 body）等 status=已完成
   或 POST download-center-api.../api/v1/download-center/task 列表直接取 fileOssUrl
③ 必要时 POST .../download/<id> 刷新签名 → GET fileOssUrl 拿 xlsx
```
- 鉴权头换成 `authorization: <JWT>` + `company: <companyCode>`。
- ⚠️ GET 签名 OSS 链接**不要带 `Content-Type`**（带则 403），仅 UA/Accept/Referer 即 200。
- 6 个 `exportCondition` 逐字样本见 `references/export-contract.md` 第 4 节；**产品/仓库页不能照抄概览模板**。
- 交付物 = 数据结果 + 文件名/条件回显 + **OSS 下载链接** + 建议 + 行动路径；链接带签名有有效期。

## 口径速查（解释指标前必看）

- 可售天数 = 六类库存量合计 ÷ 日均销量；可售月 = 天 ÷ 30。
- **订单范围越长 → 销售额/销量累计越大、日均销量越低、可售天数越高**：7d 46.638 / 14d 61.358 / 30d 88.781 / 90d 132.717（RMB、无仓库筛选）。先确认 `dayType` 再下结论。
- 仓库维度汇总**固定 30d**，与概览随 dayType 变化属已知源码口径差异，不是数据错误。
- `summary` 销售额固定用 `_rmb` 不乘汇率，库存金额才乘 `to_{cur}_charge` → 跨币种两者口径不同。
- `data_flag=0` ERP 国内/海外仓、`1` 纯 FBA；`ec_empty` 是维度占位不是仓库代码。
- 全表无历史快照（整表覆盖），**不要下「环比 / 趋势」结论**；时间对比只能靠换 `dayType`。
- 必须按 `company_code` 隔离，跨客户聚合无意义。

## 排障速查

| 现象 | 原因 / 行动 |
|---|---|
| `Cannot invoke "java.util.List.iterator()"` | `sortField` 跨维度 → 换本维度合法列 |
| AUD 报 `系统异常:null` | 换其余 5 种币种 |
| 明细 `data:""` | `warehousePcId` 用了中文名 / 负责人值不匹配 → 取 `optionValue` 与列表行 ID |
| GET OSS 链接 403 | 去掉 `Content-Type`；或链接过期重新换链 |
| 点下载一直「准备中」 | 查下载中心 `status` + `remark`；超 180min 被僵尸清理置失败，需重导 |
| 操作列是 `--` | `fileOssUrl` 为空（OSS 上传失败）→ 重导 |
| `未配置的导出类型` | `exportType` 拼错 → 对照 6 个枚举名逐字检查 |
| 页面客户埋点 `ntaycoee` ↔ 库 `company_code='ntaycoe'` | 口径说明用，不是查数入口 |
