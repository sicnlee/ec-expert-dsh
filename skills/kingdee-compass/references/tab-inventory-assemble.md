# 金蝶云星空 — 库存明细账 · 组装拆卸：逐操作接口记录

> **包内运行时契约（kingdee-compass / F 域）**：本文件归属 `ec-yecai-center` 专家团金蝶云星空域，由 `yecai-kingdee-representative` 承接。`<entryId>` 为原实操入口占位，文中账套 / 单据 / 任务编号均为演示数据，不代表当前租户；写操作（推送金蝶、删除金蝶单据、配对 / 取消配对、自动配对开关、批量导入）必须先说明影响面并二次确认。凭据一律经 `skills/yecai-routing/scripts/yecai_secure_call.py` 注入，任何情况下不得把真实 token / 密码 / 密钥写入对话、日志或交付物。

> 来源：易仓 ERP「财务 → 库存明细账 → 组装拆卸」页面逐项实操捕获。
> 页面 URL：`https://home.eccang.com/entry/<entryId>/ERP/fms#/kingdee/inventory-detail`（<entryId> 如意版演示环境；顶部 10 个业务 tab 的第 8 个，面板 id `rc-tabs-0-panel-AssembleApp`，前端组件名 `AssembleApp`，根 class `div.sales-out`，fieldKey=`zzcStkAssembleApp`，billType=`ZzcStkAssembleApp`）。
> 捕获方式：浏览器网络请求录制（bsk debug + 前端 bundle 代码核对）；请求/响应体脱敏（JWT / OSS 签名不落明文）。记录时间：2026-12-17。
> 演示账套：`accountSetId=663af71a38117c`（金蝶云星空 - qiwai）；另账套 `65684ab38fec9e`（金蝶云星空 - 65684ab38fec9e）。
> ⚠️ **数据提示（重要）**：本页当前环境（两个账套、2019-01 ~ 2026-12 全时间段、业务时间 dateType=1 与更新时间 dateType=4 均探测）列表接口 **total 恒为 0**（页面表格为空，导出的 xlsx 只有表头）。因此「勾选记录后的推送 / 推送成功后的删除 / 行明细弹窗」无数据可实操，相关契约以前端源码 + 后端代码补齐并明确标注；实际已抓到「不勾选 → 按条件推送」的真实请求与响应（见 §二）。

---

## 〇、关键结论（先读）

1. **两域名并存**：`saasfcs.eccang.com`=新工程（列表 `/adsAssembleApp/getAssembleAppList`、明细 `/adsAssembleApp/getAssembleAppDetail`）；`fcs.eccang.com`=老工程（下拉 `web/adsAssembleApp/getSendStatusOptions|getCuTypeOptions|getDateTypeOptions`、仓库 `web/common/queryWarehouse`、自定义列 `web/pageColumns/getConfig`、推送 **`web/adsAssembleApp/pushByRecord`**、删除 `web/adsAssembleApp/deleteK3DocNum`、导出 `web/export/fcsExport`、明细 `web/adsAssembleApp/getAssembleAppDetail`）；下载中心 `base-api.eccang.com/api/v1/download-center/task/{uniqueId}`。前缀 `https://<域名>/fcs/api/`。
2. **列表接口 = `POST /fcs/api/adsAssembleApp/getAssembleAppList`（saasfcs）**。与其它 tab 不同：**本页没有「隐藏不推送的单据」checkbox，请求体也没有 `hideLimit`**，默认就查全部（LEFT JOIN K3 推送表，未推送 status 按 0 处理）。
3. **无数据**：默认窗口（上月 2026-11）total=0；逐月/逐年探测 2019~2026 两个账套、dateType=1/4 全部 total=0；数据源表 `fcs_ads_assemble_and_disassemb_orders` 在本环境为空。**因此本次没有产生「推单任务编号」**（无单据可推）。
4. **推送金蝶 = 单个按钮（无下拉），走老工程 `/web/adsAssembleApp/pushByRecord`（不是其它 tab 的 `/web/fcsBillTaskList/add/task`）**：
   - **不勾选（空选）→ 按条件推送**：实测点击 4 次均发出 `POST /fcs/api/web/adsAssembleApp/pushByRecord`，body `{accountSetId:"663af71a38117c", billType:"ZzcStkAssembleApp", taskSource:1, pushCondition:"{...当前查询条件 JSON + pageNo:1,pageSize:1000}"}`；响应 `{"code":"saas.api.error.code.9999","success":true,"message":null,...}` → 前端 `this.$message.error(undefined)` 弹出一个**无文字的错误 toast**（无数据可推）。
   - **勾选记录 → 按单推送**（源码层，未触发）：body `{accountSetId, billType:"ZzcStkAssembleApp", taskSource:1, kdBillNos:[...], wareHouseCode:[...]}`（前端会先过滤掉 `sendStatus==="1"` 的行）；成功后弹窗「推送金蝶 / 已创建推单任务：{result 拼接}」。
