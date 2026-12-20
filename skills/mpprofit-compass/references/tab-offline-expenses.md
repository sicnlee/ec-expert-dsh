# C 多平台利润 · 线下费用 tab（「多平台利润-线下费用」功能契约）

> 【专家包内契约】本文是「多平台利润」业务下第 10 个业务功能 **「多平台利润-线下费用」** 的唯一运行时手册。
> 来源：查询侧由生产页面逐控件实测（`browser-skill` 抓包，2026-12-05）；写侧 / 配置侧 / 导入侧由业务方口述与两份 `.xls` 模版实体补齐（2026-12-06，**接口行为未经浏览器实测，见 §8**）。配置侧「保存费用项」全量 `itemList` 契约由业务方第35批补充（2026-12-06）；**第36批用户主动更正（2026-12-06 20:00）：保存端点为 `save-fee-item`，第35批写的 `select-list` 系地址笔误（§8 待确认 11 已闭环）**。
> 导出能力以 `export-contract.md` 与 SKILL.md 为准；本功能**没有导出 `exportType` 枚举**（详见 §7.4）。

> ## ⚠️ 归属隔离声明（最高优先级，用户点名）
> - 本功能是 **多平台利润（C / `mpprofit-compass`）· mpp 项目（`ec-saas-mpp`）** 的「线下费用」，前端菜单标签「线下费用导入」，页面 `#/offline-expenses/index`。
> - **★ 唯一判定键 = 接口前缀 `/mpp/api/custom-fee/**` + 菜单组归属**（报表 tab 下与「利润报表 / 市场归属设置 / 品类分析 / 线下费用导入」并列）。**以后其它业务也会叫「线下费用」，不能只看名字** —— 不是 `/mpp/api/custom-fee/**` 就不是本功能。
> - **不是** A/gic 库存罗盘的市场归属设置（`/gic/api/warehouse-market/**`）、**不是** C/scs 数据罗盘三页面（`/scs/api/**`）、**不是** mpp 店铺/SellerSKU 等利润报表的 `dimension` / `currencyCode` 口径。
> - 严禁把 `gic-*.md` 的任何结论、接口、字段、值域、token 套用到本功能；反之亦然。**AUD 在本功能（C/mpp）合法**，A/gic 的「AUD 9999 不可用」结论**禁止套用**。
> - 两条红线继承：① 运行时**禁 SQL**，只走 HTTP 接口；② token **因用户而异、绝不内置进专家包**，首次填写存包外 `~/.dsh/yecai-center/yecai-runtime-token.local`、后续由安全脚本内部读取，**过期（401 / 中文鉴权异常）必须停下、提示用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure）**。全文以 `{token}` 占位，不出现任何明文。

---

## 0. 意图识别卡（★ 目标：一开口就能分辨）

| 项 | 值 |
|---|---|
| 所属业务 | **多平台利润（C）** → `yecai-profit-representative`（盈致明） |
| 所属子项目 | **mpp**（`/mpp/api/**`，与 Yapi 1134 同域），**不是 scs、不是 gic** |
| 功能名 | **多平台利润-线下费用**（与以后其它业务的同名「线下费用」区分） |
| 判定键 | **`/mpp/api/custom-fee/**`** + 菜单组「线下费用导入」 |
| 页面 | `https://home.eccang.com/entry/E6M42Q/ERP/xproject#/offline-expenses/index` |
| 网关 host | `https://datacenter.eccang.com` |
| 请求头 | `Content-Type: application/json` + `x-access-token: {token}` + `x-project-token-v2: {token}`（两值相同 = 用户填的 token）。**唯一例外**：批量导入 `upload` 为 multipart/form-data（§6.3） |
| 全部方法 | **POST + JSON**；唯一例外 `upload`（multipart） |
| 能力性质 | 查询 **＋ 写操作（添加 / 费用项设置 / 批量导入 / 批量删除）** —— 与前 9 大只读报表分析功能不同（本功能是第 10 个业务功能） |

**典型问法 / 关键词**：线下费用、线下费用导入、添加费用 / 新增线下费用、批量导入费用 / 批量导入线下费用、导入模版 / 按模版填写、上传费用文件、店铺维度导入 / 仓库SKU维度导入、费用项 / 自定义费用项 / 费用项设置、费用维度、分摊状态（待分摊·分摊中·已分摊）、重算状态、分摊规则（按销售额占比·按销量占比）、分摊时间维度（创建·发货·付款 / 月·天）、费用发生日期、费用总金额（支出负数）、分摊、币种、费用日志（`erp log`）、费用下载（`erp download`）、批量删除费用。

