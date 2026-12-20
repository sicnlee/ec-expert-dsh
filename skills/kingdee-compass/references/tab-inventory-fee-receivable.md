# 金蝶云星空 — 库存明细账 · 费用应收：逐操作接口记录

> **包内运行时契约（kingdee-compass / F 域）**：本文件归属 `ec-yecai-center` 专家团金蝶云星空域，由 `yecai-kingdee-representative` 承接。`<entryId>` 为原实操入口占位，文中账套 / 单据 / 任务编号均为演示数据，不代表当前租户；写操作（推送金蝶、删除金蝶单据、配对 / 取消配对、自动配对开关、批量导入）必须先说明影响面并二次确认。凭据一律经 `skills/yecai-routing/scripts/yecai_secure_call.py` 注入，任何情况下不得把真实 token / 密码 / 密钥写入对话、日志或交付物。

> 来源：易仓 ERP「财务 → 库存明细账 → 费用应收」页面逐项实操捕获。
> 页面 URL：`https://home.eccang.com/entry/<entryId>/ERP/fms#/kingdee/inventory-detail`（默认停在采购入库，手工切到第 10 个业务 tab「费用应收」，面板 id `rc-tabs-0-panel-FeeReceipt`；组件根仍为 `div.sales-out`）。
> 捕获方式：浏览器网络请求录制；请求 / 响应体已脱敏（不含 JWT、密码、OSS 签名）。记录时间：2026-12-17。
> 演示账套：`accountSetId=663af71a38117c`（金蝶云星空 - qiwai）；另账套 `65684ab38fec9e`。
> ⚠️ 与标准应收不是一套接口：本 tab 全部走 **`adsCostReceivableOrders`**，`fieldKey=fcsAdsCostReceivableOrders`，单据号前缀 **FYS**（如 `FYS202406000167372`），推送 billType 为 **`FysCostReceivable`**（费用应收单），删除条件字段为 **`fysDeleteCondition`**。
> ⚠️ 数据提示：全表仅 **9 条**（两账套相同）。业务日期 `postedDateDay` 全在 **2024-04-05 ~ 2024-04-30**；更新时间 `ecUpdateTime` 在 **2024-04-30 ~ 2024-06-17**。默认窗口 2026-11 → 0 条；选「业务时间 dateType=1 + 2024-04-01~2024-04-30」→ **9 条**（本次全程使用该窗口）。

---

## 〇、关键结论（先读）

1. **双域名**：列表 `POST saasfcs /fcs/api/adsCostReceivableOrders/getFcsAdsCostReceivableOrdersDailySummaryList`；其余下拉 / 导出 / 删除 / 明细 / 推送走老工程 `fcs.eccang.com`；下载中心走 `base-api.eccang.com/api/v1/download-center/task/{uniqueId}`。统一前缀 `https://<域名>/fcs/api/`。
2. **筛选项比标准应收少得多**：仅 **推送状态、数据源、店铺名称、单据编号、业务时间** 5 项 + 搜索 / 重置 + 自定义列 + 下载。**没有**平台、交易类型、发货仓库、「隐藏不推送」勾选框，也没有 `hideLimit` 字段。
3. **列表请求体**：`{startDate,endDate,accountSetId,dateType,sendStatus[],otherAttr,otherValue[],platformUsernames[],sellers[],dataSourceList[],pageNo,pageSize}`。默认发 `2026-11-01 00:00:00 ~ 2026-11-30 23:59:59`、`dateType:"1"`、各数组空、`otherAttr:"5"`、`pageNo:1,pageSize:20` → total 0；换成 2024-04 窗口 → total 9。
4. **「推送金蝶」是单个普通按钮，没有下拉菜单、没有单据类型选择**；点击时用**当前筛选条件**组装 `pushCondition`（JSON 字符串，末尾是 `page:1,pageSize:20`，无 pageNo），传 `billType:"FysCostReceivable"`。
   - 不勾选行直接点：`kdBillNos:[]`、`userAccountList:[]`，按条件推送当前筛选命中的全部 9 条 → 任务 **2133374684578406400**。
   - 勾选 1 行再点：`kdBillNos:["FYS202406000167372"]`、`userAccountList:["nihao_ES"]` → 任务 **2133374894843060224**。
   - 异步回写：qiwai 账套 9 条全部 `sendStatus=2`（推送失败），`failMessage="没有匹配到金蝶客户"`。
