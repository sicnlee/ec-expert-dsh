# 云星空配对 — 供应商配对：逐操作接口记录

> **包内运行时契约（kingdee-compass / F 域）**：本文件归属 `ec-yecai-center` 专家团金蝶云星空域，由 `yecai-kingdee-representative` 承接。`<entryId>` 为原实操入口占位，文中账套 / 单据 / 任务编号均为演示数据，不代表当前租户；写操作（推送金蝶、删除金蝶单据、配对 / 取消配对、自动配对开关、批量导入）必须先说明影响面并二次确认。凭据一律经 `skills/yecai-routing/scripts/yecai_secure_call.py` 注入，任何情况下不得把真实 token / 密码 / 密钥写入对话、日志或交付物。

> 来源：易仓 ERP「金蝶云星空 - qiwai」页面（财务 → 云星空配对 → 供应商配对 tab）逐项实操捕获。
> 页面 URL：`https://home.eccang.com/entry/<entryId>/ERP/fms#/kingdee/starry-sky-match`（如意版演示环境）。
> 捕获方式：浏览器网络请求录制（bsk debug + network），请求/响应体脱敏（JWT/密钥不落明文）。记录时间：2026-12-16。
> 账套：`accountSetId=663af71a38117c`（qiwai）——与店铺/仓库配对同账套。
> 演示数据：供应商"星鸿电子科技有限公司"（编码 FS20250313001），配对金蝶供应商 003-阳江市欢鸿五金有限公司；演示后已取消配对恢复未配置原状。

## 〇、关键结论（先读）

