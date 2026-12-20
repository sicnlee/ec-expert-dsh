# 金蝶云星空 — 库存明细账 · 头程出库：逐操作接口记录

> **包内运行时契约（kingdee-compass / F 域）**：本文件归属 `ec-yecai-center` 专家团金蝶云星空域，由 `yecai-kingdee-representative` 承接。`<entryId>` 为原实操入口占位，文中账套 / 单据 / 任务编号均为演示数据，不代表当前租户；写操作（推送金蝶、删除金蝶单据、配对 / 取消配对、自动配对开关、批量导入）必须先说明影响面并二次确认。凭据一律经 `skills/yecai-routing/scripts/yecai_secure_call.py` 注入，任何情况下不得把真实 token / 密码 / 密钥写入对话、日志或交付物。

> 来源：易仓 ERP「财务 → 库存明细账 → 头程出库」页面逐项实操捕获。
> 页面 URL：`https://home.eccang.com/entry/<entryId>/ERP/fms#/kingdee/inventory-detail`（如意版演示环境，进入后默认停在「采购入库」tab，需手动切到「头程出库」tab）。
> 捕获方式：浏览器网络请求录制（bsk debug + network），请求/响应体脱敏（JWT / OSS 签名不落明文）。记录时间：2026-12-16 ~ 2026-12-17。
> 演示账套：`accountSetId=663af71a38117c`（金蝶云星空 - qiwai）；另有账套 `65684ab38fec9e`（见 §5）。
> ⚠️ 数据特点：本 tab 的数据**全部在 2024 年 4~5 月**（业务时间 `stpoDeliverTimeBj`），2025/2026 全年任意月份、任意时间类型均为 0。前端日历需连点两次「上一年」翻到 2024 面板，选 2024-04~2024-06 + 类型「业务时间」才查到 **8 条**（单据编码 TCC 开头，全部 `sendStatus=0` 未推送）。本模块是四个 tab 里唯一**按条件推送**、且**删除接口实操抓到包**的一个。

---

## 〇、关键结论（先读）

1. **两域名并存**（与采购入库/销售出库/销售退货一致）：`saasfcs.eccang.com`=新工程（列表 `adsFirstShippingOut/*`），`fcs.eccang.com`=老工程（`web/export/*`、`web/fcsBillTaskList/*`、`web/common/*`、`web/store/*`、`web/pageColumns/*`、`web/adsFirstShippingOut/*`）。前缀 `https://<域名>/fcs/api/`；下载中心 `https://base-api.eccang.com/api/v1/download-center/*`。
2. **列表接口 = `POST /fcs/api/adsFirstShippingOut/getFcsAdsFirstShippingOutList`（saasfcs）**；单据编码 `billNo`（TCC 开头）/`fcsBillNo`，来源单据 `stpoCode`（FPG/PG/TF 开头）。响应 `data.records[]` 共 **73 字段**。
3. **日期筛选有坑**：`dateType` 前端下拉直接暴露枚举值 —— **业务时间=`1`，更新时间=`4`**（`1|4|业务时间|更新时间`）。月份范围选择器（开始月份/结束月份，可切「按天/按月」），**最多跨 3 个月**（选起始月后第 4 个月起 disabled）。
4. **数据源不是前端枚举，是接口取数**：`POST /fcs/api/web/adsFirstShippingOut/getFirstShippingOutDataSourceList` 返回 `0=FBA头程 / 1=海外仓头程 / 2=调拨 / 3=无api头程`；实测选「调拨」→ 请求体 `dataSourceList:["2"]`，8 条中筛出 4 条。
5. **推送金蝶 = 按条件推送模式**（与前三个 tab 的"勾选单据推送"不同）：不勾任何单据直接点「推送金蝶」也能成功，`kdBillNos:[]`、`wareHouseCode:[]`，`pushCondition` 携带**筛选条件 JSON 字符串**，`billType="TccStkTransferOut"`（调拨出库单）。**推单任务编号在 `result[0]`**：`2133229019604934656`（务必回传用户）。
6. **删除金蝶单据首次实操抓到包**（前三个 tab 均因"无推送成功单据"被前端拦截）：`POST /fcs/api/web/adsFirstShippingOut/deleteK3DocNum`（fcs 老工程），body 用 `tccDeleteCondition`（对象，非字符串，区别于采购入库 ccr / 销售出库 xsc / 销售退货 xst），响应 `result` 为 `{total,success,fail,notExistCount,failBillNo,notExistList}` 统计对象。详见 §3。
7. **下载走两步**：①`fcsExport`（`exportTypes=["FCS_ADS_FIRST_SHIPPING_OUT"]`，`params` 为筛选条件 JSON **字符串**）拿 uniqueId → ②`download-center/task/{uniqueId}` 轮询到"已完成"，取 `fileOssUrl` 下载 xlsx。本次导出 44 列 / 8 条数据。
8. **切换账套**（用户说的"切换讨账"=右上角账套下拉）：qiwai(`663af71a38117c`) / `65684ab38fec9e`；切换本身不发接口（前端状态切换），需重新点「搜索」，请求体 `accountSetId` 随之变化（已验证 `65684ab38fec9e`）。
9. **新 token 用法**（本次用户补充）：token 为 JWT，需放在 **`x-access-token` 请求头**（不是 `authorization`；单独放 authorization 返回 `eccang.api.error.code.9999 / token过期`，加 `Bearer ` 前缀同样失败）。带 `x-access-token` 可直连 `saasfcs.eccang.com` 列表接口做数据探测；凭据不落明文。详见 §6.2。

