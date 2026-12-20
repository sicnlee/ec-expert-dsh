# D 结算利润 · 仓库SKU（第 3 个 tab） 运行时契约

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
| 所属 tab | **仓库SKU（第 3 个 tab）** |
| **归属键** | `/mpf/api/warehouse-sku/**` 系列 |
| 典型问法 / 关键词 | 按仓库SKU / 产品名称搜索；用运营一级品类 / 末级品类筛选；点某个产品进详情；下载费用汇总 / 费用明细 / 日期明细 / 仓库SKU明细；汇总与明细分别查 |
| 易混淆点 | ★ 本 tab 有 **4 个下载**（含「费用汇总」「费用明细」，其余 tab 多为 2~3 个）；一级 / 末级品类是**两个独立接口**，不要合并；「状态」UI 未渲染但请求体仍在（挂起差异）；`optionType` 编号是接口局部的 |
| 与相邻 tab 边界 | vs 第 2 tab SellerSKU（无品类、3 项搜索、`seller-sku-group`）；vs **C 域仓库SKU**（`/mpp/api` 预估毛利，普通品 / 非普通品视图开关） |

**承载代表**：`yecai-settle-representative`（陆清源）—— `settle` / `both_settle` 只派他，**不得派盈致明**。

**挂起项**：文中标注「待确认 / 挂起 / 未实测 / 未真实提交」的条目**不作运行时结论**，遇到时如实说明未验证，不替用户拍板、不改路由脚本。


## 1. 功能定位与归属键（意图识别卡）

| 项 | 值 |
|---|---|
| 所属业务域 | **D / 结算利润 settle（`settle-compass`）**，归属键 `/mpf/api/**` |
| 菜单 tab | 「仓库SKU」，结算利润七页签里的**第 3 个 tab**：店铺 / SellerSKU / **仓库SKU** / 负责人 / 订单汇总 / 结算报告 / 费用项目映射 |
| **归属接口前缀（硬键）** | **`/mpf/api/warehouse-sku/**`**，仅 3 端点：`queryPage` / `queryTotal` / `queryDetail`；公共值域走 `/hub/api/**`，隐藏零值写入走 `/mfc/api/**` |
| 页面前端 | `settlement-profit.eccang.com`（Vite 独立前端，bundle `index2.js`）；入口免登链接 `home.eccang.com/entry/<code>/ERP/settlement_profit#/settlement-profit/index` |
| 数据域名 | `datacenter.eccang.com/mpf/api/**`（主）+ `datacenter.eccang.com/hub/api/**`（值域/列配置/导出）+ `mfc.eccang.com/mfc/api/**`（隐藏零值写入）；三域并存 |
| 前端常量 | `pageType` 汇总 `settlementWarehouseSkuGroup`(`vv`) / 明细 `settlementWarehouseSkuDetail`(`hv`)；列 `settlement_warehouse_sku_summary_columns`(`Kbe`)；视图 `settlement_warehouse_sku_summary_view`(`Xbe`) / `settlement_warehouse_sku_detail_view`(`Zbe`)；隐藏零值 `settlement_warehouse_sku_detail_hide_zero`(`wE`)；导出 `WAREHOUSE_SKU_GROUP`(`Jbe`) / `WAREHOUSE_SKU_EC_FEE_ITEM_DETAIL`(`Qbe`) / `WAREHOUSE_SKU_DETAIL`(`ewe`) |
| **典型问法/关键词** | 仓库SKU 维度的结算利润、某仓库SKU 赚了多少、按产品/仓库SKU 查费项构成、一级品类/末级品类的结算利润、某 SKU 的平台收入/出库成本/毛利/净利、ECsku_2 的利润、仓库SKU 汇总/明细、产品名称搜索、SKU 级结算利润报表 |
| **易混淆点（★ 高优先）** | ① **≠ C「多平台利润」的仓库SKU 维度**：C 是 `/mpp/api`（预估毛利），本功能是 `/mpf/api/warehouse-sku/**`（**实际结算利润**）；同一句「仓库SKU」必须写明口径；② **≠ 第 2 tab「SellerSKU」**（`/mpf/api/seller-sku/**`，pageType `settlementSellerSkuGroup`，搜索类型 **3 项含 SellerSKU**），本 tab 搜索类型**仅 2 项**（仓库SKU/产品名称，无 SellerSKU）；③ **≠ 第 4 tab「负责人」**（`/mpf/api/manager/**`，按运营负责人分组，搜索类型无）；④ **≠ 第 5 tab「订单汇总」**（`/mpf/api/order-summary/**`，逐订单行 + 订单号详情 4 tab）；⑤ **≠ 第 6 tab「结算报告」**（`/mpf/api/report/**` + `task/*`，账单流水 + 对账状态机 0~5）；⑥ **≠ 第 8 tab「费用项目映射」**（`/mpf/api/fee-item/**`）；⑦ ★ 本 tab 的「状态」值域是 **3 项（1/2/3）** 且 **UI 未渲染该下拉**（但接口/请求体仍在，见 §6.7），与第 6 tab 对账状态 0~5 **完全不同**；⑧ ★ 净利字段名 **`profit` / `profitRatio`**（≠ 订单汇总的 `netProfit`）；⑨ ★ 「产品」列里的**产品名 `EC产品_1` 是图片 hover 浮层，不是下钻入口**；**真正下钻入口是 `ECsku_2`（仓库SKU 按钮）**（见 §7.1） |
| **与相邻 tab 边界** | 店铺/SellerSKU/仓库SKU/负责人 = 按维度**分组汇总**（本 tab 按仓库SKU + 品类 + 店铺 + 站点）；订单汇总 = 逐订单行；结算报告 = 账单原始流水 + 对账动作；费用项目映射 = 费项字典配对。用户问「某仓库SKU/某品类利润多少、费项构成」→ 本 tab；问「某订单号」→ 第 5 tab；问「执行对账/导入账单」→ 第 6 tab；问「某运营负责人」→ 第 4 tab |

---

## 2. 页面结构与初始化请求

