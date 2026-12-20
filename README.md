# 易仓-业财中心专家团 · DeepSeek Harness 插件

> 一句话，把跨境生意的「钱」「货」「销售」都问明白。

这是 WorkBuddy 专家团 **v1.7.4** 的 DSH 全局插件移植版，插件包名 `@eccang/dsh-yecai-center-expert`。

**它是插件，不是模式。** 插件只在 **Plugins** 页面出现一个可启停条目，不往新建会话的「模式 / 预设」菜单添加任何选项。启用后，在**普通会话、保持原模式**下直接用自然语言提问即可；当前代理命中业财请求时，本轮按主理人 Nora 的契约工作，并把对应业务派给插件定义的六位业务子智能体。

## 安装状态与使用

- 已安装到当前 DSH Desktop 的 `desktop` profile，本地目录链接安装，bundle 已启用并生效。
- 打开 **Plugins** 页面应只看到一个插件条目：**易仓-业财中心专家团**。
- 新建或现有会话继续用**标准模式**即可（不需要切换任何模式）。直接问，或明确说「用易仓业财专家团帮我看……」，例如：
  - 「用易仓业财专家团看近 30 天各市场的库存与可售天数，给出补货建议」
  - 「用业财专家团分析本月各店铺预估毛利，并和库存周转联动看」
  - 「用易仓业财专家团查某张结算单的结算利润和平台对账差异」
- 插件自身**不新增、不替换工具集**：它注册全局技能和一个条件提示段，使用当前会话已有的 `skill`、`read`、`subagent`、`pwsh`/`bash` 等工具。若当前会话缺少某项工具（例如极简模式没有 `subagent`），按角色说明降级或如实报告限制。
- 不需要为插件创建专用会话，也不用选择某个「专家团模式」。

### 触发后的内部流程

1. 当前主代理收到匹配请求后，先 `skill("yecai-routing")`，按返回的基目录 `read` 插件内 `agents/ec-yecai-center-team-lead.md` 全文，本轮进入主理人 Nora 角色。
2. 主理人执行凭据门禁和 JEV 路由，再通过当前会话已有的 `subagent({name, description, prompt})` 派生业务子智能体。`name` 是下表成员 ID；`prompt` 开头是角色引导，子代理再读取包内对应的 `agents/<name>.md`。
3. 子智能体以独立上下文完成本域业务；跨域问题由主理人并行调度相关代表，代表之间可用 `list_agents` / `send_message` 主动共享本域数据、口径与衔接键，共同完成分析后把最终结果交回主理人核实汇编。`subagent` 通过 `name` 将成员显示在当前会话的子代理树下。
4. 普通编程或无关任务不会触发这套流程；插件不会改变这些任务的模式或人设。

| 业务子智能体 `subagent.name` | 名称与领域 |
|---|---|
| `yecai-stock-representative` | 仓立衡 · 库存罗盘：库存、可售天数、周转、补货/滞销 |
| `yecai-profit-representative` | 盈致明 · 多平台利润（**预估毛利**）：mpp 六 tab + scs 三页面 + 线下费用 |
| `yecai-settle-representative` | 陆清源 · 结算利润（**实际结算**）：七页签、月度损益、平台对账、导入账单、费用项目映射 |
| `yecai-amzprofit-representative` | 沈岚 · 亚马逊利润：六维报表、四套 `costType`、成本/分摊/公式/关账、22 类导出 |
| `yecai-kingdee-representative` | 金砚 · 金蝶云星空：授权、账套、云星空配对、库存明细账、推单/删单/导出 |
| `yecai-sales-representative` | 销远 · 全球销售：罗盘、平台销售概览、实时大屏、即时销售日历 |

> 这六位角色全部归拢在插件内部，不是独立预设，不出现在预设选择器里。子代理也不能再派生下级（角色引导与角色文件明确禁止；插件不依赖 Host 的子代理深度配置）。

## 首次使用：在插件面板点「登录」

已移植同学 `dsh-plugin-finance-experts` 插件的 **zero-operation 浏览器登录取 token** 逻辑（仅登录获取方式；本插件其他逻辑不变）：

1. 打开 DSH 左侧 **Plugins** 页面 → 打开「易仓-业财中心专家团」插件详情。
2. 在「易仓访问凭证」面板点击 **「登录」**。
3. 插件会自动打开一个独立的 Chrome / Edge 登录窗口。**你在这个窗口里输入自己的易仓账号密码**；登录成功后插件自动读取令牌，无需 F12、无需复制粘贴、无需再运行命令。
4. 面板会自动变为「已登录」。回到原会话重新发送问题即可，六位业务代表和全部原业财工具会继续使用刚获取的 token。

