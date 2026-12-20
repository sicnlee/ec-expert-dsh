# 销售实时大屏 · 接口契约（功能三）

> 来源：2026-12-18 browser-skill 实地抓包 + DOM 实读（欣博跃 EYH9RB）。前端 `#/data-display/index`，前缀 `/gsc/api/sales-dashboard/**`，全 POST。

## 1. 9 个数据接口（模块一一对应）
| # | 模块 | 接口 | 响应 data 字段 |
|---|---|---|---|
| 1 | 今日店铺排行 | `account-rank` | 数组：`currency`/`currencySymbol`/`subtotal`/`subtotalRatio`/`userAccount`/`accountName` |
| 2 | 今日总销售额 | `order-amount-paid` | `currency`/`currencySymbol`/`todayAmountPaid`/`yesterdayAmountPaid` |
| 3 | 今日销量 | `product-num` | `todayNum`/`yesterdayNum`/`growthRate` |
| 4 | 今日订单量 | `order-num` | `todayNum`/`yesterdayNum`/`growthRate` |
| 5 | 今日取消订单 | `order-cancel-num` | `todayNum`/`yesterdayNum` |
| 6 | 待处理订单(柱状图) | `order-status` | `orderNoPaid`/`orderPendingAudit`/`orderShipped`/`orderPendingDelivery`/`orderFreeze`/`orderOutStock`/`orderProblemPiece`/`orderTotal` |
| 7 | 今日平台排行 | `platform-rank` | 数组：`platform`/`subtotal`/`subtotalRatio` 等 |
| 8 | 销售趋势(折线双轴) | `sale-trend` | 数组：`time`(00~23)/`subtotal`/`num` |
| 9 | 今日国家销售额(饼图) | `country-rank` | 数组：`countryCode`/`countryName`/`subtotal`/`subtotalRatio` |

另有：`select-list`（设置三下拉）、`hub/api/data-task/get-task-max-update-time`（数据最大更新时间）、`hub/api/search-condition/get-last-search-condition`（pageKey 待核验，疑为 `salesRealTimeDashboard` 前端遗留）。

## 2. 请求体（★极简，只查今日实时）
通用：
```json
{
  "selectOptionsConditionList":[{"selectType":"platform"}],
  "timeCondition":{"timeZone":"+8"},
  "currencyCode":"RMB"
}
```
- ⚠️ **没有 dateType、没有 startTime/endTime**——大屏只查"今日实时"，时间条件只有时区。
- `selectOptionsConditionList` 只传 `platform`；选了平台 `selectValue` 填编码，未选则只有 selectType。
- `order-status` 例外：请求体**无 currencyCode**（只有 platform + timeZone）。
- `timeZone` 数字字符串 `"+8"`；`currencyCode` 取币种配置值。
- 比率 `growthRate` 走 `BigDecimalProcessorUtil`（零基期 `"00.00%"`）。

## 3. 实时机制（核心）
### 3.1 约 60 秒轮询
- 抓包证据：9 接口在 `14:56:27→14:59:27` 的 3 分钟内各调用 5 次 ≈ 每 60 秒自动刷新一轮（前端定时轮询，非 WebSocket）。
- 首轮为打开/点确定时触发，之后按分钟轮询。顶部"更新时间"是最近一轮时间戳。
- 顶部「刷新」按钮手动立即拉一轮；「重启」按钮估计重新初始化（未实测）。

### 3.2 9 接口并发、职责单一（"快"的设计）
每接口只做一件事、请求体极简 → 单接口查询快；前端并发拉取拼装大屏，任一模块可独立刷新。

### 3.3 可分析性（相比另两线的取舍）
- 有昨日对比 + 增长率：4 个接口返 `yesterday*` + 增长率，可看趋势。
- 5 个下钻维度：店铺排行/平台排行/国家排行/分时趋势/订单状态分布。
- **无自定义时间窗**：固定"今日实时"，历史分析交罗盘（功能一）/概览（功能二）。

### 3.4 缓存兜底（源码侧，运行时待核验）
异常时返 Redis 上次结果（数据可能非实时）；抓包响应未见显式缓存标记。回答时提示"数据可能有延迟"。

## 4. 大屏设置「大屏初始配置」（右上角齿轮）
3 个下拉均**调用接口获取，非固定值**（用户明确强调）：
| 下拉 | 默认值 | 值域 | 来源 |
|---|---|---|---|
| 平台 | 未选=全部 | 22 个 | `POST /gsc/api/sales-dashboard/select-list` |
| 币种 | RMB | 6 个 | 同上 |
| 统计时区 | UTC+8(中国) | 24 个 | 同上 |
- 抓包捕获 `OPTIONS + POST .../select-list`（status 200）在初始化时调用；值域经 DOM 实读确认（平台22/币种6/时区24）。
- 点「确定」**无保存接口**——只触发 9 接口重查，判断为前端本地保存（localStorage 等）。点「取消」关闭不应用。摸排未改任何值。

## 5. 金额口径
- 大屏：`product_sales * to_{currency}`。
- 罗盘/概览：`amountpaid_local * to_{currency}_paid`（口径不同，回答时写明）。
- 增长率走 `BigDecimalProcessorUtil.safeCalculatePercent`（零基期 `"00.00%"`）。

## 6. 待核验
1. `select-list` 响应体未抓到（debug 启动晚；JS fetch 跨域 405 未成功）——接口存在性证实，值域以 DOM 实读为准。
2. 刷新周期"约 60 秒"基于 3 分钟 5 次统计，精确间隔与是否可配置未深挖。
3. 「重启」「更多配置」按钮未实测（避免影响演示现场）。
4. 缓存兜底为源码结论，运行时未触发异常验证。