---

## 一、查询条件（逐框 / 逐下拉，用户要求全覆盖）

### 1.1 列表主查询：`POST /fcs/api/adsFirstShippingOut/getFcsAdsFirstShippingOutList`（saasfcs）

请求体（默认 2026-11 空数据版）：
```json
{"pageNo":1,"pageSize":20,"startDate":"2026-11-01 00:00:00","endDate":"2026-11-30 23:59:59","dateType":"1",
 "operater":"","otherSkuAttr":"0","otherAttr":"4","otherSkuValue":[],"otherValue":[],
 "sellers":[],"inWarehouseCodes":[],"outWarehouseCodes":[],"dataSourceList":[],
 "accountSetId":"663af71a38117c","sendStatus":[]}
```
- **有数据版**：`startDate=2024-04-01 00:00:00`、`endDate=2024-06-30 23:59:59`、`dateType:"1"` → **total=8**。用「更新时间」(`dateType=4`) 时需放宽到 2024 全年才命中 8 条（其中一条 `ecUpdateTime=2024-11-29`），2024-04~06 窗口为 0。
- 筛选「推送成功」→ `sendStatus:[1]`（0=未推送 / 1=推送成功，与销售出库一致）。
- 响应 73 字段，关键字段：
  - 单据/推送：`billNo`（TCC…）、`fcsBillNo`、`billType`、`sendStatus`、`failMessage`、`handRemark`/`handRemarkStr`、`md5ShippingOut`
  - 仓库：`fromWarehouseId/Code/Desc/Country`、`toWarehouseId/Code/Desc/Country`
  - 商品：`productId`、`productBarcode`（仓库SKU）、`productTitle`/`productTitleEn`、`stpodThirdBarcode`、`stpodPlatformBarcode`（SellerSKU）、`fnsku`、`snCode`、`stpodIsCombination`
  - 数量/费用：`pdPutawayQty`（变动数量）、`productWeight`/`productNetWeight`/`productVolume`/`productWeightVolume`、`currencyCode`/`currencyCodeStr`/`currencyCodeReality`、`unitShippingFee`/`unitTariffFee`/`unitProspectOtherFee`/`unitRealityShippingFee`/`unitRealityTariffFee`/`unitRealityOtherFee`、`totalFee`/`realityTotalFee`
  - 单号：`receivingCode`（入库单号）、`tbCode`、`stpoCode`（头程总单号）、`serviceNumber`（货件单号）、`trackingNumber`、`spCode/spName`（物流供应商）、`scCode/scName`、`smCode/smName`（运输方式）、`billOrderNo`、`counterNo`
  - 时间：`stpoDeliverTimeBj`/`stpoDeliverTimeSite`（业务时间）、`ecUpdateTime`（更新时间）、`ecCreateTime`、`mcCreateTime`、`siteTime`
  - 其它：`dataSource`、`userAccount`/`platformUserName`/`sellerId`、`userCode`/`userName`、`remark`、`companyCode`、`toStatus`/`stpoStatus`、`dataType`