**登录流程的原理与安全边界**

- 仅使用本机已安装的 Chrome / Chromium / Edge（Windows 优先 Chrome，找不到时回退系统自带 Edge；便携版可用环境变量 `DSH_CHROME_PATH` 或 `CHROME_PATH` 指定）。找不到浏览器时，面板会给出备用命令。
- 插件启动自己的独立浏览器 profile：`~/.dsh/yecai-center/chrome-profile`，不动你的日常浏览器窗口，登录态保留在这个 profile 中（下次通常无需重输）。
- 插件**不读取也不保存账号密码**，密码只在弹出窗口输入。登录后 Host 通过本机回环地址的 Chrome DevTools Protocol（CDP），只执行固定的 `localStorage` 读取表达式来取得 `pro__Access-Token`（兼容 `{"value":"..."}` 包装）和公司码 `subjectCodeEncrypt`/`companyCode`；不接受外部传入的 JS。完成读取后自动关闭该登录浏览器。
- 取得的 token 由 Host 写入**原有**用户级 KV 文件 `~/.dsh/yecai-center/yecai-runtime-token.local`（Windows：`%USERPROFILE%\.dsh\yecai-center\yecai-runtime-token.local`）：`X_ACCESS_TOKEN`、`X_PROJECT_TOKEN_V2`，以及浏览器提供的可选 `COMPANY_CODE`。文件原子写入并尝试 0600 权限，不在插件目录或工作区。原 Python 安全脚本继续从这个文件读取，`check` / `api` / `upload` / `userinfo` 及所有业务逻辑未改。
- 插件登录接口位于 `/plugins/yecai-expert-team/login/{status,auto,cancel,logout}`，均要求 DSH 正常同源认证；启动/取消/退出是 POST 且额外需要面板取得的本进程随机写钥匙。状态只返回是否登录、长度、过期时间、公司码、进度提示，**绝不返回 token 明文**。
- 面板显示已登录/过期/剩余时间，支持「重新登录」「取消登录」「退出登录」（只清 DSH token，不动旧 WorkBuddy 凭据）。
- token 过期或接口返回 401 / `STATUS=AUTH_EXPIRED` / 业务码 9999 登录失效时，专家会停下并提示你到 Plugins →「易仓-业财中心专家团」点击「登录」重新登录；完成后重发原问题即可。
- **没找到浏览器或公司策略阻止时的备用方式**（仍可用）：在自己的终端（不要在对话里发 token）运行：

  ```powershell
  python -X utf8 "D:\code\data-center\ec-saas-skill\ec-saas-expert\ec-expert-dsh\skills\yecai-routing\scripts\yecai_secure_call.py" configure
  ```

  脚本用 `getpass` 隐藏输入读取易仓 SSO JWT，写入同一个 DSH KV 文件。不要用 `--token` 参数、聊天消息或工作区文件传递 token。

- 只查状态：`python -X utf8 "<脚本路径>" check`。正常 DSH 凭据应看到 `TOKEN_FILE=READY`、`TOKEN_SOURCE=LOCAL`。脚本仍可选只读兼容旧 WorkBuddy 本机凭据；正式使用建议用插件「登录」建立 DSH 独立凭据。本插件不注册 WorkBuddy 的 tokenSchema 弹窗或 MCP 认证表单。

## 输入框左下角「业财」能力面板

已把同学插件里做到「业务域细分卡片」的界面与交互逻辑移植过来：

- 来源代码：`dsh-plugin-finance-experts/src/client/expert-toggle.tsx`（界面、手风琴、示例复制、Esc/外部点击收起、主题色和版式）以及 `src/experts.ts` / `src/client/index.tsx`（`experts → domains` 两层数据结构、`conversation.input.left` 槽位注册）。
- 本插件里的实现：`client.js` 的 `ExpertDeck` 组件，注册到输入框左下角的 `conversation.input.left`（id `yecai-expert-deck`）。输入框下方、权限控件旁现在有一个 **绿点 +「业财」** 按钮。
- 点击后弹出和同学同风格的深蓝渐变「财务指挥台」能力卡片：
  - 顶栏：`EXPERT TEAM · 插件已启用`、`易仓-业财中心专家团`、`6 专家 · 54 能力`；
  - 主体：**库存罗盘 8 项 / 多平台利润 10 项 / 结算利润 8 项 / 亚马逊利润 8 项 / 金蝶云星空 14 项 / 全球销售 6 项**。点击一位专家按优先级展开；同一时间只展开一位（手风琴）。每个业务域行有专属色相的汉字图标，点击行再展开典型问法，可以一键「复制」；
  - 「答不了 N 条」可折叠，列出该专家的口径边界 / 限制；底部有「收起面板」「知道了」。
