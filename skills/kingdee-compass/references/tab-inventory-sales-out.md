# 金蝶云星空 — 库存明细账 · 销售出库：逐操作接口记录

> **包内运行时契约（kingdee-compass / F 域）**：本文件归属 `ec-yecai-center` 专家团金蝶云星空域，由 `yecai-kingdee-representative` 承接。`<entryId>` 为原实操入口占位，文中账套 / 单据 / 任务编号均为演示数据，不代表当前租户；写操作（推送金蝶、删除金蝶单据、配对 / 取消配对、自动配对开关、批量导入）必须先说明影响面并二次确认。凭据一律经 `skills/yecai-routing/scripts/yecai_secure_call.py` 注入，任何情况下不得把真实 token / 密码 / 密钥写入对话、日志或交付物。

> 来源：易仓 ERP「财务 → 库存明细账 → 销售出库」页面逐项实操捕获。
> 页面 URL：`https://home.eccang.com/entry/<entryId>/ERP/fms#/kingdee/inventory-detail`（如意版演示环境，进入后默认停在「采购入库」tab，需手动切到「销售出库」tab）。
> 捕获方式：浏览器网络请求录制（bsk debug + network），请求/响应体脱敏（JWT/OSS 签名不落明文）。记录时间：2026-12-16。
> 演示账套：`accountSetId=663af71a38117c`（金蝶云星空 - qiwai）；另有账套 `65684ab38fec9e`（见 §6 切换账套）。
> ⚠️ 数据特点：**与采购入库一样，演示数据集中在 2026-01**（默认业务时间 2026-11 查不到数据），演示推送用单据 `XSC20260131000004942`（仓库 WAYFAIRCG - wayfairCG仓）。该账套未授权金蝶，推送为异步任务且最终失败。

---

## 〇、关键结论（先读）

1. **两域名并存**（与采购入库一致）：`saasfcs.eccang.com`=新工程（列表 `adsSalesOrders/*`），`fcs.eccang.com`=老工程（`web/export/*`、`web/fcsBillTaskList/*`、`web/common/*`、`web/store/*`）。前缀 `https://<域名>/fcs/api/`；下载中心 `https://base-api.eccang.com/api/v1/download-center/*`。
2. **列表接口 = `POST /fcs/api/adsSalesOrders/getFcsAdsSalesOrdersList`（saasfcs）**；单据编码 `fcsBillNo`，XSC 开头。
3. **查询维度**：业务时间是"月份范围"选择器（开始月份/结束月份，如 2026-01~2026-01），可由「按天 / 按月」切换；`dateType`=1 业务时间 / 2 更新时间。
4. **推送金蝶是下拉按钮**：点「推送金蝶」弹出两个金蝶单据类型菜单——「销售出库单」(`billType=XscSalOutStock`)、「发货通知单」。推送返回**推单任务编号在 `result[0]`**（本次 `2133191818498236416`），务必回传给用户。
5. **删除金蝶单据有前置校验**：只能删"推送成功"（`sendStatus=1`）单据；勾选未推送单据报"已选择单据,无推送成功单据，无法【删除金蝶单据】"，不发请求。本次演示账套筛选"推送成功"返回 total=0，删除接口未能实操抓包，已从代码层确认路径与请求体（见 §3.2）。
6. **下载走两步**：①`fcsExport`（exportTypes=`FCS_ADS_SALES_ORDERS`）拿 uniqueId → ②`download-center/task/{uniqueId}` 轮询到"已完成"，取 `fileOssUrl` 下载 xlsx。
7. **切换账套**（用户说的"切换讨账"=右上角账套下拉）：qiwai(663af71a38117c) / 65684ab38fec9e；切换本身不发列表接口（前端状态切换），需重新点「搜索」才加载新账套数据。

---

## 一、查询条件（逐框 / 逐下拉，用户要求全覆盖）

