# 云星空配对 — 仓库配对：逐操作接口记录

> **包内运行时契约（kingdee-compass / F 域）**：本文件归属 `ec-yecai-center` 专家团金蝶云星空域，由 `yecai-kingdee-representative` 承接。`<entryId>` 为原实操入口占位，文中账套 / 单据 / 任务编号均为演示数据，不代表当前租户；写操作（推送金蝶、删除金蝶单据、配对 / 取消配对、自动配对开关、批量导入）必须先说明影响面并二次确认。凭据一律经 `skills/yecai-routing/scripts/yecai_secure_call.py` 注入，任何情况下不得把真实 token / 密码 / 密钥写入对话、日志或交付物。

> 来源：易仓 ERP「金蝶云星空 - qiwai」页面（财务 → 云星空配对 → 仓库配对 tab）逐项实操捕获。
> 页面 URL：`https://home.eccang.com/entry/<entryId>/ERP/fms#/kingdee/starry-sky-match`（如意版演示环境）。
> 捕获方式：浏览器网络请求录制（bsk debug + network），请求/响应体脱敏（JWT/密钥不落明文）。记录时间：2026-12-16。
> 账套：`accountSetId=663af71a38117c`（qiwai）——与店铺配对同账套，产品配对是欣博跃另一账套。
> 演示数据：仓库 TSTEST（编码 4PX_ASSWE），配对金蝶仓库 001-昆山宣创组装；演示后已取消配对恢复未配置原状。

## 〇、关键结论（先读）

