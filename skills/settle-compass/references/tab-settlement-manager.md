# D 结算利润 · 负责人（第 4 个 tab） 运行时契约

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
| 所属 tab | **负责人（第 4 个 tab）** |
| **归属键** | `/mpf/api/manager/**` |
| 典型问法 / 关键词 | 按运营负责人看结算利润；点某个运营负责人进详情看所有维度；「设置负责人」；汇总与明细分别查 |
| 易混淆点 | ★ 汇总 / 明细**双视图必须分开归纳、不要相互影响**（端点、请求体、列定义、默认筛选器全不同）；「设置负责人」是**跨系统跳转**（到 amazon 模块），不是本页写操作；本 tab 明细下载真实文案是「下载【日期明细】/【负责人明细】」，用户清单里写的「导出订单汇总 / 导出订单明细」属第 5 tab；运营负责人 / 平台 / 店铺 / 币种全是接口值域 |
| 与相邻 tab 边界 | vs 第 5 tab 订单汇总（订单号维度）；vs **C 域运营负责人**（`/mpp/api` 预估毛利分组）；同一句「负责人利润」必须写明口径 |

**承载代表**：`yecai-settle-representative`（陆清源）—— `settle` / `both_settle` 只派他，**不得派盈致明**。

**挂起项**：文中标注「待确认 / 挂起 / 未实测 / 未真实提交」的条目**不作运行时结论**，遇到时如实说明未验证，不替用户拍板、不改路由脚本。


## 1. 功能定位与归属键（意图识别卡）

| 项 | 值 |
|---|---|
| 所属业务域 | **D / 结算利润 settle（`settle-compass`）**，归属键 `/mpf/api/**` |
| 菜单 tab | 「负责人」，结算利润七页签里的**第 4 个 tab**：店铺 / SellerSKU / 仓库SKU / **负责人** / 订单汇总 / 结算报告 / 费用项目映射 |
| **归属接口前缀（硬键）** | **`/mpf/api/manager/**`**（`queryPage` / `queryTotal` / `queryDetail` 三端点）；公共值域走 `/mpf/api/common/**` + `/hub/api/**`，列配置写走 `/mfc/api/**` |
| 页面前端 | `settlement-profit.eccang.com`（Vite 独立前端）；入口免登链接 `home.eccang.com/entry/<code>/ERP/settlement_profit#/settlement-profit/index` |
| 数据域名 | `datacenter.eccang.com/mpf/api/**`（主）+ `datacenter.eccang.com/hub/api/**`（值域/列配置/导出）+ `mfc.eccang.com/mfc/api/**`（隐藏零值写入）；三域并存 |
| 前端常量 | `pageType` 汇总 `settlementManager` / 明细 `settlementManagerDetail`；列 `settlement_manager_summary_columns`；视图 `settlement_manager_summary_view` / `settlement_manager_detail_view`；隐藏零值 `settlement_manager_detail_hide_zero`；导出 `MANAGER` / `MANAGER_DETAIL` |
| **典型问法/关键词** | 负责人维度的结算利润、某个运营负责人的毛利/净利、按负责人查费项构成、EC_SYS 赚了多少、运营负责人汇总/明细、设置负责人、负责人利润报表、按负责人分组的结算金额/平台收入/出库成本 |
| **易混淆点（★ 高优先）** | ① **≠ C「多平台利润」的运营负责人维度**：C 是 `/mpp/api`（预估毛利），本功能是 `/mpf/api/manager/**`（**实际结算利润**）；同一句「运营负责人」必须写明口径；② **≠ 第 5 tab「订单汇总」**（`/mpf/api/order-summary/**`，逐订单明细 + 订单号详情 4 tab）；③ **≠ 第 6 tab「结算报告」**（`/mpf/api/report/**` + `task/*`，平台账单流水 + 对账状态机 0~5）；④ **≠ 第 8 tab「费用项目映射」**（`/mpf/api/fee-item/**`）；⑤ ★ 本 tab 的「状态」值域是 **3 项（1/2/3：已发货已结算/已发货未结算/已结算未发货）**，与第 6 tab 对账状态 0~5 **完全不同**，严禁套用；⑥ ★ 本 tab 净利字段名是 **`profit` / `profitRatio`**（≠ 订单汇总的 `netProfit`/`netProfitRate`）；⑦ ★ 运营负责人行的字段名是 **`productSkuUserName` / `productSkuUserCode`**（字面像「SKU 负责人」，实为运营负责人，别按 SellerSKU 理解）；⑧ ★ **「设置负责人」不是本 tab 的写接口**，是跳到亚马逊运营模块（见 §7.1） |
| **与相邻 tab 边界** | 店铺/SellerSKU/仓库SKU/负责人 = 按维度**分组汇总**（本 tab 按运营负责人）；订单汇总 = 逐订单行；结算报告 = 账单原始流水 + 对账动作；费用项目映射 = 费项字典配对。用户问「某负责人利润多少/费项构成」→ 本 tab；问「某订单号」→ 第 5 tab；问「执行对账/导入账单」→ 第 6 tab |

---

## 2. 页面结构与初始化请求