### 1.1 列表主查询：`POST /fcs/api/adsSalesOrders/getFcsAdsSalesOrdersList`（saasfcs）
请求体（默认 2026-11 空数据版）：
```json
{"pageNo":1,"pageSize":20,"hideZero":0,"startDate":"2026-11-01 00:00:00","endDate":"2026-11-30 23:59:59",
 "dateType":"1","otherSkuAttr":"0","otherSkuValue":[],"otherAttr":"4","otherValue":[],
 "sellers":[],"warehouseCodes":[],"platformList":[],"accountSetId":"663af71a38117c",
 "sendStatus":[],"k3BillTypeList":[],"logisticsWarehouseTypes":[]}
```
- 有数据版：`startDate=2026-01-01 00:00:00`、`endDate=2026-01-31 23:59:59`（1月 14 条）。
- 筛选"推送成功"：`sendStatus:[1]`（0=未推送 / 1=推送成功 / 推送失败见列表展示，对应值未单独验证；本次响应 records 中 `sendStatus` 为字符串 "2" 表示推送失败）。
- `hideZero`=「隐藏单价为0的单据」勾选框（0/1）。
- 响应 `data.records[]` 共 **90 字段**，关键字段：`fcsBillNo`（单据编码 XSC…）、`sendStatus`/`sendStatusSource`（推送状态）、`failMessage`（推送失败原因，如"没有匹配到金蝶客户"）、`warehouseCode`/`warehouseDesc`（发货仓库）、`productBarcode`/`productTitle`（产品）、`platform`（平台）、`orderCode`/`warehouseNo`（订单号/仓库单号）、`buyerId`/`buyerName`（买家）、`opQuantity`（变动数量）、`currencyCode`（币种）、`opSalesPrice`/`unitPrice`（销售单价）、`spName`（temu物流）、`siteTime`（业务时间）、`dateType` 相关等。

### 1.2 查询条件逐框全表（用户强调"每一个框、每个下拉选项"）

| # | 筛选项 | 控件类型 | 数据源 | 实测选项 / 说明 / 请求体字段 |
|---|---|---|---|---|
| 1 | 发货仓库 | 多选下拉(checkbox+全选,带搜索) | `POST /fcs/api/web/common/queryWarehouse` | 全选 + `4PX_ASSWE - TSTEST`；但列表实际数据里有 WAYFAIRCG 等仓库（该下拉为初始化缓存，选项与本账套单据仓库不完全一致）→ `warehouseCodes` |
| 2 | 推送状态 | 多选下拉(checkbox+全选) | 前端枚举 | 全选 / 未推送 / 推送成功 / 推送失败（选"推送成功"→ `sendStatus:[1]`） |
| 3 | 平台 | 多选下拉(checkbox+全选,带搜索) | `POST /fcs/api/web/common/queryPlatform` | 72 个平台（amazon/b2c/manomano/shipstation/mall/ozon/m2c/shopify/catchau/tiktok/wish/linio/zoodmall/homedepot/qoo10/lazada/magento/ca/rakuten/temu/etsy/ascp/wayfairnew/aliexpresscn/shoplazza/semitemu/paypal/allegro/ebay/amazonvc/shein/shopline/mercadocbt/onbuy/cdiscount/fruugo/backmarket/aliexpress/ueeshop/shopee/magento2/woo/darty/joom/mercado/oberlo/xshoppy/teapplix/bigcommerce/walmart/dhgate/pm/yandex/kogan/coupang/daraz/newegg/b2w/fnac/shopyy/gigacloud/google/alibaba/tiktokad/real/groupon/otto/jumia/wildberries/jd/lowes/tophatter）→ `platformList` |
| 4 | 店铺 | 多选下拉(checkbox+全选,带搜索) | `POST /fcs/api/web/store/getFcsStoreList`（body `{"pageNo":1,"pageSize":10000}`） | `amazon_test_01` / `test` / `YY-b2c手机专卖` / `ebay_test_01` / `ebay_test_02` / `shopee_test_02` / `shopee_test_01` / `lazada_test_02` / `lazada_test_011` / `aliexpress_test_02` / `aliexpress_test_01` → `sellers` |
| 5 | 金蝶单据 | 多选下拉(checkbox+全选,带搜索) | `GET /fcs/api/web/common/getK3BillType?ecBillType=XSC` | 全选 / 销售出库单(`SAL_OUTSTOCK`) / 发货通知单(`SAL_DELIVERYNOTICE`) → `k3BillTypeList` |
| 6 | temu单价状态 | 多选下拉(checkbox+全选) | `GET /fcs/api/web/common/querySemiTemuStatus` | 全选 / 未获取到价格(`0`) / 产品申报价·活动价(`1`) / 结算报告-交易收入(`2`) / `--`(`""`) → `logisticsWarehouseTypes`（⚠️ 该筛选绑定的请求体字段待进一步确认，初始化呈现为 temu 半托单价状态） |
| 7 | 是否样赠 | 单选下拉 | `GET /fcs/api/adsSalesOrders/getSampleOrderOptions` | 否(`0`) / 是(`1`)（单选，选项 01/否/是） |
| 8 | 有真实发货日 | 单选下拉 | `GET /fcs/api/adsSalesOrders/getTrueShipDateOptions` | 有(`1`) / 空(`0`) |
| 9 | 操作人 | 文本框 | 手输 | `placeholder=请输入操作人`（本 tab 请求体未见独立字段，可能不参与查询或后端忽略） |
| 10 | 仓库SKU | 下拉+搜索 | 本地过滤（输入关键字无新请求，与采购入库一致） | `otherSkuAttr=0` + `otherSkuValue:[]` |
| 11 | 订单号 | 下拉+搜索 | 本地过滤（同类） | `otherAttr=4` + `otherValue:[]`，"请输入（支持模糊搜索）" |
| 12 | 业务时间 | 月份范围选择器（可切「按天/按月」） | 前端组件 | 开始月份/结束月份（如 2026-01~2026-01）；右上角可切 dateType：业务时间/更新时间 |
| 13 | 隐藏单价为0的单据 | 勾选框 | 前端 | `hideZero`（0 不隐藏 / 1 隐藏） |
| 14 | 自定义列 | 弹出勾选 | 前端 | 全选/取消 + 34 列（是否样赠/发货仓库/买家信息/.../业务时间/更新时间/订单备注），导出为 43 列（含推送状态/单据编码/金蝶单据/推送失败原因） |

