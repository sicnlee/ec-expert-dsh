# C 多平台利润：接口契约与参数组装手册 · 仓库SKU tab

> 【专家包内契约】本文为「多平台利润专家团」运行时参考契约，由生产页面逐条件实测整理；导出能力以 `export-contract.md` 与 SKILL.md 为准（已 15/15 端到端实测）。


> ## ⚠️ 业务隔离声明（最高优先级）
> - 本文件只记录 **C 多平台利润（`ec-saas-mpp`, Yapi project/1134）的仓库SKU tab** 自身的页面功能、接口、查询条件、字段、口径、导出。
> - **严禁**把本文件内容写进 `gic-*.md`（A 库存罗盘专家），**严禁**把 `gic-*.md` 的任何结论/接口/字段/token/表套用到本业务。
> - 本文件与 `mpprofit-api-contract.md`（店铺 tab）、`mpprofit-api-contract-sellersku.md`（SellerSKU tab）是**同一业务内不同 tab**，差异已在 §9 逐项对照；三者都不得与 A 业务结论混用。
> - 运行时数据来源红线不变：**专家禁 SQL，只走接口**；Hologres / 源码 SQL 仅作字段与口径理解，不是查数通道。
> - token/凭据：全团统一持久文件 `~/.dsh/yecai-center/yecai-runtime-token.local`，明文不进任何档案/专家包；本文件全文脱敏。

---

## 1. 验证范围

沿用店铺 tab / SellerSKU tab 完全相同的方式：

1. 复核 Yapi project/1134 中仓库SKU 的 2 个接口字段级定义（`req_body_other` 嵌套枚举、`required`、`res_body` 全字段）。
2. `browser-skill` 打开生产页面 `https://home.eccang.com/entry/EUUPRW/ERP/xproject#/analysis/platform-profit-analysis`（默认停 SellerSKU tab，点击 `@e45` 切到仓库SKU），注入 XHR/fetch 抓包 hook。
3. 抓到 **切 tab 初始化 6 个请求**（首次实际抓到 `/hub/api/page-columns/getConfig`）、**「普通品视图」开/关各 2 个请求**（实锤 `dimension` 语义）。
4. 精读 `WarehouseSkuMapper.xml`（719 行）的 `whereCondition` / `isNormalProduct` / `isNormalProductGroup` / `orderSql` / `view_type` / `queryTotal` / `pageTotalType` 分支，锁定 **Yapi 漏列的 4 类字段**。
5. **129 个真实请求**逐接口逐条件验证（10 下拉 + 5 输入 + 5 时间类型 + 4 时区 + 6 币种 + 13 排序 + 4 dimension + 12 productType×dimension 组合 + 汇总 + 分页 + viewType + 管理费开关 + 13 必传缺失 + 6 边界），与 Yapi 定义、页面展示、源码 SQL 多方对比。
6. 补验 7 组：下拉源口径、dimension 三值字段差异、3 个业务错误完整 PostgreSQL 报错、页面数值逐项对照、`pageTotalType=0` 与前 20 条之和吻合、`warehouseSkuOrg` 条件、全业务汇总交叉印证。
7. 沉淀本手册 + `mpprofit-*` 验证档案（不随专家包分发）（129 用例验证；档案不随专家包分发）。

导出能力已完成端到端实测（15/15 成功，见 `export-contract.md`）。专家不修改页面自定义列配置；Hologres 仅作字段字典/口径补充，不作运行时查数通道。

---

## 2. 请求入口与鉴权（生产实读）

- 生产完整路径：`https://datacenter.eccang.com/mpp/api/<Yapi path>`（Yapi basepath `/mpp/api`，生产网关实读坐实）。
- 请求头：`x-access-token` + `x-project-token-v2`（值相同，用户 SSO JWT）、`Content-Type: application/json`；凭据从包外本地文件读取，全部 129 请求 HTTP 200，token 有效。
- 本 tab 两个业务接口：`POST /mpp/api/warehouse-sku/page`、`POST /mpp/api/warehouse-sku/queryTotal`；**两者共用同一份 body**（页面抓包逐字节一致），仅 `queryTotal` 读取 `pageTotalType`。
- Yapi 项目：`http://api.tool.ecgtool.com/project/1134/interface/api`，本 tab 接口 id `125183` / `125852`。

---

