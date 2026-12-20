# 口径看板域接口契约

> **★ v1.4.0 集成适配（必读，优先于下文）**：本契约内化自独立 `amzprofit-center-v0.3.7`，端点 / 参数 / 口径 / 陷阱为实测资产、原样保留；但运行语境已并入业财中心总团——① 唯一 HTTP 通道是 `yecai_secure_call.py`，业务一律 `api --host datacenter --path /ratel/api/<接口>`、导出 `--path /ratel/export/export/executeExport`、导入走 `upload`；② 本包脚本 **无 `--allow-write` 参数**，下文出现的 `--allow-write` 一律理解为「写/导入前说明影响面 + 二次确认 + 按 6/7 项回传」的流程要求，不得照抄该参数；③ 下文 `resolve` 子命令**不集成**，公司码走总团 Phase 0.5 `userinfo --refresh` 回填；④ 下文三位代表人名（林澈/苏牧/顾砚）为原团三域分工，本团已**压缩为单一代表「沈岚」**一人承接三域，见 `../SKILL.md`。


> 纳管 30 个端点：读 20 个 + 写 10 个（ratel-test 测试环境，2026-12-15 真调并回读）。**v0.3.2 用 SSO token（公司 `bth`）在 ratel-test 复测**：看板 8/8 全部 200，且测试环境「看板 vs 报表」差异已定因——**看板固定用自定义公式（`profitFormulaType=1`）**，与报表默认（2）不同。**v0.3.5**：`baseProfitV2CompanyInfo/companyInfo`（GET 强制 body、4 次 9999 `BaseProfitV2CompanyInfoVo` 解析失败、业务确认无用途）移出分母，不纳管、不调、不报。写端点仅测试环境验证，生产写仍需逐次授权。`[源码]` = 读注解；`[实测]` = 已真调。

## 1. 利润看板（`/profit/dashboard`，8）`[源码]`

| 路径 | 方法 | 作用 |
|---|---|---|
| `/profit/dashboard/top` | POST | 排行（Top N 店铺/SKU 等）|
| `/profit/dashboard/adAnalysis` | POST | 广告分析 |
| `/profit/dashboard/storageAnalysis` | POST | 仓储费分析 |
| `/profit/dashboard/riskAlert` | POST | 风险预警列表 |
| `/profit/dashboard/incomeStatistic` | POST | 收入统计 |
| `/profit/dashboard/orderDashboard` | POST | 订单看板 |
| `/profit/dashboard/orderDashboardChart` | POST | 订单看板图表 |
| `/profit/dashboard/comparison` | POST | **同环比** |

**没有 `queryPage`**。看板是 8 个具体分析端点，不要按报表习惯去猜通用分页。
时间粒度走 `dashboardDateType`：`d` 日 / `w` 周 / `m` 月 / `q` 季 / `y` 年。
维度走 `dashboardDimension`：`none` / `userAccount` / `site` / `sellerSku` / `asin` …

实测线索：`/profit/dashboard/orderDashboard` 在缺 `chargeType` 时报 `column "to_rmb_" does not exist`
——**看板与报表共用同一套汇率列规则**，口径开关一致。

**看板用哪套公式（2026-12-15 ratel-test / `bth` 实测定因）**：同一公司 2026-11，看板 8 个端点全 200；`top` 27 个店铺行 grossProfit 合计 1,567,409.81，`incomeStatistic`：`grossProfitTotal=1,567,409.74`、`platformIncomeTotal=1,856,943.29`、`platformExpendTotal=−289,533.55`。与报表逐项对比：**这组数与报表 `profitFormulaType=1`（自定义公式）完全一致**，而报表默认 `profitFormulaType=2` 为 `1,219,417.64 / 1,910,031.79 / −693,642.49`。用户已选公式类型为 2 时看板仍按 1 出数 → **看板固定用自定义公式（1），不以用户已选类型/请求参数切换**。`orderDashboardChart` 的点数随 `dashboardDateType` 变：生产测试（日粒度）返回 438 个日点；ratel-test 传 `dashboardDateType=m` 只返回 1 个 `dateKey=2026-11` 的月点。`riskAlert` 9 项（规则 `GZ0002` 等）。

## 2. 自定义公式（`/profit/formula`，5）`[源码]`

| 路径 | 方法 | 作用 |
|---|---|---|
| `/profit/formula/list` | POST | 公式列表（`profitFormulaType` 决定默认/自定义）|
| `/profit/formula/save` | POST | 保存公式（写）|
| `/profit/formula/customSummaryCalFormula` | POST | 自定义汇总计算 |
| `/profit/formula/amazon/listing/*` | GET/POST | 指定分摊商品选择（4 个，成本域也在用，归属见 routing）|