> 下拉为自定义多选 `checkbox + 全选`；是否样赠、有真实发货日为单选 listbox。搜索维度类（仓库SKU/订单号）输入关键字**不发请求**，本地过滤。

### 1.3 初始化加载的下拉接口汇总（切换 tab 时一起请求）

| 接口 | 方法 | 域名 | 用途 |
|---|---|---|---|
| /fcs/api/web/common/queryWarehouse | POST | fcs | 发货仓库下拉 |
| /fcs/api/web/common/queryPlatform | POST | fcs | 平台下拉（72项） |
| /fcs/api/web/store/getFcsStoreList | POST | fcs | 店铺下拉 |
| /fcs/api/web/common/querySemiTemuStatus | GET | fcs | temu单价状态下拉 |
| /fcs/api/web/common/getK3BillType?ecBillType=XSC | GET | fcs | 金蝶单据下拉 |
| /fcs/api/adsSalesOrders/getTrueShipDateOptions | GET | saasfcs | 有真实发货日下拉 |
| /fcs/api/adsSalesOrders/getSampleOrderOptions | GET | saasfcs | 是否样赠下拉 |
| /fcs/api/web/pageColumns/getConfig | POST | fcs | 自定义列配置 |

---

## 二、勾选"推送金蝶"★（返回推单任务编号）

`POST /fcs/api/web/fcsBillTaskList/add/task`（fcs 老工程，@CheckToken）

**操作路径**：勾选单据 → 点「推送金蝶」按钮（带 down 下拉箭头）→ 弹出两个菜单「发货通知单」/「销售出库单」→ 选择「销售出库单」→ 弹窗"推送单据中"→ 完成后弹窗"已创建推单任务：{编号}"。

