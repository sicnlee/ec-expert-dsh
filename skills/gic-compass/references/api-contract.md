# 库存罗盘（GIC）接口契约与参数组装手册

> 2026-12-04 实读整理。数据来源：Yapi project/1164（12 接口定义全文）、生产页面真实抓包、约 **90 次真实 API 请求**（逐个接口 × 逐类查询条件 × 下钻）。
> 用途：为「库存罗盘专家团」提供「自然语言 → 复杂 JSON 参数 → 查询结果 → 下钻分析 → 建议/行动路径」的组装依据。

---

## 0. 最高优先级约束（用户 2026-12-04 15:06 追加，务必记住）

**0.1 取数通道：只能走接口，禁止走数据库 SQL**
专家团运行时**一律通过 `POST https://datacenter.eccang.com/gic/api/<path>` 取数**，不得直连 Hologres、不得执行任何 SQL、专家包内不得携带数据库连接信息。
Hologres 库表资料（见 `gic-hologres-schema.md`）**仅是理解字段含义、指标口径、数据分布的补充**，用于把接口返回字段解释准确、把自然语言翻译成正确参数；**不是**查数手段。

**0.2 Token（本地 `yecai_secure_call.py configure`收集，后续优先读取）**
- 两个请求头 **`x-access-token`** 与 **`x-project-token-v2`**，实际值相同，均为用户 SSO 的 JWT。
- **token 不固定、每个客户/用户都不同、会过期（`exp`），绝不是默认值**。
- ✅ **本地 `yecai_secure_call.py configure`收集落包外文件、后续优先读取**：用户经本地 `yecai_secure_call.py configure`授权后，凭据由平台落到用户级文件（`companyCode` / `userId` 选填、可留空） `~/.dsh/yecai-center/yecai-runtime-token.local`（**在专家包之外，不随 zip 分享包泄露**）；此后所有会话/任务自动读取复用，不再向用户索取。
- ✅ **★ 全团公共能力**：门禁通过后 `yecai_secure_call.py userinfo` 会从 SSO `getUserInfo` 自动取回 `data.subjectCodeEncrypt` / `data.userId` 回填凭据文件（完整档案存包外 `yecai-user-info.local`），**companyCode / userId 不再需要用户提供**；契约见 `../../yecai-routing/SKILL.md` Phase 0.5。
- **失效兜底**：接口返回 401 / 登录态过期 / 中文鉴权异常时，提示用户**运行 `yecai_secure_call.py configure` 并重新发送原问题，在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure），然后重新发送原问题**（本地 `yecai_secure_call.py configure`，由平台更新本机凭据文件）；不得在对话中引导用户粘贴 / 提供 token。
- 仍然**绝不硬编码、绝不内置进专家包、绝不写入本文件**；本文件及任何交付物都不含明文 token。
- JWT 来源说明：由易仓 SSO 登录态签发，凭据经本地 `yecai_secure_call.py configure`收集后落到本机文件；运行时参数形如 `{ "x-access-token": "<持久文件复用值>", "x-project-token-v2": "<同上>" }`（仅字段说明，不是运行时指令）。

---

## 1. 请求方式（统一规范）

```
POST https://datacenter.eccang.com/gic/api/<具体路径>
Content-Type: application/json
x-access-token: <持久文件复用值>
x-project-token-v2: <同上>
Body: JSON（统一请求对象，见第 3 节）
```

- 路径 = 网关前缀 `/gic/api/` + Yapi 里 `/inventory-xxx/yyy`（Yapi 不含前缀）。
- 跨域预检 `OPTIONS` 由浏览器自动发，直接调 API 无需处理。
- 统一返回外壳（styx `DataResult`）：
  `{"code":"200","message":"true","data":...,"timestamp":"...","copyright":"ECCANG","requestId":"..."}`
  业务失败时 `code=eccang.error.code.9999`，`message` 是中文异常（如 `系统异常:...`），`data=null`。