5. **删除金蝶单据**：勾选的是失败 / 未推送单据 → 前端弹窗拦截「无请求数据 / 已选择单据,无推送成功单据，无法【删除金蝶单据】」（**不发请求**）；**空选** → 确认框「确定删除金蝶单据？点击【确定】后，将删除这部分推送成功的单据，单据推送状态变回未推送」→ `POST fcs /fcs/api/web/adsCostReceivableOrders/deleteK3DocNum`，body `{accountSetId, taskSource:1, fysDeleteCondition:{…当前筛选条件…}}`（无 pageNo/pageSize）→ 实测 `{total:0,success:0,fail:0,notExistCount:0,failBillNo:[],notExistList:[]}`，弹「删除金蝶单据结果 / 已删除0条」。
6. **下载不是单图标点击，而是悬停（hover）工具栏 `.icon-wrap` 才出下拉**「下载列表 / 下载明细」：
   - 下载列表 → `POST fcs /fcs/api/web/export/fcsExport`，`exportTypes:["FCS_ADS_COST_RECEIVABLE_ORDERS_DAILY_SUMMARY"]` → uniqueId `f10551cfb20d45e494a725f8352c9221` → download-center id `2169800`、`fileName=费用应收20261217093548.xlsx`。
   - 下载明细 → `exportTypes:["FCS_ADS_COST_RECEIVABLE_ORDERS"]` → uniqueId `eab03b1a222d47219bf68a945f11d45f` → 先「处理中」，轮询完成 → id `2169804`、`fileName=费用应收明细20261217093606.xlsx`。
   两文件已下载交付（见 §四）。
7. **操作列「明细」** 打开「费用应收明细」弹窗（modal class `receivableOrderModal`），接口 `POST fcs /fcs/api/web/adsCostReceivableOrders/getFcsAdsCostReceivableOrdersList`，body `{pageNo:1,pageSize:20,receivableDailySk,accountSetId}`，返回 `result.records`（见 §五）。
8. **切换账套**（右上角 tab 附加区 `.ratel-profit-tabs-extra-content .ratel-profit-select`）：2 个选项 `金蝶云星空 - qiwai` / `金蝶云星空 - 65684ab38fec9e`；切换本身不发接口，重新搜索后 `accountSetId` 变化；两账套同窗口均 9 条，但**推送状态各自独立**：qiwai 9 条均失败(2)，`65684ab38fec9e` 9 条均成功(1)（无失败原因）。已切回 qiwai。
9. **sendStatus 枚举**：`0=未推送 / 1=推送成功 / 2=推送失败`；多选数组，`全选` 发 `[0,1,2]`。
10. **时间类型**：下拉仅 `业务时间=1`（默认）/ `更新时间=3`；实测 1→按 `postedDateDay`，3→按 `ecUpdateTime`。`业务时间` 是本 tab 取 9 条数据的正确方式（更新时间窗口 2024-04~2024-06 跨 3 个月也可覆盖全量，但 UI 操作更繁琐）。
11. **「重置」** 清空所有下拉与单据编号、日期回到 `2026-11-01~2026-11-30`、时间类型回 `业务时间(1)`、`otherAttr` 回 `5`，并立即触发一次列表查询。
12. **坑点**：单据编号弹层的「搜 索」与页面主「搜 索」同名，`.popoverSearchArea` 在 DOM 里常驻（关闭后仍存在），必须按 `!btn.closest(".popoverSearchArea")` 取主搜索；页面「单据编号」选值后用 chip 展示，遗留 chip 会继续带 `otherValue` 过滤。

---

## 一、查询条件（逐框 / 逐下拉全覆盖）

### 1.1 列表主查询：`POST /fcs/api/adsCostReceivableOrders/getFcsAdsCostReceivableOrdersDailySummaryList`（saasfcs）

默认（2026-11，业务时间，全空）：
```json
{"startDate":"2026-11-01 00:00:00","endDate":"2026-11-30 23:59:59","accountSetId":"663af71a38117c",
 "dateType":"1","sendStatus":[],"otherAttr":"5","otherValue":[],
 "platformUsernames":[],"sellers":[],"dataSourceList":[],"pageNo":1,"pageSize":20}
```
→ `data.total=0`，`records:[]`。

有数据版（业务时间 2024-04-01~04-30，全空）：
```json
{"startDate":"2024-04-01 00:00:00","endDate":"2024-04-30 23:59:59","accountSetId":"663af71a38117c",
 "dateType":"1","sendStatus":[],"otherAttr":"5","otherValue":[],
 "platformUsernames":[],"sellers":[],"dataSourceList":[],"pageNo":1,"pageSize":20}
```
→ `{"code":"200","message":"true","data":{"records":[…9 条…],"pageNo":1,"pageSize":20,"total":9},"copyright":"ECCANG"}`。

