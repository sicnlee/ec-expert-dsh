# C 多平台利润：接口契约与参数组装手册 · 运营负责人 tab

> 【专家包内契约】本文为「多平台利润专家团」运行时参考契约，由生产页面逐条件实测整理；导出能力以 `export-contract.md` 与 SKILL.md 为准（已 15/15 端到端实测）。


> ## ⚠️ 业务隔离声明（最高优先级）
> - 本文件只记录 **C 多平台利润（`ec-saas-mpp`, Yapi project/1134）的运营负责人 tab** 自身的页面功能、接口、查询条件、字段、口径、导出。
> - **严禁**把本文件内容写进 `gic-*.md`（A 库存罗盘专家），**严禁**把 `gic-*.md` 的任何结论/接口/字段/token/表套用到本业务。
> - 本文件与 `mpprofit-api-contract.md`（店铺 tab）、`mpprofit-api-contract-sellersku.md`（SellerSKU tab）、`mpprofit-api-contract-warehousesku.md`（仓库SKU tab）是**同一业务内不同 tab**，差异已在 §10 逐项对照；四者都不得与 A 业务结论混用。
> - 运行时数据来源红线不变：**专家禁 SQL，只走接口**；Hologres / 源码 SQL 仅作字段与口径理解，不是查数通道。
> - token/凭据：全团统一持久文件 `~/.dsh/yecai-center/yecai-runtime-token.local`，明文不进任何档案/专家包；本文件全文脱敏。

---

## 1. 验证范围

沿用店铺 / SellerSKU / 仓库SKU 三个 tab 完全相同的方式：

1. 复核 Yapi project/1134 中运营负责人的 2 个接口字段级定义（`req_body_other` 嵌套枚举、`required`、`res_body` 全字段），接口 id `124951` / `124975`。
2. 精读运营负责人专属源码：`OperationsManagerController` / `OperationsManagerAPIServiceImpl` / `OperationsManagerServiceImpl` / `OperationsManagerMapper.xml`（521 行）/ `OperationsManagerVo` / `OperationsManagerStatisticsVo` / `OperationsManagerExportHandler` / `AutoFillFieldsAspect` / `MppPageTypeEnum` / `MppExportTypeEnum` / `SelectOptionsEnum` / `SearchConditionDto`。
3. `browser-skill` 打开生产页面，注入 fetch/XHR 抓包 hook（主窗口 + iframe），切到「运营负责人」tab；抓到**初始化 6 个请求**（含 `pageKey=operationsManager` 的自定义列配置）、**搜 索 2 个**、**当前页总计 1 个**、**排序 2 个**；确认「运营负责人下拉 / 添加过滤条件 / 自定义列」纯前端不发请求。
4. **125 个真实请求**逐接口逐条件验证（6 selectType + 5 时间类型 + 4 时区 + 6 币种 + 8 viewType 单值 + 组合/驼峰 + 17 sortField + 5 sortOrder + 3 pageTotalType×双接口 + 7 分页 + 9 必传缺失 + 7 边界 + 9 额外字段 + 3 交叉印证），与 Yapi 定义、页面展示、源码 SQL 多方对比。
5. 补验 4 组：sortField 下划线物理列名 13 值、币种字典与换算、`queryTotal` 侧 required 7 项缺失与 viewType/非法值、Yapi `res_body` 字段精确比对。
6. 沉淀本手册 + 验证档案（不随专家包分发）（125 用例验证；档案不随专家包分发）。

导出能力已完成端到端实测（15/15 成功，见 `export-contract.md`）。专家不修改页面自定义列配置；Hologres 仅作字段字典/口径补充，不作运行时查数通道。

---

## 2. 请求入口与鉴权（生产实读）

- 生产完整路径：`https://datacenter.eccang.com/mpp/api/<Yapi path>`（Yapi basepath `/mpp/api`，生产网关实读坐实）。
- 请求头：`x-access-token` + `x-project-token-v2`（值相同，用户 SSO JWT）、`Content-Type: application/json`；凭据从包外本地文件读取，全部 125 请求 HTTP 200，token 有效。
- 本 tab 两个业务接口：`POST /mpp/api/operations-manager/page`、`POST /mpp/api/operations-manager/queryTotal`；**两者共用同一份 body**（页面抓包逐字节一致），仅 `queryTotal` 读取 `pageTotalType`。
- Yapi 项目：`http://api.tool.ecgtool.com/project/1134/interface/api`，本 tab 接口 id `124951`（page）/ `124975`（queryTotal）。

