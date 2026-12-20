# 成本费用域接口契约

> **★ v1.4.0 集成适配（必读，优先于下文）**：本契约内化自独立 `amzprofit-center-v0.3.7`，端点 / 参数 / 口径 / 陷阱为实测资产、原样保留；但运行语境已并入业财中心总团——① 唯一 HTTP 通道是 `yecai_secure_call.py`，业务一律 `api --host datacenter --path /ratel/api/<接口>`、导出 `--path /ratel/export/export/executeExport`、导入走 `upload`；② 本包脚本 **无 `--allow-write` 参数**，下文出现的 `--allow-write` 一律理解为「写/导入前说明影响面 + 二次确认 + 按 6/7 项回传」的流程要求，不得照抄该参数；③ 下文 `resolve` 子命令**不集成**，公司码走总团 Phase 0.5 `userinfo --refresh` 回填；④ 下文三位代表人名（林澈/苏牧/顾砚）为原团三域分工，本团已**压缩为单一代表「沈岚」**一人承接三域，见 `../SKILL.md`。


> 状态标记：`[源码]` 读注解/方法体得出；`[实测 2026-12-15]` 已用真实 token 调过。
> **本域 51 个端点：已实测 51 个（读 33 个；写 16 个 + 导入 2 个在 ratel-test 测试环境真调并回读）。** 写/导入仅测试环境验证，生产写仍需逐次授权与影响面说明；`baseProfitV2Share/importExcel` 已跑通 148 行整份导入并回读，`restore/default` 返回 true 但回读值未变（2026-12-15 业务确认非缺陷、不报修；v0.3.2 复现）。v0.3.2 用 SSO token（公司 `bth`）在 ratel-test 复测：分摊配置 11/11 读写全过；成本改动/导入后报表**不会立即变化**（`refreshHistoryOrderCost` 同日限次 `code.0003`、导入仅触发「刷新最新订单」）。

## 1. 商品成本配置（`/customSellerSkuCost`，17 个）`[源码]`

| 路径 | 方法 | 作用 | 类型 |
|---|---|---|---|
| `/customSellerSkuCost/list` | POST | 成本列表 | 读 |
| `/customSellerSkuCost/log/list` | POST | 成本日志 | 读 |
| `/customSellerSkuCost/exception/count` | POST | **成本异常 SKU 数**（体检值） | 读 |
| `/customSellerSkuCost/effective/log` | POST | 生效记录 | 读 |
| `/customSellerSkuCost/fulfillmentChannel` | GET | 配送方式枚举 | 读 |
| `/customSellerSkuCost/skuType` | GET | SKU 类型枚举 | 读 |
| `/customSellerSkuCost/costExceptionType` | GET | 异常类型枚举 | 读 |
| `/customSellerSkuCost/costWarn` | GET | 成本预警配置 | 读 |
| `/customSellerSkuCost/queryFlushSellerSkuCostStatus` | GET | 刷新任务状态 | 读 |
| `/customSellerSkuCost/queryFlushSellerSkuCostProgress` | POST | 刷新进度 | 读 |
| `/customSellerSkuCost/updateBatch` | POST | **批量改成本** | 写 |
| `/customSellerSkuCost/refreshHistoryOrderCost` | POST | **刷新历史订单成本** | 写（影响面大） |
| `/customSellerSkuCost/refreshCostLog` | POST | 刷新历史成本日志（**分页查询，只读**；`queryRefreshCostLog` 返回 `PageResult`） | 读 |
| `/customSellerSkuCost/flushSellerSkuCost` | POST | **刷新 SellerSKU 成本（加权平均）** | 写（异步任务） |
| `/customSellerSkuCost/reinitErpCost` | POST | **重新初始化 ERP 成本** | 写（最重） |
| `/customSellerSkuCost/sellerSkuFeeImport` | POST | 按 SellerSKU 导入成本 | 写（multipart） |
| `/customSellerSkuCost/warehouseSkuFeeImport` | POST | 按仓库SKU 导入成本 | 写（multipart） |

**`updateBatch` 必填（源码 `Assert`）**：`updateType`、`updateItemDtos` 非空，否则直接抛「编辑类型不能为空 / 编辑数据不能为空」。
请求形状：`{"updateType": ..., "updateItemDtos": [{"…": "…"}]}`，具体字段见 `CustomWarehouseSkuCostUpdateDto`（未逐字段核对，用前先读该类）。

