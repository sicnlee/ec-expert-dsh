# 金蝶云星空 — 库存明细账 · 其他出库：逐操作接口记录

> **包内运行时契约（kingdee-compass / F 域）**：本文件归属 `ec-yecai-center` 专家团金蝶云星空域，由 `yecai-kingdee-representative` 承接。`<entryId>` 为原实操入口占位，文中账套 / 单据 / 任务编号均为演示数据，不代表当前租户；写操作（推送金蝶、删除金蝶单据、配对 / 取消配对、自动配对开关、批量导入）必须先说明影响面并二次确认。凭据一律经 `skills/yecai-routing/scripts/yecai_secure_call.py` 注入，任何情况下不得把真实 token / 密码 / 密钥写入对话、日志或交付物。

> 来源：易仓 ERP「财务 → 库存明细账 → 其他出库」页面逐项实操捕获。
> 页面 URL：`https://home.eccang.com/entry/<entryId>/ERP/fms#/kingdee/inventory-detail`（<entryId> 如意版演示环境；进入默认停在「采购入库」tab，需手动切到「其他出库」tab，即 10 个业务 tab 的第 6 个）。
> 捕获方式：浏览器网络请求录制（bsk debug + network）；请求/响应体脱敏（JWT / OSS 签名不落明文）。记录时间：2026-12-17。
> 演示账套：`accountSetId=663af71a38117c`（金蝶云星空 - qiwai）；另账套 `65684ab38fec9e`（金蝶云星空 - 65684ab38fec9e）。
> ⚠️ 数据提示：默认 2026-11 为 0 条；实测数据从 **2024-04 到 2026-07** 都有，2026-08 以后无数据。示例窗口取 **2026-05-01 ~ 2026-06-30（业务时间 dt=1）= 15 条**。
> ⚠️ **「隐藏不推送的单据」默认勾选（hideLimit=1）→ 这 15 条全是 sendStatus=0（未推送），会被隐藏到 total=0；必须取消勾选（hideLimit=0）才能看到数据。**

---

## 〇、关键结论（先读）

