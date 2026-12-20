# 库存罗盘（GIC）导出 / 下载全链路契约

> 2026-12-04 15:15~15:45 实读整理。数据来源：生产页面逐个 Tab 实地点「下载」抓包、下载中心页面抓包、脱离浏览器的直连端到端验证、hub/gic 源码对照。
> 用途：为「库存罗盘专家团」补上**每个页面的下载能力**——自然语言要下载 → 组装 exportCondition → 发起导出 → 到下载中心取文件 → 把**数据结果 + OSS 下载链接 + 建议 + 行动路径**一起返回客户。
> 与 `gic-api-contract.md`（查询通道）配套；本文件专讲导出通道。

---

## 0. 铁律（沿用最高优先级约束，不可破）

1. **专家团绝对不能走数据库 SQL**。取数（含导出）只能走 HTTP 接口；Hologres 资料仅作字段/口径理解。
2. **token 由本地 `yecai_secure_call.py configure`收集落包外文件、后续优先读取，绝不内置进专家包**。
   - `gic/api`、`hub/export` → 两个头 `x-access-token` + `x-project-token-v2`（值相同，用户 SSO JWT）
   - `download-center-api` / `base-api` → `authorization: <同一 JWT>` + `company: <companyCode>`
   - 两套头**名字不同**，但都是同一个用户 token；凭据由本地凭据配置（`yecai_secure_call.py configure`，隐藏输入）统一收集（**唯一必需**）并落到 `~/.dsh/yecai-center/yecai-runtime-token.local`，`companyCode` / `userId` 选填，之后所有任务自动复用；鉴权失效时提示用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure），不得在对话中引导粘贴 / 提供 token。
   - **★ `company` 头的 `companyCode` 由全团公共 `userinfo` 能力自动补全**（SSO `getUserInfo` 的 `data.subjectCodeEncrypt`），门禁通过后即回填，无需用户提供；下载中心若报 `MISSING_COMPANY_CODE` 先跑 `userinfo --refresh`。
3. 导出是**生产写操作**（会在下载中心生成真实任务、上传 OSS），专家团执行前应确认用户意图。

---

## 1. 一页速览：完整链路时序

```
① 页面右上角「↓」下载图标
   → POST https://datacenter.eccang.com/hub/export/export/executeExport
     { "exportCondition": {...当前页查询条件...}, "exportType": "<本页枚举名>" }
     ← DataResult<String>.data = uniqueId（32位hex，下载中心任务ID，不是OSS链接！）

② 前端浮层「下载文件准备中」→ 轮询
   → POST https://base-api.eccang.com/api/v1/download-center/task/<uniqueId>   （无 body）
     ← status: 处理中 → 已完成；完成后 data.fileOssUrl 才有值

③ 用户到「下载中心 / 导出中心」
   https://home.eccang.com/entry/EUUPRW/ERP/universal_system#/download-center
   → POST https://download-center-api.eccang.com/api/v1/download-center/task
     { "page":1, "page_size":20, "user_id":<userId> }
     ← data[] 每条任务直接含 fileOssUrl（带签名的 OSS 链接）

④ 点列表「下载」
   → POST https://download-center-api.eccang.com/api/v1/download-center/download/<id>  body {}
     ← { code:0, data:{ fileOssUrl, fileOssUrlList } }
   → GET <fileOssUrl>  →  application/vnd...spreadsheetml.sheet（xlsx）

⑤ 专家团输出 = 查询接口拿到的数据结果 + 文件名/导出条件说明 + OSS 下载链接 + 建议 + 行动路径
```

⚠️ 最短路径：步骤 ③ 的列表接口**已经直接返回 fileOssUrl**，专家团不必非走 ④；但 ④ 是官方「点下载」动作，签名更「新」，两者都可用。

---

## 2. 页面下载入口（UI 实测）

- 入口在**每个页面右上角工具栏**：「更新时间 … ☑ 显示统计 **↓** 自定义列」中的 **↓ 图标**。
  DOM：`<i class="ec-dmv-twelve-web-icon informationIcon anticon">` 内 `<use xlink:href="#icon-erp-down">`。
