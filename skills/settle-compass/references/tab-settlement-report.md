# D 结算利润 · 结算报告（第 6 个 tab） 运行时契约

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
| 所属 tab | **结算报告（第 6 个 tab）** |
| **归属键** | `/mpf/api/report/**` |
| 典型问法 / 关键词 | 平台结算单与 ERP 订单勾稽；按对账状态筛选；反对账 / 执行对账 / 删除 / 强制对账成功；按列表格式 / 按账单格式导出（ZIP）；按订单号、流水号查询；**导入账单 / 转成易仓账单 / 金额对不对 / 哪些费项没配置 / 导入结果 / 失败原因** |
| 易混淆点 | ★ **对账状态 0~5 ≠ 第 1 tab 店铺的结算状态 1/2/3**；两个导出都带 `suffix:"ZIP"`，枚举是 **`SETTLEMENT_REPORT` / `SETTLEMENT_REPORT_BILL`**（旧手册误写 `REPORT` / `REPORT_BILL` 并判「不可用」，已实测推翻）；✅ **「导入账单」已集成（§7）**，是 `/mpf/api/report-import/upload` multipart 写操作，与 C 域线下费用导入、第 8 tab 费项字典、下载中心 19 个导出都不同；多渠道配送、多种日期、店铺 / 币种 / 平台值域均为接口 |
| 与相邻 tab 边界 | vs 第 5 tab 订单汇总（订单号详情）；vs 第 8 tab 费用项目映射（费项字典）；vs C 域（无对账写操作） |

**承载代表**：`yecai-settle-representative`（陆清源）—— `settle` / `both_settle` 只派他，**不得派盈致明**。

**挂起项**：文中标注「待确认 / 挂起 / 未实测 / 未真实提交」的条目**不作运行时结论**，遇到时如实说明未验证，不替用户拍板、不改路由脚本。


## 1. 功能定位与归属键（意图识别卡）

| 项 | 值 |
|---|---|
| 所属业务域 | **D / 结算利润 settle（`settle-compass`）**，归属键 `/mpf/api/**` |
| 菜单 tab | 「结算报告」，结算利润七页签里的**第 6 个 tab**：店铺 / SellerSKU / 仓库SKU / 负责人 / 订单汇总 / **结算报告** / 费用项目映射 |
| **归属接口前缀（硬键）** | **`/mpf/api/report/**`（主查询）+ `/mpf/api/task/**`（对账任务/写操作）+ `/mpf/api/report-import/**`、`/mpf/api/upload-record/**`（导入）** |
| 页面前端 | `settlement-profit.eccang.com`（Vite 打包，独立前端；入口免登链接 `home.eccang.com/entry/<code>/ERP/settlement_profit#/settlement-profit/index`） |
| 数据域名 | **统一 `datacenter.eccang.com`**：`/mpf/api/**`（主查询 / 对账任务 / 导入账单 / 上传记录 / 平台·账单类型值域）+ `/hub/api/**`（公共下拉 / 列配置）。★ **导入账单两个值域接口已由 `/mfc/api/**` 迁入 `/mpf/api/**`**（用户 2026-12-10 确认迁移），本 tab 全链路单一生产域名、`--host datacenter` 全部直达，无独立 mfc 网关 |
| **典型问法/关键词** | 结算报告、结算账单、平台费项明细、对账、反对账、执行对账、强制对账成功、删除账单行、**导入账单 / 转成易仓账单 / 这是哪个平台的账单 / 金额对不对 / 哪些费项没配置 / 导入结果 / 失败原因 / 重导**、任务进度、对账状态、对账结果、多渠道配送、订单号、流水号、原币种、结算日期/更新日期/报告期间 |
| **易混淆点（★ 高优先）** | ① **≠ C「多平台利润」**：C 是 `/mpp/api`、`/scs/api`（预估毛利），本功能是 `/mpf/api`（实际结算账单流水），「毛利/利润」必须写明口径；② **≠ 本域第 8 tab「费用项目映射」**（`/mpf/api/fee-item/**`，管费项字典/配对，不产出金额），本 tab 产出**账单流水明细 + 对账动作**；③ **≠ C 线下费用导入**（`/mpp/api/custom-fee/**`），本 tab 的「导入账单」是 `/mpf/api/report-import/upload`（✅ 已集成，详见 §7）；④ 左侧「平台」大列表与查询区「店铺」是**两级联动**，别混；⑤ 「导入账单」是**写操作**，与下载中心 19 个导出（只读）不同，必须二次确认 |
| **与相邻 tab 边界** | 店铺/SellerSKU/仓库SKU/负责人/订单汇总 查的是「结算利润**汇总结果**」；本 tab 查的是「**平台结算账单原始流水 + 对账状态机**」，是上游数据；费用项目映射 tab 是「费项字典配置」。用户问「某订单/流水号的对账情况、账单明细、帮我执行/反对账」→ 本 tab |

---

## 2. 页面结构与平台选择区

- 顶部业务菜单：利润报表 / 市场归属设置 / 品类分析 / 线下费用导入 / **结算利润**。
- 左侧**平台大列表**（约 28 个：`aliexpress / aliexpresscn / amazon / amazonvc / ascp / b2c / coupang / ebay / gigacloud / homedepot / kogan / lowes / m2c / manomano / mercado / mercadocbt / ozon / semitemu / shein / shopify / shoplazza / shopline / temu / tiktok / walmart / wayfairnew / wildberries / woo / yandex`），带搜索框「请输入」+ 星标收藏。
  - 来源接口：`GET /hub/api/common/platform/list`（无 body，14 KB）。
  - 收藏平台配置：`POST /hub/api/page-columns/getConfig` body `{"pageKey":"settlement_report_starred_platforms"}`。
- **★ 平台是分页级全局条件**：切换平台会重新触发一整套联动（实测 6 个）：`getConfig`（列/视图）、`search-condition/get-view-plan-list`、`fee-item/init-fee-item`、**`report/page` + `report/queryTotal`（platform 换成新值、其余条件清空）**、**`hub/api/common/userAccount/list`（按新平台重取店铺）**。
  - 视图方案 `pageKey` 带平台后缀：`{"pageKey":"settlement_report_view_aliexpress"}`；列配置 `{"pageKey":"settlement_report_columns"}`。
  - 常量（源码）：`settlement_report_columns` / `settlement_report_view` / `settlement_report_starred_platforms`。

---

## 3. 查询条件（用户点名 6 类，全部实测）

查询区 form 的 7 个语义 class 子块：`userAccount / currencyCode / settlementStatus / multiChannelDelivery / dateType / orderIdSearch / 视图与按钮`。