- 顶部业务菜单：利润报表 / 市场归属设置 / 品类分析 / 线下费用导入 / **结算利润**；功能 tab 栏七个（见 §1）。
- **★ 本 tab 独有的双子视图 radio（用户要求分开归纳）**：`汇总`（value=`0`，默认 checked）/ `明细`（value=`1`）。二者**页面形态、端点、pageType、pageKey、默认币种、控件全部不同**，详见 §3 / §4 / §5，严禁互相套用。
- **查询区（汇总视图，`form` 下 6 个语义块 + 按钮块）**：
  | 顺序 | 块 class | 控件 | 默认值 |
  |---|---|---|---|
  | 1 | `div.platform` | 自定义 `div.selectBox` 多选 popover | `aliexpress` |
  | 2 | `div.userAccount` | 自定义 `div.selectBox` 多选 popover | 空（placeholder「店铺」） |
  | 3 | `div.currencyCode` | antd Select **单选**（input `form_item_currencyCode`） | **原币种** |
  | 4 | `div.status` | 自定义 `div.selectBox` 多选 popover | 空（placeholder「状态」） |
  | 5 | `div.operationManager` | 自定义 `div.selectBox` 多选 popover | 空（placeholder「运营负责人」） |
  | 6 | `div.dateType` | `scm_new_CompactSelect`：左 antd Select（日期类型，`rc_select_6`）+ 右 `scm-range-picker` 月区间 | **结算日期 + 按月 + 上一个月**（`2026-11 → 2026-11`） |
  | 7 | 按钮块 | 保存视图 / **搜索** / **重置** | — |
- 表格上方操作条（`leadingActions`/`trailingActions`）：**设置负责人**（主按钮）/ 最后更新提示（问号说明）/ **导出** / **自定义列**；明细视图另有 **☑ 勾选后，隐藏数额为 0 的行**。
- **切到本 tab 触发的初始化/联动接口（实测 16 个业务请求，run 两轮一致）**：
  `POST /hub/api/page-columns/getConfig`、`POST /hub/api/common/select/list`（×3）、`POST /hub/api/search-condition/get-view-plan-list`、`POST /hub/api/data-task/get-task-max-update-time`、`POST /mpf/api/fee-item/init-fee-item`（×2）、`POST /hub/api/common/userAccount/list`、`GET /mpf/api/common/settlement/status/list`、`POST /mpf/api/manager/queryPage`、`POST /mpf/api/manager/queryTotal` + 对应 OPTIONS 预检。
- **★ 切到「明细」或「下钻详情」时新增（两视图独立初始化，互不复用）**：
  `POST /hub/api/common/select/list` **`{"pageType":"settlementManagerDetail"}`**（×4，与汇总的 `settlementManager` 分开）、`POST /hub/api/search-condition/get-view-plan-list` `{"pageKey":"settlement_manager_detail_view"}`、`POST /hub/api/page-columns/getHideZeroConfig` `{"pageKey":"settlement_manager_detail_hide_zero"}`、`POST /mpf/api/manager/queryDetail`、神策埋点 `POST prod-sensor.ecgtool.com/`（`$WebClick`）。
- 页面整体初始化（未切 tab 时默认停在结算报告 tab）的 `platform/list` / `report/page` 等**不属于本 tab 契约**，不要混入。

---

## 3. 【汇总视图】独立归纳（radio=0）

### 3.1 端点与主查询契约（实测 445 字节请求体）
`POST datacenter.eccang.com/mpf/api/manager/queryPage`（`queryTotal` 同体，仅换端点）

```json
{
  "pageNo": 1, "pageSize": 20,
  "selectOptionsConditionList": [
    {"selectType":"platform","selectValue":["aliexpress"]},
    {"selectType":"userAccount","selectValue":[]},
    {"selectType":"settlementStatus","selectValue":[]},
    {"selectType":"operationManager","selectValue":[]}
  ],
  "timeCondition": {
    "timeType":"settlementTime",
    "startTime":"2026-11-01 00:00:00",
    "endTime":"2026-11-30 23:59:59"
  },
  "currencyCode":"原币种",
  "sortField":"", "sortOrder":"desc", "pageTotalType":1
}
```

- **4 个 `selectType`**：`platform` / `userAccount` / `settlementStatus` / `operationManager`；**无 `inputOptionsConditionList`**（本 tab 不支持订单号/流水号/SKU 输入，与第 5/6 tab 关键差异）。
- ★ `timeCondition` **只有 `timeType/startTime/endTime`，不带 `dateType`**（明细视图 `queryDetail` 才带 `dateType:"month"`）。
- `currencyCode` 传**中文「原币种」或币种代码**；`pageTotalType:1` = 所有页总计。
- 源码组装（`qt`/`Xwe` 同族）：`pageNo:e.pageNo||1, pageSize:e.pageSize||20, pageTotalType:e.pageTotalType??1`；汇总默认筛选器 `jwe()` = `{platform:[],userAccount:[],currencyCode:"原币种",status:[],dateType:"settlementTime",pickerType:"month",startDate:<上月>,endDate:<上月>,operationManager:[]}`。

### 3.2 响应字段（实测 3 条记录）
**`queryPage` → `data.records[]`（21 字段）**：
`productSkuUserCode, productSkuUserName, userAccount, platformUserName, platform, site, saleQuantity, returnQuantity, orderCurrency, settlementAmount, platformIncome, outboundCost, offlineCost, grossProfit, grossProfitRate, tax, platformOut, otherUnKnownType, profit, profitRatio, orderCurrencySymbol`
- 样例：`EC_SYS | STORE_32e4d5339675353 | aliexpress | KR | 原币种 | -9.10 | -17.71 | -13.912 | -31.622 | 178.55% | 8.61 | -3.67 | -23.012 | 129.94%`。
- ★ 含 **`otherUnKnownType`**（未知分组），但汇总列定义**无对应列**（见 §3.3），与第39批源码「`UserAccountGroupMapper` 额外计入 `otherUnKnownType`」呼应。