1. **两域名并存**：`saasfcs.eccang.com`=新工程（列表 `/adsMisDeliveryOrders/getOtherFcsAdsFirstShippingOutList`、账套 `/authorization/list`）；`fcs.eccang.com`=老工程（下拉 `web/adsMisDeliveryOrders/getQTCDataSourceList`、`web/adsMisDeliveryOrders/getQTCShipList`、推送 `web/fcsBillTaskList/add/task`、删除 `web/adsMisDeliveryOrders/deleteK3DocNum`、导出 `web/export/fcsExport`）；下载中心 `base-api.eccang.com/api/v1/download-center/task/{uniqueId}`。前缀 `https://<域名>/fcs/api/`。
2. **列表接口 = `POST /fcs/api/adsMisDeliveryOrders/getOtherFcsAdsFirstShippingOutList`（saasfcs）**；前端组件名 `OtherOutboundOrder`、`fieldKey=fcsAdsMisDelivery`、`deleteType=qtcDeleteCondition`、`billType=QtcStkMisdelivery`。单据编码 `fcsBillNo`（**QTC** 开头，如 `QTC20260626000000188`）。
3. **请求体多一个 `hideLimit`**：勾选「隐藏不推送的单据」= `1`（默认，实测该窗口 total=0），取消勾选 = `0`（实测 15 条）。其余结构与头程出库/入库同构（无 operater/sellers/k3BillTypeList，多了 `shipTypeList` / `stpodIsCombination`）。
4. **推送金蝶 = 单个按钮（不是下拉菜单）**，唯一 billType = **`QtcStkMisdelivery`**；按「勾选 + 条件」一起推：`kdBillNos` = 勾选中 `sendStatus!=="1"` 的 `fcsBillNo`、`wareHouseCode` = 同过滤的 `toWarehouseCode`、`pushCondition` = 整组筛选条件 JSON（含 page/pageSize）；第 4 参 `true` 表示**未勾选也能按条件推**。请求 `POST /fcs/api/web/fcsBillTaskList/add/task`，响应 `result:["<推单任务编号>"]`，页面弹窗「推送金蝶 / 已创建推单任务：{编号} / 取 消  复制任务编号」。**本次推单编号：`2133254294728302592`**（见 §2）。
5. **删除金蝶单据**：前端 `deletePushDataRecord` 先校验：勾选里没有 `sendStatus==="1"` 的 → 弹「无请求数据 / 已选择单据,无推送成功单据，无法【删除金蝶单据】」（实测命中，**未发请求**）；**不勾选**（空选）→ 按条件删：`{accountSetId, taskSource:1, qtcDeleteCondition:{...当前筛选条件...}}`（实测已真实发出，返回 `result.total=0`，弹「已删除 0 条」）；有推送成功单据勾选时 → `deleteList:[{billType:"QtcStkMisdelivery", kdBillNos:[...sendStatus==='1' 的 fcsBillNo]}]`（代码层）。
6. **下载走两步**：① `fcsExport`（`exportTypes:["FCS_ADS_MIS_DELIVERY"]`，`params`=筛选条件 JSON 字符串）拿 `result`（uniqueId=`8d7226613ed84581a6fee137cc949cc5`）→ ② `download-center/task/{uniqueId}` 取 `fileOssUrl`、`fileName=其他出库20261217013906.xlsx`。**本次导出 19 列 / 15 条**（已交付）。
7. **切换账套**（右上角下拉）：2 个账套 qiwai(`663af71a38117c`) ↔ `65684ab38fec9e`；切换本身不发接口，重新点「搜索」后请求体 `accountSetId` 变成新账套（两个账套同一窗口均为 15 条）。
8. **sendStatus 枚举**（前端）：`0=未推送`、`1=推送成功`、`2=推送失败`（数组值，数字）；示例窗口 15 条 `sendStatus="0"`，导出全部显示"未推送"。推单为异步任务，本次推送后重新搜索该行仍显示"未推送"（未回写）。
9. **日期筛选**：`datePickType` 下拉 `1=业务时间 / 4=更新时间`；月份范围选择器**最多跨 3 个月**（同前几个 tab，开始月 + 3 个月内可选）。
10. **数据源**：`GET /fcs/api/web/adsMisDeliveryOrders/getQTCDataSourceList` → `0=FBA头程`、`1=出库单管理`（源码映射 `{0:"FBA头程",1:"出库单管理"}`；实测选「FBA头程」→ `dataSourceList:["0"]`）。
11. **出库类型**：`GET /fcs/api/web/adsMisDeliveryOrders/getQTCShipList` → 页面 11 项：借用 / 领用 / 不良品 / 盘亏 / 退货 / 良品换货 / 次品换良品 / 良品转次品 / 其他 / 线下销售 / 新组装。⚠️ **请求 `shipTypeList` 发的是中文 label 文本（实测 `["借用"]`），不是 value**（`e.shipList.map(a=>a.label)`）。

---

## 一、查询条件（逐框 / 逐下拉全覆盖）

### 1.1 列表主查询：`POST /fcs/api/adsMisDeliveryOrders/getOtherFcsAdsFirstShippingOutList`（saasfcs）

**有数据版**（2026-05-01~06-30，业务时间，取消隐藏）：
```json
{"pageNo":1,"pageSize":20,"hideLimit":0,"shipTypeList":[],"startDate":"2026-05-01 00:00:00","endDate":"2026-06-30 23:59:59",
 "stpodIsCombination":[],"dataSourceList":[],"otherSkuAttr":"0","otherSkuValue":[],"otherAttr":"5","otherValue":[],
 "outWarehouseCodes":[],"dateType":"1","accountSetId":"663af71a38117c","sendStatus":[]}
```
→ **total=15**（1 页 20 条）。默认（2026-11，hideLimit=1）→ total=0。

