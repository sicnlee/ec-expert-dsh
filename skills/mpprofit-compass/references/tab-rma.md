# C 多平台利润「RMA」tab 接口契约手册（退款 / 重发 / 退件）

> 【专家包内契约】本文为「多平台利润专家团」运行时参考契约，由生产页面逐条件实测整理；导出能力以 `export-contract.md` 与 SKILL.md 为准（已 15/15 端到端实测）。


> ## ⚠️ 业务隔离声明（最高优先级）
> - 本文件只记录 **ec-saas-mpp（多平台利润）** 自身源码、接口、条件、字段、口径、导出。
> - 严禁写进 `gic-*.md`，严禁把 `gic-*.md`（A 库存罗盘）结论套用到本业务。
> - 运行时**只走 HTTP 接口取数**，不走 SQL；Hologres 仅作字段字典/口径补充。
> - token 因用户而异，一次填写存入包外本地文件、后续优先读取，明文不进任何交付物。

---

## 1. 批次与范围

- **触发指令**：「相同的方式继续查看 RMA tab 页，收集相信所有的接口 RMA 要包含下面的 退款 重发 退件」
- **范围**：生产页面 `#/analysis/platform-profit-analysis` → 第 6 个主 tab `RMA` → 3 个子 tab **退款 / 重发 / 退件**
- **方法**：Yapi project/1134 复核 → `ec-saas-mpp` 源码逐个文件精读 → browser-skill 页面抓包 → 直连真实请求矩阵 → 三方对照
- **规模**：436 主矩阵 + 133 补验 + 12 追加补验 = **581 个真实用例**；20 条结论；581 用例验证档案（不随专家包分发）
- **导出已于生产 15/15 端到端实测成功**（见 `export-contract.md`）

---

## 2. 接口清单（全部）

### 2.1 网关 `mpp-api` 暴露的 HTTP 端点（14 个 + 1 公共 = 15）

| 子 tab | 端点 | 方法 | Yapi | 说明 |
|---|---|---|---|---|
| 退款 | `/mpp/api/rma-refund/queryPage` | POST | ✅ 124971 | 分页列表 |
| 退款 | `/mpp/api/rma-refund/queryTotal` | POST | ✅ 124999 | 汇总 |
| 退款 | `/mpp/api/rma-refund/queryDetail` | POST | ❌ | **导出明细查询**（HTTP 层可直调，200） |
| 退款 | `/mpp/api/rma-refund/queryExportTotal` | POST | ❌ | **导出汇总查询**（HTTP 层可直调，200） |
| 退款 | `/mpp/api/rma-refund/selectCurrencyList` | POST | ❌ | 币种下拉（含特殊值 `RMA`）；页面未调用 |
| 退款 | `/mpp/api/rma-refund/queryStatus` | POST | ❌ | 状态下拉（查宽表 distinct）；页面未调用 |
| 重发 | `/mpp/api/rma-resend/queryPage` | POST | ✅ 124979 | 分页列表 |
| 重发 | `/mpp/api/rma-resend/queryTotal` | POST | ✅ 125003 | 汇总 |
| 重发 | `/mpp/api/rma-resend/queryDetail` | POST | ❌ | 导出明细查询（200） |
| 重发 | `/mpp/api/rma-resend/queryExportTotal` | POST | ❌ | 导出汇总查询（200） |
| 重发 | `/mpp/api/rma-resend/queryStatus` | POST | ❌ | 状态下拉；页面未调用 |
| 退件 | `/mpp/api/rma-return/queryPage` | POST | ✅ 125007 | 分页列表 |
| 退件 | `/mpp/api/rma-return/queryTotal` | POST | ✅ 125011 | 汇总 |
| 退件 | `/mpp/api/rma-return/getRmaReturnDataResourceList` | **GET** | ❌ | **无 body**，返回 3 个数据源 |
| 公共 | `/mpp/api/common/rmaStatus/list` | POST | ❌ | 按 `pageType` 返回状态枚举全量 |

