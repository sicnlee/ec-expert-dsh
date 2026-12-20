# 报表域坑位清单

> **★ v1.4.0 集成适配（必读，优先于下文）**：本契约内化自独立 `amzprofit-center-v0.3.7`，端点 / 参数 / 口径 / 陷阱为实测资产、原样保留；但运行语境已并入业财中心总团——① 唯一 HTTP 通道是 `yecai_secure_call.py`，业务一律 `api --host datacenter --path /ratel/api/<接口>`、导出 `--path /ratel/export/export/executeExport`、导入走 `upload`；② 本包脚本 **无 `--allow-write` 参数**，下文出现的 `--allow-write` 一律理解为「写/导入前说明影响面 + 二次确认 + 按 6/7 项回传」的流程要求，不得照抄该参数；③ 下文 `resolve` 子命令**不集成**，公司码走总团 Phase 0.5 `userinfo --refresh` 回填；④ 下文三位代表人名（林澈/苏牧/顾砚）为原团三域分工，本团已**压缩为单一代表「沈岚」**一人承接三域，见 `../SKILL.md`。


> 只收「会静默失败或报看不懂的错」的项。每条都能对应到一次真实请求。

## 1. 参数类（不传就报错，报错信息不指向真因）

| 现象 | 真因 | 修法 |
|---|---|---|
| `column "to_rmb_" does not exist` | 缺 `chargeType`，SQL 拼成 `to_{币种}_` | 补 `chargeType=ord` 或 `settle` |
| `... "selectOptionsConditions" is null` | 字段名写错（正确是 `selectOptionsConditionList`）或不传 | 传 `[]` |
| `Cannot invoke "List.iterator()" because PageResult.getRecords() is null` | **该公司该期间没有数据**，不是接口坏 | 看 `total`；换期间或换公司确认 |
| `column "date" does not exist`（Hint 指向 `..._summary_daily.site`） | **`summary` 漏了 `dateType`**，子查询不生成 `date` 列 | 补 `dateType: "d"`（按天）/ `"m"`（按月） |
| `column "fba_purchase_cost_fee" does not exist` 等 | 动态列参数不全（`daily` / `costType` / 费用开关） | 按 `api-contract.md` §2 补齐，**不要猜列名** |
| `No static resource xxx` | 路径错：前缀漏了 / 路径写错 / Git Bash 把 `/path` 改写成 `C:/...` | 路径不带前导斜杠 |

## 2. 口径类（不报错，但结论会错）