**`queryTotal` → `data`（13 合计字段）**：
`saleQuantityTotal, returnQuantityTotal, settlementAmountTotal, platformIncomeTotal, outboundCostTotal, grossProfitTotal, grossProfitRateTotal, taxTotal, platformOutTotal, offlineCostTotal, otherUnKnownTypeTotal, profitTotal, profitRatioTotal`
（实测：销量 0 / -15.87 结算金额 / -24.88 平台收入 / -45.993 毛利 / 184.86% 毛利率 / -36.983 净利 / 148.65% 净利率）

### 3.3 汇总视图列定义（源码 `C_`，16 列，含 2 个隐藏列 + 全部 tips 公式）
| # | 标题 | field | 排序 | 可见 | tips / 说明 |
|---|---|---|---|---|---|
| 1 | 运营负责人 | `productSkuUserName` | — | ✓ | `fixed:left`，`jump-link` 插槽（**点击下钻，见 §5**） |
| 2 | 店铺 | `platformUserName` | — | **✗ `visible:!1`** | 隐藏列 |
| 3 | 平台 | `platform` | — | ✓ | |
| 4 | 站点 | `site` | — | ✓ | |
| 5 | 销量 | `saleQuantity` | ✓ | ✓ | 取值【订单汇总-商品明细】的销量 |
| 6 | 币种 | `orderCurrency` | — | ✓ | |
| 7 | 结算金额 | `settlementAmount` | ✓ | ✓ | **结算金额=平台收入+税费+平台支出** |
| 8 | 平台收入 | `platformIncome` | ✓ | ✓ | 合计所有平台收入费用金额 |
| 9 | 出库成本 | `outboundCost` | ✓ | ✓ | 合计所有出库费用成本 |
| 10 | 线下费用 | `offlineCost` | — | **✗ `visible:!1`** | 隐藏列（但主查询响应有该字段） |
| 11 | 毛利 | `grossProfit` | ✓ | ✓ | **毛利=平台收入+出库成本+线下费用** |
| 12 | 毛利率 | `grossProfitRate` | ✓ | ✓ | 毛利率=毛利/平台收入*100% |
| 13 | 税费 | `tax` | ✓ | ✓ | 合计所有税费项目金额 |
| 14 | 平台支出 | `platformOut` | ✓ | ✓ | 合计所有平台支出费用金额 |
| 15 | 净利 | `profit` | ✓ | ✓ | **净利润=毛利+税费+平台支出** |
| 16 | 净利率 | `profitRatio` | ✓ | ✓ | 净利率=净利润/平台收入*100% |

> ★ 与「店铺」tab 列定义（`g_`）的差异：店铺 tab 的结算金额 tips 是「结算金额=平台收入+税费+平台支出**+未知分组**」，本 tab **少「+未知分组」**；口径差异如实挂起（§9）。
- **页脚「所有页总计」特殊规则（源码 `E()`）**：当 `currencyCode==="原币种"` 且 `userAccount` 选中数 ≠1 时，`Uwe=["saleQuantity"]` 与 `Bwe=["saleQuantity","grossProfitRate","profitRatio"]` 三类字段只显示千分位数值（`zr`），其余金额列按 `orderCurrencySymbol` 显示；切换 `pageTotalType` 会重跑 `queryTotal`。
- 分页 20 条/页（可选 10/20/50/100）、「所有页总计」行、列头 question-circle 说明、升降序远程排序（`sortField`/`sortOrder`）。

### 3.4 汇总视图专属常量
`pageType="settlementManager"`（`select/list`）、`pageKey="settlement_manager_summary_columns"`（`getConfig`）、`settlement_manager_summary_view`（`get-view-plan-list`）、导出 `exportType="MANAGER"`（`zwe`）。
- 实测 `getConfig` 返回 `{pageKey:null,pageValue:null,sortValue:null}`、`get-view-plan-list` 返回 `[]`（演示环境未配置，生产以接口为准）。

---

## 4. 【明细视图】独立归纳（radio=1）—— 与 §3 互不套用

> 用户要求「分开总结归纳不要相互影响」。下表是**两视图硬差异**，落手册时须写成两个独立意图卡。

| 维度 | 汇总视图（§3） | **明细视图（本节）** |
|---|---|---|
| radio value | `0` | `1` |
| 主端点 | `manager/queryPage` + `queryTotal` | **`manager/queryDetail`** |
| `pageType`（`select/list`） | `settlementManager` | **`settlementManagerDetail`** |
| pageKey | `_summary_columns` / `_summary_view` | `_detail_view` / `_detail_hide_zero` |
| 默认筛选器 | `jwe()`：**原币种** | `eSe()`：**RMB** |
| 请求体 | 带 `pageSize/sortField/sortOrder/pageTotalType`；`timeCondition` 无 `dateType` | **只有 `pageNo:1`**；`timeCondition` **带 `dateType:"month"`**；无分页/排序字段 |
| 币种符号 | `＄`（原币种）/ 按币种 | `¥`（RMB） |
| 结果表形态 | **横向行列表**（一行一个负责人，16 列） | **纵向透视表**（`费项 | 总计 | 2026-11`，逐费项一行） |
| 结果表数据 | `data.records[]` | `data.data[]`（按 `groupTime` 分组）+ `data.companyFees[]` |
| 额外控件 | 无隐藏零值 | **☑ 隐藏数额为 0 的行**、下载【日期明细】/【仓库SKU明细】 |
| 导出枚举 | `MANAGER` | `MANAGER_DETAIL` |