---

## 3. 运营负责人 tab 功能地图（页面实读）

**列表页**（不是图表概览页）。6 个 tab：店铺 / SellerSKU / 仓库SKU / **运营负责人** / 订单统计 / RMA。

| 区域 | 元素 |
|---|---|
| 顶部筛选 | 「添加过滤条件」+ 平台 / 店铺 / 仓库 / 站点（4 个多选下拉）、币种 `RMB`、时区 `UTC +8(中国)`、时间类型 `付款时间`、起止日期 `2026-11-28 ~ 2026-12-04`、**运营负责人**（多选下拉，41 个人员） |
| 按钮 | 「搜 索」「重 置」「**设置负责人**」「erp information」「erp download」（下载）、「自定义列」 |
| 表格列（35 列） | **运营负责人**（首列）/ 店铺 / 店铺英文名 / 平台 / 站点 / 销量 / 币种 / 总销售额 / 总成本 / 线下费用汇总 / 总费用 / 预估毛利 / 预估毛利率 / 商品销售额 / 商品退款 / 采购成本…采购税费-退货 / 头程运费…头程税费-退货 / 平台运费 / 支付手续费 / 平台手续费 / FBA费用 / 平台补贴费 / 税费 / 包材费用 / 派送运费 / 其他费用 |
| 底部 | 「所有页总计」（可切「当前页总计」）、**共 489 条**、20 条/页、**25 页**、跳至页 |
| 排序列 | 表头带升降序图标（销量 / 总销售额 / 总成本 / 总费用 / 预估毛利 / 预估毛利率 等） |

页面第一行实读：`刘彬 / US-AZ-CaLefort-悦高 / Calefort_US_US / amazon / US / 219 / RMB / ¥819,465.983 / ¥376,442.042 / ¥204,518.878 / ¥238,505.063 / 29.105%`。

**与前三 tab 的页面差异**：① **没有**「输入框类型下拉 + 输入框」（SellerSKU / 仓库SKU 都有）；② **没有**「普通品视图」开关（仓库SKU 独有）；③ 多了「**设置负责人**」按钮（外链，见 §4）；④ 首列是「运营负责人」而非「产品」。

---

## 4. 运营负责人 tab 接口清单（全部）

| # | 接口 | 来源 | 触发时机 / body | 验证状态 |
|---|---|---|---|---|
| 1 | `POST /mpp/api/operations-manager/page` | Yapi `124951` | 列表，基准 body | ✅ 125 用例主接口 |
| 2 | `POST /mpp/api/operations-manager/queryTotal` | Yapi `124975` | 所有页/当前页汇总，**与 page 共用同一 body** | ✅ 已验证 |
| 3 | `POST /mpp/api/custom-fee-item/list` | **★ Yapi 未收录**（18 接口里没有） | tab 初始化，`body={}`，本客户 `data:[]` | ✅ 实抓 |
| 4 | `POST /hub/api/common/select/list` | hub 公共 | 初始化，`body={}`，返回 22 组 optionType | ✅ 实抓 |
| 5 | `POST /hub/api/common/userAccount/list` | hub 公共 | 初始化，`body={"selectOptionsConditionList":[{"selectType":"platform","selectValue":[]}]}`，116 个店铺 | ✅ 实抓 |
| 6 | `POST /hub/api/page-columns/getConfig` | hub 公共 | 初始化，`body={"pageKey":"operationsManager"}`，本客户返回 `pageKey/pageValue/sortValue` 全 null | ✅ 实抓（与源码 `MppPageTypeEnum.OPERATIONS_MANAGER.pageKey` 一致） |
| 7 | `POST /hub/export/export/executeExport` | 源码确认 | 下载，`exportType=OPERATIONS_MANAGER` | ⛔ **已完成端到端实测** |
| 8 | pageColumnsConfig 保存 | 源码 `Urls.PageColumnsConfig` 仅定义 `GET_CONFIG` | 点自定义列「确 定」才保存 | ⛔ 已完成端到端实测、未改动生产配置 |

**切 tab 初始化实测 6 个请求**（顺序）：`select/list` → `userAccount/list` → `custom-fee-item/list` → `page-columns/getConfig` → `operations-manager/page` → `operations-manager/queryTotal`。

