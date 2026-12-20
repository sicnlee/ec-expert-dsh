# 金蝶云星空 — 库存明细账 · 采购入库：逐操作接口记录

> **包内运行时契约（kingdee-compass / F 域）**：本文件归属 `ec-yecai-center` 专家团金蝶云星空域，由 `yecai-kingdee-representative` 承接。`<entryId>` 为原实操入口占位，文中账套 / 单据 / 任务编号均为演示数据，不代表当前租户；写操作（推送金蝶、删除金蝶单据、配对 / 取消配对、自动配对开关、批量导入）必须先说明影响面并二次确认。凭据一律经 `skills/yecai-routing/scripts/yecai_secure_call.py` 注入，任何情况下不得把真实 token / 密码 / 密钥写入对话、日志或交付物。

> 来源：易仓 ERP「财务 → 库存明细账 → 采购入库」页面逐项实操捕获。
> 页面 URL：`https://home.eccang.com/entry/<entryId>/ERP/fms#/kingdee/inventory-detail`（如意版演示环境）。
> 捕获方式：浏览器网络请求录制（bsk debug + network），请求/响应体脱敏（JWT/OSS 签名不落明文）。记录时间：2026-12-16。
> 演示账套：`accountSetId=663af71a38117c`（金蝶云星空 - qiwai）；另有账套 `65684ab38fec9e`（见 §5 切换账套）。
> ⚠️ 数据特点：**该账套采购入库数据集中在 2026-01**（默认业务时间 2026-11 查不到数据），演示推送用单据 `CCR20260130000000625`（仓库 BIAOZHUN 无锡智能，供应商 天彬33）。

## 〇、关键结论（先读）

1. **两域名并存**：`saasfcs.eccang.com`=新工程（列表 `adsPurchase/*`、推送等主操作），`fcs.eccang.com`=老工程（`web/export/*`、`web/fcsBillTaskList/*`）。前缀 `https://<域名>/fcs/api/`；另有 `base-api.eccang.com/api/v1/download-center/*` 下载中心。
2. **查询维度与其它模块不同**：业务时间是"**月份范围**"选择器（开始月份/结束月份，如 2026-01 ~ 2026-01），不是日期范围；`dateType`=1 业务时间 / 2 更新时间。
3. **推送金蝶会返回推单任务编号**：`result[0]` 即任务 ID（本次 `2133186266984570880`），务必回传给用户。
4. **删除金蝶单据有前置校验**：只能删"推送成功"的单据；勾选未推送单据会报"已选择单据，无推送成功单据，无法【删除金蝶单据】"，不发接口请求。本次演示账套未授权金蝶、无推送成功行，删除接口未能实操抓包，已从代码层确认路径与请求体（见 §3.2）。
5. **下载走两步**：①`fcsExport`（exportTypes=`FCS_ADS_PURCHASE`）拿异步任务 ID → ②`download-center/task/{uniqueId}` 轮询到"已完成"，取 `fileOssUrl` 下载 xlsx。
6. **切换账套**（用户说的"切换讨账"=右上角账套下拉）：两个账套 qiwai(663af71a38117c) / 65684ab38fec9e，切换后 `accountSetId` 变化，需重新点搜索。

---

## 一、查询条件（逐框 / 逐下拉，用户要求全覆盖）

