# 金蝶云星空域 · 操作 × 接口总表（operation-matrix）

> 本文件是 `kingdee-compass` 的**一页速查总纲**：15 个业务 tab（配对 5 + 库存明细账 10）的列表接口、推送 / 删除 / 导出枚举、账套与下载通道一次看全。逐字段、逐下拉、逐实测样本一律以对应 `tab-*.md` / `kingdee-*.md` 为准，本表不覆盖、不改写它们。

## 0. 三页面 + 双域名 + 下载中心

| 页面 | 前端路由（`https://home.eccang.com/entry/<entryId>/ERP/fms#`） | 主要资料 |
|---|---|---|
| 金蝶授权管理 | `/kingdee/authorization-management` | `kingdee-auth.md` |
| 云星空配对（5 tab） | `/kingdee/starry-sky-match` | `tab-pairing-*.md` ×5 |
| 库存明细账（10 tab） | `/kingdee/inventory-detail`（默认停在采购入库） | `tab-inventory-*.md` ×10 |

| 域名 | 角色 | 调用方式（统一脚本 `yecai_secure_call.py`） |
|---|---|---|
| `saasfcs.eccang.com` | 新工程 `ec-saas-fcs`：列表 / 下拉 / 配对保存 / 取消配对 等 | `api --host saasfcs --path /fcs/api/<p> --body '<json>'`（头：`x-access-token` + `x-project-token-v2` + **`Authorization: <JWT>`**） |
| `fcs.eccang.com` | 老工程 `ec-fcs`：`web/*` 推送、删除、导出、导入、自动配对、明细弹窗 | `api --host fcs --path /fcs/api/<p> --body '<json>'`（同上头） |
| `base-api.eccang.com` | 下载中心：`POST /api/v1/download-center/task/{uniqueId}` | `api --host base --path /api/v1/download-center/task/{uniqueId} --body '{}'`（头：`Authorization: Bearer` + `company`） |

- 三域名统一前缀 `https://<域名>/fcs/api/`；下载中心接口**不在** `/fcs/api` 前缀下。
- 鉴权同源：三个域名都用同一个易仓 SSO JWT（`~/.dsh/yecai-center/yecai-runtime-token.local` 的 `X_ACCESS_TOKEN`）。
- **★ 金蝶两个业务 host（`saasfcs` / `fcs`）的所有请求都额外带标准 `Authorization: <JWT>`（裸 token，不带 Bearer）**——由 `yecai_secure_call.py` 在 `api` 与 `upload` 出口统一注入，零明文回显；缺此头会被服务端拒绝（fcs `web/*` 返回 HTTP200 + 9999「请您先登录」）。下载中心 `base` 是全团共用链路，仍走 `Authorization: Bearer` + `company`，**不**改裸 token（脚本无法区分调用方是否金蝶，改了会破坏 A/C/D/E 域下载）。
- 下载全链路：`fcsExport`（`fcs`，body `{accountSetId, exportTypes:[...], params:"<筛选条件 JSON 字符串>"}`）→ `result` 是 `uniqueId` → `download-center/task/{uniqueId}` 轮询到 `status=已完成` → 取 `fileName` / `fileOssUrl` 下载（签名直链有时效，GET 不带自定义头）。下载导出与下载中心必须同一登录账号。
- 账套切换：右上角下拉（`authorization/list` 取列表，如 `金蝶云星空 - qiwai`），切换本身**不发业务接口**；下一次「搜索」时 `accountSetId` 才变。两个账套数据与推送状态各自独立。

## 1. 库存明细账 · 10 个业务 tab（列表 `saasfcs`，其余 `fcs`）

