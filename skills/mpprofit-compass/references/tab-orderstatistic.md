# 多平台利润（ec-saas-mpp）接口契约手册 · 订单统计 tab（含点击详情下钻）

> 【专家包内契约】本文为「多平台利润专家团」运行时参考契约，由生产页面逐条件实测整理；导出能力以 `export-contract.md` 与 SKILL.md 为准（已 15/15 端到端实测）。


> ## ⚠️ 业务隔离声明（最高优先级）
> - 本文件只记录 **ec-saas-mpp（多平台利润）** 自身源码、接口、条件、字段、口径、导出。
> - 严禁写进 `gic-*.md`，严禁把 `gic-*.md` 结论套用到本业务。
> - 实测所有产物均为 `mpprofit-*` 前缀，与库存罗盘零交叉。
> - 运行时**只走 HTTP 接口，禁 SQL**；token 取自 `~/.dsh/yecai-center/yecai-runtime-token.local`，明文不入库。

---

## 1. 批次与范围

| 项 | 内容 |
|---|---|
| 验证方式 | 生产页面逐条件实测 |
| tab | **订单统计**（列表页，订单维度利润） |
| 用户指令 | 「相同的方式继续查看订单统计 tab 页，收集所有的接口 **订单统计还有点击详情的喔**」；追加「sellersku 仓库SKU 运营负责人都有点击具体数据的详情 这个没有遗漏吧？」→「**点击 sellersku 就是详情啊，具体一个 sellersku**」 |
| 前 8 批 | 公共底座三件套 / mpp 源码与生产 Nacos / 店铺 / SellerSKU / 仓库SKU / 运营负责人 |
| 生产页面 | `https://home.eccang.com/entry/EUUPRW/ERP/xproject#/analysis/platform-profit-analysis` |
| 网关 | `https://datacenter.eccang.com/mpp/api/**` |
| Yapi | project/1134，basepath `/mpp/api`，18 接口（`mpprofit-yapi-full.json`） |
| 生产实证 | 页面抓包（bsk 0.6.0，fetch/XHR hook + `bsk network` 双路）+ **198 个真实请求用例**（档案不随专家包分发） |
| 红线遵守 | 未跑 SQL、导出已完成端到端实测、未改自定义列配置、凭据全脱敏 |

**★ 含一次重要回补**：用户指出前三个列表页 tab 也都有「点击具体数据看详情」，核查后确认前 3 批手册确实漏记（详见 §7）。实测把 4 个 tab 的详情下钻一次性补齐。

---

## 2. 接口清单（全部）

| # | 接口 | 触发 | Yapi | 说明 |
|---|---|---|---|---|
| 1 | `POST /mpp/api/order-statistic/page` | 切 tab / 搜索 / 排序 / 分页 | ✅ 125135 | 订单维度分页列表 |
| 2 | `POST /mpp/api/order-statistic/queryTotal` | 切 tab / 搜索 / 汇总切换 | ✅ 125139 | 当前页/所有页汇总，**与 page 共用同一 body** |
| 3 | `POST /mpp/api/order-statistic/detail` | **点每行「详情」链接** | ✅ 125143 | 单笔订单详情面板 |
| 4 | `POST /mpp/api/order-statistic/detailTotal` | 页面**未调用** | ❌ **Yapi 未收录** | 源码 `OrderStatisticController` 第 4 个方法，实测 200 / 24 字段 |
| 5 | `POST /hub/api/common/select/list` | 切 tab 初始化 | — | body `{"pageType":"orderStatistics"}`，返回 **21 组**下拉（optionType 1~16 + 命名组） |
| 6 | `POST /hub/api/common/userAccount/list` | 切 tab 初始化 | — | body `{"selectOptionsConditionList":[{"selectType":"platform","selectValue":[]}]}` |
| 7 | `GET /hub/api/team-org/exist` | 切 tab 初始化 | — | **前 4 个 tab 未出现**，返回 `data:true` |
| 8 | `GET /mpp/api/customer-custom/forecastFirstCarrierFreightEnabled` | 切 tab 初始化 | — | **前 4 个 tab 未出现**，返回 `data:true` |
| 9 | `GET /mpp/api/customer-custom/forecastFirstTariffFeeEnabled` | 切 tab 初始化 | — | **前 4 个 tab 未出现**，返回 `data:true` |
| 10 | `POST /mpp/api/custom-fee-item/list` | 切 tab 初始化 | ❌ 未收录 | body `{}` → `data:[]`（各 tab 共性） |
| 11 | `POST /hub/api/page-columns/getConfig` | 切 tab 初始化 | — | `pageKey=orderStatistics`（`bsk network` 实证） |
| 12 | `POST /hub/export/export/executeExport` | 下载 | — | `exportType` = **`ORDER_STATISTIC`** 或 **`ORDER_STATISTIC_DETAIL`**（已完成端到端实测，产物为 `.zip`，见 `export-contract.md`） |

