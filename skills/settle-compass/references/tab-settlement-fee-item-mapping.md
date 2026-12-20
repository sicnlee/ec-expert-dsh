# D 结算利润 · 费用项目映射（第 8 个 tab） 运行时契约

> **来源**：生产页面逐条件实测（2026-12-09 / 12-10）+ 浏览器抓包 + 前端 bundle `sr3-index2.js` 源码反查；证据底稿不随专家包分发，本文只保留运行时契约结论。

---

> 【专家包内运行时契约 · D 结算利润】本文由生产页面逐条件实测整理，供 `settle-compass` 在运行时把自然语言组装成查询参数、下钻与导出请求。**抓包 / 截图 / bundle 底稿不随专家包分发**，本文只保留运行时需要的契约结论。
>
> ## 业务隔离红线（最高优先级）
> - 本文件只记录 **D / 结算利润（`/mpf/api/**` 七页签）** 的接口、页面属性、请求参数、值域与字段；**严禁**与 `gic-compass`（库存罗盘 `/gic/api/**`）、`mpprofit-compass`（多平台利润 `/mpp/api/**` + `/scs/api/**`）互相套用接口 / 字段 / 枚举 / 参数校验 / 导出行为。
> - **C 是预估毛利、D 是结算利润**，同一句「毛利」两边数字必然不同，结论旁必须写明口径。
> - 两条红线：① 专家运行时**禁 SQL**，只走 HTTP 接口；② 业务 token 只存包外 `~/.dsh/yecai-center/yecai-runtime-token.local`，绝不进包 / zip / 日志 / 交付物；JEV apiKey 为非明文载体、运行时零回显。
> - **取数通道唯一**：`yecai_secure_call.py api --host datacenter --path /mpf/api/...`（须加 `MSYS_NO_PATHCONV=1`）；mpf 取不到 → 如实回报「取数未完成」，**不得换源兜底**（nexus / ratel 旧通道已物理移除）。
> - 认证失效是 **HTTP 200 + 业务码 `9999` + 中文「登录失效」**，不是 401；此时停下、提示用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure）。
## 意图识别卡（速查 · 路由层）

> 下方 §1 是同一张卡的详细展开版；本节供主理人「马上分辨用户问的是哪个业务功能」时优先读。

| 项 | 值 |
|---|---|
| 所属 tab | **费用项目映射（第 8 个 tab）** |
| **归属键** | `/mpf/api/fee-item/**`（二级路径 `fee-item` 唯一） |
| 典型问法 / 关键词 | 平台费用项 / 易仓费用项映射；n:1 配对与取消配对；费项归类为收入 / 支出；导出平台费项 / 易仓费项；**添加费项 / 新建费项 / 导入费项 / 批量导入费项 / 费项配对 / 取消配对（均为写操作，见 §6）** |
| 易混淆点 | ★ 与 **C 域「多平台利润-线下费用」完全不同**：那边是 `/mpp/api/custom-fee/**`（`save-fee-item`、`M_` 开头、30 上限、导入模版），本 tab 是 `/mpf/api/fee-item/**`（含四块写操作，只认前缀）；`query-select-list` 的 `optionType` 编号是**各接口局部**的，严禁跨接口套用；「平台费项」「易仓费项」是两个视图，查询条件不同；`init-fee-item` 已改定时任务，运行时**不应主动调用** |
| 与相邻 tab 边界 | vs 七页签（查结算利润结果 vs 本 tab 查费项字典映射）；vs C 域线下费用（见上）；vs 第 6 tab 导入账单（`/mpf/api/report-import/upload`，不是费项导入） |

**承载代表**：`yecai-settle-representative`（陆清源）—— `settle` / `both_settle` 只派他，**不得派盈致明**。

**挂起项**：**§6 四块写操作已集成**（添加费项 / 导入费项 / 配对 / 取消配对）；文中仍标注「待确认 / 挂起 / 未实测」的条目**不作运行时结论**，遇到时如实说明未验证，不替用户拍板、不改路由脚本。


## 1. 功能定位与归属键（意图识别卡）