**★ 易混淆点（「马上分辨」的核心）**
1. **同名不同功能**：本功能是「**录入 / 分摊 / 管理线下费用并查询**」；不是库存罗盘的市场归属设置，不是 mpp 利润报表的 `dimension` / `currencyCode` 口径。**先按接口前缀定位**。
2. **「费用项」≠「平台费用项映射」**：本功能 `feeItem` 是**自定义费用项 9 项**（`M_01`…`M_09`），来自 `/mpp/api/custom-fee/select-list`；与钉钉「费用项目映射」/ `custom-fee-item/list`（平台费用项）**无关，严禁套用**。
3. **「费用维度」只有 2 项**（店铺 / 仓库SKU），不是 mpp 报表的 `dimension`（`market` / `productStyle` / `category` …）那套。
4. **「分摊状态」查询参数叫 `sharesStatus`（复数）**，响应行字段才叫 `shareStatus`（单数）；另有「重算状态 `rerunStatus`」列但**查询区无对应下拉，别臆造**。
5. **导入接口字段叫 `costType`，不叫 `feeDimension`**：查询 / 表单里叫 `feeDimension`，导入接口里叫 `costType`，**取值相同**（`user_account` / `warehouse_sku`）但字段名不同，别拼错。
6. **`select-list` 一次性返回 10 组值域，但只有 6 组是查询条件下拉**：另 4 组（`shareTimeDimension` / `shareTimeType` / `logType` / `currency`）属**添加费用弹窗 / 日志**，不是查询条件下拉。
7. **币种 6 项含 AUD 合法**（C/mpp）；A/gic 的 AUD 9999 结论**不适用**于此。

**与相邻 tab / 功能边界**
- ≠ 库存罗盘概览筛选（`/gic/api/inventory-common/*`）；≠ 市场归属设置（`/gic/api/warehouse-market/**`）→ 走 `stock`。
- ≠ C/scs 品类分析 / 销售排行榜 / 销售日历（`/scs/api/**`）→ 走 `profit` 但判为 scs。
- ≠ mpp 店铺 / SellerSKU / 仓库SKU / 运营负责人 / 订单统计 / RMA 六 tab（虽同属 mpp，但**参数组装与校验完全不同，严禁套用 `api-contract.md` 的六 tab 组装坑表**）。
- ≠ mpp 15 项导出枚举（`/hub/export/**`）、scs 6 项导出枚举（`/mfc/export/**`）：**本功能没有 `executeExport` 导出**，文件下载走 `erp download` / `upload-fee-task-template`（§8 待确认）。

---

## 1. 接口总表（本功能全部端点）

| # | 接口 | 触发时机 | body | 用途 |
|---|---|---|---|---|
| 1 | `POST /mpp/api/custom-fee/select-list` | **页面初始化**（一次） | `{}` | **一次性返回全部 10 组下拉值域**（§2.2）；添加费用弹窗「店铺」选值也复用此接口 |
| 2 | `POST /mpp/api/custom-fee/query-by-page` | 初始化 / 搜 索 / 重 置 / 分页 | 见 §2.3 | 列表查询 |
| 3 | `POST /mpp/api/custom-fee/fee-item-list` | 点「费用项设置」弹窗 | `{}` | 自定义费用项配置列表（含 `costItemId` / `costItemDesc` / `isCanDelete`） |
| 4 | `POST /mpp/api/custom-fee/upload-fee-task-template` | 「批量导入」→ **先问维度**后拉模版 | `{"costType":"user_account"}` / `{"costType":"warehouse_sku"}` | 返回导入模版给客户填写（§6） |
| 5 | `POST /mpp/api/custom-fee/upload` | 客户填好模版后上传 | `costType` + `file`(binary)，**multipart** | 导入线下费用；成功后须**自动校验导入结果**（§6） |
| 6 | `POST /mpp/api/custom-fee/save-fee-item` | 「费用项设置」点「确 定」 | `{"itemList":[...]}` | **保存自定义费用项（全量提交）**：`fee-item-list` 查回的全部已有项 + 新加项拼成完整 JSON（§5.1）。★ **与 #1 `select-list`（查询值域）是不同 path，勿混用** |
| 公共 | `POST /hub/api/data-task/get-task-max-update-time` ×3 | 初始化并行 | — | 通用数据更新时间，**非本功能核心** |

