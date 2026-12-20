# 金蝶云星空 — 库存明细账 · 标准应收：逐操作接口记录

> **包内运行时契约（kingdee-compass / F 域）**：本文件归属 `ec-yecai-center` 专家团金蝶云星空域，由 `yecai-kingdee-representative` 承接。`<entryId>` 为原实操入口占位，文中账套 / 单据 / 任务编号均为演示数据，不代表当前租户；写操作（推送金蝶、删除金蝶单据、配对 / 取消配对、自动配对开关、批量导入）必须先说明影响面并二次确认。凭据一律经 `skills/yecai-routing/scripts/yecai_secure_call.py` 注入，任何情况下不得把真实 token / 密码 / 密钥写入对话、日志或交付物。

> 来源：易仓 ERP「财务 → 库存明细账 → 标准应收」页面逐项实操捕获。
> 页面 URL：`https://home.eccang.com/entry/<entryId>/ERP/fms#/kingdee/inventory-detail`（<entryId> 如意版演示环境；进入默认停在「采购入库」tab，需手动切到「标准应收」tab，即 10 个业务 tab 的第 9 个，面板 id `rc-tabs-0-panel-StandardReceipt`）。
> 捕获方式：浏览器网络请求录制（bsk debug + network）；请求/响应体脱敏（JWT / OSS 签名不落明文）。记录时间：2026-12-17。
> 演示账套：`accountSetId=663af71a38117c`（金蝶云星空 - qiwai）；另账套 `65684ab38fec9e`（金蝶云星空 - 65684ab38fec9e）。
> ⚠️ 前端组件根 class 与组装拆卸/销售出库等共用 `div.sales-out`；fieldKey=`fcsAdsReceivableOrders`；单据号前缀 **YSD**（`YSD202407000173996`）。
> ⚠️ 数据提示：全表仅 **6 条**（两账套相同）。默认窗口 2026-11 + `hideLimit=1` → 0。业务日期（postedDateDay）分布：2023-10-05、2024-01-10、2024-03-04、2024-03-22、2024-04-16、2024-04-18；更新时间（ecUpdateTime）6 条全部为 `2026-06-26 09:18:13`。**实操窗口取「更新时间 dateType=3 + 2026-06-01~2026-06-30 + 取消隐藏 hideLimit=0」→ 6 条**（全为未推送 sendStatus=0）。
> ⚠️ 本模块的列表是「**按日汇总**」：接口名 `...DailySummaryList`，一行 = 一天×店铺×平台×交易类型的汇总；点「操作 → 明细」才看单行产品/源单明细。

---

## 〇、关键结论（先读）

1. **两域名并存**：`saasfcs.eccang.com`=新工程（列表 `/adsReceivableOrders/getFcsAdsReceivableOrdersDailySummaryList`、账套 `/authorization/list`）；`fcs.eccang.com`=老工程（下拉 `web/adsReceivableOrders/getTransactionTypeList`、`web/adsReceivableOrders/getReceivableDataSourceList`、`web/common/queryPlatform`、`web/store/getFcsStoreList`、`web/common/queryWarehouse`、`web/pageColumns/getConfig`、明细 `web/adsReceivableOrders/getFcsAdsReceivableOrdersList`、推送 `web/fcsBillTaskList/add/task`、删除 `web/adsReceivableOrders/deleteK3DocNum`、导出 `web/export/fcsExport`）；下载中心 `base-api.eccang.com/api/v1/download-center/task/{uniqueId}`。前缀 `https://<域名>/fcs/api/`。
2. **列表接口 = `POST /fcs/api/adsReceivableOrders/getFcsAdsReceivableOrdersDailySummaryList`（saasfcs）**，请求体含 **`hideLimit`**（默认 1）、`dateType`、`accountSetId`、`otherAttr/otherValue`、`platformUsernames`、`sellers`、`warehouseCodes`、`transactionTypeList`、`dataSourceList`、`platformList`、`sendStatus`。
3. **「推送金蝶」是下拉按钮（2 个菜单项）**：`data-menu-id=arReceivable`「标准应收单」→ `billType=YsdArReceivable`；`data-menu-id=salReturnStock`「销售退货单」→ `billType=YsdSalReturnStock`。均走 `POST /fcs/api/web/fcsBillTaskList/add/task`，body `{kdBillNos, accountSetId, taskSource:1, wareHouseCode, billType, pushCondition}`；**本次推单编号：标准应收单 `2133369978657398784`、销售退货单 `2133370110123663360`**（见 §2）。
4. **推送为异步任务并回写状态**：两次推送后重新查询，6 条全部变为 `sendStatus="2"`（推送失败），`failMessage="交易类型不在允许推送范围内，仅退货和退货退款才可推送销售退货单"`（来源：销售退货单任务按条件命中了全部 6 条）；单条「标准应收单」任务的失败原因是 `没有匹配到金蝶物料:【HO19158,HO19158】`（见 §2.4，明细导出可见）。
5. **删除金蝶单据**：勾选未推送（sendStatus≠1）单据 → 前端拦截「无请求数据 / 已选择单据,无推送成功单据，无法【删除金蝶单据】」（**未发请求**）；**不勾选（空选）→ 确认后按条件删除**：`POST /fcs/api/web/adsReceivableOrders/deleteK3DocNum`，body `{accountSetId, taskSource:1, ysdDeleteCondition:{...当前筛选条件...}}`（**无 pageNo**），实测 `result={total:0,...}`，页面弹「删除金蝶单据结果 / 已删除0条」。勾选到 sendStatus=1 时前端会组装 `deleteList:[{billType, kdBillNos}]`（源码推导，未触发）。
6. **下载不是单图标，而是工具栏图标下拉「下载列表 / 下载明细」**（`.icon-wrap` 点击后 `.ratel-profit-dropdown-menu-item`）：
   - 下载列表 → `fcsExport` `exportTypes:["FCS_ADS_RECEIVABLE_ORDERS_DAILY_SUMMARY"]` → uniqueId `9f369681b62f41ed8137c95fdf6c8dd7` → download-center id `2169657`、`fileName=标准应收20261217091645.xlsx`；
   - 下载明细 → `fcsExport` `exportTypes:["FCS_ADS_RECEIVABLE_ORDERS"]` → uniqueId `c3ffd3cc3a784c6cad1387b4c79491f9` → download-center id `2169659`、`fileName=标准应收明细20261217091711.xlsx`。
   两文件已下载交付（见 §4）。