| # | 条件 | 控件类型 | 值域（实测） | 请求体字段 / 编码 | 值域来源 |
|---|---|---|---|---|---|
| 1 | **店铺** | 自定义 `div.selectBox` **多选**（全选 / 仅选此项 / 按住 shift 多选 / 取消 / 搜索） | 按当前平台动态，如 aliexpress 下 `HT-01(HATITUO01)`、`aliexpress_test_01/02`、`eccang_01`、`xxxx_he`（响应含重复项） | `selectOptionsConditionList` 里 `{"selectType":"userAccount","selectValue":[...]}`（取 `optionValue`） | **★ 真实接口** `POST /hub/api/common/userAccount/list`，body `{"selectOptionsConditionList":[{"selectType":"platform","selectValue":["aliexpress"]}]}`，响应 `data:[{optionLabel,optionValue}]`。**切平台才重取；点开下拉不触发新接口** |
| 2 | **原币种** | 标准 antd 单选 | **原币种（默认）/ RMB / USD / EUR / GBP / JPY / AUD**（用户点名 6 种 + 「原币种」） | 顶层 `"currencyCode":"原币种"`（**值是中文，不是 code**） | **前端常量**（源码 `currencyCode:"原币种"` 默认；本 tab 未调 currency/status 独立接口）。`allowClear:false` |
| 3 | **对账状态** | 自定义 `div.selectBox` **多选**（全选 / 仅选此项 / shift 多选 / 取消 / 搜索） | **未对账 / 对账中 / 对账成功 / 对账失败 / 强制对账成功 / 重新对账**（6 项） | `{"selectType":"settlementStatus","selectValue":[...]}` | **本 tab 用前端常量** `xT={0:"未对账",1:"对账中",2:"对账成功",3:"对账失败",4:"强制对账成功",5:"重新对账"}`（`optionValue` 即 `"0".."5"`）。⚠️ 另有 `GET /mpf/api/common/settlement/status/list`（源码 `Ao()`）是**其它 tab** 用的状态值域接口，本 tab 初始化未调用，别误挂 |
| 4 | **多渠道配送** | 标准 antd 单选 | **是 / 否** | `{"selectType":"multiChannelDelivery","selectValue":[...]}` | 值域来自 `/hub/api/common/select/list`（见 §6），源码 `options:()=>f1e(vm)` |
| 5 | **结算日期（多日期条件）** | `CompactSelect`（类型下拉）+ **月区间选择器**（`2026-11 ~ 2026-11`）+ 日历图标 | 类型下拉 3 项：**结算日期 / 更新日期 / 报告期间** | `timeCondition":{"timeType":"settlementTime",startTime,endTime}` | 源码 `options:[{label:"结算日期",value:"settlementTime"},{label:"更新日期",value:"updateTime"},{label:"报告期间",value:"settlementRange"}]`；选「报告期间」会强制 `dateType="settlementRange"`，切回还原 `settlementTime`。⚠️ **其它 tab** 还有 `创建日期 createTime` / `发货日期 shippingTime`，本 tab 只有 3 项 |
| 6 | **订单号 / 流水号** | `CompactSelect`（类型下拉）+ 输入框「请输入」+ 搜索图标 | 类型下拉 2 项：**订单号 / 流水号** | `inputOptionsConditionList` 里 `{"inputType":"orderId","inputValue":["TESTORDER001"]}`；切「流水号」→ **`{"inputType":"serialNumber","inputValue":[]}`**（切换时清空输入） | **★ 实测**（填值+搜索、切类型+搜索各读一次 `report/page` 请求体）。源码常量：输入控件还有「费项别名 `feeNameAlias` / 费项报告名 `feeName`」「对账结果 `settlementResult`」两个高级输入（textarea 批量 limit 500） |

其它查询区控件：
- 「默认视图」（视图方案，来源 `POST /hub/api/search-condition/get-view-plan-list`）、**搜索**、**重置**。
- 「保存视图 / 删除视图」：`search-condition/delete-view-plan`（源码）。
- 表格底部「所有页总计」下拉、`20 条/页` 分页。
- **★ 联动规则（源码）**：当「店铺」不是单选且 `currencyCode==="原币种"` 时，前端**自动把币种切成 `RMB`**（`watch userAccount`）。
- **★ 默认筛选器（源码 `y1e()`）**：`{platform:[],userAccount:[],currencyCode:"原币种",status:[],dateType:"settlementTime",pickerType:"month",startDate:<上月>,endDate:<上月>}` → 默认「原币种 + 结算日期 + 按月 + 上一个月」。⚠️ 另一个 tab（`settlementUserAccountDetail`）默认 `currencyCode:"RMB"`，**不同 tab 默认币种不同**。

---

## 4. 主查询契约（完整请求体，生产实测）

`POST https://datacenter.eccang.com/mpf/api/report/page`（配套 `POST /mpf/api/report/queryTotal` 同体，返回合计）

```json
{
  "pageNo":1,"pageSize":20,
  "selectOptionsConditionList":[
    {"selectType":"platform","selectValue":["aliexpress"]},
    {"selectType":"userAccount","selectValue":[]},
    {"selectType":"multiChannelDelivery","selectValue":[]},
    {"selectType":"settlementType","selectValue":[]},
    {"selectType":"settlementStatus","selectValue":[]}
  ],
  "timeCondition":{
    "timeType":"settlementTime",
    "startTime":"2026-11-01 00:00:00",
    "endTime":"2026-11-30 23:59:59"
  },
  "inputOptionsConditionList":[
    {"inputType":"orderId","inputValue":[]},
    {"inputType":"feeNameAlias","inputValue":[]},
    {"inputType":"settlementResult","inputValue":[]}
  ],
  "currencyCode":"原币种",
  "sortField":"statementTime","sortOrder":"desc","pageTotalType":1
}
```

- 5 个 `selectType`：`platform / userAccount / multiChannelDelivery / settlementType / settlementStatus`（`settlementType` 对账方式 = `0 自动对账 / 1 手动对账`，界面**未显示下拉**、恒 `[]`，源码 `show:false`）。
- 3 个 `inputType`：`orderId`（或 `serialNumber`）/ `feeNameAlias`（费项别名，或 `feeName` 报告名）/ `settlementResult`（对账结果）。
- 时间：`timeType` 见 §3-5；`startTime/endTime` 由月区间选择器生成（`startOf("month")` `00:00:00` / `endOf("month")` `23:59:59`）。
- 排序默认 `sortField:"statementTime"`, `sortOrder:"desc"`；`pageTotalType:1`。
- 响应 `data:{records[],pageNo,pageSize,total}`；实测默认共 29 条 / 2 页。

