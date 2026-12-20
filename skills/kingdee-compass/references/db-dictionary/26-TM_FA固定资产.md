# 分类 26：TM_FA固定资产

> 表数 **16** ｜ 字段总数 **268** ｜ 本模块外键 **0** ｜ 索引：`00-总览与索引.md`
> 定位：固定资产临时/中间表层

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `TM_FA_ASSERTDEPR` | TM_FA_ASSERTDEPR(固定资产计提折旧计算临时表) | 53 | 0 | 0 | 0 |
| 2 | `TM_FA_ASSERTDEPRDETAIL` | TM_FA_ASSERTDEPRDETAIL(固定资产计提折旧子分录临时表) | 12 | 0 | 0 | 0 |
| 3 | `TM_FA_ASSERTDEPRENTRMUL` | TM_FA_ASSERTDEPRENTRMUL(固定资产计提折旧明细多语言临时表) | 4 | 0 | 0 | 0 |
| 4 | `TM_FA_ASSERTDEPRENTRY` | TM_FA_ASSERTDEPRENTRY(固定资产计提折旧明细临时表) | 37 | 0 | 0 | 0 |
| 5 | `TM_FA_ASSETANDALTERID` | TM_FA_ASSETANDALTERID(卡片ID临时表) | 2 | 0 | 0 | 0 |
| 6 | `TM_FA_AcctDeprException` | TM_FA_AcctDeprException(固定资产折旧异常临时表) | 12 | 0 | 0 | 0 |
| 7 | `TM_FA_AcctPolicy` | TM_FA_AcctPolicy(固定资产会计政策分组表) | 5 | 0 | 0 | 0 |
| 8 | `TM_FA_AssetOrgAndProlicy` | TM_FA_AssetOrgAndProlicy(计提折旧所属组织会计政策临时表) | 2 | 0 | 0 | 0 |
| 9 | `TM_FA_AssetSystemProfile` | TM_FA_AssetSystemProfile(计提折旧系统参数临时表) | 4 | 0 | 0 | 0 |
| 10 | `TM_FA_BALANCETEMPTABLE` | TM_FA_BALANCETEMPTABLE(固定资产余额结帐计算临时表) | 46 | 0 | 0 | 0 |
| 11 | `TM_FA_CARDPOLICY` | TM_FA_CARDPOLICY(卡片会计政策临时表) | 4 | 0 | 0 | 0 |
| 12 | `TM_FA_CardCheckTable` | TM_FA_CardCheckTable(固定资产卡片检查临时表) | 27 | 0 | 0 | 0 |
| 13 | `TM_FA_DEPRADJUSTENTRY` | TM_FA_DEPRADJUSTENTRY(固定资产折旧调整明细临时表) | 31 | 0 | 0 | 0 |
| 14 | `TM_FA_DEPRADJUSTPERIOD` | TM_FA_DEPRADJUSTPERIOD(固定资产折旧调整期间临时表) | 4 | 0 | 0 | 0 |
| 15 | `TM_FA_PloicyTempTable` | TM_FA_PloicyTempTable(固定资产会计政策临时表) | 12 | 0 | 0 | 0 |
| 16 | `TM_FA_PreOneAlterCardDate` | TM_FA_PreOneAlterCardDate(固定资产卡片变动数据临时表) | 13 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `TM_FA_ASSERTDEPR` — TM_FA_ASSERTDEPR(固定资产计提折旧计算临时表)

