# 金蝶云星空 — 库存明细账 · 其他入库：逐操作接口记录

> **包内运行时契约（kingdee-compass / F 域）**：本文件归属 `ec-yecai-center` 专家团金蝶云星空域，由 `yecai-kingdee-representative` 承接。`<entryId>` 为原实操入口占位，文中账套 / 单据 / 任务编号均为演示数据，不代表当前租户；写操作（推送金蝶、删除金蝶单据、配对 / 取消配对、自动配对开关、批量导入）必须先说明影响面并二次确认。凭据一律经 `skills/yecai-routing/scripts/yecai_secure_call.py` 注入，任何情况下不得把真实 token / 密码 / 密钥写入对话、日志或交付物。

> 来源：易仓 ERP「财务 → 库存明细账 → 其他入库」页面逐项实操捕获。
> 页面 URL：`https://home.eccang.com/entry/<entryId>/ERP/fms#/kingdee/inventory-detail`（<entryId> 如意版演示环境；进入默认停在「采购入库」tab，需手动切到「其他入库」tab，即 10 个业务 tab 的第 7 个，面板 id `rc-tabs-0-panel-OtherInboundOrder`）。
> 捕获方式：浏览器网络请求录制（bsk debug + network）；请求/响应体脱敏（JWT / OSS 签名不落明文）。记录时间：2026-12-17。
> 演示账套：`accountSetId=663af71a38117c`（金蝶云星空 - qiwai）；另账套 `65684ab38fec9e`（金蝶云星空 - 65684ab38fec9e）。
> ⚠️ 数据提示：默认 2026-11 为 0 条且「隐藏不推送的单据」默认勾选（hideLimit=1）。实测数据覆盖 **2024-11 ~ 2026-07**，2026-08 以后无数据。示例窗口取 **2026-07-01 ~ 2026-07-31（业务时间 dateType=1，取消隐藏 hideLimit=0）= 16 条**（全部未推送 sendStatus=0）。
> ⚠️ 前端组件根 class 为 `div.other-outbound-order`（与其他出库共用样式类名），内部 fieldKey=`fcsAdsMiscellaneous`。

---

## 〇、关键结论（先读）

1. **两域名并存**：`saasfcs.eccang.com`=新工程（列表 `/adsMiscellaneous/getOtherFcsAdsFirstShippingInList`、账套 `/authorization/list`）；`fcs.eccang.com`=老工程（下拉 `web/adsMiscellaneous/getQTRDataSourceList`、`web/adsMiscellaneous/getQTRReceiveList`、仓库 `web/common/queryWarehouse`、推送 `web/fcsBillTaskList/add/task`、删除 `web/adsMiscellaneous/deleteK3DocNum`、导出 `web/export/fcsExport`）；下载中心 `base-api.eccang.com/api/v1/download-center/task/{uniqueId}`。前缀 `https://<域名>/fcs/api/`。
2. **列表接口 = `POST /fcs/api/adsMiscellaneous/getOtherFcsAdsFirstShippingInList`（saasfcs）**；单据编码 `fcsBillNo`（**QTR** 开头，如 `QTR20260706000016511`）；`billType=QtrStkMiscellaneous`；删除条件键 `qtrDeleteCondition`。
3. **请求体带 `hideLimit`**：勾选「隐藏不推送的单据」= `1`（默认，该窗口 total=0）；取消勾选 = `0`（实测 16 条，取消勾选本身会立即触发一次搜索）。请求体还有 `outWarehouseCodeNames`+`outWarehouseCodes` 两个仓库字段（发货/到货仓库）。
4. **推送金蝶 = 单个按钮（不是下拉菜单）**，唯一 billType = **`QtrStkMiscellaneous`**：`POST /fcs/api/web/fcsBillTaskList/add/task`，body `{kdBillNos, accountSetId, taskSource:1, wareHouseCode, billType, pushCondition}`；勾选 1 条实测 `kdBillNos:["QTR20260706000016511"]`、`wareHouseCode:["BIAOZHUN"]`；响应 `result:["<推单任务编号>"]`，页面弹窗「推送金蝶 / 已创建推单任务：{编号} / 取 消  复制任务编号」。**本次推单编号：`2133338183090003968`**（见 §2.2）。
5. **删除金蝶单据**：勾选未推送单据点删除 → 前端校验拦截：「无请求数据 / 已选择单据,无推送成功单据，无法【删除金蝶单据】」（实测命中，**未发请求**）；**不勾选**（空选）→ 确认后按条件删除：`POST /fcs/api/web/adsMiscellaneous/deleteK3DocNum`，body `{accountSetId, taskSource:1, qtrDeleteCondition:{...当前筛选条件...}}`，实测返回 `result={total:0,...}`，页面弹「删除金蝶单据结果 / 已删除0条」（见 §3）。
6. **下载走两步**：① 点导出图标 → `fcsExport`（`exportTypes:["FCS_ADS_MISCELLANEOUS"]`，`params`=筛选条件 JSON 字符串）得 uniqueId `3ebd98e7caa44b40bdf5045a710a03f0` → ② `POST base-api.eccang.com/api/v1/download-center/task/{uniqueId}`（**鉴权用 `authorization: <token>` 头**，不是 x-access-token）取 `fileName=其他入库20261217070911.xlsx` 与 `fileOssUrl`。**本次导出 20 列 / 16 条**（已交付 `库存明细账-其他入库-20261217070911.xlsx`）。
7. **切换账套**（右上角下拉）：2 个账套 qiwai(`663af71a38117c`) ↔ `65684ab38fec9e`；切换本身不发接口，重新点「搜索」后请求体 `accountSetId` 变成新账套（2026-07 窗口两个账套均为 16 条）；已切回 qiwai。
8. **sendStatus 枚举**（前端）：`0=未推送`、`1=推送成功`、`2=推送失败`（数字数组）；示例窗口 16 条全部 `sendStatus="0"`，导出全部显示「未推送」，推送失败原因列均为 `--`。推单为异步任务，演示账套未授权金蝶，推送后未回写状态。
9. **日期筛选**：时间类型下拉 `1=业务时间 / 4=更新时间` → `dateType`（实测默认 1；逐月探测中 dt=4 也有数据，如 2026-07 更新时间口径 545 条）；月份范围选择器可切「按天/按月」，最多跨 3 个月。
10. **数据源**：`GET /fcs/api/web/adsMiscellaneous/getQTRDataSourceList` → `0=FBA头程`、`1=海外仓头程`、`2=收货管理`、`3=无api头程`（实测选「收货管理」→ `dataSourceList:["2"]`；示例窗口 16 条全部 dataSource=2）。
11. **收货类型**：`GET /fcs/api/web/adsMiscellaneous/getQTRReceiveList` → 接口共返回 **31 项**（下拉虚拟滚动首屏只渲染前 11 项）；⚠️ **请求 `receiveTypeList` 发的是中文 label 文本（实测选「采购」→ `receiveTypeList:["采购"]`），不是 value**。