### 结果表列（13 列，实测表头）
`订单号/流水号`、`结算日期`、`平台费项`（别名 + 报告名两行）、`币种`、`金额`、`店铺`（别名 + 英文名两行）、`多渠道配送`、`数据源`、`对账方式`、`对账状态`、`对账结果`、`备注`、`更新时间`、`操作人`，最右 **操作列 =「反对账」行级链接**。
- 列头带排序（对账状态 / 对账结果 / 更新时间 有升降序）、`操作人` 带 `question-circle` 提示。
- 「订单号/流水号」列头提示（源码）：**「订单号指平台单号，在【订单管理】和【订单统计】也叫参考号」**。
- 「对账结果」列实测值：`匹配到订单` / `新增费项请至【费用项目映射-平台费项】配对，否则不计入订单`。
- 「对账方式」列实测 `自动对账`；数据源常量 `axe={1:"结算报告",2:"多平台利润",3:"易仓账单导入",4:"原账单导入"}`。

---

## 5. 写操作（用户特别点名，★ 端点 + 提交体 + 校验，源码级确认）

按钮区（全部 enabled）：**导入账单 / 执行对账 / 反对账 / 强制对账成功 / 删除 / 任务进度**，另有搜索/重置。所有写操作 `baseURL=We("MPF")`=`datacenter.eccang.com/mpf`，除 `report-import/upload` 是 `postUpload`（multipart）外都是 `postRequest`（JSON）。

| 按钮 | 端点 | 提交体（源码） | 弹窗/确认框文案 | 前置校验与状态码门槛 |
|---|---|---|---|---|
| **执行对账** | `POST /mpf/api/task/add` | ① 按条件弹窗：`{startTime,endTime,platformSet,userAccountSet}`（日期 day 起止）；② 勾选行/行级：`{orderPkIdList:[...]}` | 「创建对账任务」：*对未对账、重新对账及对账失败账单，执行对账并返回匹配结果*；字段 **结算日期 / 平台 / 店铺**；按钮 取消 / 执行对账 | 只取状态 `P_=[0,3,5]`（未对账/对账失败/重新对账）；否则提示「选中数据对账中或成功，无需重复对账」。成功提示「后台自动排队执行，通常 20 分钟内完成」/「成功创建任务，去【任务列表】查看」 |
| **反对账** | `POST /mpf/api/task/reverse` | `{orderPkIdList:[...]}` | `fa.confirm`「确认反对账？」*反对账后，所选数据将更新为未对账*；按钮 取消 / 反对账 | 只取状态 `sxe=[2,3,4]`（对账成功/对账失败/强制对账成功）；否则「没有已对账的数据，无需反对账」 |
| **强制对账成功** | `POST /mpf/api/task/success` | `{...payload, settlementRemark:<备注原因>}` | 「强制对账成功」：*当账单对账失败时，手动操作让它显示对账成功*；字段 **备注原因**；按钮 取消 / 强制对账成功 | 仅状态 `AE=[3]`（对账失败） |
| **删除** | `POST /mpf/api/task/delete` | `{orderPkIdList:[...]}` | `fa.confirm`「确认删除行数据？」*删除后需手动刷新页面，再进行其他操作（避免重复提交删除）？*；按钮 取消 / 删除（danger） | 排除状态 `uxe=[2,4]`（对账成功/强制对账成功）；即删除「对账成功、对账中的数据」以外的行 |
| **任务进度** | `POST /mpf/api/task/page` | `{pageNo,pageSize,selectOptionsConditionList:[platform,userAccount,taskStatus],inputOptionsConditionList:[{inputType:"taskNo",inputValue:[]}],sortField:"",sortOrder:"desc"}` | 任务列表（任务编码 / 平台 / 店铺 / 对账方式 / 任务状态 / 执行时间…） | 任务编码输入下拉 `taskNo/orderId/serialNumber`；任务状态 `1 执行中/2 执行成功/3 执行失败` |
| **任务详情** | `POST /mpf/api/task/detail` | `{inputOptionsConditionList:[{inputType:"taskId",inputValue:[taskId]},{inputType:orderType,inputValue:[...]}],pageNo,pageSize:50}` | 抽屉「任务详情」 | — |
| **导入账单**（✅ **已集成，详见 §7**） | `POST /mpf/api/report-import/upload`（multipart） | FormData：`importSource=template` / `importType` 0 或 1 / `platform` / `channel=ai` / `file`（源码 `postUpload` + `ReportImportDto`） | 弹窗「批量导入」见 §7.1 | **导入前二次确认（§7.10）**；金额三层守恒不闭合不得导入；一次只导一份文件 |

`task/page` 响应首条记录字段全集（实测 5 条）：
`id, orderPkIdList, taskNo(ST000000022), companyCode, startTime, endTime, platform, platformCount, userAccount, userAccountAlias, userAccountCount, orderId, serialNumber, feeName, continentArea, site, businessModel, settlementType, taskStatus, doType, doStartTime, doEndTime, operators`。

**状态码字典（源码，权威）**：
- 对账状态 `xT`：`0 未对账 / 1 对账中 / 2 对账成功 / 3 对账失败 / 4 强制对账成功 / 5 重新对账`
- 对账方式 `f4`：`0 自动对账 / 1 手动对账`
- 数据源 `axe`：`1 结算报告 / 2 多平台利润 / 3 易仓账单导入 / 4 原账单导入`
- 导入状态 `ixe`：`0 待执行 / 1 导入中 / 2 导入完成 / 3 导入异常`
- 任务状态 `d4`：`1 执行中 / 2 执行成功 / 3 执行失败`
- 导入类型常量：`settlementReport` / `originSettlementReport` / `SETTLEMENT_REPORT_IMPORT_TEMPLATE` / `SETTLEMENT_REPORT_BILL`

**★ 三道闸（沿用总团写操作红线）**：写操作须先取值域 → 命中 `optionValue`/状态门槛 → 提交前二次确认（`fa.confirm` 文案见上）→ 提交后 `triggerSearch()` 刷新并清空勾选 `m.value=[]`。本批**未真实提交任何写操作**（只点开确认框/弹窗观察），避免污染生产数据。

---

## 6. 公共值域与配置接口（`/hub/api/**`）