### 1.2 查询条件逐框全表（用户强调"每一个框、每个下拉选项"）

| # | 筛选项 | 控件类型 | 数据源 | 实测选项 / 说明 / 请求体字段 |
|---|---|---|---|---|
| 1 | 发货仓库 | 多选下拉(checkbox+全选,带搜索) | `POST /fcs/api/web/common/queryWarehouse`（body `{"accountSetId":"","keywords":""}`） | 全选 + `4PX_ASSWE - TSTEST`（value=`4PX_ASSWE`）→ `outWarehouseCodes` |
| 2 | 推送状态 | 多选下拉(checkbox+全选) | 前端枚举 | 全选 / 未推送 / 推送成功 / 推送失败 → `sendStatus` |
| 3 | 到货仓库 | 多选下拉(checkbox+全选,带搜索) | 同 `queryWarehouse`（同上一次初始化缓存） | 全选 + `4PX_ASSWE - TSTEST` → `inWarehouseCodes` |
| 4 | 店铺 | 多选下拉(checkbox+全选,带搜索) | `POST /fcs/api/web/store/getFcsStoreList`（body `{"pageNo":1,"pageSize":10000}`） | 实测可见 `amazon_test_01` / `test` / `YY-b2c手机专卖` / `ebay_test_01`（与配对/其它 tab 同源 11 个测试店铺）→ `sellers` |
| 5 | 操作人 | 文本框 | 手输 | placeholder「请输入操作人」→ `operater` |
| 6 | 仓库SKU（属性+值） | 属性下拉 + 模糊搜索 popover（带「清 空」「搜 索」） | 前端枚举 + 本地过滤（输入不发请求，已验证） | 属性下拉值 `0=仓库SKU / 1=sellerSKU / 2=fnsku / 3=海外仓sku`（下拉文本 `0|1\|\|仓库SKU\|\|sellerSKU\|\|fnsku\|\|海外仓sku`）→ `otherSkuAttr`；值 → `otherSkuValue:[]`，"请输入（支持模糊搜索）" |
| 7 | 追踪单号（属性+值） | 属性下拉 + 模糊搜索 popover | 前端枚举 + 本地过滤 | 属性下拉值 `4=追踪单号 / 5=单据编码 / …`（下拉文本 `4|5\|\|追踪单号\|\|单据编码\|\|入库单号\|\|货件单号\|\|头程单号\|\|计划单号\|\|提单号\|\|柜号`）→ `otherAttr`（默认 `4`）；值 → `otherValue:[]` |
| 8 | 数据源 | 多选下拉(checkbox+全选,带搜索) | **`POST /fcs/api/web/adsFirstShippingOut/getFirstShippingOutDataSourceList`** | 全选 + `FBA头程(0)` / `海外仓头程(1)` / `调拨(2)` / `无api头程(3)` → `dataSourceList`；实测选「调拨」→ `["2"]`，8 条筛出 4 条 |
| 9 | 业务时间 | 月份范围选择器（按天/按月）+ 类型下拉 | 前端组件 | 开始月份/结束月份（最多跨 3 个月）；类型下拉文本 `1|4\|业务时间\|更新时间` → `dateType`：`1`(业务时间) / `4`(更新时间) |
| 10 | 搜 索 / 重 置 | 按钮 | 前端 | 搜索触发列表接口；重置恢复默认 2026-11 与类型 |
| 11 | 自定义列 | 弹出勾选 | `POST /fcs/api/web/pageColumns/getConfig`（body `{"pageKey":"fcsAdsFirstShippingOut"}`） | 本次返回空配置 `{"pageKey":null,"pageValue":null,"sortValue":null}`；页面默认 30 列，导出 44 列（含推送状态/单据编码/推送失败原因） |

