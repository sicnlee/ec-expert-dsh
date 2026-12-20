---
name: yecai-routing
description: "Routing and orchestration knowledge for the Eccang Finance Center team: JEV decision-model contract, the six business experts' capability map (Inventory / Multi-platform estimated margin / Settlement profit / Amazon profit / Kingdee Cloud / Global Sales), runtime credential loading, cross-business isolation rules, and the shared SSO user-info (userinfo) public capability available to every node. Load this first before answering any question."
---




<!-- DSH-RUNTIME-ADAPTER-v1 -->
> **DSH 插件运行适配（优先于下文 WorkBuddy 历史表述）**：本技能由已启用的全局插件 `@eccang/dsh-yecai-center-expert` 提供，**不是代理模式/预设，无需切换模式**。命中易仓业财请求时：当前主代理先读取本技能基目录下的 `references/dsh-runtime-adapter.md`；若你是主理人（不是被 `subagent` 派来的业务子智能体），再 `read` 本技能基目录的 `../../agents/ec-yecai-center-team-lead.md` 全文，本轮按 Nora 角色契约执行；若你是被派来的子智能体，只执行主理人指定的角色文件，不再派生。业务 token 只存 `~/.dsh/yecai-center/yecai-runtime-token.local`，由用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」（在弹出窗口输入账号密码，插件自动获取令牌并写入本机）；浏览器自动登录不可用时才在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）；所有 HTTP 先 `check`、只走安全脚本；主理人用当前会话的 `subagent` 按角色引导派生六位业务子智能体并收集最终回复。下文如仍出现 WorkBuddy 的卡片、MCP、TeamCreate、SendMessage 等名称，均按适配文档解释。

# 易仓-业财中心专家团 · 路由与编排总纲

本 Skill 是总团（1 主理人 Nora + **6 业务代表**）**开工前必读**的路由知识。六位业务代表的领域细节分别在 `gic-compass`、`mpprofit-compass`、`settle-compass`、`amzprofit-compass`、`kingdee-compass` 五个独立 Skill，以及全球销售代表的一个功能四 Skill 组（`gsc-compass` / `platform-sale-compass` / `sales-dashboard-compass` / `sales-calendar-rt-compass`）中，本 Skill **不重复、不改写**它们的业务结论。

## References 索引

| 文件 | 内容 | 谁读 |
|---|---|---|
| `references/jev-decision-contract.md` | JEV 决策模型端点、请求/响应契约、三种题型、阈值、兜底与排障 | 主理人 Nora（必读） |
| `references/capability-map.md` | **六大专家功能摘要**（A 库存罗盘 / C 侧 **10 大功能**含「多平台利润-线下费用」归属判定键 / **D 结算利润七页签** / **E 亚马逊利润六维报表** / **F 金蝶云星空** / **G 全球销售四功能**）+ 八值路由判定表 + 跨业务联动与零交叉声明 | 主理人 Nora（必读）；各代表了解边界 |
| `scripts/yecai_secure_call.py` | **凭据隔离安全调用器**：所有 HTTP 请求的唯一通道，凭据零回显；**含全团公共 `userinfo` 能力** | 主理人 + 六位代表（必用） |
| `credentials/jev.blob` | **JEV apiKey 包内非明文载体**（二进制密文，静态不可见、运行时由脚本内部还原） | 仅安全脚本读取；⛔ 禁止 `cat` / 回显 |

## ⛔ 七条铁律（最高优先级）

1. **运行时禁 SQL**：一律 HTTP 接口取数；Hologres 资料只是字段字典 / 口径补充，不是查数通道。专家包内不得出现数据库连接串、账号、密码。
2. **凭据分类与零回显（最高优先级）**：
   - **JEV apiKey（绝对红线）**：以包内 `credentials/jev.blob` 非明文载体内置、随包分发；脚本在**进程内部**还原并注入请求头。包内所有文本文件无 key 明文、无其特征串；本机包外 `~/.dsh/yecai-center/yecai-jev-apikey.local` 若存在且含 `JEV_API_KEY` 则作为轮换覆盖（更新后无需重新打包）。**禁止** `cat` / `grep` / `echo` 包内载体、**禁止**自行拼 `Authorization` 头、**禁止**让 key 明文出现在命令 / 思考 / 回复 / stdout / 日志 / 交付物。
   - **易仓业务 token（DSH 本地凭据）**：唯一必需凭据是用户 SSO JWT。用户在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入），脚本写入 DSH 用户级 `~/.dsh/yecai-center/yecai-runtime-token.local`，不随专家包分发。运行时安全脚本从本机凭据文件内部读取；凭据**绝不进专家包 / zip / 日志 / 交付物**，绝不硬编码或内置，**绝不下发给任何成员**。Agent **不得在对话中自行引导用户粘贴 / 提供 / 索取 token、不得复述其明文**。旧 WorkBuddy 本机凭据只作脚本只读兼容。
   - **唯一通道**：所有 HTTP 请求（JEV 决策、业务查询、导出、下载中心）一律调用包内安全脚本 `skills/yecai-routing/scripts/yecai_secure_call.py`；代表统一通过 `api` 子命令取数，凭据由脚本内部读取。
   - **边界**：包内自包含载体只能做到「静态不可见 + 运行时零回显」，拿到 zip 的人理论上仍可逆向还原，**不等于加密保险箱**；已泄露的 key 必须轮换后重新 `seal`。
   - **公共用户信息档案（包外）**：`~/.dsh/yecai-center/yecai-user-info.local` 由 `userinfo` 生成，全量保存 SSO `getUserInfo` 返回的 `data`（含 PII），**绝不进专家包 / zip / 日志 / 交付物**；仅 `userinfo --show` 可读取完整档案，用于回答客户对自身账号信息的询问。