请求体（勾选单据 XSC20260131000004942，仓库 WAYFAIRCG，选"销售出库单"）：
```json
{"kdBillNos":["XSC20260131000004942"],
 "accountSetId":"663af71a38117c","taskSource":1,
 "wareHouseCode":["WAYFAIRCG"],"billType":"XscSalOutStock",
 "pushCondition":"{\"hideZero\":0,\"startDate\":\"2026-01-01 00:00:00\",\"endDate\":\"2026-01-31 23:59:59\",\"dateType\":\"1\",\"otherSkuAttr\":\"0\",\"otherSkuValue\":[],\"otherAttr\":\"4\",\"otherValue\":[],\"sellers\":[],\"warehouseCodes\":[],\"platformList\":[],\"accountSetId\":\"663af71a38117c\",\"sendStatus\":[],\"k3BillTypeList\":[],\"logisticsWarehouseTypes\":[],\"page\":1,\"pageSize\":20}"}
```
- 字段：`kdBillNos`=勾选单据编码数组、`wareHouseCode`=仓库编码数组、`billType`=`XscSalOutStock`（销售出库单；若选"发货通知单"则对应另一 billType，本次未实测）、`taskSource`=1、`pushCondition`=当前查询条件 JSON 串。
- 响应：`{"code":"200","success":true,"message":"true","result":["2133191818498236416"]}` —— **推单任务编号在 `result[0]`**，页面弹窗"已创建推单任务：…"并附"复制任务编号"按钮。
- 推送是**异步任务**：推送后列表该行状态仍显示"未推送"，需到「云星空任务」查看任务执行结果。稍后导出文件显示该单据变为"推送失败"（演示账套未授权金蝶，failMessage=没有匹配到金蝶客户）。
- ★ 实操回传：本次推单任务编号 = **2133191818498236416**（用户要求推送时把任务编号返回）。

---

## 三、删除金蝶单据（用户称"删除金蝶单价"）

### 3.1 前端校验（实操命中）
勾选"未推送"单据点删除 → 弹窗"**无请求数据：已选择单据,无推送成功单据，无法【删除金蝶单据】**"，**不发接口请求**。删除只针对"推送成功"（`sendStatus=1`）的单据。
- 实操筛选"推送成功"（请求体 `sendStatus:[1]`）→ 响应 `records:[]`、`total:0`（演示账套未授权金蝶、无推送成功行），故未能实操触发删除接口。

### 3.2 删除接口（代码层确认，未实操抓包）
`POST /fcs/api/adsSalesOrders/deleteK3DocNum`（新工程 saasfcs + 老工程 fcs 均有实现，路径前缀同列表；@CheckToken）
- 来源：
  - 新工程 `<代码工程 ec-saas-fcs>/.../FcsAdsSalesOrdersController.java` `@PostMapping("/deleteK3DocNum")`，`@Operation(summary="删除销售出库单推送记录")`，入参 `FcsAdsDeleteContainerDto`。
  - 老工程 `<代码工程 ec-fcs>/.../FcsAdsSalesOrdersController.java` `@PostMapping("/deleteK3DocNum")`，notes="删除销售出库单推送记录"，入参 `FcsAdsDeleteContainerPo`。
- 请求体 `FcsAdsDeleteContainerPo/Dto`：`{companyCode(后端从token注入), accountSetId, taskSource, deleteList:[{billType, kdBillNos}], xscDeleteCondition, ...}`。
  - `deleteList[].billType`=`XscSalOutStock`、`kdBillNos`=待删金蝶单据编码数组。
  - **销售出库专用条件字段 = `xscDeleteCondition`**（`FcsAdsSalesOrdersPo`）；区别于采购入库 `ccrDeleteCondition`。容器 PO 还含 xst/tcc/tcr/ysd/... 等各单据族条件字段，按业务族取用对应一个。

---

## 四、下载（导出当前筛选结果）★文件已下载

