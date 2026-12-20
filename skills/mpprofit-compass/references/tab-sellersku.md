# C 多平台利润：接口契约与参数组装手册 · SellerSKU tab

> 【专家包内契约】本文为「多平台利润专家团」运行时参考契约，由生产页面逐条件实测整理；导出能力以 `export-contract.md` 与 SKILL.md 为准（已 15/15 端到端实测）。


> ## ⚠️ 业务隔离声明（最高优先级）
> - 本文件只记录 **C 多平台利润（`ec-saas-mpp`, Yapi project/1134）的 SellerSKU tab** 自身的页面功能、接口、查询条件、字段、口径、导出。
> - **严禁**把本文件内容写进 `gic-*.md`（A 库存罗盘专家），**严禁**把 `gic-*.md` 的任何结论/接口/字段/token/表套用到本业务。
> - 本文件与 `mpprofit-api-contract.md`（店铺 tab）是**同一业务内不同 tab**，差异已在 §8 逐项对照；两者都不得与 A 业务结论混用。
> - 运行时数据来源红线不变：**专家禁 SQL，只走接口**；Hologres/源码 SQL 仅作字段与口径理解，不是查数通道。
> - token/凭据：全团统一持久文件 `~/.dsh/yecai-center/yecai-runtime-token.local`，明文不进任何档案/专家包；本文件全文脱敏。

---

## 1. 验证范围

沿用店铺 tab 完全相同的方式：

1. 复核 Yapi project/1134 中 SellerSKU 的 2 个接口字段级定义（含 `req_body_other` 嵌套枚举、`res_body` 全字段）。
2. `browser-skill` 打开生产页面 `https://home.eccang.com/entry/EUUPRW/ERP/xproject#/analysis/platform-profit-analysis`（默认即 SellerSKU tab），注入 XHR/fetch 抓包 hook，逐个过点功能。
3. 抓到 **点「搜 索」2 个核心请求** + **切 tab 重新初始化 9 个请求**（发现 Yapi 未收录的 `custom-fee-item/list`）。
4. **98 个真实请求**逐接口逐条件验证（6 下拉 + 4 输入 + 5 时间类型 + 4 时区 + 6 币种 + 排序 + 汇总 + 分页 + viewType + 必传缺失 + 边界 + 管理费开关），与 Yapi 定义、页面展示、源码 SQL 三方对比。
5. 补验 4 组：`userAccount` 下拉口径、`queryTotal` 的 `pageTotalType` 数值差异、`managementCostEnabled` 列变化、3 个业务错误完整 SQL 报错。
6. 沉淀本手册 + 验证档案（不随专家包分发）（98 用例验证；档案不随专家包分发）。

导出能力已完成端到端实测（15/15 成功，见 `export-contract.md`）。专家不修改页面自定义列配置；Hologres 仅作字段字典/口径补充，不作运行时查数通道。

---

## 2. 请求入口与鉴权（生产实读）

- 生产完整路径：`https://datacenter.eccang.com/mpp/api/<Yapi path>`（Yapi basepath `/mpp/api`，生产网关实读坐实）。
- 请求头：`x-access-token` + `x-project-token-v2`（值相同，用户 SSO JWT）、`Content-Type: application/json`；凭据从包外本地文件读取，全部 98 请求 HTTP 200，token 有效。
- 公共下拉走 `https://datacenter.eccang.com/hub/api/**`（hub 网关，非 mpp 前缀）。
- 导出入口（已完成端到端实测）：`POST /hub/export/export/executeExport`，`exportType=SELLER_SKU`（`MppExportTypeEnum.SELLER_SKU("多平台利润","SellerSKU","多平台利润_SellerSKU","SellerSKU")`，Handler `SellerSkuExportHandler`）。

---

## 3. SellerSKU tab 功能地图（页面实读）

页面默认即 SellerSKU tab（`@e44 [selected]`）。6 个主 tab：店铺 / SellerSKU / 仓库SKU / 运营负责人 / 订单统计 / RMA；另有「利润设置」入口。

**SellerSKU 是列表页**（区别于店铺 tab 的图表概览页）：