5. **删除金蝶单据（源码 + 实测拦截）**：勾选为空 → 前端直接 `this.$message.warn("请选择要删除的单据!")`（实测命中，**不发请求**）；勾选但无「推送成功」行 → 弹「无请求数据 / 已选择单据,无推送成功单据，无法【删除金蝶单据】」；勾选有成功行 → `POST /fcs/api/web/adsAssembleApp/deleteK3DocNum`，body `{accountSetId, taskSource:1, deleteList:[{billType:"ZzcStkAssembleApp", kdBillNos:[...]}]}`，后端按 `GalaxyFromId.STK_ASSEMBLE_APP` 调金蝶删单并回退推送状态。**本页不支持按条件删除**（空选被前端拦截，没有 xxxDeleteCondition 分支）。
6. **下载走两步**：导出图标（`.bulk-button .icon-wrap`，tooltip「导出」）按前端 `handleReport()` 调 `POST /fcs/api/web/export/fcsExport`，body `{accountSetId, exportTypes:["FCS_ADS_ASSEMBLY"], params:"{...筛选条件 JSON}"}` → 得 `result`=uniqueId `c4573e27429f4ebf8d60b8e052689927` → ② `POST base-api.eccang.com/api/v1/download-center/task/{uniqueId}`（鉴权用 **`authorization: <token>`** 头）→ `fileName=组装拆卸20261217073907.xlsx`、`status=已完成`、`fileOssUrl` 下载。**本次导出只有表头 1 行 / 16 列、0 条数据**（已交付 `库存明细账-组装拆卸-20261217073907.xlsx`）。
7. **切换账套**（右上角下拉）：选项 `金蝶云星空 - qiwai` / `金蝶云星空 - 65684ab38fec9e`；切换本身不发接口，重新点「搜索」后请求体 `accountSetId` 变为 `65684ab38fec9e`（同窗仍 0 条）；已切回 qiwai。
8. **筛选项**（本页共 6 组，无隐藏不推送）：仓库（多选，接口 `queryWarehouse`）→ `warehouseCodes`；推送状态（多选，接口 `getSendStatusOptions` 0/1/2）→ `sendStatus`；出库类型（多选，接口 `getCuTypeOptions` 1新组装/2拆分，**页面 placeholder 叫「出库类型」**）→ `cuType`；仓库SKU（属性下拉 0仓库SKU/1产品名称 + 多行查询弹层）→ `otherSkuAttr` + `otherSkuValue`；单据编号（属性下拉 5单据编号/13出库单号 + 多行查询弹层）→ `otherAttr` + `otherValue`；业务时间（时间类型 1业务时间/4更新时间 + 日期范围）→ `dateType` + `startDate`/`endDate`。
9. **默认值**：日期=上月（2026-11-01~2026-11-30）；`dateType:"1"`；`otherAttr:"5"`；`otherSkuAttr:"0"`；页码 pageNo=1/pageSize=20。
10. **明细弹窗**：表格行「操作」列「明细」→ 前端 `AssembleAppDetail` 组件 `show(row)` 调 `POST /fcs/api/web/adsAssembleApp/getAssembleAppDetail`（body `{billNo:row.kdBillNo, cuCode:row.cuCode, warehouseSkuGroup:row.warehouseSkuGroup, accountSetId}`），表格 3 列：子产品SKU / 子产品名称 / 子产品数量。（无数据行，未触发）
11. **自定义列**：`POST /fcs/api/web/pageColumns/getConfig` body `{"pageKey":"zzcStkAssembleApp"}` → 返回空配置 `{"pageKey":null,"pageValue":null,"sortValue":null}`；弹层「自定义列设置」可选 12 个字段（推送状态/单据编号/出库单号/出库类型/组合产品SKU/组合产品名称/组合数量/仓库/业务时间/更新时间/备注/操作）+ 全选/取消全选/反选 + 已选排序 + 恢复默认/取消/确定。

---

## 一、查询条件（逐框 / 逐下拉全覆盖）

### 1.1 列表主查询：`POST /fcs/api/adsAssembleApp/getAssembleAppList`（saasfcs）