`profitFormulaType`：空 → 默认系统公式；`CUSTOM` → 需同时带 `profitFormulaTemplate`（源码 `ExportController.processQueryParam` 里就是这么补的）。

## 3. 关账（`/profit/close-bill`，3）`[源码]`

| 路径 | 方法 | 作用 |
|---|---|---|
| `/profit/close-bill/list/{year}` | GET | 该年各月关账状态 |
| `/profit/close-bill/status` | POST | **开/关账**（写，开关型）|
| `/profit/close-bill/log` | POST | 关账日志 |

回答「能不能改这个月的数」的顺序：
1. `list/{year}` 拿状态
2. 已关账 → 说明状态，并声明「是否禁止修改未证实，需实测」
3. 要开账 → `status` 写操作，先说明影响面

## 4. 报表勾选框与列配置（4）`[源码]`

| 路径 | 方法 | 作用 |
|---|---|---|
| `/profit-check-box/listConfig` | POST | 勾选框配置 |
| `/profit-check-box/saveOrUpdateBatch` | POST | 保存勾选（写）|
| `/page-columns/getConfig` | POST | 列配置 |
| `/page-columns/saveOrUpdateConfig` | POST | 保存列配置（写）|

列配置会改变导出/查询返回的字段集合（源码 `AutoFillFieldsAspect` 会按 `pageKey + companyCode + userId` 取配置）
→ **同一个人换了列配置，同一个接口返回的列可能不同**。对不上字段时先查这里。

## 5. 筛选条件方案（`/search-condition`，4）`[源码]`

| 路径 | 方法 | 作用 |
|---|---|---|
| `/search-condition/get-view-plan-list` | POST | 方案列表 |
| `/search-condition/add-view-plan` | POST | 新增方案（写）|
| `/search-condition/update-view-plan` | POST | 更新方案（写）|
| `/search-condition/delete-view-plan` | POST | 删除方案（写，不可逆）|

## 6. 客户查询配置（`/customer/query/config`，2）`[源码]`

| 路径 | 方法 | 作用 |
|---|---|---|
| `/customer/query/config/get` | POST | 查配置 |
| `/customer/query/config/save` | POST | 存配置（写）|

## 7. 公司信息与初始化（4，纳管口径；`companyInfo` 已移出分母）`[源码]`

| 路径 | 方法 | 作用 |
|---|---|---|
| `/baseProfitV2CompanyInfo/client/companyCode` | GET | 可见公司列表（**实测可用**，返回公司码数组）|
| `/baseProfitV2CompanyInfo/validWhitelistCompany` | GET | 是否白名单公司 |
| `/baseProfitV2CompanyInitStatus/client/queryNotInitCostCompanyCodes` | GET | 未完成成本初始化公司码 |
| `/baseProfitV2CompanyInitStatus/client/updateInitCostStatusByCompanyCodes` | POST | 标记成本初始化完成（写）|

> `baseProfitV2CompanyInfo/companyInfo`（源公司信息查询，GET 强制要 body、4 次 9999 `BaseProfitV2CompanyInfoVo` 解析失败）已于 v0.3.5 移出分母：**不纳管、不调、不报**。

「这个公司能不能用利润模块」看白名单与初始化状态——**不要用「查不到数据」推断「没开通」**，
数据为空可能是期间无交易，两者完全不同（见报表域 `pitfalls.md`）。

## 8. 口径冲突的排查顺序（数字对不上时）

1. 期间是否一致（含时区：接口按 `Asia/Shanghai`）
2. 币种是否一致（`ORIGINAL` vs 换算币种）
3. `chargeType` 是否一致（`ord` vs `settle`）
4. `costType` 是否一致（1/2/4/5）
5. 维度是否一致（店铺 vs SKU 汇总不是同一层）
6. 公式是否一致（默认 vs 自定义；自定义模板是否同一版）
7. 列配置是否不同（同名字段被配置隐藏/替换）
8. 是否关账期间（关账后是否重算未证实）

**按顺序排，每排掉一项就在结论里划掉一项**，不要跳步猜原因。


## 7. 实测记录（2026-12-15，本 token 公司 `ec2009226441`，2026-11 / `rmb` / `ord` / `costType=1`）

### 7.1 读端点实测

