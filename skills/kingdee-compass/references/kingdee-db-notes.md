# 金蝶云星空 底层数据库表结构 — 熟读笔记

> **包内运行时资料（kingdee-compass / F 域）**：本文件为金蝶云星空域参考契约，由 `yecai-kingdee-representative` 承接；文中凭据与账号均已脱敏，禁止写入任何真实账号 / 密码 / 密钥。

> 资料来源：`<资料目录>/kingdee-explorer-v2.html`（金蝶云星空 数据库探索器，8.3MB 单文件）
> 熟读日期：2026-12-16。用途：金蝶云星空（K3Cloud）专家团 **数据字典层** 资料，与业务层/开发层/代码层三册并列。
> 配套机器可读文件：本目录 `kingdee-db-schema.json`（6271 表全量字段+双向外键）、`kingdee-db-foreignkeys.json`（1807 条外键原始清单）。
> **逐分类逐表逐字段完整字典**：`数据库字典/` 目录（`00-总览与索引.md` + 34 个分类文件 + `99-外键关系全量清单.md`，覆盖 6271 表 / 78137 字段 / 1807 外键全部逐行展开）。本册只讲规律与要点。
> ⚠️ 铁律不变：集成对象是**金蝶云星空 K3Cloud**，非金蝶云星辰 JDY。本库表名前缀 `T_`/`t_` 混用是金蝶真实物理表命名（大小写不敏感场景），查询时按库实际大小写。

---

## 0. 数据规模与文件语义

| 维度 | 数量 | 说明 |
|---|---|---|
| 表清单 TABLES | 6275 行 / 6271 唯一 | id / name / module / cols；有 4 行重复（`T_CRM_COMPRODUCT_L`/`T_CRM_COMPETITOR_L`/`T_CRM_COMPETITOR`/`T_CRM_COMPRODUCT`） |
| 表字段字典 TMAP | 6271 | 唯一表数，与 TABLES 去重后一致，含每表 columns |
| 字段总数 | 78137 | 逐表累加 |
| 外键 REFS | 1807 | code/pt 父表/ct 子表/pc 父列/cc 子列/mod |
| 关联索引 REL | 2361 | 表→相关表邻接表（双向已展开） |
| 模块 MODS | 38 | t 表数 / c 列数 / r 关系数 |

字段列语义（`columns[]` 每项）：`c`=字段编码（如 `FID`）、`n`=中文名、`d`=数据类型、`l`=长度、`m`=`1` 必填 / `N` 非必填。
页面判定主键规则：**`FID`=主表内码，`FENTRYID`=分录内码**（未显式标 PK，靠字段名识别）。

---

## 1. 38 个模块地图（按表数排序）

| 模块 | 表数 | 字段数 | 外键数 | 定位 |
|---|---:|---:|---:|---|
| MFG制造 | 1005 | 14522 | 299 | 生产/委外/MRP，最大模块 |
| BOS | 966 | 6876 | 297 | 平台元数据/工作流/权限，系统骨架 |
| SCM供应链 | 798 | 13740 | 302 | 采购/销售/库存，单据最多 |
| FIN财务 | 674 | 9264 | 197 | 总账/应收/应付/固定资产/出纳，易仓结算利润主战场 |
| 集团财务 | 361 | 3761 | 117 | 银行对账/内部往来/合并报表 |
| PLM | 261 | 1889 | 0 | 产品生命周期 |
| BD基础 | 241 | 2951 | 103 | 物料/供应商/客户/科目/币别等基础资料 |
| TM_FIN财务 | 234 | 3165 | 0 | 财务临时表/中间表（TM_=临时/中间层） |
| TM_SCM供应链 | 188 | 2663 | 0 |  |
| TM_成本管理 | 166 | 2807 | 0 |  |
| ECC_电商中心 | 159 | 2019 | 94 | 金蝶电商模块，含订单/物流/会员/售后 |
| 成本管理 | 146 | 1584 | 1 | 产品成本核算 |
| SCO供应链协同 | 139 | 1795 | 96 |  |
| CRM | 128 | 1426 | 17 | 客户关系 |
| HR | 122 | 1625 | 72 |  |
| PA | 101 | 1065 | 78 |  |
| CP客户门户 | 82 | 1016 | 37 |  |
| 阿米巴经营会计 | 75 | 811 | 14 |  |
| SRM供应商协同管理 | 71 | 599 | 2 |  |
| ATS考勤 | 66 | 968 | 34 |  |
| TM_MFG制造 | 64 | 1167 | 0 |  |
| CDP协同开发平台 | 48 | 377 | 20 |  |
| HC健康中心 | 43 | 372 | 9 |  |
| TM_BOS | 36 | 243 | 0 |  |
| 多语言 | 29 | 348 | 17 |  |
| TM_FA固定资产 | 16 | 268 | 0 |  |
| TM_CRM | 15 | 189 | 0 |  |
| TM_SCO供应链协同 | 15 | 180 | 0 |  |
| TM_集团财务 | 10 | 322 | 0 |  |
| CTRL控件库 | 7 | 46 | 0 |  |
| TM_ECC_电商中心 | 5 | 89 | 0 |  |
| Mobile移动应用 | 2 | 13 | 0 |  |
| TM_BD基础 | 1 | 10 | 0 |  |
| TM_CP_客户门户 | 1 | 21 | 0 |  |
| RETAIL零售 | 0 | 0 | 0 |  |
| TM_Mobile移动应用 | 0 | 0 | 0 |  |
| TM_RETAIL零售 | 0 | 0 | 0 |  |
| TM_阿米巴经营会计 | 0 | 0 | 0 |  |