## 3. 仓库SKU tab 功能地图（页面实读）

**列表页**，不是图表概览页。顶部筛选 + 数据表格 + 底部所有页总计 + 分页：

| 区域 | 元素 |
|---|---|
| 顶部筛选 | 平台 / 店铺 / 仓库 / 站点（4 个多选下拉）、币种 `RMB`、时区 `UTC +8(中国)`、时间类型 `付款时间`、起止日期、输入框类型下拉（默认「仓库SKU」）+ 输入框 |
| 按钮 | 「搜 索」「重 置」「**普通品视图**」（checkbox，默认勾选）、「自定义列」「erp download」（下载） |
| 表格列（页面可见） | 一级品类 / 末级品类 / 店铺英文名 / 平台 / 站点 / 销量 / 退货量 / 币种 / 总销售额 / 总成本 / 线下费用汇总 / 总费用 / 预估毛利 / 预估毛利率 / 商品销售额 / 商品退款 / 采购成本 / 采购成本-退货 / 采购运费 / 采购运费-退货 / 采购税费 / 采购税费-退货 / 头程运费 / 头程运费-退货 / 头程税费 / 头程税费-退货 / 平台运费 / 支付手续费 / 平台手续费 / FBA费用 / 平台补贴费 / 税费 / 包材费用 / 派送运费 / 其他费用 |
| 底部 | 「所有页总计」（可切「当前页总计」）、**共 1499 条**、20 条/页、75 页、跳至页 |
| 排序列 | 表头带升降序图标（销量 / 退货量 / 总销售额 / 总成本 / 总费用 / 预估毛利 / 预估毛利率 等） |

页面第一行实读：`家电 / 风冷系列(右开门) / sumoMunchiesLlc / homedepot / US / 161 / 0 / RMB / ¥533,758.958 / ¥282,562.800 / ¥0 / ¥251,196.158 / 47.062%`。

**「普通品视图」是本 tab 独有开关**：勾选 = `dimension:""`（按 `warehouse_sku` 聚合、只看普通品）；取消 = `dimension:"warehouseSkuUnNormal"`（按 `warehouse_sku_org` + `product_type` 聚合、看非普通品）。页面当前版本**没有** `subSku` 视图入口，但源码与接口支持（见 §6.8）。

---

## 4. 仓库SKU tab 接口清单（全部）

| # | 接口 | 来源 | 触发时机 / body | 验证状态 |
|---|---|---|---|---|
| 1 | `POST /mpp/api/warehouse-sku/page` | Yapi `125183` | 列表，基准 body | ✅ 129 用例主接口 |
| 2 | `POST /mpp/api/warehouse-sku/queryTotal` | Yapi `125852` | 所有页/当前页汇总，**与 page 共用同一 body** | ✅ 已验证 |
| 3 | `POST /mpp/api/custom-fee-item/list` | **★ Yapi 未收录**（18 接口里没有） | tab 初始化，`body={}`，本客户 `data:[]` | ✅ 实抓 |
| 4 | `POST /hub/api/common/select/list` | hub 公共 | 初始化，`body={}`，返回 **22 组 optionType** | ✅ 实抓 |
| 5 | `POST /hub/api/common/userAccount/list` | hub 公共 | 初始化，`body={"selectOptionsConditionList":[{"selectType":"platform","selectValue":[]}]}`，116 个店铺 | ✅ 实抓 |
| 6 | `POST /hub/api/page-columns/getConfig` | hub 公共（源码 `pageColumnsConfig/getConfig`） | 初始化，`body={"pageKey":"warehouseSku"}`，本客户返回 `pageKey/pageValue/sortValue` 全 null | ✅ **首次实抓**（SellerSKU 批仅源码确认） |
| 7 | `POST /hub/export/export/executeExport` | 源码确认 | 下载，`exportType=WAREHOUSE_SKU` | ⛔ **已完成端到端实测** |
| 8 | `pageColumnsConfig` 保存 | 源码 `Urls.PageColumnsConfig` 仅定义 `GET_CONFIG` | 点自定义列「确 定」才保存 | ⛔ 已完成端到端实测、未改动生产配置 |

**切 tab 初始化实测 6 个请求**（顺序）：`select/list` → `userAccount/list` → `custom-fee-item/list` → `page-columns/getConfig` → `warehouse-sku/page` → `warehouse-sku/queryTotal`。

