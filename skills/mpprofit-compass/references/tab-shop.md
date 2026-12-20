# C 多平台利润：接口契约与参数组装手册 · 店铺 tab

> 【专家包内契约】本文为「多平台利润专家团」运行时参考契约，由生产页面逐条件实测整理；导出能力以 `export-contract.md` 与 SKILL.md 为准（已 15/15 端到端实测）。


> ## ⚠️ 业务隔离声明（最高优先级）
> - 本文件只记录 **`D:\code\data-center\ec-saas-mpp`（多平台利润 C 业务）** 的 Yapi 接口、生产页面、请求参数、条件、字段、口径。
> - **严禁**把本文件内容写进 `gic-*.md`（库存罗盘 A 专家），**严禁**把 `gic-*.md` 的任何结论/接口/字段/token/表套用到本业务。
> - 与 A 项目同形概念（`selectOptionsConditionList` / `dayType` / `sortField` 非法值报错 / `/hub/export/**` 下载中心）**一律以本业务实测为准**，不得由 A 类推。★ 实证差异：A 业务 AUD 不可用，本业务 **AUD 是合法币种**（见 §5.4），严禁套用 A 的结论。
> - 两条红线继承：① 专家运行时**禁 SQL**，只走 HTTP 接口；② token **不固定、不同用户不同、会过期**，绝不硬编码、绝不内置进专家包/任何档案/交付物。token **本地 `yecai_secure_call.py configure`收集落包外文件、后续优先读取**：首次授权由本地 `yecai_secure_call.py configure`收集并落到全团统一的包外文件 `~/.dsh/yecai-center/yecai-runtime-token.local`，后续任务优先读取、不再索取，**过期必须停下提示用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure）后才能继续**；与 A 的业务口径仍零交叉，全文不出现明文。
> - 本契约覆盖**店铺 tab**；其余 tab 见对应 `tab-*.md`。

---

## 1. 验证范围

| 项 | 结果 |
|---|---|
| Yapi | `project/1134「多平台利润」`，**basepath `/mpp/api`**，共 **18 个接口**，`page=1&limit=100` 一次取全，逐接口取详情 → `mpprofit-yapi-full.json`（187 KB，含 18 份 `req_body_other` / `res_body` 原文，JWT 已打码） |
| 生产页面 | `https://home.eccang.com/entry/EUUPRW/ERP/xproject#/analysis/platform-profit-analysis`，浏览器已登录（客户：广东领一国际电子商务有限公司） |
| 抓包 | 注入 fetch/XHR hook（主窗口 + iframe），抓到店铺 tab 全部真实请求；逐个点击 tab / 维度下拉 / 更多分析 / 维度与指标复选框 |
| 真实请求 | **94 个用例**逐个 POST 生产接口（11 维度 + 29 指标 + 币种 6 + 时间类型 5 + 时区 4 + 下拉 6 + 输入 4 + 汇总 3 + 排序/分页 9 + 必传缺失 10 + 边界 5 + 基准 3），**89 个 200 / 5 个组装坑** → 94 用例验证（档案不随专家包分发） |
| 三方对比 | 接口数值 ↔ 页面展示 ↔ Yapi 定义 ↔ 源码底座（不随专家包分发） 全部核对 |

---

## 2. 请求入口与鉴权（生产实读）

```
POST https://datacenter.eccang.com/mpp/api/<path>
Content-Type: application/json
x-access-token: <用户 SSO JWT>
x-project-token-v2: <同上，两值相同>
```
- **basepath 由 Yapi 项目配置坐实为 `/mpp/api`**（此前 源码底座按 `doc/scripts` 推断的待确认项，已确认）。
- 网关路由 `mpp-api /mpp/api/**` 属共享 ns 的 hub-gateway 配置（生产网关配置（不随专家包分发）），只是路径前缀→服务名元数据，不是业务口径。
- 内部 Feign 路径（从 500 错误信息实读）：`http://mpp-hologres/user-account/queryOverview`、`http://mpp-hologres/user-account/moreAnalysis` —— **内部路径 ≠ 对外路径**，专家只走对外 `/mpp/api/**`。
- token 机制：**因用户而异，一次填写存入包外本地文件、后续优先读取**，绝不内置进专家包；过期（401 / 中文鉴权异常）时必须停下，用户在自己的终端运行 `yecai_secure_call.py configure` 重新录入令牌后才能继续。见 SKILL.md 铁律 2。

