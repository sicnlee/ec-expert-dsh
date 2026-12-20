# 分类 04：FIN财务

> 表数 **674** ｜ 字段总数 **9264** ｜ 本模块外键 **197** ｜ 索引：`00-总览与索引.md`
> 定位：财务核心域：总账/应收/应付/固定资产/出纳/现金流（易仓结算利润主战场）

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `T_FA_CARD` | T_FA_CARD(卡片主信息) | 36 | 8 | 8 | 0 |
| 2 | `T_FA_CHANGE` | T_FA_CHANGE(资产变更单) | 37 | 7 | 7 | 0 |
| 3 | `T_AP_PAYABLEENTRY` | T_AP_PAYABLEEntry(应付单明细) | 56 | 5 | 4 | 1 |
| 4 | `T_FA_DELIVERYASSET` | T_FA_DELIVERYASSET(资产调出单资产明细表) | 9 | 5 | 4 | 1 |
| 5 | `T_AP_PAYABLE` | t_AP_payable(应付单表头) | 50 | 4 | 4 | 0 |
| 6 | `T_IV_SALESIEXPIMP` | T_IV_SALESIEXPIMP（销售发票引入引出） | 21 | 4 | 4 | 0 |
| 7 | `t_AR_receivable` | t_AR_receivable(应收单表头) | 50 | 4 | 4 | 0 |
| 8 | `T_IV_PURCHASEICENTRY` | T_IV_PURCHASEICENTRY(采购发票明细) | 49 | 4 | 3 | 1 |
| 9 | `t_AR_receivableEntry` | t_AR_receivableEntry应收单明细 | 58 | 4 | 3 | 1 |
| 10 | `T_AP_BillingMatchScheme` | T_AP_BillingMatchScheme(核销方案) | 15 | 3 | 3 | 0 |
| 11 | `T_AP_MatchScheme` | T_AP_MatchScheme(核销方案) | 15 | 3 | 3 | 0 |
| 12 | `T_AR_BillingMatchScheme` | T_AR_BillingMatchScheme(核销方案) | 15 | 3 | 3 | 0 |
| 13 | `T_AR_MatchScheme` | T_AR_MatchScheme(核销方案) | 15 | 3 | 3 | 0 |
| 14 | `T_FA_ACCTPOLICY` | T_FA_ACCTPOLICY(会计政策) | 24 | 3 | 3 | 0 |
| 15 | `T_GL_MULTICOLUMNLEDGER` | T_GL_MULTICOLUMNLEDGER(多栏账查询方案) | 11 | 3 | 3 | 0 |
| 16 | `T_CN_PAYAPPLYENTRY` | T_CN_PAYAPPLYENTRY（付款申请单分录） | 22 | 3 | 2 | 1 |
| 17 | `T_FA_BORROWENTRY` | T_FA_BORROWENTRY(资产借用单表体) | 16 | 3 | 2 | 1 |
| 18 | `T_FA_DEPRADJUSTENTRY` | T_FA_DEPRADJUSTENTRY(折旧调整明细单) | 28 | 3 | 2 | 1 |
| 19 | `T_FA_DISPOSALENTRY` | T_FA_DISPOSALENTRY(资产处置单资产分录) | 14 | 3 | 2 | 1 |
| 20 | `T_IV_SALESICENTRY` | T_IV_SALESICENTRY(销售发票明细) | 50 | 3 | 2 | 1 |
| 21 | `T_AP_MatchBill` | T_AP_MatchBill(核销单据配置) | 8 | 2 | 2 | 0 |
| 22 | `T_AP_MatchConfig` | T_AP_MatchConfig(核销单据字段配置表) | 16 | 2 | 2 | 0 |
| 23 | `T_AP_PAYBILL` | T_AP_PAYBILL(付款单) | 51 | 2 | 2 | 0 |
| 24 | `T_AP_REFUNDBILL` | T_AP_REFUNDBILL(付款退款单表头) | 49 | 2 | 2 | 0 |
| 25 | `T_AR_RECEIVEBILL` | T_AR_RECEIVEBILL(收款单) | 48 | 2 | 2 | 0 |
| 26 | `T_AR_REFUNDBILL` | T_AR_REFUNDBILL(收款退款单) | 48 | 2 | 2 | 0 |
| 27 | `T_CN_BANKACNT` | T_CN_BANKACNT（银行账号） | 34 | 2 | 2 | 0 |
| 28 | `T_CN_BANKSTATESOLUTION` | T_CN_BANKSTATESOLUTION（银行对账单引入方案） | 13 | 2 | 2 | 0 |
| 29 | `T_CN_BANKTOACCOUNT` | T_CN_BANKTOACCOUNT(银行账号对应科目表头) | 2 | 2 | 2 | 0 |
| 30 | `T_CN_BILLPAYSETTLE` | T_CN_BILLPAYSETTLE（应付票据结算单） | 30 | 2 | 2 | 0 |
| 31 | `T_CN_BILLRECEIVABLE` | T_CN_BILLRECEIVABLE（应收票据） | 48 | 2 | 2 | 0 |
| 32 | `T_FA_ACCEPTANCE` | T_FA_ACCEPTANCE(资产验收单表) | 18 | 2 | 2 | 0 |
| 33 | `T_FA_ALTERMODEGROUP` | T_FA_ALTERMODEGROUP(变动方式分组) | 7 | 2 | 2 | 0 |
| 34 | `T_FA_ASSETTYPEGROUP` | T_FA_ASSETTYPEGROUP(资产类别组) | 7 | 2 | 2 | 0 |
| 35 | `T_FA_COUNTINGREPORT` | T_FA_COUNTINGREPORT(资产盘点表) | 18 | 2 | 2 | 0 |
| 36 | `T_FA_DELIVERY` | T_FA_DELIVERY(资产调出单表) | 25 | 2 | 2 | 0 |
| 37 | `T_FA_DEPRMETHOD` | T_FA_DEPRMETHOD(折旧方法） | 18 | 2 | 2 | 0 |
| 38 | `T_FA_DISPOSAL` | T_FA_DISPOSAL(资产处置单) | 20 | 2 | 2 | 0 |
| 39 | `T_FA_REQUISITION` | T_FA_REQUISITION(资产申请单) | 19 | 2 | 2 | 0 |
| 40 | `T_FA_STATUSGROUP` | T_FA_STATUSGROUP(资产状态组) | 3 | 2 | 2 | 0 |
| 41 | `T_GL_AUTOTRANSFER` | T_GL_AUTOTRANSFER(自动转账主表) | 10 | 2 | 2 | 0 |
| 42 | `T_FA_PICKINGENTRY` | T_FA_PICKINGENTRY(资产领用单-单据体) | 12 | 3 | 1 | 2 |
| 43 | `T_AP_BillingMatchLogEntry` | T_AP_BillingMatchLogEntry(应付开票核销表分录) | 60 | 2 | 1 | 1 |
| 44 | `T_AP_PAYBILLENTRY` | T_AP_PAYBILLENTRY(付款单明细) | 36 | 2 | 1 | 1 |
| 45 | `T_AP_PAYMatchLogENTRY` | T_AP_PAYMatchLogENTRY(应付付款核销表分录) | 49 | 2 | 1 | 1 |
| 46 | `T_AR_RECEIVEBILLENTRY` | T_AR_RECEIVEBILLENTRY(收款单明细) | 38 | 2 | 1 | 1 |
| 47 | `T_CN_INITNOTREACHENTRY` | T_CN_INITNOTREACHENTRY（期初未达明细） | 12 | 2 | 1 | 1 |
| 48 | `T_CN_PARVALUEENTRY` | T_CN_PARVALUEENTRY（现金面值表体） | 4 | 2 | 1 | 1 |
| 49 | `T_FA_ACCEPTASSET` | T_FA_ACCEPTASSET(验收单资产明细表) | 15 | 2 | 1 | 1 |
| 50 | `T_FA_ALTERMODE` | T_FA_ALTERMODE(变动方式) | 20 | 2 | 1 | 1 |
| 51 | `T_FA_ASSETTYPE` | T_FA_ASSETTYPE(资产类别) | 25 | 2 | 1 | 1 |
| 52 | `T_FA_CARDDETAIL` | T_FA_CARDDETAIL(实物信息) | 19 | 2 | 1 | 1 |
| 53 | `T_FA_COUNTINGRPTENTRY` | T_FA_COUNTINGRPTENTRY(资产盘点表表体) | 32 | 2 | 1 | 1 |
| 54 | `T_FA_COUNTINGSHEETENTRY` | T_FA_COUNTINGSHEETENTRY（盘盈盘亏单表体） | 26 | 2 | 1 | 1 |
| 55 | `T_FA_ChangeDev` | T_FA_ChangeDev(资产变更单_附属设备) | 16 | 2 | 1 | 1 |
| 56 | `T_FA_ChangeDevPre` | T_FA_ChangeDevPre(资产变更单变更前_附属设备) | 16 | 2 | 1 | 1 |
| 57 | `T_FA_DEPRMETHODENTRY` | T_FA_DEPRMETHODENTRY(折旧方法明细表) | 6 | 2 | 1 | 1 |
| 58 | `T_FA_DEVICE` | T_FA_DEVICE(附属设备) | 14 | 2 | 1 | 1 |
| 59 | `T_FA_REQUISITIONENTRY` | T_FA_REQUISITIONENTRY(资产申请单分录) | 15 | 2 | 1 | 1 |
| 60 | `T_FA_STATUS` | T_FA_STATUS(资产状态) | 19 | 2 | 1 | 1 |
| 61 | `T_GL_AUTOTRANSFERENTRY` | T_GL_AUTOTRANSFERENTRY(自动转账分录表) | 17 | 2 | 1 | 1 |
| 62 | `T_GL_MULTICOLUMN` | T_GL_MULTICOLUMN(多栏账查询方案列选项) | 6 | 2 | 1 | 1 |
| 63 | `T_IV_PUREXPINVENTRY` | T_IV_PUREXPINVENTRY(采购费用发票明细) | 34 | 2 | 1 | 1 |
| 64 | `T_AP_BillingMatchLog` | T_AP_BillingMatchLog(应付开票核销表) | 14 | 1 | 1 | 0 |
| 65 | `T_AP_BusinessTYPEENUM` | T_AP_BusinessTYPEENUM(应付业务类型枚举） | 2 | 1 | 1 | 0 |
| 66 | `T_AP_FieldConfig` | T_AP_FieldConfig(核销字段配置) | 21 | 1 | 1 | 0 |
| 67 | `T_AP_InnerpayClear` | T_AP_InnerpayClear(应付清理单) | 10 | 1 | 1 | 0 |
| 68 | `T_AP_Matck` | T_AP_Matck(核销单) | 11 | 1 | 1 | 0 |
| 69 | `T_AP_OTHERPAYABLE` | T_AP_OTHERPAYABLE(其他应付单表头） | 49 | 1 | 1 | 0 |
| 70 | `T_AP_PAYMatchLog` | T_AP_PAYMatchLog(应付付款核销表) | 15 | 1 | 1 | 0 |
| 71 | `T_AP_RecPayConDateSet` | T_AP_RecPayConDateSet（收付款条件到期日计算日期对应表） | 9 | 1 | 1 | 0 |
| 72 | `T_AP_SOURCEFORMABLE` | T_AP_SOURCEFORMABLE上游单据列表（快速新增应付单） | 10 | 1 | 1 | 0 |
| 73 | `T_AR_BillingMatchLog` | T_AR_BillingMatchLog(应收开票核销表) | 14 | 1 | 1 | 0 |
| 74 | `T_AR_BusinessTYPEENUM` | T_AR_BusinessTYPEENUM(应付业务类型枚举） | 2 | 1 | 1 | 0 |
| 75 | `T_AR_InnerRecClear` | T_AR_InnerRecClear(内部应收清理单） | 10 | 1 | 1 | 0 |
| 76 | `T_AR_Matck` | T_AR_Matck(核销单) | 11 | 1 | 1 | 0 |
| 77 | `T_AR_OtherRecAble` | T_AR_OtherRecAble(其他应收单表头） | 49 | 1 | 1 | 0 |
| 78 | `T_AR_RECMacthLog` | T_AR_RECMacthLog(应收收款核销表) | 14 | 1 | 1 | 0 |
| 79 | `T_CN_ALTERAPPLY` | T_CN_ALTERAPPLY(银行账户变更单) | 37 | 1 | 1 | 0 |
| 80 | `T_CN_BANKACNTBAL` | T_CN_BANKACNTBAL（银行存款余额表头） | 7 | 1 | 1 | 0 |
| 81 | `T_CN_BANKACNTBALINIT` | T_CN_BANKACNTBALINIT（银行存款期初表头） | 15 | 1 | 1 | 0 |
| 82 | `T_CN_BANKACNTSTATE` | T_CN_BANKACNTSTATE（银行对账单表头） | 25 | 1 | 1 | 0 |
| 83 | `T_CN_BANKTRANSBILL` | T_CN_BANKTRANSBILL（银行转账单表头） | 20 | 1 | 1 | 0 |
| 84 | `T_CN_BANKTRANSCFG` | T_CN_BANKTRANSCFG（银行存取款类单据配置表头） | 3 | 1 | 1 | 0 |
| 85 | `T_CN_BILLRECSETTLE` | T_CN_BILLRECSETTLE（应收票据结算单） | 33 | 1 | 1 | 0 |
| 86 | `T_CN_BLENDDATA` | T_CN_BLENDDATA（银行对账勾对记录） | 8 | 1 | 1 | 0 |
| 87 | `T_CN_CANCELAPPLY` | T_CN_CANCELAPPLY(银行账户销户单) | 24 | 1 | 1 | 0 |
| 88 | `T_CN_CASHACCESSBILL` | T_CN_CASHACCESSBILL（现金存取单） | 20 | 1 | 1 | 0 |
| 89 | `T_CN_CASHACCOUNT` | T_CN_CASHACCOUNT（现金账号） | 16 | 1 | 1 | 0 |
| 90 | `T_CN_CASHBALANCE` | T_CN_CASHBALANCE（现金余额表表头） | 7 | 1 | 1 | 0 |
| 91 | `T_CN_CASHBALINIT` | T_CN_CASHBALINIT（现金期初表头） | 14 | 1 | 1 | 0 |
| 92 | `T_CN_CASHCHECK` | T_CN_CASHCHECK（现金盘点表表头） | 23 | 1 | 1 | 0 |
| 93 | `T_CN_CASHFEXCHANGBILL` | T_CN_CASHFEXCHANGBILL(现金购汇单表头) | 19 | 1 | 1 | 0 |
| 94 | `T_CN_CASHTRANSBILL` | T_CN_CASHTRANSBILL(现金转账单表头) | 21 | 1 | 1 | 0 |
| 95 | `T_CN_ENTRYACCOUNT` | T_CN_ENTRYACCOUNT(登帐设置表头) | 8 | 1 | 1 | 0 |
| 96 | `T_CN_INITNOTREACH` | T_CN_INITNOTREACH（期初未达） | 6 | 1 | 1 | 0 |
| 97 | `T_CN_INNERACCOUNT` | T_CN_INNERACCOUNT（内部账户） | 22 | 1 | 1 | 0 |
| 98 | `T_CN_INNERACCTADJUST` | T_CN_INNERACCTADJUST（内部账户调整单） | 25 | 1 | 1 | 0 |
| 99 | `T_CN_INNERACTINIT` | T_CN_INNERACTINIT（收付内部账户期初表头） | 14 | 1 | 1 | 0 |
| 100 | `T_CN_INNERBillACCOUNT` | T_CN_INNERBillACCOUNT(内部票据账户) | 17 | 1 | 1 | 0 |
| 101 | `T_CN_JOURNAL` | T_CN_JOURNAL(手工日记账) | 30 | 1 | 1 | 0 |
| 102 | `T_CN_OPENAPPLY` | T_CN_OPENAPPLY(开户申请单) | 29 | 1 | 1 | 0 |
| 103 | `T_CN_PARVALUE` | T_CN_PARVALUE（现金面值表头） | 3 | 1 | 1 | 0 |
| 104 | `T_CN_PAYAPPLY` | T_CN_PAYAPPLY(付款申请单表头) | 49 | 1 | 1 | 0 |
| 105 | `T_CN_RECPAYPURPOSE` | T_CN_RECPAYPURPOSE（收付款用途） | 16 | 1 | 1 | 0 |
| 106 | `T_CN_SPECIALBILLTYPE` | T_CN_SPECIALBILLTYPE（特殊单据类型） | 4 | 1 | 1 | 0 |
| 107 | `T_FA_BORROW` | T_FA_BORROW(资产借用单) | 20 | 1 | 1 | 0 |
| 108 | `T_FA_COUNTINGSHEET` | T_FA_COUNTINGSHEET（盘盈盘亏单） | 22 | 1 | 1 | 0 |
| 109 | `T_FA_DEPRADJUST` | T_FA_DEPRADJUST(折旧调整单) | 19 | 1 | 1 | 0 |
| 110 | `T_FA_DEPRMETHODITEM` | T_FA_DEPRMETHODITEM（折旧方法元素表） | 4 | 1 | 1 | 0 |
| 111 | `T_FA_DEPRPOLICY` | T_FA_DEPRPOLICY(折旧政策) | 20 | 1 | 1 | 0 |
| 112 | `T_FA_INVENTSCHEME` | T_FA_INVENTSCHEME(盘点方案) | 27 | 1 | 1 | 0 |
| 113 | `T_FA_PICKING` | T_FA_PICKING(资产领用单) | 16 | 1 | 1 | 0 |
| 114 | `T_FA_POSITION` | T_FA_POSITION(资产位置） | 16 | 1 | 1 | 0 |
| 115 | `T_FA_WorkLoad` | T_FA_WorkLoad(工作量管理) | 13 | 1 | 1 | 0 |
| 116 | `T_FIN_DUECALMETHOD` | T_FIN_DUECALMETHOD(到期日确定方式) | 3 | 1 | 1 | 0 |
| 117 | `T_FIN_OTHERS` | T_FIN_OTHERS(其他) | 11 | 1 | 1 | 0 |
| 118 | `T_GL_ADJUSTPERIOD` | T_GL_ADJUSTPERIOD(调整期间) | 9 | 1 | 1 | 0 |
| 119 | `T_GL_VOUCHER` | t_gl_voucher(凭证) | 44 | 1 | 1 | 0 |
| 120 | `T_GL_VOUCHERSUMMARY` | T_GL_VOUCHERSUMMARY(凭证汇总) | 34 | 1 | 1 | 0 |
| 121 | `T_GL_VoucherModel` | T_GL_VoucherModel(模式凭证) | 21 | 1 | 1 | 0 |
| 122 | `T_IV_PURCHASEIC` | T_IV_PURCHASEIC(采购发票) | 53 | 1 | 1 | 0 |
| 123 | `T_IV_PUREXPINV` | T_IV_PUREXPINV(采购费用发票) | 51 | 1 | 1 | 0 |
| 124 | `T_IV_SALESIC` | T_IV_SALESIC(销售发票) | 45 | 1 | 1 | 0 |
| 125 | `T_IV_SALESIEXPTEMP` | T_IV_SALESIEXPTEMP（销售发票引出临时单据） | 29 | 1 | 1 | 0 |
| 126 | `T_IV_SALESIIMPTEMP` | T_IV_SALESIIMPTEMP（销售发票引入临时单据） | 28 | 1 | 1 | 0 |
| 127 | `t_CN_InnerBankBal` | t_CN_InnerBankBal(内部账户余额表） | 7 | 1 | 1 | 0 |
| 128 | `T_CN_CASHACCESSBILLENTRY` | T_CN_CASHACCESSBILLENTRY（现金存取单表体） | 13 | 2 | 0 | 2 |
| 129 | `T_AP_ASSPURCHASEORDER` | T_AP_ASSPURCHASEORDER(关联采购订单) | 7 | 1 | 0 | 1 |
| 130 | `T_AP_BillingMatchLogEntry_T` | T_AP_BillingMatchLogEntry_T(应付开票核销表分录) | 8 | 1 | 0 | 1 |
| 131 | `T_AP_BillingMatchSchemeEntry` | T_AP_BillingMatchSchemeEntry（核销方案表体） | 6 | 1 | 0 | 1 |
| 132 | `T_AP_BillingMatchScheme_L` | T_AP_BillingMatchScheme_L(核销方案多语言表) | 5 | 1 | 0 | 1 |
| 133 | `T_AP_BusinessTYPEENUM_L` | T_AP_BusinessTYPEENUM_L(业务描述类型多语言） | 4 | 1 | 0 | 1 |
| 134 | `T_AP_FieldConfig_L` | T_AP_FieldConfig_L(核销字段配置多语言表) | 6 | 1 | 0 | 1 |
| 135 | `T_AP_InnerpayClearEntry` | T_AP_InnerpayClearEntry(应付清理单表体） | 28 | 1 | 0 | 1 |
| 136 | `T_AP_MatchBillEntry` | T_AP_MatchBillEntry(核销单据配置明细) | 9 | 1 | 0 | 1 |
| 137 | `T_AP_MatchBill_L` | T_AP_MatchBill_L(核销单据配置多语言表) | 4 | 1 | 0 | 1 |
| 138 | `T_AP_MatchConfigEntry` | T_AP_MatchConfigEntry(核销单据字段配置表体) | 6 | 1 | 0 | 1 |
| 139 | `T_AP_MatchConfig_L` | T_AP_MatchConfig_L(核销单据配置多语言表) | 4 | 1 | 0 | 1 |
| 140 | `T_AP_MatchSchemeEntry` | T_AP_MatchSchemeEntry（核销方案表体） | 6 | 1 | 0 | 1 |
| 141 | `T_AP_MatchScheme_L` | T_AP_MatchScheme_L(核销方案多语言表) | 5 | 1 | 0 | 1 |
| 142 | `T_AP_MatckEntry` | T_AP_MatckEntry(核销单表体) | 28 | 1 | 0 | 1 |
| 143 | `T_AP_OTHERPAYABLEENTRY` | T_AP_OTHERPAYABLEENTRY(其他应付单表体） | 31 | 1 | 0 | 1 |
| 144 | `T_AP_PAYABLEENTRY_L` | T_AP_PAYABLEENTRY_L(应付单明细多语言） | 5 | 1 | 0 | 1 |
| 145 | `T_AP_PAYABLEEntry_O` | T_AP_PAYABLEEntry_O(应付单明细_其他信息) | 24 | 1 | 0 | 1 |
| 146 | `T_AP_PAYABLEFIN` | T_AP_PAYABLEFIN(应付单财务） | 14 | 1 | 0 | 1 |
| 147 | `T_AP_PAYABLEPLAN` | T_AP_PAYABLEPlan(应付单付款计划） | 15 | 1 | 0 | 1 |
| 148 | `T_AP_PAYABLESUPPLIER` | T_AP_PAYABLESUPPLIER(应付单供应商) | 5 | 1 | 0 | 1 |
| 149 | `T_AP_PAYABLETAX` | T_AP_PAYABLETAX(应付单税组合） | 11 | 1 | 0 | 1 |
| 150 | `T_AP_PAYABLE_LK` | T_AP_PAYABLE_LK(应付单单据流转) | 25 | 1 | 0 | 1 |
| 151 | `T_AP_PAYBILLSRCENTRY` | T_AP_PAYBILLSRCENTRY(付款单源单明细) | 32 | 1 | 0 | 1 |
| 152 | `T_AP_PAYMatchLogENTRY_T` | T_AP_PAYMatchLogENTRY_T(应付付款核销表分录) | 4 | 1 | 0 | 1 |
| 153 | `T_AP_REFUNDBILLENTRY` | T_AP_REFUNDBILLENTRY(付款退款单明细) | 27 | 1 | 0 | 1 |
| 154 | `T_AP_REFUNDBILLSRCENTRY` | T_AP_REFUNDBILLSRCENTRY(付款退款单源单明细) | 15 | 1 | 0 | 1 |
| 155 | `T_AP_RecPayConDateSet_L` | T_AP_RecPayConDateSet_L（收付款条件到期日计算日期对应多语言表） | 4 | 1 | 0 | 1 |
| 156 | `T_AP_SOURCEFORMABLE_L` | T_AP_SOURCEFORMABLE_L(上游单据多语言) | 4 | 1 | 0 | 1 |
| 157 | `T_AR_ASSSALESORDER` | T_AR_ASSSALESORDER(关联销售订单) | 7 | 1 | 0 | 1 |
| 158 | `T_AR_BillingMatchLogENTRY` | T_AR_BillingMatchLogENTRY(应收开票核销表分录) | 58 | 1 | 0 | 1 |
| 159 | `T_AR_BillingMatchSchemeEntry` | T_AR_BillingMatchSchemeEntry（核销方案表体） | 6 | 1 | 0 | 1 |
| 160 | `T_AR_BillingMatchScheme_L` | T_AR_BillingMatchScheme_L(核销方案多语言表) | 5 | 1 | 0 | 1 |
| 161 | `T_AR_BusinessTYPEENUM_L` | T_AR_BusinessTYPEENUM_L(业务类型多语言） | 4 | 1 | 0 | 1 |
| 162 | `T_AR_InnerRecClearEntry` | T_AR_InnerRecClearEntry(内部应收清理单表体） | 28 | 1 | 0 | 1 |
| 163 | `T_AR_MatchSchemeEntry` | T_AR_MatchSchemeEntry（核销方案表体） | 6 | 1 | 0 | 1 |
| 164 | `T_AR_MatchScheme_L` | T_AR_MatchScheme_L(核销方案多语言表) | 5 | 1 | 0 | 1 |
| 165 | `T_AR_MatckEntry` | T_AR_MatckEntry(核销单表体) | 28 | 1 | 0 | 1 |
| 166 | `T_AR_OtherRecAbleENTRY` | T_AR_OtherRecAbleENTRY(其他应收单表体） | 19 | 1 | 0 | 1 |
| 167 | `T_AR_RECEIVEBILLSRCENTRY` | T_AR_RECEIVEBILLSRCENTRY(收款单源单明细) | 14 | 1 | 0 | 1 |
| 168 | `T_AR_RECMacthLogENTRY` | T_AR_RECMacthLogENTRY(应收收款核销表分录) | 50 | 1 | 0 | 1 |
| 169 | `T_AR_REFUNDBILLENTRY` | T_AR_REFUNDBILLENTRY(收款退款单明细) | 26 | 1 | 0 | 1 |
| 170 | `T_AR_REFUNDBILLSRCENTRY` | T_AR_REFUNDBILLSRCENTRY(收款退款单源单明细) | 15 | 1 | 0 | 1 |
| 171 | `T_AR_ReceivABLETAX` | T_AR_ReceivABLETAX(应收单税组合） | 11 | 1 | 0 | 1 |
| 172 | `T_CN_ALTERAPPLY_L` | T_CN_ALTERAPPLY_L(银行账户变更单多语言表) | 10 | 1 | 0 | 1 |
| 173 | `T_CN_BANKACNTBALENTRY` | T_CN_BANKACNTBALENTRY（银行存款余额表体） | 13 | 1 | 0 | 1 |
| 174 | `T_CN_BANKACNTBALINITENTRY` | T_CN_BANKACNTBALINITENTRY（银行存款期初表体） | 22 | 1 | 0 | 1 |
| 175 | `T_CN_BANKACNTSTATEENTRY` | T_CN_BANKACNTSTATEENTRY（银行对账单表体） | 14 | 1 | 0 | 1 |
| 176 | `T_CN_BANKACNT_L` | T_CN_BANKACNT_L（银行账号多语言表） | 7 | 1 | 0 | 1 |
| 177 | `T_CN_BANKSTATESLTENTRY` | T_CN_BANKSTATESLTENTRY（银行对账单引入方案明细） | 6 | 1 | 0 | 1 |
| 178 | `T_CN_BANKSTATESOLUTION_L` | T_CN_BANKSTATESOLUTION_L（银行对账单引入方案多语言） | 5 | 1 | 0 | 1 |
| 179 | `T_CN_BANKTOACCOUNTENTRY` | T_CN_BANKTOACCOUNTENTRY(银行账号对应科目表体) | 7 | 1 | 0 | 1 |
| 180 | `T_CN_BANKTRANSBILLENTRY` | T_CN_BANKTRANSBILLENTRY（银行转账单表体） | 21 | 1 | 0 | 1 |
| 181 | `T_CN_BANKTRANSCFGENTRY` | T_CN_BANKTRANSCFGENTRY（银行存取款类单据配置表体） | 37 | 1 | 0 | 1 |
| 182 | `T_CN_BILLPAYOTHER` | T_CN_BILLPAYOTHER（应付票据-其他信息） | 11 | 1 | 0 | 1 |
| 183 | `T_CN_BILLPAYSETTLEENTRY` | T_CN_BILLPAYSETTLEENTRY（应付票据结算单明细） | 19 | 1 | 0 | 1 |
| 184 | `T_CN_BILLRECEIVABLEENDORSE` | T_CN_BILLRECEIVABLEENDORSE（应收票据背书明细） | 5 | 1 | 0 | 1 |
| 185 | `T_CN_BILLRECOTHER` | T_CN_BILLRECOTHER（应收票据-其他信息） | 11 | 1 | 0 | 1 |
| 186 | `T_CN_BILLRECSETTLEENTRY` | T_CN_BILLRECSETTLEENTRY（应收票据结算单明细） | 29 | 1 | 0 | 1 |
| 187 | `T_CN_BLENDDATAENTRY` | T_CN_BLENDDATAENTRY（银行对账勾对记录表体） | 12 | 1 | 0 | 1 |
| 188 | `T_CN_CANCELAPPLY_L` | T_CN_CANCELAPPLY_L(银行账户销户单多语言表) | 5 | 1 | 0 | 1 |
| 189 | `T_CN_CASHACCOUNT_L` | T_CN_CASHACCOUNT_L（现金账号多语言表） | 5 | 1 | 0 | 1 |
| 190 | `T_CN_CASHBALANCEENTY` | T_CN_CASHBALANCEENTY（现金余额表表体） | 13 | 1 | 0 | 1 |
| 191 | `T_CN_CASHBALINITENTRY` | T_CN_CASHBALINITENTRY（现金期初表体） | 13 | 1 | 0 | 1 |
| 192 | `T_CN_CASHCHECKENTRY` | T_CN_CASHCHECKENTRY（现金盘点表表体） | 7 | 1 | 0 | 1 |
| 193 | `T_CN_CASHFEXCHANGBILLENTRY` | T_CN_CASHFEXCHANGBILLENTRY(现金购汇单表体) | 18 | 1 | 0 | 1 |
| 194 | `T_CN_CASHTOACCOUNTENTRY` | T_CN_CASHTOACCOUNTENTRY(现金账号对应科目表体) | 7 | 1 | 0 | 1 |
| 195 | `T_CN_CASHTRANSBILLENTRY` | T_CN_CASHTRANSBILLENTRY(现金转账单表体) | 12 | 1 | 0 | 1 |
| 196 | `T_CN_ENTRYACCOUNTENTRY` | T_CN_ENTRYACCOUNTENTRY(登帐设置表体) | 5 | 1 | 0 | 1 |
| 197 | `T_CN_INITNOTREACHENTRY_L` | T_CN_INITNOTREACHENTRY_L（期初未达明细多语言） | 4 | 1 | 0 | 1 |
| 198 | `T_CN_INNERACCOUNT_L` | T_CN_INNERACCOUNT_L（内部账户多语言表） | 5 | 1 | 0 | 1 |
| 199 | `T_CN_INNERACCTADJUSTENTRY` | T_CN_INNERACCTADJUSTENTRY（内部账户调整单明细） | 27 | 1 | 0 | 1 |
| 200 | `T_CN_INNERACTINITENTRY` | T_CN_INNERACTINITENTRY（收付内部账户期初表体） | 14 | 1 | 0 | 1 |
| 201 | `T_CN_INNERBillACCOUNT_L` | T_CN_INNERBillACCOUNT_L(内部票据账户多语言表) | 5 | 1 | 0 | 1 |
| 202 | `T_CN_JOURNALENTRY` | T_CN_JOURNALENTRY(手工日记账明细表) | 19 | 1 | 0 | 1 |
| 203 | `T_CN_OPENAPPLY_L` | T_CN_OPENAPPLY_L(开户申请单多语言表) | 4 | 1 | 0 | 1 |
| 204 | `T_CN_PARVALUEENTRY_L` | T_CN_PARVALUEENTRY_L（现金面值表体多语言） | 4 | 1 | 0 | 1 |
| 205 | `T_CN_PAYAPPLYENTRY_L` | T_CN_PAYAPPLYENTRY_L（付款申请单分录多语言） | 6 | 1 | 0 | 1 |
| 206 | `T_CN_PAYAPPLYENTRY_LK` | T_CN_PAYAPPLYENTRY_LK (付款申请单 单据转换) | 14 | 1 | 0 | 1 |
| 207 | `T_CN_RECPAYPURPOSE_L` | T_CN_RECPAYPURPOSE_L（收付款用途多语言） | 5 | 1 | 0 | 1 |
| 208 | `T_CN_SPECIALBILLTYPE_L` | T_CN_SPECIALBILLTYPE_L（特殊单据类型多语言表） | 4 | 1 | 0 | 1 |
| 209 | `T_FA_ACCEPTANCE_L` | T_FA_ACCEPTANCE_L(资产验收单多语言表) | 4 | 1 | 0 | 1 |
| 210 | `T_FA_ACCEPTASSET_L` | T_FA_ACCEPTASSET_L(验收单资产明细多语言表) | 6 | 1 | 0 | 1 |
| 211 | `T_FA_ACCTPOLICYASSET` | T_FA_ACCTPOLICYASSET(会计政策资产政策) | 16 | 1 | 0 | 1 |
| 212 | `T_FA_ACCTPOLICYORG` | T_FA_ACCTPOLICYORG(会计政策适用核算组织) | 8 | 1 | 0 | 1 |
| 213 | `T_FA_ACCTPOLICY_L` | T_FA_ACCTPOLICY_L(会计政策多语言) | 5 | 1 | 0 | 1 |
| 214 | `T_FA_ALLOCATION` | T_FA_ALLOCATION(使用与分配) | 10 | 1 | 0 | 1 |
| 215 | `T_FA_ALTERMODEGROUP_L` | T_FA_ALTERMODEGROUP_L(变动方式类型多语言) | 5 | 1 | 0 | 1 |
| 216 | `T_FA_ALTERMODE_L` | T_FA_ALTERMODE_L(变动方式多语言) | 5 | 1 | 0 | 1 |
| 217 | `T_FA_ASSETTYPEGROUP_L` | T_FA_ASSETTYPEGROUP_L(资产类别分组多语言) | 5 | 1 | 0 | 1 |
| 218 | `T_FA_ASSETTYPE_L` | T_FA_ASSETTYPE_L(资产类别多语言) | 5 | 1 | 0 | 1 |
| 219 | `T_FA_BORROWDETAIL` | T_FA_BORROWDETAIL(资产借用单表体明细) | 6 | 1 | 0 | 1 |
| 220 | `T_FA_BORROWENTRY_L` | T_FA_BORROWENTRY_L(资产借用单表体多语言) | 4 | 1 | 0 | 1 |
| 221 | `T_FA_CARDDETAIL_L` | T_FA_CARDDETAIL_L（实物信息多语言） | 6 | 1 | 0 | 1 |
| 222 | `T_FA_CARD_L` | T_FA_CARD_L(卡片主多语言) | 4 | 1 | 0 | 1 |
| 223 | `T_FA_CHANGE_L` | T_FA_CHANGE_L(资产变更单多语言) | 4 | 1 | 0 | 1 |
| 224 | `T_FA_COUNTINGREPORT_L` | T_FA_COUNTINGREPORT_L(资产盘点表多语言表) | 4 | 1 | 0 | 1 |
| 225 | `T_FA_COUNTINGRPTENTRY_L` | T_FA_COUNTINGRPTENTRY_L(资产盘点表表体多语言表) | 5 | 1 | 0 | 1 |
| 226 | `T_FA_COUNTINGSHEETENTRY_L` | T_FA_COUNTINGSHEETENTRY_L(盘盈盘亏单表体多语言表) | 4 | 1 | 0 | 1 |
| 227 | `T_FA_ChangeAlloc` | T_FA_ChangeAlloc(资产变更单_使用分配) | 12 | 1 | 0 | 1 |
| 228 | `T_FA_ChangeDevPre_L` | T_FA_ChangeDevPre_L(资产变更单变更前_附属设备多语言) | 8 | 1 | 0 | 1 |
| 229 | `T_FA_ChangeDev_L` | T_FA_ChangeDev_L(资产变更单_附属设备多语言) | 8 | 1 | 0 | 1 |
| 230 | `T_FA_ChangeFin` | T_FA_ChangeFin(资产变更单_财务信息) | 37 | 1 | 0 | 1 |
| 231 | `T_FA_ChangeObj` | T_FA_ChangeObj(资产变更单_实物信息) | 10 | 1 | 0 | 1 |
| 232 | `T_FA_ChangePreAlloc` | T_FA_ChangePreAlloc(资产变更单_使用分配) | 11 | 1 | 0 | 1 |
| 233 | `T_FA_DELIVERYASSET_L` | T_FA_DELIVERYASSET_L(资产调出单资产明细多语言表) | 4 | 1 | 0 | 1 |
| 234 | `T_FA_DELIVERYDETAIL` | T_FA_DELIVERYDETAIL(资产调出单资产实物分录表) | 4 | 1 | 0 | 1 |
| 235 | `T_FA_DELIVERYDEVICE` | T_FA_DELIVERYDEVICE(调出单资产附属设备分录表) | 4 | 1 | 0 | 1 |
| 236 | `T_FA_DELIVERYFIN` | T_FA_DELIVERYFIN(调出单资产财务分录表) | 11 | 1 | 0 | 1 |
| 237 | `T_FA_DELIVERY_L` | T_FA_DELIVERY_L(资产调出单多语言表) | 4 | 1 | 0 | 1 |
| 238 | `T_FA_DEPRADJUSTDETAIL` | T_FA_DEPRADJUSTDETAIL(折旧调整明细分配表) | 9 | 1 | 0 | 1 |
| 239 | `T_FA_DEPRADJUSTENTRY_L` | T_FA_DEPRADJUSTENTRY_L(折旧调整明细多语言表) | 4 | 1 | 0 | 1 |
| 240 | `T_FA_DEPRMETHODENTRY_L` | T_FA_DEPRMETHODENTRY_L(折旧方法明细多语言表) | 7 | 1 | 0 | 1 |
| 241 | `T_FA_DEPRMETHODITEM_L` | T_FA_DEPRMETHODITEM_L(折旧方法元素多语言表) | 5 | 1 | 0 | 1 |
| 242 | `T_FA_DEPRMETHOD_L` | T_FA_DEPRMETHOD_L(折旧方法多语言表) | 7 | 1 | 0 | 1 |
| 243 | `T_FA_DEPRPOLICY_L` | T_FA_DEPRPOLICY_L(折旧政策多语言) | 5 | 1 | 0 | 1 |
| 244 | `T_FA_DEVICE_L` | T_FA_DEVICE_L(附属设备多语言) | 7 | 1 | 0 | 1 |
| 245 | `T_FA_DISENTRY2DETAIL` | T_FA_DISENTRY2DETAIL(资产处置单分录子表-实物) | 4 | 1 | 0 | 1 |
| 246 | `T_FA_DISENTRYDETAIL` | T_FA_DISENTRYDETAIL(资产处置单分录子表) | 29 | 1 | 0 | 1 |
| 247 | `T_FA_DISPOSAL_L` | T_FA_DISPOSAL_L(资产处置单多语言) | 4 | 1 | 0 | 1 |
| 248 | `T_FA_FINANCE` | T_FA_FINANCE(财务信息) | 36 | 1 | 0 | 1 |
| 249 | `T_FA_INVENTSCHEME_L` | T_FA_INVENTSCHEME_L(盘点方案多语言表) | 5 | 1 | 0 | 1 |
| 250 | `T_FA_INVOICE` | T_FA_INVOICE(卡片发票) | 15 | 1 | 0 | 1 |
| 251 | `T_FA_MAINTAINREC` | T_FA_MAINTAINREC(维修与保养) | 9 | 1 | 0 | 1 |
| 252 | `T_FA_PICKINGENTRY_L` | T_FA_PICKINGENTRY_L(资产领用单-单据体多语言) | 4 | 1 | 0 | 1 |
| 253 | `T_FA_POSITION_L` | T_FA_POSITION_L(资产位置多语言） | 6 | 1 | 0 | 1 |
| 254 | `T_FA_REQUISITIONENTRY_L` | T_FA_REQUISITIONENTRY_L(资产申请单分录多语言) | 6 | 1 | 0 | 1 |
| 255 | `T_FA_REQUISITION_L` | T_FA_REQUISITION_L(资产申请单多语言) | 4 | 1 | 0 | 1 |
| 256 | `T_FA_STATUSGROUP_L` | T_FA_STATUSGROUP_L(资产状态组多语言表) | 5 | 1 | 0 | 1 |
| 257 | `T_FA_STATUS_L` | T_FA_STATUS_L(资产状态多语言表) | 5 | 1 | 0 | 1 |
| 258 | `T_FA_WorkLoadEntity` | T_FA_WorkLoadEntity(工作量法单据体) | 10 | 1 | 0 | 1 |
| 259 | `T_FIN_DUECALMETHOD_L` | T_FIN_DUECALMETHOD_L(到期日确定方式多语言表) | 4 | 1 | 0 | 1 |
| 260 | `T_FIN_OTHERS_L` | T_FIN_OTHERS_L(其他多语言) | 5 | 1 | 0 | 1 |
| 261 | `T_GL_ADJUSTPERIOD_L` | T_GL_ADJUSTPERIOD_L(调整期间多语言) | 5 | 1 | 0 | 1 |
| 262 | `T_GL_AUTOTRANSFERENTRYITEM` | T_GL_AUTOTRANSFERENTRYITEM(自动转账核算维度) | 7 | 1 | 0 | 1 |
| 263 | `T_GL_AUTOTRANSFER_L` | T_GL_AUTOTRANSFER_L(自动转账多语言表) | 4 | 1 | 0 | 1 |
| 264 | `T_GL_MULTICOLUMNCY` | T_GL_MULTICOLUMNCY(多栏账查询方案多选币别) | 3 | 1 | 0 | 1 |
| 265 | `T_GL_MULTICOLUMNLEDGER_L` | T_GL_MULTICOLUMNLEDGER_L(多栏式明细账多语言) | 4 | 1 | 0 | 1 |
| 266 | `T_GL_MULTICOLUMN_L` | T_GL_MULTICOLUMN_L(多栏式明细账列选项多语言) | 4 | 1 | 0 | 1 |
| 267 | `T_GL_VOUCHERENTRY` | t_gl_voucherentry（凭证分录） | 27 | 1 | 0 | 1 |
| 268 | `T_GL_VOUCHERSUMMARYENTRY` | T_GL_VOUCHERSUMMARYENTRY(凭证汇总分录) | 12 | 1 | 0 | 1 |
| 269 | `T_IV_PURCHASEICENTRY_L` | T_IV_PURCHASEICENTRY_L(采购发票明细多语言) | 5 | 1 | 0 | 1 |
| 270 | `T_IV_PURCHASEICENTRY_LK` | T_IV_PURCHASEICENTRY_LK(采购发票单据流转) | 19 | 1 | 0 | 1 |
| 271 | `T_IV_PURCHASEICENTRY_O` | T_IV_PURCHASEICENTRY_O（采购发票明细其它信息） | 13 | 1 | 0 | 1 |
| 272 | `T_IV_PUREXPINVENTRY_LK` | T_IV_PUREXPINVENTRY_LK(采购费用发票单据流转) | 17 | 1 | 0 | 1 |
| 273 | `T_IV_SALESIBDMAP` | T_IV_SALESIBDMAP（销售发票引入引出-基础资料对应关系） | 6 | 1 | 0 | 1 |
| 274 | `T_IV_SALESICENTRY_L` | T_IV_SALESICENTRY_L(销售发票明细多语言) | 5 | 1 | 0 | 1 |
| 275 | `T_IV_SALESICENTRY_O` | T_IV_SALESICENTRY_O（销售发票明细其它信息） | 9 | 1 | 0 | 1 |
| 276 | `T_IV_SALESIEXPIMP_L` | T_IV_SALESIEXPIMP_L（销售发票引入引出多语言） | 5 | 1 | 0 | 1 |
| 277 | `T_IV_SALESIEXPTEMPDETAIL` | T_IV_SALESIEXPTEMPDETAIL（销售发票引出临时单据分录） | 25 | 1 | 0 | 1 |
| 278 | `T_IV_SALESIFIELDSMAP` | T_IV_SALESIFIELDSMAP（销售发票引入引出-字段映射关系分录） | 12 | 1 | 0 | 1 |
| 279 | `T_IV_SALESIFILEFIELDS` | T_IV_SALESIFILEFIELDS（销售发票引入引出-文本文件字段分录） | 11 | 1 | 0 | 1 |
| 280 | `T_IV_SALESIIMPTEMPDETAIL` | T_IV_SALESIIMPTEMPDETAIL（销售发票引入临时单据分录） | 12 | 1 | 0 | 1 |
| 281 | `t_AP_BillingMustMatchEntry` | t_AP_BillingMustMatchEntry(核销方案 严格匹配) | 5 | 1 | 0 | 1 |
| 282 | `t_AP_MustMatchEntry` | t_AP_MustMatchEntry(核销方案 严格匹配) | 5 | 1 | 0 | 1 |
| 283 | `t_AR_BillingMustMatchEntry` | t_AR_BillingMustMatchEntry(核销方案 严格匹配) | 5 | 1 | 0 | 1 |
| 284 | `t_AR_MustMatchEntry` | t_AR_MustMatchEntry(核销方案 严格匹配) | 5 | 1 | 0 | 1 |
| 285 | `t_AR_receivableCustomer` | t_AR_receivableCustomer(应收单客户) | 5 | 1 | 0 | 1 |
| 286 | `t_AR_receivableEntry_L` | t_AR_receivableEntry_L(应收单明细多语言) | 5 | 1 | 0 | 1 |
| 287 | `t_AR_receivableEntry_O` | t_AR_receivableEntry_O应收单明细其他信息 | 33 | 1 | 0 | 1 |
| 288 | `t_AR_receivableFIN` | t_AR_receivableFIN(应收单财务） | 13 | 1 | 0 | 1 |
| 289 | `t_AR_receivablePlan` | t_AR_receivablePlan(应收单表头付款计划） | 14 | 1 | 0 | 1 |
| 290 | `t_CN_InnerBankBalEntry` | t_CN_InnerBankBalEntry(内部账户余额表体） | 12 | 1 | 0 | 1 |
| 291 | `t_GL_VoucherModelEntry` | t_GL_VoucherModelEntry(模式凭证分录) | 16 | 1 | 0 | 1 |
| 292 | `T_AP_ADJUSTMENTEXCHANGE` | T_AP_ADJUSTMENTEXCHANGE(应付调汇单) | 19 | 0 | 0 | 0 |
| 293 | `T_AP_ADJUSTMENTEXCHANGEENTRY` | T_AP_ADJUSTMENTEXCHANGEENTRY(应付调汇单分录) | 17 | 0 | 0 | 0 |
| 294 | `T_AP_CLOSEPROFILE` | T_AP_CLOSEPROFILE(结账记录表) | 5 | 0 | 0 | 0 |
| 295 | `T_AP_CONTACTBAL` | T_AP_CONTACTBAL(应付余额表) | 32 | 0 | 0 | 0 |
| 296 | `T_AP_HOOKMATCHCONFIG` | T_AP_HOOKMATCHCONFIG(暂估手工冲销设置表头表) | 10 | 0 | 0 | 0 |
| 297 | `T_AP_HOOKMATCHCONFIGENTRY` | T_AP_HOOKMATCHCONFIGENTRY(暂估手工冲销设置表体表) | 6 | 0 | 0 | 0 |
| 298 | `T_AP_MATCHQUICKPARAMENTRY` | T_AP_MATCHQUICKPARAMENTRY(快速核销参数明细表) | 15 | 0 | 0 | 0 |
| 299 | `T_AP_MatchControl` | T_AP_MatchControl(核销控制表) | 8 | 0 | 0 | 0 |
| 300 | `T_AP_MatchProcess` | T_AP_MatchProcess（核销过程表） | 3 | 0 | 0 | 0 |
| 301 | `T_AP_OTHERPAYABLEENTRY_LK` | T_AP_OTHERPAYABLEENTRY_LK(其他应付单单据转换) | 11 | 0 | 0 | 0 |
| 302 | `T_AP_OTHERPAYABLERePay` | T_AP_OTHERPAYABLERePay(其他应付单关联付款单） | 10 | 0 | 0 | 0 |
| 303 | `T_AP_OTHERPAYABLE_LK` | T_AP_OTHERPAYABLE_LK(其他应付单单据转换) | 11 | 0 | 0 | 0 |
| 304 | `T_AP_OTHERPAYABLE_O` | T_AP_OTHERPAYABLE_O(其他应付单表头） | 6 | 0 | 0 | 0 |
| 305 | `T_AP_PAYABLEIEntryStock` | T_AP_PAYABLEIEntryStock(入库单号) | 3 | 0 | 0 | 0 |
| 306 | `T_AP_PAYABLEOUTSTOCK` | T_AP_PAYABLEOUTSTOCK(出库单号) | 3 | 0 | 0 | 0 |
| 307 | `T_AP_PAYABLERECINV` | T_AP_PAYABLERECINV(应付单收票信息) | 5 | 0 | 0 | 0 |
| 308 | `T_AP_PAYABLETOPAY_LK` | T_AP_PAYABLETOPAY_LK(应付付退款状态迁移图) | 28 | 0 | 0 | 0 |
| 309 | `T_AP_PAYBILLENTRY_O` | T_AP_PAYBILLENTRY_O(付款单明细) | 3 | 0 | 0 | 0 |
| 310 | `T_AP_PAYBILLPAYABLE` | T_AP_PAYBILLPAYABLE（付款单应付票据明细） | 6 | 0 | 0 | 0 |
| 311 | `T_AP_PAYBILLSRCENTRY_LK` | T_AP_PAYBILLSRCENTRY_LK(付款单单据转换) | 14 | 0 | 0 | 0 |
| 312 | `T_AP_PAYBILL_O` | T_AP_PAYBILL_O(付款单扩展表) | 2 | 0 | 0 | 0 |
| 313 | `T_AP_PURCHASEREFPAYABLE` | T_AP_PURCHASEREFPAYABLE(应付开票核销与生成应付单关系) | 8 | 0 | 0 | 0 |
| 314 | `T_AP_REFUNDBILLSRCENTRY_LK` | T_AP_REFUNDBILLSRCENTRY_LK(付款退款单单据流转) | 14 | 0 | 0 | 0 |
| 315 | `T_AP_REFUNDBILL_O` | T_AP_REFUNDBILL_O(付款退款单扩展表) | 3 | 0 | 0 | 0 |
| 316 | `T_AP_TIMINGMATCH` | T_AP_TIMINGMATCH（定时核销） | 7 | 0 | 0 | 0 |
| 317 | `T_AP_TIMINGMATCHSCHEME` | T_AP_TIMINGMATCHSCHEME（定时核销方案） | 4 | 0 | 0 | 0 |
| 318 | `T_AP_TheMatckBill` | T_AP_TheMatckBill（本次核销单据） | 15 | 0 | 0 | 0 |
| 319 | `T_AP_payableStatus_LK` | T_AP_payableStatus_LK(入库单-应付单状态图） | 21 | 0 | 0 | 0 |
| 320 | `T_AR_ADJUSTMENTEXCHANGE` | T_AR_ADJUSTMENTEXCHANGE(应收调汇单) | 19 | 0 | 0 | 0 |
| 321 | `T_AR_ADJUSTMENTEXCHANGEENTRY` | T_AR_ADJUSTMENTEXCHANGEENTRY(应收调汇单分录) | 17 | 0 | 0 | 0 |
| 322 | `T_AR_ARCloudBillAmt` | T_AR_ARCloudBillAmt(财务云应收应付数据表) | 16 | 0 | 0 | 0 |
| 323 | `T_AR_BillingMatchLogENTRY_T` | T_AR_BillingMatchLogENTRY_T(应收开票核销记录表体之二） | 8 | 0 | 0 | 0 |
| 324 | `T_AR_CLOUDCURRENCY` | T_AR_CLOUDCURRENCY(应收云管理币别多选表) | 3 | 0 | 0 | 0 |
| 325 | `T_AR_CLOUDSETTINGS` | T_AR_CLOUDSETTINGS(应收云管理设置) | 6 | 0 | 0 | 0 |
| 326 | `T_AR_CONTACTBAL` | T_AR_CONTACTBAL(应收余额表) | 30 | 0 | 0 | 0 |
| 327 | `T_AR_MatchMethodMess` | T_AR_MatchMethodMess（核销方式信息表） | 2 | 0 | 0 | 0 |
| 328 | `T_AR_MatchMethodMess_L` | T_AR_MatchMethodMess_L(核销方式信息多语言表) | 4 | 0 | 0 | 0 |
| 329 | `T_AR_OtherRecAble_LK` | T_AR_OtherRecAble_LK)(其他应收单单据转换) | 11 | 0 | 0 | 0 |
| 330 | `T_AR_OtherRecAble_O` | T_AR_OtherRecAble_O(其他应收单表头) | 4 | 0 | 0 | 0 |
| 331 | `T_AR_RECEIVABLEENTRY_LK` | T_AR_RECEIVABLEENTRY_LK(应收单明细关联表) | 27 | 0 | 0 | 0 |
| 332 | `T_AR_RECEIVABLETOIV_LK` | T_AR_RECEIVABLETOIV_LK(应收开票状态迁移图) | 23 | 0 | 0 | 0 |
| 333 | `T_AR_RECEIVABLETORECE_LK` | T_AR_RECEIVABLETORECE_LK(应收付退款状态迁移图) | 28 | 0 | 0 | 0 |
| 334 | `T_AR_RECEIVEBILLREC` | T_AR_RECEIVEBILLREC（收款单票据明细） | 6 | 0 | 0 | 0 |
| 335 | `T_AR_RECEIVEBILLSRCENTRY_LK` | T_AR_RECEIVEBILLSRCENTRY_LK(收款单源单明细关联表) | 14 | 0 | 0 | 0 |
| 336 | `T_AR_RECEIVEBILL_O` | T_AR_RECEIVEBILL_O（收款单扩展） | 2 | 0 | 0 | 0 |
| 337 | `T_AR_RECMacthLogEntry_T` | T_AR_RECMacthLogEntry_T(应收开票核销记录拓展） | 4 | 0 | 0 | 0 |
| 338 | `T_AR_REFUNDBILLSRCENTRY_LK` | T_AR_REFUNDBILLSRCENTRY_LK(收款退款单源单明细关联表) | 14 | 0 | 0 | 0 |
| 339 | `T_AR_REFUNDBILL_O` | T_AR_REFUNDBILL_O(收款退款单扩展) | 3 | 0 | 0 | 0 |
| 340 | `T_AR_SALEREFRECEIVABLE` | T_AR_SALEREFRECEIVABLE(应收开票核销与生成应收单关系) | 8 | 0 | 0 | 0 |
| 341 | `T_AR_SOCCOSTENTRY` | T_AR_SOCCOSTENTRY(应收单成本明细表) | 16 | 0 | 0 | 0 |
| 342 | `T_AR_SOURCEFORMABLE` | T_AR_SOURCEFORMABLE(上游单据列表-快速新增应收单) | 9 | 0 | 0 | 0 |
| 343 | `T_AR_TIMELYMATCH` | T_AR_TIMELYMATCH(定时核销表头) | 22 | 0 | 0 | 0 |
| 344 | `T_AR_TIMELYMATCHENTRY` | T_AR_TIMELYMATCHENTRY(定时核销表体) | 6 | 0 | 0 | 0 |
| 345 | `T_AR_TIMELYMATCHMSG` | T_AR_TIMELYMATCHMSG(定时核销结果信息表) | 6 | 0 | 0 | 0 |
| 346 | `T_AR_TIMELYMATCH_L` | T_AR_TIMELYMATCH_L(定时核销多语言表) | 5 | 0 | 0 | 0 |
| 347 | `T_CN_BANKCASHFLOW` | T_CN_BANKCASHFLOW（网银流水） | 14 | 0 | 0 | 0 |
| 348 | `T_CN_BANKTOACCOUNT_L` | T_CN_BANKTOACCOUNT_L (银行账号对应科目多语言表) | 3 | 0 | 0 | 0 |
| 349 | `T_CN_BILLPAYABLE` | T_CN_BILLPAYABLE（应付票据） | 49 | 0 | 0 | 0 |
| 350 | `T_CN_BILLRECEIVABLE_O` | T_CN_BILLRECEIVABLE_O（应收票据扩展表） | 13 | 0 | 0 | 0 |
| 351 | `T_CN_BILLREFUNDPAYENTRY` | T_CN_BILLREFUNDPAYENTRY(收款退款单应收票据背书) | 10 | 0 | 0 | 0 |
| 352 | `T_CN_BILLREFUNDRECENTRY` | T_CN_BILLREFUNDRECENTRY（付款退款单应收票据明细) | 6 | 0 | 0 | 0 |
| 353 | `T_CN_CURRENTFUNDLEFT` | T_CN_CURRENTFUNDLEFT（当前资金余额记录表） | 16 | 0 | 0 | 0 |
| 354 | `T_CN_ENTRYACCOUNT_L` | T_CN_ENTRYACCOUNT_L(登帐设置多语言表) | 3 | 0 | 0 | 0 |
| 355 | `T_CN_INNERACTINITENTRY_LK` | T_CN_INNERACTINITENTRY_LK（收付内部账户单据转换） | 9 | 0 | 0 | 0 |
| 356 | `T_CN_InnerBalForPayOrg` | T_CN_InnerBalForPayOrg(收付组织内部账户科目初始数据) | 6 | 0 | 0 | 0 |
| 357 | `T_CN_InnerBalForPayOrgEntry` | T_CN_InnerBalForPayOrgEntry(收付组织内部账户科目初始数据表体） | 12 | 0 | 0 | 0 |
| 358 | `T_CN_OpenApply_LK` | T_CN_OpenApply_LK(开户申请单关联表) | 9 | 0 | 0 | 0 |
| 359 | `T_CN_PAYAPPLY_O` | T_CN_PAYAPPLY_O(付款申请单扩展表) | 2 | 0 | 0 | 0 |
| 360 | `T_CN_PAYBILLREC` | T_CN_PAYBILLREC（付款单应收票据） | 10 | 0 | 0 | 0 |
| 361 | `T_CN_RECBANKSETTINGS` | T_CN_RECBANKSETTINGS（网银流水生成收款单参数设置） | 7 | 0 | 0 | 0 |
| 362 | `T_CN_RECEIVABLEREC` | T_CN_RECEIVABLEREC（收款单应收票据背书） | 10 | 0 | 0 | 0 |
| 363 | `T_CN_REFUNDBILLPAYABLEENTRY` | T_CN_REFUNDBILLPAYABLEENTRY（付款退款单应付票据退票) | 14 | 0 | 0 | 0 |
| 364 | `T_CN_REFUNDBILLPAYENTRY` | T_CN_REFUNDBILLPAYENTRY（收款退款单应付票据明细) | 6 | 0 | 0 | 0 |
| 365 | `T_CN_REFUNDBILLRECEIVENTRY` | T_CN_REFUNDBILLRECEIVENTRY（收款退款单应收票据退票) | 14 | 0 | 0 | 0 |
| 366 | `T_CN_REFUNDBILLRECENTRY` | T_CN_REFUNDBILLRECENTRY(付款退款单应收票据) | 10 | 0 | 0 | 0 |
| 367 | `T_CN_SetBankAcnt` | T_CN_SetBankAcnt(银行账号参数设置) | 2 | 0 | 0 | 0 |
| 368 | `T_ER_AccountClosed` | T_ER_AccountClosed(关账) | 4 | 0 | 0 | 0 |
| 369 | `T_ER_BILLTYPEIMAGE` | T_ER_BILLTYPEIMAGE(费用报销单据类型图标) | 7 | 0 | 0 | 0 |
| 370 | `T_ER_BILLTYPEIMAGE_L` | T_ER_BILLTYPEIMAGE_L(费用报销单据类型图标多语言表) | 4 | 0 | 0 | 0 |
| 371 | `T_ER_ExpenseReimbEntry_LK` | T_ER_ExpenseReimbEntry_LK | 11 | 0 | 0 | 0 |
| 372 | `T_ER_ExpenseRequest` | T_ER_ExpenseRequest(费用申请) | 57 | 0 | 0 | 0 |
| 373 | `T_ER_ExpenseRequestEntry` | T_ER_ExpenseRequestEntry(费用申请明细) | 31 | 0 | 0 | 0 |
| 374 | `T_ER_ExpenseRequestEntry_LK` | T_ER_ExpenseRequestEntry_LK | 11 | 0 | 0 | 0 |
| 375 | `T_ER_ExpenseTransfer` | T_ER_ExpenseTransfer(费用转移) | 34 | 0 | 0 | 0 |
| 376 | `T_ER_ExpenseTransferEntry` | T_ER_ExpenseTransferEntry(费用转移分录) | 18 | 0 | 0 | 0 |
| 377 | `T_ER_ExpenseTransferSource` | T_ER_ExpenseTransferSource(费用转移单源单) | 15 | 0 | 0 | 0 |
| 378 | `T_ER_ExpenseTransferSource_LK` | T_ER_ExpenseTransferSource_LK（费用转移下推关联表） | 11 | 0 | 0 | 0 |
| 379 | `T_ER_HISBORROW` | T_ER_HISBORROW（历史借款余额录入表头） | 17 | 0 | 0 | 0 |
| 380 | `T_ER_HISBORROWENTRY` | T_ER_HISBORROWENTRY（历史借款余额录入表体） | 23 | 0 | 0 | 0 |
| 381 | `T_ER_INVANDEXPMAPPING` | T_ER_INVANDEXPMAPPING(发票与费用项目对应设置) | 21 | 0 | 0 | 0 |
| 382 | `T_ER_INVANDEXPMAPPING_L` | T_ER_INVANDEXPMAPPING_L(发票与费用项目对应设置多语言) | 6 | 0 | 0 | 0 |
| 383 | `T_ER_INVTYPEMAPPING` | T_ER_INVTYPEMAPPING(发票类型映射) | 16 | 0 | 0 | 0 |
| 384 | `T_ER_INVTYPEMAPPING_L` | T_ER_INVTYPEMAPPING_L(发票类型映射多语言) | 5 | 0 | 0 | 0 |
| 385 | `T_ER_MBREIMBCFG` | T_ER_MBREIMBCFG(掌上报销自定义字段设置) | 9 | 0 | 0 | 0 |
| 386 | `T_ER_MBREIMBCFGENTRY` | T_ER_MBREIMBCFGENTRY(掌上报销自定义字段设置分录) | 8 | 0 | 0 | 0 |
| 387 | `T_ER_MBREIMBCFGV3ENTRY` | T_ER_MBREIMBCFGV3ENTRY(新版掌上报销自定义字段设置分录) | 5 | 0 | 0 | 0 |
| 388 | `T_ER_MBREIMBCFG_L` | T_ER_MBREIMBCFG_L(掌上报销自定义字段设置多语言) | 5 | 0 | 0 | 0 |
| 389 | `T_ER_MatchAdjust` | T_ER_MatchAdjust | 10 | 0 | 0 | 0 |
| 390 | `T_ER_MatchAdjustEntry` | T_ER_MatchAdjustEntry | 28 | 0 | 0 | 0 |
| 391 | `T_ER_MatchLog` | T_ER_MatchLog | 13 | 0 | 0 | 0 |
| 392 | `T_ER_MatchLogEntry` | T_ER_MatchLogEntry | 41 | 0 | 0 | 0 |
| 393 | `T_ER_MatchScheme` | T_ER_MatchScheme(核销方案) | 15 | 0 | 0 | 0 |
| 394 | `T_ER_MatchSchemeEntry` | T_ER_MatchSchemeEntry | 6 | 0 | 0 | 0 |
| 395 | `T_ER_MatchSchemeField` | T_ER_MatchSchemeField | 5 | 0 | 0 | 0 |
| 396 | `T_ER_MatchScheme_L` | T_ER_MatchScheme_L | 5 | 0 | 0 | 0 |
| 397 | `T_ER_MatchUpdate` | T_ER_MatchUpdate | 7 | 0 | 0 | 0 |
| 398 | `T_ER_MobileMenu` | T_ER_MobileMenu（移动报销菜单） | 12 | 0 | 0 | 0 |
| 399 | `T_ER_MobileMenuEntry` | T_ER_MobileMenuEntry（移动报销菜单） | 4 | 0 | 0 | 0 |
| 400 | `T_ER_MobileMenu_L` | T_ER_MobileMenu_L | 5 | 0 | 0 | 0 |
| 401 | `T_ER_RECINVENTRY` | T_ER_RECINVENTRY(费用报销收票信息) | 5 | 0 | 0 | 0 |
| 402 | `T_ER_StartSystemDate` | T_ER_StartSystemDate(系统启用日期) | 6 | 0 | 0 | 0 |
| 403 | `T_ER_TRAVELTYPE` | T_ER_TRAVELTYPE(差旅费类型) | 18 | 0 | 0 | 0 |
| 404 | `T_ER_TRAVELTYPE_L` | T_ER_TRAVELTYPE_L(差旅费类型多语言) | 5 | 0 | 0 | 0 |
| 405 | `T_FA_BALANCE` | T_FA_BALANCE(固定资产余额表) | 38 | 0 | 0 | 0 |
| 406 | `T_FA_CARDDETAIL_LK` | T_FA_CARDDETAIL_LK(资产卡片关联表) | 11 | 0 | 0 | 0 |
| 407 | `T_FA_CARDVCHINFO` | T_FA_CARDVCHINFO(资产卡片凭证信息) | 14 | 0 | 0 | 0 |
| 408 | `T_FA_CHANGEENTRY` | T_FA_CHANGEENTRY(资产变更分录表) | 5 | 0 | 0 | 0 |
| 409 | `T_FA_CHANGEOBJ_L` | T_FA_CHANGEOBJ_L(资产变更单_实物信息多语言) | 9 | 0 | 0 | 0 |
| 410 | `T_FA_CHANGEREC` | T_FA_CHANGEREC(资产变更记录) | 10 | 0 | 0 | 0 |
| 411 | `T_FA_CHANGEREC_L` | T_FA_CHANGEREC_L(变更记录多语言) | 6 | 0 | 0 | 0 |
| 412 | `T_FA_CHANGEVCHINFO` | T_FA_CHANGEVCHINFO（资产处置凭证资料） | 24 | 0 | 0 | 0 |
| 413 | `T_FA_CLOSEDATE` | T_FA_CLOSEDATE(结账日期记录表) | 5 | 0 | 0 | 0 |
| 414 | `T_FA_CODERULE` | T_FA_CODERULE(卡片编码规则) | 3 | 0 | 0 | 0 |
| 415 | `T_FA_COUNTINGRPTENTRY_LK` | T_FA_COUNTINGRPTENTRY_LK(资产盘点表关联表) | 9 | 0 | 0 | 0 |
| 416 | `T_FA_COUNTINGSHEETENTRY_LK` | T_FA_COUNTINGSHEETENTRY_LK(盘盈盘亏单关联表) | 9 | 0 | 0 | 0 |
| 417 | `T_FA_DELIVERYASSET_LK` | T_FA_DELIVERYASSET_LK(资产调出单关联表) | 9 | 0 | 0 | 0 |
| 418 | `T_FA_DEPREXCEPTION` | T_FA_DEPREXCEPTION(折旧异常记录) | 12 | 0 | 0 | 0 |
| 419 | `T_FA_DISPOSALENTRY_LK` | T_FA_DISPOSALENTRY_LK(资产处置单关联表) | 9 | 0 | 0 | 0 |
| 420 | `T_FA_DISPOSALVCH` | T_FA_DISPOSALVCH（资产处理凭证资料表） | 25 | 0 | 0 | 0 |
| 421 | `T_FA_INVENTOWNERORG` | T_FA_INVENTOWNERORG（盘点方案货主组织多选基础资料） | 3 | 0 | 0 | 0 |
| 422 | `T_FA_INVOICE_L` | T_FA_INVOICE_L(卡片发票多语言) | 4 | 0 | 0 | 0 |
| 423 | `T_FA_MAINID` | T_FA_MAINID(种子表主表) | 1 | 0 | 0 | 0 |
| 424 | `T_FA_MERGESPLIT` | T_FA_MERGESPLIT(拆分合并记录) | 10 | 0 | 0 | 0 |
| 425 | `T_FA_PICKINGENTRY_LK` | T_FA_PICKINGENTRY_LK(资产领用单关联表) | 9 | 0 | 0 | 0 |
| 426 | `T_FA_RELATION` | T_FA_RELATION(卡片货主政策对应表) | 4 | 0 | 0 | 0 |
| 427 | `T_FA_REQUISITIONENTRY_LK` | T_FA_REQUISITIONENTRY_LK(资产申请单关联表) | 9 | 0 | 0 | 0 |
| 428 | `T_FIN_DATACOLLECTPARAM` | T_FIN_DATACOLLECTPARAM（财务数据收集参数配置） | 6 | 0 | 0 | 0 |
| 429 | `T_FIN_ROBOTPARA` | T_FIN_ROBOTPARA(财务机器人过程信息记录表) | 4 | 0 | 0 | 0 |
| 430 | `T_FIN_SCHEDULEINFO` | T_FIN_SCHEDULEINFO（财务后台服务信息表） | 11 | 0 | 0 | 0 |
| 431 | `T_GFS_CloseFASetEntry` | T_GFS_CloseFASetEntry(结账流程设置固定资产单据体) | 9 | 0 | 0 | 0 |
| 432 | `T_GL_ACCOUNTBOOKCLOSEDATE` | T_GL_ACCOUNTBOOKCLOSEDATE（结账日期） | 5 | 0 | 0 | 0 |
| 433 | `T_GL_ACCTAGEBALANCE` | T_GL_ACCTAGEBALANCE(期初账龄余额表) | 12 | 0 | 0 | 0 |
| 434 | `T_GL_ADDEDTAXBILL` | T_GL_ADDEDTAXBILL(增值税发票单据) | 23 | 0 | 0 | 0 |
| 435 | `T_GL_ADDEDTAXBILLENTITY` | T_GL_ADDEDTAXBILLENTITY(增值税发票单据单据体) | 11 | 0 | 0 | 0 |
| 436 | `T_GL_ADDEDTAXOCR` | T_GL_ADDEDTAXOCR(增值税发票识别) | 30 | 0 | 0 | 0 |
| 437 | `T_GL_ADDEDTAXOCRENTITY` | T_GL_ADDEDTAXOCRENTITY(增值税发票识别单据体) | 10 | 0 | 0 | 0 |
| 438 | `T_GL_ALLOCATEEXCHANGE` | T_GL_ALLOCATEEXCHANGE（调汇记录表） | 9 | 0 | 0 | 0 |
| 439 | `T_GL_AmortizationScheme` | T_GL_AmortizationScheme（摊销、预提模板） | 16 | 0 | 0 | 0 |
| 440 | `T_GL_BALANCE` | T_GL_BALANCE（科目余额表） | 20 | 0 | 0 | 0 |
| 441 | `T_GL_BALANCEADJUST` | T_GL_BALANCEADJUST（调整期科目余额表） | 20 | 0 | 0 | 0 |
| 442 | `T_GL_BALANCEPROFIT` | T_GL_BALANCEPROFIT（损益表） | 11 | 0 | 0 | 0 |
| 443 | `T_GL_BALANCEQTY` | T_GL_BALANCEQTY（科目数量余额表） | 20 | 0 | 0 | 0 |
| 444 | `T_GL_BALANCEQTYADJUST` | T_GL_BALANCEQTYADJUST（调整期科目数量余额表） | 20 | 0 | 0 | 0 |
| 445 | `T_GL_BILLOCRTEMPLATE` | T_GL_BILLOCRTEMPLATE(扫描识别模板) | 19 | 0 | 0 | 0 |
| 446 | `T_GL_BILLOCRTEMPLATE_L` | T_GL_BILLOCRTEMPLATE_L(扫描识别模板多语言) | 5 | 0 | 0 | 0 |
| 447 | `T_GL_BILLREFBIZTYPE` | T_GL_BillRefBizType（应收应付单据和业务类型关系表） | 3 | 0 | 0 | 0 |
| 448 | `T_GL_CASHFLOW` | t_gl_CashFlow(现金流量项目) | 22 | 0 | 0 | 0 |
| 449 | `T_GL_CASHFLOWBAL` | T_GL_CASHFLOWBAL(现金流量表) | 10 | 0 | 0 | 0 |
| 450 | `T_GL_CASHFLOWITEMTABLE` | T_GL_CASHFLOWITEMTABLE(现金流量项目表) | 9 | 0 | 0 | 0 |
| 451 | `T_GL_CASHFLOWITEMTABLE_L` | T_GL_CASHFLOWITEMTABLE_L(现金流量项目表_多语言) | 5 | 0 | 0 | 0 |
| 452 | `T_GL_CASHFLOW_L` | t_gl_CashFlow_l(现金流量项目多语言) | 5 | 0 | 0 | 0 |
| 453 | `T_GL_CASHFLOW_TVRELATION` | T_GL_CASHFLOW_TVRELATION(现金流量树关系) | 3 | 0 | 0 | 0 |
| 454 | `T_GL_CFWEBAPI` | T_GL_CFWEBAPI（现金流量WEBAPI） | 2 | 0 | 0 | 0 |
| 455 | `T_GL_CFWEBAPIENTRY` | T_GL_CFWEBAPIENTRY（现金流量WEBAPI分录表） | 7 | 0 | 0 | 0 |
| 456 | `T_GL_CHECKSCHEME` | T_GL_CHECKSCHEME(对账方案) | 17 | 0 | 0 | 0 |
| 457 | `T_GL_CHECKSCHEMEBOOK` | T_GL_CHECKSCHEMEBOOK(对账方案-适用账簿) | 3 | 0 | 0 | 0 |
| 458 | `T_GL_CHECKSCHEMEENTRY` | T_GL_CHECKSCHEMEENTRY(对账方案分录) | 16 | 0 | 0 | 0 |
| 459 | `T_GL_CHECKSCHEMEENTRY_L` | T_GL_CHECKSCHEMEENTRY_L(对账方案分录多语言表) | 5 | 0 | 0 | 0 |
| 460 | `T_GL_CHECKSCHEME_L` | T_GL_CHECKSCHEME_L(对账方案多语言) | 5 | 0 | 0 | 0 |
| 461 | `T_GL_CUSTCHECKSCHDETAIL` | T_GL_CUSTCHECKSCHDETAIL(自定义对账方案明细) | 14 | 0 | 0 | 0 |
| 462 | `T_GL_CUSTCHECKSCHDETAIL_L` | T_GL_CUSTCHECKSCHDETAIL_L(自定义对账方案明细多语言) | 4 | 0 | 0 | 0 |
| 463 | `T_GL_CUSTCHECKSCHENTRY` | T_GL_CUSTCHECKSCHENTRY(自定义对账方案分录) | 3 | 0 | 0 | 0 |
| 464 | `T_GL_CUSTCHECKSCHENTRY_FLEX` | T_GL_CUSTCHECKSCHENTRY_FLEX(自定义对账方案分录_核算维度) | 3 | 0 | 0 | 0 |
| 465 | `T_GL_CUSTCHECKSCH_ACCT` | T_GL_CUSTCHECKSCH_ACCT(自定义对账方案_科目) | 3 | 0 | 0 | 0 |
| 466 | `T_GL_CUSTCHECKSCH_BOOK` | T_GL_CUSTCHECKSCH_BOOK(自定义对账方案_适用账簿) | 3 | 0 | 0 | 0 |
| 467 | `T_GL_CUSTOMCHECKSCHEME` | T_GL_CUSTOMCHECKSCHEME(自定义对账方案) | 16 | 0 | 0 | 0 |
| 468 | `T_GL_CUSTOMCHECKSCHEME_L` | T_GL_CUSTOMCHECKSCHEME_L(自定义对账方案多语言) | 4 | 0 | 0 | 0 |
| 469 | `T_GL_DEPOSITLOG` | T_GL_DEPOSITLOG(转存日志) | 6 | 0 | 0 | 0 |
| 470 | `T_GL_DEPOSITLOGENTITY` | T_GL_DEPOSITLOGENTITY(转存日志分录) | 6 | 0 | 0 | 0 |
| 471 | `T_GL_DEPOSITRECORD` | T_GL_DEPOSITRECORD（凭证转存信息） | 3 | 0 | 0 | 0 |
| 472 | `T_GL_DEPOSITSCHEME` | T_GL_DEPOSITSCHEME（凭证转存方案表） | 25 | 0 | 0 | 0 |
| 473 | `T_GL_DEPOSITSCHEME_L` | T_GL_DEPOSITSCHEME_L（凭证转存方案多语言表） | 5 | 0 | 0 | 0 |
| 474 | `T_GL_EXCHANGEFLEXIENTRY` | T_GL_EXCHANGEFLEXIENTRY（期末调汇核算维度分录表） | 4 | 0 | 0 | 0 |
| 475 | `T_GL_EXPLANATION` | t_gl_Explanation(摘要库) | 17 | 0 | 0 | 0 |
| 476 | `T_GL_EXPLANATIONTYPE` | t_gl_ExplanationType(摘要类别) | 15 | 0 | 0 | 0 |
| 477 | `T_GL_EXPLANATIONTYPE_L` | t_gl_ExplanationType_l(摘要类别多语言) | 5 | 0 | 0 | 0 |
| 478 | `T_GL_EXPLANATION_L` | t_gl_Explanation_l(摘要库多语言) | 5 | 0 | 0 | 0 |
| 479 | `T_GL_ExchangeScheme` | T_GL_ExchangeScheme（期末调汇方案） | 32 | 0 | 0 | 0 |
| 480 | `T_GL_ExchangeSchemeEntry` | T_GL_ExchangeSchemeEntry（期末调汇方案分录） | 5 | 0 | 0 | 0 |
| 481 | `T_GL_ExchangeScheme_L` | T_GL_ExchangeScheme_L（期末调汇方案多语言） | 6 | 0 | 0 | 0 |
| 482 | `T_GL_FLeftEntity` | T_GL_FLeftEntity（T型账借方单据体） | 10 | 0 | 0 | 0 |
| 483 | `T_GL_FRightEntity` | T_GL_FRightEntity（T型账贷方单据体) | 10 | 0 | 0 | 0 |
| 484 | `T_GL_IMPORTCASHFLOW` | T_GL_IMPORTCASHFLOW（现金流量引入） | 8 | 0 | 0 | 0 |
| 485 | `T_GL_INDIRECADJUST` | T_GL_INDIRECADJUST（附表项目调整表） | 6 | 0 | 0 | 0 |
| 486 | `T_GL_INDIRECADJUSTENTRY` | T_GL_INDIRECADJUSTENTRY（附表项目调整单据体） | 13 | 0 | 0 | 0 |
| 487 | `T_GL_INITCASHFLOW` | T_GL_INITCASHFLOW（现金流量项目初始余额） | 8 | 0 | 0 | 0 |
| 488 | `T_GL_MultiBookMergeScheme` | T_GL_MultiBookMergeScheme(多账簿合并方案表) | 18 | 0 | 0 | 0 |
| 489 | `T_GL_MultiBookMergeScheme_L` | T_GL_MultiBookMergeScheme_L(多账簿合并方案多语言表) | 5 | 0 | 0 | 0 |
| 490 | `T_GL_NetControl` | T_GL_NetControl(智能会计平台网控) | 13 | 0 | 0 | 0 |
| 491 | `T_GL_OCRBILLBASE` | T_GL_OCRBILLBASE(扫描生成单据基础) | 13 | 0 | 0 | 0 |
| 492 | `T_GL_OCRRESULTBASE` | T_GL_OCRRESULTBASE(扫描识别基础) | 13 | 0 | 0 | 0 |
| 493 | `T_GL_OCRVALUEHISTORY` | T_GL_OCRVALUEHISTORY(识别结果修改历史记录) | 6 | 0 | 0 | 0 |
| 494 | `T_GL_Option` | T_GL_Option(页面选项设置) | 2 | 0 | 0 | 0 |
| 495 | `T_GL_PLScheme` | T_GL_PLScheme（结转损益方案） | 30 | 0 | 0 | 0 |
| 496 | `T_GL_PLSchemeEntry` | T_GL_PLSchemeEntry（结转损益方案分录表） | 6 | 0 | 0 | 0 |
| 497 | `T_GL_PLScheme_L` | T_GL_PLScheme_L（结转损益方案多语言） | 6 | 0 | 0 | 0 |
| 498 | `T_GL_SCANNERSIGN` | T_GL_SCANNERSIGN(扫描仪注册登记) | 10 | 0 | 0 | 0 |
| 499 | `T_GL_SCANNERSIGN_L` | T_GL_SCANNERSIGN_L(扫描仪注册登记多语言) | 4 | 0 | 0 | 0 |
| 500 | `T_GL_SCHEMENODERELATIONSHIPS_L` | T_GL_SCHEMENODERELATIONSHIPS_L(节点隶属关系多语言表) | 4 | 0 | 0 | 0 |
| 501 | `T_GL_SCHEMEVCH` | T_GL_SCHEMEVCH（方案联查凭证） | 4 | 0 | 0 | 0 |
| 502 | `T_GL_SchemeNodeRelationShips` | T_GL_SchemeNodeRelationShips(节点隶属关系表) | 7 | 0 | 0 | 0 |
| 503 | `T_GL_SplitVoucher` | T_GL_SplitVoucher(凭证拆分表) | 27 | 0 | 0 | 0 |
| 504 | `T_GL_TAXITEM` | T_GL_TAXITEM(货物或应税劳务或服务) | 8 | 0 | 0 | 0 |
| 505 | `T_GL_TAXITEM_L` | T_GL_TAXITEM_L(货物或应税劳务或服务多语言) | 5 | 0 | 0 | 0 |
| 506 | `T_GL_TAccount` | T_GL_TAccount（T型账） | 6 | 0 | 0 | 0 |
| 507 | `T_GL_VIRTULACCOUNTBOOK` | T_GL_VIRTULACCOUNTBOOK(虚拟账簿信息表) | 13 | 0 | 0 | 0 |
| 508 | `T_GL_VIRTULACCOUNTBOOK_L` | T_GL_VIRTULACCOUNTBOOK_L(虚拟账簿信息多语言表) | 5 | 0 | 0 | 0 |
| 509 | `T_GL_VOUCHERLOG` | T_GL_VOUCHERLOG(凭证日志表) | 9 | 0 | 0 | 0 |
| 510 | `T_GL_VchAutoBuildSchEntry` | T_GL_VchAutoBuildSchEntry(凭证自动生成方案分录子表) | 12 | 0 | 0 | 0 |
| 511 | `T_GL_VoucherArrangeLog` | T_GL_VoucherArrangeLog(凭证整理日志表) | 6 | 0 | 0 | 0 |
| 512 | `T_GL_VoucherModelBookID` | T_GL_VoucherModelBookID（模式凭证-多选账簿） | 3 | 0 | 0 | 0 |
| 513 | `T_GL_VoucherModelType` | T_GL_VoucherModelType(模式凭证类别) | 8 | 0 | 0 | 0 |
| 514 | `T_GL_VoucherModelType_L` | T_GL_VoucherModelType_L(模式凭证类别) | 5 | 0 | 0 | 0 |
| 515 | `T_GL_VoucherModel_L` | T_GL_VoucherModel_L(模式凭证多语言) | 5 | 0 | 0 | 0 |
| 516 | `T_GL_YHHDFK` | T_GL_YHHDFK(银行回单付款) | 27 | 0 | 0 | 0 |
| 517 | `T_GL_YHHDSK` | T_GL_YHHDSK(银行回单收款) | 25 | 0 | 0 | 0 |
| 518 | `T_HS_ACCTGRANGE` | T_HS_ACCTGRANGE（核算范围） | 19 | 0 | 0 | 0 |
| 519 | `T_HS_ACCTGRANGEENTRY` | T_HS_ACCTGRANGEENTRY（核算范围明细） | 7 | 0 | 0 | 0 |
| 520 | `T_HS_ACCTGRANGE_L` | T_HS_ACCTGRANGE_L（核算范围多语言表） | 5 | 0 | 0 | 0 |
| 521 | `T_HS_APPPLUGIN` | T_HS_APPPLUGIN（存货核算服务端配置单） | 10 | 0 | 0 | 0 |
| 522 | `T_HS_APPPLUGINENTRY` | T_HS_APPPLUGINENTRY（存货核算服务端配置单表体） | 5 | 0 | 0 | 0 |
| 523 | `T_HS_APPPLUGIN_L` | T_HS_APPPLUGIN_L（存货核算服务端配置单多语言） | 5 | 0 | 0 | 0 |
| 524 | `T_HS_AcctgProcess` | T_HS_AcctgProcess(存货核算过程表) | 8 | 0 | 0 | 0 |
| 525 | `T_HS_AcctgProcessEntry` | T_HS_AcctgProcessEntry(存货核算过程明细表) | 11 | 0 | 0 | 0 |
| 526 | `T_HS_AcctgProcessEntry_H` | T_HS_AcctgProcessEntry_H(存货核算过程明细历史表) | 11 | 0 | 0 | 0 |
| 527 | `T_HS_AcctgProcess_H` | T_HS_AcctgProcess_H(存货核算过程历史表) | 8 | 0 | 0 | 0 |
| 528 | `T_HS_AdjustExpenseEntry` | T_HS_AdjustExpenseEntry(成本调整单费用项目) | 5 | 0 | 0 | 0 |
| 529 | `T_HS_AdjustmentBill` | T_HS_AdjustmentBill(成本调整单) | 26 | 0 | 0 | 0 |
| 530 | `T_HS_AdjustmentBillEntry` | T_HS_AdjustmentBillEntry(成本调整单明细) | 47 | 0 | 0 | 0 |
| 531 | `T_HS_AdjustmentBill_L` | T_HS_AdjustmentBill_L(调整单多语言) | 4 | 0 | 0 | 0 |
| 532 | `T_HS_BATCHESTIMATE` | T_HS_BATCHESTIMATE（零成本批量暂估） | 12 | 0 | 0 | 0 |
| 533 | `T_HS_BATCHESTIMATEENTRY` | T_HS_BATCHESTIMATEENTRY（零成本批量维护表体） | 5 | 0 | 0 | 0 |
| 534 | `T_HS_BATCHESTIMATEEXPENSES` | T_HS_BATCHESTIMATEEXPENSES(零成本批量维护费用项目) | 5 | 0 | 0 | 0 |
| 535 | `T_HS_BATCHESTIMATE_L` | T_HS_BATCHESTIMATE_L（零成本批量暂估多语言表） | 5 | 0 | 0 | 0 |
| 536 | `T_HS_Balance` | T_HS_Balance（存货期初余额表） | 17 | 0 | 0 | 0 |
| 537 | `T_HS_BalanceEntry` | T_HS_BalanceEntry(存货期初余额明细表) | 9 | 0 | 0 | 0 |
| 538 | `T_HS_BalanceEntry_H` | T_HS_BalanceEntry_H(存货期初余额明细表历史表) | 9 | 0 | 0 | 0 |
| 539 | `T_HS_BalanceExp` | T_HS_BalanceExp(存货期初费用表) | 12 | 0 | 0 | 0 |
| 540 | `T_HS_BalanceExpEntry` | T_HS_BalanceExpEntry(库存维度期初费用明细表) | 8 | 0 | 0 | 0 |
| 541 | `T_HS_BalanceExpEntry_H` | T_HS_BalanceExpEntry_H(库存维度期初费用明细表历史表) | 8 | 0 | 0 | 0 |
| 542 | `T_HS_BalanceExp_H` | T_HS_BalanceExp_H(存货期初费用历史表) | 12 | 0 | 0 | 0 |
| 543 | `T_HS_Balance_H` | T_HS_Balance_H（存货期初余额历史表） | 17 | 0 | 0 | 0 |
| 544 | `T_HS_CALDIMENSIONS` | T_HS_CALDIMENSIONS（存货核算计算维度表） | 5 | 0 | 0 | 0 |
| 545 | `T_HS_CHECKOUTPROCESS` | T_HS_CHECKOUTPROCESS（存货期末结账进度表） | 8 | 0 | 0 | 0 |
| 546 | `T_HS_COSTEXPITEMREL` | T_HS_COSTEXPITEMREL(要素费用成本项目关系表) | 3 | 0 | 0 | 0 |
| 547 | `T_HS_COSTEXPITEMRELENTRY` | T_HS_COSTEXPITEMRELENTRY(要素费用成本项目关系表表体) | 7 | 0 | 0 | 0 |
| 548 | `T_HS_COSTEXPITEMRELENTRYEXP` | T_HS_COSTEXPITEMRELENTRYEXP(要素费用成本项目关系表表体费用要素明细) | 3 | 0 | 0 | 0 |
| 549 | `T_HS_COSTEXPITEMRELENTRYWRK` | T_HS_COSTEXPITEMRELENTRYWRK(要素费用成本项目关系表表体作业活动明细) | 3 | 0 | 0 | 0 |
| 550 | `T_HS_COSTITEM` | T_HS_COSTITEM(成本项目) | 14 | 0 | 0 | 0 |
| 551 | `T_HS_COSTITEM_L` | T_HS_COSTITEM_L(成本项目多语言) | 5 | 0 | 0 | 0 |
| 552 | `T_HS_Expenses` | T_HS_Expenses(费用表) | 8 | 0 | 0 | 0 |
| 553 | `T_HS_ExpensesProcess` | T_HS_ExpensesProcess(费用计算过程表) | 12 | 0 | 0 | 0 |
| 554 | `T_HS_ExpensesProcess_H` | T_HS_ExpensesProcess_H(费用计算过程表历史表) | 12 | 0 | 0 | 0 |
| 555 | `T_HS_Expenses_H` | T_HS_Expenses_H(费用历史表) | 8 | 0 | 0 | 0 |
| 556 | `T_HS_Expenses_LK` | T_HS_Expenses_LK(费用表) | 6 | 0 | 0 | 0 |
| 557 | `T_HS_INITCALCULATE` | T_HS_INITCALCULATE(初始核算体系表头) | 9 | 0 | 0 | 0 |
| 558 | `T_HS_INITCALCULATEENTRY` | T_HS_INITCALCULATEENTRY(初始核算数据维护明细表) | 41 | 0 | 0 | 0 |
| 559 | `T_HS_INITEXPENSEDETAIL` | T_HS_INITEXPENSEDETAIL(初始核算数据费用项目金额明细表) | 7 | 0 | 0 | 0 |
| 560 | `T_HS_INSTOCKHOOK` | T_HS_INSTOCKHOOK（入库暂估表） | 10 | 0 | 0 | 0 |
| 561 | `T_HS_INSTOCKHOOKENTRY` | T_HS_INSTOCKHOOKENTRY（入库暂估表体） | 9 | 0 | 0 | 0 |
| 562 | `T_HS_InivBalance` | T_HS_InivBalance(即时库存期初余额表) | 17 | 0 | 0 | 0 |
| 563 | `T_HS_InivBalanceEntry` | T_HS_InivBalanceEntry(库存维度期初明细) | 9 | 0 | 0 | 0 |
| 564 | `T_HS_InivBalanceEntry_H` | T_HS_InivBalanceEntry_H(库存维度期初明细历史表) | 9 | 0 | 0 | 0 |
| 565 | `T_HS_InivBalanceExp` | T_HS_InivBalanceExp(即时库存期初费用表) | 12 | 0 | 0 | 0 |
| 566 | `T_HS_InivBalanceExpEntry` | T_HS_InivBalanceExpEntry(库存维度期初费用明细表) | 8 | 0 | 0 | 0 |
| 567 | `T_HS_InivBalanceExpEntry_H` | T_HS_InivBalanceExpEntry_H(库存维度期初费用明细表历史表) | 8 | 0 | 0 | 0 |
| 568 | `T_HS_InivBalanceExp_H` | T_HS_InivBalanceExp_H(即时库存期初费用历史表) | 12 | 0 | 0 | 0 |
| 569 | `T_HS_InivBalance_H` | T_HS_InivBalance_H(即时库存期初余额历史表) | 17 | 0 | 0 | 0 |
| 570 | `T_HS_InivStockDimension` | T_HS_InivStockDimension(库存属性维度) | 15 | 0 | 0 | 0 |
| 571 | `T_HS_OUTACCTG` | T_HS_OUTACCTG（出库核算表） | 15 | 0 | 0 | 0 |
| 572 | `T_HS_OUTACCTGCHECK` | T_HS_OUTACCTGCHECK(出库核算检查结果表) | 16 | 0 | 0 | 0 |
| 573 | `T_HS_OUTACCTGCHECKENTRY` | T_HS_OUTACCTGCHECKENTRY(出库核算检查结果明细表) | 12 | 0 | 0 | 0 |
| 574 | `T_HS_OUTSTOCKACCTGDATA` | T_HS_OUTSTOCKACCTGDATA(出入库数据缓存表) | 55 | 0 | 0 | 0 |
| 575 | `T_HS_OtherCalAlloc` | T_HS_OtherCalAlloc（其他存货核算分配权重结果表） | 13 | 0 | 0 | 0 |
| 576 | `T_HS_OutInStockSeq` | T_HS_OutInStockSeq(出入库序列表) | 53 | 0 | 0 | 0 |
| 577 | `T_HS_OutInStockSeq_H` | T_HS_OutInStockSeq_H(出入库序列历史表) | 53 | 0 | 0 | 0 |
| 578 | `T_HS_OutInStockSeq_LK` | T_HS_OutInStockSeq_LK(出入库序列表) | 12 | 0 | 0 | 0 |
| 579 | `T_HS_OutStockIndex` | T_HS_OutStockIndex（出入库序列设置） | 5 | 0 | 0 | 0 |
| 580 | `T_HS_OutStockIndexEntry` | T_HS_OutStockIndexEntry(出入库序列配置) | 78 | 0 | 0 | 0 |
| 581 | `T_HS_PATCHECKITEM` | T_HS_PATCHECKITEM（巡检检查项） | 10 | 0 | 0 | 0 |
| 582 | `T_HS_PATCHECKITEM_L` | T_HS_PATCHECKITEM_L（巡检检查项多语言） | 5 | 0 | 0 | 0 |
| 583 | `T_HS_PATCHECKRESULT` | T_HS_PATCHECKRESULT(巡检结果) | 5 | 0 | 0 | 0 |
| 584 | `T_HS_PATCHECKRESULTENTRY` | T_HS_PATCHECKRESULTENTRY(巡检结果表体) | 10 | 0 | 0 | 0 |
| 585 | `T_HS_PATCHECKRESULTHEAD` | T_HS_PATCHECKRESULTHEAD(巡检结果表头) | 5 | 0 | 0 | 0 |
| 586 | `T_HS_PATROLEMAILSETING` | T_HS_PATROLEMAILSETING(巡检发邮件配置) | 11 | 0 | 0 | 0 |
| 587 | `T_HS_PURCHASECOSTDETAIL` | T_HS_PURCHASECOSTDETAIL(采购费用明细表) | 12 | 0 | 0 | 0 |
| 588 | `T_HS_PURHOOKLOG` | T_HS_PURHOOKLOG（采购钩稽日志表） | 8 | 0 | 0 | 0 |
| 589 | `T_HS_PURHOOKLOGDETAIL` | T_HS_PURHOOKLOGDETAIL（钩稽日志费用项目明细） | 7 | 0 | 0 | 0 |
| 590 | `T_HS_PURHOOKLOGENTRY` | T_HS_PURHOOKLOGENTRY（采购钩稽日志表体） | 34 | 0 | 0 | 0 |
| 591 | `T_HS_PURHOOKLOGENTRY_C` | T_HS_PURHOOKLOGENTRY_C（采购钩稽日志表体多核算体系） | 34 | 0 | 0 | 0 |
| 592 | `T_HS_ResidualvalueSet` | T_HS_ResidualvalueSet(退料残值设置) | 6 | 0 | 0 | 0 |
| 593 | `T_HS_ResidualvalueSetEntry` | T_HS_ResidualvalueSetEntry（残值设置明细表） | 7 | 0 | 0 | 0 |
| 594 | `T_HS_SCHEDULEACCTG` | T_HS_SCHEDULEACCTG（计划任务核算表） | 13 | 0 | 0 | 0 |
| 595 | `T_HS_SCHEDULEACCTG_L` | T_HS_SCHEDULEACCTG_L（计划任务核算多语言表） | 5 | 0 | 0 | 0 |
| 596 | `T_HS_STOCKSEQENTRY` | T_HS_STOCKSEQENTRY(库存序列结果表) | 44 | 0 | 0 | 0 |
| 597 | `T_HS_STORAGEPRICE` | T_HS_STORAGEPRICE（存货市价维护） | 18 | 0 | 0 | 0 |
| 598 | `T_HS_STORAGEPRICEENTRY` | T_HS_STORAGEPRICEENTRY（存货市价维护表体） | 21 | 0 | 0 | 0 |
| 599 | `T_HS_SUITESONWEIGHT` | T_HS_SUITESONWEIGHT（套件子项权重维护表） | 12 | 0 | 0 | 0 |
| 600 | `T_HS_SUITESONWEIGHTENTRY` | T_HS_SUITESONWEIGHTENTRY（套件子项权重维护表体） | 6 | 0 | 0 | 0 |
| 601 | `T_HS_SUITESONWEIGHT_L` | T_HS_SUITESONWEIGHT_L（套件子项权重多语言表） | 5 | 0 | 0 | 0 |
| 602 | `T_HS_SYSTEMPROFILE` | T_HS_SYSTEMPROFILE（存货核算） | 6 | 0 | 0 | 0 |
| 603 | `T_HS_StockDimension` | T_HS_StockDimension(存货属性维度) | 13 | 0 | 0 | 0 |
| 604 | `T_HS_StockSeqFieldMap` | T_HS_StockSeqFieldMap(库存序列字段映射表头) | 9 | 0 | 0 | 0 |
| 605 | `T_HS_StockSeqFieldMapEntry` | T_HS_StockSeqFieldMapEntry(库存序列字段映射关系表体) | 5 | 0 | 0 | 0 |
| 606 | `T_HS_StockSeqFieldMap_L` | T_HS_StockSeqFieldMap_L(库存序列字段映射多语言) | 5 | 0 | 0 | 0 |
| 607 | `T_HS_StockStateType` | T_HS_StockStateType(库存状态与核算的库存状态对应表) | 2 | 0 | 0 | 0 |
| 608 | `T_HS_TIMELYACCTG` | T_HS_TIMELYACCTG(即时成本重算总表) | 8 | 0 | 0 | 0 |
| 609 | `T_HS_TIMELYACCTGCHECK` | T_HS_TIMELYACCTGCHECK(即时核算检查) | 4 | 0 | 0 | 0 |
| 610 | `T_HS_TIMELYACCTGLOG` | T_HS_TIMELYACCTGLOG(即时核算日志) | 8 | 0 | 0 | 0 |
| 611 | `T_HS_TIMELYACCTGLOGENTRY` | T_HS_TIMELYACCTGLOGENTRY(即时核算日志分录) | 10 | 0 | 0 | 0 |
| 612 | `T_HS_TIMELYBALANCE` | T_HS_TIMELYBALANCE(即时成本余额) | 11 | 0 | 0 | 0 |
| 613 | `T_HS_TIMELYCHECKDETAIL` | T_HS_TIMELYCHECKDETAIL(检查项明细) | 8 | 0 | 0 | 0 |
| 614 | `T_HS_TIMELYPROCESS` | T_HS_TIMELYPROCESS(即时核算过程表) | 20 | 0 | 0 | 0 |
| 615 | `T_HS_TIMELYSTOCKDIMENSION` | T_HS_TIMELYSTOCKDIMENSION(即时库存维度) | 15 | 0 | 0 | 0 |
| 616 | `T_HS_USERPARAMETER` | T_HS_USERPARAMETER(用户参数) | 5 | 0 | 0 | 0 |
| 617 | `T_HS_VALMETHDCHANGE` | T_HS_VALMETHDCHANGE（物料计价方法变更） | 15 | 0 | 0 | 0 |
| 618 | `T_HS_VALMETHDCHANGEENTRY` | T_HS_VALMETHDCHANGEENTRY(物料计价方法变更明细表) | 10 | 0 | 0 | 0 |
| 619 | `T_HS_VALUATIONMETHOD` | T_HS_VALUATIONMETHOD（物料计价方法设置） | 18 | 0 | 0 | 0 |
| 620 | `T_HS_VALUATIONMETHODENTRY` | T_HS_VALUATIONMETHODENTRY(物料计价方法设置明细表) | 7 | 0 | 0 | 0 |
| 621 | `T_IV_AUTORECINVPARA` | T_IV_AUTORECINVPARA（智能收票设置） | 18 | 0 | 0 | 0 |
| 622 | `T_IV_AUTORECINVPARAENTRY` | T_IV_AUTORECINVPARAENTRY（智能收票设置明细） | 7 | 0 | 0 | 0 |
| 623 | `T_IV_AUTORECINVPARA_L` | T_IV_AUTORECINVPARA_L（智能收票设置多语言） | 5 | 0 | 0 | 0 |
| 624 | `T_IV_CORRESPONDTABLE` | T_IV_CORRESPONDTABLE（电子发票对应表） | 20 | 0 | 0 | 0 |
| 625 | `T_IV_CORRESPONDTABLEENTRY` | T_IV_CORRESPONDTABLEENTRY（电子发票对应表明细） | 6 | 0 | 0 | 0 |
| 626 | `T_IV_CORRESPONDTABLE_L` | T_IV_CORRESPONDTABLE_L（电子发票对应表多语言） | 5 | 0 | 0 | 0 |
| 627 | `T_IV_GTINVOICE` | T_IV_GTINVOICE(金税开票单) | 44 | 0 | 0 | 0 |
| 628 | `T_IV_GTINVOICEENTRY` | T_IV_GTINVOICEENTRY(金税开票单明细) | 24 | 0 | 0 | 0 |
| 629 | `T_IV_GTINVOICEENTRY_LK` | T_IV_GTINVOICEENTRY_LK(金税开票单明细关联表) | 17 | 0 | 0 | 0 |
| 630 | `T_IV_GTSERIALNUMBER` | T_IV_GTSERIALNUMBER（金税开票流水号表） | 5 | 0 | 0 | 0 |
| 631 | `T_IV_GTSETTING` | T_IV_GTSETTING(金税连接设置) | 6 | 0 | 0 | 0 |
| 632 | `T_IV_GTSETTINGENTRY` | T_IV_GTSETTINGENTRY(金税连接设置明细) | 25 | 0 | 0 | 0 |
| 633 | `T_IV_GTTAXCODE` | T_IV_GTTAXCODE（税收分类编码） | 20 | 0 | 0 | 0 |
| 634 | `T_IV_GTTAXCODE_L` | T_IV_GTTAXCODE_L（税收分类编码多语言） | 5 | 0 | 0 | 0 |
| 635 | `T_IV_MATERIALMATCH` | T_IV_MATERIALMATCH（物料对应表） | 11 | 0 | 0 | 0 |
| 636 | `T_IV_MATERIALMATCHENTRY` | T_IV_MATERIALMATCHENTRY（物料对应表明细） | 8 | 0 | 0 | 0 |
| 637 | `T_IV_OPERATEUSERLOG` | T_IV_OPERATEUSERLOG（记录进行过操作的用户） | 4 | 0 | 0 | 0 |
| 638 | `T_IV_PURCHASEICRECINV` | T_IV_PURCHASEICRECINV(采购发票收票信息) | 5 | 0 | 0 | 0 |
| 639 | `T_IV_PURCHASEIC_O` | T_IV_PURCHASEIC_O(采购发票其他信息) | 21 | 0 | 0 | 0 |
| 640 | `T_IV_PUREXPINVRECINV` | T_IV_PUREXPINVRECINV(采购费用发票收票信息) | 5 | 0 | 0 | 0 |
| 641 | `T_IV_PUREXPINV_O` | T_IV_PUREXPINV_O(采购费用发票其他信息) | 2 | 0 | 0 | 0 |
| 642 | `T_IV_RECEIVEDINVOICE` | T_IV_RECEIVEDINVOICE(收票单) | 47 | 0 | 0 | 0 |
| 643 | `T_IV_RECEIVEDINVOICEENTRY` | T_IV_RECEIVEDINVOICEENTRY(收票单明细) | 12 | 0 | 0 | 0 |
| 644 | `T_IV_REDINVINFOTABLE` | T_IV_REDINVINFOTABLE(红字专票信息表) | 20 | 0 | 0 | 0 |
| 645 | `T_IV_REDINVINFOTABLEENTRY` | T_IV_REDINVINFOTABLEENTRY(红字专票信息表明细) | 14 | 0 | 0 | 0 |
| 646 | `T_IV_SALEEXINV` | T_IV_SALEEXINV(销售费用发票) | 52 | 0 | 0 | 0 |
| 647 | `T_IV_SALEEXINVENTRY` | T_IV_SALEEXINVENTRY(销售费用发票明细) | 27 | 0 | 0 | 0 |
| 648 | `T_IV_SALEEXINVENTRY_LK` | T_IV_SALEEXINVENTRY_LK(销售费用发票明细关联表) | 17 | 0 | 0 | 0 |
| 649 | `T_IV_SALEEXINV_O` | T_IV_SALEEXINV_O(销售费用发票其他信息) | 11 | 0 | 0 | 0 |
| 650 | `T_IV_SALESICENTRY_LK` | T_IV_SALESICENTRY_LK(销售发票明细关联表) | 19 | 0 | 0 | 0 |
| 651 | `T_IV_SALESIC_O` | T_IV_SALESIC_O(销售发票其他信息) | 21 | 0 | 0 | 0 |
| 652 | `T_IV_SOCCOSTENTRY` | T_IV_SOCCOSTENTRY(销售发票成本明细表) | 16 | 0 | 0 | 0 |
| 653 | `T_IV_TAXINFO` | T_IV_TAXINFO（纳税信息设置） | 22 | 0 | 0 | 0 |
| 654 | `T_IV_TAXINFO_L` | T_IV_TAXINFO_L（纳税信息设置多语言） | 5 | 0 | 0 | 0 |
| 655 | `T_IV_UNITMAPPING` | T_IV_UNITMAPPING（电子发票单位对应表） | 2 | 0 | 0 | 0 |
| 656 | `Table_302T_GL_DEPOSITSCHEME_L` | Table_302T_GL_DEPOSITSCHEME_L（凭证转存方案多语言表） | 5 | 0 | 0 | 0 |
| 657 | `t_AP_HookPayable` | t_AP_HookPayable(暂估应付单表头) | 18 | 0 | 0 | 0 |
| 658 | `t_AP_HookPayableEntry` | t_AP_HookPayableEntry(暂估应付单单据表体) | 11 | 0 | 0 | 0 |
| 659 | `t_AP_MatchTypeConfig` | t_AP_MatchTypeConfig(核销类型配置) | 16 | 0 | 0 | 0 |
| 660 | `t_AP_payable_O` | t_AP_payable_O(应付单表头扩展表) | 5 | 0 | 0 | 0 |
| 661 | `t_AR_UserDFieldConfig` | t_AR_UserDFieldConfig(应收应付 转销字段设置表) | 2 | 0 | 0 | 0 |
| 662 | `t_AR_UserDFieldConfigEntry` | t_AR_UserDFieldConfigEntry(应收应付 转销字段设置表) | 5 | 0 | 0 | 0 |
| 663 | `t_AR_receivable_O` | t_AR_receivable_O(应收单表头扩展表) | 5 | 0 | 0 | 0 |
| 664 | `t_ER_ExpenseReimb` | t_ER_ExpenseReimb(费用报销单表头) | 48 | 0 | 0 | 0 |
| 665 | `t_ER_ExpenseReimbEntry` | t_ER_ExpenseReimbEntry(费用报销单表体) | 55 | 0 | 0 | 0 |
| 666 | `t_ER_ExpenseReimbEntry_P` | t_ER_ExpenseReimbEntry_P(费用报销单出差信息) | 19 | 0 | 0 | 0 |
| 667 | `t_ER_ExpenseReimb_B` | t_ER_ExpenseReimb_B（费用报销-表头.银行信息） | 16 | 0 | 0 | 0 |
| 668 | `t_GL_ContrastScheme` | t_GL_ContrastScheme（对账方案主表） | 13 | 0 | 0 | 0 |
| 669 | `t_GL_ContrastSchemeAcct` | t_GL_ContrastSchemeAcct（对账方案明细科目表） | 3 | 0 | 0 | 0 |
| 670 | `t_GL_ContrastSchemeEntry` | t_GL_ContrastSchemeEntry（对账方案明细表） | 8 | 0 | 0 | 0 |
| 671 | `t_GL_ContrastScheme_L` | t_GL_ContrastScheme_L（对账方案多语言） | 4 | 0 | 0 | 0 |
| 672 | `t_ap_matchquickparam` | t_ap_matchquickparam(快速核销参数表) | 17 | 0 | 0 | 0 |
| 673 | `t_gl_cashflowtype` | t_gl_cashflowtype(现金流量项目类别) | 19 | 0 | 0 | 0 |
| 674 | `t_gl_cashflowtype_l` | t_gl_cashflowtype_l(现金流量项目类别多语言) | 5 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `T_FA_CARD` — T_FA_CARD(卡片主信息)

- 字段 **36** ｜ 相关表 8 ｜ ⬆️被引用(作为父表) 8 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAssetID | 卡片内码 | int | - | ✓ |  |
| 2 | FNumber | 卡片编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FAlterID | 卡片变动内码 | int | - | ✓ | 被引用→T_FA_MAINTAINREC.FAlterID; 被引用→T_FA_CARD_L.FAlterID; 被引用→T_FA_DEVICE.FAlterID; 被引用→T_FA_INVOICE.FAlterID; 被引用→T_FA_FINANCE.FAlterID; 被引用→T_FA_CARDDETAIL.FAlterID; 被引用→T_FA_PICKINGENTRY.FASSETID |
| 4 | FAssetStatusID | 资产状态 | int | - | ✓ |  |
| 5 | FAssetTypeID | 资产类别 | int | - | ✓ |  |
| 6 | FOwnerOrgID | 货主组织 | int | - | ✓ |  |
| 7 | FAssetOrgID | 资产组织 | int | - | ✓ |  |
| 8 | FAlterModeID | 变动方式 | int | - | ✓ |  |
| 9 | FQuantity | 数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FUnitID | 单位 | int | - | ✓ |  |
| 11 | FOriginalValue | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCurrencyID | 币别 | int | - | ✓ |  |
| 13 | FBeginUseDate | 开始使用日期 | datetime | - |  |  |
| 14 | FSourceBillID | 源单内码 | int | - | ✓ |  |
| 15 | FCREATORID | 创建人 | int | - | ✓ |  |
| 16 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 17 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 18 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 19 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 20 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 21 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 22 | FIsNewRec | 是否最新变动 | char(1) | 1 | ✓ |  |
| 23 | FAssetCurStatus | 卡片当前状态 | char(1) | 1 | ✓ |  |
| 24 | FAssetOldStatus | 卡片变动前状态 | char(1) | 1 |  |  |
| 25 | FSource | 卡片来源 | char(1) | 1 |  |  |
| 26 | FDISPOSALTYPE | 处置类型 | char(1) | 1 | ✓ |  |
| 27 | FRemark | 备注 | nvarchar(255) | 255 |  |  |
| 28 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 29 | FBillNo | 单据编号 | nvarchar(30) | 30 |  |  |
| 30 | FCreateBillType | 创建单据类型 | char(1) | 1 |  |  |
| 31 | FCreateBillNo | 创建单据编号 | varchar(80) | 80 |  |  |
| 32 | FHASCOUNT | 是否盘点 | char(1) | 1 |  |  |
| 33 | FCOUNTBILLNO | 盘点单编号 | varchar(80) | 80 |  |  |
| 34 | FDelivery | 调出标志 | char(1) | 1 |  |  |
| 35 | FIsFirstRec | 是否最初记录 | char(1) | 1 |  |  |
| 36 | FAlterType | 变动类型 | varchar(5) | 5 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_CARD.FAlterID` ← `T_FA_MAINTAINREC.FAlterID` （Reference_7）
  - `T_FA_CARD.FAlterID` ← `T_FA_CARD_L.FAlterID` （Reference_1）
  - `T_FA_CARD.FAlterID` ← `T_FA_DEVICE.FAlterID` （Reference_5）
  - `T_FA_CARD.FID` ← `T_FA_ALLOCATION.FAlterID` （Reference_8）
  - `T_FA_CARD.FAlterID` ← `T_FA_INVOICE.FAlterID` （REF_CARD_INVOICE）
  - `T_FA_CARD.FAlterID` ← `T_FA_FINANCE.FAlterID` （Reference_6）
  - `T_FA_CARD.FAlterID` ← `T_FA_CARDDETAIL.FAlterID` （Reference_4）
  - `T_FA_CARD.FAlterID` ← `T_FA_PICKINGENTRY.FASSETID` （REF_Picking_Card）

### 2. `T_FA_CHANGE` — T_FA_CHANGE(资产变更单)

- 字段 **37** ｜ 相关表 7 ｜ ⬆️被引用(作为父表) 7 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_CHANGE_L.FID; 被引用→T_FA_ChangeDevPre.FID; 被引用→T_FA_ChangeDev.FID; 被引用→T_FA_ChangeFin.FID; 被引用→T_FA_ChangeObj.FID; 被引用→T_FA_ChangePreAlloc.FID; 被引用→T_FA_ChangeAlloc.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FASSETORGID | 资产组织 | int | - | ✓ |  |
| 4 | FOWNERORGID | 货主组织 | int | - |  |  |
| 5 | FALTERID | 卡片编码 | int | - |  |  |
| 6 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 7 | FCREATORID | 创建人 | int | - |  |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 9 | FMODIFIERID | 修改人 | int | - |  |  |
| 10 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 11 | FAPPROVERID | 审核人 | int | - |  |  |
| 12 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 13 | FALTERFIELD | 变更字段 | nvarchar(255) | 255 |  |  |
| 14 | FASSETSTATUSID | 资产状态(变更后) | int | - |  |  |
| 15 | FAFTERALTERID | 变更后变动Id | int | - |  |  |
| 16 | FCBORGVAL | 资产原值勾选框 | char(1) | 1 |  |  |
| 17 | FCBACCUMDEVALUE | 累计减值准备勾选框 | char(1) | 1 |  |  |
| 18 | FCBRESIDUALVALUE | 预计残值勾选框 | char(1) | 1 |  |  |
| 19 | FCBDEPRMETHOD | 折旧方法勾选框 | char(1) | 1 |  |  |
| 20 | FCBLIFEPERIODS | 预计使用期间数勾选框 | char(1) | 1 |  |  |
| 21 | FCBASSETSTATUSID | 资产状态勾选框 | char(1) | 1 |  |  |
| 22 | FCBPOSITIONID | 资产位置勾选框 | char(1) | 1 |  |  |
| 23 | FPERIODENDDATE | 业务日期 | datetime | - |  |  |
| 24 | FCBSPECIFICATION | 规格型号勾选框 | char(1) | 1 |  |  |
| 25 | FCBACCUMDEPR | 累计折旧勾选框 | char(1) | 1 | ✓ |  |
| 26 | FSCANPOINT | 扫描点 | int | - |  |  |
| 27 | FCBLOCALITY | 产地勾选框 | char(1) | 1 |  |  |
| 28 | FCBSUPPLIERID | 供应商勾选框 | char(1) | 1 |  |  |
| 29 | FCBMANUFACTURER | 制造商勾选框 | char(1) | 1 |  |  |
| 30 | FCBREMARK | 备注勾选框 | char(1) | 1 |  |  |
| 31 | FISPRDWORKLOAD | 预计工作量复选框 | char(1) | 1 |  |  |
| 32 | FISUSEDWORKLOAD | 已使用工作量复选框 | char(1) | 1 |  |  |
| 33 | FISWORKLOADUNIT | 工作量计量单位复选框 | char(1) | 1 |  |  |
| 34 | FISINPUTTAX | 进项税额复选框 | char(1) | 1 |  |  |
| 35 | FISEXPENSEVALUE | 费用金额复选框 | char(1) | 1 |  |  |
| 36 | FISEXPENSETAX | 费用税额复选框 | char(1) | 1 |  |  |
| 37 | FISORIGINALCOST | 未税成本复选框 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_CHANGE.FID` ← `T_FA_CHANGE_L.FID` （REF_Change_Change_L）
  - `T_FA_CHANGE.FID` ← `T_FA_ChangeDevPre.FID` （Reference_66）
  - `T_FA_CHANGE.FID` ← `T_FA_ChangeDev.FID` （Reference_62）
  - `T_FA_CHANGE.FID` ← `T_FA_ChangeFin.FID` （Reference_59）
  - `T_FA_CHANGE.FID` ← `T_FA_ChangeObj.FID` （Reference_61）
  - `T_FA_CHANGE.FID` ← `T_FA_ChangePreAlloc.FID` （Reference_74）
  - `T_FA_CHANGE.FID` ← `T_FA_ChangeAlloc.FID` （Reference_63）

### 3. `T_AP_PAYABLEENTRY` — T_AP_PAYABLEEntry(应付单明细)

- 字段 **56** ｜ 相关表 5 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_AP_PAYABLETAX.FEntryID; 被引用→T_AP_PAYABLEENTRY_L.FENTRYID; 被引用→T_AP_PAYABLEEntry_O.FENTRYID; 被引用→T_AP_PAYABLE_LK.Fentryid |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AP_PAYABLE.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSOURCETYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 5 | FSOURCEBILLNO | 源单编码 | nvarchar(160) | 160 | ✓ |  |
| 6 | FSRCROWID | 源单行内码 | int | - | ✓ |  |
| 7 | FMATERIALID | 物料代码 | int | - | ✓ |  |
| 8 | FCOSTID | 费用项目 | int | - | ✓ |  |
| 9 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 10 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 11 | FPRICECOEFFICIENT | 价格系数 | decimal(23,10) | 23 | ✓ |  |
| 12 | FPRICEUNITID | 计价单位 | int | - | ✓ |  |
| 13 | FPRICEQTY | 计价数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FBASICUNITID | 基本单位 | int | - | ✓ |  |
| 15 | FBASICUNITQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FDISCOUNTAMOUNTFOR | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FENTRYDISCOUNTRATE | 折扣率 | decimal(23,10) | 23 | ✓ |  |
| 18 | FPRICEWITHTAX | 含税净价 | decimal(23,10) | 23 | ✓ |  |
| 19 | FENTRYTAXRATE | 税率 | decimal(23,10) | 23 | ✓ |  |
| 20 | FNOTAXAMOUNTFOR | 不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 21 | FTAXAMOUNTFOR | 税额 | decimal(23,10) | 23 | ✓ |  |
| 22 | FALLAMOUNTFOR | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 23 | FTAXAMOUNT | 税额本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FDISCOUNTAMOUNT | 折扣额本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 25 | FALLAMOUNT | 价税合计本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FNOTAXAMOUNT | 不含税金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 27 | FCOMMENT | 备注 | varchar(100) | 100 | ✓ |  |
| 28 | FBUYIVQTY | 采购发票数量 | decimal(23,10) | 23 | ✓ |  |
| 29 | FBUYIVBASICQTY | 采购发票数量（基本单位） | decimal(23,10) | 23 | ✓ |  |
| 30 | FIVALLAMOUNTFOR | 采购发票价税合计 | decimal(23,10) | 23 | ✓ |  |
| 31 | FORDERNUMBER | 采购订单号 | NVARCHAR(80) | 80 | ✓ |  |
| 32 | FOPENAMOUNTFOR | 已开票核销金额 | decimal(23,10) | 23 | ✓ |  |
| 33 | FOPENAMOUNT | 已开票核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 34 | FNOTOPENAMOUNTFOR | 未开票核销金额 | decimal(23,10) | 23 | ✓ |  |
| 35 | FOPENQTY | 已开票核销数量 | decimal(23,10) | 23 | ✓ |  |
| 36 | FNOTOPENQTY | 未开票核销数量 | decimal(23,10) | 23 | ✓ |  |
| 37 | FOPENSTATUS | 开票核销状态 | char(1) | 1 | ✓ |  |
| 38 | FBASEJOINQTY | 基本单位关联数量 | decimal(23,10) | 23 | ✓ |  |
| 39 | FALLOCATESTATUS | 分配状态 | char(1) | 1 | ✓ |  |
| 40 | FHOOKSTATUS | 勾稽状态 | char(1) | 1 | ✓ |  |
| 41 | FPurchaseOrderID | 采购订单内码 | int | - |  |  |
| 42 | FTAXCOMBINATION | 税组合 | int | - |  |  |
| 43 | FINCLUDECOST | 计入成本 | char(1) | 1 | ✓ |  |
| 44 | FMATERIALDESC | 物料说明 | nvarchar(80) | 80 |  |  |
| 45 | FTEMPTAXRATE | 下推发票税率 | decimal(23,10) | 23 | ✓ |  |
| 46 | FMatchNotTaxAmtFor | 已核销不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 47 | FHadMatchAmountFor | 已核销开票金额 | decimal(23,10) | 23 | ✓ |  |
| 48 | FSpecialQTY | 特殊核销数量 | decimal(23,10) | 23 | ✓ |  |
| 49 | FSpecialAmountFor | 特殊核销金额 | decimal(23,10) | 23 | ✓ |  |
| 50 | FMONUMBER | 生产订单编号 | varchar(80) | 80 |  |  |
| 51 | FMOENTRYSEQ | 生产订单行号 | int | - |  |  |
| 52 | FOPNO | 工序计划号 | varchar(80) | 80 |  |  |
| 53 | FSEQNUMBER | 序列号 | varchar(8) | 8 |  |  |
| 54 | FOPERNUMBER | 工序号 | int | - | ✓ |  |
| 55 | FPROCESSID | 作业 | int | - | ✓ |  |
| 56 | FFPRODEPARTMENTID | 生产车间 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_PAYABLEENTRY.FENTRYID` ← `T_AP_PAYABLETAX.FEntryID` （Reference_45）
  - `T_AP_PAYABLEENTRY.FENTRYID` ← `T_AP_PAYABLEENTRY_L.FENTRYID` （Reference_94）
  - `T_AP_PAYABLEENTRY.FENTRYID` ← `T_AP_PAYABLEEntry_O.FENTRYID` （Reference_95）
  - `T_AP_PAYABLEENTRY.FENTRYID` ← `T_AP_PAYABLE_LK.Fentryid` （Reference_96）
- ⬇️ 引用（作为子表）：
  - `T_AP_PAYABLEENTRY.FID` → `T_AP_PAYABLE.FID` （Reference_23）

### 4. `T_FA_DELIVERYASSET` — T_FA_DELIVERYASSET(资产调出单资产明细表)

- 字段 **9** ｜ 相关表 5 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 资产明细分录内码 | int | - | ✓ | PK; 被引用→T_FA_DELIVERYASSET_L.FENTRYID; 被引用→T_FA_DELIVERYDEVICE.FENTRYID; 被引用→T_FA_DELIVERYDETAIL.FENTRYID; 被引用→T_FA_DELIVERYFIN.FENTRYID |
| 2 | FID | 调出单内码 | int | - | ✓ | PK; FK→T_FA_DELIVERY.FID |
| 3 | FALTERID | 资产内码（卡片变动ID） | int | - | ✓ |  |
| 4 | FUNITID | 计量单位 | int | - | ✓ |  |
| 5 | FASSETQTY | 资产数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FEXPQTY | 调出数量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FAMOUNT | 调拨价格 | decimal(23,10) | 23 | ✓ |  |
| 8 | FCARDQTY | 建卡数量 | decimal(23,10) | 23 | ✓ |  |
| 9 | FBFLowId | 业务流程 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_DELIVERYASSET.FENTRYID` ← `T_FA_DELIVERYASSET_L.FENTRYID` （Reference_65）
  - `T_FA_DELIVERYASSET.FENTRYID` ← `T_FA_DELIVERYDEVICE.FENTRYID` （FK_FA_DELIVERYDEVICE）
  - `T_FA_DELIVERYASSET.FENTRYID` ← `T_FA_DELIVERYDETAIL.FENTRYID` （FK_FA_DELIVERYDETAIL）
  - `T_FA_DELIVERYASSET.FENTRYID` ← `T_FA_DELIVERYFIN.FENTRYID` （FK_FA_DELIVERYFIN）
- ⬇️ 引用（作为子表）：
  - `T_FA_DELIVERYASSET.FID` → `T_FA_DELIVERY.FID` （FK_FA_DELIVERYASSET）

### 5. `T_AP_PAYABLE` — t_AP_payable(应付单表头)

- 字段 **50** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_AP_PAYABLEFIN.FID; 被引用→T_AP_PAYABLESUPPLIER.FID; 被引用→T_AP_PAYABLEPLAN.FID; 被引用→T_AP_PAYABLEENTRY.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FBUSINESSTYPE | 业务类型 | varchar(20) | 20 | ✓ |  |
| 5 | FDate | 业务日期 | datetime | - | ✓ |  |
| 6 | FENDDATE | 到期日 | datetime | - | ✓ |  |
| 7 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 8 | FPURCHASEORGID | 采购组织 | int | - | ✓ |  |
| 9 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 10 | FSUPPLIERID | 供应商 | int | - | ✓ |  |
| 11 | FOWNERTYPE | 货主类型 | varchar(36) | 36 | ✓ |  |
| 12 | FOWNERID | 货主 | int | - | ✓ |  |
| 13 | FACCOUNTSYSTEM | 会计核算体系 | int | - | ✓ |  |
| 14 | FEXPENSEIV | 同步为费用发票 | char(1) | 1 | ✓ |  |
| 15 | FALLAMOUNTFOR | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 16 | FBYVERIFY | 是否核销产生 | char(1) | 1 | ✓ |  |
| 17 | FOPENSTATUS | 开票核销状态 | char(1) | 1 | ✓ |  |
| 18 | FWRITTENOFFSTATUS | 付款核销状态 | char(1) | 1 | ✓ |  |
| 19 | FRELATEHADPAYAMOUNT | 付（退）款单的关联金额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 21 | FCREATORID | 创建人 | int | - | ✓ |  |
| 22 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 23 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 24 | FMODIFYDATE | 修改日期 | datetime | - | ✓ |  |
| 25 | FISTAX | 是否含税 | char(1) | 1 | ✓ |  |
| 26 | FMOREFIELD | 字段标识 | int | - | ✓ |  |
| 27 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 28 | FCANCELLERID | 作废人内码 | int | - |  |  |
| 29 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 30 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 31 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 32 | FPAYCONDITON | 付款条件 | int | - | ✓ |  |
| 33 | FPURCHASEDEPTID | 采购部门 | int | - | ✓ |  |
| 34 | FPURCHASERGROUPID | 采购组 | int | - | ✓ |  |
| 35 | FPURCHASERID | 采购员 | int | - | ✓ |  |
| 36 | FSOURCEBILLTYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 37 | FISINIT | 是否期初单据 | char(1) | 1 | ✓ |  |
| 38 | FMRBBUSTYPE | 退料单业务类型 | varchar(20) | 20 | ✓ |  |
| 39 | FPAYORGID | 付款组织 | int | - | ✓ |  |
| 40 | FINSTOCKBUSTYPE | 入库单业务类型 | varchar(20) | 20 | ✓ |  |
| 41 | FISBYIV | 是发票审核自动生成 | char(1) | 1 | ✓ |  |
| 42 | FISGENHSADJ | 是否需要成本调整 | char(1) | 1 | ✓ |  |
| 43 | FISTAXINCOST | 税额是否记入成本 | char(1) | 1 | ✓ |  |
| 44 | FMatchMethodID | 核销方式 | int | - | ✓ |  |
| 45 | FISPRICEEXCLUDETAX | 价外税 | char(1) | 1 | ✓ |  |
| 46 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 47 | FSETACCOUNTTYPE | 立账类型 | char(1) | 1 | ✓ |  |
| 48 | FISHOOKMATCH | 参与暂估应付核销 | char(1) | 1 | ✓ |  |
| 49 | FIsWriteOff | 是否转销 | char(1) | 1 | ✓ |  |
| 50 | FISINVOICEARLIER | 先到票后入库 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_PAYABLE.FID` ← `T_AP_PAYABLEFIN.FID` （Reference_22）
  - `T_AP_PAYABLE.FID` ← `T_AP_PAYABLESUPPLIER.FID` （Reference_21）
  - `T_AP_PAYABLE.FID` ← `T_AP_PAYABLEPLAN.FID` （Reference_26）
  - `T_AP_PAYABLE.FID` ← `T_AP_PAYABLEENTRY.FID` （Reference_23）

### 6. `T_IV_SALESIEXPIMP` — T_IV_SALESIEXPIMP（销售发票引入引出）

- 字段 **21** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_IV_SALESIEXPIMP_L.FID; 被引用→T_IV_SALESIBDMAP.FID; 被引用→T_IV_SALESIFILEFIELDS.FID; 被引用→T_IV_SALESIFIELDSMAP.FID |
| 2 | FMASTERID | 组织隔离字段 | int | - | ✓ |  |
| 3 | FNUMBER | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | FBILL | 单据 | varchar(36) | 36 | ✓ |  |
| 5 | FLINKTYPE | 关联类型 | varchar(36) | 36 | ✓ |  |
| 6 | FCOMPARTTYPE | 分隔符类型 | char(1) | 1 | ✓ |  |
| 7 | FCOMPARTCHAR | 分隔符 | nvarchar(10) | 10 |  |  |
| 8 | FSEPARATECHAR | 字段标识符 | nvarchar(10) | 10 |  |  |
| 9 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 10 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 11 | FCREATEORGID | 创建组织 | int | - |  |  |
| 12 | FUSEORGID | 使用组织 | int | - |  |  |
| 13 | FCREATORID | 创建人 | int | - |  |  |
| 14 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 15 | FMODIFIERID | 修改人 | int | - |  |  |
| 16 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 17 | FAUDITORID | 审核人 | int | - |  |  |
| 18 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 19 | FFORBIDERID | 禁用人 | int | - |  |  |
| 20 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 21 | FISSYSPRESET | 是否系统预设 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_IV_SALESIEXPIMP.FID` ← `T_IV_SALESIEXPIMP_L.FID` （Reference_42）
  - `T_IV_SALESIEXPIMP.FID` ← `T_IV_SALESIBDMAP.FID` （Reference_41）
  - `T_IV_SALESIEXPIMP.FID` ← `T_IV_SALESIFILEFIELDS.FID` （Reference_43）
  - `T_IV_SALESIEXPIMP.FID` ← `T_IV_SALESIFIELDSMAP.FID` （Reference_44）

### 7. `t_AR_receivable` — t_AR_receivable(应收单表头)

- 字段 **50** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→t_AR_receivableCustomer.FID; 被引用→t_AR_receivableFIN.FID; 被引用→t_AR_receivablePlan.FID; 被引用→t_AR_receivableEntry.FID |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 4 | FBUSINESSTYPE | 业务类型 | varchar(20) | 20 | ✓ |  |
| 5 | FDate | 业务日期 | datetime | - | ✓ |  |
| 6 | FENDDATE | 到期日 | datetime | - | ✓ |  |
| 7 | FCUSTOMERID | 客户 | int | - | ✓ |  |
| 8 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 9 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 10 | FSALEORGID | 销售组织 | int | - | ✓ |  |
| 11 | FOWNERTYPE | 货主类型 | varchar(36) | 36 | ✓ |  |
| 12 | FOWNERID | 货主 | int | - | ✓ |  |
| 13 | FALLAMOUNTFOR | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 14 | FWRITTENOFFSTATUS | 收款核销状态 | char(1) | 1 | ✓ |  |
| 15 | FOPENSTATUS | 开票核销状态 | char(1) | 1 | ✓ |  |
| 16 | FWRITTENOFFAMOUNTFOR | 已收款核销金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FNOTWRITTENOFFAMOUNTFOR | 未收款核销金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FRELATEHADPAYAMOUNT | 收（退）款单的关联金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FWRITTENOFFAMOUNT | 已收款核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 20 | FNOTWRITTENOFFAMOUNT | 未收款核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 21 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 22 | FCREATORID | 创建人 | int | - | ✓ |  |
| 23 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 24 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 25 | FMODIFYDATE | 修改日期 | datetime | - | ✓ |  |
| 26 | FACCOUNTSYSTEM | 会计核算体系 | int | - | ✓ |  |
| 27 | FISTAX | 是否含税 | char(1) | 1 | ✓ |  |
| 28 | FBYVERIFY | 是否核销产生 | char(1) | 1 | ✓ |  |
| 29 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 30 | FCANCELLERID | 作废人内码 | int | - |  |  |
| 31 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 32 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 33 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 34 | FPAYCONDITON | 收款条件 | int | - | ✓ |  |
| 35 | FSALEDEPTID | 销售部门 | int | - | ✓ |  |
| 36 | FSALEGROUPID | 销售组 | int | - | ✓ |  |
| 37 | FSALEERID | 销售员 | int | - | ✓ |  |
| 38 | FCREDITCHECKRESULT | 信用检查结果 | char(1) | 1 | ✓ |  |
| 39 | FISINIT | 是否期初单据 | char(1) | 1 | ✓ |  |
| 40 | FISRETAIL | 是否零售 | char(1) | 1 | ✓ |  |
| 41 | FCASHSALE | 是否现销 | char(1) | 1 | ✓ |  |
| 42 | FSALESBUSTYPE | 销售业务类型 | varchar(20) | 20 | ✓ |  |
| 43 | FPAYORGID | 收款组织 | int | - | ✓ |  |
| 44 | FMatchMethodID | 核销方式 | int | - | ✓ |  |
| 45 | FISPRICEEXCLUDETAX | 价外税 | char(1) | 1 | ✓ |  |
| 46 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 47 | FSETACCOUNTTYPE | 立账类型 | char(1) | 1 | ✓ |  |
| 48 | FISHOOKMATCH | 参与暂估应收核销 | char(1) | 1 | ✓ |  |
| 49 | FIsWriteOff | 是否转销 | char(1) | 1 | ✓ |  |
| 50 | FISINVOICEARLIER | 先到票后出库 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_AR_receivable.FID` ← `t_AR_receivableCustomer.FID` （Reference_29）
  - `t_AR_receivable.FID` ← `t_AR_receivableFIN.FID` （Reference_30）
  - `t_AR_receivable.FID` ← `t_AR_receivablePlan.FID` （Reference_33）
  - `t_AR_receivable.FID` ← `t_AR_receivableEntry.FID` （Reference_31）

### 8. `T_IV_PURCHASEICENTRY` — T_IV_PURCHASEICENTRY(采购发票明细)

- 字段 **49** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_IV_PURCHASEICENTRY_L.FENTRYID; 被引用→T_IV_PURCHASEICENTRY_LK.Fentryid; 被引用→T_IV_PURCHASEICENTRY_O.FENTRYID |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_IV_PURCHASEIC.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSOURCETYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 5 | FSRCBILLID | 源单内码 | int | - | ✓ |  |
| 6 | FSRCBILLNO | 源单编号 | nvarchar(160) | 160 | ✓ |  |
| 7 | FSRCROWID | 源单行内码 | int | - | ✓ |  |
| 8 | FSRCSEQ | 源单行号 | int | - | ✓ |  |
| 9 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 10 | FAUXPRICE | 不含税单价 | decimal(23,10) | 23 | ✓ |  |
| 11 | FAUXTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 12 | FPURCHASEORDERNO | 采购订单 | nvarchar(30) | 30 |  |  |
| 13 | FPRICECOEFFICIENT | 价格系数 | decimal(19,6) | 19 | ✓ |  |
| 14 | FPRICEUNITID | 计价单位内码 | int | - | ✓ |  |
| 15 | FPRICEQTY | 计价数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FPLANPRICEQTY | 计划计价数量2 | decimal(23,10) | 23 | ✓ |  |
| 17 | FAMOUNTFOR | 不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FTAXRATE | 税率 | decimal(19,6) | 19 | ✓ |  |
| 19 | FDETAILTAXAMOUNTFOR | 税额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FALLAMOUNTFOR | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 21 | FDELIVERYDATE | 交货日期 | datetime | - |  |  |
| 22 | FCOMMENT | 备注 | nvarchar(255) | 255 | ✓ |  |
| 23 | FPAYCONDITIONID | 付款条件 | int | - | ✓ |  |
| 24 | FOPENSTATUS | 开票核销状态 | char(1) | 1 | ✓ |  |
| 25 | FOPENAMOUNTFOR | 已开票核销金额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FNOTOPENAMOUNTFOR | 未开票核销金额 | decimal(23,10) | 23 | ✓ |  |
| 27 | FOPENQTY | 已开票核销数量 | decimal(23,10) | 23 | ✓ |  |
| 28 | FNOTOPENQTY | 未开票核销数量 | decimal(23,10) | 23 | ✓ |  |
| 29 | FBASICUNITID | 基本单位 | int | - | ✓ |  |
| 30 | FBASICUNITPRICEFOR | 基本单位单价 | decimal(23,10) | 23 | ✓ |  |
| 31 | FBASICUNITQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 32 | FHOOKSTATUS | 勾稽状态 | char(1) | 1 | ✓ |  |
| 33 | FHOOKAMOUNTFOR | 已钩稽金额 | decimal(23,10) | 23 | ✓ |  |
| 34 | FHOOKQTY | 已钩稽基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 35 | FUNHOOKAMOUNTFOR | 未勾稽金额 | decimal(23,10) | 23 | ✓ |  |
| 36 | FUNHOOKQTY | 未钩稽基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 37 | FBaseJoinQty | 基本单位关联数量 | decimal(23,10) | 23 | ✓ |  |
| 38 | FSRCPRICEQTY | 源单计价数量 | decimal(23,10) | 23 | ✓ |  |
| 39 | FSRCREALATEQTY | 源单基本单位关联数量 | decimal(23,10) | 23 | ✓ |  |
| 40 | FSRCBASICQTY | 源单基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 41 | FSRCIVBASICQTY | 源单已开票基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 42 | FPUSHREDQTY | 已下推红字发票数量 | decimal(23,10) | 23 | ✓ |  |
| 43 | FMATERIALDESC | 物料说明 | nvarchar(80) | 80 |  |  |
| 44 | FMatchNotTaxAmtFor | 已核销不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 45 | FSpecialAmountFor | 特殊核销金额 | decimal(23,10) | 23 | ✓ |  |
| 46 | FTEMPAMOUNT | 上游发票价税合计 | decimal(23,10) | 23 | ✓ |  |
| 47 | FISENDBILL | 开票结束 | char(1) | 1 |  |  |
| 48 | FENTRYDISCOUNTRATE | 折扣率 | decimal(23,10) | 23 | ✓ |  |
| 49 | FDISCOUNTAMOUNTFOR | 折扣额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_IV_PURCHASEICENTRY.FENTRYID` ← `T_IV_PURCHASEICENTRY_L.FENTRYID` （多语言关系）
  - `T_IV_PURCHASEICENTRY.FENTRYID` ← `T_IV_PURCHASEICENTRY_LK.Fentryid` （单据转换关系）
  - `T_IV_PURCHASEICENTRY.FENTRYID` ← `T_IV_PURCHASEICENTRY_O.FENTRYID` （Reference_112）
- ⬇️ 引用（作为子表）：
  - `T_IV_PURCHASEICENTRY.FID` → `T_IV_PURCHASEIC.FID` （Reference_14）

### 9. `t_AR_receivableEntry` — t_AR_receivableEntry应收单明细

- 字段 **58** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_AR_ReceivABLETAX.FEntryID; 被引用→t_AR_receivableEntry_L.FENTRYID; 被引用→t_AR_receivableEntry_O.FENTRYID |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→t_AR_receivable.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSOURCETYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 5 | FSOURCEBILLNO | 源单编码 | nvarchar(160) | 160 | ✓ |  |
| 6 | FSRCROWID | 源单行内码 | int | - | ✓ |  |
| 7 | FMATERIALID | 物料代码 | int | - | ✓ |  |
| 8 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 9 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 10 | FPRICECOEFFICIENT | 价格系数 | decimal(23,10) | 23 | ✓ |  |
| 11 | FPRICEUNITID | 计价单位 | int | - | ✓ |  |
| 12 | FPRICEQTY | 计价数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FENTRYDISCOUNTRATE | 折扣率 | decimal(23,10) | 23 | ✓ |  |
| 14 | FDISCOUNTAMOUNTFOR | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FENTRYTAXRATE | 税率 | decimal(23,10) | 23 | ✓ |  |
| 16 | FPRICEWITHTAX | 含税净价 | decimal(23,10) | 23 | ✓ |  |
| 17 | FNOTAXAMOUNTFOR | 不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FTAXAMOUNTFOR | 税额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FALLAMOUNTFOR | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 20 | FDISCOUNTAMOUNT | 折扣额本位币 | decimal(23,10) | 23 | ✓ |  |
| 21 | FNOTAXAMOUNT | 不含税金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 22 | FTAXAMOUNT | 税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 23 | FALLAMOUNT | 价税合计本位币 | decimal(23,10) | 23 | ✓ |  |
| 24 | FBASICUNITID | 基本单位 | int | - | ✓ |  |
| 25 | FBASICUNITQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 26 | FWRITTENOFFSTATUS | 收款核销状态 | char(1) | 1 | ✓ |  |
| 27 | FWRITTENOFFAMOUNTFOR | 已收款核销金额 | decimal(23,10) | 23 | ✓ |  |
| 28 | FWRITTENOFFQTY | 已收款核销数量 | decimal(23,10) | 23 | ✓ |  |
| 29 | FOPENQTY | 已开票核销数量 | decimal(23,10) | 23 | ✓ |  |
| 30 | FOPENSTATUS | 开票核销状态 | char(1) | 1 | ✓ |  |
| 31 | FOPENAMOUNTFOR | 已开票核销金额 | decimal(23,10) | 23 | ✓ |  |
| 32 | FBUYIVQTY | 销售发票数量 | decimal(23,10) | 23 | ✓ |  |
| 33 | FBUYIVBASICQTY | 销售发票数量（基本单位） | decimal(23,10) | 23 | ✓ |  |
| 34 | FIVALLAMOUNTFOR | 销售发票价税合计 | decimal(23,10) | 23 | ✓ |  |
| 35 | FORDERNUMBER | 销售订单号 | NVARCHAR(80) | 80 | ✓ |  |
| 36 | FCOMMENT | 备注 | nvarchar(510) | 510 | ✓ |  |
| 37 | FBASEJOINQTY | 基本单位关联数量 | decimal(23,10) | 23 | ✓ |  |
| 38 | FTAXCOMBINATION | 税组合 | int | - |  |  |
| 39 | FSRCCREDITAMOUNTFOR | 源单额度 | decimal(23,10) | 23 | ✓ |  |
| 40 | FBILLCREDITAMOUNTFOR | 本单额度 | decimal(23,10) | 23 | ✓ |  |
| 41 | FEXECCREDITAMOUNTFOR | 执行额度 | decimal(23,10) | 23 | ✓ |  |
| 42 | FCLOSECREDITAMOUNTFOR | 关闭额度 | decimal(23,10) | 23 | ✓ |  |
| 43 | FMATERIALDESC | 物料说明 | nvarchar(80) | 80 |  |  |
| 44 | FTEMPTAXRATE | 下推发票税率 | decimal(23,10) | 23 | ✓ |  |
| 45 | FMatchNotTaxAmtFor | 已核销不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 46 | FHadMatchAmountFor | 已核销开票金额 | decimal(23,10) | 23 | ✓ |  |
| 47 | FSpecialQTY | 特殊核销数量 | decimal(23,10) | 23 | ✓ |  |
| 48 | FSpecialAmountFor | 特殊核销金额 | decimal(23,10) | 23 | ✓ |  |
| 49 | FBFLOWID | 业务流程 | varchar(36) | 36 | ✓ |  |
| 50 | FMONUMBER | 生产订单编号 | varchar(80) | 80 |  |  |
| 51 | FMOENTRYSEQ | 生产订单行号 | int | - |  |  |
| 52 | FOPNO | 工序计划号 | varchar(80) | 80 |  |  |
| 53 | FSEQNUMBER | 序列号 | varchar(8) | 8 |  |  |
| 54 | FOPERNUMBER | 工序号 | int | - | ✓ |  |
| 55 | FPROCESSID | 作业 | int | - | ✓ |  |
| 56 | FFPRODEPARTMENTID | 生产车间 | int | - | ✓ |  |
| 57 | FCustMatID | 客户物料编码 | varchar(30) | 30 | ✓ |  |
| 58 | FCustMatName | 客户物料名称 | varchar(80) | 80 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_AR_receivableEntry.FENTRYID` ← `T_AR_ReceivABLETAX.FEntryID` （Reference_109）
  - `t_AR_receivableEntry.FENTRYID` ← `t_AR_receivableEntry_L.FENTRYID` （Reference_108）
  - `t_AR_receivableEntry.FENTRYID` ← `t_AR_receivableEntry_O.FENTRYID` （Reference_107）
- ⬇️ 引用（作为子表）：
  - `t_AR_receivableEntry.FID` → `t_AR_receivable.FID` （Reference_31）

### 10. `T_AP_BillingMatchScheme` — T_AP_BillingMatchScheme(核销方案)

- 字段 **15** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMatchSchemeID | FID | int | - | ✓ | 被引用→T_AP_BillingMatchSchemeEntry.FMatchSchemeID; 被引用→T_AP_BillingMatchScheme_L.FMatchSchemeID; 被引用→t_AP_BillingMustMatchEntry.FMatchSchemeID |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FMatchType | 核销类型 | char(1) | 1 | ✓ |  |
| 4 | FDateOrderBy | 核销顺序 | char(1) | 1 | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 10 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 11 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 12 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 13 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 14 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 15 | FIsDefaultScheme | 是否为默认方案 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_BillingMatchScheme.FMatchSchemeID` ← `T_AP_BillingMatchSchemeEntry.FMatchSchemeID` （Reference_56）
  - `T_AP_BillingMatchScheme.FMatchSchemeID` ← `T_AP_BillingMatchScheme_L.FMatchSchemeID` （Reference_83）
  - `T_AP_BillingMatchScheme.FMatchSchemeID` ← `t_AP_BillingMustMatchEntry.FMatchSchemeID` （Reference_84）

### 11. `T_AP_MatchScheme` — T_AP_MatchScheme(核销方案)

- 字段 **15** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMatchSchemeID | FID | int | - | ✓ | 被引用→T_AP_MatchScheme_L.FMatchSchemeID; 被引用→T_AP_MatchSchemeEntry.FMatchSchemeID; 被引用→t_AP_MustMatchEntry.FMatchSchemeID |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FMatchType | 核销类型 | char(1) | 1 | ✓ |  |
| 4 | FDateOrderBy | 核销顺序 | char(1) | 1 | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 10 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 11 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 12 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 13 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 14 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 15 | FIsDefaultScheme | 是否为默认方案 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_MatchScheme.FMatchSchemeID` ← `T_AP_MatchScheme_L.FMatchSchemeID` （Reference_51）
  - `T_AP_MatchScheme.FMatchSchemeID` ← `T_AP_MatchSchemeEntry.FMatchSchemeID` （Reference_56）
  - `T_AP_MatchScheme.FMatchSchemeID` ← `t_AP_MustMatchEntry.FMatchSchemeID` （Reference_91）

### 12. `T_AR_BillingMatchScheme` — T_AR_BillingMatchScheme(核销方案)

- 字段 **15** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMatchSchemeID | FID | int | - | ✓ | 被引用→T_AR_BillingMatchSchemeEntry.FMatchSchemeID; 被引用→T_AR_BillingMatchScheme_L.FMatchSchemeID; 被引用→t_AR_BillingMustMatchEntry.FMatchSchemeID |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FMatchType | 核销类型 | char(1) | 1 | ✓ |  |
| 4 | FDateOrderBy | 核销顺序 | char(1) | 1 | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 10 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 11 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 12 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 13 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 14 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 15 | FIsDefaultScheme | 是否为默认方案 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AR_BillingMatchScheme.FMatchSchemeID` ← `T_AR_BillingMatchSchemeEntry.FMatchSchemeID` （Reference_56）
  - `T_AR_BillingMatchScheme.FMatchSchemeID` ← `T_AR_BillingMatchScheme_L.FMatchSchemeID` （Reference_85）
  - `T_AR_BillingMatchScheme.FMatchSchemeID` ← `t_AR_BillingMustMatchEntry.FMatchSchemeID` （Reference_86）

### 13. `T_AR_MatchScheme` — T_AR_MatchScheme(核销方案)

- 字段 **15** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMatchSchemeID | FID | int | - | ✓ | 被引用→T_AR_MatchSchemeEntry.FMatchSchemeID; 被引用→T_AR_MatchScheme_L.FMatchSchemeID; 被引用→t_AR_MustMatchEntry.FMatchSchemeID |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FMatchType | 核销类型 | char(1) | 1 | ✓ |  |
| 4 | FDateOrderBy | 核销顺序 | char(1) | 1 | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 10 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 11 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 12 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 13 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 14 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 15 | FIsDefaultScheme | 是否为默认方案 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AR_MatchScheme.FMatchSchemeID` ← `T_AR_MatchSchemeEntry.FMatchSchemeID` （Reference_56）
  - `T_AR_MatchScheme.FMatchSchemeID` ← `T_AR_MatchScheme_L.FMatchSchemeID` （Reference_104）
  - `T_AR_MatchScheme.FMatchSchemeID` ← `t_AR_MustMatchEntry.FMatchSchemeID` （Reference_105）

### 14. `T_FA_ACCTPOLICY` — T_FA_ACCTPOLICY(会计政策)

- 字段 **24** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTPOLICYID | 内码 | int | - | ✓ | 被引用→T_FA_ACCTPOLICY_L.FACCTPOLICYID; 被引用→T_FA_ACCTPOLICYORG.FACCTPOLICYID; 被引用→T_FA_ACCTPOLICYASSET.FACCTPOLICYID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 4 | FACCTCALENDARID | 会计日历 | int | - | ✓ |  |
| 5 | FACCTGROUPID | 会计要素 | int | - | ✓ |  |
| 6 | FRATETYPEID | 汇率类型 | int | - | ✓ |  |
| 7 | FCREATEORGID | 创建组织 | int | - |  |  |
| 8 | FCREATORID | 创建人 | int | - |  |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FUSEORGID | 使用组织 | int | - |  |  |
| 11 | FMODIFIERID | 修改人 | int | - |  |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 13 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 14 | FAPPROVERID | 审核人 | int | - |  |  |
| 15 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 16 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 17 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 18 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 19 | FMASTERID | 组织隔离字段 | int | - |  |  |
| 20 | FISSYSPRESET | 是否系统预设 | char(1) | 1 | ✓ |  |
| 21 | FISCALBYEXPITEM | 存货核算按费用项目明细核算 | char(1) | 1 | ✓ |  |
| 22 | FISTAXAMOUNT | 成本以含税金额进行核算 | char(1) | 1 | ✓ |  |
| 23 | FISCALBYACTUALCOST | 启用实际成本核算 | char(1) | 1 | ✓ |  |
| 24 | FISDEFAULT | 是否默认 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_ACCTPOLICY.FACCTPOLICYID` ← `T_FA_ACCTPOLICY_L.FACCTPOLICYID` （Reference_24）
  - `T_FA_ACCTPOLICY.FACCTPOLICYID` ← `T_FA_ACCTPOLICYORG.FACCTPOLICYID` （Reference_23）
  - `T_FA_ACCTPOLICY.FACCTPOLICYID` ← `T_FA_ACCTPOLICYASSET.FACCTPOLICYID` （Reference_22）

### 15. `T_GL_MULTICOLUMNLEDGER` — T_GL_MULTICOLUMNLEDGER(多栏账查询方案)

- 字段 **11** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLEDGERID | 内码 | int | - | ✓ | 被引用→T_GL_MULTICOLUMNCY.FLEDGERID; 被引用→T_GL_MULTICOLUMN.FLEDGERID; 被引用→T_GL_MULTICOLUMNLEDGER_L.FLEDGERID |
| 2 | FBILLNO | 编码 | varchar(30) | 30 |  |  |
| 3 | FBOOKID | 账簿内码 | int | - |  |  |
| 4 | FACCOUNTID | 科目内码 | int | - |  |  |
| 5 | FSEARCHTYPE | 查询类型 | char(1) | 1 |  |  |
| 6 | FDETAIL | 核算维度 | varchar(50) | 50 |  |  |
| 7 | FCREATORID | 创建人 | int | - |  |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 9 | FMODIFIERID | 修改人 | int | - |  |  |
| 10 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 11 | FDOCUMENTSTATUS | 状态 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_GL_MULTICOLUMNLEDGER.FLEDGERID` ← `T_GL_MULTICOLUMNCY.FLEDGERID` （Reference_52）
  - `T_GL_MULTICOLUMNLEDGER.FLEDGERID` ← `T_GL_MULTICOLUMN.FLEDGERID` （Reference_50）
  - `T_GL_MULTICOLUMNLEDGER.FLEDGERID` ← `T_GL_MULTICOLUMNLEDGER_L.FLEDGERID` （Reference_48）

### 16. `T_CN_PAYAPPLYENTRY` — T_CN_PAYAPPLYENTRY（付款申请单分录）

- 字段 **22** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_PAYAPPLY.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_CN_PAYAPPLYENTRY_L.FENTRYID; 被引用→T_CN_PAYAPPLYENTRY_LK.fentryid |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FSETTLETYPEID | 结算方式 | int | - |  |  |
| 5 | FEACHBANKACCOUNT | 对方银行账号 | nvarchar(80) | 80 |  |  |
| 6 | FSOURCETYPE | 源单类型 | nvarchar(255) | 255 |  |  |
| 7 | FSRCROWID | 源单行内码 | int | - |  |  |
| 8 | FSRCBILLNO | 源单编号 | nvarchar(255) | 255 |  |  |
| 9 | FPAYPURPOSEID | 付款用途 | int | - |  |  |
| 10 | FSRCCURRENCYID | 源单币别 | int | - |  |  |
| 11 | FARPURPOSEID | 收款用途 | int | - |  |  |
| 12 | FENDDATE | 到期日 | datetime | - | ✓ |  |
| 13 | FEXPECTPAYDATE | 期望付款日期 | datetime | - | ✓ |  |
| 14 | FPAYAMOUNTFOR | 应付金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FAPPLYAMOUNTFOR | 申请付款金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FRELATEPAYAMOUNT | 付款关联金额 | decimal(23,10) | 23 |  |  |
| 17 | FRELATEREFUNDAMOUNT | 收款退款关联金额 | decimal(23,10) | 23 |  |  |
| 18 | FCOSTID | 费用项目 | int | - | ✓ |  |
| 19 | FAPPLYPCLAMOUNT | 申请还本金额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FAPPLYINSTAMOUNT | 申请付利息金额 | decimal(23,10) | 23 | ✓ |  |
| 21 | FWRITEPCLAMOUNT | 关联付利息金额 | decimal(23,10) | 23 | ✓ |  |
| 22 | FDESCRIPTION | 备注 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_PAYAPPLYENTRY.FENTRYID` ← `T_CN_PAYAPPLYENTRY_L.FENTRYID` （FK_CN_PAYAPPLYENTRY_L）
  - `T_CN_PAYAPPLYENTRY.FENTRYID` ← `T_CN_PAYAPPLYENTRY_LK.fentryid` （单据转换关系）
- ⬇️ 引用（作为子表）：
  - `T_CN_PAYAPPLYENTRY.FID` → `T_CN_PAYAPPLY.FID` （FK_CN_PAYREQENTRY）

### 17. `T_FA_BORROWENTRY` — T_FA_BORROWENTRY(资产借用单表体)

- 字段 **16** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_FA_BORROWENTRY_L.FENTRYID; 被引用→T_FA_BORROWDETAIL.FENTRYID |
| 2 | FID | 资产借用单内码 | int | - | ✓ | PK; FK→T_FA_BORROW.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FASSETID | 资产卡片内码 | int | - | ✓ |  |
| 5 | FALTERID | 资产卡片变更内码 | int | - | ✓ |  |
| 6 | FQUANTITY | 原资产数量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FSRCUSEORGID | 原使用组织 | int | - |  |  |
| 8 | FSRCUSEDEPTID | 原使用部门 | int | - |  |  |
| 9 | FSRCUSERID | 原使用人 | int | - |  |  |
| 10 | FSRCPOSITIONID | 原资产位置 | int | - |  |  |
| 11 | FPLANRETURNDATE | 预计归还日期 | datetime | - |  |  |
| 12 | FISRETURN | 是否归还 | char(1) | 1 | ✓ |  |
| 13 | FRETURNDATE | 归还日期 | datetime | - |  |  |
| 14 | FISRECEIVE | 是否收回 | char(1) | 1 | ✓ |  |
| 15 | FRECEIVEDATE | 收回日期 | datetime | - |  |  |
| 16 | FUNITID | 计量单位 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_BORROWENTRY.FENTRYID` ← `T_FA_BORROWENTRY_L.FENTRYID` （Reference_67）
  - `T_FA_BORROWENTRY.FENTRYID` ← `T_FA_BORROWDETAIL.FENTRYID` （Reference_68）
- ⬇️ 引用（作为子表）：
  - `T_FA_BORROWENTRY.FID` → `T_FA_BORROW.FID` （Reference_69）

### 18. `T_FA_DEPRADJUSTENTRY` — T_FA_DEPRADJUSTENTRY(折旧调整明细单)

- 字段 **28** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK; 被引用→T_FA_DEPRADJUSTENTRY_L.FENTRYID; 被引用→T_FA_DEPRADJUSTDETAIL.FENTRYID |
| 2 | FID | 折旧调整内码 | int | - | ✓ | PK; FK→T_FA_DEPRADJUST.FID |
| 3 | FAssetTypeID | 资产类别 | int | - | ✓ |  |
| 4 | FCardDepr | 本期卡片部分的折旧额 | decimal(23,10) | 23 |  |  |
| 5 | FDepr | 本期折旧额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FShouldDepr | 本期应提折旧额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FDeprRemain | 未计提折旧 | decimal(23,10) | 23 | ✓ |  |
| 8 | FSEQ | 行号 | int | - |  |  |
| 9 | FOrgVal | 资产原值 | decimal(23,10) | 23 |  |  |
| 10 | FResidualvalue | 预计净残值 | decimal(23,10) | 23 |  |  |
| 11 | FLifePeriods | 预计使用期间数 | int | - |  |  |
| 12 | FAccumDepr | 累计折旧 | decimal(23,10) | 23 |  |  |
| 13 | FAccumDevalue | 减值准备 | decimal(23,10) | 23 |  |  |
| 14 | FDeprPeriods | 已折旧期间数 | int | - |  |  |
| 15 | FPeriodcount | 年度会计期间数 | int | - |  |  |
| 16 | FRemainYear | 剩余使用年限 | decimal(23,10) | 23 |  |  |
| 17 | FLifeYear | 预计使用年限 | decimal(23,10) | 23 |  |  |
| 18 | FDeprRate | 折旧率 | decimal(23,10) | 23 |  |  |
| 19 | FOwnerOrgID | 货主组织 | int | - |  |  |
| 20 | FMQuantity | 卡片数量 | decimal(23,10) | 23 |  |  |
| 21 | FAssetCurStatus | 卡片最新状态 | char(1) | 1 |  |  |
| 22 | FDisposeDepr | 处置单本期折旧额 | decimal(23,10) | 23 |  |  |
| 23 | FAlterID | 卡片变动内码 | int | - |  |  |
| 24 | FWorkLoadUnitID | 工作量单位 | int | - |  |  |
| 25 | FPredictWorkLoad | 预计工作总量 | decimal(23,10) | 23 |  |  |
| 26 | FDeprWorkLoad | 已折旧工作量 | decimal(23,10) | 23 |  |  |
| 27 | FDeprMethod | 折旧方法 | int | - |  |  |
| 28 | FPeriodWorkLoad | 本期折旧工作量 | decimal(23,10) | 23 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_DEPRADJUSTENTRY.FENTRYID` ← `T_FA_DEPRADJUSTENTRY_L.FENTRYID` （Reference_72）
  - `T_FA_DEPRADJUSTENTRY.FENTRYID` ← `T_FA_DEPRADJUSTDETAIL.FENTRYID` （Reference_71）
- ⬇️ 引用（作为子表）：
  - `T_FA_DEPRADJUSTENTRY.FID` → `T_FA_DEPRADJUST.FID` （Reference_70）

### 19. `T_FA_DISPOSALENTRY` — T_FA_DISPOSALENTRY(资产处置单资产分录)

- 字段 **14** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_FA_DISENTRY2DETAIL.FENTRYID; 被引用→T_FA_DISENTRYDETAIL.FENTRYID |
| 2 | FID | 资产处置单内码 | int | - | ✓ | PK; FK→T_FA_DISPOSAL.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FALTERID | 资产编码(卡片变动内码) | int | - |  |  |
| 5 | FDISPOSEQTY | 处置数量 | decimal(23,10) | 23 |  |  |
| 6 | FNEWALTERID | 审核后变动ID | int | - |  |  |
| 7 | FOLDSTATUS | 卡片历史状态 | char(1) | 1 |  |  |
| 8 | FUNITID | 单位 | int | - |  |  |
| 9 | FQUANTITY | 资产数量 | decimal(23,10) | 23 |  |  |
| 10 | FCLEANCOST | 清理费用 | decimal(23,10) | 23 |  |  |
| 11 | FRESIDUALINCOME | 残值收入 | decimal(23,10) | 23 |  |  |
| 12 | FDISPOSALCURRENCY | 处置币别 | int | - |  |  |
| 13 | FBFLowId | 业务流程 | varchar(36) | 36 | ✓ |  |
| 14 | FRESINCOMECURRENCY | 残值收入币别 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_DISPOSALENTRY.FENTRYID` ← `T_FA_DISENTRY2DETAIL.FENTRYID` （FK_IDSENTRYDETAIL2）
  - `T_FA_DISPOSALENTRY.FENTRYID` ← `T_FA_DISENTRYDETAIL.FENTRYID` （FK_FA_DISENTRYDETAIL）
- ⬇️ 引用（作为子表）：
  - `T_FA_DISPOSALENTRY.FID` → `T_FA_DISPOSAL.FID` （FK_FA_DISPOSALENTRY）

### 20. `T_IV_SALESICENTRY` — T_IV_SALESICENTRY(销售发票明细)

- 字段 **50** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_IV_SALESICENTRY_L.FENTRYID; 被引用→T_IV_SALESICENTRY_O.FENTRYID |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_IV_SALESIC.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSRCBILLTYPEID | 源单类型 | varchar(36) | 36 | ✓ |  |
| 5 | FSRCBILLID | 源单内码 | int | - | ✓ |  |
| 6 | FSRCBILLNO | 源单编号 | nvarchar(160) | 160 | ✓ |  |
| 7 | FSRCROWID | 源单行内码 | int | - | ✓ |  |
| 8 | FSRCSEQ | 源单行号 | int | - | ✓ |  |
| 9 | FSRCPRICEQTY | 源单计价数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FSRCREALATEQTY | 源单基本单位关联数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FSRCBASICQTY | 源单基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FSRCIVBASICQTY | 源单已开票基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FAUXPRICE | 不含税单价 | decimal(23,10) | 23 | ✓ |  |
| 14 | FAUXTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 15 | FPRICECOEFFICIENT | 价格系数 | decimal(19,6) | 19 | ✓ |  |
| 16 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 17 | FALLAMOUNTFOR | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 18 | FCOMMENT | 备注 | nvarchar(255) | 255 | ✓ |  |
| 19 | FSALESORDERNO | 销售订单 | nvarchar(30) | 30 |  |  |
| 20 | FAMOUNTFOR | 不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 21 | FPRICEUNITID | 计价单位内码 | int | - | ✓ |  |
| 22 | FDETAILTAXAMOUNTFOR | 税额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FOPENSTATUS | 开票核销状态 | char(1) | 1 | ✓ |  |
| 24 | FTAXRATE | 税率 | decimal(19,6) | 19 | ✓ |  |
| 25 | FPRICEQTY | 计价数量 | decimal(23,10) | 23 | ✓ |  |
| 26 | FPLANPRICEQTY | 计划计价数量 | decimal(23,10) | 23 | ✓ |  |
| 27 | FBASICUNITQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 28 | FBASICUNITID | 基本单位 | int | - | ✓ |  |
| 29 | FHOOKSTATUS | 勾稽状态 | char(1) | 1 | ✓ |  |
| 30 | FHOOKAMOUNTFOR | 已钩稽金额 | decimal(23,10) | 23 | ✓ |  |
| 31 | FUNHOOKAMOUNTFOR | 未勾稽金额 | decimal(23,10) | 23 | ✓ |  |
| 32 | FHOOKQTY | 已钩稽基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 33 | FUNHOOKQTY | 未钩稽基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 34 | FOPENAMOUNTFOR | 已开票核销金额 | decimal(23,10) | 23 | ✓ |  |
| 35 | FNOTOPENAMOUNTFOR | 未开票核销金额 | decimal(23,10) | 23 | ✓ |  |
| 36 | FOPENQTY | 已开票核销数量 | decimal(23,10) | 23 | ✓ |  |
| 37 | FNOTOPENQTY | 未开票核销数量 | decimal(23,10) | 23 | ✓ |  |
| 38 | FPUSHREDQTY | 已下推红字发票数量 | decimal(23,10) | 23 | ✓ |  |
| 39 | FMATERIALDESC | 物料说明 | nvarchar(80) | 80 |  |  |
| 40 | FBASICUNITPRICEFOR | 基本单位单价 | decimal(23,10) | 23 | ✓ |  |
| 41 | FMatchNotTaxAmtFor | 已核销不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 42 | FSpecialAmountFor | 特殊核销金额 | decimal(23,10) | 23 | ✓ |  |
| 43 | FPUSHRECABLEQTY | 已下推应收数量 | decimal(23,10) | 23 |  |  |
| 44 | FTEMPAMOUNT | 上游发票价税合计 | decimal(23,10) | 23 | ✓ |  |
| 45 | FENTRYDISCOUNTRATE | 折扣率 | decimal(23,10) | 23 | ✓ |  |
| 46 | FDISCOUNTAMOUNTFOR | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 47 | FCustMatID | 客户物料编码 | varchar(30) | 30 | ✓ |  |
| 48 | FCustMatName | 客户物料名称 | varchar(80) | 80 | ✓ |  |
| 49 | FDEDUCTION | 差额发票扣除额 | decimal(23,10) | 23 | ✓ |  |
| 50 | FTAXDEDUCTION | 差额发票扣除税额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_IV_SALESICENTRY.FENTRYID` ← `T_IV_SALESICENTRY_L.FENTRYID` （多语言关系）
  - `T_IV_SALESICENTRY.FENTRYID` ← `T_IV_SALESICENTRY_O.FENTRYID` （Reference_114）
- ⬇️ 引用（作为子表）：
  - `T_IV_SALESICENTRY.FID` → `T_IV_SALESIC.FID` （Reference_14）

### 21. `T_AP_MatchBill` — T_AP_MatchBill(核销单据配置)

- 字段 **8** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_AP_MatchBill_L.FPKID; 被引用→T_AP_MatchBillEntry.FId |
| 2 | FNumber | 编码 | varchar(30) | 30 | ✓ |  |
| 3 | FMatchType | 核销类型 | char(1) | 1 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 5 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 6 | FISDefaultAllow | 默认是否允许 | char(1) | 1 |  |  |
| 7 | FIsAllowUserEdit | 是否允许用户修改 | char(1) | 1 |  |  |
| 8 | FMatchFieldName | 核销字段 | varchar(30) | 30 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_MatchBill.FID` ← `T_AP_MatchBill_L.FPKID` （Reference_55）
  - `T_AP_MatchBill.FID` ← `T_AP_MatchBillEntry.FId` （Reference_53）

### 22. `T_AP_MatchConfig` — T_AP_MatchConfig(核销单据字段配置表)

- 字段 **16** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_AP_MatchConfig_L.FPKID; 被引用→T_AP_MatchConfigEntry.FId |
| 2 | FNumber | 编码 | varchar(30) | 30 | ✓ |  |
| 3 | FBillFromId | 业务对象ID | varchar(30) | 30 | ✓ |  |
| 4 | FFiterField | 过滤字段 | varchar(2000) | 2000 | ✓ |  |
| 5 | FUpdateField | 更新字段 | varchar(2000) | 2000 | ✓ |  |
| 6 | FMatchType | 核销类型 | varchar(2000) | 2000 | ✓ |  |
| 7 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 8 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 9 | FIsGenBill | 是否为核销产生单据 | char(1) | 1 | ✓ |  |
| 10 | FBillDirection | 单据方向 | varchar(10) | 10 | ✓ |  |
| 11 | FDefultSelect | 是否默认选择 | char(1) | 1 | ✓ |  |
| 12 | FAmountDir | 金额方向 | varchar(10) | 10 | ✓ |  |
| 13 | FMatchFieldName | 核销字段 | varchar(30) | 30 | ✓ |  |
| 14 | FIsExpenseBill | 是否为费用单据 | char(1) | 1 | ✓ |  |
| 15 | FEntryKey | 反写到核销记录的单体据标识 | varchar(30) | 30 | ✓ |  |
| 16 | FISAMTOPPOSITE | 金额是否反向 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_MatchConfig.FID` ← `T_AP_MatchConfig_L.FPKID` （Reference_50）
  - `T_AP_MatchConfig.FID` ← `T_AP_MatchConfigEntry.FId` （Reference_90）

### 23. `T_AP_PAYBILL` — T_AP_PAYBILL(付款单)

- 字段 **51** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_AP_PAYBILLSRCENTRY.FID; 被引用→T_AP_PAYBILLENTRY.FID |
| 2 | FBILLTYPEID | 单据类型内码 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 4 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 5 | FPAYTOTALAMOUNTFOR | 应付金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FPAYTOTALAMOUNT | 应付金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 7 | FEXCHANGETYPE | 汇率类型内码 | int | - | ✓ |  |
| 8 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 9 | FMAINBOOKID | 主账簿本位币内码 | int | - | ✓ |  |
| 10 | FPURCHASERGROUPID | 采购组内码 | int | - | ✓ |  |
| 11 | FPURCHASEDEPTID | 采购部门内码 | int | - | ✓ |  |
| 12 | FPURCHASERID | 采购员内码 | int | - | ✓ |  |
| 13 | FPURCHASEORGID | 采购组织内码 | int | - | ✓ |  |
| 14 | FSETTLEORGID | 结算组织内码 | int | - | ✓ |  |
| 15 | FWRITTENOFFSTATUS | 核销状态 | char(1) | 1 | ✓ |  |
| 16 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 17 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 18 | FCREATORID | 创建人 | int | - | ✓ |  |
| 19 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 20 | FMODIFIERID | 最新修改人 | int | - | ✓ |  |
| 21 | FMODIFYDATE | 最新修改日期 | datetime | - |  |  |
| 22 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 23 | FREALPAYAMOUNTFOR | 实付金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FREALPAYAMOUNT | 实付金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 25 | FPAYITEMTYPE | 付款项目类型 | nvarchar(36) | 36 | ✓ |  |
| 26 | FACCOUNTSYSTEM | 会计核算体系 | int | - | ✓ |  |
| 27 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 28 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 29 | FCANCELLERID | 作废人内码 | int | - |  |  |
| 30 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 31 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 32 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 33 | FRECTUNITTYPE | 收款单位类型 | varchar(36) | 36 | ✓ |  |
| 34 | FRECTUNIT | 收款单位 | int | - | ✓ |  |
| 35 | FOTHERCONTACTUNIT | 其他往来单位 | nvarchar(100) | 100 |  |  |
| 36 | FOTHERRECTUNIT | 其他收款单位 | nvarchar(100) | 100 |  |  |
| 37 | FSOURCESYSTEM | 来源系统 | char(1) | 1 | ✓ |  |
| 38 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 39 | FIsSameOrg | 是否相同组织 | char(1) | 1 | ✓ |  |
| 40 | FISINIT | 是否期初单据 | char(1) | 1 | ✓ |  |
| 41 | FDEPARTMENT | 部门 | int | - | ✓ |  |
| 42 | FPAYORGID | 付款组织 | int | - | ✓ |  |
| 43 | FISCREDIT | 是否信贷业务 | char(1) | 1 | ✓ |  |
| 44 | FPAYAMOUNTFOR | 付款金额 | decimal(23,10) | 23 |  |  |
| 45 | FPAYAMOUNT | 付款金额本位币 | decimal(23,10) | 23 |  |  |
| 46 | FSETTLECUR | 结算币别 | int | - |  |  |
| 47 | FSETTLERATE | 结算汇率 | decimal(23,10) | 23 |  |  |
| 48 | FSCANPOINT | 扫描点 | int | - | ✓ |  |
| 49 | FISWRITEOFF | 是否转销 | char(1) | 1 | ✓ |  |
| 50 | FMATCHMETHODID | 核销方式 | int | - | ✓ |  |
| 51 | FREMARK | 备注 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_PAYBILL.FID` ← `T_AP_PAYBILLSRCENTRY.FID` （FK_AP_PAY_REFERENCE_AP_PAY）
  - `T_AP_PAYBILL.FID` ← `T_AP_PAYBILLENTRY.FID` （FK_AP_PAY_REFERENCE_AP_PAY）

### 24. `T_AP_REFUNDBILL` — T_AP_REFUNDBILL(付款退款单表头)

- 字段 **49** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_AP_REFUNDBILLSRCENTRY.FID; 被引用→T_AP_REFUNDBILLENTRY.FID |
| 2 | FBILLTYPEID | 单据类型内码 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 5 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 6 | FSOURCEBILLTYPEID | 源单类型内码 | int | - | ✓ |  |
| 7 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 8 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 9 | FPURCHASEDEPTID | 采购部门 | int | - | ✓ |  |
| 10 | FPURCHASERGROUPID | 采购组 | int | - | ✓ |  |
| 11 | FPURCHASERID | 采购员 | int | - | ✓ |  |
| 12 | FWRITTENOFFSTATUS | 核销状态 | char(1) | 1 | ✓ |  |
| 13 | FPURCHASEORGID | 采购组织内码 | int | - | ✓ |  |
| 14 | FSETTLEORGID | 结算组织内码 | int | - | ✓ |  |
| 15 | FREFUNDTOTALAMOUNTFOR | 退款总金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FMAINBOOKCURRID | 主账簿本位币 | int | - | ✓ |  |
| 17 | FREFUNDTOTALAMOUNT | 退款总金额本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 19 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 20 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 21 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 22 | FCREATERID | 创建人 | int | - | ✓ |  |
| 23 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 24 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 25 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 26 | FREALREFUNDAMOUNTFOR | 实退金额 | decimal(23,10) | 23 | ✓ |  |
| 27 | FREALREFUNDAMOUNT | 实退金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 28 | FACCOUNTSYSTEM | 会计核算体系 | int | - | ✓ |  |
| 29 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 30 | FCANCELLERID | 作废人内码 | int | - |  |  |
| 31 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 32 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 33 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 34 | FPAYUNITTYPE | 付款单位类型 | varchar(36) | 36 | ✓ |  |
| 35 | FPAYUNIT | 付款单位 | int | - | ✓ |  |
| 36 | FOTHERCONTACTUNIT | 其他往来单位 | nvarchar(100) | 100 |  |  |
| 37 | FOTHERPAYUNIT | 其他付款单位 | nvarchar(100) | 100 |  |  |
| 38 | FSOURCESYSTEM | 来源系统 | char(1) | 1 | ✓ |  |
| 39 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 40 | FIsSameOrg | 是否相同组织 | char(1) | 1 | ✓ |  |
| 41 | FISINIT | 是否期初单据 | char(1) | 1 | ✓ |  |
| 42 | FDEPARTMENT | 部门 | int | - | ✓ |  |
| 43 | FPAYORGID | 付款组织 | int | - | ✓ |  |
| 44 | FREFUNDAMOUNTFOR_H | 退款金额 | decimal(23,10) | 23 |  |  |
| 45 | FREFUNDAMOUNT_H | 退款金额本位币 | decimal(23,10) | 23 |  |  |
| 46 | FSETTLECUR | 结算币别 | int | - |  |  |
| 47 | FSETTLERATE | 结算汇率 | decimal(23,10) | 23 |  |  |
| 48 | FISFROMALLREFUND | 是否来源于整单退款 | char(1) | 1 | ✓ |  |
| 49 | FREMARK | 备注 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_REFUNDBILL.FID` ← `T_AP_REFUNDBILLSRCENTRY.FID` （Reference_21）
  - `T_AP_REFUNDBILL.FID` ← `T_AP_REFUNDBILLENTRY.FID` （Reference_20）

### 25. `T_AR_RECEIVEBILL` — T_AR_RECEIVEBILL(收款单)

- 字段 **48** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_AR_RECEIVEBILLSRCENTRY.FID; 被引用→T_AR_RECEIVEBILLENTRY.FID |
| 2 | FBILLTYPEID | 单据类型内码 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 5 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 6 | FSALEORGID | 销售组织 | int | - | ✓ |  |
| 7 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 8 | FDEPARTMENT | 部门 | int | - | ✓ |  |
| 9 | FSALEDEPTID | 销售部门 | int | - | ✓ |  |
| 10 | FSALEGROUPID | 销售组 | int | - | ✓ |  |
| 11 | FSALEERID | 销售员 | int | - | ✓ |  |
| 12 | FWRITTENOFFSTATUS | 核销状态 | char(1) | 1 | ✓ |  |
| 13 | FRECEIVEAMOUNTFOR | 应收金额 | decimal(23,10) | 23 |  |  |
| 14 | FRECEIVEAMOUNT | 应收金额本位币 | decimal(23,10) | 23 |  |  |
| 15 | FMAINBOOKCURID | 主账簿本位币内码 | int | - | ✓ |  |
| 16 | FEXCHANGETYPE | 汇率类型内码 | int | - | ✓ |  |
| 17 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 18 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 19 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 20 | FCREATORID | 创建人 | int | - | ✓ |  |
| 21 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 22 | FMODIFIERID | 最新修改人 | int | - | ✓ |  |
| 23 | FMODIFYDATE | 最新修改日期 | datetime | - |  |  |
| 24 | FREALRECAMOUNTFOR | 实收金额 | decimal(23,10) | 23 | ✓ |  |
| 25 | FREALRECAMOUNT | 实收金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 26 | FACCOUNTSYSTEM | 会计核算体系 | int | - | ✓ |  |
| 27 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 28 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 29 | FCANCELLERID | 作废人内码 | int | - |  |  |
| 30 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 31 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 32 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 33 | FPAYUNITTYPE | 付款单位类型 | varchar(36) | 36 | ✓ |  |
| 34 | FPAYUNIT | 付款单位 | int | - | ✓ |  |
| 35 | FOTHERCONTACTUNIT | 其他往来单位 | nvarchar(100) | 100 |  |  |
| 36 | FOTHERPAYUNIT | 其他付款单位 | nvarchar(100) | 100 |  |  |
| 37 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 38 | FCREDITCHECKRESULT | 信用检查结果 | char(1) | 1 | ✓ |  |
| 39 | FIsSameOrg | 是否相同组织 | char(1) | 1 | ✓ |  |
| 40 | FISINIT | 是否期初单据 | char(1) | 1 | ✓ |  |
| 41 | FPAYORGID | 收款组织 | int | - | ✓ |  |
| 42 | FSOURCESYSTEM | 来源系统 | char(1) | 1 | ✓ |  |
| 43 | FCASHSALE | 是否现销 | char(1) | 1 | ✓ |  |
| 44 | FRECAMOUNTFOR | 收款金额 | decimal(23,10) | 23 |  |  |
| 45 | FRECAMOUNT | 收款金额本位币 | decimal(23,10) | 23 |  |  |
| 46 | FSETTLECUR | 结算币别 | int | - |  |  |
| 47 | FSETTLERATE | 结算汇率 | decimal(23,10) | 23 |  |  |
| 48 | FREMARK | 备注 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AR_RECEIVEBILL.FID` ← `T_AR_RECEIVEBILLSRCENTRY.FID` （FK_AR_REC_REFERENCE_AR_REC）
  - `T_AR_RECEIVEBILL.FID` ← `T_AR_RECEIVEBILLENTRY.FID` （FK_AR_REC_REFERENCE_AR_REC）

### 26. `T_AR_REFUNDBILL` — T_AR_REFUNDBILL(收款退款单)

- 字段 **48** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_AR_REFUNDBILLSRCENTRY.FID; 被引用→T_AR_REFUNDBILLENTRY.FID |
| 2 | FBILLTYPEID | 单据类型内码 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 5 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 6 | FSOURCEBILLTYPEID | 源单类型内码 | int | - | ✓ |  |
| 7 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 8 | FSALEDEPTID | 销售部门 | int | - | ✓ |  |
| 9 | FSALEGROUPID | 销售组 | int | - | ✓ |  |
| 10 | FSALEERID | 销售员 | int | - | ✓ |  |
| 11 | FWRITTENOFFSTATUS | 核销状态 | char(1) | 1 | ✓ |  |
| 12 | FSALEORGID | 销售组织内码 | int | - | ✓ |  |
| 13 | FSETTLEORGID | 结算组织内码 | int | - | ✓ |  |
| 14 | FREFUNDTOTALAMOUNTFOR | 退款总金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FMAINBOOKCURRID | 主账簿本位币 | int | - | ✓ |  |
| 16 | FREFUNDTOTALAMOUNT | 退款总金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 17 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 18 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 19 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 20 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 21 | FCREATERID | 创建人 | int | - | ✓ |  |
| 22 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 23 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 24 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 25 | FREALREFUNDAMOUNTFOR | 实退金额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FREALREFUNDAMOUNT | 实退金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 27 | FACCOUNTSYSTEM | 会计核算体系 | int | - | ✓ |  |
| 28 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 29 | FCANCELLERID | 作废人内码 | int | - |  |  |
| 30 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 31 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 32 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 33 | FRECTUNITTYPE | 收款单位类型 | varchar(36) | 36 | ✓ |  |
| 34 | FRECTUNIT | 收款单位 | int | - | ✓ |  |
| 35 | FOTHERCONTACTUNIT | 其他往来单位 | nvarchar(100) | 100 |  |  |
| 36 | FOTHERRECTUNIT | 其他收款单位 | nvarchar(100) | 100 |  |  |
| 37 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 38 | FCREDITCHECKRESULT | 信用检查结果 | char(1) | 1 | ✓ |  |
| 39 | FISINIT | 是否期初单据 | char(1) | 1 | ✓ |  |
| 40 | FDEPARTMENT | 部门 | int | - | ✓ |  |
| 41 | FPAYORGID | 收款组织 | int | - | ✓ |  |
| 42 | FIsSameOrg | 是否相同组织 | char(1) | 1 | ✓ |  |
| 43 | FSOURCESYSTEM | 来源系统 | char(1) | 1 | ✓ |  |
| 44 | FREFUNDAMOUNTFOR_H | 退款金额 | decimal(23,10) | 23 |  |  |
| 45 | FREFUNDAMOUNT_H | 退款金额本位币 | decimal(23,10) | 23 |  |  |
| 46 | FSETTLECUR | 结算币别 | int | - |  |  |
| 47 | FSETTLERATE | 结算汇率 | decimal(23,10) | 23 |  |  |
| 48 | FREMARK | 备注 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AR_REFUNDBILL.FID` ← `T_AR_REFUNDBILLSRCENTRY.FID` （Reference_35）
  - `T_AR_REFUNDBILL.FID` ← `T_AR_REFUNDBILLENTRY.FID` （Reference_34）

### 27. `T_CN_BANKACNT` — T_CN_BANKACNT（银行账号）

- 字段 **34** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBANKACNTID | 银行账号内码 | int | - | ✓ | 被引用→T_CN_BANKACNT_L.FBANKACNTID; 被引用→T_CN_CASHACCESSBILLENTRY.FBANKACNTID |
| 2 | FNUMBER | 银行账号编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FBANKID | 开户银行 | int | - | ✓ |  |
| 4 | FACNTBRANCHNUMBER | 开户银行联行号 | nvarchar(255) | 255 | ✓ |  |
| 5 | FACNTAREACODE | 账户地区码 | nvarchar(255) | 255 | ✓ |  |
| 6 | FADDRESS | 银行地址 | nvarchar(80) | 80 | ✓ |  |
| 7 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 8 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 11 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 13 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 14 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 15 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 16 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 17 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 18 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 19 | FMASTERID | 组织隔离字段 | int | - | ✓ |  |
| 20 | FBANKTYPE | 银行类型 | int | - | ✓ |  |
| 21 | FDISTRICT | 地区 | int | - | ✓ |  |
| 22 | FCITY | 城市 | int | - | ✓ |  |
| 23 | FPROVINCE | 省 | int | - | ✓ |  |
| 24 | FINOROUT | 账户收支属性 | char(1) | 1 | ✓ |  |
| 25 | FSRCBILLID | 源单内码 | int | - |  |  |
| 26 | FINNERACCOUNTID | 内部账户 | int | - | ✓ |  |
| 27 | FISFUNDUP | 资金上划 | char(1) | 1 | ✓ |  |
| 28 | FUPTYPE | 上划方式 | char(1) | 1 | ✓ |  |
| 29 | FUPAMOUNT | 上划金额 | decimal(23,10) | 23 | ✓ |  |
| 30 | FBASEAMOUNT | 留底金额 | decimal(23,10) | 23 | ✓ |  |
| 31 | FMINUPAMOUNT | 最小上划金额 | decimal(23,10) | 23 | ✓ |  |
| 32 | FISCANCEL | 是否销户 | char(1) | 1 | ✓ |  |
| 33 | FISSUPBANK | 支持网银 | char(1) | 1 | ✓ |  |
| 34 | FISDEFAULTBANK | 默认银行账号 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_BANKACNT.FBANKACNTID` ← `T_CN_BANKACNT_L.FBANKACNTID` （多语言关系）
  - `T_CN_BANKACNT.FBANKACNTID` ← `T_CN_CASHACCESSBILLENTRY.FBANKACNTID` （Reference_10）

### 28. `T_CN_BANKSTATESOLUTION` — T_CN_BANKSTATESOLUTION（银行对账单引入方案）

- 字段 **13** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_CN_BANKSTATESLTENTRY.FID; 被引用→T_CN_BANKSTATESOLUTION_L.FID |
| 2 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FCREATORID | 创建人 | int | - | ✓ |  |
| 4 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 5 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 6 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 7 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 8 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 9 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 10 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 11 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 12 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 13 | FISSYSPRESET | 系统预设 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_BANKSTATESOLUTION.FID` ← `T_CN_BANKSTATESLTENTRY.FID` （Reference_65）
  - `T_CN_BANKSTATESOLUTION.FID` ← `T_CN_BANKSTATESOLUTION_L.FID` （Reference_66）

### 29. `T_CN_BANKTOACCOUNT` — T_CN_BANKTOACCOUNT(银行账号对应科目表头)

- 字段 **2** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_BANKTOACCOUNTENTRY.FID; 被引用→T_CN_CASHTOACCOUNTENTRY.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_BANKTOACCOUNT.FID` ← `T_CN_BANKTOACCOUNTENTRY.FID` （FK_CN_BANKTOREQENTRY）
  - `T_CN_BANKTOACCOUNT.FID` ← `T_CN_CASHTOACCOUNTENTRY.FID` （FK_CN_CASHTOREQENTRY）

### 30. `T_CN_BILLPAYSETTLE` — T_CN_BILLPAYSETTLE（应付票据结算单）

- 字段 **30** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_BILLPAYSETTLEENTRY.FID; 被引用→T_CN_BILLPAYOTHER.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 5 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 6 | FBILLBILLNO | 票据流水号 | nvarchar(80) | 80 | ✓ |  |
| 7 | FBILLTYPE | 票据类型 | varchar(20) | 20 | ✓ |  |
| 8 | FBILLNUMBER | 票据号 | nvarchar(80) | 80 | ✓ |  |
| 9 | FSUPPLIERID | 供应商 | int | - | ✓ |  |
| 10 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 11 | FBILLPAYID | 应付票据内码 | int | - | ✓ |  |
| 12 | FSETTLESTATUS | 结算状态 | varchar(20) | 20 | ✓ |  |
| 13 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 14 | FRELATEDBILLID | 关联单据内码 | int | - | ✓ |  |
| 15 | FPAYORGID | 付款组织 | int | - | ✓ |  |
| 16 | FCREATORID | 创建人 | int | - | ✓ |  |
| 17 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 18 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 19 | FMODIFYDATE | 修改日期 | datetime | - | ✓ |  |
| 20 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 21 | FAPPROVEDATE | 审核日期 | datetime | - | ✓ |  |
| 22 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 23 | FCANCELLERID | 作废人内码 | int | - | ✓ |  |
| 24 | FCANCELDATE | 作废日期 | datetime | - | ✓ |  |
| 25 | FIsSameOrg | 是否相同组织 | char(1) | 1 | ✓ |  |
| 26 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 27 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 28 | FMAINBOOKID | 主账簿本位币 | int | - | ✓ |  |
| 29 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 30 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_BILLPAYSETTLE.FID` ← `T_CN_BILLPAYSETTLEENTRY.FID` （Reference_60）
  - `T_CN_BILLPAYSETTLE.FID` ← `T_CN_BILLPAYOTHER.FID` （FK_BILLPAY_BILLPAYOTHER）

### 31. `T_CN_BILLRECEIVABLE` — T_CN_BILLRECEIVABLE（应收票据）

- 字段 **48** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_BILLRECEIVABLEENDORSE.FID; 被引用→T_CN_BILLRECOTHER.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDATE | 业务日期(收票日) | datetime | - | ✓ |  |
| 4 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 5 | FBILLTYPE | 票据类型 | varchar(20) | 20 | ✓ |  |
| 6 | FBILLNUMBER | 票据号 | nvarchar(80) | 80 | ✓ |  |
| 7 | FCUSTOMERID | 客户 | int | - | ✓ |  |
| 8 | FISSUEDATE | 签发日 | datetime | - | ✓ |  |
| 9 | FDUEDATE | 到期日 | datetime | - | ✓ |  |
| 10 | FDRAWER | 出票人 | nvarchar(80) | 80 | ✓ |  |
| 11 | FACCEPTOR | 承兑人 | nvarchar(80) | 80 | ✓ |  |
| 12 | FACCEPTDEALNO | 承兑协议编号 | nvarchar(80) | 80 | ✓ |  |
| 13 | FACCEPTDATE | 承兑日期 | datetime | - | ✓ |  |
| 14 | FREVOCABLE | 可撤销 | smallint | - | ✓ |  |
| 15 | FRECOURSE | 带追索权 | smallint | - | ✓ |  |
| 16 | FSALEORGID | 销售组织 | int | - | ✓ |  |
| 17 | FDEPARTMENTID | 部门 | int | - | ✓ |  |
| 18 | FSALEGROUPID | 销售组 | int | - | ✓ |  |
| 19 | FSALEERID | 销售员 | int | - | ✓ |  |
| 20 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 21 | FPARAMOUNTFOR | 票面金额 | decimal(23,10) | 23 | ✓ |  |
| 22 | FPARLEFTAMOUNTFOR | 票面余额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FPARRATE | 票面利率 | decimal(23,10) | 23 | ✓ |  |
| 24 | FRECBANKACNTID | 收款银行账号 | int | - | ✓ |  |
| 25 | FRECBANKID | 收款银行 | int | - | ✓ |  |
| 26 | FPAYACNTNAME | 付款账户名称 | nvarchar(80) | 80 | ✓ |  |
| 27 | FPAYBANKACNTNO | 付款银行账号 | nvarchar(80) | 80 | ✓ |  |
| 28 | FPAYBANKNAME | 付款银行 | nvarchar(80) | 80 | ✓ |  |
| 29 | FPAYBANKADDRESS | 付款银行地址 | nvarchar(255) | 255 | ✓ |  |
| 30 | FMAINBOOKCURID | 主账薄本位币 | int | - | ✓ |  |
| 31 | FEXCHANGETYPEID | 汇率类型 | int | - | ✓ |  |
| 32 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 33 | FPARAMOUNT | 票面金额(本位币) | decimal(23,10) | 23 | ✓ |  |
| 34 | FCOMMENT | 备注 | nvarchar(255) | 255 | ✓ |  |
| 35 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 36 | FPAYMENTPERIOD | 付款期限(天) | int | - | ✓ |  |
| 37 | FSETTLESTATUS | 结算状态 | varchar(20) | 20 | ✓ |  |
| 38 | FDUEAMOUNTFOR | 到期金额 | decimal(23,10) | 23 | ✓ |  |
| 39 | FDUEAMOUNT | 到期金额(本位币) | decimal(23,10) | 23 | ✓ |  |
| 40 | FTRADEAMOUNTFOR | 交易金额 | decimal(23,10) | 23 | ✓ |  |
| 41 | FTRADEAMOUNT | 交易金额(本位币) | decimal(23,10) | 23 | ✓ |  |
| 42 | FPAYORGID | 收款组织 | int | - | ✓ |  |
| 43 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 44 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 45 | FREVOCABLENEW | 可撤销NEW | char(1) | 1 | ✓ |  |
| 46 | FRECOURSENEW | 带追索权NEW | char(1) | 1 | ✓ |  |
| 47 | FISPLEDGE | 是否质押 | char(1) | 1 | ✓ |  |
| 48 | FISTRUST | 是否托管 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_BILLRECEIVABLE.FID` ← `T_CN_BILLRECEIVABLEENDORSE.FID` （Reference_28）
  - `T_CN_BILLRECEIVABLE.FID` ← `T_CN_BILLRECOTHER.FID` （FK_BILLRECOTHER-REC）

### 32. `T_FA_ACCEPTANCE` — T_FA_ACCEPTANCE(资产验收单表)

- 字段 **18** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_ACCEPTANCE_L.FID; 被引用→T_FA_ACCEPTASSET.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | nvarchar(36) | 36 | ✓ |  |
| 4 | FACCEPTDATE | 验收日期 | datetime | - |  |  |
| 5 | FACCEPTORGID | 验收组织 | int | - | ✓ |  |
| 6 | FACCEPTDEPTID | 验收部门 | int | - |  |  |
| 7 | FACCEPOERID | 验收人 | int | - |  |  |
| 8 | FSUPPLIERID | 供应商 | int | - |  |  |
| 9 | FCREATORID | 创建人 | int | - |  |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 11 | FMODIFIERID | 修改人 | int | - |  |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 13 | FAPPROVERID | 审核人 | int | - |  |  |
| 14 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 15 | FCANCELLERID | 作废人 | int | - |  |  |
| 16 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 17 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 18 | FCANCELSTATUS | 作废状态 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_ACCEPTANCE.FID` ← `T_FA_ACCEPTANCE_L.FID` （FK_FA_ACCEPTANCE_L）
  - `T_FA_ACCEPTANCE.FID` ← `T_FA_ACCEPTASSET.FID` （FK_FA_ACCEPTASSET）

### 33. `T_FA_ALTERMODEGROUP` — T_FA_ALTERMODEGROUP(变动方式分组)

- 字段 **7** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_ALTERMODEGROUP_L.FID; 被引用→T_FA_ALTERMODE.FGroup |
| 2 | FFULLPARENTID | 全内码 | varchar(500) | 500 | ✓ |  |
| 3 | FGROUPID | 分组内码 | varchar(36) | 36 | ✓ |  |
| 4 | FPARENTID | 上级内码 | int | - | ✓ |  |
| 5 | FNUMBER | 分组编码 | nvarchar(100) | 100 | ✓ |  |
| 6 | FLEFT | 左节点 | int | - | ✓ |  |
| 7 | FRIGHT | 右节点 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_ALTERMODEGROUP.FID` ← `T_FA_ALTERMODEGROUP_L.FID` （ALTERMODEGROUP_L）
  - `T_FA_ALTERMODEGROUP.FID` ← `T_FA_ALTERMODE.FGroup` （REF_ALTERMODETYPE）

### 34. `T_FA_ASSETTYPEGROUP` — T_FA_ASSETTYPEGROUP(资产类别组)

- 字段 **7** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_ASSETTYPEGROUP_L.FID; 被引用→T_FA_ASSETTYPE.FGROUP |
| 2 | FNUMBER | 资产类别分组编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FFULLPARENTID | 全内码 | varchar(500) | 500 | ✓ |  |
| 4 | FGROUPID | 分组内码 | varchar(36) | 36 | ✓ |  |
| 5 | FPARENTID | 上级内码 | int | - | ✓ |  |
| 6 | FLEFT | 左节点 | int | - | ✓ |  |
| 7 | FRIGHT | 右节点 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_ASSETTYPEGROUP.FID` ← `T_FA_ASSETTYPEGROUP_L.FID` （FK_FA_ASSETTYPEGROUP_L）
  - `T_FA_ASSETTYPEGROUP.FID` ← `T_FA_ASSETTYPE.FGROUP` （FK_FA_ASSETTYPE）

### 35. `T_FA_COUNTINGREPORT` — T_FA_COUNTINGREPORT(资产盘点表)

- 字段 **18** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_COUNTINGREPORT_L.FID; 被引用→T_FA_COUNTINGRPTENTRY.FID |
| 2 | FBillNo | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FInventSchemeId | 盘点方案内码 | int | - | ✓ |  |
| 4 | FAssetOrgId | 资产组织 | int | - | ✓ |  |
| 5 | FInventUser | 盘点使用人 | char(1) | 1 | ✓ |  |
| 6 | FInventUseDept | 盘点使用部门 | char(1) | 1 | ✓ |  |
| 7 | FInventPosition | 盘点资产位置 | char(1) | 1 | ✓ |  |
| 8 | FPositionFullName | 资产位置显示全称 | char(1) | 1 | ✓ |  |
| 9 | FCREATORID | 创建人 | int | - |  |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 11 | FMODIFIERID | 修改人 | int | - |  |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 13 | FAPPROVERID | 审核人 | int | - |  |  |
| 14 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 15 | FCANCELLERID | 作废人 | int | - |  |  |
| 16 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 17 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 18 | FCANCELSTATUS | 作废状态 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_COUNTINGREPORT.FID` ← `T_FA_COUNTINGREPORT_L.FID` （FK_FA_COUNTINGREPORT_L）
  - `T_FA_COUNTINGREPORT.FID` ← `T_FA_COUNTINGRPTENTRY.FID` （FK_FA_COUNTINGRPTENTRY）

### 36. `T_FA_DELIVERY` — T_FA_DELIVERY(资产调出单表)

- 字段 **25** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_DELIVERYASSET.FID; 被引用→T_FA_DELIVERY_L.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | int | - | ✓ |  |
| 4 | FEXPASSETORGID | 调出资产组织 | int | - | ✓ |  |
| 5 | FEXPOWNERORGID | 调出货主组织 | int | - | ✓ |  |
| 6 | FIMPASSETORGID | 调入资产组织 | int | - | ✓ |  |
| 7 | FIMPOWNERORGID | 调入货主组织 | int | - | ✓ |  |
| 8 | FTRANSCURRENCYID | 调拨币种 | int | - | ✓ |  |
| 9 | FALLAMOUNT | 调拨价格 | decimal(23,10) | 23 | ✓ |  |
| 10 | FEXPDATE | 调出日期 | datetime | - |  |  |
| 11 | FIMPCHECK | 调入确认 | char(1) | 1 |  |  |
| 12 | FIMPBILLNO | 调入单号 | nvarchar(30) | 30 |  |  |
| 13 | FTRANSFERTYPE | 调拨类型 | char(1) | 1 |  |  |
| 14 | FISDISPOSE | 已处置 | char(1) | 1 |  |  |
| 15 | FCREATORID | 创建人 | int | - |  |  |
| 16 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 17 | FMODIFIERID | 修改人 | int | - |  |  |
| 18 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 19 | FAPPROVERID | 审核人 | int | - |  |  |
| 20 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 21 | FCANCELLERID | 作废人 | int | - |  |  |
| 22 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 23 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 24 | FCANCELSTATUS | 作废状态 | char(1) | 1 |  |  |
| 25 | FIOSBIZTYPEID | 跨组织业务类型 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_DELIVERY.FID` ← `T_FA_DELIVERYASSET.FID` （FK_FA_DELIVERYASSET）
  - `T_FA_DELIVERY.FID` ← `T_FA_DELIVERY_L.FID` （FK_FA_DELIVERY_L）

### 37. `T_FA_DEPRMETHOD` — T_FA_DEPRMETHOD(折旧方法）

- 字段 **18** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_DEPRMETHODENTRY.FID; 被引用→T_FA_DEPRMETHOD_L.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 4 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FAPPROVERID | 审核人 | int | - |  |  |
| 10 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 11 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 12 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 13 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 14 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 15 | FISSYSPRESET | 系统预置 | char(1) | 1 |  |  |
| 16 | FMASTERID | 组织隔离字段 | int | - |  |  |
| 17 | FDEPROPTION | 折旧依据 | char(1) | 1 |  |  |
| 18 | FCALCWAY | 剩余年限计算方法 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_DEPRMETHOD.FID` ← `T_FA_DEPRMETHODENTRY.FID` （FK_FA_DEPRMETHODENTRY）
  - `T_FA_DEPRMETHOD.FID` ← `T_FA_DEPRMETHOD_L.FID` （FK_FA_DEPRMETHOD_L）

### 38. `T_FA_DISPOSAL` — T_FA_DISPOSAL(资产处置单)

- 字段 **20** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_DISPOSALENTRY.FID; 被引用→T_FA_DISPOSAL_L.FID |
| 2 | FBILLNO | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | nvarchar(36) | 36 | ✓ |  |
| 4 | FOWNERORGID | 货主组织 | int | - | ✓ |  |
| 5 | FDISPOSEMETHOD | 处置方式 | int | - | ✓ |  |
| 6 | FSOURCEBILLID | 源单内码 | int | - | ✓ |  |
| 7 | FSOURCETYPE | 单据来源方式 | char(1) | 1 | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - |  |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FMODIFIERID | 修改人 | int | - |  |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 13 | FAPPROVERID | 审核人 | int | - |  |  |
| 14 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 15 | FCANCELSTATUS | 作废状态 | char(1) | 1 |  |  |
| 16 | FCANCELLERID | 作废人 | int | - |  |  |
| 17 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 18 | FASSETORGID | 资产组织 | int | - |  |  |
| 19 | FPERIODENDDATE | 业务日期 | datetime | - |  |  |
| 20 | FSCANPOINT | 扫描点 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_DISPOSAL.FID` ← `T_FA_DISPOSALENTRY.FID` （FK_FA_DISPOSALENTRY）
  - `T_FA_DISPOSAL.FID` ← `T_FA_DISPOSAL_L.FID` （FK_FA_DISPOSAL_L）

### 39. `T_FA_REQUISITION` — T_FA_REQUISITION(资产申请单)

- 字段 **19** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_REQUISITION_L.FID; 被引用→T_FA_REQUISITIONENTRY.FID |
| 2 | FBILLNO | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | nvarchar(36) | 36 | ✓ |  |
| 4 | FREQDATE | 申请日期 | datetime | - |  |  |
| 5 | FAPPLICATIONORGID | 需求组织 | int | - | ✓ |  |
| 6 | FPLANUSEDATE | 拟使用日期 | datetime | - | ✓ |  |
| 7 | FAPPLICATIONDEPTID | 需求部门 | int | - |  |  |
| 8 | FAPPLICANT | 需求人 | int | - |  |  |
| 9 | FPOSTID | 岗位 | int | - |  |  |
| 10 | FCREATORID | 创建人 | int | - |  |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FMODIFIERID | 修改人 | int | - |  |  |
| 13 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 14 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 15 | FAPPROVERID | 审核人 | int | - |  |  |
| 16 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 17 | FCANCELSTATUS | 作废状态 | char(1) | 1 |  |  |
| 18 | FCANCELLERID | 作废人 | int | - |  |  |
| 19 | FCANCELDATE | 作废日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_REQUISITION.FID` ← `T_FA_REQUISITION_L.FID` （FK_FA_REQUISITION_L）
  - `T_FA_REQUISITION.FID` ← `T_FA_REQUISITIONENTRY.FID` （FK_FA_REQENTRY）

### 40. `T_FA_STATUSGROUP` — T_FA_STATUSGROUP(资产状态组)

- 字段 **3** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_STATUSGROUP_L.FID; 被引用→T_FA_STATUS.FPARENTID |
| 2 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FISSYSPRESET | 系统预置 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_STATUSGROUP.FID` ← `T_FA_STATUSGROUP_L.FID` （FK_FA_STATUSGROUP_L）
  - `T_FA_STATUSGROUP.FID` ← `T_FA_STATUS.FPARENTID` （Reference_15）

### 41. `T_GL_AUTOTRANSFER` — T_GL_AUTOTRANSFER(自动转账主表)

- 字段 **10** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTRANSFERID | 内码 | int | - | ✓ | 被引用→T_GL_AUTOTRANSFER_L.FTRANSFERID; 被引用→T_GL_AUTOTRANSFERENTRY.FTRANSFERID |
| 2 | FBILLNO | 编码 | varchar(30) | 30 |  |  |
| 3 | FBOOKID | 账簿内码 | int | - |  |  |
| 4 | FTRANSFERTYPE | 转账类型 | char(1) | 1 |  |  |
| 5 | FVOUCHERGROUPID | 凭证字 | int | - | ✓ |  |
| 6 | FPERIODRANGE | 转账期间 | nvarchar(40) | 40 |  |  |
| 7 | FLASTDATE | 最近一次转账时间 | datetime | - |  |  |
| 8 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 9 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 10 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_GL_AUTOTRANSFER.FTRANSFERID` ← `T_GL_AUTOTRANSFER_L.FTRANSFERID` （Reference_76）
  - `T_GL_AUTOTRANSFER.FTRANSFERID` ← `T_GL_AUTOTRANSFERENTRY.FTRANSFERID` （Reference_77）

### 42. `T_FA_PICKINGENTRY` — T_FA_PICKINGENTRY(资产领用单-单据体)

- 字段 **12** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK; 被引用→T_FA_PICKINGENTRY_L.FENTRYID |
| 2 | FSEQ | 序号 | int | - | ✓ |  |
| 3 | FASSETNUMBER | 资产编码 | nvarchar(80) | 80 |  |  |
| 4 | FID | 资产领用单内码 | int | - |  | PK; FK→T_FA_PICKING.FID |
| 5 | FASSETID | 卡片内码 | int | - |  | FK→T_FA_CARD.FAlterID |
| 6 | FQTY | 领用数量 | decimal(19,6) | 19 |  |  |
| 7 | FBACKQTY | 退回数量 | decimal(19,6) | 19 |  |  |
| 8 | FCANBACKQTY | 可退回数量 | decimal(19,6) | 19 |  |  |
| 9 | FPICKINGDEPTID | 领用部门 | int | - |  |  |
| 10 | FPICKINGEMPID | 领用人 | int | - |  |  |
| 11 | FUNITID | 计量单位 | int | - |  |  |
| 12 | FSOURCEBILLNO | 单据编号 | nvarchar(80) | 80 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_PICKINGENTRY.FENTRYID` ← `T_FA_PICKINGENTRY_L.FENTRYID` （REF_PICKINGENTRY_PICKINGENTRY_L）
- ⬇️ 引用（作为子表）：
  - `T_FA_PICKINGENTRY.FID` → `T_FA_PICKING.FID` （REF_PICKING_PICKINGENTRY）
  - `T_FA_PICKINGENTRY.FASSETID` → `T_FA_CARD.FAlterID` （REF_Picking_Card）

### 43. `T_AP_BillingMatchLogEntry` — T_AP_BillingMatchLogEntry(应付开票核销表分录)

- 字段 **60** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK; 被引用→T_AP_BillingMatchLogEntry_T.FENTRYID |
| 2 | FID | 核销表内码 | int | - | ✓ | PK |
| 3 | FSOURCETYPE | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FSRCBILLNO | 单据编号 | nvarchar(80) | 80 |  |  |
| 5 | FSRCBILLID | 单据内码 | int | - | ✓ | FK→T_AP_BillingMatchLog.FID |
| 6 | FSRCSEQ | 明细序号 | int | - | ✓ |  |
| 7 | FSRCROWID | 明细内码 | int | - | ✓ |  |
| 8 | FCONTACTUNITTYPE | 往来单位类别 | varchar(36) | 36 |  |  |
| 9 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 10 | FOTHERCONTACTUNIT | 其他往来单位 | varchar(100) | 100 | ✓ |  |
| 11 | FACCTSYSTEMID | 核算体系 | int | - | ✓ |  |
| 12 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 13 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 14 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 15 | FBUSINESSORGID | 业务组织 | int | - | ✓ |  |
| 16 | FBUSINESSDEPTID | 业务部门 | int | - | ✓ |  |
| 17 | FBUSINESSERID | 业务员 | int | - | ✓ |  |
| 18 | FSRCDATE | 业务日期 | datetime | - |  |  |
| 19 | FMATERIALID | 物料 | int | - | ✓ |  |
| 20 | FBASICUNITID | 基本单位 | int | - | ✓ |  |
| 21 | FBASICUNITQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 22 | FBILLAMOUNTFOR | 金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 23 | FCUROPENAMOUNTFOR | 本次开票核销金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FCUROPENQTY | 本次开票核销数量 | decimal(23,10) | 23 | ✓ |  |
| 25 | FOPENAMOUNTFOR | 已开票核销金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 26 | FOPENQTY | 已开票核销数量 | decimal(23,10) | 23 | ✓ |  |
| 27 | FNOTOPENAMOUNTFOR | 未开票核销金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 28 | FNOTOPENQTY | 未开票核销数量 | decimal(23,10) | 23 | ✓ |  |
| 29 | FVERIFYSUBSEQ | 顺序号 | int | - | ✓ |  |
| 30 | FTargetBillTypeId | 目标单据类型 | varchar(36) | 36 | ✓ |  |
| 31 | FTargetEntryId | 目标单分录内码 | int | - | ✓ |  |
| 32 | FSourceFromId | 业务对象 | varchar(36) | 36 | ✓ |  |
| 33 | FTargetFromId | 目标业务对象 | varchar(36) | 36 | ✓ |  |
| 34 | FIsAdiBill | 是否产生调整单 | char(1) | 1 | ✓ |  |
| 35 | FBillConfigId | 核销借贷单据配置内码 | int | - | ✓ |  |
| 36 | FExpenseId | 费用项目 | int | - | ✓ |  |
| 37 | FBUSINESSGROUPID | 业务组 | int | - | ✓ |  |
| 38 | FEXCHANGETYPE | 汇率类型内码 | int | - | ✓ |  |
| 39 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 40 | FLOCALCURRID | 本位币 | int | - | ✓ |  |
| 41 | FTargetBillNO | 目标单据编号 | nvarchar(80) | 80 |  |  |
| 42 | FTargetBillID | 目标单据内码 | int | - | ✓ |  |
| 43 | FTargetBillSEQ | 目标明细序号 | int | - | ✓ |  |
| 44 | FIsWriteAmount | 是否需要反写 | char(1) | 1 | ✓ |  |
| 45 | FBUYIVQTY | 采购发票数量 | decimal(23,10) | 23 | ✓ |  |
| 46 | FEntryTaxRate | 税率 | decimal(23,10) | 23 | ✓ |  |
| 47 | FINCLUDECOST | 计入成本 | char(1) | 1 | ✓ |  |
| 48 | FHadMatchAmountFor | 已开票金额（下推审核反写、核销反写） | decimal(23,10) | 23 | ✓ |  |
| 49 | FTheMatchNoTaxAmount | 本次核销不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 50 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 51 | FLOT | 批号 | int | - | ✓ |  |
| 52 | FPAYORGID | 收付组织 | int | - | ✓ |  |
| 53 | FLOT_Text | 批号文本 | nvarchar(255) | 255 | ✓ |  |
| 54 | FISTAXINCOST | 税额计入成本 | char(1) | 1 | ✓ |  |
| 55 | FGenBillTypeID | 核销单据生成方式 | int | - |  |  |
| 56 | FPAYCONDITON | 收付款条件 | varchar(10) | 10 |  |  |
| 57 | FCURDIFFAMOUNT | 本次核销差异金额 | decimal(23,10) | 23 | ✓ |  |
| 58 | FCURDIFFALLAMOUNT | 本次价税合计差异金额 | decimal(23,10) | 23 | ✓ |  |
| 59 | FCUROPENAMOUNT | 本次开票核销金额(本位币) | decimal(23,10) | 23 | ✓ |  |
| 60 | FISPRICEEXCLUDETAX | 价外税 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_BillingMatchLogEntry.FENTRYID` ← `T_AP_BillingMatchLogEntry_T.FENTRYID` （Reference_81）
- ⬇️ 引用（作为子表）：
  - `T_AP_BillingMatchLogEntry.FSRCBILLID` → `T_AP_BillingMatchLog.FID` （Reference_80）

### 44. `T_AP_PAYBILLENTRY` — T_AP_PAYBILLENTRY(付款单明细)

- 字段 **36** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_AP_ASSPURCHASEORDER.? |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AP_PAYBILL.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSETTLETYPEID | 结算方式内码 | int | - | ✓ |  |
| 5 | FACCOUNTID | 账号 | int | - | ✓ |  |
| 6 | FPAYTOTALAMOUNTFOR | 应付金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FPAYTOTALAMOUNT | 应付金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 8 | FSETTLEPAYAMOUNTFOR | 折后金额金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FSETTLEPAYAMOUNT | 折后金额金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 10 | FSETTLEDISTAMOUNTFOR | 折扣金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FSETTLEDISTAMOUNT | 折扣金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCASHACCOUNT | 现金账号 | int | - | ✓ |  |
| 13 | FINNERACCOUNTID | 内部账号 | int | - | ✓ |  |
| 14 | FOPPOSITEBANKNAME | 对方开户行 | nvarchar(80) | 80 | ✓ |  |
| 15 | FOPPOSITEBANKACCOUNT | 对方银行账号 | nvarchar(80) | 80 |  |  |
| 16 | FOPPOSITECCOUNTNAME | 对方账号名称 | nvarchar(80) | 80 |  |  |
| 17 | FWRITTENOFFSTATUS | 核销状态 | char(1) | 1 | ✓ |  |
| 18 | FWRITTENOFFAMOUNTFOR | 已核销金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FCOMMENT | 备注 | nvarchar(255) | 255 |  |  |
| 20 | FHANDLINGCHARGEFOR | 手续费 | decimal(23,10) | 23 | ✓ |  |
| 21 | FHANDLINGCHARGE | 手续费本位币 | decimal(23,10) | 23 | ✓ |  |
| 22 | FPAYITEMTYPE | 预付款项目类型 | nvarchar(36) | 36 |  |  |
| 23 | FPAYITEM | 预付付项目 | nvarchar(30) | 30 |  |  |
| 24 | FPURCHASEORDERID | 采购订单FID | int | - |  |  |
| 25 | FREALPAYAMOUNTFOR | 实付金额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FREALPAYAMOUNT | 实付金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 27 | FASSTOTALAMOUNTFOR | 关联总金额 | decimal(23,10) | 23 | ✓ |  |
| 28 | FASSAMOUNTFOR | 关联金额 | decimal(23,10) | 23 | ✓ |  |
| 29 | FASSBILLNO | 关联单据编号 | nvarchar(30) | 30 | ✓ |  |
| 30 | FBLEND | 勾兑 | char(1) | 1 | ✓ |  |
| 31 | FSETTLENO | 结算号 | nvarchar(80) | 80 | ✓ |  |
| 32 | FPURPOSEID | 收付款用途 | int | - | ✓ |  |
| 33 | FCOSTID | 费用项目 | int | - | ✓ |  |
| 34 | FREFUNDAMOUNT | 退款关联金额 | decimal(23,10) | 23 | ✓ |  |
| 35 | FPAYAMOUNTFOR_E | 付款金额 | decimal(23,10) | 23 |  |  |
| 36 | FPAYAMOUNT_E | 付款金额本位币 | decimal(23,10) | 23 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_PAYBILLENTRY.FENTRYID` ← `T_AP_ASSPURCHASEORDER.?` （Reference_46）
- ⬇️ 引用（作为子表）：
  - `T_AP_PAYBILLENTRY.FID` → `T_AP_PAYBILL.FID` （FK_AP_PAY_REFERENCE_AP_PAY）

### 45. `T_AP_PAYMatchLogENTRY` — T_AP_PAYMatchLogENTRY(应付付款核销表分录)

- 字段 **49** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPURPOSEID | 收付款用途 | int | - | ✓ |  |
| 2 | FENTRYID | 分录ID | int | - | ✓ | PK; 被引用→T_AP_PAYMatchLogENTRY_T.FENTRYID |
| 3 | FID | 核销表内码 | int | - | ✓ | PK |
| 4 | FSOURCETYPE | 单据类型 | varchar(36) | 36 | ✓ |  |
| 5 | FSRCBILLNO | 单据编号 | nvarchar(80) | 80 |  |  |
| 6 | FSRCBILLID | 单据内码 | int | - | ✓ | FK→T_AP_PAYMatchLog.FID |
| 7 | FSRCSEQ | 单据付款计划序号 | int | - | ✓ |  |
| 8 | FSRCROWID | 单据付款计划ID | int | - | ✓ |  |
| 9 | FCONTACTUNITTYPE | 往来单位类别 | varchar(36) | 36 |  |  |
| 10 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 11 | FOTHERCONTACTUNIT | 其他往来单位 | varchar(100) | 100 | ✓ |  |
| 12 | FACCTSYSTEMID | 核算体系 | int | - | ✓ |  |
| 13 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 14 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 15 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 16 | FBUSINESSORGID | 业务组织 | int | - | ✓ |  |
| 17 | FBUSINESSDEPTID | 业务部门 | int | - | ✓ |  |
| 18 | FBUSINESSERID | 业务员 | int | - | ✓ |  |
| 19 | FSRCDATE | 业务日期 | datetime | - |  |  |
| 20 | FPLANAMOUNTFOR | 表体计划金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 21 | FCURWRITTENOFFAMOUNTFOR | 本次核销金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 22 | FWRITTENOFFAMOUNTFOR | 表体计划已核销金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 23 | FNOTWRITTENOFFAMOUNTFOR | 表体计划未核销金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 24 | FVERIFYSUBSEQ | 顺序号 | int | - | ✓ |  |
| 25 | FTargetBillTypeId | 目标单据类型 | varchar(36) | 36 | ✓ |  |
| 26 | FTargetEntryId | 目标单分录内码 | int | - | ✓ |  |
| 27 | FSourceFromId | 业务对象 | varchar(36) | 36 | ✓ |  |
| 28 | FTargetFromId | 目标业务对象 | varchar(36) | 36 | ✓ |  |
| 29 | FIsAdiBill | 是否产生调整单 | char(1) | 1 | ✓ |  |
| 30 | FBillConfigId | 核销借贷单据配置内码 | int | - | ✓ |  |
| 31 | FBUSINESSGROUPID | 业务组 | int | - | ✓ |  |
| 32 | FEXCHANGETYPE | 汇率类型内码 | int | - | ✓ |  |
| 33 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 34 | FLOCALCURRID | 本位币 | int | - | ✓ |  |
| 35 | FTargetBillNO | 目标单据编号 | nvarchar(80) | 80 |  |  |
| 36 | FTargetBillID | 目标单据内码 | int | - | ✓ |  |
| 37 | FTargetBillSEQ | 目标明细序号 | int | - | ✓ |  |
| 38 | FIsWriteAmount | 是否需要反写 | char(1) | 1 | ✓ |  |
| 39 | FPrepaidEntryId | 预收预付对应订单的内码 | int | - | ✓ |  |
| 40 | FPrepaidTablenName | 预收预付对应订单表 | nvarchar(30) | 30 | ✓ |  |
| 41 | FPAYORGID | 收付组织 | int | - | ✓ |  |
| 42 | FGenBillTypeID | 核销单据生成方式 | int | - |  |  |
| 43 | FCURWRITTENOFFAMOUNT | 本次核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 44 | FWRITTENOFFAMOUNT | 已核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 45 | FNOTWRITTENOFFAMOUNT | 未核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 46 | FPLANAMOUNT | 应付金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 47 | FMatchFag | 核销记录匹配标识 | varchar(30) | 30 | ✓ |  |
| 48 | FMatchRecordAmount | 核销记录的核销金额 | decimal(23,10) | 23 | ✓ |  |
| 49 | FBILLWRITTENOFFAMOUNT | 单据上已核销金额本位币 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_PAYMatchLogENTRY.FENTRYID` ← `T_AP_PAYMatchLogENTRY_T.FENTRYID` （Reference_99）
- ⬇️ 引用（作为子表）：
  - `T_AP_PAYMatchLogENTRY.FSRCBILLID` → `T_AP_PAYMatchLog.FID` （Reference_98）

### 46. `T_AR_RECEIVEBILLENTRY` — T_AR_RECEIVEBILLENTRY(收款单明细)

- 字段 **38** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_AR_ASSSALESORDER.? |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AR_RECEIVEBILL.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSETTLETYPEID | 结算方式内码 | int | - | ✓ |  |
| 5 | FSETTLERECAMOUNTFOR | 折后金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FSETTLERECAMOUNT | 折后金额本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FSETTLEDISTAMOUNTFOR | 折扣金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FSETTLEDISTAMOUNT | 折扣金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 9 | FRECTOTALAMOUNTFOR | 应收金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FRECTOTALAMOUNT | 应收金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 11 | FACCOUNTID | 账号 | int | - | ✓ |  |
| 12 | FINNERACCOUNTID | 内部账号 | int | - | ✓ |  |
| 13 | FCASHACCOUNT | 现金账号 | int | - | ✓ |  |
| 14 | FOPPOSITEBANKNAME | 对方开户行 | nvarchar(80) | 80 | ✓ |  |
| 15 | FOPPOSITEBANKACCOUNT | 对方银行账号 | nvarchar(80) | 80 |  |  |
| 16 | FOPPOSITECCOUNTNAME | 对方账号名称 | nvarchar(80) | 80 |  |  |
| 17 | FWRITTENOFFSTATUS | 核销状态 | char(1) | 1 | ✓ |  |
| 18 | FWRITTENOFFAMOUNTFOR | 已核销金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FCOMMENT | 备注 | nvarchar(255) | 255 |  |  |
| 20 | FRECEIVEITEMTYPE | 预收项目类型 | nvarchar(36) | 36 |  |  |
| 21 | FRECEIVEITEM | 预收收项目 | nvarchar(30) | 30 |  |  |
| 22 | FSALEORDERID | 销售订单ID | int | - |  |  |
| 23 | FHANDLINGCHARGEFOR | 手续费 | decimal(23,10) | 23 | ✓ |  |
| 24 | FHANDLINGCHARGE | 手续费本位币 | decimal(23,10) | 23 | ✓ |  |
| 25 | FREALRECAMOUNTFOR | 实收金额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FREALRECAMOUNT | 实收金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 27 | FASSTOTALAMOUNTFOR | 关联总金额 | decimal(23,10) | 23 | ✓ |  |
| 28 | FASSAMOUNTFOR | 关联金额 | decimal(23,10) | 23 | ✓ |  |
| 29 | FASSBILLNO | 关联单据编号 | nvarchar(30) | 30 | ✓ |  |
| 30 | FOVERUNDERAMOUNTFOR | 长短款 | decimal(23,10) | 23 | ✓ |  |
| 31 | FBLEND | 勾兑 | char(1) | 1 | ✓ |  |
| 32 | FSETTLENO | 结算号 | nvarchar(80) | 80 | ✓ |  |
| 33 | FPURPOSEID | 收付款用途 | int | - | ✓ |  |
| 34 | FOVERUNDERAMOUNT | 长短款本位币 | decimal(23,10) | 23 | ✓ |  |
| 35 | FREFUNDAMOUNT | 退款关联金额 | decimal(23,10) | 23 | ✓ |  |
| 36 | FRECAMOUNTFOR_E | 收款金额 | decimal(23,10) | 23 |  |  |
| 37 | FRECAMOUNT_E | 收款金额本位币 | decimal(23,10) | 23 |  |  |
| 38 | FTOPAYMENTAMOUNTFOR | 保证金转货款金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AR_RECEIVEBILLENTRY.FENTRYID` ← `T_AR_ASSSALESORDER.?` （Reference_47）
- ⬇️ 引用（作为子表）：
  - `T_AR_RECEIVEBILLENTRY.FID` → `T_AR_RECEIVEBILL.FID` （FK_AR_REC_REFERENCE_AR_REC）

### 47. `T_CN_INITNOTREACHENTRY` — T_CN_INITNOTREACHENTRY（期初未达明细）

- 字段 **12** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_CN_INITNOTREACHENTRY_L.FENTRYID |
| 2 | FID | 期初未达内码 | int | - | ✓ | PK; FK→T_CN_INITNOTREACH.FID |
| 3 | FBLEND | 勾兑 | char(1) | 1 | ✓ |  |
| 4 | FEXPLANATION | 摘要 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 6 | FDEBITAMOUNT | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FCREDITAMOUNT | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 9 | FSETTLENO | 结算号 | nvarchar(80) | 80 | ✓ |  |
| 10 | FOPPOSITEBANKACNTNO | 对方银行账号 | nvarchar(80) | 80 | ✓ |  |
| 11 | FOPPOSITEBANKNAME | 对方银行名称 | nvarchar(80) | 80 | ✓ |  |
| 12 | FOPPOSITECCOUNTNAME | 对方账号名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_INITNOTREACHENTRY.FENTRYID` ← `T_CN_INITNOTREACHENTRY_L.FENTRYID` （Reference_32）
- ⬇️ 引用（作为子表）：
  - `T_CN_INITNOTREACHENTRY.FID` → `T_CN_INITNOTREACH.FID` （Reference_2）

### 48. `T_CN_PARVALUEENTRY` — T_CN_PARVALUEENTRY（现金面值表体）

- 字段 **4** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_CN_PARVALUEENTRY_L.FENTRYID |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_PARVALUE.FID |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_PARVALUEENTRY.FENTRYID` ← `T_CN_PARVALUEENTRY_L.FENTRYID` （Reference_17）
- ⬇️ 引用（作为子表）：
  - `T_CN_PARVALUEENTRY.FID` → `T_CN_PARVALUE.FID` （Reference_16）

### 49. `T_FA_ACCEPTASSET` — T_FA_ACCEPTASSET(验收单资产明细表)

- 字段 **15** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 资产明细分录内码 | int | - | ✓ | PK; 被引用→T_FA_ACCEPTASSET_L.FENTRYID |
| 2 | FID | 验收单内码 | int | - | ✓ | PK; FK→T_FA_ACCEPTANCE.FID |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FMATERIALID | 资产（物料）内码 | int | - | ✓ |  |
| 5 | FUNITID | 单位 | int | - | ✓ |  |
| 6 | FQTY | 验收数量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FISMAINDEVICE | 是否主体设备 | char(1) | 1 |  |  |
| 8 | FSOURCEBILLTYPE | 源单类型 | nvarchar(36) | 36 |  |  |
| 9 | FSOURCEBILLNO | 源单编号 | nvarchar(30) | 30 |  |  |
| 10 | FCURRENCYID | 结算币别 | int | - |  |  |
| 11 | FPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 12 | FTAXRATE | 税率 | decimal(19,6) | 19 |  |  |
| 13 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 |  |  |
| 14 | FAMOUNT | 金额 | decimal(23,10) | 23 |  |  |
| 15 | FALLAMOUNT | 价税合计 | decimal(23,10) | 23 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_ACCEPTASSET.FENTRYID` ← `T_FA_ACCEPTASSET_L.FENTRYID` （FK_FA_ACCEPTASSET_L）
- ⬇️ 引用（作为子表）：
  - `T_FA_ACCEPTASSET.FID` → `T_FA_ACCEPTANCE.FID` （FK_FA_ACCEPTASSET）

### 50. `T_FA_ALTERMODE` — T_FA_ALTERMODE(变动方式)

- 字段 **20** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_ALTERMODE_L.FID |
| 2 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FMASTERID | 组织隔离字段 | int | - | ✓ |  |
| 4 | FGroup | 变动方式分组 | int | - | ✓ | FK→T_FA_ALTERMODEGROUP.FID |
| 5 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 6 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 7 | FCREATORID | 创建人 | int | - |  |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 9 | FMODIFIERID | 修改人 | int | - |  |  |
| 10 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 11 | FAPPROVERID | 审核人 | int | - |  |  |
| 12 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 13 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 14 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 15 | FUSEORGID | 使用组织 | int | - |  |  |
| 16 | FCREATEORGID | 创建组织 | int | - |  |  |
| 17 | FISSYSPRESET | 系统预置 | char(1) | 1 | ✓ |  |
| 18 | FUSED | 已被使用 | char(1) | 1 | ✓ |  |
| 19 | FISDEFAULT | 是否默认 | char(1) | 1 |  |  |
| 20 | FISDEPRONETIME | 税法允许一次性折旧 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_ALTERMODE.FID` ← `T_FA_ALTERMODE_L.FID` （REF_ALTERMODE_L）
- ⬇️ 引用（作为子表）：
  - `T_FA_ALTERMODE.FGroup` → `T_FA_ALTERMODEGROUP.FID` （REF_ALTERMODETYPE）

### 51. `T_FA_ASSETTYPE` — T_FA_ASSETTYPE(资产类别)

- 字段 **25** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 资产类别内码 | int | - | ✓ | PK; 被引用→T_FA_ASSETTYPE_L.FID |
| 2 | FNUMBER | 资产类别编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FGROUP | 资产类别分组 | int | - |  | FK→T_FA_ASSETTYPEGROUP.FID |
| 4 | FCODERULE | 卡片编码规则 | nvarchar(30) | 30 |  |  |
| 5 | FASSETCODERULE | 资产编码规则 | nvarchar(30) | 30 |  |  |
| 6 | FUNITID | 默认计量单位 | int | - |  |  |
| 7 | FINCLUDETAX | 原值包含进税项 | char(1) | 1 |  |  |
| 8 | FCREATEORGID | 创建组织 | int | - |  |  |
| 9 | FUSEORGID | 使用组织 | int | - |  |  |
| 10 | FCREATORID | 创建人 | int | - |  |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FMODIFIERID | 修改人 | int | - |  |  |
| 13 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 14 | FAPPROVERID | 审核人 | int | - |  |  |
| 15 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 16 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 17 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 18 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 19 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 20 | FMASTERID | 组织隔离字段 | int | - |  |  |
| 21 | FISSYSPRESET | 系统预置 | char(1) | 1 |  |  |
| 22 | FCardSwiftNumber | 卡片编码流水号长度 | int | - | ✓ |  |
| 23 | FAssetSwiftNumber | 资产编码流水号长度 | int | - | ✓ |  |
| 24 | FCODERULEID | 卡片编码规则ID | varchar(36) | 36 | ✓ |  |
| 25 | FASSETCODERULEID | 资产编码规则ID | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_ASSETTYPE.FID` ← `T_FA_ASSETTYPE_L.FID` （FK_FA_ASSETTYPE_L）
- ⬇️ 引用（作为子表）：
  - `T_FA_ASSETTYPE.FGROUP` → `T_FA_ASSETTYPEGROUP.FID` （FK_FA_ASSETTYPE）

### 52. `T_FA_CARDDETAIL` — T_FA_CARDDETAIL(实物信息)

- 字段 **19** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_CARDDETAIL_L.FID |
| 2 | FAlterID | 卡片变动ID | int | - | ✓ | FK→T_FA_CARD.FAlterID |
| 3 | FAssetNO | 实物资产编码 | varchar(80) | 80 | ✓ |  |
| 4 | FPositionID | 资产位置 | int | - | ✓ |  |
| 5 | FStatus | 资产状态 | char(1) | 1 | ✓ |  |
| 6 | FQuantity | 资产数量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FSpecification | 规格型号 | varchar(100) | 100 |  |  |
| 8 | FBarCode | 条形码 | varchar(80) | 80 |  |  |
| 9 | FSupplierID | 供应商 | int | - |  |  |
| 10 | FIsInsured | 是否保险 | char(1) | 1 | ✓ |  |
| 11 | FSEQ | 序号 | int | - |  |  |
| 12 | FSOURCEBILLTYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 13 | FSOURCEBILLNO | 源单编号 | nvarchar(50) | 50 | ✓ |  |
| 14 | FSRCENTRYID | 源单分录内码 | int | - | ✓ |  |
| 15 | FSRCBILLID | 源单内码 | int | - | ✓ |  |
| 16 | FBFLowId | 业务流程 | varchar(36) | 36 | ✓ |  |
| 17 | FRECIPIENTQTY | 领用数量 | decimal(23,10) | 23 | ✓ |  |
| 18 | FCANRECIPIENTQTY | 可领用数量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FMATERIALNO | 物料编码 | varchar(80) | 80 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_CARDDETAIL.FID` ← `T_FA_CARDDETAIL_L.FID` （Reference_2）
- ⬇️ 引用（作为子表）：
  - `T_FA_CARDDETAIL.FAlterID` → `T_FA_CARD.FAlterID` （Reference_4）

### 53. `T_FA_COUNTINGRPTENTRY` — T_FA_COUNTINGRPTENTRY(资产盘点表表体)

- 字段 **32** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 分录内码 | int | - | ✓ | 被引用→T_FA_COUNTINGRPTENTRY_L.FENTRYID |
| 2 | FID | 资产盘点表内码 | int | - |  | PK; FK→T_FA_COUNTINGREPORT.FID |
| 3 | FAlterId | 卡片变动内码 | int | - | ✓ |  |
| 4 | FCardNumber | 卡片编码 | nvarchar(80) | 80 | ✓ |  |
| 5 | FOwnerOrgId | 货主组织 | int | - | ✓ |  |
| 6 | FAssetTypeId | 资产类别 | int | - | ✓ |  |
| 7 | FAssetNumber | 资产编码 | nvarchar(80) | 80 | ✓ |  |
| 8 | FAssetUnitId | 资产单位 | int | - | ✓ |  |
| 9 | FBookQty | 账存数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FInitQty | 初盘数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FVariance | 差异 | decimal(23,10) | 23 | ✓ |  |
| 12 | FBookPositionId | 账存资产位置 | int | - | ✓ |  |
| 13 | FBookUseDeptid | 账存使用部门 | int | - | ✓ |  |
| 14 | FBookUserId | 账存使用人 | int | - | ✓ |  |
| 15 | FInitPositionId | 初盘资产位置 | int | - | ✓ |  |
| 16 | FInitUseDeptId | 初盘变动使用部门 | int | - | ✓ |  |
| 17 | FInitUserId | 初盘变动使用人 | int | - | ✓ |  |
| 18 | FRePositionId | 复盘资产位置 | int | - | ✓ |  |
| 19 | FReUseDeptId | 复盘使用部门 | int | - | ✓ |  |
| 20 | FReUserId | 复盘使用人 | int | - | ✓ |  |
| 21 | FInitCheckerId | 初盘人 | int | - | ✓ |  |
| 22 | FInitDate | 初盘日期 | datetime | - |  |  |
| 23 | FIsReinventory | 是否复盘 | char(1) | 1 | ✓ |  |
| 24 | FReQty | 复盘数量 | decimal(23,10) | 23 | ✓ |  |
| 25 | FReCheckerId | 复盘人 | int | - | ✓ |  |
| 26 | FReDate | 复盘日期 | datetime | - |  |  |
| 27 | FIsDealDept | 使用部门差异是否处理 | char(1) | 1 | ✓ |  |
| 28 | FIsDealPosition | 资产位置差异是否处理 | char(1) | 1 | ✓ |  |
| 29 | FProfitStatus | 盘盈盘亏状态 | char(1) | 1 | ✓ |  |
| 30 | FBFLowId | 业务流程 | varchar(36) | 36 | ✓ |  |
| 31 | FASSETID | 资产ID | int | - |  |  |
| 32 | FSPECIFICATION | 规格型号 | nvarchar(100) | 100 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_COUNTINGRPTENTRY.FEntryId` ← `T_FA_COUNTINGRPTENTRY_L.FENTRYID` （FK_FA_COUNTINGRPTENTRY_L）
- ⬇️ 引用（作为子表）：
  - `T_FA_COUNTINGRPTENTRY.FID` → `T_FA_COUNTINGREPORT.FID` （FK_FA_COUNTINGRPTENTRY）

### 54. `T_FA_COUNTINGSHEETENTRY` — T_FA_COUNTINGSHEETENTRY（盘盈盘亏单表体）

- 字段 **26** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 分录内码 | int | - | ✓ | 被引用→T_FA_COUNTINGSHEETENTRY_L.FENTRYID |
| 2 | FID | 盘盈盘亏单内码 | int | - |  | PK; FK→T_FA_COUNTINGSHEET.FID |
| 3 | FOwnerOrgId | 货主组织 | int | - | ✓ |  |
| 4 | FAssetTypeId | 资产类别 | int | - | ✓ |  |
| 5 | FCardNumber | 卡片编码 | nvarchar(80) | 80 | ✓ |  |
| 6 | FAssetNumber | 资产编码 | nvarchar(80) | 80 | ✓ |  |
| 7 | FAssetUnitId | 单位 | int | - | ✓ |  |
| 8 | FBookPositionId | 账存资产位置 | int | - | ✓ |  |
| 9 | FActPositionId | 实际资产位置 | int | - | ✓ |  |
| 10 | FActUseDeptId | 实际使用部门 | int | - | ✓ |  |
| 11 | FActUserId | 实际使用人 | int | - | ✓ |  |
| 12 | FBookUseDeptId | 账存使用部门 | int | - | ✓ |  |
| 13 | FBookUserId | 账存使用人 | int | - | ✓ |  |
| 14 | FAcctPolicyId | 会计政策 | int | - | ✓ |  |
| 15 | FAlterId | 卡片变动内码 | int | - | ✓ |  |
| 16 | FBookQty | 账存数量 | decimal(23,10) | 23 | ✓ |  |
| 17 | FActualQty | 资产实际数量 | decimal(23,10) | 23 | ✓ |  |
| 18 | FQty | 数量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FCurrencyId | 币别 | int | - | ✓ |  |
| 20 | FProfitValue | 盘盈--金额 | decimal(23,10) | 23 | ✓ |  |
| 21 | FLostOriginalValue | 盘亏--金额--原值 | decimal(23,10) | 23 | ✓ |  |
| 22 | FLostNetValue | 盘亏--金额--净值 | decimal(23,10) | 23 | ✓ |  |
| 23 | FHasCreatedCard | 已建卡 | char(1) | 1 | ✓ |  |
| 24 | FHasDisposaled | 已处置 | char(1) | 1 | ✓ |  |
| 25 | FSourceBillId | 源单据分录内码 | int | - | ✓ |  |
| 26 | FBFLowId | 业务流程 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_COUNTINGSHEETENTRY.FEntryId` ← `T_FA_COUNTINGSHEETENTRY_L.FENTRYID` （FK_FA_COUNTINGSHEET_L）
- ⬇️ 引用（作为子表）：
  - `T_FA_COUNTINGSHEETENTRY.FID` → `T_FA_COUNTINGSHEET.FID` （FK_FA_COUNTINGSHEETENTRY）

### 55. `T_FA_ChangeDev` — T_FA_ChangeDev(资产变更单_附属设备)

- 字段 **16** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 变更单内码 | int | - | ✓ | PK; FK→T_FA_CHANGE.FID |
| 2 | FEntryID | 内码 | int | - | ✓ | 被引用→T_FA_ChangeDev_L.FEntryID |
| 3 | FSEQ | 序号 | int | - |  |  |
| 4 | FPREDEVICEASSETNO | 资产编码 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDEVICENUMBER | 设备编码(变动后) | nvarchar(80) | 80 |  |  |
| 6 | FDEVICENAME | 设备名称(变动后) | nvarchar(80) | 80 |  |  |
| 7 | FDEVICESPECIFICATION | 规格型号(变更后) | nvarchar(80) | 80 |  |  |
| 8 | FDEVICEROWID | 变更前分录行Id | int | - |  |  |
| 9 | FDEVICEUNITID | 计量单位 | int | - |  |  |
| 10 | FDEVICEQUANTITY | 数量 | decimal(19,6) | 19 |  |  |
| 11 | FDEVICEVALUE | 金额 | decimal(23,10) | 23 |  |  |
| 12 | FDEVICEBEGINDATE | 起始日期 | datetime | - |  |  |
| 13 | FDEVICEENDDATE | 结束日期 | datetime | - |  |  |
| 14 | FDEVICEPOSITIONID | 资产位置 | int | - |  |  |
| 15 | FDEVICECURRENCYID | 币别 | int | - |  |  |
| 16 | FCARDENTRYID | 分录外键 | bigint | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_ChangeDev.FEntryID` ← `T_FA_ChangeDev_L.FEntryID` （Reference_64）
- ⬇️ 引用（作为子表）：
  - `T_FA_ChangeDev.FID` → `T_FA_CHANGE.FID` （Reference_62）

### 56. `T_FA_ChangeDevPre` — T_FA_ChangeDevPre(资产变更单变更前_附属设备)

- 字段 **16** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 变更单内码 | int | - | ✓ | PK; FK→T_FA_CHANGE.FID |
| 2 | FEntryID | 内码 | int | - | ✓ | 被引用→T_FA_ChangeDevPre_L.FEntryID |
| 3 | FSEQ | 序号 | int | - |  |  |
| 4 | FPREDEVICEASSETNO | 资产编码 | nvarchar(80) | 80 | ✓ |  |
| 5 | FPREDEVICENUMBER | 设备编码(变动前) | nvarchar(80) | 80 |  |  |
| 6 | FPREDEVICENAME | 设备名称(变动前) | nvarchar(80) | 80 |  |  |
| 7 | FPREDEVICESPECIFICATION | 规格型号(变更前) | nvarchar(80) | 80 |  |  |
| 8 | FDEVICEROWID | 变更前分录行Id | int | - |  |  |
| 9 | FPREDEVICEUNITID | 计量单位 | int | - |  |  |
| 10 | FPREDEVICEQUANTITY | 数量 | decimal(19,6) | 19 |  |  |
| 11 | FDEVICEVALUE | 金额 | decimal(23,10) | 23 |  |  |
| 12 | FPREDEVICEBEGINDATE | 起始日期 | datetime | - |  |  |
| 13 | FPREDEVICEENDDATE | 结束日期 | datetime | - |  |  |
| 14 | FPREDEVICEPOSITIONID | 资产位置 | int | - |  |  |
| 15 | FPREDEVICECURRENCYID | 币别 | int | - |  |  |
| 16 | FCARDENTRYID | 分录外键 | bigint | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_ChangeDevPre.FEntryID` ← `T_FA_ChangeDevPre_L.FEntryID` （Reference_73）
- ⬇️ 引用（作为子表）：
  - `T_FA_ChangeDevPre.FID` → `T_FA_CHANGE.FID` （Reference_66）

### 57. `T_FA_DEPRMETHODENTRY` — T_FA_DEPRMETHODENTRY(折旧方法明细表)

- 字段 **6** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_FA_DEPRMETHODENTRY_L.FENTRYID |
| 2 | FID | 折旧方法内码 | int | - |  | PK; FK→T_FA_DEPRMETHOD.FID |
| 3 | FFORMULATYPE | 公式类型 | char(1) | 1 |  |  |
| 4 | FFORMULACONTENT | 公式内容 | nvarchar(255) | 255 |  |  |
| 5 | FISActive | 是否静态 | char(1) | 1 |  |  |
| 6 | FISLASTTWOYEAR | 是否最后两年 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_DEPRMETHODENTRY.FENTRYID` ← `T_FA_DEPRMETHODENTRY_L.FENTRYID` （FK_DEPRMETHODENTRY_L）
- ⬇️ 引用（作为子表）：
  - `T_FA_DEPRMETHODENTRY.FID` → `T_FA_DEPRMETHOD.FID` （FK_FA_DEPRMETHODENTRY）

### 58. `T_FA_DEVICE` — T_FA_DEVICE(附属设备)

- 字段 **14** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_DEVICE_L.FID |
| 2 | FAlterID | 卡片变更内码 | int | - | ✓ | FK→T_FA_CARD.FAlterID |
| 3 | FAssetNO | 实物资产编码 | varchar(80) | 80 | ✓ |  |
| 4 | FNumber | 设备编码 | varchar(80) | 80 | ✓ |  |
| 5 | FSpecification | 规格型号 | varchar(80) | 80 |  |  |
| 6 | FPositionID | 资产位置 | int | - | ✓ |  |
| 7 | FUnitID | 计量单位 | int | - | ✓ |  |
| 8 | FQuantity | 数量 | decimal(19,6) | 19 | ✓ |  |
| 9 | FValue | 金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FCurrencyID | 币别 | int | - | ✓ |  |
| 11 | FBeginDate | 开始使用日期 | datetime | - |  |  |
| 12 | FEndDate | 结束使用日期 | datetime | - |  |  |
| 13 | FSEQ | 序号 | int | - |  |  |
| 14 | FISFROMRECEIPT | 是否由资产调入单生成 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_DEVICE.FID` ← `T_FA_DEVICE_L.FID` （Reference_3）
- ⬇️ 引用（作为子表）：
  - `T_FA_DEVICE.FAlterID` → `T_FA_CARD.FAlterID` （Reference_5）

### 59. `T_FA_REQUISITIONENTRY` — T_FA_REQUISITIONENTRY(资产申请单分录)

- 字段 **15** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_FA_REQUISITIONENTRY_L.FENTRYID |
| 2 | FID | 资产申请单内码 | int | - | ✓ | PK; FK→T_FA_REQUISITION.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FREPLACEASSETNO | 替换资产编码（卡片内码） | nvarchar(30) | 30 |  |  |
| 5 | FAPPLICATIONQTY | 申请数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FAPPROVELQTY | 批准数量 | decimal(23,10) | 23 |  |  |
| 7 | FARRIVALDATE | 到货日期 | datetime | - |  |  |
| 8 | FAPPLICATIONREASON | 申请原因 | char(1) | 1 |  |  |
| 9 | FUNITID | 单位 | int | - |  |  |
| 10 | FQTY | 采购数量 | decimal(23,10) | 23 |  |  |
| 11 | FASSETNAME | 资产名称（物料内码） | int | - | ✓ |  |
| 12 | FASSETNO | 资产编码（物料编码） | nvarchar(30) | 30 |  |  |
| 13 | FASSETEXPLAN | 资产说明 | nvarchar(100) | 100 |  |  |
| 14 | FBFLowId | 业务流程 | varchar(36) | 36 | ✓ |  |
| 15 | FERPCLSID | 物料属性 | varchar(20) | 20 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_REQUISITIONENTRY.FENTRYID` ← `T_FA_REQUISITIONENTRY_L.FENTRYID` （FK_FA_REQENTRY_L）
- ⬇️ 引用（作为子表）：
  - `T_FA_REQUISITIONENTRY.FID` → `T_FA_REQUISITION.FID` （FK_FA_REQENTRY）

### 60. `T_FA_STATUS` — T_FA_STATUS(资产状态)

- 字段 **19** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_STATUS_L.FID |
| 2 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FPARENTID | 资产状态组内码 | int | - | ✓ | FK→T_FA_STATUSGROUP.FID |
| 4 | FWHETHERDEPR | 计提折旧 | char(1) | 1 | ✓ |  |
| 5 | FISDEFAULT | 是否默认 | char(1) | 1 | ✓ |  |
| 6 | FISSYSPRESET | 系统预置 | char(1) | 1 | ✓ |  |
| 7 | FCREATORID | 创建人 | int | - |  |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 9 | FMODIFIERID | 修改人 | int | - |  |  |
| 10 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 11 | FAPPROVERID | 审核人 | int | - |  |  |
| 12 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 13 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 14 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 15 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 16 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 17 | FCREATEORGID | 创建组织 | int | - |  |  |
| 18 | FUSEORGID | 使用组织 | int | - |  |  |
| 19 | FMASTERID | 组织隔离字段 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_STATUS.FID` ← `T_FA_STATUS_L.FID` （FK_FA_STATUS）
- ⬇️ 引用（作为子表）：
  - `T_FA_STATUS.FPARENTID` → `T_FA_STATUSGROUP.FID` （Reference_15）

### 61. `T_GL_AUTOTRANSFERENTRY` — T_GL_AUTOTRANSFERENTRY(自动转账分录表)

- 字段 **17** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTRANSFERID | 自动转账 | int | - | ✓ | FK→T_GL_AUTOTRANSFER.FTRANSFERID |
| 2 | FTRANSFERENTRYID | 内码 | int | - | ✓ | 被引用→T_GL_AUTOTRANSFERENTRYITEM.FTRANSFERENTRYID |
| 3 | FENTRYSEQ | 序号 | int | - |  |  |
| 4 | FEXPLANATION | 摘要 | nvarchar(255) | 255 |  |  |
| 5 | FACCOUNTID | 会计科目 | int | - | ✓ |  |
| 6 | FITEMISVALID | 核算维度是否启用 | char(1) | 1 |  |  |
| 7 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 8 | FEXCHANGERATETYPE | 汇率类型 | int | - | ✓ |  |
| 9 | FDC | 方向 | smallint | - | ✓ |  |
| 10 | FTYPE | 转账方式 | char(1) | 1 |  |  |
| 11 | FPERCENTAGE | 转账比例 | decimal(15,12) | 15 |  |  |
| 12 | FFORMULATYPE | 公式方法 | char(1) | 1 |  |  |
| 13 | FAMOUNTFORFORMULA | 原币公式 | nvarchar(255) | 255 |  |  |
| 14 | FAMOUNTFORMULA | 本币公式 | nvarchar(255) | 255 |  |  |
| 15 | FQTYMULA | 数量公式 | nvarchar(255) | 255 |  |  |
| 16 | FISMULTICOLLECT | 不参与多栏账汇总 | char(1) | 1 |  |  |
| 17 | FPOSTED | 包含未过账凭证 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_GL_AUTOTRANSFERENTRY.FTRANSFERENTRYID` ← `T_GL_AUTOTRANSFERENTRYITEM.FTRANSFERENTRYID` （Reference_78）
- ⬇️ 引用（作为子表）：
  - `T_GL_AUTOTRANSFERENTRY.FTRANSFERID` → `T_GL_AUTOTRANSFER.FTRANSFERID` （Reference_77）

### 62. `T_GL_MULTICOLUMN` — T_GL_MULTICOLUMN(多栏账查询方案列选项)

- 字段 **6** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLEDGERID | 多栏账查询方案内码 | int | - | ✓ | FK→T_GL_MULTICOLUMNLEDGER.FLEDGERID |
| 2 | FMULTICOLUMND | 内码 | int | - | ✓ | 被引用→T_GL_MULTICOLUMN_L.FMULTICOLUMND |
| 3 | FDC | 方向 | smallint | - |  |  |
| 4 | FITEMID | 项目内码 | nvarchar(40) | 40 |  |  |
| 5 | FNUMBER | 项目编码 | varchar(60) | 60 |  |  |
| 6 | FCOLUMNID | 顺序号 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_GL_MULTICOLUMN.FMULTICOLUMND` ← `T_GL_MULTICOLUMN_L.FMULTICOLUMND` （Reference_49）
- ⬇️ 引用（作为子表）：
  - `T_GL_MULTICOLUMN.FLEDGERID` → `T_GL_MULTICOLUMNLEDGER.FLEDGERID` （Reference_50）

### 63. `T_IV_PUREXPINVENTRY` — T_IV_PUREXPINVENTRY(采购费用发票明细)

- 字段 **34** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_IV_PUREXPINVENTRY_LK.Fentryid |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_IV_PUREXPINV.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSOURCETYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 5 | FSRCBILLID | 源单内码 | int | - | ✓ |  |
| 6 | FSRCBILLNO | 源单编号 | nvarchar(160) | 160 | ✓ |  |
| 7 | FSRCROWID | 源单行内码 | int | - | ✓ |  |
| 8 | FSRCSEQ | 源单行号 | int | - | ✓ |  |
| 9 | FEXPENSEID | 费用项目内码 | int | - | ✓ |  |
| 10 | FEXPENSENAME | 费用项目名称 | nvarchar(30) | 30 | ✓ |  |
| 11 | FUNITPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 12 | FUNITID | 单位 | int | - | ✓ |  |
| 13 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FAMOUNTFOR | 金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FHEADAUXPRICEFOR | 不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FDEDUCTIBLETAXFOR | 税额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FTAXRATE | 税率 | decimal(19,6) | 19 | ✓ |  |
| 18 | FCOMMENT | 备注 | nvarchar(255) | 255 | ✓ |  |
| 19 | FPayableEntryID | 对应应付单的明细ID | int | - |  |  |
| 20 | FOPENSTATUS | 开票核销状态 | char(1) | 1 | ✓ |  |
| 21 | FOPENAMOUNTFOR | 已开票核销金额 | decimal(23,10) | 23 | ✓ |  |
| 22 | FNOTOPENAMOUNTFOR | 未开票核销金额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FPUSHREDAMOUNTFOR | 已下推红字发票金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FINCLUDECOST | 计入成本 | char(1) | 1 | ✓ |  |
| 25 | FHEADAUXPRICE | 不含税金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 26 | FDEDUCTIBLETAX_D | 税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 27 | FAMOUNT_D | 金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 28 | FNOTAXPRICE | 不含税单价 | decimal(23,10) | 23 | ✓ |  |
| 29 | FDEDUCTTAXFOR | 可抵扣税额 | decimal(23,10) | 23 | ✓ |  |
| 30 | FDEDUCTTAX_D | 可抵扣税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 31 | FISDEDUCT | 是否抵扣 | char(1) | 1 | ✓ |  |
| 32 | FDEDUCTDATE | 抵扣日期 | datetime | - |  |  |
| 33 | FDONOTMATCH | 不参与核销 | char(1) | 1 | ✓ |  |
| 34 | FMATCHNOTTAXAMTFOR | 已核销不含税金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_IV_PUREXPINVENTRY.FENTRYID` ← `T_IV_PUREXPINVENTRY_LK.Fentryid` （单据转换关系）
- ⬇️ 引用（作为子表）：
  - `T_IV_PUREXPINVENTRY.FID` → `T_IV_PUREXPINV.FID` （Reference_39）

### 64. `T_AP_BillingMatchLog` — T_AP_BillingMatchLog(应付开票核销表)

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMatchFieldName | 核销字段 | varchar(30) | 30 | ✓ |  |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 3 | FIsJoinMatch | 是否为关联核销 | char(1) | 1 | ✓ |  |
| 4 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 5 | FIsActivation | 是否生效 | char(1) | 1 | ✓ |  |
| 6 | FID | 内码 | int | - | ✓ | PK; 被引用→T_AP_BillingMatchLogEntry.FSRCBILLID |
| 7 | FVERIFYSEQ | 顺序序号 | int | - | ✓ |  |
| 8 | FVERIFIERID | 核销人 | int | - | ✓ |  |
| 9 | FVERIFYDATE | 核销日期 | datetime | - |  |  |
| 10 | FCOMPUTEID | 计算任务 | varchar(120) | 120 | ✓ |  |
| 11 | FJoinInfo | 关联信息 | varchar(36) | 36 | ✓ |  |
| 12 | FISCLEARINNER | 内部清理 | char(1) | 1 | ✓ |  |
| 13 | FREPORTDATE | 账龄报表取数用日期 | datetime | - |  |  |
| 14 | FMatchMethodID | 核销方式 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_BillingMatchLog.FID` ← `T_AP_BillingMatchLogEntry.FSRCBILLID` （Reference_80）

### 65. `T_AP_BusinessTYPEENUM` — T_AP_BusinessTYPEENUM(应付业务类型枚举）

- 字段 **2** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_AP_BusinessTYPEENUM_L.FID |
| 2 | FValue | 字段值 | smallint | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_BusinessTYPEENUM.FID` ← `T_AP_BusinessTYPEENUM_L.FID` （Reference_87）

### 66. `T_AP_FieldConfig` — T_AP_FieldConfig(核销字段配置)

- 字段 **21** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_AP_FieldConfig_L.FID |
| 2 | FNumber | 编码 | varchar(30) | 30 | ✓ |  |
| 3 | FJoinField | 关联字段 | varchar(200) | 200 | ✓ |  |
| 4 | FFieldName | 字段名 | varchar(200) | 200 | ✓ |  |
| 5 | FMatchType | 核销类型 | char(1) | 1 | ✓ |  |
| 6 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 7 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 8 | FIsSystemDefault | 是否系统默认 | char(1) | 1 | ✓ |  |
| 9 | FFieldType | 字段类型 | char(1) | 1 | ✓ |  |
| 10 | FIsDefaultShow | 是否默认显示在方案上 | char(1) | 1 | ✓ |  |
| 11 | FMatchFieldProperty | 核销字段属性 | char(1) | 1 | ✓ |  |
| 12 | FIsMustSelect | 是否必选 | char(1) | 1 | ✓ |  |
| 13 | FLenght | 长度 | int | - | ✓ |  |
| 14 | FWidth | 显示在特殊核销页面的宽度 | int | - | ✓ |  |
| 15 | FShowName | 显示在特殊核销页面的字段 | varchar(30) | 30 | ✓ |  |
| 16 | FShowSeq | 显示序号 | int | - | ✓ |  |
| 17 | FIsShowSpecial | 是否显示在特殊核销界面 | char(1) | 1 | ✓ |  |
| 18 | FISSHOWSPECIALInner | 是否显示在内部清理界面 | char(1) | 1 | ✓ |  |
| 19 | FShowSeqInner | 显示序号内部清理 | int | - | ✓ |  |
| 20 | FISSHOWWRITEOFF | 是否显示在转销界面 | char(1) | 1 | ✓ |  |
| 21 | FWRITEOFFSEQ | 转销界面序号 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_FieldConfig.FID` ← `T_AP_FieldConfig_L.FID` （Reference_88）

### 67. `T_AP_InnerpayClear` — T_AP_InnerpayClear(应付清理单)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 2 | FID | FID | int | - | ✓ | PK; 被引用→T_AP_InnerpayClearEntry.FID |
| 3 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 4 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 5 | FSETTLEORGID | 结算组织内码 | int | - | ✓ |  |
| 6 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 7 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 8 | FLOCALCURRID | 本位币 | int | - | ✓ |  |
| 9 | FPAYORGID | 收付组织内码 | int | - | ✓ |  |
| 10 | FMATCHER | 核销人 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_InnerpayClear.FID` ← `T_AP_InnerpayClearEntry.FID` （Reference_89）

### 68. `T_AP_Matck` — T_AP_Matck(核销单)

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 2 | FID | FID | int | - | ✓ | PK; 被引用→T_AP_MatckEntry.FID |
| 3 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 4 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 5 | FSETTLEORGID | 结算组织内码 | int | - | ✓ |  |
| 6 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 7 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 8 | FLOCALCURRID | 本位币 | int | - | ✓ |  |
| 9 | FIsSameOrg | 是否相同组织 | char(1) | 1 |  |  |
| 10 | FPAYORGID | 收付组织内码 | int | - | ✓ |  |
| 11 | FMATCHER | 核销人 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_Matck.FID` ← `T_AP_MatckEntry.FID` （Reference_92）

### 69. `T_AP_OTHERPAYABLE` — T_AP_OTHERPAYABLE(其他应付单表头）

- 字段 **49** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_AP_OTHERPAYABLEENTRY.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FBILLNATURE | 单据性质 | varchar(36) | 36 | ✓ |  |
| 5 | FBUSINESSTYPE | 业务类型 | varchar(20) | 20 | ✓ |  |
| 6 | FDate | 业务日期 | datetime | - | ✓ |  |
| 7 | FENDDATE | 到期日 | datetime | - | ✓ |  |
| 8 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 9 | FDEPARTMENTID | 部门 | int | - | ✓ |  |
| 10 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 11 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 12 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 13 | FOTHERCONTACTUNIT | 其他往来单位名称 | varchar(100) | 100 |  |  |
| 14 | FOWNERTYPE | 货主类型 | varchar(36) | 36 | ✓ |  |
| 15 | FOWNERID | 货主 | int | - | ✓ |  |
| 16 | FACCOUNTSYSTEM | 会计核算体系 | int | - | ✓ |  |
| 17 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 18 | FPAYORGID | 付款组织 | int | - | ✓ |  |
| 19 | FTOTALAMOUNTFOR | 总金额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FTOTALAMOUNT | 总金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 21 | FNOTSETTLEAMOUNTFOR | 尚未结算金额 | decimal(23,10) | 23 | ✓ |  |
| 22 | FNOTSETTLEAMOUNT | 尚未结算金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 23 | FWRITTENOFFSTATUS | 付款核销状态 | char(1) | 1 | ✓ |  |
| 24 | FWRITTENOFFAMOUNTFOR | 已付款核销金额 | decimal(23,10) | 23 | ✓ |  |
| 25 | FNOTWRITTENOFFAMOUNTFOR | 未付款核销金额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FRELATEHADPAYAMOUNT | 付（退）款单的关联金额 | decimal(23,10) | 23 | ✓ |  |
| 27 | FWRITTENOFFAMOUNT | 已付款核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 28 | FNOTWRITTENOFFAMOUNT | 未付款核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 29 | FPAYCONDITON | 付款条件 | int | - | ✓ |  |
| 30 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 31 | FMAINBOOKSTDCURRID | 主账簿本位币 | int | - | ✓ |  |
| 32 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 33 | FExchangeRate | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 34 | FCREATORID | 创建人 | int | - | ✓ |  |
| 35 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 36 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 37 | FMODIFYDATE | 修改日期 | datetime | - | ✓ |  |
| 38 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 39 | FCANCELLERID | 作废人内码 | int | - |  |  |
| 40 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 41 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 42 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 43 | FSOURCESYSTEM | 来源系统 | char(1) | 1 | ✓ |  |
| 44 | FISINIT | 是否期初单据 | char(1) | 1 |  |  |
| 45 | FTAXAMOUNT | 税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 46 | FNOTAXAMOUNT | 不含税金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 47 | FACCNTTIMEJUDGETIME | 账龄计算日期 | datetime | - | ✓ |  |
| 48 | FHISLOANBALANCEFOR | 历史借款余额原币 | decimal(23,10) | 23 | ✓ |  |
| 49 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_OTHERPAYABLE.FID` ← `T_AP_OTHERPAYABLEENTRY.FID` （Reference_93）

### 70. `T_AP_PAYMatchLog` — T_AP_PAYMatchLog(应付付款核销表)

- 字段 **15** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMatchFieldName | 核销字段 | varchar(30) | 30 | ✓ |  |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 3 | FID | 内码 | int | - | ✓ | PK; 被引用→T_AP_PAYMatchLogENTRY.FSRCBILLID |
| 4 | FVERIFYSEQ | 顺序序号 | int | - | ✓ |  |
| 5 | FVERIFIERID | 核销人 | int | - | ✓ |  |
| 6 | FVERIFYDATE | 核销日期 | datetime | - |  |  |
| 7 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 8 | FIsActivation | 是否生效 | char(1) | 1 | ✓ |  |
| 9 | FIsJoinMatch | 是否为关联核销 | char(1) | 1 | ✓ |  |
| 10 | FCOMPUTEID | 计算任务 | varchar(120) | 120 | ✓ |  |
| 11 | FJoinInfo | 关联信息 | varchar(36) | 36 | ✓ |  |
| 12 | FISCLEARINNER | 内部清理 | char(1) | 1 | ✓ |  |
| 13 | FREPORTDATE | 账龄报表取数用日期 | datetime | - |  |  |
| 14 | FMatchMethodID | 核销方式 | int | - | ✓ |  |
| 15 | FBILLMATCHLOGID | 对应开票核销日志ID | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_PAYMatchLog.FID` ← `T_AP_PAYMatchLogENTRY.FSRCBILLID` （Reference_98）

### 71. `T_AP_RecPayConDateSet` — T_AP_RecPayConDateSet（收付款条件到期日计算日期对应表）

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_AP_RecPayConDateSet_L.FPKID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FRECPAYCONDITION | 收付款条件 | char(1) | 1 | ✓ |  |
| 4 | FARACCOUNTTIMEJUDGE | 收款条件到期日计算日期 | char(1) | 1 | ✓ |  |
| 5 | FAPACCOUNTTIMEJUDGE | 付款条件到期日计算日期 | char(1) | 1 | ✓ |  |
| 6 | FFORMID | 到期日计算日期对应单据 | varchar(36) | 36 | ✓ |  |
| 7 | FDATE | 到期日计算日期对应日期字段 | varchar(200) | 200 | ✓ |  |
| 8 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 9 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_RecPayConDateSet.FID` ← `T_AP_RecPayConDateSet_L.FPKID` （Reference_100）

### 72. `T_AP_SOURCEFORMABLE` — T_AP_SOURCEFORMABLE上游单据列表（快速新增应付单）

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_AP_SOURCEFORMABLE_L.FPKID |
| 2 | FFORMID | 单据标识 | varchar(80) | 80 | ✓ |  |
| 3 | FFilter | 过滤条件 | varchar(400) | 400 |  |  |
| 4 | FPARENTID | 上级ID | char(1) | 1 | ✓ |  |
| 5 | FISSYSTEM | 是否系统预设 | char(1) | 1 |  |  |
| 6 | FSEQ | 排序 | int | - | ✓ |  |
| 7 | FIsApproved | 是否审核 | char(1) | 1 | ✓ |  |
| 8 | FIsShow | 是否显示 | char(1) | 1 | ✓ |  |
| 9 | FTOFORMTYPE | 目标单据类型 | int | - | ✓ |  |
| 10 | FNumber | 编码 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AP_SOURCEFORMABLE.FID` ← `T_AP_SOURCEFORMABLE_L.FPKID` （Reference_101）

### 73. `T_AR_BillingMatchLog` — T_AR_BillingMatchLog(应收开票核销表)

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMatchFieldName | 核销字段 | varchar(30) | 30 | ✓ |  |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 3 | FIsJoinMatch | 是否为关联核销 | char(1) | 1 | ✓ |  |
| 4 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 5 | FIsActivation | 是否生效 | char(1) | 1 | ✓ |  |
| 6 | FID | 内码 | int | - | ✓ | PK; 被引用→T_AR_BillingMatchLogENTRY.FSRCBILLID |
| 7 | FVERIFYSEQ | 顺序序号 | int | - | ✓ |  |
| 8 | FVERIFIERID | 核销人 | int | - | ✓ |  |
| 9 | FVERIFYDATE | 核销日期 | datetime | - |  |  |
| 10 | FCOMPUTEID | 计算任务 | varchar(120) | 120 | ✓ |  |
| 11 | FJoinInfo | 关联信息 | varchar(36) | 36 | ✓ |  |
| 12 | FISCLEARINNER | 内部清理 | char(1) | 1 | ✓ |  |
| 13 | FREPORTDATE | 账龄报表取数用日期 | datetime | - |  |  |
| 14 | FMatchMethodID | 核销方式 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AR_BillingMatchLog.FID` ← `T_AR_BillingMatchLogENTRY.FSRCBILLID` （Reference_102）

### 74. `T_AR_BusinessTYPEENUM` — T_AR_BusinessTYPEENUM(应付业务类型枚举）

- 字段 **2** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 本表主键 | int | - | ✓ | PK; 被引用→T_AR_BusinessTYPEENUM_L.FID |
| 2 | FValue | 值 | smallint | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AR_BusinessTYPEENUM.FID` ← `T_AR_BusinessTYPEENUM_L.FID` （Reference_82）

### 75. `T_AR_InnerRecClear` — T_AR_InnerRecClear(内部应收清理单）

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 本表主建 | int | - | ✓ | PK; 被引用→T_AR_InnerRecClearEntry.FENTRYID |
| 3 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 4 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 5 | FSETTLEORGID | 结算组织内码 | int | - | ✓ |  |
| 6 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 7 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 8 | FLOCALCURRID | 本位币 | int | - | ✓ |  |
| 9 | FPAYORGID | 收付组织内码 | int | - | ✓ |  |
| 10 | FMATCHER | 核销人 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AR_InnerRecClear.FID` ← `T_AR_InnerRecClearEntry.FENTRYID` （Reference_103）

### 76. `T_AR_Matck` — T_AR_Matck(核销单)

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 2 | FID | FID | int | - | ✓ | PK; 被引用→T_AR_MatckEntry.FID |
| 3 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 4 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 5 | FSETTLEORGID | 结算组织内码 | int | - | ✓ |  |
| 6 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 7 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 8 | FLOCALCURRID | 本位币 | int | - | ✓ |  |
| 9 | FIsSameOrg | 是否相同组织 | char(1) | 1 |  |  |
| 10 | FPAYORGID | 收付组织内码 | int | - | ✓ |  |
| 11 | FMATCHER | 核销人 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AR_Matck.FID` ← `T_AR_MatckEntry.FID` （Reference_106）

### 77. `T_AR_OtherRecAble` — T_AR_OtherRecAble(其他应收单表头）

- 字段 **49** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_AR_OtherRecAbleENTRY.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FBILLNATURE | 单据性质 | varchar(36) | 36 | ✓ |  |
| 5 | FDate | 业务日期 | datetime | - | ✓ |  |
| 6 | FENDDATE | 到期日 | datetime | - | ✓ |  |
| 7 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 8 | FDEPARTMENTID | 部门 | int | - | ✓ |  |
| 9 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 10 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 11 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 12 | FOTHERCONTACTUNIT | 其他往来单位名称 | varchar(100) | 100 |  |  |
| 13 | FPAYUNITTYPE | 付款单位类型 | varchar(36) | 36 | ✓ |  |
| 14 | FPAYUNIT | 付款单位 | int | - | ✓ |  |
| 15 | FOTHERPAYUNIT | 其他付款单位名称 | varchar(100) | 100 |  |  |
| 16 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 17 | FAMOUNTFOR | 金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FAMOUNT | 金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 19 | FACCOUNTSYSTEM | 会计核算体系 | int | - | ✓ |  |
| 20 | FWRITTENOFFSTATUS | 收款核销状态 | char(1) | 1 | ✓ |  |
| 21 | FWRITTENOFFAMOUNTFOR | 已收款核销金额 | decimal(23,10) | 23 | ✓ |  |
| 22 | FNOTWRITTENOFFAMOUNTFOR | 未付款核销金额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FRELATEHADPAYAMOUNT | 付（退）款单的关联金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FWRITTENOFFAMOUNT | 已收款核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 25 | FNOTWRITTENOFFAMOUNT | 未收款核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 26 | FPAYCONDITON | 收款条件 | int | - | ✓ |  |
| 27 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 28 | FMAINBOOKSTDCURRID | 主账簿本位币 | int | - | ✓ |  |
| 29 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 30 | FExchangeRate | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 31 | FCREATORID | 创建人 | int | - | ✓ |  |
| 32 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 33 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 34 | FMODIFYDATE | 修改日期 | datetime | - | ✓ |  |
| 35 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 36 | FCANCELLERID | 作废人内码 | int | - |  |  |
| 37 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 38 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 39 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 40 | FSOURCESYSTEM | 来源系统 | char(1) | 1 | ✓ |  |
| 41 | FISINIT | 是否期初单据 | char(1) | 1 |  |  |
| 42 | FTAXAMOUNT | 税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 43 | FNOTAXAMOUNT | 不含税金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 44 | FACCNTTIMEJUDGETIME | 账龄计算日期 | datetime | - | ✓ |  |
| 45 | FPAYORGID | 收款组织 | int | - | ✓ |  |
| 46 | FAPPLYAMOUNT_H | 付款申请关联金额 | decimal(23,10) | 23 | ✓ |  |
| 47 | FSALEORGID | 销售组织 | int | - | ✓ |  |
| 48 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 49 | FIsWriteOff | 是否转销 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AR_OtherRecAble.FID` ← `T_AR_OtherRecAbleENTRY.FID` （Reference_97）

### 78. `T_AR_RECMacthLog` — T_AR_RECMacthLog(应收收款核销表)

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMatchFieldName | 核销字段 | varchar(30) | 30 | ✓ |  |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 3 | FIsJoinMatch | 是否为关联核销 | char(1) | 1 | ✓ |  |
| 4 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 5 | FIsActivation | 是否生效 | char(1) | 1 | ✓ |  |
| 6 | FID | 内码 | int | - | ✓ | PK; 被引用→T_AR_RECMacthLogENTRY.FID |
| 7 | FVERIFYSEQ | 顺序序号 | int | - | ✓ |  |
| 8 | FVERIFIERID | 核销人 | int | - | ✓ |  |
| 9 | FVERIFYDATE | 核销日期 | datetime | - |  |  |
| 10 | FCOMPUTEID | 计算任务 | varchar(120) | 120 | ✓ |  |
| 11 | FJoinInfo | 关联信息 | varchar(36) | 36 | ✓ |  |
| 12 | FISCLEARINNER | 内部清理 | char(1) | 1 | ✓ |  |
| 13 | FREPORTDATE | 账龄报表取数用日期 | datetime | - |  |  |
| 14 | FMatchMethodID | 核销方式 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_AR_RECMacthLog.FID` ← `T_AR_RECMacthLogENTRY.FID` （Reference_58）

### 79. `T_CN_ALTERAPPLY` — T_CN_ALTERAPPLY(银行账户变更单)

- 字段 **37** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_ALTERAPPLY_L.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 4 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FDATE | 业务日期 | datetime | - |  |  |
| 9 | FCREATEORGID | 创建组织 | int | - |  |  |
| 10 | FUSEORGID | 使用组织 | int | - |  |  |
| 11 | FALTERREASON | 变更事由 | nvarchar(255) | 255 |  |  |
| 12 | FALTERREASON_TAG | 变更事由_TAG | image | - |  |  |
| 13 | FBANKID | 原开户银行 | int | - |  |  |
| 14 | FCANCELLERID | 作废人 | int | - |  |  |
| 15 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 16 | FCNAPS | 原开户银行联行号 | nvarchar(100) | 100 |  |  |
| 17 | FNEWCNAPS | 新开户银行联行号 | nvarchar(100) | 100 |  |  |
| 18 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 19 | FBANKTYPE | 银行 | int | - |  |  |
| 20 | FPROVINCE | 原省 | int | - |  |  |
| 21 | FCITY | 原城市 | int | - |  |  |
| 22 | FNEWCITY | 新城市 | int | - |  |  |
| 23 | FAPPROVERID | 审核人 | int | - |  |  |
| 24 | FDISTRICT | 原地区 | int | - |  |  |
| 25 | FNEWDISTRICT | 新地区 | int | - |  |  |
| 26 | FACNTAREACODE | 原账户地区码 | nvarchar(100) | 100 |  |  |
| 27 | FNEWACNTAREACODE | 新账户地区码 | nvarchar(100) | 100 |  |  |
| 28 | FCANCELSTATUS | 作废状态 | char(1) | 1 |  |  |
| 29 | FNEWACCTPROPERTY | 新账户收支属性 | varchar(100) | 100 |  |  |
| 30 | FACCOUNTPROPERTY | 原账户收支属性 | nvarchar(100) | 100 |  |  |
| 31 | FBANKACNTID | 银行账号 | int | - | ✓ |  |
| 32 | FNEWBANKNAME | 新开户银行 | nvarchar(255) | 255 |  |  |
| 33 | FNEWINNERACCOUNTID | 新对应内部账号 | int | - |  |  |
| 34 | FINNERACCOUNTID | 原对应内部账号 | int | - |  |  |
| 35 | FNEWPROVINCE | 新省 | int | - |  |  |
| 36 | FALTERORGID | 变更组织 | int | - | ✓ |  |
| 37 | FNEWBANKID | 新开户银行名称 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_ALTERAPPLY.FID` ← `T_CN_ALTERAPPLY_L.FID` （银行账户变更关系）

### 80. `T_CN_BANKACNTBAL` — T_CN_BANKACNTBAL（银行存款余额表头）

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_BANKACNTBALENTRY.FID |
| 2 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 3 | FDATE | 结账日期 | datetime | - |  |  |
| 4 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 6 | FPAYORGID | 收付组织 | int | - | ✓ |  |
| 7 | FMAINBOOKCURID | 本位币 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_BANKACNTBAL.FID` ← `T_CN_BANKACNTBALENTRY.FID` （Reference_25）

### 81. `T_CN_BANKACNTBALINIT` — T_CN_BANKACNTBALINIT（银行存款期初表头）

- 字段 **15** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 2 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_BANKACNTBALINITENTRY.FID |
| 3 | FDATE | 业务日期 | datetime | - |  |  |
| 4 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 10 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 11 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 12 | FIsSameOrg | 是否相同组织 | char(1) | 1 | ✓ |  |
| 13 | FPAYORGID | 收款组织 | int | - | ✓ |  |
| 14 | FMAINBOOKID | 本位币 | int | - | ✓ |  |
| 15 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_BANKACNTBALINIT.FID` ← `T_CN_BANKACNTBALINITENTRY.FID` （Reference_4）

### 82. `T_CN_BANKACNTSTATE` — T_CN_BANKACNTSTATE（银行对账单表头）

- 字段 **25** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_BANKACNTSTATEENTRY.FID |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 4 | FBEGINDATE | 起始日期 | datetime | - |  |  |
| 5 | FENDDATE | 结束日期 | datetime | - |  |  |
| 6 | FBANKID | 银行 | int | - | ✓ |  |
| 7 | FBANKACNTID | 银行账号 | int | - | ✓ |  |
| 8 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 9 | FALLDEBITAMOUNT | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FALLCREDITAMOUNT | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDEBITCOUNT | 借方笔数 | int | - | ✓ |  |
| 12 | FCREDITCOUNT | 贷方笔数 | int | - | ✓ |  |
| 13 | FFIRSTBALAMOUNT | 首笔余额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FLASTBALAMOUNT | 末笔余额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 16 | FCREATORID | 创建人 | int | - | ✓ |  |
| 17 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 18 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 19 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 20 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 21 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 22 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 23 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 24 | FCANCELLERID | 作废人内码 | int | - | ✓ |  |
| 25 | FCANCELDATE | 作废日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_BANKACNTSTATE.FID` ← `T_CN_BANKACNTSTATEENTRY.FID` （Reference_36）

### 83. `T_CN_BANKTRANSBILL` — T_CN_BANKTRANSBILL（银行转账单表头）

- 字段 **20** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_BANKTRANSBILLENTRY.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 5 | FDATE | 业务日期 | datetime | - |  |  |
| 6 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 7 | FPAYORGID | 收款组织 | int | - | ✓ |  |
| 8 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 11 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 13 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 14 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 15 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 16 | FCANCELLERID | 作废人内码 | int | - | ✓ |  |
| 17 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 18 | FCOMMENT | 备注 | nvarchar(255) | 255 | ✓ |  |
| 19 | FMAINBOOKID | 本位币 | int | - | ✓ |  |
| 20 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_BANKTRANSBILL.FID` ← `T_CN_BANKTRANSBILLENTRY.FID` （Reference_52）

### 84. `T_CN_BANKTRANSCFG` — T_CN_BANKTRANSCFG（银行存取款类单据配置表头）

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_CN_BANKTRANSCFGENTRY.FID |
| 2 | FBillNo | 单据编码 | varchar(80) | 80 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 状态 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_BANKTRANSCFG.FID` ← `T_CN_BANKTRANSCFGENTRY.FID` （Reference_27）

### 85. `T_CN_BILLRECSETTLE` — T_CN_BILLRECSETTLE（应收票据结算单）

- 字段 **33** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_BILLRECSETTLEENTRY.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 5 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 6 | FBILLTYPE | 票据类型 | varchar(20) | 20 | ✓ |  |
| 7 | FBILLBILLNO | 票据流水号 | nvarchar(80) | 80 | ✓ |  |
| 8 | FBILLNUMBER | 票据号 | nvarchar(80) | 80 | ✓ |  |
| 9 | FCUSTOMERID | 客户 | int | - | ✓ |  |
| 10 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 11 | FBILLRECID | 应收票据内码 | int | - | ✓ |  |
| 12 | FSETTLESTATUS | 结算状态 | varchar(20) | 20 | ✓ |  |
| 13 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 14 | FCREATORID | 创建人 | int | - | ✓ |  |
| 15 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 16 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 17 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 18 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 19 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 20 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 21 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 22 | FCANCELLERID | 作废人内码 | int | - | ✓ |  |
| 23 | FENDORSETYPE | 背书类型 | varchar(20) | 20 | ✓ |  |
| 24 | FRELATEDBILLID | 关联单据内码 | int | - | ✓ |  |
| 25 | FPAYORGID | 收款组织 | int | - | ✓ |  |
| 26 | FIsSameOrg | 是否相同组织 | char(1) | 1 | ✓ |  |
| 27 | FOPERINDENTIFY | 操作标识 | varchar(36) | 36 | ✓ |  |
| 28 | FSOURCERETURN | 背书来源 | char(1) | 1 | ✓ |  |
| 29 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 30 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 31 | FMAINBOOKID | 主账簿本位币 | int | - | ✓ |  |
| 32 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 33 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_BILLRECSETTLE.FID` ← `T_CN_BILLRECSETTLEENTRY.FID` （Reference_57）

### 86. `T_CN_BLENDDATA` — T_CN_BLENDDATA（银行对账勾对记录）

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 勾对内码 | int | - | ✓ | PK; 被引用→T_CN_BLENDDATAENTRY.FID |
| 2 | FBILLNO | 勾对编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDATE | 勾对日期 | datetime | - | ✓ |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FBANKID | 银行 | int | - | ✓ |  |
| 6 | FBANKACNTID | 银行账号 | int | - | ✓ |  |
| 7 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 8 | FMAXBILLDATE | 最大业务日期 | datetime | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_BLENDDATA.FID` ← `T_CN_BLENDDATAENTRY.FID` （Reference_38）

### 87. `T_CN_CANCELAPPLY` — T_CN_CANCELAPPLY(银行账户销户单)

- 字段 **24** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_CANCELAPPLY_L.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 4 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FCANCELORGID | 销户申请组织 | int | - | ✓ |  |
| 9 | FDATE | 申请日期 | datetime | - |  |  |
| 10 | FCANCELREASON | 销户事由 | nvarchar(255) | 255 |  |  |
| 11 | FCANCELREASON_TAG | 销户事由_tag | image | - |  |  |
| 12 | FCANCELLERID | 作废人 | int | - |  |  |
| 13 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 14 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 15 | FAPPROVERID | 审核人 | int | - |  |  |
| 16 | FCANCELSTATUS | 作废状态 | char(1) | 1 |  |  |
| 17 | FAPPLYBANKID | 申请销户银行账号 | int | - | ✓ |  |
| 18 | FBANKID | 开户银行 | nvarchar(255) | 255 |  |  |
| 19 | FACCOUNTPROPERTY | 账户收支属性 | nvarchar(20) | 20 |  |  |
| 20 | FCREATEORGID | 账号创建组织 | nvarchar(255) | 255 |  |  |
| 21 | FUSEORGID | 账号使用组织 | nvarchar(255) | 255 |  |  |
| 22 | FPROVINCE | 省 | nvarchar(100) | 100 |  |  |
| 23 | FCITY | 城市 | nvarchar(255) | 255 |  |  |
| 24 | FDISTRICT | 地区 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_CANCELAPPLY.FID` ← `T_CN_CANCELAPPLY_L.FID` （销户申请单关系）

### 88. `T_CN_CASHACCESSBILL` — T_CN_CASHACCESSBILL（现金存取单）

- 字段 **20** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_CASHACCESSBILLENTRY.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 5 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 6 | FSETTLEORGID | 结算组织 | int | - |  |  |
| 7 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 10 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 13 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 14 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 15 | FCANCELLERID | 作废人内码 | int | - | ✓ |  |
| 16 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 17 | FCOMMENT | 备注 | nvarchar(255) | 255 | ✓ |  |
| 18 | FPAYORGID | 收款组织 | int | - | ✓ |  |
| 19 | FMAINBOOKID | 主账簿本位币 | int | - | ✓ |  |
| 20 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_CASHACCESSBILL.FID` ← `T_CN_CASHACCESSBILLENTRY.FID` （Reference_7）

### 89. `T_CN_CASHACCOUNT` — T_CN_CASHACCOUNT（现金账号）

- 字段 **16** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 现金账号内码 | int | - | ✓ | PK; 被引用→T_CN_CASHACCOUNT_L.FID |
| 2 | FNUMBER | 现金账号编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FCREATORID | 创建人 | int | - | ✓ |  |
| 4 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 5 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 6 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 7 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 8 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 9 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 10 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 11 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 12 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 13 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 14 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 15 | FDEFCREATORID | 创建人默认账户 | int | - | ✓ |  |
| 16 | FMASTERID | 唯一标识ID | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_CASHACCOUNT.FID` ← `T_CN_CASHACCOUNT_L.FID` （多语言关系）

### 90. `T_CN_CASHBALANCE` — T_CN_CASHBALANCE（现金余额表表头）

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_CASHBALANCEENTY.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 4 | FPAYORGID | 收付款组织 | int | - | ✓ |  |
| 5 | FDATE | 结账日期 | datetime | - |  |  |
| 6 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 7 | FMAINBOOKCURID | 本位币 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_CASHBALANCE.FID` ← `T_CN_CASHBALANCEENTY.FID` （Reference_19）

### 91. `T_CN_CASHBALINIT` — T_CN_CASHBALINIT（现金期初表头）

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 2 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_CASHBALINITENTRY.FID |
| 3 | FDATE | 业务日期 | datetime | - |  |  |
| 4 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 5 | FPAYORGID | 收款组织 | int | - | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 11 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 12 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 13 | FMAINBOOKID | 本位币 | int | - | ✓ |  |
| 14 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_CASHBALINIT.FID` ← `T_CN_CASHBALINITENTRY.FID` （Reference_8）

### 92. `T_CN_CASHCHECK` — T_CN_CASHCHECK（现金盘点表表头）

- 字段 **23** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_CASHCHECKENTRY.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDATE | 盘点日期 | datetime | - | ✓ |  |
| 4 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 5 | FPAYORGID | 收款组织 | int | - | ✓ |  |
| 6 | FCASHIERID | 出纳员 | int | - | ✓ |  |
| 7 | FINSPECTORID | 监盘员 | int | - | ✓ |  |
| 8 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 9 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 10 | FCASHACCOUNT | 现金账号 | int | - | ✓ |  |
| 11 | FALLAMOUNT | 盘点总金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FBALAMOUNT | 账面余额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FDIFFAMOUNT | 金额差异 | decimal(23,10) | 23 | ✓ |  |
| 14 | FCREATORID | 创建人 | int | - | ✓ |  |
| 15 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 16 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 17 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 18 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 19 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 20 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 21 | FCANCELLERID | 作废人内码 | int | - | ✓ |  |
| 22 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 23 | FCOMMENT | 备注 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_CASHCHECK.FID` ← `T_CN_CASHCHECKENTRY.FID` （Reference_13）

### 93. `T_CN_CASHFEXCHANGBILL` — T_CN_CASHFEXCHANGBILL(现金购汇单表头)

- 字段 **19** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_CASHFEXCHANGBILLENTRY.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 5 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 6 | FPAYORGID | 收款组织 | int | - | ✓ |  |
| 7 | FMAINBOOKID | 本位币 | int | - | ✓ |  |
| 8 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 9 | FCOMMENT | 备注 | nvarchar(255) | 255 | ✓ |  |
| 10 | FCREATORID | 创建人 | int | - | ✓ |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 12 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 13 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 14 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 15 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 16 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 17 | FCANCELLERID | 作废人 | int | - | ✓ |  |
| 18 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 19 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_CASHFEXCHANGBILL.FID` ← `T_CN_CASHFEXCHANGBILLENTRY.FID` （现金购汇表头表体关系）

### 94. `T_CN_CASHTRANSBILL` — T_CN_CASHTRANSBILL(现金转账单表头)

- 字段 **21** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_CASHTRANSBILLENTRY.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 5 | FDATE | 业务日期 | datetime | - |  |  |
| 6 | FPAYORGID | 收款组织 | int | - | ✓ |  |
| 7 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 10 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 13 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 14 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 15 | FCANCELLERID | 作废人 | int | - | ✓ |  |
| 16 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 17 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 18 | FCOMMENT | 备注 | nvarchar(255) | 255 | ✓ |  |
| 19 | FMAINBOOKID | 本位币 | int | - | ✓ |  |
| 20 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 21 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_CASHTRANSBILL.FID` ← `T_CN_CASHTRANSBILLENTRY.FID` （FK_CN_CASHTRANSBILLENTRY）

### 95. `T_CN_ENTRYACCOUNT` — T_CN_ENTRYACCOUNT(登帐设置表头)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_ENTRYACCOUNTENTRY.FID |
| 2 | FACCOUNTSYSTEM | 登账核算体系 | int | - | ✓ |  |
| 3 | FDATE | 日期 | char(1) | 1 | ✓ |  |
| 4 | FSUMMARY | 摘要 | char(1) | 1 | ✓ |  |
| 5 | FACCOUNTRULE | 银行账号取值规则 | char(1) | 1 | ✓ |  |
| 6 | FCASHACCTRULE | 现金账号取值规则 | char(1) | 1 | ✓ |  |
| 7 | FSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 8 | FIMPORTTYPE | 引入方式 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_ENTRYACCOUNT.FID` ← `T_CN_ENTRYACCOUNTENTRY.FID` （FK_CN_ACCOUNTREQENTRY）

### 96. `T_CN_INITNOTREACH` — T_CN_INITNOTREACH（期初未达）

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 期初未达内码 | int | - | ✓ | PK; 被引用→T_CN_INITNOTREACHENTRY.FID |
| 2 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 3 | FTYPE | 期初未达类型 | char(1) | 1 | ✓ |  |
| 4 | FBANKACNTID | 银行账号内码 | int | - | ✓ |  |
| 5 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 6 | FPAYORGID | 收付组织内码 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_INITNOTREACH.FID` ← `T_CN_INITNOTREACHENTRY.FID` （Reference_2）

### 97. `T_CN_INNERACCOUNT` — T_CN_INNERACCOUNT（内部账户）

- 字段 **22** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内部账户内码 | int | - | ✓ | PK; 被引用→T_CN_INNERACCOUNT_L.FID |
| 2 | FNUMBER | 内部账户编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FCREATORID | 创建人 | int | - | ✓ |  |
| 4 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 5 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 6 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 7 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 8 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 9 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 10 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 11 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 12 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 13 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 14 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 15 | FMAPPINGORGID | 对应组织 | int | - | ✓ |  |
| 16 | FMASTERID | 唯一标识ID | int | - | ✓ |  |
| 17 | FOVERDRAFTTYPE | 透支方式 | char(1) | 1 | ✓ |  |
| 18 | FOVERLIMITAMT | 透支额度 | decimal(23,10) | 23 | ✓ |  |
| 19 | FLOWBALANCE | 最低存款余额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FISOVERREMIND | 透支提醒 | char(1) | 1 | ✓ |  |
| 21 | FOrgSetGroup | 组织开设单选组 | nvarchar(20) | 20 | ✓ |  |
| 22 | FISDEFAULTINNERACCT | 默认内部账号 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_INNERACCOUNT.FID` ← `T_CN_INNERACCOUNT_L.FID` （多语言关系）

### 98. `T_CN_INNERACCTADJUST` — T_CN_INNERACCTADJUST（内部账户调整单）

- 字段 **25** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_INNERACCTADJUSTENTRY.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 5 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 6 | FINNERACCOUNTID | 内部账户 | int | - | ✓ |  |
| 7 | FMAPPINGORGID | 对应组织 | int | - | ✓ |  |
| 8 | FCREATEORGID | 开设组织 | int | - | ✓ |  |
| 9 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 10 | FMAINBOOKID | 本位币 | int | - | ✓ |  |
| 11 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 12 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 13 | FADJUSTAMOUNT | 调整金额 | decimal(23,10) | 23 |  |  |
| 14 | FADJUSTAMOUNTLOC | 调整金额本位币 | decimal(23,10) | 23 |  |  |
| 15 | FDESCRIPTION | 备注 | nvarchar(255) | 255 | ✓ |  |
| 16 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 17 | FCREATORID | 创建人 | int | - | ✓ |  |
| 18 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 19 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 20 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 21 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 22 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 23 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 24 | FCANCELLERID | 作废人内码 | int | - | ✓ |  |
| 25 | FCANCELDATE | 作废日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_INNERACCTADJUST.FID` ← `T_CN_INNERACCTADJUSTENTRY.FID` （Reference_116）

### 99. `T_CN_INNERACTINIT` — T_CN_INNERACTINIT（收付内部账户期初表头）

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_INNERACTINITENTRY.FID |
| 2 | FBILLNO | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FFUNDSORGID | 资金组织 | int | - | ✓ |  |
| 4 | FPAYORGID | 收付组织 | int | - | ✓ |  |
| 5 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 6 | FDATE | 业务日期 | datetime | - |  |  |
| 7 | FCREATORID | 创建人 | int | - | ✓ |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 9 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 10 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 11 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 12 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 13 | FMAINBOOKID | 本位币 | int | - | ✓ |  |
| 14 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_INNERACTINIT.FID` ← `T_CN_INNERACTINITENTRY.FID` （收付内部账户期初表头表体对应关系）

### 100. `T_CN_INNERBillACCOUNT` — T_CN_INNERBillACCOUNT(内部票据账户)

- 字段 **17** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内部票据账户内码 | int | - | ✓ | PK; 被引用→T_CN_INNERBillACCOUNT_L.FID |
| 2 | FNUMBER | 内部票据账户编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FOrgSetGroup | 组织开设单选组 | varchar(20) | 20 | ✓ |  |
| 4 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 5 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FCREATORID | 创建人 | int | - | ✓ |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 10 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 11 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 12 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 13 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 14 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 15 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 16 | FMAPPINGORGID | 对应组织 | int | - | ✓ |  |
| 17 | FMASTERID | 唯一标识ID | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_INNERBillACCOUNT.FID` ← `T_CN_INNERBillACCOUNT_L.FID` （内部票据账户关系）

### 101. `T_CN_JOURNAL` — T_CN_JOURNAL(手工日记账)

- 字段 **30** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_JOURNALENTRY.FID |
| 2 | FBILLTYPEID | 单据类型内码 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 5 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 6 | FPAYORGID | 收付组织 | int | - | ✓ |  |
| 7 | FACCTBOOKID | 账薄内码 | int | - | ✓ |  |
| 8 | FSTARTPERIOD | 会计期间 | varchar(20) | 20 | ✓ |  |
| 9 | FACCOUNTID | 科目内码 | int | - | ✓ |  |
| 10 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 11 | FMAINBOOKID | 主账簿本位币内码 | int | - | ✓ |  |
| 12 | FEXCHANGETYPE | 汇率类型内码 | int | - | ✓ |  |
| 13 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 14 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 15 | FCREATORID | 创建人 | int | - | ✓ |  |
| 16 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 17 | FMODIFIERID | 最新修改人 | int | - | ✓ |  |
| 18 | FMODIFYDATE | 最新修改日期 | datetime | - |  |  |
| 19 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 20 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 21 | FCANCELLERID | 作废人内码 | int | - |  |  |
| 22 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 23 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 24 | FSOURCETYPE | 来源类型 | char(1) | 1 | ✓ |  |
| 25 | FVOUENTRYID | 凭证分录内码 | nvarchar(100) | 100 |  |  |
| 26 | FVOUCHERID | 凭证内码 | nvarchar(100) | 100 |  |  |
| 27 | FDEBITSUMAMOUNT | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 28 | FCREDITSUMAMOUNT | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 29 | FDEBITSUMAMOUNTLOC | 借方金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 30 | FCREDITSUMAMOUNTLOC | 贷方金额本位币 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_JOURNAL.FID` ← `T_CN_JOURNALENTRY.FID` （FK_CN_JOURNALENTRY）

### 102. `T_CN_OPENAPPLY` — T_CN_OPENAPPLY(开户申请单)

- 字段 **29** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_OPENAPPLY_L.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FDATE | 申请日期 | datetime | - |  |  |
| 8 | FCREATEORGID | 开户组织 | int | - | ✓ |  |
| 9 | FACCOUNTPROPERTY | 账户收支属性 | varchar(20) | 20 | ✓ |  |
| 10 | FOPENREASON_TAG | 开户事由_tag | image | - |  |  |
| 11 | FOPENREASON | 开户事由 | nvarchar(255) | 255 |  |  |
| 12 | FCANCELLERID | 作废人 | int | - |  |  |
| 13 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 14 | FCNAPS | 联行号 | nvarchar(255) | 255 |  |  |
| 15 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 16 | FBANKTYPE | 银行 | int | - |  |  |
| 17 | FPROVINCE | 省 | int | - |  |  |
| 18 | FCITY | 城市 | int | - |  |  |
| 19 | FAPPROVERID | 审核人 | int | - |  |  |
| 20 | FDISTRICT | 地区 | int | - |  |  |
| 21 | FACNTAREACODE | 账户地区码 | nvarchar(255) | 255 |  |  |
| 22 | FCANCELSTATUS | 作废状态 | char(1) | 1 |  |  |
| 23 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 24 | FOPENED | 开户状态 | char(1) | 1 |  |  |
| 25 | FBANKID | 开户银行 | int | - |  |  |
| 26 | FBANKNAME | 开户银行名称 | nvarchar(255) | 255 |  |  |
| 27 | FNAME | 账户名称 | nvarchar(255) | 255 |  |  |
| 28 | FOPENADDRESSREC | 银行地址 | nvarchar(255) | 255 |  |  |
| 29 | FAPPLYORGID | 申请组织 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_OPENAPPLY.FID` ← `T_CN_OPENAPPLY_L.FID` （开户申请单关系）

### 103. `T_CN_PARVALUE` — T_CN_PARVALUE（现金面值表头）

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_CN_PARVALUEENTRY.FID |
| 2 | FNUMBER | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCURRENCYID | 币别 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_PARVALUE.FID` ← `T_CN_PARVALUEENTRY.FID` （Reference_16）

### 104. `T_CN_PAYAPPLY` — T_CN_PAYAPPLY(付款申请单表头)

- 字段 **49** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_CN_PAYAPPLYENTRY.FID |
| 2 | FBILLTYPEID | 单据类型 | nvarchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 4 | FDATE | 申请日期 | datetime | - | ✓ |  |
| 5 | FCONTACTUNITTYPE | 往来单位类型 | nvarchar(36) | 36 | ✓ |  |
| 6 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 7 | FRECTUNITTYPE | 收款单位类型 | nvarchar(36) | 36 | ✓ |  |
| 8 | FRECTUNIT | 收款单位 | int | - | ✓ |  |
| 9 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 10 | FPAYAMOUNTFOR_H | 应付金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FAPPLYAMOUNTFOR_H | 申请付款金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 13 | FPAYORGID | 付款组织 | int | - | ✓ |  |
| 14 | FPURCHASEORGID | 采购组织 | int | - |  |  |
| 15 | FPURCHASEDEPTID | 采购部门 | int | - |  |  |
| 16 | FPURCHASERID | 采购员 | int | - |  |  |
| 17 | FSALEORGID | 销售组织 | int | - |  |  |
| 18 | FSALEDEPTID | 销售部门 | int | - |  |  |
| 19 | FSALEERID | 销售员 | int | - |  |  |
| 20 | FDEPARTMENT | 部门 | int | - |  |  |
| 21 | FACCOUNTSYSTEM | 会计核算体系 | int | - | ✓ |  |
| 22 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 23 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 24 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 25 | FCREATORID | 创建人 | int | - |  |  |
| 26 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 27 | FMODIFIERID | 修改人 | int | - |  |  |
| 28 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 29 | FAPPROVERID | 审核人 | int | - |  |  |
| 30 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 31 | FCANCELLERID | 作废人 | int | - |  |  |
| 32 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 33 | FMAINBOOKID | 本位币 | int | - |  |  |
| 34 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 |  |  |
| 35 | FEXCHANGETYPE | 汇率类型 | int | - |  |  |
| 36 | FSOURCESYSTEM | 来源系统 | char(1) | 1 | ✓ |  |
| 37 | FISCREDIT | 是否信贷业务 | char(1) | 1 | ✓ |  |
| 38 | FBANKACTID | 银行账号 | int | - | ✓ |  |
| 39 | FAPPLYORGID | 申请组织 | int | - | ✓ |  |
| 40 | FSCANPOINT | 扫描点 | int | - | ✓ |  |
| 41 | FCLOSESTATUS | 关闭状态 | char(1) | 1 | ✓ |  |
| 42 | FCLOSERID | 关闭人 | int | - |  |  |
| 43 | FCLOSEDATE | 关闭日期 | datetime | - |  |  |
| 44 | FSETTLECUR | 结算币别 | int | - |  |  |
| 45 | FSETTLERATE | 结算汇率 | decimal(23,10) | 23 |  |  |
| 46 | FREALAPPLYAMOUNTFOR | 实际申请金额 | decimal(23,10) | 23 |  |  |
| 47 | FAPPLYAMOUNT | 申请付款金额本位币 | decimal(23,10) | 23 |  |  |
| 48 | FPURCHASERGROUPID | 采购组 | int | - | ✓ |  |
| 49 | FSALEGROUPID | 销售组 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_PAYAPPLY.FID` ← `T_CN_PAYAPPLYENTRY.FID` （FK_CN_PAYREQENTRY）

### 105. `T_CN_RECPAYPURPOSE` — T_CN_RECPAYPURPOSE（收付款用途）

- 字段 **16** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_CN_RECPAYPURPOSE_L.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FRECPAYTYPE | 收付款类型 | char(1) | 1 | ✓ |  |
| 4 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 5 | FFINMANEGEMENT | 财务处理 | char(1) | 1 | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 11 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 12 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 13 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 14 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 15 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 16 | FISSYSPRESET | 系统预设 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_RECPAYPURPOSE.FID` ← `T_CN_RECPAYPURPOSE_L.FID` （Reference_75）

### 106. `T_CN_SPECIALBILLTYPE` — T_CN_SPECIALBILLTYPE（特殊单据类型）

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据类型内码 | int | - | ✓ | PK; 被引用→T_CN_SPECIALBILLTYPE_L.FID |
| 2 | FBILLTYPEID | 单据类型ID | nvarchar(255) | 255 | ✓ |  |
| 3 | FBIZOBJECT | 业务对象 | varchar(36) | 36 | ✓ |  |
| 4 | FISCONDITION | 是否有前提条件 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CN_SPECIALBILLTYPE.FID` ← `T_CN_SPECIALBILLTYPE_L.FID` （Reference_113）

### 107. `T_FA_BORROW` — T_FA_BORROW(资产借用单)

- 字段 **20** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_BORROWENTRY.FID |
| 2 | FBILLNO | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | nvarchar(36) | 36 | ✓ |  |
| 4 | FBORROWDATE | 借用日期 | datetime | - |  |  |
| 5 | FOWNERORGID | 货主组织 | int | - | ✓ |  |
| 6 | FBORROWORGID | 借用组织 | int | - | ✓ |  |
| 7 | FBORROWDEPTID | 借用部门 | int | - | ✓ |  |
| 8 | FBORROWERID | 借用人 | int | - | ✓ |  |
| 9 | FCREATEORGID | 创建组织 | int | - |  |  |
| 10 | FCREATORID | 创建人 | int | - |  |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FUSEORGID | 使用组织 | int | - |  |  |
| 13 | FMODIFIERID | 修改人 | int | - |  |  |
| 14 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 15 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 16 | FAPPROVERID | 审核人 | int | - |  |  |
| 17 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 18 | FCANCELLERID | 作废人 | int | - |  |  |
| 19 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 20 | FCANCELSTATUS | 作废状态 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_BORROW.FID` ← `T_FA_BORROWENTRY.FID` （Reference_69）

### 108. `T_FA_COUNTINGSHEET` — T_FA_COUNTINGSHEET（盘盈盘亏单）

- 字段 **22** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_COUNTINGSHEETENTRY.FID |
| 2 | FBillNo | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FBillTypeId | 单据类型 | nvarchar(36) | 36 | ✓ |  |
| 4 | FAssetOrgId | 资产组织 | int | - | ✓ |  |
| 5 | FInventSchemeId | 盘点方案内码 | int | - | ✓ |  |
| 6 | FCountRptId | 资产盘点表内码 | int | - | ✓ |  |
| 7 | FCountRptNo | 资产盘点表编号 | nvarchar(30) | 30 | ✓ |  |
| 8 | FIsProfit | 是否盘盈 | char(1) | 1 | ✓ |  |
| 9 | FInventPosition | 盘点资产位置 | char(1) | 1 | ✓ |  |
| 10 | FInventUseDept | 盘点使用部门 | char(1) | 1 | ✓ |  |
| 11 | FInventUser | 盘点使用人 | char(1) | 1 | ✓ |  |
| 12 | FPositionFullName | 资产位置显示全称 | char(1) | 1 | ✓ |  |
| 13 | FCREATORID | 创建人 | int | - |  |  |
| 14 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 15 | FMODIFIERID | 修改人 | int | - |  |  |
| 16 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 17 | FAPPROVERID | 审核人 | int | - |  |  |
| 18 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 19 | FCANCELLERID | 作废人 | int | - |  |  |
| 20 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 21 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 22 | FCANCELSTATUS | 作废状态 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_COUNTINGSHEET.FID` ← `T_FA_COUNTINGSHEETENTRY.FID` （FK_FA_COUNTINGSHEETENTRY）

### 109. `T_FA_DEPRADJUST` — T_FA_DEPRADJUST(折旧调整单)

- 字段 **19** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_DEPRADJUSTENTRY.FID |
| 2 | FBILLNO | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 4 | Fyear | 年度 | int | - | ✓ |  |
| 5 | FPeriod | 期间 | int | - | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - |  |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFIERID | 修改人 | int | - |  |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FAPPROVERID | 审核人 | int | - |  |  |
| 11 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 12 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 13 | FCANCELLERID | 作废人 | int | - |  |  |
| 14 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 15 | FCANCELSTATUS | 作废状态 | char(1) | 1 |  |  |
| 16 | FCurrencyID | 币别 | int | - | ✓ |  |
| 17 | FOwnerOrgID | 货主组织 | int | - | ✓ |  |
| 18 | FTransDate | 业务日期 | datetime | - |  |  |
| 19 | FISAFFECTNEXTPERIOD | 是否影响下一期 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_DEPRADJUST.FID` ← `T_FA_DEPRADJUSTENTRY.FID` （Reference_70）

### 110. `T_FA_DEPRMETHODITEM` — T_FA_DEPRMETHODITEM（折旧方法元素表）

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 元素内码 | int | - | ✓ | PK; 被引用→T_FA_DEPRMETHODITEM_L.FID |
| 2 | FFIELDTYPE | 字段类型 | char(1) | 1 |  |  |
| 3 | FGETDATAFIELD | 对应的取数字段 | nvarchar(255) | 255 |  |  |
| 4 | FNUMBER | 编码 | nvarchar(30) | 30 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_DEPRMETHODITEM.FID` ← `T_FA_DEPRMETHODITEM_L.FID` （FL_FA_DEPRMETHODITEM_L）

### 111. `T_FA_DEPRPOLICY` — T_FA_DEPRPOLICY(折旧政策)

- 字段 **20** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPOLICYID | 内码 | int | - | ✓ | 被引用→T_FA_DEPRPOLICY_L.FPOLICYID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCLEARDEPRPOLICY | 新增、清理折旧政策 | char(1) | 1 | ✓ |  |
| 4 | FISAFFECTDEPR | 变动当期即影响折旧 | char(1) | 1 | ✓ |  |
| 5 | FCREATEORGID | 创建组织 | int | - |  |  |
| 6 | FCREATORID | 创建人 | int | - |  |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FUSEORGID | 使用组织 | int | - |  |  |
| 9 | FMODIFIERID | 修改人 | int | - |  |  |
| 10 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 11 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 12 | FAPPROVERID | 审核人 | int | - |  |  |
| 13 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 14 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 15 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 16 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 17 | FMASTERID | 组织隔离字段 | int | - |  |  |
| 18 | FISSYSPRESET | 系统预设 | char(1) | 1 | ✓ |  |
| 19 | FAFFECTPRPOLICY | 折旧要素变动时按静态折旧方法计算 | char(1) | 1 | ✓ |  |
| 20 | FISDEPRASBEFORE | 开始使用期间早于入账期间的卡片新增当期不提折旧 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_DEPRPOLICY.FPOLICYID` ← `T_FA_DEPRPOLICY_L.FPOLICYID` （Reference_3）

### 112. `T_FA_INVENTSCHEME` — T_FA_INVENTSCHEME(盘点方案)

- 字段 **27** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_INVENTSCHEME_L.FID |
| 2 | FBILLNO | 盘点方案编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FASSETORGID | 资产组织 | int | - | ✓ |  |
| 4 | FFROMASSETTYPEID | 资产类别（from） | int | - |  |  |
| 5 | FTOASSETTYPEID | 资产类别（to） | int | - |  |  |
| 6 | FFROMASSETID | 资产编码（from） | int | - |  |  |
| 7 | FTOASSETID | 资产编码（to） | int | - |  |  |
| 8 | FFROMPOSITIONID | 资产位置（from） | int | - |  |  |
| 9 | FTOPOSITIONID | 资产位置（to） | int | - |  |  |
| 10 | FFROMUSEDEPTID | 使用部门（from） | int | - |  |  |
| 11 | FTOUSEDEPTID | 使用部门（to） | int | - |  |  |
| 12 | FOwnerOrgNo | 货主组织编码 | varchar(255) | 255 | ✓ |  |
| 13 | FInventUser | 盘点使用人 | char(1) | 1 | ✓ |  |
| 14 | FInventUseDept | 盘点使用部门 | char(1) | 1 | ✓ |  |
| 15 | FInventPosition | 盘点资产位置 | char(1) | 1 | ✓ |  |
| 16 | FPositionFullName | 资产位置显示全称 | char(1) | 1 | ✓ |  |
| 17 | FCREATORID | 创建人 | int | - |  |  |
| 18 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 19 | FMODIFIERID | 修改人 | int | - |  |  |
| 20 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 21 | FAPPROVERID | 审核人 | int | - |  |  |
| 22 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 23 | FCANCELLERID | 作废人 | int | - |  |  |
| 24 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 25 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 26 | FCANCELSTATUS | 作废状态 | char(1) | 1 |  |  |
| 27 | FADVANCECONDITIONXML | 高级查询方案 | xml | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_INVENTSCHEME.FID` ← `T_FA_INVENTSCHEME_L.FID` （FK_FA_INVENTSCHEME_L）

### 113. `T_FA_PICKING` — T_FA_PICKING(资产领用单)

- 字段 **16** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_PICKINGENTRY.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | nvarchar(36) | 36 | ✓ |  |
| 4 | FPICKINGDATE | 领用日期 | datetime | - | ✓ |  |
| 5 | FPICKTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 6 | FOWNERORGID | 货主组织 | int | - | ✓ |  |
| 7 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 8 | FCREATORID | 创建人 | int | - |  |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FMODIFIERID | 修改人 | int | - |  |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FAPPROVERID | 审核人 | int | - |  |  |
| 13 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 14 | FSOURCEBILLID | 源单Id | nvarchar(255) | 255 |  |  |
| 15 | FPREPOSITIONID | 变更前资产位置 | int | - | ✓ |  |
| 16 | FPOSITIONID | 变更后资产位置 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_PICKING.FID` ← `T_FA_PICKINGENTRY.FID` （REF_PICKING_PICKINGENTRY）

### 114. `T_FA_POSITION` — T_FA_POSITION(资产位置）

- 字段 **16** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FA_POSITION_L.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 4 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FAPPROVERID | 审核人 | int | - |  |  |
| 10 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 11 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 12 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 13 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 14 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 15 | FISSYSPRESET | 系统预置 | char(1) | 1 |  |  |
| 16 | FMASTERID | 组织隔离字段 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_POSITION.FID` ← `T_FA_POSITION_L.FID` （FK_FA_POSITION_L）

### 115. `T_FA_WorkLoad` — T_FA_WorkLoad(工作量管理)

- 字段 **13** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_FA_WorkLoadEntity.FID |
| 2 | FBillNo | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 4 | FCreatorId | 创建人 | int | - |  |  |
| 5 | FCreateDate | 创建日期 | datetime | - |  |  |
| 6 | FModifierId | 修改人 | int | - |  |  |
| 7 | FModifyDate | 修改日期 | datetime | - |  |  |
| 8 | FApproverId | 审核人 | int | - |  |  |
| 9 | FApproveDate | 审核日期 | datetime | - |  |  |
| 10 | FAcctPolicyId | 会计政策 | int | - | ✓ |  |
| 11 | FOwnerOrgID | 货主组织 | int | - | ✓ |  |
| 12 | FYear | 年 | int | - |  |  |
| 13 | FPeriod | 期 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FA_WorkLoad.FID` ← `T_FA_WorkLoadEntity.FID` （Reference_1）

### 116. `T_FIN_DUECALMETHOD` — T_FIN_DUECALMETHOD(到期日确定方式)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FIN_DUECALMETHOD_L.FPKID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FODCONFIRMMETHOD | 到期日确定方式 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FIN_DUECALMETHOD.FID` ← `T_FIN_DUECALMETHOD_L.FPKID` （Reference_110）

### 117. `T_FIN_OTHERS` — T_FIN_OTHERS(其他)

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_FIN_OTHERS_L.FPKID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 4 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 10 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 11 | FMASTERID | 组织隔离字段 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_FIN_OTHERS.FID` ← `T_FIN_OTHERS_L.FPKID` （Reference_111）

### 118. `T_GL_ADJUSTPERIOD` — T_GL_ADJUSTPERIOD(调整期间)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FADJUSTPERIODID | 内码 | int | - | ✓ | 被引用→T_GL_ADJUSTPERIOD_L.FADJUSTPERIODID |
| 2 | FBOOKID | 账簿内码 | int | - | ✓ |  |
| 3 | FYEAR | 会计年度 | int | - | ✓ |  |
| 4 | FADJUSTPERIOD | 调整期间 | int | - | ✓ |  |
| 5 | FADJUSTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_GL_ADJUSTPERIOD.FADJUSTPERIODID` ← `T_GL_ADJUSTPERIOD_L.FADJUSTPERIODID` （Reference_18）

### 119. `T_GL_VOUCHER` — t_gl_voucher(凭证)

- 字段 **44** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 内码 | int | - | ✓ | 被引用→T_GL_VOUCHERENTRY.FVoucherID |
| 2 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |
| 3 | FACCTORGID | 核算组织内码 | int | - | ✓ |  |
| 4 | FDATE | 日期 | datetime | - | ✓ |  |
| 5 | FYEAR | 年 | int | - | ✓ |  |
| 6 | FPERIOD | 期 | int | - | ✓ |  |
| 7 | FBILLNO | 序号 | nvarchar(30) | 30 | ✓ |  |
| 8 | FVOUCHERGROUPID | 凭证字 | int | - | ✓ |  |
| 9 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |
| 10 | FATTACHMENTS | 附件数 | int | - |  |  |
| 11 | FINTERNALIND | 来源 | nvarchar(50) | 50 |  |  |
| 12 | FREFERENCE | 参考信息 | nvarchar(255) | 255 |  |  |
| 13 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 14 | FSETTLENO | 结算号 | nvarchar(510) | 510 |  |  |
| 15 | FBASECURRENCYID | 本位币 | int | - | ✓ |  |
| 16 | FDEBITTOTAL | 借方总金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FCREDITTOTAL | 贷方总金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FCASHIERID | 出纳 | int | - | ✓ |  |
| 19 | FCREATORID | 创建人 | int | - | ✓ |  |
| 20 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 21 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 22 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 23 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 24 | FCHECKED | 是否审核 | char(1) | 1 | ✓ |  |
| 25 | FCHECKERID | 审核 | int | - | ✓ |  |
| 26 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 27 | FPOSTED | 是否过账 | char(1) | 1 | ✓ |  |
| 28 | FPOSTERID | 过账 | int | - | ✓ |  |
| 29 | FPOSTDATE | 过账日期 | datetime | - |  |  |
| 30 | FAdjustPeriod | 调整期 | int | - | ✓ |  |
| 31 | FInvalid | 是否作废凭证 | char(1) | 1 |  |  |
| 32 | FINVALIDERID | 作废人 | int | - |  |  |
| 33 | FMAPVCHID | 关联凭证ID | int | - |  |  |
| 34 | FSourceBillKey | 来源单据类型标识 | nvarchar(36) | 36 |  |  |
| 35 | FISADJUSTVOUCHER | 是否调整期凭证 | char(1) | 1 |  |  |
| 36 | FSYSTEMID | 来源系统标识 | varchar(36) | 36 |  |  |
| 37 | FISCASHFLOW | 已指定流量 | char(1) | 1 |  |  |
| 38 | FISSPLIT | 是否拆分 | int | - |  |  |
| 39 | FIsVirPost | 是否虚拟过账 | int | - |  |  |
| 40 | FPRINTTIMES | 打印次数 | int | - |  |  |
| 41 | FIMPORTVERSION | 引入版本号 | nvarchar(36) | 36 | ✓ |  |
| 42 | FDEPOSITIN | 转存信息-转入 | nvarchar(255) | 255 | ✓ |  |
| 43 | FDEPOSITOUT | 转存信息-转出 | nvarchar(2000) | 2000 | ✓ |  |
| 44 | FBUSDATE | 业务日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_GL_VOUCHER.FVoucherID` ← `T_GL_VOUCHERENTRY.FVoucherID` （Reference_1）

### 120. `T_GL_VOUCHERSUMMARY` — T_GL_VOUCHERSUMMARY(凭证汇总)

- 字段 **34** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 内码 | int | - | ✓ | 被引用→T_GL_VOUCHERSUMMARYENTRY.FVoucherID |
| 2 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |
| 3 | FDATE | 日期 | datetime | - | ✓ |  |
| 4 | FYEAR | 年 | int | - | ✓ |  |
| 5 | FPERIOD | 期 | int | - | ✓ |  |
| 6 | FBILLNO | 序号 | nvarchar(30) | 30 | ✓ |  |
| 7 | FVOUCHERGROUPID | 凭证字 | int | - | ✓ |  |
| 8 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |
| 9 | FATTACHMENTS | 附件数 | int | - |  |  |
| 10 | FBASECURRENCYID | 本位币 | int | - | ✓ |  |
| 11 | FDEBITTOTAL | 借方总金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCREDITTOTAL | 贷方总金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FCASHIERID | 出纳 | int | - | ✓ |  |
| 14 | FCREATORID | 创建人 | int | - | ✓ |  |
| 15 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 16 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 17 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 18 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 19 | FCHECKED | 是否审核 | char(1) | 1 | ✓ |  |
| 20 | FCHECKERID | 审核 | int | - | ✓ |  |
| 21 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 22 | FPOSTED | 是否过账 | char(1) | 1 | ✓ |  |
| 23 | FPOSTERID | 过账 | int | - | ✓ |  |
| 24 | FPOSTDATE | 过账日期 | datetime | - |  |  |
| 25 | FAdjustPeriod | 调整期 | int | - | ✓ |  |
| 26 | FInvalid | 是否作废凭证 | char(1) | 1 |  |  |
| 27 | FINVALIDERID | 作废人 | int | - |  |  |
| 28 | FMAPVCHID | 关联凭证ID | int | - |  |  |
| 29 | FSourceBillKey | 来源单据类型标识 | nvarchar(36) | 36 |  |  |
| 30 | FISADJUSTVOUCHER | 是否调整期凭证 | char(1) | 1 |  |  |
| 31 | FSystemID | 来源系统标识 | varchar(36) | 36 |  |  |
| 32 | FACCBOOKORGID | 核算组织 | int | - | ✓ |  |
| 33 | FTRANID | 隔离任务ID | varchar(36) | 36 |  |  |
| 34 | FPRINTDATE | 打印时间 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_GL_VOUCHERSUMMARY.FVoucherID` ← `T_GL_VOUCHERSUMMARYENTRY.FVoucherID` （Reference_54）

### 121. `T_GL_VoucherModel` — T_GL_VoucherModel(模式凭证)

- 字段 **21** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→t_GL_VoucherModelEntry.FID |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDocumentStatus | 数据状态 | char(1) | 1 | ✓ |  |
| 4 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FModifierId | 修改人 | int | - | ✓ |  |
| 6 | FCreatorId | 创建人 | int | - | ✓ |  |
| 7 | FCreateDate | 创建日期 | datetime | - |  |  |
| 8 | FModifyDate | 修改日期 | datetime | - |  |  |
| 9 | FAcctTable | 科目表 | int | - | ✓ |  |
| 10 | FVOUCHERMODELTYPE | 模式凭证类别 | int | - | ✓ |  |
| 11 | FVOUCHERGROUPID | 凭证字 | int | - |  |  |
| 12 | FAUDITORID | 审核人 | int | - |  |  |
| 13 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 14 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 15 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 16 | FACCOUNTBOOKID | 适用账簿 | int | - |  |  |
| 17 | FACCOUNTBOOKIDLIST | 适用账簿（列表显示） | nvarchar(2000) | 2000 |  |  |
| 18 | FATTACHMENTS | 附件数 | int | - |  |  |
| 19 | FBASECURRENCYID | 本位币 | int | - |  |  |
| 20 | FACCOUNTBOOK | 第一个适用账簿(冗余字段) | int | - |  |  |
| 21 | FACCOUNTBOOKLIST | 适用账簿(过滤) | nvarchar(4000) | 4000 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_GL_VoucherModel.FID` ← `t_GL_VoucherModelEntry.FID` （Reference_79）

### 122. `T_IV_PURCHASEIC` — T_IV_PURCHASEIC(采购发票)

- 字段 **53** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_IV_PURCHASEICENTRY.FID |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 4 | FREDBLUEWORDIC | 红蓝字发票 | smallint | - |  |  |
| 5 | FRedBlue | 红蓝字 | CHAR(1) | 1 | ✓ |  |
| 6 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 7 | FSUPPLIERID | 供应商内码 | int | - | ✓ |  |
| 8 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 9 | FBILLINGWAY | 开票方式 | char(1) | 1 | ✓ |  |
| 10 | FINVOICENO | 发票号 | nvarchar(2000) | 2000 |  |  |
| 11 | FOPENSTATUS | 开票核销状态 | char(1) | 1 | ✓ |  |
| 12 | FINVOICEDATE | 发票日期 | datetime | - |  |  |
| 13 | FSETTLEORGID | 结算组织内码 | int | - | ✓ |  |
| 14 | FPURCHASEORGID | 采购组织内码 | int | - | ✓ |  |
| 15 | FPURCHASERGROUPID | 采购组内码 | int | - | ✓ |  |
| 16 | FPURCHASEDEPTID | 采购部门内码 | int | - | ✓ |  |
| 17 | FPURCHASERID | 采购员内码 | int | - | ✓ |  |
| 18 | FRECEIVEORGID | 收货组织内码 | int | - | ✓ |  |
| 19 | FPAYORGID | 付款组织内码 | int | - | ✓ |  |
| 20 | FSETTLETYPEID | 结算方式内码 | int | - | ✓ |  |
| 21 | FMAINBOOKSTDCURRID | 主账簿本位币 | int | - | ✓ |  |
| 22 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 23 | FEXCHANGERATE | 主账簿本为币汇率 | decimal(23,10) | 23 | ✓ |  |
| 24 | FTAXAMOUNTFOR | 税额 | decimal(23,10) | 23 | ✓ |  |
| 25 | FTAXAMOUNT | 税额主账簿本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FHEADAUXPRICEFOR | 不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 27 | FHEADAUXPRICE | 不含税金额主账簿本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 28 | FAFTERTOTALTAXFOR | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 29 | FAFTERTOTALTAX | 价税合计主账簿本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 30 | FCREATORID | 制单人内码 | int | - | ✓ |  |
| 31 | FCREATEDATE | 制单日期 | datetime | - | ✓ |  |
| 32 | FMODIFIERID | 最近修改人内码 | int | - | ✓ |  |
| 33 | FMODIFYDATE | 最新修改日期 | datetime | - |  |  |
| 34 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 35 | FAPPROVERID | 审核人内码 | int | - | ✓ |  |
| 36 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 37 | FACCOUNTSYSTEM | 会计核算体系 | int | - | ✓ |  |
| 38 | FFORMID | 单据对象 | varchar(36) | 36 | ✓ |  |
| 39 | FISTAX | 是否含税 | CHAR(1) | 1 | ✓ |  |
| 40 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 41 | FCANCELLERID | 作废人内码 | int | - |  |  |
| 42 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 43 | FPAYABLEID | 应付单内码 | int | - | ✓ |  |
| 44 | FISTAXINCOST | 税额是否记入成本 | char(1) | 1 | ✓ |  |
| 45 | FELECTRONICSTATUS | 税控状态 | char(1) | 1 | ✓ |  |
| 46 | FOWNREVENUENUMBER | 纳税人识别号 | nvarchar(50) | 50 | ✓ |  |
| 47 | FINVOICECODE | 发票代码 | nvarchar(50) | 50 | ✓ |  |
| 48 | FRAMDOMCODE | 随机码 | nvarchar(50) | 50 | ✓ |  |
| 49 | FPHONENUMBER | 收票手机号 | nvarchar(50) | 50 | ✓ |  |
| 50 | FSERIALNUMBER | 开票流水号 | nvarchar(50) | 50 | ✓ |  |
| 51 | FISPRICEEXCLUDETAX | 价外税 | char(1) | 1 | ✓ |  |
| 52 | FSrcSetAccountType | 源单立账类型 | char(1) | 1 | ✓ |  |
| 53 | FISHOOKMATCH | 不参与开票核销 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_IV_PURCHASEIC.FID` ← `T_IV_PURCHASEICENTRY.FID` （Reference_14）

### 123. `T_IV_PUREXPINV` — T_IV_PUREXPINV(采购费用发票)

- 字段 **51** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_IV_PUREXPINVENTRY.FID |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 4 | FREDBLUEWORDIC | 红蓝字发票 | smallint | - |  |  |
| 5 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 6 | FSUPPLIERID | 供应商内码 | int | - | ✓ |  |
| 7 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 8 | FBILLINGWAY | 开票方式 | char(1) | 1 | ✓ |  |
| 9 | FOPENSTATUS | 开票核销状态 | char(1) | 1 | ✓ |  |
| 10 | FINVOICENO | 发票号 | nvarchar(2000) | 2000 |  |  |
| 11 | FINVOICEDATE | 发票日期 | datetime | - |  |  |
| 12 | FSETTLEORGID | 结算组织内码 | int | - | ✓ |  |
| 13 | FPURCHASEORGID | 采购组织内码 | int | - | ✓ |  |
| 14 | FPURCHASERGROUPID | 采购组内码 | int | - | ✓ |  |
| 15 | FPURCHASEDEPTID | 采购部门内码 | int | - | ✓ |  |
| 16 | FPURCHASERID | 采购员内码 | int | - | ✓ |  |
| 17 | FSETTLETYPEID | 结算方式内码 | int | - | ✓ |  |
| 18 | FMAINBOOKSTDCURRID | 主账簿本位币 | int | - | ✓ |  |
| 19 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 20 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 21 | FAMOUNTFOR | 金额 | decimal(23,10) | 23 | ✓ |  |
| 22 | FAMOUNT | 金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 23 | FHEADAUXPRICEFOR | 不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FHEADAUXPRICE | 不含税金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 25 | FDEDUCTIBLETAXFOR | 可抵扣税额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FDEDUCTIBLETAX | 可抵扣税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 27 | FCREATORID | 创建人内码 | int | - | ✓ |  |
| 28 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 29 | FMODIFIERID | 最近修改人内码 | int | - | ✓ |  |
| 30 | FMODIFYDATE | 最新修改日期 | datetime | - |  |  |
| 31 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 32 | FAPPROVERID | 审核人内码 | int | - | ✓ |  |
| 33 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 34 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 35 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 36 | FCANCELLERID | 作废人内码 | int | - |  |  |
| 37 | FACCOUNTSYSTEM | 会计核算体系 | int | - | ✓ |  |
| 38 | FIsByPayable | 是否应付同步生成 | char(1) | 1 | ✓ |  |
| 39 | FPayableID | 应付单FID | int | - |  |  |
| 40 | FRedBlue | 红蓝字 | CHAR(1) | 1 | ✓ |  |
| 41 | FELECTRONICSTATUS | 税控状态 | char(1) | 1 | ✓ |  |
| 42 | FOWNREVENUENUMBER | 纳税人识别号（电子发票） | nvarchar(50) | 50 | ✓ |  |
| 43 | FINVOICECODE | 发票代码 | nvarchar(50) | 50 | ✓ |  |
| 44 | FRAMDOMCODE | 随机码 | nvarchar(50) | 50 | ✓ |  |
| 45 | FPHONENUMBER | 收票手机号 | nvarchar(50) | 50 | ✓ |  |
| 46 | FSERIALNUMBER | 开票流水号 | nvarchar(50) | 50 | ✓ |  |
| 47 | FISTAX | 按含税单价录入 | CHAR(1) | 1 | ✓ |  |
| 48 | FFORMID | 单据FORMID | varchar(50) | 50 | ✓ |  |
| 49 | FTAXNUMBER | 纳税人识别号 | nvarchar(50) | 50 | ✓ |  |
| 50 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 51 | FISHOOKMATCH | 不参与开票核销 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_IV_PUREXPINV.FID` ← `T_IV_PUREXPINVENTRY.FID` （Reference_39）

### 124. `T_IV_SALESIC` — T_IV_SALESIC(销售发票)

- 字段 **45** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_IV_SALESICENTRY.FID |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 4 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 5 | FCUSTOMERID | 客户内码 | int | - | ✓ |  |
| 6 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 7 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 8 | FBILLINGWAY | 开票方式 | char(1) | 1 | ✓ |  |
| 9 | FINVOICENO | 发票号 | nvarchar(2000) | 2000 |  |  |
| 10 | FINVOICEDATE | 发票日期 | datetime | - |  |  |
| 11 | FSETTLEORGID | 结算组织内码 | int | - | ✓ |  |
| 12 | FSALEORGID | 销售组织内码 | int | - | ✓ |  |
| 13 | FSALEDEPTID | 销售部门内码 | int | - | ✓ |  |
| 14 | FSALEGROUPID | 销售组内码 | int | - | ✓ |  |
| 15 | FSALEERID | 销售员内码 | int | - | ✓ |  |
| 16 | FOPENSTATUS | 开票核销状态 | char(1) | 1 | ✓ |  |
| 17 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 18 | FAUXPRICEFOR | 不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FAUXPRICE | 不含税金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 20 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 21 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 22 | FAFTERTOTALTAXFOR | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 23 | FAFTERTOTALTAX | 价税合计本位币 | decimal(23,10) | 23 | ✓ |  |
| 24 | FMAINBOOKSTDCURRID | 主账簿本位币 | int | - | ✓ |  |
| 25 | FTAXAMOUNTFOR | 税额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FTAXAMOUNT | 税额本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 27 | FSETTLETYPEID | 结算方式内码 | int | - | ✓ |  |
| 28 | FCREATORID | 制单人内码 | int | - | ✓ |  |
| 29 | FCREATEDATE | 制单日期 | datetime | - | ✓ |  |
| 30 | FMODIFIERID | 最近修改人内码 | int | - | ✓ |  |
| 31 | FMODIFYDATE | 最新修改日期 | datetime | - |  |  |
| 32 | FAPPROVERID | 审核人内码 | int | - | ✓ |  |
| 33 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 34 | FCANCELLERID | 作废人内码 | int | - |  |  |
| 35 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 36 | FACCOUNTSYSTEM | 会计核算体系 | int | - | ✓ |  |
| 37 | FFORMID | 单据对象 | varchar(36) | 36 | ✓ |  |
| 38 | FISTAX | 是否含税 | char(1) | 1 | ✓ |  |
| 39 | FRedBlue | 红蓝字 | CHAR(1) | 1 | ✓ |  |
| 40 | FISTAXINCOST | 税额是否记入成本 | char(1) | 1 | ✓ |  |
| 41 | FEXPORTCOUNT | 金税引出次数 | int | - | ✓ |  |
| 42 | FELECTRONICSTATUS | 税控状态 | char(1) | 1 | ✓ |  |
| 43 | FSERIALNUMBER | 开票流水号 | nvarchar(50) | 50 | ✓ |  |
| 44 | FISPRICEEXCLUDETAX | 价外税 | char(1) | 1 | ✓ |  |
| 45 | FISHOOKMATCH | 不参与开票核销 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_IV_SALESIC.FID` ← `T_IV_SALESICENTRY.FID` （Reference_14）

### 125. `T_IV_SALESIEXPTEMP` — T_IV_SALESIEXPTEMP（销售发票引出临时单据）

- 字段 **29** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_IV_SALESIEXPTEMPDETAIL.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(50) | 50 |  |  |
| 3 | FBODYNUMBER | 商品明细行数 | int | - |  |  |
| 4 | FCUSTOMERNAME | 购方名称 | nvarchar(80) | 80 |  |  |
| 5 | FCUSTOMERTAXCODE | 购方税号 | nvarchar(50) | 50 |  |  |
| 6 | FCUSTOMERADDRESS | 购方地址电话 | nvarchar(255) | 255 |  |  |
| 7 | FCUSTOMERBANKNO | 购方银行帐号 | nvarchar(50) | 50 |  |  |
| 8 | FDESCRIPTION | 备注 | nvarchar(255) | 255 |  |  |
| 9 | FVERIFICADOR | 复核人 | nvarchar(50) | 50 |  |  |
| 10 | FPAYEE | 收款人 | nvarchar(50) | 50 |  |  |
| 11 | FBILLDATE | 单据日期 | datetime | - |  |  |
| 12 | FSALERBANKNO | 销方银行帐号 | nvarchar(50) | 50 |  |  |
| 13 | FINVOICETYPE | 发票类型 | nvarchar(80) | 80 |  |  |
| 14 | FCURRENCYNAME | 币别名称 | nvarchar(80) | 80 |  |  |
| 15 | FFCEXCHANGERATE | 外币汇率 | decimal(23,10) | 23 |  |  |
| 16 | FDEPTNAME | 部门名称 | nvarchar(80) | 80 |  |  |
| 17 | FSALER | 业务员 | nvarchar(50) | 50 |  |  |
| 18 | FINVOICEMAKER | 开票人 | nvarchar(50) | 50 |  |  |
| 19 | FREDBLUEMARKER | 红/蓝字标记 | nvarchar(80) | 80 |  |  |
| 20 | FCUSTOMERADD | 购方地址 | nvarchar(255) | 255 |  |  |
| 21 | FCUSTOMERPHONE | 购方电话 | nvarchar(50) | 50 |  |  |
| 22 | FCUSSHORTNAEM | 购方简称 | nvarchar(80) | 80 |  |  |
| 23 | FCUSTOMERCODE | 购方代码 | nvarchar(80) | 80 |  |  |
| 24 | FSALERNAME | 销方名称 | nvarchar(80) | 80 |  |  |
| 25 | FSALERTAXCODE | 销方税号 | nvarchar(50) | 50 |  |  |
| 26 | FSALERADDRESS | 销方地址 | nvarchar(255) | 255 |  |  |
| 27 | FSALERPHONE | 销方电话 | nvarchar(50) | 50 |  |  |
| 28 | FSALERSHORTNAEM | 销方简称 | nvarchar(80) | 80 |  |  |
| 29 | FSALERCODE | 销方代码 | nvarchar(80) | 80 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_IV_SALESIEXPTEMP.FID` ← `T_IV_SALESIEXPTEMPDETAIL.FID` （Reference_46）

### 126. `T_IV_SALESIIMPTEMP` — T_IV_SALESIIMPTEMP（销售发票引入临时单据）

- 字段 **28** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_IV_SALESIIMPTEMPDETAIL.FID |
| 2 | FFORMID | 单据对象 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(50) | 50 | ✓ |  |
| 4 | FCURRENCYID | 币别 | int | - |  |  |
| 5 | FSETTLEORGID | 结算组织 | int | - |  |  |
| 6 | FSALEORGID | 销售组织 | int | - |  |  |
| 7 | FRECMONEYORGID | 收款组织 | int | - |  |  |
| 8 | FINVOICETYPECODE | 发票类别代码 | nvarchar(50) | 50 |  |  |
| 9 | FINVOICENO | 发票号码 | nvarchar(50) | 50 |  |  |
| 10 | FBODYNUMBER | 商品明细行数 | int | - |  |  |
| 11 | FCREATEDDATE | 开票日期 | datetime | - |  |  |
| 12 | FTAXMONTH | 税务月份 | int | - |  |  |
| 13 | FSALESBILLNO | 销售单据号 | nvarchar(50) | 50 |  |  |
| 14 | FTOTALAMOUNTFOR | 不含税总金额 | decimal(23,10) | 23 |  |  |
| 15 | FTAXRATE | 税率 | decimal(23,10) | 23 |  |  |
| 16 | FTOTALTAXAMOUNTFOR | 税额 | decimal(23,10) | 23 |  |  |
| 17 | FCUSTOMERID | 购方名称 | int | - |  |  |
| 18 | FCUSTOMERTAXCODE | 购方税号 | nvarchar(50) | 50 |  |  |
| 19 | FCUSTOMERADDRESS | 购方地址电话 | nvarchar(255) | 255 |  |  |
| 20 | FCUSTOMERBANKNO | 购方银行帐号 | nvarchar(50) | 50 |  |  |
| 21 | FSALERNAME | 销方名称 | nvarchar(80) | 80 |  |  |
| 22 | FSALERTAXCODE | 销方税号 | nvarchar(50) | 50 |  |  |
| 23 | FSALERADDRESS | 销方地址电话 | nvarchar(255) | 255 |  |  |
| 24 | FSALERBANKNO | 销方银行帐号 | nvarchar(50) | 50 |  |  |
| 25 | FDESCRIPTION | 备注 | nvarchar(255) | 255 |  |  |
| 26 | FCREATOR | 开票人 | nvarchar(50) | 50 |  |  |
| 27 | FVERIFICADOR | 复核人 | nvarchar(50) | 50 |  |  |
| 28 | FPAYEE | 收款人 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_IV_SALESIIMPTEMP.FID` ← `T_IV_SALESIIMPTEMPDETAIL.FID` （Reference_47）

### 127. `t_CN_InnerBankBal` — t_CN_InnerBankBal(内部账户余额表）

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→t_CN_InnerBankBalEntry.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 4 | FPAYORGID | 收付款组织 | int | - | ✓ |  |
| 5 | FDATE | 结账日期 | datetime | - |  |  |
| 6 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 7 | FMAINBOOKCURID | 本位币 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_CN_InnerBankBal.FID` ← `t_CN_InnerBankBalEntry.FID` （Reference_115）

### 128. `T_CN_CASHACCESSBILLENTRY` — T_CN_CASHACCESSBILLENTRY（现金存取单表体）

- 字段 **13** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - |  | PK; FK→T_CN_CASHACCESSBILL.FID |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FBANKID | 开户银行 | int | - | ✓ |  |
| 5 | FBANKACNTID | 银行账号 | int | - | ✓ | FK→T_CN_BANKACNT.FBANKACNTID |
| 6 | FCASHACCOUNT | 现金账号 | int | - | ✓ |  |
| 7 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 8 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FSETTLENO | 结算号 | nvarchar(80) | 80 | ✓ |  |
| 10 | FEXPLANATION | 摘要 | nvarchar(255) | 255 | ✓ |  |
| 11 | FBLEND | 勾兑 | char(1) | 1 | ✓ |  |
| 12 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 13 | FAMOUNTLOC | 金额本位币 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_CASHACCESSBILLENTRY.FID` → `T_CN_CASHACCESSBILL.FID` （Reference_7）
  - `T_CN_CASHACCESSBILLENTRY.FBANKACNTID` → `T_CN_BANKACNT.FBANKACNTID` （Reference_10）

### 129. `T_AP_ASSPURCHASEORDER` — T_AP_ASSPURCHASEORDER(关联采购订单)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 本表主键 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FASSAMOUNTFOR | 关联金额 | decimal(23,10) | 23 | ✓ |  |
| 5 | FASSBILLNO | 关联单据编号 | nvarchar(30) | 30 | ✓ |  |
| 6 | FASSBILLID | 关联单据ID | int | - | ✓ |  |
| 7 | FPREMATCHAMOUNTFOR | 预付预收已核销金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_ASSPURCHASEORDER.?` → `T_AP_PAYBILLENTRY.FENTRYID` （Reference_46）

### 130. `T_AP_BillingMatchLogEntry_T` — T_AP_BillingMatchLogEntry_T(应付开票核销表分录)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK; FK→T_AP_BillingMatchLogEntry.FENTRYID |
| 2 | FID | 核销表内码 | int | - | ✓ | PK |
| 3 | FENDDATE | 到期日 | datetime | - |  |  |
| 4 | FALLAMOUNTFOR | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 5 | FORDERID | 订货方 | int | - |  |  |
| 6 | FTRANSFERID | 供货方 | int | - |  |  |
| 7 | FCHARGEID | 收款方 | int | - |  |  |
| 8 | FCOSTDEPARTMENTID | 费用承担部门 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_BillingMatchLogEntry_T.FENTRYID` → `T_AP_BillingMatchLogEntry.FENTRYID` （Reference_81）

### 131. `T_AP_BillingMatchSchemeEntry` — T_AP_BillingMatchSchemeEntry（核销方案表体）

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FMatchSchemeID | 内码 | int | - | ✓ | FK→T_AP_BillingMatchScheme.FMatchSchemeID |
| 3 | FSeqId | 序号 | varchar(30) | 30 | ✓ |  |
| 4 | FIsAllow | 是否允许 | char(1) | 1 | ✓ |  |
| 5 | FIsAllowEdit | 是否允许修改 | char(1) | 1 | ✓ |  |
| 6 | FMATCHBILLID | 核销单据内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_BillingMatchSchemeEntry.FMatchSchemeID` → `T_AP_BillingMatchScheme.FMatchSchemeID` （Reference_56）

### 132. `T_AP_BillingMatchScheme_L` — T_AP_BillingMatchScheme_L(核销方案多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 3 | FMatchSchemeID | 核销方案内码 | int | - | ✓ | FK→T_AP_BillingMatchScheme.FMatchSchemeID |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_BillingMatchScheme_L.FMatchSchemeID` → `T_AP_BillingMatchScheme.FMatchSchemeID` （Reference_83）

### 133. `T_AP_BusinessTYPEENUM_L` — T_AP_BusinessTYPEENUM_L(业务描述类型多语言）

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 3 | FID | 主表内码 | int | - | ✓ | PK; FK→T_AP_BusinessTYPEENUM.FID |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_BusinessTYPEENUM_L.FID` → `T_AP_BusinessTYPEENUM.FID` （Reference_87）

### 134. `T_AP_FieldConfig_L` — T_AP_FieldConfig_L(核销字段配置多语言表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 3 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AP_FieldConfig.FID |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FINNERNAME | 内部清理名称 | nvarchar(80) | 80 | ✓ |  |
| 6 | FWRITEOFFNAME | 转销名称 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_FieldConfig_L.FID` → `T_AP_FieldConfig.FID` （Reference_88）

### 135. `T_AP_InnerpayClearEntry` — T_AP_InnerpayClearEntry(应付清理单表体）

- 字段 **28** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AP_InnerpayClear.FID |
| 2 | FSRCDATE | 业务日期 | datetime | - | ✓ |  |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSOURCETYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 5 | FSRCBILLID | 源单内码 | int | - | ✓ |  |
| 6 | FSRCBILLNO | 源单编号 | nvarchar(80) | 80 | ✓ |  |
| 7 | FSRCROWID | 源单行内码 | int | - | ✓ |  |
| 8 | FSRCSEQ | 源单行号 | int | - | ✓ |  |
| 9 | FPURPOSEID | 付款用途 | int | - | ✓ |  |
| 10 | FEXCHANGETYPE | 汇率类型内码 | int | - | ✓ |  |
| 11 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 13 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 14 | FBUSINESSGROUPID | 业务组内码 | int | - | ✓ |  |
| 15 | FBUSINESSDEPTID | 业务部门内码 | int | - | ✓ |  |
| 16 | FBUSINESSERID | 业务员内码 | int | - | ✓ |  |
| 17 | FBUSINESSORGID | 业务组织内码 | int | - | ✓ |  |
| 18 | FMatchAMOUNTFOR | 核销金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FMATCHAMOUNT | 核销本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FMatchType | 核销种类 | char(1) | 1 | ✓ |  |
| 21 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 22 | FOTHERCONTACTUNIT | 其他往来单位名称 | varchar(100) | 100 |  |  |
| 23 | FACCTSYSTEMID | 核算体系 | int | - | ✓ |  |
| 24 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 25 | FPAYAMOUNTFOR | 应付金额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FENDDATE | 到期日 | datetime | - | ✓ |  |
| 27 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 28 | FOperatorType | 业务员类型 | nvarchar(20) | 20 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_InnerpayClearEntry.FID` → `T_AP_InnerpayClear.FID` （Reference_89）

### 136. `T_AP_MatchBillEntry` — T_AP_MatchBillEntry(核销单据配置明细)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 分录主键 | int | - | ✓ |  |
| 2 | FId | 外键 | int | - | ✓ | FK→T_AP_MatchBill.FID |
| 3 | FSeqId | 序号 | int | - | ✓ |  |
| 4 | FDebitMatchBillId | 借方配置单据 | int | - | ✓ |  |
| 5 | FCreditMatchBillId | 贷方配置单据 | int | - | ✓ |  |
| 6 | FIsAllowMatch | 是否允许核销 | char(1) | 1 | ✓ |  |
| 7 | FDirectProduce | 直接生成调整单 | char(1) | 1 | ✓ |  |
| 8 | FAdjFromId | 调整单 | varchar(30) | 30 | ✓ |  |
| 9 | FAdjBillTypeId | 调整单单据类型 | varchar(36) | 36 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_MatchBillEntry.FId` → `T_AP_MatchBill.FID` （Reference_53）

### 137. `T_AP_MatchBill_L` — T_AP_MatchBill_L(核销单据配置多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ | FK→T_AP_MatchBill.FID |
| 2 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 3 | FID | 核销单据内码 | int | - | ✓ | PK |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_MatchBill_L.FPKID` → `T_AP_MatchBill.FID` （Reference_55）

### 138. `T_AP_MatchConfigEntry` — T_AP_MatchConfigEntry(核销单据字段配置表体)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 分录主键 | int | - | ✓ |  |
| 2 | FId | 外键 | int | - | ✓ | FK→T_AP_MatchConfig.FID |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FFieldId | 核销字段 | int | - | ✓ |  |
| 5 | FFieldKey | 单据字段标识 | varchar(200) | 200 | ✓ |  |
| 6 | FDefluteValue | 默认值 | varchar(200) | 200 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_MatchConfigEntry.FId` → `T_AP_MatchConfig.FID` （Reference_90）

### 139. `T_AP_MatchConfig_L` — T_AP_MatchConfig_L(核销单据配置多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ | FK→T_AP_MatchConfig.FID |
| 2 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 3 | FID | 核销单据内码 | int | - | ✓ | PK |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_MatchConfig_L.FPKID` → `T_AP_MatchConfig.FID` （Reference_50）

### 140. `T_AP_MatchSchemeEntry` — T_AP_MatchSchemeEntry（核销方案表体）

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FMatchSchemeID | 内码 | int | - | ✓ | FK→T_AP_MatchScheme.FMatchSchemeID |
| 3 | FSeqId | 序号 | varchar(30) | 30 | ✓ |  |
| 4 | FIsAllow | 是否允许 | char(1) | 1 | ✓ |  |
| 5 | FIsAllowEdit | 是否允许修改 | char(1) | 1 | ✓ |  |
| 6 | FMATCHBILLID | 核销单据内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_MatchSchemeEntry.FMatchSchemeID` → `T_AP_MatchScheme.FMatchSchemeID` （Reference_56）

### 141. `T_AP_MatchScheme_L` — T_AP_MatchScheme_L(核销方案多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 3 | FMatchSchemeID | 核销方案内码 | int | - | ✓ | FK→T_AP_MatchScheme.FMatchSchemeID |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_MatchScheme_L.FMatchSchemeID` → `T_AP_MatchScheme.FMatchSchemeID` （Reference_51）

### 142. `T_AP_MatckEntry` — T_AP_MatckEntry(核销单表体)

- 字段 **28** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AP_Matck.FID |
| 2 | FSRCDATE | 业务日期 | datetime | - | ✓ |  |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSOURCETYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 5 | FSRCBILLID | 源单内码 | int | - | ✓ |  |
| 6 | FSRCBILLNO | 源单编号 | nvarchar(80) | 80 | ✓ |  |
| 7 | FSRCROWID | 源单行内码 | int | - | ✓ |  |
| 8 | FSRCSEQ | 源单行号 | int | - | ✓ |  |
| 9 | FPURPOSEID | 付款用途 | int | - | ✓ |  |
| 10 | FEXCHANGETYPE | 汇率类型内码 | int | - | ✓ |  |
| 11 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 13 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 14 | FBUSINESSGROUPID | 业务组内码 | int | - | ✓ |  |
| 15 | FBUSINESSDEPTID | 业务部门内码 | int | - | ✓ |  |
| 16 | FBUSINESSERID | 业务员内码 | int | - | ✓ |  |
| 17 | FBUSINESSORGID | 业务组织内码 | int | - | ✓ |  |
| 18 | FMatchAMOUNTFOR | 核销金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FMATCHAMOUNT | 核销本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FMatchType | 核销种类 | char(1) | 1 | ✓ |  |
| 21 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 22 | FOTHERCONTACTUNIT | 其他往来单位名称 | varchar(100) | 100 |  |  |
| 23 | FACCTSYSTEMID | 核算体系 | int | - | ✓ |  |
| 24 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 25 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 26 | FOperatorType | 业务员类型 | nvarchar(20) | 20 | ✓ |  |
| 27 | FINSTANTEXCHANGERATE | 即时汇率 | decimal(23,10) | 23 | ✓ |  |
| 28 | FMATCHFAG | 匹配标识 | varchar(36) | 36 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_MatckEntry.FID` → `T_AP_Matck.FID` （Reference_92）

### 143. `T_AP_OTHERPAYABLEENTRY` — T_AP_OTHERPAYABLEENTRY(其他应付单表体）

- 字段 **31** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AP_OTHERPAYABLE.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FCOSTID | 费用项目 | int | - |  |  |
| 5 | FTOTALAMOUNTFOR | 总金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FCOMMENT | 备注 | varchar(255) | 255 | ✓ |  |
| 7 | FNOTSETTLEAMOUNTFOR | 尚未结算金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FPayBillNO | 付款单号 | varchar(250) | 250 | ✓ |  |
| 9 | FLOANAMOUNTFOR | 已借款金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FSOURCETYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 11 | FSOURCEBILLNO | 源单编码 | nvarchar(30) | 30 | ✓ |  |
| 12 | FTOTALAMOUNT | 总金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 13 | FNOTSETTLEAMOUNT | 尚未结算金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 14 | FLOANAMOUNT | 已借款金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 15 | FWRITTENOFFSTATUS | 付款核销状态 | char(1) | 1 | ✓ |  |
| 16 | FWRITTENOFFQTY | 已付款核销数量 | decimal(23,10) | 23 | ✓ |  |
| 17 | FWRITTENOFFAMOUNTFOR | 已付款核销金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FNOTWRITTENOFFAMOUNTFOR | 未付款核销金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FWRITTENOFFAMOUNT | 已付款核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 20 | FNOTWRITTENOFFAMOUNT | 未付款核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 21 | FRELATEHADPAYAMOUNT | 付（退）款单的关联金额 | decimal(23,10) | 23 | ✓ |  |
| 22 | FNOTAXAMOUNTFOR | 不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FTAXAMOUNTFOR | 税额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FNOTAXAMOUNT | 不含税金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 25 | FTAXAMOUNT | 税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 26 | FCOSTDEPARTMENTID | 费用承担部门 | int | - | ✓ |  |
| 27 | FAPPLYAMOUNT | 付款申请关联金额 | decimal(23,10) | 23 | ✓ |  |
| 28 | FINVOICETYPE | 发票类型 | char(1) | 1 | ✓ |  |
| 29 | FCREATEINVOICE | 已生成发票 | char(1) | 1 | ✓ |  |
| 30 | FIVAmountFor | 已开票金额 | decimal(23,10) | 23 | ✓ |  |
| 31 | FENTRYTAXRATE | 税率 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_OTHERPAYABLEENTRY.FID` → `T_AP_OTHERPAYABLE.FID` （Reference_93）

### 144. `T_AP_PAYABLEENTRY_L` — T_AP_PAYABLEENTRY_L(应付单明细多语言）

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→T_AP_PAYABLEENTRY.FENTRYID |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FPKID | FPKID | int | - | ✓ |  |
| 4 | FMATERIALDESC | 物料说明 | nvarchar(255) | 255 |  |  |
| 5 | FLOCALEID | 语言内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_PAYABLEENTRY_L.FENTRYID` → `T_AP_PAYABLEENTRY.FENTRYID` （Reference_94）

### 145. `T_AP_PAYABLEEntry_O` — T_AP_PAYABLEEntry_O(应付单明细_其他信息)

- 字段 **24** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→T_AP_PAYABLEENTRY.FENTRYID |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FBizFormId | 业务单据名称 | varchar(36) | 36 | ✓ |  |
| 4 | FBizID | 业务单据内码 | int | - | ✓ |  |
| 5 | FBizBillNo | 业务单据编号 | varchar(100) | 100 |  |  |
| 6 | FBizBillTypeId | 业务单据类型 | varchar(36) | 36 |  |  |
| 7 | FBizEntryId | 业务单据分录内码 | int | - | ✓ |  |
| 8 | FISOUTSTOCK | 是否有出库单号 | char(1) | 1 | ✓ |  |
| 9 | FCOSTDEPARTMENTID | 费用承担部门 | int | - |  |  |
| 10 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 11 | FLOT | 批号 | int | - | ✓ |  |
| 12 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 | ✓ |  |
| 13 | FASSETID | 卡片编码 | int | - | ✓ |  |
| 14 | FSETTLETRAN | 结算清单调拨类型 | varchar(30) | 30 | ✓ |  |
| 15 | FWWINTYPE | 入库类型 | varchar(30) | 30 |  |  |
| 16 | FISFREE | 是否赠品 | char(1) | 1 | ✓ |  |
| 17 | FSTOCKUNITID | 库存单位 | int | - | ✓ |  |
| 18 | FSTOCKQTY | 库存数量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FSTOCKBASEQTY | 库存基本数量 | decimal(23,10) | 23 | ✓ |  |
| 20 | FSTOCKBASENUM | 库存基本分子 | decimal(23,10) | 23 | ✓ |  |
| 21 | FPRICEBASEDEN | 计价基本分母 | decimal(23,10) | 23 | ✓ |  |
| 22 | FISINVOICEALLARRIVED | 已完全到票 | char(1) | 1 | ✓ |  |
| 23 | FDIFFAMOUNT | 成本差异金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FDIFFALLAMOUNT | 价税合计差异金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_PAYABLEEntry_O.FENTRYID` → `T_AP_PAYABLEENTRY.FENTRYID` （Reference_95）

### 146. `T_AP_PAYABLEFIN` — T_AP_PAYABLEFIN(应付单财务）

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AP_PAYABLE.FID |
| 3 | FSETTLECURRID | 结算币别 | int | - | ✓ |  |
| 4 | FPAYCONDITON | 付款条件 | int | - | ✓ |  |
| 5 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 6 | FExchangeRate | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 7 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 8 | FMAINBOOKSTDCURRID | 本位币 | int | - | ✓ |  |
| 9 | FTAXAMOUNTFOR | 税额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FNOTAXAMOUNTFOR | 不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FNOTAXAMOUNT | 不含税金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 12 | FALLAMOUNT | 价税合计本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FTAXAMOUNT | 税额本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FACCNTTIMEJUDGETIME | 账龄计算日期 | datetime | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_PAYABLEFIN.FID` → `T_AP_PAYABLE.FID` （Reference_22）

### 147. `T_AP_PAYABLEPLAN` — T_AP_PAYABLEPlan(应付单付款计划）

- 字段 **15** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AP_PAYABLE.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FENDDATE | 到期日 | datetime | - |  |  |
| 5 | FPAYAMOUNTFOR | 应付金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FPAYAMOUNT | 应付金额本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FWRITTENOFFSTATUS | 核销状态 | char(1) | 1 | ✓ |  |
| 8 | FWRITTENOFFAMOUNTFOR | 已核销金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FNOTWRITTENOFFAMOUNTFOR | 未核销金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FRELATEHADPAYAMOUNT | 付（退）款单的关联金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FWRITTENOFFAMOUNT | 已核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 12 | FNOTWRITTENOFFAMOUNT | 未核销金额本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FPAYRATE | 应付比例 | decimal(23,10) | 23 | ✓ |  |
| 14 | FAPPLYAMOUNT | 付款申请关联金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FPAYREAPPLYAMT | 已付款关联申请金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_PAYABLEPLAN.FID` → `T_AP_PAYABLE.FID` （Reference_26）

### 148. `T_AP_PAYABLESUPPLIER` — T_AP_PAYABLESUPPLIER(应付单供应商)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AP_PAYABLE.FID |
| 3 | FORDERID | 订货方 | int | - | ✓ |  |
| 4 | FCHARGEID | 收款方 | int | - |  |  |
| 5 | FTRANSFERID | 送货方 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_PAYABLESUPPLIER.FID` → `T_AP_PAYABLE.FID` （Reference_21）

### 149. `T_AP_PAYABLETAX` — T_AP_PAYABLETAX(应付单税组合）

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 明细表的主键 | int | - | ✓ | FK→T_AP_PAYABLEENTRY.FENTRYID |
| 2 | FDetailID | 本表的主键 | int | - | ✓ |  |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FTAXRATEID | 税率名称 | int | - |  |  |
| 5 | FTAXRATE | 税率 | decimal(23,10) | 23 |  |  |
| 6 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 |  |  |
| 7 | FCOSTPERCENT | 计入成本比例 | decimal(23,10) | 23 |  |  |
| 8 | FVAT | 增值税 | char(1) | 1 |  |  |
| 9 | FSELLERWITHHOLDING | 卖方代扣代缴 | char(1) | 1 |  |  |
| 10 | FBUYERWITHHOLDING | 买方代扣代缴 | char(1) | 1 |  |  |
| 11 | FCostAmount | 计入成本金额 | decimal(23,10) | 23 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_PAYABLETAX.FEntryID` → `T_AP_PAYABLEENTRY.FENTRYID` （Reference_45）

### 150. `T_AP_PAYABLE_LK` — T_AP_PAYABLE_LK(应付单单据流转)

- 字段 **25** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | flinkid | flinkid | int | - | ✓ |  |
| 2 | fstableid | 表名ID | int | - |  |  |
| 3 | fsbillid | 上游单据头的主键 | int | - | ✓ |  |
| 4 | fsid | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | Fentryid | 应付单的明细表的主键 | int | - | ✓ | FK→T_AP_PAYABLEENTRY.FENTRYID |
| 6 | flnktrackerid | 状态图ID | nvarchar(100) | 100 |  |  |
| 7 | flnksstate | 状态 | nvarchar(200) | 200 |  |  |
| 8 | flnkamount | 转换金额 | decimal(23,10) | 23 |  |  |
| 9 | fpaylnktrackerid | 付退款的状态图ID | nvarchar(100) | 100 |  |  |
| 10 | fpaylnksstate | 付退款的状态 | nvarchar(200) | 200 |  |  |
| 11 | fpaylnkamount | 付退款的转换金额 | decimal(23,10) | 23 |  |  |
| 12 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 13 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 14 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 15 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 16 | FALLPUSHAMOUNTFOROLD | 源单携带的价税合计 | decimal(23,10) | 23 | ✓ |  |
| 17 | FALLPUSHAMOUNTFOR | 分配到源单的价税合计 | decimal(23,10) | 23 | ✓ |  |
| 18 | FBASICUNITQTYOLD | 源单携带的计价基本数量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FBASICUNITQTY | 分配到源单的计价基本数量 | decimal(23,10) | 23 | ✓ |  |
| 20 | FSTOCKBASEQTYOLD | 源单携带的库存基本数量 | decimal(23,10) | 23 | ✓ |  |
| 21 | FSTOCKBASEQTY | 分配到源单的库存基本数量 | decimal(23,10) | 23 | ✓ |  |
| 22 | FBASEQTYUP | 升级的基本数量 | decimal(23,10) | 23 | ✓ |  |
| 23 | FALLAMOUNTFORUP | 升级的价税合计 | decimal(23,10) | 23 | ✓ |  |
| 24 | FALLAMOUNTFOR_D | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 25 | FALLAMOUNTFOR_DOLD | 价税合计携带 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_PAYABLE_LK.Fentryid` → `T_AP_PAYABLEENTRY.FENTRYID` （Reference_96）

### 151. `T_AP_PAYBILLSRCENTRY` — T_AP_PAYBILLSRCENTRY(付款单源单明细)

- 字段 **32** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AP_PAYBILL.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSOURCETYPE | 源单类型 | varchar(255) | 255 | ✓ |  |
| 5 | FSRCBILLID | 源单内码 | int | - | ✓ |  |
| 6 | FSRCBILLNO | 源单编号 | nvarchar(255) | 255 | ✓ |  |
| 7 | FSRCROWID | 源单行内码 | int | - | ✓ |  |
| 8 | FSRCSEQ | 源单行号 | int | - | ✓ |  |
| 9 | FAFTTAXTOTALAMOUNT | 应付金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FOPENACCOUNTDATE | 立账日期 | datetime | - |  |  |
| 11 | FSRCSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 12 | FSRCCURRENCYID | 源单币别 | int | - | ✓ |  |
| 13 | FEXPIRY | 到期日 | datetime | - |  |  |
| 14 | FPLANPAYAMOUNT | 计划付款金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FREALPAYAMOUNT | 本次付款金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FPAYPURPOSEID | 付款用途 | int | - | ✓ |  |
| 17 | FPLANINSTAMOUNT | 计划付利息金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FREALPCLAMOUNT | 本次还本金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FREALINSTAMOUNT | 本次付利息金额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FSRCCOSTID | 费用项目 | int | - | ✓ |  |
| 21 | FPURORDERNO | 采购订单编号 | nvarchar(255) | 255 | ✓ |  |
| 22 | FPURCHASEORDERID | 采购订单ID | int | - | ✓ |  |
| 23 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 24 | FMATERIALSEQ | 物料行号 | int | - | ✓ |  |
| 25 | FORDERENTRYID | 采购订单明细ID | int | - | ✓ |  |
| 26 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 27 | FTAXAMOUNTLOC | 税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 28 | FEXPENSEDEPTID | 费用承担部门 | int | - | ✓ |  |
| 29 | FPLANPAYAMOUNTLOC | 计划付款金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 30 | FREALPAYAMOUNTLOC | 本次付款金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 31 | FPREPAYORDERNO | 预付订单号 | nvarchar(255) | 255 | ✓ |  |
| 32 | FPreMatchAmountFor | 预付已核销金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_PAYBILLSRCENTRY.FID` → `T_AP_PAYBILL.FID` （FK_AP_PAY_REFERENCE_AP_PAY）

### 152. `T_AP_PAYMatchLogENTRY_T` — T_AP_PAYMatchLogENTRY_T(应付付款核销表分录)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK; FK→T_AP_PAYMatchLogENTRY.FENTRYID |
| 2 | FID | 核销表内码 | int | - | ✓ | PK |
| 3 | FENDDATE | 到期日 | datetime | - |  |  |
| 4 | FALLAMOUNTFOR | 价税合计 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_PAYMatchLogENTRY_T.FENTRYID` → `T_AP_PAYMatchLogENTRY.FENTRYID` （Reference_99）

### 153. `T_AP_REFUNDBILLENTRY` — T_AP_REFUNDBILLENTRY(付款退款单明细)

- 字段 **27** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AP_REFUNDBILL.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSETTLETYPEID | 结算方式内码 | int | - | ✓ |  |
| 5 | FREFUNDAMOUNTFOR | 应退金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FACCOUNTID | 账号 | int | - | ✓ |  |
| 7 | FCASHACCOUNT | 现金账号 | int | - | ✓ |  |
| 8 | FINNERACCOUNTID | 内部账号 | int | - | ✓ |  |
| 9 | FOPPOSITEBANKNAME | 对方开户行 | nvarchar(80) | 80 | ✓ |  |
| 10 | FOPPOSITEBANKACCOUNT | 对方银行账号 | nvarchar(80) | 80 |  |  |
| 11 | FOPPOSITECCOUNTNAME | 对方账号名称 | nvarchar(80) | 80 |  |  |
| 12 | FREFUNDAMOUNT | 应退金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 13 | FWRITTENOFFSTATUS | 核销状态 | char(1) | 1 | ✓ |  |
| 14 | FWRITTENOFFAMOUNTFOR | 已核销金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FNOTE | 备注 | nvarchar(255) | 255 |  |  |
| 16 | FHANDLINGCHARGEFOR | 手续费 | decimal(23,10) | 23 | ✓ |  |
| 17 | FREALREFUNDAMOUNTFOR | 实退金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FHANDLINGCHARGE | 手续费本位币 | decimal(23,10) | 23 | ✓ |  |
| 19 | FREALREFUNDAMOUNT | 实退金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 20 | FBLEND | 勾兑 | char(1) | 1 | ✓ |  |
| 21 | FSETTLENO | 结算号 | nvarchar(80) | 80 | ✓ |  |
| 22 | FPURPOSEID | 收付款用途 | int | - | ✓ |  |
| 23 | FCOSTID | 费用项目 | int | - | ✓ |  |
| 24 | FREFUNDAMOUNTFOR_E | 退款金额 | decimal(23,10) | 23 |  |  |
| 25 | FREFUNDAMOUNT_E | 退款金额本位币 | decimal(23,10) | 23 |  |  |
| 26 | FPURCHASEORDERNO | 采购订单编号 | nvarchar(30) | 30 |  |  |
| 27 | FPURCHASEORDERID | 采购订单ID | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_REFUNDBILLENTRY.FID` → `T_AP_REFUNDBILL.FID` （Reference_20）

### 154. `T_AP_REFUNDBILLSRCENTRY` — T_AP_REFUNDBILLSRCENTRY(付款退款单源单明细)

- 字段 **15** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AP_REFUNDBILL.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSOURCETYPE | 源单类型 | varchar(36) | 36 | ✓ |  |
| 5 | FSRCBILLID | 源单内码 | int | - | ✓ |  |
| 6 | FSRCBILLNO | 源单编号 | nvarchar(30) | 30 | ✓ |  |
| 7 | FSRCROWID | 源单行内码 | int | - | ✓ |  |
| 8 | FSRCSEQ | 源单行号 | int | - | ✓ |  |
| 9 | FSRCCURRENCYID | 源单币别 | int | - | ✓ |  |
| 10 | FAFTTAXTOTALAMOUNT | 应退金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FEXPIRY | 到期日 | datetime | - |  |  |
| 12 | FSRCSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 13 | FPLANREFUNDAMOUNT | 计划退款金额 | decimal(23,10) | 23 |  |  |
| 14 | FREALREFUNDAMOUNT | 本次退款金额 | decimal(23,10) | 23 |  |  |
| 15 | FPAYPURPOSEID | 付款用途 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_REFUNDBILLSRCENTRY.FID` → `T_AP_REFUNDBILL.FID` （Reference_21）

### 155. `T_AP_RecPayConDateSet_L` — T_AP_RecPayConDateSet_L（收付款条件到期日计算日期对应多语言表）

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ | FK→T_AP_RecPayConDateSet.FID |
| 2 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 3 | FID | 到期日计算日期指定内码 | int | - | ✓ | PK |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_RecPayConDateSet_L.FPKID` → `T_AP_RecPayConDateSet.FID` （Reference_100）

### 156. `T_AP_SOURCEFORMABLE_L` — T_AP_SOURCEFORMABLE_L(上游单据多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ | FK→T_AP_SOURCEFORMABLE.FID |
| 2 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 3 | FID | 主表内码 | int | - | ✓ | PK |
| 4 | FNAME | 名称 | nvarchar(10) | 10 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AP_SOURCEFORMABLE_L.FPKID` → `T_AP_SOURCEFORMABLE.FID` （Reference_101）

### 157. `T_AR_ASSSALESORDER` — T_AR_ASSSALESORDER(关联销售订单)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 本表主键 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FASSAMOUNTFOR | 关联金额 | decimal(23,10) | 23 | ✓ |  |
| 5 | FASSBILLNO | 关联单据编号 | nvarchar(30) | 30 | ✓ |  |
| 6 | FASSBILLID | 关联单据ID | int | - | ✓ |  |
| 7 | FPREMATCHAMOUNTFOR | 预付预收已核销金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AR_ASSSALESORDER.?` → `T_AR_RECEIVEBILLENTRY.FENTRYID` （Reference_47）

### 158. `T_AR_BillingMatchLogENTRY` — T_AR_BillingMatchLogENTRY(应收开票核销表分录)

- 字段 **58** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FID | 核销表内码 | int | - | ✓ | PK |
| 3 | FSOURCETYPE | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FSRCBILLNO | 单据编号 | nvarchar(80) | 80 |  |  |
| 5 | FSRCBILLID | 单据内码 | int | - | ✓ | FK→T_AR_BillingMatchLog.FID |
| 6 | FSRCSEQ | 单据付款计划序号 | int | - | ✓ |  |
| 7 | FSRCROWID | 单据付款计划ID | int | - | ✓ |  |
| 8 | FCONTACTUNITTYPE | 往来单位类别 | varchar(36) | 36 |  |  |
| 9 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 10 | FOTHERCONTACTUNIT | 其他往来单位 | varchar(100) | 100 | ✓ |  |
| 11 | FACCTSYSTEMID | 核算体系 | int | - | ✓ |  |
| 12 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 13 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 14 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 15 | FBUSINESSORGID | 业务组织 | int | - | ✓ |  |
| 16 | FBUSINESSDEPTID | 业务部门 | int | - | ✓ |  |
| 17 | FBUSINESSERID | 业务员 | int | - | ✓ |  |
| 18 | FSRCDATE | 业务日期 | datetime | - |  |  |
| 19 | FMATERIALID | 物料 | int | - | ✓ |  |
| 20 | FBASICUNITID | 基本单位 | int | - | ✓ |  |
| 21 | FBASICUNITQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 22 | FBILLAMOUNTFOR | 金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 23 | FCUROPENAMOUNTFOR | 本次开票核销金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FCUROPENQTY | 本次开票核销数量 | decimal(23,10) | 23 | ✓ |  |
| 25 | FOPENAMOUNTFOR | 已开票核销金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 26 | FOPENQTY | 已开票核销数量 | decimal(23,10) | 23 | ✓ |  |
| 27 | FNOTOPENAMOUNTFOR | 未开票核销金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 28 | FNOTOPENQTY | 未开票核销数量 | decimal(23,10) | 23 | ✓ |  |
| 29 | FVERIFYSUBSEQ | 顺序号 | int | - | ✓ |  |
| 30 | FTargetBillTypeId | 目标单据类型 | varchar(36) | 36 | ✓ |  |
| 31 | FTargetEntryId | 目标单分录内码 | int | - | ✓ |  |
| 32 | FSourceFromId | 业务对象 | varchar(36) | 36 | ✓ |  |
| 33 | FTargetFromId | 目标业务对象 | varchar(36) | 36 | ✓ |  |
| 34 | FIsAdiBill | 是否产生调整单 | char(1) | 1 | ✓ |  |
| 35 | FBillConfigId | 核销借贷单据配置内码 | int | - | ✓ |  |
| 36 | FExpenseId | 费用项目 | int | - | ✓ |  |
| 37 | FBUSINESSGROUPID | 业务组 | int | - | ✓ |  |
| 38 | FEXCHANGETYPE | 汇率类型内码 | int | - | ✓ |  |
| 39 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 40 | FLOCALCURRID | 本位币 | int | - | ✓ |  |
| 41 | FTargetBillNO | 目标单据编号 | nvarchar(80) | 80 |  |  |
| 42 | FTargetBillID | 目标单据内码 | int | - | ✓ |  |
| 43 | FTargetBillSEQ | 目标明细序号 | int | - | ✓ |  |
| 44 | FIsWriteAmount | 是否需要反写 | char(1) | 1 | ✓ |  |
| 45 | FBUYIVQTY | 采购发票数量 | decimal(23,10) | 23 | ✓ |  |
| 46 | FEntryTaxRate | 税率 | decimal(23,10) | 23 | ✓ |  |
| 47 | FHadMatchAmountFor | 已开票金额（下推审核反写、核销反写） | decimal(23,10) | 23 | ✓ |  |
| 48 | FTheMatchNoTaxAmount | 本次核销不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 49 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 50 | FLOT | 批号 | int | - | ✓ |  |
| 51 | FPAYORGID | 收付组织 | int | - | ✓ |  |
| 52 | FLOT_Text | 批号文本 | nvarchar(255) | 255 | ✓ |  |
| 53 | FGenBillTypeID | 核销单据生成方式 | int | - |  |  |
| 54 | FPAYCONDITON | 收付款条件 | varchar(10) | 10 |  |  |
| 55 | FCURDIFFAMOUNT | 本次核销差异金额 | decimal(23,10) | 23 | ✓ |  |
| 56 | FCURDIFFALLAMOUNT | 本次价税合计差异金额 | decimal(23,10) | 23 | ✓ |  |
| 57 | FCUROPENAMOUNT | 本次开票核销金额(本位币) | decimal(23,10) | 23 | ✓ |  |
| 58 | FISPRICEEXCLUDETAX | 价外税 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AR_BillingMatchLogENTRY.FSRCBILLID` → `T_AR_BillingMatchLog.FID` （Reference_102）

### 159. `T_AR_BillingMatchSchemeEntry` — T_AR_BillingMatchSchemeEntry（核销方案表体）

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FMatchSchemeID | 内码 | int | - | ✓ | FK→T_AR_BillingMatchScheme.FMatchSchemeID |
| 3 | FSeqId | 序号 | varchar(30) | 30 | ✓ |  |
| 4 | FIsAllow | 是否允许 | char(1) | 1 | ✓ |  |
| 5 | FIsAllowEdit | 是否允许修改 | char(1) | 1 | ✓ |  |
| 6 | FMATCHBILLID | 核销单据内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AR_BillingMatchSchemeEntry.FMatchSchemeID` → `T_AR_BillingMatchScheme.FMatchSchemeID` （Reference_56）

### 160. `T_AR_BillingMatchScheme_L` — T_AR_BillingMatchScheme_L(核销方案多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 3 | FMatchSchemeID | 核销方案内码 | int | - | ✓ | FK→T_AR_BillingMatchScheme.FMatchSchemeID |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AR_BillingMatchScheme_L.FMatchSchemeID` → `T_AR_BillingMatchScheme.FMatchSchemeID` （Reference_85）

### 161. `T_AR_BusinessTYPEENUM_L` — T_AR_BusinessTYPEENUM_L(业务类型多语言）

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 3 | FID | 主表内码 | int | - | ✓ | PK; FK→T_AR_BusinessTYPEENUM.FID |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AR_BusinessTYPEENUM_L.FID` → `T_AR_BusinessTYPEENUM.FID` （Reference_82）

### 162. `T_AR_InnerRecClearEntry` — T_AR_InnerRecClearEntry(内部应收清理单表体）

- 字段 **28** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPURPOSEID | 付款用途 | int | - | ✓ |  |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSRCDATE | 业务日期 | datetime | - | ✓ |  |
| 4 | FSEQ | 序号 | int | - | ✓ |  |
| 5 | FSOURCETYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 6 | FSRCBILLID | 源单内码 | int | - | ✓ |  |
| 7 | FSRCBILLNO | 源单编号 | nvarchar(80) | 80 | ✓ |  |
| 8 | FSRCROWID | 源单行内码 | int | - | ✓ |  |
| 9 | FSRCSEQ | 源单行号 | int | - | ✓ |  |
| 10 | FEXCHANGETYPE | 汇率类型内码 | int | - | ✓ |  |
| 11 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 13 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→T_AR_InnerRecClear.FID |
| 14 | FBUSINESSGROUPID | 业务组内码 | int | - | ✓ |  |
| 15 | FBUSINESSDEPTID | 业务部门内码 | int | - | ✓ |  |
| 16 | FBUSINESSERID | 业务员内码 | int | - | ✓ |  |
| 17 | FBUSINESSORGID | 业务组织内码 | int | - | ✓ |  |
| 18 | FMatchAMOUNTFOR | 核销金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FMATCHAMOUNT | 核销本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FMatchType | 核销种类 | char(1) | 1 | ✓ |  |
| 21 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 22 | FOTHERCONTACTUNIT | 其他往来单位名称 | varchar(100) | 100 |  |  |
| 23 | FACCTSYSTEMID | 核算体系 | int | - | ✓ |  |
| 24 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 25 | FPAYAMOUNTFOR | 应付金额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FENDDATE | 到期日 | datetime | - | ✓ |  |
| 27 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 28 | FOperatorType | 业务员类型 | nvarchar(20) | 20 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AR_InnerRecClearEntry.FENTRYID` → `T_AR_InnerRecClear.FID` （Reference_103）

### 163. `T_AR_MatchSchemeEntry` — T_AR_MatchSchemeEntry（核销方案表体）

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSeqId | 序号 | varchar(30) | 30 | ✓ |  |
| 2 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 3 | FMatchSchemeID | 内码 | int | - | ✓ | FK→T_AR_MatchScheme.FMatchSchemeID |
| 4 | FIsAllow | 是否允许 | char(1) | 1 | ✓ |  |
| 5 | FIsAllowEdit | 是否允许修改 | char(1) | 1 | ✓ |  |
| 6 | FMATCHBILLID | 核销单据内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AR_MatchSchemeEntry.FMatchSchemeID` → `T_AR_MatchScheme.FMatchSchemeID` （Reference_56）

### 164. `T_AR_MatchScheme_L` — T_AR_MatchScheme_L(核销方案多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 3 | FMatchSchemeID | 核销方案内码 | int | - | ✓ | FK→T_AR_MatchScheme.FMatchSchemeID |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AR_MatchScheme_L.FMatchSchemeID` → `T_AR_MatchScheme.FMatchSchemeID` （Reference_104）

### 165. `T_AR_MatckEntry` — T_AR_MatckEntry(核销单表体)

- 字段 **28** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPURPOSEID | 付款用途 | int | - | ✓ |  |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AR_Matck.FID |
| 3 | FSRCDATE | 业务日期 | datetime | - | ✓ |  |
| 4 | FSEQ | 序号 | int | - | ✓ |  |
| 5 | FSOURCETYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 6 | FSRCBILLID | 源单内码 | int | - | ✓ |  |
| 7 | FSRCBILLNO | 源单编号 | nvarchar(80) | 80 | ✓ |  |
| 8 | FSRCROWID | 源单行内码 | int | - | ✓ |  |
| 9 | FSRCSEQ | 源单行号 | int | - | ✓ |  |
| 10 | FEXCHANGETYPE | 汇率类型内码 | int | - | ✓ |  |
| 11 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 13 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 14 | FBUSINESSGROUPID | 业务组内码 | int | - | ✓ |  |
| 15 | FBUSINESSDEPTID | 业务部门内码 | int | - | ✓ |  |
| 16 | FBUSINESSERID | 业务员内码 | int | - | ✓ |  |
| 17 | FBUSINESSORGID | 业务组织内码 | int | - | ✓ |  |
| 18 | FMatchAMOUNTFOR | 核销金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FMATCHAMOUNT | 核销本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FMatchType | 核销种类 | char(1) | 1 | ✓ |  |
| 21 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 22 | FOTHERCONTACTUNIT | 其他往来单位名称 | varchar(100) | 100 |  |  |
| 23 | FACCTSYSTEMID | 核算体系 | int | - | ✓ |  |
| 24 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 25 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 26 | FOperatorType | 业务员类别 | nvarchar(20) | 20 | ✓ |  |
| 27 | FINSTANTEXCHANGERATE | 即时汇率 | decimal(23,10) | 23 | ✓ |  |
| 28 | FMATCHFAG | 匹配标识 | varbinary(36) | 36 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AR_MatckEntry.FID` → `T_AR_Matck.FID` （Reference_106）

### 166. `T_AR_OtherRecAbleENTRY` — T_AR_OtherRecAbleENTRY(其他应收单表体）

- 字段 **19** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FSEQ | 序号 | int | - | ✓ |  |
| 3 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AR_OtherRecAble.FID |
| 4 | FCOSTID | 费用项目 | int | - |  |  |
| 5 | FAMOUNTFOR | 金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FCOMMENT | 备注 | varchar(255) | 255 | ✓ |  |
| 7 | FSOURCETYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 8 | FSOURCEBILLNO | 源单编码 | nvarchar(30) | 30 | ✓ |  |
| 9 | FAMOUNT | 金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 10 | FNOTAXAMOUNTFOR | 不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FTAXAMOUNTFOR | 税额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FNOTAXAMOUNT | 不含税金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 13 | FTAXAMOUNT | 税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 14 | FCOSTDEPARTMENTID | 费用承担部门 | int | - | ✓ |  |
| 15 | FAPPLYAMOUNT | 付款申请关联金额 | decimal(23,10) | 23 |  |  |
| 16 | FINVOICETYPE | 发票类型 | char(1) | 1 | ✓ |  |
| 17 | FCREATEINVOICE | 已生成发票 | char(1) | 1 | ✓ |  |
| 18 | FIVAmountFor | 已开票金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FENTRYTAXRATE | 税率 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AR_OtherRecAbleENTRY.FID` → `T_AR_OtherRecAble.FID` （Reference_97）

### 167. `T_AR_RECEIVEBILLSRCENTRY` — T_AR_RECEIVEBILLSRCENTRY(收款单源单明细)

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AR_RECEIVEBILL.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSRCBILLID | 源单内码 | int | - | ✓ |  |
| 5 | FSRCROWID | 源单行内码 | int | - | ✓ |  |
| 6 | FSRCSEQ | 源单行号 | int | - | ✓ |  |
| 7 | FSRCBILLTYPEID | 源单类型 | varchar(255) | 255 | ✓ |  |
| 8 | FSRCBILLNO | 源单编号 | nvarchar(255) | 255 | ✓ |  |
| 9 | FAFTTAXTOTALAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 10 | FSRCSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 11 | FSRCCURRENCYID | 源单币别 | int | - | ✓ |  |
| 12 | FEXPIRY | 到期日 | datetime | - |  |  |
| 13 | FPLANRECAMOUNT | 计划收款金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FREALRECAMOUNT | 本次收款金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AR_RECEIVEBILLSRCENTRY.FID` → `T_AR_RECEIVEBILL.FID` （FK_AR_REC_REFERENCE_AR_REC）

### 168. `T_AR_RECMacthLogENTRY` — T_AR_RECMacthLogENTRY(应收收款核销表分录)

- 字段 **50** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FID | 核销表内码 | int | - | ✓ | PK; FK→T_AR_RECMacthLog.FID |
| 3 | FSOURCETYPE | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FSRCBILLNO | 单据编号 | nvarchar(80) | 80 |  |  |
| 5 | FSRCBILLID | 单据内码 | int | - | ✓ |  |
| 6 | FSRCSEQ | 单据付款计划序号 | int | - | ✓ |  |
| 7 | FSRCROWID | 单据付款计划ID | int | - | ✓ |  |
| 8 | FCONTACTUNITTYPE | 往来单位类别 | varchar(36) | 36 |  |  |
| 9 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 10 | FOTHERCONTACTUNIT | 其他往来单位 | varchar(100) | 100 | ✓ |  |
| 11 | FACCTSYSTEMID | 核算体系 | int | - | ✓ |  |
| 12 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 13 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 14 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 15 | FBUSINESSORGID | 业务组织 | int | - | ✓ |  |
| 16 | FBUSINESSDEPTID | 业务部门 | int | - | ✓ |  |
| 17 | FBUSINESSERID | 业务员 | int | - | ✓ |  |
| 18 | FSRCDATE | 业务日期 | datetime | - |  |  |
| 19 | FPLANAMOUNTFOR | 表体计划金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 20 | FCURWRITTENOFFAMOUNTFOR | 本次核销金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 21 | FWRITTENOFFAMOUNTFOR | 表体计划已核销金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 22 | FNOTWRITTENOFFAMOUNTFOR | 表体计划未核销金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 23 | FVERIFYSUBSEQ | 顺序号 | int | - | ✓ |  |
| 24 | FTargetBillTypeId | 目标单据类型 | varchar(36) | 36 | ✓ |  |
| 25 | FTargetEntryId | 目标单分录内码 | int | - | ✓ |  |
| 26 | FSourceFromId | 业务对象 | varchar(36) | 36 | ✓ |  |
| 27 | FTargetFromId | 目标业务对象 | varchar(36) | 36 | ✓ |  |
| 28 | FIsAdiBill | 是否产生调整单 | char(1) | 1 | ✓ |  |
| 29 | FBillConfigId | 核销借贷单据配置内码 | int | - | ✓ |  |
| 30 | FBUSINESSGROUPID | 业务组 | int | - | ✓ |  |
| 31 | FEXCHANGETYPE | 汇率类型内码 | int | - | ✓ |  |
| 32 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 33 | FLOCALCURRID | 本位币 | int | - | ✓ |  |
| 34 | FTargetBillNO | 目标单据编号 | nvarchar(80) | 80 |  |  |
| 35 | FTargetBillID | 目标单据内码 | int | - | ✓ |  |
| 36 | FTargetBillSEQ | 目标明细序号 | int | - | ✓ |  |
| 37 | FIsWriteAmount | 是否需要反写 | char(1) | 1 | ✓ |  |
| 38 | FPrepaidEntryId | 预收预付对应订单的内码 | int | - | ✓ |  |
| 39 | FPURPOSEID | 收付款用途 | int | - | ✓ |  |
| 40 | FPrepaidTablenName | 预收预付对应订单表 | nvarchar(30) | 30 | ✓ |  |
| 41 | FPAYORGID | 收付组织 | int | - | ✓ |  |
| 42 | FGenBillTypeID | 核销单据生成方式 | int | - |  |  |
| 43 | FBILLMATCHLOGID | 对应开票核销日志ID | int | - | ✓ |  |
| 44 | FCURWRITTENOFFAMOUNT | 本次核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 45 | FWRITTENOFFAMOUNT | 已核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 46 | FNOTWRITTENOFFAMOUNT | 未核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 47 | FPLANAMOUNT | 应收金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 48 | FMatchFag | 核销记录匹配标识 | varchar(30) | 30 | ✓ |  |
| 49 | FMatchRecordAmount | 核销记录的核销金额 | decimal(23,10) | 23 | ✓ |  |
| 50 | FBILLWRITTENOFFAMOUNT | 单据已核销金额本位币 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AR_RECMacthLogENTRY.FID` → `T_AR_RECMacthLog.FID` （Reference_58）

### 169. `T_AR_REFUNDBILLENTRY` — T_AR_REFUNDBILLENTRY(收款退款单明细)

- 字段 **26** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AR_REFUNDBILL.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSETTLETYPEID | 结算方式内码 | int | - | ✓ |  |
| 5 | FREFUNDAMOUNTFOR | 应退金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FACCOUNTID | 账号 | int | - | ✓ |  |
| 7 | FREFUNDAMOUNT | 应退金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 8 | FWRITTENOFFSTATUS | 核销状态 | char(1) | 1 | ✓ |  |
| 9 | FWRITTENOFFAMOUNTFOR | 已核销金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FNOTE | 备注 | nvarchar(255) | 255 |  |  |
| 11 | FHANDLINGCHARGEFOR | 手续费 | decimal(23,10) | 23 | ✓ |  |
| 12 | FREALREFUNDAMOUNTFOR | 实退金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FHANDLINGCHARGE | 手续费本位币 | decimal(23,10) | 23 | ✓ |  |
| 14 | FREALREFUNDAMOUNT | 实退金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 15 | FINNERACCOUNTID | 内部账号 | int | - | ✓ |  |
| 16 | FCASHACCOUNT | 现金账号 | int | - | ✓ |  |
| 17 | FOPPOSITEBANKNAME | 对方开户行 | nvarchar(80) | 80 | ✓ |  |
| 18 | FOPPOSITEBANKACCOUNT | 对方银行账号 | nvarchar(80) | 80 |  |  |
| 19 | FOPPOSITECCOUNTNAME | 对方账号名称 | nvarchar(80) | 80 |  |  |
| 20 | FBLEND | 勾兑 | char(1) | 1 | ✓ |  |
| 21 | FSETTLENO | 结算号 | nvarchar(80) | 80 | ✓ |  |
| 22 | FPURPOSEID | 收付款用途 | int | - | ✓ |  |
| 23 | FREFUNDAMOUNTFOR_E | 退款金额 | decimal(23,10) | 23 |  |  |
| 24 | FREFUNDAMOUNT_E | 退款金额本位币 | decimal(23,10) | 23 |  |  |
| 25 | FSALEORDERNO | 销售订单编号 | nvarchar(30) | 30 |  |  |
| 26 | FSALEORDERID | 销售订单ID | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AR_REFUNDBILLENTRY.FID` → `T_AR_REFUNDBILL.FID` （Reference_34）

### 170. `T_AR_REFUNDBILLSRCENTRY` — T_AR_REFUNDBILLSRCENTRY(收款退款单源单明细)

- 字段 **15** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_AR_REFUNDBILL.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSOURCETYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 5 | FSRCBILLID | 源单内码 | int | - | ✓ |  |
| 6 | FSRCBILLNO | 源单编号 | nvarchar(30) | 30 | ✓ |  |
| 7 | FSRCROWID | 源单行内码 | int | - | ✓ |  |
| 8 | FSRCSEQ | 源单行号 | int | - | ✓ |  |
| 9 | FSRCCURRENCYID | 源单币别 | int | - | ✓ |  |
| 10 | FAFTTAXTOTALAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 11 | FEXPIRY | 到期日 | datetime | - |  |  |
| 12 | FSRCSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 13 | FPLANREFUNDAMOUNT | 计划退款金额 | decimal(23,10) | 23 |  |  |
| 14 | FREALREFUNDAMOUNT | 本次退款金额 | decimal(23,10) | 23 |  |  |
| 15 | FPAYPURPOSEID | 付款用途 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AR_REFUNDBILLSRCENTRY.FID` → `T_AR_REFUNDBILL.FID` （Reference_35）

### 171. `T_AR_ReceivABLETAX` — T_AR_ReceivABLETAX(应收单税组合）

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 明细表的主键 | int | - | ✓ | FK→t_AR_receivableEntry.FENTRYID |
| 2 | FDetailID | 本表的主键 | int | - | ✓ |  |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FTAXRATEID | 税率名称 | int | - |  |  |
| 5 | FTAXRATE | 税率 | decimal(23,10) | 23 |  |  |
| 6 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 |  |  |
| 7 | FCOSTPERCENT | 计入成本比例 | decimal(23,10) | 23 |  |  |
| 8 | FVAT | 增值税 | char(1) | 1 |  |  |
| 9 | FSELLERWITHHOLDING | 卖方代扣代缴 | char(1) | 1 |  |  |
| 10 | FBUYERWITHHOLDING | 买方代扣代缴 | char(1) | 1 |  |  |
| 11 | FCostAmount | 计入成本金额 | decimal(23,10) | 23 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_AR_ReceivABLETAX.FEntryID` → `t_AR_receivableEntry.FENTRYID` （Reference_109）

### 172. `T_CN_ALTERAPPLY_L` — T_CN_ALTERAPPLY_L(银行账户变更单多语言表)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 银行账户变更单内码 | int | - | ✓ | PK; FK→T_CN_ALTERAPPLY.FID |
| 3 | FLOCALEID | 语言内码 | int | - |  |  |
| 4 | FNAME | 账户名称 | nvarchar(100) | 100 |  |  |
| 5 | FACNTAREANAME | 原账户地区名 | nvarchar(100) | 100 |  |  |
| 6 | FNEWACNTAREANAME | 新账户地区名 | nvarchar(100) | 100 |  |  |
| 7 | FDESCRIPTION | 原备注 | nvarchar(255) | 255 |  |  |
| 8 | FNEWDESCRIPTION | 新备注 | nvarchar(255) | 255 |  |  |
| 9 | FOPENADDRESSREC | 原银行地址 | nvarchar(255) | 255 |  |  |
| 10 | FNEWBANKADDRESS | 新银行地址 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_ALTERAPPLY_L.FID` → `T_CN_ALTERAPPLY.FID` （银行账户变更关系）

### 173. `T_CN_BANKACNTBALENTRY` — T_CN_BANKACNTBALENTRY（银行存款余额表体）

- 字段 **13** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_BANKACNTBAL.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 5 | FBANKACNTID | 银行账号 | int | - | ✓ |  |
| 6 | FINNERACCOUNTID | 内部账号 | int | - | ✓ |  |
| 7 | FYEARDEBITAMOUNT | 企业方本年收入累计 | decimal(23,10) | 23 | ✓ |  |
| 8 | FYEARCREDITAMOUNT | 企业方本年支出累计 | decimal(23,10) | 23 | ✓ |  |
| 9 | FENTAMOUNT | 企业方余额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FMAINBOOKCURID | 本位币 | int | - | ✓ |  |
| 11 | FYEARDEBITAMOUNTLOC | 企业方本年收入累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 12 | FYEARCREDITAMOUNTLOC | 企业方本年支出累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 13 | FENTAMOUNTLOC | 企业方余额本位币 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_BANKACNTBALENTRY.FID` → `T_CN_BANKACNTBAL.FID` （Reference_25）

### 174. `T_CN_BANKACNTBALINITENTRY` — T_CN_BANKACNTBALINITENTRY（银行存款期初表体）

- 字段 **22** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_BANKACNTBALINIT.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 5 | FBANKID | 银行 | int | - | ✓ |  |
| 6 | FBANKACNTID | 银行账号 | int | - | ✓ |  |
| 7 | FINNERACCOUNTID | 内部账号 | int | - | ✓ |  |
| 8 | FYEARDEBITAMOUNT | 企业方本年收入累计 | decimal(23,10) | 23 | ✓ |  |
| 9 | FYEARCREDITAMOUNT | 企业方本年支出累计 | decimal(23,10) | 23 | ✓ |  |
| 10 | FENTAMOUNT | 企业方期初余额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FBANKAMOUNT | 银行方期初余额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FNOREACHENTAMOUNT | 企业未达金额合计 | decimal(23,10) | 23 | ✓ |  |
| 13 | FNOREACHBANKAMOUNT | 银行未达金额合计 | decimal(23,10) | 23 | ✓ |  |
| 14 | FDC | 余额方向 | smallint | - | ✓ |  |
| 15 | FISBALANCE | 是否平衡 | char(1) | 1 | ✓ |  |
| 16 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 17 | FYEARDEBITAMOUNTLOC | 企业方本年收入累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 18 | FYEARCREDITAMOUNTLOC | 企业方本年支出累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 19 | FENTAMOUNTLOC | 企业方期初余额本位币 | decimal(23,10) | 23 | ✓ |  |
| 20 | FBANKAMOUNTLOC | 银行方期初余额本位币 | decimal(23,10) | 23 | ✓ |  |
| 21 | FNOREACHENTAMOUNTLOC | 企业未达金额合计本位币 | decimal(23,10) | 23 | ✓ |  |
| 22 | FNOREACHBANKAMOUNTLOC | 银行未达金额合计本位币 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_BANKACNTBALINITENTRY.FID` → `T_CN_BANKACNTBALINIT.FID` （Reference_4）

### 175. `T_CN_BANKACNTSTATEENTRY` — T_CN_BANKACNTSTATEENTRY（银行对账单表体）

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_BANKACNTSTATE.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FTRANSDATE | 交易日期 | datetime | - |  |  |
| 5 | FDEBITAMOUNT | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FCREDITAMOUNT | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FBALANCEAMOUNT | 余额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 9 | FSETTLENO | 结算号 | nvarchar(80) | 80 | ✓ |  |
| 10 | FEXPLANATION | 摘要 | nvarchar(255) | 255 | ✓ |  |
| 11 | FBLEND | 勾兑 | char(1) | 1 | ✓ |  |
| 12 | FOPPOSITEBANKNAME | 对方开户银行 | nvarchar(255) | 255 | ✓ |  |
| 13 | FOPPOSITEBANKACNTNO | 对方银行账号 | nvarchar(80) | 80 | ✓ |  |
| 14 | FOPPOSITECCOUNTNAME | 对方账号名称 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_BANKACNTSTATEENTRY.FID` → `T_CN_BANKACNTSTATE.FID` （Reference_36）

### 176. `T_CN_BANKACNT_L` — T_CN_BANKACNT_L（银行账号多语言表）

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FBANKACNTID | 银行账号内码 | int | - | ✓ | FK→T_CN_BANKACNT.FBANKACNTID |
| 3 | FLOCALEID | 语言标识 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FACNTNAME | 账户名称 | nvarchar(255) | 255 | ✓ |  |
| 6 | FACNTAREANAME | 账户地区名 | nvarchar(255) | 255 | ✓ |  |
| 7 | FCOMMENT | 备注 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_BANKACNT_L.FBANKACNTID` → `T_CN_BANKACNT.FBANKACNTID` （多语言关系）

### 177. `T_CN_BANKSTATESLTENTRY` — T_CN_BANKSTATESLTENTRY（银行对账单引入方案明细）

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 方案内码 | int | - | ✓ | PK; FK→T_CN_BANKSTATESOLUTION.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FCOLUMNNAME | 文件列名 | nvarchar(255) | 255 | ✓ |  |
| 5 | FFIELDNAME | 单据字段 | nvarchar(80) | 80 | ✓ |  |
| 6 | FFIELDKEY | 字段标识 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_BANKSTATESLTENTRY.FID` → `T_CN_BANKSTATESOLUTION.FID` （Reference_65）

### 178. `T_CN_BANKSTATESOLUTION_L` — T_CN_BANKSTATESOLUTION_L（银行对账单引入方案多语言）

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 方案内码 | int | - | ✓ | PK; FK→T_CN_BANKSTATESOLUTION.FID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_BANKSTATESOLUTION_L.FID` → `T_CN_BANKSTATESOLUTION.FID` （Reference_66）

### 179. `T_CN_BANKTOACCOUNTENTRY` — T_CN_BANKTOACCOUNTENTRY(银行账号对应科目表体)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_BANKTOACCOUNT.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FACCOUNTBOOKID | 账簿 | int | - | ✓ |  |
| 5 | FACCOUNTID | 科目 | int | - | ✓ |  |
| 6 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 7 | FBANKACCOUNTID | 银行账号 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_BANKTOACCOUNTENTRY.FID` → `T_CN_BANKTOACCOUNT.FID` （FK_CN_BANKTOREQENTRY）

### 180. `T_CN_BANKTRANSBILLENTRY` — T_CN_BANKTRANSBILLENTRY（银行转账单表体）

- 字段 **21** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - |  | PK; FK→T_CN_BANKTRANSBILL.FID |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FFROMBANKID | 转出银行 | int | - | ✓ |  |
| 5 | FFROMBANKACNTID | 转出账号 | int | - | ✓ |  |
| 6 | FOUTCURRENCYID | 转出币别 | int | - | ✓ |  |
| 7 | FTOBANKID | 转入银行 | int | - | ✓ |  |
| 8 | FTOBANKACNTID | 转入账号 | int | - | ✓ |  |
| 9 | FINCURRENCYID | 转入币别 | int | - | ✓ |  |
| 10 | FAMOUNT | 转入金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FFEE | 手续费 | decimal(23,10) | 23 | ✓ |  |
| 12 | FTOTALAMOUNT | 转出金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FSETTLENO | 结算号 | nvarchar(80) | 80 | ✓ |  |
| 14 | FEXPLANATION | 摘要 | nvarchar(255) | 255 | ✓ |  |
| 15 | FINBLEND | 转入勾兑 | char(1) | 1 | ✓ |  |
| 16 | FOUTBLEND | 转出勾兑 | char(1) | 1 | ✓ |  |
| 17 | FINEXCHANGERATE | 转入汇率 | decimal(23,10) | 23 | ✓ |  |
| 18 | FOUTEXCHANGERATE | 转出汇率 | decimal(23,10) | 23 | ✓ |  |
| 19 | FAMOUNTLOC | 转入金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 20 | FTOTALAMOUNTLOC | 转出金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 21 | FFEELOC | 手续费本位币 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_BANKTRANSBILLENTRY.FID` → `T_CN_BANKTRANSBILL.FID` （Reference_52）

### 181. `T_CN_BANKTRANSCFGENTRY` — T_CN_BANKTRANSCFGENTRY（银行存取款类单据配置表体）

- 字段 **37** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_BANKTRANSCFG.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FBILLFORMID | 单据标识 | varchar(36) | 36 | ✓ |  |
| 4 | FFLAG | 存取标识 | char(1) | 1 | ✓ |  |
| 5 | FBILLTYPEIDKEY | 单据类型标识 | varchar(36) | 36 | ✓ |  |
| 6 | FBILLIDKEY | 单据内码标识 | varchar(36) | 36 | ✓ |  |
| 7 | FBILLNOKEY | 单据编码字段标识 | varchar(36) | 36 | ✓ |  |
| 8 | FENTRYIDKEY | 单据分录内码标识 | varchar(36) | 36 | ✓ |  |
| 9 | FBILLSEQKEY | 单据分录序号标识 | varchar(36) | 36 | ✓ |  |
| 10 | FFILTER | 单据过滤条件 | varchar(255) | 255 | ✓ |  |
| 11 | FDATEKEY | 业务日期字段 | varchar(36) | 36 | ✓ |  |
| 12 | FCURRENCYIDKEY | 币别 | varchar(36) | 36 | ✓ |  |
| 13 | FDEBITAMOUNTKEY | 借方金额 | varchar(100) | 100 | ✓ |  |
| 14 | FCREDITAMOUNTKEY | 贷方金额 | varchar(100) | 100 | ✓ |  |
| 15 | FSETTLETYPEIDKEY | 结算方式 | varchar(36) | 36 | ✓ |  |
| 16 | FSETTLENOKEY | 结算号 | varchar(36) | 36 | ✓ |  |
| 17 | FEXPLANATIONKEY | 摘要 | varchar(36) | 36 | ✓ |  |
| 18 | FOPPOSITEBANKNAMEKEY | 对方开户银行 | varchar(36) | 36 | ✓ |  |
| 19 | FOPPOSITEBANKACNTNOKEY | 对方银行账号 | varchar(36) | 36 | ✓ |  |
| 20 | FOPPOSITECCOUNTNAMEKEY | 对方账户名称 | varchar(36) | 36 | ✓ |  |
| 21 | FBANKIDKEY | 银行 | varchar(36) | 36 | ✓ |  |
| 22 | FBANKACNTIDKEY | 银行账号 | varchar(36) | 36 | ✓ |  |
| 23 | FSETTLEORGIDKEY | 结算组织 | varchar(36) | 36 | ✓ |  |
| 24 | FAPPROVERIDKEY | 审核人标识 | varchar(36) | 36 | ✓ |  |
| 25 | FCREATORIDKEY | 制单人标识 | varchar(36) | 36 | ✓ |  |
| 26 | FBLENDKEY | 勾对标识 | varchar(36) | 36 | ✓ |  |
| 27 | FTYPE | 现金银行业务分类 | char(1) | 1 | ✓ |  |
| 28 | FDOCUMENTSTATUSKEY | 数据状态字段标识 | varchar(36) | 36 | ✓ |  |
| 29 | FCONTACTUNITTYPEKEY | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 30 | FCONTACTUNITKEY | 往来单位 | varchar(36) | 36 | ✓ |  |
| 31 | FOTHERCONTACTUNITKEY | 其他往来单位 | varchar(36) | 36 | ✓ |  |
| 32 | FPURPOSEIDKEY | 收付款用途 | varchar(36) | 36 | ✓ |  |
| 33 | FPAYORGIDKEY | 收付组织 | varchar(36) | 36 | ✓ |  |
| 34 | FINNERACCOUNTIDKEY | 内部账号 | varchar(36) | 36 | ✓ |  |
| 35 | FAPPROVEDATEKEY | 审核日期标识 | varchar(36) | 36 | ✓ |  |
| 36 | FLOCALCURRENCYIDKEY | 本位币 | varchar(36) | 36 | ✓ |  |
| 37 | FEXCHANGERATEKEY | 汇率 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_BANKTRANSCFGENTRY.FID` → `T_CN_BANKTRANSCFG.FID` （Reference_27）

### 182. `T_CN_BILLPAYOTHER` — T_CN_BILLPAYOTHER（应付票据-其他信息）

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 子单据头ID | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_BILLPAYSETTLE.FID |
| 3 | FCREATORID | 创建人 | int | - | ✓ |  |
| 4 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 5 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 6 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 7 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 8 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 9 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 10 | FCANCELLERID | 作废人内码 | int | - | ✓ |  |
| 11 | FCANCELDATE | 作废日期 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_BILLPAYOTHER.FID` → `T_CN_BILLPAYSETTLE.FID` （FK_BILLPAY_BILLPAYOTHER）

### 183. `T_CN_BILLPAYSETTLEENTRY` — T_CN_BILLPAYSETTLEENTRY（应付票据结算单明细）

- 字段 **19** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_BILLPAYSETTLE.FID |
| 3 | FPAYBANKACNTID | 付款银行账号 | int | - | ✓ |  |
| 4 | FPARAMOUNT | 票面金额 | decimal(23,10) | 23 | ✓ |  |
| 5 | FREALPAYAMOUNT | 实付金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FRETURNBILLAMOUNT | 退票金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FINTERESTAMOUNT | 利息 | decimal(23,10) | 23 | ✓ |  |
| 8 | FEXPENSESAMOUNT | 费用 | decimal(23,10) | 23 | ✓ |  |
| 9 | FBLEND | 勾兑 | char(1) | 1 | ✓ |  |
| 10 | FSETTLENO | 结算号 | nvarchar(80) | 80 | ✓ |  |
| 11 | FINNERACCOUNTID | 内部账户 | int | - | ✓ |  |
| 12 | FRELATEDBILLID | 关联单据内码 | int | - | ✓ |  |
| 13 | FISBZJZH | 是否保证金账户 | char(1) | 1 | ✓ |  |
| 14 | FREALPAYAMOUNTLOC | 实付金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 15 | FINTERESTAMOUNTLOC | 利息本位币 | decimal(23,10) | 23 | ✓ |  |
| 16 | FEXPENSESAMOUNTLOC | 费用本位币 | decimal(23,10) | 23 | ✓ |  |
| 17 | FRETURNBILLAMOUNTLOC | 退票金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 18 | FPARAMOUNTLOC | 票面金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 19 | FEXPLANATION | 摘要 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_BILLPAYSETTLEENTRY.FID` → `T_CN_BILLPAYSETTLE.FID` （Reference_60）

### 184. `T_CN_BILLRECEIVABLEENDORSE` — T_CN_BILLRECEIVABLEENDORSE（应收票据背书明细）

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_BILLRECEIVABLE.FID |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FENDORSEDATE | 背书日期 | datetime | - |  |  |
| 5 | FENDORSER | 背书人（前手） | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_BILLRECEIVABLEENDORSE.FID` → `T_CN_BILLRECEIVABLE.FID` （Reference_28）

### 185. `T_CN_BILLRECOTHER` — T_CN_BILLRECOTHER（应收票据-其他信息）

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 子单据头ID | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_BILLRECEIVABLE.FID |
| 3 | FCREATORID | 创建人 | int | - | ✓ |  |
| 4 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 5 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 6 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 7 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 8 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 9 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 10 | FCANCELLERID | 作废人内码 | int | - | ✓ |  |
| 11 | FCANCELDATE | 作废日期 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_BILLRECOTHER.FID` → `T_CN_BILLRECEIVABLE.FID` （FK_BILLRECOTHER-REC）

### 186. `T_CN_BILLRECSETTLEENTRY` — T_CN_BILLRECSETTLEENTRY（应收票据结算单明细）

- 字段 **29** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_BILLRECSETTLE.FID |
| 3 | FRECBANKACNTID | 收款账号 | int | - | ✓ |  |
| 4 | FPARAMOUNT | 票面金额 | decimal(23,10) | 23 | ✓ |  |
| 5 | FREALRECAMOUNT | 实收金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FENDORSEAMOUNT | 背书金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FENDORSERETAMOUNT | 背书退回金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FRETURNBILLAMOUNT | 退票金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FDISCOUNTRATE | 贴现率% | decimal(23,10) | 23 | ✓ |  |
| 10 | FINTERESTAMOUNT | 利息 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDISINTERESTAMOUNT | 贴现息 | decimal(23,10) | 23 | ✓ |  |
| 12 | FEXPENSESAMOUNT | 费用 | decimal(23,10) | 23 | ✓ |  |
| 13 | FBEENDORSEDUNITTYPE | 被背书单位类型 | varchar(30) | 30 | ✓ |  |
| 14 | FBEENDORSEDUNIT | 被背书单位 | int | - | ✓ |  |
| 15 | FDISCOUNTBANK | 贴现银行 | nvarchar(80) | 80 | ✓ |  |
| 16 | FBLEND | 勾兑 | char(1) | 1 | ✓ |  |
| 17 | FSETTLENO | 结算号 | nvarchar(80) | 80 | ✓ |  |
| 18 | FINNERACCOUNTID | 内部账户 | int | - | ✓ |  |
| 19 | FENDORSETYPE | 背书类型 | varchar(20) | 20 | ✓ |  |
| 20 | FRELATEDBILLID | 关联单据内码 | int | - | ✓ |  |
| 21 | FREALRECAMOUNTLOC | 实收金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 22 | FINTERESTAMOUNTLOC | 利息本位币 | decimal(23,10) | 23 | ✓ |  |
| 23 | FEXPENSESAMOUNTLOC | 费用本位币 | decimal(23,10) | 23 | ✓ |  |
| 24 | FPARAMOUNTLOC | 票面金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 25 | FENDORSEAMOUNTLOC | 背书金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 26 | FENDORSERETAMOUNTLOC | 背书退回金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 27 | FRETURNBILLAMOUNTLOC | 退票金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 28 | FDISINTERESTAMOUNTLOC | 贴现息本位币 | decimal(23,10) | 23 | ✓ |  |
| 29 | FEXPLANATION | 摘要 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_BILLRECSETTLEENTRY.FID` → `T_CN_BILLRECSETTLE.FID` （Reference_57）

### 187. `T_CN_BLENDDATAENTRY` — T_CN_BLENDDATAENTRY（银行对账勾对记录表体）

- 字段 **12** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_BLENDDATA.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSRCBILLFORM | 勾对单据标识 | varchar(36) | 36 | ✓ |  |
| 4 | FSRCBILLTYPEID | 勾对单据类型 | varchar(36) | 36 | ✓ |  |
| 5 | FSRCBILLNO | 勾对单据编号 | nvarchar(80) | 80 | ✓ |  |
| 6 | FSRCENTRYID | 勾对单据分录内码 | int | - | ✓ |  |
| 7 | FSRCSEQ | 勾对单据分录序号 | int | - | ✓ |  |
| 8 | FSEQ | 行号 | int | - | ✓ |  |
| 9 | FSRCDATE | 交易日期 | datetime | - |  |  |
| 10 | FSRCDEBITAMOUNT | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FSRCCREDITAMOUNT | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FBLENDKEY | 勾对字段标识 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_BLENDDATAENTRY.FID` → `T_CN_BLENDDATA.FID` （Reference_38）

### 188. `T_CN_CANCELAPPLY_L` — T_CN_CANCELAPPLY_L(银行账户销户单多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 销户申请单内码 | int | - | ✓ | PK; FK→T_CN_CANCELAPPLY.FID |
| 3 | FNAME | 账户名称 | nvarchar(255) | 255 |  |  |
| 4 | FOPENADDRESSREC | 银行地址 | nvarchar(255) | 255 |  |  |
| 5 | FLOCALEID | 语言内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_CANCELAPPLY_L.FID` → `T_CN_CANCELAPPLY.FID` （销户申请单关系）

### 189. `T_CN_CASHACCOUNT_L` — T_CN_CASHACCOUNT_L（现金账号多语言表）

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 现金账号内码 | int | - | ✓ | PK; FK→T_CN_CASHACCOUNT.FID |
| 3 | FNAME | 账户名称 | nvarchar(255) | 255 | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 5 | FLOCALEID | 语言标识 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_CASHACCOUNT_L.FID` → `T_CN_CASHACCOUNT.FID` （多语言关系）

### 190. `T_CN_CASHBALANCEENTY` — T_CN_CASHBALANCEENTY（现金余额表表体）

- 字段 **13** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_CASHBALANCE.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 5 | FAMOUNT | 余额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FDC | 余额方向 | smallint | - | ✓ |  |
| 7 | FYEARDEBITAMOUNT | 本年收入累计 | decimal(23,10) | 23 | ✓ |  |
| 8 | FYEARCREDITAMOUNT | 本年支出累计 | decimal(23,10) | 23 | ✓ |  |
| 9 | FMAINBOOKCURID | 本位币 | int | - | ✓ |  |
| 10 | FYEARDEBITAMOUNTLOC | 企业方本年收入累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 11 | FYEARCREDITAMOUNTLOC | 企业方本年支出累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 12 | FAMOUNTLOC | 企业方余额本位币 | decimal(23,10) | 23 | ✓ |  |
| 13 | FCASHACCOUNT | 现金账号 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_CASHBALANCEENTY.FID` → `T_CN_CASHBALANCE.FID` （Reference_19）

### 191. `T_CN_CASHBALINITENTRY` — T_CN_CASHBALINITENTRY（现金期初表体）

- 字段 **13** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_CASHBALINIT.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 5 | FCASHACCOUNT | 现金账号 | int | - | ✓ |  |
| 6 | FYEARDEBITAMOUNT | 本年收入累计 | decimal(23,10) | 23 | ✓ |  |
| 7 | FYEARCREDITAMOUNT | 本年支出累计 | decimal(23,10) | 23 | ✓ |  |
| 8 | FAMOUNT | 期初余额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FDC | 余额方向 | smallint | - | ✓ |  |
| 10 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 11 | FYEARDEBITAMOUNTLOC | 本年收入累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 12 | FYEARCREDITAMOUNTLOC | 本年支出累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 13 | FAMOUNTLOC | 期初余额本位币 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_CASHBALINITENTRY.FID` → `T_CN_CASHBALINIT.FID` （Reference_8）

### 192. `T_CN_CASHCHECKENTRY` — T_CN_CASHCHECKENTRY（现金盘点表表体）

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_CASHCHECK.FID |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FPARENTRYID | 面值 | int | - | ✓ |  |
| 5 | FPARAMOUNT | 面值金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FCOUNT | 张数 | int | - | ✓ |  |
| 7 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_CASHCHECKENTRY.FID` → `T_CN_CASHCHECK.FID` （Reference_13）

### 193. `T_CN_CASHFEXCHANGBILLENTRY` — T_CN_CASHFEXCHANGBILLENTRY(现金购汇单表体)

- 字段 **18** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_CASHFEXCHANGBILL.FID |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 5 | FOUTCASHACCTID | 转出现金账号 | int | - | ✓ |  |
| 6 | FINCASHACCTID | 转入现金账号 | int | - | ✓ |  |
| 7 | FINCURRENCYID | 转入币别 | int | - | ✓ |  |
| 8 | FOUTCURRENCYID | 转出币别 | int | - | ✓ |  |
| 9 | FINAMOUNT | 转入金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FOUTAMOUNT | 转出金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FINAMOUNTLOC | 转入金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 12 | FOUTAMOUNTLOC | 转出金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 13 | FINEXCHANGETYPE | 转入汇率 | decimal(23,10) | 23 | ✓ |  |
| 14 | FOUTEXCHANGETYPE | 转出汇率 | decimal(23,10) | 23 | ✓ |  |
| 15 | FCOMMENT | 摘要 | nvarchar(255) | 255 | ✓ |  |
| 16 | FSETTLENO | 结算号 | nvarchar(80) | 80 | ✓ |  |
| 17 | FISPOST | 是否登帐 | char(1) | 1 | ✓ |  |
| 18 | FPOSTDATE | 登帐日期 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_CASHFEXCHANGBILLENTRY.FID` → `T_CN_CASHFEXCHANGBILL.FID` （现金购汇表头表体关系）

### 194. `T_CN_CASHTOACCOUNTENTRY` — T_CN_CASHTOACCOUNTENTRY(现金账号对应科目表体)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_BANKTOACCOUNT.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FCASHACCTTBOOKID | 账簿 | int | - | ✓ |  |
| 5 | FCASHACCTID | 科目 | int | - | ✓ |  |
| 6 | FCASHCURRENCYID | 币别 | int | - | ✓ |  |
| 7 | FCASHACCOUNTID | 银行账号 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_CASHTOACCOUNTENTRY.FID` → `T_CN_BANKTOACCOUNT.FID` （FK_CN_CASHTOREQENTRY）

### 195. `T_CN_CASHTRANSBILLENTRY` — T_CN_CASHTRANSBILLENTRY(现金转账单表体)

- 字段 **12** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - |  | PK; FK→T_CN_CASHTRANSBILL.FID |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 5 | FOUTCASHACCTID | 转出现金账号 | int | - | ✓ |  |
| 6 | FINCASHACCTID | 转入现金账号 | int | - | ✓ |  |
| 7 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FAMOUNTLOC | 金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 9 | FSETTLENO | 结算号 | nvarchar(80) | 80 | ✓ |  |
| 10 | FEXPLANATION | 摘要 | nvarchar(255) | 255 | ✓ |  |
| 11 | FISPOST | 是否登帐 | char(1) | 1 | ✓ |  |
| 12 | FPOSTDATE | 登帐日期 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_CASHTRANSBILLENTRY.FID` → `T_CN_CASHTRANSBILL.FID` （FK_CN_CASHTRANSBILLENTRY）

### 196. `T_CN_ENTRYACCOUNTENTRY` — T_CN_ENTRYACCOUNTENTRY(登帐设置表体)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_ENTRYACCOUNT.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FACCOUNTBOOKID | 账簿 | int | - | ✓ |  |
| 5 | FPAYORGID | 收付组织 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_ENTRYACCOUNTENTRY.FID` → `T_CN_ENTRYACCOUNT.FID` （FK_CN_ACCOUNTREQENTRY）

### 197. `T_CN_INITNOTREACHENTRY_L` — T_CN_INITNOTREACHENTRY_L（期初未达明细多语言）

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 方案内码 | int | - | ✓ | PK; FK→T_CN_INITNOTREACHENTRY.FENTRYID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FEXPLANATION | 摘要 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_INITNOTREACHENTRY_L.FENTRYID` → `T_CN_INITNOTREACHENTRY.FENTRYID` （Reference_32）

### 198. `T_CN_INNERACCOUNT_L` — T_CN_INNERACCOUNT_L（内部账户多语言表）

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 内部账户内码 | int | - | ✓ | PK; FK→T_CN_INNERACCOUNT.FID |
| 3 | FNAME | 账户名称 | nvarchar(255) | 255 | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 5 | FLOCALEID | 语言标识 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_INNERACCOUNT_L.FID` → `T_CN_INNERACCOUNT.FID` （多语言关系）

### 199. `T_CN_INNERACCTADJUSTENTRY` — T_CN_INNERACCTADJUSTENTRY（内部账户调整单明细）

- 字段 **27** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_INNERACCTADJUST.FID |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FSETTLETYPEID | 结算方式内码 | int | - | ✓ |  |
| 5 | FBANKID | 我方开户行 | int | - | ✓ |  |
| 6 | FBANKACCTID | 银行账号 | int | - | ✓ |  |
| 7 | FCASHACCTID | 现金账号 | int | - | ✓ |  |
| 8 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FAMOUNTLOC | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FSETTLENUMBER | 结算号 | nvarchar(100) | 100 | ✓ |  |
| 11 | FCOMMENT | 摘要 | nvarchar(255) | 255 | ✓ |  |
| 12 | FOPPBANKID | 对方开户行 | int | - | ✓ |  |
| 13 | FOPPBANKACCTID | 对方银行账号 | int | - | ✓ |  |
| 14 | FOPPCASHACCTID | 对方现金账号 | int | - | ✓ |  |
| 15 | FBLENDCREATEORG | 勾对开设组织 | char(1) | 1 | ✓ |  |
| 16 | FBLENDMAPPINGORG | 勾对对应组织 | char(1) | 1 | ✓ |  |
| 17 | FISCREATEPOST | 开设组织是否登账 | char(1) | 1 | ✓ |  |
| 18 | FCREATEPOSTDATE | 开设组织登账日期 | datetime | - | ✓ |  |
| 19 | FISMAPPINGPOST | 对应组织是否登账 | char(1) | 1 | ✓ |  |
| 20 | FMAPPINGPOSTDATE | 对应组织登账日期 | datetime | - | ✓ |  |
| 21 | FEBMSG | 银行中间件描述 | nvarchar(255) | 255 | ✓ |  |
| 22 | FBANKMSG | 银行状态描述 | nvarchar(2000) | 2000 | ✓ |  |
| 23 | FSUBMITSTATUS | 提交银行状态 | char(1) | 1 | ✓ |  |
| 24 | FBANKSTATUS | 银行处理状态 | char(1) | 1 | ✓ |  |
| 25 | FSubmitBankTime | 提交银行时间 | datetime | - |  |  |
| 26 | FSUBMITUSER | 提交撤销银行人 | int | - | ✓ |  |
| 27 | FBankCode | 银行状态码 | varchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_INNERACCTADJUSTENTRY.FID` → `T_CN_INNERACCTADJUST.FID` （Reference_116）

### 200. `T_CN_INNERACTINITENTRY` — T_CN_INNERACTINITENTRY（收付内部账户期初表体）

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_INNERACTINIT.FID |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FINNERACCOUNTID | 内部账户 | int | - | ✓ |  |
| 5 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 6 | FYEARDEBITAMOUNT | 本年收入累计 | decimal(23,10) | 23 |  |  |
| 7 | FYEARCREDITAMOUNT | 本年支出累计 | decimal(23,10) | 23 |  |  |
| 8 | FINITAMOUNT | 期初余额 | decimal(23,10) | 23 |  |  |
| 9 | FSOURCETYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 10 | FSRCBILLNO | 源单编号 | nvarchar(30) | 30 | ✓ |  |
| 11 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 12 | FYEARDEBITAMOUNTLOC | 本年收入累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 13 | FYEARCREDITAMOUNTLOC | 本年支出累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 14 | FINITAMOUNTLOC | 期初余额本位币 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_INNERACTINITENTRY.FID` → `T_CN_INNERACTINIT.FID` （收付内部账户期初表头表体对应关系）

### 201. `T_CN_INNERBillACCOUNT_L` — T_CN_INNERBillACCOUNT_L(内部票据账户多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 内部票据账户内码 | int | - | ✓ | PK; FK→T_CN_INNERBillACCOUNT.FID |
| 3 | FNAME | 票据账户名称 | nvarchar(255) | 255 | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 5 | FLOCALEID | 语言内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_INNERBillACCOUNT_L.FID` → `T_CN_INNERBillACCOUNT.FID` （内部票据账户关系）

### 202. `T_CN_JOURNALENTRY` — T_CN_JOURNALENTRY(手工日记账明细表)

- 字段 **19** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_CN_JOURNAL.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSETTLETYPEID | 结算方式内码 | int | - | ✓ |  |
| 5 | FDEBITAMOUNT | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FCREDITAMOUNT | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FDEBITAMOUNTLOC | 借方金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 8 | FCREDITAMOUNTLOC | 贷方金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 9 | FSETTLENO | 结算号 | nvarchar(80) | 80 | ✓ |  |
| 10 | FVOUCHERGROUPID | 凭证字 | int | - | ✓ |  |
| 11 | FVOUCHERGROUPNO | 凭证号 | nvarchar(50) | 50 | ✓ |  |
| 12 | FBANKACCOUNTID | 银行账号 | int | - | ✓ |  |
| 13 | FCASHACCOUNTID | 现金账号 | int | - | ✓ |  |
| 14 | FOPPOSITEACCOUNTID | 对方科目 | int | - | ✓ |  |
| 15 | FOPPOSITEBANKACCOUNT | 对方银行账号 | nvarchar(80) | 80 |  |  |
| 16 | FOPPOSITECCOUNTNAME | 对方账号名称 | nvarchar(80) | 80 |  |  |
| 17 | FOPPOSITEBANKNAME | 对方开户行 | nvarchar(80) | 80 |  |  |
| 18 | FCOMMENT | 摘要 | nvarchar(255) | 255 |  |  |
| 19 | FBLEND | 勾兑 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_JOURNALENTRY.FID` → `T_CN_JOURNAL.FID` （FK_CN_JOURNALENTRY）

### 203. `T_CN_OPENAPPLY_L` — T_CN_OPENAPPLY_L(开户申请单多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 开户申请单内码 | int | - | ✓ | PK; FK→T_CN_OPENAPPLY.FID |
| 3 | FACNTAREANAME | 账户地区名 | nvarchar(255) | 255 |  |  |
| 4 | FLOCALEID | 语言内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_OPENAPPLY_L.FID` → `T_CN_OPENAPPLY.FID` （开户申请单关系）

### 204. `T_CN_PARVALUEENTRY_L` — T_CN_PARVALUEENTRY_L（现金面值表体多语言）

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→T_CN_PARVALUEENTRY.FENTRYID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FPARVALUE | 票面 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_PARVALUEENTRY_L.FENTRYID` → `T_CN_PARVALUEENTRY.FENTRYID` （Reference_17）

### 205. `T_CN_PAYAPPLYENTRY_L` — T_CN_PAYAPPLYENTRY_L（付款申请单分录多语言）

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - |  | PK; FK→T_CN_PAYAPPLYENTRY.FENTRYID |
| 3 | FLOCALEID | 语言内码 | int | - |  |  |
| 4 | FEACHCCOUNTNAME | 对方账户名称 | nvarchar(255) | 255 |  |  |
| 5 | FEACHBANKNAME | 对方开户行 | nvarchar(255) | 255 |  |  |
| 6 | FCOMMENT | 备注 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_PAYAPPLYENTRY_L.FENTRYID` → `T_CN_PAYAPPLYENTRY.FENTRYID` （FK_CN_PAYAPPLYENTRY_L）

### 206. `T_CN_PAYAPPLYENTRY_LK` — T_CN_PAYAPPLYENTRY_LK (付款申请单 单据转换)

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | flinkid | 主键ID | int | - | ✓ |  |
| 2 | fstableid | 表名ID | int | - |  |  |
| 3 | fsbillid | 上游单据头的主键 | int | - | ✓ |  |
| 4 | fsid | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | fentryid | 付款申请单的明细表的主键 | int | - | ✓ | FK→T_CN_PAYAPPLYENTRY.FENTRYID |
| 6 | flnktrackerid | 状态图ID | nvarchar(100) | 100 |  |  |
| 7 | flnksstate | 状态 | nvarchar(200) | 200 |  |  |
| 8 | flnkamount | 转换金额 | decimal(23,10) | 23 |  |  |
| 9 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 10 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 11 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 12 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 13 | FAPPLYAMOUNTFOROLD | 源单携带的原始值 | decimal(23,10) | 23 | ✓ |  |
| 14 | FAPPLYAMOUNTFOR | 分配到源单的值 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_PAYAPPLYENTRY_LK.fentryid` → `T_CN_PAYAPPLYENTRY.FENTRYID` （单据转换关系）

### 207. `T_CN_RECPAYPURPOSE_L` — T_CN_RECPAYPURPOSE_L（收付款用途多语言）

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 用途内码 | int | - | ✓ | PK; FK→T_CN_RECPAYPURPOSE.FID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_RECPAYPURPOSE_L.FID` → `T_CN_RECPAYPURPOSE.FID` （Reference_75）

### 208. `T_CN_SPECIALBILLTYPE_L` — T_CN_SPECIALBILLTYPE_L（特殊单据类型多语言表）

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 单据类型内码 | int | - | ✓ | PK; FK→T_CN_SPECIALBILLTYPE.FID |
| 3 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 4 | FLOCALEID | 语言标识 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CN_SPECIALBILLTYPE_L.FID` → `T_CN_SPECIALBILLTYPE.FID` （Reference_113）

### 209. `T_FA_ACCEPTANCE_L` — T_FA_ACCEPTANCE_L(资产验收单多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 资产验收单内码 | int | - |  | PK; FK→T_FA_ACCEPTANCE.FID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FDESCRIPTION | 备注 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ACCEPTANCE_L.FID` → `T_FA_ACCEPTANCE.FID` （FK_FA_ACCEPTANCE_L）

### 210. `T_FA_ACCEPTASSET_L` — T_FA_ACCEPTASSET_L(验收单资产明细多语言表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 资产明细内码 | int | - | ✓ | PK; FK→T_FA_ACCEPTASSET.FENTRYID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FUSEAGE | 用途 | nvarchar(80) | 80 |  |  |
| 5 | FLOCALITY | 产地 | nvarchar(80) | 80 |  |  |
| 6 | FMANUFACTURER | 制造商 | nvarchar(80) | 80 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ACCEPTASSET_L.FENTRYID` → `T_FA_ACCEPTASSET.FENTRYID` （FK_FA_ACCEPTASSET_L）

### 211. `T_FA_ACCTPOLICYASSET` — T_FA_ACCTPOLICYASSET(会计政策资产政策)

- 字段 **16** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK |
| 2 | FACCTPOLICYID | 会计政策内码 | int | - | ✓ | FK→T_FA_ACCTPOLICY.FACCTPOLICYID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FASSETTYPEID | 资产类别 | int | - | ✓ |  |
| 5 | FLEGALDEPRYEARS | 法定折旧年限 | decimal(23,10) | 23 | ✓ |  |
| 6 | FENTDEPRYEARS | 企业折旧年限 | decimal(23,10) | 23 | ✓ |  |
| 7 | FRESIDUALTYPE | 残值类型 | char(1) | 1 | ✓ |  |
| 8 | FLEGALRESIDUALRATE | 法定残值率 | decimal(23,10) | 23 | ✓ |  |
| 9 | FENTRESIDUALRATE | 企业残值率 | decimal(23,10) | 23 | ✓ |  |
| 10 | FRESIDUALAMOUNT | 残值额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDEPRMETHOD | 折旧方法 | char(1) | 1 | ✓ |  |
| 12 | FDEPRPOLICYID | 折旧政策 | int | - | ✓ |  |
| 13 | FWORKLOADUNITID | 工作量单位 | int | - | ✓ |  |
| 14 | FENTDEPRWORKLOAD | 企业折旧工作量 | decimal(23,10) | 23 | ✓ |  |
| 15 | FLEGALDEPRWORKLOAD | 法定折旧工作量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FONETIMEDEPR | 一次性折旧额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ACCTPOLICYASSET.FACCTPOLICYID` → `T_FA_ACCTPOLICY.FACCTPOLICYID` （Reference_22）

### 212. `T_FA_ACCTPOLICYORG` — T_FA_ACCTPOLICYORG(会计政策适用核算组织)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK |
| 2 | FACCTPOLICYID | 会计政策内码 | int | - | ✓ | FK→T_FA_ACCTPOLICY.FACCTPOLICYID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FISDEFAULT | 是否默认 | char(1) | 1 | ✓ |  |
| 5 | FACCTSYSTEMID | 会计核算体系 | int | - | ✓ |  |
| 6 | FACCTORGID | 适用核算组织 | int | - | ✓ |  |
| 7 | FACCTBOOK | 适用账簿 | nvarchar(255) | 255 | ✓ |  |
| 8 | FISAUDIT | 是否审核 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ACCTPOLICYORG.FACCTPOLICYID` → `T_FA_ACCTPOLICY.FACCTPOLICYID` （Reference_23）

### 213. `T_FA_ACCTPOLICY_L` — T_FA_ACCTPOLICY_L(会计政策多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FACCTPOLICYID | 会计政策内码 | int | - | ✓ | FK→T_FA_ACCTPOLICY.FACCTPOLICYID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ACCTPOLICY_L.FACCTPOLICYID` → `T_FA_ACCTPOLICY.FACCTPOLICYID` （Reference_24）

### 214. `T_FA_ALLOCATION` — T_FA_ALLOCATION(使用与分配)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FAlterID | 卡片变动ID | int | - | ✓ | FK→T_FA_CARD.FID |
| 3 | FAssetNO | 实物资产编码 | varchar(80) | 80 | ✓ |  |
| 4 | FUseDeptID | 使用部门 | int | - | ✓ |  |
| 5 | FUserID | 使用人 | int | - | ✓ |  |
| 6 | FAllocRatio | 分配比例 | decimal(23,10) | 23 | ✓ |  |
| 7 | FCostItemID | 成本项目 | int | - | ✓ |  |
| 8 | FBeginDate | 开始日期 | datetime | - |  |  |
| 9 | FEndDate | 结束日期 | datetime | - |  |  |
| 10 | FSEQ | 序号 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ALLOCATION.FAlterID` → `T_FA_CARD.FID` （Reference_8）

### 215. `T_FA_ALTERMODEGROUP_L` — T_FA_ALTERMODEGROUP_L(变动方式类型多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 分组内码 | int | - | ✓ | PK; FK→T_FA_ALTERMODEGROUP.FID |
| 2 | FPKID | 内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 多语言id | int | - | ✓ |  |
| 4 | FNAME | 分组名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 备注 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ALTERMODEGROUP_L.FID` → `T_FA_ALTERMODEGROUP.FID` （ALTERMODEGROUP_L）

### 216. `T_FA_ALTERMODE_L` — T_FA_ALTERMODE_L(变动方式多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 变动方式内码 | int | - | ✓ | PK; FK→T_FA_ALTERMODE.FID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ALTERMODE_L.FID` → `T_FA_ALTERMODE.FID` （REF_ALTERMODE_L）

### 217. `T_FA_ASSETTYPEGROUP_L` — T_FA_ASSETTYPEGROUP_L(资产类别分组多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 资产类别分组内码 | int | - | ✓ | PK; FK→T_FA_ASSETTYPEGROUP.FID |
| 3 | FNAME | 资产类别分组名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ASSETTYPEGROUP_L.FID` → `T_FA_ASSETTYPEGROUP.FID` （FK_FA_ASSETTYPEGROUP_L）

### 218. `T_FA_ASSETTYPE_L` — T_FA_ASSETTYPE_L(资产类别多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 资产类别内码 | int | - | ✓ | PK; FK→T_FA_ASSETTYPE.FID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 资产类别名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ASSETTYPE_L.FID` → `T_FA_ASSETTYPE.FID` （FK_FA_ASSETTYPE_L）

### 219. `T_FA_BORROWDETAIL` — T_FA_BORROWDETAIL(资产借用单表体明细)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 明细内码 | int | - | ✓ |  |
| 2 | FENTRYID | 资产借用单分录内码 | int | - | ✓ | PK; FK→T_FA_BORROWENTRY.FENTRYID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FALLOID | 使用分配视图内码 | int | - | ✓ |  |
| 5 | FOLDPOSITIONID | 原资产位置 | int | - | ✓ |  |
| 6 | FNEWPOSITIONID | 现存放位置 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_BORROWDETAIL.FENTRYID` → `T_FA_BORROWENTRY.FENTRYID` （Reference_68）

### 220. `T_FA_BORROWENTRY_L` — T_FA_BORROWENTRY_L(资产借用单表体多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - |  | PK; FK→T_FA_BORROWENTRY.FENTRYID |
| 3 | FBORROWREASON | 借用原因 | nvarchar(255) | 255 |  |  |
| 4 | FLOCALEID | 语言内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_BORROWENTRY_L.FENTRYID` → `T_FA_BORROWENTRY.FENTRYID` （Reference_67）

### 221. `T_FA_CARDDETAIL_L` — T_FA_CARDDETAIL_L（实物信息多语言）

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 实物信息内码 | int | - | ✓ | PK; FK→T_FA_CARDDETAIL.FID |
| 3 | FLocaleID | 多语言内码 | int | - | ✓ |  |
| 4 | FLocality | 产地 | nvarchar(80) | 80 |  |  |
| 5 | FManufacturer | 制造商 | nvarchar(80) | 80 |  |  |
| 6 | FRemark | 备注 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_CARDDETAIL_L.FID` → `T_FA_CARDDETAIL.FID` （Reference_2）

### 222. `T_FA_CARD_L` — T_FA_CARD_L(卡片主多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FAlterID | 卡片变动内码 | int | - | ✓ | FK→T_FA_CARD.FAlterID |
| 3 | FLocaleID | 多语言内码 | int | - | ✓ |  |
| 4 | FName | 卡片名称 | nvarchar(100) | 100 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_CARD_L.FAlterID` → `T_FA_CARD.FAlterID` （Reference_1）

### 223. `T_FA_CHANGE_L` — T_FA_CHANGE_L(资产变更单多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 变更单内码 | int | - | ✓ | PK; FK→T_FA_CHANGE.FID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FALTERREASON | 变更原因 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_CHANGE_L.FID` → `T_FA_CHANGE.FID` （REF_Change_Change_L）

### 224. `T_FA_COUNTINGREPORT_L` — T_FA_COUNTINGREPORT_L(资产盘点表多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 资产盘点表内码 | int | - | ✓ | PK; FK→T_FA_COUNTINGREPORT.FID |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_COUNTINGREPORT_L.FID` → `T_FA_COUNTINGREPORT.FID` （FK_FA_COUNTINGREPORT_L）

### 225. `T_FA_COUNTINGRPTENTRY_L` — T_FA_COUNTINGRPTENTRY_L(资产盘点表表体多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 资产盘点表内码 | int | - | ✓ | PK; FK→T_FA_COUNTINGRPTENTRY.FEntryId |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FAssetName | 资产名称 | nvarchar(255) | 255 |  |  |
| 5 | FEntryDescription | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_COUNTINGRPTENTRY_L.FENTRYID` → `T_FA_COUNTINGRPTENTRY.FEntryId` （FK_FA_COUNTINGRPTENTRY_L）

### 226. `T_FA_COUNTINGSHEETENTRY_L` — T_FA_COUNTINGSHEETENTRY_L(盘盈盘亏单表体多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 盘盈盘亏单内码 | int | - | ✓ | PK; FK→T_FA_COUNTINGSHEETENTRY.FEntryId |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FAssetName | 资产名称 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_COUNTINGSHEETENTRY_L.FENTRYID` → `T_FA_COUNTINGSHEETENTRY.FEntryId` （FK_FA_COUNTINGSHEET_L）

### 227. `T_FA_ChangeAlloc` — T_FA_ChangeAlloc(资产变更单_使用分配)

- 字段 **12** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 变更单内码 | int | - | ✓ | PK; FK→T_FA_CHANGE.FID |
| 2 | FEntryID | 内码 | int | - | ✓ |  |
| 3 | FPREALLOCASSETNO | 资产编码 | nvarchar(80) | 80 | ✓ |  |
| 4 | FALLOCUSEDEPTID | 使用部门(变更后) | int | - |  |  |
| 5 | FALLOCUSERID | 使用人(变更后) | int | - |  |  |
| 6 | FALLOCRATIO | 分配数量(变更后) | decimal(23,10) | 23 |  |  |
| 7 | FALLOCCOSTITEMID | 费用项目(变更后) | int | - |  |  |
| 8 | FALLOCATEROWID | 变更前分录行Id | int | - |  |  |
| 9 | FSEQ | 序号 | int | - |  |  |
| 10 | FALLOCBEGINDATE | 开始日期 | dateTime | - |  |  |
| 11 | FALLOCENDDATE | 结束日期 | datetime | - |  |  |
| 12 | FCARDENTRYID | 分录外键 | bigint | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ChangeAlloc.FID` → `T_FA_CHANGE.FID` （Reference_63）

### 228. `T_FA_ChangeDevPre_L` — T_FA_ChangeDevPre_L(资产变更单变更前_附属设备多语言)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FEntryID | 附属设备内码 | int | - | ✓ | FK→T_FA_ChangeDevPre.FEntryID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FPREDEVICENAME | 设备名称(变更前) | nvarchar(100) | 100 |  |  |
| 5 | FDEVICENAME | 设备名称(变更后) | nvarchar(100) | 100 |  |  |
| 6 | FPREDEVICEUSESTATE | 使用情况 | nvarchar(255) | 255 |  |  |
| 7 | FPREDEVICEALTERREASON | 变动原因 | nvarchar(255) | 255 |  |  |
| 8 | FPREDEVICEREMARK | 备注 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ChangeDevPre_L.FEntryID` → `T_FA_ChangeDevPre.FEntryID` （Reference_73）

### 229. `T_FA_ChangeDev_L` — T_FA_ChangeDev_L(资产变更单_附属设备多语言)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FEntryID | 附属设备内码 | int | - | ✓ | FK→T_FA_ChangeDev.FEntryID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FPREDEVICENAME | 设备名称(变更前) | nvarchar(100) | 100 |  |  |
| 5 | FDEVICENAME | 设备名称(变更后) | nvarchar(100) | 100 |  |  |
| 6 | FDEVICEUSESTATE | 使用情况 | nvarchar(255) | 255 |  |  |
| 7 | FDEVICEALTERREASON | 变动原因 | nvarchar(255) | 255 |  |  |
| 8 | FDEVICEREMARK | 备注 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ChangeDev_L.FEntryID` → `T_FA_ChangeDev.FEntryID` （Reference_64）

### 230. `T_FA_ChangeFin` — T_FA_ChangeFin(资产变更单_财务信息)

- 字段 **37** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 变更单内码 | int | - | ✓ | PK; FK→T_FA_CHANGE.FID |
| 2 | FEntryID | 内码 | int | - | ✓ |  |
| 3 | FPREACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 4 | FPREORGVAL | 资产原值(变更前) | decimal(23,10) | 23 |  |  |
| 5 | FORGVAL | 资产原值(变更后) | decimal(23,10) | 23 |  |  |
| 6 | FPREACCUMDEVALUE | 累计减值准备(变更前) | decimal(23,10) | 23 |  |  |
| 7 | FACCUMDEVALUE | 累计减值准备(变更后) | decimal(23,10) | 23 |  |  |
| 8 | FPRERESIDUALVALUE | 预计残值(变更前) | decimal(23,10) | 23 |  |  |
| 9 | FRESIDUALVALUE | 预计残值(变更后) | decimal(23,10) | 23 |  |  |
| 10 | FPREDEPRMETHOD | 折旧方法(变更前) | char(1) | 1 |  |  |
| 11 | FDEPRMETHOD | 折旧方法(变更后) | char(1) | 1 |  |  |
| 12 | FPRELIFEPERIODS | 预计使用期间数(变更前) | int | - |  |  |
| 13 | FLIFEPERIODS | 预计使用期间数(变更后) | int | - |  |  |
| 14 | FFINROWID | 变更卡片分录行Id | int | - |  |  |
| 15 | FSEQ | 序号 | int | - |  |  |
| 16 | FYEAR | 年(保存时) | int | - |  |  |
| 17 | FPERIOD | 期(保存时) | int | - |  |  |
| 18 | FOrvDiff | 原值变更差额 | decimal(23,10) | 23 |  |  |
| 19 | FAccumdevalueDiff | 减值准备变更差额 | decimal(23,10) | 23 |  |  |
| 20 | FCURRENCYID | 币别(控制精度) | int | - |  |  |
| 21 | FPREACCUMDEPR | 累计折旧(变更前) | decimal(23,10) | 23 | ✓ |  |
| 22 | FACCUMDEPR | 累计折旧(变更后) | decimal(23,10) | 23 | ✓ |  |
| 23 | FCARDENTRYID | 分录外键 | bigint | - | ✓ |  |
| 24 | FPREPRDWORKLOAD | 预计工作量(变更前) | decimal(23,10) | 23 | ✓ |  |
| 25 | FPRDWORKLOAD | 预计工作量(变更后) | decimal(23,10) | 23 | ✓ |  |
| 26 | FPREUSEDWORKLOAD | 已使用工作量(变更前) | decimal(23,10) | 23 | ✓ |  |
| 27 | FUSEDWORKLOAD | 已使用工作量(变更后) | decimal(23,10) | 23 | ✓ |  |
| 28 | FPREWORKLOADUNITID | 工作量单位(变更前) | int | - | ✓ |  |
| 29 | FWORKLOADUNITID | 工作量单位(变更后) | int | - | ✓ |  |
| 30 | FPREINPUTTAX | 进项税额(变更前) | decimal(23,10) | 23 | ✓ |  |
| 31 | FINPUTTAX | 进项税额(变更后) | decimal(23,10) | 23 | ✓ |  |
| 32 | FPREEXPENSEVALUE | 费用金额(变更前) | decimal(23,10) | 23 | ✓ |  |
| 33 | FEXPENSEVALUE | 费用金额(变更后) | decimal(23,10) | 23 | ✓ |  |
| 34 | FPREEXPENSETAX | 费用税额(变更前) | decimal(23,10) | 23 | ✓ |  |
| 35 | FEXPENSETAX | 费用税额(变更后) | decimal(23,10) | 23 | ✓ |  |
| 36 | FPREORIGINALCOST | 未税成本(变更前) | decimal(23,10) | 23 | ✓ |  |
| 37 | FORIGINALCOST | 未税成本(变更后) | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ChangeFin.FID` → `T_FA_CHANGE.FID` （Reference_59）

### 231. `T_FA_ChangeObj` — T_FA_ChangeObj(资产变更单_实物信息)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 资产变更单内码 | int | - | ✓ | PK; FK→T_FA_CHANGE.FID |
| 2 | FEntryID | 内码 | int | - | ✓ |  |
| 3 | FPREASSETNO | 资产编码 | varchar(80) | 80 | ✓ |  |
| 4 | FPREPOSITIONID | 资产位置(变动前) | int | - |  |  |
| 5 | FPOSITIONID | 资产位置(变动后) | int | - |  |  |
| 6 | FOBJECTROWID | 变更前分录行Id | int | - |  |  |
| 7 | FSEQ | 序号 | int | - |  |  |
| 8 | FPRESPECIFICATION | 规格型号(变动前) | NVARCHAR(200) | 200 |  |  |
| 9 | FSPECIFICATION | 规格型号(变动后) | NVARCHAR(200) | 200 |  |  |
| 10 | FCARDENTRYID | 分录外键 | bigint | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ChangeObj.FID` → `T_FA_CHANGE.FID` （Reference_61）

### 232. `T_FA_ChangePreAlloc` — T_FA_ChangePreAlloc(资产变更单_使用分配)

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 变更单内码 | int | - | ✓ | PK; FK→T_FA_CHANGE.FID |
| 2 | FEntryID | 内码 | int | - | ✓ |  |
| 3 | FSEQ | 序号 | int | - |  |  |
| 4 | FPREALLOCASSETNO | 资产编码 | nvarchar(80) | 80 | ✓ |  |
| 5 | FPREALLOCUSEDEPTID | 使用部门(变更前) | int | - |  |  |
| 6 | FPREALLOCUSERID | 使用人(变更前) | int | - |  |  |
| 7 | FPREALLOCRATIO | 分配数量(变更前) | decimal(23,10) | 23 |  |  |
| 8 | FPREALLOCCOSTITEMID | 费用项目(变更前) | int | - |  |  |
| 9 | FPREALLOCBEGINDATE | 开始日期 | datetime | - |  |  |
| 10 | FPREALLOCENDDATE | 结束日期 | datetime | - |  |  |
| 11 | FCARDENTRYID | 分录外键 | bigint | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_ChangePreAlloc.FID` → `T_FA_CHANGE.FID` （Reference_74）

### 233. `T_FA_DELIVERYASSET_L` — T_FA_DELIVERYASSET_L(资产调出单资产明细多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 资产明细分录内码 | int | - | ✓ | PK; FK→T_FA_DELIVERYASSET.FENTRYID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FASSETNAME | 资产名称 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_DELIVERYASSET_L.FENTRYID` → `T_FA_DELIVERYASSET.FENTRYID` （Reference_65）

### 234. `T_FA_DELIVERYDETAIL` — T_FA_DELIVERYDETAIL(资产调出单资产实物分录表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 资产实物分录内码 | int | - | ✓ |  |
| 2 | FENTRYID | 资产分录内码 | int | - | ✓ | PK; FK→T_FA_DELIVERYASSET.FENTRYID |
| 3 | FMATTERID | 实物视图内码 | int | - | ✓ |  |
| 4 | FQUANTITY | 数量 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_DELIVERYDETAIL.FENTRYID` → `T_FA_DELIVERYASSET.FENTRYID` （FK_FA_DELIVERYDETAIL）

### 235. `T_FA_DELIVERYDEVICE` — T_FA_DELIVERYDEVICE(调出单资产附属设备分录表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 资产附属设备分录内码 | int | - | ✓ |  |
| 2 | FENTRYID | 调出单资产分录内码 | int | - | ✓ | PK; FK→T_FA_DELIVERYASSET.FENTRYID |
| 3 | FDEVICEID | 附属设备视图内码 | int | - | ✓ |  |
| 4 | FACCTPOLICYID | 会计政策 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_DELIVERYDEVICE.FENTRYID` → `T_FA_DELIVERYASSET.FENTRYID` （FK_FA_DELIVERYDEVICE）

### 236. `T_FA_DELIVERYFIN` — T_FA_DELIVERYFIN(调出单资产财务分录表)

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 资产财务分录内码 | int | - | ✓ |  |
| 2 | FENTRYID | 资产分录内码 | int | - | ✓ | PK; FK→T_FA_DELIVERYASSET.FENTRYID |
| 3 | FFINID | 财务视图内码 | int | - | ✓ |  |
| 4 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 5 | FIMPORGVAL | 调出调入原值 | decimal(23,10) | 23 | ✓ |  |
| 6 | FIMPACCUMDEPR | 调出调入累计折旧 | decimal(23,10) | 23 | ✓ |  |
| 7 | FIMPPRICE | 调入价格 | decimal(23,10) | 23 | ✓ |  |
| 8 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 9 | FEXPNetBookvalue | 调出净值 | decimal(23,10) | 23 | ✓ |  |
| 10 | FEXPResidualvalue | 调出残值 | decimal(23,10) | 23 | ✓ |  |
| 11 | FEXPAccumDevalue | 调出减值准备 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_DELIVERYFIN.FENTRYID` → `T_FA_DELIVERYASSET.FENTRYID` （FK_FA_DELIVERYFIN）

### 237. `T_FA_DELIVERY_L` — T_FA_DELIVERY_L(资产调出单多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 资产调出单内码 | int | - | ✓ | PK; FK→T_FA_DELIVERY.FID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FTRANSREASON | 调拨原因 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_DELIVERY_L.FID` → `T_FA_DELIVERY.FID` （FK_FA_DELIVERY_L）

### 238. `T_FA_DEPRADJUSTDETAIL` — T_FA_DEPRADJUSTDETAIL(折旧调整明细分配表)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 子分录内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - |  | PK; FK→T_FA_DEPRADJUSTENTRY.FENTRYID |
| 3 | FUseDeptID | 使用部门 | int | - |  |  |
| 4 | FUserID | 使用人 | int | - |  |  |
| 5 | FAllocRatio | 分配比例 | decimal(23,10) | 23 |  |  |
| 6 | FAllocValue | 分配折旧额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FCostItemID | 费用项目 | int | - |  |  |
| 8 | FASSETNO | 资产编码 | varchar(80) | 80 |  |  |
| 9 | FQUANTITY | 实物数量 | decimal(23,10) | 23 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_DEPRADJUSTDETAIL.FENTRYID` → `T_FA_DEPRADJUSTENTRY.FENTRYID` （Reference_71）

### 239. `T_FA_DEPRADJUSTENTRY_L` — T_FA_DEPRADJUSTENTRY_L(折旧调整明细多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | PKID | int | - | ✓ |  |
| 2 | FLOCALEID | 多语言内码 | int | - |  |  |
| 3 | FENTRYID | 明细表内码 | int | - |  | PK; FK→T_FA_DEPRADJUSTENTRY.FENTRYID |
| 4 | FFORMULACONTENT | 折旧公式 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_DEPRADJUSTENTRY_L.FENTRYID` → `T_FA_DEPRADJUSTENTRY.FENTRYID` （Reference_72）

### 240. `T_FA_DEPRMETHODENTRY_L` — T_FA_DEPRMETHODENTRY_L(折旧方法明细多语言表)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - |  | PK; FK→T_FA_DEPRMETHODENTRY.FENTRYID |
| 3 | FFORMULATYPE | 公式类型 | nvarchar(100) | 100 |  |  |
| 4 | FFORMULACONTENT | 公式内容 | ntext | - |  |  |
| 5 | FISActive | 公式分类 | nvarchar(100) | 100 |  |  |
| 6 | FISLASTTWOYEAR | 备注 | nvarchar(100) | 100 |  |  |
| 7 | FLOCALEID | 语言内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_DEPRMETHODENTRY_L.FENTRYID` → `T_FA_DEPRMETHODENTRY.FENTRYID` （FK_DEPRMETHODENTRY_L）

### 241. `T_FA_DEPRMETHODITEM_L` — T_FA_DEPRMETHODITEM_L(折旧方法元素多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 元素内码 | int | - |  | PK; FK→T_FA_DEPRMETHODITEM.FID |
| 3 | FLOCALEID | 语种内码 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_DEPRMETHODITEM_L.FID` → `T_FA_DEPRMETHODITEM.FID` （FL_FA_DEPRMETHODITEM_L）

### 242. `T_FA_DEPRMETHOD_L` — T_FA_DEPRMETHOD_L(折旧方法多语言表)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 折旧方法内码 | int | - |  | PK; FK→T_FA_DEPRMETHOD.FID |
| 3 | FLOCALEID | 语种内码 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 |  |  |
| 5 | FDESCRIPTION | 描述 | ntext | - |  |  |
| 6 | FRATEFORMULADESC | 折旧率公式内容描述 | ntext | - |  |  |
| 7 | FNUMFORMULADESC | 折旧额公式内容描述 | ntext | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_DEPRMETHOD_L.FID` → `T_FA_DEPRMETHOD.FID` （FK_FA_DEPRMETHOD_L）

### 243. `T_FA_DEPRPOLICY_L` — T_FA_DEPRPOLICY_L(折旧政策多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FPOLICYID | 折旧政策内码 | int | - | ✓ | FK→T_FA_DEPRPOLICY.FPOLICYID |
| 3 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_DEPRPOLICY_L.FPOLICYID` → `T_FA_DEPRPOLICY.FPOLICYID` （Reference_3）

### 244. `T_FA_DEVICE_L` — T_FA_DEVICE_L(附属设备多语言)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 附属设备内码 | int | - | ✓ | PK; FK→T_FA_DEVICE.FID |
| 3 | FLocaleID | 多语言内码 | int | - | ✓ |  |
| 4 | FName | 设备名称 | nvarchar(100) | 100 |  |  |
| 5 | FRemark | 备注 | nvarchar(255) | 255 |  |  |
| 6 | FAlterReason | 变化原因 | nvarchar(255) | 255 |  |  |
| 7 | FUseState | 使用情况 | nvarchar(80) | 80 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_DEVICE_L.FID` → `T_FA_DEVICE.FID` （Reference_3）

### 245. `T_FA_DISENTRY2DETAIL` — T_FA_DISENTRY2DETAIL(资产处置单分录子表-实物)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 子分录内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - |  | PK; FK→T_FA_DISPOSALENTRY.FENTRYID |
| 3 | FENTITYID | 实物信息内码 | int | - |  |  |
| 4 | FQTY | 数量 | decimal(23,10) | 23 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_DISENTRY2DETAIL.FENTRYID` → `T_FA_DISPOSALENTRY.FENTRYID` （FK_IDSENTRYDETAIL2）

### 246. `T_FA_DISENTRYDETAIL` — T_FA_DISENTRYDETAIL(资产处置单分录子表)

- 字段 **29** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 子分录内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - |  | PK; FK→T_FA_DISPOSALENTRY.FENTRYID |
| 3 | FFINACEID | 财务信息内码 | int | - |  |  |
| 4 | FORIGINALAMOUNT | 处置原值 | decimal(23,10) | 23 | ✓ |  |
| 5 | FACCUMDEPR | 处置累计折旧 | decimal(23,10) | 23 | ✓ |  |
| 6 | FRESIDUALVALUE | 处置残值 | decimal(23,10) | 23 | ✓ |  |
| 7 | FACCUMDEVALUE | 处置减值准备 | decimal(23,10) | 23 | ✓ |  |
| 8 | FPOLICYID | 会计政策内码 | int | - |  |  |
| 9 | FYEAR | 会计年度 | int | - |  |  |
| 10 | FPERIOD | 会计期间 | int | - |  |  |
| 11 | FDISPOSEDEPR | 处置本期累计折旧 | decimal(23,10) | 23 |  |  |
| 12 | FMANUALDEPR | 手工调整折旧额 | decimal(23,10) | 23 |  |  |
| 13 | FDISDEPRRATE | 处置折旧率 | decimal(23,10) | 23 |  |  |
| 14 | FCLEARDEPRPOLICY | 折旧政策清理 | nvarchar(30) | 30 |  |  |
| 15 | FCURYEARDEPR | 本年折旧额 | decimal(23,10) | 23 |  |  |
| 16 | FCURRENCYID | 币别 | int | - |  |  |
| 17 | FBANACCUMDEPR | 写入余额表折旧调整 | decimal(23,10) | 23 |  |  |
| 18 | FCURYEARDEPRDEC | 本年累计折旧调减 | decimal(23,10) | 23 |  |  |
| 19 | FFINCLEANCOST | 清理费用 | decimal(23,10) | 23 | ✓ |  |
| 20 | FFINDISPCURR | 清理费用币别 | int | - | ✓ |  |
| 21 | FFINDISPCURRTYPE | 清理费用汇率类型 | int | - | ✓ |  |
| 22 | FFINDISPEXCHRATE | 清理费用汇率 | decimal(23,10) | 23 | ✓ |  |
| 23 | FFINLOCCLEANCOST | 清理费用本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FFINRESIDUALINCOME | 残值收入 | decimal(23,10) | 23 | ✓ |  |
| 25 | FFINRESINCCURR | 残值收入币别 | int | - | ✓ |  |
| 26 | FFINRESINCCURRTYPE | 残值收入汇率类型 | int | - | ✓ |  |
| 27 | FFINRESINCEXCHRATE | 残值收入汇率 | decimal(23,10) | 23 | ✓ |  |
| 28 | FFINLOCRESINCOME | 残值收入本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 29 | FNETVALUE | 处置净值 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_DISENTRYDETAIL.FENTRYID` → `T_FA_DISPOSALENTRY.FENTRYID` （FK_FA_DISENTRYDETAIL）

### 247. `T_FA_DISPOSAL_L` — T_FA_DISPOSAL_L(资产处置单多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 资产处置单内码 | int | - |  | PK; FK→T_FA_DISPOSAL.FID |
| 3 | FDISPOSEREASON | 处置原因 | nvarchar(255) | 255 |  |  |
| 4 | FLOCALEID | 语言内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_DISPOSAL_L.FID` → `T_FA_DISPOSAL.FID` （FK_FA_DISPOSAL_L）

### 248. `T_FA_FINANCE` — T_FA_FINANCE(财务信息)

- 字段 **36** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFinanceID | 财务内码 | int | - | ✓ |  |
| 2 | FFinanceID2 | 财务内码2 | int | - | ✓ |  |
| 3 | FAlterID | 卡片变更ID | int | - | ✓ | FK→T_FA_CARD.FAlterID |
| 4 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 5 | FCurrencyID | 币别 | int | - | ✓ |  |
| 6 | FAcctDate | 入账日期 | datetime | - | ✓ |  |
| 7 | FExchRateTypeID | 汇率类型 | int | - | ✓ |  |
| 8 | FExchRate | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 9 | FOriginalCost | 未税成本 | decimal(23,10) | 23 | ✓ |  |
| 10 | FInputTax | 进项税额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FExpenseValue | 费用金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FExpenseTax | 费用税额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FAccumDepr | 累计折旧额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FResidualvalue | 预计残值 | decimal(23,10) | 23 | ✓ |  |
| 15 | FAccumDevalue | 累计减值准备 | decimal(23,10) | 23 | ✓ |  |
| 16 | FLifePeriods | 预计使用期间 | int | - | ✓ |  |
| 17 | FUsedPeriods | 累计使用期间 | int | - | ✓ |  |
| 18 | FDeprPeriods | 累计折旧期间 | int | - | ✓ |  |
| 19 | FDeprMethod | 折旧方法 | varchar(20) | 20 | ✓ |  |
| 20 | FIsModifyDeprFac | 是否采用动态折旧方法 | char(1) | 1 | ✓ |  |
| 21 | FYear | 变动年度 | int | - | ✓ |  |
| 22 | FPeriod | 变动期间 | int | - | ✓ |  |
| 23 | FOrgVal | 资产原值 | decimal(23,10) | 23 | ✓ |  |
| 24 | FPurchaseValue | 购进原值 | decimal(23,10) | 23 | ✓ |  |
| 25 | FPurchaseDepr | 购进累计折旧 | decimal(23,10) | 23 | ✓ |  |
| 26 | FCurYearDepr | 本年累计折旧 | decimal(23,10) | 23 | ✓ |  |
| 27 | FLastAltDate | 最后一次变动日期 | datetime | - |  |  |
| 28 | FIsDeprFactoryModify | 是否折旧要素变动 | char(1) | 1 | ✓ |  |
| 29 | FSEQ | 序号 | int | - |  |  |
| 30 | FISFROMRECEIPT | 是否由资产调入单生成 | char(1) | 1 | ✓ |  |
| 31 | FPredictWorkLoad | 预计工作总量 | decimal(23,10) | 23 | ✓ |  |
| 32 | FInitialTotalWorkLoad | 已使用工作量(初始) | decimal(23,10) | 23 | ✓ |  |
| 33 | FInitialDeprWorkLoad | 累计折旧工作量(初始) | decimal(23,10) | 23 | ✓ |  |
| 34 | FWorkLoadUnitId | 工作量单位 | int | - |  |  |
| 35 | FYearPeriod | 年期 | int | - |  |  |
| 36 | FPREDEPR | 入账上期折旧额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_FINANCE.FAlterID` → `T_FA_CARD.FAlterID` （Reference_6）

### 249. `T_FA_INVENTSCHEME_L` — T_FA_INVENTSCHEME_L(盘点方案多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 盘点方案内码 | int | - | ✓ | PK; FK→T_FA_INVENTSCHEME.FID |
| 3 | FLOCALEID | 多语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_INVENTSCHEME_L.FID` → `T_FA_INVENTSCHEME.FID` （FK_FA_INVENTSCHEME_L）

### 250. `T_FA_INVOICE` — T_FA_INVOICE(卡片发票)

- 字段 **15** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FAlterID | 卡片变更内码 | int | - | ✓ | FK→T_FA_CARD.FAlterID |
| 3 | FAssetNO | 实物资产编码 | varchar(80) | 80 | ✓ |  |
| 4 | FINVOICENO | 发票号码 | nvarchar(80) | 80 |  |  |
| 5 | FINVOICEDATE | 开票日期 | datetime | - |  |  |
| 6 | FUNITID | 单位 | int | - |  |  |
| 7 | FQTY | 数量 | decimal(23,10) | 23 |  |  |
| 8 | FCURRENCYID | 币别 | int | - |  |  |
| 9 | FAMOUNTFOR | 不含税金额 | decimal(23,10) | 23 |  |  |
| 10 | FALLAMOUNTFOR | 含税金额 | decimal(23,10) | 23 |  |  |
| 11 | FMATERIALID | 物料内码 | int | - |  |  |
| 12 | FSourceType | 来源发票类型 | char(1) | 1 |  |  |
| 13 | FSOURCEID | 来源发票内码 | int | - |  |  |
| 14 | FSOURCEENTRYID | 来源发票明细内码 | int | - |  |  |
| 15 | FSEQ | 序号 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_INVOICE.FAlterID` → `T_FA_CARD.FAlterID` （REF_CARD_INVOICE）

### 251. `T_FA_MAINTAINREC` — T_FA_MAINTAINREC(维修与保养)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FAlterID | 卡片变动ID | int | - | ✓ | FK→T_FA_CARD.FAlterID |
| 3 | FAssetNO | 实物资产编码 | varchar(80) | 80 | ✓ |  |
| 4 | FMaintainOrg | 维护部门 | nvarchar(80) | 80 | ✓ |  |
| 5 | FMaintainer | 维护人 | nvarchar(80) | 80 | ✓ |  |
| 6 | FNote | 维护说明 | nvarchar(255) | 255 |  |  |
| 7 | FBeginDate | 开始日期 | datetime | - |  |  |
| 8 | FEndDate | 结束日期 | datetime | - |  |  |
| 9 | FSEQ | 序号 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_MAINTAINREC.FAlterID` → `T_FA_CARD.FAlterID` （Reference_7）

### 252. `T_FA_PICKINGENTRY_L` — T_FA_PICKINGENTRY_L(资产领用单-单据体多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 单据体内码 | int | - | ✓ | PK; FK→T_FA_PICKINGENTRY.FENTRYID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FPICKINGFOR | 领用用途 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_PICKINGENTRY_L.FENTRYID` → `T_FA_PICKINGENTRY.FENTRYID` （REF_PICKINGENTRY_PICKINGENTRY_L）

### 253. `T_FA_POSITION_L` — T_FA_POSITION_L(资产位置多语言）

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 资产位置内码 | int | - |  | PK; FK→T_FA_POSITION.FID |
| 3 | FNAME | 地址 | nvarchar(100) | 100 | ✓ |  |
| 4 | FLOCALEID | 多语言内码 | int | - |  |  |
| 5 | FDETAILEDADDRESS | 详细地址 | nvarchar(255) | 255 |  |  |
| 6 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_POSITION_L.FID` → `T_FA_POSITION.FID` （FK_FA_POSITION_L）

### 254. `T_FA_REQUISITIONENTRY_L` — T_FA_REQUISITIONENTRY_L(资产申请单分录多语言)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - |  | PK; FK→T_FA_REQUISITIONENTRY.FENTRYID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FFUNCDESCRIPTION | 资产功能描述 | nvarchar(255) | 255 |  |  |
| 5 | FREMARK | 备注 | nvarchar(255) | 255 |  |  |
| 6 | FREPLACENAME | 替换资产名称 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_REQUISITIONENTRY_L.FENTRYID` → `T_FA_REQUISITIONENTRY.FENTRYID` （FK_FA_REQENTRY_L）

### 255. `T_FA_REQUISITION_L` — T_FA_REQUISITION_L(资产申请单多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 资产申请单内码 | int | - |  | PK; FK→T_FA_REQUISITION.FID |
| 3 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |
| 4 | FLOCALEID | 语言内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_REQUISITION_L.FID` → `T_FA_REQUISITION.FID` （FK_FA_REQUISITION_L）

### 256. `T_FA_STATUSGROUP_L` — T_FA_STATUSGROUP_L(资产状态组多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 资产状态组内码 | int | - | ✓ | PK; FK→T_FA_STATUSGROUP.FID |
| 3 | FLOCALEID | 多语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_STATUSGROUP_L.FID` → `T_FA_STATUSGROUP.FID` （FK_FA_STATUSGROUP_L）

### 257. `T_FA_STATUS_L` — T_FA_STATUS_L(资产状态多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 资产状态内码 | int | - | ✓ | PK; FK→T_FA_STATUS.FID |
| 3 | FLOCALEID | 多语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_STATUS_L.FID` → `T_FA_STATUS.FID` （FK_FA_STATUS）

### 258. `T_FA_WorkLoadEntity` — T_FA_WorkLoadEntity(工作量法单据体)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录主键 | int | - | ✓ |  |
| 2 | FID | 工作量主键 | int | - |  | PK; FK→T_FA_WorkLoad.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FAlterId | 卡片编码 | int | - | ✓ |  |
| 5 | FUnitID | 工作量单位 | int | - |  |  |
| 6 | FPredictWorkLoad | 预计工作总量 | decimal(23,10) | 23 |  |  |
| 7 | FTotalWorkLoad | 累计工作总量 | decimal(23,10) | 23 |  |  |
| 8 | FRemianWorkLoad | 剩余工作量 | decimal(23,10) | 23 |  |  |
| 9 | FPeriodWorkLoad | 本期工作量 | decimal(23,10) | 23 |  |  |
| 10 | FAssetID | 资产id | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FA_WorkLoadEntity.FID` → `T_FA_WorkLoad.FID` （Reference_1）

### 259. `T_FIN_DUECALMETHOD_L` — T_FIN_DUECALMETHOD_L(到期日确定方式多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ | FK→T_FIN_DUECALMETHOD.FID |
| 2 | FID | 到期日确定方式内码 | int | - |  | PK |
| 3 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 4 | FLOCALEID | 语言内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FIN_DUECALMETHOD_L.FPKID` → `T_FIN_DUECALMETHOD.FID` （Reference_110）

### 260. `T_FIN_OTHERS_L` — T_FIN_OTHERS_L(其他多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ | FK→T_FIN_OTHERS.FID |
| 2 | FID | 其他内码 | int | - |  | PK |
| 3 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 4 | FLOCALEID | 语言内码 | int | - |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_FIN_OTHERS_L.FPKID` → `T_FIN_OTHERS.FID` （Reference_111）

### 261. `T_GL_ADJUSTPERIOD_L` — T_GL_ADJUSTPERIOD_L(调整期间多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FADJUSTPERIODID | 调整期间内码 | int | - |  | FK→T_GL_ADJUSTPERIOD.FADJUSTPERIODID |
| 3 | FLOCALEID | 语言内码 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 5 | FCOMMENT | 说明 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_GL_ADJUSTPERIOD_L.FADJUSTPERIODID` → `T_GL_ADJUSTPERIOD.FADJUSTPERIODID` （Reference_18）

### 262. `T_GL_AUTOTRANSFERENTRYITEM` — T_GL_AUTOTRANSFERENTRYITEM(自动转账核算维度)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTRANSFERENTRYID | 自动转账分录内码 | int | - | ✓ | FK→T_GL_AUTOTRANSFERENTRY.FTRANSFERENTRYID |
| 2 | FENTRYID | 内码 | int | - | ✓ | PK |
| 3 | FFLEXITEMPROPERTYID | 核算维度 | int | - |  |  |
| 4 | FBEGINITEMNUMBER | 起始核算维度编码 | nvarchar(50) | 50 |  |  |
| 5 | FENDITEMNUMBER | 截止核算维度编码 | nvarchar(50) | 50 |  |  |
| 6 | FISSEQUENTSELECT | 连续范围过滤 | char(1) | 1 |  |  |
| 7 | FITEMNUMBER | 项目 | ntext | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_GL_AUTOTRANSFERENTRYITEM.FTRANSFERENTRYID` → `T_GL_AUTOTRANSFERENTRY.FTRANSFERENTRYID` （Reference_78）

### 263. `T_GL_AUTOTRANSFER_L` — T_GL_AUTOTRANSFER_L(自动转账多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FTRANSFERID | 自动转账内码 | int | - | ✓ | FK→T_GL_AUTOTRANSFER.FTRANSFERID |
| 3 | FLOCALEID | 语言内码 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_GL_AUTOTRANSFER_L.FTRANSFERID` → `T_GL_AUTOTRANSFER.FTRANSFERID` （Reference_76）

### 264. `T_GL_MULTICOLUMNCY` — T_GL_MULTICOLUMNCY(多栏账查询方案多选币别)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLEDGERID | 多栏账查询方案内码 | int | - | ✓ | FK→T_GL_MULTICOLUMNLEDGER.FLEDGERID |
| 2 | FPKID | 内码 | int | - | ✓ |  |
| 3 | FMulBase | 币别内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_GL_MULTICOLUMNCY.FLEDGERID` → `T_GL_MULTICOLUMNLEDGER.FLEDGERID` （Reference_52）

### 265. `T_GL_MULTICOLUMNLEDGER_L` — T_GL_MULTICOLUMNLEDGER_L(多栏式明细账多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FLEDGERID | 多栏账查询方案内码 | int | - | ✓ | FK→T_GL_MULTICOLUMNLEDGER.FLEDGERID |
| 3 | FLOCALEID | 语言内码 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_GL_MULTICOLUMNLEDGER_L.FLEDGERID` → `T_GL_MULTICOLUMNLEDGER.FLEDGERID` （Reference_48）

### 266. `T_GL_MULTICOLUMN_L` — T_GL_MULTICOLUMN_L(多栏式明细账列选项多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FMULTICOLUMND | 列选项内码 | int | - | ✓ | FK→T_GL_MULTICOLUMN.FMULTICOLUMND |
| 3 | FLOCALEID | 语言内码 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_GL_MULTICOLUMN_L.FMULTICOLUMND` → `T_GL_MULTICOLUMN.FMULTICOLUMND` （Reference_49）

### 267. `T_GL_VOUCHERENTRY` — t_gl_voucherentry（凭证分录）

- 字段 **27** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 主表内码 | int | - | ✓ | FK→T_GL_VOUCHER.FVoucherID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FEXPLANATION | 摘要 | nvarchar(510) | 510 |  |  |
| 4 | FACCOUNTID | 会计科目 | int | - | ✓ |  |
| 5 | FDetailID | 核算维度 | int | - | ✓ |  |
| 6 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FAMOUNT | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 9 | FEXCHANGERATETYPE | 汇率类型 | int | - | ✓ |  |
| 10 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDC | 借贷方向 | smallint | - | ✓ |  |
| 12 | FMEASUREUNITID | 计量单位 | int | - | ✓ |  |
| 13 | FUNITPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 14 | FQUANTITY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 15 | FACCTUNITQTY | 科目单位数量 | decimal(23,10) | 23 |  |  |
| 16 | FBASEUNITQTY | 计量单位数量 | decimal(23,10) | 23 |  |  |
| 17 | FSettleTypeID | 结算方式 | int | - | ✓ |  |
| 18 | FSettleNo | 结算号 | nvarchar(255) | 255 |  |  |
| 19 | fdebit | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 20 | fcredit | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 21 | fentryseq | 行号 | int | - | ✓ |  |
| 22 | FSideEntrySeq | 对方科目所在的分录id | int | - |  |  |
| 23 | FCASHFLOWITEM | 是否已指定现金流量 | char(1) | 1 |  |  |
| 24 | FOriginalDetailID | 原始核算维度组合ID | int | - |  |  |
| 25 | FISMULTICOLLECT | 是否参与多栏账汇总 | char(1) | 1 |  |  |
| 26 | FEXPORTENTRYID | 引出分录内码 | int | - | ✓ |  |
| 27 | FBUSNO | 业务编号 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_GL_VOUCHERENTRY.FVoucherID` → `T_GL_VOUCHER.FVoucherID` （Reference_1）

### 268. `T_GL_VOUCHERSUMMARYENTRY` — T_GL_VOUCHERSUMMARYENTRY(凭证汇总分录)

- 字段 **12** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 主表内码 | int | - | ✓ | FK→T_GL_VOUCHERSUMMARY.FVoucherID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FEXPLANATION | 摘要 | nvarchar(510) | 510 |  |  |
| 4 | FACCOUNTID | 会计科目 | int | - | ✓ |  |
| 5 | FDETAILID | 核算维度 | int | - | ✓ |  |
| 6 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 7 | fdebit | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | fcredit | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | fentryseq | 行号 | int | - | ✓ |  |
| 10 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 |  |  |
| 11 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 |  |  |
| 12 | FEXCHANGERATETYPE | 汇率类型 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_GL_VOUCHERSUMMARYENTRY.FVoucherID` → `T_GL_VOUCHERSUMMARY.FVoucherID` （Reference_54）

### 269. `T_IV_PURCHASEICENTRY_L` — T_IV_PURCHASEICENTRY_L(采购发票明细多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→T_IV_PURCHASEICENTRY.FENTRYID |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FPKID | FPKID | int | - | ✓ |  |
| 4 | FMATERIALDESC | 物料说明 | nvarchar(255) | 255 |  |  |
| 5 | FLOCALEID | 语言内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_IV_PURCHASEICENTRY_L.FENTRYID` → `T_IV_PURCHASEICENTRY.FENTRYID` （多语言关系）

### 270. `T_IV_PURCHASEICENTRY_LK` — T_IV_PURCHASEICENTRY_LK(采购发票单据流转)

- 字段 **19** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | flinkid | 本表ID | int | - | ✓ |  |
| 2 | fstableid | 表名ID | int | - |  |  |
| 3 | fsbillid | 上游单据头的主键 | int | - | ✓ |  |
| 4 | fsid | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | Fentryid | 单据体明细表的主键 | int | - | ✓ | FK→T_IV_PURCHASEICENTRY.FENTRYID |
| 6 | fpaylnktrackerid | 付款状态图ID | nvarchar(100) | 100 |  |  |
| 7 | fpaylnksstate | 付款状态 | nvarchar(200) | 200 |  |  |
| 8 | fpaylnkamount | 付款转换金额 | decimal(23,10) | 23 |  |  |
| 9 | fivlnktrackerid | 开票状态图ID | nvarchar(100) | 100 |  |  |
| 10 | fivlnksstate | 开票状态 | nvarchar(200) | 200 |  |  |
| 11 | fivlnkamount | 开票转换金额 | decimal(23,10) | 23 |  |  |
| 12 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 13 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 14 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 15 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 16 | FBASICUNITQTYOLD | 源单携带的原始值 | decimal(23,10) | 23 | ✓ |  |
| 17 | FBASICUNITQTY | 分配到源单的值 | decimal(23,10) | 23 | ✓ |  |
| 18 | FALLAMOUNTFOROLD | 源单携带的原始金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FALLAMOUNTFOR | 分配到源单的金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_IV_PURCHASEICENTRY_LK.Fentryid` → `T_IV_PURCHASEICENTRY.FENTRYID` （单据转换关系）

### 271. `T_IV_PURCHASEICENTRY_O` — T_IV_PURCHASEICENTRY_O（采购发票明细其它信息）

- 字段 **13** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→T_IV_PURCHASEICENTRY.FENTRYID |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 4 | FLOT | 批号 | int | - | ✓ |  |
| 5 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 | ✓ |  |
| 6 | FDISCOUNTAMOUNT | 折扣额本位币 | decimal(23,10) | 23 | ✓ |  |
| 7 | FDETAILTAXAMOUNT | 税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 8 | FNOTAXAMOUNT | 不含税金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 9 | FALLAMOUNT | 价税合计本位币 | decimal(23,10) | 23 | ✓ |  |
| 10 | FDEDUCTTAXFOR | 可抵扣税额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDEDUCTTAX_D | 可抵扣税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 12 | FISDEDUCT | 是否抵扣 | char(1) | 1 | ✓ |  |
| 13 | FDEDUCTDATE | 抵扣日期 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_IV_PURCHASEICENTRY_O.FENTRYID` → `T_IV_PURCHASEICENTRY.FENTRYID` （Reference_112）

### 272. `T_IV_PUREXPINVENTRY_LK` — T_IV_PUREXPINVENTRY_LK(采购费用发票单据流转)

- 字段 **17** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | flinkid | flinkid | int | - | ✓ |  |
| 2 | fstableid | 表名ID | int | - |  |  |
| 3 | fsbillid | 上游单据头的主键 | int | - | ✓ |  |
| 4 | fsid | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | Fentryid | 单据体明细表的主键 | int | - | ✓ | FK→T_IV_PUREXPINVENTRY.FENTRYID |
| 6 | fpaylnktrackerid | 付款状态图ID | nvarchar(100) | 100 |  |  |
| 7 | fpaylnksstate | 付款状态 | nvarchar(200) | 200 |  |  |
| 8 | fpaylnkamount | 付款转换金额 | decimal(23,10) | 23 |  |  |
| 9 | fivlnktrackerid | 开票状态图ID | nvarchar(100) | 100 |  |  |
| 10 | fivlnksstate | 开票状态 | nvarchar(200) | 200 |  |  |
| 11 | fivlnkamount | 开票转换金额 | decimal(23,10) | 23 |  |  |
| 12 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 13 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 14 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 15 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 16 | FAMOUNTFOR_DOld | 源单携带的原始值 | decimal(23,10) | 23 | ✓ |  |
| 17 | FAMOUNTFOR_D | 分配到源单的值 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_IV_PUREXPINVENTRY_LK.Fentryid` → `T_IV_PUREXPINVENTRY.FENTRYID` （单据转换关系）

### 273. `T_IV_SALESIBDMAP` — T_IV_SALESIBDMAP（销售发票引入引出-基础资料对应关系）

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 内码 | int | - | ✓ |  |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_IV_SALESIEXPIMP.FID |
| 3 | FBASEDATAFIELD | 基础资料字段 | nvarchar(255) | 255 |  |  |
| 4 | FBASEDATAFIELDKEY | 基础资料名称标识 | nvarchar(255) | 255 |  |  |
| 5 | FBDSYSTEMNAME | 金蝶K/3系统名称 | nvarchar(80) | 80 |  |  |
| 6 | FFILEDATANAME | 文本文件名称 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_IV_SALESIBDMAP.FID` → `T_IV_SALESIEXPIMP.FID` （Reference_41）

### 274. `T_IV_SALESICENTRY_L` — T_IV_SALESICENTRY_L(销售发票明细多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→T_IV_SALESICENTRY.FENTRYID |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FPKID | 多语言ID | int | - | ✓ |  |
| 4 | FMATERIALDESC | 物料说明 | nvarchar(255) | 255 |  |  |
| 5 | FLOCALEID | 语言内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_IV_SALESICENTRY_L.FENTRYID` → `T_IV_SALESICENTRY.FENTRYID` （多语言关系）

### 275. `T_IV_SALESICENTRY_O` — T_IV_SALESICENTRY_O（销售发票明细其它信息）

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→T_IV_SALESICENTRY.FENTRYID |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 4 | FLOT | 批号 | int | - | ✓ |  |
| 5 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 | ✓ |  |
| 6 | FDISCOUNTAMOUNT | 折扣额本位币 | decimal(23,10) | 23 | ✓ |  |
| 7 | FDETAILTAXAMOUNT | 税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 8 | FNOTAXAMOUNT | 不含税金额本币位 | decimal(23,10) | 23 | ✓ |  |
| 9 | FALLAMOUNT | 价税合计本币位 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_IV_SALESICENTRY_O.FENTRYID` → `T_IV_SALESICENTRY.FENTRYID` （Reference_114）

### 276. `T_IV_SALESIEXPIMP_L` — T_IV_SALESIEXPIMP_L（销售发票引入引出多语言）

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_IV_SALESIEXPIMP.FID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_IV_SALESIEXPIMP_L.FID` → `T_IV_SALESIEXPIMP.FID` （Reference_42）

### 277. `T_IV_SALESIEXPTEMPDETAIL` — T_IV_SALESIEXPTEMPDETAIL（销售发票引出临时单据分录）

- 字段 **25** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录内码 | int | - | ✓ |  |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_IV_SALESIEXPTEMP.FID |
| 3 | FMATERIALNAME | 货物名称 | nvarchar(80) | 80 |  |  |
| 4 | FPRICEUNITNAME | 计量单位 | nvarchar(50) | 50 |  |  |
| 5 | FSPECIFICATION | 规格 | nvarchar(80) | 80 |  |  |
| 6 | FPRICEQTY | 数量 | decimal(23,10) | 23 |  |  |
| 7 | FAMOUNTFOR | 不含税金额 | decimal(23,10) | 23 |  |  |
| 8 | FTAXRATE | 税率 | decimal(23,10) | 23 |  |  |
| 9 | FGOODSTAXITEM | 商品税目 | nvarchar(80) | 80 |  |  |
| 10 | FDISCOUNTAMOUNTFOR | 折扣金额 | decimal(23,10) | 23 |  |  |
| 11 | FDETAILTAXAMOUNTFOR | 税额 | decimal(23,10) | 23 |  |  |
| 12 | FDISCOUNTTAXAMOUNTFOR | 折扣税额 | decimal(23,10) | 23 |  |  |
| 13 | FDISCOUNTRATE | 折扣率 | decimal(23,10) | 23 |  |  |
| 14 | FAUXPRICE | 不含税单价 | decimal(23,10) | 23 |  |  |
| 15 | FMATERIALTYPE | 货物种类名称 | nvarchar(80) | 80 |  |  |
| 16 | FINNERMATERIALRATE | 内销货物税率 | decimal(23,10) | 23 |  |  |
| 17 | FOUTERMATERIALRATE | 外销货物税率 | decimal(23,10) | 23 |  |  |
| 18 | FPRICEUNITPRICE | 计量单位单价 | decimal(23,10) | 23 |  |  |
| 19 | FREFERTAXPRICE | 参考含税单价 | decimal(23,10) | 23 |  |  |
| 20 | FBREVITYCODE | 简码 | nvarchar(80) | 80 |  |  |
| 21 | FPARENTCODE | 上级产品类别代码 | nvarchar(80) | 80 |  |  |
| 22 | FMATERIALUNIT | 货物单位名称 | nvarchar(80) | 80 |  |  |
| 23 | FCONVERTUNIT | 转换系数 | decimal(23,10) | 23 |  |  |
| 24 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 |  |  |
| 25 | FMATERIALCODE | 货物代码 | nvarchar(80) | 80 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_IV_SALESIEXPTEMPDETAIL.FID` → `T_IV_SALESIEXPTEMP.FID` （Reference_46）

### 278. `T_IV_SALESIFIELDSMAP` — T_IV_SALESIFIELDSMAP（销售发票引入引出-字段映射关系分录）

- 字段 **12** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 内码 | int | - | ✓ |  |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_IV_SALESIEXPIMP.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FTARGETNAME | 目标单字段名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FTARGETKEY | 目标单字段 | nvarchar(255) | 255 | ✓ |  |
| 6 | FISFORMULA | 是否公式 | char(1) | 1 |  |  |
| 7 | FSOURCENAME | 源单字段名称 | nvarchar(255) | 255 |  |  |
| 8 | FSOURCEKEY | 源单字段 | nvarchar(255) | 255 |  |  |
| 9 | FFORMULADESC | 公式描述 | nvarchar(255) | 255 |  |  |
| 10 | FFORMULA | 公式标识 | nvarchar(255) | 255 |  |  |
| 11 | FISFILTER | 过滤 | char(1) | 1 |  |  |
| 12 | FDEFAULTVALUE | 默认值 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_IV_SALESIFIELDSMAP.FID` → `T_IV_SALESIEXPIMP.FID` （Reference_44）

### 279. `T_IV_SALESIFILEFIELDS` — T_IV_SALESIFILEFIELDS（销售发票引入引出-文本文件字段分录）

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录内码 | int | - | ✓ |  |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_IV_SALESIEXPIMP.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FENTITYNAME | 实体名称 | nvarchar(36) | 36 |  |  |
| 5 | FENTITYKEY | 实体标识 | nvarchar(36) | 36 |  |  |
| 6 | FFILEFIELDNAME | 字段名称 | nvarchar(80) | 80 |  |  |
| 7 | FFILEFIELDKEY | 字段标识 | nvarchar(80) | 80 |  |  |
| 8 | FPROPERTYNAME | 字段属性 | nvarchar(36) | 36 |  |  |
| 9 | FDATATYPE | 字段类型 | int | - |  |  |
| 10 | FBODYNUMBER | 表头表体匹配 | char(1) | 1 |  |  |
| 11 | FDATATYPENAME | 字段类型名字 | char(1) | 1 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_IV_SALESIFILEFIELDS.FID` → `T_IV_SALESIEXPIMP.FID` （Reference_43）

### 280. `T_IV_SALESIIMPTEMPDETAIL` — T_IV_SALESIIMPTEMPDETAIL（销售发票引入临时单据分录）

- 字段 **12** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录内码 | int | - | ✓ |  |
| 2 | FID | 单据内码 | int | - |  | PK; FK→T_IV_SALESIIMPTEMP.FID |
| 3 | FMATERIALID | 货物代码 | int | - |  |  |
| 4 | FSPECIFICATION | 规格型号 | nvarchar(80) | 80 |  |  |
| 5 | FPRICEUNIT | 计量单位 | nvarchar(80) | 80 |  |  |
| 6 | FPRICEQTY | 数量 | decimal(23,10) | 23 |  |  |
| 7 | FDETAILAMOUNTFOR | 金额 | decimal(23,10) | 23 |  |  |
| 8 | FDETAILTAXRATE | 税率 | decimal(23,10) | 23 |  |  |
| 9 | FDETAILTAXAMOUNTFOR | 税额 | decimal(23,10) | 23 |  |  |
| 10 | FAUXPRICE | 不含税单价 | decimal(23,10) | 23 |  |  |
| 11 | FGOODSTAXITEM | 货物税目 | nvarchar(80) | 80 |  |  |
| 12 | FDISCOUNTRATE | 折扣率 | decimal(23,10) | 23 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_IV_SALESIIMPTEMPDETAIL.FID` → `T_IV_SALESIIMPTEMP.FID` （Reference_47）

### 281. `t_AP_BillingMustMatchEntry` — t_AP_BillingMustMatchEntry(核销方案 严格匹配)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FMatchSchemeID | 内码 | int | - | ✓ | FK→T_AP_BillingMatchScheme.FMatchSchemeID |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FFieldId | 字段 | int | - | ✓ |  |
| 5 | FMustMatch | 是否匹配 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_AP_BillingMustMatchEntry.FMatchSchemeID` → `T_AP_BillingMatchScheme.FMatchSchemeID` （Reference_84）

### 282. `t_AP_MustMatchEntry` — t_AP_MustMatchEntry(核销方案 严格匹配)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FMatchSchemeID | 内码 | int | - | ✓ | FK→T_AP_MatchScheme.FMatchSchemeID |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FFieldId | 字段 | int | - | ✓ |  |
| 5 | FMustMatch | 严格匹配 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_AP_MustMatchEntry.FMatchSchemeID` → `T_AP_MatchScheme.FMatchSchemeID` （Reference_91）

### 283. `t_AR_BillingMustMatchEntry` — t_AR_BillingMustMatchEntry(核销方案 严格匹配)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FMatchSchemeID | 内码 | int | - | ✓ | FK→T_AR_BillingMatchScheme.FMatchSchemeID |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FFieldId | 字段 | int | - | ✓ |  |
| 5 | FMustMatch | 严格匹配 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_AR_BillingMustMatchEntry.FMatchSchemeID` → `T_AR_BillingMatchScheme.FMatchSchemeID` （Reference_86）

### 284. `t_AR_MustMatchEntry` — t_AR_MustMatchEntry(核销方案 严格匹配)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FMatchSchemeID | 内码 | int | - | ✓ | FK→T_AR_MatchScheme.FMatchSchemeID |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FFieldId | 字段 | int | - | ✓ |  |
| 5 | FMustMatch | 严格匹配 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_AR_MustMatchEntry.FMatchSchemeID` → `T_AR_MatchScheme.FMatchSchemeID` （Reference_105）

### 285. `t_AR_receivableCustomer` — t_AR_receivableCustomer(应收单客户)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→t_AR_receivable.FID |
| 3 | FTRANSFERID | 收货方 | int | - | ✓ |  |
| 4 | FORDERID | 订货方 | int | - | ✓ |  |
| 5 | FCHARGEID | 付款方 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_AR_receivableCustomer.FID` → `t_AR_receivable.FID` （Reference_29）

### 286. `t_AR_receivableEntry_L` — t_AR_receivableEntry_L(应收单明细多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→t_AR_receivableEntry.FENTRYID |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FPKID | FPKID | int | - | ✓ |  |
| 4 | FMATERIALDESC | 物料说明 | nvarchar(255) | 255 |  |  |
| 5 | FLOCALEID | 语言内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_AR_receivableEntry_L.FENTRYID` → `t_AR_receivableEntry.FENTRYID` （Reference_108）

### 287. `t_AR_receivableEntry_O` — t_AR_receivableEntry_O应收单明细其他信息

- 字段 **33** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→t_AR_receivableEntry.FENTRYID |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FBizFormId | 业务单据名称 | varchar(36) | 36 | ✓ |  |
| 4 | FBizID | 业务单据内码 | int | - | ✓ |  |
| 5 | FBizBillNo | 业务单据编号 | varchar(100) | 100 |  |  |
| 6 | FBizBillTypeId | 业务单据类型 | varchar(36) | 36 |  |  |
| 7 | FBizEntryId | 业务单据分录内码 | int | - | ✓ |  |
| 8 | FBASEDELIVERYMAXQTY | 发货上限（基本单位） | decimal(23,10) | 23 | ✓ |  |
| 9 | FBASEDELIVERYMINQTY | 发货下限（基本单位） | decimal(23,10) | 23 | ✓ |  |
| 10 | FDELIVERYCONTROL | 控制发货数量 | char(1) | 1 | ✓ |  |
| 11 | FBASESTOCKOUTJOINQTY | 关联出库数量（基本单位） | decimal(23,10) | 23 | ✓ |  |
| 12 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 13 | FLOT | 批号 | int | - | ✓ |  |
| 14 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 | ✓ |  |
| 15 | FBFLOWID | 业务流程 | varchar(36) | 36 | ✓ |  |
| 16 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 17 | FCOSTID | 费用项目编码 | int | - | ✓ |  |
| 18 | FASSETID | 卡片编码 | int | - | ✓ |  |
| 19 | FSETTLETRAN | 结算清单调拨类型 | varchar(30) | 30 | ✓ |  |
| 20 | FCOSTDEPARTMENTID | 费用承担部门 | int | - | ✓ |  |
| 21 | FISFREE | 是否赠品 | char(1) | 1 | ✓ |  |
| 22 | FSTOCKUNITID | 库存单位 | int | - | ✓ |  |
| 23 | FSTOCKQTY | 库存数量 | decimal(23,10) | 23 | ✓ |  |
| 24 | FSTOCKBASEQTY | 库存基本数量 | decimal(23,10) | 23 | ✓ |  |
| 25 | FSALUNITID | 销售单位 | int | - | ✓ |  |
| 26 | FSALBASEQTY | 销售基本数量 | decimal(23,10) | 23 | ✓ |  |
| 27 | FPRICEBASEDEN | 计价基本分母 | decimal(23,10) | 23 | ✓ |  |
| 28 | FSALBASENUM | 销售基本分子 | decimal(23,10) | 23 | ✓ |  |
| 29 | FSTOCKBASENUM | 库存基本分子 | decimal(23,10) | 23 | ✓ |  |
| 30 | FSALQTY | 销售数量 | decimal(23,10) | 23 | ✓ |  |
| 31 | FSALFINBASEQTY | 销售基本数量(财务) | decimal(23,10) | 23 | ✓ |  |
| 32 | FDIFFAMOUNT | 不含税差异金额 | decimal(23,10) | 23 | ✓ |  |
| 33 | FDIFFALLAMOUNT | 价税合计差异金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_AR_receivableEntry_O.FENTRYID` → `t_AR_receivableEntry.FENTRYID` （Reference_107）

### 288. `t_AR_receivableFIN` — t_AR_receivableFIN(应收单财务）

- 字段 **13** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→t_AR_receivable.FID |
| 3 | FPAYCONDITON | 收款条件 | int | - | ✓ |  |
| 4 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 5 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 6 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 7 | FMAINBOOKSTDCURRID | 主账簿本位币 | int | - | ✓ |  |
| 8 | FTAXAMOUNTFOR | 税额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FTAXAMOUNT | 税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 10 | FNOTAXAMOUNTFOR | 不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FNOTAXAMOUNT | 不含税金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 12 | FALLAMOUNT | 价税合计本位币 | decimal(23,10) | 23 | ✓ |  |
| 13 | FACCNTTIMEJUDGETIME | 账龄计算日期 | datetime | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_AR_receivableFIN.FID` → `t_AR_receivable.FID` （Reference_30）

### 289. `t_AR_receivablePlan` — t_AR_receivablePlan(应收单表头付款计划）

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→t_AR_receivable.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FENDDATE | 到期日 | datetime | - |  |  |
| 5 | FPAYRATE | 应收比例 | decimal(23,10) | 23 | ✓ |  |
| 6 | FPAYAMOUNTFOR | 应收金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FPAYAMOUNT | 应收金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 8 | FWRITTENOFFSTATUS | 核销状态 | char(1) | 1 | ✓ |  |
| 9 | FWRITTENOFFAMOUNTFOR | 已核销金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FWRITTENOFFAMOUNT | 已核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 11 | FNOTWRITTENOFFAMOUNTFOR | 未核销金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FNOTWRITTENOFFAMOUNT | 未核销金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 13 | FRELATEHADPAYAMOUNT | 收（退）款单的关联金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FAPPLYAMOUNT | 付款申请关联金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_AR_receivablePlan.FID` → `t_AR_receivable.FID` （Reference_33）

### 290. `t_CN_InnerBankBalEntry` — t_CN_InnerBankBalEntry(内部账户余额表体）

- 字段 **12** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; FK→t_CN_InnerBankBal.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 5 | FINNERACCOUNTID | 内部账号 | int | - | ✓ |  |
| 6 | FYEARDEBITAMOUNT | 企业方本年收入累计 | decimal(23,10) | 23 | ✓ |  |
| 7 | FYEARCREDITAMOUNT | 企业方本年支出累计 | decimal(23,10) | 23 | ✓ |  |
| 8 | FENTAMOUNT | 企业方余额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FMAINBOOKCURID | 本位币 | int | - | ✓ |  |
| 10 | FYEARDEBITAMOUNTLOC | 企业方本年收入累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 11 | FYEARCREDITAMOUNTLOC | 企业方本年支出累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 12 | FENTAMOUNTLOC | 企业方余额本位币 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_CN_InnerBankBalEntry.FID` → `t_CN_InnerBankBal.FID` （Reference_115）

### 291. `t_GL_VoucherModelEntry` — t_GL_VoucherModelEntry(模式凭证分录)

- 字段 **16** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 内码 | int | - | ✓ |  |
| 2 | FID | 模式凭证内码 | int | - |  | PK; FK→T_GL_VoucherModel.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FEXPLANATION | 摘要 | nvarchar(510) | 510 |  |  |
| 5 | FACCOUNTID | 科目编码 | int | - | ✓ |  |
| 6 | FDETAILID | 核算维度 | int | - |  |  |
| 7 | FCURRENCYID | 币别 | int | - |  |  |
| 8 | FEXCHANGERATETYPE | 汇率类型 | int | - |  |  |
| 9 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 |  |  |
| 10 | FMEASUREUNITID | 计量单位 | int | - | ✓ |  |
| 11 | FUNITPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 12 | FQUANTITY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FDEBIT | 借方金额 | decimal(23,10) | 23 |  |  |
| 14 | FCREDIT | 贷方金额 | decimal(23,10) | 23 |  |  |
| 15 | FSETTLETYPEID | 结算方式 | int | - |  |  |
| 16 | FSETTLENO | 结算号 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_GL_VoucherModelEntry.FID` → `T_GL_VoucherModel.FID` （Reference_79）

### 292. `T_AP_ADJUSTMENTEXCHANGE` — T_AP_ADJUSTMENTEXCHANGE(应付调汇单)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FBILLNO | FBILLNO | nvarchar2(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | FDOCUMENTSTATUS | char(1) | 1 | ✓ |  |
| 4 | FCURRENCYID | FCURRENCYID | int | - | ✓ |  |
| 5 | FDATE | FDATE | datetime | - |  |  |
| 6 | FACCOUNTSYSTEM | FACCOUNTSYSTEM | int | - | ✓ |  |
| 7 | FCREATORID | FCREATORID | int | - | ✓ |  |
| 8 | FMODIFIERID | FMODIFIERID | int | - | ✓ |  |
| 9 | FCREATEDATE | FCREATEDATE | datetime | - |  |  |
| 10 | FMODIFYDATE | FMODIFYDATE | datetime | - |  |  |
| 11 | FAPPROVERID | FAPPROVERID | int | - | ✓ |  |
| 12 | FAPPROVEDATE | FAPPROVEDATE | datetime | - |  |  |
| 13 | FBUSINESSTYPE | FBUSINESSTYPE | varchar2(20) | 20 | ✓ |  |
| 14 | FMATCHRELATION | FMATCHRELATION | varchar2(20) | 20 | ✓ |  |
| 15 | FSETTLEORGID | FSETTLEORGID | int | - | ✓ |  |
| 16 | FPAYORGID | FPAYORGID | int | - | ✓ |  |
| 17 | FBILLTYPEID | FBILLTYPEID | varchar2(36) | 36 | ✓ |  |
| 18 | FISAUTOGEN | FISAUTOGEN | char(1) | 1 | ✓ |  |
| 19 | FISSYSTEMGEN | FISSYSTEMGEN | char(1) | 1 | ✓ |  |

### 293. `T_AP_ADJUSTMENTEXCHANGEENTRY` — T_AP_ADJUSTMENTEXCHANGEENTRY(应付调汇单分录)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 3 | FSEQ | FSEQ | int | - | ✓ |  |
| 4 | FCONTACTUNITTYPE | FCONTACTUNITTYPE | nvarchar2(36) | 36 | ✓ |  |
| 5 | FCONTACTUNIT | FCONTACTUNIT | int | - | ✓ |  |
| 6 | FBUSINESSDEPTID | FBUSINESSDEPTID | int | - | ✓ |  |
| 7 | FBUSINESSERID | FBUSINESSERID | int | - | ✓ |  |
| 8 | FSOURCEBILLTYPE | FSOURCEBILLTYPE | varchar2(36) | 36 | ✓ |  |
| 9 | FSRCBILLNO | FSRCBILLNO | nvarchar2(50) | 50 | ✓ |  |
| 10 | FTARGETBILLNO | FTARGETBILLNO | nvarchar2(50) | 50 | ✓ |  |
| 11 | FEXCHANGERATE | FEXCHANGERATE | decimal(23,10) | 23 | ✓ |  |
| 12 | FCURAMOUNTFOR | FCURAMOUNTFOR | decimal(23,10) | 23 | ✓ |  |
| 13 | FCURAMOUNT | FCURAMOUNT | decimal(23,10) | 23 | ✓ |  |
| 14 | FTARGETCURAMOUNT | FTARGETCURAMOUNT | decimal(23,10) | 23 | ✓ |  |
| 15 | FADJEXCAMOUNT | FADJEXCAMOUNT | decimal(23,10) | 23 | ✓ |  |
| 16 | FTARGETBILLTYPEID | FTARGETBILLTYPEID | varchar2(36) | 36 | ✓ |  |
| 17 | FSETCURRENCYID | FSETCURRENCYID | int | - | ✓ |  |

### 294. `T_AP_CLOSEPROFILE` — T_AP_CLOSEPROFILE(结账记录表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 结账记录表内码 | int | - | ✓ | PK |
| 2 | FCATEGORY | 子系统 | nvarchar(30) | 30 | ✓ |  |
| 3 | FORGID | 组织 | int | - | ✓ |  |
| 4 | FSTARTDATE | 结账起始日期 | datetime | - | ✓ |  |
| 5 | FENDDATE | 结账结束日期 | datetime | - | ✓ |  |

### 295. `T_AP_CONTACTBAL` — T_AP_CONTACTBAL(应付余额表)

- 字段 **32** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 余额表内码 | int | - | ✓ | PK |
| 2 | FTYPE | 数据标识 | char(1) | 1 | ✓ |  |
| 3 | FSTARTDATE | 起始时间 | datetime | - |  |  |
| 4 | FENDDATE | 结束时间 | datetime | - |  |  |
| 5 | FBILLTYPEID | 单据类型 | varchar(100) | 100 |  |  |
| 6 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 7 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 8 | FOTHERCONTACTUNIT | 其他往来单位 | nvarchar(100) | 100 |  |  |
| 9 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 10 | FSTANDCURRID | 本位币 | int | - | ✓ |  |
| 11 | FPURCHASEORGID | 采购组织 | int | - | ✓ |  |
| 12 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 13 | FPAYORGID | 收付组织内码 | int | - | ✓ |  |
| 14 | FPURCHASEDEPTID | 采购部门 | int | - | ✓ |  |
| 15 | FPURCHASERGROUPID | 采购组 | int | - | ✓ |  |
| 16 | FPURCHASERID | 采购人员 | int | - | ✓ |  |
| 17 | FACCOUNTSYSTEM | 会计核算体系 | int | - | ✓ |  |
| 18 | FBEGINBALANCEFOR | 期初余额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FBEGINBALANCE | 期初余额本位币 | decimal(23,10) | 23 | ✓ |  |
| 20 | FENDBALANCEFOR | 期末余额 | decimal(23,10) | 23 | ✓ |  |
| 21 | FENDBALANCE | 期末余额本位币 | decimal(23,10) | 23 | ✓ |  |
| 22 | FDEBITFOR | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FDEBIT | 借方金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 24 | FCREDITFOR | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 25 | FCREDIT | 贷方金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 26 | FYTDDEBITFOR | 本年累计借方金额 | decimal(23,10) | 23 | ✓ |  |
| 27 | FYTDDEBIT | 本年累计借方金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 28 | FYTDCREDITFOR | 本年累计贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 29 | FYTDCREDIT | 本年累计贷方金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 30 | FSETACCOUNTTYPE | 立账类型 | char(1) | 1 | ✓ |  |
| 31 | FCREDITNOTAXAMTFOR | 不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 32 | FCREDITNOTAXAMT | 不含税金额本位币 | decimal(23,10) | 23 | ✓ |  |

### 296. `T_AP_HOOKMATCHCONFIG` — T_AP_HOOKMATCHCONFIG(暂估手工冲销设置表头表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FCONTACTUNITTYPE | 往来单位类型 | char(1) | 1 | ✓ |  |
| 3 | FCONTACTUNIT | 往来单位 | char(1) | 1 | ✓ |  |
| 4 | FMATERIALNUMBER | 物料编码 | char(1) | 1 | ✓ |  |
| 5 | FZFISHEDGE | 正负暂估是否对冲 | char(1) | 1 | ✓ |  |
| 6 | FZFPRIORITY | 正负暂估优先对冲 | char(1) | 1 | ✓ |  |
| 7 | FHOOKBILLDATE | 暂估冲回单业务日期 | char(1) | 1 | ✓ |  |
| 8 | FUSERID | 用户 | int | - | ✓ |  |
| 9 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 10 | FISINVOICEARLIER | 先到票后入库 | char(1) | 1 | ✓ |  |

### 297. `T_AP_HOOKMATCHCONFIGENTRY` — T_AP_HOOKMATCHCONFIGENTRY(暂估手工冲销设置表体表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSELECT | 选择 | char(1) | 1 | ✓ |  |
| 4 | FFIELDNAME | 字段名称 | nvarchar(160) | 160 | ✓ |  |
| 5 | FFIELDKEY | 字段键值 | varchar(40) | 40 | ✓ |  |
| 6 | FFIELDTYPE | 字段类型 | char(1) | 1 | ✓ |  |

### 298. `T_AP_MATCHQUICKPARAMENTRY` — T_AP_MATCHQUICKPARAMENTRY(快速核销参数明细表)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FFORMID1 | 匹配FROMID1 | varchar(50) | 50 | ✓ |  |
| 5 | FFIELDKEY1 | 匹配字段1 | varchar(50) | 50 | ✓ |  |
| 6 | FFORMID2 | 匹配FROMID2 | varchar(50) | 50 | ✓ |  |
| 7 | FFIELDKEY2 | 匹配字段2 | varchar(50) | 50 | ✓ |  |
| 8 | FISENABLE | 是否可用 | varchar(50) | 50 | ✓ |  |
| 9 | FREMARK | 备注 | varchar(250) | 250 | ✓ |  |
| 10 | FTABLENAME1 | 匹配表名1 | varchar(50) | 50 | ✓ |  |
| 11 | FTABLENAME2 | 匹配表名2 | varchar(50) | 50 | ✓ |  |
| 12 | FTYPENAME1 | 匹配类型1 | varchar(50) | 50 | ✓ |  |
| 13 | FTYPENAME2 | 匹配类型2 | varchar(50) | 50 | ✓ |  |
| 14 | FFieldName1 | FFieldName1 | varchar(50) | 50 | ✓ |  |
| 15 | FFieldName2 | FFieldName2 | varchar(50) | 50 | ✓ |  |

### 299. `T_AP_MatchControl` — T_AP_MatchControl(核销控制表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FMatchType | 核销类型 | char(1) | 1 | ✓ |  |
| 3 | FOrgId | 结算组织 | int | - | ✓ |  |
| 4 | FCOMPUTEID | 计算任务 | varchar(120) | 120 | ✓ |  |
| 5 | FSumBillCount | 总共核销多少单据 | int | - | ✓ |  |
| 6 | FNoMatchCount | 未核销单据数 | int | - | ✓ |  |
| 7 | FRecordTablen | 核算记录临时表 | varchar(30) | 30 | ✓ |  |
| 8 | FMatchLogTable | 核销日志临时表 | varchar(30) | 30 | ✓ |  |

### 300. `T_AP_MatchProcess` — T_AP_MatchProcess（核销过程表）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FMatchInfo | 核销信息 | nvarchar(200) | 200 | ✓ |  |
| 3 | FEntryId | FEntryId | int | - | ✓ |  |

### 301. `T_AP_OTHERPAYABLEENTRY_LK` — T_AP_OTHERPAYABLEENTRY_LK(其他应付单单据转换)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLINKID | 主键ID | int | - | ✓ |  |
| 2 | FSTABLEID | 表名ID | int | - |  |  |
| 3 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 4 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | FENTRYID | 其他应付单的明细表的主键 | int | - | ✓ | PK |
| 6 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 7 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 8 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 9 | FSTABLENAME | 源单表名 | varchar(30) | 30 | ✓ |  |
| 10 | FTOTALAMOUNTFOROLD | 源单携带的原始值 | decimal(23,10) | 23 | ✓ |  |
| 11 | FTOTALAMOUNTFOR | 分配到源单的值 | decimal(23,10) | 23 | ✓ |  |

### 302. `T_AP_OTHERPAYABLERePay` — T_AP_OTHERPAYABLERePay(其他应付单关联付款单）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailID | 表的内码 | int | - | ✓ |  |
| 2 | famount | 发生数量 | decimal(23,10) | 23 |  |  |
| 3 | FEntryID | 表体明细内码 | int | - | ✓ |  |
| 4 | FSEQ | 序号 | int | - | ✓ |  |
| 5 | FPAYNO | 付款单号 | varchar(250) | 250 |  |  |
| 6 | FPAYENTRYID | 付款单明细ID | int | - | ✓ |  |
| 7 | FPAYMAXAMOUNTFOR | 可用金额 | decimal(23,10) | 23 |  |  |
| 8 | FRELATEAMOUNTFOR | 本次借款金额 | decimal(23,10) | 23 |  |  |
| 9 | FPaySEQ | 付款单明细的序号 | int | - | ✓ |  |
| 10 | FPAYFID | 付款单内码 | int | - | ✓ |  |

### 303. `T_AP_OTHERPAYABLE_LK` — T_AP_OTHERPAYABLE_LK(其他应付单单据转换)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | flinkid | 主键ID | int | - | ✓ |  |
| 2 | fstableid | 表名ID | int | - |  |  |
| 3 | fsbillid | 上游单据头的主键 | int | - | ✓ |  |
| 4 | fsid | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 6 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 7 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 8 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 9 | FNOTSETTLEAMOUNTFOROLD | 源单携带的原始值 | decimal(23,10) | 23 | ✓ |  |
| 10 | FNOTSETTLEAMOUNTFOR | 分配到源单的值 | decimal(23,10) | 23 | ✓ |  |
| 11 | FID | 单据内码 | int | - | ✓ | PK |

### 304. `T_AP_OTHERPAYABLE_O` — T_AP_OTHERPAYABLE_O(其他应付单表头）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FIsWriteOff | 是否转销 | char(1) | 1 | ✓ |  |
| 3 | FPURCHASEORGID | 采购组织 | int | - | ✓ |  |
| 4 | FPURCHASEDEPTID | 采购部门 | int | - | ✓ |  |
| 5 | FPURCHASERGROUPID | 采购组 | int | - | ✓ |  |
| 6 | FPURCHASERID | 采购员 | int | - | ✓ |  |

### 305. `T_AP_PAYABLEIEntryStock` — T_AP_PAYABLEIEntryStock(入库单号)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FENTRYID | 明细的分录内码 | int | - | ✓ | PK |
| 3 | FMULBASE | 入库单ID | int | - | ✓ |  |

### 306. `T_AP_PAYABLEOUTSTOCK` — T_AP_PAYABLEOUTSTOCK(出库单号)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FENTRYID | 明细的分录内码 | int | - | ✓ | PK |
| 3 | FOUTSTOCKID | 出库单ID | int | - | ✓ |  |

### 307. `T_AP_PAYABLERECINV` — T_AP_PAYABLERECINV(应付单收票信息)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FRECINV | 收票单内码 | int | - | ✓ |  |
| 5 | FISFROMSRCBILL | 是否从源单携带 | char(1) | 1 | ✓ |  |

### 308. `T_AP_PAYABLETOPAY_LK` — T_AP_PAYABLETOPAY_LK(应付付退款状态迁移图)

- 字段 **28** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fid | 表的内码 | int | - | ✓ |  |
| 2 | famount | 发生数量 | decimal(23,10) | 23 |  |  |
| 3 | fversion | 行内部版本字段 | int | - |  |  |
| 4 | fpayable_tableid | 应付状态的源表ID | int | - |  |  |
| 5 | fpayable_id | 应付状态的源分录ID(内码) | int | - |  |  |
| 6 | fpayable_cid | 应付tableid和id组合后的字段 | nvarchar(50) | 50 |  |  |
| 7 | fpayable_isaudit | 应付是否审核 | int | - |  |  |
| 8 | fpayable_isinvalid | 应付状态是否有效 | int | - |  |  |
| 9 | fpay_tableid | 付款状态的源表ID | int | - |  |  |
| 10 | fpay_id | 付款状态的源分录ID(内码) | int | - |  |  |
| 11 | fpay_cid | 付款tableid和id组合后的字段 | nvarchar(50) | 50 |  |  |
| 12 | fpay_isaudit | 付款是否审核 | int | - |  |  |
| 13 | fpay_isinvalid | 付款状态是否有效 | int | - |  |  |
| 14 | frefund_tableid | 退款状态的源表ID | int | - |  |  |
| 15 | frefund_id | 退款状态的源分录ID(内码) | int | - |  |  |
| 16 | frefund_cid | 退款tableid和id组合后的字段 | nvarchar(50) | 50 |  |  |
| 17 | frefund_isaudit | 退款是否审核 | int | - | ✓ |  |
| 18 | frefund_isinvalid | 退款状态是否有效 | int | - | ✓ |  |
| 19 | fpoc_tableid | 采购普通发票状态的源表ID | int | - |  |  |
| 20 | fpoc_id | 采购普通发票状态的源分录ID(内码) | int | - |  |  |
| 21 | fpoc_cid | 采购普通发票tableid和id组合后的字段 | nvarchar(50) | 50 |  |  |
| 22 | fpoc_isaudit | 采购普通发票是否审核 | int | - | ✓ |  |
| 23 | fpoc_isinvalid | 采购普通发票状态是否有效 | int | - | ✓ |  |
| 24 | fpic_tableid | 采购增值税专用发票状态的源表ID | int | - |  |  |
| 25 | fpic_id | 采购增值税专用发票状态的源分录ID(内码) | int | - |  |  |
| 26 | fpic_cid | 采购增值税专用发票tableid和id组合后的字段 | nvarchar(50) | 50 |  |  |
| 27 | fpic_isaudit | 采购增值税专用发票是否审核 | int | - | ✓ |  |
| 28 | fpic_isinvalid | 采购增值税专用发票状态是否有效 | int | - | ✓ |  |

### 309. `T_AP_PAYBILLENTRY_O` — T_AP_PAYBILLENTRY_O(付款单明细)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FWRITTENOFFAMOUNT | 已核销金额本位币 | decimal(23,10) | 23 | ✓ |  |

### 310. `T_AP_PAYBILLPAYABLE` — T_AP_PAYBILLPAYABLE（付款单应付票据明细）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内吗 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FBILLID | 票据内码 | int | - | ✓ |  |
| 5 | FUSEDAMOUNTFOR | 本次占用金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FINNERACCOUNTID | 内部账号 | int | - | ✓ |  |

### 311. `T_AP_PAYBILLSRCENTRY_LK` — T_AP_PAYBILLSRCENTRY_LK(付款单单据转换)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | flinkid | 主键ID | int | - | ✓ |  |
| 2 | fstableid | 表名ID | int | - |  |  |
| 3 | fsbillid | 上游单据头的主键 | int | - | ✓ |  |
| 4 | fsid | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | fentryid | 付款单的明细表的主键 | int | - | ✓ |  |
| 6 | flnktrackerid | 状态图ID | nvarchar(100) | 100 |  |  |
| 7 | flnksstate | 状态 | nvarchar(200) | 200 |  |  |
| 8 | flnkamount | 转换金额 | decimal(23,10) | 23 |  |  |
| 9 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 10 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 11 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 12 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 13 | FREALPAYAMOUNT_SOLD | 源单携带的原始值 | decimal(23,10) | 23 | ✓ |  |
| 14 | FREALPAYAMOUNT_S | 分配到源单的值 | decimal(23,10) | 23 | ✓ |  |

### 312. `T_AP_PAYBILL_O` — T_AP_PAYBILL_O(付款单扩展表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FREALPAY | 实报实付 | char(1) | 1 | ✓ |  |

### 313. `T_AP_PURCHASEREFPAYABLE` — T_AP_PURCHASEREFPAYABLE(应付开票核销与生成应付单关系)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FSOURCEBILLFORMID | 源单类型 | varchar(36) | 36 | ✓ |  |
| 3 | FSOURCEBILLID | 源单单内码 | int | - | ✓ |  |
| 4 | FSOURCEENTRYID | 源单分录内码 | int | - | ✓ |  |
| 5 | FDESTBILLID | 目标单内码 | int | - | ✓ |  |
| 6 | FDESTENTRYID | 目标单分录内码 | int | - | ✓ |  |
| 7 | FDESTSEQ | 目标单单据序号 | int | - |  |  |
| 8 | FVERIFYID | 核销序号 | int | - | ✓ |  |

### 314. `T_AP_REFUNDBILLSRCENTRY_LK` — T_AP_REFUNDBILLSRCENTRY_LK(付款退款单单据流转)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | flinkid | flinkid | int | - | ✓ |  |
| 2 | fstableid | 表名ID | int | - |  |  |
| 3 | fsbillid | 上游单据头的主键 | int | - | ✓ |  |
| 4 | fsid | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | Fentryid | 应付单的明细表的主键 | int | - | ✓ |  |
| 6 | flnktrackerid | 状态图ID | nvarchar(100) | 100 |  |  |
| 7 | flnksstate | 状态 | nvarchar(200) | 200 |  |  |
| 8 | flnkamount | 转换金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 10 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 11 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 12 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 13 | FREALREFUNDAMOUNT_SOLD | 源单携带的原始值 | decimal(23,10) | 23 | ✓ |  |
| 14 | FREALREFUNDAMOUNT_S | 分配到源单的值 | decimal(23,10) | 23 | ✓ |  |

### 315. `T_AP_REFUNDBILL_O` — T_AP_REFUNDBILL_O(付款退款单扩展表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FTHIRDBILLNO | 第三方单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FWBSETTLENO | 流水号 | nvarchar(80) | 80 | ✓ |  |

### 316. `T_AP_TIMINGMATCH` — T_AP_TIMINGMATCH（定时核销）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FMATCHTASKID | 定时核销任务标识 | varchar(36) | 36 | ✓ |  |
| 3 | FSETTLEORGID | 结算组织内码 | int | - | ✓ |  |
| 4 | FCONTACTUNITID | 往来单位 | varchar(2000) | 2000 |  |  |
| 5 | FCURRENCYID | 币别 | varchar(2000) | 2000 |  |  |
| 6 | FMATCHTYPE | 核销类型 | char(1) | 1 |  |  |
| 7 | FMATCHFORMID | 核销单据标识 | varchar(36) | 36 |  |  |

### 317. `T_AP_TIMINGMATCHSCHEME` — T_AP_TIMINGMATCHSCHEME（定时核销方案）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FMATCHTASKID | 定时核销任务标识 | varchar(36) | 36 | ✓ |  |
| 3 | FMATCHSCHEMEID | 核销方案内码 | int | - | ✓ |  |
| 4 | FPRIORITY | 优先级 | int | - |  |  |

### 318. `T_AP_TheMatckBill` — T_AP_TheMatckBill（本次核销单据）

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FSEQ | 序号 | int | - | ✓ |  |
| 3 | FDate | 业务日期 | datetime | - | ✓ |  |
| 4 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 5 | FSOURCETYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 6 | FSRCBILLID | 源单内码 | int | - | ✓ |  |
| 7 | FSRCBILLNO | 源单编号 | nvarchar(30) | 30 | ✓ |  |
| 8 | FSRCROWID | 源单行内码 | int | - | ✓ |  |
| 9 | FSRCSEQ | 源单行号 | int | - | ✓ |  |
| 10 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 11 | FWRITTENOFFAMOUNTFOR | 已核销金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FNOTWRITTENOFFAMOUNTFOR | 未核销金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FMatchAMOUNTFOR | 核销金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FMatckAMOUNT | 本次核销金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FEntryId | 本表主建 | int | - | ✓ |  |

### 319. `T_AP_payableStatus_LK` — T_AP_payableStatus_LK(入库单-应付单状态图）

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fid | 表的内码 | int | - | ✓ |  |
| 2 | famount | 发生数量 | decimal(23,10) | 23 |  |  |
| 3 | fversion | 行内部版本字段 | int | - |  |  |
| 4 | fstock_id | 入库状态的源分录ID(内码) | int | - |  |  |
| 5 | fstock_cid | tableid和id组合后的字段 | nvarchar(100) | 100 |  |  |
| 6 | fstock_tableid | 入库状态的源表ID | int | - |  |  |
| 7 | fstock_isinvalid | 入库状态下记录是否是无效记录（超额） | int | - |  |  |
| 8 | fstock_isaudit | 入库状态下记录是否已经审核 | int | - |  |  |
| 9 | fpayable_tableid | 应付状态的源表ID | int | - |  |  |
| 10 | fpayable_id | 应付状态的源分录ID(内码) | int | - |  |  |
| 11 | fpayable_cid | 应付tableid和id组合后的字段 | nvarchar(100) | 100 |  |  |
| 12 | fpayable_isaudit | 应付是否审核 | int | - |  |  |
| 13 | fpayable_isinvalid | 应付状态是否有效 | int | - |  |  |
| 14 | fchase_tableid | 采购状态表ID | int | - |  |  |
| 15 | fchase_id | 采购状态的分录ID | int | - |  |  |
| 16 | fchase_cid | 采购tableid和id组合后的字段 | nvarchar(100) | 100 |  |  |
| 17 | fchase_isaudit | 采购是否审核 | int | - |  |  |
| 18 | fchase_isinvalid | 采购是否有效 | int | - |  |  |
| 19 | flnktrackerid | 状态图ID | nvarchar(100) | 100 |  |  |
| 20 | flnksstate | 状态 | nvarchar(200) | 200 |  |  |
| 21 | flnkamount | 转换金额 | decimal(23,10) | 23 |  |  |

### 320. `T_AR_ADJUSTMENTEXCHANGE` — T_AR_ADJUSTMENTEXCHANGE(应收调汇单)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FBILLNO | FBILLNO | nvarchar2(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | FDOCUMENTSTATUS | char(1) | 1 | ✓ |  |
| 4 | FCURRENCYID | FCURRENCYID | int | - | ✓ |  |
| 5 | FDATE | FDATE | datetime | - |  |  |
| 6 | FACCOUNTSYSTEM | FACCOUNTSYSTEM | int | - | ✓ |  |
| 7 | FCREATORID | FCREATORID | int | - | ✓ |  |
| 8 | FMODIFIERID | FMODIFIERID | int | - | ✓ |  |
| 9 | FCREATEDATE | FCREATEDATE | datetime | - |  |  |
| 10 | FMODIFYDATE | FMODIFYDATE | datetime | - |  |  |
| 11 | FAPPROVERID | FAPPROVERID | int | - | ✓ |  |
| 12 | FAPPROVEDATE | FAPPROVEDATE | datetime | - |  |  |
| 13 | FBUSINESSTYPE | FBUSINESSTYPE | varchar2(20) | 20 | ✓ |  |
| 14 | FMATCHRELATION | FMATCHRELATION | varchar2(20) | 20 | ✓ |  |
| 15 | FSETTLEORGID | FSETTLEORGID | int | - | ✓ |  |
| 16 | FPAYORGID | FPAYORGID | int | - | ✓ |  |
| 17 | FBILLTYPEID | FBILLTYPEID | varchar2(36) | 36 | ✓ |  |
| 18 | FISAUTOGEN | FISAUTOGEN | char(1) | 1 | ✓ |  |
| 19 | FISSYSTEMGEN | FISSYSTEMGEN | char(1) | 1 | ✓ |  |

### 321. `T_AR_ADJUSTMENTEXCHANGEENTRY` — T_AR_ADJUSTMENTEXCHANGEENTRY(应收调汇单分录)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 3 | FSEQ | FSEQ | int | - | ✓ |  |
| 4 | FCONTACTUNITTYPE | FCONTACTUNITTYPE | nvarchar2(36) | 36 | ✓ |  |
| 5 | FCONTACTUNIT | FCONTACTUNIT | int | - | ✓ |  |
| 6 | FBUSINESSDEPTID | FBUSINESSDEPTID | int | - | ✓ |  |
| 7 | FBUSINESSERID | FBUSINESSERID | int | - | ✓ |  |
| 8 | FSOURCEBILLTYPE | FSOURCEBILLTYPE | varchar2(36) | 36 | ✓ |  |
| 9 | FSRCBILLNO | FSRCBILLNO | nvarchar2(50) | 50 | ✓ |  |
| 10 | FTARGETBILLNO | FTARGETBILLNO | nvarchar2(50) | 50 | ✓ |  |
| 11 | FEXCHANGERATE | FEXCHANGERATE | decimal(23,10) | 23 | ✓ |  |
| 12 | FCURAMOUNTFOR | FCURAMOUNTFOR | decimal(23,10) | 23 | ✓ |  |
| 13 | FCURAMOUNT | FCURAMOUNT | decimal(23,10) | 23 | ✓ |  |
| 14 | FTARGETCURAMOUNT | FTARGETCURAMOUNT | decimal(23,10) | 23 | ✓ |  |
| 15 | FADJEXCAMOUNT | FADJEXCAMOUNT | decimal(23,10) | 23 | ✓ |  |
| 16 | FTARGETBILLTYPEID | FTARGETBILLTYPEID | varchar2(36) | 36 | ✓ |  |
| 17 | FSETCURRENCYID | FSETCURRENCYID | int | - | ✓ |  |

### 322. `T_AR_ARCloudBillAmt` — T_AR_ARCloudBillAmt(财务云应收应付数据表)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FType | 数据类型，为应付数据，还是应收数据 | int | - |  |  |
| 2 | FSETTLEORGID | 结算组织内码 | int | - |  |  |
| 3 | FPAYORGID | 收付组织内码 | int | - |  |  |
| 4 | FCONTACTType | 往来单位类型 | nvarchar(72) | 72 |  |  |
| 5 | FCONTACTUNIT | 客户内码、供应商内码 | int | - |  |  |
| 6 | FCURRENCYID | 币别 | int | - |  |  |
| 7 | FBILLNO | 单据号 | nvarchar(255) | 255 |  |  |
| 8 | FDate | 业务日期 | datetime | - |  |  |
| 9 | FENDDATE | 到期日 | datetime | - |  |  |
| 10 | FAr_TotalAmount | 总金额(只有应收款用) | decimal(23,10) | 23 |  |  |
| 11 | FAr_NoReAmount | 未收款金额(只有应收款用) | decimal(23,10) | 23 |  |  |
| 12 | FAr_DueAmount | 到期金额(只有应收款用) | decimal(23,10) | 23 |  |  |
| 13 | FAp_AppPayDATE | 申请付款日期（只有付款申请单用） | datetime | - |  |  |
| 14 | FAp_NoPayAmount | 未付款金额（只有付款申请单用） | decimal(23,10) | 23 |  |  |
| 15 | FAp_AppPayAmount | 申请付款金额（只有付款申请单用） | decimal(23,10) | 23 |  |  |
| 16 | FDoDate | 计划执行日期 | datetime | - |  |  |

### 323. `T_AR_BillingMatchLogENTRY_T` — T_AR_BillingMatchLogENTRY_T(应收开票核销记录表体之二）

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FID | 核销表内码 | int | - | ✓ | PK |
| 3 | FENDDATE | 到期日 | datetime | - |  |  |
| 4 | FALLAMOUNTFOR | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 5 | FORDERID | 订货方 | int | - |  |  |
| 6 | FTRANSFERID | 收货方 | int | - |  |  |
| 7 | FCHARGEID | 付款方 | int | - |  |  |
| 8 | FCOSTDEPARTMENTID | 费用承担部门 | int | - | ✓ |  |

### 324. `T_AR_CLOUDCURRENCY` — T_AR_CLOUDCURRENCY(应收云管理币别多选表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 单据内码 | int | - |  | PK |
| 3 | FCURRENCY | 币别 | int | - |  |  |

### 325. `T_AR_CLOUDSETTINGS` — T_AR_CLOUDSETTINGS(应收云管理设置)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FSETTINGTYPE | 设置类型 | int | - |  |  |
| 3 | FCUSTOMERGROP | 选择类型 | int | - |  |  |
| 4 | FACCTSYS | 会计核算体系 | int | - |  |  |
| 5 | FTOPNUM | 显示客户数 | int | - |  |  |
| 6 | FFormId | 单据类型 | varchar(36) | 36 |  |  |

### 326. `T_AR_CONTACTBAL` — T_AR_CONTACTBAL(应收余额表)

- 字段 **30** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 余额表内码 | int | - | ✓ | PK |
| 2 | FTYPE | 数据标识 | char(1) | 1 | ✓ |  |
| 3 | FSTARTDATE | 起始时间 | datetime | - |  |  |
| 4 | FENDDATE | 结束时间 | datetime | - |  |  |
| 5 | FBILLTYPEID | 单据类型 | varchar(100) | 100 |  |  |
| 6 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 7 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 8 | FOTHERCONTACTUNIT | 其他往来单位 | nvarchar(100) | 100 |  |  |
| 9 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 10 | FSTANDCURRID | 本位币 | int | - | ✓ |  |
| 11 | FSALEORGID | 销售组织 | int | - | ✓ |  |
| 12 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 13 | FPAYORGID | 收付组织 | int | - | ✓ |  |
| 14 | FSALEDEPTID | 销售部门 | int | - | ✓ |  |
| 15 | FSALEGROUPID | 销售组 | int | - | ✓ |  |
| 16 | FSALEERID | 销售员 | int | - | ✓ |  |
| 17 | FACCOUNTSYSTEM | 会计核算体系 | int | - | ✓ |  |
| 18 | FBEGINBALANCEFOR | 期初余额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FBEGINBALANCE | 期初余额本位币 | decimal(23,10) | 23 | ✓ |  |
| 20 | FENDBALANCEFOR | 期末余额 | decimal(23,10) | 23 | ✓ |  |
| 21 | FENDBALANCE | 期末余额本位币 | decimal(23,10) | 23 | ✓ |  |
| 22 | FDEBITFOR | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FDEBIT | 借方金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 24 | FCREDITFOR | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 25 | FCREDIT | 贷方金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 26 | FYTDDEBITFOR | 本年累计借方金额 | decimal(23,10) | 23 | ✓ |  |
| 27 | FYTDDEBIT | 本年累计借方金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 28 | FYTDCREDITFOR | 本年累计贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 29 | FYTDCREDIT | 本年累计贷方金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 30 | FSETACCOUNTTYPE | 立账类型 | char(1) | 1 | ✓ |  |

### 327. `T_AR_MatchMethodMess` — T_AR_MatchMethodMess（核销方式信息表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMatchMethodID | 核销方式ID | int | - | ✓ |  |
| 2 | FMess | 核销方式 | varchar(12) | 12 | ✓ |  |

### 328. `T_AR_MatchMethodMess_L` — T_AR_MatchMethodMess_L(核销方式信息多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | int | - | ✓ |  |
| 2 | FLOCALEID | 语言信息ID | int | - | ✓ |  |
| 3 | FMATCHMETHODID | 核销方式ID | int | - | ✓ |  |
| 4 | FNAME | 核销方式 | nvarchar(30) | 30 |  |  |

### 329. `T_AR_OtherRecAble_LK` — T_AR_OtherRecAble_LK)(其他应收单单据转换)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | flinkid | 主键ID | int | - | ✓ |  |
| 2 | fstableid | 表名ID | int | - |  |  |
| 3 | fsbillid | 上游单据头的主键 | int | - | ✓ |  |
| 4 | fsid | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 6 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 7 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 8 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 9 | FAMOUNTFOROld | 源单携带的原始值 | decimal(23,10) | 23 | ✓ |  |
| 10 | FAMOUNTFOR | 分配到源单的值 | decimal(23,10) | 23 | ✓ |  |
| 11 | FID | 单据内码 | int | - | ✓ | PK |

### 330. `T_AR_OtherRecAble_O` — T_AR_OtherRecAble_O(其他应收单表头)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FSALEDEPTID | 销售部门 | int | - | ✓ |  |
| 3 | FSALEGROUPID | 销售组 | int | - | ✓ |  |
| 4 | FSALEERID | 销售员 | int | - | ✓ |  |

### 331. `T_AR_RECEIVABLEENTRY_LK` — T_AR_RECEIVABLEENTRY_LK(应收单明细关联表)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLINKID | 主键 | int | - | ✓ |  |
| 2 | FSTABLEID | 表名ID | int | - |  |  |
| 3 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 4 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | FENTRYID | 应付单的明细表的主键 | int | - | ✓ | PK |
| 6 | FRECLNKTRACKERID | 收款状态图ID | nvarchar(100) | 100 |  |  |
| 7 | FRECLNKSSTATE | 收款状态 | nvarchar(200) | 200 |  |  |
| 8 | FRECLNKAMOUNT | 收款转换金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FIVLNKTRACKERID | 开票状态图ID | nvarchar(100) | 100 |  |  |
| 10 | FIVLNKSSTATE | 开票状态 | nvarchar(200) | 200 |  |  |
| 11 | FIVLNKAMOUNT | 开票转换金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 13 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 14 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 15 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 16 | FALLPUSHAMOUNTFOROLD | 源单携带的价税合计 | decimal(23,10) | 23 | ✓ |  |
| 17 | FALLPUSHAMOUNTFOR | 分配到源单的价税合计 | decimal(23,10) | 23 | ✓ |  |
| 18 | FBASICUNITQTYOLD | 源单携带的计价基本数量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FBASICUNITQTY | 分配到源单的计价基本数量 | decimal(23,10) | 23 | ✓ |  |
| 20 | FSTOCKBASEQTYOLD | 源单携带的库存基本数量 | decimal(23,10) | 23 | ✓ |  |
| 21 | FSALBASEQTYOLD | 分配到源单的销售基本数量 | decimal(23,10) | 23 | ✓ |  |
| 22 | FSALBASEQTY | 源单携带的销售基本数量 | decimal(23,10) | 23 | ✓ |  |
| 23 | FSTOCKBASEQTY | 分配到源单的库存基本数量 | decimal(23,10) | 23 | ✓ |  |
| 24 | FBASEQTYUP | 升级的基本数量 | decimal(23,10) | 23 | ✓ |  |
| 25 | FALLAMOUNTFORUP | 升级的价税合计 | decimal(23,10) | 23 | ✓ |  |
| 26 | FALLAMOUNTFOR_D | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 27 | FALLAMOUNTFOR_DOLD | 价税合计携带 | decimal(23,10) | 23 | ✓ |  |

### 332. `T_AR_RECEIVABLETOIV_LK` — T_AR_RECEIVABLETOIV_LK(应收开票状态迁移图)

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 表的内码 | int | - | ✓ | PK |
| 2 | FAMOUNT | 发生数量 | decimal(23,10) | 23 |  |  |
| 3 | FVERSION | 行内部版本字段 | int | - |  |  |
| 4 | FRECEIVABLE_TABLEID | 应收状态的源表ID | int | - |  |  |
| 5 | FRECEIVABLE_ID | 应收状态的源分录ID(内码) | int | - |  |  |
| 6 | FRECEIVABLE_CID | 应收tableid和id组合后的字段 | nvarchar(50) | 50 |  |  |
| 7 | FRECEIVABLE_ISAUDIT | 应收是否审核 | int | - |  |  |
| 8 | FRECEIVABLE_ISINVALID | 应收状态是否有效 | int | - |  |  |
| 9 | FSALESOC_TABLEID | 普通发票状态的源表ID | int | - |  |  |
| 10 | FSALESOC_ID | 普通发票状态的源分录ID(内码) | int | - |  |  |
| 11 | FSALESOC_CID | 普通发票tableid和id组合后的字段 | nvarchar(50) | 50 |  |  |
| 12 | FSALESOC_ISAUDIT | 普通发票是否审核 | int | - |  |  |
| 13 | FSALESOC_ISINVALID | 普通发票状态是否有效 | int | - |  |  |
| 14 | FSALESIC_TABLEID | 专用发票状态的源表ID | int | - |  |  |
| 15 | FSALESIC_ID | 专用发票状态的源分录ID(内码) | int | - |  |  |
| 16 | FSALESIC_CID | 专用发票tableid和id组合后的字段 | nvarchar(50) | 50 |  |  |
| 17 | FSALESIC_ISAUDIT | 专用发票是否审核 | int | - | ✓ |  |
| 18 | FSALESIC_ISINVALID | 专用发票状态是否有效 | int | - | ✓ |  |
| 19 | FTRANSO_TABLEID | 组织间结算调出清单状态的源表ID | int | - |  |  |
| 20 | FTRANSO_ID | 组织间结算调出清单状态的源分录ID(内码) | int | - |  |  |
| 21 | FTRANSO_CID | 组织间结算调出清单tableid和id组合后的字段 | nvarchar(50) | 50 |  |  |
| 22 | FTRANSO_ISAUDIT | 组织间结算调出清单是否审核 | int | - | ✓ |  |
| 23 | FTRANSO_ISINVALID | 组织间结算调出清单状态是否有效 | int | - | ✓ |  |

### 333. `T_AR_RECEIVABLETORECE_LK` — T_AR_RECEIVABLETORECE_LK(应收付退款状态迁移图)

- 字段 **28** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 表的内码 | int | - | ✓ | PK |
| 2 | FAMOUNT | 发生数量 | decimal(23,10) | 23 |  |  |
| 3 | FVERSION | 行内部版本字段 | int | - |  |  |
| 4 | FReceivable_TABLEID | 应收状态的源表ID | int | - |  |  |
| 5 | FReceivable_ID | 应收状态的源分录ID(内码) | int | - |  |  |
| 6 | FReceivable_CID | 应收tableid和id组合后的字段 | nvarchar(50) | 50 |  |  |
| 7 | FReceivable_ISAUDIT | 应收是否审核 | int | - |  |  |
| 8 | FReceivable_ISINVALID | 应收状态是否有效 | int | - |  |  |
| 9 | FReceive_TABLEID | 付款状态的源表ID | int | - |  |  |
| 10 | FReceive_ID | 付款状态的源分录ID(内码) | int | - |  |  |
| 11 | FReceive_CID | 付款tableid和id组合后的字段 | nvarchar(50) | 50 |  |  |
| 12 | FReceive_ISAUDIT | 付款是否审核 | int | - |  |  |
| 13 | FReceive_ISINVALID | 付款状态是否有效 | int | - |  |  |
| 14 | FRefund_TABLEID | 退款状态的源表ID | int | - |  |  |
| 15 | FRefund_ID | 退款状态的源分录ID(内码) | int | - |  |  |
| 16 | FRefund_CID | 退款tableid和id组合后的字段 | nvarchar(50) | 50 |  |  |
| 17 | FRefund_ISAUDIT | 退款是否审核 | int | - | ✓ |  |
| 18 | FRefund_ISINVALID | 退款状态是否有效 | int | - | ✓ |  |
| 19 | fsoc_tableid | 销售普通发票状态的源表ID | int | - |  |  |
| 20 | fsoc_id | 销售普通发票状态的源分录ID(内码) | int | - |  |  |
| 21 | fsoc_cid | 销售普通发票tableid和id组合后的字段 | nvarchar(50) | 50 |  |  |
| 22 | fsoc_isaudit | 销售普通发票是否审核 | int | - | ✓ |  |
| 23 | fsoc_isinvalid | 销售普通发票状态是否有效 | int | - | ✓ |  |
| 24 | fsic_tableid | 销售增值税专用发票状态的源表ID | int | - |  |  |
| 25 | fsic_id | 销售增值税专用发票状态的源分录ID(内码) | int | - |  |  |
| 26 | fsic_cid | 销售增值税专用发票tableid和id组合后的字段 | nvarchar(50) | 50 |  |  |
| 27 | fsic_isaudit | 销售增值税专用发票是否审核 | int | - | ✓ |  |
| 28 | fsic_isinvalid | 销售增值税专用发票状态是否有效 | int | - | ✓ |  |

### 334. `T_AR_RECEIVEBILLREC` — T_AR_RECEIVEBILLREC（收款单票据明细）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内吗 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FBILLID | 票据内码 | int | - | ✓ |  |
| 5 | FUSEDAMOUNTFOR | 本次占用金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FINNERACCOUNTID | 内部账号 | int | - | ✓ |  |

### 335. `T_AR_RECEIVEBILLSRCENTRY_LK` — T_AR_RECEIVEBILLSRCENTRY_LK(收款单源单明细关联表)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLINKID | 主键ID | int | - | ✓ |  |
| 2 | FSTABLEID | 表名ID | int | - |  |  |
| 3 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 4 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | FENTRYID | 应付单的明细表的主键 | int | - | ✓ | PK |
| 6 | FLNKTRACKERID | 状态图ID | nvarchar(100) | 100 |  |  |
| 7 | FLNKSSTATE | 状态 | nvarchar(200) | 200 |  |  |
| 8 | FLNKAMOUNT | 转换金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 10 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 11 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 12 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 13 | FREALRECAMOUNTOLD | 源单携带的原始值 | decimal(23,10) | 23 | ✓ |  |
| 14 | FREALRECAMOUNT | 分配到源单的值 | decimal(23,10) | 23 | ✓ |  |

### 336. `T_AR_RECEIVEBILL_O` — T_AR_RECEIVEBILL_O（收款单扩展）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FWBSETTLENO | 网银结算号 | nvarchar(80) | 80 | ✓ |  |

### 337. `T_AR_RECMacthLogEntry_T` — T_AR_RECMacthLogEntry_T(应收开票核销记录拓展）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FID | 核销表内码 | int | - | ✓ | PK |
| 3 | FENDDATE | 到期日 | datetime | - |  |  |
| 4 | FALLAMOUNTFOR | 价税合计 | decimal(23,10) | 23 | ✓ |  |

### 338. `T_AR_REFUNDBILLSRCENTRY_LK` — T_AR_REFUNDBILLSRCENTRY_LK(收款退款单源单明细关联表)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLINKID | flinkid | int | - | ✓ |  |
| 2 | FSTABLEID | 表名ID | int | - |  |  |
| 3 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 4 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | FENTRYID | 应付单的明细表的主键 | int | - | ✓ | PK |
| 6 | FLNKTRACKERID | 状态图ID | nvarchar(100) | 100 |  |  |
| 7 | FLNKSSTATE | 状态 | nvarchar(200) | 200 |  |  |
| 8 | FLNKAMOUNT | 转换金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 10 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 11 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 12 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 13 | FREALREFUNDAMOUNT_SOLD | 源单携带的原始值 | decimal(23,10) | 23 | ✓ |  |
| 14 | FREALREFUNDAMOUNT_S | 分配到源单的值 | decimal(23,10) | 23 | ✓ |  |

### 339. `T_AR_REFUNDBILL_O` — T_AR_REFUNDBILL_O(收款退款单扩展)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FSCANPOINT | 扫描点 | int | - | ✓ |  |
| 3 | FBookingDate | 期望付款日期 | datetime | - |  |  |

### 340. `T_AR_SALEREFRECEIVABLE` — T_AR_SALEREFRECEIVABLE(应收开票核销与生成应收单关系)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FSOURCEBILLFORMID | 源单类型 | varchar(36) | 36 | ✓ |  |
| 3 | FSOURCEBILLID | 源单单内码 | int | - | ✓ |  |
| 4 | FSOURCEENTRYID | 源单分录内码 | int | - | ✓ |  |
| 5 | FDESTBILLID | 目标单内码 | int | - | ✓ |  |
| 6 | FDESTENTRYID | 目标单分录内码 | int | - | ✓ |  |
| 7 | FDESTSEQ | 目标单单据序号 | int | - |  |  |
| 8 | FVERIFYID | 核销序号 | int | - | ✓ |  |

### 341. `T_AR_SOCCOSTENTRY` — T_AR_SOCCOSTENTRY(应收单成本明细表)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FMETRIALID | 物料编码 | int | - | ✓ |  |
| 4 | FPRICEUNIT | 计价单位 | int | - | ✓ |  |
| 5 | FPRICEUNITQTY | 计价数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FOUTSTOCKTYPE | 源出库单类型 | varchar(36) | 36 | ✓ |  |
| 7 | FBILLNOSRC | 源单单号 | varchar(60) | 60 | ✓ |  |
| 8 | FROWNOSRC | 源单内码 | int | - | ✓ |  |
| 9 | FSEQSRC | 源单行号 | int | - | ✓ |  |
| 10 | FACCTSYS | 核算体系 | int | - | ✓ |  |
| 11 | FACCTPOLICY | 会计政策 | int | - | ✓ |  |
| 12 | FCOSTPRICE | 成本价 | decimal(23,10) | 23 | ✓ |  |
| 13 | FBASEQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FCOSTAMT | 成本金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FBASICUNIT | 基本单位 | int | - | ✓ |  |
| 16 | FFINORGID | 核算组织 | int | - | ✓ |  |

### 342. `T_AR_SOURCEFORMABLE` — T_AR_SOURCEFORMABLE(上游单据列表-快速新增应收单)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 本表主建 | int | - | ✓ | PK |
| 2 | FFORMID | 单据标识 | varchar(80) | 80 | ✓ |  |
| 3 | FFilter | 过滤条件 | varchar(400) | 400 |  |  |
| 4 | FPARENTID | 上级ID | char(1) | 1 | ✓ |  |
| 5 | FISSYSTEM | 系统预设 | char(1) | 1 |  |  |
| 6 | FSEQ | 顺序 | int | - | ✓ |  |
| 7 | FIsApproved | 是否审核 | char(1) | 1 | ✓ |  |
| 8 | FIsShow | 是否显示 | char(1) | 1 | ✓ |  |
| 9 | FTOFORMTYPE | 目标单据类型 | int | - | ✓ |  |

### 343. `T_AR_TIMELYMATCH` — T_AR_TIMELYMATCH(定时核销表头)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FNumber | 方案编号 | nvarchar2(30) | 30 | ✓ |  |
| 3 | FName | 方案名称 | varchar(50) | 50 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 5 | FCreateOrgId | 创建组织 | int | - | ✓ |  |
| 6 | FUseOrgId | 结算组织 | int | - | ✓ |  |
| 7 | FMATCHSCHEME | 核销方案 | varchar(30) | 30 | ✓ |  |
| 8 | FEXECUTEINTERVALUNIT | 执行周期 | int | - | ✓ |  |
| 9 | FEXCUTEDAY | 执行日 | int | - |  |  |
| 10 | FEXECUTENEXTTIME | 下次执行时间 | datetime | - | ✓ |  |
| 11 | FEXECUTORID | 执行人 | int | - | ✓ |  |
| 12 | FEXCUTETIME | 执行时间 | datetime | - | ✓ |  |
| 13 | FCREATORID | 创建人 | int | - | ✓ |  |
| 14 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 15 | FAPPROVERID | 审核人 | int | - |  |  |
| 16 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 17 | FMODIFYDATE | 修改日期 | datetime | - | ✓ |  |
| 18 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 19 | FMATCHTYPE | 核销类型 | int | - | ✓ |  |
| 20 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 21 | FMASTERID | FMASTERID | int | - | ✓ |  |
| 22 | FDESCRIPTION | 备注 | varchar(255) | 255 |  |  |

### 344. `T_AR_TIMELYMATCHENTRY` — T_AR_TIMELYMATCHENTRY(定时核销表体)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FENTRYID | 单据体内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSELECTBILLID | 单据 | varchar(50) | 50 | ✓ |  |
| 5 | FFILTERSCHEMEID | 过滤方案 | varchar(50) | 50 | ✓ |  |
| 6 | FREMARK | 备注 | varchar(250) | 250 |  |  |

### 345. `T_AR_TIMELYMATCHMSG` — T_AR_TIMELYMATCHMSG(定时核销结果信息表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATCHTYPE | 核销类型 | int | - | ✓ |  |
| 2 | FTIMELYMATCHID | 定时核销方案ID | varchar(36) | 36 | ✓ |  |
| 3 | FEXECUTORID | 执行人 | int | - |  |  |
| 4 | FEXCUTETIME | 执行时间 | datetime | - |  |  |
| 5 | FEXCUTEMSG | 执行信息 | text | - |  |  |
| 6 | FREMARK | 备注 | varchar(250) | 250 |  |  |

### 346. `T_AR_TIMELYMATCH_L` — T_AR_TIMELYMATCH_L(定时核销多语言表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FLOCALEID | FLOCALEID | int | - | ✓ |  |
| 4 | FNAME | FNAME | nvarchar(255) | 255 |  |  |
| 5 | FDESCRIPTION | FDESCRIPTION | nvarchar(255) | 255 |  |  |

### 347. `T_CN_BANKCASHFLOW` — T_CN_BANKCASHFLOW（网银流水）

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSETTLENO | 结算号 | nvarchar(80) | 80 | ✓ |  |
| 2 | FTRANSDATE | 交易日期 | datetime | - |  |  |
| 3 | FOpenBankName | 开户行 | nvarchar(255) | 255 | ✓ |  |
| 4 | FBANKACNTNO | 银行账号 | nvarchar(80) | 80 | ✓ |  |
| 5 | FBANKACNTNAME | 账户名称 | nvarchar(255) | 255 | ✓ |  |
| 6 | FOppOpenBankName | 对方开户行 | nvarchar(255) | 255 | ✓ |  |
| 7 | FOppBankAcntNo | 对方账号 | nvarchar(80) | 80 | ✓ |  |
| 8 | FOppBankAcntName | 对方账户名称 | nvarchar(255) | 255 | ✓ |  |
| 9 | FCurrency | 币别 | nvarchar(80) | 80 | ✓ |  |
| 10 | FDEBITAMOUNT | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FCREDITAMOUNT | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FBALANCEAMOUNT | 余额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FEXPLANATION | 摘要 | nvarchar(255) | 255 | ✓ |  |
| 14 | FISExportRECEIVEBILL | 是否已生成收款单 | char(1) | 1 | ✓ |  |

### 348. `T_CN_BANKTOACCOUNT_L` — T_CN_BANKTOACCOUNT_L (银行账号对应科目多语言表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言标识 | int | - | ✓ |  |

### 349. `T_CN_BILLPAYABLE` — T_CN_BILLPAYABLE（应付票据）

- 字段 **49** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDATE | 业务日期(签发日) | datetime | - | ✓ |  |
| 4 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 5 | FBILLTYPE | 票据类型 | varchar(20) | 20 | ✓ |  |
| 6 | FBILLNUMBER | 票据号 | nvarchar(80) | 80 | ✓ |  |
| 7 | FSUPPLIERID | 供应商 | int | - | ✓ |  |
| 8 | FDUEDATE | 到期日 | datetime | - | ✓ |  |
| 9 | FPAYMENTPERIOD | 付款期限(天) | int | - | ✓ |  |
| 10 | FACCEPTOR | 承兑人 | nvarchar(80) | 80 | ✓ |  |
| 11 | FREVOCABLE | 可撤销 | smallint | - | ✓ |  |
| 12 | FRECOURSE | 带追索权 | smallint | - | ✓ |  |
| 13 | FPURCHASEORGID | 采购组织内码 | int | - | ✓ |  |
| 14 | FDEPARTMENTID | 部门 | int | - | ✓ |  |
| 15 | FPURCHASERGROUPID | 采购组内码 | int | - | ✓ |  |
| 16 | FPURCHASERID | 采购员内码 | int | - | ✓ |  |
| 17 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 18 | FSETTLESTATUS | 结算状态 | varchar(20) | 20 | ✓ |  |
| 19 | FPARAMOUNTFOR | 票面金额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FPARLEFTAMOUNTFOR | 票面余额 | decimal(23,10) | 23 | ✓ |  |
| 21 | FPARRATE | 票面利率 | decimal(23,10) | 23 | ✓ |  |
| 22 | FDUEAMOUNTFOR | 到期金额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FPAYBANKACNTID | 付款银行账号 | int | - | ✓ |  |
| 24 | FPAYBANKID | 付款银行 | int | - | ✓ |  |
| 25 | FRECBANKACNTNO | 收款银行账号 | nvarchar(80) | 80 | ✓ |  |
| 26 | FRECACNTNAME | 收款账户名称 | nvarchar(80) | 80 | ✓ |  |
| 27 | FRECBANKNAME | 收款银行 | nvarchar(80) | 80 | ✓ |  |
| 28 | FRECBANKADDRESS | 收款银行地址 | nvarchar(255) | 255 | ✓ |  |
| 29 | FMAINBOOKCURID | 主账薄本位币 | int | - | ✓ |  |
| 30 | FEXCHANGETYPEID | 汇率类型 | int | - | ✓ |  |
| 31 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 32 | FPARAMOUNT | 票面金额(主账薄本位币) | decimal(23,10) | 23 | ✓ |  |
| 33 | FDUEAMOUNT | 到期金额(主账薄本位币) | decimal(23,10) | 23 | ✓ |  |
| 34 | FCOMMENT | 备注 | nvarchar(255) | 255 | ✓ |  |
| 35 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 36 | FCREATORID | 创建人 | int | - | ✓ |  |
| 37 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 38 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 39 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 40 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 41 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 42 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 43 | FCANCELLERID | 作废人内码 | int | - | ✓ |  |
| 44 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 45 | FPAYORGID | 付款组织 | int | - | ✓ |  |
| 46 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 47 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 48 | FREVOCABLENEW | 可撤销NEW | char(1) | 1 | ✓ |  |
| 49 | FRECOURSENEW | 带追索权NEW | char(1) | 1 | ✓ |  |

### 350. `T_CN_BILLRECEIVABLE_O` — T_CN_BILLRECEIVABLE_O（应收票据扩展表）

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FTRUSTEESHIPDATE | 托管日期 | datetime | - |  |  |
| 3 | FTRUSTEESHIPBANK | 受托银行 | int | - | ✓ |  |
| 4 | FTRUSTEESHIPUSER | 托管执行人 | int | - | ✓ |  |
| 5 | FCANCLETRSHIPDATE | 取消托管日期 | datetime | - |  |  |
| 6 | FCANCLETRSHIPUSERID | 取消托管用户 | int | - | ✓ |  |
| 7 | FISCANCLEPLEDGE | 是否撤押 | char(1) | 1 | ✓ |  |
| 8 | FPLEDGEDATE | 质押日期 | datetime | - |  |  |
| 9 | FPLEDGEBANK | 银行 | int | - | ✓ |  |
| 10 | FPLEDGEUSER | 质押人 | int | - | ✓ |  |
| 11 | FCANCLEPLEDGEDATE | 撤押日期 | datetime | - |  |  |
| 12 | FCANCLEPLEDGEUSER | 撤押人 | int | - | ✓ |  |
| 13 | FISELECTRONICBILL | 电子票据 | char(1) | 1 | ✓ |  |

### 351. `T_CN_BILLREFUNDPAYENTRY` — T_CN_BILLREFUNDPAYENTRY(收款退款单应收票据背书)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FBILLRECID | 票据流水ID | int | - | ✓ |  |
| 5 | FPAYPURSEID | 付款用途 | int | - | ✓ |  |
| 6 | FINNERACTID | 内部账号 | int | - | ✓ |  |
| 7 | FRETURNAMOUNT | 背书金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FPARAMOUNT | 票面金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FBCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 10 | FBCONTACTUNIT | 往来单位 | int | - | ✓ |  |

### 352. `T_CN_BILLREFUNDRECENTRY` — T_CN_BILLREFUNDRECENTRY（付款退款单应收票据明细)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内吗 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FBILLID | 票据内码 | int | - | ✓ |  |
| 5 | FUSEDAMOUNTFOR | 本次占用金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FINNERACCOUNTID | 内部账号 | int | - | ✓ |  |

### 353. `T_CN_CURRENTFUNDLEFT` — T_CN_CURRENTFUNDLEFT（当前资金余额记录表）

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 2 | FCURRENCYLOCID | 本位币 | int | - | ✓ |  |
| 3 | FBANKACNTID | 银行账号 | int | - | ✓ |  |
| 4 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 5 | FINNERACCOUNTID | 内部账号 | int | - | ✓ |  |
| 6 | FPAYORGID | 收付款组织 | int | - | ✓ |  |
| 7 | FDATE | 日期 | datetime | - |  |  |
| 8 | FAMOUNT | 本期余额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FAMOUNTLOC | 本期余额本位币 | decimal(23,10) | 23 | ✓ |  |
| 10 | FYEARDEBITAMOUNT | 本年收入累计 | decimal(23,10) | 23 | ✓ |  |
| 11 | FYEARDEBITAMOUNTLOC | 本年收入累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 12 | FYEARCREDITAMOUNT | 本年支出累计 | decimal(23,10) | 23 | ✓ |  |
| 13 | FYEARCREDITAMOUNTLOC | 本年支出累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 14 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 15 | FAMOUNTDECIMAL | 精度 | int | - | ✓ |  |
| 16 | FISBUSINESSBILL | 是否业务数据 | int | - | ✓ |  |

### 354. `T_CN_ENTRYACCOUNT_L` — T_CN_ENTRYACCOUNT_L(登帐设置多语言表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言标识 | int | - | ✓ |  |

### 355. `T_CN_INNERACTINITENTRY_LK` — T_CN_INNERACTINITENTRY_LK（收付内部账户单据转换）

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | flinkid | 主键ID | int | - | ✓ |  |
| 2 | fstableid | 表名ID | int | - |  |  |
| 3 | fsbillid | 上游单据头的主键 | int | - | ✓ |  |
| 4 | fsid | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | fentryid | 付款单的明细表的主键 | int | - | ✓ |  |
| 6 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 7 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 8 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 9 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |

### 356. `T_CN_InnerBalForPayOrg` — T_CN_InnerBalForPayOrg(收付组织内部账户科目初始数据)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FPAYORGID | 收付款组织 | int | - | ✓ |  |
| 4 | FDATE | 结账日期 | datetime | - |  |  |
| 5 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 6 | FMAINBOOKCURID | 本位币 | int | - | ✓ |  |

### 357. `T_CN_InnerBalForPayOrgEntry` — T_CN_InnerBalForPayOrgEntry(收付组织内部账户科目初始数据表体）

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 5 | FINNERACCOUNTID | 内部账号 | int | - | ✓ |  |
| 6 | FYEARDEBITAMOUNT | 企业方本年收入累计 | decimal(23,10) | 23 | ✓ |  |
| 7 | FYEARCREDITAMOUNT | 企业方本年支出累计 | decimal(23,10) | 23 | ✓ |  |
| 8 | FENTAMOUNT | 企业方余额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FMAINBOOKCURID | 本位币 | int | - | ✓ |  |
| 10 | FYEARDEBITAMOUNTLOC | 企业方本年收入累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 11 | FYEARCREDITAMOUNTLOC | 企业方本年支出累计本位币 | decimal(23,10) | 23 | ✓ |  |
| 12 | FENTAMOUNTLOC | 企业方余额本位币 | decimal(23,10) | 23 | ✓ |  |

### 358. `T_CN_OpenApply_LK` — T_CN_OpenApply_LK(开户申请单关联表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FLINKID | 主键ID | int | - | ✓ |  |
| 3 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 4 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 5 | FRULEID | 转换规则标识 | nvarchar(36) | 36 | ✓ |  |
| 6 | FSTABLEID | 表名ID | int | - | ✓ |  |
| 7 | FSTABLENAME | 源单表格名 | nvarchar(30) | 30 | ✓ |  |
| 8 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 9 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |

### 359. `T_CN_PAYAPPLY_O` — T_CN_PAYAPPLY_O(付款申请单扩展表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FISCARRYRATE | 是否下推携带汇率到结算汇率 | char(1) | 1 | ✓ |  |

### 360. `T_CN_PAYBILLREC` — T_CN_PAYBILLREC（付款单应收票据）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FRECEIVEBLEBILLID | 票据内码 | int | - | ✓ |  |
| 5 | FINNERACTID | 内部账户 | int | - | ✓ |  |
| 6 | FPAYPURSE | 收付款用途 | int | - | ✓ |  |
| 7 | FRETURNAMOUNT | 背书金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FPARAMOUNT | 票面金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FBCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 10 | FBCONTACTUNIT | 往来单位 | int | - | ✓ |  |

### 361. `T_CN_RECBANKSETTINGS` — T_CN_RECBANKSETTINGS（网银流水生成收款单参数设置）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FBILLTYPEID | 单据类型内码 | varchar(36) | 36 | ✓ |  |
| 3 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 4 | FPURPOSEID | 收付款用途 | int | - | ✓ |  |
| 5 | FSETTLETYPEID | 结算方式内码 | int | - | ✓ |  |
| 6 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 7 | FCONTACTUNITRULE | 往来单位匹配规则 | int | - |  |  |

### 362. `T_CN_RECEIVABLEREC` — T_CN_RECEIVABLEREC（收款单应收票据背书）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FRECEIVEBLEBILLID | 票据内码 | int | - | ✓ |  |
| 5 | FINNERACTID | 内部账户 | int | - | ✓ |  |
| 6 | FPAYPURSE | 收付款用途 | int | - | ✓ |  |
| 7 | FRETURNAMOUNT | 背书退回金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FPARAMOUNT | 票面金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FBCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 10 | FBCONTACTUNIT | 往来单位 | int | - | ✓ |  |

### 363. `T_CN_REFUNDBILLPAYABLEENTRY` — T_CN_REFUNDBILLPAYABLEENTRY（付款退款单应付票据退票)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内吗 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FPAYPURSEPAYID | 付款用途 | int | - | ✓ |  |
| 5 | FPAYBILLID | 票据流水号 | int | - | ✓ |  |
| 6 | FPAYBILLTYPE | 票据类型 | varchar(255) | 255 | ✓ |  |
| 7 | FPCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 8 | FPAYCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 9 | FINNERACCOUNTID | 内部账号 | int | - | ✓ |  |
| 10 | FKDBPBILLNO | 票据号 | varchar(255) | 255 |  |  |
| 11 | FBPBILLPARAMOUNT | 票面金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FRETURNBILLAMOUNT | 退票金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FKDBPPARAMOUNTFOR | 票面金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 14 | FBILLPARAMOUNTFOR | 退票金额本位币 | decimal(23,10) | 23 | ✓ |  |

### 364. `T_CN_REFUNDBILLPAYENTRY` — T_CN_REFUNDBILLPAYENTRY（收款退款单应付票据明细)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内吗 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FBILLID | 票据内码 | int | - | ✓ |  |
| 5 | FUSEDAMOUNTFOR | 本次占用金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FINNERACCOUNTID | 内部账号 | int | - | ✓ |  |

### 365. `T_CN_REFUNDBILLRECEIVENTRY` — T_CN_REFUNDBILLRECEIVENTRY（收款退款单应收票据退票)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内吗 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FPAYPURSERECID | 付款用途 | int | - | ✓ |  |
| 5 | FRECBILLID | 票据流水号 | int | - | ✓ |  |
| 6 | FRECBILLTYPE | 票据类型 | varchar(255) | 255 | ✓ |  |
| 7 | FRCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 8 | FRECCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 9 | FRETURNBILLAMOUNT | 退票金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FINNERACCOUNTID | 内部账号 | int | - | ✓ |  |
| 11 | FBPBILLNUMBER | 票据号 | varchar(255) | 255 |  |  |
| 12 | FBPBILLPARAMOUNT | 票面金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FBILLPARAMOUNTFOR | 票面金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 14 | FRETURNAMOUNTFOR | 退票金额本位币 | decimal(23,10) | 23 | ✓ |  |

### 366. `T_CN_REFUNDBILLRECENTRY` — T_CN_REFUNDBILLRECENTRY(付款退款单应收票据)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FBILLRECID | 票据流水ID | int | - | ✓ |  |
| 5 | FPAYPURSEID | 付款用途 | int | - | ✓ |  |
| 6 | FINNERACTID | 内部账号 | int | - | ✓ |  |
| 7 | FRETURNAMOUNT | 背书退回金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FPARAMOUNT | 票面金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FBCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 10 | FBCONTACTUNIT | 往来单位 | int | - | ✓ |  |

### 367. `T_CN_SetBankAcnt` — T_CN_SetBankAcnt(银行账号参数设置)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FCANNEW | 可以手工新增银行账号 | char(1) | 1 |  |  |

### 368. `T_ER_AccountClosed` — T_ER_AccountClosed(关账)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FOrgID | 组织内码 | int | - | ✓ |  |
| 3 | FEndDate | 关账日期 | datetime | - |  |  |
| 4 | FIsLately | 最新关账日期 | char(1) | 1 | ✓ |  |

### 369. `T_ER_BILLTYPEIMAGE` — T_ER_BILLTYPEIMAGE(费用报销单据类型图标)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FDESCRIPTION | 图标描述 | nvarchar(255) | 255 | ✓ |  |
| 6 | FIMAGE | 图标 | image | - |  |  |
| 7 | FISSYSPRESET | 系统预置 | char(1) | 1 | ✓ |  |

### 370. `T_ER_BILLTYPEIMAGE_L` — T_ER_BILLTYPEIMAGE_L(费用报销单据类型图标多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 单据类型参数图标内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |

### 371. `T_ER_ExpenseReimbEntry_LK` — T_ER_ExpenseReimbEntry_LK

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLINKID | 主键ID | int | - | ✓ |  |
| 2 | FSTABLEID | 表名ID | int | - |  |  |
| 3 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 4 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | FEntryID | 报销单分录主键 | int | - | ✓ |  |
| 6 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 7 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 8 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 9 | FSTABLENAME | 源单表名 | varchar(30) | 30 | ✓ |  |
| 10 | FSrcOffSetAmountOLD | 源单携带可借款金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FSrcOffSetAmount | 分配到源单的借款金额 | decimal(23,10) | 23 | ✓ |  |

### 372. `T_ER_ExpenseRequest` — T_ER_ExpenseRequest(费用申请)

- 字段 **57** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FBillTypeID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FBillNo | 单据编码 | nvarchar(80) | 80 | ✓ |  |
| 4 | FCurrencyID | 币别 | int | - | ✓ |  |
| 5 | FOrgID | 申请组织 | int | - | ✓ |  |
| 6 | FDeptID | 申请部门 | int | - | ✓ |  |
| 7 | FStaffID | 申请人 | int | - | ✓ |  |
| 8 | FPhoneNumber | 联系电话 | varchar(100) | 100 |  |  |
| 9 | FLocCurrencyID | 本位币 | int | - |  |  |
| 10 | FOrgAmountSum | 申请金额汇总(原币) | decimal(23,10) | 23 | ✓ |  |
| 11 | FCheckedOrgAmountSum | 核定金额汇总(原币) | decimal(23,10) | 23 |  |  |
| 12 | FLocAmountSum | 申请金额汇总(本位币) | decimal(23,10) | 23 |  |  |
| 13 | FCheckedLocAmountSum | 核定金额汇总(本位币) | decimal(23,10) | 23 |  |  |
| 14 | FDate | 申请日期 | datetime | - |  |  |
| 15 | FExchangeTypeID | 汇率类型 | int | - |  |  |
| 16 | FExchangeRate | 汇率 | decimal(23,10) | 23 |  |  |
| 17 | FIsBorrow | 是否借款 | char(1) | 1 |  |  |
| 18 | FCostOrgID | 费用承担组织 | int | - |  |  |
| 19 | FCostDeptID | 费用承担部门 | int | - |  |  |
| 20 | FCostProductID | 费用承担产品 | int | - |  |  |
| 21 | FReason | 事由 | nvarchar(500) | 500 |  |  |
| 22 | FAccompany | 同行人员 | nvarchar(255) | 255 |  |  |
| 23 | FCREATORID | 创建人 | int | - | ✓ |  |
| 24 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 25 | FMODIFIERID | 修改人 | int | - |  |  |
| 26 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 27 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 28 | FCANCELLERID | 作废人内码 | int | - |  |  |
| 29 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 30 | FAPPROVERID | 审核人 | int | - |  |  |
| 31 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 32 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 33 | FPayOrgID | 付款组织 | int | - |  |  |
| 34 | FSettleTypeID | 结算方式 | int | - |  |  |
| 35 | FBankName | 银行名称 | nvarchar(255) | 255 |  |  |
| 36 | FBankAcctName | 开户名 | nvarchar(255) | 255 |  |  |
| 37 | FBankAccount | 账号 | nvarchar(255) | 255 |  |  |
| 38 | FBankAddress | 银行地址 | nvarchar(120) | 120 |  |  |
| 39 | FBankCnaps | 联行号 | varchar(50) | 50 |  |  |
| 40 | FRefundDate | 预计还款日期 | datetime | - |  |  |
| 41 | FTOCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 42 | FTOCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 43 | FIsOnlineBankPay | 通过网上银行支付 | char(1) | 1 |  |  |
| 44 | FPayBankID | 付款银行 | int | - |  |  |
| 45 | FProvince | 省（作废） | int | - |  |  |
| 46 | FCITY | 市（作废） | int | - |  |  |
| 47 | FDISTRICT | 地区（作废） | int | - |  |  |
| 48 | FFormID | 单据ID | varchar(80) | 80 | ✓ |  |
| 49 | FReimbType | 费用类型（为移动列表取数服务） | int | - | ✓ |  |
| 50 | FCLOSESTATUS | 关闭状态 | char(1) | 1 | ✓ |  |
| 51 | FCLOSERID | 关闭人 | int | - | ✓ |  |
| 52 | FCLOSEDATE | 关闭日期 | datetime | - |  |  |
| 53 | FBANKDETAIL | 银行网点 | int | - | ✓ |  |
| 54 | FCOUNTRY | 国别 | nvarchar(255) | 255 | ✓ |  |
| 55 | FNPROVINCE | 省 | nvarchar(255) | 255 | ✓ |  |
| 56 | FNCITY | 城市 | nvarchar(255) | 255 | ✓ |  |
| 57 | FNDISTRICT | 地区 | nvarchar(255) | 255 | ✓ |  |

### 373. `T_ER_ExpenseRequestEntry` — T_ER_ExpenseRequestEntry(费用申请明细)

- 字段 **31** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FEntryID | FEntryID | int | - | ✓ |  |
| 3 | FSeq | FSeq | int | - | ✓ |  |
| 4 | FOrgAmount | 申请金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 5 | FLocAmount | 申请金额(本位币) | decimal(23,10) | 23 |  |  |
| 6 | FCheckedOrgAmount | 核定金额(原币) | decimal(23,10) | 23 |  |  |
| 7 | FCheckedLocAmount | 核定金额(本位币) | decimal(23,10) | 23 |  |  |
| 8 | FExpenseItemID | 费用项目 | int | - | ✓ |  |
| 9 | FTravelStartDate | 出差开始日期 | datetime | - |  |  |
| 10 | FTravelEndDate | 出差结束日期 | datetime | - |  |  |
| 11 | FTravelStartSite | 出差开始地点 | nvarchar(255) | 255 |  |  |
| 12 | FTravelEndSite | 出差结束地点 | nvarchar(255) | 255 |  |  |
| 13 | FAirTicketCost | 飞机票 | decimal(23,10) | 23 |  |  |
| 14 | FOtherRemoteCost | 其他长途交通费 | decimal(23,10) | 23 |  |  |
| 15 | FLocalCost | 市内交通费 | decimal(23,10) | 23 |  |  |
| 16 | FAccomFee | 住宿费 | decimal(23,10) | 23 |  |  |
| 17 | FOtherExpense | 其他费用 | decimal(23,10) | 23 |  |  |
| 18 | FTravelSubsidy | 出差补助 | decimal(23,10) | 23 |  |  |
| 19 | FPushReimbAmount | 已下推报销申请金额 | decimal(23,10) | 23 |  |  |
| 20 | FPushBorrowAmount | 已下推付款申请金额 | decimal(23,10) | 23 |  |  |
| 21 | FActualBorrowAmount | 实际借款金额 | decimal(23,10) | 23 |  |  |
| 22 | FReimburseAmount | 已报销金额 | decimal(23,10) | 23 |  |  |
| 23 | FRefundAmount | 已退款金额 | decimal(23,10) | 23 |  |  |
| 24 | FOffsetAmount | 冲销金额 | decimal(23,10) | 23 |  |  |
| 25 | FTurnoverAmount | 借款余额 | decimal(23,10) | 23 |  |  |
| 26 | FRemark | 备注 | nvarchar(255) | 255 |  |  |
| 27 | FSourceBillType | 源单类型 | varchar(36) | 36 | ✓ |  |
| 28 | FSourceBillNo | 源单编码 | nvarchar(80) | 80 | ✓ |  |
| 29 | FSourceRowID | 源单分录 | int | - | ✓ |  |
| 30 | FEntryCostDeptID | 费用承担部门 | int | - | ✓ |  |
| 31 | FAUTOMATCHAMOUNT | 匹配核销金额 | decimal(23,10) | 23 | ✓ |  |

### 374. `T_ER_ExpenseRequestEntry_LK` — T_ER_ExpenseRequestEntry_LK

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLINKID | 主键ID | int | - | ✓ |  |
| 2 | FSTABLEID | 表名ID | int | - |  |  |
| 3 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 4 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | FEntryID | 报销单分录主键 | int | - | ✓ |  |
| 6 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 7 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 8 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 9 | FSTABLENAME | 源单表名 | varchar(30) | 30 | ✓ |  |
| 10 | FOrgAmountOLD | 源单携带可借款金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FOrgAmount | 分配到源单的借款金额 | decimal(23,10) | 23 | ✓ |  |

### 375. `T_ER_ExpenseTransfer` — T_ER_ExpenseTransfer(费用转移)

- 字段 **34** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | ID | int | - | ✓ | PK |
| 2 | FBillTypeID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FBillNo | 单据编码 | nvarchar(80) | 80 | ✓ |  |
| 4 | FCurrencyID | 币别 | int | - | ✓ |  |
| 5 | FOrgID | 转出组织 | int | - | ✓ |  |
| 6 | FDeptID | 转出部门 | int | - | ✓ |  |
| 7 | FStaffID | 经手人 | int | - | ✓ |  |
| 8 | FExpenseItemID | 费用项目 | int | - | ✓ |  |
| 9 | FProductID | 承担产品 | int | - |  |  |
| 10 | FOrgAmountSum | 转移金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 11 | FLocCurrencyID | 本位币 | int | - | ✓ |  |
| 12 | FLocAmountSum | 转移金额(本位币) | decimal(23,10) | 23 | ✓ |  |
| 13 | FDate | 转移日期 | datetime | - |  |  |
| 14 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 15 | FCREATORID | 创建人 | int | - | ✓ |  |
| 16 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 17 | FMODIFIERID | 修改人 | int | - |  |  |
| 18 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 19 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 20 | FCANCELLERID | 作废人内码 | int | - |  |  |
| 21 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 22 | FAPPROVERID | 审核人 | int | - |  |  |
| 23 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 24 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 25 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 26 | FExchangeTypeID | 汇率类型 | int | - | ✓ |  |
| 27 | FExchangeRate | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 28 | FIOSBIZTYPEID | 跨组织业务类型 | int | - |  |  |
| 29 | FSourceType | 源单业务类型 | char(1) | 1 | ✓ |  |
| 30 | FRELATEAMOUNT | 下推金额 | decimal(23,10) | 23 | ✓ |  |
| 31 | FReimbAmount | 已报销金额 | decimal(23,10) | 23 |  |  |
| 32 | FReason | FReason | nvarchar(500) | 500 |  |  |
| 33 | FSCANPOINT | 扫描点 | int | - | ✓ |  |
| 34 | FSHOWLOCINFO | 显示本位币信息 | char(1) | 1 | ✓ |  |

### 376. `T_ER_ExpenseTransferEntry` — T_ER_ExpenseTransferEntry(费用转移分录)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主表ID | int | - | ✓ | PK |
| 2 | FEntryBillNo | 分录编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FEntryID | 分录ID | int | - | ✓ |  |
| 5 | FToOrgID | 转入组织ID | int | - | ✓ |  |
| 6 | FToDeptID | 转入部门ID | int | - | ✓ |  |
| 7 | FToStaffID | 转入经手人 | int | - | ✓ |  |
| 8 | FToExpenseItemID | 转入费用项目 | int | - | ✓ |  |
| 9 | FToProductID | 转入承担产品 | int | - |  |  |
| 10 | FTOCONTACTUNITTYPE | 转入往来单位类型 | varchar(36) | 36 | ✓ |  |
| 11 | FTOCONTACTUNIT | 转入往来单位 | int | - | ✓ |  |
| 12 | FToOrgAmount | 转移金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 13 | FToLocalCurrID | 本位币 | int | - | ✓ |  |
| 14 | FToLocalAmount | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FToExchangeTypeID | 汇率类型 | int | - | ✓ |  |
| 16 | FToExchangeRate | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 17 | FFromLocalAmount | 转出本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FRemark | FRemark | nvarchar(255) | 255 |  |  |

### 377. `T_ER_ExpenseTransferSource` — T_ER_ExpenseTransferSource(费用转移单源单)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FEntryID | FEntryID | int | - | ✓ |  |
| 3 | FSourceBillType | 源单类型 | varchar(36) | 36 | ✓ |  |
| 4 | FSourceBillNo | 源单编码 | nvarchar(80) | 80 | ✓ |  |
| 5 | FSOURCEENTRYID | FSOURCEENTRYID | int | - |  |  |
| 6 | FSRCEXPITEMID | FSRCEXPITEMID | int | - |  |  |
| 7 | FSRCAMOUNT | FSRCAMOUNT | decimal(23,10) | 23 |  |  |
| 8 | FREALAMOUNT | FREALAMOUNT | decimal(23,10) | 23 |  |  |
| 9 | FSRCToOrgID | 转入组织ID | int | - |  |  |
| 10 | FSRCToDeptID | 转入部门ID | int | - |  |  |
| 11 | FSRCToStaffID | 转入经手人 | int | - |  |  |
| 12 | FSRCToProductID | 转入承担产品 | int | - |  |  |
| 13 | FSRCTOCONTACTUNITTYPE | 转入往来单位类型 | varchar(36) | 36 |  |  |
| 14 | FSRCTOCONTACTUNIT | 转入往来单位 | int | - |  |  |
| 15 | FSRCRemark | FRemark | nvarchar(255) | 255 |  |  |

### 378. `T_ER_ExpenseTransferSource_LK` — T_ER_ExpenseTransferSource_LK（费用转移下推关联表）

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLINKID | 主键ID | int | - | ✓ |  |
| 2 | FSTABLEID | 表名ID | int | - |  |  |
| 3 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 4 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | FEntryID | 单据分录ID | int | - | ✓ |  |
| 6 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 7 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 8 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 9 | FSTABLENAME | 源单表名 | varchar(30) | 30 | ✓ |  |
| 10 | FREALAMOUNTOld | 源单携带的原始值 | decimal(23,10) | 23 | ✓ |  |
| 11 | FREALAMOUNT | 分配到源单的值 | decimal(23,10) | 23 | ✓ |  |

### 379. `T_ER_HISBORROW` — T_ER_HISBORROW（历史借款余额录入表头）

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 4 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 5 | FORGID | 申请组织 | int | - | ✓ |  |
| 6 | FLocCurrencyID | 本位币 | int | - | ✓ |  |
| 7 | FEXCHANGETYPEID | 汇率类型 | int | - | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 10 | FMODIFIERID | 修改人 | int | - |  |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FAPPROVERID | 审核人 | int | - |  |  |
| 13 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 14 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 15 | FCANCELLERID | 作废人内码 | int | - |  |  |
| 16 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 17 | FPAYORGID | 付款组织 | int | - | ✓ |  |

### 380. `T_ER_HISBORROWENTRY` — T_ER_HISBORROWENTRY（历史借款余额录入表体）

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FBORROWDATE | 借款日期 | datetime | - |  |  |
| 5 | FENDDATE | 预计还款日期 | datetime | - |  |  |
| 6 | FEXPENSEITEMID | 费用项目 | int | - | ✓ |  |
| 7 | FBORROWERID | 借款人 | int | - | ✓ |  |
| 8 | FBORROWDEPTID | 借款部门 | int | - | ✓ |  |
| 9 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 10 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 11 | FORGAMOUNT | 历史借款余额(原币) | decimal(23, 10) | 23 |  |  |
| 12 | FLOCAMOUNT | 历史借款余额(本位币) | decimal(23, 10) | 23 |  |  |
| 13 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 14 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 15 | FWRITTENOFFSTATUS | 核销状态 | char(1) | 1 | ✓ |  |
| 16 | FWRITTENOFFAMOUNT | 已核销金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FRELATEAMOUNT | 下推金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FRefundAmount | 已退款金额 | decimal(23,10) | 23 |  |  |
| 19 | FReimbAmount | 已报销金额 | decimal(23,10) | 23 |  |  |
| 20 | FOffsetAmount | 冲销金额 | decimal(23,10) | 23 |  |  |
| 21 | FTurnoverAmount | 借款余额 | decimal(23,10) | 23 |  |  |
| 22 | FREASON | 事由 | nvarchar(255) | 255 |  |  |
| 23 | FAUTOMATCHAMOUNT | 匹配核销金额 | decimal(23,10) | 23 | ✓ |  |

### 381. `T_ER_INVANDEXPMAPPING` — T_ER_INVANDEXPMAPPING(发票与费用项目对应设置)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FMASTERID | 组织隔离字段 | int | - | ✓ |  |
| 3 | FNUMBER | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 5 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 6 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 7 | FCREATORID | 创建人 | int | - | ✓ |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FINVOICETYPE | 发票类型映射内码 | int | - | ✓ |  |
| 11 | FTAXCLASSIFY | 税收分类内码 | int | - | ✓ |  |
| 12 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 13 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 14 | FFORBIDERID | 禁用人 | int | - | ✓ |  |
| 15 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 16 | FTRAVELTYPE | 差旅费类型内码 | int | - | ✓ |  |
| 17 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 18 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 19 | FTAXCODE | 税收分类编码 | nvarchar(50) | 50 | ✓ |  |
| 20 | FPARENTCODE | 税收分类上级编码 | nvarchar(50) | 50 | ✓ |  |
| 21 | FEXPID | 费用项目 | int | - | ✓ |  |

### 382. `T_ER_INVANDEXPMAPPING_L` — T_ER_INVANDEXPMAPPING_L(发票与费用项目对应设置多语言)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 发票与费用项目对应设置内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 6 | FINVCOMPANY | 开票公司 | nvarchar(80) | 80 | ✓ |  |

### 383. `T_ER_INVTYPEMAPPING` — T_ER_INVTYPEMAPPING(发票类型映射)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FCLOUDINVTYPE | 发票云发票类型 | varchar(10) | 10 | ✓ |  |
| 10 | FINVOICETYPE | 报销单发票类型 | varchar(20) | 20 | ✓ |  |
| 11 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 12 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 13 | FFORBIDERID | 禁用人 | int | - | ✓ |  |
| 14 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 15 | FISSYSPRESET | 系统预置 | char(1) | 1 | ✓ |  |
| 16 | FISBRINGRATE | 是否携带税率 | char(1) | 1 | ✓ |  |

### 384. `T_ER_INVTYPEMAPPING_L` — T_ER_INVTYPEMAPPING_L(发票类型映射多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 发票类型映射内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 385. `T_ER_MBREIMBCFG` — T_ER_MBREIMBCFG(掌上报销自定义字段设置)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | varchar(30) | 30 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(30) | 30 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 5 | FFORBIDSTATUS | 禁止状态 | char(1) | 1 | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |

### 386. `T_ER_MBREIMBCFGENTRY` — T_ER_MBREIMBCFGENTRY(掌上报销自定义字段设置分录)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FFIELDKEY | 字段标识 | varchar(30) | 30 | ✓ |  |
| 5 | FISSHOWONWHENEDIT | 新增修改可见 | char(1) | 1 | ✓ |  |
| 6 | FISSHOWWHENVIEW | 查看可见 | char(1) | 1 | ✓ |  |
| 7 | FISSYSDEFAULT | 系统预置 | char(1) | 1 | ✓ |  |
| 8 | FISSHOWFORFOLD | 折叠时显示 | char(1) | 1 | ✓ |  |

### 387. `T_ER_MBREIMBCFGV3ENTRY` — T_ER_MBREIMBCFGV3ENTRY(新版掌上报销自定义字段设置分录)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FFIELDKEY | 字段标识 | varchar(30) | 30 | ✓ |  |
| 5 | FFIELDVISIBLE | 可见性 | varchar(50) | 50 | ✓ |  |

### 388. `T_ER_MBREIMBCFG_L` — T_ER_MBREIMBCFG_L(掌上报销自定义字段设置多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 389. `T_ER_MatchAdjust` — T_ER_MatchAdjust

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 4 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 5 | FSETTLEORGID | 结算组织内码 | int | - | ✓ |  |
| 6 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 7 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 8 | FLOCALCURRID | 本位币 | int | - | ✓ |  |
| 9 | FIsSameOrg | 是否相同组织 | char(1) | 1 |  |  |
| 10 | FPAYORGID | 收付组织内码 | int | - | ✓ |  |

### 390. `T_ER_MatchAdjustEntry` — T_ER_MatchAdjustEntry

- 字段 **28** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FSRCDATE | 业务日期 | datetime | - |  |  |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSOURCETYPE | 源单类型 | varchar(50) | 50 | ✓ |  |
| 5 | FSRCBILLID | 源单内码 | int | - | ✓ |  |
| 6 | FSRCBILLNO | 源单编号 | nvarchar(80) | 80 | ✓ |  |
| 7 | FSRCROWID | 源单行内码 | int | - | ✓ |  |
| 8 | FSRCSEQ | 源单行号 | int | - | ✓ |  |
| 9 | FPURPOSEID | 付款用途 | int | - | ✓ |  |
| 10 | FEXCHANGETYPE | 汇率类型内码 | int | - | ✓ |  |
| 11 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 13 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 14 | FBUSINESSGROUPID | 业务组内码 | int | - | ✓ |  |
| 15 | FBUSINESSDEPTID | 业务部门内码 | int | - | ✓ |  |
| 16 | FBUSINESSERID | 业务员内码 | int | - | ✓ |  |
| 17 | FBUSINESSORGID | 业务组织内码 | int | - | ✓ |  |
| 18 | FMatchAMOUNTFOR | 核销金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FMATCHAMOUNT | 核销本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FMatchType | 核销种类 | char(1) | 1 | ✓ |  |
| 21 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 22 | FOTHERCONTACTUNIT | 其他往来单位名称 | varchar(100) | 100 |  |  |
| 23 | FACCTSYSTEMID | 核算体系 | int | - | ✓ |  |
| 24 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 25 | FExpenseOrgID | 费用承担组织 | int | - | ✓ |  |
| 26 | FExpenseDeptID | 费用承担部门 | int | - | ✓ |  |
| 27 | FExpenseItemID | 费用项目 | int | - |  |  |
| 28 | FMATCHFAG | 匹配标识 | VARCHAR(36) | 36 |  |  |

### 391. `T_ER_MatchLog` — T_ER_MatchLog

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMatchFieldName | 核销字段 | varchar(30) | 30 | ✓ |  |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FID | 内码 | int | - | ✓ | PK |
| 4 | FVERIFYSEQ | 顺序序号 | int | - | ✓ |  |
| 5 | FVERIFIERID | 核销人 | int | - | ✓ |  |
| 6 | FVERIFYDATE | 核销日期 | datetime | - |  |  |
| 7 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 8 | FIsActivation | 是否生效 | char(1) | 1 | ✓ |  |
| 9 | FIsJoinMatch | 是否为关联核销 | char(1) | 1 | ✓ |  |
| 10 | FISCLEARINNER | 内部清理 | char(1) | 1 | ✓ |  |
| 11 | FCOMPUTEID | 计算任务 | varchar(120) | 120 | ✓ |  |
| 12 | FJoinInfo | 关联信息 | varchar(36) | 36 | ✓ |  |
| 13 | FREPORTDATE | 账龄报表取数用日期 | datetime | - |  |  |

### 392. `T_ER_MatchLogEntry` — T_ER_MatchLogEntry

- 字段 **41** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FID | 核销表内码 | int | - | ✓ | PK |
| 3 | FVERIFYSUBSEQ | 顺序号 | int | - | ✓ |  |
| 4 | FSOURCETYPEID | 源单据类型 | varchar(36) | 36 | ✓ |  |
| 5 | FSourceFromId | 源业务对象 | varchar(36) | 36 | ✓ |  |
| 6 | FSRCBILLNO | 源单据编号 | nvarchar(80) | 80 |  |  |
| 7 | FSRCBILLID | 源单据内码 | int | - | ✓ |  |
| 8 | FSRCSEQ | 源单据分录序号 | int | - | ✓ |  |
| 9 | FSRCEntryId | 源单据分录ID | int | - | ✓ |  |
| 10 | FTargetTypeId | 目标单据类型 | varchar(36) | 36 | ✓ |  |
| 11 | FTargetFromId | 目标业务对象 | varchar(36) | 36 | ✓ |  |
| 12 | FTargetBillNO | 目标单据编号 | nvarchar(80) | 80 |  |  |
| 13 | FTargetBillID | 目标单据内码 | int | - | ✓ |  |
| 14 | FTargetSEQ | 目标明细序号 | int | - | ✓ |  |
| 15 | FTargetEntryId | 目标单分录内码 | int | - | ✓ |  |
| 16 | FBillConfigId | 核销借贷单据配置内码 | int | - | ✓ |  |
| 17 | FCONTACTUNITTYPE | 往来单位类别 | varchar(36) | 36 |  |  |
| 18 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 19 | FOTHERCONTACTUNIT | 其他往来单位 | varchar(100) | 100 | ✓ |  |
| 20 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 21 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 22 | FSETTLEORGID | 费用承担组织 | int | - | ✓ |  |
| 23 | FExpenseDeptID | 费用承担部门 | int | - |  |  |
| 24 | FPURPOSEID | 收付款用途 | int | - | ✓ |  |
| 25 | FBUSINESSORGID | 业务组织 | int | - | ✓ |  |
| 26 | FBUSINESSDEPTID | 业务部门 | int | - | ✓ |  |
| 27 | FBUSINESSGROUPID | 业务组 | int | - | ✓ |  |
| 28 | FBUSINESSERID | 业务员 | int | - | ✓ |  |
| 29 | FSRCDATE | 业务日期 | datetime | - |  |  |
| 30 | FAMOUNTFOR | 金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 31 | FCURWRITTENOFFAMOUNTFOR | 本次核销金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 32 | FWRITTENOFFAMOUNTFOR | 已核销金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 33 | FNOTWRITTENOFFAMOUNTFOR | 未核销金额(原币) | decimal(23,10) | 23 | ✓ |  |
| 34 | FEXCHANGETYPE | 汇率类型内码 | int | - | ✓ |  |
| 35 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 36 | FLOCALCURRID | 本位币 | int | - | ✓ |  |
| 37 | FIsWriteAmount | 是否需要反写 | char(1) | 1 | ✓ |  |
| 38 | FIsAdiBill | 是否产生调整单 | char(1) | 1 |  |  |
| 39 | FPAYORGID | 收付组织 | int | - | ✓ |  |
| 40 | FOtherPayBillNumber | 其他应付单编码 | varchar(80) | 80 |  |  |
| 41 | FExpenseItemID | 费用项目 | int | - |  |  |

### 393. `T_ER_MatchScheme` — T_ER_MatchScheme(核销方案)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMatchSchemeID | FID | int | - | ✓ |  |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FMatchType | 核销类型 | char(1) | 1 | ✓ |  |
| 4 | FDateOrderBy | 核销顺序 | char(1) | 1 | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 10 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 11 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 12 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 13 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 14 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 15 | FIsDefaultScheme | 是否为默认方案 | char(1) | 1 |  |  |

### 394. `T_ER_MatchSchemeEntry` — T_ER_MatchSchemeEntry

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FMatchSchemeID | 内码 | int | - | ✓ |  |
| 3 | FSeqId | 序号 | varchar(30) | 30 | ✓ |  |
| 4 | FIsAllow | 是否允许 | char(1) | 1 | ✓ |  |
| 5 | FIsAllowEdit | 是否允许修改 | char(1) | 1 | ✓ |  |
| 6 | FMATCHBILLID | 核销单据内码 | int | - | ✓ |  |

### 395. `T_ER_MatchSchemeField` — T_ER_MatchSchemeField

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FMatchSchemeID | 内码 | int | - | ✓ |  |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FFieldId | 字段 | int | - | ✓ |  |
| 5 | FMustMatch | 是否匹配 | char(1) | 1 | ✓ |  |

### 396. `T_ER_MatchScheme_L` — T_ER_MatchScheme_L

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 3 | FMatchSchemeID | 核销方案内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 397. `T_ER_MatchUpdate` — T_ER_MatchUpdate

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailID | FDetailID | int | - | ✓ |  |
| 2 | FEntryID | FEntryID | int | - | ✓ |  |
| 3 | FUpdateTable | FUpdateTable | varchar(80) | 80 | ✓ |  |
| 4 | FUpdateField | FUpdateField | varchar(80) | 80 | ✓ |  |
| 5 | FUpdatePKField | FUpdatePKField | varchar(80) | 80 | ✓ |  |
| 6 | FUpdatePKID | FUpdatePKID | int | - | ✓ |  |
| 7 | FUpdateValue | FUpdateValue | decimal(23,10) | 23 | ✓ |  |

### 398. `T_ER_MobileMenu` — T_ER_MobileMenu（移动报销菜单）

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FBillType | 单据类型 | char(1) | 1 | ✓ |  |
| 4 | FReimbMenu | 对应的报销菜单 | int | - | ✓ |  |
| 5 | FIssue | 发布状态 | char(1) | 1 | ✓ |  |
| 6 | FIsSystemPreset | 系统预置 | char(1) | 1 | ✓ |  |
| 7 | FCREATORID | 创建人 | int | - | ✓ |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 9 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 10 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 11 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 12 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |

### 399. `T_ER_MobileMenuEntry` — T_ER_MobileMenuEntry（移动报销菜单）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录主键 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FExpenseItem | 费用项目 | int | - | ✓ |  |
| 4 | FIsDefaultValue | 是否默认值 | char(1) | 1 | ✓ |  |

### 400. `T_ER_MobileMenu_L` — T_ER_MobileMenu_L

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 主表主键 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDescription | 描述 | nvarchar(255) | 255 | ✓ |  |

### 401. `T_ER_RECINVENTRY` — T_ER_RECINVENTRY(费用报销收票信息)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FRECINV | 收票单内码 | int | - | ✓ |  |
| 5 | FISFROMSRCBILL | 是否从源单携带 | char(1) | 1 | ✓ |  |

### 402. `T_ER_StartSystemDate` — T_ER_StartSystemDate(系统启用日期)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FOrgID | 组织内码 | int | - | ✓ |  |
| 3 | FStartDate | 启用日期 | datetime | - |  |  |
| 4 | FStartStatus | 启用状态 | char(1) | 1 | ✓ |  |
| 5 | FEndInitStatus | 结束初始化状态 | char(1) | 1 | ✓ |  |
| 6 | FEndInitDate | 结束初始化日期 | datetime | - |  |  |

### 403. `T_ER_TRAVELTYPE` — T_ER_TRAVELTYPE(差旅费类型)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FTAXRATE | 默认抵扣税率% | decimal(19,6) | 19 | ✓ |  |
| 10 | FDEDUCTIONTYPE | 抵扣类型 | char(1) | 1 | ✓ |  |
| 11 | FEFFECTIVEDATE | 税率生效日期 | datetime | - |  |  |
| 12 | FEXPIRYDATE | 税率失效日期 | datetime | - |  |  |
| 13 | FREALNAME | 默认实名 | char(1) | 1 | ✓ |  |
| 14 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 15 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 16 | FFORBIDERID | 禁用人 | int | - | ✓ |  |
| 17 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 18 | FISSYSPRESET | 系统预置 | char(1) | 1 | ✓ |  |

### 404. `T_ER_TRAVELTYPE_L` — T_ER_TRAVELTYPE_L(差旅费类型多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 差旅费类型内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 差旅费类型名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 405. `T_FA_BALANCE` — T_FA_BALANCE(固定资产余额表)

- 字段 **38** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FIsNewRec | 是否最新期间 | char(1) | 1 | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FASSETID | 固定资产内码 | int | - | ✓ |  |
| 4 | FACCTPOLICYID | 会计政策ID | int | - | ✓ |  |
| 5 | FOwnerOrgID | 货主组织ID | int | - | ✓ |  |
| 6 | Fyear | 当期年度 | int | - | ✓ |  |
| 7 | FPeriod | 当期期间 | int | - | ✓ |  |
| 8 | FOrgValP | 期初原值 | decimal(23,10) | 23 | ✓ |  |
| 9 | FOrgValInc | 原值调增 | decimal(23,10) | 23 | ✓ |  |
| 10 | FOrgValDec | 原值调减 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDecPreP | 期初减值准备 | decimal(23,10) | 23 | ✓ |  |
| 12 | FDecPreInc | 减值准备调增 | decimal(23,10) | 23 | ✓ |  |
| 13 | FDecPreDec | 减值准备调减 | decimal(23,10) | 23 | ✓ |  |
| 14 | FAccumDeprP | 期初累计折旧 | decimal(23,10) | 23 | ✓ |  |
| 15 | FAccumDeprInc | 累计折旧调增 | decimal(23,10) | 23 | ✓ |  |
| 16 | FAccumDeprDec | 累计折旧调减 | decimal(23,10) | 23 | ✓ |  |
| 17 | FShouldDeprBak | 本期应提折旧额备份 | decimal(23,10) | 23 |  |  |
| 18 | FShouldDepr | 本期应提折旧额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FDepr | 本期计提折旧额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FDeprRate | 本期计提折旧率 | decimal(23,10) | 23 | ✓ |  |
| 21 | FDeprPeriods | 已提折旧期间 | int | - | ✓ |  |
| 22 | FDeprRemain | 剩余未折旧额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FYtdDecPreInc | 本年减值准备调增 | decimal(23,10) | 23 | ✓ |  |
| 24 | FYtdDecPreDec | 本年减值准备调减 | decimal(23,10) | 23 | ✓ |  |
| 25 | FYtdDeprInc | 本年累计折旧调增 | decimal(23,10) | 23 | ✓ |  |
| 26 | FYtdDeprDec | 本年累计折旧调减 | decimal(23,10) | 23 | ✓ |  |
| 27 | FYtdOrgValInc | 本年原值累计调增 | decimal(23,10) | 23 | ✓ |  |
| 28 | FYtdOrgValDec | 本年原值累计调减 | decimal(23,10) | 23 | ✓ |  |
| 29 | FLastAltDate | 最后一次变动日期 | datetime | - |  |  |
| 30 | FAssetCurStatus | 卡片当前状态 | char(1) | 1 | ✓ |  |
| 31 | FYtdDeprPeriod | 年初折旧期间 | decimal(23,10) | 23 |  |  |
| 32 | FIsNextFirstPeriod | 是否新折旧年度第一期 | char(1) | 1 |  |  |
| 33 | FMainID | 表头ID | int | - |  |  |
| 34 | FCurYearDepr | 本年累计折旧 | decimal(23,10) | 23 | ✓ |  |
| 35 | FCurOperation | 当前业务操作 | char(1) | 1 |  |  |
| 36 | FCurOperationBillNo | 当前业务操作单据编号 | nvarchar(80) | 80 |  |  |
| 37 | FDeprWorkLoad | 已折旧工作量 | decimal(23,10) | 23 | ✓ |  |
| 38 | FYearPeriod | 年期 | int | - |  |  |

### 406. `T_FA_CARDDETAIL_LK` — T_FA_CARDDETAIL_LK(资产卡片关联表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FLINKID | 主键ID | int | - | ✓ |  |
| 3 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 4 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 5 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 6 | FSTABLEID | 表名ID | int | - | ✓ |  |
| 7 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 8 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 9 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |
| 10 | FDETAILQUANTITYOLD | 源单携带的原始值 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDETAILQUANTITY | 分配到源单的值 | decimal(23,10) | 23 | ✓ |  |

### 407. `T_FA_CARDVCHINFO` — T_FA_CARDVCHINFO(资产卡片凭证信息)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | int | - | ✓ | PK |
| 2 | FALTERID | 卡片内码 | int | - | ✓ |  |
| 3 | FVCHACCTPOLICYID | 会计政策ID | int | - | ✓ |  |
| 4 | FVCHCURRENCYID | 币别ID | int | - | ✓ |  |
| 5 | FVCHQTY | 资产数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FVCHUSEDDEPTID | 使用部门ID | int | - | ✓ |  |
| 7 | FVCHRATIO | 分配比例 | decimal(23,10) | 23 | ✓ |  |
| 8 | FVCHCOSTITEMID | 费用项目ID | int | - | ✓ |  |
| 9 | FVCHORGVAL | 分配原值 | decimal(23,10) | 23 | ✓ |  |
| 10 | FVCHACCUMDEPR | 分配累计折旧 | decimal(23,10) | 23 | ✓ |  |
| 11 | FVCHRSDVAL | 分配残值 | decimal(23,10) | 23 | ✓ |  |
| 12 | FVCHASSETNO | 资产编码 | varchar(80) | 80 | ✓ |  |
| 13 | FSEQ | 序号 | int | - | ✓ |  |
| 14 | FVCHDEDUCTTAX | 可抵扣税额 | decimal(23,10) | 23 | ✓ |  |

### 408. `T_FA_CHANGEENTRY` — T_FA_CHANGEENTRY(资产变更分录表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主表外键 | bigint | - | ✓ | PK |
| 2 | FCARDENTRYID | 主键 | bigint | - | ✓ |  |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FALTERID | 变更前ID | bigint | - | ✓ |  |
| 5 | FAFTERALTERID | 变更后ID | bigint | - | ✓ |  |

### 409. `T_FA_CHANGEOBJ_L` — T_FA_CHANGEOBJ_L(资产变更单_实物信息多语言)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FEntryID | 附属设备内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FPRELOCALITY | 产地(变动前) | nvarchar(80) | 80 |  |  |
| 5 | FLOCALITY | 产地(变动后) | nvarchar(80) | 80 |  |  |
| 6 | FPREMANUFACTURER | 制造商(变动前) | nvarchar(80) | 80 |  |  |
| 7 | FMANUFACTURER | 制造商(变动后) | nvarchar(80) | 80 |  |  |
| 8 | FPREREMARK | 备注(变动前) | nvarchar(255) | 255 |  |  |
| 9 | FREMARK | 备注(变动后) | nvarchar(255) | 255 |  |  |

### 410. `T_FA_CHANGEREC` — T_FA_CHANGEREC(资产变更记录)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FChangeSeq | 变更批次 | int | - | ✓ |  |
| 3 | FOldAlterID | 资产变更前ID | int | - | ✓ |  |
| 4 | FNewAlterID | 资产变更后ID | int | - | ✓ |  |
| 5 | FTableName | 变更表名 | varchar(80) | 80 | ✓ |  |
| 6 | FFieldName | 变更字段 | varchar(255) | 255 | ✓ |  |
| 7 | FChangeType | 变更类型 | char(1) | 1 | ✓ |  |
| 8 | FSourceID | 关联单据内码 | int | - |  |  |
| 9 | FCREATORID | 创建人 | int | - |  |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |

### 411. `T_FA_CHANGEREC_L` — T_FA_CHANGEREC_L(变更记录多语言)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 变更记录内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(1000) | 1000 |  |  |
| 5 | FOldContent | 变更前内容 | nvarchar(1000) | 1000 |  |  |
| 6 | FNewContent | 变更后内容 | nvarchar(1000) | 1000 |  |  |

### 412. `T_FA_CHANGEVCHINFO` — T_FA_CHANGEVCHINFO（资产处置凭证资料）

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据头内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 主键 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FVCHACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 5 | FVCHCURRENCYID | 币别 | int | - | ✓ |  |
| 6 | FVCHASSETNO | 资产编码 | varchar(80) | 80 | ✓ |  |
| 7 | FVCHQTY | 资产数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FPREVCHALLOCRATIO | 变更前分配比例 | decimal(23,10) | 23 | ✓ |  |
| 9 | FPREVCHORGVAL | 变更前资产原值 | decimal(23,10) | 23 | ✓ |  |
| 10 | FPREVCHACCUMDEPR | 变更前累计折旧 | decimal(23,10) | 23 | ✓ |  |
| 11 | FPREVCHACCUMDEVALUE | 变更前累计减值准备 | decimal(23,10) | 23 | ✓ |  |
| 12 | FPREVCHRESIDUALVALUE | 变更前预计残值 | decimal(23,10) | 23 | ✓ |  |
| 13 | FPREVCHUSEDEPTID | 变更前使用部门 | int | - | ✓ |  |
| 14 | FPREVCHALLOCCOSTITEMID | 变更前费用项目 | int | - | ✓ |  |
| 15 | FVCHALLOCRATIO | 变更后分配比例 | decimal(23,10) | 23 | ✓ |  |
| 16 | FVCHORGVAL | 变更后资产原值 | decimal(23,10) | 23 | ✓ |  |
| 17 | FVCHACCUMDEPR | 变更后累计折旧 | decimal(23,10) | 23 | ✓ |  |
| 18 | FVCHACCUMDEVALUE | 变更后累计减值准备 | decimal(23,10) | 23 | ✓ |  |
| 19 | FVCHRESIDUALVALUE | 变更后预计残值 | decimal(23,10) | 23 | ✓ |  |
| 20 | FVCHUSEDEPTID | 变更后使用部门 | int | - | ✓ |  |
| 21 | FVCHALLOCCOSTITEMID | 变更后费用项目 | int | - | ✓ |  |
| 22 | FVCHORVDIFF | 原值变更差额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FVCHACCUMDEVALUEDIFF | 减值准备变更差额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FCARDENTRYID | 分录外键 | bigint | - | ✓ |  |

### 413. `T_FA_CLOSEDATE` — T_FA_CLOSEDATE(结账日期记录表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTPOLICYID | 政策ID | int | - | ✓ |  |
| 2 | FOWNERORGID | 货主组织ID | int | - | ✓ |  |
| 3 | FYEAR | 年 | int | - | ✓ |  |
| 4 | FPERIOD | 期间 | int | - | ✓ |  |
| 5 | FDATE | 结账日期 | datetime | - |  |  |

### 414. `T_FA_CODERULE` — T_FA_CODERULE(卡片编码规则)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCodeRule | 编码规则 | nvarchar(100) | 100 | ✓ |  |
| 2 | FMax | 当前最大值 | int | - | ✓ |  |
| 3 | FCodeKey | 标志 | varchar(100) | 100 | ✓ |  |

### 415. `T_FA_COUNTINGRPTENTRY_LK` — T_FA_COUNTINGRPTENTRY_LK(资产盘点表关联表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 盘点表分录内码 | int | - | ✓ | PK |
| 2 | FLINKID | 主键ID | int | - | ✓ |  |
| 3 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 4 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 5 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 6 | FSTABLEID | 表名ID | int | - | ✓ |  |
| 7 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 8 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 9 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |

### 416. `T_FA_COUNTINGSHEETENTRY_LK` — T_FA_COUNTINGSHEETENTRY_LK(盘盈盘亏单关联表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 盘盈单分录内码 | int | - | ✓ | PK |
| 2 | FLINKID | 主键ID | int | - | ✓ |  |
| 3 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 4 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 5 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 6 | FSTABLEID | 表名ID | int | - | ✓ |  |
| 7 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 8 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 9 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |

### 417. `T_FA_DELIVERYASSET_LK` — T_FA_DELIVERYASSET_LK(资产调出单关联表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 调出分录内码 | int | - | ✓ | PK |
| 2 | FLINKID | 主键ID | int | - | ✓ |  |
| 3 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 4 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 5 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 6 | FSTABLEID | 表名ID | int | - | ✓ |  |
| 7 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 8 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 9 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |

### 418. `T_FA_DEPREXCEPTION` — T_FA_DEPREXCEPTION(折旧异常记录)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FOwnerOrgID | 货主组织ID | int | - |  |  |
| 2 | FAcctpolicyid | 会计政策ID | int | - |  |  |
| 3 | FYear | 年度 | int | - |  |  |
| 4 | FPeriod | 期间 | int | - |  |  |
| 5 | FAssetTypeID | 资产类别内码 | int | - |  |  |
| 6 | FAlterID | 卡片变动内码 | int | - |  |  |
| 7 | FNumber | 卡片编码 | varchar(80) | 80 |  |  |
| 8 | FID | 内码 | int | - | ✓ | PK |
| 9 | FBILLNO | 记录编码 | nvarchar(30) | 30 |  |  |
| 10 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 11 | FErrorDescription | 异常原因 | nvarchar(255) | 255 |  |  |
| 12 | FYearPeriod | 当前年期 | nvarchar(30) | 30 |  |  |

### 419. `T_FA_DISPOSALENTRY_LK` — T_FA_DISPOSALENTRY_LK(资产处置单关联表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 处置单分录内码 | int | - | ✓ | PK |
| 2 | FLINKID | 主键ID | int | - | ✓ |  |
| 3 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 4 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 5 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 6 | FSTABLEID | 表名ID | int | - | ✓ |  |
| 7 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 8 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 9 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |

### 420. `T_FA_DISPOSALVCH` — T_FA_DISPOSALVCH（资产处理凭证资料表）

- 字段 **25** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 财务页签外键 | int | - | ✓ | PK |
| 2 | FID | 主键 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FVCHDEALCURRENCYID | 处置币别 | int | - | ✓ |  |
| 5 | FVCHCLEANCOST | 清理费用 | decimal(23,10) | 23 | ✓ |  |
| 6 | FVCHRESIDUALINCOME | 残值收入 | decimal(23,10) | 23 | ✓ |  |
| 7 | FVCHACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 8 | FVCHCURRENCYID | 币别 | int | - | ✓ |  |
| 9 | FVCHORIGINALAMOUNT | 处置原值 | decimal(23,10) | 23 | ✓ |  |
| 10 | FVCHACCUMDEPR | 处置累计折旧 | decimal(23,10) | 23 | ✓ |  |
| 11 | FVCHRESIDUALVALUE | 处置残值 | decimal(23,10) | 23 | ✓ |  |
| 12 | FVCHACCUMDEVALUE | 处置减值准备 | decimal(23,10) | 23 | ✓ |  |
| 13 | FVCHMANUALDEPR | 手动调整折旧额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FVCHASSETNO | 资产编码 | varchar(80) | 80 | ✓ |  |
| 15 | FVCHQTY | 处置数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FVCHUNITID | 处置数量单位 | int | - | ✓ |  |
| 17 | FVCHUSEDEPTID | 使用部门 | int | - | ✓ |  |
| 18 | FVCHALLOCRATIO | 分配比例 | decimal(23,10) | 23 | ✓ |  |
| 19 | FVCHDISPCURRTYPE | 清理费用汇率类型 | int | - | ✓ |  |
| 20 | FVCHDISPEXCHRATE | 清理费用汇率 | decimal(23,10) | 23 | ✓ |  |
| 21 | FVCHLOCDISPOSAL | 清理费用本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 22 | FVCHRESINCCURR | 残值收入币别 | int | - | ✓ |  |
| 23 | FVCHRESINCCURRTYPE | 残值收入汇率类型 | int | - | ✓ |  |
| 24 | FVCHRESINCEXCHRATE | 残值收入汇率 | decimal(23,10) | 23 | ✓ |  |
| 25 | FVCHLOCRESINCOME | 残值收入本位币金额 | decimal(23,10) | 23 | ✓ |  |

### 421. `T_FA_INVENTOWNERORG` — T_FA_INVENTOWNERORG（盘点方案货主组织多选基础资料）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 盘点方案内码 | int | - |  | PK |
| 3 | FOWNERORGID | 货主组织内码 | int | - |  |  |

### 422. `T_FA_INVOICE_L` — T_FA_INVOICE_L(卡片发票多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 发票内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FSUPPLIERNAME | 供应商名称 | nvarchar(255) | 255 |  |  |

### 423. `T_FA_MAINID` — T_FA_MAINID(种子表主表)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |

### 424. `T_FA_MERGESPLIT` — T_FA_MERGESPLIT(拆分合并记录)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FSourceAssetID | 源卡片内码 | int | - | ✓ |  |
| 3 | FAssetID | 目标卡片内码 | int | - | ✓ |  |
| 4 | FSourceAlterID | 源卡片变动内码 | int | - | ✓ |  |
| 5 | FAlterID | 目标卡片变动内码 | int | - | ✓ |  |
| 6 | FRemark | 原因 | nvarchar(255) | 255 |  |  |
| 7 | FOperateType | 操作类型 | char(1) | 1 | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - |  |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FDisposalID | 处置单内码 | int | - | ✓ |  |

### 425. `T_FA_PICKINGENTRY_LK` — T_FA_PICKINGENTRY_LK(资产领用单关联表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 领用单分录内码 | int | - | ✓ | PK |
| 2 | FLINKID | 主键ID | int | - | ✓ |  |
| 3 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 4 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 5 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 6 | FSTABLEID | 表名ID | int | - | ✓ |  |
| 7 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 8 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 9 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |

### 426. `T_FA_RELATION` — T_FA_RELATION(卡片货主政策对应表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FAssetID | 卡片内码 | int | - |  |  |
| 3 | FOwnerOrgID | 货主组织ID | int | - |  |  |
| 4 | FACCTPOLICYID | 会计政策ID | int | - |  |  |

### 427. `T_FA_REQUISITIONENTRY_LK` — T_FA_REQUISITIONENTRY_LK(资产申请单关联表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 申请单分录内码 | int | - | ✓ | PK |
| 2 | FLINKID | 主键ID | int | - | ✓ |  |
| 3 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 4 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 5 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 6 | FSTABLEID | 表名ID | int | - | ✓ |  |
| 7 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 8 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 9 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |

### 428. `T_FIN_DATACOLLECTPARAM` — T_FIN_DATACOLLECTPARAM（财务数据收集参数配置）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FCOLLECTNAME | 数据收集项名 | nvarchar(100) | 100 |  |  |
| 3 | FSTARTDATE | 本次收集开始时间 | datetime | - |  |  |
| 4 | FENDDATE | 本次收集结束时间 | datetime | - |  |  |
| 5 | FTIMESPAN | 时间间隔（天） | int | - |  |  |
| 6 | FENABLE | 是否启用 | char(1) | 1 |  |  |

### 429. `T_FIN_ROBOTPARA` — T_FIN_ROBOTPARA(财务机器人过程信息记录表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FUSERID | 用户ID | bigint | - | ✓ |  |
| 3 | FCODE | 操作代码 | varchar(50) | 50 | ✓ |  |
| 4 | FPARAXML | XML形式的参数 | xml | - |  |  |

### 430. `T_FIN_SCHEDULEINFO` — T_FIN_SCHEDULEINFO（财务后台服务信息表）

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FScheduleId | 后台服务指令 | varchar(100) | 100 | ✓ |  |
| 3 | FBEGINTIME | 服务开始时间 | datetime | - |  |  |
| 4 | FENDTIME | 服务结束时间 | datetime | - |  |  |
| 5 | FSTATUS | 服务状态 | char(1) | 1 | ✓ |  |
| 6 | FUSERID | 服务执行用户 | int | - | ✓ |  |
| 7 | FRESULT | 服务执行结果信息 | nvarchar(500) | 500 | ✓ |  |
| 8 | FSUCCESS | 是否执行成功 | char(1) | 1 | ✓ |  |
| 9 | FProperties | 依赖参数 | ntext | - |  |  |
| 10 | FDIMENSIONID | 核算结果维度内码 | int | - | ✓ |  |
| 11 | FSERVERNAME | 发生服务的机器名 | nvarchar(500) | 500 | ✓ |  |

### 431. `T_GFS_CloseFASetEntry` — T_GFS_CloseFASetEntry(结账流程设置固定资产单据体)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 单据体内码 | int | - | ✓ |  |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FGFSOrgs | 组织 | int | - | ✓ |  |
| 4 | FGFSFAOrgs | 货主组织 | int | - | ✓ |  |
| 5 | FGFSPolicy | 会计政策 | int | - | ✓ |  |
| 6 | FGFSPlanMonth | 计划时间&月份 | nvarchar(20) | 20 | ✓ |  |
| 7 | FGFSPlanDate | 计划时间&日期 | nvarchar(20) | 20 | ✓ |  |
| 8 | FGFSPlanTime | 计划时间&时间 | datetime | - |  |  |
| 9 | FGFSUser | 责任人 | int | - | ✓ |  |

### 432. `T_GL_ACCOUNTBOOKCLOSEDATE` — T_GL_ACCOUNTBOOKCLOSEDATE（结账日期）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FACCOUNTBOOKID | 账簿 | int | - | ✓ |  |
| 3 | FYEAR | 年 | int | - | ✓ |  |
| 4 | FPERIOD | 期间 | int | - | ✓ |  |
| 5 | FDATE | 时间 | datetime | - |  |  |

### 433. `T_GL_ACCTAGEBALANCE` — T_GL_ACCTAGEBALANCE(期初账龄余额表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |
| 3 | FACCOUNTID | 科目内码 | int | - | ✓ |  |
| 4 | FDETAILID | 核算维度内码 | int | - | ✓ |  |
| 5 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 6 | FSEQ | 序号 | int | - | ✓ |  |
| 7 | FBUSDATE | 业务日期 | datetime | - | ✓ |  |
| 8 | FBUSNO | 业务编号 | nvarchar(50) | 50 | ✓ |  |
| 9 | FBEGINBALANCEFOR | 期初原币金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FBEGINBALANCE | 期初本位币余额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FBEGINBASEUNITQTY | 期初单位数量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FBEGINQTY | 期初数量 | decimal(23,10) | 23 | ✓ |  |

### 434. `T_GL_ADDEDTAXBILL` — T_GL_ADDEDTAXBILL(增值税发票单据)

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编码 | varchar(50) | 50 | ✓ |  |
| 3 | FBILLCODE | 发票代码 | varchar(50) | 50 | ✓ |  |
| 4 | FBILLNUMBER | 发票号码 | varchar(50) | 50 | ✓ |  |
| 5 | FDOCUMENTSTATUS | 文档状态 | char(1) | 1 | ✓ |  |
| 6 | FBILLDATE | 开票日期 | datetime | - |  |  |
| 7 | FTEMPLATEID | 模板ID | int | - | ✓ |  |
| 8 | FBIZDATE | 业务日期 | datetime | - |  |  |
| 9 | FBILLTYPE | 票据类型 | char(1) | 1 | ✓ |  |
| 10 | FOCRRESULTID | 扫描识别ID | int | - | ✓ |  |
| 11 | FPAGENUMBER | 联数 | char(1) | 1 | ✓ |  |
| 12 | FBUYERTYPE | 购买方类型 | varchar(36) | 36 | ✓ |  |
| 13 | FBUYER | 购买方 | int | - | ✓ |  |
| 14 | FSUMAMOUNT | 金额合计 | decimal(23,10) | 23 | ✓ |  |
| 15 | FSUMTAX | 税额合计 | decimal(23,10) | 23 | ✓ |  |
| 16 | FALLAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 17 | FSALESTYPE | 销售方类型 | varchar(36) | 36 | ✓ |  |
| 18 | FSALES | 销售方 | int | - | ✓ |  |
| 19 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 20 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 21 | FCREATORID | 创建人 | int | - | ✓ |  |
| 22 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 23 | FACCTORGID | 核算组织 | int | - | ✓ |  |

### 435. `T_GL_ADDEDTAXBILLENTITY` — T_GL_ADDEDTAXBILLENTITY(增值税发票单据单据体)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据头主键 | int | - | ✓ | PK |
| 2 | FENTRYID | 单据体主键 | int | - | ✓ | PK |
| 3 | FTAXITEM | 货物应税劳务或服务 | int | - | ✓ |  |
| 4 | FMODELS | 规格型号 | nvarchar(50) | 50 | ✓ |  |
| 5 | FUNIT | 记录单位 | int | - | ✓ |  |
| 6 | FQUANTITY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 8 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FTAXRATE | 税率 | decimal(23,10) | 23 | ✓ |  |
| 10 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FSUBTOTAL | 价税小计 | decimal(23,10) | 23 | ✓ |  |

### 436. `T_GL_ADDEDTAXOCR` — T_GL_ADDEDTAXOCR(增值税发票识别)

- 字段 **30** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编码 | varchar(50) | 50 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 文档状态 | char(1) | 1 | ✓ |  |
| 4 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 5 | FMODIFYDATE | 修改时间 | datetime | - |  |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 8 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 9 | FSALESNAME | 销售方名称 | nvarchar(255) | 255 | ✓ |  |
| 10 | FBUYERNAME | 购买方名称 | nvarchar(255) | 255 | ✓ |  |
| 11 | FBUYERTAXREGISTERCODE | 购买方纳税人识别号 | nvarchar(255) | 255 | ✓ |  |
| 12 | FSALESTAXREGISTERCODE | 销售方纳税人识别号 | nvarchar(255) | 255 | ✓ |  |
| 13 | FBUYERADDRESSTEL | 购买方地址 | nvarchar(255) | 255 | ✓ |  |
| 14 | FSALESADDRESSTEL | 销售方地址 | nvarchar(255) | 255 | ✓ |  |
| 15 | FSALESBANKANDCODE | 销售方银行账号 | nvarchar(255) | 255 | ✓ |  |
| 16 | FBUYERBANKANDCODE | 购买方银行账号 | nvarchar(255) | 255 | ✓ |  |
| 17 | FBILLCODE | 发票代码 | varchar(50) | 50 | ✓ |  |
| 18 | FBILLNUMBER | 发票号码 | varchar(50) | 50 | ✓ |  |
| 19 | FBILLDATE | 开票日期 | varchar(50) | 50 | ✓ |  |
| 20 | FBILLIMAGE | 票据影像 | image | - |  |  |
| 21 | FREVIEWER | 复核人 | nvarchar(50) | 50 | ✓ |  |
| 22 | FDRAWER | 开票人 | nvarchar(50) | 50 | ✓ |  |
| 23 | FPAYEE | 收款人 | nvarchar(50) | 50 | ✓ |  |
| 24 | FBILLTYPE | 票据类型 | nvarchar(50) | 50 | ✓ |  |
| 25 | FTEMPLATEID | 识别模板 | int | - | ✓ |  |
| 26 | FPAGENUMBER | 联数 | nvarchar(50) | 50 | ✓ |  |
| 27 | FOCRBILLID | 生成的单据ID（用于联查） | int | - | ✓ |  |
| 28 | FISCREATEDBILL | 是否生成单据 | char(1) | 1 | ✓ |  |
| 29 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 30 | FOCRRESULT | 识别结果保存 | nvarchar(2000) | 2000 | ✓ |  |

### 437. `T_GL_ADDEDTAXOCRENTITY` — T_GL_ADDEDTAXOCRENTITY(增值税发票识别单据体)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据头主键 | int | - | ✓ | PK |
| 2 | FENTRYID | 单据体主键 | int | - | ✓ | PK |
| 3 | FTAXITEM | 货物应税劳务或服务 | varchar(255) | 255 | ✓ |  |
| 4 | FMODELS | 规格型号 | varchar(50) | 50 | ✓ |  |
| 5 | FUNIT | 单位 | varchar(50) | 50 | ✓ |  |
| 6 | FQUANTITY | 数量 | varchar(50) | 50 | ✓ |  |
| 7 | FPRICE | 价格 | varchar(50) | 50 | ✓ |  |
| 8 | FAMOUNT | 金额 | varchar(50) | 50 | ✓ |  |
| 9 | FTAXRATE | 税率 | varchar(50) | 50 | ✓ |  |
| 10 | FTAXAMOUNT | 税额 | varchar(50) | 50 | ✓ |  |

### 438. `T_GL_ALLOCATEEXCHANGE` — T_GL_ALLOCATEEXCHANGE（调汇记录表）

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |
| 2 | FYEAR | 年 | int | - | ✓ |  |
| 3 | FPERIOD | 期 | int | - | ✓ |  |
| 4 | FACCOUNTID | 科目内码 | int | - | ✓ |  |
| 5 | FDETAILID | 核算维度组合内码 | int | - | ✓ |  |
| 6 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 7 | FENDBALANCEFOR | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FENDBALANCE | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FDIFFERENCE | 差额 | decimal(23,10) | 23 | ✓ |  |

### 439. `T_GL_AmortizationScheme` — T_GL_AmortizationScheme（摊销、预提模板）

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSCHEMEID | 方案内码 | int | - | ✓ |  |
| 2 | FNUMBER | 编码 | NVARCHAR(80) | 80 | ✓ |  |
| 3 | FISAMORT | 是否摊销方案 | char(1) | 1 | ✓ |  |
| 4 | FACCOUNTBOOKID | 账簿 | int | - | ✓ |  |
| 5 | FVOUCHERGROUPID | 凭证字 | int | - | ✓ |  |
| 6 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 7 | FEXCHANGERATETYPE | 汇率类型 | int | - | ✓ |  |
| 8 | FEXPLANATION | 摘要 | nvarchar(510) | 510 | ✓ |  |
| 9 | FPEDDINGAMORTAMOUNT | 待摊销总额 | DECIMAL(23,10) | 23 | ✓ |  |
| 10 | FAMORTEDAMOUNT | 已摊销总额 | DECIMAL(23,10) | 23 | ✓ |  |
| 11 | FENDBALANCE | 余额 | DECIMAL(23,10) | 23 | ✓ |  |
| 12 | FLASTEXECUTETIME | 执行时间 | datetime | - |  |  |
| 13 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 14 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 15 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 16 | FFORBIDDATE | 禁用时间 | datetime | - |  |  |

### 440. `T_GL_BALANCE` — T_GL_BALANCE（科目余额表）

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |
| 2 | FYear | 年 | int | - | ✓ |  |
| 3 | FPeriod | 期 | int | - | ✓ |  |
| 4 | FAccountID | 科目内码 | int | - | ✓ |  |
| 5 | FDetailID | 核算维度组合内码 | int | - | ✓ |  |
| 6 | FCurrencyID | 币别内码 | int | - | ✓ |  |
| 7 | FBeginBalanceFor | 期初原币金额 | decimal(23,10) | 23 |  |  |
| 8 | FBeginBalance | 期初本位币金额 | decimal(23,10) | 23 |  |  |
| 9 | FDebitFor | 借方原币金额 | decimal(23,10) | 23 |  |  |
| 10 | FDebit | 借方本位币金额 | decimal(23,10) | 23 |  |  |
| 11 | FCreditFor | 贷方原币金额 | decimal(23,10) | 23 |  |  |
| 12 | FCredit | 贷方本位币金额 | decimal(23,10) | 23 |  |  |
| 13 | FYtdDebitFor | 本年累计借方原币金额 | decimal(23,10) | 23 |  |  |
| 14 | FYtdDebit | 本年累计借方本位币金额 | decimal(23,10) | 23 |  |  |
| 15 | FYtdCreditFor | 本年累计贷方原币金额 | decimal(23,10) | 23 |  |  |
| 16 | FYtdCredit | 本年累计贷方本位币金额 | decimal(23,10) | 23 |  |  |
| 17 | FEndBalanceFor | 期末原币金额 | decimal(23,10) | 23 |  |  |
| 18 | FEndBalance | 期末本位币金额 | decimal(23,10) | 23 |  |  |
| 19 | FAdjustPeriod | 调整期 | int | - | ✓ |  |
| 20 | FYearPeriod | 年期 | int | - |  |  |

### 441. `T_GL_BALANCEADJUST` — T_GL_BALANCEADJUST（调整期科目余额表）

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAccountBookId | 账簿内码 | int | - | ✓ |  |
| 2 | FYear | 年 | int | - | ✓ |  |
| 3 | FPeriod | 期 | int | - | ✓ |  |
| 4 | FAccountID | 科目内码 | int | - | ✓ |  |
| 5 | FDetailID | 核算维度组合内码 | int | - | ✓ |  |
| 6 | FCurrencyID | 币别内码 | int | - | ✓ |  |
| 7 | FBeginBalanceFor | 期初原币金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FBeginBalance | 期初本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FDebitFor | 借方原币金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FDebit | 借方本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FCreditFor | 贷方原币金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCredit | 贷方本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FYtdDebitFor | 本年累计借方原币金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FYtdDebit | 本年累计借方本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FYtdCreditFor | 本年累计贷方原币金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FYtdCredit | 本年累计贷方本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FEndBalanceFor | 期末原币金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FEndBalance | 期末本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FAdjustPeriod | 调整期 | int | - | ✓ |  |
| 20 | FYearPeriod | 年期 | int | - |  |  |

### 442. `T_GL_BALANCEPROFIT` — T_GL_BALANCEPROFIT（损益表）

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |
| 2 | FYear | 年 | int | - | ✓ |  |
| 3 | FPeriod | 期 | int | - | ✓ |  |
| 4 | FAccountID | 科目内码 | int | - | ✓ |  |
| 5 | FDetailID | 核算维度组合内码 | int | - | ✓ |  |
| 6 | FCurrencyID | 币别内码 | int | - | ✓ |  |
| 7 | FAmountFor | 原币金额 | decimal(23,10) | 23 |  |  |
| 8 | FAmount | 本位币金额 | decimal(23,10) | 23 |  |  |
| 9 | FYtdAmountFor | 本年累计原币金额 | decimal(23,10) | 23 |  |  |
| 10 | FYtdAmount | 本年累计本位币金额 | decimal(23,10) | 23 |  |  |
| 11 | FAdjustPeriod | 调整期 | int | - | ✓ |  |

### 443. `T_GL_BALANCEQTY` — T_GL_BALANCEQTY（科目数量余额表）

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |
| 2 | FYear | 年 | int | - | ✓ |  |
| 3 | FPeriod | 期 | int | - | ✓ |  |
| 4 | FAccountID | 科目内码 | int | - | ✓ |  |
| 5 | FDetailID | 核算维度组合内码 | int | - | ✓ |  |
| 6 | FCurrencyID | 币别内码 | int | - | ✓ |  |
| 7 | FBeginQty | 期初数量 | decimal(23,10) | 23 |  |  |
| 8 | FBeginBaseUnitQty | 期初计量单位数量 | decimal(23,10) | 23 |  |  |
| 9 | FDebitQty | 借方发生数量 | decimal(23,10) | 23 |  |  |
| 10 | FDebitBaseUnitQty | 借方计量单位发生数量 | decimal(23,10) | 23 |  |  |
| 11 | FCreditQty | 贷方发生数量 | decimal(23,10) | 23 |  |  |
| 12 | FCreditBaseUnitQty | 贷方计量单位发生数量 | decimal(23,10) | 23 |  |  |
| 13 | FYtdDebitQty | 本年累计借方发生数量 | decimal(23,10) | 23 |  |  |
| 14 | FYtdDebitBaseUnitQty | 本年累计借方计量单位发生数量 | decimal(23,10) | 23 |  |  |
| 15 | FYtdCreditQty | 本年累计贷方发生数量 | decimal(23,10) | 23 |  |  |
| 16 | FYtdCreditBaseUnitQty | 本年累计贷方计量单位发生数量 | decimal(23,10) | 23 |  |  |
| 17 | FEndQty | 期末数量 | decimal(23,10) | 23 |  |  |
| 18 | FEndBaseUnitQty | 期末计量单位数量 | decimal(23,10) | 23 |  |  |
| 19 | FAdjustPeriod | 调整期 | int | - | ✓ |  |
| 20 | FYearPeriod | 年期 | int | - |  |  |

### 444. `T_GL_BALANCEQTYADJUST` — T_GL_BALANCEQTYADJUST（调整期科目数量余额表）

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |
| 2 | FYear | 年 | int | - | ✓ |  |
| 3 | FPeriod | 期 | int | - | ✓ |  |
| 4 | FAccountID | 科目内码 | int | - | ✓ |  |
| 5 | FDetailID | 核算维度组合内码 | int | - | ✓ |  |
| 6 | FCurrencyID | 币别内码 | int | - | ✓ |  |
| 7 | FBeginQty | 期初数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FBeginBaseUnitQty | 期初计量单位数量 | decimal(23,10) | 23 | ✓ |  |
| 9 | FDebitQty | 借方发生数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FDebitBaseUnitQty | 借方计量单位发生数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FCreditQty | 贷方发生数量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCreditBaseUnitQty | 贷方计量单位发生数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FYtdDebitQty | 本年累计借方发生数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FYtdDebitBaseUnitQty | 本年累计借方计量单位发生数量 | decimal(23,10) | 23 | ✓ |  |
| 15 | FYtdCreditQty | 本年累计贷方发生数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FYtdCreditBaseUnitQty | 本年累计贷方计量单位发生数量 | decimal(23,10) | 23 | ✓ |  |
| 17 | FEndQty | 期末数量 | decimal(23,10) | 23 | ✓ |  |
| 18 | FEndBaseUnitQty | 期末计量单位数量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FAdjustPeriod | 调整期 | int | - | ✓ |  |
| 20 | FYearPeriod | 年期 | int | - |  |  |

### 445. `T_GL_BILLOCRTEMPLATE` — T_GL_BILLOCRTEMPLATE(扫描识别模板)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | varchar(50) | 50 | ✓ |  |
| 3 | FBIZTYPE | 业务种类 | char(1) | 1 | ✓ |  |
| 4 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 5 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 6 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 7 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 10 | FMODIFYDATE | 修改时间 | datetime | - |  |  |
| 11 | FOCRRESULTFORMID | 扫描识别保存单据标示 | varchar(36) | 36 | ✓ |  |
| 12 | FBILLFORMID | 识别单据保存单据标示 | varchar(36) | 36 | ✓ |  |
| 13 | FIMAGE | 模板图片 | image | - |  |  |
| 14 | FMOD | 识别模板文件 | image | - |  |  |
| 15 | FDAT | 特征文件 | image | - |  |  |
| 16 | FTEMPLATETYPE | 模板类型 | char(1) | 1 | ✓ |  |
| 17 | FFILENAME | 文件名称 | nvarchar(255) | 255 | ✓ |  |
| 18 | FAUTOCREATEBILL | 是否自动生成单据 | char(1) | 1 | ✓ |  |
| 19 | FAUTOAUDIT | 生成单据之后是否自动审核 | char(1) | 1 | ✓ |  |

### 446. `T_GL_BILLOCRTEMPLATE_L` — T_GL_BILLOCRTEMPLATE_L(扫描识别模板多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 主表主键 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 447. `T_GL_BILLREFBIZTYPE` — T_GL_BillRefBizType（应收应付单据和业务类型关系表）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 表内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FBILLID | 应收应付单据内码 | varchar(36) | 36 | ✓ |  |
| 3 | FBIZTYPEID | 业务类型内码 | varchar(36) | 36 | ✓ |  |

### 448. `T_GL_CASHFLOW` — t_gl_CashFlow(现金流量项目)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 |  |  |
| 3 | FPARENTID | 上级流量项目 | int | - |  |  |
| 4 | FCREATEORGID | 创建组织 | int | - |  |  |
| 5 | FCREATORID | 创建人 | int | - |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FUSEORGID | 使用组织 | int | - |  |  |
| 8 | FMODIFIERID | 修改人 | int | - |  |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 11 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 12 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 13 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 14 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 15 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 16 | FMASTERID | 组织隔离字段 | int | - |  |  |
| 17 | FISSYSPRESET | 是否系统预设 | int | - |  |  |
| 18 | FLEVEL | 级次 | int | - |  |  |
| 19 | FDIRECTION | 方向 | int | - | ✓ |  |
| 20 | FITEMTYPEID | 项目类别内码 | int | - | ✓ |  |
| 21 | FISDETAIL | 是否明细 | char(1) | 1 | ✓ |  |
| 22 | FCASHFLOWITEMTABLE | 现金流量项目表 | int | - |  |  |

### 449. `T_GL_CASHFLOWBAL` — T_GL_CASHFLOWBAL(现金流量表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTBOOKID | 账簿 | int | - | ✓ |  |
| 2 | FVOUCHERID | 凭证 | int | - | ✓ |  |
| 3 | FVCHENTRYID | 现金分录 | int | - | ✓ |  |
| 4 | FVCHOPPOENTRYID | 对方分录 | int | - | ✓ |  |
| 5 | FCASHACCOUNTID | 现金科目 | int | - | ✓ |  |
| 6 | FITEMID | 主表项目 | int | - | ✓ |  |
| 7 | FSUBITEMID | 附表项目 | int | - | ✓ |  |
| 8 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 9 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FAMOUNT | 本位币 | decimal(23,10) | 23 | ✓ |  |

### 450. `T_GL_CASHFLOWITEMTABLE` — T_GL_CASHFLOWITEMTABLE(现金流量项目表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FACCTGROUPTBLID | 会计要素表 | int | - | ✓ |  |
| 4 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 5 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 6 | FMODIFIERID | 修改人 | int | - |  |  |
| 7 | FCREATORID | 创建人 | int | - |  |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |

### 451. `T_GL_CASHFLOWITEMTABLE_L` — T_GL_CASHFLOWITEMTABLE_L(现金流量项目表_多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 表id | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言id | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

### 452. `T_GL_CASHFLOW_L` — t_gl_CashFlow_l(现金流量项目多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 现金流量项目内码 | int | - |  | PK |
| 3 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 4 | FLOCALEID | 语言内码 | int | - |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 453. `T_GL_CASHFLOW_TVRELATION` — T_GL_CASHFLOW_TVRELATION(现金流量树关系)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 现金流量项目内码 | int | - | ✓ | PK |
| 2 | FLEFT | 左 | int | - | ✓ |  |
| 3 | FRIGHT | 右 | int | - | ✓ |  |

### 454. `T_GL_CFWEBAPI` — T_GL_CFWEBAPI（现金流量WEBAPI）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |

### 455. `T_GL_CFWEBAPIENTRY` — T_GL_CFWEBAPIENTRY（现金流量WEBAPI分录表）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | int | - | ✓ | PK |
| 2 | FID | 外键 | int | - | ✓ | PK |
| 3 | FVCHENTRYID | 本方分录内码 | int | - | ✓ |  |
| 4 | FOPPVCHENTRYID | 对方分录内码 | int | - | ✓ |  |
| 5 | FITEMID | 主表项目内码 | int | - | ✓ |  |
| 6 | FSUBITEMID | 附表项目内码 | int | - | ✓ |  |
| 7 | FAMOUNT | 本位币金额 | decimal(23,10) | 23 | ✓ |  |

### 456. `T_GL_CHECKSCHEME` — T_GL_CHECKSCHEME(对账方案)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | varchar(30) | 30 | ✓ |  |
| 3 | FACCTTABLEID | 科目表 | int | - | ✓ |  |
| 4 | FACCOUNTBOOKID | 适用账簿 | varchar(500) | 500 | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FDOCUMENTSTATUS | 审核状态 | char(1) | 1 | ✓ |  |
| 10 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 11 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 12 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 13 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 14 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 15 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 16 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 17 | FISSYSPRESET | 系统预设 | char(1) | 1 | ✓ |  |

### 457. `T_GL_CHECKSCHEMEBOOK` — T_GL_CHECKSCHEMEBOOK(对账方案-适用账簿)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 对账方案内码 | int | - | ✓ | PK |
| 2 | FPKID | 内码 | int | - | ✓ |  |
| 3 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |

### 458. `T_GL_CHECKSCHEMEENTRY` — T_GL_CHECKSCHEMEENTRY(对账方案分录)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 对账方案内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FCHECKITEMID | 对账项目 | int | - | ✓ |  |
| 5 | FDC | 借贷方向 | smallint | - | ✓ |  |
| 6 | FACCOUNTID | 科目 | varchar(2000) | 2000 |  |  |
| 7 | FACCOUNTS | 科目编码 | varchar(2000) | 2000 | ✓ |  |
| 8 | FFLEXPROPERTYID | 核算维度 | int | - | ✓ |  |
| 9 | FFLEXITEMID | 核算维度值 | varchar(2000) | 2000 |  |  |
| 10 | FSOURCEBill | 业务对象单据 | varchar(36) | 36 | ✓ |  |
| 11 | FBILLFILTER | 报表过滤 | ntext | - |  |  |
| 12 | FFilterSql | 报表过滤条件SQL | ntext | - |  |  |
| 13 | FSCHEMEMODEL | 报表过滤方案 | ntext | - |  |  |
| 14 | FCONTACTTYPE | 往来单位类型 | varchar(36) | 36 |  |  |
| 15 | FSOURCEFIELD | 核算维度对应报表字段 | nvarchar(255) | 255 |  |  |
| 16 | FFLEXITEMINFO | 核算维度对应报表字段信息 | ntext | - |  |  |

### 459. `T_GL_CHECKSCHEMEENTRY_L` — T_GL_CHECKSCHEMEENTRY_L(对账方案分录多语言表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FBILLFILTERMULLANG | 单据过滤多语言字段 | nvarchar(200) | 200 | ✓ |  |
| 5 | FSOURCEFIELDMULLANG | 来源字段多语言字段 | nvarchar(200) | 200 | ✓ |  |

### 460. `T_GL_CHECKSCHEME_L` — T_GL_CHECKSCHEME_L(对账方案多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 对账方案内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | varchar(255) | 255 | ✓ |  |
| 5 | FACCOUNTBOOK | 适用账簿 | nvarchar(2000) | 2000 |  |  |

### 461. `T_GL_CUSTCHECKSCHDETAIL` — T_GL_CUSTCHECKSCHDETAIL(自定义对账方案明细)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 明细内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSRCBILLID | 来源单据 | varchar(36) | 36 | ✓ |  |
| 5 | FBIZDATAINCDECITEM | 业务数据增减项 | int | - | ✓ |  |
| 6 | FBILLFILTERSTRING | 取值条件对应过滤条件 | varchar(2000) | 2000 | ✓ |  |
| 7 | FREFBILLFIELD | 科目核算维度对应单据字段 | varchar(2000) | 2000 | ✓ |  |
| 8 | FACCTORGFIELD | 核算组织字段 | varchar(30) | 30 | ✓ |  |
| 9 | FDATEFIELD | 日期字段 | varchar(30) | 30 | ✓ |  |
| 10 | FCURRENCYFIELD | 币别字段 | varchar(30) | 30 | ✓ |  |
| 11 | FAMOUNTFORFIELD | 原币金额字段 | varchar(255) | 255 | ✓ |  |
| 12 | FAMOUNTFIELD | 本位币金额字段 | varchar(255) | 255 | ✓ |  |
| 13 | FSUBENTRYXML | 取值条件对应XML | xml | - |  |  |
| 14 | FBILLFILTERNO | 取值条件对应方案编码 | varchar(50) | 50 | ✓ |  |

### 462. `T_GL_CUSTCHECKSCHDETAIL_L` — T_GL_CUSTCHECKSCHDETAIL_L(自定义对账方案明细多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键内码 | int | - | ✓ |  |
| 2 | FDETAILID | 明细内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FBILLFILTERMULLANG | 取值条件多语言 | nvarchar(255) | 255 |  |  |

### 463. `T_GL_CUSTCHECKSCHENTRY` — T_GL_CUSTCHECKSCHENTRY(自定义对账方案分录)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 对账方案内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |

### 464. `T_GL_CUSTCHECKSCHENTRY_FLEX` — T_GL_CUSTCHECKSCHENTRY_FLEX(自定义对账方案分录_核算维度)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FFLEXITEMID | 核算维度ID | int | - | ✓ |  |

### 465. `T_GL_CUSTCHECKSCH_ACCT` — T_GL_CUSTCHECKSCH_ACCT(自定义对账方案_科目)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FACCOUNTID | 科目ID | int | - | ✓ |  |

### 466. `T_GL_CUSTCHECKSCH_BOOK` — T_GL_CUSTCHECKSCH_BOOK(自定义对账方案_适用账簿)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键内码 | int | - | ✓ |  |
| 2 | FID | 对账方案内码 | int | - | ✓ | PK |
| 3 | FACCOUNTBOOKID | 适用账簿ID | int | - | ✓ |  |

### 467. `T_GL_CUSTOMCHECKSCHEME` — T_GL_CUSTOMCHECKSCHEME(自定义对账方案)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | varchar(30) | 30 | ✓ |  |
| 3 | FACCTTABLEID | 科目表 | int | - | ✓ |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 6 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 7 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 8 | FDOCUMENTSTATUS | 审核状态 | char(1) | 1 | ✓ |  |
| 9 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 10 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 11 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 12 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 13 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 14 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 15 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 16 | FISSYSPRESET | 系统预设 | char(1) | 1 | ✓ |  |

### 468. `T_GL_CUSTOMCHECKSCHEME_L` — T_GL_CUSTOMCHECKSCHEME_L(自定义对账方案多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 对账方案内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |

### 469. `T_GL_DEPOSITLOG` — T_GL_DEPOSITLOG(转存日志)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FSCHEMEID | 方案内码 | int | - | ✓ |  |
| 3 | FOPERATORID | 操作人 | int | - | ✓ |  |
| 4 | FOPERATIME | 操作时间 | datetime | - |  |  |
| 5 | FOPERATYPE | 操作类型 | char(1) | 1 | ✓ |  |
| 6 | FRESULT | 执行结果 | char(1) | 1 | ✓ |  |

### 470. `T_GL_DEPOSITLOGENTITY` — T_GL_DEPOSITLOGENTITY(转存日志分录)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTITYID | 分录内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FDESTVCHID | 目的凭证内码 | int | - | ✓ |  |
| 4 | FSOURCEVCHID | 来源凭证内码 | int | - | ✓ |  |
| 5 | FRESULT | 执行结果 | char(1) | 1 | ✓ |  |
| 6 | FMESSAGE | 日志信息 | nvarchar(1000) | 1000 | ✓ |  |

### 471. `T_GL_DEPOSITRECORD` — T_GL_DEPOSITRECORD（凭证转存信息）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FVCHID | 凭证ID | int | - | ✓ |  |
| 3 | FSOURCEVCHID | 来源凭证ID | int | - | ✓ |  |

### 472. `T_GL_DEPOSITSCHEME` — T_GL_DEPOSITSCHEME（凭证转存方案表）

- 字段 **25** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FSOURCEBOOKID | 转出账簿 | int | - | ✓ |  |
| 4 | FTARGETBOOKID | 转入账簿 | int | - | ✓ |  |
| 5 | FGENERATETYPE | 转存方式 | int | - | ✓ |  |
| 6 | FFILTERXML | 过滤条件 | xml | - |  |  |
| 7 | FOPERATORID | 执行人 | int | - | ✓ |  |
| 8 | FFREQUENCY | 转存频率 | int | - | ✓ |  |
| 9 | FGENERATEDAY | 自动转存天 | int | - | ✓ |  |
| 10 | FGENERATEHOUR | 自动转存时 | int | - | ✓ |  |
| 11 | FGENERATEMINUTE | 自动转存分 | int | - | ✓ |  |
| 12 | FLASTEXECUTETIME | 最后执行时间 | datetime | - |  |  |
| 13 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 14 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 15 | FFORBIDERID | 禁用人 | int | - | ✓ |  |
| 16 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 17 | FCREATORID | 创建人 | int | - | ✓ |  |
| 18 | FCREATORDATE | 创建日期 | datetime | - |  |  |
| 19 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 20 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 21 | FISSYNUPDATE | 是否联动修改、删除 | char(1) | 1 | ✓ |  |
| 22 | FISKEEPSUMMANY | 摘要是否与源凭证一致 | char(1) | 1 | ✓ |  |
| 23 | FISCOVEROLD | 是否覆盖 | char(1) | 1 | ✓ |  |
| 24 | FISKEEPCREATOR | 是否保存创建人 | char(1) | 1 | ✓ |  |
| 25 | FISDRAFTVCH | 暂存转存失败的凭证 | char(1) | 1 | ✓ |  |

### 473. `T_GL_DEPOSITSCHEME_L` — T_GL_DEPOSITSCHEME_L（凭证转存方案多语言表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 转存方案内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FEXPLANATION | 摘要 | nvarchar(255) | 255 | ✓ |  |

### 474. `T_GL_EXCHANGEFLEXIENTRY` — T_GL_EXCHANGEFLEXIENTRY（期末调汇核算维度分录表）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录主键 | int | - | ✓ |  |
| 2 | FID | 期末调汇方案主键 | int | - | ✓ | PK |
| 3 | FFLEXID | 核算维度ID | int | - | ✓ |  |
| 4 | FFLEXVALUE | 核算维度值 | nvarchar(36) | 36 | ✓ |  |

### 475. `T_GL_EXPLANATION` — t_gl_Explanation(摘要库)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 摘要编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FEXPLANATIONGROUPID | 摘要类别内码 | int | - |  |  |
| 4 | FISMULTICOLLECT | 不参与多栏账汇总 | char(1) | 1 |  |  |
| 5 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 9 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 10 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 11 | FDOCUMENTSTATUS | 状态 | char(1) | 1 |  |  |
| 12 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 13 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 14 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 15 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 16 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 17 | FMASTERID | 组织隔离字段 | int | - | ✓ |  |

### 476. `T_GL_EXPLANATIONTYPE` — t_gl_ExplanationType(摘要类别)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 6 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 7 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 10 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 11 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 12 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 13 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 14 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 15 | FMASTERID | 组织隔离字段 | int | - | ✓ |  |

### 477. `T_GL_EXPLANATIONTYPE_L` — t_gl_ExplanationType_l(摘要类别多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 摘要类别内码 | int | - | ✓ | PK |
| 3 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 4 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 478. `T_GL_EXPLANATION_L` — t_gl_Explanation_l(摘要库多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 摘要内码 | int | - | ✓ | PK |
| 3 | FNAME | 摘要名称 | nvarchar(80) | 80 | ✓ |  |
| 4 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 479. `T_GL_ExchangeScheme` — T_GL_ExchangeScheme（期末调汇方案）

- 字段 **32** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FAccountBookID | 账簿 | int | - | ✓ |  |
| 4 | FGenerateType | 生成方式 | int | - | ✓ |  |
| 5 | FOperatorId | 操作人 | int | - | ✓ |  |
| 6 | FFrequency | 自动生成频率 | int | - | ✓ |  |
| 7 | FGenerateDay | 自动生成天 | int | - | ✓ |  |
| 8 | FGenerateHour | 自动生成时 | int | - | ✓ |  |
| 9 | FGenerateMinute | 自动生成分 | int | - | ✓ |  |
| 10 | FLastExecuteTime | 最后执行时间 | datetime | - |  |  |
| 11 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 12 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 13 | FForbiderID | 禁用人 | int | - | ✓ |  |
| 14 | FForbidDate | 禁用时间 | datetime | - |  |  |
| 15 | FCreatorID | 创建人 | int | - | ✓ |  |
| 16 | FCreatorDate | 创建时间 | datetime | - |  |  |
| 17 | FModifierID | 修改人 | int | - | ✓ |  |
| 18 | FModifyDate | 修改时间 | datetime | - |  |  |
| 19 | FVchGroupID | 凭证字 | int | - | ✓ |  |
| 20 | FVoucherDateType | 凭证日期方式 | int | - | ✓ |  |
| 21 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 22 | FVchProcessType | 凭证处理方式 | int | - | ✓ |  |
| 23 | FResultVchProcessType | 结果凭证处理方式 | int | - | ✓ |  |
| 24 | FAcctChoseType | 科目选择方式 | int | - | ✓ |  |
| 25 | FTRANSFERTYPE | 凭证类型 | int | - | ✓ |  |
| 26 | FEXACCOUNT | 汇兑损益科目 | int | - | ✓ |  |
| 27 | FDC | 汇兑损益科目方向 | int | - | ✓ |  |
| 28 | FEXCHANGEACCTDC | 调汇科目方向 | int | - | ✓ |  |
| 29 | FALLOCATEDATETYPE | 调汇日期方式 | int | - | ✓ |  |
| 30 | FPL | 按收益和损益分开生成凭证 | char(1) | 1 | ✓ |  |
| 31 | FISSETFLEXITEM | 是否已指定核算维度 | char(1) | 1 | ✓ |  |
| 32 | FISDRAFTVOUCHER | 是否暂存失败的凭证 | char(1) | 1 | ✓ |  |

### 480. `T_GL_ExchangeSchemeEntry` — T_GL_ExchangeSchemeEntry（期末调汇方案分录）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录主键 | int | - | ✓ |  |
| 2 | FID | 期末调汇方案主键 | int | - | ✓ | PK |
| 3 | FAcctID | 待调汇科目 | int | - | ✓ |  |
| 4 | FIsSelected | 是否选中 | char(1) | 1 | ✓ |  |
| 5 | FSeq | 序号 | int | - | ✓ |  |

### 481. `T_GL_ExchangeScheme_L` — T_GL_ExchangeScheme_L（期末调汇方案多语言）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 期末调汇方案内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 6 | FEXPLANATION | 摘要 | nvarchar(255) | 255 | ✓ |  |

### 482. `T_GL_FLeftEntity` — T_GL_FLeftEntity（T型账借方单据体）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | T型账主键 | int | - | ✓ | PK |
| 2 | FEntityId | 主键 | int | - | ✓ |  |
| 3 | FLOPPOSITEACCT | 对方科目 | nvarchar(30) | 30 |  |  |
| 4 | FLAMOUNT | 金额 | decimal(23,10) | 23 |  |  |
| 5 | FLITEMID | 主表项目 | int | - |  |  |
| 6 | FLROWDATATYPE | 行数据类型 | nvarchar(1) | 1 |  |  |
| 7 | FLVALUE | 值 | nvarchar(30) | 30 |  |  |
| 8 | FLPARENTID | 父节点id | nvarchar(30) | 30 |  |  |
| 9 | FLFlexFieldName | 核算维度字段名 | nvarchar(30) | 30 |  |  |
| 10 | FLComplete | 已指定 | nvarchar(1) | 1 |  |  |

### 483. `T_GL_FRightEntity` — T_GL_FRightEntity（T型账贷方单据体)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | T型账主键 | int | - | ✓ | PK |
| 2 | FEntityId | 主键 | int | - | ✓ |  |
| 3 | FROPPOSITEACCT | 对方科目 | nvarchar(30) | 30 |  |  |
| 4 | FRAMOUNT | 金额 | decimal(23,10) | 23 |  |  |
| 5 | FRITEMID | 主表项目 | int | - |  |  |
| 6 | FRROWDATATYPE | 行数据类型 | nvarchar(1) | 1 |  |  |
| 7 | FRVALUE | 值 | nvarchar(30) | 30 |  |  |
| 8 | FRPARENTID | 父节点id | nvarchar(30) | 30 |  |  |
| 9 | FRFlexFieldName | 核算维度字段名 | nvarchar(30) | 30 |  |  |
| 10 | FRComplete | 已指定 | nvarchar(1) | 1 |  |  |

### 484. `T_GL_IMPORTCASHFLOW` — T_GL_IMPORTCASHFLOW（现金流量引入）

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FIMPORTVERSION | 引入版本号 | nvarchar(36) | 36 | ✓ |  |
| 3 | FENTRYID | 本方分录内码 | int | - | ✓ | PK |
| 4 | FOPPENTRYID | 对方分录内码 | int | - | ✓ |  |
| 5 | FITEMNUM | 主表项目编码 | nvarchar(30) | 30 | ✓ |  |
| 6 | FSUBITEMNUM | 附表项目编码 | nvarchar(30) | 30 | ✓ |  |
| 7 | FAMOUNTFOR | 原币金额 | DECIMAL(23,10) | 23 | ✓ |  |
| 8 | FAMOUNT | 本位币金额 | DECIMAL(23,10) | 23 | ✓ |  |

### 485. `T_GL_INDIRECADJUST` — T_GL_INDIRECADJUST（附表项目调整表）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据编码 | INT | - | ✓ | PK |
| 2 | FFORMID | 窗体编码 | varchar(36) | 36 | ✓ |  |
| 3 | FBOOKID | 账簿ID | int | - | ✓ |  |
| 4 | FDATERANGE | 期间范围 | nvarchar(50) | 50 | ✓ |  |
| 5 | FCURRENCY | 币别 | nvarchar(50) | 50 | ✓ |  |
| 6 | FCURRENCYID | 币别ID | int | - | ✓ |  |

### 486. `T_GL_INDIRECADJUSTENTRY` — T_GL_INDIRECADJUSTENTRY（附表项目调整单据体）

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据编码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录编号 | int | - | ✓ | PK |
| 3 | FDATE | 日期 | varchar(20) | 20 |  |  |
| 4 | FVOUCHERGROUPID | 凭证字 | nchar(1) | 1 | ✓ |  |
| 5 | FVOUCHERGROUPNO | 凭证号 | varchar(10) | 10 | ✓ |  |
| 6 | FACCOUNT | 科目编码 | int | - | ✓ |  |
| 7 | FDC | 方向 | smallint | - | ✓ |  |
| 8 | FAMOUNT | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FINDIRECTITEM | 附表项目编码 | int | - | ✓ |  |
| 10 | FINDIRECTAMOUNT | 附表项目金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FVOUCHERID | 凭证ID | int | - | ✓ |  |
| 12 | FVCHENTRYID | 凭证分录ID | int | - | ✓ |  |
| 13 | FOPPVCHENTRYID | 对方凭证分录ID | int | - | ✓ |  |

### 487. `T_GL_INITCASHFLOW` — T_GL_INITCASHFLOW（现金流量项目初始余额）

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |
| 3 | FITEMID | 现金流量项目内码 | int | - | ✓ |  |
| 4 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 5 | FISDETAIL | 是否明细 | char(1) | 1 | ✓ |  |
| 6 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FAMOUNT | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FTYPENO | 行项目编码 | nvarchar(40) | 40 | ✓ |  |

### 488. `T_GL_MultiBookMergeScheme` — T_GL_MultiBookMergeScheme(多账簿合并方案表)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSCHEMEID | 内码 | int | - | ✓ |  |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 |  |  |
| 3 | FACCTTABLEID | 科目表 | int | - |  |  |
| 4 | FCURRENCYID | 记账本位币 | int | - |  |  |
| 5 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 6 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 7 | FCREATEORGID | 创建组织 | int | - |  |  |
| 8 | FUSEORGID | 使用组织 | int | - |  |  |
| 9 | FCREATORID | 创建人 | int | - |  |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 11 | FMODIFIERID | 修改人 | int | - |  |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 13 | FAUDITORID | 审核人 | int | - |  |  |
| 14 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 15 | FFORBIDORID | 禁用组织 | int | - |  |  |
| 16 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 17 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 18 | FBOOKID | 账簿 | int | - | ✓ |  |

### 489. `T_GL_MultiBookMergeScheme_L` — T_GL_MultiBookMergeScheme_L(多账簿合并方案多语言表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FSCHEMEID | 合并方案内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FSCHEMENAME | 合并方案名称 | nvarchar(255) | 255 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

### 490. `T_GL_NetControl` — T_GL_NetControl(智能会计平台网控)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | nvarchar(50) | 50 | ✓ | PK |
| 2 | FPKID | 平台网控内码 | nvarchar(72) | 72 |  |  |
| 3 | FName | 网控名称 | nvarchar(100) | 100 |  |  |
| 4 | FACCOUNTBOOKID | 账簿内码 | int | - |  |  |
| 5 | FSOURCEBILLKEY | 来源单据类型 | nvarchar(100) | 100 |  |  |
| 6 | FSOURCEBILLNAME | 来源单据名称 | nvarchar(100) | 100 |  |  |
| 7 | FOperationType | 操作类型 | nvarchar(40) | 40 |  |  |
| 8 | FUserId | 操作用户 | int | - |  |  |
| 9 | FIpAddress | IP地址 | nvarchar(255) | 255 |  |  |
| 10 | FSTARTTIME | 启动时间 | datetime | - |  |  |
| 11 | FLOGONORGID | 当前组织 | int | - |  |  |
| 12 | FBUSSINESSORGIDLIST | 业务组织集合 | nvarchar(2000) | 2000 | ✓ |  |
| 13 | FORGFILEDKEY | 核算组织字段名 | nvarchar(255) | 255 | ✓ |  |

### 491. `T_GL_OCRBILLBASE` — T_GL_OCRBILLBASE(扫描生成单据基础)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编码 | varchar(50) | 50 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 4 | FBIZDATE | 业务日期 | datetime | - |  |  |
| 5 | FTEMPLATEID | 识别模板 | int | - | ✓ |  |
| 6 | FOCRRESULTID | 扫描识别ID | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 10 | FACCTORGID | 核算组织 | int | - | ✓ |  |
| 11 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 12 | FMAINBOOKSTDCURRID | 本位币 | int | - | ✓ |  |
| 13 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |

### 492. `T_GL_OCRRESULTBASE` — T_GL_OCRRESULTBASE(扫描识别基础)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编码 | varchar(50) | 50 | ✓ |  |
| 3 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FMODIFYDATE | 修改时间 | datetime | - |  |  |
| 6 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 7 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 8 | FBILLIMAGE | 扫描影像 | image | - |  |  |
| 9 | FTEMPLATEID | 识别模板 | int | - | ✓ |  |
| 10 | FOCRBILLID | 生成单据ID(用于联查) | int | - | ✓ |  |
| 11 | FISCREATEDBILL | 是否生成单据 | char(1) | 1 | ✓ |  |
| 12 | FOCRRESULT | 识别结果 | nvarchar(2000) | 2000 | ✓ |  |
| 13 | FCONTACTTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |

### 493. `T_GL_OCRVALUEHISTORY` — T_GL_OCRVALUEHISTORY(识别结果修改历史记录)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FITEMVALUE | 值 | nvarchar(255) | 255 | ✓ |  |
| 3 | FGROUPID | 分组标示 | varchar(36) | 36 | ✓ |  |
| 4 | FUSECOUNT | 使用次数 | int | - | ✓ |  |
| 5 | FISORIGINAL | 是否原始扫描值 | char(1) | 1 | ✓ |  |
| 6 | FUSETIME | 最后使用时间 | datetime | - |  |  |

### 494. `T_GL_Option` — T_GL_Option(页面选项设置)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FKey | 页面标识 | nvarchar(30) | 30 | ✓ |  |
| 2 | FOption | 选项设置 | nvarchar(2000) | 2000 |  |  |

### 495. `T_GL_PLScheme` — T_GL_PLScheme（结转损益方案）

- 字段 **30** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FAccountBookID | 账簿 | int | - | ✓ |  |
| 4 | FGenerateType | 生成方式 | int | - | ✓ |  |
| 5 | FOperatorId | 操作人 | int | - | ✓ |  |
| 6 | FFrequency | 自动生成频率 | int | - | ✓ |  |
| 7 | FGenerateDay | 自动生成天 | int | - | ✓ |  |
| 8 | FGenerateHour | 自动生成时 | int | - | ✓ |  |
| 9 | FGenerateMinute | 自动生成分 | int | - | ✓ |  |
| 10 | FLastExecuteTime | 最后执行时间 | datetime | - |  |  |
| 11 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 12 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 13 | FForbiderID | 禁用人 | int | - | ✓ |  |
| 14 | FForbidDate | 禁用时间 | datetime | - |  |  |
| 15 | FCreatorID | 创建人 | int | - | ✓ |  |
| 16 | FCreatorDate | 创建时间 | datetime | - |  |  |
| 17 | FModifierID | 修改人 | int | - | ✓ |  |
| 18 | FModifyDate | 修改时间 | datetime | - |  |  |
| 19 | FVchGroupID | 凭证字 | int | - | ✓ |  |
| 20 | FVoucherDateType | 凭证日期方式 | int | - | ✓ |  |
| 21 | FTransferType | 结转方式 | int | - | ✓ |  |
| 22 | FVoucherType | 凭证生成方式 | int | - | ✓ |  |
| 23 | FPLVchProcessType | 损益凭证处理方式 | int | - | ✓ |  |
| 24 | FResultVchProcessType | 结果凭证处理方式 | int | - | ✓ |  |
| 25 | FIsAcctDC | 是否按科目的反方向生成凭证 | char(1) | 1 | ✓ |  |
| 26 | FIsConnectUnit | 是否关联单位 | char(1) | 1 | ✓ |  |
| 27 | FIsMergePLAcct | 是否合并损益科目 | char(1) | 1 | ✓ |  |
| 28 | FFlexItem | 核算维度 | int | - | ✓ |  |
| 29 | FAcctChoseType | 科目选择方式 | int | - | ✓ |  |
| 30 | FISDRAFTVOUCHER | 是否暂存失败的凭证 | char(1) | 1 | ✓ |  |

### 496. `T_GL_PLSchemeEntry` — T_GL_PLSchemeEntry（结转损益方案分录表）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录主键 | int | - | ✓ |  |
| 2 | FID | 结转损益方案主键 | int | - | ✓ | PK |
| 3 | FAcctID | 待结转科目 | int | - | ✓ |  |
| 4 | FPLAcctID | 结转科目 | int | - | ✓ |  |
| 5 | FIsSelected | 是否选中 | char(1) | 1 | ✓ |  |
| 6 | FSeq | 序号 | int | - | ✓ |  |

### 497. `T_GL_PLScheme_L` — T_GL_PLScheme_L（结转损益方案多语言）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 结转损益方案内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 6 | FEXPLANATION | 摘要 | nvarchar(255) | 255 | ✓ |  |

### 498. `T_GL_SCANNERSIGN` — T_GL_SCANNERSIGN(扫描仪注册登记)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | varchar(50) | 50 | ✓ |  |
| 3 | FSIGN | 扫描仪注册码 | varchar(255) | 255 | ✓ |  |
| 4 | FSN | 扫描仪SN码 | varchar(50) | 50 | ✓ |  |
| 5 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 6 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 7 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 10 | FMODIFYDATE | 修改时间 | datetime | - |  |  |

### 499. `T_GL_SCANNERSIGN_L` — T_GL_SCANNERSIGN_L(扫描仪注册登记多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 主表主键 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |

### 500. `T_GL_SCHEMENODERELATIONSHIPS_L` — T_GL_SCHEMENODERELATIONSHIPS_L(节点隶属关系多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 节点内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNODENAME | 节点名称 | nvarchar(30) | 30 |  |  |

### 501. `T_GL_SCHEMEVCH` — T_GL_SCHEMEVCH（方案联查凭证）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FSCHEMEID | 方案ID | int | - | ✓ |  |
| 3 | FVCHSOURCE | 来源系统 | varchar(50) | 50 | ✓ |  |
| 4 | FVOUCHERID | 凭证ID | int | - | ✓ |  |

### 502. `T_GL_SchemeNodeRelationShips` — T_GL_SchemeNodeRelationShips(节点隶属关系表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK |
| 2 | FNODEID | 节点内码 | int | - | ✓ |  |
| 3 | FSCHEMEID | 隶属合并方案内码 | int | - | ✓ |  |
| 4 | FPARENTID | 父级节点内码 | int | - | ✓ |  |
| 5 | FNODETYPEID | 节点类型 | int | - | ✓ |  |
| 6 | FACCOUNTBOOKTYPEID | 账簿类型 | int | - | ✓ |  |
| 7 | FLEVEL | 层级 | int | - | ✓ |  |

### 503. `T_GL_SplitVoucher` — T_GL_SplitVoucher(凭证拆分表)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTBOOKID | 账簿 | int | - | ✓ |  |
| 2 | FVOUCHERID | 凭证 | int | - | ✓ |  |
| 3 | FVCHENTRYID | 本方分录 | int | - | ✓ |  |
| 4 | FVCHOPPOENTRYID | 对方分录 | int | - | ✓ |  |
| 5 | FAccountId | 本方科目id | int | - | ✓ |  |
| 6 | FOppAccountId | 对方科目id | int | - | ✓ |  |
| 7 | FITEMID | 本方主表项目 | int | - | ✓ |  |
| 8 | FOppITEMID | 对方主表项目 | int | - | ✓ |  |
| 9 | FSUBITEMID | 本方附表项目 | int | - | ✓ |  |
| 10 | FOppSUBITEMID | 对方附表项目 | int | - | ✓ |  |
| 11 | FCurrencyId | 本方分录币别 | int | - |  |  |
| 12 | FOppCurrencyId | 对方分录币别 | int | - |  |  |
| 13 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FOppAMOUNTFOR | 对方原币金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FAMOUNT | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FDate | 凭证日期 | datetime | - |  |  |
| 17 | FPOSTERID | 过账 | int | - |  |  |
| 18 | FNUMBER | 本方科目编码 | nvarchar(30) | 30 |  |  |
| 19 | FOppNUMBER | 对方科目编码 | nvarchar(30) | 30 |  |  |
| 20 | FSummaryNumber | 本方汇总科目编码 | nvarchar(30) | 30 |  |  |
| 21 | FOppSummaryNumber | 对方汇总科目编码 | nvarchar(30) | 30 |  |  |
| 22 | FIsCash | 本方是否现金类 | char(1) | 1 |  |  |
| 23 | FOppIsCash | 对方是否现金类 | char(1) | 1 |  |  |
| 24 | FDetailID | 本方科目核算维度值 | int | - |  |  |
| 25 | FOppDetailID | 对方科目核算维度值 | int | - |  |  |
| 26 | FIsPL | 本方是否损益 | char(1) | 1 |  |  |
| 27 | FOppIsPL | 对方是否损益 | char(1) | 1 |  |  |

### 504. `T_GL_TAXITEM` — T_GL_TAXITEM(货物或应税劳务或服务)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | varchar(50) | 50 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 8 | FMODIFYDATE | 修改时间 | datetime | - |  |  |

### 505. `T_GL_TAXITEM_L` — T_GL_TAXITEM_L(货物或应税劳务或服务多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 主表主键 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 506. `T_GL_TAccount` — T_GL_TAccount（T型账）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FACCOUNTRANGE | 科目范围 | nvarchar(30) | 30 |  |  |
| 3 | FDATERANGE | 日期范围 | nvarchar(30) | 30 |  |  |
| 4 | FACCTBOOKID | 账簿id | int | - |  |  |
| 5 | FCurrencyId | 币别id | int | - |  |  |
| 6 | FCURRENCY | 币别名称 | nvarchar(30) | 30 |  |  |

### 507. `T_GL_VIRTULACCOUNTBOOK` — T_GL_VIRTULACCOUNTBOOK(虚拟账簿信息表)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FNODEID | 账簿内码 | int | - | ✓ |  |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 4 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 5 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 11 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 12 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 13 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |

### 508. `T_GL_VIRTULACCOUNTBOOK_L` — T_GL_VIRTULACCOUNTBOOK_L(虚拟账簿信息多语言表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FNODEID | 账簿内码 | int | - | ✓ |  |
| 3 | FNODENAME | 账簿名称 | nvarchar(255) | 255 |  |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |
| 5 | FLOCALEID | 语言内码 | int | - |  |  |

### 509. `T_GL_VOUCHERLOG` — T_GL_VOUCHERLOG(凭证日志表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 凭证ID | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FBUILDTYPE | 凭证生成类型 | int | - | ✓ |  |
| 4 | FOPERATETYPE | 操作类型 | int | - | ✓ |  |
| 5 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FAMOUNT | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | fdebit | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | fcredit | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FCREATETIME | 创建日期时间 | datetime | - | ✓ |  |

### 510. `T_GL_VchAutoBuildSchEntry` — T_GL_VchAutoBuildSchEntry(凭证自动生成方案分录子表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailId | 分录表主键 | int | - | ✓ |  |
| 2 | FEntryId | 子表内码 | int | - | ✓ |  |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FIsSelected | 是否选中 | char(1) | 1 | ✓ |  |
| 5 | FSourceBillKey | 来源单据 | nvarchar(36) | 36 | ✓ |  |
| 6 | FSystemId | 来源系统 | varchar(36) | 36 | ✓ |  |
| 7 | FGenerateType | 生成类型 | char(1) | 1 | ✓ |  |
| 8 | FMatchName | 匹配字段名称 | nvarchar(2000) | 2000 |  |  |
| 9 | FMatchValue | 匹配字段 | nvarchar(2000) | 2000 |  |  |
| 10 | FSelCreatorId | 单据指定制单人ID | int | - |  |  |
| 11 | FBILLCREATORVALUE | 单据上选取制单人字段 | nvarchar(100) | 100 |  |  |
| 12 | FBILLCREATORDESC | 单据上选取制单人字段描述 | nvarchar(100) | 100 |  |  |

### 511. `T_GL_VoucherArrangeLog` — T_GL_VoucherArrangeLog(凭证整理日志表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 日志表内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FVoucherID | 凭证内码 | int | - | ✓ |  |
| 3 | FBEFOREARRBILLNO | 变更前凭证号 | int | - | ✓ |  |
| 4 | FAFTERARRBILLNO | 变更后凭证号 | int | - | ✓ |  |
| 5 | FARRANGEDATE | 整理日期 | datetime | - | ✓ |  |
| 6 | FARRANGERID | 整理人 | int | - | ✓ |  |

### 512. `T_GL_VoucherModelBookID` — T_GL_VoucherModelBookID（模式凭证-多选账簿）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 模式凭证内码 | int | - | ✓ | PK |
| 3 | FACCOUNTBOOKID | 账簿id | int | - |  |  |

### 513. `T_GL_VoucherModelType` — T_GL_VoucherModelType(模式凭证类别)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDocumentStatus | 数据状态 | char(1) | 1 | ✓ |  |
| 4 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FModifierId | 修改人 | int | - | ✓ |  |
| 6 | FCreatorId | 创建人 | int | - | ✓ |  |
| 7 | FCreateDate | 创建日期 | datetime | - |  |  |
| 8 | FModifyDate | 修改日期 | datetime | - |  |  |

### 514. `T_GL_VoucherModelType_L` — T_GL_VoucherModelType_L(模式凭证类别)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 类别内码 | int | - | ✓ | PK |
| 3 | FNAME | 账簿名称 | nvarchar(80) | 80 |  |  |
| 4 | FDESCRIPTION | 备注 | nvarchar(255) | 255 | ✓ |  |
| 5 | FLOCALEID | 语言内码 | int | - | ✓ |  |

### 515. `T_GL_VoucherModel_L` — T_GL_VoucherModel_L(模式凭证多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 模式凭证内码 | int | - | ✓ | PK |
| 3 | FNAME | 账簿名称 | nvarchar(80) | 80 |  |  |
| 4 | FDESCRIPTION | 备注 | nvarchar(255) | 255 | ✓ |  |
| 5 | FLOCALEID | 语言内码 | int | - | ✓ |  |

### 516. `T_GL_YHHDFK` — T_GL_YHHDFK(银行回单付款)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编码 | varchar(50) | 50 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 4 | FBIZDATE | 业务日期 | datetime | - |  |  |
| 5 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 6 | FOCRRESULTID | 扫描识别ID | int | - | ✓ |  |
| 7 | FCREATORID | 创建人 | int | - | ✓ |  |
| 8 | FTEMPLATEID | 识别模板ID | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 10 | FACCTORGID | 核算组织 | int | - | ✓ |  |
| 11 | FPAYEETYPE | 收款人类型 | varchar(36) | 36 | ✓ |  |
| 12 | FPAYEE | 收款人 | int | - | ✓ |  |
| 13 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 14 | FBANKREMARK | 银行附言 | nvarchar(255) | 255 | ✓ |  |
| 15 | FCUSTOMREMARK | 客户附言 | nvarchar(255) | 255 | ✓ |  |
| 16 | FTRADEDATE | 交易日期 | datetime | - |  |  |
| 17 | FAMOUNTFOR | 金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FAMOUNT | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FPAYER | 付款人 | int | - | ✓ |  |
| 20 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 21 | FPAYERBANK | 付款人银行 | int | - | ✓ |  |
| 22 | FPAYERBANKNO | 付款人银行账号 | int | - | ✓ |  |
| 23 | FPAYEEBANK | 收款人银行 | nvarchar(255) | 255 | ✓ |  |
| 24 | FPAYEEBANKNO | 收款人银行账号 | varchar(100) | 100 | ✓ |  |
| 25 | FMAINBOOKSTDCURRID | 本位币 | int | - | ✓ |  |
| 26 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 27 | FTRADESERIAL | 交易流水号 | varchar(50) | 50 | ✓ |  |

### 517. `T_GL_YHHDSK` — T_GL_YHHDSK(银行回单收款)

- 字段 **25** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编码 | varchar(50) | 50 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 4 | FBIZDATE | 业务日期 | datetime | - |  |  |
| 5 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 6 | FOCRRESULTID | 扫描识别结果ID | int | - | ✓ |  |
| 7 | FCREATORID | 创建人 | int | - | ✓ |  |
| 8 | FTEMPLATEID | 识别模板ID | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 10 | FACCTORGID | 核算组织 | int | - | ✓ |  |
| 11 | FPAYEE | 收款人 | int | - | ✓ |  |
| 12 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 13 | FTRADEDATE | 交易日期 | datetime | - |  |  |
| 14 | FAMOUNTFOR | 金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FAMOUNT | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FPRYERTYPE | 付款人类型 | varchar(36) | 36 | ✓ |  |
| 17 | FPAYER | 付款人 | int | - | ✓ |  |
| 18 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 19 | FPAYEEBANK | 收款人银行 | int | - | ✓ |  |
| 20 | FPAYERBANK | 付款人银行 | nvarchar(255) | 255 | ✓ |  |
| 21 | FPAYERBANKNO | 付款人银行账号 | varchar(100) | 100 | ✓ |  |
| 22 | FPAYEEBANKNO | 收款人银行账号 | int | - | ✓ |  |
| 23 | FMAINBOOKSTDCURRID | 本位币 | int | - | ✓ |  |
| 24 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 25 | FTRADESERIAL | 交易流水号 | varchar(50) | 50 | ✓ |  |

### 518. `T_HS_ACCTGRANGE` — T_HS_ACCTGRANGE（核算范围）

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTGRANGEID | 核算范围内码 | int | - | ✓ |  |
| 2 | FNUMBER | 核算范围代码 | NVARCHAR(30) | 30 | ✓ |  |
| 3 | FACCTGSYSTEMID | 核算体系内码 | int | - | ✓ |  |
| 4 | FACCTGORGID | 所属核算组织内码 | int | - | ✓ |  |
| 5 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 6 | FVALUATIONMETHOD | 核算范围内物料计价方法设置 | char(1) | 1 | ✓ |  |
| 7 | FDIVIDEDBASIS | 核算范围划分依据 | char(1) | 1 | ✓ |  |
| 8 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 11 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 12 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 13 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 14 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 15 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 16 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 17 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 18 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 19 | FUseOrgId | 使用组织 | int | - | ✓ |  |

### 519. `T_HS_ACCTGRANGEENTRY` — T_HS_ACCTGRANGEENTRY（核算范围明细）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTGRANGEID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSTOCKID | 仓库内码 | int | - | ✓ |  |
| 4 | FSTOCKORGID | 库存组织内码 | int | - | ✓ |  |
| 5 | FOwnerTypeId | 货主类型 | varchar(36) | 36 | ✓ |  |
| 6 | FOwnerID | 货主内码 | int | - | ✓ |  |
| 7 | FSeq | 序号 | int | - | ✓ |  |

### 520. `T_HS_ACCTGRANGE_L` — T_HS_ACCTGRANGE_L（核算范围多语言表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fpkid | 内码 | int | - | ✓ |  |
| 2 | FACCTGRANGEID | 核算范围内码 | int | - | ✓ |  |
| 3 | flocaleid | 语言 | int | - | ✓ |  |
| 4 | FNAME | 核算范围名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | fdescription | 备注 | nvarchar(255) | 255 |  |  |

### 521. `T_HS_APPPLUGIN` — T_HS_APPPLUGIN（存货核算服务端配置单）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCONFIGID | 配置内码 | int | - | ✓ |  |
| 2 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FACTIONTYPE | 插件ACTION枚举 | varchar(100) | 100 | ✓ |  |
| 4 | FPLUGIN | 插件 | nvarchar(510) | 510 | ✓ |  |
| 5 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |

### 522. `T_HS_APPPLUGINENTRY` — T_HS_APPPLUGINENTRY（存货核算服务端配置单表体）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FCONFIGID | 配置内码 | int | - | ✓ |  |
| 3 | FPOLICYTYPE | 策略类型 | varchar(100) | 100 | ✓ |  |
| 4 | FPLUGIN | 插件 | nvarchar(510) | 510 | ✓ |  |
| 5 | FISENABLE | 是否启用 | char(1) | 1 | ✓ |  |

### 523. `T_HS_APPPLUGIN_L` — T_HS_APPPLUGIN_L（存货核算服务端配置单多语言）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FCONFIGID | 配置内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 524. `T_HS_AcctgProcess` — T_HS_AcctgProcess(存货核算过程表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 分录内码 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FDimeEntryId | 维度内码 | int | - | ✓ |  |
| 4 | FMustSameLevel | 必须相同级次 | int | - | ✓ |  |
| 5 | FLevel | 核算级次 | int | - | ✓ |  |
| 6 | FSeq | 序列 | int | - | ✓ |  |
| 7 | FAcctgState | 核算状态 | char(1) | 1 | ✓ |  |
| 8 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |

### 525. `T_HS_AcctgProcessEntry` — T_HS_AcctgProcessEntry(存货核算过程明细表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FProcessEntryId | 核算过程内码 | int | - | ✓ |  |
| 3 | FOrdetBySeq | 第一排序字段 | int | - | ✓ |  |
| 4 | FSeqEntryId | 序列表内码 | int | - | ✓ |  |
| 5 | FIncome | 收入 | ntext | - | ✓ |  |
| 6 | FIssue | 发出 | ntext | - | ✓ |  |
| 7 | FBalance | 结存 | ntext | - | ✓ |  |
| 8 | FAcctgAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FCalDataType | 核算类型 | char(1) | 1 | ✓ |  |
| 10 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 11 | FNEEDCALAVERAGE | 是否参与加权价计算 | char(1) | 1 | ✓ |  |

### 526. `T_HS_AcctgProcessEntry_H` — T_HS_AcctgProcessEntry_H(存货核算过程明细历史表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FProcessEntryId | 核算过程内码 | int | - | ✓ |  |
| 3 | FOrdetBySeq | 第一排序字段 | int | - | ✓ |  |
| 4 | FSeqEntryId | 序列表内码 | int | - | ✓ |  |
| 5 | FIncome | 收入 | ntext | - | ✓ |  |
| 6 | FIssue | 发出 | ntext | - | ✓ |  |
| 7 | FBalance | 结存 | ntext | - | ✓ |  |
| 8 | FAcctgAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FCalDataType | 核算类型 | char(1) | 1 | ✓ |  |
| 10 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 11 | FNEEDCALAVERAGE | 是否参与加权价计算 | char(1) | 1 | ✓ |  |

### 527. `T_HS_AcctgProcess_H` — T_HS_AcctgProcess_H(存货核算过程历史表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 分录内码 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FDimeEntryId | 维度内码 | int | - | ✓ |  |
| 4 | FMustSameLevel | 必须相同级次 | int | - | ✓ |  |
| 5 | FLevel | 计算级次 | int | - | ✓ |  |
| 6 | FSeq | 序列 | int | - | ✓ |  |
| 7 | FAcctgState | 核算状态 | char(1) | 1 | ✓ |  |
| 8 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |

### 528. `T_HS_AdjustExpenseEntry` — T_HS_AdjustExpenseEntry(成本调整单费用项目)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FExpenseEntryID | 费用项目内码 | int | - | ✓ |  |
| 2 | FSeq | 序号 | int | - | ✓ |  |
| 3 | FExpenseID | 费用项目 | int | - | ✓ |  |
| 4 | FExpenseAmount | 费用金额 | decimal(23,10) | 23 |  |  |
| 5 | FEntryID | 分录内码 | int | - | ✓ |  |

### 529. `T_HS_AdjustmentBill` — T_HS_AdjustmentBill(成本调整单)

- 字段 **26** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FACCTGSYSTEMID | 核算体系代码 | int | - | ✓ |  |
| 5 | FDate | 单据日期 | datetime | - |  |  |
| 6 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 7 | FFINANCEDATE | 财务日期 | datetime | - |  |  |
| 8 | FSUPPLIERID | 往来单位 | int | - | ✓ |  |
| 9 | FBUSINESSTYPE | 业务类型 | varchar(2) | 2 | ✓ |  |
| 10 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 11 | FCREATORID | 创建人 | int | - | ✓ |  |
| 12 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 13 | FMODIFIERID | 修改人 | int | - |  |  |
| 14 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 15 | FAUDITORID | 审核人 | int | - |  |  |
| 16 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 17 | FFORBIDDERID | 作废人 | int | - |  |  |
| 18 | FFORBIDDATE | 作废日期 | datetime | - |  |  |
| 19 | FFORBIDSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 20 | FDocumentStatus | 单据状态 | char(1) | 1 | ✓ |  |
| 21 | FAcctOrgID | 核算组织 | int | - | ✓ |  |
| 22 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 23 | FIsAcctgGenerate | 是否为出库核算生成 | char(1) | 1 | ✓ |  |
| 24 | FAcctgId | 核算内码 | int | - | ✓ |  |
| 25 | FINITTYPE | 期初单据类型 | char(1) | 1 | ✓ |  |
| 26 | FINOUTINDEX | 出入库序列 | char(1) | 1 | ✓ |  |

### 530. `T_HS_AdjustmentBillEntry` — T_HS_AdjustmentBillEntry(成本调整单明细)

- 字段 **47** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSRCBILLTYPEID | 原单类型 | varchar(36) | 36 |  |  |
| 5 | FSRCBILLID | 原单内码 | int | - |  |  |
| 6 | FSRCBILLNO | 原单编码 | nvarchar(80) | 80 |  |  |
| 7 | FSRCEntryID | 原单分录内码 | int | - |  |  |
| 8 | FSRCSEQ | 原单序号 | int | - |  |  |
| 9 | FACCTGRANGEID | 核算范围 | int | - | ✓ |  |
| 10 | FMATERIALID | 物料 | int | - | ✓ |  |
| 11 | FMATERIALTYPEID | 物料类别 | int | - |  |  |
| 12 | FBASICUNITID | 基本单位 | int | - |  |  |
| 13 | FLOT | 批号 | int | - |  |  |
| 14 | FLOTNumber | 批号编码 | varchar(255) | 255 | ✓ |  |
| 15 | FBOMId | BOM编码字段 | int | - | ✓ |  |
| 16 | FMtoNo | 计划跟踪号字段 | nvarchar(255) | 255 | ✓ |  |
| 17 | FSeqId | 序列号 | nvarchar(60) | 60 | ✓ |  |
| 18 | FPROJECTNO | 项目编码 | nvarchar(60) | 60 | ✓ |  |
| 19 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 20 | FCostCenterID | 成本中心 | int | - |  |  |
| 21 | FQty | 数量 | decimal(23,10) | 23 |  |  |
| 22 | FPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 23 | FAuxPropId | 辅助属性 | int | - |  |  |
| 24 | FAdjustmentDirection | 调整方向 | char(1) | 1 | ✓ |  |
| 25 | FAdjustmentAMOUNTFor | 调整金额原币 | decimal(23,10) | 23 | ✓ |  |
| 26 | FAdjustmentAMOUNT | 调整金额 | decimal(23,10) | 23 | ✓ |  |
| 27 | FOriginalCurrencyId | 原币币别 | int | - | ✓ |  |
| 28 | FStockRate | 入库汇率 | decimal(23,10) | 23 | ✓ |  |
| 29 | FStockRateTypeID | 入库汇率类型 | int | - | ✓ |  |
| 30 | FInvoiceRate | 发票汇率 | decimal(23,10) | 23 | ✓ |  |
| 31 | FInvoiceRateTypeID | 发票汇率类型 | int | - | ✓ |  |
| 32 | FPriceDiff | 价格差异 | decimal(23,10) | 23 | ✓ |  |
| 33 | FRateDiff | 汇率差异 | decimal(23,10) | 23 | ✓ |  |
| 34 | FOwnerTypeId | 货主类型 | varchar(36) | 36 | ✓ |  |
| 35 | FOWNERID | 货主 | int | - | ✓ |  |
| 36 | FStockOrgID | 库存组织 | int | - | ✓ |  |
| 37 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 38 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 39 | FCrossPeriodAdjust | 是否跨期调整 | char(1) | 1 | ✓ |  |
| 40 | FDimeEntryId | 库存维度 | int | - | ✓ |  |
| 41 | FAcctgDimeEntryId | 存货核算维度 | int | - | ✓ |  |
| 42 | FSeqEntryId | 期初明细表中序列内码 | int | - | ✓ |  |
| 43 | FHOOKLOGID | 钩稽日志序号 | int | - | ✓ |  |
| 44 | FINVOICEBILLTYPEID | 应付单类型 | varchar(36) | 36 | ✓ |  |
| 45 | FINVOICEBILLNO | 应付单编号 | nvarchar(50) | 50 | ✓ |  |
| 46 | FINVOICESEQ | 应付单序号 | int | - | ✓ |  |
| 47 | FDEPARTMENTID | 部门 | int | - | ✓ |  |

### 531. `T_HS_AdjustmentBill_L` — T_HS_AdjustmentBill_L(调整单多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fpkid | 内码 | int | - | ✓ |  |
| 2 | FID | 单据内码 | int | - |  | PK |
| 3 | flocaleid | 语言 | int | - |  |  |
| 4 | FAdjustmentReason | 调整原因 | nvarchar(255) | 255 |  |  |

### 532. `T_HS_BATCHESTIMATE` — T_HS_BATCHESTIMATE（零成本批量暂估）

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FACCTGSYSTEMID | 核算体系 | int | - | ✓ |  |
| 4 | FACCTGORGID | 核算组织 | int | - | ✓ |  |
| 5 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 6 | FCURRENCYID | 本位币 | int | - | ✓ |  |
| 7 | FDOCUMENTSTATUS | 数据状态 | varchar(1) | 1 | ✓ |  |
| 8 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |

### 533. `T_HS_BATCHESTIMATEENTRY` — T_HS_BATCHESTIMATEENTRY（零成本批量维护表体）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 5 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |

### 534. `T_HS_BATCHESTIMATEEXPENSES` — T_HS_BATCHESTIMATEEXPENSES(零成本批量维护费用项目)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailID | FDetailID | int | - | ✓ |  |
| 2 | FEntryID | FEntryID | int | - | ✓ |  |
| 3 | FSeq | FSeq | int | - | ✓ |  |
| 4 | FEXPENSEID | FEXPENSEID | int | - | ✓ |  |
| 5 | FEXPENSEPRICE | FEXPENSEPRICE | decimal(23,10) | 23 | ✓ |  |

### 535. `T_HS_BATCHESTIMATE_L` — T_HS_BATCHESTIMATE_L（零成本批量暂估多语言表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 536. `T_HS_Balance` — T_HS_Balance（存货期初余额表）

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 分录内码 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FDimeEntryId | 维度内码 | int | - | ✓ |  |
| 4 | FQty | 数量 | decimal(23,10) | 23 | ✓ |  |
| 5 | FAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FEndInitKey | 期初期末标识 | char(1) | 1 | ✓ |  |
| 7 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 8 | FCurrentInQty | 本期入数量 | decimal(23,10) | 23 | ✓ |  |
| 9 | FOutStockQty | 本期出库数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FCurrentInAmount | 本期入金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FCurrentOutAmount | 本期出金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FYearSumQty | 本年累计入数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FYearSumAmount | 本年累计入金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FYearOutSumQty | 本年累计出数量 | decimal(23,10) | 23 | ✓ |  |
| 15 | FYearOutSumAmount | 本期累计出金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FOrdetBySeq | 第一排序字段 | int | - | ✓ |  |
| 17 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |

### 537. `T_HS_BalanceEntry` — T_HS_BalanceEntry(存货期初余额明细表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FDetailId | 主键 | int | - | ✓ |  |
| 3 | FEntryId | 存货库存表内码 | int | - | ✓ |  |
| 4 | FSeqEntryId | 序列表内码 | int | - | ✓ |  |
| 5 | FQty | 数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 8 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 9 | FENDINITKEY | 期初期末标志 | char(1) | 1 | ✓ |  |

### 538. `T_HS_BalanceEntry_H` — T_HS_BalanceEntry_H(存货期初余额明细表历史表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FDetailId | 主键 | int | - | ✓ |  |
| 3 | FEntryId | 存货库存表内码 | int | - | ✓ |  |
| 4 | FSeqEntryId | 序列表内码 | int | - | ✓ |  |
| 5 | FQty | 数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 8 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 9 | FENDINITKEY | 期初期末标志 | char(1) | 1 | ✓ |  |

### 539. `T_HS_BalanceExp` — T_HS_BalanceExp(存货期初费用表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FDetailId | 主键 | int | - | ✓ |  |
| 3 | FEntryId | 存货期初表内码 | int | - | ✓ |  |
| 4 | FExpensesItemId | 费用项目 | int | - | ✓ |  |
| 5 | FExpensesAmount | 费用金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 7 | FCurrentInAmount | 本期入金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FCurrentOutAmount | 本期出金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FYearSumAmount | 本年累计入金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FYearOutSumAmount | 本期累计出金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 12 | FENDINITKEY | 期初期末标志 | char(1) | 1 | ✓ |  |

### 540. `T_HS_BalanceExpEntry` — T_HS_BalanceExpEntry(库存维度期初费用明细表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FSubDetailId | 主键 | int | - | ✓ |  |
| 3 | FDetailId | 库存期初明细表内码 | int | - | ✓ |  |
| 4 | FExpensesItemId | 费用项目 | int | - | ✓ |  |
| 5 | FAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 7 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 8 | FENDINITKEY | 期初期末标志 | char(1) | 1 | ✓ |  |

### 541. `T_HS_BalanceExpEntry_H` — T_HS_BalanceExpEntry_H(库存维度期初费用明细表历史表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FSubDetailId | 主键 | int | - | ✓ |  |
| 3 | FDetailId | 库存期初明细表内码 | int | - | ✓ |  |
| 4 | FExpensesItemId | 费用项目 | int | - | ✓ |  |
| 5 | FAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 7 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 8 | FENDINITKEY | 期初期末标志 | char(1) | 1 | ✓ |  |

### 542. `T_HS_BalanceExp_H` — T_HS_BalanceExp_H(存货期初费用历史表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FDetailId | 主键 | int | - | ✓ |  |
| 3 | FEntryId | 存货期初表内码 | int | - | ✓ |  |
| 4 | FExpensesItemId | 费用项目 | int | - | ✓ |  |
| 5 | FExpensesAmount | 费用金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 7 | FCurrentInAmount | 本期入金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FCurrentOutAmount | 本期出金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FYearSumAmount | 本年累计入金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FYearOutSumAmount | 本期累计出金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 12 | FENDINITKEY | 期初期末标志 | char(1) | 1 | ✓ |  |

### 543. `T_HS_Balance_H` — T_HS_Balance_H（存货期初余额历史表）

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 分录内码 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FDimeEntryId | 维度内码 | int | - | ✓ |  |
| 4 | FQty | 数量 | decimal(23,10) | 23 | ✓ |  |
| 5 | FAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FEndInitKey | 期初期末标识 | char(1) | 1 | ✓ |  |
| 7 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 8 | FCurrentInQty | 本期入数量 | decimal(23,10) | 23 | ✓ |  |
| 9 | FOutStockQty | 本期出库数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FCurrentInAmount | 本期入金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FCurrentOutAmount | 本期出金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FYearSumQty | 本年累计入数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FYearSumAmount | 本年累计入金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FYearOutSumQty | 本年累计出数量 | decimal(23,10) | 23 | ✓ |  |
| 15 | FYearOutSumAmount | 本期累计出金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FOrdetBySeq | 第一排序字段 | int | - | ✓ |  |
| 17 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |

### 544. `T_HS_CALDIMENSIONS` — T_HS_CALDIMENSIONS（存货核算计算维度表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDIMENSIONID | 核算结果维度内码 | int | - | ✓ |  |
| 2 | FACCTSYSTEMID | 核算体系 | int | - | ✓ |  |
| 3 | FFinOrgID | 核算组织 | int | - | ✓ |  |
| 4 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 5 | FSALVAGESETTYPE | 残值率设置模式 | char(1) | 1 | ✓ |  |

### 545. `T_HS_CHECKOUTPROCESS` — T_HS_CHECKOUTPROCESS（存货期末结账进度表）

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTGID | 核算内码 | int | - | ✓ |  |
| 2 | FCHECKOUTITEM | 结账项目 | varchar(10) | 10 | ✓ |  |
| 3 | FSTATUS | 结账项目状态 | char(1) | 1 | ✓ |  |
| 4 | FNEEDTRANSACTION | 是否需要事务处理 | char(1) | 1 | ✓ |  |
| 5 | FCHECKOUTTYPE | 结账类型 | char(1) | 1 | ✓ |  |
| 6 | FOPERATETIME | 操作时间 | datetime | - | ✓ |  |
| 7 | FAPPPROCESSID | 应用服务器进程内码 | int | - | ✓ |  |
| 8 | FCOMPUTERNAME | 应用服务器名称 | nvarchar(200) | 200 | ✓ |  |

### 546. `T_HS_COSTEXPITEMREL` — T_HS_COSTEXPITEMREL(要素费用成本项目关系表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FAPPLYFUNCTION | 适用功能 | char(1) | 1 | ✓ |  |
| 3 | FAPPLYORGID | 适用核算组织 | int | - | ✓ |  |

### 547. `T_HS_COSTEXPITEMRELENTRY` — T_HS_COSTEXPITEMRELENTRY(要素费用成本项目关系表表体)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FSEQ | 序号 | int | - | ✓ |  |
| 3 | FID | 内码 | int | - |  | PK |
| 4 | FCOSTITEMID | 成本项目 | int | - | ✓ |  |
| 5 | FCOSTITEMTYPE | 本项目形态 | char(1) | 1 | ✓ |  |
| 6 | FCOSTCENTERPRO | 成本中心属性 | char(1) | 1 | ✓ |  |
| 7 | FEXPENSETYPE | 费用类型 | char(1) | 1 | ✓ |  |

### 548. `T_HS_COSTEXPITEMRELENTRYEXP` — T_HS_COSTEXPITEMRELENTRYEXP(要素费用成本项目关系表表体费用要素明细)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FEXPENSEITEMID | 费用要素 | int | - | ✓ |  |

### 549. `T_HS_COSTEXPITEMRELENTRYWRK` — T_HS_COSTEXPITEMRELENTRYWRK(要素费用成本项目关系表表体作业活动明细)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FWORKACTIVITEID | 作业活动 | int | - | ✓ |  |

### 550. `T_HS_COSTITEM` — T_HS_COSTITEM(成本项目)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCOSTITEMID | 成本项目内码 | int | - | ✓ |  |
| 2 | FNUMBER | 成本项目代码 | NVARCHAR(30) | 30 | ✓ |  |
| 3 | FCOSTITEMTYPE | 成本项目形态 | char(1) | 1 | ✓ |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 6 | FMODIFIERID | 修改人 | int | - |  |  |
| 7 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 8 | FAPPROVERID | 审核人 | int | - |  |  |
| 9 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 10 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 11 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 12 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 13 | FDocumentStatus | 单据状态 | char(1) | 1 | ✓ |  |
| 14 | FISMATERIAL | 是否材料类 | char(1) | 1 | ✓ |  |

### 551. `T_HS_COSTITEM_L` — T_HS_COSTITEM_L(成本项目多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fpkid | 内码 | int | - | ✓ |  |
| 2 | FCOSTITEMID | 成本项目内码 | int | - | ✓ |  |
| 3 | FLocaleId | 语言 | int | - | ✓ |  |
| 4 | FNAME | 成本项目名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDescription | 备注 | nvarchar(255) | 255 |  |  |

### 552. `T_HS_Expenses` — T_HS_Expenses(费用表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FSeqEntryId | 序列表内码 | int | - | ✓ |  |
| 3 | FExpensesItemId | 费用项目 | int | - | ✓ |  |
| 4 | FExpensesAmount | 费用金额 | decimal(23,10) | 23 | ✓ |  |
| 5 | FAcctgAmount | 核算金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FAdjAmount | 调整金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FSurplusAmount | 已被下游单据引用剩余金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |

### 553. `T_HS_ExpensesProcess` — T_HS_ExpensesProcess(费用计算过程表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FProcessEntryId | 核算过程内码 | int | - | ✓ |  |
| 3 | FOrdetBySeq | 第一排序字段 | int | - | ✓ |  |
| 4 | FSeqEntryId | 序列表内码 | int | - | ✓ |  |
| 5 | FExpensesItemId | 费用项目 | int | - | ✓ |  |
| 6 | FExpensesAmount | 费用金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FAcctgAmount | 核算金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FIncome | 收入 | ntext | - | ✓ |  |
| 9 | FIssue | 发出 | ntext | - | ✓ |  |
| 10 | FBalance | 结存 | ntext | - | ✓ |  |
| 11 | FCalDataType | 核算类型 | char(1) | 1 | ✓ |  |
| 12 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |

### 554. `T_HS_ExpensesProcess_H` — T_HS_ExpensesProcess_H(费用计算过程表历史表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FProcessEntryId | 核算过程内码 | int | - | ✓ |  |
| 3 | FOrdetBySeq | 第一排序字段 | int | - | ✓ |  |
| 4 | FSeqEntryId | 序列表内码 | int | - | ✓ |  |
| 5 | FExpensesItemId | 费用项目 | int | - | ✓ |  |
| 6 | FExpensesAmount | 费用金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FAcctgAmount | 核算金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FIncome | 收入 | ntext | - | ✓ |  |
| 9 | FIssue | 发出 | ntext | - | ✓ |  |
| 10 | FBalance | 结存 | ntext | - | ✓ |  |
| 11 | FCalDataType | 核算类型 | char(1) | 1 | ✓ |  |
| 12 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |

### 555. `T_HS_Expenses_H` — T_HS_Expenses_H(费用历史表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FSeqEntryId | 序列表内码 | int | - | ✓ |  |
| 3 | FExpensesItemId | 费用项目 | int | - | ✓ |  |
| 4 | FExpensesAmount | 费用金额 | decimal(23,10) | 23 | ✓ |  |
| 5 | FAcctgAmount | 核算金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FAdjAmount | 调整金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FSurplusAmount | 已被下游单据引用剩余金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |

### 556. `T_HS_Expenses_LK` — T_HS_Expenses_LK(费用表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSubDetailId | 主键 | int | - | ✓ |  |
| 2 | FDetailId | 序列对象表关联内码 | int | - | ✓ |  |
| 3 | FAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 4 | FExpensesItemId | 费用项目内码 | int | - | ✓ |  |
| 5 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 6 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |

### 557. `T_HS_INITCALCULATE` — T_HS_INITCALCULATE(初始核算体系表头)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FBillNo | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 4 | FACCTGSYSTEMID | 核算体系代码 | int | - | ✓ |  |
| 5 | FACCTGORGID | 核算组织代码 | int | - | ✓ |  |
| 6 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 7 | FLOCCURRENCYID | 币别 | int | - | ✓ |  |
| 8 | FStockOrgID | 库存组织 | int | - | ✓ |  |
| 9 | FStockID | 仓库 | int | - | ✓ |  |

### 558. `T_HS_INITCALCULATEENTRY` — T_HS_INITCALCULATEENTRY(初始核算数据维护明细表)

- 字段 **41** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FACCTGRANGEID | 核算范围代码 | int | - | ✓ |  |
| 5 | FSTOCKID | 仓库代码 | int | - | ✓ |  |
| 6 | FMATERIALID | 物料代码 | int | - | ✓ |  |
| 7 | FMODEL | 规格型号 | nvarchar(100) | 100 | ✓ |  |
| 8 | FVALUATIONMETHOD | 计价方法 | char(1) | 1 | ✓ |  |
| 9 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 10 | FLOT | 批号 | int | - | ✓ |  |
| 11 | FBOMNO | BOM编号 | int | - |  |  |
| 12 | FPLANNO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 13 | FPROJECTNO | 项目编号 | nvarchar(255) | 255 |  |  |
| 14 | FSEQUENCENO | 序列号 | nvarchar(255) | 255 |  |  |
| 15 | FUNITID | 库存主单位 | int | - | ✓ |  |
| 16 | FSTOCKINSEQ | 入库序号 | int | - | ✓ |  |
| 17 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 18 | FYTDQTY | 年初数量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FYRTOTALQTY | 本年累计收入数量 | decimal(23,10) | 23 | ✓ |  |
| 20 | FYSTOTALQTY | 本年累计发出数量 | decimal(23,10) | 23 | ✓ |  |
| 21 | FINITQTY | 期初数量 | decimal(23,10) | 23 | ✓ |  |
| 22 | FYTDAMOUNT | 年初金额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FYRECEIVEAMOUNT | 本年累计收入金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FYSENDAMOUNT | 本年累计发出金额 | decimal(23,10) | 23 | ✓ |  |
| 25 | FINITAMOUNT | 期初金额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FYTDTOTALAMOUNT | 年初合计金额 | decimal(23,10) | 23 | ✓ |  |
| 27 | FYRTOTALAMOUNT | 本年累计收入合计金额 | decimal(23,10) | 23 | ✓ |  |
| 28 | FYSTOTALAMOUNT | 本年累计发出合计金额 | decimal(23,10) | 23 | ✓ |  |
| 29 | FINITTOTALAMOUNT | 期初合计金额 | decimal(23,10) | 23 | ✓ |  |
| 30 | FINITPRICE | 期初单价 | decimal(23,10) | 23 | ✓ |  |
| 31 | FZEROCOST | 零成本 | char(1) | 1 | ✓ |  |
| 32 | FCOMMENT | 备注 | nvarchar(255) | 255 |  |  |
| 33 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 34 | FOWNERID | 货主内码 | int | - | ✓ |  |
| 35 | FSTOCKORGID | 库存组织内码 | int | - | ✓ |  |
| 36 | FSTOCKPLACEID | 仓位内码 | int | - |  |  |
| 37 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 38 | FSOURCEID | 核算fid | int | - |  |  |
| 39 | FSOURCEENTRYID | 核算fentryid | int | - |  |  |
| 40 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 41 | FEXPIRYDATE | 失效日期 | datetime | - |  |  |

### 559. `T_HS_INITEXPENSEDETAIL` — T_HS_INITEXPENSEDETAIL(初始核算数据费用项目金额明细表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 分录内码 | int | - | ✓ |  |
| 2 | FENTRYID | 父分录内码 | int | - | ✓ | PK |
| 3 | FEXPENSEID | 费用项目内码 | int | - | ✓ |  |
| 4 | FEXPYTDAMOUNT | 年初金额(费用项目) | decimal(23,10) | 23 | ✓ |  |
| 5 | FEXPYRECEIVEAMOUNT | 本年累计收入金额(费用项目) | decimal(23,10) | 23 | ✓ |  |
| 6 | FEXPYSENDAMOUNT | 本年累计发出金额(费用项目) | decimal(23,10) | 23 | ✓ |  |
| 7 | FEXPINITAMOUNT | 期初金额(费用项目) | decimal(23,10) | 23 | ✓ |  |

### 560. `T_HS_INSTOCKHOOK` — T_HS_INSTOCKHOOK（入库暂估表）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 4 | FACCTGSYSTEMID | 核算体系 | int | - | ✓ |  |
| 5 | FACCTGORGID | 核算组织 | int | - | ✓ |  |
| 6 | FACCTGPOLICYID | 会计政策 | int | - | ✓ |  |
| 7 | FYEAR | 年 | smallint | - | ✓ |  |
| 8 | FPERIOD | 期间 | smallint | - | ✓ |  |
| 9 | FCURRENCY | 核算币别 | int | - | ✓ |  |
| 10 | FBILLDATE | 单据日期 | datetime | - | ✓ |  |

### 561. `T_HS_INSTOCKHOOKENTRY` — T_HS_INSTOCKHOOKENTRY（入库暂估表体）

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSUPPLIERID | 供应商 | int | - | ✓ |  |
| 4 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 5 | FUNHOOKQTY | 未勾稽数量 | decimal(23, 10) | 23 | ✓ |  |
| 6 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 7 | FUNHOOKAMOUNT | 未勾稽金额 | decimal(23, 10) | 23 | ✓ |  |
| 8 | FSRCBILLNO | 单据编码 | nvarchar(255) | 255 | ✓ |  |
| 9 | FSRCBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |

### 562. `T_HS_InivBalance` — T_HS_InivBalance(即时库存期初余额表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 分录内码 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FAcctgDimeEntryId | 存货维度内码 | int | - | ✓ |  |
| 4 | FDimeEntryId | 维度内码 | int | - | ✓ |  |
| 5 | FQty | 数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FEndInitKey | 期初期末标识 | char(1) | 1 | ✓ |  |
| 8 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 9 | FCurrentInQty | 本期入数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FOutStockQty | 本期出库数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FCurrentInAmount | 本期入金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCurrentOutAmount | 本期出金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FYearSumQty | 本年累计数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FYearSumAmount | 本年累计金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FYearOutSumQty | 本年累计出数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FYearOutSumAmount | 本期累计出金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |

### 563. `T_HS_InivBalanceEntry` — T_HS_InivBalanceEntry(库存维度期初明细)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FDetailId | 主键 | int | - | ✓ |  |
| 3 | FEntryId | 即时库存表内码 | int | - | ✓ |  |
| 4 | FSeqEntryId | 序列表内码 | int | - | ✓ |  |
| 5 | FQty | 数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 8 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 9 | FENDINITKEY | 期初期末标志 | char(1) | 1 | ✓ |  |

### 564. `T_HS_InivBalanceEntry_H` — T_HS_InivBalanceEntry_H(库存维度期初明细历史表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FDetailId | 主键 | int | - | ✓ |  |
| 3 | FEntryId | 即时库存表内码 | int | - | ✓ |  |
| 4 | FSeqEntryId | 序列表内码 | int | - | ✓ |  |
| 5 | FQty | 数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 8 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 9 | FENDINITKEY | 期初期末标志 | char(1) | 1 | ✓ |  |

### 565. `T_HS_InivBalanceExp` — T_HS_InivBalanceExp(即时库存期初费用表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FDetailId | 主键 | int | - | ✓ |  |
| 3 | FEntryId | 即时库存表内码 | int | - | ✓ |  |
| 4 | FExpensesItemId | 费用项目 | int | - | ✓ |  |
| 5 | FExpensesAmount | 费用金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 7 | FCurrentInAmount | 本期入金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FCurrentOutAmount | 本期出金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FYearOutSumAmount | 本期累计出金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FYearSumAmount | 本年累计入金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 12 | FENDINITKEY | 期初期末标志 | char(1) | 1 | ✓ |  |

### 566. `T_HS_InivBalanceExpEntry` — T_HS_InivBalanceExpEntry(库存维度期初费用明细表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FSubDetailId | 主键 | int | - | ✓ |  |
| 3 | FDetailId | 库存期初明细表内码 | int | - | ✓ |  |
| 4 | FExpensesItemId | 费用项目 | int | - | ✓ |  |
| 5 | FAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 7 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 8 | FENDINITKEY | 期初期末标志 | char(1) | 1 | ✓ |  |

### 567. `T_HS_InivBalanceExpEntry_H` — T_HS_InivBalanceExpEntry_H(库存维度期初费用明细表历史表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FSubDetailId | 主键 | int | - | ✓ |  |
| 3 | FDetailId | 库存期初明细表内码 | int | - | ✓ |  |
| 4 | FExpensesItemId | 费用项目 | int | - | ✓ |  |
| 5 | FAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 7 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 8 | FENDINITKEY | 期初期末标志 | char(1) | 1 | ✓ |  |

### 568. `T_HS_InivBalanceExp_H` — T_HS_InivBalanceExp_H(即时库存期初费用历史表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FDetailId | 主键 | int | - | ✓ |  |
| 3 | FEntryId | 即时库存表内码 | int | - | ✓ |  |
| 4 | FExpensesItemId | 费用项目 | int | - | ✓ |  |
| 5 | FExpensesAmount | 费用金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 7 | FCurrentInAmount | 本期入金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FCurrentOutAmount | 本期出金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FYearSumAmount | 本年累计入金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FYearOutSumAmount | 本期累计出金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 12 | FENDINITKEY | 期初期末标志 | char(1) | 1 | ✓ |  |

### 569. `T_HS_InivBalance_H` — T_HS_InivBalance_H(即时库存期初余额历史表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 分录内码 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FDimeEntryId | 维度内码 | int | - | ✓ |  |
| 4 | FAcctgDimeEntryId | 存货维度内码 | int | - | ✓ |  |
| 5 | FQty | 数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FEndInitKey | 期初期末标识 | char(1) | 1 | ✓ |  |
| 8 | FBeginAdjAmount | 期初金额（排除期初调整的金额） | decimal(23,10) | 23 | ✓ |  |
| 9 | FCurrentInQty | 本期入数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FOutStockQty | 本期出库数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FCurrentInAmount | 本期入金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCurrentOutAmount | 本期出金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FYearSumQty | 本年累计入数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FYearSumAmount | 本年累计入金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FYearOutSumQty | 本年累计出数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FYearOutSumAmount | 本期累计出金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |

### 570. `T_HS_InivStockDimension` — T_HS_InivStockDimension(库存属性维度)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 库存维度内码 | int | - | ✓ |  |
| 2 | FDimeEntryId | 存货维度内码 | int | - | ✓ |  |
| 3 | FMaterialId | 物料 | int | - | ✓ |  |
| 4 | FLOT | 批号 | int | - | ✓ |  |
| 5 | FCargoOwnerType | 货主类型 | varchar(36) | 36 | ✓ |  |
| 6 | FCargoOwnerId | 货主 | int | - | ✓ |  |
| 7 | FStockOrgId | 库存组织 | int | - | ✓ |  |
| 8 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 9 | FAuxPropId | 辅助属性 | int | - | ✓ |  |
| 10 | FStockId | 仓库 | int | - | ✓ |  |
| 11 | FStockLocId | 仓位 | int | - | ✓ |  |
| 12 | FBOMId | BOM编码 | int | - | ✓ |  |
| 13 | FMtoNo | 计划跟踪号 | nvarchar(255) | 255 | ✓ |  |
| 14 | FPROJECTNO | 项目编码 | nvarchar(60) | 60 | ✓ |  |
| 15 | FStockState | 存货库存状态 | char(1) | 1 | ✓ |  |

### 571. `T_HS_OUTACCTG` — T_HS_OUTACCTG（出库核算表）

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FDate | 日期 | datetime | - |  |  |
| 3 | FDIMENSIONID | 核算结果维度内码 | int | - | ✓ |  |
| 4 | FYear | 会计年 | int | - | ✓ |  |
| 5 | FPeriod | 会计期间 | int | - | ✓ |  |
| 6 | FIsAcctging | 是否核算中 | char(1) | 1 |  |  |
| 7 | FAcctgSchedule | 核算完成进度 | int | - |  |  |
| 8 | FAcctgStartDate | 核算开始时间 | datetime | - |  |  |
| 9 | FAcctgEndDate | 核算结束时间 | datetime | - |  |  |
| 10 | FComputeId | 计算任务key | varchar(80) | 80 | ✓ |  |
| 11 | FIsSeriousErr | 是否有立即中断错误导致不核算 | char(1) | 1 | ✓ |  |
| 12 | FIsAcctgForOver | 是否已经核算过 | char(1) | 1 | ✓ |  |
| 13 | FINESTIMATEDATE | 入库维护时间 | datetime | - |  |  |
| 14 | FCHCKOUTDATE | 结账操作时间 | datetime | - |  |  |
| 15 | FINVENTORYACCTEDATE | 采购入库核算结束时间 | datetime | - |  |  |

### 572. `T_HS_OUTACCTGCHECK` — T_HS_OUTACCTGCHECK(出库核算检查结果表)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 分录内码 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FProcessEntryId | 核算过程表内码 | int | - | ✓ |  |
| 5 | FBillType | 单据类型 | varchar(36) | 36 | ✓ |  |
| 6 | FBillFromId | 业务对象ID | varchar(36) | 36 | ✓ |  |
| 7 | FBillId | 单据内码 | int | - | ✓ |  |
| 8 | FBillEntryId | 单据分录内码 | int | - | ✓ |  |
| 9 | FBillSeq | 业务单据的行号 | int | - | ✓ |  |
| 10 | FCheckId | 检查人 | int | - | ✓ |  |
| 11 | FBillCheckItem | 检查项目 | int | - | ✓ |  |
| 12 | FBillCheckResult | 检查结果 | varchar(10) | 10 | ✓ |  |
| 13 | FBillNo | 单据编码 | varchar(80) | 80 | ✓ |  |
| 14 | FShowMode | 展示方式 | varchar(10) | 10 | ✓ |  |
| 15 | FDescription | 详细信息 | ntext | - |  |  |
| 16 | FHelpMsg | 操作建议 | nvarchar(510) | 510 | ✓ |  |

### 573. `T_HS_OUTACCTGCHECKENTRY` — T_HS_OUTACCTGCHECKENTRY(出库核算检查结果明细表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailId | 内码 | int | - | ✓ |  |
| 2 | FEntryId | 分录内码 | int | - | ✓ |  |
| 3 | FProcessEntryId | 核算过程表内码 | int | - | ✓ |  |
| 4 | FBillType | 单据类型 | varchar(36) | 36 | ✓ |  |
| 5 | FBillFromId | 业务对象ID | varchar(36) | 36 | ✓ |  |
| 6 | FBillId | 单据内码 | int | - | ✓ |  |
| 7 | FBillEntryId | 单据分录内码 | int | - | ✓ |  |
| 8 | FBillSeq | 业务单据的行号 | int | - | ✓ |  |
| 9 | FBillNo | 单据编码 | varchar(80) | 80 | ✓ |  |
| 10 | FShowMode | 展示方式 | varchar(10) | 10 | ✓ |  |
| 11 | FDescription | 详细信息 | ntext | - |  |  |
| 12 | FHelpMsg | 操作建议 | nvarchar(510) | 510 | ✓ |  |

### 574. `T_HS_OUTSTOCKACCTGDATA` — T_HS_OUTSTOCKACCTGDATA(出入库数据缓存表)

- 字段 **55** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTGID | 核算内码 | int | - | ✓ |  |
| 2 | FACCTGSTARTDATE | 核算开始时间 | datetime | - |  |  |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FINDEXENTRYID | 配置表内码 | int | - | ✓ |  |
| 5 | FACCTGRANGEID | 核算范围内码 | int | - | ✓ |  |
| 6 | FVALUATIONMETHOD | 计价方法 | char(1) | 1 | ✓ |  |
| 7 | FINOUTINDEX | 出入库序列 | char(1) | 1 | ✓ |  |
| 8 | FOUTINSTOCKTYPE | 出入库类型 | varchar(2) | 2 | ✓ |  |
| 9 | FMATERIALPROPERTIES | 物料属性 | varchar(2) | 2 |  |  |
| 10 | FMATERIALTYPE | 物料类别 | int | - | ✓ |  |
| 11 | FBILLFROMID | 单据标识 | varchar(36) | 36 | ✓ |  |
| 12 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 13 | FBILLID | 单据内码 | int | - | ✓ |  |
| 14 | FBILLNO | 单据编码 | varchar(80) | 80 | ✓ |  |
| 15 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 16 | FBILLDATEFIELD | 财务日期 | datetime | - |  |  |
| 17 | FCreateDateField | 创建日期 | datetime | - |  |  |
| 18 | FBILLENTRYID | 单据分录内码 | int | - | ✓ |  |
| 19 | FBILLSEQID | 单据分录序号 | int | - |  |  |
| 20 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 21 | FSTOCKID | 仓库内码 | int | - | ✓ |  |
| 22 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 23 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 24 | FMASTERID | 物料master内码 | int | - | ✓ |  |
| 25 | FBASEUNITID | 基本单位内码 | int | - | ✓ |  |
| 26 | FDeptId | 部门内码 | int | - | ✓ |  |
| 27 | FPRODUCTID | 产品内码 | int | - | ✓ |  |
| 28 | FLOT | 批号内码 | int | - |  |  |
| 29 | FLOTNUMBER | 批号编码 | varchar(255) | 255 |  |  |
| 30 | FBOMID | 物料清单内码 | int | - |  |  |
| 31 | FPROJECTNO | 项目编码 | varchar(60) | 60 |  |  |
| 32 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 33 | FAUXPROPID | 辅助属性 | int | - |  |  |
| 34 | FCARGOOWNERTYPE | 货主类别 | varchar(36) | 36 | ✓ |  |
| 35 | FCARGOOWNERID | 货主 | int | - | ✓ |  |
| 36 | FTRANSFERBIZTYPE | 调拨业务类型 | varchar(30) | 30 | ✓ |  |
| 37 | FTransferDirect | 调拨方向 | varchar(30) | 30 | ✓ |  |
| 38 | FTRANSFERMODE | 调拨方式 | varchar(30) | 30 | ✓ |  |
| 39 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 40 | FPATHLOSSQTY | 途损数量 | decimal(23,10) | 23 | ✓ |  |
| 41 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 42 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 43 | FISOTHERACCTG | 是否为其他出库核算 | char(1) | 1 | ✓ |  |
| 44 | FISSETTLE | 是否为引入价格 | char(1) | 1 | ✓ |  |
| 45 | FSTOCKSTATUSID | 库存状态内码 | int | - | ✓ |  |
| 46 | FStockStateType | 库存状态类型 | char(1) | 1 | ✓ |  |
| 47 | FIsAcctgBill | 是否为核算单据修改成本 | char(1) | 1 | ✓ |  |
| 48 | FGiveAway | 是否为赠品字段 | char(1) | 1 | ✓ |  |
| 49 | FOrderNumber | 生产订单号 | varchar(510) | 510 | ✓ |  |
| 50 | FOrderEntryId | 生产订单分录内码 | int | - | ✓ |  |
| 51 | FOrderNumberSeq | 生产订单分录序号 | int | - | ✓ |  |
| 52 | FISFIXEDAMOUNT | 是否为固定金额 | char(1) | 1 | ✓ |  |
| 53 | FISGENFORIOS | 是否跨组织间产生 | char(1) | 1 | ✓ |  |
| 54 | FPARENTROWID | 父项行内码 | varchar(36) | 36 | ✓ |  |
| 55 | FACCTGPRICESOURCE | 成本核算来源 | varchar(2) | 2 | ✓ |  |

### 575. `T_HS_OtherCalAlloc` — T_HS_OtherCalAlloc（其他存货核算分配权重结果表）

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FYear | 会计年度 | int | - | ✓ |  |
| 2 | FPeriod | 会计期间 | int | - | ✓ |  |
| 3 | FAcctSystemID | 核算体系 | int | - | ✓ |  |
| 4 | FACCTGORGID | 核算组织 | int | - | ✓ |  |
| 5 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 6 | FBillTypeID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 7 | FBUSINESSTYPE | 事务类型 | nvarchar(20) | 20 | ✓ |  |
| 8 | FBillFormID | 单据标识 | varchar(36) | 36 | ✓ |  |
| 9 | FEntryID | 分录内码 | int | - | ✓ |  |
| 10 | FConvertType | 转换类型 | varchar(20) | 20 | ✓ |  |
| 11 | FSrcEntryID | 转换前单据分录内码 | int | - | ✓ |  |
| 12 | FWeightQty | 分配权重 | decimal(23,10) | 23 | ✓ |  |
| 13 | FQueity | 分配系数 | decimal(23,10) | 23 | ✓ |  |

### 576. `T_HS_OutInStockSeq` — T_HS_OutInStockSeq(出入库序列表)

- 字段 **53** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FEntryId | 分录内码 | int | - | ✓ |  |
| 3 | FProcessEntryId | 核算过程内码 | int | - | ✓ |  |
| 4 | FDimeEntryId | 维度内码 | int | - | ✓ |  |
| 5 | FAcctgDimeEntryId | 存货维度内码 | int | - | ✓ |  |
| 6 | FIndexEntryId | 配置单分录内码 | int | - | ✓ |  |
| 7 | FSeq | 序列 | int | - | ✓ |  |
| 8 | FInOutIndex | 出入库序列 | char(1) | 1 | ✓ |  |
| 9 | FOutInStockType | 出库类型 | varchar(2) | 2 | ✓ |  |
| 10 | FBillTypeId | 单据类型 | varchar(36) | 36 | ✓ |  |
| 11 | FBillFromId | 业务对象ID | varchar(36) | 36 | ✓ |  |
| 12 | FBillId | 单据内码 | int | - | ✓ |  |
| 13 | FBillNo | 单据编码 | varchar(80) | 80 | ✓ |  |
| 14 | FBillDate | 业务日期 | datetime | - |  |  |
| 15 | FBillEntryId | 单据分录内码 | int | - | ✓ |  |
| 16 | FBillSeqId | 单据序号 | int | - | ✓ |  |
| 17 | FProductId | 产品 | int | - | ✓ |  |
| 18 | FDeptId | 部门 | int | - | ✓ |  |
| 19 | FBaseUnitId | 基本单位内码 | int | - | ✓ |  |
| 20 | FQty | 数量 | decimal(23,10) | 23 | ✓ |  |
| 21 | FPathLossQty | 途损数量 | decimal(23,10) | 23 | ✓ |  |
| 22 | FPrice | 单价 | decimal(23,10) | 23 | ✓ |  |
| 23 | FAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FAcctgPrice | 核算单价 | decimal(23,10) | 23 | ✓ |  |
| 25 | FAcctgAmount | 核算金额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FAdjAmount | 调整金额 | decimal(23,10) | 23 | ✓ |  |
| 27 | FSurplusQty | 已被下游单据引用剩余数量 | decimal(23,10) | 23 | ✓ |  |
| 28 | FSurplusAmount | 已被下游单据引用剩余金额 | decimal(23,10) | 23 | ✓ |  |
| 29 | FVoucherLog | 生成凭证标识 | char(1) | 1 | ✓ |  |
| 30 | FIsFixedAmount | 是否固定金额 | char(1) | 1 | ✓ |  |
| 31 | FTransferDirect | 方向 | varchar(30) | 30 |  |  |
| 32 | FTransferMode | 调拨方式 | varchar(30) | 30 |  |  |
| 33 | FTransferBizType | 调拨业务类型 | varchar(30) | 30 |  |  |
| 34 | FDocumentStatus | 单据状态 | char(1) | 1 |  |  |
| 35 | FIsOtherAcctg | 是否为其他出库核算 | char(1) | 1 | ✓ |  |
| 36 | FIsSettle | 是否结算 | char(1) | 1 | ✓ |  |
| 37 | FProphaseAdjSign | 前期入库调整标志 | char(1) | 1 | ✓ |  |
| 38 | FIsAcctgBill | 是否核算单据修改单价 | char(1) | 1 |  |  |
| 39 | FIsUpdateSrcBill | 是否需要更新源单 | char(1) | 1 | ✓ |  |
| 40 | FBUSINESSTYPE | 调整单业务类型 | varchar(2) | 2 | ✓ |  |
| 41 | FGiveAway | 是否赠品 | char(1) | 1 | ✓ |  |
| 42 | FOrderNumber | 工单编号 | varchar(510) | 510 | ✓ |  |
| 43 | FOrderNumberSeq | 工单行号 | int | - | ✓ |  |
| 44 | FOrderEntryId | 工单行内码 | int | - | ✓ |  |
| 45 | FProductDimeId | 生产订单维度内码 | int | - | ✓ |  |
| 46 | FPROORDERTYPE | 工单类型 | varchar(20) | 20 |  |  |
| 47 | FISCALED | 是否核算过 | char(1) | 1 | ✓ |  |
| 48 | FISGENFORIOS | 是否跨组织间产生 | char(1) | 1 | ✓ |  |
| 49 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 50 | FPARENTROWID | 父项行内码 | varchar(36) | 36 | ✓ |  |
| 51 | FACCTGPRICESOURCE | 成本核算来源 | varchar(2) | 2 | ✓ |  |
| 52 | FACCTGPRICEDATE | 成本核算时间 | datetime | - |  |  |
| 53 | FACCTGVOUCHERDATE | 凭证生成时间 | datetime | - |  |  |

### 577. `T_HS_OutInStockSeq_H` — T_HS_OutInStockSeq_H(出入库序列历史表)

- 字段 **53** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 2 | FEntryId | 分录内码 | int | - | ✓ |  |
| 3 | FProcessEntryId | 核算过程内码 | int | - | ✓ |  |
| 4 | FDimeEntryId | 维度内码 | int | - | ✓ |  |
| 5 | FAcctgDimeEntryId | 存货维度内码 | int | - | ✓ |  |
| 6 | FIndexEntryId | 配置单分录内码 | int | - | ✓ |  |
| 7 | FSeq | 序列 | int | - | ✓ |  |
| 8 | FInOutIndex | 出入库序列 | char(1) | 1 | ✓ |  |
| 9 | FOutInStockType | 出库类型 | varchar(2) | 2 | ✓ |  |
| 10 | FBillTypeId | 单据类型 | varchar(36) | 36 | ✓ |  |
| 11 | FBillFromId | 业务对象ID | varchar(36) | 36 | ✓ |  |
| 12 | FBillId | 单据内码 | int | - | ✓ |  |
| 13 | FBillNo | 单据编码 | varchar(80) | 80 | ✓ |  |
| 14 | FBillDate | 业务日期 | datetime | - |  |  |
| 15 | FBillEntryId | 单据分录内码 | int | - | ✓ |  |
| 16 | FBillSeqId | 单据序号 | int | - | ✓ |  |
| 17 | FProductId | 产品 | int | - | ✓ |  |
| 18 | FDeptId | 部门 | int | - | ✓ |  |
| 19 | FBaseUnitId | 基本单位内码 | int | - | ✓ |  |
| 20 | FQty | 数量 | decimal(23,10) | 23 | ✓ |  |
| 21 | FPathLossQty | 途损数量 | decimal(23,10) | 23 | ✓ |  |
| 22 | FPrice | 单价 | decimal(23,10) | 23 | ✓ |  |
| 23 | FAmount | 金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FAcctgPrice | 核算单价 | decimal(23,10) | 23 | ✓ |  |
| 25 | FAcctgAmount | 核算金额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FAdjAmount | 调整金额 | decimal(23,10) | 23 | ✓ |  |
| 27 | FSurplusQty | 已被下游单据引用剩余数量 | decimal(23,10) | 23 | ✓ |  |
| 28 | FSurplusAmount | 已被下游单据引用剩余金额 | decimal(23,10) | 23 | ✓ |  |
| 29 | FVoucherLog | 生成凭证标识 | char(1) | 1 | ✓ |  |
| 30 | FIsFixedAmount | 是否固定金额 | char(1) | 1 | ✓ |  |
| 31 | FTransferDirect | 方向 | varchar(30) | 30 |  |  |
| 32 | FTransferMode | 调拨方式 | varchar(30) | 30 |  |  |
| 33 | FTransferBizType | 调拨业务类型 | varchar(30) | 30 |  |  |
| 34 | FDocumentStatus | 单据状态 | char(1) | 1 |  |  |
| 35 | FIsOtherAcctg | 是否为其他出库核算 | char(1) | 1 | ✓ |  |
| 36 | FIsSettle | 是否结算 | char(1) | 1 | ✓ |  |
| 37 | FProphaseAdjSign | 前期入库调整标志 | char(1) | 1 | ✓ |  |
| 38 | FIsAcctgBill | 是否核算单据修改单价 | char(1) | 1 |  |  |
| 39 | FIsUpdateSrcBill | 是否需要更新源单 | char(1) | 1 | ✓ |  |
| 40 | FBUSINESSTYPE | 调整单业务类型 | varchar(2) | 2 | ✓ |  |
| 41 | FGiveAway | 是否赠品 | char(1) | 1 | ✓ |  |
| 42 | FOrderNumber | 工单编号 | varchar(510) | 510 | ✓ |  |
| 43 | FOrderNumberSeq | 工单行号 | int | - | ✓ |  |
| 44 | FOrderEntryId | 工单行内码 | int | - | ✓ |  |
| 45 | FProductDimeId | 生产订单维度内码 | int | - | ✓ |  |
| 46 | FPROORDERTYPE | 工单类型 | varchar(20) | 20 |  |  |
| 47 | FISCALED | 是否核算过 | char(1) | 1 | ✓ |  |
| 48 | FISGENFORIOS | 是否跨组织间产生 | char(1) | 1 | ✓ |  |
| 49 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 50 | FPARENTROWID | 父项行内码 | varchar(36) | 36 | ✓ |  |
| 51 | FACCTGPRICESOURCE | 成本核算来源 | varchar(2) | 2 | ✓ |  |
| 52 | FACCTGPRICEDATE | 成本核算时间 | datetime | - |  |  |
| 53 | FACCTGVOUCHERDATE | 凭证生成时间 | datetime | - |  |  |

### 578. `T_HS_OutInStockSeq_LK` — T_HS_OutInStockSeq_LK(出入库序列表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailId | 主键 | int | - | ✓ |  |
| 2 | FSourceSeqEntryId | 原单序列内码 | int | - | ✓ |  |
| 3 | FSourceStockDimeEntryId | 原单库存维度内码 | int | - | ✓ |  |
| 4 | FSourceInOutIndex | 原单出入库序列 | char(1) | 1 | ✓ |  |
| 5 | FSourceOutInStockType | 原单出入库类型 | varchar(2) | 2 | ✓ |  |
| 6 | FSourceBillNo | 原单单据编码 | varchar(80) | 80 | ✓ |  |
| 7 | FSourceTransferDirect | 原单方向 | varchar(30) | 30 |  |  |
| 8 | FTargetSeqEntryId | 目标单序列内码 | int | - | ✓ |  |
| 9 | FQty | 数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FIsReversion | 关系是否已经被调整过 | char(1) | 1 | ✓ |  |
| 11 | FAcctgID | 核算内码 | int | - | ✓ |  |
| 12 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |

### 579. `T_HS_OutStockIndex` — T_HS_OutStockIndex（出入库序列设置）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBillNo | 单据编码 | varchar(80) | 80 | ✓ |  |
| 3 | FAcctgSysId | 核算体系 | int | - | ✓ |  |
| 4 | FAcctgOrgId | 核算组织 | int | - | ✓ |  |
| 5 | FDOCUMENTSTATUS | 状态 | char(1) | 1 |  |  |

### 580. `T_HS_OutStockIndexEntry` — T_HS_OutStockIndexEntry(出入库序列配置)

- 字段 **78** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FEntryId | 分录内码 | int | - | ✓ |  |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FBillTypeId | 单据类型 | varchar(36) | 36 | ✓ |  |
| 5 | FBillFromId | 业务对象ID | varchar(36) | 36 | ✓ |  |
| 6 | FBillIdKey | 单据内码标识 | varchar(30) | 30 | ✓ |  |
| 7 | FBillNoKey | 单据编码字段标识 | varchar(30) | 30 | ✓ |  |
| 8 | FEntryIdKey | 单据分录内码标识 | varchar(30) | 30 | ✓ |  |
| 9 | FBillSeqKey | 单据分录序号标识 | varchar(30) | 30 | ✓ |  |
| 10 | FEntryQutryKey | 单据分录内码查询key | varchar(80) | 80 | ✓ |  |
| 11 | FInOutIndex | 出入库序列 | char(1) | 1 | ✓ |  |
| 12 | FOutInStockType | 出入库类型 | varchar(2) | 2 | ✓ |  |
| 13 | FSupplierField | 供应商字段标识 | varchar(30) | 30 | ✓ |  |
| 14 | FBillDateField | 业务日期字段 | varchar(30) | 30 | ✓ |  |
| 15 | FCreateDateField | 制单日期 | varchar(30) | 30 | ✓ |  |
| 16 | FStockOrgField | 库存组织字段标识 | varchar(30) | 30 | ✓ |  |
| 17 | FIsRawMaterialAcctg | 原材料成本核算 | char(1) | 1 | ✓ |  |
| 18 | FIsSemiproducts | 半成品成本核算 | char(1) | 1 | ✓ |  |
| 19 | FIsproductsAcctg | 产成品成本核算 | char(1) | 1 | ✓ |  |
| 20 | FBOMNumberField | BOM编码字段 | varchar(30) | 30 | ✓ |  |
| 21 | FShelfLifeField | 保质期字段 | varchar(30) | 30 | ✓ |  |
| 22 | FPlanTrackField | 计划跟踪号字段 | varchar(30) | 30 | ✓ |  |
| 23 | FItemNumberField | 项目编码 | varchar(30) | 30 | ✓ |  |
| 24 | FStockField | 仓库字段标识 | varchar(30) | 30 | ✓ |  |
| 25 | FStockLocField | 仓位字段 | varchar(30) | 30 | ✓ |  |
| 26 | FMaterialField | 物料字段标识 | varchar(30) | 30 | ✓ |  |
| 27 | FMaterialTable | 物料所在物理表 | varchar(30) | 30 | ✓ |  |
| 28 | FBasicUnitField | 基本单位字段标识 | varchar(30) | 30 | ✓ |  |
| 29 | FBatchField | 批号字段标识 | varchar(30) | 30 | ✓ |  |
| 30 | FAidPropertyField | 辅助属性字段标识 | varchar(30) | 30 | ✓ |  |
| 31 | FCargoOwnerType | 货主类型标识 | varchar(30) | 30 | ✓ |  |
| 32 | FCargoOwnerId | 货主标识 | varchar(30) | 30 | ✓ |  |
| 33 | FQtyField | 数量字段标识 | varchar(30) | 30 | ✓ |  |
| 34 | FPriceField | 单价字段标识 | varchar(30) | 30 | ✓ |  |
| 35 | FAmountField | 金额字段标识 | varchar(30) | 30 | ✓ |  |
| 36 | FBillState | 单据状态标识 | varchar(30) | 30 | ✓ |  |
| 37 | FCostAcctgTable | 材料成本核算表 | varchar(30) | 30 | ✓ |  |
| 38 | FIsAcctgExpense | 核算费用 | char(1) | 1 | ✓ |  |
| 39 | FExpenseItemField | 费用项目字段标识 | varchar(30) | 30 | ✓ |  |
| 40 | FExpenseAmountField | 费用金额字段标识 | varchar(30) | 30 | ✓ |  |
| 41 | FExpenseInTable | 费用所在表 | varchar(30) | 30 | ✓ |  |
| 42 | FExpenseAcctgTable | 费用成本核算表 | varchar(30) | 30 | ✓ |  |
| 43 | FDetailsKey | 费用所在单据体内码标识 | varchar(30) | 30 | ✓ |  |
| 44 | FDetailsQuryKey | 费用所在单据体内码查询标识 | varchar(80) | 80 | ✓ |  |
| 45 | FGetOtherField | 获取其他的字段 | varchar(255) | 255 | ✓ |  |
| 46 | FUpdateOtherField | 需要更新的其他字段 | varchar(2000) | 2000 | ✓ |  |
| 47 | FFilterText | 暂估过滤条件 | varchar(510) | 510 | ✓ |  |
| 48 | FIsCostEstimate | 成本暂估 | char(1) | 1 | ✓ |  |
| 49 | FAcctgFiterText | 核算过滤条件 | varchar(510) | 510 | ✓ |  |
| 50 | FUpLevelTable | 上下级关系表 | varchar(30) | 30 | ✓ |  |
| 51 | FTransferDirect | 方向 | varchar(30) | 30 | ✓ |  |
| 52 | FTransferMode | 调拨方式 | varchar(30) | 30 | ✓ |  |
| 53 | FTransferBizType | 调拨业务类型 | varchar(30) | 30 | ✓ |  |
| 54 | FIsOtherAcctg | 是否为其他出库核算 | char(1) | 1 | ✓ |  |
| 55 | FRateField | 汇率字段 | varchar(30) | 30 | ✓ |  |
| 56 | FLocalCurrField | 本位币字段 | varchar(30) | 30 | ✓ |  |
| 57 | FSettleCurrField | 结算币别字段 | varchar(30) | 30 | ✓ |  |
| 58 | FLocalCurrTable | 币别所在表 | varchar(30) | 30 | ✓ |  |
| 59 | FAcctgUpdateField | 核算更新字段 | varchar(2000) | 2000 | ✓ |  |
| 60 | FOrderNumber | 订单号字段 | varchar(255) | 255 | ✓ |  |
| 61 | FOrderEntryId | 订单行内码 | varchar(30) | 30 | ✓ |  |
| 62 | FOrderNumberSeq | 订单行号字段 | varchar(30) | 30 | ✓ |  |
| 63 | FSTOCKSTATUSFIELD | 库存状态字段 | varchar(30) | 30 | ✓ |  |
| 64 | FStockStateType | 库存状态类型 | varchar(30) | 30 | ✓ |  |
| 65 | FAdjCostBillType | 生成成本调整单业务类型 | char(1) | 1 | ✓ |  |
| 66 | FDEPTFIELD | 部门 | varchar(30) | 30 | ✓ |  |
| 67 | FPathLossQtyField | 徒损数量 | varchar(30) | 30 | ✓ |  |
| 68 | FGiveAwayField | 是否赠品字段 | varchar(30) | 30 | ✓ |  |
| 69 | FPRODUCTID | 产品字段 | varchar(30) | 30 | ✓ |  |
| 70 | FAPPROVEDATEFIELD | 审核日期字段 | varchar(30) | 30 | ✓ |  |
| 71 | FUSEUPBILLCOST | 是否使用上游单据成本 | int | - | ✓ |  |
| 72 | FISGENACCTGTABLE | 是否生成了核算表 | char(1) | 1 | ✓ |  |
| 73 | FISGENFORIOSFIELD | 是否跨组织产生标识字段 | varchar(30) | 30 | ✓ |  |
| 74 | FREMARKFIELD | 备注字段 | varchar(30) | 30 | ✓ |  |
| 75 | FROWTYPEFIELD | 套件行类型 | varchar(30) | 30 | ✓ |  |
| 76 | FROWIDFIELD | 套件行内码 | varchar(30) | 30 | ✓ |  |
| 77 | FPARENTROWIDFIELD | 套件子项所对应父项行内码 | varchar(30) | 30 | ✓ |  |
| 78 | FISHOOKCAL | 是否参与勾稽核算 | char(1) | 1 | ✓ |  |

### 581. `T_HS_PATCHECKITEM` — T_HS_PATCHECKITEM（巡检检查项）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 编码 | int | - | ✓ | PK |
| 2 | FSUBSYSNUMBER | 子系统编号 | varchar(50) | 50 | ✓ |  |
| 3 | FASSEMBLY | 程序集 | varchar(300) | 300 | ✓ |  |
| 4 | FPROJECTPLUGIN | 插件 | varchar(500) | 500 | ✓ |  |
| 5 | FPARAMTER | 参数 | varchar(2000) | 2000 |  |  |
| 6 | FISSYSDEFAULT | 是否系统预置 | int | - | ✓ |  |
| 7 | FSTATUS | 状态 | int | - | ✓ |  |
| 8 | FISSELECT | 是否选中 | int | - | ✓ |  |
| 9 | FSEQ | 排序 | int | - | ✓ |  |
| 10 | FCREATETIME | 生成时间 | datetime | - | ✓ |  |

### 582. `T_HS_PATCHECKITEM_L` — T_HS_PATCHECKITEM_L（巡检检查项多语言）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 检查项编码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 检查项名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

### 583. `T_HS_PATCHECKRESULT` — T_HS_PATCHECKRESULT(巡检结果)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 检查结果编码 | int | - | ✓ | PK |
| 2 | FCHKID | 检查项编码 | int | - | ✓ |  |
| 3 | FCHECKRESULT | 检查结果 | char(1) | 1 | ✓ |  |
| 4 | FBEGINTIME | 开始时间 | datetime | - |  |  |
| 5 | FENDTIME | 结束时间 | datetime | - |  |  |

### 584. `T_HS_PATCHECKRESULTENTRY` — T_HS_PATCHECKRESULTENTRY(巡检结果表体)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | int | - | ✓ | PK |
| 2 | FID | 检查结果编码 | int | - | ✓ | PK |
| 3 | FSRCBILLTYPEID | 原单类型 | varchar(36) | 36 | ✓ |  |
| 4 | FSRCBILLNO | 原单编号 | nvarchar(80) | 80 | ✓ |  |
| 5 | FSRCBILLID | 原单编码 | int | - | ✓ |  |
| 6 | FSRCENTRYID | 原单内码 | int | - | ✓ |  |
| 7 | FSRCSEQ | 原单序号 | int | - | ✓ |  |
| 8 | FDETAIL | 结果详情 | nvarchar(510) | 510 |  |  |
| 9 | FOPERSUGGEST | 操作建议 | nvarchar(510) | 510 |  |  |
| 10 | FCREATETIME | 生成时间 | datetime | - | ✓ |  |

### 585. `T_HS_PATCHECKRESULTHEAD` — T_HS_PATCHECKRESULTHEAD(巡检结果表头)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 编码 | int | - | ✓ | PK |
| 2 | FACCTGSYSTEMID | 核算体系 | int | - | ✓ |  |
| 3 | FACCTGORGID | 核算组织 | int | - | ✓ |  |
| 4 | FACCTGPOLICYID | 会计政策 | int | - | ✓ |  |
| 5 | FCHKID | 检查项编码 | int | - | ✓ |  |

### 586. `T_HS_PATROLEMAILSETING` — T_HS_PATROLEMAILSETING(巡检发邮件配置)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码（主键） | int | - | ✓ | PK |
| 2 | FFROM | 发件人 | varchar(255) | 255 | ✓ |  |
| 3 | FSMTPHOST | SMTP服务器IP | varchar(32) | 32 | ✓ |  |
| 4 | FPORT | 端口 | int | - | ✓ |  |
| 5 | FUSERNAME | 用户名 | varchar(100) | 100 |  |  |
| 6 | FPASS | 密码 | varchar(255) | 255 |  |  |
| 7 | FSUBSYSNUMBER | 子系统代号 | varchar(50) | 50 | ✓ |  |
| 8 | FTITEL | 邮件标题 | nvarchar(510) | 510 | ✓ |  |
| 9 | FCONTENT | 邮件内容 | nvarchar(2000) | 2000 | ✓ |  |
| 10 | FEMAILADDRESS | 收件邮箱地址 | varchar(510) | 510 | ✓ |  |
| 11 | FCREATETIME | 生成时间 | datetime | - | ✓ |  |

### 587. `T_HS_PURCHASECOSTDETAIL` — T_HS_PURCHASECOSTDETAIL(采购费用明细表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FID | 单据头主键 | varchar(36) | 36 | ✓ | PK |
| 3 | FEXPENSEID | 费用项目 | int | - | ✓ |  |
| 4 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 5 | FBILLNO | 单据编号 | nvarchar(50) | 50 | ✓ |  |
| 6 | FACCTSYS | 会计核算体系 | int | - | ✓ |  |
| 7 | FFINORGID | 核算组织 | int | - | ✓ |  |
| 8 | FACCTPOLICY | 会计政策 | int | - | ✓ |  |
| 9 | FMATERIALID | 物料 | int | - | ✓ |  |
| 10 | FCATEGORYID | 存货类别 | int | - | ✓ |  |
| 11 | FHOOKAMOUNT | 费用分配金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 12 | FHOOKAMOUNTFOR | 费用分配金额原币 | decimal(23,10) | 23 | ✓ |  |

### 588. `T_HS_PURHOOKLOG` — T_HS_PURHOOKLOG（采购钩稽日志表）

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 钩稽内码 | int | - | ✓ | PK |
| 2 | FBillNo | 钩稽编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDate | 钩稽日期 | datetime | - | ✓ |  |
| 4 | FYear | 钩稽年期 | int | - | ✓ |  |
| 5 | FPeriod | 钩稽期间 | int | - | ✓ |  |
| 6 | FHookerID | 钩稽人 | int | - | ✓ |  |
| 7 | FFinOrgID | 财务组织 | int | - | ✓ |  |
| 8 | FBusinessType | 业务类型 | varchar(20) | 20 |  |  |

### 589. `T_HS_PURHOOKLOGDETAIL` — T_HS_PURHOOKLOGDETAIL（钩稽日志费用项目明细）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 分录内码 | int | - | ✓ |  |
| 2 | FENTRYID | 父分录内码 | int | - | ✓ | PK |
| 3 | FSrcBillEntryID | 入库单费用关联的发票分录 | int | - | ✓ |  |
| 4 | FEXPENSEID | 费用项目内码 | int | - | ✓ |  |
| 5 | FHookAmountFor | 钩稽金额（原币） | decimal(23,10) | 23 | ✓ |  |
| 6 | FHookInvoiceAmountFor | 关联应付单的费用（原币） | decimal(23,10) | 23 | ✓ |  |
| 7 | FHookAPAllAmountFor | 应付单含税金额 | decimal(23,10) | 23 | ✓ |  |

### 590. `T_HS_PURHOOKLOGENTRY` — T_HS_PURHOOKLOGENTRY（采购钩稽日志表体）

- 字段 **34** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 钩稽内码 | int | - | ✓ | PK |
| 2 | FEntryID | 钩稽分录ID | int | - | ✓ |  |
| 3 | FHookType | 钩稽类型 | smallint | - | ✓ |  |
| 4 | FBillTypeID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 5 | FIBTag | 单据标志 | char(1) | 1 | ✓ |  |
| 6 | FInnerBillTypeID | 核心单据类型 | varchar(36) | 36 | ✓ |  |
| 7 | FInnerBillNo | 核心单据号 | nvarchar(30) | 30 | ✓ |  |
| 8 | FInnerBillID | 核心单据内码 | int | - | ✓ |  |
| 9 | FInnerBillSeq | 核心单据行号 | int | - | ✓ |  |
| 10 | FHookedBillNo | 钩稽的单据编号 | nvarchar(255) | 255 | ✓ |  |
| 11 | FHookedBillID | 钩稽的单据内码 | int | - | ✓ |  |
| 12 | FHookedBillEntryID | 钩稽的单据分录 | int | - | ✓ |  |
| 13 | FSrcBillEntryID | 源单分录内码 | int | - | ✓ |  |
| 14 | FBillDate | 单据的业务日期 | datetime | - |  |  |
| 15 | FBillFinDate | 单据的财务日期 | datetime | - |  |  |
| 16 | FSupplierID | 供应商内码 | int | - | ✓ |  |
| 17 | FCurrencyID | 原币币别 | int | - | ✓ |  |
| 18 | FMainCurrencyID | 本位币币别 | int | - | ✓ |  |
| 19 | FExchangeRateType | 汇率类型 | int | - | ✓ |  |
| 20 | FExchangeRate | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 21 | FInvCurrencyID | 对应应付单的原币币别 | int | - | ✓ |  |
| 22 | FInvMainCurrencyID | 对应应付单的本位币币币别 | int | - | ✓ |  |
| 23 | FInvExchangeRate | 对应应付单的汇率 | decimal(23,10) | 23 | ✓ |  |
| 24 | FMaterialID | 钩稽的物料 | int | - | ✓ |  |
| 25 | FASSISTANTPROPERTYID | 辅助属性 | int | - | ✓ |  |
| 26 | FLot | 批号 | int | - | ✓ |  |
| 27 | FCostFactors | 影响成本因素 | varchar(255) | 255 | ✓ |  |
| 28 | FBaseUnitID | 基本计量单位 | int | - | ✓ |  |
| 29 | FVerifyQty | 核销数量 | decimal(23,10) | 23 | ✓ |  |
| 30 | FHookQty | 钩稽数量 | decimal(23,10) | 23 | ✓ |  |
| 31 | FHookAmount | 钩稽金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 32 | FHookAmountFor | 钩稽原币金额 | decimal(23,10) | 23 | ✓ |  |
| 33 | FHookInvoiceAmountFor | 钩稽的应付单原币金额 | decimal(23,10) | 23 | ✓ |  |
| 34 | FInvExchangeRateType | 对应应付单的汇率类型 | int | - |  |  |

### 591. `T_HS_PURHOOKLOGENTRY_C` — T_HS_PURHOOKLOGENTRY_C（采购钩稽日志表体多核算体系）

- 字段 **34** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAccountSystemID | 核算体系内码 | int | - | ✓ |  |
| 2 | FID | 钩稽内码 | int | - | ✓ | PK |
| 3 | FEntryID | 钩稽分录ID | int | - | ✓ |  |
| 4 | FHookType | 钩稽类型 | smallint | - | ✓ |  |
| 5 | FBillTypeID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 6 | FIBTag | 单据标志 | char(1) | 1 | ✓ |  |
| 7 | FInnerBillTypeID | 核心单据类型 | varchar(36) | 36 | ✓ |  |
| 8 | FInnerBillNo | 核心单据号 | nvarchar(30) | 30 | ✓ |  |
| 9 | FInnerBillID | 核心单据内码 | int | - | ✓ |  |
| 10 | FInnerBillSeq | 核心单据行号 | int | - | ✓ |  |
| 11 | FHookedBillNo | 钩稽的单据编号 | nvarchar(255) | 255 | ✓ |  |
| 12 | FHookedBillID | 钩稽的单据内码 | int | - | ✓ |  |
| 13 | FHookedBillEntryID | 钩稽的单据分录 | int | - | ✓ |  |
| 14 | FSrcBillEntryID | 源单分录内码 | int | - | ✓ |  |
| 15 | FBillDate | 单据的业务日期 | datetime | - |  |  |
| 16 | FBillFinDate | 单据的财务日期 | datetime | - |  |  |
| 17 | FSupplierID | 供应商内码 | int | - | ✓ |  |
| 18 | FCurrencyID | 原币币别 | int | - | ✓ |  |
| 19 | FMainCurrencyID | 本位币币别 | int | - | ✓ |  |
| 20 | FExchangeRateType | 汇率类型 | int | - | ✓ |  |
| 21 | FExchangeRate | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 22 | FInvCurrencyID | 对应发票的原币币别 | int | - | ✓ |  |
| 23 | FInvMainCurrencyID | 对应发票的本位币币币别 | int | - | ✓ |  |
| 24 | FInvExchangeRate | 对应发票的汇率 | decimal(23,10) | 23 | ✓ |  |
| 25 | FMaterialID | 钩稽的物料 | int | - | ✓ |  |
| 26 | FASSISTANTPROPERTYID | 辅助属性 | int | - | ✓ |  |
| 27 | FLot | 批号 | int | - | ✓ |  |
| 28 | FCostFactors | 影响成本因素 | varchar(255) | 255 | ✓ |  |
| 29 | FBaseUnitID | 基本计量单位 | int | - | ✓ |  |
| 30 | FHookQty | 钩稽数量 | decimal(23,10) | 23 | ✓ |  |
| 31 | FHookAmount | 钩稽金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 32 | FHookAmountFor | 钩稽金额原币 | decimal(23,10) | 23 | ✓ |  |
| 33 | FHookInvoiceAmountFor | 钩稽的发票金额 | decimal(23,10) | 23 | ✓ |  |
| 34 | FInvExchangeRateType | 对应发票的汇率类型 | int | - |  |  |

### 592. `T_HS_ResidualvalueSet` — T_HS_ResidualvalueSet(退料残值设置)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FDIMENSIONID | 核算结果维度内码 | int | - | ✓ |  |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FBillFromId | 业务对象ID | varchar(36) | 36 | ✓ |  |
| 5 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 6 | FResidualvalueRate | 残值率 | decimal(23,10) | 23 | ✓ |  |

### 593. `T_HS_ResidualvalueSetEntry` — T_HS_ResidualvalueSetEntry（残值设置明细表）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailId | 主键 | int | - | ✓ |  |
| 2 | FEntryId | 分录内码 | int | - | ✓ |  |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMasterId | 物料FMasterId | int | - | ✓ |  |
| 5 | FMaterialId | 物料 | int | - | ✓ |  |
| 6 | FResidualvalueRate | 残值率 | decimal(23,10) | 23 | ✓ |  |
| 7 | FMATERIALGROUP | 物料分组 | int | - | ✓ |  |

### 594. `T_HS_SCHEDULEACCTG` — T_HS_SCHEDULEACCTG（计划任务核算表）

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 3 | FACCTGSYSTEMID | 核算体系 | int | - | ✓ |  |
| 4 | FACCTGORGID | 核算组织 | int | - | ✓ |  |
| 5 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 6 | FACCTGTYPE | 核算类型 | varchar(1) | 1 | ✓ |  |
| 7 | FSCHEDULEDID | 计划任务ID | varchar(36) | 36 | ✓ |  |
| 8 | FDOCUMENTSTATUS | 单据状态 | varchar(1) | 1 | ✓ |  |
| 9 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 10 | FCREATORID | 创建人ID | int | - | ✓ |  |
| 11 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 12 | FMODIFIERID | 修改人ID | int | - | ✓ |  |
| 13 | FMODIFYDATE | 修改时间 | datetime | - |  |  |

### 595. `T_HS_SCHEDULEACCTG_L` — T_HS_SCHEDULEACCTG_L（计划任务核算多语言表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FLocaleID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 596. `T_HS_STOCKSEQENTRY` — T_HS_STOCKSEQENTRY(库存序列结果表)

- 字段 **44** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FINOUTINDEX | 库存序列标识 | char(1) | 1 | ✓ |  |
| 4 | FOUTINSTOCKTYPE | 核算库存类型 | varchar(2) | 2 | ✓ |  |
| 5 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 6 | FBILLFROMID | 单据FORMID | varchar(36) | 36 | ✓ |  |
| 7 | FBILLID | 单据内码 | int | - | ✓ |  |
| 8 | FBILLNO | 单据编号 | nvarchar(255) | 255 | ✓ |  |
| 9 | FBILLDATE | 单据日期 | datetime | - | ✓ |  |
| 10 | FBILLENTRYID | 单据分录内码 | int | - | ✓ |  |
| 11 | FBILLSEQID | 单据行号 | int | - | ✓ |  |
| 12 | FBASEUNITID | 单位 | int | - | ✓ |  |
| 13 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 15 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FTRANSFERDIRECT | 调拨方向 | varchar(30) | 30 | ✓ |  |
| 17 | FTRANSFERMODE | 调拨模式 | varchar(30) | 30 | ✓ |  |
| 18 | FTRANSFERBIZTYPE | 调拨业务类型 | varchar(30) | 30 | ✓ |  |
| 19 | FISOTHERACCTG | 其他存货核算 | char(1) | 1 | ✓ |  |
| 20 | FORDERNUMBER | 订单编码 | nvarchar(255) | 255 | ✓ |  |
| 21 | FORDERNUMBERSEQ | 订单行号 | int | - | ✓ |  |
| 22 | FPRODUCTID | 产品内码 | int | - | ✓ |  |
| 23 | FDEPTID | 部门 | int | - | ✓ |  |
| 24 | FGIVEAWAY | 赠品 | char(1) | 1 | ✓ |  |
| 25 | FORDERENTRYID | 订单分录内码 | int | - | ✓ |  |
| 26 | FISGENFORIOS | 组织间交易 | char(1) | 1 | ✓ |  |
| 27 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 28 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 29 | FBOMID | BOM编码 | int | - | ✓ |  |
| 30 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 | ✓ |  |
| 31 | FPROJECTNO | 项目号 | nvarchar(60) | 60 | ✓ |  |
| 32 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 33 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 34 | FLOT | 批号 | int | - | ✓ |  |
| 35 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 36 | FOWNERTYPE | 货主类型 | varchar(36) | 36 | ✓ |  |
| 37 | FOWNERID | 货主 | int | - | ✓ |  |
| 38 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 39 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 40 | FSTOCKSTATE | 库存标识 | char(1) | 1 | ✓ |  |
| 41 | FINDEXENTRYID | 库存配置内码 | int | - | ✓ |  |
| 42 | FEXTENDCONTROL | 扩展属性 | int | - | ✓ |  |
| 43 | FLINKID | 关联内码 | int | - | ✓ |  |
| 44 | FCOMPUTEID | 运算内码 | varchar(36) | 36 | ✓ |  |

### 597. `T_HS_STORAGEPRICE` — T_HS_STORAGEPRICE（存货市价维护）

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 市价单内码 | int | - | ✓ | PK |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FBillNo | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | FGROSSPROFITONSALE | 销售毛利率 | decimal(19,6) | 19 | ✓ |  |
| 5 | FDATE | 单据日期 | datetime | - | ✓ |  |
| 6 | FQUOTERID | 价格员 | int | - | ✓ |  |
| 7 | FComment | 备注 | nvarchar(255) | 255 | ✓ |  |
| 8 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 11 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 12 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 13 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 14 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 15 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 16 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 17 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 18 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |

### 598. `T_HS_STORAGEPRICEENTRY` — T_HS_STORAGEPRICEENTRY（存货市价维护表体）

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录内码 | int | - | ✓ |  |
| 2 | FID | 市价单内码 | int | - | ✓ | PK |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FMaterialID | 物料代码 | int | - | ✓ |  |
| 5 | FBaseUnit | 基本单位 | int | - | ✓ |  |
| 6 | FCalUnit | 计价单位 | int | - | ✓ |  |
| 7 | FBATCHNO | 批号 | nvarchar(30) | 30 | ✓ |  |
| 8 | FASSISTANTPROPERTYID | 各辅助属性 | int | - | ✓ |  |
| 9 | FCURRENCYID | 市价币别 | int | - | ✓ |  |
| 10 | FExchangeRateTypeID | 汇率类型 | int | - | ✓ |  |
| 11 | FExchangeRate | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 12 | FSrcPrice | 原币市价 | decimal(23,10) | 23 | ✓ |  |
| 13 | FSrcBasePrice | 原币市价(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 14 | FPRICE | 市价 | decimal(23,10) | 23 | ✓ |  |
| 15 | FCONFIRMEDPRICE | 确认市价 | decimal(23,10) | 23 | ✓ |  |
| 16 | FFEEOFSELL | 销售费用 | decimal(23,10) | 23 | ✓ |  |
| 17 | FNETVALUE | 市价净值 | decimal(23,10) | 23 | ✓ |  |
| 18 | FCONFIRMNETVALUE | 确认净值 | decimal(23,10) | 23 | ✓ |  |
| 19 | FDATE | 市价日期 | datetime | - | ✓ |  |
| 20 | FSOURCE | 市价来源 | char(1) | 1 | ✓ |  |
| 21 | FComment | 备注 | nvarchar(255) | 255 | ✓ |  |

### 599. `T_HS_SUITESONWEIGHT` — T_HS_SUITESONWEIGHT（套件子项权重维护表）

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 3 | FACCTGSYSTEMID | 核算体系 | int | - | ✓ |  |
| 4 | FACCTGORGID | 核算组织 | int | - | ✓ |  |
| 5 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 6 | FDOCUMENTSTATUS | 单据状态 | varchar(1) | 1 | ✓ |  |
| 7 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 8 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 11 | FMODIFYDATE | 修改时间 | datetime | - |  |  |
| 12 | FCURRENCYID | 本位币 | int | - | ✓ |  |

### 600. `T_HS_SUITESONWEIGHTENTRY` — T_HS_SUITESONWEIGHTENTRY（套件子项权重维护表体）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主表内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 5 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 6 | FPRICESOURCE | 单价来源 | char(1) | 1 | ✓ |  |

### 601. `T_HS_SUITESONWEIGHT_L` — T_HS_SUITESONWEIGHT_L（套件子项权重多语言表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(510) | 510 | ✓ |  |

### 602. `T_HS_SYSTEMPROFILE` — T_HS_SYSTEMPROFILE（存货核算）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCATEGORY | 系统标识 | varchar(30) | 30 | ✓ |  |
| 2 | FACCTSYSTEMID | 核算体系 | int | - | ✓ |  |
| 3 | FORGID | 组织内码 | int | - | ✓ |  |
| 4 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 5 | FKEY | 参数名称 | varchar(30) | 30 | ✓ |  |
| 6 | FVALUE | 参数值 | nvarchar(255) | 255 |  |  |

### 603. `T_HS_StockDimension` — T_HS_StockDimension(存货属性维度)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 内码 | int | - | ✓ |  |
| 2 | FStockId | 仓库 | int | - | ✓ |  |
| 3 | FStockLocId | 仓位 | int | - | ✓ |  |
| 4 | FMASTERID | 物料MasterID | int | - | ✓ |  |
| 5 | FLOTNumber | 批号编码 | varchar(1000) | 1000 | ✓ |  |
| 6 | FBOMId | BOM编码 | int | - | ✓ |  |
| 7 | FMtoNo | 计划跟踪号 | nvarchar(255) | 255 | ✓ |  |
| 8 | FPROJECTNO | 项目编码 | nvarchar(60) | 60 | ✓ |  |
| 9 | FAuxPropId | 辅助属性 | int | - | ✓ |  |
| 10 | FAcctgRangeId | 核算范围内码 | int | - | ✓ |  |
| 11 | FVALUATIONMETHOD | 计价方法 | char(1) | 1 | ✓ |  |
| 12 | FStockState | 库存状态(2.0后本字段不使用) | char(1) | 1 | ✓ |  |
| 13 | FIsEnable | 是否启用 | char(1) | 1 | ✓ |  |

### 604. `T_HS_StockSeqFieldMap` — T_HS_StockSeqFieldMap(库存序列字段映射表头)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | varchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FTARGETTABLENAME | 目标数据表 | varchar(36) | 36 | ✓ |  |

### 605. `T_HS_StockSeqFieldMapEntry` — T_HS_StockSeqFieldMapEntry(库存序列字段映射关系表体)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | int | - | ✓ | PK |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FTARGETFIELD | 目标字段 | varchar(30) | 30 | ✓ |  |
| 4 | FFIELDMAPPINGTYPE | 字段映射方式 | char(1) | 1 | ✓ |  |
| 5 | FSRCFIELD | 源单字段 | varchar(30) | 30 | ✓ |  |

### 606. `T_HS_StockSeqFieldMap_L` — T_HS_StockSeqFieldMap_L(库存序列字段映射多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 5 | FLOCALEID | 语言标识 | int | - | ✓ |  |

### 607. `T_HS_StockStateType` — T_HS_StockStateType(库存状态与核算的库存状态对应表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FStockStateType | 库存状态类型 | varchar(1) | 1 | ✓ |  |
| 2 | FStockState | 库存状态 | char(1) | 1 | ✓ |  |

### 608. `T_HS_TIMELYACCTG` — T_HS_TIMELYACCTG(即时成本重算总表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FDIMENSIONID | 核算维度 | int | - | ✓ |  |
| 3 | FACCTGSTARTTIME | 核算开始时间 | datetime | - |  |  |
| 4 | FACCTGENDTIME | 核算结束时间 | datetime | - |  |  |
| 5 | FYEAR | 当前年 | int | - | ✓ |  |
| 6 | FPERIOD | 当前期 | int | - | ✓ |  |
| 7 | FCOMPUTESTATUS | 核算状态 | char(1) | 1 | ✓ |  |
| 8 | FFORMID | 单据标识 | varchar(36) | 36 | ✓ |  |

### 609. `T_HS_TIMELYACCTGCHECK` — T_HS_TIMELYACCTGCHECK(即时核算检查)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 检查项内码 | int | - | ✓ | PK |
| 2 | FID | 核算内码 | int | - | ✓ | PK |
| 3 | FCHECKITEMID | 检查项 | int | - | ✓ |  |
| 4 | FCHECKRESULT | 检查结果 | char(1) | 1 | ✓ |  |

### 610. `T_HS_TIMELYACCTGLOG` — T_HS_TIMELYACCTGLOG(即时核算日志)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FACCTGSYSTEMID | 核算体系 | int | - | ✓ |  |
| 4 | FACCTGPOLICYID | 会计政策 | int | - | ✓ |  |
| 5 | FACCTGSTATUS | 核算状态 | char(1) | 1 | ✓ |  |
| 6 | FLOGMEMO | 日志描述 | nvarchar(2000) | 2000 | ✓ |  |
| 7 | FACCTGTIME | 核算时间 | datetime | - | ✓ |  |
| 8 | FOPERATETYPE | 操作类型 | char(1) | 1 | ✓ |  |

### 611. `T_HS_TIMELYACCTGLOGENTRY` — T_HS_TIMELYACCTGLOGENTRY(即时核算日志分录)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FBILLFORMID | 单据FORMID | varchar(36) | 36 | ✓ |  |
| 4 | FBILLID | 单据内码 | int | - | ✓ |  |
| 5 | FBILLENTRYID | 单据分录内码 | int | - | ✓ |  |
| 6 | FACCTGBILLNO | 单据编号 | nvarchar(255) | 255 | ✓ |  |
| 7 | FACCTGBILLSEQ | 单据行号 | int | - | ✓ |  |
| 8 | FROWSTATUS | 行状态 | char(1) | 1 | ✓ |  |
| 9 | FACCTGMEMO | 行描述 | nvarchar(2000) | 2000 | ✓ |  |
| 10 | FACCTGORGID | 核算组织 | int | - | ✓ |  |

### 612. `T_HS_TIMELYBALANCE` — T_HS_TIMELYBALANCE(即时成本余额)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FINIVDIMEENTRYID | 库存维度 | int | - | ✓ |  |
| 4 | FACCTGSYSTEMID | 核算体系 | int | - | ✓ |  |
| 5 | FACCTGORGID | 核算组织 | int | - | ✓ |  |
| 6 | FACCTGPOLICYID | 会计政策 | int | - | ✓ |  |
| 7 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FUNITID | 单位 | int | - | ✓ |  |
| 9 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 11 | FACCTGTIME | 核算时间 | datetime | - | ✓ |  |

### 613. `T_HS_TIMELYCHECKDETAIL` — T_HS_TIMELYCHECKDETAIL(检查项明细)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 检查项内码 | int | - | ✓ | PK |
| 3 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 4 | FBILLSEQ | 单据行号 | int | - | ✓ |  |
| 5 | FBILLID | 单据内码 | int | - | ✓ |  |
| 6 | FBILLENTRYID | 分录内码 | int | - | ✓ |  |
| 7 | FBILLFORMID | 单据FORMID | varchar(36) | 36 | ✓ |  |
| 8 | FMEMO | 备注 | nvarchar(2000) | 2000 | ✓ |  |

### 614. `T_HS_TIMELYPROCESS` — T_HS_TIMELYPROCESS(即时核算过程表)

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FACCTGINDEX | 核算顺序 | int | - | ✓ |  |
| 4 | FBILLFORMID | 单据FORMID | varchar(36) | 36 | ✓ |  |
| 5 | FBILLID | 核算单据内码 | int | - | ✓ |  |
| 6 | FBILLENTRYID | 核算分录内码 | int | - | ✓ |  |
| 7 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 8 | FACCTGBILLNO | 核算单据编号 | nvarchar(255) | 255 | ✓ |  |
| 9 | FACCTGBILLSEQ | 核算单据行号 | int | - | ✓ |  |
| 10 | FACCTGQTY | 核算数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FACCTGUNITID | 单位 | int | - | ✓ |  |
| 12 | FACCTGAMOUNT | 核算金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FACCTGPRICE | 核算单价 | decimal(23,10) | 23 | ✓ |  |
| 14 | FSEQFLAG | 库存序列标识 | char(1) | 1 | ✓ |  |
| 15 | FTRANSFERDIRECT | 业务方向 | int | - | ✓ |  |
| 16 | FOPERATETYPE | 操作类型 | char(1) | 1 | ✓ |  |
| 17 | FBILLDATE | 单据日期 | datetime | - |  |  |
| 18 | FACCTGDATE | 核算时间 | datetime | - | ✓ |  |
| 19 | FAMOUNTBEFORE | 核算前金额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FAMOUNTAFTER | 核算后金额 | decimal(23,10) | 23 | ✓ |  |

### 615. `T_HS_TIMELYSTOCKDIMENSION` — T_HS_TIMELYSTOCKDIMENSION(即时库存维度)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FMASTERID | 物料唯一码 | int | - | ✓ |  |
| 4 | FLOT | 批号 | int | - | ✓ |  |
| 5 | FCARGOOWNERTYPE | 货主类型 | varchar(36) | 36 | ✓ |  |
| 6 | FCARGOOWNERID | 货主 | int | - | ✓ |  |
| 7 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 8 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 9 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 10 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 11 | FBOMID | BOM编码 | int | - | ✓ |  |
| 12 | FMTO | 计划跟踪号 | nvarchar(255) | 255 | ✓ |  |
| 13 | FPROJECTNO | 项目号 | nvarchar(80) | 80 | ✓ |  |
| 14 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 15 | FSTOCKSTATE | 库存标识 | char(1) | 1 | ✓ |  |

### 616. `T_HS_USERPARAMETER` — T_HS_USERPARAMETER(用户参数)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码(fid) | varchar(36) | 36 | ✓ | PK |
| 2 | FKEY | 键值(fkey) | varchar(20) | 20 |  |  |
| 3 | FUSERID | 用户内码(fuserid) | int | - | ✓ |  |
| 4 | FPARAMETEROBJID | 参数对象内码(fparameterobjid) | varchar(36) | 36 | ✓ |  |
| 5 | FPARAMETERS | 参数(fparameters) | xml | - |  |  |

### 617. `T_HS_VALMETHDCHANGE` — T_HS_VALMETHDCHANGE（物料计价方法变更）

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVALUATIONMETHODID | 内码 | int | - | ✓ |  |
| 2 | FBillNo | 单据编号 | NVARCHAR(30) | 30 | ✓ |  |
| 3 | FRANGEGROUP | 计价方法设置分类 | char(1) | 1 | ✓ |  |
| 4 | FACCTGSYSTEMID | 核算体系代码 | int | - | ✓ |  |
| 5 | FACCTGORGID | 核算组织代码 | int | - | ✓ |  |
| 6 | FACCTGRANGEID | 核算范围代码 | int | - | ✓ |  |
| 7 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 8 | FDefChangedMethod | 默认变更计价方法 | char(1) | 1 | ✓ |  |
| 9 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 10 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 11 | FCREATORID | 创建人 | int | - | ✓ |  |
| 12 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 13 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 14 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 15 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |

### 618. `T_HS_VALMETHDCHANGEENTRY` — T_HS_VALMETHDCHANGEENTRY(物料计价方法变更明细表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSeq | 序号 | int | - | ✓ |  |
| 2 | FVALUATIONMETHODID | 内码 | int | - | ✓ |  |
| 3 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 4 | FMATERIALPROPERTIES | 物料属性 | varchar(10) | 10 | ✓ |  |
| 5 | FMATERIALTYPE | 物料类别 | int | - | ✓ |  |
| 6 | FMATERIALID | 物料代码 | int | - | ✓ |  |
| 7 | FOLDVALUATIONMETHOD | 原计价方法 | char(1) | 1 | ✓ |  |
| 8 | FNEWVALUATIONMETHOD | 更改后计价方法 | char(1) | 1 | ✓ |  |
| 9 | FOLDVALUATIONMETHODID | 原物料计价方法内码 | int | - | ✓ |  |
| 10 | FOLDENTRYID | 原分录行内码 | int | - | ✓ |  |

### 619. `T_HS_VALUATIONMETHOD` — T_HS_VALUATIONMETHOD（物料计价方法设置）

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVALUATIONMETHODID | 内码 | int | - | ✓ |  |
| 2 | FRANGEGROUP | 计价方法设置分类 | char(1) | 1 | ✓ |  |
| 3 | FACCTGSYSTEMID | 核算体系代码 | int | - | ✓ |  |
| 4 | FACCTGORGID | 核算组织代码 | int | - | ✓ |  |
| 5 | FACCTGRANGEID | 核算范围代码 | int | - | ✓ |  |
| 6 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 7 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 8 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 11 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 13 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 14 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 15 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 16 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 17 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 18 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |

### 620. `T_HS_VALUATIONMETHODENTRY` — T_HS_VALUATIONMETHODENTRY(物料计价方法设置明细表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVALUATIONMETHODID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FMATERIALPROPERTIES | 物料属性 | char(1) | 1 | ✓ |  |
| 4 | FMATERIALTYPE | 物料类别 | int | - | ✓ |  |
| 5 | FMATERIALID | 物料代码 | int | - | ✓ |  |
| 6 | FVALUATIONMETHOD | 计价方法 | char(1) | 1 | ✓ |  |
| 7 | FSeq | 序号 | int | - | ✓ |  |

### 621. `T_IV_AUTORECINVPARA` — T_IV_AUTORECINVPARA（智能收票设置）

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FMASTERID | MASTERID | int | - | ✓ |  |
| 3 | FNUMBER | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 5 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 6 | FCREATORID | 创建人内码 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 8 | FMODIFIERID | 修改人内码 | int | - | ✓ |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FAUDITORID | 审核人内码 | int | - | ✓ |  |
| 11 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 12 | FEXECUTOR | 执行人 | int | - | ✓ |  |
| 13 | FEXECUTIONTIME | 执行时间 | datetime | - |  |  |
| 14 | FMAINORGID | 创建组织 | int | - | ✓ |  |
| 15 | FEXECUTIONINTERVAL | 执行间隔（小时） | int | - | ✓ |  |
| 16 | FNEXTTIME | 下次执行时间 | datetime | - |  |  |
| 17 | FCLOUDPASSUSER | 云通行证用户名 | nvarchar(255) | 255 | ✓ |  |
| 18 | FCLOUDPASSWORD | 云通行证密码 | nvarchar(255) | 255 | ✓ |  |

### 622. `T_IV_AUTORECINVPARAENTRY` — T_IV_AUTORECINVPARAENTRY（智能收票设置明细）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FORGID | 业务组织 | int | - | ✓ |  |
| 5 | FTAXNUMBER | 纳税识别号 | nvarchar(100) | 100 | ✓ |  |
| 6 | FRANGE | 收票范围 | nvarchar(20) | 20 | ✓ |  |
| 7 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |

### 623. `T_IV_AUTORECINVPARA_L` — T_IV_AUTORECINVPARA_L（智能收票设置多语言）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 624. `T_IV_CORRESPONDTABLE` — T_IV_CORRESPONDTABLE（电子发票对应表）

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCORRETABLEID | 对应表内码 | int | - | ✓ |  |
| 2 | FMASTERID | 组织隔离字段 | int | - | ✓ |  |
| 3 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 5 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 6 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 7 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 13 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 14 | FFORBIDERID | 禁用人 | int | - | ✓ |  |
| 15 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 16 | FISSYSPRESET | 是否系统预设 | char(1) | 1 | ✓ |  |
| 17 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 18 | FSUPPLIER | 供应商 | int | - | ✓ |  |
| 19 | FSUPPLIERNAME | 电子发票供应商名称 | nvarchar(255) | 255 | ✓ |  |
| 20 | FNOSHARE | 仅本供应商可以使用 | char(1) | 1 | ✓ |  |

### 625. `T_IV_CORRESPONDTABLEENTRY` — T_IV_CORRESPONDTABLEENTRY（电子发票对应表明细）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FCORRETABLEID | 对应表内码 | int | - | ✓ |  |
| 3 | FISMATERIAL | 是否物料 | char(1) | 1 | ✓ |  |
| 4 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 5 | FEXPENSEID | 费用项目ID | int | - | ✓ |  |
| 6 | FGOODSNAME | 对应电子发票的商品名称 | nvarchar(255) | 255 | ✓ |  |

### 626. `T_IV_CORRESPONDTABLE_L` — T_IV_CORRESPONDTABLE_L（电子发票对应表多语言）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FCORRETABLEID | 对应表内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

### 627. `T_IV_GTINVOICE` — T_IV_GTINVOICE(金税开票单)

- 字段 **44** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 4 | FPURNAME | 购货方名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FPURTAXNUMBER | 购货方纳税识别号 | nvarchar(255) | 255 | ✓ |  |
| 6 | FPURMAILINFO | 购货方地址电话 | nvarchar(255) | 255 | ✓ |  |
| 7 | FPURBANKINFO | 购货方银行信息 | nvarchar(255) | 255 | ✓ |  |
| 8 | FSUMAMOUNT | 总金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FSUMTAXAMOUNT | 合计税额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FSUMALLAMOUNT | 价税合计金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FSOURCEORGID | 来源组织 | int | - | ✓ |  |
| 12 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 13 | FINVOICEKIND | 发票种类 | char(1) | 1 | ✓ |  |
| 14 | FINVOICETYPE | 发票类型 | char(1) | 1 | ✓ |  |
| 15 | FINCLUDETAX | 含税标识 | char(1) | 1 | ✓ |  |
| 16 | FINVOICEDATE | 发票日期 | datetime | - |  |  |
| 17 | FSALENAME | 销售方名称 | nvarchar(255) | 255 | ✓ |  |
| 18 | FSALETAXNUMBER | 销售方纳税人识别号 | nvarchar(255) | 255 | ✓ |  |
| 19 | FSALEMAILINFO | 销售方地址电话 | nvarchar(255) | 255 | ✓ |  |
| 20 | FSALEBANKINFO | 销售方开户行及账号 | nvarchar(255) | 255 | ✓ |  |
| 21 | FDRAWER | 开票人 | nvarchar(50) | 50 | ✓ |  |
| 22 | FPAYEE | 收款人 | nvarchar(50) | 50 | ✓ |  |
| 23 | FREVIEWER | 复核人 | nvarchar(50) | 50 | ✓ |  |
| 24 | FSOURCEIVCODE | 原发票代码 | nvarchar(50) | 50 | ✓ |  |
| 25 | FSOURCEIVNUMBER | 原发票号码 | nvarchar(50) | 50 | ✓ |  |
| 26 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 27 | FCREATORID | 制单人内码 | int | - | ✓ |  |
| 28 | FCREATEDATE | 制单日期 | datetime | - | ✓ |  |
| 29 | FIVCODE | 发票代码 | nvarchar(50) | 50 | ✓ |  |
| 30 | FIVNUMBER | 发票号码 | nvarchar(50) | 50 | ✓ |  |
| 31 | FISINVALID | 是否作废 | char(1) | 1 | ✓ |  |
| 32 | FINVALIDDATE | 作废日期 | datetime | - |  |  |
| 33 | FHAVEIVLIST | 是否有发票清单 | char(1) | 1 | ✓ |  |
| 34 | FSERIALNUMBER | 开票流水号 | nvarchar(50) | 50 | ✓ |  |
| 35 | FSOURCESERIALNUM | 原开票流水号 | nvarchar(50) | 50 | ✓ |  |
| 36 | FPURPHONENUMBER | 购货方收票手机号 | nvarchar(50) | 50 | ✓ |  |
| 37 | FTYPE | 开票类型 | char(1) | 1 | ✓ |  |
| 38 | FGTDISKNUMBER | 金税盘机号 | nvarchar(50) | 50 | ✓ |  |
| 39 | FINFOTABLENUMBER | 信息表编号 | nvarchar(255) | 255 | ✓ |  |
| 40 | FISGENERATEDBYSPLIT | 是否拆分产生 | char(1) | 1 | ✓ |  |
| 41 | FGTSTATUS | 金税开票状态 | char(1) | 1 | ✓ |  |
| 42 | FPURCHASEINVOICEMARK | 收购发票标识 | char(1) | 1 | ✓ |  |
| 43 | FPUREMAIL | 收票方电子邮箱 | nvarchar(255) | 255 | ✓ |  |
| 44 | FCHECKCODE | 校验码 | varchar(100) | 100 | ✓ |  |

### 628. `T_IV_GTINVOICEENTRY` — T_IV_GTINVOICEENTRY(金税开票单明细)

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSOURCEBILLTYPE | 源单类型 | varchar(36) | 36 | ✓ |  |
| 4 | FSOURCEBILLNO | 源单编号 | nvarchar(80) | 80 | ✓ |  |
| 5 | FSEQ | 序号 | int | - | ✓ |  |
| 6 | FTAXITEM | 税目 | nvarchar(100) | 100 | ✓ |  |
| 7 | FISDISCOUNT | 是否折扣行 | char(1) | 1 | ✓ |  |
| 8 | FITEMNAME | 项目名称 | nvarchar(100) | 100 | ✓ |  |
| 9 | FUNIT | 单位 | nvarchar(50) | 50 | ✓ |  |
| 10 | FSPECIFICATIONS | 规格 | nvarchar(50) | 50 | ✓ |  |
| 11 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 13 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FTAXRATE | 税率 | decimal(23,10) | 23 | ✓ |  |
| 15 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FTAXCODE | 税收分类编码 | nvarchar(50) | 50 | ✓ |  |
| 17 | FTAXPOLICY | 税收优惠政策内容 | nvarchar(255) | 255 | ✓ |  |
| 18 | FVERSION | 版本 | nvarchar(50) | 50 | ✓ |  |
| 19 | FTAXCODEID | 税收分类编码ID | int | - | ✓ |  |
| 20 | FDISCOUNTAMOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 21 | FSRCNOTAXPRICE | 源单不含税单价(用于单据转换) | decimal(23,10) | 23 | ✓ |  |
| 22 | FQTYPRECISION | 数量精度 | int | - | ✓ |  |
| 23 | FDEDUCTION | 差额发票扣除额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FTAXDEDUCTION | 差额发票扣除税额 | decimal(23,10) | 23 | ✓ |  |

### 629. `T_IV_GTINVOICEENTRY_LK` — T_IV_GTINVOICEENTRY_LK(金税开票单明细关联表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLINKID | 主键 | int | - | ✓ |  |
| 2 | FSTABLEID | 表名ID | int | - | ✓ |  |
| 3 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 4 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | FENTRYID | 下游单据明细表的主键 | int | - | ✓ | PK |
| 6 | FIVLNKTRACKERID | 开票数量状态图ID | nvarchar(100) | 100 | ✓ |  |
| 7 | FIVLNKSSTATE | 开票数量状态 | nvarchar(200) | 200 | ✓ |  |
| 8 | FIVLNKAMOUNT | 开票数量转换金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FRECLNKTRACKERID | 开票金额状态图ID | nvarchar(100) | 100 | ✓ |  |
| 10 | FRECLNKSSTATE | 开票金额状态 | nvarchar(200) | 200 | ✓ |  |
| 11 | FRECLNKAMOUNT | 开票金额转换金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 13 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 14 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 15 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 16 | FALLAMOUNTFOROLD | 源单携带的原始金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FALLAMOUNTFOR | 分配到源单的金额 | decimal(23,10) | 23 | ✓ |  |

### 630. `T_IV_GTSERIALNUMBER` — T_IV_GTSERIALNUMBER（金税开票流水号表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSERIALNUMBER | 流水号 | varchar(50) | 50 | ✓ |  |
| 2 | FBILLNO | 单据编号 | varchar(100) | 100 | ✓ |  |
| 3 | FFORMID | 单据FormId | varchar(50) | 50 | ✓ |  |
| 4 | FGTSTATUS | 开票状态 | char(1) | 1 | ✓ |  |
| 5 | FBILLID | 单据内码 | bigint | - | ✓ |  |

### 631. `T_IV_GTSETTING` — T_IV_GTSETTING(金税连接设置)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 4 | FEXAMPLEURL | 设置的URL例子 | nvarchar(255) | 255 | ✓ |  |
| 5 | FEXAMPLEURLFORRECEIVE | 收票地址示例 | nvarchar(255) | 255 | ✓ |  |
| 6 | FPIAOZONECLIENTID | 票无忧ClientId | nvarchar(255) | 255 | ✓ |  |

### 632. `T_IV_GTSETTINGENTRY` — T_IV_GTSETTINGENTRY(金税连接设置明细)

- 字段 **25** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSETTLEORGID | 业务组织内码 | int | - | ✓ |  |
| 5 | FGTURL | 金税连接地址 | nvarchar(255) | 255 | ✓ |  |
| 6 | FCOMPANYNAME | 企业名称 | nvarchar(255) | 255 | ✓ |  |
| 7 | FTAXNUMBER | 纳税人识别号 | nvarchar(255) | 255 | ✓ |  |
| 8 | FMAILINFO | 企业地址电话 | nvarchar(255) | 255 | ✓ |  |
| 9 | FBANKINFO | 企业开户行及账号 | nvarchar(255) | 255 | ✓ |  |
| 10 | FCACODE | CA密码 | nvarchar(255) | 255 | ✓ |  |
| 11 | FOCLIMIT | 普票卡票限额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FICLIMIT | 专票卡票限额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FTID | 云平台企业tid | nvarchar(50) | 50 | ✓ |  |
| 14 | FTNAME | 云平台企业名称 | nvarchar(255) | 255 | ✓ |  |
| 15 | FGTDISKNUMBER | 金税盘机号 | nvarchar(50) | 50 | ✓ |  |
| 16 | FISMAINDISK | 是否主盘 | char(1) | 1 | ✓ |  |
| 17 | FDISKNAME | 金税盘名称 | nvarchar(255) | 255 | ✓ |  |
| 18 | FRECEIVEURL | 收票地址 | nvarchar(255) | 255 | ✓ |  |
| 19 | FREGISTERADDRESS | 税盘登记地址 | nvarchar(50) | 50 | ✓ |  |
| 20 | FTAXPLATFORMPASS | 税务平台密码 | nvarchar(50) | 50 | ✓ |  |
| 21 | FDEVICENUMBER | 税盘设备编号 | nvarchar(255) | 255 | ✓ |  |
| 22 | FPIAOZONECLIENTID | 票无忧ClientId | nvarchar(255) | 255 | ✓ |  |
| 23 | FPIAOZONECLIENTSECRET | 票无忧ClientSecret | nvarchar(255) | 255 | ✓ |  |
| 24 | FPIAOZONEENCRYPTKEY | 票无忧加密密钥 | nvarchar(50) | 50 | ✓ |  |
| 25 | FTAXSERVICEPROVIDER | 税控服务商 | varchar(20) | 20 | ✓ |  |

### 633. `T_IV_GTTAXCODE` — T_IV_GTTAXCODE（税收分类编码）

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FMASTERID | 组织隔离字段 | int | - | ✓ |  |
| 3 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 5 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 6 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 7 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 13 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 14 | FTAXCODE | 税收分类编码 | nvarchar(50) | 50 | ✓ |  |
| 15 | FPARENTCODE | 上级编码 | nvarchar(50) | 50 | ✓ |  |
| 16 | FTAXRATE | 税率 | nvarchar(50) | 50 | ✓ |  |
| 17 | FTAXPOLICY | 税收优惠政策内容 | nvarchar(255) | 255 | ✓ |  |
| 18 | FVERSION | 版本 | nvarchar(50) | 50 | ✓ |  |
| 19 | FSYSPRESET | 系统预置 | char(1) | 1 | ✓ |  |
| 20 | FISSUMMARY | 汇总项 | char(1) | 1 | ✓ |  |

### 634. `T_IV_GTTAXCODE_L` — T_IV_GTTAXCODE_L（税收分类编码多语言）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(2000) | 2000 | ✓ |  |

### 635. `T_IV_MATERIALMATCH` — T_IV_MATERIALMATCH（物料对应表）

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 4 | FCREATORID | 创建人内码 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 6 | FMODIFIERID | 修改人内码 | int | - | ✓ |  |
| 7 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 8 | FAUDITORID | 审核人内码 | int | - | ✓ |  |
| 9 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 10 | FSUPPLIER | 供应商 | int | - | ✓ |  |
| 11 | FORGID | 结算组织 | int | - | ✓ |  |

### 636. `T_IV_MATERIALMATCHENTRY` — T_IV_MATERIALMATCHENTRY（物料对应表明细）

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMATERIAL | 物料 | int | - | ✓ |  |
| 5 | FUNITID | 计价单位 | int | - | ✓ |  |
| 6 | FMATCHINGNAME | 对应货物名称 | nvarchar(255) | 255 | ✓ |  |
| 7 | FMATCHINGUNIT | 对应单位 | nvarchar(255) | 255 | ✓ |  |
| 8 | FMATCHINGSPEC | 对应规格型号 | nvarchar(255) | 255 | ✓ |  |

### 637. `T_IV_OPERATEUSERLOG` — T_IV_OPERATEUSERLOG（记录进行过操作的用户）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FOPERATEKEY | 操作标识 | varchar(50) | 50 | ✓ |  |
| 3 | FUSERID | 用户ID | int | - | ✓ |  |
| 4 | FISSYNCHRONIZED | 是否已同步 | char(1) | 1 | ✓ |  |

### 638. `T_IV_PURCHASEICRECINV` — T_IV_PURCHASEICRECINV(采购发票收票信息)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FRECINV | 收票单内码 | int | - | ✓ |  |
| 5 | FISFROMSRCBILL | 是否从源单携带 | char(1) | 1 | ✓ |  |

### 639. `T_IV_PURCHASEIC_O` — T_IV_PURCHASEIC_O(采购发票其他信息)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FIVSUPPLIERID | 开票供应商内码 | int | - | ✓ |  |
| 3 | FINVOICETITLE | 发票抬头 | nvarchar(255) | 255 | ✓ |  |
| 4 | FTAXREGISTERCODE | 纳税人识别号 | nvarchar(255) | 255 | ✓ |  |
| 5 | FOPENBANKNAME | 开户银行 | nvarchar(255) | 255 | ✓ |  |
| 6 | FBANKCODE | 银行账号 | nvarchar(255) | 255 | ✓ |  |
| 7 | FTEL | 联系电话 | nvarchar(255) | 255 | ✓ |  |
| 8 | FADDRESS | 通讯地址 | nvarchar(255) | 255 | ✓ |  |
| 9 | FSOURCEIVCODE | 原发票代码 | nvarchar(255) | 255 | ✓ |  |
| 10 | FSOURCEIVNUMBER | 原发票号码 | nvarchar(255) | 255 | ✓ |  |
| 11 | FIVCODE | 发票代码 | nvarchar(255) | 255 | ✓ |  |
| 12 | FIVNUMBER | 发票号码 | nvarchar(255) | 255 | ✓ |  |
| 13 | FGTSTATUS | 金税开票状态 | char(1) | 1 | ✓ |  |
| 14 | FGTPRINTCOUNT | 金税打印发票次数 | int | - | ✓ |  |
| 15 | FGTPRINTLISTCOUNT | 金税打印清单次数 | int | - | ✓ |  |
| 16 | FHAVEIVLIST | 是否有发票清单 | char(1) | 1 | ✓ |  |
| 17 | FDRAWER | 开票员 | nvarchar(50) | 50 | ✓ |  |
| 18 | FPAYEE | 收款员 | nvarchar(50) | 50 | ✓ |  |
| 19 | FREVIEWER | 复核人 | nvarchar(50) | 50 | ✓ |  |
| 20 | FGTDISKNUMBER | 金税盘机号 | nvarchar(50) | 50 | ✓ |  |
| 21 | FCHECKCODE | 校验码 | varchar(4000) | 4000 | ✓ |  |

### 640. `T_IV_PUREXPINVRECINV` — T_IV_PUREXPINVRECINV(采购费用发票收票信息)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FRECINV | 收票单内码 | int | - | ✓ |  |
| 5 | FISFROMSRCBILL | 是否从源单携带 | char(1) | 1 | ✓ |  |

### 641. `T_IV_PUREXPINV_O` — T_IV_PUREXPINV_O(采购费用发票其他信息)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FSrcSetAccountType | 源单立账类型 | char(1) | 1 | ✓ |  |

### 642. `T_IV_RECEIVEDINVOICE` — T_IV_RECEIVEDINVOICE(收票单)

- 字段 **47** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 4 | FPURNAME | 购货方名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FPURTAXNUMBER | 购货方纳税识别号 | nvarchar(255) | 255 | ✓ |  |
| 6 | FPURMAILINFO | 购货方地址电话 | nvarchar(255) | 255 | ✓ |  |
| 7 | FPURBANKINFO | 购货方银行信息 | nvarchar(255) | 255 | ✓ |  |
| 8 | FSALENAME | 销售方名称 | nvarchar(255) | 255 | ✓ |  |
| 9 | FSALETAXNUMBER | 销售方纳税人识别号 | nvarchar(255) | 255 | ✓ |  |
| 10 | FSALEMAILINFO | 销售方地址电话 | nvarchar(255) | 255 | ✓ |  |
| 11 | FSALEBANKINFO | 销售方开户行及账号 | nvarchar(255) | 255 | ✓ |  |
| 12 | FIVCODE | 发票代码 | nvarchar(50) | 50 | ✓ |  |
| 13 | FIVNUMBER | 发票号码 | nvarchar(50) | 50 | ✓ |  |
| 14 | FSUMAMOUNT | 总金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FSUMTAXAMOUNT | 合计税额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FSUMALLAMOUNT | 价税合计金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FINVOICETYPE | 发票类别 | varchar(10) | 10 | ✓ |  |
| 18 | FSCANCONFIRMDATE | 扫描认证日期 | datetime | - |  |  |
| 19 | FISCONFIRM | 是否勾选认证 | char(1) | 1 | ✓ |  |
| 20 | FCHECKDATE | 勾选日期 | datetime | - |  |  |
| 21 | FISSCANCONFIRM | 是否扫描认证 | char(1) | 1 | ✓ |  |
| 22 | FOPENDATE | 开票日期 | datetime | - |  |  |
| 23 | FISEXAMINE | 是否查验 | char(1) | 1 | ✓ |  |
| 24 | FCONFIRMDATE | 勾选认证日期 | datetime | - |  |  |
| 25 | FSTATUS | 发票状态 | varchar(10) | 10 | ✓ |  |
| 26 | FCREATEDATE | 制单日期 | datetime | - | ✓ |  |
| 27 | FPDFURL | PDF地址 | nvarchar(255) | 255 | ✓ |  |
| 28 | FISCHECK | 是否勾选 | char(1) | 1 | ✓ |  |
| 29 | FCREATORID | 制单人内码 | int | - | ✓ |  |
| 30 | FLINKIVNUMBER | 关联发票号码 | nvarchar(100) | 100 | ✓ |  |
| 31 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 32 | FSOURCEORGID | 来源组织 | int | - | ✓ |  |
| 33 | FPICTUREURL | 发票图片地址 | nvarchar(255) | 255 | ✓ |  |
| 34 | FLINKBILLTYPE | 关联单据类型 | varchar(36) | 36 | ✓ |  |
| 35 | FEXAMINEDESC | 查验结果 | nvarchar(255) | 255 | ✓ |  |
| 36 | FPIAOZONESERIALNUMBER | 票无忧发票流水号 | nvarchar(255) | 255 | ✓ |  |
| 37 | FGENERATETYPE | 生成方式 | char(1) | 1 | ✓ |  |
| 38 | FDRAWER | 开票员 | nvarchar(50) | 50 | ✓ |  |
| 39 | FPAYEE | 收款员 | nvarchar(50) | 50 | ✓ |  |
| 40 | FREVIEWER | 复核人 | nvarchar(50) | 50 | ✓ |  |
| 41 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 42 | FCHECKCODE | 校验码 | varchar(100) | 100 | ✓ |  |
| 43 | FPROXYMARK | 代开标识 | char(1) | 1 | ✓ |  |
| 44 | FTAXPERIOD | 税款所属期 | varchar(20) | 20 | ✓ |  |
| 45 | FLINKBILLID | 关联单据内码 | bigint | - | ✓ |  |
| 46 | FPASSENGERNAME | 旅客姓名 | nvarchar(100) | 100 | ✓ |  |
| 47 | FTAXRATE | 税率 | decimal(23,10) | 23 | ✓ |  |

### 643. `T_IV_RECEIVEDINVOICEENTRY` — T_IV_RECEIVEDINVOICEENTRY(收票单明细)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FITEMNAME | 项目名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FUNIT | 单位 | nvarchar(50) | 50 | ✓ |  |
| 6 | FSPECIFICATIONS | 规格 | nvarchar(50) | 50 | ✓ |  |
| 7 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 9 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FTAXRATE | 税率 | decimal(23,10) | 23 | ✓ |  |
| 11 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FTAXCODE | 税收分类编码 | nvarchar(50) | 50 | ✓ |  |

### 644. `T_IV_REDINVINFOTABLE` — T_IV_REDINVINFOTABLE(红字专票信息表)

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 4 | FPURNAME | 购货方名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FPURTAXNUMBER | 购货方纳税识别号 | nvarchar(255) | 255 | ✓ |  |
| 6 | FSALENAME | 销售方名称 | nvarchar(255) | 255 | ✓ |  |
| 7 | FSALETAXNUMBER | 销售方纳税人识别号 | nvarchar(255) | 255 | ✓ |  |
| 8 | FIVCODE | 发票代码 | nvarchar(50) | 50 | ✓ |  |
| 9 | FIVNUMBER | 发票号码 | nvarchar(50) | 50 | ✓ |  |
| 10 | FSUMAMOUNT | 总金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FSUMTAXAMOUNT | 合计税额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FSUMALLAMOUNT | 价税合计金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FOPENDATE | 开票日期 | datetime | - |  |  |
| 14 | FCREATEDATE | 制单日期 | datetime | - | ✓ |  |
| 15 | FCREATORID | 制单人内码 | int | - | ✓ |  |
| 16 | FINCLUDETAX | 含税标识 | char(1) | 1 | ✓ |  |
| 17 | FINFOTABLENUMBER | 信息表编号 | nvarchar(255) | 255 | ✓ |  |
| 18 | FREQUESTNUMBER | 申请单号 | nvarchar(255) | 255 | ✓ |  |
| 19 | FSTATUSCODE | 状态码 | nvarchar(255) | 255 | ✓ |  |
| 20 | FSTATUSDESC | 状态描述 | nvarchar(255) | 255 | ✓ |  |

### 645. `T_IV_REDINVINFOTABLEENTRY` — T_IV_REDINVINFOTABLEENTRY(红字专票信息表明细)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FITEMNAME | 项目名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FUNIT | 单位 | nvarchar(50) | 50 | ✓ |  |
| 6 | FSPECIFICATIONS | 规格 | nvarchar(50) | 50 | ✓ |  |
| 7 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 9 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FTAXRATE | 税率 | decimal(23,10) | 23 | ✓ |  |
| 11 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FTAXCODE | 税收分类编码 | nvarchar(50) | 50 | ✓ |  |
| 13 | FTAXPOLICY | 税收优惠政策 | nvarchar(50) | 50 | ✓ |  |
| 14 | FVERSION | 版本 | nvarchar(50) | 50 | ✓ |  |

### 646. `T_IV_SALEEXINV` — T_IV_SALEEXINV(销售费用发票)

- 字段 **52** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FFORMID | 单据对象 | varchar(36) | 36 | ✓ |  |
| 4 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 5 | FREDBLUE | 红蓝字 | CHAR(1) | 1 | ✓ |  |
| 6 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 7 | FINVOICENO | 发票号 | nvarchar(2000) | 2000 | ✓ |  |
| 8 | FINVOICEDATE | 发票日期 | datetime | - |  |  |
| 9 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 10 | FCONTACTUNIT | 往来单位内码 | int | - | ✓ |  |
| 11 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 12 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 13 | FMAINBOOKSTDCURRID | 主账簿本位币 | int | - | ✓ |  |
| 14 | FISTAX | 是否含税 | char(1) | 1 | ✓ |  |
| 15 | FOPENSTATUS | 开票核销状态 | char(1) | 1 | ✓ |  |
| 16 | FSETTLEORGID | 结算组织内码 | int | - | ✓ |  |
| 17 | FSALEORGID | 销售组织内码 | int | - | ✓ |  |
| 18 | FSALEDEPTID | 销售部门内码 | int | - | ✓ |  |
| 19 | FSALEGROUPID | 销售组内码 | int | - | ✓ |  |
| 20 | FSALEERID | 销售员内码 | int | - | ✓ |  |
| 21 | FTAXAMOUNTFOR | 税额 | decimal(23,10) | 23 | ✓ |  |
| 22 | FTAXAMOUNT | 税额本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FHEADAUXPRICEFOR | 不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FHEADAUXPRICE | 不含税金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 25 | FAFTERTOTALTAXFOR | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 26 | FAFTERTOTALTAX | 价税合计本位币 | decimal(23,10) | 23 | ✓ |  |
| 27 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 28 | FEXCHANGETYPE | 汇率类型 | int | - | ✓ |  |
| 29 | FSETTLETYPEID | 结算方式内码 | int | - | ✓ |  |
| 30 | FTAXREGISTERCODE | 纳税人识别号 | nvarchar(255) | 255 | ✓ |  |
| 31 | FPURCHASERADDRESS | 购方地址 | nvarchar(255) | 255 | ✓ |  |
| 32 | FPURCHASERACCOUNT | 购方银行账号 | nvarchar(100) | 100 | ✓ |  |
| 33 | FCREATORID | 制单人内码 | int | - | ✓ |  |
| 34 | FCREATEDATE | 制单日期 | datetime | - | ✓ |  |
| 35 | FMODIFIERID | 最近修改人内码 | int | - | ✓ |  |
| 36 | FMODIFYDATE | 最新修改日期 | datetime | - |  |  |
| 37 | FAPPROVERID | 审核人内码 | int | - | ✓ |  |
| 38 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 39 | FACCOUNTSYSTEM | 会计核算体系 | int | - | ✓ |  |
| 40 | FINVOICETITLE | 发票抬头 | nvarchar(255) | 255 | ✓ |  |
| 41 | FOPENBANKNAME | 开户银行 | nvarchar(255) | 255 | ✓ |  |
| 42 | FTEL | 联系电话 | nvarchar(50) | 50 | ✓ |  |
| 43 | FSOURCEIVCODE | 原发票代码 | nvarchar(255) | 255 | ✓ |  |
| 44 | FSOURCEIVNUMBER | 原发票号码 | nvarchar(255) | 255 | ✓ |  |
| 45 | FIVCODE | 发票代码 | nvarchar(255) | 255 | ✓ |  |
| 46 | FIVNUMBER | 发票号码 | nvarchar(255) | 255 | ✓ |  |
| 47 | FGTSTATUS | 金税开票状态 | char(1) | 1 | ✓ |  |
| 48 | FGTPRINTCOUNT | 金税打印发票次数 | int | - | ✓ |  |
| 49 | FGTPRINTLISTCOUNT | 金税打印清单次数 | int | - | ✓ |  |
| 50 | FHAVEIVLIST | 是否有发票清单 | char(1) | 1 | ✓ |  |
| 51 | FISPRICEEXCLUDETAX | 价外税 | char(1) | 1 | ✓ |  |
| 52 | FISHOOKMATCH | 不参与开票核销 | char(1) | 1 | ✓ |  |

### 647. `T_IV_SALEEXINVENTRY` — T_IV_SALEEXINVENTRY(销售费用发票明细)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSRCBILLTYPEID | 源单类型 | varchar(36) | 36 | ✓ |  |
| 4 | FSRCBILLNO | 源单编号 | nvarchar(80) | 80 | ✓ |  |
| 5 | FSEQ | 序号 | int | - | ✓ |  |
| 6 | FPRICEUNITID | 计价单位内码 | int | - | ✓ |  |
| 7 | FPRICEQTY | 计价数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FAUXPRICE | 不含税单价 | decimal(23,10) | 23 | ✓ |  |
| 9 | FAUXTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 10 | FTAXRATE | 税率 | decimal(19,6) | 19 | ✓ |  |
| 11 | FDETAILTAXAMOUNTFOR | 税额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FEXPENSEID | 费用项目内码 | int | - | ✓ |  |
| 13 | FALLAMOUNTFOR | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 14 | FAMOUNTFOR | 不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FDETAILTAXAMOUNT | 税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 16 | FNOTAXAMOUNT | 不含税金额本币位 | decimal(23,10) | 23 | ✓ |  |
| 17 | FALLAMOUNT | 价税合计本币位 | decimal(23,10) | 23 | ✓ |  |
| 18 | FOPENSTATUS | 开票核销状态 | char(1) | 1 | ✓ |  |
| 19 | FOPENAMOUNTFOR | 已开票核销金额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FDONOTMATCH | 不参与核销 | char(1) | 1 | ✓ |  |
| 21 | FCOMMENT | 备注 | nvarchar(255) | 255 | ✓ |  |
| 22 | FPUSHREDAMOUNTFOR | 已下推红字发票金额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FMATCHNOTTAXAMTFOR | 已核销不含税金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FCustMatID | 客户物料编码 | varchar(30) | 30 | ✓ |  |
| 25 | FCustMatName | 客户物料名称 | varchar(80) | 80 | ✓ |  |
| 26 | FDEDUCTION | 差额发票扣除额 | decimal(23,10) | 23 | ✓ |  |
| 27 | FTAXDEDUCTION | 差额发票扣除税额 | decimal(23,10) | 23 | ✓ |  |

### 648. `T_IV_SALEEXINVENTRY_LK` — T_IV_SALEEXINVENTRY_LK(销售费用发票明细关联表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLINKID | 主键 | int | - | ✓ |  |
| 2 | FSTABLEID | 表名ID | int | - | ✓ |  |
| 3 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 4 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | FENTRYID | 应付单的明细表的主键 | int | - | ✓ | PK |
| 6 | FIVLNKTRACKERID | 开票数量状态图ID | nvarchar(100) | 100 | ✓ |  |
| 7 | FIVLNKSSTATE | 开票数量状态 | nvarchar(200) | 200 | ✓ |  |
| 8 | FIVLNKAMOUNT | 开票数量转换金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FRECLNKTRACKERID | 开票金额状态图ID | nvarchar(100) | 100 | ✓ |  |
| 10 | FRECLNKSSTATE | 开票金额状态 | nvarchar(200) | 200 | ✓ |  |
| 11 | FRECLNKAMOUNT | 开票金额转换金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 13 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 14 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 15 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 16 | FALLAMOUNTFOROLD | 源单携带的原始金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FALLAMOUNTFOR | 分配到源单的金额 | decimal(23,10) | 23 | ✓ |  |

### 649. `T_IV_SALEEXINV_O` — T_IV_SALEEXINV_O(销售费用发票其他信息)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FSERIALNUMBER | 开票流水号 | nvarchar(50) | 50 | ✓ |  |
| 3 | FSOURCESERIALNUM | 原开票流水号 | nvarchar(50) | 50 | ✓ |  |
| 4 | FPDFURL | 电子发票PDF地址 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDRAWER | 开票员 | nvarchar(50) | 50 | ✓ |  |
| 6 | FPAYEE | 收款员 | nvarchar(50) | 50 | ✓ |  |
| 7 | FREVIEWER | 复核人 | nvarchar(50) | 50 | ✓ |  |
| 8 | FGTDISKNUMBER | 金税盘机号 | nvarchar(50) | 50 | ✓ |  |
| 9 | FINFOTABLENUMBER | 信息表编号 | nvarchar(255) | 255 | ✓ |  |
| 10 | FSrcSetAccountType | 源单立账类型 | char(1) | 1 | ✓ |  |
| 11 | FCHECKCODE | 校验码 | varchar(4000) | 4000 | ✓ |  |

### 650. `T_IV_SALESICENTRY_LK` — T_IV_SALESICENTRY_LK(销售发票明细关联表)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLINKID | 主键 | int | - | ✓ |  |
| 2 | FSTABLEID | 表名ID | int | - |  |  |
| 3 | FSBILLID | 上游单据头的主键 | int | - | ✓ |  |
| 4 | FSID | 上游单据明细表的主键 | int | - | ✓ |  |
| 5 | FENTRYID | 应付单的明细表的主键 | int | - | ✓ | PK |
| 6 | FIVLNKTRACKERID | 开票数量状态图ID | nvarchar(100) | 100 |  |  |
| 7 | FIVLNKSSTATE | 开票数量状态 | nvarchar(200) | 200 |  |  |
| 8 | FIVLNKAMOUNT | 开票数量转换金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FRECLNKTRACKERID | 开票金额状态图ID | nvarchar(100) | 100 |  |  |
| 10 | FRECLNKSSTATE | 开票金额状态 | nvarchar(200) | 200 |  |  |
| 11 | FRECLNKAMOUNT | 开票金额转换金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 13 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 14 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 15 | FSTABLENAME | 源单表格名 | varchar(30) | 30 | ✓ |  |
| 16 | FBASICUNITQTYOLD | 源单携带的原始值 | decimal(23,10) | 23 | ✓ |  |
| 17 | FBASICUNITQTY | 分配到源单的值 | decimal(23,10) | 23 | ✓ |  |
| 18 | FALLAMOUNTFOROLD | 源单携带的原始金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FALLAMOUNTFOR | 分配到源单的金额 | decimal(23,10) | 23 | ✓ |  |

### 651. `T_IV_SALESIC_O` — T_IV_SALESIC_O(销售发票其他信息)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FSOURCEIVCODE | 原发票代码 | nvarchar(255) | 255 | ✓ |  |
| 3 | FSOURCEIVNUMBER | 原发票号码 | nvarchar(255) | 255 | ✓ |  |
| 4 | FIVCODE | 发票代码 | nvarchar(255) | 255 | ✓ |  |
| 5 | FIVNUMBER | 发票号码 | nvarchar(255) | 255 | ✓ |  |
| 6 | FGTSTATUS | 金税开票状态 | char(1) | 1 | ✓ |  |
| 7 | FGTPRINTCOUNT | 金税打印发票次数 | int | - | ✓ |  |
| 8 | FGTPRINTLISTCOUNT | 金税打印清单次数 | int | - | ✓ |  |
| 9 | FHAVEIVLIST | 是否有发票清单 | char(1) | 1 | ✓ |  |
| 10 | FSOURCESERIALNUM | 原开票流水号 | nvarchar(50) | 50 | ✓ |  |
| 11 | FPDFURL | 电子发票PDF地址 | nvarchar(255) | 255 | ✓ |  |
| 12 | FSrcSetAccountType | 源单立账类型 | char(1) | 1 | ✓ |  |
| 13 | FDRAWER | 开票员 | nvarchar(50) | 50 | ✓ |  |
| 14 | FPAYEE | 收款员 | nvarchar(50) | 50 | ✓ |  |
| 15 | FREVIEWER | 复核人 | nvarchar(50) | 50 | ✓ |  |
| 16 | FGTDISKNUMBER | 金税盘机号 | nvarchar(50) | 50 | ✓ |  |
| 17 | FIVCUSTOMERID | 开票客户内码 | int | - | ✓ |  |
| 18 | FINFOTABLENUMBER | 信息表编号 | nvarchar(255) | 255 | ✓ |  |
| 19 | FCHECKCODE | 校验码 | varchar(4000) | 4000 | ✓ |  |
| 20 | FGETCOSTLASTEDDATE | 获取成本时间 | datetime | - |  |  |
| 21 | FCOSTCALDATE | 成本核算时间 | datetime | - |  |  |

### 652. `T_IV_SOCCOSTENTRY` — T_IV_SOCCOSTENTRY(销售发票成本明细表)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FMETRIALID | 物料编码 | int | - | ✓ |  |
| 4 | FPRICEUNIT | 计价单位 | int | - | ✓ |  |
| 5 | FPRICEUNITQTY | 计价数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FOUTSTOCKTYPE | 源出库单类型 | varchar(36) | 36 | ✓ |  |
| 7 | FBILLNOSRC | 源单单号 | varchar(60) | 60 | ✓ |  |
| 8 | FROWNOSRC | 源单内码 | int | - | ✓ |  |
| 9 | FSEQSRC | 源单行号 | int | - | ✓ |  |
| 10 | FACCTSYS | 核算体系 | int | - | ✓ |  |
| 11 | FACCTPOLICY | 会计政策 | int | - | ✓ |  |
| 12 | FCOSTPRICE | 成本价 | decimal(23,10) | 23 | ✓ |  |
| 13 | FBASEQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FCOSTAMT | 成本金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FBASICUNIT | 基本单位 | int | - | ✓ |  |
| 16 | FFINORGID | 核算组织 | int | - | ✓ |  |

### 653. `T_IV_TAXINFO` — T_IV_TAXINFO（纳税信息设置）

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTAXINFOID | 纳税信息内码 | int | - | ✓ |  |
| 2 | FMASTERID | 组织隔离字段 | int | - | ✓ |  |
| 3 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 5 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 6 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 7 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 13 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 14 | FFORBIDERID | 禁用人 | int | - | ✓ |  |
| 15 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 16 | FISSYSPRESET | 是否系统预设 | char(1) | 1 | ✓ |  |
| 17 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 18 | FTAXNUMBER | 纳税人识别号 | nvarchar(255) | 255 | ✓ |  |
| 19 | FCOMPANYNAME | 公司名称 | nvarchar(255) | 255 | ✓ |  |
| 20 | FPHONENUMBER | 默认收票手机号 | nvarchar(50) | 50 | ✓ |  |
| 21 | FCLIENTID | 发票云的开发者信息的appID | nvarchar(255) | 255 | ✓ |  |
| 22 | FCLIENTSECRET | 发票云的开发者信息的密钥 | nvarchar(255) | 255 | ✓ |  |

### 654. `T_IV_TAXINFO_L` — T_IV_TAXINFO_L（纳税信息设置多语言）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FTAXINFOID | 纳税信息内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

### 655. `T_IV_UNITMAPPING` — T_IV_UNITMAPPING（电子发票单位对应表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUNITID | 计量单位ID | int | - | ✓ |  |
| 2 | FELECTRONICUNIT | 电子发票单位名称 | nvarchar(50) | 50 | ✓ |  |

### 656. `Table_302T_GL_DEPOSITSCHEME_L` — Table_302T_GL_DEPOSITSCHEME_L（凭证转存方案多语言表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 转存方案内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FEXPLANATION | 摘要 | nvarchar(255) | 255 | ✓ |  |

### 657. `t_AP_HookPayable` — t_AP_HookPayable(暂估应付单表头)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 4 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 5 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 6 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 7 | FSOURCESYSTEM | 来源系统 | char(1) | 1 | ✓ |  |
| 8 | FMAINBOOKSTDCURRID | 主账薄本位币 | int | - | ✓ |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FCANCELLERID | 作废人内码 | int | - | ✓ |  |
| 11 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 12 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 13 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 14 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 15 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 16 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 17 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 18 | FHOOKTYPE | 暂估类型 | char(1) | 1 | ✓ |  |

### 658. `t_AP_HookPayableEntry` — t_AP_HookPayableEntry(暂估应付单单据表体)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FCONTACTUNITTYPE | 往来单位类型 | varchar(20) | 20 | ✓ |  |
| 5 | FCONTACTUNIT | 往来单位 | int | - | ✓ |  |
| 6 | FHOOKAMOUNT | 暂全金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 7 | FHOOKAMOUNTFOR | 暂估金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 9 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 10 | FMATERIALID | 物料 | int | - | ✓ |  |
| 11 | FEXPID | 费用项目 | int | - | ✓ |  |

### 659. `t_AP_MatchTypeConfig` — t_AP_MatchTypeConfig(核销类型配置)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FMatchType | 核销类型 | char(1) | 1 |  |  |
| 3 | FMatchSchemeFromId | 核销方案 | varchar(30) | 30 |  |  |
| 4 | FAdjFromId | 调整单 | varchar(30) | 30 |  |  |
| 5 | FRecordFromId | 核销记录动态表单 | varchar(30) | 30 |  |  |
| 6 | FMatchRecordFromId | 核销记录 | varchar(30) | 30 |  |  |
| 7 | FAdjRule | 调整规则 | varchar(200) | 200 |  |  |
| 8 | FBillNo | 编码 | varchar(30) | 30 |  |  |
| 9 | FSpecialMatchFromId | 特殊业务核销标识 | varchar(30) | 30 |  |  |
| 10 | FAdjBillTypeId | 调整单单据类型 | varchar(36) | 36 |  |  |
| 11 | FBillRuleId | 调整单编码规则 | varchar(36) | 36 | ✓ |  |
| 12 | FInnerADJFROMID | 内部调整单 | varchar(36) | 36 |  |  |
| 13 | FInnerADJBILLTYPEID | 内部应付调整单单据类型 | varchar(36) | 36 |  |  |
| 14 | FWriteOffADJFormID | 转销调整单 | varchar(36) | 36 |  |  |
| 15 | FWriteOffADJBillTypeID | 转销调整单单据类型 | varchar(36) | 36 |  |  |
| 16 | FWriteOffMatchFormID | 转销业务核销标识 | varchar(36) | 36 |  |  |

### 660. `t_AP_payable_O` — t_AP_payable_O(应付单表头扩展表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FSCANPOINT | 扫描点 | int | - | ✓ |  |
| 3 | FISCASHPURCHASE | 现购 | char(1) | 1 | ✓ |  |
| 4 | FISINSIDEBILL | 外部单据 | char(1) | 1 | ✓ |  |
| 5 | FWBOPENQTY | 反写开票数量 | char(1) | 1 | ✓ |  |

### 661. `t_AR_UserDFieldConfig` — t_AR_UserDFieldConfig(应收应付 转销字段设置表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FBILLFROMID | FORMID值 | VARCHAR(36) | 36 | ✓ |  |

### 662. `t_AR_UserDFieldConfigEntry` — t_AR_UserDFieldConfigEntry(应收应付 转销字段设置表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FSEQ | 顺序号 | int | - | ✓ |  |
| 4 | FFIELDKEY | 字段名称 | VARCHAR(30) | 30 | ✓ |  |
| 5 | FENTITYNAME | 实体名称 | NVARCHAR(60) | 60 | ✓ |  |

### 663. `t_AR_receivable_O` — t_AR_receivable_O(应收单表头扩展表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FSCANPOINT | 扫描点 | int | - | ✓ |  |
| 3 | FWBOPENQTY | 反写开票数量 | char(1) | 1 | ✓ |  |
| 4 | FGETCOSTLASTEDDATE | 获取成本时间 | datetime | - |  |  |
| 5 | FCOSTCALDATE | 成本核算时间 | datetime | - |  |  |

### 664. `t_ER_ExpenseReimb` — t_ER_ExpenseReimb(费用报销单表头)

- 字段 **48** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 4 | FFormID | 单据ID | varchar(80) | 80 | ✓ |  |
| 5 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 6 | FPERSON | 人员 | int | - |  |  |
| 7 | FPEERPERSON | 同行人员 | nvarchar(255) | 255 |  |  |
| 8 | FDATE | 申请日期 | datetime | - | ✓ |  |
| 9 | FPROPOSERID | 申请人 | int | - | ✓ |  |
| 10 | FREQUESTDEPTID | 申请部门 | int | - | ✓ |  |
| 11 | FORGID | 申请组织 | int | - | ✓ |  |
| 12 | FCONTACTPHONENO | 联系电话 | nvarchar(50) | 50 |  |  |
| 13 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 14 | FEXPENSEDEPTID | 费用承担部门 | int | - |  |  |
| 15 | FEXPENSEORGID | 费用承担组织 | int | - |  |  |
| 16 | FCOMBINEDPAY | 是否合并付款 | char(1) | 1 |  |  |
| 17 | FPAYORGID | 付款组织 | int | - | ✓ |  |
| 18 | FCONTACTUNITTYPE | 往来单位类型 | varchar(36) | 36 |  |  |
| 19 | FCONTACTUNIT | 往来单位 | int | - |  |  |
| 20 | FRequestType | 申请类型 | char(1) | 1 |  |  |
| 21 | FLOCCURRENCYID | 本位币 | int | - |  |  |
| 22 | FEXCHANGETYPEID | 汇率类型 | int | - |  |  |
| 23 | FEXCHANGERATE | 汇率 | decimal(23, 10) | 23 |  |  |
| 24 | FExpAmountSum | 费用金额汇总 | decimal(23, 10) | 23 |  |  |
| 25 | FReqAmountSum | 付退款金额汇总 | decimal(23, 10) | 23 |  |  |
| 26 | FLocExpAmountSum | 核定费用金额本位币 | decimal(23, 10) | 23 |  |  |
| 27 | FLocReqAmountSum | 核定申请金额本位币 | decimal(23, 10) | 23 |  |  |
| 28 | FReqReimbAmountSum | 申请报销金额汇总 | decimal(23, 10) | 23 | ✓ |  |
| 29 | FReqPayReFoundAmountSum | 申请付退款金额汇总 | decimal(23, 10) | 23 | ✓ |  |
| 30 | FBANKACNTID | 银行账号 | int | - |  |  |
| 31 | FCREATORID | 创建人 | int | - |  |  |
| 32 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 33 | FMODIFIERID | 修改人 | int | - |  |  |
| 34 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 35 | FAPPROVERID | 审核人 | int | - |  |  |
| 36 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 37 | FCANCELLERID | 作废人 | int | - |  |  |
| 38 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 39 | FCANCELSTATUS | 作废状态 | char(1) | 1 |  |  |
| 40 | FOtherPayBillNumber | 下游其他应付单编码 | nvarchar(30) | 30 |  |  |
| 41 | FCAUSA | 事由 | nvarchar(500) | 500 |  |  |
| 42 | FReimbType | 费用类型 | int | - | ✓ |  |
| 43 | FSPLITENTRY | 拆分行 | char(1) | 1 | ✓ |  |
| 44 | FIsCostOfOutORG | 费用外部承担 | char(1) | 1 | ✓ |  |
| 45 | FOUTCONTACTUNITTYPE | 外部往来单位类型 | varchar(36) | 36 |  |  |
| 46 | FOUTCONTACTUNIT | 外部往来单位 | int | - |  |  |
| 47 | FSCANPOINT | 扫描点 | int | - | ✓ |  |
| 48 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |

### 665. `t_ER_ExpenseReimbEntry` — t_ER_ExpenseReimbEntry(费用报销单表体)

- 字段 **55** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FSEQ | FSEQ | int | - | ✓ |  |
| 4 | FINVOICETYPE | 报销凭证类型 | varchar(20) | 20 |  |  |
| 5 | FEXPID | 费用项目 | int | - | ✓ |  |
| 6 | FTAXSUBMITAMT | 不含税金额 | decimal(23, 10) | 23 |  |  |
| 7 | FTAXRATE | 税率 | decimal(23, 10) | 23 |  |  |
| 8 | FTAXAMT | 税额 | decimal(23, 10) | 23 |  |  |
| 9 | FExpenseAmount | 申请费用金额 | decimal(23, 10) | 23 |  |  |
| 10 | FExpSubmitAmount | 核定费用金额 | decimal(23, 10) | 23 |  |  |
| 11 | FLOCEXPSUBMITAMOUNT | 核定费用金额本位币 | decimal(23,10) | 23 |  |  |
| 12 | FRequestAmount | 申请金额 | decimal(23, 10) | 23 |  |  |
| 13 | FReqSubmitAmount | 核定金额 | decimal(23, 10) | 23 |  |  |
| 14 | FLOCREQSUBMITAMOUNT | 核定金额本位币 | decimal(23,10) | 23 |  |  |
| 15 | FPRODUCTID | 费用承担产品 | int | - |  |  |
| 16 | FONLINEBANK | 通过网上银行支付 | char(1) | 1 |  |  |
| 17 | FBANKTYPE | 收款银行 | int | - |  |  |
| 18 | FBANKACCOUNTNAME | 账户名称 | nvarchar(50) | 50 |  |  |
| 19 | FBANKBRANCH | 开户银行 | nvarchar(50) | 50 |  |  |
| 20 | FPROVINCE | 省 | int | - |  |  |
| 21 | FBANKACCOUNT | 银行账号 | nvarchar(50) | 50 |  |  |
| 22 | FCITY | 城市 | int | - |  |  |
| 23 | FDISTRICT | 地区 | int | - |  |  |
| 24 | FSETTLLETYPEID | 结算方式 | int | - | ✓ |  |
| 25 | FPushPayAmount | 已下推付款/退款金额 | decimal(23, 10) | 23 |  |  |
| 26 | FPayedAmount | 已付金额 | decimal(23,10) | 23 |  |  |
| 27 | FBorrowAmount | 冲借款金额 | decimal(23,10) | 23 |  |  |
| 28 | FOffsetAmount | 冲销金额 | decimal(23,10) | 23 |  |  |
| 29 | FRefundedAmount | 已退金额 | decimal(23,10) | 23 |  |  |
| 30 | FWRITTENOFFAMOUNT | 已核销金额 | decimal(23,10) | 23 | ✓ |  |
| 31 | FWRITTENOFFSTATUS | 核销状态 | char(1) | 1 | ✓ |  |
| 32 | FSourceBillType | 源单类型 | varchar(36) | 36 |  |  |
| 33 | FSourceBillNo | 源单编码 | nvarchar(80) | 80 |  |  |
| 34 | FSosurceRowID | 源单分录 | int | - |  |  |
| 35 | FIsFromBorrow | 来源是否借款 | char(1) | 1 | ✓ |  |
| 36 | FSRCBORROWAMOUNT | 源单可冲借款金额 | decimal(23, 10) | 23 |  |  |
| 37 | FSrcOffSetAmount | 本次冲借款金额 | decimal(23, 10) | 23 |  |  |
| 38 | FTransferedAMOUNT | 已转移金额 | decimal(23,10) | 23 | ✓ |  |
| 39 | FPushTFSAMOUNT | 已下推转移金额 | decimal(23,10) | 23 | ✓ |  |
| 40 | FRemark | 备注 | nvarchar(500) | 500 |  |  |
| 41 | FLOCNOTAXAMOUNT | 不含税金额本位币 | decimal(23, 10) | 23 |  |  |
| 42 | FLOCTAXAMOUNT | 税额本位币 | decimal(23, 10) | 23 |  |  |
| 43 | FWRITTENOFFAMOUNT_C | 核销控制金额 | decimal(23, 10) | 23 |  |  |
| 44 | FREIMBNOTPAYAMOUNT | 报销未付款金额 | decimal(23, 10) | 23 |  |  |
| 45 | FExpenseDeptEntryID | 费用承担部门 | int | - | ✓ |  |
| 46 | FPushRecAmount | 已下推应收金额 | decimal(23,10) | 23 | ✓ |  |
| 47 | FORIGINALCURRENCYID | 原币别 | int | - | ✓ |  |
| 48 | FORIGINALAMOUNT | 原金额 | decimal(23,10) | 23 | ✓ |  |
| 49 | FORIGINALEXRATE | 付款汇率 | decimal(23,10) | 23 | ✓ |  |
| 50 | FTRAVELTYPE | 差旅费类型 | int | - | ✓ |  |
| 51 | FTRAVELAMOUNT | 差旅费金额 | decimal(23,10) | 23 | ✓ |  |
| 52 | FISREALNAME | 是否实名 | char(1) | 1 | ✓ |  |
| 53 | FTRAVELSEQ | 关联行程 | int | - | ✓ |  |
| 54 | FCIVILAVIATIONFUND | 民航发展基金 | decimal(23,10) | 23 | ✓ |  |
| 55 | FTRAVELAMOUNTFOR | 差旅费金额（原金额） | decimal(23,10) | 23 |  |  |

### 666. `t_ER_ExpenseReimbEntry_P` — t_ER_ExpenseReimbEntry_P(费用报销单出差信息)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 主键 | int | - | ✓ |  |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FTRAVELSTARTDATE | 开始日期 | datetime | - |  |  |
| 4 | FTRAVELENDDATE | 结束日期 | datetime | - |  |  |
| 5 | FDAYS | 天数 | int | - | ✓ |  |
| 6 | FTRAVELSTARTSITE | 出发地 | nvarchar(255) | 255 | ✓ |  |
| 7 | FTRAVELENDSITE | 目的地 | nvarchar(255) | 255 | ✓ |  |
| 8 | FFLYAMOUNT | 机票 | decimal(23, 10) | 23 | ✓ |  |
| 9 | FCITYTRAFFICFEE | 市内交通费 | decimal(23, 10) | 23 | ✓ |  |
| 10 | FOTHERTRAAMOUNT | 其他长途交通费 | decimal(23, 10) | 23 | ✓ |  |
| 11 | FLODGINGFEE | 住宿费 | decimal(23, 10) | 23 | ✓ |  |
| 12 | FTravelSubsidy | 出差补助 | decimal(23,10) | 23 | ✓ |  |
| 13 | FOtherExpense | 其他费用 | decimal(23,10) | 23 | ✓ |  |
| 14 | FFLYAMOUNTFOR | 机票(原金额) | decimal(23,10) | 23 | ✓ |  |
| 15 | FCITYTRAFFICFEEFOR | 市内交通费（原金额） | decimal(23,10) | 23 | ✓ |  |
| 16 | FTRAAMOUNTFOR | 其他长途交通费（原金额） | decimal(23,10) | 23 | ✓ |  |
| 17 | FLODGINGFEEFOR | 住宿费（原金额） | decimal(23,10) | 23 | ✓ |  |
| 18 | FTRAVELSUBSIDYFOR | 出差补助（原金额） | decimal(23,10) | 23 | ✓ |  |
| 19 | FOTHEREXPENSEFOR | 其他费用（原金额） | decimal(23,10) | 23 | ✓ |  |

### 667. `t_ER_ExpenseReimb_B` — t_ER_ExpenseReimb_B（费用报销-表头.银行信息）

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FSettlleTypeID | 结算方式 | int | - | ✓ |  |
| 3 | FBankTypeRecT | 收款银行 | int | - | ✓ |  |
| 4 | FProvinceT | 省（作废） | int | - | ✓ |  |
| 5 | FCityT | 市（作废） | int | - | ✓ |  |
| 6 | FDistrictT | 地区（作废） | int | - | ✓ |  |
| 7 | FBankBranchT | 开户银行 | nvarchar(255) | 255 | ✓ |  |
| 8 | FBankAccountNameT | 账户名称 | nvarchar(255) | 255 | ✓ |  |
| 9 | FBankAccountT | 银行账号 | nvarchar(255) | 255 | ✓ |  |
| 10 | FBankAddress | 银行地址 | nvarchar(120) | 120 |  |  |
| 11 | FBankCnaps | 联行号 | nvarchar(50) | 50 |  |  |
| 12 | FBANKDETAIL | 银行网点 | int | - | ✓ |  |
| 13 | FCOUNTRY | 国别 | nvarchar(255) | 255 | ✓ |  |
| 14 | FNPROVINCE | 省 | nvarchar(255) | 255 | ✓ |  |
| 15 | FNCITY | 城市 | nvarchar(255) | 255 | ✓ |  |
| 16 | FNDISTRICT | 地区 | nvarchar(255) | 255 | ✓ |  |

### 668. `t_GL_ContrastScheme` — t_GL_ContrastScheme（对账方案主表）

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSchemeID | 方案ID | int | - | ✓ |  |
| 2 | FBillNO | 方案编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FAcctTableID | 会计科目表ID | int | - | ✓ |  |
| 4 | FBookID | 账簿ID | int | - | ✓ |  |
| 5 | FDescription | 方案描述 | nvarchar(200) | 200 |  |  |
| 6 | FCREATORID | 创建人 | int | - |  |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFIERID | 修改人 | int | - |  |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 11 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 12 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 13 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |

### 669. `t_GL_ContrastSchemeAcct` — t_GL_ContrastSchemeAcct（对账方案明细科目表）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FEntryID | 分录ID | int | - | ✓ |  |
| 3 | FMULBASE | 方案关联的总账科目ID | int | - | ✓ |  |

### 670. `t_GL_ContrastSchemeEntry` — t_GL_ContrastSchemeEntry（对账方案明细表）

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSchemeID | 方案ID | int | - | ✓ |  |
| 2 | FEntrySEQ | 行号 | int | - | ✓ |  |
| 3 | FEntryID | 分录ID | int | - | ✓ |  |
| 4 | FContrastType | 对账类型 | nvarchar(4) | 4 | ✓ |  |
| 5 | FContrastItem | 对账项目 | nvarchar(50) | 50 | ✓ |  |
| 6 | FDetailItemID | 核算维度ID | int | - | ✓ |  |
| 7 | FDC | 余额方向 | smallint | - | ✓ |  |
| 8 | FMemo | 备注 | nvarchar(255) | 255 |  |  |

### 671. `t_GL_ContrastScheme_L` — t_GL_ContrastScheme_L（对账方案多语言）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | int | - | ✓ |  |
| 2 | FSchemeID | 方案ID | int | - | ✓ |  |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FName | 方案名称 | nvarchar(80) | 80 | ✓ |  |

### 672. `t_ap_matchquickparam` — t_ap_matchquickparam(快速核销参数表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | varchar(36) | 36 | ✓ |  |
| 3 | FMATCHTYPE | 核销类型 | varchar(10) | 10 | ✓ |  |
| 4 | FISOPEN | 是否打开 | varchar(10) | 10 | ✓ |  |
| 5 | FMATCHSCHEMEID | 核销方案 | varchar(30) | 30 | ✓ |  |
| 6 | FORGID | 组织ID | varchar(30) | 30 | ✓ |  |
| 7 | FSETTLEORGKEY | 结算组织KEY | varchar(30) | 30 | ✓ |  |
| 8 | FPAYORGKEY | 付款组织KEY | varchar(30) | 30 | ✓ |  |
| 9 | FCONTACTUNITKEY | 往来单位KEY | varchar(30) | 30 | ✓ |  |
| 10 | FCURRENCYKEY | 币别KEY | varchar(30) | 30 | ✓ |  |
| 11 | FCREATORID | 创建人ID | varchar(30) | 30 | ✓ |  |
| 12 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 13 | FMODIFIERID | 修改人ID | varchar(30) | 30 | ✓ |  |
| 14 | FMODIFYDATE | 修改日期 | datetime | - | ✓ |  |
| 15 | FREMARK | 备注 | varchar(250) | 250 | ✓ |  |
| 16 | FFILTERSCHEMEID1 | FFILTERSCHEMEID1 | varchar(50) | 50 | ✓ |  |
| 17 | FFILTERSCHEMEID2 | FFILTERSCHEMEID2 | varchar(50) | 50 | ✓ |  |

### 673. `t_gl_cashflowtype` — t_gl_cashflowtype(现金流量项目类别)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FITEMTYPEID | 现金流量项目类别内码 | int | - | ✓ |  |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 6 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 7 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 10 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 11 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 12 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 13 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 14 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 15 | FISSYSPRESET | 是否系统预设 | char(1) | 1 | ✓ |  |
| 16 | FMASTERID | 组织隔离字段 | int | - |  |  |
| 17 | FITEMGROUPID | 类别属性 | int | - | ✓ |  |
| 18 | FGROUPTYPEID | 项目分类 | int | - | ✓ |  |
| 19 | FCASHFLOWITEMTABLE | 现金流量项目表 | int | - |  |  |

### 674. `t_gl_cashflowtype_l` — t_gl_cashflowtype_l(现金流量项目类别多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FITEMTYPEID | 现金流量项目类别内码 | int | - | ✓ |  |
| 3 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 4 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

## 三、本模块外键清单

| 约束名 | 父表 | 父列 | 子表 | 子列 |
|---|---|---|---|---|
| Reference_67 | `T_FA_BORROWENTRY` | FENTRYID | `T_FA_BORROWENTRY_L` | FENTRYID |
| Reference_3 | `T_FA_DEVICE` | FID | `T_FA_DEVICE_L` | FID |
| FK_FA_STATUSGROUP_L | `T_FA_STATUSGROUP` | FID | `T_FA_STATUSGROUP_L` | FID |
| Reference_65 | `T_FA_DELIVERYASSET` | FENTRYID | `T_FA_DELIVERYASSET_L` | FENTRYID |
| FK_FA_DELIVERYDEVICE | `T_FA_DELIVERYASSET` | FENTRYID | `T_FA_DELIVERYDEVICE` | FENTRYID |
| FK_FA_DELIVERYDETAIL | `T_FA_DELIVERYASSET` | FENTRYID | `T_FA_DELIVERYDETAIL` | FENTRYID |
| FK_FA_DELIVERYFIN | `T_FA_DELIVERYASSET` | FENTRYID | `T_FA_DELIVERYFIN` | FENTRYID |
| FK_FA_ASSETTYPEGROUP_L | `T_FA_ASSETTYPEGROUP` | FID | `T_FA_ASSETTYPEGROUP_L` | FID |
| FL_FA_DEPRMETHODITEM_L | `T_FA_DEPRMETHODITEM` | FID | `T_FA_DEPRMETHODITEM_L` | FID |
| ALTERMODEGROUP_L | `T_FA_ALTERMODEGROUP` | FID | `T_FA_ALTERMODEGROUP_L` | FID |
| Reference_24 | `T_FA_ACCTPOLICY` | FACCTPOLICYID | `T_FA_ACCTPOLICY_L` | FACCTPOLICYID |
| Reference_23 | `T_FA_ACCTPOLICY` | FACCTPOLICYID | `T_FA_ACCTPOLICYORG` | FACCTPOLICYID |
| Reference_22 | `T_FA_ACCTPOLICY` | FACCTPOLICYID | `T_FA_ACCTPOLICYASSET` | FACCTPOLICYID |
| Reference_72 | `T_FA_DEPRADJUSTENTRY` | FENTRYID | `T_FA_DEPRADJUSTENTRY_L` | FENTRYID |
| Reference_71 | `T_FA_DEPRADJUSTENTRY` | FENTRYID | `T_FA_DEPRADJUSTDETAIL` | FENTRYID |
| Reference_3 | `T_FA_DEPRPOLICY` | FPOLICYID | `T_FA_DEPRPOLICY_L` | FPOLICYID |
| FK_FA_DISPOSALENTRY | `T_FA_DISPOSAL` | FID | `T_FA_DISPOSALENTRY` | FID |
| Reference_69 | `T_FA_BORROW` | FID | `T_FA_BORROWENTRY` | FID |
| REF_ALTERMODETYPE | `T_FA_ALTERMODEGROUP` | FID | `T_FA_ALTERMODE` | FGroup |
| FK_FA_REQUISITION_L | `T_FA_REQUISITION` | FID | `T_FA_REQUISITION_L` | FID |
| FK_FA_POSITION_L | `T_FA_POSITION` | FID | `T_FA_POSITION_L` | FID |
| FK_FA_DISPOSAL_L | `T_FA_DISPOSAL` | FID | `T_FA_DISPOSAL_L` | FID |
| FK_FA_COUNTINGREPORT_L | `T_FA_COUNTINGREPORT` | FID | `T_FA_COUNTINGREPORT_L` | FID |
| FK_FA_COUNTINGRPTENTRY | `T_FA_COUNTINGREPORT` | FID | `T_FA_COUNTINGRPTENTRY` | FID |
| FK_FA_COUNTINGRPTENTRY_L | `T_FA_COUNTINGRPTENTRY` | FEntryId | `T_FA_COUNTINGRPTENTRY_L` | FENTRYID |
| FK_FA_STATUS | `T_FA_STATUS` | FID | `T_FA_STATUS_L` | FID |
| FK_FA_ACCEPTANCE_L | `T_FA_ACCEPTANCE` | FID | `T_FA_ACCEPTANCE_L` | FID |
| FK_FA_ACCEPTASSET | `T_FA_ACCEPTANCE` | FID | `T_FA_ACCEPTASSET` | FID |
| FK_FA_ACCEPTASSET_L | `T_FA_ACCEPTASSET` | FENTRYID | `T_FA_ACCEPTASSET_L` | FENTRYID |
| FK_FA_INVENTSCHEME_L | `T_FA_INVENTSCHEME` | FID | `T_FA_INVENTSCHEME_L` | FID |
| Reference_15 | `T_FA_STATUSGROUP` | FID | `T_FA_STATUS` | FPARENTID |
| REF_ALTERMODE_L | `T_FA_ALTERMODE` | FID | `T_FA_ALTERMODE_L` | FID |
| FK_FA_DEPRMETHODENTRY | `T_FA_DEPRMETHOD` | FID | `T_FA_DEPRMETHODENTRY` | FID |
| Reference_7 | `T_FA_CARD` | FAlterID | `T_FA_MAINTAINREC` | FAlterID |
| Reference_1 | `T_FA_CARD` | FAlterID | `T_FA_CARD_L` | FAlterID |
| Reference_5 | `T_FA_CARD` | FAlterID | `T_FA_DEVICE` | FAlterID |
| Reference_8 | `T_FA_CARD` | FID | `T_FA_ALLOCATION` | FAlterID |
| REF_CARD_INVOICE | `T_FA_CARD` | FAlterID | `T_FA_INVOICE` | FAlterID |
| FK_FA_COUNTINGSHEET_L | `T_FA_COUNTINGSHEETENTRY` | FEntryId | `T_FA_COUNTINGSHEETENTRY_L` | FENTRYID |
| FK_FA_COUNTINGSHEETENTRY | `T_FA_COUNTINGSHEET` | FID | `T_FA_COUNTINGSHEETENTRY` | FID |
| FK_FA_DEPRMETHOD_L | `T_FA_DEPRMETHOD` | FID | `T_FA_DEPRMETHOD_L` | FID |
| FK_DEPRMETHODENTRY_L | `T_FA_DEPRMETHODENTRY` | FENTRYID | `T_FA_DEPRMETHODENTRY_L` | FENTRYID |
| FK_FA_DELIVERYASSET | `T_FA_DELIVERY` | FID | `T_FA_DELIVERYASSET` | FID |
| FK_FA_DELIVERY_L | `T_FA_DELIVERY` | FID | `T_FA_DELIVERY_L` | FID |
| FK_FA_REQENTRY | `T_FA_REQUISITION` | FID | `T_FA_REQUISITIONENTRY` | FID |
| FK_FA_REQENTRY_L | `T_FA_REQUISITIONENTRY` | FENTRYID | `T_FA_REQUISITIONENTRY_L` | FENTRYID |
| FK_FA_ASSETTYPE_L | `T_FA_ASSETTYPE` | FID | `T_FA_ASSETTYPE_L` | FID |
| FK_FA_ASSETTYPE | `T_FA_ASSETTYPEGROUP` | FID | `T_FA_ASSETTYPE` | FGROUP |
| Reference_1 | `T_FA_WorkLoad` | FID | `T_FA_WorkLoadEntity` | FID |
| FK_IDSENTRYDETAIL2 | `T_FA_DISPOSALENTRY` | FENTRYID | `T_FA_DISENTRY2DETAIL` | FENTRYID |
| FK_FA_DISENTRYDETAIL | `T_FA_DISPOSALENTRY` | FENTRYID | `T_FA_DISENTRYDETAIL` | FENTRYID |
| Reference_6 | `T_FA_CARD` | FAlterID | `T_FA_FINANCE` | FAlterID |
| Reference_2 | `T_FA_CARDDETAIL` | FID | `T_FA_CARDDETAIL_L` | FID |
| Reference_4 | `T_FA_CARD` | FAlterID | `T_FA_CARDDETAIL` | FAlterID |
| REF_PICKINGENTRY_PICKINGENTRY_L | `T_FA_PICKINGENTRY` | FENTRYID | `T_FA_PICKINGENTRY_L` | FENTRYID |
| REF_PICKING_PICKINGENTRY | `T_FA_PICKING` | FID | `T_FA_PICKINGENTRY` | FID |
| REF_Picking_Card | `T_FA_CARD` | FAlterID | `T_FA_PICKINGENTRY` | FASSETID |
| Reference_68 | `T_FA_BORROWENTRY` | FENTRYID | `T_FA_BORROWDETAIL` | FENTRYID |
| REF_Change_Change_L | `T_FA_CHANGE` | FID | `T_FA_CHANGE_L` | FID |
| Reference_66 | `T_FA_CHANGE` | FID | `T_FA_ChangeDevPre` | FID |
| Reference_73 | `T_FA_ChangeDevPre` | FEntryID | `T_FA_ChangeDevPre_L` | FEntryID |
| Reference_62 | `T_FA_CHANGE` | FID | `T_FA_ChangeDev` | FID |
| Reference_64 | `T_FA_ChangeDev` | FEntryID | `T_FA_ChangeDev_L` | FEntryID |
| Reference_59 | `T_FA_CHANGE` | FID | `T_FA_ChangeFin` | FID |
| Reference_61 | `T_FA_CHANGE` | FID | `T_FA_ChangeObj` | FID |
| Reference_74 | `T_FA_CHANGE` | FID | `T_FA_ChangePreAlloc` | FID |
| Reference_63 | `T_FA_CHANGE` | FID | `T_FA_ChangeAlloc` | FID |
| Reference_70 | `T_FA_DEPRADJUST` | FID | `T_FA_DEPRADJUSTENTRY` | FID |
| Reference_32 | `T_CN_INITNOTREACHENTRY` | FENTRYID | `T_CN_INITNOTREACHENTRY_L` | FENTRYID |
| Reference_17 | `T_CN_PARVALUEENTRY` | FENTRYID | `T_CN_PARVALUEENTRY_L` | FENTRYID |
| Reference_38 | `T_CN_BLENDDATA` | FID | `T_CN_BLENDDATAENTRY` | FID |
| Reference_16 | `T_CN_PARVALUE` | FID | `T_CN_PARVALUEENTRY` | FID |
| Reference_2 | `T_CN_INITNOTREACH` | FID | `T_CN_INITNOTREACHENTRY` | FID |
| Reference_65 | `T_CN_BANKSTATESOLUTION` | FID | `T_CN_BANKSTATESLTENTRY` | FID |
| Reference_66 | `T_CN_BANKSTATESOLUTION` | FID | `T_CN_BANKSTATESOLUTION_L` | FID |
| Reference_75 | `T_CN_RECPAYPURPOSE` | FID | `T_CN_RECPAYPURPOSE_L` | FID |
| Reference_36 | `T_CN_BANKACNTSTATE` | FID | `T_CN_BANKACNTSTATEENTRY` | FID |
| 内部票据账户关系 | `T_CN_INNERBillACCOUNT` | FID | `T_CN_INNERBillACCOUNT_L` | FID |
| 销户申请单关系 | `T_CN_CANCELAPPLY` | FID | `T_CN_CANCELAPPLY_L` | FID |
| 多语言关系 | `T_CN_INNERACCOUNT` | FID | `T_CN_INNERACCOUNT_L` | FID |
| 银行账户变更关系 | `T_CN_ALTERAPPLY` | FID | `T_CN_ALTERAPPLY_L` | FID |
| 开户申请单关系 | `T_CN_OPENAPPLY` | FID | `T_CN_OPENAPPLY_L` | FID |
| 多语言关系 | `T_CN_BANKACNT` | FBANKACNTID | `T_CN_BANKACNT_L` | FBANKACNTID |
| Reference_52 | `T_CN_BANKTRANSBILL` | FID | `T_CN_BANKTRANSBILLENTRY` | FID |
| Reference_113 | `T_CN_SPECIALBILLTYPE` | FID | `T_CN_SPECIALBILLTYPE_L` | FID |
| Reference_57 | `T_CN_BILLRECSETTLE` | FID | `T_CN_BILLRECSETTLEENTRY` | FID |
| Reference_60 | `T_CN_BILLPAYSETTLE` | FID | `T_CN_BILLPAYSETTLEENTRY` | FID |
| FK_BILLPAY_BILLPAYOTHER | `T_CN_BILLPAYSETTLE` | FID | `T_CN_BILLPAYOTHER` | FID |
| Reference_4 | `T_CN_BANKACNTBALINIT` | FID | `T_CN_BANKACNTBALINITENTRY` | FID |
| 收付内部账户期初表头表体对应关系 | `T_CN_INNERACTINIT` | FID | `T_CN_INNERACTINITENTRY` | FID |
| Reference_25 | `T_CN_BANKACNTBAL` | FID | `T_CN_BANKACNTBALENTRY` | FID |
| Reference_115 | `t_CN_InnerBankBal` | FID | `t_CN_InnerBankBalEntry` | FID |
| Reference_28 | `T_CN_BILLRECEIVABLE` | FID | `T_CN_BILLRECEIVABLEENDORSE` | FID |
| FK_BILLRECOTHER-REC | `T_CN_BILLRECEIVABLE` | FID | `T_CN_BILLRECOTHER` | FID |
| Reference_27 | `T_CN_BANKTRANSCFG` | FID | `T_CN_BANKTRANSCFGENTRY` | FID |
| FK_CN_PAYAPPLYENTRY_L | `T_CN_PAYAPPLYENTRY` | FENTRYID | `T_CN_PAYAPPLYENTRY_L` | FENTRYID |
| FK_CN_PAYREQENTRY | `T_CN_PAYAPPLY` | FID | `T_CN_PAYAPPLYENTRY` | FID |
| 单据转换关系 | `T_CN_PAYAPPLYENTRY` | FENTRYID | `T_CN_PAYAPPLYENTRY_LK` | fentryid |
| FK_CN_BANKTOREQENTRY | `T_CN_BANKTOACCOUNT` | FID | `T_CN_BANKTOACCOUNTENTRY` | FID |
| 多语言关系 | `T_CN_CASHACCOUNT` | FID | `T_CN_CASHACCOUNT_L` | FID |
| Reference_13 | `T_CN_CASHCHECK` | FID | `T_CN_CASHCHECKENTRY` | FID |
| Reference_7 | `T_CN_CASHACCESSBILL` | FID | `T_CN_CASHACCESSBILLENTRY` | FID |
| Reference_10 | `T_CN_BANKACNT` | FBANKACNTID | `T_CN_CASHACCESSBILLENTRY` | FBANKACNTID |
| Reference_8 | `T_CN_CASHBALINIT` | FID | `T_CN_CASHBALINITENTRY` | FID |
| FK_CN_CASHTOREQENTRY | `T_CN_BANKTOACCOUNT` | FID | `T_CN_CASHTOACCOUNTENTRY` | FID |
| FK_CN_JOURNALENTRY | `T_CN_JOURNAL` | FID | `T_CN_JOURNALENTRY` | FID |
| Reference_19 | `T_CN_CASHBALANCE` | FID | `T_CN_CASHBALANCEENTY` | FID |
| FK_CN_ACCOUNTREQENTRY | `T_CN_ENTRYACCOUNT` | FID | `T_CN_ENTRYACCOUNTENTRY` | FID |
| FK_CN_CASHTRANSBILLENTRY | `T_CN_CASHTRANSBILL` | FID | `T_CN_CASHTRANSBILLENTRY` | FID |
| Reference_116 | `T_CN_INNERACCTADJUST` | FID | `T_CN_INNERACCTADJUSTENTRY` | FID |
| 现金购汇表头表体关系 | `T_CN_CASHFEXCHANGBILL` | FID | `T_CN_CASHFEXCHANGBILLENTRY` | FID |
| Reference_46 | `T_IV_SALESIEXPTEMP` | FID | `T_IV_SALESIEXPTEMPDETAIL` | FID |
| Reference_47 | `T_IV_SALESIIMPTEMP` | FID | `T_IV_SALESIIMPTEMPDETAIL` | FID |
| Reference_51 | `T_AP_MatchScheme` | FMatchSchemeID | `T_AP_MatchScheme_L` | FMatchSchemeID |
| Reference_55 | `T_AP_MatchBill` | FID | `T_AP_MatchBill_L` | FPKID |
| Reference_53 | `T_AP_MatchBill` | FID | `T_AP_MatchBillEntry` | FId |
| Reference_56 | `T_AP_MatchScheme` | FMatchSchemeID | `T_AP_MatchSchemeEntry` | FMatchSchemeID |
| Reference_56 | `T_AP_BillingMatchScheme` | FMatchSchemeID | `T_AP_BillingMatchSchemeEntry` | FMatchSchemeID |
| Reference_56 | `T_AR_MatchScheme` | FMatchSchemeID | `T_AR_MatchSchemeEntry` | FMatchSchemeID |
| Reference_56 | `T_AR_BillingMatchScheme` | FMatchSchemeID | `T_AR_BillingMatchSchemeEntry` | FMatchSchemeID |
| Reference_50 | `T_AP_MatchConfig` | FID | `T_AP_MatchConfig_L` | FPKID |
| Reference_42 | `T_IV_SALESIEXPIMP` | FID | `T_IV_SALESIEXPIMP_L` | FID |
| Reference_41 | `T_IV_SALESIEXPIMP` | FID | `T_IV_SALESIBDMAP` | FID |
| Reference_43 | `T_IV_SALESIEXPIMP` | FID | `T_IV_SALESIFILEFIELDS` | FID |
| Reference_44 | `T_IV_SALESIEXPIMP` | FID | `T_IV_SALESIFIELDSMAP` | FID |
| Reference_101 | `T_AP_SOURCEFORMABLE` | FID | `T_AP_SOURCEFORMABLE_L` | FPKID |
| Reference_104 | `T_AR_MatchScheme` | FMatchSchemeID | `T_AR_MatchScheme_L` | FMatchSchemeID |
| Reference_105 | `T_AR_MatchScheme` | FMatchSchemeID | `t_AR_MustMatchEntry` | FMatchSchemeID |
| Reference_110 | `T_FIN_DUECALMETHOD` | FID | `T_FIN_DUECALMETHOD_L` | FPKID |
| Reference_83 | `T_AP_BillingMatchScheme` | FMatchSchemeID | `T_AP_BillingMatchScheme_L` | FMatchSchemeID |
| Reference_84 | `T_AP_BillingMatchScheme` | FMatchSchemeID | `t_AP_BillingMustMatchEntry` | FMatchSchemeID |
| Reference_85 | `T_AR_BillingMatchScheme` | FMatchSchemeID | `T_AR_BillingMatchScheme_L` | FMatchSchemeID |
| Reference_86 | `T_AR_BillingMatchScheme` | FMatchSchemeID | `t_AR_BillingMustMatchEntry` | FMatchSchemeID |
| Reference_87 | `T_AP_BusinessTYPEENUM` | FID | `T_AP_BusinessTYPEENUM_L` | FID |
| Reference_90 | `T_AP_MatchConfig` | FID | `T_AP_MatchConfigEntry` | FId |
| Reference_91 | `T_AP_MatchScheme` | FMatchSchemeID | `t_AP_MustMatchEntry` | FMatchSchemeID |
| Reference_82 | `T_AR_BusinessTYPEENUM` | FID | `T_AR_BusinessTYPEENUM_L` | FID |
| Reference_111 | `T_FIN_OTHERS` | FID | `T_FIN_OTHERS_L` | FPKID |
| Reference_92 | `T_AP_Matck` | FID | `T_AP_MatckEntry` | FID |
| Reference_103 | `T_AR_InnerRecClear` | FID | `T_AR_InnerRecClearEntry` | FENTRYID |
| Reference_89 | `T_AP_InnerpayClear` | FID | `T_AP_InnerpayClearEntry` | FID |
| Reference_100 | `T_AP_RecPayConDateSet` | FID | `T_AP_RecPayConDateSet_L` | FPKID |
| Reference_106 | `T_AR_Matck` | FID | `T_AR_MatckEntry` | FID |
| Reference_18 | `T_GL_ADJUSTPERIOD` | FADJUSTPERIODID | `T_GL_ADJUSTPERIOD_L` | FADJUSTPERIODID |
| Reference_52 | `T_GL_MULTICOLUMNLEDGER` | FLEDGERID | `T_GL_MULTICOLUMNCY` | FLEDGERID |
| Reference_76 | `T_GL_AUTOTRANSFER` | FTRANSFERID | `T_GL_AUTOTRANSFER_L` | FTRANSFERID |
| Reference_50 | `T_GL_MULTICOLUMNLEDGER` | FLEDGERID | `T_GL_MULTICOLUMN` | FLEDGERID |
| Reference_48 | `T_GL_MULTICOLUMNLEDGER` | FLEDGERID | `T_GL_MULTICOLUMNLEDGER_L` | FLEDGERID |
| Reference_49 | `T_GL_MULTICOLUMN` | FMULTICOLUMND | `T_GL_MULTICOLUMN_L` | FMULTICOLUMND |
| Reference_54 | `T_GL_VOUCHERSUMMARY` | FVoucherID | `T_GL_VOUCHERSUMMARYENTRY` | FVoucherID |
| Reference_88 | `T_AP_FieldConfig` | FID | `T_AP_FieldConfig_L` | FID |
| Reference_93 | `T_AP_OTHERPAYABLE` | FID | `T_AP_OTHERPAYABLEENTRY` | FID |
| Reference_97 | `T_AR_OtherRecAble` | FID | `T_AR_OtherRecAbleENTRY` | FID |
| Reference_22 | `T_AP_PAYABLE` | FID | `T_AP_PAYABLEFIN` | FID |
| Reference_21 | `T_AP_PAYABLE` | FID | `T_AP_PAYABLESUPPLIER` | FID |
| Reference_29 | `t_AR_receivable` | FID | `t_AR_receivableCustomer` | FID |
| Reference_30 | `t_AR_receivable` | FID | `t_AR_receivableFIN` | FID |
| Reference_33 | `t_AR_receivable` | FID | `t_AR_receivablePlan` | FID |
| Reference_1 | `T_GL_VOUCHER` | FVoucherID | `T_GL_VOUCHERENTRY` | FVoucherID |
| Reference_99 | `T_AP_PAYMatchLogENTRY` | FENTRYID | `T_AP_PAYMatchLogENTRY_T` | FENTRYID |
| Reference_58 | `T_AR_RECMacthLog` | FID | `T_AR_RECMacthLogENTRY` | FID |
| Reference_98 | `T_AP_PAYMatchLog` | FID | `T_AP_PAYMatchLogENTRY` | FSRCBILLID |
| 多语言关系 | `T_IV_SALESICENTRY` | FENTRYID | `T_IV_SALESICENTRY_L` | FENTRYID |
| 多语言关系 | `T_IV_PURCHASEICENTRY` | FENTRYID | `T_IV_PURCHASEICENTRY_L` | FENTRYID |
| 单据转换关系 | `T_IV_PURCHASEICENTRY` | FENTRYID | `T_IV_PURCHASEICENTRY_LK` | Fentryid |
| Reference_14 | `T_IV_SALESIC` | FID | `T_IV_SALESICENTRY` | FID |
| Reference_14 | `T_IV_PURCHASEIC` | FID | `T_IV_PURCHASEICENTRY` | FID |
| Reference_79 | `T_GL_VoucherModel` | FID | `t_GL_VoucherModelEntry` | FID |
| Reference_39 | `T_IV_PUREXPINV` | FID | `T_IV_PUREXPINVENTRY` | FID |
| 单据转换关系 | `T_IV_PUREXPINVENTRY` | FENTRYID | `T_IV_PUREXPINVENTRY_LK` | Fentryid |
| Reference_114 | `T_IV_SALESICENTRY` | FENTRYID | `T_IV_SALESICENTRY_O` | FENTRYID |
| Reference_112 | `T_IV_PURCHASEICENTRY` | FENTRYID | `T_IV_PURCHASEICENTRY_O` | FENTRYID |
| Reference_26 | `T_AP_PAYABLE` | FID | `T_AP_PAYABLEPLAN` | FID |
| Reference_78 | `T_GL_AUTOTRANSFERENTRY` | FTRANSFERENTRYID | `T_GL_AUTOTRANSFERENTRYITEM` | FTRANSFERENTRYID |
| Reference_77 | `T_GL_AUTOTRANSFER` | FTRANSFERID | `T_GL_AUTOTRANSFERENTRY` | FTRANSFERID |
| Reference_45 | `T_AP_PAYABLEENTRY` | FENTRYID | `T_AP_PAYABLETAX` | FEntryID |
| Reference_94 | `T_AP_PAYABLEENTRY` | FENTRYID | `T_AP_PAYABLEENTRY_L` | FENTRYID |
| Reference_109 | `t_AR_receivableEntry` | FENTRYID | `T_AR_ReceivABLETAX` | FEntryID |
| Reference_108 | `t_AR_receivableEntry` | FENTRYID | `t_AR_receivableEntry_L` | FENTRYID |
| Reference_23 | `T_AP_PAYABLE` | FID | `T_AP_PAYABLEENTRY` | FID |
| Reference_31 | `t_AR_receivable` | FID | `t_AR_receivableEntry` | FID |
| Reference_95 | `T_AP_PAYABLEENTRY` | FENTRYID | `T_AP_PAYABLEEntry_O` | FENTRYID |
| Reference_107 | `t_AR_receivableEntry` | FENTRYID | `t_AR_receivableEntry_O` | FENTRYID |
| Reference_35 | `T_AR_REFUNDBILL` | FID | `T_AR_REFUNDBILLSRCENTRY` | FID |
| Reference_21 | `T_AP_REFUNDBILL` | FID | `T_AP_REFUNDBILLSRCENTRY` | FID |
| FK_AP_PAY_REFERENCE_AP_PAY | `T_AP_PAYBILL` | FID | `T_AP_PAYBILLSRCENTRY` | FID |
| FK_AR_REC_REFERENCE_AR_REC | `T_AR_RECEIVEBILL` | FID | `T_AR_RECEIVEBILLSRCENTRY` | FID |
| Reference_20 | `T_AP_REFUNDBILL` | FID | `T_AP_REFUNDBILLENTRY` | FID |
| Reference_47 | `T_AR_RECEIVEBILLENTRY` | FENTRYID | `T_AR_ASSSALESORDER` | ? |
| Reference_34 | `T_AR_REFUNDBILL` | FID | `T_AR_REFUNDBILLENTRY` | FID |
| Reference_46 | `T_AP_PAYBILLENTRY` | FENTRYID | `T_AP_ASSPURCHASEORDER` | ? |
| FK_AP_PAY_REFERENCE_AP_PAY | `T_AP_PAYBILL` | FID | `T_AP_PAYBILLENTRY` | FID |
| FK_AR_REC_REFERENCE_AR_REC | `T_AR_RECEIVEBILL` | FID | `T_AR_RECEIVEBILLENTRY` | FID |
| Reference_81 | `T_AP_BillingMatchLogEntry` | FENTRYID | `T_AP_BillingMatchLogEntry_T` | FENTRYID |
| Reference_102 | `T_AR_BillingMatchLog` | FID | `T_AR_BillingMatchLogENTRY` | FSRCBILLID |
| Reference_80 | `T_AP_BillingMatchLog` | FID | `T_AP_BillingMatchLogEntry` | FSRCBILLID |
| Reference_96 | `T_AP_PAYABLEENTRY` | FENTRYID | `T_AP_PAYABLE_LK` | Fentryid |