- **Yapi 仅收录 6 个**（各 tab 的 `queryPage`/`queryTotal`），**漏 8 个**。
- `Urls.java`（Facade 层 `mpp-hologres`）三个 RMA 模块都定义 5~6 个方法，但 `mpp-api` 的退件 Controller **只暴露 3 个**；退件的 `queryDetail`/`queryExportTotal`/`queryStatus` 仅供导出 Handler 内部 Feign 调用，HTTP 直连返回 `9999 No static resource`。

### 2.2 页面初始化请求（与业务接口同批必带）

| 子 tab | 请求数 | 端点序列 |
|---|---|---|
| 退款 | 5 | `/mpp/api/common/rmaStatus/list`(`pageType=RmaRefund`) → `/hub/api/common/userAccount/list` → `/hub/api/common/select/list`(`pageType=RmaRefund`) → `rma-refund/queryTotal` → `rma-refund/queryPage` |
| 重发 | 6 | `common/rmaStatus/list`(`RmaResend`) → `userAccount/list` → `select/list`(body `{}`) → `/hub/api/page-columns/getConfig`(`pageKey=rmaResend`) → `rma-resend/queryTotal` → `rma-resend/queryPage` |
| 退件 | 7 | **GET** `rma-return/getRmaReturnDataResourceList` → `common/rmaStatus/list`(`RmaReturn`) → `userAccount/list` → `select/list`(body `{}`) → `getConfig`(`pageKey=rmaReturn`) → `rma-return/queryTotal` → `rma-return/queryPage` |

- `pageKey` 分别是 `rmaRefund` / `rmaResend` / `rmaReturn`。
- `/hub/api/common/select/list` 退款带 `{"pageType":"RmaRefund"}`，重发/退件带 `{}`。
- 退款初始化**未**调 `getConfig`（页面缓存/前序已取）；补验直连 `pageKey=rmaRefund` 返回了已保存的列配置，重发/退件返回 `{pageKey:null,pageValue:null,sortValue:null}`。

---

## 3. 页面功能地图与基准 body

### 3.1 页面形态
- RMA 是**主 tab 下再套 3 个子 tab 按钮**（`退款` / `重发` / `退件`），不是 3 个独立主 tab。
- 三个子 tab 都是**列表页**，列不同：
  - 退款：平台 / 店铺 / 仓库 / RMA创建时间 / RMA退款时间 / 退款状态 / 仓库SKU\|数量 / 币种 / 退款金额 / 退款原因
  - 重发：RMA创建时间 / RMA发货时间 / 重发单号 / 仓库SKU\|数量 / 币种 / FBA费用 / 采购成本 / 采购运费 / 采购税费 / 头程成本 / 头程税费 / 派送运费 / 包材成本 / 总成本
  - 退件：平台 / 店铺 / 仓库 / RMA创建时间 / 仓库SKU\|数量 / 状态 / 原因 等
- 查询条件：平台 / 店铺 / 仓库属性 / 仓库 / **状态** / 币种 / 时间(类型下拉+区间) / **单号输入** / 仓库SKU 输入；`确 定` 提交；`自定义列`、`下载`、`所有页总计` 汇总下拉。
- 时间类型下拉（重发实测）：`RMA创建时间` / `RMA审核时间` / `RMA发货时间` / `原订单付款时间`。

### 3.2 页面基准 body（三 tab 结构一致、枚举不同）

```json
// 退款 queryPage / queryTotal 共用
{
  "selectOptionsConditionList": [
    {"selectType":"platform","selectValue":[]},
    {"selectType":"userAccount","selectValue":[]},
    {"selectType":"warehouse","selectValue":[]},
    {"selectType":"warehouseVirtual","selectValue":[]},
    {"selectType":"refundStatus","selectValue":[]}
  ],
  "inputOptionsConditionList": [
    {"inputType":"refundBillNo","inputValue":[]},
    {"inputType":"warehouseSku","inputValue":[]}
  ],
  "timeCondition": {"timeType":"createTime","startTime":"2026-11-28 00:00:00","endTime":"2026-12-04 23:59:59"},
  "currencyCode": "RMB",
  "sortField": "rmaCreateDate",
  "sortOrder": "desc",
  "pageTotalType": "1",
  "pageNo": 1,
  "pageSize": 20
}
```