---

## 一、查询条件（逐框 / 逐下拉全覆盖）

### 1.1 列表主查询：`POST /fcs/api/adsMiscellaneous/getOtherFcsAdsFirstShippingInList`（saasfcs）

**有数据版**（2026-07-01~07-31，业务时间，取消隐藏）：
```json
{"pageNo":1,"pageSize":20,"receiveTypeList":[],"hideLimit":0,"startDate":"2026-07-01 00:00:00","endDate":"2026-07-31 23:59:59",
 "stpodIsCombination":[],"dataSourceList":[],"otherSkuAttr":"0","otherSkuValue":[],"otherAttr":"5","otherValue":[],
 "outWarehouseCodeNames":[],"outWarehouseCodes":[],"dateType":"1","accountSetId":"663af71a38117c","sendStatus":[]}
```
→ **total=16**（1 页 20 条，表格渲染 16 行）。默认（2026-11，hideLimit=1）→ total=0。

响应：`{"code":"200","message":"true","data":{"records":[…],"pageNo":1,"pageSize":20,"total":16},"timestamp":"2026-12-17 01:52:19",…}`
- 行对象共 **76 个字段**（与其他出库同构，见 §1.5）。
- 关键字段：`fcsBillNo`/`billNo`（QTR…）、`sendStatus`、`billType`、`k3BillType`、`k3BillName`、`dataSource`（0/1/2/3）、`typeName`（收货类型名称，如 标准/采购/订单退货）、`toWarehouseCode`/`toWarehouseDesc`（到货仓库编码/名称）、`productTitle`、`productBarcode`（仓库SKU）、`stpodPlatformBarcode`（SellerSKU）、`fnsku`、`stpodThirdBarcode`、`stpodIsCombination`（0/1）、`pdPutawayQty`（变动数量）、`receivingCode`（入库单号，如 `R126070630001`）、`stpoCode`（计划单号）、`serviceNumber`（货件单号）、`pdPutawayTime`（业务时间，UTC）、`mcCreateTime`（更新时间，UTC）、`remark`、`failMessage`。

### 1.2 查询条件逐框全表（逐框 / 逐下拉）

