# D 结算利润 · SellerSKU（第 2 个 tab） 运行时契约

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
| 所属 tab | **SellerSKU（第 2 个 tab）** |
| **归属键** | `/mpf/api/seller-sku-group/**`（**带 `-group`**） |
| 典型问法 / 关键词 | 按 SellerSKU 看结算利润；用 SellerSKU / 仓库SKU / 产品名称搜索；点某个 SellerSKU 进详情看所有维度；运营负责人维度；汇总与明细分别查 |
| 易混淆点 | ★ **本 tab 实测无「运营一级 / 末级品类」下拉**（与仓库SKU tab 的关键差异，不要凭用户描述脑补）；3 项搜索 + 批量 500；`skuMap` 是隐藏控件（`show:!1`）且本 tab 独有端点；明细类靠 `dimension` 区分「日期明细」与「SellerSKU明细」；汇总 / 明细 / 下钻详情是 3 套不同请求体 |
| 与相邻 tab 边界 | vs 第 3 tab 仓库SKU（有品类接口、2 项搜索、4 个下载）；vs **C 域 SellerSKU**（`/mpp/api` 预估毛利）；归属键务必带 `-group` |

**承载代表**：`yecai-settle-representative`（陆清源）—— `settle` / `both_settle` 只派他，**不得派盈致明**。

**挂起项**：文中标注「待确认 / 挂起 / 未实测 / 未真实提交」的条目**不作运行时结论**，遇到时如实说明未验证，不替用户拍板、不改路由脚本。


## 1. 功能定位与归属键（意图识别卡）

| 项 | 值 |
|---|---|
| 所属业务域 | **D / 结算利润 settle（`settle-compass`）**，归属键 `/mpf/api/**` |
| 菜单 tab | 「SellerSKU」，结算利润七页签里的**第 2 个 tab**：店铺 / **SellerSKU** / 仓库SKU / 负责人 / 订单汇总 / 结算报告 / 费用项目映射 |
| **归属接口前缀（硬键）** | **`/mpf/api/seller-sku-group/**`**（★ 注意是 `seller-sku-group` 带 `-group` 后缀，**不是** `seller-sku`），仅 3 端点：`queryPage` / `queryTotal` / `queryDetail`；公共值域走 `/hub/api/**`，隐藏零值写入走 `/mfc/api/**` |
| 页面前端 | `settlement-profit.eccang.com`（Vite 独立前端，bundle `index2.js`）；入口免登链接 `home.eccang.com/entry/<code>/ERP/settlement_profit#/settlement-profit/index` |
| 数据域名 | `datacenter.eccang.com/mpf/api/**`（主）+ `datacenter.eccang.com/hub/api/**`（值域/列配置/导出）+ `mfc.eccang.com/mfc/api/**`（隐藏零值写入）；三域并存 |
| 前端常量 | `pageType` 汇总 `settlementSellerSkuGroup`(`w_`) / 明细 `settlementSellerSkuDetail`(`S_`)；列 `settlement_seller_sku_summary_columns`(`Z1e`)；视图 `settlement_seller_sku_summary_view`(`J1e`) / `settlement_seller_sku_detail_view`(`Q1e`)；隐藏零值 `settlement_seller_sku_detail_hide_zero`(`bE`)；导出 `SELLER_SKU_GROUP`(`ebe`) / `SELLER_SKU_DETAIL`(`tbe`) |
| **典型问法/关键词** | SellerSKU 维度的结算利润、某 SellerSKU 赚了多少、按平台商品SKU 查费项构成、某 SellerSKU 的平台收入/出库成本/毛利/净利、ECsku_1 的利润、SellerSKU 汇总/明细、SKU 映射（已映射/未映射）、产品名称/仓库SKU 搜 SellerSKU、按运营负责人看 SellerSKU 利润、SKU 级结算利润报表 |
| **易混淆点（★ 高优先）** | ① **≠ C「多平台利润」的 SellerSKU 维度**：C 是 `/mpp/api`（预估毛利），本功能是 `/mpf/api/seller-sku-group/**`（**实际结算利润**）；同一句「SellerSKU」必须写明口径；② **≠ 第 3 tab「仓库SKU」**（`/mpf/api/warehouse-sku/**`，搜索类型**仅 2 项**「仓库SKU/产品名称」、有「一级/末级品类」下拉），本 tab **搜索类型 3 项**（SellerSKU/仓库SKU/产品名称）、**无品类下拉**；③ **★ 归属键带 `-group`**：`/mpf/api/seller-sku-group/**`，勿写成 `/mpf/api/seller-sku/**`；④ **≠ 第 4 tab「负责人」**（`/mpf/api/manager/**`，按运营负责人分组、搜索类型无）；⑤ **≠ 第 5 tab「订单汇总」**（`/mpf/api/order-summary/**`，逐订单行 + 订单号详情 4 tab）；⑥ **≠ 第 6 tab「结算报告」**（`/mpf/api/report/**` + `task/*`，账单流水 + 对账状态机 0~5）；⑦ **≠ 第 8 tab「费用项目映射」**（`/mpf/api/fee-item/**`）；⑧ ★ 本 tab 的「状态」值域是 **3 项（1/2/3）** 且 **UI 未渲染该下拉**（`show:!1`，但接口/请求体仍在，见 §6.7），与第 6 tab 对账状态 0~5 **完全不同**；⑨ ★ 净利字段名 **`profit` / `profitRatio`**（≠ 订单汇总的 `netProfit`）；⑩ **★ 本 tab 独有「SKU 映射」隐藏控件 `skuMap`**（`show:!1`，接口 `GET /mpf/api/common/settlement/sku-map/list` 3 项，默认 `skuMap:"1"`），其它 tab 无；⑪ **★ 点击「SellerSKU」下钻真正入口是产品列里的 `div.jump-link`（SellerSKU 值 `ECsku_1`）**，产品图片/表头 `button "SellerSKU"` 不是下钻入口（见 §7.1） |
| **与相邻 tab 边界** | 店铺/SellerSKU/仓库SKU/负责人 = 按维度**分组汇总**（本 tab 按 SellerSKU + 店铺 + 站点分组）；订单汇总 = 逐订单行；结算报告 = 账单原始流水 + 对账动作；费用项目映射 = 费项字典配对。用户问「某 SellerSKU / 按运营负责人看 SKU / SKU 映射状态」→ 本 tab；问「某仓库SKU/某品类利润多少」→ 第 3 tab；问「某订单号」→ 第 5 tab；问「执行对账/导入账单」→ 第 6 tab；问「设置负责人」→ 第 4 tab（跨系统跳转亚马逊运营模块） |

---

## 2. 页面结构与初始化请求

