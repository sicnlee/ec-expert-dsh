# 结算利润（mpf）导出契约

> **状态：v1.3.0（2026-12-10 修订）** —— 两轮端到端实测：
> - **第一轮（2026-12-08）**：脱离浏览器直连 API，`executeExport → 下载中心轮询 → 下载 OSS → openpyxl 校验行数与表头`，跑通 11 个 `exportType`。
> - **第二轮（2026-12-10）**：通过生产页面**逐个真实点击 7 个 tab 共 19 个下载/导出按钮**，全部走到下载中心并拿到 `fileOssUrl`，补齐「页面按钮 → 请求 → 下载中心记录 → OSS 直链」的按钮级映射，**并纠正了本手册此前的 4 个枚举名错误与「导出不可用」误判**。
>
> 来源：`ec-saas-mpf/.../enums/ExportTypeEnum.java`（枚举）+ `ec-saas-hub/.../enums/ExportTypeEnum.java`（hub 白名单）+ 前端 bundle `sr3-index2.js`（`exportType` 常量 / `Qi` / `bT` / `q3` 源码级反查）+ 两轮生产实测。
>
> ⚠️ **业务隔离**：本文只适用于 **D 结算利润（`/mpf/api/**` 七页签）**。C 多平台利润的导出枚举（`MppExportTypeEnum` 15 项 + scs 6 项）、文件名前缀 `多平台利润_`、`systemCode` 与 D 完全不同，**严禁互相套用**。D 的文件名前缀是 `结算利润_` / `结算报告_` / `费用项目映射_`。

---

## 0. 一句话结论

- **唯一可用入口**：`POST /hub/export/export/executeExport`（`--host datacenter`），其余候选全部 404。
- **15 个 `exportType` 页面导出枚举全部可用**，覆盖 **7 个 tab 的 19 个下载/导出按钮**（11 个汇总/明细 + 4 个 `SETTLEMENT_*`）。
- ★ **结算报告、费用项目映射两个页签的导出是【可用】的**，真实枚举带 `SETTLEMENT_` 前缀。本手册旧版误写为 `REPORT` / `REPORT_BILL` / `EC_FEE_ITEM` / `PLATFORM_FEE_ITEM`，用错名提交才报「未配置的导出类型」，由此得出了错误的「hub 未注册、不可用」结论。**该结论已作废**，详见 §6。
- **明细类导出必须传 `timeCondition.dateType`**（`day` / `month`），否则任务必失败，且报错信息只有一句「导出任务执行失败」，极难定位。
- **导出统一走下载中心**：`executeExport` 只返回 32 位 `uniqueId`（任务 ID，不是文件）；必须再查下载中心任务，完成后 `fileOssUrl` 才有值。

---

## 1. 两轮实测的关系（不要混为一谈）

| 层 | 内容 | 落点 |
|---|---|---|
| **API 级契约** | 直连 `executeExport` 的最小请求体、必填项、返回外壳、`dateType` 陷阱、下载中心轮询 | 本文 §3 / §4 / §5 |
| **页面按钮级契约** | 哪个 tab 的哪个按钮 → 哪个 `exportType` → 是否带 `dimension` / `suffix` → 下载中心里的任务名与文件类型 | 本文 §2，以及 `tab-settlement-download-center.md` |
| **逐 tab 查询契约** | 各 tab 的查询条件、汇总/明细双视图、下钻详情、列定义 | `tab-settlement-*.md`（8 份） |

两者互补：用户说「导出 / 下载 / 发我链接」时先看 §2 定位按钮，再按 §4/§5 执行。

---

## 2. 页签 → 按钮 → 枚举：19 项全量映射（第二轮实测，19/19 已完成）

