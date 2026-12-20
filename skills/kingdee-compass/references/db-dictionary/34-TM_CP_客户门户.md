# 分类 34：TM_CP_客户门户

> 表数 **1** ｜ 字段总数 **21** ｜ 本模块外键 **0** ｜ 索引：`00-总览与索引.md`
> 定位：客户门户临时/中间表层

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `TM_CP_SALEORDERSPMCOUNT` | TM_CP_SALEORDERSPMCOUNT(网上订单累计促销统计临时表) | 21 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `TM_CP_SALEORDERSPMCOUNT` — TM_CP_SALEORDERSPMCOUNT(网上订单累计促销统计临时表)

- 字段 **21** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FBILLID | 订单ID | int | - | ✓ |  |
| 2 | FENTRYID | 订单分录ID | int | - | ✓ | PK |
| 3 | FSALEORGID | 销售组织ID | int | - | ✓ |  |
| 4 | FCUSTOMERID | 客户ID | int | - | ✓ |  |
| 5 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 6 | FMATERIALID | 物料 | int | - | ✓ |  |
| 7 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 8 | FUNITID | 计量单位 | int | - | ✓ |  |
| 9 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 10 | FBASEQTY | 基本数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FDATE | 订单日期 | datetime | - |  |  |
| 14 | FCLOSESTATUS | 关闭状态 | varchar(20) | 20 | ✓ |  |
| 15 | FISFREE | 是否赠品 | char(1) | 1 | ✓ |  |
| 16 | FRECQTY | 收货数量 | decimal(23,10) | 23 | ✓ |  |
| 17 | FBASERECQTY | 基本收货数量 | decimal(23,10) | 23 | ✓ |  |
| 18 | FRECAMOUNT | 收货金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FRETQTY | 退货数量 | decimal(23,10) | 23 | ✓ |  |
| 20 | FBASERETQTY | 基本退货数量 | decimal(23,10) | 23 | ✓ |  |
| 21 | FRETAMOUNT | 退货金额 | decimal(23,10) | 23 | ✓ |  |

## 三、本模块外键清单

_本模块无外键记录（TM_ 中间层或仅由应用维护关联）。_
