# 结算利润（mpf）接口契约

> **来源**：后端代码 `E:\playground\eccang\datacenter\ec-saas-mpf`（服务名 `mpf-api`）+ 生产接口实测（公司 `rbs`，2026-12-08）。
> **页面**：`https://home.eccang.com/entry/<entryId>/ERP/settlement_profit#/settlement-profit/index`
> **标注规则**：✅ 已实测通过 ｜ ⚠️ 代码可见但未实测 ｜ ❓ 待确认

## 0. 网关与认证

| 项 | 值 |
|---|---|
| 网关前缀 | **`/mpf/api/**`** ✅ 实测 200 |
| 主机 | `datacenter.eccang.com`（与 `gic` / `mpp` 同一个 host） |
| 认证 | `x-access-token` + `x-project-token-v2`（**与库存罗盘/多平台利润同通道**） |
| 调用方式 | `yecai_secure_call.py api --host datacenter --path /mpf/api/...`，**必须加 `MSYS_NO_PATHCONV=1`** |
| 返回外壳 | `{"code":"200","message":"true","data":...,"requestId":"...","copyright":"ECCANG"}` |
| 业务失败 | `code=eccang.error.code.9999` + 中文 message，**HTTP 仍是 200** |

> 与 `mpp` / `scs` 的 `/mpp/api/**`、`/scs/api/**` 是**不同服务**，参数校验、字段、导出枚举严禁互套。

## 1. 通用查询 DTO（`SearchConditionDto`）

### 1.1 分页与排序

| 字段 | 说明 |
|---|---|
| `pageNo` / `pageSize` | 缺省 `pageSize=20` |
| `sortField` / `sortOrder` | ⚠️ **直拼进 SQL（`${dto.sortField}`）**，非法列名会直接报错。已知可用：`reportPeriod`、`report_period`、`multiChannelDelivery`、`statementTime` |

### 1.2 时间条件 `timeCondition`（**必填，见 §3 坑 1**）

```json
"timeCondition": {"timeType":"settlementTime","timeZone":"+8",
                  "startTime":"2026-10-01 00:00:00","endTime":"2026-12-08 23:59:59"}
```

| `timeType` | 含义 | SQL 实际过滤列 |
|---|---|---|
| `settlementTime` | 结算日期（**页面默认**） | `statement_time` |
| `updateTime` | 更新时间 | `update_time` |
| `settlementRange` | 结算区间 | `period_start_date` / `period_end_date` **双端同时**落在区间内 |

- `timeZone`：页面固定 `+8`；服务端按 `timeZoneOffsetChar` 做时区偏移。
- 格式 `yyyy-MM-dd HH:mm:ss`，起止均含边界。

### 1.3 币种 `currencyCode`

| 值 | 含义 |
|---|---|
| `RMB` | 接口自行折算成人民币 ✅ 实测 |
| **`原币种`** | 不折算，各币种原值（⚠️ **是中文，不是 `ORIGINAL`**；与 ratel 的 `ORIGINAL` 不同，套用会失败） |

> 页面默认是「原币种」。**要合计必须切 `RMB`**，否则跨店铺/跨币种求和是废数。

### 1.4 下拉过滤 `selectOptionsConditionList`

```json
"selectOptionsConditionList":[{"selectType":"platform","selectValue":["tiktok"]}]
```

| `selectType` | 维度 |
|---|---|
| `platform` | 平台 |
| `userAccount` | 店铺 |
| `site` | 站点 |
| `multiChannelDelivery` | 多渠道配送 |
| `region` | 区域 |
| `businessModel` | 业务模式 |
| `settlementType` | 结算类型 |
| `settlementStatus` | 结算状态（枚举见 §1.6） |

### 1.5 输入框过滤 `inputOptionsConditionList`

```json
"inputOptionsConditionList":[{"inputType":"feeName","inputValue":["refund"]}]
```

