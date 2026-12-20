# 多平台利润 · scs 数据罗盘三页面契约（运行时）

> 【专家包内契约】本文为「多平台利润专家团」运行时参考契约，由生产页面逐条件实测整理；导出能力以 `export-contract.md` 与 SKILL.md 为准（已 15/15 端到端实测）。
> 本文是 `/scs/api/**` 三页面（品类分析 / 销售排行榜 / 销售日历）的**生产页面实测契约**，与 `api-contract.md` / `tab-*.md`（`/mpp/api/**` 六 tab）**并列且互不套用**。
> 结论来自逐页面点选、逐接口逐查询条件真实请求、并与 Yapi project/1141 + 生产页面 + 源码三方对照；凡与源码推断冲突，一律以本文实测为准。

---

## 0. ★ 双服务路由（最高优先级，先判功能域再动手）

「多平台利润」业务由**两个独立项目/服务**组成，业务属性相同、打进**同一个专家包**，但接口与参数校验各自独立：

| 服务 | Yapi | 页面功能 | 网关前缀 | 契约文件 |
|---|---|---|---|---|
| **mpp（利润主表）** | project/1134，18 接口 | 店铺 / SellerSKU / 仓库SKU / 运营负责人 / 订单统计 / RMA | `/mpp/api/**` | `api-contract.md`、`tab-*.md`、`export-contract.md`、`yapi-full.json` |
| **scs（数据罗盘）** | project/1141，17 接口 | **品类分析 / 销售排行榜 / 销售日历** | `/scs/api/**` | **本文**、`scs-export-contract.md`、`yapi-scs-1141.json` |

**铁律**：两套接口、两套 `SearchConditionDto`、两套导出枚举各自独立，**参数组装与校验严禁互相套用**；同一专家包内按「功能域」路由。token 与全局红线（运行时禁 SQL、业务隔离、token 不进包）共用。

### 0.1 请求头

| 用途 | 头 | 备注 |
|---|---|---|
| scs 业务接口 / mfc 导出 | `Content-Type: application/json` + `x-access-token: $TOKEN` + `x-project-token-v2: $TOKEN` | 仅 `x-access-token` 实测也 200；两值当前相同 |
| 下载中心列表 / 单任务 | `Authorization: Bearer <由安全脚本内部注入>` + `company: <companyCode>` | 用 `x-access-token` 打下载中心不适用 |
| ❌ 错误套用 | `Authorization: Bearer` + `company` 打 **mfc 导出** | 实测 `9999 token过期` |

> `$TOKEN` 由包外凭据文件提供、安全脚本内部读取，**绝不内置进专家包**。

---

## 1. Yapi project/1141 校准（生成参数必读）

- 项目名「数据罗盘」，**basepath = `/scs/api`**；共 **17 个接口 / 7 个分类**：品类分析 3、销售排行榜-人员 3 / 店铺 3 / 产品 2、销售日历-订单 3 / 仓库SKU 3。原文见 `yapi-scs-1141.json`。
- 业务口径（Yapi `desc` 权威）：销售日历是**日期为列的日历矩阵**；仓库SKU「**不统计当日数据，仅支持近 6 个月**」。

### 1.1 ★ Yapi 脏数据 / 漏收录

| 项 | Yapi | 生产页面 / 实测真实 | 处理 |
|---|---|---|---|
| 路径前缀 | 部分写成 `/api/sale-calendar-order/order` 等，拼上 basepath 成 `/scs/api/api/...` | `/scs/api/sale-calendar-order/order` | **Yapi 的 `/api/` 前缀是错的**；实测脏路径 `9999 No static resource`，真实路径 200 |
| 销售日历-订单 | 3 个 | **4 个**：`order` / `order-detail-date` / `order-total` / **`order-char`** | Yapi 漏 `order-char` |
| 销售日历-仓库SKU | 3 个 | **4 个**：`sku` / `sku-detail-date` / `sku-total` / **`sku-char`** | Yapi 漏 `sku-char` |
| 合计 | 17 | **19 个页面业务端点**（3 + 8 + 8） | 差 2 个 `-char` |