导出链路（源码 `WarehouseSkuExportHandler`）：`getExportType()=WAREHOUSE_SKU`、`super(WarehouseSkuVo.class, SearchConditionDto.class)`、`setDynamic(true)`（线下费用分项动态列）、`setAsync(true)`、OSS 前缀 `多平台利润/仓库SKU`。**导出条件 DTO 与本 tab 查询 body 同构**。

---

## 5. 基准 body（页面抓包原文，2026-12-05 03:07 / 近 7 天 / RMB / 普通品视图 / 所有页总计）

```json
{
  "selectOptionsConditionList": [
    {"selectType":"platform","selectValue":[]},
    {"selectType":"userAccount","selectValue":[]},
    {"selectType":"site","selectValue":[]},
    {"selectType":"warehousePcName1","selectValue":[]},
    {"selectType":"warehousePcName3","selectValue":[]},
    {"selectType":"sellerResponsibleName","selectValue":[]},
    {"selectType":"productType","selectValue":[]},
    {"selectType":"warehouse","selectValue":[]},
    {"selectType":"warehouseVirtual","selectValue":[]}
  ],
  "timeCondition": {"timeType":"payTime","timeZone":"+8",
                    "startTime":"2026-11-28 00:00:00","endTime":"2026-12-04 23:59:59"},
  "inputOptionsConditionList": [{"inputType":"warehouseSku","inputValue":[]}],
  "currencyCode": "RMB",
  "sortField": "saleQty",
  "sortOrder": "desc",
  "pageTotalType": 1,
  "dimension": "",
  "pageNo": 1,
  "pageSize": 20
}
```

**与 SellerSKU 基准的 5 处差异**：① 下拉 9 项（SellerSKU 6 项）② 输入框默认 `warehouseSku`（SellerSKU `productSku`）③ 多了 `dimension` 字段 ④ 无 `viewType`（可选，非必传）⑤ 时间范围同为近 7 天。

---

## 6. 参数组装规则（核心，129 个真实请求逐个验证）

### 6.1 `selectOptionsConditionList` —— 9 个页面下拉 + 源码第 10 个

Yapi enum 列 9 项：`platform` / `userAccount` / `site` / `warehousePcName1`（一级品类）/ `warehousePcName3`（末级品类）/ `sellerResponsibleName`（销售负责人）/ `productType`（产品类型）/ `warehouse` / `warehouseVirtual`（仓库属性）。

**★ 源码还有第 10 个 `warehouseSkuOrg`（原始SKU），Yapi 未列**：映射为 `warehouse_sku_org IN (...) AND warehouse_sku NOT IN (...)`（双重条件）。

| selectType | 物理列 / 特殊处理 | 下拉源（hub optionType） | 实测（页面真实值） |
|---|---|---|---|
| `platform` | `platform IN` | `1`（17） | homedepot → 270 条 |
| `userAccount` | `user_account IN` | `2`（116，走 `userAccount/list`） | sumoMunchiesLlc → 146 条 |
| `site` | `site IN` | `3`（4） | US → 1453 条 |
| `warehousePcName1` | `warehouse_pc_name1 IN` | `7`（40，含 `ec_empty`） | 家电 → 1421 条 |
| `warehousePcName3` | `warehouse_pc_name3 IN` | `8`（84，含 `ec_empty`） | 风冷系列(右开门) → 565 条 |
| `sellerResponsibleName` | `seller_responsible_name IN` | `14`（68 人名）/ `5`（41 编码） | **本客户响应恒 `--`，用任何下拉值都 0 条**（§7 坑 6） |
| `productType` | 见 §6.9（**随 dimension 变语义**） | `productType`（3：0/1/2） | 见 §6.9 |
| `warehouse` | `CASE WHEN COALESCE(warehouse_code,'') IN ('ec_empty','') THEN '--' ELSE warehouse_code END IN` | `6`（75） | CA7-WYD → 30 条；`--` → 3 条 |
| `warehouseVirtual` | 同上占位归一到 `--` | `warehouseVirtual`（4） | 第三方 → 1494 条；`--` / `ec_empty` → 0 条 |
| `warehouseSkuOrg` ★ | 双重条件 | 无专用下拉 | 本客户 `warehouseSkuOrg=null`，用任何值 → 0 条 |