**★「设置负责人」不是 mpp 接口**：点击后跳转到 `/amazon#/set/listing_set`（ERP Amazon Listing 权限模块），产生一批 `app-amz.eccang.com` / `home.eccang.com/sso` 请求。这些属于**其他业务域**，按业务隔离铁律**不计入**本 tab 接口清单、不写入本手册，仅在此注明是跨业务外链入口。

导出链路（源码 `OperationsManagerExportHandler`）：`getExportType()=OPERATIONS_MANAGER`、`super(OperationsManagerVo.class, SearchConditionDto.class)`、`setDynamic(true)` + `setBatch(true)` + `setUseModel(true)` + `setAsync(true)`（线下费用分项动态列，默认批 3000）、OSS 前缀 `多平台利润/运营负责人`、文件名前缀 `多平台利润_运营负责人`；`buildSearchCondition` 里 `viewType` 也会 `humpToUnderline`。**导出条件 DTO 与本 tab 查询 body 同构**。

---

## 5. 基准 body（页面抓包原文，2026-12-05 03:22 / 近 7 天 / RMB / 所有页总计）

```json
{
  "selectOptionsConditionList": [
    {"selectType":"platform","selectValue":[]},
    {"selectType":"userAccount","selectValue":[]},
    {"selectType":"site","selectValue":[]},
    {"selectType":"operationManager","selectValue":[]},
    {"selectType":"warehouse","selectValue":[]},
    {"selectType":"warehouseVirtual","selectValue":[]}
  ],
  "currencyCode": "RMB",
  "timeCondition": {"timeType":"payTime","timeZone":"+8",
                    "startTime":"2026-11-28 00:00:00","endTime":"2026-12-04 23:59:59"},
  "sortField": "saleQty",
  "sortOrder": "desc",
  "pageTotalType": 1,
  "pageNo": 1,
  "pageSize": 20
}
```

**★ 页面基准 body 完全没有 `viewType`** —— 而 Yapi 把它列为 `page` 的 8 个 `required` 之一、还注明「`product_sku_user_name`（运营负责人，一定要传）」。这是本 tab 最大的 Yapi / 页面 / 源码不一致点，机制见 §7.4。

与 SellerSKU 基准的 4 处差异：① 下拉 6 项（SellerSKU 6 项但种类不同，多 `operationManager` / `warehouseVirtual`、少 `warehousePcName1/3` / `sellerResponsibleName` / `productType`）；② **无 `inputOptionsConditionList`**；③ **无 `viewType`**；④ 时间范围同为近 7 天。

---

## 6. 参数组装规则（核心，125 个真实请求逐个验证）

### 6.1 `selectOptionsConditionList` —— 6 个 selectType（Yapi 只列 4 个）

| selectType | 物理列 / 特殊处理 | 下拉源（hub optionType） | 实测（页面真实值 → total） |
|---|---|---|---|
| `platform` | `platform IN` | `1`（17） | `amazon`→106、`homedepot`→74、两值→180 |
| `userAccount` | `user_account IN` | `2`（116，走 `userAccount/list`） | `Calefort_US_US`→35、`sumoMunchiesLlc`→39、两值→74 |
| `site` | `site IN` | `3`（4） | `US`→471、`CA`→18、两值→489 |
| **`operationManager`** | **`product_sku_user_code IN`** | **`5`（41 人）** | `LY246`(曹芊芊)→14、`IBYPPHOX`(刘彬)→11、`F2CC0C8B`(陈浩然)→17、两值→25 |
| `warehouse` | `CASE WHEN COALESCE(warehouse_code,'') IN ('ec_empty','') THEN '--' ELSE warehouse_code END IN` | `6`（75） | `Calefort_US_US`→1、`--`→3、`CGNZCK`→0（本客户无数据） |
| `warehouseVirtual` | 同上归一到 `--` | `warehouseVirtual`（4：自营/第三方/平台仓…） | `第三方`→484、`自营`→3、两值→487 |

- **★ Yapi `selectOptionsConditionList` 描述只列 4 个**（platform / userAccount / site / operationManager），**漏 `warehouse` / `warehouseVirtual`**，但页面基准与 `OperationsManagerMapper.xml` 都支持，实测生效。
- **★ `operationManager` 传的是 `optionValue`（ERP 用户编码，如 `LY246`），不是显示姓名**；页面选「曹芊芊」抓包即 `["LY246"]`。
- 非法 `selectType`（如 `productSku`）、空 `selectValue`、未列入源码的 `selectType` 均被**静默忽略**（total 恒 489）。