- 字段 **53** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FNUMBER | 卡片编码 | varchar(80) | 80 | ✓ |  |
| 2 | FOWNERORGID | 货主组织ID | int | - | ✓ |  |
| 3 | FASSETTYPEID | 资产类别 | int | - | ✓ |  |
| 4 | FASSETID | 固定资产内码 | int | - | ✓ |  |
| 5 | FALTERID | 卡片变动内码 | int | - | ✓ |  |
| 6 | FYEAR | 变动年度 | int | - | ✓ |  |
| 7 | FPERIOD | 变动期间 | int | - | ✓ |  |
| 8 | FDEPRREMAIN | 固定资产折旧余额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FSHOULDDEPR | 本期应提折旧额备份 | decimal(23,10) | 23 | ✓ |  |
| 10 | FDEPR | 本期计提折旧额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDEPRRATE | 本期计提折旧率 | decimal(23,10) | 23 | ✓ |  |
| 12 | ISLASTPERIOD | 是否最后一期 | char(1) | 1 |  |  |
| 13 | FCLEARDEPRPOLICY | 新增、清理折旧政策 | char(1) | 1 | ✓ |  |
| 14 | FISAFFECTDEPR | 变动当期即影响折旧 | char(1) | 1 | ✓ |  |
| 15 | FASSETCURSTATUS | 卡片当前状态 | char(1) | 1 | ✓ |  |
| 16 | FQUANTITY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 17 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 18 | FCURRENTYEAR | 当前年度 | int | - |  |  |
| 19 | FCURRENTPERIOD | 当前期间 | int | - |  |  |
| 20 | FORGVAL | 资产原值 | decimal(23,10) | 23 | ✓ |  |
| 21 | FACCUMDEVALUE | 累计减值准备 | decimal(23,10) | 23 | ✓ |  |
| 22 | FACCUMDEPR | 累计折旧额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FPREACCUMDEPR | 上一期累计折旧额 | decimal(23,10) | 23 |  |  |
| 24 | FRESIDUALVALUE | 预计残值 | decimal(23,10) | 23 | ✓ |  |
| 25 | FLIFEPERIODS | 预计使用期间 | int | - |  |  |
| 26 | FDEPRPERIODS | 累计折旧期间 | int | - |  |  |
| 27 | FISCAL | 是否计算 | int | - |  |  |
| 28 | FDEPROPTION | 折旧依据 | char(1) | 1 |  |  |
| 29 | FISMODIFYDEPRFAC | 是否采用动态折旧方法 | char(1) | 1 |  |  |
| 30 | FISDEPRFACTORYMODIFY | 是否折旧要素变动 | char(1) | 1 |  |  |
| 31 | FDEPRMETHOD | 折旧方法 | int | - |  |  |
| 32 | FPERIODCOUNT | 会计日历期间数 | int | - |  |  |
| 33 | FREMAINYEAR | 剩余使用年限 | decimal(23,10) | 23 |  |  |
| 34 | FLIFEYEAR | 预计使用期间比例 | decimal(23,10) | 23 |  |  |
| 35 | FISLASTTWOYEAR | 是否最近两年 | char(1) | 1 |  |  |
| 36 | FERRORDESCRIPTION | 错误描述 | nvarchar(200) | 200 |  |  |
| 37 | FFORMULACONTENT | 公式内容 | nvarchar(400) | 400 |  |  |
| 38 | FDOCUMENTSTATUS | 折旧调整单状态 | nvarchar(255) | 255 |  |  |
| 39 | FYTDDEPRPERIOD | 年初折旧期间 | decimal(23,10) | 23 |  |  |
| 40 | FISNEXTFIRSTPERIOD | 是否新折旧年度第一期 | char(1) | 1 |  |  |
| 41 | FAmountDigits | 币别金额精度 | int | - | ✓ |  |
| 42 | FIsCurrPeriodAdd | 是否当期新增 | char(1) | 1 |  |  |
| 43 | FIsCumputAlter | 是否计算修改 | char(1) | 1 |  |  |
| 44 | FPredictWorkLoad | 预计工作总量 | decimal(23,10) | 23 | ✓ |  |
| 45 | FTotalWorkLoad | 历史已折旧工作量 | decimal(23,10) | 23 | ✓ |  |
| 46 | FPeriodWorkLoad | 本期工作量 | decimal(23,10) | 23 | ✓ |  |
| 47 | FWorkLoadUnitID | 工作量单位 | int | - |  |  |
| 48 | FDeprWorkLoad | 已折旧工作量 | decimal(23,10) | 23 |  |  |
| 49 | FYearPeriod | 年期 | int | - |  |  |
| 50 | FONETIMEDEPR | 一次性折旧额 | decimal(23,10) | 23 | ✓ |  |
| 51 | FISDEPRONETIME | 税法允许一次性折旧 | char(1) | 1 | ✓ |  |
| 52 | FPREDEPR | 上期折旧额 | decimal(23,10) | 23 | ✓ |  |
| 53 | FISINIT | 初始化卡片 | char(1) | 1 | ✓ |  |