### 4.1 `queryDetail` 请求体（radio 明细视图，实测 n30，302 字节）
```json
{
  "selectOptionsConditionList": [
    {"selectType":"platform","selectValue":["aliexpress"]},
    {"selectType":"userAccount","selectValue":[]},
    {"selectType":"settlementStatus","selectValue":[]},
    {"selectType":"operationManager","selectValue":[]}
  ],
  "timeCondition": {"timeType":"settlementTime","startTime":"2026-11-01 00:00:00","endTime":"2026-11-30 23:59:59","dateType":"month"},
  "currencyCode":"RMB",
  "pageNo":1
}
```
- 源码 `Xwe`：`currencyCode:e.currencyCode||"RMB"`、`pageNo:1`；`CT(e.operationManager||[])` 归一化负责人。
- 默认筛选器 `eSe()` = `{platform:[],userAccount:[],currencyCode:"RMB",status:[],dateType:"settlementTime",pickerType:"month",startDate:<上月>,endDate:<上月>,operationManager:[]}`。

### 4.2 `queryDetail` 响应（实测 14.7 KB，抓包完整保留）
```
data: {
  data: [ {groupTime:"总计", ...93 字段}, {groupTime:"2026-11", ...93 字段} ],
  companyFees: [ 77 项费项字典 ]
}
```
- **`data.data[]` 按 `groupTime` 分组**：本例按月查询 → 2 行「总计」+「2026-11」，对应表头 `费项 | 总计 | 2026-11`。换日期类型/区间会改变分组列（源码 `groupTime` 动态）。
- **每行 93 字段** = 18 个汇总/元字段 + **75 个动态 `fx*` 列**：
  - 元字段：`currencyCode, grossProfit, grossProfitRate, groupTime, offlineCost, orderCurrency, orderCurrencySymbol, ordercurrency, otherUnKnownType, outboundCost, platformIncome, platformOut, profit, profitRatio, returnQuantity, saleQuantity, tax, totalSaleQuantity`
  - 动态列：`fx001`~`fx024`、`fx027`~`fx059`、`fx062`~`fx070`、`fxm001`~`fxm009`（共 75；`FX060/FX061` 映射到 `saleQuantity/returnQuantity` 而非 `fx*`）
- **`companyFees[]` 77 项**（比第43批 `queryCompanyFee` **多 `feeItemDescription` 全文**）：
  | 分组 | 数量 | 编码范围 |
  |---|---|---|
  | 平台收入 | 14 | FX001~FX012、FX062、FX063 |
  | 出库成本 | 12 | FX013~FX024 |
  | 平台支出 | 29 | FX027~FX049、FX064~FX070 |
  | 税费 | 11 | FX050~FX059、FX067 |
  | 销/退货量 | 2 | FX060、FX061（→`saleQuantity`/`returnQuantity`） |
  | 线下费用 | 9 | FXM001~FXM009（`M_` 前缀，同 C 域线下费用导入） |
  每项字段：`ecFeeItemCode, ecFeeItemName, feeType, propertyName, feeItemDescription`；`propertyName` 即动态列名。**77 项名称/编码/类型/propertyName 全量见第43批档案 §5.7**（两批字典一致）；本批额外拿到全部 `feeItemDescription`（如 `FX001 商品销售额`「不含税、不含运费的销售额…」、`FX024 派送运费`「订单派送到买家手上的运费…」、`FX060 销量`「无」），全文保留在 `settle-manager-capture.json` 的 `queryDetail` 响应体（14.7 KB）。

### 4.3 明细视图表格（VOM 实测全量）
表头 `费项 | 总计 | 2026-11`；行按分组顺序：
`销量 → 平台收入（14 项）→ 出库成本（12 项）→ 线下费用（9 项 M_）→ 毛利 → 毛利率 → 税费（11 项）→ 平台支出（29 项）→ 净利润 → 净利率`
（分组行与汇总行同名各出现 2 次，如「毛利」出现两行；「销量」亦重复）
- 实测（radio 明细，RMB）：平台收入 `¥-156.75`、出库成本 `¥-133.011`、毛利 `¥-289.761` / `184.86%`、平台支出 `¥56.79`、净利润 `¥-232.971` / `148.63%`。
- 明细视图查询区**仍保留** radio / 平台 / 币种 / 状态 / 日期 / 保存视图 / 搜索 / 重置；实测切到明细后币种自动从「原币种」变 **RMB**（`form` 文本 `汇总 明细 aliexpress RMB 状态 运营负责人 结算日期 2026-11…` 首次切换；下钻详情时见 §5 差异）。

---

## 5. 【点击运营负责人】下钻详情（★ 本批用户重点，全维度记录）