---

## 3. 店铺 tab 功能地图（页面实读）

**6 个主 tab**：店铺（实测）/ SellerSKU / 仓库SKU / 运营负责人 / 订单统计 / RMA。默认进入 SellerSKU，需手动切到「店铺」。

**店铺 tab = 图表概览页（无列表）**：
- 顶部筛选：平台、店铺、仓库、币种(RMB)、时区(UTC +8)、时间类型(付款时间)、开始/结束日期、仓库SKU 输入类型下拉 + 输入框；「添加过滤条件」可加 站点 / 仓库属性 / SellerSKU / 运营负责人 等（复选框 0–6 是「条件显示开关」）。
- 按钮：搜 索 / 重 置 / 更多分析 / 店铺维度 / 利润设置 / 自定义列 / 下载（erp download）。
- **3 个汇总卡片** → `queryOverview`：毛利 ¥9,540,264.794、总收入 ¥23,659,174.891、总支出 ¥14,118,910.097（毛利率 40.32%）。
- **3 个分布图**（利润分布 / 收入分布 / 支出分布，各带「20项」指标下拉）→ `queryDetail`。
- **「店铺维度」下拉 3 项**：平台 / 店铺 / 仓库 → 只重发 `queryDetail`，`dimension` 变为 `platform` / `userAccount` / **`warehouseCode`**。
- **「更多分析」** → 展开维度/指标面板，发 `queryDynamicField`（Yapi 未收录）+ `queryMoreAnalysis`；面板里 **11 个维度** + **29 个指标**复选框，提交按钮文案为「确 定」（截图里的蓝色「查询」即此按钮）；勾选本身不发请求，**点「确 定」且选择有变化才发请求**。
- 更多分析结果：列表 + 分页（共 22 条 / 20 条每页 / 跳页），右上角下载图标。

---

## 4. 店铺 tab 接口清单（4 + 2）

| # | 接口 | 触发 | Yapi | 返回 |
|---|---|---|---|---|
| 1 | `POST /mpp/api/user-account/queryOverview` | 进入/切维度/搜索 | ✅ id 125219 | 汇总对象（totalRevenue / grossCharge / grossProfit / grossProfitRate / 各费用分项） |
| 2 | `POST /mpp/api/user-account/queryDetail` | 进入/切维度/搜索 | ✅ id 125231 | `{records[], pageNo, pageSize, total}`，分布图数据 |
| 3 | `POST /mpp/api/user-account/queryDynamicField` | 点「更多分析」 | ❌ **Yapi 未收录** | `{viewType[11], indexFields[29], initIndexFields[5], mapData[11]}` —— 维度/指标权威字典 |
| 4 | `POST /mpp/api/user-account/queryMoreAnalysis` | 更多分析面板点「确 定」 | ✅ id 125223 | `{records[], pageNo, pageSize, total}`，动态维度+指标列表 |
| 5 | `POST /hub/api/common/select/list` | 页面初始化 | 公共 hub | 22 组 `optionType` 下拉（平台/店铺/站点/币种/仓库/仓库属性…） |
| 6 | `POST /hub/api/common/userAccount/list` | 店铺下拉 | 公共 hub | 116 个店铺 `optionLabel/optionValue`，body 带 `selectOptionsConditionList:[{selectType:"platform",selectValue:[]}]` |

> 另有 18 个 Yapi 接口全量索引见 §9；只对店铺 tab 的 4 个业务接口做逐条件验证。

