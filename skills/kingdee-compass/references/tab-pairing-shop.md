# 云星空配对 — 店铺配对：逐操作接口记录

> **包内运行时契约（kingdee-compass / F 域）**：本文件归属 `ec-yecai-center` 专家团金蝶云星空域，由 `yecai-kingdee-representative` 承接。`<entryId>` 为原实操入口占位，文中账套 / 单据 / 任务编号均为演示数据，不代表当前租户；写操作（推送金蝶、删除金蝶单据、配对 / 取消配对、自动配对开关、批量导入）必须先说明影响面并二次确认。凭据一律经 `skills/yecai-routing/scripts/yecai_secure_call.py` 注入，任何情况下不得把真实 token / 密码 / 密钥写入对话、日志或交付物。

> 来源：在易仓 ERP「金蝶云星空 - qiwai」页面（财务 → 云星空配对 → 店铺配对 tab）逐项实操捕获。
> 页面 URL：`https://home.eccang.com/entry/<entryId>/ERP/fms#/kingdee/starry-sky-match`
> 站点：如意版演示环境（最新）-易仓科技用户中心。
> 捕获方式：浏览器网络请求录制（bsk debug），请求体/响应体均脱敏（密钥类不落明文）。
> 记录时间：2026-12-16。

## 〇、关键结论（先读）

