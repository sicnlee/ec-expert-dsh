# 分类 09：TM_SCM供应链

> 表数 **188** ｜ 字段总数 **2663** ｜ 本模块外键 **0** ｜ 索引：`00-总览与索引.md`
> 定位：供应链临时/中间表层

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `TM_BD_ADJUSTLOTDATAS` | TM_BD_ADJUSTLOTDATAS（批号调整临时表） | 3 | 0 | 0 | 0 |
| 2 | `TM_BD_CONVERTSERIALIDS` | TM_BD_CONVERTSERIALIDS(序列号归档/还原临时表) | 3 | 0 | 0 | 0 |
| 3 | `TM_BD_CUSTOMERALLOCATE` | TM_BD_CUSTOMERALLOCATE（客户分配临时表） | 5 | 0 | 0 | 0 |
| 4 | `TM_BD_LOTVALID` | TM_BD_LOTVALID(单据保存批号校验临时表) | 15 | 0 | 0 | 0 |
| 5 | `TM_BD_NEWSNID` | TM_BD_NEWSNID（单据保存序列号ID临时表） | 2 | 0 | 0 | 0 |
| 6 | `TM_BD_NEWSNLANID` | TM_BD_NEWSNLANID（单据保存序列号多语言表ID临时表） | 2 | 0 | 0 | 0 |
| 7 | `TM_BD_NEWSNORGID` | TM_BD_NEWSNORGID（单据保存序列号组织表ID临时表） | 2 | 0 | 0 | 0 |
| 8 | `TM_BD_NEWSNOTHERID` | TM_BD_NEWSNOTHERID（单据保存序列号附加数据表ID临时表） | 2 | 0 | 0 | 0 |
| 9 | `TM_BD_NEWSNTRACEID` | TM_BD_NEWSNTRACEID（单据保存序列号追踪表ID临时表） | 2 | 0 | 0 | 0 |
| 10 | `TM_BD_SERIALOLDTRACE` | TM_BD_SERIALOLDTRACE（单据序列号删除） | 4 | 0 | 0 | 0 |
| 11 | `TM_BD_SNSAVEVALIDATETMP` | TM_BD_SNSAVEVALIDATETMP(序列号保存校验临时表) | 7 | 0 | 0 | 0 |
| 12 | `TM_BD_SNVALIDATEBL` | TM_BD_SNVALIDATEBL（单据序列号校验单据临时表） | 22 | 0 | 0 | 0 |
| 13 | `TM_BD_SNVALIDATESN` | TM_BD_SNVALIDATESN（单据序列号校验序列号临时表） | 7 | 0 | 0 | 0 |
| 14 | `TM_BD_UPSERIALMASTER` | TM_BD_UPSERIALMASTER（序列号主档更新临时表） | 23 | 0 | 0 | 0 |
| 15 | `TM_BD_UPSERIALORG` | TM_BD_UPSERIALORG(单据序列号保存新组织临时表) 已作废 | 4 | 0 | 0 | 0 |
| 16 | `TM_CRE_ARCCHECKDATA` | TM_CRE_ARCCHECKDATA(信用检查档案数据) | 52 | 0 | 0 | 0 |
| 17 | `TM_CRE_ARCDIMENSION` | TM_CRE_ARCDIMENSION(信用检查的维度) | 9 | 0 | 0 | 0 |
| 18 | `TM_CRE_ARCHIVEDATA` | TM_CRE_ARCHIVEDATA(信用档案临时表) | 11 | 0 | 0 | 0 |
| 19 | `TM_CRE_ARDATA` | TM_CRE_ARDATA(信用应收数据) | 11 | 0 | 0 | 0 |
| 20 | `TM_CRE_CHECKENTRY` | TM_CRE_CHECKENTRY(信用档案检查用) | 20 | 0 | 0 | 0 |
| 21 | `TM_CRE_CREBALANCE` | TM_CRE_CREBALANCE(信用余额表-经过币别换算) | 9 | 0 | 0 | 0 |
| 22 | `TM_CRE_CRECLEANSUMTB` | TM_CRE_CRECLEANSUMTB(信用额度占用预清理汇总表) | 10 | 0 | 0 | 0 |
| 23 | `TM_CRE_CRECLEANTB` | TM_CRE_CRECLEANTB(信用额度占用预清理中间结果表) | 16 | 0 | 0 | 0 |
| 24 | `TM_CRE_CREDITBILLDATA` | TM_CRE_CREDITBILLDATA(信用业务单据集) | 9 | 0 | 0 | 0 |
| 25 | `TM_CRE_CREDITDETAIL` | TM_CRE_CREDITDETAIL(临时信用额度占用表) | 17 | 0 | 0 | 0 |
| 26 | `TM_CRE_EXCEPTIONINFO` | TM_CRE_EXCEPTIONINFO(信用异常信息) | 26 | 0 | 0 | 0 |
| 27 | `TM_CRE_MIDCREDITBILLDATA` | TM_CRE_MIDCREDITBILLDATA(信用业务单据集中间结果) | 17 | 0 | 0 | 0 |
| 28 | `TM_CRE_REBUILDCREDIT` | TM_CRE_REBUILDCREDIT(信用更新临时表) | 8 | 0 | 0 | 0 |
| 29 | `TM_CRE_RECALRESULT` | TM_CRE_RECALRESULT(信用重算结果) | 16 | 0 | 0 | 0 |
| 30 | `TM_CRE_RELATION` | TM_CRE_RELATION(信用关联关系) | 12 | 0 | 0 | 0 |
| 31 | `TM_CRE_RESULTDETAIL` | TM_CRE_RESULTDETAIL(信用重算信息反馈表) | 5 | 0 | 0 | 0 |
| 32 | `TM_CRE_RPTCREDITINFO` | TM_CRE_RPTCREDITINFO(信用状况报表) | 35 | 0 | 0 | 0 |
| 33 | `TM_CRE_RPTCREDITOCCUPYINFO` | TM_CRE_RPTCREDITOCCUPYINFO(信用额度占用明细报表) | 23 | 0 | 0 | 0 |
| 34 | `TM_CRE_RPTCREDITPERMITINFO` | TM_CRE_RPTCREDITPERMITINFO(信用特批状况报表) | 25 | 0 | 0 | 0 |
| 35 | `TM_CRE_RPTCREOCCINFOTMP` | TM_CRE_RPTCREOCCINFOTMP(信用额度占用明细过滤) | 24 | 0 | 0 | 0 |
| 36 | `TM_CRE_RPTEXCEPTION` | TM_CRE_RPTEXCEPTION(信用异常信息报表) | 35 | 0 | 0 | 0 |
| 37 | `TM_CRE_RPTEXFILTER` | TM_CRE_RPTEXFILTER(信用异常报表过滤) | 35 | 0 | 0 | 0 |
| 38 | `TM_CRE_RPTSOURCEBILLNO` | TM_CRE_RPTSOURCEBILLNO(信用明细表源单) | 3 | 0 | 0 | 0 |
| 39 | `TM_CRE_SOURCERELATION` | TM_CRE_SOURCERELATION(信用关联关系关系临时表) | 14 | 0 | 0 | 0 |
| 40 | `TM_CRE_SRCUPDATETABLE` | TM_CRE_SRCUPDATETABLE(信用更新之更新源单临时表) | 6 | 0 | 0 | 0 |
| 41 | `TM_CRE_SUMWRITETABLE` | TM_CRE_SUMWRITETABLE(汇总信用核销金额) | 8 | 0 | 0 | 0 |
| 42 | `TM_CRE_TMPARCCHECKDATA` | TM_CRE_TMPARCCHECKDATA(临时信用检查档案数据) | 17 | 0 | 0 | 0 |
| 43 | `TM_CRE_UPDATETEMP` | TM_CRE_UPDATETEMP(信用更新临时表) | 18 | 0 | 0 | 0 |
| 44 | `TM_CRE_UPDATETRACK` | TM_CRE_UPDATETRACK(更新信用关联表的中间临时表) | 8 | 0 | 0 | 0 |
| 45 | `TM_CRE_WRITETABLE` | TM_CRE_WRITETABLE(信用单据核销记录) | 5 | 0 | 0 | 0 |
| 46 | `TM_GY_SALCOMPAREDETAIL` | TM_GY_SALCOMPAREDETAIL(管易销售对比分析明细报表) | 28 | 0 | 0 | 0 |
| 47 | `TM_GY_SALCOMPARERPT` | TM_GY_SALCOMPARERPT(管易销售对比分析报表) | 23 | 0 | 0 | 0 |
| 48 | `TM_IOS_COSTPRICERESULT` | TM_IOS_COSTPRICERESULT(结算成本价结果集) | 5 | 0 | 0 | 0 |
| 49 | `TM_IOS_CREATEOVERORGBILL` | TM_IOS_CREATEOVERORGBILL | 5 | 0 | 0 | 0 |
| 50 | `TM_IOS_CREATESETTLEBIZDATA` | TM_IOS_CREATESETTLEBIZDATA(创建结算清单时获取单据数据的中间表) | 48 | 0 | 0 | 0 |
| 51 | `TM_IOS_GETPRICEITEM` | TM_IOS_GETPRICEITEM(获取结算价格) | 9 | 0 | 0 | 0 |
| 52 | `TM_IOS_GETSETTLECOSTPRICE` | TM_IOS_GETSETTLECOSTPRICE（获取结算成本价临时表） | 15 | 0 | 0 | 0 |
| 53 | `TM_IOS_IDINDEX` | TM_IOS_IDINDEX(临时记录id和entityindex的表) | 2 | 0 | 0 | 0 |
| 54 | `TM_IOS_IDPRICE` | TM_IOS_IDPRICE(组织间结算记录ID) | 3 | 0 | 0 | 0 |
| 55 | `TM_IOS_MARKPRICE` | TM_IOS_MARKPRICE(组织间结算记录markKey与单价) | 10 | 0 | 0 | 0 |
| 56 | `TM_IOS_MIDSETTLEBAK` | TM_IOS_MIDSETTLEBAK(结算清单中间表临时用) | 11 | 0 | 0 | 0 |
| 57 | `TM_IOS_MIDSETTLEDATA` | TM_IOS_MIDSETTLEDATA(创建结算清单中间表) | 23 | 0 | 0 | 0 |
| 58 | `TM_IOS_RPTSETTLEANALYSE` | TM_IOS_RPTSETTLEANALYSE(结算分析报表用到的临时表) | 70 | 0 | 0 | 0 |
| 59 | `TM_IOS_RPTSETTLEREF` | TM_IOS_RPTSETTLEREF(结算分析报表关联应收应付单据信息) | 10 | 0 | 0 | 0 |
| 60 | `TM_IOS_SETTLEPRICE` | TM_IOS_SETTLEPRICE（结算价格信息表） | 21 | 0 | 0 | 0 |
| 61 | `TM_IOS_SUMTYPEAMOUNT` | TM_IOS_SUMTYPEAMOUNT(汇总类型金额) | 3 | 0 | 0 | 0 |
| 62 | `TM_PUR_CATALOGSAVEVALIDATOR` | TM_PUR_CATALOGSAVEVALIDATOR（采购目录保存校验临时表） | 10 | 0 | 0 | 0 |
| 63 | `TM_PUR_CLEARSUBREQDATA` | TM_PUR_CLEARSUBREQDATA(清空委外订单临时表) | 6 | 0 | 0 | 0 |
| 64 | `TM_PUR_CONVERTRECIEVE` | TM_PUR_CONVERTRECIEVE(收料单更新货主临时表) | 2 | 0 | 0 | 0 |
| 65 | `TM_PUR_FIDFILTER` | TM_PUR_FIDFILTER | 1 | 0 | 0 | 0 |
| 66 | `TM_PUR_GETNOFETPRIDISCUR` | TM_PUR_GETNOFETPRIDISCUR(获得价目表/折扣表与币别不匹配的组合临时表) | 2 | 0 | 0 | 0 |
| 67 | `TM_PUR_GETPURPRICELIST` | TM_PUR_GETPURPRICELIST（获取采购价目表临时表） | 22 | 0 | 0 | 0 |
| 68 | `TM_PUR_IDFILTERPO` | TM_PUR_IDFILTERPO(订单剩余数量过滤临时表) | 1 | 0 | 0 | 0 |
| 69 | `TM_PUR_INQTYREPAIR` | TM_PUR_INQTYREPAIR(采购订单入库数量修复) | 6 | 0 | 0 | 0 |
| 70 | `TM_PUR_PLANBILLDETAIL` | TM_PUR_PLANBILLDETAIL（商贸供需单据明细表） | 29 | 0 | 0 | 0 |
| 71 | `TM_PUR_PLANDATA` | TM_PUR_PLANDATA（商贸需求数据） | 23 | 0 | 0 | 0 |
| 72 | `TM_PUR_PLANMATERIAL` | TM_PUR_PLANMATERIAL（商贸需求物料信息） | 11 | 0 | 0 | 0 |
| 73 | `TM_PUR_PLANREQBYDATE` | TM_PUR_PLANREQBYDATE(商贸需求汇总) | 24 | 0 | 0 | 0 |
| 74 | `TM_PUR_POCHANGE` | TM_PUR_POCHANGE(采购订单变更单临时表) | 10 | 0 | 0 | 0 |
| 75 | `TM_PUR_PRICELISTTABLE` | TM_PUR_PRICELISTTABLE(价目表信息临时表) | 8 | 0 | 0 | 0 |
| 76 | `TM_PUR_UPDATESUB` | TM_PUR_UPDATESUB(采购订单更新委外订单临时表) | 11 | 0 | 0 | 0 |
| 77 | `TM_PUR_VMIMATERIALFILTER` | TM_PUR_VMIMATERIALFILTER | 3 | 0 | 0 | 0 |
| 78 | `TM_PUR_VMIPURORDERPRICE` | TM_PUR_VMIPURORDERPRICE | 4 | 0 | 0 | 0 |
| 79 | `TM_PUR_VMIRPRICE` | TM_PUR_VMIRPRICE | 4 | 0 | 0 | 0 |
| 80 | `TM_SAL_AVBMATCHEDATA` | TM_SAL_AVBMATCHEDATA(可发量查询临时表) | 21 | 0 | 0 | 0 |
| 81 | `TM_SAL_AVBMATCHEINVDATA` | TM_SAL_AVBMATCHEINVDATA(可发量统计匹配的即时库存临时表) | 20 | 0 | 0 | 0 |
| 82 | `TM_SAL_AVBQTYFORSUMMARY` | TM_SAL_AVBQTYFORSUMMARY(可发量查询临时表) | 35 | 0 | 0 | 0 |
| 83 | `TM_SAL_AVBSUMDELIVERY` | TM_SAL_AVBSUMDELIVERY(可发量查询临时表) | 24 | 0 | 0 | 0 |
| 84 | `TM_SAL_AVBSUMINVENTORY` | TM_SAL_AVBSUMINVENTORY(可发量统计即时库存临时表) | 18 | 0 | 0 | 0 |
| 85 | `TM_SAL_AVBSUMOUTSTOCK` | TM_SAL_AVBSUMOUTSTOCK(可发量查询临时表) | 21 | 0 | 0 | 0 |
| 86 | `TM_SAL_AVBSUMSALEORDER` | TM_SAL_AVBSUMSALEORDER(可发量查询临时表) | 24 | 0 | 0 | 0 |
| 87 | `TM_SAL_AWAITQTY` | TM_SAL_AWAITQTY(可发量查询临时表) | 17 | 0 | 0 | 0 |
| 88 | `TM_SAL_AWAITQTYFORSUMMARY` | TM_SAL_AWAITQTYFORSUMMARY(可发量查询临时表) | 16 | 0 | 0 | 0 |
| 89 | `TM_SAL_CONVERTDEFSTOCK` | TM_SAL_CONVERTDEFSTOCK | 2 | 0 | 0 | 0 |
| 90 | `TM_SAL_CusArrRatePOTTMP` | TM_SAL_CusArrRatePOTTMP（客户发货及时率出库为准） | 52 | 0 | 0 | 0 |
| 91 | `TM_SAL_CusArrRateadMP` | TM_SAL_CusArrRateadMP（客户发货及时率） | 52 | 0 | 0 | 0 |
| 92 | `TM_SAL_EXPDETAIL` | TM_SAL_EXPDETAIL | 44 | 0 | 0 | 0 |
| 93 | `TM_SAL_EXPQTY` | TM_SAL_EXPQTY(预计量临时表) | 48 | 0 | 0 | 0 |
| 94 | `TM_SAL_EXPQTYFORCHECK` | TM_SAL_EXPQTYFORCHECK(可发量校验临时表) | 28 | 0 | 0 | 0 |
| 95 | `TM_SAL_EXPQTYFORFLOW` | TM_SAL_EXPQTYFORFLOW(预计量流程数据) | 5 | 0 | 0 | 0 |
| 96 | `TM_SAL_GETNEWOUTORINPRICE` | TM_SAL_GETNEWOUTORINPRICE（获取物料最新出库价/最新入库价集合） | 9 | 0 | 0 | 0 |
| 97 | `TM_SAL_GETNEWOUTORINPRICEF` | TM_SAL_GETNEWOUTORINPRICEF（获取物料最新出库价/最新入库价集合） | 10 | 0 | 0 | 0 |
| 98 | `TM_SAL_GETNEWOUTORINPRICER` | TM_SAL_GETNEWOUTORINPRICER（获取物料最新出库价/最新入库价集合） | 9 | 0 | 0 | 0 |
| 99 | `TM_SAL_GETRELATCODEBYCUST` | TM_SAL_GETRELATCODEBYCUST（根据客户获取物料对应编码） | 2 | 0 | 0 | 0 |
| 100 | `TM_SAL_GETSALDEVNOTICEQRYQTY` | TM_SAL_GETSALDEVNOTICEQRYQTY(获取发货通知单的查询数量) | 7 | 0 | 0 | 0 |
| 101 | `TM_SAL_INVMAPPING` | TM_SAL_INVMAPPING(可发量查询临时表) | 25 | 0 | 0 | 0 |
| 102 | `TM_SAL_MSOLinkData` | TM_SAL_MSOLinkData（销售订单跟踪流程表） | 37 | 0 | 0 | 0 |
| 103 | `TM_SAL_PRICELISTENTRYCHECK` | TM_SAL_PRICELISTENTRYCHECK (价目表检查中间临时表) | 22 | 0 | 0 | 0 |
| 104 | `TM_SAL_SIMULATEPRODUCT` | TM_SAL_SIMULATEPRODUCT(模拟报价用产品表) | 23 | 0 | 0 | 0 |
| 105 | `TM_SAL_SIMULATERAWDETAIL` | TM_SAL_SIMULATERAWDETAIL(模拟报价材料明细) | 70 | 0 | 0 | 0 |
| 106 | `TM_SAL_SOCHANGE` | TM_SAL_SOCHANGE（销售订单变更单） | 10 | 0 | 0 | 0 |
| 107 | `TM_SAL_UPORDERLOCK` | TM_SAL_UPORDERLOCK（更新订单锁库标识） | 4 | 0 | 0 | 0 |
| 108 | `TM_SCM_CONVERTBOMDEFVALUE` | TM_SCM_CONVERTBOMDEFVALUE | 2 | 0 | 0 | 0 |
| 109 | `TM_SRM_WSLOGINFO` | TM_SRM_WSLOGINFO(商联同步日志临时表) | 6 | 0 | 0 | 0 |
| 110 | `TM_STK_ABCGRPFILTER` | TM_STK_ABCGRPFILTER(ABC分组过滤后数据) | 7 | 0 | 0 | 0 |
| 111 | `TM_STK_ABCGRPMATPRICE` | TM_STK_ABCGRPMATPRICE（ABC分组临时表1） | 6 | 0 | 0 | 0 |
| 112 | `TM_STK_ABCGRPRATIO` | TM_STK_ABCGRPRATIO（ABC分组比率临时表1） | 4 | 0 | 0 | 0 |
| 113 | `TM_STK_ABCGRPRATIOTIME` | TM_STK_ABCGRPRATIOTIME（ABC分组时间比率临时表） | 4 | 0 | 0 | 0 |
| 114 | `TM_STK_ABCGRPSUMRATIO` | TM_STK_ABCGRPSUMRATIO（ABC分组合计比率临时表） | 6 | 0 | 0 | 0 |
| 115 | `TM_STK_ABCGRPTMP` | TM_STK_ABCGRPTMP(ABC分组临时ID表) | 2 | 0 | 0 | 0 |
| 116 | `TM_STK_ABCRPTEDITTMP` | TM_STK_ABCRPTEDITTMP（ABC分析批量插入写入并显示在界面的临时表） | 11 | 0 | 0 | 0 |
| 117 | `TM_STK_ABCRPTPROPTMP` | TM_STK_ABCRPTPROPTMP（ABC分析批量插入带比例数据的数据表） | 11 | 0 | 0 | 0 |
| 118 | `TM_STK_ABCRPTTMP` | TM_STK_ABCRPTTMP（ABC分析批量插入数据的数据表） | 9 | 0 | 0 | 0 |
| 119 | `TM_STK_BBCAVBINVQUERY` | TM_STK_BBCAVBINVQUERY(BBC可用量查询临时表) | 5 | 0 | 0 | 0 |
| 120 | `TM_STK_BILLLOTDETAILDATA` | TM_STK_BILLLOTDETAILDATA（单据更新批号主档明细信息临时表） | 32 | 0 | 0 | 0 |
| 121 | `TM_STK_BILLLOTUPDATEIDS` | TM_STK_BILLLOTUPDATEIDS（单据保存更新批号内码临时表） | 1 | 0 | 0 | 0 |
| 122 | `TM_STK_BREAKDROPPEDLOTS` | TM_STK_BREAKDROPPEDLOTS（处理单据未保存批号断号临时表） | 2 | 0 | 0 | 0 |
| 123 | `TM_STK_CODERULERELT` | TM_STK_CODERULERELT（批号/序列号批量获取结果表） | 3 | 0 | 0 | 0 |
| 124 | `TM_STK_CODERULEUSEDRET` | TM_STK_CODERULEUSEDRET(批号/序列号批量获取现正使用表) | 3 | 0 | 0 | 0 |
| 125 | `TM_STK_CON2TRANDIRUNITSMAP` | TM_STK_CON2TRANDIRUNITSMAP(转换到直接调拨往来单位临时表) | 4 | 0 | 0 | 0 |
| 126 | `TM_STK_CON2TRANINUNITSMAP` | TM_STK_CON2TRANINUNITSMAP(转换到调入往来单位临时表) | 4 | 0 | 0 | 0 |
| 127 | `TM_STK_CON2TRANOUTUNITSMAP` | TM_STK_CON2TRANOUTUNITSMAP(转换到调出往来单位临时表) | 4 | 0 | 0 | 0 |
| 128 | `TM_STK_COUNTINPUTSNVAL` | TM_STK_COUNTINPUTSNVAL(盘点作业保存序列号校验临时表) | 27 | 0 | 0 | 0 |
| 129 | `TM_STK_CREATESERIALLOTTMP` | TM_STK_CREATESERIALLOTTMP(生成带批号序列号临时表) | 10 | 0 | 0 | 0 |
| 130 | `TM_STK_CREATESERIALTMP` | TM_STK_CREATESERIALTMP（序列号生成临时表） | 6 | 0 | 0 | 0 |
| 131 | `TM_STK_DATATABLEOPERATE` | TM_STK_DATATABLEOPERATE(库存数据操作临时表) | 6 | 0 | 0 | 0 |
| 132 | `TM_STK_DATEOWNERBALORGINFO` | TM_STK_DATEOWNERBALORGINFO（按截止日期获取货主库存余额组织临时表） | 4 | 0 | 0 | 0 |
| 133 | `TM_STK_DelLotBillFlowIdTemp` | TM_STK_DelLotBillFlowIdTemp(删除批号流转记录Id临时表) | 1 | 0 | 0 | 0 |
| 134 | `TM_STK_EARLYWARNINGSERVICE` | TM_STK_EARLYWARNINGSERVICE（库存预警临时表） | 8 | 0 | 0 | 0 |
| 135 | `TM_STK_GENCYCTABLEMATHIS` | TM_STK_GENCYCTABLEMATHIS（生成周期盘点表历史物料临时表） | 7 | 0 | 0 | 0 |
| 136 | `TM_STK_GENCYCTABLEMBAK` | TM_STK_GENCYCTABLEMBAK(生成周期盘点表备份临时表) | 6 | 0 | 0 | 0 |
| 137 | `TM_STK_GENLOTBYNUMBER1` | TM_STK_GENLOTBYNUMBER1（根据批号文本生成批号主档1） | 10 | 0 | 0 | 0 |
| 138 | `TM_STK_GENLOTBYNUMBER2` | TM_STK_GENLOTBYNUMBER2（根据批号文本生成批号主档2） | 4 | 0 | 0 | 0 |
| 139 | `TM_STK_GETBACKUPDATABG` | TM_STK_GETBACKUPDATABG（盘点作业获取账存后台服务临时表） | 6 | 0 | 0 | 0 |
| 140 | `TM_STK_GETCONSIGNSTOCK` | TM_STK_GETCONSIGNSTOCK(获取寄售仓库临时表) | 3 | 0 | 0 | 0 |
| 141 | `TM_STK_GETINVBACKUPQTY` | TM_STK_GETINVBACKUPQTY(获取账存数临时表) | 4 | 0 | 0 | 0 |
| 142 | `TM_STK_GETINVDATAIDS` | TM_STK_GETINVDATAIDS（根据Id获取库存的ID临时表） | 2 | 0 | 0 | 0 |
| 143 | `TM_STK_GETSUPPLYLOT` | TM_STK_GETSUPPLYLOT（获取批号主档上供应商批号信息） | 3 | 0 | 0 | 0 |
| 144 | `TM_STK_GYAUXVALUE` | TM_STK_GYAUXVALUE(管易同步辅助属性展开) | 2 | 0 | 0 | 0 |
| 145 | `TM_STK_GYInvUpdateSyncResult` | TM_STK_GYInvUpdateSyncResult（库存更新明细同步至管易结果临时表） | 6 | 0 | 0 | 0 |
| 146 | `TM_STK_INVAGERPTBILLSUM` | TM_STK_INVAGERPTBILLSUM（库存账龄分析临时表） | 8 | 0 | 0 | 0 |
| 147 | `TM_STK_INVBAL` | TM_STK_INVBAL(库存余额临时表) | 21 | 0 | 0 | 0 |
| 148 | `TM_STK_INVCHECKMATRANGE` | TM_STK_INVCHECKMATRANGE（即时库存校对物料范围表） | 1 | 0 | 0 | 0 |
| 149 | `TM_STK_INVQUERYSINUPIDS` | TM_STK_INVQUERYSINUPIDS(即时库存单条件查询更新ID临时表) | 1 | 0 | 0 | 0 |
| 150 | `TM_STK_INVQUERYUPIDS` | TM_STK_INVQUERYUPIDS(即时库存查询更新ID临时表) | 1 | 0 | 0 | 0 |
| 151 | `TM_STK_INVSYNCTOGY` | TM_STK_INVSYNCTOGY(管易即时库存同步临时表) | 21 | 0 | 0 | 0 |
| 152 | `TM_STK_INVSYNCTOGYSN` | TM_STK_INVSYNCTOGYSN(管易即时库存同步序列号临时表) | 2 | 0 | 0 | 0 |
| 153 | `TM_STK_InventoryAdjustTable` | TM_STK_InventoryAdjustTable（库存调整临时表） | 29 | 0 | 0 | 0 |
| 154 | `TM_STK_LOCKSTK` | TM_STK_LOCKSTK(保存锁库记录临时表) | 46 | 0 | 0 | 0 |
| 155 | `TM_STK_LOTCODERRULES` | TM_STK_LOTCODERRULES(批号批量获取规则临时表) | 3 | 0 | 0 | 0 |
| 156 | `TM_STK_LOTPICKRESERVEINFO` | TM_STK_LOTPICKRESERVEINFO(批号拣货查询预留需求单信息临时表) | 2 | 0 | 0 | 0 |
| 157 | `TM_STK_ORGMAXFINCLOSEDATE` | TM_STK_ORGMAXFINCLOSEDATE（获取库存组织财务最大关账日期临时表） | 6 | 0 | 0 | 0 |
| 158 | `TM_STK_QMSERIAL` | TM_STK_QMSERIAL（库存状态单保存请检序列号临时表） | 2 | 0 | 0 | 0 |
| 159 | `TM_STK_RPTBILLDATACOMTMP` | TM_STK_RPTBILLDATACOMTMP（报表库存单据数据临时表） | 30 | 0 | 0 | 0 |
| 160 | `TM_STK_RPTCOMMONDETAIL` | TM_STK_RPTCOMMONDETAIL(库存报表明细数据临时表) | 101 | 0 | 0 | 0 |
| 161 | `TM_STK_RPTCOMMONQCP` | TM_STK_RPTCOMMONQCP(库存报表期初单价临时表) | 18 | 0 | 0 | 0 |
| 162 | `TM_STK_RPTCOMMONRPT` | TM_STK_RPTCOMMONRPT(库存报表RPT数据临时表) | 111 | 0 | 0 | 0 |
| 163 | `TM_STK_RPTLIST` | TM_STK_RPTLIST(库存报表分页临时表) | 63 | 0 | 0 | 0 |
| 164 | `TM_STK_SNCODERRULES` | TM_STK_SNCODERRULES(序列号批量获取规则临时表) | 3 | 0 | 0 | 0 |
| 165 | `TM_STK_SNCROSSQUERY` | TM_STK_SNCROSSQUERY(序列号串号查询过滤临时表) | 10 | 0 | 0 | 0 |
| 166 | `TM_STK_SPCOMGETSTOCKS` | TM_STK_SPCOMGETSTOCKS（简单生产获取仓库临时表） | 2 | 0 | 0 | 0 |
| 167 | `TM_STK_SPOVERPICKVALID` | TM_STK_SPOVERPICKVALID(简单领料超发校验) | 7 | 0 | 0 | 0 |
| 168 | `TM_STK_STARTSTOCKTMP` | TM_STK_STARTSTOCKTMP(启用库存管理临时表) | 4 | 0 | 0 | 0 |
| 169 | `TM_STK_STKCLOPREBALDATE` | TM_STK_STKCLOPREBALDATE（库存组织上次结存日期临时表） | 3 | 0 | 0 | 0 |
| 170 | `TM_STK_STKCLOSEBAL` | TM_STK_STKCLOSEBAL(库存关账余额临时表) | 26 | 0 | 0 | 0 |
| 171 | `TM_STK_STKCLOSEDATE` | TM_STK_STKCLOSEDATE(库存关账日期临时表) | 2 | 0 | 0 | 0 |
| 172 | `TM_STK_STKCLOSERET` | TM_STK_STKCLOSERET(库存关账结果临时表) | 2 | 0 | 0 | 0 |
| 173 | `TM_STK_STKINITRET` | TM_STK_STKINITRET(结束初始化临时表) | 2 | 0 | 0 | 0 |
| 174 | `TM_STK_STOCKCHECKINV` | TM_STK_STOCKCHECKINV(即时库存校对库存数据临时表) | 22 | 0 | 0 | 0 |
| 175 | `TM_STK_SUMFJCAMOUNT` | TM_STK_SUMFJCAMOUNT(汇总负结余数量临时表) | 3 | 0 | 0 | 0 |
| 176 | `TM_STK_StkCycleBakInvId` | TM_STK_StkCycleBakInvId(周期盘点表备份即时库存Id) | 3 | 0 | 0 | 0 |
| 177 | `TM_STK_StkSchemaBakInvId` | TM_STK_StkSchemaBakInvId(盘点方案备份即时库存Id表) | 4 | 0 | 0 | 0 |
| 178 | `TM_STK_TANSSTATUSVALIDATE` | TM_STK_TANSSTATUSVALIDATE(分步式调拨单库存状态校验临时表) | 5 | 0 | 0 | 0 |
| 179 | `TM_STK_TANSSTATUSVALIDATE2` | TM_STK_TANSSTATUSVALIDATE2(分步式调拨单库存状态校验临时表)2 | 5 | 0 | 0 | 0 |
| 180 | `TM_STK_TRANSINSNVALI` | TM_STK_TRANSINSNVALI（分布调入序列号校验器调入表） | 3 | 0 | 0 | 0 |
| 181 | `TM_STK_TRANSINSNVALO` | TM_STK_TRANSINSNVALO（分布调入序列号校验器调出表） | 2 | 0 | 0 | 0 |
| 182 | `TM_STK_UNLOCKSTK` | TM_STK_UNLOCKSTK(保存解锁记录临时表) | 43 | 0 | 0 | 0 |
| 183 | `TM_STK_UpdateLotDelIdTmp` | TM_STK_UpdateLotDelIdTmp(更新批号主档待删除数据临时表) | 1 | 0 | 0 | 0 |
| 184 | `TM_STK_UpdateStockFlag` | TM_STK_UpdateStockFlag(库存更新标志临时表) | 2 | 0 | 0 | 0 |
| 185 | `TM_STK_UpdateStockQty` | TM_STK_UpdateStockQty(库存更新数量临时表) | 3 | 0 | 0 | 0 |
| 186 | `TM_STK_UpdateStockToTemp` | TM_STK_UpdateStockToTemp(库存更新服务临时数据表) | 34 | 0 | 0 | 0 |
| 187 | `TM_STK_WarnSafeRptTable` | TM_STK_WarnSafeRptTable(安全库存预警临时表) | 32 | 0 | 0 | 0 |
| 188 | `TM_STK_WarnSafeService` | TM_STK_WarnSafeService(安全库存预警服务) | 8 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `TM_BD_ADJUSTLOTDATAS` — TM_BD_ADJUSTLOTDATAS（批号调整临时表）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLOTID | 批号主档内码 | int | - | ✓ |  |
| 2 | FLOTNO | 目标批号文本 | nvarchar(255) | 255 |  |  |
| 3 | FVALIDTYPE | 调整类型 | varchar(1) | 1 |  |  |

