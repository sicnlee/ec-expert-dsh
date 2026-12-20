# C 多平台利润 · 导出 / 下载中心 / OSS 链接契约手册

> 【专家包内契约】本文为「多平台利润专家团」运行时参考契约，由生产页面逐条件实测整理；导出能力以 `export-contract.md` 与 SKILL.md 为准（已 15/15 端到端实测）。


> 命名空间：`mpprofit-*`（C 业务独立），与库存罗盘 `gic-*` / `gic-export-contract.md` **零交叉**。
> 本手册只描述 C 多平台利润的导出链路，任何字段、枚举、口径、token、页面行为均不沿用 A 业务结论。
> 范围：导出 / 下载中心 / OSS 链接专项 · 端到端生产实测。
> 验证档案：生产实测（15 项导出全链路，验证档案不随专家包分发）。

---

## 0. 定位与红线

| 项 | 结论 |
|---|---|
| 运行时数据来源 | **一律 HTTP 接口取数，禁 SQL**。Hologres 仅作字段字典/口径补充，不进专家包、不配数据库连接 |
| token 机制 | **本地 `yecai_secure_call.py configure`收集落包外文件、后续优先读取**：首次使用或本地文件缺失时由主理人**由本地 `yecai_secure_call.py configure` 统一录入 token**（`companyCode` / `userId` 选填、可留空）并写入包外文件，后续任务优先读取、不再索取；**门禁通过后由全团公共 `userinfo` 能力自动回填 `companyCode` / `userId`**（SSO `getUserInfo`），下载中心不再需要用户提供；明文不进专家包 / zip / 交付物；**token 过期必须停下，用户重新提供新 token 才能继续** |
| 交付目标 | 客户下载数据后，把「**数据结果 + 建议 + 行动路径 + 具体下载文件 OSS 链接**」一起返回 |
| 业务隔离 | 所有素材 `mpprofit-*`；`gic-export-contract.md` 仅作方法参考，结论不得套用 |
| 页面数据 | 浏览器抓包只作观察依据，不提取 token/cookie/凭据 |

---

## 1. 全链路总览（四步）

```
① 触发导出
   POST https://datacenter.eccang.com/hub/export/export/executeExport
   body = { "exportCondition": {...}, "exportType": "<枚举名>" }
   ← DataResult<String>.data = uniqueId（32 位 hex，★不是 OSS 链接）

② 单任务轮询（页面点「下载当前」后的真实形态）
   POST https://base-api.eccang.com/api/v1/download-center/task/<uniqueId>
   body 为空
   ← data.{ status, fileName, fileOssUrl, ... }；状态 处理中→已完成/处理失败

③ 下载中心列表（拿链接最快路径，data[] 直出 fileOssUrl）
   POST https://download-center-api.eccang.com/api/v1/download-center/task
   body {"page":1,"page_size":20,"user_id":220588}
   ← data[].fileOssUrl / fileOssUrlList / fileName / status / params / remark

④ 纯净 GET 校验并交付
   GET <fileOssUrl 带签名>   ★不能附带 Content-Type 头，否则 403；不带自定义头返回 200
   校验 PK 魔数 / zip 结构 / 字节数 → 把链接随数据结果一起返回客户
```

下载中心页面：`https://home.eccang.com/entry/EUUPRW/ERP/universal_system#/download-center`

---

## 2. 接口字典

### 2.1 导出入口
- 网关 8080 → `hub-export:8084`，路径为**两层** `/hub/export/export/executeExport`。
- 请求头：`x-access-token`、`x-project-token-v2`、`Content-Type: application/json;charset=UTF-8`。
- 页面真实 body 通常**只有两个字段**：`exportCondition`、`exportType`；订单统计菜单额外带 `suffix`。
- 网关注入（下载中心任务 `params` 里可见）：`companyCode=ntaycoe`、`userId=220588`、`userAccountList=[]`、`pageNo=1`、`pageSize=20`、`downloadType=0`、`searchCondition:{"$ref":"$.exportCondition"}`、`searchCount=true`、`commandDto`。
- `commandDto` 常见：`isAsync=true`、`isDynamic=true/false`、`suffix=XLSX`、`isBatch`、`isCustomBatchTermination`。