- 点击后浮层文案变化：`下载文件准备中` → `【<报表名>】你可以选择"立即下载"或稍后在导出中心查看` + `立即下载` + `导出中心` 链接。
- 「导出中心」跳转即下载中心页面；「立即下载」直接 STEP ③→④。
- 下载中心两个入口：
  1. 直达 `https://home.eccang.com/entry/EUUPRW/ERP/universal_system#/download-center`（独立应用 `universal-system.eccang.com`，已实测打开）
  2. xproject 顶部导航多出的「导出中心」Tab（同一应用嵌入）

**下载中心列表列**：报表编号 / 报告名称 / 模块 / 来源页面 / 报表类型 / 状态 / 创建人 / 备注 / 生成时间 / 创建时间 / 操作（「下载」链接，仅已完成且有文件的行显示，否则 `--`）。
**筛选**：模块、来源页面、状态、创建人、创建时间范围、报告名称 + 搜索/重置；分页（默认 20 条/页，实测共 120 条）。

---

## 3. 导出接口 `executeExport`

```
POST https://datacenter.eccang.com/hub/export/export/executeExport
Content-Type: application/json;charset=UTF-8
x-access-token: <持久文件复用值>
x-project-token-v2: <同上>

{ "exportCondition": { ... }, "exportType": "<枚举名>" }
```

- 注意路径是 **`/hub/export/export/executeExport`（两层 `/export`）**：网关路由 `hub-export(/hub/export/**)` StripPrefix=2 后，模块内 `@RequestMapping("/export")` + `@PostMapping("/executeExport")` 拼成 `/export/executeExport`。旧笔记里写的 `/hub/export/executeExport` 少一层，已更正。
- **请求体只需要 `exportCondition` + `exportType` 两个字段**（实测 225 字节即可成功）。网关/SSO 与框架会注入 `companyCode`、`userId`、`userAccountList`、`pageNo/pageSize`、`downloadType`、`export`、`hideZero`、`searchCount`、`commandDto`、以及 `searchCondition: {"$ref":"$.exportCondition"}`。
  下载中心任务记录的 `params` 里能看到注入后的完整 `ExportCommandDto`（专家团不必自己拼这些）。
- `commandDto` 默认全 false + `suffix=XLSX` → 走「下载中心模式」（不是 URL 直返、不是 async 轮询）。
- 响应（styx `DataResult`）：
  `{"code":"200","message":"true","data":"a7fa8d15e4ed46ffa7a93d2cba1d11b5","timestamp":"...","copyright":"ECCANG","requestId":"..."}`
  **`data` = 下载中心任务 `uniqueId`**，不是文件、不是 OSS 链接。
- 已实测：脱离浏览器用标准库 + 两个 x-* 头直连，返回 200 + uniqueId ✅。

---

## 4. 6 个页面 `exportType` ↔ `exportCondition`（逐个页面实地点下载抓包，全部 200）

| # | 页面 | `exportType` | `exportCondition` 关键差异 |
|---|---|---|---|
| 1 | 概览-市场归属 | `INVENTORY_OVERVIEW_MARKET` | 只有 4 个字段：`selectOptionsConditionList:[dayType,warehouse]` + `currencyCode` + `dimension:"market"` |
| 2 | 概览-产品款式 | `INVENTORY_OVERVIEW_PRODUCT_STYLE` | 同上，`dimension:"productStyle"` |
| 3 | 概览-品类 | `INVENTORY_CATEGORY` | 同上，`dimension:"category"` |
| 4 | 概览-开发负责人 | `INVENTORY_DEVELOP_RESPONSIBLE` | 同上，`dimension:"developResponsible"` |
| 5 | 产品 | `INVENTORY_PRODUCT` | **`dayType` 在顶层**、`sellableType` 区间、多个下拉/输入容器 |
| 6 | 仓库 | `INVENTORY_WAREHOUSE` | 无 `dayType`、带 `sortField/sortOrder`、**带 `token`** |

**黄金样本（逐字，可直接复刻）**