### 1.2 查询条件逐框全表

| # | 筛选项 | 控件类型 | 数据源 / 接口 | 全量选项与实测请求字段 |
|---|---|---|---|---|
| 1 | 推送状态 | 多选下拉（带搜索、全选，160px） | 前端枚举 | `全选` / `未推送` / `推送成功` / `推送失败` → **`sendStatus:[0,1,2]`（全选）/ `[0]` / `[1]` / `[2]`**（数字数组）。选中后标签显示「未推送 +2」 |
| 2 | 数据源 | 多选下拉（带搜索、全选，160px） | **`GET fcs /fcs/api/web/adsCostReceivableOrders/getReceivableDataSourceList`**（无 query 参数）→ `result:[{"value":"transaction","text":"Transaction报告"},{"value":"erp","text":"ERP FBM配送费"}]` | `全选` / `Transaction报告`(transaction) / `ERP FBM配送费`(erp) → **`dataSourceList:["transaction"]` / `["erp"]` / `["transaction","erp"]`**（发 value；选 erp 在 2024-04 窗口 0 条） |
| 3 | 店铺名称 | 多选下拉（带搜索框「搜索」+全选，虚拟列表，宽 160px） | **`POST fcs /fcs/api/web/store/getFcsStoreList`** body `{"pageNo":1,"pageSize":10000}`（响应约 334KB，超录制 body_limit） | 搜「你好」命中 11 项：`你好_NL / 你好_ES / 你好_FR / 你好_PL / 你好_UK / 你好_BE / 你好_IT / 你好_DE / 你好 / 你好啊`（首屏未搜索时渲染 amazon_test_01、test、YY-b2c手机专卖、ebay_test_01/02、shopee_test_02/01、lazada_test_02/011、aliexpress_test_02/01 等）。选 `你好_DE` → **`platformUsernames:["你好_DE"]` + `sellers:["nihao_DE"]`**（两个字段同时带出；sellers 为内部账号，不等于店铺名） |
| 4 | 单据编号（属性） | 单选下拉（复合输入框左侧，宽 100px，默认「单据编号」） | 前端枚举 | **仅 1 项**：`单据编号` → **`otherAttr:"5"`** |
| 5 | 单据编号（值） | 多选标签 + 弹层（`.popoverSearchSelect` → `.popoverSearchArea`，宽 200px） | 手输（支持模糊搜索，一行一项） | 点击后弹层含 `textarea#searchAreaRef`（placeholder「一行一项，回车键换行，请勿输入空行」）+ 按钮 `清 空 / 关 闭 / 搜 索`；输入 `FYS202406000167372` → 点弹层「搜 索」即生成 chip **并立刻触发一次列表查询**（`otherValue:["FYS202406000167372"]`），chip 以标签展示、带 × 可删；再点主「搜 索」也会带 `otherValue`。清空 chip 后 `otherValue:[]` |
| 6 | 业务时间（类型） | 单选下拉（日期框左侧，默认「业务时间」） | 前端枚举 | `业务时间`(1，默认) / `更新时间`(3) → **`dateType:"1"` / `"3"`**（实测选「更新时间」请求体 `dateType:"3"`） |
| 7 | 业务时间（范围） | 日期范围 `.day-picker`，两个只读 `input.ratel-profit-calendar-range-picker-input`（placeholder 开始日期 / 结束日期） | 双月日历面板 `.ratel-profit-calendar-range-part` | 默认 `2026-11-01` ~ `2026-11-30`；点击展开左 2026-11、右 2026-12；用 `.ratel-profit-calendar-range-left .ratel-profit-calendar-prev-month-btn` 回翻，每点一次左月减 1（本次回翻 31 次到左 2024-04、右 2024-05）；日期格为 `div[title="2024年04月01日"] > span.date-item`，依次点 `2024年04月01日`、`2024年04月30日` → 输入框 `2024-04-01` / `2024-04-30`，请求 `startDate:"2024-04-01 00:00:00"`、`endDate:"2024-04-30 23:59:59"` |
| 8 | 搜 索 | 主按钮（`.search-items` 外 / `.popoverSearchArea` 外，`ratel-profit-btn-primary`） | 前端 | 按当前 5 项条件请求列表接口 |
| 9 | 重 置 | 主按钮（`ratel-profit-btn-default`） | 前端 | 清空全部下拉与单据编号 chip、日期回 2026-11、`dateType` 回 1、`otherAttr` 回 5，并立即发起一次列表查询 |
| 10 | 自定义列 | 工具栏 `.icon-btn` 内「自定义列」 | **`POST fcs /fcs/api/web/pageColumns/getConfig`** body `{"pageKey":"fcsAdsCostReceivableOrders"}` | 本次返回空配置：`result:{"pageKey":null,"pageValue":null,"sortValue":null}` |
| 11 | 下载（图标下拉） | 工具栏 `.icon-btn > .icon-wrap.ratel-profit-dropdown-trigger`，**鼠标悬停**展开 `.ratel-profit-dropdown-menu` | fcsExport | 菜单两项：`下载列表` / `下载明细`（见 §四） |

