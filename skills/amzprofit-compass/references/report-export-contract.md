# 报表域导出（特化页）

> **★ v1.4.0 集成适配（必读，优先于下文）**：本契约内化自独立 `amzprofit-center-v0.3.7`，端点 / 参数 / 口径 / 陷阱为实测资产、原样保留；但运行语境已并入业财中心总团——① 唯一 HTTP 通道是 `yecai_secure_call.py`，业务一律 `api --host datacenter --path /ratel/api/<接口>`、导出 `--path /ratel/export/export/executeExport`、导入走 `upload`；② 本包脚本 **无 `--allow-write` 参数**，下文出现的 `--allow-write` 一律理解为「写/导入前说明影响面 + 二次确认 + 按 6/7 项回传」的流程要求，不得照抄该参数；③ 下文 `resolve` 子命令**不集成**，公司码走总团 Phase 0.5 `userinfo --refresh` 回填；④ 下文三位代表人名（林澈/苏牧/顾砚）为原团三域分工，本团已**压缩为单一代表「沈岚」**一人承接三域，见 `../SKILL.md`。


> **通用规则不在本文件。** 入口确证状态、22 类型总表、请求结构、交付 8 项、判定标准、禁止表述，一律看
> `skills/amzprofit-compass/references/operations/export-contract.md`。
> 本页只写报表代表**额外**要知道的事。改规则请改共享层，**不要在这里补一份**。

## 一、本域主责的 15 个类型

`TRANSACTION_DETAIL` `USER_ACCOUNT_DETAIL` `USER_ACCOUNT_DAILY_DETAIL` `USER_ACCOUNT_SUMMARY`
`SELLER_SKU_DETAIL` `SELLER_SKU_SUMMARY` `SELLER_USER_DETAIL` `SELLER_USER_SUMMARY`
`FINANCE_EVENT_GROUP` `ASIN` `ASIN_SUMMARY`
`WAREHOUSE_SKU_DIMENSION_DETAIL` `WAREHOUSE_SKU_DIMENSION_SUMMARY`
`ORDER_TOTAL` `ORDER_DETAIL`

命名反直觉：`*_DETAIL` 多为汇总表，`*_SUMMARY` 多为明细表——**按中文名判断，不按英文后缀猜**。

## 二、另外 7 个类型不归你，但由你执行

成本类 7 个（`CUSTOM_COST` 等）的 `searchCondition` **必须由苏牧提供**（期间、`costType`、维度、筛选）。
你只负责按他的条件组装请求、执行、取链接、按 8 项交付。**不要自己猜成本条件，也不要把猜的结果当他的口径。**

## 三、取不到链接时怎么答

导出入口已实测（共享契约 §0，`url:true` 直链）。若仍取不到链接（如短时连发偶发 9999、入参/处理器报错）：按 9999 间隔约 1 秒串行重试一次；仍失败就写「导出未完成 + 卡在哪一步（原始错误体）」，不要编造入口结论。

**不许说「导出完成」「已导出」「任务已提交」。** 没有可点链接就是未交付。

## 四、报表导出前必须已锁的口径

导出继承查询口径，`export-contract.md` §3 要求的「口径四要素」在本域是：

| 要素 | 本域取值 |
|---|---|
| 期间 | `ProfitSearchConditionDto` 的起止时间 |
| 币种 | 小写 `rmb`/`usd`…，或原币 `ORIGINAL` |
| `chargeType` | `ord` / `settle`——**导错这一项，整张表是另一套数** |
| `costType` | 1/2/4/5，随报表定义带出 |

导出前先确认这四项，再组装 `searchCondition`。
