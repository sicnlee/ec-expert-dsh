# 云星空配对 — 产品配对：逐操作接口记录

> **包内运行时契约（kingdee-compass / F 域）**：本文件归属 `ec-yecai-center` 专家团金蝶云星空域，由 `yecai-kingdee-representative` 承接。`<entryId>` 为原实操入口占位，文中账套 / 单据 / 任务编号均为演示数据，不代表当前租户；写操作（推送金蝶、删除金蝶单据、配对 / 取消配对、自动配对开关、批量导入）必须先说明影响面并二次确认。凭据一律经 `skills/yecai-routing/scripts/yecai_secure_call.py` 注入，任何情况下不得把真实 token / 密码 / 密钥写入对话、日志或交付物。

> 来源：易仓 ERP「金蝶云星空 - 深圳欣博跃电子有限公司」页面（财务 → 云星空配对 → 产品配对 tab）逐项实操捕获。
> 页面 URL：`https://home.eccang.com/entry/<entryId>/ERP/fms#/kingdee/starry-sky-match`（账号：欣博跃；旧 <entryId> 入口属"如意版演示环境"，账号与地址不匹配会报错，已换此入口）。
> 捕获方式：浏览器网络请求录制（bsk debug），请求/响应体脱敏（JWT/密钥不落明文）。记录时间：2026-12-16。
> 账套：`accountSetId=1541398989142770688`（深圳欣博跃电子有限公司）——与店铺配对的 qiwai 账套不同。

## 〇、关键结论（先读）