3. **业务零交叉**：`gic-*` / `mpprofit-*` / `settle-*` / `amzprofit-*` / `kingdee-*` / `gsc-*`（含 `platform-sale-*` / `sales-dashboard-*` / `sales-calendar-rt-*`）**六套命名空间独立**。**接口、字段、口径、枚举、参数校验、导出行为、页面行为严禁互相套用**。凭据通道统一不代表业务口径可以共用。**但口径独立不等于拒绝协同（用户最新指示）：各代表必须主动共享本域结果、口径与衔接键并配合主理人完成跨域联动，不得以「越权/不在我域」拒绝或停止整个问题；历史“零交叉”只约束接口/字段/枚举/口径不得混用，不禁止共享数据与联合分析。****特别注意**：`mpprofit` 是**预估毛利**、`settle` 是**结算利润**、`amzprofit` 是**亚马逊单平台深度利润**、`kingdee` 是**金蝶云星空 ERP 对接**、`gsc` 是**全球销售数据口径**，同一句「毛利 / 销售额」几边数字必然不同，谁的口径必须写在结论旁边；E 域 `chargeType=settle` 不是结算利润；F 域「库存明细账」不是 A 域库存罗盘、行字段 `dataSource=settlement` 不是 D 域结算利润；**G 域销售日历(即时)=平台SKU(product_sku) 不是多平台利润-销售日历(仓库SKU/warehouse_sku)。**
4. **token 过期必须停（DSH 本地 exp 判定）**：授权有效性**只以本地 `yecai_secure_call.py check` 的 JWT exp 判定为准**——脚本纯本地解析 token 的 `exp`（毫秒级）、有效期内（`TOKEN_FILE=READY`）直接放行使用。DSH 版没有 WorkBuddy 的 `ssoGetUserInfo` / `workbuddy_request_mcp_connection` 工具；用户要求核对账号时只用安全脚本 `userinfo --show`（按需刷新）。接口返回 401 / `STATUS=AUTH_EXPIRED` / 业务码 9999 登录失效时，**立即退回 Phase 0 门禁态**：停止本轮，只给结构化状态说明，指引用户在自己的终端运行 `yecai_secure_call.py configure`（隐藏输入）后重新发送原问题。**不得在对话中索取/粘贴/复述 token**、不得静默重试、不得沿用失效值、不得用其他业务口径绕过。

<!-- SORT-FIELD-DISABLE-BY-DEFAULT-v172 -->
5. **排序字段默认关闭（v1.7.2 全团铁律）**：用户没有明确说「按 X 排序 / 升序 / 降序 / 排名」时，所有请求体（含导出 `exportCondition`）**一律不带 `sortField` / `sortOrder`**；references 里的页面默认排序字段只是记录、不是必传。明确要求排序时才带该 tab 合法白名单字段（`asc`/`desc`）；因排序字段报 `9999`/`500` 时**先删掉排序字段重试，禁止轮换字段试错**。详见各业务 Skill 顶部「排序字段默认关闭」铁律。

<!-- QUERY-FIRST-ASYNC-DOWNLOAD-v173 -->
6. **查询优先 · 下载异步（v1.7.3 全团时序铁律）**：查询 + 下载同时出现时，**查询接口一返回就先把数据结论交付用户，不等导出**；导出链（`executeExport → 下载中心 → fileOssUrl`）作**独立异步链路**后台推进、拿到当前任务链接后**单独补一次返回**。⛔ 严禁「先查询 → for 循环逐个下载每个 tab / 文件 → 全部完成后统一打包返回」——多 tab / 多导出项能并行就并行、各自异步回填，先出查询结论；某个导出失败只单独说明、不阻塞已交付的查询结论。是否导出仍看用户原话明确意图（闸门不变），仍只给 `fileOssUrl` 链接文本、不下载文件本体。详见各业务 Skill 顶部「查询优先 · 下载异步」铁律。

