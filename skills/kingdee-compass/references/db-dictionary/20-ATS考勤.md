# 分类 20：ATS考勤

> 表数 **66** ｜ 字段总数 **968** ｜ 本模块外键 **34** ｜ 索引：`00-总览与索引.md`
> 定位：考勤管理

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `T_ATS_ATTENDPERSON` | T_ATS_ATTENDPERSON(考勤档案) | 27 | 5 | 5 | 0 |
| 2 | `T_ATS_IMPORT` | T_ATS_IMPORT(手工引入) | 25 | 3 | 3 | 0 |
| 3 | `T_ATS_ATSIMPORT` | T_ATS_ATSIMPORT(薪酬引入考勤数据) | 17 | 2 | 2 | 0 |
| 4 | `T_ATS_AUTOCALC` | T_ATS_AUTOCALC(自动计算) | 24 | 2 | 2 | 0 |
| 5 | `T_ATS_AUTOIMPORT` | T_ATS_AUTOIMPORT[定时导入] | 29 | 2 | 2 | 0 |
| 6 | `T_ATS_CALCRULES` | T_ATS_CALCRULES(计算规则) | 19 | 2 | 2 | 0 |
| 7 | `T_ATS_HOLY` | T_ATS_HOLY(请假单) | 30 | 2 | 2 | 0 |
| 8 | `T_ATS_SHIFTINFO` | T_ATS_SHIFTINFO(班次信息) | 42 | 2 | 2 | 0 |
| 9 | `T_ATS_SHIFTRULE` | T_ATS_SHIFTRULE(轮班规则) | 19 | 2 | 2 | 0 |
| 10 | `T_ATS_TRIP` | T_ATS_TRIP(出差单) | 31 | 2 | 2 | 0 |
| 11 | `T_ATS_ATTENDCARD` | T_ATS_ATTENDCARD(考勤卡信息) | 15 | 2 | 1 | 1 |
| 12 | `T_ATS_ATTENDGROUPPERSON` | T_ATS_ATTENDGROUPPERSON(所属考勤组) | 4 | 2 | 1 | 1 |
| 13 | `T_ATS_AUTOPARAM` | T_ATS_AUTOPARAM(自动计算参数表) | 7 | 2 | 1 | 1 |
| 14 | `T_ATS_CALCRULESPARAM` | T_ATS_CALCRULESPARAM(计算规则参数) | 6 | 2 | 1 | 1 |
| 15 | `T_ATS_ATSITEM` | T_ATS_ATSITEM(考勤项目表) | 28 | 1 | 1 | 0 |
| 16 | `T_ATS_EDITATTEND` | T_ATS_EDITATTEND(补签卡) | 25 | 1 | 1 | 0 |
| 17 | `T_ATS_GROUP` | T_ATS_GROUP(考勤组) | 16 | 1 | 1 | 0 |
| 18 | `T_ATS_HARDWARE` | T_ATS_HARDWARE(考勤硬件表) | 25 | 1 | 1 | 0 |
| 19 | `T_ATS_HOLIDAYTYPE` | T_ATS_HOLIDAYTYPE(假期类型) | 30 | 1 | 1 | 0 |
| 20 | `T_ATS_OVERTIME` | T_ATS_OVERTIME(加班单) | 34 | 1 | 1 | 0 |
| 21 | `T_ATS_ATSIMPORTFIELD` | T_ATS_ATSIMPORTFIELD(薪酬引入考勤数据字段对应表) | 6 | 1 | 0 | 1 |
| 22 | `T_ATS_ATSIMPORT_L` | T_ATS_ATSIMPORT_L(薪酬引入考勤数据多语言表) | 5 | 1 | 0 | 1 |
| 23 | `T_ATS_ATSITEM_L` | T_ATS_ATSITEM_L(考勤项目多语言表) | 5 | 1 | 0 | 1 |
| 24 | `T_ATS_ATTENDCARDWAY` | T_ATS_ATTENDCARDWAY(打卡方式明细) | 9 | 1 | 0 | 1 |
| 25 | `T_ATS_ATTENDCARD_L` | T_ATS_ATTENDCARD_L(考勤卡信息多语言) | 4 | 1 | 0 | 1 |
| 26 | `T_ATS_ATTENDGROUPPERSON_L` | T_ATS_ATTENDGROUPPERSON_L(所属考勤组多语言) | 5 | 1 | 0 | 1 |
| 27 | `T_ATS_ATTENDPERSON_L` | T_ATS_ATTENDPERSON_L(考勤档案多语言表) | 5 | 1 | 0 | 1 |
| 28 | `T_ATS_AUTOCALC_L` | T_ATS_AUTOCALC_L(自动计算多语言表) | 4 | 1 | 0 | 1 |
| 29 | `T_ATS_AUTOIMPORTFIELD` | T_ATS_AUTOIMPORTFIELD[自动导入字段匹配] | 9 | 1 | 0 | 1 |
| 30 | `T_ATS_AUTOIMPORT_L` | T_ATS_AUTOIMPORT_L[自动引入多语言表] | 4 | 1 | 0 | 1 |
| 31 | `T_ATS_AUTOPARAM_L` | T_ATS_AUTOPARAM_L(自动计算参数多语言表) | 4 | 1 | 0 | 1 |
| 32 | `T_ATS_CALCRULESPARAM_L` | T_ATS_CALCRULESPARAM_L(计算规则参数多语言表) | 5 | 1 | 0 | 1 |
| 33 | `T_ATS_CALCRULES_L` | T_ATS_CALCRULES_L(计算规则多语言表) | 5 | 1 | 0 | 1 |
| 34 | `T_ATS_EDITATTEND_L` | T_ATS_EDITATTEND_L(补签卡多语言表) | 4 | 1 | 0 | 1 |
| 35 | `T_ATS_FINGERPRINT` | T_ATS_FINGERPRINT(指纹信息) | 4 | 1 | 0 | 1 |
| 36 | `T_ATS_GROUP_L` | T_ATS_GROUP_L(考勤组语言表) | 5 | 1 | 0 | 1 |
| 37 | `T_ATS_HARDWARE_L` | T_ATS_HARDWARE_L(考勤硬件多语言表) | 6 | 1 | 0 | 1 |
| 38 | `T_ATS_HOLIDAYTYPE_L` | T_ATS_HOLIDAYTYPE_L(假期类型多语言) | 5 | 1 | 0 | 1 |
| 39 | `T_ATS_HOLYDETAILS` | T_ATS_HOLYDETAILS(请假单明细) | 12 | 1 | 0 | 1 |
| 40 | `T_ATS_HOLY_L` | T_ATS_HOLY_L(请假单多语言表) | 4 | 1 | 0 | 1 |
| 41 | `T_ATS_IMPORTFIELD` | T_ATS_IMPORTFIELD(手工引入自动对应表) | 9 | 1 | 0 | 1 |
| 42 | `T_ATS_IMPORTLISTSOURCE` | T_ATS_IMPORTLISTSOURCE[下拉列表源字段] | 3 | 1 | 0 | 1 |
| 43 | `T_ATS_IMPORT_L` | T_ATS_IMPORT_L(手工引入多语言表) | 4 | 1 | 0 | 1 |
| 44 | `T_ATS_OVERTIME_L` | T_ATS_OVERTIME_L(加班单多语言表) | 4 | 1 | 0 | 1 |
| 45 | `T_ATS_SHIFTINFO_L` | T_ATS_SHIFTINFO_L(班次信息多语言) | 5 | 1 | 0 | 1 |
| 46 | `T_ATS_SHIFTRULED` | T_ATS_SHIFTRULED(轮班规则明细) | 4 | 1 | 0 | 1 |
| 47 | `T_ATS_SHIFTRULE_L` | T_ATS_SHIFTRULE_L(轮班规则多语言表) | 5 | 1 | 0 | 1 |
| 48 | `T_ATS_SHIFTTIMEINFO` | T_ATS_SHIFTTIMEINFO(班次时段信息) | 30 | 1 | 0 | 1 |
| 49 | `T_ATS_TRIPDETAILS` | T_ATS_TRIPDETAILS[出差单明细] | 12 | 1 | 0 | 1 |
| 50 | `T_ATS_TRIP_L` | T_ATS_TRIP_L(出差单多语言表) | 5 | 1 | 0 | 1 |
| 51 | `T_ATS_DETAILCALC` | T_ATS_DETAILCALC(明细计算表) | 24 | 0 | 0 | 0 |
| 52 | `T_ATS_DETAILCALC_9001` | T_ATS_DETAILCALC_9001(考勤明细数据拆分表) | 49 | 0 | 0 | 0 |
| 53 | `T_ATS_DETAILCALC_BAK` | T_ATS_DETAILCALC_BAK(明细计算归档表) | 50 | 0 | 0 | 0 |
| 54 | `T_ATS_HOLYLIMIT` | T_ATS_HOLYLIMIT(假期额度) | 28 | 0 | 0 | 0 |
| 55 | `T_ATS_IMPRESULT` | T_ATS_IMPRESULT(定时导入结果) | 6 | 0 | 0 | 0 |
| 56 | `T_ATS_ITEMTABLES` | T_ATS_ITEMTABLES(考勤计算表信息) | 5 | 0 | 0 | 0 |
| 57 | `T_ATS_LIMITDEDUCTION` | T_ATS_LIMITDEDUCTION(额度扣减记录) | 4 | 0 | 0 | 0 |
| 58 | `T_ATS_PADATA` | T_ATS_PADATA(薪酬引入关联表) | 9 | 0 | 0 | 0 |
| 59 | `T_ATS_RECORD` | T_ATS_RECORD(打卡记录表) | 17 | 0 | 0 | 0 |
| 60 | `T_ATS_RECORD_BAK` | T_ATS_RECORD_BAK(打卡记录表) | 17 | 0 | 0 | 0 |
| 61 | `T_ATS_ROSTER` | T_ATS_ROSTER(考勤排班信息表) | 21 | 0 | 0 | 0 |
| 62 | `T_ATS_SUMCALC` | T_ATS_SUMCALC(汇总计算表) | 27 | 0 | 0 | 0 |
| 63 | `T_ATS_SUMCALC_9001` | T_ATS_SUMCALC_9001(考勤汇总数据拆分表) | 31 | 0 | 0 | 0 |
| 64 | `T_ATS_SUMCALC_BAK` | T_ATS_SUMCALC_BAK(汇总计算归档表) | 30 | 0 | 0 | 0 |
| 65 | `T_PA_ACCTOBJ_30330` | T_PA_ACCTOBJ_30330(薪酬模块中的项目考勤项目分类) | 3 | 0 | 0 | 0 |
| 66 | `T_PA_PAYOBJ_30330` | T_PA_PAYOBJ_30330(薪酬模块中的项目分类考勤项目) | 3 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `T_ATS_ATTENDPERSON` — T_ATS_ATTENDPERSON(考勤档案)

