# 金蝶云星空 WebAPI — 字段信息附录 全量字段清单

> **包内运行时资料（kingdee-compass / F 域）**：本文件为金蝶云星空域参考契约，由 `yecai-kingdee-representative` 承接；文中凭据与账号均已脱敏，禁止写入任何真实账号 / 密码 / 密钥。

> 来源：`<资料目录>/金蝶云星空接口文档/API接口示例说明.html` §11「字段信息附录（完整字段+明细子表）」。
> 出处说明：原文档注明这些字段通过金蝶 View 接口探测获得，均为真实存在的字段。
> 熟读/落盘日期：2026-12-16。配套机器可读：`kingdee-webapi-field-appendix.json`。
> ⚠️ 命名规则：View 返回字段名去 F 前缀（`MaterialId`/`BillNo`）；ExecuteBillQuery 查询须写带 F 全名（`FMATERIALID`/`FBillNo`）。
> ⚠️ 这是接口层字段（单据/基础资料的表单字段），与数据库字典层的物理表字段（`数据库字典/`）不同层，不可互替。

## 1. SAL_SaleOrder 销售订单 86 顶层字段

> 子表/分组：顶层字段（62） ｜ 明细子表 SaleOrderEntry（销售订单分录）（189） ｜ 子表 SaleOrderFinance（财务信息）（37） ｜ 子表 SaleOrderPlan（交货计划）（21） ｜ 子表 SaleOrderClause / SalOrderRec / RecMentEntry（17）

### 1.1 顶层字段（62 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `Id` |  |
| 2 | `FFormId` |  |
| 3 | `BillNo` |  |
| 4 | `DocumentStatus` |  |
| 5 | `SaleOrgId` |  |
| 6 | `Date` |  |
| 7 | `CustId` |  |
| 8 | `SaleDeptId` |  |
| 9 | `SaleGroupId` |  |
| 10 | `SalerId` |  |
| 11 | `ReceiveId` |  |
| 12 | `SettleId` |  |
| 13 | `ChargeId` |  |
| 14 | `CreatorId` |  |
| 15 | `CreateDate` |  |
| 16 | `ModifierId` |  |
| 17 | `MOdifyDate` |  |
| 18 | `ApproverId` |  |
| 19 | `ApproveDate` |  |
| 20 | `CloseStatus` |  |
| 21 | `CloserId` |  |
| 22 | `CloseDate` |  |
| 23 | `CancelStatus` |  |
| 24 | `CancellerId` |  |
| 25 | `CancelDate` |  |
| 26 | `VersionNo` |  |
| 27 | `ChangerId` |  |
| 28 | `ChangeDate` |  |
| 29 | `ChangeReason` |  |
| 30 | `BillTypeId` |  |
| 31 | `BusinessType` |  |
| 32 | `HeadDeliveryWay` |  |
| 33 | `ReceiveAddress` |  |
| 34 | `HeadLocId` |  |
| 35 | `CreditCheckResult` |  |
| 36 | `CorrespondOrgId` |  |
| 37 | `ReceiveContact` |  |
| 38 | `NetOrderBillNo` |  |
| 39 | `NetOrderBillId` |  |
| 40 | `OppID` |  |
| 41 | `SalePhaseID` |  |
| 42 | `ISINIT` |  |
| 43 | `Note` |  |
| 44 | `IsMobile` |  |
| 45 | `SignStatus` |  |
| 46 | `IsDirectChange` |  |
| 47 | `ManualClose` |  |
| 48 | `FLinkMan` |  |
| 49 | `FLinkPhone` |  |
| 50 | `SOFrom` |  |
| 51 | `ContractType` |  |
| 52 | `ContractId` |  |
| 53 | `IsUseOEMBomPush` |  |
| 54 | `XPKID` |  |
| 55 | `CloseReason` |  |
| 56 | `IsUseDrpSalePOPush` |  |
| 57 | `IsCreateStraightOutIN` |  |
| 58 | `PRESETBASE1` |  |
| 59 | `PRESETASSISTANT1` |  |
| 60 | `PRESETASSISTANT2` |  |
| 61 | `PRESETBASE2` |  |
| 62 | `BOS_ConvertTakeDataInfo` |  |

