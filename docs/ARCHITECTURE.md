# 架构与 WorkBuddy → DSH 插件移植说明

## 1. 总体结构：全局插件，不是模式

本包是 **Host-only DSH 插件 bundle**，不是预设 bundle。`package.json` 的 `dsh.bundle.patch` 指向 `cordis.patch.yml`，patch 里只有一个普通 Host 插件行：

```yaml
- insert:
    - id: yecai-expert-team
      name: '@eccang/dsh-yecai-center-expert'
      config: {}
```

没有 `@deepseek-ai/dsh-agent-preset`，不调用 `agentPresets.register`，不会向新建会话的「模式 / 预设」菜单添加条目。插件只在 **Plugins** 页面有一个启停开关。

```text
DSH Host 进程（Plugins 页面：易仓-业财中心专家团 enabled）
  └─ index.js apply(ctx) ── inject=['skills','systemPrompt']
       ├─ ctx.skills.register(10 个技能)         → 全局技能层（所有普通会话可发现）
       │   └─ resourceBase = <包>/skills/<name>   → references / scripts 可用 read 解析
       └─ ctx.systemPrompt.section(order:880)    → 条件触发说明 plugin:yecai-expert-team
            ↓ 仅在命中易仓业财请求或用户点名专家团时
普通会话当前代理（保持原模式、原工具）
  ├─ skill("yecai-routing") → 得到技能基目录
  ├─ read(<基目录>/../../agents/ec-yecai-center-team-lead.md)
  │    → 本轮担任主理人 Nora：凭据门禁 → JEV 路由 → 调度 → 汇编
  ├─ skill(<domain>) / read(references/*) / pwsh → yecai_secure_call.py check/jev/api/upload/userinfo
  └─ subagent({name, description, prompt})     → 当前会话已有的子代理工具
       ├─ yecai-stock-representative      仓立衡
       ├─ yecai-profit-representative      盈致明
       ├─ yecai-settle-representative      陆清源
       ├─ yecai-amzprofit-representative   沈岚
       ├─ yecai-kingdee-representative     金砚
       └─ yecai-sales-representative       销远
            └─ 读角色文件 + 加载领域技能 + 调同一安全脚本 + 最终 assistant 回复作为回传
```

## 2. Host 插件实现（index.js）

`index.js` 只依赖 Node 内置模块，导出具名 `inject` 与 `apply`（ES module）：

- `inject = ['skills', 'systemPrompt']`：要求 Host 已有全局技能注册表与系统提示服务。
- `BUNDLED_SKILL_NAMES`：与包内 `skills/` 的十个目录一一对应。
- `parseSkillFrontmatter(source, fileName)`：轻量解析 `SKILL.md` 中本包使用的一行 `name` / `description` YAML 子集（支持双引号 JSON 转义和单引号），返回去 frontmatter 的正文。只读取可信包内文件。
- `loadBundledSkills(root)`：读取十个技能，校验 `name` 与目录名一致；构造 `SkillRegistration`：
  - `source: 'runtime'`；`invocation: {modelInvocable: true, userInvocable: true}`
  - `path`: 各 `SKILL.md` 的绝对路径
  - `resourceBase: {kind: 'directory', path: skillDir}`：使模型能把文档里的相对路径解析到 skill 目录
  - `content`: 去掉 frontmatter 的正文（保留 `<!-- DSH-RUNTIME-ADAPTER-v1 -->` 提示）
- `PROMPT_SECTION_NAME = 'plugin:yecai-expert-team'`，`PROMPT_SECTION_TEXT`：短条件提示（order `880`、`interpolate:false`）。内容说明这是插件不是模式、给出触发条件、要求加载 `yecai-routing` 并读取主理人角色文件、明确子代理例外与当前工具不足时降级/如实说明。无关任务保持普通会话原行为。
- `apply(ctx)`：对每个技能 `ctx.effect(() => ctx.skills.register(skill))`；对提示段 `ctx.effect(() => ctx.systemPrompt.section({...}))`。另经可选 `ctx.inject(['webServer'], …)` 注册登录路由（无 Web 服务的 profile 跳过）。除此之外不写文件、不注册预设。

