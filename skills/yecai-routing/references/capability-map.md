# 六大业务专家功能摘要与路由判定表

> 这是主理人 Nora 做大模型兜底路由的**唯一摘要**、也是脚本 L1 前置判定关键词的**同步依据**。业务细节以六个业务 Skill 组各自的 SKILL.md / references 为准，本表不覆盖、不改写它们的结论。业务口径互相独立：**C 是预估毛利、D 是结算利润、E 亚马逊是单平台深度利润、G 是全球销售数据口径**，同一句「毛利 / 销售额」几边数字必然不同，结论旁必须写明用的是哪一套。

> **★★ v1.6.6 三级路由（2026-12-18 全场景实测，准确性唯一优先）**：路由不把长摘要塞进 JEV `state`（实测会把准确率从 8/10 拉到 2/10）。**L1 脚本确定性前置判定（零网络、100% 准，关键词见 §四与脚本 `_PRECHECK_*`）→ L2 JEV 决策模型（精简 state、`laya-rl-agent`、`FALLBACK=NO` 才采信）→ L3 大模型兜底（`STATUS=JEV_UNAVAILABLE` / `FALLBACK=YES`〔ROUTE 非法或 `CONFIDENCE<0.5` 低分值〕/ `STATUS=NEED_L3_FALLBACK`〔多域冲突〕/ 非法 ROUTE，用本表判定）**。用户铁律「准确性唯一优先、低分值也走 L3、不牺牲准确性换速度」：v1.6.5 阈值 0.12 已回升至 **0.5**；库存+预估毛利(both)/库存+结算(both_settle) 联动进 L1（触发词含「联动/同时/一起/影响/结合/交叉」）；全球销售+多平台利润同时出现=跨功能对比→`NEED_L3_FALLBACK` 不硬猜；二级 `SUB_CONFIDENCE<0.6` 输出 `SUB_FALLBACK=YES` 回退关键词表复核。下面 §四既是 L3 兜底依据也是 L1 强特征来源——**改本节关键词必须同步脚本 `_PRECHECK_*`（八值硬编码红线）**。**全场景 54 用例：一级 54/54、二级 44/44、零误判**（49 例 L1 零网络、5 例 L2）。

> **★★★ v1.6.8 三域相似 tab 消歧（2026-12-18，最高优先级，覆盖下文所有 tab 路由）**：C 多平台利润 / D 结算利润 / E 亚马逊利润**都含「店铺 / SellerSKU / 仓库SKU / 负责人 / 订单页」同 tab**——这些页签名本身**不区分域**。**L1 新增反问闸门**（脚本 `_TAB_AMBIGUOUS` + `_TAB_DOMAIN_MARKERS`）：命中此类共通 tab 词，但**没有任何域独占锚点**（profit: 多平台利润/预估毛利/RMA/品类分析/线下费用…；settle: 结算/结算金额/费用项目映射/dateType…；amzprofit: 亚马逊/ASIN/六维/costType/店铺划款…）、也无联动词/其它域强特征时 → 直接 `STATUS=NEED_CLARIFY` `ROUTE=CLARIFY`，**反问用户是哪套口径，绝不硬猜**（实测无标识时 JEV 以 0.06~0.36 低置信硬猜成 profit/settle/甚至 stock）。带域全称/专属词的问法不受影响、仍毫秒级定域。**二级** profit 域对「店铺tab / SellerSKU tab / 仓库SKU tab / 销售日历」criteria 加排他词（普通 SKU 列表 vs 日历矩阵网格），消除「销售日历」把 SellerSKU/仓库SKU tab 吸走的误判（实测二级 0.54/–/– → 0.95/0.99/0.74）。**真实域必须带标识才判；只说 tab 名一律反问**。

> **★★★ v1.6.9 三域「计算口径」本质（2026-12-18，用户反复强调，最高优先级）**：三套利润的**数据来源与计算本质**各不相同，是区分它们最根本的依据——**C 多平台利润(profit)=按跨境电商平台订单统计（销售订单维度）→预估毛利**；**D 结算利润(settle)=按后台结算报告 + 平台订单匹配统计（结算报告维度）→实际结算**；**E 亚马逊利润(amzprofit)=按结算报告 + 平台订单 + 平台报告（三源）统计→Amazon 深度利润**。口径词**跨域复用**（「结算报告」D/E 都有、「平台订单」C/D/E 都有），**单看口径词不能定域**：脚本 `_precheck_route` 新增口径闸门——命中口径描述词（`_CALIBER_WORDS`：平台订单/销售订单/订单维度/结算报告/平台报告/订单匹配）但**无域品牌标识**（`_CALIBER_BRAND`：多平台利润/结算利润/亚马逊/ASIN…）时 → `STATUS=NEED_CLARIFY` 反问用户指哪套口径，绝不硬猜。带上域名的问法照常毫秒级定域（带域标识口径问 6/6 准、无标识口径问 6/6 反问）。**⚠️ 特别注意**：「按结算报告+平台订单+平台报告统计的利润」是 **amz 三源口径**，不得因含「结算报告」被硬判 settle；多口径对比（"销售订单 vs 结算报告"）一律反问/L3。三套口径绝不互串、结论旁必须写明口径。

> **★★ 全域导出闸门（v1.6.4，最高优先级，覆盖下表所有域的「导出 / 下载」能力描述）**：下表各域的「导出 / 下载能力」只说明**该域具备什么能力**，**不代表可以主动执行**。**六域一律默认只查询、不导出**：只有用户原话明确说「导出 / 下载 / 发链接 / 给我文件」才执行，`EXPORT_NOUL≥0.5`、页面有下载按钮、文档里「下载不能漏」字样**一律不算**；闸门未开不碰 `executeExport` / 下载中心、不给 OSS 链接；闸门开了也只给 `fileOssUrl` 链接文本、不下载文件本体 / 不 present / attach。

> **v1.6.0 新增第六个业务域 G 全球销售**：易仓 ERP「全球销售罗盘 / 平台销售概览 / 销售实时大屏 / 销售日历(即时)」四功能，合并为单一代表 `yecai-sales-representative`（销远）+ **四个 Skill**（`gsc-compass` / `platform-sale-compass` / `sales-dashboard-compass` / `sales-calendar-rt-compass`），JEV 路由七值→**八值**（新增 `gsc`，另有**全球销售前置判定**兜底纠偏）。接口 `/gsc/api/**` + `/scs/api/sale-calendar-*-real-time/**`，统一走 `yecai_secure_call.py api --host datacenter|base`，**不引入第二套脚本 / token / host**。口径=销售数据非利润；销售日历(即时)=平台SKU 属 G 域，多平台利润-销售日历=仓库SKU 属 C 域，**只说「销售日历」无明确限定必须先反问澄清**。

> **v1.5.0 新增第五个业务域 F 金蝶云星空**：易仓 ERP 财务模块「金蝶云星空」三个页面（金蝶授权 / 云星空配对 5 tab / 库存明细账 10 tab）逐操作契约 + 金蝶 K3Cloud WebAPI / 字段附录 / 数据库字典 / 财务与开发资料，压缩为单一代表 `yecai-kingdee-representative`（金砚）+ 单一 Skill `kingdee-compass`，JEV 路由六值→**七值**（新增 `kingdee`，另有**金蝶前置判定**兜底纠偏）。域名 `saasfcs.eccang.com` + `fcs.eccang.com` + `base-api` 下载中心，统一走 `yecai_secure_call.py api --host saasfcs|fcs|base`，**不引入第二套脚本 / token**。

> **v1.4.0 新增第四个业务域 E 亚马逊利润**：从独立 `amzprofit-center-v0.3.7` 吸收，压缩为单一代表 `yecai-amzprofit-representative` + 单一 Skill `amzprofit-compass`，JEV 路由五值→**六值**（新增 `amzprofit`）。归属键 `/ratel/api/**` + `/ratel/export/**`，**统一走唯一脚本 `yecai_secure_call.py api --host datacenter --path /ratel/...`，不引入第二套脚本 / token / 环境基址**（独立脚本 `amz_secure_call.py` 与 `amzprofit-runtime-token.local` 已不集成）。

> **全团固定请求头（硬性规定，v1.5.7 扩至全部请求）**：`yecai_secure_call.py` 发出的**每一个** HTTP 请求（api / upload / userinfo / jev 等所有出口、所有域名）都无条件注入固定头 **`Agent: WorkBuddy`**（写死值，不读配置、不回显），统一经 `_with_fixed_headers()` 注入、任何出口不得遗漏。覆盖 A `/gic/api/**`、C `/mpp/api/**` + `/scs/api/**`、D `/mpf/api/**`、E `/ratel/api/**`、F 金蝶 `saasfcs` / `fcs`、三域导出 `/hub/**`、下载中心 `download-center-api` / `base-api`、鉴权 `sso-web`、JEV 端点 `laya` 等**全部域名与链路**。此为脚本级规则，各成员照常调用脚本即可，不得自行拼头、不得在命令 / stdout / 文档中暴露任何凭据明文。

## 一、A 库存罗盘（`gic-compass` · `ec-stock-compass`）

**定位**：把自然语言变成库存诊断 —— 自动组装复杂查询参数 → 只走 HTTP 接口取数 → 下钻分析 → 返回「数据结果 + 建议 + 行动路径」；要下载时走导出与下载中心，把 OSS 下载链接和数据一起交付。

| 维度 | 内容 |
|---|---|
| 网关 / 项目 | `/gic/api/**`（`ec-saas-gic`）、Yapi project/1164 共 12 接口 |
| 核心口径 | **`dayType` 可售天数 7d / 14d / 30d / 90d**；市场归属、品类、SKU、仓库、产品维度 |
| 主要页面 | 产品页、仓库页（**6 个页面**各有导出入口） |
| 典型问法 | 近 30 天各市场归属库存与可售天数；按品类下钻找出可售天数 > 12 个月的 SKU；把当前产品页导出 Excel 并发链接 |
| 能力链 | 自然语言 → 复杂嵌套 JSON → `/gic/api/**` 取数 → 明细下钻 → 指标解读 / 异常识别 → 建议 + 行动路径 → 导出 `executeExport` → 下载中心 `fileOssUrl` |
| 导出 | `POST https://datacenter.eccang.com/hub/export/export/executeExport`（两层 `/export`）+ 下载中心轮询；GIC 自有导出枚举 |
| 币种 | **AUD 不可用**（与 C 相反，业务隔离实证） |
| 领域 Skill | `skills/gic-compass/` → `SKILL.md` + `api-contract.md` / `export-contract.md` / `hologres-schema.md`（仅字段字典）/ `yapi-full.json` |

## 二、C 多平台利润（`mpprofit-compass` · `ec-mpprofit-compass`）

**定位**：多平台利润与数据罗盘分析，覆盖 **10 大功能（9 大报表分析 + 1 个线下费用管理）**，跨 **mpp / scs 两个独立服务**；报表类走「参数组装 → HTTP 取数 → 下钻 → 结果/建议/行动路径 → 导出下载链接」全链路。**第 10 功能「多平台利润-线下费用」是 mpp 域下的独立功能模块**（`/mpp/api/custom-fee/**`，含查询 + 写操作 + 模版导入），**不走 `executeExport` 导出、不套用六 tab 组装校验**。

### 十大功能（9 大报表分析 + 1 个线下费用管理；用户点名，逐项列出）

| # | 功能 | 服务 | 说明 |
|---|---|---|---|
| 1 | 店铺 | mpp | 图表概览页：毛利 / 总收入 / 总支出 / 毛利率三卡，平台·店铺·仓库维度 +「更多分析」动态维度 |
| 2 | SellerSKU | mpp | 按 SellerSKU 的销量、销售额、成本、费用、预估毛利 / 毛利率 |
| 3 | 仓库SKU | mpp | 按仓库 SKU 维度，含普通品 / 非普通品视图开关 |
| 4 | 运营负责人 | mpp | 按运营负责人聚合的利润表现 |
| 5 | 订单统计 | mpp | 订单级列表 + 单笔订单 `detail` 明细 |
| 6 | RMA | mpp | 退款 / 重发 / 退件三子 tab + 公共状态下拉 |
| 7 | 品类分析 | scs | 品类维度销售表现，页面「所有页总计」与 `queryTotal` 互校 |
| 8 | 销售排行榜 | scs | **店铺 / 人员 / 产品三个 tab**（三套校验，不可共用） |
| 9 | 销售日历 | scs | 订单 / 仓库SKU 两个 tab，日历矩阵 + `-char` 图表端点 |
| **10** | **多平台利润-线下费用（线下费用导入）** | **mpp** | **独立功能模块，非六 tab**：查询（`select-list` 一次 10 组值域 + `query-by-page` 6 条件）、写操作（添加费用 / **费用项设置 `M_` 开头·30 总数含已有·保存走 `save-fee-item` 全量 `itemList`（已有 + 新增，`costItemId` 空串 = 新增；`select-list` 仅查询值域）** / **批量导入先问店铺 or 仓库SKU 维度** → 拉模版 → 上传 → 自动校验结果）；支出填负数、币种含 AUD；**无 `executeExport` 枚举**。契约 `tab-offline-expenses.md` |

> **★ 第 10 功能归属判定键（以后别的业务也叫「线下费用」）**：只认 **接口前缀 `/mpp/api/custom-fee/**` + 菜单组「报表 → 线下费用导入」**；不是这个前缀就不是本功能。它与 mpp 六 tab **同域但不同构**：查询体无 `currencyCode` / `viewType` / `dimension` / `sortField` / `pageTotalType` / `inputOptionsConditionList`，`timeCondition` 无 `timeZone`；**严禁套用 mpp 六 tab 或 scs 三页面的组装校验与导出流程**。`costType`（导入）与 `feeDimension`（查询/表单）同值不同名：`user_account` / `warehouse_sku`。

| 维度 | mpp | scs |
|---|---|---|
| 网关 / Yapi | `/mpp/api/**` · project/1134 · 18 接口 | `/scs/api/**` · project/1141「数据罗盘」· 17 接口（页面实际 19 端点，Yapi 漏 2 个 `-char`） |
| 生产 Nacos ns / 端口 | `ec-mpp-prod` `4f7807f4-…` / 3890-3892 | `ec-scs-prod` `90104634-…` / 8016-8018 |
| 核心口径 | `timeCondition`、`viewType`、`dimension`、`currencyCode`、`pageTotalType` | 同名字段**语义与严格度完全不同** |
| 缺 `timeCondition` | **200 但静默放宽时间范围（最危险）** | **NPE 9999** |
| 缺 `currencyCode` | 店铺 500 / 列表 tab 静默 / RMA 9999 | 品类最宽容；人员/店铺榜 9999 |
| 「下载历史」 | 只开 dialog，**不导出** | 点「确认」会**真的重新 executeExport**（`downloadType:"1"`，文件名带「（历史）」） |
| 导出 | `/hub/export/export/executeExport`，页面相关 **15 项枚举** | `/mfc/export/export/executeExport`，**6 项枚举**（日历带 `suffix:"ZIP"`） |
| 导出域名 | `datacenter.eccang.com` | **`datacenter.eccang.com`（已统一）**，仅路径前缀不同 |
| 币种 | **AUD 合法** | 日历 `timeZone='xyz'` / 按月 / `pageTotalType` 非字符串 `"1"` 皆 9999 |

