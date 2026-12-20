# 分类 14：CRM

> 表数 **124** ｜ 字段总数 **1372** ｜ 本模块外键 **17** ｜ 索引：`00-总览与索引.md`
> 定位：客户关系管理

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `T_CRM_CONTRACT` | T_CRM_CONTRACT(销售合同) | 37 | 6 | 6 | 0 |
| 2 | `T_CRM_Activity` | T_CRM_Activity(活动) | 35 | 3 | 3 | 0 |
| 3 | `T_CRM_Clue` | T_CRM_Clue(线索) | 25 | 2 | 2 | 0 |
| 4 | `T_CRM_Segmentation` | T_CRM_Segmentation(客户细分表) | 13 | 2 | 2 | 0 |
| 5 | `T_CRM_Workplan` | T_CRM_Workplan(工作计划) | 22 | 2 | 2 | 0 |
| 6 | `T_CRM_Contact` | T_CRM_Contact(联系人) | 18 | 1 | 1 | 0 |
| 7 | `T_CRM_CustMerge` | T_CRM_CustMerge(客户合并) | 27 | 1 | 1 | 0 |
| 8 | `T_CRM_ActivityExecutor` | T_CRM_ActivityExecutor(活动执行人) | 3 | 1 | 0 | 1 |
| 9 | `T_CRM_ActivityHandle` | T_CRM_ActivityHandle(活动处理记录) | 7 | 1 | 0 | 1 |
| 10 | `T_CRM_ActivityLog` | T_CRM_ActivityLog(活动处理日志) | 6 | 1 | 0 | 1 |
| 11 | `T_CRM_CONTRACTCLAUSE` | T_CRM_CONTRACTCLAUSE(单据体_合同条款) | 5 | 1 | 0 | 1 |
| 12 | `T_CRM_CONTRACTENTRY` | T_CRM_CONTRACTENTRY(单据体_合同明细) | 24 | 1 | 0 | 1 |
| 13 | `T_CRM_CONTRACTENTRY_F` | T_CRM_CONTRACTENTRY_F(合同明细_拆分表_财务信息) | 21 | 1 | 0 | 1 |
| 14 | `T_CRM_CONTRACTENTRY_R` | T_CRM_CONTRACTENTRY_R(合同明细_拆分表_关联关系) | 9 | 1 | 0 | 1 |
| 15 | `T_CRM_CONTRACTFIN` | T_CRM_CONTRACTFIN(子单据头_财务信息) | 24 | 1 | 0 | 1 |
| 16 | `T_CRM_CONTRACTPLAN` | T_CRM_CONTRACTPLAN(单据体_收款计划) | 12 | 1 | 0 | 1 |
| 17 | `T_CRM_Clue_Contact` | T_CRM_Clue_Contact(线索联系人) | 9 | 1 | 0 | 1 |
| 18 | `T_CRM_Clue_Cust` | T_CRM_Clue_Cust(线索客户) | 9 | 1 | 0 | 1 |
| 19 | `T_CRM_CustMerge_L` | T_CRM_CustMerge_L(客户合并) | 7 | 1 | 0 | 1 |
| 20 | `T_CRM_Relater` | T_CRM_Relater(关系人) | 6 | 1 | 0 | 1 |
| 21 | `T_CRM_SegmentationEntity` | T_CRM_SegmentationEntity(客户细分联系人) | 4 | 1 | 0 | 1 |
| 22 | `T_CRM_Segmentation_L` | T_CRM_Segmentation_L(客户细分多语言表) | 5 | 1 | 0 | 1 |
| 23 | `T_CRM_WorkplanMark` | T_CRM_WorkplanMark(批阅记录) | 5 | 1 | 0 | 1 |
| 24 | `T_CRM_WorkplanMarkUser` | T_CRM_WorkplanMarkUser(工作计划批阅人) | 3 | 1 | 0 | 1 |
| 25 | `T_CRM_Activity_LK` | T_CRM_Activity_LK(活动关联表) | 9 | 0 | 0 | 0 |
| 26 | `T_CRM_AlarmCondition` | T_CRM_AlarmCondition(监控条件) | 5 | 0 | 0 | 0 |
| 27 | `T_CRM_Allocations` | T_CRM_Allocations(协作分配) | 4 | 0 | 0 | 0 |
| 28 | `T_CRM_AllocationsEntry` | T_CRM_AllocationsEntry(协作分配明细表) | 27 | 0 | 0 | 0 |
| 29 | `T_CRM_BumpAnalysisResult` | T_CRM_BumpAnalysisResult(撞单数据表) | 7 | 0 | 0 | 0 |
| 30 | `T_CRM_BumpAnalysisSet` | T_CRM_BumpAnalysisSet(撞单分析设置) | 3 | 0 | 0 | 0 |
| 31 | `T_CRM_BumpAnalysisSetEntry` | T_CRM_BumpAnalysisSetEntry(撞单分析设置明细) | 7 | 0 | 0 | 0 |
| 32 | `T_CRM_COMPUTESQL` | T_CRM_COMPUTESQL(客户金字塔计算取数表) | 4 | 0 | 0 | 0 |
| 33 | `T_CRM_CONTRACTDISCDETAIL` | T_CRM_CONTRACTDISCDETAIL(销售合同折扣明细表) | 10 | 0 | 0 | 0 |
| 34 | `T_CRM_CONTRACTENTRY_CRE` | T_CRM_CONTRACTENTRY_CRE(合同明细_信用控制) | 11 | 0 | 0 | 0 |
| 35 | `T_CRM_CONTRACTENTRY_LK` | T_CRM_CONTRACTENTRY_LK(销售合同关联表) | 9 | 0 | 0 | 0 |
| 36 | `T_CRM_CUSTRANK` | T_CRM_CUSTRANK(客户价值) | 4 | 0 | 0 | 0 |
| 37 | `T_CRM_CalendarItems` | T_CRM_CalendarItems(日历事项) | 7 | 0 | 0 | 0 |
| 38 | `T_CRM_CalendarItems_L` | T_CRM_CalendarItems_L(日历事项多语言) | 5 | 0 | 0 | 0 |
| 39 | `T_CRM_CalendarMe` | T_CRM_CalendarMe(我的日历) | 4 | 0 | 0 | 0 |
| 40 | `T_CRM_CalendarOthers` | T_CRM_CalendarOthers(他人日历) | 3 | 0 | 0 | 0 |
| 41 | `T_CRM_CalendarSetting` | T_CRM_CalendarSetting(日历设置) | 13 | 0 | 0 | 0 |
| 42 | `T_CRM_ComputeOptions` | T_CRM_ComputeOptions(客户价值计算方案) | 8 | 0 | 0 | 0 |
| 43 | `T_CRM_ComputeOptions_L` | T_CRM_ComputeOptions_L(客户价值计算方案多语言表) | 4 | 0 | 0 | 0 |
| 44 | `T_CRM_CustRelaTable` | T_CRM_CustRelaTable(合并客户相关表) | 2 | 0 | 0 | 0 |
| 45 | `T_CRM_Customer` | T_CRM_Customer(CRM客户表) | 23 | 0 | 0 | 0 |
| 46 | `T_CRM_DataRule` | T_CRM_DataRule(CRM数据权限配置表) | 5 | 0 | 0 | 0 |
| 47 | `T_CRM_DataRuleDeptEntry` | T_CRM_DataRuleDeptEntry(其它有权限部门表) | 3 | 0 | 0 | 0 |
| 48 | `T_CRM_DataRuleEmpEntry` | T_CRM_DataRuleEmpEntry(其它有权限员工表) | 3 | 0 | 0 | 0 |
| 49 | `T_CRM_DataRuleEntry` | T_CRM_DataRuleEntry(CRM数据权限配置明细表) | 8 | 0 | 0 | 0 |
| 50 | `T_CRM_HandleRecord` | T_CRM_HandleRecord(服务工单处理记录) | 12 | 0 | 0 | 0 |
| 51 | `T_CRM_HandleTrack` | T_CRM_HandleTrack(处理跟踪) | 10 | 0 | 0 | 0 |
| 52 | `T_CRM_KMPSyncSetting` | T_CRM_KMPSyncSetting(数据同步设置) | 9 | 0 | 0 | 0 |
| 53 | `T_CRM_KMPSyncSetting_L` | T_CRM_KMPSyncSetting_L(数据同步设置多语言) | 5 | 0 | 0 | 0 |
| 54 | `T_CRM_LATESTINFOCONFIG` | T_CRM_LATESTINFOCONFIG(业务动态配置表) | 6 | 0 | 0 | 0 |
| 55 | `T_CRM_LATESTINFOCONFIG_L` | T_CRM_LATESTINFOCONFIG_L(业务动态配置多语言表) | 4 | 0 | 0 | 0 |
| 56 | `T_CRM_LATESTINFOFILTER` | T_CRM_LATESTINFOFILTER(业务动态过滤表) | 3 | 0 | 0 | 0 |
| 57 | `T_CRM_LatestInfo` | T_CRM_LatestInfo(业务动态) | 11 | 0 | 0 | 0 |
| 58 | `T_CRM_LatestInfo_Imagess` | T_CRM_LatestInfo_Imagess(业务动态单据体) | 3 | 0 | 0 | 0 |
| 59 | `T_CRM_MATERIAL` | T_CRM_MATERIAL(物料-服务页签) | 6 | 0 | 0 | 0 |
| 60 | `T_CRM_MarketActiContact` | T_CRM_MarketActiContact(市场活动对象) | 4 | 0 | 0 | 0 |
| 61 | `T_CRM_MarketActivity` | T_CRM_MarketActivity(市场活动) | 28 | 0 | 0 | 0 |
| 62 | `T_CRM_MarketActivity_L` | T_CRM_MarketActivity_L(市场活动多语言) | 4 | 0 | 0 | 0 |
| 63 | `T_CRM_OPPCOMPETITOR` | T_CRM_OPPCOMPETITOR(商业机会竞争分析) | 8 | 0 | 0 | 0 |
| 64 | `T_CRM_OPPEXPENSE` | T_CRM_OPPEXPENSE(商业机会费用) | 7 | 0 | 0 | 0 |
| 65 | `T_CRM_OPPORTUNITY` | T_CRM_OPPORTUNITY(商业机会) | 45 | 0 | 0 | 0 |
| 66 | `T_CRM_OPPORTUNITYPRODUCT` | T_CRM_OPPORTUNITYPRODUCT(商业机会兴趣产品) | 26 | 0 | 0 | 0 |
| 67 | `T_CRM_OPPORTUNITYROLE` | T_CRM_OPPORTUNITYROLE(商业机会联系人角色) | 5 | 0 | 0 | 0 |
| 68 | `T_CRM_OPPPHASE` | T_CRM_OPPPHASE(商业机会销售阶段) | 19 | 0 | 0 | 0 |
| 69 | `T_CRM_OppRelateCust` | T_CRM_OppRelateCust(商业机会相关客户) | 3 | 0 | 0 | 0 |
| 70 | `T_CRM_Opportunity_LK` | T_CRM_Opportunity_LK(商业机会关联表) | 9 | 0 | 0 | 0 |
| 71 | `T_CRM_OtherHandler` | T_CRM_OtherHandler(服务工单其他处理人) | 3 | 0 | 0 | 0 |
| 72 | `T_CRM_PRODUCTFILE` | T_CRM_PRODUCTFILE(产品档案) | 27 | 0 | 0 | 0 |
| 73 | `T_CRM_PRODUCTFILE_L` | T_CRM_PRODUCTFILE_L(产品档案多语言 | 5 | 0 | 0 | 0 |
| 74 | `T_CRM_RELEVANTCUST` | T_CRM_RELEVANTCUST(相关客户) | 7 | 0 | 0 | 0 |
| 75 | `T_CRM_REPAIREXPENSE` | T_CRM_REPAIREXPENSE(服务工单-费用) | 8 | 0 | 0 | 0 |
| 76 | `T_CRM_REPAIRINCOME` | T_CRM_REPAIRINCOME(服务工单-收入) | 8 | 0 | 0 | 0 |
| 77 | `T_CRM_RepairAccessory` | T_CRM_RepairAccessory(服务工单-配件服务清单) | 8 | 0 | 0 | 0 |
| 78 | `T_CRM_RepairOrder` | T_CRM_RepairOrder(服务工单表) | 37 | 0 | 0 | 0 |
| 79 | `T_CRM_RepairOrderExpense` | T_CRM_RepairOrderExpense(服务工单费用) | 7 | 0 | 0 | 0 |
| 80 | `T_CRM_RepairOrder_LK` | T_CRM_RepairOrder_LK(服务工单关联表) | 9 | 0 | 0 | 0 |
| 81 | `T_CRM_SALEMETHOD` | T_CRM_SALEMETHOD(销售方法) | 13 | 0 | 0 | 0 |
| 82 | `T_CRM_SALEMETHOD_L` | T_CRM_SALEMETHOD_L(销售方法多语言) | 5 | 0 | 0 | 0 |
| 83 | `T_CRM_SALEPHASE` | T_CRM_SALEPHASE(销售阶段) | 22 | 0 | 0 | 0 |
| 84 | `T_CRM_SALEPHASECONDITION` | T_CRM_SALEPHASECONDITION(销售阶段推进条件) | 6 | 0 | 0 | 0 |
| 85 | `T_CRM_SALEPHASE_L` | T_CRM_SALEPHASE_L(销售阶段多语言) | 5 | 0 | 0 | 0 |
| 86 | `T_CRM_SVTI_L` | T_CRM_SVTI_L(客户信息表多语言) | 4 | 0 | 0 | 0 |
| 87 | `T_CRM_ServiceRequest` | T_CRM_ServiceRequest(客户反馈) | 33 | 0 | 0 | 0 |
| 88 | `T_CRM_ServiceRequest_LK` | T_CRM_ServiceRequest_LK(客户反馈关联表) | 9 | 0 | 0 | 0 |
| 89 | `T_CRM_SynthesizeConfig` | T_CRM_SynthesizeConfig(客户视图关联表) | 5 | 0 | 0 | 0 |
| 90 | `T_CRM_SynthesizeView` | T_CRM_SynthesizeView(客户视图配置表) | 4 | 0 | 0 | 0 |
| 91 | `T_CRM_SynthesizeViewTableInfo` | T_CRM_SynthesizeViewTableInfo(客户视图信息表) | 23 | 0 | 0 | 0 |
| 92 | `T_CRM_TRADEOVERVIEW` | T_CRM_TRADEOVERVIEW(客户交易概览) | 5 | 0 | 0 | 0 |
| 93 | `T_CRM_ValueClass` | T_CRM_ValueClass(客户价值等级设置) | 6 | 0 | 0 | 0 |
| 94 | `T_CRM_ValueClassEntry` | T_CRM_ValueClassEntry(客户价值等级设置明细) | 6 | 0 | 0 | 0 |
| 95 | `T_CRM_ValueClass_L` | T_CRM_ValueClass_L(客户价值等级设置多语言表) | 4 | 0 | 0 | 0 |
| 96 | `T_CRM_ValueModel` | T_CRM_ValueModel(客户价值模型) | 5 | 0 | 0 | 0 |
| 97 | `T_CRM_ValueModelEntry` | T_CRM_ValueModelEntry(客户价值模型明细) | 5 | 0 | 0 | 0 |
| 98 | `T_CRM_ValueModelReckoning` | T_CRM_ValueModelReckoning(客户价值得分表) | 8 | 0 | 0 | 0 |
| 99 | `T_CRM_ValueModel_L` | T_CRM_ValueModel_L(客户价值模型多语言表) | 4 | 0 | 0 | 0 |
| 100 | `T_CRM_ValueSetting` | T_CRM_ValueSetting(客户价值评分选项) | 4 | 0 | 0 | 0 |
| 101 | `T_CRM_ValueSettingDefault` | T_CRM_ValueSettingDefault(评分选项表) | 8 | 0 | 0 | 0 |
| 102 | `T_CRM_ValueSettingEntry` | T_CRM_ValueSettingEntry(客户价值评分选项明细) | 7 | 0 | 0 | 0 |
| 103 | `T_CRM_WORKSUMMARYITEMS` | T_CRM_WORKSUMMARYITEMS(工作统计事项) | 5 | 0 | 0 | 0 |
| 104 | `T_CRM_WORKSUMMARYITEMSME` | T_CRM_WORKSUMMARYITEMSME(我的工作总结) | 4 | 0 | 0 | 0 |
| 105 | `T_CRM_WORKSUMMARYITEMS_L` | T_CRM_WORKSUMMARYITEMS_L(工作统计事项多语言) | 4 | 0 | 0 | 0 |
| 106 | `T_CRM_WXMarketContact` | T_CRM_WXMarketContact(微信营销对象) | 4 | 0 | 0 | 0 |
| 107 | `T_CRM_WeiXinMarketing` | T_CRM_WeiXinMarketing(微信营销) | 34 | 0 | 0 | 0 |
| 108 | `T_CRM_WeiXinMarketing_L` | T_CRM_WeiXinMarketing_L(微信营销多语言) | 4 | 0 | 0 | 0 |
| 109 | `T_CRM_WeiXinMaterial` | T_CRM_WeiXinMaterial(素材) | 14 | 0 | 0 | 0 |
| 110 | `T_CRM_WeiXinMaterial_L` | T_CRM_WeiXinMaterial_L(素材多语言) | 5 | 0 | 0 | 0 |
| 111 | `T_CRM_WeixinUser` | T_CRM_WeixinUser | 30 | 0 | 0 | 0 |
| 112 | `T_CRM_WeixinUser_L` | T_CRM_WeixinUser_L | 5 | 0 | 0 | 0 |
| 113 | `T_CRM_XAllocationsEntry` | T_CRM_XAllocationsEntry(销售合同变更单_协作分配明细表) | 27 | 0 | 0 | 0 |
| 114 | `T_CRM_XCONTRACT` | T_CRM_XCONTRACT(销售合同变更单) | 42 | 0 | 0 | 0 |
| 115 | `T_CRM_XCONTRACTCLAUSE` | T_CRM_XCONTRACTCLAUSE(销售合同变更单_合同条款) | 6 | 0 | 0 | 0 |
| 116 | `T_CRM_XCONTRACTENTRY` | T_CRM_XCONTRACTENTRY(销售合同变更单_合同明细) | 25 | 0 | 0 | 0 |
| 117 | `T_CRM_XCONTRACTENTRY_F` | T_CRM_XCONTRACTENTRY_F(销售合同变更单_拆分表_财务信息) | 21 | 0 | 0 | 0 |
| 118 | `T_CRM_XCONTRACTENTRY_LK` | T_CRM_XCONTRACTENTRY_LK(销售合同变更单_合同明细关联表) | 9 | 0 | 0 | 0 |
| 119 | `T_CRM_XCONTRACTENTRY_R` | T_CRM_XCONTRACTENTRY_R(销售合同变更单_合同明细_关联关系) | 9 | 0 | 0 | 0 |
| 120 | `T_CRM_XCONTRACTFIN` | T_CRM_XCONTRACTFIN(销售合同变更单_财务信息) | 25 | 0 | 0 | 0 |
| 121 | `T_CRM_XCONTRACTPLAN` | T_CRM_XCONTRACTPLAN(销售合同变更单_收款计划) | 13 | 0 | 0 | 0 |
| 122 | `T_Crm_ProductRepair` | T_Crm_ProductRepair(产品档案维修记录) | 12 | 0 | 0 | 0 |
| 123 | `t_CRM_OPPPhaseEval` | T_CRM_OPPPHASEEVAL(商业机会评估结果) | 7 | 0 | 0 | 0 |
| 124 | `t_CRM_OPPPhaseEvalEntry` | t_CRM_OPPPhaseEvalEntry(商业机会评估人表) | 6 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `T_CRM_CONTRACT` — T_CRM_CONTRACT(销售合同)

- 字段 **37** ｜ 相关表 6 ｜ ⬆️被引用(作为父表) 6 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 合同内码 | bigint | - | ✓ | PK; 被引用→T_CRM_CONTRACTCLAUSE.FID; 被引用→T_CRM_CONTRACTPLAN.FID; 被引用→T_CRM_CONTRACTFIN.FID; 被引用→T_CRM_CONTRACTENTRY_R.FID; 被引用→T_CRM_CONTRACTENTRY_F.FID; 被引用→T_CRM_CONTRACTENTRY.FID |
| 2 | FOBJECTTYPEID | 单据类型字段 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 5 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 6 | FNAME | 合同名称 | nvarchar(50) | 50 | ✓ |  |
| 7 | FDATE | 日期 | datetime | - |  |  |
| 8 | FCUSTID | 客户 | bigint | - | ✓ |  |
| 9 | FCONTACTID | 联系人名称 | bigint | - | ✓ |  |
| 10 | FSALEORGID | 销售组织 | int | - | ✓ |  |
| 11 | FSALEDEPTID | 销售部门 | bigint | - | ✓ |  |
| 12 | FSALEGROUPID | 销售组 | bigint | - | ✓ |  |
| 13 | FSALERID | 销售员 | bigint | - | ✓ |  |
| 14 | FVALISTARTDATE | 有效起始日期 | datetime | - |  |  |
| 15 | FVALIENDDATE | 有效截止日期 | datetime | - |  |  |
| 16 | FCONTRVALIDITY | 合同有效期(天) | decimal(23,10) | 23 | ✓ |  |
| 17 | FCREATORID | 创建人 | int | - | ✓ |  |
| 18 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 19 | FMODIFIERID | 最后修改人 | int | - | ✓ |  |
| 20 | FMODIFYDATE | 最后修改日期 | datetime | - |  |  |
| 21 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 22 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 23 | FCLOSESTATUS | 关闭状态 | char(1) | 1 | ✓ |  |
| 24 | FCLOSERID | 关闭人 | int | - | ✓ |  |
| 25 | FCLOSEDATE | 关闭日期 | datetime | - |  |  |
| 26 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 27 | FCANCELLERID | 作废人 | int | - | ✓ |  |
| 28 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 29 | FVERSIONNO | 版本号 | nvarchar(30) | 30 | ✓ |  |
| 30 | FCHANGERID | 变更人 | int | - | ✓ |  |
| 31 | FCHANGEDATE | 变更日期 | datetime | - |  |  |
| 32 | FCHANGEREASON | 变更原因 | nvarchar(255) | 255 | ✓ |  |
| 33 | FHAVEENTRY | 录入明细 | char(1) | 1 |  |  |
| 34 | FOPPID | 商机内码 | bigint | - |  |  |
| 35 | FCREDITCHECKRESULT | 信用检查结果 | char(1) | 1 |  |  |
| 36 | FBDCUSTID | 基础客户 | bigint | - |  |  |
| 37 | FCHANGESTATUS | 变更状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CRM_CONTRACT.FID` ← `T_CRM_CONTRACTCLAUSE.FID` （CONTRACT_CONTRACTCLAUSE）
  - `T_CRM_CONTRACT.FID` ← `T_CRM_CONTRACTPLAN.FID` （CONTRACT_CONTRACTPLAN）
  - `T_CRM_CONTRACT.FID` ← `T_CRM_CONTRACTFIN.FID` （CONTRACT_CONTRACTFIN）
  - `T_CRM_CONTRACT.FID` ← `T_CRM_CONTRACTENTRY_R.FID` （CONTRACT_CONTRACTENTRY_R）
  - `T_CRM_CONTRACT.FID` ← `T_CRM_CONTRACTENTRY_F.FID` （CONTRACT_CONTRACTENTRY_F）
  - `T_CRM_CONTRACT.FID` ← `T_CRM_CONTRACTENTRY.FID` （CONTRACT_CONTRACTENTRY）

### 2. `T_CRM_Activity` — T_CRM_Activity(活动)

- 字段 **35** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK; 被引用→T_CRM_ActivityHandle.FID; 被引用→T_CRM_ActivityLog.FID; 被引用→T_CRM_ActivityExecutor.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 4 | FNAME | 活动主题 | nvarchar(50) | 50 | ✓ |  |
| 5 | FEXECUTORID | 执行人 | int | - | ✓ |  |
| 6 | FASSIGNERID | 分配人 | int | - | ✓ |  |
| 7 | FPLANSTARTTIME | 计划开始时间 | datetime | - |  |  |
| 8 | FPLANENDTIME | 计划结束时间 | datetime | - |  |  |
| 9 | FDURATION | 持续时间(天) | decimal(23,10) | 23 | ✓ |  |
| 10 | FALERTFLAT | 是否提醒 | char(1) | 1 | ✓ |  |
| 11 | FACTSTARTTIME | 实际开始时间 | datetime | - |  |  |
| 12 | FACTENDTIME | 实际结束时间 | datetime | - |  |  |
| 13 | FRESULT | 结果描述 | ntext | - | ✓ |  |
| 14 | FDESCRIPTION | 活动描述 | ntext | - | ✓ |  |
| 15 | FREMARKS | 备注 | nvarchar(1000) | 1000 | ✓ |  |
| 16 | FCREATORID | 创建人 | int | - | ✓ |  |
| 17 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 18 | FORGID | 所属组织 | int | - |  |  |
| 19 | FSTATUS | 活动状态 | varchar(1) | 1 | ✓ |  |
| 20 | FCUSTOMERID | 客户 | bigint | - | ✓ |  |
| 21 | FCONTACTID | 联系人 | bigint | - |  |  |
| 22 | FESSENTIALITY | 重要性 | varchar(36) | 36 | ✓ |  |
| 23 | FACTIVITYTYPE | 活动类型 | varchar(36) | 36 | ✓ |  |
| 24 | FPREDAYS | 提前时间 | decimal(23,10) | 23 | ✓ |  |
| 25 | FPRETYPE | 提前时间类型 | varchar(36) | 36 |  |  |
| 26 | FPREACTIVITYID | 前置活动 | bigint | - | ✓ |  |
| 27 | FMasterId | 唯一ID | int | - |  |  |
| 28 | FRELATEDID | 原活动 | bigint | - |  |  |
| 29 | FASSIGNTYPE | 指派类型 | int | - |  |  |
| 30 | FPLANID | 计划内码 | bigint | - |  |  |
| 31 | FSOURCEBILLNO | 源单编号 | nvarchar(100) | 100 |  |  |
| 32 | FSOURCEBILLTYPE | 源单类型 | varchar(36) | 36 |  |  |
| 33 | FOPPID | 商机内码 | bigint | - |  |  |
| 34 | FSALEPHASEID | 销售阶段内码 | bigint | - |  |  |
| 35 | FCREATEREMPID | 创建员工 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CRM_Activity.FID` ← `T_CRM_ActivityHandle.FID` （FK_T_CRM_AC_REFERENCE_T_CRM_AC）
  - `T_CRM_Activity.FID` ← `T_CRM_ActivityLog.FID` （FK_T_CRM_AC_REFERENCE_T_CRM_AC）
  - `T_CRM_Activity.FID` ← `T_CRM_ActivityExecutor.FID` （Reference_20）

### 3. `T_CRM_Clue` — T_CRM_Clue(线索)

- 字段 **25** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK; 被引用→T_CRM_Clue_Contact.FID; 被引用→T_CRM_Clue_Cust.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 4 | FREMARKS | 备注 | nvarchar(255) | 255 | ✓ |  |
| 5 | FSOURCE | 来源 | varchar(100) | 100 | ✓ |  |
| 6 | FNAME | 主题 | nvarchar(50) | 50 | ✓ |  |
| 7 | FPDINTEREST | 兴趣产品 | nvarchar(50) | 50 | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 11 | FCLOSEUSER | 关闭人 | int | - | ✓ |  |
| 12 | FMODIFYDATE | 修改时间 | datetime | - |  |  |
| 13 | FCLOSEDATE | 关闭时间 | datetime | - |  |  |
| 14 | FCLOSESTATUS | 关闭状态 | int | - | ✓ |  |
| 15 | FORGID | 使用组织 | int | - |  |  |
| 16 | FCREATEORGID | 创建组织 | int | - |  |  |
| 17 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 18 | FAPPROVERID | 审核人 | int | - |  |  |
| 19 | FSALEDEPTID | 销售部门 | int | - |  |  |
| 20 | FSALEGROUPID | 销售组 | bigint | - |  |  |
| 21 | FSALERID | 销售员 | bigint | - |  |  |
| 22 | FMARACTIVITYID | 市场活动 | int | - |  |  |
| 23 | FWEIXINMARKETINGID | 微信营销 | int | - |  |  |
| 24 | FSRCFORMID | 源单类型 | varchar(50) | 50 | ✓ |  |
| 25 | FSRCID | 源单编号 | bigint | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CRM_Clue.FID` ← `T_CRM_Clue_Contact.FID` （FK_T_CRM_CL_REFERENCE_T_CRM_CL）
  - `T_CRM_Clue.FID` ← `T_CRM_Clue_Cust.FID` （FK_T_CRM_CL_REFERENCE_T_CRM_CL）

### 4. `T_CRM_Segmentation` — T_CRM_Segmentation(客户细分表)

- 字段 **13** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK; 被引用→T_CRM_Segmentation_L.FID; 被引用→T_CRM_SegmentationEntity.FID |
| 2 | FMasterId | 唯一ID | int | - | ✓ |  |
| 3 | FNUMBER | 细分编号 | nvarchar(255) | 255 | ✓ |  |
| 4 | FSEGMENTTYPE | 细分类型 | varchar(36) | 36 | ✓ |  |
| 5 | FDOCUMENTSTATUS | 数据状态 | varchar(1) | 1 | ✓ |  |
| 6 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 7 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 8 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 13 | FRADIOGROUP | 单选按钮组 | varchar(20) | 20 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CRM_Segmentation.FID` ← `T_CRM_Segmentation_L.FID` （FK_T_CRM_SE_REFERENCE_T_CRM_SE）
  - `T_CRM_Segmentation.FID` ← `T_CRM_SegmentationEntity.FID` （FK_T_CRM_SE_REFERENCE_T_CRM_SE）

### 5. `T_CRM_Workplan` — T_CRM_Workplan(工作计划)

- 字段 **22** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK; 被引用→T_CRM_WorkplanMarkUser.FID; 被引用→T_CRM_WorkplanMark.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 4 | FPLANTYPE | 计划类型 | varchar(20) | 20 | ✓ |  |
| 5 | FPLANSTARTTIME | 开始日期 | datetime | - |  |  |
| 6 | FPLANENDTIME | 结束日期 | datetime | - |  |  |
| 7 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 8 | FPLANCONTENT | 本周计划 | ntext | - | ✓ |  |
| 9 | FACTUALPERFORMANCE | 上周总结 | ntext | - | ✓ |  |
| 10 | FPREPLAN | 上周计划 | ntext | - |  |  |
| 11 | FPREID | 上周计划内码 | bigint | - |  |  |
| 12 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 13 | FCREATORID | 创建人 | int | - | ✓ |  |
| 14 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 15 | FORGID | 所属组织 | int | - |  |  |
| 16 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 17 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 18 | FYEAR | 年 | int | - | ✓ |  |
| 19 | FMONTH | 月 | int | - | ✓ |  |
| 20 | FPLANER | 计划人 | int | - | ✓ |  |
| 21 | FWEEK | 周 | int | - |  |  |
| 22 | FPLANUSERID | 计划人用户 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CRM_Workplan.FID` ← `T_CRM_WorkplanMarkUser.FID` （FK_T_CRM_WO_REFERENCE_T_CRM_WO）
  - `T_CRM_Workplan.FID` ← `T_CRM_WorkplanMark.FID` （FK_T_CRM_WO_REFERENCE_T_CRM_WO）

### 6. `T_CRM_Contact` — T_CRM_Contact(联系人)

- 字段 **18** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FContactId | 主表内码 | bigint | - | ✓ |  |
| 2 | FEntryId | 分录内码 | int | - | ✓ | 被引用→T_CRM_Relater.? |
| 3 | FFLAG | 主联系人 | char(1) | 1 | ✓ |  |
| 4 | FCUSTOMERID | 客户 | bigint | - | ✓ |  |
| 5 | FSALEDEPTID | 销售部门 | int | - |  |  |
| 6 | FSALEGROUPID | 销售组 | bigint | - |  |  |
| 7 | FSALERID | 销售员 | bigint | - |  |  |
| 8 | FDUTY | 职务 | nvarchar(30) | 30 | ✓ |  |
| 9 | FDEPTMENT | 所属部门 | nvarchar(255) | 255 | ✓ |  |
| 10 | FSEX | 性别 | varchar(2) | 2 | ✓ |  |
| 11 | FBIRTHDAY | 出生日期 | datetime | - |  |  |
| 12 | FINTEREST | 个人爱好 | nvarchar(255) | 255 | ✓ |  |
| 13 | FWECHAT | 微信号 | nvarchar(50) | 50 |  |  |
| 14 | FQQ | QQ | nvarchar(50) | 50 |  |  |
| 15 | FOPENID | 微信OPENID | nvarchar(50) | 50 |  |  |
| 16 | FNICKNAME | 微信昵称 | nvarchar(50) | 50 |  |  |
| 17 | FSRCFORMID | 源单类型 | varchar(50) | 50 | ✓ |  |
| 18 | FSRCID | 源单编号 | bigint | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CRM_Contact.FEntryId` ← `T_CRM_Relater.?` （FK_T_CRM_RE_REFERENCE_T_CRM_CO）

### 7. `T_CRM_CustMerge` — T_CRM_CustMerge(客户合并)

- 字段 **27** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK; 被引用→T_CRM_CustMerge_L.? |
| 2 | FFormId | 单据类型字段 | varchar(36) | 36 | ✓ |  |
| 3 | FCOUNTRY | 国家 | varchar(36) | 36 | ✓ |  |
| 4 | FPROVINCIAL | 地区 | varchar(36) | 36 | ✓ |  |
| 5 | FADDRESS | 通讯地址 | nvarchar(255) | 255 | ✓ |  |
| 6 | FCOMPANYCLASSIFY | 公司类别 | varchar(36) | 36 | ✓ |  |
| 7 | FFAX | 传真 | nvarchar(50) | 50 | ✓ |  |
| 8 | FCOMPANYNATURE | 客户性质 | varchar(36) | 36 | ✓ |  |
| 9 | FSUPERIORCUSTID | 上级客户 | int | - | ✓ |  |
| 10 | FWEBSITE | 公司网站 | nvarchar(255) | 255 | ✓ |  |
| 11 | FLASTCONTACTDATE | 最后接触时间 | datetime | - |  |  |
| 12 | FCREATORID | 创建人 | int | - | ✓ |  |
| 13 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 14 | FISTRADE | 是否交易 | char(1) | 1 | ✓ |  |
| 15 | FNUMBER | 客户编码 | nvarchar(80) | 80 | ✓ |  |
| 16 | FCOMPANYSCALE | 公司规模 | varchar(36) | 36 |  |  |
| 17 | FBNUMBER | 被合并客户编码 | varchar(80) | 80 | ✓ |  |
| 18 | FBCOUNTRY | 被合并客户国家 | varchar(36) | 36 | ✓ |  |
| 19 | FBPROVINCIAL | 被合并客户地区 | varchar(36) | 36 | ✓ |  |
| 20 | FBADDRESS | 被合并客户通讯地址 | nvarchar(255) | 255 | ✓ |  |
| 21 | FBCREATEORGID | 被合并客户创建人 | int | - | ✓ |  |
| 22 | FBCREATORID | 被合并客户创建组织 | int | - | ✓ |  |
| 23 | FMERGEREASON | 合并原因 | nvarchar(255) | 255 | ✓ |  |
| 24 | FPHONE | 联系方式 | nvarchar(50) | 50 | ✓ |  |
| 25 | FBPHONE | 被合并客户联系方式 | nvarchar(50) | 50 | ✓ |  |
| 26 | FMAINCONTACT | 主联系人 | nvarchar(50) | 50 | ✓ |  |
| 27 | FBMAINCONTACT | 被合并客户主联系人 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CRM_CustMerge.FID` ← `T_CRM_CustMerge_L.?` （FK_T_CRM_CU_REFERENCE_T_CRM_CU）

### 8. `T_CRM_ActivityExecutor` — T_CRM_ActivityExecutor(活动执行人)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FID | 主表内码 | bigint | - | ✓ | PK; FK→T_CRM_Activity.FID |
| 3 | FEXECUTORID | 执行人 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_ActivityExecutor.FID` → `T_CRM_Activity.FID` （Reference_20）

### 9. `T_CRM_ActivityHandle` — T_CRM_ActivityHandle(活动处理记录)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 表头内码 | bigint | - | ✓ | PK; FK→T_CRM_Activity.FID |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | FPROCESSTIME | 处理时间 | datetime | - |  |  |
| 4 | FCONTENT | 处理内容 | nvarchar(50) | 50 | ✓ |  |
| 5 | FPROCESSRESULT | 处理结果 | nvarchar(50) | 50 | ✓ |  |
| 6 | FPROCESSOR | 处理人 | int | - | ✓ |  |
| 7 | FREMARK | 备注 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_ActivityHandle.FID` → `T_CRM_Activity.FID` （FK_T_CRM_AC_REFERENCE_T_CRM_AC）

### 10. `T_CRM_ActivityLog` — T_CRM_ActivityLog(活动处理日志)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 表头内码 | bigint | - | ✓ | PK; FK→T_CRM_Activity.FID |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | FHANDLER | 处理人 | int | - | ✓ |  |
| 4 | FHANDLETIME | 处理时间 | datetime | - |  |  |
| 5 | FPROCESSTYPE | 处理环节 | varchar(1) | 1 | ✓ |  |
| 6 | FMARK | 备注 | nvarchar(500) | 500 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_ActivityLog.FID` → `T_CRM_Activity.FID` （FK_T_CRM_AC_REFERENCE_T_CRM_AC）

### 11. `T_CRM_CONTRACTCLAUSE` — T_CRM_CONTRACTCLAUSE(单据体_合同条款)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 合同内码 | bigint | - | ✓ | PK; FK→T_CRM_CONTRACT.FID |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FSeq | 行号 | int | - | ✓ |  |
| 4 | FCLAUSEID | 条款编码 | int | - | ✓ |  |
| 5 | FCLAUSEDESC | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_CONTRACTCLAUSE.FID` → `T_CRM_CONTRACT.FID` （CONTRACT_CONTRACTCLAUSE）

### 12. `T_CRM_CONTRACTENTRY` — T_CRM_CONTRACTENTRY(单据体_合同明细)

- 字段 **24** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 合同内码 | bigint | - | ✓ | PK; FK→T_CRM_CONTRACT.FID |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FSeq | 行号 | int | - | ✓ |  |
| 4 | FMAPID | 客户物料编码 | varchar(36) | 36 | ✓ |  |
| 5 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 6 | FBOMID | BOM版本 | int | - | ✓ |  |
| 7 | FAUXPROPID | 辅助属性 | bigint | - | ✓ |  |
| 8 | FUNITID | 单位 | int | - | ✓ |  |
| 9 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FDELIVERYDATE | 要货日期 | datetime | - |  |  |
| 11 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 12 | FBASEUNITQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FISFREE | 免费 | char(1) | 1 | ✓ |  |
| 14 | FCHANGEFLAG | 变更标志 | varchar(20) | 20 | ✓ |  |
| 15 | FNOTE | 备注 | nvarchar(50) | 50 | ✓ |  |
| 16 | FSTOCKUNITID | 库存单位 | int | - |  |  |
| 17 | FSTOCKQTY | 库存数量 | decimal(23,10) | 23 |  |  |
| 18 | FSTOCKBASEQTY | 库存基本数量 | decimal(23,10) | 23 |  |  |
| 19 | FSYSPRICE | 系统定价 | decimal(23,10) | 23 |  |  |
| 20 | FTAXNETPRICE | 净价 | decimal(23,10) | 23 |  |  |
| 21 | FROWTYPE | 产品类型 | varchar(20) | 20 |  |  |
| 22 | FROWID | 行ID | varchar(36) | 36 | ✓ |  |
| 23 | FPARENTROWID | 父项行ID | varchar(36) | 36 | ✓ |  |
| 24 | FPARENTMATID | 父项物料 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_CONTRACTENTRY.FID` → `T_CRM_CONTRACT.FID` （CONTRACT_CONTRACTENTRY）

### 13. `T_CRM_CONTRACTENTRY_F` — T_CRM_CONTRACTENTRY_F(合同明细_拆分表_财务信息)

- 字段 **21** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 合同内码 | bigint | - | ✓ | PK; FK→T_CRM_CONTRACT.FID |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 4 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 5 | FTAXRATE | 税率% | decimal(23,10) | 23 | ✓ |  |
| 6 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FALLAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 9 | FDISCOUNTRATE | 折扣率% | decimal(23,10) | 23 | ✓ |  |
| 10 | FDISCOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FLIMITDOWNPRICE | 最低限价 | decimal(23,10) | 23 | ✓ |  |
| 12 | FPRICECOEFFICIENT | 价格系数 | decimal(23,10) | 23 | ✓ |  |
| 13 | FTAXAMOUNT_LC | 税额（本位币） | decimal(23,10) | 23 | ✓ |  |
| 14 | FAMOUNT_LC | 金额（本位币） | decimal(23,10) | 23 | ✓ |  |
| 15 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 16 | FALLAMOUNT_LC | 价税合计（本位币） | decimal(23,10) | 23 | ✓ |  |
| 17 | FPRICEUNITID | 计价单位 | int | - |  |  |
| 18 | FPRICEUNITQTY | 计价数量 | decimal(23,10) | 23 |  |  |
| 19 | FPRICEBASEQTY | 计价基本数量 | decimal(23,10) | 23 |  |  |
| 20 | FSYSPRICE | 系统单价 | decimal(23,10) | 23 | ✓ |  |
| 21 | FTAXNETPRICE | 净价 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_CONTRACTENTRY_F.FID` → `T_CRM_CONTRACT.FID` （CONTRACT_CONTRACTENTRY_F）

### 14. `T_CRM_CONTRACTENTRY_R` — T_CRM_CONTRACTENTRY_R(合同明细_拆分表_关联关系)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 合同内码 | bigint | - | ✓ | PK; FK→T_CRM_CONTRACT.FID |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FSRCTYPE | 源单类型 | varchar(36) | 36 | ✓ |  |
| 4 | FSRCBILLNO | 源单编号 | nvarchar(50) | 50 | ✓ |  |
| 5 | FBASESALJOINQTY | 关联订单数量（基本单位） | decimal(23,10) | 23 | ✓ |  |
| 6 | FBASEARJOINQTY | 关联应收数量（基本单位） | decimal(23,10) | 23 |  |  |
| 7 | FARJOINAMOUNT | 关联应收金额(本位币) | decimal(23,10) | 23 |  |  |
| 8 | FSTOCKBASESOJOINQTY | 关联订单数量（库存基本） | decimal(23,10) | 23 |  |  |
| 9 | FSTOCKBASEARJOINQTY | 关联应收数量（库存基本） | decimal(23,10) | 23 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_CONTRACTENTRY_R.FID` → `T_CRM_CONTRACT.FID` （CONTRACT_CONTRACTENTRY_R）

### 15. `T_CRM_CONTRACTFIN` — T_CRM_CONTRACTFIN(子单据头_财务信息)

- 字段 **24** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 合同内码 | bigint | - | ✓ | PK; FK→T_CRM_CONTRACT.FID |
| 2 | FEntryId | 主键 | int | - | ✓ |  |
| 3 | FSETTLECURRID | 结算币别 | int | - | ✓ |  |
| 4 | FRECCONDITIONID | 收款条件 | int | - | ✓ |  |
| 5 | FSETTLEMODEID | 结算方式 | int | - | ✓ |  |
| 6 | FPRICELISTID | 价目表 | int | - | ✓ |  |
| 7 | FDISCOUNTLISTID | 折扣表 | int | - | ✓ |  |
| 8 | FLOCALCURRID | 本位币 | int | - | ✓ |  |
| 9 | FEXCHANGETYPEID | 汇率类型 | int | - | ✓ |  |
| 10 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 11 | FISPRICEEXCLUDETAX | 价外税 | char(1) | 1 | ✓ |  |
| 12 | FISINCLUDEDTAX | 是否含税 | char(1) | 1 | ✓ |  |
| 13 | FBILLAMOUNT | 总金额 | decimal(23,10) | 23 |  |  |
| 14 | FBILLAMOUNT_LC | 总金额（本位币） | decimal(23,10) | 23 |  |  |
| 15 | FBILLTAXAMOUNT | 税额 | decimal(23,10) | 23 |  |  |
| 16 | FBILLTAXAMOUNT_LC | 税额(本位币) | decimal(23,10) | 23 | ✓ |  |
| 17 | FBILLALLAMOUNT | 价税合计 | decimal(23,10) | 23 |  |  |
| 18 | FBILLALLAMOUNT_LC | 价税合计(本位币) | decimal(23,10) | 23 |  |  |
| 19 | FCONTRACTAMOUNT | 合同金额 | decimal(23,10) | 23 |  |  |
| 20 | FCONTRACTAMOUNT_LC | 合同金额(本位币) | decimal(23,10) | 23 |  |  |
| 21 | FMARGINLEVEL | 保证金比例 | decimal(5,2) | 5 | ✓ |  |
| 22 | FMARGIN | 保证金 | decimal(23,10) | 23 | ✓ |  |
| 23 | FASSOCIATEMARGIN | 关联保证金 | decimal(23,10) | 23 | ✓ |  |
| 24 | FASSREFUNDMARGIN | 关联退款保证金 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_CONTRACTFIN.FID` → `T_CRM_CONTRACT.FID` （CONTRACT_CONTRACTFIN）

### 16. `T_CRM_CONTRACTPLAN` — T_CRM_CONTRACTPLAN(单据体_收款计划)

- 字段 **12** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 合同内码 | bigint | - | ✓ | PK; FK→T_CRM_CONTRACT.FID |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FRECADVANCERATE | 应收比例(%) | decimal(23,10) | 23 | ✓ |  |
| 5 | FRECADVANCEAMOUNT | 应收金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FRECJOINAMOUNT | 关联收款金额(本位币) | decimal(23,10) | 23 |  |  |
| 7 | FMUSTDATE | 到期日 | datetime | - |  |  |
| 8 | FPLANMATERIALID | 物料编码 | int | - | ✓ |  |
| 9 | FMATERIALSEQ | 物料行号 | int | - | ✓ |  |
| 10 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 11 | FNEEDRECADVANCE | 是否预收 | CHAR(1) | 1 | ✓ |  |
| 12 | FCONTROLSEND | 控制环节 | VARCHAR(20) | 20 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_CONTRACTPLAN.FID` → `T_CRM_CONTRACT.FID` （CONTRACT_CONTRACTPLAN）

### 17. `T_CRM_Clue_Contact` — T_CRM_Clue_Contact(线索联系人)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 表头内码 | bigint | - | ✓ | PK; FK→T_CRM_Clue.FID |
| 2 | FEntryId | 分录内码 | bigint | - | ✓ |  |
| 3 | FCONTACTNAME | 联系人名称 | nvarchar(50) | 50 | ✓ |  |
| 4 | FPHONE | 办公电话 | nvarchar(50) | 50 | ✓ |  |
| 5 | FMOBILE | 移动电话 | nvarchar(50) | 50 | ✓ |  |
| 6 | FCONTACTID | 联系人内码 | int | - | ✓ |  |
| 7 | FISPUSHCONTACT | 是否已下推联系人 | char(1) | 1 | ✓ |  |
| 8 | FEMAIL | Email | nvarchar(50) | 50 | ✓ |  |
| 9 | FDUTY | 职务 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_Clue_Contact.FID` → `T_CRM_Clue.FID` （FK_T_CRM_CL_REFERENCE_T_CRM_CL）

### 18. `T_CRM_Clue_Cust` — T_CRM_Clue_Cust(线索客户)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 表头内码 | bigint | - |  | PK; FK→T_CRM_Clue.FID |
| 2 | FEntryId | 分录内码 | bigint | - | ✓ |  |
| 3 | FCUSTOMERNAME | 客户名称 | nvarchar(50) | 50 | ✓ |  |
| 4 | FFAX | 传真 | nvarchar(50) | 50 | ✓ |  |
| 5 | FADDRESS | 地址 | nvarchar(255) | 255 | ✓ |  |
| 6 | FOTHERS | 其他相关客户 | nvarchar(255) | 255 | ✓ |  |
| 7 | FHOMEPAGE | 公司网页 | nvarchar(255) | 255 | ✓ |  |
| 8 | FCUSTOMERID | 客户内码 | int | - | ✓ |  |
| 9 | FISPUSHCUSTOMER | 是否已下推客户 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_Clue_Cust.FID` → `T_CRM_Clue.FID` （FK_T_CRM_CL_REFERENCE_T_CRM_CL）

### 19. `T_CRM_CustMerge_L` — T_CRM_CustMerge_L(客户合并)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FID | 表头内码 | bigint | - | ✓ | PK |
| 3 | FLocaleID | 多语言内码 | int | - | ✓ |  |
| 4 | FSHORTNAME | 简称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FBSHORTNAME | 被合并客户简称 | nvarchar(50) | 50 | ✓ |  |
| 6 | FNAME | 客户名称 | nvarchar(50) | 50 | ✓ |  |
| 7 | FBNAME | 被合并客户名称 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_CustMerge_L.?` → `T_CRM_CustMerge.FID` （FK_T_CRM_CU_REFERENCE_T_CRM_CU）

### 20. `T_CRM_Relater` — T_CRM_Relater(关系人)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FContactId | 表头内码 | int | - | ✓ |  |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FRELACONTACT | 联系人 | int | - | ✓ |  |
| 4 | FPHONE | 联系电话 | nvarchar(50) | 50 | ✓ |  |
| 5 | FRELATYPE | 关系类型 | varchar(36) | 36 | ✓ |  |
| 6 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_Relater.?` → `T_CRM_Contact.FEntryId` （FK_T_CRM_RE_REFERENCE_T_CRM_CO）

### 21. `T_CRM_SegmentationEntity` — T_CRM_SegmentationEntity(客户细分联系人)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 客户细分ID | int | - | ✓ | PK; FK→T_CRM_Segmentation.FID |
| 2 | FEntryID | 明细ID | int | - | ✓ |  |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FCONTACT | 联系人ID | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_SegmentationEntity.FID` → `T_CRM_Segmentation.FID` （FK_T_CRM_SE_REFERENCE_T_CRM_SE）

### 22. `T_CRM_Segmentation_L` — T_CRM_Segmentation_L(客户细分多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 客户细分主键 | int | - | ✓ | PK; FK→T_CRM_Segmentation.FID |
| 3 | FLocaleID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_Segmentation_L.FID` → `T_CRM_Segmentation.FID` （FK_T_CRM_SE_REFERENCE_T_CRM_SE）

### 23. `T_CRM_WorkplanMark` — T_CRM_WorkplanMark(批阅记录)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 表头内码 | bigint | - |  | PK; FK→T_CRM_Workplan.FID |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | FMARKINGUSER | 批阅人 | bigint | - |  |  |
| 4 | FMARKINGINFO | 批阅信息 | nvarchar(2000) | 2000 | ✓ |  |
| 5 | FMARKINGTIME | 处理时间 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_WorkplanMark.FID` → `T_CRM_Workplan.FID` （FK_T_CRM_WO_REFERENCE_T_CRM_WO）

### 24. `T_CRM_WorkplanMarkUser` — T_CRM_WorkplanMarkUser(工作计划批阅人)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FID | 表头内码 | bigint | - |  | PK; FK→T_CRM_Workplan.FID |
| 3 | FMARKINGUSER | 批阅人 | bigint | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CRM_WorkplanMarkUser.FID` → `T_CRM_Workplan.FID` （FK_T_CRM_WO_REFERENCE_T_CRM_WO）

### 25. `T_CRM_Activity_LK` — T_CRM_Activity_LK(活动关联表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 活动内码 | bigint | - | ✓ | PK |
| 2 | FLinkId | 主键 | bigint | - | ✓ |  |
| 3 | FFlowId | FFlowId | varchar(36) | 36 | ✓ |  |
| 4 | FFlowLineId | FFlowLineId | int | - | ✓ |  |
| 5 | FRuleId | 转换规则 | varchar(36) | 36 | ✓ |  |
| 6 | FSTableId | 源表ID | int | - | ✓ |  |
| 7 | FSTableName | 源表名称 | varchar(30) | 30 | ✓ |  |
| 8 | FSBillId | 源单内码 | varchar(36) | 36 | ✓ |  |
| 9 | FSId | 源单分录 | varchar(36) | 36 | ✓ |  |

### 26. `T_CRM_AlarmCondition` — T_CRM_AlarmCondition(监控条件)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FWSID | 监控方案 | nvarchar(50) | 50 | ✓ |  |
| 3 | FXML | 监控条件XML | xml | - |  |  |
| 4 | FOBJECTTYPEID | 业务对象 | varchar(36) | 36 | ✓ |  |
| 5 | FLEADDAY | 提前天数 | int | - | ✓ |  |

### 27. `T_CRM_Allocations` — T_CRM_Allocations(协作分配)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FFormId | 单据认识ID | nvarchar(36) | 36 | ✓ |  |
| 3 | FOBJECTID | 业务对象ID | nvarchar(50) | 50 | ✓ |  |
| 4 | FOBJECTBILLID | 业务对象数据ID | nvarchar(255) | 255 | ✓ |  |

### 28. `T_CRM_AllocationsEntry` — T_CRM_AllocationsEntry(协作分配明细表)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主表主键 | bigint | - | ✓ | PK |
| 2 | FEntryID | 明细主键 | bigint | - | ✓ |  |
| 3 | FCOOPERATIONTYPE | 协作类型 | varchar(20) | 20 | ✓ |  |
| 4 | FEMPLOYEE | 员工 | bigint | - | ✓ |  |
| 5 | FDEPT | 部门 | bigint | - | ✓ |  |
| 6 | FREAD | 允许查看 | char(1) | 1 |  |  |
| 7 | FMODIFY | 允许修改 | char(1) | 1 | ✓ |  |
| 8 | FDELETE | 允许删除 | char(1) | 1 | ✓ |  |
| 9 | FALLOCATION | 允许分配 | char(1) | 1 | ✓ |  |
| 10 | FMERGER | 客户合并 | char(1) | 1 | ✓ |  |
| 11 | FTRADE | 转交易客户 | char(1) | 1 | ✓ |  |
| 12 | FASSIGN | 指派 | char(1) | 1 |  |  |
| 13 | FSTOP | 终止 | char(1) | 1 |  |  |
| 14 | FCRMCLOSE | 关闭 | char(1) | 1 |  |  |
| 15 | FCRMUNCLOSE | 反关闭 | char(1) | 1 |  |  |
| 16 | FSUMITMARK | 提交批阅 | char(1) | 1 |  |  |
| 17 | FWIN | 赢单 | char(1) | 1 |  |  |
| 18 | FUNWIND | 反赢单 | char(1) | 1 |  |  |
| 19 | FLOSE | 输单 | char(1) | 1 |  |  |
| 20 | FUNLOSE | 反输单 | char(1) | 1 |  |  |
| 21 | FCRMASSIGN | 派工 | char(1) | 1 |  |  |
| 22 | FCRMREPEALASSIGN | 撤销派工 | char(1) | 1 |  |  |
| 23 | FFINISH | 完成 | char(1) | 1 |  |  |
| 24 | FCRMREASSIGN | 转派 | char(1) | 1 |  |  |
| 25 | FHANDLE | 处理 | char(1) | 1 |  |  |
| 26 | FALLOCUSER | 分配人 | bigint | - | ✓ |  |
| 27 | FALLOCTIME | 分配时间 | datetime | - |  |  |

### 29. `T_CRM_BumpAnalysisResult` — T_CRM_BumpAnalysisResult(撞单数据表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORMID | 撞单单据类型 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 分录内码 | bigint | - | ✓ | PK |
| 3 | FFIELDNAME | 撞单字段 | nvarchar(200) | 200 | ✓ |  |
| 4 | FFIELDKEY | 字段KEY | nvarchar(200) | 200 | ✓ |  |
| 5 | FMATCHING | 匹配度 | nvarchar(200) | 200 | ✓ |  |
| 6 | FBUMPBILLID | 撞单单据内码 | bigint | - | ✓ |  |
| 7 | FBUMPVALUE | 撞单字段值 | nvarchar(300) | 300 |  |  |

### 30. `T_CRM_BumpAnalysisSet` — T_CRM_BumpAnalysisSet(撞单分析设置)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FFormId | 单据ID | varchar(36) | 36 | ✓ |  |
| 3 | FBumpformid | 撞单ID | nvarchar(50) | 50 | ✓ |  |

### 31. `T_CRM_BumpAnalysisSetEntry` — T_CRM_BumpAnalysisSetEntry(撞单分析设置明细)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | FFIELDNAME | 字段名称 | nvarchar(50) | 50 | ✓ |  |
| 4 | FSETTYPE | 设置类型(1:字段,2:参数) | varchar(20) | 20 | ✓ |  |
| 5 | FSELECTED | 已选 | char(1) | 1 | ✓ |  |
| 6 | FBUMPSHOW | 是否显示 | char(1) | 1 | ✓ |  |
| 7 | FMATCHING | 显示值 | int | - | ✓ |  |

### 32. `T_CRM_COMPUTESQL` — T_CRM_COMPUTESQL(客户金字塔计算取数表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUserID | 用户ID | int | - | ✓ |  |
| 2 | FORGID | 组织ID | int | - | ✓ |  |
| 3 | FType | 类型 | nvarchar(30) | 30 |  |  |
| 4 | FSQL | SQL | ntext | - |  |  |

### 33. `T_CRM_CONTRACTDISCDETAIL` — T_CRM_CONTRACTDISCDETAIL(销售合同折扣明细表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 销售合同分录ID | int | - | ✓ | PK |
| 2 | FDETAILID | 主键ID | int | - | ✓ |  |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FDISCOUNTRATE | 折扣率 | decimal(19,6) | 19 | ✓ |  |
| 5 | FDISCOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FENDAMOUNT | 折后含税金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FDISCOUNTTYPE | 折扣类型 | varchar(20) | 20 | ✓ |  |
| 8 | FCOMPUTEMODE | 计算方式 | varchar(20) | 20 | ✓ |  |
| 9 | FDESCRIPTION | 折扣描述 | nvarchar(255) | 255 | ✓ |  |
| 10 | FDISCOUNTENTRYID | 对应折扣表的项目ID | int | - | ✓ |  |

### 34. `T_CRM_CONTRACTENTRY_CRE` — T_CRM_CONTRACTENTRY_CRE(合同明细_信用控制)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 合同分录内码 | bigint | - | ✓ | PK |
| 2 | FARCHIVEENTRYID | 分录档案明细ID | bigint | - | ✓ |  |
| 3 | FBILLCREDITAMOUNT | 本单额度 | decimal(23,10) | 23 | ✓ |  |
| 4 | FEXECCREDITAMOUNT | 执行额度 | decimal(23,10) | 23 | ✓ |  |
| 5 | FSRCCREDITAMOUNT | 源单额度 | decimal(23,10) | 23 | ✓ |  |
| 6 | FCLOSECREDITAMOUNT | 关闭额度 | decimal(23,10) | 23 |  |  |
| 7 | FORIENT | 更新方向 | char(1) | 1 |  |  |
| 8 | FCURRENCYID | 币别 | int | - |  |  |
| 9 | FBASEUNITQTY | 本单基本单位数量 | decimal(23,10) | 23 |  |  |
| 10 | FCREDITSRCFORMID | 信用的上游单据类型 | varchar(36) | 36 |  |  |
| 11 | FCREDITTARGETFORMID | 信用的下游单据类型 | varchar(36) | 36 |  |  |

### 35. `T_CRM_CONTRACTENTRY_LK` — T_CRM_CONTRACTENTRY_LK(销售合同关联表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 合同明细内码 | bigint | - | ✓ |  |
| 2 | FLinkId | 主键 | bigint | - | ✓ |  |
| 3 | FFlowId | FFlowId | varchar(36) | 36 | ✓ |  |
| 4 | FFlowLineId | FFlowLineId | int | - | ✓ |  |
| 5 | FRuleId | 转换规则 | varchar(36) | 36 | ✓ |  |
| 6 | FSTableId | 源表ID | int | - | ✓ |  |
| 7 | FSTableName | 源表名称 | varchar(30) | 30 | ✓ |  |
| 8 | FSBillId | 源单内码 | varchar(36) | 36 | ✓ |  |
| 9 | FSId | 源单分录 | varchar(36) | 36 | ✓ |  |

### 36. `T_CRM_CUSTRANK` — T_CRM_CUSTRANK(客户价值)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCUSTID | 客户ID | bigint | - | ✓ |  |
| 2 | FORGID | 组织ID | bigint | - | ✓ |  |
| 3 | FCUSTVALUE | 客户价值 | nvarchar(200) | 200 | ✓ |  |
| 4 | FCREATEDATE | 创建时间 | datetime | - |  |  |

### 37. `T_CRM_CalendarItems` — T_CRM_CalendarItems(日历事项)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FSrcFormId | 事项类型 | varchar(50) | 50 | ✓ |  |
| 3 | FSql | SQL语句 | ntext | - | ✓ |  |
| 4 | FFilter | 过滤条件 | ntext | - |  |  |
| 5 | FEmpSql | 取负责人的SQL | ntext | - |  |  |
| 6 | FVisible | 是否可见 | int | - | ✓ |  |
| 7 | FIndex | 序号 | int | - | ✓ |  |

### 38. `T_CRM_CalendarItems_L` — T_CRM_CalendarItems_L(日历事项多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FID | 主表内码 | bigint | - | ✓ | PK |
| 3 | FLOCALEID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(20) | 20 |  |  |

### 39. `T_CRM_CalendarMe` — T_CRM_CalendarMe(我的日历)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FUserID | 用户内码 | bigint | - | ✓ |  |
| 3 | FSrcFormId | 事项类型 | varchar(50) | 50 | ✓ |  |
| 4 | FSelected | 是否显示 | int | - | ✓ |  |

### 40. `T_CRM_CalendarOthers` — T_CRM_CalendarOthers(他人日历)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FUserID | 用户内码 | bigint | - | ✓ |  |
| 3 | FEmpID | 员工内码 | bigint | - | ✓ |  |

### 41. `T_CRM_CalendarSetting` — T_CRM_CalendarSetting(日历设置)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FUserID | 用户 | bigint | - | ✓ |  |
| 3 | FACTIVEVIEWTYPE | 默认视图 | varchar(20) | 20 | ✓ |  |
| 4 | FSTARTDAYOFWEEK | 第一个工作日 | varchar(20) | 20 | ✓ |  |
| 5 | FWORKSTARTTIME | 上班时间 | datetime | - |  |  |
| 6 | FWORKENDTIME | 下班时间 | datetime | - |  |  |
| 7 | FMONDAY | 星期一 | char(1) | 1 | ✓ |  |
| 8 | FTUESDAY | 星期二 | char(1) | 1 | ✓ |  |
| 9 | FWEDNESDAY | 星期三 | char(1) | 1 | ✓ |  |
| 10 | FTHURSDAY | 星期四 | char(1) | 1 | ✓ |  |
| 11 | FFRIDAY | 星期五 | char(1) | 1 | ✓ |  |
| 12 | FSATURDAY | 星期六 | char(1) | 1 | ✓ |  |
| 13 | FSUNDAY | 星期天 | char(1) | 1 | ✓ |  |

### 42. `T_CRM_ComputeOptions` — T_CRM_ComputeOptions(客户价值计算方案)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 计算方案主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 单据状态 | varchar(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 5 | FVALUEMODEL | 客户价值模型主键 | int | - | ✓ |  |
| 6 | FVALUECLASS | 客户价值等级设置主键 | int | - | ✓ |  |
| 7 | FREMARK | 方案说明 | nvarchar(50) | 50 | ✓ |  |
| 8 | FISDEFAULT | 默认方案 | char(1) | 1 | ✓ |  |

### 43. `T_CRM_ComputeOptions_L` — T_CRM_ComputeOptions_L(客户价值计算方案多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 计算方案主键 | int | - | ✓ | PK |
| 3 | FLocaleID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 44. `T_CRM_CustRelaTable` — T_CRM_CustRelaTable(合并客户相关表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTableName | 表名 | nvarchar(100) | 100 | ✓ |  |
| 2 | FForeighName | 外键名 | nvarchar(100) | 100 | ✓ |  |

### 45. `T_CRM_Customer` — T_CRM_Customer(CRM客户表)

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCUSTID | 主表内码 | int | - | ✓ |  |
| 2 | FEntryId | 分录内码 | int | - | ✓ |  |
| 3 | FMAINCONTACT | 主联系人 | nvarchar(50) | 50 | ✓ |  |
| 4 | FPHONE | 电话 | nvarchar(50) | 50 | ✓ |  |
| 5 | FLASTCONTACTDATE | 最后接触日期 | datetime | - |  |  |
| 6 | FSUPERIORCUSTID | 上级客户 | int | - | ✓ |  |
| 7 | FACCOUNTRECEIVE | 应收账款余额 | decimal(23,10) | 23 |  |  |
| 8 | FSRCID | 源单内码 | int | - |  |  |
| 9 | FSRCFORMID | 源单类型 | varchar(50) | 50 |  |  |
| 10 | FValue | 客户价值 | varchar(50) | 50 |  |  |
| 11 | FCUSTTYPE | 客户类型 | varchar(36) | 36 |  |  |
| 12 | FYEARORDER | 本年订单金额 | decimal(23,10) | 23 |  |  |
| 13 | FTOTALORDER | 累计订单金额 | decimal(23,10) | 23 |  |  |
| 14 | FAVERAGEORDER | 年平均订单额 | decimal(23,10) | 23 |  |  |
| 15 | FYEARRECEIVE | 本年收款金额 | decimal(23,10) | 23 |  |  |
| 16 | FTOTALRECEIVE | 累计收款金额 | decimal(23,10) | 23 |  |  |
| 17 | FYEAROUTSTOCK | 本年出库金额 | decimal(23,10) | 23 |  |  |
| 18 | FTOTALOUTSTOCK | 累计出库金额 | decimal(23,10) | 23 |  |  |
| 19 | FEXPIRERECEIVE | 超期应收款 | decimal(23,10) | 23 |  |  |
| 20 | FLATESTDATE | 最后收款日期 | datetime | - |  |  |
| 21 | FLATESTRECEIVE | 最后收款金额 | decimal(23,10) | 23 |  |  |
| 22 | FMARACTIVITYID | 市场活动 | int | - |  |  |
| 23 | FWEIXINMARKETINGID | 微信营销 | int | - |  |  |

### 46. `T_CRM_DataRule` — T_CRM_DataRule(CRM数据权限配置表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FBILLNO | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDATARULETYPE | 分配方式 | varchar(20) | 20 | ✓ |  |
| 4 | FROLEID | 角色主键 | int | - | ✓ |  |
| 5 | FUSERID | 用户主键 | int | - | ✓ |  |

### 47. `T_CRM_DataRuleDeptEntry` — T_CRM_DataRuleDeptEntry(其它有权限部门表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FEntryID | 权限项明细主键 | bigint | - | ✓ |  |
| 3 | FOTHERDEPT | 其它部门ID | bigint | - | ✓ |  |

### 48. `T_CRM_DataRuleEmpEntry` — T_CRM_DataRuleEmpEntry(其它有权限员工表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FEntryID | 权限项明细主键 | bigint | - | ✓ |  |
| 3 | FOTHEREMP | 其它员工主健 | int | - | ✓ |  |

### 49. `T_CRM_DataRuleEntry` — T_CRM_DataRuleEntry(CRM数据权限配置明细表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 表头主键 | bigint | - | ✓ | PK |
| 2 | FEntryID | 明细项主键 | bigint | - | ✓ |  |
| 3 | FALLOBJECTID | 业务对象主键 | varchar(36) | 36 | ✓ |  |
| 4 | FUNDEREMP | 允许下属 | char(1) | 1 | ✓ |  |
| 5 | FALLUNDEREMP | 允许所有下属 | char(1) | 1 | ✓ |  |
| 6 | FMYDEPT | 允许本部门 | char(1) | 1 | ✓ |  |
| 7 | FUNDERDEPT | 允许下级部门 | char(1) | 1 | ✓ |  |
| 8 | FALLUNDERDEPT | 允许所有下级部门 | char(1) | 1 | ✓ |  |

### 50. `T_CRM_HandleRecord` — T_CRM_HandleRecord(服务工单处理记录)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 维修工单ID | bigint | - | ✓ | PK |
| 2 | FEntryID | 处理记录ID | bigint | - | ✓ |  |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FSTARTDATETIME | 处理时间从 | datetime | - |  |  |
| 5 | FENDDATETIME | 至 | datetime | - |  |  |
| 6 | FDEPTID | 处理部门 | int | - | ✓ |  |
| 7 | FHANDLERID | 处理人 | int | - | ✓ |  |
| 8 | FREASON | 问题原因 | nvarchar(500) | 500 | ✓ |  |
| 9 | FSOLUTION | 处理方案 | nvarchar(500) | 500 | ✓ |  |
| 10 | FRESULT | 处理结果 | nvarchar(500) | 500 | ✓ |  |
| 11 | FREMARK | 备注说明 | nvarchar(500) | 500 | ✓ |  |
| 12 | FHANDLESTATUS | 维修状态 | char(1) | 1 | ✓ |  |

### 51. `T_CRM_HandleTrack` — T_CRM_HandleTrack(处理跟踪)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 服务请求ID | bigint | - | ✓ | PK |
| 2 | FEntryID | 单据体ID | bigint | - | ✓ |  |
| 3 | FHANDLERID | 处理人 | int | - | ✓ |  |
| 4 | FDEPTID | 处理部门 | int | - | ✓ |  |
| 5 | FACTION | 处理操作 | varchar(20) | 20 | ✓ |  |
| 6 | FDESC | 操作说明 | nvarchar(500) | 500 | ✓ |  |
| 7 | FDATETIME | 操作时间 | datetime | - |  |  |
| 8 | FSTATUS | 当前状态 | varchar(20) | 20 | ✓ |  |
| 9 | FREPAIRORDERID | 维修工单主键 | bigint | - |  |  |
| 10 | FREPAIRORDERENTRYID | 维修工单分录主键 | bigint | - |  |  |

### 52. `T_CRM_KMPSyncSetting` — T_CRM_KMPSyncSetting(数据同步设置)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | varchar(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FISDEFAULT | 是否默认 | char(1) | 1 |  |  |

### 53. `T_CRM_KMPSyncSetting_L` — T_CRM_KMPSyncSetting_L(数据同步设置多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FLocaleID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 54. `T_CRM_LATESTINFOCONFIG` — T_CRM_LATESTINFOCONFIG(业务动态配置表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FFORMID | 表单唯一标识 | varchar(36) | 36 | ✓ |  |
| 3 | FACTION | 操作代码 | nvarchar(36) | 36 | ✓ |  |
| 4 | FPROPERTYNAME | 显示属性字段 | nvarchar(36) | 36 | ✓ |  |
| 5 | FITEMNAME | 辅助资料名称 | nvarchar(36) | 36 | ✓ |  |
| 6 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |

### 55. `T_CRM_LATESTINFOCONFIG_L` — T_CRM_LATESTINFOCONFIG_L(业务动态配置多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | bigint | - | ✓ |  |
| 2 | FID | 业务动态配置主键 | bigint | - | ✓ | PK |
| 3 | FLOCALEID | 语言标识 | int | - | ✓ |  |
| 4 | FCONTENT | 内容 | nvarchar(255) | 255 | ✓ |  |

### 56. `T_CRM_LATESTINFOFILTER` — T_CRM_LATESTINFOFILTER(业务动态过滤表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK |
| 2 | FFORMID | 表单唯一标识 | varchar(36) | 36 | ✓ |  |
| 3 | FSQL | SQL | ntext | - | ✓ |  |

### 57. `T_CRM_LatestInfo` — T_CRM_LatestInfo(业务动态)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FFORMID | 业务类型 | varchar(36) | 36 | ✓ |  |
| 4 | FBILLID | 业务单据 | int | - | ✓ |  |
| 5 | FUSERID | 用户 | int | - | ✓ |  |
| 6 | FDATE | 时间 | datetime | - |  |  |
| 7 | FCONTENT | 内容 | nvarchar(255) | 255 | ✓ |  |
| 8 | FPARENTID | 父项 | int | - | ✓ |  |
| 9 | FEMP | 职员 | int | - | ✓ |  |
| 10 | FADDRESS | 签到位置 | nvarchar(200) | 200 |  |  |
| 11 | FSIGNINID | 签到记录ID | int | - |  |  |

### 58. `T_CRM_LatestInfo_Imagess` — T_CRM_LatestInfo_Imagess(业务动态单据体)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主表内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 主键 | bigint | - | ✓ |  |
| 3 | FIMAGESS | 图片 | nvarchar(100) | 100 | ✓ |  |

### 59. `T_CRM_MATERIAL` — T_CRM_MATERIAL(物料-服务页签)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料主键 | bigint | - | ✓ |  |
| 2 | FEntryId | 明细内码 | bigint | - | ✓ |  |
| 3 | FISSVACTIVED | 是否启用服务 | char(1) | 1 | ✓ |  |
| 4 | FISALLOWTOPRODUCTFILE | 是否允许生成产品档案 | char(1) | 1 | ✓ |  |
| 5 | FISGSUARANTEE | 是否有保修 | char(1) | 1 | ✓ |  |
| 6 | FGSUARANTEEPERIOD | 保修时长 | int | - | ✓ |  |

### 60. `T_CRM_MarketActiContact` — T_CRM_MarketActiContact(市场活动对象)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | Seq | 序号 | int | - | ✓ |  |
| 4 | FCONTACT | 营销对象 | int | - | ✓ |  |

### 61. `T_CRM_MarketActivity` — T_CRM_MarketActivity(市场活动)

- 字段 **28** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FBILLNO | 营销编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FACTIVITYTYPE | 活动类型 | varchar(36) | 36 |  |  |
| 10 | FSTARTTIME | 有效期开始 | datetime | - | ✓ |  |
| 11 | FENDTIME | 有效期结束 | datetime | - | ✓ |  |
| 12 | FACTIVITYTITLE | 活动主题 | nvarchar(510) | 510 |  |  |
| 13 | FACTIVITYGOAL | 活动目标 | nvarchar(510) | 510 |  |  |
| 14 | FAUTOSTART | 审核后立即执行 | char(1) | 1 |  |  |
| 15 | FAUTOEND | 到期自动结束 | char(1) | 1 |  |  |
| 16 | FBUDGET | 预算费用 | decimal(23,10) | 23 |  |  |
| 17 | FFORCASTREVENUE | 预计收入 | decimal(23,10) | 23 |  |  |
| 18 | FCONTENT | 活动内容 | nvarchar(510) | 510 | ✓ |  |
| 19 | FPOTENTIALCUSTCOUNT | 潜在客户数 | int | - |  |  |
| 20 | FPOTENTIALOPPCOUNT | 潜在商机数 | int | - |  |  |
| 21 | FPOTENTIALCLUECOUNT | 潜在线索数 | int | - |  |  |
| 22 | FTRANSFERDCUSTCOUNT | 转交易客户数 | int | - |  |  |
| 23 | FCLUERATE | 线索转化率 | decimal(23,10) | 23 |  |  |
| 24 | FFORCASTDEALAMOUNT | 预计成交金额 | decimal(23,10) | 23 |  |  |
| 25 | FACTDEALAMOUNT | 实际成交金额 | decimal(23,10) | 23 |  |  |
| 26 | FSALEORGID | 营销组织 | int | - |  |  |
| 27 | FSALEDEPTID | 营销部门 | int | - |  |  |
| 28 | FBEMPID | 营销人员 | int | - |  |  |

### 62. `T_CRM_MarketActivity_L` — T_CRM_MarketActivity_L(市场活动多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FLocaleID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |

### 63. `T_CRM_OPPCOMPETITOR` — T_CRM_OPPCOMPETITOR(商业机会竞争分析)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 商机内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | FCOMPID | 竞争对手 | int | - | ✓ |  |
| 4 | FCOMPLEVEL | 竞争级别 | varchar(20) | 20 | ✓ |  |
| 5 | FCOMPPORD | 产品代码 | int | - | ✓ |  |
| 6 | FCOMPADVANTAGE | 优势分析 | nvarchar(255) | 255 | ✓ |  |
| 7 | FCOMPINFERIOR | 劣势分析 | nvarchar(255) | 255 | ✓ |  |
| 8 | FCOPINGSTRATEGY | 应对策略 | nvarchar(255) | 255 | ✓ |  |

### 64. `T_CRM_OPPEXPENSE` — T_CRM_OPPEXPENSE(商业机会费用)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 商机内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | FEXPENSEITEMID | 费用项目 | int | - |  |  |
| 4 | FORGAMOUNT | 申请金额 | decimal(23,10) | 23 |  |  |
| 5 | FLOCAMOUNT | 申请金额(本位币) | decimal(23,10) | 23 |  |  |
| 6 | FPUSHREQUESTAMOUNT | 费用申请关联金额 | decimal(23,10) | 23 |  |  |
| 7 | FEXPENSEREMARK | 备注 | nvarchar(255) | 255 |  |  |

### 65. `T_CRM_OPPORTUNITY` — T_CRM_OPPORTUNITY(商业机会)

- 字段 **45** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FBILLNO | 商机编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FOPPNAME | 商机名称 | nvarchar(255) | 255 |  |  |
| 4 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 5 | FCUSTOMERID | 客户 | bigint | - | ✓ |  |
| 6 | FWINDATE | 输赢日期 | datetime | - |  |  |
| 7 | FSUMMARY | 商机总结 | nvarchar(2000) | 2000 | ✓ |  |
| 8 | FSALEDEPTID | 销售部门 | bigint | - |  |  |
| 9 | FSALEGROUPID | 销售组 | bigint | - |  |  |
| 10 | FBEMPID | 销售员 | bigint | - | ✓ |  |
| 11 | FDEALDATE | 预计成交日期 | datetime | - |  |  |
| 12 | FSTARTDATE | 开始日期 | datetime | - |  |  |
| 13 | FOPPSOURCE | 机会来源 | varchar(20) | 20 | ✓ |  |
| 14 | FOPPLEVEL | 机会大小 | varchar(20) | 20 | ✓ |  |
| 15 | FCONTACTID | 联系人 | int | - | ✓ |  |
| 16 | FPHONE | 联系方式 | nvarchar(50) | 50 | ✓ |  |
| 17 | FJOBTITLE | 职务 | nvarchar(50) | 50 | ✓ |  |
| 18 | FCUSTADDRESS | 客户地址 | nvarchar(200) | 200 | ✓ |  |
| 19 | FRELATECUST | 相关客户 | int | - | ✓ |  |
| 20 | FOPPORGID | 商机组织 | int | - | ✓ |  |
| 21 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 22 | FLOCALCURRID | 本位币 | int | - | ✓ |  |
| 23 | FESTIMATEINCOME | 预计收入 | decimal(23,10) | 23 | ✓ |  |
| 24 | FBILLSUCCESSRATE | 商机成功率 | decimal(23,10) | 23 | ✓ |  |
| 25 | FSALEMETHODID | 销售方法 | int | - | ✓ |  |
| 26 | FSALEPHASEID | 销售阶段 | int | - | ✓ |  |
| 27 | FCURRENTEMPID | 当前阶段负责人 | int | - |  |  |
| 28 | FEXCHANGETYPEID | 汇率类型 | int | - | ✓ |  |
| 29 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 30 | FISINCLUDEDTAX | 是否含税 | char(1) | 1 | ✓ |  |
| 31 | FCLOSESTATUS | 关闭状态 | char(1) | 1 | ✓ |  |
| 32 | FSOURCEBILLTYPE | 源单类型 | varchar(36) | 36 | ✓ |  |
| 33 | FSOURCEBILLNO | 源单编号 | nvarchar(50) | 50 | ✓ |  |
| 34 | FWINAMOUNT | 输赢金额 | decimal(23,10) | 23 | ✓ |  |
| 35 | FCREATORID | 创建组织 | int | - | ✓ |  |
| 36 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 37 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 38 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 39 | FCLOSERID | 关闭人 | int | - | ✓ |  |
| 40 | FCLOSEDATE | 关闭日期 | datetime | - |  |  |
| 41 | FOPPNOTE | 机会说明 | nvarchar(2000) | 2000 | ✓ |  |
| 42 | FWINREASON | 输赢原因 | nvarchar(100) | 100 |  |  |
| 43 | FLASTCONDATE | 最近联系日期 | datetime | - |  |  |
| 44 | FMARACTIVITYID | 市场活动 | int | - |  |  |
| 45 | FWEIXINMARKETINGID | 微信营销 | int | - |  |  |

### 66. `T_CRM_OPPORTUNITYPRODUCT` — T_CRM_OPPORTUNITYPRODUCT(商业机会兴趣产品)

- 字段 **26** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 商机内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | FMATERIALID | 产品代码 | int | - | ✓ |  |
| 4 | FMATERIALNAME | 产品名称 | nvarchar(255) | 255 |  |  |
| 5 | FMATERIALMODEL | 规格型号 | nvarchar(510) | 510 |  |  |
| 6 | FUNITID | 单位 | int | - | ✓ |  |
| 7 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 9 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 10 | FTAXRATE | 税率 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDISCOUNTRATE | 折扣率[%] | decimal(23,10) | 23 | ✓ |  |
| 12 | FDISCOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FTAXAMOUNT_LC | 税额(本位币) | decimal(23,10) | 23 | ✓ |  |
| 15 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FAMOUNT_LC | 金额(本位币) | decimal(23,10) | 23 | ✓ |  |
| 17 | FALLAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 18 | FALLAMOUNT_LC | 价税合计(本位币) | decimal(23,10) | 23 | ✓ |  |
| 19 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 20 | FBASEUNITQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 21 | FDEALQTY | 成交数量 | decimal(23,10) | 23 |  |  |
| 22 | FDEALAMOUNT | 成交金额 | decimal(23,10) | 23 |  |  |
| 23 | FBASEDEALQTY | 基本单位成交数量 | decimal(23,10) | 23 |  |  |
| 24 | FDEALAMOUNT_LC | 成交金额(本位币) | decimal(23,10) | 23 |  |  |
| 25 | FALLDEALAMOUNT | 实际收入价税合计 | decimal(23,10) | 23 |  |  |
| 26 | FALLDEALAMOUNT_LC | 实际收入价税合计(本位币) | decimal(23,10) | 23 |  |  |

### 67. `T_CRM_OPPORTUNITYROLE` — T_CRM_OPPORTUNITYROLE(商业机会联系人角色)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 商机内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | FROLEID | 角色 | nvarchar(50) | 50 |  |  |
| 4 | FRCONTACTID | 联系人 | bigint | - |  |  |
| 5 | FRCUSTOMERID | 客户 | bigint | - |  |  |

### 68. `T_CRM_OPPPHASE` — T_CRM_OPPPHASE(商业机会销售阶段)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 商机内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | FSEQPhase | 行号 | int | - | ✓ |  |
| 4 | FPHASEID | 销售阶段 | bigint | - | ✓ |  |
| 5 | FISCURRENT | 是否当前阶段 | char(1) | 1 |  |  |
| 6 | FSTARTTIMEPLAN | 计划开始日期 | datetime | - |  |  |
| 7 | FENDTIMEPLAN | 计划结束日期 | datetime | - |  |  |
| 8 | FSTARTTIMEREAL | 实际开始日期 | datetime | - |  |  |
| 9 | FENDTIMEREAL | 实际结束日期 | datetime | - |  |  |
| 10 | FESTIMATE | 预计金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FSUCCESSRATE | 成功率[%] | decimal(23,10) | 23 | ✓ |  |
| 12 | FEMPID | 负责人 | bigint | - | ✓ |  |
| 13 | FDEPTID | 负责部门 | bigint | - | ✓ |  |
| 14 | FCURRORGID | 组织 | bigint | - | ✓ |  |
| 15 | FDISTRIBUTEAMOUNT | 业绩分配 | decimal(23,10) | 23 | ✓ |  |
| 16 | FPROCESSNOTE | 阶段总结 | nvarchar(255) | 255 | ✓ |  |
| 17 | FEVELId | 评估内码 | bigint | - | ✓ |  |
| 18 | FRESULT | 评估结果 | varchar(20) | 20 |  |  |
| 19 | FDESCRIPTION | 阶段说明 | nvarchar(255) | 255 |  |  |

### 69. `T_CRM_OppRelateCust` — T_CRM_OppRelateCust(商业机会相关客户)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FID | 商机内码 | bigint | - | ✓ | PK |
| 3 | FRELATECUST | 相关客户 | int | - | ✓ |  |

### 70. `T_CRM_Opportunity_LK` — T_CRM_Opportunity_LK(商业机会关联表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 商机内码 | bigint | - | ✓ | PK |
| 2 | FLinkId | 主键 | bigint | - | ✓ |  |
| 3 | FFlowId | FFlowId | varchar(36) | 36 | ✓ |  |
| 4 | FFlowLineId | FFlowLineId | int | - | ✓ |  |
| 5 | FRuleId | 转换规则 | varchar(36) | 36 | ✓ |  |
| 6 | FSTableId | 源表ID | int | - | ✓ |  |
| 7 | FSTableName | 源表名称 | varchar(30) | 30 | ✓ |  |
| 8 | FSBillId | 源单内码 | varchar(36) | 36 | ✓ |  |
| 9 | FSId | 源单分录 | varchar(36) | 36 | ✓ |  |

### 71. `T_CRM_OtherHandler` — T_CRM_OtherHandler(服务工单其他处理人)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | bigint | - | ✓ |  |
| 2 | FEntryID | 单据体ID | bigint | - | ✓ |  |
| 3 | FOTHERHANDLERID | 其他处理人 | int | - | ✓ |  |

### 72. `T_CRM_PRODUCTFILE` — T_CRM_PRODUCTFILE(产品档案)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FMasterId | FMasterId | int | - | ✓ |  |
| 3 | FNUMBER | 编号 | nvarchar(255) | 255 | ✓ |  |
| 4 | FLOT | 批号 | nvarchar(50) | 50 | ✓ |  |
| 5 | FDOCUMENTSTATUS | 状态 | varchar(1) | 1 | ✓ |  |
| 6 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 7 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 8 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FMODIFIERID | 编辑人 | int | - | ✓ |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 13 | FMATERIALID | 产品代码 | int | - | ✓ |  |
| 14 | FPURCHASECUSTID | 购买客户 | int | - | ✓ |  |
| 15 | FSVCUSTID | 服务对象 | int | - | ✓ |  |
| 16 | FUNITID | 单位 | int | - | ✓ |  |
| 17 | FEXPIRYDATE | 保修期 | datetime | - |  |  |
| 18 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FSERIALNO | SN号 | nvarchar(50) | 50 | ✓ |  |
| 20 | FOUTSTOREDATE | 出库日期 | datetime | - |  |  |
| 21 | FSAL_OUTSTOCKID | 出库单ID | nvarchar(180) | 180 | ✓ |  |
| 22 | FSAL_OUTSTOCKSNID | 出库单明细视图ID | nvarchar(100) | 100 | ✓ |  |
| 23 | FLOT_TEXT | 批号资料 | nvarchar(510) | 510 |  |  |
| 24 | FSOORDERNO | 订单单号 | nvarchar(100) | 100 |  |  |
| 25 | FSIGNDATE | 审核日期 | datetime | - |  |  |
| 26 | FSINGER | 审核人 | bigint | - |  |  |
| 27 | FBOMID | BOM版本 | int | - |  |  |

### 73. `T_CRM_PRODUCTFILE_L` — T_CRM_PRODUCTFILE_L(产品档案多语言

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | bigint | - | ✓ |  |
| 2 | FID | 主键 | int | - | ✓ | PK |
| 3 | FLocaleID | 多语言ID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 74. `T_CRM_RELEVANTCUST` — T_CRM_RELEVANTCUST(相关客户)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCUSTID | 客户主键 | int | - | ✓ |  |
| 2 | FEntryID | 分录主键 | int | - | ✓ |  |
| 3 | FRELATION | 客户关系 | varchar(20) | 20 | ✓ |  |
| 4 | FRELACUSTOMER | 相关客户 | int | - | ✓ |  |
| 5 | FRELACONTACT | 客户联系人 | int | - | ✓ |  |
| 6 | FRELATEL | 联系方式 | nvarchar(50) | 50 | ✓ |  |
| 7 | FRELAREMARK | 说明 | nvarchar(255) | 255 | ✓ |  |

### 75. `T_CRM_REPAIREXPENSE` — T_CRM_REPAIREXPENSE(服务工单-费用)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 维修单ID | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | FSEQ | 行号 | int | - |  |  |
| 4 | FEXPENSEITEMID | 费用项目 | int | - | ✓ |  |
| 5 | FEXPENSEAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FEXPENSEAMOUNT_LC | 金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 7 | FEXPENSEMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 8 | FERJOINAMOUNT | 费用申请关联金额 | decimal(23,10) | 23 | ✓ |  |

### 76. `T_CRM_REPAIRINCOME` — T_CRM_REPAIRINCOME(服务工单-收入)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 维修单ID | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | FSEQ | 行号 | int | - |  |  |
| 4 | FINCOMEITEMID | 费用项目 | int | - | ✓ |  |
| 5 | FINCOMEAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FINCOMEAMOUNT_LC | 金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 7 | FINCOMEMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 8 | FARJOINAMOUNT | 其他应收关联金额 | decimal(23,10) | 23 | ✓ |  |

### 77. `T_CRM_RepairAccessory` — T_CRM_RepairAccessory(服务工单-配件服务清单)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 维修单ID | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | FACCESSORYID | 产品 | int | - | ✓ |  |
| 4 | FAMOUNT | 数量 | decimal(23,10) | 23 | ✓ |  |
| 5 | FAPPLYTYPE | 申请类型 | varchar(20) | 20 | ✓ |  |
| 6 | FAPPLYID | 申请人 | int | - | ✓ |  |
| 7 | FAPPLYDPTID | 申请组织 | int | - | ✓ |  |
| 8 | FLINKAMOUNT | 关联数量 | decimal(23,10) | 23 | ✓ |  |

### 78. `T_CRM_RepairOrder` — T_CRM_RepairOrder(服务工单表)

- 字段 **37** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 维修工单ID | bigint | - | ✓ | PK |
| 2 | FBILLNO | 工单号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 处理状态 | char(1) | 1 | ✓ |  |
| 4 | FSRORGID | 客服组织 | int | - | ✓ |  |
| 5 | FSVORGID | 服务组织 | int | - | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FSINGER | 审核人 | int | - | ✓ |  |
| 11 | FSIGNDATE | 审核日期 | datetime | - |  |  |
| 12 | FCLOSEUSER | 关闭人 | int | - | ✓ |  |
| 13 | FCLOSEDATE | 关闭日期 | datetime | - |  |  |
| 14 | FCLOSESTATUS | 关闭状态 | int | - | ✓ |  |
| 15 | FREQUESTTYPE | 反馈类型 | varchar(36) | 36 | ✓ |  |
| 16 | FDATE | 反馈时间 | datetime | - |  |  |
| 17 | FREQFINISHDATE | 客户要求完成 | datetime | - |  |  |
| 18 | FDESCRIPTION | 问题描述 | nvarchar(500) | 500 | ✓ |  |
| 19 | FPRODUCTFILEID | 产品档案 | int | - | ✓ |  |
| 20 | FMATERIALID | 产品代码 | int | - | ✓ |  |
| 21 | FCUSTOMERID | 服务对象 | int | - | ✓ |  |
| 22 | FCONTACTID | 联系人 | int | - | ✓ |  |
| 23 | FADDRESS | 服务地址 | nvarchar(500) | 500 | ✓ |  |
| 24 | FASSIGNDESC | 派工说明 | nvarchar(500) | 500 | ✓ |  |
| 25 | FHANDLER | 处理人 | int | - | ✓ |  |
| 26 | FHANDLEDEPTID | 处理部门 | int | - | ✓ |  |
| 27 | FMUSTFINISHDATE | 要求完成时间 | datetime | - |  |  |
| 28 | FPURCHASECUSTID | 购买客户 | int | - | ✓ |  |
| 29 | FSOURCEBILLTYPE | 源单类型 | varchar(36) | 36 | ✓ |  |
| 30 | FSOURCEBILLNO | 源单编号 | nvarchar(50) | 50 | ✓ |  |
| 31 | FASSIGNDEPT | 派工部门 | int | - | ✓ |  |
| 32 | FASSIGNERID | 派工人 | int | - | ✓ |  |
| 33 | FBOMID | BOM版本 | int | - |  |  |
| 34 | FEXCHANGETYPE | 汇率类型 | int | - |  |  |
| 35 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 |  |  |
| 36 | FCURRENCYID | 币别 | int | - |  |  |
| 37 | FLOCALCURRID | 本位币 | int | - |  |  |

### 79. `T_CRM_RepairOrderExpense` — T_CRM_RepairOrderExpense(服务工单费用)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 服务工单内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | FEXPENSEITEMID | 费用项目 | int | - |  |  |
| 4 | FORGAMOUNT | 申请金额 | decimal(23,10) | 23 |  |  |
| 5 | FLOCAMOUNT | 申请金额(本位币) | decimal(23,10) | 23 |  |  |
| 6 | FPUSHREQUESTAMOUNT | 费用申请关联金额 | decimal(23,10) | 23 |  |  |
| 7 | FEXPENSEREMARK | 备注 | nvarchar(255) | 255 |  |  |

### 80. `T_CRM_RepairOrder_LK` — T_CRM_RepairOrder_LK(服务工单关联表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 维修工单ID | bigint | - | ✓ | PK |
| 2 | FLinkId | 主键 | bigint | - | ✓ |  |
| 3 | FFlowId | FFlowId | varchar(36) | 36 | ✓ |  |
| 4 | FFlowLineId | FFlowLineId | int | - | ✓ |  |
| 5 | FRuleId | 转换规则 | varchar(36) | 36 | ✓ |  |
| 6 | FSTableId | 源表ID | int | - | ✓ |  |
| 7 | FSTableName | 源表名称 | varchar(30) | 30 | ✓ |  |
| 8 | FSBillId | 源单内码 | varchar(36) | 36 | ✓ |  |
| 9 | FSId | 源单分录 | varchar(36) | 36 | ✓ |  |

### 81. `T_CRM_SALEMETHOD` — T_CRM_SALEMETHOD(销售方法)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FMasterId | 基础资料内码 | int | - | ✓ |  |
| 3 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 数据状态 | varchar(1) | 1 | ✓ |  |
| 5 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 6 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 7 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FMETHODTYPE | 方法类型 | varchar(20) | 20 | ✓ |  |
| 13 | FDEFAULT | 默认方法 | char(1) | 1 | ✓ |  |

### 82. `T_CRM_SALEMETHOD_L` — T_CRM_SALEMETHOD_L(销售方法多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FLocaleID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 83. `T_CRM_SALEPHASE` — T_CRM_SALEPHASE(销售阶段)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FMasterId | 基础资料内码 | int | - | ✓ |  |
| 3 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 数据状态 | varchar(1) | 1 | ✓ |  |
| 5 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 6 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 7 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FMETHODID | 方法内码 | int | - | ✓ |  |
| 13 | FSUCCESSRATE | 成功率[%] | decimal(23,10) | 23 | ✓ |  |
| 14 | FDELAY | 阶段长(天数) | decimal(23,10) | 23 | ✓ |  |
| 15 | FCONTROLMODE | 控制模式 | varchar(20) | 20 | ✓ |  |
| 16 | FUSERDEFINESQL | SQL语句 | nvarchar(2000) | 2000 | ✓ |  |
| 17 | FUSERDEFINETIPS | 提示信息 | nvarchar(255) | 255 | ✓ |  |
| 18 | FALERTFLAT | 是否提醒 | char(1) | 1 | ✓ |  |
| 19 | FPREDAYS | 提前天数 | decimal(23,10) | 23 | ✓ |  |
| 20 | FPRETYPE | 时间单位 | varchar(20) | 20 | ✓ |  |
| 21 | FEVALFLAG | 启用评估 | char(1) | 1 |  |  |
| 22 | FEVALER | 默认评估对象 | varchar(100) | 100 |  |  |

### 84. `T_CRM_SALEPHASECONDITION` — T_CRM_SALEPHASECONDITION(销售阶段推进条件)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主表内码 | int | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FBILLTYPE | 单据类型 | varchar(20) | 20 | ✓ |  |
| 4 | FCONDITION | 过滤条件 | nvarchar(2000) | 2000 | ✓ |  |
| 5 | FBILLCOUNT | 单据张数(>=) | int | - | ✓ |  |
| 6 | FCONDITIONDSP | 说明 | nvarchar(255) | 255 | ✓ |  |

### 85. `T_CRM_SALEPHASE_L` — T_CRM_SALEPHASE_L(销售阶段多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FLocaleID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 86. `T_CRM_SVTI_L` — T_CRM_SVTI_L(客户信息表多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FLocaleID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |

### 87. `T_CRM_ServiceRequest` — T_CRM_ServiceRequest(客户反馈)

- 字段 **33** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 服务请求ID | bigint | - | ✓ | PK |
| 2 | FBILLNO | 反馈单号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 服务请求状态 | char(1) | 1 | ✓ |  |
| 4 | FSUBJECT | 主题 | nvarchar(50) | 50 | ✓ |  |
| 5 | FREQUESTFROM | 反馈方式 | varchar(36) | 36 | ✓ |  |
| 6 | FREQUESTTYPE | 反馈类型 | varchar(36) | 36 | ✓ |  |
| 7 | FDATE | 反馈时间 | datetime | - |  |  |
| 8 | FREQFINISHDATE | 要求完成时间 | datetime | - |  |  |
| 9 | FDESCRIPTION | 问题描述 | nvarchar(500) | 500 | ✓ |  |
| 10 | FHANDLER | 处理负责人 | int | - | ✓ |  |
| 11 | FHANDLEDEPTID | 处理部门 | int | - |  |  |
| 12 | FSRORGID | 客服组织 | int | - | ✓ |  |
| 13 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 14 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 15 | FSIGNDATE | 审核日期 | datetime | - |  |  |
| 16 | FCLOSEDATE | 关闭日期 | datetime | - |  |  |
| 17 | FCLOSEUSER | 关闭人 | int | - | ✓ |  |
| 18 | FSINGER | 审核人 | int | - | ✓ |  |
| 19 | FCREATORID | 创建人 | int | - | ✓ |  |
| 20 | FCLOSESTATUS | 关闭状态 | int | - | ✓ |  |
| 21 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 22 | FMATERIALID | 产品代码 | int | - | ✓ |  |
| 23 | FADDRESS | 服务地址 | nvarchar(500) | 500 | ✓ |  |
| 24 | FPRODUCTFILEID | 产品档案 | int | - | ✓ |  |
| 25 | FCUSTOMERID | 服务对象 | int | - | ✓ |  |
| 26 | FCONTACTID | 联系人 | int | - | ✓ |  |
| 27 | FPURCHASECUSTID | 购买客户 | int | - | ✓ |  |
| 28 | FBOMID | BOM版本 | int | - |  |  |
| 29 | FOPPID | 商机内码 | bigint | - |  |  |
| 30 | FSALEPHASEID | 销售阶段 | int | - |  |  |
| 31 | FLOT | 批号 | nvarchar(50) | 50 | ✓ |  |
| 32 | FLOT_TEXT | 批号资料 | nvarchar(510) | 510 |  |  |
| 33 | FQUALITYPROBLEM | 产品质量问题 | char(1) | 1 |  |  |

### 88. `T_CRM_ServiceRequest_LK` — T_CRM_ServiceRequest_LK(客户反馈关联表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 服务请求单ID | bigint | - | ✓ | PK |
| 2 | FLinkId | 主键 | bigint | - | ✓ |  |
| 3 | FFlowId | FFlowId | varchar(36) | 36 | ✓ |  |
| 4 | FFlowLineId | FFlowLineId | int | - | ✓ |  |
| 5 | FRuleId | 转换规则 | varchar(36) | 36 | ✓ |  |
| 6 | FSTableId | 源表ID | int | - | ✓ |  |
| 7 | FSTableName | 源表名称 | varchar(30) | 30 | ✓ |  |
| 8 | FSBillId | 源单内码 | varchar(36) | 36 | ✓ |  |
| 9 | FSId | 源单分录 | varchar(36) | 36 | ✓ |  |

### 89. `T_CRM_SynthesizeConfig` — T_CRM_SynthesizeConfig(客户视图关联表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | nvarchar(36) | 36 | ✓ | PK |
| 2 | FTableName | 表名 | nvarchar(100) | 100 | ✓ |  |
| 3 | FPKFieldName | 主键名 | nvarchar(200) | 200 | ✓ |  |
| 4 | FForFieldName | 外键名 | nvarchar(200) | 200 | ✓ |  |
| 5 | FParentID | 父项内码 | nvarchar(36) | 36 | ✓ |  |

### 90. `T_CRM_SynthesizeView` — T_CRM_SynthesizeView(客户视图配置表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FViewID | 视图内码 | int | - | ✓ |  |
| 2 | FName | 视图名称 | nvarchar(100) | 100 |  |  |
| 3 | FID | 内码 | nvarchar(36) | 36 |  | PK |
| 4 | FRelaID | 关联内码 | nvarchar(36) | 36 |  |  |

### 91. `T_CRM_SynthesizeViewTableInfo` — T_CRM_SynthesizeViewTableInfo(客户视图信息表)

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FViewID | 视图内码 | int | - | ✓ |  |
| 3 | FShowType | 显示类型 | nvarchar(20) | 20 | ✓ |  |
| 4 | FConfigID | 配置内码 | nvarchar(36) | 36 | ✓ |  |
| 5 | FTableName | 表名 | nvarchar(100) | 100 | ✓ |  |
| 6 | FKeyName | 主键名 | nvarchar(100) | 100 | ✓ |  |
| 7 | FFieldName | 字段名 | nvarchar(100) | 100 | ✓ |  |
| 8 | FCaption | 标题 | nvarchar(200) | 200 | ✓ |  |
| 9 | FLeft | 左间距 | decimal(23,10) | 23 | ✓ |  |
| 10 | FTop | 上间距 | decimal(23,10) | 23 | ✓ |  |
| 11 | FWidth | 宽度 | decimal(23,10) | 23 | ✓ |  |
| 12 | FHeight | 高度 | decimal(23,10) | 23 | ✓ |  |
| 13 | FCtlType | 控件类型 | nvarchar(20) | 20 | ✓ |  |
| 14 | FFormat | 格式化数据 | nvarchar(40) | 40 | ✓ |  |
| 15 | FFont | 字体 | nvarchar(40) | 40 | ✓ |  |
| 16 | FQuoteTableName | 引用表名 | nvarchar(100) | 100 | ✓ |  |
| 17 | FQuoteTableNameAs | 引用表别名 | nvarchar(100) | 100 | ✓ |  |
| 18 | FQuoteFieldName | 引用字段名 | nvarchar(100) | 100 | ✓ |  |
| 19 | FQutoreForeName | 引用表外键名 | nvarchar(100) | 100 | ✓ |  |
| 20 | FWhere | 过滤条件 | nvarchar(400) | 400 | ✓ |  |
| 21 | FTarget | 展示控件主键 | nvarchar(100) | 100 |  |  |
| 22 | FTargetForm | 目标列表Form主键 | nvarchar(60) | 60 |  |  |
| 23 | FFilter | 目标列表过滤条件 | nvarchar(400) | 400 |  |  |

### 92. `T_CRM_TRADEOVERVIEW` — T_CRM_TRADEOVERVIEW(客户交易概览)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCUSTID | 客户ID | bigint | - | ✓ |  |
| 2 | FORGID | 组织ID | bigint | - | ✓ |  |
| 3 | FVALUETYPE | 数据类型 | int | - | ✓ |  |
| 4 | FVALUE | 数据值 | decimal(23,10) | 23 | ✓ |  |
| 5 | FCREATEDATE | 创建时间 | datetime | - |  |  |

### 93. `T_CRM_ValueClass` — T_CRM_ValueClass(客户价值等级设置)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 客户价值等级设置主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | varchar(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 5 | FCOMPUTETYPE | 计算方法 | varchar(20) | 20 | ✓ |  |
| 6 | FDESP | 说明 | nvarchar(50) | 50 | ✓ |  |

### 94. `T_CRM_ValueClassEntry` — T_CRM_ValueClassEntry(客户价值等级设置明细)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 客户价值等级设置主键 | int | - | ✓ | PK |
| 2 | FEntryID | 明细ID | int | - | ✓ |  |
| 3 | FREGIONFROM | 从 | decimal(23,10) | 23 | ✓ |  |
| 4 | FREGIONTO | 至 | decimal(23,10) | 23 | ✓ |  |
| 5 | FLEVEL | 等级 | nvarchar(50) | 50 | ✓ |  |
| 6 | FNOTE | 说明 | nvarchar(50) | 50 | ✓ |  |

### 95. `T_CRM_ValueClass_L` — T_CRM_ValueClass_L(客户价值等级设置多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 客户价值等级设置主键 | int | - | ✓ | PK |
| 3 | FLocaleID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 96. `T_CRM_ValueModel` — T_CRM_ValueModel(客户价值模型)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 客户价值模型主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | varchar(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 5 | FDESP | 说明 | nvarchar(50) | 50 | ✓ |  |

### 97. `T_CRM_ValueModelEntry` — T_CRM_ValueModelEntry(客户价值模型明细)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 客户价值模型主键 | int | - | ✓ | PK |
| 2 | FEntryID | 明细ID | int | - | ✓ |  |
| 3 | FVALUE | 权值 | decimal(23,10) | 23 | ✓ |  |
| 4 | FNOTE | 备注 | nvarchar(50) | 50 | ✓ |  |
| 5 | FVALUESETTINGID | 评分选项 | varchar(20) | 20 | ✓ |  |

### 98. `T_CRM_ValueModelReckoning` — T_CRM_ValueModelReckoning(客户价值得分表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCustomerID | 客户主键 | int | - | ✓ |  |
| 2 | FORGID | 组织ID | int | - | ✓ |  |
| 3 | FValueModelID | 客户价值模型主键 | int | - | ✓ |  |
| 4 | FValueSettingID | 客户价值评分选项主键 | int | - | ✓ |  |
| 5 | FPowerValue | 权值 | decimal(19,2) | 19 | ✓ |  |
| 6 | FValue | 得分值 | decimal(19,2) | 19 | ✓ |  |
| 7 | FCreateDate | 计算时间 | datetime | - |  |  |
| 8 | FTrueValue | 实际值 | nvarchar(100) | 100 | ✓ |  |

### 99. `T_CRM_ValueModel_L` — T_CRM_ValueModel_L(客户价值模型多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 客户价值评分主键 | int | - | ✓ | PK |
| 3 | FLocaleID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 100. `T_CRM_ValueSetting` — T_CRM_ValueSetting(客户价值评分选项)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 客户价值评分选项主键 | bigint | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FREMARKS | 说明 | nvarchar(50) | 50 | ✓ |  |
| 4 | FVALUESETID | 评分选项 | varchar(20) | 20 | ✓ |  |

### 101. `T_CRM_ValueSettingDefault` — T_CRM_ValueSettingDefault(评分选项表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 评分选项主键 | bigint | - | ✓ | PK |
| 2 | FFieldName | 选项字段名称 | varchar(50) | 50 | ✓ |  |
| 3 | FName | 选项名称 | nvarchar(50) | 50 | ✓ |  |
| 4 | FType | 选项类型 | int | - | ✓ |  |
| 5 | FTable | 选项表 | varchar(50) | 50 | ✓ |  |
| 6 | FTypeID | 类型ID | varchar(50) | 50 | ✓ |  |
| 7 | FSQL | 查询SQL | nvarchar(2000) | 2000 | ✓ |  |
| 8 | FFlag | 标识 | int | - | ✓ |  |

### 102. `T_CRM_ValueSettingEntry` — T_CRM_ValueSettingEntry(客户价值评分选项明细)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 客户价值评分选项主键 | bigint | - | ✓ | PK |
| 2 | FEntryID | 客户价值评分选项分录主键 | bigint | - | ✓ |  |
| 3 | FREGIONFROM | 从 | decimal(23,10) | 23 | ✓ |  |
| 4 | FREGIONTO | 至 | decimal(23,10) | 23 | ✓ |  |
| 5 | FCALLING | 选项 | varchar(36) | 36 | ✓ |  |
| 6 | FVALUE | 得分值 | decimal(23,10) | 23 | ✓ |  |
| 7 | FNOTE | 说明 | nvarchar(50) | 50 | ✓ |  |

### 103. `T_CRM_WORKSUMMARYITEMS` — T_CRM_WORKSUMMARYITEMS(工作统计事项)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FSRCFORMID | 事项类型 | varchar(50) | 50 | ✓ |  |
| 3 | FSql | SQL语句 | ntext | - | ✓ |  |
| 4 | FIndex | 序号 | int | - | ✓ |  |
| 5 | FSELECTED | 默认显示 | int | - |  |  |

### 104. `T_CRM_WORKSUMMARYITEMSME` — T_CRM_WORKSUMMARYITEMSME(我的工作总结)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FUserID | 用户内码 | bigint | - | ✓ |  |
| 3 | FID | 事项内码 | bigint | - | ✓ | PK |
| 4 | FSelected | 是否显示 | int | - | ✓ |  |

### 105. `T_CRM_WORKSUMMARYITEMS_L` — T_CRM_WORKSUMMARYITEMS_L(工作统计事项多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FID | 主表内码 | bigint | - | ✓ | PK |
| 3 | FLOCALEID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |

### 106. `T_CRM_WXMarketContact` — T_CRM_WXMarketContact(微信营销对象)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | Seq | 序号 | int | - | ✓ |  |
| 4 | FCONTACT | 营销对象 | int | - | ✓ |  |

### 107. `T_CRM_WeiXinMarketing` — T_CRM_WeiXinMarketing(微信营销)

- 字段 **34** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FBILLNO | 营销编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FMARKETTYPE | 营销类型 | varchar(36) | 36 |  |  |
| 10 | FSTARTTIME | 有效期开始 | datetime | - | ✓ |  |
| 11 | FENDTIME | 有效期结束 | datetime | - | ✓ |  |
| 12 | FAUTOSTART | 审核后立即执行 | char(1) | 1 |  |  |
| 13 | FAUTOEND | 到期自动结束 | char(1) | 1 |  |  |
| 14 | FMARKETCHANNEL | 营销渠道 | varchar(36) | 36 |  |  |
| 15 | FMARKETREGION | 营销范围 | varchar(20) | 20 |  |  |
| 16 | FREADCOUNT | 阅读量 | int | - |  |  |
| 17 | FTRANSMITCOUNT | 转发量 | int | - |  |  |
| 18 | FEMPATTENTIONCOUNT | 关注数(职员) | int | - |  |  |
| 19 | FNEMPATTENTIONCOUNT | 关注数(非职员) | int | - |  |  |
| 20 | FPOTENTIALCUSTCOUNT | 潜在客户数 | int | - |  |  |
| 21 | FPOTENTIALOPPCOUNT | 潜在商机数 | int | - |  |  |
| 22 | FPOTENTIALCLUECOUNT | 潜在线索数 | int | - |  |  |
| 23 | FTRANSFERDCUSTCOUNT | 转交易客户数 | int | - |  |  |
| 24 | FCLUERATE | 线索转化率 | decimal(23,10) | 23 |  |  |
| 25 | FFORCASTDEALAMOUNT | 预计成交金额 | decimal(23,10) | 23 |  |  |
| 26 | FACTDEALAMOUNT | 实际成交金额 | decimal(23,10) | 23 |  |  |
| 27 | FMATERIAL | 素材内码 | int | - |  |  |
| 28 | FISPERMANENT | 是否永久有效 | char(1) | 1 |  |  |
| 29 | FPROMOTIONDATE | 推广日期 | datetime | - |  |  |
| 30 | FWEIXINSTATUS | 单据状态 | char(1) | 1 |  |  |
| 31 | FISINTENTION | 是否跟踪意向 | char(1) | 1 |  |  |
| 32 | FSALEORGID | 营销组织 | int | - |  |  |
| 33 | FSALEDEPTID | 营销部门 | int | - |  |  |
| 34 | FBEMPID | 营销人员 | int | - |  |  |

### 108. `T_CRM_WeiXinMarketing_L` — T_CRM_WeiXinMarketing_L(微信营销多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FLocaleID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |

### 109. `T_CRM_WeiXinMaterial` — T_CRM_WeiXinMaterial(素材)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | varchar(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FCONTENT | 内容 | image | - |  |  |
| 10 | FCOVER | 封面 | image | - |  |  |
| 11 | FFROMURL | 原文链接 | nvarchar(255) | 255 |  |  |
| 12 | FAUTHOR | 作者 | nvarchar(100) | 100 |  |  |
| 13 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 14 | FMATERIALTYPE | 素材类型 | nvarchar(200) | 200 |  |  |

### 110. `T_CRM_WeiXinMaterial_L` — T_CRM_WeiXinMaterial_L(素材多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FLocaleID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 111. `T_CRM_WeixinUser` — T_CRM_WeixinUser

- 字段 **30** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FNUMBER | 单据编号 | nvarchar(255) | 255 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 4 | FOPENID | OPENID | nvarchar(50) | 50 | ✓ |  |
| 5 | FNICKNAME | 昵称 | nvarchar(50) | 50 | ✓ |  |
| 6 | FCITY | 城市 | nvarchar(50) | 50 | ✓ |  |
| 7 | FPROVINCE | 省份 | nvarchar(50) | 50 | ✓ |  |
| 8 | FCOUNTRY | 国家 | nvarchar(50) | 50 | ✓ |  |
| 9 | FLANGUAGE | 语言 | nvarchar(50) | 50 | ✓ |  |
| 10 | FREMARK | 备注 | nvarchar(50) | 50 | ✓ |  |
| 11 | FSUBSCRIBE | 是否订阅 | varchar(20) | 20 | ✓ |  |
| 12 | FSUBSCRIBETIME | 订阅时间 | datetime | - |  |  |
| 13 | FUSERNAME | 姓名 | nvarchar(50) | 50 | ✓ |  |
| 14 | FPHONE | 电话 | nvarchar(50) | 50 | ✓ |  |
| 15 | FCOMPANY | 公司 | nvarchar(50) | 50 | ✓ |  |
| 16 | FSEX | 性别 | varchar(20) | 20 | ✓ |  |
| 17 | FBINDINGTYPE | 关联类型 | varchar(20) | 20 | ✓ |  |
| 18 | FBINDINGTIME | 关联时间 | datetime | - |  |  |
| 19 | FCUSTOMERID | 客户 | int | - | ✓ |  |
| 20 | FCONTACTID | 联系人 | int | - | ✓ |  |
| 21 | FEMPID | 职员 | int | - | ✓ |  |
| 22 | FMasterId | FMasterId | int | - | ✓ |  |
| 23 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 24 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 25 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 26 | FCREATORID | 创建人 | int | - | ✓ |  |
| 27 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 28 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 29 | FMODIFYDATE | 修改时间 | datetime | - |  |  |
| 30 | FDESC | 说明 | nvarchar(255) | 255 |  |  |

### 112. `T_CRM_WeixinUser_L` — T_CRM_WeixinUser_L

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 微信用户主键 | int | - | ✓ | PK |
| 3 | FLocaleID | 语言标识 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 113. `T_CRM_XAllocationsEntry` — T_CRM_XAllocationsEntry(销售合同变更单_协作分配明细表)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主表主键 | bigint | - | ✓ | PK |
| 2 | FEntryID | 明细主键 | bigint | - | ✓ |  |
| 3 | FCOOPERATIONTYPE | 协作类型 | varchar(20) | 20 | ✓ |  |
| 4 | FEMPLOYEE | 员工 | bigint | - | ✓ |  |
| 5 | FDEPT | 部门 | bigint | - | ✓ |  |
| 6 | FREAD | 允许查看 | char(1) | 1 |  |  |
| 7 | FMODIFY | 允许修改 | char(1) | 1 | ✓ |  |
| 8 | FDELETE | 允许删除 | char(1) | 1 | ✓ |  |
| 9 | FALLOCATION | 允许分配 | char(1) | 1 | ✓ |  |
| 10 | FMERGER | 客户合并 | char(1) | 1 | ✓ |  |
| 11 | FTRADE | 转交易客户 | char(1) | 1 | ✓ |  |
| 12 | FASSIGN | 指派 | char(1) | 1 |  |  |
| 13 | FSTOP | 终止 | char(1) | 1 |  |  |
| 14 | FCRMCLOSE | 关闭 | char(1) | 1 |  |  |
| 15 | FCRMUNCLOSE | 反关闭 | char(1) | 1 |  |  |
| 16 | FSUMITMARK | 提交批阅 | char(1) | 1 |  |  |
| 17 | FWIN | 赢单 | char(1) | 1 |  |  |
| 18 | FUNWIND | 反赢单 | char(1) | 1 |  |  |
| 19 | FLOSE | 输单 | char(1) | 1 |  |  |
| 20 | FUNLOSE | 反输单 | char(1) | 1 |  |  |
| 21 | FCRMASSIGN | 派工 | char(1) | 1 |  |  |
| 22 | FCRMREPEALASSIGN | 撤销派工 | char(1) | 1 |  |  |
| 23 | FFINISH | 完成 | char(1) | 1 |  |  |
| 24 | FCRMREASSIGN | 转派 | char(1) | 1 |  |  |
| 25 | FHANDLE | 处理 | char(1) | 1 |  |  |
| 26 | FALLOCUSER | 分配人 | bigint | - | ✓ |  |
| 27 | FALLOCTIME | 分配时间 | datetime | - |  |  |

### 114. `T_CRM_XCONTRACT` — T_CRM_XCONTRACT(销售合同变更单)

- 字段 **42** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 合同内码 | bigint | - | ✓ | PK |
| 2 | FOBJECTTYPEID | 单据类型字段 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 5 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 6 | FNAME | 合同名称 | nvarchar(50) | 50 | ✓ |  |
| 7 | FDATE | 日期 | datetime | - |  |  |
| 8 | FCUSTID | 客户 | bigint | - | ✓ |  |
| 9 | FCONTACTID | 联系人名称 | bigint | - | ✓ |  |
| 10 | FSALEORGID | 销售组织 | int | - | ✓ |  |
| 11 | FSALEDEPTID | 销售部门 | bigint | - | ✓ |  |
| 12 | FSALEGROUPID | 销售组 | bigint | - | ✓ |  |
| 13 | FSALERID | 销售员 | bigint | - | ✓ |  |
| 14 | FVALISTARTDATE | 有效起始日期 | datetime | - |  |  |
| 15 | FVALIENDDATE | 有效截止日期 | datetime | - |  |  |
| 16 | FCONTRVALIDITY | 合同有效期(天) | decimal(23,10) | 23 | ✓ |  |
| 17 | FCREATORID | 创建人 | int | - | ✓ |  |
| 18 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 19 | FMODIFIERID | 最后修改人 | int | - | ✓ |  |
| 20 | FMODIFYDATE | 最后修改日期 | datetime | - |  |  |
| 21 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 22 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 23 | FCLOSESTATUS | 关闭状态 | char(1) | 1 | ✓ |  |
| 24 | FCLOSERID | 关闭人 | int | - | ✓ |  |
| 25 | FCLOSEDATE | 关闭日期 | datetime | - |  |  |
| 26 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 27 | FCANCELLERID | 作废人 | int | - | ✓ |  |
| 28 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 29 | FVERSIONNO | 版本号 | nvarchar(30) | 30 | ✓ |  |
| 30 | FCHANGERID | 变更人 | int | - | ✓ |  |
| 31 | FCHANGEDATE | 变更日期 | datetime | - |  |  |
| 32 | FCHANGEREASON | 变更原因 | nvarchar(255) | 255 | ✓ |  |
| 33 | FHAVEENTRY | 录入明细 | char(1) | 1 |  |  |
| 34 | FOPPID | 商机内码 | bigint | - |  |  |
| 35 | FCREDITCHECKRESULT | 信用检查结果 | char(1) | 1 |  |  |
| 36 | FBILLTYPEIDX | 变更单据类型 | varchar(36) | 36 | ✓ |  |
| 37 | FPKIDX | 原始主键PKIDX | int | - | ✓ |  |
| 38 | FBDCUSTID | 基础客户 | bigint | - |  |  |
| 39 | FISACTIVE | 生效状态 | char(1) | 1 | ✓ |  |
| 40 | FACTIVERID | 生效人 | int | - | ✓ |  |
| 41 | FACTIVEDATE | 生效日期 | datetime | - |  |  |
| 42 | FCHANGESTATUS | 变更状态 | char(1) | 1 | ✓ |  |

### 115. `T_CRM_XCONTRACTCLAUSE` — T_CRM_XCONTRACTCLAUSE(销售合同变更单_合同条款)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 合同内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FSeq | 行号 | int | - | ✓ |  |
| 4 | FCLAUSEID | 条款编码 | int | - | ✓ |  |
| 5 | FCLAUSEDESC | 描述 | nvarchar(255) | 255 | ✓ |  |
| 6 | FPKIDX | 原始主键PKIDX | int | - | ✓ |  |

### 116. `T_CRM_XCONTRACTENTRY` — T_CRM_XCONTRACTENTRY(销售合同变更单_合同明细)

- 字段 **25** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 合同内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FSeq | 行号 | int | - | ✓ |  |
| 4 | FMAPID | 客户物料编码 | varchar(36) | 36 | ✓ |  |
| 5 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 6 | FBOMID | BOM版本 | int | - | ✓ |  |
| 7 | FAUXPROPID | 辅助属性 | bigint | - | ✓ |  |
| 8 | FUNITID | 单位 | int | - | ✓ |  |
| 9 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FDELIVERYDATE | 要货日期 | datetime | - |  |  |
| 11 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 12 | FBASEUNITQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FISFREE | 免费 | char(1) | 1 | ✓ |  |
| 14 | FCHANGEFLAG | 变更标志 | varchar(20) | 20 | ✓ |  |
| 15 | FNOTE | 备注 | nvarchar(50) | 50 | ✓ |  |
| 16 | FSTOCKUNITID | 库存单位 | int | - |  |  |
| 17 | FSTOCKQTY | 库存数量 | decimal(23,10) | 23 |  |  |
| 18 | FSTOCKBASEQTY | 库存基本数量 | decimal(23,10) | 23 |  |  |
| 19 | FSYSPRICE | 系统定价 | decimal(23,10) | 23 | ✓ |  |
| 20 | FTAXNETPRICE | 含税净价 | decimal(23,10) | 23 | ✓ |  |
| 21 | FROWTYPE | 产品类型 | varchar(20) | 20 | ✓ |  |
| 22 | FROWID | 行ID | varchar(36) | 36 | ✓ |  |
| 23 | FPARENTROWID | 父项行ID | varchar(36) | 36 | ✓ |  |
| 24 | FPARENTMATID | 父项物料 | int | - | ✓ |  |
| 25 | FPKIDX | 原始主键PKIDX | int | - | ✓ |  |

### 117. `T_CRM_XCONTRACTENTRY_F` — T_CRM_XCONTRACTENTRY_F(销售合同变更单_拆分表_财务信息)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 合同内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 4 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 5 | FTAXRATE | 税率% | decimal(23,10) | 23 | ✓ |  |
| 6 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FALLAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 9 | FDISCOUNTRATE | 折扣率% | decimal(23,10) | 23 | ✓ |  |
| 10 | FDISCOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FLIMITDOWNPRICE | 最低限价 | decimal(23,10) | 23 | ✓ |  |
| 12 | FPRICECOEFFICIENT | 价格系数 | decimal(23,10) | 23 | ✓ |  |
| 13 | FTAXAMOUNT_LC | 税额（本位币） | decimal(23,10) | 23 | ✓ |  |
| 14 | FAMOUNT_LC | 金额（本位币） | decimal(23,10) | 23 | ✓ |  |
| 15 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 16 | FALLAMOUNT_LC | 价税合计（本位币） | decimal(23,10) | 23 | ✓ |  |
| 17 | FPRICEUNITID | 计价单位 | int | - |  |  |
| 18 | FPRICEUNITQTY | 计价数量 | decimal(23,10) | 23 |  |  |
| 19 | FPRICEBASEQTY | 计价基本数量 | decimal(23,10) | 23 |  |  |
| 20 | FSYSPRICE | 系统定价 | decimal(23,10) | 23 | ✓ |  |
| 21 | FTAXNETPRICE | 净价 | decimal(23,10) | 23 | ✓ |  |

### 118. `T_CRM_XCONTRACTENTRY_LK` — T_CRM_XCONTRACTENTRY_LK(销售合同变更单_合同明细关联表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 合同明细内码 | bigint | - | ✓ |  |
| 2 | FLinkId | 主键 | bigint | - | ✓ |  |
| 3 | FFlowId | FFlowId | varchar(36) | 36 | ✓ |  |
| 4 | FFlowLineId | FFlowLineId | int | - | ✓ |  |
| 5 | FRuleId | 转换规则 | varchar(36) | 36 | ✓ |  |
| 6 | FSTableId | 源表ID | int | - | ✓ |  |
| 7 | FSTableName | 源表名称 | varchar(30) | 30 | ✓ |  |
| 8 | FSBillId | 源单内码 | varchar(36) | 36 | ✓ |  |
| 9 | FSId | 源单分录 | varchar(36) | 36 | ✓ |  |

### 119. `T_CRM_XCONTRACTENTRY_R` — T_CRM_XCONTRACTENTRY_R(销售合同变更单_合同明细_关联关系)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 合同内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FSRCTYPE | 源单类型 | varchar(36) | 36 | ✓ |  |
| 4 | FSRCBILLNO | 源单编号 | nvarchar(50) | 50 | ✓ |  |
| 5 | FBASESALJOINQTY | 关联订单数量（基本单位） | decimal(23,10) | 23 | ✓ |  |
| 6 | FBASEARJOINQTY | 关联应收数量（基本单位） | decimal(23,10) | 23 |  |  |
| 7 | FARJOINAMOUNT | 关联应收金额(本位币) | decimal(23,10) | 23 |  |  |
| 8 | FSTOCKBASESOJOINQTY | 关联订单数量（库存基本） | decimal(23,10) | 23 |  |  |
| 9 | FSTOCKBASEARJOINQTY | 关联应收数量（库存基本） | decimal(23,10) | 23 |  |  |

### 120. `T_CRM_XCONTRACTFIN` — T_CRM_XCONTRACTFIN(销售合同变更单_财务信息)

- 字段 **25** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 合同内码 | bigint | - | ✓ | PK |
| 2 | FEntryId | 主键 | int | - | ✓ |  |
| 3 | FSETTLECURRID | 结算币别 | int | - | ✓ |  |
| 4 | FRECCONDITIONID | 收款条件 | int | - | ✓ |  |
| 5 | FSETTLEMODEID | 结算方式 | int | - | ✓ |  |
| 6 | FPRICELISTID | 价目表 | int | - | ✓ |  |
| 7 | FDISCOUNTLISTID | 折扣表 | int | - | ✓ |  |
| 8 | FLOCALCURRID | 本位币 | int | - | ✓ |  |
| 9 | FEXCHANGETYPEID | 汇率类型 | int | - | ✓ |  |
| 10 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 11 | FISPRICEEXCLUDETAX | 价外税 | char(1) | 1 | ✓ |  |
| 12 | FISINCLUDEDTAX | 是否含税 | char(1) | 1 | ✓ |  |
| 13 | FBILLAMOUNT | 总金额 | decimal(23,10) | 23 |  |  |
| 14 | FBILLAMOUNT_LC | 总金额（本位币） | decimal(23,10) | 23 |  |  |
| 15 | FBILLTAXAMOUNT | 税额 | decimal(23,10) | 23 |  |  |
| 16 | FBILLTAXAMOUNT_LC | 税额(本位币) | decimal(23,10) | 23 | ✓ |  |
| 17 | FBILLALLAMOUNT | 价税合计 | decimal(23,10) | 23 |  |  |
| 18 | FBILLALLAMOUNT_LC | 价税合计(本位币) | decimal(23,10) | 23 |  |  |
| 19 | FCONTRACTAMOUNT | 合同金额 | decimal(23,10) | 23 |  |  |
| 20 | FCONTRACTAMOUNT_LC | 合同金额(本位币) | decimal(23,10) | 23 |  |  |
| 21 | FMarginLevel | 保证金比例（%） | decimal(5,2) | 5 |  |  |
| 22 | FMargin | 保证金 | decimal(23,10) | 23 |  |  |
| 23 | FAssociateMargin | 关联保证金 | decimal(23,10) | 23 |  |  |
| 24 | FASSREFUNDMARGIN | 关联退款保证金 | decimal(23,10) | 23 |  |  |
| 25 | FPKIDX | 原始主键PKIDX | int | - | ✓ |  |

### 121. `T_CRM_XCONTRACTPLAN` — T_CRM_XCONTRACTPLAN(销售合同变更单_收款计划)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 合同内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FNEEDRECADVANCE | 是否预收 | char(1) | 1 | ✓ |  |
| 5 | FRECADVANCERATE | 应收比例(%) | decimal(23,10) | 23 | ✓ |  |
| 6 | FRECADVANCEAMOUNT | 应收金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FRECJOINAMOUNT | 关联收款金额(本位币) | decimal(23,10) | 23 |  |  |
| 8 | FMUSTDATE | 到期日 | datetime | - |  |  |
| 9 | FCONTROLSEND | 控制环节 | varchar(20) | 20 | ✓ |  |
| 10 | FPLANMATERIALID | 物料编码 | int | - | ✓ |  |
| 11 | FMATERIALSEQ | 物料行号 | int | - | ✓ |  |
| 12 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 13 | FPKIDX | 原始主键PKIDX | int | - | ✓ |  |

### 122. `T_Crm_ProductRepair` — T_Crm_ProductRepair(产品档案维修记录)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 产品档案内码 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录内码 | bigint | - | ✓ |  |
| 3 | FHANDLEID | 维修人 | bigint | - | ✓ |  |
| 4 | FRESULT | 处理结果 | nvarchar(500) | 500 | ✓ |  |
| 5 | FCONTACTID | 联系人 | bigint | - | ✓ |  |
| 6 | FHANDLEDATE | 维修时间 | datetime | - |  |  |
| 7 | FNEXTDATE | 预计下次维修时间 | datetime | - |  |  |
| 8 | FREMARKS | 备注 | nvarchar(200) | 200 | ✓ |  |
| 9 | FCUSTOMERID | 客户 | bigint | - | ✓ |  |
| 10 | FDEPTID | 维修部门 | bigint | - |  |  |
| 11 | FREPAIRORDERID | 维修工单主键 | bigint | - |  |  |
| 12 | FREPAIRORDERENTRYID | 维修工单分录主键 | bigint | - |  |  |

### 123. `t_CRM_OPPPhaseEval` — T_CRM_OPPPHASEEVAL(商业机会评估结果)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 商机内码 | bigint | - | ✓ | PK |
| 2 | FBILLSTATUS | 评估状态 | char(1) | 1 | ✓ |  |
| 3 | FOPPPHASEENTRYID | 商机阶段表体ID | bigint | - | ✓ |  |
| 4 | FNEXTPHASEENTRYID | 商机下一阶段表体ID | bigint | - |  |  |
| 5 | FOPPID | 商机ID | bigint | - | ✓ |  |
| 6 | FOPPPHASEID | 商机阶段ID | bigint | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |

### 124. `t_CRM_OPPPhaseEvalEntry` — t_CRM_OPPPhaseEvalEntry(商业机会评估人表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FEVALERID | 评估人 | bigint | - | ✓ |  |
| 4 | FEVALRESULT | 评估结果 | varchar(20) | 20 | ✓ |  |
| 5 | FEVALNOTE | 评估意见 | nvarchar(255) | 255 |  |  |
| 6 | FEVALTIME | 评估时间 | datetime | - |  |  |

## 三、本模块外键清单

| 约束名 | 父表 | 父列 | 子表 | 子列 |
|---|---|---|---|---|
| FK_T_CRM_WO_REFERENCE_T_CRM_WO | `T_CRM_Workplan` | FID | `T_CRM_WorkplanMarkUser` | FID |
| FK_T_CRM_WO_REFERENCE_T_CRM_WO | `T_CRM_Workplan` | FID | `T_CRM_WorkplanMark` | FID |
| FK_T_CRM_SE_REFERENCE_T_CRM_SE | `T_CRM_Segmentation` | FID | `T_CRM_Segmentation_L` | FID |
| FK_T_CRM_CU_REFERENCE_T_CRM_CU | `T_CRM_CustMerge` | FID | `T_CRM_CustMerge_L` | ? |
| FK_T_CRM_SE_REFERENCE_T_CRM_SE | `T_CRM_Segmentation` | FID | `T_CRM_SegmentationEntity` | FID |
| CONTRACT_CONTRACTCLAUSE | `T_CRM_CONTRACT` | FID | `T_CRM_CONTRACTCLAUSE` | FID |
| CONTRACT_CONTRACTPLAN | `T_CRM_CONTRACT` | FID | `T_CRM_CONTRACTPLAN` | FID |
| CONTRACT_CONTRACTFIN | `T_CRM_CONTRACT` | FID | `T_CRM_CONTRACTFIN` | FID |
| CONTRACT_CONTRACTENTRY_R | `T_CRM_CONTRACT` | FID | `T_CRM_CONTRACTENTRY_R` | FID |
| CONTRACT_CONTRACTENTRY_F | `T_CRM_CONTRACT` | FID | `T_CRM_CONTRACTENTRY_F` | FID |
| CONTRACT_CONTRACTENTRY | `T_CRM_CONTRACT` | FID | `T_CRM_CONTRACTENTRY` | FID |
| FK_T_CRM_AC_REFERENCE_T_CRM_AC | `T_CRM_Activity` | FID | `T_CRM_ActivityHandle` | FID |
| FK_T_CRM_AC_REFERENCE_T_CRM_AC | `T_CRM_Activity` | FID | `T_CRM_ActivityLog` | FID |
| Reference_20 | `T_CRM_Activity` | FID | `T_CRM_ActivityExecutor` | FID |
| FK_T_CRM_RE_REFERENCE_T_CRM_CO | `T_CRM_Contact` | FEntryId | `T_CRM_Relater` | ? |
| FK_T_CRM_CL_REFERENCE_T_CRM_CL | `T_CRM_Clue` | FID | `T_CRM_Clue_Contact` | FID |
| FK_T_CRM_CL_REFERENCE_T_CRM_CL | `T_CRM_Clue` | FID | `T_CRM_Clue_Cust` | FID |