| 项 | 值 |
|---|---|
| 所属业务域 | **D / 结算利润 set***tle（`settle-compass`），归属键 `/mpf/api/**` |
| 菜单 tab | 「费用项目映射」，是结算利润七页签之外的**第 8 个 tab**（店铺 / SellerSKU / 仓库SKU / 负责人 / 订单汇总 / 结算报告 / **费用项目映射**） |
| 归属接口前缀 | **`/mpf/api/fee-item/**`** —— 这是分辨本功能的硬键，不能只看名字 |
| 页面前端 | `settlement-profit.eccang.com`（结算利润独立前端） |
| 数据域名 | `datacenter.eccang.com`（与 C 多平台利润 mpp 同域，但路径前缀不同） |
| **典型问法/关键词** | 费用项映射、平台费项、易仓费项、费项配对、配对状态、已配对/未配对、费用类型、核算维度、取值来源、数据状态、费项别名、报告名、平台补贴费归到哪个易仓费项、n:1 归类、收入/支出归类；**添加费项 / 新建费项 / 保存费项 / 导入费项 / 批量导入费项 / 费项导入结果 / 配对 / 取消配对 / 恢复未配对（写操作，§6）** |
| **易混淆点** | ① **与 C「多平台利润-线下费用」的「费用项设置」完全不同**：C 是 `/mpp/api/custom-fee/**`（`save-fee-item` / `fee-item-list`），本功能是 `/mpf/api/fee-item/**`，同名「费用项 / 添加 / 导入」必须靠前缀区分；② 与 C 的 `select-list` 值域接口也不同（本功能是 `query-select-list`）；③ YApi 项目 1167 **未收录本功能任何接口**（17 个接口全是七页签查询/汇总/详情），本功能全靠生产实测；④ **写操作仍归本 tab**（`fee-item/save-platform-fee-item` 等），不新增第 9 个 tab / 专家 / 路由值，也不串到第 6 tab 的导入账单 |
| **与相邻 tab 边界** | 七页签查的是「结算利润结果数据」；本 tab 查的是「费项字典与映射关系」（元数据/配置），不产出利润金额。用户问「结算利润多少」→ 七页签；问「费项怎么归类/配对/字典」→ 本 tab |

---

## 2. 核心业务模型（用户口径 + 实证）

- **两个子视图**：`平台费项`（radio value `0`，默认） / `易仓费项`（radio value `1`）。
- **平台费用项**（Platform Fee Item）：平台结算报告里**每个原始费用项**，与平台费用**一一对应**。字段带 `平台`、`来源`（哪种结算报告）、`别名`、`报告名`、`描述`。编码形如 `PTStiktok0019`、`PTSsemitemu0001`。
- **易仓费用项**（EC Fee Item）：易仓统一归类的费项目标，编码形如 `FX068`（退款管理费）、`FX005`（平台补贴费）、`FX010`（促销折扣-退款）。
- **★ n:1 关系（用户明确补充，生产数据实证）**：多个平台费项 → 配到**同一个**易仓费项。
  - 实证：`FX005 平台补贴费` 同时被 `PTSsemitemu00011` 与 `00013` 映射；`FX010 促销折扣-退款` 被 `00018`、`00019` 映射。
  - 表格里大量「-退款」行（`其他支出（订单级别）-退款`、`平台补贴费-退款`、`销售佣金-退款`…）都指向同一类易仓费项。
- **归类为收入/支出**：易仓费项按 `feeType` 归类。查询筛选口径有 **5 类**（平台收入 / 出库成本 / 税费 / 平台支出 / 线下费用）；**配对场景只有 3 类**（平台收入 / 税费 / 平台支出）——即用户说的「收入/支出」归类，不含系统内置的「出库成本」「线下费用」。
- **配对状态** `matchingStatus`：`0`=已配对、`1`=未配对（响应里未配对行值为 `1`）。

---

## 3. 接口清单（生产实测，11 个端点）

| 方法 | 端点（`/mpf/api/` 之后） | 用途 | 请求体要点 | 响应大小 |
|---|---|---|---|---|
| POST | `fee-item/query-select-list` | **一次性返回全部 8 组下拉值域**（本功能值域权威来源） | `{}` | 1606 |
| POST | `fee-item/query-platform-fee-item` | 平台费项主查询（分页） | 见 §4.1 | 13365 |
| POST | `fee-item/query-ec-fee-item` | 易仓费项主查询（分页） | 见 §4.2 | 9445 |
| POST | `fee-item/init-fee-item` | 初始化（**已改为定时任务**，见 §8） | `{}` | 165 |
| POST | `fee-item/get-platform-fee-item-edit-dropdown-list` | 「添加费项」弹窗下拉值域 | `{}` | 622 |
| POST | `fee-item/get-platform-fee-item-match-dropdown-list` | 「配对」弹窗下拉值域（**含易仓费项全量 60 项**） | `{}` | 3137 |
| POST | `upload-record/upload-record` | 批量导入记录查询 | `{"uploadType":"platformFeeItem","pageNo":1,"pageSize":20}` | 182 |
| GET | `common/settlement/status/list` | 结算状态值域（通用） | — | 263 |
| POST | `user-account/queryPage` / `queryTotal` | 店铺/账号下拉（hub 通用） | 382 | 1488/540 |