| 端点 | body | 用途 |
|---|---|---|
| `POST /hub/api/common/select/list` | `{"pageType":"settlementReport"}` | **一次性返回全部下拉值域**（253 KB，被 debug body_limit 截断未留全文）。前端按 `optionType` 映射：`s1e={1:platform,4:currency,5:operationManager,7:categoryLevel1,8:categoryLevel3,12:orderType,16:isMerge,multiChannelDelivery:multiChannelDelivery}`，每组 `{optionType,selectVoList:[{optionLabel,optionValue}]}`。是**跨页面共用字典**（含本页不用的类目/运营负责人等），`pageType` 过滤 |
| `GET /hub/api/common/platform/list` | 无 | 平台大列表（14 KB） |
| `POST /hub/api/common/userAccount/list` | `{"selectOptionsConditionList":[{"selectType":"platform","selectValue":["aliexpress"]}]}` | 店铺下拉（按平台） |
| `POST /hub/api/page-columns/getConfig` | `{"pageKey":"settlement_report_columns"}` / `{"pageKey":"settlement_report_starred_platforms"}` | 列配置 / 收藏平台 |
| `POST /hub/api/search-condition/get-view-plan-list` | `{"pageKey":"settlement_report_view_aliexpress"}` | 视图方案（pageKey 带平台后缀） |
| `POST /hub/api/data-task/get-task-max-update-time` | — | 数据更新时间（源码存在） |

**★ 值域渲染模式（与第 41 批费用项映射一致）**：初始化一次性拉全量值域，**点开任何下拉都不触发新接口**（实测 `--since` 无新增请求），下拉是纯前端渲染；portal 浮层挂到 body，VOM 抓不到，用 `read`/截图/`evaluate` 只读 DOM 提取。

---

## 7. 导入账单（✅ 已集成 · 第 6 tab 的写操作）

> **落点声明（红线）**：本章是「结算报告 · 导入账单」的**唯一运行时契约**，归属仍是 **D / 结算利润 `settle-compass` 第 6 tab**，由 `yecai-settle-representative`（陆清源）承接。业务逻辑吸收自另一份「平台账单识别 → 转换 → 导入」资料，但**没有新增 Agent / Skill / 代表 / 专家包**——相同业务不建第二个专家。HTTP 一律走总团统一 `yecai_secure_call.py`，**不引入第二套调用脚本、第二套 token 文件、第二套环境基址**。
>
> **支撑契约**：`references/bill-import-platform-headers.md` —— 各平台原始账单真实表头、识别口径、列认定规则、三层守恒算法。§7.4~§7.6 的判定依据在那里展开。
>
> **能力边界（如实说明，不伪造）**：本专家携带的是**导入账单的业务契约与判定规则**，**不随包分发账单转换 / 探查脚本**。识别与转换按本文规则由运行时（大模型对用户提供的表格内容做判断，或用户本地按规则产出成品）完成；真要解析 xlsx 并做三层守恒，须由用户按 `bill-import-platform-headers.md` 的公式自检产出成品文件，专家再走 §7.2 的统一 `upload` 通道提交。**不得声称已运行转换脚本、不得伪造脚本路径**。

### 7.0 导入账单专属意图识别（路由层先读这里）

| 用户问法 | 判定 | 是否写操作 |
|---|---|---|
| 「这是哪个平台的账单」「属于哪个店铺」「这份账单怎么读」 | 第 6 tab · **识账**（平台 / 店铺 / 形态 / 表头，只读） | 否 |
| 「转成易仓账单」「金额对不对」「为什么差了几分钱」「先别导，帮我看看能不能导」 | 第 6 tab · **转账**（转换规则 + 三层守恒预检），**不导入** | 否 |
| 「哪些费项没配置」「会不会挡住导入」「要剔几行零金额」 | 第 6 tab · 未配置费项差集 + 剔除行口径 | 否 |
| 「导入 / 导进去 / 帮我录到结算报告」 | 第 6 tab · **全链路**（识账 → 转账 → 入账） | **是，必须 §7.10 二次确认后执行** |
| 「导入结果怎么样」「失败多少行」「失败原因」「重导」 | 第 6 tab · 按文件名查上传记录 | 否（重导除外） |

**边界**：① 与 **C 域「多平台利润-线下费用」批量导入**（`/mpp/api/custom-fee/**`，店铺/仓库SKU 模板）**完全不同**，那是预估口径，本 tab 是 `/mpf/api/**` 实际结算口径；② 与「费用项目映射」tab（`/mpf/api/fee-item/**`，费项字典配对）不同，导入账单**不建档**；③ 与下载中心 19 个导出按钮不同，导入账单是**写操作**、走 multipart 上传，不走 `executeExport`。

### 7.1 页面弹窗（生产页面实测，第42批）

弹窗「批量导入」（`.batch-import-modal`）字段：
- **账单类型**：`易仓账单` / `原账单`（源码 `ecBill` / `original`）；对应 `pageType` = `settlementReportTemplateImport` / `settlementReportOriginImport`。
- **处理方式**：`全量覆盖` / `增量追加`（见 §7.7）。
- **平台**：跟随左侧选中平台，带「无法选择平台？」提示；**平台 code 必须与客户系统逐字符一致**（见 §7.4）。
- **上传文件**：仅 xls/xlsx、单文件 ≤20MB、按住 Ctrl/Shift 多选、**单次最多 9 个**；有「下载模板」（模板下载端点仍属挂起，见 §7.11）。
- **内容规范**：数据行连续不可有空行；黄底及带 `*` 必填；`结算日期` 必须 `yyyy-MM-dd`。
- **导入结果列表**：序号 / 导入文件 / 导入状态 / 导入结果 / 导入异常 / 导入人员 / 导入时间；**仅保留近 30 天**；导入成功数据需约 **30 分钟**才在结算报告列表显示，勿重复导入。

值域 / 结果接口（**全部 `datacenter.eccang.com` + `/mpf/api/**`**，`--host datacenter` 直达）：

| 端点 | body | 响应 / 说明 |
|---|---|---|
| `POST /mpf/api/common/settlement-task/platform` | `{"pageType":"settlementReportTemplateImport"}`（易仓账单）/ `{"pageType":"settlementReportOriginImport"}`（原账单） | 易仓账单 **13 平台**（aliexpress/ascp/ebay/lazada/mercado/mercadocbt/ozon/semitemu/shopee/tiktok/walmart/wayfairnew/wildberries）；**原账单仅 5 平台**（semitemu/mercado/wayfairnew/wildberries/mercadocbt） |
| `POST /mpf/api/upload-record/upload-record` | `{"uploadType":"settlementReport","pageNo":1,"pageSize":20}` | 生产实测 `data:{records:[],pageNo,pageSize,total:0}`；**按 `uploadFileName` 匹配本次导入**（见 §7.8） |
| `POST /mpf/api/common/settlement-import/report-type`（源码，未实测触发） | `{"selectOptionsConditionList":[{"selectType":"platform","selectValue":[...]}]}` | 账单类型值域 |

