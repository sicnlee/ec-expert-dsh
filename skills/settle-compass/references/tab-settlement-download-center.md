# D 结算利润 · 下载中心与 19 个下载/导出功能 运行时契约

> **来源**：生产页面逐条件实测（2026-12-09 / 12-10）+ 浏览器抓包 + 前端 bundle `sr3-index2.js` 源码反查；证据底稿不随专家包分发，本文只保留运行时契约结论。

---

> 【专家包内运行时契约 · D 结算利润】本文由生产页面逐条件实测整理，供 `settle-compass` 在运行时把自然语言组装成查询参数、下钻与导出请求。**抓包 / 截图 / bundle 底稿不随专家包分发**，本文只保留运行时需要的契约结论。
>
> ## 业务隔离红线（最高优先级）
> - 本文件只记录 **D / 结算利润（`/mpf/api/**` 七页签）** 的接口、页面属性、请求参数、值域与字段；**严禁**与 `gic-compass`（库存罗盘 `/gic/api/**`）、`mpprofit-compass`（多平台利润 `/mpp/api/**` + `/scs/api/**`）互相套用接口 / 字段 / 枚举 / 参数校验 / 导出行为。
> - **C 是预估毛利、D 是结算利润**，同一句「毛利」两边数字必然不同，结论旁必须写明口径。
> - 两条红线：① 专家运行时**禁 SQL**，只走 HTTP 接口；② 业务 token 只存包外 `~/.dsh/yecai-center/yecai-runtime-token.local`，绝不进包 / zip / 日志 / 交付物；JEV apiKey 为非明文载体、运行时零回显。
> - **取数通道唯一**：`yecai_secure_call.py api --host datacenter --path /mpf/api/...`（须加 `MSYS_NO_PATHCONV=1`）；mpf 取不到 → 如实回报「取数未完成」，**不得换源兜底**（nexus / ratel 旧通道已物理移除）。
> - 认证失效是 **HTTP 200 + 业务码 `9999` + 中文「登录失效」**，不是 401；此时停下、提示用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure）。
## 意图识别卡（速查 · 路由层）

> 下方 §1 是同一张卡的详细展开版；本节供主理人「马上分辨用户问的是哪个业务功能」时优先读。

| 项 | 值 |
|---|---|
| 所属 tab | **下载中心 / 19 个下载导出功能（横跨 7 个 tab）** |
| **归属键** | 导出 `/hub/export/export/executeExport` + 下载中心 `/api/v1/download-center/task` |
| 典型问法 / 关键词 | 结算利润语境下的「导出 / 下载 / 发我 Excel 链接」；按列表格式 / 账单格式导出；下载日期明细 / 各类明细 / 费用汇总 / 费用明细 |
| 易混淆点 | ★ 4 个枚举带 **`SETTLEMENT_` 前缀**（`SETTLEMENT_REPORT` / `SETTLEMENT_REPORT_BILL` / `SETTLEMENT_EC_FEE_ITEM` / `SETTLEMENT_PLATFORM_FEE_ITEM`），旧手册判「hub 未注册、不可用」是错的；「日期明细」与「XX明细」共用同一 `*_DETAIL` 枚举，仅靠 `dimension: null` ↔ `"settlementExportMoreDetail"` 区分；结算报告两项带 `suffix:"ZIP"`；**导出任务与下载中心必须同一登录账号**，入口 `<entryId>` 由当前会话提供、不得硬编码；`fileOssUrl` 是有时效的签名直链，GET 时不要带自定义头 |
| 与相邻 tab 边界 | vs C 域导出（枚举 / 文件名前缀 `多平台利润_` vs `结算利润_` / `systemCode` 全不同，严禁混用）；本文件是页面按钮级链路，`export-contract.md` 是 API 级契约，两者互补 |

**承载代表**：`yecai-settle-representative`（陆清源）—— `settle` / `both_settle` 只派他，**不得派盈致明**。

**挂起项**：文中标注「待确认 / 挂起 / 未实测 / 未真实提交」的条目**不作运行时结论**，遇到时如实说明未验证，不替用户拍板、不改路由脚本。