> 切 tab 初始化共抓到 **8 个请求**（1~6、10 及 `getConfig` 中的 8 条；`userAccount/list` 与 `select/list` 各 1 次）。
> ★ 本 tab 有 **2 个导出枚举**（订单汇总 / 订单明细），而 SellerSKU / 仓库SKU / 运营负责人各只有 1 个。

---

## 3. 页面功能地图与基准 body

页面顶部有「**默认 / 精确**」模式切换、币种、时区、时间范围（默认近 7 天 `2026-11-28 ~ 2026-12-04`）、「添加过滤条件」多选面板、「自 定义列」、「线下费用」、下载按钮；表格为订单级明细（平台/店铺/站点/仓库/创建·付款·审核·发货时间/订单状态/订单类型/订单号/参考号/…/毛利/毛利率），底部「所有页总计」，共 **6871 条 / 344 页 / 20 条每页**。

**页面基准 body（`page` 与 `queryTotal` 完全相同，连 `pageTotalType` 都传）**：

```jsonc
{
  "selectOptionsConditionList": [            // 11 项，全部空数组 = 不过滤
    {"selectType":"platform","selectValue":[]},
    {"selectType":"userAccount","selectValue":[]},
    {"selectType":"warehouse","selectValue":[]},
    {"selectType":"warehouseVirtual","selectValue":[]},
    {"selectType":"receivingCountry","selectValue":[]},
    {"selectType":"stateProvince","selectValue":[]},   // ★ Yapi 漏列
    {"selectType":"orderStatus","selectValue":[]},
    {"selectType":"orderType","selectValue":[]},
    {"selectType":"site","selectValue":[]},
    {"selectType":"transportMode","selectValue":[]},
    {"selectType":"isAfterSales","selectValue":[]}
  ],
  "timeCondition": {
    "timeType":"payTime", "timeZone":"+8",
    "startTime":"2026-11-28 00:00:00", "endTime":"2026-12-04 23:59:59"
  },
  "inputOptionsConditionList": [              // 4 项，页面默认只放这 4 个输入框
    {"inputType":"platformOrder","inputValue":[]},
    {"inputType":"platformSku","inputValue":[]},
    {"inputType":"productPriceMinValue","inputValue":[]},
    {"inputType":"productPriceMaxValue","inputValue":[]}
  ],
  "currencyCode":"RMB",
  "sortField":"datePaidPlatform", "sortOrder":"desc",
  "pageTotalType":1, "pageNo":1, "pageSize":20
}
```

**响应**：`page` → `data{records[20], pageNo, pageSize, total=6871}`，**101 个字段**；`queryTotal` → **30 个 `*Total` 平铺字段**。

---

## 4. ★ 点击详情（核心，用户点名）

### 4.1 页面实证

表格每行最右侧有 `link "详情"`（`href="javascript:void(0)"`）。点击第一行（`homedepot-39702879`）后：

- **只发 1 个请求**：`POST /mpp/api/order-statistic/detail`
- **不调 `/detailTotal`**（汇总已内嵌在 detail 响应里）
- 打开「订单详情面板」：产品信息（平台SKU/仓库SKU/销量/售价/各类费用/出库批次）、订单信息（平台/站点/付款时间/店铺/买家/交易号）、收件信息（国家/城市/地址）

**页面点击详情的真实 body（极简，只有 3 项）**：