PS：旧版插件曾注册 `preset-yecai-center` 等 `dsh-agent-preset` 行。此版本已完全移除；profile 里启用本 bundle 后，插件管理器应不再显示任何 `preset-yecai-*` 行，Host 插件行 `yecai-expert-team` 为 `active`。

## 3. 角色契约与子代理（不是预设）

六个代表全部是包内 Markdown 角色文件，非预设、非独立模式。主理人 `agents/ec-yecai-center-team-lead.md` 同样是普通角色文件，由触发后的当前会话代理读取并扮演；这不是 DSH 模式切换。

| `subagent.name` | 角色文件 | 领域 |
|---|---|---|
| `yecai-stock-representative` | `agents/yecai-stock-representative.md` | 库存罗盘 |
| `yecai-profit-representative` | `agents/yecai-profit-representative.md` | 多平台利润（预估毛利） |
| `yecai-settle-representative` | `agents/yecai-settle-representative.md` | 结算利润（实际结算） |
| `yecai-amzprofit-representative` | `agents/yecai-amzprofit-representative.md` | 亚马逊利润 |
| `yecai-kingdee-representative` | `agents/yecai-kingdee-representative.md` | 金蝶云星空 |
| `yecai-sales-representative` | `agents/yecai-sales-representative.md` | 全球销售 |

**主理人调度**：使用当前会话已有的 `subagent({name, description, prompt})`。`prompt` 开头是角色引导（先加载 `yecai-routing`，read `<基目录>/../../agents/<name>.md` 全文并严格执行；你是子智能体禁止再派生），随后附自包含任务包：用户原话、`is_export`、口径备注、低置信时不传的 `SUB_FEATURE`、本轮最少接口清单、最终回复要求。子代理最终 assistant 回复走 DSH 完成通知自动回主理人，主理人用 `list_agents`/`send_message`/`wait_agent` 协作。子代理若也看到系统提示，其中的「子代理例外」使其只执行自己的角色，不抢主理人人设。

**平台边界**：插件不能给普通会话注入/替换 `subagent` 工具，只使用当前模式已有的工具。标准模式有 `subagent`、Shell、读写与 `skill`；极简或其它模式若缺某项能力，角色说明要求按现有能力降级或如实说明，不能假装已调用。旧版 `maxDepth:1` 配置已不存在，防止递归依靠角色引导、角色文件明文禁止以及主理人只采信自身实际派生结果，不宣称 Host 强制限制。

**跨域联动（用户最新指示）**：口径独立不等于组织隔离。主理人角色、六份代表角色与 `yecai-routing` 顶部都已加入同一原则：不得以「越权 / 不在我域」拒绝或停止整个问题；各代表负责本域真实取数，同时要主动共享本域结果、口径、期间、币种、维度/衔接键与数据缺口，可用 `list_agents` / `send_message` 主动联系在场代表并同步主理人。主理人把跨域问题同时派给相关代表、转达数据，能按共同键对齐就联合分析，不能对齐（如时间窗/粒度/主数据缺失）就如实说明并给替代方案，不臆造映射。以下是实际协作例：库存代表回传 `dayType=30d` 无法对应自然月、市场归属仅「未维护」桶且无 userAccount，利润代表据此明确不能做店铺级 join，只能全盘参考并列；不再把协作请求拒绝为「越权」。

## 4. 触发与保留业务规则

全局提示段 `plugin:yecai-expert-team` 的触发条件：

- 用户明确提到「易仓-业财中心专家团」「业财专家团」「用业财插件」等；
- 或提出易仓 ERP 的业财业务请求：库存/补货/可售天数、多平台利润/预估毛利/线下费用、结算利润/平台对账/账单导入、亚马逊利润、金蝶云星空/配对/库存明细账、全球销售罗盘/概览/实时大屏/即时日历。
- 普通编码或无关任务不加载本插件技能，保持当前会话原行为。