```json
// 重发：selectType 第 5 项换成 orderStatus；inputType 换成 resendBillNo / warehouseSku
// sortField 仍 rmaCreateDate；pageTotalType 仍字符串 "1"
// 退件：selectType 6 项（returnStatus + dataResource）；inputType returnBillNo / warehouseSku
// sortField 换成 roAddTime；pageTotalType 换成 **数字 1**
```

**组装铁律**：三个子 tab **必须各用各的 `selectType` / `inputType` / `sortField` / `pageTotalType` 类型**，严禁共用一套。

---

## 4. ★ 点击具体数据 → 详情（用户点名不可漏，重点结论）

**RMA 三个子 tab 全部【没有点击详情交互】**，这是与前 5 个 tab 最大的差异。

| 子 tab | 实测点击对象 | 网络请求 | 抽屉/弹窗 |
|---|---|---|---|
| 退款 | 平台 / 店铺 / RMA创建时间 / RMA退款时间 / 仓库SKU\|数量 / 状态 等单元格 | **0** | 无 |
| 重发 | 平台 / 店铺 / RMA创建时间 / RMA发货时间 / **重发单号 `sku_copy` 复制组件** / 仓库SKU\|数量 | **0** | 无 |
| 退件 | 平台 / 店铺 / 仓库 / RMA创建时间 / 仓库SKU\|数量 / 状态 / 原因 | **0** | 无 |

实证依据：
1. 逐单元格打 `data-mpp-rma` 标记后真实点击，`window.top.__mppRmaShared` 始终为 0；
2. 全量检测 `[class*=drawer|dialog|modal|popup]` 与 toast 均为空；
3. 表格内无「详情 / 查看 / 明细」字样，无蓝色详情链接；`sku_copy` 是**复制组件**（带 `row-hover-icon-wrap` 复制图标），不是详情入口；
4. 截图 `shot_resend.png` 确认「重发单号」列是普通文本 + 复制图标；
5. 源码侧无详情端点——`queryDetail` 是**导出明细查询**（返回 `PageResult<...DetailExportVo>`），不是点击详情。

> 对照：SellerSKU / 仓库SKU / 运营负责人 = **0 请求纯前端抽屉**（数据来自 `page records`）；订单统计 = **1 请求** `POST /order-statistic/detail`。RMA 是第三种形态：**既无请求也无抽屉**。

---

## 5. ★ 默认模式 / 时间条件（最危险的坑）

### 5.1 缺时间条件 → 200 但静默放宽（**不 NPE**）

与订单统计（`OrderStatisticController` 首行 `timeCondition.setConverted(false)` 无判空 → 缺对象即 `9999 NPE`）**完全不同**：RMA 三个 Mapper 都用 `<if test="dto.timeCondition != null">` 判空。

| 条件 | 退款 total | 重发 total | 退件 total |
|---|---|---|---|
| 基准（createTime + 完整区间） | 29 | 29 | 1 |
| **完全不传 `timeCondition`** | **2770** | **912** | **19** |
| `timeCondition={}` | 2770 | 912 | 19 |
| 缺 `startTime` | 2770 | 912 | 19 |
| 缺 `endTime` | 29 | **912** | 1 |

- 退款/退件缺 `endTime` 仍带 `startTime >=` 下界，故不放宽；重发的时间条件是 `startTime != '' AND endTime != ''` 整体判断，缺任一即整段不拼 → 全量。
- **专家组装必须强制校验 `timeCondition.timeType` + `startTime` + `endTime` 三者齐全**，否则会静默返回全公司全历史数据。

### 5.2 `timeType` 是白名单 `<choose>` + `otherwise` 兜底，**不是 Yapi 描述的 4 值枚举**

