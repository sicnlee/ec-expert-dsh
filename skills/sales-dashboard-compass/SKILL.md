---
name: sales-dashboard-compass
description: "Domain knowledge for the Sales Real-time Dashboard (销售实时大屏 / ec-saas-gsc), function 3: contracts for the 9 /gsc/api/sales-dashboard/** interfaces, the ~60s polling real-time mechanism, minimal request body (today-only, no dateType), yesterday-comparison and 5-dimension analysis, select-list sourced settings, and quick-return delivery. Load this whenever a question involves the real-time sales dashboard, today's live sales, store/platform/country rankings, or intraday sales trend."
---




<!-- DSH-RUNTIME-ADAPTER-v1 -->
> **DSH 运行适配（优先于下文 WorkBuddy 历史表述）**：本技能由全局 DSH 插件提供，不是代理模式或预设。先调用 `skill` 工具加载 `yecai-routing`，读取其中的 `references/dsh-runtime-adapter.md`。业务 token 只存用户本机 `~/.dsh/yecai-center/yecai-runtime-token.local`，由用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」（在弹出窗口输入账号密码，插件自动获取令牌并写入本机）；浏览器自动登录不可用时才在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）；所有 HTTP 只走安全脚本并先 `check`；主理人在已启用本插件的普通会话中用 `subagent` 派生六位业务子智能体，代表以最终回复交付。下文如仍出现 WorkBuddy 的卡片、MCP、TeamCreate、SendMessage 等名称，均按适配文档解释。

# 销售实时大屏（GSC · 功能三）领域知识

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



本 Skill 是「易仓-业财中心专家团」第 6 域 **全球销售（GSC）** 中**功能三·销售实时大屏**的取数与交付知识来源。代表 `yecai-sales-representative`（销远）接单后按用户所指功能读取本 Skill。

> ⛔ **业务零交叉**：大屏只查"今日实时"，与罗盘/概览（可查历史区间）分工不同；与预估毛利 / 结算利润 / 亚马逊利润口径全不同。大屏金额口径 `product_sales * to_{currency}`（与罗盘/概览的 `amountpaid_local * to_{currency}_paid` 不同）。

## ⛔ 两条铁律
1. **运行时禁 SQL**：取数只走 HTTP（`datacenter.eccang.com/gsc/api/sales-dashboard/**`）。源码 Redis 缓存兜底只用于理解口径。
2. **凭据统一走安全脚本、零回显**：所有 HTTP 走 `../yecai-routing/scripts/yecai_secure_call.py`（`api --host datacenter ...`），脚本强制带 `Agent: WorkBuddy`；禁止 curl / cat 凭据 / 拼 token。门禁见 `../yecai-routing/SKILL.md` Phase 0。token 401 → 退回门禁、提示重新运行 configure 并发送原问题。
3. **★导出闸门（最高优先级，v1.6.1）**：大屏是**实时查询展示**功能，**没有导出/下载语义，默认且始终只返回数据**。用户若明确要「导出 / 下载 / 发链接」，先说明本功能无对应导出接口，引导到罗盘/概览（功能一/二）处理；**绝不因为 `EXPORT_NOUL≥0.5` 或任何暗示就自动生成文件**。任何情况下都**不下载文件本体、不 present / attach 文件、不写本地路径**。

## References 索引
| 文件 | 内容 | 何时读 |
|---|---|---|
| `references/api-contract.md` | 9 接口清单、极简请求体、响应字段、实时轮询机制、设置三下拉、分析维度、快速返回交付 | 接单后取数与分析（必读） |

## 核心事实速查
- 前端路由 `#/data-display/index`，前缀 `/gsc/api/sales-dashboard/**`，默认 UTC+8 / RMB。
- **9 个数据模块 = 9 个接口**：今日店铺排行(`account-rank`)、今日总销售额(`order-amount-paid`)、今日销量(`product-num`)、今日订单量(`order-num`)、今日取消订单(`order-cancel-num`)、待处理订单柱状图(`order-status`)、今日平台排行(`platform-rank`)、销售趋势(`sale-trend`)、今日国家销售额饼图(`country-rank`)。
- **请求体极简**（这是"快"的关键）：只有 `selectOptionsConditionList`（platform）+ `timeCondition`（timeZone）+ `currencyCode`，**无 dateType、无 startTime/endTime**，只查今日实时。`order-status` 例外：无 currencyCode。
- **实时机制**：约 60 秒前端轮询一轮（9 接口并发），顶部"更新时间"是最近一轮时间戳，有"刷新"按钮手动拉一轮。**非 WebSocket**。
- **可分析性**：有昨日对比 + 增长率（`order-amount-paid`/`product-num`/`order-num`/`order-cancel-num` 都返 `yesterday*`），5 个下钻维度（店铺/平台/国家/分时趋势/订单状态）；**无自定义历史时间窗**——历史分析交罗盘/概览。
- **设置三下拉**（右上角齿轮）：平台22/币种6/时区24，均来自 `POST /gsc/api/sales-dashboard/select-list`（接口数据非固定值）。点"确定"**无保存接口**=前端本地保存，只触发 9 接口重查。
- 金额口径：`product_sales * to_{currency}`；增长率走 `BigDecimalProcessorUtil`（零基期 `"00.00%"`）。
- 缓存兜底：源码侧异常时返 Redis 上次结果（运行时未验证）——回答时提示"数据可能有延迟"。

## 快速返回交付要求
用户要"实时/快速返回"时：
1. 并发拉 9 接口（或按用户所问只拉相关模块），一次返回，不要逐个串行。
2. 明确"今日实时 + 更新时间戳 + 可能有延迟"的口径。
3. 给关键数字（今日/昨日/增长率）+ 排行/趋势要点 + 行动建议，简明。
4. 历史/自定义区间需求 → 引导到罗盘（功能一）或概览（功能二），本 Skill 不硬套时间窗。

## 排障速查
| 现象 | 原因 / 行动 |
|---|---|
| 数值与自己昨天看的对不上 | 大屏约 60s 刷新，且可能有 Redis 兜底延迟，看"更新时间" |
| 想要上周趋势 | 大屏只查今日；转 gsc-compass / platform-sale-compass |
| 金额与利润域对不上 | 本域 `product_sales * to_{currency}`，是销售口径非利润口径 |
