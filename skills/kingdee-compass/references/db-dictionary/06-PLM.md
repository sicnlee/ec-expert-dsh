# 分类 06：PLM

> 表数 **261** ｜ 字段总数 **1889** ｜ 本模块外键 **0** ｜ 索引：`00-总览与索引.md`
> 定位：产品生命周期管理

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `T_PLM_CAD_CLIENTMEMORY` | T_PLM_CAD_CLIENTMEMORY(CAD文件夹记忆) | 6 | 0 | 0 | 0 |
| 2 | `T_PLM_CFG_AD_CATEGRYVIEW` | T_PLM_CFG_AD_CATEGRYVIEW(用户自定义视图名称记录表) | 4 | 0 | 0 | 0 |
| 3 | `T_PLM_CFG_AD_CONFIG` | T_PLM_CFG_AD_CONFIG(AD数据同步数据库配置表) | 9 | 0 | 0 | 0 |
| 4 | `T_PLM_CFG_AD_SYNCDATA` | T_PLM_CFG_AD_SYNCDATA(AD数据同步记录表) | 4 | 0 | 0 | 0 |
| 5 | `T_PLM_CFG_AFMATFGCFG` | T_PLM_CFG_AFMATFGCFG(申请单物料字段分组配置表) | 5 | 0 | 0 | 0 |
| 6 | `T_PLM_CFG_AMR_BASE` | T_PLM_CFG_AMR_BASE(自动匹配规则单据头) | 6 | 0 | 0 | 0 |
| 7 | `T_PLM_CFG_AMR_BASE_L` | T_PLM_CFG_AMR_BASE_L(自动匹配规则单据头多语言) | 5 | 0 | 0 | 0 |
| 8 | `T_PLM_CFG_AMR_CONDITION` | T_PLM_CFG_AMR_CONDITION(自动匹配规则单据体) | 9 | 0 | 0 | 0 |
| 9 | `T_PLM_CFG_AMR_DOCTYPE` | T_PLM_CFG_AMR_DOCTYPE(自动匹配规则单据头文档多选表) | 3 | 0 | 0 | 0 |
| 10 | `T_PLM_CFG_AMR_LOG` | T_PLM_CFG_AMR_LOG(自动匹配记录) | 4 | 0 | 0 | 0 |
| 11 | `T_PLM_CFG_AMR_MATTYPE` | T_PLM_CFG_AMR_MATTYPE(自动匹配规则单据头物料多选表) | 3 | 0 | 0 | 0 |
| 12 | `T_PLM_CFG_APFWFGROUP` | T_PLM_CFG_APFWFGROUP(申请单流程节点分组配置表) | 7 | 0 | 0 | 0 |
| 13 | `T_PLM_CFG_APPLYFORMCONFIG` | T_PLM_CFG_APPLYFORMCONFIG(申请单导出字段配置) | 4 | 0 | 0 | 0 |
| 14 | `T_PLM_CFG_APPLYFORMMATGROUP` | T_PLM_CFG_APPLYFORMMATGROUP(申请单物料字段分组) | 4 | 0 | 0 | 0 |
| 15 | `T_PLM_CFG_APPLYFORMMATGROUP_L` | T_PLM_CFG_APPLYFORMMATGROUP_L(申请单物料字段分组多语言) | 4 | 0 | 0 | 0 |
| 16 | `T_PLM_CFG_APPLYMATRELATION` | T_PLM_CFG_APPLYMATRELATION(记录申请单生成的物料) | 4 | 0 | 0 | 0 |
| 17 | `T_PLM_CFG_ASYNC_TASK` | T_PLM_CFG_ASYNC_TASK(PLM异步任务) | 10 | 0 | 0 | 0 |
| 18 | `T_PLM_CFG_AUTHITEM` | T_PLM_CFG_AUTHITEM(授权对象分录) | 4 | 0 | 0 | 0 |
| 19 | `T_PLM_CFG_AUTH_INFOR` | T_PLM_CFG_AUTH_INFOR(授权信息) | 9 | 0 | 0 | 0 |
| 20 | `T_PLM_CFG_AUTH_OBJECT` | T_PLM_CFG_AUTH_OBJECT(授权对象) | 3 | 0 | 0 | 0 |
| 21 | `T_PLM_CFG_BOMCOMPAREPRO` | T_PLM_CFG_BOMCOMPAREPRO(BOM比较属性配置表) | 8 | 0 | 0 | 0 |
| 22 | `T_PLM_CFG_BOMCONVERT` | T_PLM_CFG_BOMCONVERT(BOM发布) | 10 | 0 | 0 | 0 |
| 23 | `T_PLM_CFG_BOM_E` | T_PLM_CFG_BOM_E(bom推送配置字段关联) | 3 | 0 | 0 | 0 |
| 24 | `T_PLM_CFG_BTNOP_REF` | T_PLM_CFG_BTNOP_REF | 5 | 0 | 0 | 0 |
| 25 | `T_PLM_CFG_BUTTON` | T_PLM_CFG_BUTTON(PLM单单据按钮) | 10 | 0 | 0 | 0 |
| 26 | `T_PLM_CFG_CATEGORY` | T_PLM_CFG_CATEGORY(业务类型) | 27 | 0 | 0 | 0 |
| 27 | `T_PLM_CFG_CATEGORYEXTEND` | T_PLM_CFG_CATEGORYEXTEND(扩展字段关系) | 19 | 0 | 0 | 0 |
| 28 | `T_PLM_CFG_CATEGORYEXTEND_L` | T_PLM_CFG_CATEGORYEXTEND_L(扩展业务类型多语言表) | 4 | 0 | 0 | 0 |
| 29 | `T_PLM_CFG_CATEGORYINTEGRITY` | T_PLM_CFG_CATEGORYINTEGRITY(业务类型完整性校验) | 4 | 0 | 0 | 0 |
| 30 | `T_PLM_CFG_CATEGORYRULECFG` | T_PLM_CFG_CATEGORYRULECFG(业务类型规则配置) | 6 | 0 | 0 | 0 |
| 31 | `T_PLM_CFG_CATEGORY_L` | T_PLM_CFG_CATEGORY_L(业务类型多语言) | 4 | 0 | 0 | 0 |
| 32 | `T_PLM_CFG_CATEGORY_OP` | T_PLM_CFG_CATEGORY_OP(业务类型操作) | 9 | 0 | 0 | 0 |
| 33 | `T_PLM_CFG_CATEGORY_OP_L` | T_PLM_CFG_CATEGORY_OP_L(业务类型操作多语言) | 5 | 0 | 0 | 0 |
| 34 | `T_PLM_CFG_CATEGORY_PERM` | T_PLM_CFG_CATEGORY_PERM(业务类型分录) | 5 | 0 | 0 | 0 |
| 35 | `T_PLM_CFG_CATEGORY_RELATION` | T_PLM_CFG_CATEGORY_RELATION(业务类型关系) | 5 | 0 | 0 | 0 |
| 36 | `T_PLM_CFG_CATEGORY_RULE` | T_PLM_CFG_CATEGORY_RULE(业务类型对应编码规则流水更新记录表) | 3 | 0 | 0 | 0 |
| 37 | `T_PLM_CFG_CATEGORY_TEMP` | T_PLM_CFG_CATEGORY_TEMP(业务类型权限缓存表) | 4 | 0 | 0 | 0 |
| 38 | `T_PLM_CFG_CATEG_PREM_REF` | T_PLM_CFG_CATEG_PREM_REF(业务类型权限映射) | 6 | 0 | 0 | 0 |
| 39 | `T_PLM_CFG_CHECK_REC` | T_PLM_CFG_CHECK_REC(检入检出操作记录) | 7 | 0 | 0 | 0 |
| 40 | `T_PLM_CFG_COMPLETENESS_RULE` | T_PLM_CFG_COMPLETENESS_RULE(完整性检查规则) | 9 | 0 | 0 | 0 |
| 41 | `T_PLM_CFG_COMPLETENESS_RULES` | T_PLM_CFG_COMPLETENESS_RULES(完整性检查规则项) | 7 | 0 | 0 | 0 |
| 42 | `T_PLM_CFG_COMPLETE_CHECK` | T_PLM_CFG_COMPLETE_CHECK(完整性检查规则) | 10 | 0 | 0 | 0 |
| 43 | `T_PLM_CFG_COMPLETE_CHECK_L` | T_PLM_CFG_COMPLETE_CHECK_L(完整性检查规则多语言) | 5 | 0 | 0 | 0 |
| 44 | `T_PLM_CFG_CONTROLRULE` | T_PLM_CFG_CONTROLRULE(控制规则项) | 7 | 0 | 0 | 0 |
| 45 | `T_PLM_CFG_CONTROLRULE_L` | T_PLM_CFG_CONTROLRULE_L(控制规则项多语言) | 5 | 0 | 0 | 0 |
| 46 | `T_PLM_CFG_DOCSHARERULE` | T_PLM_CFG_DOCSHARERULE(文档共享集成配置规则表) | 6 | 0 | 0 | 0 |
| 47 | `T_PLM_CFG_DTOEDYNFIELDS` | T_PLM_CFG_DTOEDYNFIELDS(DBom生成EBom界面动态字段配置表) | 3 | 0 | 0 | 0 |
| 48 | `T_PLM_CFG_DTOEFIELDSENTRY` | T_PLM_CFG_DTOEFIELDSENTRY(DBom生成EBom界面动态字段配置分录表) | 5 | 0 | 0 | 0 |
| 49 | `T_PLM_CFG_ERPBOMCONFIG` | T_PLM_CFG_ERPBOMCONFIG(BOM推送规则配置表) | 4 | 0 | 0 | 0 |
| 50 | `T_PLM_CFG_ERPBOMFIELD` | T_PLM_CFG_ERPBOMFIELD(ERPBOM字段) | 19 | 0 | 0 | 0 |
| 51 | `T_PLM_CFG_ERPBOMFIELD_L` | T_PLM_CFG_ERPBOMFIELD_L(ERPBOM字段多语言) | 5 | 0 | 0 | 0 |
| 52 | `T_PLM_CFG_ERPMATFIELD` | T_PLM_CFG_ERPMATFIELD(ERP物料字段) | 19 | 0 | 0 | 0 |
| 53 | `T_PLM_CFG_ERPMATFIELD_L` | T_PLM_CFG_ERPMATFIELD_L(ERP物料字段多语言) | 5 | 0 | 0 | 0 |
| 54 | `T_PLM_CFG_ERPTEMPLATE` | T_PLM_CFG_ERPTEMPLATE(ERP模板对象配置) | 3 | 0 | 0 | 0 |
| 55 | `T_PLM_CFG_FIELD` | T_PLM_CFG_FIELD(字段对象) | 24 | 0 | 0 | 0 |
| 56 | `T_PLM_CFG_FIELDENTRY` | T_PLM_CFG_FIELDENTRY(字段对象从表) | 3 | 0 | 0 | 0 |
| 57 | `T_PLM_CFG_FIELDGROUP` | T_PLM_CFG_FIELDGROUP(字段分组) | 3 | 0 | 0 | 0 |
| 58 | `T_PLM_CFG_FIELDGROUP_L` | T_PLM_CFG_FIELDGROUP_L(字段分组多语言) | 4 | 0 | 0 | 0 |
| 59 | `T_PLM_CFG_FIELD_C` | T_PLM_CFG_FIELD_C(字段配置) | 7 | 0 | 0 | 0 |
| 60 | `T_PLM_CFG_FIELD_E` | T_PLM_CFG_FIELD_E(物料字段配置) | 3 | 0 | 0 | 0 |
| 61 | `T_PLM_CFG_FIELD_EB` | T_PLM_CFG_FIELD_EB(EBOM字段配置) | 3 | 0 | 0 | 0 |
| 62 | `T_PLM_CFG_FIELD_L` | T_PLM_CFG_FIELD_L(字段对象多语言) | 5 | 0 | 0 | 0 |
| 63 | `T_PLM_CFG_FILETYPE` | T_PLM_CFG_FILETYPE(文件类型) | 11 | 0 | 0 | 0 |
| 64 | `T_PLM_CFG_FILETYPEENTRY_0` | T_PLM_CFG_FILETYPEENTRY_0（数据对应关系） | 10 | 0 | 0 | 0 |
| 65 | `T_PLM_CFG_FILETYPEENTRY_0_L` | T_PLM_CFG_FILETYPEENTRY_0_L(文件类型子单据多语言表) | 4 | 0 | 0 | 0 |
| 66 | `T_PLM_CFG_FILETYPEENTRY_1` | T_PLM_CFG_FILETYPEENTRY_1(文件类型扩展名) | 4 | 0 | 0 | 0 |
| 67 | `T_PLM_CFG_FILETYPE_L` | T_PLM_CFG_FILETYPE_L(文件类型多语言) | 4 | 0 | 0 | 0 |
| 68 | `T_PLM_CFG_FOLDER` | T_PLM_CFG_FOLDER(PDM文件夹) | 19 | 0 | 0 | 0 |
| 69 | `T_PLM_CFG_FOLDER_CLUE` | T_PLM_CFG_FOLDER_CLUE（-文件夹线索信息表） | 4 | 0 | 0 | 0 |
| 70 | `T_PLM_CFG_FOLDER_L` | T_PLM_CFG_FOLDER_L(PDM文件夹多语言) | 4 | 0 | 0 | 0 |
| 71 | `T_PLM_CFG_FOLDER_STORE` | T_PLM_CFG_FOLDER_STORE(文件夹存储对象表) | 3 | 0 | 0 | 0 |
| 72 | `T_PLM_CFG_FOLDER_TEMP` | T_PLM_CFG_FOLDER_TEMP(文件夹权限缓存表) | 4 | 0 | 0 | 0 |
| 73 | `T_PLM_CFG_FPS_TASK` | T_PLM_CFG_FPS_TASK(文档转换任务) | 12 | 0 | 0 | 0 |
| 74 | `T_PLM_CFG_GRIDCONFIGFIELD` | T_PLM_CFG_GRIDCONFIGFIELD(客户端列表字段配置) | 4 | 0 | 0 | 0 |
| 75 | `T_PLM_CFG_INHERITCATEGORYEX` | T_PLM_CFG_INHERITCATEGORYEX(子层扩展字段) | 6 | 0 | 0 | 0 |
| 76 | `T_PLM_CFG_INTEGRITYATTRIBUTE` | T_PLM_CFG_INTEGRITYATTRIBUTE(完整性属性项配置) | 4 | 0 | 0 | 0 |
| 77 | `T_PLM_CFG_INTEGRITYENTRY` | T_PLM_CFG_INTEGRITYENTRY(完整性属性项配置子单据) | 12 | 0 | 0 | 0 |
| 78 | `T_PLM_CFG_ITEMSERIALNUMBER` | T_PLM_CFG_ITEMSERIALNUMBER（字段项流水号） | 5 | 0 | 0 | 0 |
| 79 | `T_PLM_CFG_LIFECYCLE` | T_PLM_CFG_LIFECYCLE(生命周期模版) | 8 | 0 | 0 | 0 |
| 80 | `T_PLM_CFG_LIFECYCLEFIELDS` | T_PLM_CFG_LIFECYCLEFIELDS(生命周期字段) | 5 | 0 | 0 | 0 |
| 81 | `T_PLM_CFG_LIFECYCLERULES` | T_PLM_CFG_LIFECYCLERULES(生命周期规则) | 8 | 0 | 0 | 0 |
| 82 | `T_PLM_CFG_LIFECYCLESTAGE` | T_PLM_CFG_LIFECYCLESTAGE(生命周期阶段) | 9 | 0 | 0 | 0 |
| 83 | `T_PLM_CFG_LIFECYCLE_L` | T_PLM_CFG_LIFECYCLE_L(生命周期模版多语言) | 4 | 0 | 0 | 0 |
| 84 | `T_PLM_CFG_LIFESTAGE_OP` | T_PLM_CFG_LIFESTAGE_OP(生命周期阶段操作) | 14 | 0 | 0 | 0 |
| 85 | `T_PLM_CFG_LIFESTAGE_OP_L` | T_PLM_CFG_LIFESTAGE_OP_L(生命周期阶段操作多语言) | 5 | 0 | 0 | 0 |
| 86 | `T_PLM_CFG_LINKOBJECT` | T_PLM_CFG_LINKOBJECT(项目链接对象表) | 7 | 0 | 0 | 0 |
| 87 | `T_PLM_CFG_LISTAUTH_TEMP` | T_PLM_CFG_LISTAUTH_TEMP（列表过滤临时表） | 8 | 0 | 0 | 0 |
| 88 | `T_PLM_CFG_MATERIALAUXPTY` | T_PLM_CFG_MATERIALAUXPTY(辅助属性临时数据) | 3 | 0 | 0 | 0 |
| 89 | `T_PLM_CFG_MATERIALCONVERT` | T_PLM_CFG_MATERIALCONVERT(物料发布) | 9 | 0 | 0 | 0 |
| 90 | `T_PLM_CFG_MATERIALSTATE` | T_PLM_CFG_MATERIALSTATE(物料下推配置状态表) | 3 | 0 | 0 | 0 |
| 91 | `T_PLM_CFG_MATERIAL_E` | T_PLM_CFG_MATERIAL_E(物料下推配置分表) | 3 | 0 | 0 | 0 |
| 92 | `T_PLM_CFG_MATOPT` | T_PLM_CFG_MATOPT(物料优选配置表) | 7 | 0 | 0 | 0 |
| 93 | `T_PLM_CFG_MATUNIQUERULE` | T_PLM_CFG_MATUNIQUERULE(物料唯一性检查规则) | 5 | 0 | 0 | 0 |
| 94 | `T_PLM_CFG_MESSAGECFG` | T_PLM_CFG_MESSAGECFG(消息通知配置) | 7 | 0 | 0 | 0 |
| 95 | `T_PLM_CFG_METAFIELD` | T_PLM_CFG_METAFIELD(参数项配置) | 17 | 0 | 0 | 0 |
| 96 | `T_PLM_CFG_OBJECTORG` | T_PLM_CFG_OBJECTORG(下推单据) | 2 | 0 | 0 | 0 |
| 97 | `T_PLM_CFG_OBJECTORGENTITY` | T_PLM_CFG_OBJECTORGENTITY(下推单据体) | 9 | 0 | 0 | 0 |
| 98 | `T_PLM_CFG_OPERATION` | T_PLM_CFG_OPERATION(操作) | 22 | 0 | 0 | 0 |
| 99 | `T_PLM_CFG_OPERATIONLIST` | T_PLM_CFG_OPERATIONLIST(操作列表) | 7 | 0 | 0 | 0 |
| 100 | `T_PLM_CFG_OPERATIONREC` | T_PLM_CFG_OPERATIONREC(操作记录) | 9 | 0 | 0 | 0 |
| 101 | `T_PLM_CFG_OPERATION_L` | T_PLM_CFG_OPERATION_L(操作多语言) | 8 | 0 | 0 | 0 |
| 102 | `T_PLM_CFG_OPERATION_REF` | T_PLM_CFG_OPERATION_REF(单据操作) | 4 | 0 | 0 | 0 |
| 103 | `T_PLM_CFG_OPPLUGIN` | T_PLM_CFG_OPPLUGIN(操作对象_插件) | 5 | 0 | 0 | 0 |
| 104 | `T_PLM_CFG_OPPLUGINS` | T_PLM_CFG_OPPLUGINS(操作对象_插件分录) | 5 | 0 | 0 | 0 |
| 105 | `T_PLM_CFG_OPTIMIZATIONFIELD` | T_PLM_CFG_OPTIMIZATIONFIELD(优选优选项字段配置) | 6 | 0 | 0 | 0 |
| 106 | `T_PLM_CFG_OP_CATEGORY` | T_PLM_CFG_OP_CATEGORY(业务类型操作相关配置) | 3 | 0 | 0 | 0 |
| 107 | `T_PLM_CFG_PARAMMAPPING` | T_PLM_CFG_PARAMMAPPING(参数映射) | 8 | 0 | 0 | 0 |
| 108 | `T_PLM_CFG_PDMTYPE` | T_PLM_CFG_PDMTYPE(标准类型) | 5 | 0 | 0 | 0 |
| 109 | `T_PLM_CFG_PDMVER_HISTORY` | T_PLM_CFG_PDMVER_HISTORY(版本历史列表) | 9 | 0 | 0 | 0 |
| 110 | `T_PLM_CFG_PERMISSIONITEM` | T_PLM_CFG_PERMISSIONITEM(权限项) | 9 | 0 | 0 | 0 |
| 111 | `T_PLM_CFG_PERM_ENTRY` | T_PLM_CFG_PERM_ENTRY(权限对象分录) | 3 | 0 | 0 | 0 |
| 112 | `T_PLM_CFG_PERM_ITEM` | T_PLM_CFG_PERM_ITEM(权限项) | 4 | 0 | 0 | 0 |
| 113 | `T_PLM_CFG_PERM_ITEM_L` | T_PLM_CFG_PERM_ITEM_L(权限项多语言) | 5 | 0 | 0 | 0 |
| 114 | `T_PLM_CFG_PERM_OBJECT` | T_PLM_CFG_PERM_OBJECT(权限对象) | 4 | 0 | 0 | 0 |
| 115 | `T_PLM_CFG_PERM_OBJECT_L` | T_PLM_CFG_PERM_OBJECT_L(权限对象多语言) | 4 | 0 | 0 | 0 |
| 116 | `T_PLM_CFG_PERSONSETTING` | T_PLM_CFG_PERSONSETTING(个人设置) | 8 | 0 | 0 | 0 |
| 117 | `T_PLM_CFG_PERSONTYPECFG` | T_PLM_CFG_PERSONTYPECFG(个人文件类型设置) | 6 | 0 | 0 | 0 |
| 118 | `T_PLM_CFG_PREORG` | T_PLM_CFG_PREORG(首选组织单据) | 2 | 0 | 0 | 0 |
| 119 | `T_PLM_CFG_PREORGENTITY` | T_PLM_CFG_PREORGENTITY(首选组织单据体) | 5 | 0 | 0 | 0 |
| 120 | `T_PLM_CFG_PRESONALCACHE` | T_PLM_CFG_PRESONALCACHE | 9 | 0 | 0 | 0 |
| 121 | `T_PLM_CFG_PROPERTYEFIELD` | T_PLM_CFG_PROPERTYEFIELD(属性项设置) | 10 | 0 | 0 | 0 |
| 122 | `T_PLM_CFG_RECEIVEROBJ_TEMP` | T_PLM_CFG_RECEIVEROBJ_TEMP(发布权限缓存表) | 3 | 0 | 0 | 0 |
| 123 | `T_PLM_CFG_RECOVER` | T_PLM_CFG_RECOVER(回收单表) | 8 | 0 | 0 | 0 |
| 124 | `T_PLM_CFG_RECOVEROBJECT` | T_PLM_CFG_RECOVEROBJECT(回收对象表) | 3 | 0 | 0 | 0 |
| 125 | `T_PLM_CFG_RECOVERPART` | T_PLM_CFG_RECOVERPART(回收参与人员表) | 5 | 0 | 0 | 0 |
| 126 | `T_PLM_CFG_RECOVER_L` | T_PLM_CFG_RECOVER_L(回收单多语言表) | 6 | 0 | 0 | 0 |
| 127 | `T_PLM_CFG_RELATEDOBJECT` | T_PLM_CFG_RELATEDOBJECT(相关对象) | 7 | 0 | 0 | 0 |
| 128 | `T_PLM_CFG_RELATEDOBJECT_VER` | T_PLM_CFG_RELATEDOBJECT_VER(相关对象操作列表分录记录) | 6 | 0 | 0 | 0 |
| 129 | `T_PLM_CFG_RELATION` | T_PLM_CFG_RELATION(PDM关系扩展) | 30 | 0 | 0 | 0 |
| 130 | `T_PLM_CFG_RELATIONVERSION_L` | T_PLM_CFG_RELATIONVERSION_L(关系版本多语言) | 4 | 0 | 0 | 0 |
| 131 | `T_PLM_CFG_RELATION_0` | T_PLM_CFG_RELATION_0(PDM关系扩展) | 2 | 0 | 0 | 0 |
| 132 | `T_PLM_CFG_RELATION_E` | T_PLM_CFG_RELATION_E(PDM关系扩展) | 4 | 0 | 0 | 0 |
| 133 | `T_PLM_CFG_RELATION_L` | T_PLM_CFG_RELATION_L(PDM关系扩展多语言) | 5 | 0 | 0 | 0 |
| 134 | `T_PLM_CFG_RELEASE` | T_PLM_CFG_RELEASE(发布单) | 16 | 0 | 0 | 0 |
| 135 | `T_PLM_CFG_RELEASEOBJECT` | T_PLM_CFG_RELEASEOBJECT(发布对象) | 4 | 0 | 0 | 0 |
| 136 | `T_PLM_CFG_RELEASERECEIVER` | T_PLM_CFG_RELEASERECEIVER(发布接收人员) | 8 | 0 | 0 | 0 |
| 137 | `T_PLM_CFG_RELEASERECEIVER_L` | T_PLM_CFG_RELEASERECEIVER_L(发布接收人员多语言) | 4 | 0 | 0 | 0 |
| 138 | `T_PLM_CFG_RELEASESIGN` | T_PLM_CFG_RELEASESIGN(发布签收状态) | 9 | 0 | 0 | 0 |
| 139 | `T_PLM_CFG_RELEASESIGN_L` | T_PLM_CFG_RELEASESIGN_L(发布签收状态多语言) | 4 | 0 | 0 | 0 |
| 140 | `T_PLM_CFG_RELEASE_L` | T_PLM_CFG_RELEASE_L(发布单多语言) | 6 | 0 | 0 | 0 |
| 141 | `T_PLM_CFG_RELEVANTTYPE` | T_PLM_CFG_RELEVANTTYPE(业务类型关联文件类型) | 3 | 0 | 0 | 0 |
| 142 | `T_PLM_CFG_RO_LISTVIEW` | T_PLM_CFG_RO_LISTVIEW(相关对象列表显示配置) | 7 | 0 | 0 | 0 |
| 143 | `T_PLM_CFG_RO_VERLIST` | T_PLM_CFG_RO_VERLIST(相关对象操作列表) | 6 | 0 | 0 | 0 |
| 144 | `T_PLM_CFG_SEARCHCONFIGFIELD` | T_PLM_CFG_SEARCHCONFIGFIELD(客户端搜索字段配置) | 4 | 0 | 0 | 0 |
| 145 | `T_PLM_CFG_SEARCHDEFAULTFIELD` | T_PLM_CFG_SEARCHDEFAULTFIELD(客户端搜索默认字段) | 3 | 0 | 0 | 0 |
| 146 | `T_PLM_CFG_SEARCHOPTION` | T_PLM_CFG_SEARCHOPTION(优选搜索字段配置) | 5 | 0 | 0 | 0 |
| 147 | `T_PLM_CFG_SEQUENCE` | T_PLM_CFG_SEQUENCE(版本序列) | 6 | 0 | 0 | 0 |
| 148 | `T_PLM_CFG_SEQUENCE_L` | T_PLM_CFG_SEQUENCE_L(版本序列多语言) | 5 | 0 | 0 | 0 |
| 149 | `T_PLM_CFG_SHORTCUT` | T_PLM_CFG_SHORTCUT(快捷方式) | 6 | 0 | 0 | 0 |
| 150 | `T_PLM_CFG_STAGE` | T_PLM_CFG_STAGE(阶段) | 10 | 0 | 0 | 0 |
| 151 | `T_PLM_CFG_STAGE_L` | T_PLM_CFG_STAGE_L(阶段) | 4 | 0 | 0 | 0 |
| 152 | `T_PLM_CFG_STAGE_OP` | T_PLM_CFG_STAGE_OP(阶段操作配置) | 10 | 0 | 0 | 0 |
| 153 | `T_PLM_CFG_STATUSRULE` | T_PLM_CFG_STATUSRULE(状态转换规则表) | 7 | 0 | 0 | 0 |
| 154 | `T_PLM_CFG_TIMEAXIS` | T_PLM_CFG_TIMEAXIS(时间轴) | 5 | 0 | 0 | 0 |
| 155 | `T_PLM_CFG_TREEEDITORFIELD` | T_PLM_CFG_TREEEDITORFIELD(客户端BOM编辑字段) | 5 | 0 | 0 | 0 |
| 156 | `T_PLM_CFG_TREEVIEWFIELD` | T_PLM_CFG_TREEVIEWFIELD(客户端BOM查看字段) | 5 | 0 | 0 | 0 |
| 157 | `T_PLM_CFG_USERPARAMETER` | T_PLM_CFG_USERPARAMETER(用户参数) | 5 | 0 | 0 | 0 |
| 158 | `T_PLM_CFG_VERLIST` | T_PLM_CFG_VERLIST(版本记录) | 12 | 0 | 0 | 0 |
| 159 | `T_PLM_CFG_VERSIONUPGRADE` | T_PLM_CFG_VERSIONUPGRADE(生命周期规则) | 5 | 0 | 0 | 0 |
| 160 | `T_PLM_CFG_WFNODECONFIG` | T_PLM_CFG_WFNODECONFIG(流程节点配置表) | 12 | 0 | 0 | 0 |
| 161 | `T_PLM_CFG_WFNODECONFIG_L` | T_PLM_CFG_WFNODECONFIG_L(流程节点配置多语言) | 4 | 0 | 0 | 0 |
| 162 | `T_PLM_CFG_WFNODEENTRY` | T_PLM_CFG_WFNODEENTRY(流程节点发布权限配置) | 7 | 0 | 0 | 0 |
| 163 | `T_PLM_CFG_WFNODEENTRY_L` | T_PLM_CFG_WFNODEENTRY_L(流程节点发布权限配置多语言表) | 4 | 0 | 0 | 0 |
| 164 | `T_PLM_CFG_WFSIGN_REC` | T_PLM_CFG_WFSIGN_REC(流程签字记录) | 15 | 0 | 0 | 0 |
| 165 | `T_PLM_DOC_TEMPLATE` | T_PLM_DOC_TEMPLATE(文档模板表) | 10 | 0 | 0 | 0 |
| 166 | `T_PLM_EC_RELEVANCY_CFG` | T_PLM_EC_RELEVANCY_CFG(业务类型变更影响评估配置) | 25 | 0 | 0 | 0 |
| 167 | `T_PLM_LOG_MIDDLE` | T_PLM_LOG_MIDDLE(PLM日志中间表) | 7 | 0 | 0 | 0 |
| 168 | `T_PLM_LOG_TEMP` | T_PLM_LOG_TEMP(PLM日志中间表) | 7 | 0 | 0 | 0 |
| 169 | `T_PLM_MOG_EC_ADMINSETTING` | T_PLM_MOG_EC_ADMINSETTING(多组织变更通知人员配置) | 4 | 0 | 0 | 0 |
| 170 | `T_PLM_MOG_SYS_MESSAGE` | T_PLM_MOG_SYS_MESSAGE(多组织发布系统消息) | 5 | 0 | 0 | 0 |
| 171 | `T_PLM_MOG_SYS_MESSAGE_L` | T_PLM_MOG_SYS_MESSAGE_L(系统消息多语言) | 4 | 0 | 0 | 0 |
| 172 | `T_PLM_MOG_SYS_MSGITEM` | T_PLM_MOG_SYS_MSGITEM(多组织系统消息分录) | 5 | 0 | 0 | 0 |
| 173 | `T_PLM_MOG_SYS_MSGUSER` | T_PLM_MOG_SYS_MSGUSER(多组织消息关联的通知用户) | 7 | 0 | 0 | 0 |
| 174 | `T_PLM_OBJECT_OPERATION` | T_PLM_OBJECT_OPERATION(单据操作) | 3 | 0 | 0 | 0 |
| 175 | `T_PLM_PDM_ATTACHMENT` | T_PLM_PDM_ATTACHMENT(对象附件资源) | 4 | 0 | 0 | 0 |
| 176 | `T_PLM_PDM_BASE` | T_PLM_PDM_BASE(PDM基础对象) | 32 | 0 | 0 | 0 |
| 177 | `T_PLM_PDM_BASEVERSION` | T_PLM_PDM_BASEVERSION(PDM基础对象版本表) | 26 | 0 | 0 | 0 |
| 178 | `T_PLM_PDM_BASEVERSION_D` | T_PLM_PDM_BASEVERSION_D(文档标准对象版本扩展) | 8 | 0 | 0 | 0 |
| 179 | `T_PLM_PDM_BASE_0` | T_PLM_PDM_BASE_0(PDM基础对象扩展) | 33 | 0 | 0 | 0 |
| 180 | `T_PLM_PDM_BASE_1` | T_PLM_PDM_BASE_1(全局对象扩展_保留) | 2 | 0 | 0 | 0 |
| 181 | `T_PLM_PDM_BASE_A` | T_PLM_PDM_BASE_A(申请单标准对象扩展) | 2 | 0 | 0 | 0 |
| 182 | `T_PLM_PDM_BASE_C` | T_PLM_PDM_BASE_C(配置参数项使用) | 1 | 0 | 0 | 0 |
| 183 | `T_PLM_PDM_BASE_D` | T_PLM_PDM_BASE_D(文档标准对象扩展) | 11 | 0 | 0 | 0 |
| 184 | `T_PLM_PDM_BASE_E` | T_PLM_PDM_BASE_E(EBOM标准对象扩展_保留) | 8 | 0 | 0 | 0 |
| 185 | `T_PLM_PDM_BASE_ISSUE` | T_PLM_PDM_BASE_ISSUE(PLM业务对象分享记录表) | 5 | 0 | 0 | 0 |
| 186 | `T_PLM_PDM_BASE_L` | T_PLM_PDM_BASE_L(PDM基础对象多语言) | 6 | 0 | 0 | 0 |
| 187 | `T_PLM_PDM_BASE_M` | T_PLM_PDM_BASE_M(物料标准对象扩展_保留) | 14 | 0 | 0 | 0 |
| 188 | `T_PLM_PDM_BASE_P` | T_PLM_PDM_BASE_P(产品拆分表) | 2 | 0 | 0 | 0 |
| 189 | `T_PLM_PDM_BASE_R` | T_PLM_PDM_BASE_R(对象关系标准对象扩展) | 3 | 0 | 0 | 0 |
| 190 | `T_PLM_PDM_BASE_T` | T_PLM_PDM_BASE_T(任务扩展表) | 16 | 0 | 0 | 0 |
| 191 | `T_PLM_PDM_BASE_X` | T_PLM_PDM_BASE_X(项目拆分表) | 24 | 0 | 0 | 0 |
| 192 | `T_PLM_PDM_PHYSICALFILE` | T_PLM_PDM_PHYSICALFILE(物理文件) | 12 | 0 | 0 | 0 |
| 193 | `T_PLM_PDM_STEAMFILE` | T_PLM_PDM_STEAMFILE（流文件表） | 3 | 0 | 0 | 0 |
| 194 | `T_PLM_PDM_SYNC_INFO` | T_PLM_PDM_SYNC_INFO(PLM同步数据相关信息) | 8 | 0 | 0 | 0 |
| 195 | `T_PLM_STD_ASSOCIATEDOBJECT` | T_PLM_STD_ASSOCIATEDOBJECT(影响评估配置) | 7 | 0 | 0 | 0 |
| 196 | `T_PLM_STD_ATTACHMENT` | T_PLM_STD_ATTACHMENT(PLM附件) | 4 | 0 | 0 | 0 |
| 197 | `T_PLM_STD_BOMBULKEDIT` | T_PLM_STD_BOMBULKEDIT(批量修改表) | 10 | 0 | 0 | 0 |
| 198 | `T_PLM_STD_BUSCOL` | T_PLM_STD_BUSCOL(业务协同配置表) | 11 | 0 | 0 | 0 |
| 199 | `T_PLM_STD_CHECK` | T_PLM_STD_CHECK(检查项) | 6 | 0 | 0 | 0 |
| 200 | `T_PLM_STD_CHECKRELATION` | T_PLM_STD_CHECKRELATION(检查项关系) | 6 | 0 | 0 | 0 |
| 201 | `T_PLM_STD_CHECKRLOG` | T_PLM_STD_CHECKRLOG(检查项日志记录表) | 6 | 0 | 0 | 0 |
| 202 | `T_PLM_STD_CHECK_L` | T_PLM_STD_CHECK_L(检查项多语言) | 4 | 0 | 0 | 0 |
| 203 | `T_PLM_STD_DATASOUCE` | T_PLM_STD_DATASOUCE(PLM数据源表) | 7 | 0 | 0 | 0 |
| 204 | `T_PLM_STD_DBOMMATERIAL` | T_PLM_STD_DBOMMATERIAL(DBOM与物料关系表) | 4 | 0 | 0 | 0 |
| 205 | `T_PLM_STD_DBOMPUSHS` | T_PLM_STD_DBOMPUSHS(DBOM生成EBOM历史记录) | 5 | 0 | 0 | 0 |
| 206 | `T_PLM_STD_DERIVEDSET` | T_PLM_STD_DERIVEDSET(派生集表) | 4 | 0 | 0 | 0 |
| 207 | `T_PLM_STD_DERIVEDSETENTITY` | T_PLM_STD_DERIVEDSETENTITY(派生集派生产品表) | 6 | 0 | 0 | 0 |
| 208 | `T_PLM_STD_DS_HZBOM` | T_PLM_STD_DS_HZBOM(汇总BOM数据源) | 10 | 0 | 0 | 0 |
| 209 | `T_PLM_STD_EBOMSNAPSHOOT` | T_PLM_STD_EBOMSNAPSHOOT(EBOM快照表) | 6 | 0 | 0 | 0 |
| 210 | `T_PLM_STD_ECN_OBJECTS` | T_PLM_STD_ECN_OBJECTS(变更执行单变更对象表) | 16 | 0 | 0 | 0 |
| 211 | `T_PLM_STD_ECN_PARTICIPANTOR` | T_PLM_STD_ECN_PARTICIPANTOR(变更执行单参与人表) | 3 | 0 | 0 | 0 |
| 212 | `T_PLM_STD_ECR_OBJ` | T_PLM_STD_ECR_OBJ(变更申请单变更对象) | 4 | 0 | 0 | 0 |
| 213 | `T_PLM_STD_ECS_CONFIG` | T_PLM_STD_ECS_CONFIG(变更方案配置表) | 5 | 0 | 0 | 0 |
| 214 | `T_PLM_STD_ECS_OBJECTS` | T_PLM_STD_ECS_OBJECTS(变更方案变更对象表) | 14 | 0 | 0 | 0 |
| 215 | `T_PLM_STD_EC_ASSIGN` | T_PLM_STD_EC_ASSIGN(变更单执行人表) | 3 | 0 | 0 | 0 |
| 216 | `T_PLM_STD_EC_ITEM` | T_PLM_STD_EC_ITEM(变更对象表) | 24 | 0 | 0 | 0 |
| 217 | `T_PLM_STD_HW_CONFIG` | T_PLM_STD_HW_CONFIG(鹰眼数据报表配置项) | 2 | 0 | 0 | 0 |
| 218 | `T_PLM_STD_MARKFILE` | T_PLM_STD_MARKFILE(文档签注记录表) | 10 | 0 | 0 | 0 |
| 219 | `T_PLM_STD_MAT_SYNC_REF` | T_PLM_STD_MAT_SYNC_REF(BOM同步关联物料相关信息) | 7 | 0 | 0 | 0 |
| 220 | `T_PLM_STD_NOTIFYMAN` | T_PLM_STD_NOTIFYMAN(消息接收人) | 3 | 0 | 0 | 0 |
| 221 | `T_PLM_STD_PRELINKVERSION` | T_PLM_STD_PRELINKVERSION(前置任务) | 6 | 0 | 0 | 0 |
| 222 | `T_PLM_STD_PRJ_AUTHINFO` | T_PLM_STD_PRJ_AUTHINFO(授权信息) | 6 | 0 | 0 | 0 |
| 223 | `T_PLM_STD_PRJ_AUTHPERM` | T_PLM_STD_PRJ_AUTHPERM(项目权限表) | 6 | 0 | 0 | 0 |
| 224 | `T_PLM_STD_PRJ_CALDATA` | T_PLM_STD_PRJ_CALDATA(PLM工作日历明细) | 17 | 0 | 0 | 0 |
| 225 | `T_PLM_STD_PRJ_CALRULE` | T_PLM_STD_PRJ_CALRULE(PLM工作日历) | 20 | 0 | 0 | 0 |
| 226 | `T_PLM_STD_PRJ_CALRULE_L` | T_PLM_STD_PRJ_CALRULE_L(PLM工作日历多语言) | 5 | 0 | 0 | 0 |
| 227 | `T_PLM_STD_PRJ_CHANGEORDER` | T_PLM_STD_PRJ_CHANGEORDER(项目变更入口单据表) | 15 | 0 | 0 | 0 |
| 228 | `T_PLM_STD_PRJ_CHECKOUTPUT` | T_PLM_STD_PRJ_CHECKOUTPUT(输出成果要求单据) | 8 | 0 | 0 | 0 |
| 229 | `T_PLM_STD_PRJ_DOCNAME` | T_PLM_STD_PRJ_DOCNAME(项目文档命名规则) | 5 | 0 | 0 | 0 |
| 230 | `T_PLM_STD_PRJ_FOLDERCFG` | T_PLM_STD_PRJ_FOLDERCFG(文件夹规划表) | 7 | 0 | 0 | 0 |
| 231 | `T_PLM_STD_PRJ_INOUTRELATION` | T_PLM_STD_PRJ_INOUTRELATION(输入输出关系) | 8 | 0 | 0 | 0 |
| 232 | `T_PLM_STD_PRJ_INOUTVERSION` | T_PLM_STD_PRJ_INOUTVERSION(项目输入输出版本记录表) | 9 | 0 | 0 | 0 |
| 233 | `T_PLM_STD_PRJ_MONIROLE` | T_PLM_STD_PRJ_MONIROLE(项目监控角色) | 3 | 0 | 0 | 0 |
| 234 | `T_PLM_STD_PRJ_NOTIFYCFG` | T_PLM_STD_PRJ_NOTIFYCFG(消息通知配置刘表) | 11 | 0 | 0 | 0 |
| 235 | `T_PLM_STD_PRJ_OUTVERSION` | T_PLM_STD_PRJ_OUTVERSION(输出成功要求) | 8 | 0 | 0 | 0 |
| 236 | `T_PLM_STD_PRJ_PRELINK` | T_PLM_STD_PRJ_PRELINK(前置任务单据体) | 6 | 0 | 0 | 0 |
| 237 | `T_PLM_STD_PRJ_PROJECTTEAM` | T_PLM_STD_PRJ_PROJECTTEAM(项目团队关系) | 4 | 0 | 0 | 0 |
| 238 | `T_PLM_STD_PRJ_SCONVERT` | T_PLM_STD_PRJ_SCONVERT(任务阶段转换记录表) | 5 | 0 | 0 | 0 |
| 239 | `T_PLM_STD_PRJ_STAGEMODE` | T_PLM_STD_PRJ_STAGEMODE(任务阶段转换执行方式单据) | 6 | 0 | 0 | 0 |
| 240 | `T_PLM_STD_PRJ_STAGEVERSION` | T_PLM_STD_PRJ_STAGEVERSION(任务阶段转换方式) | 6 | 0 | 0 | 0 |
| 241 | `T_PLM_STD_PRJ_TEAMUSER` | T_PLM_STD_PRJ_TEAMUSER(项目团队关系-人员) | 3 | 0 | 0 | 0 |
| 242 | `T_PLM_STD_PRJ_WORKFLOW` | T_PLM_STD_PRJ_WORKFLOW(工作流管控) | 7 | 0 | 0 | 0 |
| 243 | `T_PLM_STD_PRJ_WORKVERSION` | T_PLM_STD_PRJ_WORKVERSION(工作流管控) | 7 | 0 | 0 | 0 |
| 244 | `T_PLM_STD_PROJECTRELATION` | T_PLM_STD_PROJECTRELATION(项目输入输出) | 7 | 0 | 0 | 0 |
| 245 | `T_PLM_STD_PRORELATION` | T_PLM_STD_PRORELATION(项目计划关联表) | 4 | 0 | 0 | 0 |
| 246 | `T_PLM_STD_TEAMRELATION` | T_PLM_STD_TEAMRELATION(项目团队关系) | 8 | 0 | 0 | 0 |
| 247 | `T_PLM_SYS_CONFIG` | T_PLM_SYS_CONFIG(系统开关配置表) | 2 | 0 | 0 | 0 |
| 248 | `T_PLM_WAREHOUSE` | T_PLM_WAREHOUSE(电子仓) | 36 | 0 | 0 | 0 |
| 249 | `T_PLM_WAREHOUSE_L` | T_PLM_WAREHOUSE_L(电子仓多语言) | 4 | 0 | 0 | 0 |
| 250 | `T_PLM_WF_ATTABILLENTRY` | T_PLM_WF_ATTABILLENTRY(流程附件实体类) | 3 | 0 | 0 | 0 |
| 251 | `T_PLM_WF_ATTACTMENTOPERAENTRY` | T_PLM_WF_ATTACTMENTOPERAENTRY(附件对象操作表) | 4 | 0 | 0 | 0 |
| 252 | `T_PLM_WF_AUDITOPERATIONENTRY` | T_PLM_WF_AUDITOPERATIONENTRY(审核对象操作表) | 3 | 0 | 0 | 0 |
| 253 | `T_PLM_WF_BASEOBJECTBILL` | T_PLM_WF_BASEOBJECTBILL(PLM基础对象单据) | 9 | 0 | 0 | 0 |
| 254 | `T_PLM_WF_BASEOBJECTBILLENTRY` | T_PLM_WF_BASEOBJECTBILLENTRY(流程单据子单据体) | 8 | 0 | 0 | 0 |
| 255 | `T_PLM_WF_BILLMODEL` | T_PLM_WF_BILLMODEL(流程单据状态) | 3 | 0 | 0 | 0 |
| 256 | `T_PLM_WF_FLOWTEMPLATE` | T_PLM_WF_FLOWTEMPLATE(PLM流程模版) | 4 | 0 | 0 | 0 |
| 257 | `T_PLM_WF_OBJECTPDENTRY` | T_PLM_WF_OBJECTPDENTRY(多组织) | 9 | 0 | 0 | 0 |
| 258 | `T_PLM_WF_PROJECTBILLENTRY` | T_PLM_WF_PROJECTBILLENTRY(项目变更对象表) | 5 | 0 | 0 | 0 |
| 259 | `T_PLM_WF_PROJECTENCLOSURE` | T_PLM_WF_PROJECTENCLOSURE(项目变更附件表) | 4 | 0 | 0 | 0 |
| 260 | `T_PLM_WF_VERIFYOPERATIONENTRY` | T_PLM_WF_VERIFYOPERATIONENTRY(流程审核操作表) | 3 | 0 | 0 | 0 |
| 261 | `T_STD_ECR_ATT` | T_STD_ECR_ATT(变更申请单附件表) | 4 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `T_PLM_CAD_CLIENTMEMORY` — T_PLM_CAD_CLIENTMEMORY(CAD文件夹记忆)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 标识 | bigint | - | ✓ | PK |
| 2 | FMasterID | 多组织标识 | bigint | - | ✓ |  |
| 3 | FINTEGRATION | 集成软件ID | int | - |  |  |
| 4 | FFOLDER | 文件夹标识 | bigint | - |  |  |
| 5 | FUSER | 用户标识 | int | - |  |  |
| 6 | FCATEGORY | 业务类型标识 | bigint | - |  |  |