### 5.1 入口与参数构造
- 汇总视图「运营负责人」列是 `jump-link`（源码 `operationManager:F(({row:j})=>I(yt,{class:"jump-link",text:j.productSkuUserName||"--",onClick:H=>S(j)}))`），点击 `EC_SYS` 触发 `switch-detail` 事件。
- 源码 `S=R=>(T(),n("switch-detail",{...P, platform:R.platform?[R.platform]:[], userAccount:R.userAccount?[R.userAccount]:[], operationManager:R.productSkuUserCode?[R.productSkuUserCode]:[], ...M==="原币种"?{currencyCode:M}:{}}))`：
  **把该行的 `platform` / `userAccount` / `productSkuUserCode`（运营负责人编码）填进筛选条件**，币种为「原币种」时原样继承，其它币种则不带（走明细默认 RMB）。

### 5.2 下钻请求体（实测 n29，与 §4.1 radio 明细视图完全不同的 3 处）
```json
{
  "selectOptionsConditionList": [
    {"selectType":"platform","selectValue":["aliexpress"]},
    {"selectType":"userAccount","selectValue":["STORE_32e4d5339675353"]},
    {"selectType":"settlementStatus","selectValue":[]},
    {"selectType":"operationManager","selectValue":["EC_SYS"]}
  ],
  "timeCondition": {"timeType":"settlementTime","startTime":"2026-11-01 00:00:00","endTime":"2026-11-30 23:59:59","dateType":"month"},
  "currencyCode":"原币种",
  "pageNo":1
}
```
| 差异点 | 下钻详情（n29） | radio 明细视图（n30） |
|---|---|---|
| `userAccount` | **该行具体账号** `STORE_32e4d5339675353` | `[]` |
| `operationManager` | **该负责人编码** `["EC_SYS"]` | `[]` |
| `currencyCode` | **`原币种`**（继承汇总） | **`RMB`**（明细默认） |
| 端点 | 同为 `POST /mpf/api/manager/queryDetail` | 同 |

### 5.3 下钻后的页面状态（VOM 实测）
- radio 自动切到 **`明细`（`1:true`）**，但**币种仍是「原币种」**（`＄` 符号），与手动切 radio 的 `¥`/RMB **不同** —— 币种由下钻参数继承，不受明细默认筛选器覆盖。
- 出现 **☑ 勾选后，隐藏数额为 0 的行**；查询区简化为 `汇总 明细 aliexpress 原币种 状态 结算日期 2026-11 2026-11 保存视图`（**无店铺、无运营负责人下拉**，因为已被下钻条件锁定）。
- 结果表 = `费项 | 总计 | 2026-11` 纵向透视，全量 77 项费项逐行（平台收入 `＄-17.71`、出库成本 `＄-13.912`、毛利 `＄-31.622`/`178.55%`、平台支出 `＄8.62`、净利润 `＄-23.002`/`129.88%`）。
- 响应 `data.data[]` 同样 2 行（`总计` / `2026-11`）、93 字段 + `companyFees` 77 项。

### 5.4 详情「所有维度」清单（记录在案）
1. **请求维度**：4 个 `selectType`（含被锁定的 `userAccount` / `operationManager`）、`timeCondition`（timeType/startTime/endTime/dateType）、`currencyCode`、`pageNo`。
2. **时间维度**：`groupTime` 分组列（总计 + 各期间），随日期类型/区间动态变化。
3. **费项维度**：`companyFees` 77 项字典（编码/名称/费用类型/propertyName/描述）+ 对应的 75 个 `fx*` 动态金额列。
4. **汇总维度**：平台收入 / 出库成本 / 线下费用 / 毛利 / 毛利率 / 税费 / 平台支出 / 净利润 / 净利率 / 销量 / 退货量 / `otherUnKnownType` / 币种符号。
5. **控件维度**：radio 状态、币种、隐藏零值 checkbox、保存视图、导出、自定义列、最后更新提示。
6. **跳转维度**：`switch-detail` 事件把汇总行三维（platform/userAccount/productSkuUserCode）带入明细，不新开抽屉、不新开页面。

---

## 6. 查询条件逐项（用户点名 7 类，全部覆盖）

### ① 店铺请求接口（真实可见）
`POST datacenter.eccang.com/hub/api/common/userAccount/list`
- 请求体 `{"selectOptionsConditionList":[{"selectType":"platform","selectValue":["aliexpress"]}]}`（**按当前平台过滤**）。
- 响应 `data:[{optionLabel,optionValue}]` 实测 9 项（含重复）：`HT-01/HATITUO01`、`aliexpress_test_01`×2、`aliexpress_test_02`×2、`eccang_01`×2、`xxxx_he`×2。
- 浮层实测 UI：`全选 / HT-01 / aliexpress_test_01 / aliexpress_test_01 / aliexpress_test_02 / aliexpress_test_02 / eccang_01 / …`，「按住 shfit 可以快速多选」+「取消」「搜索」。
- 源码 `qwe()`：`{type:"multipleSelect",prop:"userAccount",dependency:["platform"],clearOnDependencyChange:!1,options:()=>Qn(e())}`；切平台时由 `Oo()` 把 `userAccount=[]` 清空并重取。
- **实测：点开店铺下拉不触发新接口**；切平台才重取。

