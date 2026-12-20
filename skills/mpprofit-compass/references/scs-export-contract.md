# 多平台利润 · scs 导出 / 下载中心 / OSS 链接契约（运行时）

> 【专家包内契约】本文为「多平台利润专家团」运行时参考契约，由生产页面逐条件实测整理；导出能力以 `export-contract.md` 与 SKILL.md 为准（已 15/15 端到端实测）。
> 本文只描述 **scs 数据罗盘三页面**的导出链路（`/mfc/export/**`）。mpp 六 tab 的导出链路（`/hub/export/**`）见 `export-contract.md`。**两服务导出域名已统一为 `datacenter.eccang.com`**，仅路径前缀不同。
> **导出域名已统一；路径前缀、枚举、「下载历史」行为仍各自独立；但共用同一个下载中心。** 严禁互相套用。

---

## 0. 与 mpp 导出链路的对照（最高优先级）

| 维度 | mpp 六 tab | **scs 三页面** |
|---|---|---|
| 触发入口 | `POST https://datacenter.eccang.com/hub/export/export/executeExport` | **`POST https://datacenter.eccang.com/mfc/export/export/executeExport`** |
| 域名 | `datacenter.eccang.com` | **`datacenter.eccang.com`（两服务已统一）** |
| 触发鉴权头 | `x-access-token` + `x-project-token-v2` | 同左（**严禁**用下载中心的 `Bearer`+`company`，实测 `9999 token过期`） |
| 返回 `data` | 32 位 hex `uniqueId`（任务 ID，**不是链接**） | 同左 |
| 枚举总数 / 页面相关 | 18 / **15** | 8 / **6** |
| `suffix` | 订单统计 2 项带 `suffix` | **销售日历 2 项带 `"suffix":"ZIP"`** |
| 产物 | 13 个 `.xlsx` + 订单统计 2 个 `.zip` | 4 个 `.xlsx` + **销售日历 2 个 `.zip`** |
| **「下载历史」菜单** | 只打开 dialog，**不发** `executeExport` | ★ **点「确认」会真的重新发一次 `executeExport`**（`downloadType:"1"`），生成新任务 |
| 下载中心 | 同一套 | **同一套**（`systemCode` = `mpp` / `mfc` 并列） |
| OSS GET | 纯净 GET 200 / 带 `Content-Type` 403 | 完全一致 |

> ★★ 「下载历史」两服务**完全相反**，是最容易漏的一整条链路：套用 mpp 的「历史不导出」惯性，会漏掉 scs 全部历史导出。

---

## 1. 触发导出

```
POST https://datacenter.eccang.com/mfc/export/export/executeExport
Content-Type: application/json
x-access-token: $TOKEN
x-project-token-v2: $TOKEN

body: {
  "exportCondition": { <该页完整查询条件>, "downloadType": "0" },
  "exportType": "<枚举>",
  "suffix": "ZIP"                      // 仅销售日历两 tab
}
← {"code":"200","message":"true","data":"<32 位 hex 任务号>"}
```
- **路径前缀不是** mpp 的 `/hub/export/export/executeExport`（域名已统一，网关靠路径前缀区分）。
- `data` 是**任务 uniqueId**，不是 OSS 链接，必须明确告知客户。
- 实测 3 种头：`x-access-token`+`x-project-token-v2` → 200；仅 `x-access-token` → 200；`Authorization: Bearer`+`company` → `9999 token过期`。
- `exportCondition` 复用当前页面的查询条件（见 `scs-pages-contract.md`），**显式带完整 `timeCondition`**（scs 缺了会 NPE 9999，比 mpp 更严格）。
- `$TOKEN` 由包外凭据文件提供、安全脚本内部读取，**绝不内置进专家包**。

---

## 2. 页面相关 6 个 `exportType`