### 1.2 明细子表 SaleOrderEntry（销售订单分录）（189 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `Id` |  |
| 2 | `Seq` |  |
| 3 | `MaterialId` | 物料 |
| 4 | `UnitId` | 单位 |
| 5 | `Price` | 单价 |
| 6 | `TaxPrice` | 含税单价 |
| 7 | `BomId` |  |
| 8 | `PriceUnitId` |  |
| 9 | `PriceUnitQty` |  |
| 10 | `PriceCoefficient` |  |
| 11 | `DiscountRate` | 折扣率 |
| 12 | `Discount` |  |
| 13 | `Discount_Detail` |  |
| 14 | `TaxRate` | 税率 |
| 15 | `TaxAmount` | 税额 |
| 16 | `AllAmount` | 价税合计 |
| 17 | `TaxNetPrice` |  |
| 18 | `BaseUnitQty` |  |
| 19 | `DeliveryControl` |  |
| 20 | `DeliveryMaxQty` |  |
| 21 | `DeliveryMinQty` |  |
| 22 | `TransportLeadTime1` |  |
| 23 | `BefDisAllAmt` |  |
| 24 | `BefDisAmt` |  |
| 25 | `TaxAmount_LC` |  |
| 26 | `Amount_LC` |  |
| 27 | `AllAmount_LC` |  |
| 28 | `MrpCloseStatus` |  |
| 29 | `MrpFreezeStatus` |  |
| 30 | `FreezerId` |  |
| 31 | `FreezeDate` |  |
| 32 | `MrpTerminateStatus` |  |
| 33 | `TerminaterId` |  |
| 34 | `TerminateDate` |  |
| 35 | `BaseDeliJoinQty` |  |
| 36 | `DeliQty` | 已交货 |
| 37 | `StockOutQty` |  |
| 38 | `RetNoticeQty` |  |
| 39 | `ReturnQty` |  |
| 40 | `RemainOutQty` |  |
| 41 | `BaseInvoiceJoinQty` |  |
| 42 | `InvoiceJoinQty` |  |
| 43 | `InvoiceQty` |  |
| 44 | `InvoiceAmount` |  |
| 45 | `ReceiveAmount` |  |
| 46 | `BasePurJoinQty` |  |
| 47 | `PurJoinQty` |  |
| 48 | `PurReqQty` |  |
| 49 | `PurOrderQty` |  |
| 50 | `ReceiptOrgId` |  |
| 51 | `SettleOrgId` |  |
| 52 | `Amount` |  |
| 53 | `Note` |  |
| 54 | `Qty` | 数量 |
| 55 | `LimitDownPrice` |  |
| 56 | `SysPrice` |  |
| 57 | `StockOrgId` |  |
| 58 | `BaseStockOutQty` |  |
| 59 | `BaseDeliQty` |  |
| 60 | `BaseRetNoticeQty` |  |
| 61 | `BaseReturnQty` |  |
| 62 | `BasePurReqQty` |  |
| 63 | `BasePurOrderQty` |  |
| 64 | `BaseUnitId` |  |
| 65 | `ChangeFlag` |  |
| 66 | `MapId` |  |
| 67 | `OwnerTypeId` |  |
| 68 | `OwnerId` |  |
| 69 | `IsFree` |  |
| 70 | `LOCKQTY` |  |
| 71 | `FLOCKFLAG` |  |
| 72 | `ProduceDate` |  |
| 73 | `ExpiryDate` |  |
| 74 | `ExpUnit` |  |
| 75 | `ExpPeriod` |  |
| 76 | `TaxCombination` |  |
| 77 | `Lot` |  |
| 78 | `Lot_Text` |  |
| 79 | `AuxPropId` |  |
| 80 | `ReturnType` |  |
| 81 | `DeliveryDate` | 要货日期 |
| 82 | `TransJoinQty` |  |
| 83 | `BaseTransJoinQty` |  |
| 84 | `SrcType` |  |
| 85 | `SrcBillNo` |  |
| 86 | `BaseDeliveryMaxQty` |  |
| 87 | `BaseDeliveryMinQty` |  |
| 88 | `OEMInStockJoinQty` |  |
| 89 | `BaseOEMInStockJoinQty` |  |
| 90 | `BaseARJoinQty` |  |
| 91 | `InventoryQty` |  |
| 92 | `FBFLowId` |  |
| 93 | `BASEARQTY` |  |
| 94 | `ARJOINAMOUNT` |  |
| 95 | `ARAMOUNT` |  |
| 96 | `BaseRemainOutQty` |  |
| 97 | `ReBackQty` |  |
| 98 | `BaseReBackQty` |  |
| 99 | `ARQTY` |  |
| 100 | `CanOutQty` |  |
| 101 | `BaseCanOutQty` |  |
| 102 | `CanReturnQty` |  |
| 103 | `BaseCanReturnQty` |  |
| 104 | `BASEAPQTY` |  |
| 105 | `FAPAMOUNT` |  |
| 106 | `MtoNo` |  |
| 107 | `Priority` |  |
| 108 | `ReserveType` |  |
| 109 | `MinPlanDeliveryDate` |  |
| 110 | `DeliveryStatus` |  |
| 111 | `OldQty` |  |
| 112 | `PromotionMatchType` |  |
| 113 | `PriceListEntry` |  |
| 114 | `AwaitQty` |  |
| 115 | `AvailableQty` |  |
| 116 | `SupplyOrgId` |  |
| 117 | `NetOrderEntryId` |  |
| 118 | `PriceBaseQty` |  |
| 119 | `SetPriceUnitID` |  |
| 120 | `StockUnitID` |  |
| 121 | `StockQty` |  |
| 122 | `StockBaseQty` |  |
| 123 | `StockBaseCanOutQty` |  |
| 124 | `StockBaseCanReturnQty` |  |
| 125 | `StockBaseARJoinQty` |  |
| 126 | `StockBaseTransJoinQty` |  |
| 127 | `ServiceContext` |  |
| 128 | `StockBasePurJoinQty` |  |
| 129 | `SalBaseNum` |  |
| 130 | `StockBaseDen` |  |
| 131 | `SRCBIZUNITID` |  |
| 132 | `PurBaseQty` |  |
| 133 | `PurUnitID` |  |
| 134 | `PurQty` |  |
| 135 | `SalBaseARJoinQty` |  |
| 136 | `STOCKBASESTOCKOUTQTY` |  |
| 137 | `STOCKBASEREBACKQTY` |  |
| 138 | `OUTLMTUNIT` |  |
| 139 | `OutLmtUnitID` |  |
| 140 | `TRANSRETURNQTY` |  |
| 141 | `TRANSRETURNBASEQTY` |  |
| 142 | `CONSIGNSETTQTY` |  |
| 143 | `CONSIGNSETTBASEQTY` |  |
| 144 | `LeftQty` |  |
| 145 | `CurrentInventory` |  |
| 146 | `RowType` |  |
| 147 | `ParentMatId` |  |
| 148 | `RowId` |  |
| 149 | `ParentRowId` |  |
| 150 | `InStockPrice` |  |
| 151 | `SOStockId` |  |
| 152 | `SOStockLocalId` |  |
| 153 | `PurPriceUnitId` |  |
| 154 | `FISMRP` |  |
| 155 | `FBarcode` |  |
| 156 | `FBranchId` |  |
| 157 | `FRetailSaleProm` |  |
| 158 | `BASEFINARQTY` |  |
| 159 | `SALBASEFINARQTY` |  |
| 160 | `EntryDiscountList` |  |
| 161 | `PriceDiscount` |  |
| 162 | `ZHJStockQty` |  |
| 163 | `SPMENTRYID` |  |
| 164 | `SPMANDRPMCONTENT` |  |
| 165 | `TransReturnStockBaseQty` |  |
| 166 | `TailDiffFlag` |  |
| 167 | `OldTaxPrice` |  |
| 168 | `OldAmount` |  |
| 169 | `OldAllAmount` |  |
| 170 | `OldDiscountRate` |  |
| 171 | `OldDiscount` |  |
| 172 | `RPAmount` |  |
| 173 | `AccountBalanceId` |  |
| 174 | `BOMEntryId` |  |
| 175 | `FRPDiscountRate` |  |
| 176 | `StockBaseOutJoinQty` |  |
| 177 | `AllAmountExceptDisCount` |  |
| 178 | `IsSumQtyTag` |  |
| 179 | `MaterialGroup` |  |
| 180 | `XPKID` |  |
| 181 | `MANUALROWCLOSE` |  |
| 182 | `MaterialGroupByMat` |  |
| 183 | `ISMRPCAL` |  |
| 184 | `ThirdPartyNo` |  |
| 185 | `ThirdPartyId` |  |
| 186 | `ThirdPartyEntrySeq` |  |
| 187 | `OrderEntryPlan` |  |
| 188 | `SAL_ORDERENTRYTAX` |  |
| 189 | `FSaleOrderEntry_Link` |  |

### 1.3 子表 SaleOrderFinance（财务信息）（37 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `LocalCurrId` |  |
| 2 | `ExchangeTypeId` |  |
| 3 | `ExchangeRate` |  |
| 4 | `PayAdvanceRate` |  |
| 5 | `PayAdvanceAmount` |  |
| 6 | `DiscountListId` |  |
| 7 | `SettleCurrId` |  |
| 8 | `BillTaxAmount_LC` |  |
| 9 | `BillAmount_LC` |  |
| 10 | `BillAllAmount` |  |
| 11 | `BillAllAmount_LC` |  |
| 12 | `PriceListId` |  |
| 13 | `BillTaxAmount` |  |
| 14 | `BillAmount` |  |
| 15 | `IsIncludedTax` |  |
| 16 | `NeedPayAdvance` |  |
| 17 | `RecBillId` |  |
| 18 | `RecConditionId` |  |
| 19 | `SettleModeId` |  |
| 20 | `JoinStockAmount` |  |
| 21 | `JoinOrderAmount` |  |
| 22 | `CreChkStatus` |  |
| 23 | `CreChkDays` |  |
| 24 | `CreChkAmount` |  |
| 25 | `FCrePreBatAndMonStatus` |  |
| 26 | `FCrePreBatchOver` |  |
| 27 | `FCreMonControlOver` |  |
| 28 | `IsPriceExcludeTax` |  |
| 29 | `FMarginLevel` |  |
| 30 | `FAssociateMargin` |  |
| 31 | `FMargin` |  |
| 32 | `FAssRefundMargin` |  |
| 33 | `CreChkOverAmount` |  |
| 34 | `OverOrgTransDirect` |  |
| 35 | `FRecNoticeNo` |  |
| 36 | `FRecBarcodeLink` |  |
| 37 | `FAllDisCount` |  |

### 1.4 子表 SaleOrderPlan（交货计划）（21 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `NeedRecAdvance` |  |
| 2 | `RecAdvanceRate` |  |
| 3 | `MustDate` |  |
| 4 | `RecAdvanceAmount` |  |
| 5 | `RecAmount` |  |
| 6 | `RelBillNo` |  |
| 7 | `ReMark` |  |
| 8 | `ReceiveType` |  |
| 9 | `ControlSend` |  |
| 10 | `PlanMaterialId` |  |
| 11 | `MaterialSeq` |  |
| 12 | `OrderEntryId` |  |
| 13 | `ASSAMOUNTFOR` |  |
| 14 | `ASSDEDAMOUNTFOR` |  |
| 15 | `IsOutStockByRecamount` |  |
| 16 | `MaterialRowID` |  |
| 17 | `FAGGRecAmount` |  |
| 18 | `MaterialTaxPrice` |  |
| 19 | `MaterialPriceQty` |  |
| 20 | `MaterialPriceUnitID` |  |
| 21 | `OverRecAmount` |  |

