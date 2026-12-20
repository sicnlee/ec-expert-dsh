# 报表域接口契约

> **★ v1.4.0 集成适配（必读，优先于下文）**：本契约内化自独立 `amzprofit-center-v0.3.7`，端点 / 参数 / 口径 / 陷阱为实测资产、原样保留；但运行语境已并入业财中心总团——① 唯一 HTTP 通道是 `yecai_secure_call.py`，业务一律 `api --host datacenter --path /ratel/api/<接口>`、导出 `--path /ratel/export/export/executeExport`、导入走 `upload`；② 本包脚本 **无 `--allow-write` 参数**，下文出现的 `--allow-write` 一律理解为「写/导入前说明影响面 + 二次确认 + 按 6/7 项回传」的流程要求，不得照抄该参数；③ 下文 `resolve` 子命令**不集成**，公司码走总团 Phase 0.5 `userinfo --refresh` 回填；④ 下文三位代表人名（林澈/苏牧/顾砚）为原团三域分工，本团已**压缩为单一代表「沈岚」**一人承接三域，见 `../SKILL.md`。


> 全部结论标注来源：`[实测]` = 本机真实请求验证过；`[源码]` = 读项目源码得出；`[推断]` = 由命名/结构推得，未验证。

## 0. 基址与鉴权 `[实测]`

| 项 | 值 |
|---|---|
| 业务基址 | `https://datacenter.eccang.com` |
| 路径前缀 | `/ratel/api` |
| 鉴权头 | `x-access-token` 与 `x-project-token-v2`，两值相同（SSO JWT）|
| 内容类型 | `application/json` |
| 公司码 | 不随请求头强制，但**部分查询需要 body 里带**；用 `resolve` 从 token 反查 |

验证命令（返回真实服务器时间，可用于连通性自检）：

```
python skills/amzprofit-routing/scripts/yecai_secure_call.py api --path get_time --method GET
```

> ⚠️ **路径不要带前导斜杠**。Git Bash 会把 `/get_time` 改写成 `C:/.../get_time`，表现为
> `系统异常:No static resource C:/Users/.../get_time`。脚本已拦这种输入并给出正确写法。

## 1. 端点全集（36）

> 源码注解 41 → **本包纳管 36**：剔除 3 个 `*/queryPageTotal`（SellerSKU / ASIN / 负责人）与 2 个源码 `/* 废弃 */` 端点（`transaction-detail/query-refresh-page`、`save-refresh-data-log`）。**页面汇总不做成独立接口，一律用 `queryTotal` + `pageTotalType=1`**（见 §5.9）；废弃端点不调、不报。
> 另 `userAccount/queryPageTotal`、`warehouseSkuDimension/queryPageTotal` 在源码里是 `//` 注释状态，实测 `No static resource`，本就不存在。

| 功能 | 路径 | 方法 | 状态 |
|---|---|---|---|
| 店铺利润·分页 | `/userAccount/queryPage` | POST | ✅ 30 条 / 316 字段 |
| 店铺利润·条件汇总 | `/userAccount/queryTotal` | POST | ✅ 135 字段非零 |
| 店铺利润·按天 | `/userAccount/summary` | POST | ✅ **必须传 `dateType`**，30 天对平 |
| SellerSKU·分页 | `/sellerSku/queryPage` | POST | ✅ 509 条 |
| SellerSKU·条件汇总 | `/sellerSku/queryTotal` | POST | ✅ 111 字段非零 |
| SellerSKU·按天 | `/sellerSku/summary` | POST | ✅ 30 天对平 |
| ASIN·分页 / 条件汇总 / 按天 | `/productAsin/queryPage` `/queryTotal` `/summary` | POST | ✅ 389 条 / 对平 |
| 仓库SKU·分页 / 条件汇总 / 按天 | `/warehouseSkuDimension/queryPage` `/queryTotal` `/summary` | POST | ✅ 380 条 / 对平 |
| 仓库SKU·是否有款式数据 | `/warehouseSkuDimension/checkStyleDataExists` | POST | ✅ `existStyles=true`（2026-12-15）；**只判当前 token 公司**，入参公司码不生效，见 §5.12 |
| 负责人·分页 / 条件汇总 / 按天 | `/sellerUser/queryPage` `/queryTotal` `/summary` | POST | ✅ **67 条**（非 18,409，见 §5.6） |
| 订单汇总·分页 | `/order-summary/order/list` | POST | ✅ **79,870 单**（2026-11），259 列/行；`sortField` 用驼峰 `productSalesTotal` |
| 订单汇总·订单明细 | `/order-summary/order/detail` | POST | ✅ 返回 `{total,list}`：`total` 204 列 / 明细行 266 列，与列表行全等，见 §5.11 |
| 订单汇总·页脚汇总 | `/order-summary/page/total` | POST | ✅ 204 列；**不受 `pageSize` 影响**；`ORIGINAL` 三分支 |
| 订单搜索枚举 | `/order-summary/getOrderReportSearchEnums` | GET | ✅ 8 组枚举 |
| 交易明细·分页 | `/transaction-detail/query-page` | POST | ✅ **7,181 行**（2026-11），11 列与 `query-total` 全对平，见 §5.10 |
| 交易明细·条件汇总 | `/transaction-detail/query-total` | POST | ✅ 与逐页求和差 **0.00**；`ORIGINAL` 会静默切 USD |
| 交易明细·最大更新时间 | `/transaction-detail/get-task-max-update-time` | POST | ✅ `2026-12-14 19:52:44`（字符串） |
| 交易明细·异常店铺 | `/transaction-detail/get-exception-user-account` | POST | ✅ 126 个店铺名 |
| 交易明细·站点 / 店铺 / 其它枚举 | `/transaction-detail/list-site`(GET) `/list-user-account`(POST) `/list-other`(GET) | — | ✅ 站点 6 组 18 个 / 店铺 **231** 个 / 枚举 4 组 |
| 店铺划款记录·分页 | `/financial/group/list` | POST | ✅ 测试环境（bth，SSO token）**3,161 条**（2021-09-01~2026-12-06；Closed 3,055 / Open 106；对账失败 2,243 / 成功 812 / 未对账 106；已关联 1,844 / 未关联 1,317），见 §5.13 |
| 店铺划款记录·枚举 | `/financial/group/getFinancialEventGroupSearchEnums` | GET | ✅ 6 组枚举（划款状态 4 / 处理状态 2 / 对账状态 4 / 时间类型 2 / 关联状态 3 / 搜索类型 3） |
| 店铺划款记录·未关联店铺数 | `/financial/group/get-unbind-user-account-count` | POST | ✅ 测试环境 `data: 1,317`；绑定 1 条后 1,316（与 `bindStatus=2` 的 1,313 恒差 4，原因未定） |
| 店铺划款记录·关联店铺 / 重对账 | `/financial/group/bindUserAccount` `/retryVerify` | POST | ✅ 测试环境真调并回读：绑定 `702530570`（`ec_account_empty`→`yiqianshangmao_DE`、site `""`→`DE`、`bindStatusText` 否→是）；重对账 `985130108`（`verifyStatus` 2 对账失败→3 对账中）；重绑已关联记录报 9999 NPE、非 Closed+FAIL 报 0012 |
| 店铺划款记录·改备注 | `/financial/group/update/remark` | POST | ✅ 2026-12-15 测试环境真调：body 必传 `groupId`（列表的 `groupId` 长字符串，**不是 `id`**，传 `id` 报 `0008 数据不存在`）；`remark` 改后列表回读一致 |
| 财务明细·分摊费用明细汇总 | `/financial/detail/report/share/detail` | GET | ✅ 200，需 `id`；**`id` 不校验公司归属**（`id=1` 返回 `aigou` 公司 2022-01 配置），见 §5.14 |
| 财务明细·分摊费用明细分页 | `/financial/detail/report/share/detail/page` | POST | ✅ 200，`id` 必填（缺报 9999 校验异常）；24 个配置全 `total=0`（已分摊明细表无数据），见 §5.14 |
| 财务明细·指定待分摊数据分页 | `/financial/detail/report/share/detail/data/page` | POST | ✅ 200；仓储费用配置 **12 条**；**返回 `pageNo` 是总页数不是当前页**，见 §5.14 |