响应：`{"code":"200","message":"true","data":{"records":[…],"pageNo":1,"pageSize":20,"total":15}}`
- 行对象共 **76 个字段**（见 §1.5）。
- 关键字段：`fcsBillNo`/`billNo`（QTC…）、`sendStatus`、`billType`（推送后回写）、`k3BillName`、`typeName`（出库类型）、`dataSource`、`fromWarehouseCode/Desc`、`toWarehouseCode/Desc`、`productTitle`、`productBarcode`（仓库SKU）、`stpodPlatformBarcode`（SellerSKU）、`fnsku`、`stpodThirdBarcode`（海外仓SKU）、`stpodIsCombination`（0/1）、`pdPutawayQty`（变动数量）、`shipCode`（出库单号，形如 `CU38426062530001`）、`stpoCode`（计划单号）、`serviceNumber`（货件单号）、`pdPutawayTime`（业务时间）、`mcCreateTime`（更新时间）、`remark`、`failMessage`。

### 1.2 查询条件逐框全表（逐框 / 逐下拉）

| # | 筛选项 | 控件类型 | 数据源 | 实测选项 / 说明 / 请求体字段 |
|---|---|---|---|---|
| 1 | 发货仓库 | 多选下拉(全选+搜索) | 仓库下拉接口（同头程入库 `POST /fcs/api/web/common/queryWarehouse`） | 全选 / `4PX_ASSWE - TSTEST`（value=`4PX_ASSWE`）→ **`outWarehouseCodes:["4PX_ASSWE"]`**（注意控件 prop 名叫 inWarehouseCodes，发出的是 outWarehouseCodes） |
| 2 | 推送状态 | 多选下拉(全选) | 前端枚举 | 全选 / 未推送(0) / 推送成功(1) / 推送失败(2) → `sendStatus:[0]`（数字数组，实测选未推送 → `[0]`） |
| 3 | 数据源 | 多选下拉(全选) | **`GET /fcs/api/web/adsMisDeliveryOrders/getQTCDataSourceList`** | 全选 / `FBA头程`(0) / `出库单管理`(1) → `dataSourceList:["0"]`（实测选 FBA头程） |
| 4 | 出库类型 | 多选下拉(全选) | **`GET /fcs/api/web/adsMisDeliveryOrders/getQTCShipList`** | 全选 / 借用 / 领用 / 不良品 / 盘亏 / 退货 / 良品换货 / 次品换良品 / 良品转次品 / 其他 / 线下销售 / 新组装 → **`shipTypeList:["借用"]`（发中文 label）** |
| 5 | 组合产品 | 多选下拉(全选) | 前端枚举 `[{value:"0",label:"否"},{value:"1",label:"是"}]` | 全选 / 否 / 是 → `stpodIsCombination:["1"]`（实测选 是） |
| 6 | 仓库SKU（属性） | 单选下拉 | 前端枚举 `[{0:仓库SKU},{1:SellerSKU},{2:FNSKU}]`（**无 3 海外仓SKU**） | 0 仓库SKU / 1 SellerSKU / 2 FNSKU → `otherSkuAttr`（默认 `"0"`；实测选 SellerSKU → `"1"`） |
| 7 | 仓库SKU（值） | **多行查询**弹层（textarea，placeholder「一行一项，回车键换行，请勿输入空行」+ 清 空 / 关 闭 / 搜 索） | 手输（本地） | 输入 `XHSLCWG08` → **`otherSkuValue:["XHSLCWG08"]`**（数组，一行一项） |
| 8 | 单据编号（属性） | 单选下拉 | 前端枚举 `[{5:单据编号},{9:计划单号},{7:货件单号},{13:出库单号}]` | 5 单据编号（默认） / 9 计划单号 / 7 货件单号 / 13 出库单号 → `otherAttr`（实测选计划单号 → `"9"`） |
| 9 | 单据编号（值） | 多行查询（同上） | 手输（本地） | 输入 `QTC202606` → **`otherValue:["QTC202606"]`** |
| 10 | 业务时间 | 月份范围选择器（可切按天/按月，最多跨 3 个月） + 类型下拉 | 前端组件 | 类型下拉 `1=业务时间 / 4=更新时间` → `dateType`；实测选「更新时间」→ `dateType:"4"`；`startDate`/`endDate` |
| 11 | 隐藏不推送的单据 | checkbox（**默认勾选**） | 前端状态 | 勾选= `hideLimit:1`（**实测该窗口 total=0**）/ 取消勾选= `hideLimit:0`（15 条）；勾选变化会立即触发一次搜索 |
| 12 | 搜 索 / 重 置 | 按钮 | 前端 | 搜索触发列表接口；重置恢复默认（日期回到 2026-11、hideLimit 恢复 true、各类下拉清空） |
| 13 | 自定义列 | 弹层（全选/取消全选/反选 + 字段勾选 + 已选列表字段排序） | **`POST /fcs/api/web/pageColumns/getConfig`** body `{"pageKey":"fcsAdsMisDelivery"}` | 本次返回空配置 `{"pageKey":null,"pageValue":null,"sortValue":null}`；页面默认 17 列（见 §1.3） |
| 14 | 导出 | 图标按钮（`.bulk-button .icon-wrap`，tooltip「导出」） | fcsExport | 见 §四 |