### 1.3 本 tab 缺失的筛选项（与标准应收对比）

无「平台」「交易类型」「发货仓库」下拉，也无「隐藏不推送的单据」复选框；因此列表请求体中没有 `warehouseCodes / transactionTypeList / platformList / hideLimit`。初始化时也不会请求 `queryPlatform / queryWarehouse / getTransactionTypeList`。

### 1.4 页面默认列（表格 10 列，含勾选与操作）

| 列名 | 字段 / 行为 |
|---|---|
| （勾选） | 首列 checkbox（`.vxe-cell--checkbox`，无表头全选？按行勾选） |
| 推送状态 | `sendStatus`（未推送 / 推送成功 / 推送失败）；失败时单元格第二行显示 `失败原因：{failMessage}` |
| 单据编码 | `fcsBillNo`（FYS…，与 `billNo` 相同） |
| 数据源 | `dataSourceStr`（Transaction报告 / ERP FBM配送费） |
| 店铺名称 | `platformUserName` |
| 币种 | `currencyCode` |
| 价税合计 | `salesAmount`（页面两位小数；导出四位小数） |
| 业务时间 | `postedDateDay`（YYYY-MM-DD） |
| 更新时间 | `ecUpdateTime`（YYYY-MM-DD HH:mm:ss） |
| 备注 | `remark`（空显示 `--`） |
| 操作 | 文本链接「明细」→ 打开「费用应收明细」弹窗（§五） |

### 1.5 列表行字段（22 个，实测接口返回）

`receivableDailySk, dataSource, platform, site, sellerId, userAccount, platformUserName, quantity, postedDateDay, currencyCode, remark, salesAmount, companyCode, ecCreateTime, ecUpdateTime, reSummaryStatus, delFlag, billNo, fcsBillNo, sendStatus, dataSourceStr, failMessage`

- 定位键：`receivableDailySk`（如 `1782283588539961344`），明细弹窗必传。
- 其余：`platform`=amazon、`site`=ES/DE、`sellerId`=A3SQILP4417QWP（你好_ES）/ 另一 DE 账号、`userAccount`=nihao_ES / nihao_DE、`companyCode`=ec2009226441、`reSummaryStatus`=1 或 0、`delFlag`=0。

### 1.6 初始化加载接口（切到本 tab 实测）

1. `GET fcs /fcs/api/web/adsCostReceivableOrders/getReceivableDataSourceList` → 2 项
2. `POST fcs /fcs/api/web/pageColumns/getConfig` body `{"pageKey":"fcsAdsCostReceivableOrders"}`
3. `POST saasfcs /fcs/api/adsCostReceivableOrders/getFcsAdsCostReceivableOrdersDailySummaryList`（默认 2026-11 / dateType=1 / 空条件 → total 0）
4. `POST fcs /fcs/api/web/store/getFcsStoreList` body `{"pageNo":1,"pageSize":10000}`（异步约 8.3s 返回，334KB，录制侧因 body_limit 省略响应体）

### 1.7 数据分布（全量 9 条，2020-01 ~ 2026-12 宽窗口探测）

- 业务日期全部落在 **2024-04**：`2024-04-05 ~ 2024-04-30`（dateType=1，2024-04 窗口 9 条；其余月份 0）。
- 更新时间落在 **2024-04 ~ 2024-06**：`2024-04-30 ~ 2024-06-17`（dateType=3，跨 2024-04~06 可覆盖 9 条）。
- 9 条明细（qiwai 初始态全为 `sendStatus=0` 未推送）：