1. **两域名并存**（同店铺配对）：`saasfcs.eccang.com`=新工程（配对主操作 product/*、common/*），`fcs.eccang.com`=老工程（web/*：下载/刷新/自动配对/导出）。前缀 `https://<域名>/fcs/api/`，几乎都带 `accountSetId`。
2. **产品配对的金蝶侧叫"物料"**，字段与店铺配对不同：列表用 `name`（金蝶物料名称）+ `number`（金蝶物料编码），`matchStatus`（1=已配置）；保存用 `ecId` + `kdNumber`。
3. **查询条件下拉全部覆盖**（用户强调）：见 §1.2——时间类型/产品销售状态/使用组织/配置状态/金蝶物料名称/产品名称，每个都标了数据源或枚举来源。
4. **模糊搜索下拉不触发远程请求**：金蝶物料名称、产品名称的输入框输入关键字不发新请求，一次性拉全量 + 前端本地过滤（与店铺配对一致）。
5. **批量导入单入口**（不像店铺配对有三个）：模版"批量导入金蝶物料配对.xlsx"，查询接口 `importType=LISTING`。
6. **导入异常能拿到明细文件**：`queryImportInfo` 响应的 `importErrorOssUrl` 即异常明细 xlsx 的带签名下载链接（见 §8）；实测下载成功。

---

## 一、查询条件（列表 + 各下拉）

### 1.1 列表主查询：`POST /fcs/api/product/getFcsProductList`（saasfcs）
请求体：
```json
{"pageNo":1,"pageSize":20,"accountSetId":"1541398989142770688",
 "nameList":[],"productTitleList":[],"timeSearchType":"1",
 "productSaleStatusList":[],"useOrgIdList":[]}
```
- 点「搜索」、翻页、每次写操作后刷新都调它。
- 参数对应：金蝶物料名称筛选 `nameList`、产品名称筛选 `productTitleList`、时间类型 `timeSearchType`（1 创建/2 更新/3 操作，配开始/结束日期）、产品销售状态 `productSaleStatusList`、使用组织 `useOrgIdList`。
- 响应 `data.records[]` 关键字段：`id`(=ecId)、`linkId`（取消配对用）、`productBarcode`（易仓产品编码）、`productTitle`（产品名称）、`name`/`number`（金蝶物料名称/编码）、`useOrgList`、`supplierCode`/`supplierName`（默认供应商）、`productPurchaseValue`（默认采购价）、`psName`（产品销售状态）、`developResponsibleName`（开发负责人）、`pdoAddTime`（开发时间）、`documentStatus`/`forbidStatus`（数据/禁用状态）、`erpClsId`（物料属性）、`matchStatus`（1 已配置/0 未配置）、`fcsCreateTime` 等。

### 1.2 查询条件下拉全表（用户要求覆盖）

| 下拉 | 数据源 | 类型 | 详情 |
|---|---|---|---|
| 创建时间 / 更新时间 / 操作时间 | `GET /fcs/api/product/timeSearchType`（saasfcs） | 接口 | `data=[{value:1,text:创建时间},{2,更新时间},{3,操作时间}]`。**产品专用接口**，不同于店铺配对的 `/common/timeSearchType` |
| 产品销售状态 | `GET /fcs/api/common/queryBasicDataStatus?statusCode=productSaleStatus`（saasfcs） | 接口 | 6 项：清货待下架(1)/在线产品(2)/订制类产品(5)/平台下架(6)/强制淘汰(16)/新品(17) |
| 使用组织 | `POST /fcs/api/common/queryK3Company` body `{"accountSetId":"..."}`（saasfcs） | 接口 | 组织列表 `{value,text}`（初始化时拉取） |
| 配置状态 | 前端固定枚举 | 枚举 | **已配置 / 未配置**，无接口 |
| 金蝶物料名称 / 金蝶物料编码 | 前端固定枚举（搜索维度下拉） | 枚举 | 配合"请输入（支持模糊搜索）"输入框；输入不发请求，本地过滤，实际筛选走 `nameList` |
| 产品名称 / 仓库SKU | 前端固定枚举（搜索维度下拉） | 枚举 | 同上，实际筛选走 `productTitleList` |
| 自动配对开关 | `GET /fcs/api/web/autoMatchConfig/getAutoMatch?accountSetId=...&autoMatchModule=PRODUCT_MATCH`（老工程 fcs） | 接口 | `result:{autoMatch:1}` |

> 下拉组件为自定义 `ratel-profit-select`；搜索维度下拉选项通过 DOM 读取确认（金蝶物料名称/金蝶物料编码、产品名称/仓库SKU、已配置/未配置）。

---

## 二、下载金蝶业务资料

`POST /fcs/api/web/export/fcsExport`（老工程 fcs）——与店铺配对完全复用。
请求体：`{"accountSetId":"1541398989142770688","exportTypes":["K3_COMPANY","K3_STORE","K3_SUPPLIER","K3_WAREHOUSES","K3_PRODUCTS","K3_EXPENSE"],"params":""}`
响应：`result`=异步导出任务 ID。一次导出 6 类金蝶基础资料。触发后右上角弹"下载文件准备完成/导出中心在此"引导气泡。

---

## 三、刷新金蝶业务资料

`POST /fcs/api/web/basicDataTask/syncBasicDataByAccountSetId`（老工程 fcs）——复用。
请求体：`{"accountSetId":"1541398989142770688"}`，异步任务。

---

## 四、取消配对（勾选产品信息）★只对 01.11.000327、01.11.000328 演示

`POST /fcs/api/product/cancelMatchK3Product`（saasfcs）
请求体：`{"linkIds":["2124796723818225664","2124796723876945920"]}` —— 勾选行的 `linkId` 数组（这两个正是 01.11.000327 / 000328）。
- 表格为 vxe-table，勾选需点 `.vxe-cell--checkbox`；勾选后「取消配对」按钮由 disabled 变可用；点击**无确认弹窗**直接执行，执行后清空勾选、列表自动刷新。
- 演示前两行原值：000327→金蝶物料"接口扩展器"/`1.99.1.05467`，000328→"接口扩展器"/`1.99.1.05464`（matchStatus=1）。

---

## 五、配对（金蝶物料信息从接口查）★用户重点

### 5.1 打开弹窗时加载金蝶物料列表
`GET /fcs/api/product/getK3ProductList?accountSetId=1541398989142770688`（saasfcs，新工程）
- 这就是配对弹窗"金蝶 → 物料信息"下拉的数据源（用户强调从接口查询）。响应体较大被 bsk 省略存储，但页面成功渲染出选项（如"1.01.3.01263 - 无线路路由器"）。结构与店铺配对 `getK3StoreList` 类似（`number`+`name`）。
- 弹窗文案："以易仓基础资料为主进行配对"；左=易仓"产品信息"、右=金蝶"物料信息"。

### 5.2 配对保存
`POST /fcs/api/product/matchK3Product`（saasfcs）
请求体：`{"accountSetId":"1541398989142770688","ecId":"2124704490221670405","kdNumber":" 1.01.3.01263"}`
- `ecId`=产品行 id，`kdNumber`=金蝶物料编码。
- ⚠️ 实测：在下拉搜索框输入编码文本后未真正选中 option，提交时用了下拉默认首项"1.01.3.01263"（且 kdNumber 值**前置一个空格**）；故本次演示未恢复到原配值 1.99.1.05467。kv 值带空格的现象如实记录，提交前需 trim/确认选中态。

---

## 六、下载（导出当前筛选结果）

`POST /fcs/api/web/export/fcsExport`（老工程 fcs）——与"下载金蝶业务资料"同接口，但 `exportTypes` 不同：
请求体：
```json
{"accountSetId":"1541398989142770688","exportTypes":["FCS_PRODUCTS"],
 "params":"{\"accountSetId\":\"...\",\"nameList\":[],\"productTitleList\":[],\"timeSearchType\":\"1\",\"productSaleStatusList\":[],\"useOrgIdList\":[]}"}
```
- `exportTypes=["FCS_PRODUCTS"]`（导出易仓产品列表，区别于"下载金蝶业务资料"的 `K3_PRODUCTS` 拉金蝶全量）。
- `params` 是当前查询条件 JSON 的字符串化（与列表接口同参数）。返回异步任务 ID，去导出中心取文件。

---

## 七、批量导入（单入口）

「批量导入」按钮直接打开弹窗（不像店铺配对是三入口下拉）。弹窗结构：下载模版 → 上传文件 → 导入结果列表（序号/导入时间/导入人员/导入文件/导入状态/导入结果/导入异常/更新完成时间）。
规则：模板表头不可改/删；多次导入以最后 1 次为准；数据不完整去点"刷新金蝶业务资料"。

### 7.1 下载模版链接（实测可下载）
`https://ec-listing-hk.oss-cn-hongkong.aliyuncs.com/k3CloudMatchImportTemplate/批量导入金蝶物料配对.xlsx` —— ✅ HTTP 200，8.8KB，公开直链（香港 OSS）。

### 7.2 查询导入记录接口（用户给出 + 页面实测确认）
`POST https://fcs.eccang.com/fcs/api/web/export/queryImportInfo`（老工程 fcs）
请求头：`x-access-token` + `authorization`（会话 JWT，脱敏不落明文）；body `{"pageNo":1,"pageSize":20,"importType":"LISTING"}`。
响应 `result.records[]` 字段：`id`、`importFileName`、`importFileOssUrl`（导入文件）、`importStatus`（2/3=部分或全部成功、4=失败）、`importResult`（JSON 串 `{"totalNum","successNum","failNum"}`）、`importError`、`importErrorOssUrl`（**异常明细文件**）、`importSuccessTime`、`creator`、`createTime`、`userId`。

### 7.3 上传提交接口（代码层确认，未实操抓包）
同店铺配对，老工程 `ImportController`（路径 `export`，`@CheckToken`）：
- `POST /fcs/api/web/export/exportMatch`：真正上传，`file` + `accountSetId` + `importType=LISTING`。
- `POST /fcs/api/web/export/importTemplate`：上传模板到 AliOSS 返回 URL。
- `importType` 走 `ImportTypeEnum` 7 类校验（LISTING=产品/物料配对、STORE、SUPPLIER、WAREHOUSE、EXPENSE、ORG_STORE、WAREHOUSE_STORE），非法报 CODE_0001。
- 来源：老工程 `ec-fcs/docs/gateway/网关鉴权与批量导入.md` §2。页面实操上传未抓包，待样例文件实测。

---

## 八、导入异常明细文件（用户要求：能返回具体异常链接文件）★

`queryImportInfo` 响应里每条失败/部分成功记录带 `importErrorOssUrl`——这是**异常明细 xlsx 的带签名私有下载链接**（域名 `ec-zt-sz-fcs.oss-cn-shenzhen.aliyuncs.com`，含 `Expires`/`OSSAccessKeyId`/`Signature`，有时效）。实测下载成功（HTTP 200）。

已抓取并保存两份异常明细（工作区 `` 下）：

| 文件 | 来源记录 | 状态 | 异常内容 |
|---|---|---|---|
| `导入异常明细-产品配对-20261216-190150.xlsx` | 01.11 批次 `(1).xlsx`，`{"totalNum":1,"successNum":0,"failNum":1}` | 导入失败 | 表头 + 1 行：易仓产品编码 LBFPQA003 / 金蝶产品代码 1.01.001 / 底壳组件，备注"**易仓产品编码匹配数据为空**" |
| `导入异常明细-产品配对-20261123-172630.xlsx` | `20261123172630.xlsx`，`{"totalNum":14,"successNum":8,"failNum":6}` | 部分导入成功 | 6 行含 01.01.001168/169/210、**01.11.000327/328/329/330/331**，备注"**易仓产品编码解析为空**" |

异常明细表头固定：易仓产品编码 | 金蝶产品代码 | 金蝶产品名称 | （提示行"以易仓产品编码配对金蝶产品代码，请不要编辑导入模板首行值"）| 备注（具体失败原因）。
> 说明：签名链接会过期，最终以页面 `queryImportInfo` 实时返回的 `importErrorOssUrl` 为准；本报告保存的是 2026-12-16 实测可下载的副本。

---

## 九、接口速查表（产品配对，去重）

| # | 操作 | 方法 | 路径 | 域名 |
|---|---|---|---|---|
| 1 | 时间类型下拉 | GET | /product/timeSearchType | saasfcs |
| 2 | 产品销售状态下拉 | GET | /common/queryBasicDataStatus?statusCode=productSaleStatus | saasfcs |
| 3 | 使用组织下拉 | POST | /common/queryK3Company | saasfcs |
| 4 | 自动配对配置 | GET | /web/autoMatchConfig/getAutoMatch?autoMatchModule=PRODUCT_MATCH | fcs |
| 5 | 列表查询 | POST | /product/getFcsProductList | saasfcs |
| 6 | 金蝶物料列表（配对弹窗） | GET | /product/getK3ProductList | saasfcs |
| 7 | 下载金蝶业务资料 | POST | /web/export/fcsExport（K3_*） | fcs |
| 8 | 刷新金蝶业务资料 | POST | /web/basicDataTask/syncBasicDataByAccountSetId | fcs |
| 9 | 取消配对 | POST | /product/cancelMatchK3Product | saasfcs |
| 10 | 配对产品 | POST | /product/matchK3Product | saasfcs |
| 11 | 下载（导出筛选结果） | POST | /web/export/fcsExport（FCS_PRODUCTS） | fcs |
| 12 | 查询批量导入记录 | POST | /web/export/queryImportInfo（LISTING） | fcs |
| 13 | 上传导入文件（代码层） | POST | /web/export/exportMatch | fcs |
| 14 | 上传模板（代码层） | POST | /web/export/importTemplate | fcs |

> 域名前缀 `https://<域名>/fcs/api/...`，saasfcs=新工程、fcs=老工程。

## 十、观察与待验证

- 配对保存的 `kdNumber` 实测前置空格（" 1.01.3.01263"），且模糊搜索输入未选中 option 时会用下拉默认首项——提交前应确认选中态并 trim。演示中 000327/000328 取消后未恢复原配值（配成了默认物料），如需精确恢复需真正选中 1.99.1.05467/05464。
- `getK3ProductList` 响应体因较大被 bsk 省略存储，字段结构按页面渲染 + 类比 `getK3StoreList` 推断（number+name），待后续用真实抓包补证。
- multipart 上传接口（exportMatch/importTemplate）来自代码层，页面实操未抓包。
- 实操均在欣博跃演示账套，除 000327/000328 配对状态变化外未新增业务数据；所有凭据脱敏，中间捕获文件已清理。
