# D 结算利润 · 店铺（第 1 个 tab） 运行时契约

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
| 所属 tab | **店铺（第 1 个 tab）** |
| **归属键** | `/mpf/api/user-account/**`；`pageKey` 前缀 `settlement_store_*`（`store`） |
| 典型问法 / 关键词 | 各店铺结算利润 / 结算金额对比；按结算状态看店铺；点击某个店铺看它的结算明细；店铺维度损益与平台分布 |
| 易混淆点 | ★ **本 tab 结算状态 1/2/3 ≠ 第 6 tab 结算报告的对账状态 0~5**，严禁混用；「状态」是本 tab UI 真实渲染且进主查询 `settlementStatus` 的控件（其余 SKU tab 多为 `show:!1` 隐藏）；本 tab **无搜索 / 无品类 / 无运营负责人 / 无 skuMap**；汇总与明细是两套端点、两套默认币种、两套 `pageKey`，不可互相套用 |
| 与相邻 tab 边界 | vs 第 2/3 tab（SellerSKU / 仓库SKU 维度）；vs 第 6 tab（对账状态与写操作）；vs **C 域店铺 tab**（`/mpp/api` 预估毛利，图表概览页） |

**承载代表**：`yecai-settle-representative`（陆清源）—— `settle` / `both_settle` 只派他，**不得派盈致明**。

**挂起项**：文中标注「待确认 / 挂起 / 未实测 / 未真实提交」的条目**不作运行时结论**，遇到时如实说明未验证，不替用户拍板、不改路由脚本。


## 1. 功能定位与归属键（意图识别卡）

| 项 | 值 |
|---|---|
| 所属业务域 | **D / 结算利润 settle（`settle-compass`）**，归属键 `/mpf/api/**` |
| 菜单 tab | 「店铺」，结算利润七页签里的**第 1 个 tab**：**店铺** / SellerSKU / 仓库SKU / 负责人 / 订单汇总 / 结算报告 / 费用项目映射（页面默认停在「结算报告」，需手动切到店铺） |
| **归属接口前缀（硬键）** | **`/mpf/api/user-account/**`**，4 端点：`queryPage` / `queryTotal` / `queryDetail` / `queryCompanyFee`（**★ `queryCompanyFee` 本 tab 实测未调用，属第 5 tab 订单汇总的费项查询**，见 §8.1）；公共值域走 `/hub/api/**`，隐藏零值写入走 `/mfc/api/**` |
| 页面前端 | `settlement-profit.eccang.com`（Vite 独立前端，bundle `index2.js`）；入口免登链接 `home.eccang.com/entry/<code>/ERP/settlement_profit#/settlement-profit/index` |
| 数据域名 | `datacenter.eccang.com/mpf/api/**`（主）+ `datacenter.eccang.com/hub/api/**`（值域/列配置/导出）+ `mfc.eccang.com/mfc/api/**`（隐藏零值写入）；三域并存 |
| 前端常量 | `pageType` 汇总 `settlementUserAccountGroup`(`gE`) / 明细 `settlementUserAccountDetail`(`_E`)；列 `settlement_store_summary_columns`(`t1e`)；视图 `settlement_store_summary_view`(`r1e`) / **`settlement_store_details_view`(`n1e`，注意 `details` 带 s)**；隐藏零值 `settlement_store_detail_hide_zero`(`pE`)；导出 `USER_ACCOUNT_GROUP`(`a1e`) / `USER_ACCOUNT_DETAIL`(`i1e`)；组件名 `StoreSummary` |
| **典型问法/关键词** | 店铺维度的结算利润、某店铺赚了多少、按店铺看费项构成、某店铺的平台收入/出库成本/毛利/净利、ALIAS_xxx 的利润、店铺汇总/明细、店铺级结算利润报表、按结算状态筛店铺、各店铺对比 |
| **易混淆点（★ 高优先）** | ① **≠ C「多平台利润」的店铺维度**：C 是 `/mpp/api`（预估毛利），本功能是 `/mpf/api/user-account/**`（**实际结算利润**）；同一句「店铺」必须写明口径；② **归属键是 `user-account` 但 pageKey 是 `settlement_store_*`**（`store`），勿写成 `settlement_user_account_*`；③ **≠ 第 2 tab「SellerSKU」**（`/mpf/api/seller-sku-group/**`，带 `-group`、3 项搜索、SKU 映射隐藏控件）、**≠ 第 3 tab「仓库SKU」**（`/mpf/api/warehouse-sku/**`，一级/末级品类下拉、2 项搜索）、**≠ 第 4 tab「负责人」**（`/mpf/api/manager/**`，运营负责人分组）——本 tab **无搜索/无品类/无负责人**；④ **≠ 第 5 tab「订单汇总」**（`/mpf/api/order-summary/**`，逐订单行 + 订单号详情 4 tab，且 `queryCompanyFee` 归它用）；⑤ **≠ 第 6 tab「结算报告」**（`/mpf/api/report/**` + `task/*`，账单流水 + 对账状态机 0~5）；⑥ **★ 本 tab「状态」= 结算状态 3 项（1/2/3）**（`GET /mpf/api/common/settlement/status/list`），与第 6 tab 对账状态 0~5 **完全不同**，但**本 tab 状态是 UI 真实渲染 + 进主查询**（前三分组 tab 都是隐藏控件）；⑦ **★ 净利字段名 `profit` / `profitRatio`**（≠ 订单汇总的 `netProfit`），响应含 **`otherUnKnownType`（未知分组）**，列定义有「未知分组」实列；⑧ **★ 点击「店铺」下钻真正入口是店铺列 `div.jump-link.truncate`（店铺别名 `ALIAS_xxx`）**，非表头、非平台列；⑨ 店铺名显示为**别名** `ALIAS_xxx`（`userAccountAlias` 字段），真实账号在 `userAccount` 字段 |
| **与相邻 tab 边界** | 店铺/SellerSKU/仓库SKU/负责人 = 按维度**分组汇总**（本 tab 按 **店铺 + 平台** 分组）；订单汇总 = 逐订单行；结算报告 = 账单原始流水 + 对账动作；费用项目映射 = 费项字典配对。用户问「某店铺 / 各店铺结算利润对比 / 按结算状态看店铺」→ 本 tab；问「某 SellerSKU / SKU 映射」→ 第 2 tab；问「某仓库SKU/某品类利润多少」→ 第 3 tab；问「按运营负责人看利润」→ 第 4 tab；问「某订单号」→ 第 5 tab；问「执行对账/导入账单」→ 第 6 tab |

