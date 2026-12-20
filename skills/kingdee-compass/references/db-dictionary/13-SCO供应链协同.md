# 分类 13：SCO供应链协同

> 表数 **139** ｜ 字段总数 **1795** ｜ 本模块外键 **96** ｜ 索引：`00-总览与索引.md`
> 定位：供应链协同

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `T_SPM_PROMOTIONAPPLY` | T_SPM_PROMOTIONAPPLY(促销申请) | 37 | 7 | 7 | 0 |
| 2 | `T_SPM_PROMOTIONAPPRAISE` | T_SPM_PROMOTIONAPPRAISE（促销结案报告） | 14 | 7 | 7 | 0 |
| 3 | `T_DRP_CHANNEL` | T_DRP_CHANNEL(渠道档案) | 42 | 6 | 5 | 1 |
| 4 | `T_RPM_RPMODE` | T_RPM_RPMODE(返利模式) | 5 | 6 | 5 | 1 |
| 5 | `T_SPM_PROMOTIONPOLICY` | T_SPM_PROMOTIONPOLICY(促销政策) | 24 | 5 | 4 | 1 |
| 6 | `T_SPM_PROMOTIONMODE` | T_SPM_PROMOTIONMODE(促销模式) | 7 | 5 | 3 | 2 |
| 7 | `T_RPM_RPPOLICY` | T_RPM_RPPOLICY(返利政策) | 19 | 4 | 3 | 1 |
| 8 | `T_DRP_CHANNELDISTRIBUTION` | T_DRP_CHANNELDISTRIBUTION(经销代理商表) | 23 | 3 | 3 | 0 |
| 9 | `T_DRP_CHANNELNETSTORES` | T_DRP_CHANNELNETSTORES(网店档案表) | 21 | 3 | 3 | 0 |
| 10 | `T_DRP_CHANNELSTORES` | T_DRP_CHANNELSTORES(门店档案表) | 21 | 3 | 3 | 0 |
| 11 | `T_DRP_ORGBRANCH` | T_DRP_ORGBRANCH(分支机构) | 19 | 3 | 3 | 0 |
| 12 | `T_DRP_REORDERMODE` | T_DRP_REORDERMODE(补货模式) | 7 | 3 | 3 | 0 |
| 13 | `T_RPM_ACCOUNTBALANCERULE` | T_RPM_ACCOUNTBALANCERULE(返利余额使用规则) | 15 | 3 | 3 | 0 |
| 14 | `T_RPM_RETURNCYCLE` | T_RPM_RETURNCYCLE(返利周期) | 8 | 3 | 3 | 0 |
| 15 | `T_SPM_PROMOTIONTYPE` | T_SPM_PROMOTIONTYPE(促销类型) | 4 | 3 | 3 | 0 |
| 16 | `T_RPM_RETURNPROFITWAY` | T_RPM_RETURNPROFITWAY(返利方式) | 7 | 3 | 2 | 1 |
| 17 | `T_SPM_PROMOTIONWAY` | T_SPM_PROMOTIONWAY(促销方式) | 5 | 3 | 2 | 1 |
| 18 | `T_DRP_CHANNELGROUP` | T_DRP_CHANNELGROUP(渠道档案分组) | 7 | 2 | 2 | 0 |
| 19 | `T_DRP_NEEDAPP` | T_DRP_NEEDAPP(要货申请单) | 33 | 2 | 2 | 0 |
| 20 | `T_DRP_PSQL` | T_DRP_PSQL(元素SQL) | 24 | 2 | 2 | 0 |
| 21 | `T_DRP_REORDERDD` | T_DRP_REORDERDD[智能补货调度表] | 12 | 2 | 2 | 0 |
| 22 | `T_DRP_STOCKCHANNEL` | T_DRP_STOCKCHANNEL(库存渠道) | 21 | 2 | 2 | 0 |
| 23 | `T_RPM_ACCOUNT` | T_RPM_ACCOUNT(返利账户) | 14 | 2 | 2 | 0 |
| 24 | `T_RPM_RETURNPROFITTYPE` | T_RPM_RETURNPROFITTYPE(返利类型) | 4 | 2 | 2 | 0 |
| 25 | `T_SPM_PROMOTIONCOUNT` | T_SPM_PROMOTIONCOUNT(促销政策促销累计统计表) | 22 | 2 | 2 | 0 |
| 26 | `T_SPM_PROMOTIONPROJECTGROUP` | T_SPM_PROMOTIONPROJECTGROUP(促销费用项目分类（废弃）) | 7 | 2 | 2 | 0 |
| 27 | `T_DRP_CHANNELSOURCE` | T_DRP_CHANNELSOURCE(渠道供货信息) | 12 | 2 | 1 | 1 |
| 28 | `T_DRP_CHANNELSTOCK` | T_DRP_CHANNELSTOCK(渠道仓库信息) | 9 | 2 | 1 | 1 |
| 29 | `T_DRP_FACTOR` | T_DRP_FACTOR(方案元素) | 16 | 2 | 1 | 1 |
| 30 | `T_RPM_ACCOUNTBALANCE` | T_RPM_ACCOUNTBALANCE(返利账户余额表) | 19 | 2 | 1 | 1 |
| 31 | `T_RPM_RPMODEENTRY` | T_RPM_RPMODEENTRY(返利模式属性说明) | 5 | 2 | 1 | 1 |
| 32 | `T_SPM_PROMOTIONAPPLYENTRY` | T_SPM_PROMOTIONAPPLYENTRY(促销申请分录表) | 6 | 2 | 1 | 1 |
| 33 | `T_SPM_PROMOTIONAPPLYORG` | T_SPM_PROMOTIONAPPLYORG（促销申请组织范围） | 9 | 2 | 1 | 1 |
| 34 | `T_SPM_PROMOTIONMODEENTRY` | T_SPM_PROMOTIONMODEENTRY(促销模式分录) | 5 | 2 | 1 | 1 |
| 35 | `T_SPM_PROMOTIONPROJECT` | T_SPM_PROMOTIONPROJECT(促销费用项目（废弃）) | 13 | 2 | 1 | 1 |
| 36 | `T_DRP_CHANNELTYPE` | T_DRP_CHANNELTYPE(渠道类别) | 17 | 1 | 1 | 0 |
| 37 | `T_DRP_DISTRIBUTION` | T_DRP_DISTRIBUTION(配送单) | 23 | 1 | 1 | 0 |
| 38 | `T_DRP_ELEMENT` | T_DRP_ELEMENT(方案要素) | 17 | 1 | 1 | 0 |
| 39 | `T_DRP_PLAN` | T_DRP_PLAN(要补货方案) | 16 | 1 | 1 | 0 |
| 40 | `T_DRP_REORDERBILL` | T_DRP_REORDERBILL(补货单) | 23 | 1 | 1 | 0 |
| 41 | `T_DRP_SYNDATACONFIG` | T_DRP_SYNDATACONFIG(同步数据配置) | 10 | 1 | 1 | 0 |
| 42 | `T_RPM_RPSTATEMENT` | T_RPM_RPSTATEMENT(返利结算单) | 23 | 1 | 1 | 0 |
| 43 | `T_RPM_RPPOLICYENTRY` | T_RPM_RPPOLICYENTRY(返利政策明细) | 27 | 2 | 0 | 2 |
| 44 | `T_RPM_RPSTATEMENTENTRY` | T_RPM_RPSTATEMENTENTRY(返利结算单明细) | 29 | 2 | 0 | 2 |
| 45 | `T_DRP_CHANNELDISTRIBUTION_L` | T_DRP_CHANNELDISTRIBUTION_L(经销代理商多语言表) | 7 | 1 | 0 | 1 |
| 46 | `T_DRP_CHANNELGROUP_L` | T_DRP_CHANNELGROUP_L(渠道分组多语言) | 5 | 1 | 0 | 1 |
| 47 | `T_DRP_CHANNELNETSTORES_L` | T_DRP_CHANNELNETSTORES_L(网店档案多语言表) | 7 | 1 | 0 | 1 |
| 48 | `T_DRP_CHANNELPERSON` | T_DRP_CHANNELPERSON(渠道联系信息) | 8 | 1 | 0 | 1 |
| 49 | `T_DRP_CHANNELRECEIVE` | T_DRP_CHANNELRECEIVE(渠道网络--收货渠道) | 3 | 1 | 0 | 1 |
| 50 | `T_DRP_CHANNELSRCMATERIAL` | T_DRP_CHANNELSRCMATERIAL(渠道供货物料信息) | 11 | 1 | 0 | 1 |
| 51 | `T_DRP_CHANNELSTOCKMATERIAL` | T_DRP_CHANNELSTOCKMATERIAL(渠道仓库物料信息) | 8 | 1 | 0 | 1 |
| 52 | `T_DRP_CHANNELSTORES_L` | T_DRP_CHANNELSTORES_L(门店档案多语言表) | 7 | 1 | 0 | 1 |
| 53 | `T_DRP_CHANNELTYPE_L` | T_DRP_CHANNELTYPE_L(渠道类别) | 5 | 1 | 0 | 1 |
| 54 | `T_DRP_CHANNEL_L` | T_DRP_CHANNEL_L(渠道档案多语言) | 7 | 1 | 0 | 1 |
| 55 | `T_DRP_DATASYNCONFIG` | T_DRP_DATASYNCONFIG(数据同步配置) | 20 | 1 | 0 | 1 |
| 56 | `T_DRP_DISTRIBUTIONCONTACT` | T_DRP_DISTRIBUTIONCONTACT(经销代理商联系信息表) | 8 | 1 | 0 | 1 |
| 57 | `T_DRP_DISTRIBUTIONENTRY` | T_DRP_DISTRIBUTIONENTRY(配送单明细) | 34 | 1 | 0 | 1 |
| 58 | `T_DRP_DISTRIBUTIONSTOCK` | T_DRP_DISTRIBUTIONSTOCK(经销代理商仓库信息表) | 6 | 1 | 0 | 1 |
| 59 | `T_DRP_ELEMENT_L` | T_DRP_ELEMENT_L(方案要素多语言) | 7 | 1 | 0 | 1 |
| 60 | `T_DRP_FACTOR_L` | T_DRP_FACTOR_L(方案元素多语言) | 5 | 1 | 0 | 1 |
| 61 | `T_DRP_MATERIALEXTEND` | T_DRP_MATERIALEXTEND(物料分销特性) | 20 | 1 | 0 | 1 |
| 62 | `T_DRP_NEEDAPPENTRY` | T_DRP_NEEDAPPENTRY(要货申请单明细) | 42 | 1 | 0 | 1 |
| 63 | `T_DRP_NEEDAPPENTRY_F` | T_DRP_NEEDAPPENTRY_F(要货申请单明细_财务信息) | 28 | 1 | 0 | 1 |
| 64 | `T_DRP_NETSTORESCONTACT` | T_DRP_NETSTORESCONTACT(网店联系信息表) | 8 | 1 | 0 | 1 |
| 65 | `T_DRP_NETSTORESSTOCK` | T_DRP_NETSTORESSTOCK(网店仓库信息表) | 6 | 1 | 0 | 1 |
| 66 | `T_DRP_ORGBRANCHCONTACT` | T_DRP_ORGBRANCHCONTACT(分支机构联系人) | 8 | 1 | 0 | 1 |
| 67 | `T_DRP_ORGBRANCHSTOCK` | T_DRP_ORGBRANCHSTOCK(分支机构仓库信息表) | 6 | 1 | 0 | 1 |
| 68 | `T_DRP_ORGBRANCH_L` | T_DRP_ORGBRANCH_L(分支机构多语言表) | 7 | 1 | 0 | 1 |
| 69 | `T_DRP_PLAN_L` | T_DRP_PLAN_L(要补货方案多语言) | 7 | 1 | 0 | 1 |
| 70 | `T_DRP_PSQL_L` | T_DRP_PSQL_L(元素SQL多语言) | 5 | 1 | 0 | 1 |
| 71 | `T_DRP_REORDERBILLENTRY` | T_DRP_REORDERBILLENTRY(补货单明细) | 40 | 1 | 0 | 1 |
| 72 | `T_DRP_REORDERDD_RESULT` | T_DRP_REORDERDD_RESULT[补货计算结果表] | 7 | 1 | 0 | 1 |
| 73 | `T_DRP_REORDERDD_SUP` | T_DRP_REORDERDD_SUP[智能补货调度供货渠道表] | 3 | 1 | 0 | 1 |
| 74 | `T_DRP_REORDERMODEENTRY` | T_DRP_REORDERMODEENTRY(补货模式分录) | 5 | 1 | 0 | 1 |
| 75 | `T_DRP_REORDERMODE_L` | T_DRP_REORDERMODE_L(补货模式多语言) | 5 | 1 | 0 | 1 |
| 76 | `T_DRP_STOCKCHANNELCONT` | T_DRP_STOCKCHANNELCONT(库存渠道联系信息表) | 8 | 1 | 0 | 1 |
| 77 | `T_DRP_STOCKCHANNEL_L` | T_DRP_STOCKCHANNEL_L(库存渠道) | 7 | 1 | 0 | 1 |
| 78 | `T_DRP_STORESCONTACT` | T_DRP_STORESCONTACT(门店联系信息表) | 8 | 1 | 0 | 1 |
| 79 | `T_DRP_STORESSTOCK` | T_DRP_STORESSTOCK(门店仓库信息表) | 6 | 1 | 0 | 1 |
| 80 | `T_RPM_ACCOUNTBALANCERULEENTRY` | T_RPM_ACCOUNTBALANCERULEENTRY(返利余额使用规则明细) | 13 | 1 | 0 | 1 |
| 81 | `T_RPM_ACCOUNTBALANCERULE_L` | T_RPM_ACCOUNTBALANCERULE_L(返利余额使用规则多语言表) | 5 | 1 | 0 | 1 |
| 82 | `T_RPM_ACCOUNTUPDATEDETAIL` | T_RPM_ACCOUNTUPDATEDETAIL(返利账户流水账) | 21 | 1 | 0 | 1 |
| 83 | `T_RPM_ACCOUNT_L` | T_RPM_ACCOUNT_L(返利账户多语言表) | 5 | 1 | 0 | 1 |
| 84 | `T_RPM_BALANCERULEAPTENTRY` | T_RPM_BALANCERULEAPTENTRY(返利余额使用规则指定商品表) | 8 | 1 | 0 | 1 |
| 85 | `T_RPM_RETURNCYCLE_L` | T_RPM_RETURNCYCLE_L(返利周期多语言表) | 4 | 1 | 0 | 1 |
| 86 | `T_RPM_RETURNPROFITTYPE_L` | T_RPM_RETURNPROFITTYPE_L(返利类型多语言表) | 5 | 1 | 0 | 1 |
| 87 | `T_RPM_RETURNPROFITWAY_L` | T_RPM_RETURNPROFITWAY_L(返利方式多语言表) | 5 | 1 | 0 | 1 |
| 88 | `T_RPM_RPMODEBASISEENTRY` | T_RPM_RPMODEBASISEENTRY(返利模式依据) | 7 | 1 | 0 | 1 |
| 89 | `T_RPM_RPMODEENTRY_L` | T_RPM_RPMODEENTRY_L(返利模式属性多语言表) | 5 | 1 | 0 | 1 |
| 90 | `T_RPM_RPMODEOBJENTRY` | T_RPM_RPMODEOBJENTRY(返利模式对象) | 4 | 1 | 0 | 1 |
| 91 | `T_RPM_RPMODE_L` | T_RPM_RPMODE_L(返利模式多语言表) | 4 | 1 | 0 | 1 |
| 92 | `T_RPM_RPPOLICYCUSTOMER` | T_RPM_RPPOLICYCUSTOMER(返利政策参与客户) | 8 | 1 | 0 | 1 |
| 93 | `T_RPM_RPPOLICYSALEORG` | T_RPM_RPPOLICYSALEORG(返利政策参与组织) | 4 | 1 | 0 | 1 |
| 94 | `T_SPM_PRAISEERENTRY` | T_SPM_PRAISEERENTRY(促销结案报告促销明细信息) | 19 | 1 | 0 | 1 |
| 95 | `T_SPM_PROMOTIONAPPLYCUST` | T_SPM_PROMOTIONAPPLYCUST(促销申请单客户范围) | 6 | 1 | 0 | 1 |
| 96 | `T_SPM_PROMOTIONAPPLYENTRY_F` | T_SPM_PROMOTIONAPPLYENTRY_F(促销申请分录财务信息) | 18 | 1 | 0 | 1 |
| 97 | `T_SPM_PROMOTIONAPPLYENTRY_L` | T_SPM_PROMOTIONAPPLYENTRY_L(促销申请分录多语言) | 5 | 1 | 0 | 1 |
| 98 | `T_SPM_PROMOTIONAPPLYMATENTRY` | T_SPM_PROMOTIONAPPLYMATENTRY（促销商品明细信息表） | 16 | 1 | 0 | 1 |
| 99 | `T_SPM_PROMOTIONAPPLYORG_L` | T_SPM_PROMOTIONAPPLYORG_L（促销申请组织范围多语言） | 4 | 1 | 0 | 1 |
| 100 | `T_SPM_PROMOTIONAPPLYPMATENTRY` | T_SPM_PROMOTIONAPPLYPMATENTRY(促销赠品信息表) | 14 | 1 | 0 | 1 |
| 101 | `T_SPM_PROMOTIONAPPLY_L` | T_SPM_PROMOTIONAPPLY_L(促销申请多语言) | 7 | 1 | 0 | 1 |
| 102 | `T_SPM_PROMOTIONAPPRAISEENTRY` | T_SPM_PROMOTIONAPPRAISEENTRY（促销结案报告分录） | 14 | 1 | 0 | 1 |
| 103 | `T_SPM_PROMOTIONAPPRAISE_L` | T_SPM_PROMOTIONAPPRAISE_L（促销结案报告多语言） | 6 | 1 | 0 | 1 |
| 104 | `T_SPM_PROMOTIONCOUNTENTRY` | T_SPM_PROMOTIONCOUNTENTRY(促销政策促销累计统计分录表) | 23 | 1 | 0 | 1 |
| 105 | `T_SPM_PROMOTIONCOUNTGROUP` | T_SPM_PROMOTIONCOUNTGROUP(促销政策促销累计分组统计分录表) | 11 | 1 | 0 | 1 |
| 106 | `T_SPM_PROMOTIONCUSTOMER` | T_SPM_PROMOTIONCUSTOMER(促销客户范围) | 6 | 1 | 0 | 1 |
| 107 | `T_SPM_PROMOTIONMODEENTRY_L` | T_SPM_PROMOTIONMODEENTRY_L(促销模式分录多语言) | 5 | 1 | 0 | 1 |
| 108 | `T_SPM_PROMOTIONMODE_L` | T_SPM_PROMOTIONMODE_L(促销模式多语言) | 4 | 1 | 0 | 1 |
| 109 | `T_SPM_PROMOTIONPOLICYENTRY` | T_SPM_PROMOTIONPOLICYENTRY(促销政策分录) | 28 | 1 | 0 | 1 |
| 110 | `T_SPM_PROMOTIONPOLICYEXENTRY` | T_SPM_PROMOTIONPOLICYEXENTRY(促销政策例外分录表) | 9 | 1 | 0 | 1 |
| 111 | `T_SPM_PROMOTIONPRAISECUST` | T_SPM_PROMOTIONPRAISECUST(促销结案报告客户范围表) | 6 | 1 | 0 | 1 |
| 112 | `T_SPM_PROMOTIONPRAISEMATENTRY` | T_SPM_PROMOTIONPRAISEMATENTRY（促销结案商品明细信息表） | 16 | 1 | 0 | 1 |
| 113 | `T_SPM_PROMOTIONPRAISEPMENTRY` | T_SPM_PROMOTIONPRAISEPMENTRY(促销结案赠品信息表) | 16 | 1 | 0 | 1 |
| 114 | `T_SPM_PROMOTIONPRAISE_ORG` | T_SPM_PROMOTIONPRAISE_ORG(促销结案报告组织范围表) | 10 | 1 | 0 | 1 |
| 115 | `T_SPM_PROMOTIONPROJECTGROUP_L` | T_SPM_PROMOTIONPROJECTGROUP_L(促销费用项目分类多语言（废弃）) | 5 | 1 | 0 | 1 |
| 116 | `T_SPM_PROMOTIONPROJECT_L` | T_SPM_PROMOTIONPROJECT_L(促销费用项目多语言（废弃）) | 5 | 1 | 0 | 1 |
| 117 | `T_SPM_PROMOTIONSALEORG` | T_SPM_PROMOTIONSALEORG(促销组织范围) | 9 | 1 | 0 | 1 |
| 118 | `T_SPM_PROMOTIONTYPE_L` | T_SPM_PROMOTIONTYPE_L(促销类型多语言) | 5 | 1 | 0 | 1 |
| 119 | `T_SPM_PROMOTIONWAY_L` | T_SPM_PROMOTIONWAY_L(促销方式多语言) | 5 | 1 | 0 | 1 |
| 120 | `T_DRP_AUTOSYNSETTING` | T_DRP_AUTOSYNSETTING(自动同步设置) | 7 | 0 | 0 | 0 |
| 121 | `T_DRP_CALORDERLOG` | T_DRP_CALORDERLOG(需求计算日志) | 19 | 0 | 0 | 0 |
| 122 | `T_DRP_CALORDERLOGDETAIL` | T_DRP_CALORDERLOGDETAIL(分销订货平台计算日志表) | 34 | 0 | 0 | 0 |
| 123 | `T_DRP_CALORDERLOGDETAIL_RO` | T_DRP_CALORDERLOGDETAIL_RO(分销订货平台计算日志表补货专用) | 34 | 0 | 0 | 0 |
| 124 | `T_DRP_CLOUDDATAMAP` | T_DRP_CLOUDDATAMAP(数据映射) | 8 | 0 | 0 | 0 |
| 125 | `T_DRP_DATASYNLOG` | T_DRP_DATASYNLOG(数据同步日志) | 9 | 0 | 0 | 0 |
| 126 | `T_DRP_DISTRIBUTIONENTRY_LK` | T_DRP_DISTRIBUTIONENTRY_LK(配送单明细关联表) | 11 | 0 | 0 | 0 |
| 127 | `T_DRP_INSTANCE` | T_DRP_INSTANCE(业务流程实例表-同步数据) | 10 | 0 | 0 | 0 |
| 128 | `T_DRP_INSTANCEENTRY` | T_DRP_INSTANCEENTRY(业务流程实例从表-同步数据) | 11 | 0 | 0 | 0 |
| 129 | `T_DRP_InventoryEntry` | T_DRP_InventoryEntry(即时库存分录) | 5 | 0 | 0 | 0 |
| 130 | `T_DRP_NEEDAPPDISCDETAIL` | T_DRP_NEEDAPPDISCDETAIL(要货申请单折扣明细表) | 10 | 0 | 0 | 0 |
| 131 | `T_DRP_NEEDAPPENTRY_LK` | T_DRP_NEEDAPPENTRY_LK(要货申请单明细关联表) | 11 | 0 | 0 | 0 |
| 132 | `T_DRP_NEEDPROCESSPLATFORM` | T_DRP_NEEDPROCESSPLATFORM(要货处理平台) | 24 | 0 | 0 | 0 |
| 133 | `T_DRP_ORDERCENTER` | T_DRP_ORDERCENTER(分销订货平台) | 50 | 0 | 0 | 0 |
| 134 | `T_DRP_PARAMETER` | T_DRP_PARAMETER(云服务参数) | 4 | 0 | 0 | 0 |
| 135 | `T_RPM_CALCULATELOG` | T_RPM_CALCULATELOG(返利计算记录) | 9 | 0 | 0 | 0 |
| 136 | `T_RPM_RESULTDETAILEXP` | T_RPM_RESULTDETAILEXP(返利明细调整表) | 17 | 0 | 0 | 0 |
| 137 | `T_RPM_SALEDATAREADY` | T_RPM_SALEDATAREADY(销售数据准备) | 38 | 0 | 0 | 0 |
| 138 | `T_RPM_SUMBALANCEDETAIL` | T_RPM_SUMBALANCEDETAIL(返利账户流水账明细--展示) | 20 | 0 | 0 | 0 |
| 139 | `T_SPM_PROMOTIONMATCHHIS` | T_SPM_PROMOTIONMATCHHIS(促销匹配记录表) | 19 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `T_SPM_PROMOTIONAPPLY` — T_SPM_PROMOTIONAPPLY(促销申请)

