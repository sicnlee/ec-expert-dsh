# 金蝶云星空 WebAPI 接口文档 — 熟读笔记（接口契约层）

> **包内运行时资料（kingdee-compass / F 域）**：本文件为金蝶云星空域参考契约，由 `yecai-kingdee-representative` 承接；文中凭据与账号均已脱敏，禁止写入任何真实账号 / 密码 / 密钥。

> 资料来源：`<资料目录>/金蝶云星空接口文档/`（8 个文件：6 HTML + 1 DOCX + 1 JSON）
> 熟读日期：2026-12-16。用途：金蝶云星空（K3Cloud）专家团 **接口契约层** 资料。
> 五层定位：业务层 `财务模块实操手册-知识提炼.md`｜开发集成层 `开发学习资料-知识提炼.md`｜数据字典层 `数据库表结构-熟读笔记.md`＋`数据库字典/`｜**接口契约层（本册）**｜代码实现层＝两工程 docs。
> ⚠️ 原文档含测试账套的账套 ID / 账号 / 密码明文 —— 本笔记与配套 JSON **一律脱敏不落明文**（写为 `<ACCT_ID>/<USER>/<PASSWORD>`），需要真实值时回看原目录。请勿把凭据写入笔记/记忆/交付物。
> 配套机器可读文件：本目录 `kingdee-webapi-catalog.json`（25 官方接口 + 53 Apipost 接口 + FormId 表 + 错误码 + 字段坑）、`WebAPI字段附录-全量字段清单.md` + `kingdee-webapi-field-appendix.json`（HTML §11 全量 10 表单块 / 36 分组 / 1217 字段）。
> 🔁 **第 68 批补遗（2026-12-16，逐份复读 8 个源文件）**：补全登录返回枚举完整值（-2/-1/0）、签名算法细节、统一返回结构、BatchSave 的 DIndex 注意点、账表查询 Model/IsVerifyBaseDataField、附件三接口返回字段、即时库存的**两种写法**、价目表/单位组/供应商子表、五语言差异与两张检查清单等——带 ★68 标记的就是本批补的。

---

## 0. 资料清单与定位（8 个文件）

| # | 文件 | 大小 | 定位 | 核心内容 |
|---|---|---:|---|---|
| 1 | `金蝶云星空WebAPI接口说明书_V6.0.docx` | 126KB | **官方标准契约** | 25 个标准接口（登录/View/Save/BatchSave/Submit/Audit/UnAudit/Delete/ExecuteBillQuery/自定义/ValidateUser2/Draft/Allocate/Push/GroupSave/FlexSave/SendMsg/Logout/ExecuteOperation/SwitchOrg/WorkflowAudit/GetSysReportData/附件上传/下载/UpLoadFile）＋错误码 0-15 |
| 2 | `金蝶云星空接口_apipost.json` | 205KB | **实测接口集合** | Apipost 工程「金蝶云星空WebAPI」：**8 分类 + 53 个接口**，每个带完整请求体示例（FormId+FieldKeys+FilterString 实例） |
| 3 | `API接口示例说明.html` | 90KB / 1941 行 | **账套实测手册（最重要）** | 12 章：项目概述/登录/通用方法/销售/生产/库存/采购/质量/基础档案/财务/字段附录/FAQ；20 条踩坑 |
| 4-8 | `接口对接文档-{Java,Python,Go,CSharp,PHP}.html` | 各 60-80KB | **会话原理 + MES 专章** | 13 章同构，仅示例代码按语言不同；第 4 章讲 Cookie 会话传递，第 10-13 章 MES 对接 |

> 5 份语言版结构完全相同（1~13 章），差异只在第 5/12 章代码示例与"语言常见坑"一条。本笔记只记一次，语言差异见 §10.4。

---

## 1. 协议与调用外壳

| 项 | 值 |
|---|---|
| 服务地址格式 | `http://{host}/K3Cloud/Kingdee.BOS.WebApi.ServicesStub.DynamicFormService.{Action}.common.kdsvc` |
| 登录/注销 | `.../Kingdee.BOS.WebApi.ServicesStub.AuthService.{ValidateUser|Logout}.common.kdsvc` |
| 自定义接口 | `http://{host}/K3Cloud/{命名空间}.{类}.{方法},{组件名}.common.kdsvc`（命名空间以 `.ServicesStub` 结尾时可省组件名） |
| 方法 / 头 | 一律 **POST**，`Content-Type: application/json` |
| 请求体 | 统一 `{"parameters": [...]}`（数组元素按接口而定） |
| 路径大小写 | `k3cloud` 不敏感；`common.kdsvc` 后缀**不能省**；`Kingdee.BOS.WebApi.ServicesStub` 必须完整 |
| 文档示例主机 | `http://100.66.1.6`（内网）；前端经本地同源代理 `http://localhost:8090` 转发 |
| 技术底座 ★68 | .NET Framework 4.0 / C#，HTTP+JSON（RESTful 风格）；三个程序集：`Kingdee.BOS.WebApi.FormService.dll`（接口实现，部署应用层）、`Kingdee.BOS.WebApi.ServicesStub.dll`（接口定义/扩展/登录验证，部署应用层）、`Kingdee.BOS.WebApi.Client.dll`（C# 客户端封装，仅 C# 调用需拷贝到客户端） |
| 能力边界 ★68 | 数据操作接口**仅支持**以「基础资料编码 / 单据编号 / 表单主键」操作数据；支持单张单据查询，**多单关联查询需二开接口**（自定义 WebAPI） |

**请求体外壳的两个例外 ★68**：
- 官方 docx 的 `LoginBySign`「无引用组件示例」直接 POST 裸对象 `{"acctID","username","appId","timestamp","sign","lcid"}`（不带 `parameters`）；而 SDK 辅助类示例 / ValidateUser 等其余接口都包 `{"parameters":[...]}`。以 `parameters` 包装为主流，LoginBySign 若按裸对象不通可改包 `parameters` 再试。
- Apipost 的 **#18 销售订单 Save / #28 新增客户 Save / #33 新增供应商 Save** 三条请求体只写了数据包本身（`{Creator,NeedUpDateFields,Model}`），**没包 `parameters` 外壳**；实际调用必须包成 `{"parameters":[FormId, "<数据包 JSON 字符串>"]}`。

**成功判断（不能只看 HTTP 200，业务失败也返回 200）**：

| 场景 | 判断 |
|---|---|
| 登录 | `LoginResultType === 1`（`-5` 管理员登录可视为允许） |
| 查询 ExecuteBillQuery | 返回二维数组即成功；若首元素是 `{Result:{ResponseStatus:{IsSuccess:false}}}` 对象则为失败 |
| 保存/提交/审核/下推 | `Result.ResponseStatus.IsSuccess === true`；错误取 `Result.ResponseStatus.Errors[0].Message` |
| 消息码 | `MsgCode=1` 会话丢失需重登；`0` 其他 |

---

## 2. 登录与会话（★ 整个对接的核心）

### 2.1 三种登录方式（机制一致，只是凭据不同）

| 方式 | 接口 | 凭据 | 适用 |
|---|---|---|---|
| 用户名+密码（示例全用） | `AuthService.ValidateUser` | 账套 ID、用户名、密码（+lcid） | 内部系统对接，简单直接 |
| 应用密钥 | `AuthService.LoginByAppSecret` | 账套 ID、用户名、appId、appSecret | 对外第三方，不暴露用户密码（需后台建应用授权） |
| 第三方单点 | `AuthService.LoginBySimplePassport` | 金蝶签发票据 | 已有统一身份认证 |
| 签名登录（V6.0 文档第 1 接口） | `AuthService.LoginBySign` | acctID、username、appId、timestamp、sign、lcid | 签名 = SHA256(排序后拼接 `[acctID,username,appId,appSecret,timestamp]`)；PT-146911（8.0.0.202205）之前用 SHA1 |
| 带踢人（V6.0 5.1.11） | `AuthService.ValidateUser2` | acctID、username、password、isKickOff、lcid | isKickOff=true 相同客户端互踢；lcid 文档写非必须（引用 SDK 辅助类调用时则必须） |
| 第三方集成密钥文件登录（参考） | 官文仅给链接 `https://vip.kingdee.com/article/22914` | — | ★68 未展开 |

★68 **acctID（账套 ID）来源**：官方 docx 明示从管理中心数据库查 `select FDATACENTERID from T_BAS_DATACENTER`。
★68 **LoginBySign 签名算法细节**：把 `[acctID, username, appId, appSecret, timestamp]` 放数组 → `Array.Sort(arr, StringComparer.Ordinal)`（按字符序排序）→ 拼接成字符串 → UTF-8 字节 → SHA256 → 转**小写 hex**（`BitConverter.ToString(data).Replace("-","").ToLowerInvariant()`）；**PT-146911（8.0.0.202205）之前不支持 SHA256，改用 SHA1**（同样排序拼接后小写 hex）。timestamp 为**秒级** Unix 时间戳。

### 2.2 ValidateUser 请求体（两种写法等价）

```json
// 写法 A：数组（本项目/示例使用）
{ "parameters": ["<ACCT_ID>", "<USER>", "<PASSWORD>", 2052] }
// 写法 B：对象
{ "acctid": "<ACCT_ID>", "username": "<USER>", "password": "<PASSWORD>", "lcid": 2052 }
```

- `lcid`：2052=简体中文，1033=英文，3076=繁体。
- ⚠️ 文档矛盾：`API接口示例说明.html` §2 的登录示例第 4 个参数写成了 `"100"`（组织），而 Apipost / Java 文档写 `2052`（语言）。按 lcid=2052 为准，"100" 疑为笔误。

### 2.3 登录返回与 LoginResultType

| 值 | 含义 |
|---|---|
| 值 | 枚举名（原文） | 含义 |
|---:|---|---|
| 1 | Success | 登录成功 |
| 0 | PWError | 用户或密码错误 |
| -1 | Failure | 登录失败 |
| -2 | PWInvalid_Optional | 密码验证不通过（可选的） |
| -3 | PWInvalid_Required | 密码验证不通过（强制的） |
| -4 | Wanning（原文拼写） | 登录警告 |
| -5 | DealWithForm | 需要表单处理（管理员登录可能出现，API 验证可视为允许：`result==1||result==-5`） |
| -6 | EntryCloudUnBind | 云通行证未绑定 Cloud 账号 |
| -7 | Activation | 激活 |

