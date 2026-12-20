# 多平台利润（MPP）接口契约总纲

> 本文件是六 tab 契约的**总纲与差异索引**。逐 tab 的接口清单、基准 body、参数字典、组装坑、响应字段、点击详情、数值互校见 `tab-*.md`；导出见 `export-contract.md`；Yapi 原文见 `yapi-full.json`。
> 所有结论来自生产页面逐 tab 实地点选 + 逐个接口/查询条件真实请求验证 + Yapi / 页面 / 源码三方对照。
> 命名空间 `mpprofit-*`，与库存罗盘 `gic-*` 零交叉。

---

## 0. 最高优先级约束

**0.1 取数通道：只能走接口，禁止数据库 SQL**
专家团运行时一律通过 `POST https://datacenter.eccang.com/mpp/api/<path>`（查询）、`POST https://datacenter.eccang.com/hub/export/export/executeExport`（导出）＋下载中心接口取数。不得直连 Hologres、不得执行任何 SQL、专家包内不得携带数据库连接信息。Hologres / 数据库资料仅是理解字段含义、指标口径的补充，**不是查数手段**。

**0.2 Token：因用户而异，由本地 `yecai_secure_call.py configure`收集并存包外本地文件、后续优先读取**
- 两个请求头 `x-access-token` 与 `x-project-token-v2`，实际值相同，均为用户 SSO 的 JWT。
- token 不固定、每个客户/用户都不同、会过期（`exp`），绝不是默认值。
- ✅ **本地 `yecai_secure_call.py configure`收集落包外文件、后续优先读取**：首次使用或本地文件缺失时，主理人**由本地 `yecai_secure_call.py configure` 统一录入 token**（`companyCode` / `userId` 选填、可留空）并写入包外文件 `~/.dsh/yecai-center/yecai-runtime-token.local`；此后每次任务**优先读取该文件**复用、不再索取，由安全脚本内部读取，绝不把值下发或拼进命令。**token 过期时必须停下，用户在自己的终端运行 `yecai_secure_call.py configure` 重新录入令牌后才能继续**。
- ✅ **★ 全团公共能力**：门禁通过后 `yecai_secure_call.py userinfo` 会从 SSO `getUserInfo` 自动取回 `data.subjectCodeEncrypt` / `data.userId` 回填凭据文件（完整档案存包外 `yecai-user-info.local`），**companyCode / userId 不再需要用户提供**；契约见 `../../yecai-routing/SKILL.md` Phase 0.5。
- 失效兜底：接口返回 401 / 登录态过期 / 中文鉴权异常时，**必须停下当前任务**，用户在自己的终端运行 `yecai_secure_call.py configure` 重新录入令牌后才能继续；不得静默重试或沿用失效值。
- 仍然绝不硬编码、绝不内置进专家包、绝不写入本文件；本文件及任何交付物都不含明文 token。
- 下载中心是**另一套头**：`Authorization: Bearer <由安全脚本内部注入>` + `company: <companyCode>`（值同源、名字不同）。

**0.3 业务隔离**：只认 `mpprofit-*`。库存罗盘（`/gic/api/`、`dayType`、AUD 不可用）等结论严禁套用；反之亦然。

---

## 1. 请求方式（统一规范）