## 2. 请求骨架 `[实测 + 源码]`

```json
{
  "pageNo": 1,
  "pageSize": 20,
  "pageTotalType": 1,
  "currencyCode": "rmb",
  "chargeType": "ord",
  "costType": 1,
  "selectOptionsConditionList": [],
  "timeCondition": {
    "startTime": "2026-11-01 00:00:00",
    "endTime": "2026-11-30 23:59:59"
  }
}
```

关键字段（`ProfitSearchConditionDto`，源码）：

| 字段 | 含义 | 必填 |
|---|---|---|
| `timeCondition.startTime/endTime` | 期间，`yyyy-MM-dd HH:mm:ss` | ✅ |
| `currencyCode` | **`queryTotal` 必须传小写具体币种**（`rmb` `usd` `eur` `gbp` `jpy` `cad` `mxn`）；传 `ORIGINAL` 会**静默返回全零**（见 §5 实测）。`queryPage` 两种都可，`ORIGINAL` 出各站点原币 | ✅ |
| `chargeType` | **`ord` 下单口径 / `settle` 结算口径** | ✅ 否则 SQL 拼出空列 |
| `costType` | 1 商品成本配置 / 2 FBA进销存 / 4 ERP先进先出 / 5 月末加权。**四值均已实测**（§5.12）：只变成本与利润列，销售/费用列不变 | ✅（不传按公式默认，但报表侧应显式带）|
| `selectOptionsConditionList` | 店铺/站点等筛选条件数组 | ✅ 传 `[]` 也不要省 |
| `pageTotalType` | 0 当前页 / **1 全部页**。**`queryTotal` 必传 1**——缺省只算当前页，同一接口随 `pageSize` 变数（§5.4） | `queryTotal` 时 ✅ |
| `displayType` | 0 汇总 / 1 明细 | — |
| `daily` | 按天粒度开关 | 视端点 |
| `profitFormulaType` | 公式类型；空 = 默认系统公式；自定义需带模板 | 视场景 |
| `rateType` | 汇率类型，默认 1 | — |

## 3. 两个必踩的坑 `[实测]`

| 症状 | 原因 | 解法 |
|---|---|---|
| `column "to_rmb_" does not exist` | 没传 `chargeType`，SQL 拼成 `to_{币种}_{chargeType}` 少后半截 | 补 `chargeType=ord` 或 `settle` |
| `Cannot invoke "java.util.List.stream()" because "selectOptionsConditions" is null` | 字段名写错或不传（正确名 `selectOptionsConditionList`） | 传 `selectOptionsConditionList: []` |

补充：`/userAccount/queryPage` 在无数据时会抛
`Cannot invoke "java.util.List.iterator()" because ... PageResult.getRecords() is null`。
**这不是接口坏，是该公司该期间没有数据**——订单汇总在同样条件下返回的是 `records: []`。判断「真没数据」看 `total`。

## 4. 汇总接口语义 `[源码]`

| 端点 | 语义 |
|---|---|
| `queryPage` | 分页取行 |
| `queryTotal` | 当前筛选条件合计（`pageTotalType=1` 走库聚合）。**页脚 / 页面汇总就是它，不是另有一个接口** |
| `summary` | 按天/按月汇总序列，用于趋势。**`dateType` 必填**（`d` 按天 / `m` 按月） |

> **页面汇总只有一条路径**：`queryTotal` + `pageTotalType=1`，与明细同期间/同币种/同 `chargeType`/同筛选。不存在「页脚专用接口」（§5.9）。

**`summary` 的响应是三个键**：`total`（期间合计对象）/ `list`（序列行，每行带 `date`）/ `hiddenFields`（被隐藏列名清单）。

**`dateType` 不传会怎样**：SQL 直接报 `column "date" does not exist`（Hint 指向 `ads_fms_user_account_summary_daily.site`）——错误信息完全指向列名，不指向真因。看到这个报错，先查 `dateType`，不要去翻字段字典。

**三源守恒（已实测）**：`list` 逐日求和 = `total` = 同参数 `queryTotal`（`pageTotalType=1`）。见 §5.7。

**`ORIGINAL` 下的两条实测限制**：

1. `queryPage` 可正常出行（各站点原币），但多店铺/多站点时页脚汇总为空——多币种相加无业务意义。
2. **`queryTotal` 传 `ORIGINAL` 一律全零**（316 字段只有 `userAccountAuthStatus` 非零），不报错。汇总必须用具体币种。

> ⚠️ `currencyRate` 与 `toRmb` 在两种币种模式下**恒为 0**，不可作为换算证据；金额列本身已按 `currencyCode` 换算（同一店铺 EUR 原币 314,361.28 → `rmb` 2,344,998.22）。

## 5. 实测记录

### 5.1 底座（2026-12-14 早）

