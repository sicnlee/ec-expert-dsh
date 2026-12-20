---
name: settle-compass
description: "易仓结算利润（Settlement Profit）业务知识：结算口径与损益取数工具箱。提供结算/利润报表地图与字段槽位映射、指标计算公式、口径陷阱自检清单、月度损益与对账差异工作底稿模板，mpf 七页签接口契约（查询 + 导出），七页签逐 tab 生产实测运行时契约（含意图识别卡、汇总/明细双视图、下钻详情全维度、列定义），以及 7 个 tab × 19 个下载/导出按钮到下载中心 OSS 直链的完整链路。当需要从易仓取结算金额、结算利润、平台费用、店铺/SKU 完整损益，按自然语言组装各 tab 查询、查看订单/店铺/SKU/负责人下钻详情，或做多平台对账、月度损益与报表导出，以及结算报告·导入账单（平台账单识别 / 转换 / 三层金额守恒 / 自动导入通道 / 导入结果归因）、费用项目映射·平台费用项写操作（添加费项 / 导入费项 / 配对 / 取消配对，含编辑结果回传）时使用。"
---




<!-- DSH-RUNTIME-ADAPTER-v1 -->
> **DSH 运行适配（优先于下文 WorkBuddy 历史表述）**：本技能由全局 DSH 插件提供，不是代理模式或预设。先调用 `skill` 工具加载 `yecai-routing`，读取其中的 `references/dsh-runtime-adapter.md`。业务 token 只存用户本机 `~/.dsh/yecai-center/yecai-runtime-token.local`，由用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」（在弹出窗口输入账号密码，插件自动获取令牌并写入本机）；浏览器自动登录不可用时才在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）；所有 HTTP 只走安全脚本并先 `check`；主理人在已启用本插件的普通会话中用 `subagent` 派生六位业务子智能体，代表以最终回复交付。下文如仍出现 WorkBuddy 的卡片、MCP、TeamCreate、SendMessage 等名称，均按适配文档解释。

# 易仓结算利润 · 取数口径工具箱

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