7. **点「操作 → 明细」** 打开「标准应收明细」弹窗，接口 `POST /fcs/api/web/adsReceivableOrders/getFcsAdsReceivableOrdersList`，body 带 `receivableDailySk` 定位汇总行（见 §5）。
8. **切换账套**（右上角）：2 个账套 qiwai(`663af71a38117c`) ↔ `65684ab38fec9e`；切换本身不发接口，重新搜索后请求体 `accountSetId` 变化；同窗口两账套均 6 条；已切回 qiwai。
9. **sendStatus 枚举**：`0=未推送`、`1=推送成功`、`2=推送失败`（数字数组，实测选未推送→`[0]`、选推送失败→`[2]`）。
10. **业务时间类型**：下拉仅两项 `业务时间=1`、`更新时间=3`（注意不是 4）。实测 `dateType=1` 按 `postedDateDay` 过滤；`dateType=3` 按 `ecUpdateTime` 过滤；传非法值 `4` 时后端**不做日期过滤**（任意窗口都返回 6 条）。
11. **隐藏不推送**：checkbox 默认勾选 `hideLimit=1`；取消勾选会**立即触发一次搜索**（`hideLimit:0`）；「重置」只清筛选/恢复日期/dateType/otherAttr，**不会重新勾上**隐藏不推送（重置后 hideLimit 仍为 0）。
12. **单据编号 = 左「属性」单选 + 右「值」多行弹层**：属性值 `5=单据编号(默认) / 4=订单号 / 6=源单单号 / 7=参考编号` → `otherAttr`；右侧 `.popoverSearchArea` textarea 填值（一行一项）→ `otherValue` 字符串数组。⚠️ 弹层的「搜索」与主页面「搜索」同名，需按是否位于 `.popoverSearchArea` 内区分。

---

## 一、查询条件（逐框 / 逐下拉全覆盖）

### 1.1 列表主查询：`POST /fcs/api/adsReceivableOrders/getFcsAdsReceivableOrdersDailySummaryList`（saasfcs）

**有数据版**（更新时间 dateType=3，2026-06-01~06-30，取消隐藏）：
```json
{"pageNo":1,"pageSize":20,"hideLimit":0,"startDate":"2026-06-01 00:00:00","endDate":"2026-06-30 23:59:59",
 "accountSetId":"663af71a38117c","dateType":"3","sendStatus":[],"otherAttr":"5","otherValue":[],
 "platformUsernames":[],"sellers":[],"warehouseCodes":[],"transactionTypeList":[],"dataSourceList":[],"platformList":[]}
```
→ **total=6**（1 页 20 条，表格渲染 6 行）。默认（2026-11，业务时间 dateType=1，hideLimit=1）→ total=0。

响应：`{"code":"200","message":"true","data":{"records":[…],"pageNo":1,"pageSize":20,"total":6},"timestamp":"…","copyright":"ECCANG","requestId":"…"}`
- 行对象共 **34 个字段**（见 §1.6）。
- 关键字段：`fcsBillNo`/`billNo`（YSD…）、`sendStatus`、`failMessage`、`kdBillTypeName`、`billType`（均 null）、`dataSource`（行值：`rma_refund` / `non_amazon_report`）、`dataSourceStr`（RMA退款 / 销售出库单）、`sourceOrigin`（rma / sales_order）、`platform`、`site`、`platformUserName`、`sellerId`、`warehouseCode`、`warehouseDesc`、`currencyCode`、`salesRevenue`（原始销售额）、`fmsSalesRevenue`（页面「销售收入」列取值）、`fmsSalesWithoutTax`（「不含税收入」列取值）、`postedDateDay`（业务日期）、`ecUpdateTime`（更新时间）、`transactionType`（销售额/仅退款…）、`opQuantity`、`fmsWarehouseQuantity`、`receivableDailyId`/`receivableDailySk`（明细弹窗定位键）。