另有 `POST /mpf/api/common/settlement-task/platform` body `{}`（执行对账弹窗的平台值域，13 平台）。

> **★ 网关迁移（用户 2026-12-10 确认）**：`common/settlement-task/platform` 与 `common/settlement-import/report-type` 两个值域接口**已由 `/mfc/api/**`（`mfc.eccang.com`）迁入 `/mpf/api/**`（`datacenter.eccang.com`）**。本 tab 从此**全链路单一生产域名**：`/mpf/api/**` + `/hub/api/**` 都在 `datacenter.eccang.com`，统一走 `yecai_secure_call.py api --host datacenter`，**无需第二套 host / 凭据 / 环境基址**；原先「脚本无 mfc host 别名」的缺口随之消失。与 §8 端点总表一致。

### 7.2 导入请求（multipart · 唯一入口）

`POST /mpf/api/report-import/upload`，`Content-Type: multipart/form-data`。网关 `/mpf/api/**` → `lb://mpf-api`，**StripPrefix=2**（网关去掉 `/mpf/api` 两段，服务端看到 `/report-import/upload`）。multipart 可直过网关，无需 OSS 中转。

| 表单字段 | 必填 | 说明 |
|---|---|---|
| `file` | ✅ | 成品账单 xlsx。**一次只传一份**，便于失败定位 |
| `importSource` | ✅ | 固定 `template`；不传或传错会走 `OriginImportStrategy` 或直接拒绝，与账单格式无关 |
| `importType` | ✅ | `0` 全量覆盖（**默认**）/ `1` 增量追加；见 §7.7 |
| `platform` | ✅ | 平台 code，如 `semitemu`；`importType` × `platform` 决定参与匹配的费项集合 |
| `channel` | ⭕ | `ai` = **自动导入通道**（§7.3）；缺省 / 空 = 人工导入 |
| `userAccount` | ⭕ | 店铺别名，不传则由文件列决定 |
| `reportType` | ⭕ | 报告类型 |

**源码级确认（第39批 `ReportImportDto`）**：`@ModelAttribute ReportImportDto`，必填 `importSource` + `importType` + `platform`；`ORIGIN` 来源时 `userAccount` 与 `reportType` 至少一个、文件数 ≤ 9（`MAX_FILE_COUNT=9`）、**强制 `importType=ALL`（全量覆盖）**；返回 `ImportUploadResultDto`（含 `taskCodes` / `uploadIds` / `chineseHeaderConverted`）。`companyCode` **不用传**，导入端 `@UserAccountPermit` 从登录用户注入。

**统一脚本调用（凭据进程内注入，命令行 / stdout 零明文）**：

```bash
MSYS_NO_PATHCONV=1 python skills/yecai-routing/scripts/yecai_secure_call.py upload \
  --host datacenter \
  --path /mpf/api/report-import/upload \
  --fields '{"importSource":"template","importType":"0","platform":"<platform>","channel":"ai"}' \
  --file <成品.xlsx> --filefield file
```

> `upload` 命令的实现是**通用 multipart**（`--fields` 可传任意文本 form field、`--file` 传二进制、`--filefield` 默认 `file`），故同样适用于结算报告导入账单；其 docstring 沿用「线下费用批量导入」的历史命名，**本次未改脚本**。JSON 类端点仍走 `api --host datacenter --path /mpf/api/...`。⛔ **禁止自行 curl、禁止把 token 拼进命令行**。

### 7.3 自动导入通道 `channel=ai`（语义必须记牢）

| 维度 | 人工导入（`channel` 缺省） | 自动导入通道（`channel=ai`） |
|---|---|---|
| 表头校验 | **必须**与下载模板表头完全相等（多一列少一列整单失败） | **跳过** |
| 未配置费项列 | 报 `SETTLEMENT_IMPORT_TITLE_NOT_EXIST`，钱无处安放 | **照单接收**，按列名原样落 `fee_name` / `fee_name_alias` |
| 已配置费项 | 按 alias 命中，`fee_name=report_name` | **完全同人工**（原逻辑不动） |
| 明细来源 | `import_source=template` | `import_source=ai` |
| 上传记录 | `import_channel` 为 NULL（视同 template） | `import_channel=ai` |
| 费项建档 | 需先在费项列表建好 | **不建档**，费用项列表查不到属预期 |

> **不是「更宽松的模板导入」**：落库口径与人工导入完全并行（已配置的照旧按 alias 映射，未配置的按列名原样落），两者不会互相污染。⛔ 不要建议「先建费项再导」——会改变落库口径。

### 7.4 平台 / 店铺 / 费项识别口径

**平台费项三字段语义固定，不可混用**（`POST /mpf/api/fee-item/query-platform-fee-item`，`selectOptionsConditionList=[{selectType:"platform",selectValue:[...]}]`，`selectType` 必须用枚举值 `platform`）：

| 字段 | 含义 | 用途 |
|---|---|---|
| `platformFeeItemReportName` | **平台账单 / 报表口径**（宽表里就是列名，带交易类型时为 `retail price（Refund）`） | **判平台与列匹配的唯一依据** |
| `platformFeeItemAlias` | 系统内中文业务名 | 展示、回填易仓账单费项名 |
| `platformFeeItemCode` | 系统内部编码 | 仅记录，不参与匹配 |

- **平台清单不写死**：拉客户已配置的全部平台费项 → 按 `platformCode` 分组 → 用 `reportName` 与账单表头比对，命中最高的平台即结果；候选全集就是接口返回值，产品新增平台无需改包。
- 命中分 `high`（主分 ≥3 且领先第二名）可采用；`low` 或并列 → **列候选让用户选，不猜**；`UNKNOWN` 只有两种原因：客户没配该平台费项，或**账单是长表**（表头是 `账务时间`/`账务类型`/`收支金额` 这类维度列，列名本来就不是费项，改取某列取值再比），仍定不了由用户给 code。
- ⛔ **不许自造简写**：半托管 TEMU 是 `semitemu`，不是 `temu`；写错会取不到费项与店铺映射，整单逐行「店铺不存在」。文件名 / sheet 名 / 特征词只作佐证，**不得覆盖计分结果**。
- **店铺别名有权威端点**：`POST /hub/api/common/userAccount/list`（按平台过滤），返回 `optionLabel`（**账单「店铺别名」列要填的值**）/ `optionValue`（系统内部编码，**不要填进账单**）。别名错一个字符 = 该行「店铺不存在」，是**逐行第一道校验**（先于日期 / 币种），别名全错会 `successAmount=0`。账单自带店铺列且值不在 `optionLabel` 集合 → **先停下来让用户选，不要自己猜**；返回 0 条 → 回头核平台 code。
- 账单费项与任何平台配置都命中不上 → 归**未知费项**：照常导入，按列名原样落库、**不建档**。