### 1.1 列表主查询：`POST /fcs/api/adsPurchase/getFcsAdsPurchaseList`（saasfcs）
请求体（默认 2026-11 空数据版）：
```json
{"pageNo":1,"pageSize":20,"startDate":"2026-11-01 00:00:00","endDate":"2026-11-30 23:59:59",
 "dateType":"1","is1688Order":"","operater":"","otherSkuAttr":"0","otherSkuValue":[],
 "otherAttr":"4","otherValue":[],"purchaseCompanys":[],"suppliers":[],"warehouseCodes":[],
 "accountSetId":"663af71a38117c","sendStatus":[]}
```
- 有数据版：`startDate=2026-01-01 00:00:00`、`endDate=2026-01-31 23:59:59`（1月有20+条）。
- 筛选"推送成功"后 `sendStatus:[1]`（0=未推送 / 1=推送成功 / 失败对应值未单独验证）。
- 响应 `data.records[]` 关键字段：`billNo`（单据编码 CCR…）、`warehouseCode`/`warehouseDesc`（仓库编码/名称）、`productBarcode`/`productTitle`（产品）、`supplierCode`/`supplierName`（供应商）、`poCode`（采购单号）、`receivingCode`（入库单号）、`putawayCode`（上架单号）、`pdPutawayQty`（变动数量）、`currencyCode`（币种）、`userCode`/`userName`（操作人）、`pdPutawayTimeBj`（业务时间）、`popIdSk`（记录唯一键）。

### 1.2 查询条件逐框全表（用户强调"每一个框、每个下拉选项"）

| # | 筛选项 | 控件类型 | 数据源 | 实测选项 / 说明 |
|---|---|---|---|---|
| 1 | 到货仓库 | 多选下拉 | 初始化缓存（无独立接口） | 全选 + `4PX_ASSWE - TSTEST`（checkbox + 全选，本账套1个仓库） |
| 2 | 推送状态 | 多选下拉 | 前端枚举 | 全选 / 未推送 / 推送成功 / 推送失败（选"推送成功"→ `sendStatus:[1]`） |
| 3 | 供应商 | 多选下拉 | `POST /common/querySupplier`（同源，初始化缓存） | 全选 + `20260706ZXOI - 1gggg` / `FS20250313001 - 星鸿电子科技有限公司`（与供应商配对同源） |
| 4 | 采购公司 | 多选下拉 | 异步加载（显示"查询中…"后为空） | 全选 + **暂无数据**（本账套该维度无选项；qiwai 与 65684ab 两账套均无） |
| 5 | 1688订单 | 多选下拉 | 前端枚举 | 全选 / 否 / 是（`is1688Order`） |
| 6 | 操作人 | 文本框 | 手输 | `placeholder=请输入操作人` → `operater` |
| 7 | 仓库SKU | 下拉+搜索 | **本地过滤**（输入关键字无新请求） | `otherSkuAttr=0` + `otherSkuValue:[]`；输入"SKU"显示"暂无数据"（该账套无匹配） |
| 8 | 采购单号 | 下拉+搜索 | 本地过滤（同类） | `otherAttr=4` + `otherValue:[]`，"请输入（支持模糊搜索）" |
| 9 | 业务时间 | 月份范围选择器 | 按天/按月切换 | 开始月份/结束月份（如 2026-01~2026-01）；`dateType`=1 业务时间/2 更新时间（右上角下拉切换） |
| 10 | 自定义列 | 弹出勾选 | 前端 | 全选/取消 + 38 列（推送状态/单据编码/到货仓库/仓库编码/…/备注/推送失败原因） |

> 下拉为自定义多选 `checkbox + 全选`；搜索维度类（仓库SKU/采购单号）输入关键字**不发请求**，本地过滤。

---

## 二、勾选"推送金蝶"★（返回推单任务编号）