### 1.2 查询条件逐框全表

| # | 筛选项 | 控件类型 | 数据源 | 实测选项 / 说明 / 请求体字段 |
|---|---|---|---|---|
| 1 | 推送状态 | 多选下拉（带搜索框+全选，虚拟列表） | 前端枚举 | 全选 / 未推送(0) / 推送成功(1) / 推送失败(2) → **`sendStatus:[0]` / `[2]`（数字数组）** |
| 2 | 数据源 | 多选下拉（全选+搜索） | **`GET /fcs/api/web/adsReceivableOrders/getReceivableDataSourceList?billType=undefined`** | 全选 / `Transaction报告`(transaction) / `销售出库单`(sales_order) / `RMA退款`(rma) / `结算利润`(settlement) → **`dataSourceList:["rma"]`（发 value）**。⚠️ 行对象里的 dataSource 是 `rma_refund`/`non_amazon_report`，与筛选 value 不同 |
| 3 | 平台 | 多选下拉（带搜索+全选，虚拟列表） | **`POST /fcs/api/web/common/queryPlatform`** body `{}` → 72 项（见 §1.3） | 全选 / 任一平台 → **`platformList:["amazon"]`** |
| 4 | 店铺名称 | 多选下拉（带搜索框「搜索」+全选，虚拟列表） | **`POST /fcs/api/web/store/getFcsStoreList`** body `{"pageNo":1,"pageSize":10000}`（响应体>body_limit，极大） | 全选 / 如 `amazon_test_01` → **`platformUsernames:["amazon_test_01"]` + `sellers:["amazon_test_01"]`（两个字段同时带出同一文本）** |
| 5 | 交易类型 | 多选下拉（全选+搜索） | **`GET /fcs/api/web/adsReceivableOrders/getTransactionTypeList?billType=undefined`** | 全选 / `销售额`(receivable) / `仅退款`(refund) / `仅退货`(only_return) / `退货退款`(refund_return) → **`transactionTypeList:["refund"]`（发 value）** |
| 6 | 发货仓库 | 多选下拉（全选+搜索） | **`POST /fcs/api/web/common/queryWarehouse`** body `{"accountSetId":"","keywords":""}` → `4PX_ASSWE - TSTEST` | 全选 / `4PX_ASSWE - TSTEST` → **`warehouseCodes:["4PX_ASSWE"]`（只发 code）** |
| 7 | 单据编号（属性） | 单选下拉（复合输入框左侧，宽 100px，默认「单据编号」） | 前端枚举 | 单据编号(5，默认) / 订单号(4) / 源单单号(6) / 参考编号(7) → **`otherAttr:"5"/"4"/"6"/"7"`** |
| 8 | 单据编号（值） | 多行弹层（`popoverSearchSelect` → `.popoverSearchArea`：textarea + 清 空 / 关 闭 / 搜 索） | 手输（本地过滤） | 输入 `SO2024070001` 点弹层「搜 索」→ **`otherValue:["SO2024070001"]`**（关闭弹层后点页面「搜 索」生效） |
| 9 | 业务时间（类型） | 单选下拉（日期框左侧，默认「业务时间」） | 前端枚举 | `业务时间`(1) / `更新时间`(3) → **`dateType:"1"/"3"`** |
| 10 | 业务时间（范围） | 日期范围（`.day-picker` → 双月面板 `.ratel-profit-calendar-range-left/right`，支持上/下月按钮） | 前端组件 | `startDate`/`endDate` 带时分秒（`YYYY-MM-DD HH:mm:ss`）；实测选 2026-06-01~2026-06-30（左面板 5 次 prev 从 2026-11 翻到 2026-06），title 格式 `2026年06月01日` |
| 11 | 隐藏不推送的单据 | checkbox（**默认勾选**，旁有 question-circle 提示） | 前端状态 | 勾选 `hideLimit:1`（默认）/ 取消 `hideLimit:0`（**取消即触发搜索**）；重置后保持未勾选（hideLimit=0） |
| 12 | 搜 索 / 重 置 | 按钮 | 前端 | 搜索发列表；重置清空下拉/输入、日期回默认 2026-11、dateType 回 1、otherAttr 回 5，**hideLimit 保持原值**（实测重置后仍为 0）并立即搜索 |
| 13 | 自定义列 | 工具栏 `.icon-btn` 内「自定义列」文本（下拉） | **`POST /fcs/api/web/pageColumns/getConfig`** body `{"pageKey":"fcsAdsReceivableOrders"}` | 本次返回空配置 `{"pageKey":null,"pageValue":null,"sortValue":null}` |
| 14 | 下载（图标下拉） | 工具栏 `.icon-wrap`（`ratel-profit-dropdown-trigger`）点击出菜单「下载列表 / 下载明细」 | fcsExport | 见 §四 |

> 实测组合（逐项累加验证请求体全部带出）：`sendStatus:[0]` + `dataSourceList:["rma"]` + `platformList:["amazon"]` + `platformUsernames:/sellers:["amazon_test_01"]` + `transactionTypeList:["refund"]` + `warehouseCodes:["4PX_ASSWE"]` + `otherAttr:"4"/"6"/"7"` + `otherValue:["SO2024070001"]`；最后一组为 0 条（组合过窄），清空单号弹层后恢复 6 条。

