---
name: sales-calendar-rt-compass
description: "Domain knowledge for the Global Sales Compass - Sales Calendar (Real-time) (全球销售罗盘-销售日历(即时)): platform-SKU (product_sku) caliber via /scs/api/sale-calendar-{sku,order}-real-time/**, two tabs (order / platform SKU), payTime date-range query, SALE_CALENDAR_*_REAL_TIME ZIP export, and the HARD routing rule separating it from Multi-platform Profit's warehouse-SKU sales calendar. Load this whenever a question involves the real-time sales calendar or platform-SKU calendar."
---




<!-- DSH-RUNTIME-ADAPTER-v1 -->
> **DSH 运行适配（优先于下文 WorkBuddy 历史表述）**：本技能由全局 DSH 插件提供，不是代理模式或预设。先调用 `skill` 工具加载 `yecai-routing`，读取其中的 `references/dsh-runtime-adapter.md`。业务 token 只存用户本机 `~/.dsh/yecai-center/yecai-runtime-token.local`，由用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」（在弹出窗口输入账号密码，插件自动获取令牌并写入本机）；浏览器自动登录不可用时才在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）；所有 HTTP 只走安全脚本并先 `check`；主理人在已启用本插件的普通会话中用 `subagent` 派生六位业务子智能体，代表以最终回复交付。下文如仍出现 WorkBuddy 的卡片、MCP、TeamCreate、SendMessage 等名称，均按适配文档解释。

# 全球销售罗盘 - 销售日历（即时）（GSC · 功能四）领域知识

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



本 Skill 是「易仓-业财中心专家团」第 6 域 **全球销售（GSC）** 中**功能四·销售日历(即时)** 的取数与交付知识来源。代表 `yecai-sales-representative`（销远）接单后按用户所指功能读取本 Skill。

## ★★★ 最高优先级：路由区分红线（务必先读）

**「销售日历(即时)」与「多平台利润-销售日历」名字很像，但完全不是同一个功能；路由绝不能混淆；路由请求不明确时必须主动反问用户选择，不要猜。**

| 维度 | 本功能：全球销售罗盘-销售日历(即时) | 多平台利润-销售日历（**不是本 Skill**） |
|---|---|---|
| 统计口径 | **平台SKU（product_sku）** | **仓库SKU（warehouse_sku）** |
| 关键词 | 销售日历(即时)、即时、平台SKU、销售日历(即时)订单 | 仓库SKU、多平台利润下的销售日历 |
| 页面入口 | `#/report/sales-calendar-realTime` | 多平台利润模块内 |
| 归属 | **本域 GSC（销远）** | 多平台利润（盈致明 `profit`）；JEV `profit` 路由 |
| Controller | `SaleCalendarSkuRealTimeController` / `SaleCalendarOrderRealTimeController` | `SaleCalendarSkuController` |
| 接口前缀 | `/scs/api/sale-calendar-sku-real-time/*`、`/scs/api/sale-calendar-order-real-time/*` | `/scs/api/sale-calendar-sku/*` |
| 底层表 | `xpj_ads_global_sales_order_product_sku_detail` | `xpj_ads_order_and_rma_warehouse_sku_detail` |
| 分组字段 | `product_sku`；`data_id=md5(platform,user_account,site,product_sku)` | `warehouse_sku`；`data_id=md5(warehouse_sku...)` |
| 导出类型 | `SALE_CALENDAR_SKU_REAL_TIME` / `SALE_CALENDAR_ORDER_REAL_TIME` | `SALE_CALENDAR_*`（`SaleCalendarWarehouseSkuExportHandler`） |
| 源码 Tag | 「销售日历平台SKU(即时)」/「销售日历订单(即时)」 | 「销售日历仓库SKU模块」 |