`POST /fcs/api/web/fcsBillTaskList/add/task`（fcs 老工程，@CheckToken）
请求体（勾选单据 CCR20260130000000625，仓库 BIAOZHUN）：
```json
{"kdBillNos":["CCR20260130000000625"],
 "accountSetId":"663af71a38117c","taskSource":1,
 "wareHouseCode":["BIAOZHUN"],"billType":"CcrStkInStock",
 "pushCondition":"{\"startDate\":\"2026-01-01 00:00:00\",\"endDate\":\"2026-01-31 23:59:59\",\"dateType\":\"1\",\"is1688Order\":\"\",\"operater\":\"\",\"otherSkuAttr\":\"0\",\"otherSkuValue\":[],\"otherAttr\":\"4\",\"otherValue\":[],\"purchaseCompanys\":[],\"suppliers\":[],\"warehouseCodes\":[],\"accountSetId\":\"663af71a38117c\",\"sendStatus\":[],\"page\":1,\"pageSize\":20}"}
```
- 字段：`kdBillNos`=勾选单据编码数组、`wareHouseCode`=仓库编码数组、`billType`=`CcrStkInStock`（采购入库）、`taskSource`=1、`pushCondition`=当前查询条件 JSON 串。
- 响应：`{"code":"200",...,"result":["2133186266984570880"]}` —— **推单任务编号在 `result[0]`**，页面弹窗"已创建推单任务：…"并附"复制任务编号"按钮。
- 推送是**异步任务**：推送后列表该行状态仍显示"未推送"，需到「云星空任务」查看任务执行结果。
- ★ 实操回传：本次推单任务编号 = **2133186266984570880**（用户要求推送时把任务编号返回）。

---

## 三、删除金蝶单据（用户称"删除金蝶单价"）

### 3.1 前端校验（实操命中）
勾选"未推送"单据点删除 → 弹窗"**无请求数据：已选择单据，无推送成功单据，无法【删除金蝶单据】**"，**不发接口请求**。删除只针对"推送成功"（`sendStatus=1`）的单据。本次演示账套显示"未授权金蝶账套"、列表无推送成功行，故未能实操触发删除接口。

### 3.2 删除接口（代码层确认，未实操抓包）
`POST /fcs/api/adsPurchase/deleteK3DocNum`（新工程 saasfcs，路径前缀同列表；老工程 `FcsAdsPurchaseController` 同源实现，@CheckToken）
- 来源：`<代码工程 ec-fcs>/.../FcsAdsPurchaseController.java` `@PostMapping("/deleteK3DocNum")`，notes="删除采购入库单推送记录"。
- 请求体 `FcsAdsDeleteContainerPo`：`{companyCode(后端从token注入), accountSetId, taskSource, deleteList:[{billType, kdBillNos}], ccrDeleteCondition, ...}`。
  - `deleteList[].billType`=`CcrStkInStock`、`kdBillNos`=待删金蝶单据编码数组。
- 同族接口：`POST /adsPurchase/pushByRecord`（按单据推送，`BillTaskPo`）。

---

## 四、下载（导出当前筛选结果）★文件已下载

### 4.1 发起导出
`POST /fcs/api/web/export/fcsExport`（fcs 老工程）
请求体（412字符）：
```json
{"accountSetId":"663af71a38117c","exportTypes":["FCS_ADS_PURCHASE"],
 "params":"{\"startDate\":\"2026-11-01 00:00:00\",\"endDate\":\"2026-11-30 23:59:59\",\"dateType\":\"1\",...}"}
```
- `exportTypes=["FCS_ADS_PURCHASE"]`（采购入库专用，区别于其它 tab 的 FCS_*）；`params`=当前查询条件 JSON 串。
- 响应：`result`=异步任务 uniqueId（本次 `4f1a0180d9be4b03823b0006fc2bcbea`）。

### 4.2 下载中心取文件
`POST https://base-api.eccang.com/api/v1/download-center/task/{uniqueId}`（OPTIONS 预检 + POST）
- 首次响应：`status="处理中"`，`fileOssUrl=""`。
- 完成后响应：`status="已完成"`、`fileType="xlsx"`、`fileName="采购入库20261216205011.xlsx"`、`fileOssUrl` + `fileOssUrlList`（带签名的 OSS 链接，域名 `ec-zt-sz-fcs.oss-cn-shenzhen.aliyuncs.com/fcsAdsPurchase/`，含 Expires/Signature，有时效）。
- 页面提示"下载文件准备完成"后可点"立即下载"或直接取 `fileOssUrl`。

