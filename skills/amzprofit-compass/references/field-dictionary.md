# 字段与枚举字典

> **★ v1.4.0 集成适配（必读，优先于下文）**：本契约内化自独立 `amzprofit-center-v0.3.7`，端点 / 参数 / 口径 / 陷阱为实测资产、原样保留；但运行语境已并入业财中心总团——① 唯一 HTTP 通道是 `yecai_secure_call.py`，业务一律 `api --host datacenter --path /ratel/api/<接口>`、导出 `--path /ratel/export/export/executeExport`、导入走 `upload`；② 本包脚本 **无 `--allow-write` 参数**，下文出现的 `--allow-write` 一律理解为「写/导入前说明影响面 + 二次确认 + 按 6/7 项回传」的流程要求，不得照抄该参数；③ 下文 `resolve` 子命令**不集成**，公司码走总团 Phase 0.5 `userinfo --refresh` 回填；④ 下文三位代表人名（林澈/苏牧/顾砚）为原团三域分工，本团已**压缩为单一代表「沈岚」**一人承接三域，见 `../SKILL.md`。


> 用法：先在这里查枚举值和列命名规则，再去 `api-contract.md` 组请求。
> 检索建议：`grep -n "^## \|^### " field-dictionary.md` 定位小节。

## 1. 币种与汇率列命名 `[实测 + 源码]`

`currencyCode` 两种形态，含义完全不同：

| 传值 | 含义 | 金额列 |
|---|---|---|
| `ORIGINAL`（大写） | 原币种，**不做换算**；⚠️ 仅 `queryPage` 可用，`queryTotal` 传它返回全零 | 各站点原币列 |
| `rmb` / `usd` / `eur` / `gbp` / `jpy` / `cad` / `mxn`（**小写**） | 换算到该币种 | `to_{币种}_{chargeType}`，如 `to_rmb_ord` |

**列命名规则（源码 mapper）**：`to_${currencyCode}_${chargeType}`
→ 所以 `currencyCode` 必须是小写、`chargeType` 必须有值，否则拼出 `to_rmb_` 这种不存在的列。

## 2. `chargeType`：两套口径 `[源码]`

| 值 | 含义 |
|---|---|
| `ord` | 下单口径 |
| `settle` | 结算口径 |

同一个店铺同一个期间，两种取法的金额**不一样**。任何报表结论都必须写明用的是哪一个。

## 3. `costType`：四套成本口径 `[源码]`

| 值 | 口径 | 说明 |
|---|---|---|
| 1 | 商品成本配置 | 手工/导入维护的成本，最常用 |
| 2 | FBA进销存 | 按 FBA 批次进销存计价 |
| 4 | ERP先进先出 | 取 ERP 的 FIFO 成本 |
| 5 | 月末加权成本 | 按月加权平均 |

字段前缀规则（源码 `亚马逊费用项映射.xlsx` 说明页）：`ctm_`(1) / `fba_fifo_`(2) / `erp_fifo_`(4) / `avg_`(5)；
后端对外为无前缀统一字段，由 `costType` 决定取哪一列。
退货返还成本前缀不同：`CTM=ctm_`，`FBA_FIFO` 与 `ERP_FIFO` **无前缀（共用）**，`MONTH_AVG=avg_`。

## 4. 12 组公共枚举 `[实测 GET /common-select/list-enums]`

| optionType | 中文 | 值 |
|---|---|---|
| `currency` | 币种 | `ORIGINAL` 原币种 / `RMB` / `USD` / `EUR` / `JPY` / `GBP` / `CAD` / `MXN` |
| `transactionStatus` | 交易状态 | `已推迟` / `已发放` |
| `sellerStatus` | 销售状态 | 1 在售 / 2 停售 / 3 下架 / 4 已删除 |
| `groupFundTransferStatus` | 划款记录-划款状态 | `Succeeded` / `Failed` / `Unknown` / `Processing` |
| `fundTransferStatus` | 划款状态 | `NoFundsDisbursed` 未划款 / `Unknown` / `Processing` 划款中 / `Failed` / `Succeeded` 已划款 / `PartFundsDisbursed` 部分划款 |
| `settlementStatus` | 结算状态 | 0 未结算 / 1 已结算 / 2 部分结算 |
| `shippedStatus` | 发货状态 | 0 未发货 / 1 已发货 / 2 部分发货 |
| `fulfillmentChannel` | 配送方式 | `FBA` / `FBM` / `MCF` |
| `settlementType` | 结算类型 | -3 `--` / -2 已发货未结算 / -1 未发货已结算 / 0 已发货本月结算 / 1~12 已发货 N 月后结算 / 13 已发货 1 年后结算 |
| `orderType` | 订单类型 | `order` / `refund` / `return` |
| `verifyStatus` | 对账状态 | 0 未对账 / 1 对账成功 / 2 对账失败 / 3 对账中 |
| `saleStatus` | 仓库SKU销售状态 | 0 未指定 / 1 清货 / 2 待下架 / 3 在线产品 / 4 订制类 / 5 平台下架 / 6 强制淘汰 / 7 新品 |

⚠️ **`currency` 枚举给的值是大写（`RMB`），但查询参数要用小写（`rmb`）**，只有 `ORIGINAL` 保持大写。
这一条是「枚举字典」与「请求参数」口径不一致的典型，照抄枚举会报 `column "to_rmb_" does not exist`。

## 5. 配送方式与费用归属 `[项目文件]`

费用项按 `fulfillmentChannel` 拆成 FBA / FBM、MCF 两套列，例如：

