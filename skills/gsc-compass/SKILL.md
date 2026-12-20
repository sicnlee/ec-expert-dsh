---
name: gsc-compass
description: "Domain knowledge for the Global Sales Compass (全球销售罗盘 / ec-saas-gsc), function 1: query contracts for /gsc/api/global-sale-compass/**, dynamic time-range rules, platform/store dropdown APIs, timezone (24) and currency (6) dictionaries, more-settings config (backend pending + frontend jump), mini-program QR, business caliber (six order statuses /付款日 exchange rate / SKU-vs-order shipping-fee rules), and the download chain. Load this whenever a question involves the Global Sales Compass, global sales overview, or its downloads."
---




<!-- DSH-RUNTIME-ADAPTER-v1 -->
> **DSH 运行适配（优先于下文 WorkBuddy 历史表述）**：本技能由全局 DSH 插件提供，不是代理模式或预设。先调用 `skill` 工具加载 `yecai-routing`，读取其中的 `references/dsh-runtime-adapter.md`。业务 token 只存用户本机 `~/.dsh/yecai-center/yecai-runtime-token.local`，由用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」（在弹出窗口输入账号密码，插件自动获取令牌并写入本机）；浏览器自动登录不可用时才在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）；所有 HTTP 只走安全脚本并先 `check`；主理人在已启用本插件的普通会话中用 `subagent` 派生六位业务子智能体，代表以最终回复交付。下文如仍出现 WorkBuddy 的卡片、MCP、TeamCreate、SendMessage 等名称，均按适配文档解释。

# 全球销售罗盘（GSC · 功能一）领域知识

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



本 Skill 是「易仓-业财中心专家团」第 6 域 **全球销售（GSC）** 中**功能一·全球销售罗盘**的取数与交付知识来源。代表 `yecai-sales-representative`（销远）接单后，按用户所指功能读取本 Skill 或同域另三个 Skill（`platform-sale-compass` / `sales-dashboard-compass` / `sales-calendar-rt-compass`）。

> ⛔ **业务零交叉**：本域是**销售数据**（`datacenter.eccang.com/gsc/api/**`、`hub/api/**`、`scs/api/**`），与业财中心其它五域（库存 / 预估毛利 / 结算利润 / 亚马逊利润 / 金蝶）**接口、口径、枚举、导出类型全部不同，严禁互套**。特别注意：
> - 本 Skill 的「销售额」「销量」是**全球销售汇总口径**，不是 `mpprofit` 的预估毛利、也不是 `settle` 的结算利润。
> - 本域「销售日历(即时)」归 `sales-calendar-rt-compass`，与多平台利润（盈致明）的「销售日历」（仓库SKU）不是同一功能。
> - 罗盘/概览下载与概览共用 `exportType=GLOBAL_SALE_SALE_CHAR`，任务名也叫"全球销售罗盘-销售额情况"，**不能凭任务名判定来自哪个页面**。

## ⛔ 两条铁律（最高优先级）

1. **运行时禁 SQL**：取数只走 HTTP：`POST https://datacenter.eccang.com/gsc/api/global-sale-compass/<path>`（查询）与 `POST .../hub/export/export/executeExport` + 下载中心。源码中的 Hologres 表 / Mapper SQL 只用于理解口径，**不是查数通道**；包内不得出现 SQL 能力、连接串、账号密码。
2. **凭据统一走安全脚本、零回显**：所有 HTTP 请求一律走 `../yecai-routing/scripts/yecai_secure_call.py`（`api --host datacenter --path ... --body '<json>'`），业务 token 由脚本从 DSH 用户级 `~/.dsh/yecai-center/yecai-runtime-token.local` 内部读取注入，脚本为网关兼容自动带固定头 `Agent: WorkBuddy`。**禁止**自行 curl、`cat` 凭据文件、把 token 拼进命令或消息；用户在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）录入，门禁见 `../yecai-routing/SKILL.md` Phase 0（本域不新增任何门禁 / token 文件）。token 401 → 退回门禁、提示用户运行 `configure` 并重新发送原问题，不得静默重试或引导粘贴 token。
3. **★导出闸门（最高优先级，v1.6.1）**：默认**只查询、只展示数据，绝不主动导出**。只有用户**明确表达「导出 / 下载 / 发链接 / 给我文件」**时才读 `export-contract.md` 走导出链；JEV `EXPORT_NOUL≥0.5`、页面有下载按钮、文档里的"用户要导出时必读"字样**都不是导出触发条件**。导出后**只交付 `fileOssUrl` 下载链接文本**（+文件名/有效期提醒），由用户自行下载，**绝不下载文件本体、绝不 present / attach 文件、绝不写本地路径**。用户没明说导出 → 只回数据结果，`export-contract.md` 不读、导出链不走。

## References 索引