---

## 2. 页面结构与初始化请求

- 顶部业务菜单：利润报表 / 市场归属设置 / 品类分析 / 线下费用导入 / **结算利润**；功能 tab 栏七个（见 §1）。
- **★ 双子视图 radio（用户要求分开归纳）**：`汇总`（value=`0`，默认 checked）/ `明细`（value=`1`）。二者**端点、pageType、pageKey、默认币种、请求体、表格形态、导出枚举、参数组装函数全部不同**，详见 §3 / §4 / §5，严禁互相套用。
- **查询区（`form` 实测 7 个子块，汇总与明细结构相同、仅 `select/list` 的 pageType 与默认币种不同）**：
  | 顺序 | 块 class | 控件 | 默认(汇总) | 值域来源 |
  |---|---|---|---|---|
  | 0 | `ant-radio-group` | 汇总/明细 双子视图 | 汇总(0) | — |
  | 1 | `div.platform` | 自定义 `div.selectBox` 多选 popover | `aliexpress` | `GET /hub/api/common/platform/list` + `select/list` optionType=1 → `Ha(gE)` |
  | 2 | `div.userAccount` | 自定义 `div.selectBox` 多选 popover | 空（placeholder「店铺」） | `POST /hub/api/common/userAccount/list` 按平台过滤 → `Qn(e())`，`dependency:["platform"]` |
  | 3 | `div.currencyCode` | antd Select **单选**（input `form_item_currencyCode`） | **原币种** | `select/list` optionType=4 → `eo(gE)`，7 项 |
  | 4 | **`div.status`** | 自定义 `div.selectBox` 多选 popover（**★ UI 真实渲染**） | 空（placeholder「状态」） | `Ao()` → `GET /mpf/api/common/settlement/status/list` 3 项（**用户第 8 项**） |
  | 5 | `div.dateType` | `scm_new_CompactSelect`：左 antd Select（日期类型 `rc_select_6`）+ 右 `scm-range-picker` 月区间 | **结算日期 + 按月 + 上一个月**（`2026-11 → 2026-11`） | 前端常量 4 项 |
  | 6 | 按钮块 | 保存视图 / **搜索** / **重置** | — | — |
  - **★ 本 tab 没有隐藏 `show:!1` 查询控件**（对比：SellerSKU 有隐藏 `status`/`skuMap`，仓库SKU 状态 UI 未渲染）——`status` 在两视图都真实渲染（`form.querySelectorAll("div.status").length === 1`），无搜索框、无运营负责人、无 `warehousePcName1/3` 品类、无 `skuMap`。
- 表格上方操作条：最后更新提示（问号说明，正文见 §3.5 使用场景）/ **导出**（枚举 `USER_ACCOUNT_GROUP` / `USER_ACCOUNT_DETAIL`）/ **自定义列**；明细视图另有 **☑ 勾选后，隐藏数额为 0 的行**。
- **切到本 tab 触发的初始化/联动接口（实测 14 个业务请求，seq 39~91）**：
  `POST /hub/api/page-columns/getConfig`（`{"pageKey":"settlement_store_summary_columns"}`）、`POST /hub/api/common/select/list`（**×2**，均 `{"pageType":"settlementUserAccountGroup"}`）、`POST /hub/api/search-condition/get-view-plan-list`（`{"pageKey":"settlement_store_summary_view"}`）、`POST /hub/api/data-task/get-task-max-update-time`（`{"taskCode":""}`）、`POST /mpf/api/fee-item/init-fee-item`（×2，body `{}`）、**`GET /mpf/api/common/settlement/status/list`**（+ OPTIONS，状态值域）、`POST /hub/api/common/userAccount/list`（`{"selectOptionsConditionList":[{"selectType":"platform","selectValue":["aliexpress"]}]}`）、`POST /mpf/api/user-account/queryPage` / `queryTotal`（各 ×2，第一组 `ERR_ABORTED`、第二组成功 n13/n14，**请求体完全相同**）。
  - 注：完整抓包共 **3 组 queryPage + 3 组 queryTotal + 4 组 queryDetail**；页面整体初始化（未切 tab 时默认停在结算报告 tab）的 `platform/list` / `report/page` 等**不属于本 tab 契约**，不要混入。
- **★ 切「明细」或「点击店铺下钻」时新增（两视图独立初始化，互不复用）**：
  `POST /hub/api/common/select/list` **`{"pageType":"settlementUserAccountDetail"}`**（×2，与汇总的 `settlementUserAccountGroup` 分开）、`POST /hub/api/search-condition/get-view-plan-list` `{"pageKey":"settlement_store_details_view"}`（响应 `data:[]`）、`POST /hub/api/page-columns/getHideZeroConfig` `{"pageKey":"settlement_store_detail_hide_zero"}`（响应 `data:false`）、`POST /mpf/api/user-account/queryDetail`（×2，其中 1 个 `ERR_ABORTED`）、神策埋点 `POST prod-sensor.ecgtool.com/`（`$WebClick`）、`POST /mpf/api/fee-item/init-fee-item`、`POST /hub/api/common/userAccount/list`。
- **★ 点开 5 个下拉（币种/状态/日期类型/平台/店铺）实测 0 个新请求**（总请求数保持 14），值域一次拉全、纯前端渲染（同第 41/43~46 批）。

---

## 3. 【汇总视图】独立归纳（radio=0）

