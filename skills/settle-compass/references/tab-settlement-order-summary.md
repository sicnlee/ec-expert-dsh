# D 结算利润 · 订单汇总（第 5 个 tab） 运行时契约

> **来源**：生产页面逐条件实测（2026-12-09 / 12-10）+ 浏览器抓包 + 前端 bundle `sr3-index2.js` 源码反查；证据底稿不随专家包分发，本文只保留运行时契约结论。

---

> 【专家包内运行时契约 · D 结算利润】本文由生产页面逐条件实测整理，供 `settle-compass` 在运行时把自然语言组装成查询参数、下钻与导出请求。**抓包 / 截图 / bundle 底稿不随专家包分发**，本文只保留运行时需要的契约结论。
>
> ## 业务隔离红线（最高优先级）
> - 本文件只记录 **D / 结算利润（`/mpf/api/**` 七页签）** 的接口、页面属性、请求参数、值域与字段；**严禁**与 `gic-compass`（库存罗盘 `/gic/api/**`）、`mpprofit-compass`（多平台利润 `/mpp/api/**` + `/scs/api/**`）互相套用接口 / 字段 / 枚举 / 参数校验 / 导出行为。
> - **C 是预估毛利、D 是结算利润**，同一句「毛利」两边数字必然不同，结论旁必须写明口径。
> - 两条红线：① 专家运行时**禁 SQL**，只走 HTTP 接口；② 业务 token 只存包外 `~/.dsh/yecai-center/yecai-runtime-token.local`，绝不进包 / zip / 日志 / 交付物；JEV apiKey 为非明文载体、运行时零回显。
> - **取数通道唯一**：`yecai_secure_call.py api --host datacenter --path /mpf/api/...`（须加 `MSYS_NO_PATHCONV=1`）；mpf 取不到 → 如实回报「取数未完成」，**不得换源兜底**（nexus / ratel 旧通道已物理移除）。
> - 认证失效是 **HTTP 200 + 业务码 `9999` + 中文「登录失效」**，不是 401；此时停下、提示用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure）。
## 意图识别卡（速查 · 路由层）

> 下方 §1 是同一张卡的详细展开版；本节供主理人「马上分辨用户问的是哪个业务功能」时优先读。

| 项 | 值 |
|---|---|
| 所属 tab | **订单汇总（第 5 个 tab）** |
| **归属键** | `/mpf/api/order-summary/**` |
| 典型问法 / 关键词 | 按订单号 / 流水号查订单；点订单号进详情看**结算明细 / 商品明细 / 出库明细 / 结算批次** 4 个 tab 全维度；导出订单汇总 / 订单明细；结算状态筛选 |
| 易混淆点 | ★ 详情 4 个 tab 各有独立端点与请求体；详情响应含 **77 项费项字典**（`queryCompanyFee`），列是动态的；本 tab 比结算报告 tab 多 1 种日期条件；`sortField` 非法列名会拼进 SQL 直接报错 |
| 与相邻 tab 边界 | vs 第 6 tab 结算报告（对账状态 0~5、反对账 / 强制成功等写操作）；vs **C 域订单统计**（`/mpp/api` 预估毛利、单笔 `detail`） |

**承载代表**：`yecai-settle-representative`（陆清源）—— `settle` / `both_settle` 只派他，**不得派盈致明**。

**挂起项**：文中标注「待确认 / 挂起 / 未实测 / 未真实提交」的条目**不作运行时结论**，遇到时如实说明未验证，不替用户拍板、不改路由脚本。


## 1. 功能定位与归属键（意图识别卡）

| 项 | 值 |
|---|---|
| 所属业务域 | **D / 结算利润 settle（`settle-compass`）**，归属键 `/mpf/api/**` |
| 菜单 tab | 「订单汇总」，结算利润七页签里的**第 5 个 tab**：店铺 / SellerSKU / 仓库SKU / 负责人 / **订单汇总** / 结算报告 / 费用项目映射 |
| **归属接口前缀（硬键）** | **`/mpf/api/order-summary/**`**（主查询 `page`/`queryTotal` + 详情 4 端点）+ `/mpf/api/user-account/queryCompanyFee`（费项字典） |
| 页面前端 | `settlement-profit.eccang.com`（Vite 独立前端）；入口免登链接 `home.eccang.com/entry/<code>/ERP/settlement_profit#/settlement-profit/index` |
| 数据域名 | **`datacenter.eccang.com/mpf/api/**`（主）+ `datacenter.eccang.com/hub/api/**`（平台/店铺/值域/列配置）+ `mfc.eccang.com/mfc/api/**`（隐藏零值配置写入）**；三域并存 |
| 前端 pageType / 常量 | `mv="settlementOrderSummary"`、`bTe="settlement_order_summary_columns"`、`xE="settlement_order_summary_hide_zero"`、`wTe="settlement_order_summary_view"`、`STe="ORDER_SUMMARY"`、`TTe="ORDER_SUMMARY_DETAIL"` |
| **典型问法/关键词** | 订单汇总、某个订单号的结算利润、订单毛利/净利明细、订单费项明细、结算明细、商品明细、出库明细、结算批次、流水号、平台收入/出库成本/线下费用/平台支出/税费、按订单号查、按币种查、按结算/创建/发货日期查 |
| **易混淆点（★ 高优先）** | ① **≠ C「多平台利润」**：C 是 `/mpp/api`、`/scs/api`（**预估毛利**），本功能是 `/mpf/api/order-summary/**`（**实际结算利润**），「毛利」必须写明口径；② **≠ 第 6 tab「结算报告」**（`/mpf/api/report/**` + `/mpf/api/task/**`），结算报告查的是**平台账单原始流水 + 对账状态机**，本 tab 查的是**按订单聚合后的利润结果 + 订单详情**；③ **≠ 第 8 tab「费用项目映射」**（`/mpf/api/fee-item/**`，管费项字典配对）；④ ★ 本 tab 的「结算状态」值域是 **3 项（已发货已结算/已发货未结算/已结算未发货，1/2/3）**，与第 6 tab 的「对账状态」**0~5（未对账/对账中/对账成功/对账失败/强制对账成功/重新对账）完全不同**，严禁套用 |
| **与相邻 tab 边界** | 店铺/SellerSKU/仓库SKU/负责人 是按维度**分组汇总**；本 tab 是**逐订单明细行**（一行一个订单号），并支持点订单号下钻到 4 个详情 tab；用户问「某订单号结算利润多少、费项构成、商品/仓库 SKU 分摊、结算批次流水」→ 本 tab |

