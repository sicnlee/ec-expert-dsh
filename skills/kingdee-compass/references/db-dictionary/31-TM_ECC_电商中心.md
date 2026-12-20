# 分类 31：TM_ECC_电商中心

> 表数 **5** ｜ 字段总数 **89** ｜ 本模块外键 **0** ｜ 索引：`00-总览与索引.md`
> 定位：电商中心临时/中间表层

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `TM_ECC_INVENTORY` | TM_ECC_INVENTORY(电商库存综合查询临时表) | 10 | 0 | 0 | 0 |
| 2 | `TM_ECC_LOCKSTK` | TM_ECC_LOCKSTK(锁库条件临时表) | 40 | 0 | 0 | 0 |
| 3 | `TM_ECC_UPLOADINVENOTY1` | TM_ECC_UPLOADINVENOTY1(商品库存上传临时表1) | 13 | 0 | 0 | 0 |
| 4 | `TM_ECC_UPLOADINVENOTY2` | TM_ECC_UPLOADINVENOTY2(商品库存上传临时表2) | 6 | 0 | 0 | 0 |
| 5 | `TM_STD_QUERYLOCKCOND` | TM_STD_QUERYLOCKCOND(查询即时库的条件) | 20 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `TM_ECC_INVENTORY` — TM_ECC_INVENTORY(电商库存综合查询临时表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 2 | FSTOCKID | 仓库内码 | int | - | ✓ |  |
| 3 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 4 | FMATMASTERID | 物料MASTERID | varchar(36) | 36 | ✓ |  |
| 5 | FAUXPROPID | 辅助属性内码 | int | - | ✓ |  |
| 6 | FBASEUNITID | 基本单位内码 | int | - | ✓ |  |
| 7 | FBASEQTY | 库存量(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 8 | FBASELOCKQTY | 锁库量(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 9 | FBASEAVBQTY | 可用量(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 10 | FBASETRANSITQTY | 在途量(基本单位) | decimal(23,10) | 23 | ✓ |  |

### 2. `TM_ECC_LOCKSTK` — TM_ECC_LOCKSTK(锁库条件临时表)

- 字段 **40** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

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

### 3. `TM_ECC_UPLOADINVENOTY1` — TM_ECC_UPLOADINVENOTY1(商品库存上传临时表1)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 商品主键 | int | - | ✓ | PK |
| 2 | FENTRYID | 商品分录主键 | int | - | ✓ | PK |
| 3 | FNETSHOPID | 网店主键 | int | - | ✓ |  |
| 4 | FNUMIID | 商品数字ID | varchar(80) | 80 | ✓ |  |
| 5 | FGOODSKUID | 商品SKU数字ID | varchar(80) | 80 | ✓ |  |
| 6 | FMATMASTERID | 物料MASTER主键 | int | - | ✓ |  |
| 7 | FMATERIALID | 物料主键 | int | - | ✓ |  |
| 8 | FAUXPROPID | 辅助属性主键 | int | - | ✓ |  |
| 9 | FSUITEID | 套件主键 | int | - | ✓ |  |
| 10 | FUNITID | 计量单位主键 | int | - | ✓ |  |
| 11 | FAVBQTY | 可用库存数量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FBASEUNITID | 基本计量单位主键 | int | - | ✓ |  |
| 13 | FBASEAVBQTY | 可用库存数量(可用库存数量) | decimal(23,10) | 23 | ✓ |  |

### 4. `TM_ECC_UPLOADINVENOTY2` — TM_ECC_UPLOADINVENOTY2(商品库存上传临时表2)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATMASTERID | 物料MASTER主键 | int | - | ✓ |  |
| 2 | FAUXPROPID | 辅助属性主键 | int | - | ✓ |  |
| 3 | FSTOCKORGID | 库存组织主键 | int | - | ✓ |  |
| 4 | FSTOCKID | 仓库主键 | int | - | ✓ |  |
| 5 | FBASEUNITID | 基本计量单位主键 | int | - | ✓ |  |
| 6 | FBASEAVBQTY | 可用库存数量(可用库存数量) | decimal(23,10) | 23 | ✓ |  |

### 5. `TM_STD_QUERYLOCKCOND` — TM_STD_QUERYLOCKCOND(查询即时库的条件)

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 2 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 3 | FSTOCKPLACEID | 仓位 | int | - | ✓ |  |
| 4 | FMATMASTERID | 物料分配内码 | int | - | ✓ |  |
| 5 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 6 | FUNITID | 计量单位 | int | - | ✓ |  |
| 7 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 8 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 9 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FBASEQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FKEEPERID | 保管者ID | int | - | ✓ |  |
| 12 | FOWNERID | 货主ID | int | - | ✓ |  |
| 13 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 | ✓ |  |
| 14 | FKEEPERTYPEID | 保管理者类型 | varchar(36) | 36 | ✓ |  |
| 15 | FLOT | 批号 | int | - | ✓ |  |
| 16 | FBOMID | BOM | int | - | ✓ |  |
| 17 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 | ✓ |  |
| 18 | FPROJECTNO | 项目编号 | nvarchar(100) | 100 | ✓ |  |
| 19 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 20 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |

## 三、本模块外键清单

_本模块无外键记录（TM_ 中间层或仅由应用维护关联）。_