| # | tab | 按钮文案 | `exportType` | `dimension` / `suffix` | 下载中心任务名 | 文件类型 |
|---|---|---|---|---|---|---|
| 1 | 店铺 | 导出（汇总） | `USER_ACCOUNT_GROUP` | — | 店铺汇总 | xlsx |
| 2 | 店铺 | 下载【日期明细】 | `USER_ACCOUNT_DETAIL` | `dimension: null` | 店铺明细 | xlsx |
| 3 | 店铺 | 下载【店铺明细】 | `USER_ACCOUNT_DETAIL` | `dimension: "settlementExportMoreDetail"` | 店铺明细 | xlsx |
| 4 | SellerSKU | 导出（汇总） | `SELLER_SKU_GROUP` | — | SellerSKU汇总 | xlsx |
| 5 | SellerSKU | 下载【日期明细】 | `SELLER_SKU_DETAIL` | `dimension: null` | SellerSKU明细 | xlsx |
| 6 | SellerSKU | 下载【SellerSKU明细】 | `SELLER_SKU_DETAIL` | `dimension: "settlementExportMoreDetail"` | SellerSKU明细 | xlsx |
| 7 | 仓库SKU | 下载【费用明细】 | `WAREHOUSE_SKU_EC_FEE_ITEM_DETAIL` | — | 仓库SKU费用明细 | xlsx |
| 8 | 仓库SKU | 下载【费用汇总】 | `WAREHOUSE_SKU_GROUP` | — | 仓库SKU费用汇总 | xlsx |
| 9 | 仓库SKU | 下载【日期明细】 | `WAREHOUSE_SKU_DETAIL` | `dimension: null` | 仓库SKU明细 | xlsx |
| 10 | 仓库SKU | 下载【仓库SKU明细】 | `WAREHOUSE_SKU_DETAIL` | `dimension: "settlementExportMoreDetail"` | 仓库SKU明细 | xlsx |
| 11 | 负责人 | 汇总-导出 | `MANAGER` | — | 负责人汇总 | xlsx |
| 12 | 负责人 | 明细-下载【日期明细】 | `MANAGER_DETAIL` | `dimension: null` | 负责人明细 | xlsx |
| 13 | 负责人 | 明细-下载【负责人明细】 | `MANAGER_DETAIL` | `dimension: "settlementExportMoreDetail"` | 负责人明细 | xlsx |
| 14 | 订单汇总 | 导出订单汇总 | `ORDER_SUMMARY` | — | 订单汇总 | xlsx |
| 15 | 订单汇总 | 导出订单明细 | `ORDER_SUMMARY_DETAIL` | — | 订单汇总明细 | xlsx |
| 16 | 结算报告 | 按列表格式导出 | **`SETTLEMENT_REPORT`** | **`suffix: "ZIP"`** | 导出列表 | **zip** |
| 17 | 结算报告 | 按账单格式导出 | **`SETTLEMENT_REPORT_BILL`** | **`suffix: "ZIP"`** | 结算报告-导出账单 | **zip** |
| 18 | 费用项目映射 | 平台费用项 | **`SETTLEMENT_PLATFORM_FEE_ITEM`** | — | 费用项目映射-平台费项 | xlsx |
| 19 | 费用项目映射 | 易仓费用项 | **`SETTLEMENT_EC_FEE_ITEM`** | — | 费用项目映射-易仓费项 | xlsx |

> **文案差异（如实记录，未改用户口径）**：用户清单里「负责人·明细」写的是「导出订单汇总 / 导出订单明细」，实测该 tab 是「下载【日期明细】/【负责人明细】」；前者属第 5 tab 订单汇总。按**实际按钮文案**定位，不要按清单字面猜。
>
> **17 个 xlsx + 2 个 zip**（均来自结算报告）。全部 `status=已完成`、`fileOssUrl` 非空。

---

## 3. 完整 `exportType` 枚举（bundle 源码 + 生产实测双重确认）