---

## 2. 页面结构与初始化请求

- 顶部业务菜单：利润报表 / 市场归属设置 / 品类分析 / 线下费用导入 / **结算利润**；功能 tab 栏：店铺 / SellerSKU / 仓库SKU / 负责人 / **订单汇总** / 结算报告 / 费用项目映射。
- **查询区**（`form` 下 5 个语义块 + 按钮块）：
  | 顺序 | 块 class | 控件 | 默认值 |
  |---|---|---|---|
  | 1 | `div.platform` | 自定义 `div.selectBox` 多选 popover | `aliexpress` |
  | 2 | `div.userAccount` | 自定义 `div.selectBox` 多选 popover | 空（placeholder「店铺」） |
  | 3 | `div.currencyCode` | antd Select（单选） | **原币种** |
  | 4 | `div.dateType` | CompactSelect（左下拉选日期类型 + 右侧月区间） | **结算日期 + 按月 + 上一个月**（实测 `2026-11 ~ 2026-11`） |
  | 5 | `div.orderIdSearch` | CompactSelect（类型下拉 + 输入框 + 批量 textarea） | 类型「订单号」、输入空 |
  | 6 | 按钮块 | 保存视图 / 搜索 / 重置 | — |
- 查询区下方独立一行：**☑「勾选后，订单明细中金额为 0 的费项将隐藏」**（`getHideZeroConfig` 读取、保存走 MFC 写端点），右侧有刷新/列设置/下载图标。
- 结果表：**24 列**（见 §6）+ 固定左列「订单号」+「所有页总计」行 + 分页（20 条/页）。
- **切到本 tab 触发的 7 个初始化/联动接口**（实测 sequence 763~800）：
  `GET /mpf/api/common/settlement/status/list`、`POST /hub/api/common/select/list`、`POST /hub/api/page-columns/getConfig`、`POST /hub/api/search-condition/get-view-plan-list`、`POST /hub/api/data-task/get-task-max-update-time`、`POST /hub/api/page-columns/getHideZeroConfig`、`POST /mpf/api/fee-item/init-fee-item`，随后 `order-summary/page` + `queryTotal` + `hub/api/common/userAccount/list`。
- 页面整体初始化（未切 tab 时，默认停在结算报告 tab）另有：`GET /hub/api/common/platform/list`、`POST /hub/api/page-columns/getConfig`、`POST /hub/api/search-condition/get-view-plan-list`、`POST /hub/api/common/userAccount/list`、`POST /mpf/api/fee-item/init-fee-item`、`POST /mpf/api/report/page` + `report/queryTotal`。**这些是上一 tab 的请求，归属上不要混进本 tab 契约**。

---

## 3. 主查询契约（实测 612 字节请求体）

`POST datacenter.eccang.com/mpf/api/order-summary/page`（`queryTotal` 同体，仅换端点）

```json
{
  "pageNo": 1, "pageSize": 20,
  "selectOptionsConditionList": [
    {"selectType":"platform","selectValue":["aliexpress"]},
    {"selectType":"userAccount","selectValue":[]},
    {"selectType":"settlementStatus","selectValue":[]},
    {"selectType":"orderType","selectValue":[]},
    {"selectType":"isMerge","selectValue":[]}
  ],
  "inputOptionsConditionList": [
    {"inputType":"orderId","inputValue":[]},
    {"inputType":"productSku","inputValue":[]}
  ],
  "timeCondition": {
    "timeType":"settlementTime",
    "startTime":"2026-11-01 00:00:00",
    "endTime":"2026-11-30 23:59:59",
    "dateType":"month"
  },
  "currencyCode":"原币种",
  "sortField":"", "sortOrder":"desc", "pageTotalType":1
}
```

- **5 个 `selectType`**：`platform` / `userAccount` / `settlementStatus` / `orderType` / `isMerge`；**2 个 `inputType`**：`orderId` / `productSku`。
- `timeCondition.timeType` 默认 `settlementTime`；`dateType:"month"` 按月；`startTime/endTime` 是月首/月末的完整时间戳。
- `currencyCode` 传**中文「原币种」或币种代码**（不是数字 code）。
- `pageTotalType:1` 对应「所有页总计」；`sortField` 为空默认不排序，`sortOrder:"desc"`。
- **源码组装佐证**：`pageNo:e.pageNo||1, pageSize:e.pageSize||20, pageTotalType:e.pageTotalType??1`；默认筛选器函数产出 `{platform:[],userAccount:[],currencyCode:"原币种",status:[],orderType:[],isMerge:[],dateType:"settlementTime",pickerType:"month",startDate:<上月>,endDate:<上月>,orderIdType:"orderId",orderIdSearch:"",orderIdSearchArr:[],skuType:"productSku",skuSearch:"",skuSearchArr:[]}`。

