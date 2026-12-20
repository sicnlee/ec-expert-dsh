# 路由与编排契约

> **★ v1.4.0 集成适配（必读，优先于下文）**：本契约内化自独立 `amzprofit-center-v0.3.7`，端点 / 参数 / 口径 / 陷阱为实测资产、原样保留；但运行语境已并入业财中心总团——① 唯一 HTTP 通道是 `yecai_secure_call.py`，业务一律 `api --host datacenter --path /ratel/api/<接口>`、导出 `--path /ratel/export/export/executeExport`、导入走 `upload`；② 本包脚本 **无 `--allow-write` 参数**，下文出现的 `--allow-write` 一律理解为「写/导入前说明影响面 + 二次确认 + 按 6/7 项回传」的流程要求，不得照抄该参数；③ 下文 `resolve` 子命令**不集成**，公司码走总团 Phase 0.5 `userinfo --refresh` 回填；④ 下文三位代表人名（林澈/苏牧/顾砚）为原团三域分工，本团已**压缩为单一代表「沈岚」**一人承接三域，见 `../SKILL.md`。


## 0. 两步路由（先域，后操作）

```
第 1 步 · 域   → report / cost / caliber / 跨域并行
第 2 步 · 操作 → 查询 / 导出 / 导入 / 编辑 → 决定附哪份契约、按哪套标准回传
```

**只做第 1 步就是漏派。** 同一个人（如苏牧）在「查询成本」和「编辑成本」两张单子上的要求完全不同：前者按 `query-contract` 校验 `total` 与口径，后者按 `edit-contract` 校验六项回传。

派单模板（四项缺一不可）：

```
目标域：cost
操作类型：编辑（改成本，非导入）
问题：把 SKU-A 的商品成本从 12.30 改成 11.80
回传：按 operations/edit-contract.md 六项
```

> 歧义处理：「把这批成本改一下」——**给了 Excel 文件 = 导入**，**口述几个 SKU = 编辑**。问一句比猜错一条链路便宜。

## 1. Workflow 编排

| Workflow | 触发 | 编排 | 必须回传 |
|---|---|---|---|
| **A 单域取数** | 命中单域关键词 | 派 1 位代表 | 数据 + 口径 + 校验 |
| **B 取数 + 导出** | 单域且要「导出/下载/给个表」 | 同 A，派单注明需导出 | 交付 8 项（链接/文件名/大小/有效期…） |
| **C 数字 + 口径解释** | 「为什么这个数是这样」「两页数字为什么不同」 | 先 `report` 取数，再 `caliber` 解释 | 数出一处、口径出一处，**分别署名** |
| **D 成本 → 利润影响** | 「改了成本，利润会变吗」 | `cost` 说明改动面，`report` 回查改后数字 | 改动前后对比 + **是否已生效/是否重算历史（未证实就写未证实）** |
| **E 跨域（成本 × 报表）** | 既要数字又要费用构成拆解 | `report` + `cost` **同一消息并行** | 两边各自口径声明，汇编时并列不混算 |
| **F 导入/改配置** | 导入成本/费用、改价、开关、关账 | `cost` 或 `caliber` | 交付 7 项（导入）/ 6 项（编辑） |

跨域必须并行发出，不得串行等待。代表之间**不得直连**，一律经主理人中转。

## 2. 状态四档（互斥判据）

| 状态 | 判据 | 禁止用于 |
|---|---|---|
| ✅ 可交付 | 能给数字 + 口径 + （如需）链接 | 「我调通了接口」 |
| ⚠️ 可调用未定交付 | 接口通，但没规定回什么 | 「完成」 |
| 🔶 已跑通未验证 | 有返回，没核对结果对不对 | 「验证通过」 |
| ❌ 未开始 / 未实测 | 无证据 | 从表里消失 |