> 两套 `SearchConditionDto`、两套导出枚举、两套下载中心 `systemCode`（`mpp` / `mfc` 并列）。**参数组装 / 校验 / 导出严禁互相套用**。
> 领域 Skill：`skills/mpprofit-compass/` → `SKILL.md` + **7 份 `tab-*.md`（第 7 份 = `tab-offline-expenses.md`）** + `api-contract.md` / `export-contract.md` / `scs-pages-contract.md` / `scs-export-contract.md` / 两份 Yapi 原文。

## 三、D 结算利润（`settle-compass` · 实际结算口径）

**定位**：按平台**实际结算**算钱 —— 结算金额、结算利润、已结算费用、店铺 / SKU 双维度完整损益、月度损益与平台对账。与 C 的根本区别：**C 是预估毛利（`/mpp/api/**` + `/scs/api/**`，基于订单与费用预估），D 是结算利润（`/mpf/api/**` 七页签，基于平台实际结算单）**。

> **★ 归属判定键（以后别的业务也叫「利润」）**：只认网关前缀 **`/mpf/api/**`** + 菜单「结算利润」七页签（店铺 / SellerSKU / 仓库SKU / 负责人 / 订单汇总 / 结算报告 / 费用项目映射）。结算域的 `SELLER_SKU_GROUP` / `WAREHOUSE_SKU_GROUP` 等导出枚举与 C 域的 `SELLER_SKU` / `WAREHOUSE_SKU` **是两套**，文件名前缀 `结算利润_` vs `多平台利润_`，**不得混用**。

| 维度 | 内容 |
|---|---|
| 网关 / 服务 | **`/mpf/api/**`**（`ec-saas-mpf`）+ 导出 `/hub/export/export/executeExport`；与 A / C **同一 host `datacenter.eccang.com`、同一认证头**，但**不同服务，参数校验 / 字段 / 导出枚举严禁互套** |
| 核心口径 | `dateType`（`day`/`month`，**明细必填，缺了必失败且报错被吞**）、`currencyCode`（合计必须 `RMB`；页面默认中文 `原币种`，不是 `CNY` / `ORIGINAL`）、`timeType` + 时间范围、计价方式 `profitCostMethod`（**服务端注入、客户端不可改**，结论只能注明「当前计价方式未知」） |
| 典型问法 | 这个月结算利润多少；Amazon 各费用项构成；店铺 / SKU 双维度损益核对；平台结算单与 ERP 订单勾稽；月度经营损益 |
| 能力链 | 锚定四要素（对象 / 期间 / 币种 / 口径）→ 钉口径 → 取数翻全页 → 双维度核销 → 异常归因 → 建议 + 行动路径 → 导出下载链接 |
| 已知陷阱 | 缺 `timeCondition` 静默返回 0 条（HTTP 200）；明细缺 `dateType` 导出提交成功但 90 秒后失败、remark 只有「导出任务执行失败」；`pageSize ≤ total` 静默截断；原币直接相加是废数；认证失效是 **HTTP 200 + `9999` + 中文「登录失效」**（不是 401） |
| 契约状态 | ✅ 查询 + 逐 tab + 导出**三层契约全部端到端实测**（v1.3.0）：`references/api-contract.md`（通用 DTO / 七页签接口）、**8 份 `references/tab-settlement-*.md`**（逐 tab 生产实测，头部带意图识别卡）、`references/export-contract.md` + `tab-settlement-download-center.md`（**7 tab × 19 个下载/导出按钮全部可用**，15 个 `exportType`，17 xlsx + 2 zip）。★ **旧结论作废**：结算报告 / 费用项目映射的导出真实枚举带 `SETTLEMENT_` 前缀（`SETTLEMENT_REPORT` / `SETTLEMENT_REPORT_BILL` / `SETTLEMENT_EC_FEE_ITEM` / `SETTLEMENT_PLATFORM_FEE_ITEM`），四个按钮全部跑通；此前「hub 未注册、不可用」是**用错枚举名提交被拒**导致的误判，见 `export-contract.md` §6。**v1.3.1 新增**：导入账单已集成（`tab-settlement-report.md §7` + `bill-import-platform-headers.md`），归属第 6 tab、未新增专家 / 路由值。**v1.3.2 口径收敛**：导入账单全链路统一 `datacenter.eccang.com` + `/mpf/api/**`，两个值域接口 `common/settlement-task/platform`、`common/settlement-import/report-type` 由 `/mfc/api/**` 迁入 `/mpf/api/**`，旧的并列候选 / 环境差异留档已清除。**v1.3.3 新增**：费用项目映射**四块写操作**（添加费项 / 导入费项 / 配对 / 取消配对）已集成到 `tab-settlement-fee-item-mapping.md §6`，归属第 8 tab、未新增专家 / Agent / Skill / 路由值，统一 `--host datacenter` |
| 数据通道 | **唯一**：`yecai_secure_call.py api --host datacenter --path /mpf/api/...`（**必须加 `MSYS_NO_PATHCONV=1`**）；导入账单的值域 / 上传记录 / 上传端点**同样 `--host datacenter` 直达**（含迁入的两个 `common/*` 值域接口），无第二套 host / 凭据 / 环境基址。⛔ nexus / ratel 两套旧通道已物理移除，**任何情况下不得找替代通道**；mpf 取不到 → 如实回报「取数未完成」，不得换源兜底 |
| 领域 Skill | `skills/settle-compass/` → `SKILL.md` + `references/`（**api-contract / export-contract / 8 份 `tab-settlement-*.md` 逐 tab 运行时契约**，其中 `tab-settlement-report.md §7` = 导入账单 / **`bill-import-platform-headers.md` 导入账单支撑契约** / ecang-field-map / formulas / pitfalls）+ `templates/`（月度损益 / 对账差异）+ `scripts/ecang_cred.py`（凭据只读辅助） |
| 承载代表 | `yecai-settle-representative`（陆清源）—— **`settle` / `both_settle` 只派他，不得派盈致明** |

## 三·E、E 亚马逊利润（`amzprofit-compass` · 亚马逊单平台深度利润）

**定位**：亚马逊**单平台**深度利润——六维利润报表（店铺 / SellerSKU / ASIN / 仓库SKU / 运营负责人 / 订单汇总）+ 交易明细 + 店铺划款，商品成本与四套 `costType`，线下费用分摊，成本导入，利润公式 / 看板 / 关账。与 C 多平台预估毛利、D 平台结算利润是**三套独立口径**。

> **★ 归属判定键（硬判定）**：只认网关前缀 **`/ratel/api/**`（业务）+ `/ratel/export/**`（导出，独立服务 `ec-ratel-export`）**。同名「利润 / 成本 / 费用 / 线下费用 / 关账」未点名亚马逊特征（Amazon / ASIN / `costType` / `chargeType` / 六维报表）时先判是不是 C 或 D。**本域 `chargeType=settle` 是亚马逊内部下单/结算口径开关，不是 D 域结算利润。**

| 维度 | 内容 |
|---|---|
| 网关 / 服务 | **`/ratel/api/**`**（查询 / 写 / 导入）+ **`/ratel/export/export/executeExport`**（导出，`command.url:true` 同步 OSS 直链）；与 A/C/D **同一 host `datacenter.eccang.com`、同一认证头**，但不同服务，参数 / 口径 / 枚举严禁互套 |
| 六开关口径 | 1 期间（Asia/Shanghai）· 2 币种（`ORIGINAL`/`rmb`/`usd`）· 3 `chargeType`（`ord`/`settle`）· 4 `costType`（1 商品成本配置 / 2 FBA 进销存 / 4 ERP 先进先出 / 5 月末加权）· 5 维度 · 6 公式（默认/自定义）。两数不同必是六项之一不同 |
| 典型问法 | 亚马逊各店铺 / SellerSKU / ASIN 赚了多少；成本用的哪套 `costType`；哪些费用吃掉毛利；本月关账没有；导出六维报表；把商品成本导进去 |
| 能力链 | 锁六开关 → 判分块（报表 / 成本费用 / 口径看板）+ 操作（查询/导出/导入/编辑）→ 取数翻全页 + 三源对平 → 口径解释 / 写操作二次确认 → 回传（查询六要素 / 导出 8 项 / 导入 7 项 / 编辑 6 项）|
| 已知陷阱 | `chargeType` 不问清即取数 = 埋雷（`ord`/`settle` 两口径不同）；改成本/导入后报表**不会立即变**（要等 `refreshHistoryOrderCost`，同日限次 `code.0003`）；交易明细 `costType` 必填、`ORIGINAL` 静默切 USD；订单汇总 ≠ 利润报表（差 3.14×，非缺陷）；看板固定用自定义公式、四端点必带 `inputOptionsConditionList: []`；关账是否锁数据 / 改公式是否重算历史**未证实** |
| 契约状态 | ✅ 原团 141 端点全实测（写/导入在 ratel-test 测试环境），15 份契约内化到 `amzprofit-compass/references/`（三域 api-contract + pitfalls + field-dictionary + fee-item-map + 四 operations 契约）；**22/22 导出类型逐类实测直链**。集成后只认总团脚本，写/导入走二次确认、生产写需逐次授权 |
| 数据通道 | **唯一**：`yecai_secure_call.py api --host datacenter --path /ratel/api/...`（加 `MSYS_NO_PATHCONV=1`）；导出 `--path /ratel/export/export/executeExport`；导入 `upload --host datacenter --path /ratel/api/...`。⛔ 独立 `amz_secure_call.py` / `amzprofit-runtime-token.local` / ratel-test 环境**不集成**，任何情况不得找替代通道 |
| 领域 Skill | `skills/amzprofit-compass/` → `SKILL.md` + `references/`（`amz-capability-map` / `report-api-contract` / `report-pitfalls` / `field-dictionary` / `fee-item-map` / `report-export-contract` / `cost-api-contract` / `cost-import-contract` / `caliber-api-contract` / `routing-contract` / `operation-matrix` + `operations/` 四类契约）|
| 承载代表 | `yecai-amzprofit-representative`（沈岚）—— **`amzprofit` 只派他，不得派盈致明 / 陆清源** |

## 四、F 金蝶云星空（`kingdee-compass` · 金蝶云星空 ERP 对接）

**定位**：易仓 ERP 财务模块「金蝶云星空」三页面的逐操作接口契约 + 金蝶 K3Cloud 接口/字段/数据库/业务/开发知识。与 A/C/D/E 四域**完全独立**：它不产出利润口径数字，而是「查询条件怎么组装、接口怎么调、推单任务编号是多少、删除/下载/配对证据怎么交付」。

> **★ 归属判定键（硬判定）**：只认 `#/kingdee/**` 三个页面（`authorization-management` / `starry-sky-match` / `inventory-detail`）+ 网关前缀 **`saasfcs.eccang.com/fcs/api/**`** 与 **`fcs.eccang.com/fcs/api/**`**（含 `web/*`）+ 下载中心 `base-api.eccang.com/api/v1/download-center/task/{uniqueId}` + 金蝶 K3Cloud WebAPI（`.common.kdsvc`）+ `T_` / `TM_` 库表。**金蝶「库存明细账」不是 A 域库存罗盘；金蝶行 `dataSource=settlement` 不是 D 域结算利润。**

| 维度 | 内容 |
|---|---|
| 页面 / 域 | 金蝶授权管理（`#/kingdee/authorization-management`）、云星空配对 5 tab（`#/kingdee/starry-sky-match`）、库存明细账 10 tab（`#/kingdee/inventory-detail`） |
| 双域名 | `saasfcs`（新工程：列表 / 下拉 / 配对保存·取消配对）；`fcs`（老工程：`web/*` 推送 / 删除 / 导出 / 导入 / 自动配对 / 明细弹窗）；下载中心 `base-api` |
| 核心口径 | 账套 `accountSetId`（切换只换参数不发请求）、`dateType`（各 tab 不同：销售退货更新时间=4、标准应收更新时间=3）、`hideLimit`、`sendStatus` 0 未推送/1 成功/2 失败、`billType`（推送单据类型）、删除条件键 `*DeleteCondition`、导出 `exportTypes`（`FCS_*` / `K3_*`） |
| 典型问法 | 金蝶怎么配对；某店铺 / 物料 / 仓库 / 供应商 / 费用项目配不上怎么查；库存明细账某 tab 怎么筛；帮我推送金蝶并给推单任务编号；删除金蝶单据；下载列表 / 明细；切账套看看另一个账套；这个金蝶接口什么字段 / 报错怎么排 |
| 能力链 | 读 `operation-matrix.md` 定位 tab → 读 `tab-*.md` / `kingdee-*.md` → 查询走 `api --host saasfcs|fcs|base` → 写操作二次确认 → 回查回传（推单任务编号 / 删除统计 / `fileOssUrl` / 配对改前改后） |
| 已知陷阱 | 默认当前月 + `hideLimit=1` 常为 0 条（数据窗口坑，不是没数据）；组装拆卸全表 0 条且推送走 `pushByRecord`；头程入库 / 标准应收 / 销售出库推送有多个 billType 或菜单项；勾选无推送成功单据时删除被前端拦截不发请求；下载中心用 `authorization` 头（非 `x-access-token`）；`importType` 7 值写错报 `CODE_0001`；WebAPI 业务失败也返回 HTTP 200（看 `Result.ResponseStatus.IsSuccess`） |
| 契约状态 | ✅ 15 份逐 tab 实测契约（配对 5 + 库存明细账 10）+ 6 份基础资料 + 34 分类数据库字典全部包内化；入口码 / 本机路径已泛化 |
| 数据通道 | **唯一**：`yecai_secure_call.py api --host saasfcs|fcs|base`（GET 下拉 `--method GET`）；⛔ 不新建脚本 / token / 凭据 |
| 领域 Skill | `skills/kingdee-compass/` → `SKILL.md` + `references/`（`operation-matrix.md`、`tab-pairing-*.md` ×5、`tab-inventory-*.md` ×10、`kingdee-webapi-contract.md`、`kingdee-webapi-catalog.json`、`kingdee-field-appendix.md`、`kingdee-db-notes.md`、`db-dictionary/`、`kingdee-auth.md`、`kingdee-finance-manual.md`、`kingdee-dev-integration.md`） |
| 承载代表 | `yecai-kingdee-representative`（金砚）—— **`kingdee` 只派他，不得派其他代表；写操作必须二次确认** |

## 四·G、G 全球销售（`gsc-compass` 等四 Skill · 销售数据口径）

**定位**：易仓 ERP「全球销售罗盘 / 平台销售概览 / 销售实时大屏 / 销售日历(即时)」四功能的页面实操接口契约 + 源码口径。与 A/C/D/E/F 五域**完全独立**：它产出的是**销售数据口径**（销售额/销量/订单），不是预估毛利、不是结算利润、不是亚马逊利润。

> **★ 归属判定键（硬判定）**：页面 `#/sales-compass/index`（罗盘）/ `#/sales-compass/platform`（概览）/ `#/data-display/index`（大屏）/ `#/report/sales-calendar-realTime`（日历即时）+ 接口前缀 **`/gsc/api/**`**（`global-sale-compass` / `platform-sale` / `sales-dashboard`）与 **`/scs/api/sale-calendar-{sku,order}-real-time/**`**（日历即时，工程 ec-saas-scs）。**销售日历(即时)=平台SKU 属本域；多平台利润-销售日历=仓库SKU（`/scs/api/sale-calendar-sku/*`）属 C 域，不是本域。**