- 另有 5 个**下拉选项接口**（Yapi 未收录，代码在 `InventoryCommonController`，请求体 `{}` 或 GET）。

---

## 2. 页面结构 → 接口映射

| 页面 | 子页 | Yapi 接口 | 真实抓包 | 说明 |
|---|---|---|---|---|
| 概览 | 总体情况（4 张卡片） | `POST /inventory-summary/summary` | ✅ 同源 | 只返回汇总卡片，无明细 |
| 概览 | 市场归属 | `queryMarketPage` + `queryMarketDetail` + `queryTotal` | ✅ | dimension=`market` |
| 概览 | 产品款式 | `queryProductStylePage` | ✅ | dimension=`productStyle` |
| 概览 | 品类 | `queryCategoryPage` + `queryCategoryDetail` | ✅ | dimension=`category`，明细需 `warehousePcId` |
| 概览 | 开发负责人 | `queryDevelopResponsiblePage` | ✅ | dimension=`developResponsible` |
| 概览 | 所有页总计 | `queryTotal` | ✅ | 字段名带 `Total` 后缀 |
| 产品 | 列表 + 汇总 | `queryProductPage` / `queryProductTotal` | ✅ | 顶层 `dayType`，支持可售范围 |
| 仓库 | 列表 + 汇总 | `queryPage` / `queryTotal` | ✅ | 排序字段必须用仓库维度列名 |

**页面初始化真实调用链**（比 Yapi 多）：
`/inventory-common/warehouseList`、`warehouseMarketSelect`、`warehouseMarketResponsibleSelect`、`developResponsibleSelect`、`currencyList`(GET)
＋ `/hub/api/common/select/list`、`/hub/api/page-columns/getConfig`、`/hub/api/data-task/get-task-max-update-time`（公共能力）
＋ 概览三件套 `queryMarketPage` → `queryTotal` → `summary`。

---

## 3. 统一请求对象（页面真实抓包，黄金模板）

**前端所有概览类接口共用同一个对象**，后端按各自 DTO 接收、忽略多余字段：

```json
{
  "pageNo": 1,
  "pageSize": 20,
  "dimension": "market",
  "selectOptionsConditionList": [
    { "selectType": "dayType",   "selectValue": ["7d"] },
    { "selectType": "warehouse", "selectValue": [] }
  ],
  "currencyCode": "RMB",
  "sortField": "marketBelong",
  "sortOrder": "desc"
}
```

| 字段 | 值 | 说明 |
|---|---|---|
| `pageNo` / `pageSize` | 1 / 20 | 页面默认 20 条/页；Yapi 里 `summary`/`queryTotal` 没写这两个字段，但前端照传 |
| `dimension` | `market` / `productStyle` / `category` / `developResponsible` | 概览子 Tab 决定；**列表接口必填** |
| `selectOptionsConditionList` | 固定 2 项 | `dayType` 订单范围（必填）+ `warehouse` 仓库（空数组 = 不筛选） |
| `currencyCode` | RMB(默认)/USD/EUR/GBP/JPY/AUD | 见第 7 节，AUD 会报错 |
| `sortField` / `sortOrder` | 驼峰字段名 / asc\|desc | **必须按维度选合法字段**，见 4.5 |

默认口径：近 7 天 + RMB + 20 条/页。页面顶部控件：订单范围下拉、币种下拉、选择仓库、搜 索、重 置、显示统计、自定义列、更新时间。

