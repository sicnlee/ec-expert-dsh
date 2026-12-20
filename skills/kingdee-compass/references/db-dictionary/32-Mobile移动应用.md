# 分类 32：Mobile移动应用

> 表数 **2** ｜ 字段总数 **13** ｜ 本模块外键 **0** ｜ 索引：`00-总览与索引.md`
> 定位：

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `T_Mob_BusinessLog` | T_Mob_BusinessLog(业务日志表) | 9 | 0 | 0 | 0 |
| 2 | `T_Mob_UserConfig` | T_Mob_UserConfig(用户配置表) | 4 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `T_Mob_BusinessLog` — T_Mob_BusinessLog(业务日志表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FTitle | FTitle | nvarchar(200) | 200 | ✓ |  |
| 3 | FType | FType | char(1) | 1 | ✓ |  |
| 4 | FStatus | FStatus | char(1) | 1 | ✓ |  |
| 5 | FDateTime | FDateTime | datetime | - | ✓ |  |
| 6 | FContent | FContent | nvarchar(2000) | 2000 | ✓ |  |
| 7 | FCallBackService | FCallBackService | varchar(100) | 100 | ✓ |  |
| 8 | FCallBackData | FCallBackData | ntext | - | ✓ |  |
| 9 | FSource | FSource | nvarchar(200) | 200 | ✓ |  |

### 2. `T_Mob_UserConfig` — T_Mob_UserConfig(用户配置表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 2 | FUSERID | FUSERID | int | - | ✓ |  |
| 3 | FKEY | FKEY | varchar(36) | 36 | ✓ |  |
| 4 | FVALUE | FVALUE | ntext | - | ✓ |  |

## 三、本模块外键清单

_本模块无外键记录（TM_ 中间层或仅由应用维护关联）。_