| 请求 | 结果 | 结论 |
|---|---|---|
| `GET get_time` | 200 真实时间 | 基址+鉴权+前缀正确 |
| `GET companyCodeToken/getCompanyCodeByToken` | 200 返回公司码 | token 可反查公司 |
| `GET common-select/list-enums` | 200，12 组 | 枚举字典可作口径来源 |
| `POST common-select/list-user-account` | 200，返回店铺列表 | 店铺维度可用 |
| `GET common-select/list-site` | 200，站点树 | 站点维度可用 |

### 5.2 业务端点（2026-12-14 20:0x，期间 2026-11-01 ~ 11-30，`chargeType=ord` `costType=1`）

| 请求 | 结果 | 结论 |
|---|---|---|
| `POST userAccount/queryPage`（`rmb`，pageSize=100） | 200，`total=30`，30 条，316 字段/条，117 非空 | **店铺维度有真实数据** |
| `POST userAccount/queryTotal`（`rmb`） | 200，135/316 字段非零 | 条件汇总可用 |
| `POST userAccount/queryTotal`（`ORIGINAL`） | 200，**仅 1 个字段非零** | 静默全零，见 §4 |
| `POST sellerSku/queryPage`（`rmb`） | 200，`total=509`，pageSize 生效 | SKU 维度有数据 |
| `POST sellerSku/queryTotal`（`rmb`） | 200，111 字段非零 | 可用 |

**对平结论（店铺维度，同参数下逐页求和 vs `queryTotal`）**：

| 字段 | 逐页求和 | `queryTotal` | 差 |
|---|---|---|---|
| `productSalesTotal` | 2,545,014.29 | 2,545,014.29 | 0.00 |
| `fbaProductSales` | 2,478,045.27 | 2,478,045.27 | 0.00 |
| `adSales` | 1,155,957.92 | 1,155,957.92 | 0.00 |
| `quantityTotal` | 6,720.00 | 6,720.00 | 0.00 |
| `platformIncomeTotal` | 2,341,811.86 | 2,341,811.86 | 0.00 |
| `platformGrossProfit` | 1,532,066.41 | 1,532,066.41 | 0.00 |

8 个核心字段全部 0.00 差 → **分页与汇总同源，可互验**。

> 对平成立的前提：该维度只有 30 条，`pageSize=100` 已覆盖全量，所以 `queryTotal` 缺省 `pageTotalType=0` 恰好等于全量。**换成 509 条的 SKU 维度就会崩**——见 §5.4。

> 前次「该公司 2026 全年 0 条数据」的结论**作废**：那是 12 月当期与 `ORIGINAL` 汇总叠加造成的假空集。11 月店铺维度实有 30 条、SKU 维度 509 条。

### 5.3 利润字段实际命名（`queryPage` 记录内）

| 字段 | 语义 | 11 月样本 |
|---|---|---|
| `platformGrossProfit` | 平台口径毛利 | 1,464,880.19（单店 DE） |
| `grossProfitTotal` | 报表利润合计 | 600,559.48（单店 DE） |
| `grossProfitRate` / `Text` | 利润率 | 0.2567 / 25.67% |
| `profit` | **不存在此字段** | — |
| `profitFormulaTemplateDesc` | 公式说明 | `null`（未回填；推测未配置公式说明时为空，`[推断]`） |

两个「利润」差一倍以上，**报数必须点名是哪一个**，不得只说「利润」。

### 5.4 `queryTotal` 的 pageTotalType 陷阱与真实跨维差异

**先前「店铺 vs SKU 差 117,609.27」= 错报，已作废。** 成因是我用 `pageSize=100` 取 SKU 汇总，而 `queryTotal` 默认 `pageTotalType=0` 只聚合**当前页**。实测证据：

| pageSize | `pageTotalType` | `productSalesTotal` |
|---|---|---|
| 20 | 缺省（=0） | 1,129,835.53 |
| 100 | 缺省（=0） | 2,427,405.02 |
| 1000 | 缺省（=0） | 2,545,014.37 |
| 任意 | **1** | **2,545,014.31** |

→ **`queryTotal` 必须显式传 `pageTotalType=1`**，否则同一个接口随 `pageSize` 给出不同「合计」。这是本包最危险的一个静默坑。店铺维度同受此影响（`pageSize=20` 时 2,543,446.45，缺 1,567.84）。

**真实存在的跨维差异：不是 bug，是 `pageType` 写死的口径分叉（源码已证）**

`BaseProfitReportSummaryDTO.totalFee()` 里同一个 `if/else`：

```java
if (pageType == USER_ACCOUNT(0) || USER_ACCOUNT_FEE_OVERVIEW(11) || ...TREND(12)) {
    storageFeeTotal      = storageFee + longTermStorageFee;          // 店铺口径
    otherTransactionFeeTotal = otherTransactionFee + refundOtherTransactionFee;
} else {  // SELLER_SKU(1) / ASIN / 仓库SKU(5) / 负责人
    storageFeeTotal      = fbaMonthStorageFee + fbaLongtermStorageFee; // SKU 口径
    otherTransactionFeeTotal = sdcost + spcost + sbCost + sbvCost;
}
```

`fbaInventoryFeeTotal` 用同一分支——所以两列差额必然同值。

**实测复算（2026-11 / `rmb` / `ord` / `costType=1`）**：

| 项 | 值 |
|---|---|
| 店铺：`storageFee` -52,064.01 + `longTermStorageFee` -4,338.71 | **-56,402.72** ✅ 与实测相等 |
| SKU：`fbaMonthStorageFee` -34,528.22 + `fbaLongtermStorageFee` -4,019.29 | **-38,547.51** ✅ 与实测相等 |
| 差 | **17,855.21** = （`storageFee` − `fbaMonthStorageFee`）17,535.79 + （`longTermStorageFee` − `fbaLongtermStorageFee`）319.42 |
| `platformExpendTotal` 差 19,315.69 | = 17,855.21 仓储 + 1,460.46 广告（`otherTransactionFeeTotal`） |

**结论（可定论，不需再查）**：两维度的「仓储费」「广告费」**是不同指标，只是复用同一列名**。店铺口径含差异分摊类金额，SKU 口径仅 FBA 月仓储 + 长期仓租。差额可精确拆到分项，所以：

1. 跨维对账禁止直接用 `storageFeeTotal` / `fbaInventoryFeeTotal` / `otherTransactionFeeTotal` / `platformExpendTotal` 互比。
2. 客户问「为什么两边差 17,855.21」→ 按上表拆给他，不要答「系统口径差异」。
3. 同维度内自比、以及 `productSalesTotal` / `quantityTotal` 等销售类跨维比，**守恒成立**。

> 另注：三个全量值出现 2,545,014.29 / .31 / .37 的分币差，说明两维度聚合路径不同，对账容差按 0.1 元设，不要要求分币相等。