**页面真实请求样本（用户 2026-12-04 从 F12 复制，已逐条复现）**
在概览页切换「订单范围」并点「搜 索」，会**并发 3 个请求**，且三者请求体完全相同：
`POST /inventory-summary/summary` + `POST /inventory-overview/queryMarketPage` + `POST /inventory-overview/queryTotal`
= 上面的统一对象，仅 `{"selectType":"dayType","selectValue":[...]}` 在 `7d / 14d / 30d / 90d` 间变化。
选仓库时把 `{"selectType":"warehouse","selectValue":[]}` 换成 `["ATL-SM-2-US-JD"]` 即可，**`dayType` 项必须保留**。
浏览器还带 `origin / referer / accept-language / user-agent / sec-*` 等头；实测**只带 `Content-Type` + 两个 token 即可成功且结果一致** → 鉴权只依赖两个 token，与其余请求头无关。

---

## 4. 参数字典（逐接口逐条件）

### 4.1 概览类（summary / queryXxxPage / queryTotal / queryXxxDetail）

| 参数 | 必填 | 取值 |
|---|---|---|
| `dimension` | Page/Detail 必填 | market / productStyle / category / developResponsible |
| `selectOptionsConditionList` | 必填 | `dayType`(7d/14d/30d/90d) **必填**、`warehouse`（仓库代码数组，可空数组） |
| `currencyCode` | 必填 | 6 种币种 |
| `pageNo` / `pageSize` | 列表必填 | 整数 |
| `sortField` / `sortOrder` | 可选 | 按返回字段传驼峰名 |
| `warehousePcId` | `queryCategoryDetail` 必填 | **来自列表行 `warehousePcName1Id`**（如 228），不是中文品类名 |

⚠️ `queryMarketDetail` 的 Yapi 描述称「订单范围和市场负责人为必填」，实测只传 dayType 也返回 `code=200`（数组）；但补传 `marketResponsiblePerson` 时**值必须匹配真实负责人**，随便填会返回 `data:""`。

### 4.2 仓库 / 产品类（queryPage / queryProductPage / 两个 Total）

| 参数 | 仓库 queryPage | 产品 queryProductPage |
|---|---|---|
| `pageNo` / `pageSize` / `sortField` / `sortOrder` / `currencyCode` | 必填 | 必填 |
| `dayType` | ❌ 不在顶层（若需时间口径走下拉） | ✅ **顶层必填** 7d/14d/30d/90d |
| `sellableType` | — | 可选，7 种（见 4.3） |
| `sellableStartValue` / `sellableEndValue` | — | 与 sellableType 配套的数值区间 |
| `selectOptionsConditionList` | 可选 | 可选 |
| `inputOptionsConditionList` | 可选 | 可选 |

**两类接口的 `dayType` 位置不同，是组装时最容易错的点。**

### 4.3 条件容器枚举（完整）

**`selectOptionsConditionList[]` = `{selectType, selectValue[]}`**

- 概览类允许：`dayType`(7d/14d/30d/90d)、`warehouse`
- 市场明细额外允许：`marketResponsiblePerson`
- 仓库/产品类允许：`marketResponsiblePerson`、`developResponsiblePerson`、`market`、`warehouse`、`warehousePcName1`

**`inputOptionsConditionList[]` = `{inputType, inputValue[]}`**：`warehouseSku`（仓库SKU）、`ppSku`（款式代码）

**`sellableType`（产品页可售范围）7 种**：
`summarySellableDay`、`summaryDomesticSellableDay`、`summaryOverseasSellableDay`、`summaryFbaSellableDay`、
`summaryDomesticSellableMonth`、`summaryOverseasSellableMonth`、`summaryFbaSellableMonth`

### 4.4 下拉选项真实数据源（★ v1.6.4：仅当参数确实需要 `optionValue` 映射时才查，不要每次都查）

> 接口最小化（用户评测指出「请求了很多次接口」）：这些下拉**只在用户点名了具体仓库 / 市场 / 负责人 / SKU / 品类、且需要把中文名映射成 `optionValue` 时才调用对应的一个**；用户问整体可售天数 / 库存、无具体维度筛选时**一个下拉都不查**，直接用 `dayType` + 空 `warehouse` 组装统一对象取数。`currencyList` 的 6 种取值是固定枚举（AUD 不可用），无需请求。下表是「需要时能查什么」，不是「每次必查清单」。