---

## 2. 统一请求对象（scs 自有 `SearchConditionDto`，≠ mpp）

```jsonc
{
  "timeCondition": {                       // 时间条件（见 §2.1）
    "timeType": "payTime",
    "timeZone": "+8",
    "startTime": "2026-11-28 00:00:00",
    "endTime":   "2026-12-04 23:59:59"
  },
  "selectOptionsConditionList": [         // 下拉筛选，selectValue 必须是数组
    { "selectType": "platform", "selectValue": [] }
  ],
  "inputOptionsConditionList": [           // 输入框筛选，inputValue 必须是数组
    { "inputType": "platformSku", "inputValue": [] }
  ],
  "currencyCode": "RMB",
  "pageNo": 1, "pageSize": 20,
  "sortField": "...", "sortOrder": "desc",
  "pageTotalType": 1,                      // 品类/产品榜：数字；销售日历：字符串 "1"
  "convertOrder": "1",                     // 仅销售日历：日期升降序
  "dimension": "seller"                    // 仅人员榜，硬必传
}
```

### 2.1 字段校验（跨功能差异极大，严禁共用）
- `timeType` 白名单走 `<choose>` otherwise 兜底 → 非法值（如 `xyz`）在品类分析/排行榜/日历**静默 200**。
- `timeZone` 必须能 parse 成数字：`'xyz'` → **`9999 For input string: "xyz"`**（仅日历套件触发）。
- `selectValue` / `inputValue` **必须是数组**：传字符串 → `9999 JSON parse error: Cannot construct instance of java.util.ArrayList`，三页面一致。
- 币种：

  | 功能 | 合法 | 非法 / 缺失行为 |
  |---|---|---|
  | **品类分析** | 6 币种 + `LOCAL` + `XYZ` + 空 **全 200** | 静默回退 `to_paid_currency_paid`（源码 `CurrencyFieldEnum.getFieldByCode` 未匹配回退） |
  | **人员榜 / 店铺榜** | `RMB/USD/EUR/AUD` 等 | 缺 / `XYZ` / 空 → **9999** |
  | **产品榜** | 同上 | 缺 / 非法 **200**（宽容） |
  | **销售日历（两 tab）** | `RMB/USD/EUR/GBP/JPY/AUD` | `LOCAL` / `XYZ` / 空 / 缺 → **9999** |

### 2.2 ★ 与 mpp 六 tab 的跨服务差异（最容易踩坑）

| 维度 | mpp（六 tab） | scs（本文三页面） |
|---|---|---|
| 缺 `timeCondition` | **200 静默放宽时间范围（最危险）** | **NPE `9999`**（排行榜/日历）；仅品类分析 200 |
| 缺 `currencyCode` | 店铺 500 / RMA 9999 / 列表页多为 200 | 品类/产品 200（静默）；人员/店铺/日历 **9999** |
| 非法 `sortField` | 直拼 PG SQL → 9999 | 同（直拼），但**白名单集合各功能不同**：产品榜 `saleQty`/`totalRevenue` 也 9999，只有 `warehouseSkuUnitSales` 等合法 |
| 按月时间 `yyyy-MM` | — | 品类分析 200 返回 **0 条**；销售日历 **9999** |
| `pageTotalType` | 数字 | 品类/产品：数字；**销售日历：字符串 `"1"`**（`'xyz'` → 9999 反序列化 Integer 失败） |
| 导出中心（域名已统一 `datacenter.eccang.com`） | `/hub/export/export/executeExport` | **`/mfc/export/export/executeExport`**（见 `scs-export-contract.md`） |
| 「下载历史」 | 只开 dialog，**不发** `executeExport` | **点「确认」真的重新发一次** `executeExport`（`downloadType:"1"`） |