> 其余组合验证：多条件同时选中时请求体全部带出（实测组合：`shipTypeList:["借用"]`、`dataSourceList:["0"]`、`stpodIsCombination:["1"]`、`outWarehouseCodes:["4PX_ASSWE"]`、`sendStatus:[0]`、`otherSkuAttr:"1"`、`otherAttr:"9"`）。

### 1.3 页面默认列（17 列）与字段映射

| 列名 | 字段（源码） |
|---|---|
| 推送状态 | `sendStatus` |
| 单据编码 | `opRecordId`（显示 `fcsBillNo`） |
| 发货仓库 | `fromWarehouseDesc` |
| 数据源 | `dataSource`（0 FBA头程 / 1 出库单管理） |
| 出库类型 | `typeName` |
| 产品名称 | `productTitle` |
| 仓库SKU | `productBarcode` |
| SellerSKU | `stpodPlatformBarcode` |
| FNSKU | `fnsku` |
| 是否组合产品 | `stpodIsCombination`（0 否 / 1 是） |
| 变动数量 | `pdPutawayQty` |
| 出库单号 | `shipCode` |
| 计划单号 | `stpoCode` |
| 货件单号 | `serviceNumber` |
| 业务时间 | `pdPutawayTime` |
| 更新时间 | `mcCreateTime` |
| 备注 | `remark` |

### 1.4 初始化加载接口（切到本 tab / 页面 mounted）

`getQTCDataSourceList`（数据源选项）、`getQTCShipList`（出库类型选项）、`getFcsWarehousesPageList`（发货仓库选项）、`getFields`→`pageColumns/getConfig`（自定义列）、随后列表 `getOtherFcsAdsFirstShippingOutList`。

### 1.5 列表行字段（76 个，实测接口返回）

`stpodIdSk, stpodId, fromWarehouseId, fromWarehouseCode, fromWarehouseDesc, fromWarehouseCountry, toWarehouseId, toWarehouseCode, toWarehouseDesc, toWarehouseCountry, productId, productBarcode, productTitle, productTitleEn, stpodThirdBarcode, stpodPlatformBarcode, fnsku, dataSource, typeName, userAccount, platformUserName, sellerId, pdPutawayQty, pdPutawayTime, productWeight, productNetWeight, productVolume, productWeightVolume, currencyCode, unitShippingFee, unitTariffFee, unitProspectOtherFee, unitRealityShippingFee, unitRealityTariffFee, unitRealityOtherFee, receivingCode, tbCode, stpoCode, serviceNumber, trackingNumber, spCode, spName, scCode, scName, smCode, smName, userCode, userName, stpoDeliverTimeBj, stpoDeliverTimeSite, md5ShippingIn, billOrderNo, counterNo, stpodIsCombination, remark, totalFee, realityTotalFee, ecUpdateTime, ecCreateTime, mcCreateTime, companyCode, pdStatus, putawayCode, dataType, billNo, fcsBillNo, billType, k3BillType, k3BillName, sendStatus, sendStatusSource, handRemark, handRemarkStr, currencyCodeStr, currencyCodeReality, failMessage`

### 1.6 数据定位（逐月探测）