> 统一返回外壳 `{"code":"200","message":"true","data":...,"timestamp":...,"copyright":"ECCANG","requestId":...}`；`query-by-page` 的 `data = {records[], pageNo, pageSize, total}`。业务失败 `code=eccang.error.code.9999`、中文 `message`、`data=null`（HTTP 仍可能 200）。

**★ 下拉接口结论（用户点名要记）**：查询区 **6 个下拉没有任何独立下拉接口**，全部由 `select-list` 一次性返回、前端按 `optionType` 分发；**展开下拉 / 下拉内输入搜索 / 切换时间类型，实测均 0 新增请求**（纯前端过滤）。唯一独立下拉接口是「费用项设置」弹窗的 `fee-item-list`。

---

## 2. 查询侧（生产逐控件实测）

### 2.1 6 个查询条件

页面查询区共 **6 个条件控件**，均为「多选下拉 + 全选」形态；日期另有起止输入框。

| # | 控件 | 组装位置 | `selectType` | 值源 `optionType` | 值个数 | 支持的值 |
|---|---|---|---|---|---|---|
| 1 | **店铺账号** | `selectOptionsConditionList[0]` | `userAccount` | `userAccount` | 556（去重） | **动态值域**，取 `optionValue`（如 `alibaba_test_01`、`300082_BE`→`EC_BE_300082`）；由 `select-list` 运行时返回 |
| 2 | **费用项** | `[1]` | `feeItem` | `feeItem` | 9 | `M_01`=M_店铺成本、`M_02`=M_仓库成本、`M_03`=M_测试、`M_04`=M_网红推广费、`M_05`=M_营销活动、`M_06`=M_税费、`M_07`=M_仓储操作费、`M_08`=M_尾程附加费、`M_09`=M_RMA退货 |
| 3 | **费用维度** | `[2]` | `feeDimension` | `feeDimension` | 2 | `user_account`=店铺、`warehouse_sku`=仓库SKU |
| 4 | **分摊状态** | `[3]` | `sharesStatus` | `sharesStatus` | 3 | `0`=待分摊、`1`=分摊中、`2`=已分摊 |
| 5 | **费用发生日期** | `[5]` = `timeType` + `timeCondition` | `timeType` | `timeType` | 2 | `operateTime`=操作时间、`feeOccurTime`=费用发生日期（**默认**）；另带「开始日期 / 结束日期」→ `timeCondition.startTime` / `endTime` |
| 6 | **操作人** | `[4]` | `operator` | `operator` | 37 | **动态值域**，`optionValue`=用户 ID 字符串（如 `220588`→`ECCANG`）；由 `select-list` 运行时返回 |

> 控件 1/6 的下拉带「搜索」框（实测输入不发请求，前端过滤）；1~4、6 均带「全选」复选框。
> **筛选值必须取 `optionValue`，不是 `optionLabel`**；用户给中文名要先反查 `optionValue`。
> 动态值域（556 + 37 项）**随公司/账号变化，不写死进专家包**；每次进页面先调 `select-list` 取当前值域再用。

### 2.2 `select-list` 值域结构（10 组，仅前 6 组为查询条件下拉）

```json
{"code":"200","message":"true","data":[
  {"optionType":"userAccount","selectVoList":[{"optionLabel":"alibaba_test_01","optionValue":"alibaba_test_01"}, ...]},
  {"optionType":"feeItem","selectVoList":[...9 项...]},
  ... 共 10 组 ...
]}
```

- 每组 `selectVoList[] = {optionLabel, optionValue}`；`select-list` body `{}`，返回约 65 KB。`userAccount` 原始 1108 项 / 去重 **556**，`operator` 37 项，其余为固定枚举。
- **另外 4 组（不是查询条件下拉，别混）**：

| `optionType` | 值 | 用途 |
|---|---|---|
| `shareTimeDimension` (3) | `create_time`=创建时间、`ship_time`=发货时间、`paid_time`=付款时间 | 添加费用弹窗「分摊时间维度·第一框」 |
| `shareTimeType` (2) | `month`=月、`day`=**天** | 添加费用弹窗「分摊时间维度·第二框」 |
| `logType` (3) | `1`=添加、`2`=更新、`3`=删除 | 「erp log」操作日志类型（按语义对应，未逐一实测） |
| `currency` (6) | `RMB` / `USD` / `EUR` / `GBP` / `JPY` / `AUD` | 费用币种（列表行 `costCurrencyCode`） |

