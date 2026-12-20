# 金蝶云星空 — 库存明细账 · 销售退货：逐操作接口记录

> **包内运行时契约（kingdee-compass / F 域）**：本文件归属 `ec-yecai-center` 专家团金蝶云星空域，由 `yecai-kingdee-representative` 承接。`<entryId>` 为原实操入口占位，文中账套 / 单据 / 任务编号均为演示数据，不代表当前租户；写操作（推送金蝶、删除金蝶单据、配对 / 取消配对、自动配对开关、批量导入）必须先说明影响面并二次确认。凭据一律经 `skills/yecai-routing/scripts/yecai_secure_call.py` 注入，任何情况下不得把真实 token / 密码 / 密钥写入对话、日志或交付物。

> 来源：易仓 ERP「财务 → 库存明细账 → 销售退货」页面逐项实操捕获。
> 页面 URL：`https://home.eccang.com/entry/<entryId>/ERP/fms#/kingdee/inventory-detail`（如意版演示环境，进入后默认停在「采购入库」tab，需手动切到「销售退货」tab）。
> 捕获方式：浏览器网络请求录制（bsk debug + network），请求/响应体脱敏（JWT/OSS 签名不落明文）。记录时间：2026-12-16。
> 演示账套：`accountSetId=663af71a38117c`（金蝶云星空 - qiwai）；另有账套 `65684ab38fec9e`（见 §5 切换账套）。
> ⚠️ 数据特点：**业务时间(dateType=1)筛选全空（2025/2026 各月份窗口均为 0）**；只有把「业务时间」下拉切到「**更新时间**」(dateType=4) 才查到数据——2026-01~03 共 1 条：`XST20260324000005290`（数据源=亚马逊退货报告，仓库SKU VS002-1，实退数量 10，库存状态 SELLABLE，业务时间 2022-07-30 02:14:35，更新时间 2026-03-24 05:22:24）。该账套未授权金蝶，推送为异步任务且最终失败。

---

## 〇、关键结论（先读）

1. **两域名并存**（与采购入库/销售出库一致）：`saasfcs.eccang.com`=新工程（列表 `adsReturnOrders/*`），`fcs.eccang.com`=老工程（`web/export/*`、`web/fcsBillTaskList/*`、`web/common/*`、`web/store/*`）。前缀 `https://<域名>/fcs/api/`；下载中心 `https://base-api.eccang.com/api/v1/download-center/*`。
2. **列表接口 = `POST /fcs/api/adsReturnOrders/getFcsAdsReturnOrdersList`（saasfcs）**；单据编码 `fcsBillNo`，XST 开头。
3. **日期筛选有坑**：`dateType` 的取值——业务时间=`1`，**更新时间=`4`**（不是 2，这点与采购入库记录不同，按本模块实测）。演示账套只有 dateType=4 能查到数据。业务时间是"月份范围"选择器（开始月份/结束月份），右上角可切「按天 / 按月」；实测月范围最多跨 **3 个月**（选 1 月后 4 月及以后被置灰 disabled）。
4. **推送金蝶是普通按钮（无下拉菜单）**：点「推送金蝶」直接按 `billType=XstSalReturnStock` 创建推单任务，**推单任务编号在 `result[0]`**（本次 `2133216443110219776`），务必回传给用户。
5. **删除金蝶单据有前置校验**：只能删"推送成功"（`sendStatus=1`）单据；勾选未推送单据报"已选择单据,无推送成功单据，无法【删除金蝶单据】"，不发请求。本次演示账套筛选"推送成功"（`sendStatus:[1]`）返回 total=0，删除接口未能实操抓包，已从代码层确认路径与请求体（见 §3.2）。
6. **下载走两步**：①`fcsExport`（exportTypes=`FCS_ADS_RETURN_ORDERS`）拿 uniqueId → ②`download-center/task/{uniqueId}` 轮询到"已完成"，取 `fileOssUrl` 下载 xlsx。
7. **切换账套**（用户说的"切换讨账"=右上角账套下拉）：qiwai(663af71a38117c) / 65684ab38fec9e；切换本身不发列表接口（前端状态切换），需重新点「搜索」才加载新账套数据；切换后请求体 `accountSetId` 变化（已验证）。

