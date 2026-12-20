# 金蝶云星空 — 库存明细账 · 头程入库：逐操作接口记录

> **包内运行时契约（kingdee-compass / F 域）**：本文件归属 `ec-yecai-center` 专家团金蝶云星空域，由 `yecai-kingdee-representative` 承接。`<entryId>` 为原实操入口占位，文中账套 / 单据 / 任务编号均为演示数据，不代表当前租户；写操作（推送金蝶、删除金蝶单据、配对 / 取消配对、自动配对开关、批量导入）必须先说明影响面并二次确认。凭据一律经 `skills/yecai-routing/scripts/yecai_secure_call.py` 注入，任何情况下不得把真实 token / 密码 / 密钥写入对话、日志或交付物。

> 来源：易仓 ERP「财务 → 库存明细账 → 头程入库」页面逐项实操捕获。
> 页面 URL：`https://home.eccang.com/entry/<entryId>/ERP/fms#/kingdee/inventory-detail`（<entryId> 如意版演示环境；进入默认停在「采购入库」tab，需手动切到「头程入库」tab）。
> 捕获方式：浏览器网络请求录制（bsk debug + network）；请求/响应体脱敏（JWT / OSS 签名不落明文）。记录时间：2026-12-17。
> 演示账套：`accountSetId=663af71a38117c`（金蝶云星空 - qiwai）；另账套 `65684ab38fec9e`（金蝶云星空 - 65684ab38fec9e）。
> ⚠️ 数据提示：默认 2026-11 为 0 条；数据从 2024-01 一直覆盖到 **2026-07**，2026-08 以后为 0。示例窗口取 **2026-05-01 ~ 2026-06-30（业务时间）= 40 条**。

---

## 〇、关键结论（先读）

1. **两域名并存**：`saasfcs.eccang.com`=新工程（列表 `/adsFirstShippingIn/getFcsAdsFirstShippingInList`、账套 `/authorization/list`）；`fcs.eccang.com`=老工程（下拉 `web/*`、推送 `web/fcsBillTaskList/add/task`、删除 `web/adsFirstShippingIn/deleteK3DocNum`、导出 `web/export/fcsExport`）；下载中心 `base-api.eccang.com/api/v1/download-center/task/{uniqueId}`。前缀 `https://<域名>/fcs/api/`。
2. **列表接口 = `POST /fcs/api/adsFirstShippingIn/getFcsAdsFirstShippingInList`（saasfcs）**；单据编码 `fcsBillNo`/`billNo`（**TCR** 开头，如 `TCR20260630000000376`）。请求体与头程出库同构但**多 `k3BillTypeList`**（对应"金蝶单据"筛选）。
3. **推送金蝶 = 勾选单据 + 下拉选单据类型（3 选 1）**；同时也是"按条件推送"（`pushCondition` 带整组筛选条件 + page/pageSize）。**3 个菜单项对应 3 个 billType**：
   - 分步式调入单 → **`TcrStkTransferIn`**
   - 直接调拨单 → **`TcrStkTransferDirect`**
   - 采购入库单 → **`TcrStkInStock`**
   请求 `POST /fcs/api/web/fcsBillTaskList/add/task`，响应 `result:["<推单任务编号>"]`，页面弹窗「推送金蝶 / 已创建推单任务：{编号}」。**推单编号务必回传用户**（本次见 §2.4）。
