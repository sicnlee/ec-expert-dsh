# 库存罗盘（GIC）Hologres 库表字段字典与口径说明

> 2026-12-04 实读整理。**只读探查**：系统表 + 少量聚合/抽样 SELECT，未对生产库做任何写入，凭据未落盘。

## ⛔ 红线（用户 2026-12-04 15:06 明确，最高优先级）

**专家团运行时绝对不能走数据库 SQL，只能走 `POST https://datacenter.eccang.com/gic/api/<path>` 接口请求。**

本文件是**补充资料**：用来把接口返回字段的业务含义、指标口径、数据分布理解准确，从而
①把自然语言翻译成正确的查询参数；②把接口返回的数值解释清楚；③判断异常值成因。
它**不是**查数通道 —— 专家包里不得出现任何 SQL 查询能力、数据库连接串或账号密码。

---

## 1. 库与实例全景

| 项 | 值 |
|---|---|
| 引擎 | Hologres 3.1.x（PostgreSQL 11.3 协议），端口 80 |
| 库 / schema | `bi` / `bi_xpj_ads`（`search_path` 默认 `public`，代码需全限定或配置 schema） |
| 同库 schema | 12 个业务 schema：`bi_xpj_ads`(58 表)、`bi_xpj_ads_test`(61)、`bi_xpj_profit_settlement`(52)、`bi_xpj_biz`(18)、`bi_erp_inventory`(12)、`bi_cockpit`(16)、`bi_datamagic`(18)、`bi_cssq`(7) 及其 `_test` 影子 |
| 命名规律 | `xpj_ads_*` 现行、`foreign_xpj_ads_*` 跨境影子表（多一个 `dt` 分区列）、`*_test` 测试 schema |
| 主表 | `bi_xpj_ads.xpj_ads_warehouse_inventory_detail`（**105 列**） |

影子表 `foreign_xpj_ads_warehouse_inventory_detail` = 主表 105 列 **+ `dt`**（共 106），约 1.28 亿行 —— 带日期分区的历史/跨境版本；**gic 代码只用主表**。

---

## 2. 主宽表 `xpj_ads_warehouse_inventory_detail`

### 2.1 物理属性（Hologres `hg_table_properties`）

| 属性 | 值 |
|---|---|
| 主键 / 分布键 | **`company_code, data_flag, seller_sku, warehouse_sku, warehouse_code`** |
| 存储 | `orientation=column`、`storage_format=orc`、`table_group=bi_tg_default`、`lifecycle_in_days=-1`（不过期） |
| 索引 | 36 个 text 维度列全部建 `bitmap_columns` + `dictionary_encoding_columns:auto`；聚类索引 1 个 |
| 数据粒度 | 公司 × 数据标记 × 卖家SKU × 仓库SKU × 仓库 |

### 2.2 字段字典（105 列，按用途分组）

**① 主键/租户/仓库标识（5）**
`company_code` · `data_flag` · `seller_sku` · `warehouse_sku` · `warehouse_code`（均 `text NOT NULL`）

**② 仓库与商品描述（text）**
`warehouse_country_code` · `warehouse_country_name` · `warehouse_name` · `pp_sku` ·
`product_id` · `pd_pic_url` · `product_title` · `product_title_en` · `parent_product_id`

**③ 产品款式 / 品类 / 品牌**
`pp_name` · `pp_shortname` · `pp_name_en` · `brand_name` ·
`warehouse_pc_name1_id/name` · `warehouse_pc_name2_id/name` · `warehouse_pc_name3_id/name`（一级/二级/三级品类）

**④ 负责人维度（市场归属 / 开发 / 销售）**
`warehouse_market_id` · `warehouse_market_name` · `warehouse_market_responsible_id/code/name` ·
`develop_responsible_id/code/name` · `seller_responsible_id/code/name`