```json
// ① 概览-市场归属（用户给的「产品概览下载」其实就是这个，非产品页）
{"exportCondition":{"selectOptionsConditionList":[{"selectType":"dayType","selectValue":["90d"]},{"selectType":"warehouse","selectValue":[]}],"currencyCode":"RMB","dimension":"market"},"exportType":"INVENTORY_OVERVIEW_MARKET"}

// ② 概览-产品款式（实测 7d）
{"exportCondition":{"selectOptionsConditionList":[{"selectType":"dayType","selectValue":["7d"]},{"selectType":"warehouse","selectValue":[]}],"currencyCode":"RMB","dimension":"productStyle"},"exportType":"INVENTORY_OVERVIEW_PRODUCT_STYLE"}

// ③ 概览-品类
{"exportCondition":{"selectOptionsConditionList":[{"selectType":"dayType","selectValue":["7d"]},{"selectType":"warehouse","selectValue":[]}],"currencyCode":"RMB","dimension":"category"},"exportType":"INVENTORY_CATEGORY"}

// ④ 概览-开发负责人
{"exportCondition":{"selectOptionsConditionList":[{"selectType":"dayType","selectValue":["7d"]},{"selectType":"warehouse","selectValue":[]}],"currencyCode":"RMB","dimension":"developResponsible"},"exportType":"INVENTORY_DEVELOP_RESPONSIBLE"}

// ⑤ 产品页
{"exportCondition":{"dayType":"7d","currencyCode":"RMB","selectOptionsConditionList":[{"selectType":"warehouse","selectValue":[]},{"selectType":"marketResponsiblePerson","selectValue":[]},{"selectType":"warehousePcName1","selectValue":[]}],"inputOptionsConditionList":[{"inputType":"warehouseSku","inputValue":[]}],"sellableType":"summarySellableDay","sellableStartValue":"","sellableEndValue":""},"exportType":"INVENTORY_PRODUCT"}

// ⑥ 仓库页
{"exportCondition":{"selectOptionsConditionList":[{"selectType":"marketResponsiblePerson","selectValue":[]},{"selectType":"warehouse","selectValue":[]}],"inputOptionsConditionList":[{"inputType":"warehouseSku","inputValue":[]}],"currencyCode":"RMB","sortField":"qty30dWarehouseSku","sortOrder":"desc","token":"<持久文件复用值>"},"exportType":"INVENTORY_WAREHOUSE"}
```

**组装规律（专家团翻译规则）**
- 概览 4 个子页：结构与概览查询对象一致，但**不带** `pageNo/pageSize/sortField/sortOrder`；`dayType` 放在 `selectOptionsConditionList` 内，`dimension` 决定子页。
- 产品页：`dayType` 是**顶层字段**（与 `queryProductPage` 一致，最容易错的点）；可售区间 `sellableType` + `sellableStartValue/EndValue` 默认也要带上（空串）。
- 仓库页：**不传 `dayType`**（仓库维度固定 30d 口径，与查询一致）；`sortField` 默认是合法仓库维度列 `qty30dWarehouseSku`，**千万别用概览/产品维度字段**（会触发 SQL 非法列 → NPE，见 `gic-api-contract.md` 4.5）；导出条件里**要带 `token`**（前端把用户 token 塞进 exportCondition，用于拼产品图/详情 URL）。
- 所有筛选值规则沿用查询手册：先调 `inventory-common/*` 下拉拿 `optionValue`；`warehouseSku`/`ppSku` 走 `inputOptionsConditionList`；币种 6 选 1（AUD 不可用，会报错）。

---

## 5. 下载中心（导出中心）接口

统一前缀 `https://download-center-api.eccang.com/api/v1/download-center`（生产者 hub 用 `ec.download-url` 回写 `openapi/v1/download-center/pull-task`，是**服务端写入**，专家团用不到）。

### 5.1 任务列表（最主要）
```
POST /task
authorization: <JWT>   company: <companyCode>   Content-Type: application/json
{"page":1,"page_size":20,"user_id":<userId>}
```
可追加筛选字段（对应页面控件）：`module`、`method`、`status`、`name`、创建时间范围等。
响应顶层 `{data:[...], links, meta, code, message, timestamp}`；`data[]` 每条：
`id, systemCode, companyCode, uniqueId, name, moduleName, methodName, params, fileType, fileName, fileOssUrl, fileOssUrlList, remark, userName, counts, is_del, status, generateTime, completionTime, created_at, updated_at`
→ **`fileOssUrl` 就是可直接下载的签名 OSS 链接**；`params` 是注入后的完整导出命令（可回溯条件）。