| 子 tab | 合法 `when` | 物理列 | `otherwise` / 非法值 |
|---|---|---|---|
| 退款 | `payTime` | `rma_date_paid_platform` | `rmap_sync_time` |
| 退款 | `auditTime` | `rma_verify_date` | 同上 |
| 退款 | `createTime` | `rma_create_date` | 同上 |
| 重发 | `payTime` | `rma_refrence_paid_platform` | `rs_date_warehouse_shipping` |
| 重发 | `auditTime` | `rma_verify_date` | 同上 |
| 重发 | `createTime` | `rma_create_date` | 同上 |
| 退件 | `payTime` | `ro_date_paid_platform` | **无 otherwise**（非法值不加时间条件→全量） |
| 退件 | `auditTime` | `ro_confirm_time` | 同上 |
| 退件 | `createTime` | `ro_add_time` | 同上 |
| 退件 | `completeTime` | `ro_complete_time` | 同上 |

实测条数（基准区间）：

| `timeType` | 退款 | 重发 | 退件 |
|---|---|---|---|
| `createTime` | 29 | 29 | 1 |
| `auditTime` | 29 | 29 | 1 |
| `completeTime` | 23 | 19 | 1 |
| `payTime` | 0 | 2 | 0 |
| `shipTime` / `refundTime` / `ILLEGAL` | 23 | 19 | 19 |

> ⚠️ **Yapi 的 `timeType` 语义描述整体错位**：例如退款 Yapi 写「`payTime` - RMA创建时间」实际是**原订单付款时间**，「`createTime` - RMA退款时间」实际是 **RMA创建时间**，且 Yapi 列出的 `refundTime` 源码根本不存在（落 otherwise）。一律以源码 + 实测为准。

---

## 6. ★ 组装坑全集（581 用例实证）

### 6.1 会报 `9999` 的硬错误（专家必须拦截）

| 场景 | 现象 | 根因 |
|---|---|---|
| 缺 / `null` / 空串 / 非法 `currencyCode` | `9999` | `CurrencyFieldEnum.valueOf()` 抛 `No enum constant`；退款/重发 `queryTotal` 也会 |
| `currencyCode="RMA"` | `9999 No enum constant ...RMA` | 页面退款下拉里的特殊值「订单退款币种」**不能**作为查询币种传入 |
| `sortField` 非法值或空串 | `9999 SQL syntax error at or near "desc"` | 白名单 `<choose>` 无匹配 → `order by desc, ...` 或空 `order by` |
| `sortOrder` 非法值 | `9999` | `${dto.sortOrder}` 直拼 SQL |
| `selectValue` / `inputValue` 传字符串 | `9999 JSON parse error: Cannot construct instance of java.util.ArrayList` | DTO 期望 `List<String>` |
| `refundStatus` / `returnStatus` 传非数字字符串 | `9999 invalid input syntax for integer` | Mapper 用 `#{value}::integer` 强转 |
| `pageTotalType` 传非数字字符串 | `9999 Cannot deserialize value of type Integer` | DTO 是 `Integer` |
| `pageSize=-1` | `9999` | 负 limit |
| `viewType` 传字符串 | `9999`（DTO 期望数组） | 与订单统计一致；RMA 不用 viewType |
| 退件直连 `queryDetail` / `queryExportTotal` / `queryStatus` | `9999 No static resource` | Controller 未暴露 |

### 6.2 静默放宽 / 被忽略（200，最易误判）

- 缺 `timeCondition` / 空对象 / 缺 `startTime` → 见 §5.1（**最危险**）。
- `timeType` 非法值 → 落 `otherwise` 兜底列，条数变化但不报错。
- `selectOptionsConditionList` / `inputOptionsConditionList` 缺失 / `null` / 空数组 → 200，条件不生效。
- 非法 `selectType` / `inputType` → 200，条件被忽略。
- `selectValue=[]`（空数组）→ 200，`size()>0` 判断不成立，条件不生效。
- `inputValue=[]` → 200，条件不生效。
- `dimension` / `exactInputMatch` / `unknownField` → 200，被忽略（RMA 无这些语义）。
- **`sortFiled`（Yapi 退款的拼写错误）** → 200 且**被完全忽略**（不排序、走默认 `rma_id desc`）。必须用 `sortField`。
- `pageNo`/`pageSize` 传字符串 → 200 被兼容；`pageTotalType` 传 `"0"`/`"1"`/`"2"` 字符串 → 200 被兼容（Java Integer 反序列化）。
- `pageNo=0/-1/9999`、`pageSize=0/50` → 200。