### 2. `T_PLM_CFG_AD_CATEGRYVIEW` — T_PLM_CFG_AD_CATEGRYVIEW(用户自定义视图名称记录表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FCATEGORYID | 业务类型id | bigint | - | ✓ |  |
| 4 | FADVIEWNAME | 将要创建的视图名称 | nvarchar(50) | 50 | ✓ |  |

### 3. `T_PLM_CFG_AD_CONFIG` — T_PLM_CFG_AD_CONFIG(AD数据同步数据库配置表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FADSYNCHROGAZERDBURL | 数据库地址 | nvarchar(50) | 50 | ✓ |  |
| 4 | FADSYNCHROGAZERDBNAME | 数据库名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FADSYNCHROGAZERDBPASSWORD | 数据库密码 | nvarchar(50) | 50 | ✓ |  |
| 6 | FADSYNCHROGAZERDBACCOUNT | 数据库账号 | nvarchar(50) | 50 | ✓ |  |
| 7 | FADSYNCHRONIZATIONTIME | 更新间隔时间 | int | - | ✓ |  |
| 8 | FTEMPTIME | 根据单位显示的时间 | nvarchar(50) | 50 | ✓ |  |
| 9 | FTIMEUNIT | 时间单位 | varchar(20) | 20 | ✓ |  |

### 4. `T_PLM_CFG_AD_SYNCDATA` — T_PLM_CFG_AD_SYNCDATA(AD数据同步记录表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FRESULT | 同步结果 | char(1) | 1 | ✓ |  |
| 3 | FSYNCDATE | 同步时间 | datetime | - |  |  |
| 4 | FMESSAGE | 信息（异常失败信息） | nvarchar(50) | 50 | ✓ |  |

### 5. `T_PLM_CFG_AFMATFGCFG` — T_PLM_CFG_AFMATFGCFG(申请单物料字段分组配置表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FAPPLYFORMCATEGORYID | 申请单业务类型ID | bigint | - | ✓ |  |
| 4 | FMATFIELDID | 物料字段ID | bigint | - | ✓ |  |
| 5 | FMATFIELDGROUPID | 物料字段分组ID | bigint | - | ✓ |  |

### 6. `T_PLM_CFG_AMR_BASE` — T_PLM_CFG_AMR_BASE(自动匹配规则单据头)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FAMRNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FISINPLAN | 是否应用执行计划 | char(1) | 1 | ✓ |  |
| 5 | FDATETIME | 上次执行时间 | datetime | - |  |  |
| 6 | FCHECKOUTPATH | 检出路径 | nvarchar(200) | 200 | ✓ |  |

### 7. `T_PLM_CFG_AMR_BASE_L` — T_PLM_CFG_AMR_BASE_L(自动匹配规则单据头多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FDOCMULLANG | 文档 | nvarchar(200) | 200 | ✓ |  |
| 5 | FMATMULLANG | 物料 | nvarchar(200) | 200 | ✓ |  |

### 8. `T_PLM_CFG_AMR_CONDITION` — T_PLM_CFG_AMR_CONDITION(自动匹配规则单据体)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FDOCFIELD | 文档字段 | bigint | - | ✓ |  |
| 4 | FMATFIELD | 物料字段 | bigint | - | ✓ |  |
| 5 | FMATCHCONDITION | 匹配条件 | varchar(200) | 200 | ✓ |  |
| 6 | FDOCSTART | 文档开始位置 | int | - | ✓ |  |
| 7 | FDOCEND | 文档结束位置 | int | - | ✓ |  |
| 8 | FMATSTART | 物料开始位置 | int | - | ✓ |  |
| 9 | FMATEND | 物料结束位置 | int | - | ✓ |  |