| 维度 | 内容 |
|---|---|
| 四功能 / 四 Skill | ①全球销售罗盘 `gsc-compass`（`/gsc/api/global-sale-compass/**`，汇总/平台/店铺/区域/趋势）②平台销售概览 `platform-sale-compass`（`/gsc/api/platform-sale/**`，即时订单/店铺排名/国家）③销售实时大屏 `sales-dashboard-compass`（`/gsc/api/sales-dashboard/**`，今日实时 9 接口约 60s 轮询）④销售日历(即时) `sales-calendar-rt-compass`（`/scs/api/sale-calendar-{sku,order}-real-time/**`，平台SKU/订单两 tab） |
| 默认时区/币种 | 罗盘 UTC-8/USD；概览/大屏/日历即时 UTC+8/RMB |
| 核心口径 | 罗盘/概览 `amountpaid_local*to_{currency}_paid`（付款日汇率）；大屏 `product_sales*to_{currency}`；订单销售额含运费、SKU 销售额不含运费；时间按当前运行日动态算（不写死），大屏只查今日 |
| 典型问法 | 全球销售罗盘/概览；今日实时销售大屏、店铺/平台/国家排行、分时趋势；销售日历(即时)、即时平台SKU日历；（用户明确说"导出/下载"时）导出下载 |
| 能力链 | 判四功能之一（功能四先过路由红线）→ 读对应 Skill SKILL.md + references → 组装参数 → 取数 `api --host datacenter --path /gsc/... 或 /scs/...` → 分析 →**（仅用户明确要导出才导、默认只回数据，v1.6.1 闸门）**→ 回传 |
| 下载（★闸门） | **默认只查询不导出**；只有用户明确说「导出/下载/发链接/给我文件」才走导出链，`EXPORT_NOUL≥0.5` 不算。**只给 `fileOssUrl` 链接文本、不下载/不 present/不附文件**；罗盘/概览共用 `GLOBAL_SALE_SALE_CHAR`（任务名"全球销售罗盘-销售额情况"，靠 `consignee_country`/来源页区分）；日历即时 `SALE_CALENDAR_{ORDER,SKU}_REAL_TIME`+ZIP；统一 `uniqueId`→下载中心→当前任务 `fileOssUrl`（有时效） |
| 已知陷阱 | 罗盘/概览下载任务名相同不能凭名字判来源页；大屏无 dateType 只查今日、约 60s 轮询可能有延迟；订单接口 `warehouseSkuUnitSales` 是历史字段名（值为平台SKU op_quantity 汇总），不是仓库SKU口径；`get-last-search-condition` pageKey=`salesRealTimeDashboard` 是前端遗留不据此当大屏 |
| 契约状态 | ✅ 四功能页面实操抓包（07/08/09/10）+ 源码三层交叉（styx/hub/GSC）；下载链实操闭环验证（罗盘/概览） |
| 数据通道 | **唯一**：`yecai_secure_call.py api --host datacenter|base`（已支持，无需新增 host）；⛔ 不新建脚本 / token / 凭据 |
| 承载代表 | `yecai-sales-representative`（销远）—— **`gsc` 只派他；四功能按 Skill 分，不 spawn 子成员；销售日历路由不明先反问** |

### 3.1 D 域七页签 + 下载中心 + 导入账单 + 费项写操作意图识别总表（v1.3.0 新增 / v1.3.1 补导入账单 / v1.3.3 补费项写操作）

> 用途：用户用自然语言提问时**马上分辨问的是哪个业务功能**，避免把结算状态 / 对账状态、汇总 / 明细、店铺 / SKU / 负责人维度互相串台。详细契约见 `skills/settle-compass/references/tab-settlement-*.md`（8 份，每份头部有完整意图识别卡）。
>
> **v1.3.1**：导入账单归**第 6 tab `tab-settlement-report.md` §7**，**不新增第 9 个 tab、不新增专家 / Agent / Skill、不新增路由值**；支撑契约 `bill-import-platform-headers.md` 由 §7 引用。逻辑吸收自另一份账单导入资料，只归纳业务规则，不引入第二套调用脚本 / 凭据文件 / 环境基址。
>
> **v1.3.3**：费用项目映射的**添加费项 / 导入费项 / 配对 / 取消配对**归**第 8 tab `tab-settlement-fee-item-mapping.md` §6**，同样是**不新增第 9 个 tab、不新增专家 / Agent / Skill、不新增路由值**；逻辑吸收自另一版本包的费项契约，只归纳业务规则，统一 `--host datacenter` + `/mpf/api/fee-item/**`。**本包脚本 `upload` 无 `--allow-write` 参数**。

| tab | 归属键（硬判定） | 典型问法 / 关键词 | 易混淆点 | 手册 |
|---|---|---|---|---|
| 1 店铺 | `/mpf/api/user-account/**`；pageKey `settlement_store_*` | 各店铺结算利润 / 结算金额对比、按结算状态看店铺、点店铺看明细、店铺别名 `ALIAS_xxx` | ★ **结算状态 1/2/3 ≠ 第 6 tab 对账状态 0~5**；状态是 UI 真实渲染且进主查询 `settlementStatus`；本 tab **无搜索 / 品类 / 负责人 / skuMap** | `tab-settlement-shop.md` |
| 2 SellerSKU | `/mpf/api/seller-sku-group/**`（**带 `-group`**） | SellerSKU 结算利润、SellerSKU / 仓库SKU / 产品名称搜索、点 SellerSKU 进详情、运营负责人维度 | ★ **实测无「运营一级 / 末级品类」下拉**（与仓库SKU tab 的关键差异）；3 项搜索 + 批量 500；`skuMap` 隐藏控件且本 tab 独有端点；汇总 / 明细 / 下钻详情是 3 套不同请求体 | `tab-settlement-seller-sku.md` |
| 3 仓库SKU | `/mpf/api/warehouse-sku/**` | 仓库SKU / 产品名称搜索、一级 / 末级品类筛选、点产品进详情、费用汇总 / 费用明细下载 | ★ 一级 / 末级品类是**两个独立接口**；本 tab 有 **4 个下载**（其余 tab 多为 2~3 个）；「状态」UI 未渲染但请求体仍在（挂起差异）；`optionType` 编号是接口局部的 | `tab-settlement-warehouse-sku.md` |
| 4 负责人 | `/mpf/api/manager/**` | 按运营负责人看结算利润、点负责人进详情、「设置负责人」 | ★ 汇总 / 明细**双视图严格分开、不要相互影响**；「设置负责人」是**跨系统跳转**（amazon 模块），不是本页写操作；明细下载真实文案是「下载【日期明细】/【负责人明细】」，用户清单里的「导出订单汇总 / 导出订单明细」属第 5 tab | `tab-settlement-manager.md` |
| 5 订单汇总 | `/mpf/api/order-summary/**` | 按订单号 / 流水号查、点订单号看详情、导出订单汇总 / 订单明细、结算状态 | ★ 订单号详情有 **4 个 tab**（结算明细 / 商品明细 / 出库明细 / 结算批次）+ 77 项费项字典，列是动态的；比第 6 tab 多 1 种日期条件；`sortField` 非法列名会直拼 SQL 报错 | `tab-settlement-order-summary.md` |
| 6 结算报告 | `/mpf/api/report/**` | 平台结算单与 ERP 订单勾稽、对账状态、反对账 / 执行对账 / 删除 / 强制对账成功、按列表 / 账单格式导出、多渠道配送、**导入账单 / 转成易仓账单 / 这是哪个平台的账单 / 金额对不对 / 哪些费项没配置 / 导入结果 / 失败原因** | ★ **对账状态 0~5 ≠ 第 1 tab 结算状态 1/2/3**；两个导出带 `suffix:"ZIP"`，枚举 `SETTLEMENT_REPORT` / `SETTLEMENT_REPORT_BILL`；✅ **「导入账单」已集成（§7）**，是 `/mpf/api/report-import/upload` multipart **写操作**、必须二次确认、`channel=ai` 跳过表头校验且不建档；与 **C 域线下费用导入**（`/mpp/api/custom-fee/**`）严格区分 | `tab-settlement-report.md` §7 + `bill-import-platform-headers.md` |
| 8 费用项目映射 | `/mpf/api/fee-item/**`（二级路径 `fee-item` 唯一） | 平台费用项 / 易仓费用项映射、n:1 配对、收入 / 支出归类、导出平台费项 / 易仓费项；**✅ 写操作：添加费项 / 新建·保存费项 / 导入费项·批量导入·费项导入结果 / 费项配对·批量配对 / 取消配对·恢复未配对** | ★ 与 **C 域「多平台利润-线下费用」**（`/mpp/api/custom-fee/**`，`save-fee-item`、`M_` 开头、30 上限）完全不同，**同名「费用项 / 添加 / 导入」只认网关前缀**；`query-select-list` 的 `optionType` 编号是**各接口局部**的，严禁跨接口套用；`init-fee-item` 已改定时任务，运行时不应主动调；**四块写操作已集成（§6）**，须三道闸 + 二次确认 + 编辑结果 6 项回传，`delete` 可删系统费项且不可恢复 | `tab-settlement-fee-item-mapping.md` §6 |
| 下载中心（跨 7 tab） | `/hub/export/export/executeExport` + `/api/v1/download-center/task` | 结算利润语境下的「导出 / 下载 / 发我 Excel 链接」、按列表 / 账单格式导出、下载日期明细 / 各类明细 / 费用汇总 / 费用明细 | ★ **19 个按钮全部可用**（17 xlsx + 2 zip）；4 个枚举带 `SETTLEMENT_` 前缀（旧手册「hub 未注册、不可用」误判已更正）；「日期明细」与「XX明细」共用 `*_DETAIL` 枚举，靠 `dimension: null` ↔ `"settlementExportMoreDetail"` 区分；导出与下载中心**必须同一登录账号**；`fileOssUrl` 是有时效的签名直链，GET 不要带自定义头 | `tab-settlement-download-center.md` + `export-contract.md` |

**D 域判定口诀**

1. **先认口径**：`/mpf/api/**` + 菜单「结算利润」→ `settle` → **只派陆清源**；出现「预估毛利 / 多平台利润 / `/mpp/api`」→ `profit` → 盈致明。同一句「毛利」分不清时**先问一句**，不默认选一个。
2. **再认维度**：店铺 / SellerSKU / 仓库SKU / 负责人 = 按维度**分组汇总**；订单汇总 = 逐订单行；结算报告 = 账单原始流水 + 对账动作；费用项目映射 = 费项字典配对。
3. **状态别串**：**结算状态 1/2/3（第 1 tab）** 与 **对账状态 0~5（第 6 tab）** 是两套，严禁互用。
4. **汇总 / 明细双视图**：第 1~4 tab 都有，且是**不同端点 / 不同 `pageType` / 不同默认币种 / 不同 `pageKey` / 不同导出 `dimension`**，不是同表换参数。
5. **导出定位**：先按按钮文案查 `export-contract.md` §2 的 19 项映射，别按枚举名猜；提交被拒先核对 `SETTLEMENT_` 前缀。
6. **能力边界**：✅ **导入账单已提供**（第 6 tab §7，写操作、必须二次确认、`channel=ai` 自动导入通道、三层守恒不闭合不导入）；✅ **费用项目映射四块写操作已提供**（第 8 tab §6：添加费项 / 导入费项 / 配对 / 取消配对，写操作、须三道闸 + 二次确认 + 编辑结果 6 项回传、配对前后查 `query-unmatched-count`）；⛔ **仍不提供**：导入账单模板下载端点、导入费项模板下载端点、`upload-platform-fee-item` 文本字段逐项实测、其它 tab 的写操作提交（对账任务 / `saveOrUpdateHideZeroConfig` 隐藏零值写入均未实测提交）——**如实说明，不伪造端点**；手册中标注「待确认 / 挂起」的条目不作运行时结论。
7. **导入账单定位**：出现「导入账单 / 转成易仓账单 / 这是哪个平台的账单 / 金额对不对 / 哪些费项没配置 / 导入结果 / 失败原因」→ **第 6 tab §7**（仍是 `settle` → 陆清源，**不新增路由值、不新增专家**）。**先认写操作**：只读预检（识账 / 转换 / 守恒）可直接做；真正 `upload` 前必须回确认卡等用户明确回复「导入」。与 C 域线下费用导入（`/mpp/api/custom-fee/**`）严格区分，别串到 `profit`。
8. **费项写操作定位**：出现「添加费项 / 新建·保存费项 / 导入费项 / 批量导入费项 / 费项导入结果 / 配对 / 批量配对 / 取消配对 / 恢复未配对」→ **第 8 tab §6**（仍是 `settle` → 陆清源，**不新增路由值、不新增专家**）。**先认归属键** `/mpf/api/fee-item/**`，与 C 域线下费用（`/mpp/api/custom-fee/**`，`save-fee-item`）严格区分，别串到 `profit`；**先认写操作**：只读预检（两个 dropdown 值域 / `query-unmatched-count` / 改前快照）可直接做，真正提交前必须二次确认，提交后按 §6.6 回传 6 项，**不以「保存成功 / 配对成功」当作交付**。⛔ `delete-custom-platform-fee-item` 只对自建 `PTC` 费项使用，绝不删 `PTS*` 存量。

## 三·JEV、二级路由（`sub_route`，v1.6.3 域内功能交给 JEV 决策）

> 一级 `route` 只决定派哪个代表；**域内「具体功能 / tab」从 v1.6.3 起由 JEV 二次决策**（脚本在一级后自动串联第二次请求，输出 `SUB_FEATURE`），代表据此直接读对应契约、不再逐条比对下面的关键词表。二级是**定位提示**，不替代前置判定 / 接口前缀归属 / 销售日历反问红线。
>
> **采信规则**：`SUB_CONFIDENCE≥0.6` 直接采信；`<0.6`（settle 域选项语义接近、常偏低）或 `SUB_STATUS≠OK` → **回退读下方各域关键词表**（settle 读 §3.1、profit 读十功能、gsc 读四功能、kingdee 读 operation-matrix、amzprofit 读分块表）。前置判定命中时用 `jev "原话" --route <域>` 跳过一级只判该域二级。完整契约见 `jev-decision-contract.md` §7。

| 域 | 二级选项（`SUB_FEATURE` 短标签） |
|---|---|
| `stock` | 产品维度 / 仓库维度 / 市场归属 / 品类库龄滞销 |
| `profit` | 店铺 / SellerSKU / 仓库SKU / 运营负责人 / 订单统计 / RMA / 品类分析 / 销售排行榜 / 销售日历(仓库SKU) / 线下费用 |
| `settle` | 店铺 / SellerSKU / 仓库SKU / 负责人 / 订单汇总 / 结算报告 / 费用项目映射 / 下载中心 |
| `amzprofit` | 六维报表 / 交易明细 / 店铺划款 / 商品成本 / 费用分摊 / 公式看板关账 / 导出 |
| `kingdee` | 授权 / 店铺配对 / 产品配对 / 其它配对 / 库存明细账 / 推送 / 删除 / 下载刷新 / WebAPI |
| `gsc` | 全球销售罗盘 / 平台销售概览 / 销售实时大屏 / 销售日历即时 |

## 四、路由判定表（JEV `choice` 的 `criteria` 依据 / 大模型兜底同表）