| 枚举 | 报表名（下载中心 `name`） | 文件名前缀 | 状态 |
|---|---|---|---|
| `USER_ACCOUNT_GROUP` | 店铺汇总 | 结算利润_店铺汇总 | ✅ 实测通 |
| `USER_ACCOUNT_DETAIL` | 店铺明细 | 结算利润_店铺明细 | ✅ 实测通（含 2 个按钮） |
| `SELLER_SKU_GROUP` | SellerSKU汇总 | 结算利润_SellerSKU汇总 | ✅ 实测通 |
| `SELLER_SKU_DETAIL` | SellerSKU明细 | 结算利润_SellerSKU明细 | ✅ 实测通（含 2 个按钮） |
| `WAREHOUSE_SKU_GROUP` | 仓库SKU费用汇总 | 结算利润_仓库SKU费用汇总 | ✅ 实测通 |
| `WAREHOUSE_SKU_DETAIL` | 仓库SKU明细 | 结算利润_仓库SKU明细 | ✅ 实测通（含 2 个按钮） |
| `WAREHOUSE_SKU_EC_FEE_ITEM_DETAIL` | 仓库SKU费用明细 | 结算利润_仓库SKU费用明细 | ✅ 实测通 |
| `MANAGER` | 负责人汇总 | 结算利润_负责人汇总 | ✅ 实测通 |
| `MANAGER_DETAIL` | 负责人明细 | 结算利润_负责人明细 | ✅ 实测通（含 2 个按钮） |
| `ORDER_SUMMARY` | 订单汇总 | 结算利润_订单汇总 | ✅ 实测通 |
| `ORDER_SUMMARY_DETAIL` | 订单汇总明细 | 结算利润_订单汇总明细 | ✅ 实测通 |
| **`SETTLEMENT_REPORT`** | 导出列表 | 结算报告_导出列表 | ✅ **实测通（ZIP）** |
| **`SETTLEMENT_REPORT_BILL`** | 结算报告-导出账单 | 结算报告_导出账单 | ✅ **实测通（ZIP）** |
| **`SETTLEMENT_PLATFORM_FEE_ITEM`** | 费用项目映射-平台费项 | 费用项目映射_平台费项 | ✅ **实测通** |
| **`SETTLEMENT_EC_FEE_ITEM`** | 费用项目映射-易仓费项 | 费用项目映射_易仓费项 | ✅ **实测通** |
| `SETTLEMENT_PLATFORM_FEE_ITEM_TEMPLATE` / `SETTLEMENT_REPORT_IMPORT_TEMPLATE` | 导入模板 | 费用项目映射_* / 结算报告_* | ⚠️ 模板类，走 MFC 通道 `q3`（`exportCategory:"url"` 同步 `window.open` 直出），**不在 19 项页面导出内**、端点未实测触发，仍属挂起。★ **「导入账单」本身已集成**（v1.3.1，见 `tab-settlement-report.md §7`），但它是 `/mpf/api/report-import/upload` 的 multipart 写操作，**不走本文件的 `executeExport` 链路**，别拿导出枚举去套 |

> **不要再猜 SellerSKU / 仓库SKU 归属**：结算利润有自己的一组 `SELLER_SKU_GROUP` / `WAREHOUSE_SKU_GROUP`，与「多平台利润」的 `SELLER_SKU` / `WAREHOUSE_SKU` 是**两套不同的枚举**，文件名前缀也不同（`结算利润_` vs `多平台利润_`）。

---

## 4. 请求契约（实测最小可用 body）

`POST https://datacenter.eccang.com/hub/export/export/executeExport`

```json
{
  "exportType": "USER_ACCOUNT_GROUP",
  "exportCondition": {
    "pageNo": 1,
    "pageSize": 20,
    "timeCondition": {
      "timeType": "settlementTime",
      "dateType": "day",
      "timeZone": "+8",
      "startTime": "2026-12-01 00:00:00",
      "endTime": "2026-12-08 23:59:59"
    },
    "currencyCode": "RMB",
    "selectOptionsConditionList": [],
    "inputOptionsConditionList": []
  }
}
```

- **只要 `exportType` + `exportCondition` 两个字段**即可成功（225 字节级别）。网关/hub 会自行注入 `companyCode`、`userId`、`userAccountList`、`commandDto`、`searchCondition`、`downloadType`、`hideZero`、`pageSize` 等。
- `exportCategory` / `commandDto.isUrl` **传了也不生效**：hub 通道固定走「下载中心模式」，`isUrl` 恒为 false。不要指望同步返回 OSS 链接。
- `currencyCode` 不传或传页面默认的「原币种」→ 跨币种直接相加是废数。**合计必须传 `RMB`**。
- 返回：`{"code":"200","data":"<32位 uniqueId>"}`，**`data` 是下载中心任务 ID，不是文件**。

### 4.1 可选字段：`dimension` 与 `suffix`

| 字段 | 取值 | 用途 |
|---|---|---|
| `dimension` | `null` / `"settlementExportMoreDetail"` | **明细视图专用**：`null` = 「下载【日期明细】」；`"settlementExportMoreDetail"` = 「下载【XX明细】」。两者共用同一个 `*_DETAIL` 枚举，靠此字段区分，**不是靠枚举名** |
| `suffix` | `"ZIP"` | **仅结算报告 2 项**：产出 zip 包而非 xlsx |

### 4.2 ★ 明细类的必填项：`dateType`

`dateType` ∈ `day` / `month`（`DateTypeEnum`）。缺失时后端 `getAllTimes()` 抛 `IllegalArgumentException("时间类型异常")`，被框架包装成 `导出任务执行失败`。