本包**纳管 141 个端点（源码 148 − 3 个 `*/queryPageTotal` − 2 个源码 `/* 废弃 */` 端点 − 1 个无对外路由的 job 端点 `riskAlertLlmJobHandler/test` − 1 个异常且无业务用途的 `baseProfitV2CompanyInfo/companyInfo`）里已实测 141 个（按端点路径去重，覆盖率 100%）**：
- 生产环境（datacenter，旧 token）：报表 35 + 成本 35（读 33 + 导入 2 仅验 multipart 缺失）+ 口径看板 21 + 共用 20 = 111
- 2026-12-15 新增（写与导入在 **ratel-test 测试环境**，新 token 账号 `28AM84W4~17554`、公司 `bth`；SSO token 同账号 `~SSO_SYS_USER`）：
  - **导出入口已实测**：`POST https://datacenter.eccang.com/ratel/export/export/executeExport`（`url:true` 直链；默认返回任务 id；详见 export-contract §0）。**22/22 导出类型**在 ratel-test 逐类导出并下载成功
  - **成本写/导入 18 个**（含 2 个模板导出/导入）：`customSellerSkuCost/updateBatch`、`refreshHistoryOrderCost`、`flushSellerSkuCost`、`reinitErpCost`、`sellerSkuFeeImport`、`warehouseSkuFeeImport`（真实模板 1 行导入成功）、`customWarehouseSkuMaintainSwitch/updateSwitch`、`customFeeItem/save|delete|batchSaveOrUpdate`、`customFeeTask/batchAdd|update|delete|importExcel`、`baseProfitV2Share/update|restore/default|save/specify/share|importExcel`（`restore/default` 返回 true 但回读值未变，业务确认非缺陷）
  - **口径写 10 个**：`profit/formula/save`、`updateProfitFormulaType`、`profit/close-bill/status`（结账→反结账已验证）、`profit-check-box/saveOrUpdateBatch`、`search-condition/add|update|delete-view-plan`、`baseProfitV2CompanyInitStatus/client/updateInitCostStatusByCompanyCodes`、`customer/query/config/save`、`page-columns/saveOrUpdateConfig`
  - **报表写 3 个**：`financial/group/update/remark`（需传 `groupId` 非 `id`，改后回读并已恢复）、`financial/group/bindUserAccount`（`id`=列表行 id、`groupId` 必传、`userAccount` 须为已授权店铺；绑定 `702530570` 回读成功，无解绑 API）、`financial/group/retryVerify`（`ids`=列表行 id，`985130108` verifyStatus 2→3；非 Closed+FAIL 报 0012/0002）——用 SSO token 在 ratel-test 真调并回读；生产 0 条划款数据，生产写仍需授权
  - **共用底新增 3 个（v0.3.2）**：openapi `POST https://ratel-test.eccang.com/ratel/openapi/openapi/getSign`（仅 dev/test）与 `unitPlatformService`（`UnitPlatInput` 非空字段按名排序拼 `k=v&…`，加 `openapi-key` 默认 `6065cf86249b4ecf` 后 MD5 通过验签；`service=getTransactionReportDetailListNew` 返回 `code:200 data:true pages:3372 pageSize:2 records`）；网关 `POST https://ratel-test.eccang.com/default/svc-for-user-center/update-auth` body `{user_id, company_code}`（无 token 路由）200 `{"code":"200","message":"true"}`

**未实测 0**（纳管 141 / 实测 141）。`riskAlertLlmJobHandler/test`（独立 `ec-ratel-job` 应用、无对外路由）已于 v0.3.3 **移出分母、不纳管、不调、不报**；`baseProfitV2CompanyInfo/companyInfo`（GET 强制要 body、4 次 9999 `BaseProfitV2CompanyInfoVo` 解析失败、业务确认无用途）已于 v0.3.5 **移出分母、不纳管、不调、不报**。对外口径：「纳管 141 项全部已实测（其中写/导入在测试环境验证）」。**写保护不再拦截——须用户明确授权并带 `--allow-write`，且默认只在测试环境执行。**

> 页面汇总**没有独立端点**，一律 `queryTotal` + `pageTotalType=1`；`*/queryPageTotal` 不纳管、不调、不报。理由见 `amzprofit-report-compass/references/api-contract.md` §5.9。

## 3. 主理人打回表

| 场景 | 最终报告必须包含 | 不满足即打回 |
|---|---|---|
| **派单** | 目标域 + **操作类型** + 锁定的口径要素 + 契约名 | 只写「查一下成本」「看一下利润」 |
| 导出 | 类型 / 口径四要素 / 任务 id / 状态 / 文件名 / 大小 / **可点链接** / 有效期 | 只有「已导出」「任务已提交」 |
| 导入 | 文件名 / 批次 / 状态 / 总·成功·失败行数 / 原文件直链 / 失败报告直链 / 失败原因 / **是否已落地** | 只有「导入成功」 |
| 编辑 | 接口 + id / 字段 before→after / 回查时间与操作人 / 体检值前后 / 影响面 / 可回退方式 | 只有「保存成功」「改好了」 |
| 查询 | 六要素 / `total` 与 `records` 校验 / 汇总差异解释 | 只有「查到了」或「没有数据」 |

> **动作 ≠ 结果**。没有链接、没有字段对比，就是未完成——打回补取，**不得代写**。
> **校验通过 ≠ 数据生效**。导入落的是批次，未回查报表条数只能写「尚未确认」。

## 4. 禁令

- ❌ 主理人自己取数、自己算利润
- ❌ 代表替别域解释数字
- ❌ 把「利润」「成本」「费用」跨域混用而不标口径
- ❌ 未实测就写「可用」；已实测的必须能指出是哪一条请求
- ❌ 关账/改价/删除类操作未说明影响面就执行
- ❌ 只回「已提交 / 已受理 / 返回 200」当交付