---

## 一、查询条件（逐框 / 逐下拉，用户要求全覆盖）

### 1.1 列表主查询：`POST /fcs/api/adsReturnOrders/getFcsAdsReturnOrdersList`（saasfcs）
请求体（默认 2026-11 空数据版，`hideLimit` 默认 1）：
```json
{"pageNo":1,"pageSize":20,"hideZero":0,"hideLimit":1,"startDate":"2026-11-01 00:00:00","endDate":"2026-11-30 23:59:59",
 "accountSetId":"663af71a38117c","detailedDispositions":[],"dateType":"4",
 "otherSkuAttr":"0","otherSkuValue":[],"sendStatus":[],"otherAttr":"5","otherValue":[],
 "platformUsernames":[],"sellers":[],"warehouseCodes":[],"warehouseNames":[],"dataSourceList":[]}
```
- 有数据版：`startDate=2026-01-01 00:00:00`、`endDate=2026-03-31 23:59:59`、`dateType:"4"`（更新时间）、`hideLimit:0` → 1 条。
- 筛选"推送成功"：`sendStatus:[1]`（0=未推送 / 1=推送成功 / 推送失败对应值未单独验证；演示数据 sendStatus 为字符串 "0"=未推送）。
- 响应 `data.records[]` 共 **85 字段**，关键字段：`fcsBillNo`（单据编码 XST…）、`sendStatus`/`sendStatusSource`、`failMessage`（推送失败原因，如"没有匹配到金蝶客户"）、`roWarehouseCode`/`roWarehouseName`（退回仓库）、`dataFlag`（数据源）、`warehouseSku`/`warehouseSkuTitle`、`productSku`/`fnsku`、`ropQuantity`/`ropReceivedQty`（实退数量）、`currencyCode`、`unitPrice`/`unitTotalPrice`/`unitTaxPrice`（含税单价/单价/税费）、`detailedDisposition`（库存状态）、`roPutawayTime`/`roUpdateTime`/`roAddTime`（业务/更新/创建时间）、`roStatus`/`roType`（退货单状态/类型）、`roRefrenceNo`/`roCode`/`roReceivingCode`、`remark`（备注）、`roIsAll`、`productIsCombination`（是否组合产品）、`snCode` 等。

### 1.2 查询条件逐框全表（用户强调"每一个框、每个下拉选项"）

