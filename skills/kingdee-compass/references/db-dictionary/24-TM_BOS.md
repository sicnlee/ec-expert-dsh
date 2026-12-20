# 分类 24：TM_BOS

> 表数 **36** ｜ 字段总数 **243** ｜ 本模块外键 **0** ｜ 索引：`00-总览与索引.md`
> 定位：BOS 临时/中间表层

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `TM_BAS_BASEDATAREF` | TM_BAS_BASEDATAREF(基础资料内码) | 1 | 0 | 0 | 0 |
| 2 | `TM_BAS_BASEDATAREF_VC` | TM_BAS_BASEDATAREF_VC(基础资料内码) | 1 | 0 | 0 | 0 |
| 3 | `TM_BAS_BDMAP` | TM_BAS_BDMAP(基础资料映射) | 6 | 0 | 0 | 0 |
| 4 | `TM_BAS_BISCHANGE` | TM_BAS_BISCHANGE(基础资料组织变更临时表) | 8 | 0 | 0 | 0 |
| 5 | `TM_BAS_ISSUE` | TM_BAS_ISSUE(下发功能) | 8 | 0 | 0 | 0 |
| 6 | `TM_BAS_LOGBACKUP` | TM_BAS_LOGBACKUP(日记备份) | 1 | 0 | 0 | 0 |
| 7 | `TM_BAS_LOGBACKUPTODB` | TM_BAS_LOGBACKUPTODB(日志备份到日志库) | 1 | 0 | 0 | 0 |
| 8 | `TM_BAS_NUMBERVALID4INT` | TM_BAS_NUMBERVALID4INT（编码校验器INT） | 2 | 0 | 0 | 0 |
| 9 | `TM_BAS_NUMBERVALID4STR` | TM_BAS_NUMBERVALID4STR（编码校验器String） | 2 | 0 | 0 | 0 |
| 10 | `TM_BAS_WARNEXECUTERESULT` | TM_BAS_WARNEXECUTERESULT(预警执行情况) | 1 | 0 | 0 | 0 |
| 11 | `TM_BF_CHANGEDINSTANCE` | TM_BF_CHANGEDINSTANCE (最近改动的业务流程实例) | 2 | 0 | 0 | 0 |
| 12 | `TM_BF_INSTALL` | TM_BF_INSTALL (业务流程实例表) | 9 | 0 | 0 | 0 |
| 13 | `TM_BF_INSTAMOUNTALL` | TM_BF_INSTAMOUNTALL (流程携带表) | 6 | 0 | 0 | 0 |
| 14 | `TM_BF_INSTAMOUNTBACKUP` | TM_BF_INSTAMOUNTBACKUP (流程携带) | 6 | 0 | 0 | 0 |
| 15 | `TM_BF_INSTANCEENTRY` | TM_BF_INSTANCEENTRY (业务流程路线) | 9 | 0 | 0 | 0 |
| 16 | `TM_BF_INSTANCEMASTERIDS` | TM_BF_INSTANCEMASTERIDS (业务流程全程实例内码集合) | 1 | 0 | 0 | 0 |
| 17 | `TM_BF_INSTANCETRACK` | TM_BF_INSTANCETRACK (业务流程追踪表) | 44 | 0 | 0 | 0 |
| 18 | `TM_BF_INSTBACKUP` | TM_BF_INSTBACKUP (业务流程实例) | 9 | 0 | 0 | 0 |
| 19 | `TM_BF_INSTENTRYALL` | TM_BF_INSTENTRYALL (流程路线表) | 9 | 0 | 0 | 0 |
| 20 | `TM_BF_INSTENTRYBACKUP` | TM_BF_INSTENTRYBACKUP (流程路线) | 9 | 0 | 0 | 0 |
| 21 | `TM_BF_READTRACKERROWS` | TM_BF_READTRACKERROWS (读取业务流程路线) | 2 | 0 | 0 | 0 |
| 22 | `TM_BF_TARGETENTITYIDS` | TM_BF_TARGETENTITYIDS (目标单据分录内码集合) | 1 | 0 | 0 | 0 |
| 23 | `TM_BOS_IMPORTNUMBERMAP` | TM_BOS_IMPORTNUMBERMAP(引入时基础资料表名与编码) | 2 | 0 | 0 | 0 |
| 24 | `TM_BOS_REPORTGROUPTABLE` | TM_BOS_REPORTGROUPTABLE(报表分组汇总) | 10 | 0 | 0 | 0 |
| 25 | `TM_KDS_RptItem` | TM_KDS_RptItem(Item临时表) | 5 | 0 | 0 | 0 |
| 26 | `TM_KDS_RptItemData` | TM_KDS_RptItemData(Item临时表) | 4 | 0 | 0 | 0 |
| 27 | `TM_ORG_ACROSSORGBD` | TM_ORG_ACROSSORGBD(跨组织数据处理临时表) | 3 | 0 | 0 | 0 |
| 28 | `TM_ORG_OrgInfo` | TM_ORG_OrgInfo(组织信息临时表) | 6 | 0 | 0 | 0 |
| 29 | `TM_SEC_FUNCPERMISSION` | TM_SEC_FUNCPERMISSION(功能权限授权) | 10 | 0 | 0 | 0 |
| 30 | `TM_SEC_FUNCPERMISSIONENTRY` | TM_SEC_FUNCPERMISSIONENTRY(功能权限明细表体) | 5 | 0 | 0 | 0 |
| 31 | `TM_SEC_ROLEIDS` | TM_SEC_ROLEIDS（角色内码临时表） | 1 | 0 | 0 | 0 |
| 32 | `TM_WF_COSTINGTIMEREPORT` | TM_WF_COSTINGTIMEREPORT(流程时间耗费分析报表) | 14 | 0 | 0 | 0 |
| 33 | `TM_WF_NodeCostingTimeReport` | TM_WF_NodeCostingTimeReport(流程节点时间耗费分析表) | 16 | 0 | 0 | 0 |
| 34 | `TM_WF_OverallSysReport` | TM_WF_OverallSysReport(流程总体状况分析报表临时表) | 13 | 0 | 0 | 0 |
| 35 | `TM_WF_PROCINSTIDS` | TM_WF_PROCINSTIDS (工作流实例内码) | 1 | 0 | 0 | 0 |
| 36 | `TM_WF_ProcessRunningReport` | TM_WF_ProcessRunningReport(流程运行状况分析报表) | 15 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `TM_BAS_BASEDATAREF` — TM_BAS_BASEDATAREF(基础资料内码)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - |  | PK |