直连探测 2024-01 ~ 2026-12 × `dateType`=1/4（不带 hideLimit）：
- 命中月份（每月 total，dt=1 业务 / dt=4 更新）：
  - 2024-04 (14,0)、2024-08 (0,14)、2024-11 (25,0)、2024-12 (10,0)
  - 2025-01 (8)、02 (9)、03 (20,25)、04 (16,10)、05 (12,8)、06 (6,9)、07 (3,20)、08 (8,16)、09 (16,12)、10 (14,6)、11 (7,3)、12 (10,8)
  - 2026-01 (12,16)、02 (3,14)、03 (7,7)、04 (4,10)、05 (8,12)、06 (7,3)、07 (0,26)
- 2024-01~03、2024-05~07、2026-08~12 全部 0。**数据覆盖 2024-04 ~ 2026-07**。
- 本次实操窗：2026-05-01 ~ 2026-06-30（业务时间 dt=1）→ **15 条**（全部 sendStatus=0 未推送）。
- 同窗口把类型切「更新时间」（dt=4）→ 仍 15 条（排序不同）。

---

## 二、勾选「推送金蝶」（单按钮，无下拉）

### 2.1 按钮形态与前端逻辑
- 按钮：`推送金蝶`（**普通按钮，无下拉菜单**，旁边是「删除金蝶单据」）。
- 源码调用：
```js
dataPushToKindee("/fcsBillTaskList/add/task",
  selectedListData,
  { kdBillNos: selectedListData.filter(f=>f.sendStatus!=="1").map(f=>f.fcsBillNo),
    accountSetId, taskSource: 1,
    wareHouseCode: selectedListData.filter(f=>f.sendStatus!=="1").map(f=>f.toWarehouseCode),
    billType: "QtcStkMisdelivery",
    pushCondition: JSON.stringify({...searchParams, page, pageSize}) },
  true /* 未勾选也可按条件推 */)
```
- 未勾选（空选）也会按条件推送（第 4 参=true）；若选中全是 `sendStatus==="1"` → 弹「无请求数据 / 已选择单据,都是推送成功的单据，无法【推送金蝶】」。
- 点击后弹「推送单据中 / 正在执行，稍等片刻」，成功弹「推送金蝶 / 已创建推单任务：{编号} / 取 消  复制任务编号」。

### 2.2 请求 / 响应契约（勾选 1 条实测，抓包 `dbac3c4286702:n180`）
`POST https://fcs.eccang.com/fcs/api/web/fcsBillTaskList/add/task`
```json
{
  "kdBillNos": ["QTC20260626000000188"],
  "accountSetId": "663af71a38117c",
  "taskSource": 1,
  "wareHouseCode": [""],
  "billType": "QtcStkMisdelivery",
  "pushCondition": "{\"hideLimit\":0,\"shipTypeList\":[],\"startDate\":\"2026-05-01 00:00:00\",\"endDate\":\"2026-06-30 23:59:59\",\"stpodIsCombination\":[],\"dataSourceList\":[],\"otherSkuAttr\":\"0\",\"otherSkuValue\":[],\"otherAttr\":\"5\",\"otherValue\":[],\"outWarehouseCodes\":[],\"dateType\":\"1\",\"accountSetId\":\"663af71a38117c\",\"sendStatus\":[],\"page\":1,\"pageSize\":20}"
}
```
响应：
```json
{"code":"200","success":true,"message":"true","responseId":"17974424324577908556164a14203b05e1012a88c3b6e","result":["2133254294728302592"]}
```
- 勾选那条单据：`fcsBillNo=QTC20260626000000188`、`sendStatus="0"`、`billType=null`、`toWarehouseCode=""` → 所以 `wareHouseCode:[""]`。
- 推送后（等 5s 再点搜索）该行仍显示「未推送」（推单异步执行、状态未回写）；导出文件同样全部「未推送」。
- 页面弹窗实测文案：`推送金蝶 | 已创建推单任务：2133254294728302592 | 取 消  复制任务编号`。

### 2.3 ★ 本次推单任务编号（已回传用户）
| # | 单据类型（按钮） | billType | 勾选 | 推单任务编号 |
|---|---|---|---|---|
| 1 | 推送金蝶 | `QtcStkMisdelivery` | 勾选 `QTC20260626000000188`（kdBillNos 带出，wareHouseCode=[""]） | **2133254294728302592** |

---

## 三、删除金蝶单据（前端校验 + 按条件删除实测）