**初始化链路（切 tab 时触发，顺序）**：`hub/api/page-columns/getConfig` → `hub/api/search-condition/get-view-plan-list`（默认视图） → `mpf/api/fee-item/query-select-list` → `mpf/api/fee-item/init-fee-item` → `hub/api/common/select/list` → 主查询。

**★ 关键规律**：**点开任何查询条件下拉都不触发新接口**，全部值域来自初始化时的 `query-select-list` 一次性返回，前端纯渲染。这与 C「多平台利润-线下费用」一致（下拉无独立接口、纯前端过滤）。

---

## 4. 查询条件全表（每个条件已逐个点开验证）

### 4.1 「平台费项」视图

请求体（485 字符，实测）：
```json
{"pageNo":1,"pageSize":20,
 "selectOptionsConditionList":[
   {"selectType":"platform","selectValue":[]},
   {"selectType":"oriSource","selectValue":[]},
   {"selectType":"matchingStatus","selectValue":[]},
   {"selectType":"feeType","selectValue":[]},
   {"selectType":"accountDimension","selectValue":[]}],
 "inputOptionsConditionList":[{"inputType":"platformFeeItemAlias","inputValue":[]}],
 "timeCondition":{"timeType":"createTime","startTime":"","endTime":""},
 "sortField":"ecUpdateTime","sortOrder":"desc"}
```

| 查询条件 | 字段 selectType | 控件 | 值域（optionType） | 可选值 | 验证方式 |
|---|---|---|---|---|---|
| **平台** | `platform` | 多选下拉（含「全选」+ 搜索框 + 取消/确定） | `7` | `amazon` / `semitemu` / `tiktok` | 截图实锤 |
| **配对状态** | `matchingStatus` | 多选下拉 | `5` | `已配对(0)` / `未配对(1)` | 截图实锤 |
| **费用类型** | `feeType` | 多选下拉 | `1` | `平台收入` / `税费` / `平台支出`（**仅 3 类**） | 截图实锤 |
| **平台费项别名** | `platformFeeItemAlias`（inputType） | 带联想输入框 `combobox[has-submenu]` | — | 联想字段 4 个：`平台费项别名` / `平台费项报告名` / `平台费项描述` / `操作人`；自然语言输入自由文本 | 截图实锤 |
| **来源** | `oriSource` | 请求体固定带槽位（表格「来源」列） | `6` | `Semitemu结算报告` / `TikTok结算报告` / `系统内置字段` | 值域实锤，控件落点待确认（§8） |
| **核算维度** | `accountDimension` | 请求体固定带槽位（表格「核算维度」列） | `2` | `店铺` / `订单` | 值域实锤，控件落点待确认（§8） |
| **默认视图** | — | 按钮（eye 图标） | — | 来自 `hub/api/search-condition/get-view-plan-list` | 初始化链路实锤 |
| **时间条件** | `timeCondition.timeType=createTime` | 时间范围 | — | `startTime` / `endTime` | 请求体实锤 |
| **排序** | `sortField` / `sortOrder` | 表头点击 | — | 默认 `ecUpdateTime desc` | 请求体实锤 |

表格列（响应字段，24 个）：`id` / `platformFeeItemCode`(编码) / `platformFeeItemAlias`(别名) / `platformFeeItemReportName`(报告名) / `platformName` / `platformCode` / `region` / `site` / `businessModel` / **`oriSource`(来源)** / `feeItemDescription` / `ecCreateTime` / `ecUpdateTime` / `operatorUserId` / `operatorUserName` / **`matchingStatus`(配对状态)** / `ecFeeItemId` / `ecFeeItemCode` / `ecFeeItemName`(配到的易仓费项) / `feeType` / `accountingDimension` / `canInit` / `orderDetailFeeName` / `relatedBill`。
> 未配对行：`ecFeeItemId/Code/Name`、`feeType`、`accountingDimension` 全为 `null`，表格显示 `--`；`matchingStatus=1`。
> 实测分页：`total=178`、`pageSize=20`。

### 4.2 「易仓费项」视图

请求体（429 字符，实测）：
```json
{"pageNo":1,"pageSize":20,
 "selectOptionsConditionList":[
   {"selectType":"feeType","selectValue":[]},
   {"selectType":"accountDimension","selectValue":[]},
   {"selectType":"valueSource","selectValue":[]},
   {"selectType":"dataStatus","selectValue":[]}],
 "inputOptionsConditionList":[{"inputType":"ecFeeItem","inputValue":[]}],
 "timeCondition":{"timeType":"createTime","startTime":"","endTime":""},
 "sortField":"ecUpdateTime","sortOrder":"desc"}
```