- 交互：点击按钮打开/收起；再点「业财」或「收起面板」「知道了」、按 Esc、点击面板外任意处都可收起。弹层通过官方 `useDocumentPortal()` 渲染到页面 body（避免被输入框容器裁剪），沿用同学截图的配色与卡片样式，不修改输入框内容。
- 数据不是照搬同学的业务清单，而是按**本插件的六位专家、10 个技能与 WorkBuddy 原始职责**重排为 6 个专家、54 个细分能力（如金蝶十张库存明细账逐项列出）；每条只列已有能力，不把未实现项标成可用。
- 这只是一个**能力说明与示例复制面板**，不是模式开关：不会切换当前模式、不会限制/改变全局技能和条件触发。插件被禁用时入口随之消失。

## 能做什么

| 你关心的问题 | 专家团如何回答 |
|---|---|
| 这个月赚了多少、哪些店铺/SKU 在亏？ | 区分**预估毛利 / 结算利润 / 亚马逊利润**三套口径，按域出结论、建议与下一步 |
| 哪些货该补、哪些压仓滞销？ | 库存罗盘可售天数、周转、补货/滞销预警，支持市场/品类/SKU/仓库下钻 |
| 线下费用怎么补录/导入？ | 多平台利润的 `/mpp/api/custom-fee/**` 模板、批量导入与校验（先问店铺/仓库SKU维度） |
| 平台实际结算了多少、账对得上吗？ | 结算利润七页签、月度损益、平台对账、账单导入（金额三层守恒）与 19 项导出 |
| 亚马逊 ASIN/SKU 到底赚多少？ | 六维报表 + 四套 `costType` + 费用分摊/成本导入/公式看板关账；关账与写操作二次确认 |
| 金蝶授权、账套、配对、十张库存明细账？ | 金蝶云星空域：云星空配对的查改、推送/删除回查、推单任务号、当前任务下载链接、WebAPI/字段/数据字典 |
| 全球销售罗盘/概览/实时大屏/即时日历？ | 全球销售域的四个技能；与利润口径隔离，即时日历（平台SKU）与多平台利润销售日历（仓库SKU）严格区分 |

**保留的关键红线**

- **只查询不自动导出**：只有用户原话明确说「导出/下载/发链接/给我文件」才走导出链；只给当前任务 `fileOssUrl` 链接文本，不下载 OSS 文件本体、不 `present`/attach。
- **写操作二次确认**：导入账单、费用项目映射写、线下费用写/导入、亚马逊成本/分摊/关账、金蝶推送/删单/配对等先说明影响面，停下等用户明确确认，之后回查并回传证据。
- **口径独立、协作联动（用户最新指示）**：`mpprofit` 预估毛利 ≠ `settle` 实际结算 ≠ `amzprofit` 亚马逊利润；金蝶库存明细账 ≠ 库存罗盘；全球销售额是销售数据，不是利润——**不同口径、接口、枚举不得混用或互相顶替，但口径独立不等于拒绝协同**。业务不能划分得过于绝对，不得以「越权 / 不在我域」拒绝或停止整个问题；所有相关业务智能体要一起协调，把用户的事情做完。各代表负责本域真实取数，同时必须主动共享本域结果、口径、期间、币种、维度/衔接键与数据缺口；主理人统一联动、合并可对齐的数据并如实说明无法对齐的粒度或时点，不臆造映射。库存 × 利润、预估毛利 × 结算利润、亚马逊店铺利润 × 库存周转/可售天数等联动问题都按此执行。
- **先结论后导出**：查询结果先交付，导出可作为独立异步补回。DSH 版不移植 WorkBuddy 的自动 memory 日志，不因写日志拖延汇报。
- **运行时禁 SQL**：Hologres 资料仅作字段字典/口径说明；取数只走安全脚本的 HTTP 接口，且强制直连不走代理。