| 用户问法特征 | `route` | 派给 |
|---|---|---|
| 库存、可售天数、周转、补货、滞销、仓库 / 产品 / 市场归属维度、库存导出 | `stock` | `yecai-stock-representative` |
| 毛利、毛利率、销售额、成本、费用、店铺 / SellerSKU / 运营负责人 / 订单统计 / RMA、品类分析、排行榜、**多平台利润-销售日历（仓库SKU）**、利润导出（**预估毛利口径**） | `profit` | `yecai-profit-representative`；**销售日历须为仓库SKU口径，平台SKU(即时)归 gsc** |
| **结算、结算金额、结算利润、已结算费用、结算单勾稽、平台对账、月度损益 / 月度经营损益、双维度核销、七页签、`dateType`、`profitCostMethod`、`/mpf/api/**`（实际结算口径）；以及 D 域逐 tab 关键词：店铺结算状态 / SellerSKU / 仓库SKU / 一级·末级品类 / 运营负责人 / 订单号详情 4 tab / 反对账·强制对账成功 / 费用项目映射·平台费项·易仓费项·添加费项·导入费项·配对·取消配对 / 结算利润导出·下载·下载中心** | `settle` | `yecai-settle-representative`（陆清源）—— **具体是哪个 tab 按 §3.1 意图识别总表判定** |
| **线下费用、线下费用导入、添加费用、费用项 / 自定义费用项、费用项设置 / 保存费用项 / 新增费用项 / itemList 全量提交 / `save-fee-item`、分摊状态·分摊规则·分摊时间维度、批量导入费用 / 导入模版、店铺维度导入 / 仓库SKU维度导入、费用日志** | `profit` → **mpp·线下费用（第 10 功能）** | `yecai-profit-representative`（先按 `tab-offline-expenses.md` 判归属：只认 `/mpp/api/custom-fee/**`；**以后其它业务的同名「线下费用」靠此前缀区分**） |
| **亚马逊 / Amazon 利润、ASIN / SellerSKU 利润、六维利润报表、交易明细、店铺划款、`costType` 1/2/4/5、`chargeType`、商品成本配置 / 导入、费用分摊、利润公式 / 看板 / 关账、亚马逊利润导出** | `amzprofit` | `yecai-amzprofit-representative`（沈岚）—— 只认 `/ratel/api/**` + `/ratel/export/**`；**同名「费用 / 关账」先靠 `/ratel/api` 前缀与亚马逊语境区分 C/D；`chargeType=settle` 不是结算利润** |
| **金蝶 / 金蝶云星空 / K3Cloud、云星空配对（店铺/产品/仓库/供应商/费用项目）、库存明细账（10 tab）、推送金蝶 / 推单任务编号、删除金蝶单据、金蝶授权、账套切换、`K3_*` 导出、金蝶 WebAPI / 字段 / 数据库表** | `kingdee` | `yecai-kingdee-representative`（金砚）—— 只认 `#/kingdee/**` + `saasfcs` / `fcs` 双域名 + `.common.kdsvc`；**写操作二次确认**；⛔ 金蝶库存明细账 ≠ 库存罗盘、`dataSource=settlement` ≠ 结算利润 |
| **全球销售罗盘 / 全球销售概览 / 平台销售概览 / 销售实时大屏 / 今日实时销售 / 店铺·平台·国家销售排行 / 分时销售趋势 / 销售日历(即时) / 即时平台SKU日历**（销售数据口径） | `gsc` | `yecai-sales-representative`（销远）—— 只认 `#/sales-compass/**`/`#/data-display/index`/`#/report/sales-calendar-realTime` + `/gsc/api/**`/`/scs/api/sale-calendar-*-real-time/**`；⛔ 销售数据 ≠ 利润口径，不派盈致明/陆清源/沈岚 |
| **只说「销售日历」而无 即时/平台SKU/仓库SKU/全球销售 限定** | 先反问 | **先反问用户澄清**：全球销售罗盘-销售日历(即时)[平台SKU，销远] 还是 多平台利润-销售日历[仓库SKU，盈致明]；**严禁猜** |
| 「各店铺毛利**和**库存周转」「滞销 SKU 对**预估毛利**的影响」「库存与利润联动」「把两个业务一起看」 | `both` | **仓立衡 + 盈致明并行**，主理人汇编 |
| 「库存压仓对**结算利润**的影响」「结算金额和库存周转一起看」「库存 × 实际损益」 | `both_settle` | **仓立衡 + 陆清源并行**，主理人汇编 |
| 同时要「预估毛利」与「结算利润」做差异对比 | `settle` + `profit` 并行 | **盈致明 + 陆清源并行**，汇编时必须显式列出两套口径差异、不得互相顶替 |
| 只说「导出 / 下载 / 发我链接」但没说业务 | 由 `state` 上下文让 JEV 判 `route`；`is_export` 仅作执行提示 | 不改变归属 |
| 问 token / 凭据 / 登录态 | Phase 0 主理人直接处理 | **不进 JEV 路由** |

> ✅ **`settle` / `both_settle` / `amzprofit` / `gsc` 由 JEV 原生识别**：`choice` 的 label 集合是**请求级**传入 `criteria` 的（`yecai_secure_call.py` 的 `CRITERIA_ROUTE` 已扩到**八值**，v1.5.0 新增 `kingdee`、v1.6.0 新增 `gsc`），无需模型侧预注册；实测「上个月各店铺结算利润是多少」→ `settle`、「库存压仓对结算利润的影响」→ `both_settle`、「上个月美国站各店铺的亚马逊利润，成本用哪套 costType」→ `amzprofit`（v1.4.0 实测，概率 0.5943 居首）。G 域 `gsc` 与 C 域 `profit` 的「销售额/日历」字面冲突，JEV 可能误判 → 主理人按 Phase 1 的**全球销售前置判定**纠偏（页面级特征命中即判 gsc，泛泛销售额/日历归 profit）。
>
> ⛔ **口径铁律**：`settle` / `both_settle` 只能派陆清源、`amzprofit` 只能派沈岚，**都不得派给盈致明**；`both` 里的「利润」一律指**预估毛利**，不含结算、不含亚马逊。用户只说「毛利」无法区分口径时**先问一句**，不要默认选一个。本域 `chargeType=settle` 不得据此改判 `settle`。

## 五、跨业务联动（`both` / `both_settle` / `profit`+`settle`）的汇编规则

1. 两个（或三个）代表**各自独立出结论**，主理人不得代写、不得让代表互相直连。
2. 口径差异必须显式列出（尤其 A 的 `dayType` vs C 的 `timeCondition` vs D 的 `dateType`、`AUD` 可用性、时间范围是否一致、**预估毛利 vs 结算利润**）。
3. `both_settle` 额外要点明：**库存侧货值按成本计价、结算侧按平台实际打款计价**，两者不可直接相减得出「库存损耗」。
4. `profit` + `settle` 并行时，**必须并列给出两套利润数字并注明各自口径**，不得取平均、不得互相顶替。
5. 结论互斥时**并列呈现并标注各自依据**，不擅自取舍；给出「换同一时间口径复核」的下一步。
6. 交付物仍按「数据结果 + 建议 + 行动路径 +（按需）下载链接」组织，额外加一节「联动结论」。

## 六、零交叉声明（主理人必须守住）

| 维度 | A 库存罗盘 | C 多平台利润 | D 结算利润 | E 亚马逊利润 |
|---|---|---|---|---|
| 命名空间 / Skill | `gic-*` / `gic-compass` | `mpprofit-*` / `mpprofit-compass` | `settle-*` / `settle-compass` | `amzprofit-*` / `amzprofit-compass` |
| 网关前缀 | `/gic/api/` | `/mpp/api/`、`/scs/api/` | **`/mpf/api/`**（查询）+ `/hub/export/export/`（导出） | **`/ratel/api/`**（业务）+ `/ratel/export/`（导出） |
| 核心口径 | `dayType` 可售天数 | `timeCondition`、`viewType` / `dimension` | `dateType`、`currencyCode`、`profitCostMethod`（服务端注入） | 六开关：期间 / 币种 / `chargeType` / `costType` / 维度 / 公式 |
| 利润含义 | 不涉及 | **预估毛利** | **结算利润** | **亚马逊单平台深度利润** |
| 导出枚举 | GIC 枚举 | `MppExportTypeEnum`（15 项）+ scs 6 项 | mpf **15 项全部实测可用**（`*_GROUP` / `*_DETAIL` / `MANAGER` / `ORDER_SUMMARY` / **4 个 `SETTLEMENT_*`**），对应 7 tab 共 19 个按钮；**不得套用 C 域同名枚举**，文件名前缀 `结算利润_` / `结算报告_` vs `多平台利润_` | **22 类** `exportType`（ratel 独立服务 `command.url:true` 直链）；**不得套用 C/D 枚举** |
| AUD | **不可用** | **合法** | 合计传 `RMB` 折算 | 币种 `ORIGINAL`/`rmb`/`usd`，换算小写、原币大写 |
| 缺时间条件 | 按各自契约 | mpp 静默放宽 / scs 9999 | **静默返回 0 条**（HTTP 200） | `chargeType` 不问清 = 埋雷（两口径数不同） |
| 认证失效 | 401 | 401 / `9999 token过期` | **HTTP 200 + `9999` + 中文「登录失效」** | 沿用总团 token 门禁（401→退回门禁） |

**凭据通道统一（全团一个 token 文件）不等于业务口径可以共用**；任何跨业务套用参数校验、枚举、导出行为都是错误。**尤其 C 预估毛利 / D 结算利润 / E 亚马逊利润是三套利润数，同一句「毛利」必须写明口径，严禁互相顶替。** E 域 `chargeType=settle` 是亚马逊内部开关，与 D 域结算利润无关。

**F 域（金蝶云星空）零交叉补充**：命名空间 `kingdee-*` / Skill `kingdee-compass`；域名仅 `saasfcs.eccang.com` + `fcs.eccang.com` + `base-api` 下载中心；只认 `#/kingdee/**` 页面与 `.common.kdsvc` WebAPI；导出枚举 `FCS_*` / `K3_*`（与 gic/mpprofit/settle/ratel 完全不同，不得互套）；金蝶「库存明细账」≠ A 域库存罗盘；金蝶行 `dataSource=settlement` ≠ D 域结算利润；金蝶写操作（推送 / 删除 / 配对 / 取消配对 / 自动配对 / 导入 / 刷新）必须二次确认。

**G 域（全球销售）零交叉补充**：命名空间 `gsc-*` / `platform-sale-*` / `sales-dashboard-*` / `sales-calendar-rt-*`，四个 Skill；域名 `datacenter.eccang.com`（`/gsc/api/**` + `/hub/api/**`）+ `base-api` 下载中心（复用既有 host，无新增）；页面 `#/sales-compass/**` / `#/data-display/index` / `#/report/sales-calendar-realTime`。核心口径：罗盘/概览 `amountpaid_local*to_{currency}_paid`、大屏 `product_sales*to_{currency}`，**是销售数据、不是利润**（C 预估毛利 / D 结算利润 / E 亚马逊利润三套利润数都不相同）。导出枚举：罗盘/概览共用 `GLOBAL_SALE_SALE_CHAR`（任务名"全球销售罗盘-销售额情况"，靠 `consignee_country`/来源页区分）、日历即时 `SALE_CALENDAR_{ORDER,SKU}_REAL_TIME` + ZIP，与 gic/mpprofit/settle/ratel/kingdee 全部不同。时间：罗盘/概览按当前运行日动态算（不写死）、大屏只查今日约 60s 轮询、日历即时 `timeType=payTime` 明确起止。**★销售日历(即时)=平台SKU(product_sku) 属 G 域，多平台利润-销售日历=仓库SKU(warehouse_sku) 属 C 域；只说「销售日历」且无即时/平台SKU/仓库SKU/全球销售限定 → 先反问用户澄清，严禁猜。** 订单接口字段 `warehouseSkuUnitSales` 是历史命名（值为平台SKU op_quantity 汇总），不是仓库SKU口径。


## 七、一级路由场景明细表（196 条，v1.6.7 场景细化）
> **用途**：把八值一级 `route` 下的用户问法**逐功能列细列全**，供主理人 L3 兜底定位、代表快速找契约、以及全场景测试集逐条对齐。**八值不变**（`stock`/`profit`/`settle`/`amzprofit`/`kingdee`/`gsc`/`both`/`both_settle`）+ 反问 `CLARIFY` + 多域冲突 `MULTI`。本表只做**场景→路由**映射，不改写各域业务口径；业务细节以各域 Skill / references 为准。
> **判定链**：L1 脚本确定性前置判定（本表多数场景带域强特征词，毫秒级命中）→ L2 JEV 决策模型（L1 未命中的泛化问法）→ L3 大模型兜底（低分值 / 多域冲突 / 反问）。改关键词须同步脚本 `_PRECHECK_*` 与 `capability-map §四`（八值硬编码红线）。**导出闸门**：下表标「导出」的场景仅表示归属，默认只查询；只有用户原话明确说导出/下载/发链接才执行，且只给 `fileOssUrl` 文本。

### A 库存罗盘（stock）· 20 条
> /gic/api · dayType 7/14/30/90d · 产品/仓库/市场归属/品类下钻

| # | 用户问法场景 | 一级 route | 建议二级功能 | 归属键 / 契约提示 |
|---|---|---|---|---|
| 1 | 帮我分析近30天各产品的库存可售天数和周转情况 | `stock` | 产品维度库存诊断 | /gic/api 产品页 dayType |
| 2 | 按仓库看哪些SKU库龄超过90天滞销 | `stock` | 仓库维度库存诊断 | /gic/api 仓库页 |
| 3 | 各市场归属的库存分布和可售天数，看下市场归属设置 | `stock` | 市场归属维度 | /gic/api 市场归属 |
| 4 | 按品类下钻找出可售天数异常超过12个月的SKU | `stock` | 品类与库龄滞销分析 | /gic/api 品类下钻 |
| 5 | 产品页某SKU的可售天数和补货建议 | `stock` | 产品维度库存诊断 | 产品维度 |
| 6 | 仓库页看周转天数超标的SKU | `stock` | 仓库维度库存诊断 | 仓库维度 |
| 7 | 7天可售天数口径下的库存分布 | `stock` | 产品维度库存诊断 | dayType=7 |
| 8 | 14天可售天数口径的库存周转 | `stock` | 产品维度库存诊断 | dayType=14 |
| 9 | 30天可售天数看库龄结构 | `stock` | 品类与库龄滞销分析 | dayType=30 |
| 10 | 90天可售天数找长期滞销品 | `stock` | 品类与库龄滞销分析 | dayType=90 |
| 11 | 市场归属维度看各站点库存占比 | `stock` | 市场归属维度 | 市场归属 |
| 12 | 市场归属设置怎么改，会影响库存可售天数吗 | `stock` | 市场归属维度 | 市场归属设置(写) |
| 13 | 按品类库龄分析哪些货压仓 | `stock` | 品类与库龄滞销分析 | 品类+库龄 |
| 14 | 库存周转率低的仓库有哪些 | `stock` | 仓库维度库存诊断 | 周转 |
| 15 | 某产品的补货数量怎么算 | `stock` | 产品维度库存诊断 | 补货 |
| 16 | 可售天数超过12个月的SKU清单 | `stock` | 品类与库龄滞销分析 | 库龄>12月 |
| 17 | 按仓库和SKU看库存明细 | `stock` | 仓库维度库存诊断 | 仓库页 |
| 18 | 库存数据按市场归属拆分 | `stock` | 市场归属维度 | 市场归属 |
| 19 | 哪些SKU需要紧急补货 | `stock` | 产品维度库存诊断 | 补货 |
| 20 | 库龄超过180天的滞销库存 | `stock` | 品类与库龄滞销分析 | 库龄 |