### 1.5 子表 SaleOrderClause / SalOrderRec / RecMentEntry（17 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `SaleOrderClause` |  |
| 2 | `ClauseId` |  |
| 3 | `ClauseDesc` |  |
| 4 | `SalOrderRec` |  |
| 5 | `FPLANNOTRECAMOUNT` |  |
| 6 | `FPLANRECAMOUNT` |  |
| 7 | `FPLANALLRECAMOUNT` |  |
| 8 | `FMATCHRECAMOUNT` |  |
| 9 | `FARMATCHRECAMOUNT` |  |
| 10 | `FPLANREFUNDAMOUNT` |  |
| 11 | `RecMentEntry` |  |
| 12 | `FORMID` |  |
| 13 | `FRELATBILLNO` |  |
| 14 | `FRELATDATE` |  |
| 15 | `FENTRYRECAMOUNT` |  |
| 16 | `FENTRYREFUNDAMT` |  |
| 17 | `FTYPE` |  |

## 2. PRD_MO 生产订单 42 顶层字段

> 子表/分组：顶层字段（31） ｜ 明细子表 TreeEntity（生产订单明细）（91）

### 2.1 顶层字段（31 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `Id` |  |
| 2 | `FFormId` |  |
| 3 | `BillNo` |  |
| 4 | `DocumentStatus` |  |
| 5 | `ApproverId` |  |
| 6 | `ApproveDate` |  |
| 7 | `ModifierId` |  |
| 8 | `CreateDate` |  |
| 9 | `CreatorId` |  |
| 10 | `ModifyDate` |  |
| 11 | `CancelDate` |  |
| 12 | `CANCELER` |  |
| 13 | `CancelStatus` |  |
| 14 | `BillType` |  |
| 15 | `Trustteed` |  |
| 16 | `WorkShopID` |  |
| 17 | `PrdOrgId` |  |
| 18 | `PlannerID` |  |
| 19 | `Date` |  |
| 20 | `OwnerTypeId` |  |
| 21 | `OwnerId` |  |
| 22 | `WorkGroupId` |  |
| 23 | `BusinessType` |  |
| 24 | `IsRework` |  |
| 25 | `IsEntrust` |  |
| 26 | `ENTrustOrgId` |  |
| 27 | `PPBOMType` |  |
| 28 | `IssueMtrl` |  |
| 29 | `IsQCMO` |  |
| 30 | `ScanBox` |  |
| 31 | `BOS_ConvertTakeDataInfo` |  |

### 2.2 明细子表 TreeEntity（生产订单明细）（91 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `MaterialId` | 物料 |
| 2 | `ProductType` |  |
| 3 | `Qty` | 数量 |
| 4 | `PlanFinishDate` | 计划完工 |
| 5 | `PlanStartDate` | 计划开工 |
| 6 | `Lot` |  |
| 7 | `MTONo` |  |
| 8 | `ProjectNo` |  |
| 9 | `BaseUnitQty` |  |
| 10 | `Group` |  |
| 11 | `BomId` |  |
| 12 | `RoutingId` |  |
| 13 | `YieldRate` |  |
| 14 | `StockInLimitH` |  |
| 15 | `StockInLimitL` |  |
| 16 | `StockInQuaSelQty` |  |
| 17 | `StockInQuaQty` |  |
| 18 | `StockInFailQty` |  |
| 19 | `StockInOrgId` |  |
| 20 | `StockId` | 仓库 |
| 21 | `StockLocId` |  |
| 22 | `OperId` |  |
| 23 | `ProcessId` |  |
| 24 | `CostRate` |  |
| 25 | `Memo` |  |
| 26 | `PlanConfirmDate` |  |
| 27 | `ScheduleDate` |  |
| 28 | `ConveyDate` |  |
| 29 | `StartDate` |  |
| 30 | `FinishDate` |  |
| 31 | `CloseDate` |  |
| 32 | `CostDate` |  |
| 33 | `CreateType` |  |
| 34 | `SrcBillId` |  |
| 35 | `SrcBillEntryId` |  |
| 36 | `SaleOrderId` |  |
| 37 | `SaleOrderNo` |  |
| 38 | `RequestOrgId` |  |
| 39 | `RepQuaSelQty` |  |
| 40 | `RepFailQty` |  |
| 41 | `RepQuaQty` |  |
| 42 | `Status` | 状态 |
| 43 | `UnitId` |  |
| 44 | `BaseUnitId` |  |
| 45 | `AuxPropId` |  |
| 46 | `SrcBillType` |  |
| 47 | `SrcBillNo` |  |
| 48 | `SaleOrderEntrySeq` |  |
| 49 | `IsSuspend` |  |
| 50 | `WorkShopID` |  |
| 51 | `ReqType` |  |
| 52 | `Priority` |  |
| 53 | `StockReady` |  |
| 54 | `BaseStockReady` |  |
| 55 | `BaseScrapQty` |  |
| 56 | `ScrapQty` |  |
| 57 | `RepairQty` |  |
| 58 | `InStockOwnerId` |  |
| 59 | `InStockType` |  |
| 60 | `CheckProduct` |  |
| 61 | `OutPutOptQueue` |  |
| 62 | `BaseRptFinishQty` |  |
| 63 | `RptFinishQty` | 汇报完工数 |
| 64 | `QAIP` |  |
| 65 | `YieldQty` |  |
| 66 | `ISBACKFLUSH` |  |
| 67 | `NoStockInQty` | 未入库数 |
| 68 | `BaseNoStockInQty` |  |
| 69 | `ReqSrc` |  |
| 70 | `CloseType` |  |
| 71 | `SNUnitID` |  |
| 72 | `SNQty` |  |
| 73 | `ReStkQty` |  |
| 74 | `PickMtlQty` |  |
| 75 | `PickMtrlStatus` |  |
| 76 | `BaseIssueQty` |  |
| 77 | `IssueQty` |  |
| 78 | `ReMadeQty` |  |
| 79 | `CloseReason` |  |
| 80 | `ScheduleStatus` |  |
| 81 | `IsFirstInspect` |  |
| 82 | `ConfirmId` |  |
| 83 | `ReleaseId` |  |
| 84 | `StartID` |  |
| 85 | `FinishId` |  |
| 86 | `IsMRP` |  |
| 87 | `SampleDamageQty` |  |
| 88 | `FRemarks` |  |
| 89 | `MatchDate` |  |
| 90 | `SerialSubEntity` |  |
| 91 | `FTREEENTITY_Link` |  |

## 3. PRD_MORPT 生产汇报单 26 顶层字段

> 子表/分组：顶层字段（18） ｜ 明细子表 PRD_MORPTENTRY（汇报明细）（60）

### 3.1 顶层字段（18 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `Id` |  |
| 2 | `FFormId` |  |
| 3 | `BillNo` |  |
| 4 | `DocumentStatus` |  |
| 5 | `ApproverId` |  |
| 6 | `ApproveDate` |  |
| 7 | `ModifierId` |  |
| 8 | `CreateDate` |  |
| 9 | `CreatorId` |  |
| 10 | `ModifyDate` |  |
| 11 | `CancelDate` |  |
| 12 | `CANCELER` |  |
| 13 | `CancelStatus` |  |
| 14 | `BillType` | 单据类型（SCHBD01_SYS=入库汇报） |
| 15 | `PrdOrgId` |  |
| 16 | `WorkshopId` |  |
| 17 | `Date` |  |
| 18 | `ScanBox` |  |