**列表响应 `data.records[]`（34 字段，实测 6 条）**：
`orderId, platformUserName, userAccount, platform, warehouseCode, warehouseName, warehouseNameStr, settlementStatus, settlementStatusCode, orderType, orderTypeValue, isMerge, dateCreate, dateWarehouseShipping, statementTime, statementTimes, warehouseSku, warehouseSkuStr, saleQuantity, returnQuantity, orderCurrency, orderCurrencySymbol, settlementAmount, platformIncome, outboundCost, offlineCost, grossProfit, grossProfitRate, grossProfitRateBigDecimal, tax, platformOut, netProfit, netProfitRate, netProfitRateBigDecimal, systemNote`

**`queryTotal` 响应 `data`（合计字段）**：`saleQuantityTotal, returnQuantityTotal, settlementAmountTotal, platformIncomeTotal, outboundCostTotal, offlineCostTotal, grossProfitTotal, grossProfitRateTotalBigDecimal, grossProfitRateTotal, taxTotal, platformOutTotal, netProfitTotal, netProfitRateTotalBigDecimal, netProfitRateTotal, orderCurrency, orderCurrencySymbol`（实测 7 销量 / -15.88 结算金额 / -46.003 毛利 / 184.83% 毛利率 / -36.993 净利）。

---

## 4. 查询条件逐项（用户点名 6 类，全部覆盖）

### ① 店铺请求接口（真实可见）
`POST datacenter.eccang.com/hub/api/common/userAccount/list`
- 请求体：`{"selectOptionsConditionList":[{"selectType":"platform","selectValue":["aliexpress"]}]}`（**按当前平台过滤**）。
- 响应 `data:[{optionLabel,optionValue}]`（实测 9 项、含重复项）：`HT-01/HATITUO01`、`aliexpress_test_01`、`aliexpress_test_02`、`eccang_01`、`xxxx_he` 等。
- **实测：点开店铺下拉不触发新接口**（值域在初始化/切平台时已取好）；**切换平台才重新拉**（第42批结算报告 tab 同口径）。
- 源码 `I_e` → `/api/common/userAccount/list`（baseURL=HUB）；`Qn()` 包装调用。

### ② 币种（★ 接口，非前端常量）
- UI 值域实测（点开 `div.currencyCode .ant-select-selector`，只读提取 option）：**原币种 / RMB / USD / EUR / GBP / JPY / AUD**（7 项，与用户给定一致），**单选**、默认「原币种」。
- 真实来源接口：`POST datacenter.eccang.com/hub/api/common/select/list`，请求体 **`{"pageType":"settlementOrderSummary"}`**。
- 源码实证：`P_e=e=>je.postRequest({url:"/api/common/select/list",params:e,baseURL:We("HUB")})`；映射表 `s1e={1:"platform",4:"currency",5:"operationManager",7:"categoryLevel1",8:"categoryLevel3",12:"orderType",16:"isMerge",multiChannelDelivery:"multiChannelDelivery"}`；`Il(pageType)` 把响应按 `optionType` 分桶，**`eo(e)` 取 `.currency`** 即币种值域。`Ha(e)` 取 `.platform`、`f1e(e)` 取 `.multiChannelDelivery`。
- **实测：点开币种下拉不触发新接口**（初始化一次性返回、纯前端渲染）。⚠️ 该接口 body 约 253 KB，抓包工具未保留完整响应文本；**各 `optionValue` 编码未取到**（见 §9 挂起）。

### ③ 多种日期查询条件（★ 本 tab 4 种，比结算报告 tab 多 1 种）
- 控件：`div.dateType` CompactSelect，左侧日期类型下拉 + 右侧月区间（`2026-11 → 2026-11`），`dateRangePicker` 类型，`rangeFields:["startDate","endDate"]`。
- **源码 options 全 4 项**：
  | label | value |
  |---|---|
  | 结算日期 | `settlementTime`（默认） |
  | 创建日期 | `createTime` |
  | 发货日期 | `shippingTime` |
  | 报告期间 | `settlementRange` |
- 联动 `zb()`：选「报告期间」强制 `dateType="settlementRange"`；切回其它类型还原 `settlementTime`。
- ⚠️ **与第 6 tab「结算报告」差异**：结算报告 tab 是 3 项（结算日期/更新日期/报告期间），**无「创建日期」、多「更新日期 `updateTime`」** —— 两 tab 日期类型值域不可互套。

### ④ 支持订单号查询
- 控件：`div.orderIdSearch` CompactSelect，`filterName:"订单号"`，`isShowSelect` + `isShowInput` + `isShowTextarea`（批量 `orderIdSearchArr`，`limitCount:500`）。
- **类型下拉实测只有 1 项「订单号」**（`selectOptions:{prop:"orderIdType",options:[{label:"订单号",value:"orderId"}]}`，浮层 option `aria-selected=true`）。
- 输入 → 主查询体 `inputOptionsConditionList` 里 `{"inputType":"orderId","inputValue":["<输入值>"]}`。
- 另有 `skuType` 控件（**默认隐藏 `show:!1`**）：`OTe=[{label:"SellerSKU",value:"productSku"},{label:"仓库SKU",value:"warehouseSku"},{label:"产品名称",value:"productTitle"}]`；主查询体固定带第二项 `{"inputType":"productSku","inputValue":[]}` 即由此而来。
- 保存视图样例 `conditionValue` 佐证：`{"platform":["aliexpress"],"userAccount":["aliexpress_test_01"],"currencyCode":"原币种","orderIdSearch":"1234567","orderIdType":"orderId","skuType":"productSku"}`。