---

## 3. 页面一：多平台利润 - 品类分析

页面路径 `#/analysis/brand-category`。**3 个业务端点**（`/scs/api/category-analyse/*`）：

| 端点 | 用途 |
|---|---|
| `POST /page` | 列表，返回 `records[]` |
| `POST /queryTotal` | 汇总；页面**同时发两次** `pageTotalType=0`（当前页汇总）与 `=1`（所有页汇总） |
| `POST /char` | 图表（国家 / 品类占比） |

初始化另有 hub 下拉、更新时间、`/hub/api/page-columns/getConfig` 等公共请求（与 mpp 同类，非 scs 业务接口）。

### 3.1 页面基准 body（逐字可复刻）
```json
{
  "timeCondition": {"timeType":"payTime","timeZone":"+8","startTime":"2026-11-28 00:00:00","endTime":"2026-12-04 23:59:59"},
  "selectOptionsConditionList": [
    {"selectType":"platform","selectValue":[]},
    {"selectType":"userAccount","selectValue":[]},
    {"selectType":"country","selectValue":[]},
    {"selectType":"orderType","selectValue":[]},
    {"selectType":"warehousePcName1","selectValue":[]}
  ],
  "currencyCode":"RMB","pageNo":1,"pageSize":20,
  "sortField":"saleQty","sortOrder":"desc"
}
```
页面默认时间窗 = **最近 7 天**；`queryTotal` 的 `pageTotalType` 是**数字** 0/1。

### 3.2 逐条件实测结论
- **极宽容**：缺 `currencyCode` / `timeCondition` / `sortField` / `sortOrder` / `pageNo` / `pageSize` / `selectOptionsConditionList` 全 200；`timeCondition` 空对象、缺 `startTime`/`endTime`/`timeZone`/`timeType`、`timeType` 非法、`timeZone=-5/+0`、跨年长窗全 200。
- 币种 `RMB/USD/EUR/GBP/JPY/AUD/LOCAL/XYZ/空` **全 200** → 未匹配静默回退。
- **仅 4 类会 9999**：`sortField='9999'`、`sortField='to_rmb_paid'`（非白名单直拼 SQL）、`sortOrder='xyz'`、`selectValue` 非数组。
- `pageTotalType=2`（非法）仍 200；额外传 `viewType` / `dimension` / `inputOptionsConditionList` / `pageTotalType` 到 `page` 被忽略，200。
- 按月时间 `yyyy-MM` → **200 但 0 条**（静默，比报错更危险）。
- **数值互校**：页面「所有页总计 7,141 / ¥24,078,914.689」 == `queryTotal(ptt=1)` 的 `saleQtyTotal` / `totalRevenueTotal`；`ptt=0` == 前 20 条之和 7,101。

---

## 4. 页面二：多平台利润 - 销售排行榜

页面路径 `#/analysis/sales-ranking`。**3 个维度 tab：店铺（默认）/ 人员 / 产品**（用户点名必须全部覆盖）。页面三块联动：销售情况（表格）/ 销售分布（饼图 Top20+其他）/ 每日销售趋势。

### 4.1 三维度接口与基准 body（全部真实抓包）

| tab | 接口（`/scs/api/...`） | 基准 body 特征 |
|---|---|---|
| **店铺** | `ranking-list-user-account/{view-list, view-list-ratio, view-list-by-days}` | 无 `dimension`；selectOptions = `orderType/platform/userAccount` 3 项；**无分页/排序** |
| **人员** | `ranking-list-human/{view-list, view-list-ratio, view-list-by-days}` | **`dimension:"seller"` 硬必传**；selectOptions 仅 `orderType`；**无分页/排序** |
| **产品** | `sales-ranking/product-page` + `product-queryTotal` | 带 `pageNo/pageSize/sortField:"warehouseSkuUnitSales"/sortOrder` + `inputOptionsConditionList:[{inputType:"warehouseSku"}]`；selectOptions = `platform/userAccount/warehouse/site/orderType` 5 项 |