> **团队语境**：本 Skill 服务于「易仓-业财中心专家团」的结算利润业务代表（`yecai-settle-representative`）。文中出现的「主理人」在总团中指 **Nora**（`ec-yecai-center-team-lead`）。业务结论一律以本 Skill 与 `references/` 为准，**不得套用 `gic-compass`（库存罗盘）或 `mpprofit-compass`（多平台利润）的任何接口、字段、枚举与校验规则**。
>
> **与 mpprofit-compass 的边界（最重要的一条）**：mpprofit 算的是**平台预估毛利**（`/mpp/api/**`、`/scs/api/**`，预估口径，基于订单与费用预估）；本 Skill 算的是**结算利润**（基于平台实际结算单 / 结算金额 / 已结算费用，**`/mpf/api/**` 七页签**）。同一句「毛利」两边数字必然不同，**谁的口径必须写在结论旁边**，严禁互相顶替。
>
> ⛔ **数据通道只有一条：`/mpf/api/**`**。历史上曾有 nexus MCP 与 ratel REST 两条通道，已于 **2026-12-08 彻底移除**（新公司从未验证，且与 mpf 口径不同源）。**任何情况下不得寻找替代通道**。mpf 取不到 → 如实回报「取数未完成」，不得换源兜底。
>
> **契约状态（v1.3.3，2026-12-15 更新）**：查询 + 逐 tab + 导出 + **导入账单** + **费用项目映射写操作**五层契约全部落地；导入账单口径已收敛为单一生产域名 `datacenter.eccang.com` + `/mpf/api/**`。
> - `references/api-contract.md`：网关 `/mpf/api/**`、通用 DTO、七页签接口、字段清单、实测踩坑。
> - `references/tab-settlement-*.md`（**8 份**）：七页签逐 tab 生产实测运行时契约，每份头部有**意图识别卡**（归属键 / 典型问法 / 易混淆点 / 与相邻 tab 边界），正文含汇总·明细双视图硬差异、全部查询条件与值域、点击店铺 / SellerSKU / 产品 / 运营负责人 / 订单号的下钻详情全维度、列定义与字段字典。★ **用户用自然语言查某个 tab 时，先读对应手册头部的意图识别卡，再按正文组装参数**；汇总与明细严格分开，不得互相套用。
> - `references/export-contract.md` + `references/tab-settlement-download-center.md`：**7 个 tab 共 19 个下载/导出按钮全部端到端实测可用**（17 xlsx + 2 zip），唯一入口 `/hub/export/export/executeExport` → 下载中心 → `fileOssUrl`。
> - ★ **重要更正（旧结论作废）**：旧版误把结算报告 / 费用项目映射的导出判为「hub 未注册、不可用」，真实枚举带 **`SETTLEMENT_` 前缀**（`SETTLEMENT_REPORT` / `SETTLEMENT_REPORT_BILL` / `SETTLEMENT_EC_FEE_ITEM` / `SETTLEMENT_PLATFORM_FEE_ITEM`），**四个按钮全部可用**；成因是旧版用错枚举名提交被拒。详见 `export-contract.md` §6。
> - **已实测**：七组查询接口 + `queryTotal` + 结算状态枚举；导出链路 15 个 `exportType` / 19 个按钮跑通；明细类必填 `timeCondition.dateType`；`queryDetail` 返回第 0 行为合计行。
> - **v1.3.1 新增 · 导入账单（v1.3.2 口径收敛）**：`references/tab-settlement-report.md` **§7**（唯一运行时契约：multipart 表单 / 自动导入通道 `channel=ai` / 平台与店铺识别 / 5 固定列 / 三层守恒 / 导入方式 / 上传记录与两个下载链接 / 错误码 / 二次确认 / 红线）+ `references/bill-import-platform-headers.md`（各平台真实表头、识别口径、守恒算法）。逻辑吸收自另一份账单导入资料，**只归纳逻辑、不新增专家 / Agent / Skill / 调用脚本**；独立凭据与转换脚本均未带入本包。★ **全链路统一 `datacenter.eccang.com` + `/mpf/api/**`**：`common/settlement-task/platform`、`common/settlement-import/report-type` 两个值域接口已由 `/mfc/api/**` 迁入 `/mpf/api/**`，`--host datacenter` 全部直达，无第二套 host / 凭据 / 环境基址。
> - ✅ **「导入账单」已集成**：归属仍是第 6 tab，由陆清源承接；HTTP 只走 `yecai_secure_call.py`（`upload` 通用 multipart 通道），不引入第二套脚本 / token 文件 / 环境基址。导入是**写操作**，必须按 §7.10 二次确认后才提交；导入模板下载端点仍属挂起。各手册标注「待确认 / 挂起 / 未实测」的条目**不作运行时结论**，如实说明未验证，不替用户拍板。
> - ✅ **v1.3.3 新增 · 费用项目映射写操作**：`references/tab-settlement-fee-item-mapping.md` **§6**（唯一运行时契约：添加费项 `save-platform-fee-item` / 导入费项 `upload-platform-fee-item` / 配对 `match-ec-fee-item` / 取消配对 `cancel-match-ec-fee-item`，含值域、字符校验、`delete` 红线、三道闸、二次确认、编辑结果 6 项回传、口径边界）。逻辑吸收自另一版本包的费用项目映射契约，**只归纳逻辑、不新增专家 / Agent / Skill / 路由值 / 调用脚本**；归属仍是**第 8 tab**（`/mpf/api/fee-item/**`），由陆清源承接，统一 `--host datacenter`、无第二套 host / 凭据 / 环境基址。**本包脚本 `upload` 子命令无 `--allow-write` 参数**，不要照搬其它版本的写法。★ 与 C 域线下费用（`/mpp/api/custom-fee/**`）严格区分。
> - **数据通道**：走 `yecai_secure_call.py api --host datacenter --path /mpf/api/...`（与库存罗盘/多平台利润同一个 host 与认证头），**必须加 `MSYS_NO_PATHCONV=1`**。
> - **凭据已统一**：`scripts/ecang_cred.py` 已改为读团队统一凭据 `~/.dsh/yecai-center/yecai-runtime-token.local`（KV 格式，与 `yecai_secure_call.py` 同源），旧 `~/.eccang/credentials.json` 仅作只读回退。

## 本 Skill 解决什么问题

跨境财务 80% 的争议不在"算得对不对"，而在"算的是不是同一件事"。不同月份、不同人、不同系统导出的同一句"毛利"，可能相差 30% 以上——差异全部来自口径。

本 Skill 的作用是：把口径**固定成文字**，让每一次计算都可复现、可追溯、可对比。

## 使用时机

出现以下任一情况时加载本 Skill 的 references：