### 2. `TM_FA_ASSERTDEPRDETAIL` — TM_FA_ASSERTDEPRDETAIL(固定资产计提折旧子分录临时表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailID | 子分录内码 | int | - | ✓ |  |
| 2 | FTempEntryID | 临时分录ID | int | - | ✓ |  |
| 3 | FAlterID | 卡片变动内码 | int | - | ✓ |  |
| 4 | FUseDeptID | 使用部门 | int | - | ✓ |  |
| 5 | FUserID | 使用人 | int | - | ✓ |  |
| 6 | FAllocRatio | 分配比例 | decimal(23,10) | 23 | ✓ |  |
| 7 | FCostItemID | 成本项目 | int | - | ✓ |  |
| 8 | FTempDetailID | 临时子分录内码 | int | - | ✓ |  |
| 9 | FAssetNO | 实物资产编码 | varchar(80) | 80 | ✓ |  |
| 10 | FDEPR | 本期计提折旧额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FMquantity | 数量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FALLOCATEID | 分配分录ID | int | - | ✓ |  |

### 3. `TM_FA_ASSERTDEPRENTRMUL` — TM_FA_ASSERTDEPRENTRMUL(固定资产计提折旧明细多语言临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主健 | int | - | ✓ |  |
| 2 | FTempEntryID | 临时分录号 | int | - | ✓ |  |
| 3 | FFORMULACONTENT | 公式内容 | nvarchar(255) | 255 |  |  |
| 4 | FTempPKID | 临时主健 | int | - | ✓ |  |

### 4. `TM_FA_ASSERTDEPRENTRY` — TM_FA_ASSERTDEPRENTRY(固定资产计提折旧明细临时表)

- 字段 **37** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录内码 | int | - | ✓ |  |
| 2 | FID | 资产盘点表内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FOWNERORGID | 货主组织ID | int | - | ✓ |  |
| 5 | FASSETTYPEID | 资产类别 | int | - | ✓ |  |
| 6 | FALTERID | 卡片变动内码 | int | - | ✓ |  |
| 7 | FYEAR | 变动年度 | int | - | ✓ |  |
| 8 | FPERIOD | 变动期间 | int | - | ✓ |  |
| 9 | FDEPRREMAIN | 固定资产折旧余额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FSHOULDDEPR | 本期应提折旧额备份 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDEPR | 本期计提折旧额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FDEPRRATE | 本期计提折旧率 | decimal(23,10) | 23 | ✓ |  |
| 13 | FTempEntryID | 临时分录内码 | int | - | ✓ |  |
| 14 | FDisposeDepr | 处置单本期折旧额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FMANUALDEPR | 手工调整折旧额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FCardDepr | 本期卡片部分的折旧额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FCLEARDEPRPOLICY | 新增、清理折旧政策 | char(1) | 1 | ✓ |  |
| 18 | FASSETCURSTATUS | 卡片当前状态 | char(1) | 1 | ✓ |  |
| 19 | FMQuantity | 数量 | decimal(23,10) | 23 | ✓ |  |
| 20 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 21 | FCURRENTYEAR | 当前年度 | int | - |  |  |
| 22 | FCURRENTPERIOD | 当前期间 | int | - |  |  |
| 23 | FORGVAL | 资产原值 | decimal(23,10) | 23 | ✓ |  |
| 24 | FACCUMDEVALUE | 累计减值准备 | decimal(23,10) | 23 | ✓ |  |
| 25 | FACCUMDEPR | 累计折旧额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FRESIDUALVALUE | 预计残值 | decimal(23,10) | 23 | ✓ |  |
| 27 | FLIFEPERIODS | 预计使用期间 | int | - |  |  |
| 28 | FDEPRPERIODS | 累计折旧期间 | int | - |  |  |
| 29 | FDEPRMETHOD | 折旧方法 | int | - |  |  |
| 30 | FPERIODCOUNT | 会计日历期间数 | int | - |  |  |
| 31 | FREMAINYEAR | 剩余使用年限 | decimal(23,10) | 23 |  |  |
| 32 | FLIFEYEAR | 预计使用期间比例 | decimal(23,10) | 23 |  |  |
| 33 | FFORMULACONTENT | 公式内容 | nvarchar(400) | 400 |  |  |
| 34 | FPredictWorkLoad | 预计工作总量 | decimal(23,10) | 23 | ✓ |  |
| 35 | FPeriodWorkLoad | 本期工作量 | decimal(23,10) | 23 | ✓ |  |
| 36 | FWorkLoadUnitID | 工作量单位 | int | - |  |  |
| 37 | FDeprWorkLoad | 已折旧工作量 | decimal(23,10) | 23 |  |  |

