# 销售日历（即时）· 查询契约（功能四）

> 来源：2026-12-18 browser-skill 实地抓包（欣博跃 EYH9RB，`#/report/sales-calendar-realTime`）+ 源码 `ec-saas-scs`。工程 **ec-saas-scs**（与多平台利润共用底座但端点不同），前缀 `/scs/api/sale-calendar-*-real-time/**`。请求样例为快照，日期动态不写死。

## 0. 路由红线（见 SKILL.md §0，先读）
本功能是**平台SKU(product_sku)**口径，与多平台利润**仓库SKU(warehouse_sku)**口径的销售日历是不同功能。只说"销售日历"无明确限定 → 反问澄清，不猜。

## 1. 公共请求骨架（两 tab 通用）
```json
{
  "selectOptionsConditionList":[
    {"selectType":"platform","selectValue":[]},
    {"selectType":"userAccount","selectValue":[]},
    {"selectType":"site","selectValue":[]},
    {"selectType":"warehouse","selectValue":[]},
    {"selectType":"dataId","selectValue":[]}
  ],
  "timeCondition":{
    "timeType":"payTime","timeZone":"+8",
    "startTime":"<动态起>","endTime":"<动态止>"
  },
  "inputOptionsConditionList":[{"inputType":"platformSku","inputValue":[]}],
  "currencyCode":"RMB",
  "sortField":"<tab决定>","sortOrder":"desc",
  "pageNo":1,"pageSize":20,"convertOrder":"1"
}
```
- `timeType=payTime`（按付款时间），明确 startTime/endTime（非 dateType 快捷按钮）；日期动态渲染不写死。

## 2. 查询条件逐项
| 条件 | 类型 | 值域/来源 | 触发 |
|---|---|---|---|
| 平台 | 下拉多选 | 初始化缓存 `hub/api/common/select/list`（平台），点击不触发新请求 | 点搜索重查 |
| 店铺 | 下拉多选（平台联动） | **接口** `POST hub/api/common/userAccount/list`，body 带 `selectOptionsConditionList:[{selectType:"platform",...}]`，响应 `optionLabel/optionValue` | 接口动态 |
| 站点 | 下拉多选 | 国家码【中文名】，初始化缓存 select/list | 点击不触发 |
| 仓库 | 下拉多选 | 仓库编码【名称】，初始化缓存 select/list；**仅筛选，不改变平台SKU统计口径** | 点击不触发 |
| 时间 | 起止日期 | timeType=payTime，明确起止，时区+8 | 点搜索重查 |
| 统计时区 | 下拉单选 | 前端固定 24 项 UTC-11~+12（无+13/+14），默认 UTC+8 | 无 |
| 币种 | 下拉单选 | 前端固定 6 项 RMB/USD/EUR/GBP/JPY/AUD，默认 RMB | 无 |
| 平台sku | 输入框 | `inputOptionsConditionList:[{inputType:"platformSku",inputValue:[...]}]`，SQL 里 product_sku like/IN | 点搜索重查 |
- `hub/api/common/select/list` 初始化调用 3 次（平台/站点/仓库各 selectType）。
- `get-task-max-update-time`（`{"taskCode":""}`）返数据最新更新时间——"即时"体现在更新频次+刷新，非 WebSocket。

## 3. 两个 tab 接口区分（核心）
### 3.1 平台SKU tab — `/scs/api/sale-calendar-sku-real-time/*`
| 接口 | 作用 | 返回要点 |
|---|---|---|
| `POST /sku` | 平台SKU明细列表 | records[]：`skuCount`/`totalAmount`/`avgPrice`/`platform`/`userAccount`/`platformUserName`/`site`/`productSku`/`productTitle`/`productPic`/`dataId` |
| `POST /sku-total` | 汇总 | `totalData`：`skuCountTotal`/`totalAmountTotal`/`avgPrice`；records 按日期 |
| `POST /sku-char` | 日期汇总字符(走势) | `[{mappingDate,totalAmount,skuCount}]` |
| `POST /sku-detail-date` | 每日详情 | 单SKU展开明细（点行触发） |
| `POST /sku-date-char` | 每日趋势图 | `Map<dataId,Map<date,SaleCalendarSkuBaseVo>>`，请求带 dataId 列表 |
- sortField=`skuCount`。口径=**平台SKU(product_sku)**，表 `xpj_ads_global_sales_order_product_sku_detail`。