- 空 `selectValue: []` = 不过滤；**非法 `selectType` 静默忽略**（1499 条，200）。
- 多值走 `IN`（`platform` 双值 → 628 条）。
- 仓库两条件有 `ec_empty → '--'` 占位归一，与 SellerSKU 一致（非 A 业务结论）。

### 6.2 `inputOptionsConditionList` —— 5 个真实 inputType（★ Yapi 只列 4 个）

源码 `whereCondition` 实为 5 个：`productSku` / `warehouseSku` / `warehouseSkuOrg`（Yapi 漏）/ `productTitle` / `productStyle`。

| inputType | 物理列 | 单值（size=1） | 多值（size>1） | 实测 |
|---|---|---|---|---|
| `warehouseSku` | `warehouse_sku` | `upper(...) LIKE '%...%'` | `IN` | 完整值 → 41 条；片段 `CLF` → 741 条；双值 → 38 条 |
| `productSku` | `product_sku` | LIKE | IN | 30 / 22 条 |
| `productTitle` | `product_title` | LIKE | IN | 饮料柜 → 453 条；片段「饮料」→ 487 条 |
| `productStyle` | `pp_name_en` | LIKE | IN | `BS` → 0 条（本客户无该款式） |
| `warehouseSkuOrg` ★ | `warehouse_sku_org` | LIKE | IN | 41 条（与 warehouseSku 同值，因本客户两者一致） |

非法 `inputType`、空 `inputValue` 均 200 静默兜底（1499 条）。

### 6.3 `timeCondition` —— 5 个 timeType + timeZone

Yapi enum：`payTime` / `shipTime` / `auditTime` / `createTime` / `accountTime`，`required=[timeType,startTime,endTime,timeZone]`。实测：

| timeType | total |
|---|---|
| payTime | 1499（基准） |
| shipTime | 1497 |
| auditTime | 1492 |
| createTime | 1482 |
| accountTime | 1503 |
| 非法值 | 1475（**静默兜底**） |

时区：`+8`→1499、`+0`→1386、`-5`→1320、`+9`→1511；`缺 timeZone`→1499。**非法 timeType / 缺 timeZone 均不报错，但结果集静默变化**。

### 6.4 `currencyCode` —— 6 个币种

`RMB / USD / EUR / GBP / JPY / AUD` 全部 200；`XXX` 与空串也 200（静默兜底）。
**★ AUD 在本业务合法**（与 C 店铺 tab、SellerSKU tab 一致；与 A 库存罗盘业务相反，严禁套用 A 结论）。

### 6.5 `sortField` / `sortOrder` —— 直接拼 SQL，非法即业务 9999

- 源码 `orderSql`：`sortField=="estimatedGrossProfitRate"` 特殊映射到 `"estimatedGrossProfitRateBigDecimal"`；其余一律 `ORDER BY "${dto.sortField}" ${dto.sortOrder}, "saleQty" DESC, "warehouseSku"`。
- 合法 12 项全部 200：`saleQty` / `totalSaleAmount` / `totalCostAmount` / `totalExpenseAmount` / `estimatedGrossProfit` / `estimatedGrossProfitRate` / `warehouseSkuSaleAmount` / `warehouseSkuPurchaseCost` / `platformShipFee` / `warehouseSkuShippingFee` / `returnRate` / `warehouseSku`。
- `sortOrder`：`asc` / `desc` / `ASC` 都 200；`notExistOrder` → 9999。
- 缺 `sortField`+`sortOrder` → 200（走 `otherwise` 默认 `saleQty DESC`）。
- **非法 `sortField` → `eccang.error.code.9999`**，PostgreSQL 报 `column "NOT_A_COLUMN" does not exist`（§7 坑 1）。

### 6.6 `pageTotalType` —— ★ 只作用于 `queryTotal`，不作用于 `page`

| pageTotalType | `page` records | `queryTotal` saleQtyTotal | `queryTotal` totalSaleAmountTotal | 含义 |
|---|---|---|---|---|
| 0 | 恒 20 条 | **1184** | **3,823,990.043** | 当前页汇总 |
| 1 | 恒 20 条 | 7011 | 23,659,174.891 | 所有页汇总（页面默认） |
| 2 | 恒 20 条 | 7011 | 23,659,174.891 | 同 1 |
| 缺失 | 恒 20 条 | 7011 | 23,659,174.891 | 默认同 1 |

