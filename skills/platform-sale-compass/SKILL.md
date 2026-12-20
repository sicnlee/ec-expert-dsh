---
name: platform-sale-compass
description: "Domain knowledge for the Platform Sales Overview (平台销售概览 / ec-saas-gsc), function 2: query contracts for /gsc/api/platform-sale/**, default UTC+8/RMB, platform/store/country dropdowns (country 203 items), time-filter with filter_type=platform-sale, more-settings config, business caliber notes, and the shared GLOBAL_SALE_SALE_CHAR download chain with consignee_country. Load this whenever a question involves the Platform Sales Overview or its downloads."
---




<!-- DSH-RUNTIME-ADAPTER-v1 -->
> **DSH 运行适配（优先于下文 WorkBuddy 历史表述）**：本技能由全局 DSH 插件提供，不是代理模式或预设。先调用 `skill` 工具加载 `yecai-routing`，读取其中的 `references/dsh-runtime-adapter.md`。业务 token 只存用户本机 `~/.dsh/yecai-center/yecai-runtime-token.local`，由用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」（在弹出窗口输入账号密码，插件自动获取令牌并写入本机）；浏览器自动登录不可用时才在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）；所有 HTTP 只走安全脚本并先 `check`；主理人在已启用本插件的普通会话中用 `subagent` 派生六位业务子智能体，代表以最终回复交付。下文如仍出现 WorkBuddy 的卡片、MCP、TeamCreate、SendMessage 等名称，均按适配文档解释。

# 平台销售概览（GSC · 功能二）领域知识

<!-- QUERY-PARALLEL-v174 -->
## ⛔ 多接口并发（全团取数铁律 · v1.7.4）

> 适用「一轮任务需要请求多个接口」的场景（如「近30天各市场库存与可售天数」按市场分组 / 翻页、多 tab 汇总、大屏多模块、多维度对比）。**无数据依赖的多个查询接口必须并发发起，禁止 for 循环挨个串行等待。**

1. **并发发起**：同一轮里彼此独立（无数据依赖）的查询接口，**一次性并发发出**，再统一汇总分析；不要「请求 A → 等返回 → 请求 B → 等返回」逐个串行。多页翻页若总页数已知，各页也并发取，不逐页等待。
2. **只有真实依赖才串行**：仅当下一步入参依赖上一步返回（如下钻要用上一步的 id / 任务号、中文维度要先查 `optionValue` 映射）时才按依赖顺序请求；除此之外一律并发。
3. **并发 ≠ 重复**：并发只针对**不同**接口 / 不同参数；同一 body 仍不重复请求（接口最小化 v1.6.4 不变），不为了「可能用得上」预取无关接口。
4. **导出接口例外**：`executeExport` 短时连发偶发 `9999 登录失效`，**导出链路仍按契约串行 + ~1 秒退避重试**；本并发铁律只管**查询 / 取数**接口，不覆盖导出的限流退避规则。
5. **失败隔离**：并发中某个接口失败不影响其它已返回接口；失败项按对应契约排障后单独重试，不要因一个失败就把整批回滚重发。



<!-- QUERY-FIRST-ASYNC-DOWNLOAD-v173 -->
## ⛔ 查询优先 · 下载异步（全团交付时序铁律 · v1.7.3）

> 适用「查询 + 下载 / 导出」同时出现的任务。**先交付查询结果，下载异步请求、异步补回**，绝不让下载阻塞查询结果的返回。

1. **查询优先返回**：查询接口一取到数据并完成分析，**立即先把查询结果（数据结论 + 建议 + 行动路径）交付给用户**，不等导出、不等下载中心、不等 `fileOssUrl`。
2. **下载异步独立补回**：导出链（`executeExport → uniqueId → 下载中心 → fileOssUrl`）作为**独立异步链路**在后台推进，拿到当前任务链接后**单独补一次返回**给用户；查询结果的返回不以它完成为前提。
3. **严禁串行循环统一返回**：禁止「先查询 → for 循环逐个下载每个 tab / 每个文件 → 全部下载完成 → 把数据和文件统一打包返回」这种写法。多 tab / 多导出项时**不逐个串行等待**，能并行的并行发起、各自异步回填链接，**先出查询结论**。
4. **失败隔离**：某个导出失败 / 处理中不影响已交付的查询结果；下载失败只单独说明该项卡在哪步，不回滚、不再阻塞整轮查询结论。
5. **不改既有红线**：本条只改**时序与返回方式**——是否导出仍看用户原话明确意图（v1.6.4 闸门），交付仍只给 `fileOssUrl` 链接文本、不下载文件本体 / 不 present / attach（v1.6.4 交付红线），「先汇报再记日志」顺序不变（v1.6.4）。