- 顶部业务菜单：利润报表 / 市场归属设置 / 品类分析 / 线下费用导入 / **结算利润**；功能 tab 栏七个（见 §1）。
- **★ 本 tab 独有的双子视图 radio（用户要求分开归纳）**：`汇总`（value=`0`，默认 checked）/ `明细`（value=`1`）。二者**端点、pageType、pageKey、默认币种、请求体、表格形态、导出枚举、参数组装函数全部不同**，详见 §3 / §4 / §5，严禁互相套用。
- **查询区（`form` 实测 9 个子块，汇总与明细结构相同、仅值域 pageType 与默认币种不同）**：
  | 顺序 | 块 class | 控件 | 默认(汇总) | 值域来源 |
  |---|---|---|---|---|
  | 0 | `ant-radio-group` | 汇总/明细 双子视图 | 汇总(0) | — |
  | 1 | `div.platform` | 自定义 `div.selectBox` 多选 popover | `aliexpress` | `GET /hub/api/common/platform/list` + `select/list` optionType=1 |
  | 2 | `div.userAccount` | 自定义 `div.selectBox` 多选 popover | 空（placeholder「店铺」） | `POST /hub/api/common/userAccount/list` 按平台过滤 |
  | 3 | `div.currencyCode` | antd Select **单选**（input `form_item_currencyCode`） | **原币种** | `select/list` optionType=4，7 项 |
  | 4 | `div.warehousePcName1` | 自定义 `div.selectBox` 多选 popover | 空（placeholder「一级品类」） | `select/list` optionType=7 → `K3(pageType)` |
  | 5 | `div.warehousePcName3` | 自定义 `div.selectBox` 多选 popover | 空（placeholder「末级品类」） | `select/list` optionType=8 → `X3(pageType)` |
  | 6 | `div.dateType` | `scm_new_CompactSelect`：左 antd Select（日期类型 `rc_select_6`）+ 右 `scm-range-picker` 月区间 | **结算日期 + 按月 + 上一个月**（`2026-11 → 2026-11`） | 前端常量 4 项 |
  | 7 | `div.searchValue` | `scm_new_CompactSelect`：左 antd Select（搜索类型 `form_item_searchValue`）+ 右输入框 + 隐藏 textarea | **仓库SKU**（`warehouseSku`） | 前端常量 2 项 `rwe`/`vwe` |
  | 8 | 按钮块 | 保存视图 / **搜索** / **重置** | — | — |
  - **★ UI 未渲染「状态」下拉**（`form.querySelectorAll("div.status").length === 0`），但 bundle 定义了 status 控件、`status/list` 接口仍调、请求体仍带 `settlementStatus`（见 §6.7 / §10 挂起）。
- 表格上方操作条（`trailingActions`）：最后更新提示（问号说明，正文见 §3.5 使用场景）/ **导出**（下拉：下载【费用汇总】`WAREHOUSE_SKU_GROUP`、下载【费用明细】`WAREHOUSE_SKU_EC_FEE_ITEM_DETAIL`）/ **自定义列**；明细视图另有 **☑ 勾选后，隐藏数额为 0 的行**。
- **切到本 tab 触发的初始化/联动接口（实测 16 个业务请求）**：
  `POST /hub/api/page-columns/getConfig`（`{"pageKey":"settlement_warehouse_sku_summary_columns"}`）、`POST /hub/api/common/select/list`（**×4**，均 `{"pageType":"settlementWarehouseSkuGroup"}`）、`POST /hub/api/search-condition/get-view-plan-list`（`{"pageKey":"settlement_warehouse_sku_summary_view"}`）、`POST /hub/api/data-task/get-task-max-update-time`（`{"taskCode":""}`）、`POST /mpf/api/fee-item/init-fee-item`（×2，body `{}`）、`POST /hub/api/common/userAccount/list`、`GET /mpf/api/common/settlement/status/list`、`POST /mpf/api/warehouse-sku/queryPage`、`POST /mpf/api/warehouse-sku/queryTotal` + 对应 OPTIONS 预检。
  - 注：`queryPage`/`queryTotal` 各触发 2 组（n19/n20 + n21/n22），**请求体完全相同**（初始化重复调用，非两种视图）；完整抓包共 **3 组 queryPage + 3 组 queryTotal + 4 组 queryDetail**。
- **★ 切「明细」或「点击产品下钻」时新增（两视图独立初始化，互不复用）**：
  `POST /hub/api/common/select/list` **`{"pageType":"settlementWarehouseSkuDetail"}`**（×4，与汇总的 `settlementWarehouseSkuGroup` 分开）、`POST /hub/api/search-condition/get-view-plan-list` `{"pageKey":"settlement_warehouse_sku_detail_view"}`、`POST /hub/api/page-columns/getHideZeroConfig` `{"pageKey":"settlement_warehouse_sku_detail_hide_zero"}`、`POST /mpf/api/warehouse-sku/queryDetail`（×2，其中 1 个 `ERR_ABORTED`）、神策埋点 `POST prod-sensor.ecgtool.com/`（`$WebClick`）、`POST /mpf/api/fee-item/init-fee-item`。
- 页面整体初始化（未切 tab 时默认停在结算报告 tab）的 `platform/list` / `report/page` 等**不属于本 tab 契约**，不要混入。

---

## 3. 【汇总视图】独立归纳（radio=0）

### 3.1 端点与主查询契约（实测请求体全文）
`POST datacenter.eccang.com/mpf/api/warehouse-sku/queryPage`（`queryTotal` 同体，仅换端点）

```json
{
  "pageNo": 1, "pageSize": 20,
  "selectOptionsConditionList": [
    {"selectType": "platform",          "selectValue": ["aliexpress"]},
    {"selectType": "userAccount",       "selectValue": []},
    {"selectType": "settlementStatus",  "selectValue": []},
    {"selectType": "warehousePcName1",  "selectValue": []},
    {"selectType": "warehousePcName3",  "selectValue": []}
  ],
  "inputOptionsConditionList": [
    {"inputType": "warehouseSku", "inputValue": []}
  ],
  "timeCondition": {
    "timeType": "settlementTime",
    "startTime": "2026-11-01 00:00:00",
    "endTime":   "2026-11-30 23:59:59"
  },
  "currencyCode": "原币种",
  "sortField": "", "sortOrder": "desc", "pageTotalType": 1
}
```

★ 本 tab 特征：`selectType` **5 项**（比负责人/订单汇总多 `warehousePcName1` 一级品类 + `warehousePcName3` 末级品类）；`inputType:"warehouseSku"`（默认，可切 `productTitle`）；`timeCondition.timeType`（**注意不是 `dateType`**，明细才多一个 `dateType`）；`currencyCode` 用**中文值**「原币种」；`pageTotalType:1`。
参数组装源码 `iwe`（见 §6.9）：`inputType: e.selectType||"warehouseSku"`、`inputValue: ca(e.searchValueArr, e.searchValue)`、`timeType: e.dateType||"settlementTime"`。

### 3.2 响应字段
- `queryPage` → `data.records[]`（实测 6 行，`total:6`，`pageNo:1`，`pageSize:20`），**单行 26 字段**：
  `orderCurrency` / `orderCurrencySymbol`（USD / ＄）/ `warehouseSku`（ECsku_2）/ `productTitle`（EC产品_1）/ `productTitleUrl` / `warehousePcName1`（EC品类1）/ `warehousePcName3`（EC品类3）/ `platformUserName`（店铺别名 ALIAS_xxx）/ `userAccount`（店铺英文名 STORE_xxx）/ `platform`（aliexpress）/ `site`（IL/AU/JO/BD/KR）/ `saleQuantity` / `returnQuantity` / `settlementAmount` / `platformIncome` / `outboundCost` / `offlineCost` / `grossProfit` / `grossProfitRate` / `tax` / `platformOut` / `profit` / `profitRatio` 等。
  ★ **分组粒度**：按「仓库SKU + 一级/末级品类 + 店铺 + 站点」分组，同一个 `ECsku_2` 会因店铺/站点不同拆成多行（实测 6 行全是 ECsku_2）。