加载 `yecai-routing` 后，它的顶部提示与 `references/dsh-runtime-adapter.md` 会要求主代理读取主理人角色文件，并保留：

- 凭据门禁（`TOKEN_FILE=READY` 唯一放行；`configure` 只由用户本机隐藏输入）
- JEV 路由（L1 前置判定 → L2 → L3 大模型兜底；8 值路由与 `SUB_FEATURE`）
- 三套利润口径严格区分不互顶、金蝶/库存/全球销售域接口与枚举不混用、销售日历反问红线；同时坚持口径独立下的跨域数据共享与联合分析（不得以越权拒绝协作）
- 全局导出闸门（仅明确要求才导出，只给当前 `fileOssUrl` 文本，不下载文件本体、不 present/attach）
- 写操作二次确认与回查证据
- 接口最小化、无依赖查询并发、查询优先/导出异步、强制直连、运行时禁 SQL。

## 5. 凭据与网络边界（脚本层未变）

安全脚本 `skills/yecai-routing/scripts/yecai_secure_call.py` 的 DSH 适配：

- `DSH_HOME` → `<DSH_HOME>/yecai-center`（`YECAI_DSH_DATA_DIR` 可覆盖用于测试）。DSH token：`yecai-runtime-token.local`；JEV 覆盖：`yecai-jev-apikey.local`；用户档案：`yecai-user-info.local`。
- 旧 WorkBuddy `~/.workbuddy/yecai-runtime-token.local`、旧 `mcp.json`、旧 `yecai-jev-apikey.local` 仅只读兼容，永不改旧目录。
- `configure`：交互式终端 `getpass` 隐藏输入；拒绝非 tty、空/含空白/已过期 JWT；写 DSH 用户目录并尝试 chmod 600；清除旧公司/用户回填避免跨用户沿用；不回显 token。`userinfo` 按需自动回填。
- `cmd_api`/`cmd_upload` 等请求头、host 映射、强制直连、导出逻辑保留；固定 `Agent: WorkBuddy` 是原网关兼容标识，不是运行平台。
- 不将真实业务 token 打进包或源码；JEV blob 是静态混淆非强加密。

## 6. 登录取 token：移植自同学插件，只改获取方式

来源：`D:\code\data-center\ec-saas-skill\ec-saas-dsh\dsh-plugin-finance-experts`（作者 yangtaiwei，MIT）的 `src/browser-login.ts` 与 `src/index.ts` 登录路由。只移植「独立 Chrome/Edge → 用户自己输账密 → CDP 读 localStorage → 写本机 token」这一段，并在存储层适配到本插件原有凭证文件；没有引入其业务工具、会话门控、密码保存、自动填表或修改本插件任何业务口径/技能/路由流程。

### Host 侧