源码 `queryTotal` 在 `pageTotalType==0` 时给内层 `page_detail_sql` 加 `LIMIT #{pageSize} OFFSET #{pageNo}*#{pageSize}-#{pageSize}`。**补验实锤**：`pt=0` 的 1184 / 3,823,990.043 与 `page` 前 20 条逐项求和完全吻合。

### 6.7 `pageNo` / `pageSize`

`(2,20)`→20 条、`(1,50)`→50、`(1,5)`→5、`(1,100)`→100、`(0,20)`→20（退化成第 1 页）、`pageSize=0`→0 条。`total` 恒 1499。

### 6.8 ★ `dimension` —— 本 tab 独有，3 个合法值（页面只有 1 个开关）

| dimension | 页面开关 | 源码 `isNormalProduct` / `isNormalProductGroup` | 本客户实测 |
|---|---|---|---|
| `""`（默认） | 「普通品视图」**勾选** | `warehouse_sku AS "warehouseSku"`, `'0' AS "productType"`；GROUP BY `warehouse_sku` | total 1499，首行 55 字段，无 `warehouseSkuOrg` |
| `warehouseSkuUnNormal` | 「普通品视图」**取消** | `warehouse_sku_org AS "warehouseSku"`, `product_type AS "productType"`；GROUP BY `warehouse_sku_org, product_type` | total 1499（本客户全是普通产品，分组数巧合相同），首行字段同左 |
| `subSku` ★ | **页面无入口**，接口/源码支持 | `warehouse_sku_org AS "warehouseSkuOrg"`, `warehouse_sku AS "warehouseSku"`, `'0' AS "productType"`；GROUP BY `warehouse_sku_org, warehouse_sku, product_type` | total 1499，**首行 59 字段、多出 `warehouseSkuOrg` 与 `subSkuList`** → 证明真实生效 |
| `NOT_A_DIMENSION` / 缺失 / `null` | — | 走 `otherwise`（等价空串） | 全部 200、total 1499 |

**⚠️ 不能因为本客户三值 total 相同就判定 `dimension` 无效**：源码分支与 `subSku` 的列差异已实锤；换客户（有套装/同款/子SKU）时分组数必然不同。专家按自然语言组装时必须按客户意图正确设置，不能省略。

### 6.9 ★ `productType` × `dimension` 组合（源码 `AND 1=2` 坑，最隐蔽）

源码 `productType` 条件是 `choose` 三分支：

| dimension | `productType` 条件 | 实测 `['0']` | `['1']` | `['2']` | `['1','2']` |
|---|---|---|---|---|---|
| `""`（普通品视图） | `selectValue` 含 `'0'` → `AND 1=1`；否则 **`AND 1=2`** | 1499 | **0** | **0** | **0** |
| `warehouseSkuUnNormal` | `AND product_type IN (...)`（真实过滤） | 1499 | 0 | 0 | 0 |
| `subSku` | `AND 1=1`（完全忽略） | 1499 | 1499 | 1499 | 1499 |

**即：默认「普通品视图」下，客户说「只看同款产品/套装产品」（productType=1/2）会拿到 0 条且不报错**。正确做法是先切 `dimension=warehouseSkuUnNormal`（取消普通品视图）再筛产品类型；或明确告知客户该组合在当前视图下无意义。

### 6.10 `viewType` —— ★ Yapi 未列，但源码 `view_type` 片段存在且实测生效

| viewType | total | 说明 |
|---|---|---|
| 不传 / `[]` | 1499 | 基准 |
| `["platform"]` | 718 | 追加 GROUP BY 维度 |
| `["platform","userAccount"]` | 784 | 追加两维度 |
| `["NOT_A_COLUMN"]` | **9999** | PostgreSQL `column "n_o_t__a__c_o_l_u_m_n" does not exist`（值被驼峰转下划线后拼 SQL） |

源码 `view_type` 同时追加到 `GROUP BY` 与 `ORDER BY`，语义与 SellerSKU 的 `viewType` 类似（**可选**额外维度），与店铺 tab 的 `viewType`（**必传**的 11 维度字典）完全不同。

### 6.11 `managementCostEnabled` —— Yapi 未列，源码有分支