1. **两域名并存**（同店铺/产品配对）：`saasfcs.eccang.com`=新工程（配对主操作 warehouses/*、common/*），`fcs.eccang.com`=老工程（web/*：下载/刷新/自动配对/批量导入查询）。前缀 `https://<域名>/fcs/api/`。
2. **仓库配对的金蝶侧叫"仓库"**，字段用 `kdNumber`（编码）+ `kdName`（名称）——**比店铺/产品配对多一个 kdName**，保存体是 `{accountSetId,ecId,kdNumber,kdName}`。
3. **查询条件下拉全部覆盖**（用户强调）：见 §1.2——配置状态/运营类型/金蝶仓库/仓库编码/仓库状态/使用组织/是否多组织/创建时间，每个都标了数据源或枚举来源。
4. **下拉均"一次性拉全量 + 前端本地过滤"**：金蝶仓库、仓库编码、使用组织等输入关键字**不触发**新请求（实测输入"昆山"请求数不变），数据在弹窗打开/页面初始化时拉取。
5. **批量导入单入口**（不像店铺配对三入口）：模版"批量导入金蝶仓库配对.xlsx"，查询接口 `importType=WAREHOUSE`。
6. **导入异常能拿到明细文件**：`queryImportInfo` 的 `importErrorOssUrl` 即异常明细 xlsx 带签名链接，实测下载成功，内容已保存（见 §8）。

---

## 一、查询条件（列表 + 各下拉）

### 1.1 列表主查询：`POST /fcs/api/warehouses/getFcsWarehousesList`（saasfcs）
请求体：
```json
{"pageNo":1,"pageSize":20,"accountSetId":"663af71a38117c",
 "timeSearchType":"1","warehouseStatusList":[],"useOrgTypeList":[],
 "useOrgIdList":[],"numberList":[],"warehouseCodeList":[]}
```
- 点「搜索」、翻页、写操作后刷新都调它。
- 参数对应：仓库状态 `warehouseStatusList`、是否多组织 `useOrgTypeList`、使用组织 `useOrgIdList`、金蝶仓库编码/名称 `numberList`、仓库编码/名称 `warehouseCodeList`、创建时间类型 `timeSearchType`（1 创建/2 更新/3 操作）。
- 响应 `data.records[]` 关键字段：`id`(=ecId)、`linkId`（配对后有值，取消配对用）、`warehouseCode`/`warehouseDesc`（易仓编码/名称）、`name`/`number`（金蝶仓库名称/编码）、`warehouseType`、`warehouseStatus`、`useOrgList`/`useOrgType`、`stockProperty`、`documentStatus`/`forbidStatus`、`warehouseVirtual`、`spWarehouseDesc`（服务商仓库）、`matchStatus`（1 已配置/0 未配置）、`warehouseAddTime`/`fcsCreateTime` 等。

### 1.2 查询条件下拉全表（用户要求覆盖，逐个点开实测）

| 下拉 | 数据源 | 类型 | 详情 |
|---|---|---|---|
| 配置状态 | 前端固定枚举 | 枚举 | **已配置 / 未配置**，无接口（点开无新请求） |
| 运营类型 | `GET /fcs/api/common/queryWarehouseVirtual`（saasfcs） | 接口 | `data=[{value:0,text:自营},{1,第三方}]` |
| 金蝶仓库编码和金蝶仓库名称 | `POST /fcs/api/common/queryK3Warehouse` body `{"accountSetId":"..."}`（saasfcs） | 接口 | 全量金蝶仓库 `{value:编码,text:"编码 - 名称"}`，如 `001 - 昆山宣创组装`；多选下拉、本地过滤（实测输入"昆山"只出匹配项，无新请求） |
| 仓库编码和仓库名称 | `POST /fcs/api/common/queryWarehouse` body `{"accountSetId":"..."}`（saasfcs） | 接口 | 易仓仓库 `{value:编码,text:"编码 - 名称"}`，本账套 1 条 `4PX_ASSWE - TSTEST` |
| 仓库状态 | `GET /fcs/api/common/queryBasicDataStatus?statusCode=warehouseStatus`（saasfcs） | 接口 | `data=[{value:0,text:不可用},{1,可用},{-1,已废弃}]`，多选 |
| 使用组织 | `POST /fcs/api/common/queryK3Company`（saasfcs，与店铺配对筛选框结算组织同源） | 接口 | 组织列表 `{value,text}`（如 `100 - 上海器外文化科技有限公司`…`106`），number+name 格式。⚠️ 本次从页面实测选项确认，接口在 debug 启动前初始化加载、未单独抓到请求体，按同源推断，待后续独立抓包补证 |
| 是否多组织 | `GET /fcs/api/common/queryUseOrgType`（saasfcs） | 接口 | `data=[{value:0,text:无组织},{1,单组织},{2,多组织}]`，多选 |
| 创建/更新时间/操作时间 | 前端固定枚举 | 枚举 | 创建时间 / 更新时间 / 操作时间，对应列表 `timeSearchType` 1/2/3，配开始/结束日期，无下拉数据接口 |
| 自动配对开关 | `GET /fcs/api/web/autoMatchConfig/getAutoMatch?accountSetId=...&autoMatchModule=WAREHOUSE_MATCH`（老工程 fcs） | 接口 | `result:{autoMatch:0}`（模块名 `WAREHOUSE_MATCH`，产品配对是 `PRODUCT_MATCH`） |
| 是否多组织判断 | `POST /fcs/api/warehouses/existMoreUsg` body `{"accountSetIdList":["663af71a38117c"]}`（saasfcs） | 接口 | 响应 bool（本账套 false），控制"使用组织"是否多选展示 |

> 下拉组件为自定义多选 `checkbox + 全选`，搜索维度类下拉输入关键字不发请求，本地过滤。

---

## 二、下载金蝶业务资料

`POST /fcs/api/web/export/fcsExport`（老工程 fcs）——与店铺/产品配对完全复用。
请求体：`{"accountSetId":"663af71a38117c","exportTypes":["K3_COMPANY","K3_STORE","K3_SUPPLIER","K3_WAREHOUSES","K3_PRODUCTS","K3_EXPENSE"],"params":""}`
响应：`result`=异步导出任务 ID。一次导出 6 类金蝶基础资料。触发后右上角弹"下载文件准备完成/导出中心在此"引导气泡。

---

## 三、刷新金蝶业务资料

`POST /fcs/api/web/basicDataTask/syncBasicDataByAccountSetId`（老工程 fcs）——复用。
请求体：`{"accountSetId":"663af71a38117c"}`，异步任务（响应无 result）。

---

## 四、取消配对（勾选仓库信息）

`POST /fcs/api/warehouses/cancelMatchK3Warehouses`（saasfcs，新工程）
请求体：`{"linkIds":["2133171703585615874"]}` —— 勾选行的 `linkId` 数组。
- 表格勾选框选中行后「取消配对」按钮由 disabled 变可用；点击**无确认弹窗**直接执行，执行后列表刷新、matchStatus 回到未配置。
- 演示：配对后取消，把 TSTEST 恢复为未配置原状（未破坏演示数据）。

---

## 五、配对（金蝶仓库信息从接口查）★用户重点

### 5.1 打开弹窗时加载金蝶仓库列表
金蝶仓库下拉数据源 = `POST /fcs/api/common/queryK3Warehouse` body `{"accountSetId":"..."}`（saasfcs），页面初始化已拉全量（见 §1.2），打开配对弹窗直接用缓存数据。
- 弹窗文案："以易仓基础资料为主进行配对"；左=易仓"仓库信息"（如 `4PX_ASSWE-TSTEST`）、右=金蝶"仓库信息"（如 `001 - 昆山宣创组装`）。
- ⚠️ 实测：弹窗默认已选中首项 `001 - 昆山宣创组装`（与用户截图一致）；点下拉组合框输入关键字本地过滤即可选中其它仓库。

### 5.2 配对保存
`POST /fcs/api/warehouses/matchK3Warehouses`（saasfcs）
请求体：`{"accountSetId":"663af71a38117c","ecId":"2002932103416565761","kdNumber":"001","kdName":"昆山宣创组装"}`
- `ecId`=仓库行 id，`kdNumber`=金蝶仓库编码，`kdName`=金蝶仓库名称（**仓库配对独有 kdName 字段**，店铺/产品配对保存体无此项）。
- 实测保存成功：列表变更"已配置"、金蝶仓库信息刷新为 `昆山宣创组装/001`、更新时间 2026-12-16 20:05:41。

---

## 六、下载（导出当前筛选结果）

`POST /fcs/api/web/export/fcsExport`（老工程 fcs）——与"下载金蝶业务资料"同接口，但 `exportTypes` 不同：
请求体：
```json
{"accountSetId":"663af71a38117c","exportTypes":["FCS_WAREHOUSES"],
 "params":"{\"accountSetId\":\"663af71a38117c\",\"timeSearchType\":\"1\",\"warehouseStatusList\":[],\"useOrgTypeList\":[],\"useOrgIdList\":[],\"numberList\":[],\"warehouseCodeList\":[]}"}
```
- `exportTypes=["FCS_WAREHOUSES"]`（导出易仓仓库列表，区别于"下载金蝶业务资料"的 `K3_WAREHOUSES`）。
- `params` 是当前查询条件 JSON 字符串化。返回异步任务 ID，去导出中心取文件（弹"仓库配对"下载完成提示）。

---

## 七、批量导入（单入口）

「批量导入」按钮直接打开弹窗（不像店铺配对三入口下拉）。弹窗：上传文件 → 下载模版 → 导入结果列表（序号/导入时间/导入人员/导入文件/导入状态/导入结果/导入异常/更新完成时间）。
规则文案：模版表头不可改/删；多次导入以最后 1 次为准；数据不完整去点"刷新金蝶业务资料"。

### 7.1 下载模版链接（实测可下载）
`https://ec-listing-hk.oss-cn-hongkong.aliyuncs.com/k3CloudMatchImportTemplate/批量导入金蝶仓库配对.xlsx` —— ✅ HTTP 200，8.8KB，公开直链（香港 OSS，与产品配对模版同域名；点击下载时 network 先 200 后 ERR_ABORTED 属浏览器下载中断正常现象）。

### 7.2 查询导入记录接口（用户给出 + 页面实测确认）
`POST https://fcs.eccang.com/fcs/api/web/export/queryImportInfo`（老工程 fcs）
请求头：`x-access-token` + `authorization`（会话 JWT，脱敏不落明文）；body `{"pageNo":1,"pageSize":20,"importType":"WAREHOUSE"}`。
响应 `result.records[]` 字段：`id`、`importFileName`、`importFileOssUrl`（导入文件）、`importStatus`（4=失败）、`importResult`（JSON 串 `{"totalNum","successNum","failNum"}`）、`importError`（如"系统异常"）、`importErrorOssUrl`（**异常明细文件**）、`importSuccessTime`、`creator`、`createTime`、`userId`。

### 7.3 上传提交接口（代码层确认，未实操抓包）
同店铺/产品配对，老工程 `ImportController`（路径 `export`，`@CheckToken`）：
- `POST /fcs/api/web/export/exportMatch`：真正上传，`file` + `accountSetId` + `importType=WAREHOUSE`。
- `POST /fcs/api/web/export/importTemplate`：上传模板到 AliOSS 返回 URL。
- `importType` 走 `ImportTypeEnum` 校验（WAREHOUSE=仓库配对；另有 LISTING/STORE/SUPPLIER/EXPENSE/ORG_STORE/WAREHOUSE_STORE）。
- 来源：老工程 `ec-fcs/docs/gateway/网关鉴权与批量导入.md` §2。页面实操上传未抓包，待样例文件实测。

### 7.4 按业务直接调用对照（仓库配对）
将来"上传仓库配对"两步走：①`exportMatch`（上传文件，importType=`WAREHOUSE`）→ ②`queryImportInfo`（查结果，importType=`WAREHOUSE`）；公共头 x-access-token + authorization（脱敏）、accountSetId=663af71a38117c、域名 fcs.eccang.com。调用序：模版(§7.1)→用户填→①上传→②查 importStatus/importResult。

---

## 八、导入异常明细文件（用户要求：能返回具体异常链接文件）★

`queryImportInfo` 响应里失败/部分成功记录带 `importErrorOssUrl`——异常明细 xlsx 的带签名私有下载链接（域名 `ec-zt-sz-fcs.oss-cn-shenzhen.aliyuncs.com`，含 `Expires`/`OSSAccessKeyId`/`Signature`，有时效）。实测下载成功（HTTP 200）。

已抓取并保存异常明细（工作区 `` 下）：

| 文件 | 来源记录 | 状态 | 异常内容 |
|---|---|---|---|
| `导入异常明细-仓库配对-20261216-195726.xlsx` | `批量导入金蝶仓库配对.xlsx`，`{"totalNum":1,"successNum":0,"failNum":1}`，importError="系统异常" | 导入失败 | 表头 + 1 行：易仓仓库编码 CNNT01 / 金蝶仓库编码 CK002 / 手机半成品仓，备注"**易仓仓库编码匹配数据为空**" |

异常明细表头固定：易仓仓库编码 | 金蝶仓库编码 | 金蝶仓库名称 | 备注（具体失败原因）。
> 说明：签名链接会过期，最终以页面 `queryImportInfo` 实时返回的 `importErrorOssUrl` 为准；本报告保存的是 2026-12-16 实测可下载的副本。

---

## 九、接口速查表（仓库配对，去重）

| # | 操作 | 方法 | 路径 | 域名 |
|---|---|---|---|---|
| 1 | 列表查询 | POST | /warehouses/getFcsWarehousesList | saasfcs |
| 2 | 仓库状态下拉 | GET | /common/queryBasicDataStatus?statusCode=warehouseStatus | saasfcs |
| 3 | 运营类型下拉 | GET | /common/queryWarehouseVirtual | saasfcs |
| 4 | 是否多组织下拉 | GET | /common/queryUseOrgType | saasfcs |
| 5 | 金蝶仓库下拉（配对弹窗+筛选） | POST | /common/queryK3Warehouse | saasfcs |
| 6 | 仓库编码/名称下拉 | POST | /common/queryWarehouse | saasfcs |
| 7 | 使用组织下拉 | POST | /common/queryK3Company（同源推断） | saasfcs |
| 8 | 是否多组织判断 | POST | /warehouses/existMoreUsg | saasfcs |
| 9 | 自动配对配置 | GET | /web/autoMatchConfig/getAutoMatch?autoMatchModule=WAREHOUSE_MATCH | fcs |
| 10 | 下载金蝶业务资料 | POST | /web/export/fcsExport（K3_*） | fcs |
| 11 | 刷新金蝶业务资料 | POST | /web/basicDataTask/syncBasicDataByAccountSetId | fcs |
| 12 | 取消配对 | POST | /warehouses/cancelMatchK3Warehouses | saasfcs |
| 13 | 配对仓库 | POST | /warehouses/matchK3Warehouses | saasfcs |
| 14 | 下载（导出筛选结果） | POST | /web/export/fcsExport（FCS_WAREHOUSES） | fcs |
| 15 | 查询批量导入记录 | POST | /web/export/queryImportInfo（WAREHOUSE） | fcs |
| 16 | 上传导入文件（代码层） | POST | /web/export/exportMatch | fcs |
| 17 | 上传模板（代码层） | POST | /web/export/importTemplate | fcs |

> 域名前缀 `https://<域名>/fcs/api/...`，saasfcs=新工程、fcs=老工程。

## 十、观察与待验证

- 配对保存体比店铺/产品多 `kdName` 字段（金蝶仓库名称），调用时须一并传；实测提交值 `kdNumber="001"` 无前置空格（产品配对曾出现前置空格，本 tab 未复现）。
- 配对弹窗金蝶仓库默认选中首项 `001 - 昆山宣创组装`；如需指定其它仓库，须在下拉中真正选中对应 option（本地过滤），再点确定。
- 使用组织下拉数据源（queryK3Company）本次未在独立抓包中捕获请求体，按页面选项格式 + 同源确认；待后续独立抓包补证。
- multipart 上传接口（exportMatch/importTemplate）来自代码层，页面实操未抓包。
- 演示在 qiwai 演示账套，配对后已取消恢复未配置原状，未破坏业务数据；所有凭据脱敏，中间抓包文件已清理。