- 字段 **27** ｜ 相关表 5 ｜ ⬆️被引用(作为父表) 5 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_ATS_ATTENDPERSON_L.FID; 被引用→T_ATS_ATTENDGROUPPERSON.FID; 被引用→T_ATS_ATTENDCARDWAY.FID; 被引用→T_ATS_FINGERPRINT.FID; 被引用→T_ATS_ATTENDCARD.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FSTAFFID | 员工内码 | int | - |  |  |
| 4 | FPERSONID | 人员内码 | int | - |  |  |
| 5 | FMGRCENTERID | 人事管理中心 | int | - |  |  |
| 6 | FFIRSTCARDTYPE | 主要打卡方式 | char(1) | 1 |  |  |
| 7 | FISMUST | 是否打卡考勤 | char(1) | 1 |  |  |
| 8 | FFirstSystemRecordId | 系统登记号 | nvarchar(80) | 80 |  |  |
| 9 | FFIRSTCARD | 主考勤卡号 | nvarchar(80) | 80 |  |  |
| 10 | FFIRSTBEGINTIME | 生效时间 | datetime | - |  |  |
| 11 | FCALENDARID | 工作日历 | int | - |  |  |
| 12 | FISSYSPRESET | 系统预置 | char(1) | 1 |  |  |
| 13 | FCREATEORGID | 创建组织 | int | - |  |  |
| 14 | FUSEORGID | 使用组织 | int | - |  |  |
| 15 | FCREATORID | 创建人 | int | - |  |  |
| 16 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 17 | FMODIFIERID | 修改人 | int | - |  |  |
| 18 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 19 | FAUDITORID | 审核人 | int | - |  |  |
| 20 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 21 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 22 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 23 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 24 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 25 | FMASTERID | FMASTERID | int | - |  |  |
| 26 | FDefaultShift | 默认班次 | int | - |  |  |
| 27 | FBEGINTIME | FBEGINTIME | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_ATTENDPERSON.FID` ← `T_ATS_ATTENDPERSON_L.FID` （FK_ATS_ATTENDPERSON_L）
  - `T_ATS_ATTENDPERSON.FID` ← `T_ATS_ATTENDGROUPPERSON.FID` （FK_ATS_ATTENDGROUPPERSON）
  - `T_ATS_ATTENDPERSON.FID` ← `T_ATS_ATTENDCARDWAY.FID` （FK__ATS_ATTENDCARDWAY）
  - `T_ATS_ATTENDPERSON.FID` ← `T_ATS_FINGERPRINT.FID` （FK_ATS_FINGERPRINT）
  - `T_ATS_ATTENDPERSON.FID` ← `T_ATS_ATTENDCARD.FID` （FK_ATS_ATTENDCARD）

### 2. `T_ATS_IMPORT` — T_ATS_IMPORT(手工引入)

- 字段 **25** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_ATS_IMPORT_L.FID; 被引用→T_ATS_IMPORTFIELD.FID; 被引用→T_ATS_IMPORTLISTSOURCE.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FMGRCENTERID | 人事管理中心 | int | - |  |  |
| 4 | FTARGETTABLE | 目标表 | char(1) | 1 |  |  |
| 5 | FFILENAME | 文件名 | nvarchar(255) | 255 |  |  |
| 6 | FFILEPATH | 文件路径 | nvarchar(255) | 255 |  |  |
| 7 | FISUNTITLE | 无标题行 | char(1) | 1 |  |  |
| 8 | FTITLELINE | 标题行号 | int | - |  |  |
| 9 | FSPLITSTRING | 分隔符 | varchar(20) | 20 |  |  |
| 10 | FIMPORTRULE | 引入规则 | char(1) | 1 |  |  |
| 11 | FFILETYPE | 文件类型 | char(1) | 1 |  |  |
| 12 | FISIMPORTING | 正在引入 | char(1) | 1 |  |  |
| 13 | FCREATEORGID | 创建组织 | int | - |  |  |
| 14 | FUSEORGID | 使用组织 | int | - |  |  |
| 15 | FCREATORID | 创建人 | int | - |  |  |
| 16 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 17 | FMODIFIERID | 修改人 | int | - |  |  |
| 18 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 19 | FAUDITORID | 审核人 | int | - |  |  |
| 20 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 21 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 22 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 23 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 24 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 25 | FMASTERID | FMASTERID | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_IMPORT.FID` ← `T_ATS_IMPORT_L.FID` （FK_T_ATS_IMPORT_L）
  - `T_ATS_IMPORT.FID` ← `T_ATS_IMPORTFIELD.FID` （FK_T_ATS_IMPORTFIELD）
  - `T_ATS_IMPORT.FID` ← `T_ATS_IMPORTLISTSOURCE.FID` （FK_T_ATS_IMListSource）

### 3. `T_ATS_ATSIMPORT` — T_ATS_ATSIMPORT(薪酬引入考勤数据)

- 字段 **17** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_ATS_ATSIMPORT_L.FID; 被引用→T_ATS_ATSIMPORTFIELD.FID |
| 2 | FMasterID | FMasterID | int | - |  |  |
| 3 | FNUMBER | FNUMBER | nvarchar(30) | 30 |  |  |
| 4 | FHMMGRCENTERID | 人事管理中心 | int | - |  |  |
| 5 | FPAMGRCENTERID | 薪酬管理中心 | int | - |  |  |
| 6 | FCREATEORGID | 创建组织 | int | - |  |  |
| 7 | FUSEORGID | 使用组织 | int | - |  |  |
| 8 | FCREATORID | 创建人 | int | - |  |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FMODIFIERID | 修改人 | int | - |  |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FAUDITORID | 审核人 | int | - |  |  |
| 13 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 14 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 15 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 16 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 17 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_ATSIMPORT.FID` ← `T_ATS_ATSIMPORT_L.FID` （FK_ATS_ATSIMPORT_L）
  - `T_ATS_ATSIMPORT.FID` ← `T_ATS_ATSIMPORTFIELD.FID` （FK_ATS_ATSIMPORTFIELD）

### 4. `T_ATS_AUTOCALC` — T_ATS_AUTOCALC(自动计算)

- 字段 **24** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_ATS_AUTOCALC_L.FID; 被引用→T_ATS_AUTOPARAM.FID |
| 2 | FMasterID | FMasterID | int | - |  |  |
| 3 | FNUMBER | FNUMBER | nvarchar(30) | 30 |  |  |
| 4 | FMGRCENTERID | 人事管理中心 | int | - |  |  |
| 5 | FDATE | 月 | nvarchar(30) | 30 |  |  |
| 6 | FWEEK | 星期 | nvarchar(30) | 30 |  |  |
| 7 | FTIME | 执行时间 | datetime | - |  |  |
| 8 | FNEXTEXCUTEDATE | 下次执行时间 | datetime | - |  |  |
| 9 | FCALCRULE | 计算规则 | int | - |  |  |
| 10 | FEXCUTEFREQUENCY | 执行频率 | nvarchar(30) | 30 |  |  |
| 11 | FSTOPSTATUE | 启用状态 | char(1) | 1 |  |  |
| 12 | FCREATORID | 创建人 | int | - |  |  |
| 13 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 14 | FMODIFIERID | 修改人 | int | - |  |  |
| 15 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 16 | FAUDITORID | 审核人 | int | - |  |  |
| 17 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 18 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 19 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 20 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 21 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 22 | FPRIMARYORGID | 主业务组织 | int | - |  |  |
| 23 | FCREATEORGID | 创建组织 | int | - |  |  |
| 24 | FUSEORGID | 使用组织 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_AUTOCALC.FID` ← `T_ATS_AUTOCALC_L.FID` （FK_ATS_AUTOCALC_L）
  - `T_ATS_AUTOCALC.FID` ← `T_ATS_AUTOPARAM.FID` （FK_ATS_AUTOPARAM）

### 5. `T_ATS_AUTOIMPORT` — T_ATS_AUTOIMPORT[定时导入]

- 字段 **29** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_ATS_AUTOIMPORT_L.FID; 被引用→T_ATS_AUTOIMPORTFIELD.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FMGRCENTERID | 人事管理中心 | int | - |  |  |
| 4 | FTARGETTABLE | 目标表 | char(1) | 1 |  |  |
| 5 | FFILENAME | 文件名 | nvarchar(255) | 255 |  |  |
| 6 | FISUNTITLE | 无标题行 | char(1) | 1 |  |  |
| 7 | FTITLELINE | 标题行号 | int | - |  |  |
| 8 | FSPLITSTRING | 分隔符 | varchar(20) | 20 |  |  |
| 9 | FIMPORTRULE | 引入规则 | char(1) | 1 |  |  |
| 10 | FFILETYPE | 文件类型 | char(1) | 1 |  |  |
| 11 | FSTOPSTATUE | 停用状态 | char(1) | 1 |  |  |
| 12 | FEXCUTEFREQUENCY | 执行频度 | char(1) | 1 |  |  |
| 13 | FWEEK | 周执行星期 | varchar(30) | 30 |  |  |
| 14 | FDATE | 月执行号 | varchar(30) | 30 |  |  |
| 15 | FTIME | 执行时间点 | datetime | - |  |  |
| 16 | FNEXTEXCUTEDATE | 下次执行时间 | datetime | - |  |  |
| 17 | FCREATEORGID | 创建组织 | int | - |  |  |
| 18 | FUSEORGID | 使用组织 | int | - |  |  |
| 19 | FCREATORID | 创建人 | int | - |  |  |
| 20 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 21 | FMODIFIERID | 修改人 | int | - |  |  |
| 22 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 23 | FAUDITORID | 审核人 | int | - |  |  |
| 24 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 25 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 26 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 27 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 28 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 29 | FMASTERID | FMASTERID | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_AUTOIMPORT.FID` ← `T_ATS_AUTOIMPORT_L.FID` （FK_T_ATS_AUTOIMPORT_l）
  - `T_ATS_AUTOIMPORT.FID` ← `T_ATS_AUTOIMPORTFIELD.FID` （FK_T_ATS_AUTOIMPORTFIELD）

### 6. `T_ATS_CALCRULES` — T_ATS_CALCRULES(计算规则)

- 字段 **19** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_ATS_CALCRULESPARAM.FID; 被引用→T_ATS_CALCRULES_L.FID |
| 2 | FMasterID | FMasterID | int | - |  |  |
| 3 | FNUMBER | FNUMBER | nvarchar(30) | 30 |  |  |
| 4 | FMGRCENTERID | 人事管理中心 | int | - |  |  |
| 5 | FSCRIPT | 规则内容 | NTEXT | - |  |  |
| 6 | FISSYSPRESET | 系统预置 | nvarchar(1) | 1 |  |  |
| 7 | FRULETYPE | 规则类型 | nvarchar(1) | 1 |  |  |
| 8 | FCREATEORGID | 创建组织 | int | - |  |  |
| 9 | FUSEORGID | 使用组织 | int | - |  |  |
| 10 | FCREATORID | 创建人 | int | - |  |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FMODIFIERID | 修改人 | int | - |  |  |
| 13 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 14 | FAUDITORID | 审核人 | int | - |  |  |
| 15 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 16 | FDOCUMENTSTATUS | 数据状态 | nvarchar(1) | 1 |  |  |
| 17 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 18 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 19 | FFORBIDSTATUS | 禁用状态 | nvarchar(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_CALCRULES.FID` ← `T_ATS_CALCRULESPARAM.FID` （FK_ATS_CALCRULESPARAM）
  - `T_ATS_CALCRULES.FID` ← `T_ATS_CALCRULES_L.FID` （FK_ATS_CALCRULES_L）

### 7. `T_ATS_HOLY` — T_ATS_HOLY(请假单)