### 6.2 `timeCondition` —— 5 个 timeType + 时区

| timeType | 物理列 | 实测 total |
|---|---|---|
| `payTime` | `date_paid_platform_bj_timezone` | 489 |
| `shipTime` | `date_warehouse_shipping` | 483 |
| `auditTime` | `date_release` | 486 |
| `createTime` | `date_create` | 487 |
| `accountTime` | `date_accounting` | 489 |
| 非法 / 缺失 | `otherwise` → `date_paid_platform`（非 bj 时区） | 487（静默兜底） |

- `timeZone`：`+8`→489、`+0`→463、`-5`→453、`+9`→490；**`IllegalZone` → HTTP 200 但 `9999`**（`Integer.parseInt` 抛 `For input string`）。
- 缺 `timeZone` → 489（`getTimeZoneOffsetChar` 判空返回 null，不报错）。
- **★ 静默放宽（最危险）**：缺 `timeCondition` / 缺 `startTime` / `startTime=""` → `page` total **489 → 1132**、`queryTotal` `saleQtyTotal` **6936 → 69904**、`totalSaleAmountTotal` **23,659,174.891 → 266,295,140.485**、`estimatedGrossProfitTotal` **9,540,264.794 → 110,971,894.06**，且**全部 HTTP 200 无报错**。缺 `endTime` 不变（489）。

### 6.3 `currencyCode` —— 6 币种，非法静默兜底

| 币种 | 首行 `totalSaleAmount` | 符号 |
|---|---|---|
| RMB | 819,465.983 | ¥ |
| USD | 118,730.110 | ＄ |
| EUR | 108,801.276 | € |
| GBP | 95,238.369 | ￡ |
| JPY | 18,752,640.146 | JPY¥ |
| **AUD** | **176,983.420** | **A$** |

- `optionType=4` 恰 6 项；**AUD 合法**（与 C 业务店铺 / SellerSKU / 仓库SKU 一致；**与 A 库存罗盘业务「AUD 不可用」相反，严禁套用**）。
- **★ 非法 / 空串 / 缺失 `currencyCode` → HTTP 200，静默按 USD 汇率换算**（首行仍 118,730.110），`orderCurrency` 原样回显非法值、`orderCurrencySymbol` 为空；`queryTotal` 缺 `currencyCode` 时汇总变 3,463,732.321。与店铺 tab「缺 currencyCode → 500」完全不同。
- 机制：`SearchConditionDto.getCurrencyField()` 由 `CurrencyFieldEnum.getFieldByCode(currencyCode)` 派生，Mapper `currencySql` 拼 `* ${dto.currencyField}`；`queryTotal` 的 `orderCurrencySymbol` 由 `APIServiceImpl` 用同一枚举回填。

### 6.4 `viewType` —— 本 tab 最大差异（页面不传 / Yapi 说必传 / 切面自动填）

**三层机制（源码 + 实测闭环）**：

1. `OperationsManagerController` 两个方法都标注 `@AutoFillFields(targetClass=OperationsManagerVo.class, pageKey="operationsManager")`。
2. `AutoFillFieldsAspect`：当 `viewType` 为空时，扫描 VO 上 8 个 `@FieldType(DIMENSION)` 字段并 `camelToSnakeCase` 后自动填入 → `product_sku_user_name` / `platform_user_name` / `user_account` / `platform` / `site` / `warehouse_code` / `warehouse_name` / `warehouse_virtual`；同时把指标字段填进 `indexFields`（本 tab SQL 不用）。
3. `OperationsManagerServiceImpl.transViewType`：再 `camelToSnakeCase`，并按 `DIMENSION_MAP={"warehouse_name"→"warehouse_code"}` 自动补关联列；Mapper `view_type` 片段 `,${value}` **直拼物理列名**到 SELECT 与 GROUP BY。

**实测分组（total）**：

| viewType | total | viewType | total |
|---|---|---|---|
| 不传（页面默认 / 切面填 8 维） | 489 | `warehouse_code` | 302 |
| `product_sku_user_name`（运营负责人） | 38 | `warehouse_name`（自动补 `warehouse_code`） | 302 |
| `platform_user_name` / `user_account` | 112 | `warehouse_virtual` | 42 |
| `platform` | 62 | 全 8 维 / `[]` 空数组 | 489 |
| `site` | 47 | 组合 `[product_sku_user_name, platform]` | 62 |

**关键结论**：