| 区域 | 元素 |
|---|---|
| 下拉筛选 | 平台 / 店铺 / 仓库 / 站点 / 币种(RMB) / 时区(UTC +8 中国) / 时间类型(付款时间) |
| 日期 | 开始日期 `2026-11-28` / 结束日期 `2026-12-04` |
| 输入框 | 类型下拉 **4 项**：SellerSKU(默认) / 仓库SKU / 产品名称 / 产品款式；值输入「请输入」 |
| 按钮 | 搜 索 / 重 置 / 添加过滤条件(erp plus) / 说明(erp information) / **下载(erp download)** / 自定义列 |
| 列头 | 产品、运营负责人、店铺、店铺英文名、平台、站点、仓库属性、仓库、销量、币种、总销售额、总成本、线下费用汇总、总费用、预估毛利、预估毛利率、商品销售额、商品退款、采购成本…（共 35 项，数值列带升序/降序按钮） |
| 汇总 | 表格底部「所有页总计」行，下拉可切 **当前页总计 / 所有页总计** 2 项 |
| 分页 | 「共 1940 条」、97 页、`20 条/页`、跳至页 |
| 自定义列 | 弹层「自定义列设置」：选择列表字段（全选/取消全选/反选），分「维度」「指标」两组，**纯前端不发请求**（点「确 定」才持久化，未改动） |

---

## 4. SellerSKU tab 接口清单（2 业务 + 3 公共/未收录 + 2 源码已知）

| # | 接口 | 来源 | 触发时机 | 说明 |
|---|---|---|---|---|
| 1 | `POST /mpp/api/seller-sku/page` | Yapi 125059 | 进 tab / 搜 索 / 排序 / 翻页 | 列表，`data.records` 47 字段 + `total` |
| 2 | `POST /mpp/api/seller-sku/queryTotal` | Yapi 125067 | 与 page 成对发出 | 汇总，`data` 35 个 `*Total` 字段 |
| 3 | `POST /mpp/api/custom-fee-item/list` | **Yapi 未收录** | tab 初始化 | 线下费用项下拉，body `{}`，本客户返回 `data:[]` |
| 4 | `POST /hub/api/common/select/list` | hub 公共 | tab 初始化 | body `{}`，返回 **22 组 optionType** 下拉合法值 |
| 5 | `POST /hub/api/common/userAccount/list` | hub 公共 | tab 初始化 | body `{"selectOptionsConditionList":[{"selectType":"platform","selectValue":[]}]}`，返回 116 个店铺 |
| 6 | `POST /hub/api/pageColumnsConfig/getConfig` | 源码 `PageColumnsConfigFacade` | 自定义列读取/保存 | `pageKey=sellerSku`（`warehouseSku` 对应仓库SKU tab）；未抓到，仅源码确认 |
| 7 | `POST /hub/export/export/executeExport` | 源码 + hub 契约 | 点下载 | `exportType=SELLER_SKU`；已完成端到端实测（见 `export-contract.md`） |

> 切 tab 重新初始化实测 9 个请求：`user-account/queryOverview` + `queryDetail`（切到店铺 tab 时发出）、`select/list` ×2、`userAccount/list` ×2、`custom-fee-item/list`、`seller-sku/page`、`seller-sku/queryTotal`。**SellerSKU 自身只依赖 1/2/3/4/5**。

---

## 5. 基准 body（页面抓包原文，近 7 天 / RMB / 销量降序）

```jsonc
{
  "selectOptionsConditionList": [
    {"selectType": "platform", "selectValue": []},
    {"selectType": "userAccount", "selectValue": []},
    {"selectType": "site", "selectValue": []},
    {"selectType": "operationManager", "selectValue": []},
    {"selectType": "warehouse", "selectValue": []},
    {"selectType": "warehouseVirtual", "selectValue": []}
  ],
  "timeCondition": {
    "timeType": "payTime", "timeZone": "+8",
    "startTime": "2026-11-28 00:00:00", "endTime": "2026-12-04 23:59:59"
  },
  "inputOptionsConditionList": [{"inputType": "productSku", "inputValue": []}],
  "currencyCode": "RMB",
  "sortField": "saleQty", "sortOrder": "desc",
  "pageTotalType": 1, "pageNo": 1, "pageSize": 20
}
```

`page` 与 `queryTotal` **共用同一 body**（抓包实读，仅路径不同）。

---

## 6. 参数组装规则（核心，98 个真实请求逐个验证）

### 6.1 `selectOptionsConditionList` —— 6 个固定下拉项（Yapi enum 与页面完全一致）