### 2. `TM_BAS_BASEDATAREF_VC` — TM_BAS_BASEDATAREF_VC(基础资料内码)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 |  | PK |

### 3. `TM_BAS_BDMAP` — TM_BAS_BDMAP(基础资料映射)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | VARCHAR(255) | 255 | ✓ | PK |
| 2 | FNUMBER | 业务编码 | NVARCHAR(255) | 255 | ✓ |  |
| 3 | FNAME | 业务名称 | NVARCHAR(255) | 255 | ✓ |  |
| 4 | FBDMapID | 基础资料映射内码 | int | - |  |  |
| 5 | FEntryID | 基础资料映射明细内码 | int | - |  |  |
| 6 | FPKID | 多语言PKID | int | - |  |  |

### 4. `TM_BAS_BISCHANGE` — TM_BAS_BISCHANGE(基础资料组织变更临时表)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 分录ID | VARCHAR(36) | 36 | ✓ |  |
| 2 | FOID | 业务ID | VARCHAR(36) | 36 | ✓ |  |
| 3 | FMID | 业务唯一标示 | VARCHAR(36) | 36 | ✓ |  |
| 4 | FORG | 组织机构ID | int | - | ✓ |  |
| 5 | FISDEL | 是否删除 | CHAR(1) | 1 | ✓ |  |
| 6 | FNUMBER | 业务编码 | VARCHAR(255) | 255 | ✓ |  |
| 7 | FNAME | 业务名称 | NVARCHAR(255) | 255 | ✓ |  |
| 8 | FORGNAME | 组织名称 | NVARCHAR(80) | 80 | ✓ |  |