| 接口 | 返回 | 实测数量 | 结构 |
|---|---|---|---|
| `POST /inventory-common/warehouseList` | 仓库 | 74 | `{optionLabel, optionValue}`，值如 `ATL-SM-2-US-JD` |
| `POST /inventory-common/warehouseMarketSelect` | 市场归属 | 1 | `{"optionLabel":"未维护","optionValue":"0"}` |
| `POST /inventory-common/warehouseMarketResponsibleSelect` | 市场负责人 | 1 | 同上 |
| `POST /inventory-common/developResponsibleSelect` | 开发负责人 | 14 | 同上 |
| `GET /inventory-common/currencyList` | 币种 | 6 | `{label, value, mark}`，mark 是货币符号 |

请求体 `{}`（POST）。**筛选值必须取 `optionValue`，不是 `optionLabel`**。实测用真实 `ATL-SM-2-US-JD` 筛选后整页只剩该仓库，确认生效。

### 4.5 排序字段（⚠️ 最大的坑）

`InventoryWarehouseHologresServiceImpl.queryPage` 用 `CamelToSnakeCaseUtil` 把 `sortField` 转下划线**直接拼进 SQL**（`${sortField}`），无白名单校验。

- ✅ 仓库维度合法字段：`warehouseSku`、`warehouseCode`、`warehouseName`、`qty7dWarehouseSku`、`qty30dWarehouseSku`、`warehouseOnwayQty`、`warehouseStockQty`、`sellableDay`、`sellableMonth`、`warehousePcName1`（特判为 `warehouse_pc_name1`）等 —— 用 `warehouseSku` 实测返回 20 条正常数据。
- ❌ 用概览/产品维度字段（`summaryInventoryQty`、`salesAmount`、`marketBelong`）→ SQL 排序列非法 → Mapper 返回 `records=null` → `InventoryWarehouseServiceImpl.calculateTotal()` 第 279 行直接 `for (X : list)` **无 null 防御** → `Cannot invoke "java.util.List.iterator()" because "list" is null`。
- 产品页 `queryProductPage` 同机制，但实测 `sortField=salesAmount` 正常。
- **专家团必须为每个页面维护各自的排序字段字典，不能跨维度复用。**

---

## 5. 响应结构对照

| 场景 | `data` 形态 | 关键字段 |
|---|---|---|
| 总览卡片 `summary` | 对象（~30 个指标） | `summaryInventoryQty/Amount`、`summarySellableDay`、六仓 `domestic/overseas/fbaWarehouse{Onway,Stock}{Qty,Amount}` + 各自 `SellableDay/Month` |
| 列表 `queryXxxPage` / `queryPage` / `queryProductPage` | **`{records, paginator, totalData}`** | `records[]` 明细行；**`totalData` = 当前页汇总**；`paginator` 分页 |
| 所有页汇总 `queryTotal` / `queryProductTotal` / `queryTotal(warehouse)` | 对象 | 字段名统一带 **`Total` 后缀**（`salesAmountTotal`…）；仓库汇总字段另成一套（`qty30dWarehouseSkuAvgTotal`、`sellableDayTotal`…） |
| 明细 `queryMarketDetail` / `queryCategoryDetail` | **数组 `[{...}]`** | 与列表行同构的聚合指标；不是对象，Yapi 未准确体现 |