### 9. `T_PLM_CFG_AMR_DOCTYPE` — T_PLM_CFG_AMR_DOCTYPE(自动匹配规则单据头文档多选表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FDOCTYPE | 文档 | bigint | - | ✓ |  |

### 10. `T_PLM_CFG_AMR_LOG` — T_PLM_CFG_AMR_LOG(自动匹配记录)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FMATOBJECT | 物料对象 | bigint | - | ✓ |  |
| 3 | FDOCOBJECT | 文档对象 | bigint | - | ✓ |  |
| 4 | FDATETIME | 记录创建时间 | datetime | - |  |  |

### 11. `T_PLM_CFG_AMR_MATTYPE` — T_PLM_CFG_AMR_MATTYPE(自动匹配规则单据头物料多选表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FMATTYPE | 物料 | bigint | - | ✓ |  |

### 12. `T_PLM_CFG_APFWFGROUP` — T_PLM_CFG_APFWFGROUP(申请单流程节点分组配置表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FMATGROUP | 物料字段分组 | bigint | - | ✓ |  |
| 4 | FREADONLY | 只读 | char(1) | 1 | ✓ |  |
| 5 | FHIDE | 隐藏 | char(1) | 1 | ✓ |  |
| 6 | FPROCESSID | 流程实例ID | nvarchar(50) | 50 | ✓ |  |
| 7 | FNODEID | 流程节点ID | nvarchar(50) | 50 | ✓ |  |

### 13. `T_PLM_CFG_APPLYFORMCONFIG` — T_PLM_CFG_APPLYFORMCONFIG(申请单导出字段配置)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FAFFIELD | 字段ID | bigint | - | ✓ |  |
| 4 | FISEXPORT | 是否导出 | char(1) | 1 | ✓ |  |

### 14. `T_PLM_CFG_APPLYFORMMATGROUP` — T_PLM_CFG_APPLYFORMMATGROUP(申请单物料字段分组)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FGROUPSEQ | 分组顺序 | int | - | ✓ |  |
| 4 | FCATEGORYID | 业务类型ID | bigint | - | ✓ |  |

### 15. `T_PLM_CFG_APPLYFORMMATGROUP_L` — T_PLM_CFG_APPLYFORMMATGROUP_L(申请单物料字段分组多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - |  | PK |
| 3 | FLocaleID | FLocaleID | int | - |  |  |
| 4 | FGROUPNAME | FGROUPNAME | nvarchar(50) | 50 |  |  |

### 16. `T_PLM_CFG_APPLYMATRELATION` — T_PLM_CFG_APPLYMATRELATION(记录申请单生成的物料)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FAPPLYFORMID | 申请单ID | nvarchar(50) | 50 |  |  |
| 4 | FMATERIALID | 物料ID | nvarchar(50) | 50 |  |  |

### 17. `T_PLM_CFG_ASYNC_TASK` — T_PLM_CFG_ASYNC_TASK(PLM异步任务)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 标识 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织内标识 | bigint | - |  |  |
| 3 | FCREATORID | 创始人标识 | int | - |  |  |
| 4 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 5 | FSTATE | 任务状态标识 | int | - |  |  |
| 6 | FREMARK | 备注 | nvarchar(50) | 50 |  |  |
| 7 | FACCESSDATE | 最后访问日期 | datetime | - |  |  |
| 8 | TIMES | 尝试次数 | int | - |  |  |
| 9 | FMODIFIERID | 最后访问修改人标识 | int | - |  |  |
| 10 | FREFIDS | 相关标识集 | nvarchar(255) | 255 |  |  |

### 18. `T_PLM_CFG_AUTHITEM` — T_PLM_CFG_AUTHITEM(授权对象分录)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | varchar(36) | 36 | ✓ |  |
| 2 | FAuthObjectId | 授权对象ID | varchar(36) | 36 | ✓ |  |
| 3 | FOBJECTID | 对象ID | int | - | ✓ |  |
| 4 | FOBJECTTYPE | 对象类别 | int | - | ✓ |  |

### 19. `T_PLM_CFG_AUTH_INFOR` — T_PLM_CFG_AUTH_INFOR(授权信息)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FENTRYID | varchar(36) | 36 | ✓ | PK |
| 2 | FOBJECTENTRYID | 权限对象分录ID | nvarchar(100) | 100 | ✓ |  |
| 3 | FAUTHORIZERID | 授权对象ID | nvarchar(100) | 100 | ✓ |  |
| 4 | FAUTHSTATUS | 权限状态 | varchar(20) | 20 | ✓ |  |
| 5 | FPARENT | 父项 | varchar(36) | 36 |  |  |
| 6 | FANCESTOR | 继承项 | varchar(36) | 36 |  |  |
| 7 | FISINHERIT | 是否继承 | char(1) | 1 | ✓ |  |
| 8 | FRESOURCEID | 资源 | varchar(100) | 100 | ✓ |  |
| 9 | FOPERATIONID | 操作 | varchar(100) | 100 | ✓ |  |

### 20. `T_PLM_CFG_AUTH_OBJECT` — T_PLM_CFG_AUTH_OBJECT(授权对象)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAUTHOBJECTID | FAUTHOBJECTID | varchar(36) | 36 | ✓ |  |
| 2 | FMasterID | FMasterID | varchar(36) | 36 | ✓ |  |
| 3 | FAUTHORTYPE | 对象类别 | int | - | ✓ |  |

### 21. `T_PLM_CFG_BOMCOMPAREPRO` — T_PLM_CFG_BOMCOMPAREPRO(BOM比较属性配置表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FUSERID | 用户ID | int | - | ✓ |  |
| 4 | FWAY | 比较方式 | varchar(20) | 20 | ✓ |  |
| 5 | FLEVEL | 比较层数 | int | - | ✓ |  |
| 6 | FPROPERTY | 比较属性 | nvarchar(50) | 50 | ✓ |  |
| 7 | FISENABLE | 是否启用 | int | - | ✓ |  |
| 8 | FCATEGORYID | 业务类型 | bigint | - | ✓ |  |

### 22. `T_PLM_CFG_BOMCONVERT` — T_PLM_CFG_BOMCONVERT(BOM发布)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FISUPDATE | 是否更新 | char(1) | 1 |  |  |
| 4 | FISMUST | 是否必填 | char(1) | 1 |  |  |
| 5 | FDEFAULTVALUE | 默认值 | nvarchar(50) | 50 |  |  |
| 6 | FPLMBOMFIELD | PLMBOM字段主键 | bigint | - | ✓ |  |
| 7 | FERPBOMFIELD | ERPBOM字段主键 | bigint | - | ✓ |  |
| 8 | FSTARTUP | 是否启用 | char(1) | 1 |  |  |
| 9 | FCATEGORYID | 业务类型 | bigint | - | ✓ |  |
| 10 | FCONNECTOR | 连接符 | nvarchar(100) | 100 | ✓ |  |

### 23. `T_PLM_CFG_BOM_E` — T_PLM_CFG_BOM_E(bom推送配置字段关联)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FPLMBOMFIELD | bom字段id | bigint | - | ✓ |  |

### 24. `T_PLM_CFG_BTNOP_REF` — T_PLM_CFG_BTNOP_REF

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FOPERATION | FOPERATION | bigint | - | ✓ |  |
| 4 | FORDER | FORDER | int | - | ✓ |  |
| 5 | FENABLED | FENABLED | char(1) | 1 |  |  |

### 25. `T_PLM_CFG_BUTTON` — T_PLM_CFG_BUTTON(PLM单单据按钮)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织中标识 | bigint | - | ✓ |  |
| 3 | FNAME | 按钮名称 | nvarchar(200) | 200 |  |  |
| 4 | FCODE | 按钮编码 | nvarchar(50) | 50 |  |  |
| 5 | FBTNTYPE | 按钮类型 | varchar(100) | 100 |  |  |
| 6 | FBTNENABLED | 启用 | char(1) | 1 |  |  |
| 7 | FSOURCE | 按钮来源 | varchar(20) | 20 |  |  |
| 8 | FBTNORDER | 排序 | int | - | ✓ |  |
| 9 | FBUTTONPATH | 按钮路径 | nvarchar(50) | 50 |  |  |
| 10 | FLIFECYCLE | 生命周期模版 | bigint | - |  |  |

### 26. `T_PLM_CFG_CATEGORY` — T_PLM_CFG_CATEGORY(业务类型)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(50) | 50 |  |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 6 | FPARENTID | 父业务类型 | bigint | - | ✓ |  |
| 7 | FCODERULEID | 编码规则 | varchar(36) | 36 |  |  |
| 8 | FTYPEID | PDM类型 | int | - | ✓ |  |
| 9 | FLIFECYCLETEMPLATE | 生命周期模板 | int | - | ✓ |  |
| 10 | FMAJORSTRUCT | 大版本序列 | bigint | - | ✓ |  |
| 11 | FSEPARATE | 分隔符 | nvarchar(50) | 50 |  |  |
| 12 | FMINORSTRUCT | 小版本序列 | bigint | - | ✓ |  |
| 13 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 14 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 15 | FIMAGEICON | 图标 | image | - |  |  |
| 16 | FCBINSTANCE | 实例化 | char(1) | 1 |  |  |
| 17 | FCBMULINSTANCE | 允许生成多个实例 | char(1) | 1 |  |  |
| 18 | FISENABLEFORM | 启用表单 | char(1) | 1 |  |  |
| 19 | FISRELATIONTYPE | 关系类型 | char(1) | 1 |  |  |
| 20 | FISENABLECHECKIN | 启用检入/检出（继承） | char(1) | 1 |  |  |
| 21 | FPERMISSIONOBJECTID | 权限项ID | nvarchar(50) | 50 |  |  |
| 22 | FPERMISSIONOBJECTNAME | 权限项名称 | nvarchar(50) | 50 |  |  |
| 23 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 24 | FDEFAULTATTFOLDER | 默认附件文件夹 | bigint | - | ✓ |  |
| 25 | FISJOINTHINKTANK | 是否纳入研发智库 | char(1) | 1 | ✓ |  |
| 26 | FSPLITPOSITION | 是否用分隔容器呈现 | int | - | ✓ |  |
| 27 | FCUSTOMSETTINGS | 自定义设置参数 | nvarchar(2000) | 2000 | ✓ |  |

### 27. `T_PLM_CFG_CATEGORYEXTEND` — T_PLM_CFG_CATEGORYEXTEND(扩展字段关系)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FCATEGORYID | 业务类型ID | bigint | - | ✓ |  |
| 3 | FSN | 序号 | int | - | ✓ |  |
| 4 | FISSHOW | 是否显示 | char(1) | 1 | ✓ |  |
| 5 | FISREADONLY | 是否只读 | char(1) | 1 | ✓ |  |
| 6 | FISMUST | 是否必填 | char(1) | 1 | ✓ |  |
| 7 | FISSHOWLIST | 是否列表显示 | char(1) | 1 | ✓ |  |
| 8 | FENUMNAME | 枚举类型 | nvarchar(50) | 50 |  |  |
| 9 | FDEFAULT | 默认值 | nvarchar(50) | 50 |  |  |
| 10 | FGROUP | 分组 | nvarchar(50) | 50 |  |  |
| 11 | FBASETYPE | 基础资料 | nvarchar(50) | 50 |  |  |
| 12 | FEXTENDID | 字段 | bigint | - | ✓ |  |
| 13 | FFIELDTYPE | 字段类型 | int | - | ✓ |  |
| 14 | FFUNCTIONDEFAULT | 默认方法 | nvarchar(200) | 200 |  |  |
| 15 | FEXTENDNAME | 别名 | nvarchar(50) | 50 |  |  |
| 16 | FISFORMSHOW | 申请单显示 | char(1) | 1 |  |  |
| 17 | FISTABSHOW | 页签显示 | char(1) | 1 |  |  |
| 18 | FFORMATSETTING | 数据格式定义 | nvarchar(500) | 500 | ✓ |  |
| 19 | FMATEXTENDID | 关联物料属性 | bigint | - | ✓ |  |

### 28. `T_PLM_CFG_CATEGORYEXTEND_L` — T_PLM_CFG_CATEGORYEXTEND_L(扩展业务类型多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FMULALIAS | 别名字段 | nvarchar(50) | 50 | ✓ |  |

### 29. `T_PLM_CFG_CATEGORYINTEGRITY` — T_PLM_CFG_CATEGORYINTEGRITY(业务类型完整性校验)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录标识 | bigint | - | ✓ |  |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FBASEINTEGRITY | 完整性规则编码 | bigint | - | ✓ |  |

### 30. `T_PLM_CFG_CATEGORYRULECFG` — T_PLM_CFG_CATEGORYRULECFG(业务类型规则配置)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 业务类型ID | bigint | - | ✓ | PK |
| 2 | FEntryID | 配置分录ID | bigint | - | ✓ |  |
| 3 | FCONTROLRULE | 控制规则 | bigint | - | ✓ |  |
| 4 | FISON | 是否勾选 | char(1) | 1 | ✓ |  |
| 5 | FNOINHERIT | 不继承父 | char(1) | 1 | ✓ |  |
| 6 | FSTAGE | 生命周期阶段ID | bigint | - | ✓ |  |

### 31. `T_PLM_CFG_CATEGORY_L` — T_PLM_CFG_CATEGORY_L(业务类型多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 32. `T_PLM_CFG_CATEGORY_OP` — T_PLM_CFG_CATEGORY_OP(业务类型操作)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 标识 | bigint | - | ✓ | PK |
| 2 | FMasterID | 多组织标识 | bigint | - | ✓ |  |
| 3 | FCATEGORY | 业务类型ID | bigint | - |  |  |
| 4 | FOPERATION | 操作类型ID | bigint | - |  |  |
| 5 | FBILLPATH | 单据路径 | bigint | - |  |  |
| 6 | FLISTPATH | 列表路径 | bigint | - |  |  |
| 7 | FISCUSTOMER | 是否是自定义 | char(1) | 1 |  |  |
| 8 | FANCESTOR | 父项ID | bigint | - |  |  |
| 9 | FISINHERIT | 是否继承 | char(1) | 1 |  |  |

### 33. `T_PLM_CFG_CATEGORY_OP_L` — T_PLM_CFG_CATEGORY_OP_L(业务类型操作多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | 对象标识 | bigint | - | ✓ | PK |
| 3 | FLocaleID | 语言标识 | int | - | ✓ |  |
| 4 | FBILLNAME | 单据上的名称 | nvarchar(50) | 50 |  |  |
| 5 | FLISTNAME | 列表上的名称 | nvarchar(50) | 50 |  |  |

### 34. `T_PLM_CFG_CATEGORY_PERM` — T_PLM_CFG_CATEGORY_PERM(业务类型分录)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FCATEGORYID | 业务类型ID | bigint | - | ✓ |  |
| 4 | FPERMISSIONOBJECTID | 权限对象ID | varchar(36) | 36 | ✓ |  |
| 5 | FSTAGE | 阶段 | bigint | - | ✓ |  |

### 35. `T_PLM_CFG_CATEGORY_RELATION` — T_PLM_CFG_CATEGORY_RELATION(业务类型关系)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FCATEGORYID | 业务类型 | bigint | - | ✓ |  |
| 4 | FPARENTCATEGORYID | 主业务类型 | bigint | - | ✓ |  |
| 5 | FCHILDCATEGORYID | 子业务类型 | bigint | - | ✓ |  |

### 36. `T_PLM_CFG_CATEGORY_RULE` — T_PLM_CFG_CATEGORY_RULE(业务类型对应编码规则流水更新记录表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCATEGORYID | 业务类型ID | bigint | - | ✓ |  |
| 2 | FRULEID | 编码规则ID | varchar(36) | 36 | ✓ |  |
| 3 | FBASEID | 对象ID | bigint | - | ✓ |  |

### 37. `T_PLM_CFG_CATEGORY_TEMP` — T_PLM_CFG_CATEGORY_TEMP(业务类型权限缓存表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | nvarchar(50) | 50 | ✓ | PK |
| 2 | FCATEGORYID | 业务类型ID | bigint | - | ✓ |  |
| 3 | FSTAGEVALUE | 生命周期状态 | nvarchar(5) | 5 | ✓ |  |
| 4 | FAUTHORIZERID | 分配对象 | nvarchar(50) | 50 | ✓ |  |

### 38. `T_PLM_CFG_CATEG_PREM_REF` — T_PLM_CFG_CATEG_PREM_REF(业务类型权限映射)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织中标识 | bigint | - | ✓ |  |
| 3 | FCATEGORYID | 业务类型标识 | nvarchar(50) | 50 |  |  |
| 4 | FPERMISSIONID | 权限对象ID | nvarchar(50) | 50 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(200) | 200 |  |  |
| 6 | FCHANGEFLAG | 修改标识 | int | - | ✓ |  |

### 39. `T_PLM_CFG_CHECK_REC` — T_PLM_CFG_CHECK_REC(检入检出操作记录)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织主键 | bigint | - | ✓ |  |
| 3 | FOBJECTID | 资源库对象 | nvarchar(50) | 50 |  |  |
| 4 | FUSERID | 用户 | int | - | ✓ |  |
| 5 | FSTATUS | 状态 | int | - | ✓ |  |
| 6 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 7 | FENDTIME | 结束时间 | datetime | - |  |  |

### 40. `T_PLM_CFG_COMPLETENESS_RULE` — T_PLM_CFG_COMPLETENESS_RULE(完整性检查规则)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FSTATUSNAME | FSTATUSNAME | int | - | ✓ |  |
| 4 | FRULECATEGERY | FRULECATEGERY | varchar(20) | 20 |  |  |
| 5 | FRULETEXT | FRULETEXT | nvarchar(500) | 500 |  |  |
| 6 | FRULESTAGE | FRULESTAGE | varchar(50) | 50 |  |  |
| 7 | FRULEORDER | FRULEORDER | int | - | ✓ |  |
| 8 | RULECATEGERY | RULECATEGERY | varchar(20) | 20 |  |  |
| 9 | FFILECONTAINS | 文件包含字段 | nvarchar(100) | 100 | ✓ |  |

### 41. `T_PLM_CFG_COMPLETENESS_RULES` — T_PLM_CFG_COMPLETENESS_RULES(完整性检查规则项)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录主键 | bigint | - | ✓ |  |
| 3 | FORDER | 序号 | bigint | - | ✓ |  |
| 4 | FRULEBASE | 项详情 | bigint | - | ✓ |  |
| 5 | FRULESTAGE | 阶段 | bigint | - | ✓ |  |
| 6 | FRULECATEGORY | 业务类型 | bigint | - | ✓ |  |
| 7 | FFILECONTAINS | 文件包含字段 | nvarchar(100) | 100 | ✓ |  |

### 42. `T_PLM_CFG_COMPLETE_CHECK` — T_PLM_CFG_COMPLETE_CHECK(完整性检查规则)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织主键 | bigint | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(200) | 200 |  |  |
| 4 | FCHECKTYPE | 检查方式 | varchar(20) | 20 |  |  |
| 5 | FPRODUCTIONMODE | 物料生产方式 | varchar(100) | 100 |  |  |
| 6 | FSTAGEBASE | 对应状态转换 | bigint | - | ✓ |  |
| 7 | FSTATUSVALUE | 对应转换状态 | nvarchar(200) | 200 |  |  |
| 8 | FCHECKSTATUSFIELD | 对应状态字段 | bigint | - |  |  |
| 9 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 10 | FOPERATIONNAME | 操作名称 | nvarchar(200) | 200 |  |  |

### 43. `T_PLM_CFG_COMPLETE_CHECK_L` — T_PLM_CFG_COMPLETE_CHECK_L(完整性检查规则多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FOPERATIONNAME | 操作名称 | nvarchar(200) | 200 | ✓ |  |

### 44. `T_PLM_CFG_CONTROLRULE` — T_PLM_CFG_CONTROLRULE(控制规则项)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 规则标识 | int | - | ✓ | PK |
| 2 | FRULETYPE | 规则类型 | varchar(20) | 20 | ✓ |  |
| 3 | FOPTIONGROUP | 规则分组标识 | int | - | ✓ |  |
| 4 | FSEQ | 规则序号 | int | - | ✓ |  |
| 5 | FNUMBER | 规则编码 | nvarchar(100) | 100 | ✓ |  |
| 6 | FCATEGORY | 所属业务类型 | bigint | - | ✓ |  |
| 7 | FCONTROLKEY | 控件标识 | nvarchar(600) | 600 | ✓ |  |

### 45. `T_PLM_CFG_CONTROLRULE_L` — T_PLM_CFG_CONTROLRULE_L(控制规则项多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键标识 | bigint | - | ✓ |  |
| 2 | FID | 规则标识 | bigint | - | ✓ | PK |
| 3 | FLocaleID | 语言标识 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(800) | 800 | ✓ |  |

### 46. `T_PLM_CFG_DOCSHARERULE` — T_PLM_CFG_DOCSHARERULE(文档共享集成配置规则表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FMATCATAGORY | 物料业务类型 | bigint | - | ✓ |  |
| 4 | FDOCCATAGORY | 文档业务类型 | bigint | - | ✓ |  |
| 5 | FFILETYPE | 文件类型 | bigint | - | ✓ |  |
| 6 | FLIFECYCLESTAGE | 生命周期阶段 | bigint | - | ✓ |  |

### 47. `T_PLM_CFG_DTOEDYNFIELDS` — T_PLM_CFG_DTOEDYNFIELDS(DBom生成EBom界面动态字段配置表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FMASTERID | FMASTERID | int | - | ✓ |  |
| 3 | FUSERID | 用户ID | int | - | ✓ |  |

### 48. `T_PLM_CFG_DTOEFIELDSENTRY` — T_PLM_CFG_DTOEFIELDSENTRY(DBom生成EBom界面动态字段配置分录表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 3 | FFIELD | 字段 | bigint | - | ✓ |  |
| 4 | FISDBOMFIELD | 是否DBOM字段 | char(1) | 1 | ✓ |  |
| 5 | FISEBOMFIELD | 是否EBOM字段 | char(1) | 1 | ✓ |  |

### 49. `T_PLM_CFG_ERPBOMCONFIG` — T_PLM_CFG_ERPBOMCONFIG(BOM推送规则配置表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FSYNCPART | 是否启用部分上传 | char(1) | 1 | ✓ |  |
| 4 | FISNEWBOM | 是否创建新版 | char(1) | 1 | ✓ |  |

### 50. `T_PLM_CFG_ERPBOMFIELD` — T_PLM_CFG_ERPBOMFIELD(ERPBOM字段)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(50) | 50 |  |  |
| 4 | FENTITYCODE | 属性编码 | nvarchar(50) | 50 |  |  |
| 5 | FFIELDTYPE | 字段类型 | nvarchar(50) | 50 |  |  |
| 6 | FKEY | 标识 | nvarchar(50) | 50 |  |  |
| 7 | FELEMENTTYPEID | 元数据类型ID | nvarchar(50) | 50 |  |  |
| 8 | FDEFVALUE | 默认值 | nvarchar(50) | 50 |  |  |
| 9 | FMUSTINPUT | 必填 | char(1) | 1 |  |  |
| 10 | FFUNCTIONDEFAULT | 默认函数 | nvarchar(200) | 200 |  |  |
| 11 | FBASETYPE | 基础资料 | nvarchar(50) | 50 |  |  |
| 12 | FENUMNAME | 枚举名 | nvarchar(50) | 50 |  |  |
| 13 | FISREADONLY | 只读 | char(1) | 1 |  |  |
| 14 | FISSHOWLIST | 是否列表显示 | char(1) | 1 |  |  |
| 15 | FISSHOW | 是否显示 | char(1) | 1 |  |  |
| 16 | FOBJECTTYPE | 对象类型 | nvarchar(50) | 50 |  |  |
| 17 | FOBJECTNAME | 对象名称 | nvarchar(50) | 50 |  |  |
| 18 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 19 | FELEMENTTYPE | 元素类型 | nvarchar(50) | 50 |  |  |

### 51. `T_PLM_CFG_ERPBOMFIELD_L` — T_PLM_CFG_ERPBOMFIELD_L(ERPBOM字段多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(500) | 500 | ✓ |  |
| 5 | FELEMENTTYPE | 元素类型 | nvarchar(50) | 50 | ✓ |  |

### 52. `T_PLM_CFG_ERPMATFIELD` — T_PLM_CFG_ERPMATFIELD(ERP物料字段)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(50) | 50 |  |  |
| 4 | FENTITYCODE | 属性编码 | nvarchar(50) | 50 |  |  |
| 5 | FFIELDTYPE | 字段类型 | nvarchar(50) | 50 |  |  |
| 6 | FKEY | 标识 | nvarchar(50) | 50 |  |  |
| 7 | FELEMENTTYPEID | 元数据标识 | nvarchar(50) | 50 |  |  |
| 8 | FDEFVALUE | 默认值 | nvarchar(50) | 50 |  |  |
| 9 | FMUSTINPUT | 是否必填 | char(1) | 1 |  |  |
| 10 | FFUNCTIONDEFAULT | 默认函数 | nvarchar(200) | 200 |  |  |
| 11 | FBASETYPE | 基础类型 | nvarchar(50) | 50 |  |  |
| 12 | FENUMNAME | 枚举名称 | nvarchar(50) | 50 |  |  |
| 13 | FISREADONLY | 是否只读 | char(1) | 1 |  |  |
| 14 | FISSHOWLIST | 是否列表显示 | char(1) | 1 |  |  |
| 15 | FISSHOW | 是否显示 | char(1) | 1 |  |  |
| 16 | FOBJECTTYPE | 对象类型 | nvarchar(50) | 50 |  |  |
| 17 | FOBJECTNAME | 对象名称 | nvarchar(50) | 50 |  |  |
| 18 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 19 | FELEMENTTYPE | 元素类型 | nvarchar(50) | 50 |  |  |