### 5. `TM_BAS_ISSUE` — TM_BAS_ISSUE(下发功能)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FOrgNumber | 组织编码 | nvarchar(30) | 30 |  |  |
| 2 | FOrgID | 组织内码 | int | - |  |  |
| 3 | FID | 单据内码 | int | - |  | PK |
| 4 | FNumber | 单据编号 | nvarchar(30) | 30 |  |  |
| 5 | FName | 单据名称 | nvarchar(80) | 80 |  |  |
| 6 | FBillNo | 普通单据编号 | nvarchar(30) | 30 |  |  |
| 7 | FStatus | 状态 | char(2) | 2 |  |  |
| 8 | FOrgName | 组织名称 | nvarchar(80) | 80 |  |  |

### 6. `TM_BAS_LOGBACKUP` — TM_BAS_LOGBACKUP(日记备份)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 |  | PK |

### 7. `TM_BAS_LOGBACKUPTODB` — TM_BAS_LOGBACKUPTODB(日志备份到日志库)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(36) | 36 |  | PK |

### 8. `TM_BAS_NUMBERVALID4INT` — TM_BAS_NUMBERVALID4INT（编码校验器INT）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FNUMBER | 编码 | nvarchar(255) | 255 |  |  |
| 2 | FPKID | 内码 | INT | - |  |  |

### 9. `TM_BAS_NUMBERVALID4STR` — TM_BAS_NUMBERVALID4STR（编码校验器String）

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FNUMBER | 编码 | nvarchar(255) | 255 |  |  |
| 2 | FPKID | 内码 | varchar(36) | 36 |  |  |

### 10. `TM_BAS_WARNEXECUTERESULT` — TM_BAS_WARNEXECUTERESULT(预警执行情况)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEXECUTERESULTID | 内码 | varchar(36) | 36 |  |  |

### 11. `TM_BF_CHANGEDINSTANCE` — TM_BF_CHANGEDINSTANCE (最近改动的业务流程实例)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 流水内码 | int | - | ✓ | PK |
| 2 | FInstanceId | 业务流程实例内码 | varchar(36) | 36 |  |  |

### 12. `TM_BF_INSTALL` — TM_BF_INSTALL (业务流程实例表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FInstanceId | 流程实例内码 | varchar(36) | 36 |  |  |
| 2 | FFlowId | 流程内码 | varchar(36) | 36 |  |  |
| 3 | FSourceId | 来源实例内码 | varchar(36) | 36 |  |  |
| 4 | FMasterId | 全程实例内码 | varchar(36) | 36 |  |  |
| 5 | FStatus | 实例状态 | char(1) | 1 |  |  |
| 6 | FFirstFormId | 发起单据 | varchar(36) | 36 |  |  |
| 7 | FFirstBillId | 发起单据内码 | int | - |  |  |
| 8 | FFirstBillNo | 发起单据编号 | varchar(80) | 80 |  |  |
| 9 | FStartTime | 实例创建时间 | datetime | - |  |  |

### 13. `TM_BF_INSTAMOUNTALL` — TM_BF_INSTAMOUNTALL (流程携带表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailId | 数据内码 | varchar(36) | 36 |  |  |
| 2 | FRouteId | 路线内码 | varchar(36) | 36 |  |  |
| 3 | FSourceField | 源单字段 | varchar(30) | 30 |  |  |
| 4 | FTargetField | 目标单字段 | varchar(30) | 30 |  |  |
| 5 | FAmount | 携带数值 | decimal(23,10) | 23 |  |  |
| 6 | FCreateTime | 创建时间 | datetime | - |  |  |