### ② 币种（★ 接口，非前端常量）
- UI 值域实测（点开 `div.currencyCode .ant-select-selector` 只读提取）：**原币种 / RMB / USD / EUR / GBP / JPY / AUD**（7 项，与用户给定一致），**单选**、汇总默认「原币种」。
- 真实来源：`POST datacenter.eccang.com/hub/api/common/select/list`，汇总 body **`{"pageType":"settlementManager"}`**、明细 body **`{"pageType":"settlementManagerDetail"}`**（★ 两视图分别拉值域）。
- 源码 `qwe()`：`{type:"select",prop:"currencyCode",allowClear:!1,placeholder:"原币种",options:()=>eo(x_)}`；`eo(e)` 取 `Il(pageType).currency`；映射表 `s1e` 里 **`4:"currency"`**。
- 响应约 253 KB，抓包工具 `browser_buffer_unavailable`（**各 `optionValue` 编码未取到，见 §9**）；**点开币种下拉不触发新接口**（初始化一次性返回、纯前端渲染）。

### ③ 多种日期查询条件（★ 源码 4 项 + 联动规则）
- 控件 `div.dateType` CompactSelect：`filterName:"时间"`、宽 330px、`dateRangePicker`、左下拉 `prop:"dateType"`、右 `rangeFields:["startDate","endDate"]`。
- **源码 options 全 4 项**（浮层 innerText 亦见 `settlementTime` / `createTime` 值）：
  | label | value |
  |---|---|
  | 结算日期 | `settlementTime`（默认） |
  | 创建日期 | `createTime` |
  | 发货日期 | `shippingTime` |
  | 报告期间 | `settlementRange` |
- `pickerOptions` 含「按天」/「按月」（`dateType` 对应 `day`/`month`）；占位「开始时间/结束时间」。
- ★ **平台联动 `zb()`**：`l1e=["walmart","ozon"]`，平台**单选**命中 walmart/ozon → 强制 `dateType="settlementRange"`（报告期间）；切回其它平台且当前为 `settlementRange` → 还原 `settlementTime`。
- ★ 与第 5 tab「订单汇总」同为 4 项；与第 6 tab「结算报告」3 项（含 `updateTime`、无 `createTime`）**不可互套**。

### ④ 运营负责人通过接口获取
- 控件 `div.operationManager` 多选 `selectBox`；浮层实测可见：`全选 / dd / ECCANG / FBA演示 / ZHH / 如意admin / 未绑定负责人 / 杨帆 / 余 / 造数据 / 未绑定负责人`（虚拟滚动，可见 ≥9 项，全量以接口为准）。
- 源码 `qwe()`：`{type:"multipleSelect",prop:"operationManager",options:()=>Lg(x_)}`；`Lg(e)` 取 `Il(pageType).operationManager`；映射表 **`5:"operationManager"`**。
- 与币种同源：`select/list` 的 `optionType=5` → `selectVoList[{optionLabel,optionValue}]`。**点开不触发新接口**。
- 主查询体 `{"selectType":"operationManager","selectValue":[...]}`；下钻详情填该行 `productSkuUserCode`。

### ⑤ 平台通过接口获取
- `GET datacenter.eccang.com/hub/api/common/platform/list`（无 body）+ `select/list` 的 `optionType=1→platform`（源码 `Ha(x_)`）。
- 浮层实测（虚拟滚动）：`全选 / aliexpress / aliexpresscn / amazon / amazonvc / ascp / b2c / coupang / ebay / gigacloud / homedepot / kogan / lowes / m2c / manomano / mercado / mercadocbt / …`；全量以接口为准。
- 平台是**分页级全局条件**：切换后重取店铺、清空 `userAccount`、整套联动重跑；**点开下拉不触发新接口**。

### ⑥ 店铺也是通过接口获取
同 ①（`userAccount/list`，按平台过滤）。补充：本 tab 店铺控件 `prop:"userAccount"`，与 `platform` 存在 `dependency` 依赖；主查询体 `selectType:"userAccount"`。

### ⑦ 汇总/明细两视图分开
见 §3 / §4 / §5 三节独立归纳 + §4 开头硬差异表；**两视图 `select/list` 的 `pageType` 都不同**（`settlementManager` vs `settlementManagerDetail`），落手册时严禁合并成一个意图卡。

### 补充：状态值域（本 tab 特有控件）
`GET datacenter.eccang.com/mpf/api/common/settlement/status/list`（无 body）→ 3 项
`已发货已结算(1) / 已发货未结算(2) / 已结算未发货(3)`；浮层实测「全选 + 3 项」。源码 `Ao()` 带缓存 `dv`。
★ **与第 6 tab 对账状态 `xT` 0~5 完全不同**，是本批最重要的易混淆点之一。

---

## 7. 按钮、辅助控件与业务说明

### 7.1 ★「设置负责人」= 跨系统跳转（实测点击 + 源码双证）
- 源码 `leadingActions`：`onClick:i`，`i=()=>j3({systemCode:"AMAZON_OPERATE",path:"/set/listing_set",next:!0})`。
- **实测点击结果**：同一 tab 导航到 `https://home.eccang.com/entry/<entryId>/ERP/amazon#/set/listing_set`，加载 `beta-amz.eccang.com/v2.7.5_v1130/*` 前端资源与 `app-amz.eccang.com/*` 接口（`/user/list-config-obj`、`/v1/org-relation/depart-list`、`/common/access-user-list`、`/cli/get-bounced-show` 等）。
- **结论：不是本 tab 的弹窗、不是 `/mpf/api/**` 写接口**；用户问「设置负责人」时，专家应说明「跳转亚马逊运营 → Listing 设置页配置」，不要伪造保存端点。

