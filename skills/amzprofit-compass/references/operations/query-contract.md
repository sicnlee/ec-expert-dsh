# 查询契约（三域共用）

> **★ v1.4.0 集成适配（必读，优先于下文）**：本契约内化自独立 `amzprofit-center-v0.3.7`，端点 / 参数 / 口径 / 陷阱为实测资产、原样保留；但运行语境已并入业财中心总团——① 唯一 HTTP 通道是 `yecai_secure_call.py`，业务一律 `api --host datacenter --path /ratel/api/<接口>`、导出 `--path /ratel/export/export/executeExport`、导入走 `upload`；② 本包脚本 **无 `--allow-write` 参数**，下文出现的 `--allow-write` 一律理解为「写/导入前说明影响面 + 二次确认 + 按 6/7 项回传」的流程要求，不得照抄该参数；③ 下文 `resolve` 子命令**不集成**，公司码走总团 Phase 0.5 `userinfo --refresh` 回填；④ 下文三位代表人名（林澈/苏牧/顾砚）为原团三域分工，本团已**压缩为单一代表「沈岚」**一人承接三域，见 `../SKILL.md`。


> 所有「取数」动作的唯一规则出处。域内参数骨架见各域 `api-contract.md`，本文件只规定**跨域一致的查询前置与判定**。

## 1. 鉴权：business 模式

| 项 | 规则 |
|---|---|
| 通道 | 只走 `scripts/yecai_secure_call.py api`，禁止自行拼请求 |
| 头 | `x-access-token` 与 `x-project-token-v2` **同值**（同一个 SSO JWT） |
| 公司 | 由 token 决定，不是参数。需要显式公司码时走 `resolve` 反查，**代码里不得留默认值** |
| host | 业务查询在 `datacenter.eccang.com/ratel/api`；`ratel` / `ratel-test` 是另一套部署，token 不通用 |
| 路径 | `--path` 不带前导斜杠（Git Bash 会把 `/path` 改写成 Windows 盘符路径） |

导出与下载用的是**另一套头**（`Bearer` + `company`），见 `export-contract.md`。**两套不许混用**。

## 2. 必填四件套（缺一个就埋雷）

| 要素 | 规则 | 缺了会怎样 |
|---|---|---|
| 期间 | `yyyy-MM-dd HH:mm:ss`，时区 Asia/Shanghai | 结果是默认区间，你以为是用户要的 |
| 币种 | 换汇用小写 `rmb` / `usd`；原币种用大写 `ORIGINAL`（**只对 `queryPage` 有效**） | 传大写 `RMB` 直接报列不存在；`queryTotal` 传 `ORIGINAL` 静默全零 |
| `chargeType` | `ord`（下单）/ `settle`（结算），**必填** | 报 `column "to_rmb_" does not exist`，错误信息不指向真因 |
| `pageTotalType` | **`queryTotal` 必传 `1`**（全部页）；**`queryPage` 一律不传** | 缺省=0 只算当前页，同一汇总随 `pageSize` 变数（20/100/1000 → 112.9万/242.7万/254.5万）；`queryPage` 传了则塌成 1 条合计行（负责人维度还会把 `total` 变成 18,409） |

**按端点追加的一项**：走 `*/summary` 必须传 `dateType`（`d` 按天 / `m` 按月）。缺了报 `column "date" does not exist`，错误信息指向列名，不指向真因。

**按端点的必填差异（不要跨域套用）**：

| 端点族 | 差异 |
|---|---|
| 利润报表 `userAccount/sellerSku/productAsin/warehouseSkuDimension/sellerUser` | `costType` 可缺（有公式默认）；币种**必须小写**（`rmb`）；`queryTotal` 传 `ORIGINAL` → **全零** |
| 交易明细 `transaction-detail` | `costType` **必填**（缺 → `column "ctmpurchase_cost" does not exist`）；币种**大小写都收**（下拉给的大写 `RMB` 可直接用）；`query-total` 传 `ORIGINAL` → **静默切 USD**，不是全零 |
| 订单汇总 `order-summary` | 页脚是独立端点 `page/total`，**不受 `pageSize` 影响**；`ORIGINAL` **三分支**：多店/多站→空 VO，单店/单站→店铺/站点币种，其余→RMB。**单店判定只认 `selectOptionsConditionList` 的 `selectType=userAccount`**，body 顶层 `userAccount` 不算 |

**`chargeType` 是最容易漏也最贵的一项**：`ord` 与 `settle` 是两套数，同一店铺同期间数字不同。用户没说清时**先问一句**，不要默认。

`ORIGINAL` 下多店铺不要期望页脚汇总——多币种相加无意义，后端会返回空汇总。

## 3. 条件数组

`selectOptionsConditionList` 必须是数组，无筛选也要传 `[]`。

- 字段名写错（如 `selectOptionsConditions`）会报 `is null`，看起来像没传
- 单个条件对象的字段少一个就可能 NPE，**按域 `api-contract.md` 的骨架逐字段填，不要精简**