| 类型 | 是否必需 `dateType` | 实测 |
|---|---|---|
| 汇总类（`*_GROUP`、`MANAGER`、`ORDER_SUMMARY`、`SETTLEMENT_*`） | 不必需 | 不传也能成功 |
| 明细类（`*_DETAIL`、`WAREHOUSE_SKU_EC_FEE_ITEM_DETAIL`） | **必需** | 不传 100% 失败；传 `day` / `month` 后 100% 成功 |

> 该字段缺失的失败现象极易误判成「token 失效 / 数据没有 / 功能坏了」——**看到「导出任务执行失败」先查 `dateType`**。第二轮 19 项明细导出均带 `dateType:"month"` + `currencyCode:"RMB"`。

---

## 5. 下载链路（两轮实测一致）

```
① 页面点「下载/导出」→ 前端 Qi({exportCondition, exportType[, dimension][, suffix]})
   POST /hub/export/export/executeExport   → data = <32位 uniqueId>
② window.postMessage({id:"downloadCenterHelper", data:uniqueId}, "*")
   → 外层门户弹通知「下载文件准备中 / 【任务名】已生成，立即下载 / 导出中心」
③ POST --host download|base /api/v1/download-center/task/<uniqueId>   （无 body，轮询）
     ← status: 处理中 → 已完成 / 处理失败；完成后 fileOssUrl 才有值
④ （需要列表时）POST --host download /api/v1/download-center/task
     body {"page":1,"page_size":20,"user_id":<userId>} → data 是任务 list（含 name/status/fileType/fileName/fileOssUrl）
⑤ GET fileOssUrl（带 Expires / OSSAccessKeyId / Signature 的签名直链）→ xlsx / zip
```

- 下载中心两个 host：`--host base`（`base-api.eccang.com`）与 `--host download`（`download-center-api.eccang.com`），两者都能查单任务，`base` 已实测；列表端点走 `download`。
- **`window.postMessage` 的 `downloadCenterHelper`** 是页面与门户通信的固定 id；通知浮层里的「立即下载」等价直接 GET OSS，「导出中心」是跳转链接。
- `fileOssUrl` 是**带签名的完整直链**，直接用标准库 `urllib` / `requests` GET 即可，**不要带任何自定义头**（带 `Content-Type` 会 403）。
- 文件落在 `erp-fms-sz.oss-cn-shenzhen.aliyuncs.com/<companyCode>/<模块>/<报表名>/<文件名>`；**签名有时效（`Expires` unix 秒），过期需重新导出**，绝不在包内固化历史直链。
- 轮询节奏：汇总类 10~20 秒内完成；明细类（含按天循环查库）30~90 秒。建议 10 秒一次、上限 10 分钟。
- ★ **账号体系红线**：导出任务与下载中心必须**同一登录账号**，跨账号看不到任务；入口 `<entryId>` / `<companyCode>` / `<userId>` 由当前会话与 `userinfo` 提供，运行时**不得硬编码**。
- `Qi`（HUB 通道）用于 15 个业务导出；`bT`（`Qi` 别名）用于结算报告/费用项目映射 4 个；`q3`（MFC 通道，同步直出）仅用于导入模板。

---

## 6. ★ 历史误判更正（v1.3.0，重要）

本手册旧版（≤ 1.2.1）写过「结算报告页签、费用项目映射页签的导出当前不可用，hub 未注册 `REPORT` / `REPORT_BILL` / `EC_FEE_ITEM` / `PLATFORM_FEE_ITEM`」。**这个结论是错的**，成因是**枚举名抄错**，不是后端未注册：

| 旧写法（❌ 从代码枚举名推断，未做页面实测） | 页面真实枚举（✅ bundle 源码 + 19 项实测） |
|---|---|
| `REPORT` | **`SETTLEMENT_REPORT`** |
| `REPORT_BILL` | **`SETTLEMENT_REPORT_BILL`** |
| `EC_FEE_ITEM` | **`SETTLEMENT_EC_FEE_ITEM`** |
| `PLATFORM_FEE_ITEM` | **`SETTLEMENT_PLATFORM_FEE_ITEM`** |

- 用旧名提交 → hub 报「未配置的导出类型: \<TYPE\>」→ 被误读成「功能不可用」。
- 用正确名提交 → **4 个按钮全部成功**，产物见 §2 第 16~19 项（2 zip + 2 xlsx）。
- **`SKILL.md`、`capability-map.md`、`README.md` 中的同类旧结论已同步更正**。
- 以后遇到「导出被拒」：**先核对 `exportType` 字面值**（优先查 `sr3-index2.js` 常量或本文 §3），再判断后端是否真未注册；不要反复换近似的错误名试。