### 1.3 平台全量选项（`POST /fcs/api/web/common/queryPlatform` → 72 项）

`amazon, tiktok, shoplazza, daraz, ebay, b2c, shopee, google, shopyy, cdiscount, onbuy, m2c, fruugo, backmarket, aliexpresscn, woo, amazonvc, ozon, wayfairnew, walmart, mercadocbt, aliexpress, shopify, magento2, ascp, newegg, teapplix, shein, shipstation, alibaba, tiktokad, etsy, ueeshop, manomano, b2w, wish, tophatter, real, joom, rakuten, jumia, shopline, linio, fnac, homedepot, groupon, darty, oberlo, qoo10, mercado, otto, magento, ca, temu, zoodmall, yandex, bigcommerce, catchau, allegro, semitemu, dhgate, pm, xshoppy, gigacloud, kogan, mall, coupang, lazada, paypal, wildberries, lowes, jd`（value=text 同值；UI 为虚拟滚动，首屏只渲染 4 项）。

### 1.4 其它选项接口全量值

- 数据源 `getReceivableDataSourceList` → `transaction=Transaction报告`、`sales_order=销售出库单`、`rma=RMA退款`、`settlement=结算利润`
- 交易类型 `getTransactionTypeList` → `receivable=销售额`、`refund=仅退款`、`only_return=仅退货`、`refund_return=退货退款`
- 发货仓库 `queryWarehouse` → 仅 1 项 `{value:"4PX_ASSWE", text:"4PX_ASSWE - TSTEST"}`
- 单据编号属性 → `5=单据编号`、`4=订单号`、`6=源单单号`、`7=参考编号`
- 时间类型 → `1=业务时间`、`3=更新时间`

### 1.5 页面默认列（表格 14 列，含操作）与字段映射

| 列名 | 字段 |
|---|---|
| 推送状态（固定） | `sendStatus`（0 未推送 / 1 推送成功 / 2 推送失败） |
| 单据编码（固定） | `fcsBillNo` |
| 数据源 | `dataSourceStr`（RMA退款 / 销售出库单 …） |
| 店铺名称 | `platformUserName` |
| 交易类型 | `transactionType`（销售额/仅退款/仅退货/退货退款） |
| 发货仓库 | `warehouseDesc`（无值 `--`） |
| 仓库编码 | `warehouseCode`（无值 `--`） |
| 币种 | `currencyCode` |
| 销售收入 | `fmsSalesRevenue`（⚠️ 非 `salesRevenue`） |
| 不含税收入 | `fmsSalesWithoutTax` |
| 业务时间 | `postedDateDay` |
| 更新时间 | `ecUpdateTime` |
| 备注 | `remark`（无值 `--`） |
| 操作 | 文本链接「明细」→ 打开「标准应收明细」弹窗（§5） |

> 导出文件列与页面列略有差异：导出含「金蝶单据」「推送失败原因」，并把「业务时间」写成「业务日期」。

### 1.6 列表行字段（34 个，实测接口返回）

`receivableDailySk, receivableDailyId, dataSource, sourceOrigin, platform, site, sellerId, userAccount, platformUserName, fmsWarehouseQuantity, postedDateDay, warehouseId, warehouseCode, warehouseDesc, opQuantity, buyerPayShipping, discountVal, otherFee, currencyCode, salesRevenue, remark, fmsSalesRevenue, fmsSalesWithoutTax, companyCode, ecCreateTime, ecUpdateTime, billNo, fcsBillNo, sendStatus, dataSourceStr, transactionType, failMessage, kdBillTypeName, billType`

### 1.7 初始化加载接口（切到本 tab 时实测）

1. `POST fcs /fcs/api/web/common/queryWarehouse`（`{"accountSetId":"","keywords":""}`）
2. `GET fcs /fcs/api/web/adsReceivableOrders/getTransactionTypeList?billType=undefined`
3. `GET fcs /fcs/api/web/adsReceivableOrders/getReceivableDataSourceList?billType=undefined`
4. `POST fcs /fcs/api/web/common/queryPlatform`（`{}`）
5. `POST fcs /fcs/api/web/store/getFcsStoreList`（`{"pageNo":1,"pageSize":10000}`）
6. `POST fcs /fcs/api/web/pageColumns/getConfig`（`{"pageKey":"fcsAdsReceivableOrders"}`）
7. `POST saasfcs /fcs/api/adsReceivableOrders/getFcsAdsReceivableOrdersDailySummaryList`（默认 2026-11 / dateType=1 / hideLimit=1 → total=0）

### 1.8 数据分布（直连探测 2024-01 ~ 2026-12，hideLimit=0）

6 条数据的业务日期（`postedDateDay`）：`2024-04-18`、`2024-04-16`、`2024-03-22`、`2024-03-04`、`2024-01-10`、`2023-10-05`。
- `dateType=1`（业务时间）：2024-01=1、2024-03=2、2024-04=2（另有 2023-10 的 1 条落在探测范围外），其余月份 0。
- `dateType=3`（更新时间）：全部 6 条 `ecUpdateTime=2026-06-26 09:18:13` → 仅 2026-06=6，其余月份 0。
- 传 `dateType=4`（非法值）：任意窗口/不传日期均返回 6（等于不按日期过滤）。
- 两个账套（qiwai / 65684ab38fec9e）返回相同 6 条。