### 3.2 明细子表 PRD_MORPTENTRY（汇报明细）（60 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `MoBillNo` | 生产订单号 |
| 2 | `ReportType` |  |
| 3 | `ProductType` |  |
| 4 | `MaterialId` | 物料 |
| 5 | `AuxPropId` |  |
| 6 | `UnitID` |  |
| 7 | `FinishQty` | 完工数 |
| 8 | `QuaQty` | 合格数 |
| 9 | `FailQty` | 不合格数 |
| 10 | `ReworkQty` | 返工数 |
| 11 | `HumanQty` |  |
| 12 | `MachineQty` |  |
| 13 | `StartTime` |  |
| 14 | `EndTime` |  |
| 15 | `TimeUnitId` |  |
| 16 | `MoEntrySeq` |  |
| 17 | `ProjectNo` |  |
| 18 | `MtoNo` |  |
| 19 | `Lot` |  |
| 20 | `StockInQuaSelQty` |  |
| 21 | `StockInFailSelQty` |  |
| 22 | `WorkshopId` |  |
| 23 | `BaseUnitId` |  |
| 24 | `BaseQuaQty` |  |
| 25 | `BaseFailQty` |  |
| 26 | `BaseFinishQty` |  |
| 27 | `BaseStockInQuaSelQty` |  |
| 28 | `MoId` |  |
| 29 | `MoEntryId` |  |
| 30 | `StockInOrgId` |  |
| 31 | `StockId` |  |
| 32 | `StockLocId` |  |
| 33 | `OwnerTypeId` |  |
| 34 | `OwnerId` |  |
| 35 | `BomId` |  |
| 36 | `SrcBillType` |  |
| 37 | `SrcBillNo` |  |
| 38 | `StdManHour` |  |
| 39 | `HrPrepareTime` |  |
| 40 | `HrWorkTime` |  |
| 41 | `MacPrepareTime` |  |
| 42 | `MacWorkTime` |  |
| 43 | `MaterialUnitID` |  |
| 44 | `DeptId` |  |
| 45 | `InStockType` |  |
| 46 | `ScrapQty` |  |
| 47 | `InspectQty` |  |
| 48 | `IsEntrust` |  |
| 49 | `SNUnitID` |  |
| 50 | `SNQty` |  |
| 51 | `ProduceDate` |  |
| 52 | `ExpiryDate` |  |
| 53 | `ReqSrc` |  |
| 54 | `ReMadeQty` |  |
| 55 | `StockInSelQty` | 已入库数 |
| 56 | `BaseStockInSelQty` |  |
| 57 | `LineId` |  |
| 58 | `SampleDamageQty` |  |
| 59 | `SerialSubEntity` |  |
| 60 | `FEntity_Link` |  |

## 4. PRD_Instock 生产入库单 45 顶层字段

> 子表/分组：顶层字段（31） ｜ 明细子表 Entity（入库明细）（56）

### 4.1 顶层字段（31 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `Id` |  |
| 2 | `FFormId` |  |
| 3 | `BillNo` |  |
| 4 | `DocumentStatus` |  |
| 5 | `ApproverId` |  |
| 6 | `ApproveDate` |  |
| 7 | `ModifierId` |  |
| 8 | `CreateDate` |  |
| 9 | `CreatorId` |  |
| 10 | `ModifyDate` |  |
| 11 | `CancelDate` |  |
| 12 | `CANCELER` |  |
| 13 | `CancelStatus` |  |
| 14 | `Date` |  |
| 15 | `PrdOrgId` |  |
| 16 | `BillType` | 单据类型 |
| 17 | `StockOrgId` |  |
| 18 | `WorkShopId` |  |
| 19 | `StockId` | 仓库 |
| 20 | `OwnerTypeId` |  |
| 21 | `OwnerId` |  |
| 22 | `CurrId` |  |
| 23 | `FSTOCKERID` |  |
| 24 | `FIOSBizTypeId` |  |
| 25 | `IsEntrust` |  |
| 26 | `EntrustInStockId` |  |
| 27 | `IsIOSForFin` |  |
| 28 | `ScanBox` |  |
| 29 | `ISGENFORIOS` |  |
| 30 | `F_YDZX_PrintTimes` |  |
| 31 | `F_YDZX_PrintDateTime` |  |

### 4.2 明细子表 Entity（入库明细）（56 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `MaterialId` | 物料 |
| 2 | `ProductType` |  |
| 3 | `InStockType` |  |
| 4 | `FUnitID` |  |
| 5 | `BaseUnitId` |  |
| 6 | `MustQty` | 应入数 |
| 7 | `BaseMustQty` |  |
| 8 | `RealQty` | 实入数 |
| 9 | `BaseRealQty` |  |
| 10 | `OwnerTypeId` |  |
| 11 | `OwnerId` |  |
| 12 | `StockId` |  |
| 13 | `StockLocId` |  |
| 14 | `BomId` |  |
| 15 | `Lot` |  |
| 16 | `AuxpropId` |  |
| 17 | `MtoNo` |  |
| 18 | `ProjectNo` |  |
| 19 | `WorkShopId` |  |
| 20 | `MoBillNo` | 生产订单号 |
| 21 | `MoId` |  |
| 22 | `MoEntryId` |  |
| 23 | `Memo` |  |
| 24 | `StockUnitId` |  |
| 25 | `StockRealQty` |  |
| 26 | `SecUnitId` |  |
| 27 | `SecRealQty` |  |
| 28 | `Price` |  |
| 29 | `Amount` |  |
| 30 | `SrcInterId` |  |
| 31 | `SrcEntryId` |  |
| 32 | `StockStatusId` |  |
| 33 | `KeeperTypeId` |  |
| 34 | `KeeperId` |  |
| 35 | `ProduceDate` |  |
| 36 | `ExpiryDate` |  |
| 37 | `StockFlag` |  |
| 38 | `SrcBillType` |  |
| 39 | `SrcBillNo` |  |
| 40 | `ShiftGroupId` |  |
| 41 | `SNUnitId` |  |
| 42 | `SNQty` |  |
| 43 | `CheckProduct` |  |
| 44 | `QAIP` |  |
| 45 | `COSTRATE` |  |
| 46 | `IsNew` |  |
| 47 | `IsFinished` |  |
| 48 | `BasePrdRealQty` |  |
| 49 | `ReqSrc` |  |
| 50 | `SelReStkQty` |  |
| 51 | `SrcBusinessType` |  |
| 52 | `SendRowId` |  |
| 53 | `IsOverLegalOrg` |  |
| 54 | `LINEID` |  |
| 55 | `PRD_INSTOCKMTRLSERIAL` |  |
| 56 | `FEntity_Link` |  |

## 5. BD_Customer 客户 90 顶层字段

> 子表/分组：顶层字段（63） ｜ 名称子表（多语言）（8） ｜ 子表 BD_CUSTBANK（开户银行）（10） ｜ 子表 BD_CUSTCONTACT（联系人）/ BD_CUSTORDERORG / BD_CUSTOMEREXT（19）

### 5.1 顶层字段（63 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `Id` |  |
| 2 | `msterID` |  |
| 3 | `DocumentStatus` |  |
| 4 | `ForbidStatus` |  |
| 5 | `Number` | 编码 |
| 6 | `CreateOrgId` |  |
| 7 | `UseOrgId` |  |
| 8 | `CreatorId` |  |
| 9 | `ModifierId` |  |
| 10 | `CreateDate` |  |
| 11 | `FModifyDate` |  |
| 12 | `COUNTRY` |  |
| 13 | `PROVINCIAL` |  |
| 14 | `FZIP` |  |
| 15 | `TEL` |  |
| 16 | `FTAXREGISTERCODE` |  |
| 17 | `FAX` |  |
| 18 | `FGROUPCUSTID` |  |
| 19 | `FSUPPLIERID` |  |
| 20 | `TRADINGCURRID` |  |
| 21 | `SALDEPTID` | 销售部门 |
| 22 | `SALGROUPID` |  |
| 23 | `SELLER` | 业务员 |
| 24 | `TRANSLEADTIME` |  |
| 25 | `PRICELISTID` |  |
| 26 | `DISCOUNTLISTID` |  |
| 27 | `SETTLETYPEID` |  |
| 28 | `RECEIVECURRID` |  |
| 29 | `RECCONDITIONID` |  |
| 30 | `FISCREDITCHECK` |  |
| 31 | `APPROVERID` |  |
| 32 | `APPROVEDATE` |  |
| 33 | `FORBIDDERID` |  |
| 34 | `FORBIDDATE` |  |
| 35 | `TaxType` |  |
| 36 | `CustTypeId` |  |
| 37 | `ADDRESS` | 地址 |
| 38 | `WEBSITE` |  |
| 39 | `FGroup` |  |
| 40 | `CompanyScale` |  |
| 41 | `CompanyType` |  |
| 42 | `CompanyNature` |  |
| 43 | `CorrespondOrgId` |  |
| 44 | `Priority` |  |
| 45 | `InvoiceType` |  |
| 46 | `TaxRate` |  |
| 47 | `IsDefPayer` |  |
| 48 | `CPAdminCode` |  |
| 49 | `IsGroup` |  |
| 50 | `INVOICETITLE` |  |
| 51 | `INVOICEBANKNAME` |  |
| 52 | `INVOICEBANKACCOUNT` |  |
| 53 | `INVOICETEL` |  |
| 54 | `INVOICEADDRESS` |  |
| 55 | `IsTrade` |  |
| 56 | `UncheckExpectQty` |  |
| 57 | `IsGroupTag` |  |
| 58 | `LegalPerson` |  |
| 59 | `RegisterFund` |  |
| 60 | `FoundDate` |  |
| 61 | `Domains` |  |
| 62 | `SOCIALCRECODE` |  |
| 63 | `RegisterAddress` |  |