### 4.1 发起导出
`POST /fcs/api/web/export/fcsExport`（fcs 老工程）
请求体：
```json
{"accountSetId":"663af71a38117c","exportTypes":["FCS_ADS_SALES_ORDERS"],
 "params":"{\"hideZero\":0,\"startDate\":\"2026-01-01 00:00:00\",\"endDate\":\"2026-01-31 23:59:59\",\"dateType\":\"1\",...}"}
```
- `exportTypes=["FCS_ADS_SALES_ORDERS"]`（销售出库专用，区别于采购入库 `FCS_ADS_PURCHASE` 及其它 FCS_*）；`params`=当前查询条件 JSON 串。
- 响应：`result`=异步任务 uniqueId（本次 `f283312579b041cda50db1f0c5f16f4c`）。

### 4.2 下载中心取文件
`POST https://base-api.eccang.com/api/v1/download-center/task/{uniqueId}`（OPTIONS 预检 + POST）
- 响应 `data`：`name="销售出库"`、`moduleName="金蝶"`、`methodName="库存明细账"`、`fileType="xlsx"`、`fileName="销售出库20261216212943.xlsx"`、`status="已完成"`、`fileOssUrl`/`fileOssUrlList`（带签名的 OSS 链接，域名 `ec-zt-sz-fcs.oss-cn-shenzhen.aliyuncs.com/ec2009226441/fcsAdsSalesOrders/`，含 Expires/Signature，有时效）。
- 页面提示"【销售出库】已生成，你可以选择'立即下载'或稍后在导出中心查看"，附「立即下载」按钮。

### 4.3 已下载文件
- `库存明细账-销售出库-20261216212943.xlsx`（HTTP 200，7967 字节）——✅ 2026-01 全月数据：15 行（表头 + 14 条数据）。
  - 关键观察：刚推送的单据 `XSC20260131000004942` 在文件中状态为"**推送失败**"、末列"推送失败原因"=`没有匹配到金蝶客户`（推送异步任务，演示账套未授权金蝶 → 失败）。
  - 表头（43 列）：推送状态 | 单据编码 | 金蝶单据 | 发货仓库名称 | 发货仓库编码 | 买家ID | 买家姓名 | 销售订单状态 | 仓库订单状态 | 订单类型 | 产品名称 | 仓库SKU | 序列号 | SellerSKU | FNSKU | 海外仓SKU | 是否是组合产品 | 店铺 | 变动数量 | 币种 | 销售收入 | 含税单价 | 单价 | 税费 | 操作人 | 平台 | temu半托单价状态 | 订单号 | 仓库单号 | 追踪单号 | 参考编号 | 邮编 | 物流供应商 | 运输方式名称 | FBA配置 | 最晚发货时间 | 审核时间 | 平台返回的发货时间 | 业务时间 | 更新时间 | 订单备注 | 推送失败原因 | 是否样赠。

---

## 五、切换账套（用户说的"切换讨账"——右上角下拉）★

右上角单选下拉"金蝶云星空 - {账套}"（rc-select，class `ratel-profit-select`，DOM：`div.ratel-profit-select-single .ratel-profit-select-selector`），点开有 2 个账套：
- `金蝶云星空 - qiwai`（accountSetId=663af71a38117c）——有销售出库数据（2026-01，14 条）。
- `金蝶云星空 - 65684ab38fec9e`（accountSetId=65684ab38fec9e）——需重新搜索加载。
- 切换**不发独立接口**（前端状态切换），切换后需重新点「搜索」才加载新账套数据；重新搜索后请求体 `accountSetId` 从 `663af71a38117c` 变为 `65684ab38fec9e`（已实操验证）。
- ⚠️ 账套下拉是 React 受控组件，直接改 DOM value 不生效，需真实点击（bsk click 用 CSS selector 命中 `div.ratel-profit-select-selector`，再用真实 mousedown+mouseup 选中 option）。

---

## 六、接口速查表（去重）