- 字段 **30** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_ATS_HOLY_L.FID; 被引用→T_ATS_HOLYDETAILS.FID |
| 2 | FBILLNO | 请假单号 | nvarchar(30) | 30 |  |  |
| 3 | FBILLTYPEID | 单据类型 | nvarchar(36) | 36 |  |  |
| 4 | FMGRCENTERID | 人事管理中心 | int | - |  |  |
| 5 | FFORBIDSTATUS | 作废状态 | char(1) | 1 |  |  |
| 6 | FAUDITORID | 审核人 | int | - |  |  |
| 7 | FCREATORID | 创建人 | int | - |  |  |
| 8 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FFORBIDDATE | 作废日期 | datetime | - |  |  |
| 11 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 12 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 13 | FMODIFIERID | 修改人 | int | - |  |  |
| 14 | FFORBIDDERID | 作废人 | int | - |  |  |
| 15 | FPRIMARYORGID | 主业务组织 | int | - |  |  |
| 16 | FSTAFFID | 员工信息 | int | - |  |  |
| 17 | FPERSONID | 人员信息 | int | - |  |  |
| 18 | FDOCID | 职员姓名 | int | - |  |  |
| 19 | FHOLYTYPE | 假期类型 | int | - |  |  |
| 20 | FPLANTIMESPAN | 计划时间长度 | decimal(19,6) | 19 |  |  |
| 21 | FHOLYTYPEUNIT | 假期单位 | nvarchar(30) | 30 |  |  |
| 22 | FSTARTDATE | 开始日期 | datetime | - |  |  |
| 23 | FREALTIMESPAN | 实际时间长度 | decimal(19,6) | 19 |  |  |
| 24 | FENDDATE | 结束日期 | datetime | - |  |  |
| 25 | FAPPLYDATE | 申请日期 | datetime | - |  |  |
| 26 | FSTARTTIME | 开始时间 | datetime | - |  |  |
| 27 | FENDTIME | 结束时间 | datetime | - |  |  |
| 28 | FREALSTARTTIME | 请假开始时间 | datetime | - |  |  |
| 29 | FREALENDTIME | 请假结束时间 | datetime | - |  |  |
| 30 | FISWHOLEDAY | 是否整天 | nvarchar(30) | 30 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_HOLY.FID` ← `T_ATS_HOLY_L.FID` （FK_ATS_HOLY）
  - `T_ATS_HOLY.FID` ← `T_ATS_HOLYDETAILS.FID` （FK_ATS_HOLYDETAILS）

### 8. `T_ATS_SHIFTINFO` — T_ATS_SHIFTINFO(班次信息)

- 字段 **42** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_ATS_SHIFTINFO_L.FID; 被引用→T_ATS_SHIFTTIMEINFO.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FSHIFTTYPE | 班次类型 | char(1) | 1 |  |  |
| 4 | FFIRSTCARDTIME | 取卡最早时间 | datetime | - |  |  |
| 5 | FFIRSTCARDUNIT | 取卡最早时间单位 | char(1) | 1 |  |  |
| 6 | FLASTCARDTIME | 取卡最晚时间 | datetime | - |  |  |
| 7 | FLASTCARDUNIT | 取卡最晚时间单位 | char(1) | 1 |  |  |
| 8 | FISREST | 休息班次 | char(1) | 1 |  |  |
| 9 | FSELECTIONRULE | 取卡规则 | char(1) | 1 |  |  |
| 10 | FSTANDARDLABOR | 标准工时 | decimal(19,6) | 19 |  |  |
| 11 | FALLOWLATE | 迟到允许值 | int | - |  |  |
| 12 | FALLOWEARLY | 早退允许值 | int | - |  |  |
| 13 | FABSENTSTART | 旷工起始值 | int | - |  |  |
| 14 | FOVERSTART | 加班起始值 | int | - |  |  |
| 15 | FREPAYTYPE | 加班补偿方式 | char(1) | 1 |  |  |
| 16 | FISNOBILLBEFORE | 班前加班无需加班单 | char(1) | 1 |  |  |
| 17 | FISNOBILLAFTER | 班后加班无需加班单 | char(1) | 1 |  |  |
| 18 | FISHALFDAY | 半天班 | char(1) | 1 |  |  |
| 19 | FISNIGHT | 夜班 | char(1) | 1 |  |  |
| 20 | FHASFOOD | 餐补 | char(1) | 1 |  |  |
| 21 | FSHIFTTIME | 上下班时段 | nvarchar(255) | 255 |  |  |
| 22 | FCHECKIN | 最早上班时间 | datetime | - |  |  |
| 23 | FCHECKINUNIT | 最早上班时间单位 | char(1) | 1 |  |  |
| 24 | FCHECKOUT | 最晚下班时间 | datetime | - |  |  |
| 25 | FCHECKOUTUNIT | 最晚下班时间单位 | char(1) | 1 |  |  |
| 26 | FISSYSPRESET | 系统预置 | char(1) | 1 |  |  |
| 27 | FMGRCENTERID | 人事管理中心 | int | - |  |  |
| 28 | FPERSONID | 人员内码 | int | - |  |  |
| 29 | FCREATEORGID | 创建组织 | int | - |  |  |
| 30 | FUSEORGID | 使用组织 | int | - |  |  |
| 31 | FCREATORID | 创建人 | int | - |  |  |
| 32 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 33 | FMODIFIERID | 修改人 | int | - |  |  |
| 34 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 35 | FAUDITORID | 审核人 | int | - |  |  |
| 36 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 37 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 38 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 39 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 40 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 41 | FMASTERID | FMASTERID | int | - |  |  |
| 42 | FOVERTYPE | 加班类型 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_SHIFTINFO.FID` ← `T_ATS_SHIFTINFO_L.FID` （FK_ATS_SHIFTINFO_L）
  - `T_ATS_SHIFTINFO.FID` ← `T_ATS_SHIFTTIMEINFO.FID` （FK_ATS_SHIFTTIMEINFO）

### 9. `T_ATS_SHIFTRULE` — T_ATS_SHIFTRULE(轮班规则)

- 字段 **19** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_ATS_SHIFTRULE_L.FID; 被引用→T_ATS_SHIFTRULED.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCYCLE | 轮班周期 | int | - |  |  |
| 4 | FCYCLEUNIT | 轮班周期单位 | char(1) | 1 |  |  |
| 5 | FISSYSPRESET | 系统预置 | char(1) | 1 |  |  |
| 6 | FMGRCENTERID | 人事管理中心 | int | - |  |  |
| 7 | FCREATEORGID | 创建组织 | int | - |  |  |
| 8 | FUSEORGID | 使用组织 | int | - |  |  |
| 9 | FCREATORID | 创建人 | int | - |  |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 11 | FMODIFIERID | 修改人 | int | - |  |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 13 | FAUDITORID | 审核人 | int | - |  |  |
| 14 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 15 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 16 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 17 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 18 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 19 | FMASTERID | FMASTERID | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_SHIFTRULE.FID` ← `T_ATS_SHIFTRULE_L.FID` （FK_ATS_SHIFTRULE_L）
  - `T_ATS_SHIFTRULE.FID` ← `T_ATS_SHIFTRULED.FID` （FK_ATS_SHIFTRULED）

### 10. `T_ATS_TRIP` — T_ATS_TRIP(出差单)

- 字段 **31** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_ATS_TRIP_L.FID; 被引用→T_ATS_TRIPDETAILS.FID |
| 2 | FDOCID | 考勤档案内码 | int | - |  |  |
| 3 | FSTAFFID | 员工内码 | int | - |  |  |
| 4 | FPERSONID | 人员内码 | int | - |  |  |
| 5 | FMGRCENTERID | 人事管理中心内码 | int | - |  |  |
| 6 | FPRIMARYORGID | 主业务组织内码 | int | - |  |  |
| 7 | FISWHOLEDAY | 是否整天 | char(1) | 1 |  |  |
| 8 | FSTARTDATE | 开始日期 | datetime | - |  |  |
| 9 | FSTARTTIME | 开始时间 | datetime | - |  |  |
| 10 | FENDDATE | 结束日期 | datetime | - |  |  |
| 11 | FENDTIME | 结束时间 | datetime | - |  |  |
| 12 | FREALSTARTTIME | 出差实际开始时间 | datetime | - |  |  |
| 13 | FREALENDTIME | 出差实际结束时间 | datetime | - |  |  |
| 14 | FTRIPDAYS | 出差天数 | decimal(19,6) | 19 |  |  |
| 15 | FSTARTPLACE | 出发地点 | nvarchar(80) | 80 |  |  |
| 16 | FENDPLACE | 目的地点 | nvarchar(80) | 80 |  |  |
| 17 | FISLEGHOLY | 是否节假日 | char(1) | 1 |  |  |
| 18 | FISPUBHOLY | 是否公休日 | char(1) | 1 |  |  |
| 19 | FAPPLYDATE | 申请日期 | datetime | - |  |  |
| 20 | FCREATORID | 创建人 | int | - |  |  |
| 21 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 22 | FMODIFIERID | 修改人 | int | - |  |  |
| 23 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 24 | FAUDITORID | 审核人 | int | - |  |  |
| 25 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 26 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 27 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 28 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 29 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 30 | FBILLNO | 单据编号 | nvarchar(30) | 30 |  |  |
| 31 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_TRIP.FID` ← `T_ATS_TRIP_L.FID` （FK_ATS_TRIP_L）
  - `T_ATS_TRIP.FID` ← `T_ATS_TRIPDETAILS.FID` （FK_T_ATS_TRIP_DETAILS）

### 11. `T_ATS_ATTENDCARD` — T_ATS_ATTENDCARD(考勤卡信息)

- 字段 **15** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK; 被引用→T_ATS_ATTENDCARD_L.FENTRYID |
| 2 | FID | 考勤档案内码 | int | - |  | PK; FK→T_ATS_ATTENDPERSON.FID |
| 3 | FMGRCENTERID | 人事管理中心 | int | - |  |  |
| 4 | FPERSONID | 人员内码 | int | - |  |  |
| 5 | FCardType | 类型 | char(1) | 1 |  |  |
| 6 | FISFIRSTCARD | 是否主卡 | char(1) | 1 |  |  |
| 7 | FCARD | 考勤卡号 | nvarchar(80) | 80 |  |  |
| 8 | FBEGINTIME | 生效时间 | datetime | - |  |  |
| 9 | FENDTIME | 失效时间 | datetime | - |  |  |
| 10 | FOLDCARDPKID | 原考勤卡记录 | int | - |  |  |
| 11 | FOLDCARD | 原考勤卡号 | nvarchar(80) | 80 |  |  |
| 12 | FDISABLEDTYPE | 失效类型 | char(1) | 1 |  |  |
| 13 | FDISABLEDSTATUS | 失效状态 | char(1) | 1 |  |  |
| 14 | FMODIFIERID | 修改人 | int | - |  |  |
| 15 | FMODIFYDATE | 修改日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_ATTENDCARD.FENTRYID` ← `T_ATS_ATTENDCARD_L.FENTRYID` （FK_ATS_ATTENDCARD_L）
- ⬇️ 引用（作为子表）：
  - `T_ATS_ATTENDCARD.FID` → `T_ATS_ATTENDPERSON.FID` （FK_ATS_ATTENDCARD）

### 12. `T_ATS_ATTENDGROUPPERSON` — T_ATS_ATTENDGROUPPERSON(所属考勤组)

- 字段 **4** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK; 被引用→T_ATS_ATTENDGROUPPERSON_L.FENTRYID |
| 2 | FSEQ | 序号 | int | - |  |  |
| 3 | FID | 考勤档案内码 | int | - |  | PK; FK→T_ATS_ATTENDPERSON.FID |
| 4 | FGROUPID | 所属考勤组 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_ATTENDGROUPPERSON.FENTRYID` ← `T_ATS_ATTENDGROUPPERSON_L.FENTRYID` （FK_ATS_ATTENDGROUPPERSON_L）
- ⬇️ 引用（作为子表）：
  - `T_ATS_ATTENDGROUPPERSON.FID` → `T_ATS_ATTENDPERSON.FID` （FK_ATS_ATTENDGROUPPERSON）

### 13. `T_ATS_AUTOPARAM` — T_ATS_AUTOPARAM(自动计算参数表)

- 字段 **7** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - |  | PK; FK→T_ATS_AUTOCALC.FID |
| 2 | FEntryID | FEntryID | int | - | ✓ | 被引用→T_ATS_AUTOPARAM_L.FEntryID |
| 3 | Fseq | Fseq | int | - |  |  |
| 4 | FDEFAULTVALUE | FDEFAULTVALUE | nvarchar(80) | 80 |  |  |
| 5 | FPARMISSYSPRESET | FPARMISSYSPRESET | char(1) | 1 |  |  |
| 6 | FPARAMTYPE | FPARAMTYPE | char(1) | 1 |  |  |
| 7 | FPARAMKEY | FPARAMKEY | nvarchar(80) | 80 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_AUTOPARAM.FEntryID` ← `T_ATS_AUTOPARAM_L.FEntryID` （FK_ATS_AUTOPARAM_L）
- ⬇️ 引用（作为子表）：
  - `T_ATS_AUTOPARAM.FID` → `T_ATS_AUTOCALC.FID` （FK_ATS_AUTOPARAM）

### 14. `T_ATS_CALCRULESPARAM` — T_ATS_CALCRULESPARAM(计算规则参数)

- 字段 **6** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | int | - | ✓ | 被引用→T_ATS_CALCRULESPARAM_L.FEntryID |
| 2 | FID | FID | int | - |  | PK; FK→T_ATS_CALCRULES.FID |
| 3 | FPARAMKEY | 参数 | nvarchar(30) | 30 |  |  |
| 4 | FPARAMTYPE | 数据类型 | nvarchar(1) | 1 |  |  |
| 5 | FDEFAULTVALUE | 默认值 | nvarchar(80) | 80 |  |  |
| 6 | FPARMISSYSPRESET | 系统预置 | nvarchar(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_CALCRULESPARAM.FEntryID` ← `T_ATS_CALCRULESPARAM_L.FEntryID` （FK_ATS_CALCRULESPARAM_L）
- ⬇️ 引用（作为子表）：
  - `T_ATS_CALCRULESPARAM.FID` → `T_ATS_CALCRULES.FID` （FK_ATS_CALCRULESPARAM）

### 15. `T_ATS_ATSITEM` — T_ATS_ATSITEM(考勤项目表)