### 3.1 端点与主查询契约（实测请求体全文，`n11/n13`）
`POST datacenter.eccang.com/mpf/api/user-account/queryPage`（`queryTotal` 同体，仅换端点）
```json
{"pageNo":1,"pageSize":20,
 "selectOptionsConditionList":[
   {"selectType":"platform","selectValue":["aliexpress"]},
   {"selectType":"userAccount","selectValue":[]},
   {"selectType":"settlementStatus","selectValue":[]}],
 "timeCondition":{"timeType":"settlementTime","startTime":"2026-11-01 00:00:00","endTime":"2026-11-30 23:59:59"},
 "currencyCode":"原币种","sortField":"","sortOrder":"desc","pageTotalType":1}
```
- **仅 3 个 `selectType`**（`platform` / `userAccount` / **`settlementStatus`**）——★ 状态直接进主查询条件，与前三分组 tab 不同。
- `timeCondition` 用 **`timeType`**（日期类型值），**无 `dateType`**（`dateType:"month"` 只在明细视图出现，见 §4.1）。
- 参数组装源码 `m1e(e,t)`（bundle 1144900）：`currencyCode:e.currencyCode||"原币种"`、`sortField/sortOrder` 由表格排序传入、`pageTotalType:1` 固定、末尾 `pageSize:e.pageSize||20`。
- `queryTotal` 与 `queryPage` **请求体完全相同**（仅换端点路径）。

### 3.2 响应字段（`n13` / `queryTotal n14` 实测）
- `queryPage`：`data` = `{records, pageNo, pageSize, total}`，实测 **3 行 × 19 字段**：
  `platform, platformName, userAccount, userAccountAlias, orderCurrency, orderCurrencySymbol, saleQuantity, returnQuantity, settlementAmount, platformIncome, outboundCost, offlineCost, grossProfit, grossProfitRate, tax, platformOut, otherUnKnownType, profit, profitRatio`。
  - **★ 净利字段 `profit` / `profitRatio`**（≠ 订单汇总 `netProfit`）；含 **`otherUnKnownType`（未知分组）** 且列定义有实列；店铺名 `userAccountAlias`（`ALIAS_xxx`），真实账号 `userAccount`。
- `queryTotal`：**15 合计字段**（`orderCurrency, orderCurrencySymbol, saleQuantityTotal, returnQuantityTotal, settlementAmountTotal, platformIncomeTotal, outboundCostTotal, grossProfitTotal, grossProfitRateTotal, taxTotal, platformOutTotal, offlineCostTotal, otherUnKnownTypeTotal, profitTotal, profitRatioTotal`）。

### 3.3 列定义 `g_`（bundle 1135488 全文，16 列 / UI 显示 14 列）
| # | 列 | field | 备注 / tips |
|---|---|---|---|
| 1 | 店铺 | `userAccountAlias` | `fixed:"left"`，slot `userAccount`（可点击下钻，见 §7）+ `footerTotal` |
| 2 | 平台 | `platform` | 左对齐 |
| 3 | 销量 | `saleQuantity` | tips「取值【订单汇总】的销量」 |
| 4 | 退货量 | `returnQuantity` | tips「取值【订单汇总】的退货量」 |
| 5 | **币种** | `orderCurrency` | **`visible:!1` 隐藏列** |
| 6 | 结算金额 | `settlementAmount` | tips「结算金额=平台收入+税费+平台支出+未知分组」 |
| 7 | 平台收入 | `platformIncome` | tips「合计所有平台收入费用金额」 |
| 8 | 出库成本 | `outboundCost` | tips「合计所有出库费用成本」 |
| 9 | **线下费用** | `offlineCost` | **`visible:!1` 隐藏列**（无 tips） |
| 10 | 毛利 | `grossProfit` | tips「毛利=平台收入+出库成本+线下费用」 |
| 11 | 毛利率 | `grossProfitRate` | tips「毛利率=毛利/平台收入*100%」 |
| 12 | 税费 | `tax` | tips「合计所有税费项目金额」 |
| 13 | 平台支出 | `platformOut` | tips「合计所有平台支出费用金额」 |
| 14 | **未知分组** | `otherUnKnownType` | tips「合计所有未配对项目的金额」（★ 本 tab 显式成列） |
| 15 | 净利润 | `profit` | tips「净利润=毛利+税费+平台支出+未知分组」 |
| 16 | 净利率 | `profitRatio` | tips「净利率=净利润/平台收入*100%」 |
- 隐藏/比率列常量：`Q_e=["saleQuantity","returnQuantity","grossProfitRate","profitRatio"]`、`e1e=["saleQuantity","returnQuantity"]`。
- UI 表头实测（T0）：`店铺 | 平台 | 销量 | 退货量 | 结算金额 | 平台收入 | 出库成本 | 毛利 | 毛利率 | 税费 | 平台支出 | 未知分组 | 净利润 | 净利率`（14 列，与隐藏 2 列吻合）；页脚有「所有页总计」行。

### 3.4 默认筛选器 `y1e()`（bundle 1145630）
```js
y1e=()=>{const e=Ye().subtract(1,"month").format("YYYY-MM");
  return{platform:[],userAccount:[],currencyCode:"原币种",status:[],dateType:"settlementTime",
         pickerType:"month",startDate:e,endDate:e}}
```
`rd=["platform","userAccount","currencyCode","status","dateType","pickerType","startDate","endDate"]`（保存视图字段）。
- 表单字段 `status` → 请求体 `selectType:"settlementStatus"`；`dateType` → `timeCondition.timeType`；`pickerType` → 按天/按月。
- **保存视图实测**（`get-view-plan-list` n2）：`{"currencyCode":"原币种","status":["1"],"dateType":"settlementTime","pickerType":"month","startDate":"2026-08","endDate":"2026-08"}` —— 证实状态在表单里叫 `status`、值 `"1"`。
- 日期默认值函数 `o1e(e)`（bundle 1138043）：`date` → 近 7 天（`subtract(6,"day")`~今天），`month` → 上一个月。