### 5. `TM_FA_ASSETANDALTERID` — TM_FA_ASSETANDALTERID(卡片ID临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FASSETID | 卡片内码 | int | - | ✓ |  |
| 2 | FALTERID | 卡片变动内码 | int | - | ✓ |  |

### 6. `TM_FA_AcctDeprException` — TM_FA_AcctDeprException(固定资产折旧异常临时表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FOwnerOrgID | 货主组织ID | int | - | ✓ |  |
| 3 | FACCTPOLICYID | 会计政策ID | int | - | ✓ |  |
| 4 | FYearPeriod | 当前年期 | varchar(80) | 80 |  |  |
| 5 | FAssetTypeID | 资产类别 | int | - | ✓ |  |
| 6 | FAlterID | 卡片变动内码 | int | - | ✓ |  |
| 7 | FNumber | 卡片编码 | nvarchar(80) | 80 | ✓ |  |
| 8 | FErrorDescription | 异常原因 | nvarchar(255) | 255 |  |  |
| 9 | FCurrentYear | 年度 | int | - | ✓ |  |
| 10 | FCurrentPeriod | 期间 | int | - | ✓ |  |
| 11 | FTempid | 临时编号 | int | - |  |  |
| 12 | FBillno | 表单号 | varchar(255) | 255 |  |  |

### 7. `TM_FA_AcctPolicy` — TM_FA_AcctPolicy(固定资产会计政策分组表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSeq | 顺序号 | bigint | - | ✓ |  |
| 2 | FOwnerOrgID | 货主组织ID | int | - | ✓ |  |
| 3 | FAcctPolicyID | 会计政策ID | int | - | ✓ |  |
| 4 | fperiod | 当期期间 | int | - | ✓ |  |
| 5 | FYear | 当期年度 | int | - | ✓ |  |

### 8. `TM_FA_AssetOrgAndProlicy` — TM_FA_AssetOrgAndProlicy(计提折旧所属组织会计政策临时表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FOWNERORGID | 货主组织ID | int | - |  |  |
| 2 | FACCTPOLICYID | 会计政策 | int | - |  |  |

### 9. `TM_FA_AssetSystemProfile` — TM_FA_AssetSystemProfile(计提折旧系统参数临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FOrgId | 货主组织ID | int | - | ✓ |  |
| 2 | Facctpolicyid | 会计政策 | int | - | ✓ |  |
| 3 | FCurrentYear | 当前年度 | int | - | ✓ |  |
| 4 | FCurrentPeriod | 当前期间 | int | - | ✓ |  |

### 10. `TM_FA_BALANCETEMPTABLE` — TM_FA_BALANCETEMPTABLE(固定资产余额结帐计算临时表)