- 字段 **28** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_ATS_ATSITEM_L.FID |
| 2 | FNUMBER | 方案编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FMASTERID | FMASTERID | int | - |  |  |
| 4 | FMGRCENTERID | 人事管理中心 | int | - | ✓ |  |
| 5 | FCREATEORGID | 创建组织 | int | - |  |  |
| 6 | FUSEORGID | 使用组织 | int | - |  |  |
| 7 | FCREATORID | 创建人 | int | - |  |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 9 | FMODIFIERID | 修改人 | int | - |  |  |
| 10 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 11 | FAUDITORID | 审核人 | int | - |  |  |
| 12 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 13 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 14 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 15 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 16 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 17 | FHELPCODE | 助记码 | nvarchar(30) | 30 |  |  |
| 18 | FDATATYPE | 数据类型 | int | - |  |  |
| 19 | FSCALE | 小数位数 | int | - |  |  |
| 20 | FITEMTYPE | 项目类别 | char(1) | 1 |  |  |
| 21 | FTABLENAME | 物理表名 | nvarchar(80) | 80 |  |  |
| 22 | FFIELDNAME | 物理字段名 | nvarchar(30) | 30 |  |  |
| 23 | FISSYSPRESET | 是否预置 | char(1) | 1 |  |  |
| 24 | FITEMPROPERTY | 项目属性 | char(1) | 1 |  |  |
| 25 | FSRCTABLENAME | 项目数据来源表 | nvarchar(255) | 255 |  |  |
| 26 | FSRCFIELDNAME | 项目数据来源字段 | nvarchar(255) | 255 |  |  |
| 27 | FSRCCONDITION | 项目数据来源过滤条件 | nvarchar(1000) | 1000 |  |  |
| 28 | FISFIELDCREATED | 是否创建物理字段 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_ATSITEM.FID` ← `T_ATS_ATSITEM_L.FID` （FK_ATS_ATSITEM_L）

### 16. `T_ATS_EDITATTEND` — T_ATS_EDITATTEND(补签卡)

- 字段 **25** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_ATS_EDITATTEND_L.FID |
| 2 | FDOCID | 考勤档案内码 | int | - |  |  |
| 3 | FSTAFFID | 员工内码 | int | - |  |  |
| 4 | FPERSONID | 人员内码 | int | - |  |  |
| 5 | FMGRCENTERID | 人事管理中心内码 | int | - |  |  |
| 6 | FPRIMARYORGID | 主业务组织内码 | int | - |  |  |
| 7 | FDATE | 考勤日期 | datetime | - |  |  |
| 8 | FSHIFTID | 班次ID | int | - |  |  |
| 9 | FEDITTYPE | 补签卡类型 | char(1) | 1 |  |  |
| 10 | FEDITREASON | 补签卡原因 | varchar(36) | 36 |  |  |
| 11 | FEDITTIME | 补签时间点 | datetime | - |  |  |
| 12 | FSHIFTDETAILS | 段次 | int | - |  |  |
| 13 | FCREATORID | 创建人 | int | - |  |  |
| 14 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 15 | FMODIFIERID | 修改人 | int | - |  |  |
| 16 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 17 | FAUDITORID | 审核人 | int | - |  |  |
| 18 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 19 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 20 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 21 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 22 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 23 | FBILLNO | 单据编号 | nvarchar(30) | 30 |  |  |
| 24 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 25 | FApplyDate | 申请日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_EDITATTEND.FID` ← `T_ATS_EDITATTEND_L.FID` （FK_T_ATS_EDITATEND_L）

### 17. `T_ATS_GROUP` — T_ATS_GROUP(考勤组)

- 字段 **16** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_ATS_GROUP_L.FID |
| 2 | FNUMBER | 方案编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FMASTERID | FMASTERID | int | - |  |  |
| 4 | FMGRCENTERID | 人事管理中心 | int | - | ✓ |  |
| 5 | FCREATEORGID | 创建组织 | int | - |  |  |
| 6 | FUSEORGID | 使用组织 | int | - |  |  |
| 7 | FCREATORID | 创建人 | int | - |  |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 9 | FMODIFIERID | 修改人 | int | - |  |  |
| 10 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 11 | FAUDITORID | 审核人 | int | - |  |  |
| 12 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 13 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 14 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 15 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 16 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_GROUP.FID` ← `T_ATS_GROUP_L.FID` （FK_ATS_GROUP_L）

### 18. `T_ATS_HARDWARE` — T_ATS_HARDWARE(考勤硬件表)

- 字段 **25** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_ATS_HARDWARE_L.FID |
| 2 | FNUMBER | 方案编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FMASTERID | FMASTERID | int | - |  |  |
| 4 | FMGRCENTERID | 人事管理中心 | int | - | ✓ |  |
| 5 | FHARDWARETYPE | 硬件类型 | varchar(36) | 36 |  |  |
| 6 | FHARDWARENUMBER | 硬件编号 | nvarchar(80) | 80 |  |  |
| 7 | FCREATEORGID | 创建组织 | int | - |  |  |
| 8 | FUSEORGID | 使用组织 | int | - |  |  |
| 9 | FCREATORID | 创建人 | int | - |  |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 11 | FMODIFIERID | 修改人 | int | - |  |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 13 | FAUDITORID | 审核人 | int | - |  |  |
| 14 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 15 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 16 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 17 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 18 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 19 | FDeviceType | 设备类型 | char(1) | 1 |  |  |
| 20 | FConnectWay | 连接方式 | nvarchar(30) | 30 |  |  |
| 21 | FDataSchema | 数据模式 | char(1) | 1 |  |  |
| 22 | FPortNO | 端口号 | nvarchar(30) | 30 |  |  |
| 23 | FIpAddress | IP地址 | nvarchar(30) | 30 |  |  |
| 24 | FBRAND | 品牌 | nvarchar(30) | 30 |  |  |
| 25 | FPATTERN | 型号 | nvarchar(30) | 30 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_HARDWARE.FID` ← `T_ATS_HARDWARE_L.FID` （FK_ATS_HARDWARE_L）

### 19. `T_ATS_HOLIDAYTYPE` — T_ATS_HOLIDAYTYPE(假期类型)

- 字段 **30** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_ATS_HOLIDAYTYPE_L.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FHOLIDAYUNIT | 假期单位 | char(1) | 1 |  |  |
| 4 | FISOVER | 允许超额请假 | char(1) | 1 |  |  |
| 5 | FISPERIOD | 启用周期 | char(1) | 1 |  |  |
| 6 | FPERIODLIMIT | 周期长度 | int | - |  |  |
| 7 | FPERIODUNIT | 周期长度单位 | char(1) | 1 |  |  |
| 8 | FISFILLHOLIDAY | 允许补请假 | char(1) | 1 |  |  |
| 9 | FFILLHOLIDAYLIMIT | 补请假期限 | int | - |  |  |
| 10 | FFILLHOLIDAYUNIT | 补请假期限单位 | char(1) | 1 |  |  |
| 11 | FISINCLUDEREST | 包含公休日 | char(1) | 1 |  |  |
| 12 | FISINCLUDELEGAL | 包含法定假日 | char(1) | 1 |  |  |
| 13 | FISMINHOLIDAY | 控制请假最小额度 | char(1) | 1 |  |  |
| 14 | FMINHOLIDAYLIMIT | 请假最小额度 | decimal(19,6) | 19 |  |  |
| 15 | FISLIMIT | 控制额度 | char(1) | 1 |  |  |
| 16 | FISSYSPRESET | 系统预置 | char(1) | 1 |  |  |
| 17 | FMGRCENTERID | 人事管理中心 | int | - |  |  |
| 18 | FCREATEORGID | 创建组织 | int | - |  |  |
| 19 | FUSEORGID | 使用组织 | int | - |  |  |
| 20 | FCREATORID | 创建人 | int | - |  |  |
| 21 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 22 | FMODIFIERID | 修改人 | int | - |  |  |
| 23 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 24 | FAUDITORID | 审核人 | int | - |  |  |
| 25 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 26 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 27 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 28 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 29 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 30 | FMASTERID | FMASTERID | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_HOLIDAYTYPE.FID` ← `T_ATS_HOLIDAYTYPE_L.FID` （FK_ATS_HOLIDAYTYPE_L）

### 20. `T_ATS_OVERTIME` — T_ATS_OVERTIME(加班单)

- 字段 **34** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_ATS_OVERTIME_L.FID |
| 2 | FDOCID | 考勤档案内码 | int | - |  |  |
| 3 | FSTAFFID | 员工内码 | int | - |  |  |
| 4 | FPERSONID | 人员内码 | int | - |  |  |
| 5 | FMGRCENTERID | 人事管理中心内码 | int | - |  |  |
| 6 | FPRIMARYORGID | 主业务组织内码 | int | - |  |  |
| 7 | FDATE | 加班日期 | datetime | - |  |  |
| 8 | FSTARTTIME | 开始时间 | datetime | - |  |  |
| 9 | FSTARTTIMETYPE | 开始时间时间范围 | char(1) | 1 |  |  |
| 10 | FENDTIME | 结束时间 | datetime | - |  |  |
| 11 | FENDTIMETYPE | 结束时间时间范围 | char(1) | 1 |  |  |
| 12 | FAPPLYOTTIME | 申请加班小时数 | decimal(19,6) | 19 |  |  |
| 13 | FRESTTIME | 休息时长（分钟） | int | - |  |  |
| 14 | FOTTYPE | 加班类型 | char(1) | 1 |  |  |
| 15 | FCOMPENSETYPE | 补偿方式 | char(1) | 1 |  |  |
| 16 | FOTREASON | 加班原因 | varchar(36) | 36 |  |  |
| 17 | FREALOTTIME | 实际加班小时数 | decimal(19,6) | 19 |  |  |
| 18 | FREALSTARTTIME | 实际开始时间 | datetime | - |  |  |
| 19 | FREALENDTIME | 实际结束时间 | datetime | - |  |  |
| 20 | FAPPLYDATE | 申请日期 | datetime | - |  |  |
| 21 | FCREATORID | 创建人 | int | - |  |  |
| 22 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 23 | FMODIFIERID | 修改人 | int | - |  |  |
| 24 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 25 | FAUDITORID | 审核人 | int | - |  |  |
| 26 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 27 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 28 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 29 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 30 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 31 | FBILLNO | 单据编号 | nvarchar(30) | 30 |  |  |
| 32 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 33 | FACTUALSTARTTIME | 加班实际开始时间 | datetime | - |  |  |
| 34 | FACTUALENDTIME | 加班实际结束时间 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ATS_OVERTIME.FID` ← `T_ATS_OVERTIME_L.FID` （FK_ATS_OVERTIME_L）

### 21. `T_ATS_ATSIMPORTFIELD` — T_ATS_ATSIMPORTFIELD(薪酬引入考勤数据字段对应表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | int | - | ✓ |  |
| 2 | FID | FID | int | - |  | PK; FK→T_ATS_ATSIMPORT.FID |
| 3 | FATSITEM | 考勤项目 | int | - |  |  |
| 4 | FPAITEM | 薪酬项目 | int | - |  |  |
| 5 | FISFORBID | 禁用 | char(1) | 1 |  |  |
| 6 | FISIMPORTNULLVALUE | 空值同步 | char(1) | 1 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_ATSIMPORTFIELD.FID` → `T_ATS_ATSIMPORT.FID` （FK_ATS_ATSIMPORTFIELD）

### 22. `T_ATS_ATSIMPORT_L` — T_ATS_ATSIMPORT_L(薪酬引入考勤数据多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | int | - |  | PK; FK→T_ATS_ATSIMPORT.FID |
| 3 | FLocaleID | FLocaleID | int | - |  |  |
| 4 | FNAME | FNAME | nvarchar(80) | 80 |  |  |
| 5 | FDESCRIPTION | FDESCRIPTION | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_ATSIMPORT_L.FID` → `T_ATS_ATSIMPORT.FID` （FK_ATS_ATSIMPORT_L）

### 23. `T_ATS_ATSITEM_L` — T_ATS_ATSITEM_L(考勤项目多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 项目内码 | int | - |  | PK; FK→T_ATS_ATSITEM.FID |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_ATSITEM_L.FID` → `T_ATS_ATSITEM.FID` （FK_ATS_ATSITEM_L）

### 24. `T_ATS_ATTENDCARDWAY` — T_ATS_ATTENDCARDWAY(打卡方式明细)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK |
| 2 | FID | 考勤档案内码 | int | - |  | PK; FK→T_ATS_ATTENDPERSON.FID |
| 3 | FCardType | 类型 | char(1) | 1 |  |  |
| 4 | FISFIRSTCARD | 是否主要打卡方式 | char(1) | 1 |  |  |
| 5 | FSystemRecordId | 系统登记号 | nvarchar(80) | 80 |  |  |
| 6 | FCARD | 考勤卡号 | nvarchar(80) | 80 |  |  |
| 7 | FBEGINTIME | 生效时间 | datetime | - |  |  |
| 8 | FLASTMODIFIERID | 修改人 | int | - |  |  |
| 9 | FLASTMODIFYDATE | 修改日期 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_ATTENDCARDWAY.FID` → `T_ATS_ATTENDPERSON.FID` （FK__ATS_ATTENDCARDWAY）

### 25. `T_ATS_ATTENDCARD_L` — T_ATS_ATTENDCARD_L(考勤卡信息多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FENTRYID | 考勤卡内码 | int | - |  | PK; FK→T_ATS_ATTENDCARD.FENTRYID |
| 3 | FLOCALEID | 语种 | int | - |  |  |
| 4 | FDESCRIPTION | 备注 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_ATTENDCARD_L.FENTRYID` → `T_ATS_ATTENDCARD.FENTRYID` （FK_ATS_ATTENDCARD_L）