**默认请求（进入 tab 时页面实测，抓包 `d0d197fcf64e4:n54`）**：
```json
{"pageNo":1,"pageSize":20,"accountSetId":"663af71a38117c","startDate":"2026-11-01 00:00:00","endDate":"2026-11-30 23:59:59",
 "dateType":"1","sendStatus":[],"cuType":[],"warehouseCodes":[],"otherAttr":"5","otherValue":[],"otherSkuAttr":"0","otherSkuValue":[]}
```
**响应**：
```json
{"code":"200","message":"true","data":{"records":[],"pageNo":1,"pageSize":20,"total":0},"timestamp":"2026-12-17 07:15:52","copyright":"ECCANG","requestId":"6b231ba8e4b09406480e24b9"}
```

**字段说明（DTO `AssembleAppDto`）**：
| 请求字段 | 类型 | 说明 |
|---|---|---|
| pageNo / pageSize | int | 分页，默认 1 / 20 |
| accountSetId | string | 账套 ID（右上角下拉），默认 `663af71a38117c` |
| startDate / endDate | string | `YYYY-MM-DD HH:mm:ss`，默认上月整月 |
| dateType | string | `1`=业务时间(business_time) / `4`=更新时间(ec_update_time) |
| sendStatus | int[] | 0 未推送 / 1 推送成功 / 2 推送失败 |
| cuType | string[] | 1 新组装 / 2 拆分 |
| warehouseCodes | string[] | 仓库代码（如 `4PX_ASSWE`） |
| otherAttr | string | 5=单据编号(bill_no) / 13=出库单号(cu_code) |
| otherValue | string[] | 单号值（多行，一行一项） |
| otherSkuAttr | string | 0=仓库SKU(warehouse_sku_group 精确 IN) / 1=产品名称(product_title LIKE %) |
| otherSkuValue | string[] | SKU/名称值（多行，一行一项） |
| warehouseNames | string[] | DTO 有该字段但页面未传（后端支持 warehouse_desc IN） |
| containsUnPush / exportCondition / kdBillNos / scale | — | 后端保留字段，页面列表不传 |

**应答 VO（`AssembleAppVo`）字段**：`cuCode`（出库单号）、`kdBillNo`（单据编号/源表 bill_no）、`cuType`（1/2）、`warehouseId`、`warehouseCode`、`warehouseDesc`、`warehouseSkuGroup`（组合产品SKU）、`productTitle`（组合产品名称）、`quantity`（组合数量）、`businessTime`、`ecUpdateTime`、`remark`、`id`/`taskId`（K3中间表，未推送为空）、`status`（0/1/2）、`failMessage`、`sendStatusName`、`cuTypeName`。

**数据分布（逐月/逐年探测，两个账套）**：2019~2026 每年 1~12 月、dateType=1/4、accountSetId 分别 `663af71a38117c` / `65684ab38fec9e`，`total` 全部为 **0**；不带日期/不带账套也为 0。→ 本环境该单据无源数据。

### 1.2 查询条件逐框全表（逐框 / 逐下拉）