**导入是 multipart，不是 JSON**：`multipart/form-data`，文件字段 `file`，可带 `startDate` / `endDate` / `dataType` 等可选参数。
单通道已支持 multipart（`--file` + `--form`），两个成本导入入口已用真实模板联调成功（各 1 行），分摊配置整份导入 148 行也已跑通；见 §11.2。

## 2. 成本变动日志（`/CustomSellerSkuCostUpdate`，1）`[源码]`

| 路径 | 方法 | 作用 |
|---|---|---|
| `/CustomSellerSkuCostUpdate/page` | POST | 成本变动记录分页 |

改完成本后查这里，是「改前改后」证据的第二来源。

## 3. 仓库SKU成本开关（`/customWarehouseSkuMaintainSwitch`，2）`[源码]`

| 路径 | 方法 | 作用 |
|---|---|---|
| `/customWarehouseSkuMaintainSwitch/findSwitch` | GET | 查当前开关 |
| `/customWarehouseSkuMaintainSwitch/updateSwitch/{onOff}` | GET | 切开关（**GET 也是写操作**）|

> 坑：`updateSwitch` 是 GET，容易被当成只读。单通道按路径关键词拦截，不看方法。

## 4. FBA 批次成本（`/inventoryBatchNoDetail`，1）`[源码]`

| 路径 | 方法 | 作用 |
|---|---|---|
| `/inventoryBatchNoDetail/exception/count` | POST | FBA 批次成本异常数 |

## 5. 线下费用项管理（`/customFeeItem`，5）`[源码]`

| 路径 | 方法 | 作用 | 类型 |
|---|---|---|---|
| `/customFeeItem/list` | GET | 费用项列表 | 读 |
| `/customFeeItem/list/mapping` | GET | 费用项映射 | 读 |
| `/customFeeItem/save` | POST | 新增/保存费用项 | 写 |
| `/customFeeItem/batchSaveOrUpdate` | POST | 批量保存 | 写 |
| `/customFeeItem/delete` | GET | **删除费用项** | 写（不可逆）|

> `delete` 用 GET + `@RequestBody IdDto`——非标准写法，但确实是写操作。删前必须留快照。

## 6. 线下费用分摊任务（`/customFeeTask` 7 + 文档 1 + 文件 1）`[源码]`

| 路径 | 方法 | 作用 |
|---|---|---|
| `/customFeeTask/pageList` | POST | 任务列表 |
| `/customFeeTask/batchAdd` | POST | 批量新增任务 |
| `/customFeeTask/update` | POST | 更新任务 |
| `/customFeeTask/delete` | POST | 删除任务（不可逆）|
| `/customFeeTask/queryProduct` | POST | 选商品 |
| `/customFeeTask/queryPlatformUser` | POST | 选店铺 |
| `/customFeeTask/getCustomFeeOperateType` | GET | 操作类型枚举 |
| `/customFeeDocument/pageList` | POST | 任务明细 |
| `/customFeeTaskFileInfo/pageList` | POST | 导入文件列表 |

## 7. 费用分摊配置（`/baseProfitV2Share`，11）`[源码]`

| 路径 | 方法 | 作用 |
|---|---|---|
| `/baseProfitV2Share/shareType` | GET | 分摊类型枚举 |
| `/baseProfitV2Share/specify/share/type` | GET | 指定分摊类型枚举 |
| `/baseProfitV2Share/cost` | GET | 可分摊成本项 |
| `/baseProfitV2Share/costType` | GET | 成本类型枚举 |
| `/baseProfitV2Share/page` | POST | 分摊配置分页 |
| `/baseProfitV2Share/log/page` | POST | 配置变更日志 |
| `/baseProfitV2Share/update` | POST | 批量更新分摊 |
| `/baseProfitV2Share/save/specify/share` | POST | 保存指定分摊 |
| `/baseProfitV2Share/restore/default` | PUT | **恢复默认分摊**（会覆盖现有配置）|
| `/baseProfitV2Share/none/share/count` | GET | 未分摊数（体检值）|
| `/baseProfitV2Share/importExcel` | POST | 分摊配置导入（multipart）|

分摊明细三件套（`/financial/detail/report/share/detail` GET、`/share/detail/page` POST、`/share/detail/data/page` POST）用于核对「分摊结果」。