<!-- SORT-FIELD-DISABLE-BY-DEFAULT-v172 -->
## ⛔ 排序字段默认关闭（全团统一铁律 · v1.7.2）

> 优先于所有 references 里的「黄金模板 / 页面默认请求体」示例。那些示例里的 `sortField` / `sortOrder` 只是页面默认态记录，**不是必传参数**。

1. **用户没明确说排序，请求体一律不带 `sortField` / `sortOrder`（导出 `exportCondition` 同样不带）**。服务端 `<otherwise>` 兜底即为页面默认排序（多为 `saleQty DESC` / `datePaidPlatform DESC` / `group_start_date_site DESC`），取数结果等价，且避免非法列名。
2. **只有用户明确说出**「按 X 排序 / 升序 / 降序 / 从高到低 / 排名 / 销量最高」等排序意图时才带；此时必须使用该 tab 的合法白名单字段（各域 / 各 tab 白名单不同，严禁跨 tab 复用），排序方向仅 `asc` / `desc`。拿不准字段就**不带**或直接反问，**禁止靠猜字段重试**。
3. **报错后禁止轮换排序字段重试**：出现 `9999` / `500` / `column does not exist` / `Failed to process, Error SQL` 且可能是排序字段引起时，第一步是**删掉 `sortField` / `sortOrder` 重新请求**，仍失败再按对应 tab 的排障表处理，不得连续换字段试错。
4. 停止无意义的重复请求：一次取数只发一次页面基准请求；排序需求在组装前就判断是否明确，不在失败后靠试错补齐。



本 Skill 是「易仓-业财中心专家团」第 6 域 **全球销售（GSC）** 中**功能二·平台销售概览**的取数与交付知识来源。代表 `yecai-sales-representative`（销远）接单后按用户所指功能读取本 Skill。

> ⛔ **业务零交叉**：本域是**销售数据**，与库存 / 预估毛利 / 结算利润 / 亚马逊利润 / 金蝶五域接口口径全部不同，严禁互套。平台销售概览的「销售额」不是预估毛利、也不是结算利润。更多设置的 pending 配置接口归本域（`platform-sale/*`），但在功能一（罗盘）页也有入口，属跨页共用。

## ⛔ 两条铁律
1. **运行时禁 SQL**：取数只走 HTTP（`datacenter.eccang.com/gsc/api/platform-sale/**` + `hub/api/**` + 导出 + 下载中心）。源码 Hologres 表只用于理解口径。
2. **凭据统一走安全脚本、零回显**：所有 HTTP 走 `../yecai-routing/scripts/yecai_secure_call.py`（`api --host datacenter|base ...`），脚本强制带 `Agent: WorkBuddy`；禁止 curl / cat 凭据 / 拼 token。门禁见 `../yecai-routing/SKILL.md` Phase 0。token 401 → 退回门禁、提示重新运行 configure 并发送原问题，不得重试或引导粘贴 token。
3. **★导出闸门（最高优先级，v1.6.1）**：默认**只查询、只展示数据，绝不主动导出**。只有用户**明确说「导出 / 下载 / 发链接 / 给我文件」**时才读 `export-contract.md` 走导出链；`EXPORT_NOUL≥0.5`、页面有下载按钮、"用户要导出时必读"字样**都不算触发条件**。导出后**只给 `fileOssUrl` 下载链接文本**（+文件名/有效期提醒），由用户自行下载，**绝不下载文件本体、绝不 present / attach 文件、绝不写本地路径**。用户没明说导出 → 只回数据结果，不读导出契约、不走导出链。两页共用 `GLOBAL_SALE_SALE_CHAR` 的区分规则仅在**确实导出时**才需用。