| # | 筛选项 | 控件类型 | 数据源 | 实测选项 / 说明 / 请求体字段 |
|---|---|---|---|---|
| 1 | 推送状态 | 多选下拉(checkbox+全选) | 前端枚举 | 全选 / 未推送 / 推送成功 / 推送失败（选"推送成功"→ `sendStatus:[1]`） |
| 2 | 退回仓库 | 多选下拉(checkbox+全选,带搜索) | `POST /fcs/api/web/common/queryWarehouse` | 全选 + `4PX_ASSWE - TSTEST`（本账套1个仓库）→ `warehouseCodes`/`warehouseNames` |
| 3 | 数据源 | 多选下拉(checkbox+全选,带搜索) | 前端枚举 | 全选 / 仓库退件 / 亚马逊退货报告 → `dataSourceList`；实测选"仓库退件"→ `["1"]`（亚马逊退货报告推测为 "2"，未单独验证） |
| 4 | 店铺 | 多选下拉(checkbox+全选,带搜索) | `POST /fcs/api/web/store/getFcsStoreList`（body `{"pageNo":1,"pageSize":10000}`） | 全选 + `amazon_test_01` / `test` / `YY-b2c手机专卖` / `ebay_test_01` / `ebay_test_02` / `shopee_test_02` / `shopee_test_01` / `lazada_test_02` / `lazada_test_011` / `aliexpress_test_02` / `aliexpress_test_01` → `sellers`（请求体另有 `platformUsernames`，两者并存，店铺映射以 sellers 为据） |
| 5 | 库存状态 | 多选下拉(checkbox+全选,带搜索) | `POST /fcs/api/web/common/getDetailedDispositions` | 全选 + `CARRIER DAMAGED` / `可用` / `SELLABLE` / `DEFECTIVE` / `CUSTOMER DAMAGED` / `DAMAGED` → `detailedDispositions` |
| 6 | 仓库sku | 下拉+搜索 | 本地过滤（输入关键字不发请求，已验证） | `otherSkuAttr=0` + `otherSkuValue:[]`，"请输入（支持模糊搜索）" |
| 7 | 单据编号 | 下拉+搜索 | 本地过滤（同类，已验证） | `otherAttr=5` + `otherValue:[]`，"请输入（支持模糊搜索）" |
| 8 | 业务时间 | 月份范围选择器（可切「按天/按月」）+ 类型下拉（业务时间/更新时间） | 前端组件 | 开始月份/结束月份（如 2026-01~2026-03，最多跨 3 个月）；类型：业务时间→`dateType:"1"`，**更新时间→`dateType:"4"`** |
| 9 | 隐藏单价为0的单据 | 勾选框（默认不勾） | 前端 | `hideZero`（0 不隐藏 / 1 隐藏） |
| 10 | 隐藏不推送的单据 | 勾选框（**默认勾选**） | 前端 | `hideLimit`（1 隐藏 / 0 不隐藏）；默认请求体 `hideLimit:1` |
| 11 | 自定义列 | 弹出勾选 | 前端 | 全选/取消 + 21 列（退回仓库/仓库编码/数据源/店铺名称/订单号/退件号/入库单号/仓库SKU/SellerSKU/FNSKU/序列号/是否组合产品/实退数量/币别/含税单价/单价/税费/库存状态/业务时间/更新时间/备注）；导出为 24 列（含推送状态/单据编码/推送失败原因） |

> 下拉为自定义多选 `checkbox + 全选`；本 tab 没有"操作人"文本框，也没有"平台 / 金蝶单据 / 是否样赠 / 有真实发货日"这些销售出库的筛选项。搜索维度类（仓库sku/单据编号）输入关键字**不发请求**，本地过滤。

### 1.3 初始化加载的下拉接口汇总（切换 tab 时一起请求）

| 接口 | 方法 | 域名 | 用途 |
|---|---|---|---|
| /fcs/api/web/common/queryWarehouse | POST | fcs | 退回仓库下拉 |
| /fcs/api/web/store/getFcsStoreList | POST | fcs | 店铺下拉 |
| /fcs/api/web/common/getDetailedDispositions | POST | fcs | 库存状态下拉 |
| /fcs/api/web/pageColumns/getConfig | POST | fcs | 自定义列配置 |

---

## 二、勾选"推送金蝶"★（返回推单任务编号）

`POST /fcs/api/web/fcsBillTaskList/add/task`（fcs 老工程，@CheckToken）

**操作路径**：勾选单据 → 点「推送金蝶」（普通按钮，无二级菜单）→ 弹窗"推送单据中"→ 完成后弹窗"已创建推单任务：{编号}"。