`true` / `false` 均 200、total 1499，响应列无变化（未发现差异，与 SellerSKU 的「恒返回管理费列」同类）。专家组装时可不传。

### 6.12 ★ Yapi `required` vs 实测（与店铺 tab 相反、与 SellerSKU 一致）

- `page` 的 `required` = `pageNo, pageSize, sortField, sortOrder, currencyCode, timeCondition`（6 项）
- `queryTotal` 的 `required` = 上述 6 项 + `pageTotalType`（7 项）
- **实测 13 组缺失全部 HTTP 200**，包括缺 `currencyCode`、缺 `sortField`、缺 `pageTotalType`、缺 `selectOptionsConditionList`、缺 `inputOptionsConditionList`、缺 `dimension`、`timeCondition` 内部缺 `timeType`/`endTime`。
- **但缺 `timeCondition` 或 `startTime` 会静默放宽**：total 1499 → **6315**（§7 坑 5）。`required` 声明保护不了数据正确性，专家必须自己补齐时间范围。

---

## 7. ★ 组装坑清单（129 用例 + 补验）

| # | 坑 | 现象 | 规避 |
|---|---|---|---|
| 1 | 非法 `sortField` / `sortOrder` | HTTP 200 但 `eccang.error.code.9999`，PostgreSQL `column ... does not exist` | 只用 §6.5 白名单字段；`sortOrder` 只用 `asc`/`desc` |
| 2 | 非法 `viewType` | 同上，列名被驼峰转下划线后拼 SQL | 只用真实字段名（如 `platform` / `userAccount`），不传最安全 |
| 3 | 默认视图下 `productType=1/2` | **0 条且不报错**（`AND 1=2`） | 先切 `dimension=warehouseSkuUnNormal` 再筛 |
| 4 | `dimension` 三值语义不同 | 换客户时分组数/列结构会变；`subSku` 多 4 列 | 按客户意图显式设置，勿默认省略 |
| 5 | **缺 `timeCondition` / `startTime`** | total 1499 → **6315**，静默放宽到全量、无任何报错 | 专家组装必须显式带完整 `timeCondition`（含 `startTime`） |
| 6 | `sellerResponsibleName` 本客户无有效值 | 页面响应恒 `--`，任何下拉值都 0 条 | 属「下拉合法但本客户无数据」，不要据此判定字段失效 |
| 7 | `warehouseVirtual` 占位 `--` / `ec_empty` | 本客户 0 条（数据无空值） | 用真实值「第三方」等 |
| 8 | `startTime > endTime` | 0 条（静默） | 组装时校验先后顺序 |
| 9 | 非法 `selectType` / `inputType` / `timeType` / `currencyCode` | 200 静默兜底/忽略 | 不要依赖接口报错来校验参数 |
| 10 | `pageTotalType` 误用到 `page` | `page` 的 records 恒 20 不受影响 | 只在调 `queryTotal` 时按「所有页/当前页」设置 1/0 |

---

## 8. 与页面 / Yapi / 源码 多方对比结论

**页面 ↔ 接口逐项吻合**（2026-12-05 03:07 抓包）：共 1499 条；第一行 `CLF-BS24R-23US / 饮料柜 / 家电 / 风冷系列(右开门) / sumoMunchiesLlc / homedepot / US / 161 / ¥533,758.958 / ¥282,562.800 / ¥0 / ¥251,196.158 / 47.062%` 与 `page.records[0]` 完全一致。`queryTotal` 返回 **37 个 `*Total` 字段**：`saleQtyTotal=7011`、`totalSaleAmountTotal=23,659,174.891`、`totalCostAmountTotal=10,452,895.152`、`totalExpenseAmountTotal=3,666,014.946`、`estimatedGrossProfitTotal=9,540,264.794`、`estimatedGrossProfitRateTotal=40.324%`。

**★ 全业务汇总交叉印证**：`estimatedGrossProfitTotal=9,540,264.794` 与**店铺 tab 汇总卡片、SellerSKU tab `queryTotal` 完全一致**（同一客户、同一近 7 天时间段的全量毛利），三份手册可互相校验。

**Yapi 与生产实际不符（共 5 处，组装时以实测/源码为准）**：