| `inputType` | 含义 |
|---|---|
| `feeName` / `feeNameAlias` / `feeNameNotLike` | 费用名 / 别名 / 反向排除 |
| `orderId` / `orderPrimaryKey` / `serialNumber` | 订单号 / 主键 / 流水号 |
| `settlementResult` | 对账结果 |
| `importDistinctKeyList` | 导入去重键 |

> `inputValue` 为**数组**；单值和多值走两套 SQL 分支，传错类型直接 9999。

### 1.6 结算状态枚举（✅ `/mpf/api/common/settlement/status/list`，GET）

| optionValue | optionLabel |
|---|---|
| `1` | 已发货已结算 |
| `2` | 已发货未结算 |
| `3` | 已结算未发货 |

### 1.7 成本口径 `profitCostMethod`（⚠️ 客户端传不进去）

- 取值：`DEFAULT` / `FIFO` / `MONTHLY_AVERAGE` / `MOVING_FIXED`
- **由服务端 `CostMethodProvider` 按公司配置注入**，前端传了也不生效。
- 含义：**同一家公司同一期间，成本口径由公司级配置决定，不是每次查询可选**。这与 ratel 那套「每次显式传 costType」完全不同——**不要照搬 ratel 的 costType 经验**。
- 影响：结算利润的「出库成本 / 毛利 / 净利润」是公司当前计价方式下的结果；跨公司、跨期间对比前必须先确认计价方式是否被改过。

## 2. 七个页签 → 七个接口

页面页签：**店铺 / SellerSKU / 仓库SKU / 负责人 / 订单汇总 / 结算报告 / 费用项目映射**。

| 页签 | 接口 | 返回字段数 | 实测 total（rbs，2026-10-01~12-08） |
|---|---|---|---|
| 店铺 | `/mpf/api/user-account/queryPage` | 19 | 86 ✅ |
| SellerSKU | `/mpf/api/seller-sku-group/queryPage` | 26 | 9,236 ✅ |
| 仓库SKU | `/mpf/api/warehouse-sku/queryPage` | 23 | 7,642 ✅ |
| 负责人 | `/mpf/api/manager/queryPage` | 21 | 84 ✅ |
| 订单汇总 | `/mpf/api/order-summary/page` | 35 | 22,868 ✅ |
| 结算报告 | `/mpf/api/report/page` | 39 | 233,567 ✅ |
| 费用项目映射 | `/mpf/api/fee-item/query-ec-fee-item` | — | ✅ |

配套：

| 接口 | 用途 |
|---|---|
| `*/queryTotal`（店铺/SellerSKU/仓库SKU/负责人/订单汇总/结算报告） | 当期合计，与 `queryPage` **成对**（body 相同、仅路径不同） |
| `*/queryDetail`（店铺/SellerSKU/仓库SKU/负责人/订单汇总） | 行下钻明细，返回 `Map<String, List<Map>>` |
| `/mpf/api/order-summary/queryOrderDetail` | 单订单明细 |
| `/mpf/api/order-summary/queryOrderSellerSku` / `queryOrderWarehouseSku` | 订单内 SKU 拆分 |
| `/mpf/api/user-account/queryCompanyFee` | 店铺的公司级费用 |
| `/mpf/api/common/settlement/status/list` · `/settlement/sku-map/list` | 下拉枚举（GET） |
| `/mpf/api/settlement-task/page` | 对账任务列表（实测 total=0） |
| `/mpf/api/report-import/upload` | 账单导入（multipart，**写操作**） |
| `/mpf/api/upload-record/upload-record` | 上传记录 |
| `/mpf/api/api-track/apiSummary` | 接口调用追踪（运维用） |

## 3. 实测踩坑（按危险程度排序）

### ⚠️ 坑 1：缺 `timeCondition` → 静默返回 `total=0`，不报错

实测：同一接口，只传 `{"pageNo":1,"pageSize":3}` → `total=0`、`records=[]`、**HTTP 200、code 200**。
补上 `timeCondition` → `total=233,567`。

**这是本域最危险的坑**：看起来「这家公司没数据」，实际是漏了时间条件。**任何「没数据」的结论，必须先回看请求里有没有 `timeCondition`。**