### 7.5 账单形态与转换产物（5 固定列）

**形态只用中文对外说**：「宽表（一列一个费项）」= 一行一个订单 / 一条结算记录、每列一个费项；「长表（一行一条，费项取自某列）」= 一行一条费项记录，费项名在「类型 / 备注 / 交易类型」列的取值里。判错的后果：宽表当长表会丢列名，长表当宽表会把备注当费项、金额对不上；**拿不准就问用户**。内部参数 `wide` / `long` 不进客户报告。

**成品表头固定 5 列 + 费项列**（导入端按**表头名**取值，与列顺序无关）：

| 列 | 必填 | 规格 |
|---|---|---|
| `流水号` | 是 | 空则该行判「未录入必填项」 |
| `结算日期` | 是 | **必须 `yyyy-MM-dd`**（带时分秒会被截掉）；转换器统一输出 10 位 |
| `店铺别名` | 是 | 必须在店铺别名映射里，否则「店铺不存在」 |
| `订单号` | 否 | 可为空 |
| `币种` | 是 | 标准币种编码（`USD`/`CNY`…），否则「币种不存在」 |

费项列名 = 客户已配置费项的 **alias**；账单新增、客户没配的费项按**列名原样**作为费项名与别名。

**费项列的四种形态**（详见支撑手册）：列即费项（宽表）/ 取值即费项（长表）/ sheet 即费项（SemiTemu 除 `结算` 外的 sheet）/ 列名即费项（单金额列）。Wayfair AP 由 `Charge Description` 映射 5 个业务费项、Wildberries 是俄文 16 费项列 + 1 净额列，均为配置驱动特例。

**自动剔除的脏数据**：末行合计行 / 小计行、`0` 值单元格、整列为 0 的列、逐行相同的重复列、等于若干同词列之和的派生列、`Quantity`/件数/重量等计量列、列名含 `total`/`subtotal`/`合计` 的汇总列。金额**一律照抄平台原值**，不改正负号。折扣 / 申报价拆分列只在同 sheet 存在「实收 / 结算金额」列时才剔除。混币账单**不得合并导入**，按币种拆单或退回确认。

**行数口径（必须对得上）**：`成品记录数 = 原账单数据行 − 剔除行`。零金额行必须带 **Excel 原始行号 + 订单号**点名，不能只报一个数字；对客户话术：「您文件 N 行，其中 E 行金额为 0.00（第 x、y 行，PO-…），0 元行不落库，所以成品 M 条」。

### 7.6 三层金额守恒（任一层不闭合 → 拒绝导入）

| 层 | 对比 | 通过标准 |
|---|---|---|
| **L1 账单内部** | 账单自带合计 vs 明细求和 | 差额 = 0，或差额能被具体列**唯一解释**并修正 |
| **L2 记录级** | `records.csv` 求和 vs 宽表逐格求和 | 差额 = 0 |
| **L3 行级** | 同一 `流水号+店铺别名+订单号` 的记录和 vs 宽表该行 | 不闭合行 = 0（最危险，肉眼看不出来） |

- 精度用 `Decimal`，比较到 **2 位小数**，差额阈值 `0.005`；空单元格不计入，`0` 计入 0。
- 找不到合计列的账单：**L1 不可用**，必须显式写「L1 无外部基准，仅靠 L2/L3 自校」，**不得写成「通过」**。
- 允许的差额来源只有四种：末行合计行未剔除、派生合计列被当费项、同名重复列、收入 / 折扣拆分列被当费项（都须归因到具体列并 `--exclude` 重跑）；**除此之外任何差额都视为转换缺陷，不得用「四舍五入」解释**。
- 判定矩阵：L1✔L2✔L3✔ → 可导入；L1 无基准 + L2/L3✔ → 可导入但须注明；任一 ✘ → **不可导入**，只给差额定位。⛔ **金额不守恒绝不导入**，不为守恒硬凑数、不手工编辑成品 xlsx（破坏可复核性）。

### 7.7 导入方式与判重口径

| | 全量覆盖（`importType=0`，**默认**） | 增量追加（`importType=1`） |
|---|---|---|
| 同批次内判重 | 按 `流水号+店铺别名+订单号+费项`，重复时**只留最后一条**，先前那条判「…重复了」并计入失败 | 不判重，有几条落几条 |
| 跨批次 | **仍是纯新增**（后端 `saveBatch` 不做 upsert），不会删除历史数据 | 同键再导会多出一批行，**金额翻倍** |
| 已对账数据 | 导入前按 流水号+订单号+费项 回查结算明细，状态处于已对账 / 对账中 / 对账失败 / 强制成功时判「该数据非未对账,非重新对账,无法覆盖更新」 | 同左 |

- 跨批次去重 / 覆盖由**大数据侧**处理；`coverAmount` 可观察被覆盖行数。
- 客户要求增量前**必须告知「同一份文件重导会翻倍」**；重复导入前先用 §7.8 看上一批成败行数。
- 一行所有费项金额都为空 → 整行判「没有平台费项」；空单元格 = 该费项无金额不产生记录，`0` = 真实零值、**产生记录**。

### 7.8 导入结果与两个下载链接

**导入响应只是「受理回执」**：`{"code":"200","data":{"taskCodes":"…","uploadIds":"…","chineseHeaderConverted":false}}`。⚠️ `code=200` **不代表落库成功**，逐行成败必须查上传记录。

**上传记录端点（单一生产口径）**：

| 端点 | 说明 |
|---|---|
| `POST /mpf/api/upload-record/upload-record`（`datacenter.eccang.com`） | body `{"uploadType":"settlementReport","pageNo":1,"pageSize":20}`；按 `uploadFileName` 逐字符匹配本次导入；返回 `records[]` 按 `ecCreateTime` 倒序，最新在最前；**不需要 `uploadId`** |

关键返回字段：