## 插件内容

```text
ec-expert-dsh/
├─ package.json                 DSH bundle 清单（"." -> index.js）、图标/本地化导出、engines.dsh
├─ index.js                     Host 插件：注册 10 个全局 runtime skills + 条件系统提示段 + 可选登录路由
├─ client.js                    Client 半：插件页登录面板 + 输入框「业财」能力面板（React createElement，无构建步骤）
├─ login/
│  ├─ browser-login.js          独立 Chrome/Edge + CDP 读取登录令牌（取自同学插件，MIT）
│  ├─ token-store.js            DSH 用户级 KV 读写，供原 Python 安全脚本直接复用
│  └─ routes.js                 login/{status,auto,cancel,logout} 路由与状态机
├─ cordis.patch.yml             仅一个普通 Host 插件行 yecai-expert-team，无 agent preset
├─ icon.svg                     自绘青绿财务 C + 前进箭头 + 金色节点
├─ locale/zh.json, en.json      插件管理器标题、说明
├─ agents/                      1 份主理人角色契约 + 6 份业务子智能体角色契约
├─ skills/                      10 个领域技能 + references/scripts/templates
│  ├─ yecai-routing/            路由总纲、JEV 契约、能力地图、安全调用器、DSH 适配文档
│  ├─ gic-compass/             库存罗盘
│  ├─ mpprofit-compass/        多平台利润（mpp + scs + 线下费用）
│  ├─ settle-compass/          结算利润
│  ├─ amzprofit-compass/       亚马逊利润
│  ├─ kingdee-compass/         金蝶云星空
│  ├─ gsc-compass/             全球销售罗盘
│  ├─ platform-sale-compass/   平台销售概览
│  ├─ sales-dashboard-compass/ 销售实时大屏
│  └─ sales-calendar-rt-compass/ 销售日历（即时）
├─ tests/                      离线单测：Host 插件/技能/角色、登录取 token/状态机/路由、Python 凭据 mock
└─ docs/ARCHITECTURE.md        插件架构、触发路径、安全边界
```

**工作机制（DSH 0.3.0-rc.4）**

- `package.json` 导出 `"."` → `index.js`，`dsh.bundle.patch` → `cordis.patch.yml`；patch 使用 `name: '@eccang/dsh-yecai-center-expert'` 的普通 Host 插件行，没有 `@deepseek-ai/dsh-agent-preset`。
- `index.js` 声明 `inject = ['skills', 'systemPrompt']`；`apply(ctx)` 通过 `ctx.skills.register()` 将包内十个技能的 `SKILL.md` 正文（去掉 frontmatter）注册到全局技能层，并设置 `resourceBase` 到各技能目录；再通过 `ctx.systemPrompt.section()` 追加 `plugin:yecai-expert-team`（order 880、条件提示、`interpolate:false`）。`webServer` 走可选 `ctx.inject(['webServer'], …)`，没有 Web 服务的 profile 自动跳过登录 UI 后端，原终端 `configure` 仍可用。
- 停用插件时 Cordis 自动清理技能、提示段、登录路由并在需要时关闭登录浏览器，当前会话恢复原行为；客户端贡献 `plugins.bundle.config`（插件详情页登录面板）与 `conversation.input.left`（「业财」能力面板）两个官方槽位条目，不修改 profile 文件。
- `login/browser-login.js` 是同学插件 `src/browser-login.ts` 的 JavaScript 移植（保留 MIT 归属说明）：只依赖 Node 内置模块与 Node 22+ 原生 `WebSocket`/`fetch`；用 `child_process.spawn` 启动独立 Chrome/Edge，通过 CDP 读 token，读完立即关闭。未移植其业务工具、保存密码/自动填表分支；备用登录仍用本插件原有的隐藏输入 `configure`。
- `client.js` 通过 `dsh.client` 加载：登录面板注册到 `plugins.bundle.config` keyed 槽位（key 为本包名）；能力面板注册到 `conversation.input.left` list 槽位（id `yecai-expert-deck`、order 10）。弹层使用官方 `useDocumentPortal()` 渲染。UI 只负责登录与能力展示，不改变对话、工具或专家团流程（同学原代码里的 Host `/expert/toggle` 模式开关、会话状态与工具门控**没有移植**，因为本插件始终按条件触发，不是模式）。
- Host 登录状态只读/写 `~/.dsh/yecai-center/yecai-runtime-token.local` 的 KV，没有改动源业务请求头、工具接口或技能内容（仅认证提示文案更新为「Plugins → 登录」优先）。业务 token 不会出现在日志、状态 JSON 或面板里。