### C 多平台利润（profit）· 35 条
> /mpp/api + /scs/api · 10 大功能（9 报表 + 线下费用）

| # | 用户问法场景 | 一级 route | 建议二级功能 | 归属键 / 契约提示 |
|---|---|---|---|---|
| 21 | 多平台利润店铺tab看毛利收入支出三卡 | `profit` | 店铺tab | /mpp/api 店铺概览 |
| 22 | 多平台利润店铺维度按平台店铺仓库看毛利 | `profit` | 店铺tab | 店铺概览 |
| 23 | 多平台利润SellerSKU维度的销量销售额成本费用预估毛利 | `profit` | SellerSKU tab | SellerSKU |
| 24 | 多平台利润SellerSKU看毛利率 | `profit` | SellerSKU tab | SellerSKU |
| 25 | 多平台利润仓库SKU含普通品和非普通品视图 | `profit` | 仓库SKU tab | 仓库SKU 视图开关 |
| 26 | 多平台利润仓库SKU维度的毛利利润分析 | `profit` | 仓库SKU tab | 仓库SKU |
| 27 | 多平台利润运营负责人维度利润表现 | `profit` | 运营负责人tab | 负责人 |
| 28 | 多平台利润按负责人看毛利 | `profit` | 运营负责人tab | 负责人 |
| 29 | 多平台利润订单统计看订单列表和单笔订单明细 | `profit` | 订单统计tab | 订单统计 |
| 30 | 多平台利润订单统计里按订单号查明细 | `profit` | 订单统计tab | 订单统计 |
| 31 | 多平台利润RMA退款重发退件 | `profit` | RMA tab | RMA 三子tab |
| 32 | 多平台利润RMA公共状态下拉筛选 | `profit` | RMA tab | RMA |
| 33 | 多平台利润品类分析看品类销售表现 | `profit` | 品类分析 | /scs/api 品类分析 |
| 34 | 多平台利润品类分析所有页总计和queryTotal互校 | `profit` | 品类分析 | 品类分析 |
| 35 | 多平台利润销售排行榜店铺人员产品三个tab | `profit` | 销售排行榜 | 排行榜三tab |
| 36 | 多平台利润销售排行榜按人员维度 | `profit` | 销售排行榜 | 排行榜 |
| 37 | 多平台利润-销售日历按仓库SKU看 | `profit` | 销售日历仓库SKU口径 | /scs 销售日历 仓库SKU |
| 38 | 多平台利润销售日历的订单tab | `profit` | 销售日历仓库SKU口径 | 销售日历-订单 |
| 39 | 多平台利润线下费用导入费用项设置和批量导入 | `profit` | 线下费用功能 | /mpp/api/custom-fee |
| 40 | 多平台利润线下费用按店铺维度导入 | `profit` | 线下费用功能 | custom-fee user_account |
| 41 | 多平台利润线下费用按仓库SKU维度导入 | `profit` | 线下费用功能 | custom-fee warehouse_sku |
| 42 | 多平台利润线下费用添加费用项保存itemList | `profit` | 线下费用功能 | save-fee-item |
| 43 | 多平台利润线下费用分摊规则和分摊状态 | `profit` | 线下费用功能 | 分摊 |
| 44 | 多平台利润线下费用批量导入模版下载 | `profit` | 线下费用功能 | 导入模版 |
| 45 | 多平台利润导出店铺报表 | `profit` | 店铺tab | executeExport 店铺 |
| 46 | 多平台利润导出SellerSKU明细 | `profit` | SellerSKU tab | executeExport |
| 47 | 多平台利润导出订单统计 | `profit` | 订单统计tab | executeExport |
| 48 | 多平台利润销售排行榜导出 | `profit` | 销售排行榜 | scs 导出 |
| 49 | 多平台利润品类分析导出 | `profit` | 品类分析 | mfc 导出 |
| 50 | 多平台利润仓库SKU费用明细 | `profit` | 仓库SKU tab | 仓库SKU |
| 51 | 多平台利润按店铺看销售额 | `profit` | 店铺tab | 店铺概览 |
| 52 | 多平台利润SellerSKU的客单价和毛利 | `profit` | SellerSKU tab | SellerSKU |
| 53 | 多平台利润运营负责人毛利率排名 | `profit` | 运营负责人tab | 负责人 |
| 54 | 多平台利润订单统计的订单量趋势 | `profit` | 订单统计tab | 订单统计 |
| 55 | 多平台利润RMA退款金额统计 | `profit` | RMA tab | RMA |

### D 结算利润（settle）· 30 条
> /mpf/api · 七页签 + 下载中心 + 导入账单 + 费项写操作

| # | 用户问法场景 | 一级 route | 建议二级功能 | 归属键 / 契约提示 |
|---|---|---|---|---|
| 56 | 结算利润店铺tab按结算状态看店铺 | `settle` | 结算店铺tab | /mpf/api 店铺 |
| 57 | 结算利润店铺的结算金额和明细 | `settle` | 结算店铺tab | user-account |
| 58 | 结算利润SellerSKU的结算金额 | `settle` | 结算SellerSKU tab | /mpf/api/seller-sku-group |
| 59 | 结算利润SellerSKU按产品名称搜索 | `settle` | 结算SellerSKU tab | seller-sku-group |
| 60 | 结算利润仓库SKU按品类筛选看费用汇总明细 | `settle` | 结算仓库SKU tab | warehouse-sku |
| 61 | 结算利润仓库SKU一级末级品类筛选 | `settle` | 结算仓库SKU tab | 品类两接口 |
| 62 | 结算利润负责人tab设置负责人 | `settle` | 结算负责人tab | manager |
| 63 | 结算利润按运营负责人看结算利润 | `settle` | 结算负责人tab | manager |
| 64 | 结算利润订单汇总按订单号看详情4个tab | `settle` | 订单汇总tab | order-summary |
| 65 | 结算利润订单汇总按流水号查 | `settle` | 订单汇总tab | order-summary |
| 66 | 结算利润结算报告平台对账 | `settle` | 结算报告tab | report 对账状态 |
| 67 | 结算利润结算报告导入账单 | `settle` | 结算报告tab | report-import 写操作 |
| 68 | 结算利润结算报告反对账强制对账成功 | `settle` | 结算报告tab | report |
| 69 | 结算利润费用项目映射费项配对和添加费项 | `settle` | 费用项目映射tab | fee-item 写操作 |
| 70 | 结算利润费用项目映射批量导入费项 | `settle` | 费用项目映射tab | fee-item |
| 71 | 结算利润费用项目映射取消配对恢复未配对 | `settle` | 费用项目映射tab | fee-item |
| 72 | 结算利润导出下载中心发Excel链接 | `settle` | 下载中心 | executeExport 下载中心 |
| 73 | 结算利润结算报告按账单格式导出 | `settle` | 下载中心 | SETTLEMENT_REPORT_BILL |
| 74 | 结算利润下载日期明细 | `settle` | 下载中心 | *_DETAIL |
| 75 | 结算利润的结算金额汇总 | `settle` | 结算店铺tab | 结算金额 |
| 76 | 月度损益和月度经营损益 | `settle` | 结算报告tab | 月度损益 |
| 77 | 平台对账状态查询 | `settle` | 结算报告tab | 对账状态0~5 |
| 78 | dateType按天按月的结算利润 | `settle` | 结算报告tab | dateType |
| 79 | profitCostMethod计价方式下的结算利润 | `settle` | 结算报告tab | 服务端注入 |
| 80 | 结算利润订单号详情结算明细商品明细出库明细 | `settle` | 订单汇总tab | 详情4tab |
| 81 | 结算利润对账状态0到5是什么意思 | `settle` | 结算报告tab | 对账状态 |
| 82 | 结算利润SellerSKU点进详情 | `settle` | 结算SellerSKU tab | skuMap 独有 |
| 83 | 结算利润店铺别名ALIAS | `settle` | 结算店铺tab | ALIAS_xxx |
| 84 | 结算利润费用项目映射平台费项易仓费项 | `settle` | 费用项目映射tab | fee-item |
| 85 | 结算利润仓库SKU费用汇总下载 | `settle` | 下载中心 | 费用汇总下载 |

### E 亚马逊利润（amzprofit）· 25 条
> /ratel/api · 六维报表 + 交易明细 + 划款 + 成本 + 分摊 + 看板 + 导出

| # | 用户问法场景 | 一级 route | 建议二级功能 | 归属键 / 契约提示 |
|---|---|---|---|---|
| 86 | 亚马逊六维利润报表按ASIN看 | `amzprofit` | 六维报表 | /ratel/api ASIN |
| 87 | 亚马逊六维报表按店铺看 | `amzprofit` | 六维报表 | 店铺维度 |
| 88 | 亚马逊六维报表按SellerSKU看 | `amzprofit` | 六维报表 | SellerSKU维度 |
| 89 | 亚马逊六维报表按仓库SKU看 | `amzprofit` | 六维报表 | 仓库SKU维度 |
| 90 | 亚马逊六维报表按运营负责人看 | `amzprofit` | 六维报表 | 负责人维度 |
| 91 | 亚马逊六维报表按订单汇总看 | `amzprofit` | 六维报表 | 订单汇总维度 |
| 92 | 亚马逊交易明细 | `amzprofit` | 交易明细 | /ratel 交易明细 |
| 93 | 亚马逊交易明细costType必填 | `amzprofit` | 交易明细 | ORIGINAL静默切USD |
| 94 | 亚马逊店铺划款 | `amzprofit` | 店铺划款 | 店铺划款 |
| 95 | 亚马逊商品成本costType配置 | `amzprofit` | 商品成本 | costType 1/2/4/5 |
| 96 | 亚马逊商品成本costType 1商品成本配置 | `amzprofit` | 商品成本 | costType=1 |
| 97 | 亚马逊商品成本导入 | `amzprofit` | 商品成本 | upload 写操作 |
| 98 | 亚马逊刷新历史订单成本 | `amzprofit` | 商品成本 | refreshHistoryOrderCost |
| 99 | 亚马逊线下费用分摊 | `amzprofit` | 费用分摊 | 费用分摊 |
| 100 | 亚马逊线下费用分摊规则 | `amzprofit` | 费用分摊 | 分摊规则 |
| 101 | 亚马逊利润公式口径看板关账 | `amzprofit` | 公式看板关账 | 公式/看板 |
| 102 | 亚马逊本月关账没有 | `amzprofit` | 公式看板关账 | 关账 |
| 103 | 亚马逊自定义公式看板 | `amzprofit` | 公式看板关账 | 自定义公式 |
| 104 | 亚马逊导出六维报表 | `amzprofit` | 导出 | /ratel/export 直链 |
| 105 | 亚马逊导出22类报表 | `amzprofit` | 导出 | 22类 exportType |
| 106 | 亚马逊ASIN维度的亏损SKU | `amzprofit` | 六维报表 | ASIN |
| 107 | 亚马逊ORIGINAL币种切USD问题 | `amzprofit` | 交易明细 | 币种陷阱 |
| 108 | 亚马逊costType 4 ERP先进先出 | `amzprofit` | 商品成本 | costType=4 |

### F 金蝶云星空（kingdee）· 40 条
> saasfcs/fcs 双域名 · 授权 + 配对 + 库存明细账10tab + 推送/删除/下载 + WebAPI

| # | 用户问法场景 | 一级 route | 建议二级功能 | 归属键 / 契约提示 |
|---|---|---|---|---|
| 109 | 金蝶授权管理授权失败排查 | `kingdee` | 授权 | authorization-management |
| 110 | 金蝶授权私有云授权失败 | `kingdee` | 授权 | 授权失败 |
| 111 | 云星空店铺配对店铺与客户配对 | `kingdee` | 店铺配对 | matchK3Store |
| 112 | 云星空店铺配对结算组织 | `kingdee` | 店铺配对 | matchK3OrgStore |
| 113 | 云星空店铺配对退货仓 | `kingdee` | 店铺配对 | matchK3WarehouseStore |
| 114 | 云星空店铺配对取消配对 | `kingdee` | 店铺配对 | cancelMatchK3Store |
| 115 | 云星空产品配对金蝶物料配对 | `kingdee` | 产品配对 | matchK3Product |
| 116 | 云星空产品配对取消配对 | `kingdee` | 产品配对 | cancelMatchK3Product |
| 117 | 云星空仓库配对 | `kingdee` | 其他基础资料配对 | WAREHOUSE_STORE |
| 118 | 云星空供应商配对 | `kingdee` | 其他基础资料配对 | 供应商 |
| 119 | 云星空费用项目配对 | `kingdee` | 其他基础资料配对 | 费用项目 |
| 120 | 金蝶库存明细账十个tab出入库 | `kingdee` | 库存明细账 | inventory-detail 10tab |
| 121 | 金蝶库存明细账采购入库tab | `kingdee` | 库存明细账 | 采购入库 |
| 122 | 金蝶库存明细账销售出库tab | `kingdee` | 库存明细账 | 销售出库 |
| 123 | 金蝶库存明细账销售退货tab | `kingdee` | 库存明细账 | 销售退货 dateType=4 |
| 124 | 金蝶库存明细账头程出库tab | `kingdee` | 库存明细账 | 头程出库 |
| 125 | 金蝶库存明细账头程入库tab | `kingdee` | 库存明细账 | 头程入库 pushByRecord |
| 126 | 金蝶库存明细账其他出库tab | `kingdee` | 库存明细账 | 其他出库 |
| 127 | 金蝶库存明细账其他入库tab | `kingdee` | 库存明细账 | 其他入库 |
| 128 | 金蝶库存明细账组装拆卸tab | `kingdee` | 库存明细账 | 组装拆卸 |
| 129 | 金蝶库存明细账标准应收tab | `kingdee` | 库存明细账 | 标准应收 dateType=3 |
| 130 | 金蝶库存明细账费用应收tab | `kingdee` | 库存明细账 | 费用应收 |
| 131 | 推送金蝶看推单任务编号billType | `kingdee` | 推送金蝶 | push billType |
| 132 | 推送金蝶头程入库的billType | `kingdee` | 推送金蝶 | billType |
| 133 | 推送金蝶组装拆卸pushByRecord | `kingdee` | 推送金蝶 | pushByRecord |
| 134 | 删除金蝶单据 | `kingdee` | 删除单据 | 删除统计 |
| 135 | 删除金蝶单据统计 | `kingdee` | 删除单据 | DeleteCondition |
| 136 | 下载刷新金蝶业务资料 | `kingdee` | 下载刷新账套 | fcsExport |
| 137 | 金蝶账套切换accountSetId | `kingdee` | 下载刷新账套 | accountSetId |
| 138 | 金蝶WebAPI字段附录 | `kingdee` | WebAPI与数据库 | 字段附录1217字段 |
| 139 | 金蝶WebAPI登录错误码 | `kingdee` | WebAPI与数据库 | LoginResultType |
| 140 | 金蝶数据库表结构查询 | `kingdee` | WebAPI与数据库 | kingdee-db-schema |
| 141 | 金蝶K3Cloud ExecuteBillQuery | `kingdee` | WebAPI与数据库 | .common.kdsvc |
| 142 | 金蝶K3_导出枚举 | `kingdee` | 下载刷新账套 | K3_* exportTypes |
| 143 | 金蝶XSC单据是什么 | `kingdee` | WebAPI与数据库 | XSC/XST |
| 144 | 金蝶CCR推送单据 | `kingdee` | 推送金蝶 | CCR |
| 145 | 金蝶标准应收怎么推送 | `kingdee` | 推送金蝶 | 标准应收 push |
| 146 | 金蝶批量导入配对模板 | `kingdee` | 其他基础资料配对 | importType |
| 147 | 金蝶物料配对导入异常明细 | `kingdee` | 产品配对 | queryImportInfo |