- 字段 **37** ｜ 相关表 7 ｜ ⬆️被引用(作为父表) 7 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK; 被引用→T_SPM_PROMOTIONAPPLYMATENTRY.FID; 被引用→T_SPM_PROMOTIONAPPLYPMATENTRY.FID; 被引用→T_SPM_PROMOTIONAPPLY_L.FID; 被引用→T_SPM_PROMOTIONAPPLYENTRY_F.FID; 被引用→T_SPM_PROMOTIONAPPLYCUST.FID; 被引用→T_SPM_PROMOTIONAPPLYENTRY.FID; 被引用→T_SPM_PROMOTIONAPPLYORG.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 |  |  |
| 4 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 5 | FAPPLYDATE | 申请日期 | datetime | - | ✓ |  |
| 6 | FSTARTDATE | 促销开始日期 | datetime | - | ✓ |  |
| 7 | FENDDATE | 促销结束日期 | datetime | - | ✓ |  |
| 8 | FAPPLYERID | 申请人 | int | - | ✓ |  |
| 9 | FAPPLYDEPTID | 促销申请部门 | int | - | ✓ |  |
| 10 | FCURRENCYID | 结算币别 | int | - | ✓ |  |
| 11 | FAPPLYORGID | 促销申请组织 | int | - | ✓ |  |
| 12 | FCOSTAMOUNT | 预计促销总费用 | decimal(23,10) | 23 | ✓ |  |
| 13 | FINCOMEAMOUNT | 预计销售总收入 | decimal(23,10) | 23 | ✓ |  |
| 14 | FPROFITINCRATE | 促销利润增长 | decimal(23,10) | 23 | ✓ |  |
| 15 | FCREATORID | 创建人 | int | - | ✓ |  |
| 16 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 17 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 18 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 19 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 20 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 21 | FCANCELLERID | 失效人 | int | - | ✓ |  |
| 22 | FCANCELDATE | 失效日期 | datetime | - |  |  |
| 23 | FCANCELSTATUS | 失效状态 | char(1) | 1 | ✓ |  |
| 24 | FNAME | 促销主题 | nvarchar(100) | 100 | ✓ |  |
| 25 | FPROMOTIONTARGET | 促销目标 | nvarchar(255) | 255 | ✓ |  |
| 26 | FTYPERANGE | 促销品种范围 | nvarchar(255) | 255 | ✓ |  |
| 27 | FCUSTRANGE | 促销客户范围 | nvarchar(255) | 255 | ✓ |  |
| 28 | FISJOINSUPPLIER | 供应商是否参与 | char(1) | 1 | ✓ |  |
| 29 | FSUPPLIERID | 供应商 | int | - | ✓ |  |
| 30 | FISLIMITPROMOTION | 是否限量促销 | char(1) | 1 | ✓ |  |
| 31 | FCOSTORGID | 费用承担组织 | int | - | ✓ |  |
| 32 | FCOSTDEPARTMENT | 费用承担部门 | int | - | ✓ |  |
| 33 | FORGCOSTALLAMOUNT | 公司承担总费用 | decimal(23,10) | 23 | ✓ |  |
| 34 | FEXCHANGETYPEID | 汇率类型 | int | - | ✓ |  |
| 35 | FBASECURRENCYID | 本位币 | int | - | ✓ |  |
| 36 | FEXCHANGERATE | 汇率 | decimal(19,6) | 19 | ✓ |  |
| 37 | FLOCALORGCOSTALLAMOUNT | 公司承担总费用（本位币） | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SPM_PROMOTIONAPPLY.FID` ← `T_SPM_PROMOTIONAPPLYMATENTRY.FID` （R_SPM_PROMOTIONAPPLY_MAT）
  - `T_SPM_PROMOTIONAPPLY.FID` ← `T_SPM_PROMOTIONAPPLYPMATENTRY.FID` （Reference_67）
  - `T_SPM_PROMOTIONAPPLY.FID` ← `T_SPM_PROMOTIONAPPLY_L.FID` （R_DRP_PROMOTAPP_PROMOAPPL）
  - `T_SPM_PROMOTIONAPPLY.FID` ← `T_SPM_PROMOTIONAPPLYENTRY_F.FID` （R_DRP_PROMOAPP_PROMOAPPE_F）
  - `T_SPM_PROMOTIONAPPLY.FID` ← `T_SPM_PROMOTIONAPPLYCUST.FID` （R_PROMOTIONAPPLY_CUST）
  - `T_SPM_PROMOTIONAPPLY.FID` ← `T_SPM_PROMOTIONAPPLYENTRY.FID` （R_DRP_PROMOAPP_PROMOAPPE）
  - `T_SPM_PROMOTIONAPPLY.FID` ← `T_SPM_PROMOTIONAPPLYORG.FID` （R_SPM_PROMOAPP_ORG_F）

### 2. `T_SPM_PROMOTIONAPPRAISE` — T_SPM_PROMOTIONAPPRAISE（促销结案报告）

- 字段 **14** ｜ 相关表 7 ｜ ⬆️被引用(作为父表) 7 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据ID | int | - | ✓ | PK; 被引用→T_SPM_PROMOTIONAPPRAISE_L.FID; 被引用→T_SPM_PROMOTIONPRAISEMATENTRY.FID; 被引用→T_SPM_PROMOTIONPRAISEPMENTRY.FID; 被引用→T_SPM_PROMOTIONAPPRAISEENTRY.FID; 被引用→T_SPM_PROMOTIONPRAISE_ORG.FID; 被引用→T_SPM_PRAISEERENTRY.FID; 被引用→T_SPM_PROMOTIONPRAISECUST.FID |
| 2 | FPROMOTIONAPPLYID | 促销申请ID | int | - | ✓ |  |
| 3 | FACTUALTOTALAMOUNT | 实际促销总费用 | decimal(23,10) | 23 | ✓ |  |
| 4 | FACTUALINCOME | 实际销售总收入 | decimal(23,10) | 23 | ✓ |  |
| 5 | FACTUALPROFITINCRATE | 实际促销利润增长% | decimal(23,10) | 23 | ✓ |  |
| 6 | FGOALACHIEVERATE | 总体目标达成率% | decimal(23,10) | 23 | ✓ |  |
| 7 | FTOTALEFFECT | 总体促销效果 | char(1) | 1 | ✓ |  |
| 8 | FAPPRAISEUSERID | 结案人 | int | - | ✓ |  |
| 9 | FAPPRAISEDATE | 结案日期 | datetime | - | ✓ |  |
| 10 | FAPPRAISESTATUS | 结案状态 | char(1) | 1 | ✓ |  |
| 11 | FEXPECTTOTALAMOUNT | 预计促销总费用 | decimal(23,10) | 23 | ✓ |  |
| 12 | FINCOMEAMOUNT | 预计销售总收入 | decimal(23,10) | 23 | ✓ |  |
| 13 | FEXPECTPROFITINCRATE | 预计促销利润增长% | decimal(23,10) | 23 | ✓ |  |
| 14 | FCURRENCYID | 币别 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SPM_PROMOTIONAPPRAISE.FID` ← `T_SPM_PROMOTIONAPPRAISE_L.FID` （R_SPM_PROMOTIONAPPRAISE_L）
  - `T_SPM_PROMOTIONAPPRAISE.FID` ← `T_SPM_PROMOTIONPRAISEMATENTRY.FID` （Reference_68）
  - `T_SPM_PROMOTIONAPPRAISE.FID` ← `T_SPM_PROMOTIONPRAISEPMENTRY.FID` （Reference_69）
  - `T_SPM_PROMOTIONAPPRAISE.FID` ← `T_SPM_PROMOTIONAPPRAISEENTRY.FID` （R_SPM_APPRAISE_ENTRY）
  - `T_SPM_PROMOTIONAPPRAISE.FID` ← `T_SPM_PROMOTIONPRAISE_ORG.FID` （Reference_70）
  - `T_SPM_PROMOTIONAPPRAISE.FID` ← `T_SPM_PRAISEERENTRY.FID` （Reference_72）
  - `T_SPM_PROMOTIONAPPRAISE.FID` ← `T_SPM_PROMOTIONPRAISECUST.FID` （Reference_71）

### 3. `T_DRP_CHANNEL` — T_DRP_CHANNEL(渠道档案)

- 字段 **42** ｜ 相关表 6 ｜ ⬆️被引用(作为父表) 5 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCHANNELID | 渠道ID | int | - | ✓ | 被引用→T_DRP_CHANNELRECEIVE.?; 被引用→T_DRP_CHANNEL_L.FCHANNELID; 被引用→T_DRP_CHANNELSOURCE.FCHANNELID; 被引用→T_DRP_CHANNELSTOCK.FCHANNELID; 被引用→T_DRP_CHANNELPERSON.FCHANNELID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCHANNELORGID | 所属组织 | int | - | ✓ |  |
| 4 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 5 | FRELATIONTYPE | 渠道类型(作废) | varchar(36) | 36 | ✓ |  |
| 6 | FRELATIONID | 对应资料(作废) | int | - | ✓ |  |
| 7 | FHELPCODE | 助记码 | nvarchar(50) | 50 | ✓ |  |
| 8 | FPARENTCHANNELID | 上级渠道 | int | - | ✓ |  |
| 9 | FCHANNELRELATION | 渠道关系 | varchar(20) | 20 | ✓ |  |
| 10 | FCHANNELCATEGORY | 渠道类别(作废) | varchar(20) | 20 | ✓ |  |
| 11 | FCHANNELLEVEL | 渠道级别(作废) | varchar(20) | 20 | ✓ |  |
| 12 | FCREATORID | 创建人 | int | - | ✓ |  |
| 13 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 14 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 15 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 16 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 17 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 18 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 19 | FCHANNELTYPE | 渠道类型 | varchar(36) | 36 | ✓ |  |
| 20 | FCHANNELDEPTID | 对应部门 | int | - | ✓ |  |
| 21 | FCHANNELCUSTID | 对应客户 | int | - | ✓ |  |
| 22 | FCHANNELSUPPLYID | 对应供应商 | int | - | ✓ |  |
| 23 | FCHANNELCLASS | 渠道类别 | varchar(36) | 36 | ✓ |  |
| 24 | FESTABLISHDATE | 成立日期 | datetime | - |  |  |
| 25 | FJOINDATE | 加盟日期 | datetime | - |  |  |
| 26 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 27 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 28 | FCHANNELGROUP | 渠道分组 | int | - | ✓ | FK→T_DRP_CHANNELGROUP.FID |
| 29 | FISROOT | 是否根结点 | char(1) | 1 | ✓ |  |
| 30 | FDEPTH | 深度 | int | - | ✓ |  |
| 31 | FLEVELCODE | 全路径 | varchar(255) | 255 | ✓ |  |
| 32 | FCHANNELBELONG | 渠道归属 | varchar(20) | 20 | ✓ |  |
| 33 | FCHANNELTYPEID | 渠道细分 | int | - | ✓ |  |
| 34 | FORGBRANCHID | 所属分支机构 | int | - | ✓ |  |
| 35 | FHEAD | 负责人 | nvarchar(50) | 50 | ✓ |  |
| 36 | FTEL | 联系电话 | nvarchar(50) | 50 | ✓ |  |
| 37 | FBASEADDRESS | 地址 | nvarchar(255) | 255 | ✓ |  |
| 38 | FLONGITUDE | 经度 | nvarchar(50) | 50 | ✓ |  |
| 39 | FLATITUDE | 纬度 | nvarchar(50) | 50 | ✓ |  |
| 40 | FORDERCHANNELID | 订货渠道 | int | - | ✓ |  |
| 41 | FSETTLECHANNELID | 结算渠道 | int | - | ✓ |  |
| 42 | FCHANNELNETRELATION | 营销网络关联 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_CHANNEL.FCHANNELID` ← `T_DRP_CHANNELRECEIVE.?` （Reference_97）
  - `T_DRP_CHANNEL.FCHANNELID` ← `T_DRP_CHANNEL_L.FCHANNELID` （Reference_209）
  - `T_DRP_CHANNEL.FCHANNELID` ← `T_DRP_CHANNELSOURCE.FCHANNELID` （Reference_7）
  - `T_DRP_CHANNEL.FCHANNELID` ← `T_DRP_CHANNELSTOCK.FCHANNELID` （Reference_212）
  - `T_DRP_CHANNEL.FCHANNELID` ← `T_DRP_CHANNELPERSON.FCHANNELID` （R_DRP_CHANNEL_CHANNELPERSON）
- ⬇️ 引用（作为子表）：
  - `T_DRP_CHANNEL.FCHANNELGROUP` → `T_DRP_CHANNELGROUP.FID` （Reference_9）

### 4. `T_RPM_RPMODE` — T_RPM_RPMODE(返利模式)

- 字段 **5** ｜ 相关表 6 ｜ ⬆️被引用(作为父表) 5 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRPMODEID | 主键ID | int | - | ✓ | 被引用→T_RPM_RPMODE_L.FRPMODEID; 被引用→T_RPM_RPMODEENTRY.FRPMODEID; 被引用→T_RPM_RPMODEBASISEENTRY.FRPMODEID; 被引用→T_RPM_RPMODEOBJENTRY.FENTRYID; 被引用→T_RPM_RPPOLICY.FRPMODEID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FRPWAYID | 返利方式 | int | - | ✓ | FK→T_RPM_RETURNPROFITWAY.FRETURNPROFITWAYID |
| 4 | FISSYSTEM | 是否系统预置 | char(1) | 1 | ✓ |  |
| 5 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_RPM_RPMODE.FRPMODEID` ← `T_RPM_RPMODE_L.FRPMODEID` （R_RPMODE_L）
  - `T_RPM_RPMODE.FRPMODEID` ← `T_RPM_RPMODEENTRY.FRPMODEID` （R_RPMODE_RPMODEENTRY）
  - `T_RPM_RPMODE.FRPMODEID` ← `T_RPM_RPMODEBASISEENTRY.FRPMODEID` （R_RPMODE_RPMODEBASISEENTRY）
  - `T_RPM_RPMODE.FRPMODEID` ← `T_RPM_RPMODEOBJENTRY.FENTRYID` （R_RPMODE_RPMODEOBJENTRY）
  - `T_RPM_RPMODE.FRPMODEID` ← `T_RPM_RPPOLICY.FRPMODEID` （R_RPMODE_RPPOLICY）
- ⬇️ 引用（作为子表）：
  - `T_RPM_RPMODE.FRPWAYID` → `T_RPM_RETURNPROFITWAY.FRETURNPROFITWAYID` （R_RPMODE_RPWAY）

### 5. `T_SPM_PROMOTIONPOLICY` — T_SPM_PROMOTIONPOLICY(促销政策)

- 字段 **24** ｜ 相关表 5 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK; 被引用→T_SPM_PROMOTIONSALEORG.FID; 被引用→T_SPM_PROMOTIONCUSTOMER.FID; 被引用→T_SPM_PROMOTIONPOLICYEXENTRY.FID; 被引用→T_SPM_PROMOTIONPOLICYENTRY.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 5 | FCOMPANYORGUNITID | 创建组织 | int | - | ✓ |  |
| 6 | FPROMOTIONMODEID | 促销模式 | int | - | ✓ | FK→T_SPM_PROMOTIONMODE.FPROMOTIONMODEID |
| 7 | FPRESENTLIMIT | 赠送限制 | varchar(20) | 20 | ✓ |  |
| 8 | FJUDGEMENTMODEL | 判断模式 | varchar(20) | 20 | ✓ |  |
| 9 | FCONTENT | 促销内容 | nvarchar(255) | 255 | ✓ |  |
| 10 | FPRESENTQTY | 数量赠送限制 | decimal(23,10) | 23 | ✓ |  |
| 11 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 12 | FPROMOTIONAPPLY | 来自促销申请 | int | - | ✓ |  |
| 13 | FCREATORID | 创建人 | int | - | ✓ |  |
| 14 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 15 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 16 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 17 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 18 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 19 | FFORBIDERID | 失效人 | int | - | ✓ |  |
| 20 | FFORBIDDATE | 失效日期 | datetime | - |  |  |
| 21 | FFORBIDSTATUS | 失效状态 | char(1) | 1 | ✓ |  |
| 22 | FISDOUBLEDISCOUNT | 促销折扣是否支持折上折 | char(1) | 1 | ✓ |  |
| 23 | FISUSESUMPROMOTION | 赠品促销使用累计数量促销 | char(1) | 1 | ✓ |  |
| 24 | FISCOUNTINITDATA | 统计初始累计数量 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SPM_PROMOTIONPOLICY.FID` ← `T_SPM_PROMOTIONSALEORG.FID` （R_DRP_PROMOPOLICY_SALEORG）
  - `T_SPM_PROMOTIONPOLICY.FID` ← `T_SPM_PROMOTIONCUSTOMER.FID` （R_DRP_PROMOPOLICY_CUST）
  - `T_SPM_PROMOTIONPOLICY.FID` ← `T_SPM_PROMOTIONPOLICYEXENTRY.FID` （Reference_98）
  - `T_SPM_PROMOTIONPOLICY.FID` ← `T_SPM_PROMOTIONPOLICYENTRY.FID` （R_DRP_PROMOPOLICY_ENTRY）
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONPOLICY.FPROMOTIONMODEID` → `T_SPM_PROMOTIONMODE.FPROMOTIONMODEID` （R_DRP_PROMOPOLICY_MODE）

### 6. `T_SPM_PROMOTIONMODE` — T_SPM_PROMOTIONMODE(促销模式)

- 字段 **7** ｜ 相关表 5 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPROMOTIONMODEID | 主键ID | int | - | ✓ | 被引用→T_SPM_PROMOTIONMODEENTRY.FPROMOTIONMODEID; 被引用→T_SPM_PROMOTIONMODE_L.FPROMOTIONMODEID; 被引用→T_SPM_PROMOTIONPOLICY.FPROMOTIONMODEID |
| 2 | FNUMBER | 编码 | nvarchar(50) | 50 | ✓ |  |
| 3 | FISMATCHPOLICY | 是否已匹配促销政策 | char(1) | 1 | ✓ |  |
| 4 | FISSYSTEM | 是否系统预置 | char(1) | 1 | ✓ |  |
| 5 | FPROMOTIONTYPEID | 促销类型 | int | - | ✓ | FK→T_SPM_PROMOTIONTYPE.FPROMOTIONTYPEID |
| 6 | FPROMOTIONWAYID | 促销方式 | int | - | ✓ | FK→T_SPM_PROMOTIONWAY.FPROMOTIONWAYID |
| 7 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SPM_PROMOTIONMODE.FPROMOTIONMODEID` ← `T_SPM_PROMOTIONMODEENTRY.FPROMOTIONMODEID` （R_DRP_PROMODOME_ENTRY）
  - `T_SPM_PROMOTIONMODE.FPROMOTIONMODEID` ← `T_SPM_PROMOTIONMODE_L.FPROMOTIONMODEID` （R_DRP_PROMOTIONMODE_L）
  - `T_SPM_PROMOTIONMODE.FPROMOTIONMODEID` ← `T_SPM_PROMOTIONPOLICY.FPROMOTIONMODEID` （R_DRP_PROMOPOLICY_MODE）
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONMODE.FPROMOTIONTYPEID` → `T_SPM_PROMOTIONTYPE.FPROMOTIONTYPEID` （Reference_25）
  - `T_SPM_PROMOTIONMODE.FPROMOTIONWAYID` → `T_SPM_PROMOTIONWAY.FPROMOTIONWAYID` （Reference_24）

### 7. `T_RPM_RPPOLICY` — T_RPM_RPPOLICY(返利政策)

- 字段 **19** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_RPM_RPPOLICYSALEORG.FID; 被引用→T_RPM_RPPOLICYCUSTOMER.FID; 被引用→T_RPM_RPPOLICYENTRY.FID |
| 2 | FBILLNO | 返利政策编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 4 | FNAME | 主题 | nvarchar(80) | 80 | ✓ |  |
| 5 | FCOMPANYORGUNITID | 返利组织 | int | - | ✓ |  |
| 6 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 7 | FCONTENT | 返利内容 | nvarchar(500) | 500 | ✓ |  |
| 8 | FRPMODEID | 返利模式 | int | - | ✓ | FK→T_RPM_RPMODE.FRPMODEID |
| 9 | FCUMULATATIONTYPE | 返利累进方式 | varchar(20) | 20 | ✓ |  |
| 10 | FCREATORID | 创建人 | int | - | ✓ |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 13 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 14 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 15 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 16 | FFORBIDERID | 失效人 | int | - | ✓ |  |
| 17 | FFORBIDDATE | 失效日期 | datetime | - |  |  |
| 18 | FFORBIDSTATUS | 失效状态 | char(1) | 1 | ✓ |  |
| 19 | FJUDGEMENTMODEL | 多组号执行策略 | varchar(20) | 20 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_RPM_RPPOLICY.FID` ← `T_RPM_RPPOLICYSALEORG.FID` （R_RPM_POLICY_SALEORGENTRY）
  - `T_RPM_RPPOLICY.FID` ← `T_RPM_RPPOLICYCUSTOMER.FID` （R_RPM_POLICY_CUSTOMERENTRY）
  - `T_RPM_RPPOLICY.FID` ← `T_RPM_RPPOLICYENTRY.FID` （R_RPM_POLICY_ENTRY）
- ⬇️ 引用（作为子表）：
  - `T_RPM_RPPOLICY.FRPMODEID` → `T_RPM_RPMODE.FRPMODEID` （R_RPMODE_RPPOLICY）

### 8. `T_DRP_CHANNELDISTRIBUTION` — T_DRP_CHANNELDISTRIBUTION(经销代理商表)

- 字段 **23** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK; 被引用→T_DRP_DISTRIBUTIONSTOCK.FID; 被引用→T_DRP_DISTRIBUTIONCONTACT.FID; 被引用→T_DRP_CHANNELDISTRIBUTION_L.FID |
| 2 | FMASTERID | 分配内码ID | int | - | ✓ |  |
| 3 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | FCHANNELTYPEID | 渠道类别 | int | - | ✓ |  |
| 5 | FORGBRANCHID | 所属分支机构 | int | - | ✓ |  |
| 6 | FCUSTOMERID | 对应客户 | int | - | ✓ |  |
| 7 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 8 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 9 | FHEAD | 负责人 | nvarchar(50) | 50 | ✓ |  |
| 10 | FTEL | 联系电话 | nvarchar(50) | 50 | ✓ |  |
| 11 | FADDRESS | 地址 | nvarchar(255) | 255 | ✓ |  |
| 12 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 13 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 14 | FLONGITUDE | 经度 | nvarchar(50) | 50 | ✓ |  |
| 15 | FLATITUDE | 纬度 | nvarchar(50) | 50 | ✓ |  |
| 16 | FCREATORID | 创建人 | int | - | ✓ |  |
| 17 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 18 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 19 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 20 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 21 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 22 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 23 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_CHANNELDISTRIBUTION.FID` ← `T_DRP_DISTRIBUTIONSTOCK.FID` （Reference_82）
  - `T_DRP_CHANNELDISTRIBUTION.FID` ← `T_DRP_DISTRIBUTIONCONTACT.FID` （Reference_81）
  - `T_DRP_CHANNELDISTRIBUTION.FID` ← `T_DRP_CHANNELDISTRIBUTION_L.FID` （Reference_83）

### 9. `T_DRP_CHANNELNETSTORES` — T_DRP_CHANNELNETSTORES(网店档案表)

- 字段 **21** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK; 被引用→T_DRP_NETSTORESSTOCK.FID; 被引用→T_DRP_NETSTORESCONTACT.FID; 被引用→T_DRP_CHANNELNETSTORES_L.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCHANNELTYPEID | 渠道类别 | int | - | ✓ |  |
| 4 | FORGID | 对应组织 | int | - | ✓ |  |
| 5 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 6 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 7 | FHEAD | 负责人 | nvarchar(50) | 50 | ✓ |  |
| 8 | FTEL | 联系电话 | nvarchar(50) | 50 | ✓ |  |
| 9 | FADDRESS | 地址 | nvarchar(255) | 255 | ✓ |  |
| 10 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 11 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 12 | FLONGITUDE | 经度 | nvarchar(50) | 50 | ✓ |  |
| 13 | FLATITUDE | 纬度 | nvarchar(50) | 50 | ✓ |  |
| 14 | FCREATORID | 创建人 | int | - | ✓ |  |
| 15 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 16 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 17 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 18 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 19 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 20 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 21 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_CHANNELNETSTORES.FID` ← `T_DRP_NETSTORESSTOCK.FID` （Reference_91）
  - `T_DRP_CHANNELNETSTORES.FID` ← `T_DRP_NETSTORESCONTACT.FID` （Reference_93）
  - `T_DRP_CHANNELNETSTORES.FID` ← `T_DRP_CHANNELNETSTORES_L.FID` （Reference_92）

### 10. `T_DRP_CHANNELSTORES` — T_DRP_CHANNELSTORES(门店档案表)

- 字段 **21** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK; 被引用→T_DRP_STORESSTOCK.FID; 被引用→T_DRP_CHANNELSTORES_L.FID; 被引用→T_DRP_STORESCONTACT.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCHANNELTYPEID | 渠道类别 | int | - | ✓ |  |
| 4 | FORGBRANCHID | 对应分支机构 | int | - | ✓ |  |
| 5 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 6 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 7 | FHEAD | 负责人 | nvarchar(50) | 50 | ✓ |  |
| 8 | FTEL | 联系电话 | nvarchar(50) | 50 | ✓ |  |
| 9 | FADDRESS | 地址 | nvarchar(255) | 255 | ✓ |  |
| 10 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 11 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 12 | FLONGITUDE | 经度 | nvarchar(50) | 50 | ✓ |  |
| 13 | FLATITUDE | 纬度 | nvarchar(50) | 50 | ✓ |  |
| 14 | FCREATORID | 创建人 | int | - | ✓ |  |
| 15 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 16 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 17 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 18 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 19 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 20 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 21 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_CHANNELSTORES.FID` ← `T_DRP_STORESSTOCK.FID` （Reference_86）
  - `T_DRP_CHANNELSTORES.FID` ← `T_DRP_CHANNELSTORES_L.FID` （Reference_87）
  - `T_DRP_CHANNELSTORES.FID` ← `T_DRP_STORESCONTACT.FID` （Reference_88）

### 11. `T_DRP_ORGBRANCH` — T_DRP_ORGBRANCH(分支机构)

- 字段 **19** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK; 被引用→T_DRP_ORGBRANCHSTOCK.FID; 被引用→T_DRP_ORGBRANCH_L.FID; 被引用→T_DRP_ORGBRANCHCONTACT.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCHANNELTYPEID | 渠道类别 | int | - | ✓ |  |
| 4 | FORGID | 对应组织 | int | - | ✓ |  |
| 5 | FHEAD | 负责人 | nvarchar(50) | 50 | ✓ |  |
| 6 | FTEL | 联系电话 | nvarchar(50) | 50 | ✓ |  |
| 7 | FADDRESS | 地址 | nvarchar(255) | 255 | ✓ |  |
| 8 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 9 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 10 | FLONGITUDE | 经度 | nvarchar(50) | 50 | ✓ |  |
| 11 | FLATITUDE | 纬度 | nvarchar(50) | 50 | ✓ |  |
| 12 | FCREATORID | 创建人 | int | - | ✓ |  |
| 13 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 14 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 15 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 16 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 17 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 18 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 19 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_ORGBRANCH.FID` ← `T_DRP_ORGBRANCHSTOCK.FID` （Reference_74）
  - `T_DRP_ORGBRANCH.FID` ← `T_DRP_ORGBRANCH_L.FID` （Reference_73）
  - `T_DRP_ORGBRANCH.FID` ← `T_DRP_ORGBRANCHCONTACT.FID` （Reference_76）

### 12. `T_DRP_REORDERMODE` — T_DRP_REORDERMODE(补货模式)

- 字段 **7** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FREORDERMODEID | 补货模式ID | int | - | ✓ | 被引用→T_DRP_REORDERMODE_L.FREORDERMODEID; 被引用→T_DRP_REORDERMODEENTRY.FREORDERMODEID; 被引用→T_DRP_MATERIALEXTEND.FREORDERMODEID |
| 2 | FTYPE | 类别 | varchar(20) | 20 | ✓ |  |
| 3 | FNUMBER | 编码 | varchar(50) | 50 | ✓ |  |
| 4 | FISSYSTEM | 是否系统预置 | char(1) | 1 | ✓ |  |
| 5 | FSAVESTATUS | 保存状态 | char(1) | 1 | ✓ |  |
| 6 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 7 | FBFLOWID | 业务流程 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_REORDERMODE.FREORDERMODEID` ← `T_DRP_REORDERMODE_L.FREORDERMODEID` （R_DRP_REORDERMODE_L）
  - `T_DRP_REORDERMODE.FREORDERMODEID` ← `T_DRP_REORDERMODEENTRY.FREORDERMODEID` （R_DRP_REORDERMODE_ENTRY）
  - `T_DRP_REORDERMODE.FREORDERMODEID` ← `T_DRP_MATERIALEXTEND.FREORDERMODEID` （R_DRP_REORDEMODE_MATERIALEXTEND）