### 26. `T_ATS_ATTENDGROUPPERSON_L` — T_ATS_ATTENDGROUPPERSON_L(所属考勤组多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FENTRYID | 所属考勤组内码 | int | - |  | PK; FK→T_ATS_ATTENDGROUPPERSON.FENTRYID |
| 3 | FLOCALEID | 语种 | int | - |  |  |
| 4 | FGROUPDESCRIPTION | 备注 | nvarchar(255) | 255 | ✓ |  |
| 5 | FDESCRIPTION | FDESCRIPTION | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_ATTENDGROUPPERSON_L.FENTRYID` → `T_ATS_ATTENDGROUPPERSON.FENTRYID` （FK_ATS_ATTENDGROUPPERSON_L）

### 27. `T_ATS_ATTENDPERSON_L` — T_ATS_ATTENDPERSON_L(考勤档案多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 考勤档案内码 | int | - |  | PK; FK→T_ATS_ATTENDPERSON.FID |
| 3 | FLOCALEID | 语种 | int | - |  |  |
| 4 | FDESCRIPTION | 备注 | nvarchar(255) | 255 | ✓ |  |
| 5 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_ATTENDPERSON_L.FID` → `T_ATS_ATTENDPERSON.FID` （FK_ATS_ATTENDPERSON_L）

### 28. `T_ATS_AUTOCALC_L` — T_ATS_AUTOCALC_L(自动计算多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | int | - |  | PK; FK→T_ATS_AUTOCALC.FID |
| 3 | FLocaleID | FLocaleID | int | - |  |  |
| 4 | FNAME | FNAME | nvarchar(80) | 80 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_AUTOCALC_L.FID` → `T_ATS_AUTOCALC.FID` （FK_ATS_AUTOCALC_L）

### 29. `T_ATS_AUTOIMPORTFIELD` — T_ATS_AUTOIMPORTFIELD[自动导入字段匹配]

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 字段对应主键 | int | - | ✓ | PK |
| 2 | FID | 自动引入方案主键 | int | - |  | PK; FK→T_ATS_AUTOIMPORT.FID |
| 3 | FTEXTSOURCE | 下拉列表源字段 | nvarchar(255) | 255 |  |  |
| 4 | FTEXTREGION | 固定长度源字段 | varchar(20) | 20 |  |  |
| 5 | FTARGETFIELD | 目标字段 | varchar(30) | 30 |  |  |
| 6 | FISMUSTPUTFIELD | 必录字段 | char(1) | 1 |  |  |
| 7 | FISKEYFIELD | 关键字段 | char(1) | 1 |  |  |
| 8 | FFIELDTYPE | 字段类型 | int | - |  |  |
| 9 | FSIGN | 符号 | varchar(30) | 30 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_AUTOIMPORTFIELD.FID` → `T_ATS_AUTOIMPORT.FID` （FK_T_ATS_AUTOIMPORTFIELD）

### 30. `T_ATS_AUTOIMPORT_L` — T_ATS_AUTOIMPORT_L[自动引入多语言表]

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 自动引入方案内码 | int | - |  | PK; FK→T_ATS_AUTOIMPORT.FID |
| 3 | FLOCALEID | 语种 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_AUTOIMPORT_L.FID` → `T_ATS_AUTOIMPORT.FID` （FK_T_ATS_AUTOIMPORT_l）

### 31. `T_ATS_AUTOPARAM_L` — T_ATS_AUTOPARAM_L(自动计算参数多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FEntryID | FEntryID | int | - |  | FK→T_ATS_AUTOPARAM.FEntryID |
| 3 | FLocaleID | FLocaleID | int | - |  |  |
| 4 | FPARAMNAME | FPARAMNAME | nvarchar(80) | 80 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_AUTOPARAM_L.FEntryID` → `T_ATS_AUTOPARAM.FEntryID` （FK_ATS_AUTOPARAM_L）

### 32. `T_ATS_CALCRULESPARAM_L` — T_ATS_CALCRULESPARAM_L(计算规则参数多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FEntryID | FEntryID | int | - |  | FK→T_ATS_CALCRULESPARAM.FEntryID |
| 3 | FLocaleID | FLocaleID | int | - |  |  |
| 4 | FPARAMNAME | FPARAMNAME | nvarchar(80) | 80 |  |  |
| 5 | FPARMDESCRIPTION | FPARMDESCRIPTION | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_CALCRULESPARAM_L.FEntryID` → `T_ATS_CALCRULESPARAM.FEntryID` （FK_ATS_CALCRULESPARAM_L）

### 33. `T_ATS_CALCRULES_L` — T_ATS_CALCRULES_L(计算规则多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | int | - |  | PK; FK→T_ATS_CALCRULES.FID |
| 3 | FLocaleID | FLocaleID | int | - |  |  |
| 4 | FNAME | FNAME | nvarchar(80) | 80 |  |  |
| 5 | FDESCRIPTION | FDESCRIPTION | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_CALCRULES_L.FID` → `T_ATS_CALCRULES.FID` （FK_ATS_CALCRULES_L）

### 34. `T_ATS_EDITATTEND_L` — T_ATS_EDITATTEND_L(补签卡多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 补签卡内码 | int | - |  | PK; FK→T_ATS_EDITATTEND.FID |
| 3 | FLOCALEID | 语种 | int | - |  |  |
| 4 | FDESCRIPTION | 备注 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_EDITATTEND_L.FID` → `T_ATS_EDITATTEND.FID` （FK_T_ATS_EDITATEND_L）

### 35. `T_ATS_FINGERPRINT` — T_ATS_FINGERPRINT(指纹信息)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK |
| 2 | FID | 考勤档案内码 | int | - |  | PK; FK→T_ATS_ATTENDPERSON.FID |
| 3 | FFINGERPRINT | 指纹 | char(1) | 1 |  |  |
| 4 | FENTERDATE | 采集日期 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_FINGERPRINT.FID` → `T_ATS_ATTENDPERSON.FID` （FK_ATS_FINGERPRINT）

### 36. `T_ATS_GROUP_L` — T_ATS_GROUP_L(考勤组语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 考勤组内码 | int | - |  | PK; FK→T_ATS_GROUP.FID |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_GROUP_L.FID` → `T_ATS_GROUP.FID` （FK_ATS_GROUP_L）

### 37. `T_ATS_HARDWARE_L` — T_ATS_HARDWARE_L(考勤硬件多语言表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 硬件内码 | int | - |  | PK; FK→T_ATS_HARDWARE.FID |
| 3 | FLOCALEID | 语言码 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |
| 6 | FHARDWAREPLACE | 硬件位置 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_HARDWARE_L.FID` → `T_ATS_HARDWARE.FID` （FK_ATS_HARDWARE_L）

### 38. `T_ATS_HOLIDAYTYPE_L` — T_ATS_HOLIDAYTYPE_L(假期类型多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 假期类型内码 | int | - |  | PK; FK→T_ATS_HOLIDAYTYPE.FID |
| 3 | FLOCALEID | 语种 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 |  |  |
| 5 | FDESCRIPTION | 备注 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_HOLIDAYTYPE_L.FID` → `T_ATS_HOLIDAYTYPE.FID` （FK_ATS_HOLIDAYTYPE_L）

### 39. `T_ATS_HOLYDETAILS` — T_ATS_HOLYDETAILS(请假单明细)

- 字段 **12** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - |  | PK; FK→T_ATS_HOLY.FID |
| 2 | FEntryID | FEntryID | int | - | ✓ |  |
| 3 | FDATE | 出勤日期 | datetime | - |  |  |
| 4 | FSTANDARDLABOR | 标准时长 | decimal(19,6) | 19 |  |  |
| 5 | FDETAILSSTARTTIME | 开始时间 | datetime | - |  |  |
| 6 | FDETAILSENDTIME | 结束时间 | datetime | - |  |  |
| 7 | FTIMELAG | 时长(小时) | decimal(19,6) | 19 |  |  |
| 8 | FDATELAG | 时长(天) | decimal(19,6) | 19 |  |  |
| 9 | FISDETAILSWHOLEDAY | 是否整天 | char(1) | 1 |  |  |
| 10 | FPERSONID | 人员信息 | int | - |  |  |
| 11 | FREALDETAILSSTARTTIME | 实际开始时间 | datetime | - |  |  |
| 12 | FREALDETAILSENDTIME | 实际结束时间 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_HOLYDETAILS.FID` → `T_ATS_HOLY.FID` （FK_ATS_HOLYDETAILS）

### 40. `T_ATS_HOLY_L` — T_ATS_HOLY_L(请假单多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | FID | int | - |  | PK; FK→T_ATS_HOLY.FID |
| 3 | FLocaleID | FLocaleID | int | - |  |  |
| 4 | FHOLYREASON | 请假原因 | nvarchar(80) | 80 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_HOLY_L.FID` → `T_ATS_HOLY.FID` （FK_ATS_HOLY）

### 41. `T_ATS_IMPORTFIELD` — T_ATS_IMPORTFIELD(手工引入自动对应表)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 字段对应主键 | int | - | ✓ | PK |
| 2 | FID | 手工引入方案主键 | int | - |  | PK; FK→T_ATS_IMPORT.FID |
| 3 | FLISTSOURCE | 下拉列表源字段 | int | - |  |  |
| 4 | FTEXTREGION | 固定长度源字段 | varchar(20) | 20 |  |  |
| 5 | FTARGETFIELD | 目标字段 | varchar(30) | 30 |  |  |
| 6 | FISMUSTPUTFIELD | 必录字段 | char(1) | 1 |  |  |
| 7 | FISKEYFIELD | 关键字段 | char(1) | 1 |  |  |
| 8 | FFIELDTYPE | 字段类型 | int | - |  |  |
| 9 | FSIGN | 符号 | varchar(30) | 30 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_IMPORTFIELD.FID` → `T_ATS_IMPORT.FID` （FK_T_ATS_IMPORTFIELD）

### 42. `T_ATS_IMPORTLISTSOURCE` — T_ATS_IMPORTLISTSOURCE[下拉列表源字段]

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 手工引入方案ID | int | - | ✓ | PK; FK→T_ATS_IMPORT.FID |
| 2 | FVALUE | 手工引入下拉值 | int | - | ✓ |  |
| 3 | FNAME | 手工引入下拉名称 | nvarchar(80) | 80 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_IMPORTLISTSOURCE.FID` → `T_ATS_IMPORT.FID` （FK_T_ATS_IMListSource）

### 43. `T_ATS_IMPORT_L` — T_ATS_IMPORT_L(手工引入多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 手工引入方案内码 | int | - |  | PK; FK→T_ATS_IMPORT.FID |
| 3 | FLOCALEID | 语种 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_IMPORT_L.FID` → `T_ATS_IMPORT.FID` （FK_T_ATS_IMPORT_L）

### 44. `T_ATS_OVERTIME_L` — T_ATS_OVERTIME_L(加班单多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 加班单内码 | int | - |  | PK; FK→T_ATS_OVERTIME.FID |
| 3 | FLOCALEID | 语种 | int | - |  |  |
| 4 | FDESCRIPTION | 备注 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_OVERTIME_L.FID` → `T_ATS_OVERTIME.FID` （FK_ATS_OVERTIME_L）

### 45. `T_ATS_SHIFTINFO_L` — T_ATS_SHIFTINFO_L(班次信息多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 班次信息内码 | int | - |  | PK; FK→T_ATS_SHIFTINFO.FID |
| 3 | FLOCALEID | 语种 | int | - |  |  |
| 4 | FDESCRIPTION | 备注 | nvarchar(255) | 255 | ✓ |  |
| 5 | FNAME | 班次名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_SHIFTINFO_L.FID` → `T_ATS_SHIFTINFO.FID` （FK_ATS_SHIFTINFO_L）

### 46. `T_ATS_SHIFTRULED` — T_ATS_SHIFTRULED(轮班规则明细)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 轮班规则明细内码 | int | - | ✓ |  |
| 2 | FID | 轮班规则内码 | int | - |  | PK; FK→T_ATS_SHIFTRULE.FID |
| 3 | FSEQ | 序号 | int | - |  |  |
| 4 | FSHIFTINFOID | 班次内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_SHIFTRULED.FID` → `T_ATS_SHIFTRULE.FID` （FK_ATS_SHIFTRULED）