请求体（勾选单据 XST20260324000005290）：
```json
{"kdBillNos":["XST20260324000005290"],
 "accountSetId":"663af71a38117c","taskSource":1,
 "wareHouseCode":[null],"billType":"XstSalReturnStock",
 "pushCondition":"{\"hideZero\":0,\"hideLimit\":0,\"startDate\":\"2026-01-01 00:00:00\",\"endDate\":\"2026-03-31 23:59:59\",\"accountSetId\":\"663af71a38117c\",\"detailedDispositions\":[],\"dateType\":\"4\",\"otherSkuAttr\":\"0\",\"otherSkuValue\":[],\"sendStatus\":[],\"otherAttr\":\"5\",\"otherValue\":[],\"platformUsernames\":[],\"sellers\":[],\"warehouseCodes\":[],\"warehouseNames\":[],\"dataSourceList\":[],\"page\":1,\"pageSize\":20}"}
```
- 字段：`kdBillNos`=勾选单据编码数组、`wareHouseCode`=仓库编码数组、`billType`=`XstSalReturnStock`（销售退货单）、`taskSource`=1、`pushCondition`=当前查询条件 JSON 串（含 hideZero/hideLimit/dateType 等）。
- 注意：该行没有仓库（列表退回仓库为 `--`），所以 `wareHouseCode` 传 `[null]`。
- 响应：`{"code":"200","success":true,"message":"true","result":["2133216443110219776"]}` —— **推单任务编号在 `result[0]`**，页面弹窗"已创建推单任务：…"并附"复制任务编号"按钮。
- 推送是**异步任务**：推送后列表该行状态仍显示"未推送"，需到「云星空任务」查看任务执行结果。稍后导出文件显示该单据变为"推送失败"（演示账套未授权金蝶，failMessage=没有匹配到金蝶客户）。
- ★ 实操回传：本次推单任务编号 = **2133216443110219776**（用户要求推送时把任务编号返回）。

---

## 三、删除金蝶单据（用户称"删除金蝶单价"）

### 3.1 前端校验（实操命中）
勾选"未推送"单据点删除 → 弹窗"**无请求数据：已选择单据,无推送成功单据，无法【删除金蝶单据】**"，**不发接口请求**。删除只针对"推送成功"（`sendStatus=1`）的单据。
- 实操筛选"推送成功"（请求体 `sendStatus:[1]`）→ 响应 `records:[]`、`total:0`（演示账套未授权金蝶、无推送成功行），故未能实操触发删除接口。

### 3.2 删除接口（代码层确认，未实操抓包）
`POST /fcs/api/adsReturnOrders/deleteK3DocNum`（新工程 saasfcs + 老工程 fcs 均有实现，路径前缀同列表；@CheckToken）
- 来源：
  - 新工程 `<代码工程 ec-saas-fcs>/.../FcsAdsReturnOrdersController.java` `@PostMapping("/deleteK3DocNum")`，`@Operation(summary="删除销售退货单推送记录")`，入参 `FcsAdsDeleteContainerDto`。
  - 老工程 `<代码工程 ec-fcs>/.../FcsAdsReturnOrdersController.java` `@PostMapping("/deleteK3DocNum")`，notes="删除销售退货单推送记录"，入参 `FcsAdsDeleteContainerPo`。
- 请求体 `FcsAdsDeleteContainerPo/Dto`：`{companyCode(后端从token注入), accountSetId, taskSource, deleteList:[{billType, kdBillNos}], xstDeleteCondition, ...}`。
  - `deleteList[].billType`=`XstSalReturnStock`、`kdBillNos`=待删金蝶单据编码数组；`FcsAdsDeletePo` 字段 = `billType` + `kdBillNos: List<String>`。
  - **销售退货专用条件字段 = `xstDeleteCondition`**（类型 `FcsAdsReturnOrdersPo`）；区别于采购入库 `ccrDeleteCondition`、销售出库 `xscDeleteCondition`。容器 PO 还含 tcr/tcc/ysd/fys/qtr/qtc 等各单据族条件字段。
- 同族接口：`POST /adsReturnOrders/pushByRecord`（销售退货根据单据推送，入参 `BillTaskPo`；老工程有，新工程无）。

---

## 四、下载（导出当前筛选结果）★文件已下载