### 13. `T_RPM_ACCOUNTBALANCERULE` — T_RPM_ACCOUNTBALANCERULE(返利余额使用规则)

- 字段 **15** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_RPM_ACCOUNTBALANCERULE_L.FID; 被引用→T_RPM_ACCOUNTBALANCERULEENTRY.FID; 被引用→T_RPM_BALANCERULEAPTENTRY.FID |
| 2 | FNUMBER | 规则编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 4 | FACCOUNTID | 返利账户 | int | - | ✓ |  |
| 5 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 6 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 7 | FISSUPPORTSPM | 是否支持促销活动使用 | char(1) | 1 | ✓ |  |
| 8 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 11 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 13 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 14 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 15 | FISAPPOINTEDMAT | 是否指定物料 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_RPM_ACCOUNTBALANCERULE.FID` ← `T_RPM_ACCOUNTBALANCERULE_L.FID` （Reference_100）
  - `T_RPM_ACCOUNTBALANCERULE.FID` ← `T_RPM_ACCOUNTBALANCERULEENTRY.FID` （Reference_101）
  - `T_RPM_ACCOUNTBALANCERULE.FID` ← `T_RPM_BALANCERULEAPTENTRY.FID` （Reference_104）

### 14. `T_RPM_RETURNCYCLE` — T_RPM_RETURNCYCLE(返利周期)

- 字段 **8** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRPCYCLEID | 主键ID | int | - | ✓ | 被引用→T_RPM_RETURNCYCLE_L.FRPCYCLEID; 被引用→T_RPM_RPSTATEMENTENTRY.FRPCYCLEID; 被引用→T_RPM_RPPOLICYENTRY.FRPCYCLEID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FISSYSTEM | 是否系统预设 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FYEAR | 年度 | int | - | ✓ |  |
| 6 | FRPCIRCLETYPE | 返利周期类型 | varchar(20) | 20 | ✓ |  |
| 7 | FSTARTDATE | 开始时间 | datetime | - | ✓ |  |
| 8 | FENDDATE | 结束时间 | datetime | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_RPM_RETURNCYCLE.FRPCYCLEID` ← `T_RPM_RETURNCYCLE_L.FRPCYCLEID` （R_RETURNCYCLE_L）
  - `T_RPM_RETURNCYCLE.FRPCYCLEID` ← `T_RPM_RPSTATEMENTENTRY.FRPCYCLEID` （R_RPM_RPSTATEMENT_RPCYCLE）
  - `T_RPM_RETURNCYCLE.FRPCYCLEID` ← `T_RPM_RPPOLICYENTRY.FRPCYCLEID` （R_RPPOLICYENTRY_RPCYCLE）

### 15. `T_SPM_PROMOTIONTYPE` — T_SPM_PROMOTIONTYPE(促销类型)

- 字段 **4** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPROMOTIONTYPEID | 主键ID | int | - | ✓ | 被引用→T_SPM_PROMOTIONTYPE_L.FPROMOTIONTYPEID; 被引用→T_SPM_PROMOTIONMODE.FPROMOTIONTYPEID; 被引用→T_SPM_PROMOTIONWAY.FPROMOTIONTYPEID |
| 2 | FNUMBER | 编码 | nvarchar(50) | 50 | ✓ |  |
| 3 | FISSYSTEM | 是否系统预置 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SPM_PROMOTIONTYPE.FPROMOTIONTYPEID` ← `T_SPM_PROMOTIONTYPE_L.FPROMOTIONTYPEID` （R_DRP_PROMOTIONTYPE_L）
  - `T_SPM_PROMOTIONTYPE.FPROMOTIONTYPEID` ← `T_SPM_PROMOTIONMODE.FPROMOTIONTYPEID` （Reference_25）
  - `T_SPM_PROMOTIONTYPE.FPROMOTIONTYPEID` ← `T_SPM_PROMOTIONWAY.FPROMOTIONTYPEID` （R_DRP_PROMOTIONWAY_TYPE）

### 16. `T_RPM_RETURNPROFITWAY` — T_RPM_RETURNPROFITWAY(返利方式)

- 字段 **7** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRETURNPROFITWAYID | 主键ID | int | - | ✓ | 被引用→T_RPM_RPMODE.FRPWAYID; 被引用→T_RPM_RETURNPROFITWAY_L.FRETURNPROFITWAYID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FRPTYPEID | 返利类型 | int | - | ✓ | FK→T_RPM_RETURNPROFITTYPE.FRPTYPEID |
| 4 | FISSYSTEM | 是否系统预置 | char(1) | 1 | ✓ |  |
| 5 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 6 | FRPCIRCLETYPE | 返利周期类型 | varchar(20) | 20 | ✓ |  |
| 7 | FRETURNTYPE | 返利返还方式 | varchar(20) | 20 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_RPM_RETURNPROFITWAY.FRETURNPROFITWAYID` ← `T_RPM_RPMODE.FRPWAYID` （R_RPMODE_RPWAY）
  - `T_RPM_RETURNPROFITWAY.FRETURNPROFITWAYID` ← `T_RPM_RETURNPROFITWAY_L.FRETURNPROFITWAYID` （R_RPWAY_L）
- ⬇️ 引用（作为子表）：
  - `T_RPM_RETURNPROFITWAY.FRPTYPEID` → `T_RPM_RETURNPROFITTYPE.FRPTYPEID` （R_RPTYPE_RPWAY）

### 17. `T_SPM_PROMOTIONWAY` — T_SPM_PROMOTIONWAY(促销方式)

- 字段 **5** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPROMOTIONWAYID | 主键ID | int | - | ✓ | 被引用→T_SPM_PROMOTIONWAY_L.FPROMOTIONWAYID; 被引用→T_SPM_PROMOTIONMODE.FPROMOTIONWAYID |
| 2 | FNUMBER | 编码 | nvarchar(50) | 50 | ✓ |  |
| 3 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 4 | FISSYSTEM | 是否系统预置 | char(1) | 1 | ✓ |  |
| 5 | FPROMOTIONTYPEID | 促销类型 | int | - | ✓ | FK→T_SPM_PROMOTIONTYPE.FPROMOTIONTYPEID |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SPM_PROMOTIONWAY.FPROMOTIONWAYID` ← `T_SPM_PROMOTIONWAY_L.FPROMOTIONWAYID` （R_DRP_PROMOTIONWAY_L）
  - `T_SPM_PROMOTIONWAY.FPROMOTIONWAYID` ← `T_SPM_PROMOTIONMODE.FPROMOTIONWAYID` （Reference_24）
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONWAY.FPROMOTIONTYPEID` → `T_SPM_PROMOTIONTYPE.FPROMOTIONTYPEID` （R_DRP_PROMOTIONWAY_TYPE）

### 18. `T_DRP_CHANNELGROUP` — T_DRP_CHANNELGROUP(渠道档案分组)

- 字段 **7** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | ID | int | - | ✓ | PK; 被引用→T_DRP_CHANNELGROUP_L.FID; 被引用→T_DRP_CHANNEL.FCHANNELGROUP |
| 2 | FNUMBER | 编码 | nvarchar(100) | 100 | ✓ |  |
| 3 | FGROUPID | 分组ID | varchar(36) | 36 | ✓ |  |
| 4 | FPARENTID | 上级ID | int | - | ✓ |  |
| 5 | FFULLPARENTID | 全路径 | varchar(500) | 500 | ✓ |  |
| 6 | FLEFT | 左节点 | int | - | ✓ |  |
| 7 | FRIGHT | 右节点 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_CHANNELGROUP.FID` ← `T_DRP_CHANNELGROUP_L.FID` （Reference_10）
  - `T_DRP_CHANNELGROUP.FID` ← `T_DRP_CHANNEL.FCHANNELGROUP` （Reference_9）

### 19. `T_DRP_NEEDAPP` — T_DRP_NEEDAPP(要货申请单)

- 字段 **33** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_DRP_NEEDAPPENTRY_F.FID; 被引用→T_DRP_NEEDAPPENTRY.FID |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 4 | FREQORGID | 要货组织 | int | - | ✓ |  |
| 5 | FREQCHANNELID | 要货渠道 | int | - | ✓ |  |
| 6 | FSUPPLYCHANNELID | 供货渠道 | int | - | ✓ |  |
| 7 | FSUPPLYORGID | 供货组织 | int | - | ✓ |  |
| 8 | FAPPUSERID | 申请人 | int | - | ✓ |  |
| 9 | FDATE | 申请日期 | datetime | - |  |  |
| 10 | FSETTLECURRID | 结算币别 | int | - | ✓ |  |
| 11 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 12 | FCREATORID | 创建人 | int | - | ✓ |  |
| 13 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 14 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 15 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 16 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 17 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 18 | FCLOSESTATUS | 关闭状态 | char(1) | 1 | ✓ |  |
| 19 | FCLOSERID | 关闭人 | int | - | ✓ |  |
| 20 | FCLOSEDATE | 关闭日期 | datetime | - |  |  |
| 21 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 22 | FCANCELLERID | 作废人 | int | - | ✓ |  |
| 23 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 24 | FPRICELISTID | 价目表 | int | - | ✓ |  |
| 25 | FDISCOUNTLISTID | 折扣表 | int | - | ✓ |  |
| 26 | FISINCLUDEDTAX | 是否含税 | char(1) | 1 | ✓ |  |
| 27 | FOBJECTTYPEID | 单据分类 | varchar(36) | 36 | ✓ |  |
| 28 | FNOTE | 备注 | nvarchar(255) | 255 |  |  |
| 29 | FREQCUSTID | 要货客户 | int | - | ✓ |  |
| 30 | FREQDEPTID | 要货部门 | int | - | ✓ |  |
| 31 | FSRCTYPE | 来源类型 | char(1) | 1 | ✓ |  |
| 32 | FBUSINESSTYPE | 业务类型 | varchar(20) | 20 | ✓ |  |
| 33 | FSUPPLIERID | 供应商 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_NEEDAPP.FID` ← `T_DRP_NEEDAPPENTRY_F.FID` （Reference_12）
  - `T_DRP_NEEDAPP.FID` ← `T_DRP_NEEDAPPENTRY.FID` （Reference_11）

### 20. `T_DRP_PSQL` — T_DRP_PSQL(元素SQL)

- 字段 **24** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPSQLID | PSQL主键ID | int | - | ✓ | 被引用→T_DRP_PSQL_L.FPSQLID; 被引用→T_DRP_FACTOR.FPSQLID |
| 2 | FNUMBER | 编码 | varchar(30) | 30 | ✓ |  |
| 3 | FSQLPARM | SQL内部参数取值 | varchar(300) | 300 | ✓ |  |
| 4 | FCOMMONFIELDS | 公用查询字段 | varchar(300) | 300 | ✓ |  |
| 5 | FFIELDORG | 组织字段名 | varchar(50) | 50 | ✓ |  |
| 6 | FFIELDCHANNEL | 渠道字段名 | varchar(50) | 50 | ✓ |  |
| 7 | FFIELDSTOCK | 库存组织字段名 | varchar(50) | 50 | ✓ |  |
| 8 | FFIELDNUMBER | 物料编码字段名 | varchar(50) | 50 | ✓ |  |
| 9 | FFIELDDELIVERYDATE | 订货日期字段名 | varchar(50) | 50 | ✓ |  |
| 10 | FISINCLOUDOTHERSQL | 是否包含在其它SQL中 | char(1) | 1 | ✓ |  |
| 11 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 12 | FCREATORID | 创建人 | int | - | ✓ |  |
| 13 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 14 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 15 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 16 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 17 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 18 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 19 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 20 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 21 | FMAINSQL | 主表SQL定义 | varchar(800) | 800 | ✓ |  |
| 22 | FJOINSQL | 关联表SQL定义 | varchar(1000) | 1000 | ✓ |  |
| 23 | FBILLTYPE | 主单据类型标识 | varchar(30) | 30 | ✓ |  |
| 24 | FZERODATAMODE | 为零数据的计算方式 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_PSQL.FPSQLID` ← `T_DRP_PSQL_L.FPSQLID` （R_DRP_PSQL_PSQL_L）
  - `T_DRP_PSQL.FPSQLID` ← `T_DRP_FACTOR.FPSQLID` （R_DRP_PSQL_FACTOR）

### 21. `T_DRP_REORDERDD` — T_DRP_REORDERDD[智能补货调度表]

- 字段 **12** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_DRP_REORDERDD_SUP.FID; 被引用→T_DRP_REORDERDD_RESULT.FDDID |
| 2 | FNUMBER | 单据编号 | varchar(20) | 20 | ✓ |  |
| 3 | FBILLSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 4 | FEXECUSTATUS | 执行状态 | char(1) | 1 | ✓ |  |
| 5 | FLASTEXECUTIME | 最后执行时间 | datetime | - |  |  |
| 6 | FCREATORID | 当前用户ID | int | - | ✓ |  |
| 7 | FSUPPCHANNELNAMES | 供货渠道名称 | nvarchar(2000) | 2000 | ✓ |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 9 | FSCHEDULER | 调度周期 | char(1) | 1 | ✓ |  |
| 10 | FSTARTTIME | 触发时间 | datetime | - |  |  |
| 11 | FFORMID | 表单类型 | varchar(36) | 36 | ✓ |  |
| 12 | FEXECPTIONTYPE | 备注 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_REORDERDD.FID` ← `T_DRP_REORDERDD_SUP.FID` （R_DRP_REORDERDD_SUP）
  - `T_DRP_REORDERDD.FID` ← `T_DRP_REORDERDD_RESULT.FDDID` （R_DRP_REORDERDD_RESULT）

### 22. `T_DRP_STOCKCHANNEL` — T_DRP_STOCKCHANNEL(库存渠道)

- 字段 **21** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK; 被引用→T_DRP_STOCKCHANNEL_L.?; 被引用→T_DRP_STOCKCHANNELCONT.? |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCHANNELTYPEID | 渠道类别 | int | - | ✓ |  |
| 4 | FHEAD | 负责人 | nvarchar(50) | 50 | ✓ |  |
| 5 | FTEL | 联系电话 | nvarchar(50) | 50 | ✓ |  |
| 6 | FADDRESS | 地址 | nvarchar(255) | 255 | ✓ |  |
| 7 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 8 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 9 | FLONGITUDE | 经度 | nvarchar(50) | 50 | ✓ |  |
| 10 | FLATITUDE | 纬度 | nvarchar(50) | 50 | ✓ |  |
| 11 | FCREATORID | 创建人 | int | - | ✓ |  |
| 12 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 13 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 14 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 15 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 16 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 17 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 18 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 19 | FSTOCKCHANNELCLASS | 库存类别 | varchar(36) | 36 | ✓ |  |
| 20 | FSTOCKBELONG | 库存归属 | int | - | ✓ |  |
| 21 | FSTOCKID | 仓库 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_STOCKCHANNEL.FID` ← `T_DRP_STOCKCHANNEL_L.?` （Reference_89）
  - `T_DRP_STOCKCHANNEL.FID` ← `T_DRP_STOCKCHANNELCONT.?` （Reference_90）

### 23. `T_RPM_ACCOUNT` — T_RPM_ACCOUNT(返利账户)

- 字段 **14** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK; 被引用→T_RPM_ACCOUNT_L.FID; 被引用→T_RPM_ACCOUNTBALANCE.FACCOUNTID |
| 2 | FNUMBER | 账号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 4 | FISSYSTEMSET | 是否系统预置 | char(1) | 1 | ✓ |  |
| 5 | FISDEFAULT | 是否默认账户 | char(1) | 1 | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 11 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 12 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 13 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 14 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_RPM_ACCOUNT.FID` ← `T_RPM_ACCOUNT_L.FID` （Reference_99）
  - `T_RPM_ACCOUNT.FID` ← `T_RPM_ACCOUNTBALANCE.FACCOUNTID` （Reference_95）

### 24. `T_RPM_RETURNPROFITTYPE` — T_RPM_RETURNPROFITTYPE(返利类型)

- 字段 **4** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRPTYPEID | 主键ID | int | - | ✓ | 被引用→T_RPM_RETURNPROFITTYPE_L.FRPTYPEID; 被引用→T_RPM_RETURNPROFITWAY.FRPTYPEID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FISSYSTEM | 是否系统预置 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_RPM_RETURNPROFITTYPE.FRPTYPEID` ← `T_RPM_RETURNPROFITTYPE_L.FRPTYPEID` （R_RPTYPE_L）
  - `T_RPM_RETURNPROFITTYPE.FRPTYPEID` ← `T_RPM_RETURNPROFITWAY.FRPTYPEID` （R_RPTYPE_RPWAY）

### 25. `T_SPM_PROMOTIONCOUNT` — T_SPM_PROMOTIONCOUNT(促销政策促销累计统计表)

- 字段 **22** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_SPM_PROMOTIONCOUNTENTRY.FID; 被引用→T_SPM_PROMOTIONCOUNTGROUP.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(50) | 50 | ✓ |  |
| 3 | FSALEORGID | 销售组织 | int | - | ✓ |  |
| 4 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 5 | FCUSTOMERTYPEID | 客户分类 | varchar(36) | 36 | ✓ |  |
| 6 | FCUSTOMERID | 客户ID | int | - | ✓ |  |
| 7 | FCUSTMASTERID | 客户分配内码 | int | - | ✓ |  |
| 8 | FSPPOLICYID | 促销政策ID | int | - | ✓ |  |
| 9 | FSTARTTIME | 促销开始时间 | datetime | - |  |  |
| 10 | FENDTIME | 促销结束时间 | datetime | - |  |  |
| 11 | FCOUNTSTARTTIME | 初始累计开始时间 | datetime | - |  |  |
| 12 | FCOUNTENDTIME | 初始累计结束时间 | datetime | - |  |  |
| 13 | FISGIVEUP | 是否补赠 | char(1) | 1 | ✓ |  |
| 14 | FCREATORID | 创建人 | int | - | ✓ |  |
| 15 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 16 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 17 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 18 | FDATASOURCE | 数据来源 | varchar(30) | 30 | ✓ |  |
| 19 | FCOUNTTIME | 统计时间 | datetime | - | ✓ |  |
| 20 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 21 | FSALEORGENTRYID | 促销政策参与组织分录ID | int | - | ✓ |  |
| 22 | FCUSTOMERENTRYID | 促销政策参与客户分录ID | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SPM_PROMOTIONCOUNT.FID` ← `T_SPM_PROMOTIONCOUNTENTRY.FID` （Reference_102）
  - `T_SPM_PROMOTIONCOUNT.FID` ← `T_SPM_PROMOTIONCOUNTGROUP.FID` （Reference_103）

### 26. `T_SPM_PROMOTIONPROJECTGROUP` — T_SPM_PROMOTIONPROJECTGROUP(促销费用项目分类（废弃）)

- 字段 **7** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | ID | int | - | ✓ | PK; 被引用→T_SPM_PROMOTIONPROJECTGROUP_L.FID; 被引用→T_SPM_PROMOTIONPROJECT.FPROMOTIONPROJECTGROUPID |
| 2 | FNUMBER | 编码 | nvarchar(100) | 100 | ✓ |  |
| 3 | FGROUPID | 分组ID | varchar(36) | 36 | ✓ |  |
| 4 | FPARENTID | 上级ID | int | - | ✓ |  |
| 5 | FFULLPARENTID | 全路径 | varchar(500) | 500 | ✓ |  |
| 6 | FLEFT | 左节点 | int | - | ✓ |  |
| 7 | FRIGHT | 右节点 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SPM_PROMOTIONPROJECTGROUP.FID` ← `T_SPM_PROMOTIONPROJECTGROUP_L.FID` （R_DRP_PPG_PPGL）
  - `T_SPM_PROMOTIONPROJECTGROUP.FID` ← `T_SPM_PROMOTIONPROJECT.FPROMOTIONPROJECTGROUPID` （R_DRP_PROMOPRO_PROMOPROG）

### 27. `T_DRP_CHANNELSOURCE` — T_DRP_CHANNELSOURCE(渠道供货信息)

- 字段 **12** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK; 被引用→T_DRP_CHANNELSRCMATERIAL.FENTRYID |
| 2 | FCHANNELID | 渠道ID | int | - | ✓ | FK→T_DRP_CHANNEL.FCHANNELID |
| 3 | FSOURCETYPE | 供货类型(作废) | varchar(36) | 36 | ✓ |  |
| 4 | FSOURCESUPPLIERID | 供货单位(作废) | int | - | ✓ |  |
| 5 | FISDEFAULT | 是否默认(作废) | char(1) | 1 | ✓ |  |
| 6 | FLEADTIME | 提前期(作废) | int | - | ✓ |  |
| 7 | FNOTE | 备注 | nvarchar(255) | 255 |  |  |
| 8 | FSEQ | 序号 | int | - | ✓ |  |
| 9 | FSTOCKORGID | 供货仓库组织 | int | - | ✓ |  |
| 10 | FSTOCKID | 供货仓库 | int | - | ✓ |  |
| 11 | FREQUESTID | 要货渠道ID | int | - | ✓ |  |
| 12 | FSETTLETID | 组织间结算价目表 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_CHANNELSOURCE.FENTRYID` ← `T_DRP_CHANNELSRCMATERIAL.FENTRYID` （Reference_8）
- ⬇️ 引用（作为子表）：
  - `T_DRP_CHANNELSOURCE.FCHANNELID` → `T_DRP_CHANNEL.FCHANNELID` （Reference_7）

### 28. `T_DRP_CHANNELSTOCK` — T_DRP_CHANNELSTOCK(渠道仓库信息)

- 字段 **9** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键 | int | - | ✓ | PK; 被引用→T_DRP_CHANNELSTOCKMATERIAL.FENTRYID |
| 2 | FCHANNELID | 渠道ID | int | - | ✓ | FK→T_DRP_CHANNEL.FCHANNELID |
| 3 | FSTOCKORGID | 库存组织ID | int | - | ✓ |  |
| 4 | FISDEFAULT | 是否默认 | char(1) | 1 | ✓ |  |
| 5 | FNOTE | 备注 | nvarchar(255) | 255 |  |  |
| 6 | FSTOCKPRIOR | 配货优先顺序 | int | - | ✓ |  |
| 7 | FSEQ | 序号 | int | - | ✓ |  |
| 8 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 9 | FSTOCKISDRP | 是否参与DRP运算 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_CHANNELSTOCK.FENTRYID` ← `T_DRP_CHANNELSTOCKMATERIAL.FENTRYID` （Reference_210）
- ⬇️ 引用（作为子表）：
  - `T_DRP_CHANNELSTOCK.FCHANNELID` → `T_DRP_CHANNEL.FCHANNELID` （Reference_212）

### 29. `T_DRP_FACTOR` — T_DRP_FACTOR(方案元素)

- 字段 **16** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 元素ID | int | - | ✓ | PK; 被引用→T_DRP_FACTOR_L.FID |
| 2 | FPSQLID | PSQL主键ID | int | - | ✓ | FK→T_DRP_PSQL.FPSQLID |
| 3 | FUNIQUE | 元素唯一标识 | varchar(30) | 30 | ✓ |  |
| 4 | FFIELDNAME | 字段别名 | varchar(30) | 30 | ✓ |  |
| 5 | FEXPRESSION | 字段表达式 | varchar(255) | 255 | ✓ |  |
| 6 | FNUMBER | 编码 | varchar(30) | 30 | ✓ |  |
| 7 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 13 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 14 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 15 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 16 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_FACTOR.FID` ← `T_DRP_FACTOR_L.FID` （R_DRP_PLANFACTOR_FACTOR_L）
- ⬇️ 引用（作为子表）：
  - `T_DRP_FACTOR.FPSQLID` → `T_DRP_PSQL.FPSQLID` （R_DRP_PSQL_FACTOR）

### 30. `T_RPM_ACCOUNTBALANCE` — T_RPM_ACCOUNTBALANCE(返利账户余额表)

- 字段 **19** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK; 被引用→T_RPM_ACCOUNTUPDATEDETAIL.FACCOUNTBALANCEID |
| 2 | FBILLNO | 编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FACCOUNTID | 账户 | int | - | ✓ | FK→T_RPM_ACCOUNT.FID |
| 4 | FCUSTOMERID | 客户 | int | - | ✓ |  |
| 5 | FCUSTMASTERID | 客户分配内码 | int | - | ✓ |  |
| 6 | FORGID | 核算组织 | int | - | ✓ |  |
| 7 | FISINIT | 是否初始化 | char(1) | 1 | ✓ |  |
| 8 | FBALANCEAMOUNT | 账户余额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FUPDATETIME | 更新时间 | datetime | - |  |  |
| 10 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 11 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 12 | FCREATORID | 创建人 | int | - | ✓ |  |
| 13 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 14 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 15 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 16 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 17 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 18 | FORDERCUSTOMERID | 订货客户 | int | - | ✓ |  |
| 19 | FISGROUPREBATE | 是否集团客户返利 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_RPM_ACCOUNTBALANCE.FID` ← `T_RPM_ACCOUNTUPDATEDETAIL.FACCOUNTBALANCEID` （Reference_96）
- ⬇️ 引用（作为子表）：
  - `T_RPM_ACCOUNTBALANCE.FACCOUNTID` → `T_RPM_ACCOUNT.FID` （Reference_95）

### 31. `T_RPM_RPMODEENTRY` — T_RPM_RPMODEENTRY(返利模式属性说明)

- 字段 **5** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键ID | int | - | ✓ | PK; 被引用→T_RPM_RPMODEENTRY_L.FENTRYID |
| 2 | FRPMODEID | 返利模式ID | int | - | ✓ | FK→T_RPM_RPMODE.FRPMODEID |
| 3 | FPROPERTY | 属性字段 | nvarchar(30) | 30 | ✓ |  |
| 4 | FISSHOW | 是否支持 | char(1) | 1 | ✓ |  |
| 5 | FSEQ | 序号 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_RPM_RPMODEENTRY.FENTRYID` ← `T_RPM_RPMODEENTRY_L.FENTRYID` （R_RPMODEENTRY_L）
- ⬇️ 引用（作为子表）：
  - `T_RPM_RPMODEENTRY.FRPMODEID` → `T_RPM_RPMODE.FRPMODEID` （R_RPMODE_RPMODEENTRY）