### 5.5 五维对平（2026-11 / `rmb` / `ord` / `costType=1` / `pageTotalType=1`）

| 维度 | `productSalesTotal` | `quantityTotal` | `storageFeeTotal` | `otherTransactionFeeTotal` | 分支 |
|---|---|---|---|---|---|
| 店铺 | 2,545,014.31 | 6,720 | -56,402.72 | -131,940.41 | 店铺口径 |
| SellerSKU | 2,545,014.31 | 6,720 | -38,547.51 | -130,479.93 | else |
| ASIN | 2,545,014.31 | 6,720 | -38,547.51 | -130,479.93 | else |
| 仓库SKU | 2,545,014.31 | **6,736** | **-171,416.21** | -130,479.93 | else，但费用重复计入 |
| 负责人 | 2,545,014.31 | 6,720 | -38,547.51 | -130,479.93 | else |

**三条定论**：

1. **销售类五维守恒**：`productSalesTotal` 五维全等（差 ≤0.04），`quantityTotal` 只有仓库SKU 多 16。
2. **费用族按 `pageType` 分叉**：店铺一档，其余四维一档（广告费四维全等 -130,479.93 是铁证）。
3. **仓库SKU 的费用与其它维度不可比**：其 `fbaMonthStorageFee` 逐行求和为 -162,874.62，是 SKU/ASIN 维度 -34,528.22 的 **4.72 倍**；`storageFeeTotal` 相应放大。**但该维度自身明细与汇总配对成立**（380 行逐行求和 vs `queryTotal` 差 ≤0.02）——所以放大发生在源数据/分摊层（同一费用按 159 个 warehouseSku 行重复展开），不是汇总接口算错。

> 仓库SKU 维度唯一 `warehouseSku` 159 个、`userAccount` 41 个，仅 380 行；`sellerSku` 字段在该维度 DTO 里未回填（唯一值恰为 1）。**不要用该维度反推 SKU 归属。**

### 5.6 `pageTotalType=1` 对 `queryPage` 的副作用（易错）

`queryPage` 传 `pageTotalType=1` 不报错，但**返回 1 条合计行**（`total=1`，`userAccount`/`site` 为 `null`，其余 136 个字段是合计数）。

- 误用后果：看到 380 家店变成「1 家」，或以为公司只有 1 个店铺。
- 规则：**`pageTotalType=1` 只给 `queryTotal`；`queryPage` 一律不传**（缺省 0 = 当前页）。
- 判定：返回行数恒为 1 且 `userAccount` 为空 → 传错了。

> **负责人维度的 18,409 是同一个坑，不是维度特性。** 之前记的「负责人 `total=18,409` 且不随 `pageTotalType` 收敛、成因未验证」**作废**：那个值就是传了 `pageTotalType=1` 才出现的。实测对照——
>
> | 维度 | 不传（缺省 0） | 传 `pageTotalType=1` |
> |---|---|---|
> | 店铺 | 30 | 1 |
> | SellerSKU | 509 | 1 |
> | ASIN | 389 | 1 |
> | 仓库SKU | 380 | 1 |
> | **负责人** | **67** | **18,409** |
>
> 四维收敛成 1、负责人跳成 18,409，都是「合计聚合把行数换成了另一套计数」的副作用。**负责人维度真实只有 67 行**（`pageSize=100` 一次取完，已逐页检出核对）。

### 5.7 `summary` 三源对平与 `hiddenFields` 语义（2026-12-14 20:2x 实测）

**三源**：`summary.list` 逐日求和 = `summary.total` = `queryTotal`（`pageTotalType=1`）。同参数（2026-11 / `rmb` / `ord` / `costType=1` / `dateType=d`）五维 40 项逐字段比对：

| 维度 | `list` 行数 | 三元全对平 | 最大差 |
|---|---|---|---|
| 店铺 | 30 | 7 / 8 | 0.05（`platformExpendTotal`） |
| SellerSKU | 30 | 8 / 8 | 0.03 |
| ASIN | 30 | 8 / 8 | 0.03 |
| 仓库SKU | 30 | 8 / 8 | 0.03 |
| 负责人 | 30 | 8 / 8 | 0.03 |

**跨月边界（2026-10-15 ~ 11-30）**：47 行，逐日和 = `total` = `queryTotal` = **3,667,421.72**，差 0.00；其中 11 月段 2,545,014.32 与 11 月单月一致。**期间切分不做任何截断**，可以放心用区间汇总。

**月度聚合（`dateType=m`）**：`list` 恰 1 行，`date=2026-11`，该行即合计。

**`pageTotalType` 在 `summary` 上无副作用**：传 1 后 `list` 仍是 30 天、`total` 不变。这与 `queryPage` 截然不同（§5.6），但按统一规则**同样不传**。

**`hiddenFields` 语义**：它是被隐藏列的**名字清单**，实测是「合计为零的字段」的子集，不是「字段是否存在」的判据。

| 维度 | 数值字段 | 零值 | `hiddenFields` |
|---|---|---|---|
| 店铺 | 230 | 103 | 100 |
| SellerSKU | 230 | 103 | 100 |

- `hiddenFields ⊆ 零值集合`（无一个隐藏字段是非零）
- **但有 3 个零值字段永远不隐藏**：`amountEvaluateFee`、`evaluatePurchaseCost`、`customFeeTotal`
- 数量随期间与维度浮动（10 月 106 个 / 跨月区间 98 个 / 仓库SKU 99 个），**不能当固定常量**

> 使用规则：**要判断「某字段这一期有没有值」，看 `total` 里该字段的数值，不要看 `hiddenFields`**。反过来，`hiddenFields` 只适合用来解释「页面为什么少了几列」。

### 5.8 `summary` 是趋势类问题的首选路径

- 问「这一个月每天走势」→ `summary` + `dateType=d`，一次 30 行
- 问「按月的走势」→ `summary` + `dateType=m`
- 问「某个维度的总量」→ `queryTotal` + `pageTotalType=1`
- 问「具体是哪些行」→ `queryPage`（**不传** `pageTotalType`）

负责人维度尤其适合走 `summary`：它只有 67 行，但按天看趋势只有 30 行，且不必担心分页。

### 5.9 页面汇总只有 `queryTotal` 一条路径（2026-12-14 定，撤掉 `queryPageTotal`）

**规则**：页脚 / 页面汇总 = `queryTotal` + `pageTotalType=1`，与明细同期间、同币种、同 `chargeType`、同 `costType`、同筛选条件。**`*/queryPageTotal` 不纳入本包**，不调、不引用、不当能力。