| # | 操作 | 方法 | 路径 | 域名 |
|---|---|---|---|---|
| 1 | 列表查询 | POST | /adsSalesOrders/getFcsAdsSalesOrdersList | saasfcs |
| 2 | 发货仓库下拉 | POST | /web/common/queryWarehouse | fcs |
| 3 | 平台下拉 | POST | /web/common/queryPlatform | fcs |
| 4 | 店铺下拉 | POST | /web/store/getFcsStoreList | fcs |
| 5 | temu单价状态下拉 | GET | /web/common/querySemiTemuStatus | fcs |
| 6 | 金蝶单据下拉 | GET | /web/common/getK3BillType?ecBillType=XSC | fcs |
| 7 | 有真实发货日下拉 | GET | /adsSalesOrders/getTrueShipDateOptions | saasfcs |
| 8 | 是否样赠下拉 | GET | /adsSalesOrders/getSampleOrderOptions | saasfcs |
| 9 | 自定义列配置 | POST | /web/pageColumns/getConfig | fcs |
| 10 | 推送金蝶（建推单任务） | POST | /web/fcsBillTaskList/add/task | fcs |
| 11 | 删除金蝶单据（代码层） | POST | /adsSalesOrders/deleteK3DocNum | saasfcs/fcs |
| 12 | 发起导出 | POST | /web/export/fcsExport（FCS_ADS_SALES_ORDERS） | fcs |
| 13 | 下载中心查任务 | POST | /api/v1/download-center/task/{uniqueId} | base-api |

> 前缀：fcs/saasfcs 接口为 `https://<域名>/fcs/api/...`；download-center 为 `https://base-api.eccang.com/api/v1/...`。

---

## 七、与"采购入库"模块的关键差异（速记）

| 维度 | 采购入库 | 销售出库 |
|---|---|---|
| 列表接口 | adsPurchase/getFcsAdsPurchaseList | adsSalesOrders/getFcsAdsSalesOrdersList |
| 单据编码前缀 | CCR | XSC |
| 推送 billType | CcrStkInStock | XscSalOutStock（另有"发货通知单"选项） |
| 推送按钮 | 直接按钮 | 下拉按钮（发货通知单/销售出库单两种） |
| 删除条件字段 | ccrDeleteCondition | xscDeleteCondition |
| 导出 exportTypes | FCS_ADS_PURCHASE | FCS_ADS_SALES_ORDERS |
| 筛选项 | 到货仓库/供应商/采购公司/1688订单/采购单号 | 发货仓库/平台/店铺/金蝶单据/temu单价状态/是否样赠/有真实发货日/订单号 |
| 额外下拉接口 | 无 | queryPlatform/getFcsStoreList/querySemiTemuStatus/getK3BillType/getTrueShipDateOptions/getSampleOrderOptions |
| 特殊勾选框 | 无 | 隐藏单价为0的单据(hideZero) |

---

## 八、观察与待验证

- **业务时间默认是月份范围**（2026-11），演示数据实际在 2026-01——查不到数据时先换月份，别急着判定"无数据"。
- 推送返回任务编号在 `result[0]`（本次 **2133191818498236416**），用户要求回传；推送是异步，列表状态不会立刻变，稍后导出文件显示该单据"推送失败"（演示账套未授权金蝶）。
- 删除金蝶单据必须先筛"推送成功"；本次因账套未授权金蝶、推送成功 total=0，删除接口未实操抓包（代码层路径+请求体已确认）。
- 「发货通知单」推送选项（另一个 billType）本次未实测，仅见到菜单项。
- 「temu单价状态」下拉绑定的请求体字段未完全坐实（推测 logisticsWarehouseTypes，但名称语义不完全吻合），未逐项筛选验证；操作人文本框未在请求体见到独立字段。
- 发货仓库下拉选项（queryWarehouse=4PX_ASSWE）与列表实际数据仓库（WAYFAIRCG 等）不完全一致，疑为初始化缓存与单据数据源不同，未逐项筛选验证。
- 仓库SKU/订单号为本地过滤（输入不发请求）；账套下拉、日期月份选择器、月份/按天切换均为 React 受控组件，驱动需用真实点击而非 DOM value 赋值。
- 所有凭据脱敏；本次推送为演示环境写操作（任务 2133191818498236416），未推送真实金蝶账套数据（账套未授权）。