| # | 筛选项 | 控件类型 | 数据源 | 实测选项 / 说明 / 请求体字段 |
|---|---|---|---|---|
| 1 | 仓库 | 多选下拉（全选 + 搜索，`v-selec-wrapper`） | **`POST /fcs/api/web/common/queryWarehouse`** body `{"accountSetId":"","keywords":""}` → `result:[{value:"4PX_ASSWE", text:"4PX_ASSWE - TSTEST"}]` | 全选 / `4PX_ASSWE - TSTEST`；实测选中并搜索 → **`warehouseCodes:["4PX_ASSWE"]`**（**只传 code，不传名称**；请求体无 warehouseNames） |
| 2 | 推送状态 | 多选下拉（全选 + 搜索框） | **`GET /fcs/api/web/adsAssembleApp/getSendStatusOptions`** → `[{value:"0",text:"未推送"},{value:"1",text:"推送成功"},{value:"2",text:"推送失败"}]` | 全选 / 未推送 / 推送成功 / 推送失败；实测选「未推送」→ **`sendStatus:[0]`**（数字数组，前端 `Number(o.value)`） |
| 3 | 出库类型 | 多选下拉（全选 + 搜索框） | **`GET /fcs/api/web/adsAssembleApp/getCuTypeOptions`** → `[{value:"1",text:"新组装"},{value:"2",text:"拆分"}]` | 全选 / 新组装 / 拆分；实测选「新组装」→ **`cuType:["1"]`**（字符串数组） |
| 4 | 仓库SKU（属性） | 单选下拉（紧邻值输入框左侧） | 前端枚举（searchData 写死）`[{value:"0",label:"仓库SKU"},{value:"1",label:"产品名称"}]` | 0 仓库SKU（默认）/ 1 产品名称；实测选「产品名称」→ `otherSkuAttr:"1"`（后端：0 按 warehouse_sku_group IN 精确，1 按 product_title LIKE '%值%' 模糊） |
| 5 | 仓库SKU（值） | **多行查询弹层**（textarea，placeholder「一行一项，回车键换行，请勿输入空行」+ 清 空 / 关 闭 / 搜 索） | 手输（本地过滤，无选项接口） | 弹层输入 `26000009150120481` 点「搜 索」→ 筛选条出现 `26000009150120481` 标签；页面搜索 → **`otherSkuValue:["26000009150120481"]`**（数组，一行一项） |
| 6 | 单据编号（属性） | 单选下拉 | 前端枚举 `[{value:"5",label:"单据编号"},{value:"13",label:"出库单号"}]` | 5 单据编号（默认）/ 13 出库单号；实测选「出库单号」→ **`otherAttr:"13"`**（后端：5 按 bill_no IN，13 按 cu_code IN） |
| 7 | 单据编号（值） | **多行查询弹层**（同上） | 手输（本地过滤） | 弹层输入 `CKD202607` 点「搜 索」→ 页面搜索 → **`otherValue:["CKD202607"]`**（实测与 `otherAttr:"13"` 同时带出） |
| 8 | 业务时间（类型 + 范围） | 单选下拉（业务时间/更新时间） + 日期范围选择器（双月面板，最多跨 3 个月） | **`GET /fcs/api/web/adsAssembleApp/getDateTypeOptions`** → `[{value:"1",text:"业务时间"},{value:"4",text:"更新时间"}]` | 实测选「更新时间」→ **`dateType:"4"`**；`startDate`/`endDate` 带时分秒（`YYYY-MM-DD HH:mm:ss`，默认上月整月） |
| 9 | 搜 索 | 按钮 | 前端 | 触发列表接口（`pageNo:1,pageSize:20`），并把当前条件写入 searchParams |
| 10 | 重 置 | 按钮 | 前端 | 清空全部筛选并**立即重新搜索**：实测恢复 `warehouseCodes:[]`、`sendStatus:[]`、`cuType:[]`、`otherAttr:"5"`、`otherValue:[]`、`otherSkuValue:[]`、`dateType:"1"`、日期回 2026-11 整月（注：实测重置后偶发 `otherSkuValue` 仍保留上次值，属前端 form 残留，重新搜索即清） |
| 11 | 自定义列 | 弹层 | **`POST /fcs/api/web/pageColumns/getConfig`** body `{"pageKey":"zzcStkAssembleApp"}` | 返回空配置；弹层「自定义列设置 / 选择列表字段 / 全选 / 取消全选 / 反选 / 字段清单 / 已选列表字段排序 / 恢复默认 / 取 消 / 确 定」 |
| 12 | 导出 | 图标按钮（`.bulk-button .icon-wrap` 内 `svg use #icon-erp-download`，tooltip「导出」） | fcsExport | 见 §四 |
| 13 | 行「明细」 | 操作列文字链接（`color:#1e5af9`） | `POST /fcs/api/web/adsAssembleApp/getAssembleAppDetail` | 无数据行未触发；见 §6.1 |

> 其余组合验证：多条件同时生效时请求体全部带出（实测已同时验证 `warehouseCodes`、`sendStatus`、`cuType`、`otherSkuAttr:1 + otherSkuValue`、`otherAttr:13 + otherValue`、`dateType:4`；随后点击「重置」全部清空并重新请求）。

### 1.3 页面列（默认列 12 项 + 固定选择列）与字段映射

| 列 | 前端 field | 取值 / 说明 |
|---|---|---|
| 勾选 | checkbox | 固定左侧；`checkboxChange` 同步 `selectedListData`（补 `sendStatus` 字符串、`fcsBillNo=kdBillNo`） |
| 推送状态 | sendStatus（slot） | `sendStatusName`；`status===2` 时额外 tooltip「失败原因：{failMessage}」 |
| 单据编号 | kdBillNo | 接口 `kdBillNo` |
| 出库单号 | cuCode | tooltip 展示 |
| 出库类型 | cuTypeName | 1 新组装 / 2 拆分（后端按 cuType 转文案） |
| 组合产品SKU | warehouseSkuGroup | tooltip |
| 组合产品名称 | productTitle | tooltip |
| 组合数量 | quantity | 右对齐 |
| 仓库 | warehouseDesc | 双层展示「名称：{warehouseDesc} / 编码：{warehouseCode}」 |
| 业务时间 | businessTime | tooltip |
| 更新时间 | ecUpdateTime | 直接文本 |
| 备注 | remark | tooltip |
| 操作 | handle（fixed right） | 「明细」链接 → 打开 AssembleAppDetail 弹窗 |