| 坑 | 后果 |
|---|---|
| `chargeType` 用 `ord` 还是 `settle` 没说清 | 同一店铺同期间两个数，客户以为我们算错 |
| `currencyCode` 用 `RMB`（大写，照抄枚举） | 直接报列不存在；必须用小写 `rmb` |
| `ORIGINAL` 下多店铺却期望页脚汇总 | 后端返回空汇总（多币种相加无意义），被当成「没数据」 |
| **`queryTotal` 传 `ORIGINAL`** | **200 + 316 字段全零，不报错**——最容易误报成「本月没生意」。汇总必须传小写具体币种（`rmb` 等），见 `api-contract.md` §4 |
| 用 `currencyRate` / `toRmb` 做换算证据 | 两字段恒为 0；金额列已按 `currencyCode` 换算完，别再乘一次 |
| 只说「利润」不点名 | 同店同期 `platformGrossProfit` 1,464,880 与 `grossProfitTotal` 600,559 差一倍以上，必须点名口径 |
| **`queryTotal` 不传 `pageTotalType=1`** | 它默认只聚合**当前页**，同一个接口随 `pageSize` 给出不同「合计」（20/100/1000 → 112.9万/242.7万/254.5万）。必填 1 |
| 拿店铺维度合计去和 SKU 维度对平仓储费/广告费 | **同名列不同指标**：`storageFeeTotal` 店铺= `storageFee+longTermStorageFee`，SKU= `fbaMonthStorageFee+fbaLongtermStorageFee`（源码 `totalFee()` 按 `pageType` 分叉）。实测差 17,855.21，可精确拆到分项；销售类字段跨维守恒 |
| **对 `queryPage` 也传 `pageTotalType=1`** | 不报错，但返回 **1 条合计行**（`total=1`、`userAccount=null`）。会被当成「公司只有 1 家店」。只给 `queryTotal` |
| 拿仓库SKU 维度的仓储费/广告费与其他维度比 | 其 `fbaMonthStorageFee` 是其他维度的 **4.72 倍**（同笔费用按 159 个 warehouseSku 行展开）；该维度自身配对成立，跨维不可比。数量也多 16 |
| 以为负责人维度有上万行 | **只有 67 行**（`pageSize=100` 一次取完，已逐页检出核对）。之前记的 `total=18,409` 是给 `queryPage` 传了 `pageTotalType=1` 造成的假象，不是维度特性 |
| 用 `hiddenFields` 判断「这个字段这一期有没有值」 | 它是**被隐藏列的名**，实测是「合计为零」的子集但**不等**：有 3 个零值字段永不隐藏（`amountEvaluateFee`、`evaluatePurchaseCost`、`customFeeTotal`），数量还随期间/维度浮动（98~106 个）。判字段有没有值，看 `total` 里的数值 |
| 以为 `summary` 传给 `pageTotalType` 也会塌成一行 | `summary` 上无副作用（`list` 仍 30 天、`total` 不变），但按统一规则同样不传 |
| 去调 `*/queryPageTotal` 取页脚合计 | 本包**不纳管**这个端点（页面汇总一律 `queryTotal` + `pageTotalType=1`）。它源码里是「再查一次当前页 + 逐条 `totalFee` 重算」，强制 `format=0` 会把 ASIN 金额抹成 `null`，且只算当前页，翻页就换数 |
| 以为 `format` 只是格式化开关 | `format=0` 会让 ASIN 的金额列**变 `null`**（非零数值字段 74→47），数量不受影响。不要主动传 `format` |
| 要求两维度分币相等 | 聚合路径不同，全量出现 .29/.31/.37 级差；容差按 0.1 元 |
| 汇总时只取 `product_sales` 一行 | 少算 FBM 那半边销售额（见 `fee-item-map.md` 规则 2）|
| 拿 `*_total` 与明细列对账 | 汇总列不在 SQL 里算，必然「对不上」 |
| 不同维度比仓储费 | 店铺维度用 `storageFee+longTermStorageFee`，产品/负责人用 `fbaMonthStorageFee`，数字天然不同 |
| **交易明细省略 `costType`** | `dimension` 落成 `CTM`，SQL 拼出 `ctmpurchase_cost` → `column "ctmpurchase_cost" does not exist`（Hint 指向 `ctm_purchase_cost`）。报错指列名不指参数，`costType` 实际必填 |
| **交易明细传 `ORIGINAL` 做汇总，以为和利润报表一样全零** | 交易明细的 `query-total` 会把 `ORIGINAL` **静默切成 USD**（响应 `currencyCode=USD`，`total` 62,845.64）；利润报表才是全零。两域行为相反，禁止互相套用规则 |
| 把利润报表的「币种必须小写」套到交易明细 | 交易明细**大小写都收**（`rmb` 与 `RMB` 同值，下拉直接给大写）。利润报表传大写才报错 |
| 拿交易明细的店铺下拉数（231）比利润报表的（30） | 两者口径不同：交易明细列全部有交易的账号（含无数据/未授权），利润报表只列有利润数据的。**店铺数不可互比，也不可当「漏店」证据** |
| 想用 `query-refresh-page` / `save-refresh-data-log` 做「刷新成本」 | 两个端点在源码 `/* 废弃 */` 区段，**已剔除出纳管**（不调、不报），不要当能力。刷新走成本域 `flushSellerSkuCost` / `refreshHistoryOrderCost` |
| 交易明细一页拉 5000 行 | 不会报错、不会截断（照返 5000），内存和响应体都没有保护。对账按 `pageSize=1000` 分页 |
| 想用 `viewType` 让交易明细「少返回几列」 | 传 4 列子集仍返回 **57 列全量**（`viewType` 只控后端取数，响应按 VO 全字段输出）。窄表要自己裁 |
| 拿交易明细的 `total` 当利润 | 它只等于 `productSales + sellingFees + fbaFees`（首行 250.53−38.74−25.53=186.26≈186.25），**不含采购成本与头程**；利润走五维报表 |
| **订单汇总 `page/total` 传 `ORIGINAL` + 单店，却用 body 的 `userAccount` 过滤** | 单店判定只读 `selectOptionsConditionList` 的 `selectType=userAccount`，读不到就判「多店」→ 返回**空汇总（全 null）**。数字过滤是对的、页脚却是空的，最容易怀疑接口坏 |
| 拿订单汇总销售额顶利润报表 | 同店同期实测 **7,370,080.35 vs 2,344,998.22（3.14×）**，数量 18,162 vs 6,110。两页时间口径不同（订单侧发货/下单、报表侧结算），2026-12-15 业务确认**非问题/非缺陷**——**只能并列不能互顶** |
| 以为订单汇总的页脚也像利润报表那样随 `pageSize` 变 | `page/total` 实测 `pageSize=1` 与 `=1000` 同值（全量聚合）。随分页变的是利润报表的 `queryTotal`（缺 `pageTotalType=1`），**两个坑不要互推** |
| 看到订单详情金额全 0 就说「接口丢数」 | 未结算单（已发货、`postedDate` 空）详情与列表行**同为 0**（如 `028-0147775-3320346`：sales 0 / qty 2）。两侧一致，不是丢数 |
| 换 `costType` 后见 `productSalesTotal` 没变，就以为口径没生效 | `costType` 1/2/4/5 四值实测：316 字段里**只有 32 个随它变**（成本列 + `grossProfitTotal` / `grossProfitRate` / `propJson`），销售、数量、平台费、仓储费、平台毛利全相等。看 `productCostTotal` / `grossProfitTotal` 判断生效 |
| 以为 `costType=2`（FBA进销存）与 `=5`（月末加权）数字一样 | SellerSKU 11 月 `grossProfitTotal` 1,520,798.54 vs 1,520,666.24（差 132.30），`fbaPurchaseCost` -864,860.32 vs -13,833.30，只是净值接近，**不是同一口径** |
| 拿 `checkStyleDataExists` 传别家 `companyCode` 判别家有没有款式数据 | 实测传本机公司码、空体 `{}`、不存在的公司码**都返回 `existStyles=true`**；body 的 `companyCode` 不生效，只能判当前 token 公司。别把它当多公司开关 |
| 拿昨天记的绝对值做今天对平的基准 | 数据会刷新：12-15 复测 SellerSKU `storageFeeTotal` -38,537.64（12-14 记 -38,547.51），店铺 -56,402.78（原 -56,402.72）。跨日只比规则/结构，绝对值按当天重取 |
| 店铺划款 `list` 传了 `timeCondition` 却没有 `timeType` | `timeType` 只认 `operateTime` / `fundTransferTime`；漏传时 SQL 的 `<choose>` 无 `otherwise`，**整段时间条件被跳过**（不报错，变成不限时间）。要时间筛选必须显式带 `timeType`。测试环境有数据后已验证：同区间 `operateTime` 1,102 条 vs `fundTransferTime` 5 条 |
| 拿店铺划款生产 token 公司 `total=0` 判「接口没数据」 | 生产 token 公司（`ec2009226441`）在该表无行（跨 2025-01~2026-12 全 0）；但 ratel-test（SSO token、公司 `bth`）有 **3,161 条**。只能说「该公司无划款数据」，换环境/账号再判 |
| 用行内 `bindStatus` 字段判关联 | `list` 行内 `bindStatus` 返回 **null**；已关联/未关联看 `bindStatusText`（是/否），或请求体传 `bindStatus`（1 已关联 1,844 / 2 未关联 1,313 测试环境）筛选 |
| 把 `get-unbind-user-account-count` 与 `bindStatus=2` 的 `total` 当同一个数 | 测试环境实测 1,317 vs 1,313，绑定 1 条后 1,316 vs 1,312，**恒差 4**；源码/口径未定位，两个数不互顶；报告写明出处接口 |
| 拿店铺划款 `bindUserAccount` / `retryVerify` 当未验证，或当无风险写 | 两者已在 ratel-test 真调并回读（绑定 `702530570`、重对账 `985130108`）。但**高风险**：绑定把 `ec_account_empty` 改成真实店铺账号且**无解绑接口、不可经 API 回退**；重对账把 `verifyStatus` 2→3（对账中）并触发异步任务。生产写需逐次授权与影响面说明 |
| 对已关联的划款记录再调 `bindUserAccount` | HTTP 200 但 body 是 `eccang.error.code.9999` 系统异常 NPE（`DataResult.getData()` 为 null 被拆箱），**不是业务码**；绑定前先确认 `bindStatusText=否`（`userAccount` 为空或 `ec_account_empty`） |
| `bindUserAccount` 传错 `id` / 漏 `groupId` | 服务层按 `id` 判空并 `Long.parseLong(dto.getId())` 写 biz；查 ads 记录按 `companyCode + groupId`（且**漏 `groupId` 会退化成公司任意 1 条**）——必须传与 `id` 对应的 `groupId`；`userAccount` 须为该公司已授权店铺（`GET /platform/bind-user-accounts?sellerId=` 取同 sellerId 账号）；`site`/`platformUserName` 由服务端覆盖。成功后该行 `userAccountAuthStatus` 观察为 true→false |
| 用 `retryVerify` 试对账成功或 Open 的记录，疑惑报错不一致 | `Closed + 对账成功(1)` → `code.0012`「只能选择处理状态为Closed且对账状态为对账失败的列表进行重对账」；`Open` 记录 → `code.0002`「请选择数据」（SQL 先按 `group_end_date_bj <= verifyTime` 过滤，Open 无结束时间被筛掉，未走到状态校验）；`{}` → `500 缺少参数`。`ids` 传列表行 `id`（bigint 串） |
| `financial/detail/report/share/detail?id=` 以为会校验公司 | 源码 `getShareConfigAndCostById(companyCode,id)` 内部直接 `this.getById(id)`，**完全不用 companyCode**。实测 `id=1` 返回 `aigou` 公司 2022-01「移除费用」配置。只能按已知 id 取详情，**不得扫 id、不得当公司归属校验**；不存在的 id 报 9999（`MapFeeProfitVo` 反序列化错误） |
| 分摊明细 `share/detail/page` 的 `total=0` 以为是缺参数 | 它查 `ads_fms_share_fee_detail` 且 `flag='cost_share'`（服务端写死）；本 token 公司 2026-11 的 24 个配置及多个月份全 0，**是已分摊明细表无行**（同期 `data/page` 能返回 12 条待分摊数据）。且 0 条时 `quantityTotal`/`productSalesTotal`/`shareAmountTotal`/`currencySymbol` 返回 `null` 而非 0 |
| 用 `share/detail/data/page` 的响应 `pageNo` 翻页 | 源码 `PageResult.builder().pageNo(pageVo.getPages())`，它写的是**总页数**：`pageSize=10` 返回 2、`pageSize=5` 返回 3（当前页都是 1）。翻页以请求页码/`total` 为准 |
| 以为 `data/page` 的 `dataShareType` / `dataShareDimension` 由请求决定 | 响应的 `dataShareType` / `dataShareDimension` / `costName` 取自配置（请求传 1/1，响应回配置的 0/0、仓储费用）；DTO 两者默认 1/1，缺省不报校验错 |
| **拿看板数字和报表默认参数（`profitFormulaType=2`）比，直接判「对不上」** | ratel-test（`bth` / 2026-11）实测：看板 `top` 27 行合计 1,567,409.81、`incomeStatistic` grossProfit 1,567,409.74 / platformIncome 1,856,943.29 / platformExpend −289,533.55，这组数**等于报表 `profitFormulaType=1`（自定义公式）**；报表默认 2 为 1,219,417.64 / 1,910,031.79 / −693,642.49。看板固定用自定义公式，**对比前先把报表切到 1**，否则差的是公式不是 bug（生产旧公司 1107/0 属旧环境数据，单独留档不作基线） |
| 改 `updateProfitFormulaType` 后以为报表输出跟着变 | 实测 selected 2→1→2 回读切换正确，但同期 `sellerSku/queryTotal` 数值不变；报表认**请求参数** `profitFormulaType`，不读用户选中项。要换口径就在请求里显式传 `profitFormulaType` |
| 做完成本修改/导入立刻查报表，见没变就以为没生效 | 改成本（`updateBatch`）或导入（`sellerSkuFeeImport`）只改成本配置与 `fmsCostVersion`；2026-11 `grossProfitTotal` 在 55.75→99.99→恢复全程 −236.99。导入只触发「刷新最新订单」；历史月靠 `refreshHistoryOrderCost`，而它同日限次（`code.0003 该任务已经存在，禁止重复提交`，源码近 1 天即拒），测试环境 11:25 建的任务至 15:20 仍 `status=0`。结论只能写「成本配置已生效，报表待刷新任务执行后回查」（2026-12-15 业务确认该机制没问题，非缺陷） |
| 用 `sellerSkuFeeImport` 只填要改的那一列 | 模板空单元格会把已有值**清零**：实测导入 99.99 时该 SKU 原采购税费 7.248、头程运费 3.1469 被写成 0。只改单项用 `updateBatch` 并带齐原值，或导入时把其余列按原值填上 |
| 把五维字段级对平理解成「229 个字段全部可相加对齐」 | 实测五维 229 字段三源比对：核心 8 金额/数量列四值最大差 0.13（仓库SKU `grossProfitTotal`；数量列差 0）；`refundRate`/`grossProfitRate`/`roi` 是**比率列不可相加**（如日 `refundRate` 求和 4.49 而整体比率 4.9981、真实占比 0.126），另有 0.01~0.13 的聚合尾差；比对时比率列按重算公式验，不参与求和 |