```json
{
  "currencyCode": "RMB",
  "timeCondition": { "timeZone": "+8" },
  "inputOptionsConditionList": [
    { "inputType": "platformOrder", "inputValue": ["homedepot-39702879"] }
  ]
}
```

### 4.2 4 个端点响应

| 端点 | data 结构 | 实测 |
|---|---|---|
| `detail` | 3 键容器 | `orderDetailProductInfoList[]`（产品分组，基线 1 个 / **40 字段**）、`orderStatisticDetailTotal`（**24 字段**）、`orderDetailOrderAndRecipientInfoVo`（**42 字段**） |
| `detailTotal` | 平铺 | **24 字段**（Yapi 未收录） |

**内嵌汇总 vs detailTotal 接口**：24 个共同字段逐项一致，仅 2 处差异：`costMethod`（内嵌 `""` / 接口 `DEFAULT`）、`mfeeItemMap`（内嵌 `null` / 接口 `{}`）→ 印证源码 `detail()` 内部调用了 `orderStatisticMapper.detailTotal()`。

### 4.3 detail 组装规则（源码 + 实测）

- Controller 与 Service 的 `detail()` / `detailTotal()` 都会 **强制 `setExactInputMatch(true)`** → Mapper 里单值走 `upper(refrence_no_platform) = upper(?)` 精确匹配，避免 LIKE 连带命中拆单/补发子单。
- **大小写不敏感**（`upper()`）：大写/小写订单号均返回同一单。
- **带后缀 `-1` / `-2` / 截断订单号 → 0 条**（精确匹配生效）。
- **多订单号走 `IN`**（实测 2 单返回 2 条产品明细）。
- `timeCondition.timeZone` 只用于时间展示转换，**非法值也 200**（与 page 不同）。
- `currencyCode` 非法/空/null 静默兜底，均 200。
- 多余字段（`pageNo`/`pageSize`/`sortField`、完整 timeCondition）被忽略，200。

---

## 5. ★ 默认模式 / 精确模式（本 tab 独有）

Yapi 描述：默认模式按订单概览（限制 90 天内订单），精确模式按订单号筛选且不限时间。**实测结论：后端没有模式字段，也没有 90 天校验，模式完全由 `timeCondition` 内容决定**。

| 传法 | 结果 | 说明 |
|---|---|---|
| 完整 `timeType+timeZone+startTime+endTime` | **6871 条** | 默认模式，按时间过滤 |
| `timeCondition` 只含 `timeZone`、**不带订单号** | **69141 条** | ★ 静默放宽到全量，最危险 |
| `timeCondition` 只含 `timeZone` **+ `platformOrder`** | **1 条** | ★ 精确模式：按订单号查、不限时间 |
| `startTime`/`endTime` 缺任意一个或为空 | **69141 条** | 静默放宽 |
| 跨度 `2025-01-01 ~ 2026-12-04` | **69141 条** | 后端**不限制 90 天**（限制在前端） |
| **完全不传 `timeCondition` 对象** | **9999 NPE** | ★ 见 §6.1 |

> 缺 `timeCondition.timeType` 或 `timeZone` 仍 200（默认回退 `payTime` / `+8`）；只有**整个对象缺失**才 NPE。

---

## 6. ★ 组装坑全集（198 用例实证）

### 6.1 致命：`timeCondition` 对象必须存在

`OrderStatisticController` 的 `page` / `queryTotal` / `detail` / `detailTotal` 四个方法第一行都是
`timeCondition.setConverted(false)`，**无判空**：

```
系统异常: Cannot invoke "SearchConditionDto$TimeCondition.setConverted(boolean)" because "timeCondition" is null
```

→ 不传 `timeCondition` → **HTTP 200 但业务 `9999`**。
**这与前 4 个 tab「缺 timeCondition → 静默放宽」完全不同，严禁共用一套校验**。专家组装时最少要传 `timeCondition: {"timeZone":"+8"}`。

### 6.2 致命：detail 的订单号条件不能丢

| 传法 | 结果 |
|---|---|
| `inputOptionsConditionList` 缺失 | 200，返回 **929 条全量产品明细** |
| `inputValue: []` | 200，返回 **929 条全量产品明细** |
| `inputType` 非法 | 200，返回 **929 条全量产品明细** |
| 订单号不存在 / 空串 | 200，0 条 |