---

## 5. 参数组装规则（核心，94 个真实请求逐个验证）

### 5.0 基准 body（页面抓包原文，店铺 tab / 近 7 天 / RMB / 店铺维度）

```jsonc
{
  "selectOptionsConditionList": [
    {"selectType": "platform",         "selectValue": []},
    {"selectType": "userAccount",      "selectValue": []},
    {"selectType": "warehouse",        "selectValue": []},
    {"selectType": "warehouseVirtual", "selectValue": []}
  ],
  "timeCondition": {
    "timeType": "payTime", "timeZone": "+8",
    "startTime": "2026-11-28 00:00:00", "endTime": "2026-12-04 23:59:59"
  },
  "inputOptionsConditionList": [{"inputType": "warehouseSku", "inputValue": []}],
  "currencyCode": "RMB",
  "dimension": "userAccount"                       // queryOverview / queryDetail
  // 以下为各接口追加：
  // queryDetail:        + "pageTotalType": 0
  // queryMoreAnalysis:  + "viewType":["userAccount"], "indexFields":[5个默认],
  //                      "sortField":"totalRevenue", "sortOrder":"desc",
  //                      "pageNo":1, "pageSize":20
}
```

### 5.1 `dimension` —— 3 个合法值（店铺维度下拉 / queryDetail / queryOverview）

| 页面文案 | 传值 | 验证 |
|---|---|---|
| 店铺 | `userAccount` | ✅ 200，total=44 |
| 平台 | `platform` | ✅ 200，total=14 |
| 仓库 | **`warehouseCode`** | ✅ 200，total=22（**不是 `warehouse`**，最易错） |

> 更多分析里 `dimension` 与 `viewType` 首项保持一致；非法 `dimension` 实测仍返回 200（后端兜底），**不要依赖兜底**。

### 5.2 `viewType` —— 11 个维度（来自 `queryDynamicField`，逐个请求验证全部 200）

| 中文 | value | 中文 | value |
|---|---|---|---|
| 平台 | `platform` | 销售负责人 | `sellerResponsibleCode` |
| 店铺 | `userAccount` | 开发负责人 | `developResponsibleCode` |
| 收货国家 | `recipientCountry` | 采购负责人 | `purchaseUserCode` |
| 仓库 | `warehouseCode` | 平台sku负责人 | `productSkuUserCode` |
| 一级品类 | `warehousePcName1Id` | 二级品类 | `warehousePcName2Id` |
| 三级品类 | `warehousePcName3Id` | 仓库属性 | `warehouseVirtual` |

- `mapData` 给出「维度值→展示名列」映射：`warehouseCode→warehouseName`、`userAccount→platformUserName`、`sellerResponsibleCode→sellerResponsibleName`、`warehousePcName1Id→warehousePcName1` 等 11 条（专家做结果解读时用）。
- **★ 组装坑**：`viewType` 缺失 / 空数组 / 非法值 → **500**（`eccang.error.code.9999`），Yapi 的 `required` 里**没有** `viewType`，但实测它是 queryMoreAnalysis 的事实必传。

### 5.3 `indexFields` —— 29 个指标（来自 `queryDynamicField`，逐个请求验证全部 200）

