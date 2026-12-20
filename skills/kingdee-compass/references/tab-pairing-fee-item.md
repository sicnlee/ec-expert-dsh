# 云星空配对 — 费用项目配对：逐操作接口记录

> **包内运行时契约（kingdee-compass / F 域）**：本文件归属 `ec-yecai-center` 专家团金蝶云星空域，由 `yecai-kingdee-representative` 承接。`<entryId>` 为原实操入口占位，文中账套 / 单据 / 任务编号均为演示数据，不代表当前租户；写操作（推送金蝶、删除金蝶单据、配对 / 取消配对、自动配对开关、批量导入）必须先说明影响面并二次确认。凭据一律经 `skills/yecai-routing/scripts/yecai_secure_call.py` 注入，任何情况下不得把真实 token / 密码 / 密钥写入对话、日志或交付物。

> 来源：易仓 ERP「金蝶云星空 - qiwai」页面（财务 → 云星空配对 → 费用项目配对 tab）逐项实操捕获。
> 页面 URL：`https://home.eccang.com/entry/<entryId>/ERP/fms#/kingdee/starry-sky-match`（如意版演示环境）。
> 捕获方式：浏览器网络请求录制（bsk debug + network），请求/响应体脱敏（JWT/密钥不落明文）。记录时间：2026-12-16。
> 账套：`accountSetId=663af71a38117c`（qiwai）——与店铺/产品/仓库/供应商配对同账套。
> 演示数据：费用项目"FBA月订阅费(平台店租)"（编码 EC046，平台 amazon），配对金蝶费用项目 1122.01-应收—往来款；演示后已取消配对恢复未配置原状。用户截图弹窗（EC046-FBA月订阅费 → 1122.01 应收—往来款）已复现。

## 〇、关键结论（先读）