```
POST https://datacenter.eccang.com/mpp/api/<path>
Content-Type: application/json
x-access-token: <持久文件复用值>
x-project-token-v2: <同上>
Body: <逐字 JSON>
```
- **basepath 由 Yapi project/1134 坐实为 `/mpp/api`**；网关路由 `mpp-api /mpp/api/**` 只是路径前缀→服务名元数据，不是业务口径。
- 内部 Feign 路径（从 500 错误信息实读）如 `http://mpp-hologres/user-account/queryOverview` 属**内部路径 ≠ 对外路径**，专家只走对外 `/mpp/api/**`。
- 实测只带 `Content-Type` + 两个 x-* 头即可成功，与 referer/origin/UA 无关。
- 统一返回外壳：`{"code":"200","message":"true","data":...,"timestamp":...,"copyright":"ECCANG","requestId":...}`；业务失败 `code=eccang.error.code.9999`、`message` 为中文异常、`data=null`，**HTTP 仍可能是 200**。
- Python 标准库直连示例：
```python
import json, urllib.request, ssl
req = urllib.request.Request(
    "https://datacenter.eccang.com/mpp/api/seller-sku/page",
    data=json.dumps(BODY, ensure_ascii=False).encode("utf-8"),
    headers={"Content-Type": "application/json",
             "x-access-token": TOKEN, "x-project-token-v2": TOKEN},
    method="POST")
with urllib.request.urlopen(req, timeout=60, context=ssl.create_default_context()) as r:
    result = json.loads(r.read())
```

## 2. 两主干（架构结论）
1. **所有业务请求经网关 8080**（`/mpp/api/**`）。
2. **所有下载经 `/hub/export/**` → hub-export:8084**（`POST /hub/export/export/executeExport`）。

`ExportContextHelper.populate(dto)` / `AbstractExportHandler` / `ExportTaskService` / `BizExportRecordService` 属服务端实现，专家只需知道「导出返回任务 ID、链接去下载中心取」。

## 3. 六 tab 功能地图与接口清单（速查）

| tab | 页面形态 | 业务接口 | 初始化必带 | 导出枚举 |
|---|---|---|---|---|
| 店铺 | **图表概览页**（无列表）：3 汇总卡片 + 3 分布图 + 更多分析 dialog + 店铺维度下拉（平台/店铺/仓库） | `user-account/queryOverview`、`queryDetail`、`queryDynamicField`(**Yapi 未收录**)、`queryMoreAnalysis` | hub `select/list`、`userAccount/list` | `USER_ACCOUNT*` 4 项 |
| SellerSKU | 列表页（默认 tab） | `seller-sku/page` + `queryTotal` | `custom-fee-item/list {}`、hub 下拉、`pageColumnsConfig/getConfig`(`pageKey=sellerSku`) | `SELLER_SKU` |
| 仓库SKU | 列表页（含「普通品视图」开关） | `warehouse-sku/page` + `queryTotal` | 同上 + `getConfig`(`pageKey=warehouseSku`) | `WAREHOUSE_SKU` |
| 运营负责人 | 列表页 | `operations-manager/page` + `queryTotal` | 同上 + `getConfig`(`pageKey=operationsManager`) | `OPERATIONS_MANAGER` |
| 订单统计 | 订单级列表 | `order-statistic/page` + `queryTotal` + `detail` + `detailTotal`(**Yapi 未收录**) | `select/list`(`pageType=orderStatistics`)、`team-org/exist`(GET)、2 个 forecast 开关(GET)、`getConfig`(`pageKey=orderStatistics`) | `ORDER_STATISTIC` + `_DETAIL` |
| RMA 退款/重发/退件 | 主 tab 下 3 子 tab 列表 | `rma-{refund,resend,return}/queryPage` + `queryTotal`（共 14+1 端点） | `common/rmaStatus/list`(按 `pageType`)、`getConfig`(`pageKey=rmaRefund/Resend/Return`)、退件另有 GET `getRmaReturnDataResourceList` | `RMA_*` 6 项 |

- **一次「搜索」= `page` + `queryTotal` 成对发出且 body 完全相同**（仅路径不同）；**店铺 tab 例外**（`queryOverview` + `queryDetail`）。
- **切 tab 初始化必带**：`POST /mpp/api/custom-fee-item/list`（body `{}`，**Yapi 18 接口里没有**）＋ `/hub/api/common/select/list`（22 组 `optionType`）＋ `/hub/api/common/userAccount/list`（body `{"selectOptionsConditionList":[{"selectType":"platform","selectValue":[]}]}`，116 个店铺）＋ `/hub/api/page-columns/getConfig`（`pageKey` 各 tab 不同）。
- 下拉值取 **`optionValue` 不是 `optionLabel`**。
- 运营负责人「设置负责人」是跨业务外链（跳 `/amazon#/set/listing_set`），按业务隔离铁律**不计入** mpp 接口清单。

