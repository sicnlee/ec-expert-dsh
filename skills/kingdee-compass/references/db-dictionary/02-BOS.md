# 分类 02：BOS

> 表数 **966** ｜ 字段总数 **6876** ｜ 本模块外键 **298** ｜ 索引：`00-总览与索引.md`
> 定位：平台服务域：元数据/工作流/权限/组织结构/系统骨架

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `t_wf_template` | t_wf_template(流程模板) | 20 | 12 | 11 | 1 |
| 2 | `T_BAS_DETECTIONTASK` | T_BAS_DETECTIONTASK(检测执行任务) | 3 | 9 | 8 | 1 |
| 3 | `T_META_OBJECTTYPE` | t_meta_objecttype(业务对象) | 17 | 7 | 7 | 0 |
| 4 | `T_WF_ASSIGN` | T_WF_ASSIGN(待办任务) | 12 | 6 | 6 | 1 |
| 5 | `T_KDS_AutoCreateSchemeEntry` | T_KDS_AutoCreateSchemeEntry(报表自动生成方案分录) | 12 | 6 | 5 | 1 |
| 6 | `T_SEC_ROLE` | T_SEC_ROLE(角色) | 12 | 5 | 5 | 1 |
| 7 | `T_BD_FLEXITEMGROUP` | T_BD_FLEXITEMGROUP(维度组主表) | 16 | 2 | 5 | 0 |
| 8 | `T_WF_RECEIVER` | T_WF_RECEIVER(待办任务接收人) | 11 | 5 | 4 | 1 |
| 9 | `t_org_organizations` | t_org_organizations(组织机构) | 29 | 5 | 4 | 1 |
| 10 | `T_BAS_BILLCODERULE` | T_BAS_BILLCODERULE(编码规则) | 21 | 4 | 4 | 0 |
| 11 | `T_BAS_WARNAPPSETTING` | T_BAS_WARNAPPSETTING(轻应汇总消息设置表) | 4 | 4 | 4 | 0 |
| 12 | `T_BAS_WARNLIGHTAPPSUMMARY` | T_BAS_WARNLIGHTAPPSUMMARY(预警轻应用汇总执行结果主表) | 7 | 4 | 4 | 0 |
| 13 | `T_META_BASEDATATYPE` | t_meta_basedatatype(基础资料类型) | 13 | 1 | 4 | 0 |
| 14 | `T_META_NEEDTYPEBILL` | t_meta_needtypebill(需要单据类型的单据列表) | 9 | 1 | 4 | 0 |
| 15 | `T_BAS_WARNCYCLE` | T_BAS_WARNCYCLE(预警周期) | 8 | 3 | 3 | 1 |
| 16 | `T_SEC_USER` | T_SEC_USER(用户) | 46 | 4 | 3 | 1 |
| 17 | `T_WF_APPROVALITEM` | T_WF_APPROVALITEM(待办任务处理明细) | 16 | 4 | 3 | 1 |
| 18 | `T_BAS_MOBILEFORMCONFIG` | T_BAS_MOBILEFORMCONFIG(移动平台单据启用设置) | 27 | 3 | 3 | 0 |
| 19 | `T_KDS_RptDataRule` | T_KDS_RptDataRule(报表数据权限规则) | 7 | 3 | 3 | 0 |
| 20 | `T_MDL_DOMAINMODETYPE` | t_mdl_domainmodetype(领域模型类型) | 10 | 3 | 3 | 0 |
| 21 | `T_META_FORMENUM` | t_meta_formenum(枚举类型) | 2 | 2 | 3 | 0 |
| 22 | `T_SEC_PERMISSIONOBJECT` | T_SEC_PERMISSIONOBJECT(功能权限对象) | 5 | 3 | 3 | 0 |
| 23 | `T_WF_ASSIGNHIS` | T_WF_ASSIGNHIS(待办任务_历史) | 12 | 3 | 3 | 0 |
| 24 | `T_WF_CALENDAR` | T_WF_CALENDAR（工作流日历） | 13 | 3 | 3 | 0 |
| 25 | `T_MDL_ELEMENTPROPERTY` | t_mdl_elementproperty(元素属性) | 16 | 4 | 2 | 3 |
| 26 | `T_ASC_DistRuleCondition` | T_ASC_DistRuleCondition(共享任务分配规则_条件) | 7 | 3 | 2 | 1 |
| 27 | `T_BAS_BILLTYPE` | T_BAS_BILLTYPE(单据类型表) | 23 | 3 | 2 | 1 |
| 28 | `T_BF_DEFVERSION` | t_bf_defversion(业务流程定义版本) | 23 | 3 | 2 | 1 |
| 29 | `T_META_CONSOLEDETAIL` | t_meta_consoledetail(明细功能菜单表) | 18 | 3 | 2 | 1 |
| 30 | `T_META_CONSOLESUBFUNC` | t_meta_consolesubfunc(模块菜单) | 5 | 3 | 2 | 1 |
| 31 | `T_META_SUBSYSTEM` | t_meta_subsystem(子系统) | 10 | 3 | 2 | 1 |
| 32 | `T_ORG_AFFILIATION` | t_org_affiliation(组织隶属关系) | 17 | 3 | 2 | 1 |
| 33 | `T_SEC_PERMISSIONITEM` | T_SEC_PERMISSIONITEM(功能权限项) | 7 | 3 | 2 | 1 |
| 34 | `T_WF_ACTINST` | T_WF_ACTINST(节点实例) | 10 | 3 | 2 | 1 |
| 35 | `T_WF_ACTINSTHIS` | T_WF_ACTINSTHIS(节点实例_历史) | 10 | 3 | 2 | 1 |
| 36 | `T_WF_APPROVALASSIGN` | T_WF_APPROVALASSIGN(审批任务) | 42 | 3 | 2 | 1 |
| 37 | `T_WF_APPROVALASSIGNHIS` | T_WF_APPROVALASSIGNHIS(审批任务_历史) | 42 | 3 | 2 | 1 |
| 38 | `T_WF_DEFVERSION` | T_WF_DEFVERSION(工作流定义版本) | 9 | 3 | 2 | 1 |
| 39 | `T_WF_TESTACTINST` | T_WF_TESTACTINST(测试流程节点实例) | 10 | 3 | 2 | 1 |
| 40 | `t_wf_prclaunchconfig` | t_wf_prclaunchconfig(流程模板配置明细) | 9 | 3 | 2 | 1 |
| 41 | `T_ASC_Assign` | T_ASC_Assign(共享任务池) | 20 | 2 | 2 | 0 |
| 42 | `T_ASC_AssignHis` | T_ASC_AssignHis(共享任务池_历史) | 20 | 2 | 2 | 0 |
| 43 | `T_ASC_BusEntrust` | T_ASC_BusEntrust（业务委托） | 10 | 2 | 2 | 0 |
| 44 | `T_ASC_DistPolicy` | T_ASC_DistPolicy(共享任务分配策略) | 19 | 2 | 2 | 0 |
| 45 | `T_ASC_DistRule` | T_ASC_DistRule(共享任务分配规则) | 14 | 2 | 2 | 0 |
| 46 | `T_ASC_ScanPoint` | T_ASC_ScanPoint（扫描点） | 9 | 2 | 2 | 0 |
| 47 | `T_BAS_BILLGLOBALPARAMETER` | T_BAS_BILLGLOBALPARAMETER(单据参数) | 29 | 2 | 2 | 0 |
| 48 | `T_BAS_DETECTIONITM` | T_BAS_DETECTIONITM(检测项目) | 3 | 2 | 2 | 0 |
| 49 | `T_BAS_FLEXVALUES` | T_BAS_FLEXVALUES（值集资料） | 18 | 2 | 2 | 0 |
| 50 | `T_BAS_FLEXVALUESET` | T_BAS_FLEXVALUESET(值集) | 20 | 2 | 2 | 0 |
| 51 | `T_BAS_INFORECIPIENT` | T_BAS_INFORECIPIENT(资讯接收范围定义表) | 6 | 2 | 2 | 0 |
| 52 | `T_BAS_MAILSERVER` | T_BAS_MAILSERVER(邮件服务器) | 6 | 2 | 2 | 0 |
| 53 | `T_BAS_MOBILECONSOLE` | t_bas_mobileconsole(移动功能菜单表) | 9 | 2 | 2 | 0 |
| 54 | `T_BAS_PERFORMANCEPROGRAM` | T_BAS_PERFORMANCEPROGRAM(性能检测方案) | 2 | 2 | 2 | 0 |
| 55 | `T_BAS_SCHEDULETYPE` | t_BAS_scheduletype(执行计划类型) | 4 | 2 | 2 | 0 |
| 56 | `T_BAS_WXOFFICIALACC` | T_BAS_WXOFFICIALACC(微信公众号) | 6 | 2 | 2 | 0 |
| 57 | `T_BF_PROCDEF` | t_bf_procdef(业务流程定义) | 23 | 2 | 2 | 0 |
| 58 | `T_BF_PUBLISH` | t_BF_Publish(业务流程配置主表) | 12 | 2 | 2 | 0 |
| 59 | `T_BF_WRITEBACKRULE` | t_bf_writebackrule(反写规则) | 22 | 2 | 2 | 0 |
| 60 | `T_KDS_AutoCreateScheme` | T_KDS_AutoCreateScheme(报表自动生成方案) | 29 | 2 | 2 | 0 |
| 61 | `T_MDL_ELEMENTGROUP` | t_mdl_elementgroup(元素分组) | 2 | 2 | 2 | 0 |
| 62 | `T_MDL_ELEMENTPROPERTYGROUP` | t_mdl_elementpropertygroup(元素属性分组) | 3 | 1 | 2 | 0 |
| 63 | `T_MDL_ELEMENTTYPE` | t_mdl_elementtype(元素类型) | 8 | 2 | 2 | 0 |
| 64 | `T_MDL_IMAGECATEGORY` | t_mdl_imagecategory(图片资源目录) | 2 | 2 | 2 | 0 |
| 65 | `T_META_TOPCLASS` | t_meta_topclass(子系统分组) | 4 | 2 | 2 | 0 |
| 66 | `T_MOB_TmpType` | T_MOB_TmpType(移动向导模板分组) | 8 | 2 | 2 | 0 |
| 67 | `T_ORG_ACCOUNTSYSTEM` | t_org_accountsystem(会计核算体系) | 19 | 2 | 2 | 0 |
| 68 | `T_ORG_BRTYPE` | t_org_brtype(组织业务类型) | 11 | 2 | 2 | 0 |
| 69 | `T_ORG_ORGBODYFORM` | t_org_orgbodyform(组织形态) | 13 | 2 | 2 | 0 |
| 70 | `T_SEC_TIMELIMITRULE` | T_SEC_TIMELIMITRULE(用户时效规则) | 7 | 2 | 2 | 0 |
| 71 | `T_SEC_USERGROUP` | T_SEC_USERGROUP(用户分组) | 7 | 2 | 2 | 0 |
| 72 | `T_WF_PROCDEF` | T_WF_PROCDEF(工作流定义) | 18 | 2 | 2 | 0 |
| 73 | `t_mdl_formbusiness` | t_mdl_formbusiness(可选表单服务) | 10 | 2 | 2 | 0 |
| 74 | `t_wf_ServiceGroup` | t_wf_ServiceGroup(工作流服务分组） | 2 | 2 | 2 | 0 |
| 75 | `t_wf_templatetype` | t_wf_templatetype(模板分类) | 7 | 2 | 2 | 0 |
| 76 | `T_MDL_DOMAINMODELELEMENTMAP` | t_mdl_domainmodelelementmap(领域模型-元素关系映射) | 5 | 4 | 1 | 3 |
| 77 | `T_BD_AUXPTYVALUEENTITY` | T_BD_AUXPTYVALUEENTITY(辅助属性值表体) | 9 | 3 | 1 | 2 |
| 78 | `T_BD_FLEXAUXPROPERTY` | T_BD_FLEXAUXPROPERTY(辅助属性) | 28 | 3 | 1 | 2 |
| 79 | `T_META_FORMENUMITEM` | t_meta_formenumitem(枚举项) | 5 | 2 | 1 | 2 |
| 80 | `T_WF_AddsignAssign` | T_WF_AddsignAssign(加签任务) | 13 | 3 | 1 | 2 |
| 81 | `T_BAS_BILLTYPEFLDCTL` | T_BAS_BILLTYPEFLDCTL(单据类型字段控制单据体) | 13 | 2 | 1 | 1 |
| 82 | `T_BAS_FLEXCOMBINATION` | T_BAS_FLEXCOMBINATION(弹性域组合) | 3 | 2 | 1 | 1 |
| 83 | `T_BAS_FLEXVALUESENTRY` | T_BAS_FLEXVALUESENTRY（值集资料值列表） | 6 | 2 | 1 | 1 |
| 84 | `T_BAS_MAILVIRTUALACCOUNT` | T_BAS_MAILVIRTUALACCOUNT(邮件虚拟帐户) | 6 | 2 | 1 | 1 |
| 85 | `T_BAS_MOBILECONFIGEXTOP` | T_BAS_MOBILECONFIGEXTOP(移动平台单据启用设置扩展操作) | 4 | 2 | 1 | 1 |
| 86 | `T_BAS_MOBILECONFIGMULTENTRY` | T_BAS_MOBILECONFIGMULTENTRY(移动平台单据启用设置多单据体) | 4 | 2 | 1 | 1 |
| 87 | `T_BAS_WARNCYCLEDAILYENTRY` | T_BAS_WARNCYCLEDAILYENTRY(预警周期以天为单位分录) | 7 | 1 | 1 | 1 |
| 88 | `T_BAS_WXOFFICIALAGENT` | T_BAS_WXOFFICIALAGENT(微信企业号应用) | 7 | 2 | 1 | 1 |
| 89 | `T_BD_AUXPTYVALCOMENTRY` | T_BD_AUXPTYVALCOMENTRY(辅助属性值组合表体) | 5 | 2 | 1 | 1 |
| 90 | `T_BD_AUXPTYVALUE` | T_BD_AUXPTYVALUE(辅助属性值) | 16 | 2 | 1 | 1 |
| 91 | `T_BF_INSTANCEENTRY` | T_BF_InstanceEntry (流程路线表) | 9 | 2 | 1 | 1 |
| 92 | `T_BF_INSTANCEENTRYHIS` | T_BF_InstanceEntryHis (流程路线历史表) | 12 | 2 | 1 | 1 |
| 93 | `T_MDL_DOMAINMODELSUB` | t_mdl_domainmodelsub(子领域) | 9 | 2 | 1 | 1 |
| 94 | `T_MDL_FORMBUSINESSPARAMS` | t_mdl_formbusinessparams(可选表单服务的参数) | 6 | 2 | 1 | 1 |
| 95 | `T_MDL_IMAGERESOURCE` | t_mdl_imageresource(图片资源) | 4 | 2 | 1 | 1 |
| 96 | `T_META_OBJECTTYPEVIEW` | t_meta_objecttypeview(业务对象视图) | 14 | 2 | 1 | 1 |
| 97 | `T_MOB_TmpList` | T_MOB_TmpList(移动向导模板) | 12 | 2 | 1 | 1 |
| 98 | `T_ORG_ACCTSYSENTRY` | T_ORG_ACCTSYSENTRY(会计核算体系之会计主体) | 16 | 2 | 1 | 1 |
| 99 | `T_ORG_BDCTRLPOLICY` | t_org_bdctrlpolicy(基础资料控制策略) | 9 | 2 | 1 | 1 |
| 100 | `T_ORG_BDCTRLTORGENTRY` | t_org_bdctrltorgentry(基础资料控制策略之目的组织) | 4 | 2 | 1 | 1 |
| 101 | `T_ORG_BIZRELATION` | t_org_bizrelation(组织业务关系) | 13 | 2 | 1 | 1 |
| 102 | `T_SEC_FIELDPERMISSION` | T_SEC_FIELDPERMISSION(字段授权信息) | 10 | 1 | 1 | 1 |
| 103 | `T_SEC_USERORG` | T_SEC_USERORG(用户组织关系) | 3 | 2 | 1 | 1 |
| 104 | `T_WF_APPROVALITEMHIS` | T_WF_APPROVALITEMHIS(待办任务处理明细_历史) | 16 | 2 | 1 | 1 |
| 105 | `T_WF_AddsignDef` | T_WF_AddsignDef(加签定义) | 5 | 1 | 1 | 1 |
| 106 | `T_WF_PASSROUND` | T_WF_PASSROUND （任务传阅） | 4 | 2 | 1 | 1 |
| 107 | `T_WF_PASSROUNDENTRY` | T_WF_PASSROUNDENTRY（传阅路线） | 6 | 2 | 1 | 1 |
| 108 | `T_WF_PROCINST` | T_WF_PROCINST(工作流实例) | 22 | 2 | 1 | 1 |
| 109 | `T_WF_RECEIVERHIS` | T_WF_RECEIVERHIS(待办任务接收人_历史) | 11 | 2 | 1 | 1 |
| 110 | `T_WF_TESTPROCINST` | T_WF_TESTPROCINST(工作流测试实例) | 22 | 2 | 1 | 1 |
| 111 | `t_WF_BusinessService` | t_WF_BusinessService(工作流服务） | 5 | 2 | 1 | 1 |
| 112 | `t_WF_PrcCustomizedConfig` | t_WF_PrcCustomizedConfig(流程版本定制化配置) | 8 | 2 | 1 | 1 |
| 113 | `T_ASC_ProcInst` | T_ASC_ProcInst(影像流程实例) | 7 | 1 | 1 | 0 |
| 114 | `T_BAS_ATTACHMENT` | T_BAS_ATTACHMENT(附件表) | 23 | 1 | 1 | 0 |
| 115 | `T_BAS_CLOUDAPPITEM` | T_BAS_CLOUDAPPITEM | 6 | 1 | 1 | 0 |
| 116 | `T_BAS_DATASQLCONFIG` | T_BAS_DATASQLCONFIG(初始化数据配置) | 5 | 1 | 1 | 0 |
| 117 | `T_BAS_FLEX` | T_BAS_FLEX(弹性域) | 19 | 1 | 1 | 0 |
| 118 | `T_BAS_FUNCTION` | T_BAS_FUNCTION(常用功能) | 8 | 1 | 1 | 0 |
| 119 | `T_BAS_FUNCTIONGROUP` | T_BAS_FUNCTIONGROUP(常用功能分组) | 3 | 1 | 1 | 0 |
| 120 | `T_BAS_ITEM` | T_BAS_ITEM(多类别基础资料主表) | 12 | 1 | 1 | 0 |
| 121 | `T_BAS_MOBILECONFIGENTRY` | T_BAS_MOBILECONFIGENTRY(移动平台单据启用设置明细表体) | 14 | 1 | 1 | 0 |
| 122 | `T_BAS_NETWORKCTRLOBJECT` | T_BAS_NETWORKCTRLOBJECT(网络控制对象表) | 7 | 1 | 1 | 0 |
| 123 | `T_BAS_NETWORKCTRLTYPE` | T_BAS_NETWORKCTRLTYPE(网控类型表) | 2 | 1 | 1 | 0 |
| 124 | `T_BAS_TAXDETAILTEMPLATE` | T_BAS_TAXDETAILTEMPLATE(税组合模版) | 7 | 1 | 1 | 0 |
| 125 | `T_BD_AUXPTYVALCOM` | T_BD_AUXPTYVALCOM(辅助属性值组合) | 14 | 1 | 1 | 0 |
| 126 | `T_BD_FLEXAUXPROPERTYENTITY` | T_BD_FLEXAUXPROPERTYENTITY(辅助属性表体) | 4 | 1 | 1 | 0 |
| 127 | `T_BD_FLEXAUXPROPERTY_L` | T_BD_FLEXAUXPROPERTY_L(辅助属性多语言) | 5 | 1 | 1 | 0 |
| 128 | `T_BF_INSTANCE` | T_BF_Instance (流程实例表) | 9 | 1 | 1 | 0 |
| 129 | `T_BF_INSTANCEHIS` | T_BF_InstanceHis (实例历史表) | 10 | 1 | 1 | 0 |
| 130 | `T_BOS_CHARTSCHEME` | T_BOS_CHARTSCHEME | 5 | 1 | 1 | 0 |
| 131 | `T_KDS_RptDimensionData` | T_KDS_RptDimensionData(报表维度信息) | 2 | 1 | 1 | 0 |
| 132 | `T_MDL_DBTYPE` | t_mdl_dbtype(值类型描述) | 4 | 1 | 1 | 0 |
| 133 | `T_MDL_FILTERCONDITION` | t_mdl_filtercondition(过滤比较符号集) | 11 | 1 | 1 | 0 |
| 134 | `T_MDL_FORMFUNCTION` | t_mdl_formfunction(可选表单函数) | 6 | 1 | 1 | 0 |
| 135 | `T_MDL_FORMOPERATIONTYPE` | t_mdl_formoperationtype(可选表单操作) | 15 | 1 | 1 | 0 |
| 136 | `T_MDL_FORMVALIDATIONTYPE` | t_mdl_formvalidationtype(单据校验规则类型) | 5 | 1 | 1 | 0 |
| 137 | `T_MDL_FUNCINTERFACE` | t_mdl_funcinterface(可选表单功能特性) | 4 | 1 | 1 | 0 |
| 138 | `T_META_BASEDATAFLEXTYPE` | T_META_BASEDATAFLEXTYPE(基础资料类型(用于弹性域)) | 11 | 1 | 1 | 0 |
| 139 | `T_META_CONVERTRULE` | t_meta_convertrule(单据转换规则) | 22 | 1 | 1 | 0 |
| 140 | `T_META_FUNCDETAIL` | t_meta_funcdetail(菜单调用参数) | 5 | 1 | 1 | 0 |
| 141 | `T_META_TRACKERBILLTABLE` | t_meta_trackerbilltable(单据状态追踪数据库表) | 4 | 1 | 1 | 0 |
| 142 | `T_MOB_CHARTDATA_TEST` | T_MOB_CHARTDATA_TEST(移动图表测试数据) | 5 | 1 | 1 | 0 |
| 143 | `T_MOB_CloudLightApp` | T_MOB_CloudLightApp(金蝶云移动轻应用) | 7 | 1 | 1 | 0 |
| 144 | `T_MOB_DDCorpInfo` | T_MOB_DDCorpInfo(钉钉企业信息) | 5 | 1 | 1 | 0 |
| 145 | `T_MOB_IntegrationInfo` | T_MOB_IntegrationInfo(第三方集成信息) | 6 | 1 | 1 | 0 |
| 146 | `T_MOB_MSGAPP` | T_MOB_MSGAPP(消息推送App信息) | 10 | 1 | 1 | 0 |
| 147 | `T_MOB_MSGREGISTER` | T_MOB_MSGREGISTER(消息推送企业注册) | 6 | 1 | 1 | 0 |
| 148 | `T_Meta_StorageService` | T_Meta_StorageService(云存储配置信息表) | 5 | 1 | 1 | 0 |
| 149 | `T_ORG_ORGFUNC` | t_org_orgfunc(组织职能) | 11 | 1 | 1 | 0 |
| 150 | `T_SEC_DATARULEGROUPDATA` | T_SEC_DATARULEGROUPDATA(分组权限分组数据) | 5 | 1 | 1 | 0 |
| 151 | `T_WF_ConditionType` | T_WF_ConditionType（自定义条件类型） | 10 | 1 | 1 | 0 |
| 152 | `T_WF_MultiApprovalDesc` | T_WF_MultiApprovalDesc(单据多级审核描述表) | 3 | 1 | 1 | 0 |
| 153 | `T_WF_OpinionInfo` | T_WF_OpinionInfo（审批意见） | 10 | 1 | 1 | 0 |
| 154 | `T_WF_PROCESSTYPE` | T_WF_PROCESSTYPE(工作流流程分类) | 7 | 1 | 1 | 0 |
| 155 | `T_WF_PROCINSTHIS` | T_WF_PROCINSTHIS(工作流实例_历史) | 22 | 1 | 1 | 0 |
| 156 | `T_WF_TESTCASE` | T_WF_TESTCASE(工作流测试用例) | 10 | 1 | 1 | 0 |
| 157 | `t_ASC_DistLog` | t_ASC_DistLog（分配日志） | 5 | 1 | 1 | 0 |
| 158 | `t_KDS_Rpt` | t_KDS_Rpt(电子表格主表) | 53 | 1 | 1 | 0 |
| 159 | `t_Kds_ItemInSample` | t_Kds_ItemInSample(报表模板项目关系) | 2 | 1 | 1 | 0 |
| 160 | `t_Kds_ItemRelationAllocate` | t_Kds_ItemRelationAllocate（表间勾稽关系分配表） | 9 | 1 | 1 | 0 |
| 161 | `t_Kds_RptItemData` | t_Kds_RptItemData(项目数据主表) | 27 | 1 | 1 | 0 |
| 162 | `t_Kds_RptUsedFunc` | t_Kds_RptUsedFunc(常用函数表) | 11 | 1 | 1 | 0 |
| 163 | `t_bf_processtype` | t_bf_processtype(业务流程流程分类) --- 作废 | 7 | 1 | 1 | 0 |
| 164 | `t_kds_RptItemRelation` | t_kds_RptItemRelation（报表项目间勾稽关系表） | 20 | 1 | 1 | 0 |
| 165 | `t_kds_rptVerifyFunc` | t_kds_rptVerifyFunc(表内公式审核) | 14 | 1 | 1 | 0 |
| 166 | `t_wf_ParticipantType` | t_wf_ParticipantType(参与人类型) | 8 | 1 | 1 | 0 |
| 167 | `T_META_NEEDTYPEBILL_L` | t_meta_needtypebill_l(需要单据类型的单据列表多于言表) | 5 | 1 | 0 | 4 |
| 168 | `T_WF_AddsignReceiver` | T_WF_AddsignReceiver(加签接收人) | 11 | 4 | 0 | 4 |
| 169 | `t_meta_basedatatype_l` | t_meta_basedatatype_l(基础资料类型多语言) | 5 | 1 | 0 | 4 |
| 170 | `T_BD_FLEXITEMGRPENTRY` | T_BD_FLEXITEMGRPENTRY(维度组从表) | 9 | 1 | 0 | 3 |
| 171 | `T_SEC_FUNCPERMISSION` | T_SEC_FUNCPERMISSION(功能权限授权) | 10 | 3 | 0 | 3 |
| 172 | `T_BAS_FLEXCOMBINATIONDETAIL` | T_BAS_FLEXCOMBINATIONDETAIL(弹性域组合明细) | 9 | 2 | 0 | 2 |
| 173 | `T_BAS_PERFORMANCEDETAIL` | T_BAS_PERFORMANCEDETAIL(性能检测方案明细) | 3 | 2 | 0 | 2 |
| 174 | `T_BAS_WXOFFICIALCORP` | T_BAS_WXOFFICIALCORP(微信企业号管理组) | 5 | 2 | 0 | 2 |
| 175 | `T_BD_FLEXITEMGROUP_L` | T_BD_FLEXITEMGROUP_L(维度组多语言表) | 5 | 1 | 0 | 2 |
| 176 | `T_MDL_DOMAINMODELELPROPMAP` | t_mdl_domainmodelelpropmap(领域模型-元素-属性关系映射) | 5 | 2 | 0 | 2 |
| 177 | `T_META_MENUFUNC` | t_meta_menufunc(菜单功能关系) | 3 | 2 | 0 | 2 |
| 178 | `T_MOB_MSGINFO` | T_MOB_MSGINFO(消息推送消息内容) | 10 | 2 | 0 | 2 |
| 179 | `T_ORG_ACCTSYSDETAIL` | T_ORG_ACCTSYSDETAIL(会计核算体系之下级组织) | 4 | 2 | 0 | 2 |
| 180 | `T_SEC_TIMELIMITRULEAPPLY` | T_SEC_TIMELIMITRULEAPPLY(用户时效规则应用) | 3 | 2 | 0 | 2 |
| 181 | `T_SEC_USERROLEMAP` | T_SEC_USERROLEMAP(用户角色关系) | 3 | 2 | 0 | 2 |
| 182 | `T_ASC_ActInst` | T_ASC_ActInst（影像节点实例） | 5 | 1 | 0 | 1 |
| 183 | `T_ASC_AssignFreeze` | T_ASC_AssignFreeze(共享任务冻结记录) | 7 | 1 | 0 | 1 |
| 184 | `T_ASC_AssignFreezeHis` | T_ASC_AssignFreezeHis(共享任务冻结记录_历史) | 7 | 1 | 0 | 1 |
| 185 | `T_ASC_BusEntrustEntry` | T_ASC_BusEntrustEntry（委托组织） | 4 | 1 | 0 | 1 |
| 186 | `T_ASC_BusEntrust_L` | T_ASC_BusEntrust_L(业务委托多语言) | 5 | 1 | 0 | 1 |
| 187 | `T_ASC_DistPolicyObjs` | T_ASC_DistPolicyObjs(共享任务分配策略_单据范围) | 4 | 1 | 0 | 1 |
| 188 | `T_ASC_DistPolicy_L` | T_ASC_DistPolicy_L(共享任务分配策略_多语言) | 5 | 1 | 0 | 1 |
| 189 | `T_ASC_DistRuleCondition_L` | T_ASC_DistRuleCondition_L (分配规则条件_多语言) | 4 | 1 | 0 | 1 |
| 190 | `T_ASC_DistRuleUser` | T_ASC_DistRuleUser(共享任务分配规则_用户) | 4 | 1 | 0 | 1 |
| 191 | `T_ASC_DistRule_L` | T_ASC_DistRule_L(共享任务分配规则_多语言) | 5 | 1 | 0 | 1 |
| 192 | `T_ASC_Receiver` | T_ASC_Receiver(共享任务接收人) | 6 | 1 | 0 | 1 |
| 193 | `T_ASC_ReceiverHis` | T_ASC_ReceiverHis(共享任务接收人_历史) | 6 | 1 | 0 | 1 |
| 194 | `T_ASC_SCANPOINTORG` | T_ASC_SCANPOINTORG(扫描点机构) | 3 | 1 | 0 | 1 |
| 195 | `T_ASC_ScanPoint_L` | T_ASC_ScanPoint_L(扫描点多语言) | 5 | 1 | 0 | 1 |
| 196 | `T_BAS_ATTACHMENT_L` | T_BAS_ATTACHMENT_L(附件多语言表) | 4 | 1 | 0 | 1 |
| 197 | `T_BAS_BILLCODERULEENTRY` | T_BAS_BILLCODERULEENTRY(编码规则分录) | 18 | 1 | 0 | 1 |
| 198 | `T_BAS_BILLCODERULE_L` | T_BAS_BILLCODERULE_L(编码规则多语言) | 5 | 1 | 0 | 1 |
| 199 | `T_BAS_BILLCODES` | T_BAS_BILLCODES(编码规则最大编码表) | 6 | 1 | 0 | 1 |
| 200 | `T_BAS_BILLGLOBALPARAMFIELD` | T_BAS_BILLGLOBALPARAMFIELD(单据参数字段参数) | 4 | 1 | 0 | 1 |
| 201 | `T_BAS_BILLGLOBALPARAMSEARCH` | T_BAS_BILLGLOBALPARAMSEARCH(单据参数模糊查询) | 7 | 1 | 0 | 1 |
| 202 | `T_BAS_BILLTYPEFLDCTL_L` | T_BAS_BILLTYPEFLDCTL_L(单据类型字段控制多语言表) | 4 | 1 | 0 | 1 |
| 203 | `T_BAS_BILLTYPE_L` | T_BAS_BILLTYPE_L(单据类型多语言表) | 5 | 1 | 0 | 1 |
| 204 | `T_BAS_CLOUDAPPITEM_L` | T_BAS_CLOUDAPPITEM_L | 4 | 1 | 0 | 1 |
| 205 | `T_BAS_DATABASEDISKUSING` | T_BAS_DATABASEDISKUSING(数据库实例磁盘使用情况) | 13 | 1 | 0 | 1 |
| 206 | `T_BAS_DATASQLCONFIGENTRY` | T_BAS_DATASQLCONFIGENTRY(初始化数据配置分录) | 10 | 1 | 0 | 1 |
| 207 | `T_BAS_DETECTIONITM_L` | T_BAS_DETECTIONITM_L(检测项目多语言) | 5 | 1 | 0 | 1 |
| 208 | `T_BAS_FLEXVALUESENTRY_L` | T_BAS_FLEXVALUESENTRY_L（值集资料值列表多语言） | 5 | 1 | 0 | 1 |
| 209 | `T_BAS_FLEXVALUESETENTRY` | T_BAS_FLEXVALUESETENTRY(值集分录) | 5 | 1 | 0 | 1 |
| 210 | `T_BAS_FLEXVALUES_L` | T_BAS_FLEXVALUES_L（值集资料多语言） | 5 | 1 | 0 | 1 |
| 211 | `T_BAS_FUNCTIONGROUP_L` | T_BAS_FUNCTIONGROUP_L(常用功能分组多语言表) | 4 | 1 | 0 | 1 |
| 212 | `T_BAS_FUNCTION_L` | T_BAS_FUNCTION_L(常用功能多语言表) | 4 | 1 | 0 | 1 |
| 213 | `T_BAS_INFORECEIVER` | T_BAS_INFORECEIVER(资讯接收范围定义中，非全用户接收情况下，接收用户群) | 3 | 1 | 0 | 1 |
| 214 | `T_BAS_INFOREJECTER` | T_BAS_INFOREJECTER(资讯接收范围定义中，非全用户接收情况下，拒收用户群) | 3 | 1 | 0 | 1 |
| 215 | `T_BAS_ITEM_L` | T_BAS_ITEM_L(多类别基础资料多语言) | 5 | 1 | 0 | 1 |
| 216 | `T_BAS_MAILSENDACCOUNT` | T_BAS_MAILSENDACCOUNT(邮件发送虚拟帐户) | 3 | 1 | 0 | 1 |
| 217 | `T_BAS_MAILSERVER_L` | T_BAS_MAILSERVER_L(邮件服务器多语言) | 5 | 1 | 0 | 1 |
| 218 | `T_BAS_MOBILECONFIGENTRY_L` | T_BAS_MOBILECONFIGENTRY_L(移动平台单据启用设置明细表体多语言) | 3 | 1 | 0 | 1 |
| 219 | `T_BAS_MOBILECONFIGEXTOP_L` | T_BAS_MOBILECONFIGEXTOP_L(移动平台单据启用设置扩展操作多语言) | 4 | 1 | 0 | 1 |
| 220 | `T_BAS_MOBILECONFIGMULTDETAIL` | T_BAS_MOBILECONFIGMULTDETAIL(移动平台单据启用设置多单据体明细) | 7 | 1 | 0 | 1 |
| 221 | `T_BAS_MOBILECONSOLE_L` | t_bas_mobileconsole_l(移动功能菜单多语言表) | 4 | 1 | 0 | 1 |
| 222 | `T_BAS_MOBILEFORMCONFIG_L` | T_BAS_MOBILEFORMCONFIG_L(移动平台单据启用设置多语言) | 5 | 1 | 0 | 1 |
| 223 | `T_BAS_NETWORKCTRLOBJECT_L` | T_BAS_NETWORKCTRLOBJECT_L(网络控制对象多语言表) | 5 | 1 | 0 | 1 |
| 224 | `T_BAS_NETWORKCTRLTYPE_L` | T_BAS_NETWORKCTRLTYPE_L(网控类型多语言) | 4 | 1 | 0 | 1 |
| 225 | `T_BAS_SCHEDULEINFO` | t_BAS_scheduleinfo(执行计划) | 18 | 1 | 0 | 1 |
| 226 | `T_BAS_SCHEDULETYPE_L` | t_BAS_scheduletype_l(执行计划类型多语言) | 5 | 1 | 0 | 1 |
| 227 | `T_BAS_SQLAVGCPUTIME` | T_BAS_SQLAVGCPUTIME(sql查询平均cpu时间) | 8 | 1 | 0 | 1 |
| 228 | `T_BAS_SQLAVGIOSTATUS` | T_BAS_SQLAVGIOSTATUS(SQL查询语句IO平均状态) | 11 | 1 | 0 | 1 |
| 229 | `T_BAS_SQLIOSTATUS` | T_BAS_SQLIOSTATUS(SQL查询语句IO状态) | 11 | 1 | 0 | 1 |
| 230 | `T_BAS_SQLTOTALCPUTIME` | T_BAS_SQLTOTALCPUTIME(sql总cpu时间排行) | 8 | 1 | 0 | 1 |
| 231 | `T_BAS_TABLEDISKSPACEUSING` | T_BAS_TABLEDISKSPACEUSING(表空间占用情况) | 12 | 1 | 0 | 1 |
| 232 | `T_BAS_TABLEINDEXPERCENT` | T_BAS_TABLEINDEXPERCENT(表索引碎片比例) | 8 | 1 | 0 | 1 |
| 233 | `T_BAS_TAXDETAILTEMPLATE_L` | T_BAS_TAXDETAILTEMPLATE_L(税组合模版多语言表) | 6 | 1 | 0 | 1 |
| 234 | `T_BAS_TEMPTABLEINFOSTATISTICS` | T_BAS_TEMPTABLEINFOSTATISTICS(临时表信息统计) | 7 | 1 | 0 | 1 |
| 235 | `T_BAS_WARNAPPMSGSUMMARY` | T_BAS_WARNAPPMSGSUMMARY(预警轻应用消息汇总结果) | 9 | 1 | 0 | 1 |
| 236 | `T_BAS_WARNAPPSETTINGDETIAL` | T_BAS_WARNAPPSETTINGDETIAL(轻应汇总明细消息设置表) | 6 | 1 | 0 | 1 |
| 237 | `T_BAS_WARNAPPSETTINGFIELD` | T_BAS_WARNAPPSETTINGFIELD(轻应汇总消息设置汇总字段表) | 6 | 1 | 0 | 1 |
| 238 | `T_BAS_WARNAPPSETTING_L` | T_BAS_WARNAPPSETTING_L(轻应汇总消息设置多语言表) | 5 | 1 | 0 | 1 |
| 239 | `T_BAS_WARNCYCLEMONTHENTRY` | T_BAS_WARNCYCLEMONTHENTRY(预警周期以月为单位分录) | 7 | 1 | 0 | 1 |
| 240 | `T_BAS_WARNCYCLEWEEKENTRY` | T_BAS_WARNCYCLEWEEKENTRY(预警周期以周为单位分录) | 10 | 1 | 0 | 1 |
| 241 | `T_BAS_WARNLIGHTAPPMSG` | T_BAS_WARNLIGHTAPPMSG(业务预警轻应用消息表) | 4 | 1 | 0 | 1 |
| 242 | `T_BAS_WARNLIGHTAPPMSGGROUP` | T_BAS_WARNLIGHTAPPMSGGROUP(预警轻应消息用户分组信息表) | 4 | 1 | 0 | 1 |
| 243 | `T_BAS_WARNUSERSUMMARY` | T_BAS_WARNUSERSUMMARY(统计消息执行结果主用户表) | 5 | 1 | 0 | 1 |
| 244 | `T_BAS_WRAPPSETDETIALSTYLE` | T_BAS_WRAPPSETDETIALSTYLE(轻应汇总明细消息样式设置表) | 8 | 1 | 0 | 1 |
| 245 | `T_BD_AUXPTYVALUEENTITY_L` | T_BD_AUXPTYVALUEENTITY_L(辅助属性值多语言) | 4 | 1 | 0 | 1 |
| 246 | `T_BF_DEFVERSIONLOOKUP` | T_BF_DEFVERSIONLookup(业务流程包含单据检索表) | 4 | 1 | 0 | 1 |
| 247 | `T_BF_DEFVERSION_L` | t_bf_defversion_l(业务流程定义版本多语言) | 6 | 1 | 0 | 1 |
| 248 | `T_BF_INSTANCEAMOUNT` | t_BF_InstanceAmount(业务流程数值携带表) | 6 | 1 | 0 | 1 |
| 249 | `T_BF_INSTANCEAMOUNTHIS` | t_BF_InstanceAmountHis (流程携带历史表) | 7 | 1 | 0 | 1 |
| 250 | `T_BF_PROCDEF_L` | t_bf_procdef_l(业务流程定义多语言) | 6 | 1 | 0 | 1 |
| 251 | `T_BF_PUBLISHENTRY` | t_BF_PublishEntry(业务流程配置分录) | 7 | 1 | 0 | 1 |
| 252 | `T_BF_PUBLISH_L` | t_bf_Publish_L(多语言) | 5 | 1 | 0 | 1 |
| 253 | `T_BF_WRITEBACKRULECUST` | t_bf_WriteBackRuleCust(反写规则客户自定义) | 3 | 1 | 0 | 1 |
| 254 | `T_BF_WRITEBACKRULE_L` | t_bf_writebackrule_l(反写规则多语言) | 6 | 1 | 0 | 1 |
| 255 | `T_BOS_CHARTSCHEME_L` | T_BOS_CHARTSCHEME_L | 4 | 1 | 0 | 1 |
| 256 | `T_KDS_AutoCreateScheme_AB` | T_KDS_AutoCreateScheme_AB(报表自动生成方案_取数账簿多选基础资料表) | 3 | 1 | 0 | 1 |
| 257 | `T_KDS_AutoCreateScheme_AO` | T_KDS_AutoCreateScheme_AO(报表自动生成方案_重算核算组织多选基础资料表) | 3 | 1 | 0 | 1 |
| 258 | `T_KDS_AutoCreateScheme_AS` | T_KDS_AutoCreateScheme_AS(报表自动生成方案_重算核算体系多选基础资料表) | 3 | 1 | 0 | 1 |
| 259 | `T_KDS_AutoCreateScheme_CY` | T_KDS_AutoCreateScheme_CY(报表自动生成方案_币别多选基础资料表) | 3 | 1 | 0 | 1 |
| 260 | `T_KDS_AutoCreateScheme_L` | T_KDS_AutoCreateScheme_L(报表自动生成方案多语言表) | 5 | 1 | 0 | 1 |
| 261 | `T_KDS_AutoCreateScheme_SR` | T_KDS_AutoCreateScheme_SR(报表自动生成方案_重算报表模板多选基础资料表) | 3 | 1 | 0 | 1 |
| 262 | `T_KDS_RoleDataRuleMapping` | T_KDS_RoleDataRuleMapping(角色数据权限映射) | 3 | 1 | 0 | 1 |
| 263 | `T_KDS_RptDataRuleMapping` | T_KDS_RptDataRuleMapping(报表模板权限映射) | 3 | 1 | 0 | 1 |
| 264 | `T_KDS_RptDataRule_L` | T_KDS_RptDataRule_L | 5 | 1 | 0 | 1 |
| 265 | `T_KDS_RptDimensionEntry` | T_KDS_RptDimensionEntry(报表项目维度明细) | 5 | 1 | 0 | 1 |
| 266 | `T_MDL_DOMAINMODELSUB_L` | t_mdl_domainmodelsub_l(子领域多语言) | 4 | 1 | 0 | 1 |
| 267 | `T_MDL_DOMAINMODETYPE_L` | t_mdl_domainmodetype_l(领域模型类型多语言) | 4 | 1 | 0 | 1 |
| 268 | `T_MDL_ELEMENTGROUP_L` | t_mdl_elementgroup_l(元素分组多语言) | 4 | 1 | 0 | 1 |
| 269 | `T_MDL_ELEMENTPROPERTY_L` | t_mdl_elementproperty_l(元素属性多语言) | 5 | 1 | 0 | 1 |
| 270 | `T_MDL_ELEMENTTYPE_L` | t_mdl_elementtype_l(元素类型多语言) | 5 | 1 | 0 | 1 |
| 271 | `T_MDL_FORMFUNCTION_L` | t_mdl_formfunction_l(可选表单函数多语言) | 4 | 1 | 0 | 1 |
| 272 | `T_MDL_FORMVALIDATIONTYPE_L` | t_mdl_formvalidationtype_l(单据校验规则类型多语言) | 4 | 1 | 0 | 1 |
| 273 | `T_MDL_FUNCINTERFACE_L` | t_mdl_funcinterface_l(可选表单功能特性多语言) | 5 | 1 | 0 | 1 |
| 274 | `T_MDL_IMAGECATEGORY_L` | t_mdl_imagecategory_l(图片资源目录多语言) | 4 | 1 | 0 | 1 |
| 275 | `T_META_BASEDATAFLEXTYPE_L` | T_META_BASEDATAFLEXTYPE_L(基础资料类型(用于弹性域)多语言表) | 5 | 1 | 0 | 1 |
| 276 | `T_META_CONSOLEDETAIL_L` | t_meta_consoledetail_l(明细功能菜单多语言表) | 5 | 1 | 0 | 1 |
| 277 | `T_META_CONSOLESUBFUNC_L` | t_meta_consolesubfunc_l(模块菜单多语言) | 5 | 1 | 0 | 1 |
| 278 | `T_META_CONVERTLOOKUP` | t_meta_convertlookup(单据转换查询接口表) | 6 | 1 | 0 | 1 |
| 279 | `T_META_CONVERTRULE_L` | t_meta_convertrule_l(单据转换规则多语言) | 5 | 1 | 0 | 1 |
| 280 | `T_META_FORMENUMITEM_L` | t_meta_formenumitem_l(枚举项多语言) | 4 | 1 | 0 | 1 |
| 281 | `T_META_FORMENUM_L` | t_meta_formenum_l(枚举类型多语言) | 4 | 1 | 0 | 1 |
| 282 | `T_META_LOOKUPCLASS` | t_meta_lookupclass(基础资料查询接口表) | 12 | 1 | 0 | 1 |
| 283 | `T_META_NOTEPRINTEXTEND` | t_meta_noteprintextend(套打扩展) | 4 | 1 | 0 | 1 |
| 284 | `T_META_OBJECTFUNCINTERFACE` | t_meta_objectfuncinterface(业务对象功能特性) | 3 | 1 | 0 | 1 |
| 285 | `T_META_OBJECTTYPEVIEW_L` | t_meta_objecttypeview_l(业务对象视图多语言) | 5 | 1 | 0 | 1 |
| 286 | `T_META_OBJECTTYPE_E` | T_META_OBJECTTYPE_E(业务对象扩展表) | 2 | 1 | 0 | 1 |
| 287 | `T_META_OBJECTTYPE_L` | t_meta_objecttype_l(业务对象多语言) | 5 | 1 | 0 | 1 |
| 288 | `T_META_SUBSYSTEM_L` | t_meta_subsystem_l(子系统多语言) | 5 | 1 | 0 | 1 |
| 289 | `T_META_TOPCLASS_L` | t_meta_topclass_l(子系统分组多语言) | 5 | 1 | 0 | 1 |
| 290 | `T_META_WRITEBACKFIELD` | T_META_WRITEBACKFIELD(单据追踪回写字段) | 10 | 1 | 0 | 1 |
| 291 | `T_MOB_CHARTDATAENTRY_TEST` | T_MOB_CHARTDATAENTRY_TEST(移动图表测试数据明细) | 4 | 1 | 0 | 1 |
| 292 | `T_MOB_CloudLightApp_L` | T_MOB_CloudLightApp_L(金蝶云移动轻应用多语言表) | 5 | 1 | 0 | 1 |
| 293 | `T_MOB_DDAppInfo` | T_MOB_DDAppInfo(钉钉微应用信息) | 7 | 1 | 0 | 1 |
| 294 | `T_MOB_IntegrationAppInfo` | T_MOB_IntegrationAppInfo(轻应用应用信息) | 5 | 1 | 0 | 1 |
| 295 | `T_MOB_TmpList_L` | T_MOB_TmpList_L(移动向导模板多语言表) | 4 | 1 | 0 | 1 |
| 296 | `T_MOB_TmpType_L` | T_MOB_TmpType_L(移动向导模板分组多语言表) | 4 | 1 | 0 | 1 |
| 297 | `T_Meta_StorageService_L` | T_Meta_StorageService_L(云存储配置信息多语言) | 5 | 1 | 0 | 1 |
| 298 | `T_ORG_ACCOUNTSYSTEM_L` | t_org_accountsystem_l(会计核算体系多语言) | 5 | 1 | 0 | 1 |
| 299 | `T_ORG_BDCTRLPROPENTRY` | t_org_bdctrlpropentry(基础资料控制策略之属性定义) | 6 | 1 | 0 | 1 |
| 300 | `T_ORG_BIZRELATIONENTRY` | t_org_bizrelationentry(组织业务关系之表体) | 10 | 1 | 0 | 1 |
| 301 | `T_ORG_BRTYPE_L` | t_org_brtype_l(组织业务类型多语言) | 5 | 1 | 0 | 1 |
| 302 | `T_ORG_ORGBODYFORM_L` | t_org_orgbodyform_l(组织形态多语言) | 5 | 1 | 0 | 1 |
| 303 | `T_SEC_DATARULEGROUPDETAIL` | T_SEC_DATARULEGROUPDETAIL(分组数据规则分组Id明细) | 3 | 1 | 0 | 1 |
| 304 | `T_SEC_PASSWORDHISTORY` | T_SEC_PASSWORDHISTORY(用户密码历史记录) | 4 | 1 | 0 | 1 |
| 305 | `T_SEC_PERMISSIONITEM_L` | T_SEC_PERMISSIONITEM_L(功能权限项多语言) | 5 | 1 | 0 | 1 |
| 306 | `T_SEC_PERMISSIONOBJECT_L` | T_SEC_PERMISSIONOBJECT_L(功能权限对象多语言) | 4 | 1 | 0 | 1 |
| 307 | `T_SEC_ROLEORG` | T_SEC_ROLEORG(角色组织关系) | 3 | 1 | 0 | 1 |
| 308 | `T_SEC_ROLE_L` | T_SEC_ROLE_L(角色多语言） | 5 | 1 | 0 | 1 |
| 309 | `T_SEC_TIMELIMITRULE_L` | T_SEC_TIMELIMITRULE_L(用户时效规则多语言) | 4 | 1 | 0 | 1 |
| 310 | `T_SEC_USERGROUP_L` | T_SEC_USERGROUP_L(用户分组多语言) | 5 | 1 | 0 | 1 |
| 311 | `T_WF_ACTINSTHIS_L` | T_WF_ACTINSTHIS_L(节点实例多语言_历史) | 4 | 1 | 0 | 1 |
| 312 | `T_WF_ACTINST_L` | T_WF_ACTINST_L(节点实例多语言) | 4 | 1 | 0 | 1 |
| 313 | `T_WF_ACTIONEVENTLOG` | T_WF_ACTIONEVENTLOG(动作执行记录) | 5 | 1 | 0 | 1 |
| 314 | `T_WF_ACTIONEVENTLOGHIS` | T_WF_ACTIONEVENTLOGHIS(动作执行记录_历史) | 5 | 1 | 0 | 1 |
| 315 | `T_WF_APPROVALASSIGNHIS_L` | T_WF_APPROVALASSIGNHIS_L(审批策略多语言_历史) | 5 | 1 | 0 | 1 |
| 316 | `T_WF_APPROVALASSIGN_L` | T_WF_APPROVALASSIGN_L(审批策略多语言) | 5 | 1 | 0 | 1 |
| 317 | `T_WF_APPROVALITEMHIS_L` | T_WF_APPROVALITEMHIS_L(审批任务处理明细多语言_历史) | 4 | 1 | 0 | 1 |
| 318 | `T_WF_APPROVALITEM_L` | T_WF_APPROVALITEM_L(审批任务处理明细多语言) | 4 | 1 | 0 | 1 |
| 319 | `T_WF_ASSIGNHIS_L` | T_WF_ASSIGNHIS_L(待办任务多语言_历史) | 5 | 1 | 0 | 1 |
| 320 | `T_WF_ASSIGN_L` | T_WF_ASSIGN_L(待办任务多语言) | 5 | 1 | 0 | 1 |
| 321 | `T_WF_CALENDARDATA` | T_WF_CALENDARDATA（工作流日历明细） | 11 | 1 | 0 | 1 |
| 322 | `T_WF_CALENDARMAP` | T_WF_CALENDARMAP（日历对象关系） | 4 | 1 | 0 | 1 |
| 323 | `T_WF_CALENDAR_L` | T_WF_CALENDAR_L(工作流日历多语言) | 5 | 1 | 0 | 1 |
| 324 | `T_WF_ConditionType_L` | T_WF_ConditionType_L(自定义条件类型) | 5 | 1 | 0 | 1 |
| 325 | `T_WF_DEFVERSION_L` | T_WF_DEFVERSION_L(工作流定义多语言) | 4 | 1 | 0 | 1 |
| 326 | `T_WF_ENTRUSTRECEIVER` | T_WF_ENTRUSTRECEIVER(委托任务接收人) | 9 | 1 | 0 | 1 |
| 327 | `T_WF_ENTRUSTRECEIVERHIS` | T_WF_ENTRUSTRECEIVERHIS(委托任务接收人_历史) | 9 | 1 | 0 | 1 |
| 328 | `T_WF_MultiApprovalDesc_L` | T_WF_MultiApprovalDesc_L(单据多级审核描述多语言表) | 35 | 1 | 0 | 1 |
| 329 | `T_WF_OpinionInfo_L` | T_WF_OpinionInfo_L(审批意见多语言) | 5 | 1 | 0 | 1 |
| 330 | `T_WF_PARTICIPANTTYPE_L` | t_wf_ParticipantType_L(参与人类型多语言) | 5 | 1 | 0 | 1 |
| 331 | `T_WF_PASSROUNDMSG` | T_WF_PASSROUNDMSG（传阅消息） | 7 | 1 | 0 | 1 |
| 332 | `T_WF_PROCDEF_L` | T_WF_PROCDEF_L(工作流定义多语言) | 5 | 1 | 0 | 1 |
| 333 | `T_WF_PROCESSTYPE_L` | T_WF_PROCESSTYPE_L(流程分类多语言表) | 5 | 1 | 0 | 1 |
| 334 | `T_WF_RECEIVERPOST` | T_WF_RECEIVERPOST(待办任务接收人岗位) | 3 | 1 | 0 | 1 |
| 335 | `T_WF_TEMPLATEDEPARTMENT` | T_WF_TEMPLATEDEPARTMENT(流程部门维度权限) | 5 | 1 | 0 | 1 |
| 336 | `T_WF_TEMPLATEORG` | T_WF_TEMPLATEORG(流程组织维度权限） | 3 | 1 | 0 | 1 |
| 337 | `T_WF_TEMPLATEPOST` | T_WF_TEMPLATEPOST(流程岗位维度权限） | 3 | 1 | 0 | 1 |
| 338 | `T_WF_TEMPLATEROLE` | T_WF_TEMPLATEROLE(流程角色维度权限) | 3 | 1 | 0 | 1 |
| 339 | `T_WF_TEMPLATESTAFF` | T_WF_TEMPLATESTAFF(流程员工维度权限 | 3 | 1 | 0 | 1 |
| 340 | `T_WF_TEMPLATEUSER` | T_WF_TEMPLATEUSER(流程用户维度权限） | 3 | 1 | 0 | 1 |
| 341 | `T_WF_TESTACTINST_L` | T_WF_TESTACTINST_L(节点实例多语言) | 4 | 1 | 0 | 1 |
| 342 | `T_WF_TESTACTIONEVENTLOG` | T_WF_TESTACTIONEVENTLOG(动作执行记录) | 5 | 1 | 0 | 1 |
| 343 | `t_ASC_DistLogAssign` | t_ASC_DistLogAssign （任务分配详情） | 7 | 1 | 0 | 1 |
| 344 | `t_BF_ProcessType_L` | t_bf_ProcessType_L(业务流程分类多语言表) --- 作废 | 5 | 1 | 0 | 1 |
| 345 | `t_KDS_Rpt_l` | t_KDS_Rpt_l(电子表格主表多语言表) | 3 | 1 | 0 | 1 |
| 346 | `t_Kds_ItemInSampleEntry` | t_Kds_ItemInSampleEntry(报表模板项目关系) | 4 | 1 | 0 | 1 |
| 347 | `t_Kds_ItemRelaAllocateEntry` | t_Kds_ItemRelaAllocateEntry（表间勾稽关系分配明细表） | 3 | 1 | 0 | 1 |
| 348 | `t_Kds_RptItemDataEntry` | t_Kds_RptItemDataEntry(项目数据明细表) | 8 | 1 | 0 | 1 |
| 349 | `t_Kds_RptUsedFunc_l` | t_Kds_RptUsedFunc_l(常用函数多语言表) | 4 | 1 | 0 | 1 |
| 350 | `t_WF_BusinessService_L` | t_WF_BusinessService_L(工作流服务多语言表 | 4 | 1 | 0 | 1 |
| 351 | `t_bas_MobileUserFunction` | t_bas_MobileUserFunctionr(移动主控台用户常用功能表) | 4 | 1 | 0 | 1 |
| 352 | `t_kds_RptItemRelation_l` | t_kds_RptItemRelation_l（报表项目间勾稽关系多语言表） | 5 | 1 | 0 | 1 |
| 353 | `t_kds_rptVerifyFunc_l` | t_kds_rptVerifyFunc_l(表内公式审核多语言) | 5 | 1 | 0 | 1 |
| 354 | `t_mdl_filtercondition_l` | t_mdl_filtercondition_l(过滤比较符号集多语言) | 6 | 1 | 0 | 1 |
| 355 | `t_mdl_formbusiness_l` | t_mdl_formbusiness_l(可选表单服务多语言) | 6 | 1 | 0 | 1 |
| 356 | `t_mdl_formbusinessparams_l` | t_mdl_formbusinessparams_l(可选表单服务参数多语言) | 4 | 1 | 0 | 1 |
| 357 | `t_mdl_formoperationtype_l` | t_mdl_formoperationtype_l(可选操作多语言) | 4 | 1 | 0 | 1 |
| 358 | `t_mdl_imageresource_l` | t_mdl_imageresource_l(图片资源多语言) | 4 | 1 | 0 | 1 |
| 359 | `t_org_affiliation_l` | t_org_affiliation_l(组织隶属关系多语言) | 5 | 1 | 0 | 1 |
| 360 | `t_org_affiliationentry` | t_org_affiliationentry(组织隶属关系明细) | 4 | 1 | 0 | 1 |
| 361 | `t_org_organizations_l` | t_org_organizations_l(组织机构多语言) | 6 | 1 | 0 | 1 |
| 362 | `t_org_orgfunc_l` | t_org_orgfunc_l(组织职能多语言) | 5 | 1 | 0 | 1 |
| 363 | `t_wf_ActivityConfig` | t_wf_ActivityConfig(流程节点配置) | 5 | 1 | 0 | 1 |
| 364 | `t_wf_Draft` | t_wf_Draft(草稿箱) | 6 | 1 | 0 | 1 |
| 365 | `t_wf_MyFaverProcess` | t_wf_MyFaverProcess(收藏夹) | 4 | 1 | 0 | 1 |
| 366 | `t_wf_ServiceGroup_L` | t_wf_ServiceGroup_L(工作流服务分组多语言） | 4 | 1 | 0 | 1 |
| 367 | `t_wf_prclaunchconfig_l` | t_wf_prclaunchconfig_l(流程模板配置明细多于言表) | 4 | 1 | 0 | 1 |
| 368 | `t_wf_template_l` | t_wf_template_l(流程模板多语言) | 5 | 1 | 0 | 1 |
| 369 | `t_wf_template_tvrelation` | t_wf_template_tvrelation(流程模板树型结构) | 3 | 1 | 0 | 1 |
| 370 | `t_wf_templatetype_l` | t_wf_templatetype_l(模板分类多于言表) | 5 | 1 | 0 | 1 |
| 371 | `T_AMB_PROFITCENTER` | T_AMB_PROFITCENTER（自动生成方案利润中心） | 3 | 0 | 0 | 0 |
| 372 | `T_ASC_ActInsttHis` | T_ASC_ActInstHis（影像节点实例） | 5 | 0 | 0 | 0 |
| 373 | `T_ASC_InterfaceLog` | T_ASC_InterfaceLog（接口调用日志） | 10 | 0 | 0 | 0 |
| 374 | `T_ASC_ProcInstHis` | T_ASC_ProcInstHis(影像流程实例) | 7 | 0 | 0 | 0 |
| 375 | `T_BAS_ALLOCATECYCLE` | T_BAS_ALLOCATECYCLE (分配周期) | 9 | 0 | 0 | 0 |
| 376 | `T_BAS_ALLOCATECYCLEFORDAY` | T_BAS_ALLOCATECYCLEFORDAY（分配周期以天为单位） | 8 | 0 | 0 | 0 |
| 377 | `T_BAS_ALLOCATECYCLEFORMONTH` | T_BAS_ALLOCATECYCLEFORMONTH（分配周期以月为单位） | 7 | 0 | 0 | 0 |
| 378 | `T_BAS_ALLOCATECYCLEFORWEEK` | T_BAS_ALLOCATECYCLEFORWEEK (分配周期以周为单位) | 10 | 0 | 0 | 0 |
| 379 | `T_BAS_ALLOCATECYCLE_L` | T_BAS_ALLOCATCYCLE_L (分配周期多语言) | 4 | 0 | 0 | 0 |
| 380 | `T_BAS_ANALYZELOG` | T_BAS_ANALYZELOG(统计更新执行情况表) | 5 | 0 | 0 | 0 |
| 381 | `T_BAS_ANNOUNCEMENT` | T_BAS_ANNOUNCEMENT(公告) | 4 | 0 | 0 | 0 |
| 382 | `T_BAS_ANNOUNCEMENT_L` | T_BAS_ANNOUNCEMENT_L(公告多语言) | 5 | 0 | 0 | 0 |
| 383 | `T_BAS_ASSISTANTDATA` | T_BAS_ASSISTANTDATA(辅助资料) | 7 | 0 | 0 | 0 |
| 384 | `T_BAS_ASSISTANTDATAENTRY` | T_BAS_ASSISTANTDATAENTRY(辅助资料分录) | 19 | 0 | 0 | 0 |
| 385 | `T_BAS_ASSISTANTDATAENTRY_L` | T_BAS_ASSISTANTDATAENTRY_L(辅助资料分录多语言) | 5 | 0 | 0 | 0 |
| 386 | `T_BAS_ASSISTANTDATA_L` | T_BAS_ASSISTANTDATA_L(辅助资料多语言) | 5 | 0 | 0 | 0 |
| 387 | `T_BAS_AUTOTEST` | T_BAS_AUTOTEST（自动化测试） | 4 | 0 | 0 | 0 |
| 388 | `T_BAS_AUTOTESTENTRY` | T_BAS_AUTOTESTENTRY（自动化测试明细） | 6 | 0 | 0 | 0 |
| 389 | `T_BAS_AUTOTESTENTRYACTION` | T_BAS_AUTOTESTENTRYACTION（自动化测试脚本） | 16 | 0 | 0 | 0 |
| 390 | `T_BAS_BDMAP` | T_BAS_BDMAP（基础资料映射） | 15 | 0 | 0 | 0 |
| 391 | `T_BAS_BDMAPENTRY` | T_BAS_BDMAPENTRY（基础资料值映射） | 6 | 0 | 0 | 0 |
| 392 | `T_BAS_BDMAPENTRY_L` | T_BAS_BDMAPENTRY_L（基础资料值映射多语言） | 5 | 0 | 0 | 0 |
| 393 | `T_BAS_BDMAP_L` | T_BAS_BDMAP_L（基础资料映射多语言） | 5 | 0 | 0 | 0 |
| 394 | `T_BAS_BDVERSION` | T_BAS_BDVERSION(目标基础资料版本映射） | 3 | 0 | 0 | 0 |
| 395 | `T_BAS_BILLCLOUDSMSCONFIG` | T_BAS_BILLCLOUDSMSCONFIG(单据短信配置) | 9 | 0 | 0 | 0 |
| 396 | `T_BAS_BILLDATATEMPLATE` | T_BAS_BILLDATATEMPLATE（单据数据模板表） | 6 | 0 | 0 | 0 |
| 397 | `T_BAS_BILLDATATEMPLATE_L` | T_BAS_BILLDATATEMPLATE_L（单据数据模板多语言表） | 4 | 0 | 0 | 0 |
| 398 | `T_BAS_BILLEDIMAP` | T_BAS_BILLEDIMAP(记录集成平台关联表) | 4 | 0 | 0 | 0 |
| 399 | `T_BAS_BILLFORMPARAMETER` | T_BAS_BILLFORMPARAMETER(单据界面配置方案) | 8 | 0 | 0 | 0 |
| 400 | `T_BAS_BILLFORMPARAMETER_L` | T_BAS_BILLFORMPARAMETER_L | 4 | 0 | 0 | 0 |
| 401 | `T_BAS_BILLGLOBALPARAMOPERATION` | T_BAS_BILLGLOBALPARAMOPERATION(单据参数操作参数) | 4 | 0 | 0 | 0 |
| 402 | `T_BAS_BILLKEYFIELDEDIMAP` | T_BAS_BILLKEYFIELDEDIMAP(记录集成平台关联主键) | 5 | 0 | 0 | 0 |
| 403 | `T_BAS_BILLMAP` | T_BAS_BILLMAP (单据映射) | 11 | 0 | 0 | 0 |
| 404 | `T_BAS_BILLMAPENTRY` | T_BAS_BILLMAPENTRY(单据字段映射) | 4 | 0 | 0 | 0 |
| 405 | `T_BAS_BILLMAPENTRY_L` | T_BAS_BILLMAPENTRY_L (单据字段映射) | 5 | 0 | 0 | 0 |
| 406 | `T_BAS_BILLMAP_L` | T_BAS_BILLMAP_L (单据映射) | 5 | 0 | 0 | 0 |
| 407 | `T_BAS_BILLNOREPAIRRECORDS` | T_BAS_BILLNOREPAIRRECORDS(补号记录表) | 5 | 0 | 0 | 0 |
| 408 | `T_BAS_BILLNOREPAIRSOURCE` | T_BAS_BILLNOREPAIRSOURCE(自动补号表) | 7 | 0 | 0 | 0 |
| 409 | `T_BAS_BILLPRINTCONTROL` | T_BAS_BILLPRINTCONTROL(打印次数) | 5 | 0 | 0 | 0 |
| 410 | `T_BAS_BROADCASTMSG` | T_BAS_BROADCASTMSG(广播消息) | 7 | 0 | 0 | 0 |
| 411 | `T_BAS_BROADCASTMSG_L` | T_BAS_BROADCASTMSG_L(广播消息多语言表) | 5 | 0 | 0 | 0 |
| 412 | `T_BAS_BSBILLMAP` | T_BAS_BSBILLMAP(业务单据映射) | 13 | 0 | 0 | 0 |
| 413 | `T_BAS_BSBILLMAP_L` | T_BAS_BSBILLMAP_L(业务单据映射) | 6 | 0 | 0 | 0 |
| 414 | `T_BAS_BUSINESSCHART` | T_BAS_BUSINESSCHART(业务图表) | 22 | 0 | 0 | 0 |
| 415 | `T_BAS_BUSINESSCHARTCONDITION` | T_BAS_BUSINESSCHARTCONDITION(业务图表条件表) | 3 | 0 | 0 | 0 |
| 416 | `T_BAS_BUSINESSCHART_L` | T_BAS_BUSINESSCHART_L(业务图表多语言表) | 4 | 0 | 0 | 0 |
| 417 | `T_BAS_BUSINESSGROUP` | T_BAS_BUSINESSGROUP(H5卡片式布局业务分组) | 3 | 0 | 0 | 0 |
| 418 | `T_BAS_BUSINESSGROUP_L` | T_BAS_BUSINESSGROUP_L(业务分组多语言) | 4 | 0 | 0 | 0 |
| 419 | `T_BAS_BUSINESSUIDCTRL` | T_BAS_BUSINESSUIDCTRL（基础资料映射的业务唯一标识控制） | 3 | 0 | 0 | 0 |
| 420 | `T_BAS_BsBillMapEntry` | T_BAS_BsBillMapEntry(业务单据字段映射) | 11 | 0 | 0 | 0 |
| 421 | `T_BAS_BsBillMapEntry_L` | T_BAS_BsBillMapEntry_L(业务单据字段映射) | 5 | 0 | 0 | 0 |
| 422 | `T_BAS_BsEMapEntity` | T_BAS_BsEMapEntity（业务单据实体映射） | 7 | 0 | 0 | 0 |
| 423 | `T_BAS_BsEMapEntity_L` | T_BAS_BsEMapEntity_L（业务单据实体映射） | 5 | 0 | 0 | 0 |
| 424 | `T_BAS_CACHEVIEWITEM` | T_BAS_CACHEVIEWITEM(缓存项目查看表) | 8 | 0 | 0 | 0 |
| 425 | `T_BAS_CARDCACHEDATA` | T_BAS_CARDCACHEDATA(H5卡片缓存数据) | 8 | 0 | 0 | 0 |
| 426 | `T_BAS_CARDDETAIL` | T_BAS_CARDDETAIL(H5卡片式布局各业务分组卡片) | 5 | 0 | 0 | 0 |
| 427 | `T_BAS_CARDDETAIL_L` | T_BAS_CARDDETAIL_L(H5卡片式布局卡片标题多语言) | 4 | 0 | 0 | 0 |
| 428 | `T_BAS_CHECKPLAN` | T_BAS_CHECKPLAN(检查方案) | 6 | 0 | 0 | 0 |
| 429 | `T_BAS_CHECKPLANBILL` | T_BAS_CHECKPLANBILL(单据规则设置) | 7 | 0 | 0 | 0 |
| 430 | `T_BAS_CHECKPLANCOMMON` | T_BAS_CHECKPLANCOMMON(公共规则) | 5 | 0 | 0 | 0 |
| 431 | `T_BAS_CHECKRULE` | T_BAS_CHECKRULE（检查规则） | 10 | 0 | 0 | 0 |
| 432 | `T_BAS_CHECKRULEDEFINE` | T_BAS_CHECKRULEDEFINE(自定义插件) | 4 | 0 | 0 | 0 |
| 433 | `T_BAS_CLEAR` | T_BAS_CLEAR（清理向导数据） | 7 | 0 | 0 | 0 |
| 434 | `T_BAS_CLEARENTRYREGISTER` | T_BAS_CLEARENTRYREGISTER(清理表所有表注册) | 4 | 0 | 0 | 0 |
| 435 | `T_BAS_CLEARPLAN` | T_BAS_CLEARPLAN(清理方案) | 6 | 0 | 0 | 0 |
| 436 | `T_BAS_CLEARPLANBILL` | T_BAS_CLEARPLANBILL(单据体单据规则设置) | 7 | 0 | 0 | 0 |
| 437 | `T_BAS_CLEARPLANCOMMON` | T_BAS_CLEARPLANCOMMON(单据体公共规则) | 5 | 0 | 0 | 0 |
| 438 | `T_BAS_CLEARRULE` | T_BAS_CLEARRULE(单据头清理规则) | 10 | 0 | 0 | 0 |
| 439 | `T_BAS_CLEARRULECONTENT` | T_BAS_CLEARRULECONTENT(单据体清理内容) | 5 | 0 | 0 | 0 |
| 440 | `T_BAS_CLEARRULECONTENT_L` | T_BAS_CLEARRULECONTENT_L(清理内容多语言) | 4 | 0 | 0 | 0 |
| 441 | `T_BAS_CLEARRULEDOWN` | T_BAS_CLEARRULEDOWN(单据体下游单据) | 10 | 0 | 0 | 0 |
| 442 | `T_BAS_CLEARRULEPLUGIN` | T_BAS_CLEARRULEPLUGIN(单据体自定义插件) | 4 | 0 | 0 | 0 |
| 443 | `T_BAS_CLEARRULEUP` | T_BAS_CLEARRULEUP(单据体上游单据) | 10 | 0 | 0 | 0 |
| 444 | `T_BAS_CLEARTABLEREGISTER` | T_BAS_CLEARTABLEREGISTER(清理表主表注册) | 2 | 0 | 0 | 0 |
| 445 | `T_BAS_CLIENTTYPESTATISTIC` | T_BAS_CLIENTTYPESTATISTIC(客户端使用统计) | 6 | 0 | 0 | 0 |
| 446 | `T_BAS_CLOUDINFORMATION` | T_BAS_CLOUDINFORMATION(资讯定义表) | 18 | 0 | 0 | 0 |
| 447 | `T_BAS_CLOUDPART` | T_BAS_CLOUDPART(部件表) | 5 | 0 | 0 | 0 |
| 448 | `T_BAS_CLOUDPART_L` | T_BAS_CLOUDPART_L(部件多语言表) | 5 | 0 | 0 | 0 |
| 449 | `T_BAS_CLOUDSTROAGE` | T_BAS_CLOUDSTROAGE(云盘账号绑定) | 6 | 0 | 0 | 0 |
| 450 | `T_BAS_CLOUDSTROAGEDETAIL` | T_BAS_CLOUDSTROAGEDETAIL(云盘存储操作细项) | 11 | 0 | 0 | 0 |
| 451 | `T_BAS_CLOUDSTROAGEOPERATE` | T_BAS_CLOUDSTROAGEOPERATE(云盘存储操作记录) | 11 | 0 | 0 | 0 |
| 452 | `T_BAS_CREATEBUSIORGDETAIL` | T_BAS_CREATEBUSIORGDETAIL(业务组织) | 5 | 0 | 0 | 0 |
| 453 | `T_BAS_CREATEBUSIORGDETAIL_L` | T_BAS_CREATEBUSIORGDETAIL_L(业务组织多语言) | 4 | 0 | 0 | 0 |
| 454 | `T_BAS_CREATEORGDETAIL` | T_BAS_CREATEORGDETAIL(组织创建明细) | 9 | 0 | 0 | 0 |
| 455 | `T_BAS_CREATEORGDETAIL_L` | T_BAS_CREATEORGDETAIL_L(组织创建明细多语言) | 6 | 0 | 0 | 0 |
| 456 | `T_BAS_CREATESUBORGDETAIL` | T_BAS_CREATESUBORGDETAIL（下级组织） | 3 | 0 | 0 | 0 |
| 457 | `T_BAS_CUSTOMREFERENCE` | T_BAS_CUSTOMREFERENCE(自定义控件引用表) | 6 | 0 | 0 | 0 |
| 458 | `T_BAS_CUSTOMSQL` | T_BAS_CUSTOMSQL(自定义SQL) | 3 | 0 | 0 | 0 |
| 459 | `T_BAS_CUSTOMSQL_L` | T_BAS_CUSTOMSQL_L(自定义SQL多语言) | 4 | 0 | 0 | 0 |
| 460 | `T_BAS_DATACENTER` | T_BAS_DATACENTER(数据中心) | 25 | 0 | 0 | 0 |
| 461 | `T_BAS_DATACENTERBACKUPLOG` | T_BAS_DATACENTERBACKUPLOG(数据中心备份日志) | 11 | 0 | 0 | 0 |
| 462 | `T_BAS_DATACENTERFORAPPSVR` | T_BAS_DATACENTERFORAPPSVR(可访问的数据中心) | 3 | 0 | 0 | 0 |
| 463 | `T_BAS_DATACENTERLOGINFO` | T_BAS_DATACENTERLOGINFO(数据中心日志信息) | 4 | 0 | 0 | 0 |
| 464 | `T_BAS_DATACENTERMAJORVER` | T_BAS_DATACENTERMAJORVER(数据中心主版本信息) | 6 | 0 | 0 | 0 |
| 465 | `T_BAS_DATACENTERQUERYDBINFO` | T_BAS_DATACENTERQUERYDBINFO(查询数据库) | 9 | 0 | 0 | 0 |
| 466 | `T_BAS_DATACENTERVERINFO` | T_BAS_DATACENTERVERINFO(数据中心版本) | 4 | 0 | 0 | 0 |
| 467 | `T_BAS_DATACENTER_L` | T_BAS_DATACENTER_L(数据中心多语言) | 4 | 0 | 0 | 0 |
| 468 | `T_BAS_DBConnection` | T_BAS_DBConnection(数据库连接) | 14 | 0 | 0 | 0 |
| 469 | `T_BAS_DBConnection_L` | T_BAS_DBConnection_L(数据库连接多语言) | 4 | 0 | 0 | 0 |
| 470 | `T_BAS_DCBACKUPLOG_ARCHIVE` | T_BAS_DCBACKUPLOG_ARCHIVE(数据中心备份日志归档) | 12 | 0 | 0 | 0 |
| 471 | `T_BAS_DETAIL` | T_BAS_DETAIL(清理向导数据明细) | 9 | 0 | 0 | 0 |
| 472 | `T_BAS_DETAILENTITY` | T_BAS_DETAILENTITY（报告明细） | 11 | 0 | 0 | 0 |
| 473 | `T_BAS_DOMAIN` | T_BAS_DOMAIN(领域行业信息表) | 10 | 0 | 0 | 0 |
| 474 | `T_BAS_DOMAIN_L` | T_BAS_DOMAIN_L(领域行业信息多语言表) | 5 | 0 | 0 | 0 |
| 475 | `T_BAS_EMapEntity` | T_BAS_EMapEntity（实体映射） | 4 | 0 | 0 | 0 |
| 476 | `T_BAS_EMapEntity_L` | T_BAS_EMapEntity_L（实体映射） | 5 | 0 | 0 | 0 |
| 477 | `T_BAS_ENTERPRISEINDUSTRY` | T_BAS_ENTERPRISEINDUSTRY(企业所属行业表) | 3 | 0 | 0 | 0 |
| 478 | `T_BAS_ENTERPRISENEEDS` | T_BAS_ENTERPRISENEEDS(企业需求表) | 16 | 0 | 0 | 0 |
| 479 | `T_BAS_ENTERPRISENEEDS_L` | T_BAS_ENTERPRISENEEDS_L(企业需求多语言表) | 6 | 0 | 0 | 0 |
| 480 | `T_BAS_EXTERNALLINKS` | T_BAS_EXTERNALLINKS(外部链接设置表) | 11 | 0 | 0 | 0 |
| 481 | `T_BAS_EXTERNALLINKS_L` | T_BAS_EXTERNALLINKS_L(外部链接设置多语言表) | 4 | 0 | 0 | 0 |
| 482 | `T_BAS_ExcuteStatus` | T_BAS_ExcuteStatus(集成执行情况) | 7 | 0 | 0 | 0 |
| 483 | `T_BAS_ExcuteStatusEntry` | T_BAS_ExcuteStatusEntry(执行结果明细) | 6 | 0 | 0 | 0 |
| 484 | `T_BAS_ExcuteStatus_L` | T_BAS_ExcuteStatus_L(集成执行情况) | 4 | 0 | 0 | 0 |
| 485 | `T_BAS_FILESERVERINFO` | T_BAS_FILESERVERINFO(文件服务器映射信息) | 8 | 0 | 0 | 0 |
| 486 | `T_BAS_FILESERVICETRANHIS` | T_BAS_FILESERVICETRANHIS(文件服务已迁移附件信息) | 14 | 0 | 0 | 0 |
| 487 | `T_BAS_FILTERSCHEME` | T_BAS_FILTERSCHEME(过滤方案) | 11 | 0 | 0 | 0 |
| 488 | `T_BAS_FILTERSCHEME_L` | T_BAS_FILTERSCHEME_L(过滤方案多语言) | 4 | 0 | 0 | 0 |
| 489 | `T_BAS_FLEXCOMBINATIONRULE` | T_BAS_FLEXCOMBINATIONRULE(弹性域组合规则) | 3 | 0 | 0 | 0 |
| 490 | `T_BAS_FLEXCOMBINATION_L` | T_BAS_FLEXCOMBINATION_L(弹性域组合多语言) | 4 | 0 | 0 | 0 |
| 491 | `T_BAS_FLEXVALUESDETAIL` | T_BAS_FLEXVALUESDETAIL（值集资料维度数据） | 2 | 0 | 0 | 0 |
| 492 | `T_BAS_FLEXVALUESETENTRY_L` | T_BAS_FLEXVALUESETENTRY_L(值集分录多语言) | 5 | 0 | 0 | 0 |
| 493 | `T_BAS_FLEXVALUESET_L` | T_BAS_FLEXVALUESET_L(值集多语言) | 5 | 0 | 0 | 0 |
| 494 | `T_BAS_FLEX_L` | T_BAS_FLEX_L(弹性域多语言) | 5 | 0 | 0 | 0 |
| 495 | `T_BAS_FLOWCONTROL` | T_BAS_FLOWCONTROL (公有云流量控制表) | 4 | 0 | 0 | 0 |
| 496 | `T_BAS_FORGETPWDSTATISTIC` | T_BAS_FORGETPWDSTATISTIC(忘记密码使用统计) | 6 | 0 | 0 | 0 |
| 497 | `T_BAS_FORGETPWDTOKEN` | T_BAS_FORGETPWDTOKEN(忘记密码验证码) | 9 | 0 | 0 | 0 |
| 498 | `T_BAS_FORGETPWDUSER` | T_BAS_FORGETPWDUSER(忘记密码用户) | 9 | 0 | 0 | 0 |
| 499 | `T_BAS_FORMPARAMETER` | T_BAS_FORMPARAMETER(表单界面配置参数) | 3 | 0 | 0 | 0 |
| 500 | `T_BAS_FORMVIEWPARA` | T_BAS_FORMVIEWPARA(按视图存储表单界面布局) | 5 | 0 | 0 | 0 |
| 501 | `T_BAS_FUNCCTL` | T_BAS_FUNCCTL(网络控制功能控制表) | 9 | 0 | 0 | 0 |
| 502 | `T_BAS_FieldMapEntity` | T_BAS_FieldMapEntity（基础资料字段映射） | 5 | 0 | 0 | 0 |
| 503 | `T_BAS_FieldMapEntity_L` | T_BAS_FieldMapEntity_L（基础资料字段映射多语言） | 5 | 0 | 0 | 0 |
| 504 | `T_BAS_H5USERLAYOUT` | T_BAS_H5USERLAYOUT(H5卡片式布局) | 5 | 0 | 0 | 0 |
| 505 | `T_BAS_HAMONITORMAIL` | T_BAS_HAMONITORMAIL | 6 | 0 | 0 | 0 |
| 506 | `T_BAS_HRCLOUDLOG` | T_BAS_HRCLOUDLOG(同步SHRlog日志) | 9 | 0 | 0 | 0 |
| 507 | `T_BAS_HRCLOUDLOG_H` | T_BAS_HRCLOUDLOG_H(同步SHRlog历史日志) | 8 | 0 | 0 | 0 |
| 508 | `T_BAS_HRCLOUDLOG_H_L` | T_BAS_HRCLOUDLOG_H_L(同步SHRlog日志多语言) | 4 | 0 | 0 | 0 |
| 509 | `T_BAS_HRCLOUDLOG_L` | T_BAS_HRCLOUDLOG_L(同步SHRlog日志多语言) | 4 | 0 | 0 | 0 |
| 510 | `T_BAS_HRCLOUDMAPPING4C` | T_BAS_HRCLOUDMAPPING4C(HR和K3Cloud薪资映射表) | 6 | 0 | 0 | 0 |
| 511 | `T_BAS_HRCLOUDMAPPING4C_L` | T_BAS_HRCLOUDMAPPING4C_L(HR和K3Cloud薪资映射多语言表) | 4 | 0 | 0 | 0 |
| 512 | `T_BAS_HRCLOUDMAPPING4D` | T_BAS_HRCLOUDMAPPING4D(HR和K3Cloud部门映射表) | 6 | 0 | 0 | 0 |
| 513 | `T_BAS_HRCLOUDMAPPING4D_L` | T_BAS_HRCLOUDMAPPING4D_L(HR和K3Cloud部门映射多语言表) | 4 | 0 | 0 | 0 |
| 514 | `T_BAS_HRCLOUDMAPPING4E` | T_BAS_HRCLOUDMAPPING4E(HR和K3Cloud员工映射表) | 5 | 0 | 0 | 0 |
| 515 | `T_BAS_HRCLOUDMAPPING4E_L` | T_BAS_HRCLOUDMAPPING4E_L(HR和K3Cloud员工映射多语言表) | 4 | 0 | 0 | 0 |
| 516 | `T_BAS_HRCLOUDMAPPING4H` | T_BAS_HRCLOUDMAPPING4H(HR和K3Cloud岗位映射表) | 5 | 0 | 0 | 0 |
| 517 | `T_BAS_HRCLOUDMAPPING4H_L` | T_BAS_HRCLOUDMAPPING4H_L(HR和K3Cloud岗位映射多语言表) | 4 | 0 | 0 | 0 |
| 518 | `T_BAS_HRCLOUDMAPPING4I` | T_BAS_HRCLOUDMAPPING4I(HR和K3Cloud薪资项映射表) | 5 | 0 | 0 | 0 |
| 519 | `T_BAS_HRCLOUDMAPPING4I_L` | T_BAS_HRCLOUDMAPPING4I_L(HR和K3Cloud薪资项映射多语言表) | 4 | 0 | 0 | 0 |
| 520 | `T_BAS_HRCLOUDMAPPING4P` | T_BAS_HRCLOUDMAPPING4P(HR和K3Cloud人员映射表) | 5 | 0 | 0 | 0 |
| 521 | `T_BAS_HRCLOUDMAPPING4P_L` | T_BAS_HRCLOUDMAPPING4P_L(HR和K3Cloud人员映射多语言表) | 4 | 0 | 0 | 0 |
| 522 | `T_BAS_HRCLOUDMAPPING4S` | T_BAS_HRCLOUDMAPPING4S(HR和K3Cloud任岗映射表) | 5 | 0 | 0 | 0 |
| 523 | `T_BAS_HRCLOUDMAPPING4S_L` | T_BAS_HRCLOUDMAPPING4S_L(HR和K3Cloud任岗映射多语言表) | 4 | 0 | 0 | 0 |
| 524 | `T_BAS_ICPLUGININFO` | T_BAS_ICPLUGININFO(用户行为分析插件表) | 4 | 0 | 0 | 0 |
| 525 | `T_BAS_IMAGEPAGEVIEW` | T_BAS_IMAGEPAGEVIEW(图片轮播) | 8 | 0 | 0 | 0 |
| 526 | `T_BAS_IMAGEPAGEVIEW_L` | T_BAS_IMAGEPAGEVIEW_L(图片轮播多语言) | 4 | 0 | 0 | 0 |
| 527 | `T_BAS_IMPORTANTNOTICE` | T_BAS_IMPORTANTNOTICE(重要公告表) | 12 | 0 | 0 | 0 |
| 528 | `T_BAS_IMPORTFIELDDESCRIPTION` | T_BAS_IMPORTFIELDDESCRIPTION(Cloud升级引入引出字段来源表) | 10 | 0 | 0 | 0 |
| 529 | `T_BAS_IMPORTTABLEDESCRIPTION` | T_BAS_IMPORTTABLEDESCRIPTION(Cloud升级引入引出数据来源表) | 10 | 0 | 0 | 0 |
| 530 | `T_BAS_IMPORTTEMPLATESETS` | T_BAS_IMPORTTEMPLATESETS（引入模板设置） | 5 | 0 | 0 | 0 |
| 531 | `T_BAS_IMPPROJCHECKDS` | T_BAS_IMPPROJCHECKDS(实施项目检查依赖项) | 6 | 0 | 0 | 0 |
| 532 | `T_BAS_IMPPROJCHECKPROP` | T_BAS_IMPPROJCHECKPROP(实施项目检查项属性) | 5 | 0 | 0 | 0 |
| 533 | `T_BAS_IMPPROJCHECKS` | T_BAS_IMPPROJCHECKS(实施项目检查项) | 3 | 0 | 0 | 0 |
| 534 | `T_BAS_IMPPROJECT` | T_BAS_IMPPROJECT(实施项目) | 5 | 0 | 0 | 0 |
| 535 | `T_BAS_IMPPROJECTASK` | T_BAS_IMPPROJECTASK(实施项目任务表) | 11 | 0 | 0 | 0 |
| 536 | `T_BAS_IMPPROJECTNOTICE` | T_BAS_IMPPROJECTNOTICE(实施项目说明） | 4 | 0 | 0 | 0 |
| 537 | `T_BAS_IMPPROJECT_L` | T_BAS_IMPPROJECT_L(实施项目多语言) | 4 | 0 | 0 | 0 |
| 538 | `T_BAS_INDUSTRY` | T_BAS_INDUSTRY(行业领域信息表) | 10 | 0 | 0 | 0 |
| 539 | `T_BAS_INDUSTRY_L` | T_BAS_INDUSTRY_L(行业领域信息多语言表) | 5 | 0 | 0 | 0 |
| 540 | `T_BAS_INFOCOLLECTION` | T_BAS_INFOCOLLECTION(信息收集表) | 4 | 0 | 0 | 0 |
| 541 | `T_BAS_INFOCOMREG` | T_BAS_INFOCOMREG(主控信息组件注册表) | 10 | 0 | 0 | 0 |
| 542 | `T_BAS_INFOCOMREG_L` | T_BAS_INFOCOMREG_L(主控台信息组件注册语言表) | 4 | 0 | 0 | 0 |
| 543 | `T_BAS_INFORECEIVERRECORD` | T_BAS_INFORECEIVERRECORD(资讯接收用户记录表) | 4 | 0 | 0 | 0 |
| 544 | `T_BAS_INFORMATIONFACTOR` | T_BAS_INFORMATIONFACTOR(云短信编码信息) | 2 | 0 | 0 | 0 |
| 545 | `T_BAS_INFORMATIONFACTORCONCLE` | T_BAS_INFORMATIONFACTORCONCLE(云短信统计记录信息) | 2 | 0 | 0 | 0 |
| 546 | `T_BAS_INITGUIDE` | T_BAS_INITGUIDE(初始化向导状态表) | 5 | 0 | 0 | 0 |
| 547 | `T_BAS_INITGUIDEBASICDATA` | T_BAS_INITGUIDEBASICDATA(初始化向导基础资料表) | 8 | 0 | 0 | 0 |
| 548 | `T_BAS_INITGUIDEBASICDATA_L` | T_BAS_INITGUIDEBASICDATA_L(初始化向导基础资料多语言表) | 5 | 0 | 0 | 0 |
| 549 | `T_BAS_INITGUIDESTEP` | T_BAS_INITGUIDESTEP(初始化向导步骤表) | 6 | 0 | 0 | 0 |
| 550 | `T_BAS_INITIMPLSTASTICS` | T_BAS_INITIMPLSTASTICS(实施工具大数据统计表) | 6 | 0 | 0 | 0 |
| 551 | `T_BAS_INTEGRATIONPLUGIN` | T_BAS_INTEGRATIONPLUGIN(集成平台插件表) | 5 | 0 | 0 | 0 |
| 552 | `T_BAS_INTERPOSEMESINFO` | T_BAS_INTERPOSEMESINFO(云短信信息) | 4 | 0 | 0 | 0 |
| 553 | `T_BAS_INVALIDBILLCODERULE` | T_BAS_INVALIDBILLCODERULE(禁止定义编码规则业务对象表) | 2 | 0 | 0 | 0 |
| 554 | `T_BAS_IntegrateCycle` | T_BAS_IntegrateCycle（执行周期） | 9 | 0 | 0 | 0 |
| 555 | `T_BAS_IntegrateCycleForDay` | T_BAS_IntegrateCycleForDay（执行周期以天为单位） | 8 | 0 | 0 | 0 |
| 556 | `T_BAS_IntegrateCycleForMonth` | T_BAS_IntegrateCycleForMonth（监控周期以月为单位） | 7 | 0 | 0 | 0 |
| 557 | `T_BAS_IntegrateCycleForWeek` | T_BAS_IntegrateCycleForWeek(监控周期以周为单位) | 10 | 0 | 0 | 0 |
| 558 | `T_BAS_IntegrateCycle_L` | T_BAS_IntegrateCycle_L（执行周期） | 4 | 0 | 0 | 0 |
| 559 | `T_BAS_LANGTEXTTRANRECORD` | T_BAS_LANGTEXTTRANRECORD(多语言文本翻译修改记录) | 11 | 0 | 0 | 0 |
| 560 | `T_BAS_LAYOUT` | T_BAS_LAYOUT（布局表） | 13 | 0 | 0 | 0 |
| 561 | `T_BAS_LAYOUTUSER` | T_BAS_LAYOUTUSER(用户布局表) | 3 | 0 | 0 | 0 |
| 562 | `T_BAS_LAYOUT_L` | T_BAS_LAYOUT_L（布局多语言表） | 4 | 0 | 0 | 0 |
| 563 | `T_BAS_LICIMPORTRECORDING` | T_BAS_LICIMPORTRECORDING(许可引入记录) | 5 | 0 | 0 | 0 |
| 564 | `T_BAS_LIGHTAPPS` | T_BAS_LIGHTAPPS(轻应用） | 4 | 0 | 0 | 0 |
| 565 | `T_BAS_LOG` | T_BAS_LOG(操作日志表) | 9 | 0 | 0 | 0 |
| 566 | `T_BAS_MAILACCOUNT` | T_BAS_MAILACCOUNT(邮件帐户) | 13 | 0 | 0 | 0 |
| 567 | `T_BAS_MAILDEFAULTSET` | T_BAS_MAILDEFAULTSET(邮件缺省设置) 3.0 使用，5.0作废 | 6 | 0 | 0 | 0 |
| 568 | `T_BAS_MOBILEFUNCGROUP` | T_BAS_MOBILEFUNCGROUP(移动功能分组信息) | 5 | 0 | 0 | 0 |
| 569 | `T_BAS_MOBILEFUNCGROUP_L` | T_BAS_MOBILEFUNCGROUP_L(移动功能分组信息多语言表) | 4 | 0 | 0 | 0 |
| 570 | `T_BAS_MOBILEWXMENU` | T_BAS_MOBILEWXMENU(微信菜单) | 13 | 0 | 0 | 0 |
| 571 | `T_BAS_MOBUserConsole` | T_BAS_MOBUserConsole(移动工作台默认界面配置) | 8 | 0 | 0 | 0 |
| 572 | `T_BAS_MONITORINGPARAMETER` | T_BAS_MONITORINGPARAMETER(监控参数设置) | 4 | 0 | 0 | 0 |
| 573 | `T_BAS_MONITORINGPARAMETER_L` | T_BAS_MONITORINGPARAMETER_L(监控参数设置多语言) | 6 | 0 | 0 | 0 |
| 574 | `T_BAS_MONITORWARNMESSAGE` | T_BAS_MONITORWARNMESSAGE(性能监控警告信息) | 8 | 0 | 0 | 0 |
| 575 | `T_BAS_MSGSETTING2` | T_BAS_MSGSETTING（消息设置 | 3 | 0 | 0 | 0 |
| 576 | `T_BAS_MSGSETTING_L` | T_BAS_MSGSETTING_L（消息设置多语言） | 4 | 0 | 0 | 0 |
| 577 | `T_BAS_MUTEX` | T_BAS_MUTEX(网络控制功能互斥表) | 3 | 0 | 0 | 0 |
| 578 | `T_BAS_MYFAVOR` | T_BAS_MYFAVOR(我的收藏夹) | 4 | 0 | 0 | 0 |
| 579 | `T_BAS_MYFRIENDS` | T_BAS_MYFRIENDS(我的好友) | 9 | 0 | 0 | 0 |
| 580 | `T_BAS_MiroBlogUser` | T_BAS_MiroBlogUser(用户的微博账号) | 4 | 0 | 0 | 0 |
| 581 | `T_BAS_NETWORKCTRLMUTEX` | T_BAS_NETWORKCTRLMUTEX(网控互斥对象表) | 4 | 0 | 0 | 0 |
| 582 | `T_BAS_NETWORKCTRLRECORDS` | T_BAS_NETWORKCTRLRECORDS(网络控制监控记录表) | 15 | 0 | 0 | 0 |
| 583 | `T_BAS_NEWFUNCTION` | T_BAS_NEWFUNCTION(新功能导读) | 6 | 0 | 0 | 0 |
| 584 | `T_BAS_NEWFUNCTION_L` | T_BAS_NEWFUNCTION_L(新功能导读多语言) | 5 | 0 | 0 | 0 |
| 585 | `T_BAS_NUMBER` | T_BAS_NUMBER（数字表） | 1 | 0 | 0 | 0 |
| 586 | `T_BAS_OBJECTRANGE` | T_BAS_OBJECTRANGE(清理向导业务对象范围) | 6 | 0 | 0 | 0 |
| 587 | `T_BAS_OFTENFUNCSETTING` | T_BAS_OFTENFUNCSETTING(常用功能) | 7 | 0 | 0 | 0 |
| 588 | `T_BAS_OFTENFUNCSETTING_L` | T_BAS_OFTENFUNCSETTING_L(常用功能) | 5 | 0 | 0 | 0 |
| 589 | `T_BAS_ONLINEACTIONSTATISTIC` | T_BAS_ONLINEACTIONSTATISTIC(在线功能使用情况统计) | 3 | 0 | 0 | 0 |
| 590 | `T_BAS_OPERATELOG` | T_BAS_OPERATELOG(上机日志) | 15 | 0 | 0 | 0 |
| 591 | `T_BAS_OPERATELOGBK` | T_BAS_OPERATELOGBK（上机操作日志备份） | 17 | 0 | 0 | 0 |
| 592 | `T_BAS_OPERATELOGBKSUB` | T_BAS_OPERATELOGBKSUB(上机操作日志备份详情) | 5 | 0 | 0 | 0 |
| 593 | `T_BAS_OPERATELOGSUB` | T_BAS_OPERATELOGSUB(上机操作日志详情) | 3 | 0 | 0 | 0 |
| 594 | `T_BAS_OPERATELOGSUB_L` | T_BAS_OPERATELOGSUB_L(上机操作日志详情) | 7 | 0 | 0 | 0 |
| 595 | `T_BAS_OPERATIVETRACK` | T_BAS_OPERATIVETRACK（工作轨迹） | 5 | 0 | 0 | 0 |
| 596 | `T_BAS_OPERATIVETRACKMONTH` | T_BAS_OPERATIVETRACKMONTH（工作轨迹月记录） | 6 | 0 | 0 | 0 |
| 597 | `T_BAS_ORGANRANGE` | T_BAS_ORGANRANGE(清理向导数据组织范围) | 5 | 0 | 0 | 0 |
| 598 | `T_BAS_OSSCONFIG` | T_BAS_OSSCONFIG(对象存储配置表) | 5 | 0 | 0 | 0 |
| 599 | `T_BAS_OSSLOGREGISTER` | T_BAS_OSSLOGREGISTER(对象存储日志注册表) | 4 | 0 | 0 | 0 |
| 600 | `T_BAS_PADDESIGNTYPE` | T_BAS_PADDESIGNTYPE(Pad设计类型) | 3 | 0 | 0 | 0 |
| 601 | `T_BAS_PRINTINFO` | T_BAS_PRINTINFO(打印机资料) | 3 | 0 | 0 | 0 |
| 602 | `T_BAS_PRINTINFO_L` | T_BAS_PRINTINFO_L(打印机资料多语言) | 4 | 0 | 0 | 0 |
| 603 | `T_BAS_PROJECTAREA` | T_BAS_PROJECTAREA(项目相关领域) | 4 | 0 | 0 | 0 |
| 604 | `T_BAS_PROJECTORG` | T_BAS_PROJECTORG(项目相关组织) | 3 | 0 | 0 | 0 |
| 605 | `T_BAS_PUBLICACCOUNT` | T_BAS_PUBLICACCOUNT(讯通公众号) | 10 | 0 | 0 | 0 |
| 606 | `T_BAS_PUBNEEDS` | T_BAS_PUBNEEDS(企业需求发布表) | 12 | 0 | 0 | 0 |
| 607 | `T_BAS_PUBNEEDS_L` | T_BAS_PUBNEEDS_L(企业需求发布多语言表) | 6 | 0 | 0 | 0 |
| 608 | `T_BAS_QRCODE` | T_BAS_QRCODE(云之家二维码信息) | 5 | 0 | 0 | 0 |
| 609 | `T_BAS_QUICKVIEWSCHEME` | T_BAS_QUICKVIEWSCHEME(快速查看方案) | 6 | 0 | 0 | 0 |
| 610 | `T_BAS_QUICKVIEWSCHEME_L` | T_BAS_QUICKVIEWSCHEME_L(快速查看方案多语言) | 4 | 0 | 0 | 0 |
| 611 | `T_BAS_RELEASEPARAMETER` | T_BAS_RELEASEPARAMETER(发布参数) | 8 | 0 | 0 | 0 |
| 612 | `T_BAS_REPORTSETTING` | T_BAS_REPORTSETTING(月报推送设置) | 2 | 0 | 0 | 0 |
| 613 | `T_BAS_ROBOTAPPID` | T_BAS_ROBOTAPPID(应用ID-AI平台) | 5 | 0 | 0 | 0 |
| 614 | `T_BAS_ROBOTAPPID_L` | T_BAS_ROBOTAPPID_L(应用ID-AI平台) | 5 | 0 | 0 | 0 |
| 615 | `T_BAS_ROBOTKEYWORDS` | T_BAS_ROBOTKEYWORDS(关键字-智能机器人) | 10 | 0 | 0 | 0 |
| 616 | `T_BAS_ROBOTKEYWORDS_L` | T_BAS_ROBOTKEYWORDS_L(关键字-智能机器人多语言) | 4 | 0 | 0 | 0 |
| 617 | `T_BAS_ROBOTMSGTASK` | T_BAS_ROBOTMSGTASK(消息任务-智能机器人) | 8 | 0 | 0 | 0 |
| 618 | `T_BAS_ROBOTSERVICES` | T_BAS_ROBOTSERVICES(关键字服务-智能机器人) | 2 | 0 | 0 | 0 |
| 619 | `T_BAS_ROBOTSERVICES_L` | T_BAS_ROBOTSERVICES_L(关键字服务-智能机器人多语言) | 5 | 0 | 0 | 0 |
| 620 | `T_BAS_ROLEBUSINESSCHARTREF` | T_BAS_ROLEBUSINESSCHARTREF(角色-业务图表关系表) | 3 | 0 | 0 | 0 |
| 621 | `T_BAS_SCHEDULEINFOLOG` | T_BAS_SCHEDULEINFOLOG（执行情况日志表） | 5 | 0 | 0 | 0 |
| 622 | `T_BAS_SENDINFO` | T_BAS_SENDINFO(用户行为分析发送信息表) | 4 | 0 | 0 | 0 |
| 623 | `T_BAS_SENDMAILTEMPLATE` | T_BAS_SENDMAILTEMPLATE(发送邮件模板) | 10 | 0 | 0 | 0 |
| 624 | `T_BAS_SMSSENDINFO` | T_BAS_SMSSENDINFO(短信发送信息) | 12 | 0 | 0 | 0 |
| 625 | `T_BAS_SMSSENDLOG` | T_BAS_SMSSENDLOG(短信发送异常信息) | 12 | 0 | 0 | 0 |
| 626 | `T_BAS_SQLTIMECOST` | T_BAS_SQLTIMECOST(SQL语句的执行时间) | 4 | 0 | 0 | 0 |
| 627 | `T_BAS_SQLTIMECOSTCONFIG` | T_BAS_SQLTIMECOSTCONFIG(SQL耗时配置表) | 5 | 0 | 0 | 0 |
| 628 | `T_BAS_STCUSERPROCESS` | T_BAS_STCUSERPROCESS（用户完成的流程统计） | 5 | 0 | 0 | 0 |
| 629 | `T_BAS_STDAPPMENUGROUP` | T_BAS_STDAPPMENUGROUP(H5业务应用分组表) | 4 | 0 | 0 | 0 |
| 630 | `T_BAS_STDAPPMENUGROUP_L` | T_BAS_STDAPPMENUGROUP_L(H5业务应用布局多语言表) | 4 | 0 | 0 | 0 |
| 631 | `T_BAS_STDAPPMENULAYOUT` | T_BAS_STDAPPMENULAYOUT(H5业务应用布局表) | 5 | 0 | 0 | 0 |
| 632 | `T_BAS_STDAPPTODOLISTCARD` | T_BAS_STDAPPTODOLISTCARD(H5业务应用待办事项表) | 6 | 0 | 0 | 0 |
| 633 | `T_BAS_SYSPARAMDCCTRL` | T_BAS_SYSPARAMDCCTRL（系统参数字段，管理中心控制） | 3 | 0 | 0 | 0 |
| 634 | `T_BAS_SYSPARAMETER` | T_BAS_SYSPARAMETER(系统参数) | 6 | 0 | 0 | 0 |
| 635 | `T_BAS_SYSTEMPROFILE` | T_BAS_SYSTEMPROFILE(系统参数) | 7 | 0 | 0 | 0 |
| 636 | `T_BAS_StartIntegrateBill` | T_BAS_StartIntegrateBill(启用集成单据) | 6 | 0 | 0 | 0 |
| 637 | `T_BAS_StartIntegrateBill_L` | T_BAS_StartIntegrateBill_L(启用集成单据) | 4 | 0 | 0 | 0 |
| 638 | `T_BAS_StartIntegrateFields` | T_BAS_StartIntegrateFields(启用集成单据字段) | 4 | 0 | 0 | 0 |
| 639 | `T_BAS_StartIntegrateFields_L` | T_BAS_StartIntegrateFields_L(启用集成单据字段) | 5 | 0 | 0 | 0 |
| 640 | `T_BAS_TEMPORARYTABLENAME` | T_BAS_TEMPORARYTABLENAME(临时表管理表) | 5 | 0 | 0 | 0 |
| 641 | `T_BAS_TENANT` | T_BAS_TENANT(租户信息) | 8 | 0 | 0 | 0 |
| 642 | `T_BAS_TENANT_L` | T_BAS_TENANT_L(租户信息多语言) | 5 | 0 | 0 | 0 |
| 643 | `T_BAS_Thumbnail` | T_BAS_Thumbnail(图片缩略图) | 7 | 0 | 0 | 0 |
| 644 | `T_BAS_UIPATTERNSTATISTIC` | T_BAS_UIPATTERNSTATISTIC(用户界面模式统计) | 6 | 0 | 0 | 0 |
| 645 | `T_BAS_UNITTESTDETAIL` | T_BAS_UNITTESTDETAIL(单元测试发布的明细数据) | 13 | 0 | 0 | 0 |
| 646 | `T_BAS_UNITTESTDETAIL_L` | T_BAS_UNITTESTDETAIL_L(测试发布明细多语言) | 4 | 0 | 0 | 0 |
| 647 | `T_BAS_UNITTESTINV` | T_BAS_UNITTESTINV(单元测试环境) | 5 | 0 | 0 | 0 |
| 648 | `T_BAS_UNITTESTRESULT` | T_BAS_UNITTESTRESULT(保存单元测试结果) | 6 | 0 | 0 | 0 |
| 649 | `T_BAS_UNITTESTRESULTDETAIL` | T_BAS_UNITTESTRESULTDETAIL(单元测试结果明细) | 9 | 0 | 0 | 0 |
| 650 | `T_BAS_UPLOADDATACONFIG` | T_BAS_UPLOADDATACONFIG(销售快报数据上传配置项) | 9 | 0 | 0 | 0 |
| 651 | `T_BAS_USERBEHAVIORPLAN` | T_BAS_USERBEHAVIORPLAN(用户体验计划) | 3 | 0 | 0 | 0 |
| 652 | `T_BAS_USEREXPERIENCE` | T_BAS_USEREXPERIENCE(功能运行时长监测表) | 11 | 0 | 0 | 0 |
| 653 | `T_BAS_USEREXPERIENCEFORSEND` | T_BAS_USEREXPERIENCEFORSEND(功能运行时长发送表) | 10 | 0 | 0 | 0 |
| 654 | `T_BAS_USERLOGINMONTH` | T_BAS_USERLOGINMONTH(用户登陆情况月报) | 8 | 0 | 0 | 0 |
| 655 | `T_BAS_USERLOGINRECORD` | T_BAS_USERLOGINRECORD(用户登录记录信息) | 10 | 0 | 0 | 0 |
| 656 | `T_BAS_USERLOGINSTATISTICS` | T_BAS_USERLOGINSTATISTICS(用户每日登陆情况统计) | 6 | 0 | 0 | 0 |
| 657 | `T_BAS_USERLOGINTOP` | T_BAS_USERLOGINTOP(用户每日登陆最早TOP) | 3 | 0 | 0 | 0 |
| 658 | `T_BAS_USERPARAMETER` | T_BAS_USERPARAMETER(用户参数) | 5 | 0 | 0 | 0 |
| 659 | `T_BAS_USERSENDINFO` | T_BAS_USERSENDINFO(用户行为发送结果表) | 3 | 0 | 0 | 0 |
| 660 | `T_BAS_ViewList` | T_BAS_ViewList(视图查询) | 4 | 0 | 0 | 0 |
| 661 | `T_BAS_ViewList_L` | T_BAS_ViewList_L(视图查询多语言) | 4 | 0 | 0 | 0 |
| 662 | `T_BAS_WARNAPPSETTINGFIELD_L` | T_BAS_WARNAPPSETTINGFIELD_L(轻应汇总消息设置汇总字段表多语言) | 4 | 0 | 0 | 0 |
| 663 | `T_BAS_WARNAPPUSERSETSTATUS` | T_BAS_WARNAPPUSERSETSTATUS(业务监控轻应用启用状态记录表) | 6 | 0 | 0 | 0 |
| 664 | `T_BAS_WARNCONDITION` | T_BAS_WARNCONDITION（预警条件） | 4 | 0 | 0 | 0 |
| 665 | `T_BAS_WARNCYCLE_L` | T_BAS_WARNCYCLE_L(预警周期多语言表) | 5 | 0 | 0 | 0 |
| 666 | `T_BAS_WARNEXECUTEDETAIL` | T_BAS_WARNEXECUTEDETAIL(预警执行情况详细) | 14 | 0 | 0 | 0 |
| 667 | `T_BAS_WARNEXECUTEDETAILBK` | T_BAS_WARNEXECUTEDETAILBK(预警执行情况详细历史表) | 14 | 0 | 0 | 0 |
| 668 | `T_BAS_WARNEXECUTEDETAILBK_L` | T_BAS_WARNEXECUTEDETAILBK_L(监控执行明细备份多语言) | 6 | 0 | 0 | 0 |
| 669 | `T_BAS_WARNEXECUTEDETAIL_L` | T_BAS_WARNEXECUTEDETAIL_L(监控执行明细多语言) | 6 | 0 | 0 | 0 |
| 670 | `T_BAS_WARNEXECUTERESULT` | T_BAS_WARNEXECUTERESULT(预警执行情况) | 12 | 0 | 0 | 0 |
| 671 | `T_BAS_WARNEXECUTERESULTBK` | T_BAS_WARNEXECUTERESULTBK(预警执行情况历史表) | 12 | 0 | 0 | 0 |
| 672 | `T_BAS_WARNEXECUTERESULTBK_L` | T_BAS_WARNEXECUTERESULTBK_L(监控方案执行结果备份多语言) | 5 | 0 | 0 | 0 |
| 673 | `T_BAS_WARNEXECUTERESULT_L` | T_BAS_WARNEXECUTERESULT_L(监控方案执行结果多语言) | 5 | 0 | 0 | 0 |
| 674 | `T_BAS_WARNINSIDEMESSAGE` | T_BAS_WARNINSIDEMESSAGE(预警明细消息) | 8 | 0 | 0 | 0 |
| 675 | `T_BAS_WARNINSIDEMESSAGE_L` | T_BAS_WARNINSIDEMESSAGE_L(预警明细消息多语言) | 5 | 0 | 0 | 0 |
| 676 | `T_BAS_WARNMERGEMESSAGE` | T_BAS_WARNMERGEMESSAGE(预警合并消息) | 9 | 0 | 0 | 0 |
| 677 | `T_BAS_WARNMERGEMESSAGE_L` | T_BAS_WARNMERGEMESSAGE_L(预警合并消息多语言) | 4 | 0 | 0 | 0 |
| 678 | `T_BAS_WARNMESSAGESET` | T_BAS_WARNMESSAGESET(预警消息设置) | 10 | 0 | 0 | 0 |
| 679 | `T_BAS_WARNMESSAGESET_L` | T_BAS_WARNMESSAGESET_L（预警消息设置多语言） | 7 | 0 | 0 | 0 |
| 680 | `T_BAS_WARNMOBILEMESSAGE` | T_BAS_WARNMOBILEMESSAGE(预警移动明细消息) | 4 | 0 | 0 | 0 |
| 681 | `T_BAS_WARNSOLUTION` | T_BAS_WARNSOLUTION(预警方案) | 16 | 0 | 0 | 0 |
| 682 | `T_BAS_WARNSOLUTION_L` | T_BAS_WARNSOLUTION_L(预警方案多语言表) | 4 | 0 | 0 | 0 |
| 683 | `T_BAS_WARNUSERMESSAGE` | T_BAS_WARNUSERMESSAGE（业务预警用户消息） | 5 | 0 | 0 | 0 |
| 684 | `T_BAS_WISESOLUTION` | T_BAS_WISESOLUTION（Wise同步方案） | 5 | 0 | 0 | 0 |
| 685 | `T_BAS_WISESOLUTIONBDENTRY` | T_BAS_WISESOLUTIONBDENTRY（Wise同步方案基础资料分录） | 4 | 0 | 0 | 0 |
| 686 | `T_BAS_WISESOLUTIONBILLENTRY` | T_BAS_WISESOLUTIONBILLENTRY（Wise同步方案单据分录） | 4 | 0 | 0 | 0 |
| 687 | `T_BAS_WISESOLUTION_L` | T_BAS_WISESOLUTION_L（Wise同步方案多语言表） | 4 | 0 | 0 | 0 |
| 688 | `T_BAS_WXMenuSuite` | T_BAS_WXMenuSuite(微信菜单套件－单据头) | 8 | 0 | 0 | 0 |
| 689 | `T_BAS_WXMenuSuiteEntry` | T_BAS_WXMenuSuiteEntry(微信菜单套件－单据体) | 4 | 0 | 0 | 0 |
| 690 | `T_BAS_WXMenuSuiteNode` | T_BAS_WXMenuSuiteNode(微信菜单套件节点) | 7 | 0 | 0 | 0 |
| 691 | `T_BAS_WXMenuSuiteSubEntry` | T_BAS_WXMenuSuiteSubEntry(微信菜单套件－子单据体) | 4 | 0 | 0 | 0 |
| 692 | `T_BAS_WXMenuSuite_L` | T_BAS_WXMenuSuite_L(微信菜单套件－单据头多语言表) | 4 | 0 | 0 | 0 |
| 693 | `T_BAS_WXuserMap` | T_BAS_WXuserMap(微信用户映射表) | 5 | 0 | 0 | 0 |
| 694 | `T_BAS_YEARLYREPORT` | T_BAS_YEARLYREPORT(年度报告) | 14 | 0 | 0 | 0 |
| 695 | `T_BAS_YEARLYREPORTFORMS` | T_BAS_YEARLYREPORTFORMS(年度报告单据统计) | 4 | 0 | 0 | 0 |
| 696 | `T_BAS_YEARLYREPORTKEYWORD` | T_BAS_YEARLYREPORTKEYWORD(年报关键词) | 3 | 0 | 0 | 0 |
| 697 | `T_BAS_YUNZHIJIAERRORLOG` | T_BAS_YUNZHIJIAERRORLOG(云之家消息发送异常表) | 9 | 0 | 0 | 0 |
| 698 | `T_BAS_YUNZHIJIAERRORLOGENTITY` | T_BAS_YUNZHIJIAERRORLOGENTITY(云之家消息发送异常单据体) | 5 | 0 | 0 | 0 |
| 699 | `T_BAS_YUNZHIJIALOG` | T_BAS_YUNZHIJIALOG(云之家消息日志) | 10 | 0 | 0 | 0 |
| 700 | `T_BD_CUSTINFO` | T_BD_CUSTINFO(客户信息) | 2 | 0 | 0 | 0 |
| 701 | `T_BD_FLEXITEM` | T_BD_FLEXITEM(核算维度纵表) | 3 | 0 | 0 | 0 |
| 702 | `T_BD_FLEXITEMDETAILV` | T_BD_FLEXITEMDETAILV(核算维度数据表) | 9 | 0 | 0 | 0 |
| 703 | `T_BD_FLEXITEMPROPERTY` | T_BD_FLEXITEMPROPERTY(自定义维度) | 25 | 0 | 0 | 0 |
| 704 | `T_BD_FLEXITEMPROPERTY_L` | T_BD_FLEXITEMPROPERTY_L(自定义维度多语言) | 5 | 0 | 0 | 0 |
| 705 | `T_BD_FLEXSITEMDETAILV` | T_BD_FLEXSITEMDETAILV(辅助属性数据表) | 2 | 0 | 0 | 0 |
| 706 | `T_BD_LANGUAGE` | T_BD_LANGUAGE(系统支持语言) | 16 | 0 | 0 | 0 |
| 707 | `T_BD_LANGUAGE_L` | T_BD_LANGUAGE_L(系统支持语言多语言表) | 5 | 0 | 0 | 0 |
| 708 | `T_BD_PRODUCTMODEL` | T_BD_PRODUCTMODEL(许可) | 6 | 0 | 0 | 0 |
| 709 | `T_BD_PRODUCTMODELRULES` | T_BD_PRODUCTMODELRULES（授权规则定义） | 12 | 0 | 0 | 0 |
| 710 | `T_BD_REGIONALSETTINGS` | T_BD_REGIONALSETTINGS（区域） | 28 | 0 | 0 | 0 |
| 711 | `T_BD_REGIONALSETTINGS_L` | T_BD_REGIONALSETTINGS_L(区域多语言) | 5 | 0 | 0 | 0 |
| 712 | `T_BD_TIMEZONES` | T_BD_TIMEZONES（时区） | 15 | 0 | 0 | 0 |
| 713 | `T_BD_TIMEZONES_L` | T_BD_TIMEZONES_L(时区多语言) | 5 | 0 | 0 | 0 |
| 714 | `T_BF_ARCHIVEFILES` | T_BF_ARCHIVEFILES (业务流程数据文件) | 5 | 0 | 0 | 0 |
| 715 | `T_BF_INSTAMOUNTBACKUP` | T_BF_INSTAMOUNTBACKUP (流程携带归档表) | 7 | 0 | 0 | 0 |
| 716 | `T_BF_INSTANCESNAP` | t_BF_InstanceSnap(业务流程跟踪快照表) | 5 | 0 | 0 | 0 |
| 717 | `T_BF_INSTANCESNAPHIS` | t_BF_InstanceSnapHis(业务流程跟踪快照表-历史) | 7 | 0 | 0 | 0 |
| 718 | `T_BF_INSTARCHIVELOG` | T_BF_INSTARCHIVELOG (业务流程另存日志) | 5 | 0 | 0 | 0 |
| 719 | `T_BF_INSTBACKUP` | T_BF_INSTBACKUP (流程归档表) | 10 | 0 | 0 | 0 |
| 720 | `T_BF_INSTENTRYBACKUP` | T_BF_INSTENTRYBACKUP (流程路线归档表) | 12 | 0 | 0 | 0 |
| 721 | `T_BF_InstanceTrack` | t_bf_InstanceTrack(业务流程追踪表) | 44 | 0 | 0 | 0 |
| 722 | `T_BF_MYFAVOURITE` | t_BF_MyFavourite(我的收藏) | 4 | 0 | 0 | 0 |
| 723 | `T_BF_SNAPBACKUP` | T_BF_SNAPBACKUP (快照归档表) | 7 | 0 | 0 | 0 |
| 724 | `T_BF_SNAPBACKUP2` | T_BF_SNAPBACKUP (快照归档表)2 | 8 | 0 | 0 | 0 |
| 725 | `T_BF_SnapBU_RValue` | T_BF_SnapBU_RValue(反写数据) | 5 | 0 | 0 | 0 |
| 726 | `T_BF_SnapHis_RValue` | T_BF_SnapHis_RValue(反写数据) | 5 | 0 | 0 | 0 |
| 727 | `T_BF_Snap_RValue` | T_BF_Snap_RValue(反写数据) | 5 | 0 | 0 | 0 |
| 728 | `T_BF_TABLEDEFINE` | t_bf_TableDefine(单据表格定义) | 5 | 0 | 0 | 0 |
| 729 | `T_BF_TrackBackUpLog` | t_bf_TrackBackUpLog(业务流程跟踪归档记录) | 2 | 0 | 0 | 0 |
| 730 | `T_BOS_APPSERVER` | T_BOS_APPSERVER(站点服务器表) | 10 | 0 | 0 | 0 |
| 731 | `T_BOS_BACKAPPTASK` | T_BOS_BACKAPPTASK（后台服务任务） | 11 | 0 | 0 | 0 |
| 732 | `T_BOS_BIZTIPS` | T_BOS_BIZTIPS(业务提示语主表) | 22 | 0 | 0 | 0 |
| 733 | `T_BOS_BIZTIPS_ENTRY` | T_BOS_BIZTIPS_ENTRY(业务提示语明细) | 3 | 0 | 0 | 0 |
| 734 | `T_BOS_BIZTIPS_ENTRY_L` | T_BOS_BIZTIPS_ENTRY_L(业务提示语明细多语言) | 5 | 0 | 0 | 0 |
| 735 | `T_BOS_BIZTIPS_INVE` | T_BOS_BIZTIPS_INVE(业务提示语调查表) | 15 | 0 | 0 | 0 |
| 736 | `T_BOS_BIZTIPS_L` | T_BOS_BIZTIPS_L(业务提示语主表多语言) | 5 | 0 | 0 | 0 |
| 737 | `T_BOS_COMPUTETASK` | T_BOS_COMPUTETASK（计算任务） | 11 | 0 | 0 | 0 |
| 738 | `T_BOS_CUSTOMPACKAGE` | T_BOS_CUSTOMPACKAGE(用户自定义部署包) | 3 | 0 | 0 | 0 |
| 739 | `T_BOS_CUSTOMPACKAGE_L` | T_BOS_CUSTOMPACKAGE_L(用户自定义扩展包多语言表) | 4 | 0 | 0 | 0 |
| 740 | `T_BOS_DependentPackage` | T_BOS_DependentPackage(依赖包) | 3 | 0 | 0 | 0 |
| 741 | `T_BOS_DevReport` | T_BOS_DevReport | 9 | 0 | 0 | 0 |
| 742 | `T_BOS_DevReportDSRelation` | T_BOS_DevReportDSRelation | 6 | 0 | 0 | 0 |
| 743 | `T_BOS_DevReportDataSource` | T_BOS_DevReportDataSource | 6 | 0 | 0 | 0 |
| 744 | `T_BOS_DevReport_L` | T_BOS_DevReport_L | 4 | 0 | 0 | 0 |
| 745 | `T_BOS_ExclusivePackage` | T_BOS_ExclusivePackage(互斥包) | 3 | 0 | 0 | 0 |
| 746 | `T_BOS_Expenses` | T_BOS_Expenses(费用支出) | 10 | 0 | 0 | 0 |
| 747 | `T_BOS_H5LINKSCONFIG` | T_BOS_H5LINKSCONFIG(H5链接卡片配置) | 9 | 0 | 0 | 0 |
| 748 | `T_BOS_H5LINKSCONFIG_L` | T_BOS_H5LINKSCONFIG_L(H5链接卡片配置多语言) | 4 | 0 | 0 | 0 |
| 749 | `T_BOS_ISV` | T_BOS_ISV(开发商) | 5 | 0 | 0 | 0 |
| 750 | `T_BOS_ISV_l` | T_BOS_ISV_l(ISV多语言表) | 5 | 0 | 0 | 0 |
| 751 | `T_BOS_InstalledPackage` | T_BOS_InstalledPackage(已经启用的包) | 3 | 0 | 0 | 0 |
| 752 | `T_BOS_METADATAMANAGER` | T_BOS_METADATAMANAGER(元数据管理) | 3 | 0 | 0 | 0 |
| 753 | `T_BOS_PRDPKGLOG` | T_BOS_PRDPKGLOG(安装包执行日志) | 7 | 0 | 0 | 0 |
| 754 | `T_BOS_PRDPKGLOGDETAIL` | T_BOS_PRDPKGLOGDETAIL(安装包执行明细日志) | 5 | 0 | 0 | 0 |
| 755 | `T_BOS_PRINTTASK` | T_BOS_PRINTTASK（后台打印任务） | 16 | 0 | 0 | 0 |
| 756 | `T_BOS_PRINTTASKENTRY` | T_BOS_PRINTTASKENTRY（后台打印任务数据包） | 4 | 0 | 0 | 0 |
| 757 | `T_BOS_Package` | T_BOS_Package(包) | 18 | 0 | 0 | 0 |
| 758 | `T_BOS_PackageVersionPolicy` | T_BOS_PackageVersionPolicy(包版本策略) | 4 | 0 | 0 | 0 |
| 759 | `T_BOS_Package_l` | T_BOS_Package_l（包多语言表） | 5 | 0 | 0 | 0 |
| 760 | `T_BOS_RESSUBSYSTEM` | T_BOS_RESSUBSYSTEM(多语言子系统) | 9 | 0 | 0 | 0 |
| 761 | `T_BOS_SUBSYSSUGGFUNS` | T_BOS_SUBSYSSUGGFUNS(子系统建议功能) | 5 | 0 | 0 | 0 |
| 762 | `T_CLOUDERPMESSAGE` | T_CLOUDERPMESSAGE(金蝶公有云消息) | 22 | 0 | 0 | 0 |
| 763 | `T_KDS_AutoCreateRptLog` | T_KDS_AutoCreateRptLog(报表自动生成日志) | 8 | 0 | 0 | 0 |
| 764 | `T_KDS_DynamicRange` | T_KDS_DynamicRange(报表动态罗列区块) | 4 | 0 | 0 | 0 |
| 765 | `T_KDS_ItemInRpt` | T_KDS_ItemInRpt(报表项目数据关系) | 3 | 0 | 0 | 0 |
| 766 | `T_KDS_KPI` | T_KDS_KPI(KPI取数参数方案 - KPI指标分录行 ) | 5 | 0 | 0 | 0 |
| 767 | `T_KDS_KPIDefinition` | T_KDS_KPIDefinition（KPI指标定义） | 16 | 0 | 0 | 0 |
| 768 | `T_KDS_KPIDefinition_L` | T_KDS_KPIDefinition_L(KPI指标定义多语言) | 5 | 0 | 0 | 0 |
| 769 | `T_KDS_KPIPERMISSION` | T_KDS_KPIPERMISSION(KPI数据授权) | 11 | 0 | 0 | 0 |
| 770 | `T_KDS_KPIPERMISSIONENTRY` | T_KDS_KPIPERMISSIONENTRY(KPI数据授权 - KPI指标分录行) | 6 | 0 | 0 | 0 |
| 771 | `T_KDS_KPIPERMISSIONROLE` | T_KDS_KPIPERMISSIONROLE(KPI数据授权 - 角色分录行) | 4 | 0 | 0 | 0 |
| 772 | `T_KDS_KPIPERMISSION_L` | T_KDS_KPIPERMISSION_L(KPI数据授权多语言) | 5 | 0 | 0 | 0 |
| 773 | `T_KDS_KPIParam` | T_KDS_KPIParam(KPI取数参数方案 - 参数分录行) | 5 | 0 | 0 | 0 |
| 774 | `T_KDS_KPIParamScheme` | T_KDS_KPIParamScheme(KPI取数参数方案) | 12 | 0 | 0 | 0 |
| 775 | `T_KDS_KPIParamScheme_L` | T_KDS_KPIParamScheme_L(KPI取数参数方案多语言表) | 5 | 0 | 0 | 0 |
| 776 | `T_KDS_KPITYPE` | T_KDS_KPITYPE(KPI指标类型) | 11 | 0 | 0 | 0 |
| 777 | `T_KDS_KPITYPE_L` | T_KDS_KPITYPE_L(KPI指标类型多语言) | 5 | 0 | 0 | 0 |
| 778 | `T_KDS_RPTLOCALE` | T_KDS_RPTLOCALE(报表客户端多语言主表) | 8 | 0 | 0 | 0 |
| 779 | `T_KDS_RPTLOCALE_L` | T_KDS_RPTLOCALE_L(报表客户端多语言从表) | 4 | 0 | 0 | 0 |
| 780 | `T_KDS_RoundBalSetting` | T_KDS_RoundBalSetting(舍位平衡设置) | 9 | 0 | 0 | 0 |
| 781 | `T_KDS_UserDataRuleMapping` | T_KDS_UserDataRuleMapping(用户数据权限) | 3 | 0 | 0 | 0 |
| 782 | `T_MDL_FORMMENUTPL` | t_mdl_formmenutpl(菜单模版) | 5 | 0 | 0 | 0 |
| 783 | `T_MDL_FORMMENUTPL_L` | t_mdl_formmenutpl_l(菜单模版多语言) | 3 | 0 | 0 | 0 |
| 784 | `T_MDL_RPTKEYWORDS` | T_MDL_RPTKEYWORDS(报表关键字列表) | 8 | 0 | 0 | 0 |
| 785 | `T_MDL_RPTKEYWORDS_L` | T_MDL_RPTKEYWORDS_L(报表关键字列表多语言) | 4 | 0 | 0 | 0 |
| 786 | `T_MDL_WEBTESTCONFIG` | T_MDL_WEBTESTCONFIG(单据测试控制) | 2 | 0 | 0 | 0 |
| 787 | `T_META_BOSREGINFO` | t_meta_bosreginfo（开发商信息） | 3 | 0 | 0 | 0 |
| 788 | `T_META_FORMBILLLIST` | t_meta_formbilllist(单据列表描述) | 2 | 0 | 0 | 0 |
| 789 | `T_META_FORMBILLLISTDETAIL` | t_meta_formbilllistdetail(单据列表描述明细) | 5 | 0 | 0 | 0 |
| 790 | `T_META_FORMENUMHIS` | t_meta_formenumhis(枚举类型回收站) | 5 | 0 | 0 | 0 |
| 791 | `T_META_FORMENUMHIS_L` | t_meta_formenumhis_l(枚举类型多语言回收站) | 4 | 0 | 0 | 0 |
| 792 | `T_META_FORMENUMITEMFORLOG_l` | T_META_FORMENUMITEMFORLOG_l(日志库枚举项) | 5 | 0 | 0 | 0 |
| 793 | `T_META_FORMENUMITEMHIS` | t_meta_formenumitemhis(枚举项回收站) | 5 | 0 | 0 | 0 |
| 794 | `T_META_FORMENUMITEMHIS_L` | t_meta_formenumitemhis_l(枚举项多语言回收站) | 4 | 0 | 0 | 0 |
| 795 | `T_META_FormMetaServicePlugIn` | T_META_FormMetaServicePlugIn(元数据插件表) | 4 | 0 | 0 | 0 |
| 796 | `T_META_NEEDTYPEBILLNAMEEX` | T_META_NEEDTYPEBILLNAMEEX(扩展名称) | 2 | 0 | 0 | 0 |
| 797 | `T_META_NEEDTYPEBILLNAMEEX_L` | T_META_NEEDTYPEBILLNAMEEX_L(扩展名称多语言) | 4 | 0 | 0 | 0 |
| 798 | `T_META_OBJECTTYPECACHE` | t_meta_objecttypecache(业务对象缓存) | 3 | 0 | 0 | 0 |
| 799 | `T_META_OBJECTTYPEFORLOG_L` | T_META_OBJECTTYPEFORLOG_L(业务对象多语言) | 4 | 0 | 0 | 0 |
| 800 | `T_META_OBJECTTYPENAMEEX` | T_META_OBJECTTYPENAMEEX(扩展名称) | 2 | 0 | 0 | 0 |
| 801 | `T_META_OBJECTTYPENAMEEX_L` | T_META_OBJECTTYPENAMEEX_L(扩展名称多语言) | 4 | 0 | 0 | 0 |
| 802 | `T_META_OBJECTTYPEREF` | T_META_OBJECTTYPEREF（业务对象引用关系表） | 4 | 0 | 0 | 0 |
| 803 | `T_META_OPERATESERVICEPLUGIN` | T_META_OPERATESERVICEPLUGIN(操作服务插件) | 5 | 0 | 0 | 0 |
| 804 | `T_META_OPERATEVALIDATOR` | T_META_OPERATEVALIDATOR(操作动态校验器) | 4 | 0 | 0 | 0 |
| 805 | `T_META_ROLECONSOLETAILREF` | T_META_ROLECONSOLETAILREF(角色明细功能关系表) | 3 | 0 | 0 | 0 |
| 806 | `T_META_SINGLEORGVISIBLE` | T_META_SINGLEORGVISIBLE（记录单据组织下，字段不可见场景） | 3 | 0 | 0 | 0 |
| 807 | `T_META_SUBSYSTEMFORLOG_L` | T_META_SUBSYSTEMFORLOG_L(日志库子系统多语言) | 5 | 0 | 0 | 0 |
| 808 | `T_MOB_BILLDEFAULTVALUE` | T_MOB_BILLDEFAULTVALUE(移动单据默认值) | 4 | 0 | 0 | 0 |
| 809 | `T_MOB_COMMODITY` | T_MOB_COMMODITY(商品基础资料) | 9 | 0 | 0 | 0 |
| 810 | `T_MOB_COMMODITY_L` | T_MOB_COMMODITY_L(商品基础资料多语言表) | 4 | 0 | 0 | 0 |
| 811 | `T_MOB_CUSTF8LIST` | T_MOB_CUSTF8LIST(移动平台基础资料自定义) | 5 | 0 | 0 | 0 |
| 812 | `T_MOB_DDUserMap` | T_MOB_DDUserMap(钉钉用户映射) | 5 | 0 | 0 | 0 |
| 813 | `T_MOB_KDWEIBOMENU` | T_MOB_KDWEIBOMENU(云之家菜单) | 13 | 0 | 0 | 0 |
| 814 | `T_MOB_OPENUSERMAP` | T_MOB_OPENUSERMAP(第三方用户映射) | 5 | 0 | 0 | 0 |
| 815 | `T_MOB_PUBSSB` | T_MOB_PUBSSB(云之家公共号推送接收人) | 3 | 0 | 0 | 0 |
| 816 | `T_MOB_PrintFormat` | T_MOB_PrintFormat(移动打印格式模板) | 22 | 0 | 0 | 0 |
| 817 | `T_MOB_PrintFormatColEntry` | T_MOB_PrintFormatColEntry(移动打印格式模板-Col分录) | 6 | 0 | 0 | 0 |
| 818 | `T_MOB_PrintFormatHFEntry` | T_MOB_PrintFormatHFEntry(移动打印格式模板-HF分录) | 12 | 0 | 0 | 0 |
| 819 | `T_MOB_PrintFormat_L` | T_MOB_PrintFormat_L(移动打印格式模板多语言表) | 5 | 0 | 0 | 0 |
| 820 | `T_MOB_ShoppingCartData` | T_MOB_ShoppingCartData(商品购物车数据) | 7 | 0 | 0 | 0 |
| 821 | `T_ORG_ACCTSYSDETAIL_L` | t_org_acctsysdetail_l(会计核算体系下级组织多语言) | 4 | 0 | 0 | 0 |
| 822 | `T_ORG_ACCTSYSENTRY_L` | t_org_acctsysentry_l(会计核算体系会计主体多语言) | 5 | 0 | 0 | 0 |
| 823 | `T_ORG_ALLOCATERESULT` | T_ORG_ALLOCATERESULT（分配日志结果） | 7 | 0 | 0 | 0 |
| 824 | `T_ORG_AUTOALLOCATEPLAN` | T_ORG_AUTOALLOCATEPLAN (自动分配计划) | 4 | 0 | 0 | 0 |
| 825 | `T_ORG_AUTOALLOCATEPLAN_L` | T_ORG_AUTOALLOCATEPLAN_L (自动分配计划多语言) | 4 | 0 | 0 | 0 |
| 826 | `T_ORG_AUTOALLOCINFO` | T_ORG_AUTOALLOCINFO (自动分配) | 7 | 0 | 0 | 0 |
| 827 | `T_ORG_AUTOALLOCLOGDETAIL` | T_ORG_AUTOALLOCLOGDETAIL (自动分配执行详情) | 6 | 0 | 0 | 0 |
| 828 | `T_ORG_AUTOALLOCLOGDETAIL_BK` | T_ORG_AUTOALLOCLOGDETAIL_BK (自动分配执行详情备份) | 6 | 0 | 0 | 0 |
| 829 | `T_ORG_AUTOALLOCLOGDETAIL_BK_L` | T_ORG_AUTOALLOCLOGDETAIL_BK_L(自动分配执行详情备份多语言) | 6 | 0 | 0 | 0 |
| 830 | `T_ORG_AUTOALLOCLOGDETAIL_L` | T_ORG_AUTOALLOCLOGDETAIL_L(执行情况详情多语言) | 6 | 0 | 0 | 0 |
| 831 | `T_ORG_AUTOALLOCLOGINFO` | T_ORG_AUTOALLOCLOGINFO(自动分配执行情况) | 9 | 0 | 0 | 0 |
| 832 | `T_ORG_AUTOALLOCLOGINFO_BK` | T_ORG_AUTOALLOCLOGINFO_BK (自动执行分配情况备份) | 9 | 0 | 0 | 0 |
| 833 | `T_ORG_AUTOALLOCLOGINFO_BK_L` | T_ORG_AUTOALLOCLOGINFO_BK_L（自动分配执行情况备份多语言） | 6 | 0 | 0 | 0 |
| 834 | `T_ORG_AUTOALLOCLOGINFO_L` | T_ORG_AUTOALLOCLOGINFO_L(自动分配执行情况多语言) | 6 | 0 | 0 | 0 |
| 835 | `T_ORG_AUTOALLOCSCHEME` | T_ORG_AUTOALLOCSCHEME(自动分配方案) | 8 | 0 | 0 | 0 |
| 836 | `T_ORG_AUTOALLOCSCHEME_L` | T_ORG_AUTOALLOCSCHEME_L(自动分配方案多语言) | 4 | 0 | 0 | 0 |
| 837 | `T_ORG_BASEALLOCATESEQ` | T_ORG_BASEALLOCATESEQ (自动分配计划顺序) | 5 | 0 | 0 | 0 |
| 838 | `T_ORG_BDCTRLPROPCONSTRAIN` | T_ORG_BDCTRLPROPCONSTRAIN(基础资料控制策略之约束表) | 7 | 0 | 0 | 0 |
| 839 | `T_ORG_BDORGCHANGE` | T_ORG_BDORGCHANGE(基础资料组织变更) | 7 | 0 | 0 | 0 |
| 840 | `T_ORG_BDORGCHANGE_L` | T_ORG_BDORGCHANGE_L(基础资料组织变更多语言) | 4 | 0 | 0 | 0 |
| 841 | `T_ORG_BILLCHANGEENTITY` | T_ORG_BILLCHANGEENTITY(业务单据组织变更之变更数据) | 9 | 0 | 0 | 0 |
| 842 | `T_ORG_BILLCHANGESUBENTITY` | T_ORG_BILLCHANGESUBENTITY(基础资料组织变更之变更数据子表) | 3 | 0 | 0 | 0 |
| 843 | `T_ORG_BILLCTRLFIELDENTITY` | T_ORG_BILLCTRLFIELDENTITY(业务单据组织变更之受控字段) | 7 | 0 | 0 | 0 |
| 844 | `T_ORG_BILLCTRLFIELDREF` | T_ORG_BILLCTRLFIELDREF(业务单据组织变更之受控字段关系表) | 4 | 0 | 0 | 0 |
| 845 | `T_ORG_BILLORGCHANGE` | T_ORG_BILLORGCHANGE(业务单据组织变更) | 9 | 0 | 0 | 0 |
| 846 | `T_ORG_BILLORGCHANGE_L` | T_ORG_BILLORGCHANGE_L(业务单据组织变更多语言) | 4 | 0 | 0 | 0 |
| 847 | `T_ORG_BIZRELATION_L` | T_ORG_BIZRELATION_L(组织业务关系多语言) | 5 | 0 | 0 | 0 |
| 848 | `T_ORG_CHANGEBDENTITY` | T_ORG_CHANGEBDENTITY(基础资料组织变更之变更数据) | 8 | 0 | 0 | 0 |
| 849 | `T_ORG_CHANGEBDENTITY_L` | T_ORG_CHANGEBDENTITY_L(基础资料组织变更之变更数据多语言) | 5 | 0 | 0 | 0 |
| 850 | `T_ORG_CHANGECHKRULE` | T_ORG_CHANGECHKRULE(变更检查规则) | 3 | 0 | 0 | 0 |
| 851 | `T_ORG_CHANGERULE` | T_ORG_CHANGERULE(检查条件) | 9 | 0 | 0 | 0 |
| 852 | `T_ORG_CHANGERULEENTRY` | T_ORG_CHANGERULEENTRY(变更检查规则之检查规则) | 12 | 0 | 0 | 0 |
| 853 | `T_ORG_CHANGERULEENTRY_L` | T_ORG_CHANGERULEENTRY_L(变更检查规则之检查规则多语言) | 4 | 0 | 0 | 0 |
| 854 | `T_ORG_CHANGERULE_L` | T_ORG_CHANGERULE_L(检查条件多语言) | 5 | 0 | 0 | 0 |
| 855 | `T_ORG_CHANGESELFRULEENTRY` | T_ORG_CHANGESELFRULEENTRY(变更检查规则之自定义规则) | 8 | 0 | 0 | 0 |
| 856 | `T_ORG_CHANGESELFRULEENTRY_L` | T_ORG_CHANGESELFRULEENTRY_L(变更检查规则之自定义规则多语言) | 4 | 0 | 0 | 0 |
| 857 | `T_ORG_CHANGESOLUTION` | T_ORG_CHANGESOLUTION(组织变更方案) | 10 | 0 | 0 | 0 |
| 858 | `T_ORG_CHANGESOLUTION_L` | T_ORG_CHANGESOLUTION_L(组织变更方案多语言) | 4 | 0 | 0 | 0 |
| 859 | `T_ORG_CHANGETYPEENTITY` | T_ORG_CHANGETYPEENTITY(组织变更方案之变更类型) | 3 | 0 | 0 | 0 |
| 860 | `T_ORG_MULTIAPPACCTPOLICY` | T_ORG_MULTIAPPACCTPOLICY(会计主体之适用会计政策) | 3 | 0 | 0 | 0 |
| 861 | `T_ORG_ORGANIZATIONSFORLOG_L` | T_ORG_ORGANIZATIONSFORLOG_L(日志库组织多语言) | 4 | 0 | 0 | 0 |
| 862 | `T_ORG_ORGENTITY` | T_ORG_ORGENTITY(变更方案之组织列表) | 4 | 0 | 0 | 0 |
| 863 | `T_ORG_PRECHANGERULEENTRY` | T_ORG_PRECHANGERULEENTRY(变更检查规则之前置检查规则) | 5 | 0 | 0 | 0 |
| 864 | `T_ORG_PRECHANGERULEENTRY_L` | T_ORG_PRECHANGERULEENTRY_L(变更检查规则之前置检查规则之多语言) | 4 | 0 | 0 | 0 |
| 865 | `T_SEC_DATARULE` | T_SEC_DATARULE(数据规则) | 6 | 0 | 0 | 0 |
| 866 | `T_SEC_DATARULEGROUP` | T_SEC_DATARULEGROUP(分组数据规则) | 4 | 0 | 0 | 0 |
| 867 | `T_SEC_DATARULE_L` | T_SEC_DATARULE_L(数据范围多语言) | 4 | 0 | 0 | 0 |
| 868 | `T_SEC_DYNAMICPASSWORD` | T_SEC_DYNAMICPASSWORD(动态密码卡) | 7 | 0 | 0 | 0 |
| 869 | `T_SEC_FIELDPERMISSIONENTRY` | T_SEC_FIELDPERMISSIONENTRY(字段权限明细表体) | 6 | 0 | 0 | 0 |
| 870 | `T_SEC_FIELDPERMISSION_L` | T_SEC_FIELDPERMISSION_L(字段权限信息多语言) | 4 | 0 | 0 | 0 |
| 871 | `T_SEC_FUNCPERBASEDATARULEENTRY` | T_SEC_FUNCPERBASEDATARULEENTRY(明细权限基础资料权限明细表) | 5 | 0 | 0 | 0 |
| 872 | `T_SEC_FUNCPERMISSIONDATA` | T_SEC_FUNCPERMISSIONDATA(功能权限数据) | 6 | 0 | 0 | 0 |
| 873 | `T_SEC_FUNCPERMISSIONENTRY` | T_SEC_FUNCPERMISSIONENTRY(功能权限明细表体) | 5 | 0 | 0 | 0 |
| 874 | `T_SEC_FUNCPERMISSION_L` | T_SEC_FUNCPERMISSION_L(功能权限多语言表) | 4 | 0 | 0 | 0 |
| 875 | `T_SEC_GROUP` | T_SEC_GROUP（分组） | 4 | 0 | 0 | 0 |
| 876 | `T_SEC_LOGINAUTHCERTIFICATE` | T_SEC_LOGINAUTHCERTIFICATE(登陆验证正式) | 6 | 0 | 0 | 0 |
| 877 | `T_SEC_LOGINOAUTHACCESSTOKEN` | T_SEC_LOGINOAUTHACCESSTOKEN(OAuth2.0接口信息) | 7 | 0 | 0 | 0 |
| 878 | `T_SEC_OBJECTTYPEPERMISSION` | T_SEC_OBJECTTYPEPERMISSION(业务对象与权限对象对应表) | 8 | 0 | 0 | 0 |
| 879 | `T_SEC_PERMISSIONBATCH` | T_SEC_PERMISSIONBATCH(批量授权主表) | 8 | 0 | 0 | 0 |
| 880 | `T_SEC_PERMISSIONBATCHITEM` | T_SEC_PERMISSIONBATCHITEM(批量授权权限状态表) | 6 | 0 | 0 | 0 |
| 881 | `T_SEC_PERMISSIONBATCHITEMGRP` | T_SEC_PERMISSIONBATCHITEMGRP(批量授权权限项组状态表) | 6 | 0 | 0 | 0 |
| 882 | `T_SEC_PERMISSIONBATCHMAIN` | T_SEC_PERMISSIONBATCHMAIN批量授权对象表) | 9 | 0 | 0 | 0 |
| 883 | `T_SEC_PERMISSIONBATCHMAINGRP` | T_SEC_PERMISSIONBATCHMAINGRP(批量授权对象表_权限组) | 6 | 0 | 0 | 0 |
| 884 | `T_SEC_PERMISSIONBATCHMAINITEM` | T_SEC_PERMISSIONBATCHMAINITEM(批量授权对象表_权限项) | 6 | 0 | 0 | 0 |
| 885 | `T_SEC_PERMISSIONBATCHROLES` | T_SEC_PERMISSIONBATCHROLES(批量授权目标角色表) | 3 | 0 | 0 | 0 |
| 886 | `T_SEC_PERMISSIONITEMENTRY` | T_SEC_PERMISSIONITEMENTRY(权限项明细表体) | 3 | 0 | 0 | 0 |
| 887 | `T_SEC_PERMISSIONITEMSYN` | T_SEC_PERMISSIONITEMSYN（权限项同步跟踪表） | 5 | 0 | 0 | 0 |
| 888 | `T_SEC_PERMISSIONOBJECTENTRY` | T_SEC_PERMISSIONOBJECTENTRY(权限对象明细表体) | 3 | 0 | 0 | 0 |
| 889 | `T_SEC_PERMISSIONSCOPE` | T_SEC_PERMISSIONSCOPE(角色的授权范围表) | 3 | 0 | 0 | 0 |
| 890 | `T_SEC_PERVALIDATIONRULEENTRY` | T_SEC_PERVALIDATIONRULEENTRY(校验规则明细表体) | 4 | 0 | 0 | 0 |
| 891 | `T_SEC_REGUSER` | T_SEC_REGUSER(注册用户控制表) | 14 | 0 | 0 | 0 |
| 892 | `T_SEC_ROLEUSER` | T_SEC_ROLEUSER(角色用户关系表) | 3 | 0 | 0 | 0 |
| 893 | `T_SEC_SIMPLEPASSPORT` | T_SEC_SIMPLEPASSPORT(第三方登录授权) | 10 | 0 | 0 | 0 |
| 894 | `T_SEC_SIMPLEPASSPORT_S` | T_SEC_SIMPLEPASSPORT_S(SHR登录配置) | 11 | 0 | 0 | 0 |
| 895 | `T_SEC_SITEPERMISSION` | T_SEC_SITEPERMISSION(站点授权) | 4 | 0 | 0 | 0 |
| 896 | `T_SEC_SITEPERMISSIONDETAIL` | T_SEC_SITEPERMISSIONDETAIL(站点授权明细) | 7 | 0 | 0 | 0 |
| 897 | `T_SEC_SYSPERMISSIONINFO` | T_SEC_SYSPERMISSIONINFO(系统权限信息) | 7 | 0 | 0 | 0 |
| 898 | `T_SEC_SYSPERMISSIONINFOENTRY` | T_SEC_SYSPERMISSIONINFOENTRY(系统权限信息明细表) | 4 | 0 | 0 | 0 |
| 899 | `T_SEC_USERIDEPORT` | T_SEC_USERIDEPORT(用户ide云通行证绑定) | 5 | 0 | 0 | 0 |
| 900 | `T_SEC_USERLOCK` | T_SEC_USERLOCK(用户终端锁表) | 4 | 0 | 0 | 0 |
| 901 | `T_SEC_USERLOCKOPTION` | T_SEC_USERLOCKOPTION(用户终端锁控制表) | 5 | 0 | 0 | 0 |
| 902 | `T_SEC_USERLOCK_MACS` | T_SEC_USERLOCK_MACS(用户终端锁mac地址) | 7 | 0 | 0 | 0 |
| 903 | `T_SEC_USERLOGINSITUATION` | T_SEC_USERLOGINSITUATION(用户登录情况) | 4 | 0 | 0 | 0 |
| 904 | `T_SEC_USERONLINEHISNUMB` | T_SEC_USERONLINEHISNUMB(用户在线历史数量) | 4 | 0 | 0 | 0 |
| 905 | `T_SEC_USERPASSPORT` | T_SEC_USERPASSPORT(用户云通行证) | 5 | 0 | 0 | 0 |
| 906 | `T_SEC_USERPASSPORTACTIVATE` | T_SEC_USERPASSPORTACTIVATE(用户云通行证激活) | 2 | 0 | 0 | 0 |
| 907 | `T_SEC_USERXUNTONG` | T_SEC_USERXUNTONG(用户导入讯通) | 2 | 0 | 0 | 0 |
| 908 | `T_SEC_USER_L` | T_SEC_USER_L(用户多语言) | 4 | 0 | 0 | 0 |
| 909 | `T_SEC_VALIDATERULE` | T_SEC_VALIDATERULE(校验规则) | 5 | 0 | 0 | 0 |
| 910 | `T_SEC_VALIDATERULE_L` | T_SEC_VALIDATERULE_L(校验规则多语言) | 4 | 0 | 0 | 0 |
| 911 | `T_SEC_VALIDATIONRULES` | T_SEC_VALIDATIONRULES(校验规则) | 4 | 0 | 0 | 0 |
| 912 | `T_SEC_VALIDATIONRULES_L` | T_SEC_VALIDATIONRULES_L(校验规则多语言) | 4 | 0 | 0 | 0 |
| 913 | `T_SEC_XTUSERMAP` | T_SEC_XTUSERMAP(讯通用户映射) | 10 | 0 | 0 | 0 |
| 914 | `T_WF_ACTINSTMSG` | T_WF_ACTINSTMSG(节点实例消息表) | 5 | 0 | 0 | 0 |
| 915 | `T_WF_ACTINSTMSGHIS` | T_WF_ACTINSTMSGHIS(节点实例消息历史表) | 5 | 0 | 0 | 0 |
| 916 | `T_WF_AddsignAssignHis` | T_WF_AddsignAssignHis(加签任务历史表) | 13 | 0 | 0 | 0 |
| 917 | `T_WF_AddsignDefHis` | T_WF_AddsignDefHis(加签定义历史表) | 5 | 0 | 0 | 0 |
| 918 | `T_WF_AddsignReceiverHis` | T_WF_AddsignReceiverHis(加签接收人历史表) | 11 | 0 | 0 | 0 |
| 919 | `T_WF_AsyncSendMessage` | T_WF_AsyncSendMessage(异步发送的消息) | 6 | 0 | 0 | 0 |
| 920 | `T_WF_AsyncSendMessage_His` | T_WF_AsyncSendMessage_His(异步发送的消息) | 8 | 0 | 0 | 0 |
| 921 | `T_WF_Attachment` | T_WF_Attachment(审核意见附件表) | 19 | 0 | 0 | 0 |
| 922 | `T_WF_AttachmentHIS` | T_WF_AttachmentHIS(审核意见附件表历史表) | 19 | 0 | 0 | 0 |
| 923 | `T_WF_Attachment_L` | T_WF_Attachment_L(审核意见附件多语言表) | 4 | 0 | 0 | 0 |
| 924 | `T_WF_Attachmenthis_L` | T_WF_Attachmenthis_L(审核意见附件多语言表_历史) | 4 | 0 | 0 | 0 |
| 925 | `T_WF_ENTRUSTRULE` | T_WF_ENTRUSTRULE(流程委托规则) | 5 | 0 | 0 | 0 |
| 926 | `T_WF_EntrustRuleEntry` | T_WF_EntrustRuleEntry(流程委托规则分录) | 8 | 0 | 0 | 0 |
| 927 | `T_WF_MESSAGE` | T_WF_MESSAGE(消息表) | 14 | 0 | 0 | 0 |
| 928 | `T_WF_MESSAGEDEL` | T_WF_MESSAGEDEL(已删除消息表) | 16 | 0 | 0 | 0 |
| 929 | `T_WF_MESSAGESEND` | T_WF_MESSAGESEND(发件箱消息表) | 14 | 0 | 0 | 0 |
| 930 | `T_WF_MESSAGESETTING` | T_WF_MESSAGESETTING(信息中心个人设置) | 12 | 0 | 0 | 0 |
| 931 | `T_WF_OUTBOXRECEIVER` | T_WF_OUTBOXRECEIVER(发件箱消息发件人多选基础资料) | 3 | 0 | 0 | 0 |
| 932 | `T_WF_PARTICIPANTTYPEFORSMS` | T_WF_PARTICIPANTTYPEFORSMS(云短信参与人类型) | 8 | 0 | 0 | 0 |
| 933 | `T_WF_PARTICIPANTTYPEFORSMS_L` | T_WF_PARTICIPANTTYPEFORSMS_L(云短信参与人类型多语言) | 5 | 0 | 0 | 0 |
| 934 | `T_WF_PIBIMAP` | T_WF_PIBIMAP(流程实例单据实例映射表) | 4 | 0 | 0 | 0 |
| 935 | `T_WF_PIBIMAPHis` | T_WF_PIBIMAPHis(流程实例单据实例映射历史表) | 4 | 0 | 0 | 0 |
| 936 | `T_WF_RECEIVERCLR` | T_WF_RECEIVERCLR(待办任务接收人_清理表) | 11 | 0 | 0 | 0 |
| 937 | `T_WF_RECEIVERPOSTHIS` | T_WF_RECEIVERPOSTHIS (待办任务接受人岗位) | 3 | 0 | 0 | 0 |
| 938 | `T_WF_VARIABLEMEMBER` | T_WF_VARIABLEMEMBER (变量型参与人) | 3 | 0 | 0 | 0 |
| 939 | `t_BAS_ExceptionMqStore` | t_BAS_ExceptionMqStore(异常消息队列) | 6 | 0 | 0 | 0 |
| 940 | `t_BAS_FileServerFileinfo` | t_BAS_FileServerFileinfo(文件服务器文件信息) | 15 | 0 | 0 | 0 |
| 941 | `t_BAS_ScheduleMsg` | t_BAS_ScheduleMsg(执行计划消息表) | 6 | 0 | 0 | 0 |
| 942 | `t_BAS_ScheduleMsgConfig` | t_BAS_ScheduleMsgConfig(执行计划消息配置表) | 6 | 0 | 0 | 0 |
| 943 | `t_BF_SnapBU_Row` | t_BF_SnapBU_Row(历史新数据行) | 6 | 0 | 0 | 0 |
| 944 | `t_BF_SnapBU_Rule` | t_BF_SnapBU_Rule (备份新--数据行反写规则） | 6 | 0 | 0 | 0 |
| 945 | `t_BF_SnapHis_Row` | t_BF_SnapHis_Row(历史新数据行) | 6 | 0 | 0 | 0 |
| 946 | `t_BF_SnapHis_Rule` | t_BF_SnapHis_Rule (新--数据行反写规则） | 6 | 0 | 0 | 0 |
| 947 | `t_BF_Snap_Row` | t_BF_Snap_Row(新数据行) | 6 | 0 | 0 | 0 |
| 948 | `t_BF_Snap_Rule` | t_BF_Snap_Rule (新--数据行反写规则） | 6 | 0 | 0 | 0 |
| 949 | `t_BF_Snap_RuleInfo` | t_BF_Snap_RuleInfo (反写规则信息） | 6 | 0 | 0 | 0 |
| 950 | `t_BOS_CompositePackage` | t_BOS_CompositePackage(组合包) | 10 | 0 | 0 | 0 |
| 951 | `t_BOS_CompositePackageDetail` | t_BOS_CompositePackageDetail(组合包明细) | 3 | 0 | 0 | 0 |
| 952 | `t_Bas_FileServerDirInfo` | t_Bas_FileServerDirInfo(文件服务器目录信息) | 4 | 0 | 0 | 0 |
| 953 | `t_KDS_RptOpenModeRecord` | t_KDS_RptOpenModeRecord(报表打开记录) | 6 | 0 | 0 | 0 |
| 954 | `t_MOB_SignIn` | t_MOB_SignIn(移动签到记录) | 6 | 0 | 0 | 0 |
| 955 | `t_bf_Snap_BillInfo` | t_bf_Snap_BillInfo(单据信息) | 6 | 0 | 0 | 0 |
| 956 | `t_kds_rptAttachment` | t_kds_rptAttachment(报表附件管理) | 11 | 0 | 0 | 0 |
| 957 | `t_kds_sheet` | t_kds_sheet(电子表格页签信息表) | 17 | 0 | 0 | 0 |
| 958 | `t_kds_sheetItem` | t_kds_sheetItem(表页与报表项目关联关系表) | 6 | 0 | 0 | 0 |
| 959 | `t_mdl_MetaChecker` | t_mdl_MetaChecker(元数据校验器) | 5 | 0 | 0 | 0 |
| 960 | `t_mdl_elementlib` | t_mdl_elementlib(元素库) | 3 | 0 | 0 | 0 |
| 961 | `t_mdl_elementlib_l` | t_mdl_elementlib_l(元素库多语言) | 4 | 0 | 0 | 0 |
| 962 | `t_mdl_elementlibentry` | t_mdl_elementlibentry(元素库明细) | 3 | 0 | 0 | 0 |
| 963 | `t_mdl_elementlibentry_l` | t_mdl_elementlibentry_l(元素库明细多语言) | 5 | 0 | 0 | 0 |
| 964 | `t_meta_dynamicservicemodel` | t_meta_dynamicservicemodel(动态服务模型) | 5 | 0 | 0 | 0 |
| 965 | `t_org_basedataallocateentry` | t_org_basedataallocateentry(基础资料分配表) | 11 | 0 | 0 | 0 |
| 966 | `t_xt_groupnews` | t_xt_groupnews(讯通轻应用_集团新闻) | 15 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `t_wf_template` — t_wf_template(流程模板)

- 字段 **20** ｜ 相关表 12 ｜ ⬆️被引用(作为父表) 11 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | ftmpid | 模板ID | int | - | ✓ | 被引用→t_wf_Draft.?; 被引用→t_wf_MyFaverProcess.?; 被引用→t_wf_template_tvrelation.ftmpid; 被引用→t_wf_prclaunchconfig.ftmpid; 被引用→t_wf_template_l.ftmpid; 被引用→T_WF_TEMPLATEUSER.FTmpId; 被引用→T_WF_TEMPLATEORG.FTmpId; 被引用→T_WF_TEMPLATEPOST.FTmpId; 被引用→T_WF_TEMPLATEDEPARTMENT.FTmpId; 被引用→T_WF_TEMPLATESTAFF.FTmpId; 被引用→T_WF_TEMPLATEROLE.FTmpId |
| 2 | fforbidstatus | 状态 | char(1) | 1 | ✓ |  |
| 3 | fnumber | 编码 | varchar(50) | 50 | ✓ |  |
| 4 | FWithoutOrg | 不区分组织 | char(1) | 1 | ✓ |  |
| 5 | FORGID | 组织 | int | - | ✓ |  |
| 6 | fcreatorid | 创建人 | int | - | ✓ |  |
| 7 | fmodifierid | 修改人 | int | - |  |  |
| 8 | fcreatedate | 创建时间 | datetime | - | ✓ |  |
| 9 | fmodifydate | 修改时间 | datetime | - |  |  |
| 10 | fformid | 关联单据 | varchar(36) | 36 | ✓ |  |
| 11 | fbilltype | 单据类型 | varchar(36) | 36 |  |  |
| 12 | ftemplatetype | 模板分类 | int | - |  | FK→t_wf_templatetype.fid |
| 13 | fpolicy | 发起策略 | char(1) | 1 | ✓ |  |
| 14 | fcaninherit | 是否适用于派生单继承 | char(1) | 1 |  |  |
| 15 | flevel | 级次 | int | - |  |  |
| 16 | FDRAFFCONFIG | 起草状态配置 | xml | - |  |  |
| 17 | FPROCESSTYPE | 流程定义类型 | int | - |  |  |
| 18 | FISALLOWENTRUST | 允许委托 | char(1) | 1 |  |  |
| 19 | FSHOWPOSTSELECT | 提交流程时弹出岗位选择界面 | char(1) | 1 | ✓ |  |
| 20 | FAllowSubmitOpinion | 发起人可提交发起意见 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_wf_template.ftmpid` ← `t_wf_Draft.?` （Reference_50）
  - `t_wf_template.ftmpid` ← `t_wf_MyFaverProcess.?` （Reference_51）
  - `t_wf_template.ftmpid` ← `t_wf_template_tvrelation.ftmpid` （Reference_48）
  - `t_wf_template.ftmpid` ← `t_wf_prclaunchconfig.ftmpid` （Reference_44）
  - `t_wf_template.ftmpid` ← `t_wf_template_l.ftmpid` （Reference_47）
  - `t_wf_template.ftmpid` ← `T_WF_TEMPLATEUSER.FTmpId` （Reference_53）
  - `t_wf_template.ftmpid` ← `T_WF_TEMPLATEORG.FTmpId` （Reference_55）
  - `t_wf_template.ftmpid` ← `T_WF_TEMPLATEPOST.FTmpId` （Reference_59）
  - `t_wf_template.ftmpid` ← `T_WF_TEMPLATEDEPARTMENT.FTmpId` （Reference_60）
  - `t_wf_template.ftmpid` ← `T_WF_TEMPLATESTAFF.FTmpId` （Reference_61）
  - `t_wf_template.ftmpid` ← `T_WF_TEMPLATEROLE.FTmpId` （Reference_58）
- ⬇️ 引用（作为子表）：
  - `t_wf_template.ftemplatetype` → `t_wf_templatetype.fid` （Reference_45）

### 2. `T_BAS_DETECTIONTASK` — T_BAS_DETECTIONTASK(检测执行任务)

- 字段 **3** ｜ 相关表 9 ｜ ⬆️被引用(作为父表) 8 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_BAS_TABLEINDEXPERCENT.?; 被引用→T_BAS_DATABASEDISKUSING.FDETECTIONTASKID; 被引用→T_BAS_TEMPTABLEINFOSTATISTICS.FDETECTIONTASKID; 被引用→T_BAS_SQLAVGCPUTIME.FDETECTIONTASKID; 被引用→T_BAS_SQLTOTALCPUTIME.FDETECTIONTASKID; 被引用→T_BAS_SQLAVGIOSTATUS.FDETECTIONTASKID; 被引用→T_BAS_SQLIOSTATUS.FDETECTIONTASKID; 被引用→T_BAS_TABLEDISKSPACEUSING.FDETECTIONTASKID |
| 2 | FPROGRAMID | 方案ID | int | - |  | FK→T_BAS_PERFORMANCEPROGRAM.FID |
| 3 | FCREATEDATE | 检测日期 | datetime | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_DETECTIONTASK.FID` ← `T_BAS_TABLEINDEXPERCENT.?` （Reference_DTask_TableIndex）
  - `T_BAS_DETECTIONTASK.FID` ← `T_BAS_DATABASEDISKUSING.FDETECTIONTASKID` （Reference_DTask_DataBaseDiskUsing）
  - `T_BAS_DETECTIONTASK.FID` ← `T_BAS_TEMPTABLEINFOSTATISTICS.FDETECTIONTASKID` （Reference_DTask_TempTableInfo）
  - `T_BAS_DETECTIONTASK.FID` ← `T_BAS_SQLAVGCPUTIME.FDETECTIONTASKID` （Reference_DTask_SqlAvgTime）
  - `T_BAS_DETECTIONTASK.FID` ← `T_BAS_SQLTOTALCPUTIME.FDETECTIONTASKID` （Reference_DTask_SqlTotalTime）
  - `T_BAS_DETECTIONTASK.FID` ← `T_BAS_SQLAVGIOSTATUS.FDETECTIONTASKID` （Reference_DTask_SqlAvgIOStatus）
  - `T_BAS_DETECTIONTASK.FID` ← `T_BAS_SQLIOSTATUS.FDETECTIONTASKID` （Reference_DTask_SqlIOStatus）
  - `T_BAS_DETECTIONTASK.FID` ← `T_BAS_TABLEDISKSPACEUSING.FDETECTIONTASKID` （Reference_DTask_TABLEDISKSPACEU）
- ⬇️ 引用（作为子表）：
  - `T_BAS_DETECTIONTASK.FPROGRAMID` → `T_BAS_PERFORMANCEPROGRAM.FID` （Reference_PProgram_DTak）

### 3. `T_META_OBJECTTYPE` — t_meta_objecttype(业务对象)

- 字段 **17** ｜ 相关表 7 ｜ ⬆️被引用(作为父表) 7 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 业务对象编码 | varchar(36) | 36 | ✓ | PK; 被引用→T_META_CONVERTLOOKUP.FFLOWID; 被引用→T_META_LOOKUPCLASS.FFORMID; 被引用→T_META_OBJECTTYPEVIEW.FDEPENDENCYOBJECTID; 被引用→T_META_OBJECTFUNCINTERFACE.FId; 被引用→T_META_NOTEPRINTEXTEND.FID; 被引用→T_META_OBJECTTYPE_L.FID; 被引用→T_META_OBJECTTYPE_E.FID |
| 2 | FMODELTYPEID | 领域模型类型编码 | int | - |  |  |
| 3 | FSUBSYSID | 子系统编码 | varchar(36) | 36 |  |  |
| 4 | FMODELTYPESUBID | 子领域编码 | int | - |  |  |
| 5 | FVERSION | 版本 | varchar(100) | 100 |  |  |
| 6 | FIsTemplate | 是否模版 | int | - | ✓ |  |
| 7 | FKernelXml | 通用版本xml | xml | - |  |  |
| 8 | FBaseObjectID | 基类的唯一标识 | varchar(36) | 36 |  |  |
| 9 | FDevType | 开发类型（扩展包、二次开发而成） | smallint | - | ✓ |  |
| 10 | FSupplierName | 供应商名称 | varchar(100) | 100 |  |  |
| 11 | FPassword | 供应商密码 | image | - |  |  |
| 12 | FInheritPath | 继承路径 | nvarchar(255) | 255 | ✓ |  |
| 13 | FModifierId | 最后修改人 | int | - |  |  |
| 14 | FModifyDate | 最后修改日期 | datetime | - |  |  |
| 15 | FComputerInfo | 修改该业务对象的机器信息 | varchar(255) | 255 |  |  |
| 16 | FPackageId | 扩展包Id | varchar(36) | 36 |  |  |
| 17 | FMAINVERSION | 主版本 | varchar(100) | 100 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_META_OBJECTTYPE.FID` ← `T_META_CONVERTLOOKUP.FFLOWID` （单据转换查询接口）
  - `T_META_OBJECTTYPE.FID` ← `T_META_LOOKUPCLASS.FFORMID` （基础资料引用业务对象）
  - `T_META_OBJECTTYPE.FID` ← `T_META_OBJECTTYPEVIEW.FDEPENDENCYOBJECTID` （业务对象多视图）
  - `T_META_OBJECTTYPE.FID` ← `T_META_OBJECTFUNCINTERFACE.FId` （Reference_29）
  - `T_META_OBJECTTYPE.FID` ← `T_META_NOTEPRINTEXTEND.FID` （套打扩展表）
  - `T_META_OBJECTTYPE.FID` ← `T_META_OBJECTTYPE_L.FID` （业务对象多语言）
  - `T_META_OBJECTTYPE.FID` ← `T_META_OBJECTTYPE_E.FID` （Reference_113）

### 4. `T_WF_ASSIGN` — T_WF_ASSIGN(待办任务)

- 字段 **12** ｜ 相关表 6 ｜ ⬆️被引用(作为父表) 6 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FASSIGNID | 待办任务内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_ASSIGN_L.FASSIGNID; 被引用→T_WF_APPROVALASSIGN.FASSIGNID; 被引用→T_WF_RECEIVER.FASSIGNID; 被引用→T_WF_AddsignDef.FAssignId; 被引用→T_WF_AddsignAssign.FAssignId; 被引用→T_WF_AddsignReceiver.FAssignId |
| 2 | FPROCINSTID | 流程实例内码 | varchar(36) | 36 | ✓ |  |
| 3 | FACTINSTID | 节点实例内码 | varchar(36) | 36 | ✓ |  |
| 4 | FActionEventId | 动作序号 | int | - | ✓ |  |
| 5 | FSENDERID | 发送人内码 | int | - | ✓ |  |
| 6 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 7 | FCOMPLETEDTIME | 完成时间 | datetime | - |  |  |
| 8 | FSTATUS | 处理状态 | char(1) | 1 | ✓ |  |
| 9 | FRECEIVERNAMES | 接收人名称 | nvarchar(510) | 510 |  |  |
| 10 | FPreApprovalAssignId | 前一任务处理内码 | varchar(36) | 36 |  |  |
| 11 | FYZJMSGID | 云之家消息内码 | varchar(36) | 36 |  |  |
| 12 | FAttachCount | 附件数量 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_ASSIGN.FASSIGNID` ← `T_WF_ASSIGN_L.FASSIGNID` （Reference_19）
  - `T_WF_ASSIGN.FASSIGNID` ← `T_WF_APPROVALASSIGN.FASSIGNID` （REFERENCE_7）
  - `T_WF_ASSIGN.FASSIGNID` ← `T_WF_RECEIVER.FASSIGNID` （待办任务－待办任务接收人）
  - `T_WF_ASSIGN.FASSIGNID` ← `T_WF_AddsignDef.FAssignId` （Reference_84）
  - `T_WF_ASSIGN.FASSIGNID` ← `T_WF_AddsignAssign.FAssignId` （Reference_86）
  - `T_WF_ASSIGN.FASSIGNID` ← `T_WF_AddsignReceiver.FAssignId` （Reference_88）
- ⬇️ 引用（作为子表）：
  - `T_WF_ASSIGN.?` → `T_WF_AddsignDef.FAddsignDefId` （Reference_83）

### 5. `T_KDS_AutoCreateSchemeEntry` — T_KDS_AutoCreateSchemeEntry(报表自动生成方案分录)

- 字段 **12** ｜ 相关表 6 ｜ ⬆️被引用(作为父表) 5 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK; 被引用→T_KDS_AutoCreateScheme_AB.FENTRYID; 被引用→T_KDS_AutoCreateScheme_AO.FENTRYID; 被引用→T_KDS_AutoCreateScheme_AS.FENTRYID; 被引用→T_KDS_AutoCreateScheme_CY.FENTRYID; 被引用→T_KDS_AutoCreateScheme_SR.FENTRYID |
| 2 | FID | 主表内码 | int | - |  | PK; FK→T_KDS_AutoCreateScheme.FID |
| 3 | FSEQ | 序号 | int | - |  |  |
| 4 | FSampleId | 重算报表模板 | varchar(36) | 36 | ✓ |  |
| 5 | FAcctSysId | 重算核算体系 | int | - | ✓ |  |
| 6 | FAcctOrgId | 重算核算组织 | int | - | ✓ |  |
| 7 | FAcctBookId | 取数账簿 | int | - | ✓ |  |
| 8 | FCurrencyId | 币别 | int | - | ✓ |  |
| 9 | FIsCFCurrency | 综合本位币 | char(1) | 1 | ✓ |  |
| 10 | FPROFITCENTERID | 利润中心 | int | - | ✓ |  |
| 11 | FAcctPolicyId | 会计政策 | int | - | ✓ |  |
| 12 | FADDITIONALREFRESH | 是否追加刷新 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_KDS_AutoCreateSchemeEntry.FENTRYID` ← `T_KDS_AutoCreateScheme_AB.FENTRYID` （AutoCreateScheme_REF_AB）
  - `T_KDS_AutoCreateSchemeEntry.FENTRYID` ← `T_KDS_AutoCreateScheme_AO.FENTRYID` （AutoCreateScheme_REF_AO）
  - `T_KDS_AutoCreateSchemeEntry.FENTRYID` ← `T_KDS_AutoCreateScheme_AS.FENTRYID` （AutoCreateScheme_REF_AS）
  - `T_KDS_AutoCreateSchemeEntry.FENTRYID` ← `T_KDS_AutoCreateScheme_CY.FENTRYID` （AutoCreateScheme_REF_CY）
  - `T_KDS_AutoCreateSchemeEntry.FENTRYID` ← `T_KDS_AutoCreateScheme_SR.FENTRYID` （AutoCreateScheme_REF_SR）
- ⬇️ 引用（作为子表）：
  - `T_KDS_AutoCreateSchemeEntry.FID` → `T_KDS_AutoCreateScheme.FID` （AutoCreateScheme_REF_SchemeEntry）

### 6. `T_SEC_ROLE` — T_SEC_ROLE(角色)

- 字段 **12** ｜ 相关表 5 ｜ ⬆️被引用(作为父表) 5 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FROLEID | 内码 | int | - | ✓ | 被引用→T_SEC_ROLEORG.FROLEID; 被引用→T_SEC_USERROLEMAP.FROLEID; 被引用→T_SEC_FIELDPERMISSION.FROLEID; 被引用→T_SEC_ROLE_L.froleid; 被引用→T_SEC_FUNCPERMISSION.FROLEID |
| 2 | FNUMBER | 编码 | nvarchar(50) | 50 |  |  |
| 3 | FROLETYPE | 角色类型 | char(1) | 1 | ✓ |  |
| 4 | FATTRIBUTE | 角色属性 | char(1) | 1 |  |  |
| 5 | FBELONGORG | 所属组织 | int | - |  |  |
| 6 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |
| 7 | FIsDefault | 是否默认 | char(1) | 1 | ✓ |  |
| 8 | FCREATORID | 创建者 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 10 | FCREATEORG | 创建组织 | int | - |  |  |
| 11 | FFORBIDSTATUS | 使用状态 | char(1) | 1 | ✓ |  |
| 12 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SEC_ROLE.FROLEID` ← `T_SEC_ROLEORG.FROLEID` （角色对应多组织）
  - `T_SEC_ROLE.FROLEID` ← `T_SEC_USERROLEMAP.FROLEID` （角色包含用户）
  - `T_SEC_ROLE.FROLEID` ← `T_SEC_FIELDPERMISSION.FROLEID` （字段授权信息属于哪个角色）
  - `T_SEC_ROLE.FROLEID` ← `T_SEC_ROLE_L.froleid` （Reference_22）
  - `T_SEC_ROLE.FROLEID` ← `T_SEC_FUNCPERMISSION.FROLEID` （角色授予功能权限）
- ⬇️ 引用（作为子表）：
  - `T_SEC_ROLE.?` → `T_SEC_FIELDPERMISSION.fitemid` （角色的字段权限信息）

### 7. `T_BD_FLEXITEMGROUP` — T_BD_FLEXITEMGROUP(维度组主表)

- 字段 **16** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 5 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_BD_FLEXITEMGROUP_L.?; 被引用→T_BD_FLEXITEMGRPENTRY.?; 被引用→T_BD_FLEXITEMGRPENTRY.FID |
| 2 | FNUMBER | 编码 | nvarchar(1000) | 1000 | ✓ |  |
| 3 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 6 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 7 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 10 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 11 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 12 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 13 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 14 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 15 | FISSYSPRESET | 是否系统预设 | char(1) | 1 | ✓ |  |
| 16 | FMASTERID | 主ID | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BD_FLEXITEMGROUP.FID` ← `T_BD_FLEXITEMGROUP_L.?` （reference_55）
  - `T_BD_FLEXITEMGROUP.FID` ← `T_BD_FLEXITEMGROUP_L.?` （reference_60）
  - `T_BD_FLEXITEMGROUP.FID` ← `T_BD_FLEXITEMGRPENTRY.?` （reference_54）
  - `T_BD_FLEXITEMGROUP.FID` ← `T_BD_FLEXITEMGRPENTRY.?` （reference_59）
  - `T_BD_FLEXITEMGROUP.FID` ← `T_BD_FLEXITEMGRPENTRY.FID` （主从关系一对多）

### 8. `T_WF_RECEIVER` — T_WF_RECEIVER(待办任务接收人)

- 字段 **11** ｜ 相关表 5 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标示 | varchar(36) | 36 | ✓ | PK; 被引用→T_WF_RECEIVERPOST.FID; 被引用→T_WF_AddsignAssign.FCreatorReceiverPid; 被引用→T_WF_AddsignReceiver.FAssignReceiverPid; 被引用→T_WF_ENTRUSTRECEIVER.FID |
| 2 | FASSIGNID | 待办任务内码 | varchar(36) | 36 | ✓ | FK→T_WF_ASSIGN.FASSIGNID |
| 3 | FRECEIVERID | 接收人内码 | int | - | ✓ |  |
| 4 | FTITLE | 标题 | nvarchar(150) | 150 |  |  |
| 5 | FCONTENT | 内容 | nvarchar(255) | 255 |  |  |
| 6 | FConsignStatus | 委托状态 | smallint | - | ✓ |  |
| 7 | FConsignor | 委托人 | int | - | ✓ |  |
| 8 | FReminderStatus | 催办状态 | smallint | - | ✓ |  |
| 9 | FReminderDate | 催办时间 | datetime | - |  |  |
| 10 | FAddsignStatus | 加签状态 | smallint | - | ✓ |  |
| 11 | FConsignNames | 委托人名称 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_RECEIVER.FID` ← `T_WF_RECEIVERPOST.FID` （Reference_75）
  - `T_WF_RECEIVER.FID` ← `T_WF_AddsignAssign.FCreatorReceiverPid` （Reference_85）
  - `T_WF_RECEIVER.FID` ← `T_WF_AddsignReceiver.FAssignReceiverPid` （Reference_89）
  - `T_WF_RECEIVER.FID` ← `T_WF_ENTRUSTRECEIVER.FID` （Reference_92）
- ⬇️ 引用（作为子表）：
  - `T_WF_RECEIVER.FASSIGNID` → `T_WF_ASSIGN.FASSIGNID` （待办任务－待办任务接收人）

### 9. `t_org_organizations` — t_org_organizations(组织机构)

- 字段 **29** ｜ 相关表 5 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 组织内码 | int | - | ✓ | 被引用→T_ORG_AFFILIATION.FROOTORGID; 被引用→T_ORG_ACCTSYSDETAIL.FSUBORGID; 被引用→t_org_organizations_l.FORGID; 被引用→T_ORG_BDCTRLPOLICY.FCREATEORGID |
| 2 | FNUMBER | 组织编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FORGFORMID | 组织形态内码 | int | - | ✓ | FK→T_ORG_ORGBODYFORM.FORGFORMID |
| 4 | FCONTACT | 联系人 | nvarchar(100) | 100 | ✓ |  |
| 5 | FTEL | 联系电话 | nvarchar(100) | 100 | ✓ |  |
| 6 | FADDRESS | 地址 | nvarchar(255) | 255 | ✓ |  |
| 7 | FORGFUNCTIONS | 组织职能 | nvarchar(255) | 255 | ✓ |  |
| 8 | FISACCOUNTORG | 是否核算组织 | char(1) | 1 | ✓ |  |
| 9 | FISBUSINESSORG | 是否业务组织 | char(1) | 1 | ✓ |  |
| 10 | FACCTORGTYPE | 核算组织类型 | nvarchar(30) | 30 | ✓ |  |
| 11 | FPARENTID | 所属法人 | int | - | ✓ |  |
| 12 | FCREATORID | 创建人 | int | - | ✓ |  |
| 13 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 14 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 15 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 16 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 17 | FFORBIDORID | 禁用人 | int | - | ✓ |  |
| 18 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 19 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 20 | FISSYSPRESET | 系统预置 | char(1) | 1 | ✓ |  |
| 21 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 22 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 23 | facctgrangeid | Column_23 | int | - |  |  |
| 24 | fvaluationmethod | Column_24 | varchar(20) | 20 |  |  |
| 25 | facctgorgid | Column_25 | int | - |  |  |
| 26 | facctgsystemid | Column_26 | int | - |  |  |
| 27 | fdividedbasis | Column_27 | varchar(20) | 20 |  |  |
| 28 | FACCTPOLICYID | 默认会计政策 | int | - |  |  |
| 29 | FPOSTCODE | 邮编 | varchar(30) | 30 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_org_organizations.FORGID` ← `T_ORG_AFFILIATION.FROOTORGID` （组织隶属关系引用组织）
  - `t_org_organizations.FORGID` ← `T_ORG_ACCTSYSDETAIL.FSUBORGID` （会计核算体系引用组织）
  - `t_org_organizations.FORGID` ← `t_org_organizations_l.FORGID` （组织机构多语言）
  - `t_org_organizations.FORGID` ← `T_ORG_BDCTRLPOLICY.FCREATEORGID` （基础资料控制策略引用组织）
- ⬇️ 引用（作为子表）：
  - `t_org_organizations.FORGFORMID` → `T_ORG_ORGBODYFORM.FORGFORMID` （组织引用组织形态）

### 10. `T_BAS_BILLCODERULE` — T_BAS_BILLCODERULE(编码规则)

- 字段 **21** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRULEID | 规则内码 | varchar(36) | 36 | ✓ | 被引用→T_BAS_BILLCODERULE_L.FRULEID; 被引用→T_BAS_BILLCODES.FRULEID; 被引用→T_BAS_BILLTYPE.FBILLCODERULEID; 被引用→T_BAS_BILLCODERULEENTRY.FRULEID |
| 2 | FBILLFORMID | 单据对象内码 | varchar(36) | 36 | ✓ |  |
| 3 | FALLOWADJUST | 允许人工修改 | char(1) | 1 | ✓ |  |
| 4 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 8 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 9 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 10 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 11 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 12 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 13 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 14 | FISSYSPRESET | 系统预设 | char(1) | 1 | ✓ |  |
| 15 | FISDEFAULT | 是否默认 | char(1) | 1 | ✓ |  |
| 16 | FNewSimulation | 新增时模拟生成 | char(1) | 1 |  |  |
| 17 | FISREPAIRBILLNO | 手动补号 | char(1) | 1 | ✓ |  |
| 18 | FISAUTOBILLNO | 自动补号 | char(1) | 1 | ✓ |  |
| 19 | FVERSION | 版本号 | char(1) | 1 |  |  |
| 20 | FSPECIFICKEY | 指定其他编码字段 | varchar(40) | 40 |  |  |
| 21 | FISCONSTLEN | 是否是固定的流水号位数 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_BILLCODERULE.FRULEID` ← `T_BAS_BILLCODERULE_L.FRULEID` （reference_3）
  - `T_BAS_BILLCODERULE.FRULEID` ← `T_BAS_BILLCODES.FRULEID` （Reference_8）
  - `T_BAS_BILLCODERULE.FRULEID` ← `T_BAS_BILLTYPE.FBILLCODERULEID` （reference_11）
  - `T_BAS_BILLCODERULE.FRULEID` ← `T_BAS_BILLCODERULEENTRY.FRULEID` （reference_4）

### 11. `T_BAS_WARNAPPSETTING` — T_BAS_WARNAPPSETTING(轻应汇总消息设置表)

- 字段 **4** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_BAS_WARNAPPSETTING_L.FID; 被引用→T_BAS_WARNAPPSETTINGFIELD.FLAPPSETID; 被引用→T_BAS_WARNAPPSETTINGDETIAL.?; 被引用→T_BAS_WRAPPSETDETIALSTYLE.FLAPPSETID |
| 2 | FWARNSOLUTIONID | 监控方案ID | varchar(36) | 36 | ✓ |  |
| 3 | FCREATETIME | 创建时间 | datetime | - | ✓ |  |
| 4 | FMODIFYTIME | 更新时间 | datetime | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_WARNAPPSETTING.FID` ← `T_BAS_WARNAPPSETTING_L.FID` （Reference_T_BAS_WARNAPPSETTING）
  - `T_BAS_WARNAPPSETTING.FID` ← `T_BAS_WARNAPPSETTINGFIELD.FLAPPSETID` （Reference_T_BAS_WARNAPPSETTING_FIELD）
  - `T_BAS_WARNAPPSETTING.FID` ← `T_BAS_WARNAPPSETTINGDETIAL.?` （Reference_T_BAS_WARNAPPSETTINGDETIAL）
  - `T_BAS_WARNAPPSETTING.FID` ← `T_BAS_WRAPPSETDETIALSTYLE.FLAPPSETID` （Reference_T_BAS_WARNAPPSETTINGSTYLE）

### 12. `T_BAS_WARNLIGHTAPPSUMMARY` — T_BAS_WARNLIGHTAPPSUMMARY(预警轻应用汇总执行结果主表)

- 字段 **7** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | bigint | - | ✓ | PK; 被引用→T_BAS_WARNUSERSUMMARY.FSUMMARYID; 被引用→T_BAS_WARNLIGHTAPPMSGGROUP.FSUMMARYID; 被引用→T_BAS_WARNLIGHTAPPMSG.FSUMMARYID; 被引用→T_BAS_WARNAPPMSGSUMMARY.FSUMMARYID |
| 2 | FWARNSOLUTIONID | 监控方案ID | varchar(36) | 36 | ✓ |  |
| 3 | FLAPPSETID | 应用设置ID | int | - | ✓ |  |
| 4 | FCREATEID | 创建ID | bigint | - | ✓ |  |
| 5 | FCREATETIME | 创建时间 | datetime | - | ✓ |  |
| 6 | FRESULTKEYVALUE | 结果keyValue值 | varchar(512) | 512 | ✓ |  |
| 7 | FCONTENT | 结构内容 | varchar(512) | 512 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_WARNLIGHTAPPSUMMARY.FID` ← `T_BAS_WARNUSERSUMMARY.FSUMMARYID` （Reference_T_BAS_WARNLIGHTAPPSUMMARYUSER）
  - `T_BAS_WARNLIGHTAPPSUMMARY.FID` ← `T_BAS_WARNLIGHTAPPMSGGROUP.FSUMMARYID` （Reference_T_BAS_WARNLIGHTAPPSUMMARYGROUP）
  - `T_BAS_WARNLIGHTAPPSUMMARY.FID` ← `T_BAS_WARNLIGHTAPPMSG.FSUMMARYID` （Reference_T_BAS_WARNLIGHTAPPMSG）
  - `T_BAS_WARNLIGHTAPPSUMMARY.FID` ← `T_BAS_WARNAPPMSGSUMMARY.FSUMMARYID` （Reference_T_BAS_WARNAPPMSGSUMMARY）

### 13. `T_META_BASEDATATYPE` — t_meta_basedatatype(基础资料类型)

- 字段 **13** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBASEDATATYPEID | 内码 | varchar(36) | 36 | ✓ | 被引用→t_meta_basedatatype_l.FBASEDATATYPEID |
| 2 | FNUMBER | 编码 | nvarchar(36) | 36 | ✓ |  |
| 3 | FSTRATEGYTYPE | 策略类型 | int | - | ✓ |  |
| 4 | FDATATYPE | 资料类型 | int | - | ✓ |  |
| 5 | FLOCKED | 是否锁定 | char(1) | 1 | ✓ |  |
| 6 | fforbidstatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 7 | fdocumentstatus | 数据状态 | char(1) | 1 | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | fcreatedate | 创建日期 | datetime | - |  |  |
| 10 | fmodifierid | 修改人 | int | - | ✓ |  |
| 11 | fmodifydate | 修改日期 | datetime | - |  |  |
| 12 | fvisible | 是否在列表中可见 | char(1) | 1 |  |  |
| 13 | FSUBSYSTEMID | 子系统 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_META_BASEDATATYPE.FBASEDATATYPEID` ← `t_meta_basedatatype_l.FBASEDATATYPEID` （Reference_26）
  - `T_META_BASEDATATYPE.FBASEDATATYPEID` ← `t_meta_basedatatype_l.FBASEDATATYPEID` （Reference_27）
  - `T_META_BASEDATATYPE.FBASEDATATYPEID` ← `t_meta_basedatatype_l.FBASEDATATYPEID` （基础资料类型多语言2）
  - `T_META_BASEDATATYPE.FBASEDATATYPEID` ← `t_meta_basedatatype_l.FBASEDATATYPEID` （基础资料类型多语言）

### 14. `T_META_NEEDTYPEBILL` — t_meta_needtypebill(需要单据类型的单据列表)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLFORMID | 单据内码 | nvarchar(36) | 36 | ✓ | 被引用→T_META_NEEDTYPEBILL_L.FBILLFORMID |
| 2 | FNUMBER | 编码 | nvarchar(36) | 36 | ✓ |  |
| 3 | FSUBSYSTEMID | 子系统ID | nvarchar(36) | 36 | ✓ |  |
| 4 | FCREATORID | 创建人内码 | int | - |  |  |
| 5 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 6 | FMODIFIERID | 修改人内码 | int | - |  |  |
| 7 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 8 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 9 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_META_NEEDTYPEBILL.FBILLFORMID` ← `T_META_NEEDTYPEBILL_L.FBILLFORMID` （Reference_17）
  - `T_META_NEEDTYPEBILL.FBILLFORMID` ← `T_META_NEEDTYPEBILL_L.FBILLFORMID` （Reference_18）
  - `T_META_NEEDTYPEBILL.FBILLFORMID` ← `T_META_NEEDTYPEBILL_L.FBILLFORMID` （Reference_19）
  - `T_META_NEEDTYPEBILL.FBILLFORMID` ← `T_META_NEEDTYPEBILL_L.FBILLFORMID` （Reference_20）

### 15. `T_BAS_WARNCYCLE` — T_BAS_WARNCYCLE(预警周期)

- 字段 **8** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FWARNCYCLEID | 预警周期内码 | varchar(36) | 36 | ✓ | 被引用→T_BAS_WARNCYCLEWEEKENTRY.FWARNCYCLEID; 被引用→T_BAS_WARNCYCLEMONTHENTRY.FWARNCYCLEID; 被引用→T_BAS_WARNCYCLEDAILYENTRY.FWARNCYCLEID |
| 2 | FUNIT | 执行预警周期单位 | char(1) | 1 |  |  |
| 3 | FBEGINTIME | 开始日期 | datetime | - |  |  |
| 4 | FENDTIME | 结束日期 | datetime | - |  |  |
| 5 | FEXECUTETIME | 执行时间 | datetime | - |  |  |
| 6 | FISENDDATE | 是否有结束日期 | char(1) | 1 |  |  |
| 7 | FREPEATINTERVAL | 重复执行间隔时间 | int | - |  |  |
| 8 | FDURATION | 重复执行持续时间 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_WARNCYCLE.FWARNCYCLEID` ← `T_BAS_WARNCYCLEWEEKENTRY.FWARNCYCLEID` （Reference_72）
  - `T_BAS_WARNCYCLE.FWARNCYCLEID` ← `T_BAS_WARNCYCLEMONTHENTRY.FWARNCYCLEID` （Reference_74）
  - `T_BAS_WARNCYCLE.FWARNCYCLEID` ← `T_BAS_WARNCYCLEDAILYENTRY.FWARNCYCLEID` （Reference_70）
- ⬇️ 引用（作为子表）：
  - `T_BAS_WARNCYCLE.?` → `T_BAS_WARNCYCLEDAILYENTRY.FDAILYID` （Reference_69）

### 16. `T_SEC_USER` — T_SEC_USER(用户)

- 字段 **46** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 内码 | int | - | ✓ | 被引用→T_SEC_USERORG.FUSERID; 被引用→T_SEC_TIMELIMITRULEAPPLY.FUSERID; 被引用→T_SEC_PASSWORDHISTORY.FUSERID |
| 2 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 3 | FPRIMARYGROUP | 用户分组 | int | - |  | FK→T_SEC_USERGROUP.FID |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |
| 5 | FEMPID | 明细类别/职员 | int | - |  |  |
| 6 | FTYPE | 联系对象类别 | varchar(50) | 50 |  |  |
| 7 | FPASSWORD | 用户密码 | varchar(255) | 255 |  |  |
| 8 | FISLOCK | 用户是否锁定 | char(1) | 1 |  |  |
| 9 | FUNLOCKTIME | 用户解锁时间 | datetime | - |  |  |
| 10 | FPWDVALIDDATE | 密码有效截止日期 | datetime | - |  |  |
| 11 | FPWDMODIFYVALIDDATE | 修改密码有效截止日期 | datetime | - |  |  |
| 12 | FISSYSTEMGEN | 是否系统生成密码 | char(1) | 1 |  |  |
| 13 | FLOGINCOUNT | 系统密码登录次数 | int | - |  |  |
| 14 | FERRORCOUNT | 密码错误次数 | int | - |  |  |
| 15 | fforbidstatus | 禁用状态 | char(1) | 1 |  |  |
| 16 | fcreateorg | 创建组织 | int | - |  |  |
| 17 | fcreatedate | 创建日期 | datetime | - |  |  |
| 18 | fcreatorid | 创建人 | int | - |  |  |
| 19 | FLinkObject | 链接对象 | int | - |  |  |
| 20 | FMEMO | 密码加密的Salt，为了安全特意用FMEMO取代。 | varchar(36) | 36 |  |  |
| 21 | FMBACCONT | 微博账号 | varchar(100) | 100 |  |  |
| 22 | FACCESSTOKEN | 访问令牌 | varchar(100) | 100 |  |  |
| 23 | FTOKENSECRET | 令牌加密 | varchar(100) | 100 |  |  |
| 24 | FWEIBOUSERID | 微博用户信息 | nvarchar(100) | 100 |  |  |
| 25 | FREGSTATE | 注册状态 | char(1) | 1 |  |  |
| 26 | FUSERACCOUNT | 用户账户 | nvarchar(50) | 50 |  |  |
| 27 | FPHONE | 手机号 | nvarchar(50) | 50 |  |  |
| 28 | FDOMAINUSER | 域用户 | nvarchar(50) | 50 |  |  |
| 29 | FUSERTYPE | 用户类型 | char(1) | 1 |  |  |
| 30 | FEMAIL | 用户电子邮箱 | nvarchar(100) | 100 |  |  |
| 31 | FDYNAMICPASSWORDID | 动态密码卡 | int | - |  |  |
| 32 | FSID | 用户标识符 | varchar(255) | 255 |  |  |
| 33 | FSOCIALID | 用户其它账号 | nvarchar(100) | 100 |  |  |
| 34 | FENABLEUSERID | 反禁用操作人 | int | - |  |  |
| 35 | FENABLETIME | 反禁用时间 | datetime | - |  |  |
| 36 | FDISABLEUSERID | 禁用操作人 | int | - |  |  |
| 37 | FDISABLETIME | 禁用时间 | datetime | - |  |  |
| 38 | FSIGNET | 印章图片 | image | - |  |  |
| 39 | FSIGNETPATH | 印章图片地址 | varchar(100) | 100 |  |  |
| 40 | FAPPGROUP | 注册用户许可分组 | varchar(255) | 255 |  |  |
| 41 | FKDPASSPORTID | 云通行证ID | varchar(50) | 50 |  |  |
| 42 | FSEX | 性别 | char(1) | 1 |  |  |
| 43 | FFACEIMG | 人脸识别图片 | image | - |  |  |
| 44 | FFACEUID | 人脸识别ID | varchar(100) | 100 |  |  |
| 45 | FISLOCKTERMINAL | 是否锁定 | char(1) | 1 |  |  |
| 46 | FISREGISTER | 是否激活 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SEC_USER.FUSERID` ← `T_SEC_USERORG.FUSERID` （用户对应多组织）
  - `T_SEC_USER.FUSERID` ← `T_SEC_TIMELIMITRULEAPPLY.FUSERID` （用户时效应用）
  - `T_SEC_USER.FUSERID` ← `T_SEC_PASSWORDHISTORY.FUSERID` （用户历史密码记录）
- ⬇️ 引用（作为子表）：
  - `T_SEC_USER.FPRIMARYGROUP` → `T_SEC_USERGROUP.FID` （用户引用分组）

### 17. `T_WF_APPROVALITEM` — T_WF_APPROVALITEM(待办任务处理明细)

- 字段 **16** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAPPROVALITEMID | 明细内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_APPROVALITEM_L.FAPPROVALITEMID; 被引用→T_WF_PASSROUND.FApprovalItemId; 被引用→T_WF_AddsignReceiver.FApprovalItemId |
| 2 | FAPPROVALASSIGNID | 审批任务内码 | varchar(36) | 36 | ✓ | FK→T_WF_APPROVALASSIGN.FAPPROVALASSIGNID |
| 3 | FOPENTIME | 打开时间 | datetime | - |  |  |
| 4 | FCOMPLETEDTIME | 完成时间 | datetime | - |  |  |
| 5 | FREADSTATUS | 阅读状态 | char(1) | 1 | ✓ |  |
| 6 | FSTATUS | 处理状态 | char(1) | 1 | ✓ |  |
| 7 | FAutomatic | 自动处理 | char(1) | 1 |  |  |
| 8 | FRECEIVERID | 处理人内码 | int | - |  |  |
| 9 | FACTIONRESULT | 处理结果 | nvarchar(50) | 50 |  |  |
| 10 | FDISPOSITION | 处理意见 | nvarchar(255) | 255 |  |  |
| 11 | FRECEIVERPOSTID | 处理人岗位 | int | - |  |  |
| 12 | FClientType | 处理客户端类型 | smallint | - | ✓ |  |
| 13 | FActionResultType | 处理结果审批类型 | smallint | - | ✓ |  |
| 14 | FOpinionId | 审批意见(结构化) | int | - | ✓ |  |
| 15 | FDEVICEID | 产品设备号 | varchar(50) | 50 | ✓ |  |
| 16 | FRejectReturn | 驳回后跳转 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_APPROVALITEM.FAPPROVALITEMID` ← `T_WF_APPROVALITEM_L.FAPPROVALITEMID` （Reference_23）
  - `T_WF_APPROVALITEM.FAPPROVALITEMID` ← `T_WF_PASSROUND.FApprovalItemId` （Reference_77）
  - `T_WF_APPROVALITEM.FAPPROVALITEMID` ← `T_WF_AddsignReceiver.FApprovalItemId` （Reference_90）
- ⬇️ 引用（作为子表）：
  - `T_WF_APPROVALITEM.FAPPROVALASSIGNID` → `T_WF_APPROVALASSIGN.FAPPROVALASSIGNID` （待办任务－待办任务处理明细）

### 18. `T_BAS_MOBILEFORMCONFIG` — T_BAS_MOBILEFORMCONFIG(移动平台单据启用设置)

- 字段 **27** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_BAS_MOBILEFORMCONFIG_L.FID; 被引用→T_BAS_MOBILECONFIGMULTENTRY.FID; 被引用→T_BAS_MOBILECONFIGEXTOP.FID |
| 2 | FNUMBER | 编码 | nchar(30) | 30 |  |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 5 | FMODIFIERID | 修改人 | int | - |  |  |
| 6 | FCREATORID | 创建人 | int | - |  |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FISUSEWEIBO | 是否启用微博 | char(1) | 1 |  |  |
| 10 | FISUSEMOBILE | 是否启用移动审批 | char(1) | 1 |  |  |
| 11 | FISUSEXUNTONG | 是否启用讯通 | char(1) | 1 |  |  |
| 12 | FBILLTYPE | 业务对象类型 | nvarchar(36) | 36 |  |  |
| 13 | FENTRYMARKID | 分录 | nvarchar(255) | 255 |  |  |
| 14 | FSUBSYSTEM | 子系统 | nvarchar(36) | 36 |  |  |
| 15 | FTOPCLASS | 业务领域 | nvarchar(36) | 36 |  |  |
| 16 | FISUSEWEIXIN | 是否启用微信 | char(1) | 1 |  |  |
| 17 | FBILLDETAILFORM | 自定义详情界面 | varchar(36) | 36 |  |  |
| 18 | FSHOWDEFAULTITEM | 启用快捷审批 | char(1) | 1 |  |  |
| 19 | FSHOWCOUNT | 显示审批项数量 | int | - | ✓ |  |
| 20 | FQuickSubmit | 快捷审批时自动提交 | char(1) | 1 |  |  |
| 21 | FQuickSubmitCount | 显示自动审批项数量 | int | - |  |  |
| 22 | FMUSTENTRYEXPAND | 主单据体展开 | char(1) | 1 | ✓ |  |
| 23 | FATTACHMENTEXPAND | 附件展开 | char(1) | 1 | ✓ |  |
| 24 | FFLOWWAYEXPAND | 审批路线展开 | char(1) | 1 | ✓ |  |
| 25 | FENABLEMULTENTRY | 启用多单据体 | char(1) | 1 | ✓ |  |
| 26 | FDETAILSDISPLAY | 详情显示 | char(1) | 1 | ✓ |  |
| 27 | FDETAILLINENUM | 单据体行数 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_MOBILEFORMCONFIG.FID` ← `T_BAS_MOBILEFORMCONFIG_L.FID` （Reference_2）
  - `T_BAS_MOBILEFORMCONFIG.FID` ← `T_BAS_MOBILECONFIGMULTENTRY.FID` （Reference_118）
  - `T_BAS_MOBILEFORMCONFIG.FID` ← `T_BAS_MOBILECONFIGEXTOP.FID` （Reference_115）

### 19. `T_KDS_RptDataRule` — T_KDS_RptDataRule(报表数据权限规则)

- 字段 **7** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRuleID | 角色编码 | int | - | ✓ | 被引用→T_KDS_RoleDataRuleMapping.FRoleID; 被引用→T_KDS_RptDataRuleMapping.FRuleID; 被引用→T_KDS_RptDataRule_L.FRuleID |
| 2 | FNumber | 编码 | varchar(80) | 80 | ✓ |  |
| 3 | FFilterSQL | 过滤SQL | ntext | - | ✓ |  |
| 4 | FFilterSetting | 条件设置 | ntext | - |  |  |
| 5 | FDocumentStatus | 数据状态 | char(1) | 1 | ✓ |  |
| 6 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 7 | FIsAll | 所有报表模板所有权 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_KDS_RptDataRule.FRuleID` ← `T_KDS_RoleDataRuleMapping.FRoleID` （RptDataRule_REF_RoleRuleMapping）
  - `T_KDS_RptDataRule.FRuleID` ← `T_KDS_RptDataRuleMapping.FRuleID` （RptDataRule_REF_RptRuleMapping）
  - `T_KDS_RptDataRule.FRuleID` ← `T_KDS_RptDataRule_L.FRuleID` （RptDataRule_REF_L）

### 20. `T_MDL_DOMAINMODETYPE` — t_mdl_domainmodetype(领域模型类型)

- 字段 **10** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 编码 | int | - | ✓ | PK; 被引用→T_MDL_DOMAINMODETYPE_L.FID; 被引用→T_MDL_DOMAINMODELELEMENTMAP.FID; 被引用→T_MDL_DOMAINMODELSUB.FID |
| 2 | FMODELCLASS | model层实现类 | varchar(150) | 150 | ✓ |  |
| 3 | FVIEWCLASS | view层实现类 | varchar(150) | 150 | ✓ |  |
| 4 | FCONTROLLER | controller层实现类 | varchar(150) | 150 | ✓ |  |
| 5 | FMODELEVENTPROXY | model插件代理 | varchar(150) | 150 | ✓ |  |
| 6 | FVIEWEVENTPROXY | view插件代理 | varchar(150) | 150 | ✓ |  |
| 7 | FDESIGNERCLASS | 设计器 | varchar(150) | 150 | ✓ |  |
| 8 | FSEQ | 显示顺序 | int | - | ✓ |  |
| 9 | FIMGKEY | 图标 | varchar(30) | 30 |  |  |
| 10 | FMetadataServiceClass | 元数据读写插件类 | varchar(150) | 150 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_DOMAINMODETYPE.FID` ← `T_MDL_DOMAINMODETYPE_L.FID` （领域模型类型多语言）
  - `T_MDL_DOMAINMODETYPE.FID` ← `T_MDL_DOMAINMODELELEMENTMAP.FID` （引用领域模型）
  - `T_MDL_DOMAINMODETYPE.FID` ← `T_MDL_DOMAINMODELSUB.FID` （子领域引用领域）

### 21. `T_META_FORMENUM` — t_meta_formenum(枚举类型)

- 字段 **2** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 枚举类型编码 | varchar(36) | 36 | ✓ | PK; 被引用→T_META_FORMENUMITEM.FID; 被引用→T_META_FORMENUM_L.FID |
| 2 | FCATEGORY | 枚举分类 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_META_FORMENUM.FID` ← `T_META_FORMENUMITEM.FID` （枚举类型包含项）
  - `T_META_FORMENUM.FID` ← `T_META_FORMENUMITEM.FID` （枚举包括枚举项）
  - `T_META_FORMENUM.FID` ← `T_META_FORMENUM_L.FID` （枚举类型多语言）

### 22. `T_SEC_PERMISSIONOBJECT` — T_SEC_PERMISSIONOBJECT(功能权限对象)

- 字段 **5** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fitemid | 内码 | varchar(36) | 36 | ✓ | 被引用→T_SEC_PERMISSIONOBJECT_L.fitemid; 被引用→T_SEC_PERMISSIONITEM.?; 被引用→T_SEC_FUNCPERMISSION.? |
| 2 | fforbidstatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 3 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | FSUBSYSTEMID | 所属子系统内码 | varchar(36) | 36 | ✓ |  |
| 5 | FISSYSPRESET | 系统内置 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SEC_PERMISSIONOBJECT.fitemid` ← `T_SEC_PERMISSIONOBJECT_L.fitemid` （功能权限对象多语言）
  - `T_SEC_PERMISSIONOBJECT.fitemid` ← `T_SEC_PERMISSIONITEM.?` （包含权限项）
  - `T_SEC_PERMISSIONOBJECT.fitemid` ← `T_SEC_FUNCPERMISSION.?` （引用功能权限）

### 23. `T_WF_ASSIGNHIS` — T_WF_ASSIGNHIS(待办任务_历史)

- 字段 **12** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FASSIGNID | 待办任务内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_ASSIGNHIS_L.FASSIGNID; 被引用→T_WF_APPROVALASSIGNHIS.FASSIGNID; 被引用→T_WF_RECEIVERHIS.FASSIGNID |
| 2 | FPROCINSTID | 流程实例内码 | varchar(36) | 36 | ✓ |  |
| 3 | FACTINSTID | 节点实例内码 | varchar(36) | 36 | ✓ |  |
| 4 | FActionEventId | 动作序号 | int | - | ✓ |  |
| 5 | FSENDERID | 发送人内码 | int | - | ✓ |  |
| 6 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 7 | FCOMPLETEDTIME | 完成时间 | datetime | - |  |  |
| 8 | FSTATUS | 处理状态 | char(1) | 1 | ✓ |  |
| 9 | FRECEIVERNAMES | 接收人名称 | nvarchar(510) | 510 |  |  |
| 10 | FPreApprovalAssignId | 前一任务处理内码 | varchar(36) | 36 |  |  |
| 11 | FYZJMSGID | 云之家消息内码 | varchar(36) | 36 |  |  |
| 12 | FAttachCount | 附件数量 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_ASSIGNHIS.FASSIGNID` ← `T_WF_ASSIGNHIS_L.FASSIGNID` （Reference_19）
  - `T_WF_ASSIGNHIS.FASSIGNID` ← `T_WF_APPROVALASSIGNHIS.FASSIGNID` （REFERENCE_7）
  - `T_WF_ASSIGNHIS.FASSIGNID` ← `T_WF_RECEIVERHIS.FASSIGNID` （待办任务－待办任务接收人）

### 24. `T_WF_CALENDAR` — T_WF_CALENDAR（工作流日历）

- 字段 **13** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_WF_CALENDAR_L.FID; 被引用→T_WF_CALENDARMAP.FID; 被引用→T_WF_CALENDARDATA.FID |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCreatorId | 创建人 | int | - | ✓ |  |
| 4 | FCreateDate | 创建日期 | datetime | - | ✓ |  |
| 5 | FModifierId | 修改人 | int | - | ✓ |  |
| 6 | FModifyDate | 修改日期 | datetime | - | ✓ |  |
| 7 | FDocumentStatus | 数据状态 | char(1) | 1 | ✓ |  |
| 8 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 9 | FCreateOrgId | 创建组织 | int | - | ✓ |  |
| 10 | FUseOrgId | 使用组织 | int | - | ✓ |  |
| 11 | FCalendarTemplateId | 日历模板 | int | - | ✓ |  |
| 12 | FIsShared | 是否共享 | char(1) | 1 | ✓ |  |
| 13 | FTempPredictHours | 当日预计剩余工时(临时计算用) | decimal(10,2) | 10 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_CALENDAR.FID` ← `T_WF_CALENDAR_L.FID` （Reference_104）
  - `T_WF_CALENDAR.FID` ← `T_WF_CALENDARMAP.FID` （Reference_110）
  - `T_WF_CALENDAR.FID` ← `T_WF_CALENDARDATA.FID` （Reference_111）

### 25. `T_MDL_ELEMENTPROPERTY` — t_mdl_elementproperty(元素属性)

- 字段 **16** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 3

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 属性编码 | int | - | ✓ | PK; 被引用→T_MDL_ELEMENTPROPERTY_L.FID; 被引用→T_MDL_DOMAINMODELELPROPMAP.FELEMENTPROPERTYID |
| 2 | FFIELDNAME | 字段名 | varchar(30) | 30 |  |  |
| 3 | FPROPERTYNAME | 属性名 | varchar(30) | 30 | ✓ |  |
| 4 | FVALUETYPE | 值类型 | int | - | ✓ | FK→T_MDL_DBTYPE.FDBTYPEID |
| 5 | FVISIBLE | 可见性 | int | - | ✓ |  |
| 6 | FLOCK | 锁定性 | int | - | ✓ |  |
| 7 | FCHECKRULE | 保存检查规则 | nvarchar(510) | 510 |  |  |
| 8 | FBINDINGFLAGS | 绑定类型 | int | - |  |  |
| 9 | FPROPCLASS | 属性编辑器 | varchar(150) | 150 |  |  |
| 10 | FAFTERCLASS | 值校验组件 | varchar(150) | 150 |  |  |
| 11 | FPROPERTYGROUPID | 属性分组 | int | - | ✓ | FK→T_MDL_ELEMENTPROPERTYGROUP.FID |
| 12 | FEXTPROPERTY | 扩展属性 | int | - | ✓ |  |
| 13 | FMULLANGUAGE | 多语言属性 | int | - | ✓ |  |
| 14 | FLISTITEMELEMENTTYPE | 列表元素类型 | int | - |  |  |
| 15 | FLISTITEMLINKFIELD | 列表链接字段 | varchar(30) | 30 |  |  |
| 16 | FIMPORTLEVEL | 属性的重要性级别 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_ELEMENTPROPERTY.FID` ← `T_MDL_ELEMENTPROPERTY_L.FID` （元素属性多语言）
  - `T_MDL_ELEMENTPROPERTY.FID` ← `T_MDL_DOMAINMODELELPROPMAP.FELEMENTPROPERTYID` （引用属性）
- ⬇️ 引用（作为子表）：
  - `T_MDL_ELEMENTPROPERTY.FPROPERTYGROUPID` → `T_MDL_ELEMENTPROPERTYGROUP.FID` （属性引用分组）
  - `T_MDL_ELEMENTPROPERTY.?` → `T_MDL_ELEMENTPROPERTYGROUP.FLOCALEID` （属性引用分组）
  - `T_MDL_ELEMENTPROPERTY.FVALUETYPE` → `T_MDL_DBTYPE.FDBTYPEID` （属性引用数据类型）

### 26. `T_ASC_DistRuleCondition` — T_ASC_DistRuleCondition(共享任务分配规则_条件)

- 字段 **7** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 内码 | int | - | ✓ | 被引用→T_ASC_DistRuleUser.FEntryId; 被引用→T_ASC_DistRuleCondition_L.FEntryId |
| 2 | FId | 分配规则内码 | int | - | ✓ | FK→T_ASC_DistRule.FId |
| 3 | FSeq | 顺序 | int | - | ✓ |  |
| 4 | FConditionGridJSON | 表格条件(JSON) | ntext | - |  |  |
| 5 | FConditionGridPython | 表格条件(Python) | ntext | - |  |  |
| 6 | FConditionExt | 高级条件(手录) | ntext | - |  |  |
| 7 | FConditionFull | 完整条件(合并) | ntext | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ASC_DistRuleCondition.FEntryId` ← `T_ASC_DistRuleUser.FEntryId` （Reference_99）
  - `T_ASC_DistRuleCondition.FEntryId` ← `T_ASC_DistRuleCondition_L.FEntryId` （Reference_107）
- ⬇️ 引用（作为子表）：
  - `T_ASC_DistRuleCondition.FId` → `T_ASC_DistRule.FId` （Reference_98）

### 27. `T_BAS_BILLTYPE` — T_BAS_BILLTYPE(单据类型表)

- 字段 **23** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLTYPEID | 类型内码 | varchar(36) | 36 | ✓ | 被引用→T_BAS_BILLTYPE_L.FBILLTYPEID; 被引用→T_BAS_BILLTYPEFLDCTL.FBILLTYPEID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FBILLFORMID | 单据 | varchar(36) | 36 | ✓ |  |
| 4 | FISDEFAULT | 默认 | char(1) | 1 | ✓ |  |
| 5 | FBILLCODERULEID | 编码规则内码 | varchar(36) | 36 | ✓ | FK→T_BAS_BILLCODERULE.FRULEID |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 8 | FMODIFIERID | 修改人 | int | - |  |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FCONTROLPRINTCOUNT | 控制打印次数 | char(1) | 1 | ✓ |  |
| 11 | FMAXPRINTCOUNT | 最大打印次数 | smallint | - | ✓ |  |
| 12 | FPRINTAFTERAUDIT | 审核后才允许打印 | char(1) | 1 | ✓ |  |
| 13 | FDOCUMENTSTATUS | 业务状态 | char(1) | 1 | ✓ |  |
| 14 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 15 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 16 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 17 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 18 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 19 | FDEFPRINTTEMPLATE | 套打模板 | varchar(255) | 255 |  |  |
| 20 | FISSYSPRESET | 系统预设 | char(1) | 1 | ✓ |  |
| 21 | FParaSettingXML | 参数设置xml | xml | - |  |  |
| 22 | FLAYOUTSOLUTION | 单据布局方案 | varchar(36) | 36 |  |  |
| 23 | FDEFWNREPORTTEMPLATE | 默认报表模板 | varchar(36) | 36 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_BILLTYPE.FBILLTYPEID` ← `T_BAS_BILLTYPE_L.FBILLTYPEID` （reference_71）
  - `T_BAS_BILLTYPE.FBILLTYPEID` ← `T_BAS_BILLTYPEFLDCTL.FBILLTYPEID` （reference_73）
- ⬇️ 引用（作为子表）：
  - `T_BAS_BILLTYPE.FBILLCODERULEID` → `T_BAS_BILLCODERULE.FRULEID` （reference_11）

### 28. `T_BF_DEFVERSION` — t_bf_defversion(业务流程定义版本)

- 字段 **23** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 流程定义版本内码 | varchar(36) | 36 | ✓ | PK; 被引用→T_BF_DEFVERSIONLOOKUP.FID; 被引用→T_BF_DEFVERSION_L.FID |
| 2 | FMODELTYPEID | 领域模型类型编码 | int | - |  |  |
| 3 | FSUBSYSID | 子系统编码 | varchar(36) | 36 |  |  |
| 4 | FMODELTYPESUBID | 子领域编码 | int | - |  |  |
| 5 | FVERSION | 时间戳版本 | varchar(20) | 20 |  |  |
| 6 | FISTEMPLATE | 是否模版 | int | - |  |  |
| 7 | FKERNELXML | 通用版本XML | xml | - |  |  |
| 8 | FBASEOBJECTID | 基类的唯一标识 | varchar(36) | 36 |  |  |
| 9 | FDEVTYPE | 开发类型（扩展包、二次开发而成） | smallint | - | ✓ |  |
| 10 | FSUPPLIERNAME | 供应商名称 | varchar(100) | 100 |  |  |
| 11 | FPASSWORD | 供应商密码 | image | - |  |  |
| 12 | FINHERITPATH | 继承路径 | nvarchar(255) | 255 | ✓ |  |
| 13 | FMODIFIERID | 最后修改人 | int | - |  |  |
| 14 | FMODIFYDATE | 最后修改日期 | datetime | - |  |  |
| 15 | FCOMPUTERINFO | 修改该业务对象的机器信息 | varchar(255) | 255 |  |  |
| 16 | FOBJECTTYPEID | 入口单据 | varchar(36) | 36 |  |  |
| 17 | FPROCDEFID | 流程定义内码 | varchar(36) | 36 |  | FK→T_BF_PROCDEF.FID |
| 18 | FDESIGNERXML | 工作流设计器xml | xml | - |  |  |
| 19 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 20 | FNVersion | 版本号编码 | varchar(30) | 30 |  |  |
| 21 | FISDEFAULT | 默认版本 | char(1) | 1 |  |  |
| 22 | FPackageId | 扩展包Id | varchar(36) | 36 |  |  |
| 23 | FMAINVERSION | 主数据版本 | varchar(100) | 100 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BF_DEFVERSION.FID` ← `T_BF_DEFVERSIONLOOKUP.FID` （业务流程版本--检索）
  - `T_BF_DEFVERSION.FID` ← `T_BF_DEFVERSION_L.FID` （业务流程版本--多语言）
- ⬇️ 引用（作为子表）：
  - `T_BF_DEFVERSION.FPROCDEFID` → `T_BF_PROCDEF.FID` （业务流程定义－版本）

### 29. `T_META_CONSOLEDETAIL` — t_meta_consoledetail(明细功能菜单表)

- 字段 **18** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILFUNCID | 明细菜单编码 | varchar(50) | 50 | ✓ | 被引用→T_META_MENUFUNC.FMENUID; 被引用→T_META_CONSOLEDETAIL_L.FDETAILFUNCID |
| 2 | FSUBFUNCID | 模块菜单编码 | varchar(50) | 50 | ✓ | FK→T_META_CONSOLESUBFUNC.FSUBFUNCID |
| 3 | FNUMBER | 明细菜单代码 | nvarchar(50) | 50 | ✓ |  |
| 4 | fobjectid | 业务对象 | varchar(36) | 36 | ✓ |  |
| 5 | ftype | 类型 | varchar(50) | 50 | ✓ |  |
| 6 | fstatus | 状态 | char(1) | 1 | ✓ |  |
| 7 | FAuthPMObjectTypeId | 验证权限的业务对象内码 | varchar(180) | 180 |  |  |
| 8 | fpermissionitemid | 权限内码 | varchar(36) | 36 | ✓ |  |
| 9 | fseq | 序号 | int | - | ✓ |  |
| 10 | fparam | 参数 | nvarchar(512) | 512 |  |  |
| 11 | fcustomparams | 自定义参数 | nvarchar(512) | 512 |  |  |
| 12 | FThumb | 缩略图 | varchar(80) | 80 |  |  |
| 13 | FLEVEL | 级别 | int | - |  |  |
| 14 | FVisible | 可见性 | int | - |  |  |
| 15 | FFunctionGroup | 分组 | int | - |  |  |
| 16 | FHtmlStatus | html发布状态 | char(1) | 1 |  |  |
| 17 | FExcelStatus | Excel发布状态 | char(1) | 1 |  |  |
| 18 | FH5OBJECTID | 业务对象H5布局 | varchar(36) | 36 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_META_CONSOLEDETAIL.FDETAILFUNCID` ← `T_META_MENUFUNC.FMENUID` （菜单的调用功能参数）
  - `T_META_CONSOLEDETAIL.FDETAILFUNCID` ← `T_META_CONSOLEDETAIL_L.FDETAILFUNCID` （明细菜单多语言）
- ⬇️ 引用（作为子表）：
  - `T_META_CONSOLEDETAIL.FSUBFUNCID` → `T_META_CONSOLESUBFUNC.FSUBFUNCID` （模块菜单包括明细功能）

### 30. `T_META_CONSOLESUBFUNC` — t_meta_consolesubfunc(模块菜单)

- 字段 **5** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSUBFUNCID | 模块菜单编码 | varchar(36) | 36 | ✓ | 被引用→T_META_CONSOLESUBFUNC_L.FSUBFUNCID; 被引用→T_META_CONSOLEDETAIL.FSUBFUNCID |
| 2 | FNUMBER | 模块代码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FSUBSYSTEMID | 子系统编码 | nvarchar(36) | 36 | ✓ | FK→T_META_SUBSYSTEM.FID |
| 4 | FSEQ | 序号 | int | - | ✓ |  |
| 5 | FISDEFAULT | 是否系统预置 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_META_CONSOLESUBFUNC.FSUBFUNCID` ← `T_META_CONSOLESUBFUNC_L.FSUBFUNCID` （模块菜单多语言）
  - `T_META_CONSOLESUBFUNC.FSUBFUNCID` ← `T_META_CONSOLEDETAIL.FSUBFUNCID` （模块菜单包括明细功能）
- ⬇️ 引用（作为子表）：
  - `T_META_CONSOLESUBFUNC.FSUBSYSTEMID` → `T_META_SUBSYSTEM.FID` （子系统包含模块）

### 31. `T_META_SUBSYSTEM` — t_meta_subsystem(子系统)

- 字段 **10** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 子系统编码 | varchar(36) | 36 | ✓ | PK; 被引用→T_META_SUBSYSTEM_L.FID; 被引用→T_META_CONSOLESUBFUNC.FSUBSYSTEMID |
| 2 | FTOPCLASSID | 子系统分组编码 | varchar(36) | 36 | ✓ | FK→T_META_TOPCLASS.FTOPCLASSID |
| 3 | FNUMBER | 子系统代码 | nvarchar(50) | 50 |  |  |
| 4 | FSEQ | 顺序 | int | - |  |  |
| 5 | FVISIBLE | 可见性 | int | - |  |  |
| 6 | FISDEFAULT | 是否系统预置 | int | - | ✓ |  |
| 7 | FCHECKBOX | 是否选中 | smallint | - |  |  |
| 8 | FMapSCCMetaFolder | 子系统映射SCC上元数据目 | nvarchar(500) | 500 |  |  |
| 9 | FFuncPermissionCtrl | 是否功能权限控制 | char(1) | 1 | ✓ |  |
| 10 | FFieldPermissionCtrl | 是否字段权限控制 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_META_SUBSYSTEM.FID` ← `T_META_SUBSYSTEM_L.FID` （子系统多语言）
  - `T_META_SUBSYSTEM.FID` ← `T_META_CONSOLESUBFUNC.FSUBSYSTEMID` （子系统包含模块）
- ⬇️ 引用（作为子表）：
  - `T_META_SUBSYSTEM.FTOPCLASSID` → `T_META_TOPCLASS.FTOPCLASSID` （子系统分组包含子系统）

### 32. `T_ORG_AFFILIATION` — t_org_affiliation(组织隶属关系)

- 字段 **17** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAFFILIATIONID | 内码 | int | - | ✓ | 被引用→t_org_affiliation_l.FAFFILIATIONID; 被引用→t_org_affiliationentry.FAFFILIATIONID |
| 2 | FNUMBER | 方案代码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FTYPE | 方案类型 | int | - | ✓ |  |
| 4 | FROOTORGID | 顶层组织内码 | int | - | ✓ | FK→t_org_organizations.FORGID |
| 5 | FENDDATE | 终止日期 | datetime | - |  |  |
| 6 | FSTARTDATE | 启用日期 | datetime | - |  |  |
| 7 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 8 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 11 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 13 | FFORBIDORID | 禁用人 | int | - | ✓ |  |
| 14 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 15 | FISDEFAULT | 默认 | char(1) | 1 | ✓ |  |
| 16 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 17 | FAUDITDATE | 审核日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ORG_AFFILIATION.FAFFILIATIONID` ← `t_org_affiliation_l.FAFFILIATIONID` （组织隶属关系多语言）
  - `T_ORG_AFFILIATION.FAFFILIATIONID` ← `t_org_affiliationentry.FAFFILIATIONID` （组织隶属关系明细）
- ⬇️ 引用（作为子表）：
  - `T_ORG_AFFILIATION.FROOTORGID` → `t_org_organizations.FORGID` （组织隶属关系引用组织）

### 33. `T_SEC_PERMISSIONITEM` — T_SEC_PERMISSIONITEM(功能权限项)

- 字段 **7** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FITEMID | 权限项内码 | varchar(36) | 36 | ✓ | 被引用→T_SEC_PERMISSIONITEM_L.FITEMID; 被引用→T_SEC_FUNCPERMISSION.FITEMID |
| 2 | fforbidstatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 3 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(200) | 200 | ✓ |  |
| 5 | fseq | 授权顺序 | int | - | ✓ |  |
| 6 | FGROUP | 分组 | varchar(20) | 20 |  |  |
| 7 | FISSYSPRESET | 系统内置 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SEC_PERMISSIONITEM.FITEMID` ← `T_SEC_PERMISSIONITEM_L.FITEMID` （功能权限项多语言）
  - `T_SEC_PERMISSIONITEM.FITEMID` ← `T_SEC_FUNCPERMISSION.FITEMID` （引用权限项）
- ⬇️ 引用（作为子表）：
  - `T_SEC_PERMISSIONITEM.?` → `T_SEC_PERMISSIONOBJECT.fitemid` （包含权限项）

### 34. `T_WF_ACTINST` — T_WF_ACTINST(节点实例)

- 字段 **10** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACTINSTID | 节点实例内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_ACTIONEVENTLOG.FACTINSTID; 被引用→T_WF_ACTINST_L.FACTINSTID |
| 2 | FPROCINSTID | 流程实例内码 | varchar(36) | 36 | ✓ | FK→T_WF_PROCINST.FPROCINSTID |
| 3 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 4 | FACTIVITYID | 节点定义Id | int | - |  |  |
| 5 | FBACKACTINSTIDS | 经过节点实例Id | ntext | - |  |  |
| 6 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 7 | FCOMPLETEDTIME | 完成时间 | datetime | - |  |  |
| 8 | FLASTACTIONEVENTID | 上次动作Id | int | - |  |  |
| 9 | FVARINSTLIST | 节点变量Xml | xml | - |  |  |
| 10 | FPreLineIds | 流入前置连线Id | nvarchar(500) | 500 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_ACTINST.FACTINSTID` ← `T_WF_ACTIONEVENTLOG.FACTINSTID` （Reference_57）
  - `T_WF_ACTINST.FACTINSTID` ← `T_WF_ACTINST_L.FACTINSTID` （Reference_56）
- ⬇️ 引用（作为子表）：
  - `T_WF_ACTINST.FPROCINSTID` → `T_WF_PROCINST.FPROCINSTID` （Reference_14）

### 35. `T_WF_ACTINSTHIS` — T_WF_ACTINSTHIS(节点实例_历史)

- 字段 **10** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACTINSTID | 节点实例内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_ACTIONEVENTLOGHIS.FACTINSTID; 被引用→T_WF_ACTINSTHIS_L.FACTINSTID |
| 2 | FPROCINSTID | 流程实例内码 | varchar(36) | 36 | ✓ | FK→T_WF_PROCINSTHIS.FPROCINSTID |
| 3 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 4 | FACTIVITYID | 节点定义Id | int | - |  |  |
| 5 | FBACKACTINSTIDS | 经过节点实例Id | ntext | - |  |  |
| 6 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 7 | FCOMPLETEDTIME | 完成时间 | datetime | - |  |  |
| 8 | FLASTACTIONEVENTID | 上次动作Id | int | - |  |  |
| 9 | FVARINSTLIST | 节点变量Xml | xml | - |  |  |
| 10 | FPreLineIds | 流入前置连线Id | nvarchar(500) | 500 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_ACTINSTHIS.FACTINSTID` ← `T_WF_ACTIONEVENTLOGHIS.FACTINSTID` （Reference_57）
  - `T_WF_ACTINSTHIS.FACTINSTID` ← `T_WF_ACTINSTHIS_L.FACTINSTID` （Reference_56）
- ⬇️ 引用（作为子表）：
  - `T_WF_ACTINSTHIS.FPROCINSTID` → `T_WF_PROCINSTHIS.FPROCINSTID` （Reference_14）

### 36. `T_WF_APPROVALASSIGN` — T_WF_APPROVALASSIGN(审批任务)

- 字段 **42** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAPPROVALASSIGNID | 审批任务内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_APPROVALASSIGN_L.FAPPROVALASSIGNID; 被引用→T_WF_APPROVALITEM.FAPPROVALASSIGNID |
| 2 | FASSIGNID | 待办任务内码 | varchar(36) | 36 | ✓ | FK→T_WF_ASSIGN.FASSIGNID |
| 3 | FOBJECTTYPEID | 业务对象内码 | varchar(36) | 36 | ✓ |  |
| 4 | FKEYVALUE | 业务数据主键值 | varchar(36) | 36 | ✓ |  |
| 5 | FPOLICYXML | 审批策略xml | xml | - |  |  |
| 6 | FAPPROVALACTION | 审批选项 | xml | - |  |  |
| 7 | FVARIABLENAME | 审批结果变量名 | nvarchar(100) | 100 |  |  |
| 8 | FDEFAULTRESULT | 默认审批结果项 | nvarchar(100) | 100 |  |  |
| 9 | FRESULT | 审批结果项 | nvarchar(100) | 100 |  |  |
| 10 | FOperationNumber | 执行的操作 | nvarchar(100) | 100 | ✓ |  |
| 11 | FDISPOSITION | 意见备注 | nvarchar(255) | 255 |  |  |
| 12 | FISLOCKED | 是否锁定 | char(1) | 1 | ✓ |  |
| 13 | FLOCKEDUSERID | 锁定人内码 | int | - |  |  |
| 14 | FISALLOWLOCK | 是否允许锁定 | char(1) | 1 | ✓ |  |
| 15 | FISALLOWFORWARD | 是否允许转发 | char(1) | 1 | ✓ |  |
| 16 | FISALLOWBATCHDEAL | 是否可以批量处理 | char(1) | 1 | ✓ |  |
| 17 | FCanSpecifyNext | 允许指定下一步处理人 | char(1) | 1 | ✓ |  |
| 18 | FCanAddParticipant | 允许增加参与人 | char(1) | 1 | ✓ |  |
| 19 | FDEALTIME | 处理时间 | datetime | - | ✓ |  |
| 20 | FNoticeType | 通知方式 | smallint | - | ✓ |  |
| 21 | FSendMailTime | 邮件通知延迟小时 | smallint | - | ✓ |  |
| 22 | FSendSMSTime | 短信通知延迟小时 | smallint | - | ✓ |  |
| 23 | FMailNoticeStatus | 邮件通知状态 | char(1) | 1 | ✓ |  |
| 24 | FSMSNoticeStatus | 短信通知状态 | char(1) | 1 | ✓ |  |
| 25 | FTimeoutDeal | 启用超时处理 | char(1) | 1 | ✓ |  |
| 26 | FTimeoutHours | 超时时间小时 | smallint | - | ✓ |  |
| 27 | FTimeoutStrategy | 超时策略 | smallint | - |  |  |
| 28 | FAutoApproval | 超时自动审批项 | nvarchar(20) | 20 |  |  |
| 29 | FTimeoutDealWith | 超时处理人 | int | - |  |  |
| 30 | FIsAllowPassRound | 是否允许传阅 | char(1) | 1 | ✓ |  |
| 31 | FSendXunTongTime | 云之家通知延迟小时 | smallint | - | ✓ |  |
| 32 | FXunTongNoticeStatus | 云之家通知状态 | char(1) | 1 | ✓ |  |
| 33 | FHasAddsign | 是否有加签 | char(1) | 1 | ✓ |  |
| 34 | FIsAllowAddsign | 是否允许加签 | char(1) | 1 | ✓ |  |
| 35 | FRejectReturnAct | 重新提交时跳回本节点 | int | - | ✓ |  |
| 36 | FSendMailMinute | 邮件通知延迟分钟 | smallint | - | ✓ |  |
| 37 | FSendSMSMinute | 短信通知延迟分钟 | smallint | - | ✓ |  |
| 38 | FTimeoutMinute | 超时时间分钟 | smallint | - | ✓ |  |
| 39 | FSendXunTongMinute | 云之家通知延迟分钟 | smallint | - | ✓ |  |
| 40 | FCalendarId | 应用日历 | int | - | ✓ |  |
| 41 | FDealDateHours | 任务限期当日预计用时(H) | decimal(10,2) | 10 | ✓ |  |
| 42 | FCostHours | 任务总耗时(H) | decimal(10,2) | 10 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_APPROVALASSIGN.FAPPROVALASSIGNID` ← `T_WF_APPROVALASSIGN_L.FAPPROVALASSIGNID` （Reference_24）
  - `T_WF_APPROVALASSIGN.FAPPROVALASSIGNID` ← `T_WF_APPROVALITEM.FAPPROVALASSIGNID` （待办任务－待办任务处理明细）
- ⬇️ 引用（作为子表）：
  - `T_WF_APPROVALASSIGN.FASSIGNID` → `T_WF_ASSIGN.FASSIGNID` （REFERENCE_7）

### 37. `T_WF_APPROVALASSIGNHIS` — T_WF_APPROVALASSIGNHIS(审批任务_历史)

- 字段 **42** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAPPROVALASSIGNID | 审批任务内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_APPROVALASSIGNHIS_L.FAPPROVALASSIGNID; 被引用→T_WF_APPROVALITEMHIS.FAPPROVALASSIGNID |
| 2 | FASSIGNID | 待办任务内码 | varchar(36) | 36 | ✓ | FK→T_WF_ASSIGNHIS.FASSIGNID |
| 3 | FOBJECTTYPEID | 业务对象内码 | varchar(36) | 36 | ✓ |  |
| 4 | FKEYVALUE | 业务数据主键值 | varchar(36) | 36 | ✓ |  |
| 5 | FPOLICYXML | 审批策略xml | xml | - |  |  |
| 6 | FAPPROVALACTION | 审批选项 | xml | - |  |  |
| 7 | FVARIABLENAME | 审批结果变量名 | nvarchar(100) | 100 |  |  |
| 8 | FDEFAULTRESULT | 默认审批结果项 | nvarchar(100) | 100 |  |  |
| 9 | FRESULT | 审批结果项 | nvarchar(100) | 100 |  |  |
| 10 | FOperationNumber | 执行的操作 | nvarchar(100) | 100 | ✓ |  |
| 11 | FDISPOSITION | 意见备注 | nvarchar(255) | 255 |  |  |
| 12 | FISLOCKED | 是否锁定 | char(1) | 1 | ✓ |  |
| 13 | FLOCKEDUSERID | 锁定人内码 | int | - |  |  |
| 14 | FISALLOWLOCK | 是否允许锁定 | char(1) | 1 | ✓ |  |
| 15 | FISALLOWFORWARD | 是否允许转发 | char(1) | 1 | ✓ |  |
| 16 | FISALLOWBATCHDEAL | 是否可以批量处理 | char(1) | 1 | ✓ |  |
| 17 | FTimeoutDeal | 启用超时处理 | char(1) | 1 | ✓ |  |
| 18 | FNoticeType | 通知方式 | int | - | ✓ |  |
| 19 | FDEALTIME | 处理时间小时 | datetime | - | ✓ |  |
| 20 | FSendMailTime | 邮件通知延迟小时 | int | - | ✓ |  |
| 21 | FSendSMSTime | 短信通知延迟小时 | int | - | ✓ |  |
| 22 | FCanSpecifyNext | 允许指定下一步处理人 | char(1) | 1 | ✓ |  |
| 23 | FMailNoticeStatus | 邮件通知状态 | char(1) | 1 | ✓ |  |
| 24 | FSMSNoticeStatus | 短信通知状态 | char(1) | 1 | ✓ |  |
| 25 | FTimeoutHours | 超时时间 | smallint | - | ✓ |  |
| 26 | FTimeoutStrategy | 超时策略 | smallint | - |  |  |
| 27 | FAutoApproval | 超时自动审批项 | nvarchar(20) | 20 |  |  |
| 28 | FTimeoutDealWith | 超时处理人 | int | - |  |  |
| 29 | FCanAddParticipant | 允许增加参与人 | char(1) | 1 | ✓ |  |
| 30 | FIsAllowPassRound | 是否允许传阅 | char(1) | 1 | ✓ |  |
| 31 | FRejectReturnAct | 重新提交时跳回本节点 | int | - | ✓ |  |
| 32 | FSendMailMinute | 邮件通知延迟分钟 | smallint | - | ✓ |  |
| 33 | FSendSMSMinute | 短信通知延迟分钟 | smallint | - | ✓ |  |
| 34 | FTimeoutMinute | 超时时间分钟 | smallint | - | ✓ |  |
| 35 | FHasAddsign | 是否有加签 | char(1) | 1 | ✓ |  |
| 36 | FIsAllowAddsign | 是否允许加签 | char(1) | 1 | ✓ |  |
| 37 | FSendXunTongTime | 云之家通知延迟小时 | smallint | - | ✓ |  |
| 38 | FSendXunTongMinute | 云之家通知延迟分钟 | smallint | - | ✓ |  |
| 39 | FXUNTONGNOTICESTATUS | 云之家通知状态 | char(1) | 1 | ✓ |  |
| 40 | FCalendarId | 应用日历 | int | - | ✓ |  |
| 41 | FDealDateHours | 任务限期当日预计用时(H) | decimal(10,2) | 10 | ✓ |  |
| 42 | FCostHours | 任务总耗时(H) | decimal(10,2) | 10 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_APPROVALASSIGNHIS.FAPPROVALASSIGNID` ← `T_WF_APPROVALASSIGNHIS_L.FAPPROVALASSIGNID` （Reference_24）
  - `T_WF_APPROVALASSIGNHIS.FAPPROVALASSIGNID` ← `T_WF_APPROVALITEMHIS.FAPPROVALASSIGNID` （待办任务－待办任务处理明细）
- ⬇️ 引用（作为子表）：
  - `T_WF_APPROVALASSIGNHIS.FASSIGNID` → `T_WF_ASSIGNHIS.FASSIGNID` （REFERENCE_7）

### 38. `T_WF_DEFVERSION` — T_WF_DEFVERSION(工作流定义版本)

- 字段 **9** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FVERSIONID | 流程定义版本内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_DEFVERSION_L.FVERSIONID; 被引用→T_WF_PROCINST.FVERSIONID |
| 2 | FPROCDEFID | 流程定义内码 | varchar(36) | 36 | ✓ | FK→T_WF_PROCDEF.FPROCDEFID |
| 3 | FVERSIONCODE | 流程定义版本号 | varchar(20) | 20 | ✓ |  |
| 4 | FDESIGNERXML | 工作流设计器xml | xml | - |  |  |
| 5 | FDEFINITIONXML | 流程定义xml | xml | - |  |  |
| 6 | FVERSION | 版本号 | nvarchar(20) | 20 |  |  |
| 7 | FCREATORID | 创建人 | int | - | ✓ |  |
| 8 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 9 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_DEFVERSION.FVERSIONID` ← `T_WF_DEFVERSION_L.FVERSIONID` （工作流版本－多语言）
  - `T_WF_DEFVERSION.FVERSIONID` ← `T_WF_PROCINST.FVERSIONID` （流程定义版本－流程实例）
- ⬇️ 引用（作为子表）：
  - `T_WF_DEFVERSION.FPROCDEFID` → `T_WF_PROCDEF.FPROCDEFID` （工作流定义－版本）

### 39. `T_WF_TESTACTINST` — T_WF_TESTACTINST(测试流程节点实例)

- 字段 **10** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACTINSTID | 节点实例内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_TESTACTIONEVENTLOG.FACTINSTID; 被引用→T_WF_TESTACTINST_L.FACTINSTID |
| 2 | FPROCINSTID | 流程实例内码 | varchar(36) | 36 | ✓ | FK→T_WF_TESTPROCINST.FPROCINSTID |
| 3 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 4 | FACTIVITYID | 节点定义Id | int | - |  |  |
| 5 | FBACKACTINSTIDS | 经过节点实例Id | ntext | - |  |  |
| 6 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 7 | FCOMPLETEDTIME | 完成时间 | datetime | - |  |  |
| 8 | FLASTACTIONEVENTID | 上次动作Id | int | - |  |  |
| 9 | FVARINSTLIST | 节点变量Xml | xml | - |  |  |
| 10 | FPreLineIds | 流入前置连线Id | nvarchar(500) | 500 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_TESTACTINST.FACTINSTID` ← `T_WF_TESTACTIONEVENTLOG.FACTINSTID` （Reference_67）
  - `T_WF_TESTACTINST.FACTINSTID` ← `T_WF_TESTACTINST_L.FACTINSTID` （Reference_66）
- ⬇️ 引用（作为子表）：
  - `T_WF_TESTACTINST.FPROCINSTID` → `T_WF_TESTPROCINST.FPROCINSTID` （Reference_65）

### 40. `t_wf_prclaunchconfig` — t_wf_prclaunchconfig(流程模板配置明细)

- 字段 **9** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | ftmpid | 模板ID | int | - |  | FK→t_wf_template.ftmpid |
| 2 | ftmpdetailid | 配置ID | int | - | ✓ | 被引用→t_WF_PrcCustomizedConfig.?; 被引用→t_wf_prclaunchconfig_l.ftmpdetailid |
| 3 | fdefaultprc | 默认启动流程标识 | char(1) | 1 |  |  |
| 4 | FPROCDEFID | 流程ID | varchar(36) | 36 |  |  |
| 5 | FVERSIONID | 流程版本ID | varchar(36) | 36 |  |  |
| 6 | flaunchvalue | 启动条件 | ntext | - |  |  |
| 7 | FLAUNCHFILTER | 启动过滤条件 | ntext | - |  |  |
| 8 | FLAUNCHCONDITION | 启动表达式条件 | varchar(500) | 500 |  |  |
| 9 | FROWFORBID | 禁用 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_wf_prclaunchconfig.ftmpdetailid` ← `t_WF_PrcCustomizedConfig.?` （Reference_49）
  - `t_wf_prclaunchconfig.ftmpdetailid` ← `t_wf_prclaunchconfig_l.ftmpdetailid` （Reference_43）
- ⬇️ 引用（作为子表）：
  - `t_wf_prclaunchconfig.ftmpid` → `t_wf_template.ftmpid` （Reference_44）

### 41. `T_ASC_Assign` — T_ASC_Assign(共享任务池)

- 字段 **20** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FASCAssignId | 内码 | int | - | ✓ | 被引用→T_ASC_Receiver.FASCAssignId; 被引用→T_ASC_AssignFreeze.FASCAssignId |
| 2 | FProcInstId | 流程实例内码 | varchar(36) | 36 | ✓ |  |
| 3 | FAssignId | 流程任务内码 | varchar(36) | 36 | ✓ |  |
| 4 | FShareCenterId | 共享中心组织内码 | int | - | ✓ |  |
| 5 | FShareCenterWork | 共享中心职责内码 | varchar(36) | 36 | ✓ |  |
| 6 | FStatus | 状态 | smallint | - | ✓ |  |
| 7 | FDistPolicyId | 采用的分配策略内码 | int | - | ✓ |  |
| 8 | FDistRuleId | 采用的分配规则内码 | int | - | ✓ |  |
| 9 | FPriority | 优先级 | smallint | - | ✓ |  |
| 10 | FCreateTime | 任务创建时间 | datetime | - |  |  |
| 11 | FCompletedTime | 任务完成时间 | datetime | - |  |  |
| 12 | FFirstDistTime | 首次分配时间 | datetime | - |  |  |
| 13 | FFirstDistRemainHours | 首次分配当日预计用时(H) | decimal(10,2) | 10 | ✓ |  |
| 14 | FLastFreezeTime | 最后冻结时间 | datetime | - |  |  |
| 15 | FTimeLimit | 任务时限(小时) | decimal(10,2) | 10 | ✓ |  |
| 16 | FFreezeDuration | 冻结时长(小时) | decimal(10,2) | 10 | ✓ |  |
| 17 | FRemainDuration | 结果剩余时长(小时) | decimal(10,2) | 10 | ✓ |  |
| 18 | FIsOvertime | 结果是否超时 | char(1) | 1 | ✓ |  |
| 19 | FTitle | 标题 | nvarchar(100) | 100 |  |  |
| 20 | FContent | 内容 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ASC_Assign.FASCAssignId` ← `T_ASC_Receiver.FASCAssignId` （Reference_1）
  - `T_ASC_Assign.FASCAssignId` ← `T_ASC_AssignFreeze.FASCAssignId` （Reference_38）

### 42. `T_ASC_AssignHis` — T_ASC_AssignHis(共享任务池_历史)

- 字段 **20** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FASCAssignId | 内码 | int | - | ✓ | 被引用→T_ASC_ReceiverHis.FASCAssignId; 被引用→T_ASC_AssignFreezeHis.FASCAssignId |
| 2 | FProcInstId | 流程实例内码 | varchar(36) | 36 | ✓ |  |
| 3 | FAssignId | 流程任务内码 | varchar(36) | 36 | ✓ |  |
| 4 | FShareCenterId | 共享中心组织内码 | int | - | ✓ |  |
| 5 | FShareCenterWork | 共享中心职责内码 | varchar(36) | 36 | ✓ |  |
| 6 | FStatus | 状态 | smallint | - | ✓ |  |
| 7 | FDistPolicyId | 采用的分配策略内码 | int | - | ✓ |  |
| 8 | FDistRuleId | 采用的分配规则内码 | int | - | ✓ |  |
| 9 | FPriority | 优先级 | smallint | - | ✓ |  |
| 10 | FCreateTime | 任务创建时间 | datetime | - |  |  |
| 11 | FCompletedTime | 任务完成时间 | datetime | - |  |  |
| 12 | FFirstDistTime | 首次分配时间 | datetime | - |  |  |
| 13 | FFirstDistRemainHours | 首次分配当日预计用时(H) | decimal(10,2) | 10 | ✓ |  |
| 14 | FLastFreezeTime | 最后冻结时间 | datetime | - |  |  |
| 15 | FTimeLimit | 任务时限(小时) | decimal(10,2) | 10 | ✓ |  |
| 16 | FFreezeDuration | 冻结时长(小时) | decimal(10,2) | 10 | ✓ |  |
| 17 | FRemainDuration | 结果剩余时长(小时) | decimal(10,2) | 10 | ✓ |  |
| 18 | FIsOvertime | 结果是否超时 | char(1) | 1 | ✓ |  |
| 19 | FTitle | 标题 | nvarchar(100) | 100 |  |  |
| 20 | FContent | 内容 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ASC_AssignHis.FASCAssignId` ← `T_ASC_ReceiverHis.FASCAssignId` （Reference_100）
  - `T_ASC_AssignHis.FASCAssignId` ← `T_ASC_AssignFreezeHis.FASCAssignId` （Reference_103）

### 43. `T_ASC_BusEntrust` — T_ASC_BusEntrust（业务委托）

- 字段 **10** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_ASC_BusEntrust_L.FID; 被引用→T_ASC_BusEntrustEntry.FId |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FShareCenterId | 共享中心 | int | - | ✓ |  |
| 4 | FShareCenterType | 共享中心分类 | varchar(36) | 36 | ✓ |  |
| 5 | FCreatorId | 创建人 | int | - | ✓ |  |
| 6 | FCreateDate | 创建日期 | datetime | - | ✓ |  |
| 7 | FModifierId | 修改人 | int | - | ✓ |  |
| 8 | FModifyDate | 修改日期 | datetime | - | ✓ |  |
| 9 | FDocumentStatus | 数据状态 | char(1) | 1 | ✓ |  |
| 10 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ASC_BusEntrust.FID` ← `T_ASC_BusEntrust_L.FID` （Reference_104）
  - `T_ASC_BusEntrust.FID` ← `T_ASC_BusEntrustEntry.FId` （Reference_105）

### 44. `T_ASC_DistPolicy` — T_ASC_DistPolicy(共享任务分配策略)

- 字段 **19** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 内码 | int | - | ✓ | 被引用→T_ASC_DistPolicy_L.FId; 被引用→T_ASC_DistPolicyObjs.FId |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FShareCenterId | 共享中心组织内码 | int | - | ✓ |  |
| 4 | FshareCenterType | 共享中心分类内码 | varchar(36) | 36 | ✓ |  |
| 5 | FShareCenterWork | 共享中心职责内码 | varchar(36) | 36 | ✓ |  |
| 6 | FByTime | 按时分配 | char(1) | 1 | ✓ |  |
| 7 | FHours | 间隔小时 | decimal(10,2) | 10 | ✓ |  |
| 8 | FByQty | 按量分配 | char(1) | 1 | ✓ |  |
| 9 | FQty | 积累任务数量 | int | - | ✓ |  |
| 10 | FTimeLimit | 普通任务时限(小时) | decimal(10,2) | 10 | ✓ |  |
| 11 | FExpressTimeLimit | 加急任务时限(小时) | decimal(10,2) | 10 | ✓ |  |
| 12 | FDiffByObjectType | 按单据隔离 | char(1) | 1 | ✓ |  |
| 13 | FCreatorId | 创建人 | int | - | ✓ |  |
| 14 | FCreateDate | 创建时间 | datetime | - | ✓ |  |
| 15 | FModifierId | 修改人 | int | - | ✓ |  |
| 16 | FModifyDate | 修改时间 | datetime | - | ✓ |  |
| 17 | FDocumentStatus | 数据状态 | char(1) | 1 | ✓ |  |
| 18 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 19 | FIsBalance | 均衡分配 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ASC_DistPolicy.FId` ← `T_ASC_DistPolicy_L.FId` （Reference_92）
  - `T_ASC_DistPolicy.FId` ← `T_ASC_DistPolicyObjs.FId` （Reference_93）

### 45. `T_ASC_DistRule` — T_ASC_DistRule(共享任务分配规则)

- 字段 **14** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 内码 | int | - | ✓ | 被引用→T_ASC_DistRule_L.FId; 被引用→T_ASC_DistRuleCondition.FId |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FPriority | 优先级 | smallint | - | ✓ |  |
| 4 | FShareCenterId | 共享中心组织内码 | int | - | ✓ |  |
| 5 | FshareCenterType | 共享中心分类内码 | varchar(36) | 36 |  |  |
| 6 | FShareCenterWork | 共享中心职责内码 | varchar(36) | 36 |  |  |
| 7 | FObjectTypeId | 单据 | varchar(36) | 36 |  |  |
| 8 | FCreatorId | 创建人 | int | - |  |  |
| 9 | FCreateDate | 创建时间 | datetime | - |  |  |
| 10 | FModifierId | 修改人 | int | - |  |  |
| 11 | FModifyDate | 修改时间 | datetime | - |  |  |
| 12 | FDocumentStatus | 数据状态 | char(1) | 1 | ✓ |  |
| 13 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 14 | FIsBalance | 均衡分配 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ASC_DistRule.FId` ← `T_ASC_DistRule_L.FId` （Reference_94）
  - `T_ASC_DistRule.FId` ← `T_ASC_DistRuleCondition.FId` （Reference_98）

### 46. `T_ASC_ScanPoint` — T_ASC_ScanPoint（扫描点）

- 字段 **9** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_ASC_ScanPoint_L.FID; 被引用→T_ASC_SCANPOINTORG.FID |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FFlag | 唯一标识 | nvarchar(50) | 50 | ✓ |  |
| 4 | FCreatorId | 创建人 | int | - | ✓ |  |
| 5 | FCreateDate | 创建日期 | datetime | - | ✓ |  |
| 6 | FModifierId | 修改人 | int | - | ✓ |  |
| 7 | FModifyDate | 修改日期 | datetime | - | ✓ |  |
| 8 | FDocumentStatus | 数据状态 | char(1) | 1 | ✓ |  |
| 9 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ASC_ScanPoint.FID` ← `T_ASC_ScanPoint_L.FID` （Reference_104）
  - `T_ASC_ScanPoint.FID` ← `T_ASC_SCANPOINTORG.FID` （Reference_112）

### 47. `T_BAS_BILLGLOBALPARAMETER` — T_BAS_BILLGLOBALPARAMETER(单据参数)

- 字段 **29** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK; 被引用→T_BAS_BILLGLOBALPARAMFIELD.FID; 被引用→T_BAS_BILLGLOBALPARAMSEARCH.FID |
| 2 | FFORMID | 单据 | varchar(36) | 36 | ✓ |  |
| 3 | FENABLEDINWF | 支持设置工作流 | char(1) | 1 |  |  |
| 4 | FSAMEPERSONUNAUDIT | 反审核人与审核人一致 | char(1) | 1 |  |  |
| 5 | FAppandMode | 支持追加引入 | char(1) | 1 |  |  |
| 6 | FCoverMode | 支持覆盖引入 | char(1) | 1 |  |  |
| 7 | FISSAMEDELMAKER | 删除人与创建人一致 | char(1) | 1 |  |  |
| 8 | FISNOTSAMEAUDITORMAKER | 审核人与创建人不为同一人 | char(1) | 1 |  |  |
| 9 | FSUPPORTQKFILTER | F8弹出列表支持快捷过滤行 | char(1) | 1 |  |  |
| 10 | FPRINTCONTROL | 控制打印次数 | char(1) | 1 |  |  |
| 11 | FMAXPRINTS | 最大打印次数 | int | - |  |  |
| 12 | FPRINTAFTERAPPROVE | 审核后才允许打印 | char(1) | 1 |  |  |
| 13 | FISSAMEMODIFYMAKER | 修改人与创建人一致 | char(1) | 1 |  |  |
| 14 | FBATCONTROLTIMES | 批量操作次数 | int | - | ✓ |  |
| 15 | FISREPORTPRINT | 默认使用报表模板打印 | char(1) | 1 |  |  |
| 16 | FBatDistributeTimes | 批量分批一次操作数 | int | - | ✓ |  |
| 17 | FCODEWHENCREATE | 新增即生成单据编号 | char(1) | 1 |  |  |
| 18 | FSHOWFILTERGRID | 显示过滤表格 | char(1) | 1 |  |  |
| 19 | FPRELOADTHIRDPUSH | 上查、下查预加载第三方下推 | char(1) | 1 |  |  |
| 20 | FBATCHCREATEAUTOTMPSAVE | 批量下推【生成全部】操作失败的单据自动暂存 | char(1) | 1 |  |  |
| 21 | FISSAMEATMDELMAKER | 附件上传人与删除人一致 | char(1) | 1 | ✓ |  |
| 22 | FUNIQUEMATCHFIELD | 快速检索返回唯一结果 | varchar(40) | 40 |  |  |
| 23 | FENABLELISTQUERYCONTROL | 是否启用列表查询限制 | char(1) | 1 | ✓ |  |
| 24 | FCONTROLMODEL | 限制策略 | varchar(20) | 20 |  |  |
| 25 | FDATEFIELD | 过滤日期字段 | varchar(60) | 60 |  |  |
| 26 | FQUERYDAYS | 查询天数 | int | - |  |  |
| 27 | FLIMITTYPE | 限制类型 | varchar(20) | 20 |  |  |
| 28 | FISGROUPLISTFILTER | 是否启用列表分组权限过滤 | char(1) | 1 |  |  |
| 29 | FISPARTSEARCHONLYSINGLE | 模糊查询只允许按单个字段查询 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_BILLGLOBALPARAMETER.FID` ← `T_BAS_BILLGLOBALPARAMFIELD.FID` （Reference_39）
  - `T_BAS_BILLGLOBALPARAMETER.FID` ← `T_BAS_BILLGLOBALPARAMSEARCH.FID` （Reference_40）

### 48. `T_BAS_DETECTIONITM` — T_BAS_DETECTIONITM(检测项目)

- 字段 **3** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_BAS_PERFORMANCEDETAIL.FDETECTIONID; 被引用→T_BAS_DETECTIONITM_L.FID |
| 2 | FNUMBER | 检测项目Code | nvarchar(30) | 30 | ✓ |  |
| 3 | FDETECTIONTYPE | 检测分类 | smallint | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_DETECTIONITM.FID` ← `T_BAS_PERFORMANCEDETAIL.FDETECTIONID` （Reference_Program_DetectionItem）
  - `T_BAS_DETECTIONITM.FID` ← `T_BAS_DETECTIONITM_L.FID` （Reference_DetectionItem）

### 49. `T_BAS_FLEXVALUES` — T_BAS_FLEXVALUES（值集资料）

- 字段 **18** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fid | 主键 | int | - | ✓ | 被引用→T_BAS_FLEXVALUES_L.fid; 被引用→T_BAS_FLEXVALUESENTRY.fid |
| 2 | fnumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | fcreatorid | 创建人 | int | - | ✓ |  |
| 4 | fcreatedate | 创建日期 | datetime | - | ✓ |  |
| 5 | fmodifierid | 修改人 | int | - | ✓ |  |
| 6 | fmodifydate | 修改日期 | datetime | - |  |  |
| 7 | fauditorid | 审核人 | int | - | ✓ |  |
| 8 | fauditdate | 审核日期 | datetime | - |  |  |
| 9 | fforbidderid | 禁用人 | int | - | ✓ |  |
| 10 | fforbiddate | 禁用日期 | datetime | - |  |  |
| 11 | fdocumentstatus | 数据状态 | varchar(1) | 1 | ✓ |  |
| 12 | fforbidstatus | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 13 | fissyspreset | 是否系统预置 | int | - | ✓ |  |
| 14 | fuseorgid | 使用组织ID | int | - | ✓ |  |
| 15 | fcreateorgid | 创建组织ID | int | - |  |  |
| 16 | fflexnumber | 维度Key | nvarchar(30) | 30 |  |  |
| 17 | fsubsystemid | 子系统ID | varchar(36) | 36 |  |  |
| 18 | fflextypeid | 值集类型ID | varchar(20) | 20 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_FLEXVALUES.fid` ← `T_BAS_FLEXVALUES_L.fid` （FK_BD_FLEXVALUES_L）
  - `T_BAS_FLEXVALUES.fid` ← `T_BAS_FLEXVALUESENTRY.fid` （FK_BD_FLEXVALUESENTRY）

### 50. `T_BAS_FLEXVALUESET` — T_BAS_FLEXVALUESET(值集)

- 字段 **20** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_BAS_FLEXVALUESETENTRY.FID; 被引用→T_BAS_FLEXCOMBINATIONDETAIL.FVALUESETID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FVALUETYPE | 值类型 | nvarchar(36) | 36 | ✓ |  |
| 4 | FVALUESOURCE | 值来源 | nvarchar(36) | 36 |  |  |
| 5 | FDATATYPE | 数据类型 | nvarchar(36) | 36 | ✓ |  |
| 6 | FDATASTRMAXLEN | 数据长度 | int | - |  |  |
| 7 | FDECIMALPLACES | 小数位数 | smallint | - |  |  |
| 8 | FMINIMUM | 最小值 | nvarchar(50) | 50 |  |  |
| 9 | FMAXIMUM | 最大值 | nvarchar(50) | 50 |  |  |
| 10 | FCREATORID | 创建人 | int | - | ✓ |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 12 | FAUDITORID | 审核人 | int | - |  |  |
| 13 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 14 | FMODIFIERID | 修改人 | int | - |  |  |
| 15 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 16 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 17 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 18 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 19 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 20 | FISSYSPRESET | 系统预设 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_FLEXVALUESET.FID` ← `T_BAS_FLEXVALUESETENTRY.FID` （Reference_119）
  - `T_BAS_FLEXVALUESET.FID` ← `T_BAS_FLEXCOMBINATIONDETAIL.FVALUESETID` （Reference_134）

### 51. `T_BAS_INFORECIPIENT` — T_BAS_INFORECIPIENT(资讯接收范围定义表)

- 字段 **6** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_BAS_INFORECEIVER.FID; 被引用→T_BAS_INFOREJECTER.FID |
| 2 | FName | 方案名 | nvarchar(20) | 20 | ✓ |  |
| 3 | FHasAdmin | 是否推送管理员 | char(1) | 1 | ✓ |  |
| 4 | FIsAll | 是否全产品推送 | char(1) | 1 | ✓ |  |
| 5 | FUpdateTime | 更新时间 | datetime | - | ✓ |  |
| 6 | FSychroTime | 同步时间 | datetime | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_INFORECIPIENT.FID` ← `T_BAS_INFORECEIVER.FID` （主从关系一对多(接收范围)）
  - `T_BAS_INFORECIPIENT.FID` ← `T_BAS_INFOREJECTER.FID` （主从关系一对多(据收范围)）

### 52. `T_BAS_MAILSERVER` — T_BAS_MAILSERVER(邮件服务器)

- 字段 **6** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_BAS_MAILSERVER_L.FID; 被引用→T_BAS_MAILVIRTUALACCOUNT.FMailServer |
| 2 | FMailServer | 服务器地址 | varchar(100) | 100 | ✓ |  |
| 3 | FMessageType | 邮件类型 | char(1) | 1 | ✓ |  |
| 4 | FSMTPPORT | SMTP端口号 | int | - | ✓ |  |
| 5 | FSSL | 是否要求加密连接 | char(1) | 1 | ✓ |  |
| 6 | FSSLType | 加密连接类型 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_MAILSERVER.FID` ← `T_BAS_MAILSERVER_L.FID` （Reference_82）
  - `T_BAS_MAILSERVER.FID` ← `T_BAS_MAILVIRTUALACCOUNT.FMailServer` （Reference_80）

### 53. `T_BAS_MOBILECONSOLE` — t_bas_mobileconsole(移动功能菜单表)

- 字段 **9** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 菜单内码 | varchar(36) | 36 | ✓ | PK; 被引用→T_BAS_MOBILECONSOLE_L.FID; 被引用→t_bas_MobileUserFunction.FFUNCTIONID |
| 2 | FNUMBER | 菜单编码 | nvarchar(50) | 50 | ✓ |  |
| 3 | fobjectid | 业务对象 | varchar(36) | 36 | ✓ |  |
| 4 | ftype | 发布类型 | varchar(50) | 50 | ✓ |  |
| 5 | fcustomparams | 自定义参数 | nvarchar(512) | 512 |  |  |
| 6 | fseq | 显示序号 | int | - | ✓ |  |
| 7 | fstatus | 发布状态 | char(1) | 1 | ✓ |  |
| 8 | FFUNCGROUPID | 分组内码 | nvarchar(36) | 36 | ✓ |  |
| 9 | FAPPICON | 图标 | nvarchar(100) | 100 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_MOBILECONSOLE.FID` ← `T_BAS_MOBILECONSOLE_L.FID` （明细菜单多语言）
  - `T_BAS_MOBILECONSOLE.FID` ← `t_bas_MobileUserFunction.FFUNCTIONID` （Reference_5）

### 54. `T_BAS_PERFORMANCEPROGRAM` — T_BAS_PERFORMANCEPROGRAM(性能检测方案)

- 字段 **2** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_BAS_DETECTIONTASK.FPROGRAMID; 被引用→T_BAS_PERFORMANCEDETAIL.FPROGRAMID |
| 2 | FNAME | 方案名称 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_PERFORMANCEPROGRAM.FID` ← `T_BAS_DETECTIONTASK.FPROGRAMID` （Reference_PProgram_DTak）
  - `T_BAS_PERFORMANCEPROGRAM.FID` ← `T_BAS_PERFORMANCEDETAIL.FPROGRAMID` （Reference_PProgramDetial）

### 55. `T_BAS_SCHEDULETYPE` — t_BAS_scheduletype(执行计划类型)

- 字段 **4** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSCHEDULETYPEID | 执行计划类型内码 | varchar(36) | 36 | ✓ | 被引用→T_BAS_SCHEDULETYPE_L.FSCHEDULETYPEID; 被引用→T_BAS_SCHEDULEINFO.FSCHEDULETYPEID |
| 2 | FSCHEDULECLASS | 执行计划实现类 | varchar(150) | 150 | ✓ |  |
| 3 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 4 | FCREATEUSERID | 创建人 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_SCHEDULETYPE.FSCHEDULETYPEID` ← `T_BAS_SCHEDULETYPE_L.FSCHEDULETYPEID` （REFERENCE_12）
  - `T_BAS_SCHEDULETYPE.FSCHEDULETYPEID` ← `T_BAS_SCHEDULEINFO.FSCHEDULETYPEID` （执行计划类型－执行计划）

### 56. `T_BAS_WXOFFICIALACC` — T_BAS_WXOFFICIALACC(微信公众号)

- 字段 **6** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_BAS_WXOFFICIALCORP.FENTRYID; 被引用→T_BAS_WXOFFICIALAGENT.FID |
| 2 | FNUMBER | 编码 | varchar(50) | 50 | ✓ |  |
| 3 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 4 | FOFFICIALACCTYPE | 公众号类型 | varchar(20) | 20 | ✓ |  |
| 5 | FACCID | 公众号ID | nvarchar(50) | 50 | ✓ |  |
| 6 | FSECRET | 密钥 | nvarchar(100) | 100 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_WXOFFICIALACC.FID` ← `T_BAS_WXOFFICIALCORP.FENTRYID` （微信企业号与管理组关联关系）
  - `T_BAS_WXOFFICIALACC.FID` ← `T_BAS_WXOFFICIALAGENT.FID` （JOIN）

### 57. `T_BF_PROCDEF` — t_bf_procdef(业务流程定义)

- 字段 **23** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 流程定义版本内码 | varchar(36) | 36 | ✓ | PK; 被引用→T_BF_DEFVERSION.FPROCDEFID; 被引用→T_BF_PROCDEF_L.FID |
| 2 | FMODELTYPEID | 领域模型类型编码 | int | - |  |  |
| 3 | FSUBSYSID | 子系统编码 | varchar(36) | 36 |  |  |
| 4 | FMODELTYPESUBID | 子领域编码 | int | - |  |  |
| 5 | FVERSION | 版本 | varchar(20) | 20 |  |  |
| 6 | FISTEMPLATE | 是否模版 | int | - |  |  |
| 7 | FKERNELXML | 通用版本XML | xml | - |  |  |
| 8 | FBASEOBJECTID | 基类的唯一标识 | varchar(36) | 36 |  |  |
| 9 | FDEVTYPE | 开发类型（扩展包、二次开发而成） | smallint | - | ✓ |  |
| 10 | FSUPPLIERNAME | 供应商名称 | varchar(100) | 100 |  |  |
| 11 | FPASSWORD | 供应商密码 | image | - |  |  |
| 12 | FINHERITPATH | 继承路径 | nvarchar(255) | 255 | ✓ |  |
| 13 | FMODIFIERID | 最后修改人 | int | - |  |  |
| 14 | FMODIFYDATE | 最后修改日期 | datetime | - |  |  |
| 15 | FCOMPUTERINFO | 修改该业务对象的机器信息 | varchar(255) | 255 |  |  |
| 16 | FOBJECTTYPEID | 入口单据 | varchar(36) | 36 |  |  |
| 17 | FNUMBER | 编码 | nvarchar(80) | 80 |  |  |
| 18 | FDESIGNERXML | 流程设计器Xml | xml | - |  |  |
| 19 | FENABLESTATUS | 启用状态 | char(1) | 1 | ✓ |  |
| 20 | FPROCESSTYPEID | 流程分组 | int | - |  |  |
| 21 | FSTATUS | 发布状态 | char(1) | 1 | ✓ |  |
| 22 | FPackageId | 扩展包Id | varchar(36) | 36 |  |  |
| 23 | FMainVersion | 主数据版本 | varchar(100) | 100 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BF_PROCDEF.FID` ← `T_BF_DEFVERSION.FPROCDEFID` （业务流程定义－版本）
  - `T_BF_PROCDEF.FID` ← `T_BF_PROCDEF_L.FID` （业务流程定义－多语言）

### 58. `T_BF_PUBLISH` — t_BF_Publish(业务流程配置主表)

- 字段 **12** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_BF_PUBLISHENTRY.FID; 被引用→T_BF_PUBLISH_L.FID |
| 2 | FMasterId | 主数据内码 | int | - | ✓ |  |
| 3 | FNumber | 代码 | nvarchar(30) | 30 | ✓ |  |
| 4 | FCreateOrgId | 创建组织 | bigint | - | ✓ |  |
| 5 | FUseOrgId | 使用组织 | bigint | - | ✓ |  |
| 6 | FCreatorId | 创建人 | bigint | - | ✓ |  |
| 7 | FCreateDate | 创建日期 | datetime | - |  |  |
| 8 | FModifierId | 修改人 | bigint | - | ✓ |  |
| 9 | FModifyDate | 修改日期 | datetime | - |  |  |
| 10 | FDocumentStatus | 数据状态 | char(1) | 1 | ✓ |  |
| 11 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 12 | FEntryFormId | 入口单据 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BF_PUBLISH.FID` ← `T_BF_PUBLISHENTRY.FID` （业务流程--配置分录）
  - `T_BF_PUBLISH.FID` ← `T_BF_PUBLISH_L.FID` （业务流程配置-多语言）

### 59. `T_BF_WRITEBACKRULE` — t_bf_writebackrule(反写规则)

- 字段 **22** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 业务对象编码 | varchar(36) | 36 | ✓ | PK; 被引用→T_BF_WRITEBACKRULECUST.FId; 被引用→T_BF_WRITEBACKRULE_L.FID |
| 2 | FMODELTYPEID | 领域模型类型编码 | int | - |  |  |
| 3 | FSUBSYSID | 子系统编码 | varchar(36) | 36 |  |  |
| 4 | FMODELTYPESUBID | 子领域编码 | int | - |  |  |
| 5 | FVERSION | 版本 | varchar(20) | 20 |  |  |
| 6 | FISTEMPLATE | 是否模版 | int | - |  |  |
| 7 | FKERNELXML | 通用版本XML | xml | - |  |  |
| 8 | FBASEOBJECTID | 基类的唯一标识 | varchar(36) | 36 |  |  |
| 9 | FDEVTYPE | 开发类型（扩展包、二次开发而成） | smallint | - | ✓ |  |
| 10 | FSUPPLIERNAME | 供应商名称 | varchar(100) | 100 |  |  |
| 11 | FPASSWORD | 供应商密码 | image | - |  |  |
| 12 | FINHERITPATH | 继承路径 | nvarchar(255) | 255 | ✓ |  |
| 13 | FMODIFIERID | 最后修改人 | int | - |  |  |
| 14 | FMODIFYDATE | 最后修改日期 | datetime | - |  |  |
| 15 | FCOMPUTERINFO | 修改该业务对象的机器信息 | varchar(255) | 255 |  |  |
| 16 | FSOURCEFORMID | 源单业务对象内码 | varchar(36) | 36 |  |  |
| 17 | FTARGETFORMID | 目标单业务对象内码 | varchar(36) | 36 |  |  |
| 18 | FAUTOFITFREEFLOW | 是否适应自由流程 | char(1) | 1 |  |  |
| 19 | FAUTOFITALLFLOWS | 自适用于全部流程图 | char(1) | 1 | ✓ |  |
| 20 | FSysStatus | 系统禁用状态 | char(1) | 1 | ✓ |  |
| 21 | FPackageId | 扩展包Id | varchar(36) | 36 |  |  |
| 22 | FMAINVERSION | 主数据版本 | varchar(100) | 100 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BF_WRITEBACKRULE.FID` ← `T_BF_WRITEBACKRULECUST.FId` （Reference_32）
  - `T_BF_WRITEBACKRULE.FID` ← `T_BF_WRITEBACKRULE_L.FID` （反写规则--多语言）

### 60. `T_KDS_AutoCreateScheme` — T_KDS_AutoCreateScheme(报表自动生成方案)

- 字段 **29** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_KDS_AutoCreateScheme_L.FID; 被引用→T_KDS_AutoCreateSchemeEntry.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FFREQUENCY | 执行频率 | int | - |  |  |
| 4 | FDAY | 天 | int | - |  |  |
| 5 | FHOUR | 时 | int | - |  |  |
| 6 | FMINUTE | 分 | int | - |  |  |
| 7 | FSECOND | 秒 | int | - |  |  |
| 8 | FCONTAINUNPOSTVCH | 是否包含未过账凭证 | char(1) | 1 |  |  |
| 9 | FAUTOCHECKUP | 是否自动执行审核检查 | char(1) | 1 |  |  |
| 10 | FAUTOPRIORPERIODRPT | 根据重算时间，生成上期报表 | char(1) | 1 |  |  |
| 11 | FREPLACE | 存在相同属性报表，覆盖现有报表 | char(1) | 1 |  |  |
| 12 | FAUTOAUDIT | 检查通过，是否自动提交审核 | char(1) | 1 |  |  |
| 13 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 14 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 15 | FCREATORID | 创建人 | int | - | ✓ |  |
| 16 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 17 | FMODIFIERID | 修改人 | int | - |  |  |
| 18 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 19 | FENABLEUSERID | 启用人 | int | - |  |  |
| 20 | FEnableDate | 启用日期 | datetime | - |  |  |
| 21 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 22 | FENABLESTATUS | 启用状态 | char(1) | 1 | ✓ |  |
| 23 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 24 | FMASTERID | 组织隔离字段 | int | - | ✓ |  |
| 25 | FCONTEXT | 环境变量 | image | - |  |  |
| 26 | FLASTEXECUTETIME | 上一次自动重算时间 | datetime | - |  |  |
| 27 | FISAUTOLOCKED | 方案是否已锁定 | char(1) | 1 |  |  |
| 28 | FCONTAINUNAUDIT | 是否包含未审核单据 | char(1) | 1 |  |  |
| 29 | FRPTTYPE | 报表类别 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_KDS_AutoCreateScheme.FID` ← `T_KDS_AutoCreateScheme_L.FID` （AutoCreateScheme_REF_L）
  - `T_KDS_AutoCreateScheme.FID` ← `T_KDS_AutoCreateSchemeEntry.FID` （AutoCreateScheme_REF_SchemeEntry）

### 61. `T_MDL_ELEMENTGROUP` — t_mdl_elementgroup(元素分组)

- 字段 **2** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_MDL_ELEMENTGROUP_L.?; 被引用→T_MDL_DOMAINMODELELEMENTMAP.FELEMENTGROUPID |
| 2 | FIMGKEY | 工具栏图标 | varchar(30) | 30 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_ELEMENTGROUP.FID` ← `T_MDL_ELEMENTGROUP_L.?` （元素分组多语言）
  - `T_MDL_ELEMENTGROUP.FID` ← `T_MDL_DOMAINMODELELEMENTMAP.FELEMENTGROUPID` （引用元素分组）

### 62. `T_MDL_ELEMENTPROPERTYGROUP` — t_mdl_elementpropertygroup(元素属性分组)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_MDL_ELEMENTPROPERTY.FPROPERTYGROUPID |
| 2 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 3 | FLOCALEID | 语言 | int | - | ✓ | 被引用→T_MDL_ELEMENTPROPERTY.? |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_ELEMENTPROPERTYGROUP.FID` ← `T_MDL_ELEMENTPROPERTY.FPROPERTYGROUPID` （属性引用分组）
  - `T_MDL_ELEMENTPROPERTYGROUP.FLOCALEID` ← `T_MDL_ELEMENTPROPERTY.?` （属性引用分组）

### 63. `T_MDL_ELEMENTTYPE` — t_mdl_elementtype(元素类型)

- 字段 **8** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 元素类别 | int | - | ✓ | PK; 被引用→T_MDL_DOMAINMODELELEMENTMAP.FELEMENTTYPEID; 被引用→T_MDL_ELEMENTTYPE_L.FID |
| 2 | FIMGKEY | 工具栏图标 | varchar(30) | 30 |  |  |
| 3 | FTYPEID | 元素类型 | int | - | ✓ |  |
| 4 | FISVISIBLE | 可见性 | int | - | ✓ |  |
| 5 | FELEMENTCLASS | 逻辑类 | varchar(150) | 150 |  |  |
| 6 | FAPPEARANCECLASS | 外观类 | varchar(150) | 150 |  |  |
| 7 | FTABLENAME | 表名 | varchar(30) | 30 |  |  |
| 8 | FBASEELEMENTTYPEID | 基本元素类型内码 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_ELEMENTTYPE.FID` ← `T_MDL_DOMAINMODELELEMENTMAP.FELEMENTTYPEID` （引用元素）
  - `T_MDL_ELEMENTTYPE.FID` ← `T_MDL_ELEMENTTYPE_L.FID` （元素多语言）

### 64. `T_MDL_IMAGECATEGORY` — t_mdl_imagecategory(图片资源目录)

- 字段 **2** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 目录编码 | int | - | ✓ | PK; 被引用→T_MDL_IMAGERESOURCE.FCATEGORYID; 被引用→T_MDL_IMAGECATEGORY_L.FID |
| 2 | FPARENTID | 父目录编码 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_IMAGECATEGORY.FID` ← `T_MDL_IMAGERESOURCE.FCATEGORYID` （图片资源引用目录）
  - `T_MDL_IMAGECATEGORY.FID` ← `T_MDL_IMAGECATEGORY_L.FID` （图片目录多语言）

### 65. `T_META_TOPCLASS` — t_meta_topclass(子系统分组)

- 字段 **4** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTOPCLASSID | 子系统分组编码 | varchar(36) | 36 | ✓ | 被引用→T_META_TOPCLASS_L.FTOPCLASSID; 被引用→T_META_SUBSYSTEM.FTOPCLASSID |
| 2 | FSEQ | 顺序 | int | - | ✓ |  |
| 3 | FVISIBLE | 可见性 | int | - | ✓ |  |
| 4 | FISDEFAULT | 是否默认分组 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_META_TOPCLASS.FTOPCLASSID` ← `T_META_TOPCLASS_L.FTOPCLASSID` （子系统分组多语言）
  - `T_META_TOPCLASS.FTOPCLASSID` ← `T_META_SUBSYSTEM.FTOPCLASSID` （子系统分组包含子系统）

### 66. `T_MOB_TmpType` — T_MOB_TmpType(移动向导模板分组)

- 字段 **8** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK; 被引用→T_MOB_TmpList.FTMPTYPEID; 被引用→T_MOB_TmpType_L.FID |
| 2 | FNUMBER | 编码 | nvarchar(50) | 50 | ✓ |  |
| 3 | FPICTURE | 图标 | image | - |  |  |
| 4 | FTYPESEQ | 序号 | int | - | ✓ |  |
| 5 | FCREATEMEN | 创建人 | int | - |  |  |
| 6 | FCREATETIME | 创建日期 | datetime | - |  |  |
| 7 | FMODIFYMEN | 修改人 | int | - |  |  |
| 8 | FMODIFYTIME | 修改日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MOB_TmpType.FID` ← `T_MOB_TmpList.FTMPTYPEID` （Reference_34）
  - `T_MOB_TmpType.FID` ← `T_MOB_TmpType_L.FID` （模板分组内码）

### 67. `T_ORG_ACCOUNTSYSTEM` — t_org_accountsystem(会计核算体系)

- 字段 **19** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTSYSTEMID | 内码 | int | - | ✓ | 被引用→T_ORG_ACCOUNTSYSTEM_L.FACCTSYSTEMID; 被引用→T_ORG_ACCTSYSENTRY.FACCTSYSTEMID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCREATORID | 创建人 | int | - | ✓ |  |
| 4 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 5 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 6 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 7 | FFORBIDSTATUS | 禁用 | char(1) | 1 | ✓ |  |
| 8 | FFORBIDORID | 禁用人 | int | - | ✓ |  |
| 9 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 10 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 11 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 12 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 13 | FISDefault | 是否默认会计核算体系 | char(1) | 1 | ✓ |  |
| 14 | FISSPTDTLCSTACCT | 是否支持明细成本核算 | char(1) | 1 | ✓ |  |
| 15 | FVersionsNO | 版本号 | nvarchar(50) | 50 |  |  |
| 16 | FNewVersionsId | 新版核算体系ID | int | - |  |  |
| 17 | FISORIGINAL | 是否是历史版本 | char(1) | 1 | ✓ |  |
| 18 | FVERSIONSSEQ | 版本序号 | int | - |  |  |
| 19 | FISCORPORATE | 是否法人核算体系 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ORG_ACCOUNTSYSTEM.FACCTSYSTEMID` ← `T_ORG_ACCOUNTSYSTEM_L.FACCTSYSTEMID` （会计核算体系多语言）
  - `T_ORG_ACCOUNTSYSTEM.FACCTSYSTEMID` ← `T_ORG_ACCTSYSENTRY.FACCTSYSTEMID` （会计核算体系会计主体）

### 68. `T_ORG_BRTYPE` — t_org_brtype(组织业务类型)

- 字段 **11** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBRTYPEID | 业务类型内码 | int | - | ✓ | 被引用→T_ORG_BIZRELATION.FBRTYPEID; 被引用→T_ORG_BRTYPE_L.FBRTYPEID |
| 2 | FNUMBER | 业务类型编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FISSYSPRESET | 是否系统预置 | char(1) | 1 | ✓ |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 6 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 7 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 8 | FFORBIDSTATUS | 禁用 | char(1) | 1 | ✓ |  |
| 9 | FFORBIDORID | 禁用人 | int | - | ✓ |  |
| 10 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 11 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ORG_BRTYPE.FBRTYPEID` ← `T_ORG_BIZRELATION.FBRTYPEID` （组织业务关系）
  - `T_ORG_BRTYPE.FBRTYPEID` ← `T_ORG_BRTYPE_L.FBRTYPEID` （组织业务关系多语言）

### 69. `T_ORG_ORGBODYFORM` — t_org_orgbodyform(组织形态)

- 字段 **13** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGFORMID | 组织形态内码 | int | - | ✓ | 被引用→T_ORG_ORGBODYFORM_L.FORGFORMID; 被引用→t_org_organizations.FORGFORMID |
| 2 | FNUMBER | 组织形态编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FISSYSPRESET | 是否系统预置 | char(1) | 1 | ✓ |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 6 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 7 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 8 | FFORBIDSTATUS | 禁用 | char(1) | 1 | ✓ |  |
| 9 | FFORBIDORID | 禁用人 | int | - | ✓ |  |
| 10 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 11 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 12 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 13 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ORG_ORGBODYFORM.FORGFORMID` ← `T_ORG_ORGBODYFORM_L.FORGFORMID` （组织形态多语言）
  - `T_ORG_ORGBODYFORM.FORGFORMID` ← `t_org_organizations.FORGFORMID` （组织引用组织形态）

### 70. `T_SEC_TIMELIMITRULE` — T_SEC_TIMELIMITRULE(用户时效规则)

- 字段 **7** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRULEID | 规则内码 | int | - | ✓ | 被引用→T_SEC_TIMELIMITRULE_L.FRULEID; 被引用→T_SEC_TIMELIMITRULEAPPLY.FRULEID |
| 2 | FORGID | 组织内码 | int | - | ✓ |  |
| 3 | FENDTIME | 结束时间 | datetime | - | ✓ |  |
| 4 | FSTARTTIME | 开始时间 | datetime | - | ✓ |  |
| 5 | FLIMITTYPE | 时效类型 | nvarchar(50) | 50 | ✓ |  |
| 6 | FWEEKDAYS | 星期 | nvarchar(50) | 50 |  |  |
| 7 | FUSERID | 用户内码 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SEC_TIMELIMITRULE.FRULEID` ← `T_SEC_TIMELIMITRULE_L.FRULEID` （时效规则多语言）
  - `T_SEC_TIMELIMITRULE.FRULEID` ← `T_SEC_TIMELIMITRULEAPPLY.FRULEID` （时效规则应用）

### 71. `T_SEC_USERGROUP` — T_SEC_USERGROUP(用户分组)

- 字段 **7** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_SEC_USERGROUP_L.fid; 被引用→T_SEC_USER.FPRIMARYGROUP |
| 2 | FNUMBER | 编码 | nvarchar(100) | 100 | ✓ |  |
| 3 | FGROUPID | 分组纬度 | varchar(36) | 36 | ✓ |  |
| 4 | FPARENTID | 父分组内码 | int | - | ✓ |  |
| 5 | FFULLPARENTID | 完整父分组编码 | varchar(500) | 500 | ✓ |  |
| 6 | fleft | fleft | int | - | ✓ |  |
| 7 | fright | fright | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SEC_USERGROUP.FID` ← `T_SEC_USERGROUP_L.fid` （Reference_21）
  - `T_SEC_USERGROUP.FID` ← `T_SEC_USER.FPRIMARYGROUP` （用户引用分组）

### 72. `T_WF_PROCDEF` — T_WF_PROCDEF(工作流定义)

- 字段 **18** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPROCDEFID | 流程定义内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_DEFVERSION.FPROCDEFID; 被引用→T_WF_PROCDEF_L.FPROCDEFID |
| 2 | FCREATORID | 创建人 | int | - |  |  |
| 3 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 4 | FISCUSTOMIZED | 是否自定义 | int | - | ✓ |  |
| 5 | FVERSIONID | 默认流程定义版本内码 | varchar(36) | 36 |  |  |
| 6 | FSTATUS | 发布状态 | char(1) | 1 | ✓ |  |
| 7 | FNUMBER | 编码 | nvarchar(100) | 100 |  |  |
| 8 | FMODIFIERID | 修改人 | int | - |  |  |
| 9 | FMODIFYTIME | 修改时间 | datetime | - |  |  |
| 10 | FENABLESTATUS | 启用状态 | char(1) | 1 | ✓ |  |
| 11 | FDEFINITIONXML | 流程定义Xml | xml | - |  |  |
| 12 | FDESIGNERXML | 流程设计器Xml | xml | - |  |  |
| 13 | FOBJECTTYPEID | 表单内码 | varchar(36) | 36 |  |  |
| 14 | FPROCESSTYPEID | 流程分类内码 | int | - |  |  |
| 15 | FLEVEL | 分组字段 | int | - |  |  |
| 16 | FProcessType | 流程定义类型 | int | - |  |  |
| 17 | FIsTemplate | 模板 | char(1) | 1 | ✓ |  |
| 18 | FStatusField | 控制状态 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_PROCDEF.FPROCDEFID` ← `T_WF_DEFVERSION.FPROCDEFID` （工作流定义－版本）
  - `T_WF_PROCDEF.FPROCDEFID` ← `T_WF_PROCDEF_L.FPROCDEFID` （工作流定义－多语言）

### 73. `t_mdl_formbusiness` — t_mdl_formbusiness(可选表单服务)

- 字段 **10** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FActionID | 表单服务编码 | int | - | ✓ | 被引用→T_MDL_FORMBUSINESSPARAMS.FACTIONID; 被引用→t_mdl_formbusiness_l.FActionID |
| 2 | FName | 名称 | varchar(50) | 50 | ✓ |  |
| 3 | FTYPE | 参数+适用事件 | int | - |  |  |
| 4 | FAPPSCENARIOTYPE | 应用场景类型 | int | - | ✓ |  |
| 5 | FSETCOMPONENT | 配置组件 | varchar(150) | 150 |  |  |
| 6 | FRUNCOMPONENT | 运行组件 | varchar(150) | 150 |  |  |
| 7 | FDESIGNERVISIBLE | 设计器可见性 | int | - | ✓ |  |
| 8 | FREVERSEACTIONCLASS | 转换动作类 | varchar(150) | 150 |  |  |
| 9 | FPushComponent | 下推执行类 | varchar(150) | 150 | ✓ |  |
| 10 | FDEFAULTRAISETYPE | 缺省触发时机点 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_mdl_formbusiness.FActionID` ← `T_MDL_FORMBUSINESSPARAMS.FACTIONID` （表单服务引用参数）
  - `t_mdl_formbusiness.FActionID` ← `t_mdl_formbusiness_l.FActionID` （可选表单服务多语言）

### 74. `t_wf_ServiceGroup` — t_wf_ServiceGroup(工作流服务分组）

- 字段 **2** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGroupID | 分组内码 | int | - | ✓ | 被引用→t_WF_BusinessService.FGROUPNO; 被引用→t_wf_ServiceGroup_L.FGroupID |
| 2 | FNumber | 编码 | varchar(50) | 50 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_wf_ServiceGroup.FGroupID` ← `t_WF_BusinessService.FGROUPNO` （Reference_63）
  - `t_wf_ServiceGroup.FGroupID` ← `t_wf_ServiceGroup_L.FGroupID` （Reference_64）

### 75. `t_wf_templatetype` — t_wf_templatetype(模板分类)

- 字段 **7** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fid | 分类ID | int | - | ✓ | 被引用→t_wf_templatetype_l.fid; 被引用→t_wf_template.ftemplatetype |
| 2 | fnumber | 分类编码 | varchar(100) | 100 | ✓ |  |
| 3 | fgroupid | 分组ID | varchar(36) | 36 | ✓ |  |
| 4 | fparentid | 父ID | int | - | ✓ |  |
| 5 | ffullparentid | 完整ID | varchar(500) | 500 | ✓ |  |
| 6 | fleft | 左节点 | int | - | ✓ |  |
| 7 | fright | 右节点 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_wf_templatetype.fid` ← `t_wf_templatetype_l.fid` （Reference_46）
  - `t_wf_templatetype.fid` ← `t_wf_template.ftemplatetype` （Reference_45）

### 76. `T_MDL_DOMAINMODELELEMENTMAP` — t_mdl_domainmodelelementmap(领域模型-元素关系映射)

- 字段 **5** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 3

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 领域模型类型编码 | int | - | ✓ | PK; FK→T_MDL_DOMAINMODETYPE.FID |
| 2 | FENTRYID | 主键 | int | - | ✓ | PK; 被引用→T_MDL_DOMAINMODELELPROPMAP.FENTRYID |
| 3 | FELEMENTTYPEID | 元素类型 | int | - | ✓ | FK→T_MDL_ELEMENTTYPE.FID |
| 4 | FELEMENTGROUPID | 元素分组编码 | int | - | ✓ | FK→T_MDL_ELEMENTGROUP.FID |
| 5 | FSEQ | 显示顺序 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_DOMAINMODELELEMENTMAP.FENTRYID` ← `T_MDL_DOMAINMODELELPROPMAP.FENTRYID` （元素关联属性）
- ⬇️ 引用（作为子表）：
  - `T_MDL_DOMAINMODELELEMENTMAP.FID` → `T_MDL_DOMAINMODETYPE.FID` （引用领域模型）
  - `T_MDL_DOMAINMODELELEMENTMAP.FELEMENTGROUPID` → `T_MDL_ELEMENTGROUP.FID` （引用元素分组）
  - `T_MDL_DOMAINMODELELEMENTMAP.FELEMENTTYPEID` → `T_MDL_ELEMENTTYPE.FID` （引用元素）

### 77. `T_BD_AUXPTYVALUEENTITY` — T_BD_AUXPTYVALUEENTITY(辅助属性值表体)

- 字段 **9** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_BD_AUXPTYVALUEENTITY_L.FENTRYID |
| 2 | FAUXPTYVALUEID | 辅助属性值内码 | int | - | ✓ | FK→T_BD_AUXPTYVALCOMENTRY.FID; FK→T_BD_AUXPTYVALUE.FAUXPTYVALUEID |
| 3 | FAUXPTYID | 辅助属性内码 | nvarchar(36) | 36 | ✓ |  |
| 4 | FAUXPTYNUMBER | 辅助属性编码 | nvarchar(30) | 30 | ✓ |  |
| 5 | FISSELECT | 选择 | char(1) | 1 | ✓ |  |
| 6 | FISDEFAULT | 默认 | char(1) | 1 | ✓ |  |
| 7 | FISDISABLE | 禁用 | char(1) | 1 | ✓ |  |
| 8 | FSEQ | 序号 | int | - | ✓ |  |
| 9 | FDISPLAYSEQ | 显示顺序 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BD_AUXPTYVALUEENTITY.FENTRYID` ← `T_BD_AUXPTYVALUEENTITY_L.FENTRYID` （Reference_109）
- ⬇️ 引用（作为子表）：
  - `T_BD_AUXPTYVALUEENTITY.FAUXPTYVALUEID` → `T_BD_AUXPTYVALCOMENTRY.FID` （Reference_120）
  - `T_BD_AUXPTYVALUEENTITY.FAUXPTYVALUEID` → `T_BD_AUXPTYVALUE.FAUXPTYVALUEID` （Reference_95）

### 78. `T_BD_FLEXAUXPROPERTY` — T_BD_FLEXAUXPROPERTY(辅助属性)

- 字段 **28** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 辅助属性内码 | int | - | ✓ | PK; FK→T_BD_FLEXAUXPROPERTY_L.FID; FK→T_BD_FLEXAUXPROPERTYENTITY.FID; 被引用→T_BD_AUXPTYVALUE.FMATERIALAUXPROPERTYID |
| 2 | FMASTERID | 分配后内码 | int | - | ✓ |  |
| 3 | FFORMID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 5 | FVALUETYPE | 值类型 | int | - | ✓ |  |
| 6 | FVALUESOURCE | 值来源 | varchar(36) | 36 | ✓ |  |
| 7 | FVALUELIMIT | 值约束 | int | - | ✓ |  |
| 8 | FISSYSPRESET | 系统预设 | char(1) | 1 | ✓ |  |
| 9 | FFLEXNUMBER | 辅助属性维度数据对应编码 | nvarchar(50) | 50 | ✓ |  |
| 10 | FCREATORID | 创建人 | int | - | ✓ |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 13 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 14 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 15 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 16 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 17 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 18 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 19 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 20 | FCUSTOMDATATYPE | 自定义数据类型 | varchar(50) | 50 |  |  |
| 21 | FCUSTOMDATAPRECISION | 自定义维度整数精度 | int | - |  |  |
| 22 | FCUSTOMDATAACCURACY | 自定义维度小数精度 | int | - |  |  |
| 23 | FCUSTOMDATAMIN | 自定义维度最小值 | varchar(50) | 50 |  |  |
| 24 | FCUSTOMDATAMAX | 自定义维度最大值 | varchar(50) | 50 |  |  |
| 25 | FCUSTOMDATASTRMAXLEN | 自定义维度字符长度 | int | - |  |  |
| 26 | FISSETBYMATERIAL | 按物料设置辅助属性值 | char(1) | 1 | ✓ |  |
| 27 | FCOLWIDTH | 固定列宽 | int | - | ✓ |  |
| 28 | FTRIMONNUMBER | 清除首尾空格 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BD_FLEXAUXPROPERTY.FID` ← `T_BD_AUXPTYVALUE.FMATERIALAUXPROPERTYID` （Reference_96）
- ⬇️ 引用（作为子表）：
  - `T_BD_FLEXAUXPROPERTY.FID` → `T_BD_FLEXAUXPROPERTY_L.FID` （Reference_101）
  - `T_BD_FLEXAUXPROPERTY.FID` → `T_BD_FLEXAUXPROPERTYENTITY.FID` （Reference_102）

### 79. `T_META_FORMENUMITEM` — t_meta_formenumitem(枚举项)

- 字段 **5** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 枚举类型编码 | varchar(36) | 36 | ✓ | PK; FK→T_META_FORMENUM.FID |
| 2 | FENUMID | 枚举项编码 | varchar(36) | 36 | ✓ | 被引用→T_META_FORMENUMITEM_L.FENUMID |
| 3 | FVALUE | 存储值 | varchar(36) | 36 | ✓ |  |
| 4 | FSEQ | 排序 | int | - | ✓ |  |
| 5 | FINVALID | 是否禁用 | CHAR(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_META_FORMENUMITEM.FENUMID` ← `T_META_FORMENUMITEM_L.FENUMID` （枚举项多语言）
- ⬇️ 引用（作为子表）：
  - `T_META_FORMENUMITEM.FID` → `T_META_FORMENUM.FID` （枚举类型包含项）
  - `T_META_FORMENUMITEM.FID` → `T_META_FORMENUM.FID` （枚举包括枚举项）

### 80. `T_WF_AddsignAssign` — T_WF_AddsignAssign(加签任务)

- 字段 **13** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAddsignAssignId | 加签任务内码 | int | - | ✓ | 被引用→T_WF_AddsignReceiver.FAddsignAssignId |
| 2 | FAssignId | 待办任务内码 | varchar(36) | 36 | ✓ | FK→T_WF_ASSIGN.FASSIGNID |
| 3 | FCreatorReceiverPid | 加签发起人唯一标识 | varchar(36) | 36 | ✓ | FK→T_WF_RECEIVER.FID |
| 4 | FCreatorId | 加签发起人内码 | int | - | ✓ |  |
| 5 | FIsOrigin | 是否起始加签任务 | char(1) | 1 | ✓ |  |
| 6 | FNextAddsignAssignId | 后置加签任务内码 | int | - | ✓ |  |
| 7 | FCreatorAddsignAssignId | 发起人本人加签任务内码 | int | - | ✓ |  |
| 8 | FAddsignType | 加签类型 | smallint | - | ✓ |  |
| 9 | FApprovalMode | 审批策略 | smallint | - | ✓ |  |
| 10 | FStatus | 处理状态 | smallint | - | ✓ |  |
| 11 | FCreateTime | 创建时间 | datetime | - |  |  |
| 12 | FCompletedTime | 完成时间 | datetime | - |  |  |
| 13 | FAddsignDefId | 加签定义内码 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_AddsignAssign.FAddsignAssignId` ← `T_WF_AddsignReceiver.FAddsignAssignId` （Reference_87）
- ⬇️ 引用（作为子表）：
  - `T_WF_AddsignAssign.FCreatorReceiverPid` → `T_WF_RECEIVER.FID` （Reference_85）
  - `T_WF_AddsignAssign.FAssignId` → `T_WF_ASSIGN.FASSIGNID` （Reference_86）

### 81. `T_BAS_BILLTYPEFLDCTL` — T_BAS_BILLTYPEFLDCTL(单据类型字段控制单据体)

- 字段 **13** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 字段控制内码 | varchar(36) | 36 | ✓ | PK; 被引用→T_BAS_BILLTYPEFLDCTL_L.FENTRYID |
| 2 | FBILLTYPEID | 单据类型内码 | varchar(36) | 36 | ✓ | FK→T_BAS_BILLTYPE.FBILLTYPEID |
| 3 | FSEQ | 序号 | smallint | - |  |  |
| 4 | FFIELDKEY | 字段 | varchar(30) | 30 |  |  |
| 5 | FMUSTINPUT | 是否必录 | char(1) | 1 | ✓ |  |
| 6 | FDEFAULTVALUE | 默认值 | nvarchar(255) | 255 |  |  |
| 7 | FDEFAULTFUNCNAME | 默认值函数名称 | nvarchar(255) | 255 |  |  |
| 8 | FDEFAULTVALUETYPE | 默认值类型 | int | - | ✓ |  |
| 9 | FDEFAULTFUNCID | 默认值函数ID | int | - | ✓ |  |
| 10 | FDEFAULTFUNCPARAM | 默认值函数参数 | nvarchar(100) | 100 | ✓ |  |
| 11 | FFIELDELEMENTTYPE | 字段元素类型 | int | - | ✓ |  |
| 12 | FENABLED | 是否锁定 | char(1) | 1 | ✓ |  |
| 13 | FEDITENABLED | 修改锁定 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_BILLTYPEFLDCTL.FENTRYID` ← `T_BAS_BILLTYPEFLDCTL_L.FENTRYID` （Reference_10）
- ⬇️ 引用（作为子表）：
  - `T_BAS_BILLTYPEFLDCTL.FBILLTYPEID` → `T_BAS_BILLTYPE.FBILLTYPEID` （reference_73）

### 82. `T_BAS_FLEXCOMBINATION` — T_BAS_FLEXCOMBINATION(弹性域组合)

- 字段 **3** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_BAS_FLEXCOMBINATIONDETAIL.FID |
| 2 | FNUMBER | 编码 | varchar(10) | 10 | ✓ |  |
| 3 | FFLEXID | 弹性域 | int | - | ✓ | FK→T_BAS_FLEX.FID |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_FLEXCOMBINATION.FID` ← `T_BAS_FLEXCOMBINATIONDETAIL.FID` （Reference_133）
- ⬇️ 引用（作为子表）：
  - `T_BAS_FLEXCOMBINATION.FFLEXID` → `T_BAS_FLEX.FID` （Reference_132）

### 83. `T_BAS_FLEXVALUESENTRY` — T_BAS_FLEXVALUESENTRY（值集资料值列表）

- 字段 **6** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fid | 主表主键ID | int | - | ✓ | FK→T_BAS_FLEXVALUES.fid |
| 2 | fentryid | 分录主键 | int | - | ✓ | 被引用→T_BAS_FLEXVALUESENTRY_L.fentryid |
| 3 | fseq | 序号 | int | - | ✓ |  |
| 4 | fnumber | 编码 | nvarchar(50) | 50 | ✓ |  |
| 5 | fforbid | 禁用 | char(1) | 1 | ✓ |  |
| 6 | FRowlStatus | 行状态 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_FLEXVALUESENTRY.fentryid` ← `T_BAS_FLEXVALUESENTRY_L.fentryid` （FK_bd_flexvaluesentry_l）
- ⬇️ 引用（作为子表）：
  - `T_BAS_FLEXVALUESENTRY.fid` → `T_BAS_FLEXVALUES.fid` （FK_BD_FLEXVALUESENTRY）

### 84. `T_BAS_MAILVIRTUALACCOUNT` — T_BAS_MAILVIRTUALACCOUNT(邮件虚拟帐户)

- 字段 **6** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_BAS_MAILSENDACCOUNT.FWFSendAccount |
| 2 | FAccount | 帐户名称 | varchar(100) | 100 | ✓ |  |
| 3 | FEmailAddress | 邮件地址 | varchar(100) | 100 | ✓ |  |
| 4 | FUserName | 用户名 | varchar(100) | 100 | ✓ |  |
| 5 | FPassword | 密码 | varchar(255) | 255 |  |  |
| 6 | FMailServer | 服务器地址 | int | - | ✓ | FK→T_BAS_MAILSERVER.FID |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_MAILVIRTUALACCOUNT.FID` ← `T_BAS_MAILSENDACCOUNT.FWFSendAccount` （Reference_81）
- ⬇️ 引用（作为子表）：
  - `T_BAS_MAILVIRTUALACCOUNT.FMailServer` → `T_BAS_MAILSERVER.FID` （Reference_80）

### 85. `T_BAS_MOBILECONFIGEXTOP` — T_BAS_MOBILECONFIGEXTOP(移动平台单据启用设置扩展操作)

- 字段 **4** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_BAS_MOBILECONFIGEXTOP_L.FENTRYID |
| 2 | FID | 内码 | int | - | ✓ | PK; FK→T_BAS_MOBILEFORMCONFIG.FID |
| 3 | FSEQ | 序号 | int | - |  |  |
| 4 | FEXTOPOBJECTTYPEID | 移动表单对象 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_MOBILECONFIGEXTOP.FENTRYID` ← `T_BAS_MOBILECONFIGEXTOP_L.FENTRYID` （Reference_114）
- ⬇️ 引用（作为子表）：
  - `T_BAS_MOBILECONFIGEXTOP.FID` → `T_BAS_MOBILEFORMCONFIG.FID` （Reference_115）

### 86. `T_BAS_MOBILECONFIGMULTENTRY` — T_BAS_MOBILECONFIGMULTENTRY(移动平台单据启用设置多单据体)

- 字段 **4** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_BAS_MOBILECONFIGMULTDETAIL.FENTRYID |
| 2 | FID | 内码 | int | - | ✓ | PK; FK→T_BAS_MOBILEFORMCONFIG.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMULTENTRYKEY | 单据体Key | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_MOBILECONFIGMULTENTRY.FENTRYID` ← `T_BAS_MOBILECONFIGMULTDETAIL.FENTRYID` （Reference_122）
- ⬇️ 引用（作为子表）：
  - `T_BAS_MOBILECONFIGMULTENTRY.FID` → `T_BAS_MOBILEFORMCONFIG.FID` （Reference_118）

### 87. `T_BAS_WARNCYCLEDAILYENTRY` — T_BAS_WARNCYCLEDAILYENTRY(预警周期以天为单位分录)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDAILYID | 内码 | varchar(36) | 36 | ✓ | 被引用→T_BAS_WARNCYCLE.? |
| 2 | FWARNCYCLEID | 预警周期内码 | varchar(36) | 36 | ✓ | FK→T_BAS_WARNCYCLE.FWARNCYCLEID |
| 3 | FREPEATINTERVAL | 执行间隔天数 | int | - |  |  |
| 4 | FISEXECUTEONETIME | 是否当天只执行一次 | char(1) | 1 |  |  |
| 5 | FINTERVALTIME | 当天执行的间隔时间 | datetime | - |  |  |
| 6 | FBEGINTIMEBYDAY | 当天执行开始时间 | datetime | - |  |  |
| 7 | FENDTIMEBYDAY | 当天执行结束时间 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_WARNCYCLEDAILYENTRY.FDAILYID` ← `T_BAS_WARNCYCLE.?` （Reference_69）
- ⬇️ 引用（作为子表）：
  - `T_BAS_WARNCYCLEDAILYENTRY.FWARNCYCLEID` → `T_BAS_WARNCYCLE.FWARNCYCLEID` （Reference_70）

### 88. `T_BAS_WXOFFICIALAGENT` — T_BAS_WXOFFICIALAGENT(微信企业号应用)

- 字段 **7** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; FK→T_BAS_WXOFFICIALACC.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_BAS_WXOFFICIALCORP.FENTRYID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FAGENTNAME | 应用名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FAGENTID | 应用ID | int | - | ✓ |  |
| 6 | FAGENTSECRET | 应用密钥 | nvarchar(100) | 100 | ✓ |  |
| 7 | FISDEFAULT | 工作流消息接收缺省应用 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_WXOFFICIALAGENT.FENTRYID` ← `T_BAS_WXOFFICIALCORP.FENTRYID` （FK_WXAGENT_JOIN_WXCROP）
- ⬇️ 引用（作为子表）：
  - `T_BAS_WXOFFICIALAGENT.FID` → `T_BAS_WXOFFICIALACC.FID` （JOIN）

### 89. `T_BD_AUXPTYVALCOMENTRY` — T_BD_AUXPTYVALCOMENTRY(辅助属性值组合表体)

- 字段 **5** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 辅助属性值组合内码 | int | - | ✓ | PK; 被引用→T_BD_AUXPTYVALUEENTITY.FAUXPTYVALUEID; FK→T_BD_AUXPTYVALCOM.FID |
| 3 | FISEFFECTIVE | 有效 | char(1) | 1 | ✓ |  |
| 4 | FSEQ | 序号 | int | - | ✓ |  |
| 5 | FENTRYMATERIALID | 物料内码 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BD_AUXPTYVALCOMENTRY.FID` ← `T_BD_AUXPTYVALUEENTITY.FAUXPTYVALUEID` （Reference_120）
- ⬇️ 引用（作为子表）：
  - `T_BD_AUXPTYVALCOMENTRY.FID` → `T_BD_AUXPTYVALCOM.FID` （Reference_97）

### 90. `T_BD_AUXPTYVALUE` — T_BD_AUXPTYVALUE(辅助属性值)

- 字段 **16** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAUXPTYVALUEID | 辅助属性值内码 | int | - | ✓ | 被引用→T_BD_AUXPTYVALUEENTITY.FAUXPTYVALUEID |
| 2 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 3 | FMATERIALAUXPROPERTYID | 辅助属性内码 | int | - | ✓ | FK→T_BD_FLEXAUXPROPERTY.FID |
| 4 | FFORMID | 单据类型 | varchar(36) | 36 |  |  |
| 5 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 8 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - | ✓ |  |
| 10 | FOPERATIONSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 11 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 12 | FAPPROVERID | 审核人 | int | - |  |  |
| 13 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 14 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 15 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 16 | FISSYSPREINSERT | 是否系统后台添加 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BD_AUXPTYVALUE.FAUXPTYVALUEID` ← `T_BD_AUXPTYVALUEENTITY.FAUXPTYVALUEID` （Reference_95）
- ⬇️ 引用（作为子表）：
  - `T_BD_AUXPTYVALUE.FMATERIALAUXPROPERTYID` → `T_BD_FLEXAUXPROPERTY.FID` （Reference_96）

### 91. `T_BF_INSTANCEENTRY` — T_BF_InstanceEntry (流程路线表)

- 字段 **9** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRouteId | 路线内码 | varchar(36) | 36 | ✓ | 被引用→T_BF_INSTANCEAMOUNT.FRouteId |
| 2 | FInstanceId | 流程实例内码 | varchar(36) | 36 | ✓ | FK→T_BF_INSTANCE.FInstanceId |
| 3 | FLineId | 流程图路线 | int | - | ✓ |  |
| 4 | FSTableName | 来源单据表格Id | varchar(30) | 30 | ✓ |  |
| 5 | FSId | 来源单据内码 | int | - | ✓ |  |
| 6 | FTTableName | 目标单据表格Id | varchar(30) | 30 | ✓ |  |
| 7 | FTId | 目标单据内码 | int | - | ✓ |  |
| 8 | FFirstNode | 流程首节点 | char(1) | 1 | ✓ |  |
| 9 | FCreateTime | 发生时间 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BF_INSTANCEENTRY.FRouteId` ← `T_BF_INSTANCEAMOUNT.FRouteId` （Reference_15）
- ⬇️ 引用（作为子表）：
  - `T_BF_INSTANCEENTRY.FInstanceId` → `T_BF_INSTANCE.FInstanceId` （业务流程--从表）

### 92. `T_BF_INSTANCEENTRYHIS` — T_BF_InstanceEntryHis (流程路线历史表)

- 字段 **12** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRouteId | 路线内码 | varchar(36) | 36 | ✓ | 被引用→T_BF_INSTANCEAMOUNTHIS.FRouteId |
| 2 | FInstanceId | 流程实例内码 | varchar(36) | 36 | ✓ | FK→T_BF_INSTANCEHIS.FInstanceId |
| 3 | FLineId | 流程图路线 | int | - | ✓ |  |
| 4 | FSTableName | 来源单据表格 | varchar(30) | 30 | ✓ |  |
| 5 | FSTableId | 来源单据表格Id | int | - |  |  |
| 6 | FSId | 来源单据内码 | int | - | ✓ |  |
| 7 | FTTableName | 目标单据表格 | varchar(30) | 30 | ✓ |  |
| 8 | FTTableId | 目标单据表格Id | int | - |  |  |
| 9 | FTId | 目标单据内码 | int | - | ✓ |  |
| 10 | FFirstNode | 流程首节点 | char(1) | 1 | ✓ |  |
| 11 | FCreateTime | 发生时间 | datetime | - |  |  |
| 12 | FBackUpTime | 归档时间 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BF_INSTANCEENTRYHIS.FRouteId` ← `T_BF_INSTANCEAMOUNTHIS.FRouteId` （Reference_16）
- ⬇️ 引用（作为子表）：
  - `T_BF_INSTANCEENTRYHIS.FInstanceId` → `T_BF_INSTANCEHIS.FInstanceId` （业务流程--从表）

### 93. `T_MDL_DOMAINMODELSUB` — t_mdl_domainmodelsub(子领域)

- 字段 **9** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSUBMODELTYPEID | 子领域编码 | int | - | ✓ | 被引用→T_MDL_DOMAINMODELSUB_L.FSUBMODELTYPEID |
| 2 | FMODELCLASS | model层实现类 | varchar(150) | 150 |  |  |
| 3 | FVIEWCLASS | view层实现类 | varchar(150) | 150 |  |  |
| 4 | FCONTROLLER | controller层实现类 | varchar(150) | 150 |  |  |
| 5 | FMODELEVENTPROXY | model插件代理 | varchar(150) | 150 |  |  |
| 6 | FVIEWEVENTPROXY | view插件代理 | varchar(150) | 150 |  |  |
| 7 | FSUBDESIGNERCLASS | 设计器 | varchar(150) | 150 |  |  |
| 8 | FIMGKEY | 图标 | varchar(30) | 30 |  |  |
| 9 | FID | 领域编码 | int | - |  | PK; FK→T_MDL_DOMAINMODETYPE.FID |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_DOMAINMODELSUB.FSUBMODELTYPEID` ← `T_MDL_DOMAINMODELSUB_L.FSUBMODELTYPEID` （子领域多语言）
- ⬇️ 引用（作为子表）：
  - `T_MDL_DOMAINMODELSUB.FID` → `T_MDL_DOMAINMODETYPE.FID` （子领域引用领域）

### 94. `T_MDL_FORMBUSINESSPARAMS` — t_mdl_formbusinessparams(可选表单服务的参数)

- 字段 **6** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FParamID | 参数编码 | int | - | ✓ | 被引用→t_mdl_formbusinessparams_l.FParamID |
| 2 | FACTIONID | 表单服务编码 | int | - | ✓ | FK→t_mdl_formbusiness.FActionID |
| 3 | FSEQ | 顺序 | int | - | ✓ |  |
| 4 | FOPTION | 选项 | int | - | ✓ |  |
| 5 | FNAME | 名称 | varchar(50) | 50 | ✓ |  |
| 6 | FFIELDTYPE | 适用字段 | varchar(250) | 250 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_FORMBUSINESSPARAMS.FParamID` ← `t_mdl_formbusinessparams_l.FParamID` （表单服务参数多语言）
- ⬇️ 引用（作为子表）：
  - `T_MDL_FORMBUSINESSPARAMS.FACTIONID` → `t_mdl_formbusiness.FActionID` （表单服务引用参数）

### 95. `T_MDL_IMAGERESOURCE` — t_mdl_imageresource(图片资源)

- 字段 **4** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCATEGORYID | 目录编码 | int | - | ✓ | FK→T_MDL_IMAGECATEGORY.FID |
| 2 | FKEY | 图片资源编码 | varchar(30) | 30 | ✓ | 被引用→t_mdl_imageresource_l.FKey |
| 3 | FNAME | 图片文件名 | nvarchar(255) | 255 | ✓ |  |
| 4 | FFILEFORMAT | 格式 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_IMAGERESOURCE.FKEY` ← `t_mdl_imageresource_l.FKey` （图片资源多语言）
- ⬇️ 引用（作为子表）：
  - `T_MDL_IMAGERESOURCE.FCATEGORYID` → `T_MDL_IMAGECATEGORY.FID` （图片资源引用目录）

### 96. `T_META_OBJECTTYPEVIEW` — t_meta_objecttypeview(业务对象视图)

- 字段 **14** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 视图编码 | varchar(36) | 36 | ✓ | PK; 被引用→T_META_OBJECTTYPEVIEW_L.FID |
| 2 | FVERSION | 版本 | varchar(20) | 20 |  |  |
| 3 | FKernelXml | 通用版本xml | xml | - |  |  |
| 4 | FBaseObjectID | 业务对象标识 | varchar(36) | 36 | ✓ |  |
| 5 | FDevType | 开发类型（默认、二次开发而成） | smallint | - | ✓ |  |
| 6 | FSupplierName | 供应商名称 | varchar(100) | 100 |  |  |
| 7 | FPassword | 供应商密码 | image | - |  |  |
| 8 | FModifierId | 最后修改人 | int | - |  |  |
| 9 | FModifyDate | 最后修改日期 | datetime | - |  |  |
| 10 | FComputerInfo | 修改该业务对象的机器信息 | varchar(255) | 255 |  |  |
| 11 | FDEPENDENCYOBJECTID | 依赖对象 | varchar(36) | 36 |  | FK→T_META_OBJECTTYPE.FID |
| 12 | FINHERITPATH | 继承路径 | varchar(255) | 255 |  |  |
| 13 | FPackageId | 扩展包Id | varchar(36) | 36 |  |  |
| 14 | FMAINVERSION | 主版本 | varchar(100) | 100 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_META_OBJECTTYPEVIEW.FID` ← `T_META_OBJECTTYPEVIEW_L.FID` （视图多语言）
- ⬇️ 引用（作为子表）：
  - `T_META_OBJECTTYPEVIEW.FDEPENDENCYOBJECTID` → `T_META_OBJECTTYPE.FID` （业务对象多视图）

### 97. `T_MOB_TmpList` — T_MOB_TmpList(移动向导模板)

- 字段 **12** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK; 被引用→T_MOB_TmpList_L.FID |
| 2 | FOBJECTTYPEID | 模板对象编号 | varchar(36) | 36 | ✓ |  |
| 3 | FOBJECTXML | 模板元数据 | xml | - |  |  |
| 4 | FTMPTYPEID | 模板分组 | varchar(36) | 36 | ✓ | FK→T_MOB_TmpType.FID |
| 5 | FMODELTYPEID | 领域编号 | int | - | ✓ |  |
| 6 | FSUBMODELTYPEID | 子领域编号 | int | - |  |  |
| 7 | FPICTURE | 单据图片 | image | - |  |  |
| 8 | FLISTPICTURE | 列表图片 | image | - |  |  |
| 9 | FCREATEMEN | 创建人 | int | - |  |  |
| 10 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 11 | FMODIFYMEN | 修改人 | int | - |  |  |
| 12 | FMODIFYTIME | 修改时间 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MOB_TmpList.FID` ← `T_MOB_TmpList_L.FID` （向导模板关系）
- ⬇️ 引用（作为子表）：
  - `T_MOB_TmpList.FTMPTYPEID` → `T_MOB_TmpType.FID` （Reference_34）

### 98. `T_ORG_ACCTSYSENTRY` — T_ORG_ACCTSYSENTRY(会计核算体系之会计主体)

- 字段 **16** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 会计主体分录内码 | int | - | ✓ | PK; 被引用→T_ORG_ACCTSYSDETAIL.FENTRYID |
| 2 | FACCTSYSTEMID | 会计核算体系内码 | int | - | ✓ | FK→T_ORG_ACCOUNTSYSTEM.FACCTSYSTEMID |
| 3 | FMAINORGID | 会计主体 | int | - | ✓ |  |
| 4 | FACOUNTTYPE | 类型 | smallint | - | ✓ |  |
| 5 | FFORBIDSTATUS | 禁用 | char(1) | 1 | ✓ |  |
| 6 | FFORBIDORID | 禁用人 | int | - | ✓ |  |
| 7 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 8 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 11 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 13 | FNUMBER | 编号 | nvarchar(30) | 30 | ✓ |  |
| 14 | FACCTCLDID | 会计日历 | int | - | ✓ |  |
| 15 | FDEFACCTPOLICY | 默认会计政策 | int | - |  |  |
| 16 | FAcctPolicyLst | 适用会计政策（列表显示用） | nvarchar(255) | 255 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ORG_ACCTSYSENTRY.FENTRYID` ← `T_ORG_ACCTSYSDETAIL.FENTRYID` （会计核算体系下级组织属于会计主体）
- ⬇️ 引用（作为子表）：
  - `T_ORG_ACCTSYSENTRY.FACCTSYSTEMID` → `T_ORG_ACCOUNTSYSTEM.FACCTSYSTEMID` （会计核算体系会计主体）

### 99. `T_ORG_BDCTRLPOLICY` — t_org_bdctrlpolicy(基础资料控制策略)

- 字段 **9** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPOLICYID | 控制策略内码 | varchar(36) | 36 | ✓ | 被引用→T_ORG_BDCTRLTORGENTRY.FPOLICYID |
| 2 | FBASEDATATYPEID | 基础资料类型 | varchar(36) | 36 | ✓ |  |
| 3 | FCREATEORGID | 定义组织 | int | - | ✓ | FK→t_org_organizations.FORGID |
| 4 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FCHECKFIELDS | 检查字段 | varchar(255) | 255 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ORG_BDCTRLPOLICY.FPOLICYID` ← `T_ORG_BDCTRLTORGENTRY.FPOLICYID` （基础控制策略目的组织）
- ⬇️ 引用（作为子表）：
  - `T_ORG_BDCTRLPOLICY.FCREATEORGID` → `t_org_organizations.FORGID` （基础资料控制策略引用组织）

### 100. `T_ORG_BDCTRLTORGENTRY` — t_org_bdctrltorgentry(基础资料控制策略之目的组织)

- 字段 **4** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTARGETORGENTRYID | 明细分录内码 | varchar(36) | 36 | ✓ | 被引用→T_ORG_BDCTRLPROPENTRY.FTARGETORGENTRYID |
| 2 | FPOLICYID | 控制策略内码 | varchar(36) | 36 | ✓ | FK→T_ORG_BDCTRLPOLICY.FPOLICYID |
| 3 | FTARGETORGID | 组织内码 | int | - | ✓ |  |
| 4 | FISFORBIDDEN | 是否同步禁用 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ORG_BDCTRLTORGENTRY.FTARGETORGENTRYID` ← `T_ORG_BDCTRLPROPENTRY.FTARGETORGENTRYID` （基础控制策略属性定义）
- ⬇️ 引用（作为子表）：
  - `T_ORG_BDCTRLTORGENTRY.FPOLICYID` → `T_ORG_BDCTRLPOLICY.FPOLICYID` （基础控制策略目的组织）

### 101. `T_ORG_BIZRELATION` — t_org_bizrelation(组织业务关系)

- 字段 **13** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBIZRELATIONID | 组织业务关系内码 | int | - | ✓ | 被引用→T_ORG_BIZRELATIONENTRY.FBIZRELATIONID |
| 2 | FBRTYPEID | 业务类型内码 | int | - | ✓ | FK→T_ORG_BRTYPE.FBRTYPEID |
| 3 | FCREATORID | 创建人 | int | - | ✓ |  |
| 4 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 5 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 6 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 7 | FFORBIDORID | 禁用人 | int | - | ✓ |  |
| 8 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 9 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 10 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 11 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 12 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 13 | FNUMBER | 编号 | nvarchar(30) | 30 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ORG_BIZRELATION.FBIZRELATIONID` ← `T_ORG_BIZRELATIONENTRY.FBIZRELATIONID` （组织业务关系）
- ⬇️ 引用（作为子表）：
  - `T_ORG_BIZRELATION.FBRTYPEID` → `T_ORG_BRTYPE.FBRTYPEID` （组织业务关系）

### 102. `T_SEC_FIELDPERMISSION` — T_SEC_FIELDPERMISSION(字段授权信息)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fitemid | 内码 | varchar(36) | 36 | ✓ | 被引用→T_SEC_ROLE.? |
| 2 | fforbidstatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 3 | fnumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | fdescription | 描述 | nvarchar(200) | 200 | ✓ |  |
| 5 | FROLEID | 角色内码 | int | - | ✓ | FK→T_SEC_ROLE.FROLEID |
| 6 | FOBJECTTYPEID | 业务对象内码 | varchar(36) | 36 | ✓ |  |
| 7 | FCreatorId | 创建人 | int | - |  |  |
| 8 | FCreateDate | 创建日期 | datetime | - |  |  |
| 9 | FModifierId | 最后修改人 | int | - |  |  |
| 10 | FModifyDate | 最后修改日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SEC_FIELDPERMISSION.fitemid` ← `T_SEC_ROLE.?` （角色的字段权限信息）
- ⬇️ 引用（作为子表）：
  - `T_SEC_FIELDPERMISSION.FROLEID` → `T_SEC_ROLE.FROLEID` （字段授权信息属于哪个角色）

### 103. `T_SEC_USERORG` — T_SEC_USERORG(用户组织关系)

- 字段 **3** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTITYID | 分录内码 | int | - | ✓ | 被引用→T_SEC_USERROLEMAP.FENTITYID |
| 2 | FUSERID | 用户内码 | int | - | ✓ | FK→T_SEC_USER.FUSERID |
| 3 | FORGID | 组织内码 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SEC_USERORG.FENTITYID` ← `T_SEC_USERROLEMAP.FENTITYID` （角色隶属于用户-组织）
- ⬇️ 引用（作为子表）：
  - `T_SEC_USERORG.FUSERID` → `T_SEC_USER.FUSERID` （用户对应多组织）

### 104. `T_WF_APPROVALITEMHIS` — T_WF_APPROVALITEMHIS(待办任务处理明细_历史)

- 字段 **16** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAPPROVALITEMID | 明细内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_APPROVALITEMHIS_L.FAPPROVALITEMID |
| 2 | FAPPROVALASSIGNID | 审批任务内码 | varchar(36) | 36 | ✓ | FK→T_WF_APPROVALASSIGNHIS.FAPPROVALASSIGNID |
| 3 | FOPENTIME | 打开时间 | datetime | - |  |  |
| 4 | FCOMPLETEDTIME | 完成时间 | datetime | - |  |  |
| 5 | FREADSTATUS | 阅读状态 | char(1) | 1 | ✓ |  |
| 6 | FSTATUS | 处理状态 | char(1) | 1 | ✓ |  |
| 7 | FAutomatic | 自动处理 | char(1) | 1 |  |  |
| 8 | FRECEIVERID | 处理人内码 | int | - |  |  |
| 9 | FACTIONRESULT | 处理结果 | nvarchar(50) | 50 |  |  |
| 10 | FDISPOSITION | 处理意见 | nvarchar(255) | 255 |  |  |
| 11 | FRECEIVERPOSTID | 处理人岗位 | int | - |  |  |
| 12 | FClientType | 处理客户端类型 | smallint | - | ✓ |  |
| 13 | FActionResultType | 处理结果审批类型 | smallint | - | ✓ |  |
| 14 | FOpinionId | 审批意见(结构化) | int | - | ✓ |  |
| 15 | FDEVICEID | 产品设备号 | varchar(50) | 50 | ✓ |  |
| 16 | FRejectReturn | 驳回后跳转 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_APPROVALITEMHIS.FAPPROVALITEMID` ← `T_WF_APPROVALITEMHIS_L.FAPPROVALITEMID` （Reference_23）
- ⬇️ 引用（作为子表）：
  - `T_WF_APPROVALITEMHIS.FAPPROVALASSIGNID` → `T_WF_APPROVALASSIGNHIS.FAPPROVALASSIGNID` （待办任务－待办任务处理明细）

### 105. `T_WF_AddsignDef` — T_WF_AddsignDef(加签定义)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAddsignDefId | 加签定义内码 | int | - | ✓ | 被引用→T_WF_ASSIGN.? |
| 2 | FAssignId | 待办任务内码 | varchar(36) | 36 | ✓ | FK→T_WF_ASSIGN.FASSIGNID |
| 3 | FCreatorId | 加签发起人内码 | int | - | ✓ |  |
| 4 | FCreateTime | 创建时间 | datetime | - |  |  |
| 5 | FDisposition | 加签意见 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_AddsignDef.FAddsignDefId` ← `T_WF_ASSIGN.?` （Reference_83）
- ⬇️ 引用（作为子表）：
  - `T_WF_AddsignDef.FAssignId` → `T_WF_ASSIGN.FASSIGNID` （Reference_84）

### 106. `T_WF_PASSROUND` — T_WF_PASSROUND （任务传阅）

- 字段 **4** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPassRoundId | 传阅记录主键 | varchar(36) | 36 | ✓ | 被引用→T_WF_PASSROUNDENTRY.FPassRoundId |
| 2 | FApprovalItemId | 关联的个人任务 | varchar(36) | 36 | ✓ | FK→T_WF_APPROVALITEM.FAPPROVALITEMID |
| 3 | FOriginatorId | 发起人 | int | - | ✓ |  |
| 4 | FCreateTime | 创建时间 | datetime | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_PASSROUND.FPassRoundId` ← `T_WF_PASSROUNDENTRY.FPassRoundId` （Reference_78）
- ⬇️ 引用（作为子表）：
  - `T_WF_PASSROUND.FApprovalItemId` → `T_WF_APPROVALITEM.FAPPROVALITEMID` （Reference_77）

### 107. `T_WF_PASSROUNDENTRY` — T_WF_PASSROUNDENTRY（传阅路线）

- 字段 **6** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRouteId | 传阅路线主键 | varchar(36) | 36 | ✓ | 被引用→T_WF_PASSROUNDMSG.FRouteId |
| 2 | FPassRoundId | 传阅记录主键 | varchar(36) | 36 | ✓ | FK→T_WF_PASSROUND.FPassRoundId |
| 3 | FSrcRouteId | 源路线 | varchar(36) | 36 |  |  |
| 4 | FSenderId | 发送人 | int | - | ✓ |  |
| 5 | FCreateTime | 发送时间 | datetime | - | ✓ |  |
| 6 | FReceiverId | 接收人 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_PASSROUNDENTRY.FRouteId` ← `T_WF_PASSROUNDMSG.FRouteId` （Reference_79）
- ⬇️ 引用（作为子表）：
  - `T_WF_PASSROUNDENTRY.FPassRoundId` → `T_WF_PASSROUND.FPassRoundId` （Reference_78）

### 108. `T_WF_PROCINST` — T_WF_PROCINST(工作流实例)

- 字段 **22** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPROCINSTID | 流程实例内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_ACTINST.FPROCINSTID |
| 2 | FPROCDEFID | 流程定义内码 | varchar(36) | 36 |  |  |
| 3 | FVERSIONID | 流程定义版本内码 | varchar(36) | 36 |  | FK→T_WF_DEFVERSION.FVERSIONID |
| 4 | FTMPID | 流程模版内码 | int | - |  |  |
| 5 | FTMPDETAILID | 流程模版明细内码 | int | - |  |  |
| 6 | FORIGINATORID | 发起人内码 | int | - |  |  |
| 7 | FOriginatorPostId | 发起人岗位内码 | int | - |  |  |
| 8 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 9 | FCOMPLETETIME | 完成时间 | datetime | - |  |  |
| 10 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 11 | FNUMBER | 编码 | nvarchar(100) | 100 |  |  |
| 12 | FMODIFIERID | 修改人 | int | - |  |  |
| 13 | FMODIFYTIME | 修改时间 | datetime | - |  |  |
| 14 | FFAILUREMESSAGE | 异常信息 | ntext | - |  |  |
| 15 | FFAILUREOUTINFO | 异常信息展示 | ntext | - |  |  |
| 16 | FVARINSTLIST | 流程变量Xml | xml | - |  |  |
| 17 | FSummary | 单据摘要 | nvarchar(200) | 200 |  |  |
| 18 | FSUBMITOPINION | 发起意见 | nvarchar(255) | 255 |  |  |
| 19 | FCostHours | 流程总耗时(H) | decimal(10,2) | 10 | ✓ |  |
| 20 | FSubmitStatusKey | 提交状态字段 | varchar(36) | 36 | ✓ |  |
| 21 | FYZJORIGINATOROPENID | 云之家OpenId | nvarchar(50) | 50 |  |  |
| 22 | FYZJGROUPID | 云之家讨论组ID | nvarchar(50) | 50 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_PROCINST.FPROCINSTID` ← `T_WF_ACTINST.FPROCINSTID` （Reference_14）
- ⬇️ 引用（作为子表）：
  - `T_WF_PROCINST.FVERSIONID` → `T_WF_DEFVERSION.FVERSIONID` （流程定义版本－流程实例）

### 109. `T_WF_RECEIVERHIS` — T_WF_RECEIVERHIS(待办任务接收人_历史)

- 字段 **11** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标示 | varchar(36) | 36 | ✓ | PK; 被引用→T_WF_ENTRUSTRECEIVERHIS.FID |
| 2 | FASSIGNID | 待办任务内码 | varchar(36) | 36 | ✓ | FK→T_WF_ASSIGNHIS.FASSIGNID |
| 3 | FRECEIVERID | 接收人内码 | int | - | ✓ |  |
| 4 | FTITLE | 标题 | nvarchar(150) | 150 |  |  |
| 5 | FCONTENT | 内容 | nvarchar(255) | 255 |  |  |
| 6 | FConsignStatus | 委托状态 | smallint | - | ✓ |  |
| 7 | FConsignor | 委托人 | int | - | ✓ |  |
| 8 | FReminderStatus | 催办状态 | smallint | - | ✓ |  |
| 9 | FReminderDate | 催办时间 | datetime | - |  |  |
| 10 | FConsignNames | 委托人名称 | nvarchar(255) | 255 |  |  |
| 11 | FAddsignStatus | 加签状态 | smallint | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_RECEIVERHIS.FID` ← `T_WF_ENTRUSTRECEIVERHIS.FID` （Reference_91）
- ⬇️ 引用（作为子表）：
  - `T_WF_RECEIVERHIS.FASSIGNID` → `T_WF_ASSIGNHIS.FASSIGNID` （待办任务－待办任务接收人）

### 110. `T_WF_TESTPROCINST` — T_WF_TESTPROCINST(工作流测试实例)

- 字段 **22** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPROCINSTID | 流程实例内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_TESTACTINST.FPROCINSTID |
| 2 | FTestCaseId | 测试用例内码 | varchar(36) | 36 |  | FK→T_WF_TESTCASE.FTestCaseId |
| 3 | FPROCDEFID | 流程定义内码 | varchar(36) | 36 |  |  |
| 4 | FVERSIONID | 流程定义版本内码 | varchar(36) | 36 |  |  |
| 5 | FTMPID | 流程模版内码 | int | - |  |  |
| 6 | FTMPDETAILID | 流程模版明细内码 | int | - |  |  |
| 7 | FORIGINATORID | 发起人内码 | int | - |  |  |
| 8 | FOriginatorPostId | 发起人岗位内码 | int | - |  |  |
| 9 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 10 | FCOMPLETETIME | 完成时间 | datetime | - |  |  |
| 11 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 12 | FNUMBER | 编码 | nvarchar(100) | 100 |  |  |
| 13 | FMODIFIERID | 修改人 | int | - |  |  |
| 14 | FMODIFYTIME | 修改时间 | datetime | - |  |  |
| 15 | FFAILUREMESSAGE | 异常信息 | ntext | - |  |  |
| 16 | FFAILUREOUTINFO | 异常信息展示 | ntext | - |  |  |
| 17 | FVARINSTLIST | 流程变量Xml | xml | - |  |  |
| 18 | FTestProcess | 测试图Xml | xml | - |  |  |
| 19 | FSummary | 单据摘要 | nvarchar(200) | 200 |  |  |
| 20 | FSUBMITOPINION | 发起意见 | nvarchar(255) | 255 |  |  |
| 21 | FCostHours | 流程总耗时(H) | decimal(10,2) | 10 | ✓ |  |
| 22 | FSubmitStatusKey | 提交状态字段 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_TESTPROCINST.FPROCINSTID` ← `T_WF_TESTACTINST.FPROCINSTID` （Reference_65）
- ⬇️ 引用（作为子表）：
  - `T_WF_TESTPROCINST.FTestCaseId` → `T_WF_TESTCASE.FTestCaseId` （Reference_68）

### 111. `t_WF_BusinessService` — t_WF_BusinessService(工作流服务）

- 字段 **5** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 服务内码 | int | - | ✓ | PK; 被引用→t_WF_BusinessService_L.FID |
| 2 | FSERVICECODE | 服务编码 | varchar(50) | 50 |  |  |
| 3 | FGROUPNO | 服务组别 | int | - |  | FK→t_wf_ServiceGroup.FGroupID |
| 4 | FSUBSYSTEM | 所属子系统 | varchar(36) | 36 |  |  |
| 5 | FSERVICECLASS | 服务实现类 | varchar(255) | 255 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_WF_BusinessService.FID` ← `t_WF_BusinessService_L.FID` （Reference_62）
- ⬇️ 引用（作为子表）：
  - `t_WF_BusinessService.FGROUPNO` → `t_wf_ServiceGroup.FGroupID` （Reference_63）

### 112. `t_WF_PrcCustomizedConfig` — t_WF_PrcCustomizedConfig(流程版本定制化配置)

- 字段 **8** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTmpVerDetailID | 流程版本定制化ID | int | - | ✓ | 被引用→t_wf_ActivityConfig.? |
| 2 | FTmpDetailID | 模板明细ID | int | - | ✓ |  |
| 3 | FTmpID | 模板ID | int | - |  |  |
| 4 | FVERSIONID | 流程版本ID | varchar(36) | 36 | ✓ |  |
| 5 | FCreatUser | 创建人 | varchar(30) | 30 | ✓ |  |
| 6 | FCreatTime | 创建日期 | datetime | - | ✓ |  |
| 7 | FModifiedUser | 修改人 | varchar(30) | 30 | ✓ |  |
| 8 | FModifiedTime | 修改日期 | datetime | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_WF_PrcCustomizedConfig.FTmpVerDetailID` ← `t_wf_ActivityConfig.?` （Reference_7）
- ⬇️ 引用（作为子表）：
  - `t_WF_PrcCustomizedConfig.?` → `t_wf_prclaunchconfig.ftmpdetailid` （Reference_49）

### 113. `T_ASC_ProcInst` — T_ASC_ProcInst(影像流程实例)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FASCProcInstId | 内码 | int | - | ✓ | 被引用→T_ASC_ActInst.FASCProcInstId |
| 2 | FState | 状态 | smallint | - | ✓ |  |
| 3 | FObjectTypeId | 对象类型内码 | varchar(36) | 36 | ✓ |  |
| 4 | FObjectKeyValue | 对象主键值 | varchar(36) | 36 | ✓ |  |
| 5 | FBillNo | 条码字符串 | varchar(36) | 36 | ✓ |  |
| 6 | FProcInstId | 工作流流程实例 | varchar(36) | 36 | ✓ |  |
| 7 | FCreateDate | 创建时间 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ASC_ProcInst.FASCProcInstId` ← `T_ASC_ActInst.FASCProcInstId` （Reference_108）

### 114. `T_BAS_ATTACHMENT` — T_BAS_ATTACHMENT(附件表)

- 字段 **23** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_BAS_ATTACHMENT_L.FID |
| 2 | FBillType | 单机类型 | nvarchar(50) | 50 |  |  |
| 3 | FInterID | 单据内码 | nvarchar(50) | 50 |  |  |
| 4 | FEntryKey | 单据体标识 | nvarchar(50) | 50 |  |  |
| 5 | FAttachmentName | 附件名称 | nvarchar(255) | 255 |  |  |
| 6 | FBILLNO | 单据编号 | nvarchar(255) | 255 |  |  |
| 7 | FATTACHMENTSIZE | 附件大小 | nvarchar(50) | 50 |  |  |
| 8 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 9 | FAUDITTIME | 审核时间 | datetime | - |  |  |
| 10 | FBILLSTATUS | 单据状态 | char(1) | 1 |  |  |
| 11 | FATTACHMENT | 附件内容 | image | - |  |  |
| 12 | FAUDITMEN | 审核人 | int | - |  |  |
| 13 | FCREATEMEN | 创建人 | int | - |  |  |
| 14 | FENTRYINTERID | 单据体内码 | nvarchar(50) | 50 |  |  |
| 15 | FModifyTime | 修改人 | datetime | - |  |  |
| 16 | FaliasFileName | 别名 | nvarchar(255) | 255 |  |  |
| 17 | FExtName | 扩展名 | nvarchar(30) | 30 |  |  |
| 18 | FNUMBER | 附件编号 | nvarchar(50) | 50 |  |  |
| 19 | FMODIFYMEN | 修改时间 | int | - |  |  |
| 20 | FFileId | 文件编号(文件服务器) | varchar(255) | 255 |  |  |
| 21 | FFILESTORAGE | 文件存储位置 | char(1) | 1 |  |  |
| 22 | FISALLOWDOWNLOAD | 禁止下载 | char(1) | 1 | ✓ |  |
| 23 | FThumbnailId | 缩略图编码 | VARCHAR(255) | 255 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_ATTACHMENT.FID` ← `T_BAS_ATTACHMENT_L.FID` （Reference_52）

### 115. `T_BAS_CLOUDAPPITEM` — T_BAS_CLOUDAPPITEM

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ | 被引用→T_BAS_CLOUDAPPITEM_L.FID |
| 3 | FAPPPATH | 桌面应用路径 | nvarchar(255) | 255 | ✓ |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FCLOUDTYPE | 帐套类型 | varchar(50) | 50 | ✓ |  |
| 6 | FSEQ | 显示顺序 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_CLOUDAPPITEM.FNUMBER` ← `T_BAS_CLOUDAPPITEM_L.FID` （Reference_31）

### 116. `T_BAS_DATASQLCONFIG` — T_BAS_DATASQLCONFIG(初始化数据配置)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标识 | int | - | ✓ | PK; 被引用→T_BAS_DATASQLCONFIGENTRY.FID |
| 2 | FBillNo | 单据编号 | varchar(30) | 30 | ✓ |  |
| 3 | FSQLFileName | 文件名 | varchar(100) | 100 | ✓ |  |
| 4 | FMapSCCMetaFolder | 文件目录 | nvarchar(500) | 500 |  |  |
| 5 | FNOTE | 备注 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_DATASQLCONFIG.FID` ← `T_BAS_DATASQLCONFIGENTRY.FID` （Reference_13）

### 117. `T_BAS_FLEX` — T_BAS_FLEX(弹性域)

- 字段 **19** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_BAS_FLEXCOMBINATION.FFLEXID |
| 2 | FNUMBER | 编码 | varchar(10) | 10 | ✓ |  |
| 3 | FBaseInfo | 基础资料 | varchar(36) | 36 |  |  |
| 4 | FIsDependBaseInfo | 依赖于基础资料 | char(1) | 1 | ✓ |  |
| 5 | FPredefined | 预定义组合值 | char(1) | 1 | ✓ |  |
| 6 | FSeparator | 分隔符 | nvarchar(10) | 10 | ✓ |  |
| 7 | FDisplayFormat | 显示格式 | smallint | - | ✓ |  |
| 8 | FColumnNum | 字段数量 | int | - | ✓ |  |
| 9 | FFormId | 维度数据表单 | varchar(36) | 36 | ✓ |  |
| 10 | FDISPLAYNAMESPECIES | 名称显示格式 | smallint | - | ✓ |  |
| 11 | FValComFormId | 值组合FORMID | varchar(36) | 36 | ✓ |  |
| 12 | FCREATORID | 创建人 | int | - | ✓ |  |
| 13 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 14 | FMODIFIERID | 修改人 | int | - |  |  |
| 15 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 16 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 17 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 18 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 19 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_FLEX.FID` ← `T_BAS_FLEXCOMBINATION.FFLEXID` （Reference_132）

### 118. `T_BAS_FUNCTION` — T_BAS_FUNCTION(常用功能)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fcreatorid | 创建人 | int | - | ✓ |  |
| 2 | FID | 内码(FID) | int | - | ✓ | PK; 被引用→T_BAS_FUNCTION_L.FID |
| 3 | FNUMBER | 编码(FNUMBER) | nvarchar(50) | 50 | ✓ |  |
| 4 | FTHUMB | 图标(FTHUMB) | nvarchar(50) | 50 | ✓ |  |
| 5 | FSUBFUNCID | 功能明细 | nvarchar(50) | 50 |  |  |
| 6 | FFUNCTIONGROUP | 常用功能分组 | int | - |  |  |
| 7 | FSeq | 显示顺序 | int | - |  |  |
| 8 | FCardId | 所处卡片Id | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_FUNCTION.FID` ← `T_BAS_FUNCTION_L.FID` （Reference_54）

### 119. `T_BAS_FUNCTIONGROUP` — T_BAS_FUNCTIONGROUP(常用功能分组)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码(FID) | int | - | ✓ | PK; 被引用→T_BAS_FUNCTIONGROUP_L.FID |
| 2 | FNUMBER | 编码(FNUMBER) | nvarchar(30) | 30 | ✓ |  |
| 3 | FICON | 图标(FICON) | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_FUNCTIONGROUP.FID` ← `T_BAS_FUNCTIONGROUP_L.FID` （Reference_42）

### 120. `T_BAS_ITEM` — T_BAS_ITEM(多类别基础资料主表)

- 字段 **12** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FITEMID | 核算项目内码 fitemid | int | - | ✓ | 被引用→T_BAS_ITEM_L.FITEMID |
| 2 | FMasterId | 主数据内码 | int | - | ✓ |  |
| 3 | FFORMID | 业务对象编码 fformid | varchar(36) | 36 | ✓ |  |
| 4 | FNUMBER | 代码 fnumber | varchar(255) | 255 | ✓ |  |
| 5 | FCreateOrgId | 创建组织内码 | int | - | ✓ |  |
| 6 | FUseOrgId | 使用组织内码 | int | - | ✓ |  |
| 7 | FDocumentStatus | 数据状态 | CHAR(1) | 1 | ✓ |  |
| 8 | FForbidStatus | 禁用状态 | CHAR(1) | 1 | ✓ |  |
| 9 | FCREATORID | 创建人内码 | int | - | ✓ |  |
| 10 | FMODIFIERID | 修改人内码 | int | - | ✓ |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_ITEM.FITEMID` ← `T_BAS_ITEM_L.FITEMID` （核算项目多语言）

### 121. `T_BAS_MOBILECONFIGENTRY` — T_BAS_MOBILECONFIGENTRY(移动平台单据启用设置明细表体)

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_BAS_MOBILECONFIGENTRY_L.FENTRYID |
| 3 | FSEQ | 序号 | int | - |  |  |
| 4 | FFIELDKEY | 字段标识 | nvarchar(50) | 50 |  |  |
| 5 | FFIELDNAME | 字段名称 | nvarchar(50) | 50 |  |  |
| 6 | FLOCAL | 字段位置 | nvarchar(50) | 50 |  |  |
| 7 | FISHEADFIELD | 是否单据头字段 | char(1) | 1 |  |  |
| 8 | FFIELDTYPE | 字段类型(内码) | int | - |  |  |
| 9 | FFIELDTYPENAME | 字段类型 | nvarchar(20) | 20 |  |  |
| 10 | FBASEPROPERTY | 基础资料字段的属性 | nvarchar(50) | 50 |  |  |
| 11 | FHEADKEYFIELD | 单据头关键字段 | char(1) | 1 | ✓ |  |
| 12 | FHIGHLIGHT | 高亮显示 | char(1) | 1 | ✓ |  |
| 13 | FLISTVIEWTOTALSET | 列表视图汇总设置 | varchar(30) | 30 | ✓ |  |
| 14 | FLISTVIEWCOLWIDTHPER | 列表视图列宽占比（%） | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_MOBILECONFIGENTRY.FENTRYID` ← `T_BAS_MOBILECONFIGENTRY_L.FENTRYID` （Reference_9）

### 122. `T_BAS_NETWORKCTRLOBJECT` — T_BAS_NETWORKCTRLOBJECT(网络控制对象表)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | nvarchar(36) | 36 | ✓ | PK; 被引用→T_BAS_NETWORKCTRLOBJECT_L.FID |
| 2 | FNumber | 网控代码 | nvarchar(255) | 255 | ✓ |  |
| 3 | FMetaObjectID | 业务对象 | nvarchar(36) | 36 | ✓ |  |
| 4 | FOperationID | 业务对象操作 | nvarchar(36) | 36 | ✓ |  |
| 5 | FType | 网控类型 | int | - | ✓ |  |
| 6 | FStart | 是否启用 | char(1) | 1 | ✓ |  |
| 7 | FIsDefault | 是否默认 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_NETWORKCTRLOBJECT.FID` ← `T_BAS_NETWORKCTRLOBJECT_L.FID` （网控对象）

### 123. `T_BAS_NETWORKCTRLTYPE` — T_BAS_NETWORKCTRLTYPE(网控类型表)

- 字段 **2** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_BAS_NETWORKCTRLTYPE_L.FID |
| 2 | FNumber | 代码 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_NETWORKCTRLTYPE.FID` ← `T_BAS_NETWORKCTRLTYPE_L.FID` （网控类型）

### 124. `T_BAS_TAXDETAILTEMPLATE` — T_BAS_TAXDETAILTEMPLATE(税组合模版)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标识 | int | - | ✓ | PK; 被引用→T_BAS_TAXDETAILTEMPLATE_L.FID |
| 2 | FFIELDTYPE | 元素类型 | nvarchar(50) | 50 |  |  |
| 3 | FDBFIELDNAME | 数据库字段名 | nvarchar(50) | 50 |  |  |
| 4 | FENTITYNAME | 绑定实体属性名 | nvarchar(50) | 50 |  |  |
| 5 | FSEQ | 排列顺序 | int | - |  |  |
| 6 | FDEFAULTVALUE | 默认值 | nvarchar(255) | 255 |  |  |
| 7 | FLock | 锁定性 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BAS_TAXDETAILTEMPLATE.FID` ← `T_BAS_TAXDETAILTEMPLATE_L.FID` （Reference_41）

### 125. `T_BD_AUXPTYVALCOM` — T_BD_AUXPTYVALCOM(辅助属性值组合)

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 辅助属性值组合内码 | int | - | ✓ | PK; 被引用→T_BD_AUXPTYVALCOMENTRY.FID |
| 2 | FFORMID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 7 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - | ✓ |  |
| 9 | FAPPROVERID | 审核人 | int | - |  |  |
| 10 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 11 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 12 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 13 | FOPERATIONSTATUS | 业务状态 | char(1) | 1 | ✓ |  |
| 14 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BD_AUXPTYVALCOM.FID` ← `T_BD_AUXPTYVALCOMENTRY.FID` （Reference_97）

### 126. `T_BD_FLEXAUXPROPERTYENTITY` — T_BD_FLEXAUXPROPERTYENTITY(辅助属性表体)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 辅助属性内码 | int | - | ✓ | PK; 被引用→T_BD_FLEXAUXPROPERTY.FID |
| 3 | FISENABLE | 启用 | char(1) | 1 | ✓ |  |
| 4 | FORGANIZATIONID | 组织内码 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BD_FLEXAUXPROPERTYENTITY.FID` ← `T_BD_FLEXAUXPROPERTY.FID` （Reference_102）

### 127. `T_BD_FLEXAUXPROPERTY_L` — T_BD_FLEXAUXPROPERTY_L(辅助属性多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 词条id | int | - | ✓ |  |
| 2 | FID | 辅助属性内码 | int | - | ✓ | PK; 被引用→T_BD_FLEXAUXPROPERTY.FID |
| 3 | FLOCALEID | 语言标识 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BD_FLEXAUXPROPERTY_L.FID` ← `T_BD_FLEXAUXPROPERTY.FID` （Reference_101）

### 128. `T_BF_INSTANCE` — T_BF_Instance (流程实例表)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FInstanceId | 流程实例内码 | varchar(36) | 36 | ✓ | 被引用→T_BF_INSTANCEENTRY.FInstanceId |
| 2 | FFlowId | 流程内码 | varchar(36) | 36 | ✓ |  |
| 3 | FSourceId | 来源实例内码 | varchar(36) | 36 | ✓ |  |
| 4 | FMasterId | 全程实例内码 | varchar(36) | 36 | ✓ |  |
| 5 | FStatus | 实例状态 | char(1) | 1 | ✓ |  |
| 6 | FFirstFormId | 发起单据 | varchar(36) | 36 | ✓ |  |
| 7 | FFirstBillId | 发起单据内码 | int | - | ✓ |  |
| 8 | FFirstBillNo | 发起单据编号 | nvarchar(80) | 80 | ✓ |  |
| 9 | FStartTime | 实例创建时间 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BF_INSTANCE.FInstanceId` ← `T_BF_INSTANCEENTRY.FInstanceId` （业务流程--从表）

### 129. `T_BF_INSTANCEHIS` — T_BF_InstanceHis (实例历史表)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FInstanceId | 流程实例内码 | varchar(36) | 36 | ✓ | 被引用→T_BF_INSTANCEENTRYHIS.FInstanceId |
| 2 | FFlowId | 流程内码 | varchar(36) | 36 | ✓ |  |
| 3 | FSourceId | 来源实例内码 | varchar(36) | 36 | ✓ |  |
| 4 | FMasterId | 全程实例内码 | varchar(36) | 36 | ✓ |  |
| 5 | FStatus | 实例状态 | char(1) | 1 | ✓ |  |
| 6 | FFirstFormId | 发起单据 | varchar(36) | 36 | ✓ |  |
| 7 | FFirstBillId | 发起单据内码 | int | - | ✓ |  |
| 8 | FFirstBillNo | 发起单据编码 | nvarchar(80) | 80 | ✓ |  |
| 9 | FStartTime | 实例创建时间 | datetime | - |  |  |
| 10 | FBackUpTime | 归档时间 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BF_INSTANCEHIS.FInstanceId` ← `T_BF_INSTANCEENTRYHIS.FInstanceId` （业务流程--从表）

### 130. `T_BOS_CHARTSCHEME` — T_BOS_CHARTSCHEME

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 方案编码 | varchar(36) | 36 | ✓ | PK; 被引用→T_BOS_CHARTSCHEME_L.FID |
| 2 | FFORMID | 表单编码 | varchar(36) | 36 | ✓ |  |
| 3 | FUSERID | 所属用户 | int | - | ✓ |  |
| 4 | FSEQ | 序号 | int | - | ✓ |  |
| 5 | FSCHEME | 方案明细 | xml | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_BOS_CHARTSCHEME.FID` ← `T_BOS_CHARTSCHEME_L.FID` （方案编码多语言）

### 131. `T_KDS_RptDimensionData` — T_KDS_RptDimensionData(报表维度信息)

- 字段 **2** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDimensionKey | 报表维度内码 | nvarchar(1000) | 1000 | ✓ | 被引用→T_KDS_RptDimensionEntry.FDimensionKey |
| 2 | FDimensionIds | 报表维度 | varchar(1000) | 1000 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_KDS_RptDimensionData.FDimensionKey` ← `T_KDS_RptDimensionEntry.FDimensionKey` （RptDimension_REF_Entry）

### 132. `T_MDL_DBTYPE` — t_mdl_dbtype(值类型描述)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDBTYPEID | 值类型编码 | int | - | ✓ | 被引用→T_MDL_ELEMENTPROPERTY.FVALUETYPE |
| 2 | FDBTYPENAME | 类型名称 | varchar(25) | 25 | ✓ |  |
| 3 | FSQLSTORAGETYPE | ms sql对应编码 | int | - |  |  |
| 4 | FSQLSTORAGETYPENAME | ms sql对应名称 | varchar(25) | 25 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_DBTYPE.FDBTYPEID` ← `T_MDL_ELEMENTPROPERTY.FVALUETYPE` （属性引用数据类型）

### 133. `T_MDL_FILTERCONDITION` — t_mdl_filtercondition(过滤比较符号集)

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 编码 | int | - | ✓ | PK; 被引用→t_mdl_filtercondition_l.FID |
| 2 | FCONDITIONTYPEID | 符号集编码 | int | - | ✓ |  |
| 3 | FSeq | 排列顺序 | int | - | ✓ |  |
| 4 | FOPERATE | 实际比较符 | varchar(50) | 50 |  |  |
| 5 | FINPUTCTLTYPE | 比较值控件类型 | int | - | ✓ |  |
| 6 | FDATASOURCETYPE | 比较值来源类型 | int | - | ✓ |  |
| 7 | FDATAFIELDINDEX | 数据字段索引 | int | - | ✓ |  |
| 8 | FVALUE | 值 | nvarchar(50) | 50 |  |  |
| 9 | FINPUT | 允许录入 | int | - |  |  |
| 10 | FCLASSNAME | 取值插件类 | varchar(150) | 150 |  |  |
| 11 | FISCUST | 是否自定义 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_FILTERCONDITION.FID` ← `t_mdl_filtercondition_l.FID` （过滤比较符号集多语言）

### 134. `T_MDL_FORMFUNCTION` — t_mdl_formfunction(可选表单函数)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 函数编码 | int | - | ✓ | PK; 被引用→T_MDL_FORMFUNCTION_L.FID |
| 2 | FName | 函数 | varchar(50) | 50 | ✓ |  |
| 3 | FDATATYPE | 适用数据类型 | varchar(50) | 50 | ✓ |  |
| 4 | FELEMENTIDS | 元素ID集合 | varchar(200) | 200 |  |  |
| 5 | FSAMPLE | 示例 | varchar(100) | 100 |  |  |
| 6 | FSETCOMPONENT | 配置组件 | varchar(150) | 150 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_FORMFUNCTION.FID` ← `T_MDL_FORMFUNCTION_L.FID` （可选表单函数多语言）

### 135. `T_MDL_FORMOPERATIONTYPE` — t_mdl_formoperationtype(可选表单操作)

- 字段 **15** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 表单操作编码 | int | - | ✓ | PK; 被引用→t_mdl_formoperationtype_l.FID |
| 2 | FOPERATION | 表单操作标示 | varchar(30) | 30 | ✓ |  |
| 3 | FISCONFIRM | 是否给出提示 | int | - | ✓ |  |
| 4 | FRESOURCE | 资源 | nvarchar(250) | 250 |  |  |
| 5 | FENABLEDSTATE | 可用状态 | varchar(50) | 50 |  |  |
| 6 | FOPERELEIDS | 适用元素类型 | varchar(100) | 100 |  |  |
| 7 | FSERVICECLASS | 运行组件 | varchar(150) | 150 | ✓ |  |
| 8 | FDESIGNERCLASS | 设计组件 | varchar(150) | 150 |  |  |
| 9 | FTOPCLASSIDS | 适用的业务领域 | varchar(150) | 150 | ✓ |  |
| 10 | FAPPSCENARIOTYPE | 应用场景类型 | int | - | ✓ |  |
| 11 | FISSupportWF | 是否支持工作流动作 | char(1) | 1 | ✓ |  |
| 12 | FSERVICEINVOKECLASS | 运行服务调用组件 | varchar(150) | 150 |  |  |
| 13 | FSERVICECLASSEXT | 扩展的运行组件 | varchar(150) | 150 |  |  |
| 14 | FWEBSERVICECLASS | WEB服务组件 | varchar(150) | 150 |  |  |
| 15 | FWEBDESIGNERCLASS | WEB服务设计组件 | varchar(150) | 150 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_FORMOPERATIONTYPE.FID` ← `t_mdl_formoperationtype_l.FID` （可选表单操作多语言）

### 136. `T_MDL_FORMVALIDATIONTYPE` — t_mdl_formvalidationtype(单据校验规则类型)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTYPEID | 规则编码 | int | - | ✓ | 被引用→T_MDL_FORMVALIDATIONTYPE_L.FTYPEID |
| 2 | FCATEGORYID | 分类 | int | - | ✓ |  |
| 3 | FTIMINGPOINT | 校验时间点 | varchar(30) | 30 | ✓ |  |
| 4 | FRUNTIMECLASS | 运行时class | varchar(150) | 150 | ✓ |  |
| 5 | FDESIGNERCLASS | 设计时class | varchar(150) | 150 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_FORMVALIDATIONTYPE.FTYPEID` ← `T_MDL_FORMVALIDATIONTYPE_L.FTYPEID` （校验规则多语言）

### 137. `T_MDL_FUNCINTERFACE` — t_mdl_funcinterface(可选表单功能特性)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFuncId | 特性内码 | int | - | ✓ | 被引用→T_MDL_FUNCINTERFACE_L.FFuncId |
| 2 | FNumber | 代码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FModelTypeId | 适用领域内码 | int | - | ✓ |  |
| 4 | FMetaCheckClass | 模版配置校验组件 | varchar(150) | 150 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MDL_FUNCINTERFACE.FFuncId` ← `T_MDL_FUNCINTERFACE_L.FFuncId` （Reference_28）

### 138. `T_META_BASEDATAFLEXTYPE` — T_META_BASEDATAFLEXTYPE(基础资料类型(用于弹性域))

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fbasedatatypeid | 内码 | varchar(36) | 36 | ✓ | 被引用→T_META_BASEDATAFLEXTYPE_L.fbasedatatypeid |
| 2 | fdocmentstatus | 单据状态 | varchar(1) | 1 | ✓ |  |
| 3 | fforbidstatus | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 4 | fnumber | 单据编码 | nvarchar(36) | 36 | ✓ |  |
| 5 | fstrategytype | 策略 | varchar(50) | 50 | ✓ |  |
| 6 | fdatatype | 类型 | varchar(50) | 50 | ✓ |  |
| 7 | fcreatedate | 创建日期 | datetime | - |  |  |
| 8 | fmodifydate | 修改日期 | datetime | - |  |  |
| 9 | fcreatorid | 创建人 | int | - | ✓ |  |
| 10 | fmodifierid | 修改人 | int | - | ✓ |  |
| 11 | flocked | 锁定性 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_META_BASEDATAFLEXTYPE.fbasedatatypeid` ← `T_META_BASEDATAFLEXTYPE_L.fbasedatatypeid` （Reference_25）

### 139. `T_META_CONVERTRULE` — t_meta_convertrule(单据转换规则)

- 字段 **22** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 业务对象编码 | varchar(36) | 36 | ✓ | PK; 被引用→T_META_CONVERTRULE_L.FID |
| 2 | FMODELTYPEID | 领域模型类型编码 | int | - |  |  |
| 3 | FSUBSYSID | 子系统编码 | varchar(36) | 36 |  |  |
| 4 | FMODELTYPESUBID | 子领域编码 | int | - |  |  |
| 5 | FVERSION | 版本 | varchar(20) | 20 |  |  |
| 6 | FISTEMPLATE | 是否模版 | int | - |  |  |
| 7 | FKERNELXML | 通用版本XML | xml | - |  |  |
| 8 | FBASEOBJECTID | 基类的唯一标识 | varchar(36) | 36 |  |  |
| 9 | FDEVTYPE | 开发类型（扩展包、二次开发而成） | smallint | - | ✓ |  |
| 10 | FSUPPLIERNAME | 供应商名称 | varchar(100) | 100 |  |  |
| 11 | FPASSWORD | 供应商密码 | image | - |  |  |
| 12 | FINHERITPATH | 继承路径 | nvarchar(255) | 255 | ✓ |  |
| 13 | FMODIFIERID | 最后修改人 | int | - |  |  |
| 14 | FMODIFYDATE | 最后修改日期 | datetime | - |  |  |
| 15 | FCOMPUTERINFO | 修改该业务对象的机器信息 | varchar(255) | 255 |  |  |
| 16 | FSOURCEFORMID | 源单业务对象内码 | varchar(36) | 36 |  |  |
| 17 | FTARGETFORMID | 目标单业务对象内码 | varchar(36) | 36 |  |  |
| 18 | FSTATUS | 规则状态 | char(1) | 1 |  |  |
| 19 | FISDEFAULT | 是否默认规则 | char(1) | 1 |  |  |
| 20 | FINVISIBLE | 运行时隐藏 | char(1) | 1 |  |  |
| 21 | FPackageId | 扩展包Id | varchar(36) | 36 |  |  |
| 22 | FMAINVERSION | 主数据版本 | varchar(100) | 100 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_META_CONVERTRULE.FID` ← `T_META_CONVERTRULE_L.FID` （转换规则--多语言）

### 140. `T_META_FUNCDETAIL` — t_meta_funcdetail(菜单调用参数)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 功能参数编码 | varchar(36) | 36 | ✓ | PK; 被引用→T_META_MENUFUNC.FFUNCID |
| 2 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 3 | FOBJECTID | 调用对象编码 | varchar(36) | 36 |  |  |
| 4 | FPARAM | 调用参数 | nvarchar(512) | 512 |  |  |
| 5 | FTYPE | 调用类型 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_META_FUNCDETAIL.FID` ← `T_META_MENUFUNC.FFUNCID` （功能参数被菜单调用）

### 141. `T_META_TRACKERBILLTABLE` — t_meta_trackerbilltable(单据状态追踪数据库表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTABLEID | 回写表内码 | int | - | ✓ | 被引用→T_META_WRITEBACKFIELD.FTABLEID |
| 2 | FTABLENAME | 回写表名 | varchar(36) | 36 | ✓ |  |
| 3 | FPKFIELDNAME | 表主键字段名 | varchar(36) | 36 |  |  |
| 4 | FOBJECTTYPEID | 业务对象内码 | varchar(36) | 36 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_META_TRACKERBILLTABLE.FTABLEID` ← `T_META_WRITEBACKFIELD.FTABLEID` （Reference_27）

### 142. `T_MOB_CHARTDATA_TEST` — T_MOB_CHARTDATA_TEST(移动图表测试数据)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_MOB_CHARTDATAENTRY_TEST.? |
| 2 | FBILLNO | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCAPTION | 图表名称 | nvarchar(50) | 50 | ✓ |  |
| 4 | FXAXISNAME | X轴名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FYAXISNAME | Y轴名称 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MOB_CHARTDATA_TEST.FID` ← `T_MOB_CHARTDATAENTRY_TEST.?` （Reference_33）

### 143. `T_MOB_CloudLightApp` — T_MOB_CloudLightApp(金蝶云移动轻应用)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_MOB_CloudLightApp_L.? |
| 2 | FNUMBER | 编码 | nvarchar(50) | 50 | ✓ |  |
| 3 | FMAINFORM | 入口表单 | varchar(36) | 36 | ✓ |  |
| 4 | FFORMTYPE | 发布类型 | char(1) | 1 | ✓ |  |
| 5 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 6 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 7 | FISSYS | 系统内置轻应用 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MOB_CloudLightApp.FID` ← `T_MOB_CloudLightApp_L.?` （Reference_130）

### 144. `T_MOB_DDCorpInfo` — T_MOB_DDCorpInfo(钉钉企业信息)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_MOB_DDAppInfo.FID |
| 2 | FCorpID | 企业Id | nvarchar(100) | 100 | ✓ |  |
| 3 | FCorpName | 企业名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 5 | FMODIFYDATE | 修改时间 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MOB_DDCorpInfo.FID` ← `T_MOB_DDAppInfo.FID` （Reference_129）

### 145. `T_MOB_IntegrationInfo` — T_MOB_IntegrationInfo(第三方集成信息)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FCorpID | 企业Id | nvarchar(100) | 100 | ✓ | 被引用→T_MOB_IntegrationAppInfo.FID |
| 3 | FCorpName | 企业名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FASSEMBLYNAME | 消息推送实现类 | varchar(200) | 200 |  |  |
| 5 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 6 | FMODIFYDATE | 修改时间 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MOB_IntegrationInfo.FCorpID` ← `T_MOB_IntegrationAppInfo.FID` （Reference_136）

### 146. `T_MOB_MSGAPP` — T_MOB_MSGAPP(消息推送App信息)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_MOB_MSGINFO.FENTERPRISE |
| 2 | FNAME | 名称 | varchar(50) | 50 |  |  |
| 3 | FPACKAGENAME | 包名 | varchar(50) | 50 |  |  |
| 4 | FAPPID | APPID | varchar(50) | 50 |  |  |
| 5 | FAPPKEY | APPKEY | varchar(50) | 50 |  |  |
| 6 | FAPPSECRET | APPSECRET | varchar(50) | 50 |  |  |
| 7 | FIOSBUNDLEID | IOSBUNDLEID | varchar(50) | 50 |  |  |
| 8 | FIOSAPPID | IOSAPPID | varchar(50) | 50 |  |  |
| 9 | FIOSAPPKEY | IOSAPPKEY | varchar(50) | 50 |  |  |
| 10 | FIOSAPPSECRET | IOSAPPSECRET | varchar(50) | 50 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MOB_MSGAPP.FID` ← `T_MOB_MSGINFO.FENTERPRISE` （Reference_36）

### 147. `T_MOB_MSGREGISTER` — T_MOB_MSGREGISTER(消息推送企业注册)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK; 被引用→T_MOB_MSGINFO.FAPP |
| 2 | FNAME | 企业名称 | nvarchar(50) | 50 |  |  |
| 3 | FCONTACTS | 联系人 | nvarchar(50) | 50 |  |  |
| 4 | FMOBILENUMBER | 电话 | nvarchar(50) | 50 |  |  |
| 5 | FEMAIL | Email | nvarchar(50) | 50 |  |  |
| 6 | FBILLSTATUS | 单据状态 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MOB_MSGREGISTER.FID` ← `T_MOB_MSGINFO.FAPP` （Reference_35）

### 148. `T_Meta_StorageService` — T_Meta_StorageService(云存储配置信息表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_Meta_StorageService_L.FID |
| 2 | FCLASSNAME | 类名 | varchar(200) | 200 |  |  |
| 3 | FCONFIGFORMID | 配置界面ID | varchar(36) | 36 |  |  |
| 4 | FKERNELXML | 存储参数 | xml | - |  |  |
| 5 | FUSED | 是否启用 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_Meta_StorageService.FID` ← `T_Meta_StorageService_L.FID` （Reference_37）

### 149. `T_ORG_ORGFUNC` — t_org_orgfunc(组织职能)

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGFUNCID | 内码 | int | - | ✓ | 被引用→t_org_orgfunc_l.FORGFUNCID |
| 2 | FNUMBER | 组织职能编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FISSYSPRESET | 是否系统预置 | char(1) | 1 | ✓ |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 6 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 7 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 8 | FFORBIDSTATUS | 禁用 | char(1) | 1 | ✓ |  |
| 9 | FFORBIDORID | 禁用人 | int | - | ✓ |  |
| 10 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 11 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ORG_ORGFUNC.FORGFUNCID` ← `t_org_orgfunc_l.FORGFUNCID` （组织职能多语言）

### 150. `T_SEC_DATARULEGROUPDATA` — T_SEC_DATARULEGROUPDATA(分组权限分组数据)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK; 被引用→T_SEC_DATARULEGROUPDETAIL.FGROUPID |
| 2 | FITEMID | 数据规则Id | varchar(36) | 36 | ✓ |  |
| 3 | FGROUPFIELD | 分组字段key | varchar(50) | 50 | ✓ |  |
| 4 | FCREATETIME | 创建时间 | datetime | - | ✓ |  |
| 5 | FFORMTYPE | 单据类型 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SEC_DATARULEGROUPDATA.FID` ← `T_SEC_DATARULEGROUPDETAIL.FGROUPID` （Reference_SEC_GRUOPDETAIL_FID）

### 151. `T_WF_ConditionType` — T_WF_ConditionType（自定义条件类型）

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_WF_ConditionType_L.FID |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCreatorId | 创建人 | int | - | ✓ |  |
| 4 | FCreateDate | 创建日期 | datetime | - | ✓ |  |
| 5 | FModifierId | 修改人 | int | - | ✓ |  |
| 6 | FModifyDate | 修改日期 | datetime | - | ✓ |  |
| 7 | FDocumentStatus | 数据状态 | char(1) | 1 | ✓ |  |
| 8 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 9 | FObjectTypeId | 条件单据类型 | varchar(36) | 36 | ✓ |  |
| 10 | FParseClass | 条件解析类 | nvarchar(500) | 500 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_ConditionType.FID` ← `T_WF_ConditionType_L.FID` （Reference_104）

### 152. `T_WF_MultiApprovalDesc` — T_WF_MultiApprovalDesc(单据多级审核描述表)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFormId | 业务对象 | varchar(36) | 36 | ✓ | 被引用→T_WF_MultiApprovalDesc_L.FFormId |
| 2 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 3 | FMATabName | 单据多级审核表名 | varchar(50) | 50 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_MultiApprovalDesc.FFormId` ← `T_WF_MultiApprovalDesc_L.FFormId` （Reference_54）

### 153. `T_WF_OpinionInfo` — T_WF_OpinionInfo（审批意见）

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_WF_OpinionInfo_L.FID |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCreatorId | 创建人 | int | - | ✓ |  |
| 4 | FCreateDate | 创建日期 | datetime | - | ✓ |  |
| 5 | FModifierId | 修改人 | int | - | ✓ |  |
| 6 | FModifyDate | 修改日期 | datetime | - | ✓ |  |
| 7 | FDocumentStatus | 数据状态 | char(1) | 1 | ✓ |  |
| 8 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 9 | FApprovalType | 审批类型 | varchar(20) | 20 | ✓ |  |
| 10 | FBillType | 单据类型 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_OpinionInfo.FID` ← `T_WF_OpinionInfo_L.FID` （Reference_104）

### 154. `T_WF_PROCESSTYPE` — T_WF_PROCESSTYPE(工作流流程分类)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_WF_PROCESSTYPE_L.FID |
| 2 | FNUMBER | 编码 | nvarchar(100) | 100 | ✓ |  |
| 3 | FGROUPID | 分组内码 | varchar(36) | 36 | ✓ |  |
| 4 | FPARENTID | 父内码 | int | - | ✓ |  |
| 5 | FFULLPARENTID | 所有父内码 | varchar(500) | 500 | ✓ |  |
| 6 | FLEFT | FLeft | int | - | ✓ |  |
| 7 | FRIGHT | FRight | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_PROCESSTYPE.FID` ← `T_WF_PROCESSTYPE_L.FID` （Reference_30）

### 155. `T_WF_PROCINSTHIS` — T_WF_PROCINSTHIS(工作流实例_历史)

- 字段 **22** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPROCINSTID | 流程实例内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_ACTINSTHIS.FPROCINSTID |
| 2 | FPROCDEFID | 流程定义内码 | varchar(36) | 36 |  |  |
| 3 | FVERSIONID | 流程定义版本内码 | varchar(36) | 36 |  |  |
| 4 | FTMPID | 流程模版内码 | int | - |  |  |
| 5 | FTMPDETAILID | 流程模版明细内码 | int | - |  |  |
| 6 | FORIGINATORID | 发起人内码 | int | - |  |  |
| 7 | FOriginatorPostId | 发起人岗位内码 | int | - |  |  |
| 8 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 9 | FCOMPLETETIME | 完成时间 | datetime | - |  |  |
| 10 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 11 | FNUMBER | 编码 | nvarchar(100) | 100 |  |  |
| 12 | FMODIFIERID | 修改人 | int | - |  |  |
| 13 | FMODIFYTIME | 修改时间 | datetime | - |  |  |
| 14 | FFAILUREMESSAGE | 异常信息 | ntext | - |  |  |
| 15 | FFAILUREOUTINFO | 异常信息展示 | ntext | - |  |  |
| 16 | FVARINSTLIST | 流程变量Xml | xml | - |  |  |
| 17 | FSummary | 单据摘要 | nvarchar(200) | 200 |  |  |
| 18 | FSUBMITOPINION | 发起意见 | nvarchar(255) | 255 |  |  |
| 19 | FCostHours | 流程总耗时(H) | decimal(10,2) | 10 | ✓ |  |
| 20 | FSubmitStatusKey | 提交状态字段 | varchar(36) | 36 | ✓ |  |
| 21 | FYZJORIGINATOROPENID | 云之家OpenId | nvarchar(50) | 50 |  |  |
| 22 | FYZJGROUPID | 云之家讨论组ID | nvarchar(50) | 50 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_PROCINSTHIS.FPROCINSTID` ← `T_WF_ACTINSTHIS.FPROCINSTID` （Reference_14）

### 156. `T_WF_TESTCASE` — T_WF_TESTCASE(工作流测试用例)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTestCaseId | 测试用例内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_TESTPROCINST.FTestCaseId |
| 2 | FTestTarget | 测试的目标 | char(1) | 1 |  |  |
| 3 | FPROCDEFID | 流程定义内码 | varchar(36) | 36 |  |  |
| 4 | FVERSIONID | 流程定义版本内码 | varchar(36) | 36 |  |  |
| 5 | FTMPID | 流程模版内码 | int | - |  |  |
| 6 | FTMPDETAILID | 流程模版明细内码 | int | - |  |  |
| 7 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 8 | FCOMPLETETIME | 完成时间 | datetime | - |  |  |
| 9 | FDEFINITIONXML | 流程定义XML | xml | - |  |  |
| 10 | FDESIGNERXML | 流程设计器XML | xml | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_WF_TESTCASE.FTestCaseId` ← `T_WF_TESTPROCINST.FTestCaseId` （Reference_68）

### 157. `t_ASC_DistLog` — t_ASC_DistLog（分配日志）

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 主键 | int | - | ✓ | 被引用→t_ASC_DistLogAssign.FId |
| 2 | FBillNo | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDistPolicyId | 分配策略内码 | int | - | ✓ |  |
| 4 | FDistTime | 分配时间 | datetime | - | ✓ |  |
| 5 | FDistQty | 分配数量 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_ASC_DistLog.FId` ← `t_ASC_DistLogAssign.FId` （Reference_106）

### 158. `t_KDS_Rpt` — t_KDS_Rpt(电子表格主表)

- 字段 **53** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRptID | 报表ID | varchar(36) | 36 | ✓ | 被引用→t_KDS_Rpt_l.FRptID |
| 2 | FNumber | 代码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FName | 名称 | nvarchar(80) | 80 | ✓ |  |
| 4 | FRptType | 报表类型 | int | - | ✓ |  |
| 5 | FCYCLEID | 报表周期 | int | - | ✓ |  |
| 6 | FDescription | 描述 | nvarchar(255) | 255 | ✓ |  |
| 7 | FIsSample | 是否模版 | char(1) | 1 | ✓ |  |
| 8 | FSampleID | 报表模版ID | varchar(36) | 36 | ✓ |  |
| 9 | FYear | 年 | int | - | ✓ |  |
| 10 | FPeriod | 期 | int | - | ✓ |  |
| 11 | FDay | 日期 | datetime | - |  |  |
| 12 | FRptStyleType | 样式类型 | int | - | ✓ |  |
| 13 | FBookID | 默认取数账簿 | int | - | ✓ |  |
| 14 | FCurrencyID | 币别 | int | - | ✓ |  |
| 15 | FCurrUnitID | 金额单位 | int | - | ✓ |  |
| 16 | FModifierId | 修改人 | int | - | ✓ |  |
| 17 | FModifyDate | 修改日期 | datetime | - |  |  |
| 18 | FAUDITORID | 审核人 | bigint | - | ✓ |  |
| 19 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 20 | FFORBIDDERID | 禁用人 | bigint | - | ✓ |  |
| 21 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 22 | FCreatorId | 创建人内码 | int | - | ✓ |  |
| 23 | FCreateDate | 创建日期 | datetime | - |  |  |
| 24 | FDocumentStatus | 数据状态 | char(1) | 1 | ✓ |  |
| 25 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 26 | FAcctSystemID | 核算体系 | int | - | ✓ |  |
| 27 | FOrgId | 核算组织 | int | - | ✓ |  |
| 28 | FProfitCenterID | 利润中心 | int | - | ✓ |  |
| 29 | FUseOrgId | 使用组织 | int | - | ✓ |  |
| 30 | FCreateOrgId | 创建组织 | int | - |  |  |
| 31 | FVerifyStatus | 表内检查状态 | char(1) | 1 |  |  |
| 32 | FShowInfo | 报表披露信息 | ntext | - |  |  |
| 33 | FKEYWORD | 关键字 | nvarchar(255) | 255 |  |  |
| 34 | FVerifyResult | 报表检查结果 | char(1) | 1 |  |  |
| 35 | FVerifyDate | 报表检查时间 | datetime | - |  |  |
| 36 | FSAMPLETYPEID | 报表模板类别 | int | - |  |  |
| 37 | FACCTTABLEID | 默认取数科目表 | int | - |  |  |
| 38 | FCREATESTYLE | 创建方式 | int | - | ✓ |  |
| 39 | FISAUTOCREATE | 是否自动生成 | char(1) | 1 | ✓ |  |
| 40 | FSourceId | 数据来源 | varchar(36) | 36 |  |  |
| 41 | FATTACHMENTCOUNT | 附件数 | int | - |  |  |
| 42 | FPolicyId | 会计政策 | int | - | ✓ |  |
| 43 | FRptStyle | 报表样式 | image | - |  |  |
| 44 | FVersion | 版本 | varchar(3) | 3 | ✓ |  |
| 45 | FISFILLDIMENSION | 是否填充维度值 | char(1) | 1 |  |  |
| 46 | FLOCKPWD | 锁定密码 | varchar(255) | 255 |  |  |
| 47 | FMEMO | 加密因子 | varchar(36) | 36 |  |  |
| 48 | FRELATERPTID | 备份报表关联的源表ID | varchar(36) | 36 | ✓ |  |
| 49 | FISADJUSTBACKUP | 标示是否是备份报表 | char(1) | 1 | ✓ |  |
| 50 | FRECALTIME | 最近重算时间 | datetime | - |  |  |
| 51 | FEXTPROPERTY | 报表扩展属性 | image | - |  |  |
| 52 | FPREOPENTYPE | 上次打开类型 | char(1) | 1 | ✓ |  |
| 53 | FJSONCONTENT | JSON格式内容 | image | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_KDS_Rpt.FRptID` ← `t_KDS_Rpt_l.FRptID` （Rpt_REF_L）

### 159. `t_Kds_ItemInSample` — t_Kds_ItemInSample(报表模板项目关系)

- 字段 **2** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 关系内码 | int | - | ✓ | PK; 被引用→t_Kds_ItemInSampleEntry.FID |
| 2 | FRptID | 报表模板内码 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_Kds_ItemInSample.FID` ← `t_Kds_ItemInSampleEntry.FID` （ItemInSamle_REF_Entry）

### 160. `t_Kds_ItemRelationAllocate` — t_Kds_ItemRelationAllocate（表间勾稽关系分配表）

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 勾稽关系分配内码 | int | - | ✓ | 被引用→t_Kds_ItemRelaAllocateEntry.FId |
| 2 | FTEMPLATEID | 报表模板 | varchar(36) | 36 | ✓ |  |
| 3 | FTemplateTypeID | 模板类型 | int | - | ✓ |  |
| 4 | FOrgId | 核算组织内码 | int | - | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 8 | FMODIFYDATE | 修改时间 | datetime | - |  |  |
| 9 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_Kds_ItemRelationAllocate.FId` ← `t_Kds_ItemRelaAllocateEntry.FId` （ItemRelationAllocate_REF_Entry）

### 161. `t_Kds_RptItemData` — t_Kds_RptItemData(项目数据主表)

- 字段 **27** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FItemDataID | 项目数据内码 | int | - | ✓ | 被引用→t_Kds_RptItemDataEntry.FItemDataID |
| 2 | FAcctSystemID | 核算体系内码 | int | - | ✓ |  |
| 3 | FOrgID | 核算组织内码 | int | - | ✓ |  |
| 4 | FPolicyId | 会计政策 | int | - | ✓ |  |
| 5 | FScopeTypeId | 合并方案 | int | - | ✓ |  |
| 6 | FScopeId | 合并范围 | int | - | ✓ |  |
| 7 | FProfitCenterId | 利润中心 | int | - | ✓ |  |
| 8 | FCycleID | 周期 | int | - | ✓ |  |
| 9 | FCurrencyID | 币别 | int | - | ✓ |  |
| 10 | FRptItemID | 报表项目ID | int | - | ✓ |  |
| 11 | FItemDataTypeID | 项目数据类型ID | int | - | ✓ |  |
| 12 | FCurrUnitID | 金额单位 | int | - | ✓ |  |
| 13 | FYear | 年度 | int | - | ✓ |  |
| 14 | FPeriod | 期间 | int | - | ✓ |  |
| 15 | FAmount | 数值 | decimal(23,10) | 23 | ✓ |  |
| 16 | FRptID | 报表内码 | varchar(36) | 36 | ✓ |  |
| 17 | FRptType | 报表类型 | int | - | ✓ |  |
| 18 | FRptTitle | 报表标题信息 | nvarchar(255) | 255 | ✓ |  |
| 19 | FSheetID | 表页ID | varchar(36) | 36 | ✓ |  |
| 20 | FSheetName | 表页名称 | nvarchar(80) | 80 | ✓ |  |
| 21 | FRow | 行 | int | - | ✓ |  |
| 22 | FColumn | 列 | int | - | ✓ |  |
| 23 | FShared | 是否共享 | char(1) | 1 | ✓ |  |
| 24 | FModifyDate | 最后更新时间 | datetime | - |  |  |
| 25 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 26 | FItemFormulaType | 项目公式类型 | char(1) | 1 | ✓ |  |
| 27 | FRptDimension | 项目维度Key | nvarchar(1000) | 1000 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_Kds_RptItemData.FItemDataID` ← `t_Kds_RptItemDataEntry.FItemDataID` （RptItemData_REF_Entry）

### 162. `t_Kds_RptUsedFunc` — t_Kds_RptUsedFunc(常用函数表)

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 内码 | int | - | ✓ | 被引用→t_Kds_RptUsedFunc_l.FId |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FFormula | 公式 | int | - |  |  |
| 4 | FCount | 使用次数 | int | - |  |  |
| 5 | FLastAccessDatetime | 最后使用次数 | datetime | - |  |  |
| 6 | FCreateOrgId | 创建组织内码 | int | - | ✓ |  |
| 7 | FUseOrgId | 使用组织内码 | int | - | ✓ |  |
| 8 | FCreatorId | 创建人内码 | int | - | ✓ |  |
| 9 | FCreateDate | 创建日期 | datetime | - |  |  |
| 10 | FModifierId | 修改人内码 | int | - | ✓ |  |
| 11 | FModifyDate | 修改日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_Kds_RptUsedFunc.FId` ← `t_Kds_RptUsedFunc_l.FId` （RptUsedFunc_REF_L）

### 163. `t_bf_processtype` — t_bf_processtype(业务流程流程分类) --- 作废

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 内码 | int | - | ✓ | 被引用→t_BF_ProcessType_L.? |
| 2 | FNumber | 编码 | nvarchar(100) | 100 |  |  |
| 3 | FGroupId | 分组内码 | varchar(36) | 36 |  |  |
| 4 | FParentId | 父内码 | int | - |  |  |
| 5 | FFullParentId | 所有父内码 | varchar(500) | 500 |  |  |
| 6 | FLeft | FLeft | int | - |  |  |
| 7 | FRight | FRight | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_bf_processtype.FId` ← `t_BF_ProcessType_L.?` （Reference_6）

### 164. `t_kds_RptItemRelation` — t_kds_RptItemRelation（报表项目间勾稽关系表）

- 字段 **20** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRelationID | 勾稽关系内码 | int | - | ✓ | 被引用→t_kds_RptItemRelation_l.FRelationId |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FLExpress | 左表达式 | ntext | - | ✓ |  |
| 4 | FRExpress | 右表达式 | ntext | - | ✓ |  |
| 5 | FRelationOperator | 等式关系符 | varchar(10) | 10 | ✓ |  |
| 6 | FErrorRange | 误差范围 | decimal(23,10) | 23 | ✓ |  |
| 7 | FPromptMsg | 提示信息 | nvarchar(255) | 255 | ✓ |  |
| 8 | FModifierId | 修改人 | int | - | ✓ |  |
| 9 | FModifyDate | 修改日期 | datetime | - |  |  |
| 10 | FAUDITORID | 审核人 | bigint | - | ✓ |  |
| 11 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 12 | FFORBIDDERID | 禁用人 | bigint | - | ✓ |  |
| 13 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 14 | FCreatorId | 创建人 | int | - | ✓ |  |
| 15 | FCreateDate | 创建日期 | datetime | - |  |  |
| 16 | FDocumentStatus | 数据状态 | char(1) | 1 | ✓ |  |
| 17 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 18 | FUseOrgId | 使用组织 | int | - | ✓ |  |
| 19 | FCreateOrgId | 创建组织 | int | - |  |  |
| 20 | FMASTERID | 组织隔离字段 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_kds_RptItemRelation.FRelationID` ← `t_kds_RptItemRelation_l.FRelationId` （RptItemRelation_REF_L）

### 165. `t_kds_rptVerifyFunc` — t_kds_rptVerifyFunc(表内公式审核)

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | frptid | 报表ID | varchar(36) | 36 | ✓ |  |
| 2 | fsheetid | 页签ID | varchar(36) | 36 | ✓ |  |
| 3 | FID | 内码 | int | - | ✓ | PK; 被引用→t_kds_rptVerifyFunc_l.FID |
| 4 | FCode | 编码 | varchar(80) | 80 |  |  |
| 5 | FName | 名称 | nvarchar(80) | 80 |  |  |
| 6 | FFormula | 公式 | varchar(255) | 255 |  |  |
| 7 | FGroupSetting | 是否集团设置 | char(1) | 1 |  |  |
| 8 | FCreateOrgId | 创建组织内码 | bigint | - |  |  |
| 9 | FUseOrgId | 使用组织内码 | bigint | - |  |  |
| 10 | FCreatorId | 创建人内码 | bigint | - |  |  |
| 11 | FCreateDate | 创建日期 | datetime | - |  |  |
| 12 | FModifierId | 修改人内码 | bigint | - |  |  |
| 13 | FModifyDate | 修改日期 | datetime | - |  |  |
| 14 | FMessage | 消息提示 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_kds_rptVerifyFunc.FID` ← `t_kds_rptVerifyFunc_l.FID` （RptVerifyFunc_REF_L）

### 166. `t_wf_ParticipantType` — t_wf_ParticipantType(参与人类型)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 内码 | varchar(36) | 36 | ✓ | 被引用→T_WF_PARTICIPANTTYPE_L.FID |
| 2 | FName | 名称 | nvarchar(20) | 20 |  |  |
| 3 | FGroup | 分组 | nvarchar(20) | 20 |  |  |
| 4 | FTreeNodeKey | 树节点标识 | varchar(20) | 20 |  |  |
| 5 | FHandlerClass | 参与人处理类 | varchar(100) | 100 |  |  |
| 6 | FOrder | 序号 | int | - |  |  |
| 7 | FWrapperClass | 参与人解析类 | varchar(150) | 150 |  |  |
| 8 | FSupportScene | 支持场景 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `t_wf_ParticipantType.FId` ← `T_WF_PARTICIPANTTYPE_L.FID` （Reference_76）

### 167. `T_META_NEEDTYPEBILL_L` — t_meta_needtypebill_l(需要单据类型的单据列表多于言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 4

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | varchar(36) | 36 | ✓ |  |
| 2 | FBILLFORMID | 单据内码 | varchar(36) | 36 | ✓ | FK→T_META_NEEDTYPEBILL.FBILLFORMID |
| 3 | FLOCALEID | 语言ID | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_NEEDTYPEBILL_L.FBILLFORMID` → `T_META_NEEDTYPEBILL.FBILLFORMID` （Reference_17）
  - `T_META_NEEDTYPEBILL_L.FBILLFORMID` → `T_META_NEEDTYPEBILL.FBILLFORMID` （Reference_18）
  - `T_META_NEEDTYPEBILL_L.FBILLFORMID` → `T_META_NEEDTYPEBILL.FBILLFORMID` （Reference_19）
  - `T_META_NEEDTYPEBILL_L.FBILLFORMID` → `T_META_NEEDTYPEBILL.FBILLFORMID` （Reference_20）

### 168. `T_WF_AddsignReceiver` — T_WF_AddsignReceiver(加签接收人)

- 字段 **11** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 4

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAddsignReceiverId | 加签接收人内码 | int | - | ✓ |  |
| 2 | FAssignId | 待办任务内码 | varchar(36) | 36 | ✓ | FK→T_WF_ASSIGN.FASSIGNID |
| 3 | FAddsignAssignId | 加签任务内码 | int | - | ✓ | FK→T_WF_AddsignAssign.FAddsignAssignId |
| 4 | FApprovalItemId | 加签待办任务处理明细内码 | varchar(36) | 36 |  | FK→T_WF_APPROVALITEM.FAPPROVALITEMID |
| 5 | FAssignReceiverPid | 加签待办人唯一标识 | varchar(36) | 36 | ✓ | FK→T_WF_RECEIVER.FID |
| 6 | FReceiverId | 加签待办人内码 | int | - | ✓ |  |
| 7 | FStatus | 处理状态 | smallint | - | ✓ |  |
| 8 | FActionResult | 处理结果 | nvarchar(50) | 50 |  |  |
| 9 | FActionApprovalType | 处理结果审批类型 | smallint | - | ✓ |  |
| 10 | FCreateTime | 创建时间 | datetime | - |  |  |
| 11 | FCompletedTime | 完成时间 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_AddsignReceiver.FAddsignAssignId` → `T_WF_AddsignAssign.FAddsignAssignId` （Reference_87）
  - `T_WF_AddsignReceiver.FAssignId` → `T_WF_ASSIGN.FASSIGNID` （Reference_88）
  - `T_WF_AddsignReceiver.FApprovalItemId` → `T_WF_APPROVALITEM.FAPPROVALITEMID` （Reference_90）
  - `T_WF_AddsignReceiver.FAssignReceiverPid` → `T_WF_RECEIVER.FID` （Reference_89）

### 169. `t_meta_basedatatype_l` — t_meta_basedatatype_l(基础资料类型多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 4

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | varchar(36) | 36 | ✓ |  |
| 2 | FBASEDATATYPEID | 基础资料类型内码 | varchar(36) | 36 | ✓ | FK→T_META_BASEDATATYPE.FBASEDATATYPEID |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_meta_basedatatype_l.FBASEDATATYPEID` → `T_META_BASEDATATYPE.FBASEDATATYPEID` （Reference_26）
  - `t_meta_basedatatype_l.FBASEDATATYPEID` → `T_META_BASEDATATYPE.FBASEDATATYPEID` （Reference_27）
  - `t_meta_basedatatype_l.FBASEDATATYPEID` → `T_META_BASEDATATYPE.FBASEDATATYPEID` （基础资料类型多语言2）
  - `t_meta_basedatatype_l.FBASEDATATYPEID` → `T_META_BASEDATATYPE.FBASEDATATYPEID` （基础资料类型多语言）

### 170. `T_BD_FLEXITEMGRPENTRY` — T_BD_FLEXITEMGRPENTRY(维度组从表)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 3

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主表内码 | int | - | ✓ | PK; FK→T_BD_FLEXITEMGROUP.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FFLEXITEMPROPERTYID | 维度id | int | - | ✓ |  |
| 4 | FACCTITEMISVALID | 是否启用 | char(1) | 1 | ✓ |  |
| 5 | FINPUTTYPE | 必录类型 | varchar(50) | 50 |  |  |
| 6 | FFILTER | 条件定义 | nvarchar(255) | 255 | ✓ |  |
| 7 | FDATAFIELDNAME | 数据字段 | nvarchar(50) | 50 | ✓ |  |
| 8 | FSEQ | 显示顺序 | int | - | ✓ |  |
| 9 | FMASTERID | 主Id | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BD_FLEXITEMGRPENTRY.?` → `T_BD_FLEXITEMGROUP.FID` （reference_54）
  - `T_BD_FLEXITEMGRPENTRY.?` → `T_BD_FLEXITEMGROUP.FID` （reference_59）
  - `T_BD_FLEXITEMGRPENTRY.FID` → `T_BD_FLEXITEMGROUP.FID` （主从关系一对多）

### 171. `T_SEC_FUNCPERMISSION` — T_SEC_FUNCPERMISSION(功能权限授权)

- 字段 **10** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 3

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FITEMID | 内码 | varchar(36) | 36 | ✓ | FK→T_SEC_PERMISSIONITEM.FITEMID |
| 2 | fforbidstatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 3 | fnumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | fdescription | 描述 | nvarchar(200) | 200 | ✓ |  |
| 5 | FROLEID | 角色内码 | int | - | ✓ | FK→T_SEC_ROLE.FROLEID |
| 6 | fobjecttypeid | 业务对象内码 | varchar(36) | 36 | ✓ |  |
| 7 | FCREATORID | 创建人 | int | - |  |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 9 | FMODIFIERID | 最后修改人 | int | - |  |  |
| 10 | FMODIFYDATE | 最后修改日期 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SEC_FUNCPERMISSION.FITEMID` → `T_SEC_PERMISSIONITEM.FITEMID` （引用权限项）
  - `T_SEC_FUNCPERMISSION.?` → `T_SEC_PERMISSIONOBJECT.fitemid` （引用功能权限）
  - `T_SEC_FUNCPERMISSION.FROLEID` → `T_SEC_ROLE.FROLEID` （角色授予功能权限）

### 172. `T_BAS_FLEXCOMBINATIONDETAIL` — T_BAS_FLEXCOMBINATIONDETAIL(弹性域组合明细)

- 字段 **9** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 2 | FID | FID | int | - | ✓ | PK; FK→T_BAS_FLEXCOMBINATION.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FVALUESETID | 值集 | int | - | ✓ | FK→T_BAS_FLEXVALUESET.FID |
| 5 | FISMUSTINPUT | 是否必录 | char(1) | 1 | ✓ |  |
| 6 | FDEFAULT | 默认值 | nvarchar(100) | 100 |  |  |
| 7 | FHIDE | 隐藏 | char(1) | 1 |  |  |
| 8 | FINDEX | 显示顺序号 | int | - |  |  |
| 9 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_FLEXCOMBINATIONDETAIL.FID` → `T_BAS_FLEXCOMBINATION.FID` （Reference_133）
  - `T_BAS_FLEXCOMBINATIONDETAIL.FVALUESETID` → `T_BAS_FLEXVALUESET.FID` （Reference_134）

### 173. `T_BAS_PERFORMANCEDETAIL` — T_BAS_PERFORMANCEDETAIL(性能检测方案明细)

- 字段 **3** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 主键 | int | - | ✓ |  |
| 2 | FPROGRAMID | 方案ID | int | - | ✓ | FK→T_BAS_PERFORMANCEPROGRAM.FID |
| 3 | FDETECTIONID | 检测项目ID | int | - | ✓ | FK→T_BAS_DETECTIONITM.FID |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_PERFORMANCEDETAIL.FPROGRAMID` → `T_BAS_PERFORMANCEPROGRAM.FID` （Reference_PProgramDetial）
  - `T_BAS_PERFORMANCEDETAIL.FDETECTIONID` → `T_BAS_DETECTIONITM.FID` （Reference_Program_DetectionItem）

### 174. `T_BAS_WXOFFICIALCORP` — T_BAS_WXOFFICIALCORP(微信企业号管理组)

- 字段 **5** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→T_BAS_WXOFFICIALACC.FID; FK→T_BAS_WXOFFICIALAGENT.FENTRYID |
| 2 | FDETAILID | 子分录内码 | int | - | ✓ |  |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FCORPNAME | 管理组名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FCORPSECRET | 管理组密钥 | nvarchar(100) | 100 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_WXOFFICIALCORP.FENTRYID` → `T_BAS_WXOFFICIALACC.FID` （微信企业号与管理组关联关系）
  - `T_BAS_WXOFFICIALCORP.FENTRYID` → `T_BAS_WXOFFICIALAGENT.FENTRYID` （FK_WXAGENT_JOIN_WXCROP）

### 175. `T_BD_FLEXITEMGROUP_L` — T_BD_FLEXITEMGROUP_L(维度组多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言表内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FNAME | 名称 | nvarchar(2000) | 2000 | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(500) | 500 | ✓ |  |
| 5 | FLOCALEID | 语言内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BD_FLEXITEMGROUP_L.?` → `T_BD_FLEXITEMGROUP.FID` （reference_55）
  - `T_BD_FLEXITEMGROUP_L.?` → `T_BD_FLEXITEMGROUP.FID` （reference_60）

### 176. `T_MDL_DOMAINMODELELPROPMAP` — t_mdl_domainmodelelpropmap(领域模型-元素-属性关系映射)

- 字段 **5** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 检索外键 | int | - | ✓ | PK; FK→T_MDL_DOMAINMODELELEMENTMAP.FENTRYID |
| 2 | FDETAILID | 主键 | int | - | ✓ |  |
| 3 | FELEMENTPROPERTYID | 属性编码 | int | - | ✓ | FK→T_MDL_ELEMENTPROPERTY.FID |
| 4 | FDEFAULTVALUE | 属性默认值 | nvarchar(50) | 50 |  |  |
| 5 | FSEQ | 显示顺序 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MDL_DOMAINMODELELPROPMAP.FENTRYID` → `T_MDL_DOMAINMODELELEMENTMAP.FENTRYID` （元素关联属性）
  - `T_MDL_DOMAINMODELELPROPMAP.FELEMENTPROPERTYID` → `T_MDL_ELEMENTPROPERTY.FID` （引用属性）

### 177. `T_META_MENUFUNC` — t_meta_menufunc(菜单功能关系)

- 字段 **3** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 数据编码 | varchar(36) | 36 | ✓ | PK |
| 2 | FMENUID | 明细菜单编码 | varchar(36) | 36 |  | FK→T_META_CONSOLEDETAIL.FDETAILFUNCID |
| 3 | FFUNCID | 功能参数编码 | varchar(36) | 36 |  | FK→T_META_FUNCDETAIL.FID |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_MENUFUNC.FFUNCID` → `T_META_FUNCDETAIL.FID` （功能参数被菜单调用）
  - `T_META_MENUFUNC.FMENUID` → `T_META_CONSOLEDETAIL.FDETAILFUNCID` （菜单的调用功能参数）

### 178. `T_MOB_MSGINFO` — T_MOB_MSGINFO(消息推送消息内容)

- 字段 **10** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FAPP | App内码 | int | - |  | FK→T_MOB_MSGREGISTER.FID |
| 3 | FENTERPRISE | 企业内码 | varchar(36) | 36 |  | FK→T_MOB_MSGAPP.FID |
| 4 | FTITLE | 推送标题 | nvarchar(50) | 50 |  |  |
| 5 | FDESCRIPTION | 消息摘要 | nvarchar(50) | 50 |  |  |
| 6 | FNOTIFYEFFECTTYPE | 点击后续动作 | varchar(20) | 20 |  |  |
| 7 | FAPITYPE | 推送对象类型 | varchar(20) | 20 |  |  |
| 8 | FREGIDS | 推送对象 | nvarchar(255) | 255 |  |  |
| 9 | FPAYLOAD | 传输数据 | nvarchar(255) | 255 |  |  |
| 10 | FNOTIFYTYPE | 推送通知类型 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MOB_MSGINFO.FAPP` → `T_MOB_MSGREGISTER.FID` （Reference_35）
  - `T_MOB_MSGINFO.FENTERPRISE` → `T_MOB_MSGAPP.FID` （Reference_36）

### 179. `T_ORG_ACCTSYSDETAIL` — T_ORG_ACCTSYSDETAIL(会计核算体系之下级组织)

- 字段 **4** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 下级组织内码 | int | - | ✓ |  |
| 2 | FENTRYID | 会计主体分录内码 | int | - | ✓ | PK; FK→T_ORG_ACCTSYSENTRY.FENTRYID |
| 3 | FSUBORGID | 组织 | int | - | ✓ | FK→t_org_organizations.FORGID |
| 4 | FINVESTRATE | 投资比例 | decimal(19,6) | 19 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ORG_ACCTSYSDETAIL.FENTRYID` → `T_ORG_ACCTSYSENTRY.FENTRYID` （会计核算体系下级组织属于会计主体）
  - `T_ORG_ACCTSYSDETAIL.FSUBORGID` → `t_org_organizations.FORGID` （会计核算体系引用组织）

### 180. `T_SEC_TIMELIMITRULEAPPLY` — T_SEC_TIMELIMITRULEAPPLY(用户时效规则应用)

- 字段 **3** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRULEID | 规则内码 | int | - | ✓ | FK→T_SEC_TIMELIMITRULE.FRULEID |
| 2 | FUSERID | 用户内码 | int | - | ✓ | FK→T_SEC_USER.FUSERID |
| 3 | FENTITYID | 分录内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SEC_TIMELIMITRULEAPPLY.FRULEID` → `T_SEC_TIMELIMITRULE.FRULEID` （时效规则应用）
  - `T_SEC_TIMELIMITRULEAPPLY.FUSERID` → `T_SEC_USER.FUSERID` （用户时效应用）

### 181. `T_SEC_USERROLEMAP` — T_SEC_USERROLEMAP(用户角色关系)

- 字段 **3** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTITYID | 用户组织分录内码 | int | - | ✓ | FK→T_SEC_USERORG.FENTITYID |
| 2 | FDETAILID | 分录内码 | int | - | ✓ |  |
| 3 | FROLEID | 角色内码 | int | - | ✓ | FK→T_SEC_ROLE.FROLEID |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SEC_USERROLEMAP.FENTITYID` → `T_SEC_USERORG.FENTITYID` （角色隶属于用户-组织）
  - `T_SEC_USERROLEMAP.FROLEID` → `T_SEC_ROLE.FROLEID` （角色包含用户）

### 182. `T_ASC_ActInst` — T_ASC_ActInst（影像节点实例）

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FASCActInstId | 内码 | int | - | ✓ |  |
| 2 | FASCProcInstId | 影像流程实例 | int | - | ✓ | FK→T_ASC_ProcInst.FASCProcInstId |
| 3 | FStatus | 状态 | smallint | - | ✓ |  |
| 4 | FWakeupState | 唤醒所需影像状态 | smallint | - | ✓ |  |
| 5 | FActInstId | 工作流节点实例 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ASC_ActInst.FASCProcInstId` → `T_ASC_ProcInst.FASCProcInstId` （Reference_108）

### 183. `T_ASC_AssignFreeze` — T_ASC_AssignFreeze(共享任务冻结记录)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FASCFreezeId | 内码 | int | - | ✓ |  |
| 2 | FASCAssignId | 共享任务内码 | int | - | ✓ | FK→T_ASC_Assign.FASCAssignId |
| 3 | FOperatorId | 操作者用户内码 | int | - | ✓ |  |
| 4 | FReason | 冻结原因 | smallint | - | ✓ |  |
| 5 | FStartTime | 冻结开始时间 | datetime | - |  |  |
| 6 | FEndTime | 冻结结束时间 | datetime | - |  |  |
| 7 | FDuration | 冻结时长(小时) | decimal(10,2) | 10 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ASC_AssignFreeze.FASCAssignId` → `T_ASC_Assign.FASCAssignId` （Reference_38）

### 184. `T_ASC_AssignFreezeHis` — T_ASC_AssignFreezeHis(共享任务冻结记录_历史)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FASCFreezeId | 内码 | int | - | ✓ |  |
| 2 | FASCAssignId | 共享任务内码 | int | - | ✓ | FK→T_ASC_AssignHis.FASCAssignId |
| 3 | FOperatorId | 操作者用户内码 | int | - | ✓ |  |
| 4 | FReason | 冻结原因 | smallint | - | ✓ |  |
| 5 | FStartTime | 冻结开始时间 | datetime | - |  |  |
| 6 | FEndTime | 冻结结束时间 | datetime | - |  |  |
| 7 | FDuration | 冻结时长(小时) | decimal(10,2) | 10 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ASC_AssignFreezeHis.FASCAssignId` → `T_ASC_AssignHis.FASCAssignId` （Reference_103）

### 185. `T_ASC_BusEntrustEntry` — T_ASC_BusEntrustEntry（委托组织）

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 主键 | int | - | ✓ |  |
| 2 | FId | 外键 | int | - | ✓ | FK→T_ASC_BusEntrust.FID |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FEntrustOrgId | 委托组织 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ASC_BusEntrustEntry.FId` → `T_ASC_BusEntrust.FID` （Reference_105）

### 186. `T_ASC_BusEntrust_L` — T_ASC_BusEntrust_L(业务委托多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 外键 | int | - | ✓ | PK; FK→T_ASC_BusEntrust.FID |
| 3 | FLocaleId | 语言 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDescription | 描述 | nvarchar(500) | 500 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ASC_BusEntrust_L.FID` → `T_ASC_BusEntrust.FID` （Reference_104）

### 187. `T_ASC_DistPolicyObjs` — T_ASC_DistPolicyObjs(共享任务分配策略_单据范围)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 内码 | int | - | ✓ |  |
| 2 | FId | 分配策略内码 | int | - | ✓ | FK→T_ASC_DistPolicy.FId |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FObjectTypeId | 单据 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ASC_DistPolicyObjs.FId` → `T_ASC_DistPolicy.FId` （Reference_93）

### 188. `T_ASC_DistPolicy_L` — T_ASC_DistPolicy_L(共享任务分配策略_多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FId | 分配策略内码 | int | - | ✓ | FK→T_ASC_DistPolicy.FId |
| 3 | FLocaleId | 语言 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDescription | 描述 | nvarchar(100) | 100 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ASC_DistPolicy_L.FId` → `T_ASC_DistPolicy.FId` （Reference_92）

### 189. `T_ASC_DistRuleCondition_L` — T_ASC_DistRuleCondition_L (分配规则条件_多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FEntryId | 外键 | int | - | ✓ | FK→T_ASC_DistRuleCondition.FEntryId |
| 3 | FLocaleId | 语言 | int | - | ✓ |  |
| 4 | FConditionDesc | 条件描述 | nvarchar(500) | 500 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ASC_DistRuleCondition_L.FEntryId` → `T_ASC_DistRuleCondition.FEntryId` （Reference_107）

### 190. `T_ASC_DistRuleUser` — T_ASC_DistRuleUser(共享任务分配规则_用户)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailId | 内码 | int | - | ✓ |  |
| 2 | FEntryId | 分配规则条件内码 | int | - | ✓ | FK→T_ASC_DistRuleCondition.FEntryId |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FUserId | 用户 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ASC_DistRuleUser.FEntryId` → `T_ASC_DistRuleCondition.FEntryId` （Reference_99）

### 191. `T_ASC_DistRule_L` — T_ASC_DistRule_L(共享任务分配规则_多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FId | 分配规则内码 | int | - | ✓ | FK→T_ASC_DistRule.FId |
| 3 | FLocaleId | 语言 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDescription | 描述 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ASC_DistRule_L.FId` → `T_ASC_DistRule.FId` （Reference_94）

### 192. `T_ASC_Receiver` — T_ASC_Receiver(共享任务接收人)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FASCReceiverId | 内码 | int | - | ✓ |  |
| 2 | FASCAssignId | 共享任务内码 | int | - | ✓ | FK→T_ASC_Assign.FASCAssignId |
| 3 | FId | 接收人表内码 | varchar(36) | 36 | ✓ |  |
| 4 | FReceiverId | 接收人用户内码 | int | - | ✓ |  |
| 5 | FStatus | 状态 | smallint | - | ✓ |  |
| 6 | FDistTime | 分配时间 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ASC_Receiver.FASCAssignId` → `T_ASC_Assign.FASCAssignId` （Reference_1）

### 193. `T_ASC_ReceiverHis` — T_ASC_ReceiverHis(共享任务接收人_历史)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FASCReceiverId | 内码 | int | - | ✓ |  |
| 2 | FASCAssignId | 共享任务内码 | int | - | ✓ | FK→T_ASC_AssignHis.FASCAssignId |
| 3 | FId | 接收人表内码 | varchar(36) | 36 | ✓ |  |
| 4 | FReceiverId | 接收人用户内码 | int | - | ✓ |  |
| 5 | FStatus | 状态 | smallint | - | ✓ |  |
| 6 | FDistTime | 分配时间 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ASC_ReceiverHis.FASCAssignId` → `T_ASC_AssignHis.FASCAssignId` （Reference_100）

### 194. `T_ASC_SCANPOINTORG` — T_ASC_SCANPOINTORG(扫描点机构)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGENTRYID | 主键 | int | - | ✓ |  |
| 2 | FID | 扫描点内码 | int | - | ✓ | PK; FK→T_ASC_ScanPoint.FID |
| 3 | FORGID | 分管机构内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ASC_SCANPOINTORG.FID` → `T_ASC_ScanPoint.FID` （Reference_112）

### 195. `T_ASC_ScanPoint_L` — T_ASC_ScanPoint_L(扫描点多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 外键 | int | - | ✓ | PK; FK→T_ASC_ScanPoint.FID |
| 3 | FLocaleId | 语言 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDescription | 描述 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ASC_ScanPoint_L.FID` → `T_ASC_ScanPoint.FID` （Reference_104）

### 196. `T_BAS_ATTACHMENT_L` — T_BAS_ATTACHMENT_L(附件多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | int | - |  | PK; FK→T_BAS_ATTACHMENT.FID |
| 3 | FLocaleID | FLocaleID | int | - |  |  |
| 4 | FATTACHMENTDES | FATTACHMENTDES | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_ATTACHMENT_L.FID` → `T_BAS_ATTACHMENT.FID` （Reference_52）

### 197. `T_BAS_BILLCODERULEENTRY` — T_BAS_BILLCODERULEENTRY(编码规则分录)

- 字段 **18** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FRULEID | 规则内码 | varchar(36) | 36 | ✓ | FK→T_BAS_BILLCODERULE.FRULEID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FPROJECTTYPE | 元素类型 | int | - | ✓ |  |
| 5 | FPROJECTID | 元素来源 | varchar(30) | 30 |  |  |
| 6 | FLENGTH | 长度 | smallint | - | ✓ |  |
| 7 | FCUTSTYLE | 右侧截断 | char(1) | 1 | ✓ |  |
| 8 | FSEPERATOR | 分隔符 | nvarchar(1) | 1 |  |  |
| 9 | FFORMAT | 格式 | varchar(20) | 20 |  |  |
| 10 | FADDCHAR | 补位符 | nvarchar(1) | 1 |  |  |
| 11 | FADDSTYLE | 右侧补位 | char(1) | 1 | ✓ |  |
| 12 | FRECHAR | 替代符 | nvarchar(1) | 1 |  |  |
| 13 | FPROJECTPROPERTY | 来源属性 | smallint | - | ✓ |  |
| 14 | FPROJECTVALUE | 设置值 | nvarchar(200) | 200 |  |  |
| 15 | FSEED | 起始值 | decimal(23,10) | 23 |  |  |
| 16 | FINCREMENT | 步长 | decimal(23,10) | 23 |  |  |
| 17 | FCODEONLYBY | 编码依据 | char(1) | 1 |  |  |
| 18 | FCODEELEMENT | 编码元素 | char(1) | 1 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_BILLCODERULEENTRY.FRULEID` → `T_BAS_BILLCODERULE.FRULEID` （reference_4）

### 198. `T_BAS_BILLCODERULE_L` — T_BAS_BILLCODERULE_L(编码规则多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FRULEID | 规则内码 | varchar(36) | 36 | ✓ | FK→T_BAS_BILLCODERULE.FRULEID |
| 3 | FLOCALEID | 语言类型 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_BILLCODERULE_L.FRULEID` → `T_BAS_BILLCODERULE.FRULEID` （reference_3）

### 199. `T_BAS_BILLCODES` — T_BAS_BILLCODES(编码规则最大编码表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCODEID | 内码 | int | - | ✓ |  |
| 2 | FRULEID | 规则内码 | varchar(36) | 36 | ✓ | FK→T_BAS_BILLCODERULE.FRULEID |
| 3 | FBYVALUE | 流水依据值 | nvarchar(255) | 255 | ✓ |  |
| 4 | FNUMMAX | 最大流水号 | decimal(23,10) | 23 | ✓ |  |
| 5 | FBILLNOTEMPLATE | 补号模板 | varchar(600) | 600 |  |  |
| 6 | FCODEBYDATA | 编码依据数据 | varchar(3000) | 3000 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_BILLCODES.FRULEID` → `T_BAS_BILLCODERULE.FRULEID` （Reference_8）

### 200. `T_BAS_BILLGLOBALPARAMFIELD` — T_BAS_BILLGLOBALPARAMFIELD(单据参数字段参数)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK; FK→T_BAS_BILLGLOBALPARAMETER.FID |
| 2 | FENTRYID | 分录内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FFIELDKEY | 字段标识 | varchar(30) | 30 | ✓ |  |
| 4 | FNOTVISIBLEINBILLTYPE | 单据类型布局不可见 | char(1) | 1 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_BILLGLOBALPARAMFIELD.FID` → `T_BAS_BILLGLOBALPARAMETER.FID` （Reference_39）

### 201. `T_BAS_BILLGLOBALPARAMSEARCH` — T_BAS_BILLGLOBALPARAMSEARCH(单据参数模糊查询)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK; FK→T_BAS_BILLGLOBALPARAMETER.FID |
| 2 | FENTRYID | 分录内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FFIELDKEY | 字段标识 | varchar(30) | 30 | ✓ |  |
| 4 | FVISIBLEINSEARCH | 下拉列表显示 | char(1) | 1 |  |  |
| 5 | FISTAKEPARTSEARCH | 支持查询 | char(1) | 1 |  |  |
| 6 | FSEQ | 序号 | int | - | ✓ |  |
| 7 | FCOLLENGTH | 下拉列表列宽 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_BILLGLOBALPARAMSEARCH.FID` → `T_BAS_BILLGLOBALPARAMETER.FID` （Reference_40）

### 202. `T_BAS_BILLTYPEFLDCTL_L` — T_BAS_BILLTYPEFLDCTL_L(单据类型字段控制多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FENTRYID | 分录内码 | varchar(36) | 36 | ✓ | PK; FK→T_BAS_BILLTYPEFLDCTL.FENTRYID |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FFIELDNAME | 字段名 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_BILLTYPEFLDCTL_L.FENTRYID` → `T_BAS_BILLTYPEFLDCTL.FENTRYID` （Reference_10）

### 203. `T_BAS_BILLTYPE_L` — T_BAS_BILLTYPE_L(单据类型多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FBILLTYPEID | 单据类型内码 | varchar(36) | 36 | ✓ | FK→T_BAS_BILLTYPE.FBILLTYPEID |
| 3 | FLOCALEID | 语言类型内码 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_BILLTYPE_L.FBILLTYPEID` → `T_BAS_BILLTYPE.FBILLTYPEID` （reference_71）

### 204. `T_BAS_CLOUDAPPITEM_L` — T_BAS_CLOUDAPPITEM_L

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识 | int | - | ✓ |  |
| 2 | FID | 内联内码 | int | - | ✓ | PK; FK→T_BAS_CLOUDAPPITEM.FNUMBER |
| 3 | FLOCALEID | 语言代码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_CLOUDAPPITEM_L.FID` → `T_BAS_CLOUDAPPITEM.FNUMBER` （Reference_31）

### 205. `T_BAS_DATABASEDISKUSING` — T_BAS_DATABASEDISKUSING(数据库实例磁盘使用情况)

- 字段 **13** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FDETECTIONTASKID | 检测任务ID | int | - | ✓ | FK→T_BAS_DETECTIONTASK.FID |
| 3 | FCREATEDATE | 检测日期 | datetime | - | ✓ |  |
| 4 | FDATABASESERVER | 数据库服务器 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDATABASENAME | 数据库名称 | nvarchar(50) | 50 | ✓ |  |
| 6 | FDATAFILESIZE | 数据文件大小 | bigint | - | ✓ |  |
| 7 | FDATAFILEDDRIVE | 数据文件驱动 | nvarchar(50) | 50 | ✓ |  |
| 8 | FDATAFIELMAXSIZE | 数据文件最大值 | bigint | - | ✓ |  |
| 9 | FLOGFILESIZE | 日志文件大小 | bigint | - | ✓ |  |
| 10 | FLOGFILEDDRIVE | 日志文件驱动 | nvarchar(50) | 50 | ✓ |  |
| 11 | FLOGFILEMAXSIZE | 日志文件最大值 | bigint | - | ✓ |  |
| 12 | FDATADRIVEFREE | 数据文件驱动可用空间 | bigint | - | ✓ |  |
| 13 | FLOGDRIVEFREE | 日志文件驱动可用空间 | bigint | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_DATABASEDISKUSING.FDETECTIONTASKID` → `T_BAS_DETECTIONTASK.FID` （Reference_DTask_DataBaseDiskUsing）

### 206. `T_BAS_DATASQLCONFIGENTRY` — T_BAS_DATASQLCONFIGENTRY(初始化数据配置分录)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标识 | int | - | ✓ | PK; FK→T_BAS_DATASQLCONFIG.FID |
| 2 | FEntryID | 单据体内码 | int | - | ✓ |  |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FTableName | 表名 | varchar(30) | 30 |  |  |
| 5 | FDescription | 描述 | varchar(100) | 100 |  |  |
| 6 | FCondition | 条件 | varchar(3000) | 3000 |  |  |
| 7 | FOrder | 排序 | varchar(100) | 100 |  |  |
| 8 | FHasMulLang | 是否有多语言 | char(1) | 1 |  |  |
| 9 | FFieldList | 选择的字段 | varchar(3000) | 3000 |  |  |
| 10 | FNoOutFields | 排除的字段 | varchar(2000) | 2000 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_DATASQLCONFIGENTRY.FID` → `T_BAS_DATASQLCONFIG.FID` （Reference_13）

### 207. `T_BAS_DETECTIONITM_L` — T_BAS_DETECTIONITM_L(检测项目多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 检测项目ID | int | - | ✓ | PK; FK→T_BAS_DETECTIONITM.FID |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FNAME | 检测项目名称 | nvarchar(50) | 50 |  |  |
| 5 | FDESCRIPTION | 项目描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_DETECTIONITM_L.FID` → `T_BAS_DETECTIONITM.FID` （Reference_DetectionItem）

### 208. `T_BAS_FLEXVALUESENTRY_L` — T_BAS_FLEXVALUESENTRY_L（值集资料值列表多语言）

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fpkid | 主键ID | int | - | ✓ |  |
| 2 | fentryid | 分录主键ID | int | - | ✓ | FK→T_BAS_FLEXVALUESENTRY.fentryid |
| 3 | flocaleid | 多语言ID | int | - | ✓ |  |
| 4 | fname | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | fdescription | 描述 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_FLEXVALUESENTRY_L.fentryid` → `T_BAS_FLEXVALUESENTRY.fentryid` （FK_bd_flexvaluesentry_l）

### 209. `T_BAS_FLEXVALUESETENTRY` — T_BAS_FLEXVALUESETENTRY(值集分录)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; FK→T_BAS_FLEXVALUESET.FID |
| 2 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 3 | FSEQ | 顺序号 | int | - | ✓ |  |
| 4 | FNUMBER | 编码 | nvarchar(50) | 50 | ✓ |  |
| 5 | FFORBIDSTATUS | 禁用 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_FLEXVALUESETENTRY.FID` → `T_BAS_FLEXVALUESET.FID` （Reference_119）

### 210. `T_BAS_FLEXVALUES_L` — T_BAS_FLEXVALUES_L（值集资料多语言）

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fpkid | 主键 | int | - | ✓ |  |
| 2 | fid | 主表ID | int | - | ✓ | FK→T_BAS_FLEXVALUES.fid |
| 3 | flocaleid | 多语言ID | int | - | ✓ |  |
| 4 | fname | 名称 | nvarchar(40) | 40 | ✓ |  |
| 5 | fdescription | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_FLEXVALUES_L.fid` → `T_BAS_FLEXVALUES.fid` （FK_BD_FLEXVALUES_L）

### 211. `T_BAS_FUNCTIONGROUP_L` — T_BAS_FUNCTIONGROUP_L(常用功能分组多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识(FPKID) | int | - | ✓ |  |
| 2 | FID | 关联内码(FID) | int | - | ✓ | PK; FK→T_BAS_FUNCTIONGROUP.FID |
| 3 | FLOCALEID | 语言代码(FLOCALEID) | int | - | ✓ |  |
| 4 | FNAME | 名称(FNAME) | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_FUNCTIONGROUP_L.FID` → `T_BAS_FUNCTIONGROUP.FID` （Reference_42）

### 212. `T_BAS_FUNCTION_L` — T_BAS_FUNCTION_L(常用功能多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识(FPKID) | int | - | ✓ |  |
| 2 | FID | 关联内码(FID) | int | - | ✓ | PK; FK→T_BAS_FUNCTION.FID |
| 3 | FLOCALEID | 语言代码(FLOCALEID) | int | - | ✓ |  |
| 4 | FNAME | 名称(FNAME) | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_FUNCTION_L.FID` → `T_BAS_FUNCTION.FID` （Reference_54）

### 213. `T_BAS_INFORECEIVER` — T_BAS_INFORECEIVER(资讯接收范围定义中，非全用户接收情况下，接收用户群)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailId | 主键 | bigint | - | ✓ |  |
| 2 | FID | 外键 | int | - | ✓ | PK; FK→T_BAS_INFORECIPIENT.FID |
| 3 | FKDPassportId | 云通行证Id | varchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_INFORECEIVER.FID` → `T_BAS_INFORECIPIENT.FID` （主从关系一对多(接收范围)）

### 214. `T_BAS_INFOREJECTER` — T_BAS_INFOREJECTER(资讯接收范围定义中，非全用户接收情况下，拒收用户群)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailId | 主键 | bigint | - | ✓ |  |
| 2 | FID | 外键 | int | - | ✓ | PK; FK→T_BAS_INFORECIPIENT.FID |
| 3 | FKDPassportId | 云通行证Id | varchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_INFOREJECTER.FID` → `T_BAS_INFORECIPIENT.FID` （主从关系一对多(据收范围)）

### 215. `T_BAS_ITEM_L` — T_BAS_ITEM_L(多类别基础资料多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 fpkid | int | - | ✓ |  |
| 2 | FITEMID | 核算项目内码 fitemid | int | - | ✓ | FK→T_BAS_ITEM.FITEMID |
| 3 | FLOCALEID | 语言 flocaleid | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_ITEM_L.FITEMID` → `T_BAS_ITEM.FITEMID` （核算项目多语言）

### 216. `T_BAS_MAILSENDACCOUNT` — T_BAS_MAILSENDACCOUNT(邮件发送虚拟帐户)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FUserId | 用户ID | bigint | - | ✓ |  |
| 3 | FWFSendAccount | 工作流发送虚拟帐户 | int | - | ✓ | FK→T_BAS_MAILVIRTUALACCOUNT.FID |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_MAILSENDACCOUNT.FWFSendAccount` → `T_BAS_MAILVIRTUALACCOUNT.FID` （Reference_81）

### 217. `T_BAS_MAILSERVER_L` — T_BAS_MAILSERVER_L(邮件服务器多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | INT | - | ✓ | PK; FK→T_BAS_MAILSERVER.FID |
| 3 | FLOCALEID | 多语言内码 | int | - | ✓ |  |
| 4 | FName | 服务器名 | nvarchar(50) | 50 |  |  |
| 5 | FComment | 备注 | nvarchar(200) | 200 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_MAILSERVER_L.FID` → `T_BAS_MAILSERVER.FID` （Reference_82）

### 218. `T_BAS_MOBILECONFIGENTRY_L` — T_BAS_MOBILECONFIGENTRY_L(移动平台单据启用设置明细表体多语言)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键标识 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - |  | PK; FK→T_BAS_MOBILECONFIGENTRY.FENTRYID |
| 3 | FLOCALEID | 语言标识内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_MOBILECONFIGENTRY_L.FENTRYID` → `T_BAS_MOBILECONFIGENTRY.FENTRYID` （Reference_9）

### 219. `T_BAS_MOBILECONFIGEXTOP_L` — T_BAS_MOBILECONFIGEXTOP_L(移动平台单据启用设置扩展操作多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键标识 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→T_BAS_MOBILECONFIGEXTOP.FENTRYID |
| 3 | FLOCALEID | 语言标识内码 | int | - | ✓ |  |
| 4 | FEXTOPNAME | 操作名称 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_MOBILECONFIGEXTOP_L.FENTRYID` → `T_BAS_MOBILECONFIGEXTOP.FENTRYID` （Reference_114）

### 220. `T_BAS_MOBILECONFIGMULTDETAIL` — T_BAS_MOBILECONFIGMULTDETAIL(移动平台单据启用设置多单据体明细)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 子分录内码 | int | - | ✓ |  |
| 2 | FENTRYID | 明细内码 | int | - | ✓ | PK; FK→T_BAS_MOBILECONFIGMULTENTRY.FENTRYID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMULTENTRYFIELDKEY | 字段标识 | nvarchar(80) | 80 | ✓ |  |
| 5 | FMULTENTRYFIELDTYPE | 字段类型 | int | - | ✓ |  |
| 6 | FMULTENTRYTOTALSET | 汇总设置 | varchar(30) | 30 | ✓ |  |
| 7 | FMULTENTRYCOLWIDTHPER | 列宽占比（%） | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_MOBILECONFIGMULTDETAIL.FENTRYID` → `T_BAS_MOBILECONFIGMULTENTRY.FENTRYID` （Reference_122）

### 221. `T_BAS_MOBILECONSOLE_L` — t_bas_mobileconsole_l(移动功能菜单多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 菜单内码 | varchar(36) | 36 | ✓ | PK; FK→T_BAS_MOBILECONSOLE.FID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_MOBILECONSOLE_L.FID` → `T_BAS_MOBILECONSOLE.FID` （明细菜单多语言）

### 222. `T_BAS_MOBILEFORMCONFIG_L` — T_BAS_MOBILEFORMCONFIG_L(移动平台单据启用设置多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键标识 | int | - | ✓ |  |
| 2 | FID | 启用设置内码 | int | - | ✓ | PK; FK→T_BAS_MOBILEFORMCONFIG.FID |
| 3 | FLOCALEID | 语言标识内码 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_MOBILEFORMCONFIG_L.FID` → `T_BAS_MOBILEFORMCONFIG.FID` （Reference_2）

### 223. `T_BAS_NETWORKCTRLOBJECT_L` — T_BAS_NETWORKCTRLOBJECT_L(网络控制对象多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | nvarchar(36) | 36 | ✓ |  |
| 2 | FID | 内码 | nvarchar(36) | 36 | ✓ | PK; FK→T_BAS_NETWORKCTRLOBJECT.FID |
| 3 | FLocaleID | 语言代码 | int | - | ✓ |  |
| 4 | FName | 网控名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDescription | 网控描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_NETWORKCTRLOBJECT_L.FID` → `T_BAS_NETWORKCTRLOBJECT.FID` （网控对象）

### 224. `T_BAS_NETWORKCTRLTYPE_L` — T_BAS_NETWORKCTRLTYPE_L(网控类型多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识 | int | - | ✓ |  |
| 2 | FID | 关联内码 | int | - | ✓ | PK; FK→T_BAS_NETWORKCTRLTYPE.FID |
| 3 | FLocaleID | 语言代码 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_NETWORKCTRLTYPE_L.FID` → `T_BAS_NETWORKCTRLTYPE.FID` （网控类型）

### 225. `T_BAS_SCHEDULEINFO` — t_BAS_scheduleinfo(执行计划)

- 字段 **18** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSCHEDULEID | 执行计划内码 | varchar(36) | 36 | ✓ |  |
| 2 | FSCHEDULETYPEID | 执行计划类型内码 | varchar(36) | 36 | ✓ | FK→T_BAS_SCHEDULETYPE.FSCHEDULETYPEID |
| 3 | FEXECUTEINTERVAL | 执行时间间隔 | int | - | ✓ |  |
| 4 | FEXECUTEINTERVALUNIT | 执行时间间隔单位 | char(1) | 1 | ✓ |  |
| 5 | FEXECUTETIME | 执行时间 | datetime | - |  |  |
| 6 | FBEGINTIME | 开始时间 | datetime | - |  |  |
| 7 | FENDTIME | 结束时间 | datetime | - |  |  |
| 8 | FISASYNCJOB | 是否异步执行 | char(1) | 1 | ✓ |  |
| 9 | FSTATUS | 任务状态 | char(1) | 1 | ✓ |  |
| 10 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 11 | FCREATEUSERID | 创建人 | int | - |  |  |
| 12 | FParameterFormId | 参数表单 | varchar(80) | 80 |  |  |
| 13 | FParameters | 参数 | nvarchar(1020) | 1020 |  |  |
| 14 | FNOTES | 执行详细信息 | ntext | - |  |  |
| 15 | FPROGRESS | 执行进度 | int | - | ✓ |  |
| 16 | FISAutoExecute | 异常停止后自动执行 | char(1) | 1 | ✓ |  |
| 17 | FCRON | CRON表达式 | varchar(1024) | 1024 |  |  |
| 18 | FAUTORECOVERYTIME | 异常恢复间隔时间 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_SCHEDULEINFO.FSCHEDULETYPEID` → `T_BAS_SCHEDULETYPE.FSCHEDULETYPEID` （执行计划类型－执行计划）

### 226. `T_BAS_SCHEDULETYPE_L` — t_BAS_scheduletype_l(执行计划类型多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FSCHEDULETYPEID | 执行计划类型内码 | varchar(36) | 36 | ✓ | FK→T_BAS_SCHEDULETYPE.FSCHEDULETYPEID |
| 3 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |
| 5 | FLOCALEID | 语言 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_SCHEDULETYPE_L.FSCHEDULETYPEID` → `T_BAS_SCHEDULETYPE.FSCHEDULETYPEID` （REFERENCE_12）

### 227. `T_BAS_SQLAVGCPUTIME` — T_BAS_SQLAVGCPUTIME(sql查询平均cpu时间)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FDETECTIONTASKID | 检测任务ID | int | - | ✓ | FK→T_BAS_DETECTIONTASK.FID |
| 3 | FCREATEDATE | 检测时间 | datetime | - | ✓ |  |
| 4 | FTOTALCPUTIME | 总Cpu时间 | bigint | - | ✓ |  |
| 5 | FAVGCPUTIME | 平均时间 | bigint | - | ✓ |  |
| 6 | FEXECUECOUNT | 执行次数 | bigint | - | ✓ |  |
| 7 | FSQLTEXT | sql文本 | ntext | - | ✓ |  |
| 8 | FDATABASESERVER | 数据库服务器 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_SQLAVGCPUTIME.FDETECTIONTASKID` → `T_BAS_DETECTIONTASK.FID` （Reference_DTask_SqlAvgTime）

### 228. `T_BAS_SQLAVGIOSTATUS` — T_BAS_SQLAVGIOSTATUS(SQL查询语句IO平均状态)

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FDETECTIONTASKID | 检测任务ID | int | - | ✓ | FK→T_BAS_DETECTIONTASK.FID |
| 3 | FCREATEDATE | 检测时间 | datetime | - | ✓ |  |
| 4 | FSQLTEXT | sql文本 | ntext | - | ✓ |  |
| 5 | FAVGLOGICALREADS | 平均逻辑读 | decimal(19,6) | 19 | ✓ |  |
| 6 | FAVGLOGICALWRITES | 平均逻辑写 | decimal(19,6) | 19 | ✓ |  |
| 7 | FAVGPHYSREADS | 平均物理读 | decimal(19,6) | 19 | ✓ |  |
| 8 | FTOTALLOGICALREADS | 总逻辑读 | bigint | - | ✓ |  |
| 9 | FTOTALLOGICALWRITES | 总逻辑写 | bigint | - | ✓ |  |
| 10 | FEXECUTIONCOUNT | 执行次数 | int | - | ✓ |  |
| 11 | FDATABASESERVER | 数据库服务器 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_SQLAVGIOSTATUS.FDETECTIONTASKID` → `T_BAS_DETECTIONTASK.FID` （Reference_DTask_SqlAvgIOStatus）

### 229. `T_BAS_SQLIOSTATUS` — T_BAS_SQLIOSTATUS(SQL查询语句IO状态)

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FDETECTIONTASKID | 检测任务ID | int | - | ✓ | FK→T_BAS_DETECTIONTASK.FID |
| 3 | FCREATEDATE | 检测时间 | datetime | - | ✓ |  |
| 4 | FSQLTEXT | sql文本 | ntext | - | ✓ |  |
| 5 | FAVGLOGICALREADS | 平均逻辑读 | decimal(19,6) | 19 | ✓ |  |
| 6 | FAVGLOGICALWRITES | 平均逻辑写 | decimal(19,6) | 19 | ✓ |  |
| 7 | FAVGPHYSREADS | 平均物理读 | decimal(19,6) | 19 | ✓ |  |
| 8 | FTOTALLOGICALREADS | 总逻辑读 | bigint | - | ✓ |  |
| 9 | FTOTALLOGICALWRITES | 总逻辑写 | bigint | - | ✓ |  |
| 10 | FEXECUTIONCOUNT | 执行次数 | int | - | ✓ |  |
| 11 | FDATABASESERVER | 数据库服务器 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_SQLIOSTATUS.FDETECTIONTASKID` → `T_BAS_DETECTIONTASK.FID` （Reference_DTask_SqlIOStatus）

### 230. `T_BAS_SQLTOTALCPUTIME` — T_BAS_SQLTOTALCPUTIME(sql总cpu时间排行)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FDETECTIONTASKID | 检测任务ID | int | - | ✓ | FK→T_BAS_DETECTIONTASK.FID |
| 3 | FCREATEDATE | 检测时间 | datetime | - | ✓ |  |
| 4 | FTOTALCPUTIME | 总Cpu时间 | bigint | - | ✓ |  |
| 5 | FAVGCPUTIME | 平均时间 | bigint | - | ✓ |  |
| 6 | FEXECUECOUNT | 执行次数 | bigint | - | ✓ |  |
| 7 | FSQLTEXT | sql文本 | ntext | - | ✓ |  |
| 8 | FDATABASESERVER | 数据库服务器 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_SQLTOTALCPUTIME.FDETECTIONTASKID` → `T_BAS_DETECTIONTASK.FID` （Reference_DTask_SqlTotalTime）

### 231. `T_BAS_TABLEDISKSPACEUSING` — T_BAS_TABLEDISKSPACEUSING(表空间占用情况)

- 字段 **12** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FDETECTIONTASKID | 检测任务ID | int | - | ✓ | FK→T_BAS_DETECTIONTASK.FID |
| 3 | FCREATEDATE | 检测日期 | datetime | - | ✓ |  |
| 4 | FNAME | 表名 | nvarchar(255) | 255 | ✓ |  |
| 5 | FROWCOUNT | 表行数 | int | - | ✓ |  |
| 6 | FRESERVED | 对表分配的空间总量 | bigint | - | ✓ |  |
| 7 | FDATAINFO | 使用的空间总量 | bigint | - | ✓ |  |
| 8 | FINDEXSIZE | 索引使用的空间总量 | bigint | - | ✓ |  |
| 9 | FUNUSED | 为表保留但尚未使用的空间总量 | bigint | - | ✓ |  |
| 10 | FROWSIZE | 每行数据大致占用的空间 | decimal(19,6) | 19 | ✓ |  |
| 11 | FDATABASESERVER | 数据库服务器 | nvarchar(255) | 255 | ✓ |  |
| 12 | FDATABASENAME | 数据库名称 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_TABLEDISKSPACEUSING.FDETECTIONTASKID` → `T_BAS_DETECTIONTASK.FID` （Reference_DTask_TABLEDISKSPACEU）

### 232. `T_BAS_TABLEINDEXPERCENT` — T_BAS_TABLEINDEXPERCENT(表索引碎片比例)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FDETECTIONTASKID | 检测任务结果ID | int | - | ✓ |  |
| 3 | FCREATEDATE | 检测日期 | datetime | - | ✓ |  |
| 4 | FTABLENAME | 表名 | nvarchar(255) | 255 | ✓ |  |
| 5 | FINDEXNAME | 索引名称 | nvarchar(255) | 255 | ✓ |  |
| 6 | FPERCENT | 碎片比率 | decimal(19,6) | 19 | ✓ |  |
| 7 | FDATABASESERVER | 数据库服务器 | nvarchar(255) | 255 | ✓ |  |
| 8 | FDATABASENAME | 数据库名 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_TABLEINDEXPERCENT.?` → `T_BAS_DETECTIONTASK.FID` （Reference_DTask_TableIndex）

### 233. `T_BAS_TAXDETAILTEMPLATE_L` — T_BAS_TAXDETAILTEMPLATE_L(税组合模版多语言表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | int | - |  | PK; FK→T_BAS_TAXDETAILTEMPLATE.FID |
| 3 | FLocaleID | FLocaleID | int | - |  |  |
| 4 | FFIELDNAME | 字段名称 | nvarchar(50) | 50 |  |  |
| 5 | FFIELDCAPTION | 字段标题 | nvarchar(50) | 50 |  |  |
| 6 | FWIDTH | 宽度 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_TAXDETAILTEMPLATE_L.FID` → `T_BAS_TAXDETAILTEMPLATE.FID` （Reference_41）

### 234. `T_BAS_TEMPTABLEINFOSTATISTICS` — T_BAS_TEMPTABLEINFOSTATISTICS(临时表信息统计)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FDETECTIONTASKID | 检测任务ID | int | - | ✓ | FK→T_BAS_DETECTIONTASK.FID |
| 3 | FCREATEDATE | 检测日期 | datetime | - | ✓ |  |
| 4 | FDATABASESERVER | 数据库服务器 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDATABASENAME | 数据库名称 | nvarchar(50) | 50 | ✓ |  |
| 6 | FCOUNT | 数量 | int | - | ✓ |  |
| 7 | FSIZE | 占用空间大小 | bigint | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_TEMPTABLEINFOSTATISTICS.FDETECTIONTASKID` → `T_BAS_DETECTIONTASK.FID` （Reference_DTask_TempTableInfo）

### 235. `T_BAS_WARNAPPMSGSUMMARY` — T_BAS_WARNAPPMSGSUMMARY(预警轻应用消息汇总结果)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | bigint | - | ✓ | PK |
| 2 | FSUMMARYID | 汇总ID | bigint | - | ✓ | FK→T_BAS_WARNLIGHTAPPSUMMARY.FID |
| 3 | FLAPPSETID | 请应用设置ID | bigint | - | ✓ |  |
| 4 | FGROUPVALUE | 分组字段值 | varchar(100) | 100 |  |  |
| 5 | FGROUPDISPLAY | 分组显示值 | varchar(100) | 100 |  |  |
| 6 | FGRFIELDNAME | 分组字段名称 | varchar(50) | 50 |  |  |
| 7 | FSUMVALUE | 统计字段值 | varchar(100) | 100 |  |  |
| 8 | FGROUPFORMID | 分组基础资料ID | varchar(100) | 100 |  |  |
| 9 | FSUMVALUENAME | 汇总名称值 | varchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_WARNAPPMSGSUMMARY.FSUMMARYID` → `T_BAS_WARNLIGHTAPPSUMMARY.FID` （Reference_T_BAS_WARNAPPMSGSUMMARY）

### 236. `T_BAS_WARNAPPSETTINGDETIAL` — T_BAS_WARNAPPSETTINGDETIAL(轻应汇总明细消息设置表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETIALID | 主键 | int | - | ✓ |  |
| 2 | FLAPPSETID | 设置ID | int | - | ✓ |  |
| 3 | FGROUPFIELD | 分组统计字段 | varchar(100) | 100 |  |  |
| 4 | FSUMFIELD | 统计字段 | varchar(100) | 100 |  |  |
| 5 | FCOLOR | 标题颜色 | varchar(10) | 10 |  |  |
| 6 | FCREATETIME | 创建时间 | datetime | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_WARNAPPSETTINGDETIAL.?` → `T_BAS_WARNAPPSETTING.FID` （Reference_T_BAS_WARNAPPSETTINGDETIAL）

### 237. `T_BAS_WARNAPPSETTINGFIELD` — T_BAS_WARNAPPSETTINGFIELD(轻应汇总消息设置汇总字段表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FLAPPSETID | 轻应用设置ID | int | - | ✓ | FK→T_BAS_WARNAPPSETTING.FID |
| 3 | FFIELD | 字段名称 | varchar(100) | 100 | ✓ |  |
| 4 | FBUTYPE | 字段类型 | int | - | ✓ |  |
| 5 | FKEY | 字段key值 | varchar(100) | 100 | ✓ |  |
| 6 | FAPPTYPE | 应用类型 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_WARNAPPSETTINGFIELD.FLAPPSETID` → `T_BAS_WARNAPPSETTING.FID` （Reference_T_BAS_WARNAPPSETTING_FIELD）

### 238. `T_BAS_WARNAPPSETTING_L` — T_BAS_WARNAPPSETTING_L(轻应汇总消息设置多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | int | - | ✓ |  |
| 2 | FID | 设置ID | int | - | ✓ | PK; FK→T_BAS_WARNAPPSETTING.FID |
| 3 | FTITLE | 标题 | nvarchar(100) | 100 | ✓ |  |
| 4 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 5 | FCONTENFORMAT | 展示内容 | nvarchar(2000) | 2000 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_WARNAPPSETTING_L.FID` → `T_BAS_WARNAPPSETTING.FID` （Reference_T_BAS_WARNAPPSETTING）

### 239. `T_BAS_WARNCYCLEMONTHENTRY` — T_BAS_WARNCYCLEMONTHENTRY(预警周期以月为单位分录)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMONTHID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FWARNCYCLEID | 预警周期内码 | varchar(36) | 36 | ✓ | FK→T_BAS_WARNCYCLE.FWARNCYCLEID |
| 3 | FREPEATINTERVAL | 执行间隔月数 | int | - | ✓ |  |
| 4 | FMONTHDATETYPE | 选择执行日期的类别 | char(1) | 1 |  |  |
| 5 | FORDINALDAY | 选择执行任务日期 | int | - |  |  |
| 6 | FORDINALWEEK | 选择当前月第几周 | char(1) | 1 |  |  |
| 7 | FORDINALWEEKDAY | 选择第几周的星期日期 | char(1) | 1 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_WARNCYCLEMONTHENTRY.FWARNCYCLEID` → `T_BAS_WARNCYCLE.FWARNCYCLEID` （Reference_74）

### 240. `T_BAS_WARNCYCLEWEEKENTRY` — T_BAS_WARNCYCLEWEEKENTRY(预警周期以周为单位分录)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FWEEKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FWARNCYCLEID | 预警周期内码 | varchar(36) | 36 | ✓ | FK→T_BAS_WARNCYCLE.FWARNCYCLEID |
| 3 | FREPEATINTERVAL | 执行间隔周数 | int | - |  |  |
| 4 | FMONDAY | 星期一 | char(1) | 1 |  |  |
| 5 | FTUESDAY | 星期二 | char(1) | 1 |  |  |
| 6 | FWEDNESDAY | 星期三 | char(1) | 1 |  |  |
| 7 | FTHURSDAY | 星期四 | char(1) | 1 |  |  |
| 8 | FFRILDAY | 星期五 | char(1) | 1 |  |  |
| 9 | FSATURDAY | 星期六 | char(1) | 1 |  |  |
| 10 | FSUNDAY | 星期日 | char(1) | 1 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_WARNCYCLEWEEKENTRY.FWARNCYCLEID` → `T_BAS_WARNCYCLE.FWARNCYCLEID` （Reference_72）

### 241. `T_BAS_WARNLIGHTAPPMSG` — T_BAS_WARNLIGHTAPPMSG(业务预警轻应用消息表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMSGID | 主键ID | bigint | - | ✓ |  |
| 2 | FSUMMARYID | 汇总结果ID | bigint | - | ✓ | FK→T_BAS_WARNLIGHTAPPSUMMARY.FID |
| 3 | FLAPPSETID | 轻应用设置ID | int | - | ✓ |  |
| 4 | FRESULTKEYVALUE | 消息结果内容 | varchar(512) | 512 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_WARNLIGHTAPPMSG.FSUMMARYID` → `T_BAS_WARNLIGHTAPPSUMMARY.FID` （Reference_T_BAS_WARNLIGHTAPPMSG）

### 242. `T_BAS_WARNLIGHTAPPMSGGROUP` — T_BAS_WARNLIGHTAPPMSGGROUP(预警轻应消息用户分组信息表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | bigint | - | ✓ | PK |
| 2 | FMSGSUMMARYID | 消息汇总结果ID | bigint | - | ✓ |  |
| 3 | FSUMMARYID | 汇总结果ID | bigint | - | ✓ | FK→T_BAS_WARNLIGHTAPPSUMMARY.FID |
| 4 | FMSGID | 用户消息ID | bigint | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_WARNLIGHTAPPMSGGROUP.FSUMMARYID` → `T_BAS_WARNLIGHTAPPSUMMARY.FID` （Reference_T_BAS_WARNLIGHTAPPSUMMARYGROUP）

### 243. `T_BAS_WARNUSERSUMMARY` — T_BAS_WARNUSERSUMMARY(统计消息执行结果主用户表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键ID | bigint | - | ✓ | PK |
| 2 | FUSERID | 用户ID | bigint | - | ✓ |  |
| 3 | FSUMMARYID | 汇总结果ID | bigint | - | ✓ | FK→T_BAS_WARNLIGHTAPPSUMMARY.FID |
| 4 | FLAPPSETID | 轻应用设置ID | int | - | ✓ |  |
| 5 | FEDITSTATUS | 编辑状态 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_WARNUSERSUMMARY.FSUMMARYID` → `T_BAS_WARNLIGHTAPPSUMMARY.FID` （Reference_T_BAS_WARNLIGHTAPPSUMMARYUSER）

### 244. `T_BAS_WRAPPSETDETIALSTYLE` — T_BAS_WRAPPSETDETIALSTYLE(轻应汇总明细消息样式设置表)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETIALENTRYID | 主键ID | int | - | ✓ |  |
| 2 | FLAPPSETID | 应用设置ID | int | - |  | FK→T_BAS_WARNAPPSETTING.FID |
| 3 | FFIELDID | 字段ID | int | - |  |  |
| 4 | FFIELD | 字段 | varchar(100) | 100 |  |  |
| 5 | FNUMBERDISPLAY | 显示位置 | int | - | ✓ |  |
| 6 | FFIELDTYPE | 字段类型 | int | - | ✓ |  |
| 7 | FCOLOR | 展示颜色 | varchar(10) | 10 |  |  |
| 8 | FVARIABLETYPE | 显示类型 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BAS_WRAPPSETDETIALSTYLE.FLAPPSETID` → `T_BAS_WARNAPPSETTING.FID` （Reference_T_BAS_WARNAPPSETTINGSTYLE）

### 245. `T_BD_AUXPTYVALUEENTITY_L` — T_BD_AUXPTYVALUEENTITY_L(辅助属性值多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 词条id | int | - | ✓ |  |
| 2 | FENTRYID | 辅助属性值分录内码 | int | - | ✓ | PK; FK→T_BD_AUXPTYVALUEENTITY.FENTRYID |
| 3 | FLOCALEID | 语言标识 | int | - | ✓ |  |
| 4 | FAUXPTYNAME | 辅助属性值名称 | nvarchar(80) | 80 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BD_AUXPTYVALUEENTITY_L.FENTRYID` → `T_BD_AUXPTYVALUEENTITY.FENTRYID` （Reference_109）

### 246. `T_BF_DEFVERSIONLOOKUP` — T_BF_DEFVERSIONLookup(业务流程包含单据检索表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FID | 版本内码 | varchar(36) | 36 | ✓ | PK; FK→T_BF_DEFVERSION.FID |
| 3 | FOBJECTTYPEID | 业务对象内码 | varchar(36) | 36 | ✓ |  |
| 4 | FNODETYPE | 节点类型 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BF_DEFVERSIONLOOKUP.FID` → `T_BF_DEFVERSION.FID` （业务流程版本--检索）

### 247. `T_BF_DEFVERSION_L` — t_bf_defversion_l(业务流程定义版本多语言)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 流程定义版本内码 | varchar(36) | 36 | ✓ | PK; FK→T_BF_DEFVERSION.FID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FKernelXmlLang | 通用版本多语言XML | xml | - |  |  |
| 6 | FDescription | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BF_DEFVERSION_L.FID` → `T_BF_DEFVERSION.FID` （业务流程版本--多语言）

### 248. `T_BF_INSTANCEAMOUNT` — t_BF_InstanceAmount(业务流程数值携带表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailId | 数据内码 | varchar(36) | 36 | ✓ |  |
| 2 | FRouteId | 路线内码 | varchar(36) | 36 | ✓ | FK→T_BF_INSTANCEENTRY.FRouteId |
| 3 | FSourceField | 源单字段 | varchar(30) | 30 | ✓ |  |
| 4 | FTargetField | 目标单字段 | varchar(30) | 30 | ✓ |  |
| 5 | FAmount | 携带数值 | decimal(23,10) | 23 | ✓ |  |
| 6 | FCreateTime | 创建时间 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BF_INSTANCEAMOUNT.FRouteId` → `T_BF_INSTANCEENTRY.FRouteId` （Reference_15）

### 249. `T_BF_INSTANCEAMOUNTHIS` — t_BF_InstanceAmountHis (流程携带历史表)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailId | 数据内码 | varchar(36) | 36 | ✓ |  |
| 2 | FRouteId | 路线内码 | varchar(36) | 36 | ✓ | FK→T_BF_INSTANCEENTRYHIS.FRouteId |
| 3 | FSourceField | 源单字段 | varchar(30) | 30 |  |  |
| 4 | FTargetField | 目标单字段 | varchar(30) | 30 | ✓ |  |
| 5 | FAmount | 携带数值 | decimal(23,10) | 23 | ✓ |  |
| 6 | FCreateTime | 创建时间 | datetime | - |  |  |
| 7 | FBackUpTime | 归档时间 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BF_INSTANCEAMOUNTHIS.FRouteId` → `T_BF_INSTANCEENTRYHIS.FRouteId` （Reference_16）

### 250. `T_BF_PROCDEF_L` — t_bf_procdef_l(业务流程定义多语言)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 流程定义内码 | varchar(36) | 36 | ✓ | PK; FK→T_BF_PROCDEF.FID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FKernelXmlLang | 通用版本多语言XML | xml | - |  |  |
| 6 | FDescription | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BF_PROCDEF_L.FID` → `T_BF_PROCDEF.FID` （业务流程定义－多语言）

### 251. `T_BF_PUBLISHENTRY` — t_BF_PublishEntry(业务流程配置分录)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK; FK→T_BF_PUBLISH.FID |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FBFVERSIONID | 业务流程 | varchar(36) | 36 | ✓ |  |
| 5 | FBEGINDATE | 生效日期 | datetime | - |  |  |
| 6 | FENDDATE | 终止日期 | datetime | - |  |  |
| 7 | FISDEFAULT | 默认 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BF_PUBLISHENTRY.FID` → `T_BF_PUBLISH.FID` （业务流程--配置分录）

### 252. `T_BF_PUBLISH_L` — t_bf_Publish_L(多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKId | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 数据内码 | int | - | ✓ | PK; FK→T_BF_PUBLISH.FID |
| 3 | FLocaleId | 语言标示 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDescription | 描述 | nvarchar(500) | 500 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BF_PUBLISH_L.FID` → `T_BF_PUBLISH.FID` （业务流程配置-多语言）

### 253. `T_BF_WRITEBACKRULECUST` — t_bf_WriteBackRuleCust(反写规则客户自定义)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 主表主键 | varchar(36) | 36 | ✓ | FK→T_BF_WRITEBACKRULE.FID |
| 2 | FEntryId | 主键 | varchar(36) | 36 | ✓ |  |
| 3 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BF_WRITEBACKRULECUST.FId` → `T_BF_WRITEBACKRULE.FID` （Reference_32）

### 254. `T_BF_WRITEBACKRULE_L` — t_bf_writebackrule_l(反写规则多语言)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 规则内码 | varchar(36) | 36 | ✓ | PK; FK→T_BF_WRITEBACKRULE.FID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 |  |  |
| 5 | FKernelXmlLang | 通用版本多语言XML | xml | - |  |  |
| 6 | FDescription | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BF_WRITEBACKRULE_L.FID` → `T_BF_WRITEBACKRULE.FID` （反写规则--多语言）

### 255. `T_BOS_CHARTSCHEME_L` — T_BOS_CHARTSCHEME_L

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 方案编码 | varchar(36) | 36 | ✓ | PK; FK→T_BOS_CHARTSCHEME.FID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(30) | 30 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_BOS_CHARTSCHEME_L.FID` → `T_BOS_CHARTSCHEME.FID` （方案编码多语言）

### 256. `T_KDS_AutoCreateScheme_AB` — T_KDS_AutoCreateScheme_AB(报表自动生成方案_取数账簿多选基础资料表)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→T_KDS_AutoCreateSchemeEntry.FENTRYID |
| 2 | FPKID | 内码 | int | - | ✓ |  |
| 3 | FMulBase | 基础资料数据内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_KDS_AutoCreateScheme_AB.FENTRYID` → `T_KDS_AutoCreateSchemeEntry.FENTRYID` （AutoCreateScheme_REF_AB）

### 257. `T_KDS_AutoCreateScheme_AO` — T_KDS_AutoCreateScheme_AO(报表自动生成方案_重算核算组织多选基础资料表)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→T_KDS_AutoCreateSchemeEntry.FENTRYID |
| 2 | FPKID | 内码 | int | - | ✓ |  |
| 3 | FMulBase | 基础资料数据内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_KDS_AutoCreateScheme_AO.FENTRYID` → `T_KDS_AutoCreateSchemeEntry.FENTRYID` （AutoCreateScheme_REF_AO）

### 258. `T_KDS_AutoCreateScheme_AS` — T_KDS_AutoCreateScheme_AS(报表自动生成方案_重算核算体系多选基础资料表)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→T_KDS_AutoCreateSchemeEntry.FENTRYID |
| 2 | FPKID | 内码 | int | - | ✓ |  |
| 3 | FMulBase | 基础资料数据内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_KDS_AutoCreateScheme_AS.FENTRYID` → `T_KDS_AutoCreateSchemeEntry.FENTRYID` （AutoCreateScheme_REF_AS）

### 259. `T_KDS_AutoCreateScheme_CY` — T_KDS_AutoCreateScheme_CY(报表自动生成方案_币别多选基础资料表)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→T_KDS_AutoCreateSchemeEntry.FENTRYID |
| 2 | FPKID | 内码 | int | - | ✓ |  |
| 3 | FMulBase | 基础资料数据内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_KDS_AutoCreateScheme_CY.FENTRYID` → `T_KDS_AutoCreateSchemeEntry.FENTRYID` （AutoCreateScheme_REF_CY）

### 260. `T_KDS_AutoCreateScheme_L` — T_KDS_AutoCreateScheme_L(报表自动生成方案多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - |  | PK; FK→T_KDS_AutoCreateScheme.FID |
| 3 | FNAME | 名称 | nvarchar(80) | 80 |  |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |
| 5 | FLOCALEID | 语言内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_KDS_AutoCreateScheme_L.FID` → `T_KDS_AutoCreateScheme.FID` （AutoCreateScheme_REF_L）

### 261. `T_KDS_AutoCreateScheme_SR` — T_KDS_AutoCreateScheme_SR(报表自动生成方案_重算报表模板多选基础资料表)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; FK→T_KDS_AutoCreateSchemeEntry.FENTRYID |
| 2 | FPKID | 内码 | int | - | ✓ |  |
| 3 | FMulBase | 基础资料数据内码 | varchar(36) | 36 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_KDS_AutoCreateScheme_SR.FENTRYID` → `T_KDS_AutoCreateSchemeEntry.FENTRYID` （AutoCreateScheme_REF_SR）

### 262. `T_KDS_RoleDataRuleMapping` — T_KDS_RoleDataRuleMapping(角色数据权限映射)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 内码 | int | - | ✓ |  |
| 2 | FRoleID | 角色编码 | int | - | ✓ | FK→T_KDS_RptDataRule.FRuleID |
| 3 | FRuleID | 规则内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_KDS_RoleDataRuleMapping.FRoleID` → `T_KDS_RptDataRule.FRuleID` （RptDataRule_REF_RoleRuleMapping）

### 263. `T_KDS_RptDataRuleMapping` — T_KDS_RptDataRuleMapping(报表模板权限映射)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录内码 | int | - | ✓ |  |
| 2 | FRuleID | 角色编码 | int | - | ✓ | FK→T_KDS_RptDataRule.FRuleID |
| 3 | FSampleID | FS模板编码ampleID | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_KDS_RptDataRuleMapping.FRuleID` → `T_KDS_RptDataRule.FRuleID` （RptDataRule_REF_RptRuleMapping）

### 264. `T_KDS_RptDataRule_L` — T_KDS_RptDataRule_L

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FRuleID | 角色编码 | int | - | ✓ | FK→T_KDS_RptDataRule.FRuleID |
| 3 | FName | 角色名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FDescription | 描述 | nvarchar(255) | 255 |  |  |
| 5 | FLocaleId | 本地语言内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_KDS_RptDataRule_L.FRuleID` → `T_KDS_RptDataRule.FRuleID` （RptDataRule_REF_L）

### 265. `T_KDS_RptDimensionEntry` — T_KDS_RptDimensionEntry(报表项目维度明细)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDimensionKey | 维度内码 | nvarchar(1000) | 1000 | ✓ | FK→T_KDS_RptDimensionData.FDimensionKey |
| 2 | FDimensionID | 维度ID | int | - | ✓ |  |
| 3 | FDimensionDataID | 维度数据ID | varchar(80) | 80 | ✓ |  |
| 4 | FDimensionDataNumber | 维度数据编码 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDimensionDataName | 维度数据名称 | nvarchar(100) | 100 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_KDS_RptDimensionEntry.FDimensionKey` → `T_KDS_RptDimensionData.FDimensionKey` （RptDimension_REF_Entry）

### 266. `T_MDL_DOMAINMODELSUB_L` — t_mdl_domainmodelsub_l(子领域多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSUBMODELTYPEID | 子领域编码 | int | - | ✓ | FK→T_MDL_DOMAINMODELSUB.FSUBMODELTYPEID |
| 2 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FPKID | 主键 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MDL_DOMAINMODELSUB_L.FSUBMODELTYPEID` → `T_MDL_DOMAINMODELSUB.FSUBMODELTYPEID` （子领域多语言）

### 267. `T_MDL_DOMAINMODETYPE_L` — t_mdl_domainmodetype_l(领域模型类型多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 领域模型编码 | int | - | ✓ | PK; FK→T_MDL_DOMAINMODETYPE.FID |
| 2 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 3 | FLOCALEID | 语言 | int | - |  |  |
| 4 | FPKID | 主键 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MDL_DOMAINMODETYPE_L.FID` → `T_MDL_DOMAINMODETYPE.FID` （领域模型类型多语言）

### 268. `T_MDL_ELEMENTGROUP_L` — t_mdl_elementgroup_l(元素分组多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主健 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FLocaleID | 语言 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MDL_ELEMENTGROUP_L.?` → `T_MDL_ELEMENTGROUP.FID` （元素分组多语言）

### 269. `T_MDL_ELEMENTPROPERTY_L` — t_mdl_elementproperty_l(元素属性多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 属性编码 | int | - | ✓ | PK; FK→T_MDL_ELEMENTPROPERTY.FID |
| 2 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 3 | FDESCRIPTION | 描述 | nvarchar(100) | 100 |  |  |
| 4 | FLOCALEID | 语言 | int | - | ✓ |  |
| 5 | FPKID | 主键 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MDL_ELEMENTPROPERTY_L.FID` → `T_MDL_ELEMENTPROPERTY.FID` （元素属性多语言）

### 270. `T_MDL_ELEMENTTYPE_L` — t_mdl_elementtype_l(元素类型多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 元素编码 | int | - | ✓ | PK; FK→T_MDL_ELEMENTTYPE.FID |
| 2 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 3 | FDESCRIPTION | 描述 | nvarchar(2000) | 2000 |  |  |
| 4 | FLOCALEID | 语言 | int | - | ✓ |  |
| 5 | FPKID | 主键 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MDL_ELEMENTTYPE_L.FID` → `T_MDL_ELEMENTTYPE.FID` （元素多语言）

### 271. `T_MDL_FORMFUNCTION_L` — t_mdl_formfunction_l(可选表单函数多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 函数编码 | int | - | ✓ | PK; FK→T_MDL_FORMFUNCTION.FID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FDesc | 描述 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MDL_FORMFUNCTION_L.FID` → `T_MDL_FORMFUNCTION.FID` （可选表单函数多语言）

### 272. `T_MDL_FORMVALIDATIONTYPE_L` — t_mdl_formvalidationtype_l(单据校验规则类型多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FTYPEID | 规则编码 | int | - | ✓ | FK→T_MDL_FORMVALIDATIONTYPE.FTYPEID |
| 3 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 4 | FLOCALEID | 语言 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MDL_FORMVALIDATIONTYPE_L.FTYPEID` → `T_MDL_FORMVALIDATIONTYPE.FTYPEID` （校验规则多语言）

### 273. `T_MDL_FUNCINTERFACE_L` — t_mdl_funcinterface_l(可选表单功能特性多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FFuncId | 特性内码 | int | - | ✓ | FK→T_MDL_FUNCINTERFACE.FFuncId |
| 3 | FLocaleId | 多语言标示 | int | - | ✓ |  |
| 4 | FName | 特性名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FDescription | 功能特性描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MDL_FUNCINTERFACE_L.FFuncId` → `T_MDL_FUNCINTERFACE.FFuncId` （Reference_28）

### 274. `T_MDL_IMAGECATEGORY_L` — t_mdl_imagecategory_l(图片资源目录多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 目录编码 | int | - | ✓ | PK; FK→T_MDL_IMAGECATEGORY.FID |
| 3 | FLocaleID | 语言 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MDL_IMAGECATEGORY_L.FID` → `T_MDL_IMAGECATEGORY.FID` （图片目录多语言）

### 275. `T_META_BASEDATAFLEXTYPE_L` — T_META_BASEDATAFLEXTYPE_L(基础资料类型(用于弹性域)多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | fbasedatatypeid | 枚举类型编码 | varchar(36) | 36 | ✓ | FK→T_META_BASEDATAFLEXTYPE.fbasedatatypeid |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 5 | fdescription | 描述 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_BASEDATAFLEXTYPE_L.fbasedatatypeid` → `T_META_BASEDATAFLEXTYPE.fbasedatatypeid` （Reference_25）

### 276. `T_META_CONSOLEDETAIL_L` — t_meta_consoledetail_l(明细功能菜单多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 数据编码 | varchar(36) | 36 | ✓ |  |
| 2 | FDETAILFUNCID | 明细菜单编码 | varchar(36) | 36 | ✓ | FK→T_META_CONSOLEDETAIL.FDETAILFUNCID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(800) | 800 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_CONSOLEDETAIL_L.FDETAILFUNCID` → `T_META_CONSOLEDETAIL.FDETAILFUNCID` （明细菜单多语言）

### 277. `T_META_CONSOLESUBFUNC_L` — t_meta_consolesubfunc_l(模块菜单多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 数据编码 | varchar(36) | 36 | ✓ |  |
| 2 | FSUBFUNCID | 模块菜单编码 | varchar(36) | 36 | ✓ | FK→T_META_CONSOLESUBFUNC.FSUBFUNCID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(800) | 800 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_CONSOLESUBFUNC_L.FSUBFUNCID` → `T_META_CONSOLESUBFUNC.FSUBFUNCID` （模块菜单多语言）

### 278. `T_META_CONVERTLOOKUP` — t_meta_convertlookup(单据转换查询接口表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFLOWID | 关联业务对象编码 | varchar(36) | 36 | ✓ | FK→T_META_OBJECTTYPE.FID |
| 2 | FRULEID | 转换规则编码 | varchar(36) | 36 | ✓ |  |
| 3 | FSOURCEFORMID | 源单据编码 | varchar(36) | 36 | ✓ |  |
| 4 | FTARGETFORMID | 目标单据编码 | varchar(36) | 36 | ✓ |  |
| 5 | FSTATUS | 规则状态 | char(1) | 1 | ✓ |  |
| 6 | FISDEFAULT | 是否默认转换规则 | char(1) | 1 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_CONVERTLOOKUP.FFLOWID` → `T_META_OBJECTTYPE.FID` （单据转换查询接口）

### 279. `T_META_CONVERTRULE_L` — t_meta_convertrule_l(单据转换规则多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 转换规则内码 | varchar(36) | 36 | ✓ | PK; FK→T_META_CONVERTRULE.FID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 |  |  |
| 5 | FKernelXmlLang | 通用版本多语言XML | xml | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_CONVERTRULE_L.FID` → `T_META_CONVERTRULE.FID` （转换规则--多语言）

### 280. `T_META_FORMENUMITEM_L` — t_meta_formenumitem_l(枚举项多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FENUMID | 枚举项编码 | varchar(36) | 36 | ✓ | FK→T_META_FORMENUMITEM.FENUMID |
| 3 | FLOCALEID | 语言 | int | - |  |  |
| 4 | FCAPTION | 标签 | nvarchar(200) | 200 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_FORMENUMITEM_L.FENUMID` → `T_META_FORMENUMITEM.FENUMID` （枚举项多语言）

### 281. `T_META_FORMENUM_L` — t_meta_formenum_l(枚举类型多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 枚举类型编码 | varchar(36) | 36 | ✓ | PK; FK→T_META_FORMENUM.FID |
| 3 | FLOCALEID | 语言 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_FORMENUM_L.FID` → `T_META_FORMENUM.FID` （枚举类型多语言）

### 282. `T_META_LOOKUPCLASS` — t_meta_lookupclass(基础资料查询接口表)

- 字段 **12** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 外部引用编码 | varchar(36) | 36 | ✓ | PK |
| 2 | FFORMID | 关联业务对象编码 | varchar(36) | 36 | ✓ | FK→T_META_OBJECTTYPE.FID |
| 3 | FTABLENAME | 数据主表名 | varchar(30) | 30 |  |  |
| 4 | FPKFIELDNAME | 表格主键 | varchar(30) | 30 |  |  |
| 5 | FORGFIELDNAME | 组织字段名 | varchar(30) | 30 |  |  |
| 6 | FURL | f7调用url | varchar(200) | 200 |  |  |
| 7 | FNUMBERFIELDNAME | 代码字段名 | varchar(30) | 30 |  |  |
| 8 | FNAMEFIELDNAME | 名称字段名 | varchar(30) | 30 |  |  |
| 9 | FNAMEISLOCALE | 名称是否多语言 | int | - | ✓ |  |
| 10 | FMASTERIDFIELDNAME | 基础资料字段名 | varchar(30) | 30 |  |  |
| 11 | FPKFIELDTYPE | 表格主键类型 | int | - |  |  |
| 12 | FControllerClass | 基础资料控制类名 | varchar(150) | 150 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_LOOKUPCLASS.FFORMID` → `T_META_OBJECTTYPE.FID` （基础资料引用业务对象）

### 283. `T_META_NOTEPRINTEXTEND` — t_meta_noteprintextend(套打扩展)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 关联业务对象编码 | varchar(36) | 36 | ✓ | PK; FK→T_META_OBJECTTYPE.FID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FSTATUS | 状态 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_NOTEPRINTEXTEND.FID` → `T_META_OBJECTTYPE.FID` （套打扩展表）

### 284. `T_META_OBJECTFUNCINTERFACE` — t_meta_objectfuncinterface(业务对象功能特性)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FId | 业务对象编码 | varchar(36) | 36 | ✓ | FK→T_META_OBJECTTYPE.FID |
| 3 | FFuncId | 功能特性内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_OBJECTFUNCINTERFACE.FId` → `T_META_OBJECTTYPE.FID` （Reference_29）

### 285. `T_META_OBJECTTYPEVIEW_L` — t_meta_objecttypeview_l(业务对象视图多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 视图编码 | varchar(36) | 36 | ✓ | PK; FK→T_META_OBJECTTYPEVIEW.FID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 5 | FKernelXmlLang | 通用版本多语言xml | xml | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_OBJECTTYPEVIEW_L.FID` → `T_META_OBJECTTYPEVIEW.FID` （视图多语言）

### 286. `T_META_OBJECTTYPE_E` — T_META_OBJECTTYPE_E(业务对象扩展表)

- 字段 **2** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 业务对象编码 | varchar(36) | 36 | ✓ | PK; FK→T_META_OBJECTTYPE.FID |
| 2 | FSEQ | 显示顺序 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_OBJECTTYPE_E.FID` → `T_META_OBJECTTYPE.FID` （Reference_113）

### 287. `T_META_OBJECTTYPE_L` — t_meta_objecttype_l(业务对象多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 业务对象编码 | varchar(36) | 36 | ✓ | PK; FK→T_META_OBJECTTYPE.FID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 |  |  |
| 5 | FKernelXmlLang | 通用版本多语言xml | xml | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_OBJECTTYPE_L.FID` → `T_META_OBJECTTYPE.FID` （业务对象多语言）

### 288. `T_META_SUBSYSTEM_L` — t_meta_subsystem_l(子系统多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 子系统编码 | varchar(36) | 36 | ✓ | PK; FK→T_META_SUBSYSTEM.FID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_SUBSYSTEM_L.FID` → `T_META_SUBSYSTEM.FID` （子系统多语言）

### 289. `T_META_TOPCLASS_L` — t_meta_topclass_l(子系统分组多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FTOPCLASSID | 子系统分组编码 | varchar(36) | 36 | ✓ | FK→T_META_TOPCLASS.FTOPCLASSID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 5 | FTOOLTIPS | 提示 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_TOPCLASS_L.FTOPCLASSID` → `T_META_TOPCLASS.FTOPCLASSID` （子系统分组多语言）

### 290. `T_META_WRITEBACKFIELD` — T_META_WRITEBACKFIELD(单据追踪回写字段)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFIELDID | 回写字段内部 | varchar(36) | 36 | ✓ |  |
| 2 | FTABLEID | 回写表内码 | int | - | ✓ | FK→T_META_TRACKERBILLTABLE.FTABLEID |
| 3 | FTRACKERID | 状态追踪Id | varchar(36) | 36 |  |  |
| 4 | FSTATEKEY | 回写状态 | varchar(36) | 36 |  |  |
| 5 | FFIELDNAME | 回写字段 | varchar(36) | 36 |  |  |
| 6 | FBACKFLAG | 回写标志 | char(1) | 1 |  |  |
| 7 | FUNITFIELDNAME | 回写字段对应的计量单位 | varchar(36) | 36 | ✓ |  |
| 8 | FBASEUNITFIELDNAME | 物料基本单位字段 | varchar(36) | 36 | ✓ |  |
| 9 | FMATERIALFIELDNAME | 物料字段 | varchar(36) | 36 | ✓ |  |
| 10 | FFIELDTYPE | 回写字段类型 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_META_WRITEBACKFIELD.FTABLEID` → `T_META_TRACKERBILLTABLE.FTABLEID` （Reference_27）

### 291. `T_MOB_CHARTDATAENTRY_TEST` — T_MOB_CHARTDATAENTRY_TEST(移动图表测试数据明细)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FXVALUE | X轴数据 | nvarchar(50) | 50 | ✓ |  |
| 4 | FYVALUE | Y轴数据 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MOB_CHARTDATAENTRY_TEST.?` → `T_MOB_CHARTDATA_TEST.FID` （Reference_33）

### 292. `T_MOB_CloudLightApp_L` — T_MOB_CloudLightApp_L(金蝶云移动轻应用多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 轻应用内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FREMARK | 简介 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MOB_CloudLightApp_L.?` → `T_MOB_CloudLightApp.FID` （Reference_130）

### 293. `T_MOB_DDAppInfo` — T_MOB_DDAppInfo(钉钉微应用信息)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录内码 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK; FK→T_MOB_DDCorpInfo.FID |
| 3 | FAPPNAME | 应用名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FAGENTID | FAGENTID | nvarchar(100) | 100 | ✓ |  |
| 5 | FAPPKEY | AppKey | nvarchar(100) | 100 | ✓ |  |
| 6 | FAPPSECRET | AppSecret | nvarchar(100) | 100 | ✓ |  |
| 7 | FCLOUDAPPID | 金蝶云轻应用 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MOB_DDAppInfo.FID` → `T_MOB_DDCorpInfo.FID` （Reference_129）

### 294. `T_MOB_IntegrationAppInfo` — T_MOB_IntegrationAppInfo(轻应用应用信息)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录内码 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK; FK→T_MOB_IntegrationInfo.FCorpID |
| 3 | FAPPID | 应用Id | nvarchar(100) | 100 | ✓ |  |
| 4 | FAPPNAME | 应用名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FCLOUDAPPID | 金蝶云轻应用 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MOB_IntegrationAppInfo.FID` → `T_MOB_IntegrationInfo.FCorpID` （Reference_136）

### 295. `T_MOB_TmpList_L` — T_MOB_TmpList_L(移动向导模板多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 模板内码 | varchar(36) | 36 | ✓ | PK; FK→T_MOB_TmpList.FID |
| 3 | FLOCALEID | 多语言内码 | int | - | ✓ |  |
| 4 | FOBJECTTYPENAME | 模板名称 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MOB_TmpList_L.FID` → `T_MOB_TmpList.FID` （向导模板关系）

### 296. `T_MOB_TmpType_L` — T_MOB_TmpType_L(移动向导模板分组多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 模板分组内码 | varchar(36) | 36 | ✓ | PK; FK→T_MOB_TmpType.FID |
| 3 | FLOCALEID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MOB_TmpType_L.FID` → `T_MOB_TmpType.FID` （模板分组内码）

### 297. `T_Meta_StorageService_L` — T_Meta_StorageService_L(云存储配置信息多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 注册插件编码 | int | - | ✓ | PK; FK→T_Meta_StorageService.FID |
| 3 | FLOCALEID | 语言 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_Meta_StorageService_L.FID` → `T_Meta_StorageService.FID` （Reference_37）

### 298. `T_ORG_ACCOUNTSYSTEM_L` — t_org_accountsystem_l(会计核算体系多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FACCTSYSTEMID | 会计核算体系内码 | int | - | ✓ | FK→T_ORG_ACCOUNTSYSTEM.FACCTSYSTEMID |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ORG_ACCOUNTSYSTEM_L.FACCTSYSTEMID` → `T_ORG_ACCOUNTSYSTEM.FACCTSYSTEMID` （会计核算体系多语言）

### 299. `T_ORG_BDCTRLPROPENTRY` — t_org_bdctrlpropentry(基础资料控制策略之属性定义)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPROPENTRYID | 属性子分录内码 | varchar(36) | 36 | ✓ |  |
| 2 | FTARGETORGENTRYID | 目的组织的分录内码 | varchar(36) | 36 | ✓ | FK→T_ORG_BDCTRLTORGENTRY.FTARGETORGENTRYID |
| 3 | FKEY | 属性key值 | varchar(30) | 30 | ✓ |  |
| 4 | FCONTROLTYPEID | 控制策略 | int | - | ✓ |  |
| 5 | FDEFAULTVALUE | 默认值 | nvarchar(255) | 255 | ✓ |  |
| 6 | FLOCKED | 锁定 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ORG_BDCTRLPROPENTRY.FTARGETORGENTRYID` → `T_ORG_BDCTRLTORGENTRY.FTARGETORGENTRYID` （基础控制策略属性定义）

### 300. `T_ORG_BIZRELATIONENTRY` — t_org_bizrelationentry(组织业务关系之表体)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBIZRELATIONID | 组织业务关系内码 | int | - | ✓ | FK→T_ORG_BIZRELATION.FBIZRELATIONID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FORGID | 来源组织内码 | int | - | ✓ |  |
| 4 | FRELATIONORGID | 目标组织内码 | int | - | ✓ |  |
| 5 | FISDEFAULT | 默认目标组织 | char(1) | 1 | ✓ |  |
| 6 | FENTRYFORBIDSTATUS | 明细禁用状态 | char(1) | 1 | ✓ |  |
| 7 | FENTRYFORBIDORID | 明细禁用人 | int | - | ✓ |  |
| 8 | FENTRYFORBIDDATE | 明细禁用日期 | datetime | - |  |  |
| 9 | FENTRYSTATUS | 明细状态 | char(1) | 1 | ✓ |  |
| 10 | FISDEFAULTSORG | 默认源组织 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ORG_BIZRELATIONENTRY.FBIZRELATIONID` → `T_ORG_BIZRELATION.FBIZRELATIONID` （组织业务关系）

### 301. `T_ORG_BRTYPE_L` — t_org_brtype_l(组织业务类型多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FBRTYPEID | 组织业务类型内码 | int | - | ✓ | FK→T_ORG_BRTYPE.FBRTYPEID |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ORG_BRTYPE_L.FBRTYPEID` → `T_ORG_BRTYPE.FBRTYPEID` （组织业务关系多语言）

### 302. `T_ORG_ORGBODYFORM_L` — t_org_orgbodyform_l(组织形态多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FORGFORMID | 组织形态内码 | int | - | ✓ | FK→T_ORG_ORGBODYFORM.FORGFORMID |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ORG_ORGBODYFORM_L.FORGFORMID` → `T_ORG_ORGBODYFORM.FORGFORMID` （组织形态多语言）

### 303. `T_SEC_DATARULEGROUPDETAIL` — T_SEC_DATARULEGROUPDETAIL(分组数据规则分组Id明细)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 明细分录主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 3 | FGROUPID | 分组ID | bigint | - | ✓ | FK→T_SEC_DATARULEGROUPDATA.FID |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SEC_DATARULEGROUPDETAIL.FGROUPID` → `T_SEC_DATARULEGROUPDATA.FID` （Reference_SEC_GRUOPDETAIL_FID）

### 304. `T_SEC_PASSWORDHISTORY` — T_SEC_PASSWORDHISTORY(用户密码历史记录)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FHISTORYID | 历史记录内码 | varchar(36) | 36 | ✓ |  |
| 2 | FUSERID | 用户内码 | int | - | ✓ | FK→T_SEC_USER.FUSERID |
| 3 | FPASSWORD | 用户密码 | varchar(50) | 50 | ✓ |  |
| 4 | FCREATEDATE | 使用日期 | datetime | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SEC_PASSWORDHISTORY.FUSERID` → `T_SEC_USER.FUSERID` （用户历史密码记录）

### 305. `T_SEC_PERMISSIONITEM_L` — T_SEC_PERMISSIONITEM_L(功能权限项多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FITEMID | 权限项内码 | varchar(36) | 36 | ✓ | FK→T_SEC_PERMISSIONITEM.FITEMID |
| 3 | FLOCALEID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SEC_PERMISSIONITEM_L.FITEMID` → `T_SEC_PERMISSIONITEM.FITEMID` （功能权限项多语言）

### 306. `T_SEC_PERMISSIONOBJECT_L` — T_SEC_PERMISSIONOBJECT_L(功能权限对象多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | fitemid | 权限对象内码 | varchar(36) | 36 | ✓ | FK→T_SEC_PERMISSIONOBJECT.fitemid |
| 3 | FLOCALEID | 语言标识内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SEC_PERMISSIONOBJECT_L.fitemid` → `T_SEC_PERMISSIONOBJECT.fitemid` （功能权限对象多语言）

### 307. `T_SEC_ROLEORG` — T_SEC_ROLEORG(角色组织关系)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTITYID | 分录内码 | int | - | ✓ |  |
| 2 | FROLEID | 角色内码 | int | - | ✓ | FK→T_SEC_ROLE.FROLEID |
| 3 | FORGID | 组织内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SEC_ROLEORG.FROLEID` → `T_SEC_ROLE.FROLEID` （角色对应多组织）

### 308. `T_SEC_ROLE_L` — T_SEC_ROLE_L(角色多语言）

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fpkid | 内码 | int | - | ✓ |  |
| 2 | froleid | 角色内码 | int | - | ✓ | FK→T_SEC_ROLE.FROLEID |
| 3 | flocaleid | 多语言内码 | int | - | ✓ |  |
| 4 | fname | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SEC_ROLE_L.froleid` → `T_SEC_ROLE.FROLEID` （Reference_22）

### 309. `T_SEC_TIMELIMITRULE_L` — T_SEC_TIMELIMITRULE_L(用户时效规则多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FRULEID | 规则内码 | int | - | ✓ | FK→T_SEC_TIMELIMITRULE.FRULEID |
| 3 | FLOCALEID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SEC_TIMELIMITRULE_L.FRULEID` → `T_SEC_TIMELIMITRULE.FRULEID` （时效规则多语言）

### 310. `T_SEC_USERGROUP_L` — T_SEC_USERGROUP_L(用户分组多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fpkid | 内码 | int | - | ✓ |  |
| 2 | fid | 分组内码 | int | - | ✓ | FK→T_SEC_USERGROUP.FID |
| 3 | flocaleid | 多语言内码 | int | - | ✓ |  |
| 4 | fname | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SEC_USERGROUP_L.fid` → `T_SEC_USERGROUP.FID` （Reference_21）

### 311. `T_WF_ACTINSTHIS_L` — T_WF_ACTINSTHIS_L(节点实例多语言_历史)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FACTINSTID | 节点实例内码 | varchar(36) | 36 | ✓ | FK→T_WF_ACTINSTHIS.FACTINSTID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FACTNAME | 节点名称 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_ACTINSTHIS_L.FACTINSTID` → `T_WF_ACTINSTHIS.FACTINSTID` （Reference_56）

### 312. `T_WF_ACTINST_L` — T_WF_ACTINST_L(节点实例多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FACTINSTID | 节点实例内码 | varchar(36) | 36 | ✓ | FK→T_WF_ACTINST.FACTINSTID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FACTNAME | 节点名称 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_ACTINST_L.FACTINSTID` → `T_WF_ACTINST.FACTINSTID` （Reference_56）

### 313. `T_WF_ACTIONEVENTLOG` — T_WF_ACTIONEVENTLOG(动作执行记录)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACTIONLOGID | 动作执行记录内码 | varchar(36) | 36 | ✓ |  |
| 2 | FACTINSTID | 节点实例内码 | varchar(36) | 36 | ✓ | FK→T_WF_ACTINST.FACTINSTID |
| 3 | FACTIONEVENTID | 动作定义内码 | int | - | ✓ |  |
| 4 | FEXECUTEDTIME | 执行时间 | datetime | - |  |  |
| 5 | FEXECUTELOG | 执行日志 | ntext | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_ACTIONEVENTLOG.FACTINSTID` → `T_WF_ACTINST.FACTINSTID` （Reference_57）

### 314. `T_WF_ACTIONEVENTLOGHIS` — T_WF_ACTIONEVENTLOGHIS(动作执行记录_历史)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACTIONLOGID | 动作执行记录内码 | varchar(36) | 36 | ✓ |  |
| 2 | FACTINSTID | 节点实例内码 | varchar(36) | 36 | ✓ | FK→T_WF_ACTINSTHIS.FACTINSTID |
| 3 | FACTIONEVENTID | 动作定义内码 | int | - | ✓ |  |
| 4 | FEXECUTEDTIME | 执行时间 | datetime | - |  |  |
| 5 | FEXECUTELOG | 执行日志 | ntext | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_ACTIONEVENTLOGHIS.FACTINSTID` → `T_WF_ACTINSTHIS.FACTINSTID` （Reference_57）

### 315. `T_WF_APPROVALASSIGNHIS_L` — T_WF_APPROVALASSIGNHIS_L(审批策略多语言_历史)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FAPPROVALASSIGNID | 审批任务内码 | varchar(36) | 36 | ✓ | FK→T_WF_APPROVALASSIGNHIS.FAPPROVALASSIGNID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FRESULTNAME | 审批结果 | nvarchar(100) | 100 |  |  |
| 5 | FOperationName | 执行的操作 | nvarchar(100) | 100 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_APPROVALASSIGNHIS_L.FAPPROVALASSIGNID` → `T_WF_APPROVALASSIGNHIS.FAPPROVALASSIGNID` （Reference_24）

### 316. `T_WF_APPROVALASSIGN_L` — T_WF_APPROVALASSIGN_L(审批策略多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FAPPROVALASSIGNID | 审批任务内码 | varchar(36) | 36 | ✓ | FK→T_WF_APPROVALASSIGN.FAPPROVALASSIGNID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FRESULTNAME | 审批结果 | nvarchar(100) | 100 |  |  |
| 5 | FOperationName | 执行的操作 | nvarchar(100) | 100 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_APPROVALASSIGN_L.FAPPROVALASSIGNID` → `T_WF_APPROVALASSIGN.FAPPROVALASSIGNID` （Reference_24）

### 317. `T_WF_APPROVALITEMHIS_L` — T_WF_APPROVALITEMHIS_L(审批任务处理明细多语言_历史)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FAPPROVALITEMID | 待办任务处理明细内码 | varchar(36) | 36 | ✓ | FK→T_WF_APPROVALITEMHIS.FAPPROVALITEMID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FRESULTNAME | 审批结果 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_APPROVALITEMHIS_L.FAPPROVALITEMID` → `T_WF_APPROVALITEMHIS.FAPPROVALITEMID` （Reference_23）

### 318. `T_WF_APPROVALITEM_L` — T_WF_APPROVALITEM_L(审批任务处理明细多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FAPPROVALITEMID | 待办任务处理明细内码 | varchar(36) | 36 | ✓ | FK→T_WF_APPROVALITEM.FAPPROVALITEMID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FRESULTNAME | 审批结果 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_APPROVALITEM_L.FAPPROVALITEMID` → `T_WF_APPROVALITEM.FAPPROVALITEMID` （Reference_23）

### 319. `T_WF_ASSIGNHIS_L` — T_WF_ASSIGNHIS_L(待办任务多语言_历史)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FASSIGNID | 待办任务内码 | varchar(36) | 36 | ✓ | FK→T_WF_ASSIGNHIS.FASSIGNID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FACTIVITYNAME | 节点名称 | nvarchar(100) | 100 |  |  |
| 5 | FASSIGNNAME | 动作名称 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_ASSIGNHIS_L.FASSIGNID` → `T_WF_ASSIGNHIS.FASSIGNID` （Reference_19）

### 320. `T_WF_ASSIGN_L` — T_WF_ASSIGN_L(待办任务多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FASSIGNID | 待办任务内码 | varchar(36) | 36 | ✓ | FK→T_WF_ASSIGN.FASSIGNID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FACTIVITYNAME | 节点名称 | nvarchar(100) | 100 |  |  |
| 5 | FASSIGNNAME | 动作名称 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_ASSIGN_L.FASSIGNID` → `T_WF_ASSIGN.FASSIGNID` （Reference_19）

### 321. `T_WF_CALENDARDATA` — T_WF_CALENDARDATA（工作流日历明细）

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 主键 | int | - | ✓ |  |
| 2 | FID | 所属日历 | int | - | ✓ | PK; FK→T_WF_CALENDAR.FID |
| 3 | FDay | 日期 | datetime | - | ✓ |  |
| 4 | FDateStyle | 日期类型 | char(1) | 1 | ✓ |  |
| 5 | FIsWorkTime | 是否工作日 | char(1) | 1 | ✓ |  |
| 6 | FWorkHours | 工作小时数 | decimal(10,2) | 10 | ✓ |  |
| 7 | FPeriodStart1 | 上午开始时间 | datetime | - | ✓ |  |
| 8 | FPeriodEnd1 | 上午结束时间 | datetime | - | ✓ |  |
| 9 | FPeriodStart2 | 下午开始时间 | datetime | - | ✓ |  |
| 10 | FPeriodEnd2 | 下午结束时间 | datetime | - | ✓ |  |
| 11 | FSeq | 序号 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_CALENDARDATA.FID` → `T_WF_CALENDAR.FID` （Reference_111）

### 322. `T_WF_CALENDARMAP` — T_WF_CALENDARMAP（日历对象关系）

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMapID | 主键 | int | - | ✓ |  |
| 2 | FID | 日历 | int | - | ✓ | PK; FK→T_WF_CALENDAR.FID |
| 3 | FOrgId | 组织 | int | - | ✓ |  |
| 4 | FDeptId | 部门 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_CALENDARMAP.FID` → `T_WF_CALENDAR.FID` （Reference_110）

### 323. `T_WF_CALENDAR_L` — T_WF_CALENDAR_L(工作流日历多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 外键 | int | - | ✓ | PK; FK→T_WF_CALENDAR.FID |
| 3 | FLocaleId | 语言 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDescription | 描述 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_CALENDAR_L.FID` → `T_WF_CALENDAR.FID` （Reference_104）

### 324. `T_WF_ConditionType_L` — T_WF_ConditionType_L(自定义条件类型)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 外键 | int | - | ✓ | PK; FK→T_WF_ConditionType.FID |
| 3 | FLocaleId | 语言 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDescription | 描述 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_ConditionType_L.FID` → `T_WF_ConditionType.FID` （Reference_104）

### 325. `T_WF_DEFVERSION_L` — T_WF_DEFVERSION_L(工作流定义多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FVERSIONID | 流程定义版本内码 | varchar(36) | 36 | ✓ | FK→T_WF_DEFVERSION.FVERSIONID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_DEFVERSION_L.FVERSIONID` → `T_WF_DEFVERSION.FVERSIONID` （工作流版本－多语言）

### 326. `T_WF_ENTRUSTRECEIVER` — T_WF_ENTRUSTRECEIVER(委托任务接收人)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRUSTRECEIVERID | 内码 | int | - | ✓ |  |
| 2 | FID | 接收人表记录内码 | varchar(36) | 36 | ✓ | PK; FK→T_WF_RECEIVER.FID |
| 3 | FRECEIVERID | 接收人用户内码 | int | - | ✓ |  |
| 4 | FENTRUSTRULEENTRYID | 委托规则明细内码 | int | - | ✓ |  |
| 5 | FENTRUSTRULEID | 委托规则内码 | int | - | ✓ |  |
| 6 | FCONSIGNOR | 委托人用户内码 | int | - | ✓ |  |
| 7 | FCONSIGNORPOSTID | 委托人岗位内码 | int | - | ✓ |  |
| 8 | FCONSIGNSTATUS | 委托状态 | smallint | - | ✓ |  |
| 9 | FCONSIGNTIME | 委托时间 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_ENTRUSTRECEIVER.FID` → `T_WF_RECEIVER.FID` （Reference_92）

### 327. `T_WF_ENTRUSTRECEIVERHIS` — T_WF_ENTRUSTRECEIVERHIS(委托任务接收人_历史)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRUSTRECEIVERID | 内码 | int | - | ✓ |  |
| 2 | FID | 接收人表记录内码 | varchar(36) | 36 | ✓ | PK; FK→T_WF_RECEIVERHIS.FID |
| 3 | FRECEIVERID | 接收人用户内码 | int | - | ✓ |  |
| 4 | FENTRUSTRULEENTRYID | 委托规则明细内码 | int | - | ✓ |  |
| 5 | FENTRUSTRULEID | 委托规则内码 | int | - | ✓ |  |
| 6 | FCONSIGNOR | 委托人用户内码 | int | - | ✓ |  |
| 7 | FCONSIGNORPOSTID | 委托人岗位内码 | int | - | ✓ |  |
| 8 | FCONSIGNSTATUS | 委托状态 | smallint | - | ✓ |  |
| 9 | FCONSIGNTIME | 委托时间 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_ENTRUSTRECEIVERHIS.FID` → `T_WF_RECEIVERHIS.FID` （Reference_91）

### 328. `T_WF_MultiApprovalDesc_L` — T_WF_MultiApprovalDesc_L(单据多级审核描述多语言表)

- 字段 **35** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FFormId | 业务对象 | varchar(36) | 36 | ✓ | FK→T_WF_MultiApprovalDesc.FFormId |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FTITLE0 | 发起人级次 | nvarchar(50) | 50 |  |  |
| 5 | FTITLE1 | 一级审批标题 | nvarchar(50) | 50 |  |  |
| 6 | FTITLE2 | 二级审批标题 | nvarchar(50) | 50 |  |  |
| 7 | FTITLE3 | 三级审批标题 | nvarchar(50) | 50 |  |  |
| 8 | FTITLE4 | 四级审批标题 | nvarchar(50) | 50 |  |  |
| 9 | FTITLE5 | 五级审批标题 | nvarchar(50) | 50 |  |  |
| 10 | FTITLE6 | 六级审批标题 | nvarchar(50) | 50 |  |  |
| 11 | FTITLE7 | 七级审批标题 | nvarchar(50) | 50 |  |  |
| 12 | FTITLE8 | 八级审批标题 | nvarchar(50) | 50 |  |  |
| 13 | FTITLE9 | 九级审批标题 | nvarchar(50) | 50 |  |  |
| 14 | FTITLE10 | 十级审批标题 | nvarchar(50) | 50 |  |  |
| 15 | FTITLE11 | 十一级审批标题 | nvarchar(50) | 50 |  |  |
| 16 | FTITLE12 | 十二级审批标题 | nvarchar(50) | 50 |  |  |
| 17 | FTITLE13 | 十三级审批标题 | nvarchar(50) | 50 |  |  |
| 18 | FTITLE14 | 十四级审批标题 | nvarchar(50) | 50 |  |  |
| 19 | FTITLE15 | 十五级审批标题 | nvarchar(50) | 50 |  |  |
| 20 | FTIMETITLE0 | 发起人级次时间标题 | nvarchar(50) | 50 |  |  |
| 21 | FTIMETITLE1 | 一级审批时间标题 | nvarchar(50) | 50 |  |  |
| 22 | FTIMETITLE2 | 二级审批时间标题 | nvarchar(50) | 50 |  |  |
| 23 | FTIMETITLE3 | 三级审批时间标题 | nvarchar(50) | 50 |  |  |
| 24 | FTIMETITLE4 | 四级审批时间标题 | nvarchar(50) | 50 |  |  |
| 25 | FTIMETITLE5 | 五级审批时间标题 | nvarchar(50) | 50 |  |  |
| 26 | FTIMETITLE6 | 六级审批时间标题 | nvarchar(50) | 50 |  |  |
| 27 | FTIMETITLE7 | 七级审批时间标题 | nvarchar(50) | 50 |  |  |
| 28 | FTIMETITLE8 | 八级审批时间标题 | nvarchar(50) | 50 |  |  |
| 29 | FTIMETITLE9 | 九级审批时间标题 | nvarchar(50) | 50 |  |  |
| 30 | FTIMETITLE10 | 十级审批时间标题 | nvarchar(50) | 50 |  |  |
| 31 | FTIMETITLE11 | 十一级审批时间标题 | nvarchar(50) | 50 |  |  |
| 32 | FTIMETITLE12 | 十二级审批时间标题 | nvarchar(50) | 50 |  |  |
| 33 | FTIMETITLE13 | 十三级审批时间标题 | nvarchar(50) | 50 |  |  |
| 34 | FTIMETITLE14 | 十四级审批时间标题 | nvarchar(50) | 50 |  |  |
| 35 | FTIMETITLE15 | 十五级审批时间标题 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_MultiApprovalDesc_L.FFormId` → `T_WF_MultiApprovalDesc.FFormId` （Reference_54）

### 329. `T_WF_OpinionInfo_L` — T_WF_OpinionInfo_L(审批意见多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 外键 | int | - | ✓ | PK; FK→T_WF_OpinionInfo.FID |
| 3 | FLocaleId | 语言 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDescription | 描述 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_OpinionInfo_L.FID` → `T_WF_OpinionInfo.FID` （Reference_104）

### 330. `T_WF_PARTICIPANTTYPE_L` — t_wf_ParticipantType_L(参与人类型多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 参与人类型内码 | varchar(36) | 36 | ✓ | PK; FK→t_wf_ParticipantType.FId |
| 3 | FLOCALEID | 语言类别 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 5 | FGROUP | 组别 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_PARTICIPANTTYPE_L.FID` → `t_wf_ParticipantType.FId` （Reference_76）

### 331. `T_WF_PASSROUNDMSG` — T_WF_PASSROUNDMSG（传阅消息）

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLinkId | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FRouteId | 传阅路线主键 | varchar(36) | 36 | ✓ | FK→T_WF_PASSROUNDENTRY.FRouteId |
| 3 | FMessageId | 消息主键 | varchar(36) | 36 | ✓ |  |
| 4 | FMsgType | 消息类别 | char(1) | 1 | ✓ |  |
| 5 | FTitle | 消息标题 | nvarchar(100) | 100 |  |  |
| 6 | FContent | 消息内容 | nvarchar(255) | 255 |  |  |
| 7 | FCreateTime | 发送时间 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_PASSROUNDMSG.FRouteId` → `T_WF_PASSROUNDENTRY.FRouteId` （Reference_79）

### 332. `T_WF_PROCDEF_L` — T_WF_PROCDEF_L(工作流定义多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FPROCDEFID | 流程定义内码 | varchar(36) | 36 | ✓ | FK→T_WF_PROCDEF.FPROCDEFID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FDISPLAYNAME | 名称 | nvarchar(255) | 255 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_PROCDEF_L.FPROCDEFID` → `T_WF_PROCDEF.FPROCDEFID` （工作流定义－多语言）

### 333. `T_WF_PROCESSTYPE_L` — T_WF_PROCESSTYPE_L(流程分类多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 流程分类内码 | int | - | ✓ | PK; FK→T_WF_PROCESSTYPE.FID |
| 3 | FLOCALEID | 语言类别 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_PROCESSTYPE_L.FID` → `T_WF_PROCESSTYPE.FID` （Reference_30）

### 334. `T_WF_RECEIVERPOST` — T_WF_RECEIVERPOST(待办任务接收人岗位)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailId | 明细内码 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 接收人内码 | varchar(36) | 36 | ✓ | PK; FK→T_WF_RECEIVER.FID |
| 3 | FRECEIVERPOSTID | 接收人岗位 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_RECEIVERPOST.FID` → `T_WF_RECEIVER.FID` （Reference_75）

### 335. `T_WF_TEMPLATEDEPARTMENT` — T_WF_TEMPLATEDEPARTMENT(流程部门维度权限)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTmpDptId | 流程部门维度Id | int | - | ✓ |  |
| 2 | FTmpId | 流程模板Id | int | - |  | FK→t_wf_template.ftmpid |
| 3 | FDptId | 部门Id | int | - | ✓ |  |
| 4 | FIsIncludeSub | 是否包含下级部门 | char(1) | 1 |  |  |
| 5 | FLatitude | 维度 | char(1) | 1 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_TEMPLATEDEPARTMENT.FTmpId` → `t_wf_template.ftmpid` （Reference_60）

### 336. `T_WF_TEMPLATEORG` — T_WF_TEMPLATEORG(流程组织维度权限）

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTmpOrgId | 流程组织权限维度Id | int | - | ✓ |  |
| 2 | FTmpId | 模板Id | int | - |  | FK→t_wf_template.ftmpid |
| 3 | FOrgId | 组织Id | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_TEMPLATEORG.FTmpId` → `t_wf_template.ftmpid` （Reference_55）

### 337. `T_WF_TEMPLATEPOST` — T_WF_TEMPLATEPOST(流程岗位维度权限）

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTmpPosetId | 流程岗位维度Id | int | - | ✓ |  |
| 2 | FTmpId | 流程模板Id | int | - |  | FK→t_wf_template.ftmpid |
| 3 | FPostId | 岗位Id | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_TEMPLATEPOST.FTmpId` → `t_wf_template.ftmpid` （Reference_59）

### 338. `T_WF_TEMPLATEROLE` — T_WF_TEMPLATEROLE(流程角色维度权限)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTmpRoleID | 流程角色权限维度Id | int | - | ✓ |  |
| 2 | FTmpId | 流程模板id | int | - |  | FK→t_wf_template.ftmpid |
| 3 | FRoleId | 角色id | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_TEMPLATEROLE.FTmpId` → `t_wf_template.ftmpid` （Reference_58）

### 339. `T_WF_TEMPLATESTAFF` — T_WF_TEMPLATESTAFF(流程员工维度权限

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTmpStaffId | 流程员工维度Id | int | - | ✓ |  |
| 2 | FTmpId | 流程模板Id | int | - | ✓ | FK→t_wf_template.ftmpid |
| 3 | FStaffId | 员工Id | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_TEMPLATESTAFF.FTmpId` → `t_wf_template.ftmpid` （Reference_61）

### 340. `T_WF_TEMPLATEUSER` — T_WF_TEMPLATEUSER(流程用户维度权限）

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTmpUserId | 流程用户权限维度Id | int | - | ✓ |  |
| 2 | FTmpId | 模板Id | int | - |  | FK→t_wf_template.ftmpid |
| 3 | FUserId | 用户Id | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_TEMPLATEUSER.FTmpId` → `t_wf_template.ftmpid` （Reference_53）

### 341. `T_WF_TESTACTINST_L` — T_WF_TESTACTINST_L(节点实例多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FACTINSTID | 节点实例内码 | varchar(36) | 36 | ✓ | FK→T_WF_TESTACTINST.FACTINSTID |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FACTNAME | 节点名称 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_TESTACTINST_L.FACTINSTID` → `T_WF_TESTACTINST.FACTINSTID` （Reference_66）

### 342. `T_WF_TESTACTIONEVENTLOG` — T_WF_TESTACTIONEVENTLOG(动作执行记录)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACTIONLOGID | 动作执行记录内码 | varchar(36) | 36 | ✓ |  |
| 2 | FACTINSTID | 节点实例内码 | varchar(36) | 36 | ✓ | FK→T_WF_TESTACTINST.FACTINSTID |
| 3 | FACTIONEVENTID | 动作定义内码 | int | - | ✓ |  |
| 4 | FEXECUTEDTIME | 执行时间 | datetime | - |  |  |
| 5 | FEXECUTELOG | 执行日志 | ntext | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_WF_TESTACTIONEVENTLOG.FACTINSTID` → `T_WF_TESTACTINST.FACTINSTID` （Reference_67）

### 343. `t_ASC_DistLogAssign` — t_ASC_DistLogAssign （任务分配详情）

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 主键 | int | - | ✓ |  |
| 2 | FId | 外键 | int | - | ✓ | FK→t_ASC_DistLog.FId |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FASCAssignId | 共享池任务内码 | int | - | ✓ |  |
| 5 | FDistRuleId | 采用的分配规则 | int | - | ✓ |  |
| 6 | FUserId | 分配的用户 | int | - | ✓ |  |
| 7 | FDescription | 日志 | nvarchar(1000) | 1000 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_ASC_DistLogAssign.FId` → `t_ASC_DistLog.FId` （Reference_106）

### 344. `t_BF_ProcessType_L` — t_bf_ProcessType_L(业务流程分类多语言表) --- 作废

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 流程分类内码 | int | - |  | PK |
| 3 | FLocaleId | 语言类别 | int | - |  |  |
| 4 | FName | 名称 | nvarchar(100) | 100 |  |  |
| 5 | FDescription | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_BF_ProcessType_L.?` → `t_bf_processtype.FId` （Reference_6）

### 345. `t_KDS_Rpt_l` — t_KDS_Rpt_l(电子表格主表多语言表)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKId | 多语言主键 | varchar(36) | 36 | ✓ |  |
| 2 | FRptID | 报表内码 | varchar(36) | 36 | ✓ | FK→t_KDS_Rpt.FRptID |
| 3 | FLocaleId | 语言标示 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_KDS_Rpt_l.FRptID` → `t_KDS_Rpt.FRptID` （Rpt_REF_L）

### 346. `t_Kds_ItemInSampleEntry` — t_Kds_ItemInSampleEntry(报表模板项目关系)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 明细分录内码 | int | - | ✓ |  |
| 2 | FID | 关系内码 | int | - | ✓ | PK; FK→t_Kds_ItemInSample.FID |
| 3 | FRptItemID | 报表项目内码 | int | - | ✓ |  |
| 4 | FItemDataTypeID | 项目数据类型内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_Kds_ItemInSampleEntry.FID` → `t_Kds_ItemInSample.FID` （ItemInSamle_REF_Entry）

### 347. `t_Kds_ItemRelaAllocateEntry` — t_Kds_ItemRelaAllocateEntry（表间勾稽关系分配明细表）

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 勾稽关系分配分录内码 | int | - | ✓ |  |
| 2 | FId | 勾稽关系分配内码 | int | - | ✓ | FK→t_Kds_ItemRelationAllocate.FId |
| 3 | FRelationId | 勾稽关系内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_Kds_ItemRelaAllocateEntry.FId` → `t_Kds_ItemRelationAllocate.FId` （ItemRelationAllocate_REF_Entry）

### 348. `t_Kds_RptItemDataEntry` — t_Kds_RptItemDataEntry(项目数据明细表)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDataEntryID | 明细分录内码 | int | - | ✓ |  |
| 2 | FItemDataID | 项目数据内码 | int | - | ✓ | FK→t_Kds_RptItemData.FItemDataID |
| 3 | FRptItemID | 报表项目内码 | int | - | ✓ |  |
| 4 | FItemDataTypeID | 项目数据类型内码 | int | - | ✓ |  |
| 5 | FYear | 年度 | int | - | ✓ |  |
| 6 | FPeriod | 期间 | int | - | ✓ |  |
| 7 | FFuncFormula | 函数公式 | nvarchar(255) | 255 | ✓ |  |
| 8 | FAmount | 数值 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_Kds_RptItemDataEntry.FItemDataID` → `t_Kds_RptItemData.FItemDataID` （RptItemData_REF_Entry）

### 349. `t_Kds_RptUsedFunc_l` — t_Kds_RptUsedFunc_l(常用函数多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKId | 多语言主键 | int | - | ✓ |  |
| 2 | FId | 常用函数表内码 | int | - | ✓ | FK→t_Kds_RptUsedFunc.FId |
| 3 | FLocaleId | 语言标示 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_Kds_RptUsedFunc_l.FId` → `t_Kds_RptUsedFunc.FId` （RptUsedFunc_REF_L）

### 350. `t_WF_BusinessService_L` — t_WF_BusinessService_L(工作流服务多语言表

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 唯一标识 | int | - | ✓ |  |
| 2 | FID | 服务内码ID | int | - |  | PK; FK→t_WF_BusinessService.FID |
| 3 | FLocaleID | 时区 | int | - |  |  |
| 4 | FName | 服务名称 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_WF_BusinessService_L.FID` → `t_WF_BusinessService.FID` （Reference_62）

### 351. `t_bas_MobileUserFunction` — t_bas_MobileUserFunctionr(移动主控台用户常用功能表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 用户常用功能内码 | int | - | ✓ | PK |
| 2 | FFUNCTIONID | 功能内码 | varchar(36) | 36 | ✓ | FK→T_BAS_MOBILECONSOLE.FID |
| 3 | FUSERID | 用户内码 | int | - | ✓ |  |
| 4 | FSEQ | 顺序 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_bas_MobileUserFunction.FFUNCTIONID` → `T_BAS_MOBILECONSOLE.FID` （Reference_5）

### 352. `t_kds_RptItemRelation_l` — t_kds_RptItemRelation_l（报表项目间勾稽关系多语言表）

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKId | 多语言主键 | int | - | ✓ |  |
| 2 | FRelationId | 勾稽关系内码 | int | - | ✓ | FK→t_kds_RptItemRelation.FRelationID |
| 3 | FLocaleId | 语言标示 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDescription | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_kds_RptItemRelation_l.FRelationId` → `t_kds_RptItemRelation.FRelationID` （RptItemRelation_REF_L）

### 353. `t_kds_rptVerifyFunc_l` — t_kds_rptVerifyFunc_l(表内公式审核多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 表内公式审核内码 | int | - | ✓ | PK; FK→t_kds_rptVerifyFunc.FID |
| 3 | flocaleid | 语言标示 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FMessage | 消息 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_kds_rptVerifyFunc_l.FID` → `t_kds_rptVerifyFunc.FID` （RptVerifyFunc_REF_L）

### 354. `t_mdl_filtercondition_l` — t_mdl_filtercondition_l(过滤比较符号集多语言)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 编码 | int | - | ✓ | PK; FK→T_MDL_FILTERCONDITION.FID |
| 3 | FLocaleID | 语言 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(50) | 50 |  |  |
| 5 | FDataSource | 可选数据 | nvarchar(1000) | 1000 |  |  |
| 6 | FToolTip | 录入提示 | nvarchar(200) | 200 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_mdl_filtercondition_l.FID` → `T_MDL_FILTERCONDITION.FID` （过滤比较符号集多语言）

### 355. `t_mdl_formbusiness_l` — t_mdl_formbusiness_l(可选表单服务多语言)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FActionID | 表单服务编码 | int | - | ✓ | FK→t_mdl_formbusiness.FActionID |
| 3 | FLocaleID | 语言 | int | - | ✓ |  |
| 4 | FDesc | 描述 | nvarchar(255) | 255 |  |  |
| 5 | FSyntax | 语法说明 | nvarchar(255) | 255 |  |  |
| 6 | FParameter | 参数说明 | nvarchar(1000) | 1000 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_mdl_formbusiness_l.FActionID` → `t_mdl_formbusiness.FActionID` （可选表单服务多语言）

### 356. `t_mdl_formbusinessparams_l` — t_mdl_formbusinessparams_l(可选表单服务参数多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FParamID | 参数编码 | int | - | ✓ | FK→T_MDL_FORMBUSINESSPARAMS.FParamID |
| 3 | FLocaleID | 语言 | int | - | ✓ |  |
| 4 | FDesc | 描述 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_mdl_formbusinessparams_l.FParamID` → `T_MDL_FORMBUSINESSPARAMS.FParamID` （表单服务参数多语言）

### 357. `t_mdl_formoperationtype_l` — t_mdl_formoperationtype_l(可选操作多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 表单操作编码 | int | - | ✓ | PK; FK→T_MDL_FORMOPERATIONTYPE.FID |
| 3 | FLocaleID | 语言 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_mdl_formoperationtype_l.FID` → `T_MDL_FORMOPERATIONTYPE.FID` （可选表单操作多语言）

### 358. `t_mdl_imageresource_l` — t_mdl_imageresource_l(图片资源多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FKey | 图片标示 | varchar(30) | 30 | ✓ | FK→T_MDL_IMAGERESOURCE.FKEY |
| 3 | FLocaleID | 语言 | int | - | ✓ |  |
| 4 | FDescription | 描述 | nvarchar(100) | 100 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_mdl_imageresource_l.FKey` → `T_MDL_IMAGERESOURCE.FKEY` （图片资源多语言）

### 359. `t_org_affiliation_l` — t_org_affiliation_l(组织隶属关系多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FAFFILIATIONID | 组织隶属关系内码 | int | - | ✓ | FK→T_ORG_AFFILIATION.FAFFILIATIONID |
| 3 | FLOCALEID | 语言id | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_org_affiliation_l.FAFFILIATIONID` → `T_ORG_AFFILIATION.FAFFILIATIONID` （组织隶属关系多语言）

### 360. `t_org_affiliationentry` — t_org_affiliationentry(组织隶属关系明细)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAFFILIATIONID | 组织隶属关系内码 | int | - | ✓ | FK→T_ORG_AFFILIATION.FAFFILIATIONID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FPARENTORGID | 上级组织内码 | int | - | ✓ |  |
| 4 | FORGID | 组织内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_org_affiliationentry.FAFFILIATIONID` → `T_ORG_AFFILIATION.FAFFILIATIONID` （组织隶属关系明细）

### 361. `t_org_organizations_l` — t_org_organizations_l(组织机构多语言)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FORGID | 组织内码 | int | - | ✓ | FK→t_org_organizations.FORGID |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 6 | FADDRESS | 地址 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_org_organizations_l.FORGID` → `t_org_organizations.FORGID` （组织机构多语言）

### 362. `t_org_orgfunc_l` — t_org_orgfunc_l(组织职能多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FORGFUNCID | 组织职能内码 | int | - | ✓ | FK→T_ORG_ORGFUNC.FORGFUNCID |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_org_orgfunc_l.FORGFUNCID` → `T_ORG_ORGFUNC.FORGFUNCID` （组织职能多语言）

### 363. `t_wf_ActivityConfig` — t_wf_ActivityConfig(流程节点配置)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 模板节点明细ID | int | - | ✓ | PK |
| 2 | FTmpVerDetailID | 流程模板定制化ID | int | - | ✓ |  |
| 3 | FLayoutId | 视图Id | varchar(36) | 36 |  |  |
| 4 | FActivityID | 节点ID | varchar(30) | 30 | ✓ |  |
| 5 | FActivityConfig | 节点配置信息xml | xml | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_wf_ActivityConfig.?` → `t_WF_PrcCustomizedConfig.FTmpVerDetailID` （Reference_7）

### 364. `t_wf_Draft` — t_wf_Draft(草稿箱)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标识 | int | - | ✓ | PK |
| 2 | FTMPID | 流程配置内码 | int | - | ✓ |  |
| 3 | FPKVALUE | 单据内码 | varchar(36) | 36 | ✓ |  |
| 4 | FUSERID | 用户内码 | int | - | ✓ |  |
| 5 | FORGID | 组织内码 | int | - | ✓ |  |
| 6 | FCREATEDTIME | 创建时间 | datetime | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_wf_Draft.?` → `t_wf_template.ftmpid` （Reference_50）

### 365. `t_wf_MyFaverProcess` — t_wf_MyFaverProcess(收藏夹)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标识 | int | - | ✓ | PK |
| 2 | FTMPID | 流程配置内码 | int | - | ✓ |  |
| 3 | FUSERID | 用户 | int | - | ✓ |  |
| 4 | FORGID | 组织 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_wf_MyFaverProcess.?` → `t_wf_template.ftmpid` （Reference_51）

### 366. `t_wf_ServiceGroup_L` — t_wf_ServiceGroup_L(工作流服务分组多语言）

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 唯一标识 | int | - | ✓ |  |
| 2 | FGroupID | 分组内码 | int | - |  | FK→t_wf_ServiceGroup.FGroupID |
| 3 | FLocaleID | 时区 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_wf_ServiceGroup_L.FGroupID` → `t_wf_ServiceGroup.FGroupID` （Reference_64）

### 367. `t_wf_prclaunchconfig_l` — t_wf_prclaunchconfig_l(流程模板配置明细多于言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fpkid | 唯一标识 | int | - | ✓ |  |
| 2 | ftmpdetailid | 配置ID | int | - | ✓ | FK→t_wf_prclaunchconfig.ftmpdetailid |
| 3 | flocaleid | 时区 | int | - | ✓ |  |
| 4 | flaunchdes | 启动条件描述 | varchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_wf_prclaunchconfig_l.ftmpdetailid` → `t_wf_prclaunchconfig.ftmpdetailid` （Reference_43）

### 368. `t_wf_template_l` — t_wf_template_l(流程模板多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fpkid | 唯一标识 | int | - | ✓ |  |
| 2 | ftmpid | 模板ID | int | - | ✓ | FK→t_wf_template.ftmpid |
| 3 | flocaleid | 时区 | int | - | ✓ |  |
| 4 | fname | 模板名称 | varchar(255) | 255 |  |  |
| 5 | fdescription | 模板描述 | varchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_wf_template_l.ftmpid` → `t_wf_template.ftmpid` （Reference_47）

### 369. `t_wf_template_tvrelation` — t_wf_template_tvrelation(流程模板树型结构)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | ftmpid | 模板ID | int | - | ✓ | FK→t_wf_template.ftmpid |
| 2 | fleft | 左节点 | int | - |  |  |
| 3 | fright | 右节点 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_wf_template_tvrelation.ftmpid` → `t_wf_template.ftmpid` （Reference_48）

### 370. `t_wf_templatetype_l` — t_wf_templatetype_l(模板分类多于言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fpkid | 唯一标识ID | int | - | ✓ |  |
| 2 | fid | 分类ID | int | - | ✓ | FK→t_wf_templatetype.fid |
| 3 | flocaleid | 时区ID | int | - | ✓ |  |
| 4 | fname | 名称 | varchar(50) | 50 |  |  |
| 5 | fdescription | 描述 | varchar(500) | 500 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `t_wf_templatetype_l.fid` → `t_wf_templatetype.fid` （Reference_46）

### 371. `T_AMB_PROFITCENTER` — T_AMB_PROFITCENTER（自动生成方案利润中心）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 3 | FPROFITCENTERID | 利润中心ID | int | - | ✓ |  |

### 372. `T_ASC_ActInsttHis` — T_ASC_ActInstHis（影像节点实例）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FASCActInstId | 内码 | int | - | ✓ |  |
| 2 | FASCProcInstId | 影像流程实例 | int | - | ✓ |  |
| 3 | FStatus | 状态 | smallint | - | ✓ |  |
| 4 | FWakeupState | 唤醒所需影像状态 | smallint | - | ✓ |  |
| 5 | FActInstId | 工作流节点实例 | varchar(36) | 36 | ✓ |  |

### 373. `T_ASC_InterfaceLog` — T_ASC_InterfaceLog（接口调用日志）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 主键 | int | - | ✓ |  |
| 2 | FCreateDate | 创建时间 | datetime | - | ✓ |  |
| 3 | FUserId | 用户内码 | int | - | ✓ |  |
| 4 | FIsSuccess | 是否成功 | char(1) | 1 | ✓ |  |
| 5 | FInterfaceGroup | 接口分组 | smallint | - | ✓ |  |
| 6 | FInterfaceNumber | 接口标识 | nvarchar(100) | 100 | ✓ |  |
| 7 | FInterfaceName | 接口名称 | nvarchar(100) | 100 | ✓ |  |
| 8 | FInArg | 传入参数 | nvarchar(2000) | 2000 |  |  |
| 9 | FOutArg | 传出参数 | nvarchar(2000) | 2000 |  |  |
| 10 | FException | 异常信息 | nvarchar(2000) | 2000 |  |  |

### 374. `T_ASC_ProcInstHis` — T_ASC_ProcInstHis(影像流程实例)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FASCProcInstId | 内码 | int | - | ✓ |  |
| 2 | FState | 状态 | smallint | - | ✓ |  |
| 3 | FObjectTypeId | 对象类型内码 | varchar(36) | 36 | ✓ |  |
| 4 | FObjectKeyValue | 对象主键值 | varchar(36) | 36 | ✓ |  |
| 5 | FBillNo | 条码字符串 | varchar(36) | 36 | ✓ |  |
| 6 | FProcInstId | 工作流流程实例 | varchar(36) | 36 | ✓ |  |
| 7 | FCreateDate | 创建时间 | datetime | - |  |  |

### 375. `T_BAS_ALLOCATECYCLE` — T_BAS_ALLOCATECYCLE (分配周期)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 代码 | varchar(80) | 80 | ✓ |  |
| 3 | FUNIT | 执行周期单位 | char(1) | 1 |  |  |
| 4 | FEXECUTETIME | 执行时间 | datetime | - |  |  |
| 5 | FBEGINTIME | 开始时间 | datetime | - |  |  |
| 6 | FENDTIME | 结束日期 | datetime | - |  |  |
| 7 | FDURATION | 重复执行持续时间 | int | - |  |  |
| 8 | FREPEATINTERVAL | 重复执行间隔时间 | int | - |  |  |
| 9 | FISENDDATE | 选择结束日期 | char(1) | 1 |  |  |

### 376. `T_BAS_ALLOCATECYCLEFORDAY` — T_BAS_ALLOCATECYCLEFORDAY（分配周期以天为单位）

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDAILYID | 内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FREPEATINTERVAL | 间隔日期 | int | - |  |  |
| 4 | FINTERVALTIME | 时间周期 | datetime | - |  |  |
| 5 | FISEXECUTEONETIME | 每天执行频率 | char(1) | 1 |  |  |
| 6 | FBEGINTIMEBYDAY | 开始时间 | datetime | - |  |  |
| 7 | FENDTIMEBYDAY | 结束时间 | datetime | - |  |  |
| 8 | FHOUR | 间隔时间 | int | - |  |  |

### 377. `T_BAS_ALLOCATECYCLEFORMONTH` — T_BAS_ALLOCATECYCLEFORMONTH（分配周期以月为单位）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMONTHID | 内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FORDINALDAY | 间隔天数 | int | - |  |  |
| 4 | FMoonWeek | 周次 | char(1) | 1 |  |  |
| 5 | FORDINALWEEKDAY | 月次 | char(1) | 1 |  |  |
| 6 | FMONTHDATETYPE | 执行周期周次日期类型 | char(1) | 1 |  |  |
| 7 | FORDINALWEEK | 相隔周次 | varchar(80) | 80 |  |  |

### 378. `T_BAS_ALLOCATECYCLEFORWEEK` — T_BAS_ALLOCATECYCLEFORWEEK (分配周期以周为单位)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FWEEKID | 内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FMONDAY | 星期一 | char(1) | 1 |  |  |
| 4 | FTUESDAY | 星期二 | char(1) | 1 |  |  |
| 5 | FWEDNESDAY | 星期三 | char(1) | 1 |  |  |
| 6 | FTHURSDAY | 星期四 | char(1) | 1 |  |  |
| 7 | FFRILDAY | 星期五 | char(1) | 1 |  |  |
| 8 | FSATURDAY | 星期六 | char(1) | 1 |  |  |
| 9 | FSUNDAY | 星期天 | char(1) | 1 |  |  |
| 10 | FREPEATINTERVAL | 间隔时间 | int | - |  |  |

### 379. `T_BAS_ALLOCATECYCLE_L` — T_BAS_ALLOCATCYCLE_L (分配周期多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 基础资料映射内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FWARNINFO | 执行周期说明 | nvarchar(255) | 255 |  |  |

### 380. `T_BAS_ANALYZELOG` — T_BAS_ANALYZELOG(统计更新执行情况表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAUDSID | 会话ID | int | - | ✓ |  |
| 2 | FINST_ID | 节点ID | decimal(2) | 2 | ✓ |  |
| 3 | FTNAME | 表名 | varchar(30) | 30 | ✓ |  |
| 4 | FPNAME | 分区名 | varchar(30) | 30 |  |  |
| 5 | FCREATED | 执行时间 | datetime | - | ✓ |  |

### 381. `T_BAS_ANNOUNCEMENT` — T_BAS_ANNOUNCEMENT(公告)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FDATE | 发布时间 | datetime | - | ✓ |  |
| 3 | FISEXPIRED | 是否过期 | char(1) | 1 | ✓ |  |
| 4 | FMAINCONSOLETYPE | 主控台类型 | nvarchar(30) | 30 | ✓ |  |

### 382. `T_BAS_ANNOUNCEMENT_L` — T_BAS_ANNOUNCEMENT_L(公告多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识(FPKID) | int | - | ✓ |  |
| 2 | FID | 关联内码(FID) | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言代码(FLOCALEID) | int | - | ✓ |  |
| 4 | FTITLE | 标题 | nvarchar(255) | 255 | ✓ |  |
| 5 | FCONTENT | 内容 | nvarchar(2000) | 2000 | ✓ |  |

### 383. `T_BAS_ASSISTANTDATA` — T_BAS_ASSISTANTDATA(辅助资料)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 类别标识 | varchar(36) | 36 | ✓ | PK |
| 2 | FNUMBER | 代码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FPARENTID | 父级id | varchar(36) | 36 | ✓ |  |
| 4 | FSUBSYSTEMID | 子系统 | varchar(36) | 36 | ✓ |  |
| 5 | FISSYSPRESET | 系统内置 | char(1) | 1 | ✓ |  |
| 6 | FIsBaseDataTypeControl | 基础资料控制策略管理 | char(1) | 1 |  |  |
| 7 | FTOPCLASSID | 对应领域 | varchar(36) | 36 |  |  |

### 384. `T_BAS_ASSISTANTDATAENTRY` — T_BAS_ASSISTANTDATAENTRY(辅助资料分录)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 明细资料标识 | varchar(36) | 36 | ✓ | PK |
| 2 | FMasterId | 主数据内码 | varchar(36) | 36 | ✓ |  |
| 3 | FID | 类别标示 | varchar(36) | 36 | ✓ | PK |
| 4 | FCreateOrgId | 创建组织 | int | - | ✓ |  |
| 5 | FUseOrgId | 使用组织 | int | - | ✓ |  |
| 6 | FCreatorId | 创建人内码 | int | - | ✓ |  |
| 7 | FCreateDate | 创建日期 | datetime | - | ✓ |  |
| 8 | FModifierId | 修改人内码 | int | - | ✓ |  |
| 9 | FModifyDate | 修改日期 | datetime | - | ✓ |  |
| 10 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 11 | FForbiderId | 禁用人 | int | - | ✓ |  |
| 12 | FForbidDate | 禁用日期 | datetime | - |  |  |
| 13 | FPARENTID | 上级资料标示 | varchar(36) | 36 | ✓ |  |
| 14 | FNUMBER | 代码 | nvarchar(80) | 80 | ✓ |  |
| 15 | FSEQ | 顺序 | int | - | ✓ |  |
| 16 | FISSYSPRESET | 是否内置 | char(1) | 1 | ✓ |  |
| 17 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 18 | FAPPROVERID | 审核人 | int | - |  |  |
| 19 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |

### 385. `T_BAS_ASSISTANTDATAENTRY_L` — T_BAS_ASSISTANTDATAENTRY_L(辅助资料分录多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 唯一标识id | varchar(36) | 36 | ✓ |  |
| 2 | FEntryID | 辅助资料分录id | varchar(36) | 36 | ✓ |  |
| 3 | FLOCALEID | 语言id | int | - | ✓ |  |
| 4 | FDATAVALUE | 值 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 386. `T_BAS_ASSISTANTDATA_L` — T_BAS_ASSISTANTDATA_L(辅助资料多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 唯一标识id | varchar(36) | 36 | ✓ |  |
| 2 | FID | 辅助资料id | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言id | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 387. `T_BAS_AUTOTEST` — T_BAS_AUTOTEST（自动化测试）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSCHEMEID | 唯一标识 | varchar(36) | 36 | ✓ |  |
| 2 | FNumber | 代码 | varchar(80) | 80 | ✓ |  |
| 3 | FName | 名称 | varchar(200) | 200 | ✓ |  |
| 4 | FRemark | 备注 | nvarchar(1000) | 1000 |  |  |

### 388. `T_BAS_AUTOTESTENTRY` — T_BAS_AUTOTESTENTRY（自动化测试明细）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSCHEMEID | 方案ID | varchar(36) | 36 | ✓ |  |
| 2 | FENTRYID | 明细ID | varchar(36) | 36 | ✓ | PK |
| 3 | FSEQID | 执行顺序号 | int | - | ✓ |  |
| 4 | FUnitTestID | 单元测试ID | varchar(36) | 36 | ✓ |  |
| 5 | FChildUnitTestID | 子单元测试ID | varchar(36) | 36 |  |  |
| 6 | FExp | 说明 | nvarchar(1000) | 1000 |  |  |

### 389. `T_BAS_AUTOTESTENTRYACTION` — T_BAS_AUTOTESTENTRYACTION（自动化测试脚本）

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | varchar(36) | 36 | ✓ | PK |
| 2 | FACTIONID | 脚本操作ID | varchar(36) | 36 | ✓ |  |
| 3 | FUnitTestID | 单元测试ID | varchar(36) | 36 | ✓ |  |
| 4 | FSEQID | 执行顺序号 | int | - | ✓ |  |
| 5 | FACTIONSOURCE | 操作来源 | int | - | ✓ |  |
| 6 | FACTIONTYPE | 操作类型 | varchar(30) | 30 | ✓ |  |
| 7 | FEntityName | 实体对象名称 | varchar(100) | 100 |  |  |
| 8 | FEntityKey | 实体对象键值 | varchar(100) | 100 |  |  |
| 9 | FFieldName | 字段名 | varchar(100) | 100 |  |  |
| 10 | FFieldKey | 字段键值 | varchar(100) | 100 |  |  |
| 11 | FRowNum | 行号 | int | - |  |  |
| 12 | FFieldCtlType | 字段控件类型 | int | - |  |  |
| 13 | FFieldValueType | 字段值类型 | int | - |  |  |
| 14 | FFieldValue | 字段值 | varchar(200) | 200 |  |  |
| 15 | FNoMatchMsg | 不匹配提示信息 | varchar(500) | 500 |  |  |
| 16 | FDelay | 延时 | int | - | ✓ |  |

### 390. `T_BAS_BDMAP` — T_BAS_BDMAP（基础资料映射）

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDBCONNECTION | 数据库连接 | int | - |  |  |
| 4 | FBASE | 基础资料 | varchar(36) | 36 |  |  |
| 5 | FSOURCEBD | 源基础资料 | varchar(255) | 255 |  |  |
| 6 | FUSEORGID | 使用组织 | int | - |  |  |
| 7 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 8 | FFORBIDUSER | 禁用人 | int | - |  |  |
| 9 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 10 | FOBJECTTYPEID | 单据类型 | varchar(50) | 50 |  |  |
| 11 | FSOURCEBDPKFIELD | 源基础资料主键 | varchar(50) | 50 |  |  |
| 12 | FBDTYPE | 源数据类型 | char(1) | 1 |  |  |
| 13 | FEXECUTETIME | 执行时间 | datetime | - |  |  |
| 14 | FEXCUTECYCLE | 执行周期 | int | - |  |  |
| 15 | FEXCUTEDATE | 后台执行时间 | datetime | - |  |  |

### 391. `T_BAS_BDMAPENTRY` — T_BAS_BDMAPENTRY（基础资料值映射）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 内码 | int | - | ✓ |  |
| 2 | FID | 基础资料内码 | int | - | ✓ | PK |
| 3 | FSOURCENUMBER | 源基础资料编码 | nvarchar(255) | 255 |  |  |
| 4 | FSOURCEID | 源基础资料内码 | nvarchar(255) | 255 |  |  |
| 5 | FDESTNUMBER | 目标基础资料编码 | nvarchar(255) | 255 |  |  |
| 6 | FDESTID | 目标基础资料内码 | nvarchar(255) | 255 |  |  |

### 392. `T_BAS_BDMAPENTRY_L` — T_BAS_BDMAPENTRY_L（基础资料值映射多语言）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FEntryID | 子分录内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FSOURCENAME | 源基础资料名称 | nvarchar(255) | 255 |  |  |
| 5 | FDESTNAME | 目标基础资料名称 | nvarchar(255) | 255 |  |  |

### 393. `T_BAS_BDMAP_L` — T_BAS_BDMAP_L（基础资料映射多语言）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 基础资料映射内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 |  |  |
| 5 | FSOURCEBDSTATE | 源基础资料 | nvarchar(255) | 255 |  |  |

### 394. `T_BAS_BDVERSION` — T_BAS_BDVERSION(目标基础资料版本映射）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FOBJTYPEID | 目标基础资料标识 | VARCHAR(36) | 36 | ✓ |  |
| 3 | FFIELD | 字段名 | VARCHAR(30) | 30 | ✓ |  |

### 395. `T_BAS_BILLCLOUDSMSCONFIG` — T_BAS_BILLCLOUDSMSCONFIG(单据短信配置)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID(外键) | varchar(36) | 36 | ✓ | PK |
| 2 | FEntryID | FEntryID(分录主键) | varchar(36) | 36 | ✓ |  |
| 3 | FSMSOPERATIONCODE | FSMSOPERATIONCODE(短信编码) | nvarchar(100) | 100 |  |  |
| 4 | FSMSISSTART | FSMSISSTART(是否启用) | char(1) | 1 |  |  |
| 5 | FSMSMSG | FSMSMSG(短信内容) | nvarchar(600) | 600 |  |  |
| 6 | FISBOMB | FISBOMB(是否弹框) | char(1) | 1 |  |  |
| 7 | FSMSRECEIVER | FSMSRECEIVER(接收人) | nvarchar(600) | 600 |  |  |
| 8 | FSMSPLUGININFO | FSMSPLUGININFO(短信插件) | varchar(200) | 200 |  |  |
| 9 | FSMSRECEIVERVALUE | FSMSRECEIVERVALUE(接收人) | ntext | - |  |  |

### 396. `T_BAS_BILLDATATEMPLATE` — T_BAS_BILLDATATEMPLATE（单据数据模板表）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FPARAMETERS | FPARAMETERS | ntext | - |  |  |
| 3 | FSEQ | FSEQ | int | - |  |  |
| 4 | FUSERID | FUSERID | int | - |  |  |
| 5 | FISDEFAULT | FISDEFAULT | char(1) | 1 |  |  |
| 6 | FFORMID | FFORMID | varchar(50) | 50 |  |  |

### 397. `T_BAS_BILLDATATEMPLATE_L` — T_BAS_BILLDATATEMPLATE_L（单据数据模板多语言表）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |

### 398. `T_BAS_BILLEDIMAP` — T_BAS_BILLEDIMAP(记录集成平台关联表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFORMID | 单据标示 | varchar(36) | 36 |  |  |
| 2 | FEDITABLE | 集成关系表 | varchar(255) | 255 |  |  |
| 3 | FCONNECTID | 数据连接ID | int | - |  |  |
| 4 | FID | 内码 | int | - | ✓ | PK |

### 399. `T_BAS_BILLFORMPARAMETER` — T_BAS_BILLFORMPARAMETER(单据界面配置方案)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FFORMID | 表单(FFORMID) | VARCHAR(80) | 80 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型(FBILLTYPEID) | VARCHAR(36) | 36 |  |  |
| 4 | FPARAMETERS | 参数(FPARAMETERS) | ntext | - |  |  |
| 5 | FUSERID | 用户(FUSERID) | int | - | ✓ |  |
| 6 | FISDEFAULT | 是否默认(ISDEFAULT) | CHAR(1) | 1 | ✓ |  |
| 7 | FISSHARE | 是否共享(ISSHARE) | CHAR(1) | 1 | ✓ |  |
| 8 | FISAPPLYALLTYPE | 适用所有类型(ISAPPLYALLTYPE) | CHAR(1) | 1 | ✓ |  |

### 400. `T_BAS_BILLFORMPARAMETER_L` — T_BAS_BILLFORMPARAMETER_L

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | VARCHAR(36) | 36 | ✓ | PK |
| 2 | FPKID | FPKID | VARCHAR(36) | 36 | ✓ |  |
| 3 | FLOCALEID | FLOCALEID | int | - | ✓ |  |
| 4 | FNAME | FNAME | nvarchar(80) | 80 |  |  |

### 401. `T_BAS_BILLGLOBALPARAMOPERATION` — T_BAS_BILLGLOBALPARAMOPERATION(单据参数操作参数)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID(外键) | varchar(36) | 36 | ✓ | PK |
| 2 | FEntryID | FEntryID(分录主键) | varchar(36) | 36 | ✓ |  |
| 3 | FOperationCode | FOperationCode(操作代码) | varchar(30) | 30 | ✓ |  |
| 4 | FIsValidate | FIsValidate(是否二次验证) | char(1) | 1 |  |  |

### 402. `T_BAS_BILLKEYFIELDEDIMAP` — T_BAS_BILLKEYFIELDEDIMAP(记录集成平台关联主键)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 关联表内码 | int | - | ✓ | PK |
| 3 | FKEYTYPE | 标示类型 | char(1) | 1 | ✓ |  |
| 4 | FKEYFIELD | 唯一标示字段 | varchar(255) | 255 |  |  |
| 5 | FMAPFIELD | 映射字段 | varchar(255) | 255 |  |  |

### 403. `T_BAS_BILLMAP` — T_BAS_BILLMAP (单据映射)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDBCONNECTION | 数据库连接 | int | - | ✓ |  |
| 4 | FBILL | 业务单据 | varchar(36) | 36 |  |  |
| 5 | FUSEORGID | 使用组织 | int | - |  |  |
| 6 | FEXCUTECYCLE | 执行周期 | int | - |  |  |
| 7 | FSTARTSTATUS | 启用状态 | char(1) | 1 |  |  |
| 8 | FSTARTUSER | 启用人 | int | - |  |  |
| 9 | FSTARTDATE | 启用日期 | datetime | - |  |  |
| 10 | FEXCUTEDATE | 执行时间 | datetime | - |  |  |
| 11 | FOBJECTTYPEID | 单据类型 | varchar(50) | 50 |  |  |

### 404. `T_BAS_BILLMAPENTRY` — T_BAS_BILLMAPENTRY(单据字段映射)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailID | 子分录内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSOURCEFIELDKEY | 源系统字段Key | varchar(255) | 255 |  |  |
| 4 | FDESTFIELDKEY | 目标系统字段Key | varchar(255) | 255 |  |  |

### 405. `T_BAS_BILLMAPENTRY_L` — T_BAS_BILLMAPENTRY_L (单据字段映射)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FDetailID | 子分录内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FSOURCEFIELDNAME | 源系统字段名称 | nvarchar(80) | 80 |  |  |
| 5 | FDESTFIELDNAME | 目标系统字段名称 | nvarchar(80) | 80 |  |  |

### 406. `T_BAS_BILLMAP_L` — T_BAS_BILLMAP_L (单据映射)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 单据映射内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 |  |  |
| 5 | FSOURCEBILLALL | 源基础资料 | nvarchar(255) | 255 |  |  |

### 407. `T_BAS_BILLNOREPAIRRECORDS` — T_BAS_BILLNOREPAIRRECORDS(补号记录表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FRULEID | 编码规则标识(FRULEID) | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 4 | FFORMID | FFORMID | varchar(36) | 36 | ✓ |  |
| 5 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |

### 408. `T_BAS_BILLNOREPAIRSOURCE` — T_BAS_BILLNOREPAIRSOURCE(自动补号表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FCODEID | 编码依据外键 | int | - | ✓ |  |
| 3 | FFLOWNO | 流水号 | decimal(23,10) | 23 | ✓ |  |
| 4 | FSTATUS | 状态 | char(1) | 1 |  |  |
| 5 | FTRACKNO | 跟踪编码 | varchar(36) | 36 |  |  |
| 6 | FUSETIME | 使用时间 | datetime | - |  |  |
| 7 | FGENERATETIME | 生成时间 | datetime | - |  |  |

### 409. `T_BAS_BILLPRINTCONTROL` — T_BAS_BILLPRINTCONTROL(打印次数)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 3 | FFORMID | 单据ID | varchar(36) | 36 |  |  |
| 4 | FBILLID | 单据内码 | nvarchar(255) | 255 |  |  |
| 5 | FPRINTEDCOUNT | 打印次数 | int | - |  |  |

### 410. `T_BAS_BROADCASTMSG` — T_BAS_BROADCASTMSG(广播消息)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FFailureTime | 失效时间 | datetime | - | ✓ |  |
| 3 | FIsSendMobileMsg | 是否发送轻应用消息 | char(1) | 1 | ✓ |  |
| 4 | FMobilePubAcctount | 轻应用公众号 | bigint | - |  |  |
| 5 | FCREATORID | 创建人 | int | - |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FISSENDKINGDEESMS | 是否发送云短信 | char(1) | 1 |  |  |

### 411. `T_BAS_BROADCASTMSG_L` — T_BAS_BROADCASTMSG_L(广播消息多语言表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FID | 内码 | bigint | - | ✓ | PK |
| 3 | FTITLE | 广播标题 | nvarchar(225) | 225 | ✓ |  |
| 4 | FCONTENT | 广播内容 | ntext | - | ✓ |  |
| 5 | FLOCALEID | 语言代码 | int | - | ✓ |  |

### 412. `T_BAS_BSBILLMAP` — T_BAS_BSBILLMAP(业务单据映射)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDBCONNECTION | 数据库连接 | int | - | ✓ |  |
| 4 | FBILL | 业务单据 | varchar(36) | 36 |  |  |
| 5 | FUSEORGID | 使用组织 | int | - |  |  |
| 6 | FEXCUTECYCLE | 执行周期 | int | - |  |  |
| 7 | FSTARTSTATUS | 启用状态 | char(1) | 1 |  |  |
| 8 | FSTARTUSER | 启用人 | int | - |  |  |
| 9 | FSTARTDATE | 启用日期 | datetime | - |  |  |
| 10 | FEXCUTEDATE | 执行时间 | datetime | - |  |  |
| 11 | FRELTABLE | 关联表 | varchar(255) | 255 |  |  |
| 12 | FOBJECTTYPEID | 单据类型 | varchar(50) | 50 |  |  |
| 13 | FISSHOWSUCCESSFIELD | 是否显示同步成功的字段 | char(1) | 1 | ✓ |  |

### 413. `T_BAS_BSBILLMAP_L` — T_BAS_BSBILLMAP_L(业务单据映射)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 单据映射内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 |  |  |
| 5 | FSOURCEBILLALL | 源基础资料 | nvarchar[255] | 255 |  |  |
| 6 | FKDSTATE | 说明 | nvarchar(1000) | 1000 |  |  |

### 414. `T_BAS_BUSINESSCHART` — T_BAS_BUSINESSCHART(业务图表)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FDATASOURCEOBJECT | 数据源对象 | varchar(36) | 36 | ✓ |  |
| 3 | FXFIELDKEY | x轴字段键值 | varchar(30) | 30 |  |  |
| 4 | FYFIELDKEY | y轴字段键值 | varchar(30) | 30 |  |  |
| 5 | FEntitySelectValue | 数据源选择实体 | varchar(100) | 100 |  |  |
| 6 | FGATHERTYPE | 汇总维度类型 | char(1) | 1 | ✓ |  |
| 7 | FGATHERTIMEFIELDKEY | 按月汇总字段键值 | varchar(30) | 30 |  |  |
| 8 | FGATHERSTATUSFIELDKEY | 按状态汇总字段键值 | varchar(30) | 30 |  |  |
| 9 | FCHARTTYPE | 图表类型 | char(1) | 1 | ✓ |  |
| 10 | FSEQ | 排序序号 | int | - | ✓ |  |
| 11 | FTIMERANGEKEY | 时间范围字段键值 | varchar(30) | 30 |  |  |
| 12 | FTIMERANGESTART | 时间范围开始时间 | datetime | - |  |  |
| 13 | FTIMERANGEEND | 时间范围截止时时间 | datetime | - |  |  |
| 14 | FDATARANGEKEY | 汇总维度范围字段 | varchar(30) | 30 |  |  |
| 15 | FDATARANGEVALUE | 汇总维度范围值 | varchar(500) | 500 |  |  |
| 16 | FFILTERID | 过滤条件 | varchar(36) | 36 |  |  |
| 17 | FCREATORID | 创建人 | int | - |  |  |
| 18 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 19 | FMODIFIERID | 修改人 | int | - |  |  |
| 20 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 21 | FISDEFAULT | 系统预置 | char(1) | 1 | ✓ |  |
| 22 | FISPUBLIC | 是否共享 | char(1) | 1 |  |  |

### 415. `T_BAS_BUSINESSCHARTCONDITION` — T_BAS_BUSINESSCHARTCONDITION(业务图表条件表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | varchar(36) | 36 | ✓ | PK |
| 2 | FXML | 条件 | xml | - |  |  |
| 3 | FOBJECTTYPEID | 对象类型 | varchar(36) | 36 |  |  |

### 416. `T_BAS_BUSINESSCHART_L` — T_BAS_BUSINESSCHART_L(业务图表多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 内联内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言代码 | int | - | ✓ |  |
| 4 | FNAME | 图表名称 | nvarchar(100) | 100 | ✓ |  |

### 417. `T_BAS_BUSINESSGROUP` — T_BAS_BUSINESSGROUP(H5卡片式布局业务分组)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | int | - | ✓ | PK |
| 2 | FID | 布局ID | int | - | ✓ | PK |
| 3 | FSEQ | 业务分组显示顺序 | int | - | ✓ |  |

### 418. `T_BAS_BUSINESSGROUP_L` — T_BAS_BUSINESSGROUP_L(业务分组多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FENTRYID | 业务分组ID | int | - | ✓ | PK |
| 3 | FLocaleID | 多语言ID | int | - | ✓ |  |
| 4 | FTITLE | 业务分组标题 | nvarchar(150) | 150 |  |  |

### 419. `T_BAS_BUSINESSUIDCTRL` — T_BAS_BUSINESSUIDCTRL（基础资料映射的业务唯一标识控制）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | INT | - | ✓ | PK |
| 2 | FOBJTYPEID | 目标基础资料 | VARCHAR(36) | 36 | ✓ |  |
| 3 | FFIELD | 版本等字段名 | VARCHAR(30) | 30 | ✓ |  |

### 420. `T_BAS_BsBillMapEntry` — T_BAS_BsBillMapEntry(业务单据字段映射)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailID | 子分录内码 | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSOURCEFIELDKEY | 源系统字段Key | varchar(255) | 255 |  |  |
| 4 | FDESTFIELDKEY | 目标系统字段Key | varchar(255) | 255 |  |  |
| 5 | FDEFAULT | 默认值 | nvarchar(255) | 255 |  |  |
| 6 | FCHECKRULE | 对应规则 | nvarchar(2000) | 2000 |  |  |
| 7 | FDESTFIELDFIELDNAME | 目标系统字段名 | nvarchar(255) | 255 |  |  |
| 8 | FCHECKBOXPKID | 源主键 | CHAR[1] | 1 |  |  |
| 9 | FFRKEY | 源外键 | varchar[50] | 50 |  |  |
| 10 | FSOURCEFILTER | 源字段过滤条件 | nvarchar[255] | 255 |  |  |
| 11 | FDESTTABLE | 目标字段表 | varchar[50] | 50 | ✓ |  |

### 421. `T_BAS_BsBillMapEntry_L` — T_BAS_BsBillMapEntry_L(业务单据字段映射)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FDetailID | 子分录内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FSOURCEFIELDNAME | 源系统字段名称 | nvarchar(80) | 80 |  |  |
| 5 | FDESTFIELDNAME | 目标系统字段名称 | nvarchar(80) | 80 |  |  |

### 422. `T_BAS_BsEMapEntity` — T_BAS_BsEMapEntity（业务单据实体映射）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 规则内码 | int | - | ✓ | PK |
| 3 | FSOURCEBILL | 源单据 | varchar(255) | 255 | ✓ |  |
| 4 | FTARGETENTITY | 目标实体 | varchar(255) | 255 | ✓ |  |
| 5 | FBDTYPE | 源数据类型 | CHAR[1] | 1 | ✓ |  |
| 6 | FSOURCEBDKEY | 源唯一标识 | VARCHAR[255] | 255 |  |  |
| 7 | FDESTBDKEY | K/3 Cloud唯一标识 | VARCHAR[255] | 255 |  |  |

### 423. `T_BAS_BsEMapEntity_L` — T_BAS_BsEMapEntity_L（业务单据实体映射）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 子分录内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FSOURCEBILLSTATE | 源系统表描述 | nvarchar(255) | 255 |  |  |
| 5 | FTARGETENTITYSTATE | 目标实体描述 | nvarchar(255) | 255 |  |  |

### 424. `T_BAS_CACHEVIEWITEM` — T_BAS_CACHEVIEWITEM(缓存项目查看表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fid | (主键内码)fid | int | - | ✓ |  |
| 2 | fkey | (健)fkey | nvarchar(200) | 200 |  |  |
| 3 | fvaluetype | (值类型)fvaluetype | nvarchar(200) | 200 |  |  |
| 4 | fregion | (段)fregion | nvarchar(200) | 200 |  |  |
| 5 | farea | (区)farea | nvarchar(200) | 200 |  |  |
| 6 | fsize | (大小)fsize | int | - |  |  |
| 7 | freqcount | (请求数)freqcount | int | - |  |  |
| 8 | fshootcount | (命中数)fshootcount | int | - |  |  |

### 425. `T_BAS_CARDCACHEDATA` — T_BAS_CARDCACHEDATA(H5卡片缓存数据)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FCARDID | 卡片ID | varchar(50) | 50 | ✓ |  |
| 3 | FFORMID | 单据ID | varchar(50) | 50 | ✓ |  |
| 4 | FUSERID | 用户ID | int | - | ✓ |  |
| 5 | FLCID | 多语言ID | int | - | ✓ |  |
| 6 | FLASTUPDATETIME | 最近更新时间 | datetime | - |  |  |
| 7 | FVALUEOBJECT | 数据对象 | nvarchar(2000) | 2000 |  |  |
| 8 | FSCHEMAID | 过滤方案ID | varchar(50) | 50 |  |  |

### 426. `T_BAS_CARDDETAIL` — T_BAS_CARDDETAIL(H5卡片式布局各业务分组卡片)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 主键 | int | - | ✓ |  |
| 2 | FENTRYID | 业务分组ID | int | - | ✓ | PK |
| 3 | FCARDTYPE | 卡片类型 | varchar(100) | 100 |  |  |
| 4 | FSEQ | 卡片在各业务分组显示顺序 | int | - | ✓ |  |
| 5 | FPARAMETER | 各卡片配置内容 | nvarchar(1000) | 1000 |  |  |

### 427. `T_BAS_CARDDETAIL_L` — T_BAS_CARDDETAIL_L(H5卡片式布局卡片标题多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FDETAILID | 各卡片ID | int | - | ✓ |  |
| 3 | FLocaleID | 多语言类型 | int | - | ✓ |  |
| 4 | FCARDNAME | 卡片名称 | nvarchar(100) | 100 |  |  |

### 428. `T_BAS_CHECKPLAN` — T_BAS_CHECKPLAN(检查方案)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 方案编码 | varchar(30) | 30 | ✓ |  |
| 3 | FNAME | 方案名称 | nvarchar(30) | 30 | ✓ |  |
| 4 | FVERSION | 数据中心版本 | varchar(30) | 30 | ✓ |  |
| 5 | FPRESET | 系统预设 | char(1) | 1 | ✓ |  |
| 6 | FDESCRIPTION | 描述 | nvarchar(200) | 200 |  |  |

### 429. `T_BAS_CHECKPLANBILL` — T_BAS_CHECKPLANBILL(单据规则设置)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK |
| 2 | FID | 检查方案内码 | int | - | ✓ | PK |
| 3 | FSUBSYSTEMBILL | 子系统 | varchar(30) | 30 |  |  |
| 4 | FOBJECTBILL | 业务对象 | varchar(30) | 30 |  |  |
| 5 | FCHECKRULEBILL | 检查规则 | varchar(30) | 30 |  |  |
| 6 | FORIVERSIONBILL | 元数据版本 | varchar(30) | 30 |  |  |
| 7 | FSEQ | 序号 | int | - |  |  |

### 430. `T_BAS_CHECKPLANCOMMON` — T_BAS_CHECKPLANCOMMON(公共规则)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK |
| 2 | FID | 检查方案内码 | int | - | ✓ | PK |
| 3 | FDOMAIN | 业务领域 | varchar(30) | 30 |  |  |
| 4 | FPLUGINDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |
| 5 | FPLUGINNAME | 插件 | varchar(200) | 200 |  |  |

### 431. `T_BAS_CHECKRULE` — T_BAS_CHECKRULE（检查规则）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FITEMID | 内码 | int | - | ✓ |  |
| 2 | FNAME | 名称 | nvarchar(30) | 30 | ✓ |  |
| 3 | FNUMBER | 编码 | varchar(30) | 30 | ✓ |  |
| 4 | FSUBSYSTEM | 子系统 | varchar(30) | 30 |  |  |
| 5 | FOBJECTTYPEID | 业务对象 | varchar(30) | 30 | ✓ |  |
| 6 | FPRESET | 系统预设 | char(1) | 1 | ✓ |  |
| 7 | FDATETIME | 检查日期字段 | varchar(50) | 50 | ✓ |  |
| 8 | FORIVERSION | 元数据版本 | varchar(30) | 30 | ✓ |  |
| 9 | FXML | XML字段 | xml | - |  |  |
| 10 | FDESCRIPTION | 描述 | nvarchar(200) | 200 |  |  |

### 432. `T_BAS_CHECKRULEDEFINE` — T_BAS_CHECKRULEDEFINE(自定义插件)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK |
| 2 | FITEMID | 检查规则内码 | int | - | ✓ |  |
| 3 | FPLUGINDESCRIPTION | 描述 | nvarchar(200) | 200 |  |  |
| 4 | FFILENAMEPLUGIN | 插件 | varchar(200) | 200 |  |  |

### 433. `T_BAS_CLEAR` — T_BAS_CLEAR（清理向导数据）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 3 | FNUMBER | 编码 | varchar(50) | 50 |  |  |
| 4 | FENDDATE | 清理日期 | datetime | - |  |  |
| 5 | FCHECKPLAN | 检查方案 | varchar(30) | 30 |  |  |
| 6 | FCLEARPLAN | 清理方案 | varchar(30) | 30 |  |  |
| 7 | FCLEARLOG | 是否清理上机日志 | char(1) | 1 |  |  |

### 434. `T_BAS_CLEARENTRYREGISTER` — T_BAS_CLEARENTRYREGISTER(清理表所有表注册)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLTABLE | 被清理表名称 | varchar(36) | 36 | ✓ |  |
| 2 | FFORMID | 业务对象 | varchar(30) | 30 | ✓ |  |
| 3 | FTABLENAME | 临时表 | varchar(100) | 100 | ✓ |  |
| 4 | FCLEARED | 是否清理 | int | - | ✓ |  |

### 435. `T_BAS_CLEARPLAN` — T_BAS_CLEARPLAN(清理方案)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 方案编码 | varchar(100) | 100 | ✓ |  |
| 3 | FNAME | 方案名称 方案名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FVERSION | 数据中心版本 数据中心版本 | varchar(50) | 50 | ✓ |  |
| 5 | FPRESET | 系统预设 | char(1) | 1 | ✓ |  |
| 6 | FDESCRIPTION | 描述 | nvarchar(200) | 200 |  |  |

### 436. `T_BAS_CLEARPLANBILL` — T_BAS_CLEARPLANBILL(单据体单据规则设置)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK |
| 2 | FID | 清理方案内码 | int | - |  | PK |
| 3 | FSUBSYSTEMBILL | 子系统 | varchar(36) | 36 |  |  |
| 4 | FOBJECTBILL | 业务对象 | varchar(36) | 36 |  |  |
| 5 | FCLEARRULEBILL | 清理规则 | varchar(100) | 100 |  |  |
| 6 | FORIVERSIONBILL | 元数据版本 | varchar(50) | 50 |  |  |
| 7 | FSEQ | 序号 | int | - |  |  |

### 437. `T_BAS_CLEARPLANCOMMON` — T_BAS_CLEARPLANCOMMON(单据体公共规则)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | INT | - | ✓ | PK |
| 2 | FID | 清理方案内码 | INT | - | ✓ | PK |
| 3 | FDOMAIN | 业务领域 | varchar(36) | 36 |  |  |
| 4 | FPLUGINNAME | 插件 | varchar(200) | 200 |  |  |
| 5 | FPLUGINDESCRIPTION | 描述 | varchar(255) | 255 |  |  |

### 438. `T_BAS_CLEARRULE` — T_BAS_CLEARRULE(单据头清理规则)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FITEMID | 内码 | int | - | ✓ |  |
| 2 | FNUMBER | 编码 | varchar(30) | 30 | ✓ |  |
| 3 | FNAME | 名称 | nvarchar(30) | 30 | ✓ |  |
| 4 | FSUBSYSTEM | 子系统 | varchar(36) | 36 | ✓ |  |
| 5 | FPRESET | 系统预设 | char(1) | 1 | ✓ |  |
| 6 | FXML | XML字段 | xml | - |  |  |
| 7 | FOBJECTTYPEID | 业务对象 | varchar(36) | 36 |  |  |
| 8 | FDESCRIPTION | 描述 | nvarchar(200) | 200 |  |  |
| 9 | FRELATIONTABLE | 关联关系表 | varchar(200) | 200 |  |  |
| 10 | FDATETIME | 清理日期字段 | varchar(50) | 50 |  |  |

### 439. `T_BAS_CLEARRULECONTENT` — T_BAS_CLEARRULECONTENT(单据体清理内容)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK |
| 2 | FITEMID | 清理规则内码 | int | - | ✓ |  |
| 3 | FTABLENAME | 表名 | varchar(36) | 36 |  |  |
| 4 | FPRIMARYKEY | 表主键 | varchar(36) | 36 |  |  |
| 5 | FPARENTTABLE | 父表 | varchar(36) | 36 |  |  |

### 440. `T_BAS_CLEARRULECONTENT_L` — T_BAS_CLEARRULECONTENT_L(清理内容多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | INT | - | ✓ |  |
| 2 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 3 | FENTRYID | 关联内码 | INT | - | ✓ | PK |
| 4 | FENTITYNAME | 实体名 | nvarchar(30) | 30 |  |  |

### 441. `T_BAS_CLEARRULEDOWN` — T_BAS_CLEARRULEDOWN(单据体下游单据)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK |
| 2 | FITEMID | 清理规则内码 | int | - | ✓ |  |
| 3 | FSUBSYSTEMDOWN | 子系统 | varchar(36) | 36 |  |  |
| 4 | FOBJECTDOWN | 业务对象 | varchar(36) | 36 |  |  |
| 5 | FDEALDOWN | 处理方式 | char(1) | 1 | ✓ |  |
| 6 | FTYPEDOWN | 关联类型 | char(1) | 1 |  |  |
| 7 | FFIELDDOWN | 源单字段(下游单) | varchar(50) | 50 |  |  |
| 8 | FSOURCETYPEDOWN | 源单类型字段 | varchar(50) | 50 |  |  |
| 9 | FSEQ | 序号 | int | - |  |  |
| 10 | FIDTYPEDOWN | 内码/编码 | char(1) | 1 | ✓ |  |

### 442. `T_BAS_CLEARRULEPLUGIN` — T_BAS_CLEARRULEPLUGIN(单据体自定义插件)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK |
| 2 | FITEMID | 清理规则内码 | int | - | ✓ |  |
| 3 | FFILENAMEPLUGIN | 插件 | varchar(255) | 255 |  |  |
| 4 | FPLUGINDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

### 443. `T_BAS_CLEARRULEUP` — T_BAS_CLEARRULEUP(单据体上游单据)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK |
| 2 | FITEMID | 清理规则内码 | int | - | ✓ |  |
| 3 | FSUBSYSTEMUP | 子系统 | varchar(36) | 36 |  |  |
| 4 | FOBJECTUP | 业务对象 | varchar(36) | 36 |  |  |
| 5 | FCHECKUP | 检查 | char(1) | 1 |  |  |
| 6 | FTYPEUP | 关联类型 | char(1) | 1 |  |  |
| 7 | FFILEDUP | 源单字段(本单) | varchar(50) | 50 |  |  |
| 8 | FSOURCETYPEUP | 源单类型字段 | varchar(50) | 50 |  |  |
| 9 | FSEQ | 序号 | int | - |  |  |
| 10 | FIDTYPEUP | 编码/内码 | char(1) | 1 | ✓ |  |

### 444. `T_BAS_CLEARTABLEREGISTER` — T_BAS_CLEARTABLEREGISTER(清理表主表注册)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFORMID | 业务对象 | varchar(30) | 30 | ✓ |  |
| 2 | FTABLENAME | 临时表 | varchar(100) | 100 | ✓ |  |

### 445. `T_BAS_CLIENTTYPESTATISTIC` — T_BAS_CLIENTTYPESTATISTIC(客户端使用统计)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FUSERID | 用户 | bigint | - | ✓ |  |
| 3 | FPASSPORTID | 通行证ID | varchar(36) | 36 |  |  |
| 4 | FCLIENTTYPE | 客户端类型 | int | - | ✓ |  |
| 5 | FAUTHENTICATIONTYPE | 认证方式 | int | - |  |  |
| 6 | FSTCDATE | 统计日期 | varchar(8) | 8 | ✓ |  |

### 446. `T_BAS_CLOUDINFORMATION` — T_BAS_CLOUDINFORMATION(资讯定义表)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FCloudInformationId | 资讯发布Id | int | - | ✓ |  |
| 3 | FStatus | 资讯状态 | int | - | ✓ |  |
| 4 | FIsTop | 是否置顶 | char(1) | 1 | ✓ |  |
| 5 | FCategory | 资讯类型 | int | - | ✓ |  |
| 6 | FTitle | 标题 | nvarchar(30) | 30 | ✓ |  |
| 7 | FContent | 内容描述 | nvarchar(100) | 100 |  |  |
| 8 | FImageUrl | 图片链接 | nvarchar(255) | 255 |  |  |
| 9 | FImageMobileUrl | 移动端图片链接 | nvarchar(255) | 255 |  |  |
| 10 | FPathSelected | 已选推送路径 | varchar(30) | 30 | ✓ |  |
| 11 | FLinkUrl | 内容链接 | nvarchar(255) | 255 |  |  |
| 12 | FRecipientId | 推送范围 | int | - | ✓ |  |
| 13 | FStartDate | 开始时间 | datetime | - | ✓ |  |
| 14 | FEndDate | 关闭时间 | datetime | - | ✓ |  |
| 15 | FUpdateDate | 更新时间 | datetime | - | ✓ |  |
| 16 | FSychroDate | 同步时间 | datetime | - | ✓ |  |
| 17 | FImage | 图片Base64 | text | - |  |  |
| 18 | FImageMobile | 移动端图片Base64 | text | - |  |  |

### 447. `T_BAS_CLOUDPART` — T_BAS_CLOUDPART(部件表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FOBJECTTYPE | 部件对象 | varchar(36) | 36 | ✓ |  |
| 3 | FSIZE | 尺寸 | varchar(30) | 30 |  |  |
| 4 | FTHUMBNAILS | 缩略图 | nvarchar(500) | 500 |  |  |
| 5 | FORIGINALIMAGE | 原始图片 | nvarchar(500) | 500 |  |  |

### 448. `T_BAS_CLOUDPART_L` — T_BAS_CLOUDPART_L(部件多语言表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 部件ID | varchar(36) | 36 | ✓ | PK |
| 3 | FNAME | 部件名称 | nvarchar(50) | 50 | ✓ |  |
| 4 | FDESCRIPTION | 部件说明 | nvarchar(200) | 200 |  |  |
| 5 | FLOCALEID | 语言内码 | int | - | ✓ |  |

### 449. `T_BAS_CLOUDSTROAGE` — T_BAS_CLOUDSTROAGE(云盘账号绑定)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCOUNT | 云盘账号 | nvarchar(255) | 255 | ✓ |  |
| 2 | FPASSWORD | 云盘密码 | nvarchar(255) | 255 |  |  |
| 3 | FCLIENTID | 应用编号 | nvarchar(255) | 255 |  |  |
| 4 | FDISKTYPE | 云盘类型 | char(1) | 1 |  |  |
| 5 | FTEAMID | 企业ID | varchar(36) | 36 |  |  |
| 6 | FID | 主键Id | varchar(36) | 36 | ✓ | PK |

### 450. `T_BAS_CLOUDSTROAGEDETAIL` — T_BAS_CLOUDSTROAGEDETAIL(云盘存储操作细项)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FOPERATEID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FPKID | 云操作记录内码 | varchar(36) | 36 | ✓ |  |
| 3 | FMILESTONE | 里程碑 | int | - |  |  |
| 4 | FSTONEWEIGHT | 里程权重 | int | - |  |  |
| 5 | FSTATUS | 状态 | int | - |  |  |
| 6 | FPROGRESS | 进度 | int | - |  |  |
| 7 | FDES | 进度信息描述 | nvarchar(255) | 255 |  |  |
| 8 | FEXCEPTION | 异常信息 | nvarchar(255) | 255 |  |  |
| 9 | FKEEPALIVETIME | 心跳时间 | datetime | - |  |  |
| 10 | FBEGINTIME | 开始时间 | datetime | - |  |  |
| 11 | FENDTIME | 结束时间 | datetime | - |  |  |

### 451. `T_BAS_CLOUDSTROAGEOPERATE` — T_BAS_CLOUDSTROAGEOPERATE(云盘存储操作记录)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FNUMBER | 数据中心代码 | nvarchar(50) | 50 | ✓ |  |
| 3 | FDATACENTERID | 数据中心内码 | varchar(36) | 36 |  |  |
| 4 | FDATABASENAME | 数据中心实体 | nvarchar(50) | 50 |  |  |
| 5 | FDATABASESERVER | 数据库服务器 | nvarchar(255) | 255 |  |  |
| 6 | FOPERATETYPE | 操作类型 | int | - |  |  |
| 7 | FBACKUPFILENAME | 云备份文件名称 | nvarchar(255) | 255 |  |  |
| 8 | FSTATUS | 执行状态 | int | - |  |  |
| 9 | FBEGINTIME | 开始时间 | datetime | - |  |  |
| 10 | FENDTIME | 结束时间 | datetime | - |  |  |
| 11 | FCLOUDDISKTYPE | 云盘类型 | char(1) | 1 |  |  |

### 452. `T_BAS_CREATEBUSIORGDETAIL` — T_BAS_CREATEBUSIORGDETAIL(业务组织)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录ID | int | - | ✓ |  |
| 2 | FORGID | 组织ID | int | - | ✓ |  |
| 3 | FBUSIORGNUMBER | 组织编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | FSOURCEORGID | 源组织Id | int | - | ✓ |  |
| 5 | FORGFUNCTIONS | 组织职能 | nvarchar(255) | 255 | ✓ |  |

### 453. `T_BAS_CREATEBUSIORGDETAIL_L` — T_BAS_CREATEBUSIORGDETAIL_L(业务组织多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FEntryID | 业务组织内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FBUSIORGNAME | 名称 | nvarchar(255) | 255 | ✓ |  |

### 454. `T_BAS_CREATEORGDETAIL` — T_BAS_CREATEORGDETAIL(组织创建明细)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 组织内码 | int | - | ✓ |  |
| 2 | FNUMBER | 组织编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FORGFORMID | 组织形态内码 | int | - | ✓ |  |
| 4 | FCONTACT | 联系人 | nvarchar(100) | 100 | ✓ |  |
| 5 | FTEL | 联系电话 | nvarchar(100) | 100 | ✓ |  |
| 6 | FPOSTCODE | 邮编 | varchar(30) | 30 |  |  |
| 7 | FCORPORGTYPE | 法人组织模式 | char(1) | 1 | ✓ |  |
| 8 | FSOURCEORGID | 源组织Id | int | - | ✓ |  |
| 9 | FORGFUNCTIONS | 组织职能 | nvarchar(255) | 255 | ✓ |  |

### 455. `T_BAS_CREATEORGDETAIL_L` — T_BAS_CREATEORGDETAIL_L(组织创建明细多语言)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FORGID | 组织内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 6 | FADDRESS | 地址 | nvarchar(255) | 255 | ✓ |  |

### 456. `T_BAS_CREATESUBORGDETAIL` — T_BAS_CREATESUBORGDETAIL（下级组织）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录ID | int | - | ✓ |  |
| 2 | FORGID | 组织ID | int | - | ✓ |  |
| 3 | FSUBCORPORG | 下级组织 | int | - | ✓ |  |

### 457. `T_BAS_CUSTOMREFERENCE` — T_BAS_CUSTOMREFERENCE(自定义控件引用表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FSourcePath | 路径 | varchar(512) | 512 | ✓ |  |
| 3 | FItemName | 组件名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FVersionInfo | 版本信息 | varchar(50) | 50 | ✓ |  |
| 5 | FModifyDate | 修改日期 | datetime | - |  |  |
| 6 | FCreateDate | 创建日期 | datetime | - |  |  |

### 458. `T_BAS_CUSTOMSQL` — T_BAS_CUSTOMSQL(自定义SQL)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | INT | - | ✓ | PK |
| 2 | FSQLTITLE | 标题 | NVARCHAR[80] | 80 | ✓ |  |
| 3 | FCUSTOMSQL | 自定义SQL | NVARCHAR[2000] | 2000 | ✓ |  |

### 459. `T_BAS_CUSTOMSQL_L` — T_BAS_CUSTOMSQL_L(自定义SQL多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | INT | - | ✓ |  |
| 2 | FID | 外键 | INT | - | ✓ | PK |
| 3 | FLOCALEID | 语言 | INT | - | ✓ |  |
| 4 | FSQLSTATE | 描述 | NVARCHAR[255] | 255 |  |  |

### 460. `T_BAS_DATACENTER` — T_BAS_DATACENTER(数据中心)

- 字段 **25** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDATACENTERID | 数据中心内码 | varchar(36) | 36 | ✓ |  |
| 2 | FNUMBER | 数据中心代码 | nvarchar(50) | 50 | ✓ |  |
| 3 | FDATABASESERVER | 数据库服务器 | nvarchar(255) | 255 |  |  |
| 4 | FDATABASETYPE | 数据库类型 | int | - | ✓ |  |
| 5 | FDATABASEUSER | 数据库服务器用户 | nvarchar(50) | 50 |  |  |
| 6 | FDATABASEPWD | 数据库服务器密码 | nvarchar(200) | 200 |  |  |
| 7 | FDATABASENAME | 数据中心实体 | nvarchar(50) | 50 |  |  |
| 8 | FLANGUAGE | 使用语言 | int | - | ✓ |  |
| 9 | FDATABASEPATH | 数据库文件路径 | nvarchar(255) | 255 | ✓ |  |
| 10 | FDATABASELOGPATH | 数据库日志文件路径 | nvarchar(255) | 255 | ✓ |  |
| 11 | FVISION | 版本 | nvarchar(30) | 30 | ✓ |  |
| 12 | FPRODUCTTYPE | 产品类型 | nvarchar(50) | 50 | ✓ |  |
| 13 | FCREATEDATE | 新建时间 | datetime | - |  |  |
| 14 | FBACKUPTYPE | 备份类型 | varchar(50) | 50 | ✓ |  |
| 15 | FBACKUPDATE | 备份时间 | datetime | - |  |  |
| 16 | FCONNECTSTRING | 数据库连接串 | nvarchar(500) | 500 | ✓ |  |
| 17 | FEnableMetaDataManager | 是否启用元数据管理 | int | - | ✓ |  |
| 18 | FACCTTYPE | 帐套类型 | varchar(50) | 50 | ✓ |  |
| 19 | FSYSTIMEZONE | 系统时区 | int | - |  |  |
| 20 | FCREATEORUPGRADEDBLOG | 建库/升级日志 | xml | - |  |  |
| 21 | FDCSAFECONFIG | 安全配置 | xml | - |  |  |
| 22 | FRUNTASK | 后台计划任务是否执行 | char(1) | 1 | ✓ |  |
| 23 | FTenantId | 租户标识 | varchar(36) | 36 |  |  |
| 24 | FISCLOUDDB | 是否cloud业务库 | char(1) | 1 | ✓ |  |
| 25 | FPWDENCRYPTED | 密码加密 | char(1) | 1 | ✓ |  |

### 461. `T_BAS_DATACENTERBACKUPLOG` — T_BAS_DATACENTERBACKUPLOG(数据中心备份日志)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标示 | varchar(36) | 36 | ✓ | PK |
| 2 | FDataCenterID | 数据中心内码 | varchar(36) | 36 |  |  |
| 3 | FBackupsProperty | 备份属性 | int | - |  |  |
| 4 | FStatus | 状态 | int | - |  |  |
| 5 | FBackupFileName | 备份文件名称 | nvarchar(100) | 100 |  |  |
| 6 | FBackupType | 备份类型 | int | - |  |  |
| 7 | FDBServerName | 数据库服务器 | nvarchar(100) | 100 |  |  |
| 8 | FBackupFilePath | 备份文件路径 | nvarchar(1000) | 1000 |  |  |
| 9 | FBeginTime | 备份开始时间 | datetime | - |  |  |
| 10 | FEndTime | 备份结束时间 | datetime | - |  |  |
| 11 | FDescription | 描述 | nvarchar(1000) | 1000 |  |  |

### 462. `T_BAS_DATACENTERFORAPPSVR` — T_BAS_DATACENTERFORAPPSVR(可访问的数据中心)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标识 | varchar(36) | 36 | ✓ | PK |
| 2 | FAPPSERVERID | 服务器标识 | varchar(36) | 36 |  |  |
| 3 | FDATACENTERID | 数据中心内码 | varchar(36) | 36 |  |  |

### 463. `T_BAS_DATACENTERLOGINFO` — T_BAS_DATACENTERLOGINFO(数据中心日志信息)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FDATACENTERID | 数据中心ID | varchar(36) | 36 | ✓ |  |
| 3 | FLOGDATACENTERID | 日志中心ID | varchar(36) | 36 | ✓ |  |
| 4 | FLOGCREATEDATE | 创建时间 | datetime | - | ✓ |  |

### 464. `T_BAS_DATACENTERMAJORVER` — T_BAS_DATACENTERMAJORVER(数据中心主版本信息)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | PK | varchar(36) | 36 | ✓ |  |
| 2 | FDCID | 数据中心ID | varchar(36) | 36 | ✓ |  |
| 3 | FMajorVer | 主版本号 | int | - |  |  |
| 4 | FMajorDate | 最近一次升级主版号的时间 | datetime | - |  |  |
| 5 | FPatchNum | 补丁号 | varchar(20) | 20 |  |  |
| 6 | FPatchDate | 补丁时间 | datetime | - |  |  |

### 465. `T_BAS_DATACENTERQUERYDBINFO` — T_BAS_DATACENTERQUERYDBINFO(查询数据库)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FQUERYDBID | 查询库内码 | varchar(36) | 36 | ✓ |  |
| 2 | FDATACENTERID | 数据中心内码 | varchar(36) | 36 | ✓ |  |
| 3 | FQUERYDBSERVER | 查询库数据库服务器 | nvarchar(255) | 255 |  |  |
| 4 | FQUERYDBTYPE | 查询数据库类型 | int | - |  |  |
| 5 | FQYERYDBNAME | 查询数据库实体 | nvarchar(50) | 50 |  |  |
| 6 | FQUERYDBCREATEDATE | 注册时间 | datetime | - |  |  |
| 7 | FQUERYDBUSER | 查询库登录名 | nvarchar(50) | 50 |  |  |
| 8 | FQUERYDBPWD | 查询库密码 | nvarchar(200) | 200 |  |  |
| 9 | FPWDENCRYPTED | 密码加密 | char(1) | 1 | ✓ |  |

### 466. `T_BAS_DATACENTERVERINFO` — T_BAS_DATACENTERVERINFO(数据中心版本)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDCID | 数据中心ID | varchar(36) | 36 | ✓ |  |
| 2 | FCurPatchNum | 补丁号 | varchar(20) | 20 |  |  |
| 3 | FCurPatchDate | 补丁时间 | datetime | - |  |  |
| 4 | FIsUpdating | 是否处于升级状态 | char(1) | 1 |  |  |

### 467. `T_BAS_DATACENTER_L` — T_BAS_DATACENTER_L(数据中心多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FDATACENTERID | 数据中心内码 | varchar(36) | 36 | ✓ |  |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 468. `T_BAS_DBConnection` — T_BAS_DBConnection(数据库连接)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDBTYPE | 数据库类型 | char(1) | 1 |  |  |
| 4 | FCONNECTIONIP | IP地址 | nvarchar(255) | 255 |  |  |
| 5 | FPORT | 端口 | varchar(80) | 80 |  |  |
| 6 | FDBNAME | 数据库名 | nvarchar(255) | 255 |  |  |
| 7 | FUSERNAME | 用户名 | nvarchar(255) | 255 |  |  |
| 8 | FPASSWORD | 密码 | varchar(80) | 80 |  |  |
| 9 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 10 | FFORBIDUSER | 禁用人 | int | - |  |  |
| 11 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 12 | FREMARK | 备注 | nvarchar(255) | 255 |  |  |
| 13 | FDBENTITY | 数据库实体 | nvarchar(255) | 255 |  |  |
| 14 | FISSHOW | 是否显示 | char(1) | 1 | ✓ |  |

### 469. `T_BAS_DBConnection_L` — T_BAS_DBConnection_L(数据库连接多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 基础资料映射内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 |  |  |

### 470. `T_BAS_DCBACKUPLOG_ARCHIVE` — T_BAS_DCBACKUPLOG_ARCHIVE(数据中心备份日志归档)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标识 | varchar(36) | 36 | ✓ | PK |
| 2 | FBackupLogID | 备份日志内码 | varchar(36) | 36 |  |  |
| 3 | FDataCenterID | 数据中心内码 | varchar(36) | 36 |  |  |
| 4 | FBackupsProperty | 备份属性 | int | - |  |  |
| 5 | FStatus | 状态 | int | - |  |  |
| 6 | FBackupFileName | 备份文件名称 | nvarchar(100) | 100 |  |  |
| 7 | FBackupType | 备份类型 | int | - |  |  |
| 8 | FDBServerName | 数据库服务器 | nvarchar(100) | 100 |  |  |
| 9 | FBackupFilePath | 备份文件路径 | nvarchar(1000) | 1000 |  |  |
| 10 | FBeginTime | 备份开始时间 | datetime | - |  |  |
| 11 | FEndTime | 备份结束时间 | datetime | - |  |  |
| 12 | FDescription | 描述 | nvarchar(1000) | 1000 |  |  |

### 471. `T_BAS_DETAIL` — T_BAS_DETAIL(清理向导数据明细)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FReportId | 内码 | bigint | - | ✓ |  |
| 2 | FID | 清理向导数据内码 | bigint | - | ✓ | PK |
| 3 | FSUBSYSTEM | 子系统 | varchar(30) | 30 |  |  |
| 4 | FOBJECT | 业务对象 | varchar(30) | 30 |  |  |
| 5 | FRULE | 规则 | varchar(30) | 30 |  |  |
| 6 | FSTATUS | 执行状态 | char(1) | 1 |  |  |
| 7 | FTIME | 执行时间 | datetime | - |  |  |
| 8 | FRESULT | 结果 | nvarchar(1000) | 1000 |  |  |
| 9 | FFORMID | 单据类型 | varchar(50) | 50 |  |  |

### 472. `T_BAS_DETAILENTITY` — T_BAS_DETAILENTITY（报告明细）

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 内码 | bigint | - | ✓ |  |
| 2 | FSEQ | 序号 | int | - |  |  |
| 3 | FREPORTID | 报告明细内码 | bigint | - | ✓ |  |
| 4 | FENTITYORG | 组织机构 | varchar(30) | 30 |  |  |
| 5 | FBILLNUMBER | 单据编码 | varchar(30) | 30 |  |  |
| 6 | FENTITYSTATUS | 执行状态 | char(1) | 1 |  |  |
| 7 | FENTITYINFO | 明细信息 | nvarchar(200) | 200 |  |  |
| 8 | FBILLID | 内码ID | varchar(100) | 100 |  |  |
| 9 | FDATETIME | 执行时间 | datetime | - |  |  |
| 10 | FSTARTDATETIME | 检查开始时间 | datetime | - |  |  |
| 11 | FENDDATETIME | 检查结束时间 | datetime | - |  |  |

### 473. `T_BAS_DOMAIN` — T_BAS_DOMAIN(领域行业信息表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(60) | 60 | ✓ |  |
| 3 | FLEVELNO | 层级码 | nvarchar(100) | 100 |  |  |
| 4 | FPARENTID | 上级领域 | int | - |  |  |
| 5 | FORDER | 排序 | int | - |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FDOCUMENTSTATUS | 数据状态 | varchar(1) | 1 |  |  |
| 8 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 |  |  |
| 9 | FCREATORID | 创建人 | int | - |  |  |
| 10 | FSTAMP | 时间戳 | bigint | - |  |  |

### 474. `T_BAS_DOMAIN_L` — T_BAS_DOMAIN_L(领域行业信息多语言表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识 | int | - | ✓ |  |
| 2 | FID | 领域内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 5 | FREMARK | 领域描述 | nvarchar(1000) | 1000 |  |  |

### 475. `T_BAS_EMapEntity` — T_BAS_EMapEntity（实体映射）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 规则内码 | int | - | ✓ | PK |
| 3 | FSOURCEBILL | 源单据 | varchar(255) | 255 | ✓ |  |
| 4 | FTARGETENTITY | 目标实体 | varchar(255) | 255 | ✓ |  |

### 476. `T_BAS_EMapEntity_L` — T_BAS_EMapEntity_L（实体映射）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FENTRYID | 子分录内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FSOURCEBILLSTATE | 源系统表描述 | nvarchar(255) | 255 |  |  |
| 5 | FTARGETENTITYSTATE | 目标实体描述 | nvarchar(255) | 255 |  |  |

### 477. `T_BAS_ENTERPRISEINDUSTRY` — T_BAS_ENTERPRISEINDUSTRY(企业所属行业表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | varchar(36) | 36 | ✓ |  |
| 2 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 3 | FINDUSTRY | FINDUSTRY | int | - |  |  |

### 478. `T_BAS_ENTERPRISENEEDS` — T_BAS_ENTERPRISENEEDS(企业需求表)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FNUMBER | 需求编号 | varchar(36) | 36 | ✓ |  |
| 3 | FVERSION | 产品版本 | nvarchar(30) | 30 |  |  |
| 4 | FTREATMENT | 处理方式 | char(1) | 1 |  |  |
| 5 | FDOMAIN | 所属领域 | int | - |  |  |
| 6 | FURGENCY | 紧急程度 | char(1) | 1 |  |  |
| 7 | FTELEPHONE | 联系电话 | nvarchar(50) | 50 |  |  |
| 8 | FCREATORID | 创建人 | int | - |  |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FMODIFIERID | 修改人 | int | - |  |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FAUDITID | 审核人 | int | - |  |  |
| 13 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 14 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 15 | FDEALSTATUS | 处理状态 | char(1) | 1 |  |  |
| 16 | FDOMAINNEW | 所属领域新 | nvarchar(100) | 100 |  |  |

### 479. `T_BAS_ENTERPRISENEEDS_L` — T_BAS_ENTERPRISENEEDS_L(企业需求多语言表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 唯一标识id | varchar(36) | 36 | ✓ |  |
| 2 | FID | 需求编号 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言id | int | - | ✓ |  |
| 4 | FLINKMAN | 联系人 | nvarchar(50) | 50 |  |  |
| 5 | FKEYWORDS | 需求标题 | nvarchar(50) | 50 |  |  |
| 6 | FDESCRIPTION | 需求描述 | nvarchar(2000) | 2000 |  |  |

### 480. `T_BAS_EXTERNALLINKS` — T_BAS_EXTERNALLINKS(外部链接设置表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FADRESS | 链接地址 | nvarchar(2000) | 2000 |  |  |
| 3 | FICON | 图标 | image | - |  |  |
| 4 | FPLUGIN | 插件类 | varchar(2000) | 2000 |  |  |
| 5 | FISCONSOLE | 是否显示主控台 | char(1) | 1 |  |  |
| 6 | FISSYSSET | 是否内置 | char(1) | 1 |  |  |
| 7 | FISSHARE | 是否分享 | char(1) | 1 |  |  |
| 8 | FCREATORID | 创建人 | int | - |  |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FMODIFIERID | 修改人 | int | - |  |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |

### 481. `T_BAS_EXTERNALLINKS_L` — T_BAS_EXTERNALLINKS_L(外部链接设置多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 主表ID | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 显示名称 | nvarchar(100) | 100 |  |  |

### 482. `T_BAS_ExcuteStatus` — T_BAS_ExcuteStatus(集成执行情况)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FEXCUTETIME | 执行时间 | datetime | - |  |  |
| 3 | FBILLNUMBER | 业务单据映射 | int | - |  |  |
| 4 | FEXCUTESTATUS | 执行状态 | char(1) | 1 |  |  |
| 5 | FEXCUTEREMARKS | 执行情况 | nvarchar(2000) | 2000 |  |  |
| 6 | FBILLMAPNUMBER | 业务单据映射编码 | nvarchar(255) | 255 |  |  |
| 7 | FISSHOW | 是否显示 | char(1) | 1 | ✓ |  |

### 483. `T_BAS_ExcuteStatusEntry` — T_BAS_ExcuteStatusEntry(执行结果明细)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录主键 | int | - | ✓ |  |
| 2 | FID | 主键 | int | - | ✓ | PK |
| 3 | FNAME | 关键字 | nvarchar(255) | 255 |  |  |
| 4 | FSTATUS | 状态 | char(1) | 1 |  |  |
| 5 | FMESSAGE | 信息 | nvarchar(2000) | 2000 |  |  |
| 6 | FSOURCEID | 源记录内码 | nvarchar(255) | 255 |  |  |

### 484. `T_BAS_ExcuteStatus_L` — T_BAS_ExcuteStatus_L(集成执行情况)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 执行情况内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FBILLNAME | 业务单据映射名称 | nvarchar(255) | 255 |  |  |

### 485. `T_BAS_FILESERVERINFO` — T_BAS_FILESERVERINFO(文件服务器映射信息)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | INT | - | ✓ | PK |
| 2 | FK3CLOUDHOST | K3CLOUD主机 | varchar(30) | 30 | ✓ |  |
| 3 | FSCHEME | 协议 | varchar(20) | 20 | ✓ |  |
| 4 | FFILESERVERHOST | 文件服务器主机 | varchar(30) | 30 | ✓ |  |
| 5 | FPORT | 端口 | varchar(20) | 20 |  |  |
| 6 | FVIRDIR | 虚拟目录 | varchar(50) | 50 | ✓ |  |
| 7 | FUSED | 是否启用 | char(1) | 1 | ✓ |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |

### 486. `T_BAS_FILESERVICETRANHIS` — T_BAS_FILESERVICETRANHIS(文件服务已迁移附件信息)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一主键 | varchar(255) | 255 | ✓ | PK |
| 2 | FFILEID | 已迁移文件内码 | varchar(255) | 255 | ✓ |  |
| 3 | FFILENAME | 文件名 | nvarchar(255) | 255 | ✓ |  |
| 4 | FFILESTORAGETYPE | 存储类型 | char(1) | 1 |  |  |
| 5 | FFILESTORAGE | 云存储连接配置内码 | int | - | ✓ |  |
| 6 | FFILESERVERID | 文件服务器连接配置内码 | int | - | ✓ |  |
| 7 | FFILESERVERDIRID | 文件服务器目录内码 | int | - | ✓ |  |
| 8 | FLOCATIONPATH | 文件物理绝对路径 | nvarchar(500) | 500 |  |  |
| 9 | FRELATIVEPATH | 文件相对路径 | nvarchar(500) | 500 |  |  |
| 10 | FSWFLOCATIONPATH | SWF文件存储路径 | nvarchar(500) | 500 |  |  |
| 11 | FSWFCOUNT | SWF文件个数 | int | - |  |  |
| 12 | FTRANSFERDATE | 迁移日期 | datetime | - |  |  |
| 13 | FPreviewFilePath | 预览文件路径 | nvarchar(500) | 500 |  |  |
| 14 | FThumbnailId | 缩略图编码 | VARCHAR(255) | 255 |  |  |

### 487. `T_BAS_FILTERSCHEME` — T_BAS_FILTERSCHEME(过滤方案)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSchemeID | 方案编码 (fschemeid) | varchar(50) | 50 | ✓ |  |
| 2 | FFORMID | 业务对象编码 (fformid) | varchar(255) | 255 | ✓ |  |
| 3 | FSCHEMENAME | 方案名 (fschemename) | nvarchar(100) | 100 | ✓ |  |
| 4 | FUSERID | 所属用户 (fuserid) | int | - | ✓ |  |
| 5 | FISDEFAULT | 默认方案 (fisdefault) | char(1) | 1 | ✓ |  |
| 6 | FSCHEME | 方案内容 | xml | - |  |  |
| 7 | FIsShare | 方案是否共享 | int | - | ✓ |  |
| 8 | FNEXTENTRYSCHEME | 是否下次进入方案 | char(1) | 1 |  |  |
| 9 | FSeq | 显示顺序 | int | - | ✓ |  |
| 10 | FSHAREUSER | 共享用户 | ntext | - |  |  |
| 11 | FISHIDE | 是否隐藏 | char(1) | 1 | ✓ |  |

### 488. `T_BAS_FILTERSCHEME_L` — T_BAS_FILTERSCHEME_L(过滤方案多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | varchar(50) | 50 | ✓ |  |
| 2 | FSCHEMEID | 方案ID | varchar(50) | 50 | ✓ |  |
| 3 | FLOCALEID | 区域码 | int | - | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(200) | 200 | ✓ |  |

### 489. `T_BAS_FLEXCOMBINATIONRULE` — T_BAS_FLEXCOMBINATIONRULE(弹性域组合规则)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FINDEX | 序号 | int | - | ✓ |  |

### 490. `T_BAS_FLEXCOMBINATION_L` — T_BAS_FLEXCOMBINATION_L(弹性域组合多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FLOCALEID | 区域码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 491. `T_BAS_FLEXVALUESDETAIL` — T_BAS_FLEXVALUESDETAIL（值集资料维度数据）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fid | 主键 | int | - | ✓ |  |
| 2 | fopcode | 编码 | nvarchar(10) | 10 |  |  |

### 492. `T_BAS_FLEXVALUESETENTRY_L` — T_BAS_FLEXVALUESETENTRY_L(值集分录多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 3 | FLOCALEID | 区域码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FDESCRIPTION | 说明 | nvarchar(50) | 50 |  |  |

### 493. `T_BAS_FLEXVALUESET_L` — T_BAS_FLEXVALUESET_L(值集多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FLOCALEID | 区域码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(30) | 30 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(200) | 200 |  |  |

### 494. `T_BAS_FLEX_L` — T_BAS_FLEX_L(弹性域多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FLOCALEID | 区域码 | int | - | ✓ |  |
| 4 | FNAME | 弹性域名称 | nvarchar(30) | 30 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(200) | 200 |  |  |

### 495. `T_BAS_FLOWCONTROL` — T_BAS_FLOWCONTROL (公有云流量控制表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一主键 | VARCHAR(36) | 36 | ✓ | PK |
| 2 | FTenantId | 租户ID | VARCHAR(36) | 36 | ✓ |  |
| 3 | FISCONTROLLED | 是否受控 | INT | - | ✓ |  |
| 4 | FCREATEDATE | 创建日期 | DATETIME | - | ✓ |  |

### 496. `T_BAS_FORGETPWDSTATISTIC` — T_BAS_FORGETPWDSTATISTIC(忘记密码使用统计)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FUSERID | 用户ID | bigint | - | ✓ |  |
| 3 | FCLIENTTYPE | 客户端类型 | int | - | ✓ |  |
| 4 | FSENDMETHOR | 发送验证码方式 | char(1) | 1 |  |  |
| 5 | FISRESETPWD | 是否修改了密码 | char(1) | 1 |  |  |
| 6 | FSTCTIME | 统计时间 | datetime | - |  |  |

### 497. `T_BAS_FORGETPWDTOKEN` — T_BAS_FORGETPWDTOKEN(忘记密码验证码)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FGUID | Guid | varchar(50) | 50 | ✓ |  |
| 3 | FSTARTTIME | 开始时间 | datetime | - |  |  |
| 4 | FENDTIME | 结束时间 | datetime | - |  |  |
| 5 | FTOKEN | 验证码 | nvarchar(10) | 10 | ✓ |  |
| 6 | FPHONEORMAIL | 手机/邮箱验证 | char(1) | 1 | ✓ |  |
| 7 | FISRIGHT | 验证结果 | char(1) | 1 | ✓ |  |
| 8 | FPHONE | 手机号 | nvarchar(50) | 50 |  |  |
| 9 | FMAIL | 邮箱 | nvarchar(100) | 100 |  |  |

### 498. `T_BAS_FORGETPWDUSER` — T_BAS_FORGETPWDUSER(忘记密码用户)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FGUID | Guid | varchar(50) | 50 | ✓ |  |
| 3 | FDBID | 数据账套ID | varchar(50) | 50 | ✓ |  |
| 4 | FUSERID | 用户ID | int | - | ✓ |  |
| 5 | FNAME | 用户名 | nvarchar(50) | 50 | ✓ |  |
| 6 | FPHONE | 手机号 | nvarchar(50) | 50 |  |  |
| 7 | FMAIL | 邮箱 | nvarchar(100) | 100 |  |  |
| 8 | FISRIGHTPHONE | 是否验证手机号 | char(1) | 1 | ✓ |  |
| 9 | FISRIGHTMAIL | 是否验证邮箱 | char(1) | 1 | ✓ |  |

### 499. `T_BAS_FORMPARAMETER` — T_BAS_FORMPARAMETER(表单界面配置参数)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | FUSERID | int | - | ✓ |  |
| 2 | FPARAOBJID | FPARAOBJID | varchar(80) | 80 | ✓ |  |
| 3 | FPARAS | FPARAS | ntext | - |  |  |

### 500. `T_BAS_FORMVIEWPARA` — T_BAS_FORMVIEWPARA(按视图存储表单界面布局)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | ID | int | - | ✓ | PK |
| 2 | FUSERID | 用户ID | int | - | ✓ |  |
| 3 | FPARAOBJID | 表单ID | varchar(80) | 80 | ✓ |  |
| 4 | FVIEWID | 视图ID | varchar(40) | 40 |  |  |
| 5 | FPARAS | 布局参数数据 | NTEXT | - |  |  |

### 501. `T_BAS_FUNCCTL` — T_BAS_FUNCCTL(网络控制功能控制表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 控制内码 | int | - | ✓ | PK |
| 2 | FFUNCID | 功能内码 | int | - | ✓ |  |
| 3 | FUSERID | 用户id | int | - | ✓ |  |
| 4 | FYEAR | 年度 | int | - | ✓ |  |
| 5 | FPERIOD | 期间 | int | - | ✓ |  |
| 6 | FROWID | 记录号 | int | - | ✓ |  |
| 7 | FSTATION | 工作站 | varchar(40) | 40 | ✓ |  |
| 8 | FTIME | 时间 | varchar(20) | 20 | ✓ |  |
| 9 | FBIZTYPE | 业务类型 | varchar(40) | 40 |  |  |

### 502. `T_BAS_FieldMapEntity` — T_BAS_FieldMapEntity（基础资料字段映射）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 内码 | int | - | ✓ |  |
| 2 | FID | 基础资料内码 | int | - | ✓ | PK |
| 3 | FSOURCEFIELDKEY | 源系统字段Key | varchar(255) | 255 |  |  |
| 4 | FDESTFIELDKEY | 目标系统字段Key | varchar(255) | 255 |  |  |
| 5 | FMATCHING | 匹配列 | char[1] | 1 |  |  |

### 503. `T_BAS_FieldMapEntity_L` — T_BAS_FieldMapEntity_L（基础资料字段映射多语言）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FEntryID | 子分录内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FSOURCEFIELDNAME | 源系统字段名称 | nvarchar(80) | 80 |  |  |
| 5 | FDESTFIELDNAME | 目标系统字段名称 | nvarchar(80) | 80 |  |  |

### 504. `T_BAS_H5USERLAYOUT` — T_BAS_H5USERLAYOUT(H5卡片式布局)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FUSERID | 用户ID | int | - | ✓ |  |
| 3 | FLAYOUTNO | 布局编码 | varchar(100) | 100 | ✓ |  |
| 4 | FLAYOUTTYPE | 布局类型 | char(1) | 1 | ✓ |  |
| 5 | FVERSION | (布局版本)FVERSION | nvarchar(10) | 10 |  |  |

### 505. `T_BAS_HAMONITORMAIL` — T_BAS_HAMONITORMAIL

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FDATETIME | 发送时间 | datetime | - |  |  |
| 3 | FTITLE | 邮件标题 | nvarchar(50) | 50 |  |  |
| 4 | FCONTENT | 邮件内容 | nvarchar(255) | 255 |  |  |
| 5 | FRECEIVER | 接收人 | nvarchar(50) | 50 |  |  |
| 6 | FSTATUS | 发送状态 | nvarchar(50) | 50 |  |  |

### 506. `T_BAS_HRCLOUDLOG` — T_BAS_HRCLOUDLOG(同步SHRlog日志)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FTYPE | 资料类型 | varchar(36) | 36 | ✓ |  |
| 3 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 4 | FOPERATIONTYPE | 操作操作 | char(1) | 1 | ✓ |  |
| 5 | FSTATUS | 同步状态 | char(1) | 1 | ✓ |  |
| 6 | FWAY | 同步方式 | char(1) | 1 | ✓ |  |
| 7 | FREASON | 失败原因 | nvarchar(255) | 255 | ✓ |  |
| 8 | FTIME | 同步时间 | datetime | - |  |  |
| 9 | FISREAD | 是否已读 | char(1) | 1 | ✓ |  |

### 507. `T_BAS_HRCLOUDLOG_H` — T_BAS_HRCLOUDLOG_H(同步SHRlog历史日志)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FTYPE | 资料类型 | varchar(36) | 36 | ✓ |  |
| 3 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 4 | FOPERATIONTYPE | 操作操作 | char(1) | 1 | ✓ |  |
| 5 | FSTATUS | 同步状态 | char(1) | 1 | ✓ |  |
| 6 | FWAY | 同步方式 | char(1) | 1 | ✓ |  |
| 7 | FREASON | 失败原因 | nvarchar(255) | 255 | ✓ |  |
| 8 | FTIME | 同步时间 | datetime | - |  |  |

### 508. `T_BAS_HRCLOUDLOG_H_L` — T_BAS_HRCLOUDLOG_H_L(同步SHRlog日志多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识(FPKID) | int | - | ✓ |  |
| 2 | FID | 关联内码(FID) | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言代码(FLOCALEID) | int | - | ✓ |  |
| 4 | FNAME | 名称(FNAME) | nvarchar(255) | 255 | ✓ |  |

### 509. `T_BAS_HRCLOUDLOG_L` — T_BAS_HRCLOUDLOG_L(同步SHRlog日志多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识(FPKID) | int | - | ✓ |  |
| 2 | FID | 关联内码(FID) | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言代码(FLOCALEID) | int | - | ✓ |  |
| 4 | FNAME | 名称(FNAME) | nvarchar(255) | 255 | ✓ |  |

### 510. `T_BAS_HRCLOUDMAPPING4C` — T_BAS_HRCLOUDMAPPING4C(HR和K3Cloud薪资映射表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMAPID | 内码 | int | - | ✓ |  |
| 2 | FSHRID | SHR内码 | varchar(44) | 44 | ✓ |  |
| 3 | FID | 薪资内码 | int | - | ✓ | PK |
| 4 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 5 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 6 | FPERIOD | 薪酬期间 | nvarchar(255) | 255 | ✓ |  |

### 511. `T_BAS_HRCLOUDMAPPING4C_L` — T_BAS_HRCLOUDMAPPING4C_L(HR和K3Cloud薪资映射多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识(FPKID) | int | - | ✓ |  |
| 2 | FMAPID | 关联内码(FID) | int | - | ✓ |  |
| 3 | FLOCALEID | 语言代码(FLOCALEID) | int | - | ✓ |  |
| 4 | FNAME | 名称(FNAME) | nvarchar(255) | 255 | ✓ |  |

### 512. `T_BAS_HRCLOUDMAPPING4D` — T_BAS_HRCLOUDMAPPING4D(HR和K3Cloud部门映射表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMAPID | 内码 | int | - | ✓ |  |
| 2 | FSHRID | SHR内码 | varchar(44) | 44 | ✓ |  |
| 3 | FDEPTID | 部门内码 | int | - | ✓ |  |
| 4 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 5 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 6 | FERPCODE | 所属ERP组织 | nvarchar(255) | 255 | ✓ |  |

### 513. `T_BAS_HRCLOUDMAPPING4D_L` — T_BAS_HRCLOUDMAPPING4D_L(HR和K3Cloud部门映射多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识(FPKID) | int | - | ✓ |  |
| 2 | FMAPID | 关联内码(FID) | int | - | ✓ |  |
| 3 | FLOCALEID | 语言代码(FLOCALEID) | int | - | ✓ |  |
| 4 | FNAME | 名称(FNAME) | nvarchar(255) | 255 | ✓ |  |

### 514. `T_BAS_HRCLOUDMAPPING4E` — T_BAS_HRCLOUDMAPPING4E(HR和K3Cloud员工映射表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMAPID | 内码 | int | - | ✓ |  |
| 2 | FSHRID | SHR内码 | varchar(44) | 44 | ✓ |  |
| 3 | FID | 员工内码 | int | - | ✓ | PK |
| 4 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 5 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |

### 515. `T_BAS_HRCLOUDMAPPING4E_L` — T_BAS_HRCLOUDMAPPING4E_L(HR和K3Cloud员工映射多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识(FPKID) | int | - | ✓ |  |
| 2 | FMAPID | 关联内码(FID) | int | - | ✓ |  |
| 3 | FLOCALEID | 语言代码(FLOCALEID) | int | - | ✓ |  |
| 4 | FNAME | 名称(FNAME) | nvarchar(255) | 255 | ✓ |  |

### 516. `T_BAS_HRCLOUDMAPPING4H` — T_BAS_HRCLOUDMAPPING4H(HR和K3Cloud岗位映射表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMAPID | 内码 | int | - | ✓ |  |
| 2 | FSHRID | SHR内码 | varchar(44) | 44 | ✓ |  |
| 3 | FPOSTID | 岗位内码 | int | - | ✓ |  |
| 4 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 5 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |

### 517. `T_BAS_HRCLOUDMAPPING4H_L` — T_BAS_HRCLOUDMAPPING4H_L(HR和K3Cloud岗位映射多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识(FPKID) | int | - | ✓ |  |
| 2 | FMAPID | 关联内码(FID) | int | - | ✓ |  |
| 3 | FLOCALEID | 语言代码(FLOCALEID) | int | - | ✓ |  |
| 4 | FNAME | 名称(FNAME) | nvarchar(255) | 255 | ✓ |  |

### 518. `T_BAS_HRCLOUDMAPPING4I` — T_BAS_HRCLOUDMAPPING4I(HR和K3Cloud薪资项映射表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMAPID | 内码 | int | - | ✓ |  |
| 2 | FSHRID | SHR内码 | varchar(44) | 44 | ✓ |  |
| 3 | FID | 薪资项内码 | int | - | ✓ | PK |
| 4 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 5 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |

### 519. `T_BAS_HRCLOUDMAPPING4I_L` — T_BAS_HRCLOUDMAPPING4I_L(HR和K3Cloud薪资项映射多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识(FPKID) | int | - | ✓ |  |
| 2 | FMAPID | 关联内码(FID) | int | - | ✓ |  |
| 3 | FLOCALEID | 语言代码(FLOCALEID) | int | - | ✓ |  |
| 4 | FNAME | 名称(FNAME) | nvarchar(255) | 255 | ✓ |  |

### 520. `T_BAS_HRCLOUDMAPPING4P` — T_BAS_HRCLOUDMAPPING4P(HR和K3Cloud人员映射表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMAPID | 内码 | int | - | ✓ |  |
| 2 | FSHRID | SHR内码 | varchar(44) | 44 | ✓ |  |
| 3 | FPERSONID | 人员内码 | int | - | ✓ |  |
| 4 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 5 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |

### 521. `T_BAS_HRCLOUDMAPPING4P_L` — T_BAS_HRCLOUDMAPPING4P_L(HR和K3Cloud人员映射多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识(FPKID) | int | - | ✓ |  |
| 2 | FMAPID | 关联内码(FID) | int | - | ✓ |  |
| 3 | FLOCALEID | 语言代码(FLOCALEID) | int | - | ✓ |  |
| 4 | FNAME | 名称(FNAME) | nvarchar(255) | 255 | ✓ |  |

### 522. `T_BAS_HRCLOUDMAPPING4S` — T_BAS_HRCLOUDMAPPING4S(HR和K3Cloud任岗映射表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMAPID | 内码 | int | - | ✓ |  |
| 2 | FSHRID | SHR内码 | varchar(44) | 44 | ✓ |  |
| 3 | FSTAFFID | 任岗内码 | int | - | ✓ |  |
| 4 | FNUMBER | 编码 | nvarchar(255) | 255 | ✓ |  |
| 5 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |

### 523. `T_BAS_HRCLOUDMAPPING4S_L` — T_BAS_HRCLOUDMAPPING4S_L(HR和K3Cloud任岗映射多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识(FPKID) | int | - | ✓ |  |
| 2 | FMAPID | 关联内码(FID) | int | - | ✓ |  |
| 3 | FLOCALEID | 语言代码(FLOCALEID) | int | - | ✓ |  |
| 4 | FNAME | 名称(FNAME) | nvarchar(255) | 255 | ✓ |  |

### 524. `T_BAS_ICPLUGININFO` — T_BAS_ICPLUGININFO(用户行为分析插件表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FPLUGIN | 插件 | varchar(255) | 255 | ✓ |  |
| 3 | FMemo | 备注 | nvarchar(255) | 255 |  |  |
| 4 | FStatus | 状态 | char(1) | 1 | ✓ |  |

### 525. `T_BAS_IMAGEPAGEVIEW` — T_BAS_IMAGEPAGEVIEW(图片轮播)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FLINK | 跳转地址 | nvarchar(255) | 255 | ✓ |  |
| 3 | FIMAGE | 显示图片 | image | - |  |  |
| 4 | FPUBLISHER | 发布人 | nvarchar(50) | 50 |  |  |
| 5 | FPUBLISHDATE | 发布时间 | datetime | - |  |  |
| 6 | FPUBLISHSTATUS | 发布状态 | char(1) | 1 |  |  |
| 7 | FCREATORID | 创建人 | int | - |  |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |

### 526. `T_BAS_IMAGEPAGEVIEW_L` — T_BAS_IMAGEPAGEVIEW_L(图片轮播多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 轮播图片内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言ID | int | - | ✓ |  |
| 4 | FTITLE | 标题 | nvarchar(255) | 255 | ✓ |  |

### 527. `T_BAS_IMPORTANTNOTICE` — T_BAS_IMPORTANTNOTICE(重要公告表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FTITLE | 标题 | nvarchar(100) | 100 | ✓ |  |
| 3 | FNOTICETYPE | 类别 | char(1) | 1 | ✓ |  |
| 4 | FIMAGE | 图片 | image | - |  |  |
| 5 | FCONTENT | 内容 | ntext | - |  |  |
| 6 | FPUBLISHER | 发布人 | nvarchar(100) | 100 | ✓ |  |
| 7 | FPUBLISHDATE | 发布日期 | datetime | - |  |  |
| 8 | FPUBLISHSTATUS | 发布状态 | char(1) | 1 | ✓ |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FCREATORID | 创建人 | int | - |  |  |
| 11 | FIMAGEFILESERVER | 文件ID | nvarchar(50) | 50 |  |  |
| 12 | FLOCALEID | 语言ID | int | - |  |  |

### 528. `T_BAS_IMPORTFIELDDESCRIPTION` — T_BAS_IMPORTFIELDDESCRIPTION(Cloud升级引入引出字段来源表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FEntryID主键 | int | - | ✓ | PK |
| 2 | FTABLEID | 主表ID | int | - |  |  |
| 3 | FFIELDNAME | 字段名 | varchar(80) | 80 |  |  |
| 4 | FFIELDTYPE | 字段类型 | varchar(50) | 50 |  |  |
| 5 | FFIELDLENGTH | 字段长度 | int | - |  |  |
| 6 | FDESCRIPTION | 字段中文名 | nvarchar(255) | 255 |  |  |
| 7 | FFIELDNOTE | 字段描述 | nvarchar(255) | 255 |  |  |
| 8 | FLOOKUPTYPE | 基础资料字段类型 | smallint | - |  |  |
| 9 | FLOOKUPRELATION | 基础资料时数据库表的连接信息 | varchar(512) | 512 |  |  |
| 10 | FLOOKUPFIELD | 基础资料关联的获取字段信息 | varchar(512) | 512 |  |  |

### 529. `T_BAS_IMPORTTABLEDESCRIPTION` — T_BAS_IMPORTTABLEDESCRIPTION(Cloud升级引入引出数据来源表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTABLEID | 表ID(主键) | int | - | ✓ |  |
| 2 | FTABLENAME | 表名 | varchar(255) | 255 |  |  |
| 3 | FDESCRIPTION | 数据源表中文名 | nvarchar(255) | 255 |  |  |
| 4 | FTABLENOTE | 数据源表的详细描述 | nvarchar(255) | 255 |  |  |
| 5 | FTYPE | 数据源类型 | smallint | - |  |  |
| 6 | FSUBSYSTEMID | 子系统ID | int | - |  |  |
| 7 | FPARENTID | 父对象ID | int | - |  |  |
| 8 | FPKFIELDNAME | 主键字段 | varchar(255) | 255 |  |  |
| 9 | FMETHODNAME | 方法名 | varchar(80) | 80 |  |  |
| 10 | FPARAMS | 参数 | nvarchar(255) | 255 |  |  |

### 530. `T_BAS_IMPORTTEMPLATESETS` — T_BAS_IMPORTTEMPLATESETS（引入模板设置）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FFORMID | 业务对象 | varchar(80) | 80 |  |  |
| 3 | FCREATORID | 用户 | int | - |  |  |
| 4 | FCONFIGDATA | 配置数据 | ntext | - |  |  |
| 5 | FVERSION | 版本 | varchar(100) | 100 |  |  |

### 531. `T_BAS_IMPPROJCHECKDS` — T_BAS_IMPPROJCHECKDS(实施项目检查依赖项)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 实施项目检查依赖项ID | int | - | ✓ | PK |
| 2 | FEntryID | 分录ID | int | - | ✓ |  |
| 3 | FOBJECTTYPEID | 业务对象 | varchar(36) | 36 | ✓ |  |
| 4 | FMustChoose | 必选 | char(1) | 1 | ✓ |  |
| 5 | FCreatorID | 创建人 | int | - |  |  |
| 6 | FCreateDate | 创建时间 | datetime | - |  |  |

### 532. `T_BAS_IMPPROJCHECKPROP` — T_BAS_IMPPROJCHECKPROP(实施项目检查项属性)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 属性ID | int | - | ✓ | PK |
| 2 | FOBJECTTYPEID | 业务对象 | varchar(36) | 36 | ✓ |  |
| 3 | FSUBSYSID | 子系统 | varchar(36) | 36 | ✓ |  |
| 4 | FPRIORITY | 优先级 | int | - | ✓ |  |
| 5 | FTaskGuide | 任务指南 | image | - |  |  |

### 533. `T_BAS_IMPPROJCHECKS` — T_BAS_IMPPROJCHECKS(实施项目检查项)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 实施项目检查项内码 | int | - | ✓ | PK |
| 2 | FSUBSYSID | 子系统 | VARCHAR(36) | 36 | ✓ |  |
| 3 | FOBJECTTYPEID | 业务对象 | VARCHAR(36) | 36 | ✓ |  |

### 534. `T_BAS_IMPPROJECT` — T_BAS_IMPPROJECT(实施项目)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 项目ID | INT | - | ✓ | PK |
| 2 | FNumber | 项目内码 | nvarchar(50) | 50 | ✓ |  |
| 3 | FOnlineTime | 上线时间 | datetime | - |  |  |
| 4 | FStatus | 项目状态 | char(1) | 1 | ✓ |  |
| 5 | FDESCRIPTION | 项目描述 | nvarchar(255) | 255 |  |  |

### 535. `T_BAS_IMPPROJECTASK` — T_BAS_IMPPROJECTASK(实施项目任务表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 任务内码 | int | - | ✓ | PK |
| 2 | FSeq | 顺序 | int | - | ✓ |  |
| 3 | FProjectId | 项目ID | int | - | ✓ |  |
| 4 | FTaskType | 任务类型 | char(1) | 1 | ✓ |  |
| 5 | FSubsystemId | 子系统内码 | varchar(36) | 36 | ✓ |  |
| 6 | FObjectTypeId | 业务对象内码 | varchar(36) | 36 | ✓ |  |
| 7 | FONLINETIME | 上线时间 | datetime | - |  |  |
| 8 | FCompleteDate | 完成时间 | datetime | - |  |  |
| 9 | FUSERID | 关联用户 | int | - | ✓ |  |
| 10 | FORGID | 关联组织 | int | - | ✓ |  |
| 11 | FStatus | 任务状态 | char(1) | 1 | ✓ |  |

### 536. `T_BAS_IMPPROJECTNOTICE` — T_BAS_IMPPROJECTNOTICE(实施项目说明）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | FID | INT | - | ✓ | PK |
| 3 | FLOCALEID | 多语言内码 | int | - | ✓ |  |
| 4 | FContent | 实施项目说明 | xml | - |  |  |

### 537. `T_BAS_IMPPROJECT_L` — T_BAS_IMPPROJECT_L(实施项目多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | FID | INT | - | ✓ | PK |
| 3 | FLOCALEID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 项目名称 | nvarchar(50) | 50 | ✓ |  |

### 538. `T_BAS_INDUSTRY` — T_BAS_INDUSTRY(行业领域信息表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(60) | 60 | ✓ |  |
| 3 | FLEVELNO | 层级码 | nvarchar(100) | 100 |  |  |
| 4 | FPARENTID | 上级行业 | int | - |  |  |
| 5 | FORDER | 排序 | int | - |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FDOCUMENTSTATUS | 数据状态 | varchar(1) | 1 |  |  |
| 8 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 |  |  |
| 9 | FCREATORID | 创建人 | int | - |  |  |
| 10 | FSTAMP | 时间戳 | bigint | - |  |  |

### 539. `T_BAS_INDUSTRY_L` — T_BAS_INDUSTRY_L(行业领域信息多语言表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识 | int | - | ✓ |  |
| 2 | FID | 行业内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 5 | FREMARK | 行业描述 | nvarchar(1000) | 1000 |  |  |

### 540. `T_BAS_INFOCOLLECTION` — T_BAS_INFOCOLLECTION(信息收集表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FTYPE | 类型 | int | - | ✓ |  |
| 3 | FContent | 内容 | ntext | - |  |  |
| 4 | FDateTime | 收集时间 | datetime | - |  |  |

### 541. `T_BAS_INFOCOMREG` — T_BAS_INFOCOMREG(主控信息组件注册表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fid | 内码 | int | - | ✓ |  |
| 2 | fdocumentstatus | 文档状态 | varchar(1) | 1 | ✓ |  |
| 3 | fforbidstatus | 禁用标记 | varchar(1) | 1 | ✓ |  |
| 4 | fnumber | 编码 | nvarchar(255) | 255 | ✓ |  |
| 5 | fgroupid | 组内码 | varchar(36) | 36 | ✓ |  |
| 6 | finfocomnumber | 信息组件编码 | nvarchar(255) | 255 |  |  |
| 7 | finfocomparamnumber | 信息组件参数编码 | nvarchar(255) | 255 |  |  |
| 8 | fsubsystemid | 所属子系统 | varchar(36) | 36 | ✓ |  |
| 9 | finfocomparamid | 组件参数表单内码 | varchar(36) | 36 | ✓ |  |
| 10 | finfocomid | 组件表单内码 | varchar(36) | 36 | ✓ |  |

### 542. `T_BAS_INFOCOMREG_L` — T_BAS_INFOCOMREG_L(主控台信息组件注册语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fpkid | fpkid(语言表内码) | int | - | ✓ |  |
| 2 | fid | fid(内码) | int | - | ✓ |  |
| 3 | flocaleid | flocaleid(语言内码) | int | - | ✓ |  |
| 4 | fname | fname(名称) | nvarchar(255) | 255 | ✓ |  |

### 543. `T_BAS_INFORECEIVERRECORD` — T_BAS_INFORECEIVERRECORD(资讯接收用户记录表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FInformationId | 资讯Id | int | - | ✓ |  |
| 3 | FUserId | 用户Id | int | - | ✓ |  |
| 4 | FShowTime | 推送时间 | datetime | - | ✓ |  |

### 544. `T_BAS_INFORMATIONFACTOR` — T_BAS_INFORMATIONFACTOR(云短信编码信息)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FENCRYFACTOR | 短信编码 | varchar(36) | 36 |  |  |

### 545. `T_BAS_INFORMATIONFACTORCONCLE` — T_BAS_INFORMATIONFACTORCONCLE(云短信统计记录信息)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FENCRYFACTOR | 编码信息 | varchar(36) | 36 |  |  |

### 546. `T_BAS_INITGUIDE` — T_BAS_INITGUIDE(初始化向导状态表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FGUIDEFORMID | 初始化向导单据Id | varchar(50) | 50 | ✓ |  |
| 3 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 4 | FMODIFIERID | 修改人 | int | - |  |  |
| 5 | FMODIFYDATE | 修改时间 | datetime | - |  |  |

### 547. `T_BAS_INITGUIDEBASICDATA` — T_BAS_INITGUIDEBASICDATA(初始化向导基础资料表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FGUIDEFORMID | 初始化向导单据Id | varchar(50) | 50 | ✓ |  |
| 3 | FBSICDATAFORMID | 基础资料表单ID | varchar(50) | 50 | ✓ |  |
| 4 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 5 | FDATASITUATION | 数据情况 | char(1) | 1 |  |  |
| 6 | FMODIFIERID | 修改人ID | int | - |  |  |
| 7 | FMODIFYDATE | 修改时间 | datetime | - |  |  |
| 8 | FISELASTICDOMAIN | 是否弹性域 | char(1) | 1 |  |  |

### 548. `T_BAS_INITGUIDEBASICDATA_L` — T_BAS_INITGUIDEBASICDATA_L(初始化向导基础资料多语言表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 基础资料维护表内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言类型内码 | int | - |  |  |
| 4 | FBSICDATAFORMNAME | 基础资料表单名称 | nvarchar(50) | 50 |  |  |
| 5 | FDESCRIPTION | 说明 | nvarchar(500) | 500 |  |  |

### 549. `T_BAS_INITGUIDESTEP` — T_BAS_INITGUIDESTEP(初始化向导步骤表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FGUIDEFORMID | 初始化向导单据Id | varchar(50) | 50 | ✓ |  |
| 3 | FSTEPID | 步骤Id | varchar(50) | 50 | ✓ |  |
| 4 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 5 | FMODIFIERID | 修改人 | int | - |  |  |
| 6 | FMODIFYDATE | 修改时间 | datetime | - |  |  |

### 550. `T_BAS_INITIMPLSTASTICS` — T_BAS_INITIMPLSTASTICS(实施工具大数据统计表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FUSERID | 用户ID | bigint | - | ✓ |  |
| 3 | FINITNAME | 实施工具名称 | varchar(50) | 50 | ✓ |  |
| 4 | FPASSPORTID | 通行证ID | varchar(36) | 36 |  |  |
| 5 | FCLIENTTYPE | 登陆端类型 | varchar(50) | 50 |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |

### 551. `T_BAS_INTEGRATIONPLUGIN` — T_BAS_INTEGRATIONPLUGIN(集成平台插件表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FPLUGIN | 插件 | varchar(255) | 255 | ✓ |  |
| 3 | FMEMO | 备注 | nvarchar(255) | 255 |  |  |
| 4 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 5 | FOBJECTTYPEID | 业务对象 | varchar(36) | 36 | ✓ |  |

### 552. `T_BAS_INTERPOSEMESINFO` — T_BAS_INTERPOSEMESINFO(云短信信息)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标识 | int | - | ✓ | PK |
| 2 | FUPDATETIME | 更新时间 | datetime | - |  |  |
| 3 | FSMSCODE | 短信编码 | varchar(200) | 200 |  |  |
| 4 | FTENANTID | 租户ID | varchar(36) | 36 |  |  |

### 553. `T_BAS_INVALIDBILLCODERULE` — T_BAS_INVALIDBILLCODERULE(禁止定义编码规则业务对象表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FORMID | 业务对象Id | varchar(50) | 50 | ✓ |  |

### 554. `T_BAS_IntegrateCycle` — T_BAS_IntegrateCycle（执行周期）

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 代码 | varchar(80) | 80 | ✓ |  |
| 3 | FUNIT | 执行周期单位 | char(1) | 1 |  |  |
| 4 | FEXECUTETIME | 执行时间 | datetime | - |  |  |
| 5 | FBEGINTIME | 开始时间 | datetime | - |  |  |
| 6 | FENDTIME | 结束日期 | datetime | - |  |  |
| 7 | FDURATION | 重复执行持续时间 | int | - |  |  |
| 8 | FREPEATINTERVAL | 重复执行间隔时间 | int | - |  |  |
| 9 | FISENDDATE | 选择结束日期 | char(1) | 1 |  |  |

### 555. `T_BAS_IntegrateCycleForDay` — T_BAS_IntegrateCycleForDay（执行周期以天为单位）

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDAILYID | 内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FREPEATINTERVAL | 间隔日期 | int | - |  |  |
| 4 | FINTERVALTIME | 时间周期 | datetime | - |  |  |
| 5 | FISEXECUTEONETIME | 每天执行频率 | char(1) | 1 |  |  |
| 6 | FBEGINTIMEBYDAY | 开始时间 | datetime | - |  |  |
| 7 | FENDTIMEBYDAY | 结束时间 | datetime | - |  |  |
| 8 | FHOUR | 间隔时间 | int | - |  |  |

### 556. `T_BAS_IntegrateCycleForMonth` — T_BAS_IntegrateCycleForMonth（监控周期以月为单位）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMONTHID | 内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FORDINALDAY | 间隔天数 | int | - |  |  |
| 4 | FMoonWeek | 周次 | char(1) | 1 |  |  |
| 5 | FORDINALWEEKDAY | 月次 | char(1) | 1 |  |  |
| 6 | FMONTHDATETYPE | 执行周期周次日期类型 | char(1) | 1 |  |  |
| 7 | FORDINALWEEK | 相隔周次 | varchar(80) | 80 |  |  |

### 557. `T_BAS_IntegrateCycleForWeek` — T_BAS_IntegrateCycleForWeek(监控周期以周为单位)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FWEEKID | 内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FMONDAY | 星期一 | char(1) | 1 |  |  |
| 4 | FTUESDAY | 星期二 | char(1) | 1 |  |  |
| 5 | FWEDNESDAY | 星期三 | char(1) | 1 |  |  |
| 6 | FTHURSDAY | 星期四 | char(1) | 1 |  |  |
| 7 | FFRILDAY | 星期五 | char(1) | 1 |  |  |
| 8 | FSATURDAY | 星期六 | char(1) | 1 |  |  |
| 9 | FSUNDAY | 星期天 | char(1) | 1 |  |  |
| 10 | FREPEATINTERVAL | 间隔时间 | int | - |  |  |

### 558. `T_BAS_IntegrateCycle_L` — T_BAS_IntegrateCycle_L（执行周期）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 基础资料映射内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FWARNINFO | 执行周期说明 | nvarchar(255) | 255 |  |  |

### 559. `T_BAS_LANGTEXTTRANRECORD` — T_BAS_LANGTEXTTRANRECORD(多语言文本翻译修改记录)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FFormId | 业务对象标识 | varchar(36) | 36 |  |  |
| 3 | FPrimaryKeyValue | 主键值 | varchar(128) | 128 |  |  |
| 4 | FEntryPrimaryKeyValue | 分录主键值 | varchar(128) | 128 |  |  |
| 5 | FMultiLangKey | 多语言字段标识 | varchar(128) | 128 |  |  |
| 6 | FDestLocaleId | 目标LCID | int | - |  |  |
| 7 | FSrcLocaleId | 来源LCID | int | - |  |  |
| 8 | FSrcValue | 来源语言值 | ntext | - |  |  |
| 9 | FDestValue | 目标语言值 | ntext | - |  |  |
| 10 | FModifierId | 修改人 | int | - |  |  |
| 11 | FModifyDate | 修改日期 | datetime | - |  |  |

### 560. `T_BAS_LAYOUT` — T_BAS_LAYOUT（布局表）

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvchar(30) | 30 |  |  |
| 3 | FValue | 布局值 | ntext | - |  |  |
| 4 | FTEMPLATEID | 模板ID | bigint | - |  |  |
| 5 | FImage | 预览图 | Image | - |  |  |
| 6 | FISTemplate | 是否为模板 | char(1) | 1 | ✓ |  |
| 7 | FCREATORID | 创建人 | int | - |  |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 9 | FMODIFIERID | 修改人 | int | - |  |  |
| 10 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 11 | FISDEFAULT | 系统预置 | char(1) | 1 | ✓ |  |
| 12 | FFORMID | 主页FormId | varchar(50) | 50 |  |  |
| 13 | FIsHtml | 是否html专属 | char(1) | 1 |  |  |

### 561. `T_BAS_LAYOUTUSER` — T_BAS_LAYOUTUSER(用户布局表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTITYID | 主键ID | bigint | - | ✓ |  |
| 2 | FID | 布局ID | bigint | - | ✓ | PK |
| 3 | FUSERID | 用户内码 | int | - | ✓ |  |

### 562. `T_BAS_LAYOUT_L` — T_BAS_LAYOUT_L（布局多语言表）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | bigint | - | ✓ |  |
| 2 | FID | 布局ID | bigint | - | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 布局名称 | nvarchar(255) | 255 | ✓ |  |

### 563. `T_BAS_LICIMPORTRECORDING` — T_BAS_LICIMPORTRECORDING(许可引入记录)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK |
| 2 | FPACKAGEID | LIC包ID | varchar(36) | 36 |  |  |
| 3 | FCREATETIME | 创建时间 | datetime | - | ✓ |  |
| 4 | FCREATORID | 创建者ID | bigint | - | ✓ |  |
| 5 | FLICTYPE | 许可类型 | int | - | ✓ |  |

### 564. `T_BAS_LIGHTAPPS` — T_BAS_LIGHTAPPS(轻应用）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FAPPID | AppID | varchar(50) | 50 |  |  |
| 3 | FNAME | 应用名称 | nvarchar(50) | 50 |  |  |
| 4 | FAPPSECRET | 应用密钥 | varchar(512) | 512 |  |  |

### 565. `T_BAS_LOG` — T_BAS_LOG(操作日志表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLOGID | 日志id | varchar(44) | 44 | ✓ |  |
| 2 | FDATE | 日期 | datetime | - |  |  |
| 3 | FUSERID | 用户id | int | - |  |  |
| 4 | FFORMID | 表单id | varchar(60) | 60 |  |  |
| 5 | FOPERATIONID | 操作码 | varchar(60) | 60 |  |  |
| 6 | FOPERATIONTYPE | 操作类型 | varchar(60) | 60 |  |  |
| 7 | FDESCRIPTION | 操作描述 | varchar(255) | 255 |  |  |
| 8 | FMACHINENAME | 操作机器 | varchar(70) | 70 |  |  |
| 9 | FIPADDRESS | 操作机器的ip | varchar(40) | 40 |  |  |

### 566. `T_BAS_MAILACCOUNT` — T_BAS_MAILACCOUNT(邮件帐户)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FUserId | 用户ID | bigint | - | ✓ |  |
| 3 | FORGID | 组织（未使用） | int | - | ✓ |  |
| 4 | FAccount | 帐户名称 | varchar(100) | 100 | ✓ |  |
| 5 | FEmailAddress | 邮件地址 | varchar(100) | 100 | ✓ |  |
| 6 | FUserName | 用户名 | varchar(100) | 100 | ✓ |  |
| 7 | FPassword | 密码 | varchar(255) | 255 |  |  |
| 8 | FSendMailServer | 发送邮件服务器 | int | - |  |  |
| 9 | FMessageType | 邮件类型(作废) | char(1) | 1 | ✓ |  |
| 10 | FIncomingMailServer | 接收服务器地址(作废) | varchar(100) | 100 |  |  |
| 11 | FOutgoingMailServer | 发送服务器地址(作废) | varchar(100) | 100 | ✓ |  |
| 12 | FSMTPPORT | SMTP端口号(作废) | int | - | ✓ |  |
| 13 | FIsDefault | 是否默认帐户 | char(1) | 1 | ✓ |  |

### 567. `T_BAS_MAILDEFAULTSET` — T_BAS_MAILDEFAULTSET(邮件缺省设置) 3.0 使用，5.0作废

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FORGID | 组织 | int | - | ✓ |  |
| 3 | FMessageType | 邮件类型 | char(1) | 1 | ✓ |  |
| 4 | FIncomingMailServer | 接收服务器地址 | varchar(100) | 100 |  |  |
| 5 | FOutgoingMailServer | 发送服务器地址 | varchar(100) | 100 | ✓ |  |
| 6 | FSMTPPORT | SMTP端口号 | int | - | ✓ |  |

### 568. `T_BAS_MOBILEFUNCGROUP` — T_BAS_MOBILEFUNCGROUP(移动功能分组信息)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(50) | 50 | ✓ |  |
| 3 | FSEQ | 显示序号 | int | - | ✓ |  |
| 4 | FISDEFAULT | 预设分组 | char(1) | 1 | ✓ |  |
| 5 | FISPAD | 是否Pad分组 | char(1) | 1 | ✓ |  |

### 569. `T_BAS_MOBILEFUNCGROUP_L` — T_BAS_MOBILEFUNCGROUP_L(移动功能分组信息多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 分组内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 570. `T_BAS_MOBILEWXMENU` — T_BAS_MOBILEWXMENU(微信菜单)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FMENULEVEL | 菜单级次 | varchar(2) | 2 | ✓ |  |
| 3 | FPARENTMENU | 父菜单 | bigint | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(20) | 20 | ✓ |  |
| 5 | FOBJECTID | 业务对象 | varchar(36) | 36 | ✓ |  |
| 6 | FTYPE | 发布类型 | varchar(20) | 20 | ✓ |  |
| 7 | FCUSTOMPARAMS | 自定义参数 | nvarchar(100) | 100 | ✓ |  |
| 8 | FURL | 链接URL | nvarchar(200) | 200 | ✓ |  |
| 9 | FMENUTYPE | 菜单类型 | varchar(20) | 20 | ✓ |  |
| 10 | FOFFICIALACCOUNT | 公众号 | nvarchar(50) | 50 | ✓ |  |
| 11 | FAGENTID | 应用 | int | - | ✓ |  |
| 12 | FSEQ | 序号 | int | - | ✓ |  |
| 13 | FSTATUS | 发布状态 | char(1) | 1 | ✓ |  |

### 571. `T_BAS_MOBUserConsole` — T_BAS_MOBUserConsole(移动工作台默认界面配置)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FOBJECTTYPEID | 移动业务对象 | varchar(36) | 36 | ✓ |  |
| 3 | FCHECKALLUSER | 默认所有用户 | char(1) | 1 |  |  |
| 4 | FUSERID | 用户 | int | - |  |  |
| 5 | FCREATORID | 创建人 | int | - |  |  |
| 6 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 7 | FRELEASETYPE | 发布类型 | char(1) | 1 | ✓ |  |
| 8 | FBILLNO | 单据编号 | varchar(36) | 36 |  |  |

### 572. `T_BAS_MONITORINGPARAMETER` — T_BAS_MONITORINGPARAMETER(监控参数设置)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FPARAMKEY | 参数key | nvarchar(50) | 50 | ✓ |  |
| 3 | FPARAMVALUE | 参数值 | nvarchar(30) | 30 | ✓ |  |
| 4 | FHOSTID | 对应树节点id | nvarchar(255) | 255 | ✓ |  |

### 573. `T_BAS_MONITORINGPARAMETER_L` — T_BAS_MONITORINGPARAMETER_L(监控参数设置多语言)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 编码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FPARAMKEY | 参数key | nvarchar(30) | 30 | ✓ |  |
| 5 | FNAME | 参数名称 | nvarchar(255) | 255 | ✓ |  |
| 6 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 574. `T_BAS_MONITORWARNMESSAGE` — T_BAS_MONITORWARNMESSAGE(性能监控警告信息)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK |
| 2 | FCONTENT | 报警信息 | nvarchar(255) | 255 |  |  |
| 3 | FCREATETIME | 报警时间 | datetime | - | ✓ |  |
| 4 | FDETECTIONTASKID | 检测任务ID | int | - | ✓ |  |
| 5 | FWARNTYPEID | 警告类型 | int | - | ✓ |  |
| 6 | FREADSTATUS | 读取状态 | int | - | ✓ |  |
| 7 | FWARNLEVEL | 告警级别 | int | - | ✓ |  |
| 8 | FHOSTID | 服务器地址 | varchar(255) | 255 | ✓ |  |

### 575. `T_BAS_MSGSETTING2` — T_BAS_MSGSETTING（消息设置

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK |
| 2 | FTYPE | 消息类型 | char(1) | 1 |  |  |
| 3 | FSEQ | 排序序号 | int | - |  |  |

### 576. `T_BAS_MSGSETTING_L` — T_BAS_MSGSETTING_L（消息设置多语言）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | FID | int | - |  | PK |
| 3 | FLOCALEID | 语言类型 | int | - |  |  |
| 4 | FName | 消息类型名称 | nvarchar(80) | 80 |  |  |

### 577. `T_BAS_MUTEX` — T_BAS_MUTEX(网络控制功能互斥表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFUNCID | 功能id号 | int | - | ✓ |  |
| 2 | FTYPE | 关系类型 | int | - | ✓ |  |
| 3 | FFORBIDDEN | 被排斥的功能id号 | int | - | ✓ |  |

### 578. `T_BAS_MYFAVOR` — T_BAS_MYFAVOR(我的收藏夹)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 流水id (fid) | int | - | ✓ | PK |
| 2 | FFORMID | 单据id (fformid) | varchar(36) | 36 | ✓ |  |
| 3 | FUSERID | 用户id (fuserid) | int | - | ✓ |  |
| 4 | FMENUDETAILID | 明细菜单id (fmenudetailid) | varchar(36) | 36 | ✓ |  |

### 579. `T_BAS_MYFRIENDS` — T_BAS_MYFRIENDS(我的好友)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FSYSTEMUSERID | 对应系统用户ID | nvarchar(8) | 8 |  |  |
| 3 | FWEBUSERID | 对应微博用户ID | nvarchar(100) | 100 |  |  |
| 4 | FGROUPID | 分组 | varchar(20) | 20 | ✓ |  |
| 5 | FLASTCHATTIME | 最后聊天时间 | datetime | - |  |  |
| 6 | FISADDFRIEND | 是否已加入好友 | char(1) | 1 | ✓ |  |
| 7 | FADDDATETIME | 加入时间 | datetime | - |  |  |
| 8 | FUSERID | 用户 | nvarchar(8) | 8 |  |  |
| 9 | FNETWORKID | 企业邮箱地址 | nvarchar(100) | 100 |  |  |

### 580. `T_BAS_MiroBlogUser` — T_BAS_MiroBlogUser(用户的微博账号)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | FUSERID | int | - | ✓ |  |
| 2 | FMicroBlogEmail | FMicroBlogEmail(微博账号) | nvarchar(100) | 100 |  |  |
| 3 | FCustomKey | FCustomKey | nvarchar(100) | 100 |  |  |
| 4 | FCustomSecret | FCustomSecret | nvarchar(100) | 100 |  |  |

### 581. `T_BAS_NETWORKCTRLMUTEX` — T_BAS_NETWORKCTRLMUTEX(网控互斥对象表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | nvarchar(36) | 36 | ✓ | PK |
| 2 | FNetCtrlID | 网控对象 | nvarchar(36) | 36 | ✓ |  |
| 3 | FType | 网控类型 | int | - | ✓ |  |
| 4 | FMutexObjID | 互斥对象 | nvarchar(36) | 36 | ✓ |  |

### 582. `T_BAS_NETWORKCTRLRECORDS` — T_BAS_NETWORKCTRLRECORDS(网络控制监控记录表)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | nvarchar(36) | 36 | ✓ | PK |
| 2 | FNetCtrlID | 网控GUID | nvarchar(36) | 36 | ✓ |  |
| 3 | FUserID | 用户 | int | - | ✓ |  |
| 4 | FYear | 年度 | int | - | ✓ |  |
| 5 | FPeriod | 期间 | int | - | ✓ |  |
| 6 | FStation | 机器名 | nvarchar(255) | 255 | ✓ |  |
| 7 | FTime | 时间 | datetime | - | ✓ |  |
| 8 | FInterID | 业务对象内码 | nvarchar(36) | 36 | ✓ |  |
| 9 | FExecutiveOrg | 执行组织 | int | - | ✓ |  |
| 10 | FDetailFuncID | 功能ID | nvarchar(255) | 255 | ✓ |  |
| 11 | FIP | IP | nvarchar(100) | 100 | ✓ |  |
| 12 | FOperationDesc | 业务操作描述 | nvarchar(400) | 400 | ✓ |  |
| 13 | FNetCtrlType | 网控类型 | int | - | ✓ |  |
| 14 | FNumber | 编码 | nvarchar(50) | 50 | ✓ |  |
| 15 | FTOKEN | 会话标识 | nvarchar(36) | 36 |  |  |

### 583. `T_BAS_NEWFUNCTION` — T_BAS_NEWFUNCTION(新功能导读)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FDATE | 上线时间 | datetime | - | ✓ |  |
| 3 | FFUNCTIONID | 新功能ID | nvarchar(255) | 255 | ✓ |  |
| 4 | FFUNCTIONTYPE | 新功能类型 | nvarchar(30) | 30 | ✓ |  |
| 5 | FISEXPIRED | 是否过期 | char(1) | 1 | ✓ |  |
| 6 | FMAINCONSOLETYPE | 主控台类型 | nvarchar(30) | 30 | ✓ |  |

### 584. `T_BAS_NEWFUNCTION_L` — T_BAS_NEWFUNCTION_L(新功能导读多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识(FPKID) | int | - | ✓ |  |
| 2 | FID | 关联内码(FID) | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言代码(FLOCALEID) | int | - | ✓ |  |
| 4 | FTITLE | 标题 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESC | 描述 | nvarchar(255) | 255 | ✓ |  |

### 585. `T_BAS_NUMBER` — T_BAS_NUMBER（数字表）

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 数字列 | smallint | - | ✓ | PK |

### 586. `T_BAS_OBJECTRANGE` — T_BAS_OBJECTRANGE(清理向导业务对象范围)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 内码 | bigint | - | ✓ |  |
| 2 | FID | 清理向导数据内码 | bigint | - | ✓ | PK |
| 3 | FSELECTOBJECT | 选择 | char(1) | 1 |  |  |
| 4 | FSUBSYSTEMOBJECT | 子系统 | varchar(30) | 30 |  |  |
| 5 | FOBJECTOBJECT | 业务对象 | varchar(30) | 30 |  |  |
| 6 | FCLEARRULEOBJECT | 清理规则 | varchar(30) | 30 |  |  |

### 587. `T_BAS_OFTENFUNCSETTING` — T_BAS_OFTENFUNCSETTING(常用功能)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fid | 主键 | int | - | ✓ |  |
| 2 | FMasterId | 唯一标识 | int | - |  |  |
| 3 | fnumber | 编码 | nvarchar(80) | 80 |  |  |
| 4 | fthumbnailname | 缩略图 | nvarchar(80) | 80 |  |  |
| 5 | fcreatorid | 创建人 | int | - |  |  |
| 6 | fdetailfunc | 明细功能 | varchar(36) | 36 |  |  |
| 7 | FSeq | 顺序 | int | - |  |  |

### 588. `T_BAS_OFTENFUNCSETTING_L` — T_BAS_OFTENFUNCSETTING_L(常用功能)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | ID | int | - | ✓ | PK |
| 3 | flocaleid | 语言类型 | int | - | ✓ |  |
| 4 | fname | 显示名称 | nvarchar(80) | 80 |  |  |
| 5 | ffuncname | 菜单名称 | nvarchar(80) | 80 |  |  |

### 589. `T_BAS_ONLINEACTIONSTATISTIC` — T_BAS_ONLINEACTIONSTATISTIC(在线功能使用情况统计)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FACTIONTYPE | 功能 | int | - | ✓ |  |
| 3 | FSTCDATE | 统计时间 | varchar(8) | 8 | ✓ |  |

### 590. `T_BAS_OPERATELOG` — T_BAS_OPERATELOG(上机日志)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FUserId | 用户内码 | int | - | ✓ |  |
| 3 | fbizorgid | 业务组织 | int | - | ✓ |  |
| 4 | FLogonOrgId | 登录组织内码 | int | - | ✓ |  |
| 5 | FDatetime | 日志记录时间 | datetime | - | ✓ |  |
| 6 | FSubsystemId | 子系统 | varchar(36) | 36 |  |  |
| 7 | FComputerName | 客户端机器名 | nvarchar(100) | 100 | ✓ |  |
| 8 | FIPAddress | 客户端ip地址 | nvarchar(100) | 100 | ✓ |  |
| 9 | FDescription | 操作描述 | nvarchar(2000) | 2000 | ✓ |  |
| 10 | FEnvironment | 操作场景 | char(1) | 1 | ✓ |  |
| 11 | FObjectTypeId | 业务对象内码 | varchar(255) | 255 |  |  |
| 12 | FOperateName | 操作名称 | nvarchar(50) | 50 |  |  |
| 13 | FGateWayIP | 网关IP | nvarchar(100) | 100 |  |  |
| 14 | FClientIP | 客户端IP | nvarchar(100) | 100 |  |  |
| 15 | FClientType | 客户端类型 | varchar(100) | 100 |  |  |

### 591. `T_BAS_OPERATELOGBK` — T_BAS_OPERATELOGBK（上机操作日志备份）

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FUserId | 用户内码 | int | - | ✓ |  |
| 3 | fbizorgid | 业务组织 | int | - | ✓ |  |
| 4 | FLogonOrgId | 登录组织内码 | int | - | ✓ |  |
| 5 | FDatetime | 日志记录时间 | datetime | - | ✓ |  |
| 6 | FSubsystemId | 子系统 | varchar(36) | 36 |  |  |
| 7 | FComputerName | 客户端机器名 | nvarchar(100) | 100 | ✓ |  |
| 8 | FIPAddress | 客户端ip地址 | nvarchar(100) | 100 | ✓ |  |
| 9 | FDescription | 操作描述 | nvarchar(2000) | 2000 | ✓ |  |
| 10 | FEnvironment | 操作场景 | char(1) | 1 | ✓ |  |
| 11 | FObjectTypeId | 业务对象内码 | varchar(255) | 255 |  |  |
| 12 | FOperateName | 操作名称 | nvarchar(50) | 50 |  |  |
| 13 | FBKDatetime | 归档日期 | datetime | - |  |  |
| 14 | FBKUserId | 归档人 | int | - |  |  |
| 15 | FGateWayIP | 网关IP | nvarchar(100) | 100 |  |  |
| 16 | FClientIP | 客户端IP | nvarchar(100) | 100 |  |  |
| 17 | FClientType | 客户端类型 | varchar(100) | 100 |  |  |

### 592. `T_BAS_OPERATELOGBKSUB` — T_BAS_OPERATELOGBKSUB(上机操作日志备份详情)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 日志内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FENTRYID | 分录内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FBKDatetime | 备份时间 | datetime | - |  |  |
| 4 | FBKUserNAME | 备份用户 | nvarchar(255) | 255 |  |  |
| 5 | FBKUserId | 备份用户id | int | - |  |  |

### 593. `T_BAS_OPERATELOGSUB` — T_BAS_OPERATELOGSUB(上机操作日志详情)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 日志内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FENTRYID | 分录内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FUSERNAME | 用户名称 | nvarchar(50) | 50 | ✓ |  |

### 594. `T_BAS_OPERATELOGSUB_L` — T_BAS_OPERATELOGSUB_L(上机操作日志详情)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FENTRYID | 分录内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言类型 | int | - | ✓ |  |
| 4 | FORGNAME | 组织名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FENVIRONMENTNAME | 操作场景名称 | nvarchar(50) | 50 | ✓ |  |
| 6 | FSUBSYSTEMNAME | 子系统名称 | nvarchar(255) | 255 | ✓ |  |
| 7 | FOBJECTTYPENAME | 业务对象名称 | nvarchar(255) | 255 | ✓ |  |

### 595. `T_BAS_OPERATIVETRACK` — T_BAS_OPERATIVETRACK（工作轨迹）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FUSERID | 用户ID | bigint | - | ✓ |  |
| 3 | FOBJECTTYPEID | 业务对象Id | varchar(255) | 255 | ✓ |  |
| 4 | FCOUNTS | 操作次数 | int | - |  |  |
| 5 | FDATE | 记录日期 | datetime | - | ✓ |  |

### 596. `T_BAS_OPERATIVETRACKMONTH` — T_BAS_OPERATIVETRACKMONTH（工作轨迹月记录）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FMONTH | 月份 | datetime | - | ✓ |  |
| 3 | FUSERID | 用户Id | bigint | - | ✓ |  |
| 4 | FOBJECTTYPEID | 业务对象 | varchar(255) | 255 | ✓ |  |
| 5 | FCOUNTS | 操作次数 | int | - |  |  |
| 6 | FGROWTH | 环比增长 | decimal(10,1) | 10 |  |  |

### 597. `T_BAS_ORGANRANGE` — T_BAS_ORGANRANGE(清理向导数据组织范围)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 内码 | bigint | - | ✓ |  |
| 2 | FID | 清理向导数据内码 | bigint | - | ✓ | PK |
| 3 | FSELECTORGAN | 选择 | char(1) | 1 |  |  |
| 4 | FORGAN | 组织编码 | varchar(50) | 50 |  |  |
| 5 | FACCOUNT | 账簿 | varchar(50) | 50 |  |  |

### 598. `T_BAS_OSSCONFIG` — T_BAS_OSSCONFIG(对象存储配置表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FConfigType | 配置类 | varchar(50) | 50 | ✓ |  |
| 3 | FConfigKey | 配置项 | varchar(50) | 50 | ✓ |  |
| 4 | FConfigValue | 配置值 | varchar(255) | 255 | ✓ |  |
| 5 | FComment | 备注 | nvarchar(50) | 50 |  |  |

### 599. `T_BAS_OSSLOGREGISTER` — T_BAS_OSSLOGREGISTER(对象存储日志注册表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内存 | int | - | ✓ | PK |
| 2 | FLogType | 日志类型 | varchar(50) | 50 | ✓ |  |
| 3 | FStatus | 启用状态 | char(1) | 1 | ✓ |  |
| 4 | FComment | 备注 | nvarchar(50) | 50 |  |  |

### 600. `T_BAS_PADDESIGNTYPE` — T_BAS_PADDESIGNTYPE(Pad设计类型)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FFORMID | 业务对象标识 | nvarchar(50) | 50 | ✓ |  |
| 3 | FDESIGNTYPE | 设计类型 | char(1) | 1 | ✓ |  |

### 601. `T_BAS_PRINTINFO` — T_BAS_PRINTINFO(打印机资料)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(50) | 50 |  |  |
| 3 | FPRINTADDRESS | 打印机地址 | nvarchar(255) | 255 | ✓ |  |

### 602. `T_BAS_PRINTINFO_L` — T_BAS_PRINTINFO_L(打印机资料多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 关联主键 | int | - |  | PK |
| 3 | FLocaleID | 语言 | int | - |  |  |
| 4 | FNAME | 打印机名称 | nvarchar(255) | 255 | ✓ |  |

### 603. `T_BAS_PROJECTAREA` — T_BAS_PROJECTAREA(项目相关领域)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录主键 | int | - | ✓ |  |
| 2 | FID | 项目ID | int | - | ✓ | PK |
| 3 | FSubsystemId | 子系统ID | varchar(36) | 36 | ✓ |  |
| 4 | FIsPay | 是否购买 | char(1) | 1 |  |  |

### 604. `T_BAS_PROJECTORG` — T_BAS_PROJECTORG(项目相关组织)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录主键 | int | - | ✓ |  |
| 2 | FID | 项目ID | int | - | ✓ | PK |
| 3 | FORGID | 组织ID | int | - | ✓ |  |

### 605. `T_BAS_PUBLICACCOUNT` — T_BAS_PUBLICACCOUNT(讯通公众号)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FNUMBER | 编码 | varchar(50) | 50 | ✓ |  |
| 3 | FNAME | 公众号名称 | nvarchar(50) | 50 | ✓ |  |
| 4 | FACCOUNTID | 公众号ID | varchar(50) | 50 |  |  |
| 5 | FACCOUNTKEY | 公众号密钥 | varchar(512) | 512 |  |  |
| 6 | FISSYSPRESET | 系统预置 | char(1) | 1 |  |  |
| 7 | FSTATUS | 发布状态 | char(1) | 1 |  |  |
| 8 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |
| 9 | FIMAGE | 公共号图标 | image | - |  |  |
| 10 | FISHIDEINLIST | 是否在列表显示 | char(1) | 1 |  |  |

### 606. `T_BAS_PUBNEEDS` — T_BAS_PUBNEEDS(企业需求发布表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FNEEDID | 企业需求发布单编号 | varchar(36) | 36 | ✓ |  |
| 3 | FUSERID | 发布人 | int | - |  |  |
| 4 | FPUBDATE | 发布日期 | datetime | - |  |  |
| 5 | FBILLSTATUS | 发布状态 | char(1) | 1 |  |  |
| 6 | FLOSEDATE | 失效日期 | datetime | - |  |  |
| 7 | FTELEPHONE | 联系电话 | nvarchar(50) | 50 |  |  |
| 8 | FCREATORID | 创建人 | int | - |  |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FMODIFIERID | 修改人 | int | - |  |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FBILLSTATUSSAVE | 单据状态 | char(1) | 1 |  |  |

### 607. `T_BAS_PUBNEEDS_L` — T_BAS_PUBNEEDS_L(企业需求发布多语言表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 唯一标识 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 企业需求发布单内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FTITLE | 需求标题 | nvarchar(50) | 50 |  |  |
| 5 | FDESCRIPTION | 需求描述 | nvarchar(2000) | 2000 |  |  |
| 6 | FLINKMAN | 联系人 | nvarchar(50) | 50 |  |  |

### 608. `T_BAS_QRCODE` — T_BAS_QRCODE(云之家二维码信息)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FTOKEN | token信息 | varchar(40) | 40 |  |  |
| 3 | FTICKET | ticket信息 | varchar(100) | 100 |  |  |
| 4 | FEXPIRETIME | 二维码失效时间 | datetime | - |  |  |
| 5 | FQRCODEURL | 二维码地址 | varchar(200) | 200 |  |  |

### 609. `T_BAS_QUICKVIEWSCHEME` — T_BAS_QUICKVIEWSCHEME(快速查看方案)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FFormId | FFormId | varchar(36) | 36 | ✓ |  |
| 3 | FSchemeId | FSchemeId | varchar(36) | 36 | ✓ |  |
| 4 | FUserId | FUserId | int | - | ✓ |  |
| 5 | FSeq | FSeq | int | - | ✓ |  |
| 6 | FISH5DataCard | FISH5DataCard | char(1) | 1 |  |  |

### 610. `T_BAS_QUICKVIEWSCHEME_L` — T_BAS_QUICKVIEWSCHEME_L(快速查看方案多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKId | FPKId | int | - | ✓ |  |
| 2 | FId | FId | int | - | ✓ |  |
| 3 | FLocaleId | FLocaleId | int | - |  |  |
| 4 | FName | FName | nvarchar(255) | 255 |  |  |

### 611. `T_BAS_RELEASEPARAMETER` — T_BAS_RELEASEPARAMETER(发布参数)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码(fid) | varchar(36) | 36 | ✓ | PK |
| 2 | FPUBCLASSID | 发布领域/子系统内码(fclassid) | varchar(36) | 36 |  |  |
| 3 | FCLASSID | 领域/子系统内码(fclassid) | varchar(36) | 36 |  |  |
| 4 | FCUSTOMPARAMS | 自定义参数 | nvarchar(1000) | 1000 |  |  |
| 5 | FObjectTypeID | 参数对象内码(fobjecttypeid) | varchar(36) | 36 |  |  |
| 6 | FISDOMAIN | 是否领域(fisdomain) | char(1) | 1 |  |  |
| 7 | FISACCTBOOK | 是否使用账簿(fisacctbook) | char(1) | 1 |  |  |
| 8 | FISACCTPOLICY | 是否使用会计政策 | char(1) | 1 |  |  |

### 612. `T_BAS_REPORTSETTING` — T_BAS_REPORTSETTING(月报推送设置)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUser | 用户 | int | - | ✓ |  |
| 2 | FPush | 是否推送 | char(1) | 1 | ✓ |  |

### 613. `T_BAS_ROBOTAPPID` — T_BAS_ROBOTAPPID(应用ID-AI平台)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FAPPID | 应用ID | varchar(100) | 100 | ✓ |  |
| 3 | FENABLE | 启用状态 | char(1) | 1 | ✓ |  |
| 4 | FAPPNAME | 应用名称 | nvarchar(100) | 100 |  |  |
| 5 | FDESCRIPTION | 应用描述 | nvarchar(1000) | 1000 |  |  |

### 614. `T_BAS_ROBOTAPPID_L` — T_BAS_ROBOTAPPID_L(应用ID-AI平台)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FID | 内码 | bigint | - | ✓ | PK |
| 3 | FLocaleID | 多语言标识 | int | - | ✓ |  |
| 4 | FAppName | 应用名称 | nvarchar(255) | 255 |  |  |
| 5 | FDescription | 应用描述 | nvarchar(1000) | 1000 |  |  |

### 615. `T_BAS_ROBOTKEYWORDS` — T_BAS_ROBOTKEYWORDS(关键字-智能机器人)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FKEYWORD | 关键字 | nvarchar(100) | 100 | ✓ |  |
| 3 | FTYPE | 关键字类型 | char(1) | 1 | ✓ |  |
| 4 | FENABLE | 启用状态 | char(1) | 1 | ✓ |  |
| 5 | FDETAILID | 菜单ID | varchar(36) | 36 |  |  |
| 6 | FFORMID | 单据ID | varchar(50) | 50 |  |  |
| 7 | FISMAIN | 是否主关键字 | char(1) | 1 | ✓ |  |
| 8 | FACTION | 关键字动作 | bigint | - |  |  |
| 9 | FSERVICE | 关键字服务 | bigint | - |  |  |
| 10 | FAPPID | 应用ID | bigint | - |  |  |

### 616. `T_BAS_ROBOTKEYWORDS_L` — T_BAS_ROBOTKEYWORDS_L(关键字-智能机器人多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FID | 内码 | bigint | - | ✓ | PK |
| 3 | FLocaleID | 多语言标识 | int | - | ✓ |  |
| 4 | FREPLYTEXT | 回复语言 | nvarchar(255) | 255 |  |  |

### 617. `T_BAS_ROBOTMSGTASK` — T_BAS_ROBOTMSGTASK(消息任务-智能机器人)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FUSERID | 用户Id | int | - | ✓ |  |
| 3 | FKEYWORDID | 关键字 | bigint | - | ✓ |  |
| 4 | FRECEIVEDATETIME | 创建时间 | datetime | - | ✓ |  |
| 5 | FEXECUTEDATETIME | 执行时间 | datetime | - |  |  |
| 6 | FSTATUS | 状态 | int | - | ✓ |  |
| 7 | FPARAMETER | 输入参数 | nvarchar(2000) | 2000 |  |  |
| 8 | FOpenID | FOpenID | nvarchar(50) | 50 |  |  |

### 618. `T_BAS_ROBOTSERVICES` — T_BAS_ROBOTSERVICES(关键字服务-智能机器人)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FSERVICECLASS | 服务插件 | varchar(512) | 512 | ✓ |  |

### 619. `T_BAS_ROBOTSERVICES_L` — T_BAS_ROBOTSERVICES_L(关键字服务-智能机器人多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FID | 内码 | bigint | - | ✓ | PK |
| 3 | FLocaleID | 多语言标识 | int | - | ✓ |  |
| 4 | FNAME | 服务名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 服务描述 | nvarchar(255) | 255 |  |  |

### 620. `T_BAS_ROLEBUSINESSCHARTREF` — T_BAS_ROLEBUSINESSCHARTREF(角色-业务图表关系表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FROLEID | 角色ID | int | - | ✓ |  |
| 2 | FBUSINESSCHARTID | 业务图表ID | varchar(36) | 36 | ✓ |  |
| 3 | FSEQ | 排序序号 | int | - |  |  |

### 621. `T_BAS_SCHEDULEINFOLOG` — T_BAS_SCHEDULEINFOLOG（执行情况日志表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FInfoLogID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FScheduleTypeId | 执行计划类型内码 | varchar(36) | 36 | ✓ |  |
| 3 | FInfoStatus | 执行状态 | char(1) | 1 | ✓ |  |
| 4 | FInfoNotes | 执行情况 | ntext | - |  |  |
| 5 | FLogCreateDate | 创建时间 | datetime | - |  |  |

### 622. `T_BAS_SENDINFO` — T_BAS_SENDINFO(用户行为分析发送信息表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPERIOD | 统计数据日期 | varchar(10) | 10 | ✓ |  |
| 2 | FSENDINFO | 发送信息 | ntext | - |  |  |
| 3 | FSENDTIME | 发送时间 | datetime | - |  |  |
| 4 | FSENDSTATE | 发送状态 | varchar(4000) | 4000 |  |  |

### 623. `T_BAS_SENDMAILTEMPLATE` — T_BAS_SENDMAILTEMPLATE(发送邮件模板)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键FID | int | - | ✓ | PK |
| 2 | FOBJECTID | 表单ID | varchar(36) | 36 | ✓ |  |
| 3 | FTEMPLATENAME | 模板名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FTEMPLATEREMARKS | 模板描述 | nvarchar(200) | 200 |  |  |
| 5 | FISDEFAULT | 默认模板 | char(1) | 1 | ✓ |  |
| 6 | FISPRECAST | 预制模板 | char(1) | 1 | ✓ |  |
| 7 | FTEMPLATE | 模板内容 | ntext | - |  |  |
| 8 | FCREATORID | 创建者 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建时间 | datetime | - | ✓ |  |
| 10 | FMODIFYDATE | 修改时间 | datetime | - |  |  |

### 624. `T_BAS_SMSSENDINFO` — T_BAS_SMSSENDINFO(短信发送信息)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标识 | int | - | ✓ | PK |
| 2 | FSENDTIME | 发送时间 | datetime | - |  |  |
| 3 | FRECEIVER | 接受人 | int | - |  |  |
| 4 | FTYPE | 业务类别 | char(1) | 1 |  |  |
| 5 | FPHONE | 手机号 | varchar(20) | 20 |  |  |
| 6 | FCOUNT | 接受短信数 | int | - |  |  |
| 7 | FSTATUS | 发送状态 | char(1) | 1 |  |  |
| 8 | FFACILITATOR | 供应商类别 | char(1) | 1 |  |  |
| 9 | FISPAY | 是否收费 | char(1) | 1 |  |  |
| 10 | FRECEIVERNAME | 接收人名称 | nvarchar(50) | 50 |  |  |
| 11 | FMESSAGEDETAIL | 业务详情 | nvarchar(50) | 50 |  |  |
| 12 | FMSGCONTENT | 短信内容 | varchar(255) | 255 |  |  |

### 625. `T_BAS_SMSSENDLOG` — T_BAS_SMSSENDLOG(短信发送异常信息)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标识 | int | - | ✓ | PK |
| 2 | FSENDTIME | 发送时间 | datetime | - |  |  |
| 3 | FRECEIVER | 接受人 | varchar(255) | 255 |  |  |
| 4 | FTYPE | 业务类别 | char(1) | 1 |  |  |
| 5 | FPHONE | 手机号 | varchar(255) | 255 |  |  |
| 6 | FCOUNT | 接受短信数 | int | - |  |  |
| 7 | FFACILITATOR | 短信服务商 | varchar(1) | 1 |  |  |
| 8 | FMSGCONTENT | 短信内容 | varchar(255) | 255 |  |  |
| 9 | FERRORCODE | 错误ID | int | - |  |  |
| 10 | FERRORINFO | 错误描述 | nvarchar(255) | 255 |  |  |
| 11 | FRECEIVERNAME | 接收人名称 | nvarchar(50) | 50 |  |  |
| 12 | FMESSAGEDETAIL | 业务详情 | nvarchar(50) | 50 |  |  |

### 626. `T_BAS_SQLTIMECOST` — T_BAS_SQLTIMECOST(SQL语句的执行时间)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FSQL | SQL语句 | ntext | - |  |  |
| 3 | FEXCUTETIME | 执行时间 | datetime | - |  |  |
| 4 | FTIMECOST | 耗时 | int | - | ✓ |  |

### 627. `T_BAS_SQLTIMECOSTCONFIG` — T_BAS_SQLTIMECOSTCONFIG(SQL耗时配置表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FCLASS | FCLASS | int | - |  |  |
| 3 | FKEY | FKEY | varchar(50) | 50 |  |  |
| 4 | FVALUE | FVALUE | varchar(50) | 50 |  |  |
| 5 | FISABLE | FISABLE | char(1) | 1 |  |  |

### 628. `T_BAS_STCUSERPROCESS` — T_BAS_STCUSERPROCESS（用户完成的流程统计）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FUSERID | 用户Id | bigint | - | ✓ |  |
| 3 | FOBJECTTYPEID | 业务对象Id | varchar(255) | 255 | ✓ |  |
| 4 | FCOUNTS | 完成流程个数 | int | - |  |  |
| 5 | FMONTH | 月份 | datetime | - | ✓ |  |

### 629. `T_BAS_STDAPPMENUGROUP` — T_BAS_STDAPPMENUGROUP(H5业务应用分组表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FID | 应用布局ID | varchar(36) | 36 | ✓ | PK |
| 3 | FSEQ | 排序 | int | - | ✓ |  |
| 4 | GROUPFORMID | 应用分组formid | varchar(50) | 50 |  |  |

### 630. `T_BAS_STDAPPMENUGROUP_L` — T_BAS_STDAPPMENUGROUP_L(H5业务应用布局多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FENTRYID | 分组ID | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FTITLE | 分组标题 | nvarchar(150) | 150 |  |  |

### 631. `T_BAS_STDAPPMENULAYOUT` — T_BAS_STDAPPMENULAYOUT(H5业务应用布局表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FNODEID | 节点ID | varchar(36) | 36 | ✓ |  |
| 3 | FUSERID | 用户ID | int | - | ✓ |  |
| 4 | FLAYOUTNO | 布局编码 | varchar(100) | 100 | ✓ |  |
| 5 | FLAYOUTTYPE | 布局类型 | char(1) | 1 | ✓ |  |

### 632. `T_BAS_STDAPPTODOLISTCARD` — T_BAS_STDAPPTODOLISTCARD(H5业务应用待办事项表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FNODEID | 节点ID | varchar(36) | 36 | ✓ |  |
| 3 | FCARDTYPE | 卡片类型 | varchar(100) | 100 | ✓ |  |
| 4 | FPARAMETER | 参数 | nvarchar(1000) | 1000 |  |  |
| 5 | FSEQ | 顺序 | int | - |  |  |
| 6 | FUSERID | 用户ID | int | - | ✓ |  |

### 633. `T_BAS_SYSPARAMDCCTRL` — T_BAS_SYSPARAMDCCTRL（系统参数字段，管理中心控制）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标识 | varchar(36) | 36 | ✓ | PK |
| 2 | FFORMID | 系统参数窗体标识 | varchar(36) | 36 | ✓ |  |
| 3 | FFIELDKEY | 字段标识 | varchar(30) | 30 | ✓ |  |

### 634. `T_BAS_SYSPARAMETER` — T_BAS_SYSPARAMETER(系统参数)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | VARCHAR(36) | 36 | ✓ | PK |
| 2 | FORGID | 组织内码 | int | - | ✓ |  |
| 3 | FACCTBOOKID | 账簿Id(facctbookid) | int | - | ✓ |  |
| 4 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 5 | FPARAMETEROBJID | 参数对象编码 | VARCHAR(36) | 36 | ✓ |  |
| 6 | FPARAMETERS | 参数 | XML | - |  |  |

### 635. `T_BAS_SYSTEMPROFILE` — T_BAS_SYSTEMPROFILE(系统参数)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCATEGORY | 系统标识 | varchar(30) | 30 | ✓ |  |
| 2 | FOrgID | 组织内码 | int | - | ✓ |  |
| 3 | FACCOUNTBOOKID | 账簿内码 | int | - | ✓ |  |
| 4 | FKEY | 参数名称 | varchar(30) | 30 | ✓ |  |
| 5 | FVALUE | 参数值 | nvarchar(255) | 255 |  |  |
| 6 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 7 | FACCTSYSTEMID | 核算体系 | int | - | ✓ |  |

### 636. `T_BAS_StartIntegrateBill` — T_BAS_StartIntegrateBill(启用集成单据)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FBILL | 业务单据 | varchar(36) | 36 |  |  |
| 4 | FSTARTSTATUS | 启用状态 | char(1) | 1 |  |  |
| 5 | FNEWFORMID | 新单据ID | varchar(255) | 255 |  |  |
| 6 | FDEFAULTPLUGIN | 默认插件 | varchar(255) | 255 |  |  |

### 637. `T_BAS_StartIntegrateBill_L` — T_BAS_StartIntegrateBill_L(启用集成单据)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 基础资料映射内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 |  |  |

### 638. `T_BAS_StartIntegrateFields` — T_BAS_StartIntegrateFields(启用集成单据字段)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录内码 | int | - | ✓ |  |
| 2 | FID | 集成单据内码 | int | - | ✓ | PK |
| 3 | FFIELDKEY | 属性对应的Key | varchar(255) | 255 |  |  |
| 4 | FIsStart | 是否启用 | char(1) | 1 |  |  |

### 639. `T_BAS_StartIntegrateFields_L` — T_BAS_StartIntegrateFields_L(启用集成单据字段)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FEntryID | 基础资料映射内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FFIELDGROUP | 属性分组 | nvarchar(255) | 255 |  |  |
| 5 | FFIELDNAME | 属性名称 | nvarchar(255) | 255 |  |  |

### 640. `T_BAS_TEMPORARYTABLENAME` — T_BAS_TEMPORARYTABLENAME(临时表管理表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | ftablename | 临时表名 | varchar(30) | 30 | ✓ |  |
| 2 | fcreatedate | 创建日期 | datetime | - |  |  |
| 3 | fusertoken | 用户令牌 | varchar(36) | 36 |  |  |
| 4 | fprocesstype | 临时表处理方式 | smallint | - |  |  |
| 5 | fusertransactionid | 事务ID | varchar(200) | 200 |  |  |

### 641. `T_BAS_TENANT` — T_BAS_TENANT(租户信息)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FNUMBER | 租户编码 | varchar(36) | 36 | ✓ |  |
| 3 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 5 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 8 | FHOST | 主机(域名) | varchar(256) | 256 |  |  |

### 642. `T_BAS_TENANT_L` — T_BAS_TENANT_L(租户信息多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 租户内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 租户名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 租户描述 | nvarchar(255) | 255 |  |  |

### 643. `T_BAS_Thumbnail` — T_BAS_Thumbnail(图片缩略图)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FThumbnailId | 唯一主键 | VARCHAR(255) | 255 | ✓ |  |
| 2 | FThumbnailContent | 缩略图内容 | image | - |  |  |
| 3 | FThumbnailLocation | 缩略图地址 | NVARCHAR(500) | 500 |  |  |
| 4 | FMasterWidth | 原图宽度 | int | - |  |  |
| 5 | FMasterHeight | 原图高度 | int | - |  |  |
| 6 | FThumbnailSizeArg | 缩略图大小的参数 | VARCHAR(32) | 32 |  |  |
| 7 | FCreateTime | 创建时间 | datetime | - | ✓ |  |

### 644. `T_BAS_UIPATTERNSTATISTIC` — T_BAS_UIPATTERNSTATISTIC(用户界面模式统计)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FUSERID | 用户ID | bigint | - |  |  |
| 3 | FPASSPORTID | 云通行证Id | varchar(50) | 50 |  |  |
| 4 | FCLIENTTYPE | 客户端类型 | int | - | ✓ |  |
| 5 | FUIPATTERN | 界面模式 | int | - | ✓ |  |
| 6 | FSTCDATE | 统计日期 | varchar(8) | 8 | ✓ |  |

### 645. `T_BAS_UNITTESTDETAIL` — T_BAS_UNITTESTDETAIL(单元测试发布的明细数据)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILFUNCID | FDETAILFUNCID | varchar(36) | 36 | ✓ |  |
| 2 | FNUMBER | FNUMBER | nvarchar(30) | 30 |  |  |
| 3 | FTYPE | FTYPE | char(1) | 1 |  |  |
| 4 | FSTATUS | FSTATUS | char(1) | 1 |  |  |
| 5 | FSEQ | FSEQ | int | - |  |  |
| 6 | FPARAM | FPARAM | nvarchar(1024) | 1024 |  |  |
| 7 | FCUSTOMPARAMS | FCUSTOMPARAMS | nvarchar(1000) | 1000 |  |  |
| 8 | FOBJECTID | FOBJECTID | varchar(36) | 36 |  |  |
| 9 | FTESTPLUGIN | FTESTPLUGIN | nvarchar(1024) | 1024 |  |  |
| 10 | FSUBSYSTEMID | FSUBSYSTEMID | varchar(36) | 36 |  |  |
| 11 | FVISIBLE | FVISIBLE | int | - |  |  |
| 12 | FAuthPMObjectTypeId | FAuthPMObjectTypeId | varchar(36) | 36 |  |  |
| 13 | FH5OBJECTID | FH5OBJECTID | varchar(36) | 36 |  |  |

### 646. `T_BAS_UNITTESTDETAIL_L` — T_BAS_UNITTESTDETAIL_L(测试发布明细多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | VARCHAR(36) | 36 | ✓ |  |
| 2 | FDETAILFUNCID | FDETAILFUNCID | VARCHAR(36) | 36 |  |  |
| 3 | FLOCALEID | FLOCALEID | int | - |  |  |
| 4 | FNAME | FNAME | NVARCHAR(100) | 100 |  |  |

### 647. `T_BAS_UNITTESTINV` — T_BAS_UNITTESTINV(单元测试环境)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FNumber | FNumber | nvarchar(255) | 255 |  |  |
| 3 | FName | FName | nvarchar(255) | 255 |  |  |
| 4 | FUserId | FUserId | int | - |  |  |
| 5 | FComputerName | FComputerName | nvarchar(255) | 255 |  |  |

### 648. `T_BAS_UNITTESTRESULT` — T_BAS_UNITTESTRESULT(保存单元测试结果)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | VARCHAR(36) | 36 | ✓ | PK |
| 2 | FBILLNO | FBILLNO | NVARCHAR(512) | 512 |  |  |
| 3 | FOBJECTTYPEID | FOBJECTTYPEID | VARCHAR(36) | 36 |  |  |
| 4 | FALLNORMAL | FALLNORMAL | CHAR(1) | 1 |  |  |
| 5 | FDATETIME | FDATETIME | DATETIME | - |  |  |
| 6 | FSUBSYSTEMID | FSUBSYSTEMID | VARCHAR(36) | 36 |  |  |

### 649. `T_BAS_UNITTESTRESULTDETAIL` — T_BAS_UNITTESTRESULTDETAIL(单元测试结果明细)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | VARCHAR(36) | 36 | ✓ | PK |
| 2 | FENTRYID | FENTRYID | VARCHAR(36) | 36 | ✓ | PK |
| 3 | FSTARTDATETIME | FSTARTDATETIME | DATETIME | - |  |  |
| 4 | FENDDATETIME | FENDDATETIME | DATETIME | - |  |  |
| 5 | FRESULT | FRESULT | NTEXT | - |  |  |
| 6 | FTIMECONSUME | FTIMECONSUME | int | - |  |  |
| 7 | FCOMPLETED | FCOMPLETED | CHAR(1) | 1 |  |  |
| 8 | FFUNCTION | FFUNCTION | NVARCHAR(510) | 510 |  |  |
| 9 | FFUNCTIONNAME | FFUNCTIONNAME | NVARCHAR(510) | 510 |  |  |

### 650. `T_BAS_UPLOADDATACONFIG` — T_BAS_UPLOADDATACONFIG(销售快报数据上传配置项)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(50) | 50 | ✓ | PK |
| 2 | FTEMPLATETYPE | 模板类型 | varchar(50) | 50 |  |  |
| 3 | FTYPENAME | 类型ID | nvarchar(50) | 50 | ✓ |  |
| 4 | FFILTER | 过滤条件 | nvarchar(512) | 512 |  |  |
| 5 | FSTARTDATE | 起始时间 | datetime | - |  |  |
| 6 | FENDDATE | 结束时间 | datetime | - |  |  |
| 7 | FSTATUS | 状态 | int | - |  |  |
| 8 | FREMARK | 备注 | nvarchar(1024) | 1024 |  |  |
| 9 | FTYPE | 类型 | int | - |  |  |

### 651. `T_BAS_USERBEHAVIORPLAN` — T_BAS_USERBEHAVIORPLAN(用户体验计划)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FAGREE | 是否同意 | char(1) | 1 | ✓ |  |
| 3 | FTIME | 更改时间 | datetime | - | ✓ |  |

### 652. `T_BAS_USEREXPERIENCE` — T_BAS_USEREXPERIENCE(功能运行时长监测表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标识 | varchar(36) | 36 | ✓ | PK |
| 2 | FACCOUNTUSER | 操作人 | int | - | ✓ |  |
| 3 | FPERIOD | 统计时间 | varchar(30) | 30 |  |  |
| 4 | FFUNCTIONKEY | 功能点 | varchar(255) | 255 |  |  |
| 5 | FOPERATIONCOUNT | 点击次数 | int | - |  |  |
| 6 | FMAXRESPONSE | 最大响应时间 | BIGINT | - |  |  |
| 7 | FAVGRESPONSE | 平均响应时间 | BIGINT | - |  |  |
| 8 | FPREFUNCTIONKEY | 前置操作 | varchar(2000) | 2000 |  |  |
| 9 | FOPTIME | 操作时间 | datetime | - |  |  |
| 10 | FSTATUS | 发送状态 | char(1) | 1 |  |  |
| 11 | KDPASSPORTID | 注册用户 | VARCHAR(36) | 36 |  |  |

### 653. `T_BAS_USEREXPERIENCEFORSEND` — T_BAS_USEREXPERIENCEFORSEND(功能运行时长发送表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标识 | varchar(36) | 36 | ✓ | PK |
| 2 | FACCOUNTUSER | 操作人 | int | - | ✓ |  |
| 3 | FPERIOD | 统计时间 | varchar(30) | 30 |  |  |
| 4 | FFUNCTIONKEY | 功能点 | varchar(255) | 255 |  |  |
| 5 | FOPERATIONCOUNT | 点击次数 | int | - |  |  |
| 6 | FMAXRESPONSE | 最大响应时间 | BIGINT | - |  |  |
| 7 | FAVGRESPONSE | 平均响应时间 | BIGINT | - |  |  |
| 8 | FSTATUS | 发送状态 | char(1) | 1 |  |  |
| 9 | FPREFUNCTIONKEY | 前置操作 | varchar(2000) | 2000 |  |  |
| 10 | KDPASSPORTID | 注册用户 | VARCHAR(36) | 36 |  |  |

### 654. `T_BAS_USERLOGINMONTH` — T_BAS_USERLOGINMONTH(用户登陆情况月报)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FMONTH | 所在月份 | datetime | - | ✓ |  |
| 3 | FUSERID | 用户Id | bigint | - | ✓ |  |
| 4 | FLOGINDAYS | 登陆天数 | int | - | ✓ |  |
| 5 | FTOTALDURATION | 使用系统总时长 | int | - |  |  |
| 6 | FEARLISTTIME | 最早登陆时间 | datetime | - |  |  |
| 7 | FTOPCOUNTS | 前十荣耀次数 | int | - |  |  |
| 8 | FPUSHED | 是否已经推送 | int | - | ✓ |  |

### 655. `T_BAS_USERLOGINRECORD` — T_BAS_USERLOGINRECORD(用户登录记录信息)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FUserId | 用户ID | bigint | - | ✓ |  |
| 3 | FOrgId | 组织ID | varchar(36) | 36 | ✓ |  |
| 4 | FDateTime | 登录时间 | datetime | - |  |  |
| 5 | FClientIP | 客户端IP | varchar(50) | 50 |  |  |
| 6 | FClientType | 客户端类型 | int | - | ✓ |  |
| 7 | FGateWayIP | 客户端网关IP | varchar(50) | 50 |  |  |
| 8 | FComputerName | 客户端机器名 | nvarchar(100) | 100 |  |  |
| 9 | FLoginResultType | 登录结果 | int | - | ✓ |  |
| 10 | FIsLoginAddrChange | 登录地址是否变化 | char(1) | 1 |  |  |

### 656. `T_BAS_USERLOGINSTATISTICS` — T_BAS_USERLOGINSTATISTICS(用户每日登陆情况统计)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FUSERID | 用户Id | bigint | - | ✓ |  |
| 3 | FLOGINTIME | 登陆时间 | datetime | - | ✓ |  |
| 4 | FLOGOFFTIME | 登出时间 | datetime | - |  |  |
| 5 | FORGID | 组织 | varchar(36) | 36 |  |  |
| 6 | FIP | 外网IP | varchar(15) | 15 |  |  |

### 657. `T_BAS_USERLOGINTOP` — T_BAS_USERLOGINTOP(用户每日登陆最早TOP)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FLOGINTIME | 登陆时间 | datetime | - | ✓ |  |
| 3 | FUSERID | 用户Id | bigint | - | ✓ |  |

### 658. `T_BAS_USERPARAMETER` — T_BAS_USERPARAMETER(用户参数)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码(fid) | varchar(36) | 36 | ✓ | PK |
| 2 | FKEY | 键值(fkey) | varchar(50) | 50 |  |  |
| 3 | FUSERID | 用户内码(fuserid) | int | - | ✓ |  |
| 4 | FPARAMETEROBJID | 参数对象内码(fparameterobjid) | varchar(50) | 50 | ✓ |  |
| 5 | FPARAMETERS | 参数(fparameters) | xml | - |  |  |

### 659. `T_BAS_USERSENDINFO` — T_BAS_USERSENDINFO(用户行为发送结果表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 用户ID | int | - | ✓ |  |
| 2 | FSENDRESULT | 发送结果 | char(1) | 1 |  |  |
| 3 | FSENDTIME | 发送时间 | datetime | - |  |  |

### 660. `T_BAS_ViewList` — T_BAS_ViewList(视图查询)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FVIEWNAME | 名称 | nvarchar(80) | 80 |  |  |
| 3 | FVIEWCREATER | 创建者 | nvarchar(10) | 10 |  |  |
| 4 | FVIEWADDRESS | 所属库 | nvarchar(255) | 255 |  |  |

### 661. `T_BAS_ViewList_L` — T_BAS_ViewList_L(视图查询多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 子分录主键 | int | - |  | PK |
| 3 | FLOCALEID | 语言类型内码 | int | - |  |  |
| 4 | FVIEWSTATE | 描述 | nvarchar(255) | 255 |  |  |

### 662. `T_BAS_WARNAPPSETTINGFIELD_L` — T_BAS_WARNAPPSETTINGFIELD_L(轻应汇总消息设置汇总字段表多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 设置id | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |

### 663. `T_BAS_WARNAPPUSERSETSTATUS` — T_BAS_WARNAPPUSERSETSTATUS(业务监控轻应用启用状态记录表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | bigint | - | ✓ | PK |
| 2 | FLAPPSETID | 轻应用设置ID | int | - | ✓ |  |
| 3 | FUSERID | 用户ID | bigint | - | ✓ |  |
| 4 | FISENABLE | 是否启用状态 | char(1) | 1 | ✓ |  |
| 5 | FCREATETIME | 创建时间 | datetime | - | ✓ |  |
| 6 | FMODIFYTIME | 更新时间 | datetime | - | ✓ |  |

### 664. `T_BAS_WARNCONDITION` — T_BAS_WARNCONDITION（预警条件）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FWSID | 预警方案内码 | varchar(36) | 36 | ✓ |  |
| 3 | FXML | 过滤条件文本 | xml | - |  |  |
| 4 | FObjectTypeId | 业务对象内码 | varchar(36) | 36 | ✓ |  |

### 665. `T_BAS_WARNCYCLE_L` — T_BAS_WARNCYCLE_L(预警周期多语言表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FWARNCYCLEID | 预警周期内码 | varchar(36) | 36 | ✓ |  |
| 3 | FLOCALEID | 语言内码 | int | - | ✓ |  |
| 4 | FNAME | 预警周期名称 | nvarchar(50) | 50 |  |  |
| 5 | FWARNINFO | 预警周期描述 | nvarchar(255) | 255 |  |  |

### 666. `T_BAS_WARNEXECUTEDETAIL` — T_BAS_WARNEXECUTEDETAIL(预警执行情况详细)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FEXECUTERESULTID | 执行情况内码 | varchar(36) | 36 | ✓ |  |
| 3 | FKEYVALUE | 预警数据源关键值 | nvarchar(2000) | 2000 | ✓ |  |
| 4 | FTITLE | 主题 | nvarchar(200) | 200 |  |  |
| 5 | FCONTENT | 正文 | nvarchar(500) | 500 |  |  |
| 6 | FSENDMODE | 发送方式 | char(1) | 1 | ✓ |  |
| 7 | FObjectTypeId | 业务对象内码 | varchar(36) | 36 |  |  |
| 8 | FSENDTYPE | 发送类型 | char(1) | 1 | ✓ |  |
| 9 | FSENDERACCOUNT | 发送人账号 | varchar(100) | 100 |  |  |
| 10 | FRECVEIVERACCOUNT | 接收人账号 | varchar(100) | 100 |  |  |
| 11 | FReceiverID | 接收人内码 | varchar(36) | 36 |  |  |
| 12 | FSENDSTATUS | 发送状态 | char(1) | 1 | ✓ |  |
| 13 | FWARNLEVEL | 预警级别 | char(1) | 1 | ✓ |  |
| 14 | FREMARK | 备注 | nvarchar(100) | 100 |  |  |

### 667. `T_BAS_WARNEXECUTEDETAILBK` — T_BAS_WARNEXECUTEDETAILBK(预警执行情况详细历史表)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FEXECUTERESULTID | 执行情况内码 | varchar(36) | 36 | ✓ |  |
| 3 | FKEYVALUE | 预警数据源关键值 | nvarchar(2000) | 2000 | ✓ |  |
| 4 | FTITLE | 主题 | nvarchar(200) | 200 |  |  |
| 5 | FCONTENT | 正文 | nvarchar(500) | 500 |  |  |
| 6 | FSENDMODE | 发送方式 | char(1) | 1 | ✓ |  |
| 7 | FObjectTypeId | 业务对象编号 | varchar(36) | 36 |  |  |
| 8 | FSENDTYPE | 发送类型 | char(1) | 1 | ✓ |  |
| 9 | FSENDERACCOUNT | 发送人账号 | varchar(100) | 100 |  |  |
| 10 | FRECVEIVERACCOUNT | 接收人账号 | varchar(100) | 100 |  |  |
| 11 | FReceiverID | 接收人内码 | varchar(36) | 36 |  |  |
| 12 | FSENDSTATUS | 发送状态 | char(1) | 1 | ✓ |  |
| 13 | FWARNLEVEL | 预警级别 | char(1) | 1 | ✓ |  |
| 14 | FREMARK | 备注 | nvarchar(100) | 100 |  |  |

### 668. `T_BAS_WARNEXECUTEDETAILBK_L` — T_BAS_WARNEXECUTEDETAILBK_L(监控执行明细备份多语言)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FDETAILID | 明细ID内码 | varchar(36) | 36 | ✓ |  |
| 3 | FTITLE | 主题 | nvarchar(200) | 200 |  |  |
| 4 | FCONTENT | 正文 | nvarchar(500) | 500 |  |  |
| 5 | FREMARK | 备注 | nvarchar(100) | 100 |  |  |
| 6 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |

### 669. `T_BAS_WARNEXECUTEDETAIL_L` — T_BAS_WARNEXECUTEDETAIL_L(监控执行明细多语言)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FDETAILID | 明细ID内码 | varchar(36) | 36 | ✓ |  |
| 3 | FTITLE | 主题 | nvarchar(200) | 200 |  |  |
| 4 | FCONTENT | 正文 | nvarchar(500) | 500 |  |  |
| 5 | FREMARK | 备注 | nvarchar(100) | 100 |  |  |
| 6 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |

### 670. `T_BAS_WARNEXECUTERESULT` — T_BAS_WARNEXECUTERESULT(预警执行情况)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEXECUTERESULTID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FWarnObject | 预警对象 | nvarchar(50) | 50 |  |  |
| 3 | FWARNID | 预警方案内码 | varchar(36) | 36 | ✓ |  |
| 4 | FWarnNAME | 预警方案名称 | nvarchar(100) | 100 |  |  |
| 5 | FWarnBillNo | 预警方案编码 | varchar(36) | 36 |  |  |
| 6 | FEXECUTESTARTTIME | 预警执行起始时间 | datetime | - |  |  |
| 7 | FEXECUTEENDTIME | 预警执行结束时间 | datetime | - |  |  |
| 8 | FTimeConsuming | 耗时 | varchar(30) | 30 |  |  |
| 9 | FEXECUTESTATUS | 执行状态 | char(1) | 1 | ✓ |  |
| 10 | FEXECUTETYPE | 执行方式 | char(1) | 1 | ✓ |  |
| 11 | FEXECUTEINFO | 执行情况 | nvarchar(300) | 300 |  |  |
| 12 | FWARNLEVEL | 预警级别 | char(1) | 1 | ✓ |  |

### 671. `T_BAS_WARNEXECUTERESULTBK` — T_BAS_WARNEXECUTERESULTBK(预警执行情况历史表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEXECUTERESULTID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FWarnObject | 预警对象 | nvarchar(50) | 50 |  |  |
| 3 | FWARNID | 预警方案内码 | varchar(36) | 36 | ✓ |  |
| 4 | FWarnNAME | 预警方案名称 | nvarchar(100) | 100 |  |  |
| 5 | FWarnBillNo | 预警方案编码 | varchar(36) | 36 |  |  |
| 6 | FEXECUTESTARTTIME | 预警执行起始时间 | datetime | - |  |  |
| 7 | FEXECUTEENDTIME | 预警执行结束时间 | datetime | - |  |  |
| 8 | FTimeConsuming | 耗时 | varchar(30) | 30 |  |  |
| 9 | FEXECUTESTATUS | 执行状态 | char(1) | 1 | ✓ |  |
| 10 | FEXECUTETYPE | 执行方式 | char(1) | 1 | ✓ |  |
| 11 | FEXECUTEINFO | 执行情况 | nvarchar(300) | 300 |  |  |
| 12 | FWARNLEVEL | 预警级别 | char(1) | 1 | ✓ |  |

### 672. `T_BAS_WARNEXECUTERESULTBK_L` — T_BAS_WARNEXECUTERESULTBK_L(监控方案执行结果备份多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FEXECUTERESULTID | 内码 | varchar(36) | 36 | ✓ |  |
| 3 | FWARNNAME | 预警方案名称 | nvarchar(100) | 100 |  |  |
| 4 | FEXECUTEINFO | 执行情况 | nvarchar(300) | 300 |  |  |
| 5 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |

### 673. `T_BAS_WARNEXECUTERESULT_L` — T_BAS_WARNEXECUTERESULT_L(监控方案执行结果多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FEXECUTERESULTID | 内码 | varchar(36) | 36 | ✓ |  |
| 3 | FWARNNAME | 预警方案名称 | nvarchar(100) | 100 |  |  |
| 4 | FEXECUTEINFO | 执行情况 | nvarchar(300) | 300 |  |  |
| 5 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |

### 674. `T_BAS_WARNINSIDEMESSAGE` — T_BAS_WARNINSIDEMESSAGE(预警明细消息)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FTitle | 标题 | nvarchar(200) | 200 | ✓ |  |
| 3 | FContent | 正文 | nvarchar(500) | 500 |  |  |
| 4 | FMESSAGEID | 汇总消息内码 | varchar(36) | 36 | ✓ |  |
| 5 | FKEYVALUE | 关键值 | nvarchar(2000) | 2000 |  |  |
| 6 | FWARNLEVEL | 预警级别 | char(1) | 1 | ✓ |  |
| 7 | FProcessStatus | 处理状态 | char(1) | 1 | ✓ |  |
| 8 | FProcessPersonId | 处理人 | int | - |  |  |

### 675. `T_BAS_WARNINSIDEMESSAGE_L` — T_BAS_WARNINSIDEMESSAGE_L(预警明细消息多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FTitle | 标题 | nvarchar(200) | 200 |  |  |
| 4 | FContent | 正文 | nvarchar(500) | 500 |  |  |
| 5 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |

### 676. `T_BAS_WARNMERGEMESSAGE` — T_BAS_WARNMERGEMESSAGE(预警合并消息)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMESSAGEID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FMERGETITLE | 合并主题 | nvarchar(500) | 500 | ✓ |  |
| 3 | FRECEIVERID | 接收人内码 | int | - | ✓ |  |
| 4 | FSENDERID | 发送人内码 | int | - | ✓ |  |
| 5 | FCREATETIME | 创建时间 | datetime | - | ✓ |  |
| 6 | FWARNID | 预警方案内码 | varchar(36) | 36 | ✓ |  |
| 7 | FWARNLEVEL | 预警级别 | char(1) | 1 | ✓ |  |
| 8 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 9 | FProcessStatus | 处理状态 | char(1) | 1 |  |  |

### 677. `T_BAS_WARNMERGEMESSAGE_L` — T_BAS_WARNMERGEMESSAGE_L(预警合并消息多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FMESSAGEID | 内码 | varchar(36) | 36 | ✓ |  |
| 3 | FMERGETITLE | 合并主题 | nvarchar(500) | 500 |  |  |
| 4 | FLOCALEID | 语言类型内码 | int | - | ✓ |  |

### 678. `T_BAS_WARNMESSAGESET` — T_BAS_WARNMESSAGESET(预警消息设置)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FSender | 发送人 | varchar(255) | 255 |  |  |
| 3 | FReceiver | 接收人 | ntext | - |  |  |
| 4 | FInsideMessage | 发送方式 | char(1) | 1 |  |  |
| 5 | FResultMaxNum | 预警记录最大上限 | int | - |  |  |
| 6 | FAUTHSEPARATED | 数据权限隔离 | char(1) | 1 |  |  |
| 7 | FMobileMessageUrl | 轻应用消息地址 | nvarchar(255) | 255 |  |  |
| 8 | FMobileTemplateKey | 轻应用模板key | varchar(80) | 80 |  |  |
| 9 | FMobilePubAcctount | 轻应用公众号 | bigint | - |  |  |
| 10 | FMobileVarStyles | 轻应用变量样式 | ntext | - |  |  |

### 679. `T_BAS_WARNMESSAGESET_L` — T_BAS_WARNMESSAGESET_L（预警消息设置多语言）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FLOCALEID | 语言标示内码 | int | - | ✓ |  |
| 3 | FID | 消息设置内码 | varchar(36) | 36 | ✓ | PK |
| 4 | FTitle | 标题 | nvarchar(255) | 255 |  |  |
| 5 | FContent | 正文 | nvarchar(1000) | 1000 |  |  |
| 6 | FMergeTitle | 合并标题 | nvarchar(255) | 255 |  |  |
| 7 | FOutOffTitle | 显示标题 | nvarchar(255) | 255 |  |  |

### 680. `T_BAS_WARNMOBILEMESSAGE` — T_BAS_WARNMOBILEMESSAGE(预警移动明细消息)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FTitle | 标题 | nvarchar(255) | 255 | ✓ |  |
| 3 | FContent | 正文 | nvarchar(255) | 255 |  |  |
| 4 | FFORMATVALUE | 格式化值 | ntext | - |  |  |

### 681. `T_BAS_WARNSOLUTION` — T_BAS_WARNSOLUTION(预警方案)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FBillNo | 编码 | varchar(30) | 30 |  |  |
| 3 | FWARNOBJECT | 预警对象内码 | varchar(36) | 36 | ✓ |  |
| 4 | FWCPKID | 预警条件 | varchar(36) | 36 |  |  |
| 5 | FWARNLEVEL | 预警级别 | char(1) | 1 | ✓ |  |
| 6 | FWARNCYCLEID | 预警周期内码 | varchar(36) | 36 | ✓ |  |
| 7 | FRUN | 是否启用 | char(1) | 1 |  |  |
| 8 | FWARNMSGID | 预警消息内码 | varchar(36) | 36 | ✓ |  |
| 9 | FSUBSYSTEMID | 子系统内码 | varchar(36) | 36 | ✓ |  |
| 10 | FExecuteTime | 执行时间 | datetime | - |  |  |
| 11 | FStatus | 预警执行状态 | int | - | ✓ |  |
| 12 | FCREATORID | 创建人 | int | - |  |  |
| 13 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 14 | FMODIFIERID | 修改人 | int | - |  |  |
| 15 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 16 | FISDEFAULT | 系统预置 | char(1) | 1 | ✓ |  |

### 682. `T_BAS_WARNSOLUTION_L` — T_BAS_WARNSOLUTION_L(预警方案多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 预警方案主表内码 | varchar(36) | 36 |  | PK |
| 3 | FLOCALEID | 语言内码 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |

### 683. `T_BAS_WARNUSERMESSAGE` — T_BAS_WARNUSERMESSAGE（业务预警用户消息）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 消息ID | bigint | - | ✓ | PK |
| 2 | FLAPPMSGID | 轻应用消息ID | bigint | - | ✓ |  |
| 3 | FUSERID | 用户ID | bigint | - | ✓ |  |
| 4 | FCREATETIME | 创建时间 | datetime | - | ✓ |  |
| 5 | FWARNMSGID | 一般预警消息ID | varchar(36) | 36 |  |  |

### 684. `T_BAS_WISESOLUTION` — T_BAS_WISESOLUTION（Wise同步方案）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 方案编码 | varchar(50) | 50 | ✓ |  |
| 3 | FDBCONNECTION | 源系统连接 | int | - | ✓ |  |
| 4 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 5 | FSTATE | 执行状态 | char(1) | 1 |  |  |

### 685. `T_BAS_WISESOLUTIONBDENTRY` — T_BAS_WISESOLUTIONBDENTRY（Wise同步方案基础资料分录）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键ID | int | - | ✓ | PK |
| 2 | FID | 方案ID | int | - | ✓ | PK |
| 3 | FWISEBDMAPID | 基础资料映射ID | int | - | ✓ |  |
| 4 | FISSELECTED | 是否选择同步 | char(1) | 1 | ✓ |  |

### 686. `T_BAS_WISESOLUTIONBILLENTRY` — T_BAS_WISESOLUTIONBILLENTRY（Wise同步方案单据分录）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键ID | int | - | ✓ | PK |
| 2 | FID | 方案ID | int | - | ✓ | PK |
| 3 | FWISEBILLMAPID | 单据映射ID | int | - | ✓ |  |
| 4 | FISSELECTED | 是否选择 | char(1) | 1 | ✓ |  |

### 687. `T_BAS_WISESOLUTION_L` — T_BAS_WISESOLUTION_L（Wise同步方案多语言表）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | int | - | ✓ |  |
| 2 | FID | 方案ID | int | - | ✓ | PK |
| 3 | FLOCALEID | 多语言ID | int | - |  |  |
| 4 | FNAME | 方案名称 | nvarchar(50) | 50 |  |  |

### 688. `T_BAS_WXMenuSuite` — T_BAS_WXMenuSuite(微信菜单套件－单据头)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 |  |  |
| 3 | FCREATORID | 创建人 | int | - |  |  |
| 4 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 5 | FMODIFIERID | 修改人 | int | - |  |  |
| 6 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 7 | FDOCUMENTSTATUS | 状态 | char(1) | 1 |  |  |
| 8 | FISSYSPRESET | 系统预置 | char(1) | 1 | ✓ |  |

### 689. `T_BAS_WXMenuSuiteEntry` — T_BAS_WXMenuSuiteEntry(微信菜单套件－单据体)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FTOPNODE | 一级菜单节点 | int | - | ✓ |  |
| 4 | FTOPSEQ | 序号 | int | - | ✓ |  |

### 690. `T_BAS_WXMenuSuiteNode` — T_BAS_WXMenuSuiteNode(微信菜单套件节点)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNAME | 名称 | nvarchar(20) | 20 | ✓ |  |
| 3 | FMENUTYPE | 菜单类型 | varchar(20) | 20 |  |  |
| 4 | FTYPE | 发布类型 | varchar(20) | 20 |  |  |
| 5 | FOBJECTID | 业务对象 | varchar(36) | 36 |  |  |
| 6 | FURL | 链接URL | nvarchar(200) | 200 |  |  |
| 7 | FCUSTOMPARAMS | 自定义参数 | nvarchar(100) | 100 |  |  |

### 691. `T_BAS_WXMenuSuiteSubEntry` — T_BAS_WXMenuSuiteSubEntry(微信菜单套件－子单据体)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailID | 子分录内码 | int | - | ✓ |  |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FSUBNODE | 二级菜单节点 | int | - | ✓ |  |
| 4 | FSUBSEQ | 序号 | int | - | ✓ |  |

### 692. `T_BAS_WXMenuSuite_L` — T_BAS_WXMenuSuite_L(微信菜单套件－单据头多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言标识 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(225) | 225 | ✓ |  |

### 693. `T_BAS_WXuserMap` — T_BAS_WXuserMap(微信用户映射表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FOPENID | OpenID | nvarchar(50) | 50 | ✓ |  |
| 3 | FUSERID | 用户名 | nvarchar(50) | 50 | ✓ |  |
| 4 | FACCID | 公众号id | nvarchar(50) | 50 | ✓ |  |
| 5 | FBUSSID | 企业应用id | nvarchar(50) | 50 |  |  |

### 694. `T_BAS_YEARLYREPORT` — T_BAS_YEARLYREPORT(年度报告)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUserId | 用户 | int | - | ✓ |  |
| 2 | FDays | 天数 | int | - |  |  |
| 3 | FDuration | 小时数 | int | - |  |  |
| 4 | FEarliest | 最早时间 | datetime | - |  |  |
| 5 | FLatest | 最晚时间 | datetime | - |  |  |
| 6 | FLateFormId | 最晚登出使用的单据 | varchar(36) | 36 |  |  |
| 7 | FWorkTime | 录单所在时间区间 | char(1) | 1 |  |  |
| 8 | FWorkFlowCounts | 推动的工作流总数 | int | - |  |  |
| 9 | UpStreamId | 上游最亲密人 | int | - |  |  |
| 10 | UpStreamCounts | 上游最多流程数 | int | - |  |  |
| 11 | DownStreamId | 下游最亲密人 | int | - |  |  |
| 12 | DownStreamCounts | 下游最多流程数 | int | - |  |  |
| 13 | FUnusedForm | 未使用的单据 | varchar(36) | 36 |  |  |
| 14 | FKeyWord | 关键词 | int | - |  |  |

### 695. `T_BAS_YEARLYREPORTFORMS` — T_BAS_YEARLYREPORTFORMS(年度报告单据统计)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FUSERID | 用户 | int | - | ✓ |  |
| 3 | FFORMID | 单据 | varchar(32) | 32 | ✓ |  |
| 4 | FCOUNTER | 次数 | int | - |  |  |

### 696. `T_BAS_YEARLYREPORTKEYWORD` — T_BAS_YEARLYREPORTKEYWORD(年报关键词)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FWORD | 关键词 | nvarchar(10) | 10 | ✓ |  |
| 3 | FTYPE | 类型 | char(1) | 1 | ✓ |  |

### 697. `T_BAS_YUNZHIJIAERRORLOG` — T_BAS_YUNZHIJIAERRORLOG(云之家消息发送异常表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FMSGSOURCE | 消息来源 | nvarchar(100) | 100 |  |  |
| 3 | FMSGINFO | 入参参数 | nvarchar(2000) | 2000 |  |  |
| 4 | FYUNZHIJIAMSGINFO | 云之家消息体信息 | nvarchar(2000) | 2000 |  |  |
| 5 | FERRORINFO | 错误信息 | nvarchar(1000) | 1000 |  |  |
| 6 | FDATETIME | 执行时间 | datetime | - |  |  |
| 7 | FINTERFACETYPE | 消息类型 | varchar(2) | 2 |  |  |
| 8 | FISSUCCESS | 是否发送成功 | char(1) | 1 |  |  |
| 9 | FMSGSUMMARY | 消息摘要 | nvarchar(100) | 100 |  |  |

### 698. `T_BAS_YUNZHIJIAERRORLOGENTITY` — T_BAS_YUNZHIJIAERRORLOGENTITY(云之家消息发送异常单据体)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主表内码 | int | - | ✓ | PK |
| 2 | FENTITYID | 分录内码 | int | - | ✓ |  |
| 3 | FEXECUTEDATE | 执行时间 | datetime | - |  |  |
| 4 | FSTATUS | 执行状态 | varchar(1) | 1 |  |  |
| 5 | FERRORINFO | 错误信息 | nvarchar(1000) | 1000 |  |  |

### 699. `T_BAS_YUNZHIJIALOG` — T_BAS_YUNZHIJIALOG(云之家消息日志)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FMSGSOURCE | 消息来源 | nvarchar(100) | 100 |  |  |
| 3 | FMSGINFO | 入参参数 | ntext | - |  |  |
| 4 | FYUNZHIJIAMSGINFO | 云之家消息体信息 | ntext | - |  |  |
| 5 | FERRORINFO | 错误信息 | nvarchar(2000) | 2000 |  |  |
| 6 | FDATETIME | 执行时间 | datetime | - |  |  |
| 7 | FINTERFACETYPE | 消息类型 | varchar(1) | 1 |  |  |
| 8 | FISSUCCESS | 是否发送成功 | char(1) | 1 |  |  |
| 9 | FMSGSUMMARY | 消息摘要 | nvarchar(100) | 100 |  |  |
| 10 | FSENDUSERID | 发送人信息 | int | - |  |  |

### 700. `T_BD_CUSTINFO` — T_BD_CUSTINFO(客户信息)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | PRODUCTNO | 产品序列号 | varchar(50) | 50 | ✓ |  |
| 2 | SERVICEENDDATE | 服务有效期 | datetime | - | ✓ |  |

### 701. `T_BD_FLEXITEM` — T_BD_FLEXITEM(核算维度纵表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 核算维度ID | int | - | ✓ |  |
| 2 | FITEMID | 核算维度的值 | varchar(50) | 50 | ✓ |  |
| 3 | FDATAFIELDNAME | 核算维度对应的列名 | varchar(200) | 200 | ✓ |  |

### 702. `T_BD_FLEXITEMDETAILV` — T_BD_FLEXITEMDETAILV(核算维度数据表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FOPCODE | 快速输入码 | nvarchar(10) | 10 |  |  |
| 3 | FFLEX4 | 预设维度数据供应商 | int | - | ✓ |  |
| 4 | FFLEX5 | 预设维度数据部门 | int | - | ✓ |  |
| 5 | FFLEX6 | 预设维度数据客户 | int | - | ✓ |  |
| 6 | FFLEX7 | 预设维度数据员工 | int | - | ✓ |  |
| 7 | FFLEX8 | 预设维度数据物料 | int | - | ✓ |  |
| 8 | FFLEX9 | 预置维度数据费用项目 | int | - |  |  |
| 9 | FFLEX10 | 预置维度数据资产类别 | int | - |  |  |

### 703. `T_BD_FLEXITEMPROPERTY` — T_BD_FLEXITEMPROPERTY(自定义维度)

- 字段 **25** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FMASTERID | 分配后内码 | int | - | ✓ |  |
| 3 | FFORMID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 5 | FVALUETYPE | 值类型 | varchar(50) | 50 | ✓ |  |
| 6 | FVALUESOURCE | 值来源 | varchar(36) | 36 | ✓ |  |
| 7 | FVALUELIMIT | 值约束 | int | - | ✓ |  |
| 8 | FFLEXNUMBER | 自定义维度数据对应数据字段名称 | nvarchar(30) | 30 | ✓ |  |
| 9 | FISSYSPRESET | 系统预设 | char(1) | 1 | ✓ |  |
| 10 | FCREATORID | 创建人 | int | - | ✓ |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 13 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 14 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 15 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 16 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 17 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 18 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 19 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 20 | FCUSTOMDATATYPE | 自定义数据类型 | varchar(50) | 50 |  |  |
| 21 | FCUSTOMDATAPRECISION | 自定义维度整数精度 | int | - |  |  |
| 22 | FCUSTOMDATAACCURACY | 自定义维度小数精度 | int | - |  |  |
| 23 | FCUSTOMDATAMIN | 自定义维度最小值 | varchar(50) | 50 |  |  |
| 24 | FCUSTOMDATAMAX | 自定义维度最大值 | varchar(50) | 50 |  |  |
| 25 | FCUSTOMDATASTRMAXLEN | 自定义维度字符长度 | int | - |  |  |

### 704. `T_BD_FLEXITEMPROPERTY_L` — T_BD_FLEXITEMPROPERTY_L(自定义维度多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 辅助属性内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言标识 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 705. `T_BD_FLEXSITEMDETAILV` — T_BD_FLEXSITEMDETAILV(辅助属性数据表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FOPCODE | 编码 | nvarchar(10) | 10 |  |  |

### 706. `T_BD_LANGUAGE` — T_BD_LANGUAGE(系统支持语言)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCREATORID | 创建人 | int | - |  |  |
| 4 | FCREATEDATE | 创建日期 | DATETIME | - |  |  |
| 5 | FMODIFIERID | 修改人 | int | - |  |  |
| 6 | FMODIFYDATE | 修改日期 | DATETIME | - |  |  |
| 7 | FAPPROVERID | 审核人 | int | - |  |  |
| 8 | FAPPROVEDATE | 审核日期 | DATETIME | - |  |  |
| 9 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 10 | FFORBIDDATE | 禁用日期 | DATETIME | - |  |  |
| 11 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 12 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 13 | FISSYSTEMSET | 系统预设 | char(1) | 1 |  |  |
| 14 | FMSNUMBER | MS编码 | nvarchar(30) | 30 |  |  |
| 15 | FISLOGIN | 是否登录语言 | char(1) | 1 |  |  |
| 16 | FISDEFAULT | 是否默认语言 | char(1) | 1 | ✓ |  |

### 707. `T_BD_LANGUAGE_L` — T_BD_LANGUAGE_L(系统支持语言多语言表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - |  | PK |
| 3 | FLOCALEID | 语言标识 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

### 708. `T_BD_PRODUCTMODEL` — T_BD_PRODUCTMODEL(许可)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | nvarchar(50) | 50 | ✓ | PK |
| 2 | FDescription | FDescription | nvarchar(100) | 100 |  |  |
| 3 | FContent | FContent | image | - |  |  |
| 4 | FPackageId | FPackageId | varchar(36) | 36 | ✓ |  |
| 5 | FDate | FDate | datetime | - |  |  |
| 6 | FValidateContent | FValidateContent | image | - |  |  |

### 709. `T_BD_PRODUCTMODELRULES` — T_BD_PRODUCTMODELRULES（授权规则定义）

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBusinessDomainId | FBusinessDomainId | varchar(36) | 36 |  |  |
| 2 | FSubSystemId | FSubSystemId | varchar(36) | 36 |  |  |
| 3 | FSubFuncId | FSubFuncId | varchar(36) | 36 |  |  |
| 4 | FDetailFuncId | FDetailFuncId | varchar(36) | 36 |  |  |
| 5 | FObjectTypeId | FObjectTypeId | varchar(36) | 36 |  |  |
| 6 | FLicenseDomainId | FLicenseDomainId | varchar(36) | 36 |  |  |
| 7 | FSelect | FSelect | int | - |  |  |
| 8 | FUseSpanRule | FUseSpanRule | nvarchar(100) | 100 |  |  |
| 9 | FDataRecords | FDataRecords | int | - |  |  |
| 10 | FDemoPlugIn | FDemoPlugIn | varchar(200) | 200 |  |  |
| 11 | FUserDefineRuleId | FUserDefineRuleId | varchar(36) | 36 |  |  |
| 12 | FPKID | FPKID | varchar(36) | 36 | ✓ |  |

### 710. `T_BD_REGIONALSETTINGS` — T_BD_REGIONALSETTINGS（区域）

- 字段 **28** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOT | 小数点 | nvarchar(20) | 20 |  |  |
| 4 | FNEGATIVE | 负数 | nvarchar(20) | 20 |  |  |
| 5 | FDIGITGROUPINGSYMBOL | 数字分组符号 | nvarchar(20) | 20 |  |  |
| 6 | FNEGATIVENUMBERFORMAT | 负数格式 | nvarchar(20) | 20 |  |  |
| 7 | FDIGITGROUPINGFORMAT | 数字分组 | nvarchar(20) | 20 |  |  |
| 8 | FCURRENCYSYMBOL | 货币符号 | nvarchar(20) | 20 |  |  |
| 9 | FCURRENCYGROUPINGFORMAT | 货币分组 | nvarchar(20) | 20 |  |  |
| 10 | FCURRENCYGROUPINGSYMBOL | 货币分组符号 | nvarchar(20) | 20 |  |  |
| 11 | FCURRENCYDOT | 货币小数点 | nvarchar(20) | 20 |  |  |
| 12 | FPOSITIVECURRENCYFORMAT | 货币正数格式 | nvarchar(20) | 20 |  |  |
| 13 | FNEGATIVECURRENCYFORMAT | 货币负数格式 | nvarchar(20) | 20 |  |  |
| 14 | FSHORTDATE | 短日期 | nvarchar(20) | 20 |  |  |
| 15 | FLONGDATE | 长日期 | nvarchar(20) | 20 |  |  |
| 16 | FSHORTTIME | 短时间 | nvarchar(20) | 20 |  |  |
| 17 | FLONGTIME | 长时间 | nvarchar(20) | 20 |  |  |
| 18 | FCREATORID | 创建人 | int | - |  |  |
| 19 | FCREATEDATE | 创建日期 | DATETIME | - |  |  |
| 20 | FMODIFIERID | 修改人 | int | - |  |  |
| 21 | FMODIFYDATE | 修改日期 | DATETIME | - |  |  |
| 22 | FAPPROVERID | 审核人 | int | - |  |  |
| 23 | FAPPROVEDATE | 审核日期 | DATETIME | - |  |  |
| 24 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 25 | FFORBIDDATE | 禁用日期 | DATETIME | - |  |  |
| 26 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 27 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 28 | FISSYSTEMSET | 系统预设 | char(1) | 1 |  |  |

### 711. `T_BD_REGIONALSETTINGS_L` — T_BD_REGIONALSETTINGS_L(区域多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - |  | PK |
| 3 | FLOCALEID | 语言标识 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

### 712. `T_BD_TIMEZONES` — T_BD_TIMEZONES（时区）

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FTIMEOFFSET | 时差 | nvarchar(20) | 20 |  |  |
| 4 | FTIMEZONETYPE | 时区标准 | varchar(20) | 20 |  |  |
| 5 | FCREATORID | 创建人 | int | - |  |  |
| 6 | FCREATEDATE | 创建日期 | DATETIME | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | DATETIME | - |  |  |
| 9 | FAPPROVERID | 审核人 | int | - |  |  |
| 10 | FAPPROVEDATE | 审核日期 | DATETIME | - |  |  |
| 11 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 12 | FFORBIDDATE | 禁用日期 | DATETIME | - |  |  |
| 13 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 14 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 15 | FISSYSTEMSET | 系统预设 | char(1) | 1 |  |  |

### 713. `T_BD_TIMEZONES_L` — T_BD_TIMEZONES_L(时区多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - |  | PK |
| 3 | FLOCALEID | 语言标识 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

### 714. `T_BF_ARCHIVEFILES` — T_BF_ARCHIVEFILES (业务流程数据文件)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFileId | 内码 | int | - | ✓ |  |
| 2 | FFileName | 物理文件名 | varchar(200) | 200 |  |  |
| 3 | FFileContext | 文件内容 | ntext | - |  |  |
| 4 | FZipType | 压缩类型 | char(1) | 1 |  |  |
| 5 | FCreateTime | 创建时间 | datetime | - |  |  |

### 715. `T_BF_INSTAMOUNTBACKUP` — T_BF_INSTAMOUNTBACKUP (流程携带归档表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailId | 数据内码 | varchar(36) | 36 | ✓ |  |
| 2 | FRouteId | 路线内码 | varchar(36) | 36 | ✓ |  |
| 3 | FSourceField | 源单字段 | varchar(30) | 30 |  |  |
| 4 | FTargetField | 目标单字段 | varchar(30) | 30 | ✓ |  |
| 5 | FAmount | 携带数值 | decimal(23,10) | 23 | ✓ |  |
| 6 | FCreateTime | 创建时间 | datetime | - |  |  |
| 7 | FBackUpTime | 归档时间 | datetime | - |  |  |

### 716. `T_BF_INSTANCESNAP` — t_BF_InstanceSnap(业务流程跟踪快照表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fcid | 组合ID | varchar(120) | 120 | ✓ |  |
| 2 | fxmlbody | XML | xml | - |  |  |
| 3 | FCreateTime | 创建时间 | datetime | - |  |  |
| 4 | FModifyTime | 修改时间 | datetime | - |  |  |
| 5 | FFVersion | 版本 | varchar(1) | 1 | ✓ |  |

### 717. `T_BF_INSTANCESNAPHIS` — t_BF_InstanceSnapHis(业务流程跟踪快照表-历史)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fcid | 组合ID | varchar(120) | 120 | ✓ |  |
| 2 | fxmlbody | XML | xml | - |  |  |
| 3 | fxmlzip | 压缩XML | ntext | - |  |  |
| 4 | FZipType | 压缩类型 | char(1) | 1 |  |  |
| 5 | FCreateTime | 创建时间 | datetime | - |  |  |
| 6 | FModifyTime | 修改时间 | datetime | - |  |  |
| 7 | FBackUpTime | 归档时间 | datetime | - |  |  |

### 718. `T_BF_INSTARCHIVELOG` — T_BF_INSTARCHIVELOG (业务流程另存日志)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLogId | 内码 | int | - | ✓ |  |
| 2 | FTTableId | 目标单据表格Id | int | - |  |  |
| 3 | FTId | 目标单据内码 | int | - |  |  |
| 4 | FFileId | 另存文件Id | int | - |  |  |
| 5 | FBackUpTime | 归档时间 | datetime | - |  |  |

### 719. `T_BF_INSTBACKUP` — T_BF_INSTBACKUP (流程归档表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FInstanceId | 流程实例内码 | varchar(36) | 36 | ✓ |  |
| 2 | FFlowId | 流程内码 | varchar(36) | 36 | ✓ |  |
| 3 | FSourceId | 来源实例内码 | varchar(36) | 36 | ✓ |  |
| 4 | FMasterId | 全程实例内码 | varchar(36) | 36 | ✓ |  |
| 5 | FStatus | 实例状态 | char(1) | 1 | ✓ |  |
| 6 | FFirstFormId | 发起单据 | varchar(36) | 36 | ✓ |  |
| 7 | FFirstBillId | 发起单据内码 | int | - | ✓ |  |
| 8 | FFirstBillNo | 发起单据编号 | nvarchar(80) | 80 | ✓ |  |
| 9 | FStartTime | 实例创建时间 | datetime | - |  |  |
| 10 | FBackUpTime | 归档时间 | datetime | - |  |  |

### 720. `T_BF_INSTENTRYBACKUP` — T_BF_INSTENTRYBACKUP (流程路线归档表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRouteId | 路线内码 | varchar(36) | 36 | ✓ |  |
| 2 | FInstanceId | 流程实例内码 | varchar(36) | 36 | ✓ |  |
| 3 | FLineId | 流程图路线 | int | - | ✓ |  |
| 4 | FSTableName | 来源单据表格 | varchar(30) | 30 | ✓ |  |
| 5 | FSTableId | 来源单据表格Id | int | - |  |  |
| 6 | FSId | 来源单据内码 | int | - | ✓ |  |
| 7 | FTTableName | 目标单据表格 | varchar(30) | 30 | ✓ |  |
| 8 | FTTableId | 目标单据表格Id | int | - |  |  |
| 9 | FTId | 目标单据内码 | int | - | ✓ |  |
| 10 | FFirstNode | 流程首节点 | char(1) | 1 | ✓ |  |
| 11 | FCreateTime | 发生时间 | datetime | - |  |  |
| 12 | FBackUpTime | 归档时间 | datetime | - |  |  |

### 721. `T_BF_InstanceTrack` — t_bf_InstanceTrack(业务流程追踪表)

- 字段 **44** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCreateTime | 创建时间 | datetime | - | ✓ |  |
| 2 | FCreateBatchNo | 创建批次 | int | - | ✓ |  |
| 3 | FSeqInBatch | 批内序号 | int | - | ✓ |  |
| 4 | FMasterId | 全流程实例内码 | varchar(36) | 36 | ✓ |  |
| 5 | FTableNumber_1 | 单据表格编码1 | varchar(30) | 30 |  |  |
| 6 | FEntityId_1 | 单据分录内码1 | int | - |  |  |
| 7 | FTableNumber_2 | 单据表格编码2 | varchar(30) | 30 |  |  |
| 8 | FEntityId_2 | 单据分录内码2 | int | - |  |  |
| 9 | FTableNumber_3 | 单据表格编码3 | varchar(30) | 30 |  |  |
| 10 | FEntityId_3 | 单据分录内码3 | int | - |  |  |
| 11 | FTableNumber_4 | 单据表格编码4 | varchar(30) | 30 |  |  |
| 12 | FEntityId_4 | 单据分录内码4 | int | - |  |  |
| 13 | FTableNumber_5 | 单据表格编码5 | varchar(30) | 30 |  |  |
| 14 | FEntityId_5 | 单据分录内码5 | int | - |  |  |
| 15 | FTableNumber_6 | 单据表格编码6 | varchar(30) | 30 |  |  |
| 16 | FEntityId_6 | 单据分录内码6 | int | - |  |  |
| 17 | FTableNumber_7 | 单据表格编码7 | varchar(30) | 30 |  |  |
| 18 | FEntityId_7 | 单据分录内码7 | int | - |  |  |
| 19 | FTableNumber_8 | 单据表格编码8 | varchar(30) | 30 |  |  |
| 20 | FEntityId_8 | 单据分录内码8 | int | - |  |  |
| 21 | FTableNumber_9 | 单据表格编码9 | varchar(30) | 30 |  |  |
| 22 | FEntityId_9 | 单据分录内码9 | int | - |  |  |
| 23 | FTableNumber_10 | 单据表格编码10 | varchar(30) | 30 |  |  |
| 24 | FEntityId_10 | 单据分录内码10 | int | - |  |  |
| 25 | FTableNumber_11 | 单据表格编码11 | varchar(30) | 30 |  |  |
| 26 | FEntityId_11 | 单据分录内码11 | int | - |  |  |
| 27 | FTableNumber_12 | 单据表格编码12 | varchar(30) | 30 |  |  |
| 28 | FEntityId_12 | 单据分录内码12 | int | - |  |  |
| 29 | FTableNumber_13 | 单据表格编码13 | varchar(30) | 30 |  |  |
| 30 | FEntityId_13 | 单据分录内码13 | int | - |  |  |
| 31 | FTableNumber_14 | 单据表格编码14 | varchar(30) | 30 |  |  |
| 32 | FEntityId_14 | 单据分录内码14 | int | - |  |  |
| 33 | FTableNumber_15 | 单据表格编码15 | varchar(30) | 30 |  |  |
| 34 | FEntityId_15 | 单据分录内码15 | int | - |  |  |
| 35 | FTableNumber_16 | 单据表格编码16 | varchar(30) | 30 |  |  |
| 36 | FEntityId_16 | 单据分录内码16 | int | - |  |  |
| 37 | FTableNumber_17 | 单据表格编码17 | varchar(30) | 30 |  |  |
| 38 | FEntityId_17 | 单据分录内码17 | int | - |  |  |
| 39 | FTableNumber_18 | 单据表格编码18 | varchar(30) | 30 |  |  |
| 40 | FEntityId_18 | 单据分录内码18 | int | - |  |  |
| 41 | FTableNumber_19 | 单据表格编码19 | varchar(30) | 30 |  |  |
| 42 | FEntityId_19 | 单据分录内码19 | int | - |  |  |
| 43 | FTableNumber_20 | 单据表格编码20 | varchar(30) | 30 |  |  |
| 44 | FEntityId_20 | 单据分录内码20 | int | - |  |  |

### 722. `T_BF_MYFAVOURITE` — t_BF_MyFavourite(我的收藏)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FPublishEntryId | 流程配置 | int | - | ✓ |  |
| 3 | FUserId | 用户内码 | int | - | ✓ |  |
| 4 | FOrgId | 组织内码 | int | - | ✓ |  |

### 723. `T_BF_SNAPBACKUP` — T_BF_SNAPBACKUP (快照归档表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fcid | 组合ID | varchar(120) | 120 | ✓ |  |
| 2 | fxmlbody | XML | xml | - |  |  |
| 3 | fxmlzip | 压缩XML | ntext | - |  |  |
| 4 | FZipType | 压缩类型 | char(1) | 1 |  |  |
| 5 | FCreateTime | 创建时间 | datetime | - |  |  |
| 6 | FModifyTime | 修改时间 | datetime | - |  |  |
| 7 | FBackUpTime | 归档时间 | datetime | - |  |  |

### 724. `T_BF_SNAPBACKUP2` — T_BF_SNAPBACKUP (快照归档表)2

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fcid | 组合ID | varchar(120) | 120 | ✓ |  |
| 2 | fxmlbody | XML | xml | - |  |  |
| 3 | fxmlzip | 压缩XML | ntext | - |  |  |
| 4 | FZipType | 压缩类型 | char(1) | 1 |  |  |
| 5 | FCreateTime | 创建时间 | datetime | - |  |  |
| 6 | FModifyTime | 修改时间 | datetime | - |  |  |
| 7 | FBackUpTime | 归档时间 | datetime | - |  |  |
| 8 | FFVersion | 版本 | varchar(1) | 1 | ✓ |  |

### 725. `T_BF_SnapBU_RValue` — T_BF_SnapBU_RValue(反写数据)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSRsId | 内码 | bigint | - | ✓ |  |
| 2 | FRulePKId | 数据行反写规则内码 | bigint | - |  |  |
| 3 | FRValue | 反写值 | Decimal(25,10) | 25 |  |  |
| 4 | FSTableName | 上游单表名 | varchar(30) | 30 |  |  |
| 5 | FSId | 上游单内码 | bigint | - |  |  |

### 726. `T_BF_SnapHis_RValue` — T_BF_SnapHis_RValue(反写数据)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSRsId | 内码 | bigint | - | ✓ |  |
| 2 | FRulePKId | 数据行反写规则内码 | bigint | - |  |  |
| 3 | FRValue | 反写值 | Decimal(25,10) | 25 |  |  |
| 4 | FSTableName | 上游单表名 | varchar(30) | 30 |  |  |
| 5 | FSId | 上游单内码 | bigint | - |  |  |

### 727. `T_BF_Snap_RValue` — T_BF_Snap_RValue(反写数据)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSRsId | 内码 | bigint | - | ✓ |  |
| 2 | FRulePKId | 数据行反写规则内码 | bigint | - |  |  |
| 3 | FRValue | 反写值 | Decimal(25,10) | 25 |  |  |
| 4 | FSTableName | 上游单表名 | varchar(30) | 30 |  |  |
| 5 | FSId | 上游单内码 | bigint | - |  |  |

### 728. `T_BF_TABLEDEFINE` — t_bf_TableDefine(单据表格定义)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTableId | 表格内码 | varchar(36) | 36 | ✓ |  |
| 2 | FTableNumber | 表格编码 | varchar(30) | 30 | ✓ |  |
| 3 | FFormId | 单据 | varchar(36) | 36 | ✓ |  |
| 4 | FEntityKey | 实体 | varchar(30) | 30 | ✓ |  |
| 5 | FSeq | 表格序号 | int | - |  |  |

### 729. `T_BF_TrackBackUpLog` — t_bf_TrackBackUpLog(业务流程跟踪归档记录)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBackUpTime | 归档时间 | datetime | - | ✓ |  |

### 730. `T_BOS_APPSERVER` — T_BOS_APPSERVER(站点服务器表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 |  |  |
| 3 | FNAME | 名称 | nvarchar(30) | 30 |  |  |
| 4 | FSERVERURL | 服务器链接 | nvarchar(50) | 50 |  |  |
| 5 | FCOMPUTER | 计算机 | nvarchar(30) | 30 |  |  |
| 6 | FIP | IP地址 | varchar(36) | 36 |  |  |
| 7 | FDATE | 时间 | datetime | - |  |  |
| 8 | FDESCRIPTION | 说明 | nvarchar(100) | 100 |  |  |
| 9 | FSITENAME | 站点名 | nvarchar(50) | 50 |  |  |
| 10 | FVDNAME | VD名 | nvarchar(50) | 50 |  |  |

### 731. `T_BOS_BACKAPPTASK` — T_BOS_BACKAPPTASK（后台服务任务）

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTitle | 任务标题 | varchar(255) | 255 |  |  |
| 2 | FOriginatorId | 发起人 | int | - | ✓ |  |
| 3 | FExecutorType | 执行器类型 | varchar(500) | 500 | ✓ |  |
| 4 | FPriority | 优先级 | int | - | ✓ |  |
| 5 | FStatus | 状态 | int | - | ✓ |  |
| 6 | FProgress | 进度 | int | - |  |  |
| 7 | FProperties | 依赖参数 | ntext | - |  |  |
| 8 | FBOSContext | 依赖上下文 | ntext | - | ✓ |  |
| 9 | FLog | 日志 | ntext | - |  |  |
| 10 | FComputeSource | 计算服务机器标识 | varchar(80) | 80 |  |  |
| 11 | FComputeId | 任务内码 | varchar(80) | 80 | ✓ |  |

### 732. `T_BOS_BIZTIPS` — T_BOS_BIZTIPS(业务提示语主表)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FSUBSYSTEMID | 子系统 | varchar(36) | 36 |  |  |
| 3 | FISV | 开发商代码 | varchar(36) | 36 |  |  |
| 4 | FNUMBER | 编码 | varchar(200) | 200 | ✓ |  |
| 5 | FMSGTYPE | 消息类型 | int | - |  |  |
| 6 | FMSGBUTTONS | 消息按钮组合 | int | - |  |  |
| 7 | FISUNHIT | 新发现条目 | char(1) | 1 |  |  |
| 8 | FISSHOWDETAIL | 显示明细 | char(1) | 1 |  |  |
| 9 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 10 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 11 | FMODIFIERID | 修改人 | int | - |  |  |
| 12 | FMODIFYDATE | 修改时间 | datetime | - |  |  |
| 13 | FCREATORID | 创建人 | int | - |  |  |
| 14 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 15 | FISSYSPRESET | 系统预置 | char(1) | 1 |  |  |
| 16 | FISUNHITUPLOAD | 新发现条目已上传 | char(1) | 1 |  |  |
| 17 | FOBJECTTYPEID | 业务单据表单ID | varchar(36) | 36 |  |  |
| 18 | FTOPCLASSID | 领域Id | varchar(36) | 36 |  |  |
| 19 | FROUTYPE | 适用范围 | int | - |  |  |
| 20 | FCUSTOMNAME | 用户名称 | nvarchar(255) | 255 |  |  |
| 21 | FExtendType | 扩展类型 | int | - |  |  |
| 22 | FASMVER | 组件版本 | varchar(20) | 20 |  |  |

### 733. `T_BOS_BIZTIPS_ENTRY` — T_BOS_BIZTIPS_ENTRY(业务提示语明细)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 明细主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 业务主键 | varchar(36) | 36 |  | PK |
| 3 | FTIPSLEVEL | 提示级别 | int | - |  |  |

### 734. `T_BOS_BIZTIPS_ENTRY_L` — T_BOS_BIZTIPS_ENTRY_L(业务提示语明细多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | varchar(36) | 36 | ✓ |  |
| 2 | FEntryID | 明细主键 | varchar(36) | 36 |  |  |
| 3 | FLocaleID | 语言ID | int | - |  |  |
| 4 | FBTMESSAGE | 提示消息 | nvarchar(200) | 200 |  |  |
| 5 | FBTDESCRIPTION | 提示描述 | nvarchar(1000) | 1000 |  |  |

### 735. `T_BOS_BIZTIPS_INVE` — T_BOS_BIZTIPS_INVE(业务提示语调查表)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FBIZTIPSNUMBER | 业务提示语编码 | varchar(200) | 200 |  |  |
| 3 | FCUSTOMNAME | 客户名称 | nvarchar(255) | 255 |  |  |
| 4 | FUSERNAME | 登录用户名 | nvarchar(50) | 50 |  |  |
| 5 | FMODIFYDATE | 修改时间 | datetime | - |  |  |
| 6 | FISUPLOAD | 已经上传 | char(1) | 1 |  |  |
| 7 | FINVESTVALUE | 调查值 | nvarchar(100) | 100 |  |  |
| 8 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 9 | FIPADDRESS | 调查用户IP地址 | varchar(100) | 100 |  |  |
| 10 | FNAMERETAIN | 保留名称 | nvarchar(200) | 200 |  |  |
| 11 | FREMARK | 备注信息 | nvarchar(1000) | 1000 |  |  |
| 12 | FHELPFUL | 有帮助 | char(1) | 1 |  |  |
| 13 | FExtendType | 扩展类型 | int | - |  |  |
| 14 | FASMVER | 组件版本 | varchar(20) | 20 |  |  |
| 15 | FLocaleID | 语言ID | int | - |  |  |

### 736. `T_BOS_BIZTIPS_L` — T_BOS_BIZTIPS_L(业务提示语主表多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 业务主键 | varchar(36) | 36 |  | PK |
| 3 | FLocaleID | 语言ID | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(200) | 200 |  |  |
| 5 | FDESCRIPTION | 描述信息 | nvarchar(1000) | 1000 |  |  |

### 737. `T_BOS_COMPUTETASK` — T_BOS_COMPUTETASK（计算任务）

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FComputeId | 任务内码 | varchar(80) | 80 | ✓ |  |
| 2 | FTitle | 任务标题 | varchar(255) | 255 |  |  |
| 3 | FOriginatorId | 发起人 | int | - | ✓ |  |
| 4 | FExecutorType | 执行器类型 | varchar(500) | 500 | ✓ |  |
| 5 | FPriority | 优先级 | int | - | ✓ |  |
| 6 | FStatus | 状态 | int | - | ✓ |  |
| 7 | FProgress | 进度 | int | - |  |  |
| 8 | FProperties | 依赖参数 | ntext | - |  |  |
| 9 | FBOSContext | 依赖上下文 | ntext | - | ✓ |  |
| 10 | FLog | 日志 | ntext | - |  |  |
| 11 | FComputeSource | 计算服务机器标识 | varchar(80) | 80 |  |  |

### 738. `T_BOS_CUSTOMPACKAGE` — T_BOS_CUSTOMPACKAGE(用户自定义部署包)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FCOMPUTENAME | 机器名 | nvarchar(100) | 100 |  |  |
| 3 | FDEPLOYMETADATA | 提取元数据 | ntext | - |  |  |

### 739. `T_BOS_CUSTOMPACKAGE_L` — T_BOS_CUSTOMPACKAGE_L(用户自定义扩展包多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 主表内码 | varchar(36) | 36 |  | PK |
| 3 | FLOCALEID | 语言内码 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(250) | 250 |  |  |

### 740. `T_BOS_DependentPackage` — T_BOS_DependentPackage(依赖包)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FPkgId | 包主键 | varchar(36) | 36 |  |  |
| 3 | FDependent_PkgId | 依赖包Id | varchar(36) | 36 |  |  |

### 741. `T_BOS_DevReport` — T_BOS_DevReport

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FReportID | FReportID | varchar(36) | 36 | ✓ |  |
| 2 | FBillFormID | FBillFormID | varchar(36) | 36 |  |  |
| 3 | FSubSystemID | FSubSystemID | varchar(36) | 36 |  |  |
| 4 | FUserDefine | FUserDefine | bigint | - |  |  |
| 5 | FModifyTime | FModifyTime | datetime | - |  |  |
| 6 | FReportType | FReportType | int | - |  |  |
| 7 | FCreateId | FCreateId | int | - |  |  |
| 8 | FCreateDateTime | FCreateDateTime | datetime | - |  |  |
| 9 | FSelectedPage | FSelectedPage | varchar(500) | 500 |  |  |

### 742. `T_BOS_DevReportDSRelation` — T_BOS_DevReportDSRelation

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FReportID | FReportID | varchar(36) | 36 |  |  |
| 3 | FOriginDSourceID | FOriginDSourceID | varchar(36) | 36 |  |  |
| 4 | FDestiDSourceID | FDestiDSourceID | varchar(36) | 36 |  |  |
| 5 | FOriginFieldName | FOriginFieldName | nvarchar(100) | 100 |  |  |
| 6 | FDestiFieldName | FDestiFieldName | nvarchar(100) | 100 |  |  |

### 743. `T_BOS_DevReportDataSource` — T_BOS_DevReportDataSource

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FReportID | FReportID | varchar(36) | 36 |  |  |
| 3 | FDataSourceType | FDataSourceType | int | - |  |  |
| 4 | FDefaultFilter | FDefaultFilter | ntext | - |  |  |
| 5 | FObjectTypeID | FObjectTypeID | nvarchar(80) | 80 |  |  |
| 6 | FIndex | FIndex | int | - |  |  |

### 744. `T_BOS_DevReport_L` — T_BOS_DevReport_L

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | varchar(36) | 36 | ✓ |  |
| 2 | FReportID | FReportID | varchar(36) | 36 |  |  |
| 3 | FLocaleId | FLocaleId | int | - |  |  |
| 4 | FName | FName | nvarchar(80) | 80 |  |  |

### 745. `T_BOS_ExclusivePackage` — T_BOS_ExclusivePackage(互斥包)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FPkgId | 包主键 | varchar(36) | 36 |  |  |
| 3 | FExclusive_PkgId | 互斥包Id | varchar(36) | 36 |  |  |

### 746. `T_BOS_Expenses` — T_BOS_Expenses(费用支出)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(50) | 50 |  |  |
| 3 | FPRICE | 价格 | decimal(23,10) | 23 |  |  |
| 4 | FCATEGORY | 类别 | nvarchar(50) | 50 |  |  |
| 5 | FACCOUNT | 帐户 | nvarchar(50) | 50 |  |  |
| 6 | FMEMBERS | 成员 | nvarchar(50) | 50 |  |  |
| 7 | FPROJECT | 项目 | nvarchar(50) | 50 |  |  |
| 8 | FPLACE | 地点 | nvarchar(50) | 50 |  |  |
| 9 | FDATE | 日期 | datetime | - |  |  |
| 10 | FREMARKS | 多行文本 | nvarchar(255) | 255 |  |  |

### 747. `T_BOS_H5LINKSCONFIG` — T_BOS_H5LINKSCONFIG(H5链接卡片配置)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FLINK | 外部链接地址 | varchar(1000) | 1000 |  |  |
| 3 | FTYPE | 是否内置 | char(1) | 1 |  |  |
| 4 | FICONADDRESS | 图标 | varchar(1000) | 1000 |  |  |
| 5 | FORDER | 顺序 | int | - |  |  |
| 6 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 7 | FUSERID | 用户 | bigint | - |  |  |
| 8 | FSERVICEID | 服务ID | int | - |  |  |
| 9 | FFROMID | 表单ID | varchar(36) | 36 |  |  |

### 748. `T_BOS_H5LINKSCONFIG_L` — T_BOS_H5LINKSCONFIG_L(H5链接卡片配置多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 关联内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言代码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |

### 749. `T_BOS_ISV` — T_BOS_ISV(开发商)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FISVId | 开发商ID | varchar(36) | 36 | ✓ |  |
| 2 | FLevel | 级别 | int | - |  |  |
| 3 | FNUMBER | 代码 | nvarchar(50) | 50 |  |  |
| 4 | FDevCode | 开发商标识 | varchar(4) | 4 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

### 750. `T_BOS_ISV_l` — T_BOS_ISV_l(ISV多语言表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKId | 多语言主键 | varchar(36) | 36 | ✓ |  |
| 2 | FISVID | 数据内码 | varchar(36) | 36 | ✓ |  |
| 3 | FLocaleId | 语言标示 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(80) | 80 |  |  |
| 5 | FDescription | 描述 | nvarchar(255) | 255 |  |  |

### 751. `T_BOS_InstalledPackage` — T_BOS_InstalledPackage(已经启用的包)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPkgId | 包Id | VARCHAR(36) | 36 | ✓ |  |
| 2 | FDate | 日期 | datetime | - |  |  |
| 3 | FVersion | 包版本 | VARCHAR(20) | 20 | ✓ |  |

### 752. `T_BOS_METADATAMANAGER` — T_BOS_METADATAMANAGER(元数据管理)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FObjectID | 业务对象ID(FObjectID) | varchar(36) | 36 | ✓ |  |
| 2 | FCheckedOutFUser | FCheckedOutFUser | varchar(50) | 50 |  |  |
| 3 | FCheckedOutData | FCheckedOutData | datetime | - |  |  |

### 753. `T_BOS_PRDPKGLOG` — T_BOS_PRDPKGLOG(安装包执行日志)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FPRDPKG | 安装包名称 | varchar(36) | 36 |  |  |
| 3 | FOPERATION | 操作 | varchar(36) | 36 |  |  |
| 4 | FCOMPUTER | 计算机 | nvarchar(50) | 50 |  |  |
| 5 | FIP | IP地址 | varchar(36) | 36 |  |  |
| 6 | FUSERID | 操作用户 | int | - |  |  |
| 7 | FDATE | 操作时间 | datetime | - |  |  |

### 754. `T_BOS_PRDPKGLOGDETAIL` — T_BOS_PRDPKGLOGDETAIL(安装包执行明细日志)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 单据体 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 内码 | varchar(36) | 36 |  | PK |
| 3 | FDATETIME | 启用时间 | datetime | - |  |  |
| 4 | FDETAILLOG | 日志 | nvarchar(500) | 500 |  |  |
| 5 | FDATACENTER | 数据中心 | varchar(36) | 36 |  |  |

### 755. `T_BOS_PRINTTASK` — T_BOS_PRINTTASK（后台打印任务）

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FTASKNAME | 任务名称 | nvarchar(100) | 100 | ✓ |  |
| 3 | FSTATUS | 任务状态 | char(1) | 1 | ✓ |  |
| 4 | FFORMID | 表单Id | varchar(36) | 36 | ✓ |  |
| 5 | FSCHEMEID | 过滤方案Id | varchar(36) | 36 | ✓ |  |
| 6 | FFILTERPARAMTER | 自定义参数 | ntext | - | ✓ |  |
| 7 | FQUERYPARAMTER | 查询参数 | ntext | - | ✓ |  |
| 8 | FCONTEXT | 操作上下文 | ntext | - | ✓ |  |
| 9 | FPRINTPARAMTER | 打印参数 | ntext | - | ✓ |  |
| 10 | FPAGEPARAMTER | 页面参数 | ntext | - | ✓ |  |
| 11 | FACTIONTYPEID | 任务类型 | varchar(10) | 10 | ✓ |  |
| 12 | FOPERATIONTYPEID | 套打操作类型 | varchar(10) | 10 | ✓ |  |
| 13 | FERRORMSG | 错误信息 | ntext | - |  |  |
| 14 | FCREATORID | 创建者 | int | - | ✓ |  |
| 15 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 16 | FEXPORTMODE | 引出方式 | varchar(10) | 10 | ✓ |  |

### 756. `T_BOS_PRINTTASKENTRY` — T_BOS_PRINTTASKENTRY（后台打印任务数据包）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据头内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FENTRYID | 分录行内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FPRINTERNAME | 打印机名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FPRINTDATA | 打印数据包 | ntext | - | ✓ |  |

### 757. `T_BOS_Package` — T_BOS_Package(包)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPkgId | 包Id | varchar(36) | 36 | ✓ |  |
| 2 | FParentPkgId | 父包Id | varchar(36) | 36 |  |  |
| 3 | FPkgType | 包类型 | int | - |  |  |
| 4 | FMasterId | 主Id | varchar(36) | 36 |  |  |
| 5 | FISVId | 开发商Id | varchar(36) | 36 |  |  |
| 6 | FVersion | 版本 | varchar(20) | 20 |  |  |
| 7 | FBOSVersion | BOS版本 | varchar(20) | 20 |  |  |
| 8 | FCodeBase | Internet下载地址 | nvarchar(250) | 250 |  |  |
| 9 | FExtendedPackageId | 扩展自包Id | varchar(36) | 36 |  |  |
| 10 | FIncludedExtended | 是否包含扩展包发布 | char(1) | 1 |  |  |
| 11 | FCanBeStopped | 是否允许停止 | char(1) | 1 |  |  |
| 12 | FDate | 日期 | DATETIME | - |  |  |
| 13 | FExtendedPackages | 包的版本路径 | xml | - |  |  |
| 14 | FPackageDefination | 包定义XML | xml | - |  |  |
| 15 | FISREPLACE | 是否允许重复执行 | int | - | ✓ |  |
| 16 | FPackageCategory | 包类别 | int | - | ✓ |  |
| 17 | FNumber | 代码 | nvarchar(50) | 50 |  |  |
| 18 | FDeployType | 部署类型 | varchar(10) | 10 |  |  |

### 758. `T_BOS_PackageVersionPolicy` — T_BOS_PackageVersionPolicy(包版本策略)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 唯一标识 | varchar(36) | 36 | ✓ |  |
| 2 | FPkgId | 内码 | varchar(36) | 36 |  |  |
| 3 | FVersion | 兼容版本 | varchar(20) | 20 |  |  |
| 4 | FIsCompatible | 兼容/互斥 | char(1) | 1 |  |  |

### 759. `T_BOS_Package_l` — T_BOS_Package_l（包多语言表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKId | 多语言主键 | varchar(36) | 36 | ✓ |  |
| 2 | FPkgId | 数据内码 | varchar(36) | 36 | ✓ |  |
| 3 | FLocaleId | 语言标示 | int | - | ✓ |  |
| 4 | FName | 名称 | nvarchar(80) | 80 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

### 760. `T_BOS_RESSUBSYSTEM` — T_BOS_RESSUBSYSTEM(多语言子系统)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FNUMBER | FNUMBER | nvarchar(200) | 200 |  |  |
| 3 | FNAME | FNAME | nvarchar(200) | 200 |  |  |
| 4 | FRULE | FRULE | nvarchar(200) | 200 |  |  |
| 5 | FVERSION | FVERSION | nvarchar(20) | 20 |  |  |
| 6 | FSTARTID | FSTARTID | int | - |  |  |
| 7 | FMAXID | FMAXID | int | - |  |  |
| 8 | FOUTSTARTID | FOUTSTARTID | int | - |  |  |
| 9 | FOUTMAXID | FOUTMAXID | int | - |  |  |

### 761. `T_BOS_SUBSYSSUGGFUNS` — T_BOS_SUBSYSSUGGFUNS(子系统建议功能)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | nvarchar(50) | 50 | ✓ | PK |
| 2 | FUSERID | 用户 | int | - |  |  |
| 3 | FDETAILFUNCID | 功能详情ID | nvarchar(50) | 50 |  |  |
| 4 | FSUBSYSID | 子系统ID | nvarchar(50) | 50 |  |  |
| 5 | FSEQ | 次序 | int | - |  |  |

### 762. `T_CLOUDERPMESSAGE` — T_CLOUDERPMESSAGE(金蝶公有云消息)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FTITLE | 消息标题 | nvarchar(501) | 501 | ✓ |  |
| 3 | FCONTENT | 消息内容 | nvarchar(2000) | 2000 | ✓ |  |
| 4 | FNOTICETYPE | 消息类别 | varchar(20) | 20 | ✓ |  |
| 5 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 6 | FPUBLISHER | 发布人 | nvarchar(50) | 50 | ✓ |  |
| 7 | FPUBLISHDATE | 发布日期 | datetime | - |  |  |
| 8 | FPUBLISHSTATUS | 发布状态 | char(1) | 1 | ✓ |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FIMAGEFILESERVER | 发布图片（文件服务器） | nvarchar(50) | 50 | ✓ |  |
| 11 | FIMAGE | 图片 | image | - |  |  |
| 12 | FURL | 消息链接 | nvarchar(500) | 500 | ✓ |  |
| 13 | FCLOUDID | 云通行证ID | nvarchar(100) | 100 | ✓ |  |
| 14 | FSTATUS | 消息状态（0-未读 1-已读） | varchar(20) | 20 | ✓ |  |
| 15 | FPRIORITY | 优先级(0-高 1-中 2-低) | varchar(20) | 20 | ✓ |  |
| 16 | FMESSAGETYPE | 消息类型（0-演示视频 1-文档 2-运维通知 3-服务消息 4-业务消息 5-云ERP新闻 6-公告） | varchar(20) | 20 | ✓ |  |
| 17 | FISBROADCAST | 是否广播 | char(1) | 1 | ✓ |  |
| 18 | FCOURSEID | 云课堂ID | nvarchar(20) | 20 | ✓ |  |
| 19 | FTOPDATE | 置顶到期日 | datetime | - |  |  |
| 20 | FCLOUDIDS | 云课堂xml内容 | xml | - |  |  |
| 21 | FISTOP | 是否置顶 | char(1) | 1 | ✓ |  |
| 22 | FUSERID | 用户ID | nvarchar(50) | 50 | ✓ |  |

### 763. `T_KDS_AutoCreateRptLog` — T_KDS_AutoCreateRptLog(报表自动生成日志)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FSchemeId | 方案ID | int | - | ✓ |  |
| 3 | FReportId | 生成报表ID | varchar(36) | 36 | ✓ |  |
| 4 | FReportName | 生成报表全名 | nvarchar(200) | 200 | ✓ |  |
| 5 | FCheckSuccess | 报表检查成功 | char(1) | 1 | ✓ |  |
| 6 | FCheckMessage | 报表检查结果 | ntext | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FFREQUENCY | 执行频率 | int | - |  |  |

### 764. `T_KDS_DynamicRange` — T_KDS_DynamicRange(报表动态罗列区块)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSheetID | FSheetID | varchar(36) | 36 | ✓ |  |
| 2 | FRptID | FRptID | varchar(36) | 36 | ✓ |  |
| 3 | FRangeID | FRangeID | varchar(36) | 36 | ✓ |  |
| 4 | FDimensionInfo | FDimensionInfo | ntext | - |  |  |

### 765. `T_KDS_ItemInRpt` — T_KDS_ItemInRpt(报表项目数据关系)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 关系内码 | int | - | ✓ | PK |
| 2 | FItemDataID | 项目数据内码 | int | - | ✓ |  |
| 3 | FRptID | 报表内码 | varchar(36) | 36 | ✓ |  |

### 766. `T_KDS_KPI` — T_KDS_KPI(KPI取数参数方案 - KPI指标分录行 )

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 父表内码 | int | - | ✓ | PK |
| 2 | FEntryID | 内码 | int | - | ✓ |  |
| 3 | FSeq | 序号 | int | - |  |  |
| 4 | FKPIName | KPI指标 | nvarchar(80) | 80 | ✓ |  |
| 5 | FItemDataTypeId | 项目数据类型 | int | - | ✓ |  |

### 767. `T_KDS_KPIDefinition` — T_KDS_KPIDefinition（KPI指标定义）

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FItemDataType | 项目数据类型 | int | - | ✓ |  |
| 3 | FExpress | 公式表达式(取数公式) | varchar(1000) | 1000 | ✓ |  |
| 4 | FNumber | 编号 | nvarchar(30) | 30 | ✓ |  |
| 5 | FDocumentStatus | 单据状态 | char(1) | 1 | ✓ |  |
| 6 | FCreatorId | 创建人 | int | - | ✓ |  |
| 7 | FCreateDate | 创建日期 | datetime | - |  |  |
| 8 | FModifierId | 修改人 | int | - | ✓ |  |
| 9 | FModifyDate | 修改日期 | datetime | - |  |  |
| 10 | FAuditorID | 审核人 | int | - | ✓ |  |
| 11 | FAuditDate | 审核日期 | datetime | - |  |  |
| 12 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 13 | FFORBIDDERID | 作废人 | int | - | ✓ |  |
| 14 | FFORBIDDATE | 作废日期 | datetime | - |  |  |
| 15 | FItemTypeID | KPI指标类型 | int | - | ✓ |  |
| 16 | FIsSysPreset | 系统预置 | char(1) | 1 |  |  |

### 768. `T_KDS_KPIDefinition_L` — T_KDS_KPIDefinition_L(KPI指标定义多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FLocaleId | 本地语言内码 | int | - | ✓ |  |
| 4 | FName | KPI指标 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDescription | 描述 | nvarchar(255) | 255 |  |  |

### 769. `T_KDS_KPIPERMISSION` — T_KDS_KPIPERMISSION(KPI数据授权)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCreatorId | 创建人 | int | - | ✓ |  |
| 4 | FCreateDate | 创建日期 | datetime | - |  |  |
| 5 | FModifierId | 修改人 | int | - | ✓ |  |
| 6 | FModifyDate | 修改日期 | datetime | - |  |  |
| 7 | FApproverId | 审核人 | int | - | ✓ |  |
| 8 | FApproveDate | 审核日期 | datetime | - |  |  |
| 9 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 10 | FDocumentStatus | 单据状态 | char(1) | 1 | ✓ |  |
| 11 | FISALL | 所有KPI指标有权 | char(1) | 1 |  |  |

### 770. `T_KDS_KPIPERMISSIONENTRY` — T_KDS_KPIPERMISSIONENTRY(KPI数据授权 - KPI指标分录行)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 父表内码 | int | - | ✓ | PK |
| 2 | FEntryID | 内码 | int | - | ✓ |  |
| 3 | FSeq | 序号 | int | - |  |  |
| 4 | FKPIID | KPI指标 | int | - | ✓ |  |
| 5 | FORGID | 组织 | int | - | ✓ |  |
| 6 | FSchemeID | KPI取数参数方案 | nvarchar(30) | 30 | ✓ |  |

### 771. `T_KDS_KPIPERMISSIONROLE` — T_KDS_KPIPERMISSIONROLE(KPI数据授权 - 角色分录行)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 父表内码 | int | - | ✓ | PK |
| 2 | FEntryID | 内码 | int | - | ✓ |  |
| 3 | FSeq | 序号 | int | - |  |  |
| 4 | FRoleID | 角色编码 | int | - | ✓ |  |

### 772. `T_KDS_KPIPERMISSION_L` — T_KDS_KPIPERMISSION_L(KPI数据授权多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FLOCALEID | 本地语言内码 | int | - | ✓ |  |
| 3 | FID | 主表内码 | int | - | ✓ | PK |
| 4 | FName | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

### 773. `T_KDS_KPIParam` — T_KDS_KPIParam(KPI取数参数方案 - 参数分录行)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 父表内码 | int | - | ✓ | PK |
| 2 | FEntryID | 内码 | int | - | ✓ |  |
| 3 | FSeq | 序号 | int | - |  |  |
| 4 | FParamName | 参数名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FParamValue | 参数值 | nvarchar(255) | 255 | ✓ |  |

### 774. `T_KDS_KPIParamScheme` — T_KDS_KPIParamScheme(KPI取数参数方案)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 方案编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FORGID | 组织 | int | - | ✓ |  |
| 4 | FBillNo | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 5 | FDocumentStatus | 单据状态 | char(1) | 1 | ✓ |  |
| 6 | FCreatorId | 创建人 | int | - | ✓ |  |
| 7 | FCreateDate | 创建日期 | datetime | - |  |  |
| 8 | FModifierId | 修改人 | int | - | ✓ |  |
| 9 | FModifyDate | 修改日期 | datetime | - |  |  |
| 10 | FApproverId | 审核人 | int | - | ✓ |  |
| 11 | FApproveDate | 审核日期 | datetime | - |  |  |
| 12 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |

### 775. `T_KDS_KPIParamScheme_L` — T_KDS_KPIParamScheme_L(KPI取数参数方案多语言表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FLOCALEID | 本地语言内码 | int | - | ✓ |  |
| 3 | FName | 方案名称 | nvarchar(80) | 80 | ✓ |  |
| 4 | FID | 主表内码 | int | - | ✓ | PK |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

### 776. `T_KDS_KPITYPE` — T_KDS_KPITYPE(KPI指标类型)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCreatorId | 创建人 | int | - | ✓ |  |
| 4 | FCreateDate | 创建日期 | datetime | - |  |  |
| 5 | FModifierId | 修改人 | int | - | ✓ |  |
| 6 | FModifyDate | 修改日期 | datetime | - |  |  |
| 7 | FDocumentStatus | 单据状态 | char(1) | 1 | ✓ |  |
| 8 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 9 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 10 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 11 | FIsSysPreset | 系统预置 | char(1) | 1 |  |  |

### 777. `T_KDS_KPITYPE_L` — T_KDS_KPITYPE_L(KPI指标类型多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FLOCALEID | 本地语言内码 | int | - | ✓ |  |
| 3 | FID | 主表内码 | int | - | ✓ | PK |
| 4 | FName | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

### 778. `T_KDS_RPTLOCALE` — T_KDS_RPTLOCALE(报表客户端多语言主表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单元格多语言ID | int | - | ✓ | PK |
| 2 | FRPTTYPE | 报表模板类型 | int | - | ✓ |  |
| 3 | FISSAMPLE | 是否报表模板 | char(1) | 1 | ✓ |  |
| 4 | FISPRESET | 是否系统预置 | char(1) | 1 | ✓ |  |
| 5 | FRPTID | 报表ID | varchar(36) | 36 | ✓ |  |
| 6 | FSHEETID | 表页ID | varchar(36) | 36 | ✓ |  |
| 7 | FROW | 单元格行 | int | - | ✓ |  |
| 8 | FCOLUMN | 单元格列 | int | - | ✓ |  |

### 779. `T_KDS_RPTLOCALE_L` — T_KDS_RPTLOCALE_L(报表客户端多语言从表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 从表ID | int | - | ✓ |  |
| 2 | FID | 主表ID | int | - | ✓ | PK |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FTEXT | 单元格内容 | nvarchar(2000) | 2000 | ✓ |  |

### 780. `T_KDS_RoundBalSetting` — T_KDS_RoundBalSetting(舍位平衡设置)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FMasterID | 唯一识别字段 | int | - | ✓ |  |
| 3 | FAMOUNTUNITID | 金额单位 | int | - | ✓ |  |
| 4 | FDECIMALDIGITS | 小数位数 | nvarchar(2) | 2 | ✓ |  |
| 5 | FBALFORMULA | 平衡公式 | ntext | - |  |  |
| 6 | FROUNDBYSETEDITEM | 只对存在ITEM公式的单元格进行舍位平衡 | char(1) | 1 | ✓ |  |
| 7 | FROUNDBYUNLOCKED | 除ITEM公式外，只对未锁定的单元格进行舍位平衡 | char(1) | 1 |  |  |
| 8 | FReportId | 报表ID | varchar(36) | 36 | ✓ |  |
| 9 | FSHEETID | 表页ID | varchar(36) | 36 | ✓ |  |

### 781. `T_KDS_UserDataRuleMapping` — T_KDS_UserDataRuleMapping(用户数据权限)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 2 | FRULEID | FRULEID | int | - | ✓ |  |
| 3 | FUSERID | FUSERID | int | - | ✓ |  |

### 782. `T_MDL_FORMMENUTPL` — t_mdl_formmenutpl(菜单模版)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 模版编码 | varchar(36) | 36 | ✓ | PK |
| 2 | FELEMENTTYPE | 元素类型 | int | - | ✓ |  |
| 3 | FMENUID | 菜单组编码 | varchar(36) | 36 | ✓ |  |
| 4 | FISCUSTOM | 用户自定义 | int | - | ✓ |  |
| 5 | FXML | 模板baritem定义 | xml | - |  |  |

### 783. `T_MDL_FORMMENUTPL_L` — t_mdl_formmenutpl_l(菜单模版多语言)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 模版编码 | varchar(36) | 36 | ✓ | PK |
| 2 | FLocaleID | 语言 | int | - | ✓ |  |
| 3 | FXML | fxml多语言 | xml | - |  |  |

### 784. `T_MDL_RPTKEYWORDS` — T_MDL_RPTKEYWORDS(报表关键字列表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FKEYWORD | 关键字Key | varchar(50) | 50 |  |  |
| 3 | FVALUETYPE | 关键字类型 | smallint | - | ✓ |  |
| 4 | FDATASOURCE | 数据来源 | varchar(50) | 50 |  |  |
| 5 | FFILTERBDFIELDNAME | 检索字段名 | varchar(50) | 50 |  |  |
| 6 | FISALLOWINPUT | 允许输入 | char(1) | 1 |  |  |
| 7 | FISMUSTINPUT | 必录 | char(1) | 1 |  |  |
| 8 | FDEFAULTVALUE | 缺省值 | nvarchar(50) | 50 |  |  |

### 785. `T_MDL_RPTKEYWORDS_L` — T_MDL_RPTKEYWORDS_L(报表关键字列表多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | varchar(36) | 36 | ✓ |  |
| 2 | FLOCALEID | 语言 | int | - |  |  |
| 3 | FNAME | 名称 | nvarchar(80) | 80 |  |  |
| 4 | FID | 关键字主键 | varchar(36) | 36 |  | PK |

### 786. `T_MDL_WEBTESTCONFIG` — T_MDL_WEBTESTCONFIG(单据测试控制)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FObjectID | 业务对象ID | varchar(36) | 36 |  |  |

### 787. `T_META_BOSREGINFO` — t_meta_bosreginfo（开发商信息）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FSupplierName | 开发商名称 | varchar(255) | 255 |  |  |
| 3 | FPassword | 开发商密码 | image | - |  |  |

### 788. `T_META_FORMBILLLIST` — t_meta_formbilllist(单据列表描述)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FLAYOUTID | 布局 | varchar(36) | 36 | ✓ |  |

### 789. `T_META_FORMBILLLISTDETAIL` — t_meta_formbilllistdetail(单据列表描述明细)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 编号 | varchar(36) | 36 | ✓ | PK |
| 2 | FLISTID | 列表id | varchar(36) | 36 | ✓ |  |
| 3 | FENTITYKEY | 单据体 | varchar(30) | 30 | ✓ |  |
| 4 | FTYPE | 类型 | int | - | ✓ |  |
| 5 | FVALUE | 值 | nvarchar(2000) | 2000 |  |  |

### 790. `T_META_FORMENUMHIS` — t_meta_formenumhis(枚举类型回收站)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 枚举类型编码 | varchar(36) | 36 | ✓ | PK |
| 2 | FCATEGORY | 枚举分类 | int | - | ✓ |  |
| 3 | FISSYSPRESET | 系统预设 | char(1) | 1 | ✓ |  |
| 4 | FDELETEUSER | 删除人 | int | - | ✓ |  |
| 5 | FDELETETIME | 删除时间 | datetime | - |  |  |

### 791. `T_META_FORMENUMHIS_L` — t_meta_formenumhis_l(枚举类型多语言回收站)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 枚举类型编码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |

### 792. `T_META_FORMENUMITEMFORLOG_l` — T_META_FORMENUMITEMFORLOG_l(日志库枚举项)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FENUMID | 枚举项编码 | varchar(36) | 36 | ✓ |  |
| 3 | FVALUE | 存储值 | varchar(36) | 36 | ✓ |  |
| 4 | FLOCALEID | 语言 | int | - |  |  |
| 5 | FCAPTION | 标签 | nvarchar(200) | 200 |  |  |

### 793. `T_META_FORMENUMITEMHIS` — t_meta_formenumitemhis(枚举项回收站)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 枚举类型编码 | varchar(36) | 36 | ✓ | PK |
| 2 | FENUMID | 枚举项编码 | varchar(36) | 36 | ✓ |  |
| 3 | FVALUE | 存储值 | varchar(36) | 36 | ✓ |  |
| 4 | FSEQ | 排序 | int | - | ✓ |  |
| 5 | FINVALID | 是否禁用 | CHAR(1) | 1 | ✓ |  |

### 794. `T_META_FORMENUMITEMHIS_L` — t_meta_formenumitemhis_l(枚举项多语言回收站)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FENUMID | 枚举项编码 | varchar(36) | 36 | ✓ |  |
| 3 | FLOCALEID | 语言 | int | - |  |  |
| 4 | FCAPTION | 标签 | nvarchar(200) | 200 |  |  |

### 795. `T_META_FormMetaServicePlugIn` — T_META_FormMetaServicePlugIn(元数据插件表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FObjectID | 表单对象ID | varchar(40) | 40 | ✓ |  |
| 3 | FClassName | 程序集名 | varchar(300) | 300 | ✓ |  |
| 4 | FSEQ | 序号 | int | - |  |  |

### 796. `T_META_NEEDTYPEBILLNAMEEX` — T_META_NEEDTYPEBILLNAMEEX(扩展名称)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FBILLFORMID | 单据内码 | varchar(36) | 36 | ✓ |  |

### 797. `T_META_NEEDTYPEBILLNAMEEX_L` — T_META_NEEDTYPEBILLNAMEEX_L(扩展名称多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FENTRYID | 分录内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAMEEX | 扩展名称 | nvarchar(255) | 255 |  |  |

### 798. `T_META_OBJECTTYPECACHE` — t_meta_objecttypecache(业务对象缓存)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 业务对象编码 | varchar(36) | 36 | ✓ | PK |
| 2 | FVERSION | 版本 | varchar(100) | 100 |  |  |
| 3 | FVALUE | 缓存 | image | - |  |  |

### 799. `T_META_OBJECTTYPEFORLOG_L` — T_META_OBJECTTYPEFORLOG_L(业务对象多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 业务对象编码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 |  |  |

### 800. `T_META_OBJECTTYPENAMEEX` — T_META_OBJECTTYPENAMEEX(扩展名称)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FID | 业务对象编码 | varchar(36) | 36 | ✓ | PK |

### 801. `T_META_OBJECTTYPENAMEEX_L` — T_META_OBJECTTYPENAMEEX_L(扩展名称多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FENTRYID | 分录内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAMEEX | 扩展名称 | nvarchar(255) | 255 |  |  |

### 802. `T_META_OBJECTTYPEREF` — T_META_OBJECTTYPEREF（业务对象引用关系表）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FOBJECTTYPEID | 业务对象内码 | varchar(36) | 36 | ✓ |  |
| 2 | FREFOBJECTTYPEID | 被引用的业务对象内码 | varchar(36) | 36 | ✓ |  |
| 3 | FTABLENAME | 所在的物理表 | varchar(30) | 30 | ✓ |  |
| 4 | FFIELDNAME | 所在的数据列 | varchar(30) | 30 | ✓ |  |

### 803. `T_META_OPERATESERVICEPLUGIN` — T_META_OPERATESERVICEPLUGIN(操作服务插件)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FFORMID | 业务对象唯一标识 | varchar(50) | 50 | ✓ |  |
| 3 | FOPERATENUMBER | 操作代码 | varchar(20) | 20 | ✓ |  |
| 4 | FPLUGINCLASS | 插件类名 | varchar(200) | 200 | ✓ |  |
| 5 | FERRORMESSAGE | 错误日志 | nvarchar(200) | 200 |  |  |

### 804. `T_META_OPERATEVALIDATOR` — T_META_OPERATEVALIDATOR(操作动态校验器)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 3 | FVALIDATORCLASS | FVALIDATORCLASS | varchar(200) | 200 | ✓ |  |
| 4 | FERRORMESSAGEV | FERRORMESSAGEV | nvarchar(200) | 200 |  |  |

### 805. `T_META_ROLECONSOLETAILREF` — T_META_ROLECONSOLETAILREF(角色明细功能关系表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FROLEID | 角色 | int | - | ✓ |  |
| 2 | FDETAILFUNCID | 功能明细菜单 | varchar(36) | 36 | ✓ |  |
| 3 | FSEQ | 序号 | int | - | ✓ |  |

### 806. `T_META_SINGLEORGVISIBLE` — T_META_SINGLEORGVISIBLE（记录单据组织下，字段不可见场景）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFormId | 单据标识 | varchar(36) | 36 | ✓ |  |
| 2 | FFieldKey | 字段 | varchar(30) | 30 | ✓ |  |
| 3 | FNotVisible | 不可见 | int | - | ✓ |  |

### 807. `T_META_SUBSYSTEMFORLOG_L` — T_META_SUBSYSTEMFORLOG_L(日志库子系统多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 子系统编码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(100) | 100 |  |  |

### 808. `T_MOB_BILLDEFAULTVALUE` — T_MOB_BILLDEFAULTVALUE(移动单据默认值)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FOBJECTTYPEID | 业务对象类型 | varchar(36) | 36 | ✓ |  |
| 4 | FDEFAULTVALUE | 默认值JSON | ntext | - | ✓ |  |

### 809. `T_MOB_COMMODITY` — T_MOB_COMMODITY(商品基础资料)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(50) | 50 |  |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | nvarchar(50) | 50 |  |  |
| 4 | FFORBIDSTATUS | 禁用状态 | nvarchar(50) | 50 |  |  |
| 5 | FPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 6 | FCURRENCY | 币别 | int | - |  |  |
| 7 | FPREFERENTIALTYPE | 优惠类型 | nvarchar(50) | 50 |  |  |
| 8 | FCOMMENTNUM | 评论数 | int | - |  |  |
| 9 | FPICTURENAME | 图片名称 | nvarchar(50) | 50 |  |  |

### 810. `T_MOB_COMMODITY_L` — T_MOB_COMMODITY_L(商品基础资料多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - |  | PK |
| 3 | FLOCALEID | 语言标识 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(225) | 225 |  |  |

### 811. `T_MOB_CUSTF8LIST` — T_MOB_CUSTF8LIST(移动平台基础资料自定义)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FOBJECTTYPEID | 基础资料 | varchar(36) | 36 |  |  |
| 3 | FMOBILEOBJECTTYPEID | 自定义F8列表 | varchar(36) | 36 |  |  |
| 4 | FMODIFIERID | 修改人 | int | - |  |  |
| 5 | FMODIFYDATE | 修改时间 | datetime | - |  |  |

### 812. `T_MOB_DDUserMap` — T_MOB_DDUserMap(钉钉用户映射)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FCorpID | 企业Id | nvarchar(100) | 100 | ✓ |  |
| 3 | FOPENID | 钉钉用户Id | nvarchar(100) | 100 | ✓ |  |
| 4 | FUSERID | 金蝶云用户 | int | - |  |  |
| 5 | FCREATEDATE | 创建时间 | datetime | - |  |  |

### 813. `T_MOB_KDWEIBOMENU` — T_MOB_KDWEIBOMENU(云之家菜单)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FMENULEVEL | 菜单级次 | varchar(2) | 2 | ✓ |  |
| 3 | FPARENTMENU | 父菜单 | bigint | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(20) | 20 | ✓ |  |
| 5 | FOBJECTID | 业务对象 | varchar(36) | 36 | ✓ |  |
| 6 | FTYPE | 发布类型 | varchar(20) | 20 | ✓ |  |
| 7 | FCUSTOMPARAMS | 自定义参数 | nvarchar(100) | 100 | ✓ |  |
| 8 | FURL | 链接URL | nvarchar(200) | 200 | ✓ |  |
| 9 | FMENUTYPE | 菜单类型 | varchar(20) | 20 | ✓ |  |
| 10 | FOFFICIALACCOUNT | 公众号 | nvarchar(50) | 50 | ✓ |  |
| 11 | FAPPID | 轻应用ID | int | - | ✓ |  |
| 12 | FSEQ | 序号 | int | - | ✓ |  |
| 13 | FSTATUS | 发布状态 | char(1) | 1 | ✓ |  |

### 814. `T_MOB_OPENUSERMAP` — T_MOB_OPENUSERMAP(第三方用户映射)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FCorpID | 企业Id | nvarchar(100) | 100 | ✓ |  |
| 3 | FOPENID | 用户Id | nvarchar(100) | 100 | ✓ |  |
| 4 | FUSERID | 金蝶云用户 | int | - |  |  |
| 5 | FCREATEDATE | 创建时间 | datetime | - |  |  |

### 815. `T_MOB_PUBSSB` — T_MOB_PUBSSB(云之家公共号推送接收人)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码分录 | int | - |  | PK |
| 2 | FENTRYID | 内码 | int | - | ✓ | PK |
| 3 | FUSERID | 用户ID | int | - |  |  |

### 816. `T_MOB_PrintFormat` — T_MOB_PrintFormat(移动打印格式模板)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FMASTERID | 分配内码 | int | - |  |  |
| 3 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 4 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 5 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFIERID | 修改人 | int | - |  |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 11 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 12 | FAPPROVERID | 审核人 | int | - |  |  |
| 13 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 14 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 15 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 16 | FTEXTALIGNMENT | 对齐方式 | char(1) | 1 |  |  |
| 17 | FANTIWHITE | 反白 | char(1) | 1 |  |  |
| 18 | FDOUBLEWIDTH | 倍宽 | char(1) | 1 |  |  |
| 19 | FDOUBLEHEIGHT | 倍高 | char(1) | 1 |  |  |
| 20 | FUNDERLINE | 下划线 | char(1) | 1 |  |  |
| 21 | FMINFONT | 小字体 | char(1) | 1 |  |  |
| 22 | FSPLITLINE | 自动折行 | char(1) | 1 |  |  |

### 817. `T_MOB_PrintFormatColEntry` — T_MOB_PrintFormatColEntry(移动打印格式模板-Col分录)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FCOLSEQ | 列序号 | int | - |  |  |
| 4 | FCOLMAXCOUNT | 最大字数 | int | - |  |  |
| 5 | FCOLTEXTALIGNMENT | 对齐方式 | char(1) | 1 |  |  |
| 6 | FCOLSPLITLINE | 自动折行 | char(1) | 1 |  |  |

### 818. `T_MOB_PrintFormatHFEntry` — T_MOB_PrintFormatHFEntry(移动打印格式模板-HF分录)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FHFSEQ | 序号 | int | - |  |  |
| 4 | FHFTYPE | 类型 | char(1) | 1 |  |  |
| 5 | FHFVALUE | 文本值 | nvarchar(512) | 512 |  |  |
| 6 | FHFTEXTALIGNMENT | 对齐方式 | char(1) | 1 |  |  |
| 7 | FHFANTIWHITE | 反白 | char(1) | 1 |  |  |
| 8 | FHFDOUBLEWIDTH | 倍宽 | char(1) | 1 |  |  |
| 9 | FHFDOUBLEHEIGHT | 倍高 | char(1) | 1 |  |  |
| 10 | FHFUNDERLINE | 下划线 | char(1) | 1 |  |  |
| 11 | FHFMINFONT | 小字体 | char(1) | 1 |  |  |
| 12 | FHFSPLITLINE | 自动折行 | char(1) | 1 |  |  |

### 819. `T_MOB_PrintFormat_L` — T_MOB_PrintFormat_L(移动打印格式模板多语言表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 主表内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255） | 255 |  |  |

### 820. `T_MOB_ShoppingCartData` — T_MOB_ShoppingCartData(商品购物车数据)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FMATERIALID | 商品 | int | - |  |  |
| 3 | FCOUNT | 数量 | int | - |  |  |
| 4 | FCREATORID | 创建人 | int | - |  |  |
| 5 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 6 | FMODIFIERID | 修改人 | int | - |  |  |
| 7 | FMODIFYDATE | 修改时间 | datetime | - |  |  |

### 821. `T_ORG_ACCTSYSDETAIL_L` — t_org_acctsysdetail_l(会计核算体系下级组织多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FDETAILID | 会计核算体系内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FSUBDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 822. `T_ORG_ACCTSYSENTRY_L` — t_org_acctsysentry_l(会计核算体系会计主体多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FENTRYID | 会计核算体系内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FACCTDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 5 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |

### 823. `T_ORG_ALLOCATERESULT` — T_ORG_ALLOCATERESULT（分配日志结果）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FMESSAGETITLE | 消息名称 | nvarchar(255) | 255 |  |  |
| 3 | FMESSAGE | 消息 | nvarchar(1000) | 1000 |  |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FCREATEDATETIME | 创建时间 | datetime | - |  |  |
| 6 | FLOGTYPE | 日志类型 | char(1) | 1 |  |  |
| 7 | FISSUCESS | 成功标志 | char(1) | 1 |  |  |

### 824. `T_ORG_AUTOALLOCATEPLAN` — T_ORG_AUTOALLOCATEPLAN (自动分配计划)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 |  |  |
| 3 | FSTATUS | 状态 | char(1) | 1 |  |  |
| 4 | FALLOCATECYCLE | 分配周期 | int | - |  |  |

### 825. `T_ORG_AUTOALLOCATEPLAN_L` — T_ORG_AUTOALLOCATEPLAN_L (自动分配计划多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 自动分配计划id | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言ID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |

### 826. `T_ORG_AUTOALLOCINFO` — T_ORG_AUTOALLOCINFO (自动分配)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 自动分配方案ID | int | - | ✓ | PK |
| 2 | FAUTOALLOCATEID | 内码 | int | - | ✓ |  |
| 3 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 4 | FALLOCATEORGID | 分配组织 | int | - | ✓ |  |
| 5 | FAUTOFILTERNAME | 过滤条件名称 | nvarchar(50) | 50 | ✓ |  |
| 6 | FAUTOFILTERID | 过滤条件ID | nvarchar(50) | 50 | ✓ |  |
| 7 | FAUTOSUBMIT | 自动提交审核 | CHAR(1) | 1 | ✓ |  |

### 827. `T_ORG_AUTOALLOCLOGDETAIL` — T_ORG_AUTOALLOCLOGDETAIL (自动分配执行详情)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - |  | PK |
| 2 | FAUTOALLOCLOGDETAILID | 详情主键 | int | - | ✓ |  |
| 3 | FDETAILOBJECTTYPEID | 基础资料编码 | nvarchar(501) | 501 |  |  |
| 4 | FDETAILSTATUS | 状态 | char(1) | 1 |  |  |
| 5 | FCREATEORGID | 创建组织 | int | - |  |  |
| 6 | FALLOCATEORGID | 分配组织 | int | - |  |  |

### 828. `T_ORG_AUTOALLOCLOGDETAIL_BK` — T_ORG_AUTOALLOCLOGDETAIL_BK (自动分配执行详情备份)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FAUTOALLOCLOGDETAILID | 详情主键 | int | - | ✓ |  |
| 3 | FDETAILOBJECTTYPEID | 基础资料编码 | nvarchar(501) | 501 |  |  |
| 4 | FDETAILSTATUS | 状态 | char(1) | 1 |  |  |
| 5 | FCREATEORGID | 创建组织 | int | - |  |  |
| 6 | FALLOCATEORGID | 分配组织 | int | - |  |  |

### 829. `T_ORG_AUTOALLOCLOGDETAIL_BK_L` — T_ORG_AUTOALLOCLOGDETAIL_BK_L(自动分配执行详情备份多语言)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FAUTOALLOCLOGDETAILID | 详情ID | int | - | ✓ |  |
| 3 | FLOCALEID | 语言ID | int | - | ✓ |  |
| 4 | FDETAILOBJECTTYPENAME | 基础资料名称 | nvarchar(250) | 250 |  |  |
| 5 | FDETAILTITLE | 概要 | nvarchar(500) | 500 |  |  |
| 6 | FDETAILREMARK | 详情 | nvarchar(2000) | 2000 |  |  |

### 830. `T_ORG_AUTOALLOCLOGDETAIL_L` — T_ORG_AUTOALLOCLOGDETAIL_L(执行情况详情多语言)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FAUTOALLOCLOGDETAILID | 详情ID | int | - | ✓ |  |
| 3 | FLOCALEID | 语言ID | int | - | ✓ |  |
| 4 | FDETAILOBJECTTYPENAME | 基础资料名称 | nvarchar(510) | 510 |  |  |
| 5 | FDETAILTITLE | 概要 | nvarchar(500) | 500 |  |  |
| 6 | FDETAILREMARK | 详情 | nvarchar(2000) | 2000 |  |  |

### 831. `T_ORG_AUTOALLOCLOGINFO` — T_ORG_AUTOALLOCLOGINFO(自动分配执行情况)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FOBJECTTYPEID | 基础资料ID | nvarchar(36) | 36 |  |  |
| 3 | FSCHEMENUMBER | 方案编码 | nvarchar(30) | 30 |  |  |
| 4 | FPLANNUMBER | 所属计划编码 | nvarchar(30) | 30 |  |  |
| 5 | FSTARTTIME | 开始时间 | datetime | - |  |  |
| 6 | FUSEDTIME | 耗时 | datetime | - |  |  |
| 7 | FRUNWAY | 执行方式 | char(1) | 1 |  |  |
| 8 | FRUNSTATUS | 执行状态 | char(1) | 1 |  |  |
| 9 | FALLOCATEID | 分配人 | int | - |  |  |

### 832. `T_ORG_AUTOALLOCLOGINFO_BK` — T_ORG_AUTOALLOCLOGINFO_BK (自动执行分配情况备份)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FOBJECTTYPEID | 基础资料ID | nvarchar(36) | 36 |  |  |
| 3 | FSCHEMENUMBER | 方案编码 | nvarchar(30) | 30 |  |  |
| 4 | FPLANNUMBER | 所属计划编码 | nvarchar(30) | 30 |  |  |
| 5 | FSTARTTIME | 开始时间 | datetime | - |  |  |
| 6 | FUSEDTIME | 耗时 | datetime | - |  |  |
| 7 | FRUNWAY | 执行方式 | char(1) | 1 |  |  |
| 8 | FRUNSTATUS | 执行状态 | char(1) | 1 |  |  |
| 9 | FALLOCATEID | 分配人 | int | - |  |  |

### 833. `T_ORG_AUTOALLOCLOGINFO_BK_L` — T_ORG_AUTOALLOCLOGINFO_BK_L（自动分配执行情况备份多语言）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 自动分配执行情况ID | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言ID | int | - | ✓ |  |
| 4 | FSCHEMENAME | 方案名称 | nvarchar(100) | 100 |  |  |
| 5 | FPLANNAME | 所属计划名称 | nvarchar(100) | 100 |  |  |
| 6 | FREMARK | 备注 | nvarchar(2000) | 2000 |  |  |

### 834. `T_ORG_AUTOALLOCLOGINFO_L` — T_ORG_AUTOALLOCLOGINFO_L(自动分配执行情况多语言)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 自动分配执行情况ID | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言ID | int | - | ✓ |  |
| 4 | FSCHEMENAME | 方案名称 | nvarchar(100) | 100 |  |  |
| 5 | FPLANNAME | 所属计划名称 | nvarchar(100) | 100 |  |  |
| 6 | FREMARK | 备注 | nvarchar(2000) | 2000 |  |  |

### 835. `T_ORG_AUTOALLOCSCHEME` — T_ORG_AUTOALLOCSCHEME(自动分配方案)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 方案ID | int | - | ✓ | PK |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCREATERID | 创建人 | int | - | ✓ |  |
| 4 | FCREATEDATE | 创建时间 | datetime | - | ✓ |  |
| 5 | FOBJECTTYPEID | 基础资料ID | nvarchar(36) | 36 | ✓ |  |
| 6 | FSCHEMESTATUS | 方案禁用状态 | char(1) | 1 | ✓ |  |
| 7 | FRUNSTATUS | 方案运行状态 | char(1) | 1 | ✓ |  |
| 8 | FISINCLUDEPLANE | 是否包含在计划中 | char(1) | 1 |  |  |

### 836. `T_ORG_AUTOALLOCSCHEME_L` — T_ORG_AUTOALLOCSCHEME_L(自动分配方案多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 自动方案 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言ID | int | - | ✓ |  |
| 4 | FLNAME | 名称 | nvarchar(100) | 100 | ✓ |  |

### 837. `T_ORG_BASEALLOCATESEQ` — T_ORG_BASEALLOCATESEQ (自动分配计划顺序)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 自动分配计划ID | int | - | ✓ | PK |
| 2 | FBASEALLOCATESEQID | 分录主键 | int | - | ✓ |  |
| 3 | FSEQ | 顺序 | int | - |  |  |
| 4 | FCHECKED | 已选择 | char(1) | 1 |  |  |
| 5 | FSEQBASEID | 基础资料ID | varchar(36) | 36 |  |  |

### 838. `T_ORG_BDCTRLPROPCONSTRAIN` — T_ORG_BDCTRLPROPCONSTRAIN(基础资料控制策略之约束表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBASEDATATYPEID | 基础资料 | varchar(36) | 36 | ✓ |  |
| 2 | FPROPERTYKEY | 字段 | varchar(30) | 30 | ✓ |  |
| 3 | FCONTROLTYPEID | 控制策略 | int | - |  |  |
| 4 | FDEFAULTVALUE | 默认值 | nvarchar(255) | 255 |  |  |
| 5 | FLOCKED | 锁定 | int | - |  |  |
| 6 | FIsCanModify | 是否系统能修改 | char(1) | 1 | ✓ |  |
| 7 | FISCANMODIFYBYUSER | 是否用户能修改 | char(1) | 1 |  |  |

### 839. `T_ORG_BDORGCHANGE` — T_ORG_BDORGCHANGE(基础资料组织变更)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCHANGINGPLAN | 组织变更方案 | varchar(36) | 36 |  |  |
| 4 | FBCHANGECORGID | 变更前创建组织 | int | - | ✓ |  |
| 5 | FBASE | 基础资料 | varchar(36) | 36 | ✓ |  |
| 6 | FEXECUTORID | 变更人 | int | - | ✓ |  |
| 7 | FEXECUTORDATE | 变更日期 | datetime | - |  |  |

### 840. `T_ORG_BDORGCHANGE_L` — T_ORG_BDORGCHANGE_L(基础资料组织变更多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 基础资料组织变更内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FREASON | 变更理由 | nvarchar(255) | 255 |  |  |

### 841. `T_ORG_BILLCHANGEENTITY` — T_ORG_BILLCHANGEENTITY(业务单据组织变更之变更数据)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 明细内码 | int | - | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FINDEX | 序号 | int | - | ✓ |  |
| 4 | FAFTERCHANGEORGID | 变更后组织 | int | - | ✓ |  |
| 5 | FBILLNUMBER | 业务单据编号 | varchar(255) | 255 | ✓ |  |
| 6 | FBILLID | 业务单据内码 | varchar(36) | 36 | ✓ |  |
| 7 | FEXCUTESTAUS | 执行结果 | char(1) | 1 |  |  |
| 8 | FEXCUTEINFO | 执行信息 | nvarchar(255) | 255 |  |  |
| 9 | FBILLTYPE | 单据类型 | varchar(36) | 36 |  |  |

### 842. `T_ORG_BILLCHANGESUBENTITY` — T_ORG_BILLCHANGESUBENTITY(基础资料组织变更之变更数据子表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 变更数据ID | int | - | ✓ |  |
| 2 | FDetailID | 子单据体ID | int | - | ✓ |  |
| 3 | FBILLENTRYID | 业务实体ID | varchar(36) | 36 |  |  |

### 843. `T_ORG_BILLCTRLFIELDENTITY` — T_ORG_BILLCTRLFIELDENTITY(业务单据组织变更之受控字段)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 明细内码 | int | - | ✓ | PK |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FINDEX | 序号 | int | - | ✓ |  |
| 4 | FFIELDNAME | 字段名 | nvarchar(100) | 100 | ✓ |  |
| 5 | FFIELDKEY | 字段标识 | nvarchar(80) | 80 | ✓ |  |
| 6 | FCONTROLTYPEID | 控制方式 | char(1) | 1 | ✓ |  |
| 7 | FDEFAULTVALUE | 默认值 | nvarchar(100) | 100 | ✓ |  |

### 844. `T_ORG_BILLCTRLFIELDREF` — T_ORG_BILLCTRLFIELDREF(业务单据组织变更之受控字段关系表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FREFID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FOBJECTTYPEID | 业务对象内码 | varchar(36) | 36 | ✓ |  |
| 3 | FORGFIELD | 组织字段 | varchar(100) | 100 | ✓ |  |
| 4 | FREFFIELD | 组织关联字段 | varchar(100) | 100 |  |  |

### 845. `T_ORG_BILLORGCHANGE` — T_ORG_BILLORGCHANGE(业务单据组织变更)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCHANGINGPLAN | 组织变更方案 | varchar(36) | 36 |  |  |
| 4 | FBCHANGECORGID | 变更前创建组织 | int | - | ✓ |  |
| 5 | FBILL | 业务单据 | varchar(36) | 36 | ✓ |  |
| 6 | FORGFIELDNAME | 组织 | nvarchar(100) | 100 | ✓ |  |
| 7 | FORGFIELDKEY | 组织标识 | nvarchar(80) | 80 | ✓ |  |
| 8 | FEXECUTORID | 变更人 | int | - | ✓ |  |
| 9 | FEXECUTORDATE | 变更日期 | datetime | - |  |  |

### 846. `T_ORG_BILLORGCHANGE_L` — T_ORG_BILLORGCHANGE_L(业务单据组织变更多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 基础资料组织变更内码 | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FREASON | 变更理由 | nvarchar(255) | 255 |  |  |

### 847. `T_ORG_BIZRELATION_L` — T_ORG_BIZRELATION_L(组织业务关系多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FBIZRELATIONID | 组织业务关系内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 848. `T_ORG_CHANGEBDENTITY` — T_ORG_CHANGEBDENTITY(基础资料组织变更之变更数据)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 明细内码 | int | - | ✓ |  |
| 2 | FID | 基础资料变更内码 | int | - | ✓ | PK |
| 3 | FINDEX | 序号 | int | - | ✓ |  |
| 4 | FAFTERCHANGEORGID | 变更后创建组织 | int | - | ✓ |  |
| 5 | FBASEID | 基础资料内码 | varchar(36) | 36 | ✓ |  |
| 6 | FBASENUMBER | 基础资料编号 | varchar(255) | 255 | ✓ |  |
| 7 | FEXCUTESTAUS | 执行结果 | char(1) | 1 |  |  |
| 8 | FEXCUTEINFO | 执行信息 | nvarchar(255) | 255 |  |  |

### 849. `T_ORG_CHANGEBDENTITY_L` — T_ORG_CHANGEBDENTITY_L(基础资料组织变更之变更数据多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FEntryID | 基础资料组织变更之变更数据内码 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FBASENAME | 基础资料名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FExcuteInfo | 执行信息 | nvarchar(255) | 255 |  |  |

### 850. `T_ORG_CHANGECHKRULE` — T_ORG_CHANGECHKRULE(变更检查规则)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FBILLNO | 编号 | NVARCHAR(30) | 30 | ✓ |  |
| 3 | FCHANGETYPE | 变更类型 | char(2) | 2 | ✓ |  |

### 851. `T_ORG_CHANGERULE` — T_ORG_CHANGERULE(检查条件)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FITEMID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FOBJECTTYPEID | 业务对象 | varchar(36) | 36 | ✓ |  |
| 4 | FXML | 条件 | xml | - |  |  |
| 5 | FFORBIDSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 6 | FOBJECTTABLE | 业务对象的表 | varchar(30) | 30 |  |  |
| 7 | FOBJECTNUMBER | 业务对象的编号 | varchar(100) | 100 |  |  |
| 8 | FMEMO | 描述 | varchar(255) | 255 |  |  |
| 9 | FISSYSPRESET | 预设 | char(1) | 1 | ✓ |  |

### 852. `T_ORG_CHANGERULEENTRY` — T_ORG_CHANGERULEENTRY(变更检查规则之检查规则)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 明细分录内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FID | 变更检查规则内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FINDEX | 序号字段 | smallint | - | ✓ |  |
| 4 | FOBJECTTYPEID | 业务对象 | varchar(36) | 36 | ✓ |  |
| 5 | FORGNAME | 组织字段名称 | nvarchar(80) | 80 | ✓ |  |
| 6 | FCHECKRULEID | 检查条件 | varchar(36) | 36 |  |  |
| 7 | FISSYSPRESET | 预设 | char(1) | 1 | ✓ |  |
| 8 | FCONTROLSTRENGTH | 控制强度 | char(1) | 1 | ✓ |  |
| 9 | FISLOCKCS | 锁定控制强度 | char(1) | 1 |  |  |
| 10 | FTOPCLASSID | 业务领域 | varchar(36) | 36 |  |  |
| 11 | FSUBSYSID | 子系统 | varchar(36) | 36 |  |  |
| 12 | FORGKEY | 组织字段Key | varchar(80) | 80 |  |  |

### 853. `T_ORG_CHANGERULEENTRY_L` — T_ORG_CHANGERULEENTRY_L(变更检查规则之检查规则多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | varchar(36) | 36 | ✓ |  |
| 2 | FENTRYID | 检查条件内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FORGNAME | 组织名称 | nvarchar(80) | 80 | ✓ |  |

### 854. `T_ORG_CHANGERULE_L` — T_ORG_CHANGERULE_L(检查条件多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | varchar(36) | 36 | ✓ |  |
| 2 | FITEMID | 检查条件内码 | varchar(36) | 36 | ✓ |  |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FMEMO | 说明 | nvarchar(255) | 255 |  |  |

### 855. `T_ORG_CHANGESELFRULEENTRY` — T_ORG_CHANGESELFRULEENTRY(变更检查规则之自定义规则)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 明细分录内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FID | 变更检查规则内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FINDEX | 序号字段 | smallint | - | ✓ |  |
| 4 | FPLUGIN | 插件处理程序 | NVARCHAR(255) | 255 |  |  |
| 5 | FCHECKCONDITION | 检查条件 | NVARCHAR(255) | 255 |  |  |
| 6 | FSELFTOPCLASSID | 业务领域 | varchar(36) | 36 | ✓ |  |
| 7 | FSCONTROLSTRENGTH | 控制强度 | char(1) | 1 | ✓ |  |
| 8 | FSISLOCKCS | 锁定控制强度 | char(1) | 1 |  |  |

### 856. `T_ORG_CHANGESELFRULEENTRY_L` — T_ORG_CHANGESELFRULEENTRY_L(变更检查规则之自定义规则多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | varchar(36) | 36 | ✓ |  |
| 2 | FENTRYID | 检查条件内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FCHECKCONDITION | 检查条件 | nvarchar(255) | 255 | ✓ |  |

### 857. `T_ORG_CHANGESOLUTION` — T_ORG_CHANGESOLUTION(组织变更方案)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FNUMBER | 编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCHANGETYPE | 变更形式 | char(1) | 1 | ✓ |  |
| 4 | FSTATUS | 执行状态 | char(1) | 1 |  |  |
| 5 | FMODIFYORGID | 变更组织 | int | - |  |  |
| 6 | FDELETEORGID | 撤销组织 | int | - |  |  |
| 7 | FSPLITORG | 拆分前组织 | int | - |  |  |
| 8 | FMERGERORGID | 合并后组织 | int | - |  |  |
| 9 | FISRESERVE | 拆分后保留该组织 | char(1) | 1 |  |  |
| 10 | FORGCHANGEDETAIL | 组织变更明细 | nvarchar(30) | 30 |  |  |

### 858. `T_ORG_CHANGESOLUTION_L` — T_ORG_CHANGESOLUTION_L(组织变更方案多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 检查条件内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |

### 859. `T_ORG_CHANGETYPEENTITY` — T_ORG_CHANGETYPEENTITY(组织变更方案之变更类型)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 明细分录内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FID | 组织变更方案内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FCHANGETYPELIST | 变更类型 | char(2) | 2 |  |  |

### 860. `T_ORG_MULTIAPPACCTPOLICY` — T_ORG_MULTIAPPACCTPOLICY(会计主体之适用会计政策)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 会计主体分录内码 | int | - | ✓ | PK |
| 2 | FPKID | 内码 | int | - | ✓ |  |
| 3 | FMulBase | 会计政策内码 | int | - |  |  |

### 861. `T_ORG_ORGANIZATIONSFORLOG_L` — T_ORG_ORGANIZATIONSFORLOG_L(日志库组织多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FORGID | 组织id | int | - | ✓ |  |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |

### 862. `T_ORG_ORGENTITY` — T_ORG_ORGENTITY(变更方案之组织列表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 明细分录内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FID | 组织变更方案内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FORGNUMBER | 组织 | int | - |  |  |
| 4 | FMERGERRESERVE | 合并后保留 | char(1) | 1 |  |  |

### 863. `T_ORG_PRECHANGERULEENTRY` — T_ORG_PRECHANGERULEENTRY(变更检查规则之前置检查规则)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 明细分录内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FID | 变更检查规则内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FINDEX | 序号字段 | smallint | - | ✓ |  |
| 4 | FPREID | 前置检查规则ID | varchar(36) | 36 | ✓ |  |
| 5 | FPRERULE | 前置检查规则 | nvarchar(30) | 30 |  |  |

### 864. `T_ORG_PRECHANGERULEENTRY_L` — T_ORG_PRECHANGERULEENTRY_L(变更检查规则之前置检查规则之多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | varchar(36) | 36 | ✓ |  |
| 2 | FENTRYID | 检查条件内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FPRERULE | 检查条件 | nvarchar(30) | 30 | ✓ |  |

### 865. `T_SEC_DATARULE` — T_SEC_DATARULE(数据规则)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fitemid | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | fforbidstatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 3 | fnumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | fobjecttypeid | 业务对象类型 | varchar(36) | 36 | ✓ |  |
| 5 | FXML | 规则元数据 | xml | - |  |  |
| 6 | FIsDefault | 是否默认 | char(1) | 1 | ✓ |  |

### 866. `T_SEC_DATARULEGROUP` — T_SEC_DATARULEGROUP(分组数据规则)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FITEMID | 数据规则ID | varchar(36) | 36 | ✓ |  |
| 3 | FGROUPFIELD | 分组字段 | varchar(50) | 50 |  |  |
| 4 | FGROUPCOMPARETYPE | 比较符 | char(1) | 1 |  |  |

### 867. `T_SEC_DATARULE_L` — T_SEC_DATARULE_L(数据范围多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FITEMID | 权限项内码 | varchar(36) | 36 | ✓ |  |
| 3 | FLOCALEID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 868. `T_SEC_DYNAMICPASSWORD` — T_SEC_DYNAMICPASSWORD(动态密码卡)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键内码 | int | - | ✓ | PK |
| 2 | FSERIALNUMBER | 卡号 | varchar(50) | 50 | ✓ |  |
| 3 | FSECRETKEY | 加密信息 | varchar(500) | 500 | ✓ |  |
| 4 | FBINDINGSTATUS | 绑定状态 | char(1) | 1 |  |  |
| 5 | FMODIFIEDDATE | 更新时间 | datetime | - |  |  |
| 6 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 7 | FUSERID | 用户 | int | - |  |  |

### 869. `T_SEC_FIELDPERMISSIONENTRY` — T_SEC_FIELDPERMISSIONENTRY(字段权限明细表体)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fitemid | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | fentryid | 分录内码 | varchar(36) | 36 | ✓ |  |
| 3 | ffieldkey | 字段唯一标识 | nvarchar(50) | 50 | ✓ |  |
| 4 | fview | 是否允许查看 | char(1) | 1 | ✓ |  |
| 5 | fedit | 是否允许编辑 | char(1) | 1 | ✓ |  |
| 6 | fentityid | 字段所属单据体id | varchar(36) | 36 |  |  |

### 870. `T_SEC_FIELDPERMISSION_L` — T_SEC_FIELDPERMISSION_L(字段权限信息多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FITEMID | 权限项内码 | varchar(36) | 36 | ✓ |  |
| 3 | FLOCALEID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 871. `T_SEC_FUNCPERBASEDATARULEENTRY` — T_SEC_FUNCPERBASEDATARULEENTRY(明细权限基础资料权限明细表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fitemid | 内码 | varchar(36) | 36 |  |  |
| 2 | fentryid | 分录内码 | varchar(36) | 36 | ✓ |  |
| 3 | FBaseDataObjectTypeID | 基础资料业务对象ID | varchar(36) | 36 |  |  |
| 4 | fstatus | 状态 | char(1) | 1 |  |  |
| 5 | fdataruleid | 数据范围 | varchar(36) | 36 |  |  |

### 872. `T_SEC_FUNCPERMISSIONDATA` — T_SEC_FUNCPERMISSIONDATA(功能权限数据)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FOBJECTTYPEID | 对象ID | varchar(36) | 36 |  |  |
| 3 | FPERMISSIONITEMID | 权限项内码 | varchar(36) | 36 |  |  |
| 4 | FDATARULEID | 数据规则内码 | varchar(36) | 36 |  |  |
| 5 | FORGID | 组织内码 | int | - |  |  |
| 6 | FUSERID | 用户内码 | int | - |  |  |

### 873. `T_SEC_FUNCPERMISSIONENTRY` — T_SEC_FUNCPERMISSIONENTRY(功能权限明细表体)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fitemid | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | fentryid | 分录内码 | varchar(36) | 36 | ✓ |  |
| 3 | fpermissionitemid | 权限项内码 | varchar(36) | 36 | ✓ |  |
| 4 | fpermissionstatus | 权限状态 | char(1) | 1 | ✓ |  |
| 5 | fdatarule | 数据范围 | varchar(36) | 36 |  |  |

### 874. `T_SEC_FUNCPERMISSION_L` — T_SEC_FUNCPERMISSION_L(功能权限多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FITEMID | 权限项内码 | varchar(36) | 36 | ✓ |  |
| 3 | FLOCALEID | 多语言内码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 875. `T_SEC_GROUP` — T_SEC_GROUP（分组）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMASTERID | 业务唯一键 | bigint | - | ✓ |  |
| 3 | FNAME | 名称 | varchar(100) | 100 |  |  |
| 4 | FNUMBER | 编码 | varchar(100) | 100 |  |  |

### 876. `T_SEC_LOGINAUTHCERTIFICATE` — T_SEC_LOGINAUTHCERTIFICATE(登陆验证正式)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK |
| 2 | FPUBLICKEY | 公钥 | ntext | - |  |  |
| 3 | FPRIVATEKEY | 私钥 | ntext | - |  |  |
| 4 | FAPPID | 应用Id | varchar(50) | 50 | ✓ |  |
| 5 | FENABLESTATUS | 启用状态 | char(1) | 1 | ✓ |  |
| 6 | FCREATETIME | 创建时间 | datetime | - | ✓ |  |

### 877. `T_SEC_LOGINOAUTHACCESSTOKEN` — T_SEC_LOGINOAUTHACCESSTOKEN(OAuth2.0接口信息)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 编号 | bigint | - | ✓ | PK |
| 2 | FUSERID | 用户编号 | bigint | - |  |  |
| 3 | FACCESSTOKEN | 令牌信息 | varchar(50) | 50 |  |  |
| 4 | FEXPIRESDATE | 令牌有效时间 | datetime | - |  |  |
| 5 | FREFRESHTOKEN | 刷新令牌 | varchar(50) | 50 |  |  |
| 6 | FLASTREFRESHDATE | 最后刷新时间 | datetime | - |  |  |
| 7 | FCREATEDATE | 创建时间 | datetime | - |  |  |

### 878. `T_SEC_OBJECTTYPEPERMISSION` — T_SEC_OBJECTTYPEPERMISSION(业务对象与权限对象对应表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fid | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | fobjecttypeid | 业务对象内码 | varchar(36) | 36 | ✓ |  |
| 3 | fpermissionobjectid | 权限对象内码 | varchar(36) | 36 | ✓ |  |
| 4 | fpermissioncontrol | 是否权限控制 | char(1) | 1 | ✓ |  |
| 5 | FFieldControl | 是否字段权限控制、授权时显示 | char(1) | 1 | ✓ |  |
| 6 | fdataruleformid | 数据规则窗体标识 | nvarchar(100) | 100 |  |  |
| 7 | FDATARULETABLENAME | 数据规则主表名 | varchar(30) | 30 |  |  |
| 8 | FVisible | 授权界面可见性 | int | - | ✓ |  |

### 879. `T_SEC_PERMISSIONBATCH` — T_SEC_PERMISSIONBATCH(批量授权主表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 |  |  |
| 3 | FFormTypeID | 单据类型 | varchar(36) | 36 |  |  |
| 4 | FALLOCATEMODE | 授权模式 | char(1) | 1 |  |  |
| 5 | FALLOCATETYPE | 授权类型 | char(1) | 1 |  |  |
| 6 | FCreatorId | 创建人 | int | - |  |  |
| 7 | FCreateDate | 创建日期 | datetime | - |  |  |
| 8 | FALLOCATESTATUS | 授权状态 | char(1) | 1 |  |  |

### 880. `T_SEC_PERMISSIONBATCHITEM` — T_SEC_PERMISSIONBATCHITEM(批量授权权限状态表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - |  | PK |
| 2 | FEntryID | 内码 | int | - | ✓ |  |
| 3 | FITEMID | 权限项 | varchar(36) | 36 |  |  |
| 4 | FITEMYES | 有权 | char(1) | 1 |  |  |
| 5 | FITEMNO | 无权 | char(1) | 1 |  |  |
| 6 | FITEMFORBID | 禁止 | char(1) | 1 |  |  |

### 881. `T_SEC_PERMISSIONBATCHITEMGRP` — T_SEC_PERMISSIONBATCHITEMGRP(批量授权权限项组状态表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - |  | PK |
| 2 | FEntryID | 内码 | int | - | ✓ |  |
| 3 | FGROUPID | 权限项组ID | int | - |  |  |
| 4 | FITEMYES | 有权 | char(1) | 1 |  |  |
| 5 | FITEMNO | 无权 | char(1) | 1 |  |  |
| 6 | FITEMFORBID | 禁止 | char(1) | 1 |  |  |

### 882. `T_SEC_PERMISSIONBATCHMAIN` — T_SEC_PERMISSIONBATCHMAIN批量授权对象表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FEntryID | 主键 | int | - | ✓ |  |
| 3 | FTOPCLASSID | 领域ID | varchar(36) | 36 |  |  |
| 4 | FSUBSYSTEMID | 子系统ID | varchar(36) | 36 |  |  |
| 5 | FOBJECTID | 业务对象ID | varchar(36) | 36 |  |  |
| 6 | FISCHECK | 是否选择 | char(1) | 1 |  |  |
| 7 | FYES | 有权 | char(1) | 1 |  |  |
| 8 | FNO | 无权 | char(1) | 1 |  |  |
| 9 | FFORBID | 禁止 | char(1) | 1 |  |  |

### 883. `T_SEC_PERMISSIONBATCHMAINGRP` — T_SEC_PERMISSIONBATCHMAINGRP(批量授权对象表_权限组)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FEntryID | 主键 | int | - | ✓ |  |
| 3 | FTOPCLASSID | 领域ID | varchar(36) | 36 |  |  |
| 4 | FSUBSYSTEMID | 子系统ID | varchar(36) | 36 |  |  |
| 5 | FOBJECTID | 业务对象ID | varchar(36) | 36 |  |  |
| 6 | FISCHECK | 是否选择 | char(1) | 1 |  |  |

### 884. `T_SEC_PERMISSIONBATCHMAINITEM` — T_SEC_PERMISSIONBATCHMAINITEM(批量授权对象表_权限项)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK |
| 2 | FEntryID | 主键 | int | - | ✓ |  |
| 3 | FTOPCLASSID | 领域ID | varchar(36) | 36 |  |  |
| 4 | FSUBSYSTEMID | 子系统ID | varchar(36) | 36 |  |  |
| 5 | FOBJECTID | 业务对象ID | varchar(36) | 36 |  |  |
| 6 | FISCHECK | 是否选择 | char(1) | 1 |  |  |

### 885. `T_SEC_PERMISSIONBATCHROLES` — T_SEC_PERMISSIONBATCHROLES(批量授权目标角色表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 分录ID | int | - |  | PK |
| 3 | FRoles | 角色内码 | int | - |  |  |

### 886. `T_SEC_PERMISSIONITEMENTRY` — T_SEC_PERMISSIONITEMENTRY(权限项明细表体)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fitemid | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | fentryid | 分录内码 | varchar(36) | 36 | ✓ |  |
| 3 | fpreperitemid | 前置权限项内码 | varchar(36) | 36 | ✓ |  |

### 887. `T_SEC_PERMISSIONITEMSYN` — T_SEC_PERMISSIONITEMSYN（权限项同步跟踪表）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBaseObjectTypeId | 基类业务对象唯一标识 | varchar(36) | 36 | ✓ |  |
| 2 | FPermissionObjectId | 子类权限对象唯一标识 | varchar(36) | 36 | ✓ |  |
| 3 | FPermissionItemId | 子类权限对象中权限项唯一标识 | varchar(36) | 36 | ✓ |  |
| 4 | FIsSync | 是否已同步 | char(1) | 1 | ✓ |  |
| 5 | FSyncDateTime | 同步时间 | datetime | - |  |  |

### 888. `T_SEC_PERMISSIONOBJECTENTRY` — T_SEC_PERMISSIONOBJECTENTRY(权限对象明细表体)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fitemid | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | fentryid | 分录内码 | varchar(36) | 36 | ✓ |  |
| 3 | fpermissionitemid | 权限项内码 | varchar(36) | 36 | ✓ |  |

### 889. `T_SEC_PERMISSIONSCOPE` — T_SEC_PERMISSIONSCOPE(角色的授权范围表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录内码 | varchar(36) | 36 | ✓ |  |
| 2 | FRoleID | 角色内码 | int | - | ✓ |  |
| 3 | FSUBSYSTEMID | 子系统内码 | varchar(36) | 36 | ✓ |  |

### 890. `T_SEC_PERVALIDATIONRULEENTRY` — T_SEC_PERVALIDATIONRULEENTRY(校验规则明细表体)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FITEMID | 校验规则项内码 | varchar(36) | 36 |  |  |
| 2 | FENTRYID | 单据体内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FValidationRuleObjectTypeID | 校验对象内码 | varchar(36) | 36 |  |  |
| 4 | FValidationRuleID | 校验规则内码 | varchar(36) | 36 |  |  |

### 891. `T_SEC_REGUSER` — T_SEC_REGUSER(注册用户控制表)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(50) | 50 | ✓ | PK |
| 2 | FTenantId | 租户ID | varchar(50) | 50 |  |  |
| 3 | FProductCode | 产品序列号 | varchar(50) | 50 |  |  |
| 4 | FUserToken | 用户令牌 | varchar(50) | 50 |  |  |
| 5 | FUserID | 用户ID | bigint | - | ✓ |  |
| 6 | FUserName | 用户名称 | nvarchar(100) | 100 | ✓ |  |
| 7 | FApplicationGroup | 应用分组 | varchar(50) | 50 | ✓ |  |
| 8 | FUserIp | 用户IP | varchar(100) | 100 |  |  |
| 9 | FDataCenterID | 数据中心 | varchar(50) | 50 |  |  |
| 10 | FSubSystemName | 子系统 | nvarchar(100) | 100 |  |  |
| 11 | FClientType | 客户端类型 | varchar(50) | 50 | ✓ |  |
| 12 | FLoggedOnDateTime | 登录时间 | datetime | - |  |  |
| 13 | FBusinessSiteHost | 应用服务器 | varchar(50) | 50 |  |  |
| 14 | FPackageId | 包 | varchar(50) | 50 |  |  |

### 892. `T_SEC_ROLEUSER` — T_SEC_ROLEUSER(角色用户关系表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntityID | 分录内码 | int | - | ✓ |  |
| 2 | FRoleID | 角色内码 | int | - |  |  |
| 3 | FUSERID | 用户内码 | int | - |  |  |

### 893. `T_SEC_SIMPLEPASSPORT` — T_SEC_SIMPLEPASSPORT(第三方登录授权)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FAPPID | 应用ID | nvarchar(50) | 50 |  |  |
| 3 | FAPPNAME | 应用名称 | nvarchar(50) | 50 |  |  |
| 4 | FAPPSECRET | 应用密钥 | nvarchar(500) | 500 |  |  |
| 5 | FVALIDITYTIME | 会话有效时间 | int | - |  |  |
| 6 | FFORBIDSTATUS | 使用状态 | char(1) | 1 | ✓ |  |
| 7 | FUSERNAME | 用户名称 | nvarchar(255) | 255 |  |  |
| 8 | FCIPHERTEXT | 加密数据包 | nvarchar(1000) | 1000 |  |  |
| 9 | FREQUIREWHITELIST | 是否启用白名单 | char(1) | 1 | ✓ |  |
| 10 | FWHITELIST | 白名单列表 | nvarchar(1024) | 1024 |  |  |

### 894. `T_SEC_SIMPLEPASSPORT_S` — T_SEC_SIMPLEPASSPORT_S(SHR登录配置)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FUSERID | 用户 | int | - | ✓ |  |
| 3 | FSHTURL | s-HR接口地址 | nvarchar(255) | 255 | ✓ |  |
| 4 | FSHRUSER | SHR用户 | nvarchar(255) | 255 | ✓ |  |
| 5 | FSYNCBYFORCE | 强制同步 | char(1) | 1 | ✓ |  |
| 6 | FSYNCCOUNT | 强制同步条数 | int | - | ✓ |  |
| 7 | FTHREADCOUNT | 同步线程数 | int | - | ✓ |  |
| 8 | FDELETECOUNT | 删除数量 | int | - | ✓ |  |
| 9 | FSHRSECRET | s-HR密钥 | nvarchar(255) | 255 | ✓ |  |
| 10 | FSHRTIME | s-HR失效时间 | int | - | ✓ |  |
| 11 | FMESSAGEACCEPTOR | 异常消息接收人 | int | - | ✓ |  |

### 895. `T_SEC_SITEPERMISSION` — T_SEC_SITEPERMISSION(站点授权)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FSITEID | 站点编码 | varchar(36) | 36 | ✓ |  |
| 3 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 4 | FPERMISSIONSTATUS | 授权状态 | int | - | ✓ |  |

### 896. `T_SEC_SITEPERMISSIONDETAIL` — T_SEC_SITEPERMISSIONDETAIL(站点授权明细)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 授权编码 | varchar(36) | 36 | ✓ | PK |
| 3 | FTYPE | 授权类型 | int | - | ✓ |  |
| 4 | FTOPCLASSID | 领域 | varchar(36) | 36 |  |  |
| 5 | FSUBSYSTEMID | 子系统 | varchar(36) | 36 |  |  |
| 6 | FSUBFUNCID | 子功能 | varchar(36) | 36 |  |  |
| 7 | FDETAILFUNCID | 菜单项 | varchar(36) | 36 |  |  |

### 897. `T_SEC_SYSPERMISSIONINFO` — T_SEC_SYSPERMISSIONINFO(系统权限信息)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标识 | varchar(36) | 36 | ✓ | PK |
| 2 | FROLEID | 角色ID | int | - |  |  |
| 3 | FSUBSYSTEMID | 子系统ID | varchar(36) | 36 |  |  |
| 4 | FCREATORID | 创建人 | int | - |  |  |
| 5 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 6 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - |  |  |

### 898. `T_SEC_SYSPERMISSIONINFOENTRY` — T_SEC_SYSPERMISSIONINFOENTRY(系统权限信息明细表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 唯一标识 | varchar(36) | 36 | ✓ |  |
| 2 | FEntryID | 分录内码 | varchar(36) | 36 | ✓ |  |
| 3 | FGROUP | 集合 | char(1) | 1 |  |  |
| 4 | FPERMISSIONSTATUS | 权限状态 | char(1) | 1 |  |  |

### 899. `T_SEC_USERIDEPORT` — T_SEC_USERIDEPORT(用户ide云通行证绑定)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 用户ID | int | - |  |  |
| 2 | FPASSPORTID | 云通行证ID | varchar(50) | 50 | ✓ |  |
| 3 | FACCESSTOKEN | 云通行证票据 | varchar(50) | 50 |  |  |
| 4 | FEXPIRESIN | 有效期（秒） | int | - |  |  |
| 5 | FMODIFIEDDATE | 修改日期 | datetime | - |  |  |

### 900. `T_SEC_USERLOCK` — T_SEC_USERLOCK(用户终端锁表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FFORMID | FFORMID | varchar(36) | 36 | ✓ |  |
| 3 | FUSERID | 用户id | int | - | ✓ |  |
| 4 | FISLOCKED | 是否被锁 | char(1) | 1 | ✓ |  |

### 901. `T_SEC_USERLOCKOPTION` — T_SEC_USERLOCKOPTION(用户终端锁控制表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FFORMID | FFORMID | varchar(36) | 36 | ✓ |  |
| 3 | FLOCKALL | FLOCKALL | char(1) | 1 | ✓ |  |
| 4 | FLOCKENABLE | FLOCKENABLE | char(1) | 1 | ✓ |  |
| 5 | FFIRSTLOGINLOCK | FFIRSTLOGINLOCK | char(1) | 1 | ✓ |  |

### 902. `T_SEC_USERLOCK_MACS` — T_SEC_USERLOCK_MACS(用户终端锁mac地址)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FEntryID | FEntryID | varchar(36) | 36 | ✓ |  |
| 3 | FISLOCK | FISLOCK | char(1) | 1 | ✓ |  |
| 4 | FMACHINE | FMACHINE | nvarchar(100) | 100 | ✓ |  |
| 5 | FMACADDR | FMACADDR | nvarchar(100) | 100 | ✓ |  |
| 6 | FFIRSTLOGIN | FFIRSTLOGIN | datetime | - | ✓ |  |
| 7 | FLOCKTIME | FLOCKTIME | datetime | - | ✓ |  |

### 903. `T_SEC_USERLOGINSITUATION` — T_SEC_USERLOGINSITUATION(用户登录情况)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FUserId | 用户内码 | int | - | ✓ |  |
| 3 | FOrgId | 组织机构内码 | varchar(36) | 36 | ✓ |  |
| 4 | FDatetime | 最后登录日期 | datetime | - |  |  |

### 904. `T_SEC_USERONLINEHISNUMB` — T_SEC_USERONLINEHISNUMB(用户在线历史数量)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FCOUNT | 数量 | int | - | ✓ |  |
| 3 | FFIVEDATETIME | 5分钟时间 | datetime | - | ✓ |  |
| 4 | FHOURTIME | 小时 | datetime | - | ✓ |  |

### 905. `T_SEC_USERPASSPORT` — T_SEC_USERPASSPORT(用户云通行证)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 用户ID | int | - | ✓ |  |
| 2 | FPASSPORTID | 云通行证ID | varchar(50) | 50 |  |  |
| 3 | FACCESSTOKEN | 云通行证票据 | varchar(50) | 50 |  |  |
| 4 | FEXPIRESIN | 有效期（秒） | int | - |  |  |
| 5 | FMODIFIEDDATE | 修改日期 | datetime | - |  |  |

### 906. `T_SEC_USERPASSPORTACTIVATE` — T_SEC_USERPASSPORTACTIVATE(用户云通行证激活)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPASSPORTID | 云通行证ID | varchar(50) | 50 | ✓ |  |
| 2 | FACTIVATEDATE | 激活日期 | datetime | - |  |  |

### 907. `T_SEC_USERXUNTONG` — T_SEC_USERXUNTONG(用户导入讯通)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | Cloud用户ID | int | - | ✓ |  |
| 2 | FIMPROTDATE | 导入讯通日期 | datetime | - | ✓ |  |

### 908. `T_SEC_USER_L` — T_SEC_USER_L(用户多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fpkid | 内码 | int | - | ✓ |  |
| 2 | FUSERID | 分组内码 | int | - | ✓ |  |
| 3 | flocaleid | 多语言内码 | int | - | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

### 909. `T_SEC_VALIDATERULE` — T_SEC_VALIDATERULE(校验规则)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fitemid | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | fforbidstatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 3 | fnumber | 编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | fruleexpress | 规则表达式 | nvarchar(50) | 50 | ✓ |  |
| 5 | fobjecttypeid | 业务对象内码 | varchar(36) | 36 | ✓ |  |

### 910. `T_SEC_VALIDATERULE_L` — T_SEC_VALIDATERULE_L(校验规则多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fpkid | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | fitemid | 校验规则内码 | varchar(36) | 36 | ✓ |  |
| 3 | flocaleid | 多语言标识 | int | - | ✓ |  |
| 4 | fname | 多语言内容 | nvarchar(50) | 50 | ✓ |  |

### 911. `T_SEC_VALIDATIONRULES` — T_SEC_VALIDATIONRULES(校验规则)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FNumber | 编码 | varchar(30) | 30 |  |  |
| 3 | FObjectTypeID | 对象类型内码 | varchar(36) | 36 |  |  |
| 4 | FContent | 上下文 | xml | - |  |  |

### 912. `T_SEC_VALIDATIONRULES_L` — T_SEC_VALIDATIONRULES_L(校验规则多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FContent | 主键内码 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 主表内码 | varchar(36) | 36 |  | PK |
| 3 | FLOCALEID | 语言内码 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |

### 913. `T_SEC_XTUSERMAP` — T_SEC_XTUSERMAP(讯通用户映射)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FOPENID | 讯通OpenID | varchar(50) | 50 | ✓ |  |
| 3 | FPHONE | 手机号 手机号 | varchar(50) | 50 | ✓ |  |
| 4 | FUSERNAME | 姓名 | nvarchar(50) | 50 |  |  |
| 5 | FBELONGDEPT | 所属组织名称全路径 | nvarchar(512) | 512 |  |  |
| 6 | FPOSITION | 职务 | nvarchar(100) | 100 |  |  |
| 7 | FEMAIL | 电子邮件 | varchar(50) | 50 |  |  |
| 8 | FUSERID | 用户ID | int | - |  |  |
| 9 | FURL | 云之家用户图标 | nvarchar(300) | 300 |  |  |
| 10 | FUSERTYPE | 用户类型 | char(1) | 1 |  |  |

### 914. `T_WF_ACTINSTMSG` — T_WF_ACTINSTMSG(节点实例消息表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACTINSTMSGID | 节点实例消息内码 | VARCHAR(36) | 36 | ✓ |  |
| 2 | FRECEIVERID | 接收人 | int | - | ✓ |  |
| 3 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 4 | FPROCINSTID | 流程实例内码 | VARCHAR(36) | 36 |  |  |
| 5 | FACTIVITYID | 节点定义ID | int | - |  |  |

### 915. `T_WF_ACTINSTMSGHIS` — T_WF_ACTINSTMSGHIS(节点实例消息历史表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACTINSTMSGID | 节点实例消息内码 | varchar(36) | 36 | ✓ |  |
| 2 | 接收人 | 接收人 | int | - | ✓ |  |
| 3 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 4 | FPROCINSTID | 流程实例内码 | varchar(36) | 36 |  |  |
| 5 | FACTIVITYID | 节点定义ID | int | - |  |  |

### 916. `T_WF_AddsignAssignHis` — T_WF_AddsignAssignHis(加签任务历史表)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAddsignAssignId | 加签任务内码 | int | - | ✓ |  |
| 2 | FAssignId | 待办任务内码 | varchar(36) | 36 | ✓ |  |
| 3 | FCreatorReceiverPid | 加签发起人唯一标识 | varchar(36) | 36 | ✓ |  |
| 4 | FCreatorId | 加签发起人内码 | int | - | ✓ |  |
| 5 | FIsOrigin | 是否起始加签任务 | char(1) | 1 | ✓ |  |
| 6 | FNextAddsignAssignId | 后置加签任务内码 | int | - | ✓ |  |
| 7 | FCreatorAddsignAssignId | 发起人本人加签任务内码 | int | - | ✓ |  |
| 8 | FAddsignType | 加签类型 | smallint | - | ✓ |  |
| 9 | FApprovalMode | 审批策略 | smallint | - | ✓ |  |
| 10 | FStatus | 处理状态 | smallint | - | ✓ |  |
| 11 | FCreateTime | 创建时间 | datetime | - |  |  |
| 12 | FCompletedTime | 完成时间 | datetime | - |  |  |
| 13 | FAddsignDefId | 加签定义内码 | int | - | ✓ |  |

### 917. `T_WF_AddsignDefHis` — T_WF_AddsignDefHis(加签定义历史表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAddsignDefId | 加签定义内码 | int | - | ✓ |  |
| 2 | FAssignId | 待办任务内码 | varchar(36) | 36 | ✓ |  |
| 3 | FCreatorId | 加签发起人内码 | int | - | ✓ |  |
| 4 | FCreateTime | 创建时间 | datetime | - |  |  |
| 5 | FDisposition | 加签意见 | nvarchar(255) | 255 |  |  |

### 918. `T_WF_AddsignReceiverHis` — T_WF_AddsignReceiverHis(加签接收人历史表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAddsignReceiverId | 加签接收人内码 | int | - | ✓ |  |
| 2 | FAssignId | 待办任务内码 | varchar(36) | 36 | ✓ |  |
| 3 | FAddsignAssignId | 加签任务内码 | int | - | ✓ |  |
| 4 | FApprovalItemId | 加签待办任务处理明细内码 | varchar(36) | 36 |  |  |
| 5 | FAssignReceiverPid | 加签待办人唯一标识 | varchar(36) | 36 | ✓ |  |
| 6 | FReceiverId | 加签待办人内码 | int | - | ✓ |  |
| 7 | FStatus | 处理状态 | smallint | - | ✓ |  |
| 8 | FActionResult | 处理结果 | nvarchar(50) | 50 |  |  |
| 9 | FActionApprovalType | 处理结果审批类型 | smallint | - | ✓ |  |
| 10 | FCreateTime | 创建时间 | datetime | - |  |  |
| 11 | FCompletedTime | 完成时间 | datetime | - |  |  |

### 919. `T_WF_AsyncSendMessage` — T_WF_AsyncSendMessage(异步发送的消息)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMessageID | 消息ID | bigint | - | ✓ |  |
| 2 | FContext | 上下文对象 | image | - | ✓ |  |
| 3 | FMessageObj | 消息对象 | image | - | ✓ |  |
| 4 | FServiceType | 服务 | varchar(200) | 200 | ✓ |  |
| 5 | FCreateTime | 创建时间 | datetime | - | ✓ |  |
| 6 | FSendServerIP | 发送服务器ip | varchar(50) | 50 |  |  |

### 920. `T_WF_AsyncSendMessage_His` — T_WF_AsyncSendMessage_His(异步发送的消息)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMessageID | 消息ID | bigint | - | ✓ |  |
| 2 | FContext | 上下文对象 | image | - | ✓ |  |
| 3 | FMessageObj | 消息对象 | image | - | ✓ |  |
| 4 | FServiceType | 服务 | varchar(200) | 200 | ✓ |  |
| 5 | FCreateTime | 创建时间 | datetime | - | ✓ |  |
| 6 | FProcessStatus | 处理状态 | char(1) | 1 | ✓ |  |
| 7 | FProcessTime | 处理时间 | datetime | - |  |  |
| 8 | FSendServerIP | 发送服务器ip | varchar(50) | 50 |  |  |

### 921. `T_WF_Attachment` — T_WF_Attachment(审核意见附件表)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 附件编号 | nvarchar(50) | 50 |  |  |
| 3 | FATTACHMENTNAME | 附件名称 | nvarchar(255) | 255 |  |  |
| 4 | FATTACHMENTSIZE | 附件大小 | nvarchar(50) | 50 |  |  |
| 5 | FATTACHMENT | 附件内容 | image | - |  |  |
| 6 | FAliasName | 别名 | nvarchar(255) | 255 |  |  |
| 7 | FEXTNAME | 扩展名 | nvarchar(30) | 30 |  |  |
| 8 | FFILEID | 文件编号(文件服务器) | varchar(255) | 255 |  |  |
| 9 | FTHUMBNAILID | 缩略图编码 | VARCHAR(255) | 255 |  |  |
| 10 | FFILESTORAGE | 文件存储位置 | char(1) | 1 |  |  |
| 11 | FALLOWDOWNLOAD | 禁止下载 | char(1) | 1 | ✓ |  |
| 12 | FCreateDate | 创建时间 | datetime | - |  |  |
| 13 | FCreatorId | 创建人 | int | - |  |  |
| 14 | FModifyDate | 修改时间 | datetime | - |  |  |
| 15 | FModifierId | 修改人 | int | - |  |  |
| 16 | FStatus | 单据状态 | char(1) | 1 | ✓ |  |
| 17 | FSessionId | 附件上传SessionId | nvarchar(50) | 50 | ✓ |  |
| 18 | FSessionBatchId | 批量处理附件上传SessionId | nvarchar(50) | 50 | ✓ |  |
| 19 | FAssignId | 审批任务ID | nvarchar(50) | 50 | ✓ |  |

### 922. `T_WF_AttachmentHIS` — T_WF_AttachmentHIS(审核意见附件表历史表)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FNUMBER | 附件编号 | nvarchar(50) | 50 |  |  |
| 3 | FATTACHMENTNAME | 附件名称 | nvarchar(255) | 255 |  |  |
| 4 | FATTACHMENTSIZE | 附件大小 | nvarchar(50) | 50 |  |  |
| 5 | FATTACHMENT | 附件内容 | image | - |  |  |
| 6 | FAliasName | 别名 | nvarchar(255) | 255 |  |  |
| 7 | FEXTNAME | 扩展名 | nvarchar(30) | 30 |  |  |
| 8 | FFILEID | 文件编号(文件服务器) | varchar(255) | 255 |  |  |
| 9 | FTHUMBNAILID | 缩略图编码 | VARCHAR(255) | 255 |  |  |
| 10 | FFILESTORAGE | 文件存储位置 | char(1) | 1 |  |  |
| 11 | FALLOWDOWNLOAD | 禁止下载 | char(1) | 1 | ✓ |  |
| 12 | FCreateDate | 创建时间 | datetime | - |  |  |
| 13 | FCreatorId | 创建人 | int | - |  |  |
| 14 | FModifyDate | 修改时间 | datetime | - |  |  |
| 15 | FModifierId | 修改人 | int | - |  |  |
| 16 | FStatus | 单据状态 | char(1) | 1 | ✓ |  |
| 17 | FSessionId | 附件上传SessionId | nvarchar(50) | 50 | ✓ |  |
| 18 | FSessionBatchId | 批量处理附件上传SessionId | nvarchar(50) | 50 | ✓ |  |
| 19 | FAssignId | 审批任务ID | nvarchar(50) | 50 | ✓ |  |

### 923. `T_WF_Attachment_L` — T_WF_Attachment_L(审核意见附件多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | int | - |  | PK |
| 3 | FLocaleID | FLocaleID | int | - |  |  |
| 4 | FATTACHMENTDES | FATTACHMENTDES | nvarchar(255) | 255 |  |  |

### 924. `T_WF_Attachmenthis_L` — T_WF_Attachmenthis_L(审核意见附件多语言表_历史)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | int | - |  | PK |
| 3 | FLocaleID | FLocaleID | int | - |  |  |
| 4 | FATTACHMENTDES | FATTACHMENTDES | nvarchar(255) | 255 |  |  |

### 925. `T_WF_ENTRUSTRULE` — T_WF_ENTRUSTRULE(流程委托规则)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FTMPID | 流程模版 | int | - |  |  |
| 3 | FCONSIGNER | 委托人 | int | - |  |  |
| 4 | FForbidStatus | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FBILLNO | 单据编号 | nvarchar(30) | 30 |  |  |

### 926. `T_WF_EntrustRuleEntry` — T_WF_EntrustRuleEntry(流程委托规则分录)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | int | - | ✓ |  |
| 2 | FID | 父表Id | int | - |  | PK |
| 3 | FSeq | 序号 | int | - |  |  |
| 4 | FCONSIGNEE | 受托人 | int | - |  |  |
| 5 | FCONSIGNERPOST | 委托人岗位 | int | - |  |  |
| 6 | FEFFECTIVEDATE | 生效日期 | datetime | - |  |  |
| 7 | FEXPIRYDATE | 失效日期 | datetime | - |  |  |
| 8 | FEFFECTIVESTATUS | 状态 | char(1) | 1 | ✓ |  |

### 927. `T_WF_MESSAGE` — T_WF_MESSAGE(消息表)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMESSAGEID | 消息内码 | varchar(36) | 36 | ✓ |  |
| 2 | FTITLE | 标题 | nvarchar(150) | 150 |  |  |
| 3 | FCONTENT | 内容 | nvarchar(2000) | 2000 |  |  |
| 4 | FSENDERID | 发送人内码 | int | - |  |  |
| 5 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 6 | FRECEIVERID | 处理人内码 | int | - |  |  |
| 7 | FCOMPLETEDTIME | 处理时间 | datetime | - |  |  |
| 8 | FSTATUS | 处理状态 | char(1) | 1 | ✓ |  |
| 9 | FTYPE | 消息类别 | char(1) | 1 | ✓ |  |
| 10 | FOBJECTTYPEID | 单据内码 | varchar(36) | 36 |  |  |
| 11 | FKEYVALUE | 单据实例内码 | varchar(36) | 36 |  |  |
| 12 | FSENDMSGID | 发件消息内码 | varchar(36) | 36 | ✓ |  |
| 13 | FRECEIVERSDISP | 收件人 | nvarchar(510) | 510 |  |  |
| 14 | FATTACHDATA | 附加数据 | nvarchar(100) | 100 |  |  |

### 928. `T_WF_MESSAGEDEL` — T_WF_MESSAGEDEL(已删除消息表)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMESSAGEID | 消息内码 | varchar(36) | 36 | ✓ |  |
| 2 | FTITLE | 标题 | nvarchar(100) | 100 |  |  |
| 3 | FCONTENT | 内容 | nvarchar(2000) | 2000 |  |  |
| 4 | FSENDERID | 发送人内码 | int | - |  |  |
| 5 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 6 | FMOVEDINTIME | 移动至废件箱时间 | datetime | - |  |  |
| 7 | FRECEIVERID | 处理人内码 | int | - |  |  |
| 8 | FCOMPLETEDTIME | 处理时间 | datetime | - |  |  |
| 9 | FSTATUS | 处理状态 | char(1) | 1 | ✓ |  |
| 10 | FTYPE | 消息类别 | char(1) | 1 | ✓ |  |
| 11 | FOBJECTTYPEID | 单据内码 | varchar(36) | 36 |  |  |
| 12 | FKEYVALUE | 单据实例内码 | varchar(36) | 36 |  |  |
| 13 | FSENDMSGID | 发件消息内码 | varchar(36) | 36 | ✓ |  |
| 14 | FMOVEFROM | 消息移自 | char(1) | 1 | ✓ |  |
| 15 | FRECEIVERSDISP | 收件人 | nvarchar(510) | 510 |  |  |
| 16 | FATTACHDATA | 附加数据 | nvarchar(100) | 100 |  |  |

### 929. `T_WF_MESSAGESEND` — T_WF_MESSAGESEND(发件箱消息表)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMESSAGEID | 消息内码 | varchar(36) | 36 | ✓ |  |
| 2 | FTITLE | 标题 | nvarchar(100) | 100 |  |  |
| 3 | FCONTENT | 内容 | nvarchar(255) | 255 |  |  |
| 4 | FSENDERID | 发送人内码 | int | - |  |  |
| 5 | FCREATETIME | 发送时间 | datetime | - |  |  |
| 6 | FRECEIVERID | 接收人内码 | int | - |  |  |
| 7 | FCOMPLETEDTIME | 处理时间 | datetime | - |  |  |
| 8 | FSTATUS | 处理状态 | char(1) | 1 | ✓ |  |
| 9 | FTYPE | 消息类别 | char(1) | 1 | ✓ |  |
| 10 | FOBJECTTYPEID | 单据内码 | varchar(36) | 36 |  |  |
| 11 | FKEYVALUE | 单据实例内码 | varchar(36) | 36 |  |  |
| 12 | FSENDMSGID | 发件消息内码 | varchar(36) | 36 | ✓ |  |
| 13 | FRECEIVERSDISP | 收件人 | nvarchar(510) | 510 |  |  |
| 14 | FATTACHDATA | 附加数据 | nvarchar(100) | 100 |  |  |

### 930. `T_WF_MESSAGESETTING` — T_WF_MESSAGESETTING(信息中心个人设置)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 用户内码 | int | - | ✓ |  |
| 2 | FMSGPOLICYSTATUS | 消息清除策略状态 | char(1) | 1 | ✓ |  |
| 3 | FMSGPOLICY | 消息清除策略 | char(1) | 1 | ✓ |  |
| 4 | FMSGSAVEDAY | 消息保留天数 | int | - |  |  |
| 5 | FMSGCLEARPOLICYSTATUS | 删除消息清除策略状态 | char(1) | 1 | ✓ |  |
| 6 | FMSGCLEARPOLICY | 删除消息清除策略 | char(1) | 1 | ✓ |  |
| 7 | FMSGCLEARRANGE | 删除消息保留天数 | int | - |  |  |
| 8 | FSHOWWORKFLOW | 显示在办流程 | char(1) | 1 | ✓ |  |
| 9 | FSHOWWARNMSG | 显示监控消息 | char(1) | 1 | ✓ |  |
| 10 | FSHOWFINISHEDTASK | 显示已处理任务 | char(1) | 1 | ✓ |  |
| 11 | FSHOWWORKFLOWMES | 显示流程消息 | char(1) | 1 | ✓ |  |
| 12 | FCLEARSELECTEDROW | 批量处理操作后清空选中行 | char(1) | 1 | ✓ |  |

### 931. `T_WF_OUTBOXRECEIVER` — T_WF_OUTBOXRECEIVER(发件箱消息发件人多选基础资料)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FMESSAGEID | 消息内码 | varchar(36) | 36 | ✓ |  |
| 3 | FRECEIVERID | 发件人 | int | - | ✓ |  |

### 932. `T_WF_PARTICIPANTTYPEFORSMS` — T_WF_PARTICIPANTTYPEFORSMS(云短信参与人类型)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FName | 名称 | nvarchar(20) | 20 |  |  |
| 3 | FGroup | 分组 | nvarchar(20) | 20 |  |  |
| 4 | FTreeNodeKey | 树节点标识 | varchar(20) | 20 |  |  |
| 5 | FHandlerClass | 参与人处理类 | varchar(100) | 100 |  |  |
| 6 | FOrder | 序号 | int | - |  |  |
| 7 | FWrapperClass | 参与人解析类 | varchar(150) | 150 |  |  |
| 8 | FSupportScene | 支持场景 | int | - |  |  |

### 933. `T_WF_PARTICIPANTTYPEFORSMS_L` — T_WF_PARTICIPANTTYPEFORSMS_L(云短信参与人类型多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 参与人类型内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言类别 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 5 | FGROUP | 组别 | nvarchar(50) | 50 |  |  |

### 934. `T_WF_PIBIMAP` — T_WF_PIBIMAP(流程实例单据实例映射表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 映射关系内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FPROCINSTID | 流程实例内码 | varchar(36) | 36 | ✓ |  |
| 3 | FOBJECTTYPEID | 业务对象类型内码 | varchar(36) | 36 | ✓ |  |
| 4 | FKEYVALUE | 单据_基础资料内码 | varchar(36) | 36 | ✓ |  |

### 935. `T_WF_PIBIMAPHis` — T_WF_PIBIMAPHis(流程实例单据实例映射历史表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 映射关系内码 | varchar(36) | 36 | ✓ | PK |
| 2 | FPROCINSTID | 流程实例内码 | varchar(36) | 36 | ✓ |  |
| 3 | FOBJECTTYPEID | 业务对象类型内码 | varchar(36) | 36 | ✓ |  |
| 4 | FKEYVALUE | 单据_基础资料内码 | varchar(36) | 36 | ✓ |  |

### 936. `T_WF_RECEIVERCLR` — T_WF_RECEIVERCLR(待办任务接收人_清理表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 唯一标示 | varchar(36) | 36 | ✓ | PK |
| 2 | FASSIGNID | 待办任务内码 | varchar(36) | 36 | ✓ |  |
| 3 | FRECEIVERID | 接收人内码 | int | - | ✓ |  |
| 4 | FTITLE | 标题 | nvarchar(150) | 150 |  |  |
| 5 | FCONTENT | 内容 | nvarchar(255) | 255 |  |  |
| 6 | FConsignStatus | 委托状态 | smallint | - | ✓ |  |
| 7 | FConsignor | 委托人 | int | - | ✓ |  |
| 8 | FReminderStatus | 催办状态 | smallint | - | ✓ |  |
| 9 | FReminderDate | 催办时间 | datetime | - |  |  |
| 10 | FConsignNames | 委托人名称 | nvarchar(255) | 255 |  |  |
| 11 | FAddsignStatus | 加签状态 | smallint | - | ✓ |  |

### 937. `T_WF_RECEIVERPOSTHIS` — T_WF_RECEIVERPOSTHIS (待办任务接受人岗位)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailId | 明细内码 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 接受人内码 | varchar(36) | 36 |  | PK |
| 3 | FRECEIVERPOSTID | 接收人岗位 | int | - |  |  |

### 938. `T_WF_VARIABLEMEMBER` — T_WF_VARIABLEMEMBER (变量型参与人)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRefBDFormId | 引用的基础资料 | varchar(36) | 36 | ✓ |  |
| 2 | FParticipantTypeId | 参与人类型内码 | varchar(36) | 36 | ✓ |  |
| 3 | FWrapperClass | 参与人解析类 | varchar(150) | 150 |  |  |

### 939. `t_BAS_ExceptionMqStore` — t_BAS_ExceptionMqStore(异常消息队列)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 3 | FMsgData | 消息内容 | image | - |  |  |
| 4 | FMqType | 消息类型 | char(1) | 1 |  |  |
| 5 | FSendUserId | 用户 | int | - |  |  |
| 6 | FServiceType | 服务类型 | varchar(100) | 100 |  |  |

### 940. `t_BAS_FileServerFileinfo` — t_BAS_FileServerFileinfo(文件服务器文件信息)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFileId | 文件编号 | varchar(255) | 255 | ✓ |  |
| 2 | FFileServerDirId | 文件目录 | int | - | ✓ |  |
| 3 | FFileName | 文件名 | nvarchar(255) | 255 | ✓ |  |
| 4 | FLocationPath | 本地路径 | nvarchar(500) | 500 |  |  |
| 5 | FRelativePath | 相对路径 | nvarchar(500) | 500 |  |  |
| 6 | FCreateDate | 创建日期 | datetime | - |  |  |
| 7 | FCreatorId | 创建人 | int | - | ✓ |  |
| 8 | FFileSize | 文件大小 | bigint | - |  |  |
| 9 | FIsCompleted | 是否完成 | char(1) | 1 | ✓ |  |
| 10 | FSwfLocationPath | swf文件地址 | nvarchar(500) | 500 |  |  |
| 11 | FSwfCount | swf文件个数 | int | - |  |  |
| 12 | FFileStorage | 文件存储类型 | int | - | ✓ |  |
| 13 | FFileServerId | 文件服务器ID | int | - | ✓ |  |
| 14 | FPreviewFilePath | 预览文件路径 | nvarchar(500) | 500 |  |  |
| 15 | FThumbnailId | 缩略图编码 | VARCHAR(255) | 255 |  |  |

### 941. `t_BAS_ScheduleMsg` — t_BAS_ScheduleMsg(执行计划消息表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMsgID | 消息内码 | varchar(36) | 36 | ✓ |  |
| 2 | FSCHEDULETYPEID | 执行计划类型内码 | varchar(36) | 36 | ✓ |  |
| 3 | FScheduleName | 执行计划名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FMsgType | 消息类型 | int | - | ✓ |  |
| 5 | FMsgDetail | 详细信息 | ntext | - |  |  |
| 6 | FMsgHappenTime | 发生时间 | datetime | - |  |  |

### 942. `t_BAS_ScheduleMsgConfig` — t_BAS_ScheduleMsgConfig(执行计划消息配置表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMsgConfigId | 消息配置内码 | varchar(36) | 36 | ✓ |  |
| 2 | FScheduleTypeId | 执行计划类型内码 | varchar(36) | 36 | ✓ |  |
| 3 | FMsgReceiver | 接收人 | int | - | ✓ |  |
| 4 | FMsgTypes | 消息类型 | varchar(100) | 100 |  |  |
| 5 | FCreatorId | 创建人 | int | - |  |  |
| 6 | FCreateDate | 创建时间 | DateTime | - |  |  |

### 943. `t_BF_SnapBU_Row` — t_BF_SnapBU_Row(历史新数据行)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRowId | 内码 | bigint | - | ✓ |  |
| 2 | FCID | 反写记录表内码 | varchar(120) | 120 |  |  |
| 3 | FBillInfoId | 单据信息内码 | int | - |  |  |
| 4 | FSId | 源表内码 | bigint | - |  |  |
| 5 | FTId | 目标表内码 | bigint | - |  |  |
| 6 | FAmounts | 源单携带值集合 | varchar(200) | 200 |  |  |

### 944. `t_BF_SnapBU_Rule` — t_BF_SnapBU_Rule (备份新--数据行反写规则）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRulePKId | 数据行反写规则内码 | bigint | - | ✓ |  |
| 2 | FRowId | 数据行内码 | bigint | - |  |  |
| 3 | FRuleInfoId | 反写规则信息内码 | int | - |  |  |
| 4 | FCurOper | 当前操作 | varchar(1) | 1 |  |  |
| 5 | FHisOper | 历史操作 | varchar(1) | 1 |  |  |
| 6 | FRValueInfos | 反写值信息集合 | varchar(100) | 100 |  |  |

### 945. `t_BF_SnapHis_Row` — t_BF_SnapHis_Row(历史新数据行)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRowId | 内码 | bigint | - | ✓ |  |
| 2 | FCID | 反写记录表内码 | varchar(120) | 120 |  |  |
| 3 | FBillInfoId | 单据信息内码 | int | - |  |  |
| 4 | FSId | 源表内码 | bigint | - |  |  |
| 5 | FTId | 目标表内码 | bigint | - |  |  |
| 6 | FAmounts | 源单携带值集合 | varchar(200) | 200 |  |  |

### 946. `t_BF_SnapHis_Rule` — t_BF_SnapHis_Rule (新--数据行反写规则）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRulePKId | 数据行反写规则内码 | bigint | - | ✓ |  |
| 2 | FRowId | 数据行内码 | bigint | - |  |  |
| 3 | FRuleInfoId | 反写规则信息内码 | int | - |  |  |
| 4 | FCurOper | 当前操作 | varchar(1) | 1 |  |  |
| 5 | FHisOper | 历史操作 | varchar(1) | 1 |  |  |
| 6 | FRValueInfos | 反写值信息集合 | varchar(100) | 100 |  |  |

### 947. `t_BF_Snap_Row` — t_BF_Snap_Row(新数据行)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRowId | 内码 | bigint | - | ✓ |  |
| 2 | FCID | 反写记录表内码 | varchar(120) | 120 |  |  |
| 3 | FBillInfoId | 单据信息内码 | int | - |  |  |
| 4 | FSId | 源表内码 | bigint | - |  |  |
| 5 | FTId | 目标表内码 | bigint | - |  |  |
| 6 | FAmounts | 源单携带值集合 | varchar(200) | 200 |  |  |

### 948. `t_BF_Snap_Rule` — t_BF_Snap_Rule (新--数据行反写规则）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRulePKId | 数据行反写规则内码 | bigint | - | ✓ |  |
| 2 | FRowId | 数据行内码 | bigint | - |  |  |
| 3 | FRuleInfoId | 反写规则信息内码 | int | - |  |  |
| 4 | FCurOper | 当前操作 | varchar(1) | 1 |  |  |
| 5 | FHisOper | 历史操作 | varchar(1) | 1 |  |  |
| 6 | FRValueInfos | 反写值信息集合 | varchar(100) | 100 |  |  |

### 949. `t_BF_Snap_RuleInfo` — t_BF_Snap_RuleInfo (反写规则信息）

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRuleInfoId | 反写规则信息内码 | int | - | ✓ |  |
| 2 | FRuleId | 反写规则内码 | varchar(36) | 36 |  |  |
| 3 | FSFormId | 上游表单Id | varchar(36) | 36 |  |  |
| 4 | FSFieldKey | 上游字段key | varchar(30) | 30 |  |  |
| 5 | FTControlKey | 目标单反写控制字段 | varchar(30) | 30 |  |  |
| 6 | FRWay | 反写方式 | varchar(1) | 1 |  |  |

### 950. `t_BOS_CompositePackage` — t_BOS_CompositePackage(组合包)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCPID | 组合包内码 | varchar(36) | 36 | ✓ |  |
| 2 | FNUMBER | 编码 | nvarchar(50) | 50 |  |  |
| 3 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 4 | FVERSION | 版本 | varchar(36) | 36 |  |  |
| 5 | FISV | 开发商 | varchar(36) | 36 |  |  |
| 6 | FDATE | 修改日期 | datetime | - |  |  |
| 7 | FCPTYPE | 组合包类型 | varchar(36) | 36 |  |  |
| 8 | FPRDPKGID | 所属产品包 | varchar(36) | 36 |  |  |
| 9 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |
| 10 | FLOCALEID | 语言内码 | int | - |  |  |

### 951. `t_BOS_CompositePackageDetail` — t_BOS_CompositePackageDetail(组合包明细)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 单据体内码 | varchar(36) | 36 | ✓ |  |
| 2 | FCPID | 组合包内码 | varchar(36) | 36 |  |  |
| 3 | FEXTPACKAGEID | 所属扩展包内码 | varchar(36) | 36 |  |  |

### 952. `t_Bas_FileServerDirInfo` — t_Bas_FileServerDirInfo(文件服务器目录信息)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFileServerDirID | 主键 | int | - | ✓ |  |
| 2 | FDirPath | 目录路径 | nvarchar(255) | 255 | ✓ |  |
| 3 | FIsDefault | 是否默认 | char(1) | 1 | ✓ |  |
| 4 | FTenantDir | 公有云多租户子目录 | nvarchar(100) | 100 |  |  |

### 953. `t_KDS_RptOpenModeRecord` — t_KDS_RptOpenModeRecord(报表打开记录)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FRptID | 报表ID | varchar(36) | 36 | ✓ |  |
| 3 | FOpenMode | 打开方式 | char(1) | 1 | ✓ |  |
| 4 | FOpenTime | 打开时间 | datetime | - |  |  |
| 5 | FCloseTime | 关闭时间 | datetime | - |  |  |
| 6 | FOpenerID | 打开用户 | int | - | ✓ |  |

### 954. `t_MOB_SignIn` — t_MOB_SignIn(移动签到记录)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FUserId | 用户 | int | - | ✓ |  |
| 3 | FLongitude | 经度 | decimal(23,10) | 23 | ✓ |  |
| 4 | FLatitude | 纬度 | decimal(23,10) | 23 | ✓ |  |
| 5 | FAddress | 地址 | nvarchar(255) | 255 |  |  |
| 6 | FSignIntime | 时间 | datetime | - |  |  |

### 955. `t_bf_Snap_BillInfo` — t_bf_Snap_BillInfo(单据信息)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBillInfoId | 内码 | int | - | ✓ |  |
| 2 | FSTableName | 源表表名 | varchar(30) | 30 |  |  |
| 3 | FTTableName | 目标表名 | varchar(30) | 30 |  |  |
| 4 | FFlowId | 流程图Id | varchar(36) | 36 |  |  |
| 5 | FFlowLineId | 流程图路线Id | int | - |  |  |
| 6 | FControlKeys | 携带控制字段集合 | varchar(200) | 200 |  |  |

### 956. `t_kds_rptAttachment` — t_kds_rptAttachment(报表附件管理)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRptID | 报表ID | varchar(36) | 36 | ✓ |  |
| 2 | FFileID | 附件ID | varchar(36) | 36 | ✓ |  |
| 3 | FFileName | 附件名称 | nvarchar(255) | 255 | ✓ |  |
| 4 | FFileSize | 附件大小 | decimal(18,2) | 18 | ✓ |  |
| 5 | FFileExtend | 附件扩展名 | varchar(10) | 10 | ✓ |  |
| 6 | FFileDesc | 附件说明 | nvarchar(255) | 255 |  |  |
| 7 | FFileBody | 文件内容 | image | - |  |  |
| 8 | FCreatorID | 创建日期 | int | - | ✓ |  |
| 9 | FCreateDate | 创建人 | datetime | - |  |  |
| 10 | FModifierID | 修改日期 | int | - |  |  |
| 11 | FModifyDate | 修改人 | datetime | - |  |  |

### 957. `t_kds_sheet` — t_kds_sheet(电子表格页签信息表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSheetID | 页签ID | nvarchar(36) | 36 | ✓ |  |
| 2 | FRptID | 报表主表ID | nvarchar(36) | 36 | ✓ |  |
| 3 | FSheetName | 报表页签名称 | nvarchar(80) | 80 | ✓ |  |
| 4 | FRptContent | 报表页签内容 | image | - | ✓ |  |
| 5 | FSheetType | 报表页签类型 | int | - | ✓ |  |
| 6 | FIndex | 页签所在序号 | int | - | ✓ |  |
| 7 | FSheetBookID | 默认取数账簿 | int | - | ✓ |  |
| 8 | FSheetYear | 年 | int | - | ✓ |  |
| 9 | FSheetPeriod | 期 | int | - | ✓ |  |
| 10 | FSheetDay | 日期 | datetime | - |  |  |
| 11 | FSheetCycleID | 报表周期 | int | - | ✓ |  |
| 12 | FSheetCurrID | 币别 | int | - | ✓ |  |
| 13 | FSheetCurrUnit | 金额单位 | int | - | ✓ |  |
| 14 | FSheetSampleID | 模版ID | nvarchar(36) | 36 | ✓ |  |
| 15 | FSheetSampleSheetID | 模板表页ID | nvarchar(36) | 36 | ✓ |  |
| 16 | FSampleSheettId | 模板页签ID | nvarchar(36) | 36 | ✓ |  |
| 17 | FIsLocked | 是否锁定 | char(1) | 1 | ✓ |  |

### 958. `t_kds_sheetItem` — t_kds_sheetItem(表页与报表项目关联关系表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSheetItemId | 关系内码 | nvarchar(36) | 36 | ✓ |  |
| 2 | FSheetID | 表页页签ID | nvarchar(36) | 36 | ✓ |  |
| 3 | FRptItemId | 报表项目ID | int | - | ✓ |  |
| 4 | FRptItemChangeWay | 报表项目改变方式 | char(1) | 1 | ✓ |  |
| 5 | FRowIndex | 报表项目所在表页行 | int | - | ✓ |  |
| 6 | FColumnIndex | 报表项目所在表页列 | int | - | ✓ |  |

### 959. `t_mdl_MetaChecker` — t_mdl_MetaChecker(元数据校验器)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCheckerID | 内码 | int | - | ✓ |  |
| 2 | FName | 校验器名称(英文) | nvarchar(80) | 80 | ✓ |  |
| 3 | FDescription | 校验器描述(中文) | nvarchar(255) | 255 | ✓ |  |
| 4 | FFitDomainModelIds | 适用领域 | nvarchar(255) | 255 | ✓ |  |
| 5 | FMetaCheckClass | 校验组件 | nvarchar(150) | 150 | ✓ |  |

### 960. `t_mdl_elementlib` — t_mdl_elementlib(元素库)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | FNumber | 代码 | varchar(36) | 36 | ✓ |  |
| 3 | FDomainModelId | 领域模型 | int | - | ✓ |  |

### 961. `t_mdl_elementlib_l` — t_mdl_elementlib_l(元素库多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | 属性编码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 962. `t_mdl_elementlibentry` — t_mdl_elementlibentry(元素库明细)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fid | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | fentryid | 单据体内码 | varchar(36) | 36 | ✓ |  |
| 3 | fxml | 描述 | xml | - |  |  |

### 963. `t_mdl_elementlibentry_l` — t_mdl_elementlibentry_l(元素库明细多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | varchar(36) | 36 | ✓ |  |
| 2 | FENTRYID | 内码 | varchar(36) | 36 | ✓ | PK |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FELEMENTNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FXMLLANG | 多语言xml | xml | - |  |  |

### 964. `t_meta_dynamicservicemodel` — t_meta_dynamicservicemodel(动态服务模型)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fid | 编号 | varchar(36) | 36 | ✓ |  |
| 2 | fformid | 窗体id | varchar(36) | 36 |  |  |
| 3 | foperationid | 操作id | varchar(36) | 36 |  |  |
| 4 | fmetadata | 元数据 | xml | - |  |  |
| 5 | FSTATUS | 状态 | char(1) | 1 |  |  |

### 965. `t_org_basedataallocateentry` — t_org_basedataallocateentry(基础资料分配表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键guid | varchar(36) | 36 | ✓ | PK |
| 2 | FALLOCATEID | 分配ID(暂时未用) | varchar(36) | 36 | ✓ |  |
| 3 | FFORMID | 业务对象代码 | varchar(36) | 36 | ✓ |  |
| 4 | FTABLENAME | 表名 | varchar(36) | 36 | ✓ |  |
| 5 | FHEADSOURCEID | 分配源主表记录id | varchar(36) | 36 | ✓ |  |
| 6 | FSOURCEID | 分配前当前表记录id | varchar(36) | 36 | ✓ |  |
| 7 | FDESTID | 分配后当前表记录id | varchar(36) | 36 | ✓ |  |
| 8 | FSOURCEORGID | 分配源组织 | int | - | ✓ |  |
| 9 | FDESTORGID | 分配后组织 | int | - | ✓ |  |
| 10 | FALLOCATORID | 分配人 | int | - | ✓ |  |
| 11 | FALLOCATEDATE | 分配日期 | datetime | - |  |  |

### 966. `t_xt_groupnews` — t_xt_groupnews(讯通轻应用_集团新闻)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBillNO | 单据编号 | nchar(30) | 30 |  |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 5 | FMODIFIERID | 修改人 | int | - |  |  |
| 6 | FCREATORID | 创建人 | int | - |  |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FFORBIDDERID | 作废人 | int | - | ✓ |  |
| 10 | FFORBIDDATE | 作废日期 | datetime | - |  |  |
| 11 | FTITLE | 标题 | nvarchar(80) | 80 |  |  |
| 12 | FCONTENT | 内容 | nvarchar(1000) | 1000 |  |  |
| 13 | FDATETIME | 发表时间 | datetime | - |  |  |
| 14 | FURL | 链接 | nvarchar(300) | 300 |  |  |
| 15 | FIMAGE | 新闻图片 | image | - |  |  |

## 三、本模块外键清单

| 约束名 | 父表 | 父列 | 子表 | 子列 |
|---|---|---|---|---|
| Reference_6 | `t_bf_processtype` | FId | `t_BF_ProcessType_L` | ? |
| 业务流程--配置分录 | `T_BF_PUBLISH` | FID | `T_BF_PUBLISHENTRY` | FID |
| 业务流程配置-多语言 | `T_BF_PUBLISH` | FID | `T_BF_PUBLISH_L` | FID |
| 业务流程版本--检索 | `T_BF_DEFVERSION` | FID | `T_BF_DEFVERSIONLOOKUP` | FID |
| 业务流程定义－版本 | `T_BF_PROCDEF` | FID | `T_BF_DEFVERSION` | FPROCDEFID |
| 业务流程版本--多语言 | `T_BF_DEFVERSION` | FID | `T_BF_DEFVERSION_L` | FID |
| 业务流程定义－多语言 | `T_BF_PROCDEF` | FID | `T_BF_PROCDEF_L` | FID |
| 转换规则--多语言 | `T_META_CONVERTRULE` | FID | `T_META_CONVERTRULE_L` | FID |
| Reference_32 | `T_BF_WRITEBACKRULE` | FID | `T_BF_WRITEBACKRULECUST` | FId |
| 反写规则--多语言 | `T_BF_WRITEBACKRULE` | FID | `T_BF_WRITEBACKRULE_L` | FID |
| 业务流程--从表 | `T_BF_INSTANCE` | FInstanceId | `T_BF_INSTANCEENTRY` | FInstanceId |
| Reference_15 | `T_BF_INSTANCEENTRY` | FRouteId | `T_BF_INSTANCEAMOUNT` | FRouteId |
| Reference_16 | `T_BF_INSTANCEENTRYHIS` | FRouteId | `T_BF_INSTANCEAMOUNTHIS` | FRouteId |
| 业务流程--从表 | `T_BF_INSTANCEHIS` | FInstanceId | `T_BF_INSTANCEENTRYHIS` | FInstanceId |
| Reference_28 | `T_MDL_FUNCINTERFACE` | FFuncId | `T_MDL_FUNCINTERFACE_L` | FFuncId |
| 图片资源引用目录 | `T_MDL_IMAGECATEGORY` | FID | `T_MDL_IMAGERESOURCE` | FCATEGORYID |
| 可选表单函数多语言 | `T_MDL_FORMFUNCTION` | FID | `T_MDL_FORMFUNCTION_L` | FID |
| 图片目录多语言 | `T_MDL_IMAGECATEGORY` | FID | `T_MDL_IMAGECATEGORY_L` | FID |
| 图片资源多语言 | `T_MDL_IMAGERESOURCE` | FKEY | `t_mdl_imageresource_l` | FKey |
| 元素分组多语言 | `T_MDL_ELEMENTGROUP` | FID | `T_MDL_ELEMENTGROUP_L` | ? |
| 表单服务参数多语言 | `T_MDL_FORMBUSINESSPARAMS` | FParamID | `t_mdl_formbusinessparams_l` | FParamID |
| 校验规则多语言 | `T_MDL_FORMVALIDATIONTYPE` | FTYPEID | `T_MDL_FORMVALIDATIONTYPE_L` | FTYPEID |
| 领域模型类型多语言 | `T_MDL_DOMAINMODETYPE` | FID | `T_MDL_DOMAINMODETYPE_L` | FID |
| 过滤比较符号集多语言 | `T_MDL_FILTERCONDITION` | FID | `t_mdl_filtercondition_l` | FID |
| 引用领域模型 | `T_MDL_DOMAINMODETYPE` | FID | `T_MDL_DOMAINMODELELEMENTMAP` | FID |
| 引用元素分组 | `T_MDL_ELEMENTGROUP` | FID | `T_MDL_DOMAINMODELELEMENTMAP` | FELEMENTGROUPID |
| 引用元素 | `T_MDL_ELEMENTTYPE` | FID | `T_MDL_DOMAINMODELELEMENTMAP` | FELEMENTTYPEID |
| 表单服务引用参数 | `t_mdl_formbusiness` | FActionID | `T_MDL_FORMBUSINESSPARAMS` | FACTIONID |
| 元素多语言 | `T_MDL_ELEMENTTYPE` | FID | `T_MDL_ELEMENTTYPE_L` | FID |
| 元素关联属性 | `T_MDL_DOMAINMODELELEMENTMAP` | FENTRYID | `T_MDL_DOMAINMODELELPROPMAP` | FENTRYID |
| 属性引用分组 | `T_MDL_ELEMENTPROPERTYGROUP` | FID | `T_MDL_ELEMENTPROPERTY` | FPROPERTYGROUPID |
| 属性引用分组 | `T_MDL_ELEMENTPROPERTYGROUP` | FLOCALEID | `T_MDL_ELEMENTPROPERTY` | ? |
| 属性引用数据类型 | `T_MDL_DBTYPE` | FDBTYPEID | `T_MDL_ELEMENTPROPERTY` | FVALUETYPE |
| 元素属性多语言 | `T_MDL_ELEMENTPROPERTY` | FID | `T_MDL_ELEMENTPROPERTY_L` | FID |
| 引用属性 | `T_MDL_ELEMENTPROPERTY` | FID | `T_MDL_DOMAINMODELELPROPMAP` | FELEMENTPROPERTYID |
| 子领域引用领域 | `T_MDL_DOMAINMODETYPE` | FID | `T_MDL_DOMAINMODELSUB` | FID |
| 子领域多语言 | `T_MDL_DOMAINMODELSUB` | FSUBMODELTYPEID | `T_MDL_DOMAINMODELSUB_L` | FSUBMODELTYPEID |
| 可选表单操作多语言 | `T_MDL_FORMOPERATIONTYPE` | FID | `t_mdl_formoperationtype_l` | FID |
| 可选表单服务多语言 | `t_mdl_formbusiness` | FActionID | `t_mdl_formbusiness_l` | FActionID |
| ItemInSamle_REF_Entry | `t_Kds_ItemInSample` | FID | `t_Kds_ItemInSampleEntry` | FID |
| ItemRelationAllocate_REF_Entry | `t_Kds_ItemRelationAllocate` | FId | `t_Kds_ItemRelaAllocateEntry` | FId |
| RptDimension_REF_Entry | `T_KDS_RptDimensionData` | FDimensionKey | `T_KDS_RptDimensionEntry` | FDimensionKey |
| AutoCreateScheme_REF_AB | `T_KDS_AutoCreateSchemeEntry` | FENTRYID | `T_KDS_AutoCreateScheme_AB` | FENTRYID |
| AutoCreateScheme_REF_AO | `T_KDS_AutoCreateSchemeEntry` | FENTRYID | `T_KDS_AutoCreateScheme_AO` | FENTRYID |
| AutoCreateScheme_REF_AS | `T_KDS_AutoCreateSchemeEntry` | FENTRYID | `T_KDS_AutoCreateScheme_AS` | FENTRYID |
| AutoCreateScheme_REF_CY | `T_KDS_AutoCreateSchemeEntry` | FENTRYID | `T_KDS_AutoCreateScheme_CY` | FENTRYID |
| AutoCreateScheme_REF_SR | `T_KDS_AutoCreateSchemeEntry` | FENTRYID | `T_KDS_AutoCreateScheme_SR` | FENTRYID |
| RptDataRule_REF_RoleRuleMapping | `T_KDS_RptDataRule` | FRuleID | `T_KDS_RoleDataRuleMapping` | FRoleID |
| RptDataRule_REF_RptRuleMapping | `T_KDS_RptDataRule` | FRuleID | `T_KDS_RptDataRuleMapping` | FRuleID |
| RptItemRelation_REF_L | `t_kds_RptItemRelation` | FRelationID | `t_kds_RptItemRelation_l` | FRelationId |
| RptUsedFunc_REF_L | `t_Kds_RptUsedFunc` | FId | `t_Kds_RptUsedFunc_l` | FId |
| RptVerifyFunc_REF_L | `t_kds_rptVerifyFunc` | FID | `t_kds_rptVerifyFunc_l` | FID |
| Rpt_REF_L | `t_KDS_Rpt` | FRptID | `t_KDS_Rpt_l` | FRptID |
| RptItemData_REF_Entry | `t_Kds_RptItemData` | FItemDataID | `t_Kds_RptItemDataEntry` | FItemDataID |
| AutoCreateScheme_REF_L | `T_KDS_AutoCreateScheme` | FID | `T_KDS_AutoCreateScheme_L` | FID |
| AutoCreateScheme_REF_SchemeEntry | `T_KDS_AutoCreateScheme` | FID | `T_KDS_AutoCreateSchemeEntry` | FID |
| RptDataRule_REF_L | `T_KDS_RptDataRule` | FRuleID | `T_KDS_RptDataRule_L` | FRuleID |
| 方案编码多语言 | `T_BOS_CHARTSCHEME` | FID | `T_BOS_CHARTSCHEME_L` | FID |
| Reference_63 | `t_wf_ServiceGroup` | FGroupID | `t_WF_BusinessService` | FGROUPNO |
| Reference_49 | `t_wf_prclaunchconfig` | ftmpdetailid | `t_WF_PrcCustomizedConfig` | ? |
| Reference_46 | `t_wf_templatetype` | fid | `t_wf_templatetype_l` | fid |
| Reference_43 | `t_wf_prclaunchconfig` | ftmpdetailid | `t_wf_prclaunchconfig_l` | ftmpdetailid |
| Reference_67 | `T_WF_TESTACTINST` | FACTINSTID | `T_WF_TESTACTIONEVENTLOG` | FACTINSTID |
| Reference_57 | `T_WF_ACTINST` | FACTINSTID | `T_WF_ACTIONEVENTLOG` | FACTINSTID |
| Reference_57 | `T_WF_ACTINSTHIS` | FACTINSTID | `T_WF_ACTIONEVENTLOGHIS` | FACTINSTID |
| Reference_7 | `t_WF_PrcCustomizedConfig` | FTmpVerDetailID | `t_wf_ActivityConfig` | ? |
| Reference_64 | `t_wf_ServiceGroup` | FGroupID | `t_wf_ServiceGroup_L` | FGroupID |
| Reference_62 | `t_WF_BusinessService` | FID | `t_WF_BusinessService_L` | FID |
| 工作流版本－多语言 | `T_WF_DEFVERSION` | FVERSIONID | `T_WF_DEFVERSION_L` | FVERSIONID |
| Reference_66 | `T_WF_TESTACTINST` | FACTINSTID | `T_WF_TESTACTINST_L` | FACTINSTID |
| Reference_56 | `T_WF_ACTINSTHIS` | FACTINSTID | `T_WF_ACTINSTHIS_L` | FACTINSTID |
| Reference_56 | `T_WF_ACTINST` | FACTINSTID | `T_WF_ACTINST_L` | FACTINSTID |
| REFERENCE_12 | `T_BAS_SCHEDULETYPE` | FSCHEDULETYPEID | `T_BAS_SCHEDULETYPE_L` | FSCHEDULETYPEID |
| Reference_19 | `T_WF_ASSIGN` | FASSIGNID | `T_WF_ASSIGN_L` | FASSIGNID |
| Reference_30 | `T_WF_PROCESSTYPE` | FID | `T_WF_PROCESSTYPE_L` | FID |
| Reference_23 | `T_WF_APPROVALITEM` | FAPPROVALITEMID | `T_WF_APPROVALITEM_L` | FAPPROVALITEMID |
| 工作流定义－版本 | `T_WF_PROCDEF` | FPROCDEFID | `T_WF_DEFVERSION` | FPROCDEFID |
| 工作流定义－多语言 | `T_WF_PROCDEF` | FPROCDEFID | `T_WF_PROCDEF_L` | FPROCDEFID |
| Reference_77 | `T_WF_APPROVALITEM` | FAPPROVALITEMID | `T_WF_PASSROUND` | FApprovalItemId |
| Reference_78 | `T_WF_PASSROUND` | FPassRoundId | `T_WF_PASSROUNDENTRY` | FPassRoundId |
| Reference_14 | `T_WF_PROCINSTHIS` | FPROCINSTID | `T_WF_ACTINSTHIS` | FPROCINSTID |
| 流程定义版本－流程实例 | `T_WF_DEFVERSION` | FVERSIONID | `T_WF_PROCINST` | FVERSIONID |
| Reference_14 | `T_WF_PROCINST` | FPROCINSTID | `T_WF_ACTINST` | FPROCINSTID |
| Reference_65 | `T_WF_TESTPROCINST` | FPROCINSTID | `T_WF_TESTACTINST` | FPROCINSTID |
| Reference_68 | `T_WF_TESTCASE` | FTestCaseId | `T_WF_TESTPROCINST` | FTestCaseId |
| Reference_79 | `T_WF_PASSROUNDENTRY` | FRouteId | `T_WF_PASSROUNDMSG` | FRouteId |
| Reference_50 | `t_wf_template` | ftmpid | `t_wf_Draft` | ? |
| Reference_51 | `t_wf_template` | ftmpid | `t_wf_MyFaverProcess` | ? |
| Reference_45 | `t_wf_templatetype` | fid | `t_wf_template` | ftemplatetype |
| Reference_48 | `t_wf_template` | ftmpid | `t_wf_template_tvrelation` | ftmpid |
| Reference_44 | `t_wf_template` | ftmpid | `t_wf_prclaunchconfig` | ftmpid |
| Reference_47 | `t_wf_template` | ftmpid | `t_wf_template_l` | ftmpid |
| Reference_53 | `t_wf_template` | ftmpid | `T_WF_TEMPLATEUSER` | FTmpId |
| Reference_55 | `t_wf_template` | ftmpid | `T_WF_TEMPLATEORG` | FTmpId |
| Reference_59 | `t_wf_template` | ftmpid | `T_WF_TEMPLATEPOST` | FTmpId |
| Reference_60 | `t_wf_template` | ftmpid | `T_WF_TEMPLATEDEPARTMENT` | FTmpId |
| Reference_61 | `t_wf_template` | ftmpid | `T_WF_TEMPLATESTAFF` | FTmpId |
| Reference_58 | `t_wf_template` | ftmpid | `T_WF_TEMPLATEROLE` | FTmpId |
| Reference_23 | `T_WF_APPROVALITEMHIS` | FAPPROVALITEMID | `T_WF_APPROVALITEMHIS_L` | FAPPROVALITEMID |
| Reference_19 | `T_WF_ASSIGNHIS` | FASSIGNID | `T_WF_ASSIGNHIS_L` | FASSIGNID |
| Reference_24 | `T_WF_APPROVALASSIGNHIS` | FAPPROVALASSIGNID | `T_WF_APPROVALASSIGNHIS_L` | FAPPROVALASSIGNID |
| 待办任务－待办任务处理明细 | `T_WF_APPROVALASSIGNHIS` | FAPPROVALASSIGNID | `T_WF_APPROVALITEMHIS` | FAPPROVALASSIGNID |
| REFERENCE_7 | `T_WF_ASSIGNHIS` | FASSIGNID | `T_WF_APPROVALASSIGNHIS` | FASSIGNID |
| Reference_76 | `t_wf_ParticipantType` | FId | `T_WF_PARTICIPANTTYPE_L` | FID |
| REFERENCE_7 | `T_WF_ASSIGN` | FASSIGNID | `T_WF_APPROVALASSIGN` | FASSIGNID |
| Reference_24 | `T_WF_APPROVALASSIGN` | FAPPROVALASSIGNID | `T_WF_APPROVALASSIGN_L` | FAPPROVALASSIGNID |
| 待办任务－待办任务处理明细 | `T_WF_APPROVALASSIGN` | FAPPROVALASSIGNID | `T_WF_APPROVALITEM` | FAPPROVALASSIGNID |
| 执行计划类型－执行计划 | `T_BAS_SCHEDULETYPE` | FSCHEDULETYPEID | `T_BAS_SCHEDULEINFO` | FSCHEDULETYPEID |
| 待办任务－待办任务接收人 | `T_WF_ASSIGNHIS` | FASSIGNID | `T_WF_RECEIVERHIS` | FASSIGNID |
| 待办任务－待办任务接收人 | `T_WF_ASSIGN` | FASSIGNID | `T_WF_RECEIVER` | FASSIGNID |
| Reference_75 | `T_WF_RECEIVER` | FID | `T_WF_RECEIVERPOST` | FID |
| Reference_54 | `T_WF_MultiApprovalDesc` | FFormId | `T_WF_MultiApprovalDesc_L` | FFormId |
| Reference_83 | `T_WF_AddsignDef` | FAddsignDefId | `T_WF_ASSIGN` | ? |
| Reference_84 | `T_WF_ASSIGN` | FASSIGNID | `T_WF_AddsignDef` | FAssignId |
| Reference_85 | `T_WF_RECEIVER` | FID | `T_WF_AddsignAssign` | FCreatorReceiverPid |
| Reference_86 | `T_WF_ASSIGN` | FASSIGNID | `T_WF_AddsignAssign` | FAssignId |
| Reference_87 | `T_WF_AddsignAssign` | FAddsignAssignId | `T_WF_AddsignReceiver` | FAddsignAssignId |
| Reference_88 | `T_WF_ASSIGN` | FASSIGNID | `T_WF_AddsignReceiver` | FAssignId |
| Reference_90 | `T_WF_APPROVALITEM` | FAPPROVALITEMID | `T_WF_AddsignReceiver` | FApprovalItemId |
| Reference_89 | `T_WF_RECEIVER` | FID | `T_WF_AddsignReceiver` | FAssignReceiverPid |
| Reference_91 | `T_WF_RECEIVERHIS` | FID | `T_WF_ENTRUSTRECEIVERHIS` | FID |
| Reference_92 | `T_WF_RECEIVER` | FID | `T_WF_ENTRUSTRECEIVER` | FID |
| Reference_104 | `T_WF_ConditionType` | FID | `T_WF_ConditionType_L` | FID |
| Reference_104 | `T_WF_OpinionInfo` | FID | `T_WF_OpinionInfo_L` | FID |
| Reference_104 | `T_WF_CALENDAR` | FID | `T_WF_CALENDAR_L` | FID |
| Reference_110 | `T_WF_CALENDAR` | FID | `T_WF_CALENDARMAP` | FID |
| Reference_111 | `T_WF_CALENDAR` | FID | `T_WF_CALENDARDATA` | FID |
| Reference_27 | `T_META_TRACKERBILLTABLE` | FTABLEID | `T_META_WRITEBACKFIELD` | FTABLEID |
| 枚举类型包含项 | `T_META_FORMENUM` | FID | `T_META_FORMENUMITEM` | FID |
| 枚举包括枚举项 | `T_META_FORMENUM` | FID | `T_META_FORMENUMITEM` | FID |
| 枚举类型多语言 | `T_META_FORMENUM` | FID | `T_META_FORMENUM_L` | FID |
| 功能参数被菜单调用 | `T_META_FUNCDETAIL` | FID | `T_META_MENUFUNC` | FFUNCID |
| 单据转换查询接口 | `T_META_OBJECTTYPE` | FID | `T_META_CONVERTLOOKUP` | FFLOWID |
| 基础资料引用业务对象 | `T_META_OBJECTTYPE` | FID | `T_META_LOOKUPCLASS` | FFORMID |
| Reference_17 | `T_META_NEEDTYPEBILL` | FBILLFORMID | `T_META_NEEDTYPEBILL_L` | FBILLFORMID |
| Reference_18 | `T_META_NEEDTYPEBILL` | FBILLFORMID | `T_META_NEEDTYPEBILL_L` | FBILLFORMID |
| Reference_19 | `T_META_NEEDTYPEBILL` | FBILLFORMID | `T_META_NEEDTYPEBILL_L` | FBILLFORMID |
| Reference_20 | `T_META_NEEDTYPEBILL` | FBILLFORMID | `T_META_NEEDTYPEBILL_L` | FBILLFORMID |
| 子系统分组多语言 | `T_META_TOPCLASS` | FTOPCLASSID | `T_META_TOPCLASS_L` | FTOPCLASSID |
| Reference_25 | `T_META_BASEDATAFLEXTYPE` | fbasedatatypeid | `T_META_BASEDATAFLEXTYPE_L` | fbasedatatypeid |
| 子系统多语言 | `T_META_SUBSYSTEM` | FID | `T_META_SUBSYSTEM_L` | FID |
| 子系统分组包含子系统 | `T_META_TOPCLASS` | FTOPCLASSID | `T_META_SUBSYSTEM` | FTOPCLASSID |
| Reference_26 | `T_META_BASEDATATYPE` | FBASEDATATYPEID | `t_meta_basedatatype_l` | FBASEDATATYPEID |
| Reference_27 | `T_META_BASEDATATYPE` | FBASEDATATYPEID | `t_meta_basedatatype_l` | FBASEDATATYPEID |
| 基础资料类型多语言2 | `T_META_BASEDATATYPE` | FBASEDATATYPEID | `t_meta_basedatatype_l` | FBASEDATATYPEID |
| 基础资料类型多语言 | `T_META_BASEDATATYPE` | FBASEDATATYPEID | `t_meta_basedatatype_l` | FBASEDATATYPEID |
| 视图多语言 | `T_META_OBJECTTYPEVIEW` | FID | `T_META_OBJECTTYPEVIEW_L` | FID |
| 业务对象多视图 | `T_META_OBJECTTYPE` | FID | `T_META_OBJECTTYPEVIEW` | FDEPENDENCYOBJECTID |
| 枚举项多语言 | `T_META_FORMENUMITEM` | FENUMID | `T_META_FORMENUMITEM_L` | FENUMID |
| 子系统包含模块 | `T_META_SUBSYSTEM` | FID | `T_META_CONSOLESUBFUNC` | FSUBSYSTEMID |
| 模块菜单多语言 | `T_META_CONSOLESUBFUNC` | FSUBFUNCID | `T_META_CONSOLESUBFUNC_L` | FSUBFUNCID |
| Reference_29 | `T_META_OBJECTTYPE` | FID | `T_META_OBJECTFUNCINTERFACE` | FId |
| 套打扩展表 | `T_META_OBJECTTYPE` | FID | `T_META_NOTEPRINTEXTEND` | FID |
| 业务对象多语言 | `T_META_OBJECTTYPE` | FID | `T_META_OBJECTTYPE_L` | FID |
| 菜单的调用功能参数 | `T_META_CONSOLEDETAIL` | FDETAILFUNCID | `T_META_MENUFUNC` | FMENUID |
| 模块菜单包括明细功能 | `T_META_CONSOLESUBFUNC` | FSUBFUNCID | `T_META_CONSOLEDETAIL` | FSUBFUNCID |
| 明细菜单多语言 | `T_META_CONSOLEDETAIL` | FDETAILFUNCID | `T_META_CONSOLEDETAIL_L` | FDETAILFUNCID |
| Reference_37 | `T_Meta_StorageService` | FID | `T_Meta_StorageService_L` | FID |
| Reference_113 | `T_META_OBJECTTYPE` | FID | `T_META_OBJECTTYPE_E` | FID |
| 角色隶属于用户-组织 | `T_SEC_USERORG` | FENTITYID | `T_SEC_USERROLEMAP` | FENTITYID |
| 功能权限对象多语言 | `T_SEC_PERMISSIONOBJECT` | fitemid | `T_SEC_PERMISSIONOBJECT_L` | fitemid |
| 包含权限项 | `T_SEC_PERMISSIONOBJECT` | fitemid | `T_SEC_PERMISSIONITEM` | ? |
| Reference_21 | `T_SEC_USERGROUP` | FID | `T_SEC_USERGROUP_L` | fid |
| 功能权限项多语言 | `T_SEC_PERMISSIONITEM` | FITEMID | `T_SEC_PERMISSIONITEM_L` | FITEMID |
| 时效规则多语言 | `T_SEC_TIMELIMITRULE` | FRULEID | `T_SEC_TIMELIMITRULE_L` | FRULEID |
| 时效规则应用 | `T_SEC_TIMELIMITRULE` | FRULEID | `T_SEC_TIMELIMITRULEAPPLY` | FRULEID |
| 引用权限项 | `T_SEC_PERMISSIONITEM` | FITEMID | `T_SEC_FUNCPERMISSION` | FITEMID |
| 引用功能权限 | `T_SEC_PERMISSIONOBJECT` | fitemid | `T_SEC_FUNCPERMISSION` | ? |
| 角色对应多组织 | `T_SEC_ROLE` | FROLEID | `T_SEC_ROLEORG` | FROLEID |
| 角色包含用户 | `T_SEC_ROLE` | FROLEID | `T_SEC_USERROLEMAP` | FROLEID |
| 角色的字段权限信息 | `T_SEC_FIELDPERMISSION` | fitemid | `T_SEC_ROLE` | ? |
| 字段授权信息属于哪个角色 | `T_SEC_ROLE` | FROLEID | `T_SEC_FIELDPERMISSION` | FROLEID |
| Reference_22 | `T_SEC_ROLE` | FROLEID | `T_SEC_ROLE_L` | froleid |
| 角色授予功能权限 | `T_SEC_ROLE` | FROLEID | `T_SEC_FUNCPERMISSION` | FROLEID |
| 用户对应多组织 | `T_SEC_USER` | FUSERID | `T_SEC_USERORG` | FUSERID |
| 用户时效应用 | `T_SEC_USER` | FUSERID | `T_SEC_TIMELIMITRULEAPPLY` | FUSERID |
| 用户历史密码记录 | `T_SEC_USER` | FUSERID | `T_SEC_PASSWORDHISTORY` | FUSERID |
| 用户引用分组 | `T_SEC_USERGROUP` | FID | `T_SEC_USER` | FPRIMARYGROUP |
| Reference_SEC_GRUOPDETAIL_FID | `T_SEC_DATARULEGROUPDATA` | FID | `T_SEC_DATARULEGROUPDETAIL` | FGROUPID |
| 明细菜单多语言 | `T_BAS_MOBILECONSOLE` | FID | `T_BAS_MOBILECONSOLE_L` | FID |
| Reference_5 | `T_BAS_MOBILECONSOLE` | FID | `t_bas_MobileUserFunction` | FFUNCTIONID |
| Reference_33 | `T_MOB_CHARTDATA_TEST` | FID | `T_MOB_CHARTDATAENTRY_TEST` | ? |
| Reference_34 | `T_MOB_TmpType` | FID | `T_MOB_TmpList` | FTMPTYPEID |
| 模板分组内码 | `T_MOB_TmpType` | FID | `T_MOB_TmpType_L` | FID |
| 向导模板关系 | `T_MOB_TmpList` | FID | `T_MOB_TmpList_L` | FID |
| Reference_9 | `T_BAS_MOBILECONFIGENTRY` | FENTRYID | `T_BAS_MOBILECONFIGENTRY_L` | FENTRYID |
| 微信企业号与管理组关联关系 | `T_BAS_WXOFFICIALACC` | FID | `T_BAS_WXOFFICIALCORP` | FENTRYID |
| Reference_2 | `T_BAS_MOBILEFORMCONFIG` | FID | `T_BAS_MOBILEFORMCONFIG_L` | FID |
| FK_WXAGENT_JOIN_WXCROP | `T_BAS_WXOFFICIALAGENT` | FENTRYID | `T_BAS_WXOFFICIALCORP` | FENTRYID |
| JOIN | `T_BAS_WXOFFICIALACC` | FID | `T_BAS_WXOFFICIALAGENT` | FID |
| Reference_35 | `T_MOB_MSGREGISTER` | FID | `T_MOB_MSGINFO` | FAPP |
| Reference_36 | `T_MOB_MSGAPP` | FID | `T_MOB_MSGINFO` | FENTERPRISE |
| Reference_122 | `T_BAS_MOBILECONFIGMULTENTRY` | FENTRYID | `T_BAS_MOBILECONFIGMULTDETAIL` | FENTRYID |
| Reference_118 | `T_BAS_MOBILEFORMCONFIG` | FID | `T_BAS_MOBILECONFIGMULTENTRY` | FID |
| Reference_114 | `T_BAS_MOBILECONFIGEXTOP` | FENTRYID | `T_BAS_MOBILECONFIGEXTOP_L` | FENTRYID |
| Reference_115 | `T_BAS_MOBILEFORMCONFIG` | FID | `T_BAS_MOBILECONFIGEXTOP` | FID |
| Reference_129 | `T_MOB_DDCorpInfo` | FID | `T_MOB_DDAppInfo` | FID |
| Reference_136 | `T_MOB_IntegrationInfo` | FCorpID | `T_MOB_IntegrationAppInfo` | FID |
| Reference_130 | `T_MOB_CloudLightApp` | FID | `T_MOB_CloudLightApp_L` | ? |
| 组织业务关系 | `T_ORG_BRTYPE` | FBRTYPEID | `T_ORG_BIZRELATION` | FBRTYPEID |
| 组织隶属关系多语言 | `T_ORG_AFFILIATION` | FAFFILIATIONID | `t_org_affiliation_l` | FAFFILIATIONID |
| 组织形态多语言 | `T_ORG_ORGBODYFORM` | FORGFORMID | `T_ORG_ORGBODYFORM_L` | FORGFORMID |
| 组织职能多语言 | `T_ORG_ORGFUNC` | FORGFUNCID | `t_org_orgfunc_l` | FORGFUNCID |
| 组织业务关系多语言 | `T_ORG_BRTYPE` | FBRTYPEID | `T_ORG_BRTYPE_L` | FBRTYPEID |
| 组织业务关系 | `T_ORG_BIZRELATION` | FBIZRELATIONID | `T_ORG_BIZRELATIONENTRY` | FBIZRELATIONID |
| 组织隶属关系明细 | `T_ORG_AFFILIATION` | FAFFILIATIONID | `t_org_affiliationentry` | FAFFILIATIONID |
| 会计核算体系下级组织属于会计主体 | `T_ORG_ACCTSYSENTRY` | FENTRYID | `T_ORG_ACCTSYSDETAIL` | FENTRYID |
| 组织隶属关系引用组织 | `t_org_organizations` | FORGID | `T_ORG_AFFILIATION` | FROOTORGID |
| 组织引用组织形态 | `T_ORG_ORGBODYFORM` | FORGFORMID | `t_org_organizations` | FORGFORMID |
| 会计核算体系引用组织 | `t_org_organizations` | FORGID | `T_ORG_ACCTSYSDETAIL` | FSUBORGID |
| 组织机构多语言 | `t_org_organizations` | FORGID | `t_org_organizations_l` | FORGID |
| 基础资料控制策略引用组织 | `t_org_organizations` | FORGID | `T_ORG_BDCTRLPOLICY` | FCREATEORGID |
| 基础控制策略属性定义 | `T_ORG_BDCTRLTORGENTRY` | FTARGETORGENTRYID | `T_ORG_BDCTRLPROPENTRY` | FTARGETORGENTRYID |
| 基础控制策略目的组织 | `T_ORG_BDCTRLPOLICY` | FPOLICYID | `T_ORG_BDCTRLTORGENTRY` | FPOLICYID |
| 会计核算体系多语言 | `T_ORG_ACCOUNTSYSTEM` | FACCTSYSTEMID | `T_ORG_ACCOUNTSYSTEM_L` | FACCTSYSTEMID |
| 会计核算体系会计主体 | `T_ORG_ACCOUNTSYSTEM` | FACCTSYSTEMID | `T_ORG_ACCTSYSENTRY` | FACCTSYSTEMID |
| 网控类型 | `T_BAS_NETWORKCTRLTYPE` | FID | `T_BAS_NETWORKCTRLTYPE_L` | FID |
| Reference_42 | `T_BAS_FUNCTIONGROUP` | FID | `T_BAS_FUNCTIONGROUP_L` | FID |
| 网控对象 | `T_BAS_NETWORKCTRLOBJECT` | FID | `T_BAS_NETWORKCTRLOBJECT_L` | FID |
| Reference_54 | `T_BAS_FUNCTION` | FID | `T_BAS_FUNCTION_L` | FID |
| Reference_119 | `T_BAS_FLEXVALUESET` | FID | `T_BAS_FLEXVALUESETENTRY` | FID |
| Reference_10 | `T_BAS_BILLTYPEFLDCTL` | FENTRYID | `T_BAS_BILLTYPEFLDCTL_L` | FENTRYID |
| Reference_120 | `T_BD_AUXPTYVALCOMENTRY` | FID | `T_BD_AUXPTYVALUEENTITY` | FAUXPTYVALUEID |
| Reference_109 | `T_BD_AUXPTYVALUEENTITY` | FENTRYID | `T_BD_AUXPTYVALUEENTITY_L` | FENTRYID |
| FK_bd_flexvaluesentry_l | `T_BAS_FLEXVALUESENTRY` | fentryid | `T_BAS_FLEXVALUESENTRY_L` | fentryid |
| reference_3 | `T_BAS_BILLCODERULE` | FRULEID | `T_BAS_BILLCODERULE_L` | FRULEID |
| Reference_8 | `T_BAS_BILLCODERULE` | FRULEID | `T_BAS_BILLCODES` | FRULEID |
| Reference_31 | `T_BAS_CLOUDAPPITEM` | FNUMBER | `T_BAS_CLOUDAPPITEM_L` | FID |
| FK_BD_FLEXVALUES_L | `T_BAS_FLEXVALUES` | fid | `T_BAS_FLEXVALUES_L` | fid |
| 核算项目多语言 | `T_BAS_ITEM` | FITEMID | `T_BAS_ITEM_L` | FITEMID |
| Reference_132 | `T_BAS_FLEX` | FID | `T_BAS_FLEXCOMBINATION` | FFLEXID |
| FK_BD_FLEXVALUESENTRY | `T_BAS_FLEXVALUES` | fid | `T_BAS_FLEXVALUESENTRY` | fid |
| Reference_101 | `T_BD_FLEXAUXPROPERTY_L` | FID | `T_BD_FLEXAUXPROPERTY` | FID |
| Reference_102 | `T_BD_FLEXAUXPROPERTYENTITY` | FID | `T_BD_FLEXAUXPROPERTY` | FID |
| Reference_95 | `T_BD_AUXPTYVALUE` | FAUXPTYVALUEID | `T_BD_AUXPTYVALUEENTITY` | FAUXPTYVALUEID |
| Reference_96 | `T_BD_FLEXAUXPROPERTY` | FID | `T_BD_AUXPTYVALUE` | FMATERIALAUXPROPERTYID |
| Reference_97 | `T_BD_AUXPTYVALCOM` | FID | `T_BD_AUXPTYVALCOMENTRY` | FID |
| reference_71 | `T_BAS_BILLTYPE` | FBILLTYPEID | `T_BAS_BILLTYPE_L` | FBILLTYPEID |
| reference_73 | `T_BAS_BILLTYPE` | FBILLTYPEID | `T_BAS_BILLTYPEFLDCTL` | FBILLTYPEID |
| reference_11 | `T_BAS_BILLCODERULE` | FRULEID | `T_BAS_BILLTYPE` | FBILLCODERULEID |
| Reference_82 | `T_BAS_MAILSERVER` | FID | `T_BAS_MAILSERVER_L` | FID |
| Reference_80 | `T_BAS_MAILSERVER` | FID | `T_BAS_MAILVIRTUALACCOUNT` | FMailServer |
| Reference_81 | `T_BAS_MAILVIRTUALACCOUNT` | FID | `T_BAS_MAILSENDACCOUNT` | FWFSendAccount |
| Reference_52 | `T_BAS_ATTACHMENT` | FID | `T_BAS_ATTACHMENT_L` | FID |
| Reference_41 | `T_BAS_TAXDETAILTEMPLATE` | FID | `T_BAS_TAXDETAILTEMPLATE_L` | FID |
| Reference_13 | `T_BAS_DATASQLCONFIG` | FID | `T_BAS_DATASQLCONFIGENTRY` | FID |
| reference_4 | `T_BAS_BILLCODERULE` | FRULEID | `T_BAS_BILLCODERULEENTRY` | FRULEID |
| reference_55 | `T_BD_FLEXITEMGROUP` | FID | `T_BD_FLEXITEMGROUP_L` | ? |
| reference_60 | `T_BD_FLEXITEMGROUP` | FID | `T_BD_FLEXITEMGROUP_L` | ? |
| reference_54 | `T_BD_FLEXITEMGROUP` | FID | `T_BD_FLEXITEMGRPENTRY` | ? |
| reference_59 | `T_BD_FLEXITEMGROUP` | FID | `T_BD_FLEXITEMGRPENTRY` | ? |
| 主从关系一对多 | `T_BD_FLEXITEMGROUP` | FID | `T_BD_FLEXITEMGRPENTRY` | FID |
| Reference_133 | `T_BAS_FLEXCOMBINATION` | FID | `T_BAS_FLEXCOMBINATIONDETAIL` | FID |
| Reference_134 | `T_BAS_FLEXVALUESET` | FID | `T_BAS_FLEXCOMBINATIONDETAIL` | FVALUESETID |
| Reference_72 | `T_BAS_WARNCYCLE` | FWARNCYCLEID | `T_BAS_WARNCYCLEWEEKENTRY` | FWARNCYCLEID |
| Reference_74 | `T_BAS_WARNCYCLE` | FWARNCYCLEID | `T_BAS_WARNCYCLEMONTHENTRY` | FWARNCYCLEID |
| Reference_69 | `T_BAS_WARNCYCLEDAILYENTRY` | FDAILYID | `T_BAS_WARNCYCLE` | ? |
| Reference_70 | `T_BAS_WARNCYCLE` | FWARNCYCLEID | `T_BAS_WARNCYCLEDAILYENTRY` | FWARNCYCLEID |
| Reference_PProgram_DTak | `T_BAS_PERFORMANCEPROGRAM` | FID | `T_BAS_DETECTIONTASK` | FPROGRAMID |
| Reference_PProgramDetial | `T_BAS_PERFORMANCEPROGRAM` | FID | `T_BAS_PERFORMANCEDETAIL` | FPROGRAMID |
| Reference_Program_DetectionItem | `T_BAS_DETECTIONITM` | FID | `T_BAS_PERFORMANCEDETAIL` | FDETECTIONID |
| Reference_DetectionItem | `T_BAS_DETECTIONITM` | FID | `T_BAS_DETECTIONITM_L` | FID |
| Reference_39 | `T_BAS_BILLGLOBALPARAMETER` | FID | `T_BAS_BILLGLOBALPARAMFIELD` | FID |
| Reference_40 | `T_BAS_BILLGLOBALPARAMETER` | FID | `T_BAS_BILLGLOBALPARAMSEARCH` | FID |
| Reference_DTask_TableIndex | `T_BAS_DETECTIONTASK` | FID | `T_BAS_TABLEINDEXPERCENT` | ? |
| Reference_DTask_DataBaseDiskUsing | `T_BAS_DETECTIONTASK` | FID | `T_BAS_DATABASEDISKUSING` | FDETECTIONTASKID |
| Reference_DTask_TempTableInfo | `T_BAS_DETECTIONTASK` | FID | `T_BAS_TEMPTABLEINFOSTATISTICS` | FDETECTIONTASKID |
| Reference_DTask_SqlAvgTime | `T_BAS_DETECTIONTASK` | FID | `T_BAS_SQLAVGCPUTIME` | FDETECTIONTASKID |
| Reference_DTask_SqlTotalTime | `T_BAS_DETECTIONTASK` | FID | `T_BAS_SQLTOTALCPUTIME` | FDETECTIONTASKID |
| Reference_DTask_SqlAvgIOStatus | `T_BAS_DETECTIONTASK` | FID | `T_BAS_SQLAVGIOSTATUS` | FDETECTIONTASKID |
| Reference_DTask_SqlIOStatus | `T_BAS_DETECTIONTASK` | FID | `T_BAS_SQLIOSTATUS` | FDETECTIONTASKID |
| Reference_DTask_TABLEDISKSPACEU | `T_BAS_DETECTIONTASK` | FID | `T_BAS_TABLEDISKSPACEUSING` | FDETECTIONTASKID |
| Reference_T_BAS_WARNAPPSETTING | `T_BAS_WARNAPPSETTING` | FID | `T_BAS_WARNAPPSETTING_L` | FID |
| Reference_T_BAS_WARNAPPSETTING_FIELD | `T_BAS_WARNAPPSETTING` | FID | `T_BAS_WARNAPPSETTINGFIELD` | FLAPPSETID |
| Reference_T_BAS_WARNAPPSETTINGDETIAL | `T_BAS_WARNAPPSETTING` | FID | `T_BAS_WARNAPPSETTINGDETIAL` | ? |
| Reference_T_BAS_WARNAPPSETTINGSTYLE | `T_BAS_WARNAPPSETTING` | FID | `T_BAS_WRAPPSETDETIALSTYLE` | FLAPPSETID |
| Reference_T_BAS_WARNLIGHTAPPSUMMARYUSER | `T_BAS_WARNLIGHTAPPSUMMARY` | FID | `T_BAS_WARNUSERSUMMARY` | FSUMMARYID |
| Reference_T_BAS_WARNLIGHTAPPSUMMARYGROUP | `T_BAS_WARNLIGHTAPPSUMMARY` | FID | `T_BAS_WARNLIGHTAPPMSGGROUP` | FSUMMARYID |
| Reference_T_BAS_WARNLIGHTAPPMSG | `T_BAS_WARNLIGHTAPPSUMMARY` | FID | `T_BAS_WARNLIGHTAPPMSG` | FSUMMARYID |
| Reference_T_BAS_WARNAPPMSGSUMMARY | `T_BAS_WARNLIGHTAPPSUMMARY` | FID | `T_BAS_WARNAPPMSGSUMMARY` | FSUMMARYID |
| 主从关系一对多(接收范围) | `T_BAS_INFORECIPIENT` | FID | `T_BAS_INFORECEIVER` | FID |
| 主从关系一对多(据收范围) | `T_BAS_INFORECIPIENT` | FID | `T_BAS_INFOREJECTER` | FID |
| Reference_92 | `T_ASC_DistPolicy` | FId | `T_ASC_DistPolicy_L` | FId |
| Reference_93 | `T_ASC_DistPolicy` | FId | `T_ASC_DistPolicyObjs` | FId |
| Reference_94 | `T_ASC_DistRule` | FId | `T_ASC_DistRule_L` | FId |
| Reference_98 | `T_ASC_DistRule` | FId | `T_ASC_DistRuleCondition` | FId |
| Reference_99 | `T_ASC_DistRuleCondition` | FEntryId | `T_ASC_DistRuleUser` | FEntryId |
| Reference_104 | `T_ASC_BusEntrust` | FID | `T_ASC_BusEntrust_L` | FID |
| Reference_105 | `T_ASC_BusEntrust` | FID | `T_ASC_BusEntrustEntry` | FId |
| Reference_106 | `t_ASC_DistLog` | FId | `t_ASC_DistLogAssign` | FId |
| Reference_107 | `T_ASC_DistRuleCondition` | FEntryId | `T_ASC_DistRuleCondition_L` | FEntryId |
| Reference_104 | `T_ASC_ScanPoint` | FID | `T_ASC_ScanPoint_L` | FID |
| Reference_112 | `T_ASC_ScanPoint` | FID | `T_ASC_SCANPOINTORG` | FID |
| Reference_1 | `T_ASC_Assign` | FASCAssignId | `T_ASC_Receiver` | FASCAssignId |
| Reference_38 | `T_ASC_Assign` | FASCAssignId | `T_ASC_AssignFreeze` | FASCAssignId |
| Reference_108 | `T_ASC_ProcInst` | FASCProcInstId | `T_ASC_ActInst` | FASCProcInstId |
| Reference_100 | `T_ASC_AssignHis` | FASCAssignId | `T_ASC_ReceiverHis` | FASCAssignId |
| Reference_103 | `T_ASC_AssignHis` | FASCAssignId | `T_ASC_AssignFreezeHis` | FASCAssignId |