**字段清单（实测）**
- 仓库列表 35 列：`warehouseSku, productTitle, productTitleEn, warehouseCode, warehouseName, warehouseMarketName, warehouseMarketResponsibleName, warehouseCountryCode, warehouseCountryName, warehousePcName1, ppName, ppSku, qty7dWarehouseSku, qty30dWarehouseSku, qty30dWarehouseSkuAvg, warehouseOnwayQty, warehouseOnwayAmount, purchaseFeeOnwayAmount, purchaseShippingFeeOnwayAmount, purchaseTariffFeeOnwayAmount, transferShippingFeeOnwayAmount, transferTariffFeeOnwayAmount, warehouseStockQty, warehouseStockAmount, purchaseFeeStockAmount, purchaseShippingFeeStockAmount, purchaseTariffFeeStockAmount, transferShippingFeeStockAmount, transferTariffFeeStockAmount, sellableDay, sellableMonth, productId, pdPicUrl, pdPicUrlResize, pdDetailUrl`
- 产品列表 45 列：在仓库基础上多了 `salesAmount`、`qtyWarehouseSku`、`qtyWarehouseSkuAvg`、各仓 `summary*SellableDay/Month`、`fbaWarehouseStockTwelveMonthQty/Amount`、`fbaWarehouseStockUnsellableQty/Amount`；**无 `warehouseCode`**（产品维度不按仓库拆分）
- 概览行 33 列：`summaryInventoryQty/Amount`、`summarySellableDay/Month`、`salesAmount`、`qtyWarehouseSku`、`qtyWarehouseSkuAvg`、六仓 Qty/Amount、`summaryDomestic/Overseas/FbaSellableDay/Month`、不可售与超 12 个月货量/货值，末尾维度字段 `warehousePcName1Id`、`warehousePcName1`、`parentProductId`、`ppName`、`ppSku`

---

## 6. 三方对比结论（Yapi / 真实响应 / 页面）

| # | 结论 |
|---|---|
| 1 | **数值口径完全对上**：页面默认「近7天/RMB」显示可售天数 46.638、所有页总计 ￥2,465.15w / 7,324 / 1,046.286；用 `dayType=7d` 请求 `summary` 与 `queryTotal` 得到 `46.638`、`salesAmountTotal=24651509.685`、`qtyWarehouseSkuTotal=7324`、`qtyWarehouseSkuAvgTotal=1046.286` ✅ |
| 2 | `dayType` 确实生效：30d → 可售天数 88.781 / 销售额 5920w；7d → 46.638 / 2465w |
| 3 | `currencyCode` 只改金额、不改销量与可售天数：USD 下 `summaryInventoryAmount` 8722w RMB → 1299w |
| 4 | Yapi 的 `summary` / `queryTotal` schema 未列 `pageNo/pageSize/dimension/sortField/sortOrder`，但**页面真实请求全部带上**（统一对象），后端忽略多余字段 → 专家团照页面组装更稳妥 |
| 5 | 明细接口返回**数组**而非对象；Yapi res_body 未准确表达 |
| 6 | 所有页汇总字段名带 `Total` 后缀，列表字段不带 —— 两套命名需分别映射 |
| 7 | Yapi 未收录 `inventory-common/*` 5 个下拉接口与 hub 公共接口，但页面初始化强依赖 |
| 8 | 「当前页汇总」= 列表响应的 `totalData`；「所有页汇总」= 独立 `queryTotal`。两者口径不同，勿混用 |
| 9 | 市场归属列表实测 `records=1`，页面显示「共 1 条」✅ |
| 10 | 品类下钻：`warehousePcId` 必须取列表行 `warehousePcName1Id`（228），传中文名返回 `data:""` |
| 11 | **仓库汇总固定按 30d 口径**：传 7d 仍返回 `qty30dWarehouseSkuAvgTotal=487`、`sellableDayTotal=88.781`（印证源码里仓库维度固定 `qty_30d_warehouse_sku_avg` 的口径不一致） |

---

## 7. 参数生效性验证矩阵（约 90 次真实请求）