- 字段 **46** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FISNEWREC | 是否最新期间 | char(1) | 1 | ✓ |  |
| 2 | FID | 内码 | int | - | ✓ | PK |
| 3 | FASSETID | 固定资产内码 | int | - | ✓ |  |
| 4 | FACCTPOLICYID | 会计政策ID | int | - | ✓ |  |
| 5 | FOWNERORGID | 货主组织ID | int | - | ✓ |  |
| 6 | FYEAR | 当期年度 | int | - | ✓ |  |
| 7 | FPERIOD | 当期期间 | int | - | ✓ |  |
| 8 | FORGVALP | 期初原值 | decimal(23,10) | 23 | ✓ |  |
| 9 | FORGVALINC | 原值调增 | decimal(23,10) | 23 | ✓ |  |
| 10 | FORGVALDEC | 原值调减 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDECPREP | 期初减值准备 | decimal(23,10) | 23 | ✓ |  |
| 12 | FDECPREINC | 减值准备调增 | decimal(23,10) | 23 | ✓ |  |
| 13 | FDECPREDEC | 减值准备调减 | decimal(23,10) | 23 | ✓ |  |
| 14 | FYTDORGVALINC | 本年原值累计调增 | decimal(23,10) | 23 | ✓ |  |
| 15 | FACCUMDEPRP | 期初累计折旧 | decimal(23,10) | 23 | ✓ |  |
| 16 | FACCUMDEPRINC | 累计折旧调增 | decimal(23,10) | 23 | ✓ |  |
| 17 | FACCUMDEPRDEC | 累计折旧调减 | decimal(23,10) | 23 | ✓ |  |
| 18 | FSHOULDDEPRBAK | 本期应提折旧额备份 | decimal(23,10) | 23 |  |  |
| 19 | FDEPR | 本期计提折旧额 | decimal(23,10) | 23 | ✓ |  |
| 20 | FDEPRRATE | 本期计提折旧率 | decimal(23,10) | 23 | ✓ |  |
| 21 | FDEPRPERIODS | 已提折旧期间 | int | - | ✓ |  |
| 22 | FDEPRREMAIN | 剩余未折旧额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FYTDDECPREINC | 本年减值准备调增 | decimal(23,10) | 23 | ✓ |  |
| 24 | FYTDDECPREDEC | 本年减值准备调减 | decimal(23,10) | 23 | ✓ |  |
| 25 | FYTDDEPRINC | 本年累计折旧调增 | decimal(23,10) | 23 | ✓ |  |
| 26 | FYTDDEPRDEC | 本年累计折旧调减 | decimal(23,10) | 23 | ✓ |  |
| 27 | FSHOULDDEPR | 本期应提折旧额 | decimal(23,10) | 23 | ✓ |  |
| 28 | FYTDORGVALDEC | 本年原值累计调减 | decimal(23,10) | 23 | ✓ |  |
| 29 | FLASTALTDATE | 最后一次变动日期 | datetime | - |  |  |
| 30 | FASSETCURSTATUS | 卡片当前状态 | char(1) | 1 | ✓ |  |
| 31 | FYTDDEPRPERIOD | 年初折旧期间 | decimal(23,10) | 23 |  |  |
| 32 | FISNEXTFIRSTPERIOD | 是否新折旧年度第一期 | char(1) | 1 |  |  |
| 33 | FMAINID | 表头ID | int | - |  |  |
| 34 | FCURYEARDEPR | 本年累计折旧 | decimal(23,10) | 23 | ✓ |  |
| 35 | FCUROPERATION | 当前业务操作 | char(1) | 1 |  |  |
| 36 | FCUROPERATIONBILLNO | 当前业务操作单据编号 | nvarchar(80) | 80 |  |  |
| 37 | FDEPRWORKLOAD | 已折旧工作量 | decimal(23,10) | 23 | ✓ |  |
| 38 | FResidualvalue | 预计残值 | decimal(23,10) | 23 |  |  |
| 39 | FSeq | 顺序号 | bigint | - |  |  |
| 40 | FCurrentYear | 当前年度 | int | - |  |  |
| 41 | FCurrentPeriod | 当前期间 | int | - |  |  |
| 42 | FNextYear | 下一期年度 | int | - |  |  |
| 43 | FNextPeriod | 下一期期间 | int | - |  |  |
| 44 | FLastYear | 结束年 | int | - |  |  |
| 45 | FLastPeriod | 结束期 | int | - |  |  |
| 46 | FIsCurrClear | 是否本期部分清理的资产 | int | - | ✓ |  |

### 11. `TM_FA_CARDPOLICY` — TM_FA_CARDPOLICY(卡片会计政策临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FOWNERORGID | 货主组织 | int | - | ✓ |  |
| 2 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 3 | FASSETID | 卡片内码 | int | - | ✓ |  |
| 4 | FALTERID | 卡片变动内码 | int | - | ✓ |  |