### 53. `T_PLM_CFG_ERPMATFIELD_L` — T_PLM_CFG_ERPMATFIELD_L(ERP物料字段多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(500) | 500 | ✓ |  |
| 5 | FELEMENTTYPE | 元素类型 | nvarchar(50) | 50 | ✓ |  |

### 54. `T_PLM_CFG_ERPTEMPLATE` — T_PLM_CFG_ERPTEMPLATE(ERP模板对象配置)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCATEGORYID | 业务类型ID | bigint | - | ✓ |  |
| 2 | FOBJECTID | ERP对象FID | bigint | - | ✓ |  |
| 3 | FTEMPLATETYPE | 操作类型 | char(1) | 1 |  |  |

### 55. `T_PLM_CFG_FIELD` — T_PLM_CFG_FIELD(字段对象)

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(50) | 50 |  |  |
| 4 | FENTITYCODE | 实体属性 | nvarchar(50) | 50 |  |  |
| 5 | FFIELDTYPE | 字段类型 | nvarchar(50) | 50 |  |  |
| 6 | FKEY | 标识 | nvarchar(50) | 50 |  |  |
| 7 | FELEMENTTYPEID | 元素类型ID | nvarchar(50) | 50 |  |  |
| 8 | FOBJECTTYPE | 对象类型 | int | - | ✓ |  |
| 9 | FDEFVALUE | 默认值 | nvarchar(50) | 50 |  |  |
| 10 | FMUSTINPUT | 必填 | char(1) | 1 |  |  |
| 11 | FFUNCTIONDEFAULT | 默认方法 | nvarchar(200) | 200 |  |  |
| 12 | FBASETYPE | 基础资料 | nvarchar(50) | 50 |  |  |
| 13 | FENUMNAME | 枚举类型 | nvarchar(50) | 50 |  |  |
| 14 | FISREADONLY | 是否只读 | char(1) | 1 |  |  |
| 15 | FISSHOWLIST | 列表显示 | char(1) | 1 |  |  |
| 16 | FISSHOW | 显示 | char(1) | 1 |  |  |
| 17 | FISCLIENTDEFAULT | FISCLIENTDEFAULT | char(1) | 1 |  |  |
| 18 | FISCLIENTSEARCHDEFAULT | 客户端搜索默认 | char(1) | 1 |  |  |
| 19 | FISCLIENTGRIDDEFAULT | 客户端Grid默认 | char(1) | 1 |  |  |
| 20 | FISTREEEDITORDEFAULT | 客户端BOM编辑默认 | char(1) | 1 |  |  |
| 21 | FISTREEVIEWDEFAULT | 客户端BOM查看默认 | char(1) | 1 |  |  |
| 22 | FELEMENTTYPE | 元素类型 | nvarchar(50) | 50 |  |  |
| 23 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 24 | FMODIFYDATE | 修改时间 | datetime | - |  |  |

### 56. `T_PLM_CFG_FIELDENTRY` — T_PLM_CFG_FIELDENTRY(字段对象从表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FEntryID | 从表ID | int | - | ✓ |  |
| 3 | FFIELDCODE | 字段编码 | bigint | - | ✓ |  |

### 57. `T_PLM_CFG_FIELDGROUP` — T_PLM_CFG_FIELDGROUP(字段分组)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(50) | 50 | ✓ |  |

### 58. `T_PLM_CFG_FIELDGROUP_L` — T_PLM_CFG_FIELDGROUP_L(字段分组多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | bigint | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 59. `T_PLM_CFG_FIELD_C` — T_PLM_CFG_FIELD_C(字段配置)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FCONNECTOR | 物料连接符 | nvarchar(50) | 50 | ✓ |  |
| 3 | FINITDEFAULT | 物料默认值 | nvarchar(50) | 50 | ✓ |  |
| 4 | FBOMCONNECTOR | BOM连接符 | nvarchar(50) | 50 | ✓ |  |
| 5 | FINITBOMDEFAULT | BOM默认值 | nvarchar(50) | 50 | ✓ |  |
| 6 | FINITDEFAULTID | 物料默认值ID | nvarchar(50) | 50 |  |  |
| 7 | FINITBOMDEFAULTID | BOM默认值ID | nvarchar(50) | 50 |  |  |

### 60. `T_PLM_CFG_FIELD_E` — T_PLM_CFG_FIELD_E(物料字段配置)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FINITERPFIELD | 物料ERP字段 | bigint | - | ✓ |  |

### 61. `T_PLM_CFG_FIELD_EB` — T_PLM_CFG_FIELD_EB(EBOM字段配置)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FINITERPBOMFIELD | BOM ERP字段 | bigint | - | ✓ |  |

### 62. `T_PLM_CFG_FIELD_L` — T_PLM_CFG_FIELD_L(字段对象多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(500) | 500 | ✓ |  |
| 5 | FELEMENTTYPE | 元素类型 | nvarchar(50) | 50 | ✓ |  |

### 63. `T_PLM_CFG_FILETYPE` — T_PLM_CFG_FILETYPE(文件类型)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(50) | 50 | ✓ |  |
| 4 | FISGENERATEPDF | 是否生成pdf | char(1) | 1 | ✓ |  |
| 5 | FFILETYPE | 文件类别 | varchar (20) | 20 | ✓ |  |
| 6 | FISUPDATEDOC | 是否更新明细栏 | char(1) | 1 | ✓ |  |
| 7 | FISLEAPLAYER | 是否跳层 | char(1) | 1 | ✓ |  |
| 8 | FMATCHFIELD | 匹配的字段 | varchar(20) | 20 | ✓ |  |
| 9 | FMATCHFIELDFORMAT | 匹配的字段格式 | nvarchar(50) | 50 | ✓ |  |
| 10 | FMATCHCATEGORYFORMAT | 匹配的业务类型格式 | nvarchar(50) | 50 | ✓ |  |
| 11 | FMATCHCATEGORYINFO | 匹配的业务类型信息 | varchar (20) | 20 | ✓ |  |

### 64. `T_PLM_CFG_FILETYPEENTRY_0` — T_PLM_CFG_FILETYPEENTRY_0（数据对应关系）

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FFILEIDENTIFIER | 字段标识 | nvarchar(50) | 50 | ✓ |  |
| 4 | FCBFILEDTYPE | 字段类型 | varchar(10) | 10 | ✓ |  |
| 5 | FDESCRIBE | 描述 | nvarchar(500) | 500 | ✓ |  |
| 6 | FMATERIALFILED | 属性字段 | bigint | - | ✓ |  |
| 7 | FCBINDEX | 索引 | char(1) | 1 | ✓ |  |
| 8 | FCBISMUST | 必填项 | char(1) | 1 | ✓ |  |
| 9 | FCBFILEINDEX | 文件索引 | char(1) | 1 | ✓ |  |
| 10 | FCBFILENAME | 虚文档名称 | char(1) | 1 | ✓ |  |

### 65. `T_PLM_CFG_FILETYPEENTRY_0_L` — T_PLM_CFG_FILETYPEENTRY_0_L(文件类型子单据多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FMULALIAS | 别名 | nvarchar(50) | 50 | ✓ |  |

### 66. `T_PLM_CFG_FILETYPEENTRY_1` — T_PLM_CFG_FILETYPEENTRY_1(文件类型扩展名)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FEXTENDNAME | 扩展名 | nvarchar(50) | 50 | ✓ |  |
| 4 | FEXTENDREMARK | 备注 | nvarchar(50) | 50 | ✓ |  |

### 67. `T_PLM_CFG_FILETYPE_L` — T_PLM_CFG_FILETYPE_L(文件类型多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 68. `T_PLM_CFG_FOLDER` — T_PLM_CFG_FOLDER(PDM文件夹)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(50) | 50 |  |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 6 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 7 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 8 | FPARENTID | 父文件夹 | bigint | - | ✓ |  |
| 9 | FTYPE | FTYPE | varchar(20) | 20 |  |  |
| 10 | FPATHID | FPATHID | int | - | ✓ |  |
| 11 | FISPRODUCTFOLDER | FISPRODUCTFOLDER | char(1) | 1 | ✓ |  |
| 12 | FOWNERID | 拥有者用户ID | int | - |  |  |
| 13 | FPERMISSIONOBJECTID | FPERMISSIONOBJECTID | varchar(36) | 36 | ✓ |  |
| 14 | FKEYID | 文件夹线索ID | decimal(38,1) | 38 | ✓ |  |
| 15 | FLEVEL | 文件夹层级 | int | - | ✓ |  |
| 16 | FISJOINTHINKTANK | 是否纳入研发智库 | char(1) | 1 | ✓ |  |
| 17 | FPROJECTRESOURCE | 项目资源目录 | char(1) | 1 | ✓ |  |
| 18 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 19 | FSN | 序号 | int | - | ✓ |  |

### 69. `T_PLM_CFG_FOLDER_CLUE` — T_PLM_CFG_FOLDER_CLUE（-文件夹线索信息表）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FSCALE | 线索占位数 | nvarchar(1024) | 1024 | ✓ |  |
| 4 | FROOTID | 根线索ID | nvarchar(50) | 50 | ✓ |  |

### 70. `T_PLM_CFG_FOLDER_L` — T_PLM_CFG_FOLDER_L(PDM文件夹多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 71. `T_PLM_CFG_FOLDER_STORE` — T_PLM_CFG_FOLDER_STORE(文件夹存储对象表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FENTRYID | FENTRYID | bigint | - | ✓ | PK |
| 3 | FCATEGORYID | 业务类型 | bigint | - | ✓ |  |

### 72. `T_PLM_CFG_FOLDER_TEMP` — T_PLM_CFG_FOLDER_TEMP(文件夹权限缓存表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | nvarchar(50) | 50 | ✓ | PK |
| 2 | FFOLDERID | 文件夹ID | bigint | - | ✓ |  |
| 3 | FAUTHORIZERID | 授权对象 | nvarchar(50) | 50 | ✓ |  |
| 4 | FISUSER | 是否用户 | int | - | ✓ |  |

### 73. `T_PLM_CFG_FPS_TASK` — T_PLM_CFG_FPS_TASK(文档转换任务)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 3 | FSOURCEFILE | 原文档 | varchar(50) | 50 | ✓ |  |
| 4 | FNEWFILE | 新文档 | varchar(50) | 50 | ✓ |  |
| 5 | FOBJID | 原对象ID | bigint | - | ✓ |  |
| 6 | FTYPE | 类型 | varchar(36) | 36 | ✓ |  |
| 7 | FPRI | 优先级 | int | - | ✓ |  |
| 8 | FSTATUS | 当前状态 | int | - | ✓ |  |
| 9 | FMODIFYDATE | 最后更新时间 | datetime | - |  |  |
| 10 | FTIMES | 次数 | int | - | ✓ |  |
| 11 | FMESSAGE | 信息 | nvarchar(500) | 500 | ✓ |  |
| 12 | F3DOBJID | 3D文件的基对象ID | bigint | - | ✓ |  |

### 74. `T_PLM_CFG_GRIDCONFIGFIELD` — T_PLM_CFG_GRIDCONFIGFIELD(客户端列表字段配置)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 用户 | int | - | ✓ |  |
| 2 | FEntryID | 从表ID | int | - | ✓ |  |
| 3 | FGRIDFIELD | 字段 | bigint | - | ✓ |  |
| 4 | FSN | 序号 | int | - |  |  |

### 75. `T_PLM_CFG_INHERITCATEGORYEX` — T_PLM_CFG_INHERITCATEGORYEX(子层扩展字段)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FCATEGORYID | 业务类型 | bigint | - | ✓ |  |
| 3 | FITEM | 项 | nvarchar(50) | 50 |  |  |
| 4 | FVALUE | 值 | nvarchar(500) | 500 |  |  |
| 5 | FEXTENDID | 字段 | bigint | - | ✓ |  |
| 6 | FFIELDTYPE | 字段类型 | int | - | ✓ |  |

### 76. `T_PLM_CFG_INTEGRITYATTRIBUTE` — T_PLM_CFG_INTEGRITYATTRIBUTE(完整性属性项配置)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 4 | FSQL | 对应sql查询条件 | nvarchar(2000) | 2000 | ✓ |  |

### 77. `T_PLM_CFG_INTEGRITYENTRY` — T_PLM_CFG_INTEGRITYENTRY(完整性属性项配置子单据)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FEntryID | 从表ID | bigint | - | ✓ |  |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FCOMBOTYPE | 类型 | varchar(20) | 20 |  |  |
| 5 | FVALUE | 设置值 | nvarchar(50) | 50 |  |  |
| 6 | FFIELD | 来源属性 | bigint | - | ✓ |  |
| 7 | FCOMPARE | 比较 | varchar(20) | 20 | ✓ |  |
| 8 | FLEFT | 左 | nvarchar(100) | 100 | ✓ |  |
| 9 | FFIELDNAME | 字段名称 | nvarchar(100) | 100 | ✓ |  |
| 10 | FRIGHT | 右 | nvarchar(100) | 100 | ✓ |  |
| 11 | FLOGIC | 逻辑 | nvarchar(100) | 100 | ✓ |  |
| 12 | FLOGICNAME | 逻辑名 | nvarchar(100) | 100 | ✓ |  |

### 78. `T_PLM_CFG_ITEMSERIALNUMBER` — T_PLM_CFG_ITEMSERIALNUMBER（字段项流水号）

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FCATEGORYID | 业务类型ID | bigint | - | ✓ |  |
| 4 | FFIELDKEY | 字段名 | nvarchar(100) | 100 |  |  |
| 5 | FSNUM | 流水号最大值 | int | - |  |  |

### 79. `T_PLM_CFG_LIFECYCLE` — T_PLM_CFG_LIFECYCLE(生命周期模版)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FMasterID | 组织ID | int | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(50) | 50 |  |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(2000) | 2000 |  |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 8 | FISSYSPRESET | 系统预制 | char(1) | 1 | ✓ |  |

### 80. `T_PLM_CFG_LIFECYCLEFIELDS` — T_PLM_CFG_LIFECYCLEFIELDS(生命周期字段)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FFormId | 表单ID | varchar(36) | 36 |  |  |
| 3 | FFIELDS | 字段集合 | nvarchar(2000) | 2000 |  |  |
| 4 | FCATEGORY | 业务类型 | bigint | - | ✓ |  |
| 5 | FLIFECYCLESTAGE | 生命周期阶段 | bigint | - | ✓ |  |

### 81. `T_PLM_CFG_LIFECYCLERULES` — T_PLM_CFG_LIFECYCLERULES(生命周期规则)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织中标识 | bigint | - | ✓ |  |
| 3 | FSOURCESTATE | 源状态 | nvarchar(50) | 50 |  |  |
| 4 | FTARGETSTATE | 目标状态 | nvarchar(50) | 50 |  |  |
| 5 | FSTATETRANS | 状态转换 | char(1) | 1 |  |  |
| 6 | FUPGRADELV | 升大版 | char(1) | 1 |  |  |
| 7 | FUPGRADESV | 升小版 | char(1) | 1 |  |  |
| 8 | FLIFECYCLEID | 生命周期ID | nvarchar(50) | 50 |  |  |

### 82. `T_PLM_CFG_LIFECYCLESTAGE` — T_PLM_CFG_LIFECYCLESTAGE(生命周期阶段)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织主键 | bigint | - | ✓ |  |
| 3 | FSTAGE | 生命周期阶段标识 | bigint | - |  |  |
| 4 | FORDER | 顺序 | int | - | ✓ |  |
| 5 | FLIFECYCLEID | 生命周期模版ID | int | - | ✓ |  |
| 6 | FCOLOR | 颜色 | char(20) | 20 |  |  |
| 7 | FOPERTIONLIST | 操作列表 | nvarchar(1000) | 1000 |  |  |
| 8 | FFIELDLIST | 字段列表 | nvarchar(1000) | 1000 |  |  |
| 9 | FISSYSPRESET | 系统预制 | char(1) | 1 | ✓ |  |

### 83. `T_PLM_CFG_LIFECYCLE_L` — T_PLM_CFG_LIFECYCLE_L(生命周期模版多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 84. `T_PLM_CFG_LIFESTAGE_OP` — T_PLM_CFG_LIFESTAGE_OP(生命周期阶段操作)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织主键 | bigint | - | ✓ |  |
| 3 | FOPERATION | 操作 | bigint | - | ✓ |  |
| 4 | FBILLNAME | 单据按钮名称 | nvarchar(200) | 200 |  |  |
| 5 | FLISTNAME | 列表按钮名称 | nvarchar(200) | 200 |  |  |
| 6 | FISBILL | 是否单据按钮 | char(1) | 1 |  |  |
| 7 | FISLIST | 是否列表按钮 | char(1) | 1 |  |  |
| 8 | FISCUSTOMER | 是否用户自定义 | char(1) | 1 |  |  |
| 9 | FLIFECYCLESTAGE | 生命周期阶段值 | nvarchar(50) | 50 |  |  |
| 10 | FLIFECYCLEID | 生命周期模版 | int | - | ✓ |  |
| 11 | FPARAMS | 参数 | nvarchar(2000) | 2000 |  |  |
| 12 | FISSELECTED | 是否启用 | char(1) | 1 |  |  |
| 13 | FBILLPATH | 单据按钮路径 | nvarchar(200) | 200 |  |  |
| 14 | FLISTPATH | 列表按钮路径 | nvarchar(200) | 200 |  |  |

### 85. `T_PLM_CFG_LIFESTAGE_OP_L` — T_PLM_CFG_LIFESTAGE_OP_L(生命周期阶段操作多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FBILLPATH | 单据按钮路径 | nvarchar(200) | 200 | ✓ |  |
| 5 | FLISTPATH | 列表按钮路径 | nvarchar(200) | 200 | ✓ |  |

### 86. `T_PLM_CFG_LINKOBJECT` — T_PLM_CFG_LINKOBJECT(项目链接对象表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FFOLDER | 文件夹 | bigint | - | ✓ |  |
| 3 | FLINKOBJECT | 链接对象ID | bigint | - | ✓ |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 6 | FOBJECTID | 对象ID | bigint | - | ✓ |  |
| 7 | FRELATIONTYPE | 关系类型 | nvarchar(50) | 50 | ✓ |  |

### 87. `T_PLM_CFG_LISTAUTH_TEMP` — T_PLM_CFG_LISTAUTH_TEMP（列表过滤临时表）

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FCATEGORYID | 业务类型 | bigint | - | ✓ |  |
| 3 | FSTAGEVALUE | 阶段值 | nvarchar(50) | 50 | ✓ |  |
| 4 | FFOLDERID | 文件夹 | bigint | - | ✓ |  |
| 5 | FTYPE | 类型 | int | - | ✓ |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FQUERYID | 查询ID | int | - | ✓ |  |
| 8 | FBASEID | 基对象 | bigint | - | ✓ |  |

### 88. `T_PLM_CFG_MATERIALAUXPTY` — T_PLM_CFG_MATERIALAUXPTY(辅助属性临时数据)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FOBJECTID | 物料ID | bigint | - | ✓ |  |
| 3 | FAUXPTYJSON | 辅助属性临时数据 | xml | - |  |  |

### 89. `T_PLM_CFG_MATERIALCONVERT` — T_PLM_CFG_MATERIALCONVERT(物料发布)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FISUPDATE | 是否更新 | char(1) | 1 |  |  |
| 4 | FISMUST | 是否必填 | char(1) | 1 |  |  |
| 5 | FDEFAULTVALUE | 默认值 | nvarchar(50) | 50 |  |  |
| 6 | FPLMMATERIALFIELD | PLM物料字段ID | bigint | - | ✓ |  |
| 7 | FERPMATERIALFIELD | ERP物料字段ID | bigint | - | ✓ |  |
| 8 | FSTARTUP | 是否启用 | char(1) | 1 |  |  |
| 9 | FCONNECTOR | 连接符 | nvarchar(100) | 100 | ✓ |  |

### 90. `T_PLM_CFG_MATERIALSTATE` — T_PLM_CFG_MATERIALSTATE(物料下推配置状态表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMASTERID | FMASTERID | bigint | - | ✓ |  |
| 3 | FPUSHMATERIALSTATE | 下推状态 | nvarchar(50) | 50 | ✓ |  |

### 91. `T_PLM_CFG_MATERIAL_E` — T_PLM_CFG_MATERIAL_E(物料下推配置分表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FPLMMATERIALFIELD | PLM字段ID | bigint | - | ✓ |  |

### 92. `T_PLM_CFG_MATOPT` — T_PLM_CFG_MATOPT(物料优选配置表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FMATCATEGORY | 物料业务类型 | bigint | - | ✓ |  |
| 4 | FMATCONTEXT | 是否推荐同层物料 | char(1) | 1 | ✓ |  |
| 5 | FMATRELATION | 是否推荐相关物料 | char(1) | 1 | ✓ |  |
| 6 | FPRICEBEGIN | ERP成本价范围从 | decimal(23,10) | 23 | ✓ |  |
| 7 | FPRICEEND | ERP成本价范围止 | decimal(23,10) | 23 | ✓ |  |

### 93. `T_PLM_CFG_MATUNIQUERULE` — T_PLM_CFG_MATUNIQUERULE(物料唯一性检查规则)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FMATFIELD | 物料字段ID | bigint | - | ✓ |  |
| 4 | FCATEGORY | 业务类型 | bigint | - | ✓ |  |
| 5 | FUNIQRULETYPE | 唯一性规则类型 | varchar(20) | 20 | ✓ |  |

### 94. `T_PLM_CFG_MESSAGECFG` — T_PLM_CFG_MESSAGECFG(消息通知配置)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FTITLE | 信息配置标题 | nvarchar(50) | 50 | ✓ |  |
| 4 | FCONTENT | 信息配置内容 | nvarchar(255) | 255 | ✓ |  |
| 5 | FENABLE | 是否启用 | char(1) | 1 | ✓ |  |
| 6 | FTYPE | 消息类型 | varchar(20) | 20 | ✓ |  |
| 7 | FISSENDMAIL | 是否发送邮件 | char(1) | 1 | ✓ |  |

### 95. `T_PLM_CFG_METAFIELD` — T_PLM_CFG_METAFIELD(参数项配置)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FMETATYPE | 参数类型 | nvarchar(50) | 50 |  |  |
| 4 | FMETANAME | 参数名称 | nvarchar(50) | 50 |  |  |
| 5 | FMETACODE | 参数编码 | nvarchar(50) | 50 |  |  |
| 6 | FMETALENGTH | 参数长度 | int | - | ✓ |  |
| 7 | FDEFAULTVALUE | 默认值 | nvarchar(50) | 50 |  |  |
| 8 | FISREPEATCHECK | 重复性检查 | char(1) | 1 |  |  |
| 9 | FCATEGORYID | 业务类型 | nvarchar(50) | 50 |  |  |
| 10 | FENUMNAMEID | 枚举名 | varchar(36) | 36 |  |  |
| 11 | FPROJECTID | 关联的业务字段ID | nvarchar(50) | 50 | ✓ |  |
| 12 | FPROJECTTEXT | 关联的业务字段文本 | nvarchar(50) | 50 | ✓ |  |
| 13 | FSPAN | -取值范围 | nvarchar(1000) | 1000 | ✓ |  |
| 14 | FVALUETYPE | 取值类型 | int | - | ✓ |  |
| 15 | FASSISTANTTYPE | 辅助资料类型 | varchar(36) | 36 | ✓ |  |
| 16 | FDIGITS | 小数位数 | int | - | ✓ |  |
| 17 | FISREQUIRED | 是否必填 | char(1) | 1 | ✓ |  |

### 96. `T_PLM_CFG_OBJECTORG` — T_PLM_CFG_OBJECTORG(下推单据)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FFORMID | 单据标识 | varchar(36) | 36 | ✓ |  |

### 97. `T_PLM_CFG_OBJECTORGENTITY` — T_PLM_CFG_OBJECTORGENTITY(下推单据体)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FENTRYID | FEntryID | bigint | - | ✓ | PK |
| 3 | FROWID | 树形单据体ID | varchar(50) | 50 | ✓ |  |
| 4 | FPARENTROWID | 树形单据体父ID | varchar(50) | 50 | ✓ |  |
| 5 | FROWEXPANDTYPE | 树形单据是否展开 | varchar(50) | 50 | ✓ |  |
| 6 | FICON | 对象图片 | varchar(100) | 100 | ✓ |  |
| 7 | FBASECODE | 对象ID | bigint | - | ✓ |  |
| 8 | FISCHECK | 选择 | char(1) | 1 | ✓ |  |
| 9 | FORGID | 组织ID | int | - | ✓ |  |

### 98. `T_PLM_CFG_OPERATION` — T_PLM_CFG_OPERATION(操作)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织主键 | bigint | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(50) | 50 |  |  |
| 4 | FDLLNAME | 编码名称 | nvarchar(200) | 200 |  |  |
| 5 | OPERATIONTYPE | 操作类型 | varchar(20) | 20 |  |  |
| 6 | FPLUGINPATH | 插件路径 | varchar(2000) | 2000 |  |  |
| 7 | FOPXML | 模版 | nvarchar(2000) | 2000 |  |  |
| 8 | FISBILLBUTTON | 是否单据按钮 | char(1) | 1 |  |  |
| 9 | FISLISTBUTTON | 是否列表按钮 | char(1) | 1 |  |  |
| 10 | FOPGROUP | 操作分组 | varchar(20) | 20 |  |  |
| 11 | FTEMPLATE | 模版操作 | nvarchar(50) | 50 |  |  |
| 12 | FBUTTONKEY | 按钮标识 | nvarchar(100) | 100 |  |  |
| 13 | FLSTBUTTONKEY | 列表按钮标识 | nvarchar(100) | 100 |  |  |
| 14 | FPERMISSIONITEMID | 权限项ID | nvarchar(50) | 50 |  |  |
| 15 | FPERMISSIONITEMNAME | 权限项名称 | nvarchar(50) | 50 |  |  |
| 16 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 17 | FBUTTONNAME | 按钮名称 | nvarchar(50) | 50 |  |  |
| 18 | FBUTTONPATH | 按钮路径 | nvarchar(50) | 50 |  |  |
| 19 | FLSTBUTTONNAME | 列表按钮名称 | nvarchar(50) | 50 |  |  |
| 20 | FLSTBUTTONPATH | 列表按钮路径 | nvarchar(50) | 50 |  |  |
| 21 | FTARGETSTATUS | 目标状态 | bigint | - | ✓ |  |
| 22 | FISSYSPRESET | 是否预制 | char(1) | 1 | ✓ |  |