| 查询条件 | 字段 selectType | 值域（optionType） | 可选值 | 验证方式 |
|---|---|---|---|---|
| **费用类型** | `feeType` | `8` | `平台收入` / `出库成本` / `税费` / `平台支出` / `线下费用`（**5 类**） | 截图实锤 |
| **核算维度** | `accountDimension` | `2` | `店铺` / `订单` | 截图实锤 |
| **取值来源** | `valueSource` | `3` | `结算报告` / `线下费用导入` / `多平台利润` | 截图实锤 |
| **数据状态** | `dataStatus` | `4` | `启用(0)` / `禁用(1)` | 截图实锤 |
| **易仓费项** | `ecFeeItem`（inputType） | — | 带联想输入框（联想字段待确认，§8） | VOM 实锤 |
| 默认视图 / 时间 / 排序 | 同 4.1 | — | — | 请求体实锤 |

表格列（响应字段，17 个）：`id` / `ecFeeItemCode`(编码) / `ecFeeItemName` / `feeType` / `accountingDimension` / `valueSource` / `ecFeeItemStatus`(数据状态) / `feeItemDescription` / `ecCreateTime` / `ecUpdateTime` / `operationSource`(操作来源：内置) / `lastOperatorUserId` / `lastOperatorUserName` / `operatorUserId` / `operatorUserName` / `propertyName` / `canInit`。
> 实测分页：`total=66`、`pageSize=20`。样例 `FX068 退款管理费 / 平台支出 / 订单 / 结算报告 / 启用`。

### 4.3 ★ 两视图差异（最易套错）

| 维度 | 平台费项 | 易仓费项 |
|---|---|---|
| 主查询 | `query-platform-fee-item` | `query-ec-fee-item` |
| 条件数 | 5 个 selectType + 1 个 inputType | 4 个 selectType + 1 个 inputType |
| radius 值 | `0` | `1` |
| **同名 `feeType` 值域不同** | **`optionType=1` 仅 3 类**（平台收入/税费/平台支出） | **`optionType=8` 共 5 类**（多「出库成本」「线下费用」） |
| 独有条件 | `platform` / `oriSource` / `matchingStatus` | `valueSource` / `dataStatus` |
| 独有列 | 别名/报告名/平台/来源/配对状态/配到的易仓费项 | 取值来源/数据状态/操作来源 |
| total | 178 | 66 |

---

## 5. 值域字典 `query-select-list`（8 组 optionType，body `{}`）

| optionType | 值域 | 挂到哪个查询条件 |
|---|---|---|
| `1` | 平台收入 / 税费 / 平台支出 | **平台费项-费用类型**（配对场景同此 3 类） |
| `2` | 店铺 / 订单 | **核算维度**（两视图共用） |
| `3` | 结算报告 / 线下费用导入 / 多平台利润 | **易仓费项-取值来源** |
| `4` | 启用(`0`) / 禁用(`1`) | **易仓费项-数据状态** |
| `5` | 已配对(`0`) / 未配对(`1`) | **平台费项-配对状态** |
| `6` | Semitemu结算报告 / TikTok结算报告 / 系统内置字段 | **平台费项-来源 oriSource** |
| `7` | amazon / semitemu / tiktok | **平台费项-平台** |
| `8` | 平台收入 / 出库成本 / 税费 / 平台支出 / 线下费用 | **易仓费项-费用类型** |

> **注意没有 `optionType=9`**。8 组正好覆盖两视图全部下拉。

### ★★ 极重要：`optionType` 编号是「各接口局部」的，严禁跨接口套用

| 接口 | optionType=1 | =2 | =3 | =4 |
|---|---|---|---|---|
| `query-select-list`（查询值域） | 费用类型(3类) | 核算维度 | 取值来源 | 数据状态 |
| `get-platform-fee-item-edit-dropdown-list`（添加弹窗） | **平台**(amazon/semitemu/tiktok) | 空占位 | 空占位 | 空占位 |
| `get-platform-fee-item-match-dropdown-list`（配对弹窗） | 费用类型(3类) | **易仓费项全量 60 项** | **核算维度** | — |

三套接口都用 `optionType` 但语义完全不同 —— 组装请求/解析响应时必须按接口分别处理，不能凭编号复用。

---

## 6. 写操作（✅ 已集成 · 添加费项 / 导入费项 / 配对 / 取消配对）