理由（源码 + 实测）：

| 事实 | 后果 |
|---|---|
| 它不是库聚合，而是**内部再查一次当前页 → 逐条 `totalFee(2, costType, pageType, formula)` 重算派生列 → `summaryFee` 求和**，并强制 `dto.setFormat(0)` | 走的是「Java 重算」而非 SQL 聚合，与 `queryPage` 已算好的列取整路径不同，天生对不上分币 |
| 强制 `format=0` 会抹掉 ASIN 金额列（非零数值字段 74 → 47，`productSalesTotal` 变 `null`，`quantityTotal` 仍正确） | 200 + 数量对，最容易误判为「可用」，实际金额全 0 |
| 只有当前页，`pageSize` 一变口径就变 | 同一个页面翻页就换合计，不是业务数 |
| 负责人维度小差 sales 28.29 / 支出 175.58（约 0.001%） | 对账永远要解释一个没人关心的尾差 |

所以统一收口到 `queryTotal`：它是库聚合、按筛选条件全量算、与 `summary.total` 三源对平（§5.7），只有它配当「汇总」。

**用 `queryTotal` 做页面汇总时必须守三条**：

1. `pageTotalType=1` 必传。缺省 0 只算当前页 —— `pageSize` 20/100/1000 → 112.9万 / 242.7万 / 254.5万（§5.4）。
2. 币种必须传小写具体币种（`rmb`/`usd`…）。传 `ORIGINAL` 静默全零（§4）。
3. 汇总与明细对账容差按 **0.1 元**（跨维）/ **0.05 元**（同维三源）设，不要求分币相等。

> 历史备注（只作解释用，不得再作为路径）：源码里 SellerSKU / ASIN / 负责人确实各有一个 `queryPageTotal`，店铺与仓库SKU 是 `//` 注释状态。三处真实存在的也已按上表理由弃用；**问「页脚这个数哪来的」→ 答 `queryTotal`**。

### 5.10 交易明细：7,181 行、11 列逐页求和与 `query-total` 全对平（2026-12-14 实测）

口径：2026-11 / `rmb` / `ord` / `costType=1` / `viewType=[]`

| 项 | 值 |
|---|---|
| `query-page` 的 `total` | **7,181** |
| 抓取方式 | `pageSize=1000` × 8 页（第 8 页 181 行） |
| 去重 | 7,181 行按 (`settlementId`+`amazonOrderId`+`type`+`sellerSku`+`postedDateSite`+`productSales`) 唯一，**无重叠、无缺失** |
| 每行字段 | 57 |

**对平（8 页逐行求和 vs `query-total`，差 0.00）**：

| 列 | 值 | 列 | 值 |
|---|---|---|---|
| `productSales` | 2,042,313.60 | `purchaseCost` | -783,907.89 |
| `productSalesTax` | 365,979.99 | `shippingFee` | -72,875.60 |
| `shippingCredits` | 14,945.19 | `shippingTaxFee` | -4,264.40 |
| `sellingFees` | -309,331.64 | `total` | **421,555.34** |
| `fbaFees` | -193,817.01 | `quantity` | **6,948** |
| `otherTransactionFees` | -146,669.79 | | |

> 交易明细**没有 `summary`**、也没有页脚专用端点，所以「页面汇总」只能 `query-total` —— 正好印证 §5.9 的收口规则。

**参数实测定论**：

| 参数 | 结论 |
|---|---|
| `currencyCode` | **大小写都收**：`rmb` 与 `RMB` 返回完全同值（下拉给的是大写 `RMB`/`USD`，可原样回传）；缺省 = `rmb`。与利润报表的「必须小写」不同，**两域不要互相套用** |
| `currencyCode=ORIGINAL` + `query-total` | **静默切 USD**：响应 `currencyCode=USD`、`isShowTotal=false`，金额是美元值（`total` 62,845.64）。**不是全零**——利润报表同参数是全零，此处是自动换币，两域行为相反 |
| `chargeType` | 缺省 = `ord`（源码默认）；实测省略也返回相同数字，但仍应显式传 |
| `costType` | **实际必填**。省略后 `dimension=CTM`，SQL 拼出 `ctmpurchase_cost` → `9999 系统异常: column "ctmpurchase_cost" does not exist`（Hint 指向 `ctm_purchase_cost`）。报错指列名、不指参数 |
| `viewType` | 可省（不传不报错，返回 57 列）；传 `[]` 等价；**传子集也不裁列**——实测只传 4 列仍返回 57 列，它只控后端取数、不控响应 |
| `selectOptionsConditionList` | 必须数组。`feeType` 过滤实测有效：`fba_inventory_fee` → **260 行** |
| `pageSize` | 1000 正常；**5000 也照返 5000**，无上限保护。对账按 1000 分页，别在大页上做一次性拉取 |
| `toRmb` | 单行 `1.000000`（rmb 口径），可作为「已换算」标记；其它币种未验证。`currencySymbol` 在记录里为 `null`，别拿它做币种判断，看 `currencyCode` |

**7 个端点状态**（纳管口径）：

| 端点 | 状态 |
|---|---|
| `query-page` | ✅ 7,181 行 / 57 列 |
| `query-total` | ✅ 11 列全对平 |
| `get-task-max-update-time` | ✅ 返回 `2026-12-14 19:52:44`（**字符串**，不是时间戳） |
| `get-exception-user-account` | ✅ 126 个店铺名 |
| `list-site` | ✅ 6 组 / 18 站点 |
| `list-user-account` | ✅ **231 个店铺**（比利润报表的 30 个多，含无数据/未授权店——**两处店铺数不可互比**） |
| `list-other` | ✅ 4 组：交易状态 2 / 费用类型 33 / 配送方式 3 / 币种 8 |
> `query-refresh-page` / `save-refresh-data-log` 位于源码 `/* 废弃 */` 区段，**已剔除出本包纳管**（不调、不报、不计入分母）。用户问「刷新成本」→ 走成本域的 `flushSellerSkuCost` / `refreshHistoryOrderCost`，**不要调这两个**。

### 5.11 订单汇总：79,870 单，详情与页脚全对平（2026-12-14 实测）

口径：2026-11 / `rmb` / `ord` / `costType=1`

| 端点 | 实测 |
|---|---|
| `order/list` | `total=79,870`，**259 列 / 行**；`sortField` 用驼峰（`productSalesTotal` + `sortOrder=desc` 生效） |
| `order/detail` | 返回 `{total, list}`；`total` 204 列、明细行 266 列，**1 单 1 明细行** |
| `page/total` | 204 列；`pageSize=1` 与 `pageSize=1000` **同值**（全量聚合，不受分页影响） |
| `getOrderReportSearchEnums` | 8 组：配送 3 / 结算类型 3 / 结算状态 3 / 订单状态 3 / SKU 状态 4 / 划款状态 6 / 搜索类型 7 / 发货结算差 17 |