| 场景 | 加载文件 |
|---|---|
| **★ 用户问法指向某个具体 tab（店铺 / SellerSKU / 仓库SKU / 负责人 / 订单汇总 / 结算报告 / 费用项目映射），要按自然语言组装查询条件、切汇总/明细、或看点击某行后的下钻详情** | **先读对应 `references/tab-settlement-*.md` 头部「意图识别卡」**，再按该手册正文组装；归属键与易混淆点在卡里 |
| 要调结算利润的 mpf 接口、确认通用 DTO 与字段 | **`references/api-contract.md`** |
| **要导出结算利润报表，或确认「哪个按钮 → 哪个 `exportType`」** | **`references/export-contract.md` §2（19 项映射）+ `references/tab-settlement-download-center.md`（页面按钮级链路）** |
| **要导入账单 / 转成易仓账单 / 判断金额对不对 / 看导入结果或失败原因** | **先读 `references/tab-settlement-report.md` §7.0 意图识别**，再按 §7 执行；各平台真实表头、识别口径与三层守恒依据查 `references/bill-import-platform-headers.md`。**导入是写操作，须 §7.10 二次确认** |
| **要添加费项 / 导入费项 / 配对 / 取消配对，或看费项编辑结果** | **先读 `references/tab-settlement-fee-item-mapping.md` §6.0 意图识别**，再按 §6 执行（归属键 `/mpf/api/fee-item/**`）；**写操作，须三道闸 + 二次确认 + 编辑结果 6 项回传**，配对前后必查 `query-unmatched-count`。⛔ 与 C 域线下费用（`/mpp/api/custom-fee/**`）严格区分 |
| 要出月度经营损益报告 | 按 `references/api-contract.md` 组装 mpf 请求（店铺 `user-account/queryPage` + SellerSKU `seller-sku-group/queryPage` 双维度），再按 `templates/monthly-pnl.md` 出表 |
| 要从易仓ERP导出报表、确认某张报表里有哪些字段 | `references/ecang-field-map.md` |
| 要算毛利、净利、成本、周转、广告ROI、回款周期等指标 | `references/formulas.md` |
| 数字对不上、毛利异常、月度之间不可比 | `references/pitfalls.md` |
| 要出月度经营损益表 | `templates/monthly-pnl.md` |
| 要做平台结算单与ERP订单勾稽 | `templates/reconciliation-worklist.md` |
| **token 过期、需重新授权、或取数报"登录失效"** | `references/api-contract.md` 认证节；凭据由用户在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）录入，运行时由脚本从 DSH 用户级凭据文件读取 |

### 七页签 → 手册速查（「马上分辨业务功能」）

| tab | 归属键（硬判定） | 手册 | 最易混淆的一点 |
|---|---|---|---|
| 1 店铺 | `/mpf/api/user-account/**` | `tab-settlement-shop.md` | 结算状态 **1/2/3**（≠ 第 6 tab 对账状态 0~5）；无搜索 / 品类 / 负责人 |
| 2 SellerSKU | `/mpf/api/seller-sku-group/**`（带 `-group`） | `tab-settlement-seller-sku.md` | **实测无品类下拉**；3 项搜索 + `skuMap` 隐藏控件 |
| 3 仓库SKU | `/mpf/api/warehouse-sku/**` | `tab-settlement-warehouse-sku.md` | 有一级 / 末级品类两个独立接口；**4 个下载**（含费用汇总 / 费用明细） |
| 4 负责人 | `/mpf/api/manager/**` | `tab-settlement-manager.md` | 「设置负责人」是跨系统跳转；明细下载文案是「日期明细 / 负责人明细」 |
| 5 订单汇总 | `/mpf/api/order-summary/**` | `tab-settlement-order-summary.md` | 点订单号进 **4 个详情 tab** + 77 项费项字典 |
| 6 结算报告 | `/mpf/api/report/**` | `tab-settlement-report.md` | 对账状态 **0~5**；两个导出带 `suffix:"ZIP"`；✅ **导入账单已集成（§7）**，是写操作、须二次确认 |
| 8 费用项目映射 | `/mpf/api/fee-item/**` | `tab-settlement-fee-item-mapping.md` | 与 C 域线下费用（`/mpp/api/custom-fee/**`）完全不同；`optionType` 编号是接口局部的；✅ **添加费项 / 导入费项 / 配对 / 取消配对已集成（§6）**，是写操作、须二次确认与结果回传 |
| 下载中心（跨 7 tab） | `/hub/export/export/executeExport` | `tab-settlement-download-center.md` | 4 个 `SETTLEMENT_*` 枚举；明细靠 `dimension` 区分；账号体系必须一致 |

> 全部 8 份手册的归属键、典型问法、易混淆点、相邻 tab 边界已同步到 `../../yecai-routing/references/capability-map.md` 的 D 域意图识别总表；主理人做路由判定与大模型兜底时以总表为准。
>
> 导入账单的支撑契约 `references/bill-import-platform-headers.md` 由 `tab-settlement-report.md §7` 引用，**不是第 9 个 tab、不是独立业务 / 独立专家**；路由仍按第 6  tab 判定，五值 `CRITERIA_ROUTE` 未变。