- `queryTotal` → **13 合计字段**：`orderCurrency`(USD) / `orderCurrencySymbol`(＄) / `saleQuantityTotal`(7) / `returnQuantityTotal`(0) / `settlementAmountTotal`(-15.88) / `platformIncomeTotal`(-24.89) / `outboundCostTotal`(-21.113) / `grossProfitTotal`(-46.003) / `grossProfitRateTotal`("184.83%") / `taxTotal`(0.00) / `platformOutTotal`(9.01) / `offlineCostTotal`(0.000) / `profitTotal`(-36.993) / `profitRatioTotal`("148.63%")。

### 3.3 列定义 `T_`（bundle 全文，20 列 / UI 显示 19 列）
| # | 标题 | field | 备注 |
|---|---|---|---|
| 1 | 产品 | `productTitle` | `fixed:"left"`, minWidth 220, slots `productTitle`/`footerTotal`（单元格含缩略图 + 产品名 + **可点击的仓库SKU 按钮**） |
| 2 | 一级品类 | `warehousePcName1` | |
| 3 | 末级品类 | `warehousePcName3` | |
| 4 | 店铺 | `platformUserName` | |
| 5 | 店铺英文名 | `userAccount` | |
| 6 | 平台 | `platform` | |
| 7 | 站点 | `site` | |
| 8 | 销量 | `saleQuantity` | sortable，tips「销量：统计所选日期内的仓库SKU销量」 |
| 9 | 退货量 | `returnQuantity` | sortable，tips「退货量：统计所选日期内RMA退回的仓库SKU」 |
| 10 | 币种 | `orderCurrency` | |
| 11 | 结算金额 | `settlementAmount` | sortable，tips「**结算金额=平台收入+税费+平台支出**」 |
| 12 | 平台收入 | `platformIncome` | tips「合计所有平台收入费用金额」 |
| 13 | 出库成本 | `outboundCost` | tips「合计所有出库费用成本」 |
| 14 | **线下费用** | `offlineCost` | **`visible:!1` 隐藏列**（合计公式里仍参与） |
| 15 | 毛利 | `grossProfit` | tips「**毛利=平台收入+出库成本+线下费用**」 |
| 16 | 毛利率 | `grossProfitRate` | tips「毛利率=毛利/平台收入*100%」 |
| 17 | 税费 | `tax` | tips「合计所有税费项目金额」 |
| 18 | 平台支出 | `platformOut` | tips「合计所有平台支出费用金额」 |
| 19 | 净利润 | `profit` | tips「**净利润=毛利+税费+平台支出**」 |
| 20 | 净利率 | `profitRatio` | tips「净利率=净利润/平台收入*100%」 |

- 常量：`qbe=["saleQuantity","returnQuantity","grossProfitRate","profitRatio"]`、`Ybe=["saleQuantity","returnQuantity"]`（合计/千分位特殊列）。
- 表格实测含 **合计行**（T2：销量 7 / 退货 0）与 **「所有页总计」**（T5，`footerTotal` slot）。

### 3.4 默认筛选器 `twe()`（bundle）
```js
twe=()=>{const e=Ye().subtract(1,"month").format("YYYY-MM");
  return{platform:[],userAccount:[],currencyCode:"原币种",status:[],
    dateType:"settlementTime",pickerType:"month",startDate:e,endDate:e,
    warehousePcName1:[],warehousePcName3:[],selectType:"warehouseSku",
    searchValue:"",searchValueArr:[]}}
```
（实测初始请求 `platform:["aliexpress"]`，由平台默认值逻辑 `Va`/`Oo` 补入，与前几批 tab 一致。）

### 3.5 使用场景 `n4`（页面问号说明全文，源码级）
> **使用场景**：统计每个仓库的SKU收入、成本、费用，算出SKU级结算利润。
> **数据来源**：包括 3 类数据源。①平台账单：通过匹配平台费项，将其归集至对应易仓费项，并汇总至【订单汇总】和【店铺】模块。②多平台利润：通过匹配订单，获取对应的出库成本及退货入库成本。③线下费用导入：通过费用维度，将自定义费用项分摊到对应的SKU。
> **数据权限**：限制用户可访问的店铺数据。**更新频率**：数据源更新后，同步刷新。
> **币种转换**：取【汇率管理】的汇兑关系，按付款当天的汇率换算。
> **产品成本**：按先进先出算，订单出库两天后结转成本。
> **数据范围**：最早可查 2025年5月1日 创建的订单；手工创建此前账单，仅汇总账单金额至【订单汇总】和【店铺】模块，但不含出库及退货入库成本。

---

## 4. 【明细视图】独立归纳（radio=1）

### 4.1 端点与请求体（与汇总 5 处硬差异）
`POST datacenter.eccang.com/mpf/api/warehouse-sku/queryDetail`（**注意：不是 queryPage**）

```json
{
  "selectOptionsConditionList": [
    {"selectType": "platform",          "selectValue": ["aliexpress"]},
    {"selectType": "userAccount",       "selectValue": []},
    {"selectType": "settlementStatus",  "selectValue": []},
    {"selectType": "warehousePcName1",  "selectValue": []},
    {"selectType": "warehousePcName3",  "selectValue": []}
  ],
  "inputOptionsConditionList": [{"inputType": "warehouseSku", "inputValue": []}],
  "timeCondition": {
    "timeType": "settlementTime",
    "startTime": "2026-11-01 00:00:00",
    "endTime":   "2026-11-30 23:59:59",
    "dateType":  "month"
  },
  "currencyCode": "RMB",
  "pageNo": 1
}
```
差异：① 端点 `queryDetail`；② `timeCondition` **多 `dateType:"month"`**（按天为 `"day"`）；③ 默认币种 **RMB**（汇总「原币种」）；④ **无 `pageSize`/`sortField`/`sortOrder`/`pageTotalType`**，仅 `pageNo:1`；⑤ 参数组装函数 `owe`（汇总 `iwe`）。

### 4.2 响应全维度（`n40` / `n47` 实测 14864 字节）
- `data.data[]`：**2 行**，按 `groupTime` 分组 = `["总计", "2026-11"]`；**每行 93 字段**：
  - 17 个汇总字段：`currencyCode` / `grossProfit` / `grossProfitRate` / `groupTime` / `offlineCost` / `orderCurrency` / `orderCurrencySymbol` / `ordercurrency`（小写，冗余）/ `otherUnKnownType` / `outboundCost` / `platformIncome` / `platformOut` / `profit` / `profitRatio` / `returnQuantity` / `saleQuantity` / `tax` / `totalSaleQuantity`
  - **75 个动态费项列**：`fx001`~`fx070`（缺 fx025/026/060/061，由 `companyFees` 的 `propertyName` 决定）+ `fxm001`~`fxm009`（线下费用）
  - 实测行样本（`总计`）：`platformIncome:-156.75` / `grossProfit:-289.761` / `profit:-232.971` / `fx001:0.00` / `fx013:-53.211` / `orderCurrency:RMB` / `otherUnKnownType:0.00`
- `data.companyFees[]`：**77 项费项字典**（全量见 §9），含 `ecFeeItemCode` / `ecFeeItemName` / `feeType` / `propertyName` / **`feeItemDescription` 全文**（本批额外拿全）。

