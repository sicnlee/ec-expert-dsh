# 导出契约（22 类）

> **★ v1.4.0 集成适配（必读，优先于下文）**：本契约内化自独立 `amzprofit-center-v0.3.7`，端点 / 参数 / 口径 / 陷阱为实测资产、原样保留；但运行语境已并入业财中心总团——① 唯一 HTTP 通道是 `yecai_secure_call.py`，业务一律 `api --host datacenter --path /ratel/api/<接口>`、导出 `--path /ratel/export/export/executeExport`、导入走 `upload`；② 本包脚本 **无 `--allow-write` 参数**，下文出现的 `--allow-write` 一律理解为「写/导入前说明影响面 + 二次确认 + 按 6/7 项回传」的流程要求，不得照抄该参数；③ 下文 `resolve` 子命令**不集成**，公司码走总团 Phase 0.5 `userinfo --refresh` 回填；④ 下文三位代表人名（林澈/苏牧/顾砚）为原团三域分工，本团已**压缩为单一代表「沈岚」**一人承接三域，见 `../SKILL.md`。


> **本文件是导出操作的唯一规则出处。** 域内 `report-compass/references/export-contract.md` 只是指针 + 本域特化，改规则只改这里。
> 22 个类型里 **15 个报表类 + 7 个成本类**，入口只有一个——所以导出**天然是两个人协作**：
> 成本类 7 个类型（`CUSTOM_COST` `CUSTOM_FEE_TASK` `CUSTOM_FEE_TASK_DETAIL` `COST_SHARE_IMPORT_TEMPLATE` `CUSTOM_FEE_TASK_IMPORT_TEMPLATE` 两个 `CUSTOM_COST_DETAIL_*_IMPORT_TEMPLATE`）**由苏牧提供 `searchCondition`（期间/`costType`/维度/筛选），林澈执行并交付**。林澈不得自行猜成本条件，苏牧不得自己发包。

## 0. 入口（2026-12-15 已实测）

**入口**：`POST https://datacenter.eccang.com/ratel/export/export/executeExport`（独立服务 `ec-ratel-export`，路径前缀 `/ratel/export`，**不是** `/ratel/api`）。

**请求头**：`authorization: <JWT>`、`x-access-token: <JWT>`、`company: <公司码，如 bth>`、`Content-Type: application/json`。

**请求体** = `{ "searchCondition": {…与报表查询同一套条件…}, "command": { "exportType": "USER_ACCOUNT_DETAIL", "url": true } }`。

两种返回形态：
- **任务模式**（`command.url` 不传或 `false`）：200，`data` 为任务 ID（如 `bb3686de4158474bb7d6741608b4d540`，即下载中心 `uniqueId`）；轮询取文件在下载中心（EcErp `openapi/v1/download-center/pull-task`），不在本 host。
- **直链模式**（`command.url: true`，推荐）：同步返回 OSS 直链（`http://erp-fms-sz.oss-cn-shenzhen.aliyuncs.com/...xlsx?Expires=…&OSSAccessKeyId=…&Signature=…`），可直接下载。链接带签名与有效期，**不得粘贴到交付物**，只给脱敏后的文件名/行数或按交付要求给链接。

实测（2026-12-15，token 账号 ECCANG~220588，`company: bth`）：`USER_ACCOUNT_DETAIL` 返回直链，下载 HTTP 200、9,060 字节，xlsx 内含 2 行元信息（期间、币种）+ 表头 + 28 个店铺行；`TRANSACTION_DETAIL`、`USER_ACCOUNT_SUMMARY` 同样返回直链。四个导入模板类型也可用 `url: true` 导出为模板文件（见 §1 成本类）。

**注意**：短时间连续多发导出请求可能偶发 `9999 登录失效`（非 token 过期，间隔约 1 秒重试即成功）；调用方需串行 + 退避重试，不要据此判定 token 失效。

> 历史探测结论保留：`/ratel/api/export/executeExport` 是 ratel-api，没有该控制器；`/hub/export/export/executeExport` 是 hub，类型枚举不同；`ratel-test.eccang.com/ratel/api/export/executeExport` 路由存在但 token 不通用。以上均不要再试。

## 1. 22 个导出类型（源码 `ExportTypeEnum`）