→ **不报错、退化为全表扫描**。实测该用例之后生产 mpp-hologres 出现连续 `Connection refused`（疑为资源耗尽），已放慢重跑并剔除瞬断干扰。**专家必须保证 `inputType=platformOrder` + 非空单值**。

### 6.3 `viewType` 传字符串 → 9999

`extra-viewType`（`viewType:"platform"`）报
`JSON parse error: Cannot construct instance of java.util.ArrayList ... from String value ('platform')`。
本 tab **绝不能传 `viewType`**。而 `dimension` / `exactInputMatch` / `managementCostEnabled` / `downloadType` 等额外字段被忽略且 200。

### 6.4 `sortField` / `sortOrder` 直拼 SQL

`orderSql` 为 `ORDER BY "${dto.sortField}" ${dto.sortOrder}, refrence_no_platform, ...`：

| 类别 | 值 | 结果 |
|---|---|---|
| 合法 | `datePaidPlatform` / `grossProfit` / `warehouseSkuPayAmount` / `warehouseSkuUnitSales` / `totalProfit` / `grossProfitRateBigDecimal` / `mFeeTotal` / `refrenceNoPlatform` | 200 |
| 非法 | `productSkuUserName`（VO 驼峰维度字段） / `NOT_EXIST` / 非法 `sortOrder` | **9999**（PG 拼 SQL 报错） |
| 空串 / 缺字段 | — | 200，走默认排序链 |

### 6.5 其他边界

| 项 | 结论 |
|---|---|
| `timeZone` 非法字符串（page/queryTotal） | **9999** `For input string: "NOT_EXIST"`；detail 的 timeZone 非法则 200 |
| `timeType` 非法 | 静默回退 `payTime`（6871 条），不报错 |
| `currencyCode` | 7 值（RMB/USD/EUR/GBP/JPY/AUD/付款币种）均 200；**非法/空/null → 静默按「付款币种」换算**（`queryTotal` 3,463,732.339）；**AUD 合法**（与 A 业务相反） |
| `selectType` 非法 / `selectValue` 空 | 静默忽略，200（total 不变 6871） |
| `inputType` 非法 / `inputValue` 空 | 静默忽略，200（total 不变 6871） |
| `pageTotalType` | **只作用 `queryTotal`**：`0`=当前页 49,117.759 / `1,2,3,null`=所有页 23,659,175.026；`page` records 恒 20 |
| Yapi `required` | page 6 项 / queryTotal 7 项 / detail 3 项 —— **除 `timeCondition` 外全部逐一删除仍 200**，Yapi 严重夸大 |
| `inputValue` 元素类型 | ★ Yapi `page`/`queryTotal` 错声明为 `number`，**实际必须字符串数组**（订单号/SKU 都是字符串）；detail 接口 Yapi 声明为 `string` 才是对的 |

---

## 7. ★ 跨 tab「点击具体数据 → 详情」回补（用户指出，前 3 批遗漏）

用户明确：「点击 sellersku 就是详情啊，具体一个 sellersku」，并确认 SellerSKU / 仓库SKU / 运营负责人三个 tab 都有。
**实测结论：这三个 tab 的详情是纯前端抽屉，零网络请求**，所以前几批抓包完全看不到 —— 这是真实遗漏，现补记如下。

