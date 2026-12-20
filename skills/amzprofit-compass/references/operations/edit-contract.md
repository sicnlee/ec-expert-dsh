# 编辑契约（三域共用）

> **★ v1.4.0 集成适配（必读，优先于下文）**：本契约内化自独立 `amzprofit-center-v0.3.7`，端点 / 参数 / 口径 / 陷阱为实测资产、原样保留；但运行语境已并入业财中心总团——① 唯一 HTTP 通道是 `yecai_secure_call.py`，业务一律 `api --host datacenter --path /ratel/api/<接口>`、导出 `--path /ratel/export/export/executeExport`、导入走 `upload`；② 本包脚本 **无 `--allow-write` 参数**，下文出现的 `--allow-write` 一律理解为「写/导入前说明影响面 + 二次确认 + 按 6/7 项回传」的流程要求，不得照抄该参数；③ 下文 `resolve` 子命令**不集成**，公司码走总团 Phase 0.5 `userinfo --refresh` 回填；④ 下文三位代表人名（林澈/苏牧/顾砚）为原团三域分工，本团已**压缩为单一代表「沈岚」**一人承接三域，见 `../SKILL.md`。


> 所有「写」动作的唯一规则出处。三域代表只要动写接口，回传就必须符合本文件。

## 1. 写操作的分布（27 个域内端点 + 1 个共用网关）

| 域 | 端点 | 代表 |
|---|---|---|
| 报表 | `POST /financial/group/update/remark`（划款备注）、`POST /financial/group/bindUserAccount`（绑定店铺）、`POST /financial/group/retryVerify`（重试校验） | 林澈 |
| 成本费用 | `customSellerSkuCost/*` 13 个（`updateBatch` / `refreshCostLog` / `refreshHistoryOrderCost` / `reinitErpCost` / `flushSellerSkuCost`、`customFeeItem/save` `batchSaveOrUpdate`、`customFeeTask/batchAdd` `update` `delete`、`baseProfitV2Share/update` `save/specify/share` `restore/default`） | 苏牧 |
| 口径看板 | `profit/formula/save`、`profit-check-box/saveOrUpdateBatch`、`page-columns/saveOrUpdateConfig`、`search-condition/add|update|delete-view-plan`、`customer/query/config/save`、`profit/close-bill/status` `log`、`baseProfitV2CompanyInitStatus/client/updateInitCostStatusByCompanyCodes` | 顾砚 |

调用一律带 `--allow-write`，禁止用查询语法试探写接口。

## 2. 写前必须做四件事（缺一件即违规执行）

| # | 动作 | 不做的后果 |
|---|---|---|
| 1 | **取改前快照**：目标对象的当前值全部记下 | 改错了退不回去；`delete` 无快照直接违规 |
| 2 | **说明影响面**：影响多少 SKU / 多少条 / 是否跨月 / 是否触达已关账期间 | 客户不知道这一改会波及什么 |
| 3 | **确认可改性**：期间是否已关账（`close-bill/status`） | 关账期的改动可能无效或被拒 |
| 4 | **说明可回退方式**：改回哪个值 / 用哪个接口 / 是否需要重建 | 「改完就改完了」不可接受 |

关账语义**未证实**（是否真锁定数据），只能说「该月已关账」，不得说「数据已锁死」。

## 3. ★ 六项回传（缺一项即未交付）

| # | 项 | 具体要求 |
|---|---|---|
| 1 | 接口 + 对象 id | 接口路径 + methodName + 目标主键（SKU / 费用项 code / 公式 id / 月份） |
| 2 | 字段 before → after | **逐字段**列表，不只写「已更新」；金额给原值到新值 |
| 3 | 回查 `ecUpdateTime` + 操作人 | 重新查一次该对象，用返回的更新时间与操作人证明真的落了库 |
| 4 | 体检值前后 | 未分摊数 N→M、未配对条数 N→M、生效条数变化；**选一个能证明业务状态变了的指标** |
| 5 | 影响面 | 受影响报表与维度、金额归入或移出哪一类、是否触达历史 |
| 6 | 可回退方式 | 改回值 + 接口；`delete` 必须附删前完整快照 |

> 只有「保存成功」「返回 200」「已改」= **未交付**，打回重取，主理人不得代写。

## 4. 各类编辑的额外要求

| 编辑对象 | 额外必须给 |
|---|---|
| 商品成本（`updateBatch` / `*FeeImport`） | 涉及 SKU 数、`costType`、生效期间；改后是否需触发 `flushSellerSkuCost` 才进报表 |
| 成本刷新（`refreshHistoryOrderCost` / `flushSellerSkuCost`） | 异步任务：进度查询端点 + 轮询到的最终进度；回查目标期间报表前后值（同日限次 `code.0003`，未跑完只能写「待刷新任务执行后回查」） |
| 费用项（`save` / `batchSaveOrUpdate` / `delete`） | `customFeeItemCode` 前后值；删前快照（费用项名/类型/是否在用） |
| 分摊任务（`batchAdd` / `update` / `delete`） | 任务 id、分摊条数、涉及金额、是否已生成分摊明细 |
| 分摊配置（`baseProfitV2Share/update` / `save/specify/share`） | 分摊方式前后、覆盖店铺/SKU 数、`restore/default` 是否被触发 |
| 利润公式（`formula/save`） | 公式项增删明细、是否影响已关账月份、历史是否重算（**未证实**） |
| 勾选/列配置（`saveOrUpdateBatch` / `saveOrUpdateConfig`） | 勾选项数前后、影响的页签 |
| 筛选方案（`*-view-plan`） | 方案 id、条件项前后；`delete` 附方案快照 |
| 关账（`close-bill/status`） | 关账前状态 → 关账后状态、该月是否有数据、关账后是否仍可改（**未证实**） |
| 划款备注（`group/update/remark`） | 店铺账号、备注前后值 |
| 店铺绑定 / 重试校验（`bindUserAccount` / `retryVerify`） | 目标账号、绑定或校验结果状态前后（成功/失败/待重试）、失败原因原文 |

## 5. 编辑 ≠ 报表变了

编辑落的是**配置**，不是报表数字。要让报表变，通常还需：

1. 成本生效（`customSellerSkuCost/effective/log` 可查）
2. 触发刷新（`flushSellerSkuCost` / `refreshHistoryOrderCost`，异步，需轮询 `queryFlushSellerSkuCostProgress`）
3. 等报表重算后回查目标页签条数或金额

**这三步没做完，不得说「利润已更新」。** 只能说「配置已改，报表尚未确认」。

## 6. 禁止表述

| 禁止说 | 应该说 |
|---|---|
| 「保存成功」 | 「SKU X 成本 12.30 → 11.80，回查 T，可改回 12.30」 |
| 「配对成功 / 已改」 | 配对体检值 未配对 12 → 0，回查时间 T |
| 「已删除」 | 删前快照 + 删除后该 id 查询返回不存在 |
| 「利润会立刻变」 | 「成本配置已生效（版本号 X），历史月报表待刷新任务（`refreshHistoryOrderCost`，同日限次）执行后回查」 |
| 「关账后不能改」 | 「该月已关账；是否禁止修改未证实」 |