- **驼峰与下划线两种写法实测等价**（`productSkuUserName` 与 `product_sku_user_name` 都 38；`warehouseName` / `warehouseCode` 与下划线都 302）——导出侧 `buildSearchCondition` 也做 `humpToUnderline`。
- 传单个维度 = **收窄分组**，total 变小；不传 / 空数组 = 切面填 8 维 = 最细分组（489）。
- **`queryTotal` 汇总数值不受 viewType 影响**（SUM 聚合与分组无关，恒 6936 / 23,659,174.891 / 9,540,264.794），但**非法 viewType 仍会 9999**（SQL 报错）。
- **非法 `viewType`（如 `notExistColumn`）→ HTTP 200 但 `9999`**，PG `column "not_exist_column" does not exist`（`${value}` 直拼，无白名单）。
- **★ 契约结论**：专家组装本 tab 请求时 **`viewType` 应省略**（与页面一致）；若需要按运营负责人/店铺/平台等维度收窄，再显式传对应值，且**不要照抄 Yapi「一定要传」**。

### 6.5 `sortField` / `sortOrder` —— 本 tab 最隐蔽的 9999 坑

`orderSql` 为 `ORDER BY "${dto.sortField}" ${dto.sortOrder}, product_sku_user_code<view_type>`（字段名直拼、**双引号包裹、大小写敏感**）。因此**合法值必须是 `page_detail_sql` 里 `AS "别名"` 的名字，或 `view_type` 拼出的下划线物理列名**；VO 上的驼峰维度字段名不是 SQL 列名。

| 类别 | 值 | 结果 |
|---|---|---|
| ✅ 数值/别名 | `saleQty` / `totalSaleAmount` / `totalCostAmount` / `totalExpenseAmount` / `estimatedGrossProfit` / `estimatedGrossProfitRate`（特殊映射 `estimatedGrossProfitRateBigDecimal`）/ `estimatedGrossProfitRateBigDecimal` / `productSkuUserCode` / `orderCurrency` / `warehouseSkuSaleAmount` / **`mFeeTotal`（大写 F）** | 200 |
| ✅ 下划线物理列 | `product_sku_user_name` / `platform_user_name` / `user_account` / `warehouse_name` / `warehouse_code` / `warehouse_virtual` / `platform` / `site` | 200 |
| ❌ 驼峰维度 / 错误大小写 | `productSkuUserName` / `platformUserName` / `userAccount` / `warehouseName` / `warehouseCode` / `warehouseVirtual` / **`mfeeTotal`** / `m_fee_total` / `totalSaleAmountTotal` / `notExistColumn` | **9999** `PG column "xxx" does not exist` |
| `sortOrder` | `asc` / `desc` / `ASC` / `""`（空串，等价 ASC） | 200 |
| `sortOrder` 非法 | `notExistOrder` | **9999** `MybatisPlusException: Error SQL` |

- 组合验证：`viewType=["product_sku_user_name"]` + `sortField="product_sku_user_name"` → 200（该列被拼进 SQL 后排序合法）。
- **★ 与前三 tab 对比**：SellerSKU / 仓库SKU 只有「非法字段」才 9999；本 tab **连看似合法的 VO 驼峰字段名都会 9999**，因为维度列是 `${value}` 拼进 SQL 的**下划线物理列**，别名与 VO 字段名不一致。这是本 tab 组装第一大坑。
- `sortFiled`（错误拼写）被静默忽略，等价未传（走 `saleQty DESC` 默认）。

### 6.6 `pageTotalType` / 分页

- **`page` 完全不读 `pageTotalType`**：records 恒 `pageSize` 条、total 恒 489（0/1/2/缺失都一样）。
- **`queryTotal` 才读**：

| pageTotalType | saleQtyTotal | totalSaleAmountTotal | estimatedGrossProfitTotal | 毛利率 |
|---|---|---|---|---|
| `0`（当前页） | 2,292 | 7,655,451.476 | 3,170,939.348 | 41.421% |
| `1` / `2` / 缺失（所有页） | 6,936 | 23,659,174.891 | 9,540,264.794 | 40.324% |

- 分页：`pageNo=2/3`、`pageSize=10/50/100` 均 200；`pageNo=0` 仍返回 20 条；**`pageSize=0` 返回 0 条**（不报错）。

### 6.7 Yapi `required` 全部形同虚设