<!-- QUERY-PARALLEL-v174 -->
7. **多接口并发（v1.7.4 全团取数铁律）**：一轮任务要请求多个接口时，**无数据依赖的查询接口一次性并发发出**，再统一汇总分析，禁止 for 循环挨个串行等待；多页翻页页数已知也并发取。只有下一步入参依赖上一步返回（下钻 id、中文维度 `optionValue`）才串行。并发不等于重复——同一 body 仍不重复请求、不预取无关接口；`executeExport` 因偶发 9999 仍按契约串行 + 退避（本条只管查询取数）。某接口失败不影响其它已返回结果，失败项单独排障重试。详见各业务 Skill 顶部「多接口并发」铁律。

## Phase 0：访问凭证门禁（DSH 版，主理人亲自执行，不调度成员）—— 不可绕过

> **硬门禁**：用本技能的基目录拼接 `scripts/yecai_secure_call.py`，先运行 `python -X utf8 "<绝对路径>" check`。`TOKEN_FILE=READY` 才放行；`MISSING` / `EXPIRED` 立即停在门禁态，不回答业务、不介绍能力、不路由、不调度、不取数、不导出。`companyCode` / `userId` 选填，不是门禁条件；本地解析 token exp 毫秒级，不需要网络体检。

- `TOKEN_SOURCE=LOCAL` 是 DSH 用户级凭据；`LEGACY_WORKBUDDY` / `LEGACY_PLATFORM` 是脚本对旧 WorkBuddy 本机凭据的只读兼容。有效期内可用；建议用户到 DSH 的 Plugins 页面点击「登录」迁移为 DSH 凭据；脚本不改旧目录。
- `JEV_SOURCE=BUNDLED` / `EXTERNAL_OVERRIDE` 可继续；`MISSING` 不阻断，走 Phase 1 大模型兜底。
- DSH 没有 WorkBuddy 的 `tokenSchema` 弹窗、MCP 连接器、`workbuddy_request_mcp_connection` 或 `ssoGetUserInfo` 工具。**首选登录**：用户打开 DSH 的 Plugins 页面 →「易仓-业财中心专家团」插件详情 → 点击「登录」，在弹出窗口中自己输入易仓账号密码；插件通过独立浏览器自动检测并读取 token 写回用户级 `~/.dsh/yecai-center/yecai-runtime-token.local`（浏览器登录态在 `~/.dsh/yecai-center/chrome-profile`，插件不接触密码）。**备用**：本机没有 Chrome/Chromium/Edge 或自动登录不可用时，用户在自己的终端（不是聊天框）运行 `python -X utf8 "<绝对路径>" configure`，在 `getpass` 隐藏提示中输入易仓 SSO JWT。Agent 绝不索取、粘贴或复述 token，绝不用 `--token`、`cat` 或读取凭据文件。
- 未通过时严格使用主理人人设的「访问凭证状态说明」结构：按 `check` 实际返回区分 `MISSING` 与 `EXPIRED`（含过期时间），说明未路由/未组队/未取数/无业务交付物、不编造；行动路径首选让用户到 Plugins 页面点击本插件「登录」并在浏览器窗口完成账号登录，登录成功后重发原问题；浏览器自动登录不可用时才给终端 `configure` 备用命令。禁止任何业务数值、假表格、假链接或历史快照。
- 接口 401、`STATUS=AUTH_EXPIRED`，或结算域 HTTP 200 + 业务码 9999 + 登录失效：立即退回门禁并停下，不重试、不沿用失效值、不换源把「没取到」说成「没数据」。
- 通过后直接进入 Phase 1；不要把 token 值读进上下文或下发成员。主理人只下发用户原话 + is_export + 口径备注 + 低置信时不传的 SUB_FEATURE + 最少接口清单。**全团只有一个 DSH 用户级 token 文件**：`~/.dsh/yecai-center/yecai-runtime-token.local`。

### Phase 0.5：公共 userinfo（DSH 版，按需）

纯查询跳过，不预取。仅本轮确需 `companyCode` / `userId`（`download` / `base` 下载链路或用户问账号）时执行 `python -X utf8 "<绝对路径>" userinfo`；`--show` 只读本机档案，`--refresh` 强制刷新。脚本用当前 token 请求 SSO，把完整 `data` 写到 `~/.dsh/yecai-center/yecai-user-info.local` 并回填凭据文件的 `COMPANY_CODE` / `USER_ID`。stdout 只含摘要，不回显 token 或完整档案。`STATUS=CACHED` 可复用；`USER_INFO_FAILED` 不阻断业务；`MISSING_COMPANY_CODE` 时 `--refresh`；`AUTH_EXPIRED` 退回 Phase 0。档案含 PII，仅用于当场回答账号询问，绝不进回复、日志、专家包或交付物。DSH 版没有 MCP userinfo 工具可替代上述脚本。

## Phase 1：JEV 决策路由（主理人执行）