### ⚠️ 坑 2：`order-summary/page` 缺条件数组 → NPE 9999

```
系统异常:Cannot invoke "java.util.List.add(Object)" because "selectOptionsCondition" is null
```
**必须显式传 `"selectOptionsConditionList":[]` 和 `"inputOptionsConditionList":[]`**（空数组也要传），否则报错。

### ⚠️ 坑 3：币种是中文 `原币种`，不是 `ORIGINAL`

传 `ORIGINAL` 不会被识别为不折算。要合计就传 `RMB`。

### ⚠️ 坑 4：汇总 / 明细是两个不同导出类型，不是同接口换参数

页面上的「汇总 | 明细」切换，在导出侧对应两个 `exportType`（`USER_ACCOUNT_GROUP` vs `USER_ACCOUNT_DETAIL` 等），不是同一个 type 加参数。

### ⚠️ 坑 4b：明细类查询/导出**必须**传 `timeCondition.dateType`（实测）

`dateType` ∈ `day` / `month`。缺失时后端 `getAllTimes()` 直接抛 `IllegalArgumentException("时间类型异常")`：

- **明细查询**：`*/queryDetail` 返回 `系统异常:时间类型异常`（能直接看到原因）。
- **明细导出**：任务提交成功，但 30~90 秒后状态变 `处理失败`，`remark` 只有一句 `导出过程发生异常: 导出任务执行失败`——**原因被框架吞掉，极易误判成 token 失效或没数据**。

| 类型 | `dateType` 必需性 | 实测 |
|---|---|---|
| 汇总类（`*_GROUP` / `MANAGER` / `ORDER_SUMMARY`） | 非必需 | 不传可成功 |
| 明细类（`*_DETAIL` / `WAREHOUSE_SKU_EC_FEE_ITEM_DETAIL`） | **必需** | 不传 4/4 失败；传 `day` 后 4/4 成功 |

> 结论：**结算利润域的所有请求都建议显式带上 `dateType`**，成本为零，能避免一整类「静默失败」。

### ⚠️ 坑 5：`sortField` 直拼 SQL

`${dto.sortField}` 直接拼进 ORDER BY。传不存在的列名会抛 SQL 异常（表现为 9999 系统异常），不是参数校验错误。

### ⚠️ 坑 6：`queryDetail` 的费项列名是**小写** `fx039`，不是 `FX039`（2026-12-08 实测）

`user-account/queryDetail` 返回的费项列键名全为小写：`fx001` … `fx070`。而费项字典 `fee-item/query-ec-fee-item` 与 `report/page` 的字段是大写 `ecFeeItemCode`（`FX039`）。

**大小写写错不报错、静默返回 0** —— 取大写会得到「所有店铺都没有店铺级费用」的错误结论。用 Python 取值时注意 `data.data[0]` 的键是 `fx039` 形态；比对字典时统一 `.lower()`。

实测影响：FX047（其他支出）店铺级合计 -234,227.02、FX039（广告费）-118,989.36、FX033（仓储费）-17,138.25 等 7 个「店铺级」费项，**只存在于店铺维度**，SellerSKU / 订单汇总 / 负责人三个维度恒为 0（因为店铺级费用没有订单号，装不进订单归集维度）。这 7 项合计 -370,048.98，解释了「店铺维度净利 1,760,103.93 vs SKU 维度 2,131,747.96」差额的 99.94%。

> 结论：**店铺维度是唯一完整口径**，做盈亏判定必须用它；SKU/订单维度会系统性少计店铺级费用、虚增净利润。差额不是漏单、不是重复、不是币种问题，**不应调账**。

### ⚠️ 坑 7：`selectOptionsConditionList` 里的 `accountingDimension` 被静默忽略

传 `{"selectType":"accountingDimension","selectValue":[...]}` **不报错但完全不生效**，返回结果与不传一模一样。想筛店铺级费用只能靠 `queryDetail` 的 fx 列比对，不能靠条件列表。`selectType=platform` 实测有效。

### ⚠️ 坑 8：`user-account/queryDetail` 的返回结构