### 3.5 使用场景 `Q3`（页面问号说明全文，bundle 1142207 源码级）
> **使用场景**：统计每个店铺的收入、成本、费用，算出店铺级结算利润。
> **数据来源**（包括 3 类数据源）：① **平台账单**：通过匹配平台费项，将其归集至对应易仓费项，并汇总至【订单汇总】和【店铺】模块；② **多平台利润**：通过匹配订单，获取对应的出库成本及退货入库成本；③ **线下费用导入**：通过费用维度，将自定义费用项分摊到对应的 SKU。
> **数据权限**：限制用户可访问的店铺数据。
> **更新频率**：数据源更新后，同步刷新。
> **币种转换**：取【汇率管理】的汇兑关系，按付款当天的汇率换算。
> **数据范围**：最早可查 2025 年 5 月 1 日创建的订单；手工创建此前账单，仅汇总账单金额至【订单汇总】和【店铺】模块，但不含出库及退货入库成本。

---

## 4. 【明细视图】独立归纳（radio=1）

### 4.1 端点与请求体（与汇总 6 处硬差异，`n24/n25` 实测全文）
`POST /mpf/api/user-account/queryDetail`
```json
{"selectOptionsConditionList":[
   {"selectType":"platform","selectValue":["aliexpress"]},
   {"selectType":"userAccount","selectValue":[]},
   {"selectType":"settlementStatus","selectValue":[]}],
 "timeCondition":{"timeType":"settlementTime","startTime":"2026-11-01 00:00:00","endTime":"2026-11-30 23:59:59","dateType":"month"},
 "currencyCode":"RMB","pageNo":1}
```
- 差异：① 端点 `queryDetail`（**无 `queryTotal`**）；② `timeCondition` **多 `dateType:"month"`**；③ 默认币种 **RMB**；④ **仅 `pageNo:1`**（无 `pageSize`/`sortField`/`sortOrder`/`pageTotalType`）；⑤ `select/list` pageType `settlementUserAccountDetail`；⑥ 参数组装函数 `O1e`（≠ 汇总 `m1e`），`x1e=e=>e==="date"?"day":"month"`。
- 明细 3 个 `selectType` 与汇总**完全相同**（含 `settlementStatus`）—— 状态在两视图都生效。

### 4.2 响应全维度（`n25` / `n33` 实测 14868 字节）
- `data` = `{data:[...], companyFees:[...]}`。
- `data.data[]`：**2 行**（`groupTime` = `总计` / `2026-11`）**× 93 字段**：
  - `currencyCode, groupTime, totalSaleQuantity, saleQuantity, returnQuantity, platformIncome, outboundCost, offlineCost, grossProfit, grossProfitRate, tax, platformOut, otherUnKnownType, profit, profitRatio, orderCurrency, orderCurrencySymbol, ordercurrency`（17 个汇总字段）；
  - **75 个动态费项列**：`fx001~fx024, fx027~fx059, fx062~fx070`（66 个 `fx*`）+ `fxm001~fxm009`（9 个线下费用 `fxm*`）。注意 `fx025/fx026/fx060/fx061` 不在动态列（FX060/061 是销量/退货量，映射到 `saleQuantity`/`returnQuantity`）。
- `companyFees`：**77 项费项字典**（见 §9 全文），`feeType` 分布 = 平台收入 14 / 出库成本 12 / 平台支出 29 / 税费 11 / 销·退货量 2 / 线下费用 9；每项含 `ecFeeItemCode` / `ecFeeItemName` / `feeType` / `propertyName`（= 动态列名）/ `feeItemDescription`。

### 4.3 表格形态
纵向透视 **「费项 | 总计 | 2026-11（期间）」**，按费项分组树展开（销量→平台收入→商品销售额/商品退款/买家运费…→出库成本→采购成本/采购运费/…→税费→平台支出→…→线下费用→净利润），带 **¥ 符号**（RMB 口径），与汇总的横向行列表完全不同。
- 列分组源码（bundle 1152100）：`毛利` 子项 tips「毛利=平台收入+出库成本+线下费用」、`毛利率`、`税费`(feeType 税费)、`平台支出`(feeType 平台支出)、**`未知分组`**(`otherUnKnownType`)、`净利润` 子项 tips「净利润=毛利+税费+平台支出+未知分组」+`净利率`。

### 4.4 默认筛选器 `S1e()`（bundle 1152880）
```js
S1e=()=>{const e=Ye().subtract(1,"month").format("YYYY-MM");
  return{platform:[],userAccount:[],currencyCode:"RMB",status:[],dateType:"settlementTime",
         pickerType:"month",startDate:e,endDate:e}}
```
（与汇总 `y1e()` **仅 `currencyCode` 不同**：原币种 → RMB。）

### 4.5 隐藏零值契约（读实测 / 写 bundle）
- 读：`POST /hub/api/page-columns/getHideZeroConfig` `{"pageKey":"settlement_store_detail_hide_zero"}` → 实测 `data:false`（默认不隐藏）。
- 写：`POST /mfc/api/page-columns/saveOrUpdateHideZeroConfig`（bundle `Z_e`/`q1e`，**未真实点击提交**）。
- 明细视图表格上方有 **☑ 勾选后，隐藏数额为 0 的行**（汇总视图无此控件）。

### 4.6 明细导出（bundle，未实点）
`Qi({exportCondition:{...d.value, dimension:x==="2"?"settlementExportMoreDetail":null}, exportType:i1e})` → `window.postMessage({id:"downloadCenterHelper",data:R.data},"*")`（bundle 1159783）。

---

## 5. ★ 汇总 / 明细硬差异对照表（用户要求「分开归纳、不要相互影响」）