### 3.2 订单 tab — `/scs/api/sale-calendar-order-real-time/*`
| 接口 | 作用 | 返回要点 |
|---|---|---|
| `POST /order` | 订单明细列表 | records[]：`orderCount`/`totalAmount`/`platform`/`userAccount`/`platformUserName`/`site`/`dataId`（`warehouseSku:null`、`productTitle:null`，佐证订单口径非仓库SKU口径） |
| `POST /order-total` | 汇总 | `totalData`：`orderCountTotal`/`totalAmountTotal`；records 按日期，带 `pageTotalType:"1"` |
| `POST /order-char` | 日期汇总字符 | `[{mappingDate,totalAmount,totalOrderCount,warehouseSkuUnitSales}]` |
| `POST /order-detail-date` | 每日详情 | 单订单组展开明细 |
| `POST /order-date-char` | 每日趋势图 | `Map<dataId,Map<date,SaleCalendarOrderBaseVo>>`（点行/展开懒加载） |
- sortField=`orderCount`。同属即时数据，表 `xpj_ads_global_sales_order_product_sku_detail`，按订单维度聚合。
- ⚠️ `warehouseSkuUnitSales` 是历史字段名，值为平台SKU明细 `op_quantity` 汇总，**不是仓库SKU口径**。

## 4. 下载 / 导出
- 按钮：表格右上下载图标（`erp download`）。
- 接口：`POST hub/export/export/executeExport`（OPTIONS 204 后 POST 200）。
- 请求体：
```json
{
  "exportCondition": {...完整查询条件...},
  "exportType":"SALE_CALENDAR_ORDER_REAL_TIME",
  "suffix":"ZIP"
}
```
- 平台SKU tab exportType 应为 `SALE_CALENDAR_SKU_REAL_TIME`（源码 `SaleCalendarSkuRealTimeExportHandler.getExportType()` 确认；页面因浮层遮挡未抓到请求体，如实标注源码确认）。
- 响应 `data`=`uniqueId`（如 `ab66aee5c6544c26bb66d7a0617a7269`），走下载中心 `uniqueId`→`fileOssUrl`。
- Handler `SaleCalendarOrderRealTimeExportHandler extends AbstractExportHandler`：`dynamic=true,multiFile=true,batch=true,suffix=ZIP,async=true`；sheet 名「销售日历订单(即时)」/「销售日历(即时)-平台SKU」，表头动态含时区。
- 交付取**当前任务** `fileOssUrl`（签名直链有时效），不返回静态样本。

## 5. 金额 / 口径
- 金额：`warehouse_sku_pay_amout_local + warehouse_sku_ship_fee_local`（付现+运费，本地币）× `to_{currency}_paid`（付款日汇率）。
- `get-last-search-condition` 的 `currencyField=to_rmb_paid`，timeType=payTime，`convertOrder:"1"`。

## 6. 待核验
1. 平台SKU tab `/sku-date-char`/`/sku-detail-date`、订单 tab `/order-detail-date` 响应体抓包为空（需点行触发），具体返回结构待实测。
2. 平台SKU tab 下载 exportType `SALE_CALENDAR_SKU_REAL_TIME` 由源码确认，页面请求体未抓到。
3. `select/list` 响应体抓包为空，值域以 VOM 实测为准。
4. `get-last-search-condition` pageKey 仍为 `salesRealTimeDashboard`（与前三功能相同的前端遗留），不据此把本功能当大屏。
