# 平台销售概览 · 下载 / 导出契约（功能二）

> 来源：2026-12-18 browser-skill 实地点击下载按钮 + debug 抓包（欣博跃 EYH9RB），证据 `gsc-dl-platform-capture.json`（run_id=`dc2adf306b384`）。

## 1. 下载按钮位置
- 本页唯一下载入口：「情况」（销售额趋势图，标题常被截成"情况"）图表标题栏右侧下载图标（`erp download`），**1 个**。
- 销售排行 TOP50 区域**没有**独立导出按钮（初见的"导出"是下载完成浮层按钮，reload 后消失，已确认）。
- 点击后按当前查询条件直接导出。

## 2. 三步下载链（与功能一完全同构）
### 第 1 步：提交导出任务
```
POST datacenter.eccang.com/hub/export/export/executeExport
（安全脚本：api --host datacenter --path /hub/export/export/executeExport）
```
请求体：
```json
{
  "exportCondition": {
    "selectOptionsConditionList":[
      {"selectType":"platform","selectValue":[]},
      {"selectType":"userAccount","selectValue":[]},
      {"selectType":"country","selectValue":[]}
    ],
    "timeCondition":{"timeZone":"+8","startTime":"2026-12-18 00:00:00","endTime":"2026-12-18 23:59:59","dateType":"today"},
    "summary_date_text":["2026-12-18 00:00:00","2026-12-18 23:59:59"],
    "currencyCode":"RMB","time_filter":"today","consignee_country":[]
  },
  "exportType":"GLOBAL_SALE_SALE_CHAR"
}
```
响应：`data="5df3918753bd404faac2579090d4276c"`（uniqueId，任务号不是链接）。
> ⚠️ **与功能一唯一差异**：`exportCondition` 多带 `"consignee_country":[]`。`exportType` 两页相同。时间/币种为当时快照，动态生成不写死。

### 第 2/3 步：轮询下载中心
```
POST base-api.eccang.com/api/v1/download-center/task/{uniqueId}
（安全脚本：api --host base --path /api/v1/download-center/task/<uniqueId> --body '{}'）
```
- 第一次（n4）：`status="处理中"`，`fileOssUrl=""`。
- 第二次（n6）：`status="已完成"`，`fileOssUrl` 回填（OSS 签名直链，有时效）。

响应关键字段：
| 字段 | 实测值 |
|---|---|
| `systemCode`/`companyCode` | `gsc`/`nt2dtsa` |
| `uniqueId` | `5df3...276c` |
| `name` | `全球销售罗盘-销售额情况` |
| `moduleName`/`methodName` | `全球销售罗盘` |
| `fileType` | `xlsx` |
| `fileName` | `全球销售罗盘-销售额情况_20261218152802.xlsx` |
| `status` | 处理中 → 已完成 |
| `fileOssUrl`/`fileOssUrlList` | 空 → OSS 签名链接 |

## 3. 前端交互状态
点击后浮层：`下载文件准备中` → `下载文件准备完成` / `文件下载完成`，含「立即下载」+「导出中心」链接（与功能一同款）。

## 4. ★关键结论与路由红线
1. **平台销售概览的下载 exportType 仍是 `GLOBAL_SALE_SALE_CHAR`**，下载任务名/文件名也叫"全球销售罗盘-销售额情况"（moduleName=全球销售罗盘）——因为 GSC 全局只有这一个导出类型、一个处理器（`GlobalCompassSaleCharExportHandler`），两页共用。
2. **不能凭任务名判定用户来自哪个页面**——功能二点下载也产生同名任务。区分只能靠 `exportCondition` 是否带 `consignee_country` / `dateType`/`time_filter` 等业务条件，或追溯用户来源页面。
3. 交付必须取**当前任务**的 `fileOssUrl`（签名直链有时效），不返回静态样本；GET 链接不带 Content-Type（带则 403）。