| 维度 | 汇总 (radio=0) | 明细 (radio=1) |
|---|---|---|
| 主端点 | `POST /mpf/api/user-account/queryPage` + `queryTotal` | **`POST /mpf/api/user-account/queryDetail`**（无 queryTotal） |
| `select/list` pageType | `settlementUserAccountGroup`(`gE`) | **`settlementUserAccountDetail`(`_E`)** |
| 列配置 pageKey | `settlement_store_summary_columns`(`t1e`) | 明细用费项分组树，无独立 columns getConfig |
| 视图 pageKey | `settlement_store_summary_view`(`r1e`) | **`settlement_store_details_view`(`n1e`)** |
| 隐藏零值 pageKey | —（无控件） | `settlement_store_detail_hide_zero`(`pE`) |
| 默认筛选器 | `y1e()`：**原币种** | `S1e()`：**RMB** |
| 参数组装函数 | `m1e(e,t)` | `O1e(e)`（`x1e` 转 day/month） |
| 请求体 | 分页 `pageNo/pageSize` + `sortField/sortOrder` + `pageTotalType:1`；`timeCondition` **无 `dateType`** | **仅 `pageNo:1`**；`timeCondition` **带 `dateType:"month"`** |
| 3 个 `selectType` | `platform`/`userAccount`/`settlementStatus` | **完全相同**（状态两视图都生效） |
| 响应 | 3 行 × 19 字段（横向行列表）+ 15 合计字段 | 2 行（`groupTime` 总计/期间）× **93 字段** + **77 项 `companyFees`** |
| 表格形态 | 横向 **16 列定义**（UI 14 列 + 隐藏 `orderCurrency`/`offlineCost`），店铺 fixed 左列 | 纵向「费项 \| 总计 \| 期间」透视分组树（¥ 符号） |
| 导出枚举 | `USER_ACCOUNT_GROUP`(`a1e`) | `USER_ACCOUNT_DETAIL`(`i1e`)（带 `dimension`） |
| 隐藏零值控件 | 无 | **有「隐藏数额为 0 的行」** |
| 使用场景说明 | 有（§3.5） | 复用同说明 |

连 `select/list` pageType、pageKey、默认筛选器、参数组装函数、导出枚举都各自独立，落手册时须**各写一张意图识别卡**。

---

## 6. 查询条件逐项契约（用户点名 7 类全覆盖）

### 6.1 ① 店铺真实接口 / ⑤ 平台 / ⑥ 店铺接口
- **① 店铺真实接口（归属键）**：`POST /mpf/api/user-account/queryPage` + `queryTotal`（汇总）、`queryDetail`（明细），详见 §3.1 / §4.1。4 端点定义里 `queryCompanyFee` **本 tab 未调用**（属第 5 tab 订单汇总）。
- **⑤ 平台接口**：`GET /hub/api/common/platform/list`（全量平台值域）+ `select/list` `optionType=1→platform` → `Ha(gE)`；UI 多选 popover，实测浮层 `全选/aliexpress/aliexpresscn/amazon/amazonvc/ascp/b2c/...`（页面 ctx 里 30+ 平台代码：amazonvc/ascp/coupang/ebay/gigacloud/homedepot/kogan/lowes/m2c/manomano/mercado/mercadocbt/ozon/semitemu/shein/shopify/shoplazza/shopline/temu/tiktok/walmart/wayfairnew/wildberries/woo/yandex…）。
- **⑥ 店铺接口**：`POST /hub/api/common/userAccount/list` body `{"selectOptionsConditionList":[{"selectType":"platform","selectValue":["aliexpress"]}]}` → 实测 **9 项**（`HT-01`→`HATITUO01`、`aliexpress_test_01/02`、`eccang_01`…）；`dependency:["platform"]`、`clearOnDependencyChange:!1`、切平台过滤重取；点开下拉 **0 新请求**。

### 6.2 ② 币种是接口（7 项）
- `POST /hub/api/common/select/list` `{"pageType":"settlementUserAccountGroup"}`（汇总）/ `{"pageType":"settlementUserAccountDetail"}`（明细），`optionType=4→currency` → `eo(pageType)`；UI 单选 antd Select **7 项：原币种 / RMB / USD / EUR / GBP / JPY / AUD**（与用户描述完全一致）；点开下拉 **0 新请求**（值域一次拉全）。
- ⚠️ 大值域响应 `state=unavailable`（253 KB，与前几批一致的挂起项，见 §10）。

### 6.3 ③ 多种日期查询条件（4 项 + 按天/按月）
- 控件 `div.dateType` = `scm_new_CompactSelect`（左日期类型下拉 + 右 `scm-range-picker` 月区间）。
- **日期类型 4 项**（bundle 1144115 `leftOptions.options` 全文）：
  `结算日期 settlementTime` / `创建日期 createTime` / `发货日期 shippingTime` / `报告期间 settlementRange`，均带 `rangeFields:["startDate","endDate"]`。
- **★ walmart/ozon 联动**（bundle `zb(e,t,r)` @1139248）：`hE(t)?e.dateType="settlementRange":hE(r)&&e.dateType==="settlementRange"&&(e.dateType="settlementTime")` —— 单选 walmart/ozon 时**强制「报告期间」**，取消时回落「结算日期」（同第 44 批负责人 tab）。
- 按天/按月：`pickerType` = `date`（近 7 天）/ `month`（上月），`o1e()`；明细请求体把这个转成 `timeCondition.dateType` = `day`/`month`。

### 6.4 ⑦ 汇总 / 明细分开
见 §3 / §4 / §5，已拆成两个独立章节 + 硬差异对照表，互不串台。

### 6.5 ⑧ 状态（★ 本 tab 最重要差异，用户本批新增点名）
- **UI 真实渲染**：`div.status` 自定义 `div.selectBox` 多选 popover（placeholder「状态」），**汇总/明细两视图都在**（非 `show:!1` 隐藏控件，与第 2/3/4 tab 相反）。
- **值域接口**：`GET /mpf/api/common/settlement/status/list`（实测 `n8`，`Ao()` 带缓存 `dv`，映射 `optionLabel→label` / `optionValue→value`）→ **3 项**：
  `已发货已结算("1")` / `已发货未结算("2")` / `已结算未发货("3")`；UI 浮层实测 `全选 / 已发货已结算 / 已发货未结算 / 已结算未发货` + 「按住 shift 可以快速多选」。