---

## 7. 明细类「日期明细」vs「XX明细」的区分

这是最容易套错的一处：两个按钮**共用同一个 `*_DETAIL` 枚举**，唯一区别是 `dimension`。

| 按钮 | `exportType` | `dimension` | 结果 |
|---|---|---|---|
| 下载【日期明细】 | `<维度>_DETAIL` | `null`（或不传） | 按日期展开的明细 |
| 下载【店铺明细】/【SellerSKU明细】/【仓库SKU明细】/【负责人明细】 | 同上 | `"settlementExportMoreDetail"` | 按该维度展开的多维明细 |

适用 tab：店铺、SellerSKU、仓库SKU、负责人（共 8 个按钮）。订单汇总的两个导出是**两个不同枚举**（`ORDER_SUMMARY` / `ORDER_SUMMARY_DETAIL`），不适用此规则。

---

## 8. 实测记录

| 轮次 | 内容 | 结果 |
|---|---|---|
| 2026-12-08 第一轮 | 直连 API，11 个 `exportType` | 全部「已完成」；店铺汇总 76 行 × 16 列；订单汇总明细 3 sheet（订单 1,783 / 商品 1,828 / 出库 1,833）；仓库SKU费用明细 1,289 行含动态费用列 |
| 2026-12-08 第一轮 | 4 个明细首次无 `dateType` | 「处理失败」，remark 仅 `导出过程发生异常: 导出任务执行失败` |
| 2026-12-08 第一轮 | 用旧枚举名 `REPORT` 等提交 | `系统异常:未配置的导出类型: <TYPE>`（**误判来源**） |
| 2026-12-10 第二轮 | 页面真实点击 7 tab × 19 按钮 | **19/19 全部「已完成」**、17 xlsx + 2 zip、`fileOssUrl` 全部非空 |
| 2026-12-10 第二轮 | 第 6 项 SellerSKU明细首次 `net::ERR_FAILED` 未落库 | 已补跑成功，最终 19/19 |

**表头样例（店铺汇总）**：店铺 / 平台 / 销量 / 退货量 / 币种 / 结算金额 / 平台收入 / 出库成本 / 线下费用 / 毛利 / 毛利率 / 税费 / 平台支出 / 未知分组 / 净利 / 净利率。

---

## 9. 常见踩坑

1. **把 `data` 当成文件**：`executeExport` 返回的 32 位 `uniqueId` 只是任务 ID，必须再查下载中心。
2. **明细漏 `dateType`**：失败信息只有「导出任务执行失败」，先查这里，别误判成 token 失效。
3. **用错 `SETTLEMENT_` 前缀**：见 §6，提交必被拒。
4. **`suffix` 与 `dimension` 混用**：结算报告是 `suffix:"ZIP"`；明细区分是 `dimension`。
5. **跨账号查任务**：导出与下载中心必须同一登录账号。
6. **带自定义头 GET OSS**：会 403；链接过期需重新导出，不要复用历史直链。
7. **套用 C 域枚举**：`SELLER_SKU` / `WAREHOUSE_SKU` 是多平台利润的，D 域一律带 `_GROUP` / `_DETAIL` 且文件名前缀不同。
8. **「导入账单」/ 导入模板**：✅ **导入账单已集成**（v1.3.1，见 `tab-settlement-report.md §7`）——它是 `/mpf/api/report-import/upload` 的 **multipart 写操作**，不属于本文件的 `executeExport` 导出链路，**别拿导出枚举去套**；提交前必须二次确认，金额三层守恒不闭合不导入，不建费项、不改表头、不碰 SQL。⛔ **导入模板下载端点**（`SETTLEMENT_*_TEMPLATE`）仍未实测触发、属挂起，不要伪造端点。

---

## 10. 相关手册

| 需要 | 文件 |
|---|---|
| 页面按钮级下载契约（19 项控件形态、下拉菜单、通知浮层、踩坑） | `tab-settlement-download-center.md` |
| 各 tab 查询条件、汇总/明细双视图、下钻详情、列定义 | `tab-settlement-shop.md` / `tab-settlement-seller-sku.md` / `tab-settlement-warehouse-sku.md` / `tab-settlement-manager.md` / `tab-settlement-order-summary.md` / `tab-settlement-report.md` / `tab-settlement-fee-item-mapping.md` |
| 七页签查询接口与通用 DTO | `api-contract.md` |
| 路由判定与意图识别 | `../../yecai-routing/references/capability-map.md` |