### 32. `T_SPM_PROMOTIONAPPLYENTRY` — T_SPM_PROMOTIONAPPLYENTRY(促销申请分录表)

- 字段 **6** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK; 被引用→T_SPM_PROMOTIONAPPLYENTRY_L.FENTRYID |
| 2 | FID | 单据ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONAPPLY.FID |
| 3 | FSEQ | 分录序号 | int | - |  |  |
| 4 | FPROMOTIONPROJECTID | 促销费用项目 | int | - | ✓ |  |
| 5 | FPROMOTIONPROJECTGROUPID | 促销类型 | int | - | ✓ |  |
| 6 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SPM_PROMOTIONAPPLYENTRY.FENTRYID` ← `T_SPM_PROMOTIONAPPLYENTRY_L.FENTRYID` （R_DRP_PROMOAPPE_PROMOAPPEL）
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONAPPLYENTRY.FID` → `T_SPM_PROMOTIONAPPLY.FID` （R_DRP_PROMOAPP_PROMOAPPE）

### 33. `T_SPM_PROMOTIONAPPLYORG` — T_SPM_PROMOTIONAPPLYORG（促销申请组织范围）

- 字段 **9** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据FID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONAPPLY.FID |
| 2 | FENTRYORGID | 分录内码 | int | - | ✓ | 被引用→T_SPM_PROMOTIONAPPLYORG_L.FENTRYORGID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FPARTAKEORGID | 参与促销组织 | int | - | ✓ |  |
| 5 | FPROMOTIONDEPTID | 部门 | int | - | ✓ |  |
| 6 | FEXPECTACHIVEMENT | 预计销售收入 | decimal(23,10) | 23 | ✓ |  |
| 7 | FEXPECTAMOUNT | 预计费用 | decimal[23,10] | 23 | ✓ |  |
| 8 | FPROMOTIONSTARTDATE | 促销开始日期 | datetime | - |  |  |
| 9 | FPROMOTIONENDDATE | 促销结束日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SPM_PROMOTIONAPPLYORG.FENTRYORGID` ← `T_SPM_PROMOTIONAPPLYORG_L.FENTRYORGID` （R_SPM_PROMOTIONAPPLYORG_L）
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONAPPLYORG.FID` → `T_SPM_PROMOTIONAPPLY.FID` （R_SPM_PROMOAPP_ORG_F）

### 34. `T_SPM_PROMOTIONMODEENTRY` — T_SPM_PROMOTIONMODEENTRY(促销模式分录)

- 字段 **5** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码ID | int | - | ✓ | PK; 被引用→T_SPM_PROMOTIONMODEENTRY_L.FENTRYID |
| 2 | FPROMOTIONMODEID | 单据ID | int | - | ✓ | FK→T_SPM_PROMOTIONMODE.FPROMOTIONMODEID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FPROPERTY | 属性 | nvarchar(50) | 50 | ✓ |  |
| 5 | FISSHOW | 是否显示 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SPM_PROMOTIONMODEENTRY.FENTRYID` ← `T_SPM_PROMOTIONMODEENTRY_L.FENTRYID` （R_DRP_PROMOMODEENTRY_L）
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONMODEENTRY.FPROMOTIONMODEID` → `T_SPM_PROMOTIONMODE.FPROMOTIONMODEID` （R_DRP_PROMODOME_ENTRY）

### 35. `T_SPM_PROMOTIONPROJECT` — T_SPM_PROMOTIONPROJECT(促销费用项目（废弃）)

- 字段 **13** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPROMOTIONPROJECTID | 促销费用项目主键ID | int | - | ✓ | 被引用→T_SPM_PROMOTIONPROJECT_L.FPROMOTIONPROJECTID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FMODIFYDATE | 修改时间 | datetime | - |  |  |
| 8 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 9 | FFORBIDERID | 禁用人 | int | - | ✓ |  |
| 10 | FFORBIDDATE | 禁用时间 | datetime | - |  |  |
| 11 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 12 | FAPPROVEDATE | 审核时间 | datetime | - |  |  |
| 13 | FPROMOTIONPROJECTGROUPID | 促销费用项目分类 | int | - | ✓ | FK→T_SPM_PROMOTIONPROJECTGROUP.FID |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SPM_PROMOTIONPROJECT.FPROMOTIONPROJECTID` ← `T_SPM_PROMOTIONPROJECT_L.FPROMOTIONPROJECTID` （Reference_14）
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONPROJECT.FPROMOTIONPROJECTGROUPID` → `T_SPM_PROMOTIONPROJECTGROUP.FID` （R_DRP_PROMOPRO_PROMOPROG）

### 36. `T_DRP_CHANNELTYPE` — T_DRP_CHANNELTYPE(渠道类别)

- 字段 **17** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK; 被引用→T_DRP_CHANNELTYPE_L.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FCHANNELRESOURCETYPE | 渠道资源 | varchar(36) | 36 | ✓ |  |
| 4 | FCHANNELTYPE | 渠道类别分组 | varchar(36) | 36 | ✓ |  |
| 5 | FCHANNELBELONG | 渠道归属 | varchar(36) | 36 | ✓ |  |
| 6 | FISSYSTEM | 是否系统预置 | char(1) | 1 | ✓ |  |
| 7 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 8 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 11 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 12 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 13 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 14 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 15 | FFORBIDERID | 禁用人 | int | - | ✓ |  |
| 16 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 17 | FCHANNELTYPEID | 渠道类别（分组） | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_CHANNELTYPE.FID` ← `T_DRP_CHANNELTYPE_L.FID` （Reference_94）

### 37. `T_DRP_DISTRIBUTION` — T_DRP_DISTRIBUTION(配送单)

- 字段 **23** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据内码 | int | - | ✓ | PK; 被引用→T_DRP_DISTRIBUTIONENTRY.FID |
| 2 | FNUMBER | 单据编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FREQUESTDATE | 申请日期 | datetime | - | ✓ |  |
| 4 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 5 | FCALLINSTORAGEORGID | 调入库存组织 | int | - | ✓ |  |
| 6 | FCALLOUTSTORAGEORGID | 调出库存组织 | int | - | ✓ |  |
| 7 | FBILLSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 8 | FDESCRIPTION | 摘要 | nvarchar(255) | 255 | ✓ |  |
| 9 | FPRICELISTID | 价目表 | int | - | ✓ |  |
| 10 | FCURRENCYID | 结算币别 | int | - | ✓ |  |
| 11 | FISINCLUDEDTAX | 是否含税 | char(1) | 1 | ✓ |  |
| 12 | FCREATORID | 创建人 | int | - | ✓ |  |
| 13 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 14 | FMODIFIERID | 最后修改人 | int | - | ✓ |  |
| 15 | FMODIFYDATE | 最后修改日期 | datetime | - |  |  |
| 16 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 17 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 18 | FCLOSESTATUS | 关闭状态 | char(1) | 1 | ✓ |  |
| 19 | FCLOSERID | 关闭人 | int | - | ✓ |  |
| 20 | FCLOSEDATE | 关闭日期 | datetime | - |  |  |
| 21 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 22 | FCANCELLERID | 作废人 | int | - | ✓ |  |
| 23 | FCANCELDATE | 作废日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_DISTRIBUTION.FID` ← `T_DRP_DISTRIBUTIONENTRY.FID` （Reference_21）

### 38. `T_DRP_ELEMENT` — T_DRP_ELEMENT(方案要素)

- 字段 **17** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 要素ID | int | - | ✓ | PK; 被引用→T_DRP_ELEMENT_L.FID |
| 2 | FUNIQUE | 唯一标识 | varchar(30) | 30 | ✓ |  |
| 3 | FISSYSTEM | 是否系统预置 | char(1) | 1 | ✓ |  |
| 4 | FFIELDALIAS | 对应字段别名 | varchar(30) | 30 | ✓ |  |
| 5 | FEXPRESSION | 元素公式 | xml | - |  |  |
| 6 | FNUMBER | 编码 | varchar(30) | 30 | ✓ |  |
| 7 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 10 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 13 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 14 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 15 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 16 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 17 | FISAUTOLOAD | 是否自动携带取值 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_ELEMENT.FID` ← `T_DRP_ELEMENT_L.FID` （R_DRP_PLANELEMENT_ELEMENT_L）

### 39. `T_DRP_PLAN` — T_DRP_PLAN(要补货方案)

- 字段 **16** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPLANID | 要补货方案ID | int | - | ✓ | 被引用→T_DRP_PLAN_L.FPLANID |
| 2 | FNUMBER | 编码 | varchar(30) | 30 | ✓ |  |
| 3 | FTRIGGEREXPRESSION | 触发条件要素公式 | xml | - |  |  |
| 4 | FELEMENTEXPRESSION | 要素公式 | xml | - |  |  |
| 5 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 11 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 12 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 13 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 14 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 15 | FCREATEORGID | 创建组织 | int | - |  |  |
| 16 | FISSYSTEM | 是否系统预置 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_PLAN.FPLANID` ← `T_DRP_PLAN_L.FPLANID` （R_DRP_PLAN_PLAN_L）

### 40. `T_DRP_REORDERBILL` — T_DRP_REORDERBILL(补货单)

- 字段 **23** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_DRP_REORDERBILLENTRY.FID |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 4 | FSUPPLYCHANNELID | 供货渠道 | int | - | ✓ |  |
| 5 | FSUPPLYORGID | 供货组织 | int | - | ✓ |  |
| 6 | FAPPUSERID | 申请人 | int | - | ✓ |  |
| 7 | FAPPDATE | 申请日期 | datetime | - |  |  |
| 8 | FSETTLECURRID | 结算币别 | int | - | ✓ |  |
| 9 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 10 | FCREATORID | 创建人 | int | - | ✓ |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 13 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 14 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 15 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 16 | FCLOSESTATUS | 关闭状态 | char(1) | 1 | ✓ |  |
| 17 | FCLOSERID | 关闭人 | int | - | ✓ |  |
| 18 | FCLOSEDATE | 关闭日期 | datetime | - |  |  |
| 19 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 20 | FCANCELLERID | 作废人 | int | - | ✓ |  |
| 21 | FCANCELDATE | 作废日期 | datetime | - |  |  |
| 22 | FISINCLUDEDTAX | 是否含税 | char(1) | 1 | ✓ |  |
| 23 | FNOTE | 备注 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_REORDERBILL.FID` ← `T_DRP_REORDERBILLENTRY.FID` （Reference_11）

### 41. `T_DRP_SYNDATACONFIG` — T_DRP_SYNDATACONFIG(同步数据配置)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_DRP_DATASYNCONFIG.FSYNDATACONFIGID |
| 2 | FSYNDATA | 同步数据 | nvarchar(50) | 50 | ✓ |  |
| 3 | FSYNTYPE | 同步类型 | int | - | ✓ |  |
| 4 | FCANCHECK | 可否选中 | char(1) | 1 | ✓ |  |
| 5 | FCANFILTER | 可否设置过滤方案 | char(1) | 1 | ✓ |  |
| 6 | FSYNDATACONFIGID | 同步数据主键 | int | - | ✓ |  |
| 7 | FDIRECTION | 同步方向 | varchar(20) | 20 | ✓ |  |
| 8 | FSYNSTATUS | 同步状态 | char(1) | 1 | ✓ |  |
| 9 | FSYNCPERCENT | 进度 | decimal(28,10) | 28 | ✓ |  |
| 10 | FSYNCCOUNTER | 同步条数 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_DRP_SYNDATACONFIG.FID` ← `T_DRP_DATASYNCONFIG.FSYNDATACONFIGID` （R_DRP_SYNDATACONFIG_DATASYNCONFIG）

### 42. `T_RPM_RPSTATEMENT` — T_RPM_RPSTATEMENT(返利结算单)

- 字段 **23** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK; 被引用→T_RPM_RPSTATEMENTENTRY.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 4 | FBILLDATE | 单据日期 | datetime | - | ✓ |  |
| 5 | FSETTLECURRID | 结算币别 | int | - | ✓ |  |
| 6 | FFINANCEORGID | 结算组织 | int | - | ✓ |  |
| 7 | FRETURNTYPE | 返利返还方式 | varchar(20) | 20 | ✓ |  |
| 8 | FDEPTID | 部门 | int | - | ✓ |  |
| 9 | FAPPUSERID | 业务人(结算员) | int | - | ✓ |  |
| 10 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 11 | FCREATORID | 创建人 | int | - | ✓ |  |
| 12 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 13 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 14 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 15 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 16 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 17 | FBASESETTLECURRID | 结算本位币 | int | - | ✓ |  |
| 18 | FRATETYPEID | 汇率类型 | int | - | ✓ |  |
| 19 | FEXCHANGERATE | 汇率 | decimal(19,6) | 19 | ✓ |  |
| 20 | FBILLSOURCE | 单据来源 | varchar(20) | 20 | ✓ |  |
| 21 | FACCOUNTID | 返利账户 | int | - | ✓ |  |
| 22 | FISSETTLEMENT | 是否已结算 | char(1) | 1 | ✓ |  |
| 23 | FISEXCEPTRPT | 不参与返利余额报表统计 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_RPM_RPSTATEMENT.FID` ← `T_RPM_RPSTATEMENTENTRY.FID` （R_RPM_RPSTATEMENT_ENTRY）

### 43. `T_RPM_RPPOLICYENTRY` — T_RPM_RPPOLICYENTRY(返利政策明细)

- 字段 **27** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 2 | FSEQ | 分录行号 | int | - | ✓ |  |
| 3 | FID | 返利政策ID | int | - | ✓ | PK; FK→T_RPM_RPPOLICY.FID |
| 4 | FGROUPNUMBER | 组号 | int | - | ✓ |  |
| 5 | FRPCYCLEID | 返利周期 | int | - | ✓ | FK→T_RPM_RETURNCYCLE.FRPCYCLEID |
| 6 | FMATERIALGROUPID | 物料分组 | int | - | ✓ |  |
| 7 | FMATMASTERID | 物料内码 | int | - | ✓ |  |
| 8 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 9 | FASSISTPROPERTYID | 辅助属性 | int | - | ✓ |  |
| 10 | FUNITID | 计量单位 | int | - | ✓ |  |
| 11 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 12 | FPURCHASEQTY | 购买数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FBASEPURCHASEQTY | 基本购买数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FPURCHASEAMOUNT | 购买金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FTARGETQTY | 指标数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FBASETARGETQTY | 指标基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 17 | FTARGETAMOUNT | 指标金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FTARGETRATE | 指标完成率 | decimal(19,6) | 19 | ✓ |  |
| 19 | FRPTYPE | 返利方式 | varchar(20) | 20 | ✓ |  |
| 20 | FPRESENTTYPE | 赠品 | varchar(20) | 20 | ✓ |  |
| 21 | FENTRYPRESENTQTY | 赠品数量 | decimal(23,10) | 23 | ✓ |  |
| 22 | FPRESENTCYCLENUM | 赠品赠送基数 | decimal(23,10) | 23 | ✓ |  |
| 23 | FBASEPRESENTQTY | 基本赠品数量 | decimal(23,10) | 23 | ✓ |  |
| 24 | FRPRATE | 返利率 | decimal(19,6) | 19 | ✓ |  |
| 25 | FRPAMOUNT | 单位返利额 | decimal(23,10) | 23 | ✓ |  |
| 26 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 27 | FRPFIXAMOUNT | 固定返利额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_RPPOLICYENTRY.FRPCYCLEID` → `T_RPM_RETURNCYCLE.FRPCYCLEID` （R_RPPOLICYENTRY_RPCYCLE）
  - `T_RPM_RPPOLICYENTRY.FID` → `T_RPM_RPPOLICY.FID` （R_RPM_POLICY_ENTRY）

### 44. `T_RPM_RPSTATEMENTENTRY` — T_RPM_RPSTATEMENTENTRY(返利结算单明细)

- 字段 **29** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键ID | int | - | ✓ | PK |
| 2 | FID | 结算单ID | int | - | ✓ | PK; FK→T_RPM_RPSTATEMENT.FID |
| 3 | FSEQ | 分录行号 | int | - | ✓ |  |
| 4 | FRPPOLICYID | 返利政策 | int | - | ✓ |  |
| 5 | FRPCYCLEID | 返利周期 | int | - | ✓ | FK→T_RPM_RETURNCYCLE.FRPCYCLEID |
| 6 | FGROUPNUMBER | 组号 | int | - | ✓ |  |
| 7 | FCUSTOMERID | 客户/会员 | int | - | ✓ |  |
| 8 | FRPAMOUNT | 返利金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FRPLOCALAMOUNT | 返利本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FMATERIALID | 赠品物料 | int | - | ✓ |  |
| 11 | FASSISTPROPERTYID | 辅助属性 | int | - | ✓ |  |
| 12 | FUNITID | 计量单位 | int | - | ✓ |  |
| 13 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 14 | FRPQTY | 返利数量 | decimal(23,10) | 23 | ✓ |  |
| 15 | FRPBASEQTY | 返利基本数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FNOTE | 说明 | nvarchar(255) | 255 | ✓ |  |
| 17 | FEXPENSEITEMID | 费用项目 | int | - | ✓ |  |
| 18 | FCONQTY | 关联数量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FBASECONQTY | 基本关联数量 | decimal(23,10) | 23 | ✓ |  |
| 20 | FTOTALQTY | 累计赠送数量 | decimal(23,10) | 23 | ✓ |  |
| 21 | FBASETOTALQTY | 基本累计赠送数量 | decimal(23,10) | 23 | ✓ |  |
| 22 | FCONAMOUNT | 关联金额 | decimal(23,10) | 23 | ✓ |  |
| 23 | FTOTALRPAMOUNT | 累计返利金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FRPOBJECTTYPEID | 返利对象类型 | varchar(36) | 36 | ✓ |  |
| 25 | FRPOBJECTID | 返利对象 | int | - | ✓ |  |
| 26 | FLOCALCONAMOUNT | 关联本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 27 | FLOCALTOTALRPAMOUNT | 累计返利本位币金额 | decimal(23,10) | 23 | ✓ |  |
| 28 | FORDERCUSTOMERID | 订货客户 | int | - | ✓ |  |
| 29 | FISGROUPREBATE | 是否集团客户返利 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_RPSTATEMENTENTRY.FRPCYCLEID` → `T_RPM_RETURNCYCLE.FRPCYCLEID` （R_RPM_RPSTATEMENT_RPCYCLE）
  - `T_RPM_RPSTATEMENTENTRY.FID` → `T_RPM_RPSTATEMENT.FID` （R_RPM_RPSTATEMENT_ENTRY）

### 45. `T_DRP_CHANNELDISTRIBUTION_L` — T_DRP_CHANNELDISTRIBUTION_L(经销代理商多语言表)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 经销代理商ID | int | - | ✓ | PK; FK→T_DRP_CHANNELDISTRIBUTION.FID |
| 3 | FLOCALEID | 语言标识 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 6 | FPOSITIONADDRESS | 地理位置 | nvarchar(80) | 80 | ✓ |  |
| 7 | FSHORTNAME | 简称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_CHANNELDISTRIBUTION_L.FID` → `T_DRP_CHANNELDISTRIBUTION.FID` （Reference_83）

### 46. `T_DRP_CHANNELGROUP_L` — T_DRP_CHANNELGROUP_L(渠道分组多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 渠道分组ID | int | - | ✓ | PK; FK→T_DRP_CHANNELGROUP.FID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_CHANNELGROUP_L.FID` → `T_DRP_CHANNELGROUP.FID` （Reference_10）

### 47. `T_DRP_CHANNELNETSTORES_L` — T_DRP_CHANNELNETSTORES_L(网店档案多语言表)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 网店ID | int | - | ✓ | PK; FK→T_DRP_CHANNELNETSTORES.FID |
| 3 | FLOCALEID | 语言标识 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 6 | FPOSITIONADDRESS | 地理位置 | nvarchar(80) | 80 | ✓ |  |
| 7 | FSHORTNAME | 简称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_CHANNELNETSTORES_L.FID` → `T_DRP_CHANNELNETSTORES.FID` （Reference_92）

### 48. `T_DRP_CHANNELPERSON` — T_DRP_CHANNELPERSON(渠道联系信息)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FCHANNELID | 渠道ID | int | - | ✓ | FK→T_DRP_CHANNEL.FCHANNELID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FPERSONID | 员工ID | int | - | ✓ |  |
| 5 | FTEL | 联系电话 | NVARCHAR2(20) | 20 | ✓ |  |
| 6 | FEMAIL | 电子邮箱 | NVARCHAR2(255) | 255 | ✓ |  |
| 7 | FADDRESS | 联系人地址 | nvarchar(255) | 255 | ✓ |  |
| 8 | FMOBILE | 联系人移动电话 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_CHANNELPERSON.FCHANNELID` → `T_DRP_CHANNEL.FCHANNELID` （R_DRP_CHANNEL_CHANNELPERSON）

### 49. `T_DRP_CHANNELRECEIVE` — T_DRP_CHANNELRECEIVE(渠道网络--收货渠道)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | int | - | ✓ |  |
| 2 | FCHANNELID | 渠道ID | int | - | ✓ |  |
| 3 | FRECEIVECHANNELID | 收货渠道 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_CHANNELRECEIVE.?` → `T_DRP_CHANNEL.FCHANNELID` （Reference_97）

### 50. `T_DRP_CHANNELSRCMATERIAL` — T_DRP_CHANNELSRCMATERIAL(渠道供货物料信息)

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 主键 | int | - | ✓ |  |
| 2 | FENTRYID | 分录ID | int | - |  | PK; FK→T_DRP_CHANNELSOURCE.FENTRYID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 5 | FMINORDERQTY | 最小订货量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FBATCHQTY | 订货批量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FLEADTIME | 物料提前期 | int | - | ✓ |  |
| 8 | FUNITID | 单位 | int | - | ✓ |  |
| 9 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 10 | FBASEBATCHQTY | 基本单位订货批量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FBASEMINORDERQTY | 基本单位最小订货量 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_CHANNELSRCMATERIAL.FENTRYID` → `T_DRP_CHANNELSOURCE.FENTRYID` （Reference_8）

### 51. `T_DRP_CHANNELSTOCKMATERIAL` — T_DRP_CHANNELSTOCKMATERIAL(渠道仓库物料信息)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK; FK→T_DRP_CHANNELSTOCK.FENTRYID |
| 2 | FDETAILID | 子单据体主键 | int | - | ✓ |  |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 5 | FSAFEQTY | 安全库存 | decimal(23,10) | 23 | ✓ |  |
| 6 | FUNITID | 单位 | int | - | ✓ |  |
| 7 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 8 | FBASESAFEQTY | 基本单位安全库存 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_CHANNELSTOCKMATERIAL.FENTRYID` → `T_DRP_CHANNELSTOCK.FENTRYID` （Reference_210）

### 52. `T_DRP_CHANNELSTORES_L` — T_DRP_CHANNELSTORES_L(门店档案多语言表)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 门店ID | int | - | ✓ | PK; FK→T_DRP_CHANNELSTORES.FID |
| 3 | FLOCALEID | 语言标识 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 6 | FPOSITIONADDRESS | 地理位置 | nvarchar(80) | 80 | ✓ |  |
| 7 | FSHORTNAME | 简称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_CHANNELSTORES_L.FID` → `T_DRP_CHANNELSTORES.FID` （Reference_87）

### 53. `T_DRP_CHANNELTYPE_L` — T_DRP_CHANNELTYPE_L(渠道类别)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 渠道类别ID | int | - | ✓ | PK; FK→T_DRP_CHANNELTYPE.FID |
| 3 | FLOCALEID | 语言标识 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_CHANNELTYPE_L.FID` → `T_DRP_CHANNELTYPE.FID` （Reference_94）

### 54. `T_DRP_CHANNEL_L` — T_DRP_CHANNEL_L(渠道档案多语言)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FCHANNELID | 渠道ID | int | - | ✓ | FK→T_DRP_CHANNEL.FCHANNELID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 6 | FSHORTNAME | 简称 | nvarchar(80) | 80 | ✓ |  |
| 7 | FPOSITIONADDRESS | 地理位置 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_CHANNEL_L.FCHANNELID` → `T_DRP_CHANNEL.FCHANNELID` （Reference_209）

### 55. `T_DRP_DATASYNCONFIG` — T_DRP_DATASYNCONFIG(数据同步配置)

- 字段 **20** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FSYNDATACONFIGID | 同步数据配置主键 | int | - | ✓ | FK→T_DRP_SYNDATACONFIG.FID |
| 3 | FISMAIN | 是否同步主数据 | char(1) | 1 | ✓ |  |
| 4 | FSYNOBJECTID | 同步对象标示 | nvarchar(50) | 50 | ✓ |  |
| 5 | FSYNOBJECT | 同步对象名称 | nvarchar(50) | 50 | ✓ |  |
| 6 | FSYNOBJECTDESCRIPTION | 同步对象描述 | nvarchar(50) | 50 | ✓ |  |
| 7 | FWEBSERVICEURL | 同步接口 | nvarchar(100) | 100 | ✓ |  |
| 8 | FSYNLASTUPDATETIME | 同步最后更新时间 | datetime | - |  |  |
| 9 | FSYNWHERE | 同步加载过滤语句 | nvarchar(500) | 500 | ✓ |  |
| 10 | FSYNORDERFIELDKEY | 同步排序字段控件标示 | nvarchar(50) | 50 | ✓ |  |
| 11 | FSYNORDERPROPERTY | 同步排序字段属性 | nvarchar(50) | 50 | ✓ |  |
| 12 | FSYNSEQ | 同步顺序 | int | - | ✓ |  |
| 13 | FISREPLACEREPEATEDNUMBER | 是否替换编码相同的 | char(1) | 1 | ✓ |  |
| 14 | FISREPLACEREPEATEDNAME | 是否替换名称相同的 | char(1) | 1 | ✓ |  |
| 15 | FSEQ | 行号 | int | - | ✓ |  |
| 16 | FDIRECTION | 同步方向 | varchar(20) | 20 | ✓ |  |
| 17 | FISMAPBASEDATA | 是否启用基础资料映射 | char(1) | 1 | ✓ |  |
| 18 | FISMAPSELF | 是否映射本单据 | char(1) | 1 | ✓ |  |
| 19 | FISENABLESERVERMAPSELF | 是否启用服务端映身本单据 | char(1) | 1 | ✓ |  |
| 20 | FISENABLESERVERMAPBASEDATA | 是否启用服务端基础资料映射 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_DATASYNCONFIG.FSYNDATACONFIGID` → `T_DRP_SYNDATACONFIG.FID` （R_DRP_SYNDATACONFIG_DATASYNCONFIG）

### 56. `T_DRP_DISTRIBUTIONCONTACT` — T_DRP_DISTRIBUTIONCONTACT(经销代理商联系信息表)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 经销代理商ID | int | - | ✓ | PK; FK→T_DRP_CHANNELDISTRIBUTION.FID |
| 2 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FCONTACTPERSON | 联系人 | nvarchar(30) | 30 | ✓ |  |
| 5 | FCONTACTMOBILE | 手机号码 | nvarchar(30) | 30 | ✓ |  |
| 6 | FCONTACTTEL | 联系电话 | nvarchar(20) | 20 | ✓ |  |
| 7 | FCONTACTEMAIL | Email | nvarchar(80) | 80 | ✓ |  |
| 8 | FCONTACTADDRESS | 联系地址 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_DISTRIBUTIONCONTACT.FID` → `T_DRP_CHANNELDISTRIBUTION.FID` （Reference_81）