### G 全球销售（gsc）· 20 条
> /gsc/api + /scs 日历即时 · 罗盘/概览/大屏/日历四功能

| # | 用户问法场景 | 一级 route | 建议二级功能 | 归属键 / 契约提示 |
|---|---|---|---|---|
| 148 | 全球销售罗盘销售额销量订单汇总 | `gsc` | 全球销售罗盘 | /gsc/api/global-sale-compass |
| 149 | 全球销售罗盘平台店铺区域贡献 | `gsc` | 全球销售罗盘 | 平台/店铺/区域 |
| 150 | 全球销售罗盘销售趋势 | `gsc` | 全球销售罗盘 | 趋势 |
| 151 | 全球销售概览按国家看销售额 | `gsc` | 全球销售罗盘 | 时区UTC-8 |
| 152 | 全球销售罗盘导出销售额情况 | `gsc` | 全球销售罗盘 | GLOBAL_SALE_SALE_CHAR |
| 153 | 平台销售概览即时订单发货 | `gsc` | 平台销售概览 | /gsc/api/platform-sale |
| 154 | 平台销售概览店铺排名 | `gsc` | 平台销售概览 | 店铺排名 |
| 155 | 平台销售概览国家维度 | `gsc` | 平台销售概览 | 国家维度 |
| 156 | 平台销售概览导出 | `gsc` | 平台销售概览 | GLOBAL_SALE_SALE_CHAR |
| 157 | 销售实时大屏今日实时 | `gsc` | 销售实时大屏 | /gsc/api/sales-dashboard 今日 |
| 158 | 销售实时大屏店铺平台国家排行 | `gsc` | 销售实时大屏 | 排行 |
| 159 | 销售实时大屏分时趋势 | `gsc` | 销售实时大屏 | 分时 |
| 160 | 今日实时销售大屏 | `gsc` | 销售实时大屏 | 60s轮询 |
| 161 | 销售日历(即时)平台SKU | `gsc` | 销售日历即时 | /scs sale-calendar-sku-real-time |
| 162 | 销售日历(即时)订单tab | `gsc` | 销售日历即时 | sale-calendar-order-real-time |
| 163 | 即时平台SKU日历数据 | `gsc` | 销售日历即时 | product_sku |
| 164 | 销售日历(即时)导出 | `gsc` | 销售日历即时 | SALE_CALENDAR_*_REAL_TIME |
| 165 | 全球销售罗盘按平台看贡献 | `gsc` | 全球销售罗盘 | 平台贡献 |
| 166 | 平台销售概览即时订单量 | `gsc` | 平台销售概览 | 即时订单 |
| 167 | 销售实时大屏今日订单额 | `gsc` | 销售实时大屏 | product_sales |

### 跨业务联动（both / both_settle）· 10 条
> 库存×预估毛利 / 库存×结算利润

| # | 用户问法场景 | 一级 route | 建议二级功能 | 归属键 / 契约提示 |
|---|---|---|---|---|
| 168 | 库存与预估毛利的联动分析 | `both` | —（联动/反问/多域，代表自定） | 仓立衡+盈致明 |
| 169 | 分析近30天库存与可售天数，同时看预估毛利 | `both` | —（联动/反问/多域，代表自定） | both |
| 170 | 库存和毛利一起看 | `both` | —（联动/反问/多域，代表自定） | both |
| 171 | 库存周转结合预估毛利分析 | `both` | —（联动/反问/多域，代表自定） | both |
| 172 | 库存滞销SKU对预估毛利的影响 | `both` | —（联动/反问/多域，代表自定） | both |
| 173 | 库存压仓对结算利润的影响 | `both_settle` | —（联动/反问/多域，代表自定） | 仓立衡+陆清源 |
| 174 | 结算金额和库存周转一起看 | `both_settle` | —（联动/反问/多域，代表自定） | both_settle |
| 175 | 库存与结算利润联动 | `both_settle` | —（联动/反问/多域，代表自定） | both_settle |
| 176 | 库存可售天数结合结算金额分析 | `both_settle` | —（联动/反问/多域，代表自定） | both_settle |
| 177 | 库存对已结算费用的影响 | `both_settle` | —（联动/反问/多域，代表自定） | both_settle |

### 反问红线（CLARIFY）· 5 条
> 销售日历口径不明先反问

| # | 用户问法场景 | 一级 route | 建议二级功能 | 归属键 / 契约提示 |
|---|---|---|---|---|
| 178 | 帮我看下销售日历 | `CLARIFY` | —（联动/反问/多域，代表自定） | 口径不明先反问 |
| 179 | 我想看销售日历的数据 | `CLARIFY` | —（联动/反问/多域，代表自定） | 平台SKU vs 仓库SKU |
| 180 | 销售日历怎么查 | `CLARIFY` | —（联动/反问/多域，代表自定） | 先反问 |
| 181 | 看下销售日历 | `CLARIFY` | —（联动/反问/多域，代表自定） | 先反问 |
| 182 | 销售日历的数据能给我吗 | `CLARIFY` | —（联动/反问/多域，代表自定） | 先反问 |

### 易混 / 多域冲突 · 11 条
> 单域纠偏 + gsc/profit 冲突走 L3

| # | 用户问法场景 | 一级 route | 建议二级功能 | 归属键 / 契约提示 |
|---|---|---|---|---|
| 183 | chargeType=settle的亚马逊订单利润怎么看 | `amzprofit` | 六维报表 | chargeType内部开关≠结算 |
| 184 | 上个月美国站各店铺的亚马逊六维利润报表，costType用哪套 | `amzprofit` | 六维报表 | 六开关 |
| 185 | 金蝶库存明细账怎么筛选 | `kingdee` | 库存明细账 | ≠A域库存罗盘 |
| 186 | 上个月美国站各店铺的亚马逊利润，成本用哪套costType | `amzprofit` | —（联动/反问/多域，代表自定） | 只认/ratel |
| 187 | chargeType=settle 的订单利润怎么看 | `amzprofit` | —（联动/反问/多域，代表自定） | ≠结算利润 |
| 188 | 金蝶的库存明细账怎么筛选 | `kingdee` | 库存明细账 | ≠A域库存 |
| 189 | 多平台利润-销售日历按仓库SKU，和全球销售即时日历有什么区别 | `MULTI` | —（联动/反问/多域，代表自定） | gsc+profit→L3 |
| 190 | 各店铺预估毛利和销售额对比 | `profit` | —（联动/反问/多域，代表自定） | JEV判profit |
| 191 | 结算利润结算报告tab的月度损益 | `settle` | 结算报告tab | 月度损益属settle |
| 192 | 全球销售罗盘和平台销售概览的区别 | `gsc` | —（联动/反问/多域，代表自定） | 均属gsc |
| 193 | 多平台利润的线下费用是预估毛利吗 | `profit` | 线下费用功能 | custom-fee |
| 194 | 销售实时大屏的数据和利润报表一样吗 | `gsc` | 销售实时大屏 | 销售≠利润口径 |
| 195 | 即时平台SKU销售日历和多平台利润销售日历哪个是仓库SKU | `MULTI` | —（联动/反问/多域，代表自定） | gsc+profit→L3 |
| 196 | 只说销售日历没口径，应该问哪个 | `CLARIFY` | —（联动/反问/多域，代表自定） | 先反问 |

## 八、一级路由场景类别清单（功能点抽象 · 194 类，一级+二级判定词加速决策）
> **用途**：把各域**功能点抽象**成稳定的场景类别（区别于 §七 的「用户问法→路由」逐条测试对齐）。每条同时给出**一级判定词**（决定派谁：八值）与**二级判定词**（决定读哪份契约：`SUB_FEATURE`），供 L1 前置判定、L2 JEV 二次决策、L3 大模型兜底**三处共用同一份词表、加快决策**。八值不变，归属键不变，不改写业务口径。
> **与 §七 的关系**：§七=196 条真实问法（验收基线，测路由准不准）；§八=约 190 个功能点类别（决策词表，答「这类问题该派谁、读哪份契约」）。两者互补，不互相替代。
> **红线**：本表判定词是脚本 `_PRECHECK_*` / JEV `criteria` 的**同步依据**；今日仅落文档、**未改脚本、未升版本**。若日后要把词落进脚本，须同步 `_PRECHECK_*` + `CRITERIA_ROUTE`（八值硬编码）并重走改包升版流程。**导出闸门不变**：标「(写-需闸门)」的场景默认只查询，用户原话明确「导出/下载/发链接」才执行，且只给 `fileOssUrl` 文本。

### A 库存罗盘（stock）
> `/gic/api/**` · dayType 7/14/30/90d · 产品/仓库/市场归属/品类

| ID | 标准场景名 | 一级route | 一级判定词 | 二级功能(sub_route) | 二级判定词 | 示例问法 |
|---|---|---|---|---|---|---|
| SC-STK-001 | 产品维度可售天数查询 | `stock` | 可售天数,库存周转,产品库存 | 产品维度 | dayType,7/14/30/90天,产品页 | 各产品近30天可售天数 |
| SC-STK-002 | 产品维度库存明细下钻 | `stock` | 库存明细,看SKU库存 | 产品维度 | 产品页,SKU明细,下钻 | 点产品看SKU库存明细 |
| SC-STK-003 | 仓库维度库存分布 | `stock` | 仓库库存,各仓库,分仓 | 仓库维度 | 仓库页,仓库维度 | 按仓库看库存分布 |
| SC-STK-004 | 仓库维度周转异常 | `stock` | 周转天数,周转异常,周转超标 | 仓库维度 | 周转,仓库SKU | 仓库里周转超标的SKU |
| SC-STK-005 | 市场归属库存占比 | `stock` | 市场归属,库存占比,市场分布 | 市场归属 | 占比,市场 | 各市场归属库存占比 |
| SC-STK-006 | 市场归属设置变更(写) | `stock` | 设置市场归属,改市场归属 | 市场归属 | 设置,调整,保存 | 把某产品市场归属改成美国站 |
| SC-STK-007 | 市场归属可售天数对比 | `stock` | 市场归属,可售天数 | 市场归属 | 市场,周转,对比 | 各市场可售天数对比 |
| SC-STK-008 | 品类库龄滞销识别 | `stock` | 滞销,库龄,超12个月 | 品类库龄滞销 | 品类下钻,库龄,12个月 | 按品类找库龄超12个月SKU |
| SC-STK-009 | 品类下钻分析 | `stock` | 品类下钻,按品类 | 品类库龄滞销 | 品类,下钻,异常 | 按品类下钻看库存异常 |
| SC-STK-010 | 品类库存结构 | `stock` | 品类库存,库存结构 | 品类库龄滞销 | 结构,品类分布 | 库存按品类结构 |
| SC-STK-011 | 可售天数口径切换 | `stock` | dayType,可售天数口径 | 产品维度 | 7天,14天,30天,90天,口径 | 7天口径的可售天数 |
| SC-STK-012 | 库存异常识别 | `stock` | 库存异常,异常SKU | 产品维度 | 异常识别,预警 | 哪些SKU库存异常 |
| SC-STK-013 | 补货建议计算 | `stock` | 补货,补货数量,补货建议 | 产品维度 | 补货量,建议 | 这个SKU要补多少货 |
| SC-STK-014 | 库存诊断与行动路径 | `stock` | 库存诊断,库存分析 | 产品维度 | 建议,行动路径 | 帮我诊断库存给建议 |
| SC-STK-015 | 仓库库龄滞销 | `stock` | 库龄,滞销,仓库 | 仓库维度 | 库龄,90天,仓库 | 仓库里库龄超90天的 |
| SC-STK-016 | 滞销SKU清单 | `stock` | 滞销清单,滞销SKU | 品类库龄滞销 | 清单,明细 | 列出滞销SKU清单 |
| SC-STK-017 | 库存与市场归属交叉 | `stock` | 市场归属,库存交叉 | 市场归属 | 交叉,分布 | 市场归属和库存交叉看 |
| SC-STK-018 | 库存导出(写-需闸门) | `stock` | 导出库存,库存下载 | 导出 | executeExport,Excel,链接 | 把库存导出Excel给链接 |
| SC-STK-019 | 市场归属库存导出 | `stock` | 导出市场归属 | 市场归属 | 导出,市场归属 | 导出市场归属库存 |
| SC-STK-020 | 仓库库存导出 | `stock` | 导出仓库库存 | 仓库维度 | 导出,仓库 | 导出各仓库库存 |

### C 多平台利润（profit，预估毛利口径）
> `/mpp/api/**` + `/scs/api/**` · 10 大功能