### 3.1 勾选 1 条（未推送）→ 被前端拦截（实测）
- 勾选 `QTC20260626000000188`（`sendStatus="0"`）→ 点「删除金蝶单据」→ 弹窗：
  **「无请求数据 / 已选择单据,无推送成功单据，无法【删除金蝶单据】/ 我知道了」**，**未发请求**。

### 3.2 不勾选（空选）→ 按条件删除（实测抓包 `dbac3c4286702:n191`）
1. 弹确认框：「确定删除金蝶单据？」/「点击【确定】后，将删除这部分推送成功的单据，单据推送状态变回未推送」/ 取消、确定。
2. 点「确定」→ 发请求：
`POST https://fcs.eccang.com/fcs/api/web/adsMisDeliveryOrders/deleteK3DocNum`
```json
{
  "accountSetId": "663af71a38117c",
  "taskSource": 1,
  "qtcDeleteCondition": {
    "hideLimit": 0, "shipTypeList": [], "startDate": "2026-05-01 00:00:00", "endDate": "2026-06-30 23:59:59",
    "stpodIsCombination": [], "dataSourceList": [], "otherSkuAttr": "0", "otherSkuValue": [],
    "otherAttr": "5", "otherValue": [], "outWarehouseCodes": [], "dateType": "1",
    "accountSetId": "663af71a38117c", "sendStatus": []
  }
}
```
响应：
```json
{"code":"200","success":true,"message":"true","responseId":"17974425543192e0d95f91a984fe29c56252f04b7966e",
 "result":{"total":0,"success":0,"fail":0,"notExistCount":0,"failBillNo":[],"notExistList":[]}}
```
→ 页面弹「已删除0条 / 知道了」。

### 3.3 有推送成功单据勾选时（源码层）
- `deletePushDataRecord(url, selectedListData, {accountSetId, taskSource:1})` → 因 payload 无 `deleteList` 属性，前端自动补：
```json
"deleteList": [{"billType": "QtcStkMisdelivery", "kdBillNos": ["<选中里 sendStatus==='1' 的 fcsBillNo>"]}]
```
- 即：**有勾选→按单据（deleteList）；空选→按条件（qtcDeleteCondition = 当前 searchParams）**。
- 说明：演示账套推送后仍为「未推送」，无 sendStatus=1 的单据，所以「按单据删除」未实测（上面已测得按条件删除的请求/响应）。

---

## 四、下载（导出文件已交付）

### 4.1 两步链路
① 点导出图标（`.bulk-button .icon-wrap`，tooltip「导出」）→ `POST https://fcs.eccang.com/fcs/api/web/export/fcsExport`
```json
{
  "accountSetId": "663af71a38117c",
  "exportTypes": ["FCS_ADS_MIS_DELIVERY"],
  "params": "{\"hideLimit\":0,\"shipTypeList\":[],\"startDate\":\"2026-05-01 00:00:00\",\"endDate\":\"2026-06-30 23:59:59\",\"stpodIsCombination\":[],\"dataSourceList\":[],\"otherSkuAttr\":\"0\",\"otherSkuValue\":[],\"otherAttr\":\"5\",\"otherValue\":[],\"outWarehouseCodes\":[],\"dateType\":\"1\",\"accountSetId\":\"663af71a38117c\",\"sendStatus\":[]}"
}
```
- 响应：`result` = uniqueId `8d7226613ed84581a6fee137cc949cc5`。

② `POST https://base-api.eccang.com/api/v1/download-center/task/8d7226613ed84581a6fee137cc949cc5`
- 响应 `data`：`id=2169249`、`systemCode=fms`、`companyCode=ec2009226441`、`uniqueId=8d7226613ed84581a6fee137cc949cc5`、`name=其他出库`、`moduleName=金蝶`、`methodName=库存明细账`、`fileType=xlsx`、`fileName=其他出库20261217013906.xlsx`、`status=已完成`、`fileOssUrl`（OSS 签名链接，不落明文）。