### 2.3 `query-by-page` 组装体（初始化 / 空条件，逐字）

```json
{
  "selectOptionsConditionList": [
    {"selectType":"userAccount",   "selectValue":[]},
    {"selectType":"feeItem",       "selectValue":[]},
    {"selectType":"feeDimension",  "selectValue":[]},
    {"selectType":"sharesStatus",  "selectValue":[]},
    {"selectType":"operator",      "selectValue":[]},
    {"selectType":"timeType",      "selectValue":["feeOccurTime"]}
  ],
  "timeCondition": {"timeType":"feeOccurTime","startTime":"","endTime":""},
  "pageNo": 1, "pageSize": 20
}
```

- 6 项 `selectOptionsConditionList` **固定全带**，未选为 `[]`；`timeType` 默认 `["feeOccurTime"]`。
- `timeCondition.timeType` 与 `selectOptionsConditionList` 里的 `timeType` **联动**（切换「操作时间」时两处一起变 `operateTime`）。
- 「搜 索」「重 置」都发 `query-by-page`；**实测空条件搜 索与初始化 body 完全一致**。
- ⚠️ **本功能不套用 mpp 六 tab 的 `SearchConditionDto`**：没有 `currencyCode` / `viewType` / `dimension` / `sortField` / `pageTotalType` / `inputOptionsConditionList`，`timeCondition` 里**没有 `timeZone`**。严禁把 `api-contract.md` §组装坑 1~9 套到这里。

---

## 3. 列表结构

**表格列（12 列）**：店铺 / 产品信息 / 费用发生日期 / 分摊规则 / 分摊时间维度 / 费用总金额 / 分摊状态 / 重算状态 / 操作时间 / 操作人 / 备注 / 操作（明细 · 删除）。

**`records[]` 字段（实测）**：`feeTaskId`、`sortField`、`feeTaskCode`(如 `M_202610000003`)、`feeTaskSource`、`costItemCode`、`costItemFullName`、`costType`、`platformUserName`、`userAccount`、`warehouseSku`、`costOccurTime`、`costOccurTimeType`、`shareType`(销售额)、`shareTimeType`、`costAmount`、`costCurrencyCode`、`shareStatus`、`rerunStatus`、`operatorUserId`、`operatorUserName`、`createTime`、`updateTime`、`remark`。

**页面按钮**：搜 索 / 重 置 / 添加费用 / 批量导入 / 费用项设置 / 批量删除 / `erp log`（日志）/ `erp download`（下载）。

---

## 4. 写侧：「添加费用」弹窗（业务方口述，未经浏览器实测）

> 用户原话：**最多可以增加 30 个线下费用**。`{token}` 占位符 = 用户填什么用什么。

| 表单项 | 规则 | 与 `select-list` 值域对照 |
|---|---|---|
| **费用维度** | 店铺维度 / 仓库SKU | ✅ `feeDimension`：`user_account` / `warehouse_sku`（2 项） |
| **分摊规则** | 按销售额占比 / 按销量占比 | ⚠️ **不在 `select-list` 的 10 组值域里**（列表行有 `shareType`=销售额）；见 §8 待确认 1 |
| **设置 · 店铺** | `POST https://datacenter.eccang.com/mpp/api/custom-fee/select-list`，头 `x-access-token:{token}` + `x-project-token-v2:{token}`，参数 `{}` | ✅ 即 `userAccount` 组（动态 556） |
| **自定义费用项** | 数据来源「费用项设置」，最多设置 30 个线下费用项 | ✅ `fee-item-list` + 弹窗提示「最多 30 项」 |
| **分摊时间维度 · 第一框** | 创建时间 / 发货时间 / 付款时间 | ✅ `shareTimeDimension`：`create_time` / `ship_time` / `paid_time` |
| **分摊时间维度 · 第二框** | 月 / 日 | ✅ `shareTimeType`：`month`=月、`day`=**天**（⚠️ 接口 label 是「天」，非「日」） |
| **费用总金额 · 第一框** | **支出输入负数** | 新业务规则；列表行字段 `costAmount` |
| **费用总金额 · 第二框** | 币种 RMB / USD / EUR / GBP / JPY / AUD | ✅ `currency` 6 项（**AUD 在 C/mpp 合法**） |
| **备注** | 可随便写（自由文本） | ✅ 列表行字段 `remark` |

---