### 5.2 名称子表（多语言）（8 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `Name` |  |
| 2 | `Key` |  |
| 3 | `Value` |  |
| 4 | `MultiLanguageText` |  |
| 5 | `LocaleId` |  |
| 6 | `Name` |  |
| 7 | `Description` |  |
| 8 | `ShortName` |  |

### 5.3 子表 BD_CUSTBANK（开户银行）（10 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `BANKCODE` |  |
| 2 | `CURRENCYID` |  |
| 3 | `ACCOUNTNAME` |  |
| 4 | `ISDEFAULT` |  |
| 5 | `COUNTRY` |  |
| 6 | `OPENBANKNAME` |  |
| 7 | `BankTypeRec` |  |
| 8 | `OpenAddressRec` |  |
| 9 | `CNAPS` |  |
| 10 | `BankDetail` |  |

### 5.4 子表 BD_CUSTCONTACT（联系人）/ BD_CUSTORDERORG / BD_CUSTOMEREXT（19 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `BD_CUSTCONTACT` | 联系人 |
| 2 | `FNAME` | 联系人 |
| 3 | `FMOBILE` | 手机 |
| 4 | `FTel` |  |
| 5 | `IsDefault` |  |
| 6 | `BD_CUSTORDERORG` |  |
| 7 | `OrderOrgId` |  |
| 8 | `ISDEFAULT` |  |
| 9 | `BD_CUSTOMEREXT` | 扩展 |
| 10 | `EnableSL` |  |
| 11 | `FreezeStatus` |  |
| 12 | `FreezeLimit` |  |
| 13 | `PROVINCE` |  |
| 14 | `CITY` |  |
| 15 | `DefaultContact` |  |
| 16 | `MarginLevel` |  |
| 17 | `FDebitCard` |  |
| 18 | `SettleId` |  |
| 19 | `ChargeId` |  |

## 6. BD_MATERIAL 物料 42 顶层字段 + 10 子表

> 子表/分组：顶层字段（28） ｜ 名称子表（多语言）（10） ｜ 子表 MaterialBase（基本信息）（30） ｜ 子表 MaterialStock（库存信息）（24） ｜ 子表 MaterialSale（销售信息）（14） ｜ 子表 MaterialPurchase（采购信息）（13） ｜ 子表 MaterialPlan（计划信息）（22） ｜ 子表 MaterialProduce（生产信息）/ MaterialQM（质检）（31） ｜ 其他子表 MaterialStock/MaterialAuxPty/MaterialInvPty/MaterialSubcon（16）

### 6.1 顶层字段（28 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `Id` |  |
| 2 | `msterID` |  |
| 3 | `DocumentStatus` |  |
| 4 | `ForbidStatus` |  |
| 5 | `Number` | 编码 |
| 6 | `CreateOrgId` |  |
| 7 | `UseOrgId` |  |
| 8 | `CreatorId` |  |
| 9 | `ModifierId` |  |
| 10 | `CreateDate` |  |
| 11 | `ModifyDate` |  |
| 12 | `MnemonicCode` |  |
| 13 | `ForbidderId` |  |
| 14 | `ForbidDate` |  |
| 15 | `ApproveDate` |  |
| 16 | `ApproverId` |  |
| 17 | `Image` |  |
| 18 | `OldNumber` |  |
| 19 | `MaterialGroup` | 物料分组 |
| 20 | `PLMMaterialId` |  |
| 21 | `MaterialSRC` |  |
| 22 | `IsValidate` |  |
| 23 | `FSPUID` |  |
| 24 | `FPinYin` |  |
| 25 | `DSMatchByLot` |  |
| 26 | `RefStatus` |  |
| 27 | `ExtVar` |  |
| 28 | `IsHandleReserve` |  |

### 6.2 名称子表（多语言）（10 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `Name` |  |
| 2 | `Key` |  |
| 3 | `Value` |  |
| 4 | `Specification` | 规格 |
| 5 | `Key` |  |
| 6 | `Value` |  |
| 7 | `MultiLanguageText` |  |
| 8 | `LocaleId` |  |
| 9 | `Name` |  |
| 10 | `Specification` |  |

### 6.3 子表 MaterialBase（基本信息）（30 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `ErpClsID` |  |
| 2 | `IsInventory` | 库存 |
| 3 | `IsSale` | 销售 |
| 4 | `IsAsset` |  |
| 5 | `IsSubContract` |  |
| 6 | `IsProduce` | 生产 |
| 7 | `IsPurchase` | 采购 |
| 8 | `IsRealTimeAccout` |  |
| 9 | `BaseUnitId` | 基本单位 |
| 10 | `TaxType` |  |
| 11 | `TypeID` |  |
| 12 | `CategoryID` |  |
| 13 | `TaxRateId` |  |
| 14 | `BARCODE` |  |
| 15 | `WEIGHTUNITID` |  |
| 16 | `VOLUMEUNITID` |  |
| 17 | `GROSSWEIGHT` |  |
| 18 | `NETWEIGHT` |  |
| 19 | `LENGTH` |  |
| 20 | `VOLUME` |  |
| 21 | `WIDTH` |  |
| 22 | `HEIGHT` |  |
| 23 | `CONFIGTYPE` |  |
| 24 | `Suite` |  |
| 25 | `CostPriceRate` |  |
| 26 | `FNameEn` |  |
| 27 | `FSysModel` |  |
| 28 | `FColor` |  |
| 29 | `FSpreadName` |  |
| 30 | `IsChange` |  |

### 6.4 子表 MaterialStock（库存信息）（24 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `StoreUnitID` | 库存单位 |
| 2 | `AuxUnitID` |  |
| 3 | `StockId` | 默认仓库 |
| 4 | `IsLockStock` |  |
| 5 | `BatchRuleID` |  |
| 6 | `ExpUnit` |  |
| 7 | `StockPlaceId` |  |
| 8 | `OnlineLife` |  |
| 9 | `ExpPeriod` |  |
| 10 | `IsBatchManage` | 批次管理 |
| 11 | `IsKFPeriod` |  |
| 12 | `IsCycleCounting` |  |
| 13 | `CurrencyId` |  |
| 14 | `RefCost` |  |
| 15 | `IsSNManage` | 序列号 |
| 16 | `SNCodeRule` |  |
| 17 | `SNUnit` |  |
| 18 | `SafeStock` | 安全库存 |
| 19 | `ReOrderGood` |  |
| 20 | `MinStock` | 最低库存 |
| 21 | `MaxStock` | 最高库存 |
| 22 | `UnitConvertDir` |  |
| 23 | `EconReOrderQty` |  |
| 24 | `BoxStandardQty` |  |