1. **`queryTotal` 的 `res_body` 写错**：Yapi 声明为 `records/total/pageSize/pageNo`（39 字段数组），**生产实际返回 37 个 `*Total` 平铺字段**（无 records）。
2. **`selectType` 漏 `warehouseSkuOrg`**（源码第 10 项）。
3. **`inputType` 漏 `warehouseSkuOrg`**（源码第 5 项）。
4. **漏列 `viewType`**、**漏列 `managementCostEnabled`**（源码 `view_type` / `<if test="dto.managementCostEnabled">` 均存在）。
5. `required` 6/7 项实测全可缺且 200（保护不了数据正确性，见 §6.12）。

**源码固定过滤**（`WarehouseSkuMapper.xml whereCondition`，仅作口径理解）：`company_code`、`refrence_no_platform != 'ec_empty'`、`data_flag IN ('0','1','2')`（`'0'` 还需 `order_sell_status IN ('2'..'7')`）、`give_up != 2`、店铺权限 `EXISTS`。主表 `xpj_ads_order_and_rma_warehouse_sku_detail`（导出 `downloadType=1` 时切 `foreign_` 前缀表）。

---

## 9. 与「店铺 tab」「SellerSKU tab」差异对照（同一业务内，非跨业务）

| 维度 | 店铺 tab | SellerSKU tab | **仓库SKU tab** |
|---|---|---|---|
| 页面形态 | 图表概览页（3 卡片 + 3 分布图 + 更多分析） | 列表页 | 列表页 |
| 业务接口 | `queryOverview` / `queryDetail` / `queryDynamicField`(Yapi 未收录) / `queryMoreAnalysis` | `page` + `queryTotal` | `page` + `queryTotal` |
| 下拉项 | 平台/店铺/仓库/币种/时区/时间类型/日期/仓库SKU 输入 | **6** 项 | **9** 项（+一级/末级品类、销售负责人、产品类型） |
| 输入框类型 | — | 4 项（`productSku` 等） | **5** 项（+`warehouseSkuOrg`） |
| `dimension` | **3 值** `userAccount`/`platform`/`warehouseCode`（维度切换） | 无此字段 | **3 值** `""`/`warehouseSkuUnNormal`/`subSku`（**完全不同的语义**：普通品视图开关） |
| `viewType` | **必传** 11 维度字典（缺/空/非法 → 500） | 可选额外 GROUP BY 维度（非法 → 9999） | 可选额外 GROUP BY 维度（Yapi 漏列，非法 → 9999） |
| `indexFields` | 29 指标（来自 `queryDynamicField`） | 无 | 无 |
| 缺 `currencyCode` | **500** | 200 静默 | 200 静默 |
| Yapi `required` | 漏列 `viewType`（实测必传） | 7 项实测全可缺 | 6/7 项实测全可缺 |
| 非法字段 | 500 | 9999（拼 SQL） | 9999（拼 SQL） |
| `pageTotalType` | `1`=所有页 / `0`=当前页（影响 records 条数 44/20） | **只作用于 `queryTotal`**（0=948,156 / 1=9,540,264） | **只作用于 `queryTotal`**（0=1,184 销量 / 1=7,011 销量） |
| 缺时间条件 | — | total 1940 → **8466**（静默放宽） | total 1499 → **6315**（静默放宽） |
| AUD 币种 | 合法 | 合法 | 合法（**与 A 库存罗盘业务相反**） |
| 共 N 条 | — | 1940 | **1499** |
| 导出 `exportType` | `USER_ACCOUNT*` 4 项 | `SELLER_SKU` | **`WAREHOUSE_SKU`** |

**给专家的核心提示**：三个 tab 虽然同属 C 业务、共用 `SearchConditionDto` 骨架，但「同名字段不同语义」极多（`dimension`、`viewType`、`pageTotalType`、`required` 严格度）。**禁止用一套通用校验去组装三个 tab**，必须按 tab 分别套用对应手册。

---

## 10. 导出链路（源码确认；已完成端到端实测）

- 入口：`POST /hub/export/export/executeExport`（两层 `/export`，与 A 业务链路同构但 `exportType` 完全不同），→ 返回下载中心任务 ID → 下载中心 `fileOssUrl` → 纯净 GET OSS 链接。
- 本 tab：`exportType=WAREHOUSE_SKU`，`MppExportTypeEnum.WAREHOUSE_SKU` 四元组 `("多平台利润","仓库SKU","多平台利润_仓库SKU","仓库SKU")`，OSS 前缀 `多平台利润/仓库SKU`。
- Handler `WarehouseSkuExportHandler`：`SearchConditionDto` 作为导出条件（与本手册 §5 body 同构）、动态列（线下费用分项 `CustomFeeItemMappingEnum`）、异步 `setAsync(true)`。
- 导出与下载中心链路见 `export-contract.md`（15 项已全量端到端实测）。