4. **金蝶单据筛选值（前端枚举，非接口）**：分布式调入单=`STK_TRANSFERIN`、直接调拨单=`STK_TransferDirect`；注意文案差一字（筛选"分布式调入单" vs 推送菜单"分步式调入单"）。
5. **删除金蝶单据**：前端先校验选中行是否有 `sendStatus==="1"`（推送成功）；没有则弹「无请求数据 / 已选择单据,无推送成功单据，无法【删除金蝶单据】」（实测命中，**未发请求**）。有成功单据时走 `POST /web/adsFirstShippingIn/deleteK3DocNum`，`body.deleteList` 为 **3 个 billType 分组的单据号数组**（区别于头程出库的 `tccDeleteCondition` 按条件删除）。
6. **下载走两步**：① `fcsExport`（`exportTypes:["FCS_ADS_FIRST_SHIPPING_IN"]`，`params`=筛选条件 JSON 字符串）拿 `uniqueId` → ② `download-center/task/{uniqueId}` 取 `fileOssUrl` 下载。本次导出 **45 列 / 40 条**。页面另提示「下载文件准备完成 /【头程入库】…立即下载 / 导出」。
7. **切换账套**（右上角下拉）：2 个账套 qiwai(`663af71a38117c`) ↔ `65684ab38fec9e`；切换本身不发接口，重新点「搜索」后请求体 `accountSetId` 随之变化（两个账套同窗口均为 40 条）。
8. **sendStatus 枚举**（前端）：`0=未推送`、`1=推送成功`、`2=推送失败`；示例窗口 40 条 `sendStatus="2"`，导出文件全部显示"推送失败"（演示账套未授权金蝶，异步推送失败）。
9. **日期筛选**：`dateType` 下拉 `1=业务时间 / 4=更新时间`；月份范围选择器（可切按天/按月），**最多跨 3 个月**（`disabledDate`：`t < 始月 - 3month` 或 `t > 始月 + 3month` 禁用）。

---

## 一、查询条件（逐框 / 逐下拉全覆盖）

### 1.1 列表主查询：`POST /fcs/api/adsFirstShippingIn/getFcsAdsFirstShippingInList`（saasfcs）

默认请求体（2026-11 空数据版）：
```json
{"pageNo":1,"pageSize":20,"startDate":"2026-11-01 00:00:00","endDate":"2026-11-30 23:59:59","dateType":"1",
 "operater":"","otherSkuAttr":"0","otherAttr":"4","otherSkuValue":[],"otherValue":[],
 "sellers":[],"inWarehouseCodes":[],"outWarehouseCodes":[],"dataSourceList":[],
 "accountSetId":"663af71a38117c","sendStatus":[],"k3BillTypeList":[]}
```
- **有数据版**：`startDate=2026-05-01 00:00:00`、`endDate=2026-06-30 23:59:59`、`dateType="1"` → **total=40**（pageSize=20，共 2 页）。
- 组合筛选实测（金蝶单据=分布式调入单 + 数据源=调拨）：请求体追加 `"dataSourceList":["2"]`、`"k3BillTypeList":["STK_TRANSFERIN"]` → total=0。
- 响应：`{"code":"200","message":"true","data":{"records":[…],"pageNo":1,"pageSize":20,"total":40}}`。
- 行对象关键字段（页面渲染 / 导出用）：`fromWarehouseId/Code/Desc/Country`、`toWarehouseId/Code/Desc/Country`、`dataSource`（数据源）、`billOrderNo`、`pdStatus`、`billNo`/`fcsBillNo`（单据编码 TCR…）、`billType`（推送后回写金蝶单据类型）、`k3BillType`、`k3BillName`（金蝶单据）、`sendStatus`（"0"/"1"/"2"）、`sendStatusSource`；页面/导出还带：入库单号、头程总单号、计划单号、货件单号、追踪单号、仓库SKU/SellerSKU/FNSKU/海外仓SKU/是否组合产品、店铺、变动数量(`pdPutawayQty`)、币种、重量(KG)/体积、单个预估费用（币种/运费/关税/其他/合计）、单个真实费用（同 5 列）、物流供应商、运输方式、提单号、柜号、操作人、业务时间、更新时间、备注、推送失败原因。

### 1.2 查询条件逐框全表（逐框 / 逐下拉）

