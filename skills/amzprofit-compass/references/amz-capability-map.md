# 三域能力摘要与路由判定表

> **★ v1.4.0 集成适配（必读，优先于下文）**：本契约内化自独立 `amzprofit-center-v0.3.7`，端点 / 参数 / 口径 / 陷阱为实测资产、原样保留；但运行语境已并入业财中心总团——① 唯一 HTTP 通道是 `yecai_secure_call.py`，业务一律 `api --host datacenter --path /ratel/api/<接口>`、导出 `--path /ratel/export/export/executeExport`、导入走 `upload`；② 本包脚本 **无 `--allow-write` 参数**，下文出现的 `--allow-write` 一律理解为「写/导入前说明影响面 + 二次确认 + 按 6/7 项回传」的流程要求，不得照抄该参数；③ 下文 `resolve` 子命令**不集成**，公司码走总团 Phase 0.5 `userinfo --refresh` 回填；④ 下文三位代表人名（林澈/苏牧/顾砚）为原团三域分工，本团已**压缩为单一代表「沈岚」**一人承接三域，见 `../SKILL.md`。


> 主理人做路由判定的**唯一摘要**。业务细节以三个域 Skill 为准，本表不覆盖、不改写它们的结论。

## 分母（外部权威，不来自记忆）

| 分母 | 值 | 来源 |
|---|---|---|
| Controller | 40 | 源码 `*Controller.java` |
| 源码端点 | 148 | 源码注解解析**并剔除注释行**（`//@PostMapping(...)` 不算），按 40 个 `*Controller.java` 逐一相加 |
| **本包纳管端点** | **141** | 源码 148 − 3 个 `*/queryPageTotal` − 2 个源码 `/* 废弃 */` 端点（`transaction-detail/query-refresh-page`、`save-refresh-data-log`）− 1 个无对外路由的 job 端点（`riskAlertLlmJobHandler/test`，`ec-ratel-job` 独立应用）− 1 个异常且无业务用途的 `baseProfitV2CompanyInfo/companyInfo` |
| 导出类型 | **22** | `ExportTypeEnum` 枚举常量 |
| 枚举字典 | **12 组** | 实测 `GET /common-select/list-enums` |
| 页签 | 6 | 利润报表：店铺 / SellerSKU / ASIN / 仓库SKU / 运营负责人 / 订单汇总 |
| 费用项映射 | **85 行** | 项目内 `亚马逊费用项映射.xlsx`（店铺维度 sheet）|

端点归属（纳管口径）：报表 **36** + 成本费用 **51** + 口径看板 **30** + 下沉共用 **24** = **141**（合计对平；共用 25 中 `riskAlertLlmJobHandler/test` 已移出分母，口径 31 中 `baseProfitV2CompanyInfo/companyInfo` 已移出分母）。