### 5.2 单任务轮询（浮层用）
```
POST https://base-api.eccang.com/api/v1/download-center/task/<uniqueId>     （无 body）
authorization: <JWT>
```
响应 `{code:0,message:"success",data:{...同列表条目...}}`。
`status` 中文：`处理中` → `已完成`（失败时 `处理失败`，`remark` 带原因如「OSS 上传失败，文件链接为空」/「导出超时，请稍后再试」）。
实测生成耗时约 1~4 秒，前端约每 3~4 秒轮询一次。

### 5.3 点「下载」换链
```
POST https://download-center-api.eccang.com/api/v1/download-center/download/<id>   body {}
authorization: <JWT>   company: <companyCode>
→ {code:0,message:"success",data:{fileOssUrl,fileOssUrlList},timestamp}
```

### 5.4 下拉枚举
| 接口 | 返回 |
|---|---|
| `GET /modules` | 模块 + `methods[]` 级联（module_code/module_name/method_code/method_name） |
| `GET /users` | `user_id / user_name / is_default` |
| `GET /status` | 未开始=0、处理中=1、已完成=5、处理失败=9、已删除=99 |

⚠️ **鉴权头差异**：下载中心这套用 `authorization`（+ `company`），**不是** `x-access-token` / `x-project-token-v2`。实测把同一个 JWT 放进 `authorization` 即 200。

---

## 6. OSS 链接形态与下载注意

```
https://erp-fms-sz.oss-cn-shenzhen.aliyuncs.com/{companyCode}/库存罗盘/库存罗盘/{报表名}/{报表名}_{yyyyMMddHHmmss}.xlsx
    ?<临时签名参数>
```
- bucket `erp-fms-sz`（深圳），路径 `库存罗盘/库存罗盘/{报表名}/`（源码 `GicExportFacade` OSS 路径）。
- 文件名 = `ExportTypeEnum.filePrefix + "_" + yyyyMMddHHmmss + ".xlsx"`；zip 模式（多文件）后缀 `.zip`。
- **带临时签名、有有效期**（实测约 5 天）；过期需重新调 5.1/5.3 取新链接，**绝不返回手册里的静态样本链接**。
- ⚠️ **GET 该链接时不要带 `Content-Type` 头**：实测带 `Content-Type: application/json;charset=UTF-8` 直连返回 **403**，去掉后（仅 UA/Accept/Referer）立即 **200**。返回 `content-type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`。
- 实测样例 90d 市场归属 xlsx = 4490 字节。

---

## 7. 导出 Excel 文件结构（实读 xlsx 内部）

以「概览-市场归属 90d / RMB」为例，共 4 行：
1. `币种:RMB`
2. `订单范围:近90天`
3. 表头 31 列：`市场归属, 负责人, 总库存, 总货值, 总可售天数, 总可售月数, 销售额, 销量, 日均销量, 国内仓在途数量/货值, 国内仓在库数量/货值, 国内仓可售天数/月数, 海外仓在途数量/货值, … FBA仓…`
4. 数据行（本例市场归属只有 1 条）

前两行由 `SearchConditionToTemplateUtil` 把查询条件转成显示名；表头是动态列（`convertValueToDisplayName`）。→ 专家团给客户解释文件时，应说明「前两行是导出条件，第 3 行起才是数据」。

---

## 8. 源码链路与枚举元数据（对照用）

- 链路：`hub-export ExportController(/export/executeExport, @UserAccountPermit)` → `ExportTaskService.submitExportTask` → `ExportModuleRouter` 按 `ExportTypeEnum` 路由到 `gic-export` Feign → `ModuleExportController.resolveHandler` 取 6 个 `AbstractExportHandler` → `InventoryExportFacade` → `gic-api /inner/inventory-export/*` → `gic-hologres` Mapper SQL → easyexcel 生成 → OSS 上传。
- 三种模式（由模块 `resolveExportMetadata` 的 `commandDto` 标记决定）：URL（同步直返 OSS）/ async（submit+轮询，上限 2h）/ **下载中心**（注册任务 + `CompletableFuture` 异步，GIC 走这个）。
- `beforeExport` 注册任务（状态 ING）；`afterExport` 把 `fileOssUrl` 回写并把状态置 SUCCESS；失败 `handleExportFailure` 写 `remark`。
- `ExportTypeEnum`（hub facade）6 个 GIC 元数据（systemCode 全为 `gic`）：