### 1.4 初始化加载接口（切到本 tab 时实测，抓包 `d0d197fcf64e4:n48~n57`）

| 顺序 | 接口 | 方法 | 说明 |
|---|---|---|---|
| 1 | `fcs/web/adsAssembleApp/getSendStatusOptions` | GET | 推送状态选项 |
| 2 | `fcs/web/adsAssembleApp/getCuTypeOptions` | GET | 出库类型选项 |
| 3 | `fcs/web/adsAssembleApp/getDateTypeOptions` | GET | 时间类型选项 |
| 4 | `fcs/web/common/queryWarehouse` | POST | 仓库下拉，body `{"accountSetId":"","keywords":""}` |
| 5 | `fcs/web/pageColumns/getConfig` | POST | 自定义列配置，body `{"pageKey":"zzcStkAssembleApp"}` |
| 6 | `saasfcs /fcs/api/adsAssembleApp/getAssembleAppList` | POST | 列表查询（默认上月 → total 0） |

### 1.5 列表行字段（VO 全量 17 个）

`cuCode, kdBillNo, cuType, warehouseId, warehouseCode, warehouseDesc, warehouseSkuGroup, productTitle, quantity, businessTime, ecUpdateTime, remark, id, taskId, status, failMessage, sendStatusName, cuTypeName`（`sendStatusName`/`cuTypeName` 为后端 getter 派生；本次 records 为空，无样例值）。

---

## 二、勾选「推送金蝶」（单按钮，无下拉）

### 2.1 按钮形态与前端逻辑（bundle `index-ee370ad6.js` 核实）

- 组件 `AssembleApp`：`billType:"ZzcStkAssembleApp"`，`fieldKey:"zzcStkAssembleApp"`。
- 模板：`<Button onClick=handlePushKindee>推送金蝶</Button>`；无下拉选项、无 billType 选择。
- `handlePushKindee()`：
  - **有勾选**：过滤 `sendStatus!=="1"` 的行；若全是成功则 warn「已选择单据均为推送成功状态，无需重复推送」；否则 `dataPushToKindee("/adsAssembleApp/pushByRecord", rows, {accountSetId, billType, taskSource:1, kdBillNos:[...kdBillNo], wareHouseCode:[...warehouseCode]})`。
  - **无勾选**：`dataPushToKindee("/adsAssembleApp/pushByRecord", [], {accountSetId, billType, taskSource:1, pushCondition: JSON.stringify({...searchParams, pageNo:1, pageSize:1000})}, true)` → **按当前查询条件推单**。
- 成功弹窗：`title:"推送金蝶"`，内容「已创建推单任务：{x}」（有选中时是 result 数组 join(",")；按条件模式直接显示 result），按钮「复制任务编号 / 取消」→ 点复制后 `copy` 并 `search()` 刷新列表。
- 目标接口域名是 **`fcs.eccang.com`（老工程）**，路径 `/fcs/api/web/adsAssembleApp/pushByRecord`（**不是** `fcsBillTaskList/add/task`）。

### 2.2 实测请求 / 响应（不勾选 → 按条件推送）

抓包：`d0d197fcf64e4:n195 / n198 / n200 / n202 / n205`（点击 4 次均发同一请求；最后一次 body 见下）：
```json
POST https://fcs.eccang.com/fcs/api/web/adsAssembleApp/pushByRecord
{"accountSetId":"663af71a38117c","billType":"ZzcStkAssembleApp","taskSource":1,
 "pushCondition":"{\"accountSetId\":\"663af71a38117c\",\"startDate\":\"2026-11-01 00:00:00\",\"endDate\":\"2026-11-30 23:59:59\",\"dateType\":\"4\",\"sendStatus\":[0],\"cuType\":[\"1\"],\"warehouseCodes\":[],\"otherAttr\":\"13\",\"otherValue\":[\"CKD202607\"],\"otherSkuAttr\":\"0\",\"otherSkuValue\":[\"26000009150120481\"],\"pageNo\":1,\"pageSize\":1000}"}
```
（注：上例 pushCondition 中 otherSkuValue 为之前残留的 SKU 值、`dateType` 为当时选中的更新时间。）
**响应**：
```json
{"code":"saas.api.error.code.9999","success":true,"message":null,"responseId":"179746397276110369fcff6dc41f5ae938bf6d159b0c9"}
```
- 因为 `success:true` 但 `message:null`，前端 `this.$message.error(_)` 弹出**空白错误 toast**（实测页面无文字提示，也无推单任务弹窗）。
- 无数据可推，**没有生成推单任务编号**。