| tab | 点击对象（真实 DOM） | 抽屉标题 | 请求数 | 数据来源 | 实测样例（与列表首行逐项吻合） |
|---|---|---|---|---|---|
| SellerSKU | **第一列** SellerSKU 值（蓝色链接，固定左列 `.sku_copy .text-content`） | **商品利润** | **0** | `/seller-sku/page` 的 `records` | `CLF-BS24-HD`；店铺 `US-HD-CaLefort-Sumo`；仓库SKU `CLF-BS24R-23US`；预估毛利 **¥188,721.538** / **47.319%**；总销售额 ¥398,832.338；采购成本 ¥185,938.720 |
| 仓库SKU | 第一列产品格里的**仓库SKU 值** | **产品利润** | **0** | `/warehouse-sku/page` 的 `records` | `CLF-BS24R-23US`；产品名称 饮料柜；末级品类 风冷系列(右开门)；预估毛利 **¥251,196.158** / **47.062%**；总销售额 ¥533,758.958；采购成本 ¥250,055.520 |
| 运营负责人 | 第一列**负责人名**（`<a href="javascript:void(0)">`） | **负责人利润** | **0** | `/operations-manager/page` 的 `records` | `刘彬`；店铺 `US-AZ-CaLefort-悦高`；预估毛利 **¥238,505.063** / **29.105%**；总销售额 ¥819,465.983；采购成本 ¥331,286.392；支付手续费 ¥204,518.878 |
| **订单统计** | 每行 `link "详情"` | 订单详情面板 | **1** | `/order-statistic/detail` | body 见 §4.1 |

**抽屉统一结构**：`商品/产品/负责人信息` → `利润明细`（日期范围 `2026-11-28 至 2026-12-04 付款的`）→ `预估毛利 = 总销售额 - 总成本 - 总费用`（附公式）→ `预估毛利率 = 预估毛利 / 总销售额 × 100%` → 总销售额/总成本/总费用三段逐项展开（含「+订单出库成本 −退货入库成本」两列）。

**对专家的约束**：
1. 前三个 tab 的「点具体数据看详情」**不需要发接口**，直接从列表响应 `records` 里取对应行渲染即可；不要编造详情接口。
2. 只有订单统计 tab 的详情需要发请求，且必须按 §4.1 的极简 body 组装 `platformOrder`。
3. 三个抽屉的标题不同（商品利润 / 产品利润 / 负责人利润），不要混用。
4. 第二列「产品」格里的 `sku_copy` 带复制图标，是**复制**功能，**不是**详情入口；详情入口是**第一列**的维度值。

---

## 8. 查询条件字典

### 8.1 `selectType`（源码 11 个，`OrderStatisticMapper.xml whereConditionSql`）

| 值 | 物理列 | 实测（真实值 → total） |
|---|---|---|
| `platform` | `platform` | `homedepot` → 1673 |
| `userAccount` | `user_account` | `grahanyd29` → 41 |
| `warehouse` | `warehouse_code`（空/`ec_empty` 归一为 `--`） | `NJ3-WYD` → 1012 |
| `warehouseVirtual` | `warehouse_virtual`（同上归一） | `自营` → 3 |
| `receivingCountry` | `recipient_country` | `US` → 6783 |
| **`stateProvince`** | `recipient_province_or_state` | `GEORGIA` → 181（**Yapi 描述未单列**） |
| `orderStatus` | `order_sell_status` | `4` → 6286 |
| `orderType` | `order_type` | `sale` → 6843；**传中文「销售订单」→ 0 条** |
| `site` | `site` | `US` → 6783 |
| `transportMode` | `shipping_method_code` | `AMAZONFBA` → 2 |
| `isAfterSales` | `is_after_sales::text` | `0` → 6850 / `1` → 21；**传 `false` → 0 条** |

> 页面下拉源 `{"pageType":"orderStatistics"}` 返回 21 组，其中 `optionType 12`/`orderType` 的合法 `optionValue` 是 `sale`/`resend`/`line`/`Replacement order`，中文「销售订单」只是前端显示名。

### 8.2 `inputType`（源码 11 个）

| 值 | 物理列 | 单值（LIKE） | 多值（IN） | 实测 total |
|---|---|---|---|---|
| `platformOrder` | `refrence_no_platform` | `upper(...) LIKE %..%` | `IN` | `homedepot-39702879` → **1** |
| `warehouseOrder` | `refrence_no_warehouse` | LIKE | IN | `SO26` → 3087 |
| `traceOrder` | `shipping_method_no` | LIKE | IN | `58` → 1432 |
| `referenceOrder` | `refrence_no` | LIKE | IN | `39702879` → 1 |
| `platformSku` | `product_sku` | LIKE | IN | `YG-SC-1060FC-HD` → 10 |
| `warehouseSku` | `warehouse_sku` | LIKE | IN | `YG-SC-1060FC` → 18 |
| `warehouseSkuName` | `product_title` | LIKE | IN | `饮料` → 2701 |
| `productStyle` | `pp_name_en` | LIKE | IN | `B` → 2471 |
| `refrenceNoSys` | `refrence_no_sys` | LIKE | IN | `60015511` → 41 |
| `productPriceMinValue` | `subtotal_local >= ?` | 数值比较 | — | `10` → 6842 |
| `productPriceMaxValue` | `subtotal_local <= ?` | 数值比较 | — | `1000` → 597 |