| # | tab（面板 id） | 列表接口（POST `saasfcs` `/fcs/api/...`） | 单据前缀 | 推送金蝶方式 → `billType` | 删除接口（`fcs` `/fcs/api/...`）+ 条件键 | 导出枚举 `exportTypes` | 契约 |
|---:|---|---|---|---|---|---|---|
| 1 | 采购入库 | `adsPurchase/getFcsAdsPurchaseList` | CCR | 单按钮 → `CcrStkInStock`（`web/fcsBillTaskList/add/task`） | `adsPurchase/deleteK3DocNum` · `ccrDeleteCondition` / `deleteList` | `FCS_ADS_PURCHASE` | `tab-inventory-purchase-in.md` |
| 2 | 销售出库 | `adsSalesOrders/getFcsAdsSalesOrdersList` | XSC | **下拉 2 项**：销售出库单 `XscSalOutStock` / 发货通知单（未实测） | `adsSalesOrders/deleteK3DocNum` · `xscDeleteCondition` / `deleteList` | `FCS_ADS_SALES_ORDERS` | `tab-inventory-sales-out.md` |
| 3 | 销售退货 | `adsReturnOrders/getFcsAdsReturnOrdersList` | XST | 单按钮 → `XstSalReturnStock` | `adsReturnOrders/deleteK3DocNum` · `xstDeleteCondition` / `deleteList` | `FCS_ADS_RETURN_ORDERS` | `tab-inventory-sales-return.md` |
| 4 | 头程出库 | `adsFirstShippingOut/getFcsAdsFirstShippingOutList` | TCC | 单按钮**按条件推** → `TccStkTransferOut` | `web/adsFirstShippingOut/deleteK3DocNum` · `tccDeleteCondition`（对象，无 deleteList） | `FCS_ADS_FIRST_SHIPPING_OUT` | `tab-inventory-first-leg-out.md` |
| 5 | 头程入库 | `adsFirstShippingIn/getFcsAdsFirstShippingInList` | TCR | **下拉 3 项**：分步式调入单 `TcrStkTransferIn` / 直接调拨单 `TcrStkTransferDirect` / 采购入库单 `TcrStkInStock` | `web/adsFirstShippingIn/deleteK3DocNum` · `deleteList` 按 3 个 billType 分组（无按条件） | `FCS_ADS_FIRST_SHIPPING_IN` | `tab-inventory-first-leg-in.md` |
| 6 | 其他出库 | `adsMisDeliveryOrders/getOtherFcsAdsFirstShippingOutList` | QTC | 单按钮 → `QtcStkMisdelivery`（未勾选也可按条件推） | `web/adsMisDeliveryOrders/deleteK3DocNum` · `qtcDeleteCondition` / `deleteList` | `FCS_ADS_MIS_DELIVERY` | `tab-inventory-other-out.md` |
| 7 | 其他入库 | `adsMiscellaneous/getOtherFcsAdsFirstShippingInList` | QTR | 单按钮 → `QtrStkMiscellaneous` | `web/adsMiscellaneous/deleteK3DocNum` · `qtrDeleteCondition` / `deleteList` | `FCS_ADS_MISCELLANEOUS` | `tab-inventory-other-in.md` |
| 8 | 组装拆卸 | `adsAssembleApp/getAssembleAppList`（明细 `getAssembleAppDetail`） | —（无数据） | 单按钮 → **`web/adsAssembleApp/pushByRecord`**（非 add/task）· `ZzcStkAssembleApp` | `web/adsAssembleApp/deleteK3DocNum` · 仅 `deleteList`，空选前端拦截「请选择要删除的单据!」 | `FCS_ADS_ASSEMBLY` | `tab-inventory-assemble.md` |
| 9 | 标准应收（按日汇总） | `adsReceivableOrders/getFcsAdsReceivableOrdersDailySummaryList`（明细 `web/adsReceivableOrders/getFcsAdsReceivableOrdersList`，`receivableDailySk` 定位） | YSD | **下拉 2 项**：标准应收单 `YsdArReceivable`（menu `arReceivable`）/ 销售退货单 `YsdSalReturnStock`（menu `salReturnStock`） | `web/adsReceivableOrders/deleteK3DocNum` · `ysdDeleteCondition` / `deleteList` | 列表 `FCS_ADS_RECEIVABLE_ORDERS_DAILY_SUMMARY` / 明细 `FCS_ADS_RECEIVABLE_ORDERS` | `tab-inventory-standard-receivable.md` |
| 10 | 费用应收（按日汇总） | `adsCostReceivableOrders/getFcsAdsCostReceivableOrdersDailySummaryList`（明细 `web/adsCostReceivableOrders/getFcsAdsCostReceivableOrdersList`，`receivableDailySk` 定位） | FYS | 单按钮（无下拉）→ `FysCostReceivable`，`userAccountList` 取行 `userAccount` | `web/adsCostReceivableOrders/deleteK3DocNum` · `fysDeleteCondition` / `deleteList` | 列表 `FCS_ADS_COST_RECEIVABLE_ORDERS_DAILY_SUMMARY` / 明细 `FCS_ADS_COST_RECEIVABLE_ORDERS` | `tab-inventory-fee-receivable.md` |