| selectType | 中文 | 物理列（SellerSkuMapper.xml） | 实测 total（基准 1940） |
|---|---|---|---|
| `platform` | 平台 | `platform IN` | amazon→4；多值 [amazon,homedepot]→975 |
| `userAccount` | 店铺 | `user_account IN` | `sumoMunchiesLlc`→230、`Calefort_US_US`→269 |
| `site` | 站点 | `site IN` | US→51 |
| `operationManager` | 运营负责人 | `product_sku_user_code IN` | LY246→40 |
| `warehouse` | 仓库 | `CASE WHEN COALESCE(warehouse_code,'') IN ('ec_empty','') THEN '--' ELSE warehouse_code END IN` | 合法值→1；占位 `--`→3 |
| `warehouseVirtual` | 仓库属性 | 同上（列 `warehouse_virtual`） | 第三方→1935；占位 `--`→0 |

★ 两个仓库类条件都有 **`ec_empty`/空串 → `'--'` 占位归并**（与 A 业务库存罗盘的 `ec_empty` 占位同类，但列与口径独立）。
★ 下拉值来源：`/hub/api/common/select/list`（optionType 1=平台17 / 2=店铺116 / 3=站点4 / 4=币种6 / 5=运营负责人41 / 6=仓库75 / warehouseVirtual=4）；`userAccount` 另走 `/hub/api/common/userAccount/list`（116）。
★ **下拉值合法但可能无数据**：`US_AE_POP_Yuegao` 在下拉里却 total=0，属该客户无数据，不是口径错误；`sumoMunchiesLlc` 确在下拉内且 total=230。

### 6.2 `inputOptionsConditionList` —— 4 个真实 inputType（★ Yapi 只列了 1 个）

源码 `InputOptionsEnum` 实锤，页面下拉 4 项：

| inputType | 中文 | 物理列 | 单值(1个) | 多值(>1) |
|---|---|---|---|---|
| `productSku` | SellerSKU | `product_sku` | `upper(...) LIKE '%...%'` | `IN` 精确 |
| `warehouseSku` | 仓库SKU | `warehouse_sku` | LIKE | IN |
| `productTitle` | 产品名称 | `product_title` | LIKE（片段「饮料」→645） | IN |
| `productStyle` | 产品款式 | `pp_name_en` | LIKE | IN |

★ **单值模糊 / 多值精确**是硬规则（Mapper.xml 两个 `<if>` 分支）；非法 `inputType` 被静默忽略（total 回归 1940，不报错）。`inputValue: []` 等价不过滤。

### 6.3 `timeCondition` —— 5 个 timeType + timeZone

| 字段 | 合法值 / 实测 total |
|---|---|
| `timeType` | `payTime`→1940、`shipTime`→1947、`auditTime`→1943、`createTime`→1888、`accountTime`→1948；**非法值→1877（静默放宽，不报错）** |
| `timeZone` | `+8`→1940、`+0`→1792、`-5`→1700、`+9`→1958；缺 `timeZone`→1940（等价 +8） |
| `startTime`/`endTime` | `yyyy-MM-dd HH:mm:ss`；**缺 startTime → total 8466（时间过滤整体失效）**；缺 endTime→1940；`startTime>endTime`→0 条；只给日期「2026-11-28」→200 且 total 不变 |

★ Yapi `timeCondition.required` 只列 `timeType/startTime/endTime`，**漏列 `timeZone`**（页面必传）。

### 6.4 `currencyCode` —— 6 个币种

`RMB / USD / EUR / GBP / JPY / AUD` 全部 200 且 total 恒 1940（币种只影响金额换算不影响行数）。
★ **AUD 在本业务合法**（与 A 库存罗盘业务「AUD 不可用」相反，严禁套用 A 结论；与 C 店铺 tab 结论一致）。
★ 非法值 `XXX` / 空串 `""` → **200 静默兜底**（不报错），与店铺 tab「缺 currencyCode 直接 500」完全相反。

### 6.5 `sortField` / `sortOrder` —— 直接拼 SQL，非法即 500

- 合法 `sortField`：响应 47 字段中的数值列，实测 10 个全 200：`saleQty`、`totalSaleAmount`、`totalCostAmount`、`totalExpenseAmount`、`estimatedGrossProfit`、`estimatedGrossProfitRate`、`warehouseSkuSaleAmount`、`warehouseSkuPurchaseCost`、`platformShipFee`、`warehouseSkuShippingFee`。
- `estimatedGrossProfitRate` 是**特例**：Mapper 单独映射为 `ORDER BY "estimatedGrossProfitRateBigDecimal"`（避免按百分比字符串排序）。
- 合法 `sortOrder`：`asc` / `desc` / `ASC`（SQL 直接拼接）。
- **非法 `sortField` → `eccang.error.code.9999`**，PostgreSQL `column "NOT_A_COLUMN" does not exist`（`ORDER BY "${dto.sortField}"` 拼接）。
- **非法 `sortOrder` → `eccang.error.code.9999`**，MyBatisPlus `Failed to process, Error SQL`。
- 缺 `sortField`+`sortOrder` → 200（Mapper `<otherwise>` 兜底 `ORDER BY "saleQty" DESC`）。