### ⑤ 平台通过接口获取
`GET datacenter.eccang.com/hub/api/common/platform/list`（**无 body**），响应 `data:[{platform,platformIconUrl}]`（全平台列表，含图标 URL）。源码 `Z3()` 缓存、`d1e()` 取图标。
- 平台下拉是**多选 popover**（`.ant-popover.Vselect2Down`）：含「全选」、每项的「仅选此项」、「按住 shfit 可以快速多选」提示、「取消」「搜索」。
- 实测选项（浮层可见部分）：`aliexpress / aliexpresscn / amazon / amazonvc / ascp / b2c / coupang / ebay / gigacloud / homedepot / kogan / lowes / m2c / manomano / mercado / mercadocbt / ...`（虚拟滚动/搜索，全量以接口为准）。
- **平台是分页级全局条件**：切换后 `platform` 变化、`userAccount` 清空并重取店铺，整套联动重跑。
- **实测：点开平台下拉不触发新接口**（初始化时已取好）。

### ⑥ 店铺也是通过接口获取
同 ①（`userAccount/list`）。补充：店铺 popover 与平台 popover 同为 `div.selectBox` + `Vselect2Down` 多选样式（全选/仅选此项/shift 多选/取消/搜索）；**点开不触发新接口，仅切平台时重取**。

### 补充：结算状态接口（本 tab 特有）
`GET datacenter.eccang.com/mpf/api/common/settlement/status/list`（无 body），响应 3 项：
`已发货已结算(1) / 已发货未结算(2) / 已结算未发货(3)`。源码 `Ao()` 带缓存 `dv`。对应表格「状态」列 `settlementStatus`/`settlementStatusCode`。

---

## 5. 订单号详情（★ 本批核心，4 个 tab 全维度）

**入口**：点击结果表固定左列「订单号」（`div.truncate.text-main`，如 `ORD0c4f087f3cf5851`）→ 打开**抽屉「订单详情」**（`@e921 button "Close"` 关闭）。
**点击同时触发 2 个接口**：`POST /mpf/api/user-account/queryCompanyFee`（费项字典）+ `POST /mpf/api/order-summary/queryDetail`（详情主数据）。

### 5.0 详情头部信息区（全部字段）
| 区块 | 内容 |
|---|---|
| 标题 | 订单详情 |
| 基本信息行 | 订单号 `ORD0c4f087f3cf5851` ｜ 店铺 `ALIAS_5dc5d00c2a0e008` ｜ 结算状态 `已发货已结算` ｜ 创建日期 `2026-09-15` ｜ 发货日期 `2026-09-15` ｜ 结算日期 `2026-11-29` |
| **利润公式区 1** | 毛利 `＄-8.81` = 平台收入 `＄-4.94` + 出库成本 `＄-3.87` + 线下费用 `＄0` |
| **利润公式区 2** | 净利润 `＄-8.41` = 毛利 `＄-8.81` + 税费 `＄0` + 平台支出 `＄0.4` |
| **利润率区** | 毛利率 `178.340%` = 毛利 ÷ 平台收入 × 100%；净利率 `170.243%` = 净利润 ÷ 平台收入 × 100% |
| ★ 口径 | 与第39批源码 SQL 一致：`grossProfit = ROUND(platformIncome + outboundCost + offlineCost, 3)`、`settlementAmount = platformIncome + tax + platformOut`、`netProfit = grossProfit + tax + platformOut` |

### 5.1 详情 tab 总览与端点
| tab | 端点 | 响应形态 | 表格维度 |
|---|---|---|---|
| **结算明细**（默认选中） | `POST /mpf/api/order-summary/queryDetail` | `data` 对象（93 字段） | 5 大费项分组，逐项金额 + 合计 |
| **商品明细** | `POST /mpf/api/order-summary/queryOrderSellerSku` | `data.records[]` | SellerSKU 分摊表 + 费项明细表 + 净利 |
| **出库明细** | `POST /mpf/api/order-summary/queryOrderWarehouseSku` | `data.records[]` | 仓库SKU 分摊表 + 费项明细表 + 净利 |
| **结算批次** | `POST /mpf/api/order-summary/queryOrderDetail` | `data` **数组** | 流水号 / 结算日期 / 费项 / 费用类型 / 金额 |

### 5.2 详情请求体（4 个 tab 通用，仅个别字段不同）
```json
{
  "orderId":"ORD0c4f087f3cf5851",
  "pageNo":1,"pageSize":20,
  "selectOptionsConditionList":[
    {"selectType":"userAccount","selectValue":["STORE_32e4d5339675353"]},
    {"selectType":"platform","selectValue":["aliexpress"]}
  ],
  "inputOptionsConditionList":[
    {"inputType":"orderId","inputValue":[]},
    {"inputType":"productSku","inputValue":[]}
  ],
  "timeCondition":{"timeType":"settlementTime","startTime":"2026-11-01 00:00:00","endTime":"2026-11-30 23:59:59","dateType":"month"},
  "currencyCode":"原币种",
  "sortField":"","sortOrder":"desc","pageTotalType":1
}
```
- ★ **与主查询体的关键差异**：`selectOptionsConditionList` **只剩 2 项**（`userAccount` 且被填成该行的具体账号 `STORE_...`、`platform`），不再是主查询的 5 项；并**新增顶层 `orderId`**。
- ★ **结算批次 tab 特例**：`sortField:"statementTime"`（其它 3 个 tab 为 `""`）。
- `queryCompanyFee` 请求体实测 `{"pageNo":1,"pageSize":20}`（源码 `ASe=(e={})` 默认空对象）。