- 顶部业务菜单：利润报表 / 市场归属设置 / 品类分析 / 线下费用导入 / **结算利润**；功能 tab 栏七个（见 §1）。
- **★ 本 tab 独有的双子视图 radio（用户要求分开归纳）**：`汇总`（value=`0`，默认 checked）/ `明细`（value=`1`）。二者**端点、pageType、pageKey、默认币种、请求体、表格形态、导出枚举、参数组装函数全部不同**，详见 §3 / §4 / §5，严禁互相套用。
- **查询区（`form` 实测 8 个子块，汇总与明细结构相同、仅值域 pageType 与默认币种不同）**：
  | 顺序 | 块 class | 控件 | 默认(汇总) | 值域来源 |
  |---|---|---|---|---|
  | 0 | `ant-radio-group` | 汇总/明细 双子视图 | 汇总(0) | — |
  | 1 | `div.platform` | 自定义 `div.selectBox` 多选 popover | `aliexpress` | `GET /hub/api/common/platform/list` + `select/list` optionType=1 → `Ha(pageType)` |
  | 2 | `div.userAccount` | 自定义 `div.selectBox` 多选 popover | 空（placeholder「店铺」） | `POST /hub/api/common/userAccount/list` 按平台过滤 → `Qn(e())`，`dependency:["platform"]` |
  | 3 | `div.currencyCode` | antd Select **单选**（input `form_item_currencyCode`） | **原币种** | `select/list` optionType=4 → `eo(pageType)`，7 项 |
  | 4 | `div.operationManager` | 自定义 `div.selectBox` 多选 popover | 空（placeholder「运营负责人」） | `select/list` optionType=5 → `Lg(pageType)`（**用户第 9 项**） |
  | 5 | `div.dateType` | `scm_new_CompactSelect`：左 antd Select（日期类型 `rc_select_6`）+ 右 `scm-range-picker` 月区间 | **结算日期 + 按月 + 上一个月**（`2026-11 → 2026-11`） | 前端常量 4 项 |
  | 6 | `div.skuSearchValue` | `scm_new_CompactSelect`：左 antd Select（搜索类型 `form_item_skuSearchValue`）+ 右输入框 + 隐藏 textarea | **SellerSKU**（`productSku`） | 前端常量 **3 项** `nbe`（汇总）/`Sbe`（明细） |
  | 7 | 按钮块 | 保存视图 / **搜索** / **重置** | — | — |
  - **★ 2 个 `show:!1` 隐藏控件（UI 不渲染，但源码/接口/请求体仍在）**：`status`（`Ao()` → `GET /mpf/api/common/settlement/status/list` 3 项）、`skuMap`（`J3()` → `GET /mpf/api/common/settlement/sku-map/list` 3 项，见 §6.7）。`form.querySelectorAll("div.warehousePcName1").length === 0` 且 `"div.warehousePcName3" === 0` —— **两视图均无「一级/末级品类」下拉**（§6.3）。
- 表格上方操作条（`trailingActions`）：最后更新提示（问号说明，正文见 §3.5 使用场景）/ **导出**（枚举 `SELLER_SKU_GROUP` / `SELLER_SKU_DETAIL`）/ **自定义列**；明细视图另有 **☑ 勾选后，隐藏数额为 0 的行**。
- **切到本 tab 触发的初始化/联动接口（实测 18 个业务请求，seq 11~111）**：
  `GET /mpf/api/common/settlement/status/list`（+ OPTIONS）、**`GET /mpf/api/common/settlement/sku-map/list`**（★ 本 tab 独有）、`POST /hub/api/common/select/list`（**×3**，均 `{"pageType":"settlementSellerSkuGroup"}`）、`POST /hub/api/page-columns/getConfig`（`{"pageKey":"settlement_seller_sku_summary_columns"}`）、`POST /mpf/api/seller-sku-group/queryPage` / `queryTotal`（各 ×2，第一组 `ERR_ABORTED`、第二组成功，**请求体完全相同**）、`POST /hub/api/search-condition/get-view-plan-list`（`{"pageKey":"settlement_seller_sku_summary_view"}`）、`POST /hub/api/data-task/get-task-max-update-time`（`{"taskCode":""}`）、`POST /mpf/api/fee-item/init-fee-item`（×2，body `{}`）、`POST /hub/api/common/userAccount/list`（`{"selectOptionsConditionList":[{"selectType":"platform","selectValue":["aliexpress"]}]}`）。
  - 注：完整抓包共 **3 组 queryPage + 3 组 queryTotal + 4 组 queryDetail**；页面整体初始化（未切 tab 时默认停在结算报告 tab）的 `platform/list` / `report/page` 等**不属于本 tab 契约**，不要混入。
- **★ 切「明细」或「点击 SellerSKU 下钻」时新增（两视图独立初始化，互不复用）**：
  `POST /hub/api/common/select/list` **`{"pageType":"settlementSellerSkuDetail"}`**（×3~4，与汇总的 `settlementSellerSkuGroup` 分开）、`POST /hub/api/search-condition/get-view-plan-list` `{"pageKey":"settlement_seller_sku_detail_view"}`、`POST /hub/api/page-columns/getHideZeroConfig` `{"pageKey":"settlement_seller_sku_detail_hide_zero"}`、`GET /mpf/api/common/settlement/sku-map/list`（明细也调，×2）、`POST /mpf/api/seller-sku-group/queryDetail`（×2，其中 1 个 `ERR_ABORTED`）、神策埋点 `POST prod-sensor.ecgtool.com/`（`$WebClick`）、`POST /mpf/api/fee-item/init-fee-item`。

---

## 3. 【汇总视图】独立归纳（radio=0）