| ID | 标准场景名 | 一级route | 一级判定词 | 二级功能(sub_route) | 二级判定词 | 示例问法 |
|---|---|---|---|---|---|---|
| SC-PPF-001 | 店铺毛利概览三卡 | `profit` | 店铺毛利,毛利率,总收入总支出 | 店铺 | 概览,三卡,店铺 | 各店铺毛利和总收入概览 |
| SC-PPF-002 | 店铺多维分析 | `profit` | 平台维度,店铺维度,仓库维度 | 店铺 | 平台,店铺,仓库 | 按平台看毛利 |
| SC-PPF-003 | 店铺更多分析动态维度 | `profit` | 更多分析,动态维度 | 店铺 | 动态维度,更多分析 | 店铺更多分析 |
| SC-PPF-004 | 店铺预估毛利 | `profit` | 毛利,预估毛利 | 店铺 | 毛利,毛利率 | 店铺预估毛利多少 |
| SC-PPF-005 | 店铺汇总与明细双视图 | `profit` | 店铺汇总,店铺明细 | 店铺 | 汇总,明细,pageType | 店铺汇总和明细 |
| SC-PPF-006 | SellerSKU利润分析 | `profit` | SellerSKU | SellerSKU | SellerSKU,销量,销售额,成本 | SellerSKU利润 |
| SC-PPF-007 | SellerSKU成本费用构成 | `profit` | SellerSKU成本,SellerSKU费用 | SellerSKU | 成本,费用 | SellerSKU的费用构成 |
| SC-PPF-008 | SellerSKU搜索定位 | `profit` | SellerSKU搜索,产品名称 | SellerSKU | 搜索,SellerSKU | 搜某个SellerSKU |
| SC-PPF-009 | 仓库SKU利润分析 | `profit` | 仓库SKU | 仓库SKU | 仓库SKU,毛利 | 仓库SKU毛利 |
| SC-PPF-010 | 仓库SKU普通非普通品视图 | `profit` | 普通品,非普通品 | 仓库SKU | viewType,视图开关 | 只看普通品仓库SKU |
| SC-PPF-011 | 仓库SKU一级末级品类 | `profit` | 一级品类,末级品类 | 仓库SKU | 品类筛选 | 按一级末级品类看 |
| SC-PPF-012 | 运营负责人利润聚合 | `profit` | 运营负责人,负责人毛利 | 运营负责人 | 负责人,聚合 | 按运营负责人看毛利 |
| SC-PPF-013 | 订单统计列表 | `profit` | 订单统计,订单列表 | 订单统计 | 订单,列表 | 订单统计列表 |
| SC-PPF-014 | 单笔订单明细 | `profit` | 订单detail,订单明细 | 订单统计 | detail,单笔 | 看某笔订单明细 |
| SC-PPF-015 | RMA退款分析 | `profit` | RMA退款,退款 | RMA | 退款,子tab | RMA退款分析 |
| SC-PPF-016 | RMA重发分析 | `profit` | RMA重发,重发 | RMA | 重发,子tab | RMA重发 |
| SC-PPF-017 | RMA退件分析 | `profit` | RMA退件,退件 | RMA | 退件,子tab | RMA退件 |
| SC-PPF-018 | RMA公共状态筛选 | `profit` | RMA状态,公共状态 | RMA | 公共状态,下拉 | 按状态看RMA |
| SC-PPF-019 | 品类分析销售表现 | `profit` | 品类分析,品类销售 | 品类分析 | 品类,scs,queryTotal | 品类销售表现 |
| SC-PPF-020 | 销售排行榜-店铺榜 | `profit` | 排行榜,店铺榜 | 销售排行榜 | 店铺榜,销售排行 | 店铺销售排行榜 |
| SC-PPF-021 | 销售排行榜-人员榜 | `profit` | 排行榜,人员榜 | 销售排行榜 | 人员榜,销售排行 | 人员销售排行榜 |
| SC-PPF-022 | 销售排行榜-产品榜 | `profit` | 排行榜,产品榜 | 销售排行榜 | 产品榜,销售排行 | 产品销售排行榜 |
| SC-PPF-023 | 多平台利润销售日历(仓库SKU) | `profit` | 销售日历,仓库SKU | 销售日历(仓库SKU) | 仓库SKU,日历矩阵,scs | 多平台利润销售日历 |
| SC-PPF-024 | 销售日历订单tab | `profit` | 销售日历订单,订单tab | 销售日历(仓库SKU) | 订单tab,日历 | 销售日历订单tab |
| SC-PPF-025 | 线下费用查询 | `profit` | 线下费用,线下费用导入 | 线下费用 | select-list,query-by-page,custom-fee | 查线下费用 |
| SC-PPF-026 | 线下费用-添加费用 | `profit` | 添加费用,线下费用添加 | 线下费用 | 添加费用,add | 添加一笔线下费用 |
| SC-PPF-027 | 线下费用-费用项设置 | `profit` | 费用项设置,保存费用项 | 线下费用 | save-fee-item,itemList,M_ | 设置自定义费用项 |
| SC-PPF-028 | 线下费用-批量导入(店铺维度) | `profit` | 导入费用,店铺维度导入 | 线下费用 | 导入,user_account,模版 | 按店铺维度导入费用 |
| SC-PPF-029 | 线下费用-批量导入(仓库SKU维度) | `profit` | 仓库SKU维度导入 | 线下费用 | 导入,warehouse_sku | 按仓库SKU导入费用 |
| SC-PPF-030 | 线下费用-导入结果校验 | `profit` | 导入结果,费用日志 | 线下费用 | 导入结果,校验 | 查费用导入结果 |
| SC-PPF-031 | 线下费用分摊状态 | `profit` | 分摊状态,分摊规则,分摊时间维度 | 线下费用 | 分摊状态,分摊维度 | 查分摊状态 |
| SC-PPF-032 | AUD币种核对 | `profit` | AUD,澳元 | 店铺 | currencyCode,AUD | 用AUD看毛利 |
| SC-PPF-033 | mpp报表导出 | `profit` | 导出毛利,多平台利润导出 | 导出 | executeExport,15项枚举 | 导出店铺毛利报表 |
| SC-PPF-034 | scs报表导出 | `profit` | 导出品类,排行榜导出 | 导出 | mfc,6项枚举,suffix | 导出品类分析 |
| SC-PPF-035 | 销售日历导出ZIP | `profit` | 导出销售日历,日历下载 | 销售日历(仓库SKU) | suffix,ZIP | 导出销售日历 |
| SC-PPF-036 | scs下载历史确认真重跑 | `profit` | 下载历史,scs | 导出 | 确认,executeExport,历史 | scs下载历史 |
| SC-PPF-037 | 订单统计导出明细 | `profit` | 导出订单明细 | 订单统计 | 导出,订单 | 导出订单明细 |

### D 结算利润（settle，实际结算口径）
> `/mpf/api/**` · 八 tab + 导入账单 + 费项写操作

| ID | 标准场景名 | 一级route | 一级判定词 | 二级功能(sub_route) | 二级判定词 | 示例问法 |
|---|---|---|---|---|---|---|
| SC-STL-001 | 店铺结算利润 | `settle` | 各店铺结算利润,结算金额 | 店铺 | 店铺,结算状态1/2/3 | 各店铺结算利润 |
| SC-STL-002 | 店铺结算状态筛选 | `settle` | 结算状态,settlementStatus | 店铺 | 1/2/3,状态 | 按结算状态看店铺 |
| SC-STL-003 | 店铺别名识别 | `settle` | 店铺别名,ALIAS | 店铺 | ALIAS_xxx | 这个别名是哪个店铺 |
| SC-STL-004 | 店铺明细下钻 | `settle` | 点店铺看明细,店铺明细 | 店铺 | 明细,下钻 | 点店铺看结算明细 |
| SC-STL-005 | SellerSKU结算利润 | `settle` | SellerSKU结算 | SellerSKU | seller-sku-group,SellerSKU | SellerSKU结算利润 |
| SC-STL-006 | SellerSKU三项搜索 | `settle` | SellerSKU搜索,产品名称 | SellerSKU | 搜索,批量500 | 搜SellerSKU结算数据 |
| SC-STL-007 | SellerSKU详情下钻 | `settle` | SellerSKU详情 | SellerSKU | skuMap,详情 | SellerSKU详情 |
| SC-STL-008 | 仓库SKU结算利润 | `settle` | 仓库SKU结算 | 仓库SKU | warehouse-sku | 仓库SKU结算利润 |
| SC-STL-009 | 仓库SKU品类筛选 | `settle` | 一级品类,末级品类 | 仓库SKU | 品类,两个接口 | 仓库SKU按品类筛 |
| SC-STL-010 | 仓库SKU费用下载 | `settle` | 费用汇总,费用明细下载 | 仓库SKU | 4个下载 | 下载仓库SKU费用明细 |
| SC-STL-011 | 负责人结算利润 | `settle` | 负责人结算利润 | 负责人 | manager,负责人 | 按负责人看结算利润 |
| SC-STL-012 | 负责人汇总明细双视图 | `settle` | 负责人明细,负责人汇总 | 负责人 | pageType,汇总明细 | 负责人汇总和明细 |
| SC-STL-013 | 设置负责人(跨系统) | `settle` | 设置负责人 | 负责人 | amazon模块,跳转 | 给店铺设置负责人 |
| SC-STL-014 | 订单汇总查询 | `settle` | 订单号,流水号 | 订单汇总 | order-summary | 按订单号查结算 |
| SC-STL-015 | 订单详情4tab | `settle` | 订单详情,结算明细 | 订单汇总 | 4个tab,77项费项 | 订单详情四个tab |
| SC-STL-016 | 平台结算单勾稽 | `settle` | 结算单勾稽,ERP订单 | 结算报告 | report,勾稽 | 结算单和ERP订单勾稽 |
| SC-STL-017 | 对账状态筛选 | `settle` | 对账状态 | 结算报告 | 对账状态0~5 | 按对账状态看 |
| SC-STL-018 | 反对账强制对账 | `settle` | 反对账,强制对账成功,执行对账 | 结算报告 | 对账动作,删除 | 强制对账成功 |
| SC-STL-019 | 导入账单 | `settle` | 导入账单,转成易仓账单 | 结算报告 | report-import,upload,channel=ai | 导入平台账单 |
| SC-STL-020 | 账单金额核对 | `settle` | 哪个平台账单,金额对不对 | 结算报告 | 账单,金额 | 这个账单金额对不对 |
| SC-STL-021 | 费项未配置排查 | `settle` | 哪些费项没配置 | 结算报告 | 费项配置 | 哪些费项没配 |
| SC-STL-022 | 费用项目映射查询 | `settle` | 平台费用项,易仓费用项映射 | 费用项目映射 | fee-item,n:1 | 平台费项和易仓费项配对 |
| SC-STL-023 | 费项收入支出归类 | `settle` | 收入归类,支出归类 | 费用项目映射 | 归类 | 费项归到收入还是支出 |
| SC-STL-024 | 添加费项(写) | `settle` | 添加费项,新建费项 | 费用项目映射 | 写操作,二次确认 | 添加一个费用项 |
| SC-STL-025 | 导入费项(写) | `settle` | 导入费项,批量导入费项 | 费用项目映射 | 导入,二次确认 | 批量导入费项 |
| SC-STL-026 | 费项配对(写) | `settle` | 费项配对,批量配对 | 费用项目映射 | 配对,query-unmatched-count | 配对平台费项 |
| SC-STL-027 | 取消配对恢复 | `settle` | 取消配对,恢复未配对 | 费用项目映射 | 取消配对 | 取消费项配对 |
| SC-STL-028 | 结算利润导出 | `settle` | 导出结算利润,结算利润下载 | 下载中心 | SETTLEMENT_枚举,19按钮 | 导出结算利润 |
| SC-STL-029 | 结算报告导出 | `settle` | 导出结算报告,账单格式 | 下载中心 | SETTLEMENT_REPORT | 按账单格式导出 |
| SC-STL-030 | 下载中心取链接 | `settle` | 下载中心,fileOssUrl | 下载中心 | uniqueId,链接 | 从下载中心取链接 |
| SC-STL-031 | 月度损益 | `settle` | 月度损益,月度经营损益 | 店铺 | dateType=month | 这个月结算利润多少 |
| SC-STL-032 | 双维度核销 | `settle` | 店铺SKU核销,双维度 | 店铺 | 核销,店铺SKU | 店铺SKU双维度核对 |
| SC-STL-033 | 计价方式说明 | `settle` | profitCostMethod,计价方式 | 店铺 | 服务端注入 | 当前计价方式是什么 |
| SC-STL-034 | dateType必填校验 | `settle` | dateType,明细失败 | 订单汇总 | day/month,报错被吞 | 明细为什么缺dateType失败 |

### E 亚马逊利润（amzprofit，单平台深度）
> `/ratel/api/**` + `/ratel/export/**` · 六开关

| ID | 标准场景名 | 一级route | 一级判定词 | 二级功能(sub_route) | 二级判定词 | 示例问法 |
|---|---|---|---|---|---|---|
| SC-AMZ-001 | 亚马逊店铺利润 | `amzprofit` | 亚马逊各店铺利润,Amazon利润 | 六维报表 | 店铺,六开关 | 亚马逊各店铺利润 |
| SC-AMZ-002 | 亚马逊SellerSKU利润 | `amzprofit` | 亚马逊SellerSKU | 六维报表 | SellerSKU | 亚马逊SellerSKU利润 |
| SC-AMZ-003 | ASIN利润分析 | `amzprofit` | ASIN利润,ASIN赚多少 | 六维报表 | ASIN | 各ASIN利润 |
| SC-AMZ-004 | 亚马逊仓库SKU利润 | `amzprofit` | 亚马逊仓库SKU | 六维报表 | 仓库SKU | 仓库SKU利润 |
| SC-AMZ-005 | 亚马逊负责人利润 | `amzprofit` | 亚马逊运营负责人 | 六维报表 | 负责人 | 按负责人看亚马逊利润 |
| SC-AMZ-006 | 亚马逊订单汇总 | `amzprofit` | 亚马逊订单汇总 | 六维报表 | 订单汇总 | 亚马逊订单汇总 |
| SC-AMZ-007 | 交易明细查询 | `amzprofit` | 交易明细 | 交易明细 | costType必填 | 查交易明细 |
| SC-AMZ-008 | ORIGINAL静默切USD | `amzprofit` | ORIGINAL,USD | 交易明细 | ORIGINAL,USD | ORIGINAL为什么是USD |
| SC-AMZ-009 | 店铺划款查询 | `amzprofit` | 店铺划款,划款 | 店铺划款 | 划款 | 店铺划款记录 |
| SC-AMZ-010 | 商品成本配置 | `amzprofit` | 商品成本配置 | 商品成本 | costType=1 | 商品成本配置 |
| SC-AMZ-011 | FBA进销存成本 | `amzprofit` | FBA进销存,costType2 | 商品成本 | costType=2 | FBA成本口径 |
| SC-AMZ-012 | ERP先进先出成本 | `amzprofit` | 先进先出,costType4 | 商品成本 | costType=4 | ERP先进先出成本 |
| SC-AMZ-013 | 月末加权成本 | `amzprofit` | 月末加权,costType5 | 商品成本 | costType=5 | 月末加权成本 |
| SC-AMZ-014 | 商品成本导入 | `amzprofit` | 导商品成本,成本导入 | 商品成本 | upload,导入 | 把商品成本导进去 |
| SC-AMZ-015 | 成本刷新限制 | `amzprofit` | 成本没变,refreshHistoryOrderCost | 商品成本 | 刷新,code.0003 | 改成本后报表没变 |
| SC-AMZ-016 | 费用分摊查询 | `amzprofit` | 线下费用分摊 | 费用分摊 | 分摊规则 | 亚马逊费用分摊 |
| SC-AMZ-017 | 分摊状态维度 | `amzprofit` | 分摊状态,分摊时间维度 | 费用分摊 | 分摊状态 | 按分摊维度看 |
| SC-AMZ-018 | 哪些费用吃掉毛利 | `amzprofit` | 费用吃掉毛利,费用项 | 费用分摊 | fee-item-map | 哪些费用吃掉毛利 |
| SC-AMZ-019 | 利润公式-默认 | `amzprofit` | 利润公式,默认公式 | 公式看板关账 | 公式,默认 | 默认利润公式 |
| SC-AMZ-020 | 利润公式-自定义 | `amzprofit` | 自定义公式,重算历史 | 公式看板关账 | 自定义公式 | 自定义公式改了重算吗 |
| SC-AMZ-021 | 利润看板 | `amzprofit` | 利润看板 | 公式看板关账 | 看板,inputOptionsConditionList | 亚马逊利润看板 |
| SC-AMZ-022 | 关账 | `amzprofit` | 关账,本月关账 | 公式看板关账 | 关账,锁数据 | 本月关账了吗 |
| SC-AMZ-023 | 两数不同归因 | `amzprofit` | 为什么两个利润数不同 | 公式看板关账 | 六开关 | 为什么两次数不一样 |
| SC-AMZ-024 | 六开关期间币种 | `amzprofit` | 期间,币种,Asia/Shanghai | 六维报表 | 期间,币种 | 按期间币种看利润 |
| SC-AMZ-025 | chargeType口径 | `amzprofit` | chargeType,ord,settle | 六维报表 | chargeType | 下单口径还是结算口径 |
| SC-AMZ-026 | 六维报表导出 | `amzprofit` | 导出六维报表 | 导出 | 22类exportType | 导出亚马逊六维报表 |
| SC-AMZ-027 | 导出直链 | `amzprofit` | command.url,导出链接 | 导出 | executeExport,直链 | 导出给OSS链接 |
| SC-AMZ-028 | 订单汇总≠利润报表 | `amzprofit` | 订单汇总和利润报表差 | 六维报表 | 3.14倍,非缺陷 | 订单汇总和利润报表为何不同 |