- `login/browser-login.js`：平台候选（Windows Chrome 安装版/用户版 + Edge、macOS Chrome/Chromium/Edge、Linux Chrome/Chromium），支持 `DSH_CHROME_PATH`/`CHROME_PATH`。启动 `--remote-debugging-port=<随机高位端口> --user-data-dir=<DSH数据目录>/chrome-profile` 的独立浏览器，打开 `https://home.eccang.com/login?redirectPath=...profit_system`（与同学插件同一入口）。每 1.5 秒通过原生 WebSocket CDP `Runtime.evaluate` 读固定表达式：`pro__Access-Token`（兼容 `{"value":...}`）+ `pro__uesr_info.subjectCodeEncrypt/companyCode`；令牌长度 >20 才成功；超时 5 分钟。读取成功或取消/超时时关闭 CDP 与登录浏览器（Windows `taskkill /T /F`，Unix `-pid` 进程组）。保留隐私边界：不读取/保存密码，不接受外部 JS，不触碰用户日常浏览器 profile。
- 登录 URL/重定向、localStorage 键名、Chrome 候选与超时值沿用参考实现；修复了参考代码可能的空 `child.pid`、取消即时落定等边界在本插件实现中保持安全（取消后结果 Promise 仍会落定、成功/超时走 done 不误发取消）。
- `login/token-store.js`：沿用本插件 Python 脚本的 `$DSH_HOME/yecai-center/yecai-runtime-token.local` KV 格式（`X_ACCESS_TOKEN`、`X_PROJECT_TOKEN_V2`、`COMPANY_CODE`、`USER_ID`）。原子写入并尝试 0600；新登录清空旧 company/user（不沿用；`userinfo` 按需回填）；自定义其他键保留。`tokenExpiry` 解 JWT exp（毫秒/秒）供面板显示，与 Python `check` 的 exp 判定一致。
- `login/routes.js`：`createLoginController` 维护单实例 `active` 登录会话。`/login/status` 返回 signedIn/expired/有效期/token 长度（绝不含 token 明文）/公司码/autoPending/autoHint/诊断/浏览器可用性/lastError/fallbackCommand/writeKey；`/login/auto` 启动登录并在 Promise 完成时写 KV；取消/新启动会废弃旧会话，过期结果不写盘；`/login/cancel` 取消；`/login/logout` 清 DSH token 文件。路由注册在 `/plugins/yecai-expert-team/login/*`，`auth:'required'`；POST 还校验回环 Host 与本进程随机 writeKey（客户端从同源认证后的状态接口取得），拒绝非回环 Host、方法错误或伪造写请求。

### Client 侧

- `package.json` 声明 `dsh.client` 与 `./client` 导出；`client.js` 使用当前 DSH 模板的 `window.__ModuleLoader__.load({id: 包名, factory(require)})` 形式、`require('react')`、`React.createElement`（无构建/依赖）。
- 注册到 `plugins.bundle.config` keyed 槽位，key=`@eccang/dsh-yecai-center-expert`：这是 Plugins → 插件详情页内嵌的配置区域，不占用输入框/侧栏/会话入口。显示「易仓访问凭证」标题、状态点与状态文案、过期时间/剩余时间/公司码、登录/重新登录/取消/退出按钮、错误提示、无浏览器备用命令。每 1.5 秒轮询状态，登录成功自动变为已登录并提示回原会话继续。使用 `--dsw-alias-*` 主题 token。
### 输入框「业财」能力面板（ExpertDeck）

- 来源：同学的 `src/client/expert-toggle.tsx`（视觉/交互）、`src/experts.ts`（专家→业务域两层数据模型）及其 `src/client/index.tsx` 的 `conversation.input.left` 注册方式。移植为 `client.js` 中的纯 `React.createElement` 组件，不需要构建工具。保留了深蓝渐变头带、400px 居中浮层、圆角卡片、六位专家行、每域专属色汉字图标、能力说明单行省略、手风琴展开、示例问题行 + 一键复制（`navigator.clipboard.writeText`）、「答不了 N 条」折叠、Esc/点击外部收起、`prefers-reduced-motion`。字体/配色沿用同学的财务指挥台设计。
- 与同学模式的差异（有意）：同学原版是“业财模式”开关（Host `/expert/state`、`/expert/toggle`、会话门控、关闭模式）；本插件按要求一直是普通会话里的全局插件，按条件触发。因此**未移植**模式开关、`/expert/*` 状态路由与任何会话/工具门控；按钮绿点常亮表示“插件已启用”，标题用 `EXPERT TEAM · 插件已启用`，底部动作是「收起面板/知道了」，仅负责展示与复制示例，不切换模式、不改模型提示、不影响业务调用。
- 数据层 `CAPABILITY_CATALOG` 按本插件实际六个业务域重写：库存罗盘 8、利润 10、结算 8、亚马逊 8、金蝶 14（含逐项列出的十张库存明细账）、全球销售 6，共 **6 专家 · 54 能力**。每项有 `id/label/icon/tone/capability/examples`（辅助导出标 `aux`），每位专家有 `summary` 与 `limits`（「答不了」）。数据从本包技能/角色职责核对得出，不照搬同学已接入的 amazon/mpf 范围，也不把未实现能力标成可用。建议列表只用于说明和复制，不作为模型路由数据源；真正路由仍走 `yecai-routing`/JEV 与既有角色契约。
- 注册：`conversation.input.left` list 槽（id=`yecai-expert-deck`, order=10）位于输入框工具行左侧；卡片通过槽位标准 prop `useDocumentPortal()` 渲染到 body，避免被 composer 的 fixed/overflow 裁剪。`client.js` 仍注册登录面板到 `plugins.bundle.config`；两个贡献只读/交互，登录效果由 Host 写 KV 产生、能力面板不发请求也不写存储。停用插件时由 slots 生命周期自动移除两个条目。