### 4.1 发起导出
`POST /fcs/api/web/export/fcsExport`（fcs 老工程）
请求体：
```json
{"accountSetId":"663af71a38117c","exportTypes":["FCS_ADS_RETURN_ORDERS"],
 "params":"{\"hideZero\":0,\"hideLimit\":0,\"startDate\":\"2026-01-01 00:00:00\",\"endDate\":\"2026-03-31 23:59:59\",\"accountSetId\":\"663af71a38117c\",\"detailedDispositions\":[],\"dateType\":\"4\",...}"}
```
- `exportTypes=["FCS_ADS_RETURN_ORDERS"]`（销售退货专用，区别于采购入库 `FCS_ADS_PURCHASE`、销售出库 `FCS_ADS_SALES_ORDERS`）；`params`=当前查询条件 JSON 串。
- 响应：`result`=异步任务 uniqueId（本次 `7a06a234751c4a448079ed81de5088f1`）。

### 4.2 下载中心取文件
`POST https://base-api.eccang.com/api/v1/download-center/task/{uniqueId}`（OPTIONS 预检 + POST）
- 响应 `data`：`name="销售退货"`、`moduleName="金蝶"`、`methodName="库存明细账"`、`fileType="xlsx"`、`fileName="销售退货20261216230841.xlsx"`、`status="已完成"`、`fileOssUrl`/`fileOssUrlList`（带签名的 OSS 链接，域名 `ec-zt-sz-fcs.oss-cn-shenzhen.aliyuncs.com/ec2009226441/fcsAdsReturnOrders/`，含 Expires/Signature，有时效）。
- 页面提示"下载文件准备完成 / 【销售退货】你可以选择'立即下载'或稍后在导出中心查看"，附「立即下载」按钮。

### 4.3 已下载文件
- `库存明细账-销售退货-20261216230841.xlsx`（HTTP 200，3957 字节）——✅ 2026-01~03（更新时间）数据：2 行（表头 + 1 条数据）。
  - 关键观察：刚推送的单据 `XST20260324000005290` 在文件中状态为"**推送失败**"、末列"推送失败原因"=`没有匹配到金蝶客户`。
  - 表头（24 列）：推送状态 | 单据编码 | 退回仓库 | 仓库编码 | 数据源 | 店铺名称 | 订单号 | 退件号 | 入库单号 | 仓库SKU | 序列号 | SellerSKU | FNSKU | 是否组合产品 | 实退数量 | 币别 | 含税单价 | 单价 | 税费 | 业务时间 | 库存状态 | 更新时间 | 备注 | 推送失败原因。
  - 数据行：`推送失败 | XST20260324000005290 | -- | -- | 亚马逊退货报告 | -- | 113-9002296-2474613 | -- | -- | VS002-1 | -- | ["VS002"] | ["X002JWO16H"] | 否 | 10 | -- | 0 | 0 | 0 | 2022-07-30 02:14:35 | SELLABLE | 2026-03-24 05:22:24 | -- | 没有匹配到金蝶客户`。

---

## 五、切换账套（用户说的"切换讨账"——右上角下拉）★

右上角单选下拉"金蝶云星空 - {账套}"（rc-select，class `ratel-profit-select`，DOM：`div.ratel-profit-select-single .ratel-profit-select-selector`），点开有 2 个账套：
- `金蝶云星空 - qiwai`（accountSetId=663af71a38117c）——有销售退货数据（更新时间 2026-01~03，1 条）。
- `金蝶云星空 - 65684ab38fec9e`（accountSetId=65684ab38fec9e）——切换后搜索同样 1 条（同一测试数据）。
- 切换**不发独立接口**（前端状态切换），切换后需重新点「搜索」才加载新账套数据；重新搜索后请求体 `accountSetId` 从 `663af71a38117c` 变为 `65684ab38fec9e`（已实测验证）。
- ⚠️ 账套下拉是 React 受控组件，直接改 DOM value 不生效，需真实点击（给 selector 加临时 id 后 bsk click，再用真实点击选 option）。

---

## 六、接口速查表（去重）