### 路由判定规则（硬规则）
1. 提到「**即时**」「**销售日历(即时)**」「**平台SKU**」，或给了 `#/report/sales-calendar-realTime` 入口 → **本功能（gsc 路由，销远）**。
2. 提到「**仓库SKU**」「多平台利润下的**销售日历**」，且口径仓库维度 → **多平台利润域（盈致明，profit）**，**不是本专家**。
3. **只说「销售日历」而无「即时/平台SKU/仓库SKU/全球销售」限定 → 主理人必须先反问**：「您指的是全球销售罗盘-销售日历(即时)（按平台SKU统计），还是多平台利润-销售日历（按仓库SKU统计）？」**严禁猜测分派**。
4. 两域业务零交叉：接口、SQL 表、分组字段、导出类型均不同，不得互套。
5. 字段名陷阱：订单接口响应里有 `warehouseSkuUnitSales`（历史命名，值为平台SKU明细 `op_quantity` 汇总），**不是仓库SKU口径**，不要因字段名带 warehouse 误判路由。

## ⛔ 两条铁律
1. **运行时禁 SQL**：取数只走 HTTP（`/scs/api/sale-calendar-*-real-time/**` + 导出 + 下载中心）。源码 Hologres 表只用于理解口径。
2. **凭据统一走安全脚本、零回显**：所有 HTTP 走 `../yecai-routing/scripts/yecai_secure_call.py`（`api --host datacenter|base ...`），脚本强制带 `Agent: WorkBuddy`；禁止 curl / cat 凭据 / 拼 token。门禁见 `../yecai-routing/SKILL.md` Phase 0。token 401 → 退回门禁、提示重新运行 configure 并发送原问题。
3. **★导出闸门（最高优先级，v1.6.1）**：默认**只查询、只展示数据，绝不主动导出**。只有用户**明确说「导出 / 下载 / 发链接 / 给我文件」**时才走导出链（`SALE_CALENDAR_{ORDER,SKU}_REAL_TIME` + ZIP → `uniqueId` → 下载中心 → `fileOssUrl`）；`EXPORT_NOUL≥0.5`、页面有下载按钮**都不算触发条件**。导出后**只给 `fileOssUrl` 下载链接文本**（+文件名/有效期提醒），由用户自行下载，**绝不下载文件本体、绝不 present / attach 文件、绝不写本地路径**。用户没明说导出 → 只回数据结果，不走导出链。

## References 索引
| 文件 | 内容 | 何时读 |
|---|---|---|
| `references/query-contract.md` | 公共请求骨架、两 tab 接口、查询条件、时间 payTime、下载导出、口径 | 接单后取数与分析（必读） |

## 核心事实速查
- 两 tab：**订单**（默认，`/sale-calendar-order-real-time/*`，sortField=`orderCount`）/ **平台SKU**（`/sale-calendar-sku-real-time/*`，sortField=`skuCount`），两套独立接口。
- 时间：`timeType=payTime`，明确 startTime/endTime（非 dateType 快捷按钮），时区 +8；日期值动态渲染不写死。
- 店铺下拉走接口 `hub/api/common/userAccount/list`（带平台联动）；平台/站点/仓库下拉取初始化缓存 `hub/api/common/select/list`，点击不触发新请求；平台sku 输入框 `inputOptionsConditionList:[{inputType:"platformSku",...}]`。
- 币种 6（默认 RMB）、时区 24（默认 UTC+8）前端固定。
- 金额：`warehouse_sku_pay_amout_local + warehouse_sku_ship_fee_local` × `to_{currency}_paid`（付款日汇率），`convertOrder:"1"`。
- 下载：`executeExport`，exportType=`SALE_CALENDAR_ORDER_REAL_TIME`（订单tab，实测）/`SALE_CALENDAR_SKU_REAL_TIME`（平台SKU tab，源码确认），`suffix=ZIP`，`uniqueId`→下载中心→`fileOssUrl`。
- "即时"体现在数据任务更新频次（`get-task-max-update-time`）+ 页面刷新，**非 WebSocket，无大屏的 60s 轮询证据**。

## 排障速查
| 现象 | 原因 / 行动 |
|---|---|
| 只说"销售日历" | 先反问澄清口径（即时/平台SKU vs 仓库SKU/多平台利润），不猜 |
| 订单接口见 `warehouseSkuUnitSales` 字段 | 历史命名，值为平台SKU `op_quantity` 汇总，不是仓库SKU口径 |
| 想要按仓库SKU统计 | 转多平台利润域（盈致明），不是本 Skill |