★68 **-2 / -1 / 0 三个值旧笔记漏了**，官方 docx 完整枚举即上表（0 不是成功，是账号密码错误）。
★68 **登录成功三查（Java 文档 §3.5）**：① 响应体 `LoginResultType === 1`；② `Message` 为 null/空（失败时是错误文字）；③ 响应头 `Set-Cookie` 含 `kdservice-sessionid`。

> HTML 说"LoginResultType===1 或 Result.ResponseStatus.IsSuccess===true"——ValidateUser 的返回是顶层 `LoginResultType`，不是 `Result.` 包裹；以 `LoginResultType==1` 为准。

### 2.4 Cookie 会话传递（文档反复强调）

```
① POST 登录 → 响应头 Set-Cookie 下发
   Set-Cookie: kdservice-sessionid=<uuid>; ...; HttpOnly      ← 金蝶业务会话（必须）
   Set-Cookie: ASP.NET_SessionId=<str>; ...; HttpOnly          ← 底层会话（必须）
   Set-Cookie: tgw_l7_route=<hex>                              ← 网关路由（建议，多节点必须）
② 客户端用"会话容器"保存 → 后续每个请求头带 Cookie: kdservice-sessionid=...; ASP.NET_SessionId=...; tgw_l7_route=...
```

| 要点 | 说明 |
|---|---|
| 方向 | 服务器→客户端是 `Set-Cookie`（带 Set-）；客户端→服务器是 `Cookie`（不带 Set-），别写反 |
| 别只取一个 | 漏 `tgw_l7_route` 在网关/多节点下会偶发"登录状态丢失"；应把服务器下发的**全部** Cookie 一起存、一起带 |
| 会话容器 | Python `requests.Session()`｜Java `HttpClient + CookieManager`｜C# `HttpClientHandler + CookieContainer`｜浏览器同源 `credentials:'include'`｜Node 需手动 CookieJar｜Postman 内置 |
| 手动做法 | 读响应头 Set-Cookie → 保存串 → 后续请求头 `Cookie: <串>`；过期重新登录 |
| ⚠️ 最大坑 | 用普通 HTTP 请求调登录、只读返回 JSON 丢掉 Cookie → 后续报"未登录/会话无效" |

### 2.5 有效期与续期

| 说法 | 出处 |
|---|---|
| 约 **20 分钟** 滑动（期间调其它接口会重新计时） | 官方 V6.0 docx §5.1.1 一次登录多次使用 |
| 约 **60 分钟** | Java/Python 等对接文档 §7.1 |

→ 口径不一，**以服务端实际配置为准**；实现上按"失效即重登"兜底。

| 策略 | 做法 | 适用 |
|---|---|---|
| ① 失败重试 | 业务请求失败且判定会话失效（返回文本含"未登录/会话"）→ 自动重新登录一次并重试 | 调用量小 |
| ② 定时刷新 | 每 30~50 分钟调轻量接口保持活跃 | 长驻服务 |
| ③ 单例+定时刷新（推荐） | 全局唯一会话实例（HttpClient/Session 单例），多模块共享 | 并发多 |

> ⚠️ 常见坑：每个模块各自 new 会话 → 频繁登录、会话互覆盖、401。HttpClient 必须全局复用。
> 不要每次调 WebAPI 前都先登录（官方 docx 明示：会建太多连接、上下文缓存不释放）。
> ★68 官方 docx 原话：「登录一次默认会保持 **20 分钟**会话，如果 20 分钟内调用其它接口，会话时间会重新算；如果后台处理时间超长或后台把会话清理了，接口调用返回的结果会提示会话丢失，只需要重新登录即可，不需要每次调用其它接口之前去调用登录接口。」
> ★68 失败重试判定（Java §7.3 参考代码）：把返回体转字符串，`contains("未登录") || contains("会话")` 即视为会话失效 → 重新登录后**重试一次**；建议封装成统一 `call(action, ...params)` 方法。

### 2.6 跨域

前端与金蝶不同源时浏览器不保存/携带 Cookie。方案：本地同源代理（`proxy.py`，前端与 API 同在 `localhost:8090`，代理转发并托管 Cookie）；后端对后端直接会话容器，无跨域问题。

---

## 3. 官方 V6.0 标准接口 25 个（docx 全量）

| # | 接口 | 服务方法 | 主要参数 | 备注 |
|---:|---|---|---|---|
| 1 | 登录验证（签名） | `AuthService.LoginBySign` | acctID, username, appId, timestamp, sign, lcid | 见 §2.1 |
| 2 | 查看表单数据 | `DynamicFormService.View` | formid, data（`{"CreateOrgId":0,"Id":0,"Number":"SVINV00000003"}`；CreateOrgId 非必须、Id/Number 任选一） | 返回 `ResponseStatus` + `Result`（单据完整数据包，含多语言 Name）；formid 例 `IV_SALESIC` |
| 3 | 保存表单数据 | `DynamicFormService.Save` | formid, data（Creator/NeedUpDateFields/IsDeleteEntry/NeedReturnFields/IsVerifyBaseDataField/IsEntryBatchFill/InterationFlags/IgnoreInterationFlag/Model） | 只保存不提交；返回 `Result.Id/Number`；更新时 `Model.FID`/`FEntryID` 语义见下 ★68 |
| 4 | 批量保存 | `DynamicFormService.BatchSave` | 同上 + `BatchCount` + `Model:[]` | ★68 BatchCount 语义：传 100 张、BatchCount=10 → 以 10 张为一批分 10 批**并发**保存；启用后 **DIndex 是「每批次内」的顺序，不是全量顺序** |
| 5 | 提交 | `DynamicFormService.Submit` | formid, `{"CreateOrgId":0,"UseOrgId":0,"Numbers":[".."]}` | 实测常用 `{"Ids":"内码"}` |
| 6 | 审核 | `DynamicFormService.Audit` | 同 Submit | |
| 7 | 反审核 | `DynamicFormService.UnAudit` | 同 Submit | 已审核单据删除前必须先反审核 |
| 8 | 删除 | `DynamicFormService.Delete` | 同 Submit | 草稿可直删；失败原因 `Result.Errors[].Message` |
| 9 | 表单数据查询 | `DynamicFormService.ExecuteBillQuery` | **仅 1 个对象** `{FormId,FieldKeys,FilterString,OrderString,TopRowCount,StartRow,Limit,SubSystemId}` | 返回二维数组，按 FieldKeys 顺序，无表头；docx 例：`FormId=PUR_PurchaseOrder, FilterString="FMaterialId.FNumber='HG_TEST'", OrderString="FID ASC", FieldKeys="FID,FSupplierId,FMaterialId,FMaterialId.FNumber,FMaterialName"` |
| 10 | 自定义 WebAPI | `{命名空间}.{类}.{方法},{组件名}.common.kdsvc` | 自定义 | 继承 `AbstractWebApiBusinessService`；方法签名 `public JSONArray ExecuteService(string parameter)`（构造器收 `KDServiceContext`）；返回类型可自定义（JSONArray/string/List/Dictionary）；引用组件 `Kingdee.BOS.dll`、`Kingdee.BOS.ServiceFacade.KDServiceFx.dll`、`Kingdee.BOS.WebApi.ServicesStub.dll`；命名空间以 `.ServicesStub` 结尾可省 `,组件名` |
| 11 | 登录带踢人 | `AuthService.ValidateUser2` | acctID, username, password, isKickOff, lcid | |
| 12 | 暂存 | `DynamicFormService.Draft` | 同 Save | |
| 13 | 分配 | `DynamicFormService.Allocate` | formid, `{"PkIds":"id1,id2","TOrgIds":"t1,t2"}` | 物料等分配多组织 |
| 14 | 下推 | `DynamicFormService.Push` | formid, `{Ids,Numbers,EntryIds,RuleId,TargetBillTypeId,TargetOrgId,TargetFormId,IsEnableDefaultRule,CustomParams}` | 见 §5.4 |
| 15 | 分组保存 | `DynamicFormService.GroupSave` | formid, `{GroupFieldKey,FParentId,FNumber,FName,FDescription}` | FNumber 必录且唯一 |
| 16 | 弹性域保存 | `DynamicFormService.FlexSave` | formid, `{Model:[{FF100001:{FNumber:"A"},...}]}` | 弹性域维度字段 |
| 17 | 发送消息 | `DynamicFormService.SendMsg` | `{Model:[{FTitle,FContent,FReceivers,FType}]}` | |
| 18 | 登出 | `AuthService.Logout` | 无 | 返回 true/false |
| 19 | 通用操作 | `DynamicFormService.ExecuteOperation` | formid, opNumber, data{Parameters,Numbers,Ids,Model} | opNumber 操作编码；参数传给操作选项 |
| 20 | 切换上下文默认组织 | `DynamicFormService.SwitchOrg` | OrgNumber | 返回组织 Id/Number |
| 21 | 工作流审批 | `DynamicFormService.WorkflowAudit` | `{FormId,Ids,Numbers,UserId,UserName,ApprovalType,ActionResultId,PostId,PostNumber}` | ApprovalType: **1 通过 / 2 驳回 / 3 终止**；ActionResultId 二选一；PostId/PostNumber 岗位二选一 |
| 22 | 简单账表查询 | `DynamicFormService.GetSysReportData` | formid, data{FieldKeys, SchemeId, StartRow, Limit, **Model（必录）**, IsVerifyBaseDataField（默认 true）} | 例 `BD_HS_INOUTSTOCKSUMMARYRPT`（存货收发存汇总表）；`SchemeId` 过滤方案内码；`Model` 为报表快捷过滤条件，如 `{"FACCTGSYSTEMID":{"FNumber":"001"},"FACCTGORGID":{"FNumber":"103"},"FACCTPOLICYID":{"FNumber":"002"},"FYear":"2013","FPeriod":"12"}`；`Limit ≤ 10000`；返回 `Result:{IsSuccess,RowCount,Rows}` |
| 23 | 附件上传（绑单据） | `DynamicFormService.AttachmentUpLoad` | `{FileName,FormId,IsLast,InterId,Entrykey,EntryinterId,BillNO,AliasFileName,FileId,SendByte(base64)}` | 必填：FileName/FormId/IsLast/InterId/BillNO/SendByte；单据头附件 EntryinterId 填 -1 或不填；分录附件填 Entrykey(如 `FPOOrderEntry`)+EntryinterId；分片上传首次后必填 FileId；返回 `Result.ResponseStatus` + `FileId` + `Message`，`SuccessEntitys[0].Id`=附件内码 |
| 24 | 附件下载 | `DynamicFormService.AttachmentDownLoad` | `{FileId,StartIndex}` | 返回 `Result`: `StartIndex`、`IsLast`、`FileSize`、`FileName`、`FilePart`(base64)、`Message`；`IsLast != true` 时用返回的 StartIndex 续传；示例里字段写 `FileID`/` StartIndex`（大小写/空格笔误，按 FileId/StartIndex） |
| 25 | 文件上传（不绑单据） | `DynamicFormService.UpLoadFile` | `{FileName,IsLast,SendByte(base64),FileId}` | 返回 `Result.ResponseStatus` + `FileId` + `Message`；`SuccessEntitys.Id`=文件内码；docx 有些示例 URL 把动作写成带空格的 ` UploadFile`，正确动作名 `UpLoadFile` |