### 6.3 `pageTotalType` 三 tab 行为不同

| 子 tab | `=1` | `≠1`（0/2/3/-1/null） |
|---|---|---|
| 退款 | 所有页汇总 `91643.686` | 当前页前 20 条求和 `60099.386`（稳定、可复现） |
| **重发** | 所有页汇总 `24262.088`（稳定） | **结果不稳定！** 见 §6.4 |
| 退件 | `3111.906` | `3111.906`（仅 1 条数据，无法区分） |

### 6.4 ★ 重发「当前页汇总」结果不可复现（最重要的坑）

`RmaResendMapper.xml` 的 `getRmaResendAmountTotalResult`：

```xml
from (
  <include refid="getRmaResendTempResult1"/>
  <if test="dto.pageTotalType == null or dto.pageTotalType != 1">
    <include refid="limitCondition"/>   <!-- limit #{pageSize} OFFSET #{pageNo}*#{pageSize}-#{pageSize} -->
  </if>
) detail
group by rma_cost_currency
```

子查询 **`getRmaResendTempResult1` 无 `ORDER BY` 就套 `LIMIT`**，Hologres 并行扫描行序不稳定 → 同一 body 连跑 6 次得到 6 个不同的采购成本汇总：

```
17140.267 / 20511.171 / 18128.134 / 15165.982 / 16097.797 / 19003.993
```

只有 `pageTotalType=1`（不加 limit、全量 sum）稳定为 **24262.088**。
**专家结论：重发 tab 只取所有页汇总，禁止用当前页汇总。**

---

## 7. 查询条件字典（逐 tab）

### 7.1 `selectType`（下拉）

| 值 | 退款 | 重发 | 退件 | 物理列 | 备注 |
|---|---|---|---|---|---|
| `platform` | ✅ | ✅ | ✅ | `rma_platform` / `rs_platform` / `ro_platform` | |
| `userAccount` | ✅ | ✅ | ✅ | `*_user_account` | |
| `warehouse` | ✅ | ✅ | ✅ | `*_warehouse_code` | 空值统一归 `--` 占位（`COALESCE(...)` IN ('ec_empty','') → '--'） |
| `warehouseVirtual` | ✅ | ✅ | ✅ | `*_warehouse_virtual` | 同上占位 |
| `refundStatus` | ✅ | — | — | `rma_status` | `#{value}::integer` 强转；枚举 0/1/2/3/4/5/7 |
| `orderStatus` | — | ✅ | — | `rs_order_sell_status` | 字符串，不强转；枚举 0~7 |
| `returnStatus` | — | — | ✅ | `ro_status` | `::integer` 强转；枚举 0/1/2/3/4 |
| `dataResource` | — | — | ✅ | `data_source` | 1 RMA退货 / 2 ozon商品销售报告 / **3 Wildberries每周销售报告** |

- 真实值实测条数（基准区间）：退款 `platform=amazon`→22、`userAccount=Yeego_US_US`→12、`warehouse=EWR-LG-19-US`→6；重发 `platform=lowes3p`→2、`orderStatus=4`→20；退件各值均→1（仅 1 条数据）。
- **`warehouseVirtual=第三方` 不过滤**（29/29/1 全量），因为源码把空值归 `--` 而真实值非 `--`。

### 7.2 `inputType`（输入）

| 值 | 退款 | 重发 | 退件 | 匹配方式 |
|---|---|---|---|---|
| `warehouseSku` | ✅ | ✅ | ✅ | 单值 `LIKE '%v%'`，多值 `IN` |
| `productTitle` | ✅ | ✅ | ✅ | 同上 |
| `productStyle` | ✅ | ✅ | ✅ | 同上 |
| `refundBillNo` | ✅ | — | — | 退款原订单号 |
| `resendBillNo` | — | ✅ | — | 重发单号 |
| `resendOriBillNo` | — | ✅ | — | 重发原单号 |
| `returnBillNo` | — | — | ✅ | 退件原单号 |
| `returnTrackNo` | — | — | ✅ | 退件跟踪号 |