> ★ `inputValue.size()==1` 走 LIKE（模糊）、`>1` 走 IN（精确）；`platformOrder` 在 `detail` 里被 `exactInputMatch=true` 改写为 `=` 精确匹配。

### 8.3 其他

- `timeType` 4 值：`payTime`(6871) / `shipTime`(7215) / `auditTime`(7042) / `createTime`(6097)，非法回退 `payTime`。
- `timeZone`：`+8` / `0` / `+1` / `-8` / `+12` 等均改变结果条数（时区偏移参与时间比较）；非法字符串 9999。
- `currencyCode`：7 值。
- `sortField` / `sortOrder` / `pageNo` / `pageSize` / `pageTotalType` 见 §6.5。

---

## 9. Yapi 字段缺口（精确比对）

| 位置 | Yapi 声明 | 实际 | 差异 |
|---|---|---|---|
| `page` records | 99 | **101** | 漏 `refrenceNoSysList`、`unshippedOrder` |
| `queryTotal` | 30 | **30** | 完全一致 ✅ |
| `detail` 容器 | 3 键 | 3 键 | 一致 ✅ |
| `detail` 产品项 | 38 | **40** | 漏 `costMethod`、`unshippedOrder` |
| `detail` 内嵌汇总 | 23 | **24** | 漏 `costMethod` |
| `detail` 订单/收件信息 | 40 | **42** | 漏 `refrenceNoSysList`、`unshippedOrder` |
| `detailTotal` | **未收录** | 24 | 整个端点漏 |
| `inputValue` 元素类型 | `number` | **string** | 错（订单号/SKU 是字符串） |
| `selectType` | 描述只列 10 个 | 源码 11 个 | 漏 `stateProvince` |

---

## 10. 数值互校

| 对照 | 结果 |
|---|---|
| `page` 前 20 条求和 `warehouseSkuPayAmount` | **49,117.759** |
| `queryTotal(pageTotalType=0)` | **49,117.759** ✅ 逐项吻合（`unitOrderAmount` 48,949.914、`grossProfit` 46,558.593、`totalExpenseAmount` 2,559.166 全部一致） |
| `queryTotal(pageTotalType=1)` 所有页 | **23,659,175.026** |
| 精确模式（仅 timeZone + 订单号） | `page` total **1**，`queryTotal` **8,056.56**，与 detail 首行一致 ✅ |
| 无时间范围 | **69,141 条** |
| 全业务毛利对照 | 前 4 个 tab 口径为 **9,540,264.794** / 总销售额 **23,659,174.891**；本 tab `queryTotal` 为 **23,659,175.026**（差 0.135，因本 tab 默认近 7 天时间窗与聚合路径不同）。**如实记录，不强行套用前 tab 数值** |

---

## 11. 源码依据（源码精读）