| # | 筛选项 | 控件类型 | 数据源 | 实测选项 / 说明 / 请求体字段 |
|---|---|---|---|---|
| 1 | 发货仓库 | 多选下拉(全选+搜索) | `POST /fcs/api/web/common/queryWarehouse`（body `{"accountSetId":"","keywords":""}`） | 全选 / `4PX_ASSWE - TSTEST`（value=`4PX_ASSWE`）→ `outWarehouseCodes` |
| 2 | 推送状态 | 多选下拉(全选) | 前端枚举 | 全选 / 未推送(0) / 推送成功(1) / 推送失败(2) → `sendStatus` |
| 3 | 到货仓库 | 多选下拉(全选+搜索) | 同 `queryWarehouse`（缓存） | 全选 / `4PX_ASSWE - TSTEST` → `inWarehouseCodes` |
| 4 | 店铺 | 多选下拉(全选+搜索) | `POST /fcs/api/web/store/getFcsStoreList`（body `{"pageNo":1,"pageSize":10000}`） | 页面下拉可见 4 项：`amazon_test_01` / `test` / `YY-b2c手机专卖` / `ebay_test_01` → `sellers` |
| 5 | 金蝶单据 | 多选可搜索下拉 | **前端枚举**（不是接口） | 全选 / `分布式调入单`(value=`STK_TRANSFERIN`) / `直接调拨单`(value=`STK_TransferDirect`) → `k3BillTypeList`；实测选分布式调入单 → `["STK_TRANSFERIN"]` |
| 6 | 操作人 | 文本框 | 手输 | placeholder「请输入操作人」→ `operater` |
| 7 | 仓库SKU（属性+值） | 属性单选下拉 + 模糊搜索 popover（带「清 空」「搜 索」） | 属性前端枚举；值本地过滤（输入不发请求） | 属性下拉 `0=仓库SKU / 1=sellerSKU / 2=fnsku / 3=海外仓sku`（下拉文本 `0|1|仓库SKU|sellerSKU|fnsku|海外仓sku`）→ `otherSkuAttr`（默认 `0`）；值输入框「请输入（支持模糊搜索）」→ `otherSkuValue:[]` |
| 8 | 追踪单号（属性+值） | 属性单选下拉 + 模糊搜索 popover | 属性前端枚举；值本地过滤 | 属性下拉 `4=追踪单号 / 5=单据编码 / 6=入库单号 / 7=货件单号 / 8=头程单号 / 9=计划单号 / 10=提单号 / 11=柜号 / 12=上架单号`（下拉文本 `4|5|追踪单号|单据编码|入库单号|货件单号|头程单号|计划单号|提单号|柜号|上架单号`）→ `otherAttr`（默认 `4`）；值 → `otherValue:[]` |
| 9 | 数据源 | 多选下拉(全选) | **`GET /fcs/api/web/adsFirstShippingIn/getFirstShippingInDataSourceList`** | 全选 / `FBA头程`(0) / `海外仓头程`(1) / `调拨`(2) / `无api头程`(3) → `dataSourceList`；实测选调拨 → `["2"]` |
| 10 | 业务时间 | 月份范围选择器（可切按天/按月，跨最多 3 个月）+ 类型下拉 | 前端组件 | 开始月份/结束月份；类型下拉文本 `1|4|业务时间|更新时间` → `dateType`=`1`(业务时间) / `4`(更新时间)；`startDate`/`endDate` |
| 11 | 搜 索 / 重 置 | 按钮 | 前端 | 搜索触发列表接口；重置恢复默认（2026-11 月份范围 + 默认属性 0/4） |
| 12 | 自定义列 | 弹出勾选 | `POST /fcs/api/web/pageColumns/getConfig`（body `{"pageKey":"fcsAdsFirstShippingIn"}`） | 本次返回空配置 `{"pageKey":null,"pageValue":null,"sortValue":null}`；页面默认 32 列（含勾选/推送状态/单据编码/金蝶单据），导出 45 列（含推送失败原因） |

> 本 tab **没有**「隐藏单价为0」「隐藏不推送」等隐藏类勾选（请求体无 `hideZero`/`hideLimit`）。表格列头 "金蝶单据" 带 `question-circle` 说明图标。
> 搜索维度（仓库SKU / 追踪单号）的模糊搜索 popover 内输入不发请求（本地过滤），popover 里带「清 空」「搜 索」按钮。

### 1.3 初始化加载接口汇总（切到本 tab 时）