> **分母三次修正的记录**：
> - v0.2.1：早期按四类注解统计得 149，漏掉两个**方法级 `@RequestMapping`** 的公式端点（`profitFormulaTypes` / `updateProfitFormulaType`）与 `customFeeTask/importExcel` → 150。
> - v0.2.2：解析器**没有剔除注释**，把 `userAccount/queryPageTotal`、`warehouseSkuDimension/queryPageTotal` 两个 `//` 注释掉的假端点算进来了 → 148。实测这两个路径报 `No static resource`，源码确认是注释状态。
> - v0.2.3：**业务决定不纳管 `*/queryPageTotal`**。源码 148 是外部事实不动，纳管口径 148 → **145**（报表域 41 → 38）。页面汇总一律 `queryTotal` + `pageTotalType=1`，理由见 `report-compass/references/api-contract.md` §5.9。
> - v0.2.9：**剔除源码废弃端点**。`transaction-detail` 的 `query-refresh-page` / `save-refresh-data-log` 位于源码 `/* 废弃 */` 区段 → 不纳管、不计入分母，纳管口径 145 → **143**（报表域 38 → 36，交易明细 9 → 7）。
> - v0.3.0：**实测补全（测试环境）**。导出入口已用页面真实 cURL 确证：`POST https://datacenter.eccang.com/ratel/export/export/executeExport`，`command.url:true` 返回可下载 OSS 直链；26 个写端点（成本 16 + 口径 9 + 报表 1）与 4 个导入端点已在 **ratel-test**（写 token 账号 `28AM84W4~17554`、公司 `bth`）真调并回读，实测 112 → **139**，未测 31 → **4**（openapi 2 / job 1 / 网关 1）。写端点 **仅测试环境** 验证，生产写仍需逐次授权与影响面说明；不打包 zip。
> - v0.3.1：**T08 店铺划款 6/6 收口（SSO token，ratel-test / 公司 bth）**。`list` 3,161 条（Closed 3,055 / Open 106；对账失败 2,243 / 成功 812 / 未对账 106；已关联 1,844 / 未关联 1,317），`bindUserAccount` 与 `retryVerify` 真调并回读成功，`update/remark` 复验并回退；写端点合计 26 → **28**（报表 1 → 3）。实测仍为 139 / 143，未测 4 不变。
> - v0.3.2：**余下 7 个子任务用 SSO token 在 ratel-test（公司 `bth`）复测**。费用分摊配置 11 全过（`restore/default` 回读值未变，业务确认非缺陷）；看板 8 全 200 且测试环境看板=报表 `profitFormulaType=1`（差异定因）；`companyInfo` 仍 9999；**22/22 导出类型逐类下载成功**；五维 229 字段三源比对核心 8 列最大差 0.13（比率列不可加）；成本改/导入后报表不变（刷新任务同日限次 `code.0003`、导入只刷最新订单）；共用底 openapi 2 + 网关 1 实测通过，仅 job 1 无对外路由 → 实测 139 → **142 / 143，未测 1**。
> - v0.3.3：**job 端点移出分母**。`riskAlertLlmJobHandler/test`（`ec-ratel-job` 独立应用，无对外路由、非对外能力）不纳管、不计入分母 → 纳管 143 → **142**（共用 25 → **24**）；实测 **142 / 142，覆盖率 100%，未测 0**。
> - v0.3.4：**T29 两条生产现象业务确认非问题（非缺陷）** → T29 转 ✅；32 项子任务 **✅30 · 🟡2**（T24 `companyInfo` Feign 响应解析失败待 ratel-mysql 日志；T31 等刷新 job，任务 `2132678385348825090` 15:32 仍 status=0 待刷新）。
> - v0.3.5：**`baseProfitV2CompanyInfo/companyInfo` 移出分母**（GET 强制 body、4 次 9999 `BaseProfitV2CompanyInfoVo` 解析失败、业务确认无用途）→ 不纳管、不计入分母；纳管 142 → **141**（口径 31 → **30**）；实测 **141 / 141，覆盖率 100%，未实测 0**；T24 转 4/4 ✅ → 32 项 **✅31 · 🟡1**（仅 T31 等 job）。
> - v0.3.6：**T31 业务确认没问题 → 置 ✅**；32 项子任务 **✅32 · 🟡0**（全绿）。分母与实测不变：纳管 141 / 实测 141（100%）。
> - v0.3.7：**`restore/default` 业务确认非缺陷、不报修**（返回 true 但回读值未变）；全量文档改为「业务确认非缺陷」，保留行为事实与「不要对外说已恢复默认」约束。子任务与计数不变。
>
> 另：`StyleFacadeImpl`（`/style/queryPage` `/queryTotal` `/summary`，款式维度）在源码里是 `@RestController`，但**在 `ratel-api` 上不可达**（`No static resource`），属 hologres 模块内部 Feign 端点，不计入本包分母。

## 一、报表域（林澈）

**回答什么**：某个期间、某个币种下，各维度赚了多少、钱从哪来、花到哪去。

| 功能 | 端点 | 状态 |
|---|---|---|
| 店铺利润 | `/userAccount/queryPage` `/queryTotal` `/summary` | ✅ 30 条 / 8 字段三源对平（`summary` 30 天，差 ≤0.05）；页面汇总走 `queryTotal` |
| SellerSKU 利润 | `/sellerSku/queryPage` `/queryTotal` `/summary` | ✅ 三端点全通：509 条 + 三源对平；仓储费口径按 `pageType` 分叉；**`costType` 1/2/4/5 四口径已各测一次**（只变成本与利润列） |
| ASIN 利润 | `/productAsin/*` 同上 3 个 | 🔶 `queryPage` 389 条 + 三源对平（走 else 分支）；页面汇总走 `queryTotal` |
| 仓库SKU 利润 | `/warehouseSkuDimension/*` 3 个 + `checkStyleDataExists` | 🔶 380 行 + 自家三源对平 ≤0.03；`checkStyleDataExists` ✅ `existStyles=true`（只判本 token 公司，入参公司码不生效）；**费用是其他维度 4.72 倍，跨维不可比** |
| 运营负责人利润 | `/sellerUser/*` 3 个 | ✅ **67 行**（非 18,409）+ 三源对平 |
| 订单汇总 | `/order-summary/*` 4 个（`order/list` `order/detail` `page/total` `getOrderReportSearchEnums`） | ✅ 四个全通：**79,870 单** + 详情=列表行全等 + 页脚=逐行求和（差 0.01）+ 枚举 8 组；`ORIGINAL` 三分支，单店判定只认条件数组 |
| 交易明细 | `/transaction-detail/*` 7 个 | ✅ 分页 7,181 行 + 汇总 11 列全对平；上/下拉 4 个全通；`query-refresh-page` / `save-refresh-data-log` 源码标废弃，已剔除不纳管 |
| 店铺划款记录 | `/financial/group/*` 6 个 | ✅ 6/6 已实测（生产 0 条；ratel-test SSO token 3,161 条）：`list` 分页/筛选（bindStatus=2 1,313、operateTime 12-01~12-15 1,102、fundTransferTime 5）、枚举 6 组、未关联数 1,317→1,316；`update/remark` 回读并回退；`bindUserAccount` 绑定 `702530570`（`ec_account_empty`→`yiqianshangmao_DE`，无解绑 API）；`retryVerify` `985130108`（对账失败 2→对账中 3）；重绑报 9999 NPE、非 Closed+FAIL 报 0012 |
| 财务明细报表（分摊明细） | `/financial/detail/report/*` 3 个 | 🔶 3 个全 200：`data/page` 返回 12 条待分摊数据（`pageNo` 返回总页数）；`detail/page` 已分摊明细本 token 公司各月 0 条；`detail` 的 `id` 不按公司过滤（`id=1` 返回 `aigou`） |
| 导出 22 类 | `/export/executeExport`（独立服务） | ✅ 入口已实测（`POST https://datacenter.eccang.com/ratel/export/export/executeExport`，`command.url:true` 直链）；**22/22 类型逐类实测（ratel-test，SSO token / 公司 `bth`）**：全部返回直链并下载成功，含 4 个导入模板；行数见 `operations/export-contract.md` §1 |