### 为什么现有业务无需改动

原业务请求统一由 `skills/yecai-routing/scripts/yecai_secure_call.py` 发起；它的 `_active_token()` 每次都重新读 KV 文件（不缓存）。浏览器登录写回的正是该文件的 `X_ACCESS_TOKEN` / `X_PROJECT_TOKEN_V2` / 可选 `COMPANY_CODE`，因此登录成功后下一次业务请求自动使用新 token，`COMPANY_CODE` 若缺可由原 `userinfo` 回填。源业务接口、请求头（含固定的 `Agent: WorkBuddy` 兼容头）、强制直连、JEV 路由、技能业务口径、写操作确认、导出闸门均未修改；只更新了认证失败/首次使用时的提示文案，把「Plugins → 登录」作为首选，原终端 `configure` 保留为无浏览器时的备用。

## 7. 已验证与边界

- 离线单测 `tests/test_dsh_port.py`：manifest/导出、Host 插件注册 mock（技能内容/目录、提示段内容/order、disposer）、无任意 agent preset、角色文件、Python 安全脚本的本地 check/configure/模拟请求；`tests/test_login.mjs`：KV 存储/过期解析、Chrome/Edge 候选（注入环境不启动真浏览器）、自动登录状态机/取消/错误/无浏览器降级/状态无 token、路由守卫、客户端两个槽位包装、能力目录 6 专家/54 能力、示例/图标/限额完整、金蝶十张明细账与关键能力 id 唯一；`tests/test_index.mjs`：Host 技能/提示注册与可选 webServer 注入后的路由/清理 disposer。
- 运行时已通过 DSH Desktop 实际界面确认：Plugins 里只有「易仓-业财中心专家团」插件、凭证面板显示已登录；输入框下方出现绿点「业财」按钮，点击后显示深蓝渐变的 6 专家/54 能力卡片（用户亦可点击任一专家展开 8/10/8/8/14/6 项，并滚动查看金蝶十项明细账）。slot inspector 同时确认 `plugins.bundle.config`（key=包名）与 `conversation.input.left`（id=`yecai-expert-deck`, order=10）两个 occupant 均 active。未对每个专家逐项截图；具体视觉效果可在刷新后自行展开查看。
- 真实易仓接口、JEV 在线路由与写操作未在打包验证中执行；需要用户自己在登录窗口输入有效账号密码、网络与租户权限。自动化测试不启动真实浏览器，真实 Chrome 可达性与 CDP 读取由本机 `findChrome()` + Node 原生 WebSocket 检查确认（本机 Chrome 位于 `C:\Program Files\Google\Chrome\Application\chrome.exe`）；实际登录需要用户点击按钮并亲自输入账密，开发者不代输。
- 若用户禁用插件，技能和提示由 Cordis effects 卸载（系统提示自动追加撤回通知），当前会话恢复到未安装插件时的原模式行为。