### 99. `T_PLM_CFG_OPERATIONLIST` — T_PLM_CFG_OPERATIONLIST(操作列表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FOPERATIONLIST_NAME | 操作名 | nvarchar(50) | 50 | ✓ |  |
| 4 | FOPERATIONLIST_ENABLE | 是否启用操作 | char(1) | 1 | ✓ |  |
| 5 | FSN | 序号 | int | - | ✓ |  |
| 6 | FOPERATIONID | 操作ID | int | - | ✓ |  |
| 7 | FRELATIONTYPE | 关系类别 | int | - | ✓ |  |

### 100. `T_PLM_CFG_OPERATIONREC` — T_PLM_CFG_OPERATIONREC(操作记录)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织主键 | bigint | - | ✓ |  |
| 3 | FBASEOBJECT | 操作对象 | bigint | - | ✓ |  |
| 4 | FCATEGORY | 业务类型 | bigint | - | ✓ |  |
| 5 | FPRESHORTCUTID | 快照主键 | int | - | ✓ |  |
| 6 | FOBJECTSTATUS | 对象状态 | nvarchar(50) | 50 |  |  |
| 7 | FAFTERSHORTCUTID | 操作后对象快照主键 | int | - | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |

### 101. `T_PLM_CFG_OPERATION_L` — T_PLM_CFG_OPERATION_L(操作多语言)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FBUTTONNAME | 按钮名称 | nvarchar(50) | 50 | ✓ |  |
| 6 | FBUTTONPATH | 按钮路径 | nvarchar(50) | 50 | ✓ |  |
| 7 | FLSTBUTTONNAME | 列表按钮名称 | nvarchar(50) | 50 | ✓ |  |
| 8 | FLSTBUTTONPATH | 列表按钮路径 | nvarchar(50) | 50 | ✓ |  |

### 102. `T_PLM_CFG_OPERATION_REF` — T_PLM_CFG_OPERATION_REF(单据操作)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织中标识 | bigint | - | ✓ |  |
| 3 | OBJECTID | 单据标识 | nvarchar(50) | 50 |  |  |
| 4 | FOPERATION | 操作 | bigint | - |  |  |

### 103. `T_PLM_CFG_OPPLUGIN` — T_PLM_CFG_OPPLUGIN(操作对象_插件)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织中标识 | bigint | - | ✓ |  |
| 3 | FPNAME | 文件名称 | nvarchar(50) | 50 |  |  |
| 4 | FMULCOMBO | 插件选择 | varchar(100) | 100 |  |  |
| 5 | FCREATEDATE | 创建时间 | datetime | - |  |  |

### 104. `T_PLM_CFG_OPPLUGINS` — T_PLM_CFG_OPPLUGINS(操作对象_插件分录)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 外键 | bigint | - | ✓ | PK |
| 2 | FEntityId | 分录标识 | bigint | - | ✓ |  |
| 3 | FPLUGINNAME | 插件描述 | nvarchar(500) | 500 |  |  |
| 4 | FPLUGINVALUE | 插件名称 | nvarchar(500) | 500 |  |  |
| 5 | FSTATUS | 是否启用 | char(1) | 1 |  |  |

### 105. `T_PLM_CFG_OPTIMIZATIONFIELD` — T_PLM_CFG_OPTIMIZATIONFIELD(优选优选项字段配置)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FUSERID | 用户ID | nvarchar(100) | 100 | ✓ |  |
| 4 | FFIELD | 字段ID | bigint | - | ✓ |  |
| 5 | FISSHOW | 是否显示 | char(1) | 1 | ✓ |  |
| 6 | FISFROMSYS | 是否来自系统级配置 | char(1) | 1 | ✓ |  |

### 106. `T_PLM_CFG_OP_CATEGORY` — T_PLM_CFG_OP_CATEGORY(业务类型操作相关配置)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | bigint | - | ✓ | PK |
| 2 | FOPERATIONID | 操作ID | bigint | - | ✓ |  |
| 3 | FCATEGORYID | 业务类型ID | bigint | - | ✓ |  |

### 107. `T_PLM_CFG_PARAMMAPPING` — T_PLM_CFG_PARAMMAPPING(参数映射)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FPARAMNAME | 参数名称 | nvarchar(50) | 50 | ✓ |  |
| 4 | FPARAMTYPE | 参数类型 | nvarchar(20) | 20 | ✓ |  |
| 5 | FFIELDKEY | 字段 | nvarchar(50) | 50 | ✓ |  |
| 6 | FENUMTYPE | 枚举类型 | nvarchar(50) | 50 | ✓ |  |
| 7 | FCATEGORY | 业务类型 | bigint | - | ✓ |  |
| 8 | FASSISTANTTYPE | 辅助资料类型 | nvarchar(50) | 50 | ✓ |  |

### 108. `T_PLM_CFG_PDMTYPE` — T_PLM_CFG_PDMTYPE(标准类型)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FMasterID | 组织ID | int | - | ✓ |  |
| 3 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 4 | FICON | 图标 | image | - |  |  |
| 5 | FFORMID | 单据ID | nvarchar(50) | 50 |  |  |

### 109. `T_PLM_CFG_PDMVER_HISTORY` — T_PLM_CFG_PDMVER_HISTORY(版本历史列表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织中标识 | bigint | - | ✓ |  |
| 3 | FBASEVEROBJECT | 版本历史对象 | bigint | - | ✓ |  |
| 4 | FCREATORID | 创建者 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 6 | FVERNO | 版本号 | nvarchar(50) | 50 |  |  |
| 7 | FOPERATIONTYPE | 操作类型 | nvarchar(50) | 50 |  |  |
| 8 | FREMARK | 备注 | nvarchar(255) | 255 |  |  |
| 9 | FOBJECTID | 对象ID | int | - | ✓ |  |

### 110. `T_PLM_CFG_PERMISSIONITEM` — T_PLM_CFG_PERMISSIONITEM(权限项)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FNUMBER | FNUMBER | nvarchar(50) | 50 |  |  |
| 4 | FNAME | FNAME | nvarchar(50) | 50 |  |  |
| 5 | FGROUP | FGROUP | varchar(10) | 10 |  |  |
| 6 | FDESCRIPTION | FDESCRIPTION | nvarchar(255) | 255 |  |  |
| 7 | FSEQ | FSEQ | int | - | ✓ |  |
| 8 | FISSYSPRESET | FISSYSPRESET | char(1) | 1 | ✓ |  |
| 9 | FSYSPERMISSIONITEMID | FSYSPERMISSIONITEMID | nvarchar(50) | 50 |  |  |

### 111. `T_PLM_CFG_PERM_ENTRY` — T_PLM_CFG_PERM_ENTRY(权限对象分录)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FENTRYID | varchar(36) | 36 | ✓ | PK |
| 2 | FID | 权限对象ID | varchar(36) | 36 | ✓ | PK |
| 3 | FPERMISSIONITEMID | 权限项ID | varchar(36) | 36 | ✓ |  |

### 112. `T_PLM_CFG_PERM_ITEM` — T_PLM_CFG_PERM_ITEM(权限项)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FCODE | 编码 | nvarchar(100) | 100 | ✓ |  |
| 3 | FGROUP | 分组 | varchar(20) | 20 | ✓ |  |
| 4 | FISSYSPRESET | 系统预置 | char(1) | 1 | ✓ |  |

### 113. `T_PLM_CFG_PERM_ITEM_L` — T_PLM_CFG_PERM_ITEM_L(权限项多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | varchar(36) | 36 | ✓ |  |
| 2 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(100) | 100 | ✓ |  |

### 114. `T_PLM_CFG_PERM_OBJECT` — T_PLM_CFG_PERM_OBJECT(权限对象)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FCODE | 编码 | nvarchar(100) | 100 | ✓ |  |
| 3 | FPARENTID | 父项ID | varchar(36) | 36 | ✓ |  |
| 4 | FISSYSPRESET | 描述 | char(1) | 1 | ✓ |  |

### 115. `T_PLM_CFG_PERM_OBJECT_L` — T_PLM_CFG_PERM_OBJECT_L(权限对象多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | varchar(36) | 36 | ✓ |  |
| 2 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |

### 116. `T_PLM_CFG_PERSONSETTING` — T_PLM_CFG_PERSONSETTING(个人设置)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FUSERID | 用户ID | int | - | ✓ |  |
| 4 | FWORKPATH | 个人工作路径 | nvarchar(255) | 255 |  |  |
| 5 | FACCESSTYPE | 电子仓访问方式 | varchar(1) | 1 |  |  |
| 6 | FSIGNIMAGE | 签字图片 | image | - |  |  |
| 7 | FKCSPORT | 客户端服务端口 | int | - |  |  |
| 8 | FKCSLOGUSER | 客户端登录用户 | nvarchar(50) | 50 |  |  |

### 117. `T_PLM_CFG_PERSONTYPECFG` — T_PLM_CFG_PERSONTYPECFG(个人文件类型设置)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FFILETYPEID | 文件类型id | bigint | - | ✓ |  |
| 4 | FEXTENDNAME | 文件类型扩展名 | nvarchar(400) | 400 | ✓ |  |
| 5 | FBROWSETYPE | 浏览方式 | nvarchar(100) | 100 | ✓ |  |
| 6 | FPROGRAMPATH | 程序路径 | nvarchar(1000) | 1000 | ✓ |  |

### 118. `T_PLM_CFG_PREORG` — T_PLM_CFG_PREORG(首选组织单据)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FFORMID | 单据标识 | varchar(36) | 36 | ✓ |  |

### 119. `T_PLM_CFG_PREORGENTITY` — T_PLM_CFG_PREORGENTITY(首选组织单据体)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FENTRYID | FEntryID | bigint | - | ✓ | PK |
| 3 | FSEQ | 顺序号 | bigint | - | ✓ |  |
| 4 | FUSERID | 用户ID | bigint | - | ✓ |  |
| 5 | FORGID | 组织ID | int | - | ✓ |  |

### 120. `T_PLM_CFG_PRESONALCACHE` — T_PLM_CFG_PRESONALCACHE

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FCATEGORYID | FCATEGORYID | bigint | - | ✓ |  |
| 4 | FOBJECTID | FOBJECTID | bigint | - | ✓ |  |
| 5 | FCREATORID | FCREATORID | int | - | ✓ |  |
| 6 | FSTATUS | FSTATUS | int | - | ✓ |  |
| 7 | FVALUE | FVALUE | xml | - |  |  |
| 8 | FCREATEDATE | FCREATEDATE | datetime | - |  |  |
| 9 | FMODIFYDATE | FMODIFYDATE | datetime | - |  |  |

### 121. `T_PLM_CFG_PROPERTYEFIELD` — T_PLM_CFG_PROPERTYEFIELD(属性项设置)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FPROPERTYID | 属性项ID | nvarchar(50) | 50 |  |  |
| 4 | FPROPERTYNAME | 属性项名称 | nvarchar(50) | 50 |  |  |
| 5 | FMETAFIELDNAME | 参数项名称 | nvarchar(50) | 50 |  |  |
| 6 | FMETAFIELDID | 参数项ID | nvarchar(50) | 50 |  |  |
| 7 | FCONNECT | 连接符 | nvarchar(50) | 50 |  |  |
| 8 | FCATEGORYID | 业务类型 | nvarchar(50) | 50 |  |  |
| 9 | FSN | 顺序号 | int | - | ✓ |  |
| 10 | FVALUEFIELD | 来源属性 | nvarchar(50) | 50 | ✓ |  |

### 122. `T_PLM_CFG_RECEIVEROBJ_TEMP` — T_PLM_CFG_RECEIVEROBJ_TEMP(发布权限缓存表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | nvarchar(50) | 50 | ✓ | PK |
| 2 | FBASEOBJECTID | 发布对象 | bigint | - | ✓ |  |
| 3 | FUSERID | 用户ID | int | - | ✓ |  |

### 123. `T_PLM_CFG_RECOVER` — T_PLM_CFG_RECOVER(回收单表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FTYPE | 回收类别 | varchar(20) | 20 | ✓ |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 6 | FISINFORMOTHER | 是否通知相关人员 | char(1) | 1 | ✓ |  |
| 7 | FPDMNAMES | PDM对象名称 | nvarchar(50) | 50 | ✓ |  |
| 8 | FSTATUS | 回收状态 | char(1) | 1 | ✓ |  |

### 124. `T_PLM_CFG_RECOVEROBJECT` — T_PLM_CFG_RECOVEROBJECT(回收对象表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FOBJECTID | 回收对象ID | bigint | - | ✓ |  |

### 125. `T_PLM_CFG_RECOVERPART` — T_PLM_CFG_RECOVERPART(回收参与人员表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FPARTICIPANTID | 参与人员ID | nvarchar(50) | 50 | ✓ |  |
| 4 | FTPARTICIPANTNAME | 参与人员名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FPARTICIPANTTYPE | 参与人员类别 | varchar(20) | 20 | ✓ |  |

### 126. `T_PLM_CFG_RECOVER_L` — T_PLM_CFG_RECOVER_L(回收单多语言表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FREMARK | 备注 | nvarchar(50) | 50 | ✓ |  |
| 5 | FSUBJECT | 回收主题 | nvarchar(50) | 50 | ✓ |  |
| 6 | FCONTEXT | 回收内容 | nvarchar(50) | 50 | ✓ |  |

### 127. `T_PLM_CFG_RELATEDOBJECT` — T_PLM_CFG_RELATEDOBJECT(相关对象)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FEntryID | 从表主键 | bigint | - | ✓ |  |
| 3 | FRELATEDOBJECT | 相关对象ID | bigint | - | ✓ |  |
| 4 | FDATATYPE | 数据标识 | int | - | ✓ |  |
| 5 | FCheckBox | FCheckBox | char(1) | 1 | ✓ |  |
| 6 | FRELATIONTYPE | 关联类型 | int | - | ✓ |  |
| 7 | FOPERTYPE | 操作类型 | char(1) | 1 | ✓ |  |

### 128. `T_PLM_CFG_RELATEDOBJECT_VER` — T_PLM_CFG_RELATEDOBJECT_VER(相关对象操作列表分录记录)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FEntryID | 分录主键 | bigint | - | ✓ |  |
| 3 | FTARGETOBJECTID | 关联对象标识 | bigint | - | ✓ |  |
| 4 | FSUMMARY | 关联说明 | nvarchar(50) | 50 |  |  |
| 5 | FSOURCEID | 主引用对象标识 | bigint | - | ✓ |  |
| 6 | FOBJECTRELATIONTYPE | FOBJECTRELATIONTYPE | int | - | ✓ |  |

### 129. `T_PLM_CFG_RELATION` — T_PLM_CFG_RELATION(PDM关系扩展)

- 字段 **30** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主对象标识外键 | bigint | - | ✓ | PK |
| 2 | FEntryID | 关系记录主键 | bigint | - | ✓ |  |
| 3 | FSUBBOM | 子项BOM单 | bigint | - |  |  |
| 4 | FSLAVERELATION | 引用对象标识 | bigint | - |  |  |
| 5 | BOMNUMBER | 用量 | decimal(23,10) | 23 |  |  |
| 6 | FREPLACEGROUPSEQ | 项次 | bigint | - |  |  |
| 7 | FRADIX | 基数 | decimal(23,10) | 23 |  |  |
| 8 | FWASTE | 损耗率 | decimal(23,10) | 23 |  |  |
| 9 | FUSEDFOR | 用于 | nvarchar(50) | 50 |  |  |
| 10 | FLAYER | 层 | nvarchar(50) | 50 |  |  |
| 11 | FBOMUNIT | BOM单位 | int | - |  |  |
| 12 | FIDBAK | 发布单据体映射记录 | bigint | - |  |  |
| 13 | FSEQ | 序号 | int | - |  |  |
| 14 | FASSEMBLYPOSITION | 装配位置 | nvarchar(2000) | 2000 |  |  |
| 15 | FERPBOMENTRYID | 分录内码 | int | - |  |  |
| 16 | FRELATIONTYPE | 关联类型 | int | - | ✓ |  |
| 17 | FISSKIP | 是否跳层 | char(1) | 1 | ✓ |  |
| 18 | FPARENTROWID | 父级行主键 | varchar(36) | 36 | ✓ |  |
| 19 | FROWID | 行ID | varchar(36) | 36 | ✓ |  |
| 20 | FROWEXPANDTYPE | 行展开类型 | int | - | ✓ |  |
| 21 | FREPLACEPOLICY | 替代策略 | varchar(20) | 20 | ✓ |  |
| 22 | FREPLACETYPE | 替代方式 | varchar(20) | 20 | ✓ |  |
| 23 | FISKEYITEM | 替代主料 | char(1) | 1 | ✓ |  |
| 24 | FMATERIALTYPE | 子项类型 | varchar(20) | 20 | ✓ |  |
| 25 | FREPLACEPRIORITY | 替代优先级 | int | - | ✓ |  |
| 26 | FMRPPRIORITY | 动态优先级 | int | - | ✓ |  |
| 27 | FBOMITEMFLEX | BOM单据体辅助属性 | bigint | - | ✓ |  |
| 28 | FBOMITEMFLEXCONFIG | BOM单据体辅助属性配置 | bigint | - | ✓ |  |
| 29 | FOPTIONAL | 非必选 | char(1) | 1 | ✓ |  |
| 30 | FHIDDEN | 隐藏 | char(1) | 1 | ✓ |  |

### 130. `T_PLM_CFG_RELATIONVERSION_L` — T_PLM_CFG_RELATIONVERSION_L(关系版本多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FASSEMBLYPOSITION | 装配位置 | nvarchar(2000) | 2000 | ✓ |  |

### 131. `T_PLM_CFG_RELATION_0` — T_PLM_CFG_RELATION_0(PDM关系扩展)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |

### 132. `T_PLM_CFG_RELATION_E` — T_PLM_CFG_RELATION_E(PDM关系扩展)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FASSEMBLYPLACE | FASSEMBLYPLACE | nvarchar(50) | 50 |  |  |
| 4 | FCOUNT | FCOUNT | decimal(23,10) | 23 | ✓ |  |

### 133. `T_PLM_CFG_RELATION_L` — T_PLM_CFG_RELATION_L(PDM关系扩展多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FASSEMBLYPOSITION | 装配位置 | nvarchar(2000) | 2000 | ✓ |  |
| 5 | FCHILDRENMEMO | 关系说明 | nvarchar(255) | 255 | ✓ |  |

### 134. `T_PLM_CFG_RELEASE` — T_PLM_CFG_RELEASE(发布单)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FTYPE | 发布分类 | int | - |  |  |
| 4 | FSTATUS | 发布状态 | int | - |  |  |
| 5 | FCREATORID | 创建人 | int | - |  |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FEFFECTDATE | 生效日期 | datetime | - |  |  |
| 8 | FLAPSEDATE | 失效日期 | datetime | - |  |  |
| 9 | FISEFFECT | 是否生效 | int | - |  |  |
| 10 | FISINFORMOTHER | 通知相关人员 | int | - |  |  |
| 11 | FPERMISSIONOBJECTID | 权限对象ID | varchar(36) | 36 |  |  |
| 12 | FSIGNSTATUS | 签收状态 | nvarchar(128) | 128 |  |  |
| 13 | FSIGNORREJECTDATE | 签拒收时间 | datetime | - |  |  |
| 14 | FLASTFWDATE | 最后转发布时间 | datetime | - |  |  |
| 15 | FPARENTID | 父项ID | bigint | - |  |  |
| 16 | FPDMNAMES | PDM对象名称 | nvarchar(1024) | 1024 |  |  |

### 135. `T_PLM_CFG_RELEASEOBJECT` — T_PLM_CFG_RELEASEOBJECT(发布对象)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FID | bigint | - | ✓ |  |
| 2 | FID | 发布单ID | bigint | - | ✓ | PK |
| 3 | FOBJECTID | 对象ID | bigint | - | ✓ |  |
| 4 | FRELEASEVERNO | 对象版本 | nvarchar(100) | 100 |  |  |

### 136. `T_PLM_CFG_RELEASERECEIVER` — T_PLM_CFG_RELEASERECEIVER(发布接收人员)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 2 | FID | 发布单ID | bigint | - | ✓ | PK |
| 3 | FRECEIVERID | 对象ID | varchar(36) | 36 | ✓ |  |
| 4 | FRECEIVERNAME | 对象名称 | nvarchar(100) | 100 |  |  |
| 5 | FRECEIVERTYPE | 对象类别 | varchar(20) | 20 |  |  |
| 6 | FAUTHOBJECTID | 授权对象 | varchar(36) | 36 |  |  |
| 7 | FAUTHINFO | 权限信息 | nvarchar(128) | 128 |  |  |
| 8 | FPERMISSIONITEMS | 权限项 | varchar(128) | 128 |  |  |

### 137. `T_PLM_CFG_RELEASERECEIVER_L` — T_PLM_CFG_RELEASERECEIVER_L(发布接收人员多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FAUTHINFO | 权限信息 | nvarchar(128) | 128 |  |  |

### 138. `T_PLM_CFG_RELEASESIGN` — T_PLM_CFG_RELEASESIGN(发布签收状态)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FRELEASEID | 发布单ID | bigint | - | ✓ |  |
| 4 | FRECEIVERID | 接收对象ID | bigint | - | ✓ |  |
| 5 | FUSERID | 人员ID | int | - |  |  |
| 6 | FSIGNSTATUS | 签收状态 | int | - |  |  |
| 7 | FSIGNDATE | 签拒收时间 | datetime | - |  |  |
| 8 | FSIGNOPINION | 签收意见 | nvarchar(1024) | 1024 |  |  |
| 9 | FLASTFWDATE | 最后转发布时间 | datetime | - |  |  |

### 139. `T_PLM_CFG_RELEASESIGN_L` — T_PLM_CFG_RELEASESIGN_L(发布签收状态多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | bigint | - | ✓ |  |
| 4 | FSIGNOPINION | 签收意见 | nvarchar(1024) | 1024 |  |  |

### 140. `T_PLM_CFG_RELEASE_L` — T_PLM_CFG_RELEASE_L(发布单多语言)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FSUBJECT | 发布主题 | nvarchar(1024) | 1024 | ✓ |  |
| 5 | FCONTEXT | 发布内容 | nvarchar(1240) | 1240 | ✓ |  |
| 6 | FREMARK | 备注 | nvarchar(1024) | 1024 |  |  |

### 141. `T_PLM_CFG_RELEVANTTYPE` — T_PLM_CFG_RELEVANTTYPE(业务类型关联文件类型)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FFILETYPE | 文件类型 | bigint | - | ✓ |  |

### 142. `T_PLM_CFG_RO_LISTVIEW` — T_PLM_CFG_RO_LISTVIEW(相关对象列表显示配置)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FCATEGORYID | 业务类型 | bigint | - | ✓ |  |
| 4 | FEXTENDID | 字段 | bigint | - | ✓ |  |
| 5 | FSN | 序号 | int | - | ✓ |  |
| 6 | FFIELDTYPE | 字段类型 | int | - | ✓ |  |
| 7 | FISSHOWLIST | 是否列表显示 | char(1) | 1 |  |  |

### 143. `T_PLM_CFG_RO_VERLIST` — T_PLM_CFG_RO_VERLIST(相关对象操作列表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FDATATYPE | 数据标识 | int | - | ✓ |  |
| 4 | FRELATIONTYPE | 关系类型 | int | - | ✓ |  |
| 5 | FSOURCEOBJECTID | 业务对象 | bigint | - | ✓ |  |
| 6 | FTIMEAXISID | 时间轴 | bigint | - | ✓ |  |

### 144. `T_PLM_CFG_SEARCHCONFIGFIELD` — T_PLM_CFG_SEARCHCONFIGFIELD(客户端搜索字段配置)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 用户 | int | - | ✓ |  |
| 2 | FEntryID | 从表ID | int | - | ✓ |  |
| 3 | FCONFIGFIELD | 字段 | bigint | - | ✓ |  |
| 4 | FSN | 序号 | int | - |  |  |

### 145. `T_PLM_CFG_SEARCHDEFAULTFIELD` — T_PLM_CFG_SEARCHDEFAULTFIELD(客户端搜索默认字段)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 用户 | int | - | ✓ |  |
| 2 | FEntryID | 从表ID | int | - | ✓ |  |
| 3 | FDEFAULTFIELD | 字段 | bigint | - | ✓ |  |

### 146. `T_PLM_CFG_SEARCHOPTION` — T_PLM_CFG_SEARCHOPTION(优选搜索字段配置)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FUSERID | 用户ID | nvarchar(100) | 100 | ✓ |  |
| 4 | FFIELD | 字段ID | bigint | - | ✓ |  |
| 5 | FISFROMSYS | 是否来自系统级配置 | char(1) | 1 | ✓ |  |