### 6.6 `pageTotalType` —— ★ 只作用于 `queryTotal`，不作用于 `page`

| pageTotalType | `page` records | `queryTotal` 毛利 | `queryTotal` 销量 | 含义 |
|---|---|---|---|---|
| `0` | 20 | 948,156.066 | 895 | **当前页汇总**（第 1 页 20 条） |
| `1` | 20 | 9,540,264.794 | 6,936 | **所有页汇总** |
| `2` | 20 | 9,540,264.794 | 6,936 | 同 `1` |
| 缺失 | 20 | — | — | 200，默认所有页 |

Mapper：`queryTotal` 的 SQL 里 `pageTotalType==0` 才加 `LIMIT pageSize OFFSET ...`；`page` 接口不受影响。页面「所有页总计/当前页总计」下拉即此开关，页面基准传 `1` 与显示「所有页总计」一致。

### 6.7 `pageNo` / `pageSize`

`pageNo=2`/`1`、`pageSize=5/20/50/100` 均按预期返回对应条数；`pageNo=0` 等价 1；`pageSize=0` → records=0 且 total 仍 1940（不报错）。

### 6.8 `viewType` —— ★ 可选的额外 GROUP BY 维度（与店铺 tab 最大差异）

| viewType | total | 结论 |
|---|---|---|
| 不传 / `[]` | 1940 | 合法，后端默认分组 |
| `["productSku"]` | **852** | 分组粒度变粗 |
| `["platform","userAccount"]` | **44** | 与店铺 tab 概览维度数同级 |
| `["NOT_A_COLUMN"]` | `eccang.error.code.9999` | 驼峰转下划线后拼进 GROUP BY，`column "n_o_t__a__c_o_l_u_m_n" does not exist` |

★ 店铺 tab `queryMoreAnalysis` **必须显式传 `viewType`**（缺失/空/非法一律 500）；SellerSKU tab **不传也 200**，且传合法值会改变聚合粒度。这是同业务内两个 tab 最容易组装错的地方。

### 6.9 `managementCostEnabled`

Yapi 描述「默认 false（Controller 中自动设置）、true 时返回管理费列」。实测：传 `true`/`false` 均 200，响应恒含 `warehouseSkuManagementCost`（本客户值 0.0）→ **前端传值无效/被覆盖，且描述不准确**。

### 6.10 ★ Yapi `required` 7 项 vs 实测（重大差异）

Yapi 声明 required：`pageNo, pageSize, pageTotalType, sortField, sortOrder, currencyCode, timeCondition`。

**实测逐个删除，7 项全部 HTTP 200**（`page` 均返回 20 条 / total 1940，仅 `timeCondition` 与 `startTime` 缺失时 total 变 8466）。即 Controller 有完整默认值兜底，**Yapi required 是「建议」不是「强制」**。
对比店铺 tab：缺 `currencyCode` / 缺或非法 `viewType` / 非法 `sortField` 都会 500 —— 同一业务不同 tab 的容错策略完全不同，专家组装时不可共用一套校验。

---

## 7. ★ 组装坑清单（98 用例 + 补验）

| # | 坑 | 现象 | 后果 |
|---|---|---|---|
| 1 | 非法 `sortField` | `eccang.error.code.9999` / PG `column does not exist` | 直接拼 `${dto.sortField}`，无白名单 |
| 2 | 非法 `sortOrder` | `eccang.error.code.9999` / MyBatisPlus SQL 解析失败 | `${dto.sortOrder}` 直接拼接 |
| 3 | 非法 `viewType` | `eccang.error.code.9999` / 驼峰转下划线列名不存在 | `${value}` 拼进 GROUP BY |
| 4 | **缺 `timeCondition` / 缺 `startTime`** | **200，但 total 从 1940 → 8466** | ⚠️ 静默放宽时间范围，返回全量数据（客户问近 7 天却给全量），**不报错最危险** |
| 5 | 非法 `timeType` / `currencyCode` / `inputType` / `currencyCode:""` | 200，静默兜底 | 条件被忽略，结果看似正常但口径已偏 |
| 6 | 下拉值全量但部分无数据 | 如 `US_AE_POP_Yuegao` → total=0 | 不是报错，需用真实有数据的值 |
| 7 | 单值/多值输入语义不同 | 单值 LIKE 模糊、多值 IN 精确 | 多值里混入不存在值不会报错但会缩小结果 |
| 8 | `pageSize=0` / `pageNo=0` | 200，records=0 或等价首页 | 不报错，需前端约束 |