1. **两域名并存**（同其它 tab）：`saasfcs.eccang.com`=新工程（配对主操作 expense/*、common/*），`fcs.eccang.com`=老工程（web/*：自动配对/下载/刷新/批量导入查询）。前缀 `https://<域名>/fcs/api/`。
2. **★费用项目配对的查询条件与映射字段跟其它 tab 完全不同**：下拉是"配置状态 / 费用名称 / 费用类型 / 金蝶费用项目编码和名称"，**没有**使用组织/创建时间/供应商状态那一套；列表映射字段是 `expenseName`/`expenseType`/`expenseCode` + 金蝶 `name`/`number`。
3. **配对保存体只有 `kdNumber`**（无 kdName，与供应商/产品配对一致、与仓库配对不同）：`{accountSetId,ecId,kdNumber}`，其中 `ecId`=费用项目行 id（数字字符串如 "46"），`kdNumber`=金蝶费用项目编码（如 1122.01）。
4. **查询条件下拉全部覆盖**（用户强调）：见 §1.2——配置状态（前端枚举）/费用名称（queryExpenseName）/费用类型（queryExpenseType）/金蝶费用项目（queryK3Expense），逐个点开实测。
5. **下拉均"一次性拉全量 + 前端本地过滤"**：费用名称、费用类型、金蝶费用项目输入关键字不发新请求（本次点开时业务请求数维持 8，新增请求均为 `prod-sensor.ecgtool.com` 埋点心跳，非业务）。
6. **批量导入单入口**：模版"批量导入金蝶费用项目配对.xlsx"，查询接口 `importType=EXPENSE`。
7. **导入异常能拿到明细文件**：`queryImportInfo` 的 `importErrorOssUrl` 即异常明细 xlsx 带签名链接，实测下载成功，内容已保存（见 §8）。★异常明细表头是"**易仓费用名称** | 金蝶费用项目编码 | 金蝶费用 | 备注"——按**名称**匹配（不是编码），与前几个 tab 的"易仓XX编码"表头不同。

---

## 一、查询条件（列表 + 各下拉）

### 1.1 列表主查询：`POST /fcs/api/expense/getFcsExpenseList`（saasfcs）
请求体：
```json
{"pageNo":1,"pageSize":20,"accountSetId":"663af71a38117c",
 "expenseTypeList":[],"expenseNameList":[],"numberList":[]}
```
- 点「搜索」、翻页、写操作后刷新都调它。
- 参数对应：费用类型 `expenseTypeList`、费用名称 `expenseNameList`、金蝶费用项目编码/名称 `numberList`。
- ⚠️ **没有** `timeSearchType`/`useOrgIdList`/状态等参数——费用项目配对查询维度比其它 tab 少。
- 响应 `data.records[]` 关键字段：
  - 易仓侧：`id`(=ecId, 如 "46")、`linkId`（配对后有值，取消配对用）、`platform`（amazon）、`expenseCode`（EC044）、`expenseName`（coupon优惠券）、`expenseType`（平台支出）、`dataSource`（Transaction报告）、`type`（coupon）、`description`、`valueField`（other transaction fees）。
  - 金蝶侧：`name`（金蝶费用项目名称，如"应收—往来款"）、`number`（金蝶费用项目编码，如"1122.01"）。
  - 状态：`matchStatus`（1 已配置/0 未配置）、`modifier`、`modifiyTime`、`fcsCreateTime`。

### 1.2 查询条件下拉全表（用户要求覆盖，逐个点开实测）

| 下拉 | 数据源 | 类型 | 详情 |
|---|---|---|---|
| 配置状态 | 前端固定枚举 | 枚举 | **已配置 / 未配置**，无业务接口（点开无新请求） |
| 费用名称 | `POST /fcs/api/common/queryExpenseName` body `{}`（saasfcs） | 接口 | 全量费用名称 `{value,text}`，如 `FBA库存报销-客户赔偿相关`、`销售佣金_01`、`FBA配送费_01` 等，多选+本地过滤 |
| 费用类型 | `POST /fcs/api/common/queryExpenseType` body `{}`（saasfcs） | 接口 | `data=[{value:平台收入,text:平台收入},{平台支出},{税费}]`，3 项多选 |
| 金蝶费用项目编码和名称 | `POST /fcs/api/common/queryK3Expense` body `{"accountSetId":"..."}`（saasfcs） | 接口 | 全量金蝶费用项目 `{value:编码,text:"编码 - 名称"}`，如 `FYXM01_SYS - 材料成本`、`6601.02 - 销售—业务招待费`；多选下拉、本地过滤（输入关键字不发新请求） |
| 自动配对开关 | `GET /fcs/api/web/autoMatchConfig/getAutoMatch?accountSetId=...&autoMatchModule=EXPENSE_MATCH`（老工程 fcs） | 接口 | 模块名 `EXPENSE_MATCH`（产品=PRODUCT_MATCH、仓库=WAREHOUSE_MATCH、供应商=SUPPLIER_MATCH、店铺对应模块另计） |

> 下拉组件为自定义多选 `checkbox + 全选`，搜索维度类下拉输入关键字不发请求，本地过滤。

---

## 二、下载金蝶业务资料

`POST /fcs/api/web/export/fcsExport`（老工程 fcs）——与其它 tab 完全复用。
请求体：`{"accountSetId":"663af71a38117c","exportTypes":["K3_COMPANY","K3_STORE","K3_SUPPLIER","K3_WAREHOUSES","K3_PRODUCTS","K3_EXPENSE"],"params":""}`
响应：`result`=异步导出任务 ID。一次导出 6 类金蝶基础资料（含 `K3_EXPENSE`）。

---

## 三、刷新金蝶业务资料

`POST /fcs/api/web/basicDataTask/syncBasicDataByAccountSetId`（老工程 fcs）——复用。
请求体：`{"accountSetId":"663af71a38117c"}`，异步任务。

---

## 四、取消配对（勾选平台/费用项目信息）

`POST /fcs/api/expense/cancelMatchK3Expense`（saasfcs，新工程）
请求体：`{"linkIds":["2133177746751401986"]}` —— 勾选行的 `linkId` 数组。
- 表格勾选框选中行后「取消配对」按钮由 disabled 变可用；点击**无确认弹窗**直接执行，执行后 matchStatus 回到未配置。
- 演示：配对后取消，把 EC046 恢复为未配置原状（未破坏演示数据）。

---

## 五、配对（金蝶费用项目信息从接口查）★用户重点

### 5.1 打开弹窗时加载金蝶费用项目列表
金蝶费用项目下拉数据源 = `POST /fcs/api/common/queryK3Expense` body `{"accountSetId":"..."}`（saasfcs），页面初始化已拉全量（见 §1.2），打开配对弹窗直接用缓存数据。
- 弹窗文案："以易仓基础资料为主进行配对"；左=易仓"费用项目"（如 `EC046-FBA月订阅费(平台店租)`）、右=金蝶"费用项目"（默认首项 `1122.01 - 应收—往来款`）。
- 下拉 `@e548 combobox` 为金蝶费用项目选择，本地过滤选中即可。

### 5.2 配对保存
`POST /fcs/api/expense/matchK3Expense`（saasfcs）
请求体：`{"accountSetId":"663af71a38117c","ecId":"46","kdNumber":"1122.01"}`
- `ecId`=费用项目行 id（数字字符串 "46"），`kdNumber`=金蝶费用项目编码（1122.01）。
- 实测：点确定后弹窗正常关闭，列表刷新为"已配置"（金蝶费用项目 1122.01、更新时间 20:29:42），无前端卡死现象（比供应商配对更顺畅）。
- 保存体只有 `kdNumber`，无 `kdName`（与仓库配对的 `{kdNumber,kdName}` 不同，注意区分）。

---

## 六、下载（导出当前筛选结果）

`POST /fcs/api/web/export/fcsExport`（老工程 fcs）——同"下载金蝶业务资料"接口，但 `exportTypes` 不同：
请求体：
```json
{"accountSetId":"663af71a38117c","exportTypes":["FCS_EXPENSE"],
 "params":"{\"accountSetId\":\"663af71a38117c\",\"expenseTypeList\":[],\"expenseNameList\":[],\"numberList\":[]}"}
```
- `exportTypes=["FCS_EXPENSE"]`（导出易仓费用项目列表，区别于"下载金蝶业务资料"的 `K3_EXPENSE`）。
- `params` 是当前查询条件 JSON 字符串化。返回异步任务 ID，去导出中心取文件。

---

## 七、批量导入（单入口）

「批量导入」按钮直接打开弹窗。弹窗：上传文件 → 下载模版 → 导入结果列表（序号/导入时间/导入人员/导入文件/导入状态/导入结果/导入异常/更新完成时间）。
规则文案：模版表头不可改/删；多次导入以最后 1 次为准；数据不完整去点"刷新金蝶业务资料"。

### 7.1 下载模版链接
`https://ec-listing-hk.oss-cn-hongkong.aliyuncs.com/k3CloudMatchImportTemplate/批量导入金蝶费用项目配对.xlsx` —— 香港 OSS 公开直链（与产品/仓库/供应商配对模版同域名、同路径模式，文件名按业务不同）。
> 说明：本次点"下载模版"触发浏览器下载（network 记录 200 GET），链接模式与前几个 tab 一致；未单独 curl 验证字节数（链接本身为公开直链）。

### 7.2 查询导入记录接口（用户给出 + 页面实测确认）
`POST https://fcs.eccang.com/fcs/api/web/export/queryImportInfo`（老工程 fcs）
请求头：`x-access-token` + `authorization`（会话 JWT，脱敏不落明文）；body `{"pageNo":1,"pageSize":20,"importType":"EXPENSE"}`。
响应 `result.records[]` 字段：`id`、`importFileName`、`importFileOssUrl`（导入文件）、`importStatus`（4=失败）、`importResult`（JSON 串 `{"totalNum","successNum","failNum"}`）、`importError`（如"系统异常"）、`importErrorOssUrl`（**异常明细文件**）、`importSuccessTime`、`creator`、`createTime`、`userId`。

### 7.3 上传提交接口（代码层确认，未实操抓包）
同其它 tab，老工程 `ImportController`（路径 `export`，`@CheckToken`）：
- `POST /fcs/api/web/export/exportMatch`：真正上传，`file` + `accountSetId` + `importType=EXPENSE`。
- `POST /fcs/api/web/export/importTemplate`：上传模板到 AliOSS 返回 URL。
- `importType` 走 `ImportTypeEnum` 校验（EXPENSE=费用项目配对；另有 LISTING/STORE/WAREHOUSE/SUPPLIER/ORG_STORE/WAREHOUSE_STORE）。
- 来源：老工程 `ec-fcs/docs/gateway/网关鉴权与批量导入.md` §2。页面实操上传未抓包，待样例文件实测。

### 7.4 按业务直接调用对照（费用项目配对）
将来"上传费用项目配对"两步走：①`exportMatch`（上传文件，importType=`EXPENSE`）→ ②`queryImportInfo`（查结果，importType=`EXPENSE`）；公共头 x-access-token + authorization（脱敏）、accountSetId=663af71a38117c、域名 fcs.eccang.com。调用序：模版(§7.1)→用户填→①上传→②查 importStatus/importResult。

---

## 八、导入异常明细文件（用户要求：能返回具体异常链接文件）★

`queryImportInfo` 响应里失败记录带 `importErrorOssUrl`——异常明细 xlsx 的带签名私有下载链接（域名 `ec-zt-sz-fcs.oss-cn-shenzhen.aliyuncs.com`，含 `Expires`/`OSSAccessKeyId`/`Signature`，有时效）。实测下载成功（HTTP 200，7.7KB）。

已抓取并保存异常明细（工作区 `` 下）：

| 文件 | 来源记录 | 状态 | 异常内容 |
|---|---|---|---|
| `导入异常明细-费用项目配对-20261216-202543.xlsx` | `批量导入金蝶费用项目配对.xlsx`，`{"totalNum":1,"successNum":0,"failNum":1}`，importError="系统异常" | 导入失败 | 表头 + 1 行：易仓费用名称 FBA销售佣金 / 金蝶费用项目编码 CUST0001 / 金蝶费用 平台支出-FBA销售佣金，备注"**易仓费用名称匹配数据为空**" |

异常明细表头固定：**易仓费用名称 | 金蝶费用项目编码 | 金蝶费用 | 备注**（具体失败原因）。
> ⚠️ 与前几个 tab 不同：这里是"易仓费用**名称**"（按名称匹配），不是"易仓XX**编码**"。
> 说明：签名链接会过期，最终以页面 `queryImportInfo` 实时返回的 `importErrorOssUrl` 为准；本报告保存的是 2026-12-16 实测可下载的副本。

---

## 九、接口速查表（费用项目配对，去重）

| # | 操作 | 方法 | 路径 | 域名 |
|---|---|---|---|---|
| 1 | 列表查询 | POST | /expense/getFcsExpenseList | saasfcs |
| 2 | 费用名称下拉 | POST | /common/queryExpenseName | saasfcs |
| 3 | 费用类型下拉 | POST | /common/queryExpenseType | saasfcs |
| 4 | 金蝶费用项目下拉（配对弹窗+筛选） | POST | /common/queryK3Expense | saasfcs |
| 5 | 自动配对配置 | GET | /web/autoMatchConfig/getAutoMatch?autoMatchModule=EXPENSE_MATCH | fcs |
| 6 | 下载金蝶业务资料 | POST | /web/export/fcsExport（K3_*） | fcs |
| 7 | 刷新金蝶业务资料 | POST | /web/basicDataTask/syncBasicDataByAccountSetId | fcs |
| 8 | 取消配对 | POST | /expense/cancelMatchK3Expense | saasfcs |
| 9 | 配对费用项目 | POST | /expense/matchK3Expense | saasfcs |
| 10 | 下载（导出筛选结果） | POST | /web/export/fcsExport（FCS_EXPENSE） | fcs |
| 11 | 查询批量导入记录 | POST | /web/export/queryImportInfo（EXPENSE） | fcs |
| 12 | 上传导入文件（代码层） | POST | /web/export/exportMatch | fcs |
| 13 | 上传模板（代码层） | POST | /web/export/importTemplate | fcs |

> 域名前缀 `https://<域名>/fcs/api/...`，saasfcs=新工程、fcs=老工程。

## 十、观察与待验证

- 费用项目配对的查询维度与其它 4 个 tab 明显不同：只有配置状态/费用名称/费用类型/金蝶费用项目，无使用组织/创建时间/状态——调用列表接口时勿套用其它 tab 的参数。
- 配对保存体 `{accountSetId,ecId,kdNumber}` **无 kdName**（与仓库配对不同）；`ecId` 是数字字符串（如 "46"），不同于产品/供应商配对的雪花 ID。
- 配对弹窗本次提交顺畅（无供应商配对那种 loading 卡死），以列表 matchStatus 为准。
- 异常明细表头为"易仓费用名称"（按名称匹配），非"易仓XX编码"，这是费用项目配对特有。
- multipart 上传接口（exportMatch/importTemplate）来自代码层，页面实操未抓包。
- 模版链接本次只点了下载（network 200 GET），未单独 curl 验证字节数（链接模式与前几个 tab 一致）。
- 演示在 qiwai 演示账套，配对后已取消恢复未配置原状，未破坏业务数据；所有凭据脱敏，中间抓包文件已清理。

---

## 十一、五个配对 tab 对照总表（收官汇总）

| 配对 tab | 列表接口 | 配对保存 | 取消配对 | exportTypes(导出) | importType | 配对弹窗数据源 | 保存体字段 |
|---|---|---|---|---|---|---|---|
| 店铺 | /store/getFcsStoreList | /store/matchK3Store | /store/cancelMatchK3Store | FCS_STORE | STORE | queryK3Store | accountSetId,ecId,kdNumber,kdName? |
| 产品 | /listing/getFcsListingList | /listing/matchK3Listing | /listing/cancelMatchK3Listing | FCS_PRODUCTS | LISTING | queryK3Product | accountSetId,ecId,kdNumber |
| 仓库 | /warehouses/getFcsWarehousesList | /warehouses/matchK3Warehouses | /warehouses/cancelMatchK3Warehouses | FCS_WAREHOUSES | WAREHOUSE | queryK3Warehouse | accountSetId,ecId,kdNumber,**kdName** |
| 供应商 | /supplier/getFcsSupplierList | /supplier/matchK3Supplier | /supplier/cancelMatchK3Supplier | FCS_SUPPLIER | SUPPLIER | queryK3Supplier | accountSetId,ecId,kdNumber |
| 费用项目 | /expense/getFcsExpenseList | /expense/matchK3Expense | /expense/cancelMatchK3Expense | FCS_EXPENSE | EXPENSE | queryK3Expense | accountSetId,ecId,kdNumber |

> ⚠️ 店铺配对保存体是否含 kdName 未在本次复核，按早期记录标注"?"，调用前以实际抓包为准；其余 4 个已本次确认。前缀 `https://<域名>/fcs/api/`，配对主操作在 saasfcs 新工程、web/* 在 fcs 老工程。