| 组 | 端点 | 结果 |
|---|---|---|
| 看板 | `top` / `adAnalysis` / `storageAnalysis` / `incomeStatistic` | **必须同时带 `inputOptionsConditionList: []` 与 `selectOptionsConditionList: []`**，缺 `inputOptionsConditionList` 直接 9999 `Cannot invoke "java.util.List.stream()" because "conditions" is null`（`DashboardDimensionEnum.getByInput/getDataSourceDimension`）。带全后 200：`top` 返回 `{dimension, dimensionLabel, profitView, rankings}`（`userAccount` 维度 17 行，首行 `hknovaflow_DE` grossProfit 1107.0 / offlineFeeTotal 1107.0 / 其余 0）；`adAnalysis` / `storageAnalysis` 返回 `{dimension, pieList(2), top50List(0)}`；`incomeStatistic` 返回 18 个字段（platformIncomeTotal 0.0 / costFeeTotal 1107.0 / grossProfitTotal 1107.0）。**生产旧 token 公司看板金额仅 1107/0（旧环境数据，不作口径基线；与报表默认公式对比不得互顶）**。**v0.3.2 补充**：同结构在 ratel-test（SSO token / 公司 `bth` / 2026-11）全部 200，`top` 27 行（sum grossProfit 1,567,409.81）、`incomeStatistic` grossProfit 1,567,409.74 / platformIncome 1,856,943.29 / platformExpend −289,533.55；这组数=报表 `profitFormulaType=1`，差异定因为看板固定用自定义公式（见 §1）。 |
| | `riskAlert` | `{}` → 200，返回风险项列表（样例 `GZ0002` 划款延迟风险，severity high，affectedCount 4，monitorObjectCode userAccount） |
| | `orderDashboard` | 200，5 个卡片（`shippedTotal` / `shippedUnsettled` / `shippedSettled` / `settledUntransferred` / `settledTransferred`），每卡 `{totalAmount, incomeAmount, refundAmount, expendAmount}` 均为字符串金额；`shippedTotal.totalAmount=19625201.61`；`currencySymbol` 为空串 |
| | `orderDashboardChart` | 200，`chart` 为 **438** 个日点列表（首 `2025-10-01`、末 `2026-12-12`），每天含同 5 卡片；**日粒度下不受请求期间限制**（传 2026-11 仍返 2025-10 起全量）。**v0.3.2**：传 `dashboardDateType=m` 时只返 1 个 `dateKey=2026-11` 月点——点数随粒度变 |
| | `comparison` | 200，`{currentRange, yoyRange, popRange, currencyCode, cards, chart}`；2026-11 请求对应 `currentRange=2026-11-01~11-30`、`yoyRange=2025-11-01~11-30`、`popRange=2026-10-02~10-31`；`cards` 含 `currencyRate`/`toRmb`（值为 "0"，与报表 `currencyRate` 恒 0 一致）及数量类，`chart` 30 点 |
| 公式 | `profit/formula/list` | 200，**113** 个字段项，分 4 组：platform_income / platform_spending / cost_fees / other_fees |
| | `profitFormulaTypes` | 200，2 项：1 自定义公式（selected=0）、2 系统默认公式（**selected=1**） |
| | `customSummaryCalFormula` | 200，`[]` |
| 关账 | `close-bill/list/2026` GET | 200，12 个月：**1~6 月已「结账」**（closeBillTime 各不相同），7~12 月「未结账」 |
| | `close-bill/log` POST | 200，**total=38**、8 字段/行（含 operationType/operationYearMonth/status/operator/system） |
| 勾选框 | `profit-check-box/listConfig` | 需 `pageKey`；缺 `pageKey` → 9999 `Cannot invoke "String.equals(Object)" because "getPageKey()" is null`。`{"pageKey":"sellerSkuSummary"}` → `checkBoxItems:[{checkBoxType:"showRatio", checkBoxName:"显示占比", checked:false}]` |
| 筛选方案 | `search-condition/get-view-plan-list` | `{}` / `{"pageKey":"sellerSkuSummary"}` → 200 `[]`（缺 `pageKey` 默认 `allPage`） |
| 列配置 | `page-columns/getConfig` | `{}` → 200，回 `customFeeColumns` 3 项（`ctmFee001..003`）；传 `pageKey:"sellerSkuSummary"` → 回 `pageValue` 为长 JSON 字符串（列定义） |
| 公司信息 | `baseProfitV2CompanyInfo/client/companyCode` | 200，**1,547** 个公司码（含当前 `ec2009226441`） |
| | `baseProfitV2CompanyInfo/companyInfo` | 已于 v0.3.5 **移出分母**（GET 却强制要 body，4 次 9999 `BaseProfitV2CompanyInfoVo` 解析失败，业务确认无用途）——不纳管、不调、不报 |
| | `baseProfitV2CompanyInfo/validWhitelistCompany` | 200，`data: true` |
| 初始化 | `baseProfitV2CompanyInitStatus/client/queryNotInitCostCompanyCodes` | 200，`[]` |
| 查询配置 | `customer/query/config/get` | 200，`data` 为 JSON **字符串**：`{"common":{"reportTime":"SITE","dateType":"dateTime","profitFormulaType":1,"costType":"2","chargeType":"ord"}}` |