- **进主查询**：请求体 `selectOptionsConditionList` 第三项 `{"selectType":"settlementStatus","selectValue":...}`（`Ne(e.status||[])`），汇总/明细**都有**；保存视图里字段名是 `status`（如 `"status":["1"]`）。
- **★ 与第 6 tab「对账状态」严格区分**：本 tab 是结算状态 3 项（1/2/3），第 6 tab 是 `xT` 对账状态 6 项（0 未对账/1 对账中/2 成功/3 失败/4 强制成功/5 重新对账），**严禁套用**；本 tab 的 `status/list` 与订单汇总 tab（第43批）同源同 3 项值域。

### 6.6 本 tab 明确「没有」的控件（对比前三分组 tab，如实记录）
| 控件 | SellerSKU(第2) | 仓库SKU(第3) | 负责人(第4) | **店铺(第1)** |
|---|---|---|---|---|
| 搜索类型输入框 | 3 项 `nbe` | 2 项 `rwe` | 无 | **无** |
| 运营一级/末级品类下拉 | 无 | **有**（optionType 7/8） | 无 | **无** |
| 运营负责人下拉 | 明细隐藏/汇总有 | 无 | 有 | **无** |
| SKU 映射 `skuMap` | **有**（隐藏） | 无 | 无 | **无** |
| **状态下拉 UI 渲染** | 隐藏 `show:!1` | **UI 未渲染** | 隐藏/值域有 | **★ UI 真实渲染 + 进主查询** |

- 用户本批编号**跳过 4**（前几批第 4 项是「运营一级/末级品类」或「运营负责人」），与此吻合——本 tab 确实无品类/无负责人/无搜索框。**未擅自补控件**。

### 6.7 `select/list` 值域一次拉全 + optionType 映射表（bundle 源码级）
`Il(pageType)` 调 `select/list` 返回 `selectVoList` 按 `optionType` 分组，映射表 `s1e`（全局，与前几批同一张）：
`1→platform`(Ha) / `4→currency`(eo) / `5→operationManager`(Lg) / `7→categoryLevel1`(K3) / `8→categoryLevel3`(X3) / `12→orderType`(u1e) / `16→isMerge`(c1e) / `multiChannelDelivery`(f1e)。
本 tab 实际只用 `platform` 与 `currency` 两组；`status` **不走 `select/list`**，走独立 `status/list`（`Ao()`）。

### 6.8 参数组装源码全文（汇总 `m1e` / 明细 `O1e`，bundle）
```js
// 汇总 m1e(e,t) @1144900
=(e,t)=>{const r=m1e(e.pickerType),n=e.startDate??e.date?.[0],a=e.endDate??e.date?.[1];
 return{selectOptionsConditionList:[
   {selectType:"platform",selectValue:Ne(e.platform||[])},
   {selectType:"userAccount",selectValue:Ne(e.userAccount||[])},
   {selectType:"settlementStatus",selectValue:Ne(e.status||[])}],
  timeCondition:{timeType:e.dateType||"settlementTime",startTime:cr(n,"start",r),endTime:cr(a,"end",r)},
  currencyCode:e.currencyCode||"原币种",sortField:t?.sortField??e.sortField??"",sortOrder:t?.sortOrder?...,pageSize:e.pageSize||20}}
// 明细 O1e(e) @1154900（x1e: date→day / 其它→month）
const t=x1e(e.pickerType),r=e.startDate??e.date?.[0],n=e.endDate??e.date?.[1];
return{selectOptionsConditionList:[...同上3项...],
 timeCondition:{timeType:e.dateType||"settlementTime",startTime:cr(r,"start",t),endTime:cr(n,"end",t),dateType:t},
 currencyCode:e.currencyCode||...}
```

---

## 7. ★ 点击「店铺」下钻详情（用户强调「所有维度和记录都要记录在案」）

### 7.1 入口（实测）
汇总表格**店铺列** `div.jump-link.truncate`（店铺别名文本，如 `ALIAS_5dc5d00c2a0e008`，VOM `@e1424 button "ALIAS_..."`）。TD 结构：
`<td class="vxe-body--column col_370"><div class="vxe-cell"><div class="jump-link truncate">ALIAS_5dc5d00c2a0e008</div></div></td>`。
- 表头 `button "店铺"`、平台列 `button "aliexpress"` **不是**下钻入口；3 行数据各有 1 个 `jump-link`。
- 列定义 `field:"userAccountAlias"`，`slots:{default:"userAccount",footer:"footerTotal"}` —— 渲染 slot 里绑定了点击。

### 7.2 `switch-detail` 组装源码 `L=k=>`（bundle 1148391 全文）
```js
L=k=>{const{currencyCode:R,...M}=d.value;
  n("switch-detail",{
    ...M,
    platform:k.platform?[k.platform]:[],          // 该行平台收窄为单选
    userAccount:k.userAccount?[k.userAccount]:[], // 该行店铺收窄为单选
    ...R==="原币种"?{currencyCode:R}:{}          // ★ 仅原币种才带 currencyCode，否则剔除让明细默认 RMB 生效
  })}
```
- 与第 2/3 tab 的 `S=M=>` / `S=R=>` 同构，但**本 tab 没有搜索框**，故不带 `searchValue`/`skuSearchValue`，只带 `platform` + `userAccount`。

### 7.3 实测触发的请求（点击 `ALIAS_5dc5d00c2a0e008` 后，seq>268，共 3 个）
`POST /mpf/api/user-account/queryDetail`（n32 `ERR_ABORTED` + n33 成功）、`POST /mpf/api/fee-item/init-fee-item`（n31）。
- **注意**：与手动切明细（12 个新请求）不同，下钻只发 3 个 —— 因为值域/列配置/视图在切明细时已初始化过、组件复用（本次是在明细↔汇总来回切之后点的）。

### 7.4 下钻后页面状态（实测）
- radio 自动切 **明细（1:true）**；币种 **RMB**（本次从明细切回汇总时币种被继承为 RMB，故按 `L=k=>` 剔除了 `currencyCode`，明细默认 RMB 生效 —— 与前几批「非原币种剔除」一致）。
- 表格变为纵向「费项 | 总计 | 2026-11」透视（同 §4.3）。