### 2.3 代码层（勾选路径 & 后端处理，未实测）

- 选中行推单 body：`{accountSetId, billType:"ZzcStkAssembleApp", taskSource:1, kdBillNos:["<kdBillNo>",...], wareHouseCode:["<warehouseCode>",...]}`。
- 后端（老工程 `AdsAssembleAppServiceImpl.addTask`）按 `BillTypeMappingEnum.ZZC_STK_ASSEMBLE_APP_MAPPING`（mappingCode `ZzcStkAssembleApp`，名「组装拆卸单 》组装拆卸单」，K3BillType `STK_ASSEMBLE_APP`）生成任务 → MQ `ZZC_STK_ASSEMBLY_TASK/PUSH` 队列 → `ZzcStkAssembleAppTaskHandler` 取 FCS 源表主/子表数据 + 校验填充 → 推金蝶组装拆卸单（主表+子件分录）→ 写 `k3_ads_assemble_app` / `k3_ads_assemble_app_entry`。
- 返回 `result` 为推单任务编号（其它 tab 为单元素数组；本接口按条件返回字符串，勾选时数组 join），页面弹「已创建推单任务：{编号}」。

---

## 三、删除金蝶单据（前端拦截实测 + 源码路径）

### 3.1 实测（无数据场景）

- 页面点击「删除金蝶单据」→ 无勾选 → 前端直接 `this.$message.warn("请选择要删除的单据!")`（实测捕获文本「请选择要删除的单据!」），**不发任何请求**。
- 源码：
  - `handleDeleteKindee(){ if(!this.selectedListData.length) return this.$message.warn("请选择要删除的单据!"); this.deletePushDataRecord("/adsAssembleApp/deleteK3DocNum", this.selectedListData, {accountSetId:this.accounts, taskSource:1}); }`
  - `deletePushDataRecord(url, rows, options)`：
    - 若 `rows.length && 没有 sendStatus==="1" 的行` → confirm「无请求数据 / 已选择单据,无推送成功单据，无法【删除金蝶单据】」，不发请求；
    - 否则 `options.deleteList = [{billType: this.billType, kdBillNos: rows.filter(sendStatus==="1").map(fcsBillNo)}]`；
    - 确认弹窗：「确定删除金蝶单据？/ 点击【确定】后，将删除这部分推送成功的单据，单据推送状态变回未推送」→ 点确定后二次提示「正在删除金蝶单据 / 因删除金蝶单据需要调用金蝶服务，故删除速度也会受服务影响，请您在10分钟后再刷新单据推动状态（我知道了）」→ `POST /fcs/api/web/adsAssembleApp/deleteK3DocNum`。
  - **注意：本页没有「不勾选按条件删除」分支**（与其它 tab 的 xxxDeleteCondition 不同）。
- 后端（新工程 `FcsAdsAssembleAppAPIServiceImpl.deleteK3DocNum`）：只处理 `deleteList`，逐项用 `GalaxyFromId.STK_ASSEMBLE_APP` + `billNoList` 调 `kdBillFacade.deleteBill()`；成功则删 K3 中间表记录 `deleteRecordByBillNo` → 查 taskId → `handleTaskStatus(ZZC_STK_ASSEMBLE_APP_MAPPING, taskId)` 回退推送状态；汇总返回 `DelBillNoVo`（total/success/fail/notExist 及清单），页面弹「删除金蝶单据结果 / 已删除{n}条」（失败行可复制）。

---

## 四、下载（导出文件已交付）

### 4.1 两步链路