### 7.2 写端点（2026-12-15 在 ratel-test 测试环境已真调并回读）

测试条件同上（新 token 账号 `28AM84W4~17554`、公司 `bth`、`ratel-test.eccang.com/ratel/api`）。**生产写仍需逐次授权。**

| 端点 | 实测结果 |
|---|---|
| `profit/formula/save` | 需带齐全部 `requiredFlag=1` 字段（本次 10 个）；少必备项报 `PARAM_ERROR【xx】为必选`；带齐 200 `data:true`，回读 `enabled` 从 94→10（按传入重置） |
| `profit/formula/updateProfitFormulaType` | 200 `data:true`，`profitFormulaTypes` 回读 `selected` 1/2 正确切换（测后切回 2）；**v0.3.2 复验**：SSO token 下 selected 2→1→2 回读正确，但同期 `sellerSku/queryTotal` 输出未变（报表认请求 `profitFormulaType`，不随之改变） |
| `profit/close-bill/status` | body `{"year":2026,"month":10,"status":1}` 结账 → 列表 `showStatus=1 结账`；`status=2` 反结账 → 回到 `0 未结账`；当月及未来月拒绝 |
| `profit-check-box/saveOrUpdateBatch` | 200 `data:true`，`listConfig` 回读 `checked` false→true（已恢复） |
| `search-condition/add-view-plan` | 200 `data:true`，`get-view-plan-list` 回读新方案 |
| `search-condition/update-view-plan` | body `{"data":[{…}]}`，200 `data:true`，回读名称与 `conditionValue` 已变更 |
| `search-condition/delete-view-plan` | 200 `data:true`，回读列表为空 |
| `baseProfitV2CompanyInitStatus/client/updateInitCostStatusByCompanyCodes` | body 为字符串数组 `["bth"]`，200 `code:200 data:null`；同域查询接口是 **GET**（POST 报 Request method not supported） |
| `customer/query/config/save` | body `{"queryConfig":"<JSON字符串>"}`，200 `data:true`，`get` 回读一致 |
| `page-columns/saveOrUpdateConfig` | 200 `data:true`，`getConfig` 回读 `pageValue` 一致（此前的误触问题已修复） |

### 7.3 本域新发现的坑

- 看板 4 个分析端点（`top`/`adAnalysis`/`storageAnalysis`/`incomeStatistic`）**`inputOptionsConditionList` 必传数组**，否则 9999 NPE；`comparison`/`orderDashboard` 不走该枚举所以不报。统一建议：body 同时带 `selectOptionsConditionList: []` 与 `inputOptionsConditionList: []`。
- **看板与报表对不上先查公式类型**：测试环境实测看板 = 报表 `profitFormulaType=1`（自定义公式）；看板固定按 1 出数，即使用户已选 2。不要用报表默认（2）去顶看板数，也不要用 `updateProfitFormulaType` 改选中项去期待报表数字变化（实测改选中后报表输出不变）。
- `orderDashboardChart` 的点数随 `dashboardDateType` 变：日粒度返回 438 个日点且不按请求期间裁剪；月粒度（`m`）只返 1 个 `dateKey=YYYY-MM` 月点。要局部图按粒度取值后再筛。
- `riskAlert` 空体可用（`{}` 即返回）。
- 勾选框 `listConfig` 的 `pageKey` 必填且必须命中外层枚举（如 `sellerSkuSummary`/`userAccountSummary`/`asinSummary`/`warehouseSkuSummary`/`sellerUserSummary` 等），否则 NPE。
- `customer/query/config/get` 返回的是 **JSON 字符串**（不是对象），要二次 `json.loads`；默认值 `costType="2"`、`chargeType="ord"`、`profitFormulaType=1`。
- 公司信息查询端点 `baseProfitV2CompanyInfo/companyInfo` 已于 v0.3.5 **移出分母、不纳管、不调、不报**（GET 强制要 body、4 次 9999 `BaseProfitV2CompanyInfoVo` 解析失败，业务确认无用途）；白名单/初始化状态用其余 4 个端点（`client/companyCode`、`validWhitelistCompany`、`queryNotInitCostCompanyCodes`、`updateInitCostStatusByCompanyCodes`）判断。
- 看板/同环比返回的 `currencyRate`、`toRmb` 恒 `"0"`，与报表域一致——不能用它们判断换算。
- `baseProfitV2CompanyInfo/client/companyCode` 返回**全量公司码列表（1,547）**，属敏感数据面，不要整表输出到交付物。