### 2. `TM_BD_CONVERTSERIALIDS` — TM_BD_CONVERTSERIALIDS(序列号归档/还原临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSNNUMBER | 序列号编码 | nvarchar(255) | 255 | ✓ |  |
| 2 | FSNID | 序列号内码 | int | - | ✓ |  |
| 3 | FCANCONVERT | 是否可转换 | char(1) | 1 | ✓ |  |

### 3. `TM_BD_CUSTOMERALLOCATE` — TM_BD_CUSTOMERALLOCATE（客户分配临时表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSalerId | 业务员内码 | int | - |  |  |
| 2 | FUseOrgId | 使用组织内码 | int | - |  |  |
| 3 | FIndex | 索引 | int | - |  |  |
| 4 | FPriceList | 价目表 | int | - |  |  |
| 5 | FDiscList | 折扣表 | int | - |  |  |

### 4. `TM_BD_LOTVALID` — TM_BD_LOTVALID(单据保存批号校验临时表)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFORMID | 单据类别ID | varchar(50) | 50 |  |  |
| 2 | FBILLID | 单据内码 | int | - |  |  |
| 3 | FLOT | 批号文本 | nvarchar(255) | 255 |  |  |
| 4 | FUSEORGID | 使用组织 | int | - |  |  |
| 5 | FAUXORGID | 辅助组织 | int | - |  |  |
| 6 | FMATERIALID | 物料内码 | int | - |  |  |
| 7 | FMATMASTERID | 物料Masterid | int | - |  |  |
| 8 | FBIZTYPE | 业务类型 | char(1) | 1 |  |  |
| 9 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 10 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 11 | FENTITYINDEX | 单据索引 | int | - |  |  |
| 12 | FROWINDEX | 单据体索引 | int | - |  |  |
| 13 | FSUBROWINDEX | 子单据体索引 | int | - |  |  |
| 14 | FISLOT | 是否启用批号 | char(1) | 1 |  |  |
| 15 | FISEXP | 是否启用保质期 | char(1) | 1 |  |  |

### 5. `TM_BD_NEWSNID` — TM_BD_NEWSNID（单据保存序列号ID临时表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 序号 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - |  | PK |

### 6. `TM_BD_NEWSNLANID` — TM_BD_NEWSNLANID（单据保存序列号多语言表ID临时表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 序号 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - |  | PK |

### 7. `TM_BD_NEWSNORGID` — TM_BD_NEWSNORGID（单据保存序列号组织表ID临时表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 序号 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - |  | PK |

### 8. `TM_BD_NEWSNOTHERID` — TM_BD_NEWSNOTHERID（单据保存序列号附加数据表ID临时表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 序号 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - |  | PK |

### 9. `TM_BD_NEWSNTRACEID` — TM_BD_NEWSNTRACEID（单据保存序列号追踪表ID临时表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 序号 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - |  | PK |

### 10. `TM_BD_SERIALOLDTRACE` — TM_BD_SERIALOLDTRACE（单据序列号删除）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLTRACEID | 单据追踪内码 | int | - | ✓ |  |
| 2 | FSERIALID | 序列号内码 | int | - | ✓ |  |
| 3 | FORGID | 组织内码 | int | - | ✓ |  |
| 4 | FISSTEPINORG | 是否分步调入组织 | varchar(1) | 1 |  |  |

### 11. `TM_BD_SNSAVEVALIDATETMP` — TM_BD_SNSAVEVALIDATETMP(序列号保存校验临时表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 唯一内码 | int | - | ✓ |  |
| 2 | FSERIALID | 序列号内码 | int | - | ✓ |  |
| 3 | FID | 序列号序号 | int | - | ✓ | PK |
| 4 | FNUMBER | 序列号编码 | nvarchar(255) | 255 | ✓ |  |
| 5 | FMATERIALID | 物料masterid | int | - | ✓ |  |
| 6 | FORGID | 组织内码 | int | - | ✓ |  |
| 7 | FFLAG | 校验标记 | char(1) | 1 | ✓ |  |

### 12. `TM_BD_SNVALIDATEBL` — TM_BD_SNVALIDATEBL（单据序列号校验单据临时表）

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBESEQUIN | 单据分录统一序号 | int | - | ✓ |  |
| 2 | FBILLID | 单据内码 | int | - | ✓ |  |
| 3 | FENTITYKEY | 实体Key | varchar(100) | 100 | ✓ |  |
| 4 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 5 | FENTRYSEQ | 分录序号 | int | - | ✓ |  |
| 6 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 7 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 | ✓ |  |
| 8 | FOWNERID | 货主 | int | - | ✓ |  |
| 9 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 10 | FKEEPERID | 保管者 | int | - | ✓ |  |
| 11 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 12 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 13 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 14 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 15 | FBOMID | BOM内码 | int | - | ✓ |  |
| 16 | FLOTNO | 批号编码 | nvarchar(255) | 255 | ✓ |  |
| 17 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 18 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 19 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 | ✓ |  |
| 20 | FPROJECTNO | 项目编号 | nvarchar(255) | 255 | ✓ |  |
| 21 | FUSEBLANK | 是否允许为空 | char(1) | 1 | ✓ |  |
| 22 | FCHECKINV | 是否检查库存维度 | char(1) | 1 | ✓ |  |

### 13. `TM_BD_SNVALIDATESN` — TM_BD_SNVALIDATESN（单据序列号校验序列号临时表）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBESEQUIN | 单据分录总体序号 | int | - | ✓ |  |
| 2 | FSERIALID | 序列号内码 | int | - | ✓ |  |
| 3 | FPRETRACEID | 上次追踪内码 | int | - | ✓ |  |
| 4 | FSNNUMBER | 序列号编码 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESSTKORGID | 目标组织 | int | - | ✓ |  |
| 6 | FDESSTATE | 目标状态 | char(1) | 1 | ✓ |  |
| 7 | FMATMASTERID | 物料唯一码 | int | - | ✓ |  |

### 14. `TM_BD_UPSERIALMASTER` — TM_BD_UPSERIALMASTER（序列号主档更新临时表）

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSERIALNUMBER | 序列号编码 | nvarchar(255) | 255 | ✓ |  |
| 2 | FBILLNO | 单据编号 | nvarchar(100) | 100 | ✓ |  |
| 3 | FBILLDATE | 单据日期 | datetime | - |  |  |
| 4 | FTRACKDIRECT | 库存方向 | char(1) | 1 | ✓ |  |
| 5 | FPARENTSEQ | 父分录序号 | int | - | ✓ |  |
| 6 | FPARENTID | 父分录内码 | int | - | ✓ |  |
| 7 | FSRCORGID | 来源组织 | int | - | ✓ |  |
| 8 | FSTKORGID | 库存组织 | int | - | ✓ |  |
| 9 | FMATERIALID | 物料 | int | - | ✓ |  |
| 10 | FSERIALID | 序列号内码 | int | - | ✓ |  |
| 11 | FORGENTRYID | 原有序列号组织表分录内码 | int | - | ✓ |  |
| 12 | FBILLTRACEID | 序列号追踪表内码 | int | - | ✓ |  |
| 13 | FSTATUS | 目标状态 | char(1) | 1 | ✓ |  |
| 14 | FUPSTOCKFLAGKEY | 单据库存更新标志字段标志 | varchar(36) | 36 | ✓ |  |
| 15 | FPREINVID | 上一步即时库存内码 | varchar(36) | 36 | ✓ |  |
| 16 | FINVID | 即时库存内码 | varchar(36) | 36 | ✓ |  |
| 17 | FSUPPLYID | 供应商 | int | - | ✓ |  |
| 18 | FCUSTID | 客户 | int | - | ✓ |  |
| 19 | FPRODUCEDEPTID | 生产车间 | int | - | ✓ |  |
| 20 | FPRODUCEDATE | 入库/生产日期 | datetime | - |  |  |
| 21 | FINPUTDATE | 入库日期 | datetime | - |  |  |
| 22 | FUNISEQ | 序号 | int | - |  |  |
| 23 | FISNEWSERIAL | 是否新的序列号 | CHAR(1) | 1 | ✓ |  |

### 15. `TM_BD_UPSERIALORG` — TM_BD_UPSERIALORG(单据序列号保存新组织临时表) 已作废

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - |  | PK |
| 2 | FSERIALID | 序列号内码 | int | - |  |  |
| 3 | FORGID | 组织内码 | int | - |  |  |
| 4 | FSTOCKSTATUS | 在库状态 | char(1) | 1 | ✓ |  |

### 16. `TM_CRE_ARCCHECKDATA` — TM_CRE_ARCCHECKDATA(信用检查档案数据)

- 字段 **52** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FARCHIVEENTRYID | 档案明细id | int | - | ✓ |  |
| 2 | FCHECKRULEID | 检查规则id | int | - |  |  |
| 3 | FORGID | 组织id | int | - |  |  |
| 4 | FCTRLSCOPE | 控制范围 | varchar(20) | 20 |  |  |
| 5 | FOBJECTTYPE | 对象类型 | varchar(36) | 36 |  |  |
| 6 | FOBJECTID | 对象ID | int | - |  |  |
| 7 | FCREDITSTATUS | 信用状态 | varchar(20) | 20 |  |  |
| 8 | FCURRENCYID | 币别 | int | - |  |  |
| 9 | FEFFECTIVEDATE | 生效日期 | datetime | - |  |  |
| 10 | FCHECKPERIOD | 检查周期 | int | - |  |  |
| 11 | FUPDATEDATE | 更新日期 | datetime | - |  |  |
| 12 | FBILLFORMID | 单据对象 | varchar(36) | 36 |  |  |
| 13 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 14 | FCHECKPOINT | 检查时点 | varchar(20) | 20 |  |  |
| 15 | FCHECKCREDITAMOUNT | 是否检查信用额度 | char(1) | 1 |  |  |
| 16 | FUPDATECREDITAMOUNT | 是否更新信用额度 | char(1) | 1 |  |  |
| 17 | FCREDITAMOUNT | 信用额度 | decimal(23,10) | 23 |  |  |
| 18 | FCHECKCREDITRATE | 检查信用比率 | char(1) | 1 |  |  |
| 19 | FCREDITRATE | 信用比率 | decimal(23,10) | 23 |  |  |
| 20 | FCHECKLIMITAMOUNT | 检查单笔限额 | char(1) | 1 |  |  |
| 21 | FLIMITAMOUNT | 单笔限额 | decimal(23,10) | 23 |  |  |
| 22 | FCHECKOVERDAYS | 检查逾期天数 | char(1) | 1 |  |  |
| 23 | FOVERDAYS | 逾期天数 | int | - |  |  |
| 24 | FCHECKOVERAMOUNT | 检查逾期额度 | char(1) | 1 |  |  |
| 25 | FOVERAMOUNT | 逾期额度 | DECIMAL(23,10) | 23 |  |  |
| 26 | FCHECKOVERRATE | 检查逾期比率 | char(1) | 1 |  |  |
| 27 | FOVERARRATE | 逾期比率 | DECIMAL(23,10) | 23 |  |  |
| 28 | FCONTROLLEVEL | 控制强度 | varchar(20) | 20 |  |  |
| 29 | FJUDGETERM | 判断条件 | varchar(20) | 20 |  |  |
| 30 | FADJUSTFACTOR | 调整因子 | DECIMAL(23,10) | 23 |  |  |
| 31 | FOCCUPYCREDIT | 占用额度 | DECIMAL(23,10) | 23 |  |  |
| 32 | FOCCUPYOVERDAYS | 占用逾期天数 | int | - |  |  |
| 33 | FOCCUPYOVERCREDIT | 占用逾期额度 | DECIMAL(23,10) | 23 |  |  |
| 34 | FARAMOUNT | 应收金额 | DECIMAL(23,10) | 23 |  |  |
| 35 | FRFAMOUNT | 已退金额 | DECIMAL(23,10) | 23 |  |  |
| 36 | FRBAMOUNT | 已收金额 | DECIMAL(23,10) | 23 |  |  |
| 37 | FBILLAMOUNT | 单据金额 | DECIMAL(23,10) | 23 |  |  |
| 38 | FEXCHANGERATE | 汇率 | DECIMAL(23,10) | 23 |  |  |
| 39 | FID | ID | int | - |  | PK |
| 40 | FORGNAME | 组织名称 | nvarchar(100) | 100 |  |  |
| 41 | FOBJECTNUMBER | 对象代码 | nvarchar(80) | 80 |  |  |
| 42 | FOBJECTNAME | 对象名称 | nvarchar(100) | 100 |  |  |
| 43 | FCREDITGRADE | 信用等级 | int | - |  |  |
| 44 | FCREDITGRADENAME | 信用等级名称 | nvarchar(100) | 100 |  |  |
| 45 | FCHECKRULENAME | 检查规则名称 | nvarchar(100) | 100 |  |  |
| 46 | FCURRENCYNAME | 币别名称 | nvarchar(50) | 50 |  |  |
| 47 | FAMOUNTDIGITS | 金额精度 | int | - |  |  |
| 48 | FDEPTID | 授信部门 | int | - |  |  |
| 49 | FDEPTNAME | 授信部门名称 | nvarchar(100) | 100 |  |  |
| 50 | FISCHECKDATE | 有效期控制 | char(1) | 1 |  |  |
| 51 | FCUSTOMERID | 客户ID | int | - |  |  |
| 52 | FCUSTOMERNAME | 客户名称 | nvarchar(100) | 100 |  |  |

### 17. `TM_CRE_ARCDIMENSION` — TM_CRE_ARCDIMENSION(信用检查的维度)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FARCHIVEENTRYID | 档案id | int | - | ✓ |  |
| 3 | FORGID | 组织ID | int | - | ✓ |  |
| 4 | FDEPTID | 部门ID | int | - | ✓ |  |
| 5 | FCTRLSCOPE | 范围 | varchar(20) | 20 | ✓ |  |
| 6 | FOBJECTTYPE | 对象类型 | varchar(36) | 36 | ✓ |  |
| 7 | FOBJECTID | 信用对象 | int | - | ✓ |  |
| 8 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 9 | FCUSTOMERID | 客户ID | int | - | ✓ |  |

### 18. `TM_CRE_ARCHIVEDATA` — TM_CRE_ARCHIVEDATA(信用档案临时表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLFORMID | 业务对象ID | varchar(36) | 36 |  |  |
| 2 | FCTRLSCOPE | 信用控制范围 | varchar(36) | 36 |  |  |
| 3 | FARCHIVEENTRYID | 信用档案ID | int | - |  |  |
| 4 | FORGID | 组织ID | int | - |  |  |
| 5 | FOBJECTTYPE | 对象类型 | varchar(36) | 36 |  |  |
| 6 | FOBJECTID | 信用对象 | int | - |  |  |
| 7 | FCREDITSTATUS | 信用状态 | varchar(20) | 20 |  |  |
| 8 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 9 | FCHECKPOINT | 检查点 | varchar(20) | 20 |  |  |
| 10 | FDEPTID | 授信部门 | int | - |  |  |
| 11 | FCUSTOMERID | 客户ID | int | - |  |  |

### 19. `TM_CRE_ARDATA` — TM_CRE_ARDATA(信用应收数据)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCTRLSCOPE | 控制范围 | varchar(20) | 20 |  |  |
| 2 | FORGID | 组织 | int | - |  |  |
| 3 | FOBJECTTYPE | 对象类型 | varchar(36) | 36 |  |  |
| 4 | FOBJECTID | 对象ID | int | - |  |  |
| 5 | FCURRENCYID | 币别 | int | - |  |  |
| 6 | FDESTCURRENCYID | 目标币别 | int | - |  |  |
| 7 | FAMOUNTFOR | 金额 | decimal(23,10) | 23 |  |  |
| 8 | FDESTAMOUNTFOR | 换算后的金额 | decimal(23,10) | 23 |  |  |
| 9 | FMAXOVERDAYS | 最大逾期天数 | int | - |  |  |
| 10 | FDEPTID | 授信部门 | int | - |  |  |
| 11 | FARCHIVEENTRYID | 信用档案id | int | - |  |  |

### 20. `TM_CRE_CHECKENTRY` — TM_CRE_CHECKENTRY(信用档案检查用)

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | ID | int | - |  |  |
| 2 | FEntryId | 分录ID | int | - |  |  |
| 3 | FNumber | 编码 | varchar(80) | 80 |  |  |
| 4 | FRowIndex | 索引 | int | - |  |  |
| 5 | FDataEntityIndex | 实体索引 | int | - |  |  |
| 6 | FCtrlScope | 控制范围 | varchar(20) | 20 |  |  |
| 7 | FOrgId | 组织ID | int | - |  |  |
| 8 | FCustomerId | 客户ID | int | - |  |  |
| 9 | FDeptId | 部门ID | int | - |  |  |
| 10 | FObjectType | 对象类型 | varchar(36) | 36 |  |  |
| 11 | FObjectId | 对象ID | int | - |  |  |
| 12 | FEffectiveDate | 生效日期 | datetime | - |  |  |
| 13 | FInvalidDate | 失效日期 | datetime | - |  |  |
| 14 | FIsCheckDate | 有效期控制 | char(1) | 1 |  |  |
| 15 | FSrcId | 源单id | int | - |  |  |
| 16 | FSrcEntryId | 源单分录id | int | - |  |  |
| 17 | FCreditAmount | 信用额度 | decimal(23,10) | 23 |  |  |
| 18 | FOverDays | 逾期天数 | int | - |  |  |
| 19 | FLimitAmount | 单笔限额 | decimal(23,10) | 23 |  |  |
| 20 | FOverAmount | 逾期额度 | decimal(23,10) | 23 |  |  |

### 21. `TM_CRE_CREBALANCE` — TM_CRE_CREBALANCE(信用余额表-经过币别换算)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 组织 | int | - |  |  |
| 2 | FOBJECTTYPE | 信用对象类型 | varchar(36) | 36 |  |  |
| 3 | FOBJECTID | 信用对象 | int | - |  |  |
| 4 | FCURRENCYID | 币别 | int | - |  |  |
| 5 | FCREDITAMOUNT | 信用占用额度 | decimal(23,10) | 23 |  |  |
| 6 | FARCHIVEENTRYID | 信用档案id | int | - |  |  |
| 7 | FCTRLSCOPE | 信用控制范围 | varchar(20) | 20 |  |  |
| 8 | FDEPTID | 授信部门 | int | - |  |  |
| 9 | FCUSTOMERID | 客户ID | int | - |  |  |

### 22. `TM_CRE_CRECLEANSUMTB` — TM_CRE_CRECLEANSUMTB(信用额度占用预清理汇总表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FARCHIVEENTRYID | 信用档案分录id | int | - |  |  |
| 2 | FORGID | 组织 | int | - |  |  |
| 3 | FDEPTID | 部门 | int | - |  |  |
| 4 | FOBJECTTYPE | 对象类别 | varchar(36) | 36 |  |  |
| 5 | FOBJECTID | 对象ID | int | - |  |  |
| 6 | FCREDITSTATUS | 信用状态 | varchar(20) | 20 |  |  |
| 7 | FCHECKRULEID | 检查规则 | int | - |  |  |
| 8 | FCURRENCYID | 币别 | int | - |  |  |
| 9 | FCREDITAMOUNT | 额度 | decimal(23,10) | 23 |  |  |
| 10 | FCUSTOMERID | 客户ID | int | - |  |  |

### 23. `TM_CRE_CRECLEANTB` — TM_CRE_CRECLEANTB(信用额度占用预清理中间结果表)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FARCHIVEENTRYID | 信用档案分录ID | int | - |  |  |
| 2 | FORGID | 组织 | int | - |  |  |
| 3 | FDEPTID | 部门 | int | - |  |  |
| 4 | FOBJECTTYPE | 对象类别 | varchar(36) | 36 |  |  |
| 5 | FOBJECTID | 对象ID | int | - |  |  |
| 6 | FCREDITSTATUS | 信用状态 | varchar(20) | 20 |  |  |
| 7 | FCHECKRULEID | 检查规则ID | int | - |  |  |
| 8 | FCURRENCYID | 币别 | int | - |  |  |
| 9 | FCREDITAMOUNT | 信用额度 | decimal(23,10) | 23 |  |  |
| 10 | FBFCROCUPPYCREAMOUNT | 清理前信用占用额度 | decimal(23,10) | 23 |  |  |
| 11 | FBFCRBALANCECREAMOUNT | 清理前信用余额 | decimal(23,10) | 23 |  |  |
| 12 | FAFCROCUPPYCREAMOUNT | 清理后信用占用额度 | decimal(23,10) | 23 |  |  |
| 13 | FAFCRBALANCECREAMOUNT | 清理后信用余额 | decimal(23,10) | 23 |  |  |
| 14 | FEFFECTIVEDATE | 生效日期 | datetime | - |  |  |
| 15 | FROWINVALIDDATE | 失效日期 | datetime | - |  |  |
| 16 | FCUSTOMERID | 客户ID | int | - |  |  |

### 24. `TM_CRE_CREDITBILLDATA` — TM_CRE_CREDITBILLDATA(信用业务单据集)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 组织ID | int | - |  |  |
| 2 | FBILLID | 单据ID | int | - |  |  |
| 3 | FENTRYID | 单据分录ID | int | - |  | PK |
| 4 | FARCHIVEENTRYID | 信用档案ID | int | - |  |  |
| 5 | FCURRENCYID | 币别 | int | - |  |  |
| 6 | FBASEUNITQTY | 基本单位数量 | decimal(23,10) | 23 |  |  |
| 7 | FBILLCREDITAMOUNT | 信用额度 | decimal(23,10) | 23 |  |  |
| 8 | FSRCCREDITAMOUNT | 源单信用额度 | decimal(23,10) | 23 |  |  |
| 9 | FORIENT | 方向 | char(1) | 1 |  |  |

### 25. `TM_CRE_CREDITDETAIL` — TM_CRE_CREDITDETAIL(临时信用额度占用表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 组织 | int | - |  |  |
| 2 | FARCHIVEENTRYID | 信用档案分录ID | int | - |  |  |
| 3 | FCTRLSCOPE | 信用控制范围 | varchar(36) | 36 |  |  |
| 4 | FENTRYID | 分录ID | int | - |  | PK |
| 5 | FOBJECTTYPE | 信用对象类型 | varchar(36) | 36 |  |  |
| 6 | FOBJECTID | 信用对象 | int | - |  |  |
| 7 | FCURRENCYID | 币别 | int | - |  |  |
| 8 | FCREDITAMOUNT | 信用额度 | decimal(23,10) | 23 |  |  |
| 9 | FDEPTID | 授信部门 | int | - |  |  |
| 10 | FROWID | GUID | varchar(36) | 36 |  |  |
| 11 | FDATETIME | 日期 | datetime | - |  |  |
| 12 | FTYPE | 更新类型 | varchar(20) | 20 |  |  |
| 13 | FFORMID | 单据类型 | varchar(36) | 36 |  |  |
| 14 | FBILLID | 单据ID | int | - |  |  |
| 15 | FCUSTOMERID | 客户ID | int | - |  |  |
| 16 | FDETAILID | DETAILID | varchar(36) | 36 |  |  |
| 17 | FRECALID | RECALID | varchar(36) | 36 |  |  |

### 26. `TM_CRE_EXCEPTIONINFO` — TM_CRE_EXCEPTIONINFO(信用异常信息)

- 字段 **26** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLNO | 单据编号 | nvarchar(30) | 30 |  |  |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 3 | FCTRLSCOPEJUDGETERM | 控制范围 | varchar(20) | 20 |  |  |
| 4 | FCTRLSCOPEEXCESSIVE | 控制范围1 | varchar(20) | 20 |  |  |
| 5 | FORGID | 组织 | int | - |  |  |
| 6 | FOBJECTTYPEJUDGETERM | 对象控制 | varchar(20) | 20 |  |  |
| 7 | FOBJECTTYPEEXCESSIVE | 对象控制1 | varchar(20) | 20 |  |  |
| 8 | FOBJECTTYPE | 对象类型 | varchar(36) | 36 |  |  |
| 9 | FOBJECTID | 对象ID | int | - |  |  |
| 10 | FCURRENCYID | 币别 | int | - |  |  |
| 11 | FISEXCESSCREDITAMOUNT | 是否超额 | char(1) | 1 |  |  |
| 12 | FISEXCESSCREDITRATE | 是否超比率 | char(1) | 1 |  |  |
| 13 | FISEXCESSLIMITAMOUNT | 是否超单限 | char(1) | 1 |  |  |
| 14 | FISEXCESSOVERDAYS | 是否超天数 | char(1) | 1 |  |  |
| 15 | FISEXCESSOVERAMOUNT | 是否超逾期额度 | char(1) | 1 |  |  |
| 16 | FISEXCESSOVERARRATE | 是否超逾期比率 | char(1) | 1 |  |  |
| 17 | FCONTROLLEVEL | 控制级 | varchar(20) | 20 |  |  |
| 18 | FITEMJUDGETERM | 项目控制 | varchar(20) | 20 |  |  |
| 19 | FITEMEXCESSIVE | 项目超额 | varchar(20) | 20 |  |  |
| 20 | FOCCUPYCREDITAMOUNT | 占用额度 | decimal(23,10) | 23 |  |  |
| 21 | FOVERDAYS | 逾期天数 | int | - |  |  |
| 22 | FOVERAMOUNT | 逾期金额 | decimal(23,10) | 23 |  |  |
| 23 | FTOTALARAMOUNT | 总金额 | decimal(23,10) | 23 |  |  |
| 24 | FBILLAMOUNT | 单据金额 | decimal(23,10) | 23 |  |  |
| 25 | FDEPTID | 授信部门 | int | - |  |  |
| 26 | FCUSTOMERID | 客户ID | int | - |  |  |

### 27. `TM_CRE_MIDCREDITBILLDATA` — TM_CRE_MIDCREDITBILLDATA(信用业务单据集中间结果)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 组织ID | int | - | ✓ |  |
| 2 | FBILLID | 单据ID | int | - | ✓ |  |
| 3 | FENTRYID | 单据分录ID | int | - | ✓ | PK |
| 4 | FARCHIVEENTRYID | 信用档案ID | int | - | ✓ |  |
| 5 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 6 | FBASEUNITQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FBILLCREDITAMOUNT | 信用额度 | decimal(23,10) | 23 | ✓ |  |
| 8 | FSRCCREDITAMOUNT | 源单信用额度 | decimal(23,10) | 23 | ✓ |  |
| 9 | FORIENT | 方向 | char(1) | 1 | ✓ |  |
| 10 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 11 | FARCBILLTYPEID | 档案单据类型 | varchar(36) | 36 | ✓ |  |
| 12 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 13 | FCHECKPOINT | 检查时点 | char(1) | 1 | ✓ |  |
| 14 | FARCDEPTID | 档案部门 | int | - | ✓ |  |
| 15 | FBILLDEPTID | 单据部门 | int | - | ✓ |  |
| 16 | FBILLORGPARENTID | 单据上级组织 | int | - | ✓ |  |
| 17 | FBILLORGID | 单据组织 | int | - | ✓ |  |

### 28. `TM_CRE_REBUILDCREDIT` — TM_CRE_REBUILDCREDIT(信用更新临时表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FARCHIVEENTRYID | 档案分录ID | int | - |  |  |
| 2 | FENTRYID | 分录ID | int | - |  | PK |
| 3 | FBASEUNITQTY | 基本单位数量 | decimal(23,10) | 23 |  |  |
| 4 | FOLDAMOUNT | 原金额 | decimal(23,10) | 23 |  |  |
| 5 | FNEWAMOUNT | 新金额 | decimal(23,10) | 23 |  |  |
| 6 | FDIFFAMOUNT | 差异金额 | decimal(23,10) | 23 |  |  |
| 7 | FUPDATEFIELD | 更新字段 | varchar(36) | 36 |  |  |
| 8 | FFORMID | 对象ID | varchar(36) | 36 |  |  |

### 29. `TM_CRE_RECALRESULT` — TM_CRE_RECALRESULT(信用重算结果)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCTRLSCOPE | 控制范围 | varchar(20) | 20 |  |  |
| 2 | FORGID | 组织 | int | - |  |  |
| 3 | FOBJECTTYPE | 对象类型 | varchar(36) | 36 |  |  |
| 4 | FOBJECTID | 信用对象 | int | - |  |  |
| 5 | FCURRENCYID | 币别 | int | - |  |  |
| 6 | FCREDITAMOUNT | 信用额度 | decimal(23,10) | 23 |  |  |
| 7 | FCREDITRATE | 信用比率 | decimal(23,10) | 23 |  |  |
| 8 | FUSECREDITAMOUNT | 使用额度 | decimal(23,10) | 23 |  |  |
| 9 | FCREDITBALANCE | 信用余额 | decimal(23,10) | 23 |  |  |
| 10 | FCREDITSTATUS | 信用状态 | varchar(20) | 20 |  |  |
| 11 | FCHECKRULEID | 信用检查规则 | int | - |  |  |
| 12 | FCHECKPERIOD | 信用周期 | int | - |  |  |
| 13 | FEFFECTIVEDATE | 有效日期 | datetime | - |  |  |
| 14 | FDEPTID | 授信部门 | int | - |  |  |
| 15 | FARCHIVEENTRYID | 档案分录ID | int | - |  |  |
| 16 | FCUSTOMERID | 客户ID | int | - |  |  |

### 30. `TM_CRE_RELATION` — TM_CRE_RELATION(信用关联关系)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBillId | 单据ID | int | - |  |  |
| 2 | FEntryId | 单据分录ID | int | - |  |  |
| 3 | FBillFormId | 单据业务对象ID | varchar(36) | 36 |  |  |
| 4 | FSrcBillId | 源单单据ID | int | - |  |  |
| 5 | FSrcEntryId | 源单分录ID | int | - |  |  |
| 6 | FSrcFormId | 源单业务对象ID | varchar(36) | 36 |  |  |
| 7 | FPrice | 单价 | decimal(23,10) | 23 |  |  |
| 8 | FBaseUnitQty | 基本单位数量 | decimal(23,10) | 23 |  |  |
| 9 | FSrcBaseUnitQty | 源单基本单位数量 | decimal(23,10) | 23 |  |  |
| 10 | FAllocBaseUnitQty | 分配的基本单位数量 | decimal(23,10) | 23 |  |  |
| 11 | FSumBaseUnitQty | 汇总的基本单位数量 | decimal(23,10) | 23 |  |  |
| 12 | FFlag | 标志位 | char(1) | 1 |  |  |

### 31. `TM_CRE_RESULTDETAIL` — TM_CRE_RESULTDETAIL(信用重算信息反馈表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLFORMID | 业务对象ID | varchar(36) | 36 |  |  |
| 2 | FOPERTYPE | 操作类型 | char(1) | 1 |  |  |
| 3 | FDEALCOUNT | 处理数量 | int | - |  |  |
| 4 | FSUCCESSCOUNT | 成功数量 | int | - |  |  |
| 5 | FNOTE | 备注 | nvarchar(255) | 255 |  |  |

### 32. `TM_CRE_RPTCREDITINFO` — TM_CRE_RPTCREDITINFO(信用状况报表)

- 字段 **35** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 组织 | int | - |  |  |
| 2 | FORGNAME | 组织名称 | nvarchar(100) | 100 |  |  |
| 3 | FCREDITOBJECTCODE | 信用对象编码 | nvarchar(80) | 80 |  |  |
| 4 | FCREDITOBJECT | 信用对象名称 | nvarchar(100) | 100 |  |  |
| 5 | FEFFECTIVEDATE | 有效日期 | datetime | - |  |  |
| 6 | FCREDITGRADE | 信用等级 | int | - |  |  |
| 7 | FCREDITGRADENAME | 信用等级名称 | nvarchar(100) | 100 |  |  |
| 8 | FCREDITCHECKID | 信用检查规则 | int | - |  |  |
| 9 | FCHECKRULENAME | 信用检查规则名称 | nvarchar(100) | 100 |  |  |
| 10 | FCURRENCYID | 币别 | int | - |  |  |
| 11 | FCURRENCYNAME | 币别名称 | nvarchar(100) | 100 |  |  |
| 12 | FCREDITAMOUNT | 信用额度 | decimal(23,10) | 23 |  |  |
| 13 | FUSECREDITAMOUNT | 已使用额度 | decimal(23,10) | 23 |  |  |
| 14 | FLIMITBALANCE | 额度余额 | decimal(23,10) | 23 |  |  |
| 15 | FCREDITRATE | 信用比率 | decimal(23,10) | 23 |  |  |
| 16 | FCREDITPROPORTIONLIMIT | 信用比率额度 | decimal(23,10) | 23 |  |  |
| 17 | FLIMITAMOUNT | 单笔限额 | decimal(23,10) | 23 |  |  |
| 18 | FOVERDAYS | 逾期天数 | int | - |  |  |
| 19 | FACTUALOVERDUEDAYS | 实际逾期天数 | int | - |  |  |
| 20 | FOVERAMOUNT | 逾期额度 | decimal(23,10) | 23 |  |  |
| 21 | FACTUALOVERDUEAMOUNT | 实际逾期额度 | decimal(23,10) | 23 |  |  |
| 22 | FOVERARRATE | 逾期比率 | decimal(23,10) | 23 |  |  |
| 23 | FACTUALOVERDUERATIO | 实际逾期比率 | decimal(23,10) | 23 |  |  |
| 24 | FISEXCEEDS | 信用标示 | nvarchar(50) | 50 |  |  |
| 25 | FAMOUNTDIGITS | 金额精度 | int | - |  |  |
| 26 | FIDENTITYID | 排序 | int | - |  |  |
| 27 | FDEPTID | 授信部门 | int | - |  |  |
| 28 | FDEPTNAME | 授信部门名称 | nvarchar(100) | 100 |  |  |
| 29 | FOBJECTTYPE | 对象类型 | nvarchar(100) | 100 |  |  |
| 30 | FTMPCREDITAMOUNT | 临时信用额度 | decimal(23,10) | 23 |  |  |
| 31 | FTMPLIMITAMOUNT | 临时单笔限额 | decimal(23,10) | 23 |  |  |
| 32 | FTMPOVERDAYS | 临时逾期天数 | int | - |  |  |
| 33 | FTMPOVERAMOUNT | 临时逾期额度 | decimal(23,10) | 23 |  |  |
| 34 | FCUSTOMERID | 客户ID | int | - |  |  |
| 35 | FCUSTOMERNAME | 客户名称 | nvarchar(100) | 100 |  |  |