### 14. `TM_BF_INSTAMOUNTBACKUP` — TM_BF_INSTAMOUNTBACKUP (流程携带)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailId | 数据内码 | varchar(36) | 36 |  |  |
| 2 | FRouteId | 路线内码 | varchar(36) | 36 |  |  |
| 3 | FSourceField | 源单字段 | varchar(30) | 30 |  |  |
| 4 | FTargetField | 目标单字段 | varchar(30) | 30 |  |  |
| 5 | FAmount | 携带数值 | decimal(23,10) | 23 |  |  |
| 6 | FCreateTime | 创建时间 | datetime | - |  |  |

### 15. `TM_BF_INSTANCEENTRY` — TM_BF_INSTANCEENTRY (业务流程路线)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRouteId | 路线内码 | varchar(36) | 36 |  |  |
| 2 | FInstanceId | 流程实例内码 | varchar(36) | 36 |  |  |
| 3 | FLineId | 流程图路线 | int | - |  |  |
| 4 | FSTableName | 来源单据表格Id | varchar(30) | 30 |  |  |
| 5 | FSId | 来源单据内码 | int | - |  |  |
| 6 | FTTableName | 目标单据表格Id | varchar(30) | 30 |  |  |
| 7 | FTId | 目标单据内码 | int | - |  |  |
| 8 | FFirstNode | 流程首节点 | char(1) | 1 |  |  |
| 9 | FCreateTime | 发生时间 | datetime | - |  |  |

### 16. `TM_BF_INSTANCEMASTERIDS` — TM_BF_INSTANCEMASTERIDS (业务流程全程实例内码集合)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMASTERID | 全程实例内码 | varchar(36) | 36 |  |  |

### 17. `TM_BF_INSTANCETRACK` — TM_BF_INSTANCETRACK (业务流程追踪表)

- 字段 **44** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCreateTime | 创建时间 | datetime | - |  |  |
| 2 | FCreateBatchNo | 创建批次 | int | - |  |  |
| 3 | FSeqInBatch | 批内序号 | int | - |  |  |
| 4 | FMasterId | 全流程实例内码 | varchar(36) | 36 |  |  |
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

### 18. `TM_BF_INSTBACKUP` — TM_BF_INSTBACKUP (业务流程实例)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FInstanceId | 流程实例内码 | varchar(36) | 36 |  |  |
| 2 | FFlowId | 流程内码 | varchar(36) | 36 |  |  |
| 3 | FSourceId | 来源实例内码 | varchar(36) | 36 |  |  |
| 4 | FMasterId | 全程实例内码 | varchar(36) | 36 |  |  |
| 5 | FStatus | 实例状态 | char(1) | 1 |  |  |
| 6 | FFirstFormId | 发起单据 | varchar(36) | 36 |  |  |
| 7 | FFirstBillId | 发起单据内码 | int | - |  |  |
| 8 | FFirstBillNo | 发起单据编号 | varchar(80) | 80 |  |  |
| 9 | FStartTime | 实例创建时间 | datetime | - |  |  |

### 19. `TM_BF_INSTENTRYALL` — TM_BF_INSTENTRYALL (流程路线表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRouteId | 路线内码 | varchar(36) | 36 |  |  |
| 2 | FInstanceId | 流程实例内码 | varchar(36) | 36 |  |  |
| 3 | FLineId | 流程图路线 | int | - |  |  |
| 4 | FSTableName | 来源单据表格Id | varchar(36) | 36 |  |  |
| 5 | FSId | 来源单据内码 | int | - |  |  |
| 6 | FTTableName | 目标单据表格Id | varchar(36) | 36 |  |  |
| 7 | FTId | 目标单据内码 | int | - |  |  |
| 8 | FFirstNode | 流程首节点 | char(1) | 1 |  |  |
| 9 | FCreateTime | 发生时间 | datetime | - |  |  |