- 人员榜 `dimension` 白名单实测：`seller`→1 条、`purchase`→3 条、`develop`→7 条、`productSku`→20 条；`xyz`/空/缺 → **9999**。
- 人员/店铺榜 3 接口共用同一 body；产品榜 `page` 与 `queryTotal`（`pageTotalType=0/1`）。

产品榜基准 body：
```json
{
  "timeCondition": {"timeType":"payTime","timeZone":"+8","startTime":"2026-11-28 00:00:00","endTime":"2026-12-04 23:59:59"},
  "selectOptionsConditionList": [
    {"selectType":"platform","selectValue":[]},
    {"selectType":"userAccount","selectValue":[]},
    {"selectType":"warehouse","selectValue":[]},
    {"selectType":"site","selectValue":[]},
    {"selectType":"orderType","selectValue":[]}
  ],
  "inputOptionsConditionList":[{"inputType":"warehouseSku","inputValue":[]}],
  "currencyCode":"RMB","sortField":"warehouseSkuUnitSales","sortOrder":"desc",
  "pageTotalType":1,"pageNo":1,"pageSize":20
}
```
人员榜基准 body（店铺榜去掉 `dimension` 并换成 3 项 selectOptions）：
```json
{
  "timeCondition": {"timeType":"payTime","timeZone":"+8","startTime":"2026-11-28 00:00:00","endTime":"2026-12-04 23:59:59"},
  "selectOptionsConditionList":[{"selectType":"orderType","selectValue":[]}],
  "currencyCode":"RMB","dimension":"seller"
}
```

### 4.2 逐条件实测结论（三个 tab 绝不共用一套校验）

| 维度 | 缺 `timeCondition` | 缺 `currencyCode` | 非法币种 | `dimension` | `sortField` | `pageTotalType=2` |
|---|---|---|---|---|---|---|
| 人员 | NPE 9999 | 9999 | 9999 | 缺/空/非法 9999 | 额外传被忽略 200 | — |
| 店铺 | NPE 9999 | 9999 | 9999 | 无该字段（传了忽略 200） | — | — |
| 产品 | 200 | **200** | **200** | 无该字段 | **白名单极严**：`saleQty`/`totalRevenue`/`9999` → 9999；`sortOrder='xyz'` → 9999 | **200** |

- `selectValue` / `inputValue` 非数组 → 9999（产品榜 2 例）。
- 其余（缺 sortField/sortOrder/pageNo/pageSize/inputOptions/selectOptions、额外 viewType/dimension、非法 timeType、按月时间、非法 selectType、inputType 变体）全 200。
- **★ 结论**：「产品榜宽容币种」vs「人员/店铺严格币种」正好相反，绝不可共用一套组装校验。

### 4.3 三个 tab 各自的下载（用户强调不可漏）
| tab | `exportType` |
|---|---|
| 店铺 | `RANKING_LIST_USER_ACCOUNT` |
| 人员 | `RANKING_LIST_HUMAN` |
| 产品 | `SALES_RANKING_PRODUCT` |

菜单均「下载当前 / 下载历史」，走 `scs-export-contract.md` 的 mfc 导出中心。文件名：`销售排行榜_{店铺|人员|产品}_YYYYMMDDHHMMSS.xlsx`。

---

## 5. 页面三：多平台利润 - 销售日历

页面路径 `#/report/sales-calendar`。**2 个 tab：订单 / 仓库SKU**；含「日期升序/降序」切换，返回**日期为列的日历矩阵**。

### 5.1 接口清单（每 tab 4 个，共 8 个；Yapi 各漏 1 个）
| tab | 真实端点（`/scs/api/...`） |
|---|---|
| 订单 | `sale-calendar-order/{order, order-detail-date, order-total, order-char}` |
| 仓库SKU | `sale-calendar-sku/{sku, sku-detail-date, sku-total, sku-char}` |