### 57. `T_DRP_DISTRIBUTIONENTRY` — T_DRP_DISTRIBUTIONENTRY(配送单明细)

- 字段 **34** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据ID | int | - | ✓ | PK; FK→T_DRP_DISTRIBUTION.FID |
| 2 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 3 | FSEQ | 分录序号 | int | - | ✓ |  |
| 4 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 5 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 6 | FUNITID | 单位 | int | - | ✓ |  |
| 7 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 9 | FBASEUNITQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FDELIVERYDATE | 交货日期 | datetime | - |  |  |
| 11 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 12 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 13 | FTAXRATE | 税率% | decimal(19,6) | 19 | ✓ |  |
| 14 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FALLAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 17 | FDISCOUNTRATE | 折扣率% | decimal(19,6) | 19 | ✓ |  |
| 18 | FDISCOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FTAXNETPRICE | 净价 | decimal(23,10) | 23 | ✓ |  |
| 20 | FCALLINWAREHOUSEID | 调入仓库 | int | - | ✓ |  |
| 21 | FCALLOUTWAREHOUSEID | 调出仓库 | int | - | ✓ |  |
| 22 | FCOMMENT | 备注 | nvarchar(255) | 255 | ✓ |  |
| 23 | FSOURCEBILLTYPE | 源单类型 | varchar(36) | 36 | ✓ |  |
| 24 | FSOURCEBILLNO | 源单单号 | nvarchar(100) | 100 | ✓ |  |
| 25 | FSOURCEBILLNAME | 源单名称 | nvarchar(36) | 36 | ✓ |  |
| 26 | FJOINQTY | 关联数量 | decimal(23,10) | 23 | ✓ |  |
| 27 | FBASEJOINQTY | 关联基本数量 | decimal(23,10) | 23 | ✓ |  |
| 28 | FENTRYCLOSESTATUS | 业务关闭 | char(1) | 1 | ✓ |  |
| 29 | FENTRYCLOSERID | 业务关闭人 | int | - | ✓ |  |
| 30 | FENTRYCLOSEDATE | 业务关闭日期 | datetime | - |  |  |
| 31 | FJOINTRANSFEROUTQTY | 关联调拨出库数量 | decimal(23,10) | 23 | ✓ |  |
| 32 | FJOINTRANSFEROUTBASEQTY | 关联调拨出库基本数量 | decimal(23,10) | 23 | ✓ |  |
| 33 | FSUPPLYMODELID | 补货模式 | int | - | ✓ |  |
| 34 | FBFLOWID | 业务流程 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_DISTRIBUTIONENTRY.FID` → `T_DRP_DISTRIBUTION.FID` （Reference_21）

### 58. `T_DRP_DISTRIBUTIONSTOCK` — T_DRP_DISTRIBUTIONSTOCK(经销代理商仓库信息表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 经销代理商ID | int | - | ✓ | PK; FK→T_DRP_CHANNELDISTRIBUTION.FID |
| 2 | FENTRYID | 分录主键ID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSTOCKORGID | 库存组织ID | int | - | ✓ |  |
| 5 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 6 | FISDRP | 是否参与DRP运算 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_DISTRIBUTIONSTOCK.FID` → `T_DRP_CHANNELDISTRIBUTION.FID` （Reference_82）

### 59. `T_DRP_ELEMENT_L` — T_DRP_ELEMENT_L(方案要素多语言)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 要素ID | int | - | ✓ | PK; FK→T_DRP_ELEMENT.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FEXPRESSIONDESC | 元素公式中文描述 | nvarchar(1000) | 1000 | ✓ |  |
| 6 | FSYSEXPRESSIONDESC | 预置元素公式中文描述 | nvarchar(1000) | 1000 | ✓ |  |
| 7 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_ELEMENT_L.FID` → `T_DRP_ELEMENT.FID` （R_DRP_PLANELEMENT_ELEMENT_L）

### 60. `T_DRP_FACTOR_L` — T_DRP_FACTOR_L(方案元素多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 元素ID | int | - |  | PK; FK→T_DRP_FACTOR.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(800) | 800 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_FACTOR_L.FID` → `T_DRP_FACTOR.FID` （R_DRP_PLANFACTOR_FACTOR_L）

### 61. `T_DRP_MATERIALEXTEND` — T_DRP_MATERIALEXTEND(物料分销特性)

- 字段 **20** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | int | - | ✓ | PK |
| 2 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 3 | FSAFESTOCK | 安全库存 | decimal(23,10) | 23 | ✓ |  |
| 4 | FMAXSTOCK | 最大库存 | decimal(23,10) | 23 | ✓ |  |
| 5 | FREORDERGOOD | 要补货点 | decimal(23,10) | 23 | ✓ |  |
| 6 | FAVGDAYORDERQTY | 日平均销量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FREORDERQTY | 要补货批量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FMINQTY | 最小批量 | decimal(23,10) | 23 | ✓ |  |
| 9 | FMAXQTY | 最大批量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FREORDERLEADDAYS | 要补货提前期 | int | - | ✓ |  |
| 11 | FREORDERINTERVALTIME | 要补货周期 | int | - | ✓ |  |
| 12 | FREORDERMODEID | 补货模式ID | int | - | ✓ | FK→T_DRP_REORDERMODE.FREORDERMODEID |
| 13 | FREORDERPLANID | 要补货方案ID | int | - | ✓ |  |
| 14 | FBASESAFESTOCK | 基本单位安全库存 | decimal(23,10) | 23 | ✓ |  |
| 15 | FBASEMAXSTOCK | 基本单位最大库存 | decimal(23,10) | 23 | ✓ |  |
| 16 | FBASEREORDERGOOD | 基本单位要补货点 | decimal(23,10) | 23 | ✓ |  |
| 17 | FBASEAVGDAYORDERQTY | 基本单位日平均销量 | decimal(23,10) | 23 | ✓ |  |
| 18 | FBASEREORDERQTY | 基本单位要补货批量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FBASEMINQTY | 基本单位最小批量 | decimal(23,10) | 23 | ✓ |  |
| 20 | FBASEMAXQTY | 基本单位最大批量 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_MATERIALEXTEND.FREORDERMODEID` → `T_DRP_REORDERMODE.FREORDERMODEID` （R_DRP_REORDEMODE_MATERIALEXTEND）

### 62. `T_DRP_NEEDAPPENTRY` — T_DRP_NEEDAPPENTRY(要货申请单明细)

- 字段 **42** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据ID | int | - | ✓ | PK; FK→T_DRP_NEEDAPP.FID |
| 2 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 5 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 6 | FUNITID | 单位 | int | - | ✓ |  |
| 7 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 9 | FBASEUNITQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FNOTE | 备注 | nvarchar(255) | 255 |  |  |
| 11 | FMRPCLOSESTATUS | 业务关闭状态 | char(1) | 1 | ✓ |  |
| 12 | FMRPCLOSEDATE | 业务关闭日期 | datetime | - |  |  |
| 13 | FMRPCLOSERID | 业务关闭人 | int | - | ✓ |  |
| 14 | FSOURCEBILLTYPE | 源单类型 | varchar(36) | 36 | ✓ |  |
| 15 | FSOURCEBILLNO | 源单编号 | nvarchar(100) | 100 | ✓ |  |
| 16 | FJOINQTY | 关联数量 | decimal(23,10) | 23 | ✓ |  |
| 17 | FBASEJOINQTY | 基本单位关联数量 | decimal(23,10) | 23 | ✓ |  |
| 18 | FSTOCKQTY | 入库数量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FBASESTOCKQTY | 基本单位入库数量 | decimal(23,10) | 23 | ✓ |  |
| 20 | FORDERQTY | 订单数量 | decimal(23,10) | 23 | ✓ |  |
| 21 | FBASEORDERQTY | 基本单位订单数量 | decimal(23,10) | 23 | ✓ |  |
| 22 | FDELIVERYDATE | 交货日期 | datetime | - |  |  |
| 23 | FLEADTIME | 运输提前期 | int | - | ✓ |  |
| 24 | FISSALE | 允许销售 | char(1) | 1 | ✓ |  |
| 25 | FBASEJOINTRANSFERQTY | 基本单位关联调拨数量(作废) | decimal(23,10) | 23 | ✓ |  |
| 26 | FJOINTRANSFERQTY | 关联调拨数量(作废) | decimal(23,10) | 23 | ✓ |  |
| 27 | FBFLOWID | 业务流程 | varchar(36) | 36 | ✓ |  |
| 28 | FAPPROVEDQTY | 批准数量 | decimal(23,10) | 23 | ✓ |  |
| 29 | FBASEAPPROVEDQTY | 基本单位批准数量 | decimal(23,10) | 23 | ✓ |  |
| 30 | FHANDLESTATUS | 处理状态 | char(1) | 1 | ✓ |  |
| 31 | FHANDLERID | 处理人 | int | - | ✓ |  |
| 32 | FHANDLEDATE | 处理时间 | datetime | - |  |  |
| 33 | FSTOCKORGID | 要货库存组织 | int | - | ✓ |  |
| 34 | FSTOCKID | 要货仓库 | int | - | ✓ |  |
| 35 | FPURCHASEQTY | 采购申请数量 | decimal(23,10) | 23 | ✓ |  |
| 36 | FBASEPURCHASEQTY | 基本单位采购申请数量 | decimal(23,10) | 23 | ✓ |  |
| 37 | FDISTRIBUTEQTY | 配送数量 | decimal(23,10) | 23 | ✓ |  |
| 38 | FBASEDISTRIBUTEQTY | 基本单位配送数量 | decimal(23,10) | 23 | ✓ |  |
| 39 | FREORDERMODEID | 补货模式 | int | - | ✓ |  |
| 40 | FHANDLEORGID | 处理组织 | int | - | ✓ |  |
| 41 | FTRANSFEROUTQTY | 已调出数量 | decimal(23,10) | 23 | ✓ |  |
| 42 | FTRANSFEROUTBASEQTY | 已调出基本数量 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_NEEDAPPENTRY.FID` → `T_DRP_NEEDAPP.FID` （Reference_11）

### 63. `T_DRP_NEEDAPPENTRY_F` — T_DRP_NEEDAPPENTRY_F(要货申请单明细_财务信息)

- 字段 **28** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据内码 | int | - | ✓ | PK; FK→T_DRP_NEEDAPP.FID |
| 3 | FPRICECOEFFICIENT | 价格系数 | decimal(19,6) | 19 | ✓ |  |
| 4 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 5 | FTAXRATE | 税率 | decimal(19,6) | 19 | ✓ |  |
| 6 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 7 | FPRICEUNITID | 计价单位内码 | int | - | ✓ |  |
| 8 | FPRICEUNITQTY | 计价单位数量 | decimal(23,10) | 23 | ✓ |  |
| 9 | FDISCOUNTRATE | 折扣率 | decimal(19,6) | 19 | ✓ |  |
| 10 | FTAXNETPRICE | 含税净价 | decimal(23,10) | 23 | ✓ |  |
| 11 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FAMOUNT_LC | 金额（本位币） | decimal(23,10) | 23 | ✓ |  |
| 13 | FALLAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 14 | FALLAMOUNT_LC | 价税合计（本位币） | decimal(23,10) | 23 | ✓ |  |
| 15 | FDISCOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FRECEIPTORGID | 收款组织 | int | - | ✓ |  |
| 17 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 18 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FTAXAMOUNT_LC | 税额（本位币） | decimal(23,10) | 23 | ✓ |  |
| 20 | FACCOUNTCONDITION | 立账条件 | int | - | ✓ |  |
| 21 | FLIMITDOWNPRICE | 最低限价 | decimal(23,10) | 23 | ✓ |  |
| 22 | FSETTLETYPEID | 结算方式 | int | - | ✓ |  |
| 23 | FBEFDISAMT | 折前金额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FBEFDISALLAMT | 折前价税合计 | decimal(23,10) | 23 | ✓ |  |
| 25 | FTAXCOMBINATION | 税组合 | int | - | ✓ |  |
| 26 | FRECEIPTCONDITIONID | 收款条件 | int | - | ✓ |  |
| 27 | FSYSPRICE | 系统定价 | decimal(23,10) | 23 | ✓ |  |
| 28 | FISFREE | 免费 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_NEEDAPPENTRY_F.FID` → `T_DRP_NEEDAPP.FID` （Reference_12）

### 64. `T_DRP_NETSTORESCONTACT` — T_DRP_NETSTORESCONTACT(网店联系信息表)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 网店ID | int | - | ✓ | PK; FK→T_DRP_CHANNELNETSTORES.FID |
| 2 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FCONTACTPERSONID | 联系人 | int | - | ✓ |  |
| 5 | FCONTACTMOBILE | 手机号码 | nvarchar(50) | 50 | ✓ |  |
| 6 | FCONTACTTEL | 联系电话 | nvarchar(20) | 20 | ✓ |  |
| 7 | FCONTACTEMAIL | Email | nvarchar(80) | 80 | ✓ |  |
| 8 | FCONTACTADDRESS | 联系地址 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_NETSTORESCONTACT.FID` → `T_DRP_CHANNELNETSTORES.FID` （Reference_93）

### 65. `T_DRP_NETSTORESSTOCK` — T_DRP_NETSTORESSTOCK(网店仓库信息表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 网店ID | int | - | ✓ | PK; FK→T_DRP_CHANNELNETSTORES.FID |
| 2 | FENTRYID | 分录主键ID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSTOCKORGID | 库存组织ID | int | - | ✓ |  |
| 5 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 6 | FISDRP | 是否参与DRP运算 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_NETSTORESSTOCK.FID` → `T_DRP_CHANNELNETSTORES.FID` （Reference_91）

### 66. `T_DRP_ORGBRANCHCONTACT` — T_DRP_ORGBRANCHCONTACT(分支机构联系人)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 分支机构ID | int | - | ✓ | PK; FK→T_DRP_ORGBRANCH.FID |
| 2 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FCONTACTPERSONID | 联系人 | int | - | ✓ |  |
| 5 | FCONTACTMOBILE | 手机号码 | nvarchar(30) | 30 | ✓ |  |
| 6 | FCONTACTTEL | 联系电话 | nvarchar(20) | 20 | ✓ |  |
| 7 | FCONTACTEMAIL | Email | nvarchar(80) | 80 | ✓ |  |
| 8 | FCONTACTADDRESS | 联系地址 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_ORGBRANCHCONTACT.FID` → `T_DRP_ORGBRANCH.FID` （Reference_76）

### 67. `T_DRP_ORGBRANCHSTOCK` — T_DRP_ORGBRANCHSTOCK(分支机构仓库信息表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 分支机构ID | int | - | ✓ | PK; FK→T_DRP_ORGBRANCH.FID |
| 2 | FENTRYID | 分录主键ID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSTOCKORGID | 库存组织ID | int | - | ✓ |  |
| 5 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 6 | FISDRP | 是否参与DRP运算 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_ORGBRANCHSTOCK.FID` → `T_DRP_ORGBRANCH.FID` （Reference_74）

### 68. `T_DRP_ORGBRANCH_L` — T_DRP_ORGBRANCH_L(分支机构多语言表)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 分支机构ID | int | - | ✓ | PK; FK→T_DRP_ORGBRANCH.FID |
| 3 | FLOCALEID | 语言标识 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 6 | FPOSITIONADDRESS | 地理位置 | nvarchar(80) | 80 | ✓ |  |
| 7 | FSHORTNAME | 简称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_ORGBRANCH_L.FID` → `T_DRP_ORGBRANCH.FID` （Reference_73）

### 69. `T_DRP_PLAN_L` — T_DRP_PLAN_L(要补货方案多语言)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FPLANID | 要补货方案ID | int | - |  | FK→T_DRP_PLAN.FPLANID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FTRIGGEREXPRESSIONDESC | 触发条件表达式中文描述 | nvarchar(1000) | 1000 | ✓ |  |
| 6 | FELEMENTEXPRESSIONDESC | 要素公式中文描述 | nvarchar(1000) | 1000 | ✓ |  |
| 7 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_PLAN_L.FPLANID` → `T_DRP_PLAN.FPLANID` （R_DRP_PLAN_PLAN_L）

### 70. `T_DRP_PSQL_L` — T_DRP_PSQL_L(元素SQL多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FPSQLID | PSQL主键ID | int | - | ✓ | FK→T_DRP_PSQL.FPSQLID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_PSQL_L.FPSQLID` → `T_DRP_PSQL.FPSQLID` （R_DRP_PSQL_PSQL_L）

### 71. `T_DRP_REORDERBILLENTRY` — T_DRP_REORDERBILLENTRY(补货单明细)

- 字段 **40** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据ID | int | - | ✓ | PK; FK→T_DRP_REORDERBILL.FID |
| 2 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 5 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 6 | FUNITID | 单位 | int | - | ✓ |  |
| 7 | FPRICEUNITID | 计价单位 | int | - | ✓ |  |
| 8 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 9 | FQTY | 补货数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FBASEUNITQTY | 基本单位补货数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FAPPROVEDQTY | 批准数量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FBASEAPPROVEDQTY | 基本单位批准数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FJOINQTY | 关联数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FBASEJOINQTY | 基本单位关联数量 | decimal(23,10) | 23 | ✓ |  |
| 15 | FPURCHASEQTY | 采购申请数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FBASEPURCHASEQTY | 基本单位采购申请数量 | decimal(23,10) | 23 | ✓ |  |
| 17 | FDISTRIBUTEQTY | 配送数量 | decimal(23,10) | 23 | ✓ |  |
| 18 | FBASEDISTRIBUTEQTY | 基本单位配送数量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FPRICELISTID | 价目表 | int | - | ✓ |  |
| 20 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 21 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 22 | FDISCOUNTRATE | 折扣率 | decimal(19,6) | 19 | ✓ |  |
| 23 | FDISCOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 24 | FTAXNETPRICE | 含税净价 | decimal(23,10) | 23 | ✓ |  |
| 25 | FTAXRATE | 税率 | decimal(19,6) | 19 | ✓ |  |
| 26 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 27 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 28 | FALLAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 29 | FREQCHANNELID | 补货渠道 | int | - | ✓ |  |
| 30 | FREQORGID | 补货组织 | int | - | ✓ |  |
| 31 | FREQSTOCKORGID | 补货库存组织 | int | - | ✓ |  |
| 32 | FSUPPLYSTOCKORGID | 供货库存组织 | int | - | ✓ |  |
| 33 | FDELIVERYDATE | 交货日期 | datetime | - |  |  |
| 34 | FMRPCLOSESTATUS | 业务关闭状态 | char(1) | 1 | ✓ |  |
| 35 | FMRPCLOSEDATE | 业务关闭日期 | datetime | - |  |  |
| 36 | FMRPCLOSERID | 业务关闭人 | int | - | ✓ |  |
| 37 | FNOTE | 备注 | nvarchar(255) | 255 | ✓ |  |
| 38 | FBFLOWID | 业务流程 | varchar(36) | 36 | ✓ |  |
| 39 | FSOURCEBILLTYPE | 源单类型 | varchar(36) | 36 | ✓ |  |
| 40 | FSOURCEBILLNO | 源单编号 | nvarchar(100) | 100 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_REORDERBILLENTRY.FID` → `T_DRP_REORDERBILL.FID` （Reference_11）

### 72. `T_DRP_REORDERDD_RESULT` — T_DRP_REORDERDD_RESULT[补货计算结果表]

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FDDID | 调度ID | int | - | ✓ | FK→T_DRP_REORDERDD.FID |
| 3 | FDDEXECUID | 调度执行ID | varchar(36) | 36 | ✓ |  |
| 4 | FSTARTTIME | 开始执行时间 | datetime | - | ✓ |  |
| 5 | FENDTIME | 执行完成时间 | datetime | - | ✓ |  |
| 6 | FREORDERID | 补货单ID | int | - | ✓ |  |
| 7 | FSUPPCHANNELID | 供货渠道ID | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_REORDERDD_RESULT.FDDID` → `T_DRP_REORDERDD.FID` （R_DRP_REORDERDD_RESULT）

### 73. `T_DRP_REORDERDD_SUP` — T_DRP_REORDERDD_SUP[智能补货调度供货渠道表]

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 调度ID | int | - | ✓ | PK; FK→T_DRP_REORDERDD.FID |
| 3 | FSUPPCHANNEL | 供货渠道ID | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_REORDERDD_SUP.FID` → `T_DRP_REORDERDD.FID` （R_DRP_REORDERDD_SUP）

### 74. `T_DRP_REORDERMODEENTRY` — T_DRP_REORDERMODEENTRY(补货模式分录)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 补货模式分录ID | int | - | ✓ | PK |
| 2 | FREORDERMODEID | 补货模式ID | int | - | ✓ | FK→T_DRP_REORDERMODE.FREORDERMODEID |
| 3 | FCONVERTRULEID | 对应的转换规则ID | varchar(36) | 36 | ✓ |  |
| 4 | FSOURCEFORMID | 转换规则源单 | varchar(36) | 36 | ✓ |  |
| 5 | FTARGETFORMID | 转换规则目标单 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_REORDERMODEENTRY.FREORDERMODEID` → `T_DRP_REORDERMODE.FREORDERMODEID` （R_DRP_REORDERMODE_ENTRY）

### 75. `T_DRP_REORDERMODE_L` — T_DRP_REORDERMODE_L(补货模式多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键ID | int | - | ✓ |  |
| 2 | FREORDERMODEID | 补货模式ID | int | - | ✓ | FK→T_DRP_REORDERMODE.FREORDERMODEID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 5 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_REORDERMODE_L.FREORDERMODEID` → `T_DRP_REORDERMODE.FREORDERMODEID` （R_DRP_REORDERMODE_L）

### 76. `T_DRP_STOCKCHANNELCONT` — T_DRP_STOCKCHANNELCONT(库存渠道联系信息表)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 库存渠道 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FCONTACTPERSONID | 联系人 | int | - | ✓ |  |
| 5 | FCONTACTMOBILE | 手机号码 | nvarchar(30) | 30 | ✓ |  |
| 6 | FCONTACTTEL | 联系电话 | nvarchar(20) | 20 | ✓ |  |
| 7 | FCONTACTEMAIL | Email | nvarchar(80) | 80 | ✓ |  |
| 8 | FCONTACTADDRESS | 联系地址 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_STOCKCHANNELCONT.?` → `T_DRP_STOCKCHANNEL.FID` （Reference_90）

### 77. `T_DRP_STOCKCHANNEL_L` — T_DRP_STOCKCHANNEL_L(库存渠道)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 库存渠道ID | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言标识 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 6 | FPOSITIONADDRESS | 地理位置 | nvarchar(80) | 80 | ✓ |  |
| 7 | FSHORTNAME | 简称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_STOCKCHANNEL_L.?` → `T_DRP_STOCKCHANNEL.FID` （Reference_89）

### 78. `T_DRP_STORESCONTACT` — T_DRP_STORESCONTACT(门店联系信息表)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 门店ID | int | - | ✓ | PK; FK→T_DRP_CHANNELSTORES.FID |
| 2 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FCONTACTPERSONID | 联系人 | int | - | ✓ |  |
| 5 | FCONTACTMOBILE | 手机号码 | nvarchar(30) | 30 | ✓ |  |
| 6 | FCONTACTTEL | 联系电话 | nvarchar(20) | 20 | ✓ |  |
| 7 | FCONTACTEMAIL | Email | nvarchar(80) | 80 | ✓ |  |
| 8 | FCONTACTADDRESS | 联系地址 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_STORESCONTACT.FID` → `T_DRP_CHANNELSTORES.FID` （Reference_88）

### 79. `T_DRP_STORESSTOCK` — T_DRP_STORESSTOCK(门店仓库信息表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 门店ID | int | - | ✓ | PK; FK→T_DRP_CHANNELSTORES.FID |
| 2 | FENTRYID | 分录主键ID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSTOCKORGID | 库存组织ID | int | - | ✓ |  |
| 5 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 6 | FISDRP | 是否参与DRP运算 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_DRP_STORESSTOCK.FID` → `T_DRP_CHANNELSTORES.FID` （Reference_86）

### 80. `T_RPM_ACCOUNTBALANCERULEENTRY` — T_RPM_ACCOUNTBALANCERULEENTRY(返利余额使用规则明细)

- 字段 **13** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录主键 | bigint | - | ✓ |  |
| 2 | FID | 规则ID | bigint | - | ✓ | PK; FK→T_RPM_ACCOUNTBALANCERULE.FID |
| 3 | FCUSTOMERTYPEID | 客户类别 | varchar(36) | 36 | ✓ |  |
| 4 | FCUSTOMERID | 客户 | int | - | ✓ |  |
| 5 | FORDERAMOUNT | 订单金额>= | decimal(23,10) | 23 | ✓ |  |
| 6 | FUSERATE | 订单金额使用比例(%) | decimal(23,10) | 23 | ✓ |  |
| 7 | FSEQ | 行号 | int | - | ✓ |  |
| 8 | FSTARTDATE | 开始时间 | datetime | - |  |  |
| 9 | FENDDATE | 结束时间 | datetime | - |  |  |
| 10 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 11 | FUSETYPE | 使用方式 | char(1) | 1 | ✓ |  |
| 12 | FFIXEDAMOUNT | 固定金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FFIXEDUNITAMOUNT | 固定单位金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_ACCOUNTBALANCERULEENTRY.FID` → `T_RPM_ACCOUNTBALANCERULE.FID` （Reference_101）