| exportType | moduleName | reportMenu（来源页面） | reportName / filePrefix |
|---|---|---|---|
| INVENTORY_OVERVIEW_MARKET | 库存罗盘 | 库存罗盘-概览 | 库存罗盘-概览-市场归属 |
| INVENTORY_CATEGORY | 库存罗盘 | 库存罗盘-概览 | 库存罗盘-概览-品类 |
| INVENTORY_DEVELOP_RESPONSIBLE | 库存罗盘 | 库存罗盘-概览 | 库存罗盘-概览-开发负责人 |
| INVENTORY_OVERVIEW_PRODUCT_STYLE | 库存罗盘 | 库存罗盘-概览 | 库存罗盘-概览-产品款式 |
| INVENTORY_PRODUCT | 库存罗盘 | 库存罗盘-仓库 | 库存罗盘-产品 |
| INVENTORY_WAREHOUSE | 库存罗盘 | 库存罗盘-仓库 | 库存罗盘-仓库 |

枚举名必须与 gic-export 侧 `GicExportTypeEnum` 逐字一致，否则「未配置的导出类型」。
- 僵尸任务清理：PENDING 180min / EXECUTING 140min / RETRYING 30min 置失败并回写下载中心；`BizExportRecord` 落 Hologres，重启重放最近 24h PENDING。

---

## 9. 给专家团的设计要点（最终生成时使用）

**新增能力：下载 / 导出**
- 触发词：「导出 / 下载 / 给我 Excel / 把这份数据导出来 / 拉个表」。
- 步骤：
  1. **判定页面** → 选 `exportType`（6 选 1）；用户说「产品概览」要消歧（概览页 vs 产品页，见下表）。
  2. **复用当前查询条件**组装 `exportCondition`（按第 4 节的页面差异，别照抄概览模板到产品/仓库页）。
  3. `POST /hub/export/export/executeExport` → 拿 `uniqueId`。
  4. 轮询 `base-api.../task/<uid>` 或查 `download-center-api.../task` → 等 `status=已完成`。
  5. 取 `fileOssUrl`（必要时调 `download/{id}` 刷新签名）→ 得到文件名、条件说明。
  6. **输出**：① 查询接口拿到的数据结果（表格/关键指标）② 导出文件名 + 条件回显 ③ **OSS 下载链接** ④ 建议（口径、异常）⑤ 行动路径（下一步下钻/换条件重导）。
- 页面消歧：「概览」默认指「概览-市场归属」（`INVENTORY_OVERVIEW_MARKET`）；「产品页/产品列表」才是 `INVENTORY_PRODUCT`；「仓库页」是 `INVENTORY_WAREHOUSE`。用户给的 `INVENTORY_OVERVIEW_MARKET` 样本属于概览页，不是产品页。
- 仍需遵守：解释指标前先确认 `dayType` 口径；`sortField` 按维度用合法字段；token 从持久文件复用（仅首次/失效时由用户提供）；**禁止 SQL**。

---

## 10. 排障清单（补充 `gic-api-contract.md` 第 8 节）

| 现象 | 原因 | 行动路径 |
|---|---|---|
| 点下载一直「准备中」 | 后台异步导出未完成 / 失败 | 查下载中心 `status` + `remark`；超过 180min 会被僵尸清理置失败，需重导 |
| 下载中心有任务但操作列是 `--` | `fileOssUrl` 为空（OSS 上传失败） | 看 `remark`（「OSS 上传失败，文件链接为空」）→ 重新发起导出 |
| GET OSS 链接 403 | 请求带了 `Content-Type` 等额外头破坏签名，或链接过期 | **去掉 Content-Type**，仅 UA/Accept/Referer；过期则重新调列表/`download/{id}` 取新签名链接 |
| `未配置的导出类型: XXX` | exportType 拼错 / hub 与 gic 枚举名不一致 | 对照第 8 节 6 个枚举名逐字检查 |
| 仓库页导出报 NPE / `records=null` | `sortField` 用了别的维度字段 | 换 `qty30dWarehouseSku` 等仓库维度合法字段 |
| 导出文件金额对不上 | 币种 / dayType 口径 | 看 Excel 前两行条件回显；AUD 不可用；仓库维度固定 30d |
| 导出超大超时 | 全量导出耗时 | Feign readTimeout=300s；走下载中心异步，不要同步等；必要时缩小筛选条件 |