### 5.3 「结算明细」tab（默认）
- **5 大分组，逐费项金额 + 组合计**（实测）：
  | 分组 | 合计 | 示例费项 |
  |---|---|---|
  | 平台收入 | `＄ -4.94` | 商品销售额、商品退款 `＄-4.94`、买家运费、买家运费-退款、平台补贴费、平台补贴费-退款、礼品包装、礼品包装-退款、促销折扣、促销折扣-退款、其他收入（订单级别）、其他收入（订单级别）-退款、其他收入、其他收入-退款 |
  | 出库成本 | `＄ -3.87` | 采购成本 `＄-1.515`、采购运费、采购税费、头程运费、头程税费、各退货项、包材费用、派送运费 `＄-2.354` |
  | 线下费用 | `＄ 0` | `M_店铺成本`、`M_仓库成本`、`M_测试`、`M_网红推广费`、`M_营销活动`、`M_税费`、`M_仓储操作费`、`M_尾程附加费`、`M_RMA退货` |
  | 平台支出 | `＄ 0.4` | 销售佣金-退款 `＄-0.14`、其他交易费-退款 `＄0.01`、推广成本-退款 `＄0.54`、广告费、服务费、仓储费用、多渠道配送费、退款管理费、联盟佣金、智能营销、其他-未归类费用 等 |
  | 税费 | `＄ 0` | 商品税、运费税、促销折扣税、其他税费、代扣代缴税款（各有 -退款 配对项） |
- `queryDetail` 响应 `data` **93 个字段**：18 个汇总/元字段 + **75 个动态 `fx*` 列**（`fx001`~`fx070`、`fxm001`~`fxm009`）。汇总字段：`companyFees, currencyCode, grossProfit, grossProfitRate, netProfit, netProfitRate, offlineCost, orderCurrency, orderCurrencySymbol, ordercurrency, outboundCost, platformIncome, platformOut, returnQuantity, saleQuantity, settlementStatus, tax, totalSaleQuantity`。
- **动态列 = 费项字典的 `propertyName`**：前端用 `companyFees`（77 项）渲染列头，用同名 `fxNNN` 字段取金额。

### 5.4 「商品明细」tab
- 表 1：**SellerSKU / 运营负责人 / 销量 / 单价 / 合计 / 分摊比例**（实测 `ECsku_1 | EC_SYS | 0 | ＄17.274 | ＄17.274 | 100.000%`）。
- 表 2：**费用项目（仅统计金额≠0 的费项）/ 费用类型 / 取值来源 / 流水号 / 金额**（实测 商品退款/平台收入/结算报告/`SNc61548e7b4b0185`/`＄-4.94`、推广成本-退款、其他交易费-退款、销售佣金-退款、采购成本、派送运费…）。
- 表 3：**净利：`-- ＄-8.41`**。
- 响应 `data.records[]`（实测 1 条）特有字段：`sellerSku, productSkuUserName, skuPrice, unitSkuPrice, skuRate, opquantity, otherunknowntype, otherunknown, rn, serialNumber`，以及完整 `fx*`/`fxm*` 动态列 + 大小写两套汇总字段（`platformincome`/`platformIncome`、`outboundcost`/`outboundCost` 等并存）。

### 5.5 「出库明细」tab
- 表 1：**仓库SKU / 销量 / 单价 / 合计 / 分摊比例**（实测 `ECsku_2 | 1 | ＄17.274 | ＄17.274 | 100.000%`）。
- 表 2、表 3 与商品明细同构（费项明细 + 净利）。
- 响应 `data.records[]` 特有字段：`warehouseSku`（其余与商品明细同构，但**无** `sellerSku`/`productSkuUserName`）。

### 5.6 「结算批次」tab
- 表格：**流水号 / 结算日期（可排序）/ 费用项目（仅统计金额≠0 的费项）/ 费用类型 / 金额**。
- 响应 `data` 是**数组**（实测 4 条），字段仅 8 个：`orderId, serialNumber, statementTime, ecFeeItemName, feeType, feeAmount, currency, currencySymbol`。
- 样例：`{"orderId":"ORD0c4f087f3cf5851","serialNumber":"SNc61548e7b4b0185","statementTime":"2026-11-29","ecFeeItemName":"商品退款","feeType":"平台收入","feeAmount":-4.94,"currency":"USD","currencySymbol":"＄"}`。

### 5.7 费项字典全集（77 项，`queryCompanyFee` 实测）
`POST /mpf/api/user-account/queryCompanyFee` → `data:[{ecFeeItemCode,ecFeeItemName,feeType,valueSource,feeItemDescription,propertyName,...}]`
按 `feeType` 分组：**平台收入 14 / 出库成本 12 / 平台支出 29 / 税费 11 / 销·退货量 2 / 线下费用 9 = 77**；按 `valueSource`：**结算报告 54 / 多平台利润 14 / 线下费用导入 9**。