> 概览四维 `dimension`：`market`(市场归属) / `category`(品类，用一级 `warehouse_pc_name1`) / `developResponsible` / `productStyle`(`pp_name`)；
> 明细下钻用的 `warehousePcId` 实际取列表行的 **`warehouse_pc_name1_id`**（数字字符串，如 `228`），不是中文品类名。

**⑤ 销量与销售额（24 列，动态列名来源）**
- `sales_amount_{7d|14d|30d|90d}_{usd|rmb|eur|jpy|gbp}` = **20 列**，`numeric(38,18)` → ⚠️ **无 `aud`（澳元）列**
- `qty_{7d|14d|30d|90d}_warehouse_sku` = 4 列，`bigint`（区间销量）
- `qty_{7d|14d|30d|90d}_warehouse_sku_avg` = 4 列，`numeric(38,18)`（**日均销量，可售天数分母**）

**⑥ 库存量（10 列）**
- 国内：`domestic_warehouse_{purchase_onway|qc_putway|onway|stock}_qty`（`bigint`）
- 海外：`overseas_warehouse_{purchase_onway|qc_putway|onway|stock}_qty`（`bigint`）
- FBA：`fba_warehouse_{onway|stock}_qty`（`numeric`，可小数）

**⑦ 库存金额（10 列，`numeric(38,18)`）**
同⑥的 10 个后缀换成 `_amount`：国内/海外各 4 + FBA 2。

**⑧ FBA 附加（4 列）**
`fba_warehouse_stock_twelve_month_{qty|amount}`（12 个月库龄）、
`fba_warehouse_stock_unsellable_{qty|amount}`（不可售）。

**⑨ 汇率（7 列）**
`local_currency_code`（本币，取值 RMB/USD/EUR/MXN/TWD/SGD/HKD）、
`to_{usd|rmb|eur|jpy|gbp|aud}_charge`（**6 列，含 AUD**）。
含义：金额以 RMB 为基准，`to_X_charge` = RMB → X 的换算系数（如 `to_usd_charge≈0.15`、`to_jpy_charge≈24`、`to_aud_charge≈0.22`），按公司/批次刷新，非全局固定。

**⑩ 货值/成本构成（10 列，仓库维度金额用）**
`{purchase_fee|purchase_shipping_fee|purchase_tariff_fee|transfer_shipping_fee|transfer_tariff_fee}_{onway|stock}_amount`
（采购费 / 采购头程运费 / 采购关税 / 调拨头程运费 / 调拨关税 × 在途 / 在库）

**⑪ 元数据（2 列）**
`mc_create_time`（`text`）、`local_currency_code`（已计⑨）

> 全表**没有 `snapshot_date` / `dt` 列** → 印证代码里 `InventorySearchConditionDto.snapshotDate` 仅声明、无使用。

### 2.3 数据画像（实读）

| 指标 | 值 |
|---|---|
| 实际行数 | **30,841,555**（与 `reltuples` 估算一致） |
| 客户 / 仓库 / 仓库SKU | **880** / **39,261** / **15,182,873** 个 distinct |
| `mc_create_time` | 全表**唯一值** `2026-12-04 12:38:16` → 整表全量覆盖写入，**无历史快照** |
| NULL | **全表零 NULL**；空值用字符串 **`ec_empty`** 占位（大写变体 `EC_EMPTY`） |
| `data_flag` | `0` = 29,079,360 行(94.3%)、878 客户；`1` = 1,762,195 行(5.7%)、544 客户 |
| `warehouse_code='ec_empty'` | **0 行**（代码里的固定过滤当前是空操作） |
| `product_id > '0'` | 过滤掉 292,207 行(0.95%)，有效 30,549,348 行 |
| 数据质量隐患 | 约 318,683 行 `to_rmb_charge = 0E-18`（≈0）→ 金额乘汇率归零；`domestic_warehouse_stock_qty` 全表合计 3.27e13 明显异常，**跨公司聚合无意义，必须按 `company_code` 隔离** |

**`data_flag` 含义（实锤）**：