**库存明细账共性规则（每 tab 都成立，细节看各 tab）**

- 推送金蝶主通道：`POST fcs /fcs/api/web/fcsBillTaskList/add/task`，body `{kdBillNos[], accountSetId, taskSource:1, wareHouseCode[], billType, pushCondition}`；响应 `result:["<推单任务编号>"]`，**推单任务编号必须回传用户**（异步回写 `sendStatus`，不是即时生效）。**例外**：组装拆卸走 `web/adsAssembleApp/pushByRecord`（body `{accountSetId, billType, taskSource:1, pushCondition: JSON 字符串（含 pageNo/pageSize）}`，或勾选时 `{kdBillNos, wareHouseCode}`）。
- 删除金蝶单据：勾选里没有 `sendStatus==="1"`（推送成功）→ 前端拦截「无请求数据 / 已选择单据,无推送成功单据，无法【删除金蝶单据】」，**不发请求**；有成功行 → `deleteList:[{billType, kdBillNos}]`；**空选**多数 tab 走按条件删除 `xxxDeleteCondition`（对象，无 pageNo/pageSize；组装拆卸 / 头程入库不支持按条件）。响应统计 `{total,success,fail,notExistCount,failBillNo,notExistList}`，页面弹「已删除N条」。
- `sendStatus`：页面显示为 0 未推送 / 1 推送成功 / 2 推送失败；行对象里可能是字符串，按 `String(sendStatus)` 比较。
- 默认日期窗口常为「当前月（如 2026-11）+ 隐藏不推送（`hideLimit=1`）」→ total 0 是**数据窗口问题而非没数据**；各 tab 实测数据窗口与 `dateType` 差异见 §1.1。`hideLimit` 仅在部分 tab 存在（销售退货 / 其他入库 / 标准应收等），没有该字段的 tab 不要硬塞。
- 导出 `params` 是**筛选条件 JSON 字符串**（`JSON.stringify(查询体)`），不是对象；`fcsExport` 的 `result` 就是 `uniqueId`。

### 1.1 数据窗口 / 时间字段速查（实测）