### 81. `T_RPM_ACCOUNTBALANCERULE_L` — T_RPM_ACCOUNTBALANCERULE_L(返利余额使用规则多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | bigint | - | ✓ |  |
| 2 | FID | 账户ID | bigint | - | ✓ | PK; FK→T_RPM_ACCOUNTBALANCERULE.FID |
| 3 | FLOCALEID | 多语言标识 | int | - | ✓ |  |
| 4 | FNAME | 规则名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_ACCOUNTBALANCERULE_L.FID` → `T_RPM_ACCOUNTBALANCERULE.FID` （Reference_100）

### 82. `T_RPM_ACCOUNTUPDATEDETAIL` — T_RPM_ACCOUNTUPDATEDETAIL(返利账户流水账)

- 字段 **21** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK |
| 2 | FACCOUNTID | 账户ID | int | - | ✓ |  |
| 3 | FFINORGID | 核算组织ID | int | - | ✓ |  |
| 4 | FCUSTOMERID | 客户ID | int | - | ✓ |  |
| 5 | FACCOUNTBALANCEID | 账户余额ID | int | - | ✓ | FK→T_RPM_ACCOUNTBALANCE.FID |
| 6 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 7 | FSRCTYPE | 更新来源类型 | char(1) | 1 | ✓ |  |
| 8 | FFORMID | 单据标识 | varchar(30) | 30 | ✓ |  |
| 9 | FBILLID | 单据ID | int | - | ✓ |  |
| 10 | FBILLENTRYID | 分录ID | int | - | ✓ |  |
| 11 | FBALANCEAMOUNT | 结余账户余额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FAMOUNT | 更新余额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FUPDATETIME | 更新时间 | datetime | - |  |  |
| 14 | FOPERATIONID | 操作人 | int | - | ✓ |  |
| 15 | FOPERATIONLOT | 操作批次 | int | - | ✓ |  |
| 16 | FISRPTEXCEPT | 不参与报表统计 | char(1) | 1 | ✓ |  |
| 17 | FBILLREMARK | 单据备注 | nvarchar(2000) | 2000 | ✓ |  |
| 18 | FORDERCUSTOMERID | 订货客户 | int | - | ✓ |  |
| 19 | FISRPTEXCEPT2 | 不参与报表统计2 | char(1) | 1 | ✓ |  |
| 20 | FISGROUPREBATE | 是否集团客户返利 | char(1) | 1 | ✓ |  |
| 21 | FGROUPCUSTOMERID | 集团客户 | bigint | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_ACCOUNTUPDATEDETAIL.FACCOUNTBALANCEID` → `T_RPM_ACCOUNTBALANCE.FID` （Reference_96）

### 83. `T_RPM_ACCOUNT_L` — T_RPM_ACCOUNT_L(返利账户多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 账户ID | int | - | ✓ | PK; FK→T_RPM_ACCOUNT.FID |
| 3 | FLOCALEID | 多语言标识 | int | - | ✓ |  |
| 4 | FNAME | 账户名 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_ACCOUNT_L.FID` → `T_RPM_ACCOUNT.FID` （Reference_99）

### 84. `T_RPM_BALANCERULEAPTENTRY` — T_RPM_BALANCERULEAPTENTRY(返利余额使用规则指定商品表)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FAPPOINTEDENTRYID | 主键 | int | - | ✓ |  |
| 2 | FID | 主表ID | int | - | ✓ | PK; FK→T_RPM_ACCOUNTBALANCERULE.FID |
| 3 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 4 | FMATERIALGROUP | 物料组 | int | - | ✓ |  |
| 5 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 6 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 7 | FUNITID | 计量单位 | int | - | ✓ |  |
| 8 | FSEQ | 序号 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_BALANCERULEAPTENTRY.FID` → `T_RPM_ACCOUNTBALANCERULE.FID` （Reference_104）

### 85. `T_RPM_RETURNCYCLE_L` — T_RPM_RETURNCYCLE_L(返利周期多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键ID | int | - | ✓ |  |
| 2 | FRPCYCLEID | 返利周期ID | int | - | ✓ | FK→T_RPM_RETURNCYCLE.FRPCYCLEID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_RETURNCYCLE_L.FRPCYCLEID` → `T_RPM_RETURNCYCLE.FRPCYCLEID` （R_RETURNCYCLE_L）

### 86. `T_RPM_RETURNPROFITTYPE_L` — T_RPM_RETURNPROFITTYPE_L(返利类型多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键ID | int | - | ✓ |  |
| 2 | FRPTYPEID | 返利类型ID | int | - | ✓ | FK→T_RPM_RETURNPROFITTYPE.FRPTYPEID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 |  |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_RETURNPROFITTYPE_L.FRPTYPEID` → `T_RPM_RETURNPROFITTYPE.FRPTYPEID` （R_RPTYPE_L）

### 87. `T_RPM_RETURNPROFITWAY_L` — T_RPM_RETURNPROFITWAY_L(返利方式多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键ID | int | - | ✓ |  |
| 2 | FRETURNPROFITWAYID | 返利方式ID | int | - | ✓ | FK→T_RPM_RETURNPROFITWAY.FRETURNPROFITWAYID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_RETURNPROFITWAY_L.FRETURNPROFITWAYID` → `T_RPM_RETURNPROFITWAY.FRETURNPROFITWAYID` （R_RPWAY_L）

### 88. `T_RPM_RPMODEBASISEENTRY` — T_RPM_RPMODEBASISEENTRY(返利模式依据)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键ID | int | - | ✓ | PK |
| 2 | FRPMODEID | 返利模式ID | int | - | ✓ | FK→T_RPM_RPMODE.FRPMODEID |
| 3 | FBILLTYPE | 单据 | varchar(20) | 20 | ✓ |  |
| 4 | FISCHECKED | 是否选择 | char(1) | 1 | ✓ |  |
| 5 | FCONDITION | 过滤条件JSON | varchar(2000) | 2000 | ✓ |  |
| 6 | FCONDITIONSQL | 过滤条件SQL | varchar(2000) | 2000 | ✓ |  |
| 7 | FINNERTABLE | 关联表SQL | varchar(2000) | 2000 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_RPMODEBASISEENTRY.FRPMODEID` → `T_RPM_RPMODE.FRPMODEID` （R_RPMODE_RPMODEBASISEENTRY）

### 89. `T_RPM_RPMODEENTRY_L` — T_RPM_RPMODEENTRY_L(返利模式属性多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键ID | int | - | ✓ |  |
| 2 | FENTRYID | 返利模式属性ID | int | - | ✓ | PK; FK→T_RPM_RPMODEENTRY.FENTRYID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FPROPERTYNAME | 属性别名 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 属性说明 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_RPMODEENTRY_L.FENTRYID` → `T_RPM_RPMODEENTRY.FENTRYID` （R_RPMODEENTRY_L）

### 90. `T_RPM_RPMODEOBJENTRY` — T_RPM_RPMODEOBJENTRY(返利模式对象)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键ID | int | - | ✓ | PK; FK→T_RPM_RPMODE.FRPMODEID |
| 2 | FRPMODEID | 返利模式ID | int | - | ✓ |  |
| 3 | FRPOBJTYPE | 对象类型 | varchar(20) | 20 | ✓ |  |
| 4 | FISCHECKED | 是否选择 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_RPMODEOBJENTRY.FENTRYID` → `T_RPM_RPMODE.FRPMODEID` （R_RPMODE_RPMODEOBJENTRY）

### 91. `T_RPM_RPMODE_L` — T_RPM_RPMODE_L(返利模式多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键ID | int | - | ✓ |  |
| 2 | FRPMODEID | 返利模式ID | int | - | ✓ | FK→T_RPM_RPMODE.FRPMODEID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_RPMODE_L.FRPMODEID` → `T_RPM_RPMODE.FRPMODEID` （R_RPMODE_L）

### 92. `T_RPM_RPPOLICYCUSTOMER` — T_RPM_RPPOLICYCUSTOMER(返利政策参与客户)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 2 | FID | 返利政策ID | int | - | ✓ | PK; FK→T_RPM_RPPOLICY.FID |
| 3 | FCUSTOMERID | 客户 | int | - | ✓ |  |
| 4 | FCUSTMASTERID | 客户内码 | int | - | ✓ |  |
| 5 | FCUSTOMERTYPEID | 客户分类 | varchar(36) | 36 | ✓ |  |
| 6 | FMEMBERID | 会员 | int | - | ✓ |  |
| 7 | FMEMBERDEGREEID | 会员等级 | int | - | ✓ |  |
| 8 | FSEQ | 分录行号 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_RPPOLICYCUSTOMER.FID` → `T_RPM_RPPOLICY.FID` （R_RPM_POLICY_CUSTOMERENTRY）

### 93. `T_RPM_RPPOLICYSALEORG` — T_RPM_RPPOLICYSALEORG(返利政策参与组织)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录主键 | int | - | ✓ |  |
| 2 | FID | 返利政策ID | int | - | ✓ | PK; FK→T_RPM_RPPOLICY.FID |
| 3 | FSALEORGID | 参与销售组织 | int | - | ✓ |  |
| 4 | FSEQ | 分录行号 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_RPM_RPPOLICYSALEORG.FID` → `T_RPM_RPPOLICY.FID` （R_RPM_POLICY_SALEORGENTRY）

### 94. `T_SPM_PRAISEERENTRY` — T_SPM_PRAISEERENTRY(促销结案报告促销明细信息)

- 字段 **19** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 2 | FID | 单据ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONAPPRAISE.FID |
| 3 | FSEQ | 分录序号 | int | - |  |  |
| 4 | FPROMOTIONPROJECTID | 促销费用项目 | int | - | ✓ |  |
| 5 | FVERIETY | 品名 | nvarchar(50) | 50 | ✓ |  |
| 6 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 8 | FAMOUNT | 费用预算金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FBALANCEAMOUNT | 费用预算余额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FORGCOSTAMOUNT | 公司承担金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FORGCOSTRATE | 公司承担比例 | decimal(23,10) | 23 | ✓ |  |
| 12 | FSUPPLIERCOSTAMOUNT | 供应商承担金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FSUPPLIERCOSTRATE | 供应商承担比例 | decimal(23,10) | 23 | ✓ |  |
| 14 | FCUSTOMERCOSTAMOUNT | 客户承担金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FCUSTOMERCOSTRATE | 客户承担比例 | decimal(23,10) | 23 | ✓ |  |
| 16 | FTOTALARAMOUNT | 累计收款金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FTOTALAPAMOUNT | 累计付款金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 19 | FISRPTEXCEPT | 不参与报表统计 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PRAISEERENTRY.FID` → `T_SPM_PROMOTIONAPPRAISE.FID` （Reference_72）

### 95. `T_SPM_PROMOTIONAPPLYCUST` — T_SPM_PROMOTIONAPPLYCUST(促销申请单客户范围)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 促销申请单ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONAPPLY.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FCUSTOMERID | 客户 | int | - | ✓ |  |
| 5 | FCUSTOMERTYPEID | 客户类别 | varchar(36) | 36 | ✓ |  |
| 6 | FCUSTMASTERID | 客户分配内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONAPPLYCUST.FID` → `T_SPM_PROMOTIONAPPLY.FID` （R_PROMOTIONAPPLY_CUST）

### 96. `T_SPM_PROMOTIONAPPLYENTRY_F` — T_SPM_PROMOTIONAPPLYENTRY_F(促销申请分录财务信息)

- 字段 **18** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码ID | int | - | ✓ | PK |
| 2 | FID | 单据ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONAPPLY.FID |
| 3 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 4 | FAMOUNT | 费用预算金额 | decimal(23,10) | 23 | ✓ |  |
| 5 | FBALANCEAMOUNT | 费用预算余额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FORGCOSTAMOUNT | 公司承担金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FORGCOSTRATE | 公司承担比例 | decimal(23,10) | 23 | ✓ |  |
| 8 | FSUPPLIERCOSTAMOUNT | 供应商承担金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FSUPPLIERCOSTRATE | 供应商承担比例 | decimal(23,10) | 23 | ✓ |  |
| 10 | FCUSTOMERCOSTAMOUNT | 客户承担金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FCUSTOMERCOSTRATE | 客户承担比例 | decimal(23,10) | 23 | ✓ |  |
| 12 | FUNFEESAMOUNT | 未关联费用申请金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FUNSUPPLIERARAMOUNT | 未关联供应商应收金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FUNCUSTOMERARAMOUNT | 未关联客户应收金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FTOTALFEESAMOUNT | 累计费用申请金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FTOTALSUPPLIERARAMOUNT | 累计供应商应收金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FTOTALCUSTOMERARAMOUNT | 累计客户应收金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FTOTALREIMBURSEAMOUNT | 累计报销金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONAPPLYENTRY_F.FID` → `T_SPM_PROMOTIONAPPLY.FID` （R_DRP_PROMOAPP_PROMOAPPE_F）

### 97. `T_SPM_PROMOTIONAPPLYENTRY_L` — T_SPM_PROMOTIONAPPLYENTRY_L(促销申请分录多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FENTRYID | 促销申请分录ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONAPPLYENTRY.FENTRYID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FVERIETY | 品名 | nvarchar(50) | 50 | ✓ |  |
| 5 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONAPPLYENTRY_L.FENTRYID` → `T_SPM_PROMOTIONAPPLYENTRY.FENTRYID` （R_DRP_PROMOAPPE_PROMOAPPEL）

### 98. `T_SPM_PROMOTIONAPPLYMATENTRY` — T_SPM_PROMOTIONAPPLYMATENTRY（促销商品明细信息表）

- 字段 **16** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 促销申请单ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONAPPLY.FID |
| 2 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMATERIALID | 物料 | int | - | ✓ |  |
| 5 | FASSISTPROPERTYID | 辅助属性 | int | - | ✓ |  |
| 6 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 7 | FUNITID | 计量单位 | int | - | ✓ |  |
| 8 | FBASEPLANSALEQTY | 预计销售基本数量 | decimal(23,10) | 23 | ✓ |  |
| 9 | FPLANSALEQTY | 预计销售量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FPLANSALEAMOUNT | 预计销售金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FLIMITSALEQTY | 促销限量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FBASELIMITSALEQTY | 促销基本限量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FACTUALSALEQTY | 实际销售数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FBASEACTUALSALEQTY | 实际销售基本数量 | decimal(23,10) | 23 | ✓ |  |
| 15 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 16 | FMATMASTERID | 物料分配内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONAPPLYMATENTRY.FID` → `T_SPM_PROMOTIONAPPLY.FID` （R_SPM_PROMOTIONAPPLY_MAT）

### 99. `T_SPM_PROMOTIONAPPLYORG_L` — T_SPM_PROMOTIONAPPLYORG_L（促销申请组织范围多语言）

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 3 | FENTRYORGID | 促销申请组织范围ID | int | - | ✓ | FK→T_SPM_PROMOTIONAPPLYORG.FENTRYORGID |
| 4 | FDUTYDES | 促销职责 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONAPPLYORG_L.FENTRYORGID` → `T_SPM_PROMOTIONAPPLYORG.FENTRYORGID` （R_SPM_PROMOTIONAPPLYORG_L）

### 100. `T_SPM_PROMOTIONAPPLYPMATENTRY` — T_SPM_PROMOTIONAPPLYPMATENTRY(促销赠品信息表)

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 2 | FID | 促销申请单ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONAPPLY.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMATERIALID | 物料 | int | - | ✓ |  |
| 5 | FASSISTPROPERTYID | 辅助属性 | int | - | ✓ |  |
| 6 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 7 | FBASEPRESENTQTY | 赠送基本数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FUNITID | 计量单位 | int | - | ✓ |  |
| 9 | FPRESENTQTY | 赠送数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FBASELIMITPRESENTQTY | 促销基本限量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FLIMITPRESENTQTY | 促销限量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCOSTPRICE | 成本价 | decimal(23,10) | 23 | ✓ |  |
| 13 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 14 | FMATMASTERID | 物料分配内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONAPPLYPMATENTRY.FID` → `T_SPM_PROMOTIONAPPLY.FID` （Reference_67）

### 101. `T_SPM_PROMOTIONAPPLY_L` — T_SPM_PROMOTIONAPPLY_L(促销申请多语言)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 促销申请ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONAPPLY.FID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FNAME | 促销主题 | nvarchar(100) | 100 | ✓ |  |
| 5 | FPROMOTIONTARGET | 促销目标 | nvarchar(255) | 255 | ✓ |  |
| 6 | FTYPERANGE | 促销品种范围 | nvarchar(255) | 255 | ✓ |  |
| 7 | FCUSTRANGE | 促销客户范围 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONAPPLY_L.FID` → `T_SPM_PROMOTIONAPPLY.FID` （R_DRP_PROMOTAPP_PROMOAPPL）

### 102. `T_SPM_PROMOTIONAPPRAISEENTRY` — T_SPM_PROMOTIONAPPRAISEENTRY（促销结案报告分录）

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 结案报告ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONAPPRAISE.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FPARTAKEORGID | 参与促销组织 | int | - | ✓ |  |
| 5 | FDeptId | 部门 | int | - | ✓ |  |
| 6 | FEXPECTSALEINCOME | 预计销售收入 | decimal(23,10) | 23 | ✓ |  |
| 7 | FEXPECTAMOUNT | 预计费用 | decimal(23,10) | 23 | ✓ |  |
| 8 | FACTUALSALEINCOME | 实际销售收入 | decimal(23,10) | 23 | ✓ |  |
| 9 | FACTUALAMOUNT | 实际费用 | decimal(23,10) | 23 | ✓ |  |
| 10 | FACHIVERATEENTRY | 目标达成率% | decimal(23,10) | 23 | ✓ |  |
| 11 | FEFFECTENTRY | 促销效果 | char(1) | 1 | ✓ |  |
| 12 | FENTRYAPPLYID | 促销申请ID | int | - | ✓ |  |
| 13 | FTOTALARAMOUNT | 累计收款金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FTOTALAPAMOUNT | 累计付款金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONAPPRAISEENTRY.FID` → `T_SPM_PROMOTIONAPPRAISE.FID` （R_SPM_APPRAISE_ENTRY）

### 103. `T_SPM_PROMOTIONAPPRAISE_L` — T_SPM_PROMOTIONAPPRAISE_L（促销结案报告多语言）

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 3 | FID | 促销结案报告ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONAPPRAISE.FID |
| 4 | FPROMOTIONPOLICYID | 促销政策 | nvarchar(255) | 255 | ✓ |  |
| 5 | FIMPROVEMENT | 促销改进建议 | nvarchar(255) | 255 | ✓ |  |
| 6 | FPROMOTIONEFFECTRPT | 促销效果评估 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONAPPRAISE_L.FID` → `T_SPM_PROMOTIONAPPRAISE.FID` （R_SPM_PROMOTIONAPPRAISE_L）

### 104. `T_SPM_PROMOTIONCOUNTENTRY` — T_SPM_PROMOTIONCOUNTENTRY(促销政策促销累计统计分录表)

- 字段 **23** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 2 | FID | 主表ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONCOUNT.FID |
| 3 | FSEQ | 分录序号 | int | - | ✓ |  |
| 4 | FPOLICYENTRYID | 促销政策分录ID | int | - | ✓ |  |
| 5 | FGROUPNUMBER | 组号 | int | - | ✓ |  |
| 6 | FMATERIALGROUPID | 物料分组 | int | - | ✓ |  |
| 7 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 8 | FMATMASTERID | 物料分配内码 | int | - | ✓ |  |
| 9 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 10 | FUNITID | 计量单位 | int | - | ✓ |  |
| 11 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 12 | FBASEINITQTY | 初始累计基本数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FINITQTY | 初始累计数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FINITAMOUNT | 初始累计金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FBASESPMCOUNTQTY | 促销累计基本数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FSPMCOUNTQTY | 促销累计数量 | decimal(23,10) | 23 | ✓ |  |
| 17 | FSPMCOUNTAMOUNT | 促销累计金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FBASEPRESENTCOUNTQTY | 赠品累计赠送基本数量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FPRESENTCOUNTQTY | 赠品累计赠送数量 | decimal(23,10) | 23 | ✓ |  |
| 20 | FPRESENTCOUNT | 赠品 | varchar(20) | 20 | ✓ |  |
| 21 | FQTY | 促销累计总数量 | decimal(23,10) | 23 | ✓ |  |
| 22 | FBASEQTY | 促销累计基本总数量 | decimal(23,10) | 23 | ✓ |  |
| 23 | FAMOUNT | 促销累计总金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONCOUNTENTRY.FID` → `T_SPM_PROMOTIONCOUNT.FID` （Reference_102）

### 105. `T_SPM_PROMOTIONCOUNTGROUP` — T_SPM_PROMOTIONCOUNTGROUP(促销政策促销累计分组统计分录表)

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 2 | FID | 主表ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONCOUNT.FID |
| 3 | FGROUPQTY | 促销累计分组总数量(含初始) | decimal(23,10) | 23 | ✓ |  |
| 4 | FBASEGROUPQTY | 促销累计分组基本总数量(含初始) | decimal(23,10) | 23 | ✓ |  |
| 5 | FGROUPAMOUNT | 促销累计分组总金额(含初始) | decimal(23,10) | 23 | ✓ |  |
| 6 | FGROUPSPMCOUNTQTY | 促销累计分组数量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FBASEGROUPSPMCOUNTQTY | 促销累计分组基本数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FGROUPSPMCOUNTAMOUNT | 促销累计分组金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FGROUPNUMBER | 组号 | int | - | ✓ |  |
| 10 | FGROUPPRESENTQTY | 促销累计分组赠品数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FBASEGROUPPRESENTQTY | 促销累计分组赠品基本单位数量 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONCOUNTGROUP.FID` → `T_SPM_PROMOTIONCOUNT.FID` （Reference_103）

### 106. `T_SPM_PROMOTIONCUSTOMER` — T_SPM_PROMOTIONCUSTOMER(促销客户范围)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码ID | int | - | ✓ | PK |
| 2 | FID | 单据ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONPOLICY.FID |
| 3 | FSEQ | 分录序号 | int | - | ✓ |  |
| 4 | FCUSTOMERID | 客户 | int | - | ✓ |  |
| 5 | FMASTERID | 客户内码ＩＤ | int | - | ✓ |  |
| 6 | FCUSTOMERTYPEID | 客户分类 | varchar(36) | 36 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONCUSTOMER.FID` → `T_SPM_PROMOTIONPOLICY.FID` （R_DRP_PROMOPOLICY_CUST）

### 107. `T_SPM_PROMOTIONMODEENTRY_L` — T_SPM_PROMOTIONMODEENTRY_L(促销模式分录多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键ID | int | - | ✓ |  |
| 2 | FENTRYID | 分录内码ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONMODEENTRY.FENTRYID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FPROPERTYNAME | 属性名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONMODEENTRY_L.FENTRYID` → `T_SPM_PROMOTIONMODEENTRY.FENTRYID` （R_DRP_PROMOMODEENTRY_L）

### 108. `T_SPM_PROMOTIONMODE_L` — T_SPM_PROMOTIONMODE_L(促销模式多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键ID | int | - | ✓ |  |
| 2 | FPROMOTIONMODEID | 促销模式ID | int | - | ✓ | FK→T_SPM_PROMOTIONMODE.FPROMOTIONMODEID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONMODE_L.FPROMOTIONMODEID` → `T_SPM_PROMOTIONMODE.FPROMOTIONMODEID` （R_DRP_PROMOTIONMODE_L）

### 109. `T_SPM_PROMOTIONPOLICYENTRY` — T_SPM_PROMOTIONPOLICYENTRY(促销政策分录)

- 字段 **28** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分销内码ID | int | - | ✓ | PK |
| 2 | FID | 单据ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONPOLICY.FID |
| 3 | FSEQ | 分录序号 | int | - | ✓ |  |
| 4 | FCOMPOUNDMODE | 组合方式 | varchar(20) | 20 | ✓ |  |
| 5 | FGROUPNUMBER | 组号 | int | - | ✓ |  |
| 6 | FUNITID | 计量单位 | int | - | ✓ |  |
| 7 | FPRESENTTYPE | 赠品 | varchar(20) | 20 | ✓ |  |
| 8 | FPURCHASEQTY | 购买数量 | decimal(23,10) | 23 | ✓ |  |
| 9 | FPURCHASEAMOUNT | 购买金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FENTRYPRESENTQTY | 赠送数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FPROMOTIONPRICE | 促销价格 | decimal(23,10) | 23 | ✓ |  |
| 12 | FDISCOUNTTYPE | 折扣方式 | varchar(20) | 20 | ✓ |  |
| 13 | FDISCOUNTRATE | 折扣率 | decimal(23,10) | 23 | ✓ |  |
| 14 | FDISCOUNTAMOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 16 | FBASEPURCHASEQTY | 购买基本计量单位数量 | decimal(23,10) | 23 | ✓ |  |
| 17 | FBASEPRESENTQTY | 赠送基本计量单位数量 | decimal(23,10) | 23 | ✓ |  |
| 18 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 19 | FMATERIALGROUPID | 物料分类 | int | - | ✓ |  |
| 20 | FMATERIALID | 物料 | int | - | ✓ |  |
| 21 | FMASTERID | 物料内码ID | int | - | ✓ |  |
| 22 | FASSISTPROPERTYID | 辅助属性 | int | - | ✓ |  |
| 23 | FBILLDISCOUNTRATE | 整单折扣率 | decimal(23,10) | 23 | ✓ |  |
| 24 | FBILLDISCOUNTAMOUNT | 整单折扣额 | decimal(23,10) | 23 | ✓ |  |
| 25 | FPRESENTCYCLEQTY | 赠品赠送基数 | decimal(23,10) | 23 | ✓ |  |
| 26 | FENTRYPRESENTLIMITQTY | 品种数量 | int | - | ✓ |  |
| 27 | FENTRYPRESENTLIMIT | 赠送品种数量限制 | varchar(20) | 20 | ✓ |  |
| 28 | FPRESENTCYCLETYPE | 赠送依据 | varchar(20) | 20 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONPOLICYENTRY.FID` → `T_SPM_PROMOTIONPOLICY.FID` （R_DRP_PROMOPOLICY_ENTRY）

### 110. `T_SPM_PROMOTIONPOLICYEXENTRY` — T_SPM_PROMOTIONPOLICYEXENTRY(促销政策例外分录表)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键ID | int | - | ✓ | PK |
| 2 | FID | 促销政策ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONPOLICY.FID |
| 3 | FSEQ | 行号 | int | - | ✓ |  |
| 4 | FMATERIALGROUPID | 物料组ID | int | - | ✓ |  |
| 5 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 6 | FMATMASTERID | 物料分配内码ID | int | - | ✓ |  |
| 7 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 8 | FUNITID | 计量单位 | int | - | ✓ |  |
| 9 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONPOLICYEXENTRY.FID` → `T_SPM_PROMOTIONPOLICY.FID` （Reference_98）