**ExecuteBillQuery 参数语义（docx 5.1.9）**：
- `FormId` 表单标识；`FieldKeys` 字段列表（逗号分隔）；`FilterString` 过滤条件；`OrderString` 排序；
- `TopRowCount` 最多取数（0 或不传=不限）；`Limit` 每页取数（**docx 正文写"最大不能超过 2000"，同章"注意事项"又写"默认 2000、最大可调到 10000"**）；`StartRow` 起始行（0 起，第 2 页=10…）。
- 官方注意：查询**一定要带条件并限定范围**（范围太大可能超时）；基础资料字段（含多语言名称）列表**不要超过 30 个**（性能）。

**保存参数的细节（docx 5.1.3）**：
- `Model` 必录；表头字段直接填；子单据头先声明（`"SubHeadEntity":{...}`）；单据体用数组 `"EntryDetail":[{...},{...}]`。
- `NeedUpDateFields`：更新单据时列要更新的字段（表体要填表体标识），否则冗余字段会覆盖 ERP 源单。
- `IsDeleteEntry`：修改时是否删除已存在分录；`IsVerifyBaseDataField` 是否校验基础资料；`InterationFlags` 交互标志分号分隔（如 `STK_InvCheckResult` 允许负库存）；`IgnoreInterationFlag` 默认 true。

**★68 Save 更新分录的语义（docx 5.1.3 示例）**：更新内码 100017 的单据时，`Model` 里 `"FID":"100017"`，表体写 `[{"FEntryID":"100024"},{"FEntryID":"100025"}, {新分录...}]` → 原分录 100024/100025 保留、新增后面的分录，**源单里其他没列出的分录会被删除**（配合 `IsDeleteEntry`）。`NeedUpDateFields` 列要更新的字段（表体要填表体标识），否则冗余字段会覆盖 ERP 源单。

### 3.1 统一返回结构（docx 各写接口通用）★68

```json
{"Result": {
  "ResponseStatus": {
    "ErrorCode": "",
    "IsSuccess": false,
    "Errors": [{"FieldName":"","Message":"","DIndex":0}],
    "SuccessEntitys": [{"Id":"","Number":"","DIndex":0}],
    "SuccessMessages": [{"FieldName":"","Message":"","DIndex":0}],
    "MsgCode": 0
  }
}}
```
- `ErrorCode` 字符串；`IsSuccess` 真正成败标志；`Errors[].{FieldName,Message,DIndex}`；`SuccessEntitys[].{Id,Number,DIndex}`；`SuccessMessages[]`；`MsgCode`：1=会话丢失需重登，0=其他（即 §11 错误码表）。
- `DIndex` = 原始数据行号；**BatchSave 启用 BatchCount 时 DIndex 是「每批次内」的顺序，不是全局顺序**。
- 查询类（ExecuteBillQuery）不走此结构：返回**二维数组**；若首元素是含 `Result.ResponseStatus.IsSuccess=false` 的对象则失败。
- SwitchOrg 成功返回 `SuccessEntitys:[{"Id":1,"Number":"100","DIndex":0}]`。

### 3.2 其它接口参数细节（docx 补遗）★68

| 接口 | 细节 |
|---|---|
| Allocate | `PkIds`（被分配单据主键 Id 集合，逗号分隔）与 `TOrgIds`（目标组织 Id 集合）**都必填**；示例 formid `BD_MATERIAL` |
| Push | 返回保存成功后的**下游单据内码和编号**（`SuccessEntitys`） |
| GroupSave | `FNumber` 必录且唯一、`FName` 必录；`GroupFieldKey` 不填取默认，无默认取第一个分组；`FParentId` 整型非必录 |
| FlexSave | `Model` 对象集：`{"FF100001":{"FNumber":"A"},"FF100002":{"FNumber":"Japen"},"FF100003":22}` |
| SendMsg | `Model:[{FTitle,FContent,FReceivers,FType}]`（FType 如 `"0"`） |
| WorkflowAudit | `Ids`/`Numbers` 二选一；`UserId` 审批人用户 Id(int)、`UserName` 用户名；`ApprovalType` 1 通过/2 驳回/3 终止，与 `ActionResultId` 二选一；`PostId`/`PostNumber` 二选一 |
| ExecuteOperation | `opNumber` 必录；`data` 支持 `Parameters`（字符串，传给操作选项）/`Numbers`/`Ids`/`Model`，用哪种录哪种 |
| GetSysReportData 注意 | 动态字段须在结果集中（先在报表界面同条件验证）；默认一次最多 2000，可调 10000；**账表查询用临时表，频率过高反复建删临时表会引发性能问题** |
| 附件三接口 | 见 §3 表 #23-25；上传/下载/不绑单据都走 `SendByte`/`FilePart` base64 分片（`IsLast` 控制） |

---

## 4. Apipost 53 个接口（8 分类，实测请求体）

> 来源 `金蝶云星空接口_apipost.json`（项目名「金蝶云星空WebAPI」）。每条完整请求体见配套 `kingdee-webapi-catalog.json` 的 `apipost_apis[].body_raw`。

| 分类 | 数 | 接口（动作） |
|---|---:|---|
| 认证 | 2 | 登录验证 ValidateUser；注销 Logout |
| 销售管理 | 5 | 销售订单列表查询；详情 View；创建 Save；提交 Submit；审核 Audit |
| 生产管理 | 9 | 生产订单 列表/View；物料清单BOM 列表/View；生产入库单 列表/View；生产汇报单 列表/View；生产汇报单下推生产入库单 Push |
| 库存管理 | 6 | 即时库存查询 GetInventoryData；仓库列表查询；销售出库单列表；其他出库单列表；销售退货单列表；发货通知单列表 |
| 基础档案 | 13 | 物料列表；员工列表；部门列表；客户 列表/View/新增/提交/审核；供应商 列表/View/新增/提交/审核 |
| 财务管理 | 8 | 应收单 列表/View；应付单 列表/View；收款单列表；付款单列表；应收应付汇总报表；往来单位名称补全 View |
| 质量管理 | 5 | 来料检验单 列表/View/创建 Save；产品检验单列表；发货检验单列表 |
| 采购管理 | 5 | 采购订单 列表/View/创建 Save；采购收料单列表；采购入库单列表 |

**各域实测查询字段（FieldKeys）+ 过滤条件（FilterString）摘录**：