`data.data` 是数组，**第 0 行 `groupTime="总计"`**，其后才是各期行（`dateType=month` 时按自然月）。不要把第 0 行当月份数据。

### ⚠️ 坑 9：两个「看起来像金额接口」的字典接口

`fee-item/query-ec-fee-item`（66 条）与 `user-account/queryCompanyFee` **返回的都是费项字典，不是金额**。名字里的「fee / CompanyFee」容易误判成金额查询。

## 4. 字段清单（实测返回，按页签）

### 4.1 店铺 `user-account/queryPage`（19）
`orderCurrency, orderCurrencySymbol, userAccount, userAccountAlias, platform, platformName, saleQuantity, returnQuantity, settlementAmount, platformIncome, outboundCost, offlineCost, grossProfit, grossProfitRate, tax, platformOut, otherUnKnownType, profit, profitRatio`

### 4.2 SellerSKU `seller-sku-group/queryPage`（26）
`orderCurrency, orderCurrencySymbol, sellerSku, productList, warehouseSkuCombine, warehouseSkuStr, productSkuUserNames, productSkuUserCodes, productSkuUserName, productSkuUserNameStr, userAccount, userAccountAlias, platform, site, platformName, saleQuantity, settlementAmount, platformIncome, outboundCost, offlineCost, grossProfit, grossProfitRate, tax, platformOut, profit, profitRatio`

### 4.3 仓库SKU `warehouse-sku/queryPage`（23）
`orderCurrency, orderCurrencySymbol, warehouseSku, productTitle, productTitleUrl, warehousePcName1, warehousePcName3, platformUserName, userAccount, platform, site, saleQuantity, returnQuantity, settlementAmount, platformIncome, outboundCost, offlineCost, grossProfit, grossProfitRate, tax, platformOut, profit, profitRatio`

### 4.4 负责人 `manager/queryPage`（21）
`productSkuUserCode, productSkuUserName, userAccount, platformUserName, platform, site, saleQuantity, returnQuantity, orderCurrency, settlementAmount, platformIncome, outboundCost, offlineCost, grossProfit, grossProfitRate, tax, platformOut, otherUnKnownType, profit, profitRatio, orderCurrencySymbol`

> ⚠️ 未绑定负责人会返回 `productSkuUserCode="ec_empty"`、`productSkuUserName="未绑定负责人"` —— **汇总时不能当成正常负责人过滤掉**，那部分费用会凭空消失。

### 4.5 订单汇总 `order-summary/page`（35）
`orderId, platformUserName, userAccount, platform, warehouseCode, warehouseName, warehouseNameStr, settlementStatus, settlementStatusCode, orderType, orderTypeValue, isMerge, dateCreate, dateWarehouseShipping, statementTime, warehouseSkuStr, statementTimes, saleQuantity, returnQuantity, orderCurrency, orderCurrencySymbol, settlementAmount, platformIncome, outboundCost, offlineCost, grossProfit, grossProfitRateBigDecimal, grossProfitRate, tax, platformOut, netProfit, netProfitRateBigDecimal, netProfitRate, warehouseSku, systemNote`

### 4.6 结算报告 `report/page`（39，行 = 一笔费用）
`orderPkId, orderId, serialNumber, statementTime, settlementRange, feeName, feeNameAlias, sourceType, sourceTypeDesc, matchingStatus, ecFeeItemCode, ecFeeItemName, feeType, accountingDimension, currency, currencySymbol, feeAmount, userAccount, platformUserName, platform, dataSource, accountCheckType, accountCheckStatus, accountCheckResult, accountCheckTime, remark, updateTime, operatorUserId, operatorUserName, importDistinctKey, waybillNumber, retailerName, packageNumber, reportType, reportDate, periodStartDate, periodEndDate, multiChannelDelivery, salesType, headerLanguage`