| # | 筛选项 | 控件类型 | 数据源 | 实测选项 / 说明 / 请求体字段 |
|---|---|---|---|---|
| 1 | 到货仓库 | 多选下拉（全选+搜索） | 仓库下拉接口 `POST /fcs/api/web/common/queryWarehouse` body `{"accountSetId":"","keywords":""}` → `result:[{value:"4PX_ASSWE", text:"4PX_ASSWE - TSTEST"}]` | 全选 / `4PX_ASSWE - TSTEST` → **`outWarehouseCodes:["4PX_ASSWE"]` + `outWarehouseCodeNames:["4PX_ASSWE - TSTEST"]`**（实测勾选后点搜索，两个字段同时带出；控件在源码中叫 inWarehouseCodes，发出的是 outWarehouse*） |
| 2 | 推送状态 | 多选下拉（全选） | 前端枚举 | 全选 / 未推送(0) / 推送成功(1) / 推送失败(2) → `sendStatus:[0]`（数字数组，实测选未推送 → `[0]`） |
| 3 | 数据源 | 多选下拉（全选） | **`GET /fcs/api/web/adsMiscellaneous/getQTRDataSourceList`** | 全选 / `FBA头程`(0) / `海外仓头程`(1) / `收货管理`(2) / `无api头程`(3) → `dataSourceList:["2"]`（字符串数组，实测选 收货管理） |
| 4 | 收货类型 | 多选下拉（全选，虚拟滚动） | **`GET /fcs/api/web/adsMiscellaneous/getQTRReceiveList`** | 接口返回 31 项（见 §1.3）；UI 首屏渲染前 11 项（标准/订单退货/指定产品退件/中转/采购/其它/借用归还入库/初始化库存/不良品入库/盘盈/调拨）→ **`receiveTypeList:["采购"]`（发中文 label）** |
| 5 | 组合产品 | 多选下拉（全选） | 前端枚举 `[{value:"0",label:"否"},{value:"1",label:"是"}]` | 全选 / 否 / 是 → `stpodIsCombination:["1"]`（实测选 是） |
| 6 | 仓库SKU（属性） | 单选下拉 | 前端枚举 | 0 仓库SKU / 1 SellerSKU / 2 FNSKU → `otherSkuAttr`（默认 `"0"`；实测选 SellerSKU → `"1"`） |
| 7 | 仓库SKU（值） | **多行查询**弹层（textarea，placeholder「一行一项，回车键换行，请勿输入空行」+ 清 空 / 关 闭 / 搜 索） | 手输（本地过滤，不发选项接口） | 输入 `26000009150120481` → **`otherSkuValue:["26000009150120481"]`**（数组，一行一项） |
| 8 | 单据编号（属性） | 单选下拉 | 前端枚举 | 5 单据编号（默认） / 9 计划单号 / 7 货件单号 / 13 入库单号 → `otherAttr`（实测选 计划单号 → `"9"`） |
| 9 | 单据编号（值） | 多行查询（同上） | 手输（本地过滤） | 输入 `QTR202607` → **`otherValue:["QTR202607"]`**（实测与 otherAttr:"9" 同时带出） |
| 10 | 业务时间 | 月份范围选择器（按天/按月，最多跨 3 个月；左/右双面板 + 上个月按钮） + 类型下拉 | 前端组件 | 类型下拉 `1=业务时间 / 4=更新时间` → `dateType`；`startDate`/`endDate` 带时分秒（`YYYY-MM-DD HH:mm:ss`）；实测选 2026-07-01~2026-07-31 → 16 条 |
| 11 | 隐藏不推送的单据 | checkbox（**默认勾选**，旁边 question-circle 提示） | 前端状态 | 勾选= `hideLimit:1`（默认，2026-07 窗口 total=0）/ 取消勾选= `hideLimit:0`（16 条）；**勾选变化会立即触发一次搜索**（实测取消勾选后直接发列表请求） |
| 12 | 搜 索 / 重 置 | 按钮 | 前端 | 搜索触发列表接口；重置恢复默认（日期回 2026-11、hideLimit 恢复 1、各类下拉/输入清空） |
| 13 | 自定义列 | 弹层（全选/取消全选/反选 + 字段勾选 + 已选排序） | **`POST /fcs/api/web/pageColumns/getConfig`** body `{"pageKey":"fcsAdsMiscellaneous"}` | 本次返回空配置 `{"pageKey":null,"pageValue":null,"sortValue":null}`；页面默认 16 列（外加固定列 推送状态 / 单据编码，见 §1.4） |
| 14 | 导出 | 图标按钮（`.bulk-button .icon-wrap`，tooltip「导出」） | fcsExport | 见 §四 |