| # | 单据编码 | 店铺 | 币种 | 价税合计 | 业务时间 | 更新时间 |
|---|---|---|---|---|---|---|
| 1 | FYS202406000167372 | 你好_ES | EUR | -290.59 | 2024-04-06 | 2024-06-17 13:56:11 |
| 2 | FYS202406000167381 | 你好_ES | EUR | -321.82 | 2024-04-07 | 2024-06-17 13:53:31 |
| 3 | FYS202406000167389 | 你好_ES | EUR | -474.45 | 2024-04-05 | 2024-06-16 01:35:02 |
| 4 | FYS202405000162191 | 你好_DE | EUR | -22.44 | 2024-04-30 | 2024-05-02 07:33:57 |
| 5 | FYS202405000162196 | 你好_DE | EUR | -32.87 | 2024-04-29 | 2024-05-01 07:38:35 |
| 6 | FYS202405000162197 | 你好_ES | EUR | 116.54 | 2024-04-29 | 2024-05-01 07:38:22 |
| 7 | FYS202405000162188 | 你好_DE | EUR | -607.41 | 2024-04-30 | 2024-05-01 07:34:06 |
| 8 | FYS202405000162195 | 你好_ES | EUR | -1223.54 | 2024-04-29 | 2024-04-30 07:36:15 |
| 9 | FYS202405000162194 | 你好_DE | EUR | -567.14 | 2024-04-29 | 2024-04-30 07:35:59 |

全部：`dataSource=transaction`、`dataSourceStr=Transaction报告`、`platform=amazon`、`currencyCode=EUR`、`delFlag=0`。

---

## 二、勾选「推送金蝶」

### 2.1 按钮形态与前端逻辑

- 按钮：`<button class="ratel-profit-btn ratel-profit-btn-primary"><span>推送金蝶</span></button>`，**无 `dropdown-trigger`、无菜单**，旁边是「删除金蝶单据」。
- 点击行为：不校验是否勾选；把当前筛选条件序列化为 `pushCondition` 字符串，调 `POST fcs /fcs/api/web/fcsBillTaskList/add/task`，`billType` 固定 `FysCostReceivable`。
- 成功弹窗：「推送金蝶 / 已创建推单任务：{任务编号} / 取 消 复制任务编号」（`取消` 仅关闭；`复制任务编号` 写入剪贴板）。

### 2.2 请求 / 响应契约

**A. 不勾选行（按当前筛选条件推送全部 9 条）**

请求体（2024-04 窗口、空筛选）：
```json
{"kdBillNos":[],"accountSetId":"663af71a38117c","taskSource":1,"userAccountList":[],
 "billType":"FysCostReceivable",
 "pushCondition":"{\"startDate\":\"2024-04-01 00:00:00\",\"endDate\":\"2024-04-30 23:59:59\",\"accountSetId\":\"663af71a38117c\",\"dateType\":\"1\",\"sendStatus\":[],\"otherAttr\":\"5\",\"otherValue\":[],\"platformUsernames\":[],\"sellers\":[],\"dataSourceList\":[],\"page\":1,\"pageSize\":20}"}
```
响应：`{"code":"200","success":true,"message":"true","responseId":"…","result":["2133374684578406400"]}`
→ 任务编号 **2133374684578406400**；页面弹窗显示同一编号。

**B. 勾选第 1 行（FYS202406000167372）后再点**

请求体：
```json
{"kdBillNos":["FYS202406000167372"],"accountSetId":"663af71a38117c","taskSource":1,
 "userAccountList":["nihao_ES"],"billType":"FysCostReceivable",
 "pushCondition":"{\"startDate\":\"2024-04-01 00:00:00\",\"endDate\":\"2024-04-30 23:59:59\",\"accountSetId\":\"663af71a38117c\",\"dateType\":\"1\",\"sendStatus\":[],\"otherAttr\":\"5\",\"otherValue\":[],\"platformUsernames\":[],\"sellers\":[],\"dataSourceList\":[],\"page\":1,\"pageSize\":20}"}
```
响应 `result:["2133374894843060224"]` → 任务编号 **2133374894843060224**。

> 说明：`userAccountList` 取勾选行的 `userAccount`（内部账号，如 `nihao_ES`）；不勾选时为空数组。`pushCondition` 与删除条件不同：**带 `page:1,pageSize:20`（不是 pageNo），不带 `pageNo`，也不带 hideLimit**。

### 2.3 ★ 本次推单任务编号

- 按条件推送全部 9 条：**`2133374684578406400`**
- 勾选 FYS202406000167372 单条推送：**`2133374894843060224`**

### 2.4 异步回写结果（等待后重新搜索实测）