1. **两域名并存**（同其它 tab）：`saasfcs.eccang.com`=新工程（配对主操作 supplier/*、common/*），`fcs.eccang.com`=老工程（web/*：自动配对/下载/刷新/批量导入查询）。前缀 `https://<域名>/fcs/api/`。
2. **供应商配对保存体只有 `kdNumber`**（无 kdName，与产品配对一致、与仓库配对不同）：`{accountSetId,ecId,kdNumber}`。
3. **查询条件下拉全部覆盖**（用户强调）：见 §1.2——配置状态/金蝶供应商编码名称/供应商编码名称/供应商状态/使用组织/创建时间，每个都标了数据源或枚举来源。
4. **下拉均"一次性拉全量 + 前端本地过滤"**：金蝶供应商、供应商编码等输入关键字不发新请求，数据在页面初始化时拉取。
5. **批量导入单入口**：模版"批量导入金蝶供应商配对.xlsx"，查询接口 `importType=SUPPLIER`。
6. **导入异常能拿到明细文件**：`queryImportInfo` 的 `importErrorOssUrl` 即异常明细 xlsx 带签名链接，实测下载成功，内容已保存（见 §8）。

---

## 一、查询条件（列表 + 各下拉）

### 1.1 列表主查询：`POST /fcs/api/supplier/getFcsSupplierList`（saasfcs）
请求体：
```json
{"pageNo":1,"pageSize":20,"accountSetId":"663af71a38117c",
 "timeSearchType":"1","useOrgIdList":[],"numberList":[],
 "supplierCodeList":[],"supplierStatusList":[]}
```
- 点「搜索」、翻页、写操作后刷新都调它。
- 参数对应：金蝶供应商编码/名称 `numberList`、供应商编码/名称 `supplierCodeList`、供应商状态 `supplierStatusList`、使用组织 `useOrgIdList`、创建时间类型 `timeSearchType`（1 创建/2 更新/3 操作）。
- 响应 `data.records[]` 关键字段：`id`(=ecId)、`linkId`（配对后有值，取消配对用）、`supplierCode`/`supplierName`（易仓编码/名称）、`name`/`number`（金蝶供应商名称/编码）、`supplierStatus`（0 正式/1 草稿/2 待审核/3 暂停）、`supplierType`、`supplierIsNet`（是否网采）、`accountType`（结算方式）、`payType`（支付方式）、`supplierTeamworkType`（合作类型）、`supplierDevelopName`（开发负责人）、`documentStatus`/`forbidStatus`（数据/禁用状态）、`useOrgList`、`matchStatus`（1 已配置/0 未配置）、`supplierAddTime`/`fcsCreateTime` 等。

### 1.2 查询条件下拉全表（用户要求覆盖，逐个点开实测）

| 下拉 | 数据源 | 类型 | 详情 |
|---|---|---|---|
| 配置状态 | 前端固定枚举 | 枚举 | **已配置 / 未配置**，无业务接口（点开无新请求） |
| 金蝶供应商编码和供应商名称 | `POST /fcs/api/common/queryK3Supplier` body `{"accountSetId":"..."}`（saasfcs） | 接口 | 全量金蝶供应商 `{value:编码,text:"编码 - 名称"}`，如 `003 - 阳江市欢鸿五金有限公司`、`016 - 珠海小猴科技有限公司`；多选下拉、本地过滤（输入关键字不发新请求） |
| 供应商编码和供应商名称 | `POST /fcs/api/common/querySupplier` body `{"accountSetId":"..."}`（saasfcs） | 接口 | 易仓供应商 `{value:编码,text:"编码 - 名称"}`，本账套 2 条：`20260706ZXOI - 1gggg`、`FS20250313001 - 星鸿电子科技有限公司` |
| 供应商状态 | `GET /fcs/api/common/queryBasicDataStatus?statusCode=supplierStatus`（saasfcs） | 接口 | `data=[{value:0,text:正式供应商},{1,草稿},{2,待审核},{3,暂停供应商}]`，多选 |
| 使用组织 | `POST /fcs/api/common/queryK3Company`（saasfcs，与店铺配对同源） | 接口 | 组织列表 `{value,text}`（页面显示如"上海器外文化科技有限公司"）。⚠️ 本次未在独立抓包中捕获请求体（debug 启动前初始化加载），按同源 + 页面选项确认，待后续独立抓包补证 |
| 创建/更新时间/操作时间 | 前端固定枚举 | 枚举 | 创建时间 / 更新时间 / 操作时间，对应列表 `timeSearchType` 1/2/3，配开始/结束日期，无下拉数据接口 |
| 自动配对开关 | `GET /fcs/api/web/autoMatchConfig/getAutoMatch?accountSetId=...&autoMatchModule=SUPPLIER_MATCH`（老工程 fcs） | 接口 | `result:{autoMatch:0}`（模块名 `SUPPLIER_MATCH`，产品= PRODUCT_MATCH、仓库= WAREHOUSE_MATCH） |

> 下拉组件为自定义多选 `checkbox + 全选`，搜索维度类下拉输入关键字不发请求，本地过滤。

---

## 二、下载金蝶业务资料

`POST /fcs/api/web/export/fcsExport`（老工程 fcs）——与其它 tab 完全复用。
请求体：`{"accountSetId":"663af71a38117c","exportTypes":["K3_COMPANY","K3_STORE","K3_SUPPLIER","K3_WAREHOUSES","K3_PRODUCTS","K3_EXPENSE"],"params":""}`
响应：`result`=异步导出任务 ID。一次导出 6 类金蝶基础资料。

---

## 三、刷新金蝶业务资料

`POST /fcs/api/web/basicDataTask/syncBasicDataByAccountSetId`（老工程 fcs）——复用。
请求体：`{"accountSetId":"663af71a38117c"}`，异步任务（响应无 result）。

---

## 四、取消配对（勾选供应商信息）

`POST /fcs/api/supplier/cancelMatchK3Supplier`（saasfcs，新工程）
请求体：`{"linkIds":["2133174488691552258"]}` —— 勾选行的 `linkId` 数组。
- 表格勾选框选中行后「取消配对」按钮由 disabled 变可用；点击**无确认弹窗**直接执行，执行后 matchStatus 回到未配置。
- 演示：配对后取消，把星鸿电子恢复为未配置原状（未破坏演示数据）。

---

## 五、配对（金蝶供应商信息从接口查）★用户重点

### 5.1 打开弹窗时加载金蝶供应商列表
金蝶供应商下拉数据源 = `POST /fcs/api/common/queryK3Supplier` body `{"accountSetId":"..."}`（saasfcs），页面初始化已拉全量（见 §1.2），打开配对弹窗直接用缓存数据。
- 弹窗文案："以易仓基础资料为主进行配对"；左=易仓"供应商信息"（如 `FS20250313001-星鸿电子科技有限公司`）、右=金蝶"供应商信息"（默认首项 `003 - 阳江市欢鸿五金有限公司`）。
- 下拉 `@e225 combobox` 为金蝶供应商选择，本地过滤选中即可。

### 5.2 配对保存
`POST /fcs/api/supplier/matchK3Supplier`（saasfcs）
请求体：`{"accountSetId":"663af71a38117c","ecId":"1900013957156757505","kdNumber":"003"}`
- `ecId`=供应商行 id，`kdNumber`=金蝶供应商编码。
- ⚠️ 实测：点确定后前端弹窗一度卡在"loading 确定"且字段重置为"--/请选择"，但**后台请求已返回 200、列表刷新为"已配置"（金蝶供应商 003、更新时间 20:16:45）**——属前端状态显示滞后，配对实际成功。提交值无前置空格。
- 保存体只有 `kdNumber`，无 `kdName`（与仓库配对的 `{kdNumber,kdName}` 不同，注意区分）。

---

## 六、下载（导出当前筛选结果）

`POST /fcs/api/web/export/fcsExport`（老工程 fcs）——同"下载金蝶业务资料"接口，但 `exportTypes` 不同：
请求体：
```json
{"accountSetId":"663af71a38117c","exportTypes":["FCS_SUPPLIER"],
 "params":"{\"accountSetId\":\"663af71a38117c\",\"timeSearchType\":\"1\",\"useOrgIdList\":[],\"numberList\":[],\"supplierCodeList\":[],\"supplierStatusList\":[]}"}
```
- `exportTypes=["FCS_SUPPLIER"]`（导出易仓供应商列表，区别于"下载金蝶业务资料"的 `K3_SUPPLIER`）。
- `params` 是当前查询条件 JSON 字符串化。返回异步任务 ID，去导出中心取文件。

---

## 七、批量导入（单入口）

「批量导入」按钮直接打开弹窗。弹窗：上传文件 → 下载模版 → 导入结果列表（序号/导入时间/导入人员/导入文件/导入状态/导入结果/导入异常/更新完成时间）。
规则文案：模版表头不可改/删；多次导入以最后 1 次为准；数据不完整去点"刷新金蝶业务资料"。

### 7.1 下载模版链接（实测可下载）
`https://ec-listing-hk.oss-cn-hongkong.aliyuncs.com/k3CloudMatchImportTemplate/批量导入金蝶供应商配对.xlsx` —— ✅ HTTP 200，8.8KB，公开直链（香港 OSS，与产品/仓库配对模版同域名；点击后 network 先 200 后 ERR_ABORTED 属浏览器下载中断正常现象）。

### 7.2 查询导入记录接口（用户给出 + 页面实测确认）
`POST https://fcs.eccang.com/fcs/api/web/export/queryImportInfo`（老工程 fcs）
请求头：`x-access-token` + `authorization`（会话 JWT，脱敏不落明文）；body `{"pageNo":1,"pageSize":20,"importType":"SUPPLIER"}`。
响应 `result.records[]` 字段：`id`、`importFileName`、`importFileOssUrl`（导入文件）、`importStatus`（4=失败）、`importResult`（JSON 串 `{"totalNum","successNum","failNum"}`）、`importError`（如"系统异常"）、`importErrorOssUrl`（**异常明细文件**）、`importSuccessTime`、`creator`、`createTime`、`userId`。

### 7.3 上传提交接口（代码层确认，未实操抓包）
同其它 tab，老工程 `ImportController`（路径 `export`，`@CheckToken`）：
- `POST /fcs/api/web/export/exportMatch`：真正上传，`file` + `accountSetId` + `importType=SUPPLIER`。
- `POST /fcs/api/web/export/importTemplate`：上传模板到 AliOSS 返回 URL。
- `importType` 走 `ImportTypeEnum` 校验（SUPPLIER=供应商配对；另有 LISTING/STORE/WAREHOUSE/EXPENSE/ORG_STORE/WAREHOUSE_STORE）。
- 来源：老工程 `ec-fcs/docs/gateway/网关鉴权与批量导入.md` §2。页面实操上传未抓包，待样例文件实测。

### 7.4 按业务直接调用对照（供应商配对）
将来"上传供应商配对"两步走：①`exportMatch`（上传文件，importType=`SUPPLIER`）→ ②`queryImportInfo`（查结果，importType=`SUPPLIER`）；公共头 x-access-token + authorization（脱敏）、accountSetId=663af71a38117c、域名 fcs.eccang.com。调用序：模版(§7.1)→用户填→①上传→②查 importStatus/importResult。

---

## 八、导入异常明细文件（用户要求：能返回具体异常链接文件）★

`queryImportInfo` 响应里失败记录带 `importErrorOssUrl`——异常明细 xlsx 的带签名私有下载链接（域名 `ec-zt-sz-fcs.oss-cn-shenzhen.aliyuncs.com`，含 `Expires`/`OSSAccessKeyId`/`Signature`，有时效）。实测下载成功（HTTP 200）。

已抓取并保存异常明细（工作区 `` 下）：

| 文件 | 来源记录 | 状态 | 异常内容 |
|---|---|---|---|
| `导入异常明细-供应商配对-20261216-201115.xlsx` | `批量导入金蝶供应商配对.xlsx`，`{"totalNum":1,"successNum":0,"failNum":1}`，importError="系统异常" | 导入失败 | 表头 + 1 行：易仓供应商编码 dingyin123 / 金蝶供应商编码 VEN00001 / 美华公司，备注"**易仓供应商编码匹配数据为空**" |

异常明细表头固定：易仓供应商编码 | 金蝶供应商编码 | 金蝶供应商名称 | 备注（具体失败原因）。
> 说明：签名链接会过期，最终以页面 `queryImportInfo` 实时返回的 `importErrorOssUrl` 为准；本报告保存的是 2026-12-16 实测可下载的副本。

---

## 九、接口速查表（供应商配对，去重）

| # | 操作 | 方法 | 路径 | 域名 |
|---|---|---|---|---|
| 1 | 列表查询 | POST | /supplier/getFcsSupplierList | saasfcs |
| 2 | 金蝶供应商下拉（配对弹窗+筛选） | POST | /common/queryK3Supplier | saasfcs |
| 3 | 供应商编码/名称下拉 | POST | /common/querySupplier | saasfcs |
| 4 | 供应商状态下拉 | GET | /common/queryBasicDataStatus?statusCode=supplierStatus | saasfcs |
| 5 | 使用组织下拉 | POST | /common/queryK3Company（同源推断） | saasfcs |
| 6 | 自动配对配置 | GET | /web/autoMatchConfig/getAutoMatch?autoMatchModule=SUPPLIER_MATCH | fcs |
| 7 | 下载金蝶业务资料 | POST | /web/export/fcsExport（K3_*） | fcs |
| 8 | 刷新金蝶业务资料 | POST | /web/basicDataTask/syncBasicDataByAccountSetId | fcs |
| 9 | 取消配对 | POST | /supplier/cancelMatchK3Supplier | saasfcs |
| 10 | 配对供应商 | POST | /supplier/matchK3Supplier | saasfcs |
| 11 | 下载（导出筛选结果） | POST | /web/export/fcsExport（FCS_SUPPLIER） | fcs |
| 12 | 查询批量导入记录 | POST | /web/export/queryImportInfo（SUPPLIER） | fcs |
| 13 | 上传导入文件（代码层） | POST | /web/export/exportMatch | fcs |
| 14 | 上传模板（代码层） | POST | /web/export/importTemplate | fcs |

> 域名前缀 `https://<域名>/fcs/api/...`，saasfcs=新工程、fcs=老工程。

## 十、观察与待验证

- 配对保存体 `{accountSetId,ecId,kdNumber}` **无 kdName**（与仓库配对不同），调用时勿多传。
- 配对弹窗点确定后前端可能短时卡在"loading/字段重置"，只要 `matchK3Supplier` 返回 200 即配对成功，以列表 matchStatus 为准，不要重复点提交。
- 使用组织下拉数据源（queryK3Company）本次未在独立抓包中捕获请求体，按页面选项 + 同源确认；待后续独立抓包补证。
- multipart 上传接口（exportMatch/importTemplate）来自代码层，页面实操未抓包。
- 演示在 qiwai 演示账套，配对后已取消恢复未配置原状，未破坏业务数据；所有凭据脱敏，中间抓包文件已清理。