| 接口 | 方法 | 域名 | 用途 |
|---|---|---|---|
| /fcs/api/web/adsFirstShippingIn/getFirstShippingInDataSourceList | GET | fcs | 数据源下拉（4 项） |
| /fcs/api/web/common/queryWarehouse | POST | fcs | 发货/到货仓库下拉 |
| /fcs/api/web/store/getFcsStoreList | POST | fcs | 店铺下拉 |
| /fcs/api/web/pageColumns/getConfig | POST | fcs | 自定义列配置（`pageKey=fcsAdsFirstShippingIn`） |
| /fcs/api/authorization/list | GET | saasfcs | 右上角账套下拉（`accountSetId` 等） |
| /fcs/api/adsFirstShippingIn/getFcsAdsFirstShippingInList | POST | saasfcs | 列表主查询 |

> 同屏还能看到 `web/supplier/querySupplier`、`web/company/getFcsCompanyPageList` 等请求（属采购入库 tab 初始化，缓存同源，不是本 tab 的筛选项）。

### 1.4 数据定位（逐月探测）

- 默认（2026-11）任意 `dateType` 均 total=0。
- 直连探测 2024-01 ~ 2026-12 × `dateType`=1/4 矩阵结果：**2024-01 ~ 2026-07 每月均有数据**（如 2026-05 dt=1 → 27 条、2026-06 dt=1 → 13 条、2026-07 dt=4 → 285 条、2024-12 dt=4 → 2468 条）；**2026-08 ~ 2026-12 全部为 0**。
- 本次实操窗：前端日历把「开始日期」从 2026-11 往回翻 6 个月到 2026 年 5 月面板，点 5 月 1 日 / 6 月 30 日 → 选 `业务时间` → 搜索 → **40 条**（2 页，20 条/页）。

---

## 二、勾选「推送金蝶」（下拉三选一）

### 2.1 按钮形态与下拉菜单
- 按钮：`推送金蝶`（带 down 箭头的下拉按钮）。
- 点开后菜单 3 项（`.ratel-profit-dropdown-menu-item`）：
  1. **分步式调入单** → `billType="TcrStkTransferIn"`
  2. **直接调拨单** → `billType="TcrStkTransferDirect"`
  3. **采购入库单** → `billType="TcrStkInStock"`
- 前端逻辑（`dataPushToKindee(url, selectedListData, payload, true)`，第 4 参=true）：
  - 未勾选单据也可推（按条件推）：`kdBillNos=[]`、`wareHouseCode=[]`；
  - 勾选单据时：`kdBillNos = selectedListData.filter(sendStatus!=="1").map(fcsBillNo)`；`wareHouseCode = selectedListData.filter(sendStatus!=="1").map(toWarehouseCode)`；
  - 选中单据全部 `sendStatus==="1"` 时弹「无请求数据 / 已选择单据,都是推送成功的单据，无法【推送金蝶】」；
  - 点击后弹确认「推送单据中 / 正在执行，稍等片刻」→ 成功后弹「推送金蝶 / 已创建推单任务：{编号} / 取 消 / 复制任务编号」。

### 2.2 请求 / 响应契约（勾选 1 条实测，抓包 d79089cc41100:n8）
`POST https://fcs.eccang.com/fcs/api/web/fcsBillTaskList/add/task`
```json
{
  "kdBillNos": ["TCR20260630000000376"],
  "accountSetId": "663af71a38117c",
  "taskSource": 1,
  "wareHouseCode": ["000123"],
  "billType": "TcrStkTransferIn",
  "pushCondition": "{\"startDate\":\"2026-05-01 00:00:00\",\"endDate\":\"2026-06-30 23:59:59\",\"dateType\":\"1\",\"operater\":\"\",\"otherSkuAttr\":\"0\",\"otherAttr\":\"4\",\"otherSkuValue\":[],\"otherValue\":[],\"sellers\":[],\"inWarehouseCodes\":[],\"outWarehouseCodes\":[],\"dataSourceList\":[],\"accountSetId\":\"663af71a38117c\",\"sendStatus\":[],\"k3BillTypeList\":[],\"page\":1,\"pageSize\":20}"
}
```
响应：
```json
{"code":"200","success":true,"message":"true","responseId":"1797439368605108ec5c365a946d99c2f021676c64c32","result":["2133241443997409280"]}
```
- `pushCondition` 为**筛选条件 JSON 字符串**（含 `page`/`pageSize`）。
- 推单结果异步执行（演示账套未授权金蝶 → 导出文件显示"推送失败"）。