> 本 tab **没有**「隐藏单价为0的单据」「隐藏不推送的单据」勾选框（请求体无 `hideZero`/`hideLimit`），也没有销售出库的「平台 / 金蝶单据 / temu单价状态 / 是否样赠 / 有真实发货日」。搜索维度类（仓库SKU / 追踪单号）输入关键字**不发请求**，本地过滤。

### 1.3 初始化加载的下拉接口汇总（切换 tab 时一起请求）

| 接口 | 方法 | 域名 | 用途 |
|---|---|---|---|
| /fcs/api/web/adsFirstShippingOut/getFirstShippingOutDataSourceList | POST | fcs | 数据源下拉（4 项，见上） |
| /fcs/api/web/common/queryWarehouse | POST | fcs | 发货/到货仓库下拉 |
| /fcs/api/web/store/getFcsStoreList | POST | fcs | 店铺下拉 |
| /fcs/api/web/pageColumns/getConfig | POST | fcs | 自定义列配置（`pageKey=fcsAdsFirstShippingOut`） |
| /fcs/api/adsFirstShippingOut/getFcsAdsFirstShippingOutList | POST | saasfcs | 列表主查询 |

### 1.4 数据定位过程（直连探测矩阵，新 token 生效后）

前端日历逐月点选成本极高，改用带 `x-access-token` 的直连 POST 做矩阵探测（条件与页面一致）：
- 2025/2026 全年 × 12 月份 × `dateType` 1/4 × 2 账套 = 96 组 → **全部 total=0**。
- `dateType` 0/2/5/6/7/8/9 × 2025/2026 全年 × 2 账套 → 均返回 **total=8**（这些非法 dt 值使后端忽略日期过滤，返回全表 8 条），据此确认"表里有 8 条数据、只是时间不在 2025/2026"。
- 取 `dateType=0` 的 8 条记录看时间字段：`stpoDeliverTimeBj` 集中在 **2024-04-10 ~ 2024-05-14**，`ecUpdateTime` 一条为 2024-11-29；`billNo` 为 `TCC202406000479243` 等。
- 回前端：类型切「业务时间」→ 日历「上一年」点 2 次（面板从 2026/2027 → 2024/2025）→ 选 2024 四月~六月 → 搜索 → 页面渲染 8 条（含 `FPG2024051498975054`、`TCC202406000479243`），并据此导出有数据的文件。

---

## 二、勾选「推送金蝶」→ 实操推送（按条件推送模式）

### 2.1 按钮行为
- `@e147 button "推送金蝶"` 是**普通按钮，无下拉菜单**（销售出库有"发货通知单/销售出库单"下拉菜单，本 tab 没有）。
- **无需勾选单据**：本次在未勾选任何单据（`已选择 条 0`）的情况下点击，弹出确认后直接创建推单任务，返回成功弹窗（"推送成功 / 推送单据中，正在执行"类提示）。
- 与销售出库/退货的"勾选单据 → `kdBillNos` 携带单据号"不同，本 tab 走**按条件推送**：`kdBillNos:[]`、`wareHouseCode:[]`，由 `pushCondition` 携带整个筛选条件（后台自行按条件取数）。

### 2.2 请求 / 响应契约
`POST https://fcs.eccang.com/fcs/api/web/fcsBillTaskList/add/task`（fcs 老工程）
```json
{
  "kdBillNos": [],
  "accountSetId": "663af71a38117c",
  "taskSource": 1,
  "wareHouseCode": [],
  "billType": "TccStkTransferOut",
  "pushCondition": "{\"startDate\":\"2026-10-01 00:00:00\",\"endDate\":\"2026-12-31 23:59:59\",\"dateType\":\"4\", ... ,\"accountSetId\":\"663af71a38117c\",\"sendStatus\":[],\"page\":1,\"pageSize\":20}"
}
```
- `pushCondition` 是 **JSON 字符串**（不是对象），内容为当前筛选条件 + `page`/`pageSize`。
- `billType="TccStkTransferOut"`（调拨出库单 / 头程出库），区别于采购入库 `CcrStkInStock`、销售出库 `XscSalOutStock`、销售退货 `XstSalReturnStock`。
- 响应：`{"code":"200","success":true,"message":"true","result":["2133229019604934656"]}`
- ★ **推单任务编号：`2133229019604934656`**（按用户要求回传）。异步任务，演示账套未授权金蝶，最终导出的 8 条数据均显示"未推送"。