## References 索引
| 文件 | 内容 | 何时读 |
|---|---|---|
| `references/query-contract.md` | 查询接口、统一请求体（含 `consignee_country`）、三下拉值域、时间规则、更多设置、业务口径 | 组装参数、解读数值前（必读） |
| `references/export-contract.md` | 下载三步链、`consignee_country` 区分红线（与功能一共享 exportType） | 用户要导出 / 下载时（必读） |

## 与功能一（全球销售罗盘）的关键区分
| 维度 | 全球销售罗盘（功能一） | 平台销售概览（功能二，本 Skill） |
|---|---|---|
| 前端路由 | `#/sales-compass/index` | `#/sales-compass/platform` |
| 接口前缀 | `/gsc/api/global-sale-compass/**` | `/gsc/api/platform-sale/**` |
| 默认时区 | UTC-8 | **UTC+8** |
| 默认币种 | USD | **RMB** |
| 平台下拉 | 独立 `GET hub/api/common/platform/list` | **无独立请求**，取自 `select/list` optionType=1（22个） |
| 国家下拉 | 按账号数据（少量） | `select/list` optionType=9（**203个**） |
| 业务接口 | sale/sale-platform/sale-region-map 等 | erp-order-data/sale/rank/sale-char |
| 请求体 | 无 `consignee_country` | **带 `consignee_country`**（收货国家） |

## 快速路由（意图 → 接口）
| 用户意图 | 接口 |
|---|---|
| 即时订单/发货统计（付款未完成/待审核/待发货/问题件/已提交/已打印/已打包） | `POST /gsc/api/platform-sale/erp-order-data` |
| 销售汇总（当期+累计两组） | `sale` |
| 店铺销售排名 | `rank` |
| 销售额趋势图 | `sale-char` |
| 平台/币种/国家下拉（22/6/203） | `select/list`（归 global-sale-compass，本页共用）optionType=1/4/9 |
| 店铺下拉 | `hub/api/common/userAccount/list` |
| 时间快捷按钮值域 | `platform-sale/time-filter`（请求体带 `{"filter_type":"platform-sale"}`） |
| 数据就绪时间 | `hub/api/data-task/get-task-max-update-time` |
| 更多设置·pending 配置 | `platform-sale/get-erp-amazon-pending-order-config` / `set-...`（本域原生，写操作） |
| 更多设置·跳转设置 | 纯前端，无保存接口 |

## 统一请求体（黄金模板）
```json
{
  "selectOptionsConditionList":[
    {"selectType":"platform","selectValue":[]},
    {"selectType":"userAccount","selectValue":[]},
    {"selectType":"country","selectValue":[]}
  ],
  "timeCondition":{"timeZone":"+8","startTime":"<动态计算>","endTime":"<动态计算>","dateType":"last_week"},
  "summary_date_text":["<开始>","<结束>"],
  "currencyCode":"RMB",
  "time_filter":"last_week",
  "consignee_country":[]
}
```
- `consignee_country` = 收货国家（本页特有字段）。
- `time_filter`=按钮值；累计组 dateType 规律：选 today/yesterday/last_week/week 时为 `month`；选 month/last_month 时为 `year`。

## 口径速查
- 金额：`amountpaid_local * to_{currencyCode}_paid`（付款日汇率）。
- **订单销售额含运费，SKU 销售额不含运费**（回答须区分）。
- 数据来源 6 类订单状态；更新频率 / 数据范围同全球销售罗盘（见 query-contract）。
- 仅统计绑定的客服绑定店铺；自定义筛选不支持同/环比。
- 平台 22 / 币种 6 / 国家 203 / 时区 24（UTC-11~+12）。

## 排障速查
| 现象 | 原因 / 行动 |
|---|---|
| 三个下拉点击无请求 | 值域来自初始化 select/list + userAccount/list，属正常 |
| 与罗盘下载任务名相同 | 两页共用 GLOBAL_SALE_SALE_CHAR，靠 `consignee_country` / 来源页区分 |
| 销售额与利润域对不上 | 本域是销售汇总口径，非预估毛利 / 结算利润 |
| 只说"销售日历" | 不是本 Skill；转 sales-calendar-rt-compass 或按反问规则澄清 |