### 4.2 交付文件
`库存明细账-其他出库-20261217013906.xlsx`（5665 B）
- **16 行**（表头 + 15 条数据）、**19 列**。
- 表头：推送状态 / 单据编码 / 发货仓库编码 / 发货仓库名称 / 数据源 / 出库类型 / 产品名称 / 仓库SKU / SellerSKU / FNSKU / 是否组合产品 / 变动数量 / 出库单号 / 计划单号 / 货件单号 / 业务时间 / 更新时间 / 备注 / 推送失败原因。
- 样例：
  - `未推送 | QTC20260626000000188 | -- | -- | 出库单管理 | 良品换货 | 塑料储物罐八件套 | XHSLCWG08 | -- | -- | 否 | 1015 | CU38426062530001 | -- | -- | 2026-06-25 15:39:52 | 2026-07-06 13:53:04 | -- | --`
  - `未推送 | QTC20260623000000186 | 141321312 | 暮光测试 | 出库单管理 | 其他 | 连衣裙 | 26000005080219011 | -- | -- | 否 | 4 | CU65926062230001 | -- | -- | 2026-06-22 15:28:48 | 2026-07-06 13:53:04 | -- | --`
- 15 条全部「未推送」，推送失败原因列均为 `--`。
- 说明：同一行的时间在**页面/接口是 UTC（如业务时间 07:39:52、更新时间 05:53:04），导出文件为 +8 北京时间（15:39:52 / 13:53:04）**。

---

## 五、切换账套（右上角下拉）

- 控件：页面右上角第 1 个 `div.ratel-profit-select`（默认显示「金蝶云星空 - qiwai」）。
- 下拉 2 项（`.ratel-profit-select-item-option`，title 为「金蝶云星空 - <id>」，实际值为）：
  - `金蝶云星空 - qiwai` → `accountSetId=663af71a38117c`
  - `金蝶云星空 - 65684ab38fec9e` → `accountSetId=65684ab38fec9e`
- 切换本身**不发接口**；切换后重新搜索（抓包 `dbac3c4286702:n206`）：请求体 `accountSetId:"65684ab38fec9e"`，同窗口（2026-05~06，dt=1，hideLimit=0）**仍 15 条**；切回 qiwai 后恢复。
- ⚠️ 下拉选项是 `div.ratel-profit-select-item-option`（选项文本在 `.ratel-profit-select-item-option-content`，非 `p.text-content`），点击需 dispatch mousedown/up/click 到该 option 节点。

---

## 六、接口总表与其它

### 6.1 本次涉及的去重接口（10 个）
| # | 方法 | 接口（域名） | 用途 |
|---|---|---|---|
| 1 | POST | `fcs /fcs/api/web/common/queryWarehouse` | 发货仓库下拉（同头程入库，实测选项 4PX_ASSWE - TSTEST） |
| 2 | GET | `fcs /fcs/api/web/adsMisDeliveryOrders/getQTCDataSourceList` | 数据源下拉（FBA头程 / 出库单管理） |
| 3 | GET | `fcs /fcs/api/web/adsMisDeliveryOrders/getQTCShipList` | 出库类型下拉（11 项） |
| 4 | POST | `fcs /fcs/api/web/pageColumns/getConfig` | 自定义列配置（pageKey=`fcsAdsMisDelivery`，本次空配置） |
| 5 | POST | `saasfcs /fcs/api/authorization/list` | 账套下拉（accountSetId） |
| 6 | POST | `saasfcs /fcs/api/adsMisDeliveryOrders/getOtherFcsAdsFirstShippingOutList` | 列表主查询（含 hideLimit） |
| 7 | POST | `fcs /fcs/api/web/fcsBillTaskList/add/task` | 推送金蝶（`QtcStkMisdelivery`），`result[0]`=推单任务编号 |
| 8 | POST | `fcs /fcs/api/web/adsMisDeliveryOrders/deleteK3DocNum` | 删除金蝶单据（`qtcDeleteCondition` 按条件 / `deleteList` 按单据） |
| 9 | POST | `fcs /fcs/api/web/export/fcsExport` | 导出（`FCS_ADS_MIS_DELIVERY`） |
| 10 | POST | `base-api /api/v1/download-center/task/{uniqueId}` | 下载中心取文件 |