| 页面 / tab | `exportType` | 产物 | `suffix` |
|---|---|---|---|
| 品类分析 | `CATEGORY_ANALYSE` | `.xlsx` | — |
| 销售排行榜 - 店铺 | `RANKING_LIST_USER_ACCOUNT` | `.xlsx` | — |
| 销售排行榜 - 人员 | `RANKING_LIST_HUMAN` | `.xlsx` | — |
| 销售排行榜 - 产品 | `SALES_RANKING_PRODUCT` | `.xlsx` | — |
| 销售日历 - 订单 | `SALE_CALENDAR_ORDER` | `.zip` | **`"ZIP"`** |
| 销售日历 - 仓库SKU | `SALE_CALENDAR_WAREHOUSE_SKU` | `.zip` | **`"ZIP"`** |

另 2 项源码枚举 `SALE_CALENDAR_ORDER_REAL_TIME` / `SALE_CALENDAR_SKU_REAL_TIME`（即时）**生产页面无对应入口**，不得臆造 UI 映射。

### 2.1 菜单映射（三个页面都不漏）
- **品类分析**：「下载当前 / 下载历史」→ `CATEGORY_ANALYSE`。
- **销售排行榜 3 个 tab**：各自一组「下载当前 / 下载历史」→ `RANKING_LIST_USER_ACCOUNT` / `RANKING_LIST_HUMAN` / `SALES_RANKING_PRODUCT`。**用户点名三 tab 全照顾**。
- **销售日历 2 个 tab**：各自一组「下载当前 / 下载历史」→ `SALE_CALENDAR_ORDER` / `SALE_CALENDAR_WAREHOUSE_SKU`，body 带 `suffix:"ZIP"`。

---

## 3. ★★「下载历史」与 mpp 完全相反（生成专家必读）

| | mpp（前批结论） | **scs（实测）** |
|---|---|---|
| 打开「下载历史数据」dialog | 0 请求 | 0 请求 |
| 点 dialog「确认」 | **不发** `executeExport`，只查已有任务 | ★ **真的重新发一次 `executeExport`** |
| body 差异 | — | `"downloadType":"1"`（「下载当前」是 `"0"`），其余条件同当前页 |
| 结果 | — | **生成新任务**，文件名带「（历史）」 |

实测证据形态：下载中心任务 `name=销售日历-订单（历史）、downloadType=1、status=已完成、fileOssUrl 有值`。
**套用「历史不导出」惯性会漏掉整条历史导出链路。客户明确要历史文件时，scs 必须真的发起导出，不能只引导去下载中心查旧任务。**

---

## 4. 下载中心（scs 与 mpp **共用同一套**）

```
列表：POST https://download-center-api.eccang.com/api/v1/download-center/task
      body {"page":1,"page_size":20,"user_id":<userId>}
      头 Authorization: Bearer <由安全脚本内部注入> + company: <companyCode>

单任务：POST https://base-api.eccang.com/api/v1/download-center/task/<uniqueId>   （空 body）
        或 https://download-center-api.eccang.com/api/v1/download-center/task/<uniqueId>（同样 200）
```
- 列表 `data[]` 里 `systemCode:"mfc"`（scs 任务）与 `systemCode:"mpp"`（mpp 任务）**并列**，证明两服务共用下载中心。`systemCode` 是下载中心任务的系统标识，**与导出域名无关**；域名统一为 `datacenter.eccang.com` 后该字段不变。
- 字段：`uniqueId` / `name` / `fileName` / `fileType` / `fileOssUrl` / `fileOssUrlList` / `status`（处理中 → 已完成 / 处理失败）/ `remark` / `params`（注入后的完整 `ExportCommandDto` JSON，含 `currencyField`、`downloadType`、`history`、`converted:true` 等）。
- **纯净 GET `fileOssUrl` → 200**；**带 `Content-Type` → 403**（与 mpp 完全一致）。
- 下载中心头是 `Authorization: Bearer` + `company`，**不是** `x-access-token`/`x-project-token-v2`；两套头名字不同、值同源。
- 下载中心页面：`https://home.eccang.com/entry/EUUPRW/ERP/universal_system#/download-center`