### 33. `TM_CRE_RPTCREDITOCCUPYINFO` — TM_CRE_RPTCREDITOCCUPYINFO(信用额度占用明细报表)

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLTYPEID | 单据类型 | VARCHAR(36) | 36 |  |  |
| 2 | FBILLTYPENAME | 单据名称 | NVARCHAR(100) | 100 |  |  |
| 3 | FENTRYID | 单据明细编号 | INT | - |  | PK |
| 4 | FBILLNO | 单据编号 | NVARCHAR(100) | 100 |  |  |
| 5 | FSRCBILLTYPEID | 源单类型 | VARCHAR(36) | 36 |  |  |
| 6 | FSRCBILLNAME | 源单名称 | NVARCHAR(100) | 100 |  |  |
| 7 | FSRCBILLNO | 源单编号 | NVARCHAR(1600) | 1600 |  |  |
| 8 | FSRCCREDITAMOUNT | 占用源单额度 | DECIMAL(23, 10) | 23 |  |  |
| 9 | FBILLCREDITAMOUNT | 本单额度 | DECIMAL(23, 10) | 23 |  |  |
| 10 | FCREDITNETINCAMOUNT | 本单净增加额度 | DECIMAL(23, 10) | 23 |  |  |
| 11 | FPAYCREDITAMOUNT | 收款扣减额度 | DECIMAL(23, 10) | 23 |  |  |
| 12 | FCLOSECREDITAMOUNT | 手工关闭或终止释放额度 | DECIMAL(23, 10) | 23 |  |  |
| 13 | FUSECREDITAMOUNT | 信用占用额度 | DECIMAL(23, 10) | 23 |  |  |
| 14 | FOVERDAYS | 逾期天数 | INT | - |  |  |
| 15 | FOVERAMOUNT | 逾期额度 | DECIMAL(23, 10) | 23 |  |  |
| 16 | FDATE | 单据日期 | DATETIME | - |  |  |
| 17 | FCREATEDATE | 单据创建日期 | datetime | - |  |  |
| 18 | FAMOUNTDIGITS | 精度字段 | INT | - |  |  |
| 19 | FCURRENCYID | 币别 | INT | - |  |  |
| 20 | FMACTHCREDITAMOUNT | 核销金额 | DECIMAL(23, 10) | 23 |  |  |
| 21 | FCUSTNUMBER | 客户编码 | NVARCHAR(100) | 100 |  |  |
| 22 | FCUSTNAME | 客户名称 | NVARCHAR(200) | 200 |  |  |
| 23 | FID | 单据ID | INT | - |  | PK |

### 34. `TM_CRE_RPTCREDITPERMITINFO` — TM_CRE_RPTCREDITPERMITINFO(信用特批状况报表)

- 字段 **25** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 特批人 | int | - |  |  |
| 2 | FUSERNAME | 特批人名称 | nvarchar(100) | 100 |  |  |
| 3 | FORGID | 组织 | int | - |  |  |
| 4 | FORGNAME | 组织名称 | nvarchar(100) | 100 |  |  |
| 5 | FSTARTYEAR | 授信年度 | int | - |  |  |
| 6 | FSTARTPERIOD | 授信期间 | int | - |  |  |
| 7 | FCURRENCYID | 币别 | int | - |  |  |
| 8 | FCURRENCYNAME | 币别名称 | nvarchar(50) | 50 |  |  |
| 9 | FPERMITAMOUNT | 特批总额额度 | decimal(23,10) | 23 |  |  |
| 10 | FPERMITOVERDAYS | 特批逾期天数 | int | - |  |  |
| 11 | FPERMITDUEAMOUNT | 特批逾期额度 | decimal(23,10) | 23 |  |  |
| 12 | FOBJECTNAME | 信用对象名称 | nvarchar(100) | 100 |  |  |
| 13 | FBILLDATE | 单据日期 | datetime | - |  |  |
| 14 | FBILLFORMID | 单据类型 | nvarchar(36) | 36 |  |  |
| 15 | FBILLNO | 单据编号 | nvarchar(100) | 100 |  |  |
| 16 | FBILLNAME | 单据名称 | nvarchar(100) | 100 |  |  |
| 17 | FOVERCREDITAMOUNT | 信用超标金额 | decimal(23,10) | 23 |  |  |
| 18 | FAPPROVEAMOUNT | 特批金额 | decimal(23,10) | 23 |  |  |
| 19 | FSPAREAMOUNT | 特批剩余额度 | decimal(23,10) | 23 |  |  |
| 20 | FOVERDAYS | 超标逾期天数 | int | - |  |  |
| 21 | FOVERDUECREDITAMOUNT | 超标逾期额度 | decimal(23,10) | 23 |  |  |
| 22 | FSPAREDUEAMOUNT | 特批剩余逾期额度 | decimal(23,10) | 23 |  |  |
| 23 | FAMOUNTDIGITS | 金额精度 | int | - |  |  |
| 24 | FIDENTITYID | 排序 | int | - |  |  |
| 25 | FISPERMITAPPROVE | 特批是否通过 | nvarchar(50) | 50 |  |  |

### 35. `TM_CRE_RPTCREOCCINFOTMP` — TM_CRE_RPTCREOCCINFOTMP(信用额度占用明细过滤)

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - |  | PK |
| 2 | FBILLTYPEID | 单据类型ID | varchar(36) | 36 |  |  |
| 3 | FBILLTYPENAME | 单据名称 | NVARCHAR(100) | 100 |  |  |
| 4 | FENTRYID | 单据明细编号 | int | - |  | PK |
| 5 | FBILLNO | 单据编号 | NVARCHAR(100) | 100 |  |  |
| 6 | FSRCBILLTYPEID | 源单类型 | VARCHAR(36) | 36 |  |  |
| 7 | FSRCBILLNAME | 源单名称 | NVARCHAR(100) | 100 |  |  |
| 8 | FSRCBILLNO | 源单编号 | NVARCHAR(1600) | 1600 |  |  |
| 9 | FSRCCREDITAMOUNT | 占用源单额度 | DECIMAL(23, 10) | 23 |  |  |
| 10 | FBILLCREDITAMOUNT | 本单额度 | DECIMAL(23, 10) | 23 |  |  |
| 11 | FCREDITNETINCAMOUNT | 本单净增加额度 | DECIMAL(23, 10) | 23 |  |  |
| 12 | FPAYCREDITAMOUNT | 收款扣减额度 | DECIMAL(23, 10) | 23 |  |  |
| 13 | FCLOSECREDITAMOUNT | 手工关闭或终止释放额度 | DECIMAL(23, 10) | 23 |  |  |
| 14 | FMACTHCREDITAMOUNT | 核销额度 | DECIMAL(23, 10) | 23 |  |  |
| 15 | FUSECREDITAMOUNT | 信用占用额度 | DECIMAL(23, 10) | 23 |  |  |
| 16 | FOVERDAYS | 逾期天数 | int | - |  |  |
| 17 | FOVERAMOUNT | 逾期额度 | DECIMAL(23, 10) | 23 |  |  |
| 18 | FDATE | 单据日期 | DATETIME | - |  |  |
| 19 | FCREATEDATE | 单据创建日期 | datetime | - |  |  |
| 20 | FAMOUNTDIGITS | 精度字段 | int | - |  |  |
| 21 | FCURRENCYID | 币别 | int | - |  |  |
| 22 | FBATCHNO | 过滤批号 | int | - |  |  |
| 23 | FCUSTNUMBER | 客户编码 | NVARCHAR(100) | 100 |  |  |
| 24 | FCUSTNAME | 客户名称 | NVARCHAR(200) | 200 |  |  |

### 36. `TM_CRE_RPTEXCEPTION` — TM_CRE_RPTEXCEPTION(信用异常信息报表)

- 字段 **35** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 组织 | int | - |  |  |
| 2 | FORGNAME | 组织名称 | nvarchar(100) | 100 |  |  |
| 3 | FOBJECTID | 对象 | int | - |  |  |
| 4 | FOBJECTNAME | 对象名称 | nvarchar(100) | 100 |  |  |
| 5 | FCONTROLLEVEL | 信用操作类型 | nvarchar(100) | 100 |  |  |
| 6 | FCONTROLLEVELNAME | 信用操作类型名称 | nvarchar(100) | 100 |  |  |
| 7 | FBILLFORMNAME | 业务单据名称 | nvarchar(100) | 100 |  |  |
| 8 | FBILLTYPENAME | 单据类型 | nvarchar(100) | 100 |  |  |
| 9 | FBILLNO | 单据编号 | nvarchar(100) | 100 |  |  |
| 10 | FDATE | 日期 | datetime | - |  |  |
| 11 | FMONEYID | 币别 | int | - |  |  |
| 12 | FCURRENCYNAME | 币别名称 | nvarchar(100) | 100 |  |  |
| 13 | FDMONEYID | 档案币别 | int | - |  |  |
| 14 | FDCURRENCYNAME | 档案币别名称 | nvarchar(100) | 100 |  |  |
| 15 | FAMOUNT | 单据金额 | decimal(23,10) | 23 |  |  |
| 16 | FOVERAMOUNT | 超标金额 | decimal(23,10) | 23 |  |  |
| 17 | FOVERDAYS | 逾期天数 | int | - |  |  |
| 18 | FOPERATORNAME | 处理人 | nvarchar(100) | 100 |  |  |
| 19 | FOPERATDATE | 处理日期 | datetime | - |  |  |
| 20 | FOPERATNOTE | 处理备注 | nvarchar(255) | 255 |  |  |
| 21 | FDAMOUNTDIGITS | 档案币别金额精度 | int | - |  |  |
| 22 | FAMOUNTDIGITS | 单据币别金额精度 | int | - |  |  |
| 23 | FIDENTITYID | 序号ID | int | - |  |  |
| 24 | FDEPTID | 授信部门 | int | - |  |  |
| 25 | FDEPTNAME | 授信部门名称 | nvarchar(100) | 100 |  |  |
| 26 | FOBJECTTYPE | 对象类型 | nvarchar(100) | 100 |  |  |
| 27 | FCREDITAMOUNT | 信用额度 | decimal(23,10) | 23 |  |  |
| 28 | FPROCESSOR | 特批人编号 | int | - |  |  |
| 29 | FPROCESSORNAME | 特批人 | nvarchar(100) | 100 |  |  |
| 30 | FCREDITOVERAMOUNT | 特批额度 | decimal(23,10) | 23 |  |  |
| 31 | FCREDITOVERDUEAMOUNT | 特批逾期额度 | decimal(23,10) | 23 |  |  |
| 32 | FCREDITOVERDAYS | 特批天数 | int | - |  |  |
| 33 | FTMPCREDITAMOUNT | 临时信用额度 | decimal(23,10) | 23 |  |  |
| 34 | FCUSTOMERID | 客户ID | int | - |  |  |
| 35 | FCUSTOMERNAME | 客户名称 | nvarchar(100) | 100 |  |  |

### 37. `TM_CRE_RPTEXFILTER` — TM_CRE_RPTEXFILTER(信用异常报表过滤)

- 字段 **35** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | ID | varchar(36) | 36 |  | PK |
| 2 | FORGID | 组织 | int | - |  |  |
| 3 | FORGNAME | 组织名称 | nvarchar(100) | 100 |  |  |
| 4 | FOBJECTTYPE | 对象类型 | varchar(36) | 36 |  |  |
| 5 | FOBJECTTYPENAME | 对象类型名称 | nvarchar(100) | 100 |  |  |
| 6 | FOBJECTID | 对象 | int | - |  |  |
| 7 | FOBJECTNAME | 对象名称 | nvarchar(100) | 100 |  |  |
| 8 | FCONTROLLEVEL | 等级 | varchar(50) | 50 |  |  |
| 9 | FCONTROLLEVELNAME | 等级名称 | nvarchar(100) | 100 |  |  |
| 10 | FBILLFORMID | 业务单据 | varchar(36) | 36 |  |  |
| 11 | FBILLFORMNAME | 业务单据名称 | nvarchar(100) | 100 |  |  |
| 12 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 13 | FBILLTYPENAME | 单据类型名称 | nvarchar(100) | 100 |  |  |
| 14 | FBILLNO | 单据编号 | nvarchar(30) | 30 |  |  |
| 15 | FDATE | 日期 | datetime | - |  |  |
| 16 | FCURRENCYID | 币别 | int | - |  |  |
| 17 | FCURRENCYNAME | 币别名称 | nvarchar(100) | 100 |  |  |
| 18 | FAMOUNT | 单据金额 | decimal(23,10) | 23 |  |  |
| 19 | FOVERAMOUNT | 超标金额 | decimal(23,10) | 23 |  |  |
| 20 | FOVERDAYS | 逾期天数 | int | - |  |  |
| 21 | FNOTE | 备注 | nvarchar(255) | 255 |  |  |
| 22 | FOPERATOR | 处理人 | int | - |  |  |
| 23 | FOPERATORNAME | 处理人名称 | nvarchar(100) | 100 |  |  |
| 24 | FOPERATDATE | 处理日期 | datetime | - |  |  |
| 25 | FOPERATNOTE | 处理备注 | nvarchar(255) | 255 |  |  |
| 26 | FIDENTITYID | 排序ID | int | - |  |  |
| 27 | FDEPTID | 授信部门 | int | - |  |  |
| 28 | FDEPTNAME | 授信部门名称 | nvarchar(100) | 100 |  |  |
| 29 | FCREDITAMOUNT | 信用额度 | decimal(23,10) | 23 |  |  |
| 30 | FPROCESSOR | 特批人 | int | - |  |  |
| 31 | FPROCESSORNAME | 特批人名称 | nvarchar(100) | 100 |  |  |
| 32 | FCREDITOVERAMOUNT | 特批额度 | decimal(23,10) | 23 |  |  |
| 33 | FCREDITOVERDUEAMOUNT | 特批逾期额度 | decimal(23,10) | 23 |  |  |
| 34 | FCREDITOVERDAYS | 特批天数 | int | - |  |  |
| 35 | FTMPCREDITAMOUNT | 临时信用额度 | decimal(23,10) | 23 |  |  |

### 38. `TM_CRE_RPTSOURCEBILLNO` — TM_CRE_RPTSOURCEBILLNO(信用明细表源单)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 单据ID | int | - | ✓ | PK |
| 3 | FSRCBILLNO | 源单编号 | nvarchar(1600) | 1600 | ✓ |  |

### 39. `TM_CRE_SOURCERELATION` — TM_CRE_SOURCERELATION(信用关联关系关系临时表)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | ID | varchar(36) | 36 | ✓ | PK |
| 2 | FBILLID | BILLID | int | - | ✓ |  |
| 3 | FENTRYID | ENTRYID | int | - | ✓ | PK |
| 4 | FSRCFORMID | SRCFORMID | varchar(36) | 36 | ✓ |  |
| 5 | FSRCENTRYID | SRCENTRYID | varchar(36) | 36 | ✓ |  |
| 6 | FSRCBILLID | SRCBILLID | varchar(36) | 36 | ✓ |  |
| 7 | FBASEUNITQTY | BASEUNITQTY | decimal(23,10) | 23 | ✓ |  |
| 8 | FPRICE | PRICE | decimal(23,10) | 23 | ✓ |  |
| 9 | FLEVEL | LEVEL | int | - | ✓ |  |
| 10 | FSRCBASEUNITQTY | SRCBASEUNITQTY | decimal(23,10) | 23 | ✓ |  |
| 11 | FFLAG | FLAG | char(1) | 1 | ✓ |  |
| 12 | FTOTBASEUNITQTY | TOTBASEUNITQTY | decimal(23,10) | 23 | ✓ |  |
| 13 | FROWID | ROWID | int | - | ✓ |  |
| 14 | FSESSIONID | SESSIONID | varchar(36) | 36 | ✓ |  |

### 40. `TM_CRE_SRCUPDATETABLE` — TM_CRE_SRCUPDATETABLE(信用更新之更新源单临时表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTABLENAME | 表名 | varchar(36) | 36 |  |  |
| 2 | FENTRYID | 分录ID | int | - |  | PK |
| 3 | FARCHIVEENTRYID | 档案分录ID | int | - |  |  |
| 4 | FEXECCREDITAMOUNT | 执行金额 | decimal(23,10) | 23 |  |  |
| 5 | FCREDITTARGETFORMID | 下游单据对象 | varchar(36) | 36 |  |  |
| 6 | FTYPE | 类型 | varchar(20) | 20 |  |  |

### 41. `TM_CRE_SUMWRITETABLE` — TM_CRE_SUMWRITETABLE(汇总信用核销金额)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 组织 | int | - |  |  |
| 2 | FOBJECTTYPE | 对象类型 | varchar(36) | 36 |  |  |
| 3 | FOBJECTID | 对象 | int | - |  |  |
| 4 | FCURRENCYID | 币别 | int | - |  |  |
| 5 | FWRITTENOFFAMOUNT | 核销金额 | decimal(23,10) | 23 |  |  |
| 6 | FDEPTID | 部门 | int | - |  |  |
| 7 | FARCHIVEENTRYID | 信用档案 | int | - |  |  |
| 8 | FCUSTOMERID | 客户ID | int | - |  |  |

### 42. `TM_CRE_TMPARCCHECKDATA` — TM_CRE_TMPARCCHECKDATA(临时信用检查档案数据)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | ID | int | - |  | PK |
| 2 | FARCHIVEENTRYID | 档案明细id | int | - | ✓ |  |
| 3 | FCHECKRULEID | 检查规则id | int | - |  |  |
| 4 | FORGID | 组织id | int | - |  |  |
| 5 | FDEPTID | 授信部门 | int | - |  |  |
| 6 | FCTRLSCOPE | 控制范围 | varchar(20) | 20 |  |  |
| 7 | FOBJECTTYPE | 对象类型 | varchar(36) | 36 |  |  |
| 8 | FOBJECTID | 对象ID | int | - |  |  |
| 9 | FCREDITSTATUS | 信用状态 | varchar(20) | 20 |  |  |
| 10 | FCURRENCYID | 币别 | int | - |  |  |
| 11 | FEFFECTIVEDATE | 生效日期 | datetime | - |  |  |
| 12 | FROWINVALIDDATE | 失效日期 | datetime | - |  |  |
| 13 | FCREDITAMOUNT | 信用额度 | decimal(23,10) | 23 |  |  |
| 14 | FLIMITAMOUNT | 单笔限额 | decimal(23,10) | 23 |  |  |
| 15 | FOVERDAYS | 逾期天数 | int | - |  |  |
| 16 | FOVERAMOUNT | 逾期额度 | DECIMAL(23,10) | 23 |  |  |
| 17 | FCUSTOMERID | 客户ID | int | - |  |  |

### 43. `TM_CRE_UPDATETEMP` — TM_CRE_UPDATETEMP(信用更新临时表)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FARCHIVEENTRYID | 档案分录ID | int | - |  |  |
| 2 | FENTRYID | 分录ID | int | - |  | PK |
| 3 | FORGID | 组织ID | int | - |  |  |
| 4 | FCTRLSCOPE | 控制范围 | varchar(20) | 20 |  |  |
| 5 | FOBJECTTYPE | 对象类型 | varchar(36) | 36 |  |  |
| 6 | FOBJECTID | 对象ID | int | - |  |  |
| 7 | FBILLCREDITAMOUNT | 单据信用金额 | decimal(23,10) | 23 |  |  |
| 8 | FEXECCREDITAMOUNT | 已执行金额 | decimal(23,10) | 23 |  |  |
| 9 | FSRCCREDITAMOUNT | 源单金额 | decimal(23,10) | 23 |  |  |
| 10 | FCLOSECREDITAMOUNT | 关闭金额 | decimal(23,10) | 23 |  |  |
| 11 | FDIRECT | 正负 | int | - |  |  |
| 12 | FORIENT | 方向 | varchar(20) | 20 |  |  |
| 13 | FCURRENCYID | 币别 | int | - |  |  |
| 14 | FBASEUNITQTY | 基本单位数量 | decimal(23,10) | 23 |  |  |
| 15 | FCREDITSRCFORMID | 源单单据对象 | varchar(36) | 36 |  |  |
| 16 | FCREDITTARGETFORMID | 目标单据对象 | varchar(36) | 36 |  |  |
| 17 | FDEPTID | 授信部门 | int | - |  |  |
| 18 | FCUSTOMERID | 客户ID | int | - |  |  |

### 44. `TM_CRE_UPDATETRACK` — TM_CRE_UPDATETRACK(更新信用关联表的中间临时表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FBASEUNITQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 3 | FSRCISPUSH | 下推的单据 | varchar(255) | 255 | ✓ |  |
| 4 | FSRCFORMID | 源单 | varchar(255) | 255 | ✓ |  |
| 5 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 6 | FSRCFORMIDLAST | 最后一个源单 | varchar(255) | 255 | ✓ |  |
| 7 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 8 | FTYPE | 类型 | char(1) | 1 | ✓ |  |

### 45. `TM_CRE_WRITETABLE` — TM_CRE_WRITETABLE(信用单据核销记录)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSOURCEFROMID | 业务对象 | varchar(36) | 36 |  |  |
| 2 | FSRCBILLID | 单据ID | int | - |  |  |
| 3 | FCURWRITTENOFFAMOUNTFOR | 核销金额 | decimal(23,10) | 23 |  |  |
| 4 | FSRCENTRYID | 分录ID | int | - |  |  |
| 5 | FTYPE | 类型 | char(1) | 1 |  |  |

### 46. `TM_GY_SALCOMPAREDETAIL` — TM_GY_SALCOMPAREDETAIL(管易销售对比分析明细报表)

- 字段 **28** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 |  | PK |
| 2 | FSHOPNUMBER | 门店编码 | nvarchar(100) | 100 |  |  |
| 3 | FSHOPNAME | 门店名称 | nvarchar(255) | 255 |  |  |
| 4 | FBILLTYPEID | 单据类型ID | varchar(36) | 36 |  |  |
| 5 | FBILLTYPENAME | 单据类型名称 | nvarchar(255) | 255 |  |  |
| 6 | FGYBILLNO | 管易单据编号 | nvarchar(100) | 100 |  |  |
| 7 | FGYBILLQTY | 管易单据数量 | decimal(23,10) | 23 |  |  |
| 8 | FGYBILLAMOUNT | 管易金额 | decimal(23,10) | 23 |  |  |
| 9 | FGYPOSTAMOUNT | 管易运费 | decimal(23,10) | 23 |  |  |
| 10 | FGYFEEAMOUNT | 管易服务费 | decimal(23,10) | 23 |  |  |
| 11 | FKDBILLNO | 金蝶单据编号 | nvarchar(100) | 100 |  |  |
| 12 | FKDTHIRDBILLNO | 金蝶第三方单号 | nvarchar(100) | 100 |  |  |
| 13 | FKDBILLQTY | 金蝶单据数量 | decimal(23,10) | 23 |  |  |
| 14 | FKDBILLPOSTQTY | 金蝶运费数量 | decimal(23,10) | 23 |  |  |
| 15 | FKDBILLFEEQTY | 金蝶服务费数量 | decimal(23,10) | 23 |  |  |
| 16 | FKDBILLAMOUNT | 金蝶单据金额 | decimal(23,10) | 23 |  |  |
| 17 | FKDPOSTAMOUNT | 金蝶运费 | decimal(23,10) | 23 |  |  |
| 18 | FKDFEEAMOUNT | 金蝶服务费 | decimal(23,10) | 23 |  |  |
| 19 | FKDBILLTOTALAMOUNT | 金蝶单据总金额 | decimal(23,10) | 23 |  |  |
| 20 | FDIFFBILLCOUNT | 差异单据数 | int | - |  |  |
| 21 | FDIFFBILLQTY | 差异单据数量 | decimal(23,10) | 23 |  |  |
| 22 | FDIFFBILLAMOUNT | 差异金额 | decimal(23,10) | 23 |  |  |
| 23 | FDIFFFEEAMOUNT | 差异服务费 | decimal(23,10) | 23 |  |  |
| 24 | FDIFFPOSTAMOUNT | 差异运费 | decimal(23,10) | 23 |  |  |
| 25 | FSYNCSTATUS | 同步状态 | nvarchar(50) | 50 |  |  |
| 26 | FSYNCSTATUSID | 同步状态ID | nvarchar(10) | 10 |  |  |
| 27 | FDESCRIPTION | 描述 | nvarchar(2000) | 2000 |  |  |
| 28 | FNEXTOPER | 下一步 | nvarchar(100) | 100 |  |  |

### 47. `TM_GY_SALCOMPARERPT` — TM_GY_SALCOMPARERPT(管易销售对比分析报表)

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 |  | PK |
| 2 | FSHOPNUMBER | 门店编码 | nvarchar(100) | 100 |  |  |
| 3 | FSHOPNAME | 门店名称 | nvarchar(255) | 255 |  |  |
| 4 | FBILLTYPEID | 单据类型ID | varchar(36) | 36 |  |  |
| 5 | FBILLTYPENAME | 单据类型名称 | nvarchar(255) | 255 |  |  |
| 6 | FGYBILLCOUNT | 管易单据数 | int | - |  |  |
| 7 | FGYBILLQTY | 管易单据数量 | decimal(23,10) | 23 |  |  |
| 8 | FGYBILLAMOUNT | 管易金额 | decimal(23,10) | 23 |  |  |
| 9 | FGYPOSTAMOUNT | 管易运费 | decimal(23,10) | 23 |  |  |
| 10 | FGYFEEAMOUNT | 管易服务费 | decimal(23,10) | 23 |  |  |
| 11 | FKDBILLCOUNT | 金蝶单据数 | int | - |  |  |
| 12 | FKDBILLQTY | 金蝶单据数量 | decimal(23,10) | 23 |  |  |
| 13 | FKDBILLPOSTQTY | 金蝶运费数量 | decimal(23,10) | 23 |  |  |
| 14 | FKDBILLFEEQTY | 金蝶服务费数量 | decimal(23,10) | 23 |  |  |
| 15 | FKDBILLAMOUNT | 金蝶单据金额 | decimal(23,10) | 23 |  |  |
| 16 | FKDPOSTAMOUNT | 金蝶运费 | decimal(23,10) | 23 |  |  |
| 17 | FKDFEEAMOUNT | 金蝶服务费 | decimal(23,10) | 23 |  |  |
| 18 | FKDBILLTOTALAMOUNT | 金蝶单据总金额 | decimal(23,10) | 23 |  |  |
| 19 | FDIFFBILLCOUNT | 差异单据数 | int | - |  |  |
| 20 | FDIFFBILLQTY | 差异单据数量 | decimal(23,10) | 23 |  |  |
| 21 | FDIFFBILLAMOUNT | 差异金额 | decimal(23,10) | 23 |  |  |
| 22 | FDIFFFEEAMOUNT | 差异服务费 | decimal(23,10) | 23 |  |  |
| 23 | FDIFFPOSTAMOUNT | 差异运费 | decimal(23,10) | 23 |  |  |

### 48. `TM_IOS_COSTPRICERESULT` — TM_IOS_COSTPRICERESULT(结算成本价结果集)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FROWID | ID | int | - | ✓ |  |
| 2 | FCOSTPRICE | 成本单价 | decimal(23,10) | 23 | ✓ |  |
| 3 | FCOSTAMOUNT | 成本金额 | decimal(23,10) | 23 | ✓ |  |
| 4 | FAMOUNTDIGITS | 金额精度 | int | - | ✓ |  |
| 5 | FPRICEDIGITS | 单价精度 | int | - | ✓ |  |

### 49. `TM_IOS_CREATEOVERORGBILL` — TM_IOS_CREATEOVERORGBILL

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFORMID | 单据FormId | varchar(36) | 36 |  |  |
| 2 | FBILLTYPEID | 单据类型Id | varchar(36) | 36 |  |  |
| 3 | FID | 单据FId | int | - |  | PK |
| 4 | FENTRYID | 单据体FEntryId | int | - |  | PK |
| 5 | FDATAENTITYINDEX | 实体所在位置索引 | int | - |  |  |

### 50. `TM_IOS_CREATESETTLEBIZDATA` — TM_IOS_CREATESETTLEBIZDATA(创建结算清单时获取单据数据的中间表)

- 字段 **48** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFormId | 单据业务对象类型 | varchar(36) | 36 |  |  |
| 2 | FConfigId | 结算配置 | int | - |  |  |
| 3 | FFormName | 单据业务对象名称 | nvarchar(36) | 36 |  |  |
| 4 | FEntryId | 业务单据分录id | int | - |  |  |
| 5 | FBizID | 业务单据ID | int | - |  |  |
| 6 | FBizBillNo | 业务单据编号 | nvarchar(30) | 30 |  |  |
| 7 | FBizDate | 业务单据日期 | datetime | - |  |  |
| 8 | FBizBillTypeId | 业务单据单据类型 | varchar(36) | 36 |  |  |
| 9 | FOutOwnerID | 调出货主 | int | - |  |  |
| 10 | FInOwnerId | 调入货主 | int | - |  |  |
| 11 | FTransferBizType | 跨组织结算类型 | varchar(30) | 30 |  |  |
| 12 | FMaterialID | 物料id | int | - |  |  |
| 13 | FERPCLSID | 物料属性 | varchar(10) | 10 |  |  |
| 14 | FUnitID | 单位 | int | - |  |  |
| 15 | FQty | 数量 | decimal(23,10) | 23 |  |  |
| 16 | FBaseUnitID | 基本单位 | int | - |  |  |
| 17 | FBaseQty | 基本单位数量 | decimal(23,10) | 23 |  |  |
| 18 | FAuxpropID | 辅助属性 | int | - |  |  |
| 19 | FLOT | 批号 | int | - |  |  |
| 20 | FBOMID | BOM版本 | int | - |  |  |
| 21 | FOutStockOrgID | 调出库存组织 | int | - |  |  |
| 22 | FInStockOrgID | 调入库存组织 | int | - |  |  |
| 23 | FVestonQty | 途损数量 | decimal(23,10) | 23 |  |  |
| 24 | FVestonBaseQty | 途损基本单位数量 | decimal(23,10) | 23 |  |  |
| 25 | FNote | 备注 | nvarchar(255) | 255 |  |  |
| 26 | FBizPriceUnitId | 计价单位 | int | - |  |  |
| 27 | FBizPrice | 单价 | decimal(23,10) | 23 |  |  |
| 28 | FBizTaxRate | 业务单据税率 | decimal(23,10) | 23 |  |  |
| 29 | FBizTaxPrice | 含税单价 | decimal(23,10) | 23 |  |  |
| 30 | FBizIsTax | 是否含税 | char(1) | 1 |  |  |
| 31 | FBizCurrencyId | 业务单据币别 | int | - |  |  |
| 32 | FVestonWay | 途损责任归属 | varchar(30) | 30 |  |  |
| 33 | FTransferDirect | 调拨方向 | varchar(30) | 30 |  |  |
| 34 | FCreateInDefault | 默认核算体系 | int | - |  |  |
| 35 | FCreateType | 应收应付类型 | varchar(30) | 30 |  |  |
| 36 | FIOSItemType | 核算项目类型 | varchar(30) | 30 |  |  |
| 37 | FUpDownFormID | 内部结算单据类型 | varchar(36) | 36 |  |  |
| 38 | FUpDownFID | 内部结算单据ID | int | - |  |  |
| 39 | FUpDownEntryId | 内部结算单据分录ID | int | - |  |  |
| 40 | FUpDownConfigId | 应收configid | int | - |  |  |
| 41 | FIsUpDownData | 是否对方 | int | - |  |  |
| 42 | FAcctSystemId | 会计核算体系ID | int | - |  |  |
| 43 | FAcctPolicyId | 会计政策ID | int | - |  |  |
| 44 | FOutDeptId | 调出部门ID | int | - |  |  |
| 45 | FInDeptId | 调入部门ID | int | - |  |  |
| 46 | FSourceKey | 配置项Key | varchar(255) | 255 |  |  |
| 47 | FSTAFFID | 转出经手人 | int | - |  |  |
| 48 | FTOSTAFFID | 转入经手人 | int | - |  |  |