| 接口 | Yapi required | 实测 |
|---|---|---|
| `page` | `pageSize`, `pageNo`, `pageTotalType`, `sortOrder`, `sortField`, `currencyCode`, `timeCondition`, **`viewType`** | **8 项逐一缺失全部 HTTP 200**；缺 `viewType` 就是页面默认值（489）；缺 `timeCondition` 静默放宽到 1132 |
| `queryTotal` | `currencyCode`, `timeCondition`, `sortField`, `sortOrder`, `pageTotalType`, `pageNo`, `pageSize` | **7 项逐一缺失全部 HTTP 200**；缺 `currencyCode` 汇总变 USD 口径 3,463,732.321、缺 `timeCondition` 放宽到 266,295,140.485；其余 5 项数值不变 |

### 6.8 其它顶层字段（源码存在但本 tab 不生效）

| 字段 | 结果 |
|---|---|
| `managementCostEnabled` true/false | 均 200、total 不变（本 tab Mapper 无 `<if test="dto.managementCostEnabled">` 分支，与仓库SKU 不同） |
| `forecastFirstCarrierFreightEnabled` true/false | 均 200、total 不变 |
| `inputOptionsConditionList` | 本 tab `whereCondition` **完全未处理**，传任何值被忽略（total 489）——与 SellerSKU / 仓库SKU 的 4 个 inputType 不同 |
| `dimension` | 本 tab `whereCondition` 未处理，传入被忽略 |
| `exactInputMatch` / `sortFiled` | 无影响 |

---

## 7. 响应字段与 Yapi 差异（字段级比对）

### 7.1 `page` 响应（Yapi 声明 41 字段，生产实际 **46** 字段）

- Yapi 独有：**无**（41 个声明字段全部出现）。
- 生产多 5 个：**`warehouseCode` / `warehouseName` / `warehouseVirtual`**（3 个维度列，正是切面自动填 8 维带出来的）+ **`forecastWarehouseSkuFirstCarrierFreight` / `forecastWarehouseSkuFirstTariffFee`**（预估头程运费/税费）。
- 首行还含 `mfeeItemMap` / `mfeeItemNameMap`（线下费用分项 Map，本客户为空）、`orderCurrencySymbol`、`estimatedGrossProfitRateBigDecimal` 等派生字段。

### 7.2 `queryTotal` 响应（Yapi 声明 35 字段，生产实际 **37** 个平铺 `*Total` 字段）

| 差异 | 说明 |
|---|---|
| Yapi 独有 | **`mfeeItemMap`**（实际字段名是 **`mfeeItemMapTotal`**） |
| 生产多 3 个 | `forecastWarehouseSkuFirstCarrierFreightTotal` / `forecastWarehouseSkuFirstTariffFeeTotal` / `mfeeItemMapTotal` |
| 类型不准 | Yapi 把 `warehouseSkuManagementCostTotal` / `warehouseSkuManagementReturnCostTotal` 标 `type:null`，生产实际返回数值 `0.000` |
| 结构 | **平铺字段，不是 `records` 数组**（与仓库SKU tab 的 Yapi 写错不同，本 tab Yapi 结构是对的） |

`returnQtyTotal` 生产恒 `null`（Mapper `queryTotal` 未计算退货量，VO 保留字段）。

---

## 8. 数值互校（页面 / 接口 / 前 20 条 / 跨 tab）

| 校验项 | 页面 | 接口 | 结论 |
|---|---|---|---|
| 共 N 条 | 489 | `page.total=489` | ✅ |
| 首行 | 刘彬 / 219 / ¥819,465.983 / ¥376,442.042 / ¥238,505.063 / 29.105% | 同值 | ✅ |
| 所有页总计 | 销量 6,936 / 总销售额 ¥23,659,174.891 / 总成本 ¥10,452,895.152 / 总费用 ¥3,666,014.946 / 预估毛利 ¥9,540,264.794 / 40.324% | `queryTotal` 同值 | ✅ |
| 当前页总计 | 切「当前页总计」 | `pageTotalType=0` → 2,292 / 7,655,451.476 / 3,170,939.348 | ✅ 与 `page` 前 20 条逐项求和吻合（金额差 0.001 属 ROUND 8 位舍入） |
| **跨 tab 全业务毛利** | — | **9,540,264.794** | ✅ 与店铺 tab 汇总卡片、SellerSKU `queryTotal`、仓库SKU `queryTotal` **四个 tab 完全一致** |

**注意**：本 tab `saleQtyTotal=6936`，与仓库SKU tab 的 `7011` 不同（分组维度不同导致销量汇总口径差异）；金额类汇总四 tab 一致。