## 1. 集成后的三层导出契约结构（v1.3.0）

| 层 | 落点 | 内容 |
|---|---|---|
| **API 级契约** | `export-contract.md` | 唯一入口 `POST /hub/export/export/executeExport`、**15 个 `exportType` 全部实测可用**、最小请求体、`dateType` 必填、下载中心轮询、`fileOssUrl` 签名直链 |
| **页面按钮级契约** | 本文（`tab-settlement-download-center.md`） | **7 tab × 19 个下载/导出按钮**逐项真实点击记录：按钮文案 → `exportType` → `dimension` / `suffix` → 下载中心任务名 / 文件类型；控件形态、通知浮层、踩坑 |
| **逐 tab 查询契约** | 另外 7 份 `tab-settlement-*.md` | 各 tab 查询条件、汇总/明细双视图、下钻详情、列定义；导出按钮归属见本文 |

> ★ **历史误判已在 v1.3.0 更正**：旧版 `export-contract.md` 写「结算报告 / 费用项目映射导出不可用、hub 未注册」是**用错枚举名**导致的，真实枚举带 `SETTLEMENT_` 前缀，四个按钮全部跑通。详见 `export-contract.md` §6；本文 §4 / §8 保留当时的核对过程作为追溯。

---

## 2. 环境与入口（★ 账号体系必须一致）

| 项 | 值 |
|---|---|
| 业务页入口 | **`https://home.eccang.com/entry/<entryId>/ERP/settlement_profit#/settlement-profit/index`**（登录账号由当前会话提供，`<companyCode>` / `<userId>` 由 `userinfo` 自动回填） |
| 历史演示入口 | 如意版演示环境——曾出现「当前浏览器登录账号与地址不匹配」，**不可用于当前账号** |
| 下载中心 | **`https://home.eccang.com/entry/<entryId>/ERP/universal_system#/download-center`**（与业务页**同一账号体系**，跨账号看不到任务） |
| 数据域名 | `datacenter.eccang.com`（executeExport/业务）、`download-center-api.eccang.com`（下载中心列表）、`erp-fms-sz.oss-cn-shenzhen.aliyuncs.com`（OSS 文件） |
| 前端 | 结算利润 Vite SPA，bundle `sr3-index2.js`（1.35 MB，`exportType` 常量与 `Qi` / `bT` / `q3` 导出函数的源码反查来源） |
| 抓包证据 | 逐项实测抓包与 19 项关联清单为调研底稿，**不随专家包分发**；本文只保留运行时契约结论 |

> **★ 账号体系红线**：导出任务与下载中心必须**同一登录账号**，跨账号看不到任务；入口 `<entryId>` 由当前会话提供，运行时不得硬编码。

---

## 3. 端到端链路（本批逐项实测，与手册 §3 一致）

```
① 页面点「下载/导出」图标或下拉菜单项
② 前端 Qi({exportCondition, exportType[, dimension][, suffix]})
   → POST https://datacenter.eccang.com/hub/export/export/executeExport
   ← {"code":"200","data":"<32位 uniqueId>"}   （data 是任务 ID，不是文件）
③ 前端 window.postMessage({id:"downloadCenterHelper", data:uniqueId},"*")
   → 外层门户弹通知「下载文件准备中…前往导出中心」→「【任务名】已生成，立即下载 / 导出中心」
④ 前端自动轮询 POST https://download-center-api.eccang.com/api/v1/download-center/task/<uniqueId>
   ← status: 处理中 → 已完成；完成后 fileOssUrl 才有值
⑤ 下载中心列表 POST https://download-center-api.eccang.com/api/v1/download-center/task
   body {"page":1,"page_size":20,"user_id":<userId>}  → data 直接是 list（20 行），每行含 name/status/fileType/fileName/fileOssUrl
⑥ GET fileOssUrl（带 Expires/OSSAccessKeyId/Signature 的签名直链，无需鉴权头，不带自定义头）→ xlsx / zip
```