### 51. `TM_IOS_GETPRICEITEM` — TM_IOS_GETPRICEITEM(获取结算价格)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FROWID | 行号 | int | - | ✓ |  |
| 2 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 3 | FPRICETYPE | 价格类型 | varchar(20) | 20 | ✓ |  |
| 4 | FSRCFORMID | 内部单据类型 | varchar(36) | 36 | ✓ |  |
| 5 | FSRCENTRYID | 内部单据分录ID | int | - | ✓ |  |
| 6 | FFORMID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 7 | FCONFIGID | 结算配置 | int | - | ✓ |  |
| 8 | FSCALEVALUE | 加减比率 | decimal(23,10) | 23 | ✓ |  |
| 9 | FTRANSFERBIZTYPE | 跨组织业务类型 | int | - | ✓ |  |

### 52. `TM_IOS_GETSETTLECOSTPRICE` — TM_IOS_GETSETTLECOSTPRICE（获取结算成本价临时表）

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTSYSTEMID | 核算体系Id | int | - |  |  |
| 2 | FACCTORGID | 核算组织 | int | - |  |  |
| 3 | FROWID | 行Id | int | - |  |  |
| 4 | FFORMID | 单据类型 | varchar(36) | 36 |  |  |
| 5 | FENTRYID | 单据EntryId | int | - |  | PK |
| 6 | FCOSTPRICE | 成本价 | decimal(23,10) | 23 |  |  |
| 7 | FSCALEVALUE | 加减比率 | decimal(23,10) | 23 | ✓ |  |
| 8 | FTRANSFERBIZTYPE | 跨组织业务类型 | int | - | ✓ |  |
| 9 | FCURRENCYID | 结算币别 | int | - |  |  |
| 10 | FPRICEDIGITS | 单价精度 | int | - |  |  |
| 11 | FAMOUNTDIGITS | 金额精度 | int | - |  |  |
| 12 | FUNITRATE | 单位比率（基本单位与结算单位） | decimal(23,10) | 23 |  |  |
| 13 | FCOST | 成本 | decimal(23,10) | 23 |  |  |
| 14 | FPRICETYPE | 取价类型 | varchar(36) | 36 |  |  |
| 15 | FCOSTPRICERATE | 结算成本价加减价比例 | decimal(23,10) | 23 |  |  |

### 53. `TM_IOS_IDINDEX` — TM_IOS_IDINDEX(临时记录id和entityindex的表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据id | int | - | ✓ | PK |
| 2 | FENTITYINDEX | 单据所在的索引 | int | - | ✓ |  |

### 54. `TM_IOS_IDPRICE` — TM_IOS_IDPRICE(组织间结算记录ID)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | ID | int | - |  | PK |
| 2 | FDETAILID | 明细ID | int | - |  |  |
| 3 | FPRICE | 单价 | decimal(23,10) | 23 |  |  |

### 55. `TM_IOS_MARKPRICE` — TM_IOS_MARKPRICE(组织间结算记录markKey与单价)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMARKKEY | 关联标示 | varchar(36) | 36 |  |  |
| 2 | FCURRENCYID | 币别 | int | - |  |  |
| 3 | FPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 4 | FAMOUNT | 金额 | decimal(23,10) | 23 |  |  |
| 5 | FISINCLUDEDTAX | 是否含税 | char(1) | 1 |  |  |
| 6 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 |  |  |
| 7 | FTAXRATE | 税率 | decimal(19,6) | 19 |  |  |
| 8 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 |  |  |
| 9 | FALLAMOUNT | 价税合计 | decimal(23,10) | 23 |  |  |
| 10 | FQTY | 数量 | decimal(23,10) | 23 |  |  |

### 56. `TM_IOS_MIDSETTLEBAK` — TM_IOS_MIDSETTLEBAK(结算清单中间表临时用)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCONTEXTGUID | FCONTEXTGUID | varchar(36) | 36 |  |  |
| 2 | FCREATETYPE | FCREATETYPE | varchar(30) | 30 |  |  |
| 3 | FTRANSFERDIRECT | FTRANSFERDIRECT | varchar(30) | 30 |  |  |
| 4 | FUPDOWNFORMID | FUPDOWNFORMID | varchar(36) | 36 |  |  |
| 5 | FUPDOWNFID | FUPDOWNFID | int | - |  |  |
| 6 | FUPDOWNENTRYID | FUPDOWNENTRYID | int | - |  |  |
| 7 | FUPDOWNCONFIGID | FUPDOWNCONFIGID | int | - |  |  |
| 8 | FFORMID | FFORMID | varchar(36) | 36 |  |  |
| 9 | FBIZID | FBIZID | int | - |  |  |
| 10 | FENTRYID | FENTRYID | int | - |  | PK |
| 11 | FCONFIGID | FCONFIGID | int | - |  |  |

### 57. `TM_IOS_MIDSETTLEDATA` — TM_IOS_MIDSETTLEDATA(创建结算清单中间表)

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGID | GUID | varchar(36) | 36 | ✓ |  |
| 2 | FAcctSystemID | 核算体系ID | int | - |  |  |
| 3 | FAcctOrgId | 核算组织ID | int | - |  |  |
| 4 | FGroupKey | 分组Key | varchar(100) | 100 |  |  |
| 5 | FARSETTLEORGID | 应收结算组织 | int | - |  |  |
| 6 | FAPSETTLEORGID | 应付结算组织 | int | - |  |  |
| 7 | FOutAcctOrgID | 调出核算组织 | int | - |  |  |
| 8 | FOutAcctOrgName | 调出核算组织名称 | nvarchar(100) | 100 |  |  |
| 9 | FInAcctOrgID | 调入核算组织 | int | - |  |  |
| 10 | FInAcctOrgName | 调入核算组织名称 | nvarchar(100) | 100 |  |  |
| 11 | FTR_EntryID | 结算关系id | int | - |  |  |
| 12 | FAR_REFERTYPE | 应收类型 | varchar(20) | 20 |  |  |
| 13 | FAR_DETAILID | 应收结算单分录id | int | - |  |  |
| 14 | FAP_REFERTYPE | 应付类型 | varchar(20) | 20 |  |  |
| 15 | FAP_DETAILID | 应付结算单分录id | int | - |  |  |
| 16 | FReciveMarkKey | 应收markKey | varchar(50) | 50 |  |  |
| 17 | FRecCurrencyId | 应收币别 | int | - |  |  |
| 18 | FRecivePrice | 应收价格 | decimal(23,10) | 23 |  |  |
| 19 | FPayMarkKey | 应付markKey | varchar(50) | 50 |  |  |
| 20 | FReciveIsIncludedTax | 应收含税 | char(1) | 1 |  |  |
| 21 | FReciveTaxPrice | 应收含税单价 | decimal(23,10) | 23 |  |  |
| 22 | FReciveTaxRate | 应收税率 | decimal(19,6) | 19 |  |  |
| 23 | FIsFreeGift | 赠品 | char(1) | 1 |  |  |

### 58. `TM_IOS_RPTSETTLEANALYSE` — TM_IOS_RPTSETTLEANALYSE(结算分析报表用到的临时表)

- 字段 **70** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | ID | int | - | ✓ | PK |
| 2 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 3 | FACCTSYSTEMID | 会计核算体系ID | int | - |  |  |
| 4 | FACCTSYSTEMNAME | 会计核算体系名称 | nvarchar(100) | 100 |  |  |
| 5 | FRECESETTLEORGID | 接收方结算组织 | int | - |  |  |
| 6 | FRECESETTLEORGNAME | 接收方结算组织名称 | nvarchar(100) | 100 |  |  |
| 7 | FPROVSETTLEORGID | 供货方结算组织 | int | - |  |  |
| 8 | FPROVSETTLEORGNAME | 供货方结算组织名称 | nvarchar(100) | 100 |  |  |
| 9 | FDATE | 日期 | datetime | - |  |  |
| 10 | FBILLNO | 单据编号 | nvarchar(100) | 100 |  |  |
| 11 | FMATERIALID | 物料ID | int | - |  |  |
| 12 | FMATERIALNUMBER | 物料编码 | nvarchar(100) | 100 |  |  |
| 13 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 14 | FSPECIFICATION | 规格型号 | nvarchar(510) | 510 |  |  |
| 15 | FAUXPROPERTYID | 辅助属性 | int | - |  |  |
| 16 | FUNITID | 单位 | int | - |  |  |
| 17 | FUNITPRECISION | 单位精度 | int | - |  |  |
| 18 | FUNITNAME | 单位名称 | nvarchar(50) | 50 |  |  |
| 19 | FQTY | 数量 | decimal(23,10) | 23 |  |  |
| 20 | FCURRENCYID | 币别 | int | - |  |  |
| 21 | FCURRENCYNAME | 币别名称 | nvarchar(100) | 100 |  |  |
| 22 | FPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 23 | FAMOUNTPRECISION | 金额精度 | int | - |  |  |
| 24 | FPRICEPRECISION | 单价精度 | int | - |  |  |
| 25 | FAMOUNT | 金额 | decimal(23,10) | 23 |  |  |
| 26 | FREFERTYPE | 应收应付类型 | varchar(100) | 100 |  |  |
| 27 | FREFERTYPENAME | 应收应付类型名称 | varchar(100) | 100 |  |  |
| 28 | FTRANSFERBIZTYPE | 组织业务类型 | varchar(100) | 100 |  |  |
| 29 | FREFERBILLTYPE | 组织业务类型名称 | varchar(100) | 100 |  |  |
| 30 | FBIZDATE | 业务日期 | datetime | - |  |  |
| 31 | FBIZFORMID | 业务单据名称 | varchar(36) | 36 |  |  |
| 32 | FBIZFORMNAME | 业务单据名称名称 | nvarchar(100) | 100 |  |  |
| 33 | FBIZBILLTYPEID | 业务单据类型 | varchar(36) | 36 |  |  |
| 34 | FBIZBILLTYPENAME | 业务单据类型名称 | nvarchar(100) | 100 |  |  |
| 35 | FBIZBILLNO | 业务单据编号 | varchar(100) | 100 |  |  |
| 36 | FTRADEOBJNAME | 交易对象名称 | nvarchar(100) | 100 |  |  |
| 37 | FSETTLEORGID | 结算组织 | int | - |  |  |
| 38 | FSETTLEORGNAME | 结算组织名称 | nvarchar(100) | 100 |  |  |
| 39 | FPROOWNERID | 产品货主ID | int | - |  |  |
| 40 | FPROOWNERNAME | 货主名称 | nvarchar(100) | 100 |  |  |
| 41 | FOWNERORGID | 货主组织 | int | - |  |  |
| 42 | FOWNERORGNAME | 货主组织名称 | nvarchar(100) | 100 |  |  |
| 43 | FSTOCKORGNAME | 库存组织名称 | nvarchar(100) | 100 |  |  |
| 44 | FSRCFORMID | 内部单据名称 | varchar(36) | 36 |  |  |
| 45 | FSRCBILLNAME | 内部单据名称名称 | nvarchar(100) | 100 |  |  |
| 46 | FSRCBILLTYPENAME | 内部单据类型 | nvarchar(100) | 100 |  |  |
| 47 | FSRCBILLNO | 内部单据编号 | varchar(100) | 100 |  |  |
| 48 | FDIRECTTYPE | 调拨方向 | varchar(100) | 100 |  |  |
| 49 | FTRANSFERDIRECT | 调拨方向名称 | nvarchar(100) | 100 |  |  |
| 50 | FOUTOWNERID | 出库货主 | int | - |  |  |
| 51 | FOUTOWNERNAME | 出库货主名称 | nvarchar(100) | 100 |  |  |
| 52 | FOUTSTOCKORGID | 出库库存组织 | int | - |  |  |
| 53 | FOUTSTOCKORGNAME | 出库库存组织名称 | nvarchar(100) | 100 |  |  |
| 54 | FINOWNERID | 调入货主 | int | - |  |  |
| 55 | FINOWNERNAME | 调入货主名称 | nvarchar(100) | 100 |  |  |
| 56 | FINSTOCKORGID | 调入库存组织 | int | - |  |  |
| 57 | FINSTOCKORGNAME | 调入库存组织名称 | nvarchar(100) | 100 |  |  |
| 58 | FMATERIALTYPENAME | 物料类型 | nvarchar(100) | 100 |  |  |
| 59 | FMATERIALGROUPNAME | 物料分组 | nvarchar(100) | 100 |  |  |
| 60 | FREFTYPE | reftype | varchar(20) | 20 |  |  |
| 61 | FREFBILLTYPE | refbilltype | varchar(36) | 36 |  |  |
| 62 | FREFBILLNO | 关联单据编号 | varchar(100) | 100 |  |  |
| 63 | FREFUNITNAME | 关联单位名称 | nvarchar(100) | 100 |  |  |
| 64 | FREFUNITPRECISION | 关联单位精度 | int | - |  |  |
| 65 | FREFQTY | 关联数量 | decimal(23,10) | 23 |  |  |
| 66 | FAMOUNTDIGITS | 金额精度1 | int | - |  |  |
| 67 | FREFAMOUNT | 关联金额 | decimal(23,10) | 23 |  |  |
| 68 | FSBILLID | 关联单据id | int | - |  |  |
| 69 | FREFID | 关联id | int | - |  |  |
| 70 | FIDENTITYID | 唯一标示 | int | - |  |  |

### 59. `TM_IOS_RPTSETTLEREF` — TM_IOS_RPTSETTLEREF(结算分析报表关联应收应付单据信息)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRefType | 应收应付类型 | varchar(100) | 100 |  |  |
| 2 | FRefBillType | 单据类型 | varchar(100) | 100 |  |  |
| 3 | FRefBillNo | 单据编号 | nvarchar(50) | 50 |  |  |
| 4 | FRefUnitName | 单位名称 | nvarchar(50) | 50 |  |  |
| 5 | FRefUnitPrecision | 单位精度 | int | - |  |  |
| 6 | FRefQty | 数量 | decimal(23,10) | 23 |  |  |
| 7 | FAMOUNTDIGITS | 金额精度 | int | - |  |  |
| 8 | FRefAmount | 金额 | decimal(23,10) | 23 |  |  |
| 9 | FSBILLID | 单据id | int | - | ✓ |  |
| 10 | FRefID | 参考id | int | - |  |  |

### 60. `TM_IOS_SETTLEPRICE` — TM_IOS_SETTLEPRICE（结算价格信息表）

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUNIQUEID | 唯一ID | varchar(36) | 36 |  |  |
| 2 | FDETAILID | 分录内码 | int | - |  |  |
| 3 | FISINCLUDEDTAX | 是否含税 | char(1) | 1 |  |  |
| 4 | FPRICE | 价格 | decimal(23,10) | 23 |  |  |
| 5 | FTAXPRICE | 含税价格 | decimal(23,10) | 23 |  |  |
| 6 | FTAXRATE | 税率 | decimal(19,6) | 19 |  |  |
| 7 | FSYSPRICE | 系统定价 | decimal(23,10) | 23 |  |  |
| 8 | FPRICEBASE | 价格系数 | decimal(23,10) | 23 |  |  |
| 9 | FPRICEQTY | 计价数量 | decimal(23,10) | 23 |  |  |
| 10 | FPRICEUNITID | 计价单位 | int | - |  |  |
| 11 | FPRICEDIGIT | 价格小数位 | int | - |  |  |
| 12 | FAMOUNTDIGIT | 金额小数位 | int | - |  |  |
| 13 | FBIZFORMID | 单据业务对象类型 | varchar(36) | 36 |  |  |
| 14 | FCONFIGID | 结算配置 | int | - |  |  |
| 15 | FACCTPOLICYID | 会计政策ID | int | - |  |  |
| 16 | FISFREEGIFT | 是否赠品 | char(1) | 1 |  |  |
| 17 | FAMOUNT | 金额 | decimal(23,10) | 23 |  |  |
| 18 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 |  |  |
| 19 | FALLAMOUNT | 价税合计 | decimal(23,10) | 23 |  |  |
| 20 | FPRICETYPE | 取价类型 | varchar(20) | 20 |  |  |
| 21 | FCURRENCYID | 币别 | int | - |  |  |

### 61. `TM_IOS_SUMTYPEAMOUNT` — TM_IOS_SUMTYPEAMOUNT(汇总类型金额)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | ID | int | - |  | PK |
| 2 | FTRANSFERBIZTYPE | 组织结算类型 | varchar(36) | 36 |  |  |
| 3 | FAMOUNT | 金额 | decimal(23,10) | 23 |  |  |

### 62. `TM_PUR_CATALOGSAVEVALIDATOR` — TM_PUR_CATALOGSAVEVALIDATOR（采购目录保存校验临时表）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 3 | BILLNO | BILLNO | nvarchar(100) | 100 | ✓ |  |
| 4 | DATAENTITYINDEX | DATAENTITYINDEX | int | - | ✓ |  |
| 5 | ROWINDEX | ROWINDEX | int | - | ✓ |  |
| 6 | ROWNO | ROWNO | int | - | ✓ |  |
| 7 | SUPPLIERID | SUPPLIERID | int | - | ✓ |  |
| 8 | MATERIALID | MATERIALID | int | - | ✓ |  |
| 9 | PURCHASEORGID | PURCHASEORGID | int | - | ✓ |  |
| 10 | MATERIALNAME | MATERIALNAME | nvarchar(100) | 100 | ✓ |  |

### 63. `TM_PUR_CLEARSUBREQDATA` — TM_PUR_CLEARSUBREQDATA(清空委外订单临时表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSUBENTRYID | FSUBENTRYID | int | - | ✓ |  |
| 2 | FPURBILLNO | FPURBILLNO | nvarchar(30) | 30 | ✓ |  |
| 3 | FPURID | FPURID | int | - | ✓ |  |
| 4 | FPURENTRYID | FPURENTRYID | int | - | ✓ |  |
| 5 | FPURENTRYSEQ | FPURENTRYSEQ | int | - | ✓ |  |
| 6 | FSUPPLIERID | FSUPPLIERID | int | - | ✓ |  |

### 64. `TM_PUR_CONVERTRECIEVE` — TM_PUR_CONVERTRECIEVE(收料单更新货主临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSUPPLIERID | 供应商内码 | int | - |  |  |
| 2 | FUSEORGID | 使用组织内码 | int | - |  |  |

### 65. `TM_PUR_FIDFILTER` — TM_PUR_FIDFILTER

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - |  | PK |

### 66. `TM_PUR_GETNOFETPRIDISCUR` — TM_PUR_GETNOFETPRIDISCUR(获得价目表/折扣表与币别不匹配的组合临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 价目折扣表内码 | int | - | ✓ | PK |
| 2 | FCURRENCYID | 币别内码 | int | - | ✓ |  |

### 67. `TM_PUR_GETPURPRICELIST` — TM_PUR_GETPURPRICELIST（获取采购价目表临时表）

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGUID | 内码 | varchar(36) | 36 |  |  |
| 2 | FSUPPLIERID | 供应商内码 | int | - |  |  |
| 3 | FMATERIALID | 物料内码 | int | - |  |  |
| 4 | FUNITID | 单位内码 | int | - |  |  |
| 5 | FPURCHASEUNITID | 采购单位内码 | int | - |  |  |
| 6 | FBASEUNITID | 基本单位内码 | int | - |  |  |
| 7 | FBASEQTY | 至基本单位数量 | decimal(23,10) | 23 |  |  |
| 8 | FTOQTY | 至单位数量 | decimal(23,10) | 23 |  |  |
| 9 | FPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 10 | FBASEPRICE | 基本单价 | decimal(23,10) | 23 |  |  |
| 11 | FPURCHASEPRICE | 采购单价 | decimal(23,10) | 23 |  |  |
| 12 | FEFFECTIVEDATE | 生效日期 | datetime | - |  |  |
| 13 | FEXPIRYDATE | 失效日期 | datetime | - |  |  |
| 14 | FPURURNOM | 换算分母 | decimal(23,10) | 23 |  |  |
| 15 | FPURURNUM | 换算分子 | decimal(23,10) | 23 |  |  |
| 16 | FID | 价目内码 | int | - |  | PK |
| 17 | FNUMBER | 价目编码 | nvarchar(60) | 60 |  |  |
| 18 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 19 | FSEQ | 分录序号 | int | - |  |  |
| 20 | FFROMBASEQTY | 从基本单位数量 | decimal(23,10) | 23 |  |  |
| 21 | FFROMQTY | 从单位数量 | decimal(23,10) | 23 |  |  |
| 22 | FAUXPROPID | 辅助属性 | int | - |  |  |

### 68. `TM_PUR_IDFILTERPO` — TM_PUR_IDFILTERPO(订单剩余数量过滤临时表)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |

### 69. `TM_PUR_INQTYREPAIR` — TM_PUR_INQTYREPAIR(采购订单入库数量修复)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 采购分录内码 | int | - |  | PK |
| 2 | FQTY | 采购订单数量 | decimal(23,13) | 23 |  |  |
| 3 | FSTOCKINQTY | 累计入库数量 | decimal(23,13) | 23 |  |  |
| 4 | FBASESTOCKINQTY | 累计入库数量(基本) | decimal(23,13) | 23 |  |  |
| 5 | FRMREALQTY | 退料数量 | decimal(23,13) | 23 |  |  |
| 6 | FRMREALBASEUNITQTY | 退料数量(基本) | decimal(23,13) | 23 |  |  |

### 70. `TM_PUR_PLANBILLDETAIL` — TM_PUR_PLANBILLDETAIL（商贸供需单据明细表）

- 字段 **29** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | ID | varchar(36) | 36 | ✓ | PK |
| 2 | FSTOCKORGID | 组织 | int | - |  |  |
| 3 | FPURCHASEORGID | 采购组织 | int | - |  |  |
| 4 | FREQORGID | 需求组织 | int | - |  |  |
| 5 | FFORMID | 业务对象 | varchar(36) | 36 |  |  |
| 6 | FFORMNAME | 业务对象名称 | nvarchar(100) | 100 |  |  |
| 7 | FBILLID | 单据ID | int | - |  |  |
| 8 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 9 | FBILLNO | 单据编号 | nvarchar(100) | 100 |  |  |
| 10 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 11 | FDATE | 日期 | datetime | - |  |  |
| 12 | FBILLDATE | 单据日期 | datetime | - |  |  |
| 13 | FGXTYPE | 供需类型 | varchar(20) | 20 |  |  |
| 14 | FSEQ | 序号 | int | - |  |  |
| 15 | FENTRYID | 分录ID | int | - |  | PK |
| 16 | FMATERIALID | 物料ID | int | - |  |  |
| 17 | FMATERIALMASTERID | 物料MASTERID | int | - |  |  |
| 18 | FAUXPROPID | 辅助属性 | int | - |  |  |
| 19 | FSTOCKID | 仓库 | int | - |  |  |
| 20 | FSTOCKUNITID | 库存单位 | int | - |  |  |
| 21 | FBASEUNITID | 基本单位 | int | - |  |  |
| 22 | FBASEDEMANDADDQTY | 需求数量 | decimal(23,10) | 23 |  |  |
| 23 | FBASEDEMANDMINUSQTY | 需求-数量 | decimal(23,10) | 23 |  |  |
| 24 | FBASESUPPLYADDQTY | 供给数量 | decimal(23,10) | 23 |  |  |
| 25 | FBASESUPPLYMINUSQTY | 供给-数量 | decimal(23,10) | 23 |  |  |
| 26 | FBASENEEDQTY | 基本单位短缺数量 | decimal(23,10) | 23 |  |  |
| 27 | FBASESUMNEEDQTY | 基本单位短缺汇总数量 | decimal(23,10) | 23 |  |  |
| 28 | FBASELOCKQTY | 基本单位锁库数量 | decimal(23,10) | 23 |  |  |
| 29 | FSORT | 排序 | INT | - |  |  |

### 71. `TM_PUR_PLANDATA` — TM_PUR_PLANDATA（商贸需求数据）

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | ID | varchar(36) | 36 | ✓ | PK |
| 2 | FSTOCKORGID | 组织 | int | - |  |  |
| 3 | FPURCHASEORGID | 采购组织 | int | - |  |  |
| 4 | FREQORGID | 需求组织 | int | - |  |  |
| 5 | FPURCHASERID | 采购员 | int | - |  |  |
| 6 | FPURCHASEGROUPID | 采购组 | int | - |  |  |
| 7 | FMATERIALID | 物料ID | int | - |  |  |
| 8 | FMATERIALMASTERID | 物料MASTERID | int | - |  |  |
| 9 | FAUXPROPID | 辅助属性 | int | - |  |  |
| 10 | FPURCHASEUNITID | 采购单位 | int | - |  |  |
| 11 | FSTOREUNITID | 库存单位 | int | - |  |  |
| 12 | FLEADTIME | 提前期 | int | - |  |  |
| 13 | FINVQTY | 库存数量 | decimal(23,10) | 23 |  |  |
| 14 | FSAFEQTY | 安全库存 | decimal(23,10) | 23 |  |  |
| 15 | FDEMANDQTY | 需求数量 | decimal(23,10) | 23 |  |  |
| 16 | FSUPPLYQTY | 供给数量 | decimal(23,10) | 23 |  |  |
| 17 | FNEEDQTY | 短缺数量 | decimal(23,10) | 23 |  |  |
| 18 | FBASEUNITID | 基本单位 | int | - |  |  |
| 19 | FBASEINVQTY | 基本库存数量 | decimal(23,10) | 23 |  |  |
| 20 | FBASESAFEQTY | 基本安全库存 | decimal(23,10) | 23 |  |  |
| 21 | FBASEDEMANDQTY | 基本需求数量 | decimal(23,10) | 23 |  |  |
| 22 | FBASESUPPLYQTY | 基本供给数量 | decimal(23,10) | 23 |  |  |
| 23 | FBASENEEDQTY | 基本短缺数量 | decimal(23,10) | 23 |  |  |

### 72. `TM_PUR_PLANMATERIAL` — TM_PUR_PLANMATERIAL（商贸需求物料信息）

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 2 | FMATERIALMASTERID | 物料MASTERID | int | - |  |  |
| 3 | FMATERIALNUMBER | 物料编码 | varchar(100) | 100 |  |  |
| 4 | FPURCHASERID | 采购员 | int | - |  |  |
| 5 | FPURCHASEGROUPID | 采购组 | int | - |  |  |
| 6 | FLEADTIME | 提前期 | int | - |  |  |
| 7 | FFIXLEADTIME | 固定提前期 | int | - |  |  |
| 8 | FORDERPOLICY | 批量策略 | varchar(20) | 20 |  |  |
| 9 | FORDERINTERVALTIME | 期间 | int | - |  |  |
| 10 | FORDERINTERVALTIMETYPE | 期间单位 | varchar(20) | 20 |  |  |
| 11 | FUSEORGID | 使用组织 | int | - |  |  |

### 73. `TM_PUR_PLANREQBYDATE` — TM_PUR_PLANREQBYDATE(商贸需求汇总)

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FSTOCKORGID | 组织 | int | - |  |  |
| 3 | FPURCHASERID | 采购员 | int | - |  |  |
| 4 | FPURCHASEGROUPID | 采购组 | int | - |  |  |
| 5 | FNEEDDATE | 需求日期 | datetime | - |  |  |
| 6 | FLEADTIME | 提前期 | int | - |  |  |
| 7 | FPLANPURDATE | 计划采购日期 | datetime | - |  |  |
| 8 | FMATERIALID | 物料ID | int | - |  |  |
| 9 | FMATERIALMASTERID | 物料MASTERID | int | - |  |  |
| 10 | FAUXPROPID | 辅助属性 | int | - |  |  |
| 11 | FUNITID | 单位 | int | - |  |  |
| 12 | FINVQTY | 库存数量 | decimal(23,10) | 23 |  |  |
| 13 | FSAFEQTY | 安全库存 | decimal(23,10) | 23 |  |  |
| 14 | FDEMANDQTY | 需求数量 | decimal(23,10) | 23 |  |  |
| 15 | FSUPPLYQTY | 供给数量 | decimal(23,10) | 23 |  |  |
| 16 | FNEEDQTY | 短缺数量 | decimal(23,10) | 23 |  |  |
| 17 | FBASEUNITID | 基本单位 | int | - |  |  |
| 18 | FBASEINVQTY | 基本单位库存数量 | decimal(23,10) | 23 |  |  |
| 19 | FBASESAFEQTY | 基本单位安全库存 | decimal(23,10) | 23 |  |  |
| 20 | FBASEDEMANDQTY | 基本单位需求数量 | decimal(23,10) | 23 |  |  |
| 21 | FBASESUPPLYQTY | 基本单位供给数量 | decimal(23,10) | 23 |  |  |
| 22 | FBASENEEDQTY | 基本单位短缺数量 | decimal(23,10) | 23 |  |  |
| 23 | FPURCHASEORGID | 采购组织 | int | - |  |  |
| 24 | FREQORGID | 需求组织 | int | - |  |  |

### 74. `TM_PUR_POCHANGE` — TM_PUR_POCHANGE(采购订单变更单临时表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 3 | FROWNO | FROWNO | int | - | ✓ |  |
| 4 | FBILLNO | FBILLNO | nvarchar(100) | 100 | ✓ |  |
| 5 | FNEWQTY | FNEWQTY | decimal(23,10) | 23 | ✓ |  |
| 6 | FCHANGEID | FCHANGEID | int | - | ✓ |  |
| 7 | FCHANGEENTRYID | FCHANGEENTRYID | int | - | ✓ |  |
| 8 | FDATAENTRYINDEX | FDATAENTRYINDEX | int | - | ✓ |  |
| 9 | FNSTOCKBASEQTY | FNSTOCKBASEQTY | decimal(23,10) | 23 | ✓ |  |
| 10 | FCHANGETYPE | FCHANGETYPE | varchar(20) | 20 | ✓ |  |

### 75. `TM_PUR_PRICELISTTABLE` — TM_PUR_PRICELISTTABLE(价目表信息临时表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGUID | FGUID | varchar(36) | 36 | ✓ |  |
| 2 | FSUPPLIERID | FSUPPLIERID | int | - | ✓ |  |
| 3 | FMATERIALID | FMATERIALID | int | - | ✓ |  |
| 4 | FUNITID | FUNITID | int | - | ✓ |  |
| 5 | FPURCHASEUNITID | FPURCHASEUNITID | int | - | ✓ |  |
| 6 | FPRICE | FPRICE | decimal(23,10) | 23 | ✓ |  |
| 7 | FPURCHASEPRICE | FPURCHASEPRICE | decimal(23,10) | 23 | ✓ |  |
| 8 | FEFFECTIVEDATE | FEFFECTIVEDATE | datetime | - |  |  |

### 76. `TM_PUR_UPDATESUB` — TM_PUR_UPDATESUB(采购订单更新委外订单临时表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSUBENTRYID | FSUBENTRYID | int | - | ✓ |  |
| 2 | FPURBILLNO | FPURBILLNO | nvarchar(30) | 30 | ✓ |  |
| 3 | FPURID | FPURID | int | - | ✓ |  |
| 4 | FPURENTRYID | FPURENTRYID | int | - | ✓ |  |
| 5 | FPURENTRYSEQ | FPURENTRYSEQ | int | - | ✓ |  |
| 6 | FPURCHASEORGID | FPURCHASEORGID | int | - | ✓ |  |
| 7 | FSUPPLIERID | FSUPPLIERID | int | - | ✓ |  |
| 8 | FSETTLEORGID | FSETTLEORGID | int | - | ✓ |  |
| 9 | FPENTRYID | FPENTRYID | int | - | ✓ |  |
| 10 | FWIPSTOCKID | FWIPSTOCKID | int | - | ✓ |  |
| 11 | FWIPSTOCKPLACEID | FWIPSTOCKPLACEID | int | - | ✓ |  |

### 77. `TM_PUR_VMIMATERIALFILTER` — TM_PUR_VMIMATERIALFILTER

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCOMSUMORGID | 消耗组织 | int | - | ✓ |  |
| 2 | FCOMSUMMATERIALID | 消耗组织物料 | int | - | ✓ |  |
| 3 | PURORGID | 采购组织 | int | - | ✓ |  |

### 78. `TM_PUR_VMIPURORDERPRICE` — TM_PUR_VMIPURORDERPRICE

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPURCHASEORGID | 采购组织 | int | - | ✓ |  |
| 2 | FSUPPLIERID | 供应商 | int | - | ✓ |  |
| 3 | FMATERIALID | 物料 | int | - | ✓ |  |
| 4 | FAUXPROPID | 辅助属性内码 | int | - | ✓ |  |

### 79. `TM_PUR_VMIRPRICE` — TM_PUR_VMIRPRICE

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPURCHASEORGID | 采购组织 | int | - | ✓ |  |
| 2 | FSUPPLIERID | 供应商 | int | - | ✓ |  |
| 3 | FMATERIALID | 物料 | int | - | ✓ |  |
| 4 | FAUXPROPID | 辅助属性内码 | int | - | ✓ |  |