| 接口 | FormId | 样本 FilterString | FieldKeys 要点 |
|---|---|---|---|
| 销售订单列表 | `SAL_SaleOrder` | `FDate >= '2026-01-01'` | FBillNo,FDate,FDocumentStatus,FCustId.FName,FCustId.FNumber,FSaleDeptId.FName,FSalerId.FName,FBillAllAmount,FLocalCurrId.FName,FCreatorId.FName,FCreateDate |
| 生产订单列表 | `PRD_MO` | 空 | FBillNo,FDate,FDocumentStatus,FMaterialId.FNumber/FName/FSpecification,FBaseUnitId.FName,FQty,FPlanStartDate,FPlanFinishDate,FWorkShopId.FName,FCreatorId.FName,FCreateDate |
| BOM 列表 | `ENG_BOM` | 空 | FNumber,FName,FMaterialID.FNumber/FName,FDocumentStatus,FForbidStatus |
| 仓库列表 | `BD_Stock` | `FDocumentStatus='C'` | FNumber,FName,FDocumentStatus |
| 物料列表 | `BD_MATERIAL` | 空 | FNumber,FName,FSpecification,FBaseUnitId.FName,FMaterialGroup.FName,FUseOrgId.FName,FForbidStatus |
| 员工列表 | `HR_EMPINFO` | 空 | FNumber,FName,FDEPTID.FName,FSEX,FPhone,FIDCardNO |
| 部门列表 | `BD_Department` | 空 | FNumber,FName,FParentId.FName |
| 销售订单创建 | `SAL_SaleOrder` | — | Model：FBILLTYPEID XSDD01_SYS / FSaleOrgId / FCustId / FDATE / FBusinessType NORMAL / FSaleOrderEntry[FMATERIALID,FUNITID,FQty,FTaxPrice,FEntryTaxRate,FDeliveryDate] |
| 生产入库单列表 | `PRD_Instock` | 空 | FBillNo,FDate,FDocumentStatus,FBillType.FName,FMaterialId.FNumber/FName/FSpecification,FBaseUnitId.FName,FRealQty,FMobillno,FCreatorId.FName,FCreateDate |
| 生产汇报单列表 | `PRD_MORPT` | `FDocumentStatus='C' and FQuaQty > FStockInSelQty` | FBillNo,FDate,FDocumentStatus,FPrdOrgId.FName,FMaterialId.*,FMobillno,FBaseUnitId.FName,FQuaQty,FFinishQty,FStockId.FName,FCreatorId.FName,FCreateDate |
| 生产汇报下推入库 | `PRD_MORPT`→`PRD_Instock` | — | RuleId `PRD_MORPT2INSTOCK`；TargetBillTypeId `23f62df80a644d05bce25d9d22c69d8f`；IsEnableDefaultRule false |
| 客户列表 | `BD_Customer` | 空 | FNumber,FName,FDocumentStatus,FSELLER.FName,FSALDEPTID.FName,FADDRESS,FTEL,FCreateDate |
| 供应商列表 | `BD_Supplier` | 空 | FNumber,FName,FDocumentStatus,FAddress,FCreateDate |
| 即时库存 | —（SCM 接口） | — | 参数是 **JSON 字符串**：`{"fstocknumbers","fmaterialnumber","isshowauxprop","isshowstockloc","pageindex","pagerows"}` |
| 应收单列表 | `AR_Receivable` | `FDocumentStatus = 'C'` | FBillNo,FDate,FDocumentStatus,FBillTypeID.FNumber/FName,FSETTLEORGID.FName,FCustomerID.FNumber/FName,FSALEORGID.FName,FSALEDEPTID.FName,FSALEERID.FName,FSALEGROUPID.FName,FCurrencyID.FName,FALLAMOUNTFOR,FRELATEHADPAYAMOUNT,FREMARK,FCreatorId.FName,FCREATEDATE,FBUSINESSTYPE,FISINIT |
| 应付单列表 | `AP_PAYABLE` | `FDocumentStatus = 'C'` | FBillNo,FDate,FDocumentStatus,FBillTypeID.*,FSETTLEORGID.FName,FSUPPLIERID.FNumber/FName,FPURCHASEORGID.FName,FPURCHASEDEPTID.FName,FPURCHASERID.FName,FCurrencyID.FName,FALLAMOUNTFOR,FRelateHadPayAmount,FREMARK,FCreatorId.FName,FCREATEDATE,FBUSINESSTYPE |
| 收款单列表 | `AR_RECEIVEBILL` | `FDocumentStatus = 'C'` | FBillNo,FDate,FDocumentStatus,FBillTypeID.*,FCONTACTUNIT.FNumber/FName,FRECAMOUNT,FRECAMOUNTFOR,FREALRECAMOUNT,FREALRECAMOUNTFOR,FSALEORGID.FName,FSALEDEPTID.FName,FSALEERID.FName,FCurrencyID.FName,FWRITTENOFFSTATUS,FPOSTDATE,FBUSINESSTYPE,FPURPOSEID.FName,FREMARK,FCREATORID.FName,FCREATEDATE |
| 付款单列表 | `AP_PAYBILL` | `FDocumentStatus = 'C'` | FBillNo,FDate,FDocumentStatus,FBillTypeID.*,FCONTACTUNIT.FNumber/FName,FPAYAMOUNT,FPAYAMOUNTFOR,FPURCHASEORGID.FName,FPURCHASEDEPTID.FName,FPURCHASERID.FName,FCurrencyID.FName,FSETTLETYPEID.FName,FWRITTENOFFSTATUS,FBUSINESSTYPE,FREMARK,FCREATORID.FName,FCREATEDATE |
| 检验单列表 | `QM_InspectBill` | `FBillTypeID.FName='来料检验单'` / `'产品检验单'` / `'发货检验单'` | FBillNo,FDate,FDocumentStatus,FBillTypeID.FName,FMaterialId.FNumber/FName,FQualifiedQty,FUnQualifiedQty,FCreatorId.FName,FCreateDate |
| 采购订单列表 | `PUR_PurchaseOrder` | `FDocumentStatus='C'` | FBillNo,FDate,FDocumentStatus,FSupplierId.FNumber/FName,FPurchaserId.FName,FPurchaseDeptId.FName,FPurchaseOrgId.FName,FBillTypeID.FName,FBillAllAmount,FCurrencyID.FName |
| 采购收料单 | `PUR_ReceiveBill` | `FDocumentStatus='C'` | FBillNo,FDate,FDocumentStatus,FSupplierId.*,FPurchaserId.FName,FPurchaseDeptId.FName,FBillTypeID.FName |
| 采购入库单 | `STK_InStock` | `FDocumentStatus='C'` | FBillNo,FDate,FDocumentStatus,FBillTypeID.FName,FStockOrgId.FName,FSupplierId.*,FStockId.FName,FSTOCKERID.FName |
| 销售出库单 | `SAL_OUTSTOCK` | `FDocumentStatus='C'` | FBillNo,FDate,FDocumentStatus,FBillTypeID.FName,FSaleOrgId.FName,FStockOrgId.FName,FStockId.FName,FCustomerID.FNumber/FName,FNote,FReceiveAddress,FCreateDate |
| 其他出库单 | `STK_MISDELIVERY` | `FDocumentStatus='C'` | FBillNo,FDate,FDocumentStatus,FBillTypeID.FName,FStockOrgId.FName,FStockId.FName,FCustId.FNumber/FName,FNote,FCreateDate |
| 销售退货单 | `SAL_RETURNSTOCK` | `FDocumentStatus='C'` | FBillNo,FDate,FDocumentStatus,FBillTypeID.FName,FSaleOrgId.FName,FStockId.FName,FRetcustId.FNumber/FName,FNote,FReceiveAddress,FCreateDate |
| 发货通知单 | `SAL_DeliveryNotice` | `FDocumentStatus='C'` | FBillNo,FDate,FDocumentStatus,FCustomerID.FNumber/FName,FBillTypeID.FName |

### 4.1 写接口请求体要点（逐条）★68

| 接口（Apipost #） | FormId | 请求体要点 |
|---|---|---|
| 销售订单创建 Save（#18） | `SAL_SaleOrder` | `{Creator:"", NeedUpDateFields:[], Model:{ FBILLTYPEID:{FNumber:"XSDD01_SYS"}, FSaleOrgId:{FNumber:"100"}, FCustId:{FNumber:"客户编码"}, FDATE:"2026-08-07", FBusinessType:"NORMAL", FSaleDeptId:{FNumber}, FSalerId:{FNumber}, FSaleOrderEntry:[{FMATERIALID:{FNumber}, FUNITID:{FNumber:"Pcs"}, FQty:10, FTaxPrice:100, FEntryTaxRate:"13.00", FDeliveryDate:"2026-08-20"}] }}`；保存后保持"创建"状态（不调 Submit/Audit） |
| 销售订单 提交/审核（#19/#20） | `SAL_SaleOrder` | `{"parameters":["SAL_SaleOrder","{\"Ids\":\"单据内码\"}"]}` |
| 新增客户 Save（#28） | `BD_Customer` | `Model:{ FCreateOrgId:{FNumber:"100"}, FUseOrgId:{FNumber:"100"}, FNumber:"客户编码", FName:"客户名称", FSELLER:{FNumber:"业务员编码"}, FSALDEPTID:{FNumber:"销售部门编码"}, FADDRESS, FTEL, BD_CUSTCONTACT:[{FNAME:"联系人", FMOBILE:"手机"}] }`；FNumber 留空则由系统自动生成编码 |
| 客户 提交/审核（#29/#30） | `BD_Customer` | `{"Ids":"客户内码"}` |
| 新增供应商 Save（#33） | `BD_Supplier` | `Model:{ FCreateOrgId, FUseOrgId, FNumber, FName, SupplierBase:{FAddress, FStaffId:{FNumber:"采购员编码"}, FDeptId:{FNumber:"采购部门编码"}}, SupplierContact:[{FContact, FMobile, FTel}] }` |
| 供应商 提交/审核（#34/#35） | `BD_Supplier` | `{"Ids":"供应商内码"}` |
| 创建采购订单 Save（#55） | `PUR_PurchaseOrder` | 原文只写占位 `"JSON.stringify(Model对象)"`；真实结构见示例说明 §7④（`FPOOrderEntry` 明细、字段顺序敏感，见 §8 #6） |
| 创建来料检验单 Save（#51） | `QM_InspectBill` | 原文只写占位 `"JSON.stringify(Model对象)"`；流程同样 Save→Submit→Audit |
| View 类（#8/#10/#12/#22/#24/#27/#32/#39/#41/#50/#54） | 各单据 | `parameters:[FormId, "{\"Number\":\"单号\",\"Id\":\"\"}"]`；Apipost 中一半写 JSON 字符串、一半写对象 `{"Number":"","Id":""}`（#39/#41/#50/#54 是空串占位） |

> ⚠️ ★68：#18/#28/#33 的原始 body **没有 `parameters` 外壳**（直接是 `{Creator,NeedUpDateFields,Model}`）；实际调用须包成 `{"parameters":[FormId, "<数据包 JSON 字符串>"]}`。
> 所有写接口：Save 返回 `Result.Id`（内码，数字）→ 后续 Submit/Audit/Delete 传 `{"Ids":"<Id 字符串>"}`。

---

## 5. 核心调用范式（可直接照抄的请求体）

### 5.1 ExecuteBillQuery（列表查询，最常用）
```json
{ "parameters": [{
  "FormId": "SAL_SaleOrder",
  "FieldKeys": "FBillNo,FDate,FDocumentStatus,FCustId.FNumber,FSalerId.FName,FBillAllAmount",
  "FilterString": "FDate >= '2026-01-01'",
  "OrderString": "FBillNo DESC",
  "TopRowCount": 0, "StartRow": 0, "Limit": 2000, "SubSystemId": ""
}]}
```
- 过滤写法：字符串用**单引号** `FDocumentStatus='C'`；模糊 `like '%关键词%'`；日期 `FDate>='2026-01-01'`；`and` 连接。
- 返回：二维数组（行顺序=FieldKeys，无表头），日期形如 `"2023-12-29T00:00:00"`。
- ⚠️ 示例里普遍写 `Limit: 100000`；官方 docx 说单次上限 2000（可调到 10000）→ 稳妥做法：按 2000 一页 + `StartRow` 翻页。

### 5.2 View（单据详情 / 取多语言名称）
```json
{ "parameters": ["BD_Customer", { "Number": "00.00003", "Id": "" }] }
```
- 返回 `Result.Result` 内字段名**去 F 前缀**（`Name`/`MaterialId`/`BillNo`）；名称在 `Name[0].Value`（`Key:2052` 中文）。
- ⚠️ 客户/供应商 `FName` 用 ExecuteBillQuery 查**返回空**，必须用 View 取。
- Apipost 中 data 有写 JSON 字符串的（`"{\"Number\":\"XSDD009109\",\"Id\":\"\"}"`）也有直接写对象的（`{"Number":"","Id":""}`）——两种都被示例使用。