## 二、成本费用域（苏牧）

**回答什么**：这个数是怎么算出来的、这笔费用该归谁、怎么把成本/费用改对。

| 功能 | 端点 | 状态 |
|---|---|---|
| 商品成本配置 | `/customSellerSkuCost/*` 17 个 | ✅ 17/17：读 11 全 200（`list` total=915 且值脱敏；`exception/count {}`="915" 是全量；枚举 2/6/5）；测试环境真调 4 写（`updateBatch`/`refreshHistoryOrderCost`/`flushSellerSkuCost`/`reinitErpCost`）并回读；2 导入（按 SellerSku / 仓库Sku）真实模板各 1 条成功。**v0.3.2 复验**：`updateBatch` 改 55.75→155.75→恢复并回读、`fmsCostVersion` 变化；`refreshHistoryOrderCost` 同日再提交被 `code.0003 该任务已经存在，禁止重复提交` 拒（`checkDuplicateTask` 近 1 天限次），11:25 建的任务 status 仍 0；`sellerSkuFeeImport` 导入 99.99 成功但**空列把采购税费/头程运费清零**，报表 `grossProfitTotal` 改前/改后均 −236.99（导入只刷最新订单） |
| 成本变动日志 | `/CustomSellerSkuCostUpdate/page` | ✅ 200，total=564、12 字段/行 |
| 仓库SKU成本开关 | `/customWarehouseSkuMaintainSwitch/*` 2 个 | ✅ `findSwitch`=1；`updateSwitch/{onOff}` 测试环境真调 0→1→0 并回读（GET 也是写） |
| FBA 批次成本 | `/inventoryBatchNoDetail/exception/count` | ✅ 200，`data=0` |
| 线下费用项管理 | `/customFeeItem/*` 5 个 | ✅ 5/5：`list` 3 项、`list/mapping` 3 项；`save`（form 参数，自动生成费用项编码）/`batchSaveOrUpdate`/`delete` 测试环境真调并回读 |
| 线下费用分摊任务 | `/customFeeTask/*` 8 个（含 `importExcel` 导入） | ✅ 8/8：`pageList` total=2（38 字段）、`queryProduct` type=2 → 24,399、`queryPlatformUser` 需 `value` → 231、枚举 3；`batchAdd`/`update`（须全量字段）/`delete`/`importExcel`（成功 1 条）测试环境真调并回读 |
| 分摊任务明细/文件 | `/customFeeDocument` `/customFeeTaskFileInfo` | ✅ `document/pageList` 0 条；`taskFileInfo/pageList` total=1（19 字段，`ossLink` 含签名，勿外传） |
| 费用分摊配置 | `/baseProfitV2Share/*` 11 个 | ✅ 11/11 已实测（SSO token / ratel-test / `bth`）：读 7 全 200（`shareType` 6 / `specify/share/type` 3 / `cost` 24 / `costType` 8 / `page?monthly=2025-11` 24 配置、`2026-11` 0 条 / `log/page` / `none/share/count`=0）；`update`（id `…209` 0→1→0）、`save/specify/share`（`dataShareType` 2→1）、`importExcel?id=…208`（`导入成功`，回读 `shareType=3`/`dataShareType=1`）均回读；`restore/default` 返回 true 但回读值未变（源码把旧值写回 entity；**2026-12-15 业务确认非缺陷、不报修**） |
| 指定分摊商品选择 | `/profit/formula/amazon/listing/*` 4 个 | ✅ 4 全通（site 18 / userAccount(US) / product total=20,065 / product/all 全量超大） |

