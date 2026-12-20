# 分类 27：TM_CRM

> 表数 **15** ｜ 字段总数 **189** ｜ 本模块外键 **0** ｜ 索引：`00-总览与索引.md`
> 定位：CRM 临时/中间表层

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `TM_CRM_ACTSTATISTICALCOMPINE` | TM_CRM_ACTSTATISTICALCOMPINE(活动统计报表执行人) | 2 | 0 | 0 | 0 |
| 2 | `TM_CRM_ACTSTATISTICALEXECUTOR` | TM_CRM_ACTSTATISTICALEXECUTOR(活动统计报表执行人源数据) | 2 | 0 | 0 | 0 |
| 3 | `TM_CRM_ACTSTATISTICALSOURCE` | TM_CRM_ACTSTATISTICALSOURCE(活动统计报表源数据) | 15 | 0 | 0 | 0 |
| 4 | `TM_CRM_COMPETITORSOURCE` | TM_CRM_COMPETITORSOURCE(竞争分析报表临时表) | 16 | 0 | 0 | 0 |
| 5 | `TM_CRM_OPPSALEPHASE` | TM_CRM_OPPSALEPHASE(销售漏斗数据) | 4 | 0 | 0 | 0 |
| 6 | `TM_CRM_OPPSALEPHASETOTAL` | TM_CRM_OPPSALEPHASETOTAL(销售漏斗数据汇总) | 6 | 0 | 0 | 0 |
| 7 | `TM_CRM_SALESTATSBASE` | TM_CRM_SALESTATSBASE(销售业绩统计报表基础数据) | 10 | 0 | 0 | 0 |
| 8 | `TM_CRM_SALESTATSDATA` | TM_CRM_SALESTATSDATA(销售业绩统计报表关联数据) | 20 | 0 | 0 | 0 |
| 9 | `TM_CRM_SALESTATSOUTSTOCK` | TM_CRM_SALESTATSOUTSTOCK(销售业绩统计报表出库单) | 8 | 0 | 0 | 0 |
| 10 | `TM_CRM_SERREQFOLLOWSOURCE` | TM_CRM_SERREQFOLLOWSOURCE(服务跟踪源数据临时表) | 42 | 0 | 0 | 0 |
| 11 | `TM_CRM_SIGNININFOSOURCE` | TM_CRM_SIGNININFOSOURCE(移动签到报表源数据) | 7 | 0 | 0 | 0 |
| 12 | `T_CRM_COMPETITOR` | T_CRM_COMPETITOR | 31 | 0 | 0 | 0 |
| 13 | `T_CRM_COMPETITOR_L` | T_CRM_COMPETITOR_L | 5 | 0 | 0 | 0 |
| 14 | `T_CRM_COMPRODUCT` | T_CRM_COMPRODUCT | 16 | 0 | 0 | 0 |
| 15 | `T_CRM_COMPRODUCT_L` | T_CRM_COMPRODUCT_L | 5 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `TM_CRM_ACTSTATISTICALCOMPINE` — TM_CRM_ACTSTATISTICALCOMPINE(活动统计报表执行人)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 活动内码 | bigint | - |  | PK |
| 2 | FNAME | 执行人名称 | nvarchar(2000) | 2000 |  |  |

### 2. `TM_CRM_ACTSTATISTICALEXECUTOR` — TM_CRM_ACTSTATISTICALEXECUTOR(活动统计报表执行人源数据)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 活动内码 | bigint | - |  | PK |
| 2 | FNAME | 执行人名称 | nvarchar(80) | 80 |  |  |

### 3. `TM_CRM_ACTSTATISTICALSOURCE` — TM_CRM_ACTSTATISTICALSOURCE(活动统计报表源数据)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 活动内码 | bigint | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FNAME | 主题 | nvarchar(50) | 50 | ✓ |  |
| 4 | FACTIVITYTYPE | 活动类型 | nvarchar(30) | 30 |  |  |
| 5 | FPLANSTART | 计划开始时间 | datetime | - |  |  |
| 6 | FPLANEND | 计划结束时间 | datetime | - |  |  |
| 7 | FCUSTOMERID | 客户内码 | bigint | - |  |  |
| 8 | FCUSTOMERNAME | 客户名称 | nvarchar(255) | 255 |  |  |
| 9 | FEXECUTOR | 执行人名称 | nvarchar(2000) | 2000 | ✓ |  |
| 10 | FASSIGNER | 分配人名称 | nvarchar(80) | 80 |  |  |
| 11 | FACTSTARTTIME | 实际开始时间 | datetime | - |  |  |
| 12 | FACTENDTIME | 实际结束时间 | datetime | - |  |  |
| 13 | FSTATUSID | 状态内码 | int | - |  |  |
| 14 | FSTATUS | 活动状态 | nvarchar(30) | 30 |  |  |
| 15 | FSUM | 是否合计 | int | - |  |  |