| 编码 | 名称 | 费用类型 | propertyName | 取值来源 |
|---|---|---|---|---|
| FX001 | 商品销售额 | 平台收入 | fx001 | 结算报告 |
| FX002 | 商品退款 | 平台收入 | fx002 | 结算报告 |
| FX003 | 买家运费 | 平台收入 | fx003 | 结算报告 |
| FX004 | 买家运费-退款 | 平台收入 | fx004 | 结算报告 |
| FX005 | 平台补贴费 | 平台收入 | fx005 | 结算报告 |
| FX006 | 平台补贴费-退款 | 平台收入 | fx006 | 结算报告 |
| FX007 | 礼品包装 | 平台收入 | fx007 | 结算报告 |
| FX008 | 礼品包装-退款 | 平台收入 | fx008 | 结算报告 |
| FX009 | 促销折扣 | 平台收入 | fx009 | 结算报告 |
| FX010 | 促销折扣-退款 | 平台收入 | fx010 | 结算报告 |
| FX011 | 其他收入（订单级别） | 平台收入 | fx011 | 结算报告 |
| FX012 | 其他收入（订单级别）-退款 | 平台收入 | fx012 | 结算报告 |
| FX062 | 其他收入 | 平台收入 | fx062 | 结算报告 |
| FX063 | 其他收入-退款 | 平台收入 | fx063 | 结算报告 |
| FX013 | 采购成本 | 出库成本 | fx013 | 多平台利润 |
| FX014 | 采购运费 | 出库成本 | fx014 | 多平台利润 |
| FX015 | 采购税费 | 出库成本 | fx015 | 多平台利润 |
| FX016 | 头程运费 | 出库成本 | fx016 | 多平台利润 |
| FX017 | 头程税费 | 出库成本 | fx017 | 多平台利润 |
| FX018 | 采购成本-退货 | 出库成本 | fx018 | 多平台利润 |
| FX019 | 采购运费-退货 | 出库成本 | fx019 | 多平台利润 |
| FX020 | 采购税费-退货 | 出库成本 | fx020 | 多平台利润 |
| FX021 | 头程运费-退货 | 出库成本 | fx021 | 多平台利润 |
| FX022 | 头程税费-退货 | 出库成本 | fx022 | 多平台利润 |
| FX023 | 包材费用 | 出库成本 | fx023 | 多平台利润 |
| FX024 | 派送运费 | 出库成本 | fx024 | 多平台利润 |
| FX027 | 销售佣金 | 平台支出 | fx027 | 结算报告 |
| FX028 | 销售佣金-退款 | 平台支出 | fx028 | 结算报告 |
| FX029 | 其他交易费 | 平台支出 | fx029 | 结算报告 |
| FX030 | 其他交易费-退款 | 平台支出 | fx030 | 结算报告 |
| FX031 | 卖家运费 | 平台支出 | fx031 | 结算报告 |
| FX032 | 卖家运费-退款 | 平台支出 | fx032 | 结算报告 |
| FX033 | 仓储费用 | 平台支出 | fx033 | 结算报告 |
| FX034 | 仓储费用-退款 | 平台支出 | fx034 | 结算报告 |
| FX035 | 长期仓储费 | 平台支出 | fx035 | 结算报告 |
| FX036 | 长期仓储费-退款 | 平台支出 | fx036 | 结算报告 |
| FX037 | 其他仓储费 | 平台支出 | fx037 | 结算报告 |
| FX038 | 其他仓储费-退款 | 平台支出 | fx038 | 结算报告 |
| FX039 | 广告费 | 平台支出 | fx039 | 结算报告 |
| FX040 | 广告费-退款 | 平台支出 | fx040 | 结算报告 |
| FX041 | 推广成本 | 平台支出 | fx041 | 结算报告 |
| FX042 | 推广成本-退款 | 平台支出 | fx042 | 结算报告 |
| FX043 | 服务费 | 平台支出 | fx043 | 结算报告 |
| FX044 | 服务费-退款 | 平台支出 | fx044 | 结算报告 |
| FX045 | 其他支出（订单级别） | 平台支出 | fx045 | 结算报告 |
| FX046 | 其他支出（订单级别）-退款 | 平台支出 | fx046 | 结算报告 |
| FX047 | 其他支出 | 平台支出 | fx047 | 结算报告 |
| FX048 | 其他支出-退款 | 平台支出 | fx048 | 结算报告 |
| FX049 | 其他-未归类费用 | 平台支出 | fx049 | 结算报告 |
| FX064 | 广告费（订单级别） | 平台支出 | fx064 | 结算报告 |
| FX065 | 广告费（订单级别）-退款 | 平台支出 | fx065 | 结算报告 |
| FX066 | 多渠道配送费 | 平台支出 | fx066 | 结算报告 |
| FX068 | 退款管理费 | 平台支出 | fx068 | 结算报告 |
| FX069 | 联盟佣金 | 平台支出 | fx069 | 结算报告 |
| FX070 | 智能营销 | 平台支出 | fx070 | 结算报告 |
| FX050 | 商品税 | 税费 | fx050 | 结算报告 |
| FX051 | 商品税-退款 | 税费 | fx051 | 结算报告 |
| FX052 | 运费税 | 税费 | fx052 | 结算报告 |
| FX053 | 运费税-退款 | 税费 | fx053 | 结算报告 |
| FX054 | 促销折扣税 | 税费 | fx054 | 结算报告 |
| FX055 | 促销折扣税-退款 | 税费 | fx055 | 结算报告 |
| FX056 | 其他税费（订单级别） | 税费 | fx056 | 结算报告 |
| FX057 | 其他税费（订单级别）-退款 | 税费 | fx057 | 结算报告 |
| FX058 | 其他税费 | 税费 | fx058 | 结算报告 |
| FX059 | 其他税费-退款 | 税费 | fx059 | 结算报告 |
| FX067 | 代扣代缴税款 | 税费 | fx067 | 结算报告 |
| FX060 | 销量 | 销/退货量 | saleQuantity | 多平台利润 |
| FX061 | 退货量 | 销/退货量 | returnQuantity | 多平台利润 |
| FXM001 | M_店铺成本 | 线下费用 | fxm001 | 线下费用导入 |
| FXM002 | M_仓库成本 | 线下费用 | fxm002 | 线下费用导入 |
| FXM003 | M_测试 | 线下费用 | fxm003 | 线下费用导入 |
| FXM004 | M_网红推广费 | 线下费用 | fxm004 | 线下费用导入 |
| FXM005 | M_营销活动 | 线下费用 | fxm005 | 线下费用导入 |
| FXM006 | M_税费 | 线下费用 | fxm006 | 线下费用导入 |
| FXM007 | M_仓储操作费 | 线下费用 | fxm007 | 线下费用导入 |
| FXM008 | M_尾程附加费 | 线下费用 | fxm008 | 线下费用导入 |
| FXM009 | M_RMA退货 | 线下费用 | fxm009 | 线下费用导入 |