- **单值用 LIKE、多值用 IN**（Mapper 按 `inputValue.size()==1` 分支），多值之间是 `IN` 精确匹配（退款/重发/退件 `productStyle` 传空串返回 29/25/0 等全量或空）。
- 实测：`resendBillNo=WEC0432611290066`→1 条、`warehouseSku=CLF-BD-106WA1EQ/HC-US`→1 条。

### 7.3 `sortField` 白名单（实测 asc/desc 均生效）

| 子 tab | 合法值 | 物理列 |
|---|---|---|
| 退款 | `rmaCreateDate` / `rmaVerifyDate` / `rmapSyncTime` / `rmaDatePaidPlatform` | `rma_create_date` / `rma_verify_date` / `rmap_sync_time` / `rma_date_paid_platform` |
| 重发 | `rmaCreateDate` / `rmaVerifyDate` / `rsDateWarehouseShipping` | `rma_create_date` / `rma_verify_date` / `rs_date_warehouse_shipping` |
| 退件 | `roAddTime` / `roConfirmTime` / `roDatePaidPlatform` / `roCompleteTime` | `ro_add_time` / `ro_confirm_time` / `ro_date_paid_platform` / `ro_complete_time` |

- 退款 `orderFields` 末尾恒带 `rma_id desc`、退件恒带 `ro_id desc`；非法 `sortField` 会导致 `order by desc, rma_id desc` 语法错误。
- 重发 `orderFiled` 整个包在 `<if test="dto.sortField != null and dto.sortOrder != ''">` 内，**无兜底排序列**，`sortField` 空串也会 9999。

### 7.4 币种 `currencyCode`

- 合法 6 值：`RMB` / `USD` / `EUR` / `GBP` / `JPY` / **`AUD`**（AUD 合法，与 A 库存罗盘不可用形成隔离实证）。
- 退款币种下拉 `/rma-refund/selectCurrencyList` 额外返回特殊值 `RMA`（「订单退款币种」），但**它不能作为 `currencyCode` 传入查询接口**（`9999 No enum constant`）。
- 缺 / 空 / 非法 → `9999`（与前面 tab「缺 currencyCode 200 静默按付款币种」**不同**，RMA 更严格）。

### 7.5 状态下拉两套口径（不可混用）

| 端点 | 来源 | 退款 | 重发 | 退件 |
|---|---|---|---|---|
| `/mpp/api/common/rmaStatus/list` | `RmaStatusEnum` 枚举全量 | 7 个(0/1/2/3/4/5/7) | 8 个(0~7) | 5 个(0~4) |
| `/rma-refund/queryStatus`、`/rma-resend/queryStatus` | 宽表 `distinct` | 实测仅 3 个(1/2/3) | 源码限定 4 个(2/3/4/6) | 未暴露 |

- 页面用公共端点 `/common/rmaStatus/list`；遗留模块端点未被页面调用，且**必须显式传 `companyCode=ntaycoe`** 才返回数据（`ntaycoee` 页面埋点值无效）。
- 非法 / 空 `pageType` → `data:""`（不是空数组）。

---

## 8. Yapi 字段缺口（精确比对）

| 接口 | Yapi 字段数 | 实测字段数 | 差异 |
|---|---|---|---|
| `/rma-refund/queryPage` records | 38 | **39** | 实测多 `rmaWarehouseVirtual` |
| `/rma-resend/queryPage` records | 40 | 40 | 一致 |
| `/rma-return/queryPage` records | 38 | 38 | 一致 |
| 三个 `queryTotal` data | 3 / 11 / 8 | 3 / 11 / 8 | 一致 |

请求体层面的 Yapi 问题（**一律以页面/源码/实测为准**）：