> **TM_ 前缀 = 临时/中间表族**（TM_FIN/TM_SCM/TM_MFG/TM_BOS 等），外键 r=0，是计算/同步中间层，不是业务单据主表。RETAIL零售/阿米巴 TM 层为空表占位。

---

## 2. 命名规律（熟读提炼）

1. **表前缀=业务域**：`T_GL_`总账凭证、`T_AR_`应收、`T_AP_`应付、`T_FA_`固定资产、`T_STK_`存货、`T_CB_`成本、`T_BD_`基础资料、`T_PUR_`采购、`T_SAL_`销售、`T_ECC_`电商、`T_CN_`集团财务、`T_META_`元数据、`T_WF_`工作流、`T_SEC_`权限、`T_HR_`人力。
2. **后缀=`_L` 多语言表**（1157 张，占比最高）；`_LK` 单据转换/状态迁移关联表；`_ENTRY`表体分录；`_C`核算表；`_R`关联关系；`_T/_TEMP`临时；`_H`历史。`_L` 表通常只有 `FID/FLOCALEID/FNAME...` 几列。
3. **主键双雄**：`FID`（表头/基础资料内码）、`FENTRYID`（分录内码）；`FPKID`（1230 表，物理自增主键）、`FDETAILID`（核算维度明细）。
4. **金额精度统一** `decimal(23,10)`（10116 列）；布尔/状态多 `char(1)`；组织外键 `FCreateOrgID/FUseOrgID/FAcctOrgID/FOwnerOrgID`；币别 `FCurrencyID/FBaseCurrencyID`。
5. **审核流字段**：`FDOCUMENTSTATUS`（单据状态 823 表）、`FAPPROVERID/FAPPROVEDATE`（审批人/日期）、`FFORBIDSTATUS/FFORBIDDATE/FFORBIDDERID`（禁用）、`FCREATORID/FCREATEDATE/FMODIFIERID/FMODIFYDATE`（创建/修改）。这是金蝶所有单据表的通用骨架。

### 高频通用字段字典（跨表出现次数）

| 字段 | 出现表数 | 含义 |
|---|---:|---|
| FID | 3909 | 内码(主键) |
| FENTRYID | 1639 | 分录内码 |
| FPKID | 1230 | 物理主键 |
| FLOCALEID | 925 | 语言ID |
| FCREATEDATE | 888 | 创建日期 |
| FCREATORID | 851 | 创建人 |
| FDOCUMENTSTATUS | 823 | 单据状态 |
| FSEQ | 793 | 序号 |
| FMODIFIERID | 780 | 修改人 |
| FMODIFYDATE | 780 | 修改日期 |
| FNAME | 756 | 名称 |
| FDESCRIPTION | 681 | 描述 |
| FNUMBER | 647 | 编码 |
| FFORBIDSTATUS | 559 | 禁用状态 |
| FBILLNO | 518 | 单据编号 |
| FMATERIALID | 517 | 物料内码 |
| FEntryID | 455 | 分录内码(异体写法) |
| FFORBIDDATE | 419 | 禁用日期 |
| FAPPROVERID | 409 | 审核人 |
| FAPPROVEDATE | 408 | 审核日期 |
| FFORBIDDERID | 370 | 禁用人名 |
| FUNITID | 325 | 计量单位 |
| FAUXPROPID | 301 | 辅助属性 |
| FBASEUNITID | 299 | 基本单位 |
| FCURRENCYID | 298 | 币别 |
| FDATE | 294 | 日期 |
| FBOMID | 265 | BOM内码 |
| FCREATEORGID | 263 | 创建组织 |
| FUSEORGID | 260 | 使用组织 |
| FBILLTYPEID | 252 | 单据类型 |
| FORGID | 251 | 组织 |
| FDETAILID | 248 | 核算维度 |
| FAMOUNT | 244 | 金额(本位币) |
| FMASTERID | 240 | 主内码 |
| FSTOCKID | 232 | 仓库内码 |

---

## 3. 外键拓扑：枢纽表（被引用最多 = 改它影响面最大）