### 6.5 子表 MaterialSale（销售信息）（14 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `IsATPCheck` |  |
| 2 | `SalePriceUnitId` |  |
| 3 | `SaleUnitId` | 销售单位 |
| 4 | `IsInvoice` |  |
| 5 | `MaxQty` |  |
| 6 | `MinQty` |  |
| 7 | `OrderQty` |  |
| 8 | `OutStockLmtH` |  |
| 9 | `OutStockLmtL` |  |
| 10 | `ISAFTERSALE` |  |
| 11 | `FWARRANTY` |  |
| 12 | `WARRANTYUNITID` |  |
| 13 | `SalGroup` |  |
| 14 | `TaxDiscountsType` |  |

### 6.6 子表 MaterialPurchase（采购信息）（13 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `PurchaseUnitID` | 采购单位 |
| 2 | `PurchaserId` | 采购员 |
| 3 | `DefaultVendor` | 默认供应商 |
| 4 | `IsSourceControl` |  |
| 5 | `ReceiveMinScale` |  |
| 6 | `PurchaseGroupId` |  |
| 7 | `IsVendorQualification` |  |
| 8 | `ReceiveAdvanceDays` |  |
| 9 | `IsQuota` |  |
| 10 | `MinSplitQty` |  |
| 11 | `IsVmiBusiness` |  |
| 12 | `EnableSL` |  |
| 13 | `PurchaseOrgId` |  |

### 6.7 子表 MaterialPlan（计划信息）（22 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `PlanerID` |  |
| 2 | `EOQ` |  |
| 3 | `PlanningStrategy` |  |
| 4 | `OrderPolicy` |  |
| 5 | `PlanWorkshop` |  |
| 6 | `FixLeadTime` |  |
| 7 | `VarLeadTime` |  |
| 8 | `OrderIntervalTime` |  |
| 9 | `PlanIntervalsDays` |  |
| 10 | `PlanBatchSplitQty` |  |
| 11 | `PlanTimeZone` |  |
| 12 | `ReserveType` |  |
| 13 | `PlanOffsetTime` |  |
| 14 | `MinPOQty` |  |
| 15 | `MaxPOQty` |  |
| 16 | `PlanGroupId` |  |
| 17 | `MfgPolicyId` |  |
| 18 | `PlanMode` |  |
| 19 | `AllowPartDelay` |  |
| 20 | `AllowPartAhead` |  |
| 21 | `ProductLine` |  |
| 22 | `IsMrpComBill` |  |

### 6.8 子表 MaterialProduce（生产信息）/ MaterialQM（质检）（31 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `MaterialProduce` |  |
| 2 | `PickStockId` |  |
| 3 | `BOMUnitId` |  |
| 4 | `WorkShopId` |  |
| 5 | `IssueType` |  |
| 6 | `ProduceUnitId` | 生产单位 |
| 7 | `IsKitting` |  |
| 8 | `DefaultRouting` |  |
| 9 | `IsCoby` |  |
| 10 | `PerUnitStandHour` |  |
| 11 | `FinishReceiptOverRate` |  |
| 12 | `IsMainPrd` |  |
| 13 | `IsCompleteSet` |  |
| 14 | `OverControlMode` |  |
| 15 | `MinIssueQty` |  |
| 16 | `IsProductLine` |  |
| 17 | `ProduceBillType` |  |
| 18 | `IsECN` |  |
| 19 | `LossPercent` |  |
| 20 | `BackFlushType` |  |
| 21 | `MaterialQM` |  |
| 22 | `CheckProduct` |  |
| 23 | `CheckIncoming` |  |
| 24 | `IncSampSchemeId` |  |
| 25 | `IncQcSchemeId` |  |
| 26 | `CheckStock` |  |
| 27 | `CheckDelivery` |  |
| 28 | `CheckReturn` |  |
| 29 | `InspectGroupId` |  |
| 30 | `InspectorId` |  |
| 31 | `IsFirstInspect` |  |

### 6.9 其他子表 MaterialStock/MaterialAuxPty/MaterialInvPty/MaterialSubcon（16 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `MaterialInvPty` | 库存属性 |
| 2 | `IsEnable` |  |
| 3 | `IsAffectPrice` |  |
| 4 | `IsAffectPlan` |  |
| 5 | `IsAffectCost` |  |
| 6 | `InvPtyId` |  |
| 7 | `MaterialSubcon` | 委外 |
| 8 | `SubconUnitId` |  |
| 9 | `SubconPriceUnitId` |  |
| 10 | `SUBBILLTYPE` |  |
| 11 | `MaterialCMK` |  |
| 12 | `FComTypeId_CMK` |  |
| 13 | `FSalePrice_CMK` |  |
| 14 | `FPurPrice_CMK` |  |
| 15 | `FSaleStatus_CMK` |  |
| 16 | `FPurStatus_CMK` |  |

## 7. AR_RECEIVEBILL 收款单 96 顶层字段

> 子表/分组：顶层字段（ExecuteBillQuery 查询需加 F 前缀）（66） ｜ 明细子表 RECEIVEBILLENTRY（收款分录）（31） ｜ 子表 RECEIVEBILLSRCENTRY（源单分录）/ RECEIVEBILLREC（19）

### 7.1 顶层字段（ExecuteBillQuery 查询需加 F 前缀）（66 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `BILLNo` | 单号 |
| 2 | `DOCUMENTSTATUS` | 状态 |
| 3 | `FCreatorId` |  |
| 4 | `APPROVERID` |  |
| 5 | `FCreateDate` |  |
| 6 | `SETTLEORGID` | 结算组织 |
| 7 | `ApproveDate` |  |
| 8 | `SALEORGID` | 销售组织 |
| 9 | `EXCHANGETYPE` |  |
| 10 | `RECEIVEAMOUNTFOR` | 应收本币 |
| 11 | `MAINBOOKCURID` |  |
| 12 | `RECEIVEAMOUNT` | 应收原币 |
| 13 | `CURRENCYID` |  |
| 14 | `DATE` | 日期 |
| 15 | `FModifyDate` |  |
| 16 | `ModifierId` |  |
| 17 | `EXCHANGERATE` |  |
| 18 | `WRITTENOFFSTATUS` | 核销状态 |
| 19 | `SALEERID` | 销售员 |
| 20 | `SALEGROUPID` |  |
| 21 | `SALEDEPTID` | 销售部门 |
| 22 | `BillTypeID` | 单据类型 |
| 23 | `REALRECAMOUNTFOR` | 实收本币 |
| 24 | `REALRECAMOUNT` | 实收原币 |
| 25 | `ACCOUNTSYSTEM` |  |
| 26 | `CancelDate` |  |
| 27 | `CancelStatus` |  |
| 28 | `CancellerId` |  |
| 29 | `CONTACTUNITTYPE` |  |
| 30 | `CONTACTUNIT` | 客户 |
| 31 | `PAYUNITTYPE` |  |
| 32 | `PAYUNIT` |  |
| 33 | `BUSINESSTYPE` | 业务类型 |
| 34 | `CreditCheckResult` |  |
| 35 | `ISINIT` |  |
| 36 | `Department` |  |
| 37 | `FPAYORGID` |  |
| 38 | `FIsSameOrg` |  |
| 39 | `FSOURCESYSTEM` |  |
| 40 | `FCASHSALE` |  |
| 41 | `SETTLECUR` |  |
| 42 | `SETTLERATE` |  |
| 43 | `RECAMOUNTFOR` | 收款本币 |
| 44 | `RECAMOUNT` | 收款原币 |
| 45 | `ISB2C` |  |
| 46 | `WBSETTLENO` |  |
| 47 | `IsWriteOff` |  |
| 48 | `MatchMethodID` |  |
| 49 | `FKDPAYNO` |  |
| 50 | `FREMARK` | 备注 |
| 51 | `FTHIRDBILLNO` |  |
| 52 | `FSETTLEMAINBOOKID` |  |
| 53 | `FSETTLEEXCHANGETYPE` |  |
| 54 | `FOUTCONTACTID` |  |
| 55 | `FOUTCONTACTTYPE` |  |
| 56 | `FGYACCOUNTWATERID` |  |
| 57 | `FISCARRYRATE` |  |
| 58 | `PRESETBASE1` |  |
| 59 | `PRESETBASE2` |  |
| 60 | `FPRESETASSISTANT1` |  |
| 61 | `FPRESETASSISTANT2` |  |
| 62 | `FPRESETTEXT1` |  |
| 63 | `FPRESETTEXT2` |  |
| 64 | `FISFROMSALORDER` |  |
| 65 | `FVirIsSameAcctOrg` |  |
| 66 | `SourceBillNumber` |  |