## 5. 配置侧：「费用项设置」弹窗（业务方口述）

`POST /mpp/api/custom-fee/fee-item-list` body `{}` → 9 条 `costItem*`（含 `costItemId` / `costItemDesc` / `isCanDelete`）；弹窗提示「目前暂定仅允许最多增加 30 项自定义费用项」，可编辑「费用项 / 描述」，底部「取 消 / 确 定」。

1. **费用项必须以 `M_` 开头**（新增命名硬规则；现有 9 项 `M_01`…`M_09` 符合）。
2. **描述**：让客户描述该费用项的具体费用；**若没填，直接拿费用项去掉 `M_` 作为描述**。
3. **最多 30 个**：**总共 30 个是上限**（「添加 + 包含已有的」一起算，即 新增数 + 已有数 ≤ 30）。★ 第35批用户再次确认：这是**总数**、含已有。

### 5.1 ★ 保存契约：全量 `itemList` 提交（第35批新增）

**保存端点**：`POST https://datacenter.eccang.com/mpp/api/custom-fee/save-fee-item`（第36批用户更正；**不是** `select-list`，后者是页面初始化返回 10 组值域的查询接口）
- 头：`x-access-token: {token}` + `x-project-token-v2: {token}`（两值相同 = 用户填的 token；全文 `{token}` 占位，绝不出现明文）
- body：`{"itemList":[{"costItemName":...,"costItemDesc":...,"costItemId":...}, ...]}`

**★ 全量提交，不是只发新增项**（本契约最容易写错的地方）：

1. 先调 `POST /mpp/api/custom-fee/fee-item-list` body `{}` 取回**全部已有费用项**；
2. 把客户要新增的费用项按 §5 三条规则校验（`M_` 开头、描述兜底、`已有数 + 新增数 ≤ 30`）；
3. 用「**已有全量 + 新增项**」拼成一个完整 `itemList` **一次性提交**；**漏带已有项等于把它们删掉**。

| 字段 | 已有项 | 新增项 | 说明 |
|---|---|---|---|
| `costItemId` | 真实 ID（来自 `fee-item-list`） | **空字符串 `""`** | **新增项的识别键** |
| `costItemName` | 已有名称 | 客户填的费用项（§5 规则 1：`M_` 开头） | ⚠️ 用户示例不带 `M_`，见 §8 待确认 12 |
| `costItemDesc` | 已有描述（**可为空串**） | 客户描述；**没填则取费用项去掉 `M_`** | §5 规则 2 |

**用户示例（第35批）**：`itemList` 共 **10 项 = 9 条已有**（店铺成本 / 仓库成本 / 测试 / 网红推广费 / 营销活动 / 税费 / 仓储操作费 / 尾程附加费 / RMA退货）**+ 1 条新增「房租」**（`costItemId:""`、`costItemDesc:"房租"`）。与 §1 #3 实测 `fee-item-list` 返回 **9 条**精确吻合，佐证「全量覆盖式保存」。已有项里有 5 条 `costItemDesc` 为空串。

**运行时能力**：该端点是 `POST + JSON`，走现有 `yecai_secure_call.py api --host datacenter --path /mpp/api/custom-fee/save-fee-item --body '<逐字 JSON>'` 即可，**不需要 multipart**（与 §7.3 `upload` 缺口无关）。仍须遵守 §7.2 写操作三道闸：命名/值域校验 → 提交前二次确认 → 写入后重查。

> ⚠️ 边界（不擅自判定）：`M_01`(optionValue) 去掉 `M_` = `01`，`M_店铺成本`(optionLabel) 去掉 = `店铺成本`，规则里的「费用项」指哪个字段未明确 → 按「费用项名称去掉 `M_` 前缀」记，未擅自映射到 `costItemCode` / `costItemDesc`。
> `fee-item-list` 返回 `isCanDelete`，暗示**部分费用项不可删除**（可能已被引用），删除/编辑限制待补。
> **两个「30」目前按两个不同维度记**（① 添加费用单次可增加记录条数；② 费用项字典容量），见 §8 待确认 3。

---

## 6. 导入侧：「批量导入线下费用」（业务方口述 + 两份模版实体）

### 6.1 ★ 强制前置：必须先问维度

「导入线下费用**必须要让客户导入哪个维度**」—— 两种：**店铺维度** / **仓库SKU维度**。客户没给维度时**不得直接发请求，先反问**。`costType` 贯穿模版接口与上传接口，两处**必须一致**：