- `product_sales` + FBA → 「FBA销售额」
- `product_sales` + FBM/MCF → 「FBM销售额」

所以「销售额」在不同配送方式下是两列，做汇总必须两列都算。详见 `fee-item-map.md`。

## 6. 金额字段处理 `[源码]`

- 金额/数量在接口里是**数值或数值字符串**，不保证格式统一 → 统一走 `scripts/amz_parse.py` 的 `num()`（去千分位、去百分号、空值归 0）
- 汇总列（`*_total`）**不在大数据 SQL 里算**，由后端或前端加总 → 报表侧不要拿 `*_total` 与行明细交叉验证，会误判
- 同名歧义：`liquidation_fee`（收入侧 `liquidationFee`）与 `liquidation_fee_expend`（支出侧）是两列，别合并
- **仓储费同名不同指标（源码 `totalFee()` 按 `pageType` 分叉）**：
  - 店铺维度（`pageType=0`/`11`/`12`）：`storageFeeTotal = storageFee + longTermStorageFee`
  - SKU / ASIN / 仓库SKU / 负责人（其余）：`storageFeeTotal = fbaMonthStorageFee + fbaLongtermStorageFee`
  - 广告同样是两套：店铺用 `otherTransactionFee + refundOtherTransactionFee`，其余用 `sdcost + spcost + sbCost + sbvCost`
  - 实测 11 月店铺 -56,402.72 vs SKU -38,547.51，差 17,855.21（可拆为 17,535.79 + 319.42）。**跨维不可互比，销售类字段才守恒**

## 7. 时间粒度 `[源码]`

| 端点 | 粒度来源 |
|---|---|
| `*/queryPage` | 期间内聚合 |
| `*/summary` | **`dateType`：`d` 按天 / `m` 按月**（必传；不是 `daily`）。`d` 返回每行带 `date=yyyy-MM-dd`，`m` 返回 `date=yyyy-MM` 且只有一行 |
| `/profit/dashboard/*` | `dashboardDateType`：`d` 日 / `w` 周 / `m` 月 / `q` 季 / `y` 年 |

## 8. 交易明细 57 列（`transaction-detail/query-page`）`[实测]`

> 与五维利润报表**不是一套列名**：这里没有 `*Total` 后缀，`total` 也不是 `totalFee`。**不得跨端点按名字对齐字段**。

| 分组 | 字段（样例） |
|---|---|
| 店铺与站点 | `platformUserName`(hknovaflow_DE) `userAccount`(hknovaflow_DE) `site`(DE) `marketplace`(Amazon.de) |
| 币种 | `currencyCode`(rmb) `currencySymbol`(**null**) `toRmb`(1.000000) |
| 时间 | `postedDateSite`(2026-12-12 17:50:47) `dateTimeSite`(2026-11-30 15:38:42) `warehouseShippingDateSite` `groupStartDateSite` `groupEndDateSite` `groupDateSiteRange`("2026-12-07 ~ ") |
| 状态 | `transactionStatus`(已发放) `postedStatus`(已发放) `fundTransferDateSite` `fundTransferStatus` `accountType`(Standard Orders) |
| 交易标识 | `settlementId`(28439745742) `amazonOrderId`(302-0011749-2341965) `amazonOrderIdOriginal` `merchantOrderId` `groupId` `type`(payment_order) `feeType`(payment_order) |
| 配送 | `fulfillmentChannel`(FBA) |
| 商品与仓库 | `sellerSku`(E45046007#NFFBAFL) `asin` `parentAsin` `warehouseSku`(E45046007) `warehouseCode`(FBA_FBA-HKF-DE) `warehouseName` `description` |
| 数量 | `quantity`(**字符串** "1"，求和前必须转数) |
| 收入类 | `productSales` `productSalesTax` `shippingCredits` `shippingCreditsTax` `giftWrapCredits` `giftWrapCreditsTax` `regulatoryFee` `promotionalRebates` `promotionalRebatesTax` `salesTaxCollected` `lowValueGoods` `amazonPointCosts` |
| 税费类 | `marketplaceWithheldTax` `baseTax` |
| 支出类 | `sellingFees` `refundSellingFees` `fbaFees` `otherTransactionFees` `other` |
| 成本类 | `purchaseCost` `shippingFee` `shippingTaxFee` |
| 净额 | `total` |

**`total` 不是利润**：首行 `250.53 − 38.74 − 25.53 = 186.26 ≈ 186.25`（`productSales + sellingFees + fbaFees`，税费列自相抵消），**不含 `purchaseCost` 与头程**。11 月汇总 `total` 421,555.34，也不能拆成「收入 − 费用」的简单算式（行类型混合）。要利润走五维报表，不要拿这里 `total` 顶替。

**`viewType` 不能裁剪响应列**（实测 2026-12-14）：传 `["seller_sku","product_sales","posted_date_site","amazon_order_id"]` 仍返回**全部 57 列**——`viewType` 只影响后端 SQL 取数列，响应固定按 `TransactionDetailVo` 全字段输出。所以「少取几列省流量」做不到；要窄表自己在前端裁。不传或传 `[]` 结果相同。

**源码里的列依赖是写死的**（`fieldDependencies`）：`posted_date_site` 会带上 `transaction_status`、`fund_transfer_date_site` 带上 `fund_transfer_status`、`amazon_order_id` 带上 `fulfillment_channel`；`chargeType` 会自动补 `to_rmb_ord` / `to_rmb_settle`。这解释了为什么 SQL 里会多出没请求的列。