---

## 二、勾选「推送金蝶」（下拉按钮，2 个菜单项）

### 2.1 按钮形态与前端逻辑
- 按钮 HTML：`<button class="ratel-profit-btn ratel-profit-btn-primary ratel-profit-dropdown-trigger"><span>推送金蝶</span><span class="anticon anticon-down"></span></button>`，旁边是「删除金蝶单据」。
- 点击/悬浮弹出 `.ratel-profit-dropdown-menu`，两个 `li.ratel-profit-dropdown-menu-item`：
  - `data-menu-id="arReceivable"` → **标准应收单** → `billType=YsdArReceivable`
  - `data-menu-id="salReturnStock"` → **销售退货单** → `billType=YsdSalReturnStock`
- 表格行首 checkbox 用 `.vxe-cell--checkbox`；勾选 1 行后选菜单项。
- 成功弹窗：「推送金蝶 / 已创建推单任务：{编号} / 取 消  复制任务编号」。

### 2.2 请求 / 响应契约（勾选 `YSD202407000173996` 实测）

**① 标准应收单**（`POST https://fcs.eccang.com/fcs/api/web/fcsBillTaskList/add/task`）：
```json
{
  "kdBillNos": ["YSD202407000173996"],
  "accountSetId": "663af71a38117c",
  "taskSource": 1,
  "wareHouseCode": [null],
  "billType": "YsdArReceivable",
  "pushCondition": "{\"hideLimit\":0,\"startDate\":\"2026-06-01 00:00:00\",\"endDate\":\"2026-06-30 23:59:59\",\"accountSetId\":\"663af71a38117c\",\"dateType\":\"3\",\"sendStatus\":[],\"otherAttr\":\"5\",\"otherValue\":[],\"platformUsernames\":[],\"sellers\":[],\"warehouseCodes\":[],\"transactionTypeList\":[],\"dataSourceList\":[],\"platformList\":[],\"page\":1,\"pageSize\":20}"
}
```
响应：
```json
{"code":"200","success":true,"message":"true","responseId":"179747001365772158be0e1e1499bb9b0a4b54d2fea1f","result":["2133369978657398784"]}
```
- 该行 `warehouseCode=null` → `wareHouseCode:[null]`；`pushCondition` 无 `pageNo`、末尾是 `"page":1,"pageSize":20`。

**② 销售退货单**（同一接口，`billType=YsdSalReturnStock`）：
```json
{
  "kdBillNos": [],
  "accountSetId": "663af71a38117c",
  "taskSource": 1,
  "wareHouseCode": [],
  "billType": "YsdSalReturnStock",
  "pushCondition": "{…同上…}"
}
```
响应：
```json
{"code":"200","success":true,"message":"true","responseId":"1797470045002c16ab93bfca249859ad6d97af4b7f514","result":["2133370110123663360"]}
```
- ⚠️ 该行交易类型为「仅退款」，不在销售退货单允许范围（仅退货/退货退款），**前端把勾选行过滤后 `kdBillNos` 传了空数组**，但服务端仍创建了任务；随后该任务按条件命中全部 6 条并全部判失败（见 §2.4）。

### 2.3 ★ 本次推单任务编号（已回传用户）
| # | 单据类型（菜单） | billType | 勾选/入参 | 推单任务编号 |
|---|---|---|---|---|
| 1 | 标准应收单（arReceivable） | `YsdArReceivable` | 勾选 `YSD202407000173996` → kdBillNos 1 条，wareHouseCode [null] | **2133369978657398784** |
| 2 | 销售退货单（salReturnStock） | `YsdSalReturnStock` | 同上勾选，但被前段过滤 → kdBillNos []、wareHouseCode [] | **2133370110123663360** |

### 2.4 异步回写结果（重新查询/导出实测）
- 列表接口重新查询：6 条全部 `sendStatus="2"`，`failMessage="交易类型不在允许推送范围内，仅退货和退货退款才可推送销售退货单"`（由第 2 个任务写回）。
- 明细导出中第 1 条（`YSD202407000173996`）明细行显示 `推送失败`，原因 `没有匹配到金蝶物料:【HO19158,HO19158】`（由第 1 个任务写回）；其它 5 条明细仍为「未推送」。

---

## 三、删除金蝶单据（前端校验 + 按条件删除实测）

### 3.1 勾选 1 条（sendStatus=0）→ 前端拦截（实测）
- 勾选 `YSD202407000173996` → 点「删除金蝶单据」→ 弹窗：
  **「无请求数据 / 已选择单据,无推送成功单据，无法【删除金蝶单据】/ 我知道了」**，**未发请求**。