### 47. `T_ATS_SHIFTRULE_L` — T_ATS_SHIFTRULE_L(轮班规则多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 班次信息内码 | int | - |  | PK; FK→T_ATS_SHIFTRULE.FID |
| 3 | FLOCALEID | 语种 | int | - |  |  |
| 4 | FDESCRIPTION | 备注 | nvarchar(255) | 255 | ✓ |  |
| 5 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_SHIFTRULE_L.FID` → `T_ATS_SHIFTRULE.FID` （FK_ATS_SHIFTRULE_L）

### 48. `T_ATS_SHIFTTIMEINFO` — T_ATS_SHIFTTIMEINFO(班次时段信息)

- 字段 **30** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 内码 | int | - | ✓ |  |
| 2 | FID | 班次信息内码 | int | - |  | PK; FK→T_ATS_SHIFTINFO.FID |
| 3 | FTIMEPART | 时段序号 | int | - |  |  |
| 4 | FCHECKIN | 上班时间 | datetime | - |  |  |
| 5 | FCHECKINUNIT | 上班时间单位 | char(1) | 1 |  |  |
| 6 | FISCHECKIN | 上班是否打卡 | char(1) | 1 |  |  |
| 7 | FCHECKINBEGIN | 上班取卡开始值 | datetime | - |  |  |
| 8 | FCHECKINBEGINUNIT | 上班取卡开始单位 | char(1) | 1 |  |  |
| 9 | FCHECKINEND | 上班取卡结束值 | datetime | - |  |  |
| 10 | FCHECKINENDUNIT | 上班取卡结束单位 | char(1) | 1 |  |  |
| 11 | FCHECKINADJUST | 上班浮动调整值 | int | - |  |  |
| 12 | FRESTTIME | 段内休息 | int | - |  |  |
| 13 | FCHECKOUT | 下班时间 | datetime | - |  |  |
| 14 | FCHECKOUTUNIT | 下班时间单位 | char(1) | 1 |  |  |
| 15 | FISCHECKOUT | 下班是否打卡 | char(1) | 1 |  |  |
| 16 | FCHECKOUTBEGIN | 下班取卡开始值 | datetime | - |  |  |
| 17 | FCHECKOUTBEGINUNIT | 下班取卡开始单位 | char(1) | 1 |  |  |
| 18 | FCHECKOUTEND | 下班取卡结束值 | datetime | - |  |  |
| 19 | FCHECKOUTENDUNIT | 下班取卡结束单位 | char(1) | 1 |  |  |
| 20 | FCHECKOUTADJUST | 下班浮动调整值 | int | - |  |  |
| 21 | FATTENDTYPE | 出勤类型 | char(1) | 1 |  |  |
| 22 | FISEMPTY | 是否空行 | char(1) | 1 |  |  |
| 23 | FREALCHECKINBEGIN | 实际上班取卡开始 | datetime | - |  |  |
| 24 | FREALCHECKINEND | 实际上班取卡结束 | datetime | - |  |  |
| 25 | FREALCHECKOUTBEGIN | 实际下班取卡开始 | datetime | - |  |  |
| 26 | FREALCHECKOUTEND | 实际下班取卡结束 | datetime | - |  |  |
| 27 | FREALCHECKINBEGINUNIT | 实际上班取卡开始单位 | char(1) | 1 |  |  |
| 28 | FREALCHECKINENDUNIT | 实际上班取卡结束单位 | char(1) | 1 |  |  |
| 29 | FREALCHECKOUTBEGINUNIT | 实际下班取卡开始单位 | char(1) | 1 |  |  |
| 30 | FREALCHECKOUTENDUNIT | 实际下班取卡结束单位 | char(1) | 1 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_SHIFTTIMEINFO.FID` → `T_ATS_SHIFTINFO.FID` （FK_ATS_SHIFTTIMEINFO）

### 49. `T_ATS_TRIPDETAILS` — T_ATS_TRIPDETAILS[出差单明细]

- 字段 **12** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 2 | FID | 出差单ID | int | - | ✓ | PK; FK→T_ATS_TRIP.FID |
| 3 | FDATE | 考勤日期 | datetime | - |  |  |
| 4 | FDETAILSSTARTTIME | 开始时间 | datetime | - |  |  |
| 5 | FDETAILSENDTIME | 结束时间 | datetime | - |  |  |
| 6 | FSHIFTID | 班次ID | int | - |  |  |
| 7 | FTIMELAG | 时长 | decimal(19,6) | 19 |  |  |
| 8 | FISDETAILSWHOLEDAY | 是否整天 | char(1) | 1 |  |  |
| 9 | FDATELAG | 天数 | decimal(19,6) | 19 |  |  |
| 10 | FPERSONID | 人员ID | int | - |  |  |
| 11 | FREALDETAILSSTARTTIME | 实际开始时间 | datetime | - |  |  |
| 12 | FREALDETAILSENDTIME | 实际结束时间 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_TRIPDETAILS.FID` → `T_ATS_TRIP.FID` （FK_T_ATS_TRIP_DETAILS）

### 50. `T_ATS_TRIP_L` — T_ATS_TRIP_L(出差单多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言内码 | int | - | ✓ |  |
| 2 | FID | 出差单内码 | int | - |  | PK; FK→T_ATS_TRIP.FID |
| 3 | FLOCALEID | 语种 | int | - |  |  |
| 4 | FDESCRIPTION | 备注 | nvarchar(255) | 255 | ✓ |  |
| 5 | FTRIPREASON | 出差原因 | nvarchar(80) | 80 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ATS_TRIP_L.FID` → `T_ATS_TRIP.FID` （FK_ATS_TRIP_L）

### 51. `T_ATS_DETAILCALC` — T_ATS_DETAILCALC(明细计算表)

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FSTAFFID | 员工ID | int | - | ✓ |  |
| 3 | FPERSONID | 人员ID | int | - | ✓ |  |
| 4 | FMGRCENTERID | 人事管理中心 | int | - | ✓ |  |
| 5 | FDOCID | 职员姓名 | int | - |  |  |
| 6 | FDATE | 考勤日期 | datetime | - |  |  |
| 7 | FWEEK | 星期 | nvarchar(30) | 30 |  |  |
| 8 | FSHIFTID | 班次 | int | - | ✓ |  |
| 9 | FABSENTMINUTESUM | 旷工分钟数 | int | - |  |  |
| 10 | FCREATORID | 创建人 | int | - |  |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FMODIFIERID | 修改人 | int | - |  |  |
| 13 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 14 | FAUDITORID | 审核人 | int | - |  |  |
| 15 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 16 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 17 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 18 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 19 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 20 | FPRIMARYORGID | 主业务组织 | int | - |  |  |
| 21 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 22 | FBILLNO | 单据编号 | nvarchar(30) | 30 |  |  |
| 23 | FVERSION | 版本号 | varchar(36) | 36 |  |  |
| 24 | FSTANDARDLABOR | 标准工时 | decimal(19,6) | 19 |  |  |

### 52. `T_ATS_DETAILCALC_9001` — T_ATS_DETAILCALC_9001(考勤明细数据拆分表)

- 字段 **49** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FSTARTTIME1 | 第一段上班时间 | datetime | - |  |  |
| 3 | FENDTIME1 | 第一段下班时间 | datetime | - |  |  |
| 4 | FSTARTTIME2 | 第二段上班时间 | datetime | - |  |  |
| 5 | FENDTIME2 | 第二段下班时间 | datetime | - |  |  |
| 6 | FSTARTTIME3 | 第三段上班时间 | datetime | - |  |  |
| 7 | FENDTIME3 | 第三段下班时间 | datetime | - |  |  |
| 8 | FSTARTTIME4 | 第四段上班时间 | datetime | - |  |  |
| 9 | FENDTIME4 | 第四段下班时间 | datetime | - |  |  |
| 10 | FSTARTTIME5 | 第五段上班时间 | datetime | - |  |  |
| 11 | FENDTIME5 | 第五段下班时间 | datetime | - |  |  |
| 12 | FLATEMINUTE1 | 第一段迟到分钟 | int | - |  |  |
| 13 | FLATEMINUTE2 | 第二段迟到分钟 | int | - |  |  |
| 14 | FLATEMINUTE3 | 第三段迟到分钟 | int | - |  |  |
| 15 | FLATEMINUTE4 | 第四段迟到分钟 | int | - |  |  |
| 16 | FLATEMINUTE5 | 第五段迟到分钟 | int | - |  |  |
| 17 | FEARLYMINUTE1 | 第一段早退分钟 | int | - |  |  |
| 18 | FEARLYMINUTE2 | 第二段早退分钟 | int | - |  |  |
| 19 | FEARLYMINUTE3 | 第三段早退分钟 | int | - |  |  |
| 20 | FEARLYMINUTE4 | 第四段早退分钟 | int | - |  |  |
| 21 | FEARLYMINUTE5 | 第五段早退分钟 | int | - |  |  |
| 22 | FABSENTMINUTE1 | 第一段旷工分钟 | int | - |  |  |
| 23 | FABSENTMINUTE2 | 第二段旷工分钟 | int | - |  |  |
| 24 | FABSENTMINUTE3 | 第三段旷工分钟 | int | - |  |  |
| 25 | FABSENTMINUTE4 | 第四段旷工分钟 | int | - |  |  |
| 26 | FABSENTMINUTE5 | 第五段旷工分钟 | int | - |  |  |
| 27 | FLATETIMES | 迟到次数 | int | - |  |  |
| 28 | FLATEMINUTESUM | 迟到分钟 | int | - |  |  |
| 29 | FEARLYTIMES | 早退次数 | int | - |  |  |
| 30 | FEARLYMINUTESUM | 早退分钟 | int | - |  |  |
| 31 | FABSENTTIMES | 旷工次数 | int | - |  |  |
| 32 | FABSENTHOURSUM | 旷工小时数 | decimal(19,6) | 19 |  |  |
| 33 | FSUPPLEMENTTIMES | 补卡次数 | int | - |  |  |
| 34 | FCHECKINTIMES | 签卡次数 | int | - |  |  |
| 35 | FLEAVETIMES | 请假次数 | int | - |  |  |
| 36 | FLEAVEHOURSUM | 请假时长（小时） | decimal(19,6) | 19 |  |  |
| 37 | FLEAVEDAYSUM | 请假时长（天） | decimal(19,6) | 19 |  |  |
| 38 | FTRIPTIMES | 出差次数 | int | - |  |  |
| 39 | FTRIPDAYSUM | 出差时长（天） | decimal(19,6) | 19 |  |  |
| 40 | FTRIPHOURSUM | 出差时长（小时） | decimal(19,6) | 19 |  |  |
| 41 | FOT1 | 调休OT1小时数 | decimal(19,6) | 19 |  |  |
| 42 | FOT2 | 调休OT2小时数 | decimal(19,6) | 19 |  |  |
| 43 | FOT3 | 调休OT3小时数 | decimal(19,6) | 19 |  |  |
| 44 | FOT4 | 计加班费OT1小时数 | decimal(19,6) | 19 |  |  |
| 45 | FOT5 | 计加班费OT2小时数 | decimal(19,6) | 19 |  |  |
| 46 | FOT6 | 计加班费OT3小时数 | decimal(19,6) | 19 |  |  |
| 47 | FUNCHECKINTIMES | 缺卡次数 | int | - |  |  |
| 48 | FFIRSTCARD | 第一卡 | datetime | - |  |  |
| 49 | FLASTCARD | 最后一卡 | datetime | - |  |  |

### 53. `T_ATS_DETAILCALC_BAK` — T_ATS_DETAILCALC_BAK(明细计算归档表)