> 其余组合验证：多条件同时选中时请求体全部带出（实测已分别验证 `outWarehouseCodes+outWarehouseCodeNames`、`sendStatus:[0]`、`dataSourceList:["2"]`、`receiveTypeList:["采购"]`、`stpodIsCombination:["1"]`、`otherSkuAttr:"1"`、`otherSkuAttr:"0"+otherSkuValue:["..."]`、`otherAttr:"9"+otherValue:["QTR202607"]`、`dateType`、`hideLimit`）。

### 1.3 收货类型全量选项（`GET /fcs/api/web/adsMiscellaneous/getQTRReceiveList` → 31 项）

| value | text | value | text | value | text |
|---|---|---|---|---|---|
| 1 | 标准 | 12 | 换货 | 41 | 其他入库单-FBA直发备货 |
| 2 | 订单退货 | 13 | 同步服务商库存 | 42 | 金蝶系统 |
| 3 | 指定产品退件 | 14 | 出库单入库 | 43 | 其他入库单-WAL直发备货 |
| 4 | 中转 | 15 | 同步添加库存 | 44 | 中国进口 |
| 5 | 采购 | 16 | 赠品入库 | 47 | Vendor Consignment Inbound Order |
| 6 | 其它 | 17 | 头程退件 | 54 | 测试01 |
| 7 | 借用归还入库 | 35 | 盘盈. | 59 | 采购单换货 |
| 8 | 初始化库存 | 38 | 国内备货-出货明细 | 60 | 特采 |
| 9 | 不良品入库 | 40 | QIDUO-FOB | 61 | 其他采购 |
| 10 | 盘盈 | | | 62 | 测试 |
| 11 | 调拨 | | | 0 | 头程超收 |

> UI 下拉为虚拟滚动（`vue-recycle-scroller`），一次只渲染 11 项；全量以接口响应为准。请求 `receiveTypeList` 发的是中文 **label**（不是 value）。

### 1.4 页面默认列（16 列 + 固定列 推送状态/单据编码）与字段映射

| 列名 | 字段（源码/接口） |
|---|---|
| 推送状态（左固定） | `sendStatus`（0 未推送 / 1 推送成功 / 2 推送失败） |
| 单据编码（左固定） | `fcsBillNo` |
| 到货仓库 | 显示「名称：{toWarehouseDesc} 编码：{toWarehouseCode}」 |
| 数据源 | `dataSource`（0 FBA头程 / 1 海外仓头程 / 2 收货管理 / 3 无api头程） |
| 收货类型 | `typeName` |
| 店铺名称 | `sellerId`/店铺字段，无值显示 `--` |
| 产品名称 | `productTitle` |
| 仓库SKU | `productBarcode` |
| SellerSKU | `stpodPlatformBarcode` |
| FNSKU | `fnsku` |
| 是否组合产品 | `stpodIsCombination`（0 否 / 1 是） |
| 变动数量 | `pdPutawayQty` |
| 入库单号 | `receivingCode` |
| 计划单号 | `stpoCode` |
| 货件单号 | `serviceNumber` |
| 业务时间 | `pdPutawayTime` |
| 更新时间 | `mcCreateTime` |
| 备注 | `remark` |

### 1.5 初始化加载接口（切到本 tab 时实测）

1. `OPTIONS`/`GET fcs /fcs/api/web/adsMiscellaneous/getQTRDataSourceList`（数据源选项）
2. `GET fcs /fcs/api/web/adsMiscellaneous/getQTRReceiveList`（收货类型选项）
3. `POST fcs /fcs/api/web/common/queryWarehouse`（到货仓库选项，body `{"accountSetId":"","keywords":""}`）
4. `POST fcs /fcs/api/web/pageColumns/getConfig`（自定义列，`{"pageKey":"fcsAdsMiscellaneous"}`，空配置）
5. `POST saasfcs /fcs/api/adsMiscellaneous/getOtherFcsAdsFirstShippingInList`（列表，默认 2026-11 / hideLimit=1 → total=0）

### 1.6 列表行字段（76 个，实测接口返回）