### 4. `TM_CRM_COMPETITORSOURCE` — TM_CRM_COMPETITORSOURCE(竞争分析报表临时表)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FNAME | 名称 | nvarchar(30) | 30 | ✓ |  |
| 3 | FNUMBER | 编号 | nvarchar(50) | 50 | ✓ |  |
| 4 | FCOUNTRY | 国家 | nvarchar(36) | 36 | ✓ |  |
| 5 | FPROVINCIAL | 地区 | nvarchar(36) | 36 | ✓ |  |
| 6 | FMAINPRODUCT | 主要产品 | nvarchar(510) | 510 | ✓ |  |
| 7 | FADVANTAGEMEMO | 优势说明 | nvarchar(510) | 510 | ✓ |  |
| 8 | FdisadvantageMemo | 劣势说明 | nvarchar(510) | 510 | ✓ |  |
| 9 | FBILLNO | 商机编号 | nvarchar(30) | 30 | ✓ |  |
| 10 | FOPPNAME | 商机名称 | nvarchar(510) | 510 |  |  |
| 11 | FDOCUMENTSTATUS | 商机状态 | nvarchar(30) | 30 | ✓ |  |
| 12 | FCUSTOMERNAME | 客户名称 | nvarchar(510) | 510 | ✓ |  |
| 13 | FWINAMOUNT | 输赢数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | fsum | 是否合计 | int | - |  |  |
| 15 | FOppID | 商机内码 | bigint | - |  |  |
| 16 | FCustID | 客户内码 | bigint | - |  |  |

### 5. `TM_CRM_OPPSALEPHASE` — TM_CRM_OPPSALEPHASE(销售漏斗数据)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPHASEID | 销售阶段ID | int | - |  |  |
| 2 | FSUCCESSRATE | 成功率 | decimal(23,10) | 23 |  |  |
| 3 | FFORECASTAMOUNT | 预计收入(本位币) | decimal(23,10) | 23 |  |  |
| 4 | FSCALEAMOUNT | 权重收入 | decimal(23,10) | 23 |  |  |

### 6. `TM_CRM_OPPSALEPHASETOTAL` — TM_CRM_OPPSALEPHASETOTAL(销售漏斗数据汇总)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPHASEID | 销售阶段ID | int | - |  |  |
| 2 | FPHASENAME | 销售阶段名称 | nvarchar(255) | 255 |  |  |
| 3 | FOPPCOUNT | 商机数量 | int | - |  |  |
| 4 | FFORECASTAMOUNT | 预计收入(本位币) | decimal(23,10) | 23 |  |  |
| 5 | FSUCCESSRATE | 成功率 | decimal(23,10) | 23 |  |  |
| 6 | FSCALEAMOUNT | 权重收入 | decimal(23,10) | 23 |  |  |

### 7. `TM_CRM_SALESTATSBASE` — TM_CRM_SALESTATSBASE(销售业绩统计报表基础数据)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDEPTID | 销售部门ID | int | - |  |  |
| 2 | FGROUPID | 销售组ID | int | - |  |  |
| 3 | FSALESMAN | 销售员ID | int | - |  |  |
| 4 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 5 | FMATERIALGROUP | 物料组ID | int | - |  |  |
| 6 | FMATERIALNAME | 物料名称 | nvarchar(510) | 510 |  |  |
| 7 | FMODEL | 规格型号 | nvarchar(1020) | 1020 |  |  |
| 8 | FAUXPROPID | 辅助属性ID | int | - | ✓ |  |
| 9 | FBASEUNITQTY | 平均单价 | decimal(23,10) | 23 |  |  |
| 10 | FAMOUNT | 销售金额 | decimal(23,10) | 23 |  |  |