- 字段 **50** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FSTAFFID | 员工ID | int | - | ✓ |  |
| 3 | FPERSONID | 人员ID | int | - | ✓ |  |
| 4 | FMGRCENTERID | 人事管理中心 | int | - | ✓ |  |
| 5 | FATTENDDATE | 考勤日期 | datetime | - |  |  |
| 6 | FSHIFTID | 班次 | int | - | ✓ |  |
| 7 | FSTARTTIME1 | 第一段上班时间 | datetime | - |  |  |
| 8 | FENDTIME1 | 第一段下班时间 | datetime | - |  |  |
| 9 | FSTARTTIME2 | 第二段上班时间 | datetime | - |  |  |
| 10 | FENDTIME2 | 第二段下班时间 | datetime | - |  |  |
| 11 | FSTARTTIME3 | 第三段上班时间 | datetime | - |  |  |
| 12 | FENDTIME3 | 第三段下班时间 | datetime | - |  |  |
| 13 | FSTARTTIME4 | 第四段上班时间 | datetime | - |  |  |
| 14 | FENDTIME4 | 第四段下班时间 | datetime | - |  |  |
| 15 | FSTARTTIME5 | 第五段上班时间 | datetime | - |  |  |
| 16 | FENDTIME5 | 第五段下班时间 | datetime | - |  |  |
| 17 | FLATEMINUTE1 | 第一段迟到分钟数 | decimal(19,6) | 19 |  |  |
| 18 | FLATEMINUTE2 | 第二段迟到分钟数 | decimal(19,6) | 19 |  |  |
| 19 | FLATEMINUTE3 | 第三段迟到分钟数 | decimal(19,6) | 19 |  |  |
| 20 | FLATEMINUTE4 | 第四段迟到分钟数 | decimal(19,6) | 19 |  |  |
| 21 | FLATEMINUTE5 | 第五段迟到分钟数 | decimal(19,6) | 19 |  |  |
| 22 | FEARLYMINUTE1 | 第一段早退分钟数 | decimal(19,6) | 19 |  |  |
| 23 | FEARLYMINUTE3 | 第二段早退分钟数 | decimal(19,6) | 19 |  |  |
| 24 | FEARLYMINUTE2 | 第三段早退分钟数 | decimal(19,6) | 19 |  |  |
| 25 | FEARLYMINUTE4 | 第四段早退分钟数 | decimal(19,6) | 19 |  |  |
| 26 | FEARLYMINUTE5 | 第五段早退分钟数 | decimal(19,6) | 19 |  |  |
| 27 | FABSENTMINUTE1 | 第一段旷工分钟数 | decimal(19,6) | 19 |  |  |
| 28 | FABSENTMINUTE2 | 第二段旷工分钟数 | decimal(19,6) | 19 |  |  |
| 29 | FABSENTMINUTE3 | 第三段旷工分钟数 | decimal(19,6) | 19 |  |  |
| 30 | FABSENTMINUTE4 | 第四段旷工分钟数 | decimal(19,6) | 19 |  |  |
| 31 | FABSENTMINUTE5 | 第五段旷工分钟数 | decimal(19,6) | 19 |  |  |
| 32 | FLATETIMES | 当天迟到次数 | int | - |  |  |
| 33 | FLATESUM | 当天迟到总分钟数 | decimal(19,6) | 19 |  |  |
| 34 | FEARLYTIMES | 当天早退次数 | int | - |  |  |
| 35 | FEARLYSUM | 当天早退总分钟数 | decimal(19,6) | 19 |  |  |
| 36 | FABSENTTIMES | 当天旷工次数 | int | - |  |  |
| 37 | FABSENTSUM | 当天旷工总分钟数 | decimal(19,6) | 19 |  |  |
| 38 | FSUPPLEMENTTIMES | 当天补卡次数 | int | - |  |  |
| 39 | FCHECKINTIMES | 当天签卡次数 | int | - |  |  |
| 40 | FLEAVETIMES | 当天请假次数 | int | - |  |  |
| 41 | FLEAVESUM | 当天请假总分钟数 | decimal(19,6) | 19 |  |  |
| 42 | FTRIPTIMES | 当天出差次数 | int | - |  |  |
| 43 | FTRIPSUM | 当天出差总分钟数 | decimal(19,6) | 19 |  |  |
| 44 | FUNCHECKINTIMES | 缺卡次数 | int | - |  |  |
| 45 | FOT1 | OT1 | decimal(19,6) | 19 |  |  |
| 46 | FOT2 | OT2 | decimal(19,6) | 19 |  |  |
| 47 | FOT3 | OT3 | decimal(19,6) | 19 |  |  |
| 48 | FOT4 | OT4 | decimal(19,6) | 19 |  |  |
| 49 | FOT5 | OT5 | decimal(19,6) | 19 |  |  |
| 50 | FOT6 | OT6 | decimal(19,6) | 19 |  |  |

### 54. `T_ATS_HOLYLIMIT` — T_ATS_HOLYLIMIT(假期额度)

- 字段 **28** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 |  |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 4 | FMGRCENTERID | 人事管理中心 | int | - |  |  |
| 5 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 6 | FAUDITORID | 审核人 | int | - |  |  |
| 7 | FCREATORID | 创建人 | int | - |  |  |
| 8 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 11 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 12 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 13 | FMODIFIERID | 修改人 | int | - |  |  |
| 14 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 15 | FPRIMARYORGID | 主业务组织 | int | - |  |  |
| 16 | FSTAFFID | 员工信息 | int | - |  |  |
| 17 | FPERSONID | 人员信息 | int | - |  |  |
| 18 | FDOCID | 职员 | int | - |  |  |
| 19 | FHOLYTYPE | 假期类型 | int | - |  |  |
| 20 | FSTARTDATE | 周期开始日期 | datetime | - |  |  |
| 21 | FENDDATE | 周期结束日期 | datetime | - |  |  |
| 22 | FPOSTPONEDATE | 延期日期 | datetime | - |  |  |
| 23 | FHOLYTYPEUNIT | 假期单位 | char(1) | 1 |  |  |
| 24 | FSTANDARDLIMIT | 标准额度 | decimal(19,6) | 19 |  |  |
| 25 | FMODIFYLIMIT | 增减额度 | decimal(19,6) | 19 |  |  |
| 26 | FREALLIMIT | 实际额度 | decimal(19,6) | 19 |  |  |
| 27 | FUSEDLIMIT | 已用额度 | decimal(19,6) | 19 |  |  |
| 28 | FLEFTLIMIT | 剩余额度 | decimal(19,6) | 19 |  |  |

### 55. `T_ATS_IMPRESULT` — T_ATS_IMPRESULT(定时导入结果)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 内码 | int | - | ✓ | PK |
| 2 | FID | 方案内码 | int | - |  | PK |
| 3 | FIMPORTFILE | 导入文件 | nvarchar(255) | 255 |  |  |
| 4 | FIMPORTTIME | 导入时间 | datetime | - |  |  |
| 5 | FIMPORTRESULT | 导入结果 | char(1) | 1 |  |  |
| 6 | FCONTENT | 导入结果明细 | NTEXT | - |  |  |

### 56. `T_ATS_ITEMTABLES` — T_ATS_ITEMTABLES(考勤计算表信息)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FTABLETYPE | 表类型 | char(1) | 1 | ✓ |  |
| 3 | FTABLENAME | 表名 | nvarchar(80) | 80 | ✓ |  |
| 4 | FBAKTABLENAME | 归档表名 | nvarchar(80) | 80 | ✓ |  |
| 5 | FITEMCOUNT | 考勤项目数 | int | - | ✓ |  |

### 57. `T_ATS_LIMITDEDUCTION` — T_ATS_LIMITDEDUCTION(额度扣减记录)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FHOLYDETAILSID | FHOLYDETAILSID | int | - |  |  |
| 3 | FHOLYLIMITID | FHOLYLIMITID | int | - |  |  |
| 4 | FUSEDLIMIT | FUSEDLIMIT | decimal(19,6) | 19 |  |  |

### 58. `T_ATS_PADATA` — T_ATS_PADATA(薪酬引入关联表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FDOCID | 考勤档案姓名 | int | - |  |  |
| 3 | FPAMGRCENTERID | 薪酬管理中心 | int | - |  |  |
| 4 | FISPAYUSE | 薪酬引用状态 | char(1) | 1 |  |  |
| 5 | FPAYPLANID | 引入薪酬方案 | int | - |  |  |
| 6 | FIMPORTDATE | 引入日期 | datetime | - |  |  |
| 7 | FSTARTDATE | 开始日期 | datetime | - |  |  |
| 8 | FENDDATE | 结束日期 | datetime | - |  |  |
| 9 | FSUMCALCID | 考勤汇总数据 | int | - |  |  |

### 59. `T_ATS_RECORD` — T_ATS_RECORD(打卡记录表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FCREATORID | 创建人 | int | - |  |  |
| 3 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 4 | FORGID | 当前组织 | int | - |  |  |
| 5 | FMGRCENTERID | 人事管理中心 | int | - |  |  |
| 6 | FCHECKTIME | 打卡时间 | datetime | - |  |  |
| 7 | FCHECKDATETIME | 打卡日期时间 | datetime | - |  |  |
| 8 | FCHECKDATE | 打卡日期 | datetime | - |  |  |
| 9 | FPERSONID | 人员ID | int | - |  |  |
| 10 | FSTAFFID | 员工ID | int | - |  |  |
| 11 | FCARD | 考勤卡号 | nvarchar(80) | 80 |  |  |
| 12 | FHARDWARENUMBER | 硬件编号 | nvarchar(80) | 80 |  |  |
| 13 | FHARDWAREID | 考勤硬件ID | int | - |  |  |
| 14 | FMACHINENAME | 机器名 | nvarchar(80) | 80 |  |  |
| 15 | FPOSTNUMBER | 端口号 | nvarchar(80) | 80 |  |  |
| 16 | FCHECKTYPE | 进出类型[说明该次打卡是进是出] | nvarchar(30) | 30 |  |  |
| 17 | FDOCID | 考勤档案ID | int | - |  |  |

### 60. `T_ATS_RECORD_BAK` — T_ATS_RECORD_BAK(打卡记录表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FCREATORID | 创建人 | int | - |  |  |
| 3 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 4 | FORGID | 当前组织 | int | - |  |  |
| 5 | FMGRCENTERID | 人事管理中心 | int | - |  |  |
| 6 | FCARD | 考勤卡号 | nvarchar(80) | 80 |  |  |
| 7 | FCHECKTIME | 打卡时间 | datetime | - |  |  |
| 8 | FCHECKDATETIME | 打卡日期时间 | datetime | - |  |  |
| 9 | FCHECKDATE | 打卡日期 | datetime | - |  |  |
| 10 | FPERSONID | 人员ID | int | - |  |  |
| 11 | FSTAFFID | 员工ID | int | - |  |  |
| 12 | FHARDWARENUMBER | 硬件编号 | nvarchar(80) | 80 |  |  |
| 13 | FHARDWAREID | 考勤硬件ID | int | - |  |  |
| 14 | FMACHINENAME | 机器名 | nvarchar(80) | 80 |  |  |
| 15 | FPOSTNUMBER | 端口号 | nvarchar(80) | 80 |  |  |
| 16 | FCHECKTYPE | 进出类型[说明该次打卡是进是出] | nvarchar(30) | 30 |  |  |
| 17 | FDOCID | 考勤档案ID | int | - |  |  |

### 61. `T_ATS_ROSTER` — T_ATS_ROSTER(考勤排班信息表)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | varchar(30) | 30 |  |  |
| 3 | FDOCID | 考勤档案内码 | int | - |  |  |
| 4 | FROSTERDATE | 排班日期 | datetime | - |  |  |
| 5 | FSHIFTINFOID | 班次内码 | int | - |  |  |
| 6 | FSTAFFID | 员工内码 | int | - |  |  |
| 7 | FPERSONID | 人员内码 | int | - |  |  |
| 8 | FMGRCENTERID | 人事管理中心内码 | int | - |  |  |
| 9 | FPRIMARYORGID | 主业务组织内码 | int | - |  |  |
| 10 | FCREATORID | 创建人 | int | - |  |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FMODIFIERID | 修改人 | int | - |  |  |
| 13 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 14 | FAUDITORID | 审核人 | int | - |  |  |
| 15 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 16 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 17 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 18 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 19 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 20 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 21 | FISWEEKEND | 是否周末 | char(1) | 1 |  |  |

### 62. `T_ATS_SUMCALC` — T_ATS_SUMCALC(汇总计算表)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FSTAFFID | 员工ID | int | - | ✓ |  |
| 3 | FPERSONID | 人员ID | int | - | ✓ |  |
| 4 | FMGRCENTERID | 人事管理中心 | int | - | ✓ |  |
| 5 | FSCHEMEID | 汇总方案 | int | - |  |  |
| 6 | FBILLNO | 单据编号 | nvarchar(30) | 30 |  |  |
| 7 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 8 | FCREATORID | 创建人 | int | - |  |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FMODIFIERID | 修改人 | int | - |  |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FAUDITORID | 审核人 | int | - |  |  |
| 13 | FAUDITDATE | 审核日期 | datetime | - |  |  |
| 14 | FFORBIDDERID | 禁用人 | int | - |  |  |
| 15 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 16 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 17 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |
| 18 | FSTARTDATE | 汇总开始日期 | datetime | - |  |  |
| 19 | FENDDATE | 汇总结束日期 | datetime | - |  |  |
| 20 | FISPAY | 是否提交薪酬 | char(1) | 1 |  |  |
| 21 | FPAYDATE | 薪酬日期 | datetime | - |  |  |
| 22 | FISPAYUSE | 薪酬引入状态 | char(1) | 1 |  |  |
| 23 | FSUBMITPAYDATE | 提交薪酬时间 | datetime | - |  |  |
| 24 | FSUBMITPAYUSERID | 提交薪酬人 | int | - |  |  |
| 25 | FPRIMARYORGID | 主业务组织 | int | - |  |  |
| 26 | FDOCID | 职员姓名 | int | - |  |  |
| 27 | FIMPORTDATE | 薪酬引入日期 | datetime | - |  |  |