| tab | 数据月份 | `dateType` 要点 | 其他陷阱 |
|---|---|---|---|
| 采购入库 | 2026-01 集中 | 默认业务时间 `1` | 默认 2026-11 空；示例单 `CCR20260130000000625` |
| 销售出库 | 2026-01 集中 | 默认 `1` | 推送下拉第二项「发货通知单」billType 未实测 |
| 销售退货 | 2026-01~03（1 条） | **业务时间 1 全年各月均为 0，必须切「更新时间」且 `dateType=4`** | 默认勾「隐藏不推送」`hideLimit=1`；月范围最多跨 3 个月 |
| 头程出库 | 2024-04~05（8 条） | 默认 `1` | 2025/2026 任意月均 0；日历需翻两年 |
| 头程入库 | 2024-01~2026-07 | 默认 `1` | 2026-08 之后为 0 |
| 其他出库 | 2024-04~2026-07 | 默认 `1` | 2026-08 之后为 0 |
| 其他入库 | 2024-11~2026-07 | 默认 `1` | 默认勾 `hideLimit=1`；取消勾选即触发搜索 |
| 组装拆卸 | — | 业务 1 / 更新时间 4 均探测 | **两个账套全时段 `total` 恒为 0**；空选推送返回 `code 9999` + 空白 error toast |
| 标准应收 | 2023-10~2024-04（6 条） | 业务 `1` 空；**更新时间 `dateType=3` + 2026-06 窗口 + `hideLimit=0` → 6 条** | 按日汇总一行 = 一天 × 店铺 × 交易类型；明细弹窗按 `receivableDailySk`；非法 `dateType=4` 后端不过滤 |
| 费用应收 | 2024-04（9 条） | 业务 `1` + 2024-04 → 9 条；更新时间 `3` | 仅 5 个筛选项，**无** `hideLimit` / 平台 / 交易类型 / 仓库 |

## 2. 云星空配对 · 5 个 tab（列表 + 下拉 `saasfcs`，推送类 `web/*` 在 `fcs`）

| tab | 列表接口（POST `saasfcs` `/fcs/api/`） | 配对 / 配置（`saasfcs`） | 取消配对（`saasfcs`） | 自动配对 `autoMatchModule`（GET `fcs` `/web/autoMatchConfig/getAutoMatch`） | 筛选导出 `exportTypes` | 导入 `importType` | 契约 |
|---|---|---|---|---|---|---|---|
| 店铺配对 | `/store/getFcsStoreList` | 客户 `/store/matchK3Store`；结算组织 `/store/matchK3OrgStore`；退货仓 `fcs /web/store/matchK3WarehouseStore` | `/store/cancelMatchK3Store`（`linkId`） | `STORE_MATCH` | 无 `FCS_*` 筛选导出；仅业务资料 `K3_COMPANY/K3_STORE/K3_SUPPLIER/K3_WAREHOUSES/K3_PRODUCTS/K3_EXPENSE` | `STORE` / `ORG_STORE` / `WAREHOUSE_STORE`（3 入口） | `tab-pairing-shop.md` |
| 产品配对 | `/product/getFcsProductList` | `/product/matchK3Product` | `/product/cancelMatchK3Product` | `PRODUCT_MATCH` | `FCS_PRODUCTS` | `LISTING` | `tab-pairing-product.md` |
| 仓库配对 | `/warehouses/getFcsWarehousesList` | `/warehouses/matchK3Warehouses` | `/warehouses/cancelMatchK3Warehouses` | `WAREHOUSE_MATCH` | `FCS_WAREHOUSES` | `WAREHOUSE` | `tab-pairing-warehouse.md` |
| 供应商配对 | `/supplier/getFcsSupplierList` | `/supplier/matchK3Supplier` | `/supplier/cancelMatchK3Supplier` | `SUPPLIER_MATCH` | `FCS_SUPPLIER` | `SUPPLIER` | `tab-pairing-supplier.md` |
| 费用项目配对 | `/expense/getFcsExpenseList` | `/expense/matchK3Expense` | `/expense/cancelMatchK3Expense` | `EXPENSE_MATCH` | `FCS_EXPENSE` | `EXPENSE` | `tab-pairing-fee-item.md` |

**配对共性规则**