### 8. `TM_CRM_SALESTATSDATA` — TM_CRM_SALESTATSDATA(销售业绩统计报表关联数据)

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRANKING | 序号 | bigint | - |  |  |
| 2 | FSALDEPTID | 销售部门ID | nvarchar(255) | 255 |  |  |
| 3 | FSALDEPTNAME | 销售部门名称 | nvarchar(255) | 255 |  |  |
| 4 | FSALGROUPID | 销售组ID | nvarchar(30) | 30 |  |  |
| 5 | FSALGROUPNAME | 销售组名称 | nvarchar(80) | 80 |  |  |
| 6 | FSALERID | 销售员ID | nvarchar(30) | 30 |  |  |
| 7 | FSALERNAME | 销售员名称 | nvarchar(255) | 255 |  |  |
| 8 | FMATERIALID | 物料ID | nvarchar(80) | 80 |  |  |
| 9 | FMATERIALNAME | 物料名称 | nvarchar(255) | 255 |  |  |
| 10 | FMODEL | 规格型号 | nvarchar(510) | 510 |  |  |
| 11 | FAUXPROPID | 辅助资料ID | int | - |  |  |
| 12 | FSALUNIT | 单位 | nvarchar(80) | 80 |  |  |
| 13 | FSALQTY | 数量 | decimal(23,10) | 23 |  |  |
| 14 | FPRICE | 单价 | decimal(23,10) | 23 |  |  |
| 15 | FPRECISION | 精度 | int | - |  |  |
| 16 | FMATERIALGROUP | 物料组名称 | nvarchar(200) | 200 |  |  |
| 17 | FAMOUNT | 销售金额 | decimal(23,10) | 23 |  |  |
| 18 | FTOTAL | 合计 | bigint | - |  |  |
| 19 | FSALDEPTIDORDER | 销售部门ID排序 | nvarchar(255) | 255 |  |  |
| 20 | FSALERIDORDER | 销售员ID排序 | nvarchar(30) | 30 |  |  |

### 9. `TM_CRM_SALESTATSOUTSTOCK` — TM_CRM_SALESTATSOUTSTOCK(销售业绩统计报表出库单)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDEPTID | 销售部门ID | int | - |  |  |
| 2 | FGROUPID | 销售组ID | int | - |  |  |
| 3 | FSALESMAN | 销售员ID | int | - |  |  |
| 4 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 5 | FMATERIALGROUP | 物料组ID | int | - |  |  |
| 6 | FAUXPROPID | 辅助属性ID | int | - | ✓ |  |
| 7 | FBASEUNITQTY | 平均单价 | decimal(23,10) | 23 |  |  |
| 8 | FAMOUNT | 销售金额 | decimal(23,10) | 23 |  |  |

### 10. `TM_CRM_SERREQFOLLOWSOURCE` — TM_CRM_SERREQFOLLOWSOURCE(服务跟踪源数据临时表)