## 4. ★ 六 tab 差异总表（禁止共用一套组装校验）

| 维度 | 店铺 | SellerSKU | 仓库SKU | 运营负责人 | 订单统计 | RMA 退款/重发/退件 |
|---|---|---|---|---|---|---|
| 页面形态 | 图表概览 | 列表 | 列表 | 列表 | 订单级列表 | 3 子 tab 列表 |
| 业务端点数 | 4 | 2 | 2 | 2 | 4 | 14+1 公共 |
| Yapi 收录 | 3/4 | 2 | 2 | 2 | 3/4 | 6/15 |
| 共用同一 body | **否** | 是 | 是 | 是 | 是 | 是（3 子 tab 枚举各不同） |
| `viewType` | **必传**，缺/空/非法 → **500** | 可选，额外 GROUP BY | 可选 | **不传，切面自动填 8 维度**再转下划线 | 传字符串即 **9999** | 不用；传字符串仍 9999 |
| `dimension` | 3 值 `userAccount`/`platform`/**`warehouseCode`** | 无 | 3 值 `""`/`warehouseSkuUnNormal`/`subSku`（普通品视图） | 无（被忽略） | 不存在 | 不存在 |
| 缺 `currencyCode` | **500** | 200 静默 | 200 静默 | 200（按 USD） | 200 静默 | **9999** |
| 缺 `timeCondition` 对象 | — | 静默放宽 | 静默放宽 | 静默放宽 | **9999 NPE**（至少传 `{timeZone}`） | 静默放宽（29→2770 等），不 NPE |
| `sortField` | 非法 → 500 | 非法 → 9999 | 非法 → 9999 | **连合法 VO 驼峰字段名也 9999**，须下划线物理列/别名 | 非法/VO 驼峰 9999 | **`<choose>` 白名单**，非法/空串 9999 |
| `pageTotalType` | **影响 records 条数** | 只作用 `queryTotal` | 只作用 `queryTotal` | 只作用 `queryTotal` | 只作用 `queryTotal` | 退款 `pt=0` 稳定；**★重发 `pt≠1` 不可复现** |
| `selectOptionsConditionList` | 4 项 | 6 项 | 9 项(+源码第 10) | 6 项(Yapi 只列 4) | 11 项 | 退款 5 / 重发 5 / 退件 6 |
| `inputOptionsConditionList` | `warehouseSku` | 4 种 | 5 种 | **无（源码未处理）** | 11 种 | `refundBillNo`/`resendBillNo`/`returnBillNo` + `warehouseSku` |
| 点击详情 | — | **商品利润抽屉/0 请求** | **产品利润抽屉/0 请求** | **负责人利润抽屉/0 请求** | **订单详情/1 请求 `/detail`** | **★0 请求且无抽屉** |
| 导出 `exportType` | `USER_ACCOUNT*` 4 | `SELLER_SKU` | `WAREHOUSE_SKU` | `OPERATIONS_MANAGER` | `ORDER_STATISTIC`+`_DETAIL` | `RMA_*` 6 项 |
| 币种 AUD | 合法 | 合法 | 合法 | 合法 | 合法 | 合法（另有特殊值 `RMA` 不可作查询币种） |
| 自定义列 `pageKey` | — | `sellerSku` | `warehouseSku` | `operationsManager` | `orderStatistics` | `rmaRefund`/`rmaResend`/`rmaReturn` |

## 5. ★ 五类隐形必传 / 共性实证

1. **缺 `timeCondition` / 缺 `startTime` → 200 但静默放宽时间范围（最危险）**：SellerSKU 1940→8466 条、仓库SKU 1499→6315、运营负责人 489→1132、RMA 29→2770。必须显式带完整 `startTime`/`endTime` 并回显。
2. **缺 `currencyCode`**：店铺 500 / 列表页 200 静默 / **RMA 9999**。
3. **`viewType` 语义逐 tab 不同**（店铺必传、运营负责人切面兜底、订单统计字符串 9999）；店铺 11 维度 + 29 指标字典来自 `queryDynamicField`（Yapi 未收录）。
4. **`sortField` 合法性逐 tab 不同**：非法值直拼 PG SQL → 9999；运营负责人连合法 VO 驼峰也 9999；RMA 是白名单 `<choose>`。
5. **`pageTotalType` 语义逐 tab 不同**：店铺影响 `records` 条数，其余只作用 `queryTotal`。

**共性**：Yapi `required` 大多实测可缺且 200（以实测为准）；`page` 的 `records` 恒 20 条；6 币种含 **AUD 合法**（与 A 库存罗盘业务相反，属业务隔离实证）；`currencyCode` 只改金额不改销量。

## 6. ★ 点击具体数据 → 详情（三形态，用户点名不可漏）

| tab | 点击对象 | 抽屉/面板标题 | 网络请求 | 数据来源 |
|---|---|---|---|---|
| SellerSKU | 第一列 SellerSKU 值（蓝色链接 `.sku_copy .text-content`） | **商品利润** | **0** | `seller-sku/page` 响应 `records` 对应行 |
| 仓库SKU | 第一列仓库SKU 值 | **产品利润** | **0** | `warehouse-sku/page` 响应行 |
| 运营负责人 | 第一列负责人名 `<a>` | **负责人利润** | **0** | `operations-manager/page` 响应行 |
| 订单统计 | 每行「详情」链接 | 订单详情面板 | **1** | `POST /mpp/api/order-statistic/detail`（强制 `exactInputMatch=true`） |
| RMA 退款/重发/退件 | 逐单元格真实点击实测 | **无抽屉** | **0** | 无（`queryDetail` 是导出明细查询，不是点击详情） |

> 前 3 个列表 tab 的详情是**纯前端抽屉、零请求**，抓包看不到；不要编造详情端点，直接从 `records` 取对应行渲染。第二列「产品」格的 `sku_copy` 是**复制**组件，不是详情入口。三个列表页抽屉标题互不相同，不要混用。
> 订单统计 `detail`：条件缺失 / `inputValue` 为空 → 200 但返回 929 条全量产品明细（曾拖垮 `mpp-hologres`），务必带上订单号条件。

## 7. 响应结构与数值互校

- `page` 响应：`data.records[]` + `paginator/total` + **当前页汇总**；`queryTotal` 响应：**所有页汇总**，字段名带 `*Total` 后缀；明细接口返回形态各异（见各 tab 手册）。
- 两套汇总命名分开，勿混用；前 20 条求和与「当前页汇总」逐项吻合。
- **数值互校（sanity check，非编数依据）**：全业务毛利 **9,540,264.794**、总销售额 **23,659,174.891**、总支出 14,118,910.097、毛利率 40.32% —— 在店铺/SellerSKU/仓库SKU/运营负责人四个 tab 完全一致。
- 指标口径：**预估毛利 = 总销售额 − 总成本 − 总费用**；**预估毛利率 = 预估毛利 / 总销售额 × 100%**。费用分项（线下费用、采购成本含退货、头程运费/税费、平台运费、支付/平台手续费、FBA 费用、平台补贴、税费、包材、派送运费等）各 tab 命名略异，以响应字段为准。
- 口径提醒：仓库SKU 默认视图 `dimension:""` 下筛 `productType=1/2` 触发源码 `AND 1=2` 返回 0 条（不是没数据，需先切 `warehouseSkuUnNormal`）；RMA 重发 `queryTotal` 在 `pageTotalType≠1` 结果不可复现（子查询无 ORDER BY 就 LIMIT，同 body 连跑 6 次 6 个值），只取所有页汇总；按 `companyCode` 隔离（页面埋点 `ntaycoee` ↔ 库 `ntaycoe` 为口径说明，不是查数入口）。

## 8. 排障清单

| 现象 | 原因 / 行动 |
|---|---|
| 条数暴涨 / 数据变「好」 | 缺 `timeCondition`/`startTime` 静默放宽 → 补完整时间范围 |
| 店铺 500 | 缺 `currencyCode` / 缺或非法 `viewType` / 非法 `sortField` |
| RMA 9999 | 缺 `currencyCode`、非法/空 `sortField`、退件直连内部 Feign 端点（`9999 No static resource`） |
| 业务 9999 但 HTTP 200 | 非法字段直拼 PG SQL / `viewType` 反序列化错 → 按本 tab 合法值换 |
| 订单统计 9999 NPE | 四端点首行 `timeCondition.setConverted(false)` 无判空 → 至少传 `{timeZone}` |
| 仓库SKU 0 条 | `dimension:""` + `productType` 触发 `AND 1=2` → 切 `warehouseSkuUnNormal` |
| 运营负责人 9999 | `sortField` 用了 VO 驼峰 → 改下划线物理列或 SQL 别名 |
| 明细 `data:""` / 空 | 下拉值用了 `optionLabel` 而非 `optionValue`；或 ID 取错列 |
| 生产 `mpp-hologres` 瞬断 | 放慢重跑 / 单独重试，不要改走 SQL |
| 401 / 中文鉴权异常 | 必须停下，用户在自己的终端运行 `yecai_secure_call.py configure` 重新录入令牌并更新本机凭据 `~/.dsh/yecai-center/yecai-runtime-token.local` |
| 导出相关问题 | 见 `export-contract.md` §6 排障清单 |

## 9. 与 Yapi / 页面 / 源码三方对照结论

- Yapi project/1134 共 18 个接口，**多处漏字段 / 与实测不符**：`queryDynamicField`、`custom-fee-item/list`、`order-statistic/detailTotal`、`common/rmaStatus/list`、RMA 8 个端点均**未收录**；`required` 大多实测可缺且 200；运营负责人 `viewType` 在 Yapi 列为必传但页面根本不传；Yapi 退款 `sortFiled` 是拼写错误（被忽略）。
- 页面行为：勾选维度/指标复选框**不发请求**，点「确 定」且选择有变化才发 `queryMoreAnalysis`；切店铺维度下拉只重发 `queryDetail`；自定义列纯前端，点「确 定」才持久化（专家不改动生产列配置）。
- 源码：`SearchConditionDto` 的 `timeCondition / selectOptionsConditionList / inputOptionsConditionList / currencyCode / dimension / viewType / indexFields / sortField` 与实测 body 一一对应；`MppExportTypeEnum` 18 项、17 个导出 Handler 属导出链路。
- 一律以**生产实测**为准，Yapi 仅作核对参考。

## 10. 与库存罗盘（A 业务）零交叉声明

| 维度 | A 库存罗盘 | C 多平台利润（本文件） |
|---|---|---|
| 命名空间 | `gic-*` | `mpprofit-*` |
| 网关前缀 | `/gic/api/` | `/mpp/api/` |
| token 文件 | 全团统一 `~/.dsh/yecai-center/yecai-runtime-token.local` | 同上（凭据通道统一，业务口径仍零交叉） |
| 核心口径 | `dayType` 可售天数 | `timeCondition` 时间范围、`viewType`/`dimension` |
| 导出枚举 | GIC 枚举 | `MppExportTypeEnum`（18 项，页面相关 15 项） |
| AUD 币种 | 不可用 | 合法 |
| 维度白名单 | 不同 | `platform`/`userAccount`/`warehouseCode` |

> 严禁互相沿用或套用结论。