| 条件类别 | 取值 | 结果 |
|---|---|---|
| `dayType` | 7d / 14d / 30d / 90d | 4 档全部 200，指标随之变化 ✅ |
| `currencyCode` | RMB/USD/EUR/GBP/JPY | 全部 200 ✅ |
| `currencyCode` | **AUD** | ❌ `eccang.error.code.9999`（`系统异常:null` / `Collection.toArray() because "c" is null`）→ 前端下拉有但后端宽表汇率列缺失 |
| `dimension` | market / productStyle / category / developResponsible | 4 个全部 200 ✅ |
| `sellableType` | 7 种 + 起止值 | 全部 200 ✅ |
| `inputType` | `warehouseSku` / `ppSku`（真实值） | 200 ✅ |
| `selectType` | `warehouse`（真实 optionValue） | 200 且筛选生效 ✅ |
| `selectType` | `market` / `marketResponsiblePerson` / `developResponsiblePerson` | 200 ✅ |
| 分页 | pageNo=2 / pageSize=3 | 200，records=3 ✅ |
| 排序 | `salesAmount asc` | 200 ✅ |
| 排序 | 跨维度字段（仓库接口用 `marketBelong` 等） | ❌ NPE，见 4.5 |
| 明细必填 | 只传 dayType / 补齐负责人 | 均 200；但负责人值不匹配时 `data:""` |

**订单范围 4 档实测对照（统一对象，RMB，无仓库筛选；三接口数值一致）**

| `dayType` | 可售天数 | 销售额 | 销量 | 日均销量 | 业务含义 |
|---|---|---|---|---|---|
| 7d | 46.638 | ￥2,465.15w | 7,324 | 1,046 | 近期动销快、可售天数低 |
| 14d | 61.358 | ￥3,844.28w | 11,134 | 795 | — |
| 30d | 88.781 | ￥5,920.68w | 16,489 | 549 | — |
| 90d | 132.717 | ￥12,417.32w | 33,091 | 367 | 长周期摊薄日均，可售天数升高 |

→ **规律：订单范围越长，销售额/销量累计越大，但日均销量越低、可售天数越高**。专家团解释「可售天数突然变大/变小」时必须先确认 `dayType` 口径，否则会误判为库存异常。

**下钻示例（已实测）**：`90d` + 仓库 `ATL-SM-2-US-JD` → 可售天数 **266.845**、销售额 280.8w、日均销量 6 → 相对全局 132.717 明显周转偏慢，应给出「关注该仓滞销/清仓或调拨」建议，并继续下钻 `queryPage` 看该仓具体 SKU。

---

## 8. 缺陷与排障清单（供专家团给「建议 + 行动路径」）

1. **仓库/产品列表报 `Cannot invoke "java.util.List.iterator()"`** → 99% 是 `sortField` 用了其它维度的字段；行动路径：换成本维度合法字段（仓库用 `warehouseSku`、产品用 `salesAmount`）重试。（源码修复点：`InventoryWarehouseServiceImpl.calculateTotal()` 增加 `list == null` 防御）
   ⚠️ **澄清**：本次验证 12 个接口中 **11 个自始至终成功**；唯一失败的是 `queryPage` 且原因是**探测时给错了 `sortField`**（用了概览字段），改用 `warehouseSku` 后已返回 20 条真实数据。用户从 F12 提供的那组 curl 全部是概览类三接口（本来就能成功），与 `queryPage` 无关 —— **不是整体参数组装有问题**。