> **集成声明**：本节四块写逻辑吸收自另一版本专家包的费用项目映射契约，**只归纳逻辑、不新增专家 / Agent / Skill / 路由值 / 调用脚本**，归属仍是本第 8 tab、仍由陆清源承接。全链路统一 `datacenter.eccang.com` + `/mpf/api/fee-item/**`，`--host datacenter` 直达，**无第二套 host / 凭据 / 环境基址**。HTTP 一律走 `yecai_secure_call.py`（`api` 走 JSON、`upload` 走通用 multipart），⛔ 不自拼 curl、不碰 SQL。

### 6.0 四个动作的意图识别（写操作也归本 tab）

| 用户说法 | 动作 | 归属键 | 是否写 |
|---|---|---|---|
| 「添加费项 / 新建一个平台费项 / 保存费项」 | `save-platform-fee-item` | `/mpf/api/fee-item/**` | ✅ |
| 「导入费项 / 批量导入平台费项 / 费项导入模板 / 导入结果」 | `upload-platform-fee-item` | 同上 | ✅ |
| 「把 XX 费项配到 XX 易仓费项 / 费项配对 / 批量配对」 | `match-ec-fee-item` | 同上 | ✅ |
| 「取消配对 / 恢复未配对 / 撤销配对」 | `cancel-match-ec-fee-item` | 同上 | ✅ |

> ★ 与 **C 域「多平台利润-线下费用」**（`/mpp/api/custom-fee/**`，`save-fee-item`、`M_` 编码、30 上限、店铺/仓库SKU 两份导入模版）严格区分：本 tab 是 `/mpf/api/fee-item/**`、`PTS`/`PTC`/`FX` 编码、n:1 配对。同名「费用项 / 添加 / 导入」**只认网关前缀**，不得串到 `profit` → 盈致明。

### 6.1 接口全貌（13 个：6 只读 + 6 写 + 1 上传）

| 类型 | 接口（`/mpf/api/fee-item/` 之后） |
|---|---|
| 只读 6 | `query-platform-fee-item`、`query-ec-fee-item`、`query-unmatched-count`、`query-select-list`、`get-platform-fee-item-edit-dropdown-list`、`get-platform-fee-item-match-dropdown-list` |
| 写 6 | `init-fee-item`、`clear-init-fee-item-cooldown`、**`save-platform-fee-item`**、**`match-ec-fee-item`**、**`cancel-match-ec-fee-item`**、`delete-custom-platform-fee-item` |
| 上传 1 | **`upload-platform-fee-item`**（multipart） |

**四块动作的真实提交契约**（写入口全部已实测可用，返回体均为受理回执）：

| 动作 | 请求体要点 | 实测返回 | 副作用 | 可逆性 |
|---|---|---|---|---|
| **添加费项** `save-platform-fee-item` | 别名 / 报告名 / 平台 / 来源 / 描述，**不带 `id` = 新建**；带 `id` = 更新 | `{"success":"success","message":"保存成功"}` | 新增 1 条，编码前缀 `PTC`（自建）；带 id 则改别名/描述 | 新建可用 `delete` 删；更新可再 `save` 回原值 |
| **导入费项** `upload-platform-fee-item` | multipart：`--file <模板.xlsx>` + `--fields` 文本字段（逐字 JSON） | 受理回执 + 批次信息 | 按模板批量新增/更新平台费项 | 看失败报告；**导入是写操作，须二次确认** |
| **配对** `match-ec-fee-item` | `{"ids":[id],"feeType":"平台收入","ecFeeItemName":"平台补贴费"}` | `{"success":"success","message":"配对成功"}` | `matchingStatus` 1→0，写入 `ecFeeItem*` | 可 `cancel-match` 撤销 |
| **取消配对** `cancel-match-ec-fee-item` | `{"ids":[id]}` | `{"success":"success","message":"费项已恢复未配对"}` | `matchingStatus` →1，`ecFeeItem*` 清空 | 可 `match` 恢复 |

★ **`match` 传的是 `feeType` + `ecFeeItemName`（中文名），不是 `ecFeeItemCode`**——传 code 不生效。批量动作把多个 `id` 放进 `ids` 即可，这正是 n:1 的写侧形态。