- `*-char` 两接口 Yapi **未收录**；页面 `order-char` 用 `pageNo=0,pageSize=0` 拉全量做图表。
- Yapi 里这些路径带的 `/api/` 前缀是脏数据（实测 `/scs/api/api/...` → `9999 No static resource`）。
- 返回结构：`records[dataId][mappingDate]` 二维矩阵 + `salesAvg` 均值项 + `totalData` 按日总计。

### 5.2 页面基准 body（真实抓包）
```json
{
  "selectOptionsConditionList": [
    {"selectType":"platform","selectValue":[]},
    {"selectType":"userAccount","selectValue":[]},
    {"selectType":"site","selectValue":[]},
    {"selectType":"warehouse","selectValue":[]},
    {"selectType":"orderType","selectValue":[]}
  ],
  "timeCondition":{"timeType":"payTime","timeZone":"+8","startTime":"2026-11-28 00:00:00","endTime":"2026-12-04 23:59:59"},
  "inputOptionsConditionList":[{"inputType":"platformSku","inputValue":[]}],
  "currencyCode":"RMB","sortField":"orderCount","sortOrder":"desc",
  "pageTotalType":"1","pageNo":1,"pageSize":20,"convertOrder":"1"
}
```
- ★ **`pageTotalType` 是字符串 `"1"`**、`convertOrder` 是字符串 `"1"`（品类分析是数字，严禁套用）。
- 仓库SKU tab 的 `selectOptionsConditionList` **多一项 `organizationName`（团队）**，与订单 tab 不同。

### 5.3 逐条件实测结论（最严格）
- 缺 `currencyCode` → 9999；`LOCAL`/`XYZ`/空 → 9999；缺 `timeCondition` → NPE；按月 `yyyy-MM` → 9999；`timeZone='xyz'` → `9999 For input string: "xyz"`。
- `pageTotalType`：`"1"/"0"/1/0/"2"/""/空` 全 200，仅 `'xyz'` → 9999（Integer 反序列化失败）。
- `convertOrder`：`"1"/"2"/"3"/"xyz"/""/1/2` **全 200**，仅影响日期升降序展示，不报错。
- `sortField` 白名单：`saleQty`/`9999` → 9999；`sortOrder='xyz'` → 9999；缺 sortField/sortOrder 200。
- 缺 `convertOrder` / `pageTotalType` / `pageNo` / `pageSize` / `selectOptions` / `inputOptions` 全 200。
- `selectValue` / `inputValue` 非数组 → 9999。
- 超过 6 个月时间窗、脏路径、两 tab 的额外 `viewType`/`dimension` 均按上表处理。
- 仓库SKU 缺 `organizationName` 条件、缺 currencyCode、缺 convertOrder 等与订单 tab 同规律。

### 5.4 两个 tab 各自的下载
| tab | `exportType` | 额外 body |
|---|---|---|
| 订单 | `SALE_CALENDAR_ORDER` | `"suffix":"ZIP"` |
| 仓库SKU | `SALE_CALENDAR_WAREHOUSE_SKU` | `"suffix":"ZIP"` |

文件名：`销售日历_订单_*.zip` / `销售日历_仓库SKU_*.zip`（历史版 `销售日历_订单（历史）_*.zip`）。

---

## 6. 三方对比总结（Yapi / 页面 / 实测）

| 项 | Yapi 1141 | 生产页面 | HTTP 实测 |
|---|---|---|---|
| 接口数 | 17 | 19（含 2 个 `-char`） | 逐端点真实请求确认 |
| 销售日历路径 | 部分带错 `/api/` 双前缀 | `/scs/api/sale-calendar-{order,sku}/...` | 脏路径 9999 / 真实路径 200 |
| `required` 声明 | 多数标必传 | 页面都传 | **实测大多可缺且 200**，但严格度按功能域分化（见 §2.1 / §3.2 / §4.2 / §5.3） |
| 汇总 | — | 「所有页汇总 / 当前页汇总」 | 品类 `queryTotal ptt=1/0` 数值与页面总计逐项吻合 |
| 下载 | 未收录导出接口 | 「下载当前 / 下载历史」 | mfc 导出 → 下载中心 → OSS，6 枚举全通 |