| 字段 | 含义 |
|---|---|
| `uploadFileName` | 上传时文件名，逐字符匹配定位本次导入（内部用，不对外展示） |
| `uploadStatus` | `2` = **导入完成**（对外写中文「导入完成」）；其它值照原样回报「未登记状态（原始值 x）」，**不自行翻译成成功/失败** |
| `totalAmount` / `successAmount` / `failAmount` / `coverAmount` | 总行数 / 成功 / 失败 / 覆盖（增量时为 null） |
| `uploadFileUrl` | **上传文件**签名直链（会过期）→ 客户报告给这个 |
| `mistakeReportFileUrl` | **异常文件**（失败明细）签名直链（会过期）；无失败为 null |
| `operationUserName` / `ecCreateTime` | 操作人 / 导入时间 |

- **异步写入**：刚拿到回执时可能查不到（`MATCH=NOT_FOUND`），间隔 **10 秒重查，最多 2 次**；`uploadStatus` 不是「导入完成」时不要下结论。
- **成不成只看 `failAmount`**：`failAmount=0` 才算全部成功；`code=200` 但 `successAmount < totalAmount` = 受理成功、逐行部分失败，取异常文件逐行归因。
- **失败明细**（`failAmount>0`）：文件名固定「异常校验结果.xls」（内容常为 xlsx 容器），表头在前 10 行内找「失败原因」定位；列含 `导入结果` / `失败原因`（聚合键，如「店铺不存在」「已对账成功」「该数据非未对账,非重新对账,无法覆盖更新」）/ `平台` / `店铺别名` / `订单号` / `结算日期` / `平台费项`。一个数据行多个费项失败 → 明细多行，故**明细行数通常 ≥ failAmount**（failAmount 按数据行计），不是数据错乱。失败原因文案**原样转述，不翻译、不归类、不合并同义原因**。
- **降级不中断**：链接过期 / 无权限 / 返回非表格 / 找不到「失败原因」列 → 给出 `mistakeReportFileUrl` 并提示从页面「导入异常」列人工下载，**不要当成导入失败、不要重试下载**。
- 历史上传记录 `import_channel` 为 NULL → 按 template 解释，**不要当成「未知通道」**。

### 7.9 错误码归因与排障顺序（照此顺序，不要跳）

| 现象 | 归因 | 动作 |
|---|---|---|
| HTTP 200 + `code=eccang.api.error.code.9999` + `token过期` / `登录失效` | 鉴权失效（**不是 401**） | 停，退回 Phase 0 门禁提示用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure），**禁止静默重试** |
| message 含 `Load balancer does not contain an instance for the service ...` | 目标服务无实例 / 环境未就绪 | 停，报环境问题，**不是账单问题**，不要反复重导 |
| `IMPORT_TITLE_NOT_EXIST` / 表头相关 | 走了人工导入（`channel` 没带上） | 核对 `--fields` 里 `channel=ai` 是否真的传了 |
| `No static resource ...` | 走错网关 / 部署版本过旧 | 本 tab 端点一律 `datacenter.eccang.com` + `/mpf/api/**`（或 `/hub/api/**`）；核对 `--path` 前缀与 `--host datacenter`，确认两个值域接口迁移已生效 |
| `code=200` 但 `successAmount < totalAmount` | 受理成功、逐行部分失败 | 取 `mistakeReportFileUrl` 逐行归因 |
| 全部行「店铺不存在」 | 店铺别名与结算利润店铺配置不一致（第一道校验） | 请用户确认别名，**不要删行 / 改店铺名硬导** |
| 币种 / 日期相关逐行失败 | 数据问题 | 回 §7.5 核对，不改账单硬导 |

排障顺序：① token → ② 服务实例 → ③ 网关 / 版本 → ④ 还没写进库（异步重查）→ ⑤ 通道（`channel` 是否带上）→ ⑥ 数据问题（逐行明细）。

### 7.10 导入前二次确认、对外回执与红线

**★ 导入是生产写操作，必须停下来确认一次（不可跳过）**。确认卡须写清：平台 / 店铺别名 / 期间（结算日期区间）/ 原账单 N 行 → 剔除 E 行（零金额行点名 Excel 行号 + 订单号、合计行）/ 成品 M 条 / 金额合计（守恒 ✔）/ **K 个费项列客户端未配置**（将按列名原样落库、不建档）/ **导入方式（默认全量覆盖）**，并问「是否现在导入？」。用户未明确回复「导入」前**不得执行**；回复「导入，增量」才走 `importType=1`。

**对外口径（客户只看这几项，不多不少）**：

| 可对外 | 不对外 |
|---|---|
| `taskCode`（只一个）、中文上传状态、中文导入方式（自动导入通道 / 全量覆盖 / 增量追加）、行数（总 / 成功 / 失败）、导入时间、失败原因、**上传文件 URL**、**异常文件 URL**、未配置费项清单 | `code=200`、`uploadIds` / `uploadId`、`taskCodes` 全量、落库文件名、本地 output 路径、耗时、`channel` / `importType` 原值、`CONFIDENCE` / `reportName` / `wide` / `long` |

- 文件只给**上传文件**与**异常文件**两个完整可点击链接，并提示「签名链接会过期，失效可从页面『导入异常』重新下载」；失败时不要只写「导入失败」。
- 行数说明必须让客户一眼能对：页面「共导入 M 条」= 成品行数，不是原账单行数；不等时写清「原账单 N 行 − 剔除 E 行 = M 条」并点名剔掉的行。
- 平台行写「平台中文名（code）+ 一句话依据」，账期只报结算日期区间，不写溯源括注、不出现 `wide` / `long` / `model` / `importType` 等内部词。

**红线（任何情况不得破）**：
1. ⛔ **金额不守恒不导入**：差额必须唯一解释，否则停下。
2. ⛔ **不建费项、不碰 SQL**：未配置费项按列名原样落库；不调保存 / 初始化费项端点、不连库、不跑 DDL/DML。
3. ⛔ **不改表头迁就导入**：删列等于丢钱，失败就报失败；自动导入通道的意义就是不改账单结构。
4. ⛔ **不把 token 写进命令、消息、日志或交付物**。
5. ⛔ **一次只导一份文件**：多份无法定位失败。
6. ⛔ **只走一个导入服务** `/mpf/api/**`，不试其它数据源、不页面模拟、不直连服务；`/mpf/api/**` 取不到 → 如实回报「取数未完成」，不得换源兜底。

### 7.11 剩余挂起（不擅自拍板）

> **口径已收敛（用户 2026-12-10 确认）**：导入账单全链路统一 `datacenter.eccang.com` + `/mpf/api/**`；两个值域接口由 `/mfc/api/**` 迁入 `/mpf/api/**`；上传记录以单一生产端点 `/mpf/api/upload-record/upload-record` 为准。**旧的并列候选与环境差异留档已清除**，不再作为运行时结论。