| 中文 | value | 中文 | value |
|---|---|---|---|
| 总收入 | `totalRevenue` | 总支出 | `grossCharge` |
| 销售金额 | `salesAmountGoods` | 毛利 | `grossProfit` |
| 销量 | `warehouseSkuUnitSales` | 线下费用汇总 | `mFeeTotal` |
| 平台运费 | `warehouseSkuShipFee` | 平台补贴 | `warehouseSkuSellerRebate` |
| 平台手续费 | `warehouseSkuFinalValuefee` | 支付手续费 | `warehouseSkuPlatformfee` |
| FBA费 | `warehouseSkuFbaFee` | 其他费用 | `warehouseSkuOtherFee` |
| 退款金额 | `rmapWarehouseAmountTotalPrice` | 采购成本 | `warehouseSkuPurchaseCostReceiving` |
| 采购运费 | `warehouseSkuPurchaseShipFeeReceiving` | 采购税费 | `warehouseSkuPurchaseTaxationFeeReceiving` |
| 管理费 | `warehouseSkuManagementCost` | 头程运费 | `warehouseSkuShippingFeeReceiving` |
| 预估头程运费 | `forecastWarehouseSkuFirstCarrierFreight` | 头程税费 | `warehouseSkuTariffFeeReceiving` |
| 预估头程税费 | `forecastWarehouseSkuFirstTariffFee` | 包材费用 | `warehouseSkuPackageFee` |
| 尾程费用 | `warehouseSkuShippingFee` | 采购成本-退货 | `returnWarehouseSkuPurchaseCostReceiving` |
| 采购运费-退货 | `returnWarehouseSkuPurchaseShipFeeReceiving` | 采购税费-退货 | `returnWarehouseSkuPurchaseTaxationFeeReceiving` |
| 管理费-退货 | `warehouseSkuManagementReturnCost` | 头程运费-退货 | `returnWarehouseSkuShippingFeeReceiving` |
| 头程税费-退货 | `returnWarehouseSkuTariffFeeReceiving` | | |

- **默认 5 个**（`initIndexFields`）：`totalRevenue` / `salesAmountGoods` / `grossCharge` / `warehouseSkuUnitSales` / `grossProfit`。
- 缺失 / 空 / 非法 `indexFields` 实测仍 200（后端兜底），但**必须传**，否则结果列不符合预期。

### 5.4 顶层字段逐个验证

| 字段 | 合法值 / 规则 | 验证结果 |
|---|---|---|
| `currencyCode` | **6 个**：`RMB` `USD` `EUR` `GBP` `JPY` `AUD`（Yapi + `optionType=4` 双向确认） | 6/6 ✅ 200。**★ 与 A 业务不同：本业务 AUD 合法**，严禁套用 A 的「AUD 不可用」结论 |
| `timeCondition.timeType` | `payTime` 付款 / `auditTime` 审核 / `createTime` 创建 / `accountTime` 核算 / `shipTime` 发货（默认） | 5/5 ✅ 200 |
| `timeCondition.timeZone` | `+8` / `+0` / `-5` / `-8` 等 | 4/4 ✅ 200 |
| `timeCondition.startTime/endTime` | `yyyy-MM-dd HH:mm:ss`；页面日期自动补 `00:00:00` / `23:59:59` | ✅ |
| `selectOptionsConditionList[].selectType` | `platform` / `userAccount` / `warehouse` / `warehouseVirtual`（Yapi 定义）；实测 `site` / `operationManager` 也 200 | 6/6 ✅ 200，值取 `optionValue` 非 `optionLabel` |
| `inputOptionsConditionList[].inputType` | `warehouseSku` / `productTitle`（Yapi 定义）；实测 `productSku` / `platformOrder` / `sellerSku` 也 200 | 4/4 ✅ 200 |
| `pageTotalType` | **`0`=当前页（records=20）/ `1`=所有页汇总（records=44）/ `2`=同 0** | 3/3 ✅，★ 这是「所有页汇总 vs 当前页汇总」的开关 |
| `sortField` | 必须是合法驼峰字段（如 `totalRevenue` / `grossProfit` / `warehouseSkuUnitSales` / 维度值） | 3/3 ✅；**非法值 → 500**（SQL 拼字段名，与源码底座（不随专家包分发） 的 `${dto.sortField}` 一致） |
| `sortOrder` | `asc` / `desc` | 2/2 ✅ |
| `pageNo` / `pageSize` | 默认 1 / 20；`pageSize=50/100` 均返回全部 44 条 | 3/3 ✅ |
| `dimension` / `viewType` / `indexFields` | 见 §5.1~5.3 | — |