### 147. `T_PLM_CFG_SEQUENCE` — T_PLM_CFG_SEQUENCE(版本序列)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织中标识 | bigint | - | ✓ |  |
| 3 | FSEQSTRUCT | 序列结构 | nvarchar(2000) | 2000 |  |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |
| 5 | FREMARK | 备注 | nvarchar(50) | 50 |  |  |
| 6 | FCODE | 编码 | nvarchar(50) | 50 |  |  |

### 148. `T_PLM_CFG_SEQUENCE_L` — T_PLM_CFG_SEQUENCE_L(版本序列多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FREMARK | 备注 | nvarchar(50) | 50 | ✓ |  |

### 149. `T_PLM_CFG_SHORTCUT` — T_PLM_CFG_SHORTCUT(快捷方式)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织主键 | bigint | - | ✓ |  |
| 3 | FCREATORID | 创建人 | int | - | ✓ |  |
| 4 | FBASEID | 资源库主键 | bigint | - | ✓ |  |
| 5 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 6 | FNAME | 名称 | nvarchar(200) | 200 |  |  |

### 150. `T_PLM_CFG_STAGE` — T_PLM_CFG_STAGE(阶段)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织主键 | bigint | - | ✓ |  |
| 3 | FVALUE | 阶段值 | nvarchar(5) | 5 |  |  |
| 4 | FSTATUS | 状态 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 6 | FPERMISSIONITEMID | 权限项ID | nvarchar(50) | 50 |  |  |
| 7 | FPERMISSIONITEMNAME | 权限项名称 | nvarchar(50) | 50 |  |  |
| 8 | FCOLORINDEX | 主题颜色 | varchar(20) | 20 |  |  |
| 9 | FCTRLSTATUS | 控制状态 | varchar(36) | 36 | ✓ |  |
| 10 | FISSYSPRESET | 系统预制 | char(1) | 1 | ✓ |  |

### 151. `T_PLM_CFG_STAGE_L` — T_PLM_CFG_STAGE_L(阶段)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 标识ID | bigint | - | ✓ |  |
| 2 | FID | 多语方对象ID | bigint | - | ✓ | PK |
| 3 | FLocaleID | 语言ID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |

### 152. `T_PLM_CFG_STAGE_OP` — T_PLM_CFG_STAGE_OP(阶段操作配置)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | ID标识 | bigint | - | ✓ | PK |
| 2 | FMasterID | 多组织标识 | bigint | - | ✓ |  |
| 3 | FOPERATION | 操作标识 | bigint | - |  |  |
| 4 | FENABLED | 是否可用 | char(1) | 1 |  |  |
| 5 | FISBILL | 是否是单据操作 | char(1) | 1 |  |  |
| 6 | FISLIST | 是否是列表操作 | char(1) | 1 |  |  |
| 7 | FISINHERIT | 是否是继承 | char(1) | 1 |  |  |
| 8 | FANCESTOR | 父项标识 | bigint | - |  |  |
| 9 | FCATEGORYID | 业务类型 | bigint | - |  |  |
| 10 | FSTAGE | 阶段标识 | bigint | - |  |  |

### 153. `T_PLM_CFG_STATUSRULE` — T_PLM_CFG_STATUSRULE(状态转换规则表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FCATEGORY | 业务类型 | bigint | - | ✓ |  |
| 4 | FSTAGE | 生命周期阶段 | bigint | - | ✓ |  |
| 5 | FCONVERTRULE | 状态转换规则 | char(1) | 1 | ✓ |  |
| 6 | FRULETYPE | 规则类型 | int | - | ✓ |  |
| 7 | FTARGETSTAGE | 关联对象阶段 | bigint | - | ✓ |  |

### 154. `T_PLM_CFG_TIMEAXIS` — T_PLM_CFG_TIMEAXIS(时间轴)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织中标识 | bigint | - | ✓ |  |
| 3 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FSUMMARY | 摘要信息 | nvarchar(50) | 50 |  |  |

### 155. `T_PLM_CFG_TREEEDITORFIELD` — T_PLM_CFG_TREEEDITORFIELD(客户端BOM编辑字段)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 用户 | int | - | ✓ |  |
| 2 | FEntryID | 从表ID | int | - | ✓ |  |
| 3 | FCATEGORYID | 业务类型 | bigint | - | ✓ |  |
| 4 | FTREEEDITORFIELD | 字段 | nvarchar(50) | 50 |  |  |
| 5 | FSN | 序号 | int | - |  |  |

### 156. `T_PLM_CFG_TREEVIEWFIELD` — T_PLM_CFG_TREEVIEWFIELD(客户端BOM查看字段)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 用户 | int | - | ✓ |  |
| 2 | FEntryID | 从表ID | int | - | ✓ |  |
| 3 | FVIEWCATEGORYID | 业务类型 | bigint | - | ✓ |  |
| 4 | FTREEVIEWFIELD | 字段 | nvarchar(50) | 50 |  |  |
| 5 | FSN | 序号 | int | - |  |  |

### 157. `T_PLM_CFG_USERPARAMETER` — T_PLM_CFG_USERPARAMETER(用户参数)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FKEY | 标识 | nvarchar(100) | 100 | ✓ |  |
| 4 | FUSER | 用户 | int | - | ✓ |  |
| 5 | FPARAMETERS | 参数 | nvarchar(2000) | 2000 | ✓ |  |

### 158. `T_PLM_CFG_VERLIST` — T_PLM_CFG_VERLIST(版本记录)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织主键 | bigint | - | ✓ |  |
| 3 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FPDMBASE | 资源库主键 | bigint | - | ✓ |  |
| 6 | FVERSIONID | 版本库主键 | bigint | - | ✓ |  |
| 7 | FVERSIONCODE | 版本号 | nvarchar(200) | 200 |  |  |
| 8 | FVERSIONOP | 版本操作 | nvarchar(50) | 50 |  |  |
| 9 | FTIMEAXIS | 时间轴 | bigint | - | ✓ |  |
| 10 | FISDELETE | 是否删除 | char(1) | 1 |  |  |
| 11 | FMAXVER | 大版本号 | bigint | - |  |  |
| 12 | FMINVER | 小版本号 | bigint | - |  |  |

### 159. `T_PLM_CFG_VERSIONUPGRADE` — T_PLM_CFG_VERSIONUPGRADE(生命周期规则)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FREMARK | FREMARK | nvarchar(200) | 200 |  |  |
| 4 | FMAINCATEGORY | FMAINCATEGORY | nvarchar(50) | 50 |  |  |
| 5 | FAFFECTEDCATEGORY | FAFFECTEDCATEGORY | nvarchar(50) | 50 |  |  |

### 160. `T_PLM_CFG_WFNODECONFIG` — T_PLM_CFG_WFNODECONFIG(流程节点配置表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FNODEID | 节点ID | nvarchar(50) | 50 | ✓ |  |
| 4 | FPROCESSID | 流程ID | nvarchar(50) | 50 | ✓ |  |
| 5 | FNAMEMARK | 签名书签 | nvarchar(50) | 50 | ✓ |  |
| 6 | FDATEMARK | 日期书签 | nvarchar(50) | 50 | ✓ |  |
| 7 | FDATEFORMATSTR | 日期书签格式 | nvarchar(50) | 50 | ✓ |  |
| 8 | FOPINIONMARK | 流程意见书签 | nvarchar(50) | 50 | ✓ |  |
| 9 | FVERMARK | 文档版本书签 | nvarchar(50) | 50 | ✓ |  |
| 10 | FDATEFORMATTYPE | 日期书签类型 | varchar(50) | 50 | ✓ |  |
| 11 | FLAPSEDATE | 失效时间 | datetime | - |  |  |
| 12 | FISINFORMOTHER | 是否通知相关人员 | char(1) | 1 | ✓ |  |

### 161. `T_PLM_CFG_WFNODECONFIG_L` — T_PLM_CFG_WFNODECONFIG_L(流程节点配置多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FCONTEXT | 发布内容 | nvarchar(50) | 50 | ✓ |  |

### 162. `T_PLM_CFG_WFNODEENTRY` — T_PLM_CFG_WFNODEENTRY(流程节点发布权限配置)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FRECEIVERID | 接收ID | nvarchar(50) | 50 | ✓ |  |
| 4 | FRECEIVERNAME | 接收者名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FRECEIVERTYPE | 接收者类型 | varchar(20) | 20 | ✓ |  |
| 6 | FAUTHOBJECTID | 接收者对象 | varchar(36) | 36 | ✓ |  |
| 7 | FPERMISSIONITEMS | 权限项 | nvarchar(128) | 128 | ✓ |  |

### 163. `T_PLM_CFG_WFNODEENTRY_L` — T_PLM_CFG_WFNODEENTRY_L(流程节点发布权限配置多语言表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FAUTHINFO | 权限项 | nvarchar(128) | 128 | ✓ |  |

### 164. `T_PLM_CFG_WFSIGN_REC` — T_PLM_CFG_WFSIGN_REC(流程签字记录)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FMasterID | FMasterID | varchar(36) | 36 | ✓ |  |
| 3 | FFLOWID | 流程识别ID | nvarchar(50) | 50 | ✓ |  |
| 4 | FNODEID | 节点识别ID | nvarchar(50) | 50 | ✓ |  |
| 5 | FSIGNFILEID | 签字文件 | nvarchar(50) | 50 | ✓ |  |
| 6 | FOBJECTID | 文档对象ID | nvarchar(50) | 50 | ✓ |  |
| 7 | FISAUDIT | 是否审核节点 | char(1) | 1 | ✓ |  |
| 8 | FISSIGNFINSHED | 签字是否完成 | char(1) | 1 | ✓ |  |
| 9 | FSOURCEFILEID | 签字源文件 | nvarchar(50) | 50 | ✓ |  |
| 10 | FSIGNORDER | 签字序列号 | int | - | ✓ |  |
| 11 | FMODIFYDATE | 最后更新时间 | datetime | - |  |  |
| 12 | FSTATUS | 签字状态 | int | - | ✓ |  |
| 13 | FMESSAGE | 签字信息 | nvarchar(1024) | 1024 |  |  |
| 14 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 15 | FSIGNCONTENT | 签字内容 | nvarchar(1024) | 1024 | ✓ |  |

### 165. `T_PLM_DOC_TEMPLATE` — T_PLM_DOC_TEMPLATE(文档模板表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FCATEGORY | 业务类型 | bigint | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FFILENAME | 文件名 | nvarchar(100) | 100 | ✓ |  |
| 6 | FFILEID | 文件ID | varchar(36) | 36 | ✓ |  |
| 7 | FCHECKOUTPATH | 检出路径 | nvarchar(200) | 200 | ✓ |  |
| 8 | FREMARK | 备注 | nvarchar(500) | 500 | ✓ |  |
| 9 | FCHECKOUTOR | 检出人 | int | - | ✓ |  |
| 10 | FBASEOBJECT | 资源库对象 | bigint | - | ✓ |  |

### 166. `T_PLM_EC_RELEVANCY_CFG` — T_PLM_EC_RELEVANCY_CFG(业务类型变更影响评估配置)

- 字段 **25** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FCATEGORY | 业务类型 | bigint | - | ✓ |  |
| 4 | FISRELATED | 是否评估相关对象 | char(1) | 1 | ✓ |  |
| 5 | FISINTEGRATE | 是否评估集成对象 | char(1) | 1 | ✓ |  |
| 6 | FISUPSEARCH | 是否评估反查对象 | char(1) | 1 | ✓ |  |
| 7 | FISUPINTEGRATEMAT | 是否评估反查对象集成物料 | char(1) | 1 | ✓ |  |
| 8 | FISUPINTEGRATEDOC | 是否评估反查对象集成文档 | char(1) | 1 | ✓ |  |
| 9 | FISUPINTEGRATEBOM | 是否评估反查对象集成BOM | char(1) | 1 | ✓ |  |
| 10 | FISUPRELATED | 是否评估反查对象相关对象 | char(1) | 1 | ✓ |  |
| 11 | FRELEVANCYTYPE | 反查评估类型 | varchar(20) | 20 | ✓ |  |
| 12 | FDEEP | 反查评估深度 | int | - | ✓ |  |
| 13 | FISRELATEDD | 评估相关对象默认值 | char(1) | 1 | ✓ |  |
| 14 | FISINTEGRATEDF | 评估集成对象默认值 | char(1) | 1 | ✓ |  |
| 15 | FISINTEGRATEAE | 评估集成对象是否允许修改 | char(1) | 1 | ✓ |  |
| 16 | FISUPINTEGRATEMATDF | 反查对象集成物料默认值 | char(1) | 1 | ✓ |  |
| 17 | FISUPINTEGRATEDOCDF | 反查对象集成文档默认值 | char(1) | 1 | ✓ |  |
| 18 | FISUPINTEGRATEBOMDF | 反查对象集成BOM默认值 | char(1) | 1 | ✓ |  |
| 19 | FISUPINTEGRATEMATAE | 反查对象集成物料是否允许求改 | char(1) | 1 | ✓ |  |
| 20 | FISUPINTEGRATEDOCAE | 反查对象集成文档是否允许求改 | char(1) | 1 | ✓ |  |
| 21 | FISUPINTEGRATEBOMAE | 反查对象集成BOM是否允许求改 | char(1) | 1 | ✓ |  |
| 22 | FISUPRELATEDDF | 反查对象相关对象默认值 | char(1) | 1 | ✓ |  |
| 23 | FISUPRELATEDAE | 反查对象相关对象是否允许求改 | char(1) | 1 | ✓ |  |
| 24 | FISRELATEDAE | 评估相关对象是否允许修改 | char(1) | 1 | ✓ |  |
| 25 | FISRELATEDDF | 评估相关对象是否默认勾选 | char(1) | 1 |  |  |

### 167. `T_PLM_LOG_MIDDLE` — T_PLM_LOG_MIDDLE(PLM日志中间表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FCALLER | 调用人 | int | - | ✓ |  |
| 3 | FOPERATIONCODE | 操作编码 | nvarchar(100) | 100 | ✓ |  |
| 4 | FTIME | 时间 | datetime | - |  |  |
| 5 | FCATEGORYID | 业务类型 | bigint | - | ✓ |  |
| 6 | FOBJECTS | 业务对象 | nvarchar(2000) | 2000 | ✓ |  |
| 7 | FTYPE | 日志类型 | int | - | ✓ |  |

### 168. `T_PLM_LOG_TEMP` — T_PLM_LOG_TEMP(PLM日志中间表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FCALLER | 调用人 | int | - | ✓ |  |
| 3 | FOPERATIONCODE | 操作编码 | nvarchar(100) | 100 | ✓ |  |
| 4 | FTIME | 时间 | datetime | - |  |  |
| 5 | FCATEGORYID | 业务类型 | bigint | - | ✓ |  |
| 6 | FOBJECTS | 业务对象 | nvarchar(2000) | 2000 | ✓ |  |
| 7 | FTYPE | 日志类型 | int | - | ✓ |  |

### 169. `T_PLM_MOG_EC_ADMINSETTING` — T_PLM_MOG_EC_ADMINSETTING(多组织变更通知人员配置)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSETTINGID | 分录标识 | int | - | ✓ |  |
| 2 | FORGID | 组织ID | int | - | ✓ |  |
| 3 | FITEMCLASS | 多类别字段类型 | nvarchar(72) | 72 |  |  |
| 4 | FITEM | 多类别对象标识 | bigint | - |  |  |

### 170. `T_PLM_MOG_SYS_MESSAGE` — T_PLM_MOG_SYS_MESSAGE(多组织发布系统消息)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 标识 | bigint | - | ✓ | PK |
| 2 | FRELATIONOBJECT | 关联对象 | bigint | - |  |  |
| 3 | FPUBLISHORGID | 发布组织标识 | int | - |  |  |
| 4 | FCREATORID | 发布创建人 | int | - |  |  |
| 5 | FCREATEDATE | 创建发布日期 | datetime | - |  |  |

### 171. `T_PLM_MOG_SYS_MESSAGE_L` — T_PLM_MOG_SYS_MESSAGE_L(系统消息多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 分录标识 | bigint | - | ✓ |  |
| 2 | FID | 主标识 | bigint | - |  | PK |
| 3 | FLocaleID | 语言 | int | - |  |  |
| 4 | FCONTENT | 内容 | nvarchar(500) | 500 |  |  |

### 172. `T_PLM_MOG_SYS_MSGITEM` — T_PLM_MOG_SYS_MSGITEM(多组织系统消息分录)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 消息体标识 | bigint | - |  | PK |
| 2 | FENTRYID | 消息记录标识 | bigint | - | ✓ | PK |
| 3 | FITEMOBJECT | 相关项标识 | bigint | - |  |  |
| 4 | FITEMSUGGESTION | 发表意见 | nvarchar(500) | 500 |  |  |
| 5 | FCONFIRM | 是否确认 | char(1) | 1 |  |  |

### 173. `T_PLM_MOG_SYS_MSGUSER` — T_PLM_MOG_SYS_MSGUSER(多组织消息关联的通知用户)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 消息标识 | bigint | - |  | PK |
| 2 | FENTRYID | 分录标识 | bigint | - | ✓ | PK |
| 3 | FUSERID | 用户标识 | int | - |  |  |
| 4 | FSUGGESTION | 意见 | nvarchar(500) | 500 |  |  |
| 5 | FREADED | 是否已读 | char(1) | 1 |  |  |
| 6 | FAGGREE | 是否同意 | char(1) | 1 |  |  |
| 7 | FMARKDATE | 标识处理日期 | datetime | - |  |  |

### 174. `T_PLM_OBJECT_OPERATION` — T_PLM_OBJECT_OPERATION(单据操作)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | OBJECTID | 单据ID | nvarchar(50) | 50 |  |  |
| 3 | FOPERATION | 操作标识 | bigint | - | ✓ |  |

### 175. `T_PLM_PDM_ATTACHMENT` — T_PLM_PDM_ATTACHMENT(对象附件资源)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FDATA | 数据 | image | - |  |  |
| 3 | FTYPE | 数据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FHASHSHA1 | HASH摘要 | varchar(40) | 40 | ✓ |  |

### 176. `T_PLM_PDM_BASE` — T_PLM_PDM_BASE(PDM基础对象)

- 字段 **32** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | ... | bigint | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(80) | 80 |  |  |
| 4 | FCREATORID | 创建人 | int | - | ✓ |  |
| 5 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 6 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 7 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 8 | FCATEGORYID | 业务类型 | bigint | - | ✓ |  |
| 9 | FFOLDERID | 文件夹 | bigint | - | ✓ |  |
| 10 | FLIFECIRCLESTAGE | 生命周期 | char(2) | 2 |  |  |
| 11 | FBATCH | 修改标记 | int | - | ✓ |  |
| 12 | FVERNO | 版本号 | nvarchar(50) | 50 |  |  |
| 13 | FMAXVER | 大版本序号 | int | - | ✓ |  |
| 14 | FMINVER | 小版本序号 | int | - | ✓ |  |
| 15 | FISCHECKOUT | 检出标记 | char(1) | 1 |  |  |
| 16 | FCHECKOUTOR | 检出人 | int | - | ✓ |  |
| 17 | FISFLOW | 是否在流程 | int | - | ✓ |  |
| 18 | FICON | 图标 | nvarchar(50) | 50 |  |  |
| 19 | FBASEOBJECTREF | 关联对象 | int | - | ✓ |  |
| 20 | FBUILDVER | 版次 | int | - | ✓ |  |
| 21 | FISOWNER | 拥有权 | char(1) | 1 | ✓ |  |
| 22 | FOWNERUSER | 拥有人 | int | - | ✓ |  |
| 23 | FCHANGEOBJECTID | 变更对象 | bigint | - | ✓ |  |
| 24 | FISCHANGE | 是否变更中 | char(1) | 1 | ✓ |  |
| 25 | FISCHANGEOBJECT | 是否变更对象 | char(1) | 1 | ✓ |  |
| 26 | FISVIRTUALDOC | 是否虚文档 | char(1) | 1 | ✓ |  |
| 27 | FECNFORMID | 关联变更单 | bigint | - | ✓ |  |
| 28 | FBILLSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 29 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 30 | FGLOBALSHARE | 是否全局分享 | char(1) | 1 | ✓ |  |
| 31 | FALLOWSHARE | 是否允许分享 | char(1) | 1 | ✓ |  |
| 32 | FIDENTITYKEY | 关联附图的资源标识 | varchar(36) | 36 | ✓ |  |

### 177. `T_PLM_PDM_BASEVERSION` — T_PLM_PDM_BASEVERSION(PDM基础对象版本表)

- 字段 **26** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(80) | 80 |  |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 |  |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FCATEGORYID | 业务类型 | bigint | - | ✓ |  |
| 10 | FFOLDERID | 文件夹 | bigint | - | ✓ |  |
| 11 | FLIFECIRCLESTAGE | 生命周期 | char(2) | 2 |  |  |
| 12 | FBATCH | 修改标记 | int | - | ✓ |  |
| 13 | FVERNO | 版本号 | nvarchar(50) | 50 |  |  |
| 14 | FMAXVER | 大版本序号 | int | - | ✓ |  |
| 15 | FMINVER | 小版本序号 | int | - | ✓ |  |
| 16 | FISCHECKOUT | 检出标记 | char(1) | 1 |  |  |
| 17 | FCHECKOUTOR | 检出人 | int | - | ✓ |  |
| 18 | FISFLOW | 是否在流程 | int | - | ✓ |  |
| 19 | FICON | 图标 | nvarchar(50) | 50 |  |  |
| 20 | FBASEOBJECTREF | 关联对象 | int | - | ✓ |  |
| 21 | FERPMATERIALID | ERP物料ID | int | - | ✓ |  |
| 22 | FBUILDVER | 版次 | int | - | ✓ |  |
| 23 | FERPBOMID | ERP的BOMID | int | - | ✓ |  |
| 24 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 25 | FGLOBALSHARE | 是否全局分享 | char(1) | 1 | ✓ |  |
| 26 | FALLOWSHARE | 是否允许分享 | char(1) | 1 | ✓ |  |

### 178. `T_PLM_PDM_BASEVERSION_D` — T_PLM_PDM_BASEVERSION_D(文档标准对象版本扩展)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FFILEID | 文档ID | varchar(100) | 100 | ✓ |  |
| 3 | FCHECKOUTPATH | 文档检出路径 | nvarchar(255) | 255 | ✓ |  |
| 4 | FPARTNO | 物料编码 | nvarchar(80) | 80 | ✓ |  |
| 5 | FPARTNAME | 物料名称 | nvarchar(255) | 255 | ✓ |  |
| 6 | FRELEVANTOBJECT | 文档相关对象 | nvarchar(50) | 50 | ✓ |  |
| 7 | FFILETYPE | 文件类型 | bigint | - | ✓ |  |
| 8 | FFILECATEGORY | 文档业务类型(枚举) | int | - | ✓ |  |

### 179. `T_PLM_PDM_BASE_0` — T_PLM_PDM_BASE_0(PDM基础对象扩展)

- 字段 **33** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FEXTESIONMARK | 备注标记 | char(1) | 1 |  |  |
| 3 | FTHUMBNAIL | 缩略图 | image | - |  |  |
| 4 | FGROSSWEIGHT | 毛重 | decimal(23,10) | 23 | ✓ |  |
| 5 | FERPCLSID | 生产方式 | varchar(20) | 20 |  |  |
| 6 | FWEIGHTUNITID | 重量单位 | int | - | ✓ |  |
| 7 | FNETWEIGHT | 净重 | decimal(23,10) | 23 | ✓ |  |
| 8 | FSPECIFICATION | 规格 | nvarchar(510) | 510 |  |  |
| 9 | FSIZE | 尺寸 | nvarchar(50) | 50 |  |  |
| 10 | FCBCERTIFICATION | 是否认证 | char(1) | 1 |  |  |
| 11 | FEXPIRYDATE | 失效日期 | datetime | - |  |  |
| 12 | FMODEL | 型号 | nvarchar(510) | 510 |  |  |
| 13 | FCOMMONTYPE | 通用级别 | varchar(100) | 100 |  |  |
| 14 | FDRAWNUMBER | 图号 | nvarchar(50) | 50 |  |  |
| 15 | FISFROZEN | 是否冻结 | char(1) | 1 |  |  |
| 16 | FISVIRTUALDESIGN | 是否设计虚件 | char(1) | 1 |  |  |
| 17 | FPURCHASEUNIT | 采购单位 | int | - |  |  |
| 18 | FSTOCKUNIT | 库存单位 | int | - |  |  |
| 19 | FSALEUNIT | 销售单位 | int | - |  |  |
| 20 | FEFFECTIVEDATE | 生效时间 | datetime | - |  |  |
| 21 | FREMARK | 备注 | nvarchar(255) | 255 |  |  |
| 22 | FOLDCODE | 旧编码 | nvarchar(50) | 50 |  |  |
| 23 | FCOST | 成本 | nvarchar(50) | 50 |  |  |
| 24 | FSURFACE | 表面处理 | nvarchar(50) | 50 |  |  |
| 25 | FCOLOR | 颜色 | nvarchar(50) | 50 |  |  |
| 26 | FVERDESCRIPTION | 版本描述 | nvarchar(255) | 255 |  |  |
| 27 | FERPBOMID | FERPBOMID | int | - | ✓ |  |
| 28 | FIGNOREPOSITION | 忽略的位号 | nvarchar(600) | 600 | ✓ |  |
| 29 | FISSTANDARD | 是否标准 | char(1) | 1 | ✓ |  |
| 30 | FDERIVEDNAME | 派生名称 | nvarchar(100) | 100 | ✓ |  |
| 31 | FDERIVEDPROP | 派生属性 | varchar(20) | 20 | ✓ |  |
| 32 | FBOMFLEX | BOM单据头辅助属性 | bigint | - | ✓ |  |
| 33 | FBOMFLEXCONFIG | BOM单据头辅助属性配置 | bigint | - | ✓ |  |