**调用形态（本包脚本口径，勿照搬其它版本）**：
```bash
# JSON 写动作（api 子命令）
MSYS_NO_PATHCONV=1 python yecai_secure_call.py api --host datacenter \
  --path /mpf/api/fee-item/match-ec-fee-item \
  --body '{"ids":[<id>],"feeType":"平台收入","ecFeeItemName":"平台补贴费"}'

# 导入费项（upload 通用 multipart，本包脚本无 --allow-write 参数）
MSYS_NO_PATHCONV=1 python yecai_secure_call.py upload --host datacenter \
  --path /mpf/api/fee-item/upload-platform-fee-item \
  --fields '{}' --file <模板.xlsx>
```

### 6.2 两个弹窗值域（写前必取，页面属性 + 实测）

| 接口 | 页面落点 | 返回 | 关键规律 |
|---|---|---|---|
| `get-platform-fee-item-edit-dropdown-list` | 「添加费项」弹窗 | 4 组，**只有 `optionType=1` 有内容**（21 个平台值域，如 `amazon`/`ebay`/`tiktok`）；`2`/`3`/`4` 是 SQL `union` 的 null 占位 | 别对空组做非空判断；body 可带 `platformCode` 过滤 |
| `get-platform-fee-item-match-dropdown-list` | 「配对」弹窗 | 3 组：`1`=费用类型(3 类)、`2`=**可配的易仓费项中文名**、`3`=核算维度(店铺/订单) | body `{"feeType":"平台收入","accountingDimension":"订单"}` 两个都可选；不传维度时 `1` 给全部 3 类，传了则**先按维度过滤再取实际出现过的 `feeType`**，不同维度下可选费用类型集合不同 |

★ 底层硬编码 `fee_type not in ('销/退货量','出库成本','线下费用')` 且 `value_source = '结算报告'` —— **只有「结算报告」来源的易仓费项可被匹配**，线下费用导入 / 多平台利润来源的费项不在候选里。这与 §5 的 `optionType=1`(3 类) / `=8`(5 类) 两套费用类型严格呼应。

### 6.3 配对体检 `query-unmatched-count`（写前写后都要查）

```
POST /mpf/api/fee-item/query-unmatched-count    body: {}
```
- 返回 `DataResult<Long>`，`data` 就是当前公司 `matchingStatus=1` 的平台费项数量；**不带时间参数**，是配置快照而非期间统计。
- 页面用途（Controller 注释原文）：「供订单汇总页**强提示**使用」。
- **用法**：出任何结算利润结论前先查一次；非 0 就在报告里写「有 N 个平台费项未配对，损益口径可能不完整」。配对 / 取消配对前后各查一次，是证明配置生效的**唯一数字证据**。
- 未配对费项在结算时金额落到店铺 / SKU / 负责人的 `otherUnKnownType`、订单汇总的 `otherUnKnownTypeTotal`。这个数突然变大 = 有新费项在跑金额。

### 6.4 配套红线（与四块动作同源，必须一并遵守）

1. ⛔ **`delete-custom-platform-fee-item` 不校验「自定义」**：接口名写着 custom，但代码里**没有** `canInit` / 编码前缀 / 系统标识校验，传 `PTS*` 系统内置费项的 `id` 照样删除、**不可恢复**。删后带原 `id` 恢复报「系统异常」；不带 id 重建又会撞上 §6.5 的字符校验（系统别名/报告名含 `/` `[` `]` `%`），任何 HTTP 接口都重建不了，只能后端改 `del_flag`。👉 **任何情况下不要对 `query-platform-fee-item` 查出来的现有记录调 delete**；只有自己刚 `save` 出来的 `PTC` 自定义费项才可删，删前留存单条 24 字段快照。
2. ⛔ **严禁拿存量数据做「预期被拒绝」的破坏性测试**：要验证接口行为，用自建 `PTC` 数据探路，不要用真实系统费项试。
3. ⚠️ `save-platform-fee-item` 会校验别名 / 报告名，`/`、`[`、`]`、`%` 等被判「不支持的特殊字符」；**校验只作用于新写入、不追溯存量**，这是 1 不可逆的技术原因。
4. ⚠️ **`init-fee-item` 是空壳**：方法体只剩 log 和固定返回串，真实逻辑整段被注释；返回 200 + 「初始化任务除线下费用外改为定时任务执行，无需进入页面手动调用」**极易被误判为初始化成功**。运行时不应主动调用，更不能把它当编辑结果回传。`clear-init-fee-item-cooldown` 只删 Redis 冷却 key，无破坏。
5. ✅ **`match` ↔ `cancel-match` 是唯一可安全回滚的一对**：`matchingStatus=0, ecFeeItemCode=FX005` → cancel → `1, null` → match(`feeType=平台收入`, `ecFeeItemName=平台补贴费`) → 回到 `0, FX005`。

### 6.5 写操作三道闸 + 二次确认