### F 金蝶云星空（kingdee）
> `saasfcs/fcs` 双域名 · 授权/配对/明细账/WebAPI

| ID | 标准场景名 | 一级route | 一级判定词 | 二级功能(sub_route) | 二级判定词 | 示例问法 |
|---|---|---|---|---|---|---|
| SC-KDG-001 | 金蝶授权管理 | `kingdee` | 金蝶授权,授权管理 | 授权 | authorization-management | 金蝶授权怎么弄 |
| SC-KDG-002 | 授权失败排查 | `kingdee` | 授权失败,私有云授权 | 授权 | 授权失败 | 金蝶授权失败怎么查 |
| SC-KDG-003 | 账套切换 | `kingdee` | 账套,accountSetId | 授权 | 账套,切换 | 切到另一个账套 |
| SC-KDG-004 | 店铺配对列表 | `kingdee` | 店铺配对,云星空配对 | 店铺配对 | match,店铺 | 看店铺配对 |
| SC-KDG-005 | 店铺配对-客户下拉 | `kingdee` | 店铺配对下拉,金蝶客户 | 店铺配对 | getK3StoreList | 金蝶客户下拉怎么来 |
| SC-KDG-006 | 店铺配对保存 | `kingdee` | 配对店铺,匹配店铺 | 店铺配对 | matchK3Store | 把店铺配到金蝶客户 |
| SC-KDG-007 | 取消店铺配对 | `kingdee` | 取消配对,店铺 | 店铺配对 | cancelMatchK3Store | 取消店铺配对 |
| SC-KDG-008 | 结算组织配对 | `kingdee` | 结算组织配对 | 其它配对 | matchK3OrgStore | 配结算组织 |
| SC-KDG-009 | 退货仓配对 | `kingdee` | 退货仓配对 | 其它配对 | matchK3WarehouseStore | 配退货仓 |
| SC-KDG-010 | 金蝶仓库下拉 | `kingdee` | 仓库下拉,getK3WarehousesList | 其它配对 | 下拉,仓库 | 金蝶仓库下拉 |
| SC-KDG-011 | 产品配对列表 | `kingdee` | 产品配对,物料配对 | 产品配对 | getFcsProductList | 看产品配对 |
| SC-KDG-012 | 金蝶物料下拉 | `kingdee` | 金蝶物料,getK3ProductList | 产品配对 | 物料下拉 | 金蝶物料下拉 |
| SC-KDG-013 | 产品配对保存 | `kingdee` | 配物料,matchK3Product | 产品配对 | matchK3Product | 把产品配到金蝶物料 |
| SC-KDG-014 | 取消产品配对 | `kingdee` | 取消产品配对 | 产品配对 | cancelMatchK3Product | 取消产品配对 |
| SC-KDG-015 | 产品配对批量导入 | `kingdee` | 导入金蝶物料配对 | 产品配对 | importType=LISTING | 批量导入产品配对 |
| SC-KDG-016 | 产品配对导入异常 | `kingdee` | 导入异常明细,异常xlsx | 产品配对 | importErrorOssUrl | 看产品配对导入异常 |
| SC-KDG-017 | 供应商配对 | `kingdee` | 供应商配对 | 其它配对 | 供应商 | 配供应商 |
| SC-KDG-018 | 金蝶费用项目配对 | `kingdee` | 金蝶费用项目配对 | 其它配对 | 费用项目 | 配金蝶费用项目 |
| SC-KDG-019 | 配对批量导入 | `kingdee` | 批量导入配对 | 其它配对 | importType=STORE/ORG_STORE/WAREHOUSE_STORE | 批量导入店铺配对 |
| SC-KDG-020 | 配对模板下载 | `kingdee` | 配对模板,下载模板 | 其它配对 | exportMatch,模板 | 下载配对模板 |
| SC-KDG-021 | 配对导入结果查询 | `kingdee` | 配对导入结果 | 其它配对 | queryImportInfo | 查配对导入结果 |
| SC-KDG-022 | 组装拆卸明细账 | `kingdee` | 组装拆卸,明细账 | 库存明细账 | billType,0条,pushByRecord | 组装拆卸账 |
| SC-KDG-023 | 标准应收明细账 | `kingdee` | 标准应收,dateType=3 | 库存明细账 | 更新时间,3 | 标准应收明细 |
| SC-KDG-024 | 销售退货明细账 | `kingdee` | 销售退货,dateType=4 | 库存明细账 | 更新时间,4 | 销售退货明细 |
| SC-KDG-025 | 标准采购入库明细账 | `kingdee` | 采购入库,明细账 | 库存明细账 | tab,入库 | 标准采购入库 |
| SC-KDG-026 | 销售出库明细账 | `kingdee` | 销售出库,明细账 | 库存明细账 | tab,billType | 销售出库明细 |
| SC-KDG-027 | 头程入库明细账 | `kingdee` | 头程入库 | 库存明细账 | billType | 头程入库明细 |
| SC-KDG-028 | 其他出入库明细账 | `kingdee` | 其他出入库 | 库存明细账 | billType | 其他出入库明细 |
| SC-KDG-029 | 调拨明细账 | `kingdee` | 调拨单,明细账 | 库存明细账 | tab | 调拨明细 |
| SC-KDG-030 | 盘盈盘亏明细账 | `kingdee` | 盘盈盘亏 | 库存明细账 | tab | 盘盈盘亏明细 |
| SC-KDG-031 | 委外入库明细账 | `kingdee` | 委外入库 | 库存明细账 | tab | 委外入库明细 |
| SC-KDG-032 | 推送金蝶单据 | `kingdee` | 推送金蝶,推单任务编号 | 推送 | add/task,billType | 推送并给任务编号 |
| SC-KDG-033 | 按条件推送 | `kingdee` | 按条件推送,不带勾选 | 推送 | pushCondition,JSON | 按筛选条件推送 |
| SC-KDG-034 | 删除金蝶单据 | `kingdee` | 删除金蝶单据 | 删除 | deleteK3DocNum,*DeleteCondition | 删除金蝶单据 |
| SC-KDG-035 | 删除条件拦截 | `kingdee` | 无推送成功单据无法删除 | 删除 | sendStatus=1 | 为什么删不了 |
| SC-KDG-036 | 下载金蝶列表明细 | `kingdee` | 下载金蝶列表,明细 | 下载刷新 | fcsExport,exportTypes | 下载金蝶列表 |
| SC-KDG-037 | 刷新同步基础资料 | `kingdee` | 刷新同步 | 下载刷新 | syncBasicDataByAccountSetId | 刷新金蝶基础资料 |
| SC-KDG-038 | WebAPI登录 | `kingdee` | 金蝶WebAPI,登录 | WebAPI | LoginBySign,kdsvc | WebAPI怎么登录 |
| SC-KDG-039 | WebAPI单据查询 | `kingdee` | ExecuteBillQuery,二维数组 | WebAPI | ExecuteBillQuery,Limit2000 | WebAPI查单据 |
| SC-KDG-040 | WebAPI字段附录 | `kingdee` | 金蝶字段,字段附录 | WebAPI | View,Name[0].Value | 某字段什么意思 |
| SC-KDG-041 | WebAPI错误排查 | `kingdee` | WebAPI报错,IsSuccess | WebAPI | IsSuccess,业务失败200 | WebAPI为什么失败 |

### G 全球销售（gsc，销售数据口径）
> `/gsc/api/**` + `/scs/**-real-time/**` · 四功能

| ID | 标准场景名 | 一级route | 一级判定词 | 二级功能(sub_route) | 二级判定词 | 示例问法 |
|---|---|---|---|---|---|---|
| SC-GSC-001 | 全球销售罗盘汇总 | `gsc` | 全球销售罗盘,销售汇总 | 全球销售罗盘 | 汇总 | 全球销售汇总 |
| SC-GSC-002 | 罗盘平台维度 | `gsc` | 罗盘平台,按平台 | 全球销售罗盘 | 平台维度 | 按平台看销售 |
| SC-GSC-003 | 罗盘店铺维度 | `gsc` | 罗盘店铺 | 全球销售罗盘 | 店铺维度 | 按店铺看销售 |
| SC-GSC-004 | 罗盘区域国家 | `gsc` | 罗盘区域,国家 | 全球销售罗盘 | 区域,国家 | 按国家看销售 |
| SC-GSC-005 | 罗盘销售趋势 | `gsc` | 销售趋势,分时 | 全球销售罗盘 | 趋势 | 销售趋势 |
| SC-GSC-006 | 平台销售概览即时订单 | `gsc` | 平台销售概览,即时订单 | 平台销售概览 | 即时订单 | 即时订单 |
| SC-GSC-007 | 概览店铺排名 | `gsc` | 店铺排名,销售排行 | 平台销售概览 | 店铺排名 | 店铺销售排名 |
| SC-GSC-008 | 概览国家分布 | `gsc` | 概览国家 | 平台销售概览 | 国家 | 按国家看概览 |
| SC-GSC-009 | 销售实时大屏 | `gsc` | 销售实时大屏,今日实时 | 销售实时大屏 | 今日,60s轮询 | 今日实时销售大屏 |
| SC-GSC-010 | 大屏平台排行 | `gsc` | 大屏平台排行 | 销售实时大屏 | 平台排行 | 大屏平台排行 |
| SC-GSC-011 | 大屏国家排行 | `gsc` | 大屏国家排行 | 销售实时大屏 | 国家排行 | 大屏国家排行 |
| SC-GSC-012 | 大屏分时趋势 | `gsc` | 大屏分时 | 销售实时大屏 | 分时 | 大屏分时趋势 |
| SC-GSC-013 | 销售日历即时-订单tab | `gsc` | 销售日历即时,即时订单 | 销售日历即时 | 订单tab,real-time | 即时销售日历订单 |
| SC-GSC-014 | 销售日历即时-平台SKU | `gsc` | 平台SKU日历,即时SKU | 销售日历即时 | product_sku,sku-real-time | 即时平台SKU日历 |
| SC-GSC-015 | 销售日历口径反问 | `gsc` | 销售日历,无明确限定 | 销售日历即时 | 反问,平台SKU/仓库SKU | 销售日历是哪个 |
| SC-GSC-016 | 罗盘导出(写-需闸门) | `gsc` | 导出全球销售罗盘 | 全球销售罗盘 | GLOBAL_SALE_SALE_CHAR | 导出罗盘销售额 |
| SC-GSC-017 | 概览导出(写-需闸门) | `gsc` | 导出平台销售概览 | 平台销售概览 | GLOBAL_SALE_SALE_CHAR | 导出概览 |
| SC-GSC-018 | 日历即时导出ZIP | `gsc` | 导出销售日历即时 | 销售日历即时 | SALE_CALENDAR_*_REAL_TIME,ZIP | 导出即时日历 |
| SC-GSC-019 | 罗盘付款日汇率口径 | `gsc` | 付款日汇率,amountpaid_local | 全球销售罗盘 | to_currency_paid | 罗盘销售额汇率口径 |
| SC-GSC-020 | 大屏product_sales口径 | `gsc` | product_sales,大屏口径 | 销售实时大屏 | to_currency | 大屏销售额口径 |

### 跨业务联动（both / both_settle / settle+profit）
> 两/三代表并行，主理人汇编

| ID | 标准场景名 | 一级route | 一级判定词 | 二级功能(sub_route) | 二级判定词 | 示例问法 |
|---|---|---|---|---|---|---|
| SC-LNK-001 | 库存×预估毛利联动 | `both` | 库存和毛利一起,联动 | 仓立衡+盈致明 | 联动,同时,交叉 | 库存和预估毛利一起看 |
| SC-LNK-002 | 滞销SKU对预估毛利影响 | `both` | 滞销SKU影响毛利 | 仓立衡+盈致明 | 滞销,毛利,影响 | 滞销SKU对毛利影响 |
| SC-LNK-003 | 库存货值与预估毛利交叉 | `both` | 库存交叉毛利 | 仓立衡+盈致明 | 交叉,货值 | 库存和毛利交叉 |
| SC-LNK-004 | 库存×结算利润联动 | `both_settle` | 库存压仓对结算利润影响 | 仓立衡+陆清源 | 联动,压仓,结算 | 库存压仓对结算利润 |
| SC-LNK-005 | 结算金额与库存周转联动 | `both_settle` | 结算库存周转联动 | 仓立衡+陆清源 | 联动,一起看 | 结算金额和库存周转一起看 |
| SC-LNK-006 | 库存×实际损益联动 | `both_settle` | 库存实际损益 | 仓立衡+陆清源 | 联动,损益 | 库存和实际损益联动 |
| SC-LNK-007 | 预估毛利vs结算利润差异 | `settle+profit` | 毛利和结算利润对比,差异 | 盈致明+陆清源 | 两套口径,差异 | 预估毛利和结算利润差异 |
| SC-LNK-008 | 多域强特征冲突走L3 | `MULTI` | 多个业务一起,跨域 | NEED_L3_FALLBACK | 冲突,不硬猜 | 库存利润销售一起看 |

### 反问与易混纠偏（CLARIFY / 归属纠偏）
> 先反问或按归属键纠偏，严禁猜

| ID | 标准场景名 | 一级route | 一级判定词 | 二级功能(sub_route) | 二级判定词 | 示例问法 |
|---|---|---|---|---|---|---|
| SC-AMB-001 | 销售日历口径反问 | `CLARIFY` | 销售日历,无明确限定 | 先反问 | 即时/平台SKU/仓库SKU/全球销售 | 只说销售日历 |
| SC-AMB-002 | 毛利口径反问 | `CLARIFY` | 毛利,口径不明 | 先反问 | 预估毛利/结算利润/亚马逊 | 你说的毛利是哪套 |
| SC-AMB-003 | 金蝶库存明细账≠库存罗盘 | `kingdee` | 金蝶库存明细账 | 纠偏 | 非gic,saasfcs/fcs | 金蝶的库存明细账 |
| SC-AMB-004 | chargeType=settle≠结算利润 | `amzprofit` | chargeType settle | 纠偏 | 非settle,/ratel | 亚马逊chargeType=settle |
| SC-AMB-005 | 线下费用同名归属 | `profit` | 线下费用 | 线下费用 | custom-fee vs fee-item | 线下费用是哪个 |
| SC-AMB-006 | 只说导出无业务 | `stock` | 导出,下载,没说业务 | 由state判 | is_export提示 | 帮我导出 |

> **合计 194 个场景类别**（目标 100~200，落在区间内）。八值分布见各分组；`CLARIFY`/`MULTI`/`settle+profit` 为反问/冲突/并行特例，非新增一级取值。