## 安装 / 启停

**当前 DSH Desktop**：已安装并启用。若刚更新文件，请在 **Plugins** 页面关闭再启用「易仓-业财中心专家团」（或重开 DSH）让插件重新组合；旧版预设已经移除。新会话的「模式」菜单应只剩 DSH 自带选项，没有本专家团。

**手动安装（其他 profile/换机）**：在 DSH 的 **Plugins → Add plugin** 选择本目录，或由具备 `plugin_manager` 的 Host 执行 `install_bundle`，目标填本目录绝对路径。不要直接修改 profile 的 `package.json` 或 `cordis.patch.yml`。依赖版本范围 `^0.3.0-rc.4`，来自本机实测版本；升级 DSH 大版本先确认兼容性。

**运行依赖**：安全调用器只用 Python 3 标准库（本机验证 `Python 3.14.8`），DSH 的 `pwsh`/`bash` 需能调用 `python`；若系统只有 `py`，命令中换成 `py`。浏览器登录需要 DSH 的 Node 运行时支持原生 `WebSocket`/`fetch`（当前 `0.3.0-rc.4` 实测支持），以及本机安装 Chrome/Chromium/Edge（本机检测到 `C:\Program Files\Google\Chrome\Application\chrome.exe`）。

## 验证

```powershell
python -B -X utf8 -m unittest discover -s "D:\code\data-center\ec-saas-skill\ec-saas-expert\ec-expert-dsh\tests" -p "test_dsh_port.py" -v
```

单测覆盖：bundle 只插入 Host 插件、不含任何 agent preset；`index.js` 的 frontmatter 解析、10 个技能加载与注册、条件提示段内容/order、停用 disposer；登录模块的 Chrome/Edge 发现、KV 文件读写/权限/不串公司、`tokenExpiry`、自动登录状态机（start→pending→token 写回→signedIn）、取消/超时/无浏览器降级、状态不含 token 明文、回环 Host/方法/写钥匙校验；客户端两个槽位注册与能力清单（6 专家 / 54 能力、id 唯一、金蝶十张明细账、每个能力有图标/色相/说明/示例、每个专家有「答不了」边界）；六个角色契约与全局技能 frontmatter；凭据 `check` 的 READY/EXPIRED/MISSING、`configure` 隐藏输入与零回显、旧 WorkBuddy 只读回退、JEV 载体可加载、模拟 `api`/`upload` 的认证头与 multipart。**不会启动真实浏览器进行 CI 登录，不会调用真实易仓或 JEV 网络接口，也不会读取真实 token 明文。** 实际业务取数依赖用户有效 token、网络与租户权限；未在打包验证中发起生产查询或写操作。

## 文件与来源

- 源包：`ec-expert-workbuddy`（v1.7.4）；移植只读源包并写入本目录，不改源包任何文件（交付前后做 SHA-256 清单核对）。
- 运行入口：`index.js` 的 `apply(ctx)` → 全局注册 `skills/` → 条件提示段 → 普通会话触发 `yecai-routing` → 读取 `agents/ec-yecai-center-team-lead.md`。
- 新环境或维护者先读 `skills/yecai-routing/references/dsh-runtime-adapter.md`（DSH 适配）和 `docs/ARCHITECTURE.md`。
- 安全脚本为 DSH 移植版：默认路径、`configure`、只读兼容旧 WorkBuddy 凭据与 DSH 根目录发现是移植新增；业务接口/认证头/直连/JEV 路由沿用源逻辑。为网关兼容仍发送固定 `Agent: WorkBuddy` 请求头，不是运行平台。登录取 token 逻辑取自 `D:\code\data-center\ec-saas-skill\ec-saas-dsh\dsh-plugin-finance-experts`（作者 yangtaiwei，MIT），只取了 `browser-login` 与取回后存储适配；UI 外观/交互取自其 `client/expert-toggle.tsx`，能力数据换成本插件的六专家 54 项；未复制其业务域工具、模式门控或路由。
- JEV key 沿用源包二进制混淆载体（`skills/yecai-routing/credentials/jev.blob`）；只做静态不可见与运行时零回显，不是强加密；怀疑泄露时由维护者轮换后 `seal`。业务 token 从不内置或回显。
