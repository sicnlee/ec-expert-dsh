# 成本费用域导入（特化页）

> **★ v1.4.0 集成适配（必读，优先于下文）**：本契约内化自独立 `amzprofit-center-v0.3.7`，端点 / 参数 / 口径 / 陷阱为实测资产、原样保留；但运行语境已并入业财中心总团——① 唯一 HTTP 通道是 `yecai_secure_call.py`，业务一律 `api --host datacenter --path /ratel/api/<接口>`、导出 `--path /ratel/export/export/executeExport`、导入走 `upload`；② 本包脚本 **无 `--allow-write` 参数**，下文出现的 `--allow-write` 一律理解为「写/导入前说明影响面 + 二次确认 + 按 6/7 项回传」的流程要求，不得照抄该参数；③ 下文 `resolve` 子命令**不集成**，公司码走总团 Phase 0.5 `userinfo --refresh` 回填；④ 下文三位代表人名（林澈/苏牧/顾砚）为原团三域分工，本团已**压缩为单一代表「沈岚」**一人承接三域，见 `../SKILL.md`。


> **通用规则不在本文件。** 模板来源、交付 7 项、判定标准、禁止表述、导入≠报表变了，一律看
> `skills/amzprofit-compass/references/operations/import-contract.md`。
> 本页只写成本代表**额外**要知道的事。改规则请改共享层，**不要在这里补一份**。

## 一、本域 4 个入口

| 用途 | 接口 | 形态 |
|---|---|---|
| 按 SellerSKU 导成本 | `POST /customSellerSkuCost/sellerSkuFeeImport` | multipart：`file` + `startDate` + `endDate` + `dataType` |
| 按仓库SKU 导成本 | `POST /customSellerSkuCost/warehouseSkuFeeImport` | multipart：同上 |
| 分摊配置导入 | `POST /baseProfitV2Share/importExcel` | multipart：`file` |
| 线下费用分摊任务导入 | `POST /customFeeTask/importExcel` | multipart：`file` + `CustomFeeTaskImportDto` 字段 |

> 两个 `importExcel` **对象不同**：`baseProfitV2Share` 导分摊**配置**（规则），`customFeeTask` 导分摊**任务单**（带金额的业务数据）。

另有 `customFeeTask/batchAdd`（线下费用分摊任务批量建）与 `customFeeItem/batchSaveOrUpdate`（费用项批量存）——这两个是**批量编辑**，不是导入，回传按 `edit-contract.md` 走。

## 二、命令形态

```
python skills/amzprofit-routing/scripts/yecai_secure_call.py api \
  --path customSellerSkuCost/sellerSkuFeeImport \
  --file "D:/tmp/cost.xlsx" --form startDate=2026-11-01 --form endDate=2026-11-30 \
  --allow-write
```

## 三、本域三个必须记住的边界

1. **模板从导出拿**：`CUSTOM_COST_DETAIL_SELLER_SKU_IMPORT_TEMPLATE` / `CUSTOM_COST_DETAIL_WAREHOUSE_SKU_IMPORT_TEMPLATE` / `COST_SHARE_IMPORT_TEMPLATE` / `CUSTOM_FEE_TASK_IMPORT_TEMPLATE`。但导出入口本身由林澈执行——**要模板就找林澈调导出，不要手搓表头**。
2. **导入落「成本配置」，不落「报表」**：要让利润变，还得触发 `flushSellerSkuCost` 或 `refreshHistoryOrderCost`，异步，需轮询 `queryFlushSellerSkuCostProgress`。
3. **`refreshHistoryOrderCost` 是异步刷新且同日限次**（`code.0003`）：成本配置即时生效，历史月报表待任务执行后回查（2026-12-15 业务确认该机制非缺陷）。

## 四、联调状态（2026-12-15 已联调）

通道支持 multipart 已验证，且 4 条导入链路均已在 ratel-test 用真实模板跑通（SellerSku 成本 1 行、仓库SKU 成本 1 行、线下费用任务 1 条、分摊配置 148 行整份）。仍需注意：首次给新公司/新模板用时先导 1~2 行确认列名与必填项；**成本导入模板里空着的列会把已有值清零**（实测只填采购成本 99.99 时，原采购税费 7.248、头程运费 3.1469 被写为 0），只改单项优先用 `updateBatch` 并带齐原值；导入落的是成本配置，历史订单成本要 `refreshHistoryOrderCost`（同日限次 `code.0003`），报表不会立即变。