### 63. `T_ATS_SUMCALC_9001` — T_ATS_SUMCALC_9001(考勤汇总数据拆分表)

- 字段 **31** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FLATETIMES | 迟到次数 | int | - |  |  |
| 3 | FLATEMINUTESUM | 迟到分钟数 | int | - |  |  |
| 4 | FEARLYTIMES | 早退次数 | int | - |  |  |
| 5 | FEARLYMINUTESUM | 早退分钟数 | int | - |  |  |
| 6 | FABSENTTIMES | 旷工次数 | int | - |  |  |
| 7 | FABSENTHOURSUM | 旷工时长（小时） | decimal(19, 6) | 19 |  |  |
| 8 | FSUPPLEMENTTIMES | 补卡次数 | int | - |  |  |
| 9 | FCHECKINTIMES | 签卡次数 | int | - |  |  |
| 10 | FUNCHECKINTIMES | 缺卡次数 | int | - |  |  |
| 11 | FLEAVETIMES | 请假次数 | int | - |  |  |
| 12 | FLEAVEHOURSUM | 请假时长（小时） | decimal(19, 6) | 19 |  |  |
| 13 | FLEAVEDAYSUM | 请假时长（天） | decimal(19, 6) | 19 |  |  |
| 14 | FSICKLEAVETIMES | 病假次数 | int | - |  |  |
| 15 | FSICKLEAVEDAYSUM | 病假时长（天） | decimal(19, 6) | 19 |  |  |
| 16 | FSICKLEAVEHOURSUM | 病假时长（小时） | decimal(19, 6) | 19 |  |  |
| 17 | FANNUALLEAVETIMES | 年假次数 | int | - |  |  |
| 18 | FANNUALLEAVEDAYSUM | 年假时长（天） | decimal(19, 6) | 19 |  |  |
| 19 | FANNUALLEAVEHOURSUM | 年假时长（小时） | decimal(19, 6) | 19 |  |  |
| 20 | FTHINGLEAVETIMES | 事假次数 | int | - |  |  |
| 21 | FTHINGLEAVEDAYSUM | 事假时长（天） | decimal(19, 6) | 19 |  |  |
| 22 | FTHINGLEAVEHOURSUM | 事假时长（小时） | decimal(19, 6) | 19 |  |  |
| 23 | FTRIPTIMES | 出差次数 | int | - |  |  |
| 24 | FTRIPDAYSUM | 出差时长（天） | decimal(19, 6) | 19 |  |  |
| 25 | FTRIPHOURSUM | 出差时长（小时） | decimal(19, 6) | 19 |  |  |
| 26 | FOT1 | 调休OT1小时数 | decimal(19, 6) | 19 |  |  |
| 27 | FOT2 | 调休OT2小时数 | decimal(19, 6) | 19 |  |  |
| 28 | FOT3 | 调休OT3小时数 | decimal(19, 6) | 19 |  |  |
| 29 | FOT4 | 计加班费OT1小时数 | decimal(19, 6) | 19 |  |  |
| 30 | FOT5 | 计加班费OT2小时数 | decimal(19, 6) | 19 |  |  |
| 31 | FOT6 | 计加班费OT3小时数 | decimal(19, 6) | 19 |  |  |

### 64. `T_ATS_SUMCALC_BAK` — T_ATS_SUMCALC_BAK(汇总计算归档表)

- 字段 **30** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FSTAFFID | 员工ID | int | - | ✓ |  |
| 3 | FPERSONID | 人员ID | int | - | ✓ |  |
| 4 | FMGRCENTERID | 人事管理中心 | int | - | ✓ |  |
| 5 | FSCHEMEID | 汇总方案 | int | - |  |  |
| 6 | FLATETIMES | 迟到次数 | int | - |  |  |
| 7 | FLATESUM | 迟到总分钟数 | decimal(19,6) | 19 |  |  |
| 8 | FEARLYTIMES | 早退次数 | int | - |  |  |
| 9 | FEARLYSUM | 早退总分钟数 | decimal(19,6) | 19 |  |  |
| 10 | FABSENTTIMES | 旷工次数 | int | - |  |  |
| 11 | FABSENTSUM | 旷工总分钟数 | decimal(19,6) | 19 |  |  |
| 12 | FSUPPLEMENTTIMES | 补卡次数 | int | - |  |  |
| 13 | FCHECKINTIMES | 签卡次数 | int | - |  |  |
| 14 | FLEAVETIMES | 请假次数 | int | - |  |  |
| 15 | FLEAVESUM | 请假总分钟数 | decimal(19,6) | 19 |  |  |
| 16 | FTRIPTIMES | 出差次数 | int | - |  |  |
| 17 | FTRIPSUM | 出差总分钟数 | decimal(19,6) | 19 |  |  |
| 18 | FSICKLEAVETIMES | 病假次数 | int | - |  |  |
| 19 | FSICKLEAVESUM | 病假总分钟数 | decimal(19,6) | 19 |  |  |
| 20 | FTHINGLEAVETIMES | 事假次数 | int | - |  |  |
| 21 | FTHINGLEAVESUM | 事假总分钟数 | decimal(19,6) | 19 |  |  |
| 22 | FANNUALLEAVETIMES | 年假次数 | int | - |  |  |
| 23 | FANNUALLEAVESUM | 年假总分钟数 | decimal(19,6) | 19 |  |  |
| 24 | FUNCHECKINTIMES | 缺卡次数 | int | - |  |  |
| 25 | FOT1 | OT1 | decimal(19,6) | 19 |  |  |
| 26 | FOT2 | OT2 | decimal(19,6) | 19 |  |  |
| 27 | FOT3 | OT3 | decimal(19,6) | 19 |  |  |
| 28 | FOT4 | OT4 | decimal(19,6) | 19 |  |  |
| 29 | FOT5 | OT5 | decimal(19,6) | 19 |  |  |
| 30 | FOT6 | OT6 | decimal(19,6) | 19 |  |  |

### 65. `T_PA_ACCTOBJ_30330` — T_PA_ACCTOBJ_30330(薪酬模块中的项目考勤项目分类)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 编码 | nvarchar(30) | 30 |  |  |
| 3 | FENTRYID | 子核算对象内码 | int | - |  | PK |

### 66. `T_PA_PAYOBJ_30330` — T_PA_PAYOBJ_30330(薪酬模块中的项目分类考勤项目)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FBILLNO | 编码 | nvarchar(30) | 30 |  |  |
| 3 | FENTRYID | 核算对象内码 | int | - |  | PK |

## 三、本模块外键清单

| 约束名 | 父表 | 父列 | 子表 | 子列 |
|---|---|---|---|---|
| FK_ATS_OVERTIME_L | `T_ATS_OVERTIME` | FID | `T_ATS_OVERTIME_L` | FID |
| FK_ATS_TRIP_L | `T_ATS_TRIP` | FID | `T_ATS_TRIP_L` | FID |
| FK_T_ATS_TRIP_DETAILS | `T_ATS_TRIP` | FID | `T_ATS_TRIPDETAILS` | FID |
| FK_ATS_ATSIMPORT_L | `T_ATS_ATSIMPORT` | FID | `T_ATS_ATSIMPORT_L` | FID |
| FK_ATS_ATSIMPORTFIELD | `T_ATS_ATSIMPORT` | FID | `T_ATS_ATSIMPORTFIELD` | FID |
| FK_ATS_AUTOPARAM_L | `T_ATS_AUTOPARAM` | FEntryID | `T_ATS_AUTOPARAM_L` | FEntryID |
| FK_ATS_AUTOCALC_L | `T_ATS_AUTOCALC` | FID | `T_ATS_AUTOCALC_L` | FID |
| FK_ATS_AUTOPARAM | `T_ATS_AUTOCALC` | FID | `T_ATS_AUTOPARAM` | FID |
| FK_ATS_CALCRULESPARAM | `T_ATS_CALCRULES` | FID | `T_ATS_CALCRULESPARAM` | FID |
| FK_ATS_HOLY | `T_ATS_HOLY` | FID | `T_ATS_HOLY_L` | FID |
| FK_ATS_HOLYDETAILS | `T_ATS_HOLY` | FID | `T_ATS_HOLYDETAILS` | FID |
| FK_ATS_CALCRULESPARAM_L | `T_ATS_CALCRULESPARAM` | FEntryID | `T_ATS_CALCRULESPARAM_L` | FEntryID |
| FK_ATS_CALCRULES_L | `T_ATS_CALCRULES` | FID | `T_ATS_CALCRULES_L` | FID |
| FK_T_ATS_EDITATEND_L | `T_ATS_EDITATTEND` | FID | `T_ATS_EDITATTEND_L` | FID |
| FK_ATS_GROUP_L | `T_ATS_GROUP` | FID | `T_ATS_GROUP_L` | FID |
| FK_ATS_SHIFTRULE_L | `T_ATS_SHIFTRULE` | FID | `T_ATS_SHIFTRULE_L` | FID |
| FK_ATS_SHIFTRULED | `T_ATS_SHIFTRULE` | FID | `T_ATS_SHIFTRULED` | FID |
| FK_T_ATS_IMPORT_L | `T_ATS_IMPORT` | FID | `T_ATS_IMPORT_L` | FID |
| FK_T_ATS_AUTOIMPORT_l | `T_ATS_AUTOIMPORT` | FID | `T_ATS_AUTOIMPORT_L` | FID |
| FK_ATS_SHIFTINFO_L | `T_ATS_SHIFTINFO` | FID | `T_ATS_SHIFTINFO_L` | FID |
| FK_ATS_SHIFTTIMEINFO | `T_ATS_SHIFTINFO` | FID | `T_ATS_SHIFTTIMEINFO` | FID |
| FK_T_ATS_IMPORTFIELD | `T_ATS_IMPORT` | FID | `T_ATS_IMPORTFIELD` | FID |
| FK_T_ATS_AUTOIMPORTFIELD | `T_ATS_AUTOIMPORT` | FID | `T_ATS_AUTOIMPORTFIELD` | FID |
| FK_T_ATS_IMListSource | `T_ATS_IMPORT` | FID | `T_ATS_IMPORTLISTSOURCE` | FID |
| FK_ATS_ATSITEM_L | `T_ATS_ATSITEM` | FID | `T_ATS_ATSITEM_L` | FID |
| FK_ATS_ATTENDPERSON_L | `T_ATS_ATTENDPERSON` | FID | `T_ATS_ATTENDPERSON_L` | FID |
| FK_ATS_ATTENDGROUPPERSON | `T_ATS_ATTENDPERSON` | FID | `T_ATS_ATTENDGROUPPERSON` | FID |
| FK__ATS_ATTENDCARDWAY | `T_ATS_ATTENDPERSON` | FID | `T_ATS_ATTENDCARDWAY` | FID |
| FK_ATS_FINGERPRINT | `T_ATS_ATTENDPERSON` | FID | `T_ATS_FINGERPRINT` | FID |
| FK_ATS_ATTENDGROUPPERSON_L | `T_ATS_ATTENDGROUPPERSON` | FENTRYID | `T_ATS_ATTENDGROUPPERSON_L` | FENTRYID |
| FK_ATS_HOLIDAYTYPE_L | `T_ATS_HOLIDAYTYPE` | FID | `T_ATS_HOLIDAYTYPE_L` | FID |
| FK_ATS_ATTENDCARD_L | `T_ATS_ATTENDCARD` | FENTRYID | `T_ATS_ATTENDCARD_L` | FENTRYID |
| FK_ATS_ATTENDCARD | `T_ATS_ATTENDPERSON` | FID | `T_ATS_ATTENDCARD` | FID |
| FK_ATS_HARDWARE_L | `T_ATS_HARDWARE` | FID | `T_ATS_HARDWARE_L` | FID |