## 8. 指定分摊商品选择（`/profit/formula/amazon/listing`，4）`[源码]`

| 路径 | 方法 | 作用 |
|---|---|---|
| `/profit/formula/amazon/listing/site` | GET | 站点 |
| `/profit/formula/amazon/listing/userAccount` | GET | 店铺 |
| `/profit/formula/amazon/listing/product` | POST | 商品分页 |
| `/profit/formula/amazon/listing/product/all` | POST | 全量商品参数 |

## 9. 写操作影响面速查（回答「改了会怎样」）

| 操作 | 影响 | 必须先说 |
|---|---|---|
| `updateBatch` 改成本 | 该 SKU 后续利润计算基准 | 改哪个 SKU、原值→新值、生效期间 |
| `refreshHistoryOrderCost` | **可能重算历史订单成本** | 影响期间范围、是否涉及已关账月份 |
| `flushSellerSkuCost` | 异步重算加权平均 | 是异步任务，需轮询 `queryFlushSellerSkuCostProgress` |
| `reinitErpCost` | 用 ERP 成本整体覆盖 | 覆盖范围与不可逆性 |
| `restoreDefault`（分摊）| 覆盖现有分摊配置 | 原配置是否已备份 |
| `delete`（费用项/任务）| **物理删除，不可逆** | 删前快照 |

## 10. 排错

| 返回 | 含义 |
|---|---|
| `编辑类型不能为空` / `编辑数据不能为空` | `updateBatch` 缺 `updateType` / `updateItemDtos` |
| `Content type 'application/json' not supported` | 该接口要 multipart，用 `--file` |
| `No static resource xxx` | 路径错或 Git Bash 改写，见报表域 `pitfalls.md` |

## 11. 实测记录（2026-12-15，本 token 公司 `ec2009226441`，期间 2026-11 / `rmb` / `ord` / `costType=1`）

### 11.1 读端点（33 个触达 + 2 个导入仅验校验）

| 组 | 端点 | 实测结果 |
|---|---|---|
| 成本配置读 | `list` | 200，**total=915**、47 字段/行；**返回值脱敏**：`sellerId`→`A1***QDE`、`userAccount`/`platformUserName`→`ho***_US`、`sellerSku`→`am***-LN`、`asin`→`B0***JJ9`；`id` 可读。第一条 `costExceptionType=1`「sku未映射」 |
| | `exception/count` | 200，`{}` → `"915"`（字符串，控制器 `@NumberToString`）；传 `costExceptionType=1/2` 或 `costExceptionTypes=[1,2]` → `"0"`。**不传条件=全量，不是「异常数」** |
| | `refreshCostLog` | 200，`{records:[],pageNo:1,pageSize:3,total:0}`（只读） |
| | `effective/log` | 200，空列表（响应 `pageSize:0`） |
| | `costWarn?pageType=1/2` | 200，`data: {}` |
| | `queryFlushSellerSkuCostStatus` | 200，`{"canFlushStatus":1,"flushStatus":null,"flushMsg":null}` |
| | `queryFlushSellerSkuCostProgress?taskId=0|__none__` | 200，三字段全 `null` |
| | `log/list` | 200，空列表 `total:0` |
| 枚举 | `fulfillmentChannel` | 2 项：AFN/FBA、MFN/FBM |
| | `skuType` | 6 项：sellerSku / warehouseSku / asin / parentAsin / brand / category |
| | `costExceptionType` | 5 项：0 无 / 1 sku未映射 / 2 采购成本异常 / 3 头程运费异常 / 4 采购头程异常 |
| 成本日志 | `CustomSellerSkuCostUpdate/page` | 200，**total=564**、12 字段/行（含 `content`「系统初始化成本」、`operator=system`、`id=null`） |
| 开关 | `customWarehouseSkuMaintainSwitch/findSwitch` | 200，`data: 1` |
| FBA 批次 | `inventoryBatchNoDetail/exception/count` | 200，`data: 0` |
| 线下费用项 | `customFeeItem/list` | 200，**3** 项（`M_01` 店铺成本 / `M_02` 仓库成本 / `C001` 测试用） |
| | `customFeeItem/list/mapping` | 200，**3** 项（`ctmFee001..003` → 上述费用项） |
| 线下任务 | `customFeeTask/pageList` | 200，**total=2**、38 字段（1 条 `M_202611000001` 1107.00 RMB 测试任务） |
| | `customFeeTask/queryProduct` | `{"type":2}` → 200，**24,399** 个 SellerSKU 选项（未分页，响应体大） |
| | `customFeeTask/queryPlatformUser` | **`value` 必传且非空才返回**：带 `value` → **231** 个店铺；只传 `type` → `[]`；`value` 内容不影响结果 |
| | `customFeeTask/getCustomFeeOperateType` | 3 项：添加 2 / 更新 3 / 删除 5 |
| 分摊明细 | `customFeeDocument/pageList` | 200，空列表 `total:0` |
| | `customFeeTaskFileInfo/pageList` | 200，**total=1**、19 字段；`ossLink` 为带签名 OSS 链接（**含 `OSSAccessKeyId`/`Signature`/`Expires`，不得粘贴到交付物**） |
| 分摊配置读 | `shareType` | 6 项（0 不分摊 / 1 按销售额 / 2 按销量 / …） |
| | `specify/share/type` | 3 项（1 均摊 / 2 按销量 / 3 按销售额） |
| | `cost` | 24 项可分摊费用项（含 `costType` / `defaultShareType` / `specifyShare` / `reportShare`） |
| | `costType` | 8 个费用大类 |
| | `page` | **`monthly` 必填**（缺报校验异常）；2026-11 → **24** 个配置、21 字段；含 `companyCode=ec2009226441`、`shareType`（多为 4 按业务报告扣款或 0 不分摊） |
| | `log/page` | 200，历史变更日志（样例：2023-04 清算调整由不分摊变按销售额） |
| | `none/share/count?startTime&endTime` | 2026-11 → 200，`data: 20` |
| 指定商品 | `profit/formula/amazon/listing/site` | 200，18 个站点 + 1 个空串 |
| | `.../userAccount?sites=US` | 200，US 店铺下拉（含 `site` / `userAccount` / `platformUserName`） |
| | `.../product` | 200，`pageNo/pageSize` 分页有效，**total=20,065**、3 字段/行（companyCode/userAccount/sellerSku/asin/productTitle） |
| | `.../product/all` | 200，不分页返回全量（超大响应，慎用） |