> ★ 线下费用 9 项与第27–30批 C 域「多平台利润-线下费用」的自定义费用项一致（`M_` 前缀、上限 30），说明**结算利润的线下费用取自 C 域线下费用导入数据**，但本 tab 通过 `/mpf/api/**` 消费，不直连 `/mpp/api/custom-fee/**`。

---

## 6. 页面属性（列 / 按钮 / 控件）

**24 列（`getConfig` body `{"pageKey":"settlement_order_summary_columns"}` 的真实 `pageValue`，全部 `visible:true`）**：
`orderId(fixed:left,sort0), platformUserName, platform, settlementStatus, orderType, isMerge, dateCreate, dateWarehouseShipping, statementTime, settlementRange, saleQuantity, returnQuantity, orderCurrency, settlementAmount, platformIncome, outboundCost, offlineCost, grossProfit, grossProfitRate, tax, platformOut, netProfit, netProfitRate, systemNote`

**列头能力**：
- 带 `question-circle` 说明提示：销量 / 退货量 / 币种 / 结算金额 / 平台收入 / 出库成本 / 毛利 / 毛利率 / 税费 / 平台支出 / 净利润 / 净利率。
- 带**升/降序排序**：销量 / 退货量 / 结算金额 / 平台收入 / 出库成本 / 毛利 / 毛利率 / 税费 / 平台支出 / 净利润 / 净利率。
- 无排序：订单号（固定列）、店铺、平台、状态、订单类型、是否拆合单、创建日期、发货日期、结算日期、报告期间、币种、线下费用、备注。
- 结算日期单元格带 `down` 展开（如 `2026-11-29 down`，对应 `statementTimes` 多批次）。
- **「所有页总计」行** + 分页（`共 6 条`、`20 条/页`）。

**按钮与辅助控件**：导入账单无（本 tab 无）；`保存视图`（`pageKey:"settlement_order_summary_view"`，`get-view-plan-list` 读取）、`搜索`、`重置`、刷新 / 列设置 / 下载图标、`☑ 勾选后，订单明细中金额为 0 的费项将隐藏`。
- 隐藏零值：读取 `POST /hub/api/page-columns/getHideZeroConfig` body `{"pageKey":"settlement_order_summary_hide_zero"}`（实测返回 `false`）；保存走 **`POST mfc.eccang.com/mfc/api/page-columns/saveOrUpdateHideZeroConfig`**（源码 `Z_e`，**本批未真实提交**）。
- 数据更新时间：`POST /hub/api/data-task/get-task-max-update-time` body `{"taskCode":""}` → 返回时间戳字符串（实测 `2026-12-09 09:35:11`），用于「最后更新」提示（源码 `CTe`）。
- `POST /mpf/api/fee-item/init-fee-item` body `{}` → 「初始化任务除线下费用外改为定时任务执行，无需进入页面手动调用」。

---

## 7. 常量与值域字典（源码 + 抓包互证）

| 常量 | 值 |
|---|---|
| pageType | `settlementOrderSummary` |
| 列配置 / 视图 / 隐藏零值 pageKey | `settlement_order_summary_columns` / `settlement_order_summary_view` / `settlement_order_summary_hide_zero` |
| 导出类型常量 | `ORDER_SUMMARY` / `ORDER_SUMMARY_DETAIL` |
| 默认筛选器 | 原币种 + 结算日期 + 按月 + 上一个月 + `orderIdType:"orderId"` + `skuType:"productSku"` |
| 日期类型 | `settlementTime` / `createTime` / `shippingTime` / `settlementRange` |
| 订单号类型 | 仅 `orderId`（label「订单号」） |
| SKU 类型 | `productSku`(SellerSKU) / `warehouseSku`(仓库SKU) / `productTitle`(产品名称) |
| 结算状态 | `1 已发货已结算` / `2 已发货未结算` / `3 已结算未发货` |
| 币种 | 原币种 / RMB / USD / EUR / GBP / JPY / AUD（来自 `select/list` 的 `optionType=4`） |
| 值域映射 `s1e` | `1:platform, 4:currency, 5:operationManager, 7:categoryLevel1, 8:categoryLevel3, 12:orderType, 16:isMerge, multiChannelDelivery:multiChannelDelivery` |

---

## 8. 源码反查端点总表（本 tab 全部，均 `baseURL=MPF` 除非标注）