| flag | domestic/overseas 库存 | FBA 库存 | 仓库数 | 解读 |
|---|---|---|---|---|
| `0` | 有值 | 极少 | 27,310 | **ERP 国内仓 / 海外仓** 数据 |
| `1` | **全为 0** | 有值（numeric 小数） | 12,034 | **纯 FBA / 平台仓** 数据 |

主键含 `data_flag` ⇒ 同一 SKU 可同时存在 flag=0 与 flag=1 两行；**代码不过滤 data_flag 是有意的**（两类库存都要计入可售天数）。

---

## 3. 代码口径 ↔ 数据库 交叉验证

### 3.1 ✅ 接口返回值可由宽表 SQL 精确复现（仅用于校验口径，非运行时通道）

页面客户埋点 `com_code=ntaycoee`，**库里实际 `company_code='ntaycoe'`（少一个 e）**。
按 `SummaryMapper.summary` 的口径（7d / RMB / 固定过滤）查询该客户：

| 指标 | SQL 结果 | 接口/页面 |
|---|---|---|
| 销售额 `sales_amount_7d_rmb` 合计 | **24,651,509.685** | ￥2,465.15w ✅ |
| 销量 `qty_7d_warehouse_sku` | **7,324** | 7,324 ✅ |
| 日均销量 `qty_7d_warehouse_sku_avg` | **1,046.286** | 1,046.286 ✅ |
| 六类库存量合计 | 48,797 | — |
| **可售天数** = 六类库存 ÷ 日均 | **46.638** | 46.638 ✅ |

→ 口径完全对齐：**可售天数 =（国内在途+国内在库+海外在途+海外在库+FBA在途+FBA在库）÷ `qty_{dayType}_warehouse_sku_avg`，分母为 0 归零；可售月 = 天 ÷ 30**。

### 3.2 ✅ AUD 报错根因（实锤）

宽表有 `to_aud_charge`，但**完全没有 `sales_amount_*_aud` 列**（只有 usd/rmb/eur/jpy/gbp 5 种）。
概览/产品/仓库列表类 Mapper 拼 `sales_amount_${dayType}_${currencyCode}` → 选 AUD 时列不存在 → SQL 报错。
前端 `InventoryCurrencyEnum` 有 6 种币种，实际**可用 5 种**。
另：`InventorySummaryMapper.summary` 的销售额固定用 `sales_amount_{dayType}_rmb`（不乘汇率），而库存金额类字段乘 `to_{cur}_charge` —— **跨币种对比时「销售额」与「货值」口径不同**，专家解释时须区分。

### 3.3 ✅ `ec_empty` 真相

`ec_empty` 是**维度值的占位符**（`pd_pic_url`、`pp_name`、`brand_name`、`warehouse_market_name`、`seller_responsible_name`、`seller_sku=EC_EMPTY` 等），Java 层统一转「未维护」。
`warehouse_code != 'ec_empty'` 在当前数据下过滤 0 行，是历史/防御性条件。

### 3.4 ✅ 汇率列与预计算金额列

RMB 本币行：`sales_amount_7d_usd ≈ sales_amount_7d_rmb × to_usd_charge`（均值 634.249 vs 634.396）→ 20 个 `sales_amount_*_{cur}` 是**预计算列**。
非 RMB 本币行两者不等（受 `local_currency_code` 影响）→ 专家解释币种差异时不要简单按汇率反推。

### 3.5 宽表有、gic 代码完全未引用的 **22 列**（可作为「解释维度」但接口拿不到）

`data_flag` · `seller_sku` · `pp_shortname` · `pp_name_en` · `warehouse_pc_name2_id/name` · `warehouse_pc_name3_id/name` ·
`brand_name` · `seller_responsible_id/code/name` ·
`domestic_warehouse_{purchase_onway|qc_putway}_{qty|amount}` ·
`overseas_warehouse_{purchase_onway|qc_putway}_{qty|amount}`（8 列，**采购在途 / 质检上架**，未计入可售天数）·
`local_currency_code` · `mc_create_time`