### 2.3 未勾选（按条件推）实测（抓包 d79089cc41100:n4）
```json
{"kdBillNos":[],"accountSetId":"663af71a38117c","taskSource":1,"wareHouseCode":[],"billType":"TcrStkTransferDirect","pushCondition":"{…同上条件…}"}
```
响应 `result:["2133240251393204224"]`。

### 2.4 ★ 本次推单任务编号（已回传用户）
| # | 单据类型(菜单) | billType | 勾选 | 任务编号 |
|---|---|---|---|---|
| 1 | 分步式调入单 | `TcrStkTransferIn` | 未勾选(按条件) | **2133239622079832064** |
| 2 | 直接调拨单 | `TcrStkTransferDirect` | 未勾选(按条件) | **2133240251393204224** |
| 3 | 分步式调入单 | `TcrStkTransferIn` | 勾选 `TCR20260630000000376`（kdBillNos 带上、wareHouseCode `000123`） | **2133241443997409280** |

---

## 三、删除金蝶单据（勾选校验 + 代码层请求体）

### 3.1 前端校验（实测）
- 勾选 1 条 `TCR20260630000000376`（`sendStatus="2"` 推送失败）→ 点「删除金蝶单据」→ 弹窗：
  **「无请求数据 / 已选择单据,无推送成功单据，无法【删除金蝶单据】」**，**不发请求**。
- 校验逻辑（前端）：`selectedListData.filter(sendStatus==="1")` 为空且已选择 → 拦截。

### 3.2 有推送成功单据时的流程（代码层）
1. 确认框 1：标题「确定删除金蝶单据？」内容「点击【确定】后，将删除这部分推送成功的单据，单据推送状态变回未推送」。
2. 确认框 2（点确定同时）：标题「正在删除金蝶单据」内容「因删除金蝶单据需要调用金蝶服务，故删除速度也会受服务影响，请您在10分钟后再刷新单据推动状态」。
3. 发请求：
`POST https://fcs.eccang.com/fcs/api/web/adsFirstShippingIn/deleteK3DocNum`
```json
{
  "accountSetId": "663af71a38117c",
  "taskSource": 1,
  "deleteList": [
    {"billType": "TcrStkTransferIn", "kdBillNos": ["<selected.sendStatus==='1' && billType==='TcrStkTransferIn' 的 fcsBillNo>"]},
    {"billType": "TcrStkTransferDirect", "kdBillNos": ["…"]},
    {"billType": "TcrStkInStock", "kdBillNos": ["…"]}
  ]
}
```
- 无 `ccrDeleteCondition`/`xscDeleteCondition`/`xstDeleteCondition`/`tccDeleteCondition` 这类条件键；本 tab 是**按单据号 + 3 类 billType 分组 deleteList**（前端 `deletePushDataRecord("/adsFirstShippingIn/deleteK3DocNum", selectedListData, {accountSetId, taskSource:1, deleteList:[…]})`）。
- ⚠️ 因演示账套未授权金蝶，推单最后为"推送失败"（`sendStatus="2"`），无 `sendStatus="1"` 的推送成功单据 → 删除被前端拦截，接口**未实际抓包**，本节请求体为**前端源码层**（如实标注）。

---

## 四、下载（导出文件已交付）