> 「分摊明细页」（`/financial/detail/report/share/detail*` 3 个）**已计入报表域**，此处不重复计。本域只解释其口径，不另立端点归属。

## 三、口径看板域（顾砚）

**回答什么**：这个「利润」是按什么公式算的、关账了没有、为什么两个页面数字不一样。

| 功能 | 端点 | 状态 |
|---|---|---|
| 利润看板 | `/profit/dashboard/*` 8 个 | ✅ 8/8（ratel-test / `bth` / 2026-11 全 200）：`top` 27 行（sum grossProfit 1,567,409.81）、`incomeStatistic` 18 字段（1,567,409.74 / 1,856,943.29 / −289,533.55）、`riskAlert` 9 项、`adAnalysis`/`storageAnalysis` pieList 0、`orderDashboard` 5 卡、`orderDashboardChart` 按月 1 点、`comparison` 200。`top`/`adAnalysis`/`storageAnalysis`/`incomeStatistic` 必须带 `inputOptionsConditionList: []`；**测试环境看板数=报表 `profitFormulaType=1`（看板固定用自定义公式）**，生产环境 1107/0 属旧环境数据、不作基线 |
| 自定义公式 | `/profit/formula/list` `/save` `/customSummaryCalFormula` `/profitFormulaTypes` `/updateProfitFormulaType` 5 个 | ✅ 5/5：读 3 通（`list` 113 字段 / `types` 2 项 / `customSummaryCalFormula` []）；`save`（须带齐全部 `requiredFlag=1` 字段）与 `updateProfitFormulaType` 测试环境真调并回读 |
| 关账 | `/profit/close-bill/list/{year}` `/status` `/log` | ✅ 3/3：`list/2026` 12 月（1~6 已结账）/ `log` total=38；`status` 测试环境真调 2026-10 结账→反结账并回读 |
| 报表勾选框配置 | `/profit-check-box/*` 2 个 | ✅ `listConfig` 需 `pageKey`（`sellerSkuSummary` → 1 项 showRatio）；`saveOrUpdateBatch` 测试环境真调并回读（已恢复） |
| 筛选条件方案 | `/search-condition/*-view-plan` 4 个 | ✅ 4/4：`get-view-plan-list` 200 []；`add`/`update`/`delete-view-plan` 测试环境真调并回读 |
| 页面列配置 | `/page-columns/*` 2 个 | ✅ `getConfig` 200（customFeeColumns 3 / `pageValue` 为 JSON 字符串）；`saveOrUpdateConfig` 测试环境真调并回读 |
| 公司信息/初始化状态 | `/baseProfitV2CompanyInfo/*` `/baseProfitV2CompanyInitStatus/*` | ✅ 4/4 通过：`client/companyCode` `["bth"]`、`validWhitelistCompany` true、`queryNotInitCostCompanyCodes` `[]`、`updateInitCostStatusByCompanyCodes` 200；`companyInfo`（GET 强制 body、4 次 9999 `BaseProfitV2CompanyInfoVo` 解析失败、无业务用途）已移出分母、不纳管、不调、不报 |

## 四、路由判定表

| 用户说法 | 路由 |
|---|---|
| 各店铺/各 SKU/各 ASIN 赚了多少、利润多少、毛利多少 | report |
| 交易明细、订单、划款、钱去哪了 | report |
| 成本怎么算的、成本口径、改了成本利润变不变 | cost（解释）+ caliber（口径定义） |
| 线下费用、费用分摊、这笔费用归谁 | cost |
| 利润公式、加一个费用项、毛利率定义 | caliber |
| 关账、能不能改、锁没锁 | caliber |
| 看板、趋势、同环比 | caliber（数据来自 report 或 dashboard） |
| 导出利润报表 | report + 交付契约 |
| 导入成本/费用 | cost + 导入契约 |

## 五、三个必须一起说的口径

| 概念 | 本域含义 | 容易混的别域含义 |
|---|---|---|
| 「利润」 | 亚马逊利润 2.0 自有利润公式（可配置，默认系统公式） | 易仓多平台利润的「预估毛利」、结算利润的「结算利润」——**三套不同口径，不得互相顶替** |
| 「成本」 | 由 `costType` 决定：1 商品成本配置 / 2 FBA进销存 / 4 ERP先进先出 / 5 月末加权 | 库存罗盘的「库存成本」按库存计价，不是利润口径 |
| 「费用」 | 平台费项经映射后的费用项 + 线下费用 + 分摊费用 | 结算利润的「已结算费用」是平台实际扣款口径 |
