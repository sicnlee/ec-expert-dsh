# 分类 21：TM_MFG制造

> 表数 **64** ｜ 字段总数 **1167** ｜ 本模块外键 **0** ｜ 索引：`00-总览与索引.md`
> 定位：制造临时/中间表层

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `TM_ENG_BOMAUXPTYBULKEDIT` | TM_ENG_BOMAUXPTYBULKEDIT(BOM批改辅助属性值临时表) | 3 | 0 | 0 | 0 |
| 2 | `TM_ENG_BOMEXPANDBHEAD` | TM_ENG_BOMEXPANDBHEAD(BOM反查表头临时表) | 5 | 0 | 0 | 0 |
| 3 | `TM_ENG_BOMEXPANDBRESULT` | TM_ENG_BOMEXPANDBRESULT(BOM反查结果临时表) | 28 | 0 | 0 | 0 |
| 4 | `TM_ENG_BOMEXPANDBSOURCE` | TM_ENG_BOMEXPANDBSOURCE(BOM反查展开源临时表) | 4 | 0 | 0 | 0 |
| 5 | `TM_MFG_CONSUMEQTY` | TM_MFG_CONSUMEQTY(更新消耗数临时表) | 6 | 0 | 0 | 0 |
| 6 | `TM_MFG_FID` | TM_MFG_FID(制造单列临时表) | 1 | 0 | 0 | 0 |
| 7 | `TM_MFG_FSTRID` | TM_MFG_FSTRID(制造单列STR临时表) | 1 | 0 | 0 | 0 |
| 8 | `TM_MFG_WIPQTY` | TM_MFG_WIPQTY(更新WIP临时表) | 6 | 0 | 0 | 0 |
| 9 | `TM_MRP_BOMRELATION` | TM_MRP_BOMRELATION(BOM关系集合) | 5 | 0 | 0 | 0 |
| 10 | `TM_MRP_DEMANDDATA` | TM_MRP_DEMANDDATA(MRP需求数据查询临时表) | 7 | 0 | 0 | 0 |
| 11 | `TM_MRP_ITEMINDEGREE` | TM_MRP_ITEMINDEGREE(物料的入度表) | 3 | 0 | 0 | 0 |
| 12 | `TM_MRP_LWBOMCODEITEMS` | TM_MRP_LWBOMCODEITEMS(物料集合) | 6 | 0 | 0 | 0 |
| 13 | `TM_MRP_LWBOMCODERESULT` | TM_MRP_LWBOMCODERESULT(记录检查出的环路的结果表) | 6 | 0 | 0 | 0 |
| 14 | `TM_MRP_LWBOMCODESTACK` | TM_MRP_LWBOMCODESTACK(模拟栈操作用到的表) | 6 | 0 | 0 | 0 |
| 15 | `TM_MRP_LWBOMCODETEMPITEMS` | TM_MRP_LWBOMCODETEMPITEMS(BOM展开每一层物料的记录集合) | 7 | 0 | 0 | 0 |
| 16 | `TM_MRP_SUPPLYDATA` | TM_MRP_SUPPLYDATA(MRP供应数据查询临时表) | 14 | 0 | 0 | 0 |
| 17 | `TM_MRP_TEMPBOMRELATION` | TM_MRP_TEMPBOMRELATION (临时BOM关系集合（用于记录被怀疑的BOM关系）) | 7 | 0 | 0 | 0 |
| 18 | `TM_PLN_BILLPRIORITY` | TM_PLN_BILLPRIORITY(单据优先级固定临时表) | 4 | 0 | 0 | 0 |
| 19 | `TM_PLN_BILLPRIORITY_INT` | TM_PLN_BILLPRIORITY_INT(单据优先级固定临时表,字段为整型) | 4 | 0 | 0 | 0 |
| 20 | `TM_PLN_MTRLSUBSUGRPT` | TM_PLN_MTRLSUBSUGRPT(物料替代建议表) | 21 | 0 | 0 | 0 |
| 21 | `TM_PLN_MTRLSUPDEMANDRPT` | TM_PLN_MTRLSUPDEMANDRPT(物料供需汇总表临时表) | 28 | 0 | 0 | 0 |
| 22 | `TM_PLN_MTRLSUPDMDERPT` | TM_PLN_MTRLSUPDMDERPT(物料供需明细表临时表) | 35 | 0 | 0 | 0 |
| 23 | `TM_PLN_MTRLSUPDMEXPRPT` | TM_PLN_MTRLSUPDMEXPRPT(物料供需例外表) | 30 | 0 | 0 | 0 |
| 24 | `TM_PLN_PLANAREANODE` | TM_PLN_PLANAREANODE(计划区节点固定临界时表) | 5 | 0 | 0 | 0 |
| 25 | `TM_PLN_PLANAREANODELINK` | TM_PLN_PLANAREANODELINK(计划区连线固定临时表) | 2 | 0 | 0 | 0 |
| 26 | `TM_PLN_PLANWSBOMRELATION` | TM_PLN_PLANWSBOMRELATION(计划车间BOM关系集合) | 3 | 0 | 0 | 0 |
| 27 | `TM_PLN_PLANWSMATERIALMAP` | TM_PLN_PLANWSMATERIALMAP(物料计划车间对应集合) | 2 | 0 | 0 | 0 |
| 28 | `TM_PLN_PLANWSRELATION` | TM_PLN_PLANWSRELATION(计划车间的需求计划车间关系集合表) | 3 | 0 | 0 | 0 |
| 29 | `TM_PLN_PLANWSRELATIONFLAG` | TM_PLN_PLANWSRELATIONFLAG(计划车间的需求计划车间关系临时表(用于每一层展开)) | 3 | 0 | 0 | 0 |
| 30 | `TM_PLN_RESERVEQUERY` | TM_PLN_RESERVEQUERY(预留查询固定临时表) | 3 | 0 | 0 | 0 |
| 31 | `TM_PLN_SUBSTITUTE` | TM_PLN_SUBSTITUTE(替代检查表头固定临时表) | 4 | 0 | 0 | 0 |
| 32 | `TM_PLN_SUBSTITUTECONDITIONS` | TM_PLN_SUBSTITUTECONDITIONS(替代检查固定临时表) | 4 | 0 | 0 | 0 |
| 33 | `TM_PLN_SUPPLYMANAGECHECK` | TM_PLN_SUPPLYMANAGECHECK(供应来源检查表) | 21 | 0 | 0 | 0 |
| 34 | `TM_PLN_WriteOrgMap` | TM_PLN_WriteOrgMap(冲销临时表) | 5 | 0 | 0 | 0 |
| 35 | `TM_PRD_MOEXECUTESDRPT` | TM_PRD_MOEXECUTESDRPT(生产订单执行明细表和生产订单执行汇总表表) | 45 | 0 | 0 | 0 |
| 36 | `TM_PRD_MOPICKEDDETAILRPT` | TM_PRD_MOPICKEDDETAILRPT(生产订单领料明细表) | 52 | 0 | 0 | 0 |
| 37 | `TM_PRD_MOPICKEDDIFFRPT` | TM_PRD_MOPICKEDDIFFRPT(生产领料差异汇总表) | 49 | 0 | 0 | 0 |
| 38 | `TM_PRD_MOPICKEDEXCERPT` | TM_PRD_MOPICKEDEXCERPT(生产领料异常表) | 27 | 0 | 0 | 0 |
| 39 | `TM_PRD_MOPICKEDMTRLSRPT` | TM_PRD_MOPICKEDMTRLSRPT(生产订单领料汇总表) | 38 | 0 | 0 | 0 |
| 40 | `TM_QM_DEFECTPROCESSRPT` | TM_QM_DEFECTPROCESSRPT(不良品处理统计表临时表) | 30 | 0 | 0 | 0 |
| 41 | `TM_QM_DEFECTREASONALSPRT` | TM_QM_DEFECTREASONALSPRT(缺陷原因分析表) | 42 | 0 | 0 | 0 |
| 42 | `TM_QM_QUASTSCOMBINERPT` | TM_QM_QUASTSCOMBINERPT(质量统计合并表) | 56 | 0 | 0 | 0 |
| 43 | `TM_QM_WAITINSPECTMTRLRPT` | TM_QM_WAITINSPECTMTRLRPT(物料待检明细表) | 35 | 0 | 0 | 0 |
| 44 | `TM_QT_MTRLLOTSERIAL` | TM_QT_MTRLLOTSERIAL(物料批号序列号表) | 3 | 0 | 0 | 0 |
| 45 | `TM_REM_BUFFERENTRY` | TM_REM_BUFFERENTRY(缓冲区表体临时表) | 3 | 0 | 0 | 0 |
| 46 | `TM_REM_BUFFERHEAD` | TM_REM_BUFFERHEAD(缓冲区表头临时表) | 5 | 0 | 0 | 0 |
| 47 | `TM_REM_CYCLEFULLPATH` | TM_REM_CYCLEFULLPATH(生产线低位码循环路径临时表) | 6 | 0 | 0 | 0 |
| 48 | `TM_REM_PLLOWCODERESULT` | TM_REM_PLLOWCODERESULT(生产线低位码临时表) | 2 | 0 | 0 | 0 |
| 49 | `TM_REM_PRDLINELOCATTRANRPT` | TM_REM_PRDLINELOCATTRANRPT(生产线工位在制库存表) | 30 | 0 | 0 | 0 |
| 50 | `TM_REM_PRDLINELOCDAILYRPT` | TM_REM_PRDLINELOCDAILYRPT(生产线工位日产量表) | 74 | 0 | 0 | 0 |
| 51 | `TM_REM_PRDLINEPRODUCTPLANRPT` | TM_REM_PRDLINEPRODUCTPLANRPT(生产线投产计划统计表) | 21 | 0 | 0 | 0 |
| 52 | `TM_REM_PRDLINESCPRPT` | TM_REM_PRDLINESCPRPT(生产线日计划完工产量表) | 33 | 0 | 0 | 0 |
| 53 | `TM_SFC_MOOSCHEDULERPT` | TM_SFC_MOOSCHEDULERPT(生产订单工序进度表) | 65 | 0 | 0 | 0 |
| 54 | `TM_SFC_MOTIMECONTRASTRPT` | TM_SFC_MOTIMECONTRASTRPT(生产订单工时对比分析报表) | 21 | 0 | 0 | 0 |
| 55 | `TM_SFC_OPERATIONOUTTRACKRPT` | TM_SFC_OPERATIONOUTTRACKRPT(委外工序进度表) | 27 | 0 | 0 | 0 |
| 56 | `TM_SFC_OPERATIONREPORTRPT` | TM_SFC_OPERATIONREPORTRPT(工序汇报汇总表) | 37 | 0 | 0 | 0 |
| 57 | `TM_SFC_OPTREJECTSANALYSISRPT` | TM_SFC_OPTREJECTSANALYSISRPT(工序不良品原因分析表) | 17 | 0 | 0 | 0 |
| 58 | `TM_SFC_OPTRPT` | TM_SFC_OPTRPT(工序汇报临时表) | 7 | 0 | 0 | 0 |
| 59 | `TM_SFC_RESUANALYSISRPT` | TM_SFC_RESUANALYSISRPT(资源利用率分析表) | 17 | 0 | 0 | 0 |
| 60 | `TM_SFC_RETURNSHIFTRPT` | TM_SFC_RETURNSHIFTRPT(工序委外转移单) | 32 | 0 | 0 | 0 |
| 61 | `TM_SFC_RPTDEFANALYRPT` | TM_SFC_RPTDEFANALYRPT(工序汇报缺陷分析表) | 20 | 0 | 0 | 0 |
| 62 | `TM_SUB_ROEXECUTESDRPT` | TM_SUB_ROEXECUTESDRPT(委外订单执行明细表和委外订单执行汇总表) | 41 | 0 | 0 | 0 |
| 63 | `TM_SUB_ROPICKEDMTRLSRPT` | TM_SUB_ROPICKEDMTRLSRPT(委外订单领料汇总表) | 36 | 0 | 0 | 0 |
| 64 | `TM_SUB_SIDTID` | TM_SUB_SIDTID(源单与目标单直接对应关系表) | 4 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `TM_ENG_BOMAUXPTYBULKEDIT` — TM_ENG_BOMAUXPTYBULKEDIT(BOM批改辅助属性值临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | BOM分录内码 | int | - |  | PK |
| 2 | FAUXPROID | 辅助属性内码 | int | - |  |  |
| 3 | FAUXPTYVALUE | 辅助属性值内码 | varchar(36) | 36 |  |  |

### 2. `TM_ENG_BOMEXPANDBHEAD` — TM_ENG_BOMEXPANDBHEAD(BOM反查表头临时表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FFORMID | 单据标识 | nvarchar(255) | 255 |  |  |
| 3 | FTEXT | 表后缀 | nvarchar(255) | 255 |  |  |
| 4 | FINTEGER | 展开级次 | int | - |  |  |
| 5 | FDATETIME | 模拟运算日期 | datetime | - |  |  |

### 3. `TM_ENG_BOMEXPANDBRESULT` — TM_ENG_BOMEXPANDBRESULT(BOM反查结果临时表)

- 字段 **28** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - |  | PK |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FMATERIALID | 物料 | int | - |  |  |
| 4 | FBOMID | BOM内码 | int | - |  |  |
| 5 | FBOMENTRYID | BOM分录内码 | int | - |  |  |
| 6 | FBOMLEVEL | BOM级次 | int | - |  |  |
| 7 | FMATERIALTYPE | 子项类型 | nvarchar(255) | 255 |  |  |
| 8 | FISEXPANDED | 展开状态 | char(1) | 1 |  |  |
| 9 | FPARENTENTRYID | 父项分录号 | int | - |  |  |
| 10 | FNUMERATOR | 分子 | decimal(23,10) | 23 |  |  |
| 11 | FDENOMINATOR | 分母 | decimal(23,10) | 23 |  |  |
| 12 | FFIXSCRAPQTY | 固定损耗 | decimal(23,10) | 23 |  |  |
| 13 | FSCRAPRATE | 变动损耗 | decimal(23,10) | 23 |  |  |
| 14 | FBOMENTRYGUID | 子项唯一标识 | nvarchar(255) | 255 |  |  |
| 15 | FCHILDUNITID | 子项单位 | int | - |  |  |
| 16 | FCHILDQTY | 子项用量 | decimal(23,10) | 23 |  |  |
| 17 | FDOSAGETYPE | 用量类型 | nvarchar(255) | 255 |  |  |
| 18 | FAUXPROPID | 辅助属性 | int | - |  |  |
| 19 | FUNITID | 父项单位 | int | - |  |  |
| 20 | FBOMCHILDMATERIALID | 子项物料 | int | - |  |  |
| 21 | FERPCLSID | 物料类型 | int | - |  |  |
| 22 | FPATHENTRYID | BOM路径 | nvarchar(255) | 255 |  |  |
| 23 | FEFFECTDATE | 生效日期 | datetime | - |  |  |
| 24 | FEXPIREDATE | 失效日期 | datetime | - |  |  |
| 25 | FUPPERCHILDUNITID | 子项上级单位 | int | - |  |  |
| 26 | FCHILDQTYUNITID | 子项用量单位 | int | - |  |  |
| 27 | FBatchQty | Bom批量 | decimal(23,10) | 23 |  |  |
| 28 | FBOMENTRYCONTROL | BOM展开特性 | int | - |  |  |

### 4. `TM_ENG_BOMEXPANDBSOURCE` — TM_ENG_BOMEXPANDBSOURCE(BOM反查展开源临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - |  | PK |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FMATERIALID | 物料 | int | - |  |  |
| 4 | FAUXPROPID | 辅助属性 | int | - |  |  |

### 5. `TM_MFG_CONSUMEQTY` — TM_MFG_CONSUMEQTY(更新消耗数临时表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - |  | PK |
| 2 | FMATERIALID | 物料 | int | - |  |  |
| 3 | FUNITID | 单位 | int | - |  |  |
| 4 | FBASEUNITID | 基本单位 | int | - |  |  |
| 5 | FCONSUMEQTY | 消耗数量 | decimal(23,10) | 23 |  |  |
| 6 | FBASECONSUMEQTY | 基本单位消耗数量 | decimal(23,10) | 23 |  |  |

### 6. `TM_MFG_FID` — TM_MFG_FID(制造单列临时表)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - |  | PK |

### 7. `TM_MFG_FSTRID` — TM_MFG_FSTRID(制造单列STR临时表)

- 字段 **1** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 |  | PK |

### 8. `TM_MFG_WIPQTY` — TM_MFG_WIPQTY(更新WIP临时表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - |  | PK |
| 2 | FMATERIALID | 物料 | int | - |  |  |
| 3 | FUNITID | 单位 | int | - |  |  |
| 4 | FBASEUNITID | 基本单位 | int | - |  |  |
| 5 | FWIPQTY | WIP数量 | decimal(23,10) | 23 |  |  |
| 6 | FBASEWIPQTY | 基本单位WIP数量 | decimal(23,10) | 23 |  |  |

### 9. `TM_MRP_BOMRELATION` — TM_MRP_BOMRELATION(BOM关系集合)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FfatherM | FfatherM | int | - |  |  |
| 2 | FsonM | FsonM | int | - |  |  |
| 3 | FbomID | FbomID | int | - |  |  |
| 4 | FsubsID | FsubsID | int | - |  |  |
| 5 | Fflag | Fflag | int | - |  |  |

### 10. `TM_MRP_DEMANDDATA` — TM_MRP_DEMANDDATA(MRP需求数据查询临时表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - |  | PK |
| 2 | FFORMID | 单据类型 | varchar(36) | 36 |  |  |
| 3 | FMATERIALID | 物料内码 | int | - |  |  |
| 4 | FDEMANDDATE | 需求时间 | datetime | - |  |  |
| 5 | FGENERATEID | 唯一标识 | varchar(160) | 160 |  |  |
| 6 | FCOMPUTEID | MRP运算标识 | varchar(160) | 160 |  |  |
| 7 | FDEMANDORGID | 需求组织 | int | - |  |  |

### 11. `TM_MRP_ITEMINDEGREE` — TM_MRP_ITEMINDEGREE(物料的入度表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FITEM | FITEM | int | - |  |  |
| 2 | FMASTERID | FMASTERID | int | - |  |  |
| 3 | FINDEGREE | FINDEGREE | int | - |  |  |

### 12. `TM_MRP_LWBOMCODEITEMS` — TM_MRP_LWBOMCODEITEMS(物料集合)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FITEM | FITEM | int | - |  |  |
| 2 | FMASTERID | FMASTERID | int | - |  |  |
| 3 | FWORKSHOPID | FWORKSHOPID | int | - |  |  |
| 4 | FLOWESTCODE | FLOWESTCODE | int | - |  |  |
| 5 | FIRESUBFLAG | FIRESUBFLAG | int | - |  |  |
| 6 | FSUBSFLAG | FSUBSFLAG | int | - |  |  |

### 13. `TM_MRP_LWBOMCODERESULT` — TM_MRP_LWBOMCODERESULT(记录检查出的环路的结果表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FgroupNo | FgroupNo | int | - |  |  |
| 2 | Fitem | Fitem | int | - |  |  |
| 3 | Fmasterid | Fmasterid | int | - |  |  |
| 4 | Fbom | Fbom | int | - |  |  |
| 5 | Fsubsgroup | Fsubsgroup | int | - |  |  |
| 6 | Fsubs | Fsubs | int | - |  |  |

### 14. `TM_MRP_LWBOMCODESTACK` — TM_MRP_LWBOMCODESTACK(模拟栈操作用到的表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | Fitem | Fitem | int | - |  |  |
| 2 | Fmasterid | Fmasterid | int | - |  |  |
| 3 | Fbom | Fbom | int | - |  |  |
| 4 | Fsubs | Fsubs | int | - |  |  |
| 5 | Fsubsgroup | Fsubsgroup | int | - |  |  |
| 6 | Fseq | Fseq | int | - |  |  |

### 15. `TM_MRP_LWBOMCODETEMPITEMS` — TM_MRP_LWBOMCODETEMPITEMS(BOM展开每一层物料的记录集合)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FITEM | FITEM | int | - |  |  |
| 2 | FMASTERID | FMASTERID | int | - |  |  |
| 3 | FWORKSHOPID | FWORKSHOPID | int | - |  |  |
| 4 | FLOWESTCODE | FLOWESTCODE | int | - |  |  |
| 5 | FINDEGREE | FINDEGREE | int | - |  |  |
| 6 | FIRESUBFLAG | FIRESUBFLAG | int | - |  |  |
| 7 | FgroupId | FgroupId | int | - |  |  |

### 16. `TM_MRP_SUPPLYDATA` — TM_MRP_SUPPLYDATA(MRP供应数据查询临时表)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - |  | PK |
| 2 | FENTRYID | 分录主键 | int | - |  | PK |
| 3 | FSUPPLYFORMID | 供应单据类型 | varchar(36) | 36 |  |  |
| 4 | FSUPPLYINTERID | 供应单内码 | varchar(36) | 36 |  |  |
| 5 | FSUPPLYBILLNO | 供应单单据号 | varchar(36) | 36 |  |  |
| 6 | FSUPPLYENTRYID | 供应单分录内码 | varchar(36) | 36 |  |  |
| 7 | FMATERIALID | 物料内码 | int | - |  |  |
| 8 | FBASEUNITID | 基本单位 | int | - |  |  |
| 9 | FBASEQTY | 基本单位数量 | decimal(23,10) | 23 |  |  |
| 10 | FBOMID | Bom内码 | int | - |  |  |
| 11 | FMTONO | Mto号 | nvarchar(255) | 255 |  |  |
| 12 | FAUXPROPID | 辅助属性 | int | - |  |  |
| 13 | FGENERATEID | 唯一标识 | varchar(36) | 36 |  |  |
| 14 | FDATE | 供应时间 | datetime | - |  |  |

### 17. `TM_MRP_TEMPBOMRELATION` — TM_MRP_TEMPBOMRELATION (临时BOM关系集合（用于记录被怀疑的BOM关系）)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FfatherM | FfatherM | int | - |  |  |
| 2 | FfatherGroup | FfatherGroup | int | - |  |  |
| 3 | FsonM | FsonM | int | - |  |  |
| 4 | FsonGroup | FsonGroup | int | - |  |  |
| 5 | FbomID | FbomID | int | - |  |  |
| 6 | FsubsID | FsubsID | int | - |  |  |
| 7 | Fflag | Fflag | int | - |  |  |

### 18. `TM_PLN_BILLPRIORITY` — TM_PLN_BILLPRIORITY(单据优先级固定临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFormId | 单据类型 | varchar(36) | 36 |  |  |
| 2 | FInterId | 单据内码 | varchar(36) | 36 |  |  |
| 3 | FEntryId | 单据分录 | varchar(36) | 36 |  |  |
| 4 | FPriority | 优先级 | int | - |  |  |

### 19. `TM_PLN_BILLPRIORITY_INT` — TM_PLN_BILLPRIORITY_INT(单据优先级固定临时表,字段为整型)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFormId | 单据类型 | varchar(36) | 36 |  |  |
| 2 | FInterId | 单据内码 | int | - |  |  |
| 3 | FEntryId | 单据分录 | int | - |  |  |
| 4 | FPriority | 优先级 | int | - |  |  |

### 20. `TM_PLN_MTRLSUBSUGRPT` — TM_PLN_MTRLSUBSUGRPT(物料替代建议表)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - |  | PK |
| 2 | FENTRYID | 分键主键 | int | - |  | PK |
| 3 | FBILLNO | 单据编号 | varchar(36) | 36 |  |  |
| 4 | fbillname | 单据名 | varchar(36) | 36 |  |  |
| 5 | fmtrlname | 物料名称 | nvarchar(255) | 255 |  |  |
| 6 | fmtrlnumber | 物料编码 | nvarchar(80) | 80 |  |  |
| 7 | fmtrlspecial | 物料规格型号 | nvarchar(510) | 510 |  |  |
| 8 | funitid | 单位名称 | varchar(36) | 36 |  |  |
| 9 | fAuxPropId | 辅助属性 | int | - |  |  |
| 10 | fAuxPropName | 辅助属性名称 | varchar(36) | 36 |  |  |
| 11 | fbomid | 物料清单 | varchar(36) | 36 |  |  |
| 12 | fselqty | 辅助数量 | decimal(23,10) | 23 |  |  |
| 13 | fmtono | MTO号 | nvarchar(255) | 255 |  |  |
| 14 | fdemandqty | 需求数量 | decimal(23,10) | 23 |  |  |
| 15 | fdemanddate | 需求日期 | datetime | - |  |  |
| 16 | fiskey | 是否关键件 | char(1) | 1 |  |  |
| 17 | FREPLACEGROUP | 替代组号 | int | - |  |  |
| 18 | FREPLACEPRIORITY | 替代优先级 | varchar(36) | 36 |  |  |
| 19 | FMATERIALTYPE | 物料类型 | char(1) | 1 |  |  |
| 20 | frootbillno | 根单据号 | varchar(36) | 36 |  |  |
| 21 | fparentbillno | 父单据号 | varchar(36) | 36 |  |  |

### 21. `TM_PLN_MTRLSUPDEMANDRPT` — TM_PLN_MTRLSUPDEMANDRPT(物料供需汇总表临时表)

- 字段 **28** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料内码 | int | - |  |  |
| 2 | FBASEUNITID | 基本单位 | int | - |  |  |
| 3 | FBASEUNITIDNAME | 基本单位名称 | nvarchar(100) | 100 |  |  |
| 4 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 5 | FMATERIALMODEL | 物料型号 | nvarchar(510) | 510 |  |  |
| 6 | FMATERIALNUMBER | 物料编码 | nvarchar(80) | 80 |  |  |
| 7 | FBOMID | 物料清单 | int | - |  |  |
| 8 | FBOMNUMBER | 物料清单编码 | nvarchar(255) | 255 |  |  |
| 9 | FMTONO | MTO号 | nvarchar(255) | 255 |  |  |
| 10 | FAUXPROPID | 辅助属性 | int | - |  |  |
| 11 | FAUXPROPNAME | 辅助属性名称 | nvarchar(255) | 255 |  |  |
| 12 | FDEMANDDATE | 需求日期 | datetime | - |  |  |
| 13 | FOPENSTOCKQTY | 期初库存数量 | decimal(23,10) | 23 |  |  |
| 14 | FGROSSREQUIREQTY | 数量 | decimal(23,10) | 23 |  |  |
| 15 | FALLOWSTOCKQTY | 库存数量 | decimal(23,10) | 23 |  |  |
| 16 | FNETCALCQTY | 净需求数量 | decimal(23,10) | 23 |  |  |
| 17 | FPLANORDERQTY | 计划订单量 | decimal(23,10) | 23 |  |  |
| 18 | FCLOSESTOCKQTY | 期末量 | decimal(23,10) | 23 |  |  |
| 19 | FMASTERID | 物料MASTERID | int | - |  |  |
| 20 | FUSEORGID | 使用组织 | int | - |  |  |
| 21 | FSUPPLYFORMID | 供应单据类型 | nvarchar(100) | 100 |  |  |
| 22 | FSUPPLYINTERID | 供应单据内码 | nvarchar(100) | 100 |  |  |
| 23 | FSUPPLYENTRYID | 供应单据分录内码 | nvarchar(100) | 100 |  |  |
| 24 | FISGROUP | 分组类型 | char(1) | 1 |  |  |
| 25 | FSAFESTOCKQTY | 安全库存数量 | decimal(23,10) | 23 |  |  |
| 26 | FALLOCATEDQTY | 己分配数量 | decimal(23,10) | 23 |  |  |
| 27 | FROQTY | 组织间需求数量 | decimal(23,10) | 23 |  |  |
| 28 | FIsIncludeStock | 是否包含库存 | char(1) | 1 |  |  |

### 22. `TM_PLN_MTRLSUPDMDERPT` — TM_PLN_MTRLSUPDMDERPT(物料供需明细表临时表)

- 字段 **35** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FISDEMAND | 是否需求 | int | - |  |  |
| 2 | FMATERIALID | 物料内码 | int | - |  |  |
| 3 | FBASEUNITID | 基本单位 | int | - |  |  |
| 4 | FBASEUNITIDNAME | 基本单位名称 | nvarchar(100) | 100 |  |  |
| 5 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 6 | FMATERIALMODEL | 物料型号 | nvarchar(510) | 510 |  |  |
| 7 | FMATERIALNUMBER | 物料编号 | nvarchar(100) | 100 |  |  |
| 8 | FBOMID | 物料清单 | int | - |  |  |
| 9 | FBOMNUMBER | 物料编码 | nvarchar(255) | 255 |  |  |
| 10 | FMTONO | MTO号 | nvarchar(255) | 255 |  |  |
| 11 | FAUXPROPID | 辅助属性 | int | - |  |  |
| 12 | FAUXPROPNAME | 辅助属性名称 | nvarchar(255) | 255 |  |  |
| 13 | FDEMANDDATE | 需求日期 | datetime | - |  |  |
| 14 | FOPENSTOCKQTY | 期初数量 | decimal(23,10) | 23 |  |  |
| 15 | FGROSSREQUIREQTY | 数量 | decimal(23,10) | 23 |  |  |
| 16 | FALLOWSTOCKQTY | 库存数量 | decimal(23,10) | 23 |  |  |
| 17 | FNETCALCQTY | 净需求量 | decimal(23,10) | 23 |  |  |
| 18 | FPLANORDERQTY | 计划订单量 | decimal(23,10) | 23 |  |  |
| 19 | FCLOSESTOCKQTY | 期末数量 | decimal(23,10) | 23 |  |  |
| 20 | FSUPPLYFORMID_ID | 供应单据类型 | nvarchar(100) | 100 |  |  |
| 21 | FSUPPLYFORMID | 供应单据类型名称 | nvarchar(100) | 100 |  |  |
| 22 | FSUPPLYBILLID | 单据内码 | int | - |  |  |
| 23 | FSUPPLYBILLNO | 单据编号 | nvarchar(100) | 100 |  |  |
| 24 | FSUPPLYBILLENTRYID | 单据分录内码 | int | - |  |  |
| 25 | FBILLSEQ | 单据分录行号 | int | - |  |  |
| 26 | FBOMIDFILTER | 物料清单过滤 | int | - |  |  |
| 27 | FMTONOFILTER | MTO号过滤 | nvarchar(255) | 255 |  |  |
| 28 | FAUXPROPIDFILTER | 辅助属性过滤 | int | - |  |  |
| 29 | FAUXPROPNAMEFILTER | 辅助属性名称过滤 | nvarchar(255) | 255 |  |  |
| 30 | FMASTERID | 物料MASTERID | int | - |  |  |
| 31 | FUSEORGID | 使用组织 | int | - |  |  |
| 32 | FROQTY | 组织间需求数量 | decimal(23,10) | 23 |  |  |
| 33 | FBIZORGID | 业务组织内码 | int | - |  |  |
| 34 | FSUPPLYORDEMAND | 供需 | nvarchar(100) | 100 |  |  |
| 35 | FBIZORGNAME | 业务组织 | nvarchar(100) | 100 |  |  |

### 23. `TM_PLN_MTRLSUPDMEXPRPT` — TM_PLN_MTRLSUPDMEXPRPT(物料供需例外表)

- 字段 **30** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRELATIONFORMID | 单据类型 | varchar(36) | 36 |  |  |
| 2 | FRELATIONINTERID | 单据内码 | varchar(36) | 36 |  |  |
| 3 | FRELATIONENTRYID | 单据分录内码 | varchar(36) | 36 |  |  |
| 4 | FSEQ | 序号 | int | - |  |  |
| 5 | FOrgId | 组织 | int | - |  |  |
| 6 | FSupplyOrg | 供应组织 | varchar(255) | 255 |  |  |
| 7 | FBillName | 单据名 | varchar(255) | 255 |  |  |
| 8 | FBillNO | 单据编号 | varchar(36) | 36 |  |  |
| 9 | FBillNOAndSeq | 单据编号与行号 | varchar(100) | 100 |  |  |
| 10 | FMaterialId | 物料内码 | int | - |  |  |
| 11 | FMaterialNumber | 物料编码 | nvarchar(80) | 80 |  |  |
| 12 | FMaterialName | 物料名称 | nvarchar(255) | 255 |  |  |
| 13 | FMaterialModel | 物型型号 | nvarchar(510) | 510 |  |  |
| 14 | FUnitId | 单位 | int | - |  |  |
| 15 | FPrecision | 精度 | int | - |  |  |
| 16 | FUnitName | 单位名称 | varchar(80) | 80 |  |  |
| 17 | FBomId | 物料清单 | int | - |  |  |
| 18 | FBomNumber | 物料清单编号 | varchar(255) | 255 |  |  |
| 19 | FMtoNo | MTO号 | varchar(255) | 255 |  |  |
| 20 | FAuxPropId | 辅助属性 | varchar(36) | 36 |  |  |
| 21 | FAuxPropName | 辅助属性名称 | varchar(36) | 36 |  |  |
| 22 | FPlanQty | 计划数量 | decimal(23,10) | 23 |  |  |
| 23 | FExpCode | 例外编码 | varchar(36) | 36 |  |  |
| 24 | FExpInfoDescription | 例外描述 | varchar(200) | 200 |  |  |
| 25 | FPlanDate | 计划日期 | datetime | - |  |  |
| 26 | FProposalDate | 建议日期 | datetime | - |  |  |
| 27 | FPlanFinishDate | 计划完工日期 | datetime | - |  |  |
| 28 | FAdjustDay | 建议修改日期 | int | - |  |  |
| 29 | FProposalFinishDate | 建议完工日期 | datetime | - |  |  |
| 30 | FProposalQty | 建议数量 | decimal(23,10) | 23 |  |  |

### 24. `TM_PLN_PLANAREANODE` — TM_PLN_PLANAREANODE(计划区节点固定临界时表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FNodeId | 节点内码 | int | - |  |  |
| 2 | FNodeName | 节点名称 | nvarchar(80) | 80 |  |  |
| 3 | FNodeCode | 节点代码 | int | - |  |  |
| 4 | FNodeLevelSeq | 节点序号 | int | - |  |  |
| 5 | FNodeShowType | 节点类型 | int | - |  |  |

### 25. `TM_PLN_PLANAREANODELINK` — TM_PLN_PLANAREANODELINK(计划区连线固定临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FNodeId | 节点内码 | int | - |  |  |
| 2 | FNodeParent | 父项节点内码 | int | - |  |  |

### 26. `TM_PLN_PLANWSBOMRELATION` — TM_PLN_PLANWSBOMRELATION(计划车间BOM关系集合)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBOMID | BOM内码 | int | - |  |  |
| 2 | FFATHERMATERIALID | 父项物料内码 | int | - |  |  |
| 3 | FCHILDMATERIALID | 子项物料内码 | int | - |  |  |

### 27. `TM_PLN_PLANWSMATERIALMAP` — TM_PLN_PLANWSMATERIALMAP(物料计划车间对应集合)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料内码 | int | - |  |  |
| 2 | FPLANWORKSHOPID | 计划车间内码 | int | - |  |  |

### 28. `TM_PLN_PLANWSRELATION` — TM_PLN_PLANWSRELATION(计划车间的需求计划车间关系集合表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPLANWORKSHOP | 计划车间内码 | int | - |  |  |
| 2 | FPLANWORKSHOPR | 关系内码 | int | - |  |  |
| 3 | FRELATIONTYPE | 关系类型 | int | - |  |  |

### 29. `TM_PLN_PLANWSRELATIONFLAG` — TM_PLN_PLANWSRELATIONFLAG(计划车间的需求计划车间关系临时表(用于每一层展开))

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPLANWORKSHOP | 计划车间内码 | int | - |  |  |
| 2 | FPLANWORKSHOPR | 关系内码 | int | - |  |  |
| 3 | FFLAG | 层级 | int | - |  |  |

### 30. `TM_PLN_RESERVEQUERY` — TM_PLN_RESERVEQUERY(预留查询固定临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFormId | 单据类型 | varchar(36) | 36 |  |  |
| 2 | FInterId | 单据内码 | varchar(36) | 36 |  |  |
| 3 | FEntryId | 单据分录 | varchar(36) | 36 |  |  |

### 31. `TM_PLN_SUBSTITUTE` — TM_PLN_SUBSTITUTE(替代检查表头固定临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSUBSID | 替代内码 | int | - |  |  |
| 2 | FMATERIALID | 物料内码 | int | - |  |  |
| 3 | FISMAIN | 是否主料 | int | - |  |  |
| 4 | FGROUP | 替代分组 | int | - |  |  |

### 32. `TM_PLN_SUBSTITUTECONDITIONS` — TM_PLN_SUBSTITUTECONDITIONS(替代检查固定临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSUBSID | 替代内码 | int | - |  |  |
| 2 | FBOMID | BOM内码 | int | - |  |  |
| 3 | FMATERIALID | 物料内码 | int | - |  |  |
| 4 | FISAPPLICABLEBOM | 是否指定bom | int | - |  |  |

### 33. `TM_PLN_SUPPLYMANAGECHECK` — TM_PLN_SUPPLYMANAGECHECK(供应来源检查表)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSEORGID | 使用组织 | int | - |  |  |
| 2 | FDEMANDORGID | 需求组织 | int | - |  |  |
| 3 | FMATERIALID | 物料编码 | int | - |  |  |
| 4 | FMASTERID | 物料内码 | int | - |  |  |
| 5 | FISPRODUCE | 是否生产 | char(1) | 1 |  |  |
| 6 | FISSUBCONTRACT | 是否委外 | char(1) | 1 |  |  |
| 7 | FISPURCHAS | 是否采购 | char(1) | 1 |  |  |
| 8 | FISPRDCHECK | 生产检查 | char(1) | 1 |  |  |
| 9 | FISSUBCHECK | 委外检查 | char(1) | 1 |  |  |
| 10 | FISPURCHECK | 采购检查 | char(1) | 1 |  |  |
| 11 | FSUPPLYSOURCEID | 供应来源ID | int | - |  |  |
| 12 | FSUPPLYMATERIALID | 供应来源物料编码 | int | - |  |  |
| 13 | FSUPPLYORGID | 供应来源使用组织 | int | - |  |  |
| 14 | FSUPRATE | 供应比例 | decimal(23,10) | 23 |  |  |
| 15 | FPRDRATE | 生产比例 | decimal(23,10) | 23 |  |  |
| 16 | FPURRATE | 采购比例 | decimal(23,10) | 23 |  |  |
| 17 | FSUBRATE | 委外比例 | decimal(23,10) | 23 |  |  |
| 18 | FSUPPLYTYPE | 供应规则 | char(1) | 1 |  |  |
| 19 | FSUPPLYDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 20 | FSUPPLYFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 21 | FCOMPUTEID | 运算号 | varchar(36) | 36 |  |  |

### 34. `TM_PLN_WriteOrgMap` — TM_PLN_WriteOrgMap(冲销临时表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSRCID | 源内码 | int | - |  |  |
| 2 | FDESTID | 目标内码 | int | - |  |  |
| 3 | FMTRLID | 物料内码 | int | - |  |  |
| 4 | FAUXPROPID | 辅助属性内码 | int | - |  |  |
| 5 | FKEY | 唯一标识 | varchar(36) | 36 |  |  |

### 35. `TM_PRD_MOEXECUTESDRPT` — TM_PRD_MOEXECUTESDRPT(生产订单执行明细表和生产订单执行汇总表表)

- 字段 **45** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORDERBY | FORDERBY | INT | - | ✓ |  |
| 2 | FPRDUNITDIGIT | FPRDUNITDIGIT | INT | - | ✓ |  |
| 3 | FFORMID | FFORMID | VARCHAR(36) | 36 | ✓ |  |
| 4 | FMOBILLID | FMOBILLID | INT | - | ✓ |  |
| 5 | FMOENTRYID | FMOENTRYID | INT | - | ✓ |  |
| 6 | FREQUESTORGID | FREQUESTORGID | INT | - | ✓ |  |
| 7 | FREQUESTORGNAME | FREQUESTORGNAME | NVARCHAR(255) | 255 |  |  |
| 8 | FINSTOCKOWNERTYPEID | FINSTOCKOWNERTYPEID | VARCHAR(36) | 36 |  |  |
| 9 | FINSTOCKOWNERTYPENAME | FINSTOCKOWNERTYPENAME | NVARCHAR(100) | 100 |  |  |
| 10 | FINSTOCKOWNERID | FINSTOCKOWNERID | INT | - |  |  |
| 11 | FINSTOCKOWNERNAME | FINSTOCKOWNERNAME | NVARCHAR(80) | 80 |  |  |
| 12 | FMATERIALID | FMATERIALID | INT | - |  |  |
| 13 | FMATERIALNUMBER | FMATERIALNUMBER | NVARCHAR(80) | 80 |  |  |
| 14 | FMATERIALNAME | FMATERIALNAME | NVARCHAR(255) | 255 |  |  |
| 15 | FMATERIALMODEL | FMATERIALMODEL | NVARCHAR(510) | 510 |  |  |
| 16 | FWORKSHOPID | FWORKSHOPID | INT | - |  |  |
| 17 | FWORKSHOPNAME | FWORKSHOPNAME | NVARCHAR(255) | 255 |  |  |
| 18 | FPRDUNITID | FPRDUNITID | INT | - |  |  |
| 19 | FPRDUNITNAME | FPRDUNITNAME | NVARCHAR(80) | 80 |  |  |
| 20 | FMOBILLTYPEID | FMOBILLTYPEID | VARCHAR(36) | 36 |  |  |
| 21 | FMOBILLTYPENAME | FMOBILLTYPENAME | NVARCHAR(80) | 80 |  |  |
| 22 | FMOBILLNO | FMOBILLNO | NVARCHAR(80) | 80 |  |  |
| 23 | FMOENTRYSEQ | FMOENTRYSEQ | INT | - | ✓ |  |
| 24 | FPRODUCTTYPEID | FPRODUCTTYPEID | INT | - |  |  |
| 25 | FPRODUCTTYPENAME | FPRODUCTTYPENAME | NVARCHAR(100) | 100 |  |  |
| 26 | FAUXPROPID | FAUXPROPID | INT | - | ✓ |  |
| 27 | FAUXPROP | FAUXPROP | NVARCHAR(1000) | 1000 |  |  |
| 28 | FBOMID | FBOMID | INT | - |  |  |
| 29 | FBOMNUMBER | FBOMNUMBER | NVARCHAR(255) | 255 |  |  |
| 30 | FPLANSTARTDATE | FPLANSTARTDATE | DATETIME | - |  |  |
| 31 | FPLANFINISHDATE | FPLANFINISHDATE | DATETIME | - |  |  |
| 32 | FCONVEYDATE | FCONVEYDATE | DATETIME | - |  |  |
| 33 | FSTARTDATE | FSTARTDATE | DATETIME | - |  |  |
| 34 | FFINISHDATE | FFINISHDATE | DATETIME | - |  |  |
| 35 | FPLANQTY | FPLANQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 36 | FFINISHQTY | FFINISHQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 37 | FSTOCKINQUAQTY | FSTOCKINQUAQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 38 | FSTOCKINFAILQTY | FSTOCKINFAILQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 39 | FSTOCKINSCRAPQTY | FSTOCKINSCRAPQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 40 | FPLANFINISHPERCENT | FPLANFINISHPERCENT | DECIMAL(19,2) | 19 | ✓ |  |
| 41 | FQUAPERCENT | FQUAPERCENT | DECIMAL(19,2) | 19 | ✓ |  |
| 42 | FISGROUP | FISGROUP | CHAR(1) | 1 | ✓ |  |
| 43 | FPICKEDQTY | 已领套数 | decimal(23,10) | 23 | ✓ |  |
| 44 | FPRDURNUM | 生产单位换算分子 | decimal(19,6) | 19 | ✓ |  |
| 45 | FPRDURNOM | 生产单位换算分母 | decimal(19,6) | 19 | ✓ |  |

### 36. `TM_PRD_MOPICKEDDETAILRPT` — TM_PRD_MOPICKEDDETAILRPT(生产订单领料明细表)

- 字段 **52** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORDERBY | 排序方式 | int | - | ✓ |  |
| 2 | FPRDUNITDIGIT | 生产单位数量精度 | int | - | ✓ |  |
| 3 | FMOBILLID | 生产订单内码 | int | - | ✓ |  |
| 4 | FMOENTRYID | 生产订单分录内码 | int | - | ✓ |  |
| 5 | FWORKSHOPID | 生产车间 | int | - |  |  |
| 6 | FWORKSHOPNAME | 生产车间名称 | nvarchar(255) | 255 |  |  |
| 7 | FMOBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 8 | FMOBILLTYPENAME | 单据类型名称 | nvarchar(80) | 80 |  |  |
| 9 | FMOBILLNO | 生产订单编号 | nvarchar(80) | 80 |  |  |
| 10 | FMOENTRYSEQ | 生产订单行号 | int | - |  |  |
| 11 | FSTATUS | 业务状态 | char(1) | 1 |  |  |
| 12 | FMATERIALID | 产品编码ID | int | - |  |  |
| 13 | FMATERIALNUMBER | 产品编码号 | nvarchar(80) | 80 |  |  |
| 14 | FMATERIALNAME | 产品名称 | nvarchar(255) | 255 |  |  |
| 15 | FMATERIALMODEL | 规格型号 | nvarchar(510) | 510 |  |  |
| 16 | FBOMID | BOM版本 | int | - |  |  |
| 17 | FBOMNUMBER | BOM版本号 | nvarchar(255) | 255 |  |  |
| 18 | FPRDUNITID | 产品单位 | int | - |  |  |
| 19 | FPRDUNITNAME | 产品单位名称 | nvarchar(80) | 80 |  |  |
| 20 | FPLANSTARTDATE | 计划开工日期 | datetime | - |  |  |
| 21 | FPLANFINISHDATE | 计划完工日期 | datetime | - |  |  |
| 22 | FCONVEYDATE | 下达日期 | datetime | - |  |  |
| 23 | FCHILDMATERIALID | 子项物料编码 | int | - |  |  |
| 24 | FCHILDMATERIALNUMBER | 子项物料编码号 | nvarchar(80) | 80 |  |  |
| 25 | FCHILDMATERIALNAME | 子项物料名称 | nvarchar(255) | 255 |  |  |
| 26 | FSPECIFICATION | 子项规格型号 | nvarchar(510) | 510 |  |  |
| 27 | FCHILDUNITID | 子项单位 | int | - | ✓ |  |
| 28 | FCHILDUNITIDNAME | 子项单位名称 | nvarchar(80) | 80 |  |  |
| 29 | FSCRAPRATE | 损耗率% | decimal(19,6) | 19 |  |  |
| 30 | FISSUETYPE | 发料方式 | char(1) | 1 | ✓ |  |
| 31 | FBACKFLUSHTYPE | 倒冲时机 | char(1) | 1 |  |  |
| 32 | FNUMERATOR | 分子 | decimal(23,10) | 23 | ✓ |  |
| 33 | FDENOMINATOR | 分母 | decimal(23,10) | 23 | ✓ |  |
| 34 | FPRDQTY | 生产数量 | decimal(23,10) | 23 | ✓ |  |
| 35 | FREPORTQTY | 汇报数量 | decimal(23,10) | 23 | ✓ |  |
| 36 | FSTOCKINQTY | 入库数量 | decimal(23,10) | 23 | ✓ |  |
| 37 | FRESTKQTY | 退库数量 | decimal(23,10) | 23 | ✓ |  |
| 38 | FPICKMTRLQTY | 领料套数 | decimal(23,10) | 23 | ✓ |  |
| 39 | FMUSTQTY | 应发数量 | decimal(23,10) | 23 | ✓ |  |
| 40 | FPICKEDQTY | 已领数量 | decimal(23,10) | 23 | ✓ |  |
| 41 | FREPICKEDQTY | 补领数量 | decimal(23,10) | 23 | ✓ |  |
| 42 | FSCRAPQTY | 报废数量 | decimal(23,10) | 23 | ✓ |  |
| 43 | FGOODRETURNQTY | 良品退料数量 | decimal(23,10) | 23 | ✓ |  |
| 44 | FINCDEFECTRETURNQTY | 来料不良退料数 | decimal(23,10) | 23 | ✓ |  |
| 45 | FPRCDEFECTRETURNQTY | 作业不良退料数 | decimal(23,10) | 23 | ✓ |  |
| 46 | FCONSUMEQTY | 已消耗数量 | decimal(23,10) | 23 | ✓ |  |
| 47 | FWIPQTY | 在制材料数量 | decimal(23,10) | 23 | ✓ |  |
| 48 | FAUXPROPID | 辅助属性ID | int | - |  |  |
| 49 | FAUXPROP | 辅助属性 | nvarchar(1000) | 1000 |  |  |
| 50 | FISSUETYPENAME | 发料方式名称 | nvarchar(100) | 100 | ✓ |  |
| 51 | FBACKFLUSHTYPENAME | 倒冲时机名称 | nvarchar(100) | 100 |  |  |
| 52 | FSTATUSNAME | 业务状态名称 | nvarchar(100) | 100 |  |  |

### 37. `TM_PRD_MOPICKEDDIFFRPT` — TM_PRD_MOPICKEDDIFFRPT(生产领料差异汇总表)

- 字段 **49** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORDERBY | FORDERBY | INT | - | ✓ |  |
| 2 | FPRDUNITDIGIT | FPRDUNITDIGIT | INT | - | ✓ |  |
| 3 | FSTKUNITDIGIT | FSTKUNITDIGIT | INT | - | ✓ |  |
| 4 | FPPID | FPPID | INT | - | ✓ |  |
| 5 | FPPEID | FPPEID | INT | - | ✓ |  |
| 6 | FMATERIALID | FMATERIALID | INT | - |  |  |
| 7 | FMATERIALNUMBER | FMATERIALNUMBER | NVARCHAR(80) | 80 |  |  |
| 8 | FMATERIALNAME | FMATERIALNAME | NVARCHAR(255) | 255 |  |  |
| 9 | FMATERIALMODEL | FMATERIALMODEL | NVARCHAR(510) | 510 |  |  |
| 10 | FCHITEMID | FCHITEMID | INT | - |  |  |
| 11 | FCHITEMNUMBER | FCHITEMNUMBER | NVARCHAR(80) | 80 |  |  |
| 12 | FCHITEMNAME | FCHITEMNAME | NVARCHAR(255) | 255 |  |  |
| 13 | FCHITEMMODEL | FCHITEMMODEL | NVARCHAR(510) | 510 |  |  |
| 14 | FWORKSHOPID | FWORKSHOPID | INT | - |  |  |
| 15 | FWORKSHOPNAME | FWORKSHOPNAME | NVARCHAR(255) | 255 |  |  |
| 16 | FPRDUNITID | FPRDUNITID | INT | - |  |  |
| 17 | FPRDUNITNAME | FPRDUNITNAME | NVARCHAR(80) | 80 |  |  |
| 18 | FSTKUNITID | FSTKUNITID | INT | - |  |  |
| 19 | FSTKUNITNAME | FSTKUNITNAME | NVARCHAR(80) | 80 |  |  |
| 20 | FBACKFLUSH | FBACKFLUSH | NVARCHAR(100) | 100 |  |  |
| 21 | FBOMID | FBOMID | INT | - |  |  |
| 22 | FBOMNUMBER | FBOMNUMBER | NVARCHAR(255) | 255 |  |  |
| 23 | FAUXPROPID | FAUXPROPID | INT | - |  |  |
| 24 | FAUXPROP | FAUXPROP | NVARCHAR(1000) | 1000 |  |  |
| 25 | FSUPPLYORGID | FSUPPLYORGID | INT | - |  |  |
| 26 | FSUPPLYORGNAME | FSUPPLYORGNAME | NVARCHAR(255) | 255 |  |  |
| 27 | FSTOCKID | FSTOCKID | INT | - |  |  |
| 28 | FSTOCKNAME | FSTOCKNAME | NVARCHAR(80) | 80 |  |  |
| 29 | FSTOCKLOCID | FSTOCKLOCID | INT | - |  |  |
| 30 | FSTOCKLOC | FSTOCKLOC | NVARCHAR(1000) | 1000 |  |  |
| 31 | FFORMID | FFORMID | VARCHAR(36) | 36 |  |  |
| 32 | FPPBILLID | FPPBILLID | INT | - |  |  |
| 33 | FPPENTRYID | FPPENTRYID | INT | - |  |  |
| 34 | FMOBILLNO | FMOBILLNO | NVARCHAR(80) | 80 |  |  |
| 35 | FMOENTRYSEQ | FMOENTRYSEQ | INT | - |  |  |
| 36 | FPLANSTARTDATE | FPLANSTARTDATE | DATETIME | - |  |  |
| 37 | FPLANFINISHDATE | FPLANFINISHDATE | DATETIME | - |  |  |
| 38 | FPLANQTY | FPLANQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 39 | FRPTQTY | FRPTQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 40 | FSTOCKINQUAQTY | FSTOCKINQUAQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 41 | FSTOCKINFAILQTY | FSTOCKINFAILQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 42 | FSTOCKINSCRAPQTY | FSTOCKINSCRAPQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 43 | FNEEDPICKQTY | FNEEDPICKQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 44 | FPICKEDQTY | FPICKEDQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 45 | FPICKEDDIFFQTY | FPICKEDDIFFQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 46 | FNEEDBACKFLUSHQTY | FNEEDBACKFLUSHQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 47 | FBACKFLUSHEDQTY | FBACKFLUSHEDQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 48 | FBACKFLUSHEDDIFFQTY | FBACKFLUSHEDDIFFQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 49 | FISGROUP | FISGROUP | CHAR(1) | 1 | ✓ |  |

### 38. `TM_PRD_MOPICKEDEXCERPT` — TM_PRD_MOPICKEDEXCERPT(生产领料异常表)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORDERBY | FORDERBY | INT | - | ✓ |  |
| 2 | FSTKUNITDIGIT | FSTKUNITDIGIT | INT | - | ✓ |  |
| 3 | FMOBILLID | FMOBILLID | INT | - |  |  |
| 4 | FMOENTRYID | FMOENTRYID | INT | - |  |  |
| 5 | FMATERIALID | FMATERIALID | INT | - |  |  |
| 6 | FMATERIALNUMBER | FMATERIALNUMBER | NVARCHAR(80) | 80 |  |  |
| 7 | FMATERIALNAME | FMATERIALNAME | NVARCHAR(255) | 255 |  |  |
| 8 | FMATERIALMODEL | FMATERIALMODEL | NVARCHAR(510) | 510 |  |  |
| 9 | FCHITEMID | FCHITEMID | INT | - |  |  |
| 10 | FCHITEMNUMBER | FCHITEMNUMBER | NVARCHAR(80) | 80 |  |  |
| 11 | FCHITEMNAME | FCHITEMNAME | NVARCHAR(255) | 255 |  |  |
| 12 | FCHITEMMODEL | FCHITEMMODEL | NVARCHAR(510) | 510 |  |  |
| 13 | FWORKSHOPID | FWORKSHOPID | INT | - |  |  |
| 14 | FWORKSHOPNAME | FWORKSHOPNAME | NVARCHAR(255) | 255 |  |  |
| 15 | FSTKUNITID | FSTKUNITID | INT | - |  |  |
| 16 | FSTKUNITNAME | FSTKUNITNAME | NVARCHAR(80) | 80 |  |  |
| 17 | FFORMID | FFORMID | VARCHAR(36) | 36 |  |  |
| 18 | FPPBILLID | FPPBILLID | INT | - |  |  |
| 19 | FPPENTRYID | FPPENTRYID | INT | - |  |  |
| 20 | FMOBILLNO | FMOBILLNO | NVARCHAR(80) | 80 |  |  |
| 21 | FMOENTRYSEQ | FMOENTRYSEQ | INT | - |  |  |
| 22 | FCONVEYDATE | FCONVEYDATE | DATETIME | - |  |  |
| 23 | FINCDEFECTRETURNQTY | FINCDEFECTRETURNQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 24 | FPRCDEFECTRETURNQTY | FPRCDEFECTRETURNQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 25 | FREPICKEDQTY | FREPICKEDQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 26 | FSCRAPQTY | FSCRAPQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 27 | FISGROUP | FISGROUP | char(1) | 1 | ✓ |  |

### 39. `TM_PRD_MOPICKEDMTRLSRPT` — TM_PRD_MOPICKEDMTRLSRPT(生产订单领料汇总表)

- 字段 **38** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORDERBY | FORDERBY | INT | - | ✓ |  |
| 2 | FPRDUNITDIGIT | FPRDUNITDIGIT | INT | - | ✓ |  |
| 3 | FMATERIALNUMBER | FMATERIALNUMBER | NVARCHAR(80) | 80 |  |  |
| 4 | FMATERIALNAME | FMATERIALNAME | NVARCHAR(255) | 255 |  |  |
| 5 | FMATERIALMODEL | FMATERIALMODEL | NVARCHAR(510) | 510 |  |  |
| 6 | FREQUESTORGNAME | FREQUESTORGNAME | NVARCHAR(255) | 255 |  |  |
| 7 | FINSTOCKOWNERTYPENAME | FINSTOCKOWNERTYPENAME | NVARCHAR(100) | 100 |  |  |
| 8 | FINSTOCKOWNERNAME | FINSTOCKOWNERNAME | NVARCHAR(80) | 80 |  |  |
| 9 | FWORKSHOPNAME | FWORKSHOPNAME | NVARCHAR(255) | 255 |  |  |
| 10 | FPRDUNITNAME | FPRDUNITNAME | NVARCHAR(80) | 80 |  |  |
| 11 | FWORKGROUPNAME | FWORKGROUPNAME | NVARCHAR(80) | 80 |  |  |
| 12 | FPLANNERNAME | FPLANNERNAME | NVARCHAR(255) | 255 |  |  |
| 13 | FTRUSTTEED | FTRUSTTEED | CHAR(1) | 1 |  |  |
| 14 | FFORMID | FFORMID | VARCHAR(36) | 36 |  |  |
| 15 | FMOBILLID | FMOBILLID | INT | - |  |  |
| 16 | FMOENTRYID | FMOENTRYID | INT | - |  |  |
| 17 | FMOBILLNO | FMOBILLNO | NVARCHAR(80) | 80 |  |  |
| 18 | FMOENTRYSEQ | FMOENTRYSEQ | INT | - |  |  |
| 19 | FPLANSTARTDATE | FPLANSTARTDATE | DATETIME | - |  |  |
| 20 | FPLANFINISHDATE | FPLANFINISHDATE | DATETIME | - |  |  |
| 21 | FPLANQTY | FPLANQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 22 | FSTOCKINQUAQTY | FSTOCKINQUAQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 23 | FSTOCKINFAILQTY | FSTOCKINFAILQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 24 | FPLANPICKEDQTY | FPLANPICKEDQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 25 | FPICKEDQTY | FPICKEDQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 26 | FSTOCKINSCRAPQTY | FSTOCKINSCRAPQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 27 | FPICKEDRATE | FPICKEDRATE | DECIMAL(23,10) | 23 | ✓ |  |
| 28 | FMATERIALID | FMATERIALID | INT | - | ✓ |  |
| 29 | FWORKSHOPID | FWORKSHOPID | INT | - | ✓ |  |
| 30 | FPRDUNITID | FPRDUNITID | INT | - | ✓ |  |
| 31 | FREQUESTORGID | FREQUESTORGID | INT | - | ✓ |  |
| 32 | FINSTOCKOWNERTYPEID | FINSTOCKOWNERTYPEID | VARCHAR(36) | 36 |  |  |
| 33 | FINSTOCKOWNERID | FINSTOCKOWNERID | INT | - | ✓ |  |
| 34 | FWORKGROUPID | FWORKGROUPID | INT | - | ✓ |  |
| 35 | FPLANNERID | FPLANNERID | INT | - | ✓ |  |
| 36 | FPRDURNUM | FPRDURNUM | DECIMAL(19,6) | 19 | ✓ |  |
| 37 | FPRDURNOM | FPRDURNOM | DECIMAL(19,6) | 19 | ✓ |  |
| 38 | FISGROUP | FISGROUP | CHAR(1) | 1 | ✓ |  |

### 40. `TM_QM_DEFECTPROCESSRPT` — TM_QM_DEFECTPROCESSRPT(不良品处理统计表临时表)

- 字段 **30** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDATE | 单据日期 | datetime | - |  |  |
| 2 | FBUSINESSTYPE | 业务类型 | nvarchar(100) | 100 |  |  |
| 3 | FSUPPLIERNAME | 供应商 | nvarchar(255) | 255 |  |  |
| 4 | FCUSTOMERNAME | 客户 | nvarchar(255) | 255 |  |  |
| 5 | FMATERIALNUMBER | 物料编码 | nvarchar(80) | 80 |  |  |
| 6 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 7 | FSPECIFICATION | 规格型号 | nvarchar(510) | 510 |  |  |
| 8 | FLOT | 批号 | nvarchar(255) | 255 |  |  |
| 9 | FUNITID | 单位 | nvarchar(80) | 80 |  |  |
| 10 | FUSEPOLICY | 检验单使用决策 | nvarchar(255) | 255 |  |  |
| 11 | FINSPECTDEFECTQTY | 检验不良数量 | decimal(23,10) | 23 |  |  |
| 12 | FDEFPROCESS | 不良处理 | nvarchar(255) | 255 |  |  |
| 13 | FDEFECTIVEQTY | 不良数量 | decimal(23,10) | 23 |  |  |
| 14 | FISDISCOUNT | 折让 | nvarchar(100) | 100 |  |  |
| 15 | FDISCOUNTQTY | 折让金额 | decimal(23,10) | 23 |  |  |
| 16 | FDISCOUNTSELECTQTY | 折让选单金额 | decimal(23,10) | 23 |  |  |
| 17 | FCURRENCY | 币别 | nvarchar(160) | 160 |  |  |
| 18 | FEXPENSE | 费用项目 | nvarchar(80) | 80 |  |  |
| 19 | FSETTLORGID | 结算组织 | nvarchar(80) | 80 |  |  |
| 20 | FPURORGID | 采购组织 | nvarchar(80) | 80 |  |  |
| 21 | FSALORGID | 销售组织 | nvarchar(80) | 80 |  |  |
| 22 | FINSPECTDEPID | 部门 | nvarchar(255) | 255 |  |  |
| 23 | FINSPECTGROUPID | 质检组 | nvarchar(80) | 80 |  |  |
| 24 | FINSPECTORID | 质检员 | nvarchar(255) | 255 |  |  |
| 25 | FSOURCEORGID | 来源组织 | nvarchar(80) | 80 |  |  |
| 26 | FINSPECTORGID | 质检组织 | nvarchar(80) | 80 |  |  |
| 27 | FSOURCEBILLNOSEQ | 检验单编号_行号 | nvarchar(100) | 100 |  |  |
| 28 | FUNITDIGIT | 单位精度 | int | - | ✓ |  |
| 29 | FCURRENCYDIGIT | 币别精度 | int | - | ✓ |  |
| 30 | FDEFECTPROCESSBILLID | 不良品处理单据内码 | int | - | ✓ |  |

### 41. `TM_QM_DEFECTREASONALSPRT` — TM_QM_DEFECTREASONALSPRT(缺陷原因分析表)

- 字段 **42** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSUPPLIERNUMBER | 供应商编码 | nvarchar(255) | 255 |  |  |
| 2 | FSUPPLIERNAME | 供应商名称 | nvarchar(255) | 255 |  |  |
| 3 | FWORKSHOPNUMBER | 生产车间编码 | nvarchar(255) | 255 |  |  |
| 4 | FWORKSHOPNAME | 生产车间名称 | nvarchar(255) | 255 |  |  |
| 5 | FINSPECTDEPTNUMBER | 检验部门编码 | nvarchar(255) | 255 |  |  |
| 6 | FINSPECTDEPTNAME | 检验部门名称 | nvarchar(255) | 255 |  |  |
| 7 | FINSPECTORNUMBER | 质检员编码 | nvarchar(255) | 255 |  |  |
| 8 | FINSPECTORNAME | 质检员名称 | nvarchar(255) | 255 |  |  |
| 9 | FMATERIALNUMBER | 物料编码 | nvarchar(80) | 80 |  |  |
| 10 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 11 | FSPECIFICATION | 规格型号 | nvarchar(510) | 510 |  |  |
| 12 | FUNITNAME | 单位名称 | nvarchar(80) | 80 |  |  |
| 13 | FINSPECTQTY | 检验数量 | decimal(23,10) | 23 |  |  |
| 14 | FINSPECTRESULT | 检验结果 | char(1) | 1 |  |  |
| 15 | FINSPECTRESULTNAME | 检验结果名称 | nvarchar(255) | 255 |  |  |
| 16 | FQUALIFIEDQTY | 合格数 | decimal(23,10) | 23 |  |  |
| 17 | FUNQUALIFIEDQTY | 不合格数 | decimal(23,10) | 23 |  |  |
| 18 | FSAMPLEDAMAGEQTY | 样本破坏数 | decimal(23,10) | 23 |  |  |
| 19 | FDEFECTTYPENAME | 缺陷类型 | nvarchar(100) | 100 |  |  |
| 20 | FDEFECTQTY | 缺陷数量 | decimal(23,10) | 23 |  |  |
| 21 | FDEFECTREASONNAME | 缺陷原因 | nvarchar(100) | 100 |  |  |
| 22 | FDEFECTLEVEL | 缺陷等级 | char(1) | 1 |  |  |
| 23 | FDEFECTLEVELNAME | 缺陷等级名称 | nvarchar(255) | 255 |  |  |
| 24 | FDEFECTRESULTNAME | 缺陷结果 | nvarchar(100) | 100 |  |  |
| 25 | FINSPECTBILLNUMBER | 检验单编号 | nvarchar(80) | 80 |  |  |
| 26 | FINSPECTBILLID | 检验单内码 | int | - |  |  |
| 27 | FBILLDATE | 单据日期 | datetime | - |  |  |
| 28 | FINSPECTBILLROWSEQ | 检验单行号 | int | - |  |  |
| 29 | FBUSINESSTYPE | 业务类型 | char(1) | 1 |  |  |
| 30 | FBUSINESSTYPENAME | 业务类型名称 | nvarchar(100) | 100 |  |  |
| 31 | FINSPECTSTATUS | 质检状态 | char(1) | 1 |  |  |
| 32 | FINSPECTSTATUSNAME | 质检状态名称 | nvarchar(100) | 100 |  |  |
| 33 | FINSPCOMPLETEDATE | 质检完成日期 | datetime | - |  |  |
| 34 | FINSPECTGROUPNAME | 质检组 | nvarchar(80) | 80 |  |  |
| 35 | FINORGNAME | 来源组织 | nvarchar(80) | 80 |  |  |
| 36 | FINSPECTORGNAME | 质检组织 | nvarchar(80) | 80 |  |  |
| 37 | FBILLENTRYID | 检验单分录内码 | int | - |  |  |
| 38 | FISGROUPSUM | 是否分组汇总 | char(1) | 1 |  |  |
| 39 | FDEFDETAILID | 缺陷记录 | int | - |  |  |
| 40 | FOPERNUMBER | 工序号 | int | - |  |  |
| 41 | FOPERDESCRIPTION | 工序说明 | nvarchar(255) | 255 |  |  |
| 42 | FDEFECTUNITDIGIT | 单位精度 | int | - |  |  |

### 42. `TM_QM_QUASTSCOMBINERPT` — TM_QM_QUASTSCOMBINERPT(质量统计合并表)

- 字段 **56** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSUPPLIERNUMBER | 供应商编码 | nvarchar(255) | 255 |  |  |
| 2 | FSUPPLIERNAME | 供应商名称 | nvarchar(255) | 255 |  |  |
| 3 | FWORKSHOPNUMBER | 生产车间编码 | nvarchar(255) | 255 |  |  |
| 4 | FWORKSHOPNAME | 生产车间名称 | nvarchar(255) | 255 |  |  |
| 5 | FMATERIALNUMBER | 物料编码 | nvarchar(80) | 80 |  |  |
| 6 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 7 | FSPECIFICATION | 规格型号 | nvarchar(510) | 510 |  |  |
| 8 | FSTOCKID | 仓库内码 | int | - |  |  |
| 9 | FSTOCKNAME | 仓库名称 | nvarchar(255) | 255 |  |  |
| 10 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 11 | FSTOCKLOCNAME | 仓位名称 | nvarchar(255) | 255 |  |  |
| 12 | FLOT | 批号 | int | - |  |  |
| 13 | FLOTNAME | 批号名称 | nvarchar(255) | 255 |  |  |
| 14 | FUNITNAME | 单位名称 | nvarchar(80) | 80 |  |  |
| 15 | FINSPECTQTY | 检验数量 | decimal(23,10) | 23 |  |  |
| 16 | FINSPECTRESULT | 检验结果 | char(1) | 1 |  |  |
| 17 | FINSPECTRESULTNAME | 检验结果名称 | nvarchar(255) | 255 |  |  |
| 18 | FQUALIFIEDQTY | 合格数 | decimal(23,10) | 23 |  |  |
| 19 | FUNQUALIFIEDQTY | 不合格数 | decimal(23,10) | 23 |  |  |
| 20 | FSAMPLEDAMAGEQTY | 样本破坏数 | decimal(23,10) | 23 |  |  |
| 21 | FQUALIFIEDPERCENT | 合格率 | decimal(23,10) | 23 |  |  |
| 22 | FUSESTGRECEIVE | 接收 | decimal(23,10) | 23 |  |  |
| 23 | FUSESTGCONCESSRECEIVE | 让步接收 | decimal(23,10) | 23 |  |  |
| 24 | FUSESTGREJECT | 判退 | decimal(23,10) | 23 |  |  |
| 25 | FUSESTGUNHEALTHY | 不良 | decimal(23,10) | 23 |  |  |
| 26 | FUSESTGDAMAGE | 报废 | decimal(23,10) | 23 |  |  |
| 27 | FUSESTGREPAIR | 返修 | decimal(23,10) | 23 |  |  |
| 28 | FUSESTGPICKORFULL | 挑选(全检) | decimal(23,10) | 23 |  |  |
| 29 | FUSESTGRECEPERCENT | 接收率 | decimal(23,10) | 23 |  |  |
| 30 | FACCEPTQTY | 使用决策-接收 | decimal(23,10) | 23 |  |  |
| 31 | FPROCSCRAPQTY | 使用决策-工废 | decimal(23,10) | 23 |  |  |
| 32 | FMTRLSCRAPQTY | 使用决策-料废 | decimal(23,10) | 23 |  |  |
| 33 | FREPAIRQTY | 使用决策-返修 | decimal(23,10) | 23 |  |  |
| 34 | FSCRAPQTY | 使用决策-报废 | decimal(23,10) | 23 |  |  |
| 35 | FDEFECTQTY | 使用决策-不良 | decimal(23,10) | 23 |  |  |
| 36 | FPICKORFULLQTY | 使用决策-挑选(全检) | decimal(23,10) | 23 |  |  |
| 37 | FACCEPTPERSENT | 使用决策-接收率 | decimal(23,10) | 23 |  |  |
| 38 | FINSPECTBILLNUMBER | 检验单编号 | nvarchar(80) | 80 |  |  |
| 39 | FBILLDATE | 单据日期 | datetime | - |  |  |
| 40 | FINSPECTBILLID | 检验单内码 | int | - |  |  |
| 41 | FINSPECTBILLROWSEQ | 检验单行号 | int | - |  |  |
| 42 | FINSPECTSTATUS | 质检状态 | char(1) | 1 |  |  |
| 43 | FINSPECTSTATUSNAME | 质检状态名称 | nvarchar(100) | 100 |  |  |
| 44 | FINSPCOMPLETEDATE | 质检完成日期 | datetime | - |  |  |
| 45 | FINSPECTDEPTNUMBER | 检验部门 | nvarchar(255) | 255 |  |  |
| 46 | FINSPECTDEPTNAME | 检验部门名称 | nvarchar(255) | 255 |  |  |
| 47 | FINSPECTORNUMBER | 质检员 | nvarchar(255) | 255 |  |  |
| 48 | FINSPECTORNAME | 质检员名称 | nvarchar(255) | 255 |  |  |
| 49 | FINORGNAME | 来源组织 | nvarchar(80) | 80 |  |  |
| 50 | FINSPECTORGNAME | 质检组织 | nvarchar(80) | 80 |  |  |
| 51 | FINSPECTGROUPNAME | 质检组 | nvarchar(80) | 80 |  |  |
| 52 | FBUSINESSTYPE | 业务状态 | char(1) | 1 |  |  |
| 53 | FBUSINESSTYPENAME | 业务状态名称 | nvarchar(100) | 100 |  |  |
| 54 | FOPERNUMBER | 工序号 | int | - |  |  |
| 55 | FOPERDESCRIPTION | 工序说明 | nvarchar(80) | 80 |  |  |
| 56 | FUNITDIGIT | 单位精度 | int | - |  |  |

### 43. `TM_QM_WAITINSPECTMTRLRPT` — TM_QM_WAITINSPECTMTRLRPT(物料待检明细表)

- 字段 **35** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FINORGID | 来源组织内码 | int | - |  |  |
| 2 | FINORGNAME | 来源组织名称 | nvarchar(255) | 255 |  |  |
| 3 | FSRCENTRYID | 源单分录内码 | int | - |  |  |
| 4 | FINSPECTORGID | 质检组织内码 | int | - |  |  |
| 5 | FINSPECTORGNAME | 质检组织名称 | nvarchar(255) | 255 |  |  |
| 6 | FFORMID | 单据标识 | nvarchar(255) | 255 |  |  |
| 7 | FBILLDATE | 单据日期 | datetime | - |  |  |
| 8 | FSRCBILLID | 源单单据内码 | int | - |  |  |
| 9 | FSRCBILLNO | 源单编号 | nvarchar(80) | 80 |  |  |
| 10 | FSRCENTRYSEQ | 源单行号 | int | - |  |  |
| 11 | FBUSINESSTYPE | 检验类型 | char(1) | 1 |  |  |
| 12 | FBUSINESSTYPENAME | 检验类型名称 | nvarchar(100) | 100 |  |  |
| 13 | FSUPPLIERNUMBER | 供应商编码 | nvarchar(255) | 255 |  |  |
| 14 | FSUPPLIERNAME | 供应商名称 | nvarchar(255) | 255 |  |  |
| 15 | FWORKSHOPNUMBER | 生产车间编码 | nvarchar(255) | 255 |  |  |
| 16 | FWORKSHOPNAME | 生产车间名称 | nvarchar(255) | 255 |  |  |
| 17 | FSTOCKNUMBER | 仓库编码 | nvarchar(30) | 30 |  |  |
| 18 | FSTOCKNAME | 仓库名称 | nvarchar(80) | 80 |  |  |
| 19 | FSTOCKLOCID | 仓位内码 | int | - |  |  |
| 20 | FSTOCKLOCNAME | 仓位名称 | nvarchar(255) | 255 |  |  |
| 21 | FMATERIALID | 物料内码 | int | - |  |  |
| 22 | FMATERIALNUMBER | 物料编码 | nvarchar(80) | 80 |  |  |
| 23 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 24 | FSPECIFICATION | 规格型号 | nvarchar(510) | 510 |  |  |
| 25 | FUNITID | 单位内码 | int | - |  |  |
| 26 | FUNITNAME | 单位名称 | nvarchar(80) | 80 |  |  |
| 27 | FUNITDIGIT | 单位精度 | int | - |  |  |
| 28 | FNEEDINSPECTQTY | 需检数量 | decimal(23,10) | 23 |  |  |
| 29 | FINSPECTEDQTY | 已检数量 | decimal(23,10) | 23 |  |  |
| 30 | FWAITINSPECTQTY | 待检数量 | decimal(23,10) | 23 |  |  |
| 31 | FINSPECTINGQTY | 检验中数量 | decimal(23,10) | 23 |  |  |
| 32 | FINSPECTFINISHRATE | 检验完成率 | decimal(23,10) | 23 |  |  |
| 33 | FOPERSEQ | 工序号 | nvarchar(255) | 255 |  |  |
| 34 | FOPERNUMBER | 工序编码 | nvarchar(255) | 255 |  |  |
| 35 | FOPERDESCRIPTION | 工序说明 | nvarchar(255) | 255 |  |  |

### 44. `TM_QT_MTRLLOTSERIAL` — TM_QT_MTRLLOTSERIAL(物料批号序列号表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料 | int | - | ✓ |  |
| 2 | FLOT | 批号 | int | - | ✓ |  |
| 3 | FSERIALID | 序列号 | int | - | ✓ |  |

### 45. `TM_REM_BUFFERENTRY` — TM_REM_BUFFERENTRY(缓冲区表体临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPRODUCTLINEID | 生产线 | int | - |  |  |
| 2 | FBUFFERID | 缓冲区 | int | - |  |  |
| 3 | FPARENTID | 父项主键 | varchar(80) | 80 |  |  |

### 46. `TM_REM_BUFFERHEAD` — TM_REM_BUFFERHEAD(缓冲区表头临时表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | varchar(80) | 80 |  | PK |
| 2 | FPRODUCTLINEID | 生产线 | int | - |  |  |
| 3 | FSTOCKID | 缓冲区仓库 | int | - |  |  |
| 4 | FSTOCKLOCID | 缓冲区仓位 | int | - |  |  |
| 5 | FBUFFERID | 缓冲区内码 | int | - |  |  |

### 47. `TM_REM_CYCLEFULLPATH` — TM_REM_CYCLEFULLPATH(生产线低位码循环路径临时表)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPRODUCTLINEID | 生产线 | int | - |  |  |
| 2 | FTOPPARENTPLID | 顶级父生产线 | int | - |  |  |
| 3 | FPARENTPRODUCTLINEID | 父生产线 | int | - |  |  |
| 4 | FLEVEL | 层级 | int | - |  |  |
| 5 | FBUFFERPATH | 缓冲区路径 | varchar(2000) | 2000 |  |  |
| 6 | FPLPATH | 生产线路径 | varchar(2000) | 2000 |  |  |

### 48. `TM_REM_PLLOWCODERESULT` — TM_REM_PLLOWCODERESULT(生产线低位码临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPRODUCTLINEID | 生产线 | int | - |  |  |
| 2 | FLEVEL | 层级 | int | - |  |  |

### 49. `TM_REM_PRDLINELOCATTRANRPT` — TM_REM_PRDLINELOCATTRANRPT(生产线工位在制库存表)

- 字段 **30** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPROCESSORGID | FPROCESSORGID | INT | - |  |  |
| 2 | FPROCESSORGNAME | FPROCESSORGNAME | NVARCHAR(100) | 100 |  |  |
| 3 | FPROCESSORGNUMBER | FPROCESSORGNUMBER | NVARCHAR(80) | 80 |  |  |
| 4 | FPRDLINEID | FPRDLINEID | INT | - |  |  |
| 5 | FPRDLINENAME | FPRDLINENAME | NVARCHAR(100) | 100 |  |  |
| 6 | FPRDLINENUMBER | FPRDLINENUMBER | NVARCHAR(80) | 80 |  |  |
| 7 | FSTOCKID | FSTOCKID | INT | - |  |  |
| 8 | FSTOCKNAME | FSTOCKNAME | NVARCHAR(100) | 100 |  |  |
| 9 | FSTOCKNUMBER | FSTOCKNUMBER | NVARCHAR(80) | 80 |  |  |
| 10 | FPRDLOCATIONID | FPRDLOCATIONID | INT | - |  |  |
| 11 | FPRDLOCATIONNAME | FPRDLOCATIONNAME | NVARCHAR(100) | 100 |  |  |
| 12 | FPRDLOCATIONNUMBER | FPRDLOCATIONNUMBER | NVARCHAR(80) | 80 |  |  |
| 13 | FSTOCKLOCID | FSTOCKLOCID | INT | - |  |  |
| 14 | FSTOCKLOCNAME | FSTOCKLOCNAME | NVARCHAR(100) | 100 |  |  |
| 15 | FMATERIALID | FMATERIALID | INT | - |  |  |
| 16 | FMATERIALNAME | FMATERIALNAME | NVARCHAR(100) | 100 |  |  |
| 17 | FMATERIALNUMBER | FMATERIALNUMBER | NVARCHAR(80) | 80 |  |  |
| 18 | FMATERIALMODEL | FMATERIALMODEL | NVARCHAR(100) | 100 |  |  |
| 19 | FUNITID | FUNITID | INT | - |  |  |
| 20 | FUNITNAME | FUNITNAME | NVARCHAR(100) | 100 |  |  |
| 21 | FUNITNUMBER | FUNITNUMBER | NVARCHAR(80) | 80 |  |  |
| 22 | FQTY | FQTY | DECIMAL(23,10) | 23 |  |  |
| 23 | FREFCOST | FREFCOST | DECIMAL(23,10) | 23 |  |  |
| 24 | FREFCOSTAMOUNT | FREFCOSTAMOUNT | DECIMAL(23,10) | 23 |  |  |
| 25 | FCURRENCYID | FCURRENCYID | INT | - |  |  |
| 26 | FCURRENCYNAME | FCURRENCYNAME | NVARCHAR(100) | 100 |  |  |
| 27 | FCURRENCYNUMBER | FCURRENCYNUMBER | NVARCHAR(80) | 80 |  |  |
| 28 | FPRECISION | FPRECISION | INT | - |  |  |
| 29 | FPRICEDIGITS | FPRICEDIGITS | INT | - |  |  |
| 30 | FAMOUNTDIGITS | FAMOUNTDIGITS | INT | - |  |  |

### 50. `TM_REM_PRDLINELOCDAILYRPT` — TM_REM_PRDLINELOCDAILYRPT(生产线工位日产量表)

- 字段 **74** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDEPTID | FDEPTID | INT | - |  |  |
| 2 | FDEPTNUMBER | FDEPTNUMBER | NVARCHAR(80) | 80 |  |  |
| 3 | FDEPTNAME | FDEPTNAME | NVARCHAR(100) | 100 |  |  |
| 4 | FPRDLINEID | FPRDLINEID | INT | - |  |  |
| 5 | FPRDLINENUMBER | FPRDLINENUMBER | NVARCHAR(80) | 80 |  |  |
| 6 | FPRDLINENAME | FPRDLINENAME | NVARCHAR(100) | 100 |  |  |
| 7 | FLOCID | FLOCID | INT | - |  |  |
| 8 | FLOCNUMBER | FLOCNUMBER | NVARCHAR(80) | 80 |  |  |
| 9 | FLOCNAME | FLOCNAME | NVARCHAR(100) | 100 |  |  |
| 10 | FMATERIALNUMBER | FMATERIALNUMBER | NVARCHAR(80) | 80 |  |  |
| 11 | FMATERIALNAME | FMATERIALNAME | NVARCHAR(100) | 100 |  |  |
| 12 | FMATERIALSPECIFICATION | FMATERIALSPECIFICATION | NVARCHAR(100) | 100 |  |  |
| 13 | FPRECISION | FPRECISION | INT | - |  |  |
| 14 | FTOTALQTY | FTOTALQTY | DECIMAL(23,10) | 23 |  |  |
| 15 | FDATE1 | FDATE1 | DECIMAL(23,10) | 23 |  |  |
| 16 | FDATE2 | FDATE2 | DECIMAL(23,10) | 23 |  |  |
| 17 | FDATE3 | FDATE3 | DECIMAL(23,10) | 23 |  |  |
| 18 | FDATE4 | FDATE4 | DECIMAL(23,10) | 23 |  |  |
| 19 | FDATE5 | FDATE5 | DECIMAL(23,10) | 23 |  |  |
| 20 | FDATE6 | FDATE6 | DECIMAL(23,10) | 23 |  |  |
| 21 | FDATE7 | FDATE7 | DECIMAL(23,10) | 23 |  |  |
| 22 | FDATE8 | FDATE8 | DECIMAL(23,10) | 23 |  |  |
| 23 | FDATE9 | FDATE9 | DECIMAL(23,10) | 23 |  |  |
| 24 | FDATE10 | FDATE10 | DECIMAL(23,10) | 23 |  |  |
| 25 | FDATE11 | FDATE11 | DECIMAL(23,10) | 23 |  |  |
| 26 | FDATE12 | FDATE12 | DECIMAL(23,10) | 23 |  |  |
| 27 | FDATE13 | FDATE13 | DECIMAL(23,10) | 23 |  |  |
| 28 | FDATE14 | FDATE14 | DECIMAL(23,10) | 23 |  |  |
| 29 | FDATE15 | FDATE15 | DECIMAL(23,10) | 23 |  |  |
| 30 | FDATE16 | FDATE16 | DECIMAL(23,10) | 23 |  |  |
| 31 | FDATE17 | FDATE17 | DECIMAL(23,10) | 23 |  |  |
| 32 | FDATE18 | FDATE18 | DECIMAL(23,10) | 23 |  |  |
| 33 | FDATE19 | FDATE19 | DECIMAL(23,10) | 23 |  |  |
| 34 | FDATE20 | FDATE20 | DECIMAL(23,10) | 23 |  |  |
| 35 | FDATE21 | FDATE21 | DECIMAL(23,10) | 23 |  |  |
| 36 | FDATE22 | FDATE22 | DECIMAL(23,10) | 23 |  |  |
| 37 | FDATE23 | FDATE23 | DECIMAL(23,10) | 23 |  |  |
| 38 | FDATE24 | FDATE24 | DECIMAL(23,10) | 23 |  |  |
| 39 | FDATE25 | FDATE25 | DECIMAL(23,10) | 23 |  |  |
| 40 | FDATE26 | FDATE26 | DECIMAL(23,10) | 23 |  |  |
| 41 | FDATE27 | FDATE27 | DECIMAL(23,10) | 23 |  |  |
| 42 | FDATE28 | FDATE28 | DECIMAL(23,10) | 23 |  |  |
| 43 | FDATE29 | FDATE29 | DECIMAL(23,10) | 23 |  |  |
| 44 | FDATE30 | FDATE30 | DECIMAL(23,10) | 23 |  |  |
| 45 | FDATE31 | FDATE31 | DECIMAL(23,10) | 23 |  |  |
| 46 | FDATE32 | FDATE32 | DECIMAL(23,10) | 23 |  |  |
| 47 | FDATE33 | FDATE33 | DECIMAL(23,10) | 23 |  |  |
| 48 | FDATE34 | FDATE34 | DECIMAL(23,10) | 23 |  |  |
| 49 | FDATE35 | FDATE35 | DECIMAL(23,10) | 23 |  |  |
| 50 | FDATE36 | FDATE36 | DECIMAL(23,10) | 23 |  |  |
| 51 | FDATE37 | FDATE37 | DECIMAL(23,10) | 23 |  |  |
| 52 | FDATE38 | FDATE38 | DECIMAL(23,10) | 23 |  |  |
| 53 | FDATE39 | FDATE39 | DECIMAL(23,10) | 23 |  |  |
| 54 | FDATE40 | FDATE40 | DECIMAL(23,10) | 23 |  |  |
| 55 | FDATE41 | FDATE41 | DECIMAL(23,10) | 23 |  |  |
| 56 | FDATE42 | FDATE42 | DECIMAL(23,10) | 23 |  |  |
| 57 | FDATE43 | FDATE43 | DECIMAL(23,10) | 23 |  |  |
| 58 | FDATE44 | FDATE44 | DECIMAL(23,10) | 23 |  |  |
| 59 | FDATE45 | FDATE45 | DECIMAL(23,10) | 23 |  |  |
| 60 | FDATE46 | FDATE46 | DECIMAL(23,10) | 23 |  |  |
| 61 | FDATE47 | FDATE47 | DECIMAL(23,10) | 23 |  |  |
| 62 | FDATE48 | FDATE48 | DECIMAL(23,10) | 23 |  |  |
| 63 | FDATE49 | FDATE49 | DECIMAL(23,10) | 23 |  |  |
| 64 | FDATE50 | FDATE50 | DECIMAL(23,10) | 23 |  |  |
| 65 | FDATE51 | FDATE51 | DECIMAL(23,10) | 23 |  |  |
| 66 | FDATE52 | FDATE52 | DECIMAL(23,10) | 23 |  |  |
| 67 | FDATE53 | FDATE53 | DECIMAL(23,10) | 23 |  |  |
| 68 | FDATE54 | FDATE54 | DECIMAL(23,10) | 23 |  |  |
| 69 | FDATE55 | FDATE55 | DECIMAL(23,10) | 23 |  |  |
| 70 | FDATE56 | FDATE56 | DECIMAL(23,10) | 23 |  |  |
| 71 | FDATE57 | FDATE57 | DECIMAL(23,10) | 23 |  |  |
| 72 | FDATE58 | FDATE58 | DECIMAL(23,10) | 23 |  |  |
| 73 | FDATE59 | FDATE59 | DECIMAL(23,10) | 23 |  |  |
| 74 | FDATE60 | FDATE60 | DECIMAL(23,10) | 23 |  |  |

### 51. `TM_REM_PRDLINEPRODUCTPLANRPT` — TM_REM_PRDLINEPRODUCTPLANRPT(生产线投产计划统计表)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPRDLINENUMBER | FPRDLINENUMBER | NVARCHAR(80) | 80 |  |  |
| 2 | FPRDLINENAME | FPRDLINENAME | NVARCHAR(100) | 100 |  |  |
| 3 | FMATERIALNUMBER | FMATERIALNUMBER | NVARCHAR(80) | 80 |  |  |
| 4 | FMATERIALNAME | FMATERIALNAME | NVARCHAR(100) | 100 |  |  |
| 5 | FMATERIALSPECIFICATION | FMATERIALSPECIFICATION | NVARCHAR(100) | 100 |  |  |
| 6 | FSHIFTSLICENUMBER | FSHIFTSLICENUMBER | NVARCHAR(80) | 80 |  |  |
| 7 | FSHIFTSLICENAME | FSHIFTSLICENAME | NVARCHAR(100) | 100 |  |  |
| 8 | FPRECISION | FPRECISION | INT | - |  |  |
| 9 | FPRECISIONRATE | FPRECISIONRATE | INT | - |  |  |
| 10 | FPLANQUANTITYCURMONORSEA | FPLANQUANTITYCURMONORSEA | DECIMAL(23,10) | 23 |  |  |
| 11 | FPASSEDQUANTITYCURMONORSEA | FPASSEDQUANTITYCURMONORSEA | DECIMAL(23,10) | 23 |  |  |
| 12 | FSCRAPQUANTITYCURMONORSEA | FSCRAPQUANTITYCURMONORSEA | DECIMAL(23,10) | 23 |  |  |
| 13 | FPASSEDRATECURMONORSEA | FPASSEDRATECURMONORSEA | DECIMAL(23,10) | 23 |  |  |
| 14 | FPLANQUANTITYPREMONORSEA | FPLANQUANTITYPREMONORSEA | DECIMAL(23,10) | 23 |  |  |
| 15 | FPASSEDQUANTITYPREMONTH | FPASSEDQUANTITYPREMONTH | DECIMAL(23,10) | 23 |  |  |
| 16 | FSCRAPQUANTITYPREMONORSEA | FSCRAPQUANTITYPREMONORSEA | DECIMAL(23,10) | 23 |  |  |
| 17 | FPASSEDRATEPREMONORSEA | FPASSEDRATEPREMONORSEA | DECIMAL(23,10) | 23 |  |  |
| 18 | FPLANQUANTITYCURYEAR | FPLANQUANTITYCURYEAR | DECIMAL(23,10) | 23 |  |  |
| 19 | FPASSEDQUANTITYCURYEAR | FPASSEDQUANTITYCURYEAR | DECIMAL(23,10) | 23 |  |  |
| 20 | FSCRAPQUANTITYCURYEAR | FSCRAPQUANTITYCURYEAR | DECIMAL(23,10) | 23 |  |  |
| 21 | FPASSEDRATECURYEAR | FPASSEDRATECURYEAR | DECIMAL(23,10) | 23 |  |  |

### 52. `TM_REM_PRDLINESCPRPT` — TM_REM_PRDLINESCPRPT(生产线日计划完工产量表)

- 字段 **33** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDPID | FDPID | INT | - |  |  |
| 2 | FDPNUMBER | FDPNUMBER | NVARCHAR(80) | 80 |  |  |
| 3 | FDPNAME | FDPNAME | NVARCHAR(100) | 100 |  |  |
| 4 | FWCID | FWCID | INT | - |  |  |
| 5 | FWCNUMBER | FWCNUMBER | NVARCHAR(80) | 80 |  |  |
| 6 | FWCNAME | FWCNAME | NVARCHAR(100) | 100 |  |  |
| 7 | FSSID | FSSID | INT | - |  |  |
| 8 | FSSNUMBER | FSSNUMBER | NVARCHAR(80) | 80 |  |  |
| 9 | FSSNAME | FSSNAME | NVARCHAR(100) | 100 |  |  |
| 10 | FBELONGDATE | FBELONGDATE | DATETIME | - |  |  |
| 11 | FDESTQTY0 | FDESTQTY0 | DECIMAL(23,10) | 23 |  |  |
| 12 | FACTQTY0 | FACTQTY0 | DECIMAL(23,10) | 23 |  |  |
| 13 | FPASSRATE0 | FPASSRATE0 | DECIMAL(23,10) | 23 |  |  |
| 14 | FDESTQTY1 | FDESTQTY1 | DECIMAL(23,10) | 23 |  |  |
| 15 | FACTQTY1 | FACTQTY1 | DECIMAL(23,10) | 23 |  |  |
| 16 | FPASSRATE1 | FPASSRATE1 | DECIMAL(23,10) | 23 |  |  |
| 17 | FDESTQTY2 | FDESTQTY2 | DECIMAL(23,10) | 23 |  |  |
| 18 | FACTQTY2 | FACTQTY2 | DECIMAL(23,10) | 23 |  |  |
| 19 | FPASSRATE2 | FPASSRATE2 | DECIMAL(23,10) | 23 |  |  |
| 20 | FDESTQTY3 | FDESTQTY3 | DECIMAL(23,10) | 23 |  |  |
| 21 | FACTQTY3 | FACTQTY3 | DECIMAL(23,10) | 23 |  |  |
| 22 | FPASSRATE3 | FPASSRATE3 | DECIMAL(23,10) | 23 |  |  |
| 23 | FDESTQTY4 | FDESTQTY4 | DECIMAL(23,10) | 23 |  |  |
| 24 | FACTQTY4 | FACTQTY4 | DECIMAL(23,10) | 23 |  |  |
| 25 | FPASSRATE4 | FPASSRATE4 | DECIMAL(23,10) | 23 |  |  |
| 26 | FDESTQTY5 | FDESTQTY5 | DECIMAL(23,10) | 23 |  |  |
| 27 | FACTQTY5 | FACTQTY5 | DECIMAL(23,10) | 23 |  |  |
| 28 | FPASSRATE5 | FPASSRATE5 | DECIMAL(23,10) | 23 |  |  |
| 29 | FDESTQTY6 | FDESTQTY6 | DECIMAL(23,10) | 23 |  |  |
| 30 | FACTQTY6 | FACTQTY6 | DECIMAL(23,10) | 23 |  |  |
| 31 | FPASSRATE6 | FPASSRATE6 | DECIMAL(23,10) | 23 |  |  |
| 32 | FPRECISION | FPRECISION | INT | - |  |  |
| 33 | FPRECISIONRATE | FPRECISIONRATE | INT | - |  |  |

### 53. `TM_SFC_MOOSCHEDULERPT` — TM_SFC_MOOSCHEDULERPT(生产订单工序进度表)

- 字段 **65** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFORMID | FFORMID | VARCHAR(36) | 36 |  |  |
| 2 | FID | FID | int | - |  | PK |
| 3 | FDEPARTMENTID | FDEPARTMENTID | int | - |  |  |
| 4 | FDEPARTMENTNUMBER | FDEPARTMENTNUMBER | NVARCHAR(80) | 80 |  |  |
| 5 | FDEPARTMENTNAME | FDEPARTMENTNAME | NVARCHAR(100) | 100 |  |  |
| 6 | FBILLNO | FBILLNO | NVARCHAR(80) | 80 |  |  |
| 7 | FPROCESSORGID | FPROCESSORGID | int | - |  |  |
| 8 | FPROCORGNUMBER | FPROCORGNUMBER | NVARCHAR(80) | 80 |  |  |
| 9 | FPROCORGNAME | FPROCORGNAME | NVARCHAR(100) | 100 |  |  |
| 10 | FBILLTYPEID | FBILLTYPEID | VARCHAR(36) | 36 |  |  |
| 11 | FBTNUMBER | FBTNUMBER | NVARCHAR(80) | 80 |  |  |
| 12 | FBTNAME | FBTNAME | NVARCHAR(100) | 100 |  |  |
| 13 | FMONUMBER | FMONUMBER | NVARCHAR(80) | 80 |  |  |
| 14 | FMOENTRYSEQ | FMOENTRYSEQ | int | - |  |  |
| 15 | FPRDORGID | FPRDORGID | int | - |  |  |
| 16 | FPRDORGNUMBER | FPRDORGNUMBER | NVARCHAR(80) | 80 |  |  |
| 17 | FPRDORGNAME | FPRDORGNAME | NVARCHAR(100) | 100 |  |  |
| 18 | FPRODEPARTMENTID | FPRODEPARTMENTID | int | - |  |  |
| 19 | FPRDDEPNUMBER | FPRDDEPNUMBER | NVARCHAR(80) | 80 |  |  |
| 20 | FPRDDEPNAME | FPRDDEPNAME | NVARCHAR(100) | 100 |  |  |
| 21 | FPRODUCTID | FPRODUCTID | int | - |  |  |
| 22 | FMATNUMBER | FMATNUMBER | NVARCHAR(80) | 80 |  |  |
| 23 | FMATNAME | FMATNAME | NVARCHAR(100) | 100 |  |  |
| 24 | FMATERIALMODEL | FMATERIALMODEL | NVARCHAR(1000) | 1000 |  |  |
| 25 | FSEQNUMBER | FSEQNUMBER | NVARCHAR(500) | 500 |  |  |
| 26 | FOPERNUMBER | FOPERNUMBER | int | - |  |  |
| 27 | FPROCESSID | FPROCESSID | int | - |  |  |
| 28 | FPROCESSNUMBER | FPROCESSNUMBER | NVARCHAR(80) | 80 |  |  |
| 29 | FPROCESSNAME | FPROCESSNAME | NVARCHAR(100) | 100 |  |  |
| 30 | FWORKCENTERID | FWORKCENTERID | int | - |  |  |
| 31 | FWKNUMBER | FWKNUMBER | NVARCHAR(80) | 80 |  |  |
| 32 | FWKNAME | FWKNAME | NVARCHAR(100) | 100 |  |  |
| 33 | FOPERDESCRIPTION | FOPERDESCRIPTION | NVARCHAR(255) | 255 |  |  |
| 34 | FKEYOPER | FKEYOPER | VARCHAR(1) | 1 |  |  |
| 35 | FOPERSTATUS | FOPERSTATUS | VARCHAR(1) | 1 |  |  |
| 36 | FOPERPLANSTARTTIME | FOPERPLANSTARTTIME | DATETIME | - |  |  |
| 37 | FOPERPLANFINISHTIME | FOPERPLANFINISHTIME | DATETIME | - |  |  |
| 38 | FREALPROCESSSTARTTIME | FREALPROCESSSTARTTIME | DATETIME | - |  |  |
| 39 | FREALPROCESSFINISHTIME | FREALPROCESSFINISHTIME | DATETIME | - |  |  |
| 40 | FOPERQTY | FOPERQTY | DECIMAL(23,10) | 23 |  |  |
| 41 | FQUALIFIEDQTY | FQUALIFIEDQTY | DECIMAL(23,10) | 23 |  |  |
| 42 | FUNQUALIFIEDQTY | FUNQUALIFIEDQTY | DECIMAL(23,10) | 23 |  |  |
| 43 | FTRANSINQTY | FTRANSINQTY | DECIMAL(23,10) | 23 |  |  |
| 44 | FTRANSOUTQTY | FTRANSOUTQTY | DECIMAL(23,10) | 23 |  |  |
| 45 | FMAKINGQTY | FMAKINGQTY | DECIMAL(23,10) | 23 |  |  |
| 46 | FWAITGIVEQTY | FWAITGIVEQTY | DECIMAL(23,10) | 23 |  |  |
| 47 | FFAILRATE | FFAILRATE | DECIMAL(23,10) | 23 |  |  |
| 48 | FOPERUNITID | FOPERUNITID | INT | - |  |  |
| 49 | FUNITNUMBER | FUNITNUMBER | NVARCHAR(80) | 80 |  |  |
| 50 | FUNITNAME | FUNITNAME | NVARCHAR(100) | 100 |  |  |
| 51 | FACTIVITYQTY | FACTIVITYQTY | DECIMAL(23,10) | 23 |  |  |
| 52 | FACTIVITYREPORTQTY | FACTIVITYREPORTQTY | DECIMAL(23,10) | 23 |  |  |
| 53 | FTIMEUNITID | FTIMEUNITID | INT | - |  |  |
| 54 | FTIMEUNITNAME | FTIMEUNITNAME | NVARCHAR(100) | 100 |  |  |
| 55 | FTIMEPRECISION | FTIMEPRECISION | NVARCHAR(100) | 100 |  |  |
| 56 | FPRECISION | FPRECISION | INT | - |  |  |
| 57 | FPRECISIONRATE | FPRECISIONRATE | INT | - |  |  |
| 58 | FTARDINESSDAYS | FTARDINESSDAYS | INT | - |  |  |
| 59 | FMTONO | FMTONO | NVARCHAR(80) | 80 |  |  |
| 60 | FSALEORDNO | FSALEORDNO | NVARCHAR(80) | 80 |  |  |
| 61 | FSCHEDULESTATUS | FSCHEDULESTATUS | VARCHAR(1) | 1 |  |  |
| 62 | FISSUSPEND | FISSUSPEND | VARCHAR(1) | 1 |  |  |
| 63 | FRETRANSOUTQTY | FRETRANSOUTQTY | DECIMAL(23,10) | 23 |  |  |
| 64 | FCONVEYDATE | FCONVEYDATE | DATETIME | - |  |  |
| 65 | FSTARTDATE | FSTARTDATE | DATETIME | - |  |  |

### 54. `TM_SFC_MOTIMECONTRASTRPT` — TM_SFC_MOTIMECONTRASTRPT(生产订单工时对比分析报表)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPRDORGID | FPRDORGID | INT | - |  |  |
| 2 | FPRDORGNAME | FPRDORGNAME | NVARCHAR(100) | 100 |  |  |
| 3 | FRELEASEDATE | FRELEASEDATE | DATETIME | - |  |  |
| 4 | FMOBILLNO | FMOBILLNO | NVARCHAR(100) | 100 |  |  |
| 5 | FMOBILLSEQ | FMOBILLSEQ | NVARCHAR(30) | 30 |  |  |
| 6 | FPRDLINEID | FPRDLINEID | INT | - |  |  |
| 7 | FPRDLINENAME | FPRDLINENAME | NVARCHAR(100) | 100 |  |  |
| 8 | FMATERIALID | FMATERIALID | INT | - |  |  |
| 9 | FMATERIALNUMBER | FMATERIALNUMBER | NVARCHAR(100) | 100 |  |  |
| 10 | FMATERIALNAME | FMATERIALNAME | NVARCHAR(100) | 100 |  |  |
| 11 | FSPECIFICATION | FSPECIFICATION | NVARCHAR(100) | 100 |  |  |
| 12 | FBASEUNIT | FBASEUNIT | INT | - |  |  |
| 13 | FBASEUNITNAME | FBASEUNITNAME | NVARCHAR(100) | 100 |  |  |
| 14 | FBASEQTY | FBASEQTY | DECIMAL(23,10) | 23 |  |  |
| 15 | FPROCESSID | FPROCESSID | INT | - |  |  |
| 16 | FPROCESSNAME | FPROCESSNAME | NVARCHAR(100) | 100 |  |  |
| 17 | FREALFINISHQTY | FREALFINISHQTY | DECIMAL(23,10) | 23 |  |  |
| 18 | FORDERQUOTA | FORDERQUOTA | DECIMAL(23,10) | 23 |  |  |
| 19 | FORDERREAL | FORDERREAL | DECIMAL(23,10) | 23 |  |  |
| 20 | FTIMEUNIT | FTIMEUNIT | INT | - |  |  |
| 21 | FTIMEUNITNAME | FTIMEUNITNAME | NVARCHAR(100) | 100 |  |  |

### 55. `TM_SFC_OPERATIONOUTTRACKRPT` — TM_SFC_OPERATIONOUTTRACKRPT(委外工序进度表)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSUPPLIER | FSUPPLIER | INT | - |  |  |
| 2 | FSUPPLIERMASTERID | FSUPPLIERMASTERID | INT | - |  |  |
| 3 | FSUPPLIERNUMBER | FSUPPLIERNUMBER | NVARCHAR(80) | 80 |  |  |
| 4 | FSUPPLIERNAME | FSUPPLIERNAME | NVARCHAR(100) | 100 |  |  |
| 5 | FMATERIAL | FMATERIAL | INT | - |  |  |
| 6 | FMATERIALNUMBER | FMATERIALNUMBER | NVARCHAR(80) | 80 |  |  |
| 7 | FMATERIALNAME | FMATERIALNAME | NVARCHAR(100) | 100 |  |  |
| 8 | FMATERIALMODEL | FMATERIALMODEL | NVARCHAR(1000) | 1000 |  |  |
| 9 | FMONUMBER | FMONUMBER | NVARCHAR(80) | 80 |  |  |
| 10 | FMOSEQ | FMOSEQ | INT | - |  |  |
| 11 | FOPERPLANNINGNUMBER | FOPERPLANNINGNUMBER | NVARCHAR(80) | 80 |  |  |
| 12 | FOPERSEQNUMBER | FOPERSEQNUMBER | NVARCHAR(80) | 80 |  |  |
| 13 | FOPERNUMBER | FOPERNUMBER | INT | - |  |  |
| 14 | FPLANSTARTDATE | FPLANSTARTDATE | DATETIME | - |  |  |
| 15 | FPLANFINISHDATE | FPLANFINISHDATE | DATETIME | - |  |  |
| 16 | FPROCESS | FPROCESS | INT | - |  |  |
| 17 | FPROCESSNAME | FPROCESSNAME | NVARCHAR(100) | 100 |  |  |
| 18 | FUNIT | FUNIT | NVARCHAR(80) | 80 |  |  |
| 19 | FOPERQTY | FOPERQTY | DECIMAL(23,10) | 23 |  |  |
| 20 | FINQTY | FINQTY | DECIMAL(23,10) | 23 |  |  |
| 21 | FOUTQTY | FOUTQTY | DECIMAL(23,10) | 23 |  |  |
| 22 | FQUAQTY | FQUAQTY | DECIMAL(23,10) | 23 |  |  |
| 23 | FFAILQTY | FFAILQTY | DECIMAL(23,10) | 23 |  |  |
| 24 | FONWAYQTY | FONWAYQTY | DECIMAL(23,10) | 23 |  |  |
| 25 | FOUTPERIOD | FOUTPERIOD | INT | - |  |  |
| 26 | FOPERSTATUS | FOPERSTATUS | CHAR(1) | 1 |  |  |
| 27 | FPRECISION | FPRECISION | INT | - |  |  |

### 56. `TM_SFC_OPERATIONREPORTRPT` — TM_SFC_OPERATIONREPORTRPT(工序汇报汇总表)

- 字段 **37** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FENTRYID | INT | - |  | PK |
| 2 | FDEPARTMENTID | FDEPARTMENTID | INT | - |  |  |
| 3 | FDEPTNAME | FDEPTNAME | NVARCHAR(100) | 100 |  |  |
| 4 | FDEPARTMENTNUMBER | FDEPARTMENTNUMBER | NVARCHAR(80) | 80 |  |  |
| 5 | FDATE | FDATE | DATETIME | - |  |  |
| 6 | FWORKCENTERID | FWORKCENTERID | INT | - |  |  |
| 7 | FWORKCENTERNAME | FWORKCENTERNAME | NVARCHAR(100) | 100 |  |  |
| 8 | FWORKCENTERNUMBER | FWORKCENTERNUMBER | NVARCHAR(80) | 80 |  |  |
| 9 | FSHIFTGROUPID | FSHIFTGROUPID | INT | - |  |  |
| 10 | FSHIFTGROUPNAME | FSHIFTGROUPNAME | NVARCHAR(100) | 100 |  |  |
| 11 | FSHIFTGROUPNUMBER | FSHIFTGROUPNUMBER | NVARCHAR(80) | 80 |  |  |
| 12 | FEMPLOYEEID | FEMPLOYEEID | NVARCHAR(100) | 100 |  |  |
| 13 | FEMPLOYEENAME | FEMPLOYEENAME | NVARCHAR(100) | 100 |  |  |
| 14 | FEMPLOYEENUMBER | FEMPLOYEENUMBER | NVARCHAR(80) | 80 |  |  |
| 15 | FEQUIPMENTID | FEQUIPMENTID | INT | - |  |  |
| 16 | FEQUIPMENTNAME | FEQUIPMENTNAME | NVARCHAR(100) | 100 |  |  |
| 17 | FEQUIPMENTNUMBER | FEQUIPMENTNUMBER | NVARCHAR(80) | 80 |  |  |
| 18 | FPROCESSID | FPROCESSID | INT | - |  |  |
| 19 | FPROCESSNAME | FPROCESSNAME | NVARCHAR(100) | 100 |  |  |
| 20 | FPROCESSNUMBER | FPROCESSNUMBER | NVARCHAR(80) | 80 |  |  |
| 21 | FPRODUCTNUMBER | FPRODUCTNUMBER | NVARCHAR(80) | 80 |  |  |
| 22 | FMATERIALNAME | FMATERIALNAME | NVARCHAR(100) | 100 |  |  |
| 23 | FMATERIALMODEL | FMATERIALMODEL | NVARCHAR(100) | 100 |  |  |
| 24 | FPRDUNITID | FPRDUNITID | NVARCHAR(100) | 100 |  |  |
| 25 | FPRDFINISHQTY | FPRDFINISHQTY | DECIMAL(23,10) | 23 |  |  |
| 26 | FPRDQUAQTY | FPRDQUAQTY | DECIMAL(23,10) | 23 |  |  |
| 27 | FQUARATE | FQUARATE | DECIMAL(23,10) | 23 |  |  |
| 28 | FPRDFAILQTY | FPRDFAILQTY | DECIMAL(23,10) | 23 |  |  |
| 29 | FFAILRATE | FFAILRATE | DECIMAL(23,10) | 23 |  |  |
| 30 | FPRDREWORKQTY | FPRDREWORKQTY | DECIMAL(23,10) | 23 |  |  |
| 31 | FREWORKRATE | FREWORKRATE | DECIMAL(23,10) | 23 |  |  |
| 32 | FREALSETTIME | FREALSETTIME | DECIMAL(23,10) | 23 |  |  |
| 33 | FREALPROCESSTIME | FREALPROCESSTIME | DECIMAL(23,10) | 23 |  |  |
| 34 | FREALTEARDOWNTIME | FREALTEARDOWNTIME | DECIMAL(23,10) | 23 |  |  |
| 35 | FPRECISION | FPRECISION | INT | - |  |  |
| 36 | FPRECISIONRATE | FPRECISIONRATE | INT | - |  |  |
| 37 | FTIMEUNIT | FTIMEUNIT | char(1) | 1 |  |  |

### 57. `TM_SFC_OPTREJECTSANALYSISRPT` — TM_SFC_OPTREJECTSANALYSISRPT(工序不良品原因分析表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRESPDEPTNUMBER | FRESPDEPTNUMBER | NVARCHAR(80) | 80 |  |  |
| 2 | FRESPDEPT | FRESPDEPT | NVARCHAR(100) | 100 |  |  |
| 3 | FPROCESSNUMBER | FPROCESSNUMBER | NVARCHAR(80) | 80 |  |  |
| 4 | FPROCESS | FPROCESS | NVARCHAR(100) | 100 |  |  |
| 5 | FWORKSHOPNUMBER | FWORKSHOPNUMBER | NVARCHAR(80) | 80 |  |  |
| 6 | FWORKSHOP | FWORKSHOP | NVARCHAR(100) | 100 |  |  |
| 7 | FPRDNUMBER | FPRDNUMBER | NVARCHAR(80) | 80 |  |  |
| 8 | FPRD | FPRD | NVARCHAR(100) | 100 |  |  |
| 9 | FSPECIFICATION | FSPECIFICATION | NVARCHAR(100) | 100 |  |  |
| 10 | FSEQNO | FSEQNO | NVARCHAR(100) | 100 |  |  |
| 11 | FOPERNO | FOPERNO | NVARCHAR(100) | 100 |  |  |
| 12 | FDEFECTREASON | FDEFECTREASON | NVARCHAR(100) | 100 |  |  |
| 13 | FCHECKQTY | FCHECKQTY | NVARCHAR(100) | 100 |  |  |
| 14 | FDEFECTQTY | FDEFECTQTY | NVARCHAR(100) | 100 |  |  |
| 15 | FDEFECTRATE | FDEFECTRATE | DECIMAL(23,10) | 23 |  |  |
| 16 | FPRECISION | FPRECISION | INT | - |  |  |
| 17 | FPRECISIONRATE | FPRECISIONRATE | INT | - |  |  |

### 58. `TM_SFC_OPTRPT` — TM_SFC_OPTRPT(工序汇报临时表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLNO | 单据编号 | nvarchar(80) | 80 |  |  |
| 2 | FENTRYID | 主键 | int | - |  | PK |
| 3 | FOPTRPTHRPRETIME | 人员准备工时 | decimal(23,10) | 23 |  |  |
| 4 | FOPTRPTHRWORKTIME | 人员实作工时 | decimal(23,10) | 23 |  |  |
| 5 | FOPTRPTMACPRETIME | 机器准备工时 | decimal(23,10) | 23 |  |  |
| 6 | FOPTRPTMACWORKTIME | 机器实作工时 | decimal(23,10) | 23 |  |  |
| 7 | FTIMEUNITID | 工时计量单位 | int | - |  |  |

### 59. `TM_SFC_RESUANALYSISRPT` — TM_SFC_RESUANALYSISRPT(资源利用率分析表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORDERBY | FORDERBY | INT | - |  |  |
| 2 | FPRDORGID | FPRDORGID | INT | - |  |  |
| 3 | FPRDORGNUMBER | FPRDORGNUMBER | NVARCHAR(80) | 80 |  |  |
| 4 | FPRDORGNAME | FPRDORGNAME | NVARCHAR(100) | 100 |  |  |
| 5 | FWORKSHOPID | FWORKSHOPID | INT | - |  |  |
| 6 | FDEPTNUMBER | FDEPTNUMBER | NVARCHAR(80) | 80 |  |  |
| 7 | FDEPTNAME | FDEPTNAME | NVARCHAR(100) | 100 |  |  |
| 8 | FWORKCENTERID | FWORKCENTERID | INT | - |  |  |
| 9 | FRESOURCEID | FRESOURCEID | INT | - |  |  |
| 10 | FRESNUMBER | FRESNUMBER | NVARCHAR(80) | 80 |  |  |
| 11 | FRESNAME | FRESNAME | NVARCHAR(100) | 100 |  |  |
| 12 | FRSRCCATEGORY | FRSRCCATEGORY | VARCHAR(2) | 2 |  |  |
| 13 | FSTANDARDWORKTIME | FSTANDARDWORKTIME | DECIMAL(23,10) | 23 |  |  |
| 14 | FACTWORKTIME | FACTWORKTIME | DECIMAL(23,10) | 23 |  |  |
| 15 | FUTILIZATION | FUTILIZATION | DECIMAL(23,10) | 23 |  |  |
| 16 | FPRECISION | FPRECISION | INT | - |  |  |
| 17 | FGUID | FGUID | VARCHAR(36) | 36 |  |  |

### 60. `TM_SFC_RETURNSHIFTRPT` — TM_SFC_RETURNSHIFTRPT(工序委外转移单)

- 字段 **32** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPROVIDERID | FPROVIDERID | INT | - |  |  |
| 2 | FPROVIDERNAME | FPROVIDERNAME | NVARCHAR(100) | 100 |  |  |
| 3 | FPROVIDERNUMBER | FPROVIDERNUMBER | NVARCHAR(80) | 80 |  |  |
| 4 | FPRODUCTID | FPRODUCTID | INT | - |  |  |
| 5 | FPRODUCTNAME | FPRODUCTNAME | NVARCHAR(100) | 100 |  |  |
| 6 | FPRODUCTNUMBER | FPRODUCTNUMBER | NVARCHAR(80) | 80 |  |  |
| 7 | FPRODUCTMODEL | FPRODUCTMODEL | NVARCHAR(1000) | 1000 |  |  |
| 8 | FENTITYAUXPTY | FENTITYAUXPTY | NVARCHAR(100) | 100 |  |  |
| 9 | FDATES | FDATES | DATETIME | - |  |  |
| 10 | FPRODUCTORDERCODES | FPRODUCTORDERCODES | NVARCHAR(100) | 100 |  |  |
| 11 | FLINESEQ | FLINESEQ | INT | - |  |  |
| 12 | FSHIFTBILLNUMBERS | FSHIFTBILLNUMBERS | NVARCHAR(80) | 80 |  |  |
| 13 | FSEQNUMBER | FSEQNUMBER | NVARCHAR(15) | 15 |  |  |
| 14 | FSHIFTOPERNUMBER | FSHIFTOPERNUMBER | NVARCHAR(80) | 80 |  |  |
| 15 | FSHIFTTASKID | FSHIFTTASKID | INT | - |  |  |
| 16 | FSHIFTTASKNUMBER | FSHIFTTASKNUMBER | NVARCHAR(80) | 80 |  |  |
| 17 | FSHIFTTASKNAME | FSHIFTTASKNAME | NVARCHAR(100) | 100 |  |  |
| 18 | FLEAVEQTY | FLEAVEQTY | DECIMAL(23,10) | 23 |  |  |
| 19 | FENTERQTY | FENTERQTY | DECIMAL(23,10) | 23 |  |  |
| 20 | FSALEORDER | FSALEORDER | NVARCHAR(100) | 100 |  |  |
| 21 | FSALEORDERSEQ | FSALEORDERSEQ | INT | - |  |  |
| 22 | FPLANTRACK | FPLANTRACK | NVARCHAR(100) | 100 |  |  |
| 23 | FSALESMANID | FSALESMANID | INT | - |  |  |
| 24 | FSALESMANNAME | FSALESMANNAME | NVARCHAR(100) | 100 |  |  |
| 25 | FSALESMANNUMBER | FSALESMANNUMBER | NVARCHAR(80) | 80 |  |  |
| 26 | FQUALIFIEDQTY | FQUALIFIEDQTY | DECIMAL(23,10) | 23 |  |  |
| 27 | FPROFAILQTY | FPROFAILQTY | DECIMAL(23,10) | 23 |  |  |
| 28 | FMATFAILQTY | FMATFAILQTY | DECIMAL(23,10) | 23 |  |  |
| 29 | FPRECISION | FPRECISION | INT | - |  |  |
| 30 | FPROUNITID | FPROUNITID | INT | - |  |  |
| 31 | FUINTNUMBER | FUINTNUMBER | NVARCHAR(80) | 80 |  |  |
| 32 | FUINTNAME | FUINTNAME | NVARCHAR(100) | 100 |  |  |

### 61. `TM_SFC_RPTDEFANALYRPT` — TM_SFC_RPTDEFANALYRPT(工序汇报缺陷分析表)

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPROCESSORGID | FPROCESSORGID | INT | - |  |  |
| 2 | FPROCESSORGNAME | FPROCESSORGNAME | NVARCHAR(100) | 100 |  |  |
| 3 | FMATERIALID | FMATERIALID | INT | - |  |  |
| 4 | FMATERIALNUMBER | FMATERIALNUMBER | NVARCHAR(100) | 100 |  |  |
| 5 | FMATERIALNAME | FMATERIALNAME | NVARCHAR(100) | 100 |  |  |
| 6 | FSPECIFICATION | FSPECIFICATION | NVARCHAR(100) | 100 |  |  |
| 7 | FSEQNO | FSEQNO | NVARCHAR(100) | 100 |  |  |
| 8 | FOPERNO | FOPERNO | NVARCHAR(100) | 100 |  |  |
| 9 | FPROCESSID | FPROCESSID | INT | - |  |  |
| 10 | FPROCESSNUMBER | FPROCESSNUMBER | NVARCHAR(100) | 100 |  |  |
| 11 | FPROCESSNAME | FPROCESSNAME | NVARCHAR(100) | 100 |  |  |
| 12 | FWORKSHOPID | FWORKSHOPID | INT | - |  |  |
| 13 | FWORKSHOPNUMBER | FWORKSHOPNUMBER | NVARCHAR(100) | 100 |  |  |
| 14 | FWORKSHOPNAME | FWORKSHOPNAME | NVARCHAR(100) | 100 |  |  |
| 15 | FDEFECTTYPE | FDEFECTTYPE | NVARCHAR(100) | 100 |  |  |
| 16 | FFINISHQTY | FFINISHQTY | DECIMAL(23,10) | 23 |  |  |
| 17 | FDEFECTQTY | FDEFECTQTY | DECIMAL(23,10) | 23 |  |  |
| 18 | FDEFECTRATE | FDEFECTRATE | DECIMAL(23,10) | 23 |  |  |
| 19 | FPRECISION | FPRECISION | INT | - |  |  |
| 20 | FPRECISIONRATE | FPRECISIONRATE | INT | - |  |  |

### 62. `TM_SUB_ROEXECUTESDRPT` — TM_SUB_ROEXECUTESDRPT(委外订单执行明细表和委外订单执行汇总表)

- 字段 **41** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORDERBY | FORDERBY | int | - | ✓ |  |
| 2 | FPRDUNITDIGIT | 生产单位数量精度 | int | - | ✓ |  |
| 3 | FFORMID | 委外订单标识 | varchar(36) | 36 | ✓ |  |
| 4 | FROBILLID | 委外订单内码 | int | - | ✓ |  |
| 5 | FROENTRYID | 委外订单分录内码 | int | - |  |  |
| 6 | FREQUESTORGID | 需求组织内码 | int | - | ✓ |  |
| 7 | FREQUESTORGNAME | 需求组织名称 | nvarchar(255) | 255 |  |  |
| 8 | FINSTOCKOWNERTYPEID | 入库货主类型内码 | varchar(36) | 36 |  |  |
| 9 | FINSTOCKOWNERTYPENAME | 入库货主类型名称 | nvarchar(100) | 100 |  |  |
| 10 | FINSTOCKOWNERID | 入库货主内码 | int | - | ✓ |  |
| 11 | FINSTOCKOWNERNAME | 入库货主名称 | nvarchar(80) | 80 |  |  |
| 12 | FMATERIALID | 产品内码 | int | - |  |  |
| 13 | FMATERIALNUMBER | 产品编码 | nvarchar(80) | 80 |  |  |
| 14 | FMATERIALNAME | 产品名称 | nvarchar(255) | 255 |  |  |
| 15 | FMATERIALMODEL | 规格型号 | nvarchar(510) | 510 |  |  |
| 16 | FSUPPLIERID | 供应商内码 | int | - |  |  |
| 17 | FSUPPLIERNAME | 供应商名称 | nvarchar(255) | 255 |  |  |
| 18 | FPRDUNITID | 委外单位内码 | int | - |  |  |
| 19 | FPRDUNITNAME | 委外单位名称 | nvarchar(80) | 80 |  |  |
| 20 | FROBILLTYPEID | 单据类型内码 | varchar(36) | 36 |  |  |
| 21 | FROBILLTYPENAME | 单据类型名称 | nvarchar(80) | 80 |  |  |
| 22 | FROBILLNO | 委外订单编号 | nvarchar(80) | 80 |  |  |
| 23 | FROENTRYSEQ | 委外订单行号 | int | - | ✓ |  |
| 24 | FPRODUCTTYPEID | 产品类型内码 | int | - |  |  |
| 25 | FPRODUCTTYPENAME | 产品类型名称 | nvarchar(100) | 100 |  |  |
| 26 | FAUXPROPID | 辅助属性内码 | int | - | ✓ |  |
| 27 | FAUXPROP | 辅助属性 | nvarchar(1000) | 1000 |  |  |
| 28 | FBOMID | BOM内码 | int | - |  |  |
| 29 | FBOMNUMBER | BOM版本 | NVARCHAR(255) | 255 |  |  |
| 30 | FPLANSTARTDATE | 计划开工日期 | datetime | - |  |  |
| 31 | FPLANFINISHDATE | 计划完工日期 | datetime | - |  |  |
| 32 | FCONVEYDATE | 下达日期 | datetime | - |  |  |
| 33 | FFINISHDATE | 完工日期 | datetime | - |  |  |
| 34 | FPLANQTY | 计划生产数量 | decimal(23,10) | 23 | ✓ |  |
| 35 | FPURQTY | 采购执行数量 | decimal(23,10) | 23 | ✓ |  |
| 36 | FSTOCKINQTY | 入库数量 | decimal(23,10) | 23 | ✓ |  |
| 37 | FPLANFINISHPERCENT | 计划完成百分比 | decimal(19,2) | 19 | ✓ |  |
| 38 | FISGROUP | 汇总数据标志 | char(1) | 1 | ✓ |  |
| 39 | FPICKEDQTY | 已领套数 | decimal(23,10) | 23 | ✓ |  |
| 40 | FPRDURNUM | 单位换算分子 | decimal(19,2) | 19 | ✓ |  |
| 41 | FPRDURNOM | 单位换算分母 | decimal(19,2) | 19 | ✓ |  |

### 63. `TM_SUB_ROPICKEDMTRLSRPT` — TM_SUB_ROPICKEDMTRLSRPT(委外订单领料汇总表)

- 字段 **36** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORDERBY | FORDERBY | INT | - | ✓ |  |
| 2 | FPRDUNITDIGIT | FPRDUNITDIGIT | INT | - | ✓ |  |
| 3 | FMATERIALNUMBER | FMATERIALNUMBER | NVARCHAR(80) | 80 |  |  |
| 4 | FMATERIALNAME | FMATERIALNAME | NVARCHAR(255) | 255 |  |  |
| 5 | FMATERIALMODEL | FMATERIALMODEL | NVARCHAR(510) | 510 |  |  |
| 6 | FREQUESTORGNAME | FREQUESTORGNAME | NVARCHAR(255) | 255 |  |  |
| 7 | FINSTOCKOWNERTYPENAME | FINSTOCKOWNERTYPENAME | NVARCHAR(100) | 100 |  |  |
| 8 | FINSTOCKOWNERNAME | FINSTOCKOWNERNAME | NVARCHAR(80) | 80 |  |  |
| 9 | FSUPPLIERNAME | FSUPPLIERNAME | NVARCHAR(255) | 255 |  |  |
| 10 | FPRDUNITNAME | FPRDUNITNAME | NVARCHAR(80) | 80 |  |  |
| 11 | FWORKGROUPNAME | FWORKGROUPNAME | NVARCHAR(80) | 80 |  |  |
| 12 | FPLANNERNAME | FPLANNERNAME | NVARCHAR(255) | 255 |  |  |
| 13 | FFORMID | FFORMID | VARCHAR(36) | 36 |  |  |
| 14 | FROBILLID | FROBILLID | INT | - |  |  |
| 15 | FROENTRYID | FROENTRYID | INT | - |  |  |
| 16 | FROBILLNO | FROBILLNO | NVARCHAR(80) | 80 |  |  |
| 17 | FROENTRYSEQ | FROENTRYSEQ | INT | - |  |  |
| 18 | FPLANSTARTDATE | FPLANSTARTDATE | DATETIME | - |  |  |
| 19 | FPLANFINISHDATE | FPLANFINISHDATE | DATETIME | - |  |  |
| 20 | FPLANQTY | FPLANQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 21 | FPURQTY | FPURQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 22 | FSTOCKINQTY | FSTOCKINQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 23 | FPLANPICKEDQTY | FPLANPICKEDQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 24 | FPICKEDQTY | FPICKEDQTY | DECIMAL(23,10) | 23 | ✓ |  |
| 25 | FPICKEDRATE | FPICKEDRATE | DECIMAL(19,2) | 19 | ✓ |  |
| 26 | FMATERIALID | FMATERIALID | INT | - | ✓ |  |
| 27 | FSUPPLIERID | FSUPPLIERID | INT | - | ✓ |  |
| 28 | FPRDUNITID | FPRDUNITID | INT | - | ✓ |  |
| 29 | FREQUESTORGID | FREQUESTORGID | INT | - | ✓ |  |
| 30 | FINSTOCKOWNERTYPEID | FINSTOCKOWNERTYPEID | VARCHAR(36) | 36 |  |  |
| 31 | FINSTOCKOWNERID | FINSTOCKOWNERID | INT | - | ✓ |  |
| 32 | FWORKGROUPID | FWORKGROUPID | INT | - | ✓ |  |
| 33 | FPLANNERID | FPLANNERID | INT | - | ✓ |  |
| 34 | FPRDURNUM | FPRDURNUM | DECIMAL(19,6) | 19 | ✓ |  |
| 35 | FPRDURNOM | FPRDURNOM | DECIMAL(19,6) | 19 | ✓ |  |
| 36 | FISGROUP | FISGROUP | CHAR(1) | 1 | ✓ |  |

### 64. `TM_SUB_SIDTID` — TM_SUB_SIDTID(源单与目标单直接对应关系表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSID | 源单分录ID | int | - | ✓ |  |
| 2 | FTID | 目标单分录ID | int | - | ✓ |  |
| 3 | FSTABLENAME | 源单表名 | varchar(30) | 30 | ✓ |  |
| 4 | FTTABLENAME | 目标单表名 | varchar(30) | 30 | ✓ |  |

## 三、本模块外键清单

_本模块无外键记录（TM_ 中间层或仅由应用维护关联）。_