- `Qi`（HUB 通道）用于 15 个业务导出；`bT`（=`Qi` 的别名）用于结算报告/费用项目映射 4 个；`q3`（MFC 通道，`exportCategory:"url"` 同步 `window.open` 直出）仅用于**导入模板**（`SETTLEMENT_PLATFORM_FEE_ITEM_TEMPLATE`/`SETTLEMENT_REPORT_IMPORT_TEMPLATE`），**不在用户 19 项内**。★ **「导入账单」**（`tab-settlement-report.md §7`）是独立的 `/mpf/api/report-import/upload` multipart **写操作**，不走 `executeExport`、也不在 19 项内；模板下载端点仍属挂起。
- `window.postMessage` 的 `downloadCenterHelper` 是页面与门户通信的固定 id，通知浮层里有「立即下载」按钮（等价直接 GET OSS）与「导出中心」跳转链接。
- OSS 链接域名统一 `erp-fms-sz.oss-cn-shenzhen.aliyuncs.com/<companyCode>/<模块>/<报表名>/<文件名>`；签名有效期约数小时（`Expires` unix 秒），**过期需重新导出**。

---

## 4. ★ 枚举全量纠正（bundle 源码 + 本批实测双重确认）

`sr3-index2.js` 里所有 `exportType` 常量定义（变量 → 字面值）：

```text
a1e=USER_ACCOUNT_GROUP          i1e=USER_ACCOUNT_DETAIL
ebe=SELLER_SKU_GROUP            tbe=SELLER_SKU_DETAIL
Jbe=WAREHOUSE_SKU_GROUP         Qbe=WAREHOUSE_SKU_EC_FEE_ITEM_DETAIL   ewe=WAREHOUSE_SKU_DETAIL
zwe=MANAGER                     Gwe=MANAGER_DETAIL
STe=ORDER_SUMMARY               TTe=ORDER_SUMMARY_DETAIL
ZCe=SETTLEMENT_REPORT           JCe=SETTLEMENT_REPORT_BILL
XTe=SETTLEMENT_PLATFORM_FEE_ITEM   ZTe=SETTLEMENT_EC_FEE_ITEM
JTe=SETTLEMENT_PLATFORM_FEE_ITEM_TEMPLATE   QCe=SETTLEMENT_REPORT_IMPORT_TEMPLATE
```

| 手册旧写法（❌） | 页面真实枚举（✅ 本批实测） | 影响 |
|---|---|---|
| `REPORT` | **`SETTLEMENT_REPORT`** | 手册用错名 → 提交报「未配置的导出类型」→ 误判「不可用」 |
| `REPORT_BILL` | **`SETTLEMENT_REPORT_BILL`** | 同上 |
| `EC_FEE_ITEM` | **`SETTLEMENT_EC_FEE_ITEM`** | 同上 |
| `PLATFORM_FEE_ITEM` | **`SETTLEMENT_PLATFORM_FEE_ITEM`** | 同上 |

- 结算报告 2 项额外带 **`suffix:"ZIP"`**（导出为 zip 包，不是 xlsx）；其余 17 项 xlsx。
- 明细视图的「日期明细 / XX明细」**共用同一个 `*_DETAIL` 枚举**，仅靠 `dimension` 区分：`null`（日期明细）/ `"settlementExportMoreDetail"`（XX明细）。
- 明细类导出请求体必带 `timeCondition.dateType`（本批均为 `"month"`）与 `currencyCode:"RMB"`；汇总类不带 `dateType`、默认「原币种」。与手册 §2 结论一致。

---

## 5. 19 个下载项 → 契约 → 下载中心记录（全量实测，全部「已完成」）

