# 分类 30：CTRL控件库

> 表数 **7** ｜ 字段总数 **46** ｜ 本模块外键 **0** ｜ 索引：`00-总览与索引.md`
> 定位：控件库

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `t_Ctrl_CtrlAttrDetail` | t_Ctrl_CtrlAttrDetail | 8 | 0 | 0 | 0 |
| 2 | `t_Ctrl_CtrlDes` | t_Ctrl_CtrlDes | 6 | 0 | 0 | 0 |
| 3 | `t_Ctrl_CtrlEvent` | t_Ctrl_CtrlEvent | 7 | 0 | 0 | 0 |
| 4 | `t_Ctrl_CtrlFunDetail` | t_Ctrl_CtrlFunDetail | 8 | 0 | 0 | 0 |
| 5 | `t_Ctrl_CtrlType` | t_Ctrl_CtrlType | 5 | 0 | 0 | 0 |
| 6 | `t_Ctrl_CtrlType_L` | t_Ctrl_CtrlType_L | 4 | 0 | 0 | 0 |
| 7 | `t_Ctrl_FunArgs` | t_Ctrl_FunArgs | 8 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `t_Ctrl_CtrlAttrDetail` — t_Ctrl_CtrlAttrDetail

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAttrDetailID | FAttrDetailID | nvarchar(150) | 150 | ✓ |  |
| 2 | FEntryID | FEntryID | nvarchar(500) | 500 |  |  |
| 3 | FATTRID | FATTRID | nvarchar(150) | 150 |  |  |
| 4 | FATTRSEQ | FATTRSEQ | int | - |  |  |
| 5 | FATTRNAME | FATTRNAME | nvarchar(1000) | 1000 |  |  |
| 6 | FATTRTYPE | FATTRTYPE | varchar(50) | 50 |  |  |
| 7 | FATTRDEFALUTVALUE | FATTRDEFALUTVALUE | varchar(1500) | 1500 |  |  |
| 8 | FATTRDES | FATTRDES | varchar(1500) | 1500 |  |  |

### 2. `t_Ctrl_CtrlDes` — t_Ctrl_CtrlDes

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | varchar(50) | 50 | ✓ |  |
| 2 | FID | FID | varchar(50) | 50 |  | PK |
| 3 | FCtrlName | FCtrlName | varchar(200) | 200 |  |  |
| 4 | FCtrlDes | FCtrlDes | varchar(2000) | 2000 |  |  |
| 5 | FCtrlSeq | FCtrlSeq | int | - |  |  |
| 6 | FCtrlPrxy | FCtrlPrxy | varchar(200) | 200 |  |  |

### 3. `t_Ctrl_CtrlEvent` — t_Ctrl_CtrlEvent

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | varchar(150) | 150 |  |  |
| 2 | FEventDetailID | FEventDetailID | varchar(150) | 150 | ✓ |  |
| 3 | FEEVENTSEQ | FEEVENTSEQ | int | - |  |  |
| 4 | FEVENTID | FEVENTID | varchar(150) | 150 |  |  |
| 5 | FEVENTNAME | FEVENTNAME | varchar(150) | 150 |  |  |
| 6 | FEVENTARGS | FEVENTARGS | varchar(1500) | 1500 |  |  |
| 7 | FEVENTDES | FEVENTDES | varchar(1500) | 1500 |  |  |

### 4. `t_Ctrl_CtrlFunDetail` — t_Ctrl_CtrlFunDetail

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | varchar(150) | 150 |  |  |
| 2 | FFunDetailId | FFunDetailId | varchar(150) | 150 | ✓ |  |
| 3 | FFUNSEQ | FFUNSEQ | int | - |  |  |
| 4 | FFUNID | FFUNID | varchar(200) | 200 |  |  |
| 5 | FFUNNAME | FFUNNAME | varchar(500) | 500 |  |  |
| 6 | FFUNRETURNVALUE | FFUNRETURNVALUE | varchar(1500) | 1500 |  |  |
| 7 | FFUNDEFAULTVALUE | FFUNDEFAULTVALUE | varchar(1500) | 1500 |  |  |
| 8 | FFUNDES | FFUNDES | varchar(1500) | 1500 |  |  |

### 5. `t_Ctrl_CtrlType` — t_Ctrl_CtrlType

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(50) | 50 | ✓ | PK |
| 2 | FNUMBER | FNUMBER | varchar(50) | 50 |  |  |
| 3 | FDOCUMENTSTATUS | FDOCUMENTSTATUS | char(1) | 1 |  |  |
| 4 | FFORBIDSTATUS | FFORBIDSTATUS | char(1) | 1 |  |  |
| 5 | FSeq | FSeq | int | - |  |  |

### 6. `t_Ctrl_CtrlType_L` — t_Ctrl_CtrlType_L

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | varchar(40) | 40 | ✓ |  |
| 2 | FID | FID | varchar(50) | 50 |  | PK |
| 3 | FLocaleID | FLocaleID | int | - |  |  |
| 4 | FNAME | FNAME | varchar(2000) | 2000 |  |  |

### 7. `t_Ctrl_FunArgs` — t_Ctrl_FunArgs

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FFunArgDetailID | FFunArgDetailID | varchar(150) | 150 | ✓ |  |
| 2 | FFunDetailId | FFunDetailId | varchar(150) | 150 |  |  |
| 3 | FFUNARGSSEQ | FFUNARGSSEQ | int | - |  |  |
| 4 | FFUNARGID | FFUNARGID | varchar(150) | 150 |  |  |
| 5 | FFUNARGNAME | FFUNARGNAME | varchar(500) | 500 |  |  |
| 6 | FFUNARGTYPE | FFUNARGTYPE | varchar(50) | 50 |  |  |
| 7 | FFUNARGDEFVAL | FFUNARGDEFVAL | varchar(1500) | 1500 |  |  |
| 8 | FFUNARGDES | FFUNARGDES | varchar(1500) | 1500 |  |  |

## 三、本模块外键清单

_本模块无外键记录（TM_ 中间层或仅由应用维护关联）。_