- 保存类接口 body 用 `ecId`（易仓记录 ID）+ `kdNumber`（金蝶编码）；退货仓的 `kdNumber` 是 `"编码|名称"` 拼接（`matchK3WarehouseStore`，`fcs`）。
- 批量导入统一两步：`POST fcs /fcs/api/web/export/exportMatch`（multipart `file` + `accountSetId` + `importType`）→ `POST fcs /fcs/api/web/export/queryImportInfo`（`{pageNo,pageSize,importType}`）；失败/部分成功记录带 `importErrorOssUrl`（异常明细 xlsx 的带签名临时链接，可直接 GET 下载）。`importType` 7 值：`LISTING / STORE / SUPPLIER / WAREHOUSE / EXPENSE / ORG_STORE / WAREHOUSE_STORE`，非法报 `CODE_0001`。
- 「下载金蝶业务资料」= `POST fcs /fcs/api/web/export/fcsExport`，`exportTypes:["K3_COMPANY","K3_STORE","K3_SUPPLIER","K3_WAREHOUSES","K3_PRODUCTS","K3_EXPENSE"]`；「刷新金蝶业务资料」= `POST fcs /fcs/api/web/basicDataTask/syncBasicDataByAccountSetId`。两者均为**写/刷新类**，需二次确认。
- 下拉一次性拉全量 + 前端本地过滤（输入关键字不发请求）；金蝶侧基础资料下拉：客户 `GET /store/getK3StoreList`、结算组织 `GET fcs /web/company/getK3CompanyList`、退货仓 `GET /warehouses/getK3WarehousesList`、物料 `GET /product/getK3ProductList`、仓库 `POST /common/queryK3Warehouse`、供应商 `POST /common/queryK3Supplier`、费用项目 `POST /common/queryK3Expense`、公司 `POST /common/queryK3Company`。
- 各 tab 筛选维度**不同构**：费用项目配对没有 使用组织 / 创建时间 / 状态（只有配置状态 / 费用名称 / 费用类型 / 金蝶费用项目）；产品配对时间类型用专属 `GET /product/timeSearchType`（不是 `/common/timeSearchType`）。

## 3. 金蝶授权管理

- 页面：`#/kingdee/authorization-management`（财务 → 金蝶授权），列表 `GET saasfcs /fcs/api/authorization/list`。
- 「新增应用授权」→ 选「星空版 金蝶云授权」→ 弹窗「金蝶云星空授权」：**公有云** 7 项（账套名称、账套ID、环境类型、用途、集成用户、应用ID、应用密钥）；**私有云** 再加「服务Url」（格式 `http://***/k3cloud/`）。用途单选 生产 / 测试。
- 实测一次提交失败：`授权失败 / 授权用户:<user> / 金蝶组织接口调用失败 / 登陆账号/登陆密码/服务器IP和账套ID无效`，根因疑似环境类型（私有云 vs 公有云域名）、服务Url 格式、账套ID 来源（`select FDATACENTERID from T_BAS_DATACENTER`）或账号权限。详见 `kingdee-auth.md`（含 4 条推测原因与后续待办）。

## 4. 金蝶 WebAPI / 数据字典 / 业务与开发资料

| 资料 | 内容 | 文件 |
|---|---|---|
| WebAPI 接口契约 | 协议外壳、登录 5 种方式与签名、25 官方接口 + 53 Apipost 实测接口、错误码 0-15、28 条字段坑、检查清单 | `kingdee-webapi-contract.md`、`kingdee-webapi-catalog.json` |
| 字段附录 | 10 单据表单 / 36 分组 / 1217 字段（View 去 F 前缀、ExecuteBillQuery 写带 F 全名） | `kingdee-field-appendix.md`、`kingdee-webapi-field-appendix.json` |
| 数据库表结构 | 6271 表 / 78137 字段 / 1807 外键；38 模块地图；主键启发式边界 | `kingdee-db-notes.md`；全量字典 `db-dictionary/`（34 分类 + 总索引 + 外键清单，按表查） |
| 业务知识（财务） | 业财一体五段链路、七个业务动作留痕、对账四口径、审核开关 | `kingdee-finance-manual.md` |
| 开发集成 | BOS 分层与插件体系、动态表单 / 单据转换插件事件链、集成接口速查 | `kingdee-dev-integration.md` |
| 授权实操 | 授权表单、失败报错与原因分析 | `kingdee-auth.md` |