> 其中 8 个 `purchase_onway/qc_putway` 列最有业务价值：库存周转分析里「采购在途、质检待上架」是独立环节，但产品当前未消费 —— 专家给行动路径时可提示用户「这部分需到 ERP 查看，接口不提供」。

---

## 4. gic 相关表（同 schema，供理解字段来源）

| 表 | 行数(估) | 列数 | 用途 |
|---|---|---|---|
| `xpj_ads_warehouse_inventory_detail` | 3,084 万 | **105** | 主宽表，全部计算来源 |
| `xpj_dim_warehouse` | 93,669 | 19 | 仓库维表：`warehouse_id/code/type/status/country_code`、虚拟仓/调拨标识 |
| `xpj_dim_config_option_values` | 119 万 | 5 | 下拉选项：`option_type` / `option_label` / **`option_value`** / `option_ext` / `company_code`；**`option_type='6'` = 仓库下拉**（93,669 条，如 `GNC-CF`、`FBA_WALLBEYOND_UK`） |
| `xpj_biz_erp_wms_warehouse_market` | 463 | 10 | 市场归属设置（写表）：`market_name` / `market_user_id` / `market_status` / `cpy_code` |
| `xpj_biz_erp_wms_warehouse_market_map` | 3,002 | 10 | 市场↔仓库绑定（写表）：`warehouse_market_id` / `warehouse_id` / `is_delete` |
| `xpj_ads_erp_wms_ez_user` | 202,430 | 36 | ERP 用户/负责人（`user_id` / `user_name` / `company_code`） |
| `dim_pub_user_auth_order_manager` | 3,574 万 | 7 | 店铺权限：`company_code` / `user_id` / `user_account` / `user_name` / `real_name` |
| `xpj_dim_product_category` | 402,510 | — | 品类维表 |
| `xpj_ads_data_tasks` | 493 万 | — | 数据任务监控（hub-api 的 DataTask） |

> ⚠️ 下拉条件传 **`optionValue`**（如 `ATL-SM-2-US-JD`），**不是** `optionLabel`（中文名）；Yapi 未收录 `inventory-common/*` 这 5 个下拉接口。

---

## 5. 对专家团的实际用途（只做理解，不做查数）

1. **参数组装**：把「近30天」「美元」「美国仓」「品类」等自然语言，映射到 `dayType` / `currencyCode` / `selectOptionsConditionList[].selectType` 与合法取值；知道 AUD 不可用、下拉值要取 `optionValue`。
2. **结果解释**：把接口返回的 `summarySellableDay`、`salesAmount`、`summaryInventoryAmount`、`totalData`、`queryTotal` 等字段翻译成业务语言，并说明口径差异（如仓库汇总固定 30d、销售额不随币种换算）。
3. **异常判断**：可售天数突变先确认 `dayType`；货值为 0 可能是汇率为 0 或 FBA-only 数据；`ec_empty` = 未维护；跨维度 `sortField` 会触发 NPE。
4. **建议/行动路径**：基于「高货值+低可售天数 → 补货」「可售天数 >12 月 → 清仓/调拨」等业务规则，从接口数据下钻，不查库。

---

## 6. 凭据声明

- 本次连库只读，账号密码仅通过环境变量传入，**未写入任何文件**。
- 接口 token 由本地 `yecai_secure_call.py configure`授权一次后，持久存于用户级文件 `~/.dsh/yecai-center/yecai-runtime-token.local`（专家包之外，跨会话复用；过期后运行 `yecai_secure_call.py configure` 并重新发送原问题，在 DSH 的 Plugins 页面打开「易仓-业财中心专家团」点击「登录」重新登录（浏览器不可用时才用终端 configure），然后重新发送原问题并更新）；**绝不内置进专家包、绝不硬编码**。
- 本文不含任何明文凭据、用户隐私数据（用户表密码哈希等未收录）。