### 3.2 不勾选（空选）→ 按条件删除（实测）
1. 弹确认框：「确定删除金蝶单据？」/「点击【确定】后，将删除这部分推送成功的单据，单据推送状态变回未推送」/ 取 消、确 定。
2. 点「确定」→ 请求：
`POST https://fcs.eccang.com/fcs/api/web/adsReceivableOrders/deleteK3DocNum`
```json
{
  "accountSetId": "663af71a38117c",
  "taskSource": 1,
  "ysdDeleteCondition": {
    "hideLimit": 0, "startDate": "2026-06-01 00:00:00", "endDate": "2026-06-30 23:59:59",
    "accountSetId": "663af71a38117c", "dateType": "3", "sendStatus": [], "otherAttr": "5",
    "otherValue": [], "platformUsernames": [], "sellers": [], "warehouseCodes": [],
    "transactionTypeList": [], "dataSourceList": [], "platformList": []
  }
}
```
响应：
```json
{"code":"200","success":true,"message":"true","responseId":"1797470098340de5ce695d845478eb9a90c7a0f6b6322","result":{"total":0,"success":0,"fail":0,"notExistCount":0,"failBillNo":[],"notExistList":[]}}
```
→ 页面弹「删除金蝶单据结果 / 已删除0条 / 知道了」。

### 3.3 有推送成功单据勾选时（源码层）
- 走 `deleteList:[{"billType":"YsdArReceivable","kdBillNos":["<选中里 sendStatus==='1' 的 fcsBillNo>"]}]`（billType 随菜单/单据类型，销售退货单为 `YsdSalReturnStock`）。
- 即：**有勾选→按单据（deleteList）；空选→按条件（ysdDeleteCondition = 当前筛选条件，无 pageNo）**。
- 说明：演示账套推送后全部是「推送失败(2)」，无 sendStatus=1 的行，所以「按单据删除」未实测。

---

## 四、下载（导出文件已交付）

### 4.1 入口：工具栏图标下拉（不是单个导出按钮）
- `.bulk-button .all-btn .icon-btn .icon-wrap`（`ratel-profit-dropdown-trigger`）点击 → `.ratel-profit-dropdown-menu` 两项：**下载列表** / **下载明细**。

### 4.2 下载列表
① `POST https://fcs.eccang.com/fcs/api/web/export/fcsExport`
```json
{
  "accountSetId": "663af71a38117c",
  "exportTypes": ["FCS_ADS_RECEIVABLE_ORDERS_DAILY_SUMMARY"],
  "params": "{\"hideLimit\":0,\"startDate\":\"2026-06-01 00:00:00\",\"endDate\":\"2026-06-30 23:59:59\",\"accountSetId\":\"663af71a38117c\",\"dateType\":\"3\",\"sendStatus\":[],\"otherAttr\":\"5\",\"otherValue\":[],\"platformUsernames\":[],\"sellers\":[],\"warehouseCodes\":[],\"transactionTypeList\":[],\"dataSourceList\":[],\"platformList\":[]}"
}
```
- 响应：`result` = uniqueId `9f369681b62f41ed8137c95fdf6c8dd7`。

② `POST https://base-api.eccang.com/api/v1/download-center/task/9f369681b62f41ed8137c95fdf6c8dd7`（鉴权 `authorization: <token>` 头；用 x-access-token 会 401）
- `data`：`id=2169657`、`systemCode=fms`、`name=标准应收`、`moduleName=金蝶`、`methodName=库存明细账`、`fileType=xlsx`、`fileName=标准应收20261217091645.xlsx`、`status=已完成`、`fileOssUrl`（OSS 签名链接，不落明文）。

### 4.3 下载明细
① 同上 `fcsExport`，`exportTypes:["FCS_ADS_RECEIVABLE_ORDERS"]`，`params` 相同 → uniqueId `c3ffd3cc3a784c6cad1387b4c79491f9`。
② download-center id `2169659`，`name=标准应收明细`，`fileName=标准应收明细20261217091711.xlsx`，`status=已完成`。

### 4.4 交付文件
1. `库存明细账-标准应收-列表-20261217091645.xlsx`（4319 B）
   - **7 行**（表头 + 6 条）、**15 列**。
   - 表头：推送状态 / 单据编码 / 数据源 / 金蝶单据 / 店铺名称 / 交易类型 / 发货仓库 / 仓库编码 / 币种 / 销售收入 / 不含税收入 / 业务日期 / 更新时间 / 备注 / 推送失败原因。
   - 说明：文件生成于两次推送之后，6 条全部为「推送失败」，失败原因均为 `交易类型不在允许推送范围内，仅退货和退货退款才可推送销售退货单`（推单前为「未推送」）。
   - 样例：`推送失败 | YSD202407000173996 | RMA退款 | -- | 你好_DE | 仅退款 | -- | -- | EUR | -4.0000 | -4.0000 | 2024-04-18 | 2026-06-26 09:18:13 | -- | 交易类型不在允许推送范围内…`