### 6.2 六个 tab 横向对照
| 项 | 采购入库 | 销售出库 | 销售退货 | 头程出库 | 头程入库 | **其他出库** |
|---|---|---|---|---|---|---|
| 列表接口 | `adsPurchase/getFcsAdsPurchaseList` | `adsSalesOrders/getFcsAdsSalesOrdersList` | `adsReturnOrders/getFcsAdsReturnOrdersList` | `adsFirstShippingOut/getFcsAdsFirstShippingOutList` | `adsFirstShippingIn/getFcsAdsFirstShippingInList` | **`adsMisDeliveryOrders/getOtherFcsAdsFirstShippingOutList`** |
| 单据号前缀 | CCR | XSC | XST | TCC | TCR | **QTC** |
| 推送方式 | 勾选单据 | 勾选单据 + 下拉(2 选 1) | 勾选单据(普通按钮) | 按条件推送 | 勾选单据 + 下拉(3 选 1) | **单按钮（勾选 + 按条件，true）** |
| billType | `CcrStkInStock` | `XscSalOutStock` | `XstSalReturnStock` | `TccStkTransferOut` | `TcrStkTransferIn` / `TcrStkTransferDirect` / `TcrStkInStock` | **`QtcStkMisdelivery`** |
| 删除条件 | `ccrDeleteCondition` | `xscDeleteCondition` | `xstDeleteCondition` | `tccDeleteCondition`(按条件) | `deleteList`(3 组 billType)（代码层） | **`qtcDeleteCondition`（空选按条件，实测）；勾选时 `deleteList`** |
| exportTypes | `FCS_ADS_PURCHASE` | `FCS_ADS_SALES_ORDERS` | `FCS_ADS_RETURN_ORDERS` | `FCS_ADS_FIRST_SHIPPING_OUT` | `FCS_ADS_FIRST_SHIPPING_IN` | **`FCS_ADS_MIS_DELIVERY`** |
| 数据位置 | 2026-01 | 2026-01 | 2026-01~03（dt=4） | 2024-04~06（dt=1） | 2024-01~2026-07 | **2024-04~2026-07；示例 2026-05~06** |
| 导出列数/行数 | 38 列 / 71 条 | 43 列 / 14 条 | 24 列 / 1 条 | 44 列 / 8 条 | 45 列 / 40 条 | **19 列 / 15 条** |
| 特殊筛选 | — | — | — | 数据源/头程单号等 | 数据源/金蝶单据/追踪单号 | **hideLimit（隐藏不推送，默认勾选）、出库类型(发label)、组合产品** |

### 6.3 注意 / 遗留
- 本页 **sendStatus 全部为 0（未推送）** → 「删除金蝶单据」勾选时被前端校验拦截（无推送成功单据）；「按条件删除」（未勾选）已实测发出并返回 total=0。若演示环境出现推送成功的单据（sendStatus=1），走 deleteList 按单据删除的请求体见 §3.3（源码推导，未实际抓包）。
- 推送金蝶后等待数秒再搜索，该单据仍显示「未推送」（异步任务未回写；演示账套未授权金蝶）。
- 「发货仓库」控件 prop 名为 `inWarehouseCodes`，但 `handleParams` 发出的 JSON 键为 `outWarehouseCodes`（历史命名）。
- 「出库类型」`shipTypeList` 发中文文本；「数据源」`dataSourceList` 发 value 字符串（0/1）；「推送状态」`sendStatus` 发数字数组（0/1/2）。
- 该页面「仓库SKU 属性」只有 3 项（0 仓库SKU / 1 SellerSKU / 2 FNSKU），没有头程入库页的 `3 海外仓SKU`。
- 日期选择器：日历从当前月回翻 6 格到 2026 年 5 月（左面板 5 月 / 右面板 6 月），左面板点 1 日、右面板点 30 日即可（跨 2 个月）；
- 实操技巧：表格行 checkbox 被隐藏（visibility hidden）→ 取 `$refs.vxeTable.$data.data` 的 row，调 `vxe.setCheckboxRow(row,true)` + 页面组件 `checkboxChange([row])` 同步 `selectedListData`；「多行查询」弹层：点击对应 select 后出现 textarea（placeholder「一行一项，回车键换行，请勿输入空行」），设值后点弹层「搜 索」按钮提交并关闭。