## 3. 环境类

| 坑 | 表现 |
|---|---|
| 换环境不换 token | `登录失效，请重新登录`；不要重试，换对应环境 token |
| 少一个维度就下「没数据」的结论 | 本机 token 所属公司 **11 月有数据**（店铺 30 条 / SKU 509 条）。之前「全年 `total=0`」是叠加 `ORIGINAL` 汇总造成的假空集。空集要先换期间、换维度、换币种三重排除 |
| 用单一维度验证字段口径 | 店铺维度字段已实测对平，其余维度只到「参数通 + 三元对平」，**个别列的含义仍需按维度确认** |
| host 混用 | 业务查询在 `datacenter`；`ratel-test` / `ratel` 是另一套部署，token 不通用 |

## 4. 交付类

| 坑 | 表现 |
|---|---|
| 只回「导出任务已提交」 | 无链接=未交付；入口已确证（`operations/export-contract.md` §0），必须给可点链接且实际下载校验（HTTP 200 + 字节 > 0） |
| 把 `records: []` 说成「没有利润」 | 先确认期间、店铺范围、`chargeType` 三件事 |

## 5. 已确认不可用的探测路径（不要再试）

- `/mpf/**`、`/mfc/**` —— 那是另一个业务域（结算利润）的通道，与本域无关
- `/ratel/api/export/executeExport` —— 导出服务不在 ratel-api 里
- `/ratel/api/profit/dashboard/queryPage` —— 看板没有 `queryPage`，只有 `top` / `orderDashboard` 等 8 个具体端点
- `/ratel/api/order-summary/page` —— 正确是 `/order-summary/order/list`