- 店铺维度 → `costType: "user_account"`
- 仓库SKU维度 → `costType: "warehouse_sku"`

**★ 同值不同字段名**：与 §2.1 `feeDimension`、§4「费用维度」**取值完全相同**，但查询 / 表单里叫 `feeDimension`，**导入接口里叫 `costType`**。别把 `feeDimension` 拼进导入请求。

### 6.2 三步流程

| 步 | 动作 | 接口 | 参数 | 返回 / 后续 |
|---|---|---|---|---|
| 1 | **主动提供模版给客户按模版填写**（导入前必须） | `POST https://datacenter.eccang.com/mpp/api/custom-fee/upload-fee-task-template` | `{"costType":"user_account"}` / `{"costType":"warehouse_sku"}` | 返回模版 → **交给客户填写**（返回物形态待确认，§8） |
| 2 | 客户填好后上传 | `POST https://datacenter.eccang.com/mpp/api/custom-fee/upload` | `costType` + `file`（上传文件 binary） | 导入 |
| 3 | **导入成功后自动校验导入结果给用户** | — | — | 不能只回「上传成功」，须主动给出导入结果供客户确认（校验接口未给，§8） |

请求头两步均为 `x-access-token: {token}` + `x-project-token-v2: {token}`（两值相同）。

> **两处原文笔误（按上下文记为正确值，待用户确认）**：① 仓库SKU 维度段落写「主动提供**店铺**维度的模版」，应为「仓库SKU维度」；② 「如果是**天普**的 `costType:user_account`」，应为「**店铺**」。

### 6.3 ★ 导入模版实体（业务方提供，已只读解析）

**获取方式（运行时唯一正道）**：按 `costType` 调 `upload-fee-task-template` 获取对应模版并交给客户，**绝不要把任何本机文件路径当交付物 / 当成模版返回**。业务方提供的两份模版实体结构如下：
- 仓库SKU 模版 `自定义费用管理-导入模板.xls`（**10 列**）
- 店铺模版 `自定义费用管理-店铺导入模板.xls`（**9 列**）

**共性**：`.xls`（Excel 97-2003 BIFF）；`Sheet1` 有效 + `Sheet2`/`Sheet3` 空白；**只有第 1 行表头、无示例行 / 说明行**；表头全部加粗；无合并单元格 / 条件格式 / 边框。
**填写规则**：带 `*` 前缀 = **必填**，唯一选填列是 `备注`；数据自**第 2 行**起逐行填写，表头列名（含 `*`）原样保留、不可改名或删列；**`*费用发生日期` 列被显式设为文本格式 `@`**（唯一格式约束，按文本录入，避免转成日期序列）；仓库SKU 模版第 2、3 行为空占位行，**不是示例行**。

**表头逐列（★ 两模版唯一差异 = 仓库SKU 模版多一列 `*仓库SKU`）**

| # | 仓库SKU 模版（10 列） | 店铺模版（9 列） | 必填 |
|---|---|---|---|
| 1 | `*店铺` (A) | `*店铺` (A) | ✓ |
| 2 | **`*仓库SKU` (B，独有)** | —（无此列） | ✓ |
| 3 | `*分摊规则` (C) | `*分摊规则` (B) | ✓ |
| 4 | `*自定义费用项` (D) | `*自定义费用项` (C) | ✓ |
| 5 | `*分摊维度-类型` (E) | `*分摊维度-类型` (D) | ✓ |
| 6 | `*分摊维度-周期` (F) | `*分摊维度-周期` (E) | ✓ |
| 7 | `*费用发生日期` (G，格式 `@`) | `*费用发生日期` (F，格式 `@`) | ✓ |
| 8 | `*总金额` (H) | `*总金额` (G) | ✓ |
| 9 | `*币种` (I) | `*币种` (H) | ✓ |
| 10 | `备注` (J) | `备注` (I) | ✗（唯一选填） |

> 列宽佐证：店铺模版 A=103、B~I = 98/204/130/137/130/110/88/99；仓库SKU 模版 A=103 后插入 B=147，C~J 与之**逐列完全相同** → **同一份契约的两个变体**，以「`*仓库SKU` 列有无」区分两个导入通道。
> **★ 两个模版都必须填 `*店铺`**：仓库SKU 维度**额外多一列 `*仓库SKU`**；即「店铺维度 / 仓库SKU维度」不是二选一的单字段，而是**两套不同的列集合**。