**先取值域 → 关键字段全命中 `optionValue`（配对弹窗的 `ecFeeItemName` 是中文名且 `optionValue==optionLabel`）→ 提交前二次确认**。执行前必须向客户说清三件事：**改哪条记录、改成什么值、能不能退回来**；可逆的先存快照再改，不可逆的（`delete`）把影响面讲明并等用户点头。

### 6.6 ★ 编辑结果回传（受理回执 ≠ 结果，缺一项即未交付）

`{"success":"success","message":"保存成功"}` 只是受理回执。客户要的是「改成了什么、有没有生效、能不能退回来」：

| # | 必回传 | 取值来源 |
|---|---|---|
| 1 | 接口名 + 目标 `id` + `platformFeeItemCode` / 平台 | 请求原文 + `query-platform-fee-item` |
| 2 | **字段 before → after** | 改前快照 vs 改后重查（别名 / 报告名 / 描述 / `matchingStatus` / `ecFeeItemCode` + `ecFeeItemName`） |
| 3 | 回查 `ecUpdateTime` + `operatorUserName` | `query-platform-fee-item`（证明落库） |
| 4 | **配对体检前后值** | `query-unmatched-count`（如 15 → 14） |
| 5 | 影响面 | 该平台条数 / 公司总条数变化；配对变更写清金额后续归入或移出 `otherUnKnownType` |
| 6 | **可回退方式** | `save` 类 = 再 save 原值；配对类 = 反向接口；`delete` = 不可逆 + 删前快照 |

回传示例：`match` →「`matchingStatus` 1 → 0，`ecFeeItemCode=FX005`（平台补贴费）；未配对 15 → 14；`cancel-match` 可退回」；`cancel-match` →「`matchingStatus` 0 → 1，`ecFeeItem*` 已清空；未配对 14 → 15；金额下次结算回到 `otherUnKnownType`」。

### 6.7 导入费项的结果交付

批量导入弹窗提示「仅支持 xls、xlsx，≤20MB；数据连续不可有空行；黄底及带*必填」，下方「文件导入结果」表**仅保留近 7 天**。查记录仍走 `upload-record/upload-record`（`/mpf/api/upload-record/upload-record`，单一端点）：

```
{"uploadType":"platformFeeItem","pageNo":1,"pageSize":20}
```
- **`uploadType` 是唯一硬条件**，`companyCode` 可省（后端按 token 当前公司取）；缺了就是 `total=0`，看起来像「从来没导入过」。
- 返回 17 字段，自带 `uploadFileUrl`（原文件）与 `mistakeReportFileUrl`（失败报告）两条签名 OSS 直链，直接 GET；`uploadStatus` `2`=完成 / `3`=异常。
- 回传：文件名 + 批次状态 + 总/成功/失败行数 + 原文件直链 + 失败报告直链 + 失败原因 TOP N + 可回退方式。**「上传成功 / 返回 200」不等于数据已生效**，必须回查 `query-platform-fee-item` 条数变化。

### 6.8 口径边界（不得夸大）

1. 配置变更**只影响后续结算**，不重算历史已结算数据；历史是否触发自动重算**尚未验证**，只能写「配置已更新，历史数据未重算（是否自动重算未证实）」，**不得承诺「利润马上会变」**。
2. 导入费项模板下载端点仍属挂起（§8.3），不伪造端点；`upload-platform-fee-item` 的**文本字段集合未逐项实测**，`--fields` 以页面实际表单为准。
3. 各手册标注「待确认 / 挂起」的条目不作运行时结论，如实说明未验证。

---

## 7. 自然语言 → 查询条件 意图识别卡（供以后路由）