### 7.2 明细子表 RECEIVEBILLENTRY（收款分录）（31 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `SETTLETYPEID` | 结算方式 |
| 2 | `SETTLERECAMOUNTFOR` |  |
| 3 | `SETTLEDISTAMOUNTFOR` |  |
| 4 | `RECTOTALAMOUNTFOR` |  |
| 5 | `WRITTENOFFSTATUS` |  |
| 6 | `WRITTENOFFAMOUNTFOR` |  |
| 7 | `COMMENT` |  |
| 8 | `OPPOSITEBANKACCOUNT` |  |
| 9 | `OPPOSITECCOUNTNAME` |  |
| 10 | `RECEIVEITEM` |  |
| 11 | `HANDLINGCHARGEFOR` |  |
| 12 | `REALRECAMOUNTFOR` | 实收本币 |
| 13 | `FREALRECAMOUNT` |  |
| 14 | `SaleOrderID` |  |
| 15 | `ACCOUNTID` | 收款账户 |
| 16 | `OVERUNDERAMOUNTFOR` |  |
| 17 | `OPPOSITEBANKNAME` |  |
| 18 | `SETTLENO` |  |
| 19 | `BLEND` |  |
| 20 | `PURPOSEID` | 用途 |
| 21 | `ReFundAmount` |  |
| 22 | `FPOSTDATE` |  |
| 23 | `FISPOST` |  |
| 24 | `FMATERIALID` |  |
| 25 | `FSALEORDERNO` |  |
| 26 | `FPrice` |  |
| 27 | `FQty` |  |
| 28 | `COSTID` |  |
| 29 | `ENTRYTAXRATE` |  |
| 30 | `TAXAMOUNTFOR` |  |
| 31 | `RECNOTAXAMOUNTFOR` |  |

### 7.3 子表 RECEIVEBILLSRCENTRY（源单分录）/ RECEIVEBILLREC（19 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `RECEIVEBILLSRCENTRY` | 源单 |
| 2 | `SRCBILLID` |  |
| 3 | `SRCSETTLETYPEID` |  |
| 4 | `SRCCURRENCYID` |  |
| 5 | `PLANRECAMOUNT` |  |
| 6 | `REALRECAMOUNT` |  |
| 7 | `SRCBILLTYPEID` |  |
| 8 | `SRCBILLNO` | 源单号 |
| 9 | `ORDERBILLNO` |  |
| 10 | `FSRCORDERENTRYID` |  |
| 11 | `FSRCPRICE` |  |
| 12 | `FSRCQTY` |  |
| 13 | `RECEIVEBILLREC` |  |
| 14 | `BILLID` |  |
| 15 | `PARLEFTAMOUNTFOR` |  |
| 16 | `USEDAMOUNTFOR` |  |
| 17 | `FBPBILLNUMBER` |  |
| 18 | `BILLPARAMOUNT` |  |
| 19 | `PARLEFTAMOUNTSTD` |  |

## 8. AP_PAYBILL 付款单 102 顶层字段

> 子表/分组：顶层字段（ExecuteBillQuery 查询需加 F 前缀）（68） ｜ 明细子表 PAYBILLENTRY（付款分录）（55） ｜ 子表 PAYBILLSRCENTRY（源单）/ PAYBILLPAYABLE / FPAYBILLMORERECENTRY（24）

### 8.1 顶层字段（ExecuteBillQuery 查询需加 F 前缀）（68 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `BILLNo` | 单号 |
| 2 | `DOCUMENTSTATUS` |  |
| 3 | `CreatorId` |  |
| 4 | `APPROVERID` |  |
| 5 | `CreateDate` |  |
| 6 | `SETTLEORGID` | 结算组织 |
| 7 | `ApproveDate` |  |
| 8 | `PURCHASEORGID` | 采购组织 |
| 9 | `PAYTOTALAMOUNTFOR` | 应付总额本币 |
| 10 | `CURRENCYID` |  |
| 11 | `DATE` |  |
| 12 | `ModifyDate` |  |
| 13 | `ModifierId` |  |
| 14 | `WRITTENOFFSTATUS` |  |
| 15 | `BillTypeID` |  |
| 16 | `PURCHASERID` | 采购员 |
| 17 | `PURCHASERGROUPID` |  |
| 18 | `PURCHASEDEPTID` | 采购部门 |
| 19 | `REALPAYAMOUNTFOR` | 实付本币 |
| 20 | `ACCOUNTSYSTEM` |  |
| 21 | `CancellerId` |  |
| 22 | `CancelStatus` |  |
| 23 | `CancelDate` |  |
| 24 | `CONTACTUNITTYPE` |  |
| 25 | `CONTACTUNIT` | 供应商 |
| 26 | `RECTUNITTYPE` |  |
| 27 | `RECTUNIT` |  |
| 28 | `SOURCESYSTEM` |  |
| 29 | `BUSINESSTYPE` |  |
| 30 | `ISINIT` |  |
| 31 | `Department` |  |
| 32 | `FPAYORGID` |  |
| 33 | `FISSAMEORG` |  |
| 34 | `FISCREDIT` |  |
| 35 | `SETTLERATE` |  |
| 36 | `PAYAMOUNTFOR` | 付款本币 |
| 37 | `EXCHANGETYPE` |  |
| 38 | `MAINBOOKID` |  |
| 39 | `SETTLECUR` |  |
| 40 | `PAYTOTALAMOUNT` | 应付总额原币 |
| 41 | `PAYAMOUNT` | 付款原币 |
| 42 | `REALPAYAMOUNT` | 实付原币 |
| 43 | `EXCHANGERATE` |  |
| 44 | `FScanPoint` |  |
| 45 | `IsWriteOff` |  |
| 46 | `MatchMethodID` |  |
| 47 | `FREALPAY` |  |
| 48 | `FREMARK` |  |
| 49 | `FBookingDate` |  |
| 50 | `FTHIRDBILLNO` |  |
| 51 | `FWBSETTLENO` |  |
| 52 | `FSETTLEMAINBOOKID` |  |
| 53 | `FSETTLEEXCHANGETYPE` |  |
| 54 | `ISCASHPURCHASE` |  |
| 55 | `FOUTCONTACTID` |  |
| 56 | `FOUTCONTACTTYPE` |  |
| 57 | `IsBorrow` |  |
| 58 | `FGYACCOUNTWATERID` |  |
| 59 | `FMoreReceive` |  |
| 60 | `FPRESETASSISTANT1` |  |
| 61 | `FPRESETASSISTANT2` |  |
| 62 | `FPRESETTEXT1` |  |
| 63 | `FPRESETTEXT2` |  |
| 64 | `PRESETBASE1` |  |
| 65 | `PRESETBASE2` |  |
| 66 | `FVirIsSameAcctOrg` |  |
| 67 | `FSHRID` |  |
| 68 | `FLastFinishTime` |  |