`stpodIdSk, stpodId, fromWarehouseId, fromWarehouseCode, fromWarehouseDesc, fromWarehouseCountry, toWarehouseId, toWarehouseCode, toWarehouseDesc, toWarehouseCountry, productId, productBarcode, productTitle, productTitleEn, stpodThirdBarcode, stpodPlatformBarcode, fnsku, dataSource, typeName, userAccount, platformUserName, sellerId, pdPutawayQty, pdPutawayTime, productWeight, productNetWeight, productVolume, productWeightVolume, currencyCode, unitShippingFee, unitTariffFee, unitProspectOtherFee, unitRealityShippingFee, unitRealityTariffFee, unitRealityOtherFee, receivingCode, tbCode, stpoCode, serviceNumber, trackingNumber, spCode, spName, scCode, scName, smCode, smName, userCode, userName, stpoDeliverTimeBj, stpoDeliverTimeSite, md5ShippingIn, billOrderNo, counterNo, stpodIsCombination, remark, totalFee, realityTotalFee, ecUpdateTime, ecCreateTime, mcCreateTime, companyCode, pdStatus, putawayCode, dataType, billNo, fcsBillNo, billType, k3BillType, k3BillName, sendStatus, sendStatusSource, handRemark, handRemarkStr, currencyCodeStr, currencyCodeReality, failMessage`

### 1.7 数据分布（逐月探测，hideLimit=0）

逐月直连探测 2024-01 ~ 2026-12 × `dateType`=1/4（不带 hideLimit → 0）：
- 命中月份（每月 total，dt=1 业务 / dt=4 更新）：
  - 2024-11 (96,0)、2024-12 (84,0)
  - 2025-01 (41,0)、02 (69,0)、03 (134,95)、04 (104,84)、05 (65,41)、06 (61,65)、07 (126,136)、08 (132,104)、09 (113,65)、10 (121,61)、11 (97,126)、12 (161,132)
  - 2026-01 (128,113)、02 (43,121)、03 (161,97)、04 (177,161)、05 (102,128)、06 (86,43)、07 (16,545)
- 2024-01~10、2026-08~12 全部 0。**数据覆盖 2024-11 ~ 2026-07**。
- 本次实操窗：2026-07-01 ~ 2026-07-31（业务时间 dt=1，hideLimit=0）→ **16 条**（全部 sendStatus=0 未推送；收货类型：标准 11 / 采购 4 / 订单退货 1；组合产品：否 15 / 是 1）。

---

## 二、勾选「推送金蝶」（单按钮，无下拉）

### 2.1 按钮形态与前端逻辑
- 按钮 HTML：`<button class="... ratel-profit-btn ratel-profit-btn-primary"><span>推送金蝶</span></button>`（**普通按钮，无下拉菜单**，旁边是「删除金蝶单据」；class 上无下拉箭头）。
- 表格行首列有 checkbox（`vxe-cell--checkbox`，点击 `.vxe-checkbox--icon` 切换 `vxe-icon-checkbox-unchecked/checked`）；勾选后点「推送金蝶」。
- 点击后弹「推送单据中 / 正在执行，稍等片刻」，成功弹「推送金蝶 / 已创建推单任务：{编号} / 取 消  复制任务编号」。
- 源码层：勾选行 → `kdBillNos` = 勾选中 `sendStatus!=="1"` 的 `fcsBillNo`；`wareHouseCode` = 同过滤的 `toWarehouseCode`；`pushCondition` = 当前筛选条件 JSON（含 page/pageSize）。

### 2.2 请求 / 响应契约（勾选 1 条实测，抓包 `d0d197fcf64e4:n24`）
`POST https://fcs.eccang.com/fcs/api/web/fcsBillTaskList/add/task`
```json
{
  "kdBillNos": ["QTR20260706000016511"],
  "accountSetId": "663af71a38117c",
  "taskSource": 1,
  "wareHouseCode": ["BIAOZHUN"],
  "billType": "QtrStkMiscellaneous",
  "pushCondition": "{\"receiveTypeList\":[],\"hideLimit\":0,\"startDate\":\"2026-07-01 00:00:00\",\"endDate\":\"2026-07-31 23:59:59\",\"stpodIsCombination\":[],\"dataSourceList\":[],\"otherSkuAttr\":\"0\",\"otherSkuValue\":[],\"otherAttr\":\"5\",\"otherValue\":[],\"outWarehouseCodeNames\":[],\"outWarehouseCodes\":[],\"dateType\":\"1\",\"accountSetId\":\"663af71a38117c\",\"sendStatus\":[],\"page\":1,\"pageSize\":20}"
}
```
响应：
```json
{"code":"200","success":true,"message":"true","responseId":"1797462433003f8e1048b735c4775a0688bb7d4a19df6","result":["2133338183090003968"]}
```
- 勾选那条单据：`fcsBillNo=QTR20260706000016511`、`sendStatus="0"`、到货仓库 `toWarehouseCode=BIAOZHUN`（无锡智能）→ 所以 `wareHouseCode:["BIAOZHUN"]`。
- 页面弹窗实测文案：`推送金蝶 | 已创建推单任务：2133338183090003968 | 取 消  复制任务编号`。