---

## 8. 与页面 / Yapi / 源码 三方对比结论

| 维度 | 页面实读 | Yapi 125059/125067 | 源码 `SellerSkuMapper.xml` | 实测 |
|---|---|---|---|---|
| 下拉条件 | 6 个（平台/店铺/仓库/站点/币种/时区/时间类型 + 输入框） | `selectType` enum 6 项 ✅ | 6 个 `<if selectType>` ✅ | 一致 |
| 输入框类型 | **4 项** | enum **只列 `productSku`** ❌ 漏 3 | `InputOptionsEnum` 4 值 + Mapper 4 分支 ✅ | 以页面/源码为准 |
| timeType | 下拉「付款时间」 | enum 5 项 ✅ | 5 个 `<when>` ✅ | 一致 |
| timeZone | 必传 `+8` | **未定义** ❌ | 参与时间偏移换算 | 以实测为准 |
| required | 页面全传 | 7 项「必传」 | 有默认值兜底 | **7 项全可缺，实测为准** |
| viewType | 页面不传 | 描述「GROUP BY 维度列表」，非 required | `view_type` 拼 GROUP BY | 可选且改变粒度 |
| 汇总 | 所有页/当前页总计 2 项 | `pageTotalType` 0/1 | `queryTotal` 里 `==0` 才 LIMIT | 只影响 queryTotal |
| 管理费列 | 自定义列里有 | 「true 时返回」 | — | 恒返回，描述不准 |
| 数值 | 共 1940 条 / 20 条每页 | — | — | `total=1940`，前 20 条一致 |

**页面数值与接口逐项吻合**：`queryTotal` 毛利 `9,540,264.794`、总销售额 `23,659,174.891`、总成本 `10,452,895.152`、预估毛利率 `40.324%`、销量 `6,936`；与店铺 tab 汇总卡片的毛利/总收入完全一致（同一客户同一时间口径，交叉印证）。

---

## 9. 与「店铺 tab」差异对照（同一业务内，非跨业务）

| 项 | 店铺 tab | SellerSKU tab |
|---|---|---|
| 页面形态 | 图表概览页（3 卡片 + 3 分布图 + 更多分析） | 列表页（筛选 + 自定义列 + 分页 + 总计行） |
| 业务接口 | `user-account/queryOverview` / `queryDetail` / `queryDynamicField`(Yapi 未收录) / `queryMoreAnalysis` | `seller-sku/page` / `queryTotal` |
| 公共/未收录 | 2 个 hub 下拉 | 3 个：`custom-fee-item/list`(未收录) + 2 hub 下拉 |
| 顶层专属字段 | `dimension`(3 值) + `viewType`(11) + `indexFields`(29) | 无 `dimension`/`indexFields`；`viewType` 可选 |
| `viewType` | **必传**，缺/空/非法 → 500 | **可选**，不传 200；传合法值改变分组 total |
| `currencyCode` | 缺失 → 500 | 缺失/非法/空串 → 200 静默兜底 |
| `selectOptionsConditionList` | 4 项（platform/userAccount/warehouse/warehouseVirtual） | **6 项**（多 site / operationManager） |
| `inputOptionsConditionList` | `warehouseSku` | `productSku`（另有 3 种可切换） |
| 分页/排序 | `queryDetail` 有 pageTotalType，无 sortField | 完整 `sortField`/`sortOrder`/`pageNo`/`pageSize` |
| 币种 AUD | 合法 | 合法（一致） |
| 必传校验 | 较严（5 个 500 组装坑） | 较松（3 个 500 坑 + 多个静默兜底） |

---

## 10. 导出链路（源码确认；已完成端到端实测）

