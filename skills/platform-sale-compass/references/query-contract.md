# 平台销售概览 · 查询契约（功能二）

> 来源：2026-12-18 browser-skill 实地抓包（欣博跃 EYH9RB）。页面 `#/sales-compass/platform`，前缀 `/gsc/api/platform-sale/**`。请求/响应样例为快照，日期数值随运行日变化，**不得写死**。

## 1. 全部 datacenter 请求清单
| 接口 | 方法 | 用途 | 域 |
|---|---|---|---|
| `/hub/api/common/userAccount/list` | POST | 店铺下拉 | hub |
| `/hub/api/search-condition/get-last-search-condition` | POST | 上次查询条件（pageKey=`salesRealTimeDashboard`，前端遗留） | hub |
| `/hub/api/data-task/get-task-max-update-time` | POST | 数据最大更新时间 | hub |
| `/gsc/api/global-sale-compass/select/list` | POST | 平台(22)/币种(6)/国家(203)下拉（归罗盘，本页共用） | GSC |
| `/gsc/api/platform-sale/time-filter` | POST | 时间筛选值域（请求体 `{"filter_type":"platform-sale"}`） | 平台概览 |
| `/gsc/api/platform-sale/erp-order-data` | POST | 即时订单/发货统计 | 平台概览 |
| `/gsc/api/platform-sale/sale` | POST | 销售汇总（当期+累计两组） | 平台概览 |
| `/gsc/api/platform-sale/rank` | POST | 店铺销售排名 | 平台概览 |
| `/gsc/api/platform-sale/sale-char` | POST | 销售额趋势图 | 平台概览 |
| `/gsc/api/platform-sale/get-erp-amazon-pending-order-config` | POST | 查 pending 配置 | 平台概览 |
| `/gsc/api/platform-sale/set-erp-amazon-pending-order-config` | POST | 存 pending 配置（写操作） | 平台概览 |

> 对比功能一：本页**没有** `hub/api/common/platform/list`、`sale-platform`/`sale-region-map`/`sale-char-platform`，改为 `erp-order-data`/`rank`。

## 2. 下拉值域
### 2.1 平台（22 个，无独立请求）
点击"全部平台"下拉**不触发任何新请求**，值域来自初始化 `select/list` optionType=1：`aliexpress/allegro/amazon/ascp/b2c/bestbuy3p/cdiscount/ebay/joom/lazada/mercado/mercadocbt/newegg/ozon/rakuten/semitemu/shein/shopee/tiktok/walmart/wildberries/wish`（22）。选中后点"搜索"才重查。

### 2.2 店铺（接口）
`POST hub/api/common/userAccount/list`，body `{"selectOptionsConditionList":[{"selectType":"platform","selectValue":[]}]}`。响应 `optionLabel`/`optionValue`。实测选平台后未触发重新请求（前端本地过滤或需点搜索）。

### 2.3 国家（203 项，无独立请求）
点击"国家"下拉**不触发新请求**，值域来自初始化 `select/list` optionType=9（203 个）。是"国家码+中文国名"混排的收货国家字典，含一个 `****` 脱敏占位项。业务请求体对应两组字段：`selectOptionsConditionList` 中 `{"selectType":"country","selectValue":[]}`，以及独立的 `"consignee_country":[]`。

### 2.4 币种（6）/ 时区（24）
币种 RMB(¥)/USD(＄)/EUR(€)/GBP(￡)/JPY(JPY¥)/AUD(A$)，默认 RMB。时区 UTC-11~+12（无+13/+14），默认 UTC+8(中国)。与功能一字典一致，但本页默认值不同。

## 3. 时间筛选（★动态）
`POST /gsc/api/platform-sale/time-filter`，body `{"filter_type":"platform-sale"}`（与功能一空 body `{}` 不同）：
```json
{"data":[
  {"label":"今日","value":"today","isShow":1},
  {"label":"昨日","value":"yesterday","isShow":1},
  {"label":"上周","value":"last_week","isShow":1},
  {"label":"本周","value":"week","isShow":1},
  {"label":"本月","value":"month","isShow":1},
  {"label":"上月","value":"last_month","isShow":1},
  {"label":"本年","value":"year","isShow":0}
]}
```
计算规则同功能一（相对"今天"动态算，**不写死日期**）：今日=今天全天；昨日=昨天全天；上周=上周一~上周日；本周=本周一~今天；本月=本月1日~今天；上月=上月1日~月末。

请求体黄金模板见 SKILL.md。`sale` 等接口发两组：当期 dateType 跟随按钮；累计组：选 today/yesterday/last_week/week→`month`，选 month/last_month→`year`。

## 4. 更多设置（浮层，右上角）
### 4.1 亚马逊 pending 订单处理（本域原生，后端配置，3 项）
| 选项 | 文案 | config_value |
|---|---|---|
| A | 生成到未付款 | `"0"` |
| B | 生成到已发货，并推送到仓配 | `"1"` |
| C | 生成到已发货，待amazon发货再推送到仓配 | `"2"` |
- 查：`platform-sale/get-erp-amazon-pending-order-config`（空 body）→ `{"configAttribute":"AMAZON_GEN_PENDING_ORDER","configValue":"0"}`（本账号当前=A；功能一账号是 C，不同账号配置不同）。
- 存：`platform-sale/set-erp-amazon-pending-order-config`，body `{"config_value":"2"}`，响应 `code:200`。⚠️ 写操作，提交前二次确认。

### 4.2 店铺销售贡献跳转设置（2 项，纯前端，无保存接口）
A=平台销售概览(`"0"`，默认) / B=亚马逊运营总览(`"1"`)。实测切换再保存，网络里只有 pending 保存接口 → 纯前端行为。现场已恢复 A。

## 5. 业务口径备注（页面说明原文）
### 5.1 数据来源
已授权平台订单管理中**仅** 6 类状态：待发货审核/待发货/冻结/问题件/缺货/已发货。

### 5.2 更新频率
- 两个月前数据：每日 5 点、12 点更昨日（约 2h）。
- 两个月内数据：1 小时 1 次。

### 5.3 币种转换
汇率取【汇率管理】，按订单**付款日期**取汇率（源码 `to_{currencyCode}_paid`）。

### 5.4 数据范围
- 当日数据 1 小时 1 次。
- 最早当前年份往前推一年、从前一年 1/1 起统计。

### 5.5 注意事项
1. **订单销售额含运费，SKU 销售额不含运费**。
2. 自定义筛选范围时不支持同/环比。
3. 仅统计绑定的客服绑定店铺数据。