### 5.3 Save → Submit → Audit（写操作三连）
```json
// Save: parameters = [FormId, JSON字符串(Model)]
{ "parameters": ["SAL_SaleOrder", { "Creator": "", "NeedUpDateFields": [], "Model": { ... } }] }
// Submit / Audit / UnAudit / Delete: parameters = [FormId, {"Ids":"内码"}]
{ "parameters": ["SAL_SaleOrder", { "Ids": "2000000251" }] }
```
- Save 返回 `Result.Id`（内码，后续 Submit/Audit/Delete 要用）、`Result.Number`（单号）。
- 提交/审核/删除必须用 **Ids（内码）**；官方 docx 示例用 `Numbers:["单号"]`，实测文档强调"不能传 Numbers"（以实测为准；Numbers 批量删除在 HTML 文档也有示例，两者并存）。
- 审核通过后单据 `FDocumentStatus='C'`；不 Submit/Audit 停留在暂存，不参与库存与账务。
- 删除已审核必须先 `UnAudit`；批量删除流程：查状态 → 已审核/审核中先 UnAudit → Delete。

### 5.4 Push（下推）
```json
{ "parameters": ["PRD_MORPT", {
  "Ids": "汇报单内码", "Numbers": [], "RuleId": "PRD_MORPT2INSTOCK",
  "TargetBillTypeId": "23f62df80a644d05bce25d9d22c69d8f", "TargetOrgId": "0",
  "TargetFormId": "PRD_Instock", "IsEnableDefaultRule": "false", "CustomParams": {}
}]}
```
| 字段 | 说明 |
|---|---|
| Ids / Numbers | 源单单据内码（逗号分隔）/ 单号集合，二选一 |
| EntryIds | 分录内码（按分录下推必录；此时 Ids/Numbers 不填，否则整单下推） |
| RuleId | 转换规则内码（未启用默认规则时必录） |
| TargetBillTypeId | 目标单据类型内码（非必录） |
| TargetOrgId | 目标组织内码（非必录） |
| TargetFormId | 目标单据 FormId（启用默认规则时必录） |
| IsEnableDefaultRule | 是否启用默认转换规则（默认 false） |
| CustomParams | 自定义参数字典 |

- 返回下游单据 `Id/Number`；下推成功后**仍要 Submit → Audit** 才生效。
- Push（带源单关联、自动带出物料/数量，只需补数量与仓库）优于 Save（从零填全字段）。
- ★68 **下推后要改数量/仓库**：可在 Push 与 Submit 之间**插入一次 Save（带上目标单内码）**完成改单，再 Submit/Audit（Java/Python 文档 §12 提示）。
- ★68 下推失败示例信息：`Result.Errors[].Message` 如「源单类型/状态不允许下推」「某物料启用批号管理无法自动下推」。

### 5.5 即时库存 GetInventoryData（★68 修正：文档里是**两种写法、两个端点**）

**写法 A（示例说明 §3⑦/§6①，SCM 命名空间，对象型）**：
URL `.../K3Cloud/Kingdee.K3.SCM.WebApi.ServicesStub.InventoryQueryService.GetInventoryData,Kingdee.K3.SCM.WebApi.ServicesStub.common.kdsvc`
```json
{ "parameters": [{ "MaterialNumber": "物料编码", "StockNumber": "仓库编码",
  "QryProperty": { "Level": 1, "SummaryType": 2 }, "Start": 0, "Limit": 100 }] }
```

**写法 B（Apipost #13 / Java §11.3，BOS InventoryService，JSON 字符串型）**：
URL `.../K3Cloud/Kingdee.BOS.WebApi.ServicesStub.InventoryService.GetInventoryData.common.kdsvc`
```json
{ "parameters": ["{\"fstocknumbers\":\"\",\"fmaterialnumber\":\"\",\"isshowauxprop\":true,\"isshowstockloc\":true,\"pageindex\":1,\"pagerows\":50}"] }
```
- 写法 B 参数：`fstocknumbers` 仓库编码(逗号分隔, 空=全部)、`fmaterialnumber` 物料编码、`isshowauxprop` 辅助属性、`isshowstockloc` 仓位、`pageindex/pagerows` 分页（跟别的 StartRow/Limit 不一样）。
- 写法 B 的 `parameters` 里是 **JSON 字符串**（对象被字符串化），是文档所说「唯一参数形式特殊」的接口；写法 A 是常规对象但字段名 PascalCase（MaterialNumber/StockNumber/QryProperty/Start/Limit）。
- **两套端点/形态并存，联调先确认账套实际走哪套**（见 §12 #2）。
- 返回：写法 A 示例为 `{"Result":{"ResponseStatus":{...},"Result":[[...]]}}` 二维数组；列序取决于 QueryColumns，未传用系统默认列（物料/仓库/单位/即时库存/锁定库存/在途库存/可用库存）；可用库存 = 即时库存 − 锁定库存（不含在途）。

### 5.6 应收应付汇总（组合查询，文档给的逻辑）
- 应收 = `AR_Receivable` 的 `FAllAmountFor` 按客户编码汇总；已收 = `AR_RECEIVEBILL` 的 `FRECAMOUNTFOR` 按客户编码汇总；未收 = 应收 − 已收。应付同理（`AP_PAYABLE.FALLAMOUNTFOR` / `AP_PAYBILL.FPAYAMOUNTFOR`）。
- 需**分别查两张表**再按往来单位编码合并：应收单用 `FCustomerID.FNumber`，收款单用 `FCONTACTUNIT.FNumber`。
- ⚠️ 汇总表已收/已付为 0 的常见原因：用了应收/应付单的"实收字段"而不是独立收款/付款单。

---

## 6. FormId / 单号前缀 / 单据速查

| 分类 | FormId | 中文 | 单号前缀 | 关键明细实体 |
|---|---|---|---|---|
| 销售 | `SAL_SaleOrder` | 销售订单 | XSDD | FSaleOrderEntry（+SaleOrderFinance/SaleOrderPlan/SaleOrderClause…） |
| 销售 | `SAL_OUTSTOCK` | 销售出库单 | XSCKD | SAL_OUTSTOCKENTRY |
| 销售 | `SAL_RETURNSTOCK` | 销售退货单 | XSTHD | SAL_RETURNSTOCKENTRY |
| 销售 | `SAL_DeliveryNotice` | 发货通知单 | — | — |
| 生产 | `PRD_MO` | 生产订单 | MO | TreeEntity（明细） |
| 生产 | `PRD_MORPT` | 生产汇报单 | SCHB | PRD_MORPTENTRY / Entity |
| 生产 | `PRD_Instock` | 生产入库单 | SCRK | Entity |
| 工程 | `ENG_BOM` | 物料清单 BOM | —（形如 物料编码_V1.0） | ENG_BOMCHILD（**仅 View 可取**） |
| 基础 | `BD_MATERIAL` | 物料（10 子表） | — | MaterialBase/Stock/Sale/Purchase/Plan/Produce/QM/AuxPty/InvPty/Subcon |
| 基础 | `BD_Customer` | 客户（90 顶层字段） | — | BD_CUSTCONTACT/BD_CUSTBANK/BD_CUSTOMEREXT/BD_CUSTORDERORG |
| 基础 | `BD_Supplier` | 供应商 | — | SupplierBase（地址/采购员/部门）/ SupplierContact |
| 基础 | `BD_Department` | 部门 | — | — |
| 基础 | `HR_EMPINFO` | 员工 | — | ⚠️ 示例文档另写 `BD_EMPLOYEE`，以账套为准 |
| 基础 | `BD_Stock` | 仓库 | — | — |
| 基础 ★68 | `BD_UNIT` | 计量单位 | — | FNumber/FName/FUnitGroupId.FNumber/FIsBaseUnit（是否基本单位） |
| 基础 ★68 | `BD_UNITGROUP` | 单位组 | — | FNumber/FName/FBaseUnitNumber（基本单位）/FIsConvertEnable（启用换算） |
| 销售 | `BD_SAL_PriceList` | 销售价目表（**是单据**） | XSJMB | FEntity（价格明细，**不是 FSAL_PRICELISTENTRY**）/ FEntity2（适用客户：FCustID + FIsDefList） |
| 财务 | `AR_Receivable` | 应收单 | AR | AP_PAYABLEENTRY 类明细（文档笔误处写作 AP_PAYABLEENTRY） |
| 财务 | `AP_PAYABLE` | 应付单 | AP | — |
| 财务 | `AR_RECEIVEBILL` | 收款单（96 顶层字段） | SKD | RECEIVEBILLENTRY / RECEIVEBILLSRCENTRY / RECEIVEBILLREC |
| 财务 | `AP_PAYBILL` | 付款单（102 顶层字段） | FKD | PAYBILLENTRY / PAYBILLSRCENTRY / PAYBILLPAYABLE / FPAYBILLMORERECENTRY |
| 质量 | `QM_InspectBill` | 检验单（IQC/FQC/OQC 共用） | IQC/FQC/OQC | Entity（检验方案/检验项目 ItemDetail） |
| 采购 | `PUR_PurchaseOrder` | 采购订单 | CGDD | **FPOOrderEntry** |
| 采购 | `PUR_ReceiveBill` | 采购收料单 | CGSL | — |
| 采购 | `STK_InStock` | 采购入库单 | CGRK | — |
| 库存 | `STK_MISDELIVERY` | 其他出库单 | QTCK | BillEntry |

**状态/枚举速查**：

| 项 | 值 |
|---|---|
| `FDocumentStatus` | A=草稿，B=审核中，C=已审核 |
| 销售订单 `FBusinessType` | NORMAL |
| 生产订单 `FStatus` | 2=计划，3=开工，5=已完工（**非挂起**）；完工判断 `RptFinishQty == Qty` |
| 生产汇报单据类型 | `SCHBD01_SYS`=入库汇报（**可下推**）；`SCHBD02_SYS` 不能下推 |
| 质检单 `InspectResult` | 1 合格 / 2 不合格 / 3 让步接收 / 4 待检 / 5 复检 |
| 质检单 `QCStatus` | 0 未检验 / 1 检验中 / 2 已检验 / 3 检验完成 |
| 价目表 `FPriceObject` | A 客户 / B 客户类别 / C 销售员 / D 销售组 / E 无 |
| `lcid` | 2052 简中 / 1033 英文 / 3076 繁体 |