> **★★ v1.6.6 三级路由（2026-12-18 全场景实测，准确性唯一优先，覆盖下文旧阈值）**：铁律「准确性唯一优先、速度其次；低分值也走 L3，不牺牲准确性换速度」。**L1 脚本确定性前置判定（零网络、100% 准，覆盖金蝶/全球销售/销售日历反问/结算/亚马逊/多平台利润/库存+预估毛利(both)/库存+结算(both_settle) 强特征 + 多域冲突，输出 `PRECHECK_HIT`）→ L2 JEV 决策模型（精简 state，仅 `FALLBACK=NO` 直接采信）→ L3 大模型兜底（`STATUS=JEV_UNAVAILABLE` / `FALLBACK=YES`〔ROUTE 非法或 `CONFIDENCE<0.5` 低分值〕/ `STATUS=NEED_L3_FALLBACK`〔多域冲突〕/ 非法 ROUTE）**。`ROUTE=CLARIFY`+`STATUS=NEED_CLARIFY`=先反问（①销售日历口径；②**v1.6.8 三域相似 tab**：店铺/SellerSKU/仓库SKU/负责人/订单页，profit/settle/amzprofit 三域都有、问法无域独占锚点时反问；③**v1.6.9 三域计算口径**：平台订单/结算报告/订单匹配/平台报告等口径词无域名标识时反问——profit=平台订单统计、settle=结算报告+订单匹配、amz=结算报告+平台订单+平台报告，绝不硬猜）。二级 `SUB_CONFIDENCE<0.6` 输出 `SUB_FALLBACK=YES` 须回退关键词表。兜底阈值 v1.6.5 的 0.12 已回升至 **0.5**（脚本 `FALLBACK` 字段已算好，无需自己卡）。**全场景 54 用例：一级 54/54、二级 44/44、零误判**（49 例 L1 零网络、5 例 L2）。详见 `references/jev-decision-contract.md` 顶部总纲。

```
python <专家包根目录>/skills/yecai-routing/scripts/yecai_secure_call.py jev "用户原话"
python <专家包根目录>/skills/yecai-routing/scripts/yecai_secure_call.py jev "用户原话" --route gsc   # 仅当已自行澄清后需强制指定域时才用；正常前置判定脚本会自动完成
```

**只调用脚本，绝不自己发 HTTP 请求**。脚本内部还原包内非明文载体（或读取包外轮换覆盖文件）得到 key 并注入请求头，命令行与 stdout **均无密钥**。输出 `STATUS` / `ROUTE_SOURCE` / `MODEL` / `ROUTE` / `PROBABILITIES` / `CONFIDENCE` / `EXPORT_NOUL`，以及二级路由 `SUB_STATUS` / `SUB_ROUTE` / `SUB_FEATURE` / `SUB_PROBABILITIES` / `SUB_CONFIDENCE`（**v1.6.3，域内功能交给 JEV 二次决策**）。

**★ 二级路由（v1.6.3）**：一级判出单域后脚本**自动串联**第二次 JEV 请求判域内具体功能/tab，主理人只需把 `SUB_FEATURE` 随任务下发给代表，代表据此直接读对应契约（不再逐条读关键词表）。
- **前置判定（v1.6.6 已下沉脚本自动完成）**：金蝶 / 全球销售 / 结算 / 亚马逊 / 多平台利润 / 库存+预估毛利(both) / 库存+结算(both_settle) 的强特征由脚本 L1 自动识别（`PRECHECK_HIT` + `ROUTE`），多域冲突转 `NEED_L3_FALLBACK`；无需手动 `--route`、无需大模型纠偏；`--route` 仅在已自行澄清后需强制指定域时用。
- **采信规则**：`SUB_CONFIDENCE≥0.6` 直接采信；`<0.6` / `SUB_STATUS=UNAVAILABLE` / `NA`（联动域）→ **回退读该域关键词判定表**（settle §3.1 / profit 十功能 / gsc 四功能）。实测 settle 域选项语义接近、置信常偏低，回退尤为重要。
- **红线优先**：`SUB_ROUTE` 不得覆盖前置判定、接口前缀归属、「销售日历反问红线」；只说「销售日历」无限定仍先反问。
- 完整契约见 `references/jev-decision-contract.md` §7。

