# 导入契约（成本 / 费用）

> **★ v1.4.0 集成适配（必读，优先于下文）**：本契约内化自独立 `amzprofit-center-v0.3.7`，端点 / 参数 / 口径 / 陷阱为实测资产、原样保留；但运行语境已并入业财中心总团——① 唯一 HTTP 通道是 `yecai_secure_call.py`，业务一律 `api --host datacenter --path /ratel/api/<接口>`、导出 `--path /ratel/export/export/executeExport`、导入走 `upload`；② 本包脚本 **无 `--allow-write` 参数**，下文出现的 `--allow-write` 一律理解为「写/导入前说明影响面 + 二次确认 + 按 6/7 项回传」的流程要求，不得照抄该参数；③ 下文 `resolve` 子命令**不集成**，公司码走总团 Phase 0.5 `userinfo --refresh` 回填；④ 下文三位代表人名（林澈/苏牧/顾砚）为原团三域分工，本团已**压缩为单一代表「沈岚」**一人承接三域，见 `../SKILL.md`。


> **本文件是导入操作的唯一规则出处。** 域内 `cost-compass/references/import-contract.md` 只是指针 + 本域特化。
> 导入只存在于成本费用域（4 个入口），报表域与口径域**没有导入能力**——被问到时应答「该域无导入接口」，不得拼凑。

## 0. 现在能不能导（2026-12-15 已联调）

| 环节 | 状态 |
|---|---|
| 导入接口存在（成本 2 个 + 分摊配置 1 个 + 费用任务 1 个；模板类导出 4 个） | ✅ 源码确认 + 实测 |
| 请求形态（multipart/file + 可选 startDate/endDate/dataType） | ✅ 源码确认 + 实测 |
| 单通道支持 multipart（`--file` / `--form`） | ✅ 已实现 + 实测 |
| **与真实模板联调** | ✅ 4 条链路在 ratel-test 用真实模板跑通（SellerSku 成本 1 行、仓库SKU 成本 1 行、线下费用任务 1 条、分摊配置 148 行整份） |
| 模板从哪来 | ✅ 4 个模板类型可从导出入口（`url:true`）导出，见 §2 与共享 `export-contract.md` §0 |

**首次给新公司/新模板用时，仍先导 1~2 行确认列名与必填项，再导全量。** 生产写需逐次授权。

## 1. 四个导入口

| 用途 | 接口 | 形态 |
|---|---|---|
| 按 SellerSKU 导成本 | `POST /customSellerSkuCost/sellerSkuFeeImport` | multipart：`file` + `startDate` + `endDate` + `dataType` |
| 按仓库SKU 导成本 | `POST /customSellerSkuCost/warehouseSkuFeeImport` | multipart：同上 |
| 分摊配置导入 | `POST /baseProfitV2Share/importExcel` | multipart：`file` |
| **线下费用分摊任务导入** | `POST /customFeeTask/importExcel` | multipart（`MediaType.MULTIPART_FORM_DATA_VALUE`）：`@ModelAttribute CustomFeeTaskImportDto` |

> 后两个都叫 `importExcel`，但**对象不同**：`baseProfitV2Share` 导的是分摊**配置**（规则），`customFeeTask` 导的是分摊**任务单**（带金额的业务数据）。混用会把规则当数据写进去。

命令形态：

```
python skills/amzprofit-routing/scripts/yecai_secure_call.py api \
  --path customSellerSkuCost/sellerSkuFeeImport \
  --file "D:/tmp/cost.xlsx" --form startDate=2026-11-01 --form endDate=2026-11-30 \
  --allow-write
```

## 2. 模板从哪来（按可靠性排序）

1. **导出一个同结构的现有数据**当参考（`CUSTOM_COST` = 成本配置导出）
2. 页面上的「下载导入模板」按钮对应的导出类型：`CUSTOM_COST_DETAIL_SELLER_SKU_IMPORT_TEMPLATE`、`CUSTOM_COST_DETAIL_WAREHOUSE_SKU_IMPORT_TEMPLATE`、`COST_SHARE_IMPORT_TEMPLATE`、`CUSTOM_FEE_TASK_IMPORT_TEMPLATE`
3. **不要手搓表头**——列名、顺序、必填与否一旦猜错，错误信息往往只说「文件格式错误」，排查成本极高

## 3. 交付 7 项（缺一项即未交付）

1. 文件名
2. 批次号 / 任务号
3. 批次状态
4. 总行数 / 成功 / 失败
5. **原文件直链**
6. **失败报告直链** + 失败原因 TOP N
7. **数据是否已落地**（回查成本配置页 / 分摊配置页条数变化）

## 4. 判定「已交付」的唯一标准

> 拿到批次记录 **并且** 有失败时给出失败报告直链 **并且** 回查过目标页条数。

达不到写「未完成 + 卡在哪一步」。

## 5. 禁止表述

| 禁止说 | 应该说 |
|---|---|
| 「导入成功」 | 「校验 100/98/2，失败报告 Y，成本配置页 +98 条」 |
| 「文件格式正确」 | 同上，附行数 |
| 「数据已生效」 | 未回查前只能写「已入库，尚未在报表确认」 |
| 「已提交，稍后看」 | 批次号 + 当前状态 + 下一步 |

## 6. 导入 ≠ 报表变了

成本导入落的是**成本配置**，不是利润报表。报表数字要变，还需要：
1. 成本生效（`effective/log` 可查）
2. 触发刷新（`flushSellerSkuCost` / `refreshHistoryOrderCost`，异步，需轮询进度）

**这两步没做，报表数字不会变。** 不要把「成本已导入」说成「利润已更新」。
`refreshHistoryOrderCost` 是异步任务且**同日限次**（当日已有刷新记录 → `code.0003 该任务已经存在，禁止重复提交`）；导入只触发「刷新最新订单」。2026-12-15 业务确认该机制非缺陷：成本配置即时生效，历史月报表以刷新任务执行后的回查为准——只能写「成本配置已生效，报表待刷新任务执行后回查」，不得说「历史会重算」。