### 2.2 下载中心请求头（与业务接口不同）
```
Authorization: Bearer <由安全脚本内部注入>
company: ntaycoe
Accept: application/json, text/plain, */*
Content-Type: application/json
```
实测裸 JWT 也 200，但页面真实发的是 `Bearer`，专家按 `Bearer` 组装。

### 2.3 任务记录关键字段
`id / uniqueId / name / moduleName(数据罗盘) / methodName(多平台利润) / systemCode(mpp) / companyCode(ntaycoe) / fileName / fileType / status / fileOssUrl / fileOssUrlList / generateTime / completionTime / remark / params`

### 2.4 状态流转
`处理中 → 已完成 / 处理失败`。失败时 `remark` 形如「导出过程发生异常: 导出任务执行失败」，需回查 Handler 与 body。

---

## 3. MppExportTypeEnum 与本次范围

C 业务枚举共 **18 项**；与页面下载相关 **15 项**，另 3 项为线下费用导入模板/任务，**不属于本次页面下载范围**。

| 分组 | exportType | 下载中心任务 name |
|---|---|---|
| 店铺 4 | `USER_ACCOUNT` | 店铺-店铺维度 |
| | `USER_ACCOUNT_PLATFORM` | 店铺-平台维度 |
| | `USER_ACCOUNT_WAREHOUSE` | 店铺-仓库维度 |
| | `USER_ACCOUNT_MORE_ANALYSIS` | 店铺-更多分析 |
| 列表页 3 | `SELLER_SKU` | SellerSKU |
| | `WAREHOUSE_SKU` | 仓库SKU |
| | `OPERATIONS_MANAGER` | 运营负责人 |
| 订单统计 2 | `ORDER_STATISTIC` | 订单汇总 |
| | `ORDER_STATISTIC_DETAIL` | 订单明细 |
| RMA 6 | `RMA_REFUND` / `RMA_REFUND_TOTAL` | RMA-退款 / RMA-退款汇总 |
| | `RMA_RESEND` / `RMA_RESEND_TOTAL` | RMA-重发 / RMA-重发汇总 |
| | `RMA_RETURN` / `RMA_RETURN_TOTAL` | RMA-退件 / RMA-退件汇总 |

---

## 4. 15 项导出 body 字典（组装要点）

> 7 项来自页面真实抓包黄金 body（`PAGE_GOLDEN`），8 项按源码/手册规则推导（`DERIVED`）。
> 逐项 body 要点见本文件 §4；完整验证档案不随专家包分发，运行时按 §1 链路实时组装。

### 4.1 通用字段（多数 tab）
`downloadType="0"`、`selectOptionsConditionList`（各 tab 不同）、`inputOptionsConditionList`、`timeCondition{timeType,timeZone:"+8",startTime,endTime}`、`currencyCode="RMB"`、`sortField`、`sortOrder`、`pageTotalType`、`pageNo`、`pageSize`。

### 4.2 各 tab 关键差异（严禁共用一套组装校验）

| exportType | 关键差异 |
|---|---|
| `USER_ACCOUNT`（店铺维度） | body **无** `sortField/pageNo/pageSize/pageTotalType`，只有 `dimension:"userAccount"`；`selectOptionsConditionList` 4 项（无 site/operationManager）；`inputOptionsConditionList` 为 `warehouseSku` |
| `USER_ACCOUNT_PLATFORM` | `dimension:"platform"`（mapper 白名单合法值） |
| `USER_ACCOUNT_WAREHOUSE` | ★`dimension:"warehouseCode"`（**不是 `warehouse`**，见 §6.1） |
| `USER_ACCOUNT_MORE_ANALYSIS` | ★必须带 `viewType` + `indexFields` + `exportFields` 三件套，且 `commandDto.isDynamic=true`；导出列为动态勾选维度+指标 |
| `SELLER_SKU` | `timeType:"shipTime"`、`inputType:"productSku"`、`sortField:"saleQty"` |
| `WAREHOUSE_SKU` | select 9 项含 `warehousePcName1/3`、`sellerResponsibleName`、`productType`；`dimension:""` |
| `OPERATIONS_MANAGER` | `timeType:"shipTime"`；点位由 `@AutoFillFields` 切面兜底 |
| `ORDER_STATISTIC` / `_DETAIL` | select 11 项；`sortField:"datePaidPlatform"`；**导出结果文件是 `.zip`**（见 §6.3）；页面菜单额外带 `suffix` |
| `RMA_*` 6 项 | body **无** `downloadType`；`pageTotalType` 用字符串 `"1"`；`timeCondition` **无 `timeZone`**；`currencyCode` 必传（缺→9999）；AUD 合法但下拉特殊值 `RMA` 不可作查询币种；`sortField` 走 `<choose>` 白名单（非法/空串 9999） |