### 4.3 表格形态
**纵向透视**：列为「费项 | 总计 | 2026-11」，行按 6 大费项分组逐项列金额，带 **¥ 符号**（RMB 口径）。实测首屏：销量 7 / 退货量 0 / 平台收入 ¥-156.75 → 商品销售额 ¥0.00、商品退款 ¥-156.75… / 出库成本 ¥-133.011 → 采购成本 ¥-53.211… 。与汇总的横向 20 列行列表**完全不同的形态**。

### 4.4 默认筛选器 `pwe()`（bundle）
```js
pwe=()=>{const e=Ye().subtract(1,"month").format("YYYY-MM");
  return{platform:[],userAccount:[],currencyCode:"RMB",status:[],
    dateType:"settlementTime",pickerType:"month",startDate:e,endDate:e/*...*/}}
```
★ 币种 **RMB**（`currencyCode:e.currencyCode||"RMB"` in `owe`）。明细控件另有**店铺单选联动币种**逻辑 `mwe()`：`a.dependency=["userAccount"]`、`clearOnDependencyChange=!1`，单选店铺时币种选项会按该店铺过滤。

### 4.5 隐藏零值契约（bundle 拿到提交体，未实点）
- 读：`POST /hub/api/page-columns/getHideZeroConfig` body `{"pageKey":"settlement_warehouse_sku_detail_hide_zero"}`，实测响应 `data:false`（默认不隐藏）。源码 `jbe`（HUB）/ `J_e`（HUB，同端点别名）。
- 写：`POST /mfc/api/page-columns/saveOrUpdateHideZeroConfig`（`Gbe`，**MFC 域**），源码提交体 **`{hideZero:u.value, pageKey:wE}`**（`wE="settlement_warehouse_sku_detail_hide_zero"`），保存成功后 `triggerSearch()` 重查。★ 第43/44批此项挂起「提交体未实点」，本批由 bundle 明确拿到，**仍未真实提交**。
- 明细操作条文案：**「勾选后，隐藏数额为0的行」**。

### 4.6 明细导出（bundle，未实点）
`POST {HUB}/export/export/executeExport`（`Qi`），body `{"exportCondition":{...d.value, dimension: x==="2" ? "settlementExportMoreDetail" : null}, "exportType": ewe}`，`ewe="WAREHOUSE_SKU_DETAIL"`；成功后 `window.postMessage({id:"downloadCenterHelper",data:D.data},"*")` 走**下载中心**（与前几批一致，签名有时效）。

---

## 5. ★ 汇总 / 明细硬差异对照表（用户要求「分开归纳、不要相互影响」）

| 维度 | 汇总 (radio=0) | 明细 (radio=1) |
|---|---|---|
| 主端点 | `/mpf/api/warehouse-sku/queryPage` + `queryTotal` | `/mpf/api/warehouse-sku/queryDetail` |
| `select/list` pageType | `settlementWarehouseSkuGroup`(`vv`) ×4 | `settlementWarehouseSkuDetail`(`hv`) ×4 |
| 一级/末级品类值域 | `K3(vv)` / `X3(vv)` | `K3(hv)` / `X3(hv)` |
| 搜索类型常量 | `rwe`（2 项） | `vwe`（2 项，内容同 `rwe`） |
| 参数组装函数 | `iwe(e,t)` | `owe(e)` |
| 列/视图 pageKey | `_summary_columns`(`Kbe`) / `_summary_view`(`Xbe`) | `_detail_view`(`Zbe`) / `_detail_hide_zero`(`wE`) |
| 默认筛选器 | `twe()`：**原币种** + 上月 + 结算日期 + 按月 + `selectType:warehouseSku` | `pwe()`：**RMB** + 上月 + 结算日期 + 按月 |
| 默认币种 / 符号 | 原币种 / ＄（USD） | **RMB / ¥** |
| 请求体 | 有 `pageSize:20` / `sortField` / `sortOrder:"desc"` / `pageTotalType:1`；`timeCondition` **无 `dateType`** | 仅 `pageNo:1`；`timeCondition` **有 `dateType:"month"`** |
| 结果形态 | 横向 **20 列定义**（UI 19 列 + 隐藏 `offlineCost`）行列表，26 字段/行 + 13 合计字段 | 纵向「**费项 \| 总计 \| 期间**」透视，**2 行 × 93 字段** + 77 项 `companyFees` |
| 导出枚举 | `WAREHOUSE_SKU_GROUP`（费用汇总）/ `WAREHOUSE_SKU_EC_FEE_ITEM_DETAIL`（费用明细），下拉两项 | `WAREHOUSE_SKU_DETAIL`（明细页导出，`dimension` 可选 `settlementExportMoreDetail`） |
| 独有控件 | 自定义列、产品下钻（点击 SKU 按钮） | **☑ 隐藏数额为0的行**（读 HUB / 写 MFC） |
| 组件名 | `WarehouseSkuSummary` | `WarehouseSkuDetails`（`Ewe`，props `jumpParams`） |

> 落手册时**必须各写一张意图识别卡**：用户说「仓库SKU 汇总」→ 汇总卡；说「费项明细/看每项费用多少/隐藏0」→ 明细卡；说「点某产品看详情」→ §7 下钻卡（自动切明细但参数继承规则特殊）。

---

## 6. 查询条件逐项契约（用户点名 8 类全覆盖）

### 6.1 ① 仓库SKU 真实接口 / ⑤ 平台 / ⑥ 店铺
- **平台**：`GET /hub/api/common/platform/list`（切 tab 时初始化）。UI 多选 popover，实测值域 `全选 / aliexpress / aliexpresscn / amazon / amazonvc / ascp / b2c / coupang / …`，默认 `aliexpress`，支持「按住 shift 快速多选」。bundle `options:()=>Ha(pageType)`，`Ha(e)=(await Il(e)).platform`（optionType=1）。
- **店铺**：`POST /hub/api/common/userAccount/list` body `{"selectOptionsConditionList":[{"selectType":"platform","selectValue":["aliexpress"]}]}`，**按平台过滤、切平台才重取**。实测响应 9 项：`HT-01/HATITUO01`、`aliexpress_test_01`(×2)、`aliexpress_test_02`(×2)、`eccang_01`(×2)、`xxxx_he`(×2)（optionLabel/optionValue）。UI 多选 popover「全选 + 按住shift快速多选」。
- **仓库SKU 本身不是值域下拉**，而是**搜索输入**（`inputType:"warehouseSku"`，见 §6.6）；结果行才是「仓库SKU 维度」的分组数据（§3.2）。

### 6.2 ② 币种是接口（7 项）
- `POST /hub/api/common/select/list` body `{"pageType":"settlementWarehouseSkuGroup"}`（汇总）/ `{"pageType":"settlementWarehouseSkuDetail"}`（明细），`optionType=4→currency`（`eo(e)=(await Il(e)).currency`）。
- **UI 实测 7 项**：`原币种 / RMB / USD / EUR / GBP / JPY / AUD`，antd Select 单选，默认「原币种」；**点开下拉不触发新接口**（值域一次拉全）。
- 明细默认币种 `RMB`，且 `mwe()` 里币种控件 `dependency:["userAccount"]`（单选店铺时联动过滤）。