| tab | 按钮文案 | exportType | dimension / suffix | 下载中心 taskId | 任务名 | 状态 | 类型 | 文件名 |
|---|---|---|---|---|---|---|---|---|
| 1 店铺 | `导出（汇总）` | `USER_ACCOUNT_GROUP` | — | 2146613 | 店铺汇总 | 已完成 | xlsx | 结算利润_店铺汇总_20261210105230.xlsx |
| 1 店铺 | `下载【日期明细】` | `USER_ACCOUNT_DETAIL` | null | 2146663 | 店铺明细 | 已完成 | xlsx | 结算利润_店铺明细_20261210105856.xlsx |
| 1 店铺 | `下载【店铺明细】` | `USER_ACCOUNT_DETAIL` | settlementExportMoreDetail | 2146689 | 店铺明细 | 已完成 | xlsx | 结算利润_店铺明细_20261210110241.xlsx |
| 2 SellerSKU | `导出（汇总）` | `SELLER_SKU_GROUP` | — | 2146692 | SellerSKU汇总 | 已完成 | xlsx | 结算利润_SellerSKU汇总_20261210110322.xlsx |
| 2 SellerSKU | `下载【日期明细】` | `SELLER_SKU_DETAIL` | null | 2146717 | SellerSKU明细 | 已完成 | xlsx | 结算利润_SellerSKU明细_20261210110755.xlsx |
| 2 SellerSKU | `下载【SellerSKU明细】` | `SELLER_SKU_DETAIL` | settlementExportMoreDetail | 2146855 | SellerSKU明细 | 已完成 | xlsx | 结算利润_SellerSKU明细_20261210112838.xlsx |
| 3 仓库SKU | `下载【费用明细】` | `WAREHOUSE_SKU_EC_FEE_ITEM_DETAIL` | — | 2146766 | 仓库SKU费用明细 | 已完成 | xlsx | 结算利润_仓库SKU费用明细_20261210111411.xlsx |
| 3 仓库SKU | `下载【费用汇总】` | `WAREHOUSE_SKU_GROUP` | — | 2146772 | 仓库SKU费用汇总 | 已完成 | xlsx | 结算利润_仓库SKU费用汇总_20261210111459.xlsx |
| 3 仓库SKU | `下载【日期明细】` | `WAREHOUSE_SKU_DETAIL` | null | 2146781 | 仓库SKU明细 | 已完成 | xlsx | 结算利润_仓库SKU明细_20261210111708.xlsx |
| 3 仓库SKU | `下载【仓库SKU明细】` | `WAREHOUSE_SKU_DETAIL` | settlementExportMoreDetail | 2146785 | 仓库SKU明细 | 已完成 | xlsx | 结算利润_仓库SKU明细_20261210111738.xlsx |
| 4 负责人 | `汇总-导出` | `MANAGER` | — | 2146790 | 负责人汇总 | 已完成 | xlsx | 结算利润_负责人汇总_20261210111842.xlsx |
| 4 负责人 | `明细-下载【日期明细】` | `MANAGER_DETAIL` | null | 2146795 | 负责人明细 | 已完成 | xlsx | 结算利润_负责人明细_20261210111948.xlsx |
| 4 负责人 | `明细-下载【负责人明细】` | `MANAGER_DETAIL` | settlementExportMoreDetail | 2146798 | 负责人明细 | 已完成 | xlsx | 结算利润_负责人明细_20261210111956.xlsx |
| 5 订单汇总 | `导出订单汇总` | `ORDER_SUMMARY` | — | 2146804 | 订单汇总 | 已完成 | xlsx | 结算利润_订单汇总_20261210112103.xlsx |
| 5 订单汇总 | `导出订单明细` | `ORDER_SUMMARY_DETAIL` | — | 2146805 | 订单汇总明细 | 已完成 | xlsx | 结算利润_订单汇总明细_20261210112112.xlsx |
| 6 结算报告 | `按列表格式导出` | `SETTLEMENT_REPORT` | ZIP | 2146826 | 导出列表 | 已完成 | zip | 结算报告_导出列表_20261210112409.zip |
| 6 结算报告 | `按账单格式导出` | `SETTLEMENT_REPORT_BILL` | ZIP | 2146827 | 结算报告-导出账单 | 已完成 | zip | 结算报告_导出账单_20261210112415.zip |
| 7 费用项目映射 | `平台费用项` | `SETTLEMENT_PLATFORM_FEE_ITEM` | — | 2146832 | 费用项目映射-平台费项 | 已完成 | xlsx | 费用项目映射_平台费项_20261210112502.xlsx |
| 7 费用项目映射 | `易仓费用项` | `SETTLEMENT_EC_FEE_ITEM` | — | 2146833 | 费用项目映射-易仓费项 | 已完成 | xlsx | 费用项目映射_易仓费项_20261210112513.xlsx |