### 6.1 字段附录要点（完整字段见独立文件）★68

全量字段清单已落 **`WebAPI字段附录-全量字段清单.md`** + **`kingdee-webapi-field-appendix.json`**（HTML §11 解析：**10 个表单块 / 36 个字段分组 / 1217 个字段条目 + 2 条子表附注**，均来自 View 实测）：

| 表单块 | 顶层字段数 | 子表 / 分组（字段数） |
|---|---:|---|
| `SAL_SaleOrder` 销售订单 | 86 字样（顶层 62） | SaleOrderEntry 189、SaleOrderFinance 37、SaleOrderPlan 21、SaleOrderClause/SalOrderRec/RecMentEntry 17 |
| `PRD_MO` 生产订单 | 42（顶层 31） | TreeEntity（生产订单明细）91 |
| `PRD_MORPT` 生产汇报单 | 26（顶层 18） | PRD_MORPTENTRY 60 |
| `PRD_Instock` 生产入库单 | 45（顶层 31） | Entity（入库明细）56 |
| `BD_Customer` 客户 | 90（顶层 63） | 名称子表（多语言）8、BD_CUSTBANK 10、BD_CUSTCONTACT/BD_CUSTORDERORG/BD_CUSTOMEREXT 19 |
| `BD_MATERIAL` 物料 | 42 顶层 + 10 子表 | 顶层 28、名称 10、MaterialBase 30、MaterialStock 24、MaterialSale 14、MaterialPurchase 13、MaterialPlan 22、MaterialProduce/MaterialQM 31、其它子表 16 |
| `AR_RECEIVEBILL` 收款单 | 96（顶层 66） | RECEIVEBILLENTRY 31、RECEIVEBILLSRCENTRY/RECEIVEBILLREC 19 |
| `AP_PAYBILL` 付款单 | 102（顶层 68） | PAYBILLENTRY 55、PAYBILLSRCENTRY/PAYBILLPAYABLE/FPAYBILLMORERECENTRY 24 |
| `AR_Receivable` / `AP_PAYABLE` | 应收 24 / 应付 12 核心字段 | — |
| 其他基础资料 | — | ENG_BOM 7（附注：子表 ENG_BOMCHILD 子项明细）、BD_Stock 3、BD_DEPARTMENT 3、BD_EMPLOYEE 6 |

**各单据关键字段补充 ★68**：
- **客户**：多语言名称子表 `Name/Key/Value/LocaleId`；`BD_CUSTBANK` 字段 `BANKCODE/CURRENCYID/ACCOUNTNAME/ISDEFAULT/COUNTRY/OPENBANKNAME/BankTypeRec/CNAPS/BankDetail`；联系人 `FNAME/FMOBILE/FTel/IsDefault`；`BD_CUSTORDERORG` 字段 `OrderOrgId/ISDEFAULT/EnableSL/FreezeStatus/FreezeLimit/PROVINCE/CITY/MarginLevel/FDebitCard/SettleId/ChargeId`。
- **供应商**：`SupplierBase` 放地址/采购员/部门（`FAddress`/`FStaffId`/`FDeptId`），顶层没有 FAddress；联系人子表 `SupplierContact`（`FContact/FMobile/FTel`）。
- **销售价目表 `BD_SAL_PriceList`**（单据）：列表 `FNumber,FName(View),FDocumentStatus,FCurrencyId.FName,FIsIncludedTax,FPriceObject`；明细 `FEntity`（**不是 FSAL_PRICELISTENTRY**）：`FENTRYID/FMaterialId/FUnitID/FPriceBase/FToQty/FPrice/FDownPrice/FEntryEffectiveDate/FEntryExpiryDate`；**价格字段顺序敏感**：`FPriceBase→FToQty→FPrice→FDownPrice`；适用客户 `FEntity2`：`FENTRYID/FCustID/FIsDefList`；`FNumber` 留空自动编号；创建后需 Submit→Audit，只有已审核（C）才能取价。
- **检验单 `QM_InspectBill` 明细 Entity**：`QCSchemeId/MaterialId/InspectQty/SampleQty/QualifiedQty/UnqualifiedQty/InspectResult/QCStatus/ItemDetail`；`ItemDetail` 检验项目子表（检验项目/标准值/上限/下限/实测值/判定结果/备注）。📌 实测：测试账套 `QCSchemeId`、`ItemDetail` 多为空，质检方案基础资料 `QM_QCScheme` 也为空；正式环境配了检验方案才有数据。
- **销售订单**：`FBusinessType=NORMAL`；列表真实返回示例 `["XSDD001319","2023-12-29T00:00:00","C","00.00223",null,5900.0]`（注意 `FSalerId.FName` 可能为 null）。
- 字段里还有个别非 F 前缀/特殊大小写条目照原文收录：`Id`、`FFormId`、`MOdifyDate`、`ISINIT`。

---

## 7. 字段命名与引用规则

- **过滤/取编码名称**：基础资料用 `字段.FNumber` / `字段.FName`；组织字段 `FSaleOrgId.FNumber`；过滤条件用编码。
- **View vs ExecuteBillQuery 字段名**：View 返回**去掉 F 前缀**的字段（`MaterialId`/`BillNo`/`Name`）；ExecuteBillQuery 必须写**全名带 F**（`FMATERIALID`/`FBillNo`）。
- **字段大小写别搞错**：`FMaterialID` vs `FMaterialId`；应收单销售员是 `FSALEERID`（全大写），不是 `FSalerID`；销售出库单明细 `FMaterialID` 大写 ID、销售退货单明细 `FMaterialId` 小写 id（文档实测如此，照抄）。
- **往来单位字段随单据变**：`AR_Receivable`→`FCustomerID`；`AP_PAYABLE`→`FSUPPLIERID`；`AR_RECEIVEBILL`/`AP_PAYBILL`→`FCONTACTUNIT`；`SAL_OUTSTOCK`/`SAL_DeliveryNotice`→`FCustomerID`；`STK_MISDELIVERY`→`FCustId`；`SAL_RETURNSTOCK`→`FRetcustId`；`PUR_PurchaseOrder`/`PUR_ReceiveBill`/`STK_InStock`→`FSupplierId`；`QM_InspectBill` 来料→`FSupplierId`、发货→`FCustomerID`、产品→无。
- **收款单/付款单**：往来单位叫 `FCONTACTUNIT`；收款金额 `FRECAMOUNT`(原币)/`FRECAMOUNTFOR`(本币)/`FREALRECAMOUNT`/`FREALRECAMOUNTFOR`；付款 `FPAYAMOUNT`/`FPAYAMOUNTFOR`。字段附录里列出的是去掉 F 前缀的 View 形态（`RECEIVEAMOUNTFOR`/`RECAMOUNTFOR` 等）。
- ⚠️ 不存在的字段（文档明确点出）：应收/应付单无 `FNOTWRITTENOFFAMOUNTFOR`；付款单无 `FPAYTYPEID`。

---

## 8. 踩坑清单（35 条，源自 §11「已知的坑」+ FAQ + MES 坑 + ★68 复读补遗）

| # | 现象 | 原因 / 解法 |
|---:|---|---|
| 1 | 客户/供应商名称空 | ExecuteBillQuery 取不到多语言 `FName`，必须 View → `Name[0].Value` |
| 2 | 应收单销售员报字段不存在 | 是 `FSALEERID` 不是 `FSalerID` |
| 3 | 生产下推失败 | 汇报单类型须 `SCHBD01_SYS`（入库汇报）；且 `FQuaQty > FStockInSelQty` |
| 4 | 批号传字符串报错 | `FLot` 要传字典 `{"FNumber":"值"}` |
| 5 | FStatus=5 是挂起？ | 不是，5=已完工；完工看 `RptFinishQty == Qty` |
| 6 | 创建采购订单价格存为 0 | 字段顺序问题：明细实体必须 `FPOOrderEntry`，顺序 `FMATERIALID→FSTOCKUNITID→FUNITID→FPRICEUNITID→FOrderQty→FStockQty→FPriceUnitQty→FTaxPrice→FEntryTaxRate`（PowerShell 要 `[ordered]`） |
| 7 | 销售订单取不到价 | 三条件缺一不可：价目表已审核 C + 价目表关联客户（FEntity2 或 FLimitCustomer）+ 取价策略（时点=保存、来源含价目表） |
| 8 | 保存/删除报「XX使用业务单据XX冲突」 | 金蝶单据锁定：被金蝶客户端用户占用，让占用方关闭；UnlockBill 通常无权限 |
| 9 | 修改单价保存成功但价格没变 | WebAPI 无法更新已存在分录的明细字段（数量/价格），需删除重建或在金蝶界面改 |
| 10 | 列表金额全是 0 | 创建时价格字段没生效 → 字段顺序（见 #6） |
| 11 | 查询报字段不存在 | 拼写/大小写/后缀错；对照字段附录 |
| 12 | 保存/审核无反应 | 未登录或 Session 失效；看 `IsSuccess` 和 `Errors` |
| 13 | 汇总表已收/已付为 0 | 统计独立收款单/付款单，不用应收/应付单的实收字段 |
| 14 | HTTP 200 但结果错误 | 金蝶业务错误也返回 200，必须解析 `LoginResultType` / `IsSuccess` |
| 15 | 运行时偶发「未登录」 | 会话过期（20/60 分钟）→ 自动重登；回传**全部** Cookie（含 tgw_l7_route） |
| 16 | 多节点偶发登录态丢 | 漏了网关 Cookie `tgw_l7_route` |
| 17 | 每个模块各自登录 → 401/互相覆盖 | 会话/HttpClient 全局单例 |
| 18 | Node/JS 前端 Cookie 不生效 | 跨域 → 同源代理（localhost:8090）或后端中转 |
| 19 | Submit/Audit 传了单号报错 | 传 Save 返回的 `Id`（内码） |
| 20 | 只 Save 未 Submit/Audit | 停留在暂存，不参与库存与账务 → 三步走，每步校验 IsSuccess |
| 21 | GetInventoryData 参数形态不对 | ★68 两套写法：SCM 端点 `InventoryQueryService` 用对象（MaterialNumber/StockNumber/QryProperty/Start/Limit）；BOS `InventoryService` 端点 parameters 内是 JSON 字符串（fstocknumbers…）。认错端点/形态都会失败，见 §5.5 |
| 22 | 报工重复回写 | 回写前按 `FMobillno`（来源生产订单号）查重；失败重试队列也要先查重 |
| 23 | BOM 子件取不到 | 子件明细只能 View，列表查询拿不到 |
| 24 | 下推报「找不到规则」 | 核对 `RuleId` 与 `TargetBillTypeId`（类型 ID 因账套而异） |
| 25 | 查询返回列顺序错乱 | 返回二维数组按 FieldKeys 顺序、无表头 → 按字段名自行封装字典 |
| 26 | 中文乱码 | 请求体统一 UTF-8；Python 用 `ensure_ascii=False` |
| 27 | 生产汇报单 SchedType | 只有"入库汇报"SCHBD01_SYS 才可下推（汇总已在 #3） |
| 28 | ★68 价目表明细实体名/顺序错 | 明细实体是 `FEntity`（不是 FSAL_PRICELISTENTRY）；价格字段顺序 `FPriceBase→FToQty→FPrice→FDownPrice` |
| 29 | ★68 价目表不取价 | 须①已审核 C ②关联客户（FEntity2 或 FLimitCustomer）③取价策略「时点=保存、价格来源含价目表」；缺一不取价 |
| 30 | ★68 下推后要改数量/仓库 | Push → 插一次 Save（带目标单内码）→ Submit → Audit |
| 31 | ★68 批量保存 DIndex 对不上行 | 启用了 BatchCount 时 DIndex 是每批次内顺序，不是全局顺序 |
| 32 | ★68 简单账表查询无数据/慢 | `Model` 必录（报表快捷过滤条件）；FieldKeys 动态字段须在结果集中；账表用临时表，高频查询会引发性能问题 |
| 33 | ★68 登录返回 0 当成功 | 0=PWError（账号或密码错）；只有 1 是成功（管理员 `-5` 可视为允许），-2/-3 密码不通过、-1 失败、-4 警告、-6 未绑定、-7 激活 |
| 34 | ★68 照抄 Apipost Save body 报参数错 | #18/#28/#33 的 body 没包 `parameters` 外壳，须包 `{"parameters":[FormId,"<数据包字符串>"]}` |
| 35 | ★68 写操作跑在正式账套 | 项目约定：Save/Submit/Audit 只在测试账套，正式账套只读（Java 文档 §6.4 / MES §10.3 铁律） |