### 11.2 写端点（2026-12-15 在 ratel-test 测试环境已真调，均回读核对）

测试条件：新 token 账号 `28AM84W4~17554`、公司 `bth`、`https://ratel-test.eccang.com/ratel/api`。**生产环境写仍需逐次授权。**

| 端点 | 实测结果 |
|---|---|
| `customSellerSkuCost/updateBatch` | 200 `data:null`（不存在的 SKU 不落库；正常入参按 `updateType=0` 按 SellerSku / `1` 按仓库Sku）。**v0.3.2 复验**：`hknovaflow_CA`/`U54042001#FBAUS` 采购成本 55.75→155.75→恢复 55.75 回读一致，`fmsCostVersion` 由 `FMS…8506` 变为 `FMS…8485`（每次改都跳新版本号） |
| `customSellerSkuCost/refreshHistoryOrderCost` | 200 `data:"刷新订单成本成功！"`（`patternType` 默认平台订单、`timeType` 默认结算时间、`dateType` 默认月）。**v0.3.2 复验**：当日 11:25 首次提交建任务（`refreshCostLog` id `2132678385348825090`，`refreshMonth=2026-11`、`status=0`、`ecUpdateTime` 空）；此后同日提交（month/day 入参都试）全部返回 200 但 body `ec.error.ratel.custom.warehouse.sku.cost.code.0003 该任务已经存在，禁止重复提交`——源码 `checkDuplicateTask`：近 1 天内已有刷新记录即抛 `REFRESH_ORDER_COST_JOB_ALREADY_EXISTED`。至 15:20 该任务仍 status=0（测试环境未执行）；`refreshHistoryOrderCost` 提交成功后报表不会立即变（见坑表） |
| `customSellerSkuCost/flushSellerSkuCost` | 200 返回任务 id（字符串）；当前有未完成任务时返回 `REFRESH_HAS_BEEN_RUNNING` |
| `customSellerSkuCost/reinitErpCost` | 200 `data:true` |
| `customSellerSkuCost/sellerSkuFeeImport` | multipart 真实模板 + 1 行 → 200 `data:""`（早期 `BinFen_DE`/FBM 回读成功文案 `按SellerSku 共导入1条，1条成功，0条失败。刷新全部订单`）。**v0.3.2 链 3**：`hknovaflow_CA`/`U54042001#FBAUS`/`FBA`/采购成本 99.99 → 200 `data:""`，`log/list` 新增记录 `totalCnt=1 correctCnt=1 errorCnt=0`、`exportResult=共导入1条，1条成功，0条失败。刷新最新订单`（本次文案是「刷新最新订单」）；回读成本 55.75→99.99、`fmsCostVersion` `FMS…8506`→`FMS…8860`；**模板里空着的采购税费/头程运费被重置为 0**（原 7.248/3.1469）；报表 2026-11 `grossProfitTotal` 改前 −236.99、导入后仍 −236.99；已用 `updateBatch` 恢复 55.75/7.248/3.1469（回读一致）。不存在的 SKU 会 0 成功并在异常文件写「映射关系不存在」 |
| `customSellerSkuCost/warehouseSkuFeeImport` | 同上，`按仓库Sku 1条成功`（需仓库SKU与 SellerSku 映射存在） |
| `customWarehouseSkuMaintainSwitch/updateSwitch/{onOff}` | GET 调 0 → `findSwitch` 0；调 1 → 1（注意即使 GET 也是写） |
| `customFeeItem/save` | **form 参数**（非 JSON），需 `costItemName`+`costItemDesc`，200 `data:true`；**传入的 `costItemCode` 会被忽略、系统自动生成**（本次生成 `C027`） |
| `customFeeItem/delete` | GET + body `{"id":"…"}` → 200 `data:true`，列表回读已删除（`forbidDelete=1` 的内置项不可删） |
| `customFeeItem/batchSaveOrUpdate` | 200 `data:true`（`deleteIds` + `dataList`） |
| `customFeeTask/batchAdd` | 200 `data:true`；回读生成 `M_202612000001`（店铺维度 `costType=1`、`shareType=1`） |
| `customFeeTask/update` | **必须传全量字段**（继承 `FmsCustomFeeTaskDto`：`userAccount`/`costItemCode`/`productType`/`productValue`/`costCreateDate`/`shareTimeType`/`timeType`/`totalCost`/`currencyCode`/`remark`），否则 NPE 9999 `系统异常:null`；全量传 200 `data:true`，回读 `shareType` 1→2、备注变更 |
| `customFeeTask/delete` | 200 `data:true`，回读已删除 |
| `customFeeTask/importExcel` | multipart（`costType` 必传，`costType=2` 时 `productType` 必传）→ 200 `data:"导入成功"`（异步）；回读文件记录 `totalNum=1 successNum=1 status=1`，任务表新增 1 条 |
| `baseProfitV2Share/update` | body 为数组 `[{"id":…,"shareType":1}]` → 200 `data:true`，回读 `shareType` 0→1（v0.3.2 用 id `655437282345693209` 复验 0→1→0 回读一致） |
| `baseProfitV2Share/restore/default?monthly=2025-11` | PUT → 200 `data:true`，但**回读 shareType 未变**（源码把旧值写回 entity；**2026-12-15 业务确认非缺陷、不报修**；v0.3.2 用 SSO token 复现仍 0 差异；不要对外说「已恢复默认」） |
| `baseProfitV2Share/save/specify/share` | 200 `data:true`，回读 `shareType` 变 3（必填 `dataShareType`/`dataShareDimension`/`chileDtos` 且 `chileDtos` 每项含 site/sellerId/userAccount/dateTimeSite/currencyCode/feePrimaryType/md5/shareDatas）；v0.3.2 复验 id `…209` 传 1 行 `chileDtos`（md5 `34d58673…`、shareDatas `["E02011001#BCFBAFL"]`）`dataShareType` 2→1，回读 `updateBy=28AM84W4`、时间更新 |
| `baseProfitV2Share/importExcel?id=…` | **成功路径已跑通（2026-12-15 测试环境）**：`POST /ratel/export/export/executeExport` + `exportType=COST_SHARE_IMPORT_TEMPLATE` 下载模板（`searchCondition={"emptyTemplate":1,"exportType":0,"pageNo":1,"pageSize":100}`）→ 模板 11 列、**148 数据行**，`分摊明细` 全空；校验：表头 11 列固定、所有行 `费用名称` 一致、`分摊方式`/`分摊维度` 一致、`分摊明细` 不能全空、上传行数必须与当前待分摊明细一致（否则 `import.0001`/`import.0002`）。**每行 `分摊明细` 只能填该行 `shareProductVO` 里存在的 sellerSku/asin（逗号分隔）**，不可改其他列。做法：`/financial/detail/report/share/detail/data/page`（body `{id, dataShareType:1, dataShareDimension:1, pageNo, pageSize}`，`id=655437282345693208` → 148 行、35,464 个可选 SKU）取每行商品，按模板 148 行逐行回填 `K` 列 → 上传 → 200 `data:"导入成功"`；回读配置 `shareType=3 按指定SellerSKU`、`updateBy=28AM84W4`、`ecUpdateTime=2026-12-15 14:00:27`（before 2025-11-01）。v0.3.2 用 SSO token 再导一次 `id=…208` → 200 `导入成功`，回读 `shareType=3`、`dataShareType=1` |