> **完整 OSS 签名直链（19 条全文，含 uniqueId）见工作区 `settle-download-oss-links.txt` 与 `settle-download-oss-links.json`**，已返回用户确认。全部 `status=已完成`、`fileOssUrl` 非空、`Signature`+`Expires` 齐全。

---

## 6. 页面控件形态（源码级，逐 tab）

| tab | 视图 | 下载控件 | 菜单项 | 分发函数（bundle 坐标） |
|---|---|---|---|---|
| 店铺 | 汇总 | 纯 `title:"导出"` 图标 `onClick:S`（直接导出，无下拉） | — | `S=async()=>Qi({exportCondition:qt({...g,pageTotalType:h.value}),exportType:a1e})` @1148650 |
| 店铺 | 明细 | `icon-erp-download` + `ant-dropdown-trigger` | 下载【日期明细】(key 1) / 下载【店铺明细】(key 2) | `L=async S=>Qi({exportCondition:{...d.value,dimension:x==="2"?"settlementExportMoreDetail":null},exportType:i1e})` @1159587 |
| SellerSKU | 汇总 | 纯导出图标 `onClick:x` | — | `ebe` @1174183 |
| SellerSKU | 明细 | dropdown | 下载【日期明细】/ 下载【SellerSKU明细】 | `tbe` @1187241 |
| 仓库SKU | 汇总 | dropdown（**两个特殊枚举**） | 下载【费用汇总】(Jbe)/ 下载【费用明细】(Qbe) | `x=async M=>Qi({...,exportType:M})` @1201370（菜单 key 直接传枚举变量） |
| 仓库SKU | 明细 | dropdown | 下载【日期明细】/ 下载【仓库SKU明细】 | `ewe` @1213693 |
| 负责人 | 汇总 | 纯导出图标 | — | `zwe` @1225884 |
| 负责人 | 明细 | dropdown | **下载【日期明细】/ 下载【负责人明细】** | `Gwe` @1236776 |
| 订单汇总 | 无 radio 双子视图 | dropdown | **导出订单汇总 / 导出订单明细** | `B=async...exportType:B` @1269514（菜单 key 传枚举 STe/TTe） |
| 结算报告 | 单视图 | dropdown（`LI.ant-dropdown-menu-item-only`，class 与其它 tab 不同） | 按列表格式导出 / 按账单格式导出 | `K=async({key:he})=>bT({exportCondition:qt({...v,pageTotalType:d.value}),exportType:String(he),suffix:"ZIP"})` @1344610 |
| 费用项目映射 | radio 平台费项(0)/易仓费项(1) | **各视图一个纯导出图标**（无下拉） | — | `bT({exportCondition:qt(h),exportType:XTe})` @1295671（平台）/ `ZTe` @1303366（易仓） |

- 所有导出成功后统一：`window.postMessage({id:"downloadCenterHelper",data:uniqueId},"*")`。
- 汇总类 `exportCondition` 带 `pageNo/pageSize/sortField/sortOrder/pageTotalType`，**明细类只带 `pageNo:1` + `dateType` + `currencyCode:"RMB"` + `dimension`**（无分页/排序）。
- 汇总类 `timeCondition` 无 `dateType`；明细类必带 `dateType:"month"`（与手册 §2 一致）。

---

## 7. ★ 与用户清单的 2 处文案差异（如实记录，未擅自改用户口径）

1. **负责人 tab 明细**：用户清单写「明细：导出订单汇总、导出订单明细」，**实测该 tab 明细菜单是「下载【日期明细】/ 下载【负责人明细】」**；「导出订单汇总/导出订单明细」实际是**第 5 tab 订单汇总**的菜单（bundle @1271283）。疑似清单文案记串，已按实测记录。
2. **店铺/SellerSKU 的「导出」**：是汇总视图的纯图标（直接提交，无菜单）；而「下载【…】」是明细视图的下拉菜单项。即「导出 + 2 个下载」分属两视图，不是同一处 3 个并列按钮。
3. **费用项目映射「平台费用项/易仓费用项」**：不是下拉菜单项，而是**双子视图 radio 各自的一个导出图标**（视图0 平台费项、视图1 易仓费项）。