### 6.3 ④ 运营一级品类 / 末级品类是接口
- 同源 `select/list`，**`optionType=7→categoryLevel1`（一级品类）/ `optionType=8→categoryLevel3`（末级品类）**；bundle `K3(e)=(await Il(e)).categoryLevel1`、`X3(e)=(await Il(e)).categoryLevel3`。
- **一级品类 UI 实测**：`全选 / 未分类 / 大灯 / 家居家具 / 工具及LED类 / 汽车配件 / 电脑 …`（多选 popover）。
- **末级品类 UI 实测**：`全选 / 未分类 / 1 / 1231 / 1344565 / 3D打印机 / LED灯类 / UV紫光手电筒 / WIFI球灯泡 / 万用表 / 万用表测试线 / 中冷器 / 中网格栅 / 主板 / 乘用车轮胎 / 书柜 / 书桌 …`（明显更长）。
- 请求体字段：`{"selectType":"warehousePcName1","selectValue":[...]}` / `{"selectType":"warehousePcName3","selectValue":[...]}`（注意 **selectType 是 `warehousePcName1/3`，不是 `categoryLevel1/3`**）。
- ★ 一级/末级品类是**本 tab（及 SellerSKU tab）独有**，负责人/订单汇总/结算报告 tab 无此条件。

### 6.4 ③ 多种日期查询条件（4 项 + 按天/按月）
bundle `leftOptions.options` 全文（汇总 `iwe` 区 / 明细 `owe` 区一致）：
```js
[
 {label:"结算日期", value:"settlementTime",   rangeFields:["startDate","endDate"]},
 {label:"创建日期", value:"createTime",       rangeFields:["startDate","endDate"]},
 {label:"发货日期", value:"shippingTime",     rangeFields:["startDate","endDate"]},
 {label:"报告期间", value:"settlementRange",  rangeFields:["startDate","endDate"]}
]
```
- 右侧 `pickerOptions`：`按天 value:"date"` / `按月 value:"month"`，`pickerProp:"pickerType"`，默认 `picker:"month"`；`a4=e=>e==="date"?"day":"month"` 转成请求体 `timeCondition.dateType`（仅明细带）。
- 请求体：`timeCondition.timeType`（`iwe` 用 `e.dateType||"settlementTime"`）+ `startTime`/`endTime`（`cr()` 格式化，按月补 `01 00:00:00`~月末 `23:59:59`）+ 明细额外 `dateType`。
- ★ 与第 6 tab 结算报告（3 项：结算/更新/报告期间）**不同**；与第 5 tab 订单汇总、第 4 tab 负责人（4 项）**相同**。walmart/ozon 单选强制「报告期间」的联动在前批记录，本批未单独复验（挂起）。

### 6.6 ⑧ 仓库SKU / 产品名称搜索（2 类型 + 批量 500）
- bundle 常量（**汇总 `rwe` 与明细 `vwe` 内容完全相同**）：
  ```js
  rwe=[{label:"仓库SKU",value:"warehouseSku"},{label:"产品名称",value:"productTitle"}]
  vwe=[{label:"仓库SKU",value:"warehouseSku"},{label:"产品名称",value:"productTitle"}]
  ```
  **★ 本 tab 只有 2 项、没有 SellerSKU**；第 2 tab SellerSKU 的 `nbe` 才是 3 项（`productSku/warehouseSku/productTitle`），严禁套用。
- 控件 `compactSelect`：`prop:"searchValue"`、`filterName:"仓库SKU"`、`selectOptions:{prop:"selectType",options:rwe|vwe}`、`inputOptions:{prop:"searchValue",placeholder:"请输入"}`、`textareaOptions:{prop:"searchValueArr",limitCount:500}` —— **支持最多 500 个值批量粘贴**。
- 请求体：`inputOptionsConditionList:[{"inputType": e.selectType||"warehouseSku", "inputValue": ca(e.searchValueArr, e.searchValue)}]`（`ca` 合并文本框与 textarea 数组）。
- 实测下拉：`warehouseSku / productTitle / 仓库SKU / 产品名称`。

### 6.7 状态（UI 未渲染，但接口/请求体仍在 —— 挂起差异）
- `GET /mpf/api/common/settlement/status/list` 实测 3 项：`1 已发货已结算 / 2 已发货未结算 / 3 已结算未发货`。
- bundle `nwe`/`hwe` 定义了 `{type:"multipleSelect",prop:"status",placeholder:"状态",options:()=>Ao()}`、请求体 `{"selectType":"settlementStatus","selectValue":Ne(e.status||[])}`。
- **但实测 `form` 下无 `div.status`，form innerText 无「状态」二字**（`STATUS_DIV_COUNT=0`）。判定：控件被条件隐藏或未挂载，值域接口/请求体字段仍保留。**如实挂起，不替用户拍板**（见 §10）。

### 6.8 `select/list` 值域一次拉全 + optionType 映射表（bundle 源码级）
```js
s1e={1:"platform", 4:"currency", 5:"operationManager",
     7:"categoryLevel1", 8:"categoryLevel3", 12:"orderType", 16:"isMerge",
     multiChannelDelivery:"multiChannelDelivery"}
Il(pageType) → POST /hub/api/common/select/list →
  resp.data.selectVoList[].forEach(o => { const k=s1e[o.optionType];
    k && (result[k] = (o.selectVoList||[]).map(s=>({label:s.optionLabel,value:s.optionValue}))) })
```
- 值域函数：`Ha()→platform`、`eo()→currency`、`Lg()→operationManager`、`K3()→categoryLevel1`、`X3()→categoryLevel3`、`u1e()→orderType`、`c1e()→isMerge`、`f1e()→multiChannelDelivery`、`Ao()→status`（前端常量或另一接口）。
- **实测：点开 7 个下拉（平台/店铺/币种/一级品类/末级品类/日期类型/搜索类型）触发 0 个新请求**（`seq>122 count=0`），值域全部来自初始化 `select/list` 一次拉全 + 前端常量（日期/搜索类型/状态）。与前几批 tab 一致。
- 挂起：`select/list` 响应 `state=unavailable`（253 KB 大值域，同第42~44批挂起），`optionValue` 编码未逐项取全文；本批 UI 值域已逐项点开实证。

### 6.9 参数组装源码全文（汇总 `iwe` / 明细 `owe`）
```js
// 汇总
iwe=(e,t)=>{const r=a4(e.pickerType),n=e.startDate??e.date?.[0],a=e.endDate??e.date?.[1];
  return{
    selectOptionsConditionList:[
      {selectType:"platform",selectValue:Ne(e.platform||[])},
      {selectType:"userAccount",selectValue:Ne(e.userAccount||[])},
      {selectType:"settlementStatus",selectValue:Ne(e.status||[])},
      {selectType:"warehousePcName1",selectValue:Ne(e.warehousePcName1||[])},
      {selectType:"warehousePcName3",selectValue:Ne(e.warehousePcName3||[])}],
    inputOptionsConditionList:[{inputType:e.selectType||"warehouseSku",inputValue:ca(e.searchValueArr,e.searchValue)}],
    timeCondition:{timeType:e.dateType||"settlementTime",startTime:cr(n,"start",r),endTime:cr(a,"end",r)},
    currencyCode:e.currencyCode||"原币种",
    sortField:t?.sortField??e.sortField??"", sortOrder:t?.sortOrder??e.sortOrder??"desc",
    pageTotalType:t?.pageTotalType??e.pageTotalType??1, pageNo:e.pageNo||1, pageSize:e.pageSize||20}}
// 明细
owe=e=>{const t=a4(e.pickerType),r=e.startDate??e.date?.[0],n=e.endDate??e.date?.[1];
  return{ /* selectOptionsConditionList 同上 5 项 */,
    inputOptionsConditionList:[{inputType:e.selectType||"warehouseSku",inputValue:ca(e.searchValueArr,e.searchValue)}],
    timeCondition:{timeType:e.dateType||"settlementTime",startTime:cr(r,"start",t),endTime:cr(n,"end",t),dateType:t},
    currencyCode:e.currencyCode||"RMB", pageNo:1}}
```