| 函数 | 端点 | 域 | 用途 |
|---|---|---|---|
| `wSe` | `POST /api/order-summary/page` | MPF | 主查询 |
| `SSe` | `POST /api/order-summary/queryTotal` | MPF | 所有页总计 |
| `TSe` | `POST /api/order-summary/queryDetail` | MPF | 详情-结算明细 |
| `CSe` | `POST /api/order-summary/queryOrderSellerSku` | MPF | 详情-商品明细 |
| `xSe` | `POST /api/order-summary/queryOrderWarehouseSku` | MPF | 详情-出库明细 |
| `OSe` | `POST /api/order-summary/queryOrderDetail` | MPF | 详情-结算批次 |
| `ASe` | `POST /api/user-account/queryCompanyFee` | MPF | 费项字典（77 项） |
| `P_e` | `POST /api/common/select/list` | **HUB** | 全量下拉值域（含币种 optionType=4） |
| `I_e` | `POST /api/common/userAccount/list` | **HUB** | 店铺值域（按平台） |
| `Z3` | `GET /api/common/platform/list` | **HUB** | 平台列表+图标 |
| `Ao` | `GET /api/common/settlement/status/list` | MPF | 结算状态 3 项 |
| `$a` | `POST /api/fee-item/init-fee-item` | MPF | 初始化提示 |
| `J_e` | `POST /api/page-columns/getHideZeroConfig` | **HUB** | 读隐藏零值 |
| `Z_e` | `POST /api/page-columns/saveOrUpdateHideZeroConfig` | **MFC** | 写隐藏零值（未提交） |

---

## 9. 待确认 / 挂起（如实记录，不替用户拍板）

1. **币种各 `optionValue` 编码**：`select/list` 响应约 253 KB，抓包工具未保留完整 body；页面内只读重放因缺业务 token 返回 `code=9999`。UI 显示文本与用户给定 7 项一致，但 `optionValue` 是否即显示文本（如「原币种」/「USD」）未实证。
2. **平台/店铺下拉各选项的 `optionValue`**：平台接口返回 `{platform,platformIconUrl}`（无 optionLabel/optionValue），店铺接口返回 `{optionLabel,optionValue}`；浮层 option 的选中编码未在 DOM 属性上暴露（Vue 内部 state）。
3. **日期类型 4 项来自源码 options，未逐个点击实测「选中→搜索→读 timeType」**（上一批同口径：源码证据优先，避免反复点开浮层导致页面 settle 卡顿）。
4. **`queryCompanyFee` 的 `feeItemDescription` 全文**：响应 33 KB 已分段读全，但档案只收录编码/名称/类型/来源，描述文本（含多行说明）未逐条展开。
5. **`fx*` 动态列数量 75 vs 费项字典 77**：`queryDetail` 实际返回 75 个 `fx*` 字段，字典 77 项（差 2 项疑为 `FX060/FX061` 映射到 `saleQuantity/returnQuantity` 而非 `fx*`）。差异原因未确认。
6. **导出端点**：源码出现 `/api/export/exp...`（`q3`）与 `ORDER_SUMMARY`/`ORDER_SUMMARY_DETAIL` 常量，但本批**未点导出按钮**，导出请求体/枚举/下载中心链路未实测。
7. **隐藏零值写入**：`saveOrUpdateHideZeroConfig` 提交体未实测（按安全规则未真实提交）。
8. **`settlementStatus`/`orderType`/`isMerge` 三个 `selectType` 的 UI 落点**：主查询体含这 3 项，但查询区可见控件只有平台/店铺/币种/日期/订单号；推测在「列设置/更多筛选」浮层或由表格列头筛选提供，本批未定位到具体控件。
9. **`skuSearch` 控件默认隐藏**（源码 `show:!1`），何时显示（可能按平台/视图切换）未实测。

---

## 10. 与相邻 tab 边界 + 证据清单

- **与第 6 tab「结算报告」**：结算报告 = 平台账单**原始流水 + 对账动作**（`report/page` + `task/*` 写操作，含导入账单）；本 tab = **按订单聚合的结算利润结果 + 订单详情下钻**（`order-summary/*`，**无任何写操作**，详情只读）。用户问「执行对账/反对账/导入账单」→ 第 6 tab；问「某订单毛利怎么构成/费项明细/结算批次」→ 本 tab。
- **与第 8 tab「费用项目映射」**：映射 tab 管费项字典的配对/归类；本 tab 的 `queryCompanyFee` 只是**消费**该字典渲染详情列。
- **与 C 域「多平台利润-线下费用」**：本 tab 线下费用 9 项来自 C 域导入数据，但归属 `/mpf/api/**`，业务零交叉红线不变。

**证据文件**（工作区 `（原 WorkBuddy 历史证据目录，仅用于来源追溯）/2026-12-04-11-29-22/`）：
| 文件 | 内容 |
|---|---|
| `settle-order-summary-capture.json` | 完整抓包 157 请求 / 1.63 MB |
| `sr3-index2.js` | 前端 bundle 1.35 MB（源码反查底稿） |
| `sr3-vom-01.txt` / `sr3-vom-order.txt` | 初始化 / 订单汇总 tab VOM |
| `sr3-vom-detail2.txt` | 订单详情（结算明细 tab）VOM 801 行 |
| `sr3-vom-goods.txt` / `sr3-vom-shipping.txt` / `sr3-vom-batch.txt` | 详情另 3 个 tab VOM |
| `sr3-detail-full.json` / `sr3-fee-p*.json` | queryDetail（14.9 KB）/ queryCompanyFee（33 KB）完整响应 |
| `sr3-resp-n147/n149/n151.json` | 商品/出库/批次三接口完整响应 |
| `sr3-page-resp.json` | order-summary/page 完整列表响应 |
| `sr3-shot-cond.png` | 查询区截图实锤 |
| `sr3-req-760.json` / `sr3-req-init.json` | 请求清单底稿 |

> **集成状态**：已纳入 `settle-compass` 运行时契约（v1.3.0）。归属键、意图识别卡与路由判定见 `skills/yecai-routing/references/capability-map.md`；导出枚举与下载链路见 `export-contract.md`。文中挂起项保持原状，不作运行时结论。