### 4.1 两步链路
① 点下载图标（erp download）→ `POST https://fcs.eccang.com/fcs/api/web/export/fcsExport`
```json
{
  "accountSetId": "663af71a38117c",
  "exportTypes": ["FCS_ADS_FIRST_SHIPPING_IN"],
  "params": "{\"startDate\":\"2026-05-01 00:00:00\",\"endDate\":\"2026-06-30 23:59:59\",\"dateType\":\"1\",\"operater\":\"\",\"otherSkuAttr\":\"0\",\"otherAttr\":\"4\",\"otherSkuValue\":[],\"otherValue\":[],\"sellers\":[],\"inWarehouseCodes\":[],\"outWarehouseCodes\":[],\"dataSourceList\":[],\"accountSetId\":\"663af71a38117c\",\"sendStatus\":[],\"k3BillTypeList\":[]}"
}
```
- 响应：`result` = uniqueId `adca63e0ea2c4cbb9f342210f9f2264e`。
- 页面提示：「下载文件准备完成 / 查看 /【头程入库】你可以选择"立即下载"或稍后在导出中心查看 / 立即下载 / 导出」。

② `POST https://base-api.eccang.com/api/v1/download-center/task/adca63e0ea2c4cbb9f342210f9f2264e`
- 响应 `data`：`id=2169225`、`systemCode=fms`、`companyCode=ec2009226441`、`uniqueId=adca63e0ea2c4cbb9f342210f9f2264e`、`name=头程入库`、`moduleName=金蝶`、`methodName=库存明细账`、`fileType=xlsx`、`fileName=头程入库20261217004404.xlsx`、`status=已完成`、`fileOssUrl`（OSS 签名链接，不落明文）。

### 4.2 交付文件
`库存明细账-头程入库-20261217004404.xlsx`（13078 B）
- **41 行**（表头 + 40 条数据）、**45 列**。
- 表头：推送状态 / 单据编码 / 金蝶单据 / 发货仓库名称 / 发货仓库编码 / 到货仓库名称 / 到货仓库编码 / 上架单号 / 状态 / 产品名称 / 仓库SKU / SellerSKU / FNSKU / 海外仓SKU / 是否组合产品 / 数据源 / 店铺 / 币种 / 变动数量 / 重量（KG） / 体积 / 单个预估费用(币种/运费/关税/其他/合计) / 单个真实费用(币种/运费/关税/其他/合计) / 操作人 / 入库单号 / 头程总单号 / 计划单号 / 货件单号 / 追踪单号 / 物流供应商 / 运输方式 / 提单号 / 柜号 / 业务时间 / 更新时间 / 备注 / 推送失败原因。
- 样例：第 1 行 `推送失败 | TCR20260630000000376 | -- | -- | -- | 国内虚拟仓 | 000123 | PA3126062930001 | 已完成 | JJ OO's Purple Floral Print Mini Dress | 26000002580300051 | … | 海外仓头程 | … | 20 | 10.00 …`
- 40 条全部"推送失败"（演示账套未授权金蝶）；"金蝶单据"列均为 `--`。

---

## 五、切换账套（右上角下拉）

- 控件：页面右上角 `div.ratel-profit-select`（显示「金蝶云星空 - qiwai」）；选项实际值 2 个：
  - `金蝶云星空 - qiwai` → `accountSetId=663af71a38117c`
  - `金蝶云星空 - 65684ab38fec9e` → `accountSetId=65684ab38fec9e`
- 切换本身**不发接口**（前端状态切换）；切换后重新点「搜索」：
  - 切到 `65684ab38fec9e`：列表请求体 `accountSetId` 变 `65684ab38fec9e`，同窗口（2026-05~06 业务时间）**total=40**；
  - 切回 `663af71a38117c`：同窗口仍 40 条。
- 实测抓包（d79089cc41100:n18 / n20）request 中 `accountSetId` 随下拉变化。

---

## 六、接口总表与其它