---

## 7. ★ 点击「产品」下钻详情（用户强调「所有维度和记录都要记录在案」）

### 7.1 入口（实测）
- 结果行「产品」单元格（`div.product-cell`）含：缩略图 `<picture>` + `div.info`（产品名 `productTitle`）+ **仓库SKU 按钮**。
- VOM 实测每行两个按钮：`button "EC产品_1"`（**产品名，点击不触发任何请求**，是图片 hover 浮层 `product-dropdown` 的 trigger）/ **`button "ECsku_2"`（★ 真正的下钻入口）**。
- 点击 `ECsku_2` → radio 自动切「明细」(1:true) + 触发 `queryDetail`。

### 7.2 `switch-detail` 组装源码 `S=M=>`（bundle 全文）
```js
S=M=>{
  const {currencyCode:P, ...B}=d.value;   // 剔除汇总当前币种
  n("switch-detail",{
    ...B,
    platform:         M.platform?[M.platform]:[],
    userAccount:      M.userAccount?[M.userAccount]:[],
    warehousePcName1: M.warehousePcName1?[M.warehousePcName1]:[],
    warehousePcName3: M.warehousePcName3?[M.warehousePcName3]:[],
    selectType:"warehouseSku",
    searchValue:    M.warehouseSku||"",
    searchValueArr: M.warehouseSku?[M.warehouseSku]:[],
    ...P==="原币种"?{currencyCode:P}:{}   // 仅原币种时继承
  })
}
```
★ 与第 4 tab 负责人下钻（`operationManager:["EC_SYS"]`）同构，但**本 tab 带的是 SKU 与品类**：把该行 `platform`/`userAccount`/`warehousePcName1`/`warehousePcName3` 收窄为单值，并把该行 `warehouseSku` 填入明细视图的搜索框（`selectType:warehouseSku` + `searchValue`/`searchValueArr`）。

### 7.3 明细组件接收 `jumpParams`（bundle）
- `WarehouseSkuDetails`（`Ewe`）`props:{jumpParams:{}}`，`Ke(()=>r.jumpParams, S=>{S&&Object.keys(S).length&&Ze(()=>{T(S),m(),s.value?.triggerSearch?.()})},{immediate:!0})`；无 jumpParams 时 `onMounted` 直接 `triggerSearch()`。
- `T=S=>{i.value={...i.value,...S,platform:Ne(...),userAccount:Ne(...),warehousePcName1:Ne(...),warehousePcName3:Ne(...),currencyCode:S.currencyCode||i.value.currencyCode,pickerType:...,startDate:...,endDate:...}}`（`...S` 会保留 `searchValue`/`searchValueArr`/`selectType`）。

### 7.4 实测触发的请求（点击 `ECsku_2` 后，seq>344）
| seq | id | 端点 | 说明 |
|---|---|---|---|
| 369 | n46 | `POST /mpf/api/warehouse-sku/queryDetail` | `ERR_ABORTED`（被后续重复请求取消） |
| 370 | n45 | `POST /mpf/api/fee-item/init-fee-item` | 明细视图初始化 |
| 376 | n47 | `POST /mpf/api/warehouse-sku/queryDetail` | **成功**，14 864 字节 |

### 7.5 下钻后页面状态（实测）
- `RADIO=0:false,1:true`（自动切明细）、`CUR=RMB`、操作条出现「勾选后，隐藏数额为0的行」。
- **搜索框 UI 实测 `INPUT:value=ECsku_2|ph=请输入`** —— `switch-detail` 的 SKU 参数**确实填进了明细视图搜索框**。
- 页面**无「返回」按钮**、无面包屑标识当前 SKU（`HAS_BACK=false`）；表格为费项透视（费项 | 总计 | 2026-11，¥ 符号）。

### 7.6 详情响应全维度（同 §4.2，逐项记录在案）
- `data.data[]` 2 行（`groupTime` = `总计` / `2026-11`），每行 **93 字段**（17 汇总字段 + 75 动态 `fx*`/`fxm*` + `otherUnKnownType`）。
- `data.companyFees[]` **77 项**（含 `feeItemDescription` 全文，见 §9）。
- 实测值：`platformIncome:-156.75` / `grossProfit:-289.761` / `profit:-232.971` / `fx001:0.00` / `fx013:-53.211` / `orderCurrency:RMB` / `otherUnKnownType:0.00`。

### 7.7 ★ 挂起：前端参数应用与真实请求不一致
- bundle：`owe` 明确 `inputValue:ca(e.searchValueArr,e.searchValue)`、`T(S)` 会 `...S` 保留 `searchValue`，`Ke(jumpParams)` 会 `triggerSearch()`。
- **实测：4 个 `queryDetail` 请求体（n39/n40 手动切明细、n46/n47 点击产品下钻）全部为 `{"inputType":"warehouseSku","inputValue":[]}`，无 `ECsku_2`**，与手动切明细的响应数据完全相同；但 UI 搜索框显示 `ECsku_2`。
- 判定：**参数填进了 form 但未进入当次 `queryDetail` 请求体**（可能需用户再点「搜索」、或 `m()` 重置、或 `triggerSearch` 取了初始快照）。演示数据全为同一 SKU `ECsku_2`，无法从数据侧区分是否过滤。**如实挂起，不替用户拍板、不改脚本**（§10 第 1 条）。

---

## 8. 导出 / 写操作 / 端点全量

### 8.1 本 tab 全部端点（抓包 13 个 + bundle 补充）
| 端点 | method | 域 | 用途 |
|---|---|---|---|
| `/mpf/api/warehouse-sku/queryPage` | POST | MPF | **汇总主查询** |
| `/mpf/api/warehouse-sku/queryTotal` | POST | MPF | **汇总合计** |
| `/mpf/api/warehouse-sku/queryDetail` | POST | MPF | **明细 / 产品下钻** |
| `/hub/api/common/select/list` | POST | HUB | 值域一次拉全（汇总 4 + 明细 4） |
| `/hub/api/common/userAccount/list` | POST | HUB | 店铺（按 platform 过滤） |
| `/hub/api/common/platform/list` | GET | HUB | 平台 |
| `/mpf/api/common/settlement/status/list` | GET | MPF | 结算状态 3 项（UI 未渲染） |
| `/mpf/api/fee-item/init-fee-item` | POST | MPF | 初始化费项（响应「已改定时任务，无需手动调用」） |
| `/hub/api/page-columns/getConfig` | POST | HUB | 列配置（实测 `pageValue:null` 走默认列） |
| `/hub/api/search-condition/get-view-plan-list` | POST | HUB | 保存视图列表（实测 `data:[]`） |
| `/hub/api/data-task/get-task-max-update-time` | POST | HUB | 最后更新（`2026-12-09 09:35:11`） |
| `/hub/api/page-columns/getHideZeroConfig` | POST | HUB | 明细隐藏零值读（`data:false`） |
| `/mfc/api/page-columns/saveOrUpdateHideZeroConfig` | POST | **MFC** | 明细隐藏零值**写**（bundle 提交体，未实点） |
| `/{HUB}/export/export/executeExport` | POST | HUB | 导出（`Qi`，未实点） |