---

## 三、删除金蝶单价（删除金蝶单据）★ 首次实操抓到包

### 3.1 前端交互
1. 点 `@e148 button "删除金蝶单据"` → 弹出确认对话框；点「确定」后发出删除请求并弹结果弹窗。
2. 与销售出库/退货不同：本 tab **不要求"先勾选推送成功的单据"**（前端没有"无推送成功单据，无法删除"的硬拦截），按条件删除。

### 3.2 请求 / 响应契约（本次真实抓包 n93）
`POST https://fcs.eccang.com/fcs/api/web/adsFirstShippingOut/deleteK3DocNum`（fcs 老工程）
```json
{
  "accountSetId": "663af71a38117c",
  "taskSource": 1,
  "tccDeleteCondition": {
    "startDate": "2026-10-01 00:00:00", "endDate": "2026-12-31 23:59:59",
    "dateType": "4", "operater": "", "otherSkuAttr": "0", "otherAttr": "4",
    "otherSkuValue": [], "otherValue": [], "sellers": [],
    "inWarehouseCodes": [], "outWarehouseCodes": [], "dataSourceList": [],
    "accountSetId": "663af71a38117c", "sendStatus": []
  }
}
```
响应：
```json
{"code":"200","success":true,"message":"true",
 "result":{"total":0,"success":0,"fail":0,"notExistCount":0,"failBillNo":[],"notExistList":[]}}
```
- `tccDeleteCondition` 是**对象**（不是字符串），内容为筛选条件（与列表请求体同构，无 `page`/`pageSize`）；**无 `deleteList`**（按条件删除，不是按单据号删除）。
- 各 tab 删除条件键：`ccrDeleteCondition`(采购入库) / `xscDeleteCondition`(销售出库) / `xstDeleteCondition`(销售退货) / **`tccDeleteCondition`**(头程出库)，路径前缀同步为 `/web/adsPurchase|adsSalesOrders|adsReturnOrders|adsFirstShippingOut/deleteK3DocNum`。
- 代码层佐证：`FcsAdsDeleteContainerPo`（字段 `companyCode`/`accountSetId`/`taskSource`/`deleteList[{billType,kdBillNos}]`/各 `*DeleteCondition`）、`FcsAdsDeletePo`；若按单据号删除，`deleteList[].billType` 应为 `TccStkTransferOut`。
- 本次因为条件窗口（2026-10~12 更新时间）内没有推送成功单据，返回 `total=0`（未实际删除任何单据），但**接口路径、请求体、响应结构均为真实抓包**，非代码层推断。

---

## 四、下载（导出文件已交付）

### 4.1 两步链路
① `POST https://fcs.eccang.com/fcs/api/web/export/fcsExport`
```json
{
  "accountSetId": "663af71a38117c",
  "exportTypes": ["FCS_ADS_FIRST_SHIPPING_OUT"],
  "params": "{\"startDate\":\"2024-04-01 00:00:00\",\"endDate\":\"2024-06-30 23:59:59\",\"dateType\":\"1\",\"operater\":\"\",\"otherSkuAttr\":\"0\",\"otherAttr\":\"4\",\"otherSkuValue\":[],\"otherValue\":[],\"sellers\":[],\"inWarehouseCodes\":[],\"outWarehouseCodes\":[],\"dataSourceList\":[],\"accountSetId\":\"663af71a38117c\",\"sendStatus\":[]}"
}
```
- `params` 为筛选条件 **JSON 字符串**（与 `pushCondition` 类似，但不含 `page`/`pageSize`）。
- 响应：`result` = uniqueId `53704e76ba3543de9f404ce9414715b7`。