| # | 事项 | 状态 |
|---|---|---|
| 1 | `channel=ai` 自动导入通道 | 语义见 §7.3；运行时**以生产实际响应为准**，遇 `IMPORT_TITLE_NOT_EXIST` 按 §7.9 归因（先确认 `channel=ai` 是否真的传了），不反复换枚举试 |
| 2 | 平台清单两处口径（业务语义，非环境差异） | 值域端点 `/mpf/api/common/settlement-task/platform`（易仓账单 13 / 原账单 5 平台）；识别口径用 `fee-item/query-platform-fee-item` 的 `platformFeeItemReportName` 与账单表头比对。**两者语义不同**（前者是「可导入平台」、后者是「已配费项平台」），各用各的、不合并 |
| 3 | 模板下载端点 | `SETTLEMENT_REPORT_IMPORT_TEMPLATE` 走 MFC `q3` 通道同步直出，**端点未实测触发**，仍属挂起；导入账单逻辑本身已集成，不因模板端点缺口径而阻塞 |
| 4 | 转换 / 守恒脚本 | **不随包分发**（见本章能力边界）；三层守恒按 §7.6 公式由运行时核算或用户本地自检，不声称已运行脚本 |
| 5 | 其余挂起 | 见 §9；挂起项**不作运行时结论**，如实说明未验证，不替用户拍板、不改路由脚本 |

---

## 8. 端点总表（源码 + 抓包双证）

`/mpf/api/`（baseURL `datacenter.eccang.com`）：
`report/page`、`report/queryTotal`、`task/add`、`task/reverse`、`task/success`、`task/delete`、`task/page`、`task/detail`、*（源码）`task/*`*、`report-import/upload`(multipart)、`upload-record/upload-record`、**`common/settlement-task/platform`**、**`common/settlement-import/report-type`**、`fee-item/init-fee-item`、`fee-item/query-select-list` 等第 8 tab 系列、`common/settlement/status/list`(其它 tab)。

**导入账单专属**（✅ 已集成，§7）：`report-import/upload`（multipart，走 `yecai_secure_call.py upload --fields`）、`upload-record/upload-record`（按 `uploadFileName` 查逐行成败）、`fee-item/query-platform-fee-item`（判平台 / 费项差集）、`/hub/api/common/userAccount/list`（店铺别名取 `optionLabel`）；平台 / 账单类型值域走 **`/mpf/api/common/settlement-task/platform`** 与 **`/mpf/api/common/settlement-import/report-type`**（用户确认由 `/mfc/api/**` 迁入）。⛔ **不引入第二套调用脚本 / token 文件 / 环境基址**，一律 `datacenter.eccang.com` + 统一凭据 + `--host datacenter`。

`/hub/api/`（baseURL `datacenter.eccang.com`）：
`common/platform/list`、`common/userAccount/list`、`common/select/list`、`page-columns/getConfig`、`search-condition/get-view-plan-list`、`search-condition/delete-view-plan`、`data-task/get-task-max-update-time`。

---

## 9. 待确认 / 挂起（不擅自拍板）

1. **币种 6 项 + 原币种的 `optionValue` 编码**：本 tab 币种下拉是前端常量还是 `eo(gE)` 接口（源码 `eo` 不在 index2.js，可能在其它 chunk）？抓包本 tab 未调 currency 接口。集成前需确认 `currencyCode` 除中文「原币种」外，选 RMB/USD 时传的是不是币种文本本身。
2. **多渠道配送「是/否」的 `optionValue` 编码**：来自 `select/list` 的 `multiChannelDelivery` 组，响应被截断未读到编码（推测 `1/0` 或 `"1"/"0"`，**未实测**）。
3. **`settlementType`（对账方式）下拉**：源码 `show:false` 恒 `[]`，界面不可见，但请求体固定带此项；是否某些视图会开放，未验证。
4. **对账状态值域二源**：本 tab 用前端常量 `xT`；其它 tab 用 `GET /mpf/api/common/settlement/status/list`。两处编号是否一致未实测该接口响应。
5. **日期类型 3 项编码**：源码已确认 `settlementTime/updateTime/settlementRange`，但「更新日期/报告期间」**未实测** `timeCondition.timeType` 变化（页面多次 settle 卡顿，未强行复现）。
6. **写操作真实响应**：本批按安全规则**未提交**，`task/add|reverse|success|delete` 的响应体/失败码未实测；提交体来自源码静态反查，需将来在可回滚环境验证。
7. **`report/queryTotal` 的合计字段**：未读完整响应（只知与 `report/page` 同体）。
8. **导入账单剩余挂起（§7 已集成，此处只列未验证项）**：multipart 字段与 `channel=ai` 已写入 §7，但 ① `channel=ai` 运行时以生产实际响应为准（遇 `IMPORT_TITLE_NOT_EXIST` 按 §7.9 归因）；② 模板下载端点未实测触发；③ 转换 / 守恒脚本不随包分发，三层守恒按 §7.6 公式由运行时核算。详见 §7.11，**不作运行时结论、不擅自拍板**。
9. **`select/list` 253 KB 全量值域完整快照**：被 debug body_limit 截断，未留全文；本档案的值域来自「点开下拉只读 DOM + 源码常量」双重还原，非该响应原文。

---

## 10. 证据文件（工作区）

> **§7 导入账单逻辑来源**：吸收自另一份「平台账单识别 → 转换 → 导入」资料的业务契约（各平台真实表头字典、识别口径、三层守恒、自动导入通道、导入结果归因），按用户红线**只归纳逻辑、不新增专家 / Agent / Skill / 调用脚本**；独立凭据文件与转换脚本均**未带入本包**，HTTP 一律 `datacenter.eccang.com` + 统一 `yecai_secure_call.py`。支撑契约见 `references/bill-import-platform-headers.md`。

- `settle-report-capture.json`（180 请求 / 1.79 MB，`sdwp` run 导出）
- `sr-index2.js`（前端 bundle 1.35 MB，端点/常量/提交体反查源）
- `sr-req-init.json` / `sr-req-biz.json` / `sr-r3.json` / `sr-act.json` / `sr-import.json`（分阶段请求清单）
- 截图：`sr-shot-01.png`（整页）、`sr-shot-currency.png`（币种下拉）、`sr-shot-shop.png`（店铺下拉）、`sr-shot-status.png`（对账状态）、`sr-shot-import-modal.png`（导入弹窗）
- `sr-vom-01.txt` / `sr-vom-cy.txt`（VOM 快照）
- 早期 run（`eszm`/`flqa`）产出的 `sr-sync-*.json`、`sr-selectlist-p0.json` 等为过程底稿