qiwai 账套 9 条全部变为：
- `sendStatus="2"`（推送失败）
- `failMessage="没有匹配到金蝶客户"`
- 页面推送状态列显示「推送失败 / 失败原因：没有匹配到金蝶客户」。

> 对照：切到 `65684ab38fec9e` 账套，同一窗口同样 9 条，但 `sendStatus="1"`（推送成功）、`failMessage=""`。说明两账套推送状态互不影响，本次推送只作用于当前 qiwai 账套。

---

## 三、删除金蝶单据（前端校验 + 按条件删除实测）

### 3.1 勾选失败单据点击 → 前端拦截（实测，未发请求）

勾选 1 条 `sendStatus=2` 的行后点「删除金蝶单据」，弹出提示框：
- 标题：`无请求数据`
- 内容：`已选择单据,无推送成功单据，无法【删除金蝶单据】`
- 按钮：`我知道了`

无网络请求。

### 3.2 空选点击 → 确认后按条件删除（实测）

取消勾选后点「删除金蝶单据」，确认框：
- `确定删除金蝶单据？`
- `点击【确定】后，将删除这部分推送成功的单据，单据推送状态变回未推送`
- 按钮：`取 消` / `确 定`

点「确 定」后请求：
```json
POST /fcs/api/web/adsCostReceivableOrders/deleteK3DocNum
{"accountSetId":"663af71a38117c","taskSource":1,
 "fysDeleteCondition":{"startDate":"2024-04-01 00:00:00","endDate":"2024-04-30 23:59:59","accountSetId":"663af71a38117c","dateType":"1","sendStatus":[],"otherAttr":"5","otherValue":[],"platformUsernames":[],"sellers":[],"dataSourceList":[]}}
```
响应：
```json
{"code":"200","success":true,"message":"true","responseId":"…",
 "result":{"total":0,"success":0,"fail":0,"notExistCount":0,"failBillNo":[],"notExistList":[]}}
```
页面结果弹窗：`删除金蝶单据结果 / 已删除0条 / 知道了`（按钮为 `取 消` / `知道了`）。

> 注意：删除条件字段是 **`fysDeleteCondition`**（不是标准应收的 `ysdDeleteCondition`）；条件内**无 pageNo / pageSize**；响应多一个 `notExistCount` 字段。当前 qiwai 9 条均无推送成功单据，故 total=0。

### 3.3 有推送成功单据时（源码 / 同类推导，本次未在该账套触发）

若勾选 `sendStatus=1` 的行（如切到 `65684ab38fec9e` 后全选），前端会校验通过并组装 `deleteList:[{billType:"FysCostReceivable",kdBillNos:[…]}]` 走同一删除接口；本次为避免误删成功单据未执行。

---

## 四、下载（导出文件已交付）

### 4.1 入口：工具栏图标**悬停**下拉

- DOM：`.icon-btn > span.icon-wrap.ratel-profit-dropdown-trigger > span.anticon.ec-fms-icon`（图标 `#icon-erp-download`，工具栏最右侧，约 1802,177）。
- **必须 mouseenter / mouseover 悬停才展开**（直接 click 不展开）；展开后 `.ratel-profit-dropdown-menu` 显示两项：`下载列表`、`下载明细`。
- 点击菜单项立即发起 `fcsExport`，无二次确认。

### 4.2 下载列表

```json
POST /fcs/api/web/export/fcsExport
{"accountSetId":"663af71a38117c",
 "exportTypes":["FCS_ADS_COST_RECEIVABLE_ORDERS_DAILY_SUMMARY"],
 "params":"{\"startDate\":\"2024-04-01 00:00:00\",\"endDate\":\"2024-04-30 23:59:59\",\"accountSetId\":\"663af71a38117c\",\"dateType\":\"1\",\"sendStatus\":[],\"otherAttr\":\"5\",\"otherValue\":[],\"platformUsernames\":[],\"sellers\":[],\"dataSourceList\":[]}"}
```
→ `result:"f10551cfb20d45e494a725f8352c9221"`（uniqueId）
→ 下载中心 `POST base-api.eccang.com/api/v1/download-center/task/f10551cfb20d45e494a725f8352c9221`（header `authorization: <token>`）→ `data.id=2169800`、`fileName=费用应收20261217093548.xlsx`、`name=费用应收`、`moduleName=金蝶`、`methodName=库存明细账`。
导出列（10 列，表头 + 9 行）：`推送状态, 单据编码, 数据源, 店铺名称, 币种, 价税合计, 业务日期, 更新时间, 备注, 推送失败原因`。
（导出把页面「业务时间」写作「业务日期」，并新增「推送失败原因」列；价税合计 4 位小数，如 `-290.5900`。）