- 字段 **42** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLID | 内码 | bigint | - | ✓ |  |
| 2 | FBILLNO | 编码 | nvarchar(60) | 60 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 服务状态 | nvarchar(1) | 1 | ✓ |  |
| 4 | FDOCUMENTSTATUSNAME | 状态名 | nvarchar(400) | 400 |  |  |
| 5 | FPURCHASECUSTID | 购买客户ID | int | - | ✓ |  |
| 6 | FPURCHASECUSTNAME | 购买客户名 | nvarchar(510) | 510 |  |  |
| 7 | FCUSTOMERID | 服务对象ID | int | - |  |  |
| 8 | FCUSTOMERNAME | 服务对象名 | nvarchar(510) | 510 |  |  |
| 9 | FREQUESTFROM | 反馈方式 | varchar(20) | 20 | ✓ |  |
| 10 | FREQUESTFROMNAME | 反馈方式名 | nvarchar(510) | 510 |  |  |
| 11 | FRequestType | 反馈类型 | varchar(20) | 20 | ✓ |  |
| 12 | FRequestTypeNAME | 反馈类型名 | nvarchar(510) | 510 |  |  |
| 13 | FDate | 反馈时间 | datetime | - |  |  |
| 14 | FReqFinishDate | 客户要求完成时间 | datetime | - |  |  |
| 15 | FProductFileID | 产品档案ID | int | - |  |  |
| 16 | FProductFileNO | 产品档案编码 | nvarchar(510) | 510 |  |  |
| 17 | FMATERIALID | 产品ID | int | - | ✓ |  |
| 18 | FMATERIALNAME | 产品名 | nvarchar(510) | 510 |  |  |
| 19 | FMATERIALNO | 产品编码 | nvarchar(510) | 510 |  |  |
| 20 | FDescription | 问题描述 | nvarchar(510) | 510 | ✓ |  |
| 21 | FHandler | 处理负责人 | int | - |  |  |
| 22 | FHandlerNAME | 负责人名 | nvarchar(510) | 510 |  |  |
| 23 | FHandleDeptID | 负责部门 | int | - |  |  |
| 24 | FHandleDeptNAME | 部门名 | nvarchar(510) | 510 |  |  |
| 25 | FREPBILLNO | 维修工单号 | nvarchar(510) | 510 |  |  |
| 26 | FREPSVORGID | 服务组织 | int | - |  |  |
| 27 | FREPSVORGNAME | 组织名 | nvarchar(510) | 510 |  |  |
| 28 | FREPDOCUMENTSTATUS | 维修状态 | varchar(1) | 1 |  |  |
| 29 | FREPDOCUMENTSTATUSNAME | 维修状态名 | nvarchar(400) | 400 |  |  |
| 30 | FREPMustFinishDate | 要求完成时间 | datetime | - |  |  |
| 31 | FREPRECStartDatetime | 维修开始时间 | datetime | - |  |  |
| 32 | FREPRECFEndDatetime | 维修结束时间 | datetime | - |  |  |
| 33 | FREPRECHandlerID | 维修人ID | int | - |  |  |
| 34 | FREPRECHandlerIDName | 维修人名 | nvarchar(510) | 510 |  |  |
| 35 | FREPRECDeptID | 维修部门ID | int | - |  |  |
| 36 | FREPRECDeptNAME | 维修部门名 | nvarchar(510) | 510 |  |  |
| 37 | FREPAIROtherHandlerName | 其他维修人名 | nvarchar(510) | 510 |  |  |
| 38 | FSUM | 统计类型 | int | - |  |  |
| 39 | FSROrgId | 客服组织ID | int | - | ✓ |  |
| 40 | FSROrgIdName | 客服组织名 | nvarchar(510) | 510 |  |  |
| 41 | FSEQ | 排列数 | int | - | ✓ |  |
| 42 | FREPBILLID | 维修工单ID | int | - |  |  |

### 11. `TM_CRM_SIGNININFOSOURCE` — TM_CRM_SIGNININFOSOURCE(移动签到报表源数据)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERNAME | 用户 | nvarchar(100) | 100 | ✓ |  |
| 2 | FADDRESS | 签到地址 | nvarchar(255) | 255 | ✓ |  |
| 3 | FSIGNINTIME | 签到时间 | datetime | - |  |  |
| 4 | FLONGITUDE | 经度 | decimal(23,10) | 23 |  |  |
| 5 | FLATITUDE | 纬度 | decimal(23,10) | 23 |  |  |
| 6 | FCUSTOMER | 客户 | nvarchar(255) | 255 |  |  |
| 7 | FACTIVITY | 活动 | nvarchar(255) | 255 |  |  |

### 12. `T_CRM_COMPETITOR` — T_CRM_COMPETITOR