### 12. `TM_FA_CardCheckTable` — TM_FA_CardCheckTable(固定资产卡片检查临时表)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FOwnerOrgId | 货主组织 | int | - | ✓ |  |
| 2 | Falterid | 卡片变动内码 | int | - | ✓ |  |
| 3 | FAssetID | 卡片内码 | int | - | ✓ |  |
| 4 | FNumber | 卡片编码 | nvarchar(80) | 80 |  |  |
| 5 | FIsNewRec | 是否最新变动 | char(1) | 1 |  |  |
| 6 | FAssetCurStatus | 卡片当前状态 | char(1) | 1 |  |  |
| 7 | FSource | 卡片来源 | char(1) | 1 |  |  |
| 8 | FDocumentStatus | 数据状态 | char(1) | 1 |  |  |
| 9 | Facctpolicyid | 会计政策 | int | - |  |  |
| 10 | FAcctPolicyName | 会计政策名称 | nvarchar(200) | 200 |  |  |
| 11 | FAcctDate | 入账日期 | datetime | - |  |  |
| 12 | FYear | 变动年度 | int | - |  |  |
| 13 | FPeriod | 变动期间 | int | - |  |  |
| 14 | FCurYear | 固定资产余额当期年度 | int | - |  |  |
| 15 | FCurPeriod | 固定资产余额当期期间 | int | - |  |  |
| 16 | FAcctStatus | 结过账状态 | char(1) | 1 |  |  |
| 17 | FIsDisposed | 资产是否处置 | char(1) | 1 |  |  |
| 18 | FDisposeBillNO | 资产处置单号 | varchar(80) | 80 |  |  |
| 19 | FIsChanged | 资产是否变更 | char(1) | 1 |  |  |
| 20 | FChangeBillNO | 资产变更单号 | varchar(80) | 80 |  |  |
| 21 | FIsBatChanged | 资产是否批次变更 | char(1) | 1 |  |  |
| 22 | FIsDelivery | 资产是否调出 | char(1) | 1 |  |  |
| 23 | FDeliveryBillNO | 资产调出单号 | varchar(80) | 80 |  |  |
| 24 | FIsInvent | 是否盘点 | char(1) | 1 |  |  |
| 25 | FInventBillNO | 资产盘点单号 | varchar(80) | 80 |  |  |
| 26 | FIsDeprAdjust | 是否折旧调整 | char(1) | 1 |  |  |
| 27 | FDeprAdjustBillNO | 折旧调整单号 | varchar(80) | 80 |  |  |

### 13. `TM_FA_DEPRADJUSTENTRY` — TM_FA_DEPRADJUSTENTRY(固定资产折旧调整明细临时表)

- 字段 **31** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 2 | FYear | 年度 | int | - | ✓ |  |
| 3 | FPERIOD | 期间 | int | - | ✓ |  |
| 4 | FENTRYID | 内码 | int | - | ✓ | PK |
| 5 | FID | 折旧调整内码 | int | - | ✓ | PK |
| 6 | FAssetTypeID | 资产类别 | int | - | ✓ |  |
| 7 | FCardDepr | 本期卡片部分的折旧额 | decimal(23,10) | 23 |  |  |
| 8 | FDepr | 本期折旧额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FShouldDepr | 本期应提折旧额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FDeprRemain | 未计提折旧 | decimal(23,10) | 23 | ✓ |  |
| 11 | FSEQ | 行号 | int | - |  |  |
| 12 | FOrgVal | 资产原值 | decimal(23,10) | 23 |  |  |
| 13 | FResidualvalue | 预计净残值 | decimal(23,10) | 23 |  |  |
| 14 | FLifePeriods | 预计使用期间数 | int | - |  |  |
| 15 | FAccumDepr | 累计折旧 | decimal(23,10) | 23 |  |  |
| 16 | FAccumDevalue | 减值准备 | decimal(23,10) | 23 |  |  |
| 17 | FDeprPeriods | 已折旧期间数 | int | - |  |  |
| 18 | FPeriodcount | 年度会计期间数 | int | - |  |  |
| 19 | FRemainYear | 剩余使用年限 | decimal(23,10) | 23 |  |  |
| 20 | FLifeYear | 预计使用年限 | decimal(23,10) | 23 |  |  |
| 21 | FDeprRate | 折旧率 | decimal(23,10) | 23 |  |  |
| 22 | FOwnerOrgID | 货主组织 | int | - |  |  |
| 23 | FMQuantity | 卡片数量 | decimal(23,10) | 23 |  |  |
| 24 | FAssetCurStatus | 卡片最新状态 | char(1) | 1 |  |  |
| 25 | FDisposeDepr | 处置单本期折旧额 | decimal(23,10) | 23 |  |  |
| 26 | FAlterID | 卡片变动内码 | int | - |  |  |
| 27 | FWorkLoadUnitID | 工作量单位 | int | - |  |  |
| 28 | FPredictWorkLoad | 预计工作总量 | decimal(23,10) | 23 |  |  |
| 29 | FDeprWorkLoad | 已折旧工作量 | decimal(23,10) | 23 |  |  |
| 30 | FDeprMethod | 折旧方法 | int | - |  |  |
| 31 | FPeriodWorkLoad | 本期折旧工作量 | decimal(23,10) | 23 |  |  |