### 80. `TM_SAL_AVBMATCHEDATA` — TM_SAL_AVBMATCHEDATA(可发量查询临时表)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCHECKBILLID | 源单单据编号 | nvarchar(60) | 60 |  |  |
| 2 | FCHECKBILLSEQ | 源单行号 | int | - |  |  |
| 3 | FSUMBILLID | 待发量统计到的单据编号 | nvarchar(60) | 60 |  |  |
| 4 | FSUMBILLSEQ | 待发量统计到的行号 | int | - |  |  |
| 5 | FMASTERID | 物料内码 | int | - |  |  |
| 6 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 7 | FSTOCKID | 仓库内码 | int | - |  |  |
| 8 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 9 | FBUSTOCKID | 备货仓库 | int | - |  |  |
| 10 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 11 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 12 | FBOMID | BOM内码 | int | - |  |  |
| 13 | FLOT | 批号 | int | - |  |  |
| 14 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 15 | FSUMBASEUNITQTY | 待发数量（基本单位） | decimal(23,10) | 23 |  |  |
| 16 | FBASELOCKQTY | 锁库数量（基本单位） | decimal(23,10) | 23 |  |  |
| 17 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 18 | FSTOCKSTATUSID | 库存状态 | int | - |  |  |
| 19 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 20 | FOWNERID | 货主 | int | - |  |  |
| 21 | FLOTTEXT | 批号文本 | nvarchar(255) | 255 |  |  |

### 81. `TM_SAL_AVBMATCHEINVDATA` — TM_SAL_AVBMATCHEINVDATA(可发量统计匹配的即时库存临时表)

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCHECKBILLID | 匹配单据编号 | nvarchar(60) | 60 |  |  |
| 2 | FCHECKBILLSEQ | 匹配单据行号 | int | - |  |  |
| 3 | FMATERIALID | 物料内码 | int | - |  |  |
| 4 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 5 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 |  |  |
| 6 | FKEEPERID | 保管者 | int | - |  |  |
| 7 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 8 | FOWNERID | 货主 | int | - |  |  |
| 9 | FSTOCKID | 仓库内码 | int | - |  |  |
| 10 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 11 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 12 | FSTOCKSTATUSID | 库存状态 | int | - |  |  |
| 13 | FLOT | 批号 | int | - |  |  |
| 14 | FLOTTEXT | 批号文本 | nvarchar(255) | 255 |  |  |
| 15 | FBOMID | BOM内码 | int | - |  |  |
| 16 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 17 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 18 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 19 | FSUMBASEINVQTY | 即时库存（基本单位） | decimal(23,10) | 23 |  |  |
| 20 | FBASELOCKQTY | 锁库数量（基本单位） | decimal(23,10) | 23 |  |  |

### 82. `TM_SAL_AVBQTYFORSUMMARY` — TM_SAL_AVBQTYFORSUMMARY(可发量查询临时表)

- 字段 **35** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | nvarchar(36) | 36 |  | PK |
| 2 | FMATERIALID | 物料内码 | int | - |  |  |
| 3 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 4 | FBOMID | BOM内码 | int | - |  |  |
| 5 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 6 | FSTOCKID | 仓库内码 | int | - |  |  |
| 7 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 8 | FLOT | 批号 | int | - |  |  |
| 9 | FLOTTEXT | 批号文本 | nvarchar(255) | 255 |  |  |
| 10 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 11 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 12 | FROWNO | 行号 | int | - |  |  |
| 13 | FSTOCKUNITID | 库存基本单位 | int | - |  |  |
| 14 | FQTY | 库存量（主单位） | decimal(23,10) | 23 |  |  |
| 15 | FAVBQTY | 可用量（主单位） | decimal(23,10) | 23 |  |  |
| 16 | FAWAITQTY | 待发量（主单位） | decimal(23,10) | 23 |  |  |
| 17 | FAVAILABLEQTY | 可发量（主单位） | decimal(23,10) | 23 |  |  |
| 18 | FBILLSEQ | 单据行号 | int | - |  |  |
| 19 | FSECUNITID | 辅单位 | int | - |  |  |
| 20 | FSECQTY | 库存量（辅单位） | decimal(23,10) | 23 |  |  |
| 21 | FSECAVBQTY | 可用量（辅单位） | decimal(23,10) | 23 |  |  |
| 22 | FSECAWAITQTY | 待发量（辅单位） | decimal(23,10) | 23 |  |  |
| 23 | FSECAVAILABLEQTY | 可发量（辅单位） | decimal(23,10) | 23 |  |  |
| 24 | FBASEUNITID | 基本单位内码 | int | - |  |  |
| 25 | FBASEQTY | 库存量（基本单位） | decimal(23,10) | 23 |  |  |
| 26 | FBASEAVBQTY | 可用量（基本单位） | decimal(23,10) | 23 |  |  |
| 27 | FBASEAWAITQTY | 待发量（基本单位） | decimal(23,10) | 23 |  |  |
| 28 | FBASEAVAILABLEQTY | 可发量（基本单位） | decimal(23,10) | 23 |  |  |
| 29 | FSTOCKSTATUSID | 库存状态 | int | - |  |  |
| 30 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 31 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 32 | FOWNERID | 货主 | int | - |  |  |
| 33 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 |  |  |
| 34 | FKEEPERID | 保管者 | int | - |  |  |
| 35 | FLOCKQTY | 锁库数量 | decimal(23,10) | 23 |  |  |

### 83. `TM_SAL_AVBSUMDELIVERY` — TM_SAL_AVBSUMDELIVERY(可发量查询临时表)

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMASTERID | 物料内码 | int | - |  |  |
| 2 | FENTRYID | 分录ID | int | - |  | PK |
| 3 | FBILLSEQ | 行号 | int | - |  |  |
| 4 | FSTOCKBASEQTY | 库存数量（基本单位） | decimal(23,10) | 23 |  |  |
| 5 | FBASETRANSFERQTY | 关联调拨数量（基本单位） | decimal(23,10) | 23 |  |  |
| 6 | FSTOCKBASESUMOUTQTY | 累计出库数量（基本单位） | decimal(23,10) | 23 |  |  |
| 7 | FBASELOCKQTY | 锁库数量 | decimal(23,10) | 23 |  |  |
| 8 | FSUMBASEUNITQTY | 待发数量（基本单位） | decimal(23,10) | 23 |  |  |
| 9 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 10 | FSTOCKID | 仓库内码 | int | - |  |  |
| 11 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 12 | FBUSTOCKID | 备货仓库 | int | - |  |  |
| 13 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 14 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 15 | FBOMID | BOM内码 | int | - |  |  |
| 16 | FLOT | 批号 | int | - |  |  |
| 17 | FLOTTEXT | 批号文本 | nvarchar(255) | 255 |  |  |
| 18 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 19 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 20 | FSTOCKSTATUSID | 库存状态 | int | - |  |  |
| 21 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 22 | FOWNERID | 货主 | int | - |  |  |
| 23 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 24 | FID | 单据编号 | nvarchar(60) | 60 |  | PK |

### 84. `TM_SAL_AVBSUMINVENTORY` — TM_SAL_AVBSUMINVENTORY(可发量统计即时库存临时表)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料内码 | int | - |  |  |
| 2 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 3 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 |  |  |
| 4 | FKEEPERID | 保管者 | int | - |  |  |
| 5 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 6 | FOWNERID | 货主 | int | - |  |  |
| 7 | FSTOCKID | 仓库内码 | int | - |  |  |
| 8 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 9 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 10 | FSTOCKSTATUSID | 库存状态 | int | - |  |  |
| 11 | FLOT | 批号 | int | - |  |  |
| 12 | FLOTTEXT | 批号文本 | nvarchar(255) | 255 |  |  |
| 13 | FBOMID | BOM内码 | int | - |  |  |
| 14 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 15 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 16 | FSUMBASEINVQTY | 即时库存（基本单位） | decimal(23,10) | 23 |  |  |
| 17 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 18 | FBASELOCKQTY | 锁库数量（基本单位） | decimal(23,10) | 23 |  |  |

### 85. `TM_SAL_AVBSUMOUTSTOCK` — TM_SAL_AVBSUMOUTSTOCK(可发量查询临时表)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMASTERID | 物料内码 | int | - |  |  |
| 2 | FENTRYID | 分录ID | int | - |  | PK |
| 3 | FBILLSEQ | 行号 | int | - |  |  |
| 4 | FSTOCKBASEQTY | 库存数量（基本单位） | decimal(23,10) | 23 |  |  |
| 5 | FSUMBASEUNITQTY | 待发数量（基本单位） | decimal(23,10) | 23 |  |  |
| 6 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 7 | FSTOCKID | 仓库内码 | int | - |  |  |
| 8 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 9 | FBUSTOCKID | 备货仓库 | int | - |  |  |
| 10 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 11 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 12 | FBOMID | BOM内码 | int | - |  |  |
| 13 | FLOT | 批号 | int | - |  |  |
| 14 | FLOTTEXT | 批号文本 | nvarchar(255) | 255 |  |  |
| 15 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 16 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 17 | FSTOCKSTATUSID | 库存状态 | int | - |  |  |
| 18 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 19 | FOWNERID | 货主 | int | - |  |  |
| 20 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 21 | FID | 单据编号 | nvarchar(60) | 60 |  | PK |

### 86. `TM_SAL_AVBSUMSALEORDER` — TM_SAL_AVBSUMSALEORDER(可发量查询临时表)

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMASTERID | 物料内码 | int | - |  |  |
| 2 | FENTRYID | 分录ID | int | - |  | PK |
| 3 | FBILLSEQ | 行号 | int | - |  |  |
| 4 | FSTOCKBASEQTY | 库存数量（基本单位） | decimal(23,10) | 23 |  |  |
| 5 | FSTOCKBASEREBACKQTY | 退货补货数量（基本单位） | decimal(23,10) | 23 |  |  |
| 6 | FSTOCKBASESTOCKOUTQTY | 累计出库数量（基本单位） | decimal(23,10) | 23 |  |  |
| 7 | FSUMBASEUNITQTY | 待发数量（基本单位） | decimal(23,10) | 23 |  |  |
| 8 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 9 | FSTOCKID | 仓库内码 | int | - |  |  |
| 10 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 11 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 12 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 13 | FBOMID | BOM内码 | int | - |  |  |
| 14 | FLOT | 批号 | int | - |  |  |
| 15 | FLOTTEXT | 批号文本 | nvarchar(255) | 255 |  |  |
| 16 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 17 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 18 | FSTOCKSTATUSID | 库存状态 | int | - |  |  |
| 19 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 20 | FOWNERID | 货主 | int | - |  |  |
| 21 | FID | 单据编号 | nvarchar(60) | 60 |  | PK |
| 22 | FBASETRANSJOINQTY | 关联调拨数量（基本单位） | decimal(23,10) | 23 |  |  |
| 23 | FBASELOCKQTY | 锁库预留数量（基本单位） | decimal(23,10) | 23 |  |  |
| 24 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |

### 87. `TM_SAL_AWAITQTY` — TM_SAL_AWAITQTY(可发量查询临时表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 行号 | int | - |  |  |
| 2 | FMATERIALID | 物料内码 | int | - |  |  |
| 3 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 4 | FBOMID | BOM内码 | int | - |  |  |
| 5 | FSTOCKID | 仓库内码 | int | - |  |  |
| 6 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 7 | FLOT | 批号 | int | - |  |  |
| 8 | FSTOCKSTATUSID | 库存状态 | int | - |  |  |
| 9 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 10 | FOWNERID | 货主 | int | - |  |  |
| 11 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 |  |  |
| 12 | FKEEPERID | 保管者 | int | - |  |  |
| 13 | FBASEAWAITQTY | 待发数量（基本单位） | decimal(23,10) | 23 |  |  |
| 14 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 15 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 16 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 17 | FSTOCKORGID | 库存组织 | int | - |  |  |

### 88. `TM_SAL_AWAITQTYFORSUMMARY` — TM_SAL_AWAITQTYFORSUMMARY(可发量查询临时表)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料内码 | int | - |  |  |
| 2 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 3 | FBOMID | BOM内码 | int | - |  |  |
| 4 | FSTOCKID | 仓库内码 | int | - |  |  |
| 5 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 6 | FLOT | 批号 | int | - |  |  |
| 7 | FSTOCKSTATUSID | 库存状态 | int | - |  |  |
| 8 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 9 | FOWNERID | 货主 | int | - |  |  |
| 10 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 |  |  |
| 11 | FKEEPERID | 保管者 | int | - |  |  |
| 12 | FBASEAWAITQTY | 待发数量（基本单位） | decimal(23,10) | 23 |  |  |
| 13 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 14 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 15 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 16 | FSTOCKORGID | 库存组织 | int | - |  |  |

### 89. `TM_SAL_CONVERTDEFSTOCK` — TM_SAL_CONVERTDEFSTOCK

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSID | 源单行Id | int | - | ✓ |  |
| 2 | FStockOrgId | 库存组织Id | int | - | ✓ |  |

### 90. `TM_SAL_CusArrRatePOTTMP` — TM_SAL_CusArrRatePOTTMP（客户发货及时率出库为准）

- 字段 **52** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSaleOrgId | 销售组织 | int | - |  |  |
| 2 | FSaleOrgNumber | 销售组织序号 | nvarchar(100) | 100 |  |  |
| 3 | FSALEOrgNAME | 销售组织名称 | nvarchar(255) | 255 |  |  |
| 4 | FCUSTID | 客户id | int | - |  |  |
| 5 | FCUSTNUMBER | 客户序号 | nvarchar(100) | 100 |  |  |
| 6 | FCUSTNAME | 客户名称 | nvarchar(255) | 255 |  |  |
| 7 | FMATERIALID | 物料编码 | int | - |  |  |
| 8 | FMATERIALNUMBER | 物料序号 | nvarchar(100) | 100 |  |  |
| 9 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 10 | FUOM | 规格型号 | nvarchar(255) | 255 |  |  |
| 11 | FFLEX | 辅助属性 | nvarchar(255) | 255 |  |  |
| 12 | FCATEGORYID | 业务类型 | nvarchar(255) | 255 |  |  |
| 13 | FMATERIALGROUP | 物料分组 | nvarchar(100) | 100 |  |  |
| 14 | FStockCategory | 库存类别 | nvarchar(255) | 255 |  |  |
| 15 | FUnitId | 销售单位 | nvarchar(255) | 255 |  |  |
| 16 | FFLEXVALUE | 辅助字段 | nvarchar(255) | 255 |  |  |
| 17 | FDUEORDERBATNUMQTY | 到期订单批数 | decimal | - |  |  |
| 18 | FLATEDELBATNUMQTY | 逾期发货批数 | decimal | - |  |  |
| 19 | FONTIMEDELBATNUMQTY | 准时发货批数 | decimal | - |  |  |
| 20 | FDUEORDERNUMQTY | 到期订单数量 | decimal | - |  |  |
| 21 | FLATEDELNUMQTY | 逾期交货数量 | decimal | - |  |  |
| 22 | FONTIMEDELNUMQTY | 准时交货数量 | decimal | - |  |  |
| 23 | FTimelyDelRate | 交货及时率 | nvarchar(100) | 100 |  |  |
| 24 | fentryid | 订单实体id | int | - |  |  |
| 25 | FNBASEUNITQTY | 发货数量 | decimal | - |  |  |
| 26 | FNoteBILLNO | 发货单编号 | nvarchar(30) | 30 |  |  |
| 27 | FNoteDATE | 发货日期 | datetime | - |  |  |
| 28 | FOutDate | 出库日期 | datetime | - |  |  |
| 29 | FOutBILLNO | 出库单编号 | nvarchar(30) | 30 |  |  |
| 30 | FBASEUNITQTY | 出库数量 | decimal | - |  |  |
| 31 | FDOCUMENTSTATUS | 订单状态 | nvarchar(100) | 100 |  |  |
| 32 | FBILLNO | 订单编号 | nvarchar(30) | 30 |  |  |
| 33 | FPLANDELIVERYDATE | 订单计划发货日期 | datetime | - |  |  |
| 34 | Fisplan | 是否执行计划 | int | - |  |  |
| 35 | Fsortnum | 小计排序用 | decimal | - |  |  |
| 36 | FsaleURNom | 订单数量 | decimal | - |  |  |
| 37 | FDate | 订单日期 | datetime | - |  |  |
| 38 | FCusMatId | 客户物料id | nvarchar(30) | 30 |  |  |
| 39 | FCusMatName | 客户物料名称 | nvarchar(80) | 80 |  |  |
| 40 | FDelDate | 要货日期 | datetime | - |  |  |
| 41 | FPDOCUMENTSTATUS | 手动关闭状态 | nvarchar(100) | 100 |  |  |
| 42 | FBASEUNITID | 基本销售单位 | nvarchar(255) | 255 |  |  |
| 43 | FOrderQty | 要货数量 | decimal | - |  |  |
| 44 | FTRANSPORTLEADTIME | 运输提前期 | int | - |  |  |
| 45 | FDelNumQty | 已出数量 | decimal | - |  |  |
| 46 | FAwaitQty | 未出数量 | decimal | - |  |  |
| 47 | FLateTime | 逾期天数 | int | - |  |  |
| 48 | FSaleId | 销售员编码 | nvarchar(80) | 80 |  |  |
| 49 | FSaleName | 销售员名称 | nvarchar(255) | 255 |  |  |
| 50 | FFLEXValues | 辅助属性值 | nvarchar(255) | 255 |  |  |
| 51 | FSEQ | 订单行号 | int | - |  |  |
| 52 | FWRITESEQ | 小计标识 | int | - |  |  |

### 91. `TM_SAL_CusArrRateadMP` — TM_SAL_CusArrRateadMP（客户发货及时率）

- 字段 **52** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSaleOrgId | 销售组织 | int | - |  |  |
| 2 | FSaleOrgNumber | 销售组织序号 | nvarchar(100) | 100 |  |  |
| 3 | FSALEOrgNAME | 销售组织名称 | nvarchar(255) | 255 |  |  |
| 4 | FCUSTID | 客户id | int | - |  |  |
| 5 | FCUSTNUMBER | 客户序号 | nvarchar(100) | 100 |  |  |
| 6 | FCUSTNAME | 客户名称 | nvarchar(255) | 255 |  |  |
| 7 | FMATERIALID | 物料编码 | int | - |  |  |
| 8 | FMATERIALNUMBER | 物料序号 | nvarchar(100) | 100 |  |  |
| 9 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 10 | FUOM | 规格型号 | nvarchar(255) | 255 |  |  |
| 11 | FFLEX | 辅助属性 | nvarchar(255) | 255 |  |  |
| 12 | FCATEGORYID | 业务类型 | nvarchar(255) | 255 |  |  |
| 13 | FMATERIALGROUP | 物料分组 | nvarchar(100) | 100 |  |  |
| 14 | FStockCategory | 库存类别 | nvarchar(255) | 255 |  |  |
| 15 | FUnitId | 销售单位 | nvarchar(255) | 255 |  |  |
| 16 | FFLEXVALUE | 辅助字段 | nvarchar(255) | 255 |  |  |
| 17 | FDUEORDERBATNUMQTY | 到期订单批数 | decimal | - |  |  |
| 18 | FLATEDELBATNUMQTY | 逾期发货批数 | decimal | - |  |  |
| 19 | FONTIMEDELBATNUMQTY | 准时发货批数 | decimal | - |  |  |
| 20 | FDUEORDERNUMQTY | 到期订单数量 | decimal | - |  |  |
| 21 | FLATEDELNUMQTY | 逾期交货数量 | decimal | - |  |  |
| 22 | FONTIMEDELNUMQTY | 准时交货数量 | decimal | - |  |  |
| 23 | FTimelyDelRate | 交货及时率 | nvarchar(100) | 100 |  |  |
| 24 | fentryid | 订单实体id | int | - |  |  |
| 25 | FNBASEUNITQTY | 发货数量 | decimal | - |  |  |
| 26 | FNoteBILLNO | 发货单编号 | nvarchar(30) | 30 |  |  |
| 27 | FNoteDATE | 发货日期 | datetime | - |  |  |
| 28 | FOutDate | 出库日期 | datetime | - |  |  |
| 29 | FOutBILLNO | 出库单编号 | nvarchar(30) | 30 |  |  |
| 30 | FBASEUNITQTY | 出库数量 | decimal | - |  |  |
| 31 | FDOCUMENTSTATUS | 订单状态 | nvarchar(100) | 100 |  |  |
| 32 | FBILLNO | 订单编号 | nvarchar(30) | 30 |  |  |
| 33 | FPLANDELIVERYDATE | 订单计划发货日期 | datetime | - |  |  |
| 34 | Fisplan | 是否执行计划 | int | - |  |  |
| 35 | Fsortnum | 小计排序用 | decimal | - |  |  |
| 36 | FsaleURNom | 订单数量 | decimal | - |  |  |
| 37 | FDate | 订单日期 | datetime | - |  |  |
| 38 | FCusMatId | 客户物料id | nvarchar(30) | 30 |  |  |
| 39 | FCusMatName | 客户物料名称 | nvarchar(80) | 80 |  |  |
| 40 | FDelDate | 要货日期 | datetime | - |  |  |
| 41 | FPDOCUMENTSTATUS | 手动关闭状态 | nvarchar(100) | 100 |  |  |
| 42 | FBASEUNITID | 基本销售单位 | nvarchar(255) | 255 |  |  |
| 43 | FOrderQty | 要货数量 | decimal | - |  |  |
| 44 | FTRANSPORTLEADTIME | 运输提前期 | int | - |  |  |
| 45 | FDelNumQty | 已出数量 | decimal | - |  |  |
| 46 | FAwaitQty | 未出数量 | decimal | - |  |  |
| 47 | FLateTime | 逾期天数 | int | - |  |  |
| 48 | FSaleId | 销售员编码 | nvarchar(80) | 80 |  |  |
| 49 | FSaleName | 销售员名称 | nvarchar(255) | 255 |  |  |
| 50 | FFLEXValues | 辅助属性值 | nvarchar(255) | 255 |  |  |
| 51 | FSEQ | 订单行号 | int | - |  |  |
| 52 | FWRITESEQ | 小计标识 | int | - |  |  |

### 92. `TM_SAL_EXPDETAIL` — TM_SAL_EXPDETAIL