**两处对平（都是真请求）**：

1. **详情 = 列表行**（订单 `403-5140893-3543536` / `BinFen_TR_TR`）：`productSalesTotal` 665.06、`quantityTotal` 1、`grossProfitTotal` 476.59、`platformExpendTotal` -101.36、`purchaseCost` -87.12 —— 两个接口**完全相等**。
2. **页脚 = 逐行求和**（`BinFen_TR_TR` / 2026-11-15，13 单）：sales 2,669.45 vs 页脚 2,669.46（**差 0.01，舍入**）；`quantityTotal` 7 = 7；`grossProfitTotal` -621.85 = -621.85；`platformExpendTotal` -451.09 = -451.09；`purchaseCost` -499.21 = -499.21。容差按 0.1 元。

**`ORIGINAL` 三分支（源码 + 实测）**：

| 筛选 | 页脚行为 |
|---|---|
| 多店铺 / 多站点 + `ORIGINAL` | 返回**空 VO**（字段全 `null`），200 不报错 |
| 单店铺 + `ORIGINAL` | 币种取店铺币种：实测 `TRY` / `₺`，sales 15,800.31（同筛选 rmb 2,669.46） |
| 单站点 + `ORIGINAL` | 同单店铺，取站点币种 |
| 其余 + `ORIGINAL` | 静默按 `RMB` 汇总 |

> **单店判定只认 `selectOptionsConditionList` 里的 `selectType=userAccount`**，不认 body 顶层的 `userAccount` 字段。用字段过滤时数字是对的，但 `ORIGINAL` 会被判成「多店」→ 返回空汇总。这个差异极难自查，必须按条件数组传店铺。

**未结订单不是丢数**：`028-0147775-3320346`（已发货、未结算、`postedDate` 空）详情 `total` 与列表行**同样为 0**（sales 0 / qty 2 / gp 0），两侧一致。

**跨页差异（只报事实；2026-12-15 业务确认非问题）**：

| 口径 | `hknovaflow_DE` / 2026-11 / rmb | 订单汇总 `page/total` | 利润报表店铺行 | 倍数 |
|---|---|---|---|---|
| 销售额 | `productSalesTotal` | **7,370,080.35** | 2,344,998.22 | **3.14×** |
| 数量 | `quantityTotal` | **18,162** | 6,110 | 2.97× |
| 毛利 | `grossProfitTotal` / `platformGrossProfit` | 2,419,172.90 | 1,464,880.19 | 1.65× |

两页时间口径不同（订单侧发货/下单 vs 报表侧结算），**代码未读到定论，别自行断言原因**。对外只能写「订单汇总页与利润报表页口径不同，数字不可互顶」，并给出两侧口径要素。**业务已确认（2026-12-15）：此差异非问题/非缺陷，不按缺陷追**。

> 另一处：该店在利润报表里返回 **2 行**同 `userAccount` + 同 `site` 记录（其中一行 sales 0 / qty 23），按行相加会多算 23 件。**业务已确认（2026-12-15）非问题/非缺陷**；不要当成「两套结算」解释，按行汇总前留意同店同站去重。

### 5.12 成本四口径（`costType` 1/2/4/5）与 `checkStyleDataExists`（2026-12-15 实测）

口径：2026-11 / `rmb` / `ord` / `selectOptionsConditionList=[]`。

**A. `sellerSku/queryTotal` 按四套成本口径各调一次（均 `pageTotalType=1`，HTTP 200）**

| `costType` | 口径 | `productSalesTotal` | `quantityTotal` | `platformGrossProfit` | `platformExpendTotal` | `storageFeeTotal` | `productCostTotal` | `grossProfitTotal` | `grossProfitRate` |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 商品成本配置 | 2,545,014.31 | 6,720 | 1,551,391.97 | -793,043.47 | -38,537.64 | -928,708.94 | **622,683.03** | 24.52% |
| 2 | FBA进销存 | 同上 | 同上 | 同上 | 同上 | 同上 | -30,593.43 | **1,520,798.54** | 59.88% |
| 4 | ERP先进先出 | 同上 | 同上 | 同上 | 同上 | 同上 | -1,158,159.57 | **393,232.40** | 15.48% |
| 5 | 月末加权 | 同上 | 同上 | 同上 | 同上 | 同上 | -30,725.73 | **1,520,666.24** | 59.88% |

- 316 个字段里**只有 32 个随 `costType` 变**：`productCostTotal` / `otherFeeTotal` / `fbaPurchaseCost*` / `fbmPurchaseCost*` / `fbaFirstShippingFee*` 等成本相关列，以及 `grossProfitTotal` / `grossProfitRate(Text)` / `propJson`。
- **销售、数量、平台费、仓储费、平台毛利全部四值相等** → `costType` 只影响成本侧与最终利润；不能用「销售没变」判断口径没生效，看 `productCostTotal` / `grossProfitTotal` 变没变。
- `costType=2` 与 `=5` 利润接近但**不等**（1,520,798.54 vs 1,520,666.24，差 132.30），成本构成也不同（`fbaPurchaseCost` -864,860.32 vs -13,833.30）→ 两者不能互相顶替。
- 四值中 `costType=4` 利润最低、成本最高（`productCostTotal -1,158,159.57`）→ 报利润前必须点名 `costType`。
- **同日数据基线**：店铺 `queryTotal`（`costType=1`）`platformGrossProfit` 1,532,066.35、`storageFeeTotal` -56,402.78、`grossProfitTotal` 603,357.41。`platformGrossProfit` 跨维不等（店铺 1,532,066.35 vs SKU 1,551,391.97），与 §5.4 的费用分叉同源（`platformExpendTotal` 差 19,325.62）。
- **数据会刷新**：12-15 复测的存储费与 12-14 记录有微移（SKU -38,547.51 → -38,537.64；店铺 -56,402.72 → -56,402.78），故上文绝对值均按日期标注；**跨日不要拿昨天记的绝对值当基准**。

**B. `warehouseSkuDimension/checkStyleDataExists`（`POST`，HTTP 200）**

```json
{"code":"200","message":"true","data":{"existStyles":true}}
```

| 入参 | 返回 |
|---|---|
| `{"companyCode":"<凭据文件里的公司码>"}` | `existStyles=true` |
| `{}`（空体） | `existStyles=true` |
| `{"companyCode":"__NOT_A_REAL_CODE__"}` | `existStyles=true` |