### 7.2 其它控件（源码 + 部分实测）
| 控件 | 端点 / 行为 |
|---|---|
| 搜索 / 重置 | 触发 `queryPage` + `queryTotal`（`Promise.all`）；切 tab/切视图时已自动抓到等价请求 |
| 保存视图 | `get-view-plan-list` 读 `settlement_manager_summary_view` / `_detail_view`；写 `add-view-plan`（HUB，未实点） |
| 导出 | `Qi` = `POST /export/export/executeExport` **baseURL=HUB**，body `{exportCondition, exportType}`；汇总 `MANAGER`、明细 `MANAGER_DETAIL`；成功后 `window.postMessage({id:"downloadCenterHelper",data:R.data},"*")` 走下载中心（**本批未实点导出按钮**，仅源码反查） |
| 自定义列 | `getConfig`(HUB) / `saveOrUpdateConfig`(MFC)；汇总 16 列含 2 隐藏列 |
| 隐藏数额为 0 的行 | 读 `POST /hub/api/page-columns/getHideZeroConfig` `{pageKey:"settlement_manager_detail_hide_zero"}`；写 `POST mfc.eccang.com/mfc/api/page-columns/saveOrUpdateHideZeroConfig` `{hideZero,pageKey}`（源码 `Z_e`，**未真实提交**） |
| 最后更新 | `POST /hub/api/data-task/get-task-max-update-time` `{"taskCode":""}` → `2026-12-09 09:35:11` |
| `init-fee-item` | `POST /mpf/api/fee-item/init-fee-item` `{}` → 「初始化任务除线下费用外改为定时任务执行，无需进入页面手动调用」（运行时不应主动调） |

### 7.3 页面「使用场景」说明全文（源码 `i4`，业务口径）
- **使用场景**：统计每个负责人的收入、成本、费用，算出负责人维度的结算利润。
- **数据来源**（文案写「包括 2 类」但列了 3 项，如实照录）：①平台账单——匹配平台费项归集至易仓费项，汇总至【订单汇总】和【负责人】模块；②多平台利润——匹配订单获取出库成本及退货入库成本；③线下费用导入——按费用维度将自定义费用项分摊到对应 SKU。
- **数据权限**：限制用户可访问的店铺数据。**更新频率**：数据源更新后同步刷新。**币种转换**：取【汇率管理】的汇兑关系，按**付款当天**汇率换算。
- **数据范围**：最早可查 **2025 年 5 月 1 日**创建的订单；手工创建此前账单，仅汇总账单金额至【订单汇总】和【负责人】模块，**不含出库及退货入库成本**。

---

## 8. 常量与值域字典（源码 + 抓包互证）

| 常量 | 值 |
|---|---|
| 归属前缀 | `/mpf/api/manager/**` |
| pageType | 汇总 `settlementManager` / 明细 `settlementManagerDetail` |
| pageKey | `settlement_manager_summary_columns` / `_summary_view` / `_detail_view` / `_detail_hide_zero` |
| 导出枚举 | `MANAGER` / `MANAGER_DETAIL`；端点 `HUB /export/export/executeExport` |
| 汇总默认筛选器 `jwe()` | 原币种 + 结算日期 + 按月 + 上一个月 + `operationManager:[]` |
| 明细默认筛选器 `eSe()` | **RMB** + 结算日期 + 按月 + 上一个月 + `operationManager:[]` |
| 日期类型 | `settlementTime` / `createTime` / `shippingTime` / `settlementRange`（`zb()` 对 walmart/ozon 单选强制 `settlementRange`） |
| 值域映射 `s1e` | `1:platform, 4:currency, 5:operationManager, 7:categoryLevel1, 8:categoryLevel3, 12:orderType, 16:isMerge, multiChannelDelivery:multiChannelDelivery`（`Il(pageType)` 按 Map `__` 缓存） |
| 币种 | 原币种(默认) / RMB / USD / EUR / GBP / JPY / AUD（`optionType=4`） |
| 状态 | `1 已发货已结算` / `2 已发货未结算` / `3 已结算未发货` |
| 合计特殊字段 | `Bwe=["saleQuantity","grossProfitRate","profitRatio"]`、`Uwe=["saleQuantity"]` |
| 利润公式（tips） | 毛利=平台收入+出库成本+线下费用；净利=毛利+税费+平台支出；毛利率/净利率=÷平台收入×100%；结算金额=平台收入+税费+平台支出 |
| 费项字典 | 77 项（平台收入14/出库成本12/平台支出29/税费11/销退货量2/线下费用9），`propertyName` = `fx*` 动态列名 |

---

## 9. 源码反查端点总表 + 待确认/挂起

| 函数 | 端点 | 域 | 用途 |
|---|---|---|---|
| `Lwe` | `POST /api/manager/queryPage` | MPF | 汇总主查询 |
| `Rwe` | `POST /api/manager/queryTotal` | MPF | 汇总所有页总计 |
| `Fwe` | `POST /api/manager/queryDetail` | MPF | **明细/下钻详情**（唯一详情端点） |
| `Nwe`/`Z_e` | `POST /api/page-columns/saveOrUpdateHideZeroConfig` | **MFC** | 写隐藏零值（未提交） |
| `$we`/`J_e` | `POST /api/page-columns/getHideZeroConfig` | HUB | 读隐藏零值 |
| `P_e` | `POST /api/common/select/list` | HUB | 全量下拉值域（两 pageType） |
| `Qn` | `POST /api/common/userAccount/list` | HUB | 店铺值域（按平台） |
| `Z3` | `GET /api/common/platform/list` | HUB | 平台列表+图标 |
| `Ao` | `GET /api/common/settlement/status/list` | MPF | 状态 3 项 |
| `Qi` | `POST /export/export/executeExport` | **HUB** | 导出（→下载中心） |
| `wT`/`ST` | `POST /api/page-columns/getConfig` / `saveOrUpdateConfig` | HUB / MFC | 列配置读/写 |
| `M_e` | `POST /api/data-task/get-task-max-update-time` | HUB | 最后更新时间 |
| `L_e`/`R_e` | `get-view-plan-list` / `add-view-plan` | HUB | 视图方案读/写 |
| `$a` | `POST /api/fee-item/init-fee-item` | MPF | 初始化提示（已改定时任务） |