### 111. `T_SPM_PROMOTIONPRAISECUST` — T_SPM_PROMOTIONPRAISECUST(促销结案报告客户范围表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 促销结案ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONAPPRAISE.FID |
| 2 | FENTRYID | 分录内码 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FCUSTOMERID | 客户 | int | - | ✓ |  |
| 5 | FCUSTOMERTYPEID | 客户类别 | varchar(36) | 36 | ✓ |  |
| 6 | FCUSTMASTERID | 客户分配内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONPRAISECUST.FID` → `T_SPM_PROMOTIONAPPRAISE.FID` （Reference_71）

### 112. `T_SPM_PROMOTIONPRAISEMATENTRY` — T_SPM_PROMOTIONPRAISEMATENTRY（促销结案商品明细信息表）

- 字段 **16** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 促销结案单ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONAPPRAISE.FID |
| 2 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMATERIALID | 物料 | int | - | ✓ |  |
| 5 | FASSISTPROPERTYID | 辅助属性 | int | - | ✓ |  |
| 6 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 7 | FUNITID | 计量单位 | int | - | ✓ |  |
| 8 | FBASEPLANSALEQTY | 预计销售基本数量 | decimal(23,10) | 23 | ✓ |  |
| 9 | FPLANSALEQTY | 预计销售量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FPLANSALEAMOUNT | 预计销售金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FLIMITSALEQTY | 促销限量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FBASELIMITSALEQTY | 促销基本限量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FACTUALSALEQTY | 实际销售数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FBASEACTUALSALEQTY | 实际销售基本数量 | decimal(23,10) | 23 | ✓ |  |
| 15 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 16 | FMATMASTERID | 物料分配内码 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONPRAISEMATENTRY.FID` → `T_SPM_PROMOTIONAPPRAISE.FID` （Reference_68）

### 113. `T_SPM_PROMOTIONPRAISEPMENTRY` — T_SPM_PROMOTIONPRAISEPMENTRY(促销结案赠品信息表)

- 字段 **16** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 2 | FID | 促销结案单ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONAPPRAISE.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMATERIALID | 物料 | int | - | ✓ |  |
| 5 | FASSISTPROPERTYID | 辅助属性 | int | - | ✓ |  |
| 6 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 7 | FBASEPRESENTQTY | 赠送基本数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FUNITID | 计量单位 | int | - | ✓ |  |
| 9 | FPRESENTQTY | 赠送数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FBASELIMITPRESENTQTY | 促销基本限量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FLIMITPRESENTQTY | 促销限量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FCOSTPRICE | 成本价 | decimal(23,10) | 23 | ✓ |  |
| 13 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 14 | FMATMASTERID | 物料分配内码 | int | - | ✓ |  |
| 15 | FACTUALPRESENTQTY | 实际赠送数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FBASEACTUALPRESENTQTY | 实际基本赠送数量 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONPRAISEPMENTRY.FID` → `T_SPM_PROMOTIONAPPRAISE.FID` （Reference_69）

### 114. `T_SPM_PROMOTIONPRAISE_ORG` — T_SPM_PROMOTIONPRAISE_ORG(促销结案报告组织范围表)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 单据FID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONAPPRAISE.FID |
| 2 | FEntryID | 分录内码 | int | - | ✓ |  |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FPROMOTIONORGID | 参与促销组织 | int | - | ✓ |  |
| 5 | FEXPECTACHIVEMENT | 预计销售收入 | decimal(23,10) | 23 | ✓ |  |
| 6 | FPROMOTIONSTARTDATE | 促销开始日期 | datetime | - |  |  |
| 7 | FPROMOTIONENDDATE | 促销结束日期 | datetime | - |  |  |
| 8 | FEXPECTSALEAMOUNT | 预计销售额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FACTUALSALEAMOUNT | 实际销售额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONPRAISE_ORG.FID` → `T_SPM_PROMOTIONAPPRAISE.FID` （Reference_70）

### 115. `T_SPM_PROMOTIONPROJECTGROUP_L` — T_SPM_PROMOTIONPROJECTGROUP_L(促销费用项目分类多语言（废弃）)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 促销费用项目分组ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONPROJECTGROUP.FID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONPROJECTGROUP_L.FID` → `T_SPM_PROMOTIONPROJECTGROUP.FID` （R_DRP_PPG_PPGL）

### 116. `T_SPM_PROMOTIONPROJECT_L` — T_SPM_PROMOTIONPROJECT_L(促销费用项目多语言（废弃）)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FPROMOTIONPROJECTID | 促销费用项目ID | int | - | ✓ | FK→T_SPM_PROMOTIONPROJECT.FPROMOTIONPROJECTID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONPROJECT_L.FPROMOTIONPROJECTID` → `T_SPM_PROMOTIONPROJECT.FPROMOTIONPROJECTID` （Reference_14）

### 117. `T_SPM_PROMOTIONSALEORG` — T_SPM_PROMOTIONSALEORG(促销组织范围)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录内码ID | int | - | ✓ | PK |
| 2 | FID | 单据ID | int | - | ✓ | PK; FK→T_SPM_PROMOTIONPOLICY.FID |
| 3 | FSEQ | 分录序号 | int | - | ✓ |  |
| 4 | FSALEORGID | 销售组织 | int | - | ✓ |  |
| 5 | FSTARTTIME | 开始时间 | datetime | - |  |  |
| 6 | FENDTIME | 结束时间 | datetime | - |  |  |
| 7 | FINITSTARTTIME | 初始累计开始时间 | datetime | - |  |  |
| 8 | FINITENDTIME | 初始累计结束时间 | datetime | - |  |  |
| 9 | FISGIVEUP | 是否补赠 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONSALEORG.FID` → `T_SPM_PROMOTIONPOLICY.FID` （R_DRP_PROMOPOLICY_SALEORG）

### 118. `T_SPM_PROMOTIONTYPE_L` — T_SPM_PROMOTIONTYPE_L(促销类型多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键ID | int | - | ✓ |  |
| 2 | FPROMOTIONTYPEID | 促销类型ID | int | - | ✓ | FK→T_SPM_PROMOTIONTYPE.FPROMOTIONTYPEID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONTYPE_L.FPROMOTIONTYPEID` → `T_SPM_PROMOTIONTYPE.FPROMOTIONTYPEID` （R_DRP_PROMOTIONTYPE_L）