关键字段含义：
- `orderPkId` = `公司/平台/订单号/店铺/流水号/费用名/` 复合主键
- `feeType` ∈ `平台收入` / `平台支出`
- `ecFeeItemCode` = 易仓费项编码（如 `FX001` 商品销售额、`FX002` 商品退款、`FX045` 其他支出）
- `accountCheckStatus` = 对账状态；`3` 时 `accountCheckResult` 为「订单不存在」
- `feeAmount` 已带正负号（收入正、支出负）

### 4.7 合计 `report/queryTotal`
`{feeAmountTotal, currency, currencySymbol}` —— **只有费用总额**，不是利润。

## 5. 指标口径（从字段推得，页面列名对照）

| 页面列 | 字段 | 关系 |
|---|---|---|
| 结算金额 | `settlementAmount` | 平台实际结算总额 |
| 平台收入 | `platformIncome` | 平台侧收入合计 |
| 平台支出 | `platformOut` | 负数 |
| 出库成本 | `outboundCost` | 负数，**按公司计价方式**（`profitCostMethod`） |
| 线下成本 | `offlineCost` | 负数 |
| 毛利 | `grossProfit` | ≈ 平台收入 + 出库成本 + 线下成本 |
| 毛利率 | `grossProfitRate` | 字符串百分比（如 `"57.13%"`），**不是数值** |
| 税费 | `tax` | |
| 未知分组 | `otherUnKnownType` | 未能归类的费用 |
| 净利润 | `profit`（店铺/SKU/负责人） / `netProfit`（订单汇总） | **同一概念两个字段名，跨页签汇总时注意** |
| 净利率 | `profitRatio` / `netProfitRate` | 字符串百分比 |

## 6. 实测结论（原「待验证」项，2026-12-08 已闭环）

1. **导出入口唯一**：`POST /hub/export/export/executeExport`（`--host datacenter`）。
   - `/mpf/api/export/executeExport`、`/mpf/api/module-export/executeExport`、`/mpf/export/executeExport`、`/mfc/export/executeExport` **全部 404**（网关未配这些前缀，或服务未暴露）。
   - body 只要 `{"exportType": ..., "exportCondition": {...}}`；`exportCategory` / `isUrl` 不生效，固定走下载中心模式，`data` 返回 32 位 `uniqueId`。⚠️ **`suffix:"ZIP"` 对结算报告两项生效**（v1.3.0 页面实测，产出 zip 而非 xlsx），详见 `export-contract.md` §4.1。
2. **「汇总 | 明细」= 两个 exportType**，已实测出完整映射，见 `export-contract.md` 第 1 节。
3. **页面默认「结算日期 = 当月」只是前端默认值**，接口层无默认：缺 `timeCondition` 直接 0 条。报告里必须显式回显时间口径。
4. **`queryDetail` 返回结构**：`DataResult<Map<String, List<Map>>>`，取 `data.data`；**第 0 行是合计行**（`groupTime="总计"`），其余为明细行。店铺/SellerSKU/仓库SKU/负责人/订单汇总五个页签同构。
5. **★ 更正（v1.3.0）**：结算报告与费用项目映射两个页签的导出**可用**。此前写「hub 未注册、不可用」是因为用错枚举名（`REPORT` / `REPORT_BILL` / `EC_FEE_ITEM` / `PLATFORM_FEE_ITEM`）；页面真实枚举带 `SETTLEMENT_` 前缀（`SETTLEMENT_REPORT` / `SETTLEMENT_REPORT_BILL` / `SETTLEMENT_EC_FEE_ITEM` / `SETTLEMENT_PLATFORM_FEE_ITEM`），四个按钮全部实测跑通（2 zip + 2 xlsx）。提交被拒时**先核对枚举字面值**，详见 `export-contract.md` §3 / §6。
6. **逐 tab 契约已落地（v1.3.0）**：七页签 + 下载中心共 **8 份 `references/tab-settlement-*.md`**，含意图识别卡、汇总/明细双视图硬差异、全部查询条件与值域、点击店铺 / SKU / 产品 / 负责人 / 订单号的下钻详情全维度、列定义。本文件只保留通用 DTO 与跨 tab 结论，**具体某个 tab 的参数组装以对应手册为准**。