RMA 三子 tab 的 select/input 差异：
- 退款：`refundStatus` + `refundBillNo`，`sortField:"rmaCreateDate"`，`timeType:"payTime"`。
- 重发：第 5 项 select 改 `orderStatus`，`inputType:"resendBillNo"`。
- 退件：select 6 项含 `returnStatus` + `dataResource`，`inputType:"returnBillNo"`，`sortField:"roAddTime"`。

### 4.3 ★ 全部下载入口完整映射（20 vs 15 澄清，生成专家必读）

> 用户按页面可见下载入口数出 **20 个**，问为何手册只总结 **15 个**。二者是**不同口径**：
> **15 = 真正会生成下载文件的 `exportType` 枚举数**；**20 = UI 下载菜单入口数（用户按 9 个页面分组，每组含「下载当前 + 下载历史」）**。
> 差额来自「下载历史」类菜单**不产生新导出**，以及店铺维度下拉共用同一组菜单。
> 用 browser-skill 逐个菜单**真实点击 + 抓 `executeExport` body**，把每个入口钉死如下（逐项实测，结论见本文件 §4.3）。

#### 4.3.1 真实菜单文案（与用户清单的 3 处出入，以实测为准）

| 页面/视图 | 真实菜单项 | 说明 |
|---|---|---|
| 店铺（图表概览页；带「平台/店铺/仓库」维度下拉） | 下载当前 / 下载历史 | 3 个维度**共用同一组下载菜单** |
| **更多分析** | 下载当前 / 下载历史 | ★是**独立 dialog 弹窗**（有独立 `erp download` 按钮），不是主 tab |
| SellerSKU | 下载当前 / 下载历史 | |
| 仓库SKU | 下载当前 / 下载历史 | |
| 运营负责人 | 下载当前 / 下载历史 | |
| 订单统计 | 订单汇总 / 订单明细 / 订单汇总（历史）/ 订单明细（历史） | 全角括号，4 项 |
| RMA / 退款 | **订单汇总 / 订单明细** | ★不是「下载当前/下载历史」；**两项都产生导出** |
| RMA / 重发 | **订单汇总 / 订单明细** | 同上 |
| RMA / 退件 | **订单汇总 / 订单明细** | 同上 |

#### 4.3.2 24 项真实菜单 → exportType / 行为（逐项实测）

| 页面/视图 | 菜单 | 行为 | exportType | downloadType | dimension |
|---|---|---|---|---|---|
| 店铺/店铺维度(默认) | 下载当前 | 新导出 | `USER_ACCOUNT` | 0 | `userAccount` |
| 店铺/店铺维度(默认) | 下载历史 | 历史 dialog | — | — | — |
| 店铺/平台维度 | 下载当前 | 新导出 | `USER_ACCOUNT_PLATFORM` | 0 | `platform` |
| 店铺/平台维度 | 下载历史 | 历史 dialog | — | — | — |
| 店铺/仓库维度 | 下载当前 | 新导出 | `USER_ACCOUNT_WAREHOUSE` | 0 | ★`warehouseCode` |
| 店铺/仓库维度 | 下载历史 | 历史 dialog | — | — | — |
| 店铺/更多分析(dialog) | 下载当前 | 新导出 | `USER_ACCOUNT_MORE_ANALYSIS` | 0 | `userAccount` + viewType/indexFields |
| 店铺/更多分析(dialog) | 下载历史 | 历史 dialog | — | — | — |
| SellerSKU | 下载当前 | 新导出 | `SELLER_SKU` | 0 | — |
| SellerSKU | 下载历史 | 历史 dialog | — | — | — |
| 仓库SKU | 下载当前 | 新导出 | `WAREHOUSE_SKU` | 0 | `""` |
| 仓库SKU | 下载历史 | 历史 dialog | — | — | — |
| 运营负责人 | 下载当前 | 新导出 | `OPERATIONS_MANAGER` | 0 | — |
| 运营负责人 | 下载历史 | 历史 dialog | — | — | — |
| 订单统计 | 订单汇总 | 新导出 | `ORDER_STATISTIC` | 0 | — |
| 订单统计 | 订单明细 | 新导出 | `ORDER_STATISTIC_DETAIL` | 0 | — |
| 订单统计 | 订单汇总（历史） | 历史 dialog | — | — | — |
| 订单统计 | 订单明细（历史） | 历史 dialog | — | — | — |
| RMA/退款 | 订单汇总 | 新导出 | `RMA_REFUND_TOTAL` | 无 | — |
| RMA/退款 | 订单明细 | 新导出 | `RMA_REFUND` | 无 | — |
| RMA/重发 | 订单汇总 | 新导出 | `RMA_RESEND_TOTAL` | 无 | — |
| RMA/重发 | 订单明细 | 新导出 | `RMA_RESEND` | 无 | — |
| RMA/退件 | 订单汇总 | 新导出 | `RMA_RETURN_TOTAL` | 无 | — |
| RMA/退件 | 订单明细 | 新导出 | `RMA_RETURN` | 无 | — |

