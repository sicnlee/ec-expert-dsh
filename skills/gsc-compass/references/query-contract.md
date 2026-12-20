# 全球销售罗盘 · 查询契约（功能一）

> 来源：2026-12-18 browser-skill 实地抓包（欣博跃 EYH9RB）+ 源码 docs（ec-saas-gsc）。页面 `#/sales-compass/index`，业务前缀 `/gsc/api/global-sale-compass/**`。
> 事实优先：请求/响应样例为抓包当日快照，日期/数值随运行日与账号变化，**不得写死**。

## 1. 全部 datacenter 请求清单

| 接口 | 方法 | 用途 | 域 |
|---|---|---|---|
| `/hub/api/common/platform/list` | GET | 全平台字典+图标（前端再按权限过滤） | hub |
| `/hub/api/common/userAccount/list` | POST | 店铺下拉（按平台 selectValue 联动） | hub |
| `/hub/api/search-condition/get-last-search-condition` | POST | 上次查询条件（pageKey=`salesRealTimeDashboard`，前端遗留） | hub |
| `/hub/api/data-task/get-task-max-update-time` | POST | 数据最大更新时间（初始化请求 3 次） | hub |
| `/gsc/api/global-sale-compass/select/list` | POST | 平台(1)/币种(4)/国家(9)下拉 | GSC |
| `/gsc/api/global-sale-compass/sale` | POST | 顶部汇总（销售额/销量/订单，当期+累计两组） | GSC |
| `/gsc/api/global-sale-compass/sale-platform` | POST | 平台销售额贡献 | GSC |
| `/gsc/api/global-sale-compass/sale-char-platform` | POST | 平台销售额查询（带 `order=sale_price desc`） | GSC |
| `/gsc/api/global-sale-compass/sale-platform-user-account` | POST | 店铺销售额贡献（pageNo/pageSize=8） | GSC |
| `/gsc/api/global-sale-compass/sale-region-map` | POST | 订单国家/州分布地图 | GSC |
| `/gsc/api/global-sale-compass/sale-char` | POST | 销售额趋势图 | GSC |
| `/gsc/api/platform-sale/time-filter` | POST | 时间筛选值域（本页共用，请求体 `{}`） | GSC(共用) |
| `/gsc/api/platform-sale/get-erp-amazon-pending-order-config` | POST | 查 pending 配置 | GSC(共用) |
| `/gsc/api/platform-sale/set-erp-amazon-pending-order-config` | POST | 存 pending 配置（写操作，请求体 `{"config_value":"2"}`） | GSC(共用) |

## 2. 下拉值域

### 2.1 平台
- `GET hub/api/common/platform/list`：全平台字典（alabom/alibaba/aliexpress/amazon/... 含图标 `platformIconUrl`），前端按权限过滤。
- `select/list` optionType=1：本账号有销售数据的平台。抓包样例：`amazon`/`b2c`/`semitemu`/`tiktok`（4个）。
- 区分：前者是全平台字典+图标，后者是当前账号有数据的平台，页面"全部平台"下拉显示后者。

### 2.2 店铺
`POST hub/api/common/userAccount/list`，请求体：
```json
{"selectOptionsConditionList":[{"selectType":"platform","selectValue":[]}]}
```
- 平台变化带 `selectValue`（如 `["amazon"]`）重新请求联动过滤；未选平台空数组返回全部。
- 响应 `data[].optionLabel`（显示名）/ `optionValue`（编码，下单用编码）。

### 2.3 币种（optionType=4，固定 6 个）
`RMB(¥)/USD(＄)/EUR(€)/GBP(￡)/JPY(JPY¥)/AUD(A$)`，默认 USD。`mark` 是货币符号。币种切换影响 `to_{currencyCode}_paid`。

### 2.4 国家（optionType=9，按账号数据）
抓包样例：`FA`/`ec_empty`/`波多黎各(PR)`/`美国(US)`（按账号数据变化）。

### 2.5 时区（前端固定 24 个）
UTC-11 ~ UTC+12（无 +13/+14），默认 `UTC -8(美国西部时间，加利福尼亚)`。请求时转数字字符串（UTC-8=`"-8"`）。

## 3. 时间筛选（★动态，按当前运行日算）

### 3.1 快捷按钮值域
`POST /gsc/api/platform-sale/time-filter`，请求体 `{}`：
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
> "本年" isShow=0 不显示；值域来自接口，不是写死。