| Yapi 写法 | 实测结论 |
|---|---|
| 退款 `queryPage`/`queryTotal` 写 `sortFiled` | **拼写错误**，页面/源码都是 `sortField`；传 `sortFiled` 被忽略 |
| 退款 `pageNo`/`pageSize` 声明 `string` | 页面传 number；两者都被兼容 |
| 重发 `queryTotal` 的 `pageTotalType` 声明 `string` | 页面传 number（退款/重发页面传字符串 `"1"`，退件传数字 `1`）；两者都被兼容 |
| 各 `timeCondition` 的 `required:[timeType,startTime,endTime]` | 实测全可缺且 200（但静默放宽，见 §5.1） |
| 各接口顶层 `required` 夸大（含 `sortField`/`sortOrder`） | 实测多数可缺且 200 |
| `timeType` 枚举与语义描述 | 与源码物理列不符，见 §5.2 |
| 退件 `dataResource` 只写 2 个值 | 实测 **3 个**（漏 `3 Wildberries每周销售报告`） |
| 退件 `returnStatus` 与 `dataResource` 写在同一 `selectType` 描述 | 实际是两个独立 `selectType` |
| Yapi 未收录 | `queryDetail` / `queryExportTotal` / `selectCurrencyList` / `queryStatus` / `getRmaReturnDataResourceList` / `/common/rmaStatus/list` |

---

## 9. 数值互校

| 子 tab | 当前页前 N 条求和 | `queryTotal(pt=0)` | `queryTotal(pt=1)` 所有页 |
|---|---|---|---|
| 退款（退款金额） | 前 20 条 `60099.386` | `60099.386` ✅ | `91643.686` |
| 重发（采购成本） | 前 20 条 `14114.809` | **不稳定**（§6.4） | `24262.088` |
| 退件（采购成本） | 1 条 `3111.906` | `3111.906` ✅ | `3111.906` |

- 重发「当前页求和」≠「所有页汇总」且当前页汇总不可复现，因重发口径含 `CostMethodProvider.fillProfitCostMethod()`、未出库成本、五项成本字段聚合，不能与列表简单相加。
- 退款 `queryTotal` 返回 `rmapWarehouseAmountTotalPriceTotal`；重发返回 11 个 `*Total` 字段；退件返回 8 个 `*Total` 字段（含 `warehouseSkuManagementCostTotal` 管理费）。

---

## 10. 源码依据（源码精读）

| 层 | 文件 |
|---|---|
| Controller | `RmaRefundController`（6 端点）、`RmaResendController`（5）、`RmaReturnController`（3）、`MppCommonSelectController`（`/common/rmaStatus/list`） |
| API Service | `RmaRefundAPIServiceImpl` / `RmaResendAPIServiceImpl` / `RmaReturnServiceImpl`（退件 Service 有 `queryDetail`/`queryExportTotal`/`queryStatus` 但 Controller 未暴露）、`MppCommonSelectAPIServiceImpl` |
| Facade / URLs | `RmaRefundFacadeImpl` / `RmaResendFacadeImpl` / `RmaReturnFacadeImpl`、`facade/api/Urls.java` |
| Hologres Service | `RmaRefundServiceImpl`（`queryPage` 二次查 `querySkuAndNum` 塞 `skuList`）、`RmaResendServiceImpl`（`CostMethodProvider` + `querySkuAndPatch` + 批次号 Map）、`RmaReturnHologresServiceImpl`（`parseReceivingCodeList` 解析出库批次） |
| Mapper.xml | `RmaRefundMapper.xml`(713 行) / `RmaResendMapper.xml`(约 1000 行) / `RmaReturnMapper.xml`(约 900 行) |
| 枚举 | `RmaStatusEnum`（退款 7 / 重发 8 / 退件 5）、`RmaReturnDataResourceEnum`（3 值）、`MppExportTypeEnum`（RMA 6 项） |
| 导出 Handler | `RmaRefundExportHandler` / `RmaRefundTotalExportHandler` / `RmaResendExportHandler` / `RmaResendTotalExportHandler` / `RmaReturnExportHandler` / `RmaReturnTotalExportHandler`（均 `ExportHelper.queryAllPages` + `HeaderInfoTransUtil.buildRmaDynamicTableHeader`） |
| DTO | `SearchConditionDto`（含 `viewType` 为数组、`exactInputMatch`、`dimension` 等；RMA 不用这些） |
| 切面 | `@AutoFillFields` 仅用于 `OperationsManagerController` / `SellerSkuController` / `WarehouseSkuController`；**RMA 三个 Controller 均未挂** |