### 4.3 已下载文件（两份）
- `库存明细账-采购入库-20261216205011.xlsx`（HTTP 200，3.8KB）——⚠️ 第一份是**默认11月空数据**导出，只有表头无数据行。
- `库存明细账-采购入库-20261216211340.xlsx`（HTTP 200）——✅ 第二份是**2026-01 全月数据**，71 条数据行。uniqueId=`e6e677963c9d4402971493809555af0b`。
  - 关键观察：刚推送的单据 `CCR20260130000000625` 在此文件中状态为"**推送失败**"（推送是异步任务，演示账套未授权金蝶 → 任务失败；文件末列"推送失败原因"记录原因）。其余单据多为"未推送"。
- 表头（38列）：推送状态 | 单据编码 | 到货仓库 | 仓库编码 | 采购单状态 | 上架单号状态 | 产品名称 | 仓库SKU | SellerSKU | FNSKU | 海外仓SKU | 品类 | 品牌 | 供应商 | 供应商编码 | 变动数量 | 币种 | 采购成本 | 含税单价 | 采购单价 | 税率 | 操作人 | 上架单号 | 入库单号 | 采购单号 | 1688订单 | 支付单号 | 参考号 | 网采单号 | 采购公司 | 结算方式 | 支付方式 | 是否赠品 | 业务时间 | 更新时间 | 备注 | 推送失败原因。

---

## 五、切换账套（用户说的"切换讨账"——右上角下拉）★

右上角单选下拉"金蝶云星空 - {账套}"（rc-select，class `ratel-profit-select`），点开有 2 个账套：
- `金蝶云星空 - qiwai`（accountSetId=663af71a38117c）——有采购入库数据（1月）。
- `金蝶云星空 - 65684ab38fec9e`（accountSetId=65684ab38fec9e）——数据为空。
- 切换**不发独立接口**（前端状态切换），切换后列表请求体 `accountSetId` 变化，需重新点「搜索」才加载新账套数据。
- ⚠️ 账套下拉是 React 受控组件，直接改 DOM value 不生效，需用真实点击（mousedown+mouseup）选中 option。

---

## 六、接口速查表（去重）

| # | 操作 | 方法 | 路径 | 域名 |
|---|---|---|---|---|
| 1 | 列表查询 | POST | /adsPurchase/getFcsAdsPurchaseList | saasfcs |
| 2 | 推送金蝶（建推单任务） | POST | /web/fcsBillTaskList/add/task | fcs |
| 3 | 删除金蝶单据（代码层） | POST | /adsPurchase/deleteK3DocNum | saasfcs/fcs |
| 4 | 按单据推送（代码层） | POST | /adsPurchase/pushByRecord | fcs |
| 5 | 发起导出 | POST | /web/export/fcsExport（FCS_ADS_PURCHASE） | fcs |
| 6 | 下载中心查任务 | POST | /api/v1/download-center/task/{uniqueId} | base-api |

> 前缀：fcs/saasfcs 接口为 `https://<域名>/fcs/api/...`；download-center 为 `https://base-api.eccang.com/api/v1/...`。

## 七、观察与待验证

- **业务时间默认是月份范围**（2026-11），演示数据实际在 2026-01——查不到数据时先换月份，别急着判定"无数据"。
- 推送返回任务编号在 `result[0]`（本次 **2133186266984570880**），用户要求回传；推送是异步，列表状态不会立刻变。稍后导出文件显示该单据变为"推送失败"（演示账套未授权金蝶所致）。
- 删除金蝶单据必须先筛"推送成功"；本次因账套未授权金蝶、无推送成功行，删除接口未实操抓包（代码层路径+请求体已确认）。
- 采购公司下拉两账套均"暂无数据"；仓库SKU/采购单号为本地过滤（输入不发请求）。
- 账套下拉、日期月份选择器均为 React 受控组件，驱动需用真实点击而非 DOM value 赋值。
- 所有凭据脱敏；本次推送为演示环境写操作（任务 2133186266984570880），未推送真实金蝶账套数据（账套未授权）。