② `POST https://base-api.eccang.com/api/v1/download-center/task/{uniqueId}` 轮询 → `status=已完成`、`name=头程出库`、`moduleName=金蝶`、`methodName=库存明细账`、`fileName=头程出库20261217000440.xlsx`、`fileType=xlsx`、`fileOssUrl`（签名链接，不落明文）。

### 4.2 交付文件
`库存明细账-头程出库-20261217000440.xlsx`（6229 B）
- **9 行**（表头 + 8 条数据）、**44 列**。
- 表头：推送状态 / 单据编码 / 发货仓库名称 / 发货仓库编码 / 到货仓库名称 / 到货仓库编码 / 状态 / 产品名称 / 仓库SKU / SellerSKU / FNSKU / 海外仓SKU / 序列号 / 是否组合产品 / 数据源 / 店铺 / 变动数量 / 币种 / 重量(KG) / 体积 / 单个预估费用(币种/运费/关税/其他/合计，5 列) / 单个真实费用(同 5 列) / 操作人 / 入库单号 / 头程总单号 / 计划单号 / 货件单号 / 追踪单号 / 提单号 / 柜号 / 物流供应商 / 运输方式 / 业务时间 / 更新时间 / 备注 / 推送失败原因。
- 样例：`未推送 | TCC202406000479243 | 【Test】Vintage Warehouse | TEST-W100 | 美西仓 | USFBA-W | 已出库 | 铃片铸铁单片装 | BKT-A-1PCS | 7T-TPDH-9LUI | X001FNFOIH …`；第二条 `TCC202405000470343 | 创智云城666 | 9090900909 | 虚拟仓库 | VM | 已完成 | 组合子件2 …`。
- 8 条全部"未推送"（演示账套未授权金蝶）。

---

## 五、切换账套（右上角下拉）

- 控件：`div.ratel-profit-select`（右上角，显示 `金蝶云星空 - qiwai`），React 受控；用临时 id + CSS selector 点击 `.ratel-profit-select-selector` 展开。
- 选项：**2 个账套**：`金蝶云星空 - qiwai`(`663af71a38117c`) / `65684ab38fec9e`。
- 切换本身**不发任何业务接口**（前端状态切换）；需重新点「搜索」才加载新账套数据。
- 已验证：切到 `65684ab38fec9e` 后列表请求体 `accountSetId` 变为 `65684ab38fec9e`（n68）；再切回 qiwai 亦然。
- 提示条遮挡：下载完成后出现"文件下载完成 /【头程出库】已生成"提示条，会遮住右上角下拉，需先点其 `icon: close` 关闭。

---

## 六、接口总表与其它

### 6.1 本次抓到的全部去重业务接口（9 个）

| # | 请求 ID | 方法 | 接口（域名） | 用途 |
|---|---|---|---|---|
| 1 | n4 | POST | `fcs /fcs/api/web/adsFirstShippingOut/getFirstShippingOutDataSourceList` | 数据源下拉（4 项） |
| 2 | n5 | POST | `fcs /fcs/api/web/common/queryWarehouse` | 发货/到货仓库下拉 |
| 3 | n6 | POST | `fcs /fcs/api/web/store/getFcsStoreList` | 店铺下拉 |
| 4 | n7 | POST | `fcs /fcs/api/web/pageColumns/getConfig` | 自定义列配置 |
| 5 | n8/n103/… | POST | `saasfcs /fcs/api/adsFirstShippingOut/getFcsAdsFirstShippingOutList` | 列表主查询（21+ 次） |
| 6 | n89 | POST | `fcs /fcs/api/web/fcsBillTaskList/add/task` | 推送金蝶（按条件），result[0]=任务编号 |
| 7 | n93 | POST | `fcs /fcs/api/web/adsFirstShippingOut/deleteK3DocNum` | 删除金蝶单据（按条件） |
| 8 | n105 | POST | `fcs /fcs/api/web/export/fcsExport` | 导出，`FCS_ADS_FIRST_SHIPPING_OUT` |
| 9 | n106 | POST | `base-api /api/v1/download-center/task/{uniqueId}` | 下载中心轮询取文件 |