### 20. `TM_BF_INSTENTRYBACKUP` — TM_BF_INSTENTRYBACKUP (流程路线)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRouteId | 路线内码 | varchar(36) | 36 |  |  |
| 2 | FInstanceId | 流程实例内码 | varchar(36) | 36 |  |  |
| 3 | FLineId | 流程图路线 | int | - |  |  |
| 4 | FSTableId | 来源单据表格 | int | - |  |  |
| 5 | FSId | 来源单据内码 | int | - |  |  |
| 6 | FTTableId | 目标单据表格 | int | - |  |  |
| 7 | FTId | 目标单据内码 | int | - |  |  |
| 8 | FFirstNode | 流程首节点 | char(1) | 1 |  |  |
| 9 | FCreateTime | 发生时间 | datetime | - |  |  |

### 21. `TM_BF_READTRACKERROWS` — TM_BF_READTRACKERROWS (读取业务流程路线)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTableId | 表格序号 | int | - | ✓ |  |
| 2 | FEntryId | 表格内码 | int | - | ✓ |  |

### 22. `TM_BF_TARGETENTITYIDS` — TM_BF_TARGETENTITYIDS (目标单据分录内码集合)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据分录内码 | int | - | ✓ | PK |

### 23. `TM_BOS_IMPORTNUMBERMAP` — TM_BOS_IMPORTNUMBERMAP(引入时基础资料表名与编码)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTableName | 基础资料表名 | varchar(32) | 32 | ✓ |  |
| 2 | FNumber | 编码 | varchar(255) | 255 | ✓ |  |

### 24. `TM_BOS_REPORTGROUPTABLE` — TM_BOS_REPORTGROUPTABLE(报表分组汇总)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | ID | ID | int | - |  |  |
| 2 | FID | FID | int | - |  | PK |
| 3 | FNUMBER | FNUMBER | varchar(100) | 100 |  |  |
| 4 | FGROUPID | FGROUPID | nvarchar(36) | 36 |  |  |
| 5 | FPARENTID | FPARENTID | int | - |  |  |
| 6 | FFULLPARENTID | FFULLPARENTID | varchar(500) | 500 |  |  |
| 7 | FLEFT | FLEFT | int | - |  |  |
| 8 | FRIGHT | FRIGHT | int | - |  |  |
| 9 | SEQ | SEQ | nvarchar(500) | 500 |  |  |
| 10 | FORDERBY | FORDERBY | int | - |  |  |

### 25. `TM_KDS_RptItem` — TM_KDS_RptItem(Item临时表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FItemNumber | FItemNumber | nvarchar(60) | 60 | ✓ |  |
| 2 | FItemDataTypeNumber | FItemDataTypeNumber | nvarchar(60) | 60 | ✓ |  |
| 3 | FYear | FYear | int | - | ✓ |  |
| 4 | FPeriod | FPeriod | int | - | ✓ |  |
| 5 | FRptDimension | FRptDimension | varchar(255) | 255 | ✓ |  |

### 26. `TM_KDS_RptItemData` — TM_KDS_RptItemData(Item临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRPTITEMID | FRPTITEMID | int | - | ✓ |  |
| 2 | FITEMDATATYPEID | FITEMDATATYPEID | int | - | ✓ |  |
| 3 | FYEAR | FYEAR | int | - | ✓ |  |
| 4 | FPERIOD | FPERIOD | int | - | ✓ |  |

### 27. `TM_ORG_ACROSSORGBD` — TM_ORG_ACROSSORGBD(跨组织数据处理临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFORMID | 表单ID | varchar(36) | 36 |  |  |
| 2 | FSOURCEID | 源数据ID | varchar(36) | 36 |  |  |
| 3 | FDESTORGID | 目标组织ID | int | - |  |  |

### 28. `TM_ORG_OrgInfo` — TM_ORG_OrgInfo(组织信息临时表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | ForgID | ForgID | int | - | ✓ |  |
| 2 | FNumber | FNumber | nvarchar(30) | 30 | ✓ |  |
| 3 | FName | FName | nvarchar(255) | 255 | ✓ |  |
| 4 | FDescription | FDescription | nvarchar(255) | 255 | ✓ |  |
| 5 | FDataType | FDataType | nvarchar(255) | 255 |  |  |
| 6 | FStartDate | FStartDate | nvarchar(255) | 255 |  |  |