### 5.5 下拉数据源 `/hub/api/common/select/list`（22 组 optionType，页面查询条件取值依据）

| optionType | 含义 | 条数 | 示例 |
|---|---|---|---|
| `1` | 平台 | 17 | aliexpress / amazon / b2c / bestbuy3p … |
| `2` | 店铺 | 116 | Calefort_US_BR … |
| `3` | 站点 | 4 | CA / DO / PR / US |
| `4` | **币种** | 6 | RMB / USD / EUR / GBP / JPY / AUD |
| `5` | 运营负责人 | 41 | LY246 … |
| `6` | 仓库 | 75 | Calefort_US_US / CGNZCK … |
| `7`/`8` | 品类（一/二级） | 40 / 84 | 含 `ec_empty`=未分类 |
| `9` | 国家 | 10 | FA / IL / CA … |
| `11`/`12`/`13` | 订单状态 / 订单类型 / 物流 | 6/4/253 | — |
| `warehouseVirtual` | **仓库属性** | 4 | 自营 / 第三方 / 平台仓 / `--`(空) |
| 其余 | settlementType / settlementStatus / orderType / productType / multiChannelDelivery / 10 / 14 / 15 / 16 | — | — |

> 店铺下拉另走 `/hub/api/common/userAccount/list`（116 个），body 需带 `selectOptionsConditionList:[{"selectType":"platform","selectValue":[]}]`。

---

## 6. ★ 5 个组装坑（94 用例里唯一的 5 个非 200，全部 500 / `eccang.error.code.9999`）

| # | 用例 | 结果 | 根因 |
|---|---|---|---|
| 1 | 缺失 `currencyCode` | 500 | 汇总金额换算必需，后端无兜底 |
| 2 | 缺失 `viewType` | 500 | queryMoreAnalysis 事实必传，**Yapi required 未列** |
| 3 | `viewType` 空数组 `[]` | 500 | 同上 |
| 4 | `viewType` 非法值 | 500 | 维度白名单校验 |
| 5 | `sortField` 非法值 | 500 | `${dto.sortField}` 直接拼 SQL 列名 |

同时发现 **Yapi `required` 与实际行为不一致**（专家组装时以实测为准）：
- `queryOverview` Yapi required = `timeCondition / currencyCode / dimension`；实测**缺失 timeCondition、dimension 仍 200**（后端兜底），只有 currencyCode 真会 500。
- `queryMoreAnalysis` Yapi required = `sortOrder / sortField / timeCondition / pageNo / pageSize / currencyCode`；实测**缺失这些大多仍 200**，但**缺失 viewType 必 500** —— Yapi 漏列了最关键的 `viewType`。
- `queryDetail` Yapi required = `timeCondition / pageTotalType / currencyCode`，`dimension` 非必填；但页面始终传 `dimension`。

---

## 7. 与页面 / Yapi / 源码 三方对比结论

1. **数值完全吻合**：`queryOverview` 返回 `grossProfit=9540264.794` / `totalRevenue=23659174.891` / `grossCharge=14118910.097` / `grossProfitRate=40.32%`，与页面 3 个汇总卡片逐项一致。
2. **Yapi 覆盖缺口**：页面实际请求 6 个接口，其中 `queryDynamicField` **不在 Yapi 18 个接口里** —— 专家的维度/指标字典必须走它，不能只靠 Yapi。
3. **源码闭环**：`SearchConditionDto` 的 `timeCondition / selectOptionsConditionList / inputOptionsConditionList / currencyCode / dimension / viewType / indexFields / sortField` 与实测 body 一一对应；`MppExportTypeEnum` / 17 个导出 Handler 属导出链路，已完成端到端实测（见 `export-contract.md`）。
4. **内部路径实读**：500 响应里暴露 `http://mpp-hologres/user-account/moreAnalysis` 等内部 Feign 路径，与 源码 `Urls.java` 结论一致（对外 `/mpp/api/**` ≠ 内部路径）。
5. **UI 交互规律**：勾选维度/指标复选框**不发请求**；点「确 定」且选择有变化才发 `queryMoreAnalysis`；「搜 索」属顶部筛选区，切维度下拉只重发 `queryDetail`。