**模版列 ↔ §4 表单 / `select-list` 值域映射**

| 模版列 | 对应 |
|---|---|
| `*分摊规则` | 添加费用「分摊规则」（按销售额占比 / 按销量占比）→ ⚠️ 值域**仍不在 `select-list` 10 组内**（§8 待确认 1） |
| `*分摊维度-类型` | `shareTimeDimension`：创建时间 / 发货时间 / 付款时间 |
| `*分摊维度-周期` | `shareTimeType`：月 / 天（接口 label 是「天」） |
| `*自定义费用项` | 费用项设置（`M_` 开头、总共 30 上限） |
| `*总金额` + `*币种` | 费用总金额（**支出填负数**）+ `currency` 6 项（AUD 在 C 合法） |
| `*费用发生日期` | 文本格式 `@` |
| `备注` | 行字段 `remark` |

---

## 7. 运行时执行规范（红线，任何情况不得破）

### 7.1 唯一通道与零回显
- 所有 HTTP（查询 / 写操作 / 拉模版 / 上传 / 下载）一律通过 `skills/yecai-routing/scripts/yecai_secure_call.py api --host datacenter --path <path> --body '<逐字 JSON>'`；凭据由脚本进程内部从包外文件读取注入，**命令行、思考、spawn 消息、回复、stdout 零明文**。⛔ 禁止 `cat` 凭据文件、禁止自行拼带 `x-access-token` / `Authorization` 头的 curl、禁止把 `{token}` 的实际值写进命令。
- 返回 `401` / 登录态过期 / 中文鉴权异常 → **立即退回 Phase 0 门禁态**，提示用户在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure）并重新 `check` 通过才能继续，不得在对话中引导粘贴 token、不得静默重试。

### 7.2 写操作三道闸（本功能特有，比只读功能更严）
1. **值域白名单**：新增 / 修改涉及的费用项、店铺账号、费用维度、分摊状态、时间类型、币种、分摊时间维度 / 粒度，必须先取 `select-list`（`fee-item-list` 用于费用项），**只接受 `optionValue`**；中文名先反查。不在值域内**拒绝写**。
2. **导入先问维度**：客户未说明「店铺维度 / 仓库SKU维度」时**不得发任何导入请求**，先反问；`costType` 在模版接口与上传接口**必须一致**。
3. **提交前二次确认**：添加费用 / 费用项设置 / 批量导入 / 批量删除都是**生产写操作**，执行前向客户复述将要写入的内容并获确认；写入后用 `query-by-page` 重查并把结果回给客户（导入成功后**必须自动校验结果**，不能只回「上传成功」）。
   - **★ 费用项设置专属**：保存必须按 §5.1 提交**全量 `itemList`**（已有 + 新增），**不得只发新增项**；确认时把「已有 N 项 + 新增 M 项 = 共 N+M ≤ 30」一并复述给客户。

### 7.3 ⚠️ multipart 上传的已知能力缺口（合并时如实保留，未擅自改脚本）
`upload` 同时带 `costType` + `file`(binary)，实际为 **multipart/form-data**（`costType` 为 form field），**不是**本功能其余接口的 `POST + JSON`。当前 `yecai_secure_call.py api` **仅支持 JSON body，其能否发 multipart 上传尚未验证**。
→ **本轮合并未改动安全脚本**。执行批量导入上传前，必须先由维护侧确认 / 扩展脚本的多部件上传能力；**在能力确认前，不得臆造上传命令或绕过脚本直连**，应在回执中如实说明「上传链路待启用」并给出已完成的第 1 步（模版交付）结果。

### 7.4 下载 / 导出边界
本功能**不走 `executeExport`**，因此**不套用** mpp 15 项 / scs 6 项 `exportType`、不套用下载中心 `fileOssUrl` 轮询链路。模版交付走 `upload-fee-task-template`，列表文件下载走 `erp download`（链路未实测，§8）。**严禁**把 `export-contract.md` / `scs-export-contract.md` 的导出流程套到本功能。

### 7.5 业务零交叉
`gic-*` 与 `mpprofit-*` 零交叉；`mpp` 六 tab 与 `scs` 三页面的组装校验也与本功能零交叉。凭据通道统一**不代表**业务口径可以共用。

---

## 8. 未验证 / 待确认项（诚实标注，不擅自判定、不替用户补全）

