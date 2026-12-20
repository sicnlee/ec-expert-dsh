# 分类 28：TM_SCO供应链协同

> 表数 **15** ｜ 字段总数 **180** ｜ 本模块外键 **0** ｜ 索引：`00-总览与索引.md`
> 定位：供应链协同临时/中间表层

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `TM_DRP_INVENTORYINFOBYMAT` | TM_DRP_INVENTORYINFOBYMAT(配货的相关库存信息临时表) | 11 | 0 | 0 | 0 |
| 2 | `TM_DRP_MATERIALAUXP` | TM_DRP_MATERIALAUXP(物料辅助属性临时表) | 2 | 0 | 0 | 0 |
| 3 | `TM_RPM_COUNTDATA` | TM_RPM_COUNTDATA(返利计算之返利计算临时表) | 23 | 0 | 0 | 0 |
| 4 | `TM_RPM_CUSTOMER` | TM_RPM_CUSTOMER(客户临时表) | 4 | 0 | 0 | 0 |
| 5 | `TM_RPM_GROUP` | TM_RPM_GROUP(物料客户组临时表) | 3 | 0 | 0 | 0 |
| 6 | `TM_RPM_MATERIAL` | TM_RPM_MATERIAL(物料临时表) | 7 | 0 | 0 | 0 |
| 7 | `TM_RPM_RPRESULT` | TM_RPM_RPRESULT(返利计算结果) | 14 | 0 | 0 | 0 |
| 8 | `TM_RPM_SALEDATA` | TM_RPM_SALEDATA(返利计算之销售数据统计结果临时表) | 26 | 0 | 0 | 0 |
| 9 | `TM_SPM_GROUPTEMPTABLE` | TM_SPM_GROUPTEMPTABLE(累计促销统计用的分组临时表) | 2 | 0 | 0 | 0 |
| 10 | `TM_SPM_INTERMEDIATERESULT` | TM_SPM_INTERMEDIATERESULT(促销匹配中间结果临时表) | 14 | 0 | 0 | 0 |
| 11 | `TM_SPM_MATCHCONDITION` | TM_SPM_MATCHCONDITION(促销匹配条件临时表) | 21 | 0 | 0 | 0 |
| 12 | `TM_SPM_MATCHGROUPCONDITION` | TM_SPM_MATCHGROUPCONDITION(促销匹配条件分组临时表) | 4 | 0 | 0 | 0 |
| 13 | `TM_SPM_MATCHPRESENTCONDITION` | TM_SPM_MATCHPRESENTCONDITION(促销匹配条件临时表，用于保存赠品记录) | 11 | 0 | 0 | 0 |
| 14 | `TM_SPM_PARAMTEMPTABLE` | TM_SPM_PARAMTEMPTABLE(累计促销使用的参数临时表) | 3 | 0 | 0 | 0 |
| 15 | `TM_SPM_PROMOTIONCOUNT` | TM_SPM_PROMOTIONCOUNT(累计促销统计表) | 35 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `TM_DRP_INVENTORYINFOBYMAT` — TM_DRP_INVENTORYINFOBYMAT(配货的相关库存信息临时表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料内码 | int | - |  |  |
| 2 | FAUXPROPID | 辅助属性 | int | - |  |  |
| 3 | FSTOCKORGID | 库存组织内码 | int | - |  |  |
| 4 | FSTOCKID | 仓库内码 | int | - |  |  |
| 5 | FSTOCKLOCID | 库位内码 | int | - |  |  |
| 6 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 |  |  |
| 7 | FOWNERID | 货主 | int | - |  |  |
| 8 | FBASEUNITID | 基本计量单位 | int | - |  |  |
| 9 | FSTOREUNITID | 库存主单位 | int | - |  |  |
| 10 | FBASEQTY | 库存基本数量 | decimal(28,10) | 28 |  |  |
| 11 | FSTOREQTY | 库存数量 | decimal(28,10) | 28 |  |  |

### 2. `TM_DRP_MATERIALAUXP` — TM_DRP_MATERIALAUXP(物料辅助属性临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料 | int | - |  |  |
| 2 | FAUXPROPID | 辅助属性 | int | - |  |  |

### 3. `TM_RPM_COUNTDATA` — TM_RPM_COUNTDATA(返利计算之返利计算临时表)

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 2 | FRPPOLICYID | 返利政策 | int | - | ✓ |  |
| 3 | FGROUPNUMBER | 组号 | int | - | ✓ |  |
| 4 | FRPCYCLEID | 返利周期 | int | - | ✓ |  |
| 5 | FCUSTTYPEID | 返利对象类型 | varchar(36) | 36 | ✓ |  |
| 6 | FCUSTOMERID | 返利对象 | int | - | ✓ |  |
| 7 | FBASEPURCHASEQTY | 购买基本数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FPURCHASEAMOUNT | 购买金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FBASETARGETQTY | 指标基本数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FTARGETAMOUNT | 指标金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FTARGETRATE | 指标完成率 | decimal(19,6) | 19 | ✓ |  |
| 12 | FBASEACTUALQTY | 实际销售基本数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FACTUALAMOUNT | 实际销售金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FMATERIALID | 物料 | int | - | ✓ |  |
| 15 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 16 | FASSISTPROPERTYID | 辅助属性 | int | - | ✓ |  |
| 17 | FISPRESENT | 是否赠品 | varchar(20) | 20 | ✓ |  |
| 18 | FMATERIALGROUPID | 物料分类 | int | - | ✓ |  |
| 19 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 20 | FGROUPFLAG | 累进组标识 | nvarchar(150) | 150 | ✓ |  |
| 21 | FUNITID | 计量单位 | int | - | ✓ |  |
| 22 | FCALCRPBASEQTY | 参与返利基本数量 | decimal(23,10) | 23 | ✓ |  |
| 23 | FCALCRPAMOUNT | 参与返利销售金额 | decimal(23,10) | 23 | ✓ |  |

### 4. `TM_RPM_CUSTOMER` — TM_RPM_CUSTOMER(客户临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCUSTOMERTYPEID | 客户分类 | varchar(36) | 36 | ✓ |  |
| 2 | FCUSTOMERID | 客户 | int | - | ✓ |  |
| 3 | FCUSTMASTERID | 客户内码 | int | - | ✓ |  |
| 4 | FUSEORGID | 使用组织 | int | - | ✓ |  |

### 5. `TM_RPM_GROUP` — TM_RPM_GROUP(物料客户组临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGROUPTYPE | 分组类型 | char(1) | 1 | ✓ |  |
| 2 | FGROUPID | 分组ＩＤ | int | - | ✓ |  |
| 3 | FPARENTGROUPID | 上级分组ＩＤ | int | - | ✓ |  |

### 6. `TM_RPM_MATERIAL` — TM_RPM_MATERIAL(物料临时表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 2 | FMATERIALGROUPID | 物料分类 | int | - | ✓ |  |
| 3 | FMATERIALID | 物料 | int | - | ✓ |  |
| 4 | FMATMASTERID | 物料内码 | int | - | ✓ |  |
| 5 | FUNITID | 计量单位 | int | - | ✓ |  |
| 6 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 7 | FASSISTPROPERTYID | 辅助属性 | int | - | ✓ |  |

### 7. `TM_RPM_RPRESULT` — TM_RPM_RPRESULT(返利计算结果)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 2 | FRPPOLICYID | 返利政策 | int | - | ✓ |  |
| 3 | FGROUPNUMBER | 组号 | int | - | ✓ |  |
| 4 | FRPCYCLEID | 返利周期 | int | - | ✓ |  |
| 5 | FCUSTTYPEID | 返利对象类型 | varchar(36) | 36 | ✓ |  |
| 6 | FCUSTOMERID | 返利对象 | int | - | ✓ |  |
| 7 | FRPAMOUNT | 返利金额 | decimal(28,10) | 28 | ✓ |  |
| 8 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 9 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 10 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 11 | FASSISTPROPERTYID | 辅助属性 | int | - | ✓ |  |
| 12 | FUNITID | 计量单位 | int | - | ✓ |  |
| 13 | FPRESENTQTY | 赠送数量 | decimal(28,10) | 28 | ✓ |  |
| 14 | FBASEPRESENTQTY | 基本赠送数量 | decimal(28,10) | 28 | ✓ |  |

### 8. `TM_RPM_SALEDATA` — TM_RPM_SALEDATA(返利计算之销售数据统计结果临时表)

- 字段 **26** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 2 | FRPPOLICYID | 返利政策 | int | - | ✓ |  |
| 3 | FGROUPNUMBER | 组号 | int | - | ✓ |  |
| 4 | FRPCYCLEID | 返利周期 | int | - | ✓ |  |
| 5 | FCUSTTYPEID | 返利对象类型 | varchar(36) | 36 | ✓ |  |
| 6 | FCUSTOMERID | 返利对象 | int | - | ✓ |  |
| 7 | FBASEPURCHASEQTY | 购买基本数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FPURCHASEAMOUNT | 购买金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FBASETARGETQTY | 指标基本数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FTARGETAMOUNT | 指标金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FTARGETRATE | 指标完成率 | decimal(19,6) | 19 | ✓ |  |
| 12 | FBASEACTUALQTY | 实际销售基本数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FACTUALAMOUNT | 实际销售金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 15 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 16 | FASSISTPROPERTYID | 辅助属性 | int | - | ✓ |  |
| 17 | FISPRESENT | 是否赠品 | varchar(20) | 20 | ✓ |  |
| 18 | FMATERIALGROUPID | 物料分类 | int | - | ✓ |  |
| 19 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 20 | FUNITID | 计量单位 | int | - | ✓ |  |
| 21 | FCALCRPBASEQTY | 参与返利基本数量 | decimal(23,10) | 23 | ✓ |  |
| 22 | FCALCRPAMOUNT | 参与返利销售金额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FJUDGEMENTMODEL | 多组号执行策略 | varchar(20) | 20 | ✓ |  |
| 24 | FRPPOLICYDATE | 返利政策审核日期 | datetime | - |  |  |
| 25 | FRPPOLICYENTRYID | 返利政策分录 | int | - | ✓ |  |
| 26 | FRECORDID | 主键 | int | - | ✓ |  |

### 9. `TM_SPM_GROUPTEMPTABLE` — TM_SPM_GROUPTEMPTABLE(累计促销统计用的分组临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGroupID | 分组ID | int | - | ✓ |  |
| 2 | FChildGroupID | 下级分组ID | int | - | ✓ |  |

### 10. `TM_SPM_INTERMEDIATERESULT` — TM_SPM_INTERMEDIATERESULT(促销匹配中间结果临时表)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLID | 单据ID | int | - | ✓ |  |
| 2 | FID | 促销政策ID | int | - | ✓ | PK |
| 3 | FGROUPNUMBER | 促销政策组号 | int | - | ✓ |  |
| 4 | FCOMPOUNDMODE | 组合方式 | varchar(20) | 20 | ✓ |  |
| 5 | FISBASEUNIT | 是否基本单位 | int | - | ✓ |  |
| 6 | FISENABLE | 是否可用 | int | - | ✓ |  |
| 7 | FISSAMEMOD | 公除数是否相同 | int | - | ✓ |  |
| 8 | FQTYDIVISOR | 数量公除数 | int | - | ✓ |  |
| 9 | FAMTDIVISOR | 金额公除数 | int | - | ✓ |  |
| 10 | FMODEQTY | 数量公倍数 | decimal(23,10) | 23 | ✓ |  |
| 11 | FMODEAMOUNT | 金额公倍数 | decimal(23,10) | 23 | ✓ |  |
| 12 | FBILLQTY | 订单数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FBILLBASEQTY | 订单基本数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FBILLAMOUNT | 订单金额 | decimal(23,10) | 23 | ✓ |  |

### 11. `TM_SPM_MATCHCONDITION` — TM_SPM_MATCHCONDITION(促销匹配条件临时表)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSALEORGID | 销售组织 | int | - | ✓ |  |
| 2 | FCUSTOMERID | 客户 | int | - | ✓ |  |
| 3 | FCUSTMASTERID | 客户内码ＩＤ | int | - | ✓ |  |
| 4 | FCUSTTYPEID | 客户分类ID | varchar(36) | 36 | ✓ |  |
| 5 | FBIZDATE | 日期 | datetime | - |  |  |
| 6 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 7 | FMATERIALID | 物料 | int | - | ✓ |  |
| 8 | FMATMASTERID | 物料内码ＩＤ | int | - | ✓ |  |
| 9 | FUNITID | 计量单位 | int | - | ✓ |  |
| 10 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 11 | FATTRVALUEID | 辅助属性 | int | - | ✓ |  |
| 12 | FPURCHASEQTY | 购买数量 | decimal(28,10) | 28 | ✓ |  |
| 13 | FPURCHASEBASEQTY | 购买基本数量 | decimal(28,10) | 28 | ✓ |  |
| 14 | FPURCHASEAMOUNT | 购买金额 | decimal(28,10) | 28 | ✓ |  |
| 15 | FCOUNTPURCHASEQTY | 购买数量(用于匹配累计促销) | decimal(28,10) | 28 | ✓ |  |
| 16 | FCOUNTPURCHASEBASEQTY | 购买基本数量(用于匹配累计促销) | decimal(28,10) | 28 | ✓ |  |
| 17 | FCOUNTPURCHASEAMOUNT | 购买金额(用于匹配累计促销) | decimal(28,10) | 28 | ✓ |  |
| 18 | FBILLID | 单据ＩＤ | int | - | ✓ |  |
| 19 | FBILLENTRYID | 单据分录ＩＤ | int | - | ✓ |  |
| 20 | FISBILLDISCOUNT | 是否整单折扣 | varchar(20) | 20 | ✓ |  |
| 21 | FFORMID | 表单ID | varchar(30) | 30 | ✓ |  |

### 12. `TM_SPM_MATCHGROUPCONDITION` — TM_SPM_MATCHGROUPCONDITION(促销匹配条件分组临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGROUPTYPE | 分组类型 | char(1) | 1 | ✓ |  |
| 2 | FMATERIALID | 物料 | int | - | ✓ |  |
| 3 | FGROUPID | 分组ＩＤ | int | - | ✓ |  |
| 4 | FPARENTGROUPID | 上级分组ＩＤ | int | - | ✓ |  |

### 13. `TM_SPM_MATCHPRESENTCONDITION` — TM_SPM_MATCHPRESENTCONDITION(促销匹配条件临时表，用于保存赠品记录)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMATERIALID | 物料 | int | - | ✓ |  |
| 2 | FMATMASTERID | 物料内码ＩＤ | int | - | ✓ |  |
| 3 | FUNITID | 计量单位 | int | - | ✓ |  |
| 4 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 5 | FATTRVALUEID | 辅助属性 | int | - | ✓ |  |
| 6 | FPURCHASEQTY | 购买数量 | decimal(28,10) | 28 | ✓ |  |
| 7 | FPURCHASEBASEQTY | 购买基本数量 | decimal(28,10) | 28 | ✓ |  |
| 8 | FBILLID | 单据ＩＤ | int | - | ✓ |  |
| 9 | FBILLENTRYID | 单据分录ＩＤ | int | - | ✓ |  |
| 10 | FFORMID | 表单ID | varchar(30) | 30 | ✓ |  |
| 11 | FISREMATCH | 是否重新匹配 | char(1) | 1 | ✓ |  |

### 14. `TM_SPM_PARAMTEMPTABLE` — TM_SPM_PARAMTEMPTABLE(累计促销使用的参数临时表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSaleOrgID | 销售组织ID | int | - | ✓ |  |
| 2 | FSumDataSource | 取数来源 | varchar(30) | 30 | ✓ |  |
| 3 | FSumDataValue | 取值设置 | varchar(30) | 30 | ✓ |  |

### 15. `TM_SPM_PROMOTIONCOUNT` — TM_SPM_PROMOTIONCOUNT(累计促销统计表)

- 字段 **35** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSALEORGID | 销售组织 | int | - | ✓ |  |
| 2 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 3 | FCUSTOMERTYPEID | 客户分类 | varchar(36) | 36 | ✓ |  |
| 4 | FCUSTOMERID | 客户ID | int | - | ✓ |  |
| 5 | FCUSTMASTERID | 客户分配内码 | int | - | ✓ |  |
| 6 | FSPPOLICYID | 促销政策ID | int | - | ✓ |  |
| 7 | FSTARTTIME | 促销开始时间 | datetime | - |  |  |
| 8 | FENDTIME | 促销结束时间 | datetime | - |  |  |
| 9 | FCOUNTSTARTTIME | 初始累计开始时间 | datetime | - |  |  |
| 10 | FCOUNTENDTIME | 初始累计结束时间 | datetime | - |  |  |
| 11 | FISGIVEUP | 是否补赠 | varchar(20) | 20 | ✓ |  |
| 12 | FSALEORGENTRYID | 促销政策参与组织分录ID | int | - | ✓ |  |
| 13 | FCUSTOMERENTRYID | 促销政策参与客户分录ID | int | - | ✓ |  |
| 14 | FPOLICYENTRYID | 促销政策分录ID | int | - | ✓ |  |
| 15 | FGROUPNUMBER | 组号 | int | - | ✓ |  |
| 16 | FMATERIALGROUPID | 物料分组 | int | - | ✓ |  |
| 17 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 18 | FMATMASTERID | 物料分配内码 | int | - | ✓ |  |
| 19 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 20 | FUNITID | 计量单位 | int | - | ✓ |  |
| 21 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 22 | FBASEINITQTY | 初始累计基本数量 | decimal(23,10) | 23 | ✓ |  |
| 23 | FINITQTY | 初始累计数量 | decimal(23,10) | 23 | ✓ |  |
| 24 | FINITAMOUNT | 初始累计金额 | decimal(23,10) | 23 | ✓ |  |
| 25 | FBASESPMCOUNTQTY | 促销累计基本数量 | decimal(23,10) | 23 | ✓ |  |
| 26 | FSPMCOUNTQTY | 促销累计数量 | decimal(23,10) | 23 | ✓ |  |
| 27 | FSPMCOUNTAMOUNT | 促销累计金额 | decimal(23,10) | 23 | ✓ |  |
| 28 | FBASEPRESENTCOUNTQTY | 赠品累计赠送基本数量 | decimal(23,10) | 23 | ✓ |  |
| 29 | FPRESENTCOUNTQTY | 赠品累计赠送数量 | decimal(23,10) | 23 | ✓ |  |
| 30 | FPRESENTCOUNT | 赠品 | varchar(20) | 20 | ✓ |  |
| 31 | FQTY | 促销累计总数量 | decimal(23,10) | 23 | ✓ |  |
| 32 | FBASEQTY | 促销累计基本总数量 | decimal(23,10) | 23 | ✓ |  |
| 33 | FAMOUNT | 促销累计总金额 | decimal(23,10) | 23 | ✓ |  |
| 34 | FPROMOTIONCOUNTID | 统计表ID | int | - | ✓ |  |
| 35 | FPROMOTIONCOUNTENTRYID | 统计分录表ID | int | - | ✓ |  |

## 三、本模块外键清单

_本模块无外键记录（TM_ 中间层或仅由应用维护关联）。_