2. `库存明细账-标准应收-明细-20261217091711.xlsx`（5724 B）
   - **13 行**（表头 + 12 行数据）、**26 列**；6 条汇总行每条展开为 2 行（同内容重复，共 12 行）。
   - 表头：推送状态 / 单据编码 / 数据源 / 金蝶单据 / 店铺名称 / 交易类型 / 发货仓库 / 仓库编码 / 业务日期 / 更新时间 / 备注 / 仓库SKU / 产品名称 / SellerSku / 变动数量 / 币种 / 含税单价 / 单价 / 税费 / 源单类型 / 源单单号 / 源单推送状态 / 订单号 / 参考编号 / 源单业务日期 / 推送失败原因。
   - 第 1 条（YSD202407000173996）为「推送失败 / 没有匹配到金蝶物料:【HO19158,HO19158】」，其余 5 条仍「未推送」。
   - 样例（未推送行）：`未推送 | YSD202404000155493 | 销售出库单 | -- | b2c_test_02_111 | 销售额 | 东莞仓 | DG | 2024-04-16 | 2026-06-26 09:15:29 | -- | YY10001 | A 福特福克斯…叶子板… | [{"product_sku":"YY10009"}] | 1 | RMB | 9888.0000 | 9888.0000 | 0 | 销售出库单 | XSC202405002545893 | 未推送 | WEC0532404150139 | 597-97268-5114812 | 2024-04-16 | --`

---

## 五、明细弹窗（操作 → 明细）

### 5.1 接口
`POST https://fcs.eccang.com/fcs/api/web/adsReceivableOrders/getFcsAdsReceivableOrdersList`
```json
{"pageNo":1,"pageSize":20,"receivableDailySk":"1782282769153445888","accountSetId":"663af71a38117c","dateType":"1","sendStatus":[],"otherAttr":"6","otherValue":[]}
```
- 响应：`result.records`（列表行展开到源单/产品明细），含字段如 `receivableSk, dataSource, amazonOrderId, warehouseSku, productId, productTitle, platform, site, sellerId, userAccount, platformUserName, postedDate, postedDateBj, postedDateDay, warehouseCode, …`。
- 弹窗自身筛选：源单编号（多行输入，对应 `otherAttr:"6"`/`otherValue`）、推送状态（`sendStatus`）、源单业务日期（range）、搜 索 / 重 置；底部「取 消 / 确 定」。

### 5.2 弹窗表格列
源单类型 / 源单单号 / 推送状态 / 订单号 / 参考编号 / 源单业务日期 / 店铺名称 / 发货仓库/仓库编码 / 产品名称/仓库SKU / SellerSKU / 结算日期 / 币种 / 变动数量 / 含税单价 / 单价 / 税费 / 备注；分页「共 N 条 / 20 条/页」。
- 实测点击第 1 行「明细」→ 1 条：`销售出库单 | XSC202405002545892 | 未推送 | 304-6783132-9814742 | 304-6783132-9814742 | 2024-04-18 | 你好_DE | --/-- | M100电动卷帘/HO19158 | -- | 2024-04-18 | EUR | -1 | 2 | 2 | 0 | --`。

---

## 六、切换账套（右上角下拉）

- 控件：页面右上角 `div.ratel-profit-select`（显示「金蝶云星空 - qiwai」），下拉项 `.ratel-profit-select-item-option`（title 为「金蝶云星空 - <id>」）：
  - `金蝶云星空 - qiwai` → `accountSetId=663af71a38117c`
  - `金蝶云星空 - 65684ab38fec9e` → `accountSetId=65684ab38fec9e`
- 切换本身**不发接口**；切换后点「搜 索」，请求体 `accountSetId:"65684ab38fec9e"`，同窗口（2026-06，dateType=3，hideLimit=0）**仍 6 条**；切回 qiwai 后请求 `accountSetId:"663af71a38117c"`，仍 6 条。

---

## 七、接口总表与其它

### 7.1 本次涉及的去重接口（12 个）
| # | 方法 | 接口（域名） | 用途 |
|---|---|---|---|
| 1 | POST | `fcs /fcs/api/web/common/queryWarehouse` | 发货仓库下拉（仅 1 项） |
| 2 | GET | `fcs /fcs/api/web/adsReceivableOrders/getTransactionTypeList` | 交易类型下拉（4 项） |
| 3 | GET | `fcs /fcs/api/web/adsReceivableOrders/getReceivableDataSourceList` | 数据源下拉（4 项） |
| 4 | POST | `fcs /fcs/api/web/common/queryPlatform` | 平台下拉（72 项） |
| 5 | POST | `fcs /fcs/api/web/store/getFcsStoreList` | 店铺名称下拉（pageSize 10000，响应极大） |
| 6 | POST | `fcs /fcs/api/web/pageColumns/getConfig` | 自定义列（pageKey=`fcsAdsReceivableOrders`，本次空配置） |
| 7 | POST | `saasfcs /fcs/api/authorization/list` | 账套下拉（accountSetId） |
| 8 | POST | `saasfcs /fcs/api/adsReceivableOrders/getFcsAdsReceivableOrdersDailySummaryList` | 列表主查询（汇总） |
| 9 | POST | `fcs /fcs/api/web/adsReceivableOrders/getFcsAdsReceivableOrdersList` | 明细弹窗 |
| 10 | POST | `fcs /fcs/api/web/fcsBillTaskList/add/task` | 推送金蝶（`YsdArReceivable` / `YsdSalReturnStock`），`result[0]`=推单任务编号 |
| 11 | POST | `fcs /fcs/api/web/adsReceivableOrders/deleteK3DocNum` | 删除金蝶单据（`ysdDeleteCondition` 按条件 / `deleteList` 按单据） |
| 12 | POST | `fcs /fcs/api/web/export/fcsExport` | 导出列表/明细（两种 exportTypes） |
| 13 | POST | `base-api /api/v1/download-center/task/{uniqueId}` | 下载中心取文件（authorization 头） |