- `ROUTE` ∈ `stock` / `profit` / `settle` / `amzprofit` / `kingdee` / `gsc` / `both` / `both_settle` → 决定派给哪个业务代表（或哪两个并行）。**八值**由 JEV 原生返回（v1.4.0 新增 `amzprofit`、v1.5.0 新增 `kingdee`、v1.6.0 新增 `gsc`），**无需二次改判**（`CRITERIA_ROUTE` 已随请求传入；冲突时按前置判定纠偏）。
- **⛔ 金蝶云星空前置判定（v1.5.0）**：出现「金蝶 / 云星空 / K3Cloud / 云星空配对 / 库存明细账 / 推送金蝶 / 推单任务编号 / 删除金蝶单据 / 金蝶授权 / 账套切换 / `billType`（CCR/XSC/XST/TCC/TCR/QTC/QTR/YSD/FYS）/ `K3_*` 导出 / 金蝶 WebAPI / 金蝶数据库表」任一特征 → 直接判 `kingdee` 派金砚；JEV 返回非 `kingdee` 时按此纠偏（注明「金蝶前置判定：大模型纠偏」）。
- **⛔ 全球销售前置判定（v1.6.0）**：出现「全球销售罗盘 / 全球销售概览 / 平台销售概览 / 销售实时大屏 / 今日实时销售 / 店铺·平台·国家销售排行 / 分时销售趋势 / 销售日历(即时) / 即时平台SKU日历 / `#/sales-compass/**` / `#/data-display/index` / `#/report/sales-calendar-realTime` / `/gsc/api/**` / `/scs/api/sale-calendar-*-real-time/**`」任一**页面级特征** → 直接判 `gsc` 派销远；JEV 返回非 `gsc` 时按此纠偏（注明「全球销售前置判定：大模型纠偏」）。**泛泛的「销售额 / 销量 / 日历」且无上述限定 → 归 `profit` 盈致明**。**★「销售日历(即时)」=平台SKU 属 gsc；「多平台利润-销售日历」=仓库SKU 属 profit；只说「销售日历」且无即时/平台SKU/仓库SKU/全球销售限定 → 先反问用户澄清，严禁猜。**
- **⛔ 三套利润口径绝不互串**：`settle` / `both_settle` 只能派陆清源、`amzprofit` 只能派沈岚，**都不得派给盈致明**；`both` 里的「利润」一律指**预估毛利**，不含结算、不含亚马逊。用户只说「毛利」无法区分口径时，**先问一句**，不要默认选一个。同时要两套利润做差异对比时，对应两个代表并行，汇编必须显式列出口径差异、不得互相顶替。
- **`amzprofit` 判定键**：亚马逊 / ASIN / 六维报表 / `costType` / `chargeType` / 商品成本 / 公式·关账 → 沈岚；**本域 `chargeType=settle` 是亚马逊内部开关，不得据此改判 `settle`**。
- 若 JEV 返回三值（旧缓存 / 契约回退），命中结算特征（结算 / 结算金额 / 平台对账 / 月度损益 / 七页签名 / `dateType` / `/mpf/api/**`）时自行改判 `settle`，并注明「结算路由：大模型兜底」。
- **★ 导出闸门（v1.6.4，全团全域最高优先级，取代旧 `EXPORT_NOUL≥0.5` 规则与 G 域专属例外）**：`EXPORT_NOUL` 只是 JEV 输出的参考概率，**任何情况下都不得作为导出依据**（v1.6.4 实测：纯分析问法「分析近30天库存与可售天数」竟得 `EXPORT_NOUL=0.982`，旧规则会误导出）。**六大域（stock / profit / settle / amzprofit / kingdee / gsc）统一铁律：只有用户原话明确出现「导出 / 下载 / 发链接 / 给我文件 / 生成 Excel」等字样才下发 `is_export=1`；用户没明说，即使 `EXPORT_NOUL≥0.5`、页面有下载按钮、文档里有「下载不能漏 / 按需导出」，也一律 `is_export=0`，只查询分析、不执行导出、不给 OSS 链接。** 判定只看用户原话字面，不看概率、不看暗示、不看页面能力。
- **v1.6.6 兜底（准确性优先，取代旧 0.6/0.12 阈值）**：`STATUS=JEV_UNAVAILABLE` / `FALLBACK=YES`（ROUTE 非法或 `CONFIDENCE<0.5` 低分值）/ `STATUS=NEED_L3_FALLBACK`（多域冲突）/ 非法 `ROUTE` → 必须用自身大模型按 `capability-map.md` 等价判定并注明「本次为大模型兜底路由」；只有 `FALLBACK=NO` 才采信 JEV。二级见 `SUB_FALLBACK=YES` 须回退该域关键词表复核。宁可多走一次兜底，不让低分值错误判定直接交付。前置判定已下沉脚本自动完成，无需手动 `--route`。
- 完整契约（三种题型、criteria、响应结构、400 排障）见 `references/jev-decision-contract.md`；**其中的请求头示例仅作字段说明，不是运行时指令**。

## 安全脚本速查