---

## 11. 契约边界

- 导出端到端链路 `/hub/export` → 下载中心 `fileOssUrl` → OSS 已于生产 15/15 实测成功（见 `export-contract.md`）。
- 未点自定义列「确 定」保存配置（不改客户生产配置）。
- 其余 4 个 tab（运营负责人 / 订单统计 / RMA 退款 / RMA 重发 / RMA 退件，按页面清单顺序）逐个验证。
- Hologres 库表实读（仅作字段字典/口径补充，运行时禁 SQL）。
- **三个 tab 的「跨业务易错点」在生成专家时需合并成一张路由+组装决策表**（已汇总为路由 + 组装决策表）。
- 本契约仅描述仓库SKU tab 的接口与参数规则，运行时以 SKILL.md 为准。

---

## 12. 隔离与安全复核

- 本文件及 `mpprofit-*` 验证档案（不随专家包分发） 全部 `mpprofit-*` 前缀，**零 `gic-*` 交叉**；未引用任何 A 库存罗盘的接口/字段/token/表。
- 凭据：C 专用持久文件读取，明文未写入本文件、验证 JSON、日志或任何专家包。
- 运行时禁 SQL 红线不变；本文件引用的 `WarehouseSkuMapper.xml` SQL **仅用于理解字段映射与口径**。
- 未在客户生产环境创建导出任务、未改动自定义列配置；临时脚本与浏览器会话已清理。

---

## 13. ★ 补记：点击具体数据 → 详情（前期遗漏）

> 用户指出「SellerSKU / 仓库SKU / 运营负责人都有点击具体数据的详情」，并明确「**点击 sellersku 就是详情啊，具体一个 sellersku**」。
> 订单统计 tab 回补实测确认**本 tab 的详情是纯前端抽屉、零网络请求**，抓包看不到 —— 属真实遗漏，现补记。

| 项 | 实测结论 |
|---|---|
| 点击对象 | **第一列产品格里的仓库SKU 值**（固定左列第 2 个表体 `.sku_copy .text-content`，树形节点 `col--tree-node` 内），如 `CLF-BS24R-23US` |
| 抽屉标题 | **产品利润**（注意与 SellerSKU 的「商品利润」不同） |
| 网络请求 | **0 个**（`bsk network` 日志确认点击前后无新增请求） |
| 数据来源 | `/mpp/api/warehouse-sku/page` 响应 `records` 对应行，纯前端渲染 |
| 抽屉结构 | 产品信息（产品名称 / 仓库SKU / 末级品类）→ 利润明细（日期范围 `2026-11-28 至 2026-12-04 付款的`）→ `预估毛利 = 总销售额 − 总成本 − 总费用` → 预估毛利率 → 总销售额 / 总成本 / 总费用逐项展开（含「+订单出库成本 −退货入库成本」两列） |
| 实测样例 | `CLF-BS24R-23US`；产品名称 饮料柜；末级品类 风冷系列(右开门)；预估毛利 **¥251,196.158** / **47.062%**；总销售额 ¥533,758.958；采购成本 ¥250,055.520 —— 与列表首行逐项吻合 |

**易错点**：
1. 详情入口是**第一列产品格里的仓库SKU 值**，不是「普通品视图」开关、也不是第二列以后的普通文本；`sku_copy` 带复制图标的 section 内文本才是链接。
2. 该详情**不发任何接口**，不要编造详情端点；专家直接从列表 `records` 取对应行渲染即可。
3. 本 tab 抽屉标题是「**产品利润**」，SellerSKU 是「商品利润」、运营负责人是「负责人利润」，不要混用。
4. 只有**订单统计 tab** 的「详情」才发请求（`POST /mpp/api/order-statistic/detail`，见 `mpprofit-api-contract-orderstatistic.md` §4.1）。
5. 本节不改变 §9 三 tab 差异对照中的任何组装校验结论。

> 四 tab 完整对照见 `mpprofit-api-contract-orderstatistic.md` §7。