- 源码 `SELECT 1 FROM dim_product_style WHERE company_code = #{companyCode} LIMIT 1`，控制器取 `dto.getCompanyCode()` 后 `result != null`；**但实测入参公司码不影响结果**（空体与不存在的码都返回 true）→ 疑为 body 的 `companyCode` 被上下文覆盖（未进一步定位）。
- 结论：只能用它证明「**当前 token 所属公司**有款式数据」；**不要拿它判别家公司**，也不要用传参方式做多公司判断。判「有无款式数据」看响应 `data.existStyles`，不是看 200。

### 5.13 店铺划款记录 6 端点（2026-12-15 实测；生产 0 条，测试环境 3,161 条）

路径前缀 `/financial/group`。两套数据面：
- **生产 datacenter**（原 token 公司 `ec2009226441`）：该表 **0 条**（跨 2025-01~2026-12 各筛选全 0）；
- **ratel-test**（SSO token，账号 `28AM84W4~17554`、公司 `bth`，datacenter 报 9999）：**3,161 条**，2021-09-01 11:23:26 ~ 2026-12-06 23:58:05，`id`/`groupId` 均 3,161 个不重复。

**测试环境实测数据分布（6 端点全通）**：

| 端点 | 请求 | 实测结果 |
|---|---|---|
| `list` POST | `{pageNo,pageSize}`（默认按 `group_start_date_site desc`） | 200，`total=3161`（`pageSize=200` 共 16 页取全）；`processingStatus`：Closed **3,055** / Open **106**；`verifyStatus`：未对账 0→106 / 对账成功 1→**812** / 对账失败 2→**2,243**；`bindStatusText`：是 **1,844** / 否 **1,317**；币种 EUR 2,061 / USD 466 / GBP 179 / SEK 148 / CAD 125 / PLN 124；关联店铺 75 个 |
| `list` 筛选 | `{"bindStatus":2}` → total **1,313**；`{"bindStatus":1}` → **1,844**；`timeCondition:{timeType:"operateTime",startTime:"2026-12-01 00:00:00",endTime:"2026-12-15 23:59:59"}` → **1,102**；同一区间 `timeType:"fundTransferTime"` → **5** | 200；筛选生效。注意行内 `bindStatus` 字段返回 **null**，判断用 `bindStatusText`（是/否）或请求参数 `bindStatus` |
| `getFinancialEventGroupSearchEnums` GET | 无参 | 200，6 组：`fundTransferStatusEnums` 4（Succeeded/Failed/Unknown/Processing）、`processingStatusEnums` 2（Open/Closed）、`verifyStatusEnums` 4（0 未对账 / 1 对账成功 / 2 对账失败 / 3 对账中）、`timeTypeEnums` 2（fundTransferTime / operateTime）、`bindStatusEnums` 3（1 已关联 / 2 未关联 / 3 未授权）、`searchTypeEnums` 3（groupId / traceId / accountTail） |
| `get-unbind-user-account-count` POST | `{pageNo,pageSize}` | 200，`data: 1317`；绑定 1 条后回 **1316**。与 `list` 的 `bindStatus=2`（1,313→1,312）**恒差 4**，源码/口径未定位，不互相顶替 |
| `update/remark` POST | `{"groupId":"qTAAxtyXT5jZYqFRPB4HpGj5kgyUV2lO2QydxiNNYXg","remark":"amzprofit测试备注-1215"}` | 200 `data:true`；列表首页回读 `remark` 由 `""` → 测试值；`{"remark":"amzprofit测试备注-1215"}` 条件查询 total=1（`remark` 可作筛选字段）；改回 `""` 后回读恢复。`groupId` 必须用列表的 `groupId`（用 `id` 报 `ec.error.ratel.financial.event.group.code.0008 数据不存在`） |
| `bindUserAccount` POST | `{"id":"702530570","groupId":"BhZB1PUrJdGNeOnazfPP302PesiX0n9lGllVmwtBpio","platform":"amazon","sellerId":"A1GD97JCHO9F3K","userAccount":"yiqianshangmao_DE"}` | 200 `data:true`；回读：`userAccount` `ec_account_empty`→`yiqianshangmao_DE`、`platformUserName` `未关联店铺`→`yiqianshangmao_DE`、`site` `""`→`DE`、`bindStatusText` 否→是、`userAccountAuthStatus` true→false；`processingStatus/verifyStatus` 未变（Open/0）。**无解绑接口，成功后无法经 API 回退** |
| `retryVerify` POST | `{"ids":["985130108"]}`（`ids` = 列表行 `id` 的 bigint 十进制串） | 200 `data:true`；回读 `verifyStatus` **2 对账失败 → 3 对账中**（`processingStatus` 保持 Closed）；仅 `Closed` 且 `verifyStatus=2` 的记录可重试 |

**写端点错误分支（同在测试环境实测，均无写入）**：

| 场景 | 返回 |
|---|---|
| `retryVerify` 传 `Closed + 对账成功(1)`（id `959766556`） | `ec.error.ratel.financial.event.group.code.0012`「只能选择处理状态为Closed且对账状态为对账失败的列表进行重对账」 |
| `retryVerify` 传 `Open` 记录（id `1003657665`） | `ec.error.ratel.financial.event.group.code.0002`「请选择数据」——SQL 先按 `group_end_date_bj <= verifyTime` 过滤，Open 行无结束时间被筛掉，未走到状态校验 |
| `retryVerify` 传 `{}` | `{"code":"500","message":"缺少参数"}`（控制器判空 `ids`） |
| `bindUserAccount` 对已关联记录再绑（同一 `702530570`） | HTTP 200 但 body `eccang.error.code.9999` 系统异常 `Cannot invoke "java.lang.Boolean.booleanValue()" because the return value of "com.eccang.commons.result.DataResult.getData()" is null`（业务异常被吞后拆箱 NPE），**不是业务码**——绑定前先确认行是未关联（`bindStatusText=否`） |
| `bindUserAccount` 传 `{}` | `ec.error.ratel.financial.event.group.code.0002`「请选择数据」 |

**请求契约（源码 + 实测）**：