### 8.2 导出枚举与提交体（bundle，均未真实点击）
- 汇总：`Qi({exportCondition:qt({...y,pageTotalType:m.value}), exportType:M})`，`M` = `Jbe="WAREHOUSE_SKU_GROUP"`（**下载【费用汇总】**）/ `Qbe="WAREHOUSE_SKU_EC_FEE_ITEM_DETAIL"`（**下载【费用明细】**）。
- 明细：`Qi({exportCondition:{...d.value,dimension:x==="2"?"settlementExportMoreDetail":null},exportType:ewe})`，`ewe="WAREHOUSE_SKU_DETAIL"`。
- 成功统一 `window.postMessage({id:"downloadCenterHelper",data:R.data},"*")` → **下载中心取当前任务 `fileOssUrl`**（签名有时效，与前几批一致）。

### 8.3 跨系统行为
- 本 tab **无**跨系统跳转（对比第 4 tab「设置负责人」→ 亚马逊运营模块）。产品下钻是**同 tab 内子视图切换**，不是新页面。

---

## 9. 77 项费项字典全文（`queryDetail` 响应 `companyFees`）

分组统计：**平台收入 14 / 出库成本 12 / 平台支出 29 / 税费 11 / 销·退货量 2 / 线下费用 9**（与第43/44批一致）。`propertyName` 即明细动态列名。

| 编码 | 名称 | 归类 | propertyName | 说明（feeItemDescription 摘要/全文） |
|---|---|---|---|---|
| FX001 | 商品销售额 | 平台收入 | fx001 | 不含税、不含运费的销售额，仅包含商品实际销售金额（需扣除折扣和促销优惠）。 |
| FX002 | 商品退款 | 平台收入 | fx002 | 因退货或取消订单产生的退款金额，需从商品销售额中扣除。 |
| FX003 | 买家运费 | 平台收入 | fx003 | 平台向买家收取的运费。 |
| FX004 | 买家运费-退款 | 平台收入 | fx004 | 平台向买家收取的运费退款。 |
| FX005 | 平台补贴费 | 平台收入 | fx005 | 平台提供的促销补贴（如优惠券、满减活动），可能用于抵扣卖家成本。 |
| FX006 | 平台补贴费-退款 | 平台收入 | fx006 | 平台提供的促销补贴的退款。 |
| FX007 | 礼品包装 | 平台收入 | fx007 | 买家支付的礼品包装服务费（如亚马逊的"Gift Wrap"选项）。 |
| FX008 | 礼品包装-退款 | 平台收入 | fx008 | 礼品包装服务费的退款。 |
| FX009 | 促销折扣 | 平台收入 | fx009 | 所有由卖家或平台承担的订单级折扣（满减、限时折扣、会员专享价等）。 |
| FX010 | 促销折扣-退款 | 平台收入 | fx010 | 订单级折扣的退款。 |
| FX011 | 其他收入（订单级别） | 平台收入 | fx011 | 除商品销售额、运费等常规收入外的其他收入项目。 |
| FX012 | 其他收入（订单级别）-退款 | 平台收入 | fx012 | 其他收入项目的退款。 |
| FX062 | 其他收入 | 平台收入 | fx062 | 与 FX011 同义（另一来源）。 |
| FX063 | 其他收入-退款 | 平台收入 | fx063 | 其他收入退款。 |
| FX013 | 采购成本 | 出库成本 | fx013 | 商品本身的采购成本（不含运费和税费）；退货时需冲减成本。 |
| FX014 | 采购运费 | 出库成本 | fx014 | 供应商→仓库的国内物流费用；退货时需冲减。 |
| FX015 | 采购税费 | 出库成本 | fx015 | 采购商品的进口关税、增值税等；退货时需冲减。 |
| FX016 | 头程运费 | 出库成本 | fx016 | 国内仓→海外仓的国际物流费用（海运/空运/快递）。 |
| FX017 | 头程税费 | 出库成本 | fx017 | 头程运输产生的关税、增值税等；退货时需冲减。 |
| FX018 | 采购成本-退货 | 出库成本 | fx018 | 采购成本退货冲减。 |
| FX019 | 采购运费-退货 | 出库成本 | fx019 | 采购运费退货冲减。 |
| FX020 | 采购税费-退货 | 出库成本 | fx020 | 采购税费退货冲减。 |
| FX021 | 头程运费-退货 | 出库成本 | fx021 | 头程运费退货冲减。 |
| FX022 | 头程税费-退货 | 出库成本 | fx022 | 头程税费退货冲减。 |
| FX023 | 包材费用 | 出库成本 | fx023 | 纸箱、气泡袋、胶带等包装材料。 |
| FX024 | 派送运费 | 出库成本 | fx024 | 订单派送到买家的运费（国内直发/海外仓发货）。 |
| FX027 | 销售佣金 | 平台支出 | fx027 | 平台按销售额比例收取的佣金（亚马逊15%、eBay 10%）。 |
| FX028 | 销售佣金-退款 | 平台支出 | fx028 | 销售佣金退款。 |
| FX029 | 其他交易费 | 平台支出 | fx029 | 广告费、促销服务费、货币转换费等。 |
| FX030 | 其他交易费-退款 | 平台支出 | fx030 | 其他交易费退款。 |
| FX031 | 卖家运费 | 平台支出 | fx031 | 免邮补贴、运费折扣（Amazon "Free Shipping"、eBay…）。 |
| FX032 | 卖家运费-退款 | 平台支出 | fx032 | 卖家运费退款。 |
| FX033 | 仓储费用 | 平台支出 | fx033 | 按商品体积/数量和时间计费的常规仓储费。 |
| FX034 | 仓储费用-退款 | 平台支出 | fx034 | 常规仓储费退款。 |
| FX035 | 长期仓储费 | 平台支出 | fx035 | 存储超过规定时间（如亚马逊365天）的附加费。 |
| FX036 | 长期仓储费-退款 | 平台支出 | fx036 | 长期仓储费退款。 |
| FX037 | 其他仓储费 | 平台支出 | fx037 | 危险品/恒温仓储等附加服务费。 |
| FX038 | 其他仓储费-退款 | 平台支出 | fx038 | 其他仓储费退款。 |
| FX039 | 广告费 | 平台支出 | fx039 | 平台站内广告（SP广告、展示广告等按点击/展示计费）。 |
| FX040 | 广告费-退款 | 平台支出 | fx040 | 广告费退款。 |
| FX041 | 推广成本 | 平台支出 | fx041 | Deal秒杀费、Coupon服务费、联盟营销佣金等。 |
| FX042 | 推广成本-退款 | 平台支出 | fx042 | 推广成本退款。 |
| FX043 | 服务费 | 平台支出 | fx043 | 透明计划、品牌分析工具订阅费等增值服务费。 |
| FX044 | 服务费-退款 | 平台支出 | fx044 | 服务费退款。 |
| FX045 | 其他支出（订单级别） | 平台支出 | fx045 | 与订单直接相关的附加费用或杂项支出。 |
| FX046 | 其他支出（订单级别）-退款 | 平台支出 | fx046 | 其退款。 |
| FX047 | 其他支出 | 平台支出 | fx047 | 账户管理费、退款管理费等未单独列明的杂项。 |
| FX048 | 其他支出-退款 | 平台支出 | fx048 | 其他支出退款。 |
| FX049 | 其他-未归类费用 | 平台支出 | fx049 | 无法明确归类的异常平台扣费（争议扣款、系统错误扣费等），需人工核查。 |
| FX064 | 广告费（订单级别） | 平台支出 | fx064 | 按订单成交金额百分比支付的广告费（eBay Promoted Listings…）。 |
| FX065 | 广告费（订单级别）-退款 | 平台支出 | fx065 | 退回订单贡献的广告费。 |
| FX066 | 多渠道配送费 | 平台支出 | fx066 | 履行站外订单按件收取的物流处理费，含拣货/包装/运输，按尺寸重量分段计费。 |
| FX068 | 退款管理费 | 平台支出 | fx068 | 从退还的推荐费总额中扣除20%的退款管理费（卫龙提出）。 |
| FX069 | 联盟佣金 | 平台支出 | fx069 | 向卖方收取的支付给创作者/达人的佣金（卫龙提出）。 |
| FX070 | 智能营销 | 平台支出 | fx070 | 智能营销活动期间收取的费用（卫龙提出）。 |
| FX050 | 商品税 | 税费 | fx050 | 商品销售环节的增值税(VAT)、消费税(GST)等直接税费。 |
| FX051 | 商品税-退款 | 税费 | fx051 | 商品税退款。 |
| FX052 | 运费税 | 税费 | fx052 | 运费收入对应的税费（欧盟对运费单独征收VAT）。 |
| FX053 | 运费税-退款 | 税费 | fx053 | 运费税退款。 |
| FX054 | 促销折扣税 | 税费 | fx054 | 促销折扣金额对应的税费调整。 |
| FX055 | 促销折扣税-退款 | 税费 | fx055 | 促销折扣税退款。 |
| FX056 | 其他税费（订单级别） | 税费 | fx056 | 与订单相关的其他税费（如礼品包装税）。 |
| FX057 | 其他税费（订单级别）-退款 | 税费 | fx057 | 其退款。 |
| FX058 | 其他税费 | 税费 | fx058 | 滞纳金、税务申报服务费等。 |
| FX059 | 其他税费-退款 | 税费 | fx059 | 其他税费退款。 |
| FX067 | 代扣代缴税款 | 税费 | fx067 | 平台代扣代缴的税费。 |
| FX060 | 销量 | 销/退货量 | saleQuantity | 无 |
| FX061 | 退货量 | 销/退货量 | returnQuantity | 无 |
| FXM001 | M_店铺成本 | 线下费用 | fxm001 | 店铺成本 |
| FXM002 | M_仓库成本 | 线下费用 | fxm002 | 仓库成本 |
| FXM003 | M_测试 | 线下费用 | fxm003 | 测试 |
| FXM004 | M_网红推广费 | 线下费用 | fxm004 | 网红推广费 |
| FXM005 | M_营销活动 | 线下费用 | fxm005 | （空） |
| FXM006 | M_税费 | 线下费用 | fxm006 | （空） |
| FXM007 | M_仓储操作费 | 线下费用 | fxm007 | （空） |
| FXM008 | M_尾程附加费 | 线下费用 | fxm008 | （空） |
| FXM009 | M_RMA退货 | 线下费用 | fxm009 | （空） |