## 4. 分页与汇总必须配对

| 取什么 | 配什么 | 校验 |
|---|---|---|
| `*/queryPage` 明细 | `*/queryTotal`（带 `pageTotalType=1`） | `total` 与 `records` 长度、页数一致；汇总随 `pageSize` 变化即为漏了 1 |
| 页面汇总（页脚合计） | `*/queryTotal`（**必带 `pageTotalType=1`**） | 没有「页脚专用接口」；汇总与明细同期间/同币种/同 `chargeType`/同筛选，容差 0.1 元（同维三源 0.05） |
| 交易明细明细 | `transaction-detail/query-page` | 7,181 行 × `pageSize=1000` 分 8 页拉，按 (`settlementId`+`amazonOrderId`+`type`+`sellerSku`+`postedDateSite`+`productSales`) 去重；不应出现重叠 |
| 交易明细汇总 | `transaction-detail/query-total` | 11 列逐页求和 = 汇总，差 0.00（2026-11 / `rmb` / `ord` / `costType=1`）。**该族无 `summary`** |
| 订单汇总页脚 | `order-summary/page/total`（**不受 `pageSize` 影响**） | 逐行求和 vs 页脚：sales 差 0.01（舍入）、其余全等。**该族有独立页脚端点**，与利润报表不同 |
| 趋势 / 走势 | `*/summary`（带 `dateType`） | **三源必须全等**：`list` 逐日求和 = `summary.total` = `queryTotal`。五维 40 项实测 39 项差 ≤0.03，容差 0.05（计算列 0.5） |

**`summary` 的三源对平是强校验，可以直接用来验数**：跨月区间（47 天）实测三源全等、差 0.00，说明期间切分不做截断。任一源对不上，先查 `dateType` 和 `pageTotalType`，别去怀疑数据。

**不要拿 `*_total` 与明细列直接对账**，对不上是正常的；要解释差异来源，不是报「数据有问题」。

## 5. 空集必须分三种，不能一锅说「没数据」

| 现象 | 判定 | 该怎么说 |
|---|---|---|
| `total=0`，`records=[]` | 该范围确实无业务 | 「该期间该店铺 `total=0`（期间/币种/`chargeType` 已确认）」 |
| `PageResult.getRecords() is null` | 该公司该期间无数据（不是接口坏） | 「该公司该期间无数据」+ 建议换期间验证 |
| 报错/超时 | 参数或环境问题 | 附原始错误体，并说明试过哪些正确写法 |

**`records: []` 不等于「没有利润」**——先排除期间、店铺范围、`chargeType`、币种四项。

## 6. 交付前自检

1. 三件套齐了吗（期间 / 币种 / `chargeType`）
2. `costType` 说明了吗（涉及利润金额时必填）
3. `queryTotal` 带了 `pageTotalType=1`、`queryPage` 没带吗
4. 走 `summary` 带了 `dateType` 吗；三源（逐日和 / `total` / `queryTotal`）对上了吗
5. 字段级口径验证过了吗——**参数通 ≠ 字段对**。已实测明细：五维 15 个端点三源对平（容差 0.05）；`costType` 1/2/4/5 各测一次；`checkStyleDataExists` 已通（只判本 token 公司）；交易明细 `query-page`/`query-total` 11 列对平（7,181 行）；订单汇总 4 个双向对平（79,870 单）；店铺划款 6 个（生产 0 条；ratel-test SSO token 3,161 条，`timeType` 必传，写 3 个真调回读）；财务明细 3 个（`data/page` 12 条，`pageNo` 是总页数，`share/detail` 不校验公司归属）；成本域读 33 个（`list` 915 条脱敏、`queryProduct` 24,399、`share/page` 24 配置）；口径域 20 读（看板 8 需 `inputOptionsConditionList: []`，测试环境看板=报表 `profitFormulaType=1`；公式/关账/列配置等）；共用 24 个（含 openapi 2 与网关 1；`riskAlertLlmJobHandler/test` 已移出分母）。**测试环境五维 229 字段三源比对核心 8 列最大差 0.13（数量列 0），比率列不可相加**（v0.3.2）。页面汇总一律 `queryTotal`（`*/queryPageTotal` 不纳管、不调）。**纳管 141 / 实测 141（未实测 0）**；`baseProfitV2CompanyInfo/companyInfo`（4 次 9999 未定位、业务确认无用途）已移出分母、不纳管、不调。写/导入 28+4 个仅在测试环境验证（生产写需逐次授权）
6. 有没有用 `hiddenFields` 判断「字段有没有值」（错，看 `total` 数值）

## 7. 禁止表述

| 禁止说 | 应该说 |
|---|---|
| 「没有利润」 | 「`total=0`，期间/币种/`chargeType` 已确认」 |
| 「接口调通了」 | 实际返回 + `total` + 校验结果 |
| 「数据就是这样」 | 六要素（期间/币种/`chargeType`/`costType`/维度/公式） |
| 「大概是口径问题」 | 逐项排掉六项后指出具体哪几项不同 |