> 两个 `importExcel` 对象不同：`baseProfitV2Share` 导分摊**配置**，`customFeeTask` 导分摊**任务单**。`customFeeTask` 导入成功是异步，回读看 `customFeeTaskFileInfo/pageList` 的 `successNum/failNum`。

### 11.3 本域新发现的坑

- `customSellerSkuCost/list` **脱敏**：不能把返回值里的 `sellerSku`/`userAccount`/`sellerId`/`asin` 直接回填查询或编辑；用 `id` 或原始 unmasked 输入。
- 控制器类上有 `@NumberToString`：`Long`/数值字段（如 `exception/count` 的 `915`）返回**字符串**，不是数字。
- `exception/count` 不传 `costExceptionType/types` 时等于**全量 total**（915），不是异常数；传 1/2 才是 0。
- `customFeeTask/queryPlatformUser` 必须带 `value`（任意非空字符串）才返回 231 个店铺；不带 `value` 返回 `[]`。
- `customFeeTask/queryProduct` / `listing/product/all` 无分页，返回 2.4 万 / 2 万条，**响应体很大**，大范围调用要设超时/分页。
- `customFeeItem/list` 与 `list/mapping` 当前都只有 3 条，`list/mapping` 的 `columnField` 是 `ctmFee001..003`（与 `page-columns` 的 `customFeeColumns` 一致）。
- `refreshCostLog` 是**只读分页**（源码 `queryRefreshCostLog`），早期误标为写；安全调用器本次已把它移入只读白名单，并把 `/page` 白名单改为 `$` 结尾（原 `/page` 子串会误放过 `/page-columns/saveOrUpdateConfig` 这类写路径）。
- **改完成本/导入成本后，报表不会立即变**：`updateBatch` 或 `sellerSkuFeeImport` 只改成本配置与 `fmsCostVersion`；测试环境 2026-11 该 SKU `grossProfitTotal` 在 55.75→99.99→恢复 55.75 全程保持 −236.99。导入成功文案是「刷新**最新**订单」（不刷历史月）；历史月要发 `refreshHistoryOrderCost`，而它受**同日限次**限制：当日已有刷新记录即返回 `code.0003 该任务已经存在，禁止重复提交`（源码 `checkDuplicateTask` 近 1 天即拒）。对外不能说「成本已改所以利润已变」，只能说「成本配置已生效（版本号 X），历史订单成本待刷新任务执行后回查」（若 `refreshCostLog` 任务 status 长期为 0，说明异步刷新尚未执行）。**2026-12-15 业务确认该机制没问题（T31 置 ✅）**：即时生效的是成本配置与版本号，历史月利润以刷新任务执行后的回查为准。
- **`sellerSkuFeeImport` 空单元格会清零已有值**：模板 9 列只填了采购成本 99.99，导入后该 SKU 原有的采购税费 7.248、头程运费 3.1469 被写成 0（其他未填列同理）。只改单个成本项用 `updateBatch` 并带齐原值；用导入模板时把要保留的列一并填上原值。
- **`sellerSkuFeeImport` 的 `log/list` 记录含 `originFileUrl`（带 `Signature`/`Expires` 的 OSS 链接）**：属敏感字段，不得粘贴到交付物；对外只报行数/成功失败数与原始文件名。
- `baseProfitV2Share/page` 的月份是配置月份（`monthly`，如 `2025-11` 有 24 条配置），当前月 `2026-11` 可返回 0 条；`none/share/count` 在测试环境 `bth` 为 0（生产旧公司为 20），不要拿旧绝对值当基准。