> **已移除的旧通道（不要再找）**：nexus MCP（`nexus_call.py`、`nexus-mcp-catalog.md`）、ratel REST 店铺/SKU 端点（`ecang_rest_call.py`、`ecang-rest-api.md`、`ecang-rest-sku.md`）、一键出报告脚本（`ecang_report.py`）已于 2026-12-08 从包内删除。若历史对话里出现过这些名字，一律视为**不可用**，不要尝试恢复或重写。

## 凭据管理

> **DSH 本地凭据**：唯一必需凭据是用户 SSO JWT（`ECCANG_JWT`），由用户在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）录入，保存到 DSH 用户级文件，仅存本机、不随专家包分发。Agent 不得在对话中引导用户粘贴 / 提供 token、不得复述其明文；运行时统一由 `yecai_secure_call.py` 从本机凭据文件读取。

token 只有 20 小时寿命，靠往每台终端设环境变量不可持续。运行时凭据落在团队统一文件 `~/.dsh/yecai-center/yecai-runtime-token.local`（KV 格式，与 `yecai_secure_call.py` 同源），**不在本包内、不随包分发**。`scripts/ecang_cred.py` 仅作**只读状态辅助**（查剩余时长 / 读状态），**不作为在对话中收集 token 的手段**：

```powershell
# 查剩余时长（只读，不回写团队文件）
python -X utf8 ecang_cred.py --status
```

**token 失效时：遇到退出码 3 就停手，不要自己想办法绕过。**

`3` 专门表示 token 缺失 / 已过期 / 认证失败。实测服务端在 token 失效时返回的是 **HTTP 200 + 业务码 `eccang.api.error.code.9999`、`message=登录失效，请重新登录`**，不是 401 —— 只看 HTTP 状态码会把这种情况当成普通业务错误。

此时唯一正确动作是提示用户**在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure），然后重新发送原问题**（凭据只存 DSH 用户级文件）；**不得在对话中引导用户粘贴 / 提供 token、不得复述其明文**。禁止：重试、改用旧数据或其他报表的数字顶上、把"没取到"表述成"没数据"。取数没完成就写"取数未完成"，这是财务场景的底线。

## 四步法（硬性流程）

### 第一步：锚定期望
用一句话写清本次计算的「四要素」：

```
对象（店铺/站点/SKU） + 期间（含确认时点） + 币种（含汇率来源） + 口径（含税/不含税、发货确认/结算确认）
```

四个要素必须全部显式写出。缺任何一个，计算结果的复用价值为零。

### 第二步：填槽位
打开 `references/ecang-field-map.md`，把本次用到的字段名填到「实际表头」列。**易仓ERP的字段名会因版本、行业模板、自定义字段而不同**，不要凭记忆套用。填不出实际表头 = 还没准备好算。

### 第三步：体检
按 `references/pitfalls.md` 的十条自检清单逐条过一遍，在结果里写明"已检查/不适用/存在问题"。

### 第四步：双向验证
至少用两条独立路径交叉验证同一结论（详见 `references/formulas.md` 的验证等式），差额必须解释，不允许抹平。

## 核心口径约定（默认值，用户可覆盖但必须显式声明）

| 项目 | 默认口径 | 备注 |
|---|---|---|
| 收入确认 | 按**发货确认**（出库时点） | 与结算确认的差额记入"平台在途结算"科目 |
| 收入金额 | **不含 VAT/销售税** 的净收入 | 欧洲站售价含 VAT，须剔除 |
| 平台佣金 | 按**不含税**商品金额为基数 | 若平台按含税价计佣，须标注 |
| 退款 | 按**退款发生月**冲减收入 | 同时输出"按原订单月回冲"的第二版供参考 |
| 采购成本 | **移动加权平均** | 与先进先出差异超过 3% 时需说明 |
| 头程运费 | 按**计费重量**分摊 | 与按货值分摊的差异须做敏感性对比 |
| 汇率 | 易仓ERP已折算汇率；否则中国外汇交易中心**月末中间价** | 必须写取数日 |
| 金额单位 | 报表用「元」，汇总用「万元」 | 同一张表内不得混用单位 |
| 期间 | 自然月 | 平台结算周期错位时另附"结算月口径"对照 |

## 输出附加要求

任何基于本 Skill 的计算结果，末尾必须附一段 **口径声明**（不超过 5 行）：

```
口径声明：对象=XX；期间=YYYY-MM（发货确认）；币种=CNY（汇率：ECB月末，2026-09-30）；收入不含VAT；成本为移动加权；头程按计费重量分摊。
数据来源：易仓ERP - 【报表名1】【报表名2】
未取得：XXX（影响：YYY 指标暂不可用）
```

没有这段声明的数字，视为未完成交付。