- 页面「下载」按钮 = `erp download`；对应 `MppExportTypeEnum.SELLER_SKU`，Handler `SellerSkuExportHandler`（`super(SellerSkuVo.class, SearchConditionDto.class)`，线下费用分项为动态列、分批装载）。
- 统一入口 `POST /hub/export/export/executeExport`（两层 /export）→ 返回下载中心任务 ID → 下载中心取 `fileOssUrl` → 纯净 GET（不能带 Content-Type）拿 xlsx；OSS 路径前缀 `多平台利润/SellerSKU`，文件名前缀 `多平台利润_SellerSKU`。
- 自定义列配置走 hub `pageColumnsConfig/getConfig`（`pageKey=sellerSku`），弹层「确 定」才保存。
- **验证时未点下载、未点确定**，避免在客户生产环境创建导出任务/改动配置；端到端验证结论见 `export-contract.md`。

---

## 11. 契约边界

1. 其余 4 个 tab（仓库SKU / 运营负责人 / 订单统计 / RMA 及退款/重发/退件）逐接口逐条件验证。
2. 下载导出端到端：`/hub/export/export/executeExport` → 下载中心 `fileOssUrl` → OSS 链接（含 SellerSKU 的 `exportCondition` 组装）。
3. 自定义列「确 定」保存/读取 `pageColumnsConfig/getConfig` 的真实请求。
4. Hologres 库表/字段实读（仅作字典与口径补充，**不作运行时查数通道**）。
5. 运行时能力以 SKILL.md 与本专家团成员分工为准，无需额外生成步骤。

---

## 12. 隔离与安全复核

- 全部产物：`mpprofit-*` 契约与验证档案，均为 `mpprofit-*` 前缀，与 `gic-*.md` 零交叉。
- token 从 `~/.dsh/yecai-center/yecai-runtime-token.local` 读取，明文未写入任何档案/日志/专家包；抓包 body/响应中无凭据字段。
- 未执行任何 SQL 查询、未连接数据库；源码 SQL 仅用于理解条件映射与口径。
- 导出已完成端到端实测；专家不修改页面自定义列配置。

---

## 13. ★ 补记：点击具体数据 → 详情（前期遗漏）

> 用户指出「SellerSKU / 仓库SKU / 运营负责人都有点击具体数据的详情」，并明确「**点击 sellersku 就是详情啊，具体一个 sellersku**」。
> 订单统计 tab 回补实测确认**本 tab 的详情是纯前端抽屉、零网络请求**，抓包看不到 —— 属真实遗漏，现补记。

| 项 | 实测结论 |
|---|---|
| 点击对象 | **第一列 SellerSKU 值**（蓝色链接；固定左列 `.vxe-table--body` 第 2 个表体的 `.sku_copy .text-content`），如 `CLF-BS24-HD` |
| 抽屉标题 | **商品利润** |
| 网络请求 | **0 个**（`bsk network` 日志确认点击前后无新增请求） |
| 数据来源 | `/mpp/api/seller-sku/page` 响应 `records` 对应行，纯前端渲染 |
| 抽屉结构 | 商品信息（SellerSKU / 店铺 / 产品名称 / 仓库SKU）→ 利润明细（日期范围 `2026-11-28 至 2026-12-04 付款的`）→ `预估毛利 = 总销售额 − 总成本 − 总费用` → `预估毛利率 = 预估毛利 / 总销售额 × 100%` → 总销售额 / 总成本 / 总费用逐项展开（含「+订单出库成本 −退货入库成本」两列） |
| 实测样例 | `CLF-BS24-HD`；店铺 `US-HD-CaLefort-Sumo`；仓库SKU `CLF-BS24R-23US`；预估毛利 **¥188,721.538** / **47.319%**；总销售额 ¥398,832.338；采购成本 ¥185,938.720 —— 与列表首行逐项吻合 |

**易错点**：
1. 第二列「产品」格里的 `sku_copy` 带复制图标，是**复制**功能，**不是**详情入口；详情入口是**第一列**的 SellerSKU 值。
2. 该详情**不发任何接口**，不要编造详情端点；专家直接从列表 `records` 取对应行渲染即可。
3. 只有**订单统计 tab** 的「详情」才发请求（`POST /mpp/api/order-statistic/detail`，极简 body 见 `mpprofit-api-contract-orderstatistic.md` §4.1）。
4. 三个列表页 tab 抽屉标题互不相同：SellerSKU=**商品利润** / 仓库SKU=**产品利润** / 运营负责人=**负责人利润**，不要混用。

> 四 tab 完整对照见 `mpprofit-api-contract-orderstatistic.md` §7。