1. **导出**：前端 `handleReport(t="FCS_ADS_ASSEMBLY")` → `{accountSetId, exportTypes:["FCS_ADS_ASSEMBLY"], params: JSON.stringify(handleParams())}` → `POST https://fcs.eccang.com/fcs/api/web/export/fcsExport`。
   - ⚠️ 实测页面点击导出图标（`.bulk-button .icon-wrap` / VOM「erp download」）多次未捕获到网络请求（推测受组件 `isReport` 状态或事件传递影响）；随后按同一前端契约在页面内（带 `x-access-token` + `authorization` 双头）直调 `fcsExport` 成功，得到 `result:"c4573e27429f4ebf8d60b8e052689927"`（uniqueId）。直调时只带 x-access-token 会返回「请您先登录」，必须同时带 `authorization`。
2. **取文件**：`POST https://base-api.eccang.com/api/v1/download-center/task/c4573e27429f4ebf8d60b8e052689927`，header **`authorization: <token>`**（body `{}`）→ `data.id=2169334`、`name="组装拆卸"`、`fileName="组装拆卸20261217073907.xlsx"`、`fileType="xlsx"`、`status="已完成"`、`fileOssUrl` → 下载。

### 4.2 交付文件

- 文件：`库存明细账-组装拆卸-20261217073907.xlsx`（3586 B）。
- 结构：**1 行表头 / 16 列 / 0 条数据**（当前环境无组装拆卸源数据）。
- 导出列（16 列，顺序）：
  `推送状态 | 单据编号 | 出库单号 | 出库类型 | 组合产品SKU | 组合产品名称 | 组合数量 | 子产品SKU | 子产品名称 | 子产品数量 | 仓库代码 | 仓库 | 业务时间 | 更新时间 | 备注 | 推送失败原因`
- 对比页面列：导出把「子产品SKU / 子产品名称 / 子产品数量」「仓库代码」摊平（取明细子件维度），并把「操作」列换成「推送失败原因」。
- 时间格式：导出为本地时间（+8），页面接口时间为 UTC（与其它 tab 一致）。

---

## 五、切换账套（右上角下拉）

- 下拉：`.ratel-profit-tabs-extra-content` 内首个 `.ratel-profit-select`，当前文本 `金蝶云星空 - qiwai`；选项（`.ratel-profit-select-item-option`）：`金蝶云星空 - qiwai`、`金蝶云星空 - 65684ab38fec9e`。
- 实测：切到 `65684ab38fec9e` → 不发接口；点「搜索」→ 抓包 `d0d197fcf64e4:n265` 请求体 `accountSetId:"65684ab38fec9e"`（`startDate/endDate` 仍 2026-11，`dateType:"1"`，`total=0`）；随后切回 `qiwai` 并重新搜索，右上角恢复「金蝶云星空 - qiwai」。

---

## 六、接口总表与其它

### 6.1 本次涉及的去重接口（11 个）

| # | 域名+路径 | 方法 | 用途 | 实测状态 |
|---|---|---|---|---|
| 1 | `fcs.eccang.com/fcs/api/web/adsAssembleApp/getSendStatusOptions` | GET | 推送状态下拉 0/1/2 | ✅ |
| 2 | `fcs.eccang.com/fcs/api/web/adsAssembleApp/getCuTypeOptions` | GET | 出库类型下拉 1/2 | ✅ |
| 3 | `fcs.eccang.com/fcs/api/web/adsAssembleApp/getDateTypeOptions` | GET | 时间类型 1/4 | ✅ |
| 4 | `fcs.eccang.com/fcs/api/web/common/queryWarehouse` | POST | 仓库下拉 `{accountSetId:"",keywords:""}` | ✅ |
| 5 | `fcs.eccang.com/fcs/api/web/pageColumns/getConfig` | POST | 自定义列 `{pageKey:"zzcStkAssembleApp"}` | ✅ |
| 6 | `saasfcs.eccang.com/fcs/api/adsAssembleApp/getAssembleAppList` | POST | 列表主查询 | ✅（total 0） |
| 7 | `fcs.eccang.com/fcs/api/web/adsAssembleApp/pushByRecord` | POST | 推送金蝶（按条件/按单） | ✅（按条件，响应 9999/message null） |
| 8 | `fcs.eccang.com/fcs/api/web/adsAssembleApp/deleteK3DocNum` | POST | 删除金蝶单据（仅 deleteList） | ⛔ 未触发（前端拦截：无勾选） |
| 9 | `fcs.eccang.com/fcs/api/web/adsAssembleApp/getAssembleAppDetail` | POST | 行「明细」子件弹窗 | ⛔ 无数据行未触发（代码契约） |
| 10 | `fcs.eccang.com/fcs/api/web/export/fcsExport` | POST | 导出 `exportTypes:["FCS_ADS_ASSEMBLY"]` | ✅（页面内直调） |
| 11 | `base-api.eccang.com/api/v1/download-center/task/{uniqueId}` | POST | 下载中心取文件链接 | ✅（authorization 头） |