★ 编码缺口：`fx025`/`fx026` 无对应费项；`fx060`/`fx061` 映射到 `saleQuantity`/`returnQuantity`（非 `fx*`）；明细行 93 字段含 75 个动态列（65 个 `fx*` + 9 个 `fxm*` + 2 个量字段的映射差异，与第43/44批「75 vs 77」挂起同源）。

---

## 10. 挂起项（如实留档，不替用户拍板、不改脚本）

1. **★ 产品下钻 SKU 参数未进请求体**：UI 搜索框显示 `ECsku_2`、`owe`/`T(S)` 源码支持，但 4 个 `queryDetail` 请求体全部 `inputValue:[]`；是否需「下钻后再点搜索」、演示数据全同 SKU 无法区分 → 待用户定。
2. **`select/list` 253 KB 值域 `state=unavailable`**：`optionValue` 编码未取全文（UI 值域已逐项点开实证）。同第42~44批挂起。
3. **「状态」控件 UI 未渲染**：bundle 定义 + `status/list` 接口 + 请求体 `settlementStatus` 都在，但 form 无 `div.status`；隐藏条件未明。
4. **导出未真实点击**：3 个 `exportType` 枚举与 `executeExport` 提交体来自 bundle，未实点验证响应 `uniqueId`/下载中心。
5. **隐藏零值写入未实点**：`saveOrUpdateHideZeroConfig` 提交体 `{hideZero,pageKey}` 来自 bundle，MFC 域真实响应未验证。
6. **日期 4 项 / 按天·按月未逐个点选实测**：值来自 bundle `leftOptions.options` + UI 下拉文本，未逐个切换抓请求体。
7. **walmart/ozon 单选强制「报告期间」联动**：前批结论，本批未复验。
8. **`otherUnKnownType`**：明细响应含该字段（实测 `0.00`），但汇总列定义无对应列；口径未明（同第44批挂起）。
9. **75 vs 77 动态列差异**：`fx*` 编码缺口（fx025/026、fx060/061）与 `companyFees` 的 `propertyName` 非严格一一对应，未逐字段核对。
10. **明细 `_detail_columns` pageKey 未在抓包出现**：明细视图只调了 `getHideZeroConfig`/`get-view-plan-list`，列定义走前端常量 `dm`/`p=Z([...dm])`；是否另有列配置接口未验证。
11. **搜索 `ca()` 合并规则**：文本框 + textarea(≤500) 的去重/分隔/空格处理未逐项实测。
12. **`init-fee-item` 已改定时任务**：响应「初始化任务除线下费用外改为定时任务执行，无需进入页面手动调用」——运行时不应主动调（同第41批结论）。

---

## 集成状态

> **集成状态**：已纳入 `settle-compass` 运行时契约（v1.3.0）。归属键、意图识别卡与路由判定见 `skills/yecai-routing/references/capability-map.md`；导出枚举与下载链路见 `export-contract.md`。文中挂起项保持原状，不作运行时结论。