---

## 7. 专家组装要点（SOP）

1. **先判功能域**：用户问「品类分析 / 排行榜 / 销售日历」→ 走 `/scs/api/**` + 本文 + `scs-export-contract.md`；问「店铺/SKU/运营负责人/订单统计/RMA」→ 走 `/mpp/api/**` + `api-contract.md` / `tab-*.md`。**绝不跨服务套用校验**。
2. **组装复杂 JSON**：以各页面基准 body 为模板，替换 `timeCondition`（最近 7 天默认）、`selectOptionsConditionList`（值的数组）、`inputOptionsConditionList`；按功能域补齐 `dimension`（人员榜）、`convertOrder`（日历）、`pageTotalType` 类型（数字 vs 字符串）。
3. **必带校验**：`selectValue`/`inputValue` 必须是数组；币种按功能域白名单；`sortField`/`sortOrder` 按各功能白名单；日历 `pageTotalType` 不能传非数字字符串。
4. **取数**：品类 `page` + `queryTotal(ptt=0/1)` + `char`；排行榜三维度各自的 3/3/2 个端点；日历要 4 个端点拼日期矩阵。
5. **输出**：数据结果 + 建议 + 行动路径；有下载诉求时按 `scs-export-contract.md` 走唯一链路，返回**当前任务**的 `fileOssUrl`。
6. **红线**：运行时禁 SQL；业务 token 由用户运行时提供、**不进包**（JEV apiKey 另以包内非明文载体内置）；`gic-*` 零交叉。

---

## 8. 排障速查（scs 专属）

| 现象 | 原因 / 行动 |
|---|---|
| `9999` NPE | **scs 缺 `timeCondition` 是 NPE 9999**（mpp 是 200 静默放宽）→ 补完整 `timeCondition` |
| `9999` 人员/店铺/日历 | 缺 `currencyCode` 或非法币种（`LOCAL`/`XYZ`/空）→ 按功能域白名单补 |
| `9999 For input string: "xyz"` | 日历 `timeZone` 必须能 parse 成数字 |
| `9999` Integer 反序列化 | 日历 `pageTotalType='xyz'` → 必须是数字字符串 `"1"`/`"0"` |
| `9999 JSON parse error ... ArrayList` | `selectValue` / `inputValue` 传了非数组 → 改成 `[]` |
| `9999` 非法字段拼 SQL | `sortField`/`sortOrder` 不在该功能白名单 → 换成页面基准值（产品榜 `warehouseSkuUnitSales`、日历 `orderCount`） |
| `9999 No static resource` | 用了 Yapi 脏路径 `/scs/api/api/...` → 去掉多余 `/api/` |
| 品类分析返回 0 条 | 用了按月 `yyyy-MM` 时间窗 → 改成完整 `startTime`/`endTime` |
| `9999 token过期` | 用 `Bearer` + `company` 打了 mfc 导出 → 换回 `x-access-token` + `x-project-token-v2` |
| 401 / 中文鉴权异常 | 必须停下，用户在自己的终端运行 `yecai_secure_call.py configure` 重新录入令牌并更新本机凭据用户级持久文件 |

---

## 9. 已知边界（不得当成已验证）

- scs 源码 8 个导出枚举中 2 个 `*_REAL_TIME`（即时）枚举**生产页面无对应入口**，不得臆造 UI 映射。
- 三页面「点击具体数据 → 详情」行为未单独验证，不要编造详情端点。
- Hologres 库表实读（仅字段字典 / 口径补充，非运行时通道）。