### 29. `TM_SEC_FUNCPERMISSION` — TM_SEC_FUNCPERMISSION(功能权限授权)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FITEMID | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | fforbidstatus | 禁用状态 | char(1) | 1 |  |  |
| 3 | fnumber | 编码 | nvarchar(30) | 30 |  |  |
| 4 | fdescription | 描述 | nvarchar(200) | 200 |  |  |
| 5 | FROLEID | 角色内码 | int | - | ✓ |  |
| 6 | fobjecttypeid | 业务对象内码 | varchar(36) | 36 | ✓ |  |
| 7 | FCREATORID | 创建人 | int | - |  |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 9 | FMODIFIERID | 最后修改人 | int | - |  |  |
| 10 | FMODIFYDATE | 最后修改日期 | datetime | - |  |  |

### 30. `TM_SEC_FUNCPERMISSIONENTRY` — TM_SEC_FUNCPERMISSIONENTRY(功能权限明细表体)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | fitemid | 内码 | varchar(36) | 36 | ✓ |  |
| 2 | fentryid | 分录内码 | varchar(36) | 36 | ✓ |  |
| 3 | fpermissionitemid | 权限项内码 | varchar(36) | 36 | ✓ |  |
| 4 | fpermissionstatus | 权限状态 | char(1) | 1 | ✓ |  |
| 5 | fdatarule | 数据范围 | varchar(36) | 36 |  |  |

### 31. `TM_SEC_ROLEIDS` — TM_SEC_ROLEIDS（角色内码临时表）

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 角色内码 | int | - |  | PK |

### 32. `TM_WF_COSTINGTIMEREPORT` — TM_WF_COSTINGTIMEREPORT(流程时间耗费分析报表)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | ftmpid | 模版id | int | - |  |  |
| 2 | forgid | 组织id | int | - |  |  |
| 3 | FPROCDEFID | 流程ID | nvarchar(36) | 36 |  |  |
| 4 | FACTIVITYID | 节点ID | int | - |  |  |
| 5 | forg_name | 组织名称 | nvarchar(250) | 250 |  |  |
| 6 | ftemplate_name | 模版名称 | nvarchar(250) | 250 |  |  |
| 7 | FPRO_NAME | 流程名称 | nvarchar(250) | 250 |  |  |
| 8 | FACT_NAME | 节点名称 | nvarchar(250) | 250 |  |  |
| 9 | fworking_hours | 平均处理时长 | decimal(23,10) | 23 |  |  |
| 10 | fworking_max | 最长处理时长 | decimal(23,10) | 23 |  |  |
| 11 | fprocinst_max | 最长处理时长实例 | nvarchar(250) | 250 |  |  |
| 12 | fworking_min | 最短处理时长 | decimal(23,10) | 23 |  |  |
| 13 | fprocinst_min | 最短处理时长实例 | nvarchar(250) | 250 |  |  |
| 14 | FPROCINST_COUNT | 流程实例数 | int | - |  |  |

### 33. `TM_WF_NodeCostingTimeReport` — TM_WF_NodeCostingTimeReport(流程节点时间耗费分析表)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTMPID | 模板ID | int | - |  |  |
| 2 | FORGID | 组织ID | int | - |  |  |
| 3 | FPROCDEFID | 流程ID | nvarchar(36) | 36 |  |  |
| 4 | FACTIVITYID | 节点ID | int | - |  |  |
| 5 | FORG_NAME | 组织名称 | nvarchar(250) | 250 |  |  |
| 6 | FOBJECT_TYPE | 单据 | nvarchar(250) | 250 |  |  |
| 7 | FBILL_NO | 单据编号 | nvarchar(250) | 250 |  |  |
| 8 | FTEMPLATE_NAME | 流程模板名称 | nvarchar(250) | 250 |  |  |
| 9 | FPRO_NAME | 流程名称 | nvarchar(250) | 250 |  |  |
| 10 | FPROC_INST | 流程实例 | nvarchar(250) | 250 |  |  |
| 11 | FPRO_STATUS | 流程状态 | int | - |  |  |
| 12 | FACT_INST | 节点名称 | nvarchar(250) | 250 |  |  |
| 13 | FCREATE_TIME | 节点创建时间 | datetime | - |  |  |
| 14 | FCOMPLETED_TIME | 节点完成时间 | datetime | - |  |  |
| 15 | FRECEIVER_NAME | 处理人 | nvarchar(250) | 250 |  |  |
| 16 | FWORKING_HOURS | 处理时长 | decimal(23,10) | 23 |  |  |