**查询侧（实测遗留）**
1. 带**非空**筛选值的 `query-by-page` 请求体未取到（日期输入框为只读、店铺勾选后未成功触发提交），`selectValue` 组装按「多选取 `optionValue` 数组」惯例推定，首次真实使用时建议先复核一次。

**第28批 4 处待确认（业务方本批未回复，挂起）**
2. **「分摊规则」（按销售额占比 / 按销量占比）不在 `select-list` 的 10 组值域里** —— 最要紧。是前端硬编码 2 项（无值域接口），还是另有接口 / 字段？`optionValue` 枚举值是什么？**沿用「所有下拉都在 `select-list`」的惯性会漏掉它**。
3. **费用维度选「仓库SKU」时选值控件的数据源未给**（只写了「店铺：走 `select-list`」）；导入侧已由模版确定（多一列 `*仓库SKU`），但弹窗内是否另有 SKU 选择控件 / 接口仍未知。
4. **两个「30」是否同一个限制（第35批部分澄清）**：② 费用项设置 30 已由用户明确为**总数上限、含已有**（新增数 + 已有数 ≤ 30）；①「最多增加 30 个线下费用」（添加费用，似单次记录条数）本批未提，与 ② 是否同一限制**仍未明确** → 仍按两个不同维度记。
5. **「月 / 日」→ 接口值域 label 是「天」**：`shareTimeType` = `month` / `day`，反查值域要用 `month`/`day`，别按「日」找。

**第29批 5 处待确认（挂起）**
6. **模版接口返回物形态未实测**：`upload-fee-task-template` 返回的是文件二进制流、`fileOssUrl` 下载链接、还是 JSON 模版定义？是否与既有导出链路同源？未知。
7. **`upload` 参数编码与安全脚本 multipart 冲突**（见 §7.3，最高优先级风险）。
8. **导入结果校验用哪个接口 / 响应字段未给**：重新调 `query-by-page` 比对，还是有专门校验端点？
9. **批量导入与「30 上限」的关系未说明**：是否也约束导入文件行数？
10. **两处原文笔误**（§6.2 引注）待用户确认。

**第35批 2 处待确认 → 第36批：11 已闭环，12 继续挂起**
11. ✅ **已闭环（第36批，2026-12-06 20:00 用户主动更正）· 保存端点 = `POST /mpp/api/custom-fee/save-fee-item`**：第35批写的 `select-list` **是地址笔误**。用户明确更正为 `save-fee-item`；`select-list`（body `{}` → 10 组下拉值域）仅是**查询**接口，两者**不同 path、不存在「同 path 按 body 分派」的双用途**。§1 #6、§5.1 两处、§7.2、`capability-map.md` 第 10 行、利润代表端点清单已全部同步；`fee-item-list`(body `{}`) 仍是保存前取「全部已有项」的数据源。
12. **★ `costItemName` 示例不带 `M_` 前缀**：第35批示例的 10 项全是「店铺成本」「房租」等中文名，而 §5 规则 1 要求 `M_` 开头、§2.2 `feeItem` 的 `optionLabel` 为 `M_店铺成本`。是前端展示带 `M_` / 保存时去掉，还是 `M_` 只约束用户输入、落库另存？**未擅自映射到 `costItemCode` / `costItemName`**。

**本批未展开的链路**：批量删除、`erp log`（日志）、`erp download`（下载）的写操作与下载行为；以及模版 `.xls` 的**数据验证 / 下拉选项 / 表头批注 / 定义名称**（本地表格引擎对 `.xls` 只读有 3 处缺口，建议在 Excel/WPS 打开原文件人工核对 `*分摊规则` / `*分摊维度-类型` / `*分摊维度-周期` / `*币种` 四列 —— **可能正好补上「分摊规则值域」**。勿写成「不存在」）。

---

## 9. 落点与路由同步（本手册已生效）

- 本文件是「多平台利润-线下费用」**唯一运行时手册**，由 `skills/mpprofit-compass/SKILL.md` 的 References 索引与「十大功能识别清单」第 10 项指向。
- 路由判定见 `skills/yecai-routing/references/capability-map.md`：**关键词「线下费用 / 费用项 / 分摊 / 自定义费用项 / 批量导入费用 / 导入模版」→ `profit` → `yecai-profit-representative` → mpp·线下费用**；与其它业务同名「线下费用」靠 `/mpp/api/custom-fee/**` 区分。
- **不改 `yecai_secure_call.py`、不碰 `jev.blob`**；仍走运行时 HTTP、凭据零回显。