2. **AUD 币种报错** → 行动路径：改用 RMB/USD 等 5 种；或反馈补齐宽表 `to_aud_charge` 汇率列。
3. **品类/市场明细返回 `data:""`** → 检查 `warehousePcId` 是否取 `warehousePcName1Id`、负责人值是否来自下拉 `optionValue`。
4. **可售天数与页面对不上** → 先确认 `dayType`：页面默认 7d，30d 会得到 88.781。
5. **仓库汇总与概览汇总数值不同** → 仓库维度固定 30d 口径，概览随 dayType 变化，属已知口径差异（源码疑点），不是数据错误。
6. **导出/下载类问题** → 完整链路已单独沉淀到 **`gic-export-contract.md`**（每个页面的下载能力、`executeExport` 契约、下载中心取 OSS 链接、xlsx 结构、排障表）。
   - ⚠️ **路径更正**：`executeExport` 正确路径是 **`/hub/export/export/executeExport`（两层 `/export`）**，旧笔记 `/hub/export/executeExport` 少一层。
   - 该接口 `data` 返回的是**下载中心任务 ID（uniqueId），不是 OSS 链接**；OSS 链接要到下载中心任务记录 `fileOssUrl` 取。
   - 导出卡住/慢：hub-export → gic-export，Feign readTimeout=300s，查下载中心 `status` + `remark`（PENDING 180min 会被僵尸清理置失败）。
   - GET OSS 链接 403：多半是带了 `Content-Type` 头破坏签名，去掉即 200；或链接过期，重新换链。
   - 6 个页面各有不同 `exportType` 与 `exportCondition` 组装（产品页 `dayType` 顶层、仓库页带 `token`+`sortField`），照抄概览模板会失败。

---

## 9. 给专家团的设计要点（最终生成时使用）

**自然语言 → 参数的翻译规则**
- 「近N天 / 最近N天销量」→ `selectOptionsConditionList` 里 `dayType` 的 `selectValue=["7d"/"14d"/"30d"/"90d"]`（概览类）；产品页则写顶层 `dayType`。
- 「按市场归属/品类/产品款式/开发负责人看」→ `dimension` 四选一 + 对应 `queryXxxPage` 路径。
- 「某个仓库」→ 先调 `warehouseList` 把中文仓库名映射成 `optionValue`，再写 `{"selectType":"warehouse","selectValue":[<optionValue>]}`，**同时保留 `dayType` 项**。
- 「某个 SKU / 款式」→ `inputOptionsConditionList` 对应 `warehouseSku` / `ppSku`。
- 「可售天数大于/小于 X」→ 产品页 `sellableType` + `sellableStartValue` / `sellableEndValue`。
- 「美元/欧元…」→ `currencyCode`；「金额/货值」类问题注意币种影响。
- 「所有页合计 / 当前页合计」→ 分别调 `queryTotal` 与读列表 `totalData`。
- 「排序/最多/最少」→ `sortField` + `sortOrder`，**按页面维度选合法字段**。

**标准下钻链路（行动路径，v1.6.4 按「最少必要」取用，不必从头到尾全跑）**
1. **（按需）** 仅当用户点名具体仓库 / 维度 needing `optionValue` 才调 `inventory-common/*` 拿下拉；整体问法跳过 → 2. 组装统一请求对象 → 3. **按问题取最小集**：只问整体库存 / 可售天数 → 单 `summary`（或 `queryTotal`）；同时要「总量 + 分维度列表」才并发 3 个请求（`summary` + `queryXxxPage` + `queryTotal`，body 相同）；**不要为了「全面」把 7/14/30/90 四档或所有 tab 都查一遍** → 4. 需要明细时从列表行取 `warehousePcName1Id` / 维度值 → 5. `queryCategoryDetail` / `queryMarketDetail` 下钻；要看具体 SKU 则转 `queryPage`（仓库维度）/ `queryProductPage`（产品维度），**注意换本维度合法 `sortField`** → 6. 对比「货值高但可售天数低 / 可售天数超 12 个月」给补货、清仓、调拨建议。
7. 解释指标前**先确认 `dayType` 口径**（7d/14d/30d/90d 四档可售天数差异极大），避免把口径变化误判成库存异常；**但确认口径不等于要把四档都请求一遍**——按用户指定 / 默认口径取数即可，其余档位用本文 §7 的对照解释，不额外发请求。
8. **同一 body 不重复请求**；失败按 §8 排障定位后再重试，不盲目连发。

**输出形态**：数据结果（表格/关键指标）+ 建议（口径说明、异常提示）+ 行动路径（下一步该调哪个接口、带什么参数）。