### 8.2 明细子表 PAYBILLENTRY（付款分录）（55 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `SETTLETYPEID` | 结算方式 |
| 2 | `SETTLEPAYAMOUNTFOR` |  |
| 3 | `SETTLEDISTAMOUNTFOR` |  |
| 4 | `PAYTOTALAMOUNTFOR` |  |
| 5 | `WRITTENOFFSTATUS` |  |
| 6 | `WRITTENOFFAMOUNTFOR` |  |
| 7 | `OPPOSITEBANKACCOUNT` |  |
| 8 | `COMMENT` |  |
| 9 | `OPPOSITECCOUNTNAME` |  |
| 10 | `PAYITEM` |  |
| 11 | `HANDLINGCHARGEFOR` |  |
| 12 | `REALPAYAMOUNTFOR` | 实付本币 |
| 13 | `REALPAYAMOUNT` |  |
| 14 | `PURCHASEORDERID` |  |
| 15 | `FACCOUNTID` | 付款账户 |
| 16 | `OPPOSITEBANKNAME` |  |
| 17 | `SETTLENO` |  |
| 18 | `BLEND` |  |
| 19 | `PURPOSEID` | 用途 |
| 20 | `OpenAddressRec` |  |
| 21 | `RecType` |  |
| 22 | `CNAPS` |  |
| 23 | `Province` |  |
| 24 | `City` |  |
| 25 | `District` |  |
| 26 | `Urgent` |  |
| 27 | `SubmitStatus` |  |
| 28 | `SubmitUser` |  |
| 29 | `BankStatus` |  |
| 30 | `BankCode` |  |
| 31 | `FINNERACCOUNTID` |  |
| 32 | `FCOSTID` |  |
| 33 | `RefundAmount` |  |
| 34 | `PAYAMOUNTFOR_E` |  |
| 35 | `PAYAMOUNT_E` |  |
| 36 | `FISPOST` |  |
| 37 | `FPOSTDATE` |  |
| 38 | `FMATERIALID` |  |
| 39 | `FPURCHASEORDERNO` |  |
| 40 | `FORDENTRYID` |  |
| 41 | `FRuZhangType` |  |
| 42 | `OVERSHORTAGEFOR` |  |
| 43 | `FEXPENSEDEPTID_E` |  |
| 44 | `FPayType` |  |
| 45 | `PRICEUNITID` |  |
| 46 | `PRICE` |  |
| 47 | `QTY` |  |
| 48 | `SwiftCode` |  |
| 49 | `FWRITTENOFFAMOUNT` |  |
| 50 | `TaxAmt` |  |
| 51 | `BankDetail` |  |
| 52 | `Country` |  |
| 53 | `FIsInvoice` |  |
| 54 | `FNOTVERIFICATEAMOUNT` |  |
| 55 | `FENTRYPREPAYORDERNO` |  |

### 8.3 子表 PAYBILLSRCENTRY（源单）/ PAYBILLPAYABLE / FPAYBILLMORERECENTRY（24 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `PAYBILLSRCENTRY` | 源单 |
| 2 | `REALPAYAMOUNT` |  |
| 3 | `SRCBILLNO` | 源单号 |
| 4 | `SRCBILLID` |  |
| 5 | `PLANPAYAMOUNT` |  |
| 6 | `FPAYPURPOSEID` |  |
| 7 | `FSRCMATERIALID` |  |
| 8 | `FTAXAMOUNT` |  |
| 9 | `SRCQTY` |  |
| 10 | `PAYBILLPAYABLE` |  |
| 11 | `BILLID` |  |
| 12 | `PARLEFTAMOUNTFOR` |  |
| 13 | `USEDAMOUNTFOR` |  |
| 14 | `FKDBPBILLNO` |  |
| 15 | `BPPARAMOUNT` |  |
| 16 | `FPAYBILLMORERECENTRY` |  |
| 17 | `FSETTLETYPEID_M` |  |
| 18 | `FPAYAMOUNTFOR_M` |  |
| 19 | `FACCOUNTID_M` |  |
| 20 | `FBANKDETAIL_M` |  |
| 21 | `FOPPOSITEBANKNAME_M` |  |
| 22 | `FOPPOSITEBANKACCOUNT_M` |  |
| 23 | `FSWIFTCODE_M` |  |
| 24 | `FPayAmount_M` |  |

## 9. AR_Receivable 应收单 / AP_PAYABLE 应付单 核心字段

> 子表/分组：AR_Receivable 应收单核心字段（23） ｜ AP_PAYABLE 应付单核心字段（12）

### 9.1 AR_Receivable 应收单核心字段（23 字段）

> 附注：子表 AP_PAYABLEENTRY（物料/数量/金额明细）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `BillNo` | 单号 |
| 2 | `DocumentStatus` | 状态 |
| 3 | `DATE` | 日期 |
| 4 | `SETTLEORGID` | 结算组织 |
| 5 | `CURRENCYID` |  |
| 6 | `BillTypeID` |  |
| 7 | `APPROVEDATE` |  |
| 8 | `APPROVERID` |  |
| 9 | `FALLAMOUNTFOR` | 应收金额本币 |
| 10 | `NOTWRITTENOFFAMOUNTFOR` | 未核销 |
| 11 | `WRITTENOFFSTATUS` |  |
| 12 | `OPENSTATUS` |  |
| 13 | `RELATEHADPAYAMOUNT` | 已收金额 |
| 14 | `CUSTOMERID` | 客户 |
| 15 | `SALEORGID` | 销售组织 |
| 16 | `SALEDEPTID` | 销售部门 |
| 17 | `SALEGROUPID` | 销售组 |
| 18 | `SALEERID` | 销售员 |
| 19 | `FPAYORGID` |  |
| 20 | `FBUSINESSTYPE` |  |
| 21 | `ISINIT` |  |
| 22 | `REMARK` | 备注 |
| 23 | `FRedBlue` | 红蓝字 |

### 9.2 AP_PAYABLE 应付单核心字段（12 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `BillNo` | 单号 |
| 2 | `FSUPPLIERID` | 供应商 |
| 3 | `FALLAMOUNTFOR` | 应付金额本币 |
| 4 | `FRelateHadPayAmount` | 已付金额 |
| 5 | `FPURCHASEORGID` | 采购组织 |
| 6 | `FPURCHASEDEPTID` | 采购部门 |
| 7 | `FPURCHASERID` | 采购员 |
| 8 | `FCurrencyID` |  |
| 9 | `FREMARK` |  |
| 10 | `FCreatorId` |  |
| 11 | `FCREATEDATE` |  |
| 12 | `FBUSINESSTYPE` |  |

## 10. 其他基础资料（ENG_BOM 物料清单 / BD_Stock 仓库 / BD_DEPARTMENT 部门 / BD_EMPLOYEE 员工）

> 子表/分组：ENG_BOM 物料清单（6） ｜ BD_Stock 仓库（3） ｜ BD_DEPARTMENT 部门（3） ｜ BD_EMPLOYEE 员工（6）

### 10.1 ENG_BOM 物料清单（6 字段）

> 附注：子表 ENG_BOMCHILD（子项明细）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `FNumber` | 编码 |
| 2 | `FName` | 名称 |
| 3 | `FMaterialID` | .FNumber 物料编码 |
| 4 | `FMaterialID` | .FName 物料名称 |
| 5 | `FDocumentStatus` |  |
| 6 | `FForbidStatus` |  |

### 10.2 BD_Stock 仓库（3 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `FNumber` | 编码 |
| 2 | `FName` | 名称 |
| 3 | `FDocumentStatus` |  |

### 10.3 BD_DEPARTMENT 部门（3 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `FNumber` | 编码 |
| 2 | `FName` | 名称 |
| 3 | `FParentId` | .FName 上级部门 |

### 10.4 BD_EMPLOYEE 员工（6 字段）

| # | 字段 | 中文/说明 |
|---:|---|---|
| 1 | `FNumber` | 工号 |
| 2 | `FName` | 姓名 |
| 3 | `FDEPTID` | .FName 部门 |
| 4 | `FSEX` | 性别 |
| 5 | `FPhone` | 电话 |
| 6 | `FIDCardNO` | 身份证 |

---

> 总计：10 个表单块 / 36 个字段分组 / 1217 个字段条目（另有 2 条子表附注）。
> 注：字段条目中的中文说明来自原文（如 `MaterialId 物料`）；`Id`、`FFormId`、`MOdifyDate`、`ISINIT` 等原样收录，未做规范化。