| 文件 | 要点 |
|---|---|
| `OrderStatisticController.java` | 4 个 `@PostMapping`；每个方法首行 `timeCondition.setConverted(false)`（**无判空 → NPE 根因**）；`page`/`detail` 带 `checkRecipientAddressPermission=true` |
| `OrderStatisticAPIServiceImpl.java` | `@ProcessBigDecimals` 各端点 excludeFields 不同 |
| `OrderStatisticServiceImpl.java`(1127 行) | `detail()` / `detailTotal()` 强制 `setExactInputMatch(true)`；`detail()` 内部调 `detailTotal` mapper 并 `setDetailTotalFromResultContainer`；未出库成本按 0、虚拟批次 `--`、收件信息脱敏 |
| `OrderStatisticMapper.xml`(1374 行) | `whereConditionSql`（11 个 selectType / 11 个 inputType / 单值 LIKE 多值 IN / 精确匹配分支）、`orderSql`（`"${sortField}"` 直拼）、`page_detail_sql`、`detailInfoSql`、`queryTotal`、`detailTotal` |
| `SearchConditionDto.java` | `timeCondition{timeType,timeZone,startTime,endTime,converted*,timeZoneOffsetChar}`、`exactInputMatch` 默认 false |
| `MppExportTypeEnum.java` | `ORDER_STATISTIC` / `ORDER_STATISTIC_DETAIL` 两项 |
| `OrderStatisticHandler.java` / `OrderStatisticDetailHandler.java` | 两个导出 Handler（470 / 520 行） |
| `doc/16-mpp-订单统计验证报告.md` | 源码自带 42 用例新旧版对比（本地联调 `companyCode=bth`、时间窗 2026-09），**仅作矩阵设计参考，结论以实测生产实测为准** |

---

## 12. 五 tab 差异对照（严禁共用一套组装校验）

| 维度 | 店铺 | SellerSKU | 仓库SKU | 运营负责人 | **订单统计** |
|---|---|---|---|---|---|
| 页面形态 | 图表概览 | 列表 | 列表 | 列表 | **订单级列表** |
| 业务接口 | `queryOverview` / `queryDetail` / `queryDynamicField` / `queryMoreAnalysis` | `page` + `queryTotal` | `page` + `queryTotal` | `page` + `queryTotal` | **`page` / `queryTotal` / `detail` / `detailTotal`（4 个）** |
| 共用同一 body | 否 | 是 | 是 | 是 | **是（page 与 queryTotal）** |
| `viewType` | 必传，缺/空/非法 500 | 可选 | 可选 | 不传由切面兜底 8 维度 | **传字符串即 9999（反序列化错）** |
| 缺 `currencyCode` | **500** | 200 | 200 | 200 | 200（静默按付款币种） |
| 缺 `timeCondition` 对象 | — | 静默放宽 | 静默放宽 | 静默放宽 | **9999 NPE（必须至少传 `{timeZone}`）** |
| 缺 `startTime`/`endTime` | — | 静默放宽 | 静默放宽 | 静默放宽 | **静默放宽 6871→69141** |
| `dimension` | 3 值 `userAccount/platform/warehouseCode` | 可选 | 3 值 `""`/`warehouseSkuUnNormal`/`subSku` | 不传 | 不存在（传了被忽略） |
| `sortField` | 非法 500 | 非法 9999 | 非法 9999 | 连 VO 驼峰字段名也 9999 | **非法/VO 驼峰 9999** |
| `pageTotalType` | 影响 records 条数 | 只作用 `queryTotal` | 只作用 `queryTotal` | 只作用 `queryTotal` | **只作用 `queryTotal`** |
| 点击详情 | — | **商品利润抽屉 / 0 请求** | **产品利润抽屉 / 0 请求** | **负责人利润抽屉 / 0 请求** | **订单详情 / 1 请求 `/detail`** |
| 导出 `exportType` | `USER_ACCOUNT*` | `SELLER_SKU` | `WAREHOUSE_SKU` | `OPERATIONS_MANAGER` | **`ORDER_STATISTIC` + `ORDER_STATISTIC_DETAIL`（2 个）** |
| 币种 AUD | 合法 | 合法 | 合法 | 合法 | **合法** |

---

## 13. 仍未接触（见 `export-contract.md`）

- 其余 tab：**RMA 退款 / RMA 重发 / RMA 退件**（Yapi 各有 `queryPage` + `queryTotal`）
- 导出端到端：触发 `executeExport` → 下载中心取 `fileOssUrl` → OSS 链接（**已完成 15/15 端到端实测**，见 `export-contract.md`）
- Hologres 库表实读（仅作字段字典/口径补充，非查数通道）
- 其余能力由本专家团按 SKILL.md 路由编排，无需额外生成步骤。

---

> 配套验证档案：验证档案（不随专家包分发）（198 个真实用例 + 17 条结论；档案不随专家包分发）。
> 前 3 批手册（SellerSKU / 仓库SKU / 运营负责人）已同步补入「点击具体数据 → 详情」章节。