| 被引用次数 | 父表 | 中文名 |
|---:|---|---|
| 11 | `T_BD_MATERIAL` | t_bd_material(物料) |
| 11 | `t_wf_template` | t_wf_template(流程模板) |
| 8 | `T_BAS_DETECTIONTASK` | T_BAS_DETECTIONTASK(检测执行任务) |
| 8 | `T_FA_CARD` | T_FA_CARD(卡片主信息) |
| 8 | `T_HR_EMPINFO` | T_HR_EMPINFO[雇佣人员] |
| 8 | `T_MRP_COMPUTEBILL` | T_MRP_COMPUTEBILL(MRP模型--计算单据头) |
| 8 | `T_PLN_MRPOPTION` | T_PLN_MRPOPTION(计划方案单据头信息) |
| 8 | `T_SUB_PPBOMENTRY` | T_SUB_PPBOMENTRY(委外用料清单子项明细) |
| 8 | `T_PUR_XPOORDERENTRY` | T_PUR_XPOORDERENTRY(采购订单新变更单明细) |
| 8 | `T_PUR_POORDERENTRY` | T_PUR_POORDERENTRY(采购订单明细) |
| 7 | `t_BD_Supplier` | t_bd_supplier(供应商) |
| 7 | `T_META_OBJECTTYPE` | t_meta_objecttype(业务对象) |

> `T_BD_MATERIAL`(物料)、`t_wf_template`(流程模板) 各被 11 张表引用，是全库两大枢纽；`T_FA_CARD`(资产卡片)、`T_HR_EMPINFO`(员工)、采购订单分录 `T_PUR_POORDERENTRY` 各 8 次。易仓同步/核算改这些表要格外小心。

外键按模块分布：SCM供应链 302 / MFG制造 299 / BOS 298 / FIN财务 197 / 集团财务 117 / BD基础 103 / SCO 96 / ECC电商 94 —— 关系密集在供应链与制造，TM 中间层全部 0 外键。

---

## 4. 易仓对接最相关的 9 大表族（逐族精读入口）

| 表族 | 表数 | 精读要点 |
|---|---:|---|
| GL总账凭证 | 109 | 凭证/余额/现金流量/自动转账/对账方案。核心 T_GL_VOUCHER(凭证头)+T_GL_VOUCHERENTRY(分录)。 |
| AR应收 | 71 | 应收单/收款单/核销单/状态迁移_LK。t_AR_receivable(应收单头)、T_AR_Matck(核销单)。 |
| AP应付 | 84 | 应付单/付款单/核销。T_AP_PAYABLEFIN(应付财务信息)、T_AP_MatchScheme(核销方案)。 |
| FA固定资产 | 111 | 卡片/折旧/变动/盘点/处置。T_FA_CARD(卡片主信息)是枢纽。 |
| STK存货 | 210 | 出入库/盘点/批号/ABC。含 _C 核算表、_LK 关联表、_TAX 税组合。 |
| CB成本 | 122 | 费用分配标准/共耗材料分配/成本核算过程表(_H历史)。 |
| BD基础资料 | 276 | 物料/供应商/币别/科目/汇率/部门/业务员，最多 _L 多语言表。 |
| ECC电商中心 | 114 | 订单/物流/会员/售后，含 AFTERSALEORDER_C 财务信息表——易仓电商账单关注。 |
| CN集团财务 | 103 | 银行对账/内部账户/收付款用途/票据背书。 |

### 4.1 凭证主链路（业财落账的核心，逐字段看过）

`T_GL_VOUCHER`（凭证头，44 字段）关键列：`FVoucherID`内码 / `FACCOUNTBOOKID`账簿 / `FACCTORGID`核算组织 / `FYEAR`+`FPERIOD`期间 / `FBILLNO`序号 / `FVOUCHERGROUPID`凭证字 / `FVOUCHERGROUPNO`凭证号 / `FDEBITTOTAL`+`FCREDITTOTAL`借贷总金额 / `FBASECURRENCYID`本位币。

`T_GL_VOUCHERENTRY`（凭证分录，27 字段）关键列：`FVoucherID`回主表 / `FENTRYID`分录内码 / `FACCOUNTID`会计科目 / `FDetailID`核算维度 / `FAMOUNTFOR`原币金额 / `FAMOUNT`本位币金额 / `FCURRENCYID`+`FEXCHANGERATETYPE`+`FEXCHANGERATE`币别汇率三件套 / `FDC`借贷方向 / `FMEASUREUNITID`+`FUNITPRICE`+`FQUANTITY`数量金额。

> 与业务手册互证：**单据审核 → 生成凭证 → 进 T_GL_VOUCHER 才算入账**。易仓结算利润若需读金蝶账，凭证表是终点；前面还有应收/应付/存货核算表。

---

## 5. 熟读边界与检索方式

- 已逐表逐字段程序化通读全库（6271 表 / 78137 字段 / 1807 外键），全量明细落在 `kingdee-db-schema.json`，按表名 key 直取某表全部字段与双向外键（`fk_in` 本表引用谁、`fk_out_count` 被谁引用、`related` 相关表）。
- 人读文档只提炼规律与高频表；**任一具体表字段用 JSON 检索**，不再靠肉眼翻 HTML。
- ⚠️ 本库是**表结构字典**（物理表/字段/关系），不含字段取值枚举与业务规则；值域/单据状态含义仍以开发学习资料册 + 两个代码工程 docs 为准，三者不可互替。
- 大小写：`TABLES`/`TMAP` 中表名 `T_XXX` 与 `t_xxx` 并存（同一 physical table 的不同录入），检索建议 `.upper()` 归一。