---

## 9. 业务错误 `9999`（HTTP 全 200）

125 个主用例中 **11 个** `eccang.error.code.9999`，补验另 4 个，共 4 类：

| 触发 | 完整错误特征 |
|---|---|
| `timeZone=IllegalZone` | `系统异常:For input string: "IllegalZone"` |
| `viewType=[notExistColumn]` | `PG column "not_exist_column" does not exist`（`${value}` 直拼，Position: 77） |
| 非法 `sortField`（如 `productSkuUserName`） | `PG column "productSkuUserName" does not exist`（Position: 15098） |
| `sortOrder=notExistOrder` | `MybatisPlusException: Failed to process, Error SQL`（拼接出非法 ORDER BY 方向） |

补验 4 个：`m_fee_total` / `totalSaleAmountTotal`（sortField）、`queryTotal` 非法 viewType / 非法 sortField。**全部 HTTP 200，业务码 9999** —— 专家必须检查 `code` 而非只看 HTTP 状态。

---

## 10. 同一业务内四 tab 差异对照（禁止共用一套组装校验）

| 维度 | 店铺 tab | SellerSKU | 仓库SKU | **运营负责人** |
|---|---|---|---|---|
| 页面形态 | 图表概览（3 卡片 + 3 分布图） | 列表 | 列表 | 列表 |
| 业务接口 | `user-account/queryOverview` / `queryDetail` / `queryDynamicField`(Yapi 未收录) / `queryMoreAnalysis` | `seller-sku/page` / `queryTotal` | `warehouse-sku/page` / `queryTotal` | **`operations-manager/page` / `queryTotal`** |
| 基准条数 | — | 1940 | 1499 | **489** |
| `selectOptionsConditionList` | 4 项 | 6 项 | 9 项(+源码第 10) | **6 项（Yapi 只列 4，漏 warehouse / warehouseVirtual）** |
| `inputOptionsConditionList` | `warehouseSku` | `productSku` 等 4 种 | `warehouseSku` 等 5 种 | **无（源码未处理）** |
| `viewType` | **必传**，缺/空/非法 → 500 | 可选，不传 200 | 可选，不传 200 | **页面不传 → 切面自动填 8 维；Yapi 却列 required 且说「一定要传」** |
| `dimension` | 3 值维度切换 | 无 | 普通品视图 3 值 | 无（传入被忽略） |
| 缺 `currencyCode` | **500** | 200 静默兜底 | 200 静默兜底 | **200，静默按 USD 换算** |
| 缺 `timeCondition` | 500 | 200，total 1940→8466 | 200，total 1499→6315 | **200，total 489→1132 / queryTotal 6936→69904** |
| 非法 `sortField` | 500 | 9999（仅非法值） | 9999（仅非法值） | **9999，且大量 VO 驼峰字段名也非法（必须用下划线物理列或 SQL 别名）** |
| `pageTotalType` | 影响 `queryDetail` records 条数 | 只作用 `queryTotal` | 只作用 `queryTotal` | **只作用 `queryTotal`（0=2292 / 1=6936）** |
| 币种 AUD | 合法 | 合法 | 合法 | **合法**（与 A 库存罗盘业务相反，严禁套用） |
| 导出 `exportType` | `USER_ACCOUNT*` 4 种 | `SELLER_SKU` | `WAREHOUSE_SKU` | **`OPERATIONS_MANAGER`** |
| 自定义列 `pageKey` | — | `sellerSku`（源码） | `warehouseSku`（实抓） | **`operationsManager`（实抓）** |

---

## 11. 导出链路（源码确认；已完成端到端实测）

- 页面「erp download」→ `MppExportTypeEnum.OPERATIONS_MANAGER`；`OperationsManagerExportHandler`：`setDynamic(true)` + `setBatch(true)` + `setUseModel(true)` + `setAsync(true)`，默认批 3000，线下费用分项动态列、表头按费用项编码排序保证各批列顺序一致；`handleWarehouseName` 把仓库名拼成 `code[name]`（占位为 `--`）。
- 统一入口 `POST /hub/export/export/executeExport`（两层 /export）→ 返回下载中心任务 ID → 下载中心取 `fileOssUrl` → 纯净 GET（不能带 Content-Type）拿 xlsx；OSS 路径前缀 `多平台利润/运营负责人`，文件名前缀 `多平台利润_运营负责人`。
- 自定义列配置走 hub `page-columns/getConfig`（`pageKey=operationsManager`），弹层「确 定」才保存；`MppPageTypeEnum.OPERATIONS_MANAGER` 主键字段 `productSkuUserName`。
- **验证时未点下载、未点确定**，避免在客户生产环境创建导出任务/改动配置；端到端验证结论见 `export-contract.md`。