### 180. `T_PLM_PDM_BASE_1` — T_PLM_PDM_BASE_1(全局对象扩展_保留)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 业务对象主键 | bigint | - | ✓ | PK |
| 2 | FGLOBALMARK | 全局对象标记 | char(1) | 1 |  |  |

### 181. `T_PLM_PDM_BASE_A` — T_PLM_PDM_BASE_A(申请单标准对象扩展)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FAPPLYITEMSDATA | 申请单的项目数据 | image | - |  |  |

### 182. `T_PLM_PDM_BASE_C` — T_PLM_PDM_BASE_C(配置参数项使用)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |

### 183. `T_PLM_PDM_BASE_D` — T_PLM_PDM_BASE_D(文档标准对象扩展)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FFILEID | FFILEID | varchar(36) | 36 |  |  |
| 3 | FCHECKOUTPATH | FCHECKOUTPATH | nvarchar(255) | 255 |  |  |
| 4 | FPARTNO | 物料编码 | nvarchar(80) | 80 |  |  |
| 5 | FPARTNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 6 | FRELEVANTOBJECT | 关联对象 | nvarchar(50) | 50 | ✓ |  |
| 7 | FFILETYPE | 文件类型 | bigint | - | ✓ |  |
| 8 | FFILECATEGORY | 字段类别 | int | - | ✓ |  |
| 9 | FSTEAMFILEID | 关联流文件对象ID | bigint | - | ✓ |  |
| 10 | FISUPDATEDOC | 是否更新明细栏 | char(1) | 1 | ✓ |  |
| 11 | FREALFILENAME | 文档真实物理文件名 | nvarchar(200) | 200 | ✓ |  |

### 184. `T_PLM_PDM_BASE_E` — T_PLM_PDM_BASE_E(EBOM标准对象扩展_保留)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMAINMATERIAL | 主物料ID | bigint | - | ✓ |  |
| 3 | FCHANGESOURCE | 变更来源 | varchar(20) | 20 | ✓ |  |
| 4 | FCHANGEREASON | 变更原因 | varchar(20) | 20 | ✓ |  |
| 5 | FAPPLYORGANIZATION | 申请组织 | int | - | ✓ |  |
| 6 | FREMARK | 备注 | nvarchar(500) | 500 | ✓ |  |
| 7 | FEFFECTIVEDATE | 生效日期 | datetime | - |  |  |
| 8 | FISERPSYNSUCCESS | 是否成功推送ERP | char(1) | 1 | ✓ |  |

### 185. `T_PLM_PDM_BASE_ISSUE` — T_PLM_PDM_BASE_ISSUE(PLM业务对象分享记录表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FISSUEPKID | 标识主键 | bigint | - | ✓ |  |
| 2 | FID | 业务对象标识 | bigint | - | ✓ | PK |
| 3 | FISSUEORGID | 分享到的组织标识 | int | - | ✓ |  |
| 4 | FISSUEMAN | 分享人标识 | int | - | ✓ |  |
| 5 | FISSUEDATE | 分享时间 | datetime | - | ✓ |  |

### 186. `T_PLM_PDM_BASE_L` — T_PLM_PDM_BASE_L(PDM基础对象多语言)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 5 | FMATERIALQUALITY | 材质 | nvarchar(50) | 50 |  |  |
| 6 | FVERDESCRIPTION | 版本描述 | nvarchar(255) | 255 |  |  |

### 187. `T_PLM_PDM_BASE_M` — T_PLM_PDM_BASE_M(物料标准对象扩展_保留)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FINVENTORYB | ERP物料库存 | bigint | - | ✓ |  |
| 3 | FERPPRICE | 本期余额加权平均值 | decimal(23,10) | 23 | ✓ |  |
| 4 | FERPMATERIALID | 制造物料 | int | - | ✓ |  |
| 5 | FPURCHASECYCLE | 采购周期 | int | - | ✓ |  |
| 6 | FMATERIALGROUP | 物料分组 | int | - | ✓ |  |
| 7 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 8 | FGOODSTYPE | 存货类别 | int | - | ✓ |  |
| 9 | FECATTACHMENT | 变更主文件 | varchar(36) | 36 | ✓ |  |
| 10 | FMATERIALTYPE | 物料种类 | varchar(20) | 20 | ✓ |  |
| 11 | FCOMPONENTNUM | 组件数量 | int | - | ✓ |  |
| 12 | FDERIVEDSETID | 派生集 | bigint | - | ✓ |  |
| 13 | FDERIVEDTYPE | 派生类型 | varchar(20) | 20 | ✓ |  |
| 14 | FERPTEMMATERIALID | 制造模板物料 | int | - | ✓ |  |

### 188. `T_PLM_PDM_BASE_P` — T_PLM_PDM_BASE_P(产品拆分表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FASSOCIATEFOLDER | FASSOCIATEFOLDER | bigint | - | ✓ |  |

### 189. `T_PLM_PDM_BASE_R` — T_PLM_PDM_BASE_R(对象关系标准对象扩展)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMAINRELATION | 主对象ID | bigint | - |  |  |
| 3 | FMAINRELATION11 | FMAINRELATION11 | bigint | - | ✓ |  |

### 190. `T_PLM_PDM_BASE_T` — T_PLM_PDM_BASE_T(任务扩展表)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FPROJECT | 所属项目 | bigint | - | ✓ |  |
| 3 | FPARENTTASK | 父任务 | bigint | - | ✓ |  |
| 4 | FTSKDURATION | 工期 | decimal(23,10) | 23 | ✓ |  |
| 5 | FTSKPERCENTCOMPLETE | 进度 | decimal(23,10) | 23 | ✓ |  |
| 6 | FTSKENDTIME | 结束时间 | datetime | - |  |  |
| 7 | FTSKPLANNEDST | 计划开始时间 | datetime | - |  |  |
| 8 | FTSKPLANNEDED | 计划结束时间 | datetime | - |  |  |
| 9 | FTSKSTARTTIME | 开始时间 | datetime | - |  |  |
| 10 | FOUTLINENUMBER | 任务层次顺序 | nvarchar(50) | 50 | ✓ |  |
| 11 | FOUTLINELEVEL | 大纲层级 | nvarchar(50) | 50 | ✓ |  |
| 12 | FREQUIREMENT | 要求 | varchar(255) | 255 | ✓ |  |
| 13 | FISSTART | 是否已启动 | char(1) | 1 |  |  |
| 14 | FISEND | 是否已结束 | char(1) | 1 |  |  |
| 15 | FORDER | WBS排序 | int | - | ✓ |  |
| 16 | FMILESTONE | 是否是里程碑 | char(1) | 1 | ✓ |  |

### 191. `T_PLM_PDM_BASE_X` — T_PLM_PDM_BASE_X(项目拆分表)

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FSCHEDULETYPE | 调度方式 | varchar(20) | 20 | ✓ |  |
| 3 | FMODELFLAG | 模板标记 | char(1) | 1 | ✓ |  |
| 4 | FCALENDARID | 日历 | int | - | ✓ |  |
| 5 | FSTATMODE | 进度计算方式 | varchar(20) | 20 | ✓ |  |
| 6 | FPLANNEDED | 计划结束时间 | datetime | - |  |  |
| 7 | FSTARTTIME | 开始时间 | datetime | - |  |  |
| 8 | FENDTIME | 结束时间 | datetime | - |  |  |
| 9 | FPLANNEDST | 计划开始时间 | datetime | - |  |  |
| 10 | FTARGET | 目标 | nvarchar(255) | 255 | ✓ |  |
| 11 | FROLEMODEL | 权限模型 | xml | - |  |  |
| 12 | FDURATION | 工期 | decimal(23,10) | 23 | ✓ |  |
| 13 | FPRECENTCOMPLETE | 进度 | decimal(23,10) | 23 | ✓ |  |
| 14 | FPRJIMAGE | 项目图标 | image | - |  |  |
| 15 | FPRJLEVEL | 级别 | varchar(20) | 20 | ✓ |  |
| 16 | FPRJRISKRATING | 风险评级 | varchar(20) | 20 | ✓ |  |
| 17 | FPRJSTATUS | 状态 | varchar(20) | 20 | ✓ |  |
| 18 | FPROJECTTEMP | 项目模板 | bigint | - | ✓ |  |
| 19 | FPRJSOURCE | 来源 | varchar(20) | 20 | ✓ |  |
| 20 | FRDPRJSOURCE | 研发项目来源 | varchar(20) | 20 | ✓ |  |
| 21 | FCOOPERATION | 研发项目合作形式 | varchar(20) | 20 | ✓ |  |
| 22 | FACHIEVEMENTS | 研发项目成果形式 | varchar(20) | 20 | ✓ |  |
| 23 | FECONOMICGOALS | 研发项目技术经济目标 | varchar(20) | 20 | ✓ |  |
| 24 | FROIC | 投资回报率 | decimal(23,10) | 23 | ✓ |  |

### 192. `T_PLM_PDM_PHYSICALFILE` — T_PLM_PDM_PHYSICALFILE(物理文件)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFILEID | 文件标识 | varchar(36) | 36 | ✓ |  |
| 2 | FMasterID | 组织中标识 | varchar(36) | 36 | ✓ |  |
| 3 | FFILENAME | 文件名称 | nvarchar(255) | 255 |  |  |
| 4 | FFILEPATH | 导入时文件位置 | nvarchar(255) | 255 |  |  |
| 5 | FFILEHASH | 文件SHA1 | nvarchar(40) | 40 |  |  |
| 6 | FFILESTATE | 文件状态 | int | - | ✓ |  |
| 7 | FWAREHOUSEID | 文件存储的电子仓库标识 | int | - | ✓ |  |
| 8 | FFILESIZE | 文件大小 | int | - | ✓ |  |
| 9 | FCREATORID | 文件创建者 | int | - | ✓ |  |
| 10 | FSMALLTHUMBNAIL | 文件缩略小图 | image | - |  |  |
| 11 | FBIGTHUMBNAIL | 文件缩略大图 | image | - |  |  |
| 12 | FFILESIZETEXT | 文件大小（KB） | nvarchar(100) | 100 |  |  |

### 193. `T_PLM_PDM_STEAMFILE` — T_PLM_PDM_STEAMFILE（流文件表）

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FFILESTEAM | 流文件数据 | image | - |  |  |

### 194. `T_PLM_PDM_SYNC_INFO` — T_PLM_PDM_SYNC_INFO(PLM同步数据相关信息)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FERPID | PLM数据标识 | int | - | ✓ |  |
| 4 | FPLMID | 数据标识 | int | - | ✓ |  |
| 5 | FPLMMODIFYDATE | PLM最后修改时间 | datetime | - |  |  |
| 6 | FUPDATEDATE | 同步操作时间 | datetime | - |  |  |
| 7 | FERPMODIFYDATE | ERP最后修改时间 | datetime | - |  |  |
| 8 | FSTATUS | 同步状态 | char(1) | 1 | ✓ |  |

### 195. `T_PLM_STD_ASSOCIATEDOBJECT` — T_PLM_STD_ASSOCIATEDOBJECT(影响评估配置)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FCATEGORY | 业务类型 | bigint | - | ✓ |  |
| 4 | FISASSESSORIGIN | 是否评估上层 | char(1) | 1 | ✓ |  |
| 5 | FISINTEGRATED | 是否评估集成对象 | char(1) | 1 | ✓ |  |
| 6 | FISINTEGRATEDORIGIN | 是否评估集成对象对象 | char(1) | 1 | ✓ |  |
| 7 | FISRELATED | 是否评估相关对象 | char(1) | 1 | ✓ |  |

### 196. `T_PLM_STD_ATTACHMENT` — T_PLM_STD_ATTACHMENT(PLM附件)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 关联单据ID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FATTACHOBJECT | 文档对象ID | bigint | - | ✓ |  |
| 4 | FTYPE | 附件类型 | varchar(20) | 20 | ✓ |  |

### 197. `T_PLM_STD_BOMBULKEDIT` — T_PLM_STD_BOMBULKEDIT(批量修改表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(50) | 50 | ✓ |  |
| 4 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FEXECUTORID | 执行人 | int | - | ✓ |  |
| 8 | FEXECUTEDATE | 执行日期 | datetime | - |  |  |
| 9 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 10 | FBULKEDITDETAILXML | 批量修改明细 | xml | - |  |  |

### 198. `T_PLM_STD_BUSCOL` — T_PLM_STD_BUSCOL(业务协同配置表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FPRODUCTIONORDER | 生产订单对应字段 | varchar(30) | 30 | ✓ |  |
| 3 | FSALECONTRACT | 销售合同对应字段 | varchar(30) | 30 | ✓ |  |
| 4 | FPURCHASEAPPLY | 采购申请单对应字段 | varchar(30) | 30 | ✓ |  |
| 5 | FOUTSOURCINGORDER | 委外订单对应字段 | varchar(30) | 30 | ✓ |  |
| 6 | FPRJSALECONTRACT | 项目对应字段（销售合同） | varchar(30) | 30 | ✓ |  |
| 7 | FPRJPURCHASEAPPLY | 项目对应字段（采购申请单） | varchar(30) | 30 | ✓ |  |
| 8 | FPRJPRODUCTIONORDER | 项目对应字段（生产订单） | varchar(30) | 30 | ✓ |  |
| 9 | FPRJOUTSOURCINGORDER | 项目对应字段（委外订单） | varchar(30) | 30 | ✓ |  |
| 10 | FSALEORDER | 销售订单对应字段 | varchar(30) | 30 | ✓ |  |
| 11 | FPRJSALEORDER | 项目对应字段 | varchar(30) | 30 | ✓ |  |

### 199. `T_PLM_STD_CHECK` — T_PLM_STD_CHECK(检查项)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(80) | 80 | ✓ |  |
| 4 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FGROUPTEMP | 临时分组字段 | bigint | - | ✓ |  |

### 200. `T_PLM_STD_CHECKRELATION` — T_PLM_STD_CHECKRELATION(检查项关系)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FCHECKID | 检查项id | int | - | ✓ |  |
| 4 | FRELATIONID | 项目或任务ID | int | - | ✓ |  |
| 5 | FTYPE | 关联类型 | char(1) | 1 | ✓ |  |
| 6 | FSTATUS | 是否通过 | char(1) | 1 | ✓ |  |

### 201. `T_PLM_STD_CHECKRLOG` — T_PLM_STD_CHECKRLOG(检查项日志记录表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 4 | FMODIFYDATE | 修改时间 | datetime | - |  |  |
| 5 | FREMARK | 备注 | nvarchar(510) | 510 | ✓ |  |
| 6 | FCHECKBOX | 是否标记 | char(1) | 1 | ✓ |  |

### 202. `T_PLM_STD_CHECK_L` — T_PLM_STD_CHECK_L(检查项多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | FNAME | nvarchar(50) | 50 | ✓ |  |

### 203. `T_PLM_STD_DATASOUCE` — T_PLM_STD_DATASOUCE(PLM数据源表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FMasterID | FMasterID | varchar(36) | 36 | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(50) | 50 | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(200) | 200 | ✓ |  |
| 5 | FSQL | 视图SQL | nvarchar(2000) | 2000 | ✓ |  |
| 6 | FDATASOURCE | 数据源单据 | nvarchar(50) | 50 |  |  |
| 7 | FDATASOURCENAME | 数据源名称 | nvarchar(50) | 50 | ✓ |  |

### 204. `T_PLM_STD_DBOMMATERIAL` — T_PLM_STD_DBOMMATERIAL(DBOM与物料关系表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FVIRTUALMATERIALID | 虚拟物料ID | bigint | - | ✓ |  |
| 4 | FMATERIALID | 物料ID | bigint | - | ✓ |  |

### 205. `T_PLM_STD_DBOMPUSHS` — T_PLM_STD_DBOMPUSHS(DBOM生成EBOM历史记录)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FDBOMID | DBOM | int | - | ✓ |  |
| 3 | FCREATORID | 创建人 | int | - | ✓ |  |
| 4 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 5 | FMATERIALID | 物料ID | int | - | ✓ |  |

### 206. `T_PLM_STD_DERIVEDSET` — T_PLM_STD_DERIVEDSET(派生集表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FDERIVEDNAME | 派生名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FMAINPRODUCT | 主产品 | bigint | - | ✓ |  |

### 207. `T_PLM_STD_DERIVEDSETENTITY` — T_PLM_STD_DERIVEDSETENTITY(派生集派生产品表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FROWID | 行ID | nvarchar(100) | 100 | ✓ |  |
| 4 | FPARENTROWID | 父行ID | nvarchar(100) | 100 | ✓ |  |
| 5 | FROWEXPANDTYPE | 行展开类型 | nvarchar(100) | 100 | ✓ |  |
| 6 | FDERIVEDPRODUCT | 派生产品 | bigint | - | ✓ |  |

### 208. `T_PLM_STD_DS_HZBOM` — T_PLM_STD_DS_HZBOM(汇总BOM数据源)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FSERIAL | 序列 | nvarchar(50) | 50 | ✓ |  |
| 3 | FMATERIAL | 物料 | bigint | - | ✓ |  |
| 4 | FASSSEMBLYPOSITION | 装配位置 | nvarchar(50) | 50 | ✓ |  |
| 5 | FBOMNUMBER | 数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FRADIX | 基数 | decimal(23,10) | 23 | ✓ |  |
| 7 | FWASTE | 损耗率 | decimal(23,10) | 23 | ✓ |  |
| 8 | FKEY | 数据源KEY | nvarchar(50) | 50 | ✓ |  |
| 9 | FORDER | 排序 | int | - | ✓ |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |

### 209. `T_PLM_STD_EBOMSNAPSHOOT` — T_PLM_STD_EBOMSNAPSHOOT(EBOM快照表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FROWID | 行ID | nvarchar(50) | 50 | ✓ |  |
| 4 | FPARENTROWID | 父行ID | nvarchar(50) | 50 | ✓ |  |
| 5 | FDBOMID | DBOMID | int | - | ✓ |  |
| 6 | FMATERIALID | 生成物料ID | int | - | ✓ |  |

### 210. `T_PLM_STD_ECN_OBJECTS` — T_PLM_STD_ECN_OBJECTS(变更执行单变更对象表)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FROWID | FROWID | nvarchar(50) | 50 | ✓ |  |
| 4 | FPARENTROWID | FPARENTROWID | nvarchar(50) | 50 | ✓ |  |
| 5 | FSOURCEOBJECTID | 旧版业务对象ID | bigint | - | ✓ |  |
| 6 | FTARGETOBJECTID | 新版业务对象ID | bigint | - | ✓ |  |
| 7 | FCHANGEWAY | 变更方式 | varchar(20) | 20 | ✓ |  |
| 8 | FUPGRADEVERTYPE | 升版类别 | varchar(20) | 20 | ✓ |  |
| 9 | FISEFFECTIVE | 是否生效 | char(1) | 1 | ✓ |  |
| 10 | FSPECIALVERNO | 指定升版版本号 | nvarchar(50) | 50 | ✓ |  |
| 11 | FSPECIALMAXVER | 指定升版大版本 | int | - | ✓ |  |
| 12 | FSPECIALMINVER | 指定升版小版本 | int | - | ✓ |  |
| 13 | FSOURCEOBJECTVERSIONID | 源对象版本ID | bigint | - | ✓ |  |
| 14 | FTARGETOBJECTVERSIONID | 目标对象版本ID | bigint | - | ✓ |  |
| 15 | FROWEXPANDTYPE | 行类型 | nvarchar(50) | 50 | ✓ |  |
| 16 | FISCREATENEW | 是否创建新版对象 | char(1) | 1 | ✓ |  |

### 211. `T_PLM_STD_ECN_PARTICIPANTOR` — T_PLM_STD_ECN_PARTICIPANTOR(变更执行单参与人表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | 执行ID | bigint | - | ✓ | PK |
| 3 | FPARTICIPATUSERIDS | 用户ID | int | - | ✓ |  |

### 212. `T_PLM_STD_ECR_OBJ` — T_PLM_STD_ECR_OBJ(变更申请单变更对象)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FBASEOBJECT | 变更对象 | bigint | - | ✓ |  |
| 4 | FENTRYICON | 图标 | nvarchar(50) | 50 | ✓ |  |

### 213. `T_PLM_STD_ECS_CONFIG` — T_PLM_STD_ECS_CONFIG(变更方案配置表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FALLOWADMINUPDATE | 允许负责人修改 | char(1) | 1 | ✓ |  |
| 4 | FALLOWUSERUPDATE | 允许参与人修改 | char(1) | 1 | ✓ |  |
| 5 | FCATEGORY | 业务类型 | bigint | - | ✓ |  |

### 214. `T_PLM_STD_ECS_OBJECTS` — T_PLM_STD_ECS_OBJECTS(变更方案变更对象表)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 变更方案ID | bigint | - | ✓ | PK |
| 2 | FEntryID | 主键ID | bigint | - | ✓ |  |
| 3 | FCHANGEOBJECT | 变更对象ID | bigint | - | ✓ |  |
| 4 | FCHANGEWAY | 变更方式 | varchar(20) | 20 | ✓ |  |
| 5 | FCHANGECONTENT | 变更内容 | varchar(20) | 20 | ✓ |  |
| 6 | FTARGETMATERIAL | 目标物料 | bigint | - | ✓ |  |
| 7 | FCHANGEREMARK | 变更备注 | nvarchar(255) | 255 | ✓ |  |
| 8 | FECN | 变更执行单ID | bigint | - | ✓ |  |
| 9 | FSOURCEOBJECT | 源变更对象ID | bigint | - | ✓ |  |
| 10 | FSOURCECHANGEWAY | 源变更对象变更方式 | varchar(20) | 20 | ✓ |  |
| 11 | FDATATYPE | 数据类型 | varchar(20) | 20 | ✓ |  |
| 12 | FISAFFECT | 是否影响对象 | char(1) | 1 | ✓ |  |
| 13 | FAFFECTTYPE | 影响类型 | varchar(20) | 20 | ✓ |  |
| 14 | FROWEXPANDTYPE | 行类型 | nvarchar(50) | 50 | ✓ |  |

### 215. `T_PLM_STD_EC_ASSIGN` — T_PLM_STD_EC_ASSIGN(变更单执行人表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FEntryID | 关联ECNID | bigint | - | ✓ |  |
| 3 | FASSIGN | 执行人 | int | - | ✓ |  |

### 216. `T_PLM_STD_EC_ITEM` — T_PLM_STD_EC_ITEM(变更对象表)

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 关联变更单据ID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FROWID | 行内码 | nvarchar(50) | 50 | ✓ |  |
| 4 | FPARENTROWID | 父级内码 | nvarchar(50) | 50 | ✓ |  |
| 5 | FROWEXPANDTYPE | 行类型 | nvarchar(50) | 50 | ✓ |  |
| 6 | FBASEOBJECT | 变更对象标识 | int | - | ✓ |  |
| 7 | FOBJECTNEWVERNO | 变更对象新版本号 | nvarchar(50) | 50 | ✓ |  |
| 8 | FITEMTYPE | 变更项类型 | varchar(20) | 20 | ✓ |  |
| 9 | FDESCRIPTION | 修改描述 | nvarchar(1000) | 1000 | ✓ |  |
| 10 | FOPERATION | 执行描述 | xml | - |  |  |
| 11 | FISFINISH | 是否完成 | char(1) | 1 | ✓ |  |
| 12 | FOBJECTMAXVER | 变更对象新大版本 | int | - | ✓ |  |
| 13 | FOBJECTMINVER | 变更对象新小版本 | int | - | ✓ |  |
| 14 | FOBJECTBUILDVER | 变更对象新版次 | int | - | ✓ |  |
| 15 | FOBJECTTYPE | 变更对象类型 | varchar(20) | 20 | ✓ |  |
| 16 | FREFVERSIONID | 变更对象原版本标识 | int | - | ✓ |  |
| 17 | FISEFFECTIVE | 是否生效 | char(1) | 1 | ✓ |  |
| 18 | FSYNCERPMODE | 下推方式 | varchar(20) | 20 | ✓ |  |
| 19 | FSYNCERPTIME | 生效时间 | datetime | - |  |  |
| 20 | FINVENTORY | 库存 | nvarchar(500) | 500 | ✓ |  |
| 21 | FERPBILLCODE | ERP单据编码 | varchar(200) | 200 | ✓ |  |
| 22 | FISSYNC | 是否下推 | char(1) | 1 | ✓ |  |
| 23 | FNEWVERSIONID | 变更对象新版本标识 | bigint | - | ✓ |  |
| 24 | FISAUTOGENERATE | 自动生成变更 | char(1) | 1 | ✓ |  |

### 217. `T_PLM_STD_HW_CONFIG` — T_PLM_STD_HW_CONFIG(鹰眼数据报表配置项)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FTIMESCOPE | 默认时间范围 | int | - | ✓ |  |

### 218. `T_PLM_STD_MARKFILE` — T_PLM_STD_MARKFILE(文档签注记录表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FFLOWID | 流程标识ID | nvarchar(50) | 50 | ✓ |  |
| 4 | FMARKVERSION | 签注版本 | nvarchar(50) | 50 | ✓ |  |
| 5 | FMARKERID | 签注人ID | int | - | ✓ |  |
| 6 | FMARKDATE | 签注时间 | datetime | - |  |  |
| 7 | FLASTMODIFIERID | 最后修改ID | int | - | ✓ |  |
| 8 | FLASTMODIFYDATE | 最后修改时间 | datetime | - |  |  |
| 9 | FSOURCEFILEID | 源文件ID | varchar(36) | 36 | ✓ |  |
| 10 | FMARKFILEID | 签注文件ID | varchar(36) | 36 | ✓ |  |