### 119. `T_SPM_PROMOTIONWAY_L` — T_SPM_PROMOTIONWAY_L(促销方式多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键ID | int | - | ✓ |  |
| 2 | FPROMOTIONWAYID | 促销方式主键ID | int | - | ✓ | FK→T_SPM_PROMOTIONWAY.FPROMOTIONWAYID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 5 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SPM_PROMOTIONWAY_L.FPROMOTIONWAYID` → `T_SPM_PROMOTIONWAY.FPROMOTIONWAYID` （R_DRP_PROMOTIONWAY_L）

### 120. `T_DRP_AUTOSYNSETTING` — T_DRP_AUTOSYNSETTING(自动同步设置)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FISAUTOSYNENABLE | 是否启用自动同步 | char(1) | 1 | ✓ |  |
| 3 | FSYNSTARTTIME | 开始日期 | datetime | - |  |  |
| 4 | FSYNINTERVALUNIT | 间隔单位 | char(1) | 1 | ✓ |  |
| 5 | FSYNINTERVAL | 执行间隔 | int | - | ✓ |  |
| 6 | FLASTSYNTIME | 上次同步时间 | datetime | - |  |  |
| 7 | FCALLFORMID | 调用界面主键 | nvarchar(50) | 50 | ✓ |  |

### 121. `T_DRP_CALORDERLOG` — T_DRP_CALORDERLOG(需求计算日志)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLOGID | 日志ID | varchar(36) | 36 | ✓ |  |
| 2 | FCHANNELID | 渠道ID | int | - | ✓ |  |
| 3 | FUSERID | 用户 | int | - | ✓ |  |
| 4 | FCALDATE | 计算日期 | datetime | - |  |  |
| 5 | FMATERIALNUMBERFROM | 物料从 | nvarchar(80) | 80 | ✓ |  |
| 6 | FMATERIALNUMBERTO | 物料至 | nvarchar(80) | 80 | ✓ |  |
| 7 | FDELIVERYDATEFROM | 交货日期从 | datetime | - |  |  |
| 8 | FDELIVERYDATETO | 交货日期至 | datetime | - |  |  |
| 9 | FRELEASEDATE | 下达日期 | datetime | - |  |  |
| 10 | FTYPE | 类型 | char(1) | 1 | ✓ |  |
| 11 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 12 | FMATERIALIDFROM | 物料ID从 | int | - | ✓ |  |
| 13 | FMATERIALIDTO | 物料ID至 | int | - | ✓ |  |
| 14 | FORGID | 组织 | int | - | ✓ |  |
| 15 | FTARGETFORMID | 目标单据名称 | varchar(36) | 36 | ✓ |  |
| 16 | FTARGETBILLTYPEID | 目标单据类型 | varchar(36) | 36 | ✓ |  |
| 17 | FCHANNELORGID | 渠道组织 | int | - | ✓ |  |
| 18 | FCALCULATEPLANID | 计算方案ID | int | - | ✓ |  |
| 19 | FCALTYPE | 计算类型 | int | - | ✓ |  |

### 122. `T_DRP_CALORDERLOGDETAIL` — T_DRP_CALORDERLOGDETAIL(分销订货平台计算日志表)

- 字段 **34** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FCALLOGID | 日志ID | varchar(36) | 36 | ✓ |  |
| 3 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 4 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 5 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 6 | FUNITID | 单位 | int | - | ✓ |  |
| 7 | FPLANID | 默认要补货方案 | int | - | ✓ |  |
| 8 | FBASEREQORDER | 基本单位销售订单需求数量 | decimal(23,10) | 23 | ✓ |  |
| 9 | FBASEREQNEED | 基本单位要货申请单需求数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FBASEREQDISTRIBUTE | 基本单位配送单需求数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FBASEREQREORDER | 基本单位补货单需求数量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FBASEINTRANSNEED | 基本单位要货申请单在途数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FBASEINTRANSPURCHASE | 基本单位采购申请在途数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FBASEINTRANSDISTRIBUTE | 基本单位配送单在途数量 | decimal(23,10) | 23 | ✓ |  |
| 15 | FBASEINTRANSREORDER | 基本单位补货单在途数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FBASESAFEQTY | 基本单位安全库存 | decimal(23,10) | 23 | ✓ |  |
| 17 | FBASESTOCKQTY | 基本单位现有库存 | decimal(23,10) | 23 | ✓ |  |
| 18 | FBASEBATCHQTY | 基本单位要补货批量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FBASEMINORDERQTY | 基本单位最小要补货批量 | decimal(23,10) | 23 | ✓ |  |
| 20 | FBASEMAXSTOCK | 基本单位最大库存 | decimal(23,10) | 23 | ✓ |  |
| 21 | FBASEMINSTOCK | 基本单位最小库存 | decimal(23,10) | 23 | ✓ |  |
| 22 | FBASEREORDERPOINT | 基本单位再订货点 | decimal(23,10) | 23 | ✓ |  |
| 23 | FREORDERINTERVALTIME | 要补货周期(天数) | int | - | ✓ |  |
| 24 | FREORDERLEADDAYS | 运输提前期(天数) | int | - | ✓ |  |
| 25 | FBASEAVGDAYORDERQTY | 基本单位平均日销量 | decimal(23,10) | 23 | ✓ |  |
| 26 | FSOURCETYPE | 数据来源类型 | varchar(36) | 36 | ✓ |  |
| 27 | FSOURCEID | 数据单据ID | int | - | ✓ |  |
| 28 | FSOURCEVARID | 数据单据ID(字符型的) | varchar(36) | 36 | ✓ |  |
| 29 | FSOURCEENTRYID | 数据分录ID | int | - | ✓ |  |
| 30 | FFACTORUNIQUE | 对应的元素唯一标识 | varchar(30) | 30 | ✓ |  |
| 31 | FBASEREFINQNEED | 基本单位要货申请单已处理数量 | decimal(23,10) | 23 | ✓ |  |
| 32 | FUNITCONVERTRATE | 单位换算率 | decimal(23,10) | 23 | ✓ |  |
| 33 | FCHANNELID | 渠道 | int | - | ✓ |  |
| 34 | FLOGBATCH | 日志批次 | int | - | ✓ |  |

### 123. `T_DRP_CALORDERLOGDETAIL_RO` — T_DRP_CALORDERLOGDETAIL_RO(分销订货平台计算日志表补货专用)

- 字段 **34** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FCALLOGID | 日志ID | varchar(36) | 36 | ✓ |  |
| 3 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 4 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 5 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 6 | FUNITID | 单位 | int | - | ✓ |  |
| 7 | FPLANID | 默认要补货方案 | int | - | ✓ |  |
| 8 | FBASEREQORDER | 基本单位销售订单需求数量 | decimal(23,10) | 23 | ✓ |  |
| 9 | FBASEREQNEED | 基本单位要货申请单需求数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FBASEREQDISTRIBUTE | 基本单位配送单需求数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FBASEREQREORDER | 基本单位补货单需求数量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FBASEINTRANSNEED | 基本单位要货申请单在途数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FBASEINTRANSPURCHASE | 基本单位采购申请在途数量 | decimal(23,10) | 23 | ✓ |  |
| 14 | FBASEINTRANSDISTRIBUTE | 基本单位配送单在途数量 | decimal(23,10) | 23 | ✓ |  |
| 15 | FBASEINTRANSREORDER | 基本单位补货单在途数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FBASESAFEQTY | 基本单位安全库存 | decimal(23,10) | 23 | ✓ |  |
| 17 | FBASESTOCKQTY | 基本单位现有库存 | decimal(23,10) | 23 | ✓ |  |
| 18 | FBASEBATCHQTY | 基本单位要补货批量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FBASEMINORDERQTY | 基本单位最小要补货批量 | decimal(23,10) | 23 | ✓ |  |
| 20 | FBASEMAXSTOCK | 基本单位最大库存 | decimal(23,10) | 23 | ✓ |  |
| 21 | FBASEMINSTOCK | 基本单位最小库存 | decimal(23,10) | 23 | ✓ |  |
| 22 | FBASEREORDERPOINT | 基本单位再订货点 | decimal(23,10) | 23 | ✓ |  |
| 23 | FREORDERINTERVALTIME | 要补货周期(天数) | int | - | ✓ |  |
| 24 | FREORDERLEADDAYS | 运输提前期(天数) | int | - | ✓ |  |
| 25 | FBASEAVGDAYORDERQTY | 基本单位平均日销量 | decimal(23,10) | 23 | ✓ |  |
| 26 | FSOURCETYPE | 数据来源类型 | varchar(36) | 36 | ✓ |  |
| 27 | FSOURCEID | 数据单据ID | int | - | ✓ |  |
| 28 | FSOURCEVARID | 数据单据ID(字符型的) | varchar(36) | 36 | ✓ |  |
| 29 | FSOURCEENTRYID | 数据分录ID | int | - | ✓ |  |
| 30 | FFACTORUNIQUE | 对应的元素唯一标识 | varchar(30) | 30 | ✓ |  |
| 31 | FBASEREFINQNEED | 基本单位要货申请单已处理数量 | decimal(23,10) | 23 | ✓ |  |
| 32 | FUNITCONVERTRATE | 单位换算率 | decimal(23,10) | 23 | ✓ |  |
| 33 | FCHANNELID | 渠道 | int | - | ✓ |  |
| 34 | FLOGBATCH | 日志批次 | int | - | ✓ |  |

### 124. `T_DRP_CLOUDDATAMAP` — T_DRP_CLOUDDATAMAP(数据映射)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FTABLENAME | 数据表对象名称 | varchar(50) | 50 | ✓ |  |
| 3 | FPARENTTABLENAME | 父表名称 | varchar(50) | 50 | ✓ |  |
| 4 | FPARENTPKID | 主表主键ID | varchar(50) | 50 | ✓ |  |
| 5 | FLOCALPKID | 本地数据主键ID | varchar(50) | 50 | ✓ |  |
| 6 | FREMOTEPKID | 远程数据主键ID | varchar(50) | 50 | ✓ |  |
| 7 | FREMOTENUMBER | 远程数据编码 | varchar(50) | 50 | ✓ |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |

### 125. `T_DRP_DATASYNLOG` — T_DRP_DATASYNLOG(数据同步日志)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FSYNEXECUTETIME | 同步执行时间 | datetime | - |  |  |
| 3 | FSYNOBJECTID | 同步对象标示 | nvarchar(80) | 80 | ✓ |  |
| 4 | FSYNOBJECT | 同步对象 | nvarchar(50) | 50 | ✓ |  |
| 5 | FISAUTOSYN | 是否自动同步 | char(1) | 1 | ✓ |  |
| 6 | FSYNTOTALQTY | 需同步数量 | int | - | ✓ |  |
| 7 | FSYNSUCCESSQTY | 成功同步数量 | int | - | ✓ |  |
| 8 | FSYNFALSEMESSAGE | 同步失败原因 | nvarchar(2000) | 2000 |  |  |
| 9 | FSYNFALSEDATA | 同步失败数据 | nvarchar(2000) | 2000 |  |  |

### 126. `T_DRP_DISTRIBUTIONENTRY_LK` — T_DRP_DISTRIBUTIONENTRY_LK(配送单明细关联表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLINKID | 关联ID(主键) | int | - | ✓ |  |
| 2 | FENTRYID | 当前分录ID | int | - | ✓ | PK |
| 3 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 4 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 5 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 6 | FSTABLEID | 来源表ID | int | - | ✓ |  |
| 7 | FSTABLENAME | 源单表名 | varchar(36) | 36 | ✓ |  |
| 8 | FSBILLID | 源单单据内码 | varchar(36) | 36 | ✓ |  |
| 9 | FSID | 源单单据行内码 | varchar(36) | 36 | ✓ |  |
| 10 | FBASEUNITQTY | 控制字段 | decimal(23,10) | 23 | ✓ |  |
| 11 | FBASEUNITQTYOLD | 控制字段旧值 | decimal(23,10) | 23 | ✓ |  |

### 127. `T_DRP_INSTANCE` — T_DRP_INSTANCE(业务流程实例表-同步数据)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FInstanceId | 流程实例内码 | varchar(36) | 36 | ✓ |  |
| 2 | FFlowId | 流程内码 | varchar(36) | 36 | ✓ |  |
| 3 | FSourceId | 来源实例内码 | varchar(36) | 36 | ✓ |  |
| 4 | FMasterId | 全程实例内码 | varchar(36) | 36 | ✓ |  |
| 5 | FStatus | 实例状态 | char(1) | 1 | ✓ |  |
| 6 | FFirstFormId | 发起单据 | varchar(36) | 36 | ✓ |  |
| 7 | FFirstBillId | 发起单据内码 | int | - | ✓ |  |
| 8 | FFirstBillNo | 发起单据编号 | nvarchar(80) | 80 | ✓ |  |
| 9 | FStartTime | 实例创建时间 | datetime | - |  |  |
| 10 | FLocalFirstBillId | 发起单据内码（本地） | int | - | ✓ |  |

### 128. `T_DRP_INSTANCEENTRY` — T_DRP_INSTANCEENTRY(业务流程实例从表-同步数据)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FRouteId | 路线内码 | varchar(36) | 36 | ✓ |  |
| 2 | FInstanceId | 流程实例内码 | varchar(36) | 36 | ✓ |  |
| 3 | FLineId | 流程图路线 | int | - | ✓ |  |
| 4 | FSTableName | 来源单据表格Id | varchar(30) | 30 | ✓ |  |
| 5 | FSId | 来源单据内码 | int | - | ✓ |  |
| 6 | FTTableName | 目标单据表格Id | varchar(30) | 30 | ✓ |  |
| 7 | FTId | 目标单据内码 | int | - | ✓ |  |
| 8 | FFirstNode | 流程首节点 | char(1) | 1 | ✓ |  |
| 9 | FCreateTime | 发生时间 | datetime | - |  |  |
| 10 | FLocalSID | 来源单据内码(本地) | int | - | ✓ |  |
| 11 | FLocalTID | 目标单据内码(本地) | int | - | ✓ |  |

### 129. `T_DRP_InventoryEntry` — T_DRP_InventoryEntry(即时库存分录)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录主键 | varchar(36) | 36 | ✓ |  |
| 2 | FID | FID | varchar(36) | 36 | ✓ | PK |
| 3 | FMATERIALID | 物料编码 | bigint | - | ✓ |  |
| 4 | FAUXPROPID | 辅助属性 | bigint | - | ✓ |  |
| 5 | FSTOCKLOCID | 仓位 | bigint | - | ✓ |  |

### 130. `T_DRP_NEEDAPPDISCDETAIL` — T_DRP_NEEDAPPDISCDETAIL(要货申请单折扣明细表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 销售订单分录ID | int | - | ✓ | PK |
| 2 | FDETAILID | 主键ID | int | - | ✓ |  |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FDISCOUNTRATE | 折扣率 | decimal(19,6) | 19 | ✓ |  |
| 5 | FDISCOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FENDAMOUNT | 折后含税金额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FDISCOUNTTYPE | 折扣类型 | varchar(20) | 20 | ✓ |  |
| 8 | FCOMPUTEMODE | 计算方式 | varchar(20) | 20 | ✓ |  |
| 9 | FDESCRIPTION | 折扣描述 | nvarchar(255) | 255 | ✓ |  |
| 10 | FDISCOUNTENTRYID | 对应折扣表的项目ID | int | - | ✓ |  |

### 131. `T_DRP_NEEDAPPENTRY_LK` — T_DRP_NEEDAPPENTRY_LK(要货申请单明细关联表)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLINKID | 关联ID(主键) | int | - | ✓ |  |
| 2 | FENTRYID | 当前分录ID | int | - | ✓ | PK |
| 3 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 4 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 5 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 6 | FSTABLEID | 来源表ID | int | - | ✓ |  |
| 7 | FSTABLENAME | 源单表名 | varchar(36) | 36 | ✓ |  |
| 8 | FSBILLID | 源单单据内码 | varchar(36) | 36 | ✓ |  |
| 9 | FSID | 源单单据行内码 | varchar(36) | 36 | ✓ |  |
| 10 | FBASEUNITQTY | 控制字段 | decimal(23,10) | 23 | ✓ |  |
| 11 | FBASEUNITQTYOLD | 控制字段旧值 | decimal(23,10) | 23 | ✓ |  |

### 132. `T_DRP_NEEDPROCESSPLATFORM` — T_DRP_NEEDPROCESSPLATFORM(要货处理平台)

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FBILLNO | 单据编号 | varchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 4 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 5 | FREQCHANNELID | 要货渠道 | int | - | ✓ |  |
| 6 | FSUPPLYORGID | 供货组织 | int | - | ✓ |  |
| 7 | FSUPPLYCHANNELID | 供货渠道 | int | - | ✓ |  |
| 8 | FDELIVERYDATE | 交货日期 | datetime | - |  |  |
| 9 | FREQDATE | 要货日期 | datetime | - |  |  |
| 10 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 11 | FUNITID | 单位 | int | - | ✓ |  |
| 12 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 13 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 14 | FREQQTY | 申请数量 | decimal(23,10) | 23 | ✓ |  |
| 15 | FBASEREQQTY | 基本单位申请数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FAPPROVEDQTY | 批准数量 | decimal(23,10) | 23 | ✓ |  |
| 17 | FBASEAPPROVEDQTY | 基本单位批准数量 | decimal(23,10) | 23 | ✓ |  |
| 18 | FBILLID | 单据ID | int | - | ✓ |  |
| 19 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 20 | FBILLFLAG | 单据标识 | int | - | ✓ |  |
| 21 | FSUPPLYMODELID | 补货模式 | int | - | ✓ |  |
| 22 | FMRPCLOSESTATUS | 业务关闭状态 | char(1) | 1 | ✓ |  |
| 23 | FHANDLESTATUS | 处理状态 | char(1) | 1 | ✓ |  |
| 24 | FCLOSESTATUS | 关闭状态 | char(1) | 1 | ✓ |  |

### 133. `T_DRP_ORDERCENTER` — T_DRP_ORDERCENTER(分销订货平台)

- 字段 **50** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 4 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 5 | FREQQTY | 需求数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FSAFEQTY | 安全库存 | decimal(23,10) | 23 | ✓ |  |
| 7 | FINTRANSQTY | 在途数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FUNITID | 单位 | decimal(23,10) | 23 | ✓ |  |
| 9 | FSTOCKQTY | 库存数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FNETREQQTY | 净需求 | decimal(23,10) | 23 | ✓ |  |
| 11 | FBATCHQTY | 订货批量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FSUGGESTQTY | 建议订货量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FSOURCETYPE | 供货类型 | varchar(36) | 36 | ✓ |  |
| 14 | FSOURCESUPPLIERID | 供货单位 | int | - | ✓ |  |
| 15 | FCHANNELID | 渠道 | int | - | ✓ |  |
| 16 | FUSERID | 用户 | int | - | ✓ |  |
| 17 | FREQORGID | 需求组织 | int | - | ✓ |  |
| 18 | FSUPPLYORGID | 供货组织 | int | - | ✓ |  |
| 19 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 20 | FACTUALQTY | 实际订货量 | decimal(23,10) | 23 | ✓ |  |
| 21 | FMINORDERQTY | 最小订货量 | decimal(23,10) | 23 | ✓ |  |
| 22 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 23 | FBASEACTUALQTY | 基本单位实际订货量 | decimal(23,10) | 23 | ✓ |  |
| 24 | FREQCUSTID | 需货组织对应客户 | int | - | ✓ |  |
| 25 | FDELIVERYDATE | 交货日期(订单上的计划交货日期) | datetime | - |  |  |
| 26 | FREQDEPTID | 要货组织对应部门 | int | - | ✓ |  |
| 27 | FBASEMINORDERQTY | 基本单位最小订货量 | decimal(23,10) | 23 | ✓ |  |
| 28 | FBASEBATCHQTY | 基本单位订货批量 | decimal(23,10) | 23 | ✓ |  |
| 29 | FBASESAFEQTY | 基本单位安全库存 | decimal(23,10) | 23 | ✓ |  |
| 30 | FUNITCONVERTRATE | 单位换算率 | decimal(23,10) | 23 | ✓ |  |
| 31 | FBASEREQQTY | 基本单位需求数量 | decimal(23,10) | 23 | ✓ |  |
| 32 | FBASEINTRANSQTY | 基本单位在途数量 | decimal(23,10) | 23 | ✓ |  |
| 33 | FBASESTOCKQTY | 基本单位库存数量 | decimal(23,10) | 23 | ✓ |  |
| 34 | FBASENETREQQTY | 基本单位净需求 | decimal(23,10) | 23 | ✓ |  |
| 35 | FBASESUGGESTQTY | 基本单位建议订货量 | decimal(23,10) | 23 | ✓ |  |
| 36 | FCALLOGID | 对应计算日志的ID | varchar(36) | 36 | ✓ |  |
| 37 | FNEEDDELIVERYDATE | 要货日期 | datetime | - |  |  |
| 38 | FCALTYPE | 计算类型 | int | - | ✓ |  |
| 39 | FSUPPLYSTOCKORGID | 供货库存组织 | int | - | ✓ |  |
| 40 | FREQSTOCKORGID | 需求库存组织 | int | - | ✓ |  |
| 41 | FBASEUSEDREQQTY | 基本单位已占用需求数量 | decimal(23,10) | 23 | ✓ |  |
| 42 | FUSEDREQQTY | 已占用需求数量 | decimal(23,10) | 23 | ✓ |  |
| 43 | FBASEMAXSTOCK | 基本单位最大库存 | decimal(23,10) | 23 | ✓ |  |
| 44 | FMAXSTOCK | 最大库存 | decimal(23,10) | 23 | ✓ |  |
| 45 | FBASEREORDERPOINT | 基本单位再订货点 | decimal(23,10) | 23 | ✓ |  |
| 46 | FREORDERPOINT | 再订货点 | decimal(23,10) | 23 | ✓ |  |
| 47 | FREORDERINTERVALTIME | 要补货周期 | int | - | ✓ |  |
| 48 | FREORDERLEADDAYS | 运输提前期 | int | - | ✓ |  |
| 49 | FBASEAVGDAYORDERQTY | 基本单位平均日销量 | decimal(23,10) | 23 | ✓ |  |
| 50 | FAVGDAYORDERQTY | 平均日销量 | decimal(23,10) | 23 | ✓ |  |

### 134. `T_DRP_PARAMETER` — T_DRP_PARAMETER(云服务参数)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FSUBSYSTEMID | 子系统 | nvarchar(50) | 50 | ✓ |  |
| 3 | FKEY | 关键字 | varchar(50) | 50 | ✓ |  |
| 4 | FVALUE | 值 | varchar(500) | 500 | ✓ |  |

### 135. `T_RPM_CALCULATELOG` — T_RPM_CALCULATELOG(返利计算记录)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FBILLNO | 计算号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FRPPOLICYID | 返利政策ID | int | - | ✓ |  |
| 4 | FRPCUSTOMERID | 客户 | int | - | ✓ |  |
| 5 | FRPCUSTOMERTYPE | 客户分类 | int | - | ✓ |  |
| 6 | FRPSALEORGID | 返利计算组织 | int | - | ✓ |  |
| 7 | FRPCYCLEID | 返利周期ID | int | - | ✓ |  |
| 8 | FCALCDATE | 计算日期 | datetime | - |  |  |
| 9 | FCALCUSERID | 结算员 | int | - | ✓ |  |

### 136. `T_RPM_RESULTDETAILEXP` — T_RPM_RESULTDETAILEXP(返利明细调整表)

- 字段 **17** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | varchar(36) | 36 | ✓ | PK |
| 2 | FRPPOLICYID | 返利政策ID | int | - | ✓ |  |
| 3 | FBILLTYPE | 单据类型 | varchar(30) | 30 | ✓ |  |
| 4 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 5 | FSEQ | 分录行号 | int | - | ✓ |  |
| 6 | FBILLID | 单据ID | int | - | ✓ |  |
| 7 | FBILLENTRYID | 单据分录ID | int | - | ✓ |  |
| 8 | FRPID | 返利ID | int | - | ✓ |  |
| 9 | FSRCTYPE | 返利明细类型 | char(1) | 1 | ✓ |  |
| 10 | FMATERIALID | 物料 | int | - | ✓ |  |
| 11 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 12 | FUNITID | 计量单位 | int | - | ✓ |  |
| 13 | FAUXPID | 辅助属性 | int | - | ✓ |  |
| 14 | FBASEQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 15 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FCURRENCYID | 币别 | int | - | ✓ |  |

### 137. `T_RPM_SALEDATAREADY` — T_RPM_SALEDATAREADY(销售数据准备)

- 字段 **38** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FBILLNO | 编号 | nvarchar(50) | 50 | ✓ |  |
| 3 | FSETTLEORGID | 结算组织 | int | - | ✓ |  |
| 4 | FRPPOLICYID | 返利政策 | int | - | ✓ |  |
| 5 | FRPPOLICYDATE | 返利政策审核日期 | datetime | - |  |  |
| 6 | FGROUPNUMBER | 组号 | int | - | ✓ |  |
| 7 | FRPCYCLEID | 返利周期 | int | - | ✓ |  |
| 8 | FCUSTTYPEID | 返利对象类型 | varchar(36) | 36 | ✓ |  |
| 9 | FCUSTOMERID | 返利对象 | int | - | ✓ |  |
| 10 | FBASEPURCHASEQTY | 购买基本数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FPURCHASEAMOUNT | 购买金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FBASETARGETQTY | 指标基本数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FTARGETAMOUNT | 指标金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FTARGETRATE | 指标完成率 | decimal(19,6) | 19 | ✓ |  |
| 15 | FACTUALQTY | 实际销售数量 | decimal(23,10) | 23 | ✓ |  |
| 16 | FBASEACTUALQTY | 实际销售基本数量 | decimal(23,10) | 23 | ✓ |  |
| 17 | FACTUALAMOUNT | 实际销售金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FCALCRPQTY | 参与返利数量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FCALCRPBASEQTY | 参与返利基本数量 | decimal(23,10) | 23 | ✓ |  |
| 20 | FCALCRPAMOUNT | 参与返利销售金额 | decimal(23,10) | 23 | ✓ |  |
| 21 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 22 | FUNITID | 计量单位 | int | - | ✓ |  |
| 23 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 24 | FASSISTPROPERTYID | 辅助属性 | int | - | ✓ |  |
| 25 | FISPRESENT | 是否赠品 | varchar(20) | 20 | ✓ |  |
| 26 | FMATERIALGROUPID | 物料分类 | int | - | ✓ |  |
| 27 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 28 | FFORMID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 29 | FPURCHASEQTY | 购买数量 | decimal(23,10) | 23 | ✓ |  |
| 30 | FTARGETQTY | 指标数量 | decimal(23,10) | 23 | ✓ |  |
| 31 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 32 | FCREATORID | 创建人 | int | - | ✓ |  |
| 33 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 34 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 35 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 36 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 37 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 38 | FSETTLESTATUS | 结算状态 | char(1) | 1 | ✓ |  |

### 138. `T_RPM_SUMBALANCEDETAIL` — T_RPM_SUMBALANCEDETAIL(返利账户流水账明细--展示)

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK |
| 2 | FACCOUNTID | 账户ID | int | - | ✓ |  |
| 3 | FFINORGID | 核算组织ID | int | - | ✓ |  |
| 4 | FCUSTOMERID | 客户ID | int | - | ✓ |  |
| 5 | FACCOUNTBALANCEID | 账户余额ID | int | - | ✓ |  |
| 6 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 7 | FSRCTYPE | 更新来源类型 | char(1) | 1 | ✓ |  |
| 8 | FSRCFORMID | 单据标识 | varchar(30) | 30 | ✓ |  |
| 9 | FBILLID | 单据ID | int | - | ✓ |  |
| 10 | FBALANCEAMOUNT | 结余账户余额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FAMOUNT | 更新余额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FUPDATETIME | 更新时间 | datetime | - |  |  |
| 13 | FOPERATIONID | 操作人 | int | - | ✓ |  |
| 14 | FOPERATIONLOT | 操作批次 | int | - | ✓ |  |
| 15 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 16 | FBILLREMARK | 单据备注 | nvarchar(2000) | 2000 | ✓ |  |
| 17 | FORDERCUSTOMERID | 订货客户 | int | - | ✓ |  |
| 18 | FISRPTEXCEPT | 不参与报表统计 | char(1) | 1 | ✓ |  |
| 19 | FISGROUPREBATE | 是否集团客户返利 | char(1) | 1 | ✓ |  |
| 20 | FGROUPCUSTOMERID | 集团客户 | bigint | - | ✓ |  |

### 139. `T_SPM_PROMOTIONMATCHHIS` — T_SPM_PROMOTIONMATCHHIS(促销匹配记录表)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ＩＤ | int | - | ✓ | PK |
| 2 | FPAGEID | 表单唯一标识 | nvarchar(100) | 100 | ✓ |  |
| 3 | FBILLID | 单据ＩＤ | int | - | ✓ |  |
| 4 | FBILLENTRYID | 单据分录ＩＤ | int | - | ✓ |  |
| 5 | FPROMOTIONID | 促销政策ＩＤ | int | - | ✓ |  |
| 6 | FPROMOTIONENTRYID | 促销政策分录ＩＤ | int | - | ✓ |  |
| 7 | FGROUPNUMBER | 组合号 | int | - | ✓ |  |
| 8 | FMATERIALID | 物料ＩＤ | int | - | ✓ |  |
| 9 | FUNITID | 计量单位ＩＤ | int | - | ✓ |  |
| 10 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 11 | FPRESENTQTY | 赠送数量 | decimal(28,10) | 28 | ✓ |  |
| 12 | FPRICE | 促销价格 | decimal(28,10) | 28 | ✓ |  |
| 13 | FDISCOUNTRATE | 促销折扣率 | decimal(28,10) | 28 | ✓ |  |
| 14 | FDISCOUNT | 促销折扣额 | decimal(28,10) | 28 | ✓ |  |
| 15 | FISBILLDISCOUNT | 是否整单折扣 | char(1) | 1 | ✓ |  |
| 16 | FOLDPRICE | 原价格 | decimal(28,10) | 28 | ✓ |  |
| 17 | FOLDDISCOUNTRATE | 原折扣率 | decimal(28,10) | 28 | ✓ |  |
| 18 | FOLDDISCOUNT | 原折扣额 | decimal(28,10) | 28 | ✓ |  |
| 19 | FISFREE | 是否赠品 | char(1) | 1 | ✓ |  |

## 三、本模块外键清单

| 约束名 | 父表 | 父列 | 子表 | 子列 |
|---|---|---|---|---|
| Reference_10 | `T_DRP_CHANNELGROUP` | FID | `T_DRP_CHANNELGROUP_L` | FID |
| Reference_8 | `T_DRP_CHANNELSOURCE` | FENTRYID | `T_DRP_CHANNELSRCMATERIAL` | FENTRYID |
| Reference_210 | `T_DRP_CHANNELSTOCK` | FENTRYID | `T_DRP_CHANNELSTOCKMATERIAL` | FENTRYID |
| R_DRP_PROMOMODEENTRY_L | `T_SPM_PROMOTIONMODEENTRY` | FENTRYID | `T_SPM_PROMOTIONMODEENTRY_L` | FENTRYID |
| R_DRP_PROMOTIONTYPE_L | `T_SPM_PROMOTIONTYPE` | FPROMOTIONTYPEID | `T_SPM_PROMOTIONTYPE_L` | FPROMOTIONTYPEID |
| R_DRP_PROMODOME_ENTRY | `T_SPM_PROMOTIONMODE` | FPROMOTIONMODEID | `T_SPM_PROMOTIONMODEENTRY` | FPROMOTIONMODEID |
| R_DRP_PROMOTIONMODE_L | `T_SPM_PROMOTIONMODE` | FPROMOTIONMODEID | `T_SPM_PROMOTIONMODE_L` | FPROMOTIONMODEID |
| Reference_25 | `T_SPM_PROMOTIONTYPE` | FPROMOTIONTYPEID | `T_SPM_PROMOTIONMODE` | FPROMOTIONTYPEID |
| Reference_21 | `T_DRP_DISTRIBUTION` | FID | `T_DRP_DISTRIBUTIONENTRY` | FID |
| R_DRP_REORDERMODE_L | `T_DRP_REORDERMODE` | FREORDERMODEID | `T_DRP_REORDERMODE_L` | FREORDERMODEID |
| R_DRP_REORDERMODE_ENTRY | `T_DRP_REORDERMODE` | FREORDERMODEID | `T_DRP_REORDERMODEENTRY` | FREORDERMODEID |
| R_DRP_REORDEMODE_MATERIALEXTEND | `T_DRP_REORDERMODE` | FREORDERMODEID | `T_DRP_MATERIALEXTEND` | FREORDERMODEID |
| Reference_12 | `T_DRP_NEEDAPP` | FID | `T_DRP_NEEDAPPENTRY_F` | FID |
| R_DRP_REORDERDD_SUP | `T_DRP_REORDERDD` | FID | `T_DRP_REORDERDD_SUP` | FID |
| R_DRP_REORDERDD_RESULT | `T_DRP_REORDERDD` | FID | `T_DRP_REORDERDD_RESULT` | FDDID |
| R_DRP_PSQL_PSQL_L | `T_DRP_PSQL` | FPSQLID | `T_DRP_PSQL_L` | FPSQLID |
| R_RPMODE_L | `T_RPM_RPMODE` | FRPMODEID | `T_RPM_RPMODE_L` | FRPMODEID |
| R_RPMODE_RPMODEENTRY | `T_RPM_RPMODE` | FRPMODEID | `T_RPM_RPMODEENTRY` | FRPMODEID |
| R_RPMODEENTRY_L | `T_RPM_RPMODEENTRY` | FENTRYID | `T_RPM_RPMODEENTRY_L` | FENTRYID |
| R_RETURNCYCLE_L | `T_RPM_RETURNCYCLE` | FRPCYCLEID | `T_RPM_RETURNCYCLE_L` | FRPCYCLEID |
| R_RPMODE_RPMODEBASISEENTRY | `T_RPM_RPMODE` | FRPMODEID | `T_RPM_RPMODEBASISEENTRY` | FRPMODEID |
| R_RPMODE_RPMODEOBJENTRY | `T_RPM_RPMODE` | FRPMODEID | `T_RPM_RPMODEOBJENTRY` | FENTRYID |
| R_RPMODE_RPWAY | `T_RPM_RETURNPROFITWAY` | FRETURNPROFITWAYID | `T_RPM_RPMODE` | FRPWAYID |
| R_RPWAY_L | `T_RPM_RETURNPROFITWAY` | FRETURNPROFITWAYID | `T_RPM_RETURNPROFITWAY_L` | FRETURNPROFITWAYID |
| R_RPTYPE_L | `T_RPM_RETURNPROFITTYPE` | FRPTYPEID | `T_RPM_RETURNPROFITTYPE_L` | FRPTYPEID |
| R_RPTYPE_RPWAY | `T_RPM_RETURNPROFITTYPE` | FRPTYPEID | `T_RPM_RETURNPROFITWAY` | FRPTYPEID |
| R_SPM_PROMOTIONAPPLY_MAT | `T_SPM_PROMOTIONAPPLY` | FID | `T_SPM_PROMOTIONAPPLYMATENTRY` | FID |
| Reference_67 | `T_SPM_PROMOTIONAPPLY` | FID | `T_SPM_PROMOTIONAPPLYPMATENTRY` | FID |
| R_DRP_PPG_PPGL | `T_SPM_PROMOTIONPROJECTGROUP` | FID | `T_SPM_PROMOTIONPROJECTGROUP_L` | FID |
| R_DRP_PROMOPRO_PROMOPROG | `T_SPM_PROMOTIONPROJECTGROUP` | FID | `T_SPM_PROMOTIONPROJECT` | FPROMOTIONPROJECTGROUPID |
| Reference_14 | `T_SPM_PROMOTIONPROJECT` | FPROMOTIONPROJECTID | `T_SPM_PROMOTIONPROJECT_L` | FPROMOTIONPROJECTID |
| R_DRP_PROMOTAPP_PROMOAPPL | `T_SPM_PROMOTIONAPPLY` | FID | `T_SPM_PROMOTIONAPPLY_L` | FID |
| R_DRP_PROMOAPP_PROMOAPPE_F | `T_SPM_PROMOTIONAPPLY` | FID | `T_SPM_PROMOTIONAPPLYENTRY_F` | FID |
| R_PROMOTIONAPPLY_CUST | `T_SPM_PROMOTIONAPPLY` | FID | `T_SPM_PROMOTIONAPPLYCUST` | FID |
| Reference_11 | `T_DRP_REORDERBILL` | FID | `T_DRP_REORDERBILLENTRY` | FID |
| R_DRP_PSQL_FACTOR | `T_DRP_PSQL` | FPSQLID | `T_DRP_FACTOR` | FPSQLID |
| R_DRP_PLANFACTOR_FACTOR_L | `T_DRP_FACTOR` | FID | `T_DRP_FACTOR_L` | FID |
| R_SPM_PROMOTIONAPPRAISE_L | `T_SPM_PROMOTIONAPPRAISE` | FID | `T_SPM_PROMOTIONAPPRAISE_L` | FID |
| Reference_68 | `T_SPM_PROMOTIONAPPRAISE` | FID | `T_SPM_PROMOTIONPRAISEMATENTRY` | FID |
| Reference_69 | `T_SPM_PROMOTIONAPPRAISE` | FID | `T_SPM_PROMOTIONPRAISEPMENTRY` | FID |
| R_SPM_APPRAISE_ENTRY | `T_SPM_PROMOTIONAPPRAISE` | FID | `T_SPM_PROMOTIONAPPRAISEENTRY` | FID |
| Reference_70 | `T_SPM_PROMOTIONAPPRAISE` | FID | `T_SPM_PROMOTIONPRAISE_ORG` | FID |
| Reference_72 | `T_SPM_PROMOTIONAPPRAISE` | FID | `T_SPM_PRAISEERENTRY` | FID |
| Reference_71 | `T_SPM_PROMOTIONAPPRAISE` | FID | `T_SPM_PROMOTIONPRAISECUST` | FID |
| R_DRP_PROMOTIONWAY_L | `T_SPM_PROMOTIONWAY` | FPROMOTIONWAYID | `T_SPM_PROMOTIONWAY_L` | FPROMOTIONWAYID |
| R_DRP_PROMOTIONWAY_TYPE | `T_SPM_PROMOTIONTYPE` | FPROMOTIONTYPEID | `T_SPM_PROMOTIONWAY` | FPROMOTIONTYPEID |
| R_DRP_PROMOAPPE_PROMOAPPEL | `T_SPM_PROMOTIONAPPLYENTRY` | FENTRYID | `T_SPM_PROMOTIONAPPLYENTRY_L` | FENTRYID |
| Reference_24 | `T_SPM_PROMOTIONWAY` | FPROMOTIONWAYID | `T_SPM_PROMOTIONMODE` | FPROMOTIONWAYID |
| R_DRP_PROMOAPP_PROMOAPPE | `T_SPM_PROMOTIONAPPLY` | FID | `T_SPM_PROMOTIONAPPLYENTRY` | FID |
| R_SPM_PROMOTIONAPPLYORG_L | `T_SPM_PROMOTIONAPPLYORG` | FENTRYORGID | `T_SPM_PROMOTIONAPPLYORG_L` | FENTRYORGID |
| R_SPM_PROMOAPP_ORG_F | `T_SPM_PROMOTIONAPPLY` | FID | `T_SPM_PROMOTIONAPPLYORG` | FID |
| Reference_97 | `T_DRP_CHANNEL` | FCHANNELID | `T_DRP_CHANNELRECEIVE` | ? |
| Reference_9 | `T_DRP_CHANNELGROUP` | FID | `T_DRP_CHANNEL` | FCHANNELGROUP |
| Reference_209 | `T_DRP_CHANNEL` | FCHANNELID | `T_DRP_CHANNEL_L` | FCHANNELID |
| Reference_7 | `T_DRP_CHANNEL` | FCHANNELID | `T_DRP_CHANNELSOURCE` | FCHANNELID |
| Reference_212 | `T_DRP_CHANNEL` | FCHANNELID | `T_DRP_CHANNELSTOCK` | FCHANNELID |
| R_DRP_CHANNEL_CHANNELPERSON | `T_DRP_CHANNEL` | FCHANNELID | `T_DRP_CHANNELPERSON` | FCHANNELID |
| Reference_11 | `T_DRP_NEEDAPP` | FID | `T_DRP_NEEDAPPENTRY` | FID |
| Reference_74 | `T_DRP_ORGBRANCH` | FID | `T_DRP_ORGBRANCHSTOCK` | FID |
| Reference_91 | `T_DRP_CHANNELNETSTORES` | FID | `T_DRP_NETSTORESSTOCK` | FID |
| Reference_73 | `T_DRP_ORGBRANCH` | FID | `T_DRP_ORGBRANCH_L` | FID |
| Reference_76 | `T_DRP_ORGBRANCH` | FID | `T_DRP_ORGBRANCHCONTACT` | FID |
| Reference_93 | `T_DRP_CHANNELNETSTORES` | FID | `T_DRP_NETSTORESCONTACT` | FID |
| Reference_82 | `T_DRP_CHANNELDISTRIBUTION` | FID | `T_DRP_DISTRIBUTIONSTOCK` | FID |
| Reference_81 | `T_DRP_CHANNELDISTRIBUTION` | FID | `T_DRP_DISTRIBUTIONCONTACT` | FID |
| Reference_92 | `T_DRP_CHANNELNETSTORES` | FID | `T_DRP_CHANNELNETSTORES_L` | FID |
| Reference_94 | `T_DRP_CHANNELTYPE` | FID | `T_DRP_CHANNELTYPE_L` | FID |
| R_RPM_RPSTATEMENT_RPCYCLE | `T_RPM_RETURNCYCLE` | FRPCYCLEID | `T_RPM_RPSTATEMENTENTRY` | FRPCYCLEID |
| Reference_99 | `T_RPM_ACCOUNT` | FID | `T_RPM_ACCOUNT_L` | FID |
| R_RPM_RPSTATEMENT_ENTRY | `T_RPM_RPSTATEMENT` | FID | `T_RPM_RPSTATEMENTENTRY` | FID |
| Reference_89 | `T_DRP_STOCKCHANNEL` | FID | `T_DRP_STOCKCHANNEL_L` | ? |
| Reference_90 | `T_DRP_STOCKCHANNEL` | FID | `T_DRP_STOCKCHANNELCONT` | ? |
| Reference_86 | `T_DRP_CHANNELSTORES` | FID | `T_DRP_STORESSTOCK` | FID |
| Reference_87 | `T_DRP_CHANNELSTORES` | FID | `T_DRP_CHANNELSTORES_L` | FID |
| Reference_88 | `T_DRP_CHANNELSTORES` | FID | `T_DRP_STORESCONTACT` | FID |
| Reference_83 | `T_DRP_CHANNELDISTRIBUTION` | FID | `T_DRP_CHANNELDISTRIBUTION_L` | FID |
| R_RPMODE_RPPOLICY | `T_RPM_RPMODE` | FRPMODEID | `T_RPM_RPPOLICY` | FRPMODEID |
| R_RPM_POLICY_SALEORGENTRY | `T_RPM_RPPOLICY` | FID | `T_RPM_RPPOLICYSALEORG` | FID |
| R_RPM_POLICY_CUSTOMERENTRY | `T_RPM_RPPOLICY` | FID | `T_RPM_RPPOLICYCUSTOMER` | FID |
| R_DRP_PLANELEMENT_ELEMENT_L | `T_DRP_ELEMENT` | FID | `T_DRP_ELEMENT_L` | FID |
| R_DRP_PLAN_PLAN_L | `T_DRP_PLAN` | FPLANID | `T_DRP_PLAN_L` | FPLANID |
| R_DRP_SYNDATACONFIG_DATASYNCONFIG | `T_DRP_SYNDATACONFIG` | FID | `T_DRP_DATASYNCONFIG` | FSYNDATACONFIGID |
| R_RPPOLICYENTRY_RPCYCLE | `T_RPM_RETURNCYCLE` | FRPCYCLEID | `T_RPM_RPPOLICYENTRY` | FRPCYCLEID |
| R_RPM_POLICY_ENTRY | `T_RPM_RPPOLICY` | FID | `T_RPM_RPPOLICYENTRY` | FID |
| Reference_95 | `T_RPM_ACCOUNT` | FID | `T_RPM_ACCOUNTBALANCE` | FACCOUNTID |
| Reference_96 | `T_RPM_ACCOUNTBALANCE` | FID | `T_RPM_ACCOUNTUPDATEDETAIL` | FACCOUNTBALANCEID |
| R_DRP_PROMOPOLICY_SALEORG | `T_SPM_PROMOTIONPOLICY` | FID | `T_SPM_PROMOTIONSALEORG` | FID |
| R_DRP_PROMOPOLICY_MODE | `T_SPM_PROMOTIONMODE` | FPROMOTIONMODEID | `T_SPM_PROMOTIONPOLICY` | FPROMOTIONMODEID |
| R_DRP_PROMOPOLICY_CUST | `T_SPM_PROMOTIONPOLICY` | FID | `T_SPM_PROMOTIONCUSTOMER` | FID |
| Reference_98 | `T_SPM_PROMOTIONPOLICY` | FID | `T_SPM_PROMOTIONPOLICYEXENTRY` | FID |
| R_DRP_PROMOPOLICY_ENTRY | `T_SPM_PROMOTIONPOLICY` | FID | `T_SPM_PROMOTIONPOLICYENTRY` | FID |
| Reference_100 | `T_RPM_ACCOUNTBALANCERULE` | FID | `T_RPM_ACCOUNTBALANCERULE_L` | FID |
| Reference_101 | `T_RPM_ACCOUNTBALANCERULE` | FID | `T_RPM_ACCOUNTBALANCERULEENTRY` | FID |
| Reference_102 | `T_SPM_PROMOTIONCOUNT` | FID | `T_SPM_PROMOTIONCOUNTENTRY` | FID |
| Reference_103 | `T_SPM_PROMOTIONCOUNT` | FID | `T_SPM_PROMOTIONCOUNTGROUP` | FID |
| Reference_104 | `T_RPM_ACCOUNTBALANCERULE` | FID | `T_RPM_BALANCERULEAPTENTRY` | FID |