### 4.3 下载明细

```json
POST /fcs/api/web/export/fcsExport
{"accountSetId":"663af71a38117c",
 "exportTypes":["FCS_ADS_COST_RECEIVABLE_ORDERS"],
 "params":"{\"startDate\":\"2024-04-01 00:00:00\",\"endDate\":\"2024-04-30 23:59:59\",\"accountSetId\":\"663af71a38117c\",\"dateType\":\"1\",\"sendStatus\":[],\"otherAttr\":\"5\",\"otherValue\":[],\"platformUsernames\":[],\"sellers\":[],\"dataSourceList\":[]}"}
```
→ `result:"eab03b1a222d47219bf68a945f11d45f"`（uniqueId）
→ 首次查询 `data.status="处理中"`、`fileName=""`、`fileOssUrl=""`；轮询后再查完成：`data.id=2169804`、`fileName=费用应收明细20261217093606.xlsx`、`name=费用应收明细`、`fileType=xlsx`。
导出列（14 列，表头 + 54 行）：`推送状态, 单据编码, 数据源, 店铺名称, 费用名称, 费用类型, 币种, 计价数量, 含税单价, 价税合计, 业务时间, 更新时间, 备注, 推送失败原因`。
（明细导出中每个单据除费用行外还带占位行，字段显示 `--`、数值 `0.00`，原样保留在交付文件中。）

### 4.4 交付文件

| 文件 | 内容 | 行数 | 列数 |
|---|---|---|---|
| `库存明细账-费用应收-列表-20261217093548.xlsx` | 列表导出（含推送状态、失败原因） | 10 行（表头 + 9 条） | 10 列 |
| `库存明细账-费用应收-明细-20261217093606.xlsx` | 明细导出（费用项级） | 55 行（表头 + 54 行） | 14 列 |

---

## 五、明细弹窗（操作 → 明细）

### 5.1 接口

```json
POST /fcs/api/web/adsCostReceivableOrders/getFcsAdsCostReceivableOrdersList
{"pageNo":1,"pageSize":20,"receivableDailySk":"1782283588539961344","accountSetId":"663af71a38117c"}
```
响应（`result` 包裹，非 `data`）：
```json
{"code":"200","success":true,"message":"true","responseId":"…",
 "result":{"code":"200","success":true,"message":"true","responseId":"…","records":[…费用明细行…]}}
```
明细行字段（23 个）：`receivableSk, dataSource, costType, platform, site, sellerId, userAccount, platformUserName, postedDateDay, type, description, feeId, feeName, quantity, salesAmount, currencyCode, companyCode, ecUpdateTime, ecCreateTime, mcCreateTime, updateStatus, dataSourceStr, unitPrice`。

### 5.2 弹窗表格列

`店铺名称, 业务日期, 费用名称, 费用类型, 数据源, 币种, 计价数量, 含税单价, 价税合计`（标题「费用应收明细」，modal class `receivableOrderModal`）。
实测第 1 条单据 FYS202406000167372 展开 7 行费用：
- 销售佣金_01（平台支出，-1，176.88，-176.88）
- 产品税_01（税费，1，164.67，164.67）
- FBA配送费_01（平台支出，-1，151.20，-151.20）
- 亚马逊代扣代缴税款_01（税费，-1，111.13，-111.13）
- 产品税-退还_01（税费，-1，52.85，-52.85）
- 销售佣金退款_01（平台支出，1，45.58，45.58）
- 退款服务费用（平台支出，-1，8.09，-8.09）
（`costType` 值示例：`platform_expend=平台支出`、`taxation=税费`；`type` 为中文，`description/feeName` 为费用名称，`feeId` 如 12/80/16/109/93。）

---

## 六、切换账套（右上角下拉）

- 控件：`.ratel-profit-tabs-extra-content .ratel-profit-select`（单选，默认「金蝶云星空 - qiwai」）。
- 选项（2 个）：
  1. `金蝶云星空 - qiwai` → `accountSetId=663af71a38117c`
  2. `金蝶云星空 - 65684ab38fec9e` → `accountSetId=65684ab38fec9e`
- 切换动作本身**不发接口**；点主「搜索」后列表请求的 `accountSetId` 变为新账套。
- 同窗口（2024-04）两账套均返回 **9 条**，单据号相同，但推送状态不同：
  - qiwai：9 条全部 `sendStatus=2`、`failMessage=没有匹配到金蝶客户`（本次推送后）
  - 65684ab38fec9e：9 条全部 `sendStatus=1`、`failMessage=""`（原本已推送成功）