**计数**：24 项真实菜单 = **15 项新导出**（一一对应 15 个 exportType，无重复无遗漏）+ **9 项历史 dialog**。
用户按 9 个页面分组、把「下载历史」也各算 1 个下载点、且未展开店铺维度下拉 → 数出 20。

#### 4.3.3 ★ 最易漏点（导出映射必查）
- **RMA 三子 tab 的「订单汇总」= `RMA_*_TOTAL` 汇总枚举、「订单明细」= 明细枚举，两项都触发 `executeExport`**。若按「下载历史不导出」的惯性套用，会漏掉 3 个 `*_TOTAL`。
- **更多分析**是 dialog 内独立下载，触发 `USER_ACCOUNT_MORE_ANALYSIS`（不是 `USER_ACCOUNT`）；真实 body 带 `viewType`(8 维) + `indexFields`(5 指标)，见 §6.2 / 验证档案 `uiMenuAudit.moreAnalysisRealBody`。
- **店铺维度下拉**（平台/店铺/仓库）共用菜单，切维度后「下载当前」分别落 `USER_ACCOUNT_PLATFORM` / `USER_ACCOUNT` / `USER_ACCOUNT_WAREHOUSE`，仓库维度 `dimension=warehouseCode`。

#### 4.3.4 「下载历史」真实行为
点「下载历史 / 订单汇总（历史）/ 订单明细（历史）」→ 打开 **dialog「下载历史数据」**（内含平台/店铺/仓库等筛选项），**不发 `executeExport`**，只查下载中心已有任务。
专家无需为「历史」造新 exportType；客户要历史文件时，引导其到下载中心按条件取已有 `fileOssUrl`。

---

## 5. 15 项端到端实测结果（2026-12-05）

全部 15 项 `executeExport` 返回 `HTTP 200 + uniqueId`；下载中心任务全部「已完成」且 `fileOssUrl` 非空；OSS 纯净 GET 全部 `HTTP 200`。

| exportType | 文件名 | 大小 | 容器 |
|---|---|---|---|
| USER_ACCOUNT | 多平台利润_店铺-店铺维度_20261205085953.xlsx | 11,044 B | xlsx |
| USER_ACCOUNT_PLATFORM | 多平台利润_店铺-平台维度_20261205085747.xlsx | 6,309 B | xlsx |
| USER_ACCOUNT_WAREHOUSE | 多平台利润_店铺-仓库维度_20261205091032.xlsx | 7,827 B | xlsx |
| USER_ACCOUNT_MORE_ANALYSIS | 多平台利润-店铺-更多分析_20261205090204.xlsx | 5,675 B | xlsx |
| SELLER_SKU | 多平台利润_SellerSKU_20261205085749.xlsx | 392,172 B | xlsx |
| WAREHOUSE_SKU | 多平台利润_仓库SKU_20261205085750.xlsx | 357,512 B | xlsx |
| OPERATIONS_MANAGER | 多平台利润_运营负责人_20261205085751.xlsx | 103,350 B | xlsx |
| ORDER_STATISTIC | 多平台利润_订单汇总_20261205085752.zip | 3,901,830 B | zip(内含 `订单汇总.xlsx`) |
| ORDER_STATISTIC_DETAIL | 多平台利润_订单明细_20261205085752.zip | 4,843,610 B | zip(内含 `订单明细.xlsx`) |
| RMA_REFUND | 多平台利润_RMA退款_20261205085753.xlsx | 4,505 B | xlsx |
| RMA_REFUND_TOTAL | 多平台利润_RMA退款汇总_20261205085754.xlsx | 4,431 B | xlsx |
| RMA_RESEND | 多平台利润_RMA重发_20261205085755.xlsx | 5,388 B | xlsx |
| RMA_RESEND_TOTAL | 多平台利润_RMA重发汇总_20261205085755.xlsx | 5,348 B | xlsx |
| RMA_RETURN | 多平台利润_RMA退件_20261205085756.xlsx | 4,447 B | xlsx |
| RMA_RETURN_TOTAL | 多平台利润_RMA退件汇总_20261205085757.xlsx | 4,392 B | xlsx |