1. **两个服务域名并存**（与代码工程域名映射一致）：
   - `saasfcs.eccang.com` = **新工程** `ec-saas-fcs`（806 Java）—— 配对主操作（store/*、common/*、warehouses/*）多走这里。
   - `fcs.eccang.com` = **老工程** `ec-fcs`（1494 Java）—— 下载/刷新/结算组织列表/退货仓保存走这里（web/*）。
2. **金蝶三类基础资料下拉的数据源接口**（用户重点强调"从接口查询出来"）：
   - 客户信息（配对弹窗）→ `GET /store/getK3StoreList`（新工程，返回 `number`+`name`）
   - 客户编码/名称（筛选框）→ `POST /common/queryK3Customer`（新工程，670 条，`value`+`text`）
   - 指定结算组织（弹窗）→ `GET /web/company/getK3CompanyList`（**老工程**，`number`+`name`）；筛选框的"结算组织"则用 `POST /common/queryK3Company`（新工程）
   - 仓库信息（退货仓弹窗）→ `GET /warehouses/getK3WarehousesList`（新工程，`number`+`name`）
3. **下拉均为"一次性拉全量 + 前端本地过滤"**：在搜索框输入关键字**不触发**新请求；数据在弹窗打开或页面初始化时拉取。
4. `accountSetId=663af71a38117c` 是当前账套（数据中心 qiwai）ID，几乎所有接口都要带。
5. 保存类接口都用 `ecId`（店铺记录 ID）+ `kdNumber`（金蝶编码）；退货仓的 `kdNumber` 特殊，是 `"编码|名称"` 拼接。
6. **批量导入**（§8）：三个入口（客户/结算组织/退货仓配对）各有独立模版下载链接；查询导入记录统一走 `POST /web/export/queryImportInfo`（老工程 fcs），`importType` 三值 `STORE`/`ORG_STORE`/`WAREHOUSE_STORE`。前两个模版是公开直链，退货仓模版是私有签名临时链接（以页面实时返回为准）。

---

## 一、查询条件（列表 + 各筛选下拉）

### 1.1 列表主查询：`POST /fcs/api/store/getFcsStoreList`（saasfcs）
请求体：
```json
{"pageNo":1,"pageSize":20,"accountSetId":"663af71a38117c","timeSearchType":"1",
 "storeStatusList":[],"platformList":[],"useOrgIdList":[],"orgNameList":[],
 "userAccountList":[],"numberList":[]}
```
- 点「搜索」、翻页、以及每次写操作后的列表刷新，都调它。
- 筛选字段对应：店铺状态 `storeStatusList`、平台 `platformList`、使用组织 `useOrgIdList`/`orgNameList`、用户账号 `userAccountList`、店铺编码 `numberList`、时间类型 `timeSearchType`（1 创建 / 2 更新 / 3 操作，配合开始/结束日期）。
- 响应 `data.records[]` 关键字段：`id`（=ecId）、`number`、`name`、`kdName`/`kdNumber`（金蝶客户）、`orgName`/`orgNumber`（结算组织）、`kdWarehouseNumber`/`kdWarehouseName`（退货仓）、`matchStatus`/`orgMatchStatus`/`warehouseMatchStatus`（各配对状态 0/1）、`useOrgList`、`platform`、`status`、`documentStatus`、`forbidStatus`、`dateCreate`/`modifiyTime`/`createTime`/`fcsCreateTime`、`linkId`（取消配对用）。

### 1.2 筛选下拉数据源
| 下拉 | 接口 | 方法 | 域名 | 请求体/参数 | 响应 |
|---|---|---|---|---|---|
| 时间类型 | `/common/timeSearchType` | GET | saasfcs | 无 | `data=[{value:1,text:创建时间},{2,更新时间},{3,操作时间}]` |
| 店铺状态 | `/common/queryBasicDataStatus?statusCode=storeStatus` | GET | saasfcs | statusCode=storeStatus | `data=[{0,未授权},{1,授权中},{2,授权完成}]` |
| 平台 | `/common/queryPlatform` | POST | saasfcs | `{"accountSetId":"..."}` | `data` 72 项 `{value,text}`（daraz/newegg/tiktok/shopee/…） |
| 使用组织/公司 | `/common/queryK3Company` | POST | saasfcs | `{"accountSetId":"..."}` | `data` 7 项 `{value,text}`（"100 - 上海器外文化科技有限公司"…） |
| 结算组织（筛选框） | 同上 `queryK3Company` | — | — | — | — |
| 客户编码/名称 | `/common/queryK3Customer` | POST | saasfcs | `{"accountSetId":"..."}` | `data` 670 项 `{value:"001",text:"001 - 小米通讯技术有限公司"}` |
| 店铺编码 | `/common/queryStore` | POST | saasfcs | `{"accountSetId":"..."}` | `data` 550 项 `{value,text}` |

### 1.3 自动配对开关
`GET /fcs/api/web/autoMatchConfig/getAutoMatch?accountSetId=663af71a38117c&autoMatchModule=STORE_MATCH`（**老工程 fcs**）
- 响应 `result:{autoMatch:1}`；页面顶部「自动配对」switch 由此控制。

---

## 二、下载金蝶业务资料

`POST /fcs/api/web/export/fcsExport`（**老工程 fcs**）
请求体：
```json
{"accountSetId":"663af71a38117c",
 "exportTypes":["K3_COMPANY","K3_STORE","K3_SUPPLIER","K3_WAREHOUSES","K3_PRODUCTS","K3_EXPENSE"],
 "params":""}
```
响应：`{"code":"200","success":true,"result":"073ca75fba6243659feaa1ffaf2fb01c"}` —— `result` 是**异步导出任务 ID**，去"财务下载中心/导出中心"取结果。
- 一次导出 6 类：公司 / 店铺(客户) / 供应商 / 仓库 / 产品 / 费用项目。
- 触发后页面右上角弹出"下载文件准备完成 / 立即下载 / 导出中心在此"引导气泡。

---

## 三、刷新金蝶业务资料

`POST /fcs/api/web/basicDataTask/syncBasicDataByAccountSetId`（**老工程 fcs**）
请求体：`{"accountSetId":"663af71a38117c"}`
响应：`{"code":"200","success":true,...}`（无 result，异步任务）。

---

## 四、取消配对（勾选店铺）

`POST /fcs/api/store/cancelMatchK3Store`（saasfcs）
请求体：`{"linkIds":["2016662611943145472"]}` —— 勾选行的 `linkId` 数组（可多选）。
响应：`{"code":"200","message":"true","data":null,...}`。
- 勾选前「取消配对」按钮 disabled；勾选后可用；点击后**无确认弹窗**直接执行，执行后勾选清空、按钮回到 disabled，列表自动刷新。

---

## 五、配对店铺（客户信息从接口查）★用户重点

### 5.1 打开弹窗时加载客户列表
`GET /fcs/api/store/getK3StoreList?accountSetId=663af71a38117c`（saasfcs）
响应：`{"code":"200","data":[{"number":"001","name":"小米通讯技术有限公司"}, {"number":"002","name":"王雅"}, …]}` —— 金蝶客户下拉数据源。
- 弹窗文案：「以易仓基础资料为主进行配对。」左侧易仓「店铺名称」，右侧金蝶「客户信息」。
- 在客户搜索框输入关键字**不发请求**（前端本地过滤全量列表）。

### 5.2 保存配对
`POST /fcs/api/store/matchK3Store`（saasfcs）
请求体：`{"accountSetId":"663af71a38117c","ecId":"1782236729147600900","kdNumber":"1"}`
- `ecId` = 店铺记录 id；`kdNumber` = 选中客户编码。
响应：`{"code":"200","message":"true","data":null,...}`；保存后列表刷新。

---

## 六、配置结算组织（指定结算组织从接口查）★用户重点

### 6.1 打开弹窗时加载结算组织列表
`GET /fcs/api/web/company/getK3CompanyList?accountSetId=663af71a38117c`（**老工程 fcs**）
响应：`{"code":"200","success":true,"result":[{"number":"100","name":"上海器外文化科技有限公司 "}, {"number":"101","name":"珠海小猴科技有限公司"}, …]}`
- 弹窗业务规则（原文）：
  1. 该结算组织将应用到新增的【销售出库单】和【费用应收单】；
  2. 【销售退货单】和【标准应收单】的销售组织和结算组织自动继承【销售出库单】的。
- 下拉当前值示例"100 - 上海器外文化科技有限公司"；输入关键字不发请求（本地过滤）。

### 6.2 保存结算组织
`POST /fcs/api/store/matchK3OrgStore`（saasfcs）
请求体：`{"accountSetId":"663af71a38117c","ecId":"1782236729147600900","kdNumber":"100"}`
响应：`{"code":"200","message":"true","data":null,...}`；保存后列表刷新。

---

## 七、配对退货仓（仓库信息从接口查）★用户重点

### 7.1 打开弹窗时加载仓库列表
`GET /fcs/api/warehouses/getK3WarehousesList?accountSetId=663af71a38117c`（saasfcs）
响应：`{"code":"200","data":[{"number":"001","name":"昆山宣创组装"}, {"number":"002","name":"东莞查理斯组装"}, …]}` —— 仓库下拉数据源。
- 弹窗文案同配对：「以易仓基础资料为主进行配对。」左侧易仓「店铺名称」，右侧金蝶「仓库信息」。

### 7.2 保存退货仓
`POST /fcs/api/web/store/matchK3WarehouseStore`（**老工程 fcs**）
请求体：`{"accountSetId":"663af71a38117c","ecId":"1782236729147600900","kdNumber":"001|昆山宣创组装"}`
- ⚠️ 注意 `kdNumber` 是 **"编码|名称"** 拼接（`001|昆山宣创组装`），与其他保存接口只传编码不同。
- 本次实测响应：`{"code":"saas.api.error.code.9999","success":true,"message":null,...}`（提交的是原值）。原因未定：可能原值未变更系统不接受，或该接口对重复配置返回 9999。**如实记录，待后续用不同仓库验证**。

---

## 八、批量导入（2026-12-16 补录）

「批量导入」按钮（带 down 图标）点开有**三个入口**：
1. 上传金蝶客户配对
2. 上传结算组织配对
3. 上传退货仓配对

每个上传弹窗的结构一致：顶部「下载模版 / 下载金蝶XX配对模板」→ 中间「上传文件」按钮 → 下方「导入结果」列表（列：序号/导入时间/导入人员/导入文件/导入状态/导入结果/导入异常/更新完成时间）。
弹窗文案规则：①请先下载批量导入模版，按要求填写并上传；②模版表头不可更改、不可删除；③多次导入以**最后 1 次**更新数据为准；④存在数据不完整时，在列表点击「刷新金蝶业务资料」。

### 8.1 三个下载模版链接（已实际点击下载验证）

| 入口 | 模版文件名 | 下载链接 | 可访问性 |
|---|---|---|---|
| 上传金蝶客户配对 | 批量导入金蝶客户配对.xlsx | `https://ec-listing-hk.oss-cn-hongkong.aliyuncs.com/k3CloudMatchImportTemplate/批量导入金蝶客户配对.xlsx` | ✅ HTTP 200，8.8KB（公开固定链接，香港 OSS） |
| 上传结算组织配对 | 批量导入金蝶结算组织配对.xlsx | `https://ec-listing-hk.oss-cn-hongkong.aliyuncs.com/k3CloudMatchImportTemplate/批量导入金蝶结算组织配对.xlsx` | ✅ HTTP 200，9.2KB（公开固定链接，香港 OSS） |
| 上传退货仓配对 | 批量导入金蝶退货仓配对.xlsx | `https://ec-zt-sz-fcs.oss-cn-shenzhen.aliyuncs.com/2026/04/28/批量导入金蝶退货仓配对.xlsx?Expires=…&OSSAccessKeyId=…&Signature=…` | ⚠️ 私有签名临时链接，实测 403（已过期）；**以页面点「下载金蝶退货仓配对模板」时服务端实时返回的链接为准**（用户确认：链接失效没关系，点击时后台会重新生成） |

> 前两个链接为不含签名参数的公开直链，可直接用；第三个是带 `Expires`/`OSSAccessKeyId`/`Signature` 的私有签名 URL，有时效，每次点按钮由服务端重新签发。

### 8.2 查询导入记录接口（用户给出 + 页面实测确认）

三个入口打开弹窗时都调同一个接口，仅 `importType` 不同：

- **请求**：`POST https://fcs.eccang.com/fcs/api/web/export/queryImportInfo`（老工程 fcs）
- **请求头**：`x-access-token` + `authorization`（会话 JWT，脱敏不落明文）
- **请求体**：

| 入口 | importType | 请求体 |
|---|---|---|
| 上传金蝶客户配对 | `STORE` | `{"pageNo":1,"pageSize":20,"importType":"STORE"}` |
| 上传结算组织配对 | `ORG_STORE` | `{"pageNo":1,"pageSize":20,"importType":"ORG_STORE"}` |
| 上传退货仓配对 | `WAREHOUSE_STORE` | `{"pageNo":1,"pageSize":20,"importType":"WAREHOUSE_STORE"}` |

- **响应** `result.records[]` 关键字段：`id`、`importFileName`、`importFileOssUrl`（导入文件，私有签名链接）、`importStatus`（4=导入失败，见示例）、`importResult`（JSON 字符串 `{"totalNum":1,"successNum":0,"failNum":1}`）、`importError`、`importErrorOssUrl`（失败明细文件）、`importSuccessTime`、`creator`、`createTime`、`userId`。
- 弹窗里「导入结果」列表就是渲染的这个接口；点列表右上 reload 图标会重调它。

### 8.3 上传提交接口（代码层确认，未实操抓包）

前端「上传文件」按钮的 multipart 提交接口，本轮未实操（无样例文件、避免写演示数据），但**老工程代码层已确认**（`ImportController`，路径前缀 `export`，`@CheckToken`）：

| 接口 | 方法 | 参数 | 说明 |
|---|---|---|---|
| `POST /fcs/api/web/export/exportMatch` | 上传导入 | `file`(MultipartFile) + `accountSetId` + `importType` | **真正的上传提交接口**。companyCode 由 token 取（不信任前端传参），userId 取不到=-1、userName 取不到="系统" |
| `POST /fcs/api/web/export/importTemplate` | 上传模板 | 模板文件 | 上传导入模板到 AliOSS 返回 URL（代码标注有效期 3650 天）——下载模版链接由此而来 |
| `POST /fcs/api/web/export/queryImportInfo` | 查询记录 | `pageNo`/`pageSize`/`importType` | 即 §8.2，上传后刷新结果列表 |

- `importType` 走 `ImportTypeEnum` 校验，非法报 CODE_0001"导入文档类型不正确"。**枚举共 7 类**：`LISTING`(产品配对)、`STORE`(客户/店铺配对)、`SUPPLIER`(供应商)、`WAREHOUSE`(仓库)、`EXPENSE`(费用项目)、`ORG_STORE`(店铺结算组织)、`WAREHOUSE_STORE`(退货仓)。
  > Controller 注解注释还提到 BANK/COMPANY，但枚举实际只有 7 项，以枚举为准。店铺配对的"结算组织/退货仓"是独立 importType，与店铺本身分开导入。
- 实际导入委托 `ImportFeign.importMatch(file, accountSetId, companyCode, userId, userName, importType)` → `ImportFeignImpl`（kingdee-service）。
- 来源：老工程 `ec-fcs/docs/gateway/网关鉴权与批量导入.md` §2 + `ImportController.java`（`@RequestMapping export`）。**页面实操抓包未做，参数顺序/字段名以代码为准，待有样例文件时实测**。
- 演示环境三个入口各存在 1 条历史导入失败记录（`importStatus=4`、`importError=系统异常`，时间 17:56/17:57/18:44），仅作数据结构观察，未新增数据。

### 8.4 ★按业务直接调用对照表（用户说"传哪个业务"时用这张）

> 用户已给出 3 个业务的 `queryImportInfo` 调用；真正上传文件走 `exportMatch`。**每个业务 = ①上传文件 + ②查结果 两步**，都靠 `importType` 区分。将来用户说"上传 XX 配对"，直接按本表取接口与参数。

**公共部分（三业务通用）**：
- 域名：`https://fcs.eccang.com`（老工程）
- 请求头：`x-access-token` + `authorization`（会话 JWT，**脱敏不落明文**，从已登录浏览器会话取，不硬编码）
- `accountSetId`：`663af71a38117c`（当前账套 qiwai）
- ① 上传文件：`POST /fcs/api/web/export/exportMatch`，multipart/form-data，字段 `file`(填写好的模板文件) + `accountSetId` + `importType`
- ② 查结果：`POST /fcs/api/web/export/queryImportInfo`，JSON body `{"pageNo":1,"pageSize":20,"importType":"<下表的TYPE>"}`

| 用户要传的业务 | 对应入口 | `importType` | ①上传接口 exportMatch 参数 | ②查询接口 queryImportInfo 参数 | 模板 |
|---|---|---|---|---|---|
| **金蝶客户配对** | 上传金蝶客户配对 | `STORE` | `file` + `accountSetId=663af71a38117c` + `importType=STORE` | `{"pageNo":1,"pageSize":20,"importType":"STORE"}` | 公开直链，见 §8.1 |
| **结算组织配对** | 上传结算组织配对 | `ORG_STORE` | `file` + `accountSetId` + `importType=ORG_STORE` | `{"pageNo":1,"pageSize":20,"importType":"ORG_STORE"}` | 公开直链，见 §8.1 |
| **退货仓配对** | 上传退货仓配对 | `WAREHOUSE_STORE` | `file` + `accountSetId` + `importType=WAREHOUSE_STORE` | `{"pageNo":1,"pageSize":20,"importType":"WAREHOUSE_STORE"}` | 私有签名链接，点页面按钮实时取，见 §8.1 |

调用顺序：下载模板(§8.1) → 用户填写 → ① `exportMatch` 上传 → ② `queryImportInfo` 查 `importStatus`/`importResult`/`importErrorOssUrl` 反馈结果。
> 注：用户给的 3 个接口即上表 ②（查询）。①上传接口来自代码层，实操字段名待样例文件抓包确认（§8.3）。

---

## 九、页面 Tab 范围（本轮只做店铺配对）

页面共 6 个 tab：店铺配对 / 产品配对 / 仓库配对 / 供应商配对 / 费用项目配对。本轮仅完成「店铺配对」。其余 tab 的配对接口结构推测类似（`matchK3<Product/warehouse/supplier/expense>Store` 之类），但未实操，**不臆测**，待用户后续指令逐个过。

---

## 十、接口速查表（21 个）

| # | 操作 | 方法 | 路径 | 域名 |
|---|---|---|---|---|
| 1 | 时间类型下拉 | GET | /common/timeSearchType | saasfcs |
| 2 | 授权列表 | GET | /authorization/list | saasfcs |
| 3 | 店铺状态下拉 | GET | /common/queryBasicDataStatus | saasfcs |
| 4 | 平台下拉 | POST | /common/queryPlatform | saasfcs |
| 5 | 公司/结算组织(筛选) | POST | /common/queryK3Company | saasfcs |
| 6 | 客户编码名称(筛选) | POST | /common/queryK3Customer | saasfcs |
| 7 | 店铺编码下拉 | POST | /common/queryStore | saasfcs |
| 8 | 自动配对配置 | GET | /web/autoMatchConfig/getAutoMatch | fcs |
| 9 | 公司列表(结算组织弹窗) | GET | /web/company/getK3CompanyList | fcs |
| 10 | 列表查询 | POST | /store/getFcsStoreList | saasfcs |
| 11 | 客户列表(配对弹窗) | GET | /store/getK3StoreList | saasfcs |
| 12 | 仓库列表(退货仓弹窗) | GET | /warehouses/getK3WarehousesList | saasfcs |
| 13 | 下载金蝶业务资料 | POST | /web/export/fcsExport | fcs |
| 14 | 刷新金蝶业务资料 | POST | /web/basicDataTask/syncBasicDataByAccountSetId | fcs |
| 15 | 配对店铺 | POST | /store/matchK3Store | saasfcs |
| 16 | 取消配对 | POST | /store/cancelMatchK3Store | saasfcs |
| 17 | 配置结算组织 | POST | /store/matchK3OrgStore | saasfcs |
| 18 | 配对退货仓 | POST | /web/store/matchK3WarehouseStore | fcs |
| 19 | 查询批量导入记录 | POST | /web/export/queryImportInfo | fcs |
| 20 | 上传导入文件★ | POST | /web/export/exportMatch | fcs |
| 21 | 上传导入模板 | POST | /web/export/importTemplate | fcs |

> 注：所有路径前缀为 `https://<域名>/fcs/api/...`。域名 saasfcs=新工程，fcs=老工程。
> #19 的 `importType` 三值：`STORE`(客户配对) / `ORG_STORE`(结算组织配对) / `WAREHOUSE_STORE`(退货仓配对)。
> #20/#21 来自代码层确认（`ImportController`），页面实操抓包未做；批量导入三个模版下载链接见 §8.1，上传接口细节见 §8.3。

## 十一、观察与待验证

- 退货仓保存返回 9999（见 §7.2），需用不同仓库重试验证是否真的写成功。
- 演示环境实操中，曾取消店铺"1"的配对又配回原客户（杨闯/1）、结算组织配回原值（100）、退货仓配回原值（001），均为恢复原状，未新增/破坏业务数据。
- 上下文字段 `kdNumber` 在退货仓是"编码|名称"，其余是纯编码 —— 提交前需区分。