| # | 操作 | 方法 | 路径 | 域名 |
|---|---|---|---|---|
| 1 | 列表查询 | POST | /adsReturnOrders/getFcsAdsReturnOrdersList | saasfcs |
| 2 | 退回仓库下拉 | POST | /web/common/queryWarehouse | fcs |
| 3 | 店铺下拉 | POST | /web/store/getFcsStoreList | fcs |
| 4 | 库存状态下拉 | POST | /web/common/getDetailedDispositions | fcs |
| 5 | 自定义列配置 | POST | /web/pageColumns/getConfig | fcs |
| 6 | 推送金蝶（建推单任务） | POST | /web/fcsBillTaskList/add/task | fcs |
| 7 | 删除金蝶单据（代码层） | POST | /adsReturnOrders/deleteK3DocNum | saasfcs/fcs |
| 8 | 按单据推送（代码层） | POST | /adsReturnOrders/pushByRecord | fcs |
| 9 | 发起导出 | POST | /web/export/fcsExport（FCS_ADS_RETURN_ORDERS） | fcs |
| 10 | 下载中心查任务 | POST | /api/v1/download-center/task/{uniqueId} | base-api |

> 前缀：fcs/saasfcs 接口为 `https://<域名>/fcs/api/...`；download-center 为 `https://base-api.eccang.com/api/v1/...`。

---

## 七、三个库存明细账模块横向对照（速记）

| 维度 | 采购入库 | 销售出库 | 销售退货 |
|---|---|---|---|
| 列表接口 | adsPurchase/getFcsAdsPurchaseList | adsSalesOrders/getFcsAdsSalesOrdersList | adsReturnOrders/getFcsAdsReturnOrdersList |
| 单据编码前缀 | CCR | XSC | XST |
| 推送按钮 | 直接按钮 | 下拉按钮（发货通知单/销售出库单） | 直接按钮 |
| 推送 billType | CcrStkInStock | XscSalOutStock | XstSalReturnStock |
| 删除条件字段 | ccrDeleteCondition | xscDeleteCondition | xstDeleteCondition |
| 导出 exportTypes | FCS_ADS_PURCHASE | FCS_ADS_SALES_ORDERS | FCS_ADS_RETURN_ORDERS |
| 特色筛选项 | 到货仓库/供应商/采购公司/1688订单/采购单号 | 发货仓库/平台/店铺/金蝶单据/temu单价状态/是否样赠/有真实发货日/订单号 | 退回仓库/数据源/店铺/库存状态/单据编号 |
| 特殊勾选框 | 无 | 隐藏单价为0(hideZero) | 隐藏单价为0(hideZero) + 隐藏不推送(hideLimit，默认1) |

---

## 八、观察与待验证

- **日期类型很关键**：本模块业务时间 dateType=1 全空；更新时间 dateType=**4** 才有数据（2026-01~03 共 1 条）。查不到数据时先切「业务时间→更新时间」，同时注意默认勾选的「隐藏不推送的单据」(hideLimit=1) 会过滤掉数据。
- **月范围选择器最多跨 3 个月**（实测选1月后 4月及以后 disabled），想查全年需分段搜。
- 推送返回任务编号在 `result[0]`（本次 **2133216443110219776**），用户要求回传；推送是异步，列表状态不会立刻变，稍后导出文件显示该单据"推送失败"（演示账套未授权金蝶）。
- 删除金蝶单据必须先筛"推送成功"；本次因账套未授权金蝶、推送成功 total=0，删除接口未实操抓包（代码层路径+请求体已确认）。
- 「数据源」枚举值：仓库退件=`"1"`（已实测）；亚马逊退货报告的值未单独验证，推测为 `"2"`。
- 「店铺」映射 `sellers`（请求体同时有 platformUsernames，未逐项验证是否有联动）。
- 仓库sku/单据编号为本地过滤（输入不发请求）；账套下拉、日期月份选择器、业务时间类型下拉均为 React 受控组件，驱动需用真实点击/DOM click 事件而非 DOM value 赋值。
- 部分按钮位于超宽布局（窗口 1920 内页宽 3120），bsk 坐标点击可能取不到，改用 evaluate 的 DOM click 触发（已验证有效）。
- 所有凭据脱敏；本次推送为演示环境写操作（任务 2133216443110219776），未推送真实金蝶账套数据（账套未授权）。