| 文件 | 内容 | 何时读 |
|---|---|---|
| `references/query-contract.md` | 全部查询接口清单、统一请求体黄金模板、下拉值域、时间快捷按钮动态规则、时区24/币种6固定值、更多设置、小程序、业务口径备注 | 接单后组装查询参数、解读数值前（必读） |
| `references/export-contract.md` | 下载按钮位置、`executeExport`→`uniqueId`→下载中心→`fileOssUrl` 三步链、实测请求/响应体、`consignee_country` 区分、OSS 时效 | 用户要导出 / 下载时（必读） |

## 快速路由（意图 → 接口）

| 用户意图 | 接口 |
|---|---|
| 顶部汇总（销售额/销量/订单量，含当期+累计两组） | `POST /gsc/api/global-sale-compass/sale` |
| 平台销售额贡献 | `sale-platform`、`sale-char-platform`（带 `order=sale_price desc`） |
| 店铺销售额贡献（pageNo/pageSize=8，前3列纯前端抽屉无请求） | `sale-platform-user-account` |
| 订单国家/州分布地图 | `sale-region-map` |
| 销售额趋势图 | `sale-char` |
| 平台下拉（值域） | `hub/api/common/platform/list`（hub 全平台字典+图标）+ `select/list` optionType=1（本账号有数据的平台） |
| 店铺下拉 | `hub/api/common/userAccount/list`（按平台 selectValue 联动） |
| 币种/国家下拉 | `select/list`（optionType=4 币种6 / optionType=9 国家按账号数据） |
| 时间快捷按钮值域 | `platform-sale/time-filter`（本页共用；请求体 `{}`） |
| 数据就绪时间 | `hub/api/data-task/get-task-max-update-time` |
| 上次查询条件 | `hub/api/search-condition/get-last-search-condition`（pageKey=`salesRealTimeDashboard`，前端遗留，勿据此当大屏） |
| 更多设置·pending 配置 | `platform-sale/get-erp-amazon-pending-order-config` / `set-...`（后端写） |
| 更多设置·跳转设置 | 纯前端，无保存接口 |

## 统一请求体（黄金模板，逐字可复刻）

```json
{
  "selectOptionsConditionList":[
    {"selectType":"platform","selectValue":[]},
    {"selectType":"userAccount","selectValue":[]},
    {"selectType":"country","selectValue":[]}
  ],
  "timeCondition":{"timeZone":"-8","startTime":"<动态计算>","endTime":"<动态计算>","dateType":"last_week"},
  "summary_date_text":["<开始>","<结束>"],
  "currencyCode":"USD",
  "time_filter":"last_week"
}
```
- `time_filter` = 按钮值；`timeCondition.dateType` = 实际查数维度；`summary_date_text` = 顶部展示文案时间范围。
- `timeZone` 数字字符串（UTC-8=`"-8"`，默认 UTC-8 美国西部）；`currencyCode` 取币种下拉（默认 USD）。
- ⚠️ 点任一时间按钮，`sale` 等接口**并发发两组**：一组"当期"（dateType 跟随按钮）、一组"累计"（dateType 固定 `month` 或 `year`）。

## ★ 时间区间是动态计算，绝不写死

快捷按钮 6 个（今日/昨日/上周/本周/本月/上月；"本年"接口有但 isShow=0 不显示），值域来自 `platform-sale/time-filter`。区间按**当前运行日**计算：今日=今天00:00~23:59；昨日=昨天全天；上周=上周一~上周日；本周=本周一~今天；本月=本月1号~今天；上月=上月1号~月末。**不得把抓包样例日期当固定值**。自定义时间：dateType 通常为空 → `calendarAligned=true` 纯日历对齐、不走同环比三查。

## 口径速查（解释指标前必看）

- 金额：`amountpaid_local * to_{currencyCode}_paid`（按订单付款日汇率换算）。
- SKU 维度【总销售额】**不含运费**；订单维度【总订单销售额】**含运费**。
- 数据来源：已授权平台订单管理中 6 类状态（待发货审核/待发货/冻结/问题件/缺货/已发货）。
- 更新频率：两个月前数据每日 5 点/12 点更昨日（约2h）；两个月内每小时 1 次。
- 数据范围：最早为当前年份往前推一年、从前一年 1/1 起统计。
- 仅统计用户中心绑定的客服绑定店铺（对应 `userAccount/list` 权限过滤）。
- 自定义筛选范围时不支持同/环比。
- 币种 6 个：RMB/USD/EUR/GBP/JPY/AUD；时区 24 个 UTC-11~+12（无+13/+14）。
- 比率零基期 `"00.00%"`（源码 `BigDecimalProcessorUtil`，HALF_UP 六位再转百分比）。

## 排障速查

| 现象 | 原因 / 行动 |
|---|---|
| 前 3 列点击无请求 | 纯前端抽屉，属正常设计，非故障 |
| 销售额口径与利润域对不上 | 本域是全球销售汇总，非预估毛利 / 结算利润，先写明口径 |
| 下载一直"准备中" | 查下载中心 status/remark；`fileOssUrl` 有时效，过期重新换链 |
| `currencyCode=AUD` | 本域合法（与库存罗盘不同），6 币种均可 |
| 只说"销售日历" | 不是本 Skill；转 `sales-calendar-rt-compass` 或按反问规则澄清 |