---

## 8. 18 个 Yapi 接口全量索引（后续 tab 逐个验证，不展开）

| 分类 | 接口 | 请求字段（顶层） | required |
|---|---|---|---|
| 店铺 | `/user-account/queryOverview` | timeCondition, selectOptionsConditionList, inputOptionsConditionList, currencyCode, dimension | timeCondition, currencyCode, dimension |
| 店铺 | `/user-account/queryDetail` | + pageTotalType | timeCondition, pageTotalType, currencyCode |
| 店铺 | `/user-account/queryMoreAnalysis` | + pageNo,pageSize,sortField,sortOrder,viewType,indexFields(实测) | sortOrder,sortField,timeCondition,pageNo,pageSize,currencyCode |
| SellerSKU | `/seller-sku/page` `/seller-sku/queryTotal` | + pageTotalType, viewType, managementCostEnabled | pageNo,pageSize,pageTotalType,sortField,sortOrder,currencyCode,timeCondition |
| 仓库SKU | `/warehouse-sku/page` `/warehouse-sku/queryTotal` | + dimension | 同上 |
| 运营负责人 | `/operations-manager/page` `/operations-manager/queryTotal` | + viewType | **page 版 required 含 viewType** |
| 订单统计 | `/order-statistic/page` `/queryTotal` `/detail` | detail 仅需 currencyCode,timeCondition,inputOptionsConditionList | — |
| RMA 退款 | `/rma-refund/queryPage` `/queryTotal` | **`sortFiled`（拼写错误！）** | queryPage: currencyCode,timeCondition,pageNo,pageSize,sortFiled,sortOrder |
| RMA 重发 | `/rma-resend/queryPage` `/queryTotal` | `sortField`（正常） | — |
| RMA 退件 | `/rma-return/queryPage` `/queryTotal` | `sortField`（正常） | — |

> ★ 跨 tab 易错点已提前标注：`rma-refund` 用 **`sortFiled`**，其余接口用 `sortField`（源码/Yapi 双确认）。后续 tab 验证时逐一复核。

---

## 9. 契约边界

1. **其余 5 个 tab**（SellerSKU / 仓库SKU / 运营负责人 / 订单统计 / RMA）的逐接口、逐条件验证 —— 按用户「一个一个功能来看」的节奏下一批继续。
2. **下载导出**：店铺 tab 顶部与更多分析面板右上角均有下载按钮；链路 `/hub/export/export/executeExport` → 下载中心 `fileOssUrl` → OSS 已完成端到端实测（15/15 成功），完整契约见 `export-contract.md`。**不套用 `gic-export-contract.md`**。
3. **生产页面真实抓包的更多细节**（自定义列、利润设置、添加过滤条件的全部下拉项）。
4. **Hologres 库表字段实读**（仅作字段字典/口径补充，专家运行时禁 SQL）。
5. **token 机制**：因用户而异，一次填写存入包外本地文件、后续优先读取，见 SKILL.md 铁律 2。

---

## 10. 隔离与安全复核

- 全文未引用 `gic-*.md` 任何结论；未出现 `可售天数` / `xpj_ads_*` / `INVENTORY_*` / `ntaycoe` 等库存罗盘口径。
- 明文 token 只存 `~/.dsh/yecai-center/yecai-runtime-token.local`，**未写入本文件 / `mpprofit-yapi-full.json` / 任何交付物 / MEMORY.md**；Yapi 原文里的 JWT 已打码。
- 94 个用例的完整 body 与响应摘要保存在 验证档案（不随专家包分发）（不含凭据；档案不随专家包分发）。
- 本契约仅描述店铺 tab 的接口与参数规则，不含批次决策信息。