- 字段 **44** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FType | 统计类型 | varchar(5) | 5 |  |  |
| 2 | FDocumentStatus | 单据状态 | char(1) | 1 |  |  |
| 3 | FBILLNAME | 来源单据 | varchar(36) | 36 | ✓ |  |
| 4 | FBILLNO | 单据编号 | varchar(36) | 36 | ✓ |  |
| 5 | FBILLID | 单据主键 | int | - | ✓ |  |
| 6 | FBILLENTRYID | 分录主键 | int | - | ✓ |  |
| 7 | FBILLSEQ | 行号 | int | - | ✓ |  |
| 8 | FStockOrgId | 库存组织内码 | int | - | ✓ |  |
| 9 | FMASTERID | 物料内码 | int | - | ✓ |  |
| 10 | FStockId | 仓库内码 | int | - | ✓ |  |
| 11 | FOwnerTypeId | 货主类型 | varchar(36) | 36 | ✓ |  |
| 12 | FKeeperTypeId | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 13 | FKeeperId | 保管者内码 | int | - | ✓ |  |
| 14 | FOwnerId | 货主内码 | int | - | ✓ |  |
| 15 | FStockLocId | 仓位内码 | int | - | ✓ |  |
| 16 | FAuxPropId | 辅助属性内码 | int | - | ✓ |  |
| 17 | FStockStatusId | 库存状态 | int | - | ✓ |  |
| 18 | FLot | 批号 | int | - | ✓ |  |
| 19 | FBomId | BOM单内码 | int | - | ✓ |  |
| 20 | FMtoNo | 计划跟踪号 | nvarchar(255) | 255 | ✓ |  |
| 21 | FLot_Text | 批号文本 | nvarchar(255) | 255 | ✓ |  |
| 22 | FProduceDate | 生产日期 | datetime | - |  |  |
| 23 | FExpiryDate | 有效期至 | datetime | - |  |  |
| 24 | FBaseUnitid | 基本计量单位内码 | int | - | ✓ |  |
| 25 | FROWBASESUM | 行汇总(基本) | decimal(23,10) | 23 | ✓ |  |
| 26 | FStockBaseQty | 库存量(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 27 | FWRITEBACKQTY1 | 下游反写数量1(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 28 | FWRITEBACKQTY2 | 下游反写数量2(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 29 | FWRITEBACKQTY3 | 下游反写数量3(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 30 | FWRITEBACKQTY4 | 下游反写数量4(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 31 | FWRITEBACKQTY5 | 下游反写数量5(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 32 | FWRITEBACKQTY6 | 下游反写数量6(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 33 | FSTOCKUNITID | 库存单位内码 | int | - | ✓ |  |
| 34 | FROWSTOCKSUM | 行汇总(库存) | decimal(23,10) | 23 | ✓ |  |
| 35 | FStockQty | 库存量(库存) | decimal(23,10) | 23 | ✓ |  |
| 36 | FWRITEBACKSTOCKQTY1 | 下游反写数量1(库存) | decimal(23,10) | 23 | ✓ |  |
| 37 | FWRITEBACKSTOCKQTY2 | 下游反写数量2(库存) | decimal(23,10) | 23 | ✓ |  |
| 38 | FWRITEBACKSTOCKQTY3 | 下游反写数量3(库存) | decimal(23,10) | 23 | ✓ |  |
| 39 | FWRITEBACKSTOCKQTY4 | 下游反写数量4(库存) | decimal(23,10) | 23 | ✓ |  |
| 40 | FWRITEBACKSTOCKQTY5 | 下游反写数量5(库存) | decimal(23,10) | 23 | ✓ |  |
| 41 | FWRITEBACKSTOCKQTY6 | 下游反写数量6(库存) | decimal(23,10) | 23 | ✓ |  |
| 42 | FQUERYID | 查询标识 | varchar(36) | 36 | ✓ |  |
| 43 | FIsDuplicate | 是否重复 | char(1) | 1 | ✓ |  |
| 44 | FQUERYTIMESTAMP | 查询时间戳 | datetime | - |  |  |

### 93. `TM_SAL_EXPQTY` — TM_SAL_EXPQTY(预计量临时表)

- 字段 **48** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 行号 | int | - |  |  |
| 2 | FTYPE | 统计类型 | varchar(10) | 10 |  |  |
| 3 | FTABLENAME | 所在表名 | varchar(36) | 36 |  |  |
| 4 | FBILLNAME | 单据标识 | varchar(36) | 36 |  |  |
| 5 | FBILLNO | 单据编号 | varchar(36) | 36 |  |  |
| 6 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 7 | FSRCBILLNO | 源单编号 | varchar(36) | 36 |  |  |
| 8 | FSOENTRYID | 订单分录 | int | - |  |  |
| 9 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 10 | FID | 单据内码 | int | - |  | PK |
| 11 | FENTRYID | 分录内码 | int | - |  | PK |
| 12 | FBILLSEQ | 分录行号 | int | - |  |  |
| 13 | FMASTERID | 物料内码 | int | - |  |  |
| 14 | FBASEUNITID | 基本计量单位 | int | - |  |  |
| 15 | FSTOCKBASEQTY | 库存基本数量 | decimal(23,10) | 23 |  |  |
| 16 | FLockBaseQty | 锁库预留(基本) | decimal(23,10) | 23 | ✓ |  |
| 17 | FWRITEBACKQTY1 | 下游数量反写字段1 | decimal(23,10) | 23 |  |  |
| 18 | FWRITEBACKQTY2 | 下游数量反写字段2 | decimal(23,10) | 23 |  |  |
| 19 | FWRITEBACKQTY3 | 下游数量反写字段3 | decimal(23,10) | 23 |  |  |
| 20 | FWRITEBACKQTY4 | 下游数量反写字段4 | decimal(23,10) | 23 |  |  |
| 21 | FWRITEBACKQTY5 | 下游数量反写字段5 | decimal(23,10) | 23 |  |  |
| 22 | FWRITEBACKQTY6 | 下游数量反写字段6 | decimal(23,10) | 23 |  |  |
| 23 | FSTOCKUNITID | 库存单位内码 | int | - | ✓ |  |
| 24 | FStockQty | 库存量(库存) | decimal(23,10) | 23 | ✓ |  |
| 25 | FLockStockQty | 锁库预留(库存) | decimal(23,10) | 23 | ✓ |  |
| 26 | FWRITEBACKSTOCKQTY1 | 下游反写数量1(库存) | decimal(23,10) | 23 | ✓ |  |
| 27 | FWRITEBACKSTOCKQTY2 | 下游反写数量2(库存) | decimal(23,10) | 23 | ✓ |  |
| 28 | FWRITEBACKSTOCKQTY3 | 下游反写数量3(库存) | decimal(23,10) | 23 | ✓ |  |
| 29 | FWRITEBACKSTOCKQTY4 | 下游反写数量4(库存) | decimal(23,10) | 23 | ✓ |  |
| 30 | FWRITEBACKSTOCKQTY5 | 下游反写数量5(库存) | decimal(23,10) | 23 | ✓ |  |
| 31 | FWRITEBACKSTOCKQTY6 | 下游反写数量6(库存) | decimal(23,10) | 23 | ✓ |  |
| 32 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 33 | FSTOCKID | 仓库内码 | int | - |  |  |
| 34 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 35 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 36 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 37 | FBOMID | BOM内码 | int | - |  |  |
| 38 | FLOT | 批号 | int | - |  |  |
| 39 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 |  |  |
| 40 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 41 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 42 | FSTOCKSTATUSID | 库存状态 | int | - |  |  |
| 43 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 44 | FOWNERID | 货主 | int | - |  |  |
| 45 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 |  |  |
| 46 | FKEEPERID | 保管者 | int | - |  |  |
| 47 | FISDUPLICATE | 是否重复 | char(1) | 1 |  |  |
| 48 | FISINVALID | 是否无效 | char(1) | 1 |  |  |

### 94. `TM_SAL_EXPQTYFORCHECK` — TM_SAL_EXPQTYFORCHECK(可发量校验临时表)

- 字段 **28** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FROWNO | 自增行号 | int | - | ✓ |  |
| 2 | FENTRYID | 分录主键 | int | - |  | PK |
| 3 | FBILLNO | 单据编号 | nvarchar(36) | 36 |  |  |
| 4 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 5 | FMASTERID | 物料内码 | int | - |  |  |
| 6 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 7 | FBOMID | BOM内码 | int | - |  |  |
| 8 | FSTOCKID | 仓库内码 | int | - |  |  |
| 9 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 10 | FLOT | 批号 | int | - |  |  |
| 11 | FSTOCKSTATUSID | 库存状态 | int | - |  |  |
| 12 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 13 | FOWNERID | 货主 | int | - |  |  |
| 14 | FINVBASEQTY | 即时库存基本单位数量 | decimal(23,10) | 23 |  |  |
| 15 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 16 | FBILLSEQ | 单据行号 | int | - |  |  |
| 17 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 18 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 |  |  |
| 19 | FBASEUNITQTY | 单据基本单位数量 | decimal(23,10) | 23 |  |  |
| 20 | FLOCKBASEQTY | 锁库基本单位数量 | decimal(23,10) | 23 |  |  |
| 21 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 |  |  |
| 22 | FKEEPERID | 保管者 | int | - |  |  |
| 23 | FAWAITOUTBASEQTY | 预计出基本单位数量 | decimal(23,10) | 23 |  |  |
| 24 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 25 | FSTOCKUNITID | 库存单位 | int | - |  |  |
| 26 | FBASEUNITID | 基本计量单位 | int | - |  |  |
| 27 | FAVBBASEQTY | 可发量基本单位数量 | decimal(23,10) | 23 |  |  |
| 28 | FAWAITINBASEQTY | 预计入基本单位数量 | decimal(23,10) | 23 |  |  |

### 95. `TM_SAL_EXPQTYFORFLOW` — TM_SAL_EXPQTYFORFLOW(预计量流程数据)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSID | 来源EntryID | int | - |  |  |
| 2 | FSTABLENAME | 来源表名 | VARCHAR(36) | 36 |  |  |
| 3 | FTID | 目标EntryId | int | - |  |  |
| 4 | FTTABLENAME | 目标表名 | VARCHAR(36) | 36 |  |  |
| 5 | FFIRSTNODE | 是否根节点 | char(1) | 1 |  |  |

### 96. `TM_SAL_GETNEWOUTORINPRICE` — TM_SAL_GETNEWOUTORINPRICE（获取物料最新出库价/最新入库价集合）

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 2 | FDATE | 日期 | varchar(36) | 36 |  |  |
| 3 | FMATERIALID | 物料 | int | - |  |  |
| 4 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 5 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 6 | FOWNERID | 货主 | int | - |  |  |
| 7 | FAUXPROPID | 辅助属性 | int | - |  |  |
| 8 | FLOT | 批号 | int | - |  |  |
| 9 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 |  |  |

### 97. `TM_SAL_GETNEWOUTORINPRICEF` — TM_SAL_GETNEWOUTORINPRICEF（获取物料最新出库价/最新入库价集合）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FKEY | 主键 | int | - | ✓ |  |
| 2 | FPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 3 | FDATE | 日期 | varchar(36) | 36 |  |  |
| 4 | FMATERIALID | 物料 | int | - |  |  |
| 5 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 6 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 7 | FOWNERID | 货主 | int | - |  |  |
| 8 | FAUXPROPID | 辅助属性 | int | - |  |  |
| 9 | FLOT | 批号 | int | - |  |  |
| 10 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 |  |  |

### 98. `TM_SAL_GETNEWOUTORINPRICER` — TM_SAL_GETNEWOUTORINPRICER（获取物料最新出库价/最新入库价集合）

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FKEY | 主键 | varchar(36) | 36 |  |  |
| 2 | FPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 3 | FMATERIALID | 物料 | int | - |  |  |
| 4 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 5 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 6 | FOWNERID | 货主 | int | - |  |  |
| 7 | FAUXPROPID | 辅助属性 | int | - |  |  |
| 8 | FLOT | 批号 | int | - |  |  |
| 9 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 |  |  |

### 99. `TM_SAL_GETRELATCODEBYCUST` — TM_SAL_GETRELATCODEBYCUST（根据客户获取物料对应编码）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 序号 | int | - | ✓ |  |
| 2 | FMATERIALID | 物料内码 | int | - | ✓ |  |

### 100. `TM_SAL_GETSALDEVNOTICEQRYQTY` — TM_SAL_GETSALDEVNOTICEQRYQTY(获取发货通知单的查询数量)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料 | int | - | ✓ |  |
| 2 | FStockID | 仓库 | int | - | ✓ |  |
| 3 | FSTOCKPLACEID | 仓位 | int | - | ✓ |  |
| 4 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 5 | FLOT | 批号 | int | - | ✓ |  |
| 6 | FPRODUCTDATE | 生产日期 | datetime | - |  |  |
| 7 | FVALIDATETO | 有效期至 | datetime | - |  |  |

### 101. `TM_SAL_INVMAPPING` — TM_SAL_INVMAPPING(可发量查询临时表)

- 字段 **25** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | nvarchar(36) | 36 |  | PK |
| 2 | FMATERIALID | 物料内码 | int | - |  |  |
| 3 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 4 | FBOMID | BOM内码 | int | - |  |  |
| 5 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 6 | FSTOCKID | 仓库内码 | int | - |  |  |
| 7 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 8 | FLOT | 批号 | int | - |  |  |
| 9 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 10 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 11 | FSTOCKUNITID | 库存单位内码 | int | - |  |  |
| 12 | FQTY | 库存量（主单位） | decimal(23,10) | 23 |  |  |
| 13 | FAVBQTY | 可用量（主单位） | decimal(23,10) | 23 |  |  |
| 14 | FSECUNITID | 辅助单位内码 | int | - |  |  |
| 15 | FSECQTY | 库存量（辅单位） | decimal(23,10) | 23 |  |  |
| 16 | FSECAVBQTY | 可用量（辅单位） | decimal(23,10) | 23 |  |  |
| 17 | FBASEUNITID | 基本单位内码 | int | - |  |  |
| 18 | FBASEQTY | 库存量（基本单位） | decimal(23,10) | 23 |  |  |
| 19 | FBASEAVBQTY | 可用量（基本单位） | decimal(23,10) | 23 |  |  |
| 20 | FSTOCKSTATUSID | 库存状态 | int | - |  |  |
| 21 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 22 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 23 | FOWNERID | 货主 | int | - |  |  |
| 24 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 |  |  |
| 25 | FKEEPERID | 保管者 | int | - |  |  |

### 102. `TM_SAL_MSOLinkData` — TM_SAL_MSOLinkData（销售订单跟踪流程表）

- 字段 **37** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FENTRYID | int | - |  | PK |
| 2 | FINSTANCEID | 流程标识 | nvarchar(50) | 50 |  |  |
| 3 | FMATERIALID | 物料ID | int | - |  |  |
| 4 | FSOQTY | 销售数量 | DECIMAL(23,10) | 23 |  |  |
| 5 | FSOUNITID | 销售单位 | int | - |  |  |
| 6 | FSOPRICEQTY | 计价数量 | DECIMAL(23,10) | 23 |  |  |
| 7 | FSOPRICEUNITID | 计价单位 | int | - |  |  |
| 8 | FSOTAXPRICE | 含税单价 | DECIMAL(23,10) | 23 |  |  |
| 9 | FSOBASEQTY | 销售基本数量 | DECIMAL(23,10) | 23 |  |  |
| 10 | FSOBASEUNITID | 销售基本单位 | int | - |  |  |
| 11 | FSOMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 12 | FSOSPECIFICATION | 规格型号 | nvarchar(255) | 255 |  |  |
| 13 | FPOQTY | 采购数量 | DECIMAL(23,10) | 23 |  |  |
| 14 | FPOUNITID | 采购单位 | int | - |  |  |
| 15 | FPOBASEQTY | 采购基本数量 | DECIMAL(23,10) | 23 |  |  |
| 16 | FPOBASEUNITID | 采购基本单位 | int | - |  |  |
| 17 | FPOINSTKQTY | 采购入库数量 | DECIMAL(23,10) | 23 |  |  |
| 18 | FPOINSTKUNITID | 采购入库单位 | int | - |  |  |
| 19 | FPOINSTKBASEQTY | 采购入库基本数量 | DECIMAL(23,10) | 23 |  |  |
| 20 | FPOINSTKBASEUNITID | 采购入库基本单位 | int | - |  |  |
| 21 | FMOQTY | 生产数量 | DECIMAL(23,10) | 23 |  |  |
| 22 | FMOUNITID | 生产单位 | int | - |  |  |
| 23 | FMOBASEQTY | 生产基本数量 | DECIMAL(23,10) | 23 |  |  |
| 24 | FMOBASEUNITID | 生产基本单位 | int | - |  |  |
| 25 | FMOINSTKQTY | 生产入库数量 | DECIMAL(23,10) | 23 |  |  |
| 26 | FMOINSTKUNITID | 生产入库单位 | int | - |  |  |
| 27 | FMOINSTKBASEQTY | 生产入库基本数量 | DECIMAL(23,10) | 23 |  |  |
| 28 | FMOINSTKBASEUNITID | 生产入库基本单位 | int | - |  |  |
| 29 | FOUTSTKQTY | 销售出库数量 | DECIMAL(23,10) | 23 |  |  |
| 30 | FOUTSTKUNITID | 销售出库单位 | int | - |  |  |
| 31 | FOUTSTKBASEQTY | 销售出库基本数量 | DECIMAL(23,10) | 23 |  |  |
| 32 | FOUTSTKBASEUNITID | 销售出库基本单位 | int | - |  |  |
| 33 | FRETURNQTY | 销售退货数量 | DECIMAL(23,10) | 23 |  |  |
| 34 | FRETURNUNITID | 销售退货单位 | int | - |  |  |
| 35 | FRETURNBASEQTY | 销售退货基本数量 | DECIMAL(23,10) | 23 |  |  |
| 36 | FRETURNBASEUNITID | 销售退货基本单位 | int | - |  |  |
| 37 | FSOSIGNQTY | 签核数量 | DECIMAL(23,10) | 23 |  |  |

### 103. `TM_SAL_PRICELISTENTRYCHECK` — TM_SAL_PRICELISTENTRYCHECK (价目表检查中间临时表)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FPRICELISTID | 价目表内码 | int | - | ✓ |  |
| 3 | FID | 当前单据内码 | int | - | ✓ | PK |
| 4 | FSEQ | 行号 | int | - | ✓ |  |
| 5 | FPRICEOBJECT | 价目对象 | varchar(20) | 20 | ✓ |  |
| 6 | FMATERIALID | 物料 | int | - | ✓ |  |
| 7 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 8 | FTOQTY | 至 | decimal(23,10) | 23 | ✓ |  |
| 9 | FEFFECTIVEDATE | 生效日期 | datetime | - |  |  |
| 10 | FEXPRIYDATE | 终止日期 | datetime | - |  |  |
| 11 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 12 | FUNITID | 单位 | int | - | ✓ |  |
| 13 | FBOMID | BOM版本 | int | - | ✓ |  |
| 14 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 | ✓ |  |
| 15 | FDEFBASEDATAO | 自定义基础资料1 | varchar(36) | 36 | ✓ |  |
| 16 | FDEFBASEDATAT | 自定义基础资料2 | varchar(36) | 36 | ✓ |  |
| 17 | FDEFASSISTANTO | 自定义辅助资料1 | varchar(36) | 36 | ✓ |  |
| 18 | FDEFASSISTANTT | 自定义辅助资料2 | varchar(36) | 36 | ✓ |  |
| 19 | FDEFTEXTO | 自定义文本1 | nvarchar(255) | 255 | ✓ |  |
| 20 | FDEFTEXTT | 自定义文本2 | nvarchar(255) | 255 | ✓ |  |
| 21 | FMATERIALGROUPID | 物料分组 | int | - | ✓ |  |
| 22 | FDATAINDEX | 数据包索引号 | int | - | ✓ |  |

### 104. `TM_SAL_SIMULATEPRODUCT` — TM_SAL_SIMULATEPRODUCT(模拟报价用产品表)

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FPRODUCTID | 产品ID | int | - |  |  |
| 3 | FAUXPROPID | 辅助属性 | int | - |  |  |
| 4 | FBOMID | BOMID | int | - |  |  |
| 5 | FUNITID | 单位 | int | - |  |  |
| 6 | FQTY | 数量 | decimal(23,10) | 23 |  |  |
| 7 | FPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 8 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 |  |  |
| 9 | FRAWCOST | 材料成本 | decimal(23,10) | 23 |  |  |
| 10 | FSUBEXPENSE | 委外成本 | decimal(23,10) | 23 |  |  |
| 11 | FMANUFACTUREEXPENSE | 制造费用 | decimal(23,10) | 23 |  |  |
| 12 | FLABOREXPENSE | 人工费用 | decimal(23,10) | 23 |  |  |
| 13 | FPRICEAMOUNT | 单件费用 | decimal(23,10) | 23 |  |  |
| 14 | FCUSTOMEXPENSE | 自定义费用 | decimal(23,10) | 23 |  |  |
| 15 | FQUOTECOST | 报价成本 | decimal(23,10) | 23 |  |  |
| 16 | FCOSTUPRATE | 成本上浮率 | decimal(23,10) | 23 |  |  |
| 17 | FTAXRATE | 税率 | decimal(23,10) | 23 |  |  |
| 18 | FNOCOSTEXPENSE | 不分摊成本费用 | decimal(23,10) | 23 |  |  |
| 19 | FROWINDEX | 行号 | int | - |  |  |
| 20 | FPRODUCTMASTERID | 产品masterId | int | - |  |  |
| 21 | FBASEUNITID | 基本单位 | int | - |  |  |
| 22 | FPRICEUNITID | 计价单位 | int | - |  |  |
| 23 | FPRICEUNITQTY | 计价单位数量 | decimal(23,10) | 23 |  |  |

### 105. `TM_SAL_SIMULATERAWDETAIL` — TM_SAL_SIMULATERAWDETAIL(模拟报价材料明细)

- 字段 **70** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGID | 主键 | varchar(36) | 36 |  |  |
| 2 | FENTRYID | 分录主键 | varchar(36) | 36 | ✓ | PK |
| 3 | FPRODUCTID | 产品ID | int | - |  |  |
| 4 | FBOMENTRYID | BOM子项ID | int | - |  |  |
| 5 | FMATERIALID | 物料ID | int | - |  |  |
| 6 | FMATERIALMASTERID | 物料MID | int | - |  |  |
| 7 | FAUXPROPID | 辅助属性 | int | - |  |  |
| 8 | FLEVEL | 级数 | int | - |  |  |
| 9 | FUNITID | 单位 | int | - |  |  |
| 10 | FERPCLSID | 物料属性 | varchar(20) | 20 |  |  |
| 11 | FMATBOMID | 物料BOM | int | - |  |  |
| 12 | FBOMBOMID | BOM上的物料BOM | int | - |  |  |
| 13 | FQTY | 数量 | decimal(23,10) | 23 |  |  |
| 14 | FRAWPRICESOURCE | 材料价来源 | varchar(20) | 20 |  |  |
| 15 | FRAWPRICE | 材料价 | decimal(23,10) | 23 |  |  |
| 16 | FRAWAMOUNT | 材料金额 | decimal(23,10) | 23 |  |  |
| 17 | FRAWSRCPRICE | 原币材料价 | decimal(23,10) | 23 |  |  |
| 18 | FRAWSRCCURRENCYID | 材料价币别 | int | - |  |  |
| 19 | FREFPRICE | 材料参考价 | decimal(23,10) | 23 |  |  |
| 20 | FREFPRICESOURCE | 参考价来源 | varchar(20) | 20 |  |  |
| 21 | FREFSRCPRICE | 参考价 | decimal(23,10) | 23 |  |  |
| 22 | FREFSRCCURRENCYID | 参考价币别 | int | - |  |  |
| 23 | FSUBEXPENSE | 委外费用 | decimal(23,10) | 23 |  |  |
| 24 | FSUBEXPSOURCE | 委外费用来源 | varchar(20) | 20 |  |  |
| 25 | FSUBREFEXPENSE | 委外参考费用 | decimal(23,10) | 23 |  |  |
| 26 | FSUBREFEXPSOURCE | 委外参考费来源 | varchar(20) | 20 |  |  |
| 27 | FSUBSRCEXPENSE | 委外费用原 | decimal(23,10) | 23 |  |  |
| 28 | FSUBSRCCURRENCYID | 委外费用币别 | int | - |  |  |
| 29 | FSUBSRCREFEXPENSE | 委外参考费用原 | decimal(23,10) | 23 |  |  |
| 30 | FSUBSRCREFCURRENCYID | 委外参考费用币别 | int | - |  |  |
| 31 | FSUBAMOUNT | 委外金额 | decimal(23,10) | 23 |  |  |
| 32 | FSTDLABORTIME | 人工 | decimal(23,10) | 23 |  |  |
| 33 | FSTDWAGE | 人工费 | decimal(23,10) | 23 |  |  |
| 34 | FVFO | 制造费 | decimal(23,10) | 23 |  |  |
| 35 | FPCSPRICE | 单件价 | decimal(23,10) | 23 |  |  |
| 36 | FLABOREXPENSE | 人工费用 | decimal(23,10) | 23 |  |  |
| 37 | FMANUFACTUREEXPENSE | 制造费用 | decimal(23,10) | 23 |  |  |
| 38 | FPCSAMOUNT | 单件金额 | decimal(23,10) | 23 |  |  |
| 39 | FEXPCURRENCYID | 费用币别 | int | - |  |  |
| 40 | FEXPEXCHANGERATE | 费用币别汇率 | decimal(23,10) | 23 |  |  |
| 41 | FFIXSCRAPQTY | 固定 | decimal(23,10) | 23 |  |  |
| 42 | FSCRAPRATE | 变动 | decimal(23,10) | 23 |  |  |
| 43 | FPARENTENTRYID | 父项EntryId | varchar(36) | 36 |  |  |
| 44 | FROWINDEX | 行号 | int | - |  |  |
| 45 | FRAWREFAMOUNT | 材料参考金额 | decimal(23,10) | 23 |  |  |
| 46 | FSUBREFAMOUNT | 委外参考金额 | decimal(23,10) | 23 |  |  |
| 47 | FRAWPRICEOLD | RAWPRICE | decimal(23,10) | 23 |  |  |
| 48 | FREFPRICEOLD | REFPRICE | decimal(23,10) | 23 |  |  |
| 49 | FNUMERATORLOT | NUM | decimal(23,10) | 23 |  |  |
| 50 | FDENOMINATORLOT | DENOM | decimal(23,10) | 23 |  |  |
| 51 | FSUPPLYORGID | 供应组织 | int | - |  |  |
| 52 | FREPLACEGROUP | 项次 | int | - |  |  |
| 53 | FISENDLEVEL | 是否末级 | char(1) | 1 |  |  |
| 54 | FMATERIALTYPE | 子项类型 | varchar(20) | 20 |  |  |
| 55 | FPRICEUNITID | 取价计价单位 | int | - |  |  |
| 56 | FREFPRICEUNITID | 参考计价单位 | int | - |  |  |
| 57 | FSUBPRICEUNITID | 委外计价单位 | int | - |  |  |
| 58 | FSUBREFPRICEUNITID | 参考委外计价单位 | int | - |  |  |
| 59 | FFLAG | 标志位 | varchar(10) | 10 |  |  |
| 60 | FISCALC | 是否参与计算 | char(1) | 1 |  |  |
| 61 | FMPRICEUNITID | 计价单位 | int | - |  |  |
| 62 | FPRICEUNITQTY | 计价单位数量 | decimal(23,10) | 23 |  |  |
| 63 | FSUBPRICEUNITREFEXPENSE | 委外参考计价单位单价 | decimal(23,10) | 23 |  |  |
| 64 | FSUBPRICEUNITEXPENSE | 委外计价单位单价 | decimal(23,10) | 23 |  |  |
| 65 | FPRICEUNITRAWPRICE | 参考计价单位单价 | decimal(23,10) | 23 |  |  |
| 66 | FPRICEUNITREFPRICE | 计价单位单价 | decimal(23,10) | 23 |  |  |
| 67 | FRAWPRICE_1 | 原料单价1 | decimal(23,10) | 23 |  |  |
| 68 | FREFPRICE_1 | 参考单价1 | decimal(23,10) | 23 |  |  |
| 69 | FSUBEXPENSE_1 | 委外单价1 | decimal(23,10) | 23 |  |  |
| 70 | FSUBREFEXPENSE_1 | 委外参考单价1 | decimal(23,10) | 23 |  |  |

### 106. `TM_SAL_SOCHANGE` — TM_SAL_SOCHANGE（销售订单变更单）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 订单FID | int | - |  | PK |
| 2 | FENTRYID | 订单FENTRYID | int | - |  | PK |
| 3 | FROWNO | 行号 | int | - |  |  |
| 4 | FBILLNO | 单据编号 | nvarchar(30) | 30 |  |  |
| 5 | FNEWQTY | 新数量 | decimal(23,10) | 23 |  |  |
| 6 | FOLDQTY | 旧数量 | decimal(23,10) | 23 |  |  |
| 7 | FALLOWCLOSE | 允许关闭 | char(1) | 1 |  |  |
| 8 | FCHANGETYPE | 变更类型 | varchar(20) | 20 |  |  |
| 9 | FCHANGEENTRYID | 变更单ENTRYID | int | - |  |  |
| 10 | FCHANGEFID | 变更单FID | int | - |  |  |

### 107. `TM_SAL_UPORDERLOCK` — TM_SAL_UPORDERLOCK（更新订单锁库标识）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 订单分录内码 | int | - | ✓ | PK |
| 2 | FLOCKFLAG | 锁库/预留标识 | char(1) | 1 | ✓ |  |
| 3 | FLOCKQTY | 锁库/预留数量 | DECIMAL(23,10) | 23 | ✓ |  |
| 4 | FLEFTQTY | 待锁库/待预留数量 | DECIMAL(23,10) | 23 | ✓ |  |

### 108. `TM_SCM_CONVERTBOMDEFVALUE` — TM_SCM_CONVERTBOMDEFVALUE

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATID | 物料Id | int | - | ✓ |  |
| 2 | FORGID | 组织Id | int | - | ✓ |  |

### 109. `TM_SRM_WSLOGINFO` — TM_SRM_WSLOGINFO(商联同步日志临时表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FERPId | ERPID | varchar(50) | 50 | ✓ |  |
| 2 | FSRMId | SRMID | varchar(50) | 50 | ✓ |  |
| 3 | FSRMNo | 商联单据编号 | nvarchar(50) | 50 |  |  |
| 4 | FUpStatus | 状态 | varchar(50) | 50 |  |  |
| 5 | FMessage | 描述 | nvarchar(255) | 255 |  |  |
| 6 | FType | 类型 | char(1) | 1 |  |  |

### 110. `TM_STK_ABCGRPFILTER` — TM_STK_ABCGRPFILTER(ABC分组过滤后数据)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FKEY | 主键 | int | - | ✓ |  |
| 2 | FPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 3 | FDATE | 日期 | varchar(36) | 36 |  |  |
| 4 | FMATERIALID | 物料 | int | - |  |  |
| 5 | FNUMBER | 编码 | nvarchar(80) | 80 |  |  |
| 6 | FMUSTSELECT | 是否必选 | varchar(1) | 1 |  |  |
| 7 | FISCYCLECOUNT | 是否周期盘点 | varchar(1) | 1 |  |  |

### 111. `TM_STK_ABCGRPMATPRICE` — TM_STK_ABCGRPMATPRICE（ABC分组临时表1）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 2 | FDATE | 日期 | varchar(36) | 36 |  |  |
| 3 | FMATERIALID | 物料 | int | - |  |  |
| 4 | FNUMBER | 编码 | nvarchar(80) | 80 |  |  |
| 5 | FMUSTSELECT | 必选 | varchar(1) | 1 |  |  |
| 6 | FISCYCLECOUNT | 是否周期盘点 | varchar(1) | 1 |  |  |

### 112. `TM_STK_ABCGRPRATIO` — TM_STK_ABCGRPRATIO（ABC分组比率临时表1）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料 | int | - |  |  |
| 2 | FIOAMOUNT | 发生金额 | decimal(23,10) | 23 |  |  |
| 3 | FSUM | 合计 | decimal(23,10) | 23 |  |  |
| 4 | FRATIO | 比率 | decimal(23,10) | 23 |  |  |

### 113. `TM_STK_ABCGRPRATIOTIME` — TM_STK_ABCGRPRATIOTIME（ABC分组时间比率临时表）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料 | int | - |  |  |
| 2 | FNUMBER | 编码 | nvarchar(80) | 80 |  |  |
| 3 | FIOAMOUNT | 发生金额 | decimal(23,10) | 23 |  |  |
| 4 | FDATE | 日期 | datetime | - |  |  |

### 114. `TM_STK_ABCGRPSUMRATIO` — TM_STK_ABCGRPSUMRATIO（ABC分组合计比率临时表）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料 | int | - |  |  |
| 2 | FMUSTSELECT | 是否必选 | varchar(1) | 1 |  |  |
| 3 | FISCYCLECOUNT | 是否周期盘点 | varchar(1) | 1 |  |  |
| 4 | FIOAMOUNT | 发生金额 | decimal(23,10) | 23 |  |  |
| 5 | FTEMPRATIO | 临时比率 | decimal(23,10) | 23 |  |  |
| 6 | FSUMRATIO | 合计比率 | decimal(23,10) | 23 |  |  |

### 115. `TM_STK_ABCGRPTMP` — TM_STK_ABCGRPTMP(ABC分组临时ID表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 序号 | int | - |  |  |
| 2 | FTMPID | 临时ID | int | - |  |  |

### 116. `TM_STK_ABCRPTEDITTMP` — TM_STK_ABCRPTEDITTMP（ABC分析批量插入写入并显示在界面的临时表）

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 序号 | int | - |  |  |
| 2 | FMatieralId | 物料编码 | nvarchar(160) | 160 |  |  |
| 3 | FName | 名称 | nvarchar(510) | 510 |  |  |
| 4 | FSpecification | 描述 | nvarchar(510) | 510 |  |  |
| 5 | FValue | 数值 | decimal(23,10) | 23 |  |  |
| 6 | FProportion | 比例 | decimal(5,2) | 5 |  |  |
| 7 | FSumProportion | 累计比例 | decimal(5,2) | 5 |  |  |
| 8 | FGrpCode | 分类 | nvarchar(30) | 30 |  |  |
| 9 | FGrpName | 分类名称 | nvarchar(100) | 100 |  |  |
| 10 | FPRECISION | 精度 | int | - |  |  |
| 11 | FAmountDecimal | 金额小数 | int | - |  |  |

### 117. `TM_STK_ABCRPTPROPTMP` — TM_STK_ABCRPTPROPTMP（ABC分析批量插入带比例数据的数据表）

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 序号 | int | - |  |  |
| 2 | FGroupNO | 分组编码 | nvarchar(30) | 30 |  |  |
| 3 | FGroupName | 分组名称 | nvarchar(100) | 100 |  |  |
| 4 | FMATERIALID | 物料 | nvarchar(160) | 160 |  |  |
| 5 | FIOAMOUNT | 发生金额 | decimal(23,10) | 23 |  |  |
| 6 | FTEMPRATIO | 临时比例 | decimal(23,10) | 23 |  |  |
| 7 | FSUMRATIO | 累计比例 | decimal(23,10) | 23 |  |  |
| 8 | FTmpID | 临时ID | int | - |  |  |
| 9 | FFlag | 标记 | int | - |  |  |
| 10 | FMUSTSELECT | 是否必选 | varchar(1) | 1 |  |  |
| 11 | FISCYCLECOUNT | 是否周期盘点 | varchar(1) | 1 |  |  |

### 118. `TM_STK_ABCRPTTMP` — TM_STK_ABCRPTTMP（ABC分析批量插入数据的数据表）

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 序号 | int | - |  |  |
| 2 | FGroupNO | 分组编码 | nvarchar(30) | 30 |  |  |
| 3 | FGroupName | 分组名称 | nvarchar(100) | 100 |  |  |
| 4 | FMATERIALID | 物料 | nvarchar(160) | 160 |  |  |
| 5 | FPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 6 | FTmpID | 临时ID | int | - |  |  |
| 7 | FFlag | 标记 | int | - |  |  |
| 8 | FMUSTSELECT | 是否必选 | varchar(1) | 1 |  |  |
| 9 | FISCYCLECOUNT | 是否周期盘点 | varchar(1) | 1 |  |  |

### 119. `TM_STK_BBCAVBINVQUERY` — TM_STK_BBCAVBINVQUERY(BBC可用量查询临时表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 顺序号 | int | - | ✓ |  |
| 2 | FORGID | 组织 | int | - | ✓ |  |
| 3 | FMATERIALID | 物料 | int | - | ✓ |  |
| 4 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 5 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |

### 120. `TM_STK_BILLLOTDETAILDATA` — TM_STK_BILLLOTDETAILDATA（单据更新批号主档明细信息临时表）

- 字段 **32** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUNISEQ | 整体序号 | int | - | ✓ |  |
| 2 | FBILLTRACEID | 追踪分录ID | int | - | ✓ |  |
| 3 | FLOTID | 批号内码 | int | - | ✓ |  |
| 4 | FBILLFORMID | 单据FormId | varchar(50) | 50 |  |  |
| 5 | FBILLNO | 单据编号 | nvarchar(255) | 255 |  |  |
| 6 | FBILLID | 单据内码 | int | - | ✓ |  |
| 7 | FBILLDATE | 单据日期 | datetime | - |  |  |
| 8 | FINSTOCKDATETMP | 入库日期临时 | datetime | - |  |  |
| 9 | FBILLENTRYID | 单据分录内码 | int | - | ✓ |  |
| 10 | FBILLSEQ | 单据分录序号 | int | - | ✓ |  |
| 11 | FUNITID | 单位 | int | - |  |  |
| 12 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FBASEUNITID | 基本单位 | int | - |  |  |
| 14 | FBASEQTY | 基本数量 | decimal(23,10) | 23 | ✓ |  |
| 15 | FSECUNITID | 辅助单位 | int | - |  |  |
| 16 | FSECQTY | 辅助数量 | decimal(23,10) | 23 | ✓ |  |
| 17 | FORDERTYPE | 订单类型 | varchar(36) | 36 |  |  |
| 18 | FORDERNO | 订单编号 | nvarchar(255) | 255 |  |  |
| 19 | FORDERSEQ | 订单行号 | nvarchar(30) | 30 |  |  |
| 20 | FLOTFIELDKEY | 批号字段标志 | varchar(50) | 50 |  |  |
| 21 | FSTOCKDIRECT | 库存方向 | char(1) | 1 |  |  |
| 22 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 23 | FMATERIALID | 物料 | int | - | ✓ |  |
| 24 | FAUXPROPERTYID | 辅助属性 | int | - |  |  |
| 25 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 26 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 27 | FSUPPLYID | 供应商 | int | - |  |  |
| 28 | FSUPPLYLOT | 供应商批号 | nvarchar(255) | 255 |  |  |
| 29 | FPRODUCEDEPTID | 生产车间 | int | - |  |  |
| 30 | FCUSTID | 客户 | int | - |  |  |
| 31 | FINSTOCKDATE | 入库日期 | datetime | - |  |  |
| 32 | FNEEDTRACE | 是否需要记录追踪 | char(1) | 1 |  |  |

### 121. `TM_STK_BILLLOTUPDATEIDS` — TM_STK_BILLLOTUPDATEIDS（单据保存更新批号内码临时表）

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 批号内码 | int | - | ✓ | PK |

### 122. `TM_STK_BREAKDROPPEDLOTS` — TM_STK_BREAKDROPPEDLOTS（处理单据未保存批号断号临时表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 2 | FLOTTEXT | 批号文本 | nvarchar(255) | 255 | ✓ |  |

### 123. `TM_STK_CODERULERELT` — TM_STK_CODERULERELT（批号/序列号批量获取结果表）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料 | int | - |  |  |
| 2 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 3 | FCODEMODEL | 编码模型 | nvarchar(255) | 255 | ✓ |  |

### 124. `TM_STK_CODERULEUSEDRET` — TM_STK_CODERULEUSEDRET(批号/序列号批量获取现正使用表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料 | int | - |  |  |
| 2 | FORGID | 组织 | int | - |  |  |
| 3 | FUSEDNUMBER | 已使用的编码 | nvarchar(255) | 255 | ✓ |  |

### 125. `TM_STK_CON2TRANDIRUNITSMAP` — TM_STK_CON2TRANDIRUNITSMAP(转换到直接调拨往来单位临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FINDEX | 单据索引号 | int | - | ✓ |  |
| 2 | FINOWNERID | 调入货主 | int | - | ✓ |  |
| 3 | FOUTOWNERID | 调出货主 | int | - | ✓ |  |
| 4 | FISRETURN | 是否退货 | char(1) | 1 | ✓ |  |

### 126. `TM_STK_CON2TRANINUNITSMAP` — TM_STK_CON2TRANINUNITSMAP(转换到调入往来单位临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FINDEX | 单据索引号 | int | - | ✓ |  |
| 2 | FINOWNERID | 调入货主 | int | - | ✓ |  |
| 3 | FOUTOWNERID | 调出货主 | int | - | ✓ |  |
| 4 | FISRETURN | 是否退货 | char(1) | 1 | ✓ |  |

### 127. `TM_STK_CON2TRANOUTUNITSMAP` — TM_STK_CON2TRANOUTUNITSMAP(转换到调出往来单位临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FINDEX | 单据索引号 | int | - | ✓ |  |
| 2 | FINOWNERID | 调入货主 | int | - | ✓ |  |
| 3 | FOUTOWNERID | 调出货主 | int | - | ✓ |  |
| 4 | FISRETURN | 是否退货 | char(1) | 1 | ✓ |  |

### 128. `TM_STK_COUNTINPUTSNVAL` — TM_STK_COUNTINPUTSNVAL(盘点作业保存序列号校验临时表)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSERIALID | 序列号 | int | - | ✓ |  |
| 2 | FPRETRACEID | 之前的追踪内码 | int | - | ✓ |  |
| 3 | FBILLID | 单据内码 | int | - | ✓ |  |
| 4 | FENTITYKEY | 实体Key | varchar(100) | 100 |  |  |
| 5 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 6 | FENTRYSEQ | 分录序号 | int | - | ✓ |  |
| 7 | FSNNUMBER | 序列号编码 | nvarchar(255) | 255 | ✓ |  |
| 8 | FDESSTKORGID | 目标组织ID | int | - | ✓ |  |
| 9 | FDESSTATE | 目标状态 | char(1) | 1 | ✓ |  |
| 10 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 11 | FMATMASTERID | 物料 | int | - | ✓ |  |
| 12 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 | ✓ |  |
| 13 | FOWNERID | 货主 | int | - | ✓ |  |
| 14 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 15 | FKEEPERID | 保管者 | int | - | ✓ |  |
| 16 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 17 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 18 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 19 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 20 | FBOMID | BOM | int | - | ✓ |  |
| 21 | FLOTNO | 批号编码 | nvarchar(255) | 255 | ✓ |  |
| 22 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 23 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 24 | FMTONO | MTO | nvarchar(255) | 255 | ✓ |  |
| 25 | FPROJECTNO | 项目编号 | nvarchar(255) | 255 | ✓ |  |
| 26 | FUSEBLANK | 是否允许使用空状态 | char(1) | 1 | ✓ |  |
| 27 | FCHECKINV | 是否检查库存维度 | char(1) | 1 | ✓ |  |

### 129. `TM_STK_CREATESERIALLOTTMP` — TM_STK_CREATESERIALLOTTMP(生成带批号序列号临时表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 唯一内码 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 4 | FMATERIALID | 物料 | int | - | ✓ |  |
| 5 | FORGID | 组织 | int | - | ✓ |  |
| 6 | FLOT | 批号 | int | - | ✓ |  |
| 7 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 | ✓ |  |
| 8 | FFLAG | 可用标记 | char(1) | 1 | ✓ |  |
| 9 | FLOTMLPKID | 批号多语言表PKID | int | - | ✓ |  |
| 10 | FISNEWLOT | 是否新批号 | char(1) | 1 | ✓ |  |

### 130. `TM_STK_CREATESERIALTMP` — TM_STK_CREATESERIALTMP（序列号生成临时表）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 4 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 5 | FORGID | 组织ID | int | - | ✓ |  |
| 6 | FFLAG | 标记 | char(1) | 1 | ✓ |  |

### 131. `TM_STK_DATATABLEOPERATE` — TM_STK_DATATABLEOPERATE(库存数据操作临时表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 序号 | int | - | ✓ |  |
| 2 | FORGID | 组织内码 | int | - | ✓ |  |
| 3 | FACTIONDATE | 执行日期 | datetime | - |  |  |
| 4 | FLASTCLOSEDATE | 最后关账日期 | datetime | - |  |  |
| 5 | FLASTBACKDATE | 最后备份日期 | datetime | - |  |  |
| 6 | FCOMPDATE | 比较日期 | datetime | - |  |  |

### 132. `TM_STK_DATEOWNERBALORGINFO` — TM_STK_DATEOWNERBALORGINFO（按截止日期获取货主库存余额组织临时表）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FOWNERORGID | 货主组织ID | int | - | ✓ |  |
| 2 | FSTOCKORGID | 库存组织ID | int | - | ✓ |  |
| 3 | FSTARTDATE | 启用日期 | datetime | - |  |  |
| 4 | FSTKCLOSEDATE | 最后关账日期 | datetime | - |  |  |

### 133. `TM_STK_DelLotBillFlowIdTemp` — TM_STK_DelLotBillFlowIdTemp(删除批号流转记录Id临时表)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 批号内码 | int | - |  | PK |

### 134. `TM_STK_EARLYWARNINGSERVICE` — TM_STK_EARLYWARNINGSERVICE（库存预警临时表）

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 3 | FBASEQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 4 | FBASEUNITID | 基本单位内码 | int | - | ✓ |  |
| 5 | FSTOCKORGID | 库存组织内码 | int | - | ✓ |  |
| 6 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FSTOCKUNITID | 库存单位内码 | int | - | ✓ |  |
| 8 | FDIFFERENTQTY | 基本单位相差数量 | decimal(23,10) | 23 | ✓ |  |

### 135. `TM_STK_GENCYCTABLEMATHIS` — TM_STK_GENCYCTABLEMATHIS（生成周期盘点表历史物料临时表）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FSEQ | 序号 | int | - |  |  |
| 3 | FID | 内码 | int | - | ✓ | PK |
| 4 | FMATERIALID | 物料 | int | - | ✓ |  |
| 5 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 6 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 7 | FPLANDATE | 计划执行日期 | datetime | - |  |  |

### 136. `TM_STK_GENCYCTABLEMBAK` — TM_STK_GENCYCTABLEMBAK(生成周期盘点表备份临时表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FGROUUPENTRYID | 分组分录内码 | int | - | ✓ |  |
| 3 | FMATERIALID | 物料 | int | - |  |  |
| 4 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 5 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 6 | FMUSTSELECT | 必选 | int | - | ✓ |  |

### 137. `TM_STK_GENLOTBYNUMBER1` — TM_STK_GENLOTBYNUMBER1（根据批号文本生成批号主档1）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLOT | 批号文本 | nvarchar(255) | 255 | ✓ |  |
| 2 | FUSEORGID | 使用组织内码 | int | - | ✓ |  |
| 3 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 4 | FBIZTYPE | 业务类型 | char(1) | 1 |  |  |
| 5 | FLOTID | 批号内码 | int | - | ✓ |  |
| 6 | FSRCMASTERID | 来源masterId | int | - | ✓ |  |
| 7 | FLOTSTATUS | 批号状态 | char(1) | 1 | ✓ |  |
| 8 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 9 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 10 | FLOTMASTERID | 批号masterid | int | - | ✓ |  |

### 138. `TM_STK_GENLOTBYNUMBER2` — TM_STK_GENLOTBYNUMBER2（根据批号文本生成批号主档2）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLOT | 批号文本 | nvarchar(255) | 255 | ✓ |  |
| 2 | FSTOCKORGID | 库存组织内码 | int | - | ✓ |  |
| 3 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 4 | FSTOCKSRCORGID | 来源组织内码 | int | - | ✓ |  |

### 139. `TM_STK_GETBACKUPDATABG` — TM_STK_GETBACKUPDATABG（盘点作业获取账存后台服务临时表）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 盘点作业单据内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 盘点作业分录内码 | int | - | ✓ | PK |
| 3 | FBASEQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 4 | FSECQTY | 库存辅助单位数量 | decimal(23,10) | 23 | ✓ |  |
| 5 | FINVID | 即时库存ID | varchar(36) | 36 |  |  |
| 6 | FACCTOCOUNT | 实盘等于账存 | char(1) | 1 | ✓ |  |

### 140. `TM_STK_GETCONSIGNSTOCK` — TM_STK_GETCONSIGNSTOCK(获取寄售仓库临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 序号 | int | - | ✓ |  |
| 2 | FCUSTOMERID | 客户内码 | int | - | ✓ |  |
| 3 | FORGID | 组织内码 | int | - | ✓ |  |

### 141. `TM_STK_GETINVBACKUPQTY` — TM_STK_GETINVBACKUPQTY(获取账存数临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FINVID | 即时库存内码 | varchar(36) | 36 |  |  |
| 3 | FBASEQTY | 基本单位数量 | decimal(23,10) | 23 |  |  |
| 4 | FSECQTY | 辅助单位数量 | decimal(23,10) | 23 |  |  |

### 142. `TM_STK_GETINVDATAIDS` — TM_STK_GETINVDATAIDS（根据Id获取库存的ID临时表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 即时库存内码 | varchar(36) | 36 |  | PK |
| 2 | FSEQ | 序号 | int | - |  |  |

### 143. `TM_STK_GETSUPPLYLOT` — TM_STK_GETSUPPLYLOT（获取批号主档上供应商批号信息）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLOT | 批号编码 | nvarchar(255) | 255 | ✓ |  |
| 2 | FSTOCKORGID | 库存组织内码 | int | - | ✓ |  |
| 3 | FMATERIALID | 物料Masterid | int | - | ✓ |  |

### 144. `TM_STK_GYAUXVALUE` — TM_STK_GYAUXVALUE(管易同步辅助属性展开)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAUXPROPID | 辅助属性内码 | int | - | ✓ |  |
| 2 | FAUXPROPVALUE | 辅助属性展开值 | nvarchar(1000) | 1000 | ✓ |  |

### 145. `TM_STK_GYInvUpdateSyncResult` — TM_STK_GYInvUpdateSyncResult（库存更新明细同步至管易结果临时表）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FGYSYNCSTATUS | 管易同步状态 | char(1) | 1 | ✓ |  |
| 3 | FSTARTTIME | 开始时间 | datetime | - |  |  |
| 4 | FENDTIME | 结束时间 | datetime | - |  |  |
| 5 | FGYBILLID | 管易流水号 | varchar(60) | 60 | ✓ |  |
| 6 | FINVID | 即时库存ID | varchar(36) | 36 | ✓ |  |

### 146. `TM_STK_INVAGERPTBILLSUM` — TM_STK_INVAGERPTBILLSUM（库存账龄分析临时表）

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGUID | 唯一码 | int | - |  |  |
| 2 | FQTY | 数量 | decimal(23,10) | 23 |  |  |
| 3 | FBASEQTY | 基本单位数量 | decimal(23,10) | 23 |  |  |
| 4 | FSECQTY | 辅助数量 | decimal(23,10) | 23 |  |  |
| 5 | FSUMQTY | 汇总数量 | decimal(23,10) | 23 |  |  |
| 6 | FSUMBASEQTY | 汇总基本单位数量 | decimal(23,10) | 23 |  |  |
| 7 | FSUMSECQTY | 汇总辅助数量 | decimal(23,10) | 23 |  |  |
| 8 | FAGEDAYS | 账期 | varchar(20) | 20 |  |  |

### 147. `TM_STK_INVBAL` — TM_STK_INVBAL(库存余额临时表)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBALTYPE | 结存类型 | int | - |  |  |
| 2 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 3 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 4 | FOWNERID | 货主内码 | int | - |  |  |
| 5 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 |  |  |
| 6 | FKEEPERID | 保管者内码 | int | - |  |  |
| 7 | FSTOCKID | 仓库内码 | int | - |  |  |
| 8 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 9 | FMATERIALID | 物料内码 | int | - |  |  |
| 10 | FBOMID | BOM内码 | int | - |  |  |
| 11 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 12 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 13 | FPROJECTNO | 项目编号 | nvarchar(30) | 30 |  |  |
| 14 | FBASEUNITID | 基本单位内码 | int | - |  |  |
| 15 | FSECUNITID | 库存辅单位内码 | int | - |  |  |
| 16 | FSTOCKSTATUSID | 库存状态内码 | int | - |  |  |
| 17 | FLOT | 批号 | int | - |  |  |
| 18 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 19 | FEXPIRYDATE | 到期日 | datetime | - |  |  |
| 20 | FBASEENDQTY | 基本单位结存数量 | decimal(23,10) | 23 |  |  |
| 21 | FSECENDQTY | 库存辅单位结存数量 | decimal(23,10) | 23 |  |  |

### 148. `TM_STK_INVCHECKMATRANGE` — TM_STK_INVCHECKMATRANGE（即时库存校对物料范围表）

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATNUMBER | 物料编码 | nvarchar(100) | 100 | ✓ |  |

### 149. `TM_STK_INVQUERYSINUPIDS` — TM_STK_INVQUERYSINUPIDS(即时库存单条件查询更新ID临时表)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 即时库存内码 | varchar(36) | 36 |  | PK |

### 150. `TM_STK_INVQUERYUPIDS` — TM_STK_INVQUERYUPIDS(即时库存查询更新ID临时表)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 即时库存内码 | varchar(36) | 36 |  | PK |

### 151. `TM_STK_INVSYNCTOGY` — TM_STK_INVSYNCTOGY(管易即时库存同步临时表)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 3 | FSTOCKORGID | 库存组织ID | int | - | ✓ |  |
| 4 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 | ✓ |  |
| 5 | FOWNERID | 货主 | int | - | ✓ |  |
| 6 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 7 | FKEEPERID | 保管者 | int | - | ✓ |  |
| 8 | FLOT | 批号 | int | - | ✓ |  |
| 9 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 10 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 11 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 12 | FGYSTOCKNO | 管易仓编码 | nvarchar(60) | 60 | ✓ |  |
| 13 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 14 | FLOTNO | 批号编码 | nvarchar(255) | 255 | ✓ |  |
| 15 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 | ✓ |  |
| 16 | FPROJECTNO | 项目编号 | nvarchar(255) | 255 | ✓ |  |
| 17 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 18 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 19 | FBOMID | BOM | int | - | ✓ |  |
| 20 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 21 | FBASEQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |

### 152. `TM_STK_INVSYNCTOGYSN` — TM_STK_INVSYNCTOGYSN(管易即时库存同步序列号临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FINVID | 即时库存内码 | varchar(36) | 36 | ✓ |  |
| 2 | FSNNUMBER | 序列号 | nvarchar(255) | 255 | ✓ |  |

### 153. `TM_STK_InventoryAdjustTable` — TM_STK_InventoryAdjustTable（库存调整临时表）

- 字段 **29** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 |  | PK |
| 2 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 3 | FOWNERTYPEID | 货主类别 | VARCHAR(36) | 36 |  |  |
| 4 | FOWNERID | 货主 | int | - |  |  |
| 5 | FLot | 批号主档 | INT | - |  |  |
| 6 | FSTOCKID | 仓库 | int | - |  |  |
| 7 | FStockLocId | 仓位 | int | - |  |  |
| 8 | FBOMID | BOM | int | - |  |  |
| 9 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 10 | FEXPIRYDATE | 有效期 | datetime | - |  |  |
| 11 | FAuxPropId | 辅助属性 | int | - |  |  |
| 12 | FMTONO | 计划跟踪号 | NVARCHAR(510) | 510 |  |  |
| 13 | FProjectNo | 项目号 | NVARCHAR(60) | 60 |  |  |
| 14 | FSTOCKSTATUSID | 库存状态 | int | - |  |  |
| 15 | FKEEPERTYPEID | 保管者类型 | VARCHAR(36) | 36 |  |  |
| 16 | FKEEPERID | 保管者 | int | - |  |  |
| 17 | FStockDirect | 库存方向 | NVARCHAR(40) | 40 |  |  |
| 18 | FMATERIALID | 物料ID | int | - |  |  |
| 19 | FBASEUNITID | 基本单位ID | int | - |  |  |
| 20 | FBaseQty | 基本单位数量 | DECIMAL(23,10) | 23 |  |  |
| 21 | FQty | 库存单位数量 | DECIMAL(23,10) | 23 |  |  |
| 22 | FSecUnitId | 辅助单位ID | int | - |  |  |
| 23 | FSecQty | 辅助单位数量 | DECIMAL(23,10) | 23 |  |  |
| 24 | FExtAuxUnitId | 辅单位 | int | - |  |  |
| 25 | FExtAuxUnitQty | 辅单位数量 | DECIMAL(23,10) | 23 |  |  |
| 26 | FStockUnitId | 库存单位ID | int | - |  |  |
| 27 | FSNUNITID | 序列号单位ID | int | - |  |  |
| 28 | FSNQTY | 序列号单位数量 | DECIMAL(23,10) | 23 |  |  |
| 29 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 |  |  |

### 154. `TM_STK_LOCKSTK` — TM_STK_LOCKSTK(保存锁库记录临时表)

- 字段 **46** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FLINKID | 预留关系内码 | int | - | ✓ |  |
| 3 | FLINKENTRYID | 预留关系分录内码 | int | - | ✓ |  |
| 4 | FINVDETAILID | 即时库存内码 | varchar(36) | 36 | ✓ |  |
| 5 | FOBJECTID | 业务对象Form内码 | varchar(36) | 36 | ✓ |  |
| 6 | FBILLTYPEID | 单据类型内码 | varchar(36) | 36 | ✓ |  |
| 7 | FBILLNO | 单据编号 | nvarchar(100) | 100 | ✓ |  |
| 8 | FBILLID | 单据内码 | varchar(36) | 36 | ✓ |  |
| 9 | FENTIRYKEY | 实体Key | varchar(80) | 80 | ✓ |  |
| 10 | FBILLSEQ | 单据序号 | int | - | ✓ |  |
| 11 | FBILLDETAILID | 单据分录内码 | varchar(36) | 36 | ✓ |  |
| 12 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 13 | FSTOCKORGID | 库存组织内码 | int | - | ✓ |  |
| 14 | FBOMID | BOM | int | - | ✓ |  |
| 15 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 | ✓ |  |
| 16 | FPROJECTNO | 项目编号 | nvarchar(100) | 100 | ✓ |  |
| 17 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 18 | FLOT | 批号 | int | - | ✓ |  |
| 19 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 | ✓ |  |
| 20 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 21 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 22 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 23 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 24 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 | ✓ |  |
| 25 | FOWNERID | 货主 | int | - | ✓ |  |
| 26 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 27 | FKEEPERID | 保管者 | int | - | ✓ |  |
| 28 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 29 | FUNITID | 单位 | int | - | ✓ |  |
| 30 | FLOCKQTY | 锁库数量 | decimal(23,10) | 23 | ✓ |  |
| 31 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 32 | FBASELOCKQTY | 基本单位锁库数量 | decimal(23,10) | 23 | ✓ |  |
| 33 | FSECUNITID | 辅助单位 | int | - | ✓ |  |
| 34 | FSECLOCKQTY | 辅助单位锁库数量 | decimal(23,10) | 23 | ✓ |  |
| 35 | FDEMANDORGID | 需求组织 | int | - | ✓ |  |
| 36 | FDEMANDMATERIALID | 需求物料内码 | int | - | ✓ |  |
| 37 | FDEMANDBASEUNITID | 需求基本单位 | int | - | ✓ |  |
| 38 | FDEMANDDATETIME | 需求日期 | datetime | - |  |  |
| 39 | FDEMANDPRIORITY | 需求优先级 | varchar(30) | 30 | ✓ |  |
| 40 | FISMTO | 物料是否MTO | char(1) | 1 | ✓ |  |
| 41 | FRESERVEDATE | 锁库日期 | datetime | - |  |  |
| 42 | FRESERVEDAYS | 锁库天数 | int | - | ✓ |  |
| 43 | FRELEASEDATE | 预计解锁日期 | datetime | - |  |  |
| 44 | FRequestNote | 需求备注 | nvarchar(255) | 255 |  |  |
| 45 | FSupplyNote | 锁库明细备注 | nvarchar(255) | 255 |  |  |
| 46 | FBaseDemandQty | 基本单位需求数量 | decimal(23,10) | 23 | ✓ |  |

### 155. `TM_STK_LOTCODERRULES` — TM_STK_LOTCODERRULES(批号批量获取规则临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料 | int | - |  |  |
| 2 | FORGID | 组织 | int | - |  |  |
| 3 | FLOTCODERULEID | 批号规则内码 | int | - | ✓ |  |

### 156. `TM_STK_LOTPICKRESERVEINFO` — TM_STK_LOTPICKRESERVEINFO(批号拣货查询预留需求单信息临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDIRECTENTRYID | 出库单直接源单分录内码 | int | - | ✓ |  |
| 2 | FSOURENTRYID | 上游单据分录内码 | int | - | ✓ |  |

### 157. `TM_STK_ORGMAXFINCLOSEDATE` — TM_STK_ORGMAXFINCLOSEDATE（获取库存组织财务最大关账日期临时表）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 组织内码 | int | - | ✓ |  |
| 2 | FBOOKID | 账簿内码 | int | - | ✓ |  |
| 3 | FPERIODID | 期间表内码 | int | - | ✓ |  |
| 4 | FYEAR | 当前年份 | int | - |  |  |
| 5 | FPERIOD | 当前期间 | int | - |  |  |
| 6 | FSTARTDATE | 期间起始日期 | datetime | - |  |  |

### 158. `TM_STK_QMSERIAL` — TM_STK_QMSERIAL（库存状态单保存请检序列号临时表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSERIALID | 序列号内码 | int | - | ✓ |  |
| 2 | FQMENTRYID | 请检分录内码 | int | - | ✓ |  |

### 159. `TM_STK_RPTBILLDATACOMTMP` — TM_STK_RPTBILLDATACOMTMP（报表库存单据数据临时表）

- 字段 **30** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUPSTOCKFLAG | 库存更新标记 | char(1) | 1 |  |  |
| 2 | FFORMID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FQTYADDOPTION | 库存更新方向 | int | - |  |  |
| 4 | FSTOCKORGID | 库存组织内码 | int | - |  |  |
| 5 | FMATERIALID | 物料内码 | int | - |  |  |
| 6 | FLOT | 批号编码 | varchar(30) | 30 |  |  |
| 7 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 8 | FSTOCKID | 仓库内码 | int | - |  |  |
| 9 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 10 | FSTOCKSTATUSID | 库存状态内码 | int | - |  |  |
| 11 | FBASEQTY | 基本单位数量 | decimal(23,10) | 23 |  |  |
| 12 | FBASEUNITID | 基本单位内码 | int | - |  |  |
| 13 | FQTY | 库存单位数量 | decimal(23,10) | 23 |  |  |
| 14 | FSTOCKUNITID | 库存单位内码 | int | - |  |  |
| 15 | FSECQTY | 辅助数量 | decimal(23,10) | 23 |  |  |
| 16 | FSECUNITID | 辅助单位内码 | int | - |  |  |
| 17 | FKEEPERID | 保管者内码 | int | - |  |  |
| 18 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 |  |  |
| 19 | FOWNERID | 货主内码 | int | - |  |  |
| 20 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 21 | FBOMID | BOM内码 | int | - |  |  |
| 22 | FMTONO | 计划跟踪号 | varchar(255) | 255 |  |  |
| 23 | FPROJECTNO | 项目编号 | varchar(30) | 30 |  |  |
| 24 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 25 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 26 | FBILLID | 单据内码 | int | - |  |  |
| 27 | FBILLNO | 单据编号 | nvarchar(30) | 30 |  |  |
| 28 | FBILLDATE | 单据日期 | datetime | - |  |  |
| 29 | FBILLSTATUS | 单据状态 | char(1) | 1 |  |  |
| 30 | FBILLCANCELSTATUS | 作废状态 | char(1) | 1 |  |  |

### 160. `TM_STK_RPTCOMMONDETAIL` — TM_STK_RPTCOMMONDETAIL(库存报表明细数据临时表)

- 字段 **101** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGUID | 唯一码 | varchar(36) | 36 | ✓ |  |
| 2 | FORDERBY | 排序码 | int | - | ✓ |  |
| 3 | FBASEUNITPRE | 基本单位精度 | int | - | ✓ |  |
| 4 | FSTOCKUNITPRE | 库存单位精度 | int | - | ✓ |  |
| 5 | FSECUNITPRE | 辅助单位精度 | int | - | ✓ |  |
| 6 | FPRICEPRE | 单价精度 | int | - | ✓ |  |
| 7 | FAMOUNTPRE | 金额精度 | int | - | ✓ |  |
| 8 | FSTOCKIO | 出入库标志 | char(1) | 1 |  |  |
| 9 | FIOPRICE | 出入库单价 | decimal(23,10) | 23 | ✓ |  |
| 10 | FIOAMOUNT | 出入库金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FSTOCKORGID | 库存组织内码 | int | - | ✓ |  |
| 12 | FSTOCKORGNUMBER | 库存组织编码 | nvarchar(100) | 100 |  |  |
| 13 | FSTOCKORGNAME | 库存组织名称 | nvarchar(100) | 100 |  |  |
| 14 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 | ✓ |  |
| 15 | FOWNERTYPENAME | 货主类型名称 | nvarchar(100) | 100 |  |  |
| 16 | FOWNERID | 货主内码 | int | - | ✓ |  |
| 17 | FOWNERNUMBER | 货主编码 | nvarchar(100) | 100 |  |  |
| 18 | FOWNERNAME | 货主名称 | nvarchar(255) | 255 |  |  |
| 19 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 20 | FKEEPERTYPENAME | 保管者类型名称 | nvarchar(100) | 100 |  |  |
| 21 | FKEEPERID | 保管者内码 | int | - | ✓ |  |
| 22 | FKEEPERNUMBER | 保管者编码 | nvarchar(100) | 100 |  |  |
| 23 | FKEEPERNAME | 保管者名称 | nvarchar(255) | 255 |  |  |
| 24 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 25 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 26 | FBOMID | BOM | int | - |  |  |
| 27 | FBOMNO | BOM编码 | nvarchar(100) | 100 |  |  |
| 28 | FMATERIALTYPEID | 物料类型 | int | - | ✓ |  |
| 29 | FMATERIALTYPENAME | 物料类型名称 | nvarchar(100) | 100 |  |  |
| 30 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 31 | FMATERIALNO | 物料编码1 | nvarchar(100) | 100 |  |  |
| 32 | FMATERIALNUMBER | 物料编码 | nvarchar(100) | 100 |  |  |
| 33 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 34 | FMATERIALMODEL | 规格型号 | nvarchar(510) | 510 |  |  |
| 35 | FMATERIALGROUP_FNUMBER | 物料分组编码 | nvarchar(255) | 255 | ✓ |  |
| 36 | FMATERIALGROUP | 物料分组 | nvarchar(255) | 255 | ✓ |  |
| 37 | FERPCLSID | ERP类别 | nvarchar(100) | 100 |  |  |
| 38 | FAUXPROPID | 辅助属性内码 | int | - | ✓ |  |
| 39 | FAUXPROP | 辅助属性 | nvarchar(1000) | 1000 | ✓ |  |
| 40 | FDATE | 单据日期 | datetime | - |  |  |
| 41 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 42 | FLOTNO | 批号 | nvarchar(255) | 255 | ✓ |  |
| 43 | FSTOCKID | 仓库内码 | int | - | ✓ |  |
| 44 | FSTOCKNUMBER | 仓库编码 | nvarchar(100) | 100 |  |  |
| 45 | FSTOCKNAME | 仓库名称 | nvarchar(100) | 100 |  |  |
| 46 | FDEPARTMENTID | 部门内码 | int | - | ✓ |  |
| 47 | FDEPARTMENTNAME | 部门名称 | nvarchar(255) | 255 |  |  |
| 48 | FSTOCKSTATUSID | 库存状态内码 | int | - | ✓ |  |
| 49 | FSTOCKSTATUSNUMBER | 库存状态编码 | nvarchar(100) | 100 |  |  |
| 50 | FSTOCKSTATUSNAME | 库存状态名称 | nvarchar(100) | 100 |  |  |
| 51 | FSTOCKLOCID | 仓位内码 | int | - | ✓ |  |
| 52 | FSTOCKLOC | 仓位 | nvarchar(100) | 100 |  |  |
| 53 | FSTOCKPOSNUMBER | 位置 | nvarchar(100) | 100 |  |  |
| 54 | FSTOREURNUM | 库存分子 | decimal(23,10) | 23 | ✓ |  |
| 55 | FSTOREURNOM | 库存分母 | decimal(23,10) | 23 | ✓ |  |
| 56 | FFORMID | 单据类别 | varchar(36) | 36 |  |  |
| 57 | FBILLNAME | 单据名称 | varchar(100) | 100 |  |  |
| 58 | FBILLID | 单据内码 | int | - |  |  |
| 59 | FBILLSEQID | 单据分录行号 | int | - |  |  |
| 60 | FBILLNO | 单据编号 | nvarchar(100) | 100 |  |  |
| 61 | FBILLTYPE | 单据类型 | varchar(36) | 36 |  |  |
| 62 | FBILLTYPENAME | 单据类型名称 | nvarchar(100) | 100 |  |  |
| 63 | FENTRYTABLE | 分录表名 | varchar(36) | 36 |  |  |
| 64 | FBILLENTRYID | 分录内码 | int | - | ✓ |  |
| 65 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 66 | FBASEUNITID | 基本单位内码 | int | - | ✓ |  |
| 67 | FSTOCKUNITID | 库存单位内码 | int | - | ✓ |  |
| 68 | FSECUNITID | 辅助单位内码 | int | - | ✓ |  |
| 69 | FBASEUNITNAME | 基本单位名称 | nvarchar(100) | 100 |  |  |
| 70 | FSTOCKUNITNAME | 库存单位名称 | nvarchar(100) | 100 |  |  |
| 71 | FSECUNITNAME | 辅助单位名称 | nvarchar(100) | 100 |  |  |
| 72 | FBASEQCQTY | 基本单位期初数量 | decimal(23,10) | 23 | ✓ |  |
| 73 | FBASEQCPRICE | 基本单位期初单价 | decimal(23,10) | 23 | ✓ |  |
| 74 | FSTOCKQCQTY | 库存单位期初数量 | decimal(23,10) | 23 | ✓ |  |
| 75 | FSTOCKQCPRICE | 库存单位期初单价 | decimal(23,10) | 23 | ✓ |  |
| 76 | FSECQCQTY | 辅助单位期初数量 | decimal(23,10) | 23 | ✓ |  |
| 77 | FSECQCPRICE | 辅助单位期初单价 | decimal(23,10) | 23 | ✓ |  |
| 78 | FQCAMOUNT | 期初金额 | decimal(23,10) | 23 | ✓ |  |
| 79 | FBASEINQTY | 基本单位收入数量 | decimal(23,10) | 23 | ✓ |  |
| 80 | FBASEINPRICE | 基本单位收入单价 | decimal(23,10) | 23 | ✓ |  |
| 81 | FSTOCKINQTY | 库存单位收入数量 | decimal(23,10) | 23 | ✓ |  |
| 82 | FSTOCKINPRICE | 库存单位收入单据 | decimal(23,10) | 23 | ✓ |  |
| 83 | FSECINQTY | 辅助单位收入数量 | decimal(23,10) | 23 | ✓ |  |
| 84 | FSECINPRICE | 辅助单位收入单价 | decimal(23,10) | 23 | ✓ |  |
| 85 | FINAMOUNT | 收入金额 | decimal(23,10) | 23 | ✓ |  |
| 86 | FBASEOUTQTY | 基本单位发出数量 | decimal(23,10) | 23 | ✓ |  |
| 87 | FBASEOUTPRICE | 基本单位发出单价 | decimal(23,10) | 23 | ✓ |  |
| 88 | FSTOCKOUTQTY | 库存单位发出数量 | decimal(23,10) | 23 | ✓ |  |
| 89 | FSTOCKOUTPRICE | 库存单位发出单价 | decimal(23,10) | 23 | ✓ |  |
| 90 | FSECOUTQTY | 辅助单位发出数量 | decimal(23,10) | 23 | ✓ |  |
| 91 | FSECOUTPRICE | 辅助单位发出单价 | decimal(23,10) | 23 | ✓ |  |
| 92 | FOUTAMOUNT | 发出金额 | decimal(23,10) | 23 | ✓ |  |
| 93 | FBASEJCQTY | 基本单位结存数量 | decimal(23,10) | 23 | ✓ |  |
| 94 | FBASEJCPRICE | 基本单位结存单价 | decimal(23,10) | 23 | ✓ |  |
| 95 | FSTOCKJCQTY | 库存单位结存数量 | decimal(23,10) | 23 | ✓ |  |
| 96 | FSTOCKJCPRICE | 库存单位结存单价 | decimal(23,10) | 23 | ✓ |  |
| 97 | FSECJCQTY | 辅助单位结存数量 | decimal(23,10) | 23 | ✓ |  |
| 98 | FSECJCPRICE | 辅助单位结存单价 | decimal(23,10) | 23 | ✓ |  |
| 99 | FJCAMOUNT | 结存金额 | decimal(23,10) | 23 | ✓ |  |
| 100 | FSTOCKLOCIDR | 仓位(弹性域) | int | - | ✓ |  |
| 101 | FAUXPROPIDR | 辅助属性(弹性域) | int | - | ✓ |  |

### 161. `TM_STK_RPTCOMMONQCP` — TM_STK_RPTCOMMONQCP(库存报表期初单价临时表)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGUID | 唯一码 | varchar(36) | 36 |  |  |
| 2 | FIOPRICE | 业务单价 | decimal(23,10) | 23 |  |  |
| 3 | FQCAMOUNT | 期初金额 | decimal(23,10) | 23 |  |  |
| 4 | FDATE | 日期 | varchar(36) | 36 |  |  |
| 5 | FMATERIALID | 物料内码 | int | - |  |  |
| 6 | FLOTNO | 批号 | nvarchar(255) | 255 |  |  |
| 7 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 8 | FOWNERID | 货主内码 | int | - |  |  |
| 9 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 |  |  |
| 10 | FKEEPERID | 保管者内码 | int | - |  |  |
| 11 | FSTOCKORGID | 库存组织 | int | - |  |  |
| 12 | FSTOCKSTATUSID | 库存状态内码 | int | - |  |  |
| 13 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 14 | FSTOCKID | 仓库内码 | int | - |  |  |
| 15 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 16 | FBOMID | BOM | int | - |  |  |
| 17 | FPRODUCEDATE | 生产日期 | varchar(36) | 36 |  |  |
| 18 | FEXPIRYDATE | 有效期至 | varchar(36) | 36 |  |  |

### 162. `TM_STK_RPTCOMMONRPT` — TM_STK_RPTCOMMONRPT(库存报表RPT数据临时表)

- 字段 **111** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGUID | 唯一码 | varchar(36) | 36 | ✓ |  |
| 2 | FISDELETE | 需要删除 | char(1) | 1 |  |  |
| 3 | FORDERBY | 排序码 | int | - |  |  |
| 4 | FBASEUNITPRE | 基本单位精度 | int | - | ✓ |  |
| 5 | FSTOCKUNITPRE | 库存单位精度 | int | - | ✓ |  |
| 6 | FSECUNITPRE | 辅助单位精度 | int | - | ✓ |  |
| 7 | FPRICEPRE | 单价精度 | int | - | ✓ |  |
| 8 | FAMOUNTPRE | 金额精度 | int | - | ✓ |  |
| 9 | FSTOCKIO | 出入库标志 | char(1) | 1 |  |  |
| 10 | FIOPRICE | 出入库单价 | decimal(23,10) | 23 | ✓ |  |
| 11 | FIOAMOUNT | 出入库金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FSTOCKORGID | 库存组织内码 | int | - | ✓ |  |
| 13 | FSTOCKORGNUMBER | 库存组织编码 | nvarchar(100) | 100 |  |  |
| 14 | FSTOCKORGNAME | 库存组织名称 | nvarchar(100) | 100 |  |  |
| 15 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 | ✓ |  |
| 16 | FOWNERTYPENAME | 货主类型名称 | nvarchar(100) | 100 |  |  |
| 17 | FOWNERID | 货主内码 | int | - | ✓ |  |
| 18 | FOWNERNUMBER | 货主编码 | nvarchar(100) | 100 |  |  |
| 19 | FOWNERNAME | 货主名称 | nvarchar(255) | 255 |  |  |
| 20 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 21 | FKEEPERTYPENAME | 保管者类型名称 | nvarchar(100) | 100 |  |  |
| 22 | FKEEPERID | 保管者内码 | int | - | ✓ |  |
| 23 | FKEEPERNUMBER | 保管者编码 | nvarchar(100) | 100 |  |  |
| 24 | FKEEPERNAME | 保管者名称 | nvarchar(255) | 255 |  |  |
| 25 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 26 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 27 | FBOMID | BOM | int | - |  |  |
| 28 | FBOMNO | BOM编码 | nvarchar(100) | 100 |  |  |
| 29 | FMATERIALTYPEID | 物料类型 | int | - | ✓ |  |
| 30 | FMATERIALTYPENAME | 物料类型名称 | nvarchar(100) | 100 |  |  |
| 31 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 32 | FMATERIALNO | 物料编码1 | nvarchar(100) | 100 |  |  |
| 33 | FMATERIALNUMBER | 物料编码 | nvarchar(100) | 100 |  |  |
| 34 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 35 | FMATERIALMODEL | 规格型号 | nvarchar(510) | 510 |  |  |
| 36 | FMATERIALGROUP_FNUMBER | 物料分组编码 | nvarchar(255) | 255 | ✓ |  |
| 37 | FMATERIALGROUP | 物料分组 | nvarchar(255) | 255 | ✓ |  |
| 38 | FERPCLSID | ERP类别 | nvarchar(100) | 100 |  |  |
| 39 | FAUXPROPID | 辅助属性内码 | int | - | ✓ |  |
| 40 | FAUXPROP | 辅助属性 | nvarchar(1000) | 1000 | ✓ |  |
| 41 | FDATE | 单据日期 | datetime | - |  |  |
| 42 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 43 | FLOTNO | 批号 | nvarchar(255) | 255 | ✓ |  |
| 44 | FSTOCKID | 仓库内码 | int | - | ✓ |  |
| 45 | FSTOCKNUMBER | 仓库编码 | nvarchar(100) | 100 |  |  |
| 46 | FSTOCKNAME | 仓库名称 | nvarchar(100) | 100 |  |  |
| 47 | FDEPARTMENTID | 部门内码 | int | - | ✓ |  |
| 48 | FDEPARTMENTNAME | 部门名称 | nvarchar(255) | 255 |  |  |
| 49 | FSTOCKSTATUSID | 库存状态内码 | int | - | ✓ |  |
| 50 | FSTOCKSTATUSNUMBER | 库存状态编码 | nvarchar(100) | 100 |  |  |
| 51 | FSTOCKSTATUSNAME | 库存状态名称 | nvarchar(100) | 100 |  |  |
| 52 | FSTOCKLOCID | 仓位内码 | int | - | ✓ |  |
| 53 | FSTOCKLOC | 仓位 | nvarchar(100) | 100 |  |  |
| 54 | FSTOCKPOSNUMBER | 位置 | nvarchar(100) | 100 |  |  |
| 55 | FSTOREURNUM | 库存分子 | decimal(23,10) | 23 | ✓ |  |
| 56 | FSTOREURNOM | 库存分母 | decimal(23,10) | 23 | ✓ |  |
| 57 | FFORMID | 单据类别 | varchar(36) | 36 |  |  |
| 58 | FBILLNAME | 单据名称 | varchar(100) | 100 |  |  |
| 59 | FBILLID | 单据内码 | int | - |  |  |
| 60 | FBILLSEQID | 单据分录行号 | int | - |  |  |
| 61 | FBILLNO | 单据编号 | nvarchar(100) | 100 |  |  |
| 62 | FBILLTYPE | 单据类型 | varchar(36) | 36 |  |  |
| 63 | FBILLTYPENAME | 单据类型名称 | nvarchar(100) | 100 |  |  |
| 64 | FENTRYTABLE | 分录表名 | varchar(36) | 36 |  |  |
| 65 | FBILLENTRYID | 分录内码 | int | - | ✓ |  |
| 66 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 67 | FBASEUNITID | 基本单位内码 | int | - | ✓ |  |
| 68 | FSTOCKUNITID | 库存单位内码 | int | - | ✓ |  |
| 69 | FSECUNITID | 辅助单位内码 | int | - | ✓ |  |
| 70 | FBASEUNITNAME | 基本单位名称 | nvarchar(100) | 100 |  |  |
| 71 | FSTOCKUNITNAME | 库存单位名称 | nvarchar(100) | 100 |  |  |
| 72 | FSECUNITNAME | 辅助单位名称 | nvarchar(100) | 100 |  |  |
| 73 | FBASEQCQTY | 基本单位期初数量 | decimal(23,10) | 23 | ✓ |  |
| 74 | FBASEQCPRICE | 基本单位期初单价 | decimal(23,10) | 23 | ✓ |  |
| 75 | FSTOCKQCQTY | 库存单位期初数量 | decimal(23,10) | 23 | ✓ |  |
| 76 | FSTOCKQCPRICE | 库存单位期初单价 | decimal(23,10) | 23 | ✓ |  |
| 77 | FSECQCQTY | 辅助单位期初数量 | decimal(23,10) | 23 | ✓ |  |
| 78 | FSECQCPRICE | 辅助单位期初单价 | decimal(23,10) | 23 | ✓ |  |
| 79 | FQCAMOUNT | 期初金额 | decimal(23,10) | 23 | ✓ |  |
| 80 | FBASEINQTY | 基本单位收入数量 | decimal(23,10) | 23 | ✓ |  |
| 81 | FBASEINPRICE | 基本单位收入单价 | decimal(23,10) | 23 | ✓ |  |
| 82 | FSTOCKINQTY | 库存单位收入数量 | decimal(23,10) | 23 | ✓ |  |
| 83 | FSTOCKINPRICE | 库存单位收入单据 | decimal(23,10) | 23 | ✓ |  |
| 84 | FSECINQTY | 辅助单位收入数量 | decimal(23,10) | 23 | ✓ |  |
| 85 | FSECINPRICE | 辅助单位收入单价 | decimal(23,10) | 23 | ✓ |  |
| 86 | FINAMOUNT | 收入金额 | decimal(23,10) | 23 | ✓ |  |
| 87 | FBASEOUTQTY | 基本单位发出数量 | decimal(23,10) | 23 | ✓ |  |
| 88 | FBASEOUTPRICE | 基本单位发出单价 | decimal(23,10) | 23 | ✓ |  |
| 89 | FSTOCKOUTQTY | 库存单位发出数量 | decimal(23,10) | 23 | ✓ |  |
| 90 | FSTOCKOUTPRICE | 库存单位发出单价 | decimal(23,10) | 23 | ✓ |  |
| 91 | FSECOUTQTY | 辅助单位发出数量 | decimal(23,10) | 23 | ✓ |  |
| 92 | FSECOUTPRICE | 辅助单位发出单价 | decimal(23,10) | 23 | ✓ |  |
| 93 | FOUTAMOUNT | 发出金额 | decimal(23,10) | 23 | ✓ |  |
| 94 | FBASEJCQTY | 基本单位结存数量 | decimal(23,10) | 23 | ✓ |  |
| 95 | FBASEJCPRICE | 基本单位结存单价 | decimal(23,10) | 23 | ✓ |  |
| 96 | FSTOCKJCQTY | 库存单位结存数量 | decimal(23,10) | 23 | ✓ |  |
| 97 | FSTOCKJCPRICE | 库存单位结存单价 | decimal(23,10) | 23 | ✓ |  |
| 98 | FSECJCQTY | 辅助单位结存数量 | decimal(23,10) | 23 | ✓ |  |
| 99 | FSECJCPRICE | 辅助单位结存单价 | decimal(23,10) | 23 | ✓ |  |
| 100 | FJCAMOUNT | 结存金额 | decimal(23,10) | 23 | ✓ |  |
| 101 | FNOTE | 备注 | nvarchar(1000) | 1000 |  |  |
| 102 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 103 | FSRCBILLTYPEID | 源单类型 | varchar(36) | 36 | ✓ |  |
| 104 | FSRCBILLTYPE | 源单类型名称 | varchar(160) | 160 | ✓ |  |
| 105 | FSRCBILLNO | 源单编号 | nvarchar(160) | 160 | ✓ |  |
| 106 | FCUSTID | 客户ID | int | - | ✓ |  |
| 107 | FCUSTRNAME | 客户名称 | nvarchar(510) | 510 | ✓ |  |
| 108 | FSUPPLIERID | 供应商ID | int | - | ✓ |  |
| 109 | FSUPPLIERNAME | 供应商名称 | nvarchar(510) | 510 | ✓ |  |
| 110 | FSTOCKLOCIDR | 仓位(弹性域) | int | - | ✓ |  |
| 111 | FAUXPROPIDR | 辅助属性(弹性域) | int | - | ✓ |  |

### 163. `TM_STK_RPTLIST` — TM_STK_RPTLIST(库存报表分页临时表)

- 字段 **63** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGUID | 唯一码 | varchar(36) | 36 |  |  |
| 2 | FSTOCKORGID | 库存组织内码 | int | - |  |  |
| 3 | FSTOCKORGNUMBER | 库存组织编码 | nvarchar(100) | 100 |  |  |
| 4 | FSTOCKORGNAME | 库存组织名称 | nvarchar(100) | 100 |  |  |
| 5 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 6 | FOWNERTYPENAME | 货主类型名称 | nvarchar(100) | 100 |  |  |
| 7 | FOWNERID | 货主内码 | int | - |  |  |
| 8 | FOWNERNUMBER | 货主编码 | nvarchar(100) | 100 |  |  |
| 9 | FOWNERNAME | 货主名称 | nvarchar(255) | 255 |  |  |
| 10 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 11 | FKEEPERTYPENAME | 保管者类型名称 | nvarchar(100) | 100 |  |  |
| 12 | FKEEPERID | 保管者内码 | int | - | ✓ |  |
| 13 | FKEEPERNUMBER | 保管者编码 | nvarchar(100) | 100 |  |  |
| 14 | FKEEPERNAME | 保管者名称 | nvarchar(255) | 255 |  |  |
| 15 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 16 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 17 | FBOMID | BOM | int | - |  |  |
| 18 | FBOMNO | BOM编码 | nvarchar(100) | 100 |  |  |
| 19 | FAUXPROPID | 辅助属性内码 | int | - | ✓ |  |
| 20 | FAUXPROP | 辅助属性 | nvarchar(1000) | 1000 | ✓ |  |
| 21 | FSTOCKLOCID | 仓位内码 | int | - | ✓ |  |
| 22 | FSTOCKLOC | 仓位 | nvarchar(100) | 100 |  |  |
| 23 | FSTOCKPOSNUMBER | 位置 | nvarchar(100) | 100 |  |  |
| 24 | FMATERIALGROUP_FNUMBER | 物料分组编码 | nvarchar(255) | 255 | ✓ |  |
| 25 | FMATERIALGROUP | 物料分组 | nvarchar(255) | 255 | ✓ |  |
| 26 | FMATERIALTYPEID | 物料类型 | int | - |  |  |
| 27 | FMATERIALTYPENAME | 物料类型名称 | nvarchar(100) | 100 |  |  |
| 28 | FMATERIALID | 物料内码 | int | - |  |  |
| 29 | FMATERIALNUMBER | 物料编码 | nvarchar(100) | 100 |  |  |
| 30 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 31 | FMATERIALMODEL | 规格型号 | nvarchar(510) | 510 |  |  |
| 32 | FLOTNO | 批号 | nvarchar(255) | 255 | ✓ |  |
| 33 | FDEPARTMENTNAME | 部门名称 | nvarchar(255) | 255 |  |  |
| 34 | FSTOCKID | 仓库内码 | int | - |  |  |
| 35 | FSTOCKNUMBER | 仓库编码 | nvarchar(100) | 100 |  |  |
| 36 | FSTOCKNAME | 仓库名称 | nvarchar(100) | 100 |  |  |
| 37 | FSTOCKSTATUSID | 库存状态内码 | int | - |  |  |
| 38 | FSTOCKSTATUSNUMBER | 库存状态编码 | nvarchar(100) | 100 |  |  |
| 39 | FSTOCKSTATUSNAME | 库存状态名称 | nvarchar(100) | 100 |  |  |
| 40 | FFORMID | 单据类别 | varchar(36) | 36 |  |  |
| 41 | FBILLNAME | 单据名称 | varchar(100) | 100 |  |  |
| 42 | FBILLID | 单据内码 | int | - |  |  |
| 43 | FBILLNO | 单据编号 | nvarchar(100) | 100 |  |  |
| 44 | FBILLTYPE | 单据类型 | varchar(36) | 36 |  |  |
| 45 | FBILLTYPENAME | 单据类型名称 | nvarchar(100) | 100 |  |  |
| 46 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 47 | FORDERBY | 排序码 | int | - |  |  |
| 48 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 49 | FNOTE | 备注 | nvarchar(1000) | 1000 |  |  |
| 50 | FBASEUNITNAME | 基本单位名称 | nvarchar(100) | 100 |  |  |
| 51 | FSTOCKUNITNAME | 库存单位名称 | nvarchar(100) | 100 |  |  |
| 52 | FSECUNITNAME | 辅单位名称 | nvarchar(100) | 100 |  |  |
| 53 | FBILLSEQID | 行号 | int | - | ✓ |  |
| 54 | FDATE | 日期 | datetime | - |  |  |
| 55 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 56 | FERPCLSID | 物料属性 | nvarchar(100) | 100 |  |  |
| 57 | FSRCBILLTYPEID | 源单类型 | varchar(36) | 36 | ✓ |  |
| 58 | FSRCBILLTYPE | 源单类型名称 | varchar(160) | 160 | ✓ |  |
| 59 | FCUSTID | 客户ID | int | - | ✓ |  |
| 60 | FSRCBILLNO | 源单编号 | nvarchar(160) | 160 | ✓ |  |
| 61 | FSUPPLIERID | 供应商ID | int | - | ✓ |  |
| 62 | FCUSTRNAME | 客户名称 | nvarchar(510) | 510 | ✓ |  |
| 63 | FSUPPLIERNAME | 供应商名称 | nvarchar(510) | 510 | ✓ |  |

### 164. `TM_STK_SNCODERRULES` — TM_STK_SNCODERRULES(序列号批量获取规则临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料 | int | - |  |  |
| 2 | FORGID | 组织 | int | - |  |  |
| 3 | FCODERULEID | 规则内码 | int | - | ✓ |  |

### 165. `TM_STK_SNCROSSQUERY` — TM_STK_SNCROSSQUERY(序列号串号查询过滤临时表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSEQ | 序号 | int | - |  |  |
| 2 | FSERIAL | 序列号 | nvarchar(255) | 255 |  |  |
| 3 | FINMATERIAL | 物料 | nvarchar(255) | 255 |  |  |
| 4 | FINCUST | 客户 | nvarchar(255) | 255 |  |  |
| 5 | FINSTOCK | 仓库 | nvarchar(255) | 255 |  |  |
| 6 | FINA | 备查项A | nvarchar(255) | 255 |  |  |
| 7 | FINB | 备查项B | nvarchar(255) | 255 |  |  |
| 8 | FINC | 备查项C | nvarchar(255) | 255 |  |  |
| 9 | FIND | 备查项D | nvarchar(255) | 255 |  |  |
| 10 | FINE | 备查项E | nvarchar(255) | 255 |  |  |

### 166. `TM_STK_SPCOMGETSTOCKS` — TM_STK_SPCOMGETSTOCKS（简单生产获取仓库临时表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 组织ID | int | - |  |  |
| 2 | FSTOCKID | 仓库ID | int | - |  |  |

### 167. `TM_STK_SPOVERPICKVALID` — TM_STK_SPOVERPICKVALID(简单领料超发校验)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDataEntityIndex | 实体索引 | int | - | ✓ |  |
| 2 | FBillNo | 单据编号 | nvarchar(50) | 50 | ✓ |  |
| 3 | FBillId | 单据内码 | int | - | ✓ |  |
| 4 | FSeq | 序号 | int | - | ✓ |  |
| 5 | FSId | 关联内码 | int | - | ✓ |  |
| 6 | FAppQty | 应发数量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FActualQty | 实发数量 | decimal(23,10) | 23 | ✓ |  |

### 168. `TM_STK_STARTSTOCKTMP` — TM_STK_STARTSTOCKTMP(启用库存管理临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 组织内码 | int | - | ✓ |  |
| 2 | FVALUE | 设置值 | nvarchar(255) | 255 | ✓ |  |
| 3 | FCATEGORY | 业务类型 | varchar(30) | 30 | ✓ |  |
| 4 | FKEY | 键值 | varchar(30) | 30 | ✓ |  |

### 169. `TM_STK_STKCLOPREBALDATE` — TM_STK_STKCLOPREBALDATE（库存组织上次结存日期临时表）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 2 | FBALDATE | 结存日期 | datetime | - |  |  |
| 3 | FBALTYPE | 结存类型 | int | - | ✓ |  |

### 170. `TM_STK_STKCLOSEBAL` — TM_STK_STKCLOSEBAL(库存关账余额临时表)

- 字段 **26** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 2 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 | ✓ |  |
| 3 | FOWNERID | 货主 | int | - | ✓ |  |
| 4 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 5 | FKEEPERID | 保管者 | int | - | ✓ |  |
| 6 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 7 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 8 | FMATERIALID | 物料 | int | - | ✓ |  |
| 9 | FBOMID | BOM | int | - | ✓ |  |
| 10 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 11 | FMTONO | MTO | nvarchar(255) | 255 | ✓ |  |
| 12 | FPROJECTNO | 项目编号 | nvarchar(30) | 30 | ✓ |  |
| 13 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 14 | FSECUNITID | 辅助单位 | int | - | ✓ |  |
| 15 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 16 | FLOT | 批号 | int | - | ✓ |  |
| 17 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 18 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 19 | FBASEENDQTY | 基本结存数量 | decimal(23,10) | 23 | ✓ |  |
| 20 | FSECENDQTY | 辅助结存数量 | decimal(23,10) | 23 | ✓ |  |
| 21 | FBASEBEGQTY | 基本期初数量 | decimal(23,10) | 23 | ✓ |  |
| 22 | FSECBEGQTY | 辅助期初数量 | decimal(23,10) | 23 | ✓ |  |
| 23 | FBASERECEIVEQTY | 基本收入数量 | decimal(23,10) | 23 | ✓ |  |
| 24 | FSECRECEIVEQTY | 辅助收入数量 | decimal(23,10) | 23 | ✓ |  |
| 25 | FBASESENDQTY | 基本发出数量 | decimal(23,10) | 23 | ✓ |  |
| 26 | FSECSENDQTY | 辅助发出数量 | decimal(23,10) | 23 |  |  |

### 171. `TM_STK_STKCLOSEDATE` — TM_STK_STKCLOSEDATE(库存关账日期临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 库存组织 | int | - | ✓ |  |
| 2 | FCLOSEDATE | 关账日期 | datetime | - |  |  |

### 172. `TM_STK_STKCLOSERET` — TM_STK_STKCLOSERET(库存关账结果临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 组织 | int | - | ✓ |  |
| 2 | FSTARTDATE | 启用日期 | datetime | - |  |  |

### 173. `TM_STK_STKINITRET` — TM_STK_STKINITRET(结束初始化临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 组织 | int | - | ✓ |  |
| 2 | FSTARTDATE | 启用日期 | datetime | - |  |  |

### 174. `TM_STK_STOCKCHECKINV` — TM_STK_STOCKCHECKINV(即时库存校对库存数据临时表)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 内码 | varchar(36) | 36 |  |  |
| 2 | FStockOrgId | 库存组织 | int | - |  |  |
| 3 | FKeeperTypeId | 保管者类型 | varchar(36) | 36 |  |  |
| 4 | FKeeperId | 保管者 | int | - |  |  |
| 5 | FOwnerTypeId | 货主类型 | varchar(36) | 36 |  |  |
| 6 | FOwnerId | 货主 | int | - |  |  |
| 7 | FStockId | 仓库 | int | - |  |  |
| 8 | FStockLocId | 仓位 | int | - |  |  |
| 9 | FMaterialId | 物料 | int | - |  |  |
| 10 | FBaseUnitId | 基本单位 | int | - |  |  |
| 11 | FStockUnitId | 库存单位 | int | - |  |  |
| 12 | FSecUnitId | 辅助单位 | int | - |  |  |
| 13 | FAuxPropId | 辅助属性 | int | - |  |  |
| 14 | FStockStatusId | 库存状态 | int | - |  |  |
| 15 | FLot | 批号 | int | - |  |  |
| 16 | FBOMId | BOM | int | - |  |  |
| 17 | FMtoNo | MTO | nvarchar(255) | 255 |  |  |
| 18 | FProjectNo | 项目编号 | nvarchar(30) | 30 |  |  |
| 19 | FProduceDate | 生产日期 | datetime | - |  |  |
| 20 | FExpiryDate | 有效期至 | datetime | - |  |  |
| 21 | FBaseQty | 基本单位数量 | decimal(23,10) | 23 |  |  |
| 22 | FSecQty | 辅助单位数量 | decimal(23,10) | 23 |  |  |

### 175. `TM_STK_SUMFJCAMOUNT` — TM_STK_SUMFJCAMOUNT(汇总负结余数量临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FIDENTITYID | 主键标识字段 | int | - | ✓ |  |
| 2 | FJCAMOUNT | 负结余汇总结果 | decimal(18,8) | 18 |  |  |
| 3 | FORDERBY | 排序字段 | decimal(18,8) | 18 |  |  |

### 176. `TM_STK_StkCycleBakInvId` — TM_STK_StkCycleBakInvId(周期盘点表备份即时库存Id)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FINVENTORYID | 即时库存内码 | varchar(36) | 36 | ✓ |  |
| 2 | FSCHEMEID | 周期盘点表内码 | int | - | ✓ |  |
| 3 | FENTRYID | 盘点表分组内码 | int | - | ✓ | PK |

### 177. `TM_STK_StkSchemaBakInvId` — TM_STK_StkSchemaBakInvId(盘点方案备份即时库存Id表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FINVENTORYID | 即时库存内码 | varchar(36) | 36 | ✓ |  |
| 2 | FSCHEMEID | 方案Id | int | - | ✓ |  |
| 3 | FBACKUPTYPE | 备份类型 | varchar(20) | 20 | ✓ |  |
| 4 | FNOTINCLUDEFORBIDMAT | 禁用物料不参与盘点 | char(1) | 1 | ✓ |  |

### 178. `TM_STK_TANSSTATUSVALIDATE` — TM_STK_TANSSTATUSVALIDATE(分步式调拨单库存状态校验临时表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 单据分录内码 | int | - | ✓ | PK |
| 3 | FENTRYSEQ | 分录行号 | int | - | ✓ |  |
| 4 | FSTOCKSTATUSID | 库存状态内码 | int | - | ✓ |  |
| 5 | FSID | 源单分录内码 | int | - | ✓ |  |

### 179. `TM_STK_TANSSTATUSVALIDATE2` — TM_STK_TANSSTATUSVALIDATE2(分步式调拨单库存状态校验临时表)2

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 单据分录内码 | int | - | ✓ | PK |
| 3 | FENTRYSEQ | 分录行号 | int | - | ✓ |  |
| 4 | FSTOCKSTATUSID | 库存状态内码 | int | - | ✓ |  |
| 5 | FSID | 源单分录内码 | int | - | ✓ |  |

### 180. `TM_STK_TRANSINSNVALI` — TM_STK_TRANSINSNVALI（分布调入序列号校验器调入表）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLID | 单据内码 | int | - | ✓ |  |
| 2 | FSNNUMBER | 序列号 | nvarchar(100) | 100 | ✓ |  |
| 3 | FSRCID | 源单内码 | int | - | ✓ |  |

### 181. `TM_STK_TRANSINSNVALO` — TM_STK_TRANSINSNVALO（分布调入序列号校验器调出表）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FNUMBER | 序列号 | nvarchar(255) | 255 | ✓ |  |
| 2 | FSRCID | 源单内码 | int | - | ✓ |  |

### 182. `TM_STK_UNLOCKSTK` — TM_STK_UNLOCKSTK(保存解锁记录临时表)

- 字段 **43** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FLINKID | 预留关系内码 | int | - | ✓ |  |
| 3 | FLINKENTRYID | 预留关系分录内码 | int | - | ✓ |  |
| 4 | FINVDETAILID | 即时库存内码 | varchar(36) | 36 | ✓ |  |
| 5 | FOBJECTID | 业务对象Form内码 | varchar(36) | 36 | ✓ |  |
| 6 | FBILLTYPEID | 单据类型内码 | varchar(36) | 36 | ✓ |  |
| 7 | FBILLNO | 单据编号 | nvarchar(100) | 100 | ✓ |  |
| 8 | FBILLID | 单据内码 | varchar(36) | 36 | ✓ |  |
| 9 | FENTIRYKEY | 实体Key | varchar(80) | 80 | ✓ |  |
| 10 | FBILLSEQ | 单据序号 | int | - | ✓ |  |
| 11 | FBILLDETAILID | 单据分录内码 | varchar(36) | 36 | ✓ |  |
| 12 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 13 | FSTOCKORGID | 库存组织内码 | int | - | ✓ |  |
| 14 | FBOMID | BOM | int | - | ✓ |  |
| 15 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 | ✓ |  |
| 16 | FPROJECTNO | 项目编号 | nvarchar(100) | 100 | ✓ |  |
| 17 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 18 | FLOT | 批号 | int | - | ✓ |  |
| 19 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 | ✓ |  |
| 20 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 21 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 22 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 23 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 24 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 | ✓ |  |
| 25 | FOWNERID | 货主 | int | - | ✓ |  |
| 26 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 27 | FKEEPERID | 保管者 | int | - | ✓ |  |
| 28 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 29 | FUNITID | 单位 | int | - | ✓ |  |
| 30 | FLOCKQTY | 锁库数量 | decimal(23,10) | 23 | ✓ |  |
| 31 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 32 | FBASELOCKQTY | 基本单位锁库数量 | decimal(23,10) | 23 | ✓ |  |
| 33 | FSECUNITID | 辅助单位 | int | - | ✓ |  |
| 34 | FSECLOCKQTY | 辅助单位锁库数量 | decimal(23,10) | 23 | ✓ |  |
| 35 | FDEMANDORGID | 需求组织 | int | - | ✓ |  |
| 36 | FDEMANDMATERIALID | 需求物料内码 | int | - | ✓ |  |
| 37 | FDEMANDBASEUNITID | 需求基本单位 | int | - | ✓ |  |
| 38 | FDEMANDDATETIME | 需求日期 | datetime | - |  |  |
| 39 | FISMTO | 物料是否MTO | char(1) | 1 | ✓ |  |
| 40 | FRESERVEDATE | 锁库日期 | datetime | - |  |  |
| 41 | FRESERVEDAYS | 锁库天数 | int | - | ✓ |  |
| 42 | FRELEASEDATE | 预计解锁日期 | datetime | - |  |  |
| 43 | FUnLockNote | 解锁备注 | nvarchar(255) | 255 |  |  |

### 183. `TM_STK_UpdateLotDelIdTmp` — TM_STK_UpdateLotDelIdTmp(更新批号主档待删除数据临时表)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 批号内码 | int | - |  | PK |

### 184. `TM_STK_UpdateStockFlag` — TM_STK_UpdateStockFlag(库存更新标志临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 单据内码 | int | - | ✓ |  |
| 2 | FFlag | 库存更新标志 | char(1) | 1 | ✓ |  |

### 185. `TM_STK_UpdateStockQty` — TM_STK_UpdateStockQty(库存更新数量临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FINVENTORYID | 即时库存内码 | varchar(36) | 36 | ✓ |  |
| 2 | FBaseQty | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 3 | FSecQty | 辅助单位数量 | decimal(23,10) | 23 | ✓ |  |

### 186. `TM_STK_UpdateStockToTemp` — TM_STK_UpdateStockToTemp(库存更新服务临时数据表)

- 字段 **34** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FINVENTORYID | 即时库存内码 | varchar(36) | 36 | ✓ |  |
| 2 | FTRANID | 事务ID | varchar(36) | 36 | ✓ |  |
| 3 | FSOURFORMID | 单据类别ID | varchar(36) | 36 | ✓ |  |
| 4 | FSOURENTITYKEY | 更新标志所在实体Key | varchar(36) | 36 | ✓ |  |
| 5 | FSOURQTYFIELDKEY | 数量字段Key | varchar(36) | 36 | ✓ |  |
| 6 | FSOURSECQTYFIELDKEY | 辅助数量字段Key | varchar(36) | 36 | ✓ |  |
| 7 | FSOURBILLID | 单据内码 | int | - | ✓ |  |
| 8 | FSOURENTRYID | 分录内码 | int | - | ✓ |  |
| 9 | FOPERATIONNUMBER | 操作编码 | varchar(36) | 36 | ✓ |  |
| 10 | FSTOCKORGID | 库存组织内码 | int | - | ✓ |  |
| 11 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 12 | FKEEPERID | 保管者 | int | - | ✓ |  |
| 13 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 | ✓ |  |
| 14 | FOWNERID | 货主 | int | - | ✓ |  |
| 15 | FSTOCKID | 仓库内码 | int | - | ✓ |  |
| 16 | FSTOCKLOCID | 仓位内码 | int | - | ✓ |  |
| 17 | FAUXPROPID | 辅助属性内码 | int | - | ✓ |  |
| 18 | FSTOCKSTATUSID | 库存状态内码 | int | - | ✓ |  |
| 19 | FLOT | 批号 | int | - | ✓ |  |
| 20 | FBOMID | BOM | int | - | ✓ |  |
| 21 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 | ✓ |  |
| 22 | FPROJECTNO | 项目编号 | nvarchar(30) | 30 | ✓ |  |
| 23 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 24 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 25 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 26 | FBASEQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 27 | FSECQTY | 辅助单位数量 | decimal(23,10) | 23 | ✓ |  |
| 28 | FSTOCKUNITID | 库存单位 | int | - | ✓ |  |
| 29 | FMATERIALID | 物料 | int | - | ✓ |  |
| 30 | FSECUNITID | 辅助单位 | int | - | ✓ |  |
| 31 | FISCHARGEOFF | 是否是冲销 | char(1) | 1 | ✓ |  |
| 32 | FOBJECTTYPEID | 业务对象ID | varchar(36) | 36 | ✓ |  |
| 33 | FMINUSID | 负库存检查数据ID | varchar(36) | 36 | ✓ |  |
| 34 | FINVLOGID | 库存更新日志数据ID | varchar(36) | 36 | ✓ |  |

### 187. `TM_STK_WarnSafeRptTable` — TM_STK_WarnSafeRptTable(安全库存预警临时表)

- 字段 **32** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGUID | FGUID | VARCHAR(36) | 36 | ✓ |  |
| 2 | FSTOCKORGID | 库存组织ID | INT | - |  |  |
| 3 | FStockOrgNumber | 库存组织编码 | NVARCHAR(80) | 80 |  |  |
| 4 | FStockOrgName | 库存组织名称 | NVARCHAR(80) | 80 |  |  |
| 5 | FStockID | 仓库ID | INT | - |  |  |
| 6 | FStockNumber | 仓库编码 | NVARCHAR(80) | 80 |  |  |
| 7 | FStockName | 仓库名称 | NVARCHAR(80) | 80 |  |  |
| 8 | FMATERIALID | 物料ID | INT | - |  |  |
| 9 | FMaterialNumber | 物料编码 | NVARCHAR(80) | 80 |  |  |
| 10 | FMaterialName | 物料名称 | NVARCHAR(255) | 255 |  |  |
| 11 | FFORBIDSTATUS | 禁用状态 | CHAR(1) | 1 |  |  |
| 12 | FMaterialModel | 规格型号 | NVARCHAR(510) | 510 |  |  |
| 13 | FErpClsID | 物料属性 | INT | - |  |  |
| 14 | FMaterialGroup | 物料分组 | NVARCHAR(255) | 255 |  |  |
| 15 | FMaterialGroup_FNumber | 物料分组编码 | NVARCHAR(255) | 255 |  |  |
| 16 | FMaterialGroupName | 物料分组名称 | NVARCHAR(100) | 100 |  |  |
| 17 | FMATERIALTYPEID | 存货类别 | INT | - |  |  |
| 18 | FMaterialTypeName | 存货类别名称 | NVARCHAR(100) | 100 |  |  |
| 19 | FBASEUNITID | 基本单位ID | INT | - |  |  |
| 20 | FBaseUnitName | 基本单位 | NVARCHAR(80) | 80 |  |  |
| 21 | FStockUnitID | 库存单位ID | INT | - |  |  |
| 22 | FSTOCKUNITNAME | 库存单位 | NVARCHAR(80) | 80 |  |  |
| 23 | FBASEUNITPRE | 基本单位精度 | INT | - | ✓ |  |
| 24 | FSTOCKUNITPRE | 库存单位精度 | INT | - | ✓ |  |
| 25 | FReqBaseQty | 申请数量(基本单位) | DECIMAL(23,10) | 23 | ✓ |  |
| 26 | FSafeBaseQty | 安全库存数量(基本单位) | DECIMAL(23,10) | 23 | ✓ |  |
| 27 | FSafeStockQty | 安全库存数量(库存单位) | DECIMAL(23,10) | 23 | ✓ |  |
| 28 | FBaseQty | 库存量(基本单位) | DECIMAL(23,10) | 23 | ✓ |  |
| 29 | FStockQty | 库存量(库存单位) | DECIMAL(23,10) | 23 | ✓ |  |
| 30 | FDiffereceBaseQty | 差异数量(基本单位) | DECIMAL(23,10) | 23 | ✓ |  |
| 31 | FDiffereceStockQty | 差异数量(库存单位) | DECIMAL(23,10) | 23 | ✓ |  |
| 32 | FDiffereceRate | 差异率% | DECIMAL(23,10) | 23 | ✓ |  |

### 188. `TM_STK_WarnSafeService` — TM_STK_WarnSafeService(安全库存预警服务)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | VARCHAR(36) | 36 | ✓ | PK |
| 2 | FErpClsID | 物料属性 | varchar(2) | 2 |  |  |
| 3 | FMATERIALID | 物料编码 | INT | - | ✓ |  |
| 4 | FBASEQTY | 基本单位数量 | DECIMAL(23,10) | 23 | ✓ |  |
| 5 | FBASEUNITID | 基本单位 | INT | - | ✓ |  |
| 6 | FSTOCKORGID | 库存组织编码 | INT | - | ✓ |  |
| 7 | FREQBASEQTY | 基本单位申请数量 | DECIMAL(23,10) | 23 | ✓ |  |
| 8 | FSTOCKUNITID | 库存单位 | INT | - | ✓ |  |

## 三、本模块外键清单

_本模块无外键记录（TM_ 中间层或仅由应用维护关联）。_