### 14. `TM_FA_DEPRADJUSTPERIOD` — TM_FA_DEPRADJUSTPERIOD(固定资产折旧调整期间临时表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FOWNERORGID | 货主组织ID | int | - | ✓ |  |
| 2 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 3 | FCurrentYear | 当前年度 | int | - | ✓ |  |
| 4 | FCurrentPeriod | 当前期间 | int | - | ✓ |  |

### 15. `TM_FA_PloicyTempTable` — TM_FA_PloicyTempTable(固定资产会计政策临时表)

- 字段 **12** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FOwnerOrgId | 货主组织ID | int | - | ✓ |  |
| 2 | FAcctPolicyId | 会计政策ID | int | - | ✓ |  |
| 3 | FLastYear | 结束年 | int | - |  |  |
| 4 | FNextPeriod | 下一期期间 | int | - |  |  |
| 5 | FNextYear | 下一期年度 | int | - |  |  |
| 6 | FCurrentPeriod | 当前期间 | int | - |  |  |
| 7 | FCurrentYear | 当前年度 | int | - |  |  |
| 8 | FLastPeriod | 结束期 | int | - |  |  |
| 9 | FStartYear | 开始年 | int | - |  |  |
| 10 | FStartPeriod | 开始期 | int | - |  |  |
| 11 | FStartDate | 当前期的开始日期 | datetime | - |  |  |
| 12 | FEndDate | 当前期的结束日期 | datetime | - |  |  |

### 16. `TM_FA_PreOneAlterCardDate` — TM_FA_PreOneAlterCardDate(固定资产卡片变动数据临时表)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAssetID | 固定资产内码 | int | - | ✓ |  |
| 2 | FAlterID | 卡片变动内码 | int | - | ✓ |  |
| 3 | FOrgVal | 资产原值 | decimal(23,10) | 23 | ✓ |  |
| 4 | FAccumDevalue | 累计减值准备 | decimal(23,10) | 23 | ✓ |  |
| 5 | FAccumDepr | 累计折旧额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FResidualvalue | 预计残值 | decimal(23,10) | 23 | ✓ |  |
| 7 | FDeprMethod | 折旧方法 | varchar(20) | 20 | ✓ |  |
| 8 | FLifePeriods | 预计使用期间 | int | - | ✓ |  |
| 9 | FDeprPeriods | 累计折旧期间 | int | - | ✓ |  |
| 10 | FACCTPOLICYID | 会计政策 | int | - | ✓ |  |
| 11 | FISMODIFYDeprfac | 是否采用动态折旧方法 | char(1) | 1 | ✓ |  |
| 12 | FIsDeprFactoryModify | 是否折旧要素变动 | char(1) | 1 | ✓ |  |
| 13 | FQuantity | 数量 | decimal(19,6) | 19 | ✓ |  |

## 三、本模块外键清单

_本模块无外键记录（TM_ 中间层或仅由应用维护关联）。_