### 2.3 ★ 本次推单任务编号（已回传用户）
| # | 单据类型（按钮） | billType | 勾选 | 推单任务编号 |
|---|---|---|---|---|
| 1 | 推送金蝶 | `QtrStkMiscellaneous` | 勾选 `QTR20260706000016511`（kdBillNos 带出，wareHouseCode=["BIAOZHUN"]） | **2133338183090003968** |

---

## 三、删除金蝶单据（前端校验 + 按条件删除实测）

### 3.1 勾选 1 条（未推送）→ 被前端拦截（实测）
- 勾选 `QTR20260706000016511`（`sendStatus="0"`）→ 点「删除金蝶单据」→ 弹窗：
  **「无请求数据 / 已选择单据,无推送成功单据，无法【删除金蝶单据】/ 我知道了」**，**未发请求**。

### 3.2 不勾选（空选）→ 按条件删除（实测抓包 `d0d197fcf64e4:n31`）
1. 弹确认框：「确定删除金蝶单据？」/「点击【确定】后，将删除这部分推送成功的单据，单据推送状态变回未推送」/ 取 消、确 定。
2. 点「确定」→ 发请求：
`POST https://fcs.eccang.com/fcs/api/web/adsMiscellaneous/deleteK3DocNum`
```json
{
  "accountSetId": "663af71a38117c",
  "taskSource": 1,
  "qtrDeleteCondition": {
    "receiveTypeList": [], "hideLimit": 0, "startDate": "2026-07-01 00:00:00", "endDate": "2026-07-31 23:59:59",
    "stpodIsCombination": [], "dataSourceList": [], "otherSkuAttr": "0", "otherSkuValue": [],
    "otherAttr": "5", "otherValue": [], "outWarehouseCodeNames": [], "outWarehouseCodes": [],
    "dateType": "1", "accountSetId": "663af71a38117c", "sendStatus": []
  }
}
```
响应：
```json
{"code":"200","success":true,"message":"true","responseId":"1797462499188b2d5e8516d7e4631ba7a0738555ac2d4",
 "result":{"total":0,"success":0,"fail":0,"notExistCount":0,"failBillNo":[],"notExistList":[]}}
```
→ 页面弹「删除金蝶单据结果 / 已删除0条 / 知道了」。

### 3.3 有推送成功单据勾选时（源码层）
- `deletePushDataRecord(url, selectedListData, {accountSetId, taskSource:1})` → 前端自动补：
```json
"deleteList": [{"billType": "QtrStkMiscellaneous", "kdBillNos": ["<选中里 sendStatus==='1' 的 fcsBillNo>"]}]
```
- 即：**有勾选→按单据（deleteList）；空选→按条件（qtrDeleteCondition = 当前 searchParams）**。
- 说明：演示账套推送后仍为「未推送」，无 sendStatus=1 的单据，所以「按单据删除」未实测（上面已测得按条件删除的请求/响应）。

---

## 四、下载（导出文件已交付）

### 4.1 两步链路
① 点导出图标（`.bulk-button .icon-wrap`，tooltip「导出」）→ `POST https://fcs.eccang.com/fcs/api/web/export/fcsExport`
```json
{
  "accountSetId": "663af71a38117c",
  "exportTypes": ["FCS_ADS_MISCELLANEOUS"],
  "params": "{\"receiveTypeList\":[],\"hideLimit\":0,\"startDate\":\"2026-07-01 00:00:00\",\"endDate\":\"2026-07-31 23:59:59\",\"stpodIsCombination\":[],\"dataSourceList\":[],\"otherSkuAttr\":\"0\",\"otherSkuValue\":[],\"otherAttr\":\"5\",\"otherValue\":[],\"outWarehouseCodeNames\":[],\"outWarehouseCodes\":[],\"dateType\":\"1\",\"accountSetId\":\"663af71a38117c\",\"sendStatus\":[]}"
}
```
- 响应：`result` = uniqueId `3ebd98e7caa44b40bdf5045a710a03f0`。

② `POST https://base-api.eccang.com/api/v1/download-center/task/3ebd98e7caa44b40bdf5045a710a03f0`
- ⚠️ 该域名鉴权头是 **`authorization: <token>`**（不是 x-access-token；用 x-access-token 会返回 401 用户未登录）。
- 响应 `data`：`id=2169311`、`systemCode=fms`、`companyCode=ec2009226441`、`uniqueId=3ebd98e7caa44b40bdf5045a710a03f0`、`name=其他入库`、`moduleName=金蝶`、`methodName=库存明细账`、`fileType=xlsx`、`fileName=其他入库20261217070911.xlsx`、`status=已完成`、`fileOssUrl`（OSS 签名链接，不落明文）。