| # | 枚举 | 中文 | 归属域 |
|---|---|---|---|
| 1 | `TRANSACTION_DETAIL` | 交易明细 | 报表 |
| 2 | `USER_ACCOUNT_DETAIL` | 店铺汇总 | 报表 |
| 3 | `USER_ACCOUNT_DAILY_DETAIL` | 店铺汇总（按天） | 报表 |
| 4 | `USER_ACCOUNT_SUMMARY` | 店铺明细 | 报表 |
| 5 | `COST_SHARE_IMPORT_TEMPLATE` | 指定分摊数据模板 | 成本 |
| 6 | `CUSTOM_FEE_TASK_IMPORT_TEMPLATE` | 线下费用管理导入模板 | 成本 |
| 7 | `CUSTOM_FEE_TASK` | 线下费用管理 | 成本 |
| 8 | `CUSTOM_FEE_TASK_DETAIL` | 线下费用管理明细 | 成本 |
| 9 | `SELLER_SKU_DETAIL` | SellerSku | 报表 |
| 10 | `SELLER_SKU_SUMMARY` | SellerSku明细 | 报表 |
| 11 | `SELLER_USER_DETAIL` | 运营负责人 | 报表 |
| 12 | `SELLER_USER_SUMMARY` | 运营负责人明细 | 报表 |
| 13 | `FINANCE_EVENT_GROUP` | 店铺划款记录 | 报表 |
| 14 | `ASIN` | ASIN | 报表 |
| 15 | `ASIN_SUMMARY` | ASIN明细 | 报表 |
| 16 | `WAREHOUSE_SKU_DIMENSION_DETAIL` | 仓库SKU汇总 | 报表 |
| 17 | `WAREHOUSE_SKU_DIMENSION_SUMMARY` | 仓库SKU明细 | 报表 |
| 18 | `CUSTOM_COST_DETAIL_SELLER_SKU_IMPORT_TEMPLATE` | 成本配置-SellerSku明细模板 | 成本 |
| 19 | `CUSTOM_COST_DETAIL_WAREHOUSE_SKU_IMPORT_TEMPLATE` | 成本配置-WarehouseSku明细模板 | 成本 |
| 20 | `CUSTOM_COST` | 成本配置 | 成本 |
| 21 | `ORDER_TOTAL` | 订单汇总 | 报表 |
| 22 | `ORDER_DETAIL` | 订单明细 | 报表 |

> 注意命名反直觉：`*_DETAIL` 多为「汇总表」，`*_SUMMARY` 多为「明细表」（见中文列）。
> **按中文列判断用户要哪个，不要按英文后缀猜。**

**22/22 逐类实测（2026-12-15，ratel-test，SSO token，公司 `bth`，2026-11 / `rmb` / `ord` / `costType=1`；全部 200 返回直链并下载解析成功）**：`TRANSACTION_DETAIL` 6,746 行 / `USER_ACCOUNT_DETAIL` 30 / `USER_ACCOUNT_DAILY_DETAIL` 30 / `USER_ACCOUNT_SUMMARY` 33 / `SELLER_SKU_DETAIL` 374 / `SELLER_SKU_SUMMARY` 33 / `SELLER_USER_DETAIL` 42 / `SELLER_USER_SUMMARY` 33 / `ASIN` 304 / `ASIN_SUMMARY` 31 / `WAREHOUSE_SKU_DIMENSION_DETAIL` 143 / `WAREHOUSE_SKU_DIMENSION_SUMMARY` 31 / `ORDER_TOTAL` 5,794 / `ORDER_DETAIL` 5,903 / `FINANCE_EVENT_GROUP` 11 / `CUSTOM_FEE_TASK` 62 / `CUSTOM_FEE_TASK_DETAIL` 1 / `CUSTOM_FEE_TASK_IMPORT_TEMPLATE` 59（2 个 sheet）/ `CUSTOM_COST` 17 / `CUSTOM_COST_DETAIL_SELLER_SKU_IMPORT_TEMPLATE` 1 / `CUSTOM_COST_DETAIL_WAREHOUSE_SKU_IMPORT_TEMPLATE` 1 / `COST_SHARE_IMPORT_TEMPLATE` 149。模板类第 1 行即表头（行数=1 只含表头），属正常。

## 2. 请求结构（源码 `ExportCommandDto`）

```json
{
  "command": {
    "exportType": "USER_ACCOUNT_DETAIL",
    "suffix": "XLSX",
    "url": true
  },
  "searchCondition": { "…与报表查询同一套条件…" }
}
```

| 字段 | 作用 |
|---|---|
| `command.exportType` | 上表枚举名，**大小写敏感** |
| `command.url` | `true` 走「返回直链」模式（同步拿 URL）；`false` 走任务模式 |
| `command.suffix` | `XLSX` / `CSV` 等，空则默认 `XLSX` |
| `command.batch` / `multiSheet` / `multiFile` | 分批 / 多 sheet / 多文件 |
| `command.dynamic` + `exportFields` | 动态导出（自选列） |
| `searchCondition` | 与报表查询同一套 `ProfitSearchConditionDto` |

错误语义：`exportType` 找不到处理器时返回 `未找到对应的导出处理器`，说明拼错或不是这 22 个之一。

## 3. 交付 8 项（缺一项即未交付）

1. `exportType`（枚举名 + 中文名）
2. 口径四要素：期间 / 币种 / `chargeType` / `costType`
3. 任务 id + 当前状态
4. 文件名
5. 文件大小
6. **可点击的下载链接**
7. 有效期 / 过期提示
8. 压缩包时另附：包内文件清单 + 各自行数

## 4. 判定「已交付」的唯一标准

> 拿到链接 **并且** 实际下载验证过（HTTP 200 + 字节数 > 0；压缩包能解出文件与表头）。

达不到就写「未完成 + 卡在哪一步」。

## 5. 禁止表述

| 禁止说 | 应该说 |
|---|---|
| 「导出任务已提交」 | 「已导出，文件名 X，链接 Y，有效期至 Z」 |
| 「接口返回 200」 | 实际结果 + 链接 |
| 「文件已生成」 | 文件名 + 大小 + 链接 |
| 「导出功能可用」 | 只有入口已确证（§0）且本次实际下载验证过才能这么说 |