### 5.1 下载产物形态（静态样本链接不随专家包分发）

> ⚠️ 15 项导出均已端到端实测成功（15/15 `executeExport` 200、任务「已完成」、`fileOssUrl` 非空、纯净 GET 200）。**带签名的样本链接含 `Expires` 有时效，按红线不写入专家包**；专家运行时必须按 §1 链路实时从下载中心取**当前任务**的 `fileOssUrl` 再返回客户，绝不返回任何静态链接。文件名 / 大小 / 容器形态见 §5 表格。


---

## 6. 关键坑与排障清单

### 6.1 ★ `USER_ACCOUNT_WAREHOUSE` 维度合法值 = `warehouseCode`
`UserAccountMapper.xml` 的 `<sql id="dimensionFields">` 是 `<choose>` 且**无 `<otherwise>`**：
```xml
<when test="dto.dimension == 'platform'">platform</when>
<when test="dto.dimension == 'userAccount'">user_account, platform_user_name</when>
<when test="dto.dimension == 'warehouseCode'">warehouse_code, warehouse_name</when>
```
传 `dimension:"warehouse"` 时该片段返回空 → 生成非法 SQL → 下载中心 `remark="导出过程发生异常: 导出任务执行失败"`。
**修正：`dimension:"warehouseCode"`**（第三次重试 uid `b258aa03...` 成功）。同理「更多分析」的 `viewType` 里仓库维度也是 `warehouseCode`，不是 `warehouse`。

### 6.2 ★ `USER_ACCOUNT_MORE_ANALYSIS` 动态列三件套
`UserAccountMoreAnalysisExportHandler` 走动态列导出（`command.setDynamic(true)`），列集合由 `searchCondition.viewType / indexFields / exportFields` 决定。
首推只给 `dimension:"userAccount"` → 处理失败；补齐 `viewType + indexFields + exportFields` 后成功（uid `be659fe0...`）。

**★ 页面 dialog 实测的权威默认值（比手工推导更准，专家以此为默认模板）**：从「更多分析」dialog 内点「下载当前」抓到
```json
{
  "exportCondition": {
    "downloadType": "0", "dimension": "userAccount", "currencyCode": "RMB",
    "selectOptionsConditionList": [platform, userAccount, warehouse, warehouseVirtual],
    "inputOptionsConditionList": [warehouseSku],
    "timeCondition": { "timeType": "payTime", "timeZone": "+8", "startTime": "...", "endTime": "..." },
    "viewType": ["recipientCountry","sellerResponsibleCode","developResponsibleCode","purchaseUserCode",
                 "productSkuUserCode","warehousePcName1Id","warehousePcName2Id","warehousePcName3Id"],
    "indexFields": ["totalRevenue","salesAmountGoods","grossCharge","warehouseSkuUnitSales","grossProfit"],
    "sortField": "...", "sortOrder": "desc", "pageNo": 1, "pageSize": 20
  },
  "exportType": "USER_ACCOUNT_MORE_ANALYSIS"
}
```
注：页面实测 `viewType` 是**客户勾选的 8 个分析维度**（非 `["userAccount"]`），`indexFields` 是 5 个指标；`exportFields` 页面这一版**未传**（由 `viewType+indexFields` 推导动态列）。专家按客户实际勾选的维度/指标组装即可。