- 字段 **31** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FMasterId | FMasterId | int | - | ✓ |  |
| 3 | FNUMBER | FNUMBER | nvarchar(255) | 255 | ✓ |  |
| 4 | FCOUNTRY | FCOUNTRY | varchar(36) | 36 | ✓ |  |
| 5 | FPROVINCIAL | FPROVINCIAL | varchar(36) | 36 | ✓ |  |
| 6 | FWEBSITE | FWEBSITE | nvarchar(255) | 255 | ✓ |  |
| 7 | FDOCUMENTSTATUS | FDOCUMENTSTATUS | varchar(1) | 1 | ✓ |  |
| 8 | FFORBIDSTATUS | FFORBIDSTATUS | varchar(1) | 1 | ✓ |  |
| 9 | FCREATEORGID | FCREATEORGID | int | - | ✓ |  |
| 10 | FUSEORGID | FUSEORGID | int | - | ✓ |  |
| 11 | FCREATORID | FCREATORID | int | - | ✓ |  |
| 12 | FMODIFIERID | FMODIFIERID | int | - | ✓ |  |
| 13 | FCREATEDATE | FCREATEDATE | datetime | - |  |  |
| 14 | FMODIFYDATE | FMODIFYDATE | datetime | - |  |  |
| 15 | FSIGNDATE | FSIGNDATE | datetime | - |  |  |
| 16 | FCOMPANYCLASSIFY | FCOMPANYCLASSIFY | varchar(36) | 36 | ✓ |  |
| 17 | FTEXT4 | FTEXT4 | nvarchar(255) | 255 | ✓ |  |
| 18 | FCOMPANYNATURE | FCOMPANYNATURE | varchar(36) | 36 | ✓ |  |
| 19 | FCOMBO | FCOMBO | varchar(20) | 20 | ✓ |  |
| 20 | FCOMPANYSCALE | FCOMPANYSCALE | varchar(36) | 36 | ✓ |  |
| 21 | FTEXT52 | FTEXT52 | nvarchar(255) | 255 | ✓ |  |
| 22 | FTEXT5 | FTEXT5 | nvarchar(255) | 255 | ✓ |  |
| 23 | FTEXT51 | FTEXT51 | nvarchar(255) | 255 | ✓ |  |
| 24 | FSINGER | FSINGER | int | - | ✓ |  |
| 25 | FFORBIDER | FFORBIDER | int | - | ✓ |  |
| 26 | FFORBIDDATE | FFORBIDDATE | datetime | - |  |  |
| 27 | FADVANTAGEMEMO | FADVANTAGEMEMO | nvarchar(255) | 255 | ✓ |  |
| 28 | FMAINPRODUCT | FMAINPRODUCT | nvarchar(255) | 255 | ✓ |  |
| 29 | FMAINCUST | FMAINCUST | nvarchar(255) | 255 | ✓ |  |
| 30 | FADDRESS | FADDRESS | nvarchar(255) | 255 | ✓ |  |
| 31 | FLEVEL | FLEVEL | varchar(20) | 20 | ✓ |  |

### 13. `T_CRM_COMPETITOR_L` — T_CRM_COMPETITOR_L

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | FNAME | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | FDESCRIPTION | nvarchar(255) | 255 | ✓ |  |

### 14. `T_CRM_COMPRODUCT` — T_CRM_COMPRODUCT

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FNUMBER | FNUMBER | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | FDOCUMENTSTATUS | varchar(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | FFORBIDSTATUS | varchar(1) | 1 | ✓ |  |
| 5 | FMODIFIERID | FMODIFIERID | int | - | ✓ |  |
| 6 | FCREATORID | FCREATORID | int | - | ✓ |  |
| 7 | FCREATEDATE | FCREATEDATE | datetime | - |  |  |
| 8 | FMODIFYDATE | FMODIFYDATE | datetime | - |  |  |
| 9 | FCOMPETITOR | FCOMPETITOR | int | - | ✓ |  |
| 10 | FPRONO | FPRONO | nvarchar(50) | 50 | ✓ |  |
| 11 | FPRICELOWWERLIMIT | FPRICELOWWERLIMIT | nvarchar(50) | 50 | ✓ |  |
| 12 | FPRICEUPPERLIMIT | FPRICEUPPERLIMIT | nvarchar(50) | 50 | ✓ |  |
| 13 | FPRODUCTTYPE | FPRODUCTTYPE | nvarchar(50) | 50 | ✓ |  |
| 14 | FORBIDER | FORBIDER | int | - | ✓ |  |
| 15 | FFORBIDERDATE | FFORBIDERDATE | datetime | - |  |  |
| 16 | FMARKETPERCENT | FMARKETPERCENT | decimal(23,10) | 23 | ✓ |  |

### 15. `T_CRM_COMPRODUCT_L` — T_CRM_COMPRODUCT_L

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | FNAME | nvarchar(50) | 50 | ✓ |  |
| 5 | FDESCRIPTION | FDESCRIPTION | nvarchar(255) | 255 | ✓ |  |

## 三、本模块外键清单

_本模块无外键记录（TM_ 中间层或仅由应用维护关联）。_