---

## 9. 财务域专节（应收 / 应付 / 收款 / 付款）

**四表单核心字段对照**：

| 单据 | FormId | 单号前缀 | 往来单位 | 金额字段（查询用） | 状态字段 |
|---|---|---|---|---|---|
| 应收单 | `AR_Receivable` | AR | `FCustomerID` | `FALLAMOUNTFOR`（应收本币）；`FRELATEHADPAYAMOUNT`（已核销/已收） | FDocumentStatus / FWRITTENOFFSTATUS / FOPENSTATUS |
| 应付单 | `AP_PAYABLE` | AP | `FSUPPLIERID` | `FALLAMOUNTFOR`；`FRelateHadPayAmount`（注意大小写与应收不同） | 同上 |
| 收款单 | `AR_RECEIVEBILL` | SKD | `FCONTACTUNIT` | `FRECAMOUNT`/`FRECAMOUNTFOR`；`FREALRECAMOUNT`/`FREALRECAMOUNTFOR` | FWRITTENOFFSTATUS / FPOSTDATE |
| 付款单 | `AP_PAYBILL` | FKD | `FCONTACTUNIT` | `FPAYAMOUNT`/`FPAYAMOUNTFOR`；`PAYTOTALAMOUNTFOR`（应付总额本币） | FWRITTENOFFSTATUS |

- 应收单关键字段：FBillNo/FDate/FDocumentStatus/FBillTypeID/FSETTLEORGID/FCustomerID/FSALEORGID/FSALEDEPTID/FSALEERID/FSALEGROUPID/FCurrencyID/FALLAMOUNTFOR/FRELATEHADPAYAMOUNT/FREMARK/FBUSINESSTYPE/FISINIT/FCreatorId/FCREATEDATE；另有 `NOTWRITTENOFFAMOUNTFOR`(未核销)/`OPENSTATUS`/`FRedBlue`(红蓝字)。
- 收款单明细 `RECEIVEBILLENTRY` 含：`SETTLETYPEID`(结算方式)、`ACCOUNTID`(收款账户)、`PURPOSEID`(用途)、`REALRECAMOUNTFOR`、`FPOSTDATE` 等；源单子表 `RECEIVEBILLSRCENTRY`(SRCBILLNO/SRCBILLID/…)、`RECEIVEBILLREC`。
- 付款单明细 `PAYBILLENTRY` 含：`FACCOUNTID`(付款账户)、`FPAYAMOUNTFOR`、`PURPOSEID`、`FPOSTDATE` 等；源单 `PAYBILLSRCENTRY`、`PAYBILLPAYABLE`、`FPAYBILLMORERECENTRY`。
- **往来单位名称补全 View 接口**（Apipost #45）：注释写明 `ExecuteBillQuery 取不到基础资料多语言名称(FName返回空)`，必须 View，名称在 `Result.Result.Name[0].Value`；客户 `BD_Customer` / 供应商 `BD_Supplier`。
- ⚠️ **应收应付汇总**（#44）注意：单条 ExecuteBillQuery 的 `parameters` 只能放一个查询对象；"汇总报表"示例在同一条里放了两个对象（应收+收款）——实际调用需**拆成两次请求**再合并。
- 与易仓代码层对应：财务域应收/应付/收款/付款是易仓推单/对账的落点，与 `财务模块实操手册-知识提炼.md` 的"单据流决定账务流"互证。

---

## 10. MES 专章要点（对接文档 §10-13）

### 10.1 分工与主线
- 金蝶管"计划与账"，MES 管"执行与现场"；金蝶下生产订单 → MES 排产/派工/报工/质检/完工 → 回写形成单据与账务。
- 主线：**取数** = ExecuteBillQuery + View；**写数** = Save → Submit → Audit；**派生下游** = Push。

### 10.2 六大场景

| # | 场景 | 方向 | 单据/接口 | MES 动作 |
|---:|---|---|---|---|
| 1 | 生产订单下发 | 读 | PRD_MO 列表+详情 | 拉已审核工单生成车间任务 |
| 2 | 生产汇报回写 | 写 | PRD_MORPT Save→Submit→Audit | 回写汇报数量/合格数/工时 |
| 3 | 完工入库 | 写 | PRD_MORPT→PRD_Instock 下推 Push | 完工后下推生产入库单 |
| 4 | 物料/BOM 同步 | 读 | BD_MATERIAL、ENG_BOM | 主数据同步、齐套分析 |
| 5 | 库存查询 | 读 | GetInventoryData | 齐套/备料检查 |
| 6 | 质量检验 | 读写 | QM_InspectBill | 拉待检单、回写检验结果 |

### 10.3 三条铁律
1. **会话全局共享且自动续期**（MES 是 7×24 长驻服务，绝不能每模块各自登录）。
2. **写入必须走完整状态机 Save→Submit→Audit**（只 Save 不 Submit/Audit 停滞在暂存；每步 IsSuccess=false 即中断并记录 `Errors[0].Message`）。
3. **写操作只在测试账套**（正式账套只读，联调先确认当前 acctid）。

### 10.4 五种语言示例差异（第 5/12 章）

| 语言 | 会话容器 | 该语言常见坑 / 语言版三条铁律（★68） |
|---|---|---|
| Java | `HttpClient + CookieManager`（JDK 11+；Gson） | CookieManager 必须挂到 HttpClient；HttpClient 要单例；Gson 建 `Map<String,Object>` 调 `client.Execute<...>` |
| Python | `requests.Session()` | session 实例单例；请求体用 `json=...` + `ensure_ascii=False` 避免中文转义；`timeout` 要设 |
| Go | `http.Client + cookiejar` | ①client（含 jar）全局单例，每请求新建会丢会话；②JSON 数字经 `map[string]any` 是 float64，取 LoginResultType 要断言 float64，生产建议用结构体；③示例用 must1 简化，生产要逐个处理 err |
| C# | `HttpClientHandler + CookieContainer` | ①HttpClient 全局单例（每次 new 耗尽 socket，且不共用 CookieContainer 会丢会话）；②必要时 `AutomaticDecompression = DecompressionMethods.All`；③特性/命名空间注意 |
| PHP | curl 的 COOKIEJAR/COOKIEFILE 文件 | ①两参数必须同时设、Cookie 文件路径固定可写；②多服务器/多进程会并发覆盖 Cookie 文件 → 按用户/进程分文件或 APCu/Redis 存 Cookie 手塞 Cookie 头；③`json_encode` 加 `JSON_UNESCAPED_UNICODE` |

> ★68 五语言版**共同三条铁律**：①会话/HTTP 客户端全局单例（不要每请求/每模块 new）；②Submit/Audit/Delete 传 Save 返回的内码 `Id` 字符串，不传单号；③GetInventoryData（BOS 端点的写法 B）`parameters` 内是 JSON 字符串不是对象。
> ★68 五语言版**共有 13 章同构**：1 阅读指引/2 整体流程/3 登录详解/4 登录信息传递/5 完整示例/6 业务接口调用规范/7 会话有效期与续期/8 常见问题/9 对接检查清单/10-13 MES 专章；差异只在 §5/§12 示例代码、各语言「常见坑」与语言版三条铁律。

### 10.5 幂等与去重
- 拉取按 `FBillNo`/内码唯一键去重；回写前按来源单号（`FMobillno`）查重；失败重试队列重试前查重。

### 10.6 建议的对接方式（Java 文档 §10.4）★68

| 方式 | 说明 | 适用 |
|---|---|---|
| MES 定时轮询拉取（推荐） | 每 N 分钟查「已审核未接收」工单，用单号/内码去重 | 生产订单下发、待检单拉取 |
| MES 事件触发推送 | 报工/完工时实时调写接口回写 | 报工回写、完工入库、检验回写 |
| 金蝶主动推送（可选） | 金蝶配置业务事件，工单审核后推给 MES 回调地址 | 实时性要求高、MES 有公网回调 |

### 10.7 交付前自查清单（★68 补齐两张）