### 7.2 十个 tab 横向对照（新增本 tab）
| 项 | 采购入库 | 销售出库 | 销售退货 | 头程出库 | 头程入库 | 其他出库 | 其他入库 | 组装拆卸 | **标准应收** |
|---|---|---|---|---|---|---|---|---|---|
| 列表接口 | adsPurchase/getFcsAdsPurchaseList | adsSalesOrders/getFcsAdsSalesOrdersList | adsReturnOrders/getFcsAdsReturnOrdersList | adsFirstShippingOut/getFcsAdsFirstShippingOutList | adsFirstShippingIn/getFcsAdsFirstShippingInList | adsMisDeliveryOrders/getOtherFcsAdsFirstShippingOutList | adsMiscellaneous/getOtherFcsAdsFirstShippingInList | adsAssembleApp/getAssembleAppList | **adsReceivableOrders/getFcsAdsReceivableOrdersDailySummaryList** |
| 单据号前缀 | CCR | XSC | XST | TCC | TCR | QTC | QTR | CKD | **YSD** |
| 推送方式 | 勾选单据 | 勾选+下拉(2) | 普通按钮 | 按条件 | 勾选+下拉(3) | 单按钮 | 单按钮 | 单按钮(按条件) | **勾选+下拉(2：标准应收单/销售退货单)** |
| billType | CcrStkInStock | XscSalOutStock | XstSalReturnStock | TccStkTransferOut | TcrStkTransferIn/Direct/InStock | QtcStkMisdelivery | QtrStkMiscellaneous | ZzcStkAssembleApp | **YsdArReceivable / YsdSalReturnStock** |
| 删除条件 | ccrDeleteCondition | xscDeleteCondition | xstDeleteCondition | tccDeleteCondition | deleteList | qtcDeleteCondition | qtrDeleteCondition | deleteList | **ysdDeleteCondition（空选按条件）；勾选 deleteList** |
| exportTypes | FCS_ADS_PURCHASE | FCS_ADS_SALES_ORDERS | FCS_ADS_RETURN_ORDERS | FCS_ADS_FIRST_SHIPPING_OUT | FCS_ADS_FIRST_SHIPPING_IN | FCS_ADS_MIS_DELIVERY | FCS_ADS_MISCELLANEOUS | FCS_ADS_ASSEMBLY | **FCS_ADS_RECEIVABLE_ORDERS_DAILY_SUMMARY（列表）/ FCS_ADS_RECEIVABLE_ORDERS（明细）** |
| 数据量 | 2026-01 | 2026-01 | 2026-01~03 | 2024-04~06 | 2024-01~2026-07 | 2024-04~2026-07 | 2024-11~2026-07 | 无 | **全表 6 条；更新时间 2026-06、业务日期 2023-10~2024-04** |
| 导出列/行 | 38/71 | 43/14 | 24/1 | 44/8 | 45/40 | 19/15 | 20/16 | 16/0 | **列表 15 列/6 条；明细 26 列/12 行** |
| 特殊筛选 | — | — | — | 数据源/头程单号 | 数据源/金蝶单据/追踪单号 | hideLimit、出库类型(发label) | hideLimit、收货类型(发label) | 出库类型 | **hideLimit、平台(72)、店铺(双字段)、单据编号4属性、时间类型 1/3、明细弹窗** |

### 7.3 注意 / 遗留
- 推送状态全部由异步任务回写：演示账套未授权金蝶，推送任务落库后快速判失败（sendStatus=2 + failMessage），不是前端展示问题。
- `salesRevenue` 与 `fmsSalesRevenue` 可能不同（如第 2 条 9888 vs 19776），页面/导出列取 `fmsSalesRevenue`、`fmsSalesWithoutTax`。
- 数据源筛选 value（`rma`/`sales_order`/`transaction`/`settlement`）与行对象 `dataSource`（`rma_refund`/`non_amazon_report`…）不是同一套编码。
- 店铺名称筛选同时发 `platformUsernames` 与 `sellers`；发货仓库只发 `warehouseCodes`。
- 日期组件选择技巧：点击 `.day-picker` 打开面板，点 `.ratel-profit-calendar-range-left .ratel-profit-calendar-prev-month-btn` 回翻（2026-11 → 2026-06 点 5 次），日期格 title 补零如 `2026年06月01日`，点其中 `.date-item`。
- 单据编号值弹层 `.popoverSearchArea` 常驻 DOM，操作前需确认 `getComputedStyle(display)!=="none" && offsetParent!==null`；弹层内「搜 索」与主页面「搜 索」同名，主页面按钮要排除 `closest(".popoverSearchArea")`。
- 推送按钮/菜单：直接对 `li[data-menu-id]` 及内层 `span` 派发 mousedown/mouseup/click 才生效。
- 下载任务链接为 OSS 签名地址，不写入文档；下载中心接口必须 `authorization: <token>`。