**导出枚举 6 个**：`RMA_REFUND` / `RMA_REFUND_TOTAL` / `RMA_RESEND` / `RMA_RESEND_TOTAL` / `RMA_RETURN` / `RMA_RETURN_TOTAL`。明细 Handler 调 `facade::queryDetail`，汇总 Handler 调 `facade::queryExportTotal`。**6 个枚举均已完成端到端实测成功**（见 `export-contract.md`）。

---

## 11. 六 tab 差异对照（严禁共用一套组装校验）

| 维度 | 店铺 | SellerSKU | 仓库SKU | 运营负责人 | 订单统计 | **RMA 退款/重发/退件** |
|---|---|---|---|---|---|---|
| 页面形态 | 图表概览 | 列表 | 列表 | 列表 | 订单级列表 | **主 tab 下 3 子 tab 列表** |
| 业务端点数 | 4 | 2 | 2 | 2 | 4 | **14 + 1 公共** |
| Yapi 收录 | 3/4 | 2 | 2 | 2 | 3/4 | **6/15** |
| 共用同一 body | 否 | 是 | 是 | 是 | 是 | **是（page 与 queryTotal 共用，但 3 子 tab 枚举各不相同）** |
| `viewType` | 必传，缺/空/非法 500 | 可选 | 可选 | 切面兜底 8 维度 | 传字符串 9999 | **不用；传字符串仍 9999（DTO 数组）** |
| 缺 `currencyCode` | 500 | 200 | 200 | 200 | 200 静默 | **9999（三个子 tab 均严格）** |
| 缺 `timeCondition` 对象 | — | 静默放宽 | 静默放宽 | 静默放宽 | **9999 NPE** | **静默放宽（29→2770 / 29→912 / 1→19），不 NPE** |
| `timeType` | — | — | — | — | 默认/精确模式 | **白名单 `<choose>` + otherwise 兜底，Yapi 语义错位** |
| `sortField` | 非法 500 | 非法 9999 | 非法 9999 | 连 VO 驼峰也 9999 | 直拼 SQL 9999 | **白名单 `<choose>` 映射，非法/空串 9999；`${sortOrder}` 仍直拼** |
| `pageTotalType` | 影响 records | 只作用 queryTotal | 只作用 queryTotal | 只作用 queryTotal | 只作用 queryTotal | **退款 pt=0 稳定；★重发 pt≠1 结果不可复现** |
| 点击详情 | — | 商品利润抽屉/0 请求 | 产品利润抽屉/0 请求 | 负责人利润抽屉/0 请求 | 订单详情/1 请求 | **★ 三个子 tab 全部 0 请求且无抽屉** |
| 导出 `exportType` | `USER_ACCOUNT*` | `SELLER_SKU` | `WAREHOUSE_SKU` | `OPERATIONS_MANAGER` | `ORDER_STATISTIC*` | **RMA 6 个（3 明细 + 3 汇总）** |
| 币种 AUD | 合法 | 合法 | 合法 | 合法 | 合法 | **合法；另有下拉特殊值 `RMA` 但不可作查询币种** |
| 公司代码 | — | — | — | — | — | **遗留状态端点须显式 `companyCode=ntaycoe`** |

---

## 12. 仍未接触（见 `export-contract.md`）

- 导出端到端链路 `/hub/export/export/executeExport` → 下载中心 `fileOssUrl` → OSS 已于**生产 15/15 实测成功**（见 `export-contract.md`）
- Hologres 库表实读（仅作字段字典/口径补充，非运行时查数通道）
- 其余能力由本专家团按 SKILL.md 路由编排，无需额外生成步骤。


---

> 配套验证档案：验证档案（不随专家包分发）（**581 个真实用例** + 20 条结论 + Yapi 字段比对 + 数值互校；档案不随专家包分发）。
> 前 5 批手册与验证档案：`mpprofit-api-contract.md` / `-sellersku.md` / `-warehousesku.md` / `-operationsmanager.md` / `-orderstatistic.md`。