- **`timeCondition.timeType` 必传，否则时间条件不生效**：SQL 用 `<choose><when timeType=='operateTime'>mc_update_time<when timeType=='fundTransferTime'>fund_transfer_date_site`，没有 `otherwise`。省略 `timeType` 时条件整段被跳过（等于不限时间）——测试环境有数据后已验证：同区间 `operateTime` 1,102 条 vs `fundTransferTime` 5 条。
- `selectOptionsConditionList` 的 `bindStatus` 会被 service 转写进 `dto.bindStatus`（1 已关联 / 2 未关联 / 3 未授权）；下拉类型 `groupFundTransferStatus` 会被改名为 `fundTransferStatus`。
- `userAccountIsNull` 默认 1（未传店铺下拉时补入 `ec_account_empty` 权限分支）；传 `userAccount` 下拉会置 0。
- `sortField` 会做驼峰转下划线（`humpToUnderlineWithDigit`），默认排 `group_start_date_site desc`。
- **`bindUserAccount` 入参要点**：`id` 必填（service 判空，且 biz 插入时 `Long.parseLong(dto.getId())`，必须是列表行 `id` 而非 `groupId`）；记录按 `companyCode + groupId` 取（`groupId` 必须与 `id` 对应，漏传会退化成「公司任意 1 条」）；`userAccount` 必须是该公司已授权店铺（可先用 `GET /platform/bind-user-accounts?sellerId=<sellerId>` 列出同 sellerId 的店铺账号）；站点与 `platformUserName` 由服务端按账号信息覆盖，`accountSource` 强制用户来源；成功条件 = 该行 `userAccount` 为空或 `ec_account_empty`。
- **`retryVerify` 入参要点**：`ids` 是 ads 表 `id`（bigint 十进制串）；SQL 还带 `group_end_date_bj <= verifyTime`，所以未结束（Open）记录直接查不到，报 0002 而非 0012。
- **生产环境未验证写**：生产 token 公司无划款行，绑定/重对账仅测试环境真调；生产写需逐次授权与影响面说明。

### 5.14 财务明细报表（费用分摊明细）3 端点（2026-12-15 实测）

路径前缀 `/financial/detail/report`。配置 id 取自成本域 `POST /baseProfitV2Share/page`（**必须传 `monthly`**，NotBlank；2026-11 返回 24 个配置）。

**A. `GET /share/detail?id=`（分摊费用明细汇总）**

- 用配置 id `787708818743701528`：200，`companyCode=ec2009226441`、`monthly=2026-11`、`costName=仓储费用`、`shareType=4`（按业务报告扣款）、`shareAmountTotal=0`、`detailAmountVOs=[]`、`updateTime=2026-12-14 17:10:26`。
- **`companyCode` 参数不参与查询**：源码 `getShareConfigAndCostById` 直接 `this.getById(id)`，未按公司过滤。实测 **`id=1` 直接返回 `companyCode=aigou`、`monthly=2022-01`、`costName=移除费用` 的配置**（不是本 token 公司的数据）。→ 该接口只适合拿已知配置 id 的详情，**不得用 id 扫表、不得把它当本公司的归属校验**。
- 不存在的 id（`999999999999999999`）→ 9999 系统异常（`Error while extracting response for type List<MapFeeProfitVo>`）。

**B. `POST /share/detail/page`（分摊费用明细分页）**

- 请求：`{pageNo,pageSize,id}`（`period` / `monthly` / `costCode` / `fieldNameGroups` 由服务端按配置覆盖；`id` `@NotNull`，缺了报 9999 校验异常）。
- 2026-11 的 **24 个配置全部 `pageVo.total=0`**；补测 2026-09/08/07/06/05/03 与 2025-11 的 shareType≠0 配置同样 0。
- 响应 `{pageVo, quantityTotal, productSalesTotal, shareAmountTotal, currencySymbol}`；**0 条时这四个汇总量是 `null` 而不是 `0`**，只读 pageVo.total。
- 说明：该 SQL 查 `ads_fms_share_fee_detail` 且 `flag='cost_share'`（服务端写死），本 token 公司这些月份**没有已分摊明细行**（不是参数错；同一时间 `data/page` 能返回待分摊数据）。

**C. `POST /share/detail/data/page`（指定待分摊数据分页）**

- 请求：`{pageNo,pageSize,id,dataShareType,dataShareDimension}`（后两者 DTO 默认 1/1，缺省不报错；`id` 必填，缺报 9999）。
- 用仓储费用配置：**`total=12` 条，分页正常**（`pageSize=10` 两页 10+2；`pageSize=5` 三页 5+5+2；第 2 页返回的是另一批店铺）。
- 记录 13 字段：`md5` / `companyCode` / `site` / `sellerId` / `userAccount` / `platformUserName` / `dateTimeSite` / `currencyCode` / `currencySymbol` / `feePrimaryType` / `feeTertiaryType` / `shareAmount` / `shareProductVO`（当时为空数组）。
- 样例：`HKHongJing_US_US` / US / 2026-11-07 11:36:18 / USD / `fba_inventory_fee`+`fba_storage_fee` / `shareAmount=-720.36`；其余 `homelody_US` -9.47、`hknovaflow_DE` -2,144.74、`hknovaflow_FR` -104.58、`hknovaflow_IT` -1.73（当页 5 条合计 -2,980.88）。
- 响应同时带 `dataShareType` / `dataShareDimension` / `costName`，**取自配置而非请求参数**（请求传 1/1，响应返回配置的 0/0、仓储费用）。
- **`pageNo` 返回的是总页数（`pageVo.getPages()`），不是当前页**：源码 `PageResult.builder().pageNo(pageVo.getPages())`；实测 `pageSize=10` 返回 `pageNo=2`、`pageSize=5` 返回 `pageNo=3`。**翻页/界面进度不要用这个 pageNo**，用自己传的页码。
- 报价口径提醒：这里的 `shareAmount` 是**待分摊的原始费用金额**（按店铺/SKU 聚合），不是已分摊结果；已分摊结果在 `share/detail/page`。

## 6. 排错映射 `[实测]`

| 返回 | 含义 | 下一步 |
|---|---|---|
| `No static resource xxx` | 路径错（前缀漏了或路径写错）| 用本文路径，且不带前导斜杠 |
| `登录失效，请重新登录` | token 与该 host 不匹配（换了环境） | 换对应环境 token，不要重试 |
| `column "date" does not exist` | **`summary` 漏了 `dateType`** | 补 `dateType: "d"` / `"m"` |
| `column "to_rmb_" does not exist` | **漏 `chargeType`** | 补 `ord` / `settle` |
| `getRecords() is null` | 该筛选期间无数据时的脏错误 | 换期间，不是接口故障 |
| `... selectOptionsConditions is null` | 缺/写错筛选数组 | `selectOptionsConditionList: []` |
| `BadSqlGrammarException: column "xxx" does not exist` | 动态列参数不全（如 `daily`、`costType`） | 按 §2 补齐，别猜列名 |