### 3.2 计算规则（相对"今天"，动态）
| 按钮 | dateType | 计算规则 |
|---|---|---|
| 今日 | today | 今天 00:00:00 ~ 今天 23:59:59 |
| 昨日 | yesterday | 昨天全天 |
| 上周 | last_week | 上周一 00:00:00 ~ 上周日 23:59:59 |
| 本周 | week | 本周一 00:00:00 ~ 今天 23:59:59 |
| 本月 | month | 本月1日 00:00:00 ~ 今天 23:59:59 |
| 上月 | last_month | 上月1日 00:00:00 ~ 上月最后一天 23:59:59 |

### 3.3 请求体黄金模板（所有查询接口通用）
```json
{
  "selectOptionsConditionList":[
    {"selectType":"platform","selectValue":[]},
    {"selectType":"userAccount","selectValue":[]},
    {"selectType":"country","selectValue":[]}
  ],
  "timeCondition":{"timeZone":"-8","startTime":"<按规则计算>","endTime":"<按规则计算>","dateType":"last_week"},
  "summary_date_text":["<开始>","<结束>"],
  "currencyCode":"USD",
  "time_filter":"last_week"
}
```
- 点时间按钮并发请求多个接口，`sale` 等**同时发两组**：一组"当期"（dateType 跟随按钮），一组"累计"（dateType 固定 `month` 显示"X月累计"或 `year` 显示"今年累计"）。
- `time_filter`=按钮值；`timeCondition.dateType`=实际查数维度；`summary_date_text`=顶部展示文案时间范围。

### 3.4 自定义时间
两个 readonly 输入框点击弹日期选择器，选择后写入 `timeCondition.startTime/endTime`，`dateType` 通常为空 → `calendarAligned=true` 纯日历对齐，**不走同环比三查**。

## 4. 更多设置（浮层，右上角）

### 4.1 亚马逊 pending 订单处理（后端配置，3 项）
| 选项 | 文案 | config_value |
|---|---|---|
| A | 生成到未付款 | `"0"` |
| B | 生成到已发货，并推送到仓配 | `"1"` |
| C | 生成到已发货，待amazon发货再推送到仓配 | `"2"` |
- 查：`platform-sale/get-erp-amazon-pending-order-config`（空 body）→ `{"configAttribute":"AMAZON_GEN_PENDING_ORDER","configValue":"2"}`。
- 存：`platform-sale/set-erp-amazon-pending-order-config`，body `{"config_value":"2"}`（下划线），响应 `code:200`。
- ⚠️ 写操作，提交前须用户二次确认。

### 4.2 店铺销售贡献跳转设置（2 项，纯前端，无保存接口）
| 选项 | 文案 | 值 |
|---|---|---|
| A | 平台销售概览 | `"0"`（默认） |
| B | 亚马逊运营总览 | `"1"` |
- 实测切换 A↔B 点保存，网络里**只有** pending 保存接口，无跳转配置接口 → 纯前端行为（控制点击店铺名时跳转目标）。持久化方式未深挖。

### 4.3 现场状态
摸排时 pending 保持 C(值2)、跳转恢复 A(值0)，未破坏演示数据。

## 5. 小程序入口
点「小程序」按钮 → 二维码浮层（"微信扫码，访问小程序"，易仓 ECCANG 小程序码）。用户索要时按会话保存的二维码图片返回。

## 6. 业务口径备注（页面说明原文）

### 6.1 数据来源
已授权平台订单管理中**仅** 6 类状态：待发货审核/待发货/冻结/问题件/缺货/已发货。

### 6.2 更新频率
- 两个月前数据：每日 5 点、12 点更昨日（约 2h）。
- 两个月内数据：1 小时 1 次。

### 6.3 币种转换
汇率取【汇率管理】，按订单**付款日期**取汇率换算（源码 `to_{currencyCode}_paid` 的 `_paid`）。

### 6.4 数据范围
- 当日数据 1 小时 1 次。
- 最早为当前年份往前推一年、从前一年 1/1 起统计。

### 6.5 注意事项
1. SKU 维度【总销售额】= 订单商品单价 × 数量，**不含运费**。
2. 订单维度【总订单销售额】= 商品单价 × 数量 + 运费，**含运费**。
3. 自定义筛选范围时不支持同/环比。
4. 仅统计用户中心绑定的客服绑定店铺数据。