| 用户说法 | 应落到的条件/动作 |
|---|---|
| 「TikTok / semitemu / amazon 的费项」 | 平台费项 → `selectType=platform`，`optionType=7` |
| 「已配对 / 未配对的费项」「哪些还没配」 | 平台费项 → `matchingStatus`（`0`/`1`，`optionType=5`） |
| 「平台收入的费项」「税费」「平台支出」 | **平台费项** `feeType` → `optionType=1`（3 类）；若用户说「出库成本/线下费用」→ 必须切**易仓费项** `feeType` → `optionType=8`（5 类） |
| 「店铺维度 / 订单维度的费项」 | `accountDimension`（`optionType=2`，两视图共用） |
| 「来源是 TikTok结算报告 / 系统内置字段」 | 平台费项 `oriSource`（`optionType=6`） |
| 「取值来源是结算报告 / 线下费用导入 / 多平台利润」 | 易仓费项 `valueSource`（`optionType=3`） |
| 「启用 / 禁用的易仓费项」 | 易仓费项 `dataStatus`（`optionType=4`） |
| 「查平台补贴费 / 服务费 / 佣金 的别名」 | 平台费项 `platformFeeItemAlias` 联想输入 |
| 「FX068 / 退款管理费」 | 易仓费项 `ecFeeItem` 联想输入 |
| 「把 XX 平台费项配到 XX 易仓费项」「批量配对」 | **写操作** → §6.0/§6.1 `match-ec-fee-item`（`ids` + `feeType` + `ecFeeItemName` 中文名）；先取 `get-platform-fee-item-match-dropdown-list`，须二次确认，回传 6 项 |
| 「取消配对」「恢复未配对」「撤销配对」 | **写操作** → §6.1 `cancel-match-ec-fee-item`（`{"ids":[id]}`），回传 `matchingStatus` 与未配对数前后值 |
| 「添加费项」「新建 / 保存一个平台费项」 | **写操作** → §6.1 `save-platform-fee-item`（不带 id = 新建，带 id = 更新）；先取 `get-platform-fee-item-edit-dropdown-list`，注意特殊字符校验 |
| 「批量导入费项」「费项导入结果」「费项导入模板」 | **写操作** → §6.1 `upload-platform-fee-item`（multipart）+ §6.7 `upload-record/upload-record`（`uploadType=platformFeeItem`）；模板下载端点仍挂起 |

---

## 8. 待确认项（如实挂起，不擅自拍板）

1. **`oriSource` / `accountDimension` 在平台费项视图的控件落点**：请求体固定带这两个 selectType 槽位、值域也有（optionType 6/2），但顶部表单只有 3 个可见下拉 + 1 个联想框；推测是**表头列筛选**或默认视图条件，未实测确认。
2. **易仓费项 `ecFeeItem` 联想浮层的可选字段**：未点开验证（平台费项的 4 个联想字段已实锤）。
3. **✅ 已解除（上传端点，§6.1/§6.7）**：真实 `multipart` 上传端点为 `upload-platform-fee-item`（`/mpf/api/fee-item/**`），走 `yecai_secure_call.py upload --host datacenter`；`upload-record/upload-record` 只是查导入记录（`uploadType=platformFeeItem`）。**剩余挂起**：该 multipart 的**文本字段集合未逐项实测**（`--fields` 以页面实际表单为准）、**导入费项模板下载地址未实测**、上传记录 17 字段在本 tab 的逐项映射未复核。
4. **✅ 已解除（提交端点，§6.1）**：`save-platform-fee-item` / `match-ec-fee-item` / `cancel-match-ec-fee-item` 的提交体与响应均已实测；写操作须三道闸 + 二次确认 + 编辑结果 6 项回传（§6.5 / §6.6）。原「本批只读弹窗、未提交」的调研态表述作废。
5. **下载/导出端点**：表格右上角下载图标未点开。
6. **`init-fee-item` 已改定时任务**：响应返回 `data:"初始化任务除线下费用外改为定时任务执行，无需进入页面手动调用"` —— 运行时**不应主动调用**该接口（与旧手册/代码档案里可能存在的「初始化必调」表述冲突，落手册时需同步更正）。
7. **YApi 项目 1167 未收录本功能**：17 个接口全是七页签查询/汇总/详情，费用项映射接口全部来自生产实测；若以后 YApi 补充，需重新核对。

---

## 9. 与其他功能/记忆的边界

- **vs C「多平台利润-线下费用」第 10 功能**：C 的费用项是 `/mpp/api/custom-fee/**`（`select-list` 给 10 组值域、`save-fee-item` 保存全量 `itemList`、`fee-item-list` 查已有、`M_` 开头、30 上限）；本功能 `/mpf/api/fee-item/**`（`query-select-list` 给 8 组、radio 双子视图、n:1 配对、编码 `FX`/`PTS`）。**同名「费用项」必须靠前缀分辨**。
- **vs 七页签**：七页签查结算利润结果（`/mpf/api/` 下 account/sellersku/warehouse/…），本 tab 查费项字典映射；归属键都是 `/mpf/api/**`，但二级路径 `fee-item` 唯一。
- **代码层对照**：第 39 批 `settle-mpf-codebase.md` 记过 `feeItemMatcher`（费项匹配）/ `PlatformFeeItemReconciler` R5（用户改过配对则保留不删）/ 报表导入 7 策略 —— 本档案是**生产实测契约层**，与代码实现层互补；R5 的「用户改过配对保留」正对应本功能「配对/取消配对」写操作。