**通用对接检查清单（Java 文档 §9，10 项）**：①账套 ID/API 账号密码正确；②服务器地址网络连通；③登录返回 LoginResultType=1；④用会话容器自动保存 Cookie；⑤业务请求带会话 Cookie；⑥实现过期自动重登；⑦会话实例全局共享；⑧结果解析 IsSuccess 非只看 HTTP；⑨浏览器场景解决跨域；⑩写操作仅在测试账套。

**MES 联调检查清单（Java 文档 §13.3，12 项）**：①确认对接账套（写不落正式）；②登录成功且会话全局单例；③失效自动重登长跑不中断；④拉取 PRD_MO 已审核并按单号去重；⑤BD_MATERIAL、ENG_BOM 同步（BOM 子件用 View）；⑥GetInventoryData 参数为 JSON 字符串（写法 B）；⑦报工走完 Save→Submit→Audit 可查到已审核汇报单；⑧回写前按 FMobillno 查重；⑨完工下推成功且入库单已审核、库存增加；⑩所有写操作校验 IsSuccess 并记 Errors[0].Message；⑪失败回写有重试队列且重试前查重；⑫检验单可正确回写并审核。

### 10.8 手工 Model 采样法（★68 文档提示）

写 Save 时「最快且最不易错的方式」：**先在金蝶界面手工做一张同类型单据 → 用 `View` 把它的 `Model` 结构导出 → 照此拼装本系统请求**（生产汇报单、检验单文档都这么建议）。Push 下推生成的单据自动带出物料/数量，只需补数量与仓库。

---

## 11. 错误码与错误信息

**常见错误代码（V6.0 docx §6，即 `MsgCode`）**：

| 码 | 含义 | 码 | 含义 |
|---:|---|---:|---|
| 0 | 默认 | 8 | 参数错误 |
| 1 | 上下文丢失（**会话丢，重新登录**） | 9 | 指定字段/值不存在 |
| 2 | 没有权限 | 10 | 未找到对应数据 |
| 3 | 操作标识为空 | 11 | 验证失败 |
| 4 | 异常 | 12 | 不可操作 |
| 5 | 单据标识为空 | 13 | 网控冲突 |
| 6 | 数据库操作失败 | 14 | 调用限制 |
| 7 | 许可错误 | 15 | 禁止管理员登录 |

**常见错误信息对照（对接文档 §13.2）**：

| 提示 | 可能原因 |
|---|---|
| 未登录 / 会话无效 / 需要身份验证 | 未带 Cookie 或会话过期 → 查会话容器与自动重登 |
| 找不到单据 / 单据不存在 | FormId 拼写错，或该账套未启用该单据 |
| 字段 xxx 不存在 | 字段名拼写/大小写/后缀错（FMaterialID vs FMaterialId） |
| 单据已提交/已审核，不能重复操作 | 重复 Submit/Audit，需先反审核或查重 |
| 反写失败 / 下推失败 | 源单状态不符（未审核），规则 ID/类型 ID 不对 |
| 数量超出可入库量 | 入库数量 > `FQuaQty − FStockInSelQty` |
| 物料/仓库不允许使用 | 基础资料被禁用（FForbidStatus）或组织不匹配 |

---

## 12. 文档间口径不一与瑕疵（诚实标注）

| # | 问题 | 说明 |
|---:|---|---|
| 1 | **URL 分隔符**：Apipost 中 22 条（财务 8/质量 5/采购 5/库存 58-61）写 `/ServicesStub/DynamicFormService.Execute...`（`/` 而非 `.`） | 其余接口与官方文档都是 `.DynamicFormService.`；疑为文档批量录入笔误，实际以 `.` 写法为准，联调需实测 |
| 2 | **即时库存两套端点 + 两种参数形态** | ★68 复核：① SCM 端点 `Kingdee.K3.SCM.WebApi.ServicesStub.InventoryQueryService.GetInventoryData,Kingdee.K3.SCM.WebApi.ServicesStub.common.kdsvc`（示例说明 §3⑦/§6①）配**对象**参数 `{MaterialNumber,StockNumber,QryProperty:{Level,SummaryType},Start,Limit}`；② BOS 端点 `Kingdee.BOS.WebApi.ServicesStub.InventoryService.GetInventoryData.common.kdsvc`（Apipost #13 / Java §11.3）配 **JSON 字符串** `"{fstocknumbers,...,pageindex,pagerows}"`；另 Java §12 简写 `InventoryService.GetInventoryData`。两套并存，以账套实际为准 |
| 3 | **登录第 4 参** | 示例说明 HTML §2 写 `"100"`（组织）；Apipost/Java 写 `2052`（lcid）→ 以 2052 为准 |
| 4 | **ExecuteBillQuery Limit 上限** | docx 正文"最大不能超过 2000"，同章注意"默认 2000 最大可调到 10000"；Apipost/对接文档示例都写 `100000` → 稳妥按 2000/页分页 |
| 5 | **会话有效期** | docx 20 分钟滑动 vs 对接文档约 60 分钟 → 以服务端配置为准 |
| 6 | **员工 FormId 两种** | Apipost 用 `HR_EMPINFO`；示例说明 §9 写 `BD_EMPLOYEE`；Java 附录 `BD_Department / HR_EMPINFO` → 以账套为准，先试 `HR_EMPINFO` |
| 7 | **View 的 data 形态** | Apipost 同类接口里既有 JSON 字符串（SAL_SaleOrder）也有对象（AR_Receivable）→ 两种示例都出现过，实际按字符串最稳（官方 docx 为字符串） |
| 8 | **Save 明细实体名占位** | Apipost #51 来料检验单、#55 采购订单的 Save 请求体只写 `"JSON.stringify(Model对象)"` 占位，不是真实 Model；采购订单真实结构见示例说明 §7④ |
| 9 | **应收应付汇总示例** | #44 单条参数里放了两个查询对象（应收 + 收款），单次 ExecuteBillQuery 只能一个 → 需拆两次请求 |
| 10 | **FRelateHadPayAmount 大小写** | 应收单 FieldKeys 写 `FRELATEHADPAYAMOUNT`（全大写），应付单写 `FRelateHadPayAmount`（驼峰）——按各单据示例原样写 |
| 11 | **提交单号 vs 内码** | 官方 docx 用 `Numbers`；示例/对接文档强调必须 `Ids`（内码）→ 实测以 `Ids` 为准（HTML §3⑧ 仍有 Numbers 批量删除示例） |
| 12 | **凭据** | 原文档含测试账套账套 ID/账号/密码明文 → 本笔记与 `kingdee-webapi-catalog.json` 已脱敏，请勿回填 |
| 13 | ★68 **Apipost 三条 Save 缺 `parameters` 外壳** | #18 销售订单 / #28 新增客户 / #33 新增供应商 的 body 直接是 `{Creator,NeedUpDateFields,Model}`；其余接口都包 `{"parameters":[...]}`。实际调用要包外壳 |
| 14 | ★68 **LoginBySign 示例发裸对象** | docx 5.1.1 的「无引用组件示例」直接 POST `{acctID,username,appId,timestamp,sign,lcid}`，而 SDK 示例/ValidateUser 用 `{"parameters":[...]}`；以 parameters 包装为主，LoginBySign 不通时可切换试 |
| 15 | ★68 **docx 附件接口笔误** | 部分示例 URL 写成 `DynamicFormService. UploadFile` / `. AttachmentDownLoad`（动作名前带空格）；示例字段写 `FileID`、`" StartIndex"`、`FileNamer`；正确按 §3 表 #23-25 的字段名/动作名 |
| 16 | ★68 **docx GetSysReportData 调用参考复制错** | 5.1.22 的 SDK 调用示例 paramInfo 串成了 WorkflowAudit 的 `FormId/Ids/Numbers/UserId/ApprovalType/PostId`；按 5.1.22 参数说明（FormId+FieldKeys/SchemeId/Model）为准 |
| 17 | ★68 **字段附录夹带子表附注** | 应收单核心字段列表末尾夹了 `<li>子表 AP_PAYABLEENTRY（物料/数量/金额明细）</li>`、ENG_BOM 里夹了 `子表 ENG_BOMCHILD（子项明细）`——是原文附注不是字段，清单里已单列为「附注」 |
| 18 | ★68 **字段附录 badge 数与实列数不一致** | 如 SAL_SaleOrder 标题 badge 写「86 顶层字段」，但顶层实际列 62 条（其他 189 是分录子表等）；本清单保留原文标题并同时标注实际条目数，不臆改 |

---

## 13. 使用边界

- 本册是**接口契约层**：接口地址/参数/请求体/返回/坑；**不含**字段物理表结构（看 `数据库字典/`）、业务走账规则（看 `财务模块实操手册-知识提炼.md`）、易仓侧代码实现（看两工程 docs）。
- 配套文件（``）：
  - `WebAPI接口文档-知识提炼.md`（本册，★68 补遗后 646 行 / 65KB）
  - `kingdee-webapi-catalog.json`（机读目录，★68 增补）：
    - `official_v6_interfaces`：25 个官方接口（action/params/note）
    - `apipost_apis`：53 个（no 沿用源 61 项顺序有跳号；category/name/action/url/description/body_raw，已脱敏；新增 `has_parameters_wrapper`、`url_slash_typo` 两标记）
    - `formids`：27 个常用 FormId 中文/前缀/子表（★68 加 BD_UNIT/BD_UNITGROUP/QM_QCScheme）
    - `field_quirks`：28 条字段级坑（★68 扩补 11 条）
    - `error_codes`（16 码）/ `login_result_type`（★68 全 9 值，含 -2/-1/0）
    - `protocol`（★68 加 `get_inventory_two_forms`/`response_status_shape`/`body_wrapper_caveats`/`login_sign`）
    - `checklists`（★68 通用 10 项 + MES 12 项）/ `language_tips`（★68 五语言）/ `field_appendix`（★68 指针）
  - `WebAPI字段附录-全量字段清单.md` + `kingdee-webapi-field-appendix.json`（★68 新增）：HTML §11 解析，10 表单块 / 36 分组 / 1217 字段条目 / 2 附注
- 原文件（含真实凭据）留在 `<资料目录>/金蝶云星空接口文档/`，**不要整目录复制进交付物/专家包**。
- 专家团**仍未创建**——本批只学习+记录，未获生成指令不动包。