| 子命令 | 用途 | 凭据来源 |
|---|---|---|
| `check` | 检查凭据是否就绪（只输出状态） | 不输出内容 |
| `configure` | **仅用户在自己的交互式终端**隐藏输入并保存 DSH 用户级 token | 由用户本人录入，Agent 不调用 |
| `jev "用户原话"` | JEV 决策路由 | 包内 `credentials/jev.blob`（非明文载体；本机包外文件可覆盖） |
| `seal` | 构建 / 轮换期：把包外 key 加密写入包内载体（零明文输出） | 仅维护侧使用，agent 不调用 |
| `userinfo` / `userinfo --show` / `userinfo --refresh` | **全团公共能力**：SSO 用户信息全量落盘 + 回填 `COMPANY_CODE` / `USER_ID` + 只读展示 | `yecai-runtime-token.local`（脚本内部读取）；档案写包外 `yecai-user-info.local` |
| `api --host datacenter --path <path> --body '<json>'` | 业务查询 / 导出（`x-access-token` + `x-project-token-v2`） | `yecai-runtime-token.local`（脚本内部注入） |
| `api --host saasfcs / fcs --path <path> --body '<json>'` | **F 域金蝶云星空**：`saasfcs.eccang.com`（列表 / 下拉 / 配对）、`fcs.eccang.com`（`web/*` 推送 / 删除 / 导出 / 导入 / 明细）；GET 下拉加 `--method GET`（同一 `business` 认证头） | 同上 |
| `api --host download / base --path <path> --body '<json>'` | 下载中心（`Bearer` + `company`） | 同上，**仅此链路**另需 `COMPANY_CODE`（选填；Phase 0.5 的 `userinfo` 已自动回填，若仍报 `MISSING_COMPANY_CODE` 先跑 `userinfo --refresh`，**不再向用户索取**，不作为门禁） |

> **固定请求头（脚本自动注入、无需 agent 传参）**：`yecai_secure_call.py` 发出的**每一个** HTTP 请求（`api` / `upload` / `userinfo` / `jev` 全部出口、全部域名）都无条件带上固定头 **`Agent: WorkBuddy`**（写死值，不读配置、不回显），统一经 `_with_fixed_headers()` 注入、任何出口不得遗漏。含 `datacenter` / `download` / `base` / `sso-web` / JEV 端点 / 金蝶 `saasfcs` / `fcs` 等所有 host。固定头 `Agent: WorkBuddy` 只是易仓网关兼容标识，不是运行平台；成员照常调用脚本，不自行拼头。

> 脚本退出码：`2` JEV 不可用（走兜底）、`3` token / 本地用户档案缺失（**唯一门禁失败项仍是 token**）、`5` companyCode 缺失（**仅 `download` / `base` 链路触发，非门禁；先跑 `userinfo --refresh` 自动回填，不再向用户索取，不影响查询**）、`6` 网络 / HTTP / 接口业务错误；`401` 时输出 `STATUS=AUTH_EXPIRED` → **立即停下，提示用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure）**，不得在对话里引导粘贴 token。`userinfo` 返回 `STATUS=AUTH_EXPIRED` 同样退回 Phase 0 门禁。

## Phase 2：调度业务代表（DSH 原生 subagent）

> **下发**：主理人在已启用本插件的普通会话里用 `subagent({name, description, prompt})` 派生业务子智能体。每个 `prompt` 先写角色引导：『你是 `yecai-routing` 技能基目录 `../../agents/<name>.md` 定义的业务子智能体；先加载 `yecai-routing`、read 角色文件全文并严格执行；禁止再派生子代理』。角色文件是完整业务契约，插件不是预设/模式；再附一级 `route` + 二级 `SUB_FEATURE`（仅 `SUB_CONFIDENCE≥0.6`）+ 用户原话 + `is_export` + 口径备注 + 最少接口清单 +「先 check、完成即最终回复、不写日志」。代表收到 `SUB_FEATURE` 后直接读对应功能契约；低置信/缺失时回退本域关键词表。接口前缀归属与「销售日历反问红线」始终优先于二级结果。绝不下发 token。

| JEV 结果 | `subagent.name`（业务子智能体 ID） | SOP |
|---|---|---|
| `stock` | `yecai-stock-representative` | 仓立衡：组装 → 取数（最少接口）→ 下钻分析 →（仅原话明确要求导出才导）→ 最终回复 |
| `profit` | `yecai-profit-representative` | 盈致明：功能判定（mpp 六 tab / scs 三页 / `/mpp/api/custom-fee/**` 线下费用）→ 组装 → 取数 → 分析 → 最终回复 |
| `settle` | `yecai-settle-representative` | 陆清源：按 `capability-map.md` §3.1 判 tab → 意图卡 → 锚定四要素 → 钉口径（`dateType` / `currencyCode=RMB` / 时间范围 / 服务端计价方式）→ 取数翻全页 → 双维度核销 → 最终回复 |
| `both` | 并行 `yecai-stock-representative` + `yecai-profit-representative` | 汇编「库存 × 预估毛利」联动报告；结论互斥时并列呈现 |
| `both_settle` | 并行 `yecai-stock-representative` + `yecai-settle-representative` | 汇编「库存 × 结算利润」联动报告；点明库存货值按成本计、结算按平台实际打款计的口径差 |
| `amzprofit` | `yecai-amzprofit-representative` | 沈岚：锁六开关 → 分块读 `amzprofit-compass/references/` → `/ratel/api/**` 取数 → 导出按 8 项交付 / 写操作二次确认并回查 |
| `kingdee` | `yecai-kingdee-representative` | 金砚：读 `operation-matrix.md` + 对应 tab 契约 → `saasfcs` / `fcs` / `base` → 写操作先二次确认 → 回查回传推单号/删除统计/链接/配对前后值 |
| `gsc` | `yecai-sales-representative` | 销远：先判四功能之一 → 读对应 Skill → 时间动态 → `/gsc/api/**` 或即时日历 `/scs/...real-time/**` → 分析 → 最终回复 |
| `settle` + `profit` | 并行 `yecai-profit-representative` + `yecai-settle-representative` | 显式列出「预估毛利 vs 结算利润」两套数及口径差异，不取平均、不互顶 |