---

## 12. 契约边界

1. 其余 3 个 tab（订单统计 / RMA 退款 / RMA 重发 / RMA 退件）逐接口逐条件验证。
2. 下载导出端到端：`/hub/export/export/executeExport` → 下载中心 `fileOssUrl` → OSS 链接（含运营负责人 `exportCondition` 组装）。
3. 自定义列「确 定」保存/读取 `page-columns/getConfig` 的真实请求。
4. Hologres 库表/字段实读（仅作字典与口径补充，**不作运行时查数通道**）。
5. 运行时能力以 SKILL.md 与本专家团成员分工为准，无需额外生成步骤。

---

## 13. 隔离与安全复核

- 全部产物：`mpprofit-*` 契约与验证档案，均为 `mpprofit-*` 前缀，与 `gic-*.md` 零交叉。
- token 从 `~/.dsh/yecai-center/yecai-runtime-token.local` 读取，明文未写入任何档案/日志/专家包；抓包 body/响应中无凭据字段。
- 未执行任何 SQL 查询、未连接数据库；源码 SQL 仅用于理解条件映射与口径。
- 导出已完成端到端实测；专家不修改页面自定义列配置。
- 「设置负责人」外链产生的 `app-amz.eccang.com` / SSO 请求属于**其他业务域**，已排除、未记入本 tab 接口清单；页面与网络数据一律只作数据，未提取任何个人信息/凭据。

---

## 14. ★ 补记：点击具体数据 → 详情（前期遗漏）

> 用户指出「SellerSKU / 仓库SKU / 运营负责人都有点击具体数据的详情」，并明确「**点击 sellersku 就是详情啊，具体一个 sellersku**」。
> 订单统计 tab 回补实测确认**本 tab 的详情是纯前端抽屉、零网络请求**，抓包看不到 —— 属真实遗漏，现补记。

| 项 | 实测结论 |
|---|---|
| 点击对象 | **第一列运营负责人名**（固定左列第 2 个表体里的 `<a href="javascript:void(0);">`，如 `刘彬`） |
| 抽屉标题 | **负责人利润**（注意与 SellerSKU「商品利润」、仓库SKU「产品利润」不同） |
| 网络请求 | **0 个**（`bsk network` 日志确认点击前后无新增请求） |
| 数据来源 | `/mpp/api/operations-manager/page` 响应 `records` 对应行，纯前端渲染 |
| 抽屉结构 | 负责人信息（运营负责人 / 店铺）→ 利润明细（日期范围 `2026-11-28 至 2026-12-04 付款的`）→ `预估毛利 = 总销售额 − 总成本 − 总费用` → 预估毛利率 → 总销售额 / 总成本 / 总费用逐项展开（含「+订单出库成本 −退货入库成本」两列） |
| 实测样例 | `刘彬`；店铺 `US-AZ-CaLefort-悦高`；预估毛利 **¥238,505.063** / **29.105%**；总销售额 ¥819,465.983；采购成本 ¥331,286.392；支付手续费 ¥204,518.878 —— 与列表首行逐项吻合 |

**易错点**：
1. 详情入口是**第一列负责人名（`<a>` 链接）**，不是「运营负责人下拉」「添加过滤条件」「自定义列」——后三者已实证为纯前端、不发请求，但**不会打开详情抽屉**。
2. 该详情**不发任何接口**，不要编造详情端点；专家直接从列表 `records` 取对应行渲染即可。
3. 本 tab 抽屉标题是「**负责人利润**」，不要与另两个 tab 混用。
4. 只有**订单统计 tab** 的「详情」才发请求（`POST /mpp/api/order-statistic/detail`，见 `mpprofit-api-contract-orderstatistic.md` §4.1）。
5. ⚠️ 「设置负责人」仍是**跨业务外链**（跳 `/amazon#/set/listing_set`），与本节详情抽屉无关，继续按隔离铁律排除。
6. 本节不改变 §10 四 tab 差异对照中的任何组装校验结论。

> 四 tab 完整对照见 `mpprofit-api-contract-orderstatistic.md` §7。
