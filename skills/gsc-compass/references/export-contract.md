# 全球销售罗盘 · 下载 / 导出契约（功能一）

> 来源：2026-12-18 browser-skill 实地点击下载按钮 + debug 抓包（欣博跃 EYH9RB），证据 `gsc-dl-index-capture.json`（run_id=`d6aff77743509`）。
> 源码交叉印证：`yecai-routing` 之外，GSC 导出链在 docs `05/06` 已完整推导，本次实操闭环验证。

## 1. 下载按钮位置
- 本页唯一下载入口：「销售额情况」图表标题栏右侧的下载图标（`erp download`，向下箭头），**1 个**。
- 点击后**直接按当前查询条件导出**，无需另选范围。
- ⚠️ 平台销售概览页（功能二）同位置也有 1 个下载按钮，两页导出链**完全同构**，区别只在实际查询条件（见 §5）。

## 2. 三步下载链（完整实测）

### 第 1 步：提交导出任务
```
POST https://datacenter.eccang.com/hub/export/export/executeExport
```
> 实际域名 `datacenter.eccang.com`，安全脚本走 `--host datacenter --path /hub/export/export/executeExport`。
请求体（`exportType` 固定，条件内嵌在 `exportCondition`）：
```json
{
  "exportCondition": {
    "selectOptionsConditionList":[
      {"selectType":"platform","selectValue":[]},
      {"selectType":"userAccount","selectValue":[]},
      {"selectType":"country","selectValue":[]}
    ],
    "timeCondition":{"timeZone":"+8","startTime":"2026-12-07 00:00:00","endTime":"2026-12-13 23:59:59","dateType":"last_week"},
    "summary_date_text":["2026-12-07 00:00:00","2026-12-13 23:59:59"],
    "currencyCode":"RMB","time_filter":"last_week"
  },
  "exportType":"GLOBAL_SALE_SALE_CHAR"
}
```
响应：`{"code":"200","message":"true","data":"468da220d5694c0884436565d39d4736",...}` —— `data` 即 `uniqueId`（32 位 hex 任务号，**不是链接**）。
> ⚠️ 时间/币种/平台为当时页面条件快照（上例 UTC+8/RMB/上周），实际按用户当前条件动态生成，不得写死。

### 第 2/3 步：轮询下载中心任务（同一接口两次）
```
POST https://base-api.eccang.com/api/v1/download-center/task/{uniqueId}
```
> 安全脚本走 `--host base --path /api/v1/download-center/task/<uniqueId> --body '{}'`（无请求体）。
- 第一次（n38）：`status="处理中"`，`fileOssUrl=""`。
- 第二次（n40）：`status="已完成"`，`fileOssUrl` 回填（OSS 签名直链，带 `Expires/OSSAccessKeyId/Signature`，**有时效**）。

响应体关键字段：
| 字段 | 实测值 | 说明 |
|---|---|---|
| `systemCode` | `gsc` | 业务系统码 |
| `companyCode` | `nt2dtsa` | 公司码（环境数据，不写死） |
| `uniqueId` | `468da2...4736` | 与第 1 步返回一致 |
| `name` | `全球销售罗盘-销售额情况` | 任务名 |
| `moduleName`/`methodName` | `全球销售罗盘` | 模块名 |
| `fileType` | `xlsx` | 文件类型 |
| `fileName` | `全球销售罗盘-销售额情况_20261218152510.xlsx` | 名称+时间戳 |
| `status` | 处理中 → 已完成 | 轮询状态 |
| `fileOssUrl`/`fileOssUrlList` | 空 → OSS 签名链接 | 完成后回填 |
| `params` | 含 `commandDto`/`exportCondition`/`exportType` 的 JSON 串 | `suffix=XLSX`、`downloadType=0`、`pageSize=20` |

## 3. 前端交互状态（用户可见）
点击下载后浮层依次：`下载文件准备中` → `下载文件准备完成` / `文件下载完成`，提供「立即下载」按钮 + 「导出中心」链接。浮层里的「导出」按钮是提示层组件，**不是独立导出入口**。

## 4. 交付要求
- 交付物 = 数据结果 + 文件名/条件回显 + **当前任务 `fileOssUrl`** + 建议 + 行动路径。
- `uniqueId` 是任务号不是链接；链接必须去下载中心取**当前这次任务**的 `fileOssUrl`。
- `fileOssUrl` 为 OSS 签名直链、**有时效**，交付时提醒有效期，绝不返回手册里的静态样本链接。
- GET OSS 链接**不要带 Content-Type**（带则 403）。

## 5. ★与平台销售概览（功能二）的导出区分（红线）
- 两页**共用唯一** `exportType=GLOBAL_SALE_SALE_CHAR`，下载任务名/文件名都叫"全球销售罗盘-销售额情况"（`moduleName=全球销售罗盘`）——**不能凭任务名判定来自哪个页面**。
- 唯一区分在 `exportCondition`：
  - 功能一（罗盘）：**不带** `consignee_country`。
  - 功能二（概览）：**带** `"consignee_country":[]`（收货国家），且 `currencyCode` 默认 RMB、`timeZone` 默认 `+8`。
- 回答须结合用户来源页面 / 当前查询条件判断，不得仅凭任务名。

## 6. 与源码交叉印证（一致性确认）
| 环节 | 源码 docs 05/06 | 实操 | 一致 |
|---|---|---|---|
| 导出入口 | `POST /export/executeExport` | `hub/export/export/executeExport` | ✅ |
| exportType | `GLOBAL_SALE_SALE_CHAR`（GSC 全局唯一） | 同 | ✅ |
| 返回 | `uniqueId` | `data=468da2...` | ✅ |
| 取文件 | 按 uniqueId 轮询下载中心 → `fileOssUrl` | `download-center/task/{uniqueId}` → `fileOssUrl` | ✅ |
| 路由 | `ExportModuleRouter.resolve` → `GlobalCompassSaleCharExportHandler` | 任务名"全球销售罗盘-销售额情况" | ✅ |