### 34. `TM_WF_OverallSysReport` — TM_WF_OverallSysReport(流程总体状况分析报表临时表)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 组织ID | nvarchar(36) | 36 |  |  |
| 2 | FORG_ANME | 组织名称 | nvarchar(255) | 255 |  |  |
| 3 | FTEMPLATE_COUNT | 流程模板数量 | int | - |  |  |
| 4 | FPROCINST_COUNT | 当期新增流程实例数量 | int | - |  |  |
| 5 | FPROCINST_RUNNING | 流程数量_运行中 | int | - |  |  |
| 6 | FPERCENT_RUNNING | 运行中占比 | decimal(23,10) | 23 |  |  |
| 7 | FPROCINST_COMPLETE | 流程数量_已完成 | int | - |  |  |
| 8 | FPERCENT_COMPLETE | 完成占比 | decimal(23,10) | 23 |  |  |
| 9 | FPERSON_COUNT | 流程参与人数 | int | - |  |  |
| 10 | FPERSON_TIMES | 流程参与人次 | int | - |  |  |
| 11 | FPERCENT_TIMES | 平均使用频率 | decimal(23,10) | 23 |  |  |
| 12 | FTOTAL_HOURS | 总处理时长 | decimal(23,10) | 23 |  |  |
| 13 | FWORKING_HOURS | 实例平均处理时长 | decimal(23,10) | 23 |  |  |

### 35. `TM_WF_PROCINSTIDS` — TM_WF_PROCINSTIDS (工作流实例内码)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FProcInstId | 实例内码 | varchar(36) | 36 |  |  |

### 36. `TM_WF_ProcessRunningReport` — TM_WF_ProcessRunningReport(流程运行状况分析报表)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTMPID | 模版ID | int | - |  |  |
| 2 | FORGID | 组织ID | int | - |  |  |
| 3 | FORG_NAME | 组织名称 | nvarchar(255) | 255 |  |  |
| 4 | FTEMPLATE_NAME | 流程模板名称 | nvarchar(255) | 255 |  |  |
| 5 | FPROCINST_COUNT | 当期新增流程实例数量 | int | - |  |  |
| 6 | FPROCINST_RUNNING | 运行中的流程数量 | int | - |  |  |
| 7 | FRUNNING_PERCENT | 运行中占比 | decimal(23,10) | 23 |  |  |
| 8 | FPROCINST_PAUSE | 暂停的流程数量 | int | - |  |  |
| 9 | FPAUSE_PERCENT | 暂停占比 | decimal(23,10) | 23 |  |  |
| 10 | FPROCINST_SLEEP | 挂起的流程数量 | int | - |  |  |
| 11 | FSLEEP_PERCENT | 挂起占比 | decimal(23,10) | 23 |  |  |
| 12 | FPROCINST_ABORT | 终止的流程数量 | int | - |  |  |
| 13 | FABORT_PERCENT | 终止占比 | decimal(23,10) | 23 |  |  |
| 14 | FPROCINST_COMPLETE | 完成的流程数量 | int | - |  |  |
| 15 | FCOMPLETE_PERCENT | 完成占比 | decimal(23,10) | 23 |  |  |

## 三、本模块外键清单

_本模块无外键记录（TM_ 中间层或仅由应用维护关联）。_