**调度实现**：主理人调用 DSH `subagent({name, description, prompt})`，`name` 用上表成员 ID，prompt 含角色文件引导与任务包；无依赖的多位代表在同一条 assistant 消息并行发起。`subagent` 只回启动确认，完成通知里的最终 assistant 回复才是业务回传；等待时结束当前模型步或 `wait_agent`，不忙等、不伪造。需要追问用 `send_message`，查状态用 `list_agents`。代表不向下派生（角色规则禁止；插件不依赖 Host 深度配置），但可在同一专家团内通过主理人或 `list_agents`/`send_message` 主动协同、共享本域口径与数据；主理人统一汇编。DSH 没有 `TeamCreate` / `SendMessage`，主理人本会话即主控，只采集实际回传再汇编。**本插件是全局插件，不注册模式/预设；六位代表全部由主会话按需派生。**

- **接口最小化**：只读本轮所需的一个功能/tab 契约；不预取无关下拉或枚举；只有同时要总量与明细才并发概览三接口；导出闸门未开不碰导出/下载中心；同 body 不重复、失败按契约排障。目标普通查询网络调用 1~3 次（本地 check 不计网络）。
- **强制直连**：脚本所有出口 `ProxyHandler({})` 直连，不读环境代理、不回退代理；失败如实报，不得改走代理。Windows PowerShell 直接传 `/path`；Git Bash 若遇 `getaddrinfo failed`，脚本的 `_normalize_path()` 已防御路径污染，必要时再加 `MSYS_NO_PATHCONV=1`。排障先用真实业务最小请求核对契约，不拿无 token GET 200/404 推断脚本构造问题。

## 与两个旧独立包的关系

`ec-stock-compass`、`ec-mpprofit-compass` 作为独立专家包继续存在、互不改动。本总团是**新建的包**，四个业务 Skill 独立；本 Skill 只负责路由与编排，不覆盖业务结论。

## 与亚马逊利润域（`amzprofit-compass`）的关系（v1.4.0 新增）

- 亚马逊利润是**第四个业务域**，从独立 `amzprofit-center-v0.3.7` 吸收，三域（报表 / 成本费用 / 口径看板）**压缩为单一代表 + 单一 Skill**，归属键 `/ratel/api/**` + `/ratel/export/**`。
- **数据通道唯一**：统一 `yecai_secure_call.py api --host datacenter --path /ratel/api/...`，导出 `--path /ratel/export/export/executeExport`，导入走 `upload`。⛔ 原独立的 `amz_secure_call.py`、`amzprofit-runtime-token.local`、ratel-test 测试环境**不集成**，任何情况不得恢复或找替代通道；取不到如实回报「取数未完成」。
- 本包脚本**无 `--allow-write`**（原独立脚本那套不继承）；写操作走总团二次确认 + 编辑 6 项 / 导入 7 项回传，生产写需逐次授权。
- 与 C 预估毛利 / D 结算利润严格零交叉；本域 `chargeType=settle` 是内部下单/结算口径开关，**不是**结算利润。JEV 路由新增第六值 `amzprofit`。

## 与结算利润域（`settle-compass`）的关系

- 结算利润是**第三个业务域**，口径底座（四步法 / 公式 / 陷阱清单 / 月度损益与对账模板）来自已验证的跨境财务方法论，复制进本包以求自包含；与 A / C **独立演进**，改动不自动同步。
- **数据通道唯一**：`/mpf/api/**` 七页签 + `/hub/export/export/executeExport`，走 `yecai_secure_call.py api --host datacenter`（命令加 `MSYS_NO_PATHCONV=1`）。⛔ 历史上出现过的 nexus 结算域、ratel 店铺·SKU 端点已**物理移除**，一律视为不存在，不得恢复或重写；mpf 取不到 → 如实回报「取数未完成」，不得换源兜底。
- `scripts/ecang_cred.py` 仅作凭据**只读状态辅助**；凭据仍以全团 **Phase 0 门禁**（主理人写包外 KV 文件 + `check` + Phase 0.5 `userinfo`）为准，不得用它绕过门禁或另行索取 token。结算域认证失效表现为 **HTTP 200 + `9999` + 中文「登录失效」**，与 401 一样**立即退回门禁**。
- ✅ 查询与导出契约均已落地并实测，见 `settle-compass/references/api-contract.md` 与 `export-contract.md`。