### 4.2 交付文件
`库存明细账-其他入库-20261217070911.xlsx`（5642 B）
- **17 行**（表头 + 16 条数据）、**20 列**。
- 表头：推送状态 / 单据编码 / 到货仓库名称 / 到货仓库编码 / 数据源 / 收货类型 / 店铺名称 / 产品名称 / 仓库SKU / SellerSKU / FNSKU / 是否组合产品 / 变动数量 / 入库单号 / 计划单号 / 货件单号 / 业务时间 / 更新时间 / 备注 / 推送失败原因。
- 样例：
  - `未推送 | QTR20260706000016511 | 无锡智能 | BIAOZHUN | 收货管理 | 标准 | -- | Backless Chic Night Dress_186 | 26000009150120481 | -- | -- | 否 | 4 | R126070630001 | -- | -- | 2026-07-06 11:52:49 | 2026-07-06 13:53:08 | -- | --`
  - `未推送 | QTR20260701000014256 | -- | -- | 收货管理 | 采购 | -- | 产品中文名2 | EC-TEST2 | -- | -- | 否 | 1000 | R38826070130001 | -- | -- | 2026-07-01 11:57:31 | 2026-07-06 13:53:08 | -- | --`
- 16 条全部「未推送」，推送失败原因列均为 `--`；收货类型分布：标准 11 / 采购 4 / 订单退货 1；组合产品：否 15 / 是 1。
- 说明：同一行的时间在**页面/接口是 UTC（如业务时间 03:52:49、更新时间 05:53:08），导出文件为 +8 北京时间（11:52:49 / 13:53:08）**。

---

## 五、切换账套（右上角下拉）

- 控件：页面右上角 `div.ratel-profit-select`（显示「金蝶云星空 - qiwai」），下拉项 `.ratel-profit-select-item-option`（title 为「金蝶云星空 - <id>」）：
  - `金蝶云星空 - qiwai` → `accountSetId=663af71a38117c`
  - `金蝶云星空 - 65684ab38fec9e` → `accountSetId=65684ab38fec9e`
- 切换本身**不发接口**；切换后重新搜索（抓包 `d0d197fcf64e4:n43`）：请求体 `accountSetId:"65684ab38fec9e"`，同窗口（2026-07，dt=1，hideLimit=0）**仍 16 条**；切回 qiwai 后恢复 16 条。
- 下拉选项是 `div.ratel-profit-select-item-option`（非 `p.text-content`），点击需 dispatch mousedown/mouseup/click 到该 option 节点。

---

## 六、接口总表与其它

### 6.1 本次涉及的去重接口（10 个）
| # | 方法 | 接口（域名） | 用途 |
|---|---|---|---|
| 1 | POST | `fcs /fcs/api/web/common/queryWarehouse` | 到货仓库下拉（响应仅 1 项 4PX_ASSWE - TSTEST） |
| 2 | GET | `fcs /fcs/api/web/adsMiscellaneous/getQTRDataSourceList` | 数据源下拉（FBA头程/海外仓头程/收货管理/无api头程） |
| 3 | GET | `fcs /fcs/api/web/adsMiscellaneous/getQTRReceiveList` | 收货类型下拉（31 项） |
| 4 | POST | `fcs /fcs/api/web/pageColumns/getConfig` | 自定义列配置（pageKey=`fcsAdsMiscellaneous`，本次空配置） |
| 5 | POST | `saasfcs /fcs/api/authorization/list` | 账套下拉（accountSetId） |
| 6 | POST | `saasfcs /fcs/api/adsMiscellaneous/getOtherFcsAdsFirstShippingInList` | 列表主查询（含 hideLimit） |
| 7 | POST | `fcs /fcs/api/web/fcsBillTaskList/add/task` | 推送金蝶（`QtrStkMiscellaneous`），`result[0]`=推单任务编号 |
| 8 | POST | `fcs /fcs/api/web/adsMiscellaneous/deleteK3DocNum` | 删除金蝶单据（`qtrDeleteCondition` 按条件 / `deleteList` 按单据） |
| 9 | POST | `fcs /fcs/api/web/export/fcsExport` | 导出（`FCS_ADS_MISCELLANEOUS`） |
| 10 | POST | `base-api /api/v1/download-center/task/{uniqueId}` | 下载中心取文件（authorization 头） |