### 7.5 详情响应全维度（同 §4.2，逐项记录在案）
`n33` 响应 **14868 字节**：`data.data[]` **2 行**（`groupTime` 总计/2026-11）× **93 字段**（17 汇总 + 66 `fx*` + 9 `fxm*`）+ **`companyFees` 77 项**（含 `feeItemDescription` 全文，见 §9）。

### 7.6 ★ 挂起：下钻参数未进请求体（与第 45/46 批同构）
- bundle `L=k=>` 明确把该行 `platform`/`userAccount` 灌入 `switch-detail`；但**实测 n32/n33 两个 `queryDetail` 请求体仍为** `{"selectType":"platform","selectValue":["aliexpress"]},{"selectType":"userAccount","selectValue":[]}` —— **`userAccount` 为空数组**，与手动切明细的请求体完全相同。
- 与第 45 批（仓库SKU 下钻 `inputValue:[]`）、第 46 批（SellerSKU 下钻 `inputValue:[]`）**完全同构**：演示数据 3 行都是 `aliexpress` 平台、店铺为空筛选无法从数据侧区分；前端参数应用与真实请求不一致，**如实留档不拍板、不改脚本**。

---

## 8. 导出 / 写操作 / 端点全量

### 8.1 本 tab 全部端点（抓包 11 个业务端点 + bundle 补充）
| 端点 | 方法/域 | 用途 | 实测 |
|---|---|---|---|
| `/mpf/api/user-account/queryPage` | POST MPF | 汇总主查询 | ×3 |
| `/mpf/api/user-account/queryTotal` | POST MPF | 汇总合计 | ×3 |
| `/mpf/api/user-account/queryDetail` | POST MPF | 明细/下钻 | ×4 |
| `/mpf/api/user-account/queryCompanyFee` | POST MPF | **bundle 定义但本 tab 未调用**（第 5 tab 订单汇总费项明细用） | 0 |
| `/mpf/api/common/settlement/status/list` | GET MPF | **状态值域 3 项** | ×1（+OPTIONS） |
| `/mpf/api/fee-item/init-fee-item` | POST MPF | 费项初始化（已改定时任务，响应「无需手动调用」） | ×6 |
| `/hub/api/common/platform/list` | GET HUB | 平台值域 | 页面初始化（非本 tab 独立调） |
| `/hub/api/common/userAccount/list` | POST HUB | 店铺值域（按平台过滤） | ×2 |
| `/hub/api/common/select/list` | POST HUB | 币种/平台值域（两 pageType 各 ×2） | ×4 |
| `/hub/api/page-columns/getConfig` | POST HUB | 汇总列配置 | ×1 |
| `/hub/api/search-condition/get-view-plan-list` | POST HUB | 保存视图列表 | ×2 |
| `/hub/api/data-task/get-task-max-update-time` | POST HUB | 最后更新时间 | ×1 |
| `/hub/api/page-columns/getHideZeroConfig` | POST HUB | 读隐藏零值配置 | ×1 |
| `/export/export/executeExport` | POST **HUB**(`Qi`/`bT`) 或 **MFC**(`q3`) | 导出 | 未实点 |
| `/mfc/api/page-columns/saveOrUpdateHideZeroConfig` | POST MFC(`Z_e`/`q1e`) | 写隐藏零值 | 未实点 |
| `/hub/api/page-columns/saveOrUpdateConfig` | POST HUB(`ST`) / MFC | 保存列配置 | 未实点 |

### 8.2 导出枚举与提交体（bundle，均未真实点击）
- 汇总（bundle 1148683）：`Qi({exportCondition:qt({...g,pageTotalType:h.value}), exportType:a1e /* USER_ACCOUNT_GROUP */})` → `R.data && window.postMessage({id:"downloadCenterHelper",data:R.data},"*")`。
- 明细（bundle 1159783）：`Qi({exportCondition:{...d.value,dimension:x==="2"?"settlementExportMoreDetail":null}, exportType:i1e /* USER_ACCOUNT_DETAIL */})` → 同上 postMessage。
- 通用 `executeExport` → 32 位 hex `uniqueId` → 共用下载中心取当前任务 `fileOssUrl`（签名有时效），同第 42~46 批口径。

### 8.3 跨系统行为
本 tab **无**「设置负责人」类跨系统跳转（对比第 4 tab 负责人跳 `ERP/amazon#/set/listing_set`）；本 tab 全部行为都在 MPF/HUB/MFC 三域内。

---

## 9. 77 项费项字典全文（`queryDetail` 响应 `companyFees`）

> 与第 43/44/45/46 批**完全同源同 77 项**，本批再次拿全 `feeItemDescription`（分组：平台收入 14 / 出库成本 12 / 平台支出 29 / 税费 11 / 销·退货量 2 / 线下费用 9）。`propertyName` = 明细动态列名。