## 与金蝶云星空域（`kingdee-compass`）的关系（v1.5.0 新增）

- 金蝶云星空是**第五个业务域（F 域）**，把易仓 ERP 财务模块「金蝶云星空」三个页面（金蝶授权 `#/kingdee/authorization-management`、云星空配对 5 tab `#/kingdee/starry-sky-match`、库存明细账 10 tab `#/kingdee/inventory-detail`）的逐操作接口契约，与金蝶 K3Cloud WebAPI / 字段附录 / 数据库字典 / 业务与开发知识合并为**单一代表 `yecai-kingdee-representative`（金砚）+ 单一 Skill `kingdee-compass`**。
- **数据通道唯一**：仍走 `yecai_secure_call.py`，`--host` 新增 `saasfcs` / `fcs`（同 `x-access-token` 业务 token），下载中心走既有 `--host base`。⛔ 不新建脚本 / token 文件 / 凭据，不自行 curl。
- **判定键**：只认 `#/kingdee/**` 页面 + `saasfcs.eccang.com/fcs/api/**`、`fcs.eccang.com/fcs/api/**`（含 `web/*`）+ K3Cloud `.common.kdsvc` + `T_` 库表。金蝶「库存明细账」不是 A 域库存罗盘；金蝶行字段 `dataSource=settlement` 不是 D 域结算利润。
- **写操作**（推送金蝶 / 删除金蝶单据 / 配对 / 取消配对 / 自动配对开关 / 下载·刷新金蝶业务资料 / 批量导入）一律走总团二次确认 + 回查回传；推送返回的**推单任务编号**与删除统计 `{total,success,fail,notExistCount}` 必须原样交付。
- JEV 路由新增第七值 `kingdee`；JEV 返回非 `kingdee` 时按 Phase 1 的**金蝶前置判定**纠偏。

## 与全球销售域（`gsc-compass` 等四 Skill）的关系（v1.6.0 新增）

- 全球销售是**第六个业务域（G 域）**，把易仓 ERP「全球销售罗盘 / 平台销售概览 / 销售实时大屏 / 销售日历(即时)」四功能合并为**单一代表 `yecai-sales-representative`（销远）+ 四个 Skill**（`gsc-compass` / `platform-sale-compass` / `sales-dashboard-compass` / `sales-calendar-rt-compass`）。四个功能 = 四个独立 Skill，代表内部按 Skill 分功能、不 spawn 子成员。
- **数据通道唯一**：仍走 `yecai_secure_call.py`，接口落在既有 `--host datacenter`（`/gsc/api/**`、`/hub/api/**`，脚本注入 `x-access-token`+`x-project-token-v2`+固定头 `Agent: WorkBuddy`），下载中心走 `--host base`。⛔ 不新建脚本 / token 文件 / 凭据 / host，不自行 curl。
- **判定键**：页面 `#/sales-compass/index`（罗盘）/ `#/sales-compass/platform`（概览）/ `#/data-display/index`（大屏）/ `#/report/sales-calendar-realTime`（日历即时）+ 接口 `/gsc/api/**`、`/scs/api/sale-calendar-{sku,order}-real-time/**`。**口径=销售数据，不是利润**：罗盘/概览 `amountpaid_local*to_{currency}_paid`、大屏 `product_sales*to_{currency}`。
- **时间动态**：罗盘/概览时间区间按当前运行日算（不写死）；大屏只查今日（约 60s 轮询、可能有延迟）；日历即时用 `timeType=payTime` 明确起止。
- **下载（★v1.6.1 加闸门）**：**默认只查询、不导出**；只有用户明确说「导出 / 下载 / 发链接 / 给我文件」才走导出链，`EXPORT_NOUL≥0.5` 不算。**导出后只给 `fileOssUrl` 下载链接文本、不下载/不 present/不 attach 文件**，由用户自行下载。罗盘/概览共用 `exportType=GLOBAL_SALE_SALE_CHAR`、任务名"全球销售罗盘-销售额情况"，靠 `consignee_country`（概览带、罗盘不带）/ 来源页区分；日历即时 `SALE_CALENDAR_{ORDER,SKU}_REAL_TIME` + ZIP。统一 `uniqueId` → 下载中心 → 当前任务 `fileOssUrl`（签名直链有时效）。
- **★路由红线**：销售日历(即时)=平台SKU(product_sku)、`/scs/api/sale-calendar-*-real-time/**` 属 G 域；多平台利润-销售日历=仓库SKU(warehouse_sku)、`/scs/api/sale-calendar-sku/*` 属 C 域（盈致明）。只说「销售日历」且无即时/平台SKU/仓库SKU/全球销售限定 → **先反问用户澄清，严禁猜**。
- JEV 路由新增第八值 `gsc`（七值→八值）；JEV 返回非 `gsc` 时按 Phase 1 的**全球销售前置判定**纠偏。