### 219. `T_PLM_STD_MAT_SYNC_REF` — T_PLM_STD_MAT_SYNC_REF(BOM同步关联物料相关信息)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FMATERIALID | PLM物料标识 | int | - | ✓ |  |
| 4 | FBOMID | PLM BOM单标识 | int | - | ✓ |  |
| 5 | FSTATUS | 记录执行状态 | char(1) | 1 | ✓ |  |
| 6 | FSYNCHRONIZEDATE | 同步记录时间 | datetime | - |  |  |
| 7 | FEXECUTEDATE | 处理信息时间 | datetime | - |  |  |

### 220. `T_PLM_STD_NOTIFYMAN` — T_PLM_STD_NOTIFYMAN(消息接收人)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FTARGET | 接收人 | int | - | ✓ |  |

### 221. `T_PLM_STD_PRELINKVERSION` — T_PLM_STD_PRELINKVERSION(前置任务)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FTYPE | 类型 | varchar(20) | 20 | ✓ |  |
| 4 | FLINKLAG | 延搁时间 | decimal(23,10) | 23 | ✓ |  |
| 5 | FLAGFORMAT | 延搁时间类型 | int | - | ✓ |  |
| 6 | FPREDECESSORUID | 前置任务 | bigint | - | ✓ |  |

### 222. `T_PLM_STD_PRJ_AUTHINFO` — T_PLM_STD_PRJ_AUTHINFO(授权信息)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FENTRYID | varchar(36) | 36 | ✓ | PK |
| 2 | FOBJECTENTRYID | 权限对象ID | nvarchar(50) | 50 | ✓ |  |
| 3 | FAUTHORIZERID | 授权对象ID | nvarchar(50) | 50 | ✓ |  |
| 4 | FAUTHSTATUS | 授权状态 | varchar(20) | 20 | ✓ |  |
| 5 | FRESOURCEID | 资源 | varchar(100) | 100 | ✓ |  |
| 6 | FOPERATIONID | 操作 | varchar(100) | 100 | ✓ |  |

### 223. `T_PLM_STD_PRJ_AUTHPERM` — T_PLM_STD_PRJ_AUTHPERM(项目权限表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FCATEGORYID | 业务类型 | bigint | - | ✓ |  |
| 4 | FSTAGE | 命周期状态 | bigint | - | ✓ |  |
| 5 | FOBJECTENTRYID | 权限对象id | nvarchar(100) | 100 | ✓ |  |
| 6 | FPROJECT | 项目id | bigint | - | ✓ |  |

### 224. `T_PLM_STD_PRJ_CALDATA` — T_PLM_STD_PRJ_CALDATA(PLM工作日历明细)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FEntryID | FEntryID | int | - | ✓ |  |
| 3 | FSeq | 顺序 | int | - | ✓ |  |
| 4 | FPRIORITYID | 优先级 | int | - | ✓ |  |
| 5 | FRULETYPE | 规则类型 | varchar(20) | 20 | ✓ |  |
| 6 | FDATESTYLE | 日期类型 | varchar(20) | 20 | ✓ |  |
| 7 | FISWORKTIME | 是否工作 | char(1) | 1 | ✓ |  |
| 8 | FFIXDATE | 日期 | datetime | - |  |  |
| 9 | FWEEKID | 周 | varchar(20) | 20 | ✓ |  |
| 10 | FDAYID | 日 | varchar(20) | 20 | ✓ |  |
| 11 | FMONTHID | 月 | varchar(20) | 20 | ✓ |  |
| 12 | FWORKHOURS | 工作小时数 | decimal(23,10) | 23 | ✓ |  |
| 13 | FPERIODSTART1 | 上午开始时间 | datetime | - |  |  |
| 14 | FPERIODEND1 | 上午结束时间 | datetime | - |  |  |
| 15 | FPERIODSTART2 | 下午开始时间 | datetime | - |  |  |
| 16 | FPERIODEND2 | 下午结束时间 | datetime | - |  |  |
| 17 | FTEAMTIMEID | 班制 | int | - | ✓ |  |

### 225. `T_PLM_STD_PRJ_CALRULE` — T_PLM_STD_PRJ_CALRULE(PLM工作日历)

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FMasterId | FMasterId | int | - | ✓ |  |
| 3 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 4 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 5 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 6 | FEFFECTDATE | 生效日期 | datetime | - |  |  |
| 7 | FEXPIREDATE | 失效日期 | datetime | - |  |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 13 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 14 | FDOCUMENTSTATUS | 数据状态 | varchar(1) | 1 | ✓ |  |
| 15 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 16 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 17 | FFORBIDSTATUS | 禁用状态 | varchar(1) | 1 | ✓ |  |
| 18 | FCALTYPE | 日历类型 | char(1) | 1 | ✓ |  |
| 19 | FISTEMP | 模板标记 | char(1) | 1 | ✓ |  |
| 20 | FPROJECT | 所属项目 | bigint | - | ✓ |  |

### 226. `T_PLM_STD_PRJ_CALRULE_L` — T_PLM_STD_PRJ_CALRULE_L(PLM工作日历多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 227. `T_PLM_STD_PRJ_CHANGEORDER` — T_PLM_STD_PRJ_CHANGEORDER(项目变更入口单据表)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FFormId | 单据ID | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNONAME | 单据名称 | nvarchar(255) | 255 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 5 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 6 | FFLOWTYPE | 单据类型 | int | - | ✓ |  |
| 7 | FREMARKS | 变更备注 | nvarchar(255) | 255 | ✓ |  |
| 8 | FCONTENT | 变更原因 | nvarchar(255) | 255 | ✓ |  |
| 9 | FPLAN | 项目计划 | char(1) | 1 | ✓ |  |
| 10 | FTEAM | 项目团队 | char(1) | 1 | ✓ |  |
| 11 | FCONYROL | 项目执行监控 | char(1) | 1 | ✓ |  |
| 12 | FCREATORID | 创建人 | int | - | ✓ |  |
| 13 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 14 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 15 | FMODIFYDATE | 修改时间 | datetime | - |  |  |

### 228. `T_PLM_STD_PRJ_CHECKOUTPUT` — T_PLM_STD_PRJ_CHECKOUTPUT(输出成果要求单据)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FOUTPUTTYPE | 输出成果类型 | varchar(20) | 20 | ✓ |  |
| 4 | FOUTPUTCATEGORY | 输出分类 | bigint | - | ✓ |  |
| 5 | FCONTROLITEM | 判断项 | varchar(20) | 20 | ✓ |  |
| 6 | FCONDITION | 判断条件 | varchar(20) | 20 | ✓ |  |
| 7 | FLIFECYCLESTAGE | 生命周期判断值 | bigint | - | ✓ |  |
| 8 | FNUMBER | 数量判断值 | int | - | ✓ |  |

### 229. `T_PLM_STD_PRJ_DOCNAME` — T_PLM_STD_PRJ_DOCNAME(项目文档命名规则)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FCHECKCODE | 使用编码 | char(1) | 1 | ✓ |  |
| 3 | FCHECKNAME | 使用名称 | char(1) | 1 | ✓ |  |
| 4 | FCUSTOMTEXT | 自定义文本 | nvarchar(100) | 100 | ✓ |  |
| 5 | FCATEGORYID | 业务类型id | bigint | - | ✓ |  |

### 230. `T_PLM_STD_PRJ_FOLDERCFG` — T_PLM_STD_PRJ_FOLDERCFG(文件夹规划表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FROWID | 行ID | nvarchar(50) | 50 | ✓ |  |
| 3 | FPARENTROWID | 父ID | nvarchar(50) | 50 | ✓ |  |
| 4 | FFOLDER | 文件夹 | bigint | - | ✓ |  |
| 5 | FFOLDERPARENT | 父文件夹 | bigint | - | ✓ |  |
| 6 | FPROJECT | 所属项目 | bigint | - | ✓ |  |
| 7 | FDEFAULT | 是否默认 | int | - | ✓ |  |

### 231. `T_PLM_STD_PRJ_INOUTRELATION` — T_PLM_STD_PRJ_INOUTRELATION(输入输出关系)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FOBJECT | 对象 | bigint | - | ✓ |  |
| 4 | FINPUTSOURCE | 输入来源 | nvarchar(200) | 200 | ✓ |  |
| 5 | FOUTTEMP | 输出模板 | nvarchar(200) | 200 | ✓ |  |
| 6 | FISPRJ | 是否项目 | char(1) | 1 | ✓ |  |
| 7 | FINFOLDERID | 输入文件夹 | bigint | - | ✓ |  |
| 8 | FOUTFOLDERID | 输出文件夹 | bigint | - | ✓ |  |

### 232. `T_PLM_STD_PRJ_INOUTVERSION` — T_PLM_STD_PRJ_INOUTVERSION(项目输入输出版本记录表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FRELATIONID | 关系Id | nvarchar(100) | 100 | ✓ |  |
| 4 | FVERNO | 版本号 | nvarchar(100) | 100 | ✓ |  |
| 5 | FBUILDVER | 版次号 | nvarchar(100) | 100 | ✓ |  |
| 6 | FOBJECTID | 项目或任务ID | nvarchar(100) | 100 | ✓ |  |
| 7 | FRELATIONTYPE | 类型 | nvarchar(100) | 100 | ✓ |  |
| 8 | FLIFECIRCLESTAGE | 生命周期值 | nvarchar(100) | 100 | ✓ |  |
| 9 | FISSTART | 是否是初始版本 | nvarchar(100) | 100 | ✓ |  |

### 233. `T_PLM_STD_PRJ_MONIROLE` — T_PLM_STD_PRJ_MONIROLE(项目监控角色)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FROLEID | 角色id | int | - | ✓ |  |

### 234. `T_PLM_STD_PRJ_NOTIFYCFG` — T_PLM_STD_PRJ_NOTIFYCFG(消息通知配置刘表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FTYPE | 通知类型 | nvarchar(20) | 20 | ✓ |  |
| 4 | FNOTIFYOBJ | 通知对象 | varchar(20) | 20 | ✓ |  |
| 5 | FCONDITION | 通知条件 | varchar(20) | 20 | ✓ |  |
| 6 | FLEADTIME | 提前时间 | decimal(23,10) | 23 | ✓ |  |
| 7 | FLEADTIMEUNIT | 提前时间单位 | varchar(20) | 20 | ✓ |  |
| 8 | FINTERVALTIME | 间隔时间 | decimal(23,10) | 23 | ✓ |  |
| 9 | FINTERVALTIMEUNIT | 间隔时间单位 | varchar(20) | 20 | ✓ |  |
| 10 | FWAY | 通知方式 | varchar(20) | 20 | ✓ |  |
| 11 | FLIFESTAGEID | 生命周期id | bigint | - | ✓ |  |

### 235. `T_PLM_STD_PRJ_OUTVERSION` — T_PLM_STD_PRJ_OUTVERSION(输出成功要求)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FOUTPUTTYPE | 输出类型 | varchar(20) | 20 | ✓ |  |
| 4 | FOUTPUTCATEGORY | 输出分类 | bigint | - | ✓ |  |
| 5 | FCONTROLITEM | 判断项 | varchar(20) | 20 | ✓ |  |
| 6 | FCONDITION | 条件 | varchar(20) | 20 | ✓ |  |
| 7 | FLIFECYCLESTAGE | 生命周期判断值 | bigint | - | ✓ |  |
| 8 | FNUMBER | 数量判断值 | int | - | ✓ |  |

### 236. `T_PLM_STD_PRJ_PRELINK` — T_PLM_STD_PRJ_PRELINK(前置任务单据体)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FTYPE | 类型 | varchar(20) | 20 | ✓ |  |
| 4 | FLINKLAG | 延隔时间 | decimal(23,10) | 23 | ✓ |  |
| 5 | FLAGFORMAT | 延隔时间类型 | int | - | ✓ |  |
| 6 | FPREDECESSORUID | 前置任务 | bigint | - | ✓ |  |

### 237. `T_PLM_STD_PRJ_PROJECTTEAM` — T_PLM_STD_PRJ_PROJECTTEAM(项目团队关系)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FPROJECTID | 项目或任务id | nvarchar(50) | 50 | ✓ |  |
| 4 | FTEAMRELATIONID | 团队关系id | nvarchar(50) | 50 | ✓ |  |

### 238. `T_PLM_STD_PRJ_SCONVERT` — T_PLM_STD_PRJ_SCONVERT(任务阶段转换记录表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FPROJECTID | 项目id | bigint | - | ✓ |  |
| 3 | FBEFORESTAGE | 起始阶段 | nvarchar(100) | 100 | ✓ |  |
| 4 | FAFTERSTAGE | 转换阶段 | nvarchar(100) | 100 | ✓ |  |
| 5 | FTASKID | 任务id | bigint | - | ✓ |  |

### 239. `T_PLM_STD_PRJ_STAGEMODE` — T_PLM_STD_PRJ_STAGEMODE(任务阶段转换执行方式单据)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FSTAGECHANGEMODE | 执行方式 | varchar(20) | 20 | ✓ |  |
| 4 | FSTARTSTAGE | 生命周期阶段(从) | bigint | - | ✓ |  |
| 5 | FTO | 连接符 | nvarchar(50) | 50 | ✓ |  |
| 6 | FENDSTAGE | 生命周期阶段(到) | bigint | - | ✓ |  |

### 240. `T_PLM_STD_PRJ_STAGEVERSION` — T_PLM_STD_PRJ_STAGEVERSION(任务阶段转换方式)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FSTARTSTAGE | 生命周期阶段（从） | bigint | - | ✓ |  |
| 4 | FTO | 到 | nvarchar(50) | 50 | ✓ |  |
| 5 | FENDSTAGE | 生命周期阶段（到） | bigint | - | ✓ |  |
| 6 | FSTAGECHANGEMODE | 执行方式 | varchar(20) | 20 | ✓ |  |

### 241. `T_PLM_STD_PRJ_TEAMUSER` — T_PLM_STD_PRJ_TEAMUSER(项目团队关系-人员)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FSYSTEMUSER | 人员 | int | - | ✓ |  |

### 242. `T_PLM_STD_PRJ_WORKFLOW` — T_PLM_STD_PRJ_WORKFLOW(工作流管控)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FWORKFLOWTYPE | 工作流类型 | varchar(20) | 20 | ✓ |  |
| 4 | FTMPID | 流程模板Id | bigint | - | ✓ |  |
| 5 | FSTARTSTAGE | 生命周期阶段(从) | bigint | - | ✓ |  |
| 6 | FTO | 连接符 | nvarchar(50) | 50 | ✓ |  |
| 7 | FENDSTAGE | 生命周期阶段(到) | bigint | - | ✓ |  |

### 243. `T_PLM_STD_PRJ_WORKVERSION` — T_PLM_STD_PRJ_WORKVERSION(工作流管控)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FWORKFLOWTYPE | 工作流类型 | varchar(20) | 20 | ✓ |  |
| 4 | FSTARTSTAGE | 生命周期阶段（从） | bigint | - | ✓ |  |
| 5 | FTO | 到 | nvarchar(50) | 50 | ✓ |  |
| 6 | FENDSTAGE | 生命周期阶段（到） | bigint | - | ✓ |  |
| 7 | FTMPID | 流程模板 | int | - | ✓ |  |

### 244. `T_PLM_STD_PROJECTRELATION` — T_PLM_STD_PROJECTRELATION(项目输入输出)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FEntryID | 从表主键 | bigint | - | ✓ |  |
| 3 | FRELATEDOBJECT | 相关对象ID | bigint | - | ✓ |  |
| 4 | FDATATYPE | 数据标识 | int | - | ✓ |  |
| 5 | FCheckBox | FCheckBox | char(1) | 1 | ✓ |  |
| 6 | FRELATIONTYPE | 关联类型 | int | - | ✓ |  |
| 7 | FOPERTYPE | 操作类型 | char(1) | 1 | ✓ |  |

### 245. `T_PLM_STD_PRORELATION` — T_PLM_STD_PRORELATION(项目计划关联表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FOBJECTID | 项目或任务id | bigint | - | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 4 | FBILLTYPE | 单据类型 | nvarchar(20) | 20 | ✓ |  |

### 246. `T_PLM_STD_TEAMRELATION` — T_PLM_STD_TEAMRELATION(项目团队关系)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMasterID | FMasterID | bigint | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(100) | 100 | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FOBJECTID | 项目或任务id | nvarchar(100) | 100 | ✓ |  |
| 6 | FPROJECTROLE | 项目角色 | int | - | ✓ |  |
| 7 | FSYSTEMROLE | 人员角色 | int | - | ✓ |  |
| 8 | FPROJECTID | 所属项目id | nvarchar(100) | 100 | ✓ |  |

### 247. `T_PLM_SYS_CONFIG` — T_PLM_SYS_CONFIG(系统开关配置表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FVALUE | 开关值 | nvarchar(255) | 255 |  |  |

### 248. `T_PLM_WAREHOUSE` — T_PLM_WAREHOUSE(电子仓)

- 字段 **36** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FMasterID | 组织ID | int | - | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(3) | 3 | ✓ |  |
| 4 | FOUTERURL | 外网地址 | nvarchar(255) | 255 | ✓ |  |
| 5 | FINNERURL | 内网地址 | nvarchar(255) | 255 | ✓ |  |
| 6 | FTEMPORARYPATH | 物理根目录 | nvarchar(255) | 255 | ✓ |  |
| 7 | FPATH0 | 物料目录0 | nvarchar(255) | 255 | ✓ |  |
| 8 | FPATH1 | 物料目录1 | nvarchar(255) | 255 | ✓ |  |
| 9 | FPATH2 | 物料目录2 | nvarchar(255) | 255 | ✓ |  |
| 10 | FPATH3 | 物料目录3 | nvarchar(255) | 255 | ✓ |  |
| 11 | FPATH4 | 物料目录4 | nvarchar(255) | 255 | ✓ |  |
| 12 | FPATH5 | 物料目录5 | nvarchar(255) | 255 | ✓ |  |
| 13 | FPATH9 | 物料目录9 | nvarchar(255) | 255 | ✓ |  |
| 14 | FPATH6 | 物料目录6 | nvarchar(255) | 255 | ✓ |  |
| 15 | FPATH7 | 物料目录7 | nvarchar(255) | 255 | ✓ |  |
| 16 | FPATH8 | 物料目录8 | nvarchar(255) | 255 | ✓ |  |
| 17 | FPATHA | 物料目录A | nvarchar(255) | 255 | ✓ |  |
| 18 | FPATHB | 物料目录B | nvarchar(255) | 255 | ✓ |  |
| 19 | FISMAIN | 是否主电子仓 | char(1) | 1 | ✓ |  |
| 20 | FPATHC | 物料目录C | nvarchar(255) | 255 | ✓ |  |
| 21 | FPATHD | 物料目录D | nvarchar(255) | 255 | ✓ |  |
| 22 | FPATHE | 物料目录E | nvarchar(255) | 255 | ✓ |  |
| 23 | FPATHF | 物料目录F | nvarchar(255) | 255 | ✓ |  |
| 24 | FWAREHOUSEPATH | 电子仓路径 | nvarchar(255) | 255 | ✓ |  |
| 25 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 26 | FONLINEVIEWOUTERURL | 浏览服务器外网地址 | nvarchar(255) | 255 | ✓ |  |
| 27 | FONLINEVIEWINNERURL | 浏览服务器内网地址 | nvarchar(255) | 255 | ✓ |  |
| 28 | FFPSWORKPATH | 转换服务工作目录 | nvarchar(255) | 255 | ✓ |  |
| 29 | FFPSJT2GOPATH | 转换服务JT2Go安装目录 | nvarchar(255) | 255 | ✓ |  |
| 30 | FONLINEVIEWPATH | 浏览服务器站点地址 | nvarchar(255) | 255 | ✓ |  |
| 31 | FFPSPASSPORT | 转换服务登录密钥 | nvarchar(255) | 255 | ✓ |  |
| 32 | FFPSSERVER | 转换服务器地址 | nvarchar(255) | 255 | ✓ |  |
| 33 | FFPSIDENTITYCODE | 转换服务启动程序验证标识 | nvarchar(255) | 255 | ✓ |  |
| 34 | FUSEDOTHERSTORAGE | 是否使用其它存储方式 | char(1) | 1 | ✓ |  |
| 35 | FSTORAGETYPE | 存储方式类别 | int | - | ✓ |  |
| 36 | FISOLATEDIR | 隔离目录 | nvarchar(255) | 255 | ✓ |  |

### 249. `T_PLM_WAREHOUSE_L` — T_PLM_WAREHOUSE_L(电子仓多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

### 250. `T_PLM_WF_ATTABILLENTRY` — T_PLM_WF_ATTABILLENTRY(流程附件实体类)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FATTACHMENTSCODE | 附件编码 | bigint | - | ✓ |  |

### 251. `T_PLM_WF_ATTACTMENTOPERAENTRY` — T_PLM_WF_ATTACTMENTOPERAENTRY(附件对象操作表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据头ID | varchar(36) | 36 | ✓ | PK |
| 2 | FEntryID | 单据体ID | varchar(36) | 36 | ✓ |  |
| 3 | FATTACHMENTOPERATION | 附件操作 | bigint | - | ✓ |  |
| 4 | FATTICON | 图标 | nvarchar(2000) | 2000 | ✓ |  |

### 252. `T_PLM_WF_AUDITOPERATIONENTRY` — T_PLM_WF_AUDITOPERATIONENTRY(审核对象操作表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据头ID | varchar(36) | 36 | ✓ | PK |
| 2 | FEntryID | 单据体ID | varchar(36) | 36 | ✓ |  |
| 3 | FAUDITOBJECTOPERATION | 审核对象操作 | bigint | - | ✓ |  |

### 253. `T_PLM_WF_BASEOBJECTBILL` — T_PLM_WF_BASEOBJECTBILL(PLM基础对象单据)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 |  |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 4 | FBILLNONAME | 单据名称 | nvarchar(255) | 255 |  |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 9 | FFLOWTYPE | 流程类型 | int | - | ✓ |  |

### 254. `T_PLM_WF_BASEOBJECTBILLENTRY` — T_PLM_WF_BASEOBJECTBILLENTRY(流程单据子单据体)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FEntryID | 从表主键 | bigint | - | ✓ |  |
| 3 | FBASECODE | 基础对象 | bigint | - | ✓ |  |
| 4 | FICON | 图标 | nvarchar(2000) | 2000 | ✓ |  |
| 5 | FISCHECK | 是否选中对象 | char(1) | 1 | ✓ |  |
| 6 | FROWID | 体行ID | nvarchar(50) | 50 | ✓ |  |
| 7 | FPARENTROWID | 父级行ID | nvarchar(50) | 50 | ✓ |  |
| 8 | FROWEXPANDTYPE | 展开类型 | nvarchar(50) | 50 | ✓ |  |

### 255. `T_PLM_WF_BILLMODEL` — T_PLM_WF_BILLMODEL(流程单据状态)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FBILLNO | 单据编码 | nvarchar(30) | 30 |  |  |
| 3 | FDOCUMENTSTATUS | 流程状态 | char(1) | 1 |  |  |

### 256. `T_PLM_WF_FLOWTEMPLATE` — T_PLM_WF_FLOWTEMPLATE(PLM流程模版)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FMasterID | 组织ID | bigint | - | ✓ |  |
| 3 | FCATEGORYID | 业务类型 | bigint | - | ✓ |  |
| 4 | FTMPDETAILID | 模版ID | int | - | ✓ |  |

### 257. `T_PLM_WF_OBJECTPDENTRY` — T_PLM_WF_OBJECTPDENTRY(多组织)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FISCHECK | 是否选择 | char(1) | 1 | ✓ |  |
| 4 | FROWID | 树形单据ID | varchar(50) | 50 | ✓ |  |
| 5 | FPARENTROWID | 树形单据父ID | varchar(50) | 50 | ✓ |  |
| 6 | FROWEXPANDTYPE | 树形单据是否展开标识 | varchar(50) | 50 | ✓ |  |
| 7 | FICON | 对象图片 | varchar(50) | 50 | ✓ |  |
| 8 | FBASECODE | 对象ID | bigint | - | ✓ |  |
| 9 | FORGID | 组织ID | int | - | ✓ |  |

### 258. `T_PLM_WF_PROJECTBILLENTRY` — T_PLM_WF_PROJECTBILLENTRY(项目变更对象表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FISCHECK | 是否选择 | char(1) | 1 | ✓ |  |
| 4 | FICON | 图标 | nvarchar(2000) | 2000 |  |  |
| 5 | FBASECODE | 对象id | bigint | - | ✓ |  |

### 259. `T_PLM_WF_PROJECTENCLOSURE` — T_PLM_WF_PROJECTENCLOSURE(项目变更附件表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FATTICON | 图标 | nvarchar(2000) | 2000 |  |  |
| 4 | FATTACHMENTSCODE | 附件id | bigint | - | ✓ |  |

### 260. `T_PLM_WF_VERIFYOPERATIONENTRY` — T_PLM_WF_VERIFYOPERATIONENTRY(流程审核操作表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据头ID | varchar(36) | 36 | ✓ | PK |
| 2 | FEntryID | 单据体ID | varchar(36) | 36 | ✓ |  |
| 3 | FVERIFYOPERATION | 审核操作 | bigint | - |  |  |

### 261. `T_STD_ECR_ATT` — T_STD_ECR_ATT(变更申请单附件表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | ATTOBJECT | 变更附件 | varchar(36) | 36 | ✓ |  |
| 4 | FATTREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |

## 三、本模块外键清单

_本模块无外键记录（TM_ 中间层或仅由应用维护关联）。_