---

## 8. 与旧版 `export-contract.md` 的差异汇总（v1.3.0 已全部处置）

| # | 旧版手册（≤ 1.2.1） | 页面实测 | v1.3.0 处置 |
|---|---|---|---|
| 1 | 「结算报告/费用项目映射导出不可用」（4 个枚举未注册） | **全部可用**，只是枚举名带 `SETTLEMENT_` 前缀 | ✅ **已更正**：`export-contract.md` §3 / §6、`settle-compass/SKILL.md`、`capability-map.md`、`README.md`、主理人与陆清源两个 Agent 定义同步 |
| 2 | 枚举表 15 行（11 可用 + 4 不可用） | 页面实际 **15 个业务枚举**（含 4 个 `SETTLEMENT_*`），另有 2 个导入模板枚举走 MFC `q3` | ✅ 已改为 15 项全部可用 + 模板类单列 |
| 3 | 明细类导出需 `dateType` | 19 项明细类均自带 `dateType:"month"`，**无失败**（旧版记录的失败是直连时手动漏传） | 一致，保留 |
| 4 | 11 个 `exportType`「端到端实测」 | 19 个页面按钮（含 4 个新枚举）端到端实测 | ✅ 两轮实测记录已并入 `export-contract.md` §8 |
| 5 | 「店铺/SellerSKU/仓库SKU/负责人」明细下载项文案未记 | 补齐 `dimension` 区分、菜单 key、控件形态 | ✅ 已落本文 §5 / §6 与 `export-contract.md` §2 / §7 |
| 6 | 下载中心列表端点只写「单任务 `/task/<uniqueId>`」 | 补：列表 `POST /api/v1/download-center/task {page,page_size,user_id}` → `data` 是 list | ✅ 已并入 `export-contract.md` §5 |

---

## 9. 操作要点 / 复测注意事项（踩坑）

- **入口 `<entryId>` 必须与下载中心同账号**；不同账号体系的入口不可混用。
- 页面下载图标是**无文字 svg**（`use[xlink:href="#icon-erp-download"]`），VOM 里表现为 `button "erp download"`；明细/结算报告的下拉图标带 `ant-dropdown-trigger`。
- **下拉菜单 portal 挂载有延迟**：`dispatchEvent(click)` 到 trigger 后需 `bsk sync` 一拍，菜单项才出现在 DOM；菜单项用 `li.ant-dropdown-menu-item` / `.ant-dropdown-menu-item-only` 文本精确匹配 + `dispatchEvent(MouseEvent("click"))` 触发最稳。
- 通知浮层（`.home-ant-notification-notice`）堆积会遮挡操作区导致 `target_covered` / `not actionable`，批量操作前先 `querySelectorAll(...).forEach(n=>n.remove())`。
- `bsk debug requests --limit 100` 有窗口上限（`next_since` 会停住），长流程要分段 `--since <seq>` 或及时 `debug export` 抢救。
- 第 6 项（SellerSKU明细·店铺明细）首次提交 `net::ERR_FAILED` 未落库，**已补跑成功**（taskId 2146855 / uid `bb42c007fdce…`）；最终 19/19 全部完成。
- **OSS 链接有时效**（`Expires`），用户确认后若过期需重新导出；`fileOssUrl` 直接 GET 即可，**不要带任何自定义头**（带 Content-Type 会 403）。

---

## 10. 状态与产出

- **集成状态**：本契约已纳入 `settle-compass`（v1.3.0）。19 个下载项均经真实导出验证（仅生成下载任务，未做任何对账 / 删除 / 强制成功等破坏性写操作）。
- **产出**：
  - 本文（10 节页面按钮级下载契约）
  - 19 项 `exportType` / `dimension` / `uniqueId` / 下载中心任务名映射（见 §5）
  - 抓包底稿不随专家包分发
  - 完整 OSS 直链清单由下载中心实时返回，不在包内固化
- 19 项下载契约与 4 个枚举纠正已同步至 `export-contract.md` 与 `capability-map.md`。