### 6.2 七个 tab 横向对照
| 项 | 采购入库 | 销售出库 | 销售退货 | 头程出库 | 头程入库 | 其他出库 | **其他入库** |
|---|---|---|---|---|---|---|---|
| 列表接口 | `adsPurchase/getFcsAdsPurchaseList` | `adsSalesOrders/getFcsAdsSalesOrdersList` | `adsReturnOrders/getFcsAdsReturnOrdersList` | `adsFirstShippingOut/getFcsAdsFirstShippingOutList` | `adsFirstShippingIn/getFcsAdsFirstShippingInList` | `adsMisDeliveryOrders/getOtherFcsAdsFirstShippingOutList` | **`adsMiscellaneous/getOtherFcsAdsFirstShippingInList`** |
| 单据号前缀 | CCR | XSC | XST | TCC | TCR | QTC | **QTR** |
| 推送方式 | 勾选单据 | 勾选单据 + 下拉(2 选 1) | 勾选单据(普通按钮) | 按条件推送 | 勾选单据 + 下拉(3 选 1) | 单按钮（勾选 + 按条件 true） | **单按钮（勾选单据）** |
| billType | `CcrStkInStock` | `XscSalOutStock` | `XstSalReturnStock` | `TccStkTransferOut` | `TcrStkTransferIn` / `TcrStkTransferDirect` / `TcrStkInStock` | `QtcStkMisdelivery` | **`QtrStkMiscellaneous`** |
| 删除条件 | `ccrDeleteCondition` | `xscDeleteCondition` | `xstDeleteCondition` | `tccDeleteCondition`(按条件) | `deleteList`(3 组) | `qtcDeleteCondition`（空选按条件）；勾选 deleteList | **`qtrDeleteCondition`（空选按条件）；勾选 deleteList** |
| exportTypes | `FCS_ADS_PURCHASE` | `FCS_ADS_SALES_ORDERS` | `FCS_ADS_RETURN_ORDERS` | `FCS_ADS_FIRST_SHIPPING_OUT` | `FCS_ADS_FIRST_SHIPPING_IN` | `FCS_ADS_MIS_DELIVERY` | **`FCS_ADS_MISCELLANEOUS`** |
| 数据位置 | 2026-01 | 2026-01 | 2026-01~03（dt=4） | 2024-04~06（dt=1） | 2024-01~2026-07 | 2024-04~2026-07；示例 2026-05~06 | **2024-11~2026-07；示例 2026-07** |
| 导出列数/行数 | 38 列 / 71 条 | 43 列 / 14 条 | 24 列 / 1 条 | 44 列 / 8 条 | 45 列 / 40 条 | 19 列 / 15 条 | **20 列 / 16 条** |
| 特殊筛选 | — | — | — | 数据源/头程单号等 | 数据源/金蝶单据/追踪单号 | hideLimit、出库类型(发label)、组合产品 | **hideLimit、收货类型(发label, 31 项)、组合产品、数据源 4 项** |

### 6.3 注意 / 遗留
- 本页 **sendStatus 全部为 0（未推送）** →「删除金蝶单据」勾选时被前端校验拦截（无推送成功单据）；「按条件删除」（未勾选）已实测发出并返回 total=0。若演示环境出现推送成功的单据（sendStatus=1），走 deleteList 按单据删除的请求体见 §3.3（源码推导，未实际抓包）。
- 推送金蝶后弹窗显示任务编号即代表服务端已受理；异步执行且演示账套未授权金蝶，重新搜索该行仍显示「未推送」。
- 「到货仓库」请求同时带 `outWarehouseCodes` 与 `outWarehouseCodeNames` 两个字段（值为 code 数组 / text 数组）。
- 「收货类型」`receiveTypeList` 发中文文本；「数据源」`dataSourceList` 发 value 字符串（"0"~"3"）；「推送状态」`sendStatus` 发数字数组（0/1/2）。
- 「仓库SKU 属性」只有 3 项（0 仓库SKU / 1 SellerSKU / 2 FNSKU），没有头程入库页的 `3 海外仓SKU`；「单据编号属性」有 4 项（5/9/7/13）。
- 日期选择器：当前月打开时左面板 2026-11 / 右面板 2026-12，点 `.ratel-profit-calendar-range-left .ratel-profit-calendar-prev-month-btn` 4 次到 2026-07；日期格 title 格式为 `2026年07月01日`（月补零），点其中 `.date-item` 即可选范围；支持「按天 / 按月」切换。
- 实操技巧：会话空闲 5 分钟会 `session_idle_timeout`，需重新 `bsk open` 且重新 `debug start`；表格行 checkbox 点击 `.vxe-cell--checkbox`（dispatch mousedown/mouseup/click）即可生效；下拉选项用 `p.text-content` 文本节点点击；多行查询弹层用 textarea 设值后点弹层「搜 索」；下载中心接口要用 `authorization` 头。