### 6.2 新 token 直连用法（脱敏记录）
- 用户于本模块收尾时提供新 JWT（`ECCANG~…~SSO_SYS_USER`）；**放在 `x-access-token` 头**（也可同时放 `authorization`，但仅 `authorization` 或 `Bearer ` 前缀均返回 `eccang.api.error.code.9999 / token过期`；页面内 fetch 早前用 localStorage 旧 token 返回"登录失效，请重新登录"）。
- 直连示例：`POST https://saasfcs.eccang.com/fcs/api/adsFirstShippingOut/getFcsAdsFirstShippingOutList`，头 `Content-Type: application/json;charset=UTF-8` + `x-access-token: <JWT>`，body 与 §1.1 同构 → `{"code":"200","message":"true","data":{"records":[…],"total":8},…}`。
- 用途：绕过前端日历/跨度限制做全量条件探测（§1.4）。凭据不写入文档明文，中间临时文件已清理。

### 6.3 四个 tab 横向对照

| 项 | 采购入库 | 销售出库 | 销售退货 | **头程出库** |
|---|---|---|---|---|
| 列表接口 | `adsPurchase/getFcsAdsPurchaseList` | `adsSalesOrders/getFcsAdsSalesOrdersList` | `adsReturnOrders/getFcsAdsReturnOrdersList` | `adsFirstShippingOut/getFcsAdsFirstShippingOutList` |
| 单据号前缀 | CCR | XSC | XST | **TCC** |
| 推送方式 | 勾选单据 | 勾选单据 + **下拉菜单**选单据类型 | 勾选单据（普通按钮） | **按条件推送**（无需勾选） |
| billType | `CcrStkInStock` | `XscSalOutStock` | `XstSalReturnStock` | **`TccStkTransferOut`** |
| 推单任务编号 | 2133186266984570880 | 2133191818498236416 | 2133216443110219776 | **2133229019604934656** |
| 删除条件键 | `ccrDeleteCondition` | `xscDeleteCondition` | `xstDeleteCondition` | **`tccDeleteCondition`** |
| 删除接口是否实操 | 否（代码层） | 否（代码层） | 否（代码层） | **是（真实抓包）** |
| exportTypes | `FCS_ADS_PURCHASE` | `FCS_ADS_SALES_ORDERS` | `FCS_ADS_RETURN_ORDERS` | **`FCS_ADS_FIRST_SHIPPING_OUT`** |
| 数据位置 | 2026-01 | 2026-01 | 2026-01~03（更新时间 dt=4） | **2024-04~06（业务时间 dt=1）** |
| 导出文件列数/行数 | 38 列 / 71 条 | 43 列 / 14 条 | 24 列 / 1 条 | **44 列 / 8 条** |
| 隐藏类勾选 | 有 | 有 | 有（默认勾隐藏不推送） | **无** |
| dateType 枚举 | — | — | 业务时间 1 / **更新时间 4** | **业务时间 1 / 更新时间 4**（下拉直接显示值） |

---

## 七、遗留 / 注意事项
- 演示账套未授权金蝶：推送为异步任务，最终状态"未推送/推送失败（没有匹配到金蝶客户）"，因此无"推送成功"单据可用于按单据号删除；本次删除按条件执行返回 `total=0`。
- `getFcsStoreList` 的响应体在录制中未完整捕获（店铺可见 4 项，与其它模块同源 11 项），已在表中如实标注。
- 仓库 SKU / 追踪单号两个 popover 搜索组件内的「搜 索」按钮会触发列表请求（带上 `otherSkuValue`/`otherValue`），输入关键字本身不发请求。
- 非法 `dateType`（0/2/5~9）会让后端忽略日期过滤返回全表 8 条，属接口行为特性，非前端可用枚举，仅用于探测。