---

## 5. 文件名格式（下载中心实测，均 `status=已完成` + `fileOssUrl` 有值）

```
品类分析_YYYYMMDDHHMMSS.xlsx
销售排行榜_{店铺|人员|产品}_YYYYMMDDHHMMSS.xlsx
销售日历_订单_YYYYMMDDHHMMSS.zip
销售日历_仓库SKU_YYYYMMDDHHMMSS.zip
销售日历_订单（历史）_YYYYMMDDHHMMSS.zip
```
> 括号内为全角「（历史）」。销售日历产物是 `.zip`，交付时按 zip 处理，不要误写成 xlsx。

---

## 6. 专家运行时行为规范（必须遵守）

1. 先判功能域（见 `scs-pages-contract.md` §0）：scs 页面 → 本文；mpp 页面 → `export-contract.md`。
2. 客户自然语言 → 按目标页面组装 `exportCondition` → `POST https://datacenter.eccang.com/mfc/export/export/executeExport`。
3. 拿到 `uniqueId` 后**明确告知**：这是任务 ID，不是下载链接。
4. 轮询下载中心直到 `status=已完成`。
5. 从**当前任务** `data[].fileOssUrl` 取带签名链接；**绝不返回手册/样本里的静态链接** —— 签名含 `Expires` 有时效，静态样本必然失效。
6. 可选纯净 GET 自检（HTTP 200 / PK 魔数 / 字节数 / 是否 zip）。
7. 最终一次性返回：「**数据结果 + 建议 + 行动路径 + 具体下载文件 OSS 链接（含 fileName / 大小 / 是否 zip）**」。
8. `处理失败` 时读 `remark`，按 §7 排障修正 body 后**重试一次**；仍失败则如实告知客户。
9. 遇 401 / 登录态过期：必须停下，用户在自己的终端运行 `yecai_secure_call.py configure` 重新录入令牌后才能继续，不在包内硬编码。
10. **导出是生产写操作**（会生成真实任务、上传 OSS），执行前确认用户确实要下载。
11. **全过程禁 SQL**；Hologres 只作字段字典 / 口径补充。

---

## 7. 排障速查

| 现象 | 原因 / 行动 |
|---|---|
| `9999 token过期` | 用 `Bearer`+`company` 打了 **scs 导出** → 换回 `x-access-token`+`x-project-token-v2` |
| `9999` NPE | `exportCondition` 缺 `timeCondition` → scs 比 mpp 严格，补完整时间范围 |
| `9999` 非法字段拼 SQL | `sortField`/`sortOrder` 白名单按功能域不同，换回页面基准值 |
| 任务 `处理失败` | 读 `remark`；销售日历缺 `suffix:"ZIP"` 或 `exportType` 拼错 → 对照 6 枚举逐字检查 |
| 点下载一直「准备中」 | 查下载中心 `status` + `remark`；失败按上条修 body 重试一次 |
| 操作列是 `--` | `fileOssUrl` 为空（OSS 上传失败）→ 重导 |
| GET OSS 链接 403 | 去掉 `Content-Type`；或链接过期重新取当前任务链接 |
| `未配置的导出类型` | `exportType` 拼错或用成 mpp 枚举 → 对照本文 6 项与 `export-contract.md` 15 项严格区分 |
| 客户要「历史」但没生成文件 | ★ scs 历史**必须发** `executeExport` + `downloadType:"1"`，不能套 mpp 惯性 |

---

## 8. 交付物清单

数据结果 + 建议 + 行动路径 + **`exportType`** + 导出条件回显 + 文件名 / 大小 / 是否 zip + **当前任务实时取回的 OSS 下载链接** + 链接带签名有时效的提醒 + 下一步行动路径。