- 已切回 `金蝶云星空 - qiwai`，请求体 `accountSetId=663af71a38117c` 复核通过。

---

## 七、接口总表与备注

### 7.1 本次涉及的去重接口（10 个）

| # | 域名 | 方法 | 路径 | 用途 |
|---|---|---|---|---|
| 1 | saasfcs | POST | `/fcs/api/adsCostReceivableOrders/getFcsAdsCostReceivableOrdersDailySummaryList` | 列表（按日汇总） |
| 2 | fcs | GET | `/fcs/api/web/adsCostReceivableOrders/getReceivableDataSourceList` | 数据源下拉（transaction / erp） |
| 3 | fcs | POST | `/fcs/api/web/store/getFcsStoreList` | 店铺名称下拉 |
| 4 | fcs | POST | `/fcs/api/web/pageColumns/getConfig` | 自定义列配置（pageKey `fcsAdsCostReceivableOrders`） |
| 5 | fcs | POST | `/fcs/api/web/fcsBillTaskList/add/task` | 推送金蝶（billType `FysCostReceivable`） |
| 6 | fcs | POST | `/fcs/api/web/adsCostReceivableOrders/deleteK3DocNum` | 删除金蝶单据（`fysDeleteCondition`） |
| 7 | fcs | POST | `/fcs/api/web/export/fcsExport` | 导出（下载列表 / 下载明细） |
| 8 | fcs | POST | `/fcs/api/web/adsCostReceivableOrders/getFcsAdsCostReceivableOrdersList` | 明细弹窗 |
| 9 | base-api | POST | `/api/v1/download-center/task/{uniqueId}` | 下载中心任务查询 / 取 fileOssUrl（需 `authorization` 头） |
| 10 | — | — | 账套（无接口，仅前端状态 + `accountSetId`） | 切换账套 |

### 7.2 与标准应收（第 9 tab）横向差异

| 维度 | 标准应收（StandardReceipt） | 费用应收（FeeReceipt） |
|---|---|---|
| 接口前缀 | `adsReceivableOrders` | `adsCostReceivableOrders` |
| fieldKey | `fcsAdsReceivableOrders` | `fcsAdsCostReceivableOrders` |
| 单据号 / billType | YSD / `YsdArReceivable`（另有销售退货单 `YsdSalReturnStock`） | FYS / `FysCostReceivable`（仅此一种） |
| 筛选项 | 推送状态、数据源、平台、店铺、交易类型、发货仓库、单据编号、时间、隐藏不推送 | 推送状态、数据源、店铺、单据编号、时间（无平台/交易类型/仓库/隐藏不推送） |
| 数据源选项 | transaction/sales_order/rma/settlement | transaction/erp |
| 推送按钮 | 下拉 2 个菜单项 | 单个按钮，按条件推送 |
| 删除条件字段 | `ysdDeleteCondition` | `fysDeleteCondition` |
| 导出类型 | `FCS_ADS_RECEIVABLE_ORDERS_DAILY_SUMMARY` / `FCS_ADS_RECEIVABLE_ORDERS` | `FCS_ADS_COST_RECEIVABLE_ORDERS_DAILY_SUMMARY` / `FCS_ADS_COST_RECEIVABLE_ORDERS` |
| 页面列 | 14 列（含销售收入、不含税收入） | 10 列（币种、价税合计） |
| 数据量 | 6 条 | 9 条 |

### 7.3 注意 / 遗留

1. 单据编号弹层的 `.popoverSearchArea` DOM 常驻，主搜索按钮必须排除其内的「搜索」；弹层内「搜索」也会立即发请求。
2. 下载图标是**悬停触发**（Ant Design 默认 hover），click 不生效；菜单 DOM 在 hover 时才挂载。
3. 明细弹窗关闭动画在后台窗口可能卡在 leave 状态（残留 `.ratel-profit-modal`），不影响接口记录；本次仅对本地 DOM 做清理以继续下载操作，未改服务端数据。
4. 数据仅 9 条且店铺仅「你好_DE / 你好_ES」；数据源「ERP FBM配送费」在 2024-04 窗口 0 条，无法验证其真实行数据样式。
5. 本次实测改动了 qiwai 账套 9 条推送状态为失败（2）；`65684ab38fec9e` 账套未做推送 / 删除操作，保持成功（1）。所有临时录制与脚本已清理，文档不含凭据。