**平台收入（14）**：FX001 商品销售额 `fx001` / FX002 商品退款 `fx002` / FX003 买家运费 `fx003` / FX004 买家运费-退款 `fx004` / FX005 平台补贴费 `fx005` / FX006 平台补贴费-退款 `fx006` / FX007 礼品包装 `fx007` / FX008 礼品包装-退款 `fx008` / FX009 促销折扣 `fx009` / FX010 促销折扣-退款 `fx010` / FX011 其他收入（订单级别）`fx011` / FX012 其他收入（订单级别）-退款 `fx012` / FX062 其他收入 `fx062` / FX063 其他收入-退款 `fx063`。
**出库成本（12）**：FX013 采购成本 `fx013` / FX014 采购运费 `fx014` / FX015 采购税费 `fx015` / FX016 头程运费 `fx016` / FX017 头程税费 `fx017` / FX018 采购成本-退货 `fx018` / FX019 采购运费-退货 `fx019` / FX020 采购税费-退货 `fx020` / FX021 头程运费-退货 `fx021` / FX022 头程税费-退货 `fx022` / FX023 包材费用 `fx023` / FX024 派送运费 `fx024`。
**平台支出（29）**：FX027 销售佣金 / FX028 销售佣金-退款 / FX029 其他交易费 / FX030 其他交易费-退款 / FX031 卖家运费 / FX032 卖家运费-退款 / FX033 仓储费用 / FX034 仓储费用-退款 / FX035 长期仓储费 / FX036 长期仓储费-退款 / FX037 其他仓储费 / FX038 其他仓储费-退款 / FX039 广告费 / FX040 广告费-退款 / FX041 推广成本 / FX042 推广成本-退款 / FX043 服务费 / FX044 服务费-退款 / FX045 其他支出（订单级别）/ FX046 其他支出（订单级别）-退款 / FX047 其他支出 / FX048 其他支出-退款 / FX049 其他-未归类费用 / FX064 广告费（订单级别）/ FX065 广告费（订单级别）-退款 / FX066 多渠道配送费 / FX068 退款管理费 / FX069 联盟佣金 / FX070 智能营销（均 `fx027~fx070`）。
**税费（11）**：FX050 商品税 / FX051 商品税-退款 / FX052 运费税 / FX053 运费税-退款 / FX054 促销折扣税 / FX055 促销折扣税-退款 / FX056 其他税费（订单级别）/ FX057 其他税费（订单级别）-退款 / FX058 其他税费 / FX059 其他税费-退款 / FX067 代扣代缴税款（`fx050~fx059`+`fx067`）。
**销/退货量（2）**：FX060 销量 `saleQuantity` / FX061 退货量 `returnQuantity`。
**线下费用（9，`M_` 命名）**：FXM001 M_店铺成本 `fxm001` / FXM002 M_仓库成本 `fxm002` / FXM003 M_测试 `fxm003` / FXM004 M_网红推广费 `fxm004` / FXM005 M_营销活动 `fxm005` / FXM006 M_税费 `fxm006` / FXM007 M_仓储操作费 `fxm007` / FXM008 M_尾程附加费 `fxm008` / FXM009 M_RMA退货 `fxm009`。
- 示例 `feeItemDescription`：FX001「不含税、不含运费的销售额，仅包含商品实际销售金额（需扣除折扣和促销优惠）」；FX013「商品本身的采购成本，即供应商报价的货物成本（不含运费和税费）；退货时需冲减成本」；FX049「无法明确归类的异常平台扣费，需人工核查（如争议扣款、系统错误扣费等）」。
- 动态列映射：`fx001~fx024` + `fx027~fx059` + `fx062~fx070` = 66 列，`fxm001~fx009` = 9 列，合计 **75 个动态列**；`fx025/fx026` 无对应费项（跳号），`FX060/061` 映射 `saleQuantity`/`returnQuantity` 而非 `fx*` → 明细行 93 字段 = 17 汇总 + 75 动态 + 1（`currencyCode` 计入汇总）。

---

## 10. 挂起项（如实留档，不替用户拍板、不改脚本）

1. **★ 下钻参数未进请求体**（§7.6）：bundle `L=k=>` 带 `platform`/`userAccount`，但实测 2 个 `queryDetail` 请求体 `userAccount:[]` 空；与第 45/46 批同构。是否前端应用与真实请求不一致、或演示数据平台相同所致，**未判定**。
2. **253 KB `select/list` 大值域 `state=unavailable`**（4 次全部），`optionValue` 编码、平台/币种完整枚举未能从响应全文提取；仅 UI 浮层实测值域 + bundle `s1e` 映射表佐证。
3. **状态值域**:`status/list` 3 项（1/2/3）实测完整，但 `optionValue` 为字符串 `"1"/"2"/"3"`；保存视图里 `status:["1"]` 已实证；请求体 `settlementStatus` 是否接受多选未逐个实测提交。
4. **日期 4 项未逐个点选实测请求体**：仅点开下拉看值域 + bundle `leftOptions` 全文；`createTime`/`shippingTime`/`settlementRange` 的实际 `timeCondition.timeType` 未逐个提交验证（前几批同款挂起）。
5. **walmart/ozon 强制「报告期间」联动**：bundle `zb()` 实证存在，未真实切平台验证。
6. **导出未实点**：`USER_ACCOUNT_GROUP`/`USER_ACCOUNT_DETAIL` 提交体、`dimension:"settlementExportMoreDetail"` 触发条件（`x==="2"` 语义）仅 bundle 级。
7. **隐藏零值写入未实点**：`saveOrUpdateHideZeroConfig` 提交体仅 bundle；读配置实测 `data:false`。
8. **`getConfig` 响应**：`{"pageKey":null,"pageValue":null,"sortValue":null}`（演示环境无自定义列配置），完整列定义取自 bundle `g_`。
9. **`queryCompanyFee`**：bundle 定义（`/api/user-account/queryCompanyFee`）但本 tab 抓包 0 调用，判为第 5 tab 订单汇总端点共用同一前缀；**未擅自删除归属键**。
10. **`init-fee-item` 调 6 次**：响应已改定时任务「无需进入页面手动调用」，运行时不应主动调（同第 41 批结论）。
11. **切换视图币种继承**：从明细切回汇总后币种为 **RMB**（非汇总默认「原币种」），本次下钻因此剔除了 `currencyCode`；是否为前端状态残留未深究（前几批同款）。
12. **75 vs 77 动态列差异**：93 字段里 `fx*` 66 + `fxm*` 9 = 75，`FX060/061` 映射到 `saleQuantity`/`returnQuantity`，`fx025/fx026` 跳号；`ordercurrency` 与 `orderCurrency` 大小写双字段并存（后端冗余，如实记录）。
13. **平台/店铺值域 `optionValue` 编码**：UI 显示 `aliexpress`/`HT-01`，接口返回 `optionValue`（`HATITUO01` 等），未逐个提交验证服务端枚举。

---

## 集成状态

> **集成状态**：已纳入 `settle-compass` 运行时契约（v1.3.0）。归属键、意图识别卡与路由判定见 `skills/yecai-routing/references/capability-map.md`；导出枚举与下载链路见 `export-contract.md`。文中挂起项保持原状，不作运行时结论。