**⚠️ 待确认 / 挂起（如实记录，不替用户拍板）**：
1. **两个 `select/list` 响应均约 253 KB 且 `browser_buffer_unavailable`**：币种 / 运营负责人 / 平台 / 状态各 `optionValue` 编码未取到（同第42/43批挂起）；UI 显示文本已实证。
2. 各下拉浮层选中项的编码（Vue 内部 state，DOM 未暴露）。
3. **日期 4 项来自源码 options + 浮层文本，未逐个「选中→搜索→读 `timeType`」实测**（沿用前批口径：源码证据优先，避免反复点浮层导致页面 settle 卡顿）。
4. **导出按钮未实点**：`MANAGER`/`MANAGER_DETAIL` 请求体、`exportCondition` 全字段、下载中心链路未实测（仅源码反查）。
5. 保存视图 / 重置 / 自定义列 / 搜索按钮未单独实点（切 tab 与视图切换已抓到等价 `queryPage`/`queryTotal`/`queryDetail` 请求）。
6. `saveOrUpdateHideZeroConfig` 提交体未实测（按安全规则未提交任何写操作）。
7. 汇总 `getConfig` 在演示环境返回 `pageValue:null`，生产列配置/列顺序未取。
8. **口径差异**：本 tab 结算金额 tips「平台收入+税费+平台支出」 vs 店铺 tab「…+未知分组」；且响应含 `otherUnKnownType` 但汇总 16 列无对应列 —— 未拍板是否属同一字段。
9. **93 字段 vs 77 字典 / 75 动态列**：`FX060/FX061` 映射到 `saleQuantity/returnQuantity`（推断，同第43批挂起），另 `fx025/fx026` 不存在。
10. 明细视图默认 RMB 与下钻详情继承「原币种」的联动规则，仅两次实测，未穷举其它币种组合。
11. 「设置负责人」跳转后的亚马逊 Listing 设置页配置接口超出本功能范围，未展开。
12. 首轮抓包 run `d2f78ac12f68c` 因 daemon 10 分钟 idle 断开未能导出（其请求/响应/VOM 已逐条读入本档案）；导出的 `settle-manager-capture.json` 为重建会话 `dcc3651bb3ffa` 的 30 请求。

---

## 10. 与相邻 tab 边界 + 证据清单 + 状态

- **与第 5 tab「订单汇总」**：订单汇总 = 逐订单行 + 订单号下钻 4 详情 tab（`order-summary/*`）；本 tab = 按运营负责人分组汇总 + 费项透视明细（`manager/*`）。用户问「某订单号」→ 第 5 tab；问「某负责人」→ 本 tab。
- **与第 6 tab「结算报告」**：结算报告 = 平台账单原始流水 + 对账状态机 0~5 + 写操作；本 tab 无任何写操作（设置负责人是外链跳转），状态值域 3 项。
- **与第 8 tab「费用项目映射」**：映射 tab 管费项字典配对；本 tab 明细视图的 `companyFees` 只是**消费**该字典渲染 77 行费项。
- **与 C 域「多平台利润-线下费用」**：明细里 9 项 `M_` 线下费用来自 C 域导入数据，但归属 `/mpf/api/**`，业务零交叉红线不变。
- **与 C 域「运营负责人」维度**：C 的运营负责人是 `/mpp/api` 预估毛利分组；本 tab 是 `/mpf/api/manager/**` 实际结算利润分组；同一句「负责人利润」必须写明口径。

**证据文件**（工作区 `（原 WorkBuddy 历史证据目录，仅用于来源追溯）/2026-12-04-11-29-22/`）：
| 文件 | 内容 |
|---|---|
| `settle-manager-capture.json` | 完整抓包 30 请求 / 167 KB（run `dcc3651bb3ffa`），含 `queryDetail` 14.7 KB 全文 + 77 项 `feeItemDescription` |
| `sr3-index2.js` | 前端 bundle 1.35 MB（第43批已落盘，本批复用做端点/常量/列定义/值域反查） |
| `mgr-shot-cond.png` | 负责人 tab 查询区截图 |
| 对话内 VOM / 请求响应体 | 首轮 run 的汇总/明细/下钻 VOM、445B 主查询体、21/13/93 字段响应、16 列定义、6 类下拉浮层文本（已逐条收录于本档案） |

> **集成状态**：已纳入 `settle-compass` 运行时契约（v1.3.0）。归属键、意图识别卡与路由判定见 `skills/yecai-routing/references/capability-map.md`；导出枚举与下载链路见 `export-contract.md`。文中挂起项保持原状，不作运行时结论。