### 6.1 本次涉及的去重接口（10 个）
| # | 方法 | 接口（域名） | 用途 |
|---|---|---|---|
| 1 | GET | `fcs /fcs/api/web/adsFirstShippingIn/getFirstShippingInDataSourceList` | 数据源下拉（4 项） |
| 2 | POST | `fcs /fcs/api/web/common/queryWarehouse` | 发货/到货仓库下拉 |
| 3 | POST | `fcs /fcs/api/web/store/getFcsStoreList` | 店铺下拉 |
| 4 | POST | `fcs /fcs/api/web/pageColumns/getConfig` | 自定义列配置（pageKey=fcsAdsFirstShippingIn） |
| 5 | GET | `saasfcs /fcs/api/authorization/list` | 账套下拉（accountSetId） |
| 6 | POST | `saasfcs /fcs/api/adsFirstShippingIn/getFcsAdsFirstShippingInList` | 列表主查询 |
| 7 | POST | `fcs /fcs/api/web/fcsBillTaskList/add/task` | 推送金蝶（3 种 billType），`result[0]`=推单任务编号 |
| 8 | POST | `fcs /fcs/api/web/adsFirstShippingIn/deleteK3DocNum` | 删除金蝶单据（前端校验未命中，代码层） |
| 9 | POST | `fcs /fcs/api/web/export/fcsExport` | 导出，`FCS_ADS_FIRST_SHIPPING_IN` |
| 10 | POST | `base-api /api/v1/download-center/task/{uniqueId}` | 下载中心取文件 |

### 6.2 五个 tab 横向对照
| 项 | 采购入库 | 销售出库 | 销售退货 | 头程出库 | **头程入库** |
|---|---|---|---|---|---|
| 列表接口 | `adsPurchase/getFcsAdsPurchaseList` | `adsSalesOrders/getFcsAdsSalesOrdersList` | `adsReturnOrders/getFcsAdsReturnOrdersList` | `adsFirstShippingOut/getFcsAdsFirstShippingOutList` | **`adsFirstShippingIn/getFcsAdsFirstShippingInList`** |
| 单据号前缀 | CCR | XSC | XST | TCC | **TCR** |
| 推送方式 | 勾选单据 | 勾选单据 + 下拉(2 选 1) | 勾选单据(普通按钮) | 按条件推送 | **勾选单据 + 下拉(3 选 1)**（未选也可按条件推） |
| billType | `CcrStkInStock` | `XscSalOutStock` | `XstSalReturnStock` | `TccStkTransferOut` | **`TcrStkTransferIn` / `TcrStkTransferDirect` / `TcrStkInStock`** |
| 删除条件 | `ccrDeleteCondition` | `xscDeleteCondition` | `xstDeleteCondition` | `tccDeleteCondition`(按条件) | **`deleteList`(3 组 billType+kdBillNos)**（代码层） |
| exportTypes | `FCS_ADS_PURCHASE` | `FCS_ADS_SALES_ORDERS` | `FCS_ADS_RETURN_ORDERS` | `FCS_ADS_FIRST_SHIPPING_OUT` | **`FCS_ADS_FIRST_SHIPPING_IN`** |
| 数据位置 | 2026-01 | 2026-01 | 2026-01~03（dt=4） | 2024-04~06（dt=1） | **2024-01~2026-07；示例 2026-05~06** |
| 导出列数/行数 | 38 列 / 71 条 | 43 列 / 14 条 | 24 列 / 1 条 | 44 列 / 8 条 | **45 列 / 40 条** |
| dateType 枚举 | — | — | 1 / 4 | 1 / 4 | 1 业务时间 / 4 更新时间 |

### 6.3 注意 / 遗留
- 本 tab 的典型行 `sendStatus="2"`（推送失败）——演示账套未授权金蝶，推送异步任务最终都是失败；所以「删除金蝶单据」始终被前端拦截（"无推送成功单据"），未能真实抓到 deleteK3DocNum 请求（请求体为前端源码层）。
- 推送 3 个菜单项均已实测成功拿到推单编号（见 §2.4），其中第 1、2 次为未勾选按条件推，第 3 次为勾选 1 条推。
- 金蝶单据筛选文案「分布式调入单」与推送菜单文案「分步式调入单」不同（一字之差，两者 value 也不同概念：筛选值是金蝶单据类型 `STK_TRANSFERIN`；推送 billType 是易仓推单类型 `TcrStkTransferIn`）。
- 数据用尽提示：2026-08 以后无数据，需切到 2026-07 及之前月份。