### 6.2 八个 tab 横向对照（更新到组装拆卸）

| tab | 列表接口（saasfcs） | 列表 body 特殊字段 | 推送接口 / billType | 删除条件键 / 方式 | 导出 exportTypes | 数据（qiwai 默认/实测窗口） |
|---|---|---|---|---|---|---|
| 采购入库 | adsPurchase/getFcsAdsPurchaseList | — | fcsBillTaskList/add/task · CcrStkInStock | ccrDeleteCondition | FCS_ADS_PURCHASE | 有 |
| 销售出库 | adsSalesOrders/getFcsAdsSalesOrdersList | — | add/task · XscSalOutStock | xscDeleteCondition | FCS_ADS_SALES_ORDERS | 有 |
| 销售退货 | adsReturnOrders/getFcsAdsReturnOrdersList | — | add/task · XstSalReturnStock | xstDeleteCondition | FCS_ADS_RETURN_ORDERS | 有（更新时间口径） |
| 头程出库 | adsFirstShippingOut/getFcsAdsFirstShippingOutList | — | add/task · TccStkTransferOut | tccDeleteCondition | FCS_ADS_FIRST_SHIPPING_OUT | 有 |
| 头程入库 | adsFirstShippingIn/getFcsAdsFirstShippingInList | 数据源/金蝶单据枚举/k3BillTypeList | add/task · 3 个 billType | 条件或 deleteList | FCS_ADS_FIRST_SHIPPING_IN | 有 |
| 其他出库 | adsMisDeliveryOrders/getOtherFcsAdsFirstShippingOutList | hideLimit、outWarehouseCodes、sendStatus、dataSourceList、shipTypeList、stpodIsCombination、otherSkuAttr/Value、otherAttr/Value、dateType | add/task · QtcStkMisdelivery | qtcDeleteCondition / deleteList | FCS_ADS_MIS_DELIVERY | 有 |
| 其他入库 | adsMiscellaneous/getOtherFcsAdsFirstShippingInList | hideLimit、receiveTypeList、outWarehouseCodes/Names、dataSourceList、stpodIsCombination、other*、dateType | add/task · QtrStkMiscellaneous | qtrDeleteCondition / deleteList | FCS_ADS_MISCELLANEOUS | 有 |
| **组装拆卸** | **adsAssembleApp/getAssembleAppList** | **无 hideLimit；warehouseCodes、sendStatus、cuType、otherAttr/Value、otherSkuAttr/Value、dateType** | **adsAssembleApp/pushByRecord · ZzcStkAssembleApp（老工程，支持按条件）** | **仅 deleteList（不勾选直接拦截）；deleteK3DocNum** | **FCS_ADS_ASSEMBLY** | **全时段 0（无数据）** |

### 6.3 注意 / 遗留

- 数据缺失：本环境 `fcs_ads_assemble_and_disassemb_orders`（及 `fcs_ads_assemble_and_disassemb_order_detail`）为空，所有账套/时间/日期类型 total=0；需在真实有数据的环境才能验证勾选推单、推单编号、删除回退、明细弹窗。
- 推送接口是组装拆卸专属的 `/adsAssembleApp/pushByRecord`（老工程），与其它 tab 的 `/fcsBillTaskList/add/task` 不同；按条件推送时 body 带 `pushCondition` 字符串（`pageNo:1,pageSize:1000`），响应 result 可能是字符串。
- 推送无数据时后端返回 `{code:"saas.api.error.code.9999",success:true,message:null}`，前端弹出空白 error toast —— 这是前端拿 `message` 当错误提示但为 null 的缺陷表现。
- 导出图标在当前环境多次点击未出网（`isReport` 状态），直调 `fcsExport` 需同时带 `x-access-token` 与 `authorization` 两个头；下载中心任务查询则只要 `authorization` 头。
- 自定义列 pageKey = `zzcStkAssembleApp`（区别于其它 tab 的 `fcsAdsXxx` 命名）。
- 本页 `出库类型` 下拉实际是「组装/拆分」类型（后端字段 cuType），不是仓库出库单类型。
- 行「明细」列调用 `getAssembleAppDetail` 时前端传 `{billNo, cuCode, warehouseSkuGroup, accountSetId}`（后端 DTO 定义字段为 `cuCode` + `warehouseSkuGroup`，billNo 为兼容前端多传字段）。