### 6.3 订单统计导出是 `.zip` 不是 `.xlsx`
`ORDER_STATISTIC` / `ORDER_STATISTIC_DETAIL` 数据量大，产物为 `.zip`，内含 1 个 xlsx（`订单汇总.xlsx` / `订单明细.xlsx`）。专家交付时按 zip 处理，不要误写成 xlsx。

### 6.4 GET 签名 OSS 的 403
纯净 `GET`（不带任何自定义头）→ 200；附带 `Content-Type` → 403。专家取链接后如需自检，用纯净 GET。

### 6.5 其余高频坑（沿用各 tab 契约手册，导出同样生效）
- 缺 `currencyCode`：RMA →9999；店铺页查询 →500。
- 缺 `timeCondition` / `startTime`：200 但**静默放宽时间范围**（最危险），导出会拉到全量。
- 非法 `sortField` 直拼 PG SQL → 业务 9999；运营负责人连合法 VO 驼峰字段名也 9999，须用下划线物理列名/别名。
- 6 币种含 **AUD 合法**（与 A 库存罗盘不同，属业务隔离实证）。
- `page` records 恒 20；`pageTotalType` 语义各 tab 不同。
- 重发 `queryTotal` 在 `pageTotalType≠1` 时结果不可复现（子查询无 ORDER BY 就 LIMIT），专家只取所有页汇总。

---

## 7. 专家运行时行为规范（必须写入 C 专家包）

1. 客户自然语言 → 组装 `exportCondition`（按 §4 各 tab 差异，严禁共用一套）→ `POST /hub/export/export/executeExport`。
2. 拿到 `uniqueId` 后**明确告知**：这是任务 ID，不是下载链接。
3. 轮询下载中心（`POST /api/v1/download-center/task` 列表直出 `fileOssUrl`，或单任务 `POST //base-api.../task/<uid>`），直到 `status=已完成`。
4. 从 `data[].fileOssUrl`（或 `fileOssUrlList`）取**当前任务**带签名链接；**绝不返回手册里的静态样本链接**。
5. 可选：纯净 GET 自检（PK 魔数 / 大小）。
6. 最终一次性返回：「**数据结果 + 建议 + 行动路径 + 具体下载文件 OSS 链接（含 fileName / 大小 / 是否 zip）**」。
7. `处理失败` 时读 `remark`，按 §6 排障（尤其 `warehouseCode`、更多分析三件套）修正 body 后重试一次；仍失败则如实告知客户。
8. 遇 401 / 登录态过期：必须停下，用户在自己的终端运行 `yecai_secure_call.py configure` 重新录入令牌并更新本机凭据 `~/.dsh/yecai-center/yecai-runtime-token.local`，不在包内硬编码。
9. **全过程禁 SQL**，Hologres 只作字段字典/口径补充。

---

## 8. 与 A 业务（库存罗盘）零交叉声明

| 维度 | A 库存罗盘 | C 多平台利润（本手册） |
|---|---|---|
| 命名空间 | `gic-*` | `mpprofit-*` |
| 导出契约 | `gic-export-contract.md`（仅方法参考） | 本文件 `mpprofit-export-contract.md` |
| token 文件 | 全团统一 `~/.dsh/yecai-center/yecai-runtime-token.local` | 同上（凭据通道统一，业务口径仍零交叉） |
| 枚举 | GIC 导出枚举 | `MppExportTypeEnum`（18 项，页面相关 15 项） |
| AUD 币种 | 不可用 | 合法 |
| 维度白名单 | 不同 | `platform/userAccount/warehouseCode` |

> 严禁把 A 的字段、口径、导出枚举、页面行为套用到 C；反之亦然。

---

## 9. 附：素材索引
- 黄金 body（7 项页面实测）：要点见本文件 §4，验证档案不随专家包分发
- 15 项请求 / uniqueId / 任务 / OSS / GET 验证 / 失败重试：**均已完成端到端实测**（本文件 §5 表格；验证档案不随专家包分发）
- 逐 tab 查询契约：`mpprofit-api-contract*.md`（店铺 / SellerSKU / 仓库SKU / 运营负责人 / 订单统计 / RMA）
- 源码底座 / 生产 Nacos 属服务端实现资料，运行时不需要，不随专家包分发