### 3.1 端点与主查询契约（实测请求体全文，`n14/n16`）
`POST datacenter.eccang.com/mpf/api/seller-sku-group/queryPage`（`queryTotal` 同体，仅换端点）
```json
{"pageNo":1,"pageSize":20,
 "selectOptionsConditionList":[
   {"selectType":"platform","selectValue":["aliexpress"]},
   {"selectType":"userAccount","selectValue":[]},
   {"selectType":"settlementStatus","selectValue":[]},
   {"selectType":"operationManager","selectValue":[]}],
 "timeCondition":{"timeType":"settlementTime","startTime":"2026-11-01 00:00:00","endTime":"2026-11-30 23:59:59"},
 "inputOptionsConditionList":[{"inputType":"productSku","inputValue":[]}],
 "currencyCode":"原币种","sortField":"","sortOrder":"desc","pageTotalType":1,"skuMap":"1"}
```
- **★ 与仓库SKU tab 主查询 4 处差异**：① `selectType` **4 项**（platform/userAccount/settlementStatus/**operationManager**），仓库SKU tab 是 5 项（多 `warehousePcName1`/`warehousePcName3`、无 `operationManager`）；② 本 tab 带 **`skuMap:"1"`**（独有）；③ `inputType` 默认 `productSku`（SellerSKU），仓库SKU tab 为 `warehouseSku`；④ 时间字段用 `timeCondition.timeType`（不是 `dateType`）。
- `pageTotalType:1` = 所有页总计；`sortField`/`sortOrder` 支持列排序。

### 3.2 响应字段（`n16` / `queryTotal n17` 实测）
- `queryPage` → `data.records[]` **6 行 × 26 字段**：
  `sellerSku`, `productList`, `productSkuUserCodes`, `productSkuUserName`, `productSkuUserNameStr`, `productSkuUserNames`, `warehouseSkuCombine`, `warehouseSkuStr`, `platform`, `platformName`, `userAccount`, `userAccountAlias`, `site`, `orderCurrency`, `orderCurrencySymbol`, `saleQuantity`, `settlementAmount`, `platformIncome`, `outboundCost`, `offlineCost`, `grossProfit`, `grossProfitRate`, `tax`, `platformOut`, `profit`, `profitRatio`。
  - ★ 本 tab 行里带 **SellerSKU ↔ 仓库SKU 映射字段**（`warehouseSkuCombine`/`warehouseSkuStr`）、**运营负责人字段组**（`productSkuUserName*`）、**产品字段**（`productList`）—— 与「SKU 映射」隐藏控件、`operationManager` 下拉呼应。
- `queryTotal` → **13 合计字段**：`orderCurrency`, `orderCurrencySymbol`, `saleQuantityTotal`, `settlementAmountTotal`, `platformIncomeTotal`, `outboundCostTotal`, `grossProfitTotal`, `grossProfitRateTotal`, `taxTotal`, `platformOutTotal`, `offlineCostTotal`, `profitTotal`, `profitRatioTotal`（★ 净利 `profitTotal` / `profitRatioTotal`）。

### 3.3 列定义 `b_`（bundle 全文，18 列 / UI 显示 16 列）
| # | title | field | 说明 |
|---|---|---|---|
| 1 | SellerSKU | `sellerSku` | fixed:left, minWidth160, slot `sellerSku`（**下钻入口**） |
| 2 | 产品 | `productList` | minWidth220, slot `productList`, tips「取【SKU关系管理】最新的映射关系」 |
| 3 | 运营负责人 | `productSkuUserNames` | minWidth120, slot `operationManager`, tips「【Listing权限设置】里最新的运营负责人」 |
| 4 | 店铺 | `userAccountAlias` | minWidth120 |
| 5 | 店铺英文名 | `userAccount` | minWidth120 |
| 6 | 平台 | `platform` | minWidth100 |
| 7 | 站点 | `site` | minWidth100 |
| 8 | 销量 | `saleQuantity` | sortable, tips「取值【订单汇总-商品明细】的销量」 |
| 9 | 币种 | `orderCurrency` | **visible:!1（隐藏列）** |
| 10 | 结算金额 | `settlementAmount` | sortable, tips「结算金额=平台收入+税费+平台支出」 |
| 11 | 平台收入 | `platformIncome` | sortable, tips「合计所有平台收入费用金额」 |
| 12 | 出库成本 | `outboundCost` | sortable, tips「合计所有出库费用成本」 |
| 13 | 线下费用 | `offlineCost` | **visible:!1（隐藏列）** |
| 14 | 毛利 | `grossProfit` | sortable, tips「毛利=平台收入+出库成本+线下费用」 |
| 15 | 毛利率 | `grossProfitRate` | sortable, tips「毛利率=毛利/平台收入*100%」 |
| 16 | 税费 | `tax` | sortable, tips「合计所有税费项目金额」 |
| 17 | 平台支出 | `platformOut` | sortable, tips「合计所有平台支出费用金额」 |
| 18 | 净利润 | `profit` | sortable, tips「净利润=毛利+税费+平台支出」 |
| 19 | 净利率 | `profitRatio` | sortable, tips「净利率=净利润/平台收入*100%」 |
> 注：实测表头 `T0` 显示 16 个有名字列（产品/运营负责人/店铺/店铺英文名/平台/站点/销量/结算金额/平台收入/出库成本/毛利/毛利率/税费/平台支出/净利润/净利率），`SellerSKU` 独立成左侧 fixed 列表（`T3: SellerSKU`）；2 个隐藏列 `orderCurrency`/`offlineCost` 不渲染。`K1e=["saleQuantity","grossProfitRate","profitRatio"]`、`X1e=["saleQuantity"]` 为千分位/比率列配置。

### 3.4 默认筛选器 `rbe()`（bundle，1167700）
```js
rbe=()=>{const e=Ye().subtract(1,"month").format("YYYY-MM");
  return {platform:[],userAccount:[],currencyCode:"原币种",status:[],dateType:"settlementTime",
    pickerType:"month",startDate:e,endDate:e,operationManager:[],
    skuSerchType:"productSku",skuSearchValue:"",skuSearchValueArr:[],skuMap:void 0}}
```
- 「原币种 + 结算日期 + 按月 + 上一个月 + 搜索类型 SellerSKU + SKU映射空」。注意实测初始化请求体 `platform:["aliexpress"]`（演示环境默认选中平台，与 `rbe()` 的空数组略有出入，属环境/视图快照差异）。

### 3.5 使用场景 `t4`（页面问号说明全文，源码级）
> **使用场景**：统计每个 SellerSKU 的收入、成本、费用，算出 SKU 级结算利润。
> **数据来源**：包括 **2 类数据源**（文案列 3 条）：① 平台账单：通过匹配平台费项，将其归集至对应易仓费项，并汇总至【订单汇总】和【店铺】模块；② 多平台利润：通过匹配订单，获取对应的出库成本及退货入库成本；③ 线下费用导入：通过费用维度，将自定义费用项分摊到对应的 SKU。
> **数据权限**：限制用户可访问的店铺数据。**更新频率**：数据源更新后同步刷新。**币种转换**：取【汇率管理】的汇兑关系，按付款当天的汇率换算。**数据范围**：最早可查 2025 年 5 月 1 日创建的订单；手工创建此前账单，仅汇总账单金额至【订单汇总】和【店铺】模块，但不含出库及退货入库成本。
> 页面「最后更新」时间来自 `get-task-max-update-time`（实测返回 `2026-12-09 22:10:26`）。

---

## 4. 【明细视图】独立归纳（radio=1）

### 4.1 端点与请求体（与汇总 6 处硬差异，`n33` 实测全文）
`POST /mpf/api/seller-sku-group/queryDetail`
```json
{"selectOptionsConditionList":[
   {"selectType":"platform","selectValue":["aliexpress"]},
   {"selectType":"userAccount","selectValue":[]},
   {"selectType":"settlementStatus","selectValue":[]},
   {"selectType":"operationManager","selectValue":[]}],
 "timeCondition":{"timeType":"settlementTime","startTime":"2026-11-01 00:00:00","endTime":"2026-11-30 23:59:59","dateType":"month"},
 "inputOptionsConditionList":[{"inputType":"productSku","inputValue":[]}],
 "currencyCode":"RMB","pageNo":1}
```
- **与汇总的硬差异**：① 端点 `queryDetail`（非 `queryPage`+`queryTotal`）；② `timeCondition` **带 `dateType:"month"`**（汇总无）；③ `currencyCode:"RMB"`（汇总「原币种」）；④ **仅 `pageNo:1`**，无 `pageSize`/`sortField`/`sortOrder`/`pageTotalType`；⑤ **★ 无 `skuMap` 字段**（汇总带 `skuMap:"1"`）；⑥ `select/list` pageType 用 `settlementSellerSkuDetail`（汇总 `settlementSellerSkuGroup`）。
- 明细参数组装 `lbe(e)`（bundle）：`selectOptionsConditionList` 4 项同汇总，`operationManager` 用 `TT(e.operationManager||[])`（`flatMap` 展平），`inputValue:ca(e.skuSearchValueArr,e.skuSearchValue)`。

### 4.2 响应全维度（`n33` / `n44` 实测 14818 字节）
- `data.data[]` **2 行**（`groupTime` = `总计` / `2026-11`）× **92 字段**：
  - 汇总字段 17 个：`currencyCode`, `grossProfit`, `grossProfitRate`, `groupTime`, `offlineCost`, `orderCurrency`, `orderCurrencySymbol`, `ordercurrency`(★ 小写重复字段), `outboundCost`, `platformIncome`, `platformOut`, `profit`, `profitRatio`, `returnQuantity`, `saleQuantity`, `tax`, `totalSaleQuantity`。
  - 动态费项列 **75 个**：`fx001~fx024`、`fx027~fx059`、`fx062~fx070`（**注意缺 `fx025/fx026/fx060/fx061`**，`fx060/061` 是「销量/退货量」已由 `saleQuantity`/`returnQuantity` 承担）+ `fxm001~fxm009`（9 个线下费用 `M_` 列）。
  - ★ **本 tab 明细 92 字段**（≠ 仓库SKU/负责人 tab 的 93 字段）：本 tab 无 `otherUnKnownType`，多 `ordercurrency`（小写）与 `currencyCode` 并存、`returnQuantity`/`totalSaleQuantity`。
- `data.companyFees` **77 项费项字典**（全文见 §9，含 `feeItemDescription` 全文）；`feeType` 分布：平台收入 14 / 出库成本 12 / 平台支出 29 / 税费 11 / 销·退货量 2 / 线下费用 9。动态列 = `propertyName`（`fx001`…/`fxm001`…/`saleQuantity`/`returnQuantity`）。

### 4.3 表格形态
- 纵向「**费项 | 总计 | 2026-11**」透视树（`vxe-table` `treeConfig:{children:"children",expandAll:true,trigger:"cell"}`），左侧 fixed 列 `费项`(`fm`) + `总计`，右侧按 `groupTime` 展开时间列。
- 分组（`bbe`）：销量（`totalSaleQuantity`，含 FBA 销量/销量比率说明）→ 平台收入 → 出库成本 → 线下费用 → 毛利（含毛利率）→ 税费 → 平台支出 → 净利润（含净利率）。逐项金额带 **¥**（RMB 口径）。
- `footerTotal` 合计行；树节点可展开/收起（`setAllTreeExpand`）。

### 4.4 默认筛选器 `wbe()`（bundle，1179873）
```js
wbe=()=>{const e=Ye().subtract(1,"month").format("YYYY-MM");
  return {platform:[],userAccount:[],currencyCode:"RMB",status:[],dateType:"settlementTime",
    pickerType:"month",startDate:e,endDate:e,operationManager:[],
    skuSerchType:"productSku",skuSearchValue:"",skuSearchValueArr:[],skuMap:void 0}}
```
- 与汇总 `rbe()` **唯一差异 = `currencyCode:"RMB"`**（汇总「原币种」）；其余完全相同。明细组件初始化 `Ga("seller-sku-detail", wbe)`。

### 4.5 隐藏零值契约（读实测 / 写 bundle）
- 读：`POST /hub/api/page-columns/getHideZeroConfig` `{"pageKey":"settlement_seller_sku_detail_hide_zero"}` → 实测 `data:false`（默认不隐藏）。
- 写（bundle `q1e`，**未实点**）：`POST /mfc/api/page-columns/saveOrUpdateHideZeroConfig`（`baseURL:We("MFC")`）。
- 明细视图独占控件「☑ 勾选后，隐藏数额为 0 的行」（实测 `document.body.innerText` 含该文案）。

### 4.6 明细导出（bundle，未实点）
`Qi({exportCondition:{...d.value, dimension: x==="2" ? "settlementExportMoreDetail" : null}, exportType:"SELLER_SKU_DETAIL"})` → `window.postMessage({id:"downloadCenterHelper",data:R.data},"*")`。
- ★ 明细导出带 `dimension` 参数（`x==="2"` 时为 `settlementExportMoreDetail`，疑似「下载【费用明细】」更细维度），汇总导出无此参数。

---

## 5. ★ 汇总 / 明细硬差异对照表（用户要求「分开归纳、不要相互影响」）

| 维度 | 汇总 (radio=0) | 明细 (radio=1) |
|---|---|---|
| 端点 | `seller-sku-group/queryPage` + `queryTotal` | **`seller-sku-group/queryDetail`** |
| `select/list` pageType | `settlementSellerSkuGroup`(`w_`) | **`settlementSellerSkuDetail`(`S_`) |
| 值域函数 | `Ha(w_)`/`eo(w_)`/`Lg(w_)` | `Ha(S_)`/`eo(S_)`/`Lg(S_)` |
| pageKey（列/视图/隐藏零值） | `settlement_seller_sku_summary_columns` / `..._summary_view` | `..._detail_view` / `..._detail_hide_zero` |
| 默认筛选器 | `rbe()` **原币种** | `wbe()` **RMB** |
| 主请求体 | 分页+排序+`pageTotalType:1`+**`skuMap:"1"`**，`timeCondition` 无 `dateType` | 仅 `pageNo:1`、带 `dateType:"month"`、**无 `skuMap`**、无分页/排序 |
| 搜索 3 项常量 | `nbe` | `Sbe`（内容相同） |
| 查询控件函数 | `abe(e)` | `Tbe(e)`（结构相同，仅 pageType 不同） |
| 参数组装 | `obe(e,t)` | `lbe(e)` |
| 结果形态 | 横向 **18 列定义**（UI 16 列 + 2 隐藏），6 行 × 26 字段 + 13 合计字段 | 纵向「费项 \| 总计 \| 期间」透视树，**2 行 × 92 字段 + 77 项 `companyFees`** |
| 币种符号 | 原币种 `＄` / 切回时被明细继承为 `¥` | **RMB `¥`** |
| 导出枚举 | `SELLER_SKU_GROUP`(`ebe`) | `SELLER_SKU_DETAIL`(`tbe`)（带 `dimension`） |
| 隐藏零值控件 | 无 | **有**（读 HUB / 写 MFC） |
| 表格组件 | `SellerSkuSummary`（`ybe`） | `SellerSkuDetails`（`$be`） |

> **落手册时须各写一张意图识别卡**：用户说「SellerSKU 明细 / 费项构成 / 隐藏 0 行」→ 明细；说「SellerSKU 汇总 / 列表 / 排序 / 所有页总计」→ 汇总。

---

## 6. 查询条件逐项契约（用户点名 9 类全覆盖）

### 6.1 ① SellerSKU 真实接口 / ⑤ 平台 / ⑥ 店铺
- **① 归属接口（真实可见）**：`/mpf/api/seller-sku-group/**`（`queryPage`/`queryTotal`/`queryDetail`），前端函数 `F1e`(queryPage)/`G1e`(queryTotal)/`j1e`(queryDetail) 定义在 bundle 1163300，`baseURL:We("MPF")`、`requestType:"json"`。SellerSKU 值本身来自**主查询响应的 `sellerSku` 字段**（非独立联想接口）；搜索框不联想、走 `inputOptionsConditionList`。
- **⑤ 平台**：`GET /hub/api/common/platform/list`（`Ha(pageType)` 也从 `select/list` optionType=1 取），实测下拉多选浮层「全选 / aliexpress / aliexpresscn / amazon / amazonvc / ascp / b2c / coupang / ebay / gigacloud / homedepot / kogan / lowes / m2c / manomano / mercado / mercadocbt / …」，按住 shift 快速多选。**点开不触发新接口**。
- **⑥ 店铺**：`POST /hub/api/common/userAccount/list`，body `{"selectOptionsConditionList":[{"selectType":"platform","selectValue":["aliexpress"]}]}`（按平台过滤），实测 9 项：`HT-01`→`HATITUO01`、`aliexpress_test_01/02`、`eccang_01`…；控件 `dependency:["platform"]`、`clearOnDependencyChange:!1`。**点开不触发新接口，切平台才重取**。

### 6.2 ② 币种是接口（7 项）
`POST /hub/api/common/select/list` `{"pageType":"settlementSellerSkuGroup"|"settlementSellerSkuDetail"}` → `s1e` 映射 `optionType=4→currency`（前端 `eo(pageType)`）。UI 实测 **7 项**：`原币种 / RMB / USD / EUR / GBP / JPY / AUD`（源码值显示 `原币种`+`RMB`…）。**点开下拉不触发新接口**（一次拉全）。汇总默认「原币种」、明细默认「RMB」。

### 6.3 ④ 运营一级品类 / 末级品类 —— ★ 本 tab 实测「无该控件」（与用户描述/与仓库SKU tab 的差异，如实记录）
- **实测**：汇总 form 8 块、明细 form 8 块，`div.warehousePcName1` / `div.warehousePcName3` 计数均为 **0**；bundle 在 SellerSKU 组件区间（1160000–1185000）内 `categoryLevel1`/`categoryLevel3`/`warehousePcName1`/`warehousePcName3`/`一级品类`/`末级品类` **全部 0 命中**；主查询 `selectOptionsConditionList` 4 项也无品类（`platform`/`userAccount`/`settlementStatus`/`operationManager`）；汇总 18 列定义也**无**「一级品类/末级品类」列。
- **但「品类值域仍通过接口返回」的旁证**：全局 `s1e` 映射表（1139609）含 `7:"categoryLevel1"` / `8:"categoryLevel3"`，`Il(pageType)` 按 `optionType` 分组一次拉全；`select/list` 的 253 KB 值域响应（本批 6 次全部 `state=unavailable`，见 §10）理论上仍含品类分组。
- **结论（不替用户拍板）**：本 tab **两视图均无品类下拉、主查询不按品类筛选**（品类维度属第 3 tab「仓库SKU」，其 `warehousePcName1/3` = `K3()/X3()` 走 optionType 7/8）；用户点名第 4 项若在 SellerSKU tab 语境下，须**先向用户确认**是「沿用仓库SKU 的品类口径」还是「仅记录值域接口含品类分组」，不擅自补控件、不改脚本。

### 6.4 ③ 多种日期查询条件（4 项 + 按天/按月）
`div.dateType` `compactSelect`，`leftOptions.options`（bundle 全文，汇总 `abe` / 明细 `Tbe` 相同）：
| label | value |
|---|---|
| 结算日期 | `settlementTime` |
| 创建日期 | `createTime` |
| 发货日期 | `shippingTime` |
| 报告期间 | `settlementRange` |
- UI 实测下拉 4 项（源码值显示 `settlementTime`/`createTime`）。右侧 `scm-range-picker`：`pickerOptions` 按天 `date` / 按月 `month`（`r4(e)`：`date→day`、`month→month`），`picker:"month"` 默认按月，`disabledDate:za`、`rangeLimit:{...Wa}`（`Wa={month:3}` 即按月最多 3 个月）。`timeCondition` 用 `timeType`（汇总）/ `timeType`+`dateType`（明细）。

### 6.5 ⑧ SellerSKU / 仓库SKU / 产品名称搜索（3 类型 + 批量 500）
`div.skuSearchValue` `compactSelect`（`form_item_skuSearchValue`），`selectOptions:{prop:"skuSerchType", options: nbe(汇总)/Sbe(明细)}`：
```js
nbe = Sbe = [
  {label:"SellerSKU", value:"productSku"},
  {label:"仓库SKU",   value:"warehouseSku"},
  {label:"产品名称",  value:"productTitle"}]
```
- UI 实测下拉 3 项（源码值显示 `productSku`/`warehouseSku`）。★ **与第 3 tab「仓库SKU」的 2 项 `rwe`/`vwe`（仓库SKU/产品名称）明确区分** —— 本 tab 多 `SellerSKU`(`productSku`) 且为默认。
- `inputOptions:{prop:"skuSearchValue"}` + `textareaOptions:{prop:"skuSearchValueArr", limitCount:500}`（≤500 批量）；参数组装 `inputType=e.skuSerchType||"productSku"`、`inputValue=ca(e.skuSearchValueArr, e.skuSearchValue)`。

### 6.6 ⑨ 运营负责人接口
`div.operationManager` 多选 popover → `select/list` `optionType=5→operationManager`（前端 `Lg(pageType)`，汇总 `Lg(w_)` / 明细 `Lg(S_)`）；主查询 `selectType:"operationManager"`，明细组装用 `TT(e.operationManager||[])` 展平。UI 实测浮层 ≥10 项：`全选 / dd / ECCANG / FBA演示 / ZHH / 如意admin / 未绑定负责人 / 杨帆 / 余 / 造数据`，按住 shift 快速多选。汇总表格「运营负责人」列 = `productSkuUserNames`（tips「【Listing权限设置】里最新的运营负责人」）。**点开不触发新接口**。

### 6.7 隐藏控件：status / skuMap（`show:!1`）与 ★ 本 tab 独有 `skuMap` 端点
- `status`：`{type:"multipleSelect", prop:"status", show:!1, options:()=>Ao()}`；`Ao()` → `GET /mpf/api/common/settlement/status/list`，实测 3 项 `已发货已结算(1) / 已发货未结算(2) / 已结算未发货(3)`。UI 未渲染，但请求体 `{"selectType":"settlementStatus","selectValue":[]}` 仍在。★ 与第 6 tab 结算报告对账状态 0~5 完全不同。
- **`skuMap`（本 tab 独有）**：`{type:"select", prop:"skuMap", show:!1, placeholder:"全部SKU", options:()=>J3()}`；`J3()` → `GET /mpf/api/common/settlement/sku-map/list`（`baseURL:We("MPF")`），实测 3 项：
  | optionLabel | optionValue |
  |---|---|
  | 全部SKU | `1` |
  | SKU关系未映射 | `2` |
  | SKU关系已映射 | `3` |
  - 参数 `skuMap: e.skuMap??"1"`（汇总 `obe` 带，**明细 `lbe` 不带**）；抓包中 `sku-map/list` 共 **5 次**（切 tab 1 + 切明细 1 + 下钻 2 + 明细再初始化 1），响应多次 `available`、偶有 `unavailable`。
  - 业务含义： SellerSKU ↔ 仓库SKU 映射关系筛选（对应列 tips「取【SKU关系管理】最新的映射关系」、响应字段 `warehouseSkuCombine`/`warehouseSkuStr`）。

### 6.8 `select/list` 值域一次拉全 + optionType 映射表（bundle 源码级）
```js
s1e = {1:"platform", 4:"currency", 5:"operationManager",
       7:"categoryLevel1", 8:"categoryLevel3", 12:"orderType",
       16:"isMerge", multiChannelDelivery:"multiChannelDelivery"}
Il(pageType) → POST /hub/api/common/select/list {"pageType":...} → data.selectVoList 按 optionType 分组，__ Map 缓存
```
- 本页用到：`Ha(pageType)`=platform(1)、`eo(pageType)`=currency(4)、`Lg(pageType)`=operationManager(5)；`Ao()`=status（独立 `status/list`）、`J3()`=skuMap（独立 `sku-map/list`）、`Qn(e())`=userAccount（独立 `userAccount/list`）。
- **点开全部 6 个下拉 0 新请求**（值域一次拉全，与前批一致）；`select/list` 253 KB 大值域响应本批 6 次全 `state=unavailable`（挂起，见 §10）。

### 6.9 参数组装源码全文（汇总 `obe` / 明细 `lbe`，bundle）
```js
// 汇总 obe(e,t)
obe=(e,t)=>{const r=r4(e.pickerType), n=e.startDate??e.date?.[0], a=e.endDate??e.date?.[1];
  return {selectOptionsConditionList:[
      {selectType:"platform",selectValue:Ne(e.platform||[])},
      {selectType:"userAccount",selectValue:Ne(e.userAccount||[])},
      {selectType:"settlementStatus",selectValue:Ne(e.status||[])},
      {selectType:"operationManager",selectValue:TT(e.operationManager||[])}],
    timeCondition:{timeType:e.dateType||"settlementTime",startTime:cr(n,"start",r),endTime:cr(a,"end",r)},
    inputOptionsConditionList:[{inputType:e.skuSerchType||"productSku",inputValue:ca(e.skuSearchValueArr,e.skuSearchValue)}],
    currencyCode:e.currencyCode||"原币种", sortField:..., sortOrder:..., pageTotalType:...,
    pageNo:e.pageNo||1, pageSize:e.pageSize||20, skuMap:e.skuMap??"1"}}
// 明细 lbe(e)：同 4 selectType + timeCondition 带 dateType:"month" + currencyCode:"RMB" + 仅 pageNo，无 skuMap/pageSize/sort
```

---

## 7. ★ 点击「SellerSKU」下钻详情（用户强调「所有维度和记录都要记录在案」）

### 7.1 入口（实测）
- 汇总表格左侧 fixed 列 `SellerSKU` 的值 `ECsku_1` 渲染为 `div.jump-link > div.truncate.text-main`（`is-copyable`，带复制图标），**真正下钻入口是 `@e1635`（VOM button「ECsku_1」）**。
- ⚠️ 前几次点击失败排查：`document.querySelectorAll("button")` 找不到文本 `ECsku_1`（VOM 的 button 角色是虚拟映射，真实节点是 `div.jump-link`）；`@e1635` 首次因「target not actionable / 指针移动」失效，改用 **`sync`→拿引用→立即 `click`（中间不插第二次 sync）** 成功。表头 `button "SellerSKU"`(`@e828`) 仅列标题、产品图片 `product-cell` 仅 hover 浮层，均非下钻入口。

### 7.2 `switch-detail` 组装源码 `S=R=>`（bundle 1173600 全文）
```js
S=R=>{
  const M=T(R),   // 该行运营负责人数组
        P=String(R.productSkuUserCodes||"").split(",").map(j=>j.trim()).filter(Boolean),
        B=M.length?P.slice(0,M.length):[],
        {currencyCode:W,...V}=f.value;   // 展开当前表单、剔除 currencyCode
  n("switch-detail",{
    ...V,
    platform: R.platform?[R.platform]:[],
    userAccount: R.userAccount?[R.userAccount]:[],
    skuSerchType:"productSku",
    skuSearchValue: R.sellerSku||"",
    skuSearchValueArr: R.sellerSku?[R.sellerSku]:[],
    operationManager: B,                       // 运营负责人按 productSkuUserCodes 拆分带入
    ...(W==="原币种" ? {currencyCode:W} : {})  // ★ 仅「原币种」才带 currencyCode；否则剔除让明细默认 RMB 生效
  })}
```
- ★ 与第 44 批负责人 tab 下钻（带 `operationManager:["EC_SYS"]`、币种「原币种」继承）一致的设计：**原币种才覆盖明细默认 RMB**；本批实测币种为 RMB（因切回汇总时被明细继承），故下钻后保持 RMB。

### 7.3 明细组件接收 `jumpParams`（bundle 1185991）
```js
// SellerSkuDetails（$be），props:{jumpParams:{}}，Ga("seller-sku-detail", wbe) 初始化
Ke(()=>r.jumpParams, S=>{ S && Object.keys(S).length &&
   Ze(()=>{ T(S), m(), s.value?.triggerSearch?.() }) }, {immediate:!0})
// T(S)：把 jumpParams 的 platform/userAccount/skuSerchType/skuSearchValue 等写入明细表单 i
// 另有：Ke(()=>i.value.userAccount, ...) 非单选店铺且 currencyCode==="原币种" 时自动改 RMB
```
- 即下钻 = 把汇总行参数灌入明细表单 → `triggerSearch()` 触发 `queryDetail`。

### 7.4 实测触发的请求（点击 `ECsku_1` 后，seq>311，共 5 个）
| seq | id | 端点 |
|---|---|---|
| 344 | n40 | `GET /mpf/api/common/settlement/sku-map/list` |
| 358 | n43 | `POST /mpf/api/seller-sku-group/queryDetail`（`ERR_ABORTED`） |
| 360 | n42 | `GET /mpf/api/common/settlement/sku-map/list` |
| 361 | n41 | `POST /mpf/api/fee-item/init-fee-item` |
| 367 | n44 | `POST /mpf/api/seller-sku-group/queryDetail`（成功 14818 B） |
- radio 自动切到**明细**（`0:false,1:true`），无需手动切视图。

### 7.5 下钻后页面状态（实测）
- `RADIO=0:false,1:true`、`CUR=RMB`、`SEARCHTYPE=SellerSKU`、搜索框 `INPUT:v=ECsku_1`（★ UI 确实被填入该行 SellerSKU）。
- 币种保持 RMB（非「原币种」时按 §7.2 剔除 `currencyCode`）。

### 7.6 详情响应全维度（同 §4.2，逐项记录在案）
`n44` → `data.data[]` 2 行（`groupTime` 总计 / 2026-11）× **92 字段**（17 汇总字段 + 75 动态 `fx*`/`fxm*` 列）+ `data.companyFees` **77 项**（含 `feeItemDescription` 全文，见 §9）。与手动切明细（radio）的 `n33` 响应**结构完全一致**（都是 14818 B、2 行、92 字段、77 费项）。

### 7.7 ★ 挂起：前端参数应用与真实请求不一致（与第 45 批仓库SKU 同构）
- bundle `S=R=>` 明确 `skuSearchValue:R.sellerSku` / `skuSearchValueArr:[R.sellerSku]`，明细组件 `T(S)`+`triggerSearch()` 也应用参数，UI 搜索框确实显示 `ECsku_1`；
- **但实测 2 个下钻 `queryDetail` 请求体（n43/n44）与手动切明细（n33）完全相同**：`inputOptionsConditionList:[{"inputType":"productSku","inputValue":[]}]` —— **`inputValue` 仍为空**，SKU 未进请求体。
- 演示环境 6 行数据 SellerSKU 全为 `ECsku_1`，无法从数据侧区分是否过滤；**如实留档，未擅自判定**（不排除前端 `triggerSearch` 时序/`ca()` 取值/快照覆盖等原因，需后续真实多 SKU 数据或用户确认）。

---

## 8. 导出 / 写操作 / 端点全量

### 8.1 本 tab 全部端点（抓包 13 个 + bundle 补充）
| # | 端点 | 域 | 用途 | 抓包次数 |
|---|---|---|---|---|
| 1 | `POST /mpf/api/seller-sku-group/queryPage` | MPF | 汇总主查询 | 3 |
| 2 | `POST /mpf/api/seller-sku-group/queryTotal` | MPF | 汇总合计 | 3 |
| 3 | `POST /mpf/api/seller-sku-group/queryDetail` | MPF | 明细/下钻查询 | 4 |
| 4 | `GET /mpf/api/common/settlement/sku-map/list` | MPF | **★ 本 tab 独有 SKU 映射值域（3 项）** | 5 |
| 5 | `GET /mpf/api/common/settlement/status/list` | MPF | 结算状态值域（3 项，隐藏控件用） | 1 |
| 6 | `POST /mpf/api/fee-item/init-fee-item` | MPF | 费项初始化（定时任务，运行时不应主动调） | 6 |
| 7 | `POST /hub/api/common/select/list` | HUB | 平台/币种/运营负责人值域（按 pageType） | 6 |
| 8 | `POST /hub/api/common/userAccount/list` | HUB | 店铺值域（按平台过滤） | 2 |
| 9 | `POST /hub/api/page-columns/getConfig` | HUB | 列配置（返回 `pageValue:null`） | 1 |
| 10 | `POST /hub/api/search-condition/get-view-plan-list` | HUB | 视图方案（返回 `[]`） | 2 |
| 11 | `POST /hub/api/page-columns/getHideZeroConfig` | HUB | 明细隐藏零值读（`data:false`） | 1 |
| 12 | `POST /hub/api/data-task/get-task-max-update-time` | HUB | 最后更新时间 | 1 |
| 13 | `GET /hub/api/common/platform/list` | HUB | 平台值域（`Ha()` 也从 #7 取） | 初始化 |
| 写/导出（bundle 补充，未实点） | `POST /mfc/api/page-columns/saveOrUpdateHideZeroConfig` | MFC | 隐藏零值写入（`q1e`） | — |
| | `POST /export/export/executeExport` | **HUB**（`Qi`） | 汇总/明细导出（另有 MFC 版 `q3`） | — |
- 前端函数：`F1e`(queryPage)/`G1e`(queryTotal)/`j1e`(queryDetail)/`q1e`(saveOrUpdateHideZeroConfig)/`Y1e`(getHideZeroConfig)/`Qi`(executeExport HUB)/`bT`(别名)。

### 8.2 导出枚举与提交体（bundle，均未真实点击）
- 汇总：`Qi({exportCondition: qt({...g, pageTotalType:h.value}), exportType:"SELLER_SKU_GROUP"})` → `window.postMessage({id:"downloadCenterHelper", data:R.data},"*")`（走下载中心）。
- 明细：`Qi({exportCondition:{...d.value, dimension: x==="2"?"settlementExportMoreDetail":null}, exportType:"SELLER_SKU_DETAIL"})`。
- 与第 3 tab 仓库SKU 的三枚举（`WAREHOUSE_SKU_GROUP` / `..._EC_FEE_ITEM_DETAIL` / `..._DETAIL`）不同：本 tab **2 枚举**（`SELLER_SKU_GROUP` / `SELLER_SKU_DETAIL`），明细更细维度靠 `dimension` 参数表达。

### 8.3 跨系统行为
- 本 tab **无**「设置负责人」类跨系统跳转（那是第 4 tab 负责人 tab 的 `AMAZON_OPERATE /set/listing_set`）。本 tab 所有动作均在本页/MPF-HUB-MFC 三域内。

---

## 9. 77 项费项字典全文（`queryDetail` 响应 `companyFees`）

> 字段：`ecFeeItemCode | ecFeeItemName | feeType | propertyName | feeItemDescription`（本批拿到全文）。与第 43/44/45 批同源，按 `feeType` 分组顺序一致。

**平台收入（14）**
| code | 名称 | propertyName | 描述(节选) |
|---|---|---|---|
| FX001 | 商品销售额 | fx001 | 不含税、不含运费的销售额，仅含商品实际销售金额（需扣除折扣和促销优惠） |
| FX002 | 商品退款 | fx002 | 因退货或取消订单产生的退款金额，需从商品销售额中扣除 |
| FX003 | 买家运费 | fx003 | 平台向买家收取的运费 |
| FX004 | 买家运费-退款 | fx004 | 平台向买家收取的运费退款 |
| FX005 | 平台补贴费 | fx005 | 平台提供的促销补贴（如优惠券、满减活动），可能用于抵扣卖家成本 |
| FX006 | 平台补贴费-退款 | fx006 | 平台提供的促销补贴的退款 |
| FX007 | 礼品包装 | fx007 | 买家支付的礼品包装服务费（如亚马逊 "Gift Wrap"） |
| FX008 | 礼品包装-退款 | fx008 | 买家支付的礼品包装服务费的退款 |
| FX009 | 促销折扣 | fx009 | 所有由卖家或平台承担的订单级折扣（满减/限时/会员专享价等） |
| FX010 | 促销折扣-退款 | fx010 | 订单级折扣的退款 |
| FX011 | 其他收入（订单级别） | fx011 | 结算报告中除商品销售额、运费等常规收入外的其他收入项目 |
| FX012 | 其他收入（订单级别）-退款 | fx012 | 其他收入项目的退款 |
| FX062 | 其他收入 | fx062 | 同上，其他收入项目 |
| FX063 | 其他收入-退款 | fx063 | 其他收入项目的退款 |

**出库成本（12）**
| FX013 采购成本 fx013 | FX014 采购运费 fx014 | FX015 采购税费 fx015 | FX016 头程运费 fx016 | FX017 头程税费 fx017 | FX018 采购成本-退货 fx018 | FX019 采购运费-退货 fx019 | FX020 采购税费-退货 fx020 | FX021 头程运费-退货 fx021 | FX022 头程税费-退货 fx022 | FX023 包材费用 fx023 | FX024 派送运费 fx024 |

**平台支出（29）**
| FX027 销售佣金 | FX028 销售佣金-退款 | FX029 其他交易费 | FX030 其他交易费-退款 | FX031 卖家运费 | FX032 卖家运费-退款 | FX033 仓储费用 | FX034 仓储费用-退款 | FX035 长期仓储费 | FX036 长期仓储费-退款 | FX037 其他仓储费 | FX038 其他仓储费-退款 | FX039 广告费 | FX040 广告费-退款 | FX041 推广成本 | FX042 推广成本-退款 | FX043 服务费 | FX044 服务费-退款 | FX045 其他支出（订单级别） | FX046 其他支出（订单级别）-退款 | FX047 其他支出 | FX048 其他支出-退款 | FX049 其他-未归类费用 | FX064 广告费（订单级别） | FX065 广告费（订单级别）-退款 | FX066 多渠道配送费 | FX068 退款管理费 | FX069 联盟佣金 | FX070 智能营销 |
> 各 `propertyName` 为 `fx027`…`fx070`（与 code 序号一致）；FX049 描述「无法明确归类的异常平台扣费，需人工核查」；FX066「履行站外订单时按件收取的物流处理费…旺季及偏远」；FX068/069/070 均标注「卫龙提出」。

**税费（11）**
| FX050 商品税 | FX051 商品税-退款 | FX052 运费税 | FX053 运费税-退款 | FX054 促销折扣税 | FX055 促销折扣税-退款 | FX056 其他税费（订单级别） | FX057 其他税费（订单级别）-退款 | FX058 其他税费 | FX059 其他税费-退款 | FX067 代扣代缴税款 |

**销/退货量（2）**
| FX060 销量 → `saleQuantity` | FX061 退货量 → `returnQuantity` |（描述「无」）

**线下费用（9，动态列 `fxm001~fxm009`）**
| FXM001 M_店铺成本 fxm001 | FXM002 M_仓库成本 fxm002 | FXM003 M_测试 fxm003 | FXM004 M_网红推广费 fxm004 | FXM005 M_营销活动 fxm005 | FXM006 M_税费 fxm006 | FXM007 M_仓储操作费 fxm007 | FXM008 M_尾程附加费 fxm008 | FXM009 M_RMA退货 fxm009 |

> **动态列与字典的对应**：`queryDetail` 行 92 字段中的 75 个动态列 = `fx001~fx024` + `fx027~fx059` + `fx062~fx070`（67 个 `fx*`）+ `fxm001~fxm009`（9 个）+ `saleQuantity`/`returnQuantity`（2 个，来自 FX060/061）。`fx025/fx026/fx060/fx061` 缺失（060/061 由专用量字段承担）。

---

## 10. 挂起项（如实留档，不替用户拍板、不改脚本）

1. **★ 品类（用户第 4 项）**：本 tab 两视图实测均**无**「运营一级品类/末级品类」下拉与查询条件，bundle SellerSKU 区间 0 命中；但全局 `s1e` 映射表含 `7/8` 分组、`select/list` 值域同源。是否沿用第 3 tab 仓库SKU 的品类口径、或仅记录「值域接口含品类分组」—— **待用户确认**（见 §6.3）。
2. **`select/list` 253 KB 大值域响应**：本批 6 次全 `state=unavailable`（debug 未捕获 body），`optionValue` 编码、是否真含品类分组、平台/币种/负责人完整编码未逐字拿到（与前批一致挂起）。
3. **下钻 SKU 参数未进请求体**：UI 填 `ECsku_1`、bundle 组装带 `skuSearchValue`，但 4 个 `queryDetail` 请求体 `inputValue:[]`（§7.7）；演示数据同为 `ECsku_1` 无法数据侧区分。
4. **导出**：`executeExport` 汇总/明细真实提交体、下载中心 `uniqueId`/`fileOssUrl` 链路**未实点**（仅 bundle 反查）；`dimension:"settlementExportMoreDetail"`（`x==="2"`）具体触发条件未实测。
5. **隐藏零值写入**：`saveOrUpdateHideZeroConfig` 提交体未实点（仅 bundle `q1e`，读默认 `false`）。
6. **状态控件**：`status` `show:!1` 未渲染，但 `status/list` 与 `settlementStatus` 请求体仍在；是否曾用/如何触发显示未验证。
7. **`skuMap` 隐藏控件**：`show:!1` 未渲染，但 `sku-map/list` 调 5 次、汇总请求体带 `skuMap:"1"`；「SKU关系未映射/已映射」实际筛选效果未实测（未点/无该 UI）。
8. **日期 4 项**：仅「结算日期」默认态实测，创建/发货/报告期间及「按天」未逐个点选实测（值来自 bundle 常量 + 下拉 UI 文本）。
9. **币种 7 项**：仅点开值域，「店铺非单选自动切 RMB」「walmart/ozon 强制报告期间」等联动未在本 tab 逐个实测（前批其它 tab 有旁证）。
10. **明细 92 vs 其它 tab 93 字段**：本 tab 无 `otherUnKnownType`、多 `ordercurrency`（小写重复）+ `returnQuantity`/`totalSaleQuantity`；`fx025/fx026/fx060/fx061` 缺失原因未从后端确认。
11. **明细默认筛选器 `wbe()` 的 `skuMap:void 0`**：明细请求体确实无 `skuMap`，与汇总 `skuMap:"1"` 的业务含义差异（明细是否不区分 SKU 映射）未确认。
12. **切回汇总币种被明细继承为 RMB**：实测 `radio 0` 但 `CUR=RMB`（非 `rbe()` 的「原币种」），属前端状态保留/快照行为，是否影响查询结果未单独验证。
13. **写操作**：本批**未真实提交任何写操作**（导出/隐藏零值写入/保存视图均未点）；`init-fee-item` 是定时任务（响应「无需进入页面手动调用」），运行时不应主动调。

---

## 集成状态

> **集成状态**：已纳入 `settle-compass` 运行时契约（v1.3.0）。归属键、意图识别卡与路由判定见 `skills/yecai-routing/references/capability-map.md`；导出枚举与下载链路见 `export-contract.md`。文中挂起项保持原状，不作运行时结论。