# 分类 08：TM_FIN财务

> 表数 **234** ｜ 字段总数 **3165** ｜ 本模块外键 **0** ｜ 索引：`00-总览与索引.md`
> 定位：财务临时/中间表（TM_ 前缀＝计算/同步中间层，无外键）

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `TM_AP_DetailPayPurpose` | TM_AP_DetailPayPurpose（应付报表付款用途表） | 24 | 0 | 0 | 0 |
| 2 | `TM_AP_DetailReport` | TM_AP_DetailReport（应付报表临时表） | 24 | 0 | 0 | 0 |
| 3 | `TM_AP_INSTANCEAMOUNT` | TM_AP_INSTANCEAMOUNT(核销，单据转换携带量) | 2 | 0 | 0 | 0 |
| 4 | `TM_AP_INSTANCEENTRY` | TM_AP_INSTANCEENTRY(核销，单据转换流程数据明细) | 6 | 0 | 0 | 0 |
| 5 | `TM_AP_INSTANCEMASTER` | TM_AP_INSTANCEMASTER(核销，单据转换数据masterID表) | 1 | 0 | 0 | 0 |
| 6 | `TM_AP_INSTANCEOBJS` | TM_AP_INSTANCEOBJS(核销，单据转换流程关联数据明细表) | 11 | 0 | 0 | 0 |
| 7 | `TM_AP_LeftAmount` | TM_AP_LeftAmount（应付报表余额表） | 24 | 0 | 0 | 0 |
| 8 | `TM_AP_MATCHFORMIDID` | TM_AP_MATCHFORMIDID（核销：单据信息的临时表） | 2 | 0 | 0 | 0 |
| 9 | `TM_AP_MATCHJOINSALORDER` | TM_AP_MATCHJOINSALORDER（核销：明细数据与订单的对应关系的临时表） | 3 | 0 | 0 | 0 |
| 10 | `TM_AP_MATCHPAYRECBILLID` | TM_AP_MATCHPAYRECBILLID（核销：收付款单内码的临时表） | 2 | 0 | 0 | 0 |
| 11 | `TM_AP_MATCHSOURCETARGET` | TM_AP_MATCHSOURCETARGET（核销：原单目标单的匹配关系的临时表） | 7 | 0 | 0 | 0 |
| 12 | `TM_AP_MATCHTARGETFORM` | TM_AP_MATCHTARGETFORM（核销：核销单据标识分录内码信息的临时表） | 4 | 0 | 0 | 0 |
| 13 | `TM_AP_MATUREDDEBIT` | TM_AP_MATUREDDEBIT（应付到期债务表临时表） | 26 | 0 | 0 | 0 |
| 14 | `TM_AP_MatchOutInBill` | TM_AP_MatchOutInBill (核销转出转入单据临时表) | 4 | 0 | 0 | 0 |
| 15 | `TM_AP_OPENDETAILRPT_DTL` | TM_AP_OPENDETAILRPT_DTL（应收应付单开票明细表临时表） | 48 | 0 | 0 | 0 |
| 16 | `TM_AP_OPENDETAILRPT_SUM` | TM_AP_OPENDETAILRPT_SUM（应收应付单开票明细表临时表汇总） | 47 | 0 | 0 | 0 |
| 17 | `TM_AP_ORGSTARTENDDATE` | TM_AP_ORGSTARTENDDATE（应收应付结账开始结束日期） | 3 | 0 | 0 | 0 |
| 18 | `TM_AP_PURCHASEAMOUNT` | TM_AP_PURCHASEAMOUNT（结账更新结算组织应付余额表） | 19 | 0 | 0 | 0 |
| 19 | `TM_AP_PayableMatchPayRec` | TM_AP_PayableMatchPayRec（应付单核销预收预付表） | 1 | 0 | 0 | 0 |
| 20 | `TM_AP_PayablePurHook` | TM_AP_PayablePurHook（应付钩稽表） | 11 | 0 | 0 | 0 |
| 21 | `TM_AP_PayableUnPurHook` | TM_AP_PayableUnPurHook（应付反钩稽表） | 8 | 0 | 0 | 0 |
| 22 | `TM_AP_RecentContract` | TM_AP_RecentContract（应付报表近期合同表） | 24 | 0 | 0 | 0 |
| 23 | `TM_AP_STEMPHAVEBUSORG` | TM_AP_STEMPHAVEBUSORG(应收应付启用中，记录有业务发生的组织) | 1 | 0 | 0 | 0 |
| 24 | `TM_AP_TEMPORGINFO` | TM_AP_TEMPORGINFO(应收应付启用组织信息临时表) | 6 | 0 | 0 | 0 |
| 25 | `TM_AP_TraceReport` | TM_AP_TraceReport(应付单跟踪表) | 49 | 0 | 0 | 0 |
| 26 | `TM_AP_TraceReportIvMatch` | TM_AP_TraceReportIvMatch(应付跟踪表中用到的存放发票关系数据表) | 8 | 0 | 0 | 0 |
| 27 | `TM_AP_TraceReportPaMatch` | TM_AP_TraceReportPaMatch(应付跟踪表中用到的存放付款关系数据表) | 17 | 0 | 0 | 0 |
| 28 | `TM_AP_WRITEOFFBATCH` | TM_AP_WRITEOFFBATCH(批量转销临时表) | 7 | 0 | 0 | 0 |
| 29 | `TM_AR_ARCloudBillAmt` | TM_AR_ARCloudBillAmt(财务云应收应付数据表) | 16 | 0 | 0 | 0 |
| 30 | `TM_AR_DETAILRPT_DTL` | TM_AR_DETAILRPT_DTL（应收、应付明细表明细数据临时表） | 51 | 0 | 0 | 0 |
| 31 | `TM_AR_DETAILRPT_SUM` | TM_AR_DETAILRPT_SUM（应收、应付明细表汇总数据临时表） | 65 | 0 | 0 | 0 |
| 32 | `TM_AR_MATUREDDEBIT` | TM_AR_MATUREDDEBIT（应收到期债权表临时表） | 27 | 0 | 0 | 0 |
| 33 | `TM_AR_ORGENDDATE` | TM_AR_ORGENDDATE（结算组织最后结账日期） | 3 | 0 | 0 | 0 |
| 34 | `TM_AR_QutyCallBill` | TM_AR_QutyCallBill（应收应付调用核销信息表） | 2 | 0 | 0 | 0 |
| 35 | `TM_AR_RecPayableMatchLink` | TM_AR_RecPayableMatchLink（应收应付订单核销关系表） | 3 | 0 | 0 | 0 |
| 36 | `TM_AR_ReceivableMatchPayRec` | TM_AR_ReceivableMatchPayRec（应收单核销预收预付表） | 1 | 0 | 0 | 0 |
| 37 | `TM_AR_SALEAMOUNT` | TM_AR_SALEAMOUNT（结账更新应收余额表） | 19 | 0 | 0 | 0 |
| 38 | `TM_AR_TraceReport` | TM_AR_TraceReport(应收单跟踪表) | 45 | 0 | 0 | 0 |
| 39 | `TM_AR_TraceReportIvMatch` | TM_AR_TraceReportIvMatch(应收跟踪表中用到的存放发票关系数据表) | 6 | 0 | 0 | 0 |
| 40 | `TM_AR_TraceReportOutStock` | TM_AR_TraceReportOutStock(应收单跟踪表应收单-出库单用) | 45 | 0 | 0 | 0 |
| 41 | `TM_AR_TraceReportReMatch` | TM_AR_TraceReportReMatch(应收跟踪表中用到的存放付款关系数据表) | 17 | 0 | 0 | 0 |
| 42 | `TM_CN_AmountForCloseUnClose` | TM_CN_AmountForCloseUnClose（结账反结账的余额临时表） | 16 | 0 | 0 | 0 |
| 43 | `TM_CN_BANKCASHFLOW` | TM_CN_BANKCASHFLOW（网银流水） | 14 | 0 | 0 | 0 |
| 44 | `TM_CN_BILLRECEXCREPORT` | TM_CN_BILLRECEXCREPORT（应收票据执行明细） | 22 | 0 | 0 | 0 |
| 45 | `TM_CN_BILLRECREPORT` | TM_CN_BILLRECREPORT（应收票据使用流水） | 9 | 0 | 0 | 0 |
| 46 | `TM_CN_BankAcntCheck` | TM_CN_BankAcntCheck（银行对账单数据临时表） | 13 | 0 | 0 | 0 |
| 47 | `TM_CN_BankBalance` | TM_CN_BankBalance（企业银行存款数据临时表） | 13 | 0 | 0 | 0 |
| 48 | `TM_CN_BankTransBillData` | TM_CN_BankTransBillData（银行流水账临时表） | 43 | 0 | 0 | 0 |
| 49 | `TM_CN_DailyReportBase` | TM_CN_DailyReportBase（日记报表类临时表） | 29 | 0 | 0 | 0 |
| 50 | `TM_CN_DetailReportBase` | TM_CN_DetailReportBase（明细报表类临时表） | 36 | 0 | 0 | 0 |
| 51 | `TM_CN_DetailSeqReportBase` | TM_CN_DetailSeqReportBase（明细序列报表类临时表） | 36 | 0 | 0 | 0 |
| 52 | `TM_CN_EndInnerBank` | TM_CN_EndInnerBank（出纳内部账户余额临时表） | 16 | 0 | 0 | 0 |
| 53 | `TM_CN_EntBankSum` | TM_CN_EntBankSum（汇总数据临时表） | 24 | 0 | 0 | 0 |
| 54 | `TM_CN_FinalReconReport` | TM_CN_FinalReconReport（出纳对账报表临时表） | 22 | 0 | 0 | 0 |
| 55 | `TM_CN_InnerAccountEndAmount` | TM_CN_InnerAccountEndAmount（内部账户余额临时表） | 9 | 0 | 0 | 0 |
| 56 | `TM_CN_InnerBalForPayOrg` | TM_CN_InnerBalForPayOrg（收付组织内部账户余额表） | 13 | 0 | 0 | 0 |
| 57 | `TM_CN_OrgForInitOrClose` | TM_CN_OrgForInitOrClose（初始化及结账反结账组织临时表） | 2 | 0 | 0 | 0 |
| 58 | `TM_CN_ReBillBalAmt` | TM_CN_ReBillBalAmt (应收票据余额表期初数据暂存临时表) | 7 | 0 | 0 | 0 |
| 59 | `TM_CN_ReBillRpt` | TM_CN_ReBillRpt （期初票据余额表明细数据） | 18 | 0 | 0 | 0 |
| 60 | `TM_CN_ReBillRpt_SUM` | TM_CN_ReBillRpt_SUM （应收票据余额表 汇总展示数据） | 17 | 0 | 0 | 0 |
| 61 | `TM_CN_ReBillSettleState` | TM_CN_ReBillSettleState(应收票据滤时间前结算状态临时表) | 5 | 0 | 0 | 0 |
| 62 | `TM_CR_AdjustEntryData` | TM_CR_AdjustEntryData | 19 | 0 | 0 | 0 |
| 63 | `TM_CR_CheckElimTemplate` | TM_CR_CheckElimTemplate(抵消分录模板) | 3 | 0 | 0 | 0 |
| 64 | `TM_CR_CompanyRelation` | TM_CR_CompanyRelation(往来抵消关联公司) | 7 | 0 | 0 | 0 |
| 65 | `TM_CR_CompanyRelationCheck` | TM_CR_CompanyRelationCheck(所选往来抵消关联公司) | 5 | 0 | 0 | 0 |
| 66 | `TM_CR_EliminationEntry` | TM_CR_EliminationEntry(抵消数据子表) | 8 | 0 | 0 | 0 |
| 67 | `TM_CR_EliminationMain` | TM_CR_EliminationMain(抵消数据主表) | 10 | 0 | 0 | 0 |
| 68 | `TM_CR_ReportItemData` | TM_CR_ReportItemData(报表项目数据) | 27 | 0 | 0 | 0 |
| 69 | `TM_CR_RptItem` | TM_CR_RptItem(报表项目数据) | 3 | 0 | 0 | 0 |
| 70 | `TM_CR_RptItemData` | TM_CR_RptItemData(报表项目数据) | 27 | 0 | 0 | 0 |
| 71 | `TM_CR_RptItemInfo` | TM_CR_RptItemInfo(报表项目信息表) | 5 | 0 | 0 | 0 |
| 72 | `TM_CR_ShareRptItem` | TM_CR_ShareRptItem(共享报表项目数据) | 4 | 0 | 0 | 0 |
| 73 | `TM_CR_SubRptItemAdjust` | TM_CR_SubRptItemAdjust(项目取数公式子项目调整分录临时表) | 7 | 0 | 0 | 0 |
| 74 | `TM_CR_SubRptItemElim` | TM_CR_SubRptItemElim(项目取数公式子项目抵消分录临时表) | 7 | 0 | 0 | 0 |
| 75 | `TM_CR_TraceRptItem` | TM_CR_TraceRptItem(报表项目数据跟踪表) | 5 | 0 | 0 | 0 |
| 76 | `TM_ER_ExpenseReq` | TM_ER_ExpenseReq(费用申请临时表) | 18 | 0 | 0 | 0 |
| 77 | `TM_ER_ExpenseReqFilter` | TM_ER_ExpenseReqFilter(费用申请过滤临时表) | 18 | 0 | 0 | 0 |
| 78 | `TM_ER_ExpenseRequest` | TM_ER_ExpenseRequest(费用申请临时表) | 20 | 0 | 0 | 0 |
| 79 | `TM_ER_ExpenseRequestFilter` | TM_ER_ExpenseRequestFilter(费用申请过滤临时表) | 20 | 0 | 0 | 0 |
| 80 | `TM_ER_ExpenseSummary` | TM_ER_ExpenseSummary(费用汇总表临时表) | 16 | 0 | 0 | 0 |
| 81 | `TM_ER_HaveBusOrgs` | TM_ER_HaveBusOrgs(有业务发生的组织临时表) | 1 | 0 | 0 | 0 |
| 82 | `TM_ER_OrgInfo` | TM_ER_OrgInfo(组织信息临时表) | 7 | 0 | 0 | 0 |
| 83 | `TM_ER_OrgStartDate` | TM_ER_OrgStartDate(组织启用日期设置临时表) | 6 | 0 | 0 | 0 |
| 84 | `TM_ER_OtherPayable` | TM_ER_OtherPayable(费用报销单和其他应付单表体信息临时表) | 15 | 0 | 0 | 0 |
| 85 | `TM_ER_TraceExpRequest` | TM_ER_TraceExpRequest(借款跟踪临时表) | 12 | 0 | 0 | 0 |
| 86 | `TM_ER_TraceReimb` | TM_ER_TraceReimb(费用报销跟踪临时表) | 13 | 0 | 0 | 0 |
| 87 | `TM_FIN_ACCTORGID` | TM_FIN_ACCTORGID | 1 | 0 | 0 | 0 |
| 88 | `TM_FIN_AccountSystem` | TM_FIN_AccountSystem（公共类：获取包含业务组织的所有体系，核算组织） | 2 | 0 | 0 | 0 |
| 89 | `TM_FIN_AcctPolicy` | TM_FIN_AcctPolicy（公共类会计政策） | 3 | 0 | 0 | 0 |
| 90 | `TM_FIN_AdjustBill` | TM_FIN_AdjustBill | 6 | 0 | 0 | 0 |
| 91 | `TM_FIN_TblBalance` | TM_FIN_TblBalance | 22 | 0 | 0 | 0 |
| 92 | `TM_FIN_TblBalanceProfit` | TM_FIN_TblBalanceProfit | 14 | 0 | 0 | 0 |
| 93 | `TM_FIN_TblVchEntry` | TM_FIN_TblVchEntry | 22 | 0 | 0 | 0 |
| 94 | `TM_GL_ACCOUNTINFOMATION` | TM_GL_ACCOUNTINFOMATION(科目信息临时表) | 15 | 0 | 0 | 0 |
| 95 | `TM_GL_ACCOUNTOFFOREIGNCY` | TM_GL_ACCOUNTOFFOREIGNCY(外币核算科目信息临时表) | 3 | 0 | 0 | 0 |
| 96 | `TM_GL_ACCOUTINITIALDATA` | TM_GL_ACCOUTINITIALDATA(科目初始数据临时表) | 25 | 0 | 0 | 0 |
| 97 | `TM_GL_ACCTBEGINTRASACTOIN` | TM_GL_ACCTBEGINTRASACTOIN(凭证保存：开始事务) | 11 | 0 | 0 | 0 |
| 98 | `TM_GL_ACCTENDTRASACTOIN` | TM_GL_ACCTENDTRASACTOIN(凭证保存：结束事务) | 11 | 0 | 0 | 0 |
| 99 | `TM_GL_AMOUNT` | TM_GL_AMOUNT(借贷方金额) | 14 | 0 | 0 | 0 |
| 100 | `TM_GL_AccountBalance` | TM_GL_AccountBalance（科目余额临时表） | 39 | 0 | 0 | 0 |
| 101 | `TM_GL_AccountBalanceData` | TM_GL_AccountBalanceData（存放科目余额表临时数据） | 39 | 0 | 0 | 0 |
| 102 | `TM_GL_AccountDataForPag` | TM_GL_AccountDataForPag(科目数据分页临时表) | 12 | 0 | 0 | 0 |
| 103 | `TM_GL_AccountItemBalance` | TM_GL_AccountItemBalance（存放核算维度余额临时表） | 44 | 0 | 0 | 0 |
| 104 | `TM_GL_AccountItemUsedFlex` | TM_GL_AccountItemUsedFlex（科目余额表中存放使用到的核算维度信息） | 9 | 0 | 0 | 0 |
| 105 | `TM_GL_AcctDataForPag` | TM_GL_AcctDataForPag(科目数据分页临时表) | 10 | 0 | 0 | 0 |
| 106 | `TM_GL_AcctDataForPaging` | TM_GL_AcctDataForPaging(科目数据分页临时表) | 11 | 0 | 0 | 0 |
| 107 | `TM_GL_AcctVchBalance` | TM_GL_AcctVchBalance(科目余额临时表) | 14 | 0 | 0 | 0 |
| 108 | `TM_GL_BALANCE` | TM_GL_BALANCE（科目余额临时表） | 19 | 0 | 0 | 0 |
| 109 | `TM_GL_BALANCEINITIAL` | TM_GL_BALANCEINITIAL(科目余额初始化临时表) | 27 | 0 | 0 | 0 |
| 110 | `TM_GL_BILLDATAINFOR` | TM_GL_BILLDATAINFOR(存放业务单据id) | 5 | 0 | 0 | 0 |
| 111 | `TM_GL_BROKENVCHNO` | TM_GL_BROKENVCHNO(断号凭证) | 4 | 0 | 0 | 0 |
| 112 | `TM_GL_BalanceFor` | TM_GL_BalanceFor(余额数据临时表) | 4 | 0 | 0 | 0 |
| 113 | `TM_GL_BalanceFromVchentry` | TM_GL_BalanceFromVchentry（核算维度明细账存放日期范围的发生额临时表） | 13 | 0 | 0 | 0 |
| 114 | `TM_GL_BalanceProfit` | TM_GL_BalanceProfit（损益临时表） | 11 | 0 | 0 | 0 |
| 115 | `TM_GL_BasicDetailID` | TM_GL_BasicDetailID(核算维度对应基础资料ID) | 13 | 0 | 0 | 0 |
| 116 | `TM_GL_BillDataID` | TM_GL_BillDataID(业务单据ID临时表) | 3 | 0 | 0 | 0 |
| 117 | `TM_GL_BizVchToGLVch` | TM_GL_BizVchToGLVch(业务凭证关联总账凭证临时表) | 2 | 0 | 0 | 0 |
| 118 | `TM_GL_BookAcctBalance` | TM_GL_BookAcctBalance(账簿科目余额临时表) | 11 | 0 | 0 | 0 |
| 119 | `TM_GL_BrokenVchGroupNo` | TM_GL_BrokenVchGroupNo（断号凭证表） | 5 | 0 | 0 | 0 |
| 120 | `TM_GL_CASHFLOWALLOCATE` | TM_GL_CASHFLOWALLOCATE(现金流量分配临时表) | 8 | 0 | 0 | 0 |
| 121 | `TM_GL_CASHFLOWBALDATA` | TM_GL_CASHFLOWBALDATA(指定范围现金流量数据临时表) | 18 | 0 | 0 | 0 |
| 122 | `TM_GL_CASHFLOWBALDETAILDATA` | TM_GL_CASHFLOWBALDETAILDATA(指定范围现金流量明细数据临时表) | 12 | 0 | 0 | 0 |
| 123 | `TM_GL_CASHFLOWCHECKSUBITEM` | TM_GL_CASHFLOWCHECKSUBITEM(现金流量分配检查附表项目) | 10 | 0 | 0 | 0 |
| 124 | `TM_GL_CashflowInitBalance` | TM_GL_CashflowInitBalance（存放现金流量项目初始余额数据临时表） | 12 | 0 | 0 | 0 |
| 125 | `TM_GL_CashierRecheckVoucher` | TM_GL_CashierRecheckVoucher（出纳复核凭证临时表） | 20 | 0 | 0 | 0 |
| 126 | `TM_GL_CheckingAccountDATA` | TM_GL_CheckingAccountDATA（对账中用来存放最终显示的数据） | 13 | 0 | 0 | 0 |
| 127 | `TM_GL_CheckingAccountGL` | TM_GL_CheckingAccountGL（对账中用来存放总账的数据） | 7 | 0 | 0 | 0 |
| 128 | `TM_GL_ClosingAccountReport` | TM_GL_ClosingAccountReport(期末结账报告临时表) | 8 | 0 | 0 | 0 |
| 129 | `TM_GL_DetailID` | TM_GL_DetailID（存放核算维度ID临时表） | 1 | 0 | 0 | 0 |
| 130 | `TM_GL_DimensionID` | TM_GL_DimensionID(维度ID临时表) | 1 | 0 | 0 | 0 |
| 131 | `TM_GL_DimensionIDs` | TM_GL_DimensionIDs(维度ID临时表) | 13 | 0 | 0 | 0 |
| 132 | `TM_GL_DumplicateSideAccount` | TM_GL_DumplicateSideAccount（相同的对方科目金额） | 6 | 0 | 0 | 0 |
| 133 | `TM_GL_EXPLANVOUCHERENTRY` | TM_GL_EXPLANVOUCHERENTRY(明细账表摘要继承上条分录-凭证分录) | 21 | 0 | 0 | 0 |
| 134 | `TM_GL_FLEXITEMDETAIL` | TM_GL_FLEXITEMDETAIL(报表核算维度临时表) | 2 | 0 | 0 | 0 |
| 135 | `TM_GL_ForeignCurrencyID` | TM_GL_ForeignCurrencyID（获取当期余额表中存在的外币临时表） | 2 | 0 | 0 | 0 |
| 136 | `TM_GL_GeneralLedger` | TM_GL_GeneralLedger(总分类账临时表) | 20 | 0 | 0 | 0 |
| 137 | `TM_GL_GetVoucherReport` | TM_GL_GetVoucherReport（获取凭证报告临时表） | 10 | 0 | 0 | 0 |
| 138 | `TM_GL_GroupAmountByAcctCy` | TM_GL_GroupAmountByAcctCy(同币别同科目的凭证分录行) | 6 | 0 | 0 | 0 |
| 139 | `TM_GL_IniAccBalance` | TM_GL_IniAccBalance(总账初始化余额临时表) | 34 | 0 | 0 | 0 |
| 140 | `TM_GL_IniAccBalance_Ret` | TM_GL_IniAccBalance_Ret（科目初始化引入中间临时表） | 34 | 0 | 0 | 0 |
| 141 | `TM_GL_IniteAccountImport` | TM_GL_IniteAccountImport（初始化科目数据导入临时表） | 23 | 0 | 0 | 0 |
| 142 | `TM_GL_IniteBalanceProfit` | TM_GL_IniteBalanceProfit（初始化科目数据损益临时表） | 23 | 0 | 0 | 0 |
| 143 | `TM_GL_InvalidVoucherIds` | TM_GL_InvalidVoucherIds （存放无效凭证ID临时表） | 1 | 0 | 0 | 0 |
| 144 | `TM_GL_MaxAmount` | TM_GL_MaxAmount(金额最大分录行数据) | 12 | 0 | 0 | 0 |
| 145 | `TM_GL_MultiColumnLedger` | TM_GL_MultiColumnLedger（多栏账临时表） | 7 | 0 | 0 | 0 |
| 146 | `TM_GL_MultiExpVoucherEntry` | TM_GL_MultiExpVoucherEntry（查找范围内的有摘要的凭证分录临时表） | 23 | 0 | 0 | 0 |
| 147 | `TM_GL_MultiGetYearPeriod` | TM_GL_MultiGetYearPeriod（多栏账存储各个科目对应的余额表表数据） | 18 | 0 | 0 | 0 |
| 148 | `TM_GL_MultiVoucherEntry` | TM_GL_MultiVoucherEntry（查找范围内的凭证分录临时表） | 23 | 0 | 0 | 0 |
| 149 | `TM_GL_NoVoucherGroupNOArrange` | TM_GL_NoVoucherGroupNOArrange（凭证整理中存放未过账凭证GROUPNO） | 2 | 0 | 0 | 0 |
| 150 | `TM_GL_NoVoucherGroupNOFina` | TM_GL_NoVoucherGroupNOFina（凭证整理中存放最终未过账凭证GROUPNO） | 3 | 0 | 0 | 0 |
| 151 | `TM_GL_ORDERVCHGROUPNO` | TM_GL_ORDERVCHGROUPNO（根据凭证号排序的指定范围内的凭证） | 5 | 0 | 0 | 0 |
| 152 | `TM_GL_OrderVoucherData` | TM_GL_OrderVoucherData(凭证数据排序临时表) | 12 | 0 | 0 | 0 |
| 153 | `TM_GL_OtherSideEntryInfor` | TM_GL_OtherSideEntryInfor(对方分录信息) | 13 | 0 | 0 | 0 |
| 154 | `TM_GL_OtherSideInfor` | TM_GL_OtherSideInfor(对方信息) | 11 | 0 | 0 | 0 |
| 155 | `TM_GL_PostBalanceItem` | TM_GL_PostBalanceItem(已过账余额表核算维度) | 19 | 0 | 0 | 0 |
| 156 | `TM_GL_RebuildVch` | TM_GL_RebuildVch(重新生成凭证单据列表) | 11 | 0 | 0 | 0 |
| 157 | `TM_GL_SaveAcctProfitSetting` | TM_GL_SaveAcctProfitSetting（保存损益科目设置临时表） | 2 | 0 | 0 | 0 |
| 158 | `TM_GL_SaveBalanceProfit` | TM_GL_SaveBalanceProfit（保存结转损益用的临时表） | 27 | 0 | 0 | 0 |
| 159 | `TM_GL_SaveTempVchEntry` | TM_GL_SaveTempVchEntry（保存凭证分录） | 10 | 0 | 0 | 0 |
| 160 | `TM_GL_SeqList` | TM_GL_SeqList（序号不连续自增列） | 4 | 0 | 0 | 0 |
| 161 | `TM_GL_StartOrEndDateBalance` | TM_GL_StartOrEndDateBalance(按日期查询明细分类账) | 20 | 0 | 0 | 0 |
| 162 | `TM_GL_SubVoucherGroupNo` | TM_GL_SubVoucherGroupNo（过账存放指定范围内的凭证子临时表） | 5 | 0 | 0 | 0 |
| 163 | `TM_GL_SubledgeDealEndBalance` | TM_GL_SubledgeDealEndBalance（核算维度明细账处理余额字段） | 7 | 0 | 0 | 0 |
| 164 | `TM_GL_SubledgerForAcctItems` | TM_GL_SubledgerForAcctItems（核算维度明细账存放临时数据） | 34 | 0 | 0 | 0 |
| 165 | `TM_GL_SumPrintVoucherEntry` | TM_GL_SumPrintVoucherEntry（汇总打印-汇总凭证分录） | 14 | 0 | 0 | 0 |
| 166 | `TM_GL_SumVoucherData` | TM_GL_SumVoucherData(凭证数据汇总临时表) | 8 | 0 | 0 | 0 |
| 167 | `TM_GL_TempTableResult` | TM_GL_TempTableResult（拆分对方科目并指定现金流量） | 16 | 0 | 0 | 0 |
| 168 | `TM_GL_TempTblSideInfor` | TM_GL_TempTblSideInfor(本方信息) | 11 | 0 | 0 | 0 |
| 169 | `TM_GL_TransTempTable` | TM_GL_TransTempTable(调拨单是否是跨核算组织交易) | 2 | 0 | 0 | 0 |
| 170 | `TM_GL_TrialBalance` | TM_GL_TrialBalance(试算平衡临时表) | 17 | 0 | 0 | 0 |
| 171 | `TM_GL_UPDATEVOUCHERGROUPNO` | TM_GL_UPDATEVOUCHERGROUPNO(业务单据生成总账凭证更新凭证字临时表) | 3 | 0 | 0 | 0 |
| 172 | `TM_GL_VIRTUALPOSTBALANCE` | TM_GL_VIRTUALPOSTBALANCE(虚拟过账凭证科目余额临时表) | 19 | 0 | 0 | 0 |
| 173 | `TM_GL_VOUCHERBALANCE` | TM_GL_VOUCHERBALANCE(凭证科目余额临时表) | 22 | 0 | 0 | 0 |
| 174 | `TM_GL_VOUCHERBUILDENTRYSEQ` | TM_GL_VOUCHERBUILDENTRYSEQ(凭证生成报告分录序号临时表) | 7 | 0 | 0 | 0 |
| 175 | `TM_GL_VOUCHERBUILDREPORTENTRY` | TM_GL_VOUCHERBUILDREPORTENTRY(凭证生成报告分录临时表) | 6 | 0 | 0 | 0 |
| 176 | `TM_GL_VOUCHERENTRYTABLE` | TM_GL_VOUCHERENTRYTABLE(业务单据生成总账凭证分录临时表) | 19 | 0 | 0 | 0 |
| 177 | `TM_GL_VOUCHERGROUPNOIMPORT` | TM_GL_VOUCHERGROUPNOIMPORT(凭证断号1) | 3 | 0 | 0 | 0 |
| 178 | `TM_GL_VOUCHERGROUPNOSPEND` | TM_GL_VOUCHERGROUPNOSPEND（凭证断号2） | 3 | 0 | 0 | 0 |
| 179 | `TM_GL_VOUCHERGROUPSEQ` | TM_GL_VOUCHERGROUPSEQ(业务单据生成总账凭证凭证字临时表) | 3 | 0 | 0 | 0 |
| 180 | `TM_GL_VOUCHERHEADTABLE` | TM_GL_VOUCHERHEADTABLE(业务单据生成总账凭证头临时表) | 23 | 0 | 0 | 0 |
| 181 | `TM_GL_VOUCHERHEADUNION` | TM_GL_VOUCHERHEADUNION(业务单据生成总账凭证头合并临时表) | 8 | 0 | 0 | 0 |
| 182 | `TM_GL_VOUCHERPOST` | TM_GL_VOUCHERPOST(过账凭证临时表) | 15 | 0 | 0 | 0 |
| 183 | `TM_GL_VOUCHERPOSTBALANCE` | TM_GL_VOUCHERPOSTBALANCE(过账凭证科目余额临时表) | 22 | 0 | 0 | 0 |
| 184 | `TM_GL_VOUCHERPOSTBALANCEQTY` | TM_GL_VOUCHERPOSTBALANCEQTY（数量金额余额表临时表） | 22 | 0 | 0 | 0 |
| 185 | `TM_GL_VOUCHERPOSTENTRY` | TM_GL_VOUCHERPOSTENTRY(过账凭证分录临时表) | 26 | 0 | 0 | 0 |
| 186 | `TM_GL_VOUCHERPOSTPROFIT` | TM_GL_VOUCHERPOSTPROFIT(过账凭证损益临时表) | 14 | 0 | 0 | 0 |
| 187 | `TM_GL_VOUCHERREPORTTABLE` | TM_GL_VOUCHERREPORTTABLE(业务单据生成总账凭证报告临时表) | 14 | 0 | 0 | 0 |
| 188 | `TM_GL_VOUCHERSEQTABLE` | TM_GL_VOUCHERSEQTABLE(业务单据生成总账凭证分录顺序临时表) | 3 | 0 | 0 | 0 |
| 189 | `TM_GL_VOUCHERSEQUENCE` | TM_GL_VOUCHERSEQUENCE(生成总账凭证头顺序临时表) | 2 | 0 | 0 | 0 |
| 190 | `TM_GL_VOUCHERUNIONEXPLANATION` | TM_GL_VOUCHERUNIONEXPLANATION(业务单据生成总账凭证摘要合并信息临时表) | 11 | 0 | 0 | 0 |
| 191 | `TM_GL_VOUCHERUPDATETABLE` | TM_GL_VOUCHERUPDATETABLE(业务单据生成总账凭证分录更新临时表) | 18 | 0 | 0 | 0 |
| 192 | `TM_GL_VcHGroupDetail` | TM_GL_VcHGroupDetail(凭证字号明细报告临时表) | 5 | 0 | 0 | 0 |
| 193 | `TM_GL_VchArraFinal` | TM_GL_VchArraFinal（凭证整理） | 5 | 0 | 0 | 0 |
| 194 | `TM_GL_VchArraSort` | TM_GL_VchArraSort（凭证整理） | 4 | 0 | 0 | 0 |
| 195 | `TM_GL_VchArraVchData` | TM_GL_VchArraVchData（凭证整理） | 4 | 0 | 0 | 0 |
| 196 | `TM_GL_VchBillNos` | TM_GL_VchBillNos(凭证BillNo临时表) | 2 | 0 | 0 | 0 |
| 197 | `TM_GL_VchEntryCount` | TM_GL_VchEntryCount(凭证借贷方分录数) | 3 | 0 | 0 | 0 |
| 198 | `TM_GL_VchEntryData` | TM_GL_VchEntryData(凭证分录临时表) | 46 | 0 | 0 | 0 |
| 199 | `TM_GL_VchID` | TM_GL_VchID(凭证ID临时表) | 4 | 0 | 0 | 0 |
| 200 | `TM_GL_VchNoUseGroupNo` | TM_GL_VchNoUseGroupNo（未使用的凭证号） | 3 | 0 | 0 | 0 |
| 201 | `TM_GL_VchReport` | TM_GL_VchReport(凭证报告临时表) | 13 | 0 | 0 | 0 |
| 202 | `TM_GL_Voucher` | TM_GL_Voucher(凭证临时表) | 12 | 0 | 0 | 0 |
| 203 | `TM_GL_VoucherBuildReport` | TM_GL_VoucherBuildReport(凭证生成报告临时表) | 13 | 0 | 0 | 0 |
| 204 | `TM_GL_VoucherCashflowData` | TM_GL_VoucherCashflowData（获取范围内凭证现金流量数据） | 39 | 0 | 0 | 0 |
| 205 | `TM_GL_VoucherCashflowFilter` | TM_GL_VoucherCashflowFilter（获取范围内凭证现金流量子数据） | 23 | 0 | 0 | 0 |
| 206 | `TM_GL_VoucherClearBill` | TM_GL_VoucherClearBill（凭证生成情况查询清除无数据的单据类型） | 1 | 0 | 0 | 0 |
| 207 | `TM_GL_VoucherData` | TM_GL_VoucherData(凭证数据临时表) | 16 | 0 | 0 | 0 |
| 208 | `TM_GL_VoucherDetailData` | TM_GL_VoucherDetailData(凭证明细数据临时表) | 40 | 0 | 0 | 0 |
| 209 | `TM_GL_VoucherEntry` | TM_GL_VoucherEntry(凭证分录临时表) | 7 | 0 | 0 | 0 |
| 210 | `TM_GL_VoucherEntrySplitCredit` | TM_GL_VoucherEntrySplitCredit（凭证分录进行拆分保存代信息临时表） | 5 | 0 | 0 | 0 |
| 211 | `TM_GL_VoucherEntrySplitDebit` | TM_GL_VoucherEntrySplitDebit（凭证分录进行拆分保存借信息临时表） | 5 | 0 | 0 | 0 |
| 212 | `TM_GL_VoucherGroupNOArrange` | TM_GL_VoucherGroupNOArrange（凭证整理中存放GROUPNO） | 4 | 0 | 0 | 0 |
| 213 | `TM_GL_VoucherGroupNo` | TM_GL_VoucherGroupNo（过账存放指定范围内的凭证临时表） | 5 | 0 | 0 | 0 |
| 214 | `TM_GL_VoucherGroupNoList` | TM_GL_VoucherGroupNoList(所有凭证号) | 2 | 0 | 0 | 0 |
| 215 | `TM_GL_VoucherID` | TM_GL_VoucherID(凭证ID临时表) | 7 | 0 | 0 | 0 |
| 216 | `TM_GL_VoucherInvalid` | TM_GL_VoucherInvalid(凭证作废处理临时表) | 21 | 0 | 0 | 0 |
| 217 | `TM_GL_VoucherMaxGroupNO` | TM_GL_VoucherMaxGroupNO（凭证整理中存放最大GROUPNO） | 2 | 0 | 0 | 0 |
| 218 | `TM_GL_VoucherNoArrange` | TM_GL_VoucherNoArrange（凭证整理中存放凭证号） | 4 | 0 | 0 | 0 |
| 219 | `TM_GL_VoucherNoArrangeFina` | TM_GL_VoucherNoArrangeFina（凭证整理中存放最终的凭证号） | 5 | 0 | 0 | 0 |
| 220 | `TM_GL_VoucherNoArrangeSort` | TM_GL_VoucherNoArrangeSort（凭证整理中存放排序的凭证号） | 4 | 0 | 0 | 0 |
| 221 | `TM_GL_VoucherNoCheckGroupNO` | TM_GL_VoucherNoCheckGroupNO（凭证整理中存放未审核的凭证号） | 5 | 0 | 0 | 0 |
| 222 | `TM_GL_VoucherPag` | TM_GL_VoucherPag(从凭证联查明细账的分页) | 12 | 0 | 0 | 0 |
| 223 | `TM_GL_VoucherProduceBill` | TM_GL_VoucherProduceBill（凭证生成情况查询临时存放业务单据临时表） | 5 | 0 | 0 | 0 |
| 224 | `TM_GL_VoucherProduceResult` | TM_GL_VoucherProduceResult（凭证生成情况查询结果临时表） | 33 | 0 | 0 | 0 |
| 225 | `TM_GL_VoucherProduceSearch` | TM_GL_VoucherProduceSearch（凭证生成情况查询临时表） | 30 | 0 | 0 | 0 |
| 226 | `TM_GL_VoucherRangeAll` | TM_GL_VoucherRangeAll（获取凭证范围并整理存放全部凭证临时表） | 4 | 0 | 0 | 0 |
| 227 | `TM_GL_VoucherRangeNewUse` | TM_GL_VoucherRangeNewUse（获取凭证范围并整理存放新使用的凭证临时表） | 2 | 0 | 0 | 0 |
| 228 | `TM_GL_VoucherRangeNoSort` | TM_GL_VoucherRangeNoSort（获取凭证范围并整理存放不需排序凭证临时表） | 4 | 0 | 0 | 0 |
| 229 | `TM_GL_VoucherRangeSort` | TM_GL_VoucherRangeSort （获取凭证范围并整理存放排序凭证临时表） | 4 | 0 | 0 | 0 |
| 230 | `TM_GL_VoucherSeqGroupNo` | TM_GL_VoucherSeqGroupNo(连续的凭证号) | 2 | 0 | 0 | 0 |
| 231 | `TM_GL_VoucherSplitAccount` | TM_GL_VoucherSplitAccount（凭证分录进行拆分保存对方科目临时表） | 3 | 0 | 0 | 0 |
| 232 | `TM_GL_VoucherYearPeriod` | TM_GL_VoucherYearPeriod（获取某一个期间的凭证临时表） | 12 | 0 | 0 | 0 |
| 233 | `TM_IV_DETAILRPT_DTL` | TM_IV_DETAILRPT_DTL（发票明细数据临时表） | 25 | 0 | 0 | 0 |
| 234 | `TM_IV_DETAILRPT_SUM` | TM_IV_DETAILRPT_SUM（发票汇总数据临时表） | 36 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `TM_AP_DetailPayPurpose` — TM_AP_DetailPayPurpose（应付报表付款用途表）

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FCONTACTUNITNAME | 往来单位 | nvarchar(80) | 80 |  |  |
| 3 | FCURRENCYFORNAME | 币别 | nvarchar(30) | 30 |  |  |
| 4 | FPURCHASEORGNAME | 采购组织 | varchar(50) | 50 |  |  |
| 5 | FSETTLEORGNAME | 结算组织 | nvarchar(50) | 50 |  |  |
| 6 | FPAYORGNAME | 收付组织 | nvarchar(255) | 255 |  |  |
| 7 | FPURCHASEDEPTNAME | 采购部门 | nvarchar(50) | 50 |  |  |
| 8 | FPURCHASERGROUPNAME | 采购组 | nvarchar(50) | 50 |  |  |
| 9 | FPURCHASERNAME | 采购员 | nvarchar(50) | 50 |  |  |
| 10 | FBUSINESSDESP | 业务描述 | nvarchar(40) | 40 |  |  |
| 11 | FBILLTYPENAME | 单据类型 | nvarchar(50) | 50 |  |  |
| 12 | FFORMID | 业务对象 | nvarchar(80) | 80 |  |  |
| 13 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 14 | FDATE | 业务日期 | DATETIME | - |  |  |
| 15 | FPAYAMOUNTFOR | 本期应付 | DECIMAL(23,10) | 23 | ✓ |  |
| 16 | FHADIVAMOUNTFOR | 本期已开票金额 | DECIMAL(23,10) | 23 | ✓ |  |
| 17 | FTRUEPAYAMOUNTFOR | 本期实付 | DECIMAL(23,10) | 23 | ✓ |  |
| 18 | FOFFAMOUNTFOR | 冲销额 | DECIMAL(23,10) | 23 | ✓ |  |
| 19 | FLEFTAMOUNTFOR | 余额 | DECIMAL(23,10) | 23 | ✓ |  |
| 20 | FCURRENCYNAME | 本位币币别 | varchar(20) | 20 |  |  |
| 21 | FAMOUNTDIGITSFOR | 原币币别精度 | int | - |  |  |
| 22 | FAMOUNTDIGITS | 本位币币别精度 | int | - |  |  |
| 23 | FNOTETYPE | 标识 | int | - | ✓ |  |
| 24 | FDetailType | 数据类型 | int | - | ✓ |  |

### 2. `TM_AP_DetailReport` — TM_AP_DetailReport（应付报表临时表）

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FCONTACTUNITNAME | 往来单位 | nvarchar(80) | 80 |  |  |
| 3 | FCURRENCYFORNAME | 币别 | nvarchar(30) | 30 |  |  |
| 4 | FPURCHASEORGNAME | 采购组织 | varchar(50) | 50 |  |  |
| 5 | FSETTLEORGNAME | 结算组织 | nvarchar(50) | 50 |  |  |
| 6 | FPAYORGNAME | 收付组织 | nvarchar(255) | 255 |  |  |
| 7 | FPURCHASEDEPTNAME | 采购部门 | nvarchar(50) | 50 |  |  |
| 8 | FPURCHASERGROUPNAME | 采购组 | nvarchar(50) | 50 |  |  |
| 9 | FPURCHASERNAME | 采购员 | nvarchar(50) | 50 |  |  |
| 10 | FBUSINESSDESP | 业务描述 | nvarchar(40) | 40 |  |  |
| 11 | FBILLTYPENAME | 单据类型 | nvarchar(50) | 50 |  |  |
| 12 | FFORMID | 业务对象 | nvarchar(80) | 80 |  |  |
| 13 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 14 | FDATE | 业务日期 | DATETIME | - |  |  |
| 15 | FPAYAMOUNTFOR | 本期应付 | DECIMAL(23,10) | 23 | ✓ |  |
| 16 | FHADIVAMOUNTFOR | 本期已开票金额 | DECIMAL(23,10) | 23 | ✓ |  |
| 17 | FTRUEPAYAMOUNTFOR | 本期实付 | DECIMAL(23,10) | 23 | ✓ |  |
| 18 | FOFFAMOUNTFOR | 冲销额 | DECIMAL(23,10) | 23 | ✓ |  |
| 19 | FLEFTAMOUNTFOR | 余额 | DECIMAL(23,10) | 23 | ✓ |  |
| 20 | FCURRENCYNAME | 本位币币别 | varchar(20) | 20 |  |  |
| 21 | FAMOUNTDIGITSFOR | 原币币别精度 | int | - |  |  |
| 22 | FAMOUNTDIGITS | 本位币币别精度 | int | - |  |  |
| 23 | FNOTETYPE | 标识 | int | - | ✓ |  |
| 24 | FDetailType | 数据类型 | int | - | ✓ |  |

### 3. `TM_AP_INSTANCEAMOUNT` — TM_AP_INSTANCEAMOUNT(核销，单据转换携带量)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FROUTEID | 流程ID | nvarchar(36) | 36 | ✓ |  |
| 2 | FAMOUNT | 携带量 | decimal(23,10) | 23 | ✓ |  |

### 4. `TM_AP_INSTANCEENTRY` — TM_AP_INSTANCEENTRY(核销，单据转换流程数据明细)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FROUTEID | 流程ID | nvarchar(36) | 36 | ✓ |  |
| 2 | FINSTANCEID | 单据转换ID | nvarchar(36) | 36 | ✓ |  |
| 3 | FSTABLENAME | 源单表名称 | nvarchar(80) | 80 | ✓ |  |
| 4 | FSID | 源单ID | int | - | ✓ |  |
| 5 | FTTABLENAME | 目标单表名称 | nvarchar(80) | 80 | ✓ |  |
| 6 | FTID | 目标单ID | int | - | ✓ |  |

### 5. `TM_AP_INSTANCEMASTER` — TM_AP_INSTANCEMASTER(核销，单据转换数据masterID表)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMASTERID | FMASTERID | nvarchar(80) | 80 | ✓ |  |

### 6. `TM_AP_INSTANCEOBJS` — TM_AP_INSTANCEOBJS(核销，单据转换流程关联数据明细表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSFormId | 源单FORMID | nvarchar(80) | 80 |  |  |
| 2 | FSTableName | 源单表名 | nvarchar(80) | 80 |  |  |
| 3 | FSID | 源单ID | int | - |  |  |
| 4 | FTFormId | 目标单FORMID | nvarchar(80) | 80 |  |  |
| 5 | FTTableName | 目标单表名 | nvarchar(80) | 80 |  |  |
| 6 | FTID | 目标单ID | int | - |  |  |
| 7 | FAMOUNT | 携带量 | decimal(23,10) | 23 |  |  |
| 8 | FOldTFormId | 历史FORMID | nvarchar(80) | 80 |  |  |
| 9 | FOldTTableName | 历史表名 | nvarchar(80) | 80 |  |  |
| 10 | FOldTID | 历史ID | int | - |  |  |
| 11 | FOldAMOUNT | 历史携带量 | decimal(23,10) | 23 |  |  |

### 7. `TM_AP_LeftAmount` — TM_AP_LeftAmount（应付报表余额表）

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FCONTACTUNITNAME | 往来单位 | nvarchar(80) | 80 |  |  |
| 3 | FCURRENCYFORNAME | 币别 | nvarchar(30) | 30 |  |  |
| 4 | FPURCHASEORGNAME | 采购组织 | varchar(50) | 50 |  |  |
| 5 | FSETTLEORGNAME | 结算组织 | nvarchar(50) | 50 |  |  |
| 6 | FPAYORGNAME | 收付组织 | nvarchar(255) | 255 |  |  |
| 7 | FPURCHASEDEPTNAME | 采购部门 | nvarchar(50) | 50 |  |  |
| 8 | FPURCHASERGROUPNAME | 采购组 | nvarchar(50) | 50 |  |  |
| 9 | FPURCHASERNAME | 采购员 | nvarchar(50) | 50 |  |  |
| 10 | FBUSINESSDESP | 业务描述 | nvarchar(40) | 40 |  |  |
| 11 | FBILLTYPENAME | 单据类型 | nvarchar(50) | 50 |  |  |
| 12 | FFORMID | 业务对象 | nvarchar(80) | 80 |  |  |
| 13 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 14 | FDATE | 业务日期 | DATETIME | - |  |  |
| 15 | FPAYAMOUNTFOR | 本期应付 | DECIMAL(23,10) | 23 | ✓ |  |
| 16 | FHADIVAMOUNTFOR | 本期已开票金额 | DECIMAL(23,10) | 23 | ✓ |  |
| 17 | FTRUEPAYAMOUNTFOR | 本期实付 | DECIMAL(23,10) | 23 | ✓ |  |
| 18 | FOFFAMOUNTFOR | 冲销额 | DECIMAL(23,10) | 23 | ✓ |  |
| 19 | FLEFTAMOUNTFOR | 余额 | DECIMAL(23,10) | 23 | ✓ |  |
| 20 | FCURRENCYNAME | 本位币币别 | varchar(20) | 20 |  |  |
| 21 | FAMOUNTDIGITSFOR | 原币币别精度 | int | - |  |  |
| 22 | FAMOUNTDIGITS | 本位币币别精度 | int | - |  |  |
| 23 | FNOTETYPE | 标识 | int | - | ✓ |  |
| 24 | FDetailType | 数据类型 | int | - | ✓ |  |

### 8. `TM_AP_MATCHFORMIDID` — TM_AP_MATCHFORMIDID（核销：单据信息的临时表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFromId | 元数据标示 | varchar(36) | 36 | ✓ |  |
| 2 | FId | 单据内码 | int | - | ✓ |  |

### 9. `TM_AP_MATCHJOINSALORDER` — TM_AP_MATCHJOINSALORDER（核销：明细数据与订单的对应关系的临时表）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FEntryId | 单据分录内码 | int | - | ✓ |  |
| 3 | FSBILLID | 销售订单内码 | int | - | ✓ |  |

### 10. `TM_AP_MATCHPAYRECBILLID` — TM_AP_MATCHPAYRECBILLID（核销：收付款单内码的临时表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |

### 11. `TM_AP_MATCHSOURCETARGET` — TM_AP_MATCHSOURCETARGET（核销：原单目标单的匹配关系的临时表）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTID | 目标单据内码 | int | - | ✓ |  |
| 2 | FTTABLENAME | 目标表 | nvarchar(30) | 30 | ✓ |  |
| 3 | FTFromId | 目标单据标识 | nvarchar(30) | 30 | ✓ |  |
| 4 | FSID | 源单内码 | int | - | ✓ |  |
| 5 | FSTABLENAME | 源单表 | nvarchar(30) | 30 | ✓ |  |
| 6 | FSFromId | 源单标识 | nvarchar(30) | 30 | ✓ |  |
| 7 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |

### 12. `TM_AP_MATCHTARGETFORM` — TM_AP_MATCHTARGETFORM（核销：核销单据标识分录内码信息的临时表）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTargetFromId | 核销单据标示 | varchar(36) | 36 | ✓ |  |
| 2 | FTargetBillEntryId | 核销单据分录内码 | int | - | ✓ |  |
| 3 | FAMOUNTDIR | FAMOUNTDIR | varchar(10) | 10 | ✓ |  |
| 4 | FPURPOSEID | FPURPOSEID | int | - | ✓ |  |

### 13. `TM_AP_MATUREDDEBIT` — TM_AP_MATUREDDEBIT（应付到期债务表临时表）

- 字段 **26** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - |  | PK |
| 2 | FBillNo | 单据编号 | nvarchar(80) | 80 |  |  |
| 3 | FDate | 业务日期 | datetime | - |  |  |
| 4 | FEndDate | 到期日 | datetime | - |  |  |
| 5 | FFormId | FFormId | nvarchar(80) | 80 |  |  |
| 6 | FContactType | 往来单位类型 | nvarchar(80) | 80 |  |  |
| 7 | FContactUnitNumber | 往来单位编码 | nvarchar(80) | 80 |  |  |
| 8 | FContactUnit | 往来单位 | nvarchar(255) | 255 |  |  |
| 9 | FPurchaseDept | 采购部门 | nvarchar(255) | 255 |  |  |
| 10 | FCurrency | 币别 | nvarchar(255) | 255 |  |  |
| 11 | FBillType | 单据类型 | nvarchar(255) | 255 |  |  |
| 12 | FPurchaserGroup | 采购组 | nvarchar(255) | 255 |  |  |
| 13 | FPurchaser | 采购员 | nvarchar(255) | 255 |  |  |
| 14 | FSettleOrgName | 结算组织 | nvarchar(255) | 255 |  |  |
| 15 | FPayOrgName | 收付组织 | nvarchar(255) | 255 |  |  |
| 16 | FPurchaseOrg | 采购组织 | nvarchar(255) | 255 |  |  |
| 17 | FPayAmountFor | 原币金额 | decimal(23,10) | 23 |  |  |
| 18 | FPayAmount | 本位币金额 | decimal(23,10) | 23 |  |  |
| 19 | FBalanceFor | 原币余额 | decimal(23,10) | 23 |  |  |
| 20 | FBalance | 本位币余额 | decimal(23,10) | 23 |  |  |
| 21 | FDigitsFor | 原币金额小数位数 | int | - |  |  |
| 22 | FDigits | 本位币金额小数位数 | int | - |  |  |
| 23 | FMaturedDays | 过期天数 | int | - |  |  |
| 24 | FUnMaturedDays | 未过期天数 | int | - |  |  |
| 25 | FMainCurrency | 本位币 | nvarchar(255) | 255 |  |  |
| 26 | FREMARK | 备注 | nvarchar(255) | 255 |  |  |

### 14. `TM_AP_MatchOutInBill` — TM_AP_MatchOutInBill (核销转出转入单据临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFormID | 单据FormID | varchar(36) | 36 |  |  |
| 2 | FBillEntryId | 单据entryID | int | - |  |  |
| 3 | FBillID | 单据内码 | int | - |  |  |
| 4 | FIsOut | 是否转出 | int | - |  |  |

### 15. `TM_AP_OPENDETAILRPT_DTL` — TM_AP_OPENDETAILRPT_DTL（应收应付单开票明细表临时表）

- 字段 **48** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FENTRYID | FENTRYID | int | - |  | PK |
| 3 | FDATE | 业务日期 | datetime | - |  |  |
| 4 | FFORMID | FFORMID | nvarchar(80) | 80 |  |  |
| 5 | FBILLNO | 单据编号 | nvarchar(80) | 80 |  |  |
| 6 | FORDERBILLNO | 订单编号 | nvarchar(80) | 80 |  |  |
| 7 | FINSTOCKBILLNO | 入库单编号 | nvarchar(80) | 80 |  |  |
| 8 | FCONTACTUNITID | 往来单位ID | int | - |  |  |
| 9 | FSETTLEORGID | 结算组织ID | int | - |  |  |
| 10 | FCURRENCYFORID | 币别ID | int | - |  |  |
| 11 | FBILLTYPEID | 单据类型ID | nvarchar(40) | 40 |  |  |
| 12 | FMATERIALID | 物料ID | int | - |  |  |
| 13 | FQTY | 数量 | decimal(23,10) | 23 |  |  |
| 14 | FUNIT | 单位 | nvarchar(80) | 80 |  |  |
| 15 | FBEGINBALANCEFOR | 期初余额 | decimal(23,10) | 23 |  |  |
| 16 | FESTIMATEAMOUNTFOR | 本期暂估应付金额 | decimal(23,10) | 23 |  |  |
| 17 | FRELEASEAMOUNTFOR | 本期暂估冲回金额 | decimal(23,10) | 23 |  |  |
| 18 | FENDBALANCEFOR | 期末余额 | decimal(23,10) | 23 |  |  |
| 19 | FAMOUNTDIGITSFOR | 原币币别精度 | int | - |  |  |
| 20 | FISADIBILL | 是否调整单 | char(1) | 1 |  |  |
| 21 | FAPAMOUNT | 应付单明细金额 | decimal(23,10) | 23 |  |  |
| 22 | FAPBASICQTY | 应付单明细基本单位数量 | decimal(23,10) | 23 |  |  |
| 23 | FIVDATE | 发票业务日期/核销日期 | datetime | - |  |  |
| 24 | FMATCHAMOUNT | 本次核销金额 | decimal(23,10) | 23 |  |  |
| 25 | FMATCHBASICQTY | 本次核销基本单位数量 | decimal(23,10) | 23 |  |  |
| 26 | FBEGINBASICQTY | 期初数量 | decimal(23,10) | 23 |  |  |
| 27 | FESTIMATEBASICQTY | 本期暂估应付数量 | decimal(23,10) | 23 |  |  |
| 28 | FRELEASEBASICQTY | 本期暂估冲回数量 | decimal(23,10) | 23 |  |  |
| 29 | FENDBASICQTY | 期末数量 | decimal(23,10) | 23 |  |  |
| 30 | FSTAGE | FSTAGE | int | - |  |  |
| 31 | FBASICUNITQTY | 计价基本数量 | decimal(23,10) | 23 |  |  |
| 32 | FPRICE | 不含税单价 | decimal(23,10) | 23 |  |  |
| 33 | FNOTAXAMOUNTFOR | 不含税金额 | decimal(23,10) | 23 |  |  |
| 34 | FNOTAXAMOUNT | 不含税金额本位币 | decimal(23,10) | 23 |  |  |
| 35 | FCOSTAMTSUM | 成本金额 | decimal(23,10) | 23 |  |  |
| 36 | FMATCHIVCOSTAMTSUM | 发票核销所占的成本金额 | decimal(23,10) | 23 |  |  |
| 37 | FOUTSTOCKBILLNO | 出库单编号 | nvarchar(80) | 80 |  |  |
| 38 | FOAmountBegin | FOAmountBegin | decimal(23,10) | 23 |  |  |
| 39 | FOInOutAmount | FOInOutAmount | decimal(23,10) | 23 |  |  |
| 40 | FOOutAMOUNT | FOOutAMOUNT | decimal(23,10) | 23 |  |  |
| 41 | FOLEFTAMOUNT | FOLEFTAMOUNT | decimal(23,10) | 23 |  |  |
| 42 | FCUROPENQTY | 本次核销数量 | decimal(23,10) | 23 |  |  |
| 43 | FPRICEDIGITS | 价格精度 | int | - |  |  |
| 44 | FQTYDIGITS | 计价单位精度 | int | - |  |  |
| 45 | FBASEQTYDIGITS | 计价基本单位精度 | int | - |  |  |
| 46 | FREMARK | 备注 | nvarchar(1024) | 1024 |  |  |
| 47 | FSETACCOUNTTYPE | 立账类型 | char(1) | 1 |  |  |
| 48 | FRELEASECOSTAMOUNT | 冲回单据成本金额 | decimal(23,10) | 23 |  |  |

### 16. `TM_AP_OPENDETAILRPT_SUM` — TM_AP_OPENDETAILRPT_SUM（应收应付单开票明细表临时表汇总）

- 字段 **47** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FENTRYID | FENTRYID | int | - |  | PK |
| 3 | FDATE | 业务日期 | datetime | - |  |  |
| 4 | FFORMID | FFORMID | nvarchar(80) | 80 |  |  |
| 5 | FBILLNO | 单据编号 | nvarchar(80) | 80 |  |  |
| 6 | FORDERBILLNO | 订单编号 | nvarchar(80) | 80 |  |  |
| 7 | FINSTOCKBILLNO | 入库单编号 | nvarchar(80) | 80 |  |  |
| 8 | FCONTACTUNITID | 往来单位ID | int | - |  |  |
| 9 | FCONTACTUNITTYPE | 往来单位类型 | nvarchar(30) | 30 |  |  |
| 10 | FCONTACTUNITNUMBER | 往来单位编码 | nvarchar(80) | 80 |  |  |
| 11 | FCONTACTUNITNAME | 往来单位名称 | nvarchar(255) | 255 |  |  |
| 12 | FCURRENCYFORID | 币别ID | int | - |  |  |
| 13 | FCURRENCYFORNAME | 币别名称 | nvarchar(30) | 30 |  |  |
| 14 | FSETTLEORGNAME | 结算组织名称 | nvarchar(255) | 255 |  |  |
| 15 | FBILLTYPEID | 单据类型ID | nvarchar(40) | 40 |  |  |
| 16 | FBILLTYPENAME | 单据类型名称 | nvarchar(60) | 60 |  |  |
| 17 | FMATERIALID | 物料ID | int | - |  |  |
| 18 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 19 | FMATERIALNUMBER | 物料编码 | nvarchar(80) | 80 |  |  |
| 20 | FQTY | 数量 | decimal(23,10) | 23 |  |  |
| 21 | FSPEC | 规格型号 | nvarchar(255) | 255 |  |  |
| 22 | FUNIT | 单位 | nvarchar(80) | 80 |  |  |
| 23 | FBEGINBALANCEFOR | 期初余额 | decimal(23,10) | 23 |  |  |
| 24 | FESTIMATEAMOUNTFOR | 本期暂估应付金额 | decimal(23,10) | 23 |  |  |
| 25 | FRELEASEAMOUNTFOR | 本期暂估冲回金额 | decimal(23,10) | 23 |  |  |
| 26 | FENDBALANCEFOR | 期末余额 | decimal(23,10) | 23 |  |  |
| 27 | FAMOUNTDIGITSFOR | 原币币别精度 | int | - |  |  |
| 28 | FBEGINBASICQTY | 期初数量 | decimal(23,10) | 23 |  |  |
| 29 | FESTIMATEBASICQTY | 本期暂估应付数量 | decimal(23,10) | 23 |  |  |
| 30 | FRELEASEBASICQTY | 本期暂估冲回数量 | decimal(23,10) | 23 |  |  |
| 31 | FENDBASICQTY | 期末数量 | decimal(23,10) | 23 |  |  |
| 32 | FPRICE | 不含税单价 | decimal(23,10) | 23 |  |  |
| 33 | FNOTAXAMOUNTFOR | 不含税金额 | decimal(23,10) | 23 |  |  |
| 34 | FNOTAXAMOUNT | 不含税金额本位币 | decimal(23,10) | 23 |  |  |
| 35 | FOUTSTOCKBILLNO | 出库单编号 | nvarchar(80) | 80 |  |  |
| 36 | FSPECIFICATION | 物料的规格型号 | nvarchar(255) | 255 |  |  |
| 37 | FCUROPENQTY | 本次核销数量 | decimal(23,10) | 23 |  |  |
| 38 | FISADIBILL | 是否调整单 | char(1) | 1 |  |  |
| 39 | FOAmountBegin | FOAmountBegin | decimal(23,10) | 23 |  |  |
| 40 | FOInOutAmount | FOInOutAmount | decimal(23,10) | 23 |  |  |
| 41 | FOOutAMOUNT | FOOutAMOUNT | decimal(23,10) | 23 |  |  |
| 42 | FOLEFTAMOUNT | FOLEFTAMOUNT | decimal(23,10) | 23 |  |  |
| 43 | FSTAGE | FSTAGE | int | - |  |  |
| 44 | FPRICEDIGITS | 单价精度 | int | - |  |  |
| 45 | FQTYDIGITS | 计价单位精度 | int | - |  |  |
| 46 | FBASEQTYDIGITS | 计价基本单位精度 | int | - |  |  |
| 47 | FREMARK | 备注 | nvarchar(255) | 255 |  |  |

### 17. `TM_AP_ORGSTARTENDDATE` — TM_AP_ORGSTARTENDDATE（应收应付结账开始结束日期）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 结算组织ID | int | - | ✓ |  |
| 2 | FSTARTDATE | 结账起始日期 | datetime | - |  |  |
| 3 | FENDDATE | 结账结束日期 | datetime | - |  |  |

### 18. `TM_AP_PURCHASEAMOUNT` — TM_AP_PURCHASEAMOUNT（结账更新结算组织应付余额表）

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FStartDate | 结账开始时间 | datetime | - |  |  |
| 2 | FEndDate | 结账结束时间 | datetime | - |  |  |
| 3 | FBillTypeID | 单据类型 | varchar(100) | 100 |  |  |
| 4 | FContactUnitType | 往来单位类型 | varchar(36) | 36 |  |  |
| 5 | FContactUnit | 往来单位 | int | - |  |  |
| 6 | FCurrencyID | 币别 | int | - |  |  |
| 7 | FStandCurrID | 本位币 | int | - |  |  |
| 8 | FPurchaseOrgID | 采购组织 | int | - |  |  |
| 9 | FSettleOrgID | 结算组织 | int | - |  |  |
| 10 | FPayOrgId | 收付组织 | int | - |  |  |
| 11 | FPurchaseDeptID | 采购部门 | int | - |  |  |
| 12 | FPURCHASERGROUPID | 采购组 | int | - |  |  |
| 13 | FPurchaserID | 采购员 | int | - |  |  |
| 14 | FACCOUNTSYSTEM | 核算体系 | int | - |  |  |
| 15 | FDebitFor | 本期借方金额 | decimal(23,10) | 23 |  |  |
| 16 | FCredit | 本期贷方金额本位币 | decimal(23,10) | 23 |  |  |
| 17 | FCreditFor | 本期贷方金额 | decimal(23,10) | 23 |  |  |
| 18 | FDebit | 本期借方金额本位币 | decimal(23,10) | 23 |  |  |
| 19 | FSETACCOUNTTYPE | 立账类型 | char(1) | 1 | ✓ |  |

### 19. `TM_AP_PayableMatchPayRec` — TM_AP_PayableMatchPayRec（应付单核销预收预付表）

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - |  | PK |

### 20. `TM_AP_PayablePurHook` — TM_AP_PayablePurHook（应付钩稽表）

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FInvoiceID | 发票内码 | int | - |  |  |
| 2 | FBillTypeID | 单据类型 | varchar(36) | 36 |  |  |
| 3 | FSourceType | 源单类型 | varchar(50) | 50 |  |  |
| 4 | FBusinessType | 业务类型 | varchar(30) | 30 |  |  |
| 5 | FINSTOCKBUSTYPE | 入库单业务类型 | varchar(30) | 30 |  |  |
| 6 | FMRBBUSTYPE | 退料单业务类型 | varchar(30) | 30 |  |  |
| 7 | FSUPPLIERID | 供应商 | int | - |  |  |
| 8 | FSettleOrgID | 结算组织 | int | - |  |  |
| 9 | FCurrencyId | 币别 | int | - |  |  |
| 10 | FExchangeType | 汇率类型 | int | - |  |  |
| 11 | FExchangeRate | 汇率 | decimal(23,10) | 23 |  |  |

### 21. `TM_AP_PayableUnPurHook` — TM_AP_PayableUnPurHook（应付反钩稽表）

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBillTypeID | 单据类型 | varchar(36) | 36 |  |  |
| 2 | FBUSINESSTYPE | 业务类型 | varchar(30) | 30 |  |  |
| 3 | FHookID | 勾稽内码 | int | - |  |  |
| 4 | FHookBillNo | 钩稽编号 | nvarchar(160) | 160 |  |  |
| 5 | FInvoiceID | 发票内码 | int | - |  |  |
| 6 | FEntryID | 分录内码 | int | - |  |  |
| 7 | FHasFeeHook | 是否有勾稽 | int | - |  |  |
| 8 | FHookType | 勾稽类型 | int | - |  |  |

### 22. `TM_AP_RecentContract` — TM_AP_RecentContract（应付报表近期合同表）

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FCONTACTUNITNAME | 往来单位 | nvarchar(80) | 80 |  |  |
| 3 | FCURRENCYFORNAME | 币别 | nvarchar(30) | 30 |  |  |
| 4 | FPURCHASEORGNAME | 采购组织 | varchar(50) | 50 |  |  |
| 5 | FSETTLEORGNAME | 结算组织 | nvarchar(50) | 50 |  |  |
| 6 | FPAYORGNAME | 收付组织 | nvarchar(255) | 255 |  |  |
| 7 | FPURCHASEDEPTNAME | 采购部门 | nvarchar(50) | 50 |  |  |
| 8 | FPURCHASERGROUPNAME | 采购组 | nvarchar(50) | 50 |  |  |
| 9 | FPURCHASERNAME | 采购员 | nvarchar(50) | 50 |  |  |
| 10 | FBUSINESSDESP | 业务描述 | nvarchar(40) | 40 |  |  |
| 11 | FBILLTYPENAME | 单据类型 | nvarchar(50) | 50 |  |  |
| 12 | FFORMID | 业务对象 | nvarchar(80) | 80 |  |  |
| 13 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 14 | FDATE | 业务日期 | DATETIME | - |  |  |
| 15 | FPAYAMOUNTFOR | 本期应付 | DECIMAL(23,10) | 23 | ✓ |  |
| 16 | FHADIVAMOUNTFOR | 本期已开票金额 | DECIMAL(23,10) | 23 | ✓ |  |
| 17 | FTRUEPAYAMOUNTFOR | 本期实付 | DECIMAL(23,10) | 23 | ✓ |  |
| 18 | FOFFAMOUNTFOR | 冲销额 | DECIMAL(23,10) | 23 | ✓ |  |
| 19 | FLEFTAMOUNTFOR | 余额 | DECIMAL(23,10) | 23 | ✓ |  |
| 20 | FCURRENCYNAME | 本位币币别 | varchar(20) | 20 |  |  |
| 21 | FAMOUNTDIGITSFOR | 原币币别精度 | int | - |  |  |
| 22 | FAMOUNTDIGITS | 本位币币别精度 | int | - |  |  |
| 23 | FNOTETYPE | 标识 | int | - | ✓ |  |
| 24 | FDetailType | 数据类型 | int | - | ✓ |  |

### 23. `TM_AP_STEMPHAVEBUSORG` — TM_AP_STEMPHAVEBUSORG(应收应付启用中，记录有业务发生的组织)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSettleOrgID | 结算组织ID | int | - |  |  |

### 24. `TM_AP_TEMPORGINFO` — TM_AP_TEMPORGINFO(应收应付启用组织信息临时表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | ForgID | 组织内码 | int | - |  |  |
| 2 | FNumber | 组织编码 | nvarchar(80) | 80 |  |  |
| 3 | FName | 组织名称 | nvarchar(255) | 255 |  |  |
| 4 | FDescription | 组织描述 | nvarchar(255) | 255 |  |  |
| 5 | FStartDate | 启用日期 | nvarchar(255) | 255 |  |  |
| 6 | FDataType | 数据类型 | char(1) | 1 |  |  |

### 25. `TM_AP_TraceReport` — TM_AP_TraceReport(应付单跟踪表)

- 字段 **49** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 应付单分录ID | int | - |  | PK |
| 2 | FID | FID | int | - |  | PK |
| 3 | FENSEQ | 序号 | int | - |  |  |
| 4 | FPAYABLEBILLNO | 应付单编号 | nvarchar(100) | 100 |  |  |
| 5 | FSUPPLIERNAME | 供应商名称 | nvarchar(255) | 255 |  |  |
| 6 | FCURRENCYID | 币别内码 | int | - |  |  |
| 7 | FCURRENCYNAME | 币别 | nvarchar(80) | 80 |  |  |
| 8 | FDATE | 业务日期 | DATETIME | - |  |  |
| 9 | FPURCHASEDEPTNAME | 采购部门 | nvarchar(255) | 255 |  |  |
| 10 | FPURCHASERGROUPNAME | 采购组 | nvarchar(100) | 100 |  |  |
| 11 | FPURCHASERNAME | 采购员 | nvarchar(100) | 100 |  |  |
| 12 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 13 | FMATERIALNUMBER | 物料编码 | nvarchar(100) | 100 |  |  |
| 14 | FMATERIALID | 物料ID | int | - |  |  |
| 15 | FPRICEQTY | 数量 | decimal(23,10) | 23 |  |  |
| 16 | FALLAMOUNTFOR | 价税合计 | decimal(23,10) | 23 |  |  |
| 17 | FBUYIVQTY | 采购发票数量 | decimal(23,10) | 23 |  |  |
| 18 | FIVALLAMOUNTFOR | 采购发票价税合计 | decimal(23,10) | 23 |  |  |
| 19 | FORDERNAME | 订货方名称 | nvarchar(255) | 255 |  |  |
| 20 | FORDERBILLNO | 采购订单编号 | nvarchar(100) | 100 |  |  |
| 21 | FORDERBILLID | 采购订单内码 | int | - |  |  |
| 22 | FTRANSFERNAME | 供货方1名称 | nvarchar(255) | 255 |  |  |
| 23 | FINSUPPLIERNAME | 供货方2名称 | nvarchar(255) | 255 |  |  |
| 24 | FRECIEVEBILLNO | 收料单编码 | nvarchar(100) | 100 |  |  |
| 25 | FINSTOCKBILLNO | 入库单编码 | nvarchar(100) | 100 |  |  |
| 26 | FMRBBILLNO | 退料单编码 | nvarchar(100) | 100 |  |  |
| 27 | FIVBILLNO | 发票编码 | nvarchar(100) | 100 |  |  |
| 28 | FIVQTY | 发票数量 | decimal(23,10) | 23 |  |  |
| 29 | FIVAMOUNT | 发票金额 | decimal(23,10) | 23 |  |  |
| 30 | FSPECIALQTY | 特殊处理数量 | decimal(23,10) | 23 |  |  |
| 31 | FIVID | 发票ID | int | - |  |  |
| 32 | FIVFORMID | 发票FormID | nvarchar(100) | 100 |  |  |
| 33 | FPAYORGNAME | 收付组织名称 | nvarchar(255) | 255 |  |  |
| 34 | FPAYBILLNO | 付款单编号 | nvarchar(100) | 100 |  |  |
| 35 | FCHARGENAME | 收款方 | nvarchar(255) | 255 |  |  |
| 36 | FPAYAMOUNT | 付款金额 | decimal(23,10) | 23 |  |  |
| 37 | FSPECIALAMOUNTFOR | 特殊处理金额 | decimal(23,10) | 23 |  |  |
| 38 | FPAFORMID | 付款单FORMID | nvarchar(100) | 100 |  |  |
| 39 | FSBILLNO | 付款单对应的应付单编号 | nvarchar(100) | 100 |  |  |
| 40 | FUNITID | 单位 | int | - |  |  |
| 41 | FBASICUNITID | 基本单位 | int | - |  |  |
| 42 | FAmountDecimal | 精度控制字段 | int | - |  |  |
| 43 | FQTYDECIMAL | 精度 | int | - |  |  |
| 44 | FPaAmountDecimal | 付款信息的精度 | int | - |  |  |
| 45 | FTableType | 表标识 | char(1) | 1 | ✓ |  |
| 46 | FCURRENCYRECNAME | 付款币别 | nvarchar(100) | 100 |  |  |
| 47 | FREFUNDAMOUNTFOR | 付款币别金额 | decimal(23,10) | 23 | ✓ |  |
| 48 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 49 | FHADIVNOTPAYAMOUNT | 已开票未付款金额 | decimal(23,10) | 23 |  |  |

### 26. `TM_AP_TraceReportIvMatch` — TM_AP_TraceReportIvMatch(应付跟踪表中用到的存放发票关系数据表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSENTRYID | 应付单分录ID | int | - |  |  |
| 2 | FTENTRYID | 发票分录ID | int | - |  |  |
| 3 | FIVBILLNO | 发票编号 | nvarchar(100) | 100 |  |  |
| 4 | FIVQTY | 发票数量 | decimal(23,10) | 23 |  |  |
| 5 | FIVAMOUNT | 发票金额 | decimal(23,10) | 23 |  |  |
| 6 | FWRITEOFFQTY | 特殊处理数量 | decimal(23,10) | 23 |  |  |
| 7 | FIVFORMID | 发票FORMID | nvarchar(100) | 100 |  |  |
| 8 | FIVID | 发票FID | int | - |  |  |

### 27. `TM_AP_TraceReportPaMatch` — TM_AP_TraceReportPaMatch(应付跟踪表中用到的存放付款关系数据表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPASEQ | 序号 | int | - |  |  |
| 2 | FSENTRYID | 应付单分录ID | int | - |  |  |
| 3 | FTENTRYID | 付款单分录ID | int | - |  |  |
| 4 | FPAYBILLNO | 付款单编号 | nvarchar(100) | 100 |  |  |
| 5 | FCHARGENAME | 收款方 | nvarchar(255) | 255 |  |  |
| 6 | FPAYAMOUNT | 付款金额 | decimal(23,10) | 23 |  |  |
| 7 | FSPECIALAMOUNTFOR | 特殊处理金额 | decimal(23,10) | 23 |  |  |
| 8 | FPAFORMID | 付款单FORMID | nvarchar(100) | 100 |  |  |
| 9 | FSBILLID | 应付单内码 | int | - |  |  |
| 10 | FPAYORGNAME | 收付组织 | nvarchar(255) | 255 |  |  |
| 11 | FSBILLNO | 应付单编号 | nvarchar(100) | 100 |  |  |
| 12 | FAmountDecimal | 金额控制字段 | int | - |  |  |
| 13 | FTableType | 表类型 | char(1) | 1 | ✓ |  |
| 14 | FPARATE | 结算币别汇率 | decimal(23,10) | 23 |  |  |
| 15 | FREFUNDRATE | 付款币别汇率 | decimal(23,10) | 23 |  |  |
| 16 | FCURRENCYRECNAME | 付款币别 | nvarchar(100) | 100 |  |  |
| 17 | FREFUNDAMOUNTFOR | 付款币别金额 | decimal(23,10) | 23 | ✓ |  |

### 28. `TM_AP_WRITEOFFBATCH` — TM_AP_WRITEOFFBATCH(批量转销临时表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLTYPE | FBILLTYPE | nvarchar(36) | 36 | ✓ |  |
| 2 | FBILLNO | FBILLNO | nvarchar(36) | 36 | ✓ |  |
| 3 | FOUTCUSTOMERTYPE | FOUTCUSTOMERTYPE | nvarchar(36) | 36 | ✓ |  |
| 4 | FOUTCUSTOMER | FOUTCUSTOMER | nvarchar(36) | 36 | ✓ |  |
| 5 | FINCUSTOMERTYPE | FINCUSTOMERTYPE | nvarchar(36) | 36 | ✓ |  |
| 6 | FINCUSTOMER | FINCUSTOMER | nvarchar(36) | 36 | ✓ |  |
| 7 | FAMOUNT | FAMOUNT | decimal(23,10) | 23 | ✓ |  |

### 29. `TM_AR_ARCloudBillAmt` — TM_AR_ARCloudBillAmt(财务云应收应付数据表)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 自增长字段 | Int | - |  | PK |
| 2 | FType | 数据类型，为应付数据，还是应收数据 | int | - |  |  |
| 3 | FSETTLEORGID | 结算组织内码 | int | - |  |  |
| 4 | FPAYORGID | 收付组织内码 | int | - |  |  |
| 5 | FCONTACTType | 往来单位类型 | nvarchar(72) | 72 |  |  |
| 6 | FCONTACTUNIT | 客户内码、供应商内码 | int | - |  |  |
| 7 | FCURRENCYID | 币别 | int | - |  |  |
| 8 | FBILLNO | 单据号 | nvarchar(255) | 255 |  |  |
| 9 | FDate | 业务日期 | datetime | - |  |  |
| 10 | FENDDATE | 到期日 | datetime | - |  |  |
| 11 | FAr_TotalAmount | 总金额(只有应收款用) | decimal(23,10) | 23 |  |  |
| 12 | FAr_NoReAmount | 未收款金额(只有应收款用) | decimal(23,10) | 23 |  |  |
| 13 | FAr_DueAmount | 到期金额(只有应收款用) | decimal(23,10) | 23 |  |  |
| 14 | FAp_AppPayDATE | 申请付款日期（只有付款申请单用） | datetime | - |  |  |
| 15 | FAp_NoPayAmount | 未付款金额（只有付款申请单用） | decimal(23,10) | 23 |  |  |
| 16 | FAp_AppPayAmount | 申请付款金额（只有付款申请单用） | decimal(23,10) | 23 |  |  |

### 30. `TM_AR_DETAILRPT_DTL` — TM_AR_DETAILRPT_DTL（应收、应付明细表明细数据临时表）

- 字段 **51** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FFORMID | FFORMID | nvarchar(80) | 80 |  |  |
| 3 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 4 | FDATE | 业务日期 | datetime | - |  |  |
| 5 | FBUSINESSRANK | 业务排序 | int | - |  |  |
| 6 | FCONTACTUNITID | 往来单位ID | int | - |  |  |
| 7 | FCURRENCYFORID | 原币币别ID | int | - |  |  |
| 8 | FBUSINESSORGID | 业务组织ID | int | - |  |  |
| 9 | FSETTLEORGID | 结算组织ID | int | - |  |  |
| 10 | FRPORGID | 收付组织ID | int | - |  |  |
| 11 | FBUSINESSDEPTID | 业务部门ID | int | - |  |  |
| 12 | FBUSINESSGROUPID | 业务组ID | int | - |  |  |
| 13 | FBUSINESSERID | 业务员ID | int | - |  |  |
| 14 | FBUSINESSTYPEID | 业务描述ID | int | - |  |  |
| 15 | FBILLTYPEID | 单据类型GUID | nvarchar(40) | 40 |  |  |
| 16 | FAMOUNTFOR | 本期应收应付 | decimal(23,10) | 23 | ✓ |  |
| 17 | FHADIVAMOUNTFOR | 本期已开票金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FREALAMOUNTFOR | 本期实收实付 | decimal(23,10) | 23 | ✓ |  |
| 19 | FOFFAMOUNTFOR | 冲销额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FLEFTAMOUNTFOR | 余额 | decimal(23,10) | 23 | ✓ |  |
| 21 | FCURRENCYID | 本位币币别ID | int | - |  |  |
| 22 | FAMOUNT | 本期应收应付（本币） | decimal(23,10) | 23 | ✓ |  |
| 23 | FHADIVAMOUNT | 本期已开票金额（本币） | decimal(23,10) | 23 | ✓ |  |
| 24 | FREALAMOUNT | 本期应收实付（本币） | decimal(23,10) | 23 | ✓ |  |
| 25 | FOFFAMOUNT | 冲销额（本币） | decimal(23,10) | 23 | ✓ |  |
| 26 | FLEFTAMOUNT | 余额（本币） | decimal(23,10) | 23 | ✓ |  |
| 27 | FAMOUNTDIGITSFOR | 原币币别精度 | int | - |  |  |
| 28 | FAMOUNTDIGITS | 本位币币别精度 | int | - |  |  |
| 29 | FSETTLECURRENCYID | 收款（付款）币别ID | int | - |  |  |
| 30 | FREFUNDAMOUNTFOR | 收款（付款）币别金额 | decimal(23,10) | 23 | ✓ |  |
| 31 | FSEQ | 分录行 | int | - |  |  |
| 32 | FPRICEDIGITS | 单价精度 | int | - |  |  |
| 33 | FQTYDIGITS | 计量单位精度 | int | - |  |  |
| 34 | FENTRYID | 分录内码 | int | - |  | PK |
| 35 | FMATERIALID | 物料ID | int | - |  |  |
| 36 | FMATERIALNUMBER | 物料编号 | nvarchar(80) | 80 |  |  |
| 37 | FPAmountBegin | 开票明细&期初余额 | decimal(23,10) | 23 | ✓ |  |
| 38 | FPRECAMOUNT | 开票明细&本期应收金额 | decimal(23,10) | 23 | ✓ |  |
| 39 | FPPAMOUNT | 开票明细&本期开票金额 | decimal(23,10) | 23 | ✓ |  |
| 40 | FPLEFTAMOUNT | 开票明细&期末余额 | decimal(23,10) | 23 | ✓ |  |
| 41 | FOAmountBegin | 发出商品明细&期初余额 | decimal(23,10) | 23 | ✓ |  |
| 42 | FOInOutAmount | 发出商品明细&本期转入发出商品金额 | decimal(23,10) | 23 | ✓ |  |
| 43 | FOOutAMOUNT | 发出商品明细&本期转出发出商品金额 | decimal(23,10) | 23 | ✓ |  |
| 44 | FOLEFTAMOUNT | 发出商品明细&期末余额 | decimal(23,10) | 23 | ✓ |  |
| 45 | FQty | 计价数量 | decimal(23,10) | 23 | ✓ |  |
| 46 | FUnitName | 计价单位名称 | nvarchar(80) | 80 |  |  |
| 47 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 48 | FORDER | 订货方 | nvarchar(255) | 255 |  |  |
| 49 | FTRANSFER | 供货方 | nvarchar(255) | 255 |  |  |
| 50 | FSOURCEBILLNO | 源单单号 | nvarchar(2000) | 2000 |  |  |
| 51 | FSOURCEFORMID | 源单类型内码 | varchar(100) | 100 |  |  |

### 31. `TM_AR_DETAILRPT_SUM` — TM_AR_DETAILRPT_SUM（应收、应付明细表汇总数据临时表）

- 字段 **65** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FFORMID | FFORMID | nvarchar(80) | 80 |  |  |
| 3 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 4 | FDATE | 业务日期 | datetime | - |  |  |
| 5 | FBUSINESSRANK | 业务排序 | int | - |  |  |
| 6 | FCONTACTUNITTYPE | 往来单位类型 | nvarchar(30) | 30 |  |  |
| 7 | FCONTACTUNITID | 往来单位ID | int | - | ✓ |  |
| 8 | FCONTACTUNITNUMBER | 往来单位代码 | nvarchar(80) | 80 |  |  |
| 9 | FCONTACTUNITNAME | 往来单位名称 | nvarchar(255) | 255 |  |  |
| 10 | FCURRENCYFORNAME | 原币币别 | nvarchar(30) | 30 |  |  |
| 11 | FCURRENCYFORId | 原币币别ID | int | - |  |  |
| 12 | FBUSINESSORGID | 业务组织ID | int | - |  |  |
| 13 | FBUSINESSORGNAME | 业务组织 | nvarchar(255) | 255 |  |  |
| 14 | FSETTLEORGNAME | 结算组织 | nvarchar(255) | 255 |  |  |
| 15 | FSETTLEORGId | 结算组织ID | int | - |  |  |
| 16 | FRPORGID | 收付组织ID | int | - |  |  |
| 17 | FRPORGNAME | 收付组织 | nvarchar(255) | 255 |  |  |
| 18 | FBUSINESSDEPTID | 业务部门ID | int | - |  |  |
| 19 | FBUSINESSDEPTNAME | 业务部门 | nvarchar(255) | 255 |  |  |
| 20 | FBUSINESSGROUPID | 业务组ID | int | - |  |  |
| 21 | FBUSINESSGROUPNAME | 业务组 | nvarchar(100) | 100 |  |  |
| 22 | FBUSINESSERID | 业务员ID | int | - |  |  |
| 23 | FBUSINESSERNAME | 业务员 | nvarchar(100) | 100 |  |  |
| 24 | FBUSINESSDESP | 业务描述 | nvarchar(50) | 50 |  |  |
| 25 | FBILLTYPEID | 单据类型ID | nvarchar(40) | 40 |  |  |
| 26 | FBILLTYPENAME | 单据类型名称 | nvarchar(60) | 60 |  |  |
| 27 | FAMOUNTFOR | 本期应收应付 | decimal(23,10) | 23 | ✓ |  |
| 28 | FHADIVAMOUNTFOR | 本期已开票金额 | decimal(23,10) | 23 | ✓ |  |
| 29 | FREALAMOUNTFOR | 本期实收实付 | decimal(23,10) | 23 | ✓ |  |
| 30 | FOFFAMOUNTFOR | 冲销额 | decimal(23,10) | 23 | ✓ |  |
| 31 | FLEFTAMOUNTFOR | 余额 | decimal(23,10) | 23 | ✓ |  |
| 32 | FCURRENCYNAME | 本位币币别 | nvarchar(30) | 30 |  |  |
| 33 | FCURRENCYId | 本位币币别ID | int | - |  |  |
| 34 | FAMOUNT | 本期应收应付（本币） | decimal(23,10) | 23 | ✓ |  |
| 35 | FHADIVAMOUNT | 本期已开票金额（本币） | decimal(23,10) | 23 | ✓ |  |
| 36 | FREALAMOUNT | 本期实收实付（本币） | decimal(23,10) | 23 | ✓ |  |
| 37 | FOFFAMOUNT | 冲销额（本币） | decimal(23,10) | 23 | ✓ |  |
| 38 | FLEFTAMOUNT | 余额（本币） | decimal(23,10) | 23 | ✓ |  |
| 39 | FAMOUNTDIGITSFOR | 原币币别精度 | int | - |  |  |
| 40 | FAMOUNTDIGITS | 本位币币别精度 | int | - |  |  |
| 41 | FNOTETYPE | 标识 | int | - | ✓ |  |
| 42 | FDetailType | 类型 | int | - | ✓ |  |
| 43 | FCURRENCYRECNAME | 收款（付款）币别 | nvarchar(30) | 30 |  |  |
| 44 | FREFUNDAMOUNTFOR | 收款（付款）币别金额 | decimal(23,10) | 23 | ✓ |  |
| 45 | FPRICEDIGITS | 单价精度 | int | - |  |  |
| 46 | FQTYDIGITS | 计量单位精度 | int | - |  |  |
| 47 | FSEQ | 分录行 | int | - |  |  |
| 48 | FENTRYID | 分录内码 | int | - |  | PK |
| 49 | FMATERIALID | 物料ID | int | - |  |  |
| 50 | FMATERIALNUMBER | 物料编号 | nvarchar(80) | 80 |  |  |
| 51 | FPAmountBegin | 开票明细&期初余额 | decimal(23,10) | 23 | ✓ |  |
| 52 | FPRECAMOUNT | 开票明细&本期应收金额 | decimal(23,10) | 23 | ✓ |  |
| 53 | FPPAMOUNT | 开票明细&本期开票金额 | decimal(23,10) | 23 | ✓ |  |
| 54 | FPLEFTAMOUNT | 开票明细&期末余额 | decimal(23,10) | 23 | ✓ |  |
| 55 | FOAmountBegin | 发出商品明细&期初余额 | decimal(23,10) | 23 | ✓ |  |
| 56 | FOInOutAmount | 发出商品明细&本期转入发出商品金额 | decimal(23,10) | 23 | ✓ |  |
| 57 | FOOutAMOUNT | 发出商品明细&本期转出发出商品金额 | decimal(23,10) | 23 | ✓ |  |
| 58 | FOLEFTAMOUNT | 发出商品明细&期末余额 | decimal(23,10) | 23 | ✓ |  |
| 59 | FQty | 计价数量 | decimal(23,10) | 23 | ✓ |  |
| 60 | FUnitName | 计价单位名称 | nvarchar(80) | 80 |  |  |
| 61 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 62 | FORDER | 订货方 | nvarchar(255) | 255 |  |  |
| 63 | FTRANSFER | 供货方 | nvarchar(255) | 255 |  |  |
| 64 | FSOURCEBILLNO | 源单单号 | nvarchar(2000) | 2000 |  |  |
| 65 | FSOURCEFORMNAME | 源单类型名称 | nvarchar(255) | 255 |  |  |

### 32. `TM_AR_MATUREDDEBIT` — TM_AR_MATUREDDEBIT（应收到期债权表临时表）

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - |  | PK |
| 2 | FBillNo | 单据编号 | nvarchar(80) | 80 |  |  |
| 3 | FDate | 业务日期 | datetime | - |  |  |
| 4 | FEndDate | 到期日 | datetime | - |  |  |
| 5 | FFormId | FFormId | nvarchar(80) | 80 |  |  |
| 6 | FContactType | 往来单位类型 | nvarchar(80) | 80 |  |  |
| 7 | FContactUnitNumber | 往来单位编码 | nvarchar(80) | 80 |  |  |
| 8 | FContactUnit | 往来单位 | nvarchar(255) | 255 |  |  |
| 9 | FContactUnitID | 往来单位ID | int | - |  |  |
| 10 | FSaleDept | 销售部门 | nvarchar(255) | 255 |  |  |
| 11 | FCurrency | 币别 | nvarchar(255) | 255 |  |  |
| 12 | FBillType | 单据类型 | nvarchar(255) | 255 |  |  |
| 13 | FSaleGroup | 销售组 | nvarchar(255) | 255 |  |  |
| 14 | FSaler | 销售员 | nvarchar(255) | 255 |  |  |
| 15 | FSettleOrgName | 结算组织 | nvarchar(255) | 255 |  |  |
| 16 | FPayOrgName | 收付组织 | nvarchar(255) | 255 |  |  |
| 17 | FSaleOrg | 销售组织 | nvarchar(255) | 255 |  |  |
| 18 | FPayAmountFor | 原币金额 | decimal(23,10) | 23 |  |  |
| 19 | FPayAmount | 本位币金额 | decimal(23,10) | 23 |  |  |
| 20 | FBalanceFor | 原币余额 | decimal(23,10) | 23 |  |  |
| 21 | FBalance | 本位币余额 | decimal(23,10) | 23 |  |  |
| 22 | FDigitsFor | 原币金额小数位数 | int | - |  |  |
| 23 | FDigits | 本位币金额小数位数 | int | - |  |  |
| 24 | FMaturedDays | 过期天数 | int | - |  |  |
| 25 | FUnMaturedDays | 未过期天数 | int | - |  |  |
| 26 | FMainCurrency | 本位币 | nvarchar(255) | 255 |  |  |
| 27 | FREMARK | 备注 | nvarchar(255) | 255 |  |  |

### 33. `TM_AR_ORGENDDATE` — TM_AR_ORGENDDATE（结算组织最后结账日期）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSETTLEORGID | 结算组织ID | int | - | ✓ |  |
| 2 | FENDDATE | 最后结账日期 | datetime | - |  |  |
| 3 | FSysStartDate | 系统启用日期 | datetime | - |  |  |

### 34. `TM_AR_QutyCallBill` — TM_AR_QutyCallBill（应收应付调用核销信息表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - |  | PK |
| 2 | FFromId | 业务对象ID | varchar(36) | 36 |  |  |

### 35. `TM_AR_RecPayableMatchLink` — TM_AR_RecPayableMatchLink（应收应付订单核销关系表）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - |  | PK |
| 2 | FEntryId | 分录内码 | int | - |  |  |
| 3 | FSBILLID | 源单内码 | int | - |  |  |

### 36. `TM_AR_ReceivableMatchPayRec` — TM_AR_ReceivableMatchPayRec（应收单核销预收预付表）

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - |  | PK |

### 37. `TM_AR_SALEAMOUNT` — TM_AR_SALEAMOUNT（结账更新应收余额表）

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FStartDate | 结账开始时间 | datetime | - |  |  |
| 2 | FEndDate | 结账结束时间 | datetime | - |  |  |
| 3 | FBillTypeID | 单据类型 | varchar(100) | 100 |  |  |
| 4 | FContactUnitType | 往来单位类型 | varchar(36) | 36 |  |  |
| 5 | FContactUnit | 往来单位 | int | - |  |  |
| 6 | FCurrencyID | 币别 | int | - |  |  |
| 7 | FStandCurrID | 本位币 | int | - |  |  |
| 8 | FSaleOrgID | 销售组织 | int | - |  |  |
| 9 | FSettleOrgID | 结算组织 | int | - |  |  |
| 10 | FPayOrgId | 收付组织 | int | - |  |  |
| 11 | FSaleDeptID | 销售部门 | int | - |  |  |
| 12 | FSaleGroupID | 销售组 | int | - |  |  |
| 13 | FSaleerID | 销售员 | int | - |  |  |
| 14 | FACCOUNTSYSTEM | 核算体系 | int | - |  |  |
| 15 | FDebitFor | 本期借方金额 | decimal(23,10) | 23 |  |  |
| 16 | FCredit | 本期贷方金额本位币 | decimal(23,10) | 23 |  |  |
| 17 | FCreditFor | 本期贷方金额 | decimal(23,10) | 23 |  |  |
| 18 | FDebit | 本期借方金额本位币 | decimal(23,10) | 23 |  |  |
| 19 | FSETACCOUNTTYPE | 立账类型 | char(1) | 1 | ✓ |  |

### 38. `TM_AR_TraceReport` — TM_AR_TraceReport(应收单跟踪表)

- 字段 **45** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 应收单分录ID | int | - |  | PK |
| 2 | FID | FID | int | - |  | PK |
| 3 | FENSEQ | 序号 | int | - |  |  |
| 4 | FSRECEIVEBILLNO | 应收单编号 | nvarchar(100) | 100 |  |  |
| 5 | FCUSTOMERNAME | 客户名称 | nvarchar(255) | 255 |  |  |
| 6 | FSALEDEPTNAME | 销售部门名称 | nvarchar(255) | 255 |  |  |
| 7 | FSALEGROUPNAME | 销售组名称 | nvarchar(255) | 255 |  |  |
| 8 | FSALERNAME | 销售员名称 | nvarchar(255) | 255 |  |  |
| 9 | FCURRENCYID | 币别内码 | int | - |  |  |
| 10 | FCURRENCYNAME | 币别 | nvarchar(80) | 80 |  |  |
| 11 | FDATE | 业务日期 | DATETIME | - |  |  |
| 12 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 13 | FMATERIALNUMBER | 物料编码 | nvarchar(100) | 100 |  |  |
| 14 | FMATERIALID | 物料ID | int | - |  |  |
| 15 | FPRICEQTY | 数量 | decimal(23,10) | 23 |  |  |
| 16 | FALLAMOUNTFOR | 价税合计 | decimal(23,10) | 23 |  |  |
| 17 | FBUYIVQTY | 销售发票数量 | decimal(23,10) | 23 |  |  |
| 18 | FIVALLAMOUNTFOR | 销售发票价税合计 | decimal(23,10) | 23 |  |  |
| 19 | FORDERNAME | 订货方名称 | nvarchar(255) | 255 |  |  |
| 20 | FORDERBILLNO | 销售订单编号 | nvarchar(100) | 100 |  |  |
| 21 | FORDERBILLID | 销售订单内码 | int | - |  |  |
| 22 | FTRANSFERNAME | 供货方名称 | nvarchar(255) | 255 |  |  |
| 23 | FOUTBILLNO | 出库单编码 | nvarchar(100) | 100 |  |  |
| 24 | FMRBBILLNO | 退货单编码 | nvarchar(100) | 100 |  |  |
| 25 | FIVBILLNO | 发票编码 | nvarchar(100) | 100 |  |  |
| 26 | FIVQTY | 发票数量 | decimal(23,10) | 23 |  |  |
| 27 | FIVAMOUNT | 发票金额 | decimal(23,10) | 23 |  |  |
| 28 | FSPECIALQTY | 特殊处理数量 | decimal(23,10) | 23 |  |  |
| 29 | FPAYORGNAME | 收付组织名称 | nvarchar(255) | 255 |  |  |
| 30 | FRECEIVEBILLNO | 收款单编号 | nvarchar(100) | 100 |  |  |
| 31 | FCHARGENAME | 收款方 | nvarchar(255) | 255 |  |  |
| 32 | FREAMOUNT | 收款金额 | decimal(23,10) | 23 |  |  |
| 33 | FSPECIALAMOUNTFOR | 特殊处理金额 | decimal(23,10) | 23 |  |  |
| 34 | FREFORMID | 收款款单FORMID | nvarchar(100) | 100 |  |  |
| 35 | FSBILLNO | 收款单对应的应收单编号 | nvarchar(100) | 100 |  |  |
| 36 | FUNITID | 单位 | int | - |  |  |
| 37 | FBASICUNITID | 基本单位 | int | - |  |  |
| 38 | FAmountDecimal | 精度控制字段 | int | - |  |  |
| 39 | FQTYDECIMAL | 精度 | int | - |  |  |
| 40 | FReAmountDecimal | 收款信息的精度 | int | - |  |  |
| 41 | FTableType | 表标识 | char(1) | 1 | ✓ |  |
| 42 | FCURRENCYRECNAME | 收款币别 | nvarchar(100) | 100 |  |  |
| 43 | FREFUNDAMOUNTFOR | 收款币别金额 | decimal(23,10) | 23 | ✓ |  |
| 44 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 45 | FHADIVNOTRECAMOUNT | 已开票未收款金额 | decimal(23,10) | 23 |  |  |

### 39. `TM_AR_TraceReportIvMatch` — TM_AR_TraceReportIvMatch(应收跟踪表中用到的存放发票关系数据表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSENTRYID | 应收单分录ID | int | - |  |  |
| 2 | FTENTRYID | 发票分录ID | int | - |  |  |
| 3 | FIVBILLNO | 发票编号 | nvarchar(100) | 100 |  |  |
| 4 | FIVQTY | 发票数量 | decimal(23,10) | 23 |  |  |
| 5 | FIVAMOUNT | 发票金额 | decimal(23,10) | 23 |  |  |
| 6 | FWRITEOFFQTY | 特殊处理数量 | decimal(23,10) | 23 |  |  |

### 40. `TM_AR_TraceReportOutStock` — TM_AR_TraceReportOutStock(应收单跟踪表应收单-出库单用)

- 字段 **45** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 应收单分录ID | int | - |  | PK |
| 2 | FID | FID | int | - |  | PK |
| 3 | FENSEQ | 序号 | int | - |  |  |
| 4 | FSRECEIVEBILLNO | 应收单编号 | nvarchar(100) | 100 |  |  |
| 5 | FCUSTOMERNAME | 客户名称 | nvarchar(255) | 255 |  |  |
| 6 | FSALEDEPTNAME | 销售部门名称 | nvarchar(255) | 255 |  |  |
| 7 | FSALEGROUPNAME | 销售组名称 | nvarchar(255) | 255 |  |  |
| 8 | FSALERNAME | 销售员名称 | nvarchar(255) | 255 |  |  |
| 9 | FCURRENCYID | 币别内码 | int | - |  |  |
| 10 | FCURRENCYNAME | 币别 | nvarchar(80) | 80 |  |  |
| 11 | FDATE | 业务日期 | DATETIME | - |  |  |
| 12 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 13 | FMATERIALNUMBER | 物料编码 | nvarchar(100) | 100 |  |  |
| 14 | FMATERIALID | 物料ID | int | - |  |  |
| 15 | FPRICEQTY | 数量 | decimal(23,10) | 23 |  |  |
| 16 | FALLAMOUNTFOR | 价税合计 | decimal(23,10) | 23 |  |  |
| 17 | FBUYIVQTY | 销售发票数量 | decimal(23,10) | 23 |  |  |
| 18 | FIVALLAMOUNTFOR | 销售发票价税合计 | decimal(23,10) | 23 |  |  |
| 19 | FORDERNAME | 订货方名称 | nvarchar(255) | 255 |  |  |
| 20 | FORDERBILLNO | 销售订单编号 | nvarchar(100) | 100 |  |  |
| 21 | FORDERBILLID | 销售订单内码 | int | - |  |  |
| 22 | FTRANSFERNAME | 供货方名称 | nvarchar(255) | 255 |  |  |
| 23 | FOUTBILLNO | 出库单编码 | nvarchar(100) | 100 |  |  |
| 24 | FMRBBILLNO | 退货单编码 | nvarchar(100) | 100 |  |  |
| 25 | FIVBILLNO | 发票编码 | nvarchar(100) | 100 |  |  |
| 26 | FIVQTY | 发票数量 | decimal(23,10) | 23 |  |  |
| 27 | FIVAMOUNT | 发票金额 | decimal(23,10) | 23 |  |  |
| 28 | FSPECIALQTY | 特殊处理数量 | decimal(23,10) | 23 |  |  |
| 29 | FPAYORGNAME | 收付组织名称 | nvarchar(255) | 255 |  |  |
| 30 | FRECEIVEBILLNO | 收款单编号 | nvarchar(100) | 100 |  |  |
| 31 | FCHARGENAME | 收款方 | nvarchar(255) | 255 |  |  |
| 32 | FREAMOUNT | 收款金额 | decimal(23,10) | 23 |  |  |
| 33 | FSPECIALAMOUNTFOR | 特殊处理金额 | decimal(23,10) | 23 |  |  |
| 34 | FREFORMID | 收款款单FORMID | nvarchar(100) | 100 |  |  |
| 35 | FSBILLNO | 收款单对应的应收单编号 | nvarchar(100) | 100 |  |  |
| 36 | FUNITID | 单位 | int | - |  |  |
| 37 | FBASICUNITID | 基本单位 | int | - |  |  |
| 38 | FAmountDecimal | 精度控制字段 | int | - |  |  |
| 39 | FQTYDECIMAL | 精度 | int | - |  |  |
| 40 | FReAmountDecimal | 收款信息的精度 | int | - |  |  |
| 41 | FTableType | 表标识 | char(1) | 1 | ✓ |  |
| 42 | FCURRENCYRECNAME | 收款币别 | nvarchar(100) | 100 |  |  |
| 43 | FREFUNDAMOUNTFOR | 收款币别金额 | decimal(23,10) | 23 | ✓ |  |
| 44 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 45 | FHADIVNOTRECAMOUNT | 已开票未收款金额 | decimal(23,10) | 23 |  |  |

### 41. `TM_AR_TraceReportReMatch` — TM_AR_TraceReportReMatch(应收跟踪表中用到的存放付款关系数据表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRESEQ | 序号 | int | - |  |  |
| 2 | FSENTRYID | 应收单分录ID | int | - |  |  |
| 3 | FTENTRYID | 收款单分录ID | int | - |  |  |
| 4 | FREBILLNO | 收款单编号 | nvarchar(100) | 100 |  |  |
| 5 | FCHARGENAME | 收款方 | nvarchar(255) | 255 |  |  |
| 6 | FREAMOUNT | 收款金额 | decimal(23,10) | 23 |  |  |
| 7 | FSPECIALAMOUNTFOR | 特殊处理金额 | decimal(23,10) | 23 |  |  |
| 8 | FREFORMID | 收款单FORMID | nvarchar(100) | 100 |  |  |
| 9 | FSBILLID | 应收单内码 | int | - |  |  |
| 10 | FPAYORGNAME | 收付组织 | nvarchar(255) | 255 |  |  |
| 11 | FSBILLNO | 应收单编号 | nvarchar(100) | 100 |  |  |
| 12 | FAmountDecimal | 金额控制字段 | int | - |  |  |
| 13 | FTableType | 表类型 | char(1) | 1 | ✓ |  |
| 14 | FRERATE | 结算币别汇率 | decimal(23,10) | 23 |  |  |
| 15 | FREFUNDRATE | 收款币别汇率 | decimal(23,10) | 23 |  |  |
| 16 | FCURRENCYRECNAME | 收款币别 | nvarchar(100) | 100 |  |  |
| 17 | FREFUNDAMOUNTFOR | 收款币别金额 | decimal(23,10) | 23 | ✓ |  |

### 42. `TM_CN_AmountForCloseUnClose` — TM_CN_AmountForCloseUnClose（结账反结账的余额临时表）

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCurrencyID | 币别 | int | - |  |  |
| 2 | FCurrencyLocID | 本位币 | int | - |  |  |
| 3 | FBankAcntID | 银行账号 | int | - |  |  |
| 4 | FSettleOrgID | 结算组织 | int | - |  |  |
| 5 | FINNERACCOUNTID | 内部账号 | int | - |  |  |
| 6 | FPAYORGID | 收付款组织 | int | - |  |  |
| 7 | FDate | 日期 | datetime | - |  |  |
| 8 | FAmount | 本期余额 | decimal(23,10) | 23 |  |  |
| 9 | FAmountLoc | 本期余额本位币 | decimal(23,10) | 23 |  |  |
| 10 | FYearDebitAmount | 本年收入累计 | decimal(23,10) | 23 |  |  |
| 11 | FYearDebitAmountLoc | 本年收入累计本位币 | decimal(23,10) | 23 |  |  |
| 12 | FYearCreditAmount | 本年支出累计 | decimal(23,10) | 23 |  |  |
| 13 | FYearCreditAmountLoc | 本年支出累计本位币 | decimal(23,10) | 23 |  |  |
| 14 | FExchangeRate | 汇率 | decimal(23,10) | 23 |  |  |
| 15 | FAmountDecimal | 精度 | int | - |  |  |
| 16 | FIsBusinessBill | 是否业务数据 | int | - |  |  |

### 43. `TM_CN_BANKCASHFLOW` — TM_CN_BANKCASHFLOW（网银流水）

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

### 44. `TM_CN_BILLRECEXCREPORT` — TM_CN_BILLRECEXCREPORT（应收票据执行明细）

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRECORGID | 收款组织 | int | - |  |  |
| 2 | FRECORG_N | 收款组织名称 | nvarchar(255) | 255 |  |  |
| 3 | FCONTACTUNITTYPE_N | 往来单位类型 | nvarchar(100) | 100 |  |  |
| 4 | FCONTACTUNIT | 往来单位内码 | nvarchar(100) | 100 |  |  |
| 5 | FCONTACTUNIT_N | 往来单位名称 | nvarchar(255) | 255 |  |  |
| 6 | FBILLNUMBER | 票据号 | nvarchar(100) | 100 |  |  |
| 7 | FPARAMOUNTFOR | 票据金额 | decimal(23,10) | 23 |  |  |
| 8 | FRECAMOUNTFOR | 收款金额 | decimal(23,10) | 23 |  |  |
| 9 | FSETTLESTATUS | 结算状态 | int | - |  |  |
| 10 | FSETTLETYPE | 业务操作类型 | int | - |  |  |
| 11 | FBillNo | 单据编号 | nvarchar(160) | 160 |  |  |
| 12 | FDate | 业务日期 | datetime | - |  |  |
| 13 | FREALRECAMOUNT | 实收金额 | decimal(23,10) | 23 |  |  |
| 14 | FENDORSEAMOUNT | 背书金额 | decimal(23,10) | 23 |  |  |
| 15 | FENDORSERETAMOUNT | 背书退回金额 | decimal(23,10) | 23 |  |  |
| 16 | FRETURNBILLAMOUNT | 退票金额 | decimal(23,10) | 23 |  |  |
| 17 | FRELATEDBILLID | 关联往来单据 | nvarchar(100) | 100 |  |  |
| 18 | FENDORSETYPE | 背书类型 | nvarchar(20) | 20 |  |  |
| 19 | FCURRENCY_E | 币别 | nvarchar(20) | 20 |  |  |
| 20 | FAMOUNTDIGITS | 币别精度 | int | - |  |  |
| 21 | FRECBILLLDATE | 收票日 | datetime | - |  |  |
| 22 | FDUEDATE | 到期日 | datetime | - |  |  |

### 45. `TM_CN_BILLRECREPORT` — TM_CN_BILLRECREPORT（应收票据使用流水）

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDATE | 业务日期 | datetime | - |  |  |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 3 | FBILLNO | 单据编码 | nvarchar(30) | 30 |  |  |
| 4 | FBILLNUMBER | 票据号 | nvarchar(80) | 80 |  |  |
| 5 | FInAmount | 增加金额 | decimal(23,10) | 23 |  |  |
| 6 | FOutAmount | 已经金额 | decimal(23,10) | 23 |  |  |
| 7 | FLeftAmount | 可用余额 | decimal(23,10) | 23 | ✓ |  |
| 8 | Flag | 标志 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |

### 46. `TM_CN_BankAcntCheck` — TM_CN_BankAcntCheck（银行对账单数据临时表）

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntLevel | 存款级次 | int | - |  |  |
| 2 | FBankItemSeq | 行号 | int | - |  |  |
| 3 | FBankAcntLevel | 对账级次 | int | - |  |  |
| 4 | FBankItem | 对账项目 | varchar(80) | 80 |  |  |
| 5 | FBankBillNo | 对账单据编码 | varchar(80) | 80 |  |  |
| 6 | FBankSeq | 对账单行号 | varchar(30) | 30 |  |  |
| 7 | FBankExplan | 对账单摘要 | varchar(225) | 225 |  |  |
| 8 | FBankSettleNo | 对账单结算号 | varchar(80) | 80 |  |  |
| 9 | FBankDate | 对账单日期 | varchar(30) | 30 |  |  |
| 10 | FBankAmount | 对账单金额 | decimal(23,10) | 23 |  |  |
| 11 | FDigits | 金额字段 | int | - |  |  |
| 12 | FBankBillID | 对账单据内码 | int | - |  |  |
| 13 | FBankFormID | 对账单据ID | varchar(50) | 50 |  |  |

### 47. `TM_CN_BankBalance` — TM_CN_BankBalance（企业银行存款数据临时表）

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntLevel | 存款级次 | int | - |  |  |
| 2 | FEntItemSeq | 行号 | int | - |  |  |
| 3 | FBankAcntLevel | 对账级次 | int | - |  |  |
| 4 | FEntItem | 存款项目 | varchar(80) | 80 |  |  |
| 5 | FEntBillNo | 单据编码 | varchar(80) | 80 |  |  |
| 6 | FEntSeq | 存款行号 | varchar(30) | 30 |  |  |
| 7 | FEntExplan | 存款摘要 | varchar(225) | 225 |  |  |
| 8 | FEntSettleNo | 存款结算号 | varchar(80) | 80 |  |  |
| 9 | FEntDate | 存款日期 | varchar(30) | 30 |  |  |
| 10 | FEntAmount | 存款金额 | decimal(23,10) | 23 |  |  |
| 11 | FDigits | 金额字段 | int | - |  |  |
| 12 | FEntBillID | 单据内码 | int | - |  |  |
| 13 | FEntFormID | 单据ID | varchar(50) | 50 |  |  |

### 48. `TM_CN_BankTransBillData` — TM_CN_BankTransBillData（银行流水账临时表）

- 字段 **43** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLIDKEY | 单据内码标识 | int | - |  |  |
| 2 | FBILLNOKEY | 单据编码标识 | varchar(100) | 100 |  |  |
| 3 | FCURRENCYIDKEY | 币别标识 | int | - |  |  |
| 4 | FDATEKEY | 日期标识 | datetime | - |  |  |
| 5 | FAPPROVEDATEKEY | 审核日期标识 | datetime | - |  |  |
| 6 | FENTRYIDKEY | 分录内码标识 | int | - |  |  |
| 7 | FPAYORGIDKEY | 收付组织标识 | int | - |  |  |
| 8 | FBANKACNTIDKEY | 银行账号标识 | int | - |  |  |
| 9 | FBANKIDKEY | 银行标识 | int | - |  |  |
| 10 | FBILLSEQKEY | 分录序号标识 | int | - |  |  |
| 11 | FCREDITAMOUNTKEY | 借方金额标识 | decimal(23,10) | 23 |  |  |
| 12 | FDEBITAMOUNTKEY | 贷方金额标识 | decimal(23,10) | 23 |  |  |
| 13 | FSETTLETYPEIDKEY | 结算方式标识 | int | - |  |  |
| 14 | FCREATORIDKEY | 创建组织标识 | int | - |  |  |
| 15 | FAPPROVERIDKEY | 审核人标识 | int | - |  |  |
| 16 | FCONTACTUNITTYPEKEY | 往来单位类型标识 | varchar(36) | 36 |  |  |
| 17 | FCONTACTUNITKEY | 往来单位标识 | int | - |  |  |
| 18 | FPURPOSEIDKEY | 收付款用途标识 | int | - |  |  |
| 19 | FBILLFORMID | 单据标识 | varchar(30) | 30 |  |  |
| 20 | FBLENDKEY | 勾兑标识 | varchar(30) | 30 |  |  |
| 21 | FBILLTYPEIDKEY | 单据类型标识 | varchar(50) | 50 |  |  |
| 22 | FEXPLANATIONKEY | 摘要标识 | varchar(500) | 500 |  |  |
| 23 | FOPPOSITEBANKACNTNOKEY | 对方银行账号 | varchar(50) | 50 |  |  |
| 24 | FOPPOSITECCOUNTNAMEKEY | 对方银行账号名称 | varchar(100) | 100 |  |  |
| 25 | FOPPOSITEBANKNAMEKEY | 对方银行名称 | varchar(500) | 500 |  |  |
| 26 | FSETTLENOKEY | 结算号 | varchar(500) | 500 |  |  |
| 27 | FDOCUMENTSTATUSKEY | 单据状态标识 | varchar(1) | 1 |  |  |
| 28 | FFLAG | 存取标识 | varchar(10) | 10 |  |  |
| 29 | FTYPE | 现金业务分类 | varchar(30) | 30 |  |  |
| 30 | KEY_FBLENDFIELD | 勾兑字段标识 | varchar(30) | 30 |  |  |
| 31 | FBANKACNTMASTERID | 对方银行账号主内码 | int | - |  |  |
| 32 | FAMOUNT | 金额 | decimal(23,10) | 23 |  |  |
| 33 | FLOCALCURRENCYIDKEY | 本位币 | int | - |  |  |
| 34 | FEXCHANGERATEKEY | 汇率 | decimal(23,10) | 23 |  |  |
| 35 | FAMOUNT_LC | 金额本位币字段 | decimal(23,10) | 23 |  |  |
| 36 | KEY_FCREDITAMOUNT_LCKEY | 贷方本位币 | decimal(23,10) | 23 |  |  |
| 37 | KEY_FDEBITAMOUNT_LCKEY | 借方本位币 | decimal(23,10) | 23 |  |  |
| 38 | KEY_FAMOUNTDECIMAL | 本位币精度 | int | - |  |  |
| 39 | FBLENDDATEKEY | 勾兑日期标识 | datetime | - |  |  |
| 40 | FSETTLEORGIDKEY | 结算组织标识 | int | - |  |  |
| 41 | FINNERACCOUNTIDKEY | 内部账号 | int | - |  |  |
| 42 | FINACCTMASTERID | 内部账号主内码 | int | - |  |  |
| 43 | FENDDATE | 结账日期 | datetime | - |  |  |

### 49. `TM_CN_DailyReportBase` — TM_CN_DailyReportBase（日记报表类临时表）

- 字段 **29** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRowTypeName | 行类名 | varchar(255) | 255 |  |  |
| 2 | FRowType | 行类 | int | - |  |  |
| 3 | FBankAcctId | 银行账户内码 | varchar(1000) | 1000 |  |  |
| 4 | FBankAcctName | 银行账户名称 | varchar(1000) | 1000 |  |  |
| 5 | FMasterId | 父类ID | int | - |  |  |
| 6 | FInnerAcctId | 内部账户 | varchar(255) | 255 |  |  |
| 7 | FInAcctMasterID | 内部账户父类ID | int | - |  |  |
| 8 | FDate | 日期 | varchar(30) | 30 |  |  |
| 9 | FCreateDate | 创建日期 | varchar(30) | 30 |  |  |
| 10 | FSTARTDATEHIDE | 起始日期（隐藏） | varchar(30) | 30 |  |  |
| 11 | FENDDATEHIDE | 截止日期（隐藏） | varchar(30) | 30 |  |  |
| 12 | FForCurrencyId | 币别 | int | - |  |  |
| 13 | FForLastBal | 期初余额 | decimal(23, 10) | 23 |  |  |
| 14 | FForTodayIn | 收入金额 | decimal(23, 10) | 23 |  |  |
| 15 | FForTodayOut | 支出金额 | decimal(23, 10) | 23 |  |  |
| 16 | FForTodayBal | 余额 | decimal(23, 10) | 23 |  |  |
| 17 | FLocalCurrencyId | 本位币 | int | - |  |  |
| 18 | FLocalLastBal | 本位币期初余额 | decimal(23, 10) | 23 |  |  |
| 19 | FLocalTodayIn | 本位币收入金额 | decimal(23, 10) | 23 |  |  |
| 20 | FLocalTodayOut | 本位币支出金额 | decimal(23, 10) | 23 |  |  |
| 21 | FLocalTodayBal | 本位币余额 | decimal(23, 10) | 23 |  |  |
| 22 | FInCount | 转入次数 | int | - |  |  |
| 23 | FOutCount | 转出次数 | int | - |  |  |
| 24 | FForDigits | 精度 | int | - |  |  |
| 25 | FLocalDigits | 本位币精度 | int | - |  |  |
| 26 | FNeedDate | 需要日期 | int | - |  |  |
| 27 | FDetailReportFormId | 明细报表ID | varchar(255) | 255 |  |  |
| 28 | FPayOrgId | 付款组织 | int | - |  |  |
| 29 | FBankAcctNo | 银行账户编码 | varchar(1000) | 1000 |  |  |

### 50. `TM_CN_DetailReportBase` — TM_CN_DetailReportBase（明细报表类临时表）

- 字段 **36** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSeq | 行号 | int | - |  |  |
| 2 | FBillID | 单据ID | int | - |  |  |
| 3 | FFormID | 表单ID | varchar(50) | 50 |  |  |
| 4 | FEntryID | 明细ID | int | - |  |  |
| 5 | FRowType | 行类型 | int | - |  |  |
| 6 | FBankAcctId | 银行账户 | int | - |  |  |
| 7 | FInnerAcctId | 内部账户 | int | - |  |  |
| 8 | FBillNo | 单据编号 | varchar(50) | 50 |  |  |
| 9 | FDesc | 摘要 | varchar(225) | 225 |  |  |
| 10 | FUser | 用户 | int | - |  |  |
| 11 | FDateDisplay | 显示日期 | varchar(225) | 225 |  |  |
| 12 | FDate | 日期 | datetime | - |  |  |
| 13 | FCreateDate | 创建日期 | datetime | - |  |  |
| 14 | FForCurrencyId | 币别 | int | - |  |  |
| 15 | FForTodayIn | 收入金额 | decimal(23, 10) | 23 |  |  |
| 16 | FForTodayOut | 支出金额 | decimal(23, 10) | 23 |  |  |
| 17 | FForTodayBal | 余额 | decimal(23, 10) | 23 |  |  |
| 18 | FLocalCurrencyId | 本位币 | int | - |  |  |
| 19 | FLocalTodayIn | 本位币收入金额 | decimal(23, 10) | 23 |  |  |
| 20 | FLocalTodayOut | 本位币支出金额 | decimal(23, 10) | 23 |  |  |
| 21 | FLocalTodayBal | 本位币余额 | decimal(23, 10) | 23 |  |  |
| 22 | FForDigits | 精度 | int | - |  |  |
| 23 | FLocalDigits | 本位币精度 | int | - |  |  |
| 24 | FNeedDate | 需要日期 | int | - |  |  |
| 25 | FNeedContext | 需要上下文 | int | - |  |  |
| 26 | FAuditorId | 审核人 | int | - |  |  |
| 27 | FSettleNo | 结算号 | varchar(255) | 255 |  |  |
| 28 | FSettleTypeId | 结算方式 | int | - |  |  |
| 29 | FBillEntryId | 单据分录ID | int | - |  |  |
| 30 | FVchGroupName | 凭证组名称 | varchar(50) | 50 |  |  |
| 31 | FVchID | 凭证ID | int | - |  |  |
| 32 | FContactUnitType | 往来组织类型 | varchar(36) | 36 |  |  |
| 33 | FContactUnit | 往来组织 | int | - |  |  |
| 34 | FPurposeID | 收付组织 | int | - |  |  |
| 35 | FPayOrgId | 付款组织 | int | - |  |  |
| 36 | FBlend | 勾兑 | char(1) | 1 |  |  |

### 51. `TM_CN_DetailSeqReportBase` — TM_CN_DetailSeqReportBase（明细序列报表类临时表）

- 字段 **36** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSeq | 行号 | int | - |  |  |
| 2 | FBillID | 单据ID | int | - |  |  |
| 3 | FFormID | 表单ID | varchar(50) | 50 |  |  |
| 4 | FEntryID | 明细ID | int | - |  |  |
| 5 | FRowType | 行类型 | int | - |  |  |
| 6 | FBankAcctId | 银行账户 | int | - |  |  |
| 7 | FInnerAcctId | 内部账户 | int | - |  |  |
| 8 | FBillNo | 单据编号 | varchar(50) | 50 |  |  |
| 9 | FDesc | 摘要 | varchar(225) | 225 |  |  |
| 10 | FUser | 用户 | int | - |  |  |
| 11 | FDateDisplay | 显示日期 | varchar(225) | 225 |  |  |
| 12 | FDate | 日期 | datetime | - |  |  |
| 13 | FCreateDate | 创建日期 | datetime | - |  |  |
| 14 | FForCurrencyId | 币别 | int | - |  |  |
| 15 | FForTodayIn | 收入金额 | decimal(23, 10) | 23 |  |  |
| 16 | FForTodayOut | 支出金额 | decimal(23, 10) | 23 |  |  |
| 17 | FForTodayBal | 余额 | decimal(23, 10) | 23 |  |  |
| 18 | FLocalCurrencyId | 本位币 | int | - |  |  |
| 19 | FLocalTodayIn | 本位币收入金额 | decimal(23, 10) | 23 |  |  |
| 20 | FLocalTodayOut | 本位币支出金额 | decimal(23, 10) | 23 |  |  |
| 21 | FLocalTodayBal | 本位币余额 | decimal(23, 10) | 23 |  |  |
| 22 | FForDigits | 精度 | int | - |  |  |
| 23 | FLocalDigits | 本位币精度 | int | - |  |  |
| 24 | FNeedDate | 需要日期 | int | - |  |  |
| 25 | FNeedContext | 需要上下文 | int | - |  |  |
| 26 | FAuditorId | 审核人 | int | - |  |  |
| 27 | FSettleNo | 结算号 | varchar(255) | 255 |  |  |
| 28 | FSettleTypeId | 结算方式 | int | - |  |  |
| 29 | FBillEntryId | 单据分录ID | int | - |  |  |
| 30 | FVchGroupName | 凭证组名称 | varchar(50) | 50 |  |  |
| 31 | FVchID | 凭证 | int | - |  |  |
| 32 | FContactUnitType | 往来组织类型 | varchar(36) | 36 |  |  |
| 33 | FContactUnit | 往来组织 | int | - |  |  |
| 34 | FPurposeID | 收付组织 | int | - |  |  |
| 35 | FPayOrgId | 付款组织 | int | - |  |  |
| 36 | FBlend | 勾兑 | char(1) | 1 |  |  |

### 52. `TM_CN_EndInnerBank` — TM_CN_EndInnerBank（出纳内部账户余额临时表）

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCurrencyID | 币别 | int | - |  |  |
| 2 | FCurrencyLocID | 本位币 | int | - |  |  |
| 3 | FBankAcntID | 银行账号 | int | - |  |  |
| 4 | FSettleOrgID | 结算组织 | int | - |  |  |
| 5 | FINNERACCOUNTID | 内部账户 | int | - |  |  |
| 6 | FPAYORGID | 收付款组织 | int | - |  |  |
| 7 | FDate | 日期 | datetime | - |  |  |
| 8 | FAmount | 本期余额 | decimal(23,10) | 23 |  |  |
| 9 | FAmountLoc | 本期余额本位币 | decimal(23,10) | 23 |  |  |
| 10 | FYearDebitAmount | 本年收入累计 | decimal(23,10) | 23 |  |  |
| 11 | FYearDebitAmountLoc | 本年收入累计本位币 | decimal(23,10) | 23 |  |  |
| 12 | FYearCreditAmount | 本年支出累计 | decimal(23,10) | 23 |  |  |
| 13 | FYearCreditAmountLoc | 本年支出累计本位币 | decimal(23,10) | 23 |  |  |
| 14 | FExchangeRate | 汇率 | decimal(23,10) | 23 |  |  |
| 15 | FAmountDecimal | 精度 | int | - |  |  |
| 16 | FIsBusinessBill | 是否业务数据 | int | - |  |  |

### 53. `TM_CN_EntBankSum` — TM_CN_EntBankSum（汇总数据临时表）

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntLevel | 企业方级次 | int | - |  |  |
| 2 | FEntBillID | 企业方单据内码 | int | - |  |  |
| 3 | FEntItemSeq | 企业方行号 | int | - |  |  |
| 4 | FEntItem | 企业方存款项目 | varchar(80) | 80 |  |  |
| 5 | FEntBillNo | 企业方单据编码 | varchar(80) | 80 |  |  |
| 6 | FEntSettleNo | 企业方存款结算号 | varchar(80) | 80 |  |  |
| 7 | FEntSeq | 企业方存款项目行号 | varchar(30) | 30 |  |  |
| 8 | FEntDate | 企业方存款日期 | varchar(30) | 30 |  |  |
| 9 | FEntFormID | 企业方单据标示 | varchar(50) | 50 |  |  |
| 10 | FEntExplan | 企业方存款摘要 | varchar(255) | 255 |  |  |
| 11 | FEntAmount | 企业方存款余额 | decimal(23,10) | 23 |  |  |
| 12 | FBankAcntLevel | 银行对账单级次 | int | - |  |  |
| 13 | FBankBillID | 银行对账单单据内码 | int | - |  |  |
| 14 | FBankItemSeq | 银行对账单行号 | int | - |  |  |
| 15 | FBankItem | 银行对账单项目 | varchar(80) | 80 |  |  |
| 16 | FBankBillNo | 银行对账单单据编号 | varchar(80) | 80 |  |  |
| 17 | FBankSettleNo | 银行对账单结算号 | varchar(80) | 80 |  |  |
| 18 | FBankSeq | 银行对账单项目行号 | varchar(30) | 30 |  |  |
| 19 | FBankDate | 银行对账单日期 | varchar(30) | 30 |  |  |
| 20 | FBankFormID | 银行对账单标识 | varchar(50) | 50 |  |  |
| 21 | FBankExplan | 银行对账单摘要 | varchar(255) | 255 |  |  |
| 22 | FBankAmount | 银行对账单余额 | decimal(23,10) | 23 |  |  |
| 23 | FDigits | 金额 | int | - |  |  |
| 24 | FIdentityID | 表内码 | int | - |  |  |

### 54. `TM_CN_FinalReconReport` — TM_CN_FinalReconReport（出纳对账报表临时表）

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FNum | 序号 | int | - |  |  |
| 2 | FFundType | 资金类别 | int | - |  |  |
| 3 | FOrgIds | 组织IDs | nvarchar(255) | 255 |  |  |
| 4 | FBookAcct | 账簿 | nvarchar(255) | 255 |  |  |
| 5 | FBookAcctId | 账簿ID | int | - |  |  |
| 6 | FPeriod | 期间 | nvarchar(100) | 100 |  |  |
| 7 | FBank | 银行 | nvarchar(255) | 255 |  |  |
| 8 | FBankId | 银行ID | int | - |  |  |
| 9 | FBankAcct | 银行账号 | nvarchar(255) | 255 |  |  |
| 10 | FBankAcctId | 银行账号ID | nvarchar(255) | 255 |  |  |
| 11 | FAccount | 科目 | nvarchar(255) | 255 |  |  |
| 12 | FAccountId | 科目ID | nvarchar(255) | 255 |  |  |
| 13 | FCurrency | 币别 | nvarchar(100) | 100 |  |  |
| 14 | FCurrencyId | 币别ID | int | - |  |  |
| 15 | FCurrencyDig | 币别精度 | int | - |  |  |
| 16 | FItem | 项目 | nvarchar(100) | 100 |  |  |
| 17 | FCNAmount | 出纳管理金额 | decimal(23,10) | 23 |  |  |
| 18 | FGLAmount | 总账金额 | decimal(23,10) | 23 |  |  |
| 19 | FBalAmount | 差额 | decimal(23,10) | 23 |  |  |
| 20 | FStateAmount | 银行对账单 | decimal(23,10) | 23 |  |  |
| 21 | FIsGroup | 是否按单据编号汇总 | char(1) | 1 |  |  |
| 22 | FIncludeVor | 是否包含未过账凭证 | char(1) | 1 |  |  |

### 55. `TM_CN_InnerAccountEndAmount` — TM_CN_InnerAccountEndAmount（内部账户余额临时表）

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCurrencyID | 币别 | int | - |  |  |
| 2 | FINNERACCOUNTID | 内部账户 | int | - |  |  |
| 3 | FPAYORGID | 收付款组织 | int | - |  |  |
| 4 | FDate | 日期 | datetime | - |  |  |
| 5 | FAmount | 本期余额 | decimal(23,10) | 23 |  |  |
| 6 | FYearDebitAmount | 本年收入累计 | decimal(23,10) | 23 |  |  |
| 7 | FYearCreditAmount | 本年支出累计 | decimal(23,10) | 23 |  |  |
| 8 | FExchangeRate | 汇率 | decimal(23,10) | 23 |  |  |
| 9 | FAmountDecimal | 精度 | int | - |  |  |

### 56. `TM_CN_InnerBalForPayOrg` — TM_CN_InnerBalForPayOrg（收付组织内部账户余额表）

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCurrencyID | 币别 | int | - |  |  |
| 2 | FCurrencyLocID | 本位币 | int | - |  |  |
| 3 | FINNERACCOUNTID | 内部账户 | int | - |  |  |
| 4 | FPAYORGID | 收付款组织 | int | - |  |  |
| 5 | FDate | 日期 | datetime | - |  |  |
| 6 | FAmount | 本期余额 | decimal(23,10) | 23 |  |  |
| 7 | FAmountLoc | 本期余额本位币 | decimal(23,10) | 23 |  |  |
| 8 | FYearDebitAmount | 本年收入累计 | decimal(23,10) | 23 |  |  |
| 9 | FYearDebitAmountLoc | 本年收入累计本位币 | decimal(23,10) | 23 |  |  |
| 10 | FYearCreditAmount | 本年支出累计 | decimal(23,10) | 23 |  |  |
| 11 | FYearCreditAmountLoc | 本年支出累计本位币 | decimal(23,10) | 23 |  |  |
| 12 | FExchangeRate | 汇率 | decimal(23,10) | 23 |  |  |
| 13 | FAmountDecimal | 精度 | int | - |  |  |

### 57. `TM_CN_OrgForInitOrClose` — TM_CN_OrgForInitOrClose（初始化及结账反结账组织临时表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FOrgID | 组织标识 | INT | - | ✓ |  |
| 2 | FNumber | 编号 | NVARCHAR(30) | 30 | ✓ |  |

### 58. `TM_CN_ReBillBalAmt` — TM_CN_ReBillBalAmt (应收票据余额表期初数据暂存临时表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCONTACTUNITTYPE | 往来单位类型 | nvarchar(100) | 100 |  |  |
| 2 | FCONTACTUNIT | 往来单位内码 | int | - |  |  |
| 3 | FCONTACTUNITNumber | 往来单位代码 | nvarchar(255) | 255 |  |  |
| 4 | FCONTACTUNITNAME | 往来单位名称 | nvarchar(255) | 255 |  |  |
| 5 | FCURRENCYID | 币别内码 | int | - |  |  |
| 6 | FNote | 业务描述 | nvarchar(30) | 30 |  |  |
| 7 | FBalAmt | 期初余额 | decimal(23,10) | 23 |  |  |

### 59. `TM_CN_ReBillRpt` — TM_CN_ReBillRpt （期初票据余额表明细数据）

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCONTACTUNITTYPE | 往来单位类型 | nvarchar(100) | 100 |  |  |
| 2 | FCONTACTUNIT | 往来单位内码 | int | - |  |  |
| 3 | FCONTACTUNITNumber | 往来单位代码 | nvarchar(255) | 255 |  |  |
| 4 | FCONTACTUNITNAME | 往来单位名称 | nvarchar(255) | 255 |  |  |
| 5 | FCURRENCYID | 币别内码 | int | - |  |  |
| 6 | FNote | 业务描述 | nvarchar(30) | 30 |  |  |
| 7 | FNoteType | 业务类型代码 | int | - |  |  |
| 8 | FBillNo | 单据号 | nvarchar(160) | 160 |  |  |
| 9 | FDate | 业务日期 | datetime | - |  |  |
| 10 | FBalAmt | 期初余额 | decimal(23,10) | 23 |  |  |
| 11 | FReBillAmt | 收款票面金额 | decimal(23,10) | 23 |  |  |
| 12 | FDueReBillAmt | 到期收款票面金额 | decimal(23,10) | 23 |  |  |
| 13 | FDisBillAmt | 贴现票面金额 | decimal(23,10) | 23 |  |  |
| 14 | FBakBookAmt | 背书票面金额 | decimal(23,10) | 23 |  |  |
| 15 | FReBakBookAmt | 背书退回 | decimal(23,10) | 23 |  |  |
| 16 | FBakBillAmt | 退票票面金额 | decimal(23,10) | 23 |  |  |
| 17 | FEndAmt | 期末余额 | decimal(23,10) | 23 |  |  |
| 18 | FTmpAmt | 临时预存金额 | decimal(23,10) | 23 |  |  |

### 60. `TM_CN_ReBillRpt_SUM` — TM_CN_ReBillRpt_SUM （应收票据余额表 汇总展示数据）

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCONTACTUNITTYPE | 往来单位类型 | nvarchar(100) | 100 |  |  |
| 2 | FCONTACTUNITNumber | 往来单位代码 | nvarchar(255) | 255 |  |  |
| 3 | FCONTACTUNITNAME | 往来单位名称 | nvarchar(255) | 255 |  |  |
| 4 | FCURRENCYFORNAME | 币别名称 | nvarchar(100) | 100 |  |  |
| 5 | FNote | 业务描述 | nvarchar(30) | 30 |  |  |
| 6 | FNoteType | 业务类型代码 | int | - |  |  |
| 7 | FBillNo | 单据号 | nvarchar(160) | 160 |  |  |
| 8 | FDate | 业务日期 | datetime | - |  |  |
| 9 | FBalAmt | 期初余额 | decimal(23,10) | 23 |  |  |
| 10 | FReBillAmt | 收款票面金额 | decimal(23,10) | 23 |  |  |
| 11 | FDueReBillAmt | 到期收款票面金额 | decimal(23,10) | 23 |  |  |
| 12 | FDisBillAmt | 贴现票面金额 | decimal(23,10) | 23 |  |  |
| 13 | FBakBookAmt | 背书票面金额 | decimal(23,10) | 23 |  |  |
| 14 | FReBakBookAmt | 背书退回 | decimal(23,10) | 23 |  |  |
| 15 | FBakBillAmt | 退票票面金额 | decimal(23,10) | 23 |  |  |
| 16 | FEndAmt | 期末余额 | decimal(23,10) | 23 |  |  |
| 17 | FPriceDecimal | 原币金额精度 | int | - |  |  |

### 61. `TM_CN_ReBillSettleState` — TM_CN_ReBillSettleState(应收票据滤时间前结算状态临时表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 结算单内码 | int | - | ✓ | PK |
| 2 | FSETTLESTATUS | 结算状态 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDATE | 业务日期 | datetime | - |  |  |
| 4 | FOPERINDENTIFY | 结算单标识 | nvarchar(100) | 100 | ✓ |  |
| 5 | FTYPE | 结算状态类型 | int | - | ✓ |  |

### 62. `TM_CR_AdjustEntryData` — TM_CR_AdjustEntryData

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 调整分录主键 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 3 | FELIMINITID | 抵消核对ID | int | - | ✓ |  |
| 4 | FELIMINITENTRYID | 抵消分录分录ID | int | - | ✓ |  |
| 5 | FCOMPANYID | 公司 | int | - | ✓ |  |
| 6 | FCMPTOID | 对方公司 | int | - | ✓ |  |
| 7 | FRPTITEMID | 报表项目 | int | - | ✓ |  |
| 8 | FRPTITEMDATATYPEID | 项目数据类型 | int | - | ✓ |  |
| 9 | FDC | 借贷方向 | smallint | - | ✓ |  |
| 10 | FDEBIT | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FCEBIT | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCURRENCYID | 币别 | int | - |  |  |
| 13 | FCURRENCYUNITID | 单位类型 | int | - |  |  |
| 14 | FSCOPETYPEID | 合并方案 | int | - |  |  |
| 15 | FSCOPEID | 合并范围 | int | - |  |  |
| 16 | FYEAR | 年 | int | - |  |  |
| 17 | FPERIOD | 期 | int | - |  |  |
| 18 | FCYCLEID | 报表期间 | char(1) | 1 |  |  |
| 19 | FElimTypeID | 抵消类型 | int | - |  |  |

### 63. `TM_CR_CheckElimTemplate` — TM_CR_CheckElimTemplate(抵消分录模板)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FIndex | FIndex | int | - | ✓ |  |
| 2 | FItemID | FItemID | int | - | ✓ |  |
| 3 | FItemDataTypeID | FItemDataTypeID | int | - | ✓ |  |

### 64. `TM_CR_CompanyRelation` — TM_CR_CompanyRelation(往来抵消关联公司)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FCompanyID | FCompanyID | int | - | ✓ |  |
| 3 | FCompanyID2 | FCompanyID2 | int | - | ✓ |  |
| 4 | FCurrencyID | FCurrencyID | int | - | ✓ |  |
| 5 | FCurrencyUnitID | FCurrencyUnitID | int | - | ✓ |  |
| 6 | FElimTypeID | FElimTypeID | int | - | ✓ |  |
| 7 | FTransTypeID | FTransTypeID | int | - | ✓ |  |

### 65. `TM_CR_CompanyRelationCheck` — TM_CR_CompanyRelationCheck(所选往来抵消关联公司)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | FSEQ | int | - | ✓ |  |
| 2 | FCompanyID | FCompanyID | int | - | ✓ |  |
| 3 | FCompanyID2 | FCompanyID2 | int | - | ✓ |  |
| 4 | FCurrencyID | FCurrencyID | int | - | ✓ |  |
| 5 | FCurrencyUnitID | FCurrencyUnitID | int | - | ✓ |  |

### 66. `TM_CR_EliminationEntry` — TM_CR_EliminationEntry(抵消数据子表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FElimID | FElimID | int | - | ✓ |  |
| 2 | FEntryID | FEntryID | int | - | ✓ |  |
| 3 | FItemID | FItemID | int | - | ✓ |  |
| 4 | FItemDataTypeID | FItemDataTypeID | int | - | ✓ |  |
| 5 | FDC | FDC | int | - |  |  |
| 6 | FExplanation | FExplanation | nvarchar(255) | 255 |  |  |
| 7 | FDebit | FDebit | decimal(23,10) | 23 | ✓ |  |
| 8 | FCredit | FCredit | decimal(23,10) | 23 | ✓ |  |

### 67. `TM_CR_EliminationMain` — TM_CR_EliminationMain(抵消数据主表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FElimID | FElimID | int | - | ✓ |  |
| 2 | FElimNO | FElimNO | nvarchar(30) | 30 | ✓ |  |
| 3 | FCheckageID | FCheckageID | int | - | ✓ |  |
| 4 | FDebitCompanyID | FDebitCompanyID | int | - | ✓ |  |
| 5 | FCreditCompanyID | FCreditCompanyID | int | - | ✓ |  |
| 6 | FCurrencyID | FCurrencyID | int | - | ✓ |  |
| 7 | FCurrencyUnitID | FCurrencyUnitID | int | - | ✓ |  |
| 8 | FElimTempID | FElimTempID | int | - | ✓ |  |
| 9 | FDebitTotal | FDebitTotal | decimal(23,10) | 23 | ✓ |  |
| 10 | FCebitTotal | FCebitTotal | decimal(23,10) | 23 | ✓ |  |

### 68. `TM_CR_ReportItemData` — TM_CR_ReportItemData(报表项目数据)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctSystemNumber | FAcctSystemNumber | varchar(80) | 80 | ✓ |  |
| 2 | FAcctSystemName | FAcctSystemName | varchar(80) | 80 | ✓ |  |
| 3 | FOrgNumber | FOrgNumber | varchar(80) | 80 | ✓ |  |
| 4 | FOrgName | FOrgName | varchar(80) | 80 | ✓ |  |
| 5 | FProfitCenterId | FProfitCenterId | int | - | ✓ |  |
| 6 | FProfitCenterNumber | FProfitCenterNumber | varchar(80) | 80 | ✓ |  |
| 7 | FProfitCenterName | FProfitCenterName | varchar(80) | 80 | ✓ |  |
| 8 | FRptItemNumber | FRptItemNumber | varchar(80) | 80 | ✓ |  |
| 9 | FRptItemName | FRptItemName | nvarchar(255) | 255 | ✓ |  |
| 10 | FCycleId | FCycleId | int | - | ✓ |  |
| 11 | FRptCycle | FRptCycle | varchar(80) | 80 | ✓ |  |
| 12 | FRptType | FRptType | int | - | ✓ |  |
| 13 | FYear | FYear | int | - | ✓ |  |
| 14 | FPeriod | FPeriod | int | - | ✓ |  |
| 15 | FCyNumber | FCyNumber | varchar(80) | 80 | ✓ |  |
| 16 | FCyCode | FCyCode | varchar(80) | 80 | ✓ |  |
| 17 | FCyName | FCyName | varchar(80) | 80 | ✓ |  |
| 18 | FMoneyAmountDigits | FMoneyAmountDigits | int | - | ✓ |  |
| 19 | FDataAmountDigits | FDataAmountDigits | int | - | ✓ |  |
| 20 | FCurrUnitNumber | FCurrUnitNumber | varchar(80) | 80 | ✓ |  |
| 21 | FCurrUnit | FCurrUnit | varchar(80) | 80 | ✓ |  |
| 22 | FItemDataTypeNumber | FItemDataTypeNumber | varchar(80) | 80 | ✓ |  |
| 23 | FItemDataTypeName | FItemDataTypeName | varchar(80) | 80 | ✓ |  |
| 24 | FDataType | FDataType | varchar(5) | 5 | ✓ |  |
| 25 | FMoneyAmount | FMoneyAmount | decimal(23,10) | 23 | ✓ |  |
| 26 | FDataAmount | FDataAmount | decimal(23,10) | 23 | ✓ |  |
| 27 | FItemFormulaType | FItemFormulaType | varchar(5) | 5 | ✓ |  |

### 69. `TM_CR_RptItem` — TM_CR_RptItem(报表项目数据)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSeq | FSeq | int | - | ✓ |  |
| 2 | FITEMDATAID | FITEMDATAID | int | - | ✓ |  |
| 3 | FNEWITEMDATAID | FNEWITEMDATAID | int | - | ✓ |  |

### 70. `TM_CR_RptItemData` — TM_CR_RptItemData(报表项目数据)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FItemDataID | FItemDataID | int | - | ✓ |  |
| 2 | FAcctSystemID | FAcctSystemID | int | - | ✓ |  |
| 3 | FOrgID | FOrgID | int | - | ✓ |  |
| 4 | FPolicyId | FPolicyId | int | - | ✓ |  |
| 5 | FScopeTypeId | FScopeTypeId | int | - | ✓ |  |
| 6 | FScopeId | FScopeId | int | - | ✓ |  |
| 7 | FOrigScopeId | FOrigScopeId | int | - |  |  |
| 8 | FCycleID | FCycleID | int | - | ✓ |  |
| 9 | FCurrencyID | FCurrencyID | int | - | ✓ |  |
| 10 | FRptItemID | FRptItemID | int | - | ✓ |  |
| 11 | FItemDataTypeID | FItemDataTypeID | int | - | ✓ |  |
| 12 | FCurrUnitID | FCurrUnitID | int | - | ✓ |  |
| 13 | FYear | FYear | int | - | ✓ |  |
| 14 | FPeriod | FPeriod | int | - | ✓ |  |
| 15 | FAmount | FAmount | decimal(23,10) | 23 | ✓ |  |
| 16 | FRptID | FRptID | varchar(36) | 36 | ✓ |  |
| 17 | FRptType | FRptType | int | - | ✓ |  |
| 18 | FRptTitle | FRptTitle | nvarchar(255) | 255 | ✓ |  |
| 19 | FSheetID | FSheetID | varchar(36) | 36 | ✓ |  |
| 20 | FSheetName | FSheetName | nvarchar(80) | 80 | ✓ |  |
| 21 | FRow | FRow | int | - | ✓ |  |
| 22 | FColumn | FColumn | int | - | ✓ |  |
| 23 | FShared | FShared | char(1) | 1 | ✓ |  |
| 24 | FModifyDate | FModifyDate | datetime | - |  |  |
| 25 | FForbidStatus | FForbidStatus | char(1) | 1 | ✓ |  |
| 26 | FRPTDIMENSION | FRPTDIMENSION | nvarchar(255) | 255 | ✓ |  |
| 27 | FItemFormulaType | FItemFormulaType | char(1) | 1 | ✓ |  |

### 71. `TM_CR_RptItemInfo` — TM_CR_RptItemInfo(报表项目信息表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRptItemID | 报表项目ID | int | - | ✓ |  |
| 2 | FItemDataTypeID | 报表项目类别ID | int | - | ✓ |  |
| 3 | FYear | 年度 | int | - | ✓ |  |
| 4 | FPeriod | 期间 | int | - | ✓ |  |
| 5 | FRptDimension | 项目维度 | nvarchar(250) | 250 | ✓ |  |

### 72. `TM_CR_ShareRptItem` — TM_CR_ShareRptItem(共享报表项目数据)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCR_ITEMDATAID | FCR_ITEMDATAID | int | - | ✓ |  |
| 2 | FKDS_ITEMDATAID | FKDS_ITEMDATAID | int | - | ✓ |  |
| 3 | FNEW_ITEMDATAID | FNEW_ITEMDATAID | int | - | ✓ |  |
| 4 | FKDS_AMOUNT | FKDS_AMOUNT | decimal(23,10) | 23 | ✓ |  |

### 73. `TM_CR_SubRptItemAdjust` — TM_CR_SubRptItemAdjust(项目取数公式子项目调整分录临时表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FParentItemId | 父级项目ID | int | - | ✓ |  |
| 2 | FParentNumber | 父级项目Number | varchar(36) | 36 | ✓ |  |
| 3 | FItemDataTypeNumber | 项目数据类型Number | varchar(36) | 36 | ✓ |  |
| 4 | FOperator | 操作数 | decimal(23,10) | 23 | ✓ |  |
| 5 | FNumber | 报表项目Number | varchar(36) | 36 | ✓ |  |
| 6 | FYear | 年度 | int | - | ✓ |  |
| 7 | FPeriod | 期间 | int | - | ✓ |  |

### 74. `TM_CR_SubRptItemElim` — TM_CR_SubRptItemElim(项目取数公式子项目抵消分录临时表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FParentItemId | 父级项目ID | int | - | ✓ |  |
| 2 | FParentNumber | 父级项目Number | varchar(36) | 36 | ✓ |  |
| 3 | FItemDataTypeNumber | 项目数据类型Number | varchar(36) | 36 | ✓ |  |
| 4 | FOperator | 操作数 | decimal(23,10) | 23 | ✓ |  |
| 5 | FNumber | 报表项目Number | varchar(36) | 36 | ✓ |  |
| 6 | FYear | 年度 | int | - | ✓ |  |
| 7 | FPeriod | 期间 | int | - | ✓ |  |

### 75. `TM_CR_TraceRptItem` — TM_CR_TraceRptItem(报表项目数据跟踪表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSeq | FSeq | int | - | ✓ |  |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FRPTID | FRPTID | varchar(36) | 36 | ✓ |  |
| 4 | FITEMDATAID | FITEMDATAID | int | - | ✓ |  |
| 5 | FNEWID | FNEWID | int | - | ✓ |  |

### 76. `TM_ER_ExpenseReq` — TM_ER_ExpenseReq(费用申请临时表)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEXPENSEORG | FEXPENSEORG | nvarchar(255) | 255 |  |  |
| 2 | FEXPENSEDEPT | FEXPENSEDEPT | nvarchar(255) | 255 |  |  |
| 3 | FCONTACTUNIT | FCONTACTUNIT | nvarchar(255) | 255 |  |  |
| 4 | FCURRENCY | FCURRENCY | nvarchar(255) | 255 |  |  |
| 5 | FBILLTYPEID | FBILLTYPEID | nvarchar(255) | 255 |  |  |
| 6 | FBILLNO | FBILLNO | nvarchar(255) | 255 |  |  |
| 7 | FREQUESTORGID | FREQUESTORGID | nvarchar(255) | 255 |  |  |
| 8 | FREQUESTDEPTID | FREQUESTDEPTID | nvarchar(255) | 255 |  |  |
| 9 | FPROPOSERID | FPROPOSERID | nvarchar(255) | 255 |  |  |
| 10 | FEXPENSEITEMID | FEXPENSEITEMID | nvarchar(255) | 255 |  |  |
| 11 | FBEGINDATE | FBEGINDATE | datetime | - |  |  |
| 12 | FENDDATE | FENDDATE | datetime | - |  |  |
| 13 | FBORROWAMOUNT | FBORROWAMOUNT | decimal(23,10) | 23 |  |  |
| 14 | FOVERDAYS | FOVERDAYS | int | - |  |  |
| 15 | FTODAYS | FTODAYS | int | - |  |  |
| 16 | FWARNDATE | FWARNDATE | datetime | - |  |  |
| 17 | FDIGITS | FDIGITS | int | - |  |  |
| 18 | FCONTACTUNITTYPE | FCONTACTUNITTYPE | VARCHAR2(36) | 36 |  |  |

### 77. `TM_ER_ExpenseReqFilter` — TM_ER_ExpenseReqFilter(费用申请过滤临时表)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEXPENSEORG | FEXPENSEORG | nvarchar(255) | 255 |  |  |
| 2 | FEXPENSEDEPT | FEXPENSEDEPT | nvarchar(255) | 255 |  |  |
| 3 | FCONTACTUNIT | FCONTACTUNIT | nvarchar(255) | 255 |  |  |
| 4 | FCURRENCY | FCURRENCY | nvarchar(255) | 255 |  |  |
| 5 | FBILLTYPEID | FBILLTYPEID | nvarchar(255) | 255 |  |  |
| 6 | FBILLNO | FBILLNO | nvarchar(255) | 255 |  |  |
| 7 | FREQUESTORGID | FREQUESTORGID | nvarchar(255) | 255 |  |  |
| 8 | FREQUESTDEPTID | FREQUESTDEPTID | nvarchar(255) | 255 |  |  |
| 9 | FPROPOSERID | FPROPOSERID | nvarchar(255) | 255 |  |  |
| 10 | FEXPENSEITEMID | FEXPENSEITEMID | nvarchar(255) | 255 |  |  |
| 11 | FBEGINDATE | FBEGINDATE | datetime | - |  |  |
| 12 | FENDDATE | FENDDATE | datetime | - |  |  |
| 13 | FBORROWAMOUNT | FBORROWAMOUNT | decimal(23,10) | 23 |  |  |
| 14 | FOVERDAYS | FOVERDAYS | int | - |  |  |
| 15 | FTODAYS | FTODAYS | int | - |  |  |
| 16 | FWARNDATE | FWARNDATE | datetime | - |  |  |
| 17 | FDIGITS | FDIGITS | int | - |  |  |
| 18 | FCONTACTUNITTYPE | FCONTACTUNITTYPE | VARCHAR2(36) | 36 |  |  |

### 78. `TM_ER_ExpenseRequest` — TM_ER_ExpenseRequest(费用申请临时表)

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - |  | PK |
| 2 | FFORMID | FFORMID | nvarchar(80) | 80 |  |  |
| 3 | FCOSTORGID | FCOSTORGID | nvarchar(255) | 255 |  |  |
| 4 | FCOSTDEPTID | FCOSTDEPTID | nvarchar(255) | 255 |  |  |
| 5 | FTOCONTACTUNITTYPE | FTOCONTACTUNITTYPE | nvarchar(80) | 80 |  |  |
| 6 | FTOCONTACTUNIT | FTOCONTACTUNIT | nvarchar(255) | 255 |  |  |
| 7 | FEXPENSEITEMID | FEXPENSEITEMID | nvarchar(255) | 255 |  |  |
| 8 | FCURRENCYID | FCURRENCYID | nvarchar(255) | 255 |  |  |
| 9 | FBILLTYPEID | FBILLTYPEID | nvarchar(255) | 255 |  |  |
| 10 | FBILLNO | FBILLNO | nvarchar(80) | 80 |  |  |
| 11 | FORGID | FORGID | nvarchar(255) | 255 |  |  |
| 12 | FDEPTID | FDEPTID | nvarchar(255) | 255 |  |  |
| 13 | FSTAFFID | FSTAFFID | nvarchar(255) | 255 |  |  |
| 14 | FDATE | FDATE | datetime | - |  |  |
| 15 | FENDDATE | FENDDATE | datetime | - |  |  |
| 16 | FBALANCEAMT | FBALANCEAMT | decimal(23,10) | 23 |  |  |
| 17 | FDIGITS | FDIGITS | int | - |  |  |
| 18 | FORDERBY | FORDERBY | int | - |  |  |
| 19 | FREALPAYDATE | FREALPAYDATE | datetime | - |  |  |
| 20 | FPAYBILLNO | FPAYBILLNO | nvarchar(60) | 60 |  |  |

### 79. `TM_ER_ExpenseRequestFilter` — TM_ER_ExpenseRequestFilter(费用申请过滤临时表)

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - |  | PK |
| 2 | FFORMID | FFORMID | nvarchar(80) | 80 |  |  |
| 3 | FCOSTORGID | FCOSTORGID | nvarchar(255) | 255 |  |  |
| 4 | FCOSTDEPTID | FCOSTDEPTID | nvarchar(255) | 255 |  |  |
| 5 | FTOCONTACTUNITTYPE | FTOCONTACTUNITTYPE | nvarchar(80) | 80 |  |  |
| 6 | FTOCONTACTUNIT | FTOCONTACTUNIT | nvarchar(255) | 255 |  |  |
| 7 | FEXPENSEITEMID | FEXPENSEITEMID | nvarchar(255) | 255 |  |  |
| 8 | FCURRENCYID | FCURRENCYID | nvarchar(255) | 255 |  |  |
| 9 | FBILLTYPEID | FBILLTYPEID | nvarchar(255) | 255 |  |  |
| 10 | FBILLNO | FBILLNO | nvarchar(80) | 80 |  |  |
| 11 | FORGID | FORGID | nvarchar(255) | 255 |  |  |
| 12 | FDEPTID | FDEPTID | nvarchar(255) | 255 |  |  |
| 13 | FSTAFFID | FSTAFFID | nvarchar(255) | 255 |  |  |
| 14 | FDATE | FDATE | datetime | - |  |  |
| 15 | FENDDATE | FENDDATE | datetime | - |  |  |
| 16 | FBALANCEAMT | FBALANCEAMT | decimal(23,10) | 23 |  |  |
| 17 | FDIGITS | FDIGITS | int | - |  |  |
| 18 | FORDERBY | FORDERBY | int | - |  |  |
| 19 | FREALPAYDATE | FREALPAYDATE | datetime | - |  |  |
| 20 | FPAYBILLNO | FPAYBILLNO | nvarchar(60) | 60 |  |  |

### 80. `TM_ER_ExpenseSummary` — TM_ER_ExpenseSummary(费用汇总表临时表)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FExpenseOrgId | FExpenseOrgId | int | - | ✓ |  |
| 2 | FCostDeptId | FCostDeptId | int | - | ✓ |  |
| 3 | FCostProductId | FCostProductId | int | - | ✓ |  |
| 4 | FContactUnitType | FContactUnitType | varchar(36) | 36 | ✓ |  |
| 5 | FContactUnit | FContactUnit | int | - | ✓ |  |
| 6 | FExpenseItemId | FExpenseItemId | int | - | ✓ |  |
| 7 | FCurrencyId | FCurrencyId | int | - | ✓ |  |
| 8 | FLocCurrencyId | FLocCurrencyId | int | - | ✓ |  |
| 9 | FExpenseAccrualAmount | FExpenseAccrualAmount | decimal(23,10) | 23 | ✓ |  |
| 10 | FDataType | FDataType | char(1) | 1 | ✓ |  |
| 11 | FPARENTID | 上级部门 | int | - | ✓ |  |
| 12 | FTAXSUBMITAMT | 费用金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FTAXAMT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FEXPENSEAMOUNT | 申请报销金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FEXPSUBMITAMOUNT | 核定报销金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FTRAVELTYPE | 差旅费类型 | int | - | ✓ |  |

### 81. `TM_ER_HaveBusOrgs` — TM_ER_HaveBusOrgs(有业务发生的组织临时表)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FOrgId | FOrgId | int | - |  |  |

### 82. `TM_ER_OrgInfo` — TM_ER_OrgInfo(组织信息临时表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | FORGID | int | - |  |  |
| 2 | FNUMBER | FNUMBER | nvarchar(30) | 30 |  |  |
| 3 | FNAME | FNAME | nvarchar(255) | 255 |  |  |
| 4 | FDESCRIPTION | FDESCRIPTION | nvarchar(255) | 255 |  |  |
| 5 | FStartDate | FStartDate | datetime | - |  |  |
| 6 | FStartStatus | FStartStatus | char(1) | 1 |  |  |
| 7 | FEndInitStatus | FEndInitStatus | char(1) | 1 |  |  |

### 83. `TM_ER_OrgStartDate` — TM_ER_OrgStartDate(组织启用日期设置临时表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FOrgID | FOrgID | int | - |  |  |
| 2 | FNumber | FNumber | nvarchar(80) | 80 |  |  |
| 3 | FName | FName | nvarchar(255) | 255 |  |  |
| 4 | FDescription | FDescription | nvarchar(255) | 255 |  |  |
| 5 | FStartDate | FStartDate | datetime | - |  |  |
| 6 | FStartStatus | FStartStatus | char(1) | 1 |  |  |

### 84. `TM_ER_OtherPayable` — TM_ER_OtherPayable(费用报销单和其他应付单表体信息临时表)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 其他应付单FID | int | - |  | PK |
| 2 | FEntryID | 其他应付单FEntryID | int | - |  |  |
| 3 | FDate | 业务日期 | datetime | - |  |  |
| 4 | FExpenseOrgId | 费用承担组织 | int | - |  |  |
| 5 | FExpenseDeptID | 费用承担部门 | int | - |  |  |
| 6 | FCurrencyID | 人民币 | int | - |  |  |
| 7 | FPayOrgId | 付款组织 | int | - |  |  |
| 8 | FExpID | 费用项目 | int | - |  |  |
| 9 | FSettlleTypeID | 结算方式 | int | - |  |  |
| 10 | FTaxSubmitAmt | 不含税金额 | decimal(23,10) | 23 |  |  |
| 11 | FTaxAmt | 税额 | decimal(23,10) | 23 |  |  |
| 12 | FExpSubmitAmount | 核定报销金额 | decimal(23,10) | 23 |  |  |
| 13 | FEXCHANGERATE | 汇率2 | decimal(23, 10) | 23 |  |  |
| 14 | FTAXRATE | 税率 | decimal(23, 10) | 23 |  |  |
| 15 | FExpenseDeptEntryID | 报销单表体费用承担组织 | int | - |  |  |

### 85. `TM_ER_TraceExpRequest` — TM_ER_TraceExpRequest(借款跟踪临时表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FExpenseOrgId | FExpenseOrgId | int | - | ✓ |  |
| 2 | FContactUnit | FContactUnit | int | - | ✓ |  |
| 3 | FCurrencyId | FCurrencyId | int | - | ✓ |  |
| 4 | FExpenseItemId | FExpenseItemId | int | - | ✓ |  |
| 5 | FHadPayBorrowAmount | FHadPayBorrowAmount | decimal(23,10) | 23 | ✓ |  |
| 6 | FReimburseAmount | FReimburseAmount | decimal(23,10) | 23 | ✓ |  |
| 7 | FRefundAmount | FRefundAmount | decimal(23,10) | 23 | ✓ |  |
| 8 | FOffsetAmount | FOffsetAmount | decimal(23,10) | 23 | ✓ |  |
| 9 | FDataType | FDataType | char(1) | 1 | ✓ |  |
| 10 | FBILLTYPEID | FBILLTYPEID | VARCHAR(36) | 36 | ✓ |  |
| 11 | FBILLNO | FBILLNO | nvarchar(80) | 80 | ✓ |  |
| 12 | FDATE | FDATE | datetime | - |  |  |

### 86. `TM_ER_TraceReimb` — TM_ER_TraceReimb(费用报销跟踪临时表)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCOSTORGID | FCOSTORGID | nvarchar(255) | 255 |  |  |
| 2 | FCOSTDEPTID | FCOSTDEPTID | nvarchar(255) | 255 |  |  |
| 3 | FPRODUCTID | FPRODUCTID | nvarchar(255) | 255 |  |  |
| 4 | FCONTACTUNITTYPE | FCONTACTUNITTYPE | nvarchar(255) | 255 |  |  |
| 5 | FCONTACTUNIT | FCONTACTUNIT | nvarchar(255) | 255 |  |  |
| 6 | FEXPID | FEXPID | nvarchar(255) | 255 |  |  |
| 7 | FCURRENCYID | FCURRENCYID | nvarchar(255) | 255 |  |  |
| 8 | FEXPSUBMITAMOUNT | FEXPSUBMITAMOUNT | decimal(23,10) | 23 |  |  |
| 9 | FBORROWAMOUNT | FBORROWAMOUNT | decimal(23,10) | 23 |  |  |
| 10 | FPAYEDAMOUNT | FPAYEDAMOUNT | decimal(23,10) | 23 |  |  |
| 11 | FOFFSETAMOUNT | FOFFSETAMOUNT | decimal(23,10) | 23 |  |  |
| 12 | FUNPAIDAMOUNT | FUNPAIDAMOUNT | decimal(23,10) | 23 |  |  |
| 13 | FDIGITS | FDIGITS | int | - |  |  |

### 87. `TM_FIN_ACCTORGID` — TM_FIN_ACCTORGID

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctOrgID | Column_1 | int | - |  |  |

### 88. `TM_FIN_AccountSystem` — TM_FIN_AccountSystem（公共类：获取包含业务组织的所有体系，核算组织）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctSystemID | 核算体系 | int | - | ✓ |  |
| 2 | FFinOrgID | 核算组织 | int | - | ✓ |  |

### 89. `TM_FIN_AcctPolicy` — TM_FIN_AcctPolicy（公共类会计政策）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 2 | FYEAR | 年 | int | - | ✓ |  |
| 3 | FPERIOD | 期 | int | - | ✓ |  |

### 90. `TM_FIN_AdjustBill` — TM_FIN_AdjustBill

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAdjId | 调整单ID | int | - | ✓ |  |
| 2 | FBillNo | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FACCTGID | Column_3 | int | - | ✓ |  |
| 4 | FPayId | Column_4 | int | - | ✓ |  |
| 5 | FDIMENSIONID | Column_5 | int | - | ✓ |  |
| 6 | FYearPeriod | Column_6 | int | - | ✓ |  |

### 91. `TM_FIN_TblBalance` — TM_FIN_TblBalance

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FParentID | Column_1 | int | - |  |  |
| 2 | FLevel | Column_2 | int | - |  |  |
| 3 | FDetail | Column_3 | int | - |  |  |
| 4 | faccountbookid | Column_4 | int | - |  |  |
| 5 | fyear | Column_5 | int | - |  |  |
| 6 | fperiod | Column_6 | int | - |  |  |
| 7 | faccountid | Column_7 | int | - |  |  |
| 8 | fdetailid | Column_8 | int | - |  |  |
| 9 | fcurrencyid | Column_9 | int | - |  |  |
| 10 | fbeginbalancefor | Column_10 | decimal(23,10) | 23 | ✓ |  |
| 11 | fbeginbalance | Column_11 | decimal(23,10) | 23 | ✓ |  |
| 12 | fdebitfor | Column_12 | decimal(23,10) | 23 | ✓ |  |
| 13 | fdebit | Column_13 | decimal(23,10) | 23 | ✓ |  |
| 14 | fcreditfor | Column_14 | decimal(23,10) | 23 | ✓ |  |
| 15 | fcredit | Column_15 | decimal(23,10) | 23 | ✓ |  |
| 16 | fytddebitfor | Column_16 | decimal(23,10) | 23 | ✓ |  |
| 17 | fytddebit | Column_17 | decimal(23,10) | 23 | ✓ |  |
| 18 | fytdcreditfor | Column_18 | decimal(23,10) | 23 | ✓ |  |
| 19 | fytdcredit | Column_19 | decimal(23,10) | 23 | ✓ |  |
| 20 | fendbalancefor | Column_20 | decimal(23,10) | 23 | ✓ |  |
| 21 | fendbalance | Column_21 | decimal(23,10) | 23 | ✓ |  |
| 22 | fadjustperiod | Column_22 | int | - |  |  |

### 92. `TM_FIN_TblBalanceProfit` — TM_FIN_TblBalanceProfit

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FParentID | Column_1 | int | - |  |  |
| 2 | FLevel | Column_2 | int | - |  |  |
| 3 | FDetail | Column_3 | int | - |  |  |
| 4 | FAccountBookId | Column_4 | int | - |  |  |
| 5 | FYear | Column_5 | int | - |  |  |
| 6 | FPeriod | Column_6 | int | - |  |  |
| 7 | FAccountId | Column_7 | int | - |  |  |
| 8 | FDetailId | Column_8 | int | - |  |  |
| 9 | FCurrencyId | Column_9 | int | - |  |  |
| 10 | FAmountFor | Column_10 | decimal(23,10) | 23 | ✓ |  |
| 11 | FAmount | Column_11 | decimal(23,10) | 23 | ✓ |  |
| 12 | FYtdAmountFor | Column_12 | decimal(23,10) | 23 | ✓ |  |
| 13 | FYtdAmount | Column_13 | decimal(23,10) | 23 | ✓ |  |
| 14 | FAdjustPeriod | Column_14 | int | - |  |  |

### 93. `TM_FIN_TblVchEntry` — TM_FIN_TblVchEntry

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAccountBookID | Column_1 | int | - |  |  |
| 2 | FYear | Column_2 | int | - |  |  |
| 3 | FPeriod | Column_3 | int | - |  |  |
| 4 | FAdjustPeriod | Column_4 | int | - |  |  |
| 5 | FVoucherID | Column_5 | int | - |  |  |
| 6 | FAccountID | Column_6 | int | - |  |  |
| 7 | FDetailID | Column_7 | int | - |  |  |
| 8 | FCurrencyID | Column_8 | int | - |  |  |
| 9 | FEntryID | Column_9 | int | - |  |  |
| 10 | FDC | Column_10 | int | - |  |  |
| 11 | FAmountFor | Column_11 | decimal(23,10) | 23 |  |  |
| 12 | FAmount | Column_12 | decimal(23,10) | 23 |  |  |
| 13 | FDebit | Column_13 | decimal(23,10) | 23 |  |  |
| 14 | FCredit | Column_14 | decimal(23,10) | 23 |  |  |
| 15 | FDebitFor | Column_15 | decimal(23,10) | 23 |  |  |
| 16 | FCreditFor | Column_16 | decimal(23,10) | 23 |  |  |
| 17 | FMeasureUnitID | Column_17 | int | - |  |  |
| 18 | FQuantity | Column_18 | int | - |  |  |
| 19 | FDebitQty | Column_19 | decimal(23,10) | 23 |  |  |
| 20 | FCreditQty | Column_20 | decimal(23,10) | 23 |  |  |
| 21 | FMcLdgNoCal | Column_21 | int | - |  |  |
| 22 | FTransferPL | Column_22 | int | - |  |  |

### 94. `TM_GL_ACCOUNTINFOMATION` — TM_GL_ACCOUNTINFOMATION(科目信息临时表)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTID | 科目内码 | int | - | ✓ |  |
| 2 | FNUMBER | 科目代码 | nvarchar(80) | 80 |  |  |
| 3 | FNAME | 科目名称 | nvarchar(80) | 80 |  |  |
| 4 | FACCTTBLID | 科目表内码 | int | - | ✓ |  |
| 5 | FGROUPID | 科目类别内码 | int | - | ✓ |  |
| 6 | FLEVEL | 级次 | int | - | ✓ |  |
| 7 | FPARENTID | 上级科目内码 | int | - | ✓ |  |
| 8 | FDETAILID | 核算项目组 | int | - | ✓ |  |
| 9 | FDC | 余额方向 | int | - | ✓ |  |
| 10 | FISQUANTITIES | 是否数量金额辅助核算 | char(1) | 1 |  |  |
| 11 | FUNITGROUPID | 单位组 | int | - |  |  |
| 12 | FUNITID | 缺省单位 | int | - |  |  |
| 13 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 14 | FISDETAIL | 是否明细科目 | char(1) | 1 | ✓ |  |
| 15 | FCURRENCYID | 币别内码 | int | - | ✓ |  |

### 95. `TM_GL_ACCOUNTOFFOREIGNCY` — TM_GL_ACCOUNTOFFOREIGNCY(外币核算科目信息临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTID | 科目内码 | int | - | ✓ |  |
| 2 | FLEVEL | 级次 | int | - | ✓ |  |
| 3 | FPARENTID | 上级科目内码 | int | - | ✓ |  |

### 96. `TM_GL_ACCOUTINITIALDATA` — TM_GL_ACCOUTINITIALDATA(科目初始数据临时表)

- 字段 **25** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPARENTID | 上级科目内码 | int | - | ✓ |  |
| 2 | FISDETAIL | 是否明细科目 | char(1) | 1 | ✓ |  |
| 3 | FITEMDETAILID | 核算项目组 | int | - | ✓ |  |
| 4 | FACCTID | 科目内码 | int | - | ✓ |  |
| 5 | FAcctNumber | 科目代码 | nvarchar(80) | 80 |  |  |
| 6 | FDC | 余额方向 | int | - | ✓ |  |
| 7 | FDCDesc | 余额方向描述 | nvarchar(30) | 30 |  |  |
| 8 | FYTDDEBIT | 本年累计借方本位币金额 | decimal(23,10) | 23 |  |  |
| 9 | FBEGINBALFORCREDIT | 期初原币贷方金额 | decimal(23,10) | 23 |  |  |
| 10 | FBEGINBALFORDEBIT | 期初原币借方金额 | decimal(23,10) | 23 |  |  |
| 11 | FENDBALANCEFOR | 期末原币金额 | decimal(23,10) | 23 |  |  |
| 12 | FCREDITFOR | 贷方原币金额 | decimal(23,10) | 23 |  |  |
| 13 | FDEBITFOR | 借方原币金额 | decimal(23,10) | 23 |  |  |
| 14 | FBEGINBALANCEFOR | 期初原币金额 | decimal(23,10) | 23 |  |  |
| 15 | FYTDAMOUNTFOR | 本年累计原币金额 | decimal(23,10) | 23 |  |  |
| 16 | FYTDCREDITFOR | 本年累计贷方原币金额 | decimal(23,10) | 23 |  |  |
| 17 | FYTDDEBITFOR | 本年累计借方原币金额 | decimal(23,10) | 23 |  |  |
| 18 | FBEGINBALCREDIT | 期初本位币贷方金额 | decimal(23,10) | 23 |  |  |
| 19 | FBEGINBALDEBIT | 期初本位币借方金额 | decimal(23,10) | 23 |  |  |
| 20 | FENDBALANCE | 期末本位币金额 | decimal(23,10) | 23 |  |  |
| 21 | FCREDIT | 贷方本位币金额 | decimal(23,10) | 23 |  |  |
| 22 | FDEBIT | 借方本位币金额 | decimal(23,10) | 23 |  |  |
| 23 | FBEGINBALANCE | 期初本位币金额 | decimal(23,10) | 23 |  |  |
| 24 | FYTDAMOUNT | 本年累计本位币金额 | decimal(23,10) | 23 |  |  |
| 25 | FYTDCREDIT | 本年累计贷方本位币金额 | decimal(23,10) | 23 |  |  |

### 97. `TM_GL_ACCTBEGINTRASACTOIN` — TM_GL_ACCTBEGINTRASACTOIN(凭证保存：开始事务)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTBOOKID | Column_1 | int | - |  |  |
| 2 | FYEAR | Column_2 | int | - |  |  |
| 3 | FPERIOD | Column_3 | int | - |  |  |
| 4 | FACCOUNTID | Column_4 | int | - |  |  |
| 5 | FDETAILID | Column_5 | int | - |  |  |
| 6 | FCURRENCYID | Column_6 | int | - |  |  |
| 7 | FDEBITFOR | Column_7 | decimal(23,10) | 23 |  |  |
| 8 | FDEBIT | Column_8 | decimal(23,10) | 23 |  |  |
| 9 | FCREDITFOR | Column_9 | decimal(23,10) | 23 |  |  |
| 10 | FCREDIT | Column_10 | decimal(23,10) | 23 |  |  |
| 11 | FADJUSTPERIOD | Column_11 | int | - |  |  |

### 98. `TM_GL_ACCTENDTRASACTOIN` — TM_GL_ACCTENDTRASACTOIN(凭证保存：结束事务)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTBOOKID | Column_1 | int | - |  |  |
| 2 | FYEAR | Column_2 | int | - |  |  |
| 3 | FPERIOD | Column_3 | int | - |  |  |
| 4 | FACCOUNTID | Column_4 | int | - |  |  |
| 5 | FDETAILID | Column_5 | int | - |  |  |
| 6 | FCURRENCYID | Column_6 | int | - |  |  |
| 7 | FDEBITFOR | Column_7 | decimal(23,10) | 23 |  |  |
| 8 | FDEBIT | Column_8 | decimal(23,10) | 23 |  |  |
| 9 | FCREDITFOR | Column_9 | decimal(23,10) | 23 |  |  |
| 10 | FCREDIT | Column_10 | decimal(23,10) | 23 |  |  |
| 11 | FADJUSTPERIOD | Column_11 | int | - |  |  |

### 99. `TM_GL_AMOUNT` — TM_GL_AMOUNT(借贷方金额)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTemplateID | FTemplateID | nvarchar(510) | 510 |  |  |
| 2 | FTmplGroupID | FTmplGroupID | nvarchar(510) | 510 |  |  |
| 3 | FSourceBillKey | FSourceBillKey | nvarchar(510) | 510 |  |  |
| 4 | FSourceBillID | FSourceBillID | int | - |  |  |
| 5 | FSourceBillNo | FSourceBillNo | nvarchar(510) | 510 |  |  |
| 6 | FVchDateX | FVchDateX | datetime | - | ✓ |  |
| 7 | FYEAR | FYEAR | int | - | ✓ |  |
| 8 | FPERIOD | FPERIOD | int | - | ✓ |  |
| 9 | FDC | FDC | smallint | - | ✓ |  |
| 10 | FAmountFor | FAmountFor | decimal(23,10) | 23 | ✓ |  |
| 11 | FAmount | FAmount | decimal(23,10) | 23 | ✓ |  |
| 12 | FDebit | FDebit | decimal(23,10) | 23 | ✓ |  |
| 13 | FCredit | FCredit | decimal(23,10) | 23 | ✓ |  |
| 14 | FDiff | FDiff | decimal(23,10) | 23 | ✓ |  |

### 100. `TM_GL_AccountBalance` — TM_GL_AccountBalance（科目余额临时表）

- 字段 **39** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBalanceTotal | 余额统计 | int | - |  |  |
| 2 | FACCTID | 科目ID | int | - |  |  |
| 3 | FBALANCEID | 余额ID | nvarchar(80) | 80 |  |  |
| 4 | FBALANCENAME | 余额名称 | nvarchar(800) | 800 |  |  |
| 5 | FLEVEL | 级别 | int | - |  |  |
| 6 | FDC | 方向 | int | - |  |  |
| 7 | FITEMDETAILID | 维度 | int | - |  |  |
| 8 | FPARENTID | 父ID | int | - |  |  |
| 9 | FGROUPID | 组织 | int | - |  |  |
| 10 | FDETAILID | 核算维度 | int | - |  |  |
| 11 | FDETAILNUMBER | 维度内码 | nvarchar(100) | 100 |  |  |
| 12 | FDETAILNAME | 维度名称 | nvarchar(800) | 800 |  |  |
| 13 | FCyID | 币别 | int | - |  |  |
| 14 | FCyName | 币别名称 | nvarchar(80) | 80 |  |  |
| 15 | FISDETAIL | 是否维度 | char(1) | 1 |  |  |
| 16 | FAMOUNTDIGITS | 精度 | int | - |  |  |
| 17 | FBeginBalanceFor | 期初原币金额 | decimal(23,10) | 23 |  |  |
| 18 | FBeginBalanceLocal | 期初本位币金额 | decimal(23,10) | 23 |  |  |
| 19 | FEndBalanceFor | 期末原币金额 | decimal(23,10) | 23 |  |  |
| 20 | FEndBalanceLocal | 期末本位币金额 | decimal(23,10) | 23 |  |  |
| 21 | FDebit | 借方原币金额 | decimal(23,10) | 23 |  |  |
| 22 | FDebitLocal | 借方本位币金额 | decimal(23,10) | 23 |  |  |
| 23 | FCredit | 贷方原币金额 | decimal(23,10) | 23 |  |  |
| 24 | FCreditLocal | 贷方本位币金额 | decimal(23,10) | 23 |  |  |
| 25 | FYtdDebit | 本年累计借方原币金额 | decimal(23,10) | 23 |  |  |
| 26 | FYtdDebitLocal | 本年累计借方本位币金额 | decimal(23,10) | 23 |  |  |
| 27 | FYtdCredit | 本年累计贷方原币金额 | decimal(23,10) | 23 |  |  |
| 28 | FYtdCreditLocal | 本年累计贷方本位币金额 | decimal(23,10) | 23 |  |  |
| 29 | FBeginDebit | 期初借方原币金额 | decimal(23,10) | 23 |  |  |
| 30 | FBeginDebitLocal | 期初借方本币金额 | decimal(23,10) | 23 |  |  |
| 31 | FBeginCredit | 期初贷方原币金额 | decimal(23,10) | 23 |  |  |
| 32 | FBeginCreditLocal | 期初贷方本币金额 | decimal(23,10) | 23 |  |  |
| 33 | FEndDebit | 期末借方原币金额 | decimal(23,10) | 23 |  |  |
| 34 | FEndDebitLocal | 期末借方本币金额 | decimal(23,10) | 23 |  |  |
| 35 | FEndCredit | 期末贷方原币金额 | decimal(23,10) | 23 |  |  |
| 36 | FEndCreditLocal | 期末贷方本币金额 | decimal(23,10) | 23 |  |  |
| 37 | FDataType | 类型 | int | - |  |  |
| 38 | FACCTBOOKFAMOUNTDIGITS | 账簿金额 | int | - |  |  |
| 39 | FIDENTITYID | 自增ID | int | - |  |  |

### 101. `TM_GL_AccountBalanceData` — TM_GL_AccountBalanceData（存放科目余额表临时数据）

- 字段 **39** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBalanceTotal | 总计 | int | - |  |  |
| 2 | FACCTID | 科目ID | int | - |  |  |
| 3 | FBALANCEID | 科目 | nvarchar(800) | 800 |  |  |
| 4 | FBALANCENAME | 科目名称 | nvarchar(800) | 800 |  |  |
| 5 | FLEVEL | 级别 | int | - |  |  |
| 6 | FDC | 方向 | int | - |  |  |
| 7 | FITEMDETAILID | 核算维度项 | int | - |  |  |
| 8 | FPARENTID | 父ID | int | - |  |  |
| 9 | FGROUPID | 组ID | int | - |  |  |
| 10 | FDETAILID | 核算维度 | int | - |  |  |
| 11 | FDETAILNUMBER | 核算维度编码 | varchar(4000) | 4000 |  |  |
| 12 | FDETAILNAME | 核算维度名称 | nvarchar(2000) | 2000 |  |  |
| 13 | FCyID | 类别 | int | - |  |  |
| 14 | FCyName | 名称 | nvarchar(80) | 80 |  |  |
| 15 | FISDETAIL | 是否明细 | char(1) | 1 |  |  |
| 16 | FAMOUNTDIGITS | 金额 | int | - |  |  |
| 17 | FBeginBalanceFor | 期初余额 | decimal(23,10) | 23 |  |  |
| 18 | FBeginBalanceLocal | 期初余额本位币 | decimal(23,10) | 23 |  |  |
| 19 | FEndBalanceFor | 期末余额 | decimal(23,10) | 23 |  |  |
| 20 | FEndBalanceLocal | 期末余额本位币 | decimal(23,10) | 23 |  |  |
| 21 | FDebit | 借方 | decimal(23,10) | 23 |  |  |
| 22 | FDebitLocal | 借方本位币 | decimal(23,10) | 23 |  |  |
| 23 | FCredit | 贷方 | decimal(23,10) | 23 |  |  |
| 24 | FCreditLocal | 贷方本位币 | decimal(23,10) | 23 |  |  |
| 25 | FYtdDebit | 借方年度累计 | decimal(23,10) | 23 |  |  |
| 26 | FYtdDebitLocal | 借方年度累计本位币 | decimal(23,10) | 23 |  |  |
| 27 | FYtdCredit | 贷方年度累计 | decimal(23,10) | 23 |  |  |
| 28 | FYtdCreditLocal | 贷方年度累计本本位币 | decimal(23,10) | 23 |  |  |
| 29 | FBeginDebit | 期初借方 | decimal(23,10) | 23 |  |  |
| 30 | FBeginDebitLocal | 期初借方本位币 | decimal(23,10) | 23 |  |  |
| 31 | FBeginCredit | 期初贷方 | decimal(23,10) | 23 |  |  |
| 32 | FBeginCreditLocal | 期初贷方本位币 | decimal(23,10) | 23 |  |  |
| 33 | FEndDebit | 期末借方 | decimal(23,10) | 23 |  |  |
| 34 | FEndDebitLocal | 期末借方本位币 | decimal(23,10) | 23 |  |  |
| 35 | FEndCredit | 期末贷方 | decimal(23,10) | 23 |  |  |
| 36 | FEndCreditLocal | 期末贷方本位币 | decimal(23,10) | 23 |  |  |
| 37 | FDataType | 数据类型 | int | - |  |  |
| 38 | FACCTBOOKFAMOUNTDIGITS | 账簿金额 | int | - |  |  |
| 39 | FIDENTITYID | 分录行 | int | - |  |  |

### 102. `TM_GL_AccountDataForPag` — TM_GL_AccountDataForPag(科目数据分页临时表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTID | FACCTID | int | - | ✓ |  |
| 2 | FNUMBER | FNUMBER | nvarchar(80) | 80 | ✓ |  |
| 3 | FNAME | FNAME | nvarchar(80) | 80 | ✓ |  |
| 4 | FFULLNAME | FFULLNAME | nvarchar(500) | 500 | ✓ |  |
| 5 | FDETAILID | FDETAILID | int | - |  |  |
| 6 | FITEMDETAILID | FITEMDETAILID | int | - |  |  |
| 7 | FISDETAIL | FISDETAIL | int | - | ✓ |  |
| 8 | FCurrencyID | FCurrencyID | int | - | ✓ |  |
| 9 | FBEGINBALANCEFOR | FBEGINBALANCEFOR | decimal(23,10) | 23 | ✓ |  |
| 10 | FDEBITFOR | FDEBITFOR | decimal(23,10) | 23 | ✓ |  |
| 11 | FCREDITFOR | FCREDITFOR | decimal(23,10) | 23 | ✓ |  |
| 12 | FENDBALANCEFOR | FENDBALANCEFOR | decimal(23,10) | 23 | ✓ |  |

### 103. `TM_GL_AccountItemBalance` — TM_GL_AccountItemBalance（存放核算维度余额临时表）

- 字段 **44** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFLEXLEVEL | 级次 | int | - |  |  |
| 2 | FGROUPID | 分组 | int | - |  |  |
| 3 | FPARENTGROUPID | 父级分组ID | int | - |  |  |
| 4 | FFULLPARENTID | 路径 | varchar(500) | 500 |  |  |
| 5 | FDataType | 类型 | int | - |  |  |
| 6 | FACCTID | 科目ID | int | - |  |  |
| 7 | FYEAR | 年度 | int | - |  |  |
| 8 | FPERIOD | 期间 | int | - |  |  |
| 9 | FDETAILID | 核算维度 | int | - |  |  |
| 10 | FNUMBER | 编码 | nvarchar(100) | 100 |  |  |
| 11 | FDETAILNUMBER | 核算维度编码 | nvarchar(100) | 100 |  |  |
| 12 | FNAME | 名称 | nvarchar(800) | 800 |  |  |
| 13 | FDETAILNAME | 维度名称 | nvarchar(800) | 800 |  |  |
| 14 | FCURRENCYID | 币别 | int | - |  |  |
| 15 | FCURRENCYNAME | 币别名称 | nvarchar(80) | 80 |  |  |
| 16 | FUNIT | 单位 | nvarchar(80) | 80 |  |  |
| 17 | FBEGINDEBITQTY | 期初借方数量 | decimal(23,10) | 23 |  |  |
| 18 | FBEGINDEBITPRICE | 期初借方单价 | decimal(23,10) | 23 |  |  |
| 19 | FBEGINDEBIT | 借方起始余额 | decimal(23,10) | 23 |  |  |
| 20 | FBEGINCREDITQTY | 期初贷方数量 | decimal(23,10) | 23 |  |  |
| 21 | FBEGINCREDITPRICE | 期初贷方单价 | decimal(23,10) | 23 |  |  |
| 22 | FBEGINCREDIT | 贷方起始余额 | decimal(23,10) | 23 |  |  |
| 23 | FDEBITQTY | 借方数量 | decimal(23,10) | 23 |  |  |
| 24 | FDEBITPRICE | 借方单价 | decimal(23,10) | 23 |  |  |
| 25 | FCREDITQTY | 贷方数量 | decimal(23,10) | 23 |  |  |
| 26 | FCREDITPRICE | 贷方单价 | decimal(23,10) | 23 |  |  |
| 27 | FDebit | 借方发生额 | decimal(23,10) | 23 |  |  |
| 28 | FYTDDEBITQTY | 本年累计借方数量 | decimal(23,10) | 23 |  |  |
| 29 | FYTDDEBITPRICE | 本年累计借方单价 | decimal(23,10) | 23 |  |  |
| 30 | FCredit | 贷方发生额 | decimal(23,10) | 23 |  |  |
| 31 | FYTDCREDITQTY | 本年累计贷方数量 | decimal(23,10) | 23 |  |  |
| 32 | FYTDCREDITPRICE | 本年累计贷方单价 | decimal(23,10) | 23 |  |  |
| 33 | FYtdDebit | 借方累计金额 | decimal(23,10) | 23 |  |  |
| 34 | FENDDEBITQTY | 期末借方数量 | decimal(23,10) | 23 |  |  |
| 35 | FENDDEBITPRICE | 期末借方单价 | decimal(23,10) | 23 |  |  |
| 36 | FYtdCredit | 贷方累计金额 | decimal(23,10) | 23 |  |  |
| 37 | FENDCREDITQTY | 期末贷方数量 | decimal(23,10) | 23 |  |  |
| 38 | FENDCREDITPRICE | 期末贷方单价 | decimal(23,10) | 23 |  |  |
| 39 | FEndDebit | 借方期末余额 | decimal(23,10) | 23 |  |  |
| 40 | FEndCredit | 贷方期末余额 | decimal(23,10) | 23 |  |  |
| 41 | FUNITDIGITS | 单位精度 | int | - |  |  |
| 42 | FAMOUNTDIGITS | 总计 | int | - |  |  |
| 43 | FPRICEDIGITS | 单价精度 | int | - |  |  |
| 44 | FIDENTITYID | 自增 | int | - |  |  |

### 104. `TM_GL_AccountItemUsedFlex` — TM_GL_AccountItemUsedFlex（科目余额表中存放使用到的核算维度信息）

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFLEXLEVEL | 级次 | int | - |  |  |
| 2 | FGROUPID | 分组 | int | - |  |  |
| 3 | FPARENTGROUPID | 父级分组ID | int | - |  |  |
| 4 | FFULLPARENTID | 路径 | varchar(500) | 500 |  |  |
| 5 | FFLEXNUMBER | 核算维度编码 | nvarchar(50) | 50 |  |  |
| 6 | FDETAILID | 核算维度 | int | - |  |  |
| 7 | FID | ID | nvarchar(50) | 50 |  | PK |
| 8 | FNUMBER | 编码 | nvarchar(100) | 100 |  |  |
| 9 | FNAME | 名称 | nvarchar(800) | 800 |  |  |

### 105. `TM_GL_AcctDataForPag` — TM_GL_AcctDataForPag(科目数据分页临时表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTID | FACCTID | int | - | ✓ |  |
| 2 | FNUMBER | FNUMBER | nvarchar(80) | 80 | ✓ |  |
| 3 | FNAME | FNAME | nvarchar(80) | 80 | ✓ |  |
| 4 | FFULLNAME | FFULLNAME | nvarchar(500) | 500 | ✓ |  |
| 5 | FDETAILID | FDETAILID | int | - | ✓ |  |
| 6 | FITEMDETAILID | FITEMDETAILID | int | - | ✓ |  |
| 7 | FISDETAIL | FISDETAIL | char(1) | 1 | ✓ |  |
| 8 | FInUsed | FInUsed | int | - | ✓ |  |
| 9 | FHaveDCAmt | FHaveDCAmt | int | - | ✓ |  |
| 10 | FHaveBalance | FHaveBalance | int | - | ✓ |  |

### 106. `TM_GL_AcctDataForPaging` — TM_GL_AcctDataForPaging(科目数据分页临时表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTID | FACCTID | int | - | ✓ |  |
| 2 | FNUMBER | FNUMBER | nvarchar(80) | 80 | ✓ |  |
| 3 | FNAME | FNAME | nvarchar(80) | 80 | ✓ |  |
| 4 | FFULLNAME | FFULLNAME | nvarchar(500) | 500 | ✓ |  |
| 5 | FDETAILID | FDETAILID | int | - | ✓ |  |
| 6 | FITEMDETAILID | FITEMDETAILID | int | - | ✓ |  |
| 7 | FISDETAIL | FISDETAIL | int | - | ✓ |  |
| 8 | FBEGINBALANCEFOR | FBEGINBALANCEFOR | decimal(23,10) | 23 | ✓ |  |
| 9 | FDEBITFOR | FDEBITFOR | decimal(23,10) | 23 | ✓ |  |
| 10 | FCREDITFOR | FCREDITFOR | decimal(23,10) | 23 | ✓ |  |
| 11 | FENDBALANCEFOR | FENDBALANCEFOR | decimal(23,10) | 23 | ✓ |  |

### 107. `TM_GL_AcctVchBalance` — TM_GL_AcctVchBalance(科目余额临时表)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | ID | ID | int | - | ✓ |  |
| 2 | FDetailID | FDetailID | int | - | ✓ |  |
| 3 | FAccountID | FAccountID | int | - | ✓ |  |
| 4 | FCurrencyID | FCurrencyID | int | - | ✓ |  |
| 5 | FACCOUNTBOOKID | FACCOUNTBOOKID | int | - | ✓ |  |
| 6 | FYear | FYear | int | - |  |  |
| 7 | Fperiod | Fperiod | int | - |  |  |
| 8 | FDEBIT | FDEBIT | decimal(23,10) | 23 |  |  |
| 9 | FCREDIT | FCREDIT | decimal(23,10) | 23 |  |  |
| 10 | FBeginBalance | FBeginBalance | decimal(23,10) | 23 |  |  |
| 11 | FEXPLANATION | FEXPLANATION | nvarchar(50) | 50 |  |  |
| 12 | FDEBITFOR | FDEBITFOR | decimal(23,10) | 23 |  |  |
| 13 | FCREDITFOR | FCREDITFOR | decimal(23,10) | 23 |  |  |
| 14 | FBeginBalanceFor | FBeginBalanceFor | decimal(23,10) | 23 |  |  |

### 108. `TM_GL_BALANCE` — TM_GL_BALANCE（科目余额临时表）

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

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

### 109. `TM_GL_BALANCEINITIAL` — TM_GL_BALANCEINITIAL(科目余额初始化临时表)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |
| 2 | FYEAR | 年度 | int | - | ✓ |  |
| 3 | FPERIOD | 期间 | int | - | ✓ |  |
| 4 | FACCOUNTID | 科目内码 | int | - | ✓ |  |
| 5 | FDETAILID | 核算维度组合内码 | int | - | ✓ |  |
| 6 | FCURRENCYID | 币别内码 | int | - | ✓ |  |
| 7 | FBEGINBALANCEFOR | 期初原币金额 | decimal(23,10) | 23 |  |  |
| 8 | FBEGINBALANCE | 期初本位币金额 | decimal(23,10) | 23 |  |  |
| 9 | FDEBITFOR | 借方原币金额 | decimal(23,10) | 23 |  |  |
| 10 | FDEBIT | 借方本位币金额 | decimal(23,10) | 23 |  |  |
| 11 | FCREDITFOR | 贷方原币金额 | decimal(23,10) | 23 |  |  |
| 12 | FCREDIT | 贷方本位币金额 | decimal(23,10) | 23 |  |  |
| 13 | FYTDDEBITFOR | 本年累计借方原币金额 | decimal(23,10) | 23 |  |  |
| 14 | FYTDDEBIT | 本年累计借方本位币金额 | decimal(23,10) | 23 |  |  |
| 15 | FYTDCREDITFOR | 本年累计贷方原币金额 | decimal(23,10) | 23 |  |  |
| 16 | FYTDCREDIT | 本年累计贷方本位币金额 | decimal(23,10) | 23 |  |  |
| 17 | FENDBALANCEFOR | 期末原币金额 | decimal(23,10) | 23 |  |  |
| 18 | FENDBALANCE | 期末本位币金额 | decimal(23,10) | 23 |  |  |
| 19 | FADJUSTPERIOD | 调整期 | int | - | ✓ |  |
| 20 | FYTDAMOUNT | 本年累计本位币金额 | decimal(23,10) | 23 |  |  |
| 21 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 |  |  |
| 22 | FYTDAMOUNTFOR | 本年累计原币金额 | decimal(23,10) | 23 |  |  |
| 23 | FAMOUNT | 本位币金额 | decimal(23,10) | 23 |  |  |
| 24 | FPARENTID | 父科目ID | int | - |  |  |
| 25 | FLEVEL | 科目级别 | int | - |  |  |
| 26 | FDC | 借贷方向 | int | - |  |  |
| 27 | FDETAIL | 是否明细科目 | int | - |  |  |

### 110. `TM_GL_BILLDATAINFOR` — TM_GL_BILLDATAINFOR(存放业务单据id)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLPKID | 单据主键 | int | - | ✓ |  |
| 2 | FBILLNO | 单据编号 | nvarchar(50) | 50 | ✓ |  |
| 3 | FBILLTYPE | 单据类型 | nvarchar(100) | 100 | ✓ |  |
| 4 | FCORRESPONDORGID | Column_4 | int | - |  |  |
| 5 | FAcctOrgID | Column_5 | int | - |  |  |

### 111. `TM_GL_BROKENVCHNO` — TM_GL_BROKENVCHNO(断号凭证)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FYEAR | 年 | int | - | ✓ |  |
| 2 | FPeriod | 期间 | int | - | ✓ |  |
| 3 | FName | 凭证字名称 | nvarchar(50) | 50 | ✓ |  |
| 4 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |

### 112. `TM_GL_BalanceFor` — TM_GL_BalanceFor(余额数据临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FIDENTITYID | FIDENTITYID | int | - | ✓ |  |
| 2 | FDC | FDC | nvarchar(10) | 10 | ✓ |  |
| 3 | FBALANCESFor | FBALANCESFor | decimal(23,10) | 23 | ✓ |  |
| 4 | FBALANCES | FBALANCES | decimal(23,10) | 23 | ✓ |  |

### 113. `TM_GL_BalanceFromVchentry` — TM_GL_BalanceFromVchentry（核算维度明细账存放日期范围的发生额临时表）

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSIGN | 标识 | int | - |  |  |
| 2 | FACCTID | 科目 | int | - |  |  |
| 3 | FYEAR | 年 | int | - |  |  |
| 4 | FPERIOD | 期间 | int | - |  |  |
| 5 | FDETAILID | 核算维度 | int | - |  |  |
| 6 | FAMOUNTFOR | 发生额 | decimal(23,10) | 23 |  |  |
| 7 | FDEBIT | 借 | decimal(23,10) | 23 |  |  |
| 8 | FDEBITFor | 外币借 | decimal(23,10) | 23 |  |  |
| 9 | FCREDIT | 袋 | decimal(23,10) | 23 |  |  |
| 10 | FCREDITFor | 外币贷 | decimal(23,10) | 23 |  |  |
| 11 | FDC | 方向 | smallint | - |  |  |
| 12 | FENDBALANCE | 期末余额 | decimal(23,10) | 23 |  |  |
| 13 | FENDBALANCEFor | 期末外币余额 | decimal(23,10) | 23 |  |  |

### 114. `TM_GL_BalanceProfit` — TM_GL_BalanceProfit（损益临时表）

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

### 115. `TM_GL_BasicDetailID` — TM_GL_BasicDetailID(核算维度对应基础资料ID)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTID | FACCTID | int | - | ✓ |  |
| 2 | FDetailID | FDetailID | nvarchar(50) | 50 | ✓ |  |
| 3 | FFLEXNUMBER | FFLEXNUMBER | nvarchar(50) | 50 | ✓ |  |
| 4 | FNUMBER | FNUMBER | nvarchar(50) | 50 | ✓ |  |
| 5 | FNAME | FNAME | nvarchar(500) | 500 | ✓ |  |
| 6 | FBeginBalanceFor | FBeginBalanceFor | decimal(23,10) | 23 | ✓ |  |
| 7 | FDebitFor | FDebitFor | decimal(23,10) | 23 | ✓ |  |
| 8 | FCreditFor | FCreditFor | decimal(23,10) | 23 | ✓ |  |
| 9 | FEndBalanceFor | FEndBalanceFor | decimal(23,10) | 23 | ✓ |  |
| 10 | FBeginBalance | FBeginBalance | decimal(23,10) | 23 | ✓ |  |
| 11 | FDebit | FDebit | decimal(23,10) | 23 | ✓ |  |
| 12 | FCredit | FCredit | decimal(23,10) | 23 | ✓ |  |
| 13 | FEndBalance | FEndBalance | decimal(23,10) | 23 | ✓ |  |

### 116. `TM_GL_BillDataID` — TM_GL_BillDataID(业务单据ID临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLPKID | FBILLPKID | int | - | ✓ |  |
| 2 | FBILLNO | FBILLNO | nvarchar(50) | 50 | ✓ |  |
| 3 | FBILLTYPE | FBILLTYPE | nvarchar(100) | 100 | ✓ |  |

### 117. `TM_GL_BizVchToGLVch` — TM_GL_BizVchToGLVch(业务凭证关联总账凭证临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBizVoucherId | FBizVoucherId | int | - | ✓ |  |
| 2 | FGLVoucherId | FGLVoucherId | int | - | ✓ |  |

### 118. `TM_GL_BookAcctBalance` — TM_GL_BookAcctBalance(账簿科目余额临时表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTBOOKID | FACCOUNTBOOKID | int | - | ✓ |  |
| 2 | FYEAR | FYEAR | int | - | ✓ |  |
| 3 | FPERIOD | FPERIOD | int | - | ✓ |  |
| 4 | FACCOUNTID | FACCOUNTID | int | - | ✓ |  |
| 5 | FDETAILID | FDETAILID | int | - | ✓ |  |
| 6 | FCURRENCYID | FCURRENCYID | int | - | ✓ |  |
| 7 | FDEBITFOR | FDEBITFOR | decimal(23,10) | 23 |  |  |
| 8 | FDEBIT | FDEBIT | decimal(23,10) | 23 |  |  |
| 9 | FCREDITFOR | FCREDITFOR | decimal(23,10) | 23 |  |  |
| 10 | FCREDIT | FCREDIT | decimal(23,10) | 23 |  |  |
| 11 | FADJUSTPERIOD | FADJUSTPERIOD | decimal(23,10) | 23 |  |  |

### 119. `TM_GL_BrokenVchGroupNo` — TM_GL_BrokenVchGroupNo（断号凭证表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FYEAR | 年 | int | - | ✓ |  |
| 2 | FPeriod | 期 | int | - | ✓ |  |
| 3 | FName | 凭证字名称 | nvarchar(50) | 50 | ✓ |  |
| 4 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |
| 5 | FIDENTITYID | 序号 | int | - | ✓ |  |

### 120. `TM_GL_CASHFLOWALLOCATE` — TM_GL_CASHFLOWALLOCATE(现金流量分配临时表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTID | 会计科目 | int | - | ✓ |  |
| 2 | FENTRYID | 凭证分录内码 | int | - | ✓ | PK |
| 3 | FSIDEENTRYID | 对方分录ID | int | - | ✓ |  |
| 4 | FSIDEACCOUNTID | 现金科目ID | int | - | ✓ |  |
| 5 | FCFITEMID | 现金流量主表项目 | int | - | ✓ |  |
| 6 | FCFSUBITEMID | 现金流量附表项目 | int | - | ✓ |  |
| 7 | FAMOUNT | 现金流量本位币 | decimal(23,10) | 23 | ✓ |  |
| 8 | FAMOUNTFOR | 现金流量原币金额 | decimal(23,10) | 23 | ✓ |  |

### 121. `TM_GL_CASHFLOWBALDATA` — TM_GL_CASHFLOWBALDATA(指定范围现金流量数据临时表)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBookNumber | 账簿编号 | nvarchar(30) | 30 | ✓ |  |
| 2 | FYEAR | 年度 | int | - | ✓ |  |
| 3 | FPERIOD | 期间 | int | - | ✓ |  |
| 4 | FFexDetailId | 核算维度 | int | - | ✓ |  |
| 5 | FItemNumber | 主表项目编码 | nvarchar(30) | 30 |  |  |
| 6 | FItemParentId | 主表项目上级流量项目 | int | - |  |  |
| 7 | FItemLevel | 主表项目级次 | int | - |  |  |
| 8 | FItemIsDetail | 主表项目是否明细 | char(1) | 1 |  |  |
| 9 | FITEMDIRECTION | 主表项目方向 | int | - |  |  |
| 10 | FITEMTYPEID | 主表项目类型 | int | - |  |  |
| 11 | FSubItemNumber | 附表项目编码 | nvarchar(30) | 30 |  |  |
| 12 | FSubItemParentId | 附表项目上级流量项目 | int | - |  |  |
| 13 | FSubItemLevel | 附表项目级次 | int | - |  |  |
| 14 | FSubItemIsDetail | 附表项目是否明细 | char(1) | 1 |  |  |
| 15 | FSubITEMDIRECTION | 附表项目方向 | int | - |  |  |
| 16 | FCyNumber | 币别编号 | nvarchar(30) | 30 | ✓ |  |
| 17 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FAMOUNT | 本位币 | decimal(23,10) | 23 | ✓ |  |

### 122. `TM_GL_CASHFLOWBALDETAILDATA` — TM_GL_CASHFLOWBALDETAILDATA(指定范围现金流量明细数据临时表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBookNumber | 账簿编号 | nvarchar(30) | 30 | ✓ |  |
| 2 | FYEAR | 年度 | int | - | ✓ |  |
| 3 | FPERIOD | 期间 | int | - | ✓ |  |
| 4 | FItemNumber | 现金流量项目编码 | nvarchar(30) | 30 |  |  |
| 5 | FItemParentId | 现金流量项目上级流量项目 | int | - |  |  |
| 6 | FItemLevel | 现金流量项目级次 | int | - |  |  |
| 7 | FItemIsDetail | 现金流量项目是否明细 | char(1) | 1 |  |  |
| 8 | FITEMDIRECTION | 现金流量项目方向 | int | - |  |  |
| 9 | FCyNumber | 币别编号 | nvarchar(30) | 30 | ✓ |  |
| 10 | FFexDetailId | 核算维度 | int | - | ✓ |  |
| 11 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FAMOUNT | 本位币 | decimal(23,10) | 23 | ✓ |  |

### 123. `TM_GL_CASHFLOWCHECKSUBITEM` — TM_GL_CASHFLOWCHECKSUBITEM(现金流量分配检查附表项目)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAccountId | 会计科目 | int | - | ✓ |  |
| 2 | FIsCash | 现金科目标志 | char(1) | 1 |  |  |
| 3 | FIsBank | 银行科目标志 | char(1) | 1 |  |  |
| 4 | FIsCashflow | 是否现金流量 | char(1) | 1 |  |  |
| 5 | FIsPL | 是否损益类科目 | char(1) | 1 | ✓ |  |
| 6 | FSideAccountId | 现金科目ID | int | - | ✓ |  |
| 7 | FSideIsPL | 对方科目是否损益类科目 | char(1) | 1 | ✓ |  |
| 8 | FCFItemId | 现金流量主表项目 | int | - | ✓ |  |
| 9 | FGroupTypeId | 现金流量项目类别ID | int | - |  |  |
| 10 | FCFSubItemId | 现金流量附表项目 | int | - | ✓ |  |

### 124. `TM_GL_CashflowInitBalance` — TM_GL_CashflowInitBalance（存放现金流量项目初始余额数据临时表）

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FIDENTITYID | 标识 | int | - |  |  |
| 2 | FNAME | 名称 | nvarchar(100) | 100 |  |  |
| 3 | FNUMBER | 编码 | nvarchar(40) | 40 |  |  |
| 4 | FITEMNO | 项目编码 | nvarchar(40) | 40 |  |  |
| 5 | FITEMID | 项目ID | int | - |  |  |
| 6 | FITEMTYPEID | 项目类别内码 | int | - |  |  |
| 7 | FITEMGROUPID | 项目分类 | int | - |  |  |
| 8 | FITEMTYPEDESC | 项目描述 | nvarchar(30) | 30 |  |  |
| 9 | FISDETAIL | 是否明细 | int | - |  |  |
| 10 | FLEVEL | 级次 | int | - |  |  |
| 11 | FDIRECTION | 方向 | int | - |  |  |
| 12 | FNEEDNO | 所需编码 | int | - |  |  |

### 125. `TM_GL_CashierRecheckVoucher` — TM_GL_CashierRecheckVoucher（出纳复核凭证临时表）

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 内码 | int | - | ✓ |  |
| 2 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |
| 3 | FACCOUNTBOOKNAME | 账簿名称 | varchar(100) | 100 |  |  |
| 4 | FYEAR | 年 | int | - | ✓ |  |
| 5 | FPERIOD | 期 | int | - | ✓ |  |
| 6 | FVCHGROUPNAME | 内码名称 | varchar(100) | 100 |  |  |
| 7 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |
| 8 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 9 | FCASHIERID | 出纳 | int | - | ✓ |  |
| 10 | FCHECKERID | 审核 | int | - | ✓ |  |
| 11 | FPOSTED | 是否过账 | char(1) | 1 | ✓ |  |
| 12 | FINVALIDERID | 作废人 | int | - |  |  |
| 13 | FINVALID | 是否作废凭证 | char(1) | 1 |  |  |
| 14 | FSYSTEMID | 来源系统标识 | varchar(36) | 36 |  |  |
| 15 | FISSUCCESS | 操作是否成功标识 | int | - |  |  |
| 16 | FISOPERATE | 操作是否操作标识 | int | - |  |  |
| 17 | FRESULT | 操作结果 | varchar(200) | 200 |  |  |
| 18 | FCURRENTYEAR | 所在账簿的年度 | int | - |  |  |
| 19 | FACCTORGID | 核算组织内码 | int | - | ✓ |  |
| 20 | FCURRENTPERIOD | 所在账簿的期间 | int | - |  |  |

### 126. `TM_GL_CheckingAccountDATA` — TM_GL_CheckingAccountDATA（对账中用来存放最终显示的数据）

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | ACCOUNTID | 科目ID | varchar(2000) | 2000 |  |  |
| 2 | ACCOUNTNAME | 科目名称 | nvarchar(2000) | 2000 |  |  |
| 3 | DETAILNUMBER | 核算维度编码 | varchar(1000) | 1000 |  |  |
| 4 | DETAILNAME | 核算维度名称 | nvarchar(1000) | 1000 |  |  |
| 5 | GLBEGINAMOUNTFOR | 总账期初余额 | decimal(23,10) | 23 |  |  |
| 6 | GLCURRINCREASEAMOUNTFOR | 总账本期增加额 | decimal(23,10) | 23 |  |  |
| 7 | GLCURRRELEASEAMOUNTFOR | 总账本期减少 | decimal(23,10) | 23 |  |  |
| 8 | BBEGINAMOUNT | 业务期初余额 | decimal(23,10) | 23 |  |  |
| 9 | BCURRINCREASEAMOUNT | 业务本期增加 | decimal(23,10) | 23 |  |  |
| 10 | BCURRRELEASEAMOUNT | 业务本期减少 | decimal(23,10) | 23 |  |  |
| 11 | FENTRYID | 方案分录ID | int | - |  | PK |
| 12 | FSOURCEBILL | 来源 | varchar(50) | 50 |  |  |
| 13 | FITEMID | 核算维度的值FMASTERID | varchar(50) | 50 |  |  |

### 127. `TM_GL_CheckingAccountGL` — TM_GL_CheckingAccountGL（对账中用来存放总账的数据）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - |  | PK |
| 2 | DETAILNUMBER | 核算维度编码 | varchar(2000) | 2000 |  |  |
| 3 | DETAILNAME | 核算维度名称 | nvarchar(2000) | 2000 |  |  |
| 4 | FITEMID | FMASTERID | varchar(50) | 50 |  |  |
| 5 | GLBEGINAMOUNTFOR | 总账期初 | decimal(23,10) | 23 |  |  |
| 6 | GLCURRINCREASEAMOUNTFOR | 总账增加 | decimal(23,10) | 23 |  |  |
| 7 | GLCURRRELEASEAMOUNTFOR | 总账减少 | decimal(23,10) | 23 |  |  |

### 128. `TM_GL_ClosingAccountReport` — TM_GL_ClosingAccountReport(期末结账报告临时表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTBOOKID | 账簿编号 | int | - |  |  |
| 2 | FACCOUNTBOOK | 账簿名称 | nvarchar(80) | 80 |  |  |
| 3 | FYEARANDPERIOD | 结账后期间 | nvarchar(80) | 80 |  |  |
| 4 | FVOUCHERGROUPID | 凭证字 | nvarchar(80) | 80 |  |  |
| 5 | FVOUCHERCOUNT | 数量 | nvarchar(30) | 30 |  |  |
| 6 | FOBSOLETEVOUCHER | 作废凭证 | nvarchar(30) | 30 |  |  |
| 7 | FBIZSYSTEM | 业务系统 | nvarchar(80) | 80 |  |  |
| 8 | FCLOSINGACCOUNTSTATUS | 结账情况 | nvarchar(80) | 80 |  |  |

### 129. `TM_GL_DetailID` — TM_GL_DetailID（存放核算维度ID临时表）

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailID | 核算维度 | int | - |  |  |

### 130. `TM_GL_DimensionID` — TM_GL_DimensionID(维度ID临时表)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | FDETAILID | int | - | ✓ |  |

### 131. `TM_GL_DimensionIDs` — TM_GL_DimensionIDs(维度ID临时表)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTID | FACCTID | int | - | ✓ |  |
| 2 | FISDETAIL | FISDETAIL | int | - | ✓ |  |
| 3 | FNUMBER | FNUMBER | nvarchar(80) | 80 | ✓ |  |
| 4 | FNAME | FNAME | nvarchar(80) | 80 | ✓ |  |
| 5 | FFULLNAME | FFULLNAME | nvarchar(500) | 500 | ✓ |  |
| 6 | FDETAILNUMBER | FDETAILNUMBER | nvarchar(800) | 800 | ✓ |  |
| 7 | FDETAILNAME | FDETAILNAME | nvarchar(800) | 800 | ✓ |  |
| 8 | FDETAILID | FDETAILID | int | - | ✓ |  |
| 9 | FCurrencyID | FCurrencyID | int | - | ✓ |  |
| 10 | FBEGINBALANCEFOR | FBEGINBALANCEFOR | decimal(23,10) | 23 | ✓ |  |
| 11 | FDEBITFOR | FDEBITFOR | decimal(23,10) | 23 | ✓ |  |
| 12 | FCREDITFOR | FCREDITFOR | decimal(23,10) | 23 | ✓ |  |
| 13 | FENDBALANCEFOR | FENDBALANCEFOR | decimal(23,10) | 23 | ✓ |  |

### 132. `TM_GL_DumplicateSideAccount` — TM_GL_DumplicateSideAccount（相同的对方科目金额）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherId | Column_1 | int | - | ✓ |  |
| 2 | FEntryId | Column_2 | int | - | ✓ |  |
| 3 | FSideEntryId | Column_3 | int | - | ✓ |  |
| 4 | FSideAmount | Column_4 | decimal(23,10) | 23 | ✓ |  |
| 5 | FSideAmountFor | Column_5 | decimal(23,10) | 23 | ✓ |  |
| 6 | FIDENTITYID | Column_6 | int | - | ✓ |  |

### 133. `TM_GL_EXPLANVOUCHERENTRY` — TM_GL_EXPLANVOUCHERENTRY(明细账表摘要继承上条分录-凭证分录)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 主表内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FEXPLANATION | 摘要 | nvarchar(510) | 510 |  |  |
| 4 | FACCOUNTID | 会计科目 | int | - | ✓ |  |
| 5 | FDETAILID | 核算维度 | int | - | ✓ |  |
| 6 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FAMOUNT | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | fdebit | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | fcredit | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 11 | FEXCHANGERATETYPE | 汇率类型 | int | - | ✓ |  |
| 12 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 13 | FDC | 借贷方向 | smallint | - | ✓ |  |
| 14 | FMEASUREUNITID | 计量单位 | int | - | ✓ |  |
| 15 | FUNITPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 16 | FQUANTITY | 数量 | int | - | ✓ |  |
| 17 | FSettleTypeID | 结算方式 | int | - | ✓ |  |
| 18 | FSettleNo | 结算号 | nvarchar(50) | 50 |  |  |
| 19 | fentryseq | 行号 | int | - | ✓ |  |
| 20 | FSideEntrySeq | 对方科目所在的分录id | int | - |  |  |
| 21 | FISMULTICOLLECT | 是否参与多栏账汇总 | char(1) | 1 |  |  |

### 134. `TM_GL_FLEXITEMDETAIL` — TM_GL_FLEXITEMDETAIL(报表核算维度临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - |  | PK |
| 2 | FLEXVALUENUMBER | 核算维度编号 | varchar(100) | 100 |  |  |

### 135. `TM_GL_ForeignCurrencyID` — TM_GL_ForeignCurrencyID（获取当期余额表中存在的外币临时表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCurrencyId | 币别ID | int | - |  |  |
| 2 | FCurrencyName | 币别名称 | nvarchar(50) | 50 |  |  |

### 136. `TM_GL_GeneralLedger` — TM_GL_GeneralLedger(总分类账临时表)

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | YID | 摘要ID | int | - |  |  |
| 2 | faccountid | 科目ID | int | - |  |  |
| 3 | FACCTNUMBER | 科目编码 | nvarchar(160) | 160 |  |  |
| 4 | fcurrencyid | 币别 | int | - |  |  |
| 5 | FDetailID | 核算项目ID | int | - |  |  |
| 6 | FItemdetailid | 科目Itemdetail | int | - |  |  |
| 7 | FYEAR | 年 | int | - |  |  |
| 8 | FPERIOD | 期 | int | - |  |  |
| 9 | FACCTNAME | 科目名称 | nvarchar(1000) | 1000 |  |  |
| 10 | FBALANCEID | 科目编码(界面显示) | nvarchar(160) | 160 |  |  |
| 11 | fbalancename | 科目名称(界面显示) | nvarchar(1000) | 1000 |  |  |
| 12 | FEXPLANATION | 摘要 | nvarchar(100) | 100 |  |  |
| 13 | FDC | 方向(界面显示) | nvarchar(10) | 10 |  |  |
| 14 | FDEBIT | 借方本位币金额 | decimal(23,10) | 23 |  |  |
| 15 | FCREDIT | 贷方本位币金额 | decimal(23,10) | 23 |  |  |
| 16 | FBALANCE | 余额 | decimal(23,10) | 23 |  |  |
| 17 | FDEBITFOR | 借方原币金额 | decimal(23,10) | 23 |  |  |
| 18 | FCREDITFOR | 贷方原币金额 | decimal(23,10) | 23 |  |  |
| 19 | FBALANCEFOR | 余额原币 | decimal(23,10) | 23 |  |  |
| 20 | FDATE | 日期 | datetime | - |  |  |

### 137. `TM_GL_GetVoucherReport` — TM_GL_GetVoucherReport（获取凭证报告临时表）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | vchgroupid | 凭证字名称 | nvarchar(50) | 50 |  |  |
| 2 | fvouchergroupid | 凭证字 | int | - |  |  |
| 3 | voucherqty | 凭证数量 | int | - |  |  |
| 4 | attachments | 附件数 | int | - |  |  |
| 5 | minno | 最小凭证号 | int | - |  |  |
| 6 | maxno | 最大凭证号 | int | - |  |  |
| 7 | mindate | 最小日期 | datetime | - |  |  |
| 8 | maxdate | 最大日期 | datetime | - |  |  |
| 9 | invalidqty | 是否作废统计数量 | int | - |  |  |
| 10 | brokenno | 操作结果 | nvarchar(500) | 500 |  |  |

### 138. `TM_GL_GroupAmountByAcctCy` — TM_GL_GroupAmountByAcctCy(同币别同科目的凭证分录行)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherId | 主表内码 | int | - | ✓ |  |
| 2 | FAccountId | 会计科目 | int | - | ✓ |  |
| 3 | FCurrencyId | 币别 | int | - | ✓ |  |
| 4 | FAmount | 本位币金额*借贷方向 | decimal(23,10) | 23 | ✓ |  |
| 5 | FAmountFor | 原币金额*借贷方向 | decimal(23,10) | 23 | ✓ |  |
| 6 | FMinEntryId | 最小分录行 | int | - | ✓ |  |

### 139. `TM_GL_IniAccBalance` — TM_GL_IniAccBalance(总账初始化余额临时表)

- 字段 **34** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FParentID | FParentID | int | - |  |  |
| 2 | FLevel | FLevel | int | - |  |  |
| 3 | FDetail | FDetail | int | - |  |  |
| 4 | FAccountBookID | FAccountBookID | int | - | ✓ |  |
| 5 | FBookName | FBookName | nvarchar(80) | 80 |  |  |
| 6 | FYear | FYear | int | - | ✓ |  |
| 7 | FPeriod | FPeriod | int | - | ✓ |  |
| 8 | FAdjustPeriod | FAdjustPeriod | int | - | ✓ |  |
| 9 | FAccountID | FAccountID | int | - | ✓ |  |
| 10 | FAcctNo | FAcctNo | nvarchar(80) | 80 |  |  |
| 11 | FAcctName | FAcctName | nvarchar(80) | 80 |  |  |
| 12 | FAcctDC | FAcctDC | int | - | ✓ |  |
| 13 | FCurrencyID | FCurrencyID | int | - | ✓ |  |
| 14 | FCurrencyName | FCurrencyName | nvarchar(80) | 80 | ✓ |  |
| 15 | fdetailid | fdetailid | int | - | ✓ |  |
| 16 | FBeginBalanceFor | FBeginBalanceFor | decimal(23,10) | 23 |  |  |
| 17 | FDebitFor | FDebitFor | decimal(23,10) | 23 |  |  |
| 18 | FCreditFor | FCreditFor | decimal(23,10) | 23 |  |  |
| 19 | FYtdDebitFor | FYtdDebitFor | decimal(23,10) | 23 |  |  |
| 20 | FYtdCreditFor | FYtdCreditFor | decimal(23,10) | 23 |  |  |
| 21 | FEndBalanceFor | FEndBalanceFor | decimal(23,10) | 23 |  |  |
| 22 | FBeginBalance | FBeginBalance | decimal(23,10) | 23 |  |  |
| 23 | FDebit | FDebit | decimal(23,10) | 23 |  |  |
| 24 | FCredit | FCredit | decimal(23,10) | 23 |  |  |
| 25 | FYtdDebit | FYtdDebit | decimal(23,10) | 23 |  |  |
| 26 | FYtdCredit | FYtdCredit | decimal(23,10) | 23 |  |  |
| 27 | FEndBalance | FEndBalance | decimal(23,10) | 23 |  |  |
| 28 | FScaleFor | FScaleFor | int | - | ✓ |  |
| 29 | FScale | FScale | int | - | ✓ |  |
| 30 | FStdCurrencyId | FStdCurrencyId | int | - | ✓ |  |
| 31 | FDEBITQTY | FDEBITQTY | decimal(23,10) | 23 |  |  |
| 32 | FCREDITQTY | FCREDITQTY | decimal(23,10) | 23 |  |  |
| 33 | FCREDITBASEUNITQTY | FCREDITBASEUNITQTY | decimal(23,10) | 23 |  |  |
| 34 | FDEBITBASEUNITQTY | FDEBITBASEUNITQTY | decimal(23,10) | 23 |  |  |

### 140. `TM_GL_IniAccBalance_Ret` — TM_GL_IniAccBalance_Ret（科目初始化引入中间临时表）

- 字段 **34** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fparentid | 父ID | int | - |  |  |
| 2 | flevel | 级次 | int | - |  |  |
| 3 | fdetail | 维度ID | int | - |  |  |
| 4 | faccountbookid | 账簿 | int | - |  |  |
| 5 | fbookname | 账簿名称 | nvarchar(80) | 80 |  |  |
| 6 | fyear | 年度 | int | - |  |  |
| 7 | fperiod | 期间 | int | - |  |  |
| 8 | fadjustperiod | 调整期 | int | - |  |  |
| 9 | faccountid | 科目ID | int | - |  |  |
| 10 | facctno | 科目编码 | nvarchar(80) | 80 |  |  |
| 11 | facctname | 科目名称 | nvarchar(80) | 80 |  |  |
| 12 | facctdc | 方向 | int | - |  |  |
| 13 | fcurrencyid | 币别 | int | - |  |  |
| 14 | fcurrencyname | 币别名称 | nvarchar(80) | 80 |  |  |
| 15 | fdetailid | 核算维度 | int | - |  |  |
| 16 | fbeginbalancefor | 期初 | decimal(23,10) | 23 |  |  |
| 17 | fdebitfor | 借方 | decimal(23,10) | 23 |  |  |
| 18 | fcreditfor | 贷方 | decimal(23,10) | 23 |  |  |
| 19 | fytddebitfor | 累计借方 | decimal(23,10) | 23 |  |  |
| 20 | fytdcreditfor | 累计贷方 | decimal(23,10) | 23 |  |  |
| 21 | fendbalancefor | 期末余额 | decimal(23,10) | 23 |  |  |
| 22 | fbeginbalance | 期初余额 | decimal(23,10) | 23 |  |  |
| 23 | fdebit | 本位币借方 | decimal(23,10) | 23 |  |  |
| 24 | fcredit | 本位币贷方 | decimal(23,10) | 23 |  |  |
| 25 | fytddebit | 年度累计借方 | decimal(23,10) | 23 |  |  |
| 26 | fytdcredit | 年度累计贷方 | decimal(23,10) | 23 |  |  |
| 27 | fendbalance | 本位币期末余额 | decimal(23,10) | 23 |  |  |
| 28 | fscalefor | 原币精度 | int | - |  |  |
| 29 | fscale | 精度 | int | - |  |  |
| 30 | fstdcurrencyid | 综合本位币 | int | - |  |  |
| 31 | fdebitqty | 借方数量 | decimal(23,10) | 23 |  |  |
| 32 | fcreditqty | 贷方数量 | decimal(23,10) | 23 |  |  |
| 33 | fcreditbaseunitqty | 贷方基本单位数量 | decimal(23,10) | 23 |  |  |
| 34 | fdebitbaseunitqty | 借方基本单位数量 | decimal(23,10) | 23 |  |  |

### 141. `TM_GL_IniteAccountImport` — TM_GL_IniteAccountImport（初始化科目数据导入临时表）

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTBOOKID | 账簿 | int | - |  |  |
| 2 | FYEAR | 年 | int | - |  |  |
| 3 | FPERIOD | 期间 | int | - |  |  |
| 4 | FACCOUNTID | 科目 | int | - |  |  |
| 5 | FDETAILID | 核算维度 | int | - |  |  |
| 6 | FCURRENCYID | 币别 | int | - |  |  |
| 7 | FBEGINBALANCEFOR | 外币期初余额 | decimal(23,10) | 23 |  |  |
| 8 | FBEGINBALANCE | 期初余额 | decimal(23,10) | 23 |  |  |
| 9 | FDEBITFOR | 外币借方 | decimal(23,10) | 23 |  |  |
| 10 | FDEBIT | 借方 | decimal(23,10) | 23 |  |  |
| 11 | FCREDITFOR | 外币贷方 | decimal(23,10) | 23 |  |  |
| 12 | FCREDIT | 贷方 | decimal(23,10) | 23 |  |  |
| 13 | FYTDDEBITFOR | 外币累计借方 | decimal(23,10) | 23 |  |  |
| 14 | FYTDDEBIT | 累计借方 | decimal(23,10) | 23 |  |  |
| 15 | FYTDCREDITFOR | 外币累计贷方 | decimal(23,10) | 23 |  |  |
| 16 | FYTDCREDIT | 累计贷方 | decimal(23,10) | 23 |  |  |
| 17 | FENDBALANCEFOR | 外币本期结束余额 | decimal(23,10) | 23 |  |  |
| 18 | FENDBALANCE | 本期结束余额 | decimal(23,10) | 23 |  |  |
| 19 | FADJUSTPERIOD | 调整期 | decimal(23,10) | 23 |  |  |
| 20 | FYTDAMOUNTFOR | 外币累计发生额 | decimal(23,10) | 23 |  |  |
| 21 | FYTDAMOUNT | 累计发生额 | decimal(23,10) | 23 |  |  |
| 22 | FAMOUNTFOR | 外币发生额 | decimal(23,10) | 23 |  |  |
| 23 | FAMOUNT | 发生额 | decimal(23,10) | 23 |  |  |

### 142. `TM_GL_IniteBalanceProfit` — TM_GL_IniteBalanceProfit（初始化科目数据损益临时表）

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTBOOKID | 账簿 | int | - |  |  |
| 2 | FYEAR | 年 | int | - |  |  |
| 3 | FPERIOD | 期间 | int | - |  |  |
| 4 | FACCOUNTID | 科目 | int | - |  |  |
| 5 | FDETAILID | 核算维度 | int | - |  |  |
| 6 | FCURRENCYID | 币别 | int | - |  |  |
| 7 | FBEGINBALANCEFOR | 外币期初余额 | decimal(23,10) | 23 |  |  |
| 8 | FBEGINBALANCE | 期初余额 | decimal(23,10) | 23 |  |  |
| 9 | FDEBITFOR | 外币借方 | decimal(23,10) | 23 |  |  |
| 10 | FDEBIT | 借方 | decimal(23,10) | 23 |  |  |
| 11 | FCREDITFOR | 外币贷方 | decimal(23,10) | 23 |  |  |
| 12 | FCREDIT | 贷方 | decimal(23,10) | 23 |  |  |
| 13 | FYTDDEBITFOR | 外币累计借方 | decimal(23,10) | 23 |  |  |
| 14 | FYTDDEBIT | 累计借方 | decimal(23,10) | 23 |  |  |
| 15 | FYTDCREDITFOR | 外币累计贷方 | decimal(23,10) | 23 |  |  |
| 16 | FYTDCREDIT | 累计贷方 | decimal(23,10) | 23 |  |  |
| 17 | FENDBALANCEFOR | 外币本期结束余额 | decimal(23,10) | 23 |  |  |
| 18 | FENDBALANCE | 本期结束余额 | decimal(23,10) | 23 |  |  |
| 19 | FADJUSTPERIOD | 调整期 | decimal(23,10) | 23 |  |  |
| 20 | FYTDAMOUNTFOR | 外币累计发生额 | decimal(23,10) | 23 |  |  |
| 21 | FYTDAMOUNT | 累计发生额 | decimal(23,10) | 23 |  |  |
| 22 | FAMOUNTFOR | 外币发生额 | decimal(23,10) | 23 |  |  |
| 23 | FAMOUNT | 发生额 | decimal(23,10) | 23 |  |  |

### 143. `TM_GL_InvalidVoucherIds` — TM_GL_InvalidVoucherIds （存放无效凭证ID临时表）

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERID | 凭证ID | int | - |  |  |

### 144. `TM_GL_MaxAmount` — TM_GL_MaxAmount(金额最大分录行数据)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTemplateID | FTemplateID | nvarchar(510) | 510 |  |  |
| 2 | FTmplGroupID | FTmplGroupID | nvarchar(510) | 510 |  |  |
| 3 | FSourceBillKey | FSourceBillKey | nvarchar(510) | 510 |  |  |
| 4 | FSourceBillID | FSourceBillID | int | - |  |  |
| 5 | FYEAR | FYEAR | int | - | ✓ |  |
| 6 | FPERIOD | FPERIOD | int | - | ✓ |  |
| 7 | FDC | FDC | int | - | ✓ |  |
| 8 | FAmountFor | FAmountFor | decimal(23,10) | 23 | ✓ |  |
| 9 | FAmount | FAmount | decimal(23,10) | 23 | ✓ |  |
| 10 | FDebit | FDebit | decimal(23,10) | 23 | ✓ |  |
| 11 | FCredit | FCredit | decimal(23,10) | 23 | ✓ |  |
| 12 | FEntryIDX | FEntryIDX | int | - |  |  |

### 145. `TM_GL_MultiColumnLedger` — TM_GL_MultiColumnLedger（多栏账临时表）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FNUMBER | 科目代码 | nvarchar(80) | 80 |  |  |
| 2 | FNAME | 名称 | nvarchar(510) | 510 |  |  |
| 3 | FFULLNAME | 全称 | nvarchar(255) | 255 |  |  |
| 4 | FFLEXNUMBER | 维度编号 | nvarchar(30) | 30 |  |  |
| 5 | FID | ID | nvarchar(36) | 36 |  | PK |
| 6 | FDETAILID | 核算维度 | int | - |  |  |
| 7 | FCONSTANT | 常量 | int | - |  |  |

### 146. `TM_GL_MultiExpVoucherEntry` — TM_GL_MultiExpVoucherEntry（查找范围内的有摘要的凭证分录临时表）

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 凭证ID | int | - |  |  |
| 2 | FENTRYID | 分录ID | int | - |  | PK |
| 3 | FEXPLANATION | 摘要 | nvarchar(510) | 510 |  |  |
| 4 | FACCOUNTID | 科目 | int | - |  |  |
| 5 | FDETAILID | 维度 | int | - |  |  |
| 6 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 |  |  |
| 7 | FAMOUNT | 本位币金额 | decimal(23,10) | 23 |  |  |
| 8 | fdebit | 借方金额 | decimal(23,10) | 23 |  |  |
| 9 | fcredit | 贷方金额 | decimal(23,10) | 23 |  |  |
| 10 | FCURRENCYID | 币别 | int | - |  |  |
| 11 | FEXCHANGERATETYPE | 汇率类型 | int | - |  |  |
| 12 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 |  |  |
| 13 | FDC | 借贷方向 | smallint | - |  |  |
| 14 | FMEASUREUNITID | 计量单位 | int | - |  |  |
| 15 | FUNITPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 16 | FQUANTITY | 数量 | int | - |  |  |
| 17 | FSettleTypeID | 结算方式 | int | - |  |  |
| 18 | FSettleNo | 结算号 | nvarchar(50) | 50 |  |  |
| 19 | fentryseq | 行号 | int | - |  |  |
| 20 | FSideEntrySeq | 对方科目所在的分录id | int | - |  |  |
| 21 | FISMULTICOLLECT | 是否参与多栏账汇总 | char(1) | 1 |  |  |
| 22 | FACCTUNITQTY | 科目单位数量 | decimal(23,10) | 23 |  |  |
| 23 | FBASEUNITQTY | 基本单位数量 | decimal(23,10) | 23 |  |  |

### 147. `TM_GL_MultiGetYearPeriod` — TM_GL_MultiGetYearPeriod（多栏账存储各个科目对应的余额表表数据）

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSIGN | 标识 | int | - |  |  |
| 2 | FVoucherID | 凭证ID | nvarchar(50) | 50 |  |  |
| 3 | FENTRYID | 分录ID | int | - |  | PK |
| 4 | FACCOUNTBOOKID | 账簿 | nvarchar(50) | 50 |  |  |
| 5 | FYEAR | 年度 | int | - |  |  |
| 6 | FPERIOD | 期间 | int | - |  |  |
| 7 | FCurrencyID | 币别 | int | - |  |  |
| 8 | FCURRENCYNAME | 币别名称 | nvarchar(50) | 50 |  |  |
| 9 | FACCTID | 科目 | int | - |  |  |
| 10 | FNUMBER | 科目内码 | nvarchar(50) | 50 |  |  |
| 11 | FLEVEL | 级别 | int | - |  |  |
| 12 | FDC | 方向 | nvarchar(10) | 10 |  |  |
| 13 | FDETAILID | 核算维度 | nvarchar(50) | 50 |  |  |
| 14 | FISDETAIL | 是否含核算维度 | nvarchar(50) | 50 |  |  |
| 15 | FAMOUNTDIGITS | 发生额 | nvarchar(50) | 50 |  |  |
| 16 | FBEGINBALANCEFOR | 期初 | decimal(23,10) | 23 |  |  |
| 17 | FBEGINBALANCE | 期初本位币 | decimal(23,10) | 23 |  |  |
| 18 | FENDBALANCEFOR | 期末 | decimal(23,10) | 23 |  |  |

### 148. `TM_GL_MultiVoucherEntry` — TM_GL_MultiVoucherEntry（查找范围内的凭证分录临时表）

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 凭证ID | int | - |  |  |
| 2 | FENTRYID | 分录ID | int | - |  | PK |
| 3 | FEXPLANATION | 摘要 | nvarchar(1000) | 1000 |  |  |
| 4 | FACCOUNTID | 科目 | int | - |  |  |
| 5 | FDETAILID | 维度 | int | - |  |  |
| 6 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 |  |  |
| 7 | FAMOUNT | 本位币金额 | decimal(23,10) | 23 |  |  |
| 8 | fdebit | 借方金额 | decimal(23,10) | 23 |  |  |
| 9 | fcredit | 贷方金额 | decimal(23,10) | 23 |  |  |
| 10 | FCURRENCYID | 币别 | int | - |  |  |
| 11 | FEXCHANGERATETYPE | 汇率类型 | int | - |  |  |
| 12 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 |  |  |
| 13 | FDC | 借贷方向 | smallint | - |  |  |
| 14 | FMEASUREUNITID | 计量单位 | int | - |  |  |
| 15 | FUNITPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 16 | FQUANTITY | 数量 | decimal(23,10) | 23 |  |  |
| 17 | FSettleTypeID | 结算方式 | int | - |  |  |
| 18 | FSettleNo | 结算号 | nvarchar(255) | 255 |  |  |
| 19 | fentryseq | 行号 | int | - |  |  |
| 20 | FSideEntrySeq | 对方科目所在的分录id | int | - |  |  |
| 21 | FISMULTICOLLECT | 是否参与多栏账汇总 | char(1) | 1 |  |  |
| 22 | FACCTUNITQTY | 科目数量 | decimal(23,10) | 23 |  |  |
| 23 | FBASEUNITQTY | 基本单位数量 | decimal(23,10) | 23 |  |  |

### 149. `TM_GL_NoVoucherGroupNOArrange` — TM_GL_NoVoucherGroupNOArrange（凭证整理中存放未过账凭证GROUPNO）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERGROUPID | 凭证号ID | int | - |  |  |
| 2 | FNEWVOUCHERGROUPNO | 新凭证号 | int | - |  |  |

### 150. `TM_GL_NoVoucherGroupNOFina` — TM_GL_NoVoucherGroupNOFina（凭证整理中存放最终未过账凭证GROUPNO）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERGROUPID | 凭证号ID | int | - |  |  |
| 2 | FNEWVOUCHERGROUPNO | 新凭证号 | int | - |  |  |
| 3 | ROW_NUM | 行号 | int | - |  |  |

### 151. `TM_GL_ORDERVCHGROUPNO` — TM_GL_ORDERVCHGROUPNO（根据凭证号排序的指定范围内的凭证）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FYear | 年度 | int | - |  |  |
| 2 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |
| 3 | FPeriod | 期间 | int | - |  |  |
| 4 | FVOUCHERGROUPID | 凭证字 | int | - | ✓ |  |
| 5 | FVoucherID | 内码 | int | - | ✓ |  |

### 152. `TM_GL_OrderVoucherData` — TM_GL_OrderVoucherData(凭证数据排序临时表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FIDENTITYID | FIDENTITYID | int | - | ✓ |  |
| 2 | FacctId | FacctId | int | - | ✓ |  |
| 3 | FAcctNo | FAcctNo | nvarchar(255) | 255 | ✓ |  |
| 4 | FAcctName | FAcctName | nvarchar(1000) | 1000 | ✓ |  |
| 5 | FDebit | FDebit | decimal(26,10) | 26 | ✓ |  |
| 6 | FCredit | FCredit | decimal(26,10) | 26 | ✓ |  |
| 7 | FDebitFor | FDebitFor | decimal(26,10) | 26 | ✓ |  |
| 8 | FCreditFor | FCreditFor | decimal(26,10) | 26 | ✓ |  |
| 9 | FAMOUNTDIGITS | FAMOUNTDIGITS | int | - | ✓ |  |
| 10 | FStdAMOUNTDIGITS | FStdAMOUNTDIGITS | int | - | ✓ |  |
| 11 | FTableName | FTableName | nvarchar(255) | 255 | ✓ |  |
| 12 | FDataType | FDataType | int | - | ✓ |  |

### 153. `TM_GL_OtherSideEntryInfor` — TM_GL_OtherSideEntryInfor(对方分录信息)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 主表内码 | int | - | ✓ |  |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FDC | 借贷方向 | smallint | - | ✓ |  |
| 4 | FAccountID | 会计科目 | int | - | ✓ |  |
| 5 | FAmount | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FAmountFor | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FExchangeRate | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 8 | FSideEntryID | 对方分录内码 | int | - | ✓ |  |
| 9 | FSideDC | 对方借贷方向 | smallint | - | ✓ |  |
| 10 | FSideAccountID | 对方会计科目 | int | - | ✓ |  |
| 11 | FSideAmount | 对方本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FSideAmountFor | 对方原币金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FSideExchangeRate | 对方汇率 | decimal(23,10) | 23 |  |  |

### 154. `TM_GL_OtherSideInfor` — TM_GL_OtherSideInfor(对方信息)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 主表内码 | int | - | ✓ |  |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FDC | 借贷方向 | smallint | - | ✓ |  |
| 4 | FAccountID | 会计科目 | int | - | ✓ |  |
| 5 | FAmount | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FAmountFor | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FExchangeRate | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 8 | FAmountRelease | 剩余金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FIndex | 0 | int | - | ✓ |  |
| 10 | FDelete | 操作0删除 | int | - | ✓ |  |
| 11 | FIdentity | KSQL_SEQ | int | - | ✓ |  |

### 155. `TM_GL_PostBalanceItem` — TM_GL_PostBalanceItem(已过账余额表核算维度)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTBOOKID | Column_1 | int | - | ✓ |  |
| 2 | FYEAR | Column_2 | int | - | ✓ |  |
| 3 | FPERIOD | Column_3 | int | - | ✓ |  |
| 4 | FACCOUNTID | Column_4 | int | - | ✓ |  |
| 5 | FDETAILID | Column_5 | int | - | ✓ |  |
| 6 | FCURRENCYID | Column_6 | int | - | ✓ |  |
| 7 | FBEGINBALANCEFOR | Column_7 | decimal(23,10) | 23 | ✓ |  |
| 8 | FBEGINBALANCE | Column_8 | decimal(23,10) | 23 | ✓ |  |
| 9 | FDEBITFOR | Column_9 | decimal(23,10) | 23 | ✓ |  |
| 10 | FDEBIT | Column_10 | decimal(23,10) | 23 | ✓ |  |
| 11 | FCREDITFOR | Column_11 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCREDIT | Column_12 | decimal(23,10) | 23 | ✓ |  |
| 13 | FYTDDEBITFOR | Column_13 | decimal(23,10) | 23 | ✓ |  |
| 14 | FYTDDEBIT | Column_14 | decimal(23,10) | 23 | ✓ |  |
| 15 | FYTDCREDITFOR | Column_15 | decimal(23,10) | 23 | ✓ |  |
| 16 | FYTDCREDIT | Column_16 | decimal(23,10) | 23 | ✓ |  |
| 17 | FENDBALANCEFOR | Column_17 | decimal(23,10) | 23 | ✓ |  |
| 18 | FENDBALANCE | Column_18 | decimal(23,10) | 23 | ✓ |  |
| 19 | FADJUSTPERIOD | Column_19 | int | - | ✓ |  |

### 156. `TM_GL_RebuildVch` — TM_GL_RebuildVch(重新生成凭证单据列表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | FVoucherID | int | - | ✓ |  |
| 2 | FSourceBillKey | FSourceBillKey | nvarchar(36) | 36 |  |  |
| 3 | FSourceBillID | FSourceBillID | int | - |  |  |
| 4 | FSourceBillNo | FSourceBillNo | nvarchar(36) | 36 |  |  |
| 5 | FGLVoucherID | FGLVoucherID | int | - |  |  |
| 6 | FACCOUNTBOOKID | FACCOUNTBOOKID | int | - | ✓ |  |
| 7 | FYEAR | FYEAR | int | - | ✓ |  |
| 8 | FPERIOD | FPERIOD | int | - | ✓ |  |
| 9 | FIsUpdate | FIsUpdate | char(1) | 1 |  |  |
| 10 | FExStatus | FExStatus | char(1) | 1 |  |  |
| 11 | FReBuild | FReBuild | char(1) | 1 |  |  |

### 157. `TM_GL_SaveAcctProfitSetting` — TM_GL_SaveAcctProfitSetting（保存损益科目设置临时表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTID | 科目ID | int | - |  |  |
| 2 | FPROFITACCTID | 损益ID | int | - |  |  |

### 158. `TM_GL_SaveBalanceProfit` — TM_GL_SaveBalanceProfit（保存结转损益用的临时表）

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTBOOKID | 账簿 | int | - |  |  |
| 2 | FDETAILID | 核算维度 | int | - |  |  |
| 3 | FCURRENCYID | 币别 | int | - |  |  |
| 4 | FDC | 方向 | int | - |  |  |
| 5 | FYEAR | 年 | int | - |  |  |
| 6 | FPERIOD | 期间 | int | - |  |  |
| 7 | FADJUSTPERIOD | 调整期 | int | - |  |  |
| 8 | FACCOUNTID | 科目 | int | - |  |  |
| 9 | FYTDDEBITFOR | 外币累计借方 | decimal(23,10) | 23 |  |  |
| 10 | FYTDDEBIT | 累计借方 | decimal(23,10) | 23 |  |  |
| 11 | FYTDCREDITFOR | 外币累计贷方 | decimal(23,10) | 23 |  |  |
| 12 | FYTDCREDIT | 累计贷方 | decimal(23,10) | 23 |  |  |
| 13 | FBEGINBALANCEFOR | 外币初始余额 | decimal(23,10) | 23 |  |  |
| 14 | FBEGINBALANCE | 初始余额 | decimal(23,10) | 23 |  |  |
| 15 | fytdamountfor | 外币本期累计发生 | decimal(23,10) | 23 |  |  |
| 16 | fytdamount | 本期累计发生 | decimal(23,10) | 23 |  |  |
| 17 | FDebitFor | 借方原币金额 | decimal(23,10) | 23 |  |  |
| 18 | FDebit | 借方本位币金额 | decimal(23,10) | 23 |  |  |
| 19 | FCREDITFOR | 贷方原币金额 | decimal(23,10) | 23 |  |  |
| 20 | FCREDIT | 贷方本位币金额 | decimal(23,10) | 23 |  |  |
| 21 | FENDBALANCEFOR | 期末原币金额 | decimal(23,10) | 23 |  |  |
| 22 | FENDBALANCE | 期末本位币金额 | decimal(23,10) | 23 |  |  |
| 23 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 |  |  |
| 24 | FAMOUNT | 本位币金额 | decimal(23,10) | 23 |  |  |
| 25 | FPARENTID | 上级ID | int | - |  |  |
| 26 | FLEVEL | 级别 | int | - |  |  |
| 27 | FDETAIL | 是否明细科目 | int | - |  |  |

### 159. `TM_GL_SaveTempVchEntry` — TM_GL_SaveTempVchEntry（保存凭证分录）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherId | Column_1 | int | - | ✓ |  |
| 2 | FENTRYSEQ | Column_2 | int | - | ✓ |  |
| 3 | FENTRYID | Column_3 | int | - | ✓ | PK |
| 4 | FAccountID | Column_4 | int | - | ✓ |  |
| 5 | FDC | Column_5 | smallint | - | ✓ |  |
| 6 | FAMOUNT | Column_6 | decimal(23,10) | 23 | ✓ |  |
| 7 | FAMOUNTFOR | Column_7 | decimal(23,10) | 23 | ✓ |  |
| 8 | FCurrencyId | Column_8 | int | - | ✓ |  |
| 9 | FExchangeRate | Column_9 | decimal(23,10) | 23 | ✓ |  |
| 10 | FExchangeRateType | Column_10 | int | - | ✓ |  |

### 160. `TM_GL_SeqList` — TM_GL_SeqList（序号不连续自增列）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 主表内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 4 | fidentityid | 自增列 | int | - | ✓ |  |

### 161. `TM_GL_StartOrEndDateBalance` — TM_GL_StartOrEndDateBalance(按日期查询明细分类账)

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSIGN | FSIGN | int | - | ✓ |  |
| 2 | FACCTID | FACCTID | int | - | ✓ |  |
| 3 | FYEAR | FYEAR | int | - | ✓ |  |
| 4 | FPERIOD | FPERIOD | int | - | ✓ |  |
| 5 | FDETAILID | FDETAILID | int | - | ✓ |  |
| 6 | FAMOUNTFOR | FAMOUNTFOR | decimal(26,10) | 26 | ✓ |  |
| 7 | FDEBIT | FDEBIT | decimal(26,10) | 26 | ✓ |  |
| 8 | FDEBITFor | FDEBITFor | decimal(26,10) | 26 | ✓ |  |
| 9 | FCREDIT | FCREDIT | decimal(26,10) | 26 | ✓ |  |
| 10 | FCREDITFor | FCREDITFor | decimal(26,10) | 26 | ✓ |  |
| 11 | FDC | FDC | nvarchar(10) | 10 | ✓ |  |
| 12 | FENDBALANCE | FENDBALANCE | decimal(26,10) | 26 | ✓ |  |
| 13 | FENDBALANCEFor | FENDBALANCEFor | decimal(26,10) | 26 | ✓ |  |
| 14 | FDEBITQTY | 借方数量 | decimal(23,10) | 23 | ✓ |  |
| 15 | FCREDITQTY | 贷方数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FENDQTY | 期末余额数量 | decimal(23,10) | 23 | ✓ |  |
| 17 | FPRICEDIGITS | 单价精度 | int | - | ✓ |  |
| 18 | FLEVEL | 级次 | int | - | ✓ |  |
| 19 | FPARENTID | 父内码 | int | - | ✓ |  |
| 20 | FISDETAIL | 是否明细 | char(1) | 1 | ✓ |  |

### 162. `TM_GL_SubVoucherGroupNo` — TM_GL_SubVoucherGroupNo（过账存放指定范围内的凭证子临时表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FYear | 年度 | int | - |  |  |
| 2 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |
| 3 | FPeriod | 期间 | int | - |  |  |
| 4 | FVOUCHERGROUPID | 凭证字 | int | - | ✓ |  |
| 5 | FVoucherID | 内码 | int | - | ✓ |  |

### 163. `TM_GL_SubledgeDealEndBalance` — TM_GL_SubledgeDealEndBalance（核算维度明细账处理余额字段）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBALANCEID | 科目余额IF | nvarchar(80) | 80 |  |  |
| 2 | FLISTDETAIL | 核算维度 | nvarchar(1000) | 1000 |  |  |
| 3 | FIDENTITYID | 标识 | int | - |  |  |
| 4 | FDC | 方向 | nvarchar(10) | 10 |  |  |
| 5 | FENDBALANCEFor | 期末外币余额 | decimal(23,10) | 23 |  |  |
| 6 | FENDBALANCE | 期末余额 | decimal(23,10) | 23 |  |  |
| 7 | FBALQTY | 数量 | decimal(23,10) | 23 |  |  |

### 164. `TM_GL_SubledgerForAcctItems` — TM_GL_SubledgerForAcctItems（核算维度明细账存放临时数据）

- 字段 **34** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 凭证 | int | - |  |  |
| 2 | FDetailID | 核算维度 | nvarchar(50) | 50 |  |  |
| 3 | FDATE | 日期 | datetime | - |  |  |
| 4 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 5 | FYear | 年度 | int | - |  |  |
| 6 | FPeriod | 期间 | int | - |  |  |
| 7 | FACCTID | 科目 | int | - |  |  |
| 8 | FBALANCEID | 科目余额ID | nvarchar(80) | 80 |  |  |
| 9 | FBALANCENAME | 科目余额名称 | nvarchar(1000) | 1000 |  |  |
| 10 | FVCHGROUPID | 凭证号ID | nvarchar(50) | 50 |  |  |
| 11 | FVCHGROUPNO | 凭证号 | int | - |  |  |
| 12 | FREFERENCE | 关联 | nvarchar(255) | 255 |  |  |
| 13 | FEXPLANATION | 说明 | nvarchar(510) | 510 |  |  |
| 14 | FEXCHANGERAT | 汇率 | decimal(23,10) | 23 |  |  |
| 15 | FDEBITFor | 外币借方 | decimal(23,10) | 23 |  |  |
| 16 | FCREDITFor | 外币贷方 | decimal(23,10) | 23 |  |  |
| 17 | FDEBIT | 借方 | decimal(23,10) | 23 |  |  |
| 18 | FCREDIT | 贷方 | decimal(23,10) | 23 |  |  |
| 19 | FDC | 方向 | smallint | - |  |  |
| 20 | FENDBALANCEFor | 期末外币余额 | decimal(23,10) | 23 |  |  |
| 21 | FENDBALANCE | 期末余额 | decimal(23,10) | 23 |  |  |
| 22 | FAMOUNTDIGITS | 金额 | int | - |  |  |
| 23 | FPRICEDIGITS | 单价精度 | int | - |  |  |
| 24 | FDataType | 类型 | int | - |  |  |
| 25 | FDEBITUNIT | 借方单位 | nvarchar(80) | 80 |  |  |
| 26 | FDEBITPRICE | 借方单价 | decimal(23,10) | 23 |  |  |
| 27 | FDEBITQTY | 借方数量 | decimal(23,10) | 23 |  |  |
| 28 | FCREDITUNIT | 贷方单位 | nvarchar(80) | 80 |  |  |
| 29 | FCREDITPRICE | 贷方价格 | decimal(23,10) | 23 |  |  |
| 30 | FCREDITQTY | 贷方数量 | decimal(23,10) | 23 |  |  |
| 31 | FBALUNIT | 基本单位 | nvarchar(80) | 80 |  |  |
| 32 | FBALPRICE | 基本单价 | decimal(23,10) | 23 |  |  |
| 33 | FBALQTY | 基本数量 | decimal(23,10) | 23 |  |  |
| 34 | FUNITDIGITS | 精度 | int | - |  |  |

### 165. `TM_GL_SumPrintVoucherEntry` — TM_GL_SumPrintVoucherEntry（汇总打印-汇总凭证分录）

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDataType | Column_1 | int | - | ✓ |  |
| 2 | FVoucherID | Column_2 | int | - | ✓ |  |
| 3 | FENTRYID | Column_3 | int | - | ✓ | PK |
| 4 | fentryseq | Column_4 | int | - | ✓ |  |
| 5 | FEXPLANATION | Column_5 | nvarchar(510) | 510 |  |  |
| 6 | FACCOUNTID | Column_6 | int | - | ✓ |  |
| 7 | FCURRENCYID | Column_7 | int | - | ✓ |  |
| 8 | FDC | Column_8 | int | - | ✓ |  |
| 9 | fdebit | Column_9 | decimal(23,10) | 23 | ✓ |  |
| 10 | fcredit | Column_10 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDetailID | Column_11 | int | - | ✓ |  |
| 12 | FLEVEL | Column_12 | int | - | ✓ |  |
| 13 | FNUMBER | Column_13 | nvarchar(80) | 80 | ✓ |  |
| 14 | FTMPNUMBER | Column_14 | nvarchar(80) | 80 |  |  |

### 166. `TM_GL_SumVoucherData` — TM_GL_SumVoucherData(凭证数据汇总临时表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTID | FACCOUNTID | int | - | ✓ |  |
| 2 | FPARENTID | FPARENTID | int | - | ✓ |  |
| 3 | FLEVEL | FLEVEL | int | - | ✓ |  |
| 4 | FIsDetail | FIsDetail | char(1) | 1 | ✓ |  |
| 5 | FDebitFor | FDebitFor | decimal(23,10) | 23 | ✓ |  |
| 6 | FCreditFor | FCreditFor | decimal(23,10) | 23 | ✓ |  |
| 7 | FDebit | FDebit | decimal(23,10) | 23 | ✓ |  |
| 8 | FCredit | FCredit | decimal(23,10) | 23 | ✓ |  |

### 167. `TM_GL_TempTableResult` — TM_GL_TempTableResult（拆分对方科目并指定现金流量）

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAcctCyId | 会计科目_币别 | varchar(30) | 30 | ✓ |  |
| 2 | FAccountId | 会计科目 | int | - | ✓ |  |
| 3 | FEntryId | 分录内码 | int | - | ✓ |  |
| 4 | FSideAccountId | 对方会计科目 | int | - | ✓ |  |
| 5 | FSideEntryId | 对方分录内码 | int | - | ✓ |  |
| 6 | FCFItemId | 主表项目（流入） | int | - | ✓ |  |
| 7 | FGroupTypeId | 项目分类 | int | - | ✓ |  |
| 8 | FCFIndirectItemId | 附表项目（流入） | int | - | ✓ |  |
| 9 | FIsCash | 是否现金科目 | char(1) | 1 | ✓ |  |
| 10 | FIsBank | 是否银行科目 | char(1) | 1 | ✓ |  |
| 11 | FIsCashflow | 是否现金等价物 | char(1) | 1 | ✓ |  |
| 12 | FIsPL | 是否损益类科目 | char(1) | 1 | ✓ |  |
| 13 | FSideAmount | 对方本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FSideAmountFor | 对方原币金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FDirection | 方向 | int | - | ✓ |  |
| 16 | FIndirectDirection | 附加方向 | int | - | ✓ |  |

### 168. `TM_GL_TempTblSideInfor` — TM_GL_TempTblSideInfor(本方信息)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 主表内码 | int | - | ✓ |  |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FDC | 借贷方向 | smallint | - | ✓ |  |
| 4 | FAccountID | 会计科目 | int | - | ✓ |  |
| 5 | FAmount | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FAmountFor | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FExchangeRate | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 8 | FAmountRelease | 剩余金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FIndex | 0 | int | - | ✓ |  |
| 10 | FDelete | 操作0删除 | int | - | ✓ |  |
| 11 | FIdentity | KSQL_SEQ | int | - | ✓ |  |

### 169. `TM_GL_TransTempTable` — TM_GL_TransTempTable(调拨单是否是跨核算组织交易)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FbillPKID | 单据ID | int | - | ✓ |  |
| 2 | FISIOSFORFIN | 是否是跨核算组织交易 | char(1) | 1 | ✓ |  |

### 170. `TM_GL_TrialBalance` — TM_GL_TrialBalance(试算平衡临时表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAccountID | FAccountID | int | - | ✓ |  |
| 2 | FAcctNumber | FAcctNumber | nvarchar(80) | 80 | ✓ |  |
| 3 | FAcctName | FAcctName | nvarchar(1000) | 1000 | ✓ |  |
| 4 | FDetailID | FDetailID | int | - | ✓ |  |
| 5 | FCurrencyID | FCurrencyID | int | - | ✓ |  |
| 6 | FISDETAIL | FISDETAIL | char(1) | 1 | ✓ |  |
| 7 | FLEVEL | FLEVEL | int | - | ✓ |  |
| 8 | FFlexName | FFlexName | nvarchar(800) | 800 | ✓ |  |
| 9 | FFlexNumber | FFlexNumber | nvarchar(800) | 800 | ✓ |  |
| 10 | FAMOUNTDIGITS | FAMOUNTDIGITS | int | - | ✓ |  |
| 11 | FAmountDebit | FAmountDebit | decimal(26,10) | 26 | ✓ |  |
| 12 | FAmountCredit | FAmountCredit | decimal(26,10) | 26 | ✓ |  |
| 13 | FBeginBalDebit | FBeginBalDebit | decimal(26,10) | 26 | ✓ |  |
| 14 | FBeginBalCredit | FBeginBalCredit | decimal(26,10) | 26 | ✓ |  |
| 15 | FEndBalDebit | FEndBalDebit | decimal(26,10) | 26 | ✓ |  |
| 16 | FEndBalCredit | FEndBalCredit | decimal(26,10) | 26 | ✓ |  |
| 17 | FDataType | FDataType | int | - | ✓ |  |

### 171. `TM_GL_UPDATEVOUCHERGROUPNO` — TM_GL_UPDATEVOUCHERGROUPNO(业务单据生成总账凭证更新凭证字临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGLVoucherID | 对应的总账凭证内码 | int | - | ✓ |  |
| 2 | FVchGroupNo | 凭证号 | int | - | ✓ |  |
| 3 | FAutoIdentity | 顺序号 | int | - | ✓ |  |

### 172. `TM_GL_VIRTUALPOSTBALANCE` — TM_GL_VIRTUALPOSTBALANCE(虚拟过账凭证科目余额临时表)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAccountBookID | 账簿内码 | int | - | ✓ |  |
| 2 | FYear | 年度 | int | - | ✓ |  |
| 3 | FPeriod | 期间 | int | - | ✓ |  |
| 4 | FAccountID | 会计科目 | int | - | ✓ |  |
| 5 | FDetailID | 核算维度 | int | - | ✓ |  |
| 6 | FCurrencyID | 币别 | int | - | ✓ |  |
| 7 | FBeginBalanceFor | 期初原币金额 | decimal(18,10) | 18 | ✓ |  |
| 8 | FBeginBalance | 期初本位币金额 | decimal(18,10) | 18 | ✓ |  |
| 9 | FDebitFor | 借方原币金额 | decimal(18,10) | 18 | ✓ |  |
| 10 | FDebit | 借方本位币金额 | decimal(18,10) | 18 | ✓ |  |
| 11 | FCreditFor | 贷方原币金额 | decimal(18,10) | 18 | ✓ |  |
| 12 | FCredit | 贷方本位币金额 | decimal(18,10) | 18 | ✓ |  |
| 13 | FYtdDebitFor | 本年累计借方原币金额 | decimal(18,10) | 18 | ✓ |  |
| 14 | FYtdDebit | 本年累计借方本位币金额 | decimal(18,10) | 18 | ✓ |  |
| 15 | FYtdCreditFor | 本年累计贷方原币金额 | decimal(18,10) | 18 | ✓ |  |
| 16 | FYtdCredit | 本年累计贷方本位币金额 | decimal(18,10) | 18 | ✓ |  |
| 17 | FEndBalanceFor | 期末原币金额 | decimal(18,10) | 18 | ✓ |  |
| 18 | FEndBalance | 期末本位币金额 | decimal(18,10) | 18 | ✓ |  |
| 19 | FAdjustPeriod | 调整期 | int | - | ✓ |  |

### 173. `TM_GL_VOUCHERBALANCE` — TM_GL_VOUCHERBALANCE(凭证科目余额临时表)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FParentID | 父科目ID | int | - | ✓ |  |
| 2 | FLevel | 科目级别 | int | - | ✓ |  |
| 3 | FDetail | 是否明细科目 | int | - | ✓ |  |
| 4 | FAccountBookID | 账簿内码 | int | - | ✓ |  |
| 5 | FYear | 年度 | int | - | ✓ |  |
| 6 | FPeriod | 期间 | int | - | ✓ |  |
| 7 | FAdjustPeriod | 调整期 | int | - | ✓ |  |
| 8 | FAccountID | 会计科目 | int | - | ✓ |  |
| 9 | FDetailID | 核算维度 | int | - | ✓ |  |
| 10 | FCurrencyID | 币别 | int | - | ✓ |  |
| 11 | FBeginBalanceFor | 期初原币金额 | decimal(18,10) | 18 | ✓ |  |
| 12 | FDebitFor | 借方原币金额 | decimal(18,10) | 18 | ✓ |  |
| 13 | FCreditFor | 贷方原币金额 | decimal(18,10) | 18 | ✓ |  |
| 14 | FYtdDebitFor | 本年累计借方原币金额 | decimal(18,10) | 18 | ✓ |  |
| 15 | FYtdCreditFor | 本年累计贷方原币金额 | decimal(18,10) | 18 | ✓ |  |
| 16 | FEndBalanceFor | 期末原币金额 | decimal(18,10) | 18 | ✓ |  |
| 17 | FBeginBalance | 期初本位币金额 | decimal(18,10) | 18 | ✓ |  |
| 18 | FDebit | 借方本位币金额 | decimal(18,10) | 18 | ✓ |  |
| 19 | FCredit | 贷方本位币金额 | decimal(18,10) | 18 | ✓ |  |
| 20 | FYtdDebit | 本年累计借方本位币金额 | decimal(18,10) | 18 | ✓ |  |
| 21 | FYtdCredit | 本年累计贷方本位币金额 | decimal(18,10) | 18 | ✓ |  |
| 22 | FEndBalance | 期末本位币金额 | decimal(18,10) | 18 | ✓ |  |

### 174. `TM_GL_VOUCHERBUILDENTRYSEQ` — TM_GL_VOUCHERBUILDENTRYSEQ(凭证生成报告分录序号临时表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FEntryID | 凭证分录内码 | int | - | ✓ |  |
| 3 | FSeq | 分录序号 | int | - |  |  |
| 4 | FCheckItem | 检查项 | varchar(20) | 20 |  |  |
| 5 | FErrLevel | 错误级别 | varchar(20) | 20 |  |  |
| 6 | FMessage | 错误描述 | nvarchar(500) | 500 |  |  |
| 7 | FEntryIDX | 报表分录序号 | int | - | ✓ |  |

### 175. `TM_GL_VOUCHERBUILDREPORTENTRY` — TM_GL_VOUCHERBUILDREPORTENTRY(凭证生成报告分录临时表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FEntryID | 凭证分录内码 | int | - | ✓ |  |
| 3 | FSeq | 分录序号 | int | - |  |  |
| 4 | FCheckItem | 检查项 | varchar(20) | 20 |  |  |
| 5 | FErrLevel | 错误级别 | varchar(20) | 20 |  |  |
| 6 | FMessage | 错误描述 | nvarchar(500) | 500 |  |  |

### 176. `TM_GL_VOUCHERENTRYTABLE` — TM_GL_VOUCHERENTRYTABLE(业务单据生成总账凭证分录临时表)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 凭证内码 | int | - | ✓ |  |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FEntryIDX | 报表分录序号 | int | - | ✓ |  |
| 4 | FGlVoucherID | 对应的总账凭证内码 | int | - | ✓ |  |
| 5 | FACCOUNTID | 会计科目 | int | - | ✓ |  |
| 6 | FDetailID | 核算维度 | int | - | ✓ |  |
| 7 | FCurrencyID | 币别 | int | - | ✓ |  |
| 8 | FEXCHANGERATETYPE | 汇率类型 | int | - | ✓ |  |
| 9 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 10 | FSettleNo | 结算号 | nvarchar(50) | 50 |  |  |
| 11 | FDC | 借贷方向 | int | - | ✓ |  |
| 12 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 13 | FEXPLANATION | 摘要 | nvarchar(510) | 510 |  |  |
| 14 | FEntrySeq | 行号 | int | - | ✓ |  |
| 15 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FAMOUNT | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FDEBIT | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FCREDIT | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FOriginSeq | 原始单据顺序号 | int | - |  |  |

### 177. `TM_GL_VOUCHERGROUPNOIMPORT` — TM_GL_VOUCHERGROUPNOIMPORT(凭证断号1)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERGROUPNO | Column_1 | int | - |  |  |
| 2 | FNO | Column_2 | int | - |  |  |
| 3 | FRowNo | Column_3 | int | - |  |  |

### 178. `TM_GL_VOUCHERGROUPNOSPEND` — TM_GL_VOUCHERGROUPNOSPEND（凭证断号2）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERGROUPNO | Column_1 | int | - |  |  |
| 2 | FNO | Column_2 | int | - |  |  |
| 3 | FRowNo | Column_3 | int | - |  |  |

### 179. `TM_GL_VOUCHERGROUPSEQ` — TM_GL_VOUCHERGROUPSEQ(业务单据生成总账凭证凭证字临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGlVoucherID | 对应的总账凭证内码 | int | - | ✓ |  |
| 2 | VchNoSeq | 凭证序号 | int | - | ✓ |  |
| 3 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |

### 180. `TM_GL_VOUCHERHEADTABLE` — TM_GL_VOUCHERHEADTABLE(业务单据生成总账凭证头临时表)

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 凭证内码 | int | - | ✓ |  |
| 2 | FTemplateID | 模板内码 | nvarchar(36) | 36 |  |  |
| 3 | FSystemID | 来源系统标识 | nvarchar(36) | 36 |  |  |
| 4 | FSourceBillKey | 来源单据类型标识 | nvarchar(36) | 36 |  |  |
| 5 | FSourceBillID | 来源单据内码 | int | - |  |  |
| 6 | FGLVoucherID | 对应的总账凭证内码 | int | - |  |  |
| 7 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |
| 8 | FVchGroupNo | 凭证号 | int | - | ✓ |  |
| 9 | FVOUCHERGROUPID | 凭证字 | int | - | ✓ |  |
| 10 | FSettleTypeID | 结算方式 | int | - | ✓ |  |
| 11 | FDebittotal | 借方总金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCreditTotal | 贷方总金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FDate | 日期 | datetime | - | ✓ |  |
| 14 | FPERIOD | 期间 | int | - | ✓ |  |
| 15 | FYEAR | 年度 | int | - | ✓ |  |
| 16 | FIsError | 是否生成有错 | char(1) | 1 |  |  |
| 17 | FIsUpdate | 是否有过手工修改 | char(1) | 1 |  |  |
| 18 | FHaveMake | 是否完成创建 | int | - | ✓ |  |
| 19 | FErrInfo | 错误信息 | nvarchar(255) | 255 | ✓ |  |
| 20 | FGlVchNo | 总账凭证号 | nvarchar(80) | 80 | ✓ |  |
| 21 | FBaseCurrencyID | 本位币 | int | - | ✓ |  |
| 22 | FUnoinFieldValue | 汇总值 | int | - | ✓ |  |
| 23 | FAutoIdentity | 自增列 | int | - | ✓ |  |

### 181. `TM_GL_VOUCHERHEADUNION` — TM_GL_VOUCHERHEADUNION(业务单据生成总账凭证头合并临时表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSourceBillKey | 来源单据内码 | nvarchar(36) | 36 |  |  |
| 2 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |
| 3 | FVOUCHERGROUPID | 凭证字 | int | - | ✓ |  |
| 4 | FYEAR | 年度 | int | - | ✓ |  |
| 5 | FPERIOD | 期间 | int | - | ✓ |  |
| 6 | FUnoinFieldValue | 汇总值 | int | - | ✓ |  |
| 7 | FVoucherID | 凭证内码 | int | - | ✓ |  |
| 8 | FNewID | 顺序号 | int | - | ✓ |  |

### 182. `TM_GL_VOUCHERPOST` — TM_GL_VOUCHERPOST(过账凭证临时表)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FInvalid | 是否作废凭证 | char(1) | 1 | ✓ |  |
| 2 | FCanPost | 能否过账标记 | int | - | ✓ |  |
| 3 | FAccountBookID | 账簿内码 | int | - | ✓ |  |
| 4 | FYear | 年度 | int | - | ✓ |  |
| 5 | FPeriod | 期间 | int | - | ✓ |  |
| 6 | FAdjustPeriod | 调整期 | int | - | ✓ |  |
| 7 | FVoucherID | 凭证内码 | int | - | ✓ |  |
| 8 | FVOUCHERGROUPID | 凭证字 | int | - | ✓ |  |
| 9 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |
| 10 | FCHECKERID | 审核 | int | - | ✓ |  |
| 11 | FCASHIERID | 出纳 | int | - | ✓ |  |
| 12 | FPosted | 是否过账 | char(1) | 1 | ✓ |  |
| 13 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 14 | FErrorInfor | 错误信息 | nvarchar(255) | 255 | ✓ |  |
| 15 | FNeedCashCheck | 现金检查标记 | int | - | ✓ |  |

### 183. `TM_GL_VOUCHERPOSTBALANCE` — TM_GL_VOUCHERPOSTBALANCE(过账凭证科目余额临时表)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FParentID | 父科目ID | int | - | ✓ |  |
| 2 | FLevel | 科目级别 | int | - | ✓ |  |
| 3 | FDetail | 是否明细科目 | int | - | ✓ |  |
| 4 | FAccountBookID | 账簿内码 | int | - | ✓ |  |
| 5 | FYear | 年度 | int | - | ✓ |  |
| 6 | FPeriod | 期间 | int | - | ✓ |  |
| 7 | FAdjustPeriod | 调整期 | int | - | ✓ |  |
| 8 | FAccountID | 会计科目 | int | - | ✓ |  |
| 9 | FDetailID | 核算维度 | int | - | ✓ |  |
| 10 | FCurrencyID | 币别 | int | - | ✓ |  |
| 11 | FBeginBalanceFor | 期初原币金额 | decimal(38,10) | 38 | ✓ |  |
| 12 | FDebitFor | 借方原币金额 | decimal(38,10) | 38 | ✓ |  |
| 13 | FCreditFor | 贷方原币金额 | decimal(38,10) | 38 | ✓ |  |
| 14 | FYtdDebitFor | 本年累计借方原币金额 | decimal(38,10) | 38 | ✓ |  |
| 15 | FYtdCreditFor | 本年累计贷方原币金额 | decimal(38,10) | 38 | ✓ |  |
| 16 | FEndBalanceFor | 期末原币金额 | decimal(38,10) | 38 | ✓ |  |
| 17 | FBeginBalance | 期初本位币金额 | decimal(38,10) | 38 | ✓ |  |
| 18 | FDebit | 借方本位币金额 | decimal(38,10) | 38 | ✓ |  |
| 19 | FCredit | 贷方本位币金额 | decimal(38,10) | 38 | ✓ |  |
| 20 | FYtdDebit | 本年累计借方本位币金额 | decimal(38,10) | 38 | ✓ |  |
| 21 | FYtdCredit | 本年累计贷方本位币金额 | decimal(38,10) | 38 | ✓ |  |
| 22 | FEndBalance | 期末本位币金额 | decimal(38,10) | 38 | ✓ |  |

### 184. `TM_GL_VOUCHERPOSTBALANCEQTY` — TM_GL_VOUCHERPOSTBALANCEQTY（数量金额余额表临时表）

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPARENTID | 父ID | int | - |  |  |
| 2 | FLEVEL | 级次 | int | - |  |  |
| 3 | FDETAIL | 维度 | int | - |  |  |
| 4 | FACCOUNTBOOKID | 账簿 | int | - |  |  |
| 5 | FYEAR | 年度 | int | - |  |  |
| 6 | FPERIOD | 期间 | int | - |  |  |
| 7 | FADJUSTPERIOD | 调整期 | int | - |  |  |
| 8 | FACCOUNTID | 科目 | int | - |  |  |
| 9 | FDETAILID | 核算维度 | int | - |  |  |
| 10 | FCURRENCYID | 币别 | int | - |  |  |
| 11 | FBEGINQTY | 起始数量 | decimal(23,10) | 23 |  |  |
| 12 | FBEGINBASEUNITQTY | 起始单位数量 | decimal(23,10) | 23 |  |  |
| 13 | FDEBITQTY | 借方数量 | decimal(23,10) | 23 |  |  |
| 14 | FDEBITBASEUNITQTY | 借方单位数量 | decimal(23,10) | 23 |  |  |
| 15 | FCREDITQTY | 贷方数量 | decimal(23,10) | 23 |  |  |
| 16 | FCREDITBASEUNITQTY | 贷方单位数量 | decimal(23,10) | 23 |  |  |
| 17 | FYTDDEBITQTY | 借方年度累计数量 | decimal(23,10) | 23 |  |  |
| 18 | FYTDDEBITBASEUNITQTY | 借方年度累计单位数量 | decimal(23,10) | 23 |  |  |
| 19 | FYTDCREDITQTY | 贷方年度数量 | decimal(23,10) | 23 |  |  |
| 20 | FYTDCREDITBASEUNITQTY | 贷方年度单位数量 | decimal(23,10) | 23 |  |  |
| 21 | FENDQTY | 期末数量 | decimal(23,10) | 23 |  |  |
| 22 | FENDBASEUNITQTY | 期末单位数量 | decimal(23,10) | 23 |  |  |

### 185. `TM_GL_VOUCHERPOSTENTRY` — TM_GL_VOUCHERPOSTENTRY(过账凭证分录临时表)

- 字段 **26** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAccountBookID | 账簿内码 | int | - | ✓ |  |
| 2 | FYear | 年度 | int | - | ✓ |  |
| 3 | FPeriod | 期间 | int | - | ✓ |  |
| 4 | FAdjustPeriod | 调整期 | int | - | ✓ |  |
| 5 | FVoucherID | 凭证内码 | int | - | ✓ |  |
| 6 | FAccountID | 会计科目 | int | - | ✓ |  |
| 7 | FDetailID | 核算维度 | int | - | ✓ |  |
| 8 | FCurrencyID | 币别 | int | - | ✓ |  |
| 9 | FEntryID | 分录内码 | int | - | ✓ |  |
| 10 | FDC | 借贷方向 | smallint | - | ✓ |  |
| 11 | FAmountFor | 原币金额 | decimal(38,10) | 38 | ✓ |  |
| 12 | FAmount | 本位币金额 | decimal(38,10) | 38 | ✓ |  |
| 13 | FDebit | 借方金额 | decimal(38,10) | 38 | ✓ |  |
| 14 | FCredit | 贷方金额 | decimal(38,10) | 38 | ✓ |  |
| 15 | FDebitFor | 借方原币金额 | decimal(38,10) | 38 | ✓ |  |
| 16 | FCreditFor | 贷方原币金额 | decimal(38,10) | 38 | ✓ |  |
| 17 | FMeasureUnitID | 计量单位 | int | - | ✓ |  |
| 18 | TransferPL | 是否结转凭证 | int | - | ✓ |  |
| 19 | McLdgNoCal | 是否多栏账分录 | int | - | ✓ |  |
| 20 | FCreditQty | 贷方数量 | int | - | ✓ |  |
| 21 | FDebitQty | 借方数量 | int | - | ✓ |  |
| 22 | FQuantity | 数量 | int | - | ✓ |  |
| 23 | FDEBITBASEUNITQTY | 借方基本单位数量 | decimal(38,10) | 38 |  |  |
| 24 | FCREDITBASEUNITQTY | 贷方基本单位数量 | decimal(38,10) | 38 |  |  |
| 25 | FACCTUNITQTY | 科目数量 | decimal(38,10) | 38 |  |  |
| 26 | FBASEUNITQTY | 基本单位数量 | decimal(38,10) | 38 |  |  |

### 186. `TM_GL_VOUCHERPOSTPROFIT` — TM_GL_VOUCHERPOSTPROFIT(过账凭证损益临时表)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FParentID | 父科目ID | int | - | ✓ |  |
| 2 | FLevel | 科目级别 | int | - | ✓ |  |
| 3 | FDetail | 是否明细科目 | int | - | ✓ |  |
| 4 | FAccountBookID | 账簿内码 | int | - | ✓ |  |
| 5 | FYear | 年度 | int | - | ✓ |  |
| 6 | FPeriod | 期间 | int | - | ✓ |  |
| 7 | FAdjustPeriod | 调整期 | int | - | ✓ |  |
| 8 | FAccountID | 会计科目 | int | - | ✓ |  |
| 9 | FDetailID | 核算维度 | int | - | ✓ |  |
| 10 | FCurrencyID | 币别 | int | - | ✓ |  |
| 11 | FAmount | 本位币金额 | decimal(38,10) | 38 | ✓ |  |
| 12 | FAmountFor | 原币金额 | decimal(38,10) | 38 | ✓ |  |
| 13 | FYtdAmountFor | 本年累计原币金额 | decimal(38,10) | 38 | ✓ |  |
| 14 | FYtdAmount | 本年累计本位币金额 | decimal(38,10) | 38 | ✓ |  |

### 187. `TM_GL_VOUCHERREPORTTABLE` — TM_GL_VOUCHERREPORTTABLE(业务单据生成总账凭证报告临时表)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编码 | varchar(36) | 36 | ✓ |  |
| 3 | FMakeGroupID | 操作分组编码 | varchar(36) | 36 | ✓ |  |
| 4 | FAcctBookID | 账簿 | int | - | ✓ |  |
| 5 | FSystemID | 来源系统标识 | varchar(36) | 36 |  |  |
| 6 | FSourceBill | 来源单据 | nvarchar(36) | 36 |  |  |
| 7 | FSourceBillID | 来源单据内码 | int | - |  |  |
| 8 | FSourceBillNo | 业务单据编码 | nvarchar(36) | 36 |  |  |
| 9 | FCreateDate | 创建时间 | datetime | - |  |  |
| 10 | FCreatorId | 创建人 | int | - |  |  |
| 11 | FVchTplGroupID | 凭证分组编码 | varchar(36) | 36 |  |  |
| 12 | FYear | 年度 | int | - |  |  |
| 13 | FPeriod | 期间 | int | - |  |  |
| 14 | FIDENTITYID | 序列号 | int | - |  |  |

### 188. `TM_GL_VOUCHERSEQTABLE` — TM_GL_VOUCHERSEQTABLE(业务单据生成总账凭证分录顺序临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERID | 凭证内码 | int | - | ✓ |  |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FNEWID | 顺序号 | int | - | ✓ |  |

### 189. `TM_GL_VOUCHERSEQUENCE` — TM_GL_VOUCHERSEQUENCE(生成总账凭证头顺序临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERID | 凭证号 | int | - | ✓ |  |
| 2 | FNEWID | 顺序号 | int | - | ✓ |  |

### 190. `TM_GL_VOUCHERUNIONEXPLANATION` — TM_GL_VOUCHERUNIONEXPLANATION(业务单据生成总账凭证摘要合并信息临时表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGlVoucherID | 对应的总账凭证内码 | int | - | ✓ |  |
| 2 | FACCOUNTID | 会计科目 | int | - | ✓ |  |
| 3 | FDetailID | 核算维度 | int | - | ✓ |  |
| 4 | FCurrencyID | 币别 | int | - | ✓ |  |
| 5 | FEXCHANGERATETYPE | 汇率类型 | int | - | ✓ |  |
| 6 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 7 | FSettleNo | 结算号 | nvarchar(50) | 50 |  |  |
| 8 | FDC | 借贷方向 | int | - | ✓ |  |
| 9 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 10 | FEntryID | 分录ID | int | - | ✓ |  |
| 11 | FEntryCount | 分录数量 | int | - | ✓ |  |

### 191. `TM_GL_VOUCHERUPDATETABLE` — TM_GL_VOUCHERUPDATETABLE(业务单据生成总账凭证分录更新临时表)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGlVoucherID | 对应的总账凭证内码 | int | - | ✓ |  |
| 2 | FEntryIDX | 报表分录序号 | int | - | ✓ |  |
| 3 | minEntryID | 最小分录编号 | int | - | ✓ |  |
| 4 | FACCOUNTID | 会计科目 | int | - | ✓ |  |
| 5 | FDetailID | 核算维度 | int | - | ✓ |  |
| 6 | FCurrencyID | 币别 | int | - | ✓ |  |
| 7 | FEXCHANGERATETYPE | 汇率类型 | int | - | ✓ |  |
| 8 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 9 | FSettleNo | 结算号 | nvarchar(50) | 50 |  |  |
| 10 | FDC | 借贷方向 | int | - | ✓ |  |
| 11 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 12 | FEXPLANATION | 摘要 | nvarchar(510) | 510 |  |  |
| 13 | FEntrySeq | 行号 | int | - | ✓ |  |
| 14 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FAMOUNT | 本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FDEBIT | 借方金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FCREDIT | 贷方金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FAutoIdentity | 顺序号 | int | - | ✓ |  |

### 192. `TM_GL_VcHGroupDetail` — TM_GL_VcHGroupDetail(凭证字号明细报告临时表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FIDENTITYID | FIDENTITYID | int | - | ✓ |  |
| 2 | FVoucherId | FVoucherId | nvarchar(255) | 255 | ✓ |  |
| 3 | FVoucherGroup | FVoucherGroup | nvarchar(255) | 255 | ✓ |  |
| 4 | FVoucherCount | FVoucherCount | int | - | ✓ |  |
| 5 | FAccessoryCount | FAccessoryCount | int | - | ✓ |  |

### 193. `TM_GL_VchArraFinal` — TM_GL_VchArraFinal（凭证整理）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERID | Column_1 | int | - |  |  |
| 2 | FVOUCHERGROUPID | Column_2 | int | - |  |  |
| 3 | FVOUCHERGROUPNO | Column_3 | int | - |  |  |
| 4 | FNEWVOUCHERGROUPNO | Column_4 | int | - |  |  |
| 5 | FROWNUM | Column_5 | int | - |  |  |

### 194. `TM_GL_VchArraSort` — TM_GL_VchArraSort（凭证整理）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERID | Column_1 | int | - |  |  |
| 2 | FVOUCHERGROUPID | Column_2 | int | - |  |  |
| 3 | FVOUCHERGROUPNO | Column_3 | int | - |  |  |
| 4 | FNEWVOUCHERGROUPNO | Column_4 | int | - |  |  |

### 195. `TM_GL_VchArraVchData` — TM_GL_VchArraVchData（凭证整理）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERID | 凭证内码 | int | - |  |  |
| 2 | FVOUCHERGROUPID | 凭证字 | int | - |  |  |
| 3 | FVOUCHERGROUPNO | 原凭证号 | int | - |  |  |
| 4 | FNEWVOUCHERGROUPNO | 新凭证号 | int | - |  |  |

### 196. `TM_GL_VchBillNos` — TM_GL_VchBillNos(凭证BillNo临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | FVoucherID | int | - | ✓ |  |
| 2 | FBILLNO | FBILLNO | nvarchar(30) | 30 | ✓ |  |

### 197. `TM_GL_VchEntryCount` — TM_GL_VchEntryCount(凭证借贷方分录数)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERID | 主表内码 | int | - | ✓ |  |
| 2 | FDebitCount | 借方分录数 | int | - | ✓ |  |
| 3 | FCreditCount | 贷方分录数 | int | - | ✓ |  |

### 198. `TM_GL_VchEntryData` — TM_GL_VchEntryData(凭证分录临时表)

- 字段 **46** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | FVoucherID | int | - | ✓ |  |
| 2 | FAMOUNTFOR | FAMOUNTFOR | decimal(23,10) | 23 | ✓ |  |
| 3 | FAMOUNT | FAMOUNT | decimal(23,10) | 23 | ✓ |  |
| 4 | FTemplateID | FTemplateID | nvarchar(510) | 510 |  |  |
| 5 | FTmplGroupID | FTmplGroupID | nvarchar(510) | 510 |  |  |
| 6 | FTmplEntryID | FTmplEntryID | nvarchar(510) | 510 |  |  |
| 7 | FSourceBillKey | FSourceBillKey | nvarchar(510) | 510 |  |  |
| 8 | FSourceBillID | FSourceBillID | int | - |  |  |
| 9 | FSourceBillNo | FSourceBillNo | nvarchar(510) | 510 |  |  |
| 10 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 11 | FEXPLANATION | FEXPLANATION | nvarchar(510) | 510 |  |  |
| 12 | FACCOUNTID | FACCOUNTID | int | - | ✓ |  |
| 13 | FDetailID | FDetailID | int | - |  |  |
| 14 | FVchCyID | FVchCyID | int | - | ✓ |  |
| 15 | FEXCHANGERATETYPE | FEXCHANGERATETYPE | int | - | ✓ |  |
| 16 | FEXCHANGERATE | FEXCHANGERATE | decimal(23,10) | 23 | ✓ |  |
| 17 | FDC | FDC | int | - | ✓ |  |
| 18 | FSettleTypeID | FSettleTypeID | int | - | ✓ |  |
| 19 | FSettleNo | FSettleNo | nvarchar(50) | 50 |  |  |
| 20 | fdebit | fdebit | decimal(23,10) | 23 | ✓ |  |
| 21 | fcredit | fcredit | decimal(23,10) | 23 | ✓ |  |
| 22 | fentryseq | fentryseq | int | - | ✓ |  |
| 23 | FYEAR | FYEAR | int | - | ✓ |  |
| 24 | FPERIOD | FPERIOD | int | - | ✓ |  |
| 25 | FVchDateX | FVchDateX | datetime | - | ✓ |  |
| 26 | FRateCalType | FRateCalType | int | - | ✓ |  |
| 27 | FCyForID | FCyForID | int | - | ✓ |  |
| 28 | FProfit | FProfit | nvarchar(50) | 50 |  |  |
| 29 | FAccMapID | FAccMapID | nvarchar(50) | 50 |  |  |
| 30 | FBillNo | FBillNo | nvarchar(50) | 50 |  |  |
| 31 | FVchEntryTypeName | FVchEntryTypeName | nvarchar(50) | 50 |  |  |
| 32 | FAmtDigits | FAmtDigits | int | - | ✓ |  |
| 33 | FAmtForDigits | FAmtForDigits | int | - | ✓ |  |
| 34 | FISHS | FISHS | int | - |  |  |
| 35 | FMainBookCyForID | FMainBookCyForID | int | - |  |  |
| 36 | FAcctPolicyID | FAcctPolicyID | int | - |  |  |
| 37 | FAcctPolicyCyID | FAcctPolicyCyID | int | - |  |  |
| 38 | FAcctPolicyRateTypeID | FAcctPolicyRateTypeID | int | - |  |  |
| 39 | FMainPolicyCyID | FMainPolicyCyID | int | - |  |  |
| 40 | FMainPolicyRateTypeID | FMainPolicyRateTypeID | int | - |  |  |
| 41 | FAutoCalType | FAutoCalType | int | - |  |  |
| 42 | FAmountForCalType | FAmountForCalType | char(10) | 10 |  |  |
| 43 | FExStatus | FExStatus | char(1) | 1 |  |  |
| 44 | FTmplGroupSeq | FTmplGroupSeq | int | - |  |  |
| 45 | FTmplEntrySeq | FTmplEntrySeq | int | - |  |  |
| 46 | FAutoIdentity | FAutoIdentity | int | - | ✓ |  |

### 199. `TM_GL_VchID` — TM_GL_VchID(凭证ID临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | FVoucherID | int | - | ✓ |  |
| 2 | FEntryID | FEntryID | int | - | ✓ |  |
| 3 | minEntryID | minEntryID | int | - | ✓ |  |
| 4 | FAutoIdentity | FAutoIdentity | int | - | ✓ |  |

### 200. `TM_GL_VchNoUseGroupNo` — TM_GL_VchNoUseGroupNo（未使用的凭证号）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |
| 2 | FNO | 编号 | int | - | ✓ |  |
| 3 | FROWNO | 行号 | int | - | ✓ |  |

### 201. `TM_GL_VchReport` — TM_GL_VchReport(凭证报告临时表)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - |  | PK |
| 2 | FBILLNO | FBILLNO | nvarchar(10) | 10 |  |  |
| 3 | FMakeGroupID | FMakeGroupID | nvarchar(80) | 80 |  |  |
| 4 | FAcctBookID | FAcctBookID | int | - |  |  |
| 5 | FSystemID | FSystemID | nvarchar(80) | 80 |  |  |
| 6 | FSourceBill | FSourceBill | nvarchar(80) | 80 |  |  |
| 7 | FSourceBillID | FSourceBillID | int | - | ✓ |  |
| 8 | FSourceBillNo | FSourceBillNo | nvarchar(50) | 50 | ✓ |  |
| 9 | FCreateDate | FCreateDate | nvarchar(80) | 80 |  |  |
| 10 | FCreatorId | FCreatorId | int | - |  |  |
| 11 | FYear | FYear | int | - |  |  |
| 12 | FPeriod | FPeriod | int | - |  |  |
| 13 | FIDENTITYID | FIDENTITYID | int | - | ✓ |  |

### 202. `TM_GL_Voucher` — TM_GL_Voucher(凭证临时表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNTBOOKID | FACCOUNTBOOKID | int | - | ✓ |  |
| 2 | FDATE | FDATE | datetime | - | ✓ |  |
| 3 | FPOSTERID | FPOSTERID | int | - | ✓ |  |
| 4 | FACCOUNTID | FACCOUNTID | int | - | ✓ |  |
| 5 | FVoucherID | FVoucherID | int | - | ✓ |  |
| 6 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 7 | FEXCHANGERATE | FEXCHANGERATE | decimal(23,10) | 23 | ✓ |  |
| 8 | fdebit | fdebit | decimal(23,10) | 23 | ✓ |  |
| 9 | fcredit | fcredit | decimal(23,10) | 23 | ✓ |  |
| 10 | FCURRENCYID | FCURRENCYID | int | - | ✓ |  |
| 11 | FAMOUNTFOR | FAMOUNTFOR | decimal(23,10) | 23 | ✓ |  |
| 12 | FDetailID | FDetailID | int | - | ✓ |  |

### 203. `TM_GL_VoucherBuildReport` — TM_GL_VoucherBuildReport(凭证生成报告临时表)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBillNo | 单据编码 | varchar(36) | 36 |  |  |
| 3 | FMakeGroupID | 操作分组编码 | varchar(36) | 36 |  |  |
| 4 | FAcctBookID | 账簿 | int | - |  |  |
| 5 | FSystemID | 系统id | varchar(36) | 36 |  |  |
| 6 | FSourceBill | 来源单据 | varchar(36) | 36 |  |  |
| 7 | FSourceBillID | 业务单据内码 | int | - |  |  |
| 8 | FSourceBillNo | 业务单据编码 | varchar(50) | 50 |  |  |
| 9 | FCreateDate | 操作日期 | datetime | - |  |  |
| 10 | FCreatorId | 操作人 | int | - |  |  |
| 11 | FVchTplGroupID | 凭证分组编码 | varchar(36) | 36 |  |  |
| 12 | FYEAR | 年 | int | - |  |  |
| 13 | FPERIOD | 期 | int | - |  |  |

### 204. `TM_GL_VoucherCashflowData` — TM_GL_VoucherCashflowData（获取范围内凭证现金流量数据）

- 字段 **39** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 内码 | int | - | ✓ |  |
| 2 | FYEAR | 年 | int | - |  |  |
| 3 | FPERIOD | 期 | int | - |  |  |
| 4 | FDATE | 日期 | datetime | - |  |  |
| 5 | FVoucherGroup | 凭证字名称 | nvarchar(50) | 50 |  |  |
| 6 | FVOUCHERGROUPNO | 凭证号 | int | - |  |  |
| 7 | FEXPLANATION | 摘要 | nvarchar(500) | 500 |  |  |
| 8 | FAcctNo | 科目代码 | nvarchar(80) | 80 |  |  |
| 9 | FAcctName | 科目名称 | nvarchar(80) | 80 |  |  |
| 10 | FDETAILNUMBER | 核算维度编码 | nvarchar(500) | 500 |  |  |
| 11 | FDETAILNAME | 核算维度名称 | nvarchar(800) | 800 |  |  |
| 12 | FCurrency | 币别名称 | nvarchar(80) | 80 |  |  |
| 13 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 |  |  |
| 14 | fdebit | 借方金额 | decimal(23,10) | 23 |  |  |
| 15 | fcredit | 贷方金额 | decimal(23,10) | 23 |  |  |
| 16 | FCashflowAmount | 本位币金额 | decimal(23,10) | 23 |  |  |
| 17 | FCFItemNo | 现金流量编码 | nvarchar(30) | 30 |  |  |
| 18 | FCFItemName | 名称 | nvarchar(255) | 255 |  |  |
| 19 | FCFSubItemNo | 现金流量子编码 | nvarchar(30) | 30 |  |  |
| 20 | FCFSubItemName | 子名称 | nvarchar(80) | 80 |  |  |
| 21 | FAMOUNTFORDIGITS | 原币金额精度 | int | - |  |  |
| 22 | FAMOUNTDIGITS | 金额精度 | int | - |  |  |
| 23 | FACCOUNTID | 会计科目 | int | - |  |  |
| 24 | FOPPACCOUNTID | 对方科目 | int | - |  |  |
| 25 | FOPPACCTNO | 对方科目编码 | nvarchar(80) | 80 |  |  |
| 26 | FISCASH | 是否现金科目 | char(1) | 1 |  |  |
| 27 | FISBANK | 是否银行科目 | char(1) | 1 |  |  |
| 28 | FISCASHFLOW | 是否现金等价物 | char(1) | 1 |  |  |
| 29 | FCURRENCYID | 币别 | int | - |  |  |
| 30 | FITEMID | 主表项目 | int | - |  |  |
| 31 | FSUBITEMID | 附表项目 | int | - |  |  |
| 32 | FDetailID | 核算维度 | int | - |  |  |
| 33 | FENTRYID | 分录内码 | int | - |  | PK |
| 34 | FCASHFLOWITEM | 是否已指定现金流量 | char(1) | 1 |  |  |
| 35 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 36 | FCREATORNAME | 创建 | nvarchar(255) | 255 |  |  |
| 37 | FCHECKERNAME | 审核 | nvarchar(255) | 255 |  |  |
| 38 | FCASHIERNAME | 出纳 | nvarchar(255) | 255 |  |  |
| 39 | FPOSTERNAME | 过账人 | nvarchar(255) | 255 |  |  |

### 205. `TM_GL_VoucherCashflowFilter` — TM_GL_VoucherCashflowFilter（获取范围内凭证现金流量子数据）

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FIDENTITYID | 自增 | int | - |  |  |
| 2 | FVoucherID | 内码 | int | - |  |  |
| 3 | FYEAR | 年 | nvarchar(50) | 50 | ✓ |  |
| 4 | FPERIOD | 期 | nvarchar(50) | 50 | ✓ |  |
| 5 | FDATE | 日期 | datetime | - |  |  |
| 6 | FVoucherGroup | 凭证字名称 | nvarchar(50) | 50 |  |  |
| 7 | FVOUCHERGROUPNO | 凭证号 | nvarchar(50) | 50 |  |  |
| 8 | FEXPLANATION | 摘要 | nvarchar(500) | 500 |  |  |
| 9 | FAcctNo | 科目代码 | nvarchar(80) | 80 |  |  |
| 10 | FAcctName | 科目名称 | nvarchar(80) | 80 |  |  |
| 11 | FCurrency | 币别名称 | nvarchar(80) | 80 |  |  |
| 12 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 |  |  |
| 13 | fdebit | 借方金额 | decimal(23,10) | 23 |  |  |
| 14 | fcredit | 贷方金额 | decimal(23,10) | 23 |  |  |
| 15 | FCashflowAmount | 本位币金额 | decimal(23,10) | 23 |  |  |
| 16 | FCFItemNo | 现金流量编码 | nvarchar(30) | 30 |  |  |
| 17 | FCFItemName | 名称 | nvarchar(255) | 255 |  |  |
| 18 | FCFSubItemNo | 现金流量子编码 | nvarchar(30) | 30 |  |  |
| 19 | FCFSubItemName | 子名称 | nvarchar(80) | 80 |  |  |
| 20 | FAMOUNTFORDIGITS | 原币金额精度 | int | - |  |  |
| 21 | FAMOUNTDIGITS | 金额精度 | int | - |  |  |
| 22 | FFormId | 来源ID | nvarchar(80) | 80 |  |  |
| 23 | FDataType | 类型 | nvarchar(80) | 80 |  |  |

### 206. `TM_GL_VoucherClearBill` — TM_GL_VoucherClearBill（凭证生成情况查询清除无数据的单据类型）

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 编号ID | nvarchar(40) | 40 |  | PK |

### 207. `TM_GL_VoucherData` — TM_GL_VoucherData(凭证数据临时表)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | FVoucherID | int | - | ✓ |  |
| 2 | FATTACHMENTS | FATTACHMENTS | int | - |  |  |
| 3 | FVOUCHERGROUPID | FVOUCHERGROUPID | int | - | ✓ |  |
| 4 | FVoucherGroup | FVoucherGroup | nvarchar(50) | 50 | ✓ |  |
| 5 | FAcctNo | FAcctNo | nvarchar(80) | 80 | ✓ |  |
| 6 | FAcctName | FAcctName | nvarchar(80) | 80 | ✓ |  |
| 7 | FACCOUNTID | FACCOUNTID | int | - | ✓ |  |
| 8 | FPARENTID | FPARENTID | int | - | ✓ |  |
| 9 | FLEVEL | FLEVEL | int | - | ✓ |  |
| 10 | FISDETAIL | FISDETAIL | char(1) | 1 | ✓ |  |
| 11 | FDebitFor | FDebitFor | decimal(23,10) | 23 | ✓ |  |
| 12 | FCreditFor | FCreditFor | decimal(23,10) | 23 | ✓ |  |
| 13 | fdebit | fdebit | decimal(23,10) | 23 | ✓ |  |
| 14 | fcredit | fcredit | decimal(23,10) | 23 | ✓ |  |
| 15 | FAMOUNTDIGITS | FAMOUNTDIGITS | int | - | ✓ |  |
| 16 | FStdAmountDigits | FStdAmountDigits | int | - | ✓ |  |

### 208. `TM_GL_VoucherDetailData` — TM_GL_VoucherDetailData(凭证明细数据临时表)

- 字段 **40** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDataType | FDataType | int | - | ✓ |  |
| 2 | FVoucherID | FVoucherID | int | - | ✓ |  |
| 3 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 4 | FACCTID | FACCTID | int | - | ✓ |  |
| 5 | FYEAR | FYEAR | int | - | ✓ |  |
| 6 | FPERIOD | FPERIOD | int | - | ✓ |  |
| 7 | FBALANCEID | FBALANCEID | nvarchar(80) | 80 | ✓ |  |
| 8 | FBALANCENAME | FBALANCENAME | nvarchar(1000) | 1000 | ✓ |  |
| 9 | FDETAILID | FDETAILID | int | - | ✓ |  |
| 10 | FDATE | FDATE | datetime | - |  |  |
| 11 | FCREATEDATE | FCREATEDATE | datetime | - |  |  |
| 12 | FVCHGROUPID | FVCHGROUPID | nvarchar(80) | 80 | ✓ |  |
| 13 | FVCHGROUPNO | FVCHGROUPNO | int | - | ✓ |  |
| 14 | FEXPLANATION | FEXPLANATION | nvarchar(510) | 510 | ✓ |  |
| 15 | FSETTLETYPEID | FSETTLETYPEID | nvarchar(80) | 80 | ✓ |  |
| 16 | FSETTLENO | FSETTLENO | nvarchar(50) | 50 |  |  |
| 17 | FSIDEACCTID | FSIDEACCTID | int | - |  |  |
| 18 | FSIDEBALANCEID | FSIDEBALANCEID | nvarchar(80) | 80 | ✓ |  |
| 19 | FSIDEBALANCENAME | FSIDEBALANCENAME | nvarchar(80) | 80 | ✓ |  |
| 20 | FSIDEDETAILID | FSIDEDETAILID | int | - | ✓ |  |
| 21 | FSIDEDETAILNUMBER | FSIDEDETAILNUMBER | nvarchar(80) | 80 | ✓ |  |
| 22 | FSIDEDETAILNAME | FSIDEDETAILNAME | nvarchar(500) | 500 | ✓ |  |
| 23 | FINTERNALIND | FINTERNALIND | nvarchar(50) | 50 | ✓ |  |
| 24 | FCURRENCY | FCURRENCY | nvarchar(80) | 80 | ✓ |  |
| 25 | FEXCHANGERATE | FEXCHANGERATE | decimal(23,10) | 23 | ✓ |  |
| 26 | FAMOUNTFOR | FAMOUNTFOR | decimal(26,10) | 26 | ✓ |  |
| 27 | FDEBIT | FDEBIT | decimal(26,10) | 26 | ✓ |  |
| 28 | FDEBITFor | FDEBITFor | decimal(26,10) | 26 | ✓ |  |
| 29 | FCREDIT | FCREDIT | decimal(26,10) | 26 | ✓ |  |
| 30 | FCREDITFor | FCREDITFor | decimal(26,10) | 26 | ✓ |  |
| 31 | FDC | FDC | nvarchar(10) | 10 | ✓ |  |
| 32 | FBALANCES | FBALANCES | decimal(26,10) | 26 | ✓ |  |
| 33 | FBALANCESFor | FBALANCESFor | decimal(26,10) | 26 | ✓ |  |
| 34 | FAMOUNTDIGITS | FAMOUNTDIGITS | int | - | ✓ |  |
| 35 | FENTRYSEQ | FENTRYSEQ | int | - |  |  |
| 36 | FSEQUNCE | FSEQUNCE | int | - |  |  |
| 37 | FAUDITUSERID | FAUDITUSERID | nvarchar(50) | 50 |  |  |
| 38 | FCASHUSERID | FCASHUSERID | nvarchar(50) | 50 |  |  |
| 39 | FPOSTUSERID | FPOSTUSERID | nvarchar(50) | 50 |  |  |
| 40 | FSUBCREATORID | FSUBCREATORID | nvarchar(50) | 50 |  |  |

### 209. `TM_GL_VoucherEntry` — TM_GL_VoucherEntry(凭证分录临时表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERID | FVOUCHERID | int | - | ✓ |  |
| 2 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 3 | FAccountID | FAccountID | int | - | ✓ |  |
| 4 | FAMOUNT | FAMOUNT | decimal(23,10) | 23 | ✓ |  |
| 5 | FAMOUNTFOR | FAMOUNTFOR | decimal(23,10) | 23 | ✓ |  |
| 6 | FExchangeRate | FExchangeRate | decimal(23,10) | 23 | ✓ |  |
| 7 | FDC | FDC | int | - | ✓ |  |

### 210. `TM_GL_VoucherEntrySplitCredit` — TM_GL_VoucherEntrySplitCredit（凭证分录进行拆分保存代信息临时表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 主表内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 4 | FDC | 借贷方向 | smallint | - | ✓ |  |
| 5 | FSIGN | 标记 | int | - |  |  |

### 211. `TM_GL_VoucherEntrySplitDebit` — TM_GL_VoucherEntrySplitDebit（凭证分录进行拆分保存借信息临时表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 主表内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FAMOUNTFOR | 原币金额 | decimal(23,10) | 23 | ✓ |  |
| 4 | FDC | 借贷方向 | smallint | - | ✓ |  |
| 5 | FSIGN | 标记 | int | - |  |  |

### 212. `TM_GL_VoucherGroupNOArrange` — TM_GL_VoucherGroupNOArrange（凭证整理中存放GROUPNO）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERID | 凭证ID | int | - |  |  |
| 2 | FVOUCHERGROUPID | 凭证号ID | int | - |  |  |
| 3 | FVOUCHERGROUPNO | 凭证号 | int | - |  |  |
| 4 | FNEWVOUCHERGROUPNO | 新凭证号 | int | - |  |  |

### 213. `TM_GL_VoucherGroupNo` — TM_GL_VoucherGroupNo（过账存放指定范围内的凭证临时表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FYear | 年度 | int | - |  |  |
| 2 | FVOUCHERGROUPID | 凭证字 | int | - | ✓ |  |
| 3 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |
| 4 | FPeriod | 期间 | int | - |  |  |
| 5 | FVoucherID | 内码 | int | - | ✓ |  |

### 214. `TM_GL_VoucherGroupNoList` — TM_GL_VoucherGroupNoList(所有凭证号)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherGroupNo | 凭证号 | int | - | ✓ |  |
| 2 | FROWNO | 行号 | int | - | ✓ |  |

### 215. `TM_GL_VoucherID` — TM_GL_VoucherID(凭证ID临时表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | FVoucherID | int | - | ✓ |  |
| 2 | FTemplateID | FTemplateID | nvarchar(510) | 510 |  |  |
| 3 | FTmplGroupID | FTmplGroupID | nvarchar(510) | 510 |  |  |
| 4 | FSourceBillKey | FSourceBillKey | nvarchar(510) | 510 |  |  |
| 5 | FSourceBillID | FSourceBillID | int | - |  |  |
| 6 | FBillNo | FBillNo | nvarchar(50) | 50 |  |  |
| 7 | FAutoIdentity | FAutoIdentity | int | - | ✓ |  |

### 216. `TM_GL_VoucherInvalid` — TM_GL_VoucherInvalid(凭证作废处理临时表)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERID | 凭证内码 | int | - | ✓ |  |
| 2 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |
| 3 | FACCOUNTBOOKNAME | 账簿名称 | nvarchar(80) | 80 | ✓ |  |
| 4 | FYEAR | 年度 | int | - | ✓ |  |
| 5 | FPERIOD | 期间 | int | - | ✓ |  |
| 6 | FVCHGROUPNAME | 凭证字 | nvarchar(80) | 80 |  |  |
| 7 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |
| 8 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 9 | FCASHIERID | 出纳 | int | - | ✓ |  |
| 10 | FCHECKERID | 审核 | int | - | ✓ |  |
| 11 | FPOSTED | 是否过账 | char(1) | 1 | ✓ |  |
| 12 | FINVALID | 是否作废凭证 | char(1) | 1 |  |  |
| 13 | FINVALIDERID | 作废人 | int | - |  |  |
| 14 | FSYSTEMID | 来源系统标识 | varchar(36) | 36 |  |  |
| 15 | FISSUCCESS | 操作是否成功标识 | char(1) | 1 | ✓ |  |
| 16 | FISOPERATE | 操作是否操作标识 | char(1) | 1 | ✓ |  |
| 17 | FRESULT | 操作结果 | varchar(200) | 200 | ✓ |  |
| 18 | FCURRENTYEAR | 所在账簿的年度 | int | - | ✓ |  |
| 19 | FCURRENTPERIOD | 所在账簿的期间 | int | - | ✓ |  |
| 20 | FACCTORGID | 所在的组织 | int | - | ✓ |  |
| 21 | FISADJUSTVOUCHER | 是否调整期凭证 | char(1) | 1 | ✓ |  |

### 217. `TM_GL_VoucherMaxGroupNO` — TM_GL_VoucherMaxGroupNO（凭证整理中存放最大GROUPNO）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERGROUPID | 凭证号ID | int | - |  |  |
| 2 | FVOUCHERGROUPNO | 凭证号 | int | - |  |  |

### 218. `TM_GL_VoucherNoArrange` — TM_GL_VoucherNoArrange（凭证整理中存放凭证号）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERID | 凭证ID | int | - |  |  |
| 2 | FVOUCHERGROUPID | 凭证号ID | int | - |  |  |
| 3 | FVOUCHERGROUPNO | 凭证号 | int | - |  |  |
| 4 | FNEWVOUCHERGROUPNO | 新凭证号 | int | - |  |  |

### 219. `TM_GL_VoucherNoArrangeFina` — TM_GL_VoucherNoArrangeFina（凭证整理中存放最终的凭证号）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERID | 凭证ID | int | - |  |  |
| 2 | FVOUCHERGROUPID | 凭证号ID | int | - |  |  |
| 3 | FVOUCHERGROUPNO | 凭证号 | int | - |  |  |
| 4 | FNEWVOUCHERGROUPNO | 新凭证号 | int | - |  |  |
| 5 | ROW_NUM | 行号 | int | - |  |  |

### 220. `TM_GL_VoucherNoArrangeSort` — TM_GL_VoucherNoArrangeSort（凭证整理中存放排序的凭证号）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERID | 凭证ID | int | - |  |  |
| 2 | FVOUCHERGROUPID | 凭证号ID | int | - |  |  |
| 3 | FVOUCHERGROUPNO | 凭证号 | int | - |  |  |
| 4 | FNEWVOUCHERGROUPNO | 新凭证号 | int | - |  |  |

### 221. `TM_GL_VoucherNoCheckGroupNO` — TM_GL_VoucherNoCheckGroupNO（凭证整理中存放未审核的凭证号）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVOUCHERID | 凭证ID | int | - |  |  |
| 2 | FVOUCHERGROUPID | 凭证号ID | int | - |  |  |
| 3 | FVOUCHERGROUPNO | 凭证号 | int | - |  |  |
| 4 | FNEWVOUCHERGROUPNO | 新凭证号 | int | - |  |  |
| 5 | ROW_NUM | 行号 | int | - |  |  |

### 222. `TM_GL_VoucherPag` — TM_GL_VoucherPag(从凭证联查明细账的分页)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTID | FACCTID | int | - | ✓ |  |
| 2 | FNUMBER | FNUMBER | nvarchar(80) | 80 | ✓ |  |
| 3 | FNAME | FNAME | nvarchar(80) | 80 | ✓ |  |
| 4 | FFullName | FFullName | nvarchar(500) | 500 | ✓ |  |
| 5 | FDetailID | FDetailID | int | - | ✓ |  |
| 6 | FITEMDETAILID | FITEMDETAILID | int | - | ✓ |  |
| 7 | FISDETAIL | FISDETAIL | char(1) | 1 | ✓ |  |
| 8 | FCURRENCYID | FCURRENCYID | int | - | ✓ |  |
| 9 | FBEGINBALANCEFOR | FBEGINBALANCEFOR | int | - | ✓ |  |
| 10 | FDEBITFOR | FDEBITFOR | int | - | ✓ |  |
| 11 | FCREDITFOR | FCREDITFOR | int | - | ✓ |  |
| 12 | FENDBALANCEFOR | FENDBALANCEFOR | int | - | ✓ |  |

### 223. `TM_GL_VoucherProduceBill` — TM_GL_VoucherProduceBill（凭证生成情况查询临时存放业务单据临时表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLPKID | 单据ID | int | - |  |  |
| 2 | FBILLNO | 单据编码 | nvarchar(50) | 50 |  |  |
| 3 | FBILLTYPE | 单据类型 | nvarchar(100) | 100 |  |  |
| 4 | FCORRESPONDORGID | 原始组织ID | int | - |  |  |
| 5 | FAcctOrgID | 原始科目ID | int | - |  |  |

### 224. `TM_GL_VoucherProduceResult` — TM_GL_VoucherProduceResult（凭证生成情况查询结果临时表）

- 字段 **33** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSOURCESYTEMID | 来源系统ID | nvarchar(36) | 36 |  |  |
| 2 | FSOURCESYTEM | 来源系统 | nvarchar(100) | 100 |  |  |
| 3 | FACCTBOOKID | 账簿 | int | - |  |  |
| 4 | FACCTBOOKName | 账簿名称 | nvarchar(80) | 80 |  |  |
| 5 | FAccountOrgID | 原始科目ID | int | - |  |  |
| 6 | FAcctSystemID | 科目系统ID | int | - |  |  |
| 7 | FPeriodID | 期间ID | int | - |  |  |
| 8 | FORMID | 关系ID | nvarchar(36) | 36 |  |  |
| 9 | FSOURCEBILL | 来源单据 | nvarchar(100) | 100 |  |  |
| 10 | FVchTmplID | 临时凭证ID | nvarchar(36) | 36 |  |  |
| 11 | FVchTmplGrpID | 临时凭证字ID | nvarchar(36) | 36 |  |  |
| 12 | FBillPKID | 单据ID | int | - |  |  |
| 13 | FBillNO | 单据号 | nvarchar(80) | 80 |  |  |
| 14 | FBillDate | 单据日期 | datetime | - |  |  |
| 15 | FYEAR | 年 | int | - |  |  |
| 16 | FPERIOD | 期间 | int | - |  |  |
| 17 | FNeeVoucher | 所需凭证 | nvarchar(80) | 80 |  |  |
| 18 | FNeeVoucherMsg | 所需凭证提示 | nvarchar(80) | 80 |  |  |
| 19 | FReasonForNot | 不需要的原因 | nvarchar(500) | 500 |  |  |
| 20 | FHaveBizVch | 有的凭证 | nvarchar(10) | 10 |  |  |
| 21 | FBizVchID | 凭证ID | int | - |  |  |
| 22 | FBizVchNo | 凭证号 | nvarchar(80) | 80 |  |  |
| 23 | FHaveGlVch | 拥有的凭证 | nvarchar(10) | 10 |  |  |
| 24 | FGlVchID | 全部凭证ID | int | - |  |  |
| 25 | FGlVchGrpName | 全部凭证名称 | nvarchar(80) | 80 |  |  |
| 26 | FGlVchGrpNO | 全部凭证字号 | nvarchar(80) | 80 |  |  |
| 27 | FCheckItemID | 审核项ID | nvarchar(10) | 10 |  |  |
| 28 | FCheckItem | 审核项 | nvarchar(100) | 100 |  |  |
| 29 | FReasonForNoVch | 不需要凭证原因 | nvarchar(500) | 500 |  |  |
| 30 | FMustVoucher | 必须要的凭证 | nvarchar(80) | 80 |  |  |
| 31 | FVchTmplAcctOrgID | 凭证模板核算组织的值 | nvarchar(200) | 200 |  |  |
| 32 | FBILLCREATOR | 单据创建人 | nvarchar(50) | 50 |  |  |
| 33 | FBILLAUDITOR | 单据审核人 | nvarchar(50) | 50 |  |  |

### 225. `TM_GL_VoucherProduceSearch` — TM_GL_VoucherProduceSearch（凭证生成情况查询临时表）

- 字段 **30** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSOURCESYTEM | 来源系统 | nvarchar(100) | 100 |  |  |
| 2 | FSOURCESYTEMID | 来源系统ID | nvarchar(36) | 36 |  |  |
| 3 | FACCTBOOKID | 账簿 | int | - |  |  |
| 4 | FACCTBOOKName | 账簿名称 | nvarchar(80) | 80 |  |  |
| 5 | FORMID | 来源ID | nvarchar(36) | 36 |  |  |
| 6 | FSOURCEBILL | 来源单据 | nvarchar(100) | 100 |  |  |
| 7 | FVchTmplID | 临时凭证ID | nvarchar(36) | 36 |  |  |
| 8 | FVchTmplGrpID | 临时凭证字ID | nvarchar(36) | 36 |  |  |
| 9 | FBillPKID | 单据ID | int | - |  |  |
| 10 | FBillNO | 单据号 | nvarchar(80) | 80 |  |  |
| 11 | FBillDate | 单据日期 | datetime | - |  |  |
| 12 | FYEAR | 年 | int | - |  |  |
| 13 | FPERIOD | 期间 | int | - |  |  |
| 14 | FNeeVoucher | 所需凭证 | nvarchar(80) | 80 |  |  |
| 15 | FNeeVoucherMsg | 所需凭证提示 | nvarchar(80) | 80 |  |  |
| 16 | FReasonForNot | 不需要的原因 | nvarchar(500) | 500 |  |  |
| 17 | FHaveBizVch | 有的凭证 | nvarchar(10) | 10 |  |  |
| 18 | FBizVchID | 凭证ID | int | - |  |  |
| 19 | FBizVchNo | 凭证号 | nvarchar(80) | 80 |  |  |
| 20 | FHaveGlVch | 拥有的凭证 | nvarchar(10) | 10 |  |  |
| 21 | FGlVchID | 全部凭证ID | int | - |  |  |
| 22 | FGlVchGrpName | 全部凭证名称 | nvarchar(80) | 80 |  |  |
| 23 | FGlVchGrpNO | 全部凭证字号 | nvarchar(80) | 80 |  |  |
| 24 | FCheckItemID | 审核项ID | nvarchar(10) | 10 |  |  |
| 25 | FCheckItem | 审核项 | nvarchar(100) | 100 |  |  |
| 26 | FReasonForNoVch | 不需要凭证原因 | nvarchar(500) | 500 |  |  |
| 27 | FMustVoucher | 必须要的凭证 | nvarchar(80) | 80 |  |  |
| 28 | FVchTmplAcctOrgID | 凭证模板核算组织的值 | nvarchar(200) | 200 |  |  |
| 29 | FBILLCREATOR | 单据创建人 | nvarchar(50) | 50 |  |  |
| 30 | FBILLAUDITOR | 单据审核人 | nvarchar(50) | 50 |  |  |

### 226. `TM_GL_VoucherRangeAll` — TM_GL_VoucherRangeAll（获取凭证范围并整理存放全部凭证临时表）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | ROW_NO | 行号 | int | - |  |  |
| 2 | FVOUCHERGROUPID | 凭证字 | int | - | ✓ |  |
| 3 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |
| 4 | FVoucherID | 内码 | int | - | ✓ |  |

### 227. `TM_GL_VoucherRangeNewUse` — TM_GL_VoucherRangeNewUse（获取凭证范围并整理存放新使用的凭证临时表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | ROW_NO | 行号 | int | - |  |  |
| 2 | OldRowNo | 旧行号 | int | - | ✓ |  |

### 228. `TM_GL_VoucherRangeNoSort` — TM_GL_VoucherRangeNoSort（获取凭证范围并整理存放不需排序凭证临时表）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | ROW_NO | 行号 | int | - |  |  |
| 2 | FVOUCHERGROUPID | 凭证字 | int | - | ✓ |  |
| 3 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |
| 4 | FVoucherID | 内码 | int | - | ✓ |  |

### 229. `TM_GL_VoucherRangeSort` — TM_GL_VoucherRangeSort （获取凭证范围并整理存放排序凭证临时表）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | ROW_NO | 行号 | int | - |  |  |
| 2 | FVOUCHERGROUPID | 凭证字 | int | - | ✓ |  |
| 3 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |
| 4 | FVoucherID | 内码 | int | - | ✓ |  |

### 230. `TM_GL_VoucherSeqGroupNo` — TM_GL_VoucherSeqGroupNo(连续的凭证号)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherGroupNo | 凭证号 | int | - | ✓ |  |
| 2 | FDiff | 行号差量 | int | - | ✓ |  |

### 231. `TM_GL_VoucherSplitAccount` — TM_GL_VoucherSplitAccount（凭证分录进行拆分保存对方科目临时表）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 主表内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | SIDEFENTRYID | 分录内码别名 | int | - |  |  |

### 232. `TM_GL_VoucherYearPeriod` — TM_GL_VoucherYearPeriod（获取某一个期间的凭证临时表）

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVoucherID | 内码 | int | - | ✓ |  |
| 2 | FYEAR | 年 | int | - | ✓ |  |
| 3 | FPERIOD | 期 | int | - | ✓ |  |
| 4 | FVOUCHERGROUPID | 凭证字 | int | - | ✓ |  |
| 5 | FVOUCHERGROUPNO | 凭证号 | int | - | ✓ |  |
| 6 | FPOSTED | 是否过账 | char(1) | 1 | ✓ |  |
| 7 | FCHECKERID | 审核 | int | - | ✓ |  |
| 8 | FInvalid | 是否作废凭证 | char(1) | 1 |  |  |
| 9 | FCASHIERID | 出纳 | int | - | ✓ |  |
| 10 | FDATE | 日期 | datetime | - | ✓ |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FNewGroupNo | 新号 | int | - |  |  |

### 233. `TM_IV_DETAILRPT_DTL` — TM_IV_DETAILRPT_DTL（发票明细数据临时表）

- 字段 **25** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FFORMID | FFORMID | nvarchar(255) | 255 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(255) | 255 | ✓ |  |
| 4 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 5 | FCONTACTUNITID | 往来单位ID | int | - | ✓ |  |
| 6 | FBUSINESSORGID | 业务组织ID | int | - | ✓ |  |
| 7 | FSETTLEORGID | 结算组织ID | int | - | ✓ |  |
| 8 | FRPORGID | 收付组织ID | int | - | ✓ |  |
| 9 | FBUSINESSDEPTID | 业务部门ID | int | - | ✓ |  |
| 10 | FBUSINESSGROUPID | 业务组ID | int | - | ✓ |  |
| 11 | FBUSINESSERID | 业务员ID | int | - | ✓ |  |
| 12 | FBUSINESSTYPEID | 业务描述ID | int | - | ✓ |  |
| 13 | FBILLTYPEID | 单据类型ID | nvarchar(255) | 255 | ✓ |  |
| 14 | FCURRENCYFORID | 原币ID | int | - | ✓ |  |
| 15 | FCURRENCYID | 本位币ID | int | - | ✓ |  |
| 16 | FAMOUNTDIGITSFOR | 原币精度 | int | - | ✓ |  |
| 17 | FAMOUNTDIGITS | 本位币精度 | int | - | ✓ |  |
| 18 | FBEGINBALFOR | 期初余额（原币） | decimal(23,10) | 23 | ✓ |  |
| 19 | FINCREASEAMOUNTFOR | 本期增加（原币） | decimal(23,10) | 23 | ✓ |  |
| 20 | FDECREASEAMOUNTFOR | 本期减少（原币） | decimal(23,10) | 23 | ✓ |  |
| 21 | FENDBALFOR | 期末余额（原币） | decimal(23,10) | 23 | ✓ |  |
| 22 | FBEGINBAL | 期初余额（本位币） | decimal(23,10) | 23 | ✓ |  |
| 23 | FINCREASEAMOUNT | 本期增加（本位币） | decimal(23,10) | 23 | ✓ |  |
| 24 | FDECREASEAMOUNT | 本期减少（本位币） | decimal(23,10) | 23 | ✓ |  |
| 25 | FENDBAL | 期末余额（本位币） | decimal(23,10) | 23 | ✓ |  |

### 234. `TM_IV_DETAILRPT_SUM` — TM_IV_DETAILRPT_SUM（发票汇总数据临时表）

- 字段 **36** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FFORMID | FFORMID | nvarchar(255) | 255 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(255) | 255 | ✓ |  |
| 4 | FDATE | 业务日期 | datetime | - | ✓ |  |
| 5 | FCONTACTUNITTYPE | 往来单位类型 | nvarchar(255) | 255 | ✓ |  |
| 6 | FCONTACTUNITID | 往来单位ID | int | - | ✓ |  |
| 7 | FCONTACTUNITNUMBER | 往来单位编码 | nvarchar(255) | 255 | ✓ |  |
| 8 | FCONTACTUNITNAME | 往来单位名称 | nvarchar(255) | 255 | ✓ |  |
| 9 | FBUSINESSORGID | 业务组织内码 | int | - | ✓ |  |
| 10 | FBUSINESSORGNAME | 业务组织名称 | nvarchar(255) | 255 | ✓ |  |
| 11 | FSETTLEORGID | 结算组织内码 | int | - | ✓ |  |
| 12 | FSETTLEORGNAME | 结算组织名称 | nvarchar(255) | 255 | ✓ |  |
| 13 | FRPORGID | 收付组织内码 | int | - | ✓ |  |
| 14 | FRPORGNAME | 收付组织名称 | nvarchar(255) | 255 | ✓ |  |
| 15 | FBUSINESSDEPTID | 业务部门内码 | int | - | ✓ |  |
| 16 | FBUSINESSDEPTNAME | 业务部门 | nvarchar(255) | 255 | ✓ |  |
| 17 | FBUSINESSGROUPID | 业务组内码 | int | - | ✓ |  |
| 18 | FBUSINESSGROUPNAME | 业务组 | nvarchar(255) | 255 | ✓ |  |
| 19 | FBUSINESSERID | 业务员内码 | int | - | ✓ |  |
| 20 | FBUSINESSERNAME | 业务员 | nvarchar(255) | 255 | ✓ |  |
| 21 | FBUSINESSDESC | 业务描述 | nvarchar(255) | 255 | ✓ |  |
| 22 | FBILLTYPEID | 单据类型内码 | nvarchar(255) | 255 | ✓ |  |
| 23 | FBILLTYPENAME | 单据类型 | nvarchar(255) | 255 | ✓ |  |
| 24 | FCURRENCYFORNAME | 原币 | nvarchar(255) | 255 | ✓ |  |
| 25 | FCURRENCYNAME | 本位币 | nvarchar(255) | 255 | ✓ |  |
| 26 | FAMOUNTDIGITSFOR | 原币精度 | int | - | ✓ |  |
| 27 | FAMOUNTDIGITS | 本位币精度 | int | - | ✓ |  |
| 28 | FBEGINBALFOR | 期初余额（原币） | decimal(23,10) | 23 | ✓ |  |
| 29 | FINCREASEAMOUNTFOR | 本期增加（原币） | decimal(23,10) | 23 | ✓ |  |
| 30 | FDECREASEAMOUNTFOR | 本期减少（原币） | decimal(23,10) | 23 | ✓ |  |
| 31 | FENDBALFOR | 期末余额（原币） | decimal(23,10) | 23 | ✓ |  |
| 32 | FBEGINBAL | 期初余额（本位币） | decimal(23,10) | 23 | ✓ |  |
| 33 | FINCREASEAMOUNT | 本期增加（本位币） | decimal(23,10) | 23 | ✓ |  |
| 34 | FDECREASEAMOUNT | 本期减少（本位币） | decimal(23,10) | 23 | ✓ |  |
| 35 | FENDBAL | 期末余额（本位币） | decimal(23,10) | 23 | ✓ |  |
| 36 | FDATATYPE | FDATATYPE | int | - | ✓ |  |

## 三、本模块外键清单

_本模块无外键记录（TM_ 中间层或仅由应用维护关联）。_
