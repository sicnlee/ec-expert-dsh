# 分类 11：ECC_电商中心

> 表数 **159** ｜ 字段总数 **2019** ｜ 本模块外键 **94** ｜ 索引：`00-总览与索引.md`
> 定位：金蝶电商中心（订单/物流/会员/售后，含财务信息表 _C）

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `T_ECC_LOGISTICS` | T_ECC_LOGISTICS(物流公司) | 38 | 7 | 7 | 0 |
| 2 | `T_MMC_GLOBALMEMBER` | T_MMC_GLOBALMEMBER(全网会员) | 6 | 3 | 6 | 0 |
| 3 | `T_ECC_NETORDERENTRY` | T_ECC_NETORDERENTRY(订单管理明细信息) | 56 | 6 | 5 | 1 |
| 4 | `T_ECC_SHOP` | T_ECC_SHOP(网店管理表) | 31 | 5 | 5 | 0 |
| 5 | `T_ECC_AFTERSALEORDER` | T_ECC_AFTERSALEORDER(售后申请单) | 28 | 4 | 4 | 0 |
| 6 | `T_ECC_NETORDER` | T_ECC_NETORDER(订单管理) | 50 | 4 | 4 | 0 |
| 7 | `T_MMC_INTEGRALRULE` | T_MMC_INTEGRALRULE( 会员积分规则) | 16 | 4 | 4 | 0 |
| 8 | `T_MMC_MARKETINGISSUE` | T_MMC_MARKETINGISSUE(营销卷发放表) | 3 | 4 | 4 | 0 |
| 9 | `T_ECC_MEMBER` | T_ECC_MEMBER(会员档案) | 45 | 4 | 3 | 2 |
| 10 | `T_ECC_PICKDELIVERY` | T_ECC_PICKDELIVERY(拣配单) | 50 | 3 | 3 | 0 |
| 11 | `T_MMC_INTEGRALECGRULE` | T_MMC_INTEGRALECGRULE(会员积分兑换规则) | 14 | 3 | 3 | 0 |
| 12 | `T_MMC_PREDEPOSIT_BILL` | T_MMC_PREDEPOSIT_BILL(会员预存单) | 16 | 3 | 3 | 0 |
| 13 | `T_ECC_AFTERSALEORDERENTRY` | T_ECC_AFTERSALEORDERENTRY(售后申请单明细) | 36 | 3 | 2 | 1 |
| 14 | `T_ECC_SUITE` | T_ECC_SUITE(套件清单) | 23 | 3 | 2 | 1 |
| 15 | `T_ECC_ADDRESS` | T_ECC_ADDRESS(收货地址) | 17 | 2 | 2 | 0 |
| 16 | `T_ECC_GOODS` | T_ECC_GOODS(商品) | 12 | 2 | 2 | 0 |
| 17 | `T_ECC_LOGISTICSAREA` | T_ECC_LOGISTICSAREA(物流区域类别) | 5 | 2 | 2 | 0 |
| 18 | `T_ECC_SHOPPINGTYPE` | T_ECC_SHOPPINGTYPE(物流方式) | 3 | 2 | 2 | 0 |
| 19 | `T_ECC_SUITE_GROUP` | T_ECC_SUITE_GROUP(套件分类) | 7 | 2 | 2 | 0 |
| 20 | `T_MMC_INTEGRALAWARD` | T_MMC_INTEGRALAWARD(会员积分奖励单) | 19 | 2 | 2 | 0 |
| 21 | `T_MMC_INTEGRALEXCHANGE` | T_MMC_INTEGRALEXCHANGE(会员积分兑换单) | 16 | 2 | 2 | 0 |
| 22 | `T_ECC_LOGISTICSAREADETAIL` | T_ECC_LOGISTICSAREADETAIL(物流区域) | 8 | 2 | 1 | 1 |
| 23 | `T_ECC_NETORDERENTRY_DETAIL` | T_ECC_NETORDERENTRY_DETAIL(订单管理执行信息) | 34 | 2 | 1 | 1 |
| 24 | `T_ECC_NETORDERLOGISTICENTRY` | T_ECC_NETORDERLOGISTICENTRY(物流跟踪) | 16 | 2 | 1 | 1 |
| 25 | `T_ECC_SHOPSTOCK` | T_ECC_SHOPSTOCK(内部配送网络) | 18 | 2 | 1 | 1 |
| 26 | `T_MMC_BALANCEDETAILENTRY` | T_MMC_BALANCEDETAILENTRY(会员余额明细分录表) | 10 | 2 | 1 | 1 |
| 27 | `T_ECC_ACCOUNT` | T_ECC_ACCOUNT(B2C电商费用项目) | 16 | 1 | 1 | 0 |
| 28 | `T_ECC_BALANCEOFPROJECT` | T_ECC_BALANCEOFPROJECT(收支项目) | 18 | 1 | 1 | 0 |
| 29 | `T_ECC_BILLS` | T_ECC_BILLS(账务清单) | 37 | 1 | 1 | 0 |
| 30 | `T_ECC_CARRYADDRESS` | T_ECC_CARRYADDRESS(自提地址) | 23 | 1 | 1 | 0 |
| 31 | `T_ECC_DELIVERY` | T_ECC_DELIVERY(发货管理) | 21 | 1 | 1 | 0 |
| 32 | `T_ECC_DISTRIBUTOR` | T_ECC_DISTRIBUTOR(网上分销商) | 9 | 1 | 1 | 0 |
| 33 | `T_ECC_LOG` | T_ECC_LOG(平台交互日志表) | 9 | 1 | 1 | 0 |
| 34 | `T_ECC_MEMBERLEVEL` | T_ECC_MEMBERLEVEL(会员等级) | 8 | 1 | 1 | 0 |
| 35 | `T_ECC_MEMBERTYPE` | T_ECC_MEMBERTYPE(会员种类) | 7 | 1 | 1 | 0 |
| 36 | `T_ECC_ORDERBILLPROCESS` | T_ECC_ORDERBILLPROCESS(订单集中处理平台) | 17 | 1 | 1 | 0 |
| 37 | `T_ECC_ORDERLOG` | T_ECC_ORDERLOG(订单操作日志) | 13 | 1 | 1 | 0 |
| 38 | `T_ECC_PICKING` | T_ECC_PICKING(拣货管理) | 25 | 1 | 1 | 0 |
| 39 | `T_ECC_SELFMANAGEMENT` | T_ECC_SELFMANAGEMENT(自提管理) | 20 | 1 | 1 | 0 |
| 40 | `T_ECC_SHIPPINGTYPEPT` | T_ECC_SHIPPINGTYPEPT(平台物流方式) | 4 | 1 | 1 | 0 |
| 41 | `T_MMC_BALANCEDETAIL` | T_MMC_BALANCEDETAIL(会员余额明细表) | 16 | 1 | 1 | 0 |
| 42 | `T_MMC_BALANCERECORDS` | T_MMC_BALANCERECORDS(会员余额流水表) | 11 | 1 | 1 | 0 |
| 43 | `T_MMC_MARKETING` | T_MMC_MARKETING(营销卷) | 27 | 1 | 1 | 0 |
| 44 | `T_MMC_MEMBERACCOUNTTYPE` | T_MMC_MEMBERACCOUNTTYPE(会员账户类型) | 10 | 1 | 1 | 0 |
| 45 | `T_MMC_MEMBERPRIVILEGE` | T_MMC_MEMBERPRIVILEGE(会员特权) | 8 | 1 | 1 | 0 |
| 46 | `T_MMC_PREDEPOSITRULE` | T_MMC_PREDEPOSITRULE(会员预存款规则) | 16 | 1 | 1 | 0 |
| 47 | `T_ECC_AFTERSALEORDERENTRY_C` | T_ECC_AFTERSALEORDERENTRY_C(售后申请单明细--财务信息) | 17 | 2 | 0 | 2 |
| 48 | `T_ECC_AFTERSALEORDERENTRY_S` | T_ECC_AFTERSALEORDERENTRY_S(售后申请单明细--反写累计信息表) | 12 | 2 | 0 | 2 |
| 49 | `T_ECC_MEMBERADDRESS` | T_ECC_MEMBERADDRESS(会员收获地址) | 5 | 2 | 0 | 2 |
| 50 | `T_MMC_GLOBALMEMBERACCOUNT` | T_MMC_GLOBALMEMBERACCOUNT(全网会员帐户信息) | 5 | 1 | 0 | 2 |
| 51 | `T_MMC_GLOBALMEMBER_L` | T_MMC_GLOBALMEMBER_L(全网会员多语言表) | 4 | 1 | 0 | 2 |
| 52 | `T_ECC_ACCOUNT_L` | T_ECC_ACCOUNT_L(B2C电商费用项目多语言) | 5 | 1 | 0 | 1 |
| 53 | `T_ECC_ADDRESS_L` | T_ECC_ADDRESS_L(收货地址多语言表) | 4 | 1 | 0 | 1 |
| 54 | `T_ECC_AFTERSALEORDER_C` | T_ECC_AFTERSALEORDER_C(售后申请单--财务信息表) | 16 | 1 | 0 | 1 |
| 55 | `T_ECC_BALANCEOFPROJECT_L` | T_ECC_BALANCEOFPROJECT_L(收支项目多语言) | 5 | 1 | 0 | 1 |
| 56 | `T_ECC_BILLS_L` | T_ECC_BILLS_L(账务清单多语言) | 4 | 1 | 0 | 1 |
| 57 | `T_ECC_CARRYADDRESS_L` | T_ECC_CARRYADDRESS_L(自提地址多语言) | 5 | 1 | 0 | 1 |
| 58 | `T_ECC_DELIVERREGION` | T_ECC_DELIVERREGION(默认配送区域) | 8 | 1 | 0 | 1 |
| 59 | `T_ECC_DELIVERYENTRY` | T_ECC_DELIVERYENTRY((发货管理明细) | 22 | 1 | 0 | 1 |
| 60 | `T_ECC_DISTRIBUTOR_L` | T_ECC_DISTRIBUTOR_L(网上分销商多语言) | 5 | 1 | 0 | 1 |
| 61 | `T_ECC_GOODSKU` | T_ECC_GOODSKU（商品物料映射） | 14 | 1 | 0 | 1 |
| 62 | `T_ECC_GOODS_L` | T_ECC_GOODS_L(商品多语言表) | 4 | 1 | 0 | 1 |
| 63 | `T_ECC_LOGENTRY` | T_ECC_LOGENTRY(日志明细) | 4 | 1 | 0 | 1 |
| 64 | `T_ECC_LOGISTICSAREADETAIL_L` | T_ECC_LOGISTICSAREADETAIL_L(物流区域多语言表) | 5 | 1 | 0 | 1 |
| 65 | `T_ECC_LOGISTICSAREA_L` | T_ECC_LOGISTICSAREA_L(物流区域类别多语言表) | 4 | 1 | 0 | 1 |
| 66 | `T_ECC_LOGISTICSFARE` | T_ECC_LOGISTICSFARE（地区运费） | 11 | 1 | 0 | 1 |
| 67 | `T_ECC_LOGISTICSMAP` | T_ECC_LOGISTICSMAP（映射关系） | 5 | 1 | 0 | 1 |
| 68 | `T_ECC_LOGISTICSMATERIALSCOPE` | T_ECC_LOGISTICSMATERIALSCOPE(物料配送范围) | 4 | 1 | 0 | 1 |
| 69 | `T_ECC_LOGISTICSSHOPSCOPE` | T_ECC_LOGISTICSSHOPSCOPE(配送网店范围) | 5 | 1 | 0 | 1 |
| 70 | `T_ECC_LOGISTICS_L` | T_ECC_LOGISTICS_L(物流公司多语言) | 6 | 1 | 0 | 1 |
| 71 | `T_ECC_LogisticsSTEntry` | T_ECC_LogisticsSTEntry(物流公司-物流方式) | 4 | 1 | 0 | 1 |
| 72 | `T_ECC_MEMBERLEVEL_L` | T_ECC_MEMBERLEVEL_L(会员等级多语言表) | 5 | 1 | 0 | 1 |
| 73 | `T_ECC_MEMBERTYPE_L` | T_ECC_MEMBERTYPE_L(会员种类多语言表) | 5 | 1 | 0 | 1 |
| 74 | `T_ECC_MEMBER_L` | T_ECC_MEMBER_L(会员档案多语言表) | 4 | 1 | 0 | 1 |
| 75 | `T_ECC_NETORDERENTRY_A` | T_ECC_NETORDERENTRY_A(订单管理明细扩展表--辅助信息) | 11 | 1 | 0 | 1 |
| 76 | `T_ECC_NETORDERENTRY_O` | T_ECC_NETORDERENTRY_O(订单管理明细扩展表--O2O信息表) | 3 | 1 | 0 | 1 |
| 77 | `T_ECC_NETORDERENTRY_R` | T_ECC_NETORDERENTRY_R(订单管理明细表--反写信息表) | 15 | 1 | 0 | 1 |
| 78 | `T_ECC_NETORDERENTRY_T` | T_ECC_NETORDERENTRY_T(订单明细拆分表--套件相关) | 8 | 1 | 0 | 1 |
| 79 | `T_ECC_NETORDERTRACEENTRY` | T_ECC_NETORDERTRACEENTRY(订单物流流转信息表) | 4 | 1 | 0 | 1 |
| 80 | `T_ECC_NETORDER_C` | T_ECC_NETORDER_C(订单扩展表) | 47 | 1 | 0 | 1 |
| 81 | `T_ECC_NETORDER_F` | T_ECC_NETORDER_F(订单扩展表-发票信息) | 8 | 1 | 0 | 1 |
| 82 | `T_ECC_NETORDER_SERIALNUMBER` | T_ECC_NETORDER_SERIALNUMBER(序列号) | 4 | 1 | 0 | 1 |
| 83 | `T_ECC_ORDERBILLPROCESSENTRY` | T_ECC_ORDERBILLPROCESSENTRY(订单集中处理平台明细) | 20 | 1 | 0 | 1 |
| 84 | `T_ECC_ORDERLOG_L` | T_ECC_ORDERLOG_L(订单操作日志多语言) | 5 | 1 | 0 | 1 |
| 85 | `T_ECC_PICKDELIVERYENTRY` | T_ECC_PICKDELIVERYENTRY(拣配单明细) | 49 | 1 | 0 | 1 |
| 86 | `T_ECC_PICKDELIVERY_E` | T_ECC_PICKDELIVERY_E(拣配单拆分表:电子面单) | 28 | 1 | 0 | 1 |
| 87 | `T_ECC_PICKINGENTRY` | T_ECC_PICKINGENTRY(拣货管理明细) | 45 | 1 | 0 | 1 |
| 88 | `T_ECC_PICKUPRECORDS` | T_ECC_PICKUPRECORDS(上传发货状态记录) | 18 | 1 | 0 | 1 |
| 89 | `T_ECC_SELFMANAGEMENTENTRY` | T_ECC_SELFMANAGEMENTENTRY(自提管理明细表) | 37 | 1 | 0 | 1 |
| 90 | `T_ECC_SHIPPINGTYPEPT_L` | T_ECC_SHIPPINGTYPEPT_L(平台物流方式多语言表) | 4 | 1 | 0 | 1 |
| 91 | `T_ECC_SHOPDISTRIBUTIONRULE` | T_ECC_SHOPDISTRIBUTIONRULE(物料地区信息) | 9 | 1 | 0 | 1 |
| 92 | `T_ECC_SHOPGYS` | T_ECC_SHOPGYS(供应商配送网络) | 4 | 1 | 0 | 1 |
| 93 | `T_ECC_SHOPMD` | T_ECC_SHOPMD(门店配送网络) | 5 | 1 | 0 | 1 |
| 94 | `T_ECC_SHOPPINGTYPE_L` | T_ECC_SHOPPINGTYPE_L(物流方式多语言) | 4 | 1 | 0 | 1 |
| 95 | `T_ECC_SHOPWB` | T_ECC_SHOPWB(外部配送网络) | 4 | 1 | 0 | 1 |
| 96 | `T_ECC_SHOP_L` | T_ECC_SHOP_L(网店管理表) | 5 | 1 | 0 | 1 |
| 97 | `T_ECC_SUITEMATERIALS` | T_ECC_SUITEMATERIALS(套件物料) | 18 | 1 | 0 | 1 |
| 98 | `T_ECC_SUITE_GROUP_L` | T_ECC_SUITE_GROUP_L(套件分类多语言表) | 5 | 1 | 0 | 1 |
| 99 | `T_ECC_SUITE_L` | T_ECC_SUITE_L(套件清单多语言表) | 5 | 1 | 0 | 1 |
| 100 | `T_ECC_ShippingTypeEntry` | T_ECC_ShippingTypeEntry（物流方式--映射） | 3 | 1 | 0 | 1 |
| 101 | `T_MMC_BALANCEDETAILENTRY_L` | T_MMC_BALANCEDETAILENTRY_L(会员余额明细分录多语言表) | 4 | 1 | 0 | 1 |
| 102 | `T_MMC_BALANCERECORDS_L` | T_MMC_BALANCERECORDS_L(会员余额流水表多语言表) | 4 | 1 | 0 | 1 |
| 103 | `T_MMC_INTEGRALAWARDENTRY` | T_MMC_INTEGRALAWARDENTRY(会员积分奖励单分录) | 6 | 1 | 0 | 1 |
| 104 | `T_MMC_INTEGRALAWARD_L` | T_MMC_INTEGRALAWARD_L(会员积分奖励单多语言) | 4 | 1 | 0 | 1 |
| 105 | `T_MMC_INTEGRALCALCCOND` | T_MMC_INTEGRALCALCCOND(会员积分计算条件) | 8 | 1 | 0 | 1 |
| 106 | `T_MMC_INTEGRALCALCRULE` | T_MMC_INTEGRALCALCRULE(会员积分计算规则) | 5 | 1 | 0 | 1 |
| 107 | `T_MMC_INTEGRALECGRULEENTRY` | T_MMC_INTEGRALECGRULEENTRY(会员积分兑换规则分录) | 5 | 1 | 0 | 1 |
| 108 | `T_MMC_INTEGRALECGRULEORG` | T_MMC_INTEGRALECGRULEORG(会员积分兑换规则组织范围) | 3 | 1 | 0 | 1 |
| 109 | `T_MMC_INTEGRALECGRULE_L` | T_MMC_INTEGRALECGRULE_L(会员积分兑换规则多语言表) | 5 | 1 | 0 | 1 |
| 110 | `T_MMC_INTEGRALEXCHANGEENTRY` | T_MMC_INTEGRALEXCHANGEENTRY(会员积分兑换单分录) | 7 | 1 | 0 | 1 |
| 111 | `T_MMC_INTEGRALEXCHANGE_L` | T_MMC_INTEGRALEXCHANGE_L(会员积分兑换单多语言) | 4 | 1 | 0 | 1 |
| 112 | `T_MMC_INTEGRALORG` | T_MMC_INTEGRALORG(会员积分组织范围) | 3 | 1 | 0 | 1 |
| 113 | `T_MMC_INTEGRALRULE_L` | T_MMC_INTEGRALRULE_L(会员积分多语言表) | 5 | 1 | 0 | 1 |
| 114 | `T_MMC_MARKETINGISSUEMENTRY` | T_MMC_MARKETINGISSUEMENTRY(营销卷发放-按会员发放) | 3 | 1 | 0 | 1 |
| 115 | `T_MMC_MARKETINGISSUETENTRY` | T_MMC_MARKETINGISSUETENTRY(营销券发放-按等级发放详细表) | 5 | 1 | 0 | 1 |
| 116 | `T_MMC_MARKETINGISSUEYENTRY` | T_MMC_MARKETINGISSUEYENTRY(营销卷发放-营销券详细表) | 3 | 1 | 0 | 1 |
| 117 | `T_MMC_MARKETINGISSUE_L` | T_MMC_MARKETINGISSUE_L(营销卷发放多语言) | 4 | 1 | 0 | 1 |
| 118 | `T_MMC_MARKETING_L` | T_MMC_MARKETING_L(营销卷多语言) | 5 | 1 | 0 | 1 |
| 119 | `T_MMC_MEMBERACCOUNT` | T_MMC_MEMBERACCOUNT(会员帐户信息) | 6 | 1 | 0 | 1 |
| 120 | `T_MMC_MEMBERACCOUNTTYPE_L` | T_MMC_MEMBERACCOUNTTYPE_L(会员账户类型_多语言表) | 6 | 1 | 0 | 1 |
| 121 | `T_MMC_MEMBERPRIVILEGE_L` | T_MMC_MEMBERPRIVILEGE_L(会员特权多语言表) | 5 | 1 | 0 | 1 |
| 122 | `T_MMC_ORGSCOPE` | T_MMC_ORGSCOPE(组织范围) | 4 | 1 | 0 | 1 |
| 123 | `T_MMC_PREDEPOSITRULE_L` | T_MMC_PREDEPOSITRULE_L(会员预存款规则_多语言) | 5 | 1 | 0 | 1 |
| 124 | `T_MMC_PREDEPOSIT_BILL_L` | T_MMC_PREDEPOSIT_BILL_L(会员预存单多语言表) | 4 | 1 | 0 | 1 |
| 125 | `T_MMC_PREDEPOSIT_DETAIL` | T_MMC_PREDEPOSIT_DETAIL(规则明细) | 6 | 1 | 0 | 1 |
| 126 | `T_ECC_ACCESSMAC` | T_ECC_ACCESSMAC(可访问Mac) | 11 | 0 | 0 | 0 |
| 127 | `T_ECC_ACCOUNTREPORT` | T_ECC_ACCOUNTREPORT(平台对账单) | 15 | 0 | 0 | 0 |
| 128 | `T_ECC_AFTERSALEORDERENTRY_LK` | T_ECC_AFTERSALEORDERENTRY_LK（售后申请单关联表） | 14 | 0 | 0 | 0 |
| 129 | `T_ECC_AUTOAUDITORDER` | T_ECC_AUTOAUDITORDER(智能审单规则) | 23 | 0 | 0 | 0 |
| 130 | `T_ECC_DISTRIBUTIONRULES` | T_ECC_DISTRIBUTIONRULES(配送规则) | 22 | 0 | 0 | 0 |
| 131 | `T_ECC_DISTRIBUTIONRULESLOG` | T_ECC_DISTRIBUTIONRULESLOG(配送规则修改记录) | 7 | 0 | 0 | 0 |
| 132 | `T_ECC_DOWNLOADCOMMISSION` | T_ECC_DOWNLOADCOMMISSION(下载佣金表) | 22 | 0 | 0 | 0 |
| 133 | `T_ECC_DOWNLOADLOSE` | T_ECC_DOWNLOADLOSE(漏单管理) | 18 | 0 | 0 | 0 |
| 134 | `T_ECC_DOWNLOADQUEUE` | T_ECC_DOWNLOADQUEUE(下载队列) | 18 | 0 | 0 | 0 |
| 135 | `T_ECC_DOWNLOADQUEUELOCK` | T_ECC_DOWNLOADQUEUELOCK(下载队列锁) | 6 | 0 | 0 | 0 |
| 136 | `T_ECC_DOWNLOADTASK` | T_ECC_DOWNLOADTASK(下载任务) | 20 | 0 | 0 | 0 |
| 137 | `T_ECC_DRAWBILL` | T_ECC_DRAWBILL(提款申请表) | 31 | 0 | 0 | 0 |
| 138 | `T_ECC_GOODSINVUPLOADLOG` | T_ECC_GOODSINVUPLOADLOG(商品库存上传日志) | 14 | 0 | 0 | 0 |
| 139 | `T_ECC_INCREMENTDOWN` | T_ECC_INCREMENTDOWN(增量下载日志) | 5 | 0 | 0 | 0 |
| 140 | `T_ECC_INVENTORY` | T_ECC_INVENTORY(电商库存综合查询表) | 19 | 0 | 0 | 0 |
| 141 | `T_ECC_KD100LOGISTICSCOM` | T_ECC_KD100LOGISTICSCOM(订单100物流公司表) | 3 | 0 | 0 | 0 |
| 142 | `T_ECC_LOGISTICSCOM` | T_ECC_LOGISTICSCOM(平台物流公司) | 8 | 0 | 0 | 0 |
| 143 | `T_ECC_LOSEMANAGER` | T_ECC_LOSEMANAGER(漏单管理) | 9 | 0 | 0 | 0 |
| 144 | `T_ECC_NETORDERENTRY_LK` | T_ECC_NETORDERENTRY_LK(订单关联表) | 14 | 0 | 0 | 0 |
| 145 | `T_ECC_ORDERDATAUNIQUE` | T_ECC_ORDERDATAUNIQUE(B2C订单数据唯一表) | 2 | 0 | 0 | 0 |
| 146 | `T_ECC_PICKDELIVERYENTRY_LK` | T_ECC_PICKDELIVERYENTRY_LK（拣配单关联表） | 14 | 0 | 0 | 0 |
| 147 | `T_ECC_RECEIVEBILL` | T_ECC_RECEIVEBILL(订单收款单) | 27 | 0 | 0 | 0 |
| 148 | `T_ECC_RECEIVEBILLENTRY` | T_ECC_RECEIVEBILLENTRY(订单收款单分录) | 24 | 0 | 0 | 0 |
| 149 | `T_ECC_STOCKBILLDATAUNIQUE` | T_ECC_STOCKBILLDATAUNIQUE(电商销售出库单数据唯一表) | 2 | 0 | 0 | 0 |
| 150 | `T_ECC_SYSTEMPROFILE` | T_ECC_SYSTEMPROFILE(电商参数) | 4 | 0 | 0 | 0 |
| 151 | `T_ECC_TRANMITSTOCKDETAIL` | T_ECC_TRANMITSTOCKDETAIL(在途明细表) | 10 | 0 | 0 | 0 |
| 152 | `T_ECC_TRANSITSTOCKSUMMARY` | T_ECC_TRANSITSTOCKSUMMARY(在途汇总表) | 9 | 0 | 0 | 0 |
| 153 | `T_ECC_UPDATECONFIG` | T_ECC_UPDATECONFIG(状态更新配置表) | 5 | 0 | 0 | 0 |
| 154 | `T_ECC_VIRTUALORDERRULE` | T_ECC_VIRTUALORDERRULE(虚拟订单规则) | 18 | 0 | 0 | 0 |
| 155 | `T_ECC_WAYBILLLOG` | T_ECC_WAYBILLLOG(电子面单操作日志) | 8 | 0 | 0 | 0 |
| 156 | `T_MMC_GLOBALMEMBERMATCHCOND` | T_MMC_GLOBALMEMBERMATCHCOND(全网会员匹配条件) | 3 | 0 | 0 | 0 |
| 157 | `T_MMC_MARKETINGISSUEDETAIL` | T_MMC_MARKETINGISSUEDETAIL(营销卷按等级会员发放中间表) | 7 | 0 | 0 | 0 |
| 158 | `T_MMC_MEMBERCARD` | T_MMC_MEMBERCARD(会员卡) | 15 | 0 | 0 | 0 |
| 159 | `T_OOC_DELIVERYTASK` | T_OOC_DELIVERYTASK(O2O配送任务) | 16 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `T_ECC_LOGISTICS` — T_ECC_LOGISTICS(物流公司)

- 字段 **38** ｜ 相关表 7 ｜ ⬆️被引用(作为父表) 7 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_ECC_DELIVERREGION.FID; 被引用→T_ECC_LOGISTICSFARE.FID; 被引用→T_ECC_LOGISTICS_L.FID; 被引用→T_ECC_LogisticsSTEntry.FID; 被引用→T_ECC_LOGISTICSMAP.FID; 被引用→T_ECC_LOGISTICSMATERIALSCOPE.?; 被引用→T_ECC_LOGISTICSSHOPSCOPE.? |
| 2 | FMasterId | FMasterId(内码) | bigint | - | ✓ |  |
| 3 | FNUMBER | 编码 | varchar(80) | 80 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 5 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 6 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 7 | FUSEORGID | 使用组织 | int | - | ✓ |  |
| 8 | FCREATORID | 创建人 | int | - | ✓ |  |
| 9 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 10 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 11 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 12 | FMODE | 所属类型 | char(1) | 1 | ✓ |  |
| 13 | FISPAYAFTERARRIVE | 支持货到付款 | char(1) | 1 | ✓ |  |
| 14 | FISDEFAULT | 默认物流公司 | char(1) | 1 | ✓ |  |
| 15 | FFAREDEFAULTWEIGHT | 首重 | decimal(23,10) | 23 | ✓ |  |
| 16 | FFAREDEFAULTAMOUNT | 首重费用 | decimal(23,10) | 23 | ✓ |  |
| 17 | FFAREDEFAULTNEXTWEIGTH | 续重 | decimal(23,10) | 23 | ✓ |  |
| 18 | FFAREDEFAULTNEXTAMOUNT | 续重费用 | decimal(23,10) | 23 | ✓ |  |
| 19 | FSETTLEMENTCURRENCY | 结算币别 | int | - | ✓ |  |
| 20 | FLOGISTICSCODE | 快递代码 | varchar(20) | 20 | ✓ |  |
| 21 | FCLIENTID | 电子面单账户 | nvarchar(80) | 80 | ✓ |  |
| 22 | FPARTNERID | 电子面单密钥 | nvarchar(80) | 80 | ✓ |  |
| 23 | FBINDBRANCHNAME | 入网网点名称 | nvarchar(80) | 80 | ✓ |  |
| 24 | FENABLETBYZ | 是否通过菜鸟获取电子面单 | char(1) | 1 | ✓ |  |
| 25 | FISVIRTUALLOGISTICS | 默认虚拟发货物流公司 | char(1) | 1 | ✓ |  |
| 26 | FPAYACCOUNTBYMONTH | 月结账号 | nvarchar(80) | 80 | ✓ |  |
| 27 | FWEIGHTUNITID | 重量单位 | int | - | ✓ |  |
| 28 | FCALCULATIONMODE | 小数处理模式 | char(1) | 1 | ✓ |  |
| 29 | FLESS | 小于符号 | char(1) | 1 | ✓ |  |
| 30 | FGREATER | 大于符号 | char(1) | 1 | ✓ |  |
| 31 | FVALUE | 比较值 | decimal(23,10) | 23 | ✓ |  |
| 32 | FPAYMETHOD | 付款方式(顺丰) | varchar(1) | 1 | ✓ |  |
| 33 | FEXPRESSTYPE | 快递类型(顺丰) | varchar(2) | 2 | ✓ |  |
| 34 | FKUAIDI100LOGISTICSCOMID | 对应快递100物流公司 | int | - | ✓ |  |
| 35 | FKYECUSTOMERKEY | 客户密钥(跨越物流) | nvarchar(80) | 80 | ✓ |  |
| 36 | FKYESERVICETYPE | 服务类型(跨越物流) | nvarchar(10) | 10 | ✓ |  |
| 37 | FKYEPAYTYPE | 付款方式(跨越物流) | nvarchar(10) | 10 | ✓ |  |
| 38 | FCODVALUE1 | 代收货款卡号 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_LOGISTICS.FID` ← `T_ECC_DELIVERREGION.FID` （R_T_ECC_LOGISTICS_DELIV）
  - `T_ECC_LOGISTICS.FID` ← `T_ECC_LOGISTICSFARE.FID` （R_T_ECC_LOGISTICS_FARE）
  - `T_ECC_LOGISTICS.FID` ← `T_ECC_LOGISTICS_L.FID` （R_T_ECC_LOGISTICS_L）
  - `T_ECC_LOGISTICS.FID` ← `T_ECC_LogisticsSTEntry.FID` （R_T_ECC_SHIPPINGTP_COM）
  - `T_ECC_LOGISTICS.FID` ← `T_ECC_LOGISTICSMAP.FID` （R_T_ECC_LOGISTICS_MAP）
  - `T_ECC_LOGISTICS.FID` ← `T_ECC_LOGISTICSMATERIALSCOPE.?` （Reference_89）
  - `T_ECC_LOGISTICS.FID` ← `T_ECC_LOGISTICSSHOPSCOPE.?` （Reference_90）

### 2. `T_MMC_GLOBALMEMBER` — T_MMC_GLOBALMEMBER(全网会员)

- 字段 **6** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 6 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FGLOBALID | 全网会员ID | bigint | - | ✓ | 被引用→T_MMC_GLOBALMEMBER_L.FGLOBALID; 被引用→T_MMC_GLOBALMEMBERACCOUNT.FGLOBALID; 被引用→T_ECC_MEMBER.FGLOBALID |
| 2 | FNUMBER | 会员编码 | nvarchar(50) | 50 | ✓ |  |
| 3 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 5 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 6 | FCREATEDATE | 创建时间 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MMC_GLOBALMEMBER.FGLOBALID` ← `T_MMC_GLOBALMEMBER_L.FGLOBALID` （Reference_57）
  - `T_MMC_GLOBALMEMBER.FGLOBALID` ← `T_MMC_GLOBALMEMBERACCOUNT.FGLOBALID` （Reference_60）
  - `T_MMC_GLOBALMEMBER.FGLOBALID` ← `T_MMC_GLOBALMEMBER_L.FGLOBALID` （Reference_63）
  - `T_MMC_GLOBALMEMBER.FGLOBALID` ← `T_MMC_GLOBALMEMBERACCOUNT.FGLOBALID` （Reference_64）
  - `T_MMC_GLOBALMEMBER.FGLOBALID` ← `T_ECC_MEMBER.FGLOBALID` （Reference_58）
  - `T_MMC_GLOBALMEMBER.FGLOBALID` ← `T_ECC_MEMBER.FGLOBALID` （Reference_62）

### 3. `T_ECC_NETORDERENTRY` — T_ECC_NETORDERENTRY(订单管理明细信息)

- 字段 **56** ｜ 相关表 6 ｜ ⬆️被引用(作为父表) 5 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录主键 | int | - | ✓ | 被引用→T_ECC_NETORDERENTRY_A.FENTRYID; 被引用→T_ECC_NETORDERENTRY_O.FENTRYID; 被引用→T_ECC_NETORDERENTRY_R.FENTRYID; 被引用→T_ECC_NETORDERENTRY_DETAIL.FEntryID; 被引用→T_ECC_NETORDERENTRY_T.FENTRYID |
| 2 | FID | FID | int | - | ✓ | PK; FK→T_ECC_NETORDER.FID |
| 3 | FSeq | 序号 | int | - | ✓ |  |
| 4 | FGOODNAME | 商品名称 | nvarchar(300) | 300 | ✓ |  |
| 5 | FGOODSKUNAME | 商品SKU名称 | nvarchar(300) | 300 | ✓ |  |
| 6 | FGOODID | 商品编码 | bigint | - | ✓ |  |
| 7 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 8 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 9 | FSALEUNIT | 单位 | int | - | ✓ |  |
| 10 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 11 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FBASEQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 14 | FDISCOUNTTAXPRICE | 折后含税单价 | decimal(23,10) | 23 | ✓ |  |
| 15 | FADJUSTFEEAMT | 手工调整金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FTOTALDISCOUNT | 系统优惠金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FDISCOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FPARTDISCOUNT | 整单分摊优惠金额 | decimal(23,10) | 23 | ✓ |  |
| 19 | FTAXRATE | 税率% | decimal(19,6) | 19 | ✓ |  |
| 20 | FTAXHEAD | 税额 | decimal(23,10) | 23 | ✓ |  |
| 21 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 22 | FBASECURRENCYAMT | 金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 23 | FBASECURRENCYTAXAMT | 价税合计本位币 | decimal(23,10) | 23 | ✓ |  |
| 24 | FTAXAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 25 | FRECORDSTATUS | 交易状态 | varchar(50) | 50 | ✓ |  |
| 26 | FSALEDEPID | 销售部门 | int | - | ✓ |  |
| 27 | FEXPUNIT | 行类型 | char(1) | 1 | ✓ |  |
| 28 | FEXPPERIOD | 保质期 | int | - | ✓ |  |
| 29 | FSERAILUNITID | 序列号单位 | int | - | ✓ |  |
| 30 | FISPRESENT | 赠品 | char(1) | 1 | ✓ |  |
| 31 | FSOURCESUBORDERNUM | 来源子订单号 | varchar(50) | 50 | ✓ |  |
| 32 | FPROMOTIONMATCHTYPE | 促销匹配类型 | varchar(20) | 20 | ✓ |  |
| 33 | FISFREEZE | 是否冻结 | char(1) | 1 | ✓ |  |
| 34 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 35 | FTAXCOMBINATION | 税组合 | int | - | ✓ |  |
| 36 | FDISCOUNTRATE | 折扣率% | decimal(19,6) | 19 | ✓ |  |
| 37 | FLOCALTAXAMOUNT | 税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 38 | FCLOSEREASON | 关闭原因 | varchar(36) | 36 | ✓ |  |
| 39 | FREASONDETAIL | 关闭原因描述 | nvarchar(255) | 255 | ✓ |  |
| 40 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 41 | FISHEADADD | 是否手工增加 | char(1) | 1 | ✓ |  |
| 42 | FSUITEID | 套餐编码 | int | - | ✓ |  |
| 43 | FSUITEQTY | 套餐数量 | decimal(23,10) | 23 | ✓ |  |
| 44 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 45 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 46 | FGOODNUMMID | 商品数字id | varchar(255) | 255 | ✓ |  |
| 47 | FGOODSKUNUMMID | 商品sku数字id | varchar(255) | 255 | ✓ |  |
| 48 | FREFUNDSTATUS | 退款货状态 | varchar(50) | 50 | ✓ |  |
| 49 | FCLOSESTATUS | 关闭状态 | char(1) | 1 | ✓ |  |
| 50 | FLOCKSTOCKSTATUS | 锁库状态 | char(1) | 1 | ✓ |  |
| 51 | FISCNSHIP | 菜鸟仓发货 | char(1) | 1 | ✓ |  |
| 52 | FSHIPTYPE | 发货仓类型 | varchar(20) | 20 | ✓ |  |
| 53 | FSTORECODE | 发货仓编码 | varchar(100) | 100 | ✓ |  |
| 54 | FIVJOINQTY | 关联发票数量 | decimal(23,10) | 23 | ✓ |  |
| 55 | FBASEIVJOINQTY | 关联发票基本数量 | decimal(23,10) | 23 | ✓ |  |
| 56 | FBASEJOINSTOCKOUTQTY | 已关联出库基本数量 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_NETORDERENTRY.FEntryID` ← `T_ECC_NETORDERENTRY_A.FENTRYID` （Reference_54）
  - `T_ECC_NETORDERENTRY.FEntryID` ← `T_ECC_NETORDERENTRY_O.FENTRYID` （Reference_55）
  - `T_ECC_NETORDERENTRY.FEntryID` ← `T_ECC_NETORDERENTRY_R.FENTRYID` （Reference_45）
  - `T_ECC_NETORDERENTRY.FEntryID` ← `T_ECC_NETORDERENTRY_DETAIL.FEntryID` （R_ECC_ORDER_ENTRY_EXE）
  - `T_ECC_NETORDERENTRY.FEntryID` ← `T_ECC_NETORDERENTRY_T.FENTRYID` （Reference_52）
- ⬇️ 引用（作为子表）：
  - `T_ECC_NETORDERENTRY.FID` → `T_ECC_NETORDER.FID` （R_ECC_ORDER_ENTRY）

### 4. `T_ECC_SHOP` — T_ECC_SHOP(网店管理表)

- 字段 **31** ｜ 相关表 5 ｜ ⬆️被引用(作为父表) 5 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_ECC_SHOPGYS.FEntryID; 被引用→T_ECC_SHOPMD.FEntryID; 被引用→T_ECC_SHOPWB.FEntryID; 被引用→T_ECC_SHOP_L.FID; 被引用→T_ECC_SHOPSTOCK.FID |
| 2 | FNUMBER | 编码 | varchar(30) | 30 | ✓ |  |
| 3 | FDESCRIPTION | 描述 | varchar(255) | 255 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 5 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 6 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 7 | FCREATORID | 创建人 | int | - | ✓ |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 9 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 10 | FSALEORGID | 对应销售组织 | int | - | ✓ |  |
| 11 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 12 | FSHOPTYPE | 网店类型 | varchar(20) | 20 | ✓ |  |
| 13 | FSHOPNAME | 店铺名称 | varchar(50) | 50 | ✓ |  |
| 14 | FSTARTDATE | 开通时间 | datetime | - |  |  |
| 15 | FSETTLEMENTCURRENCY | 结算币别 | int | - | ✓ |  |
| 16 | FCUSTOMERID | 对应客户 | int | - | ✓ |  |
| 17 | FTOKEN | 新普接入令牌 | nvarchar(400) | 400 | ✓ |  |
| 18 | FENTERADDRESS | 新普接入地址 | nvarchar(600) | 600 | ✓ |  |
| 19 | FSETTLEMENTORGID | 结算组织 | int | - | ✓ |  |
| 20 | FENABLEDOWN | 启用下载 | char(1) | 1 | ✓ |  |
| 21 | FISTBYZSHOP | 是否默认菜鸟接入网店 | char(1) | 1 | ✓ |  |
| 22 | FSHOPCUSTOMERCODE | 店铺商家编码 | varchar(50) | 50 | ✓ |  |
| 23 | FSERVICEMATERIALID | 运费对应服务物料 | int | - | ✓ |  |
| 24 | FLOGISTICSFILTERBYSTOCKORG | 按库存组织匹配物流公司 | char(1) | 1 | ✓ |  |
| 25 | FLOGISTICSFILTERBYNETSHOP | 按网店匹配物流公司 | char(1) | 1 | ✓ |  |
| 26 | FLOGISTICSFILTERBYAREASCOPE | 按配送区域范围匹配物流公司 | char(1) | 1 | ✓ |  |
| 27 | FLOGISTICSFILTERBYMATSCOPE | 按配送物料范围匹配物流公司 | char(1) | 1 | ✓ |  |
| 28 | FLOGISTICSFILTERBYFARE | 按最小运费匹配物流公司 | char(1) | 1 | ✓ |  |
| 29 | FBILLORGID | 收付款组织 | int | - | ✓ |  |
| 30 | FNICK | 昵称 | nvarchar(80) | 80 | ✓ |  |
| 31 | FTBYZJOINNETSHOPID | 菜鸟接入网店 | bigint | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_SHOP.FID` ← `T_ECC_SHOPGYS.FEntryID` （R_T_ECC_SHOP_GYS）
  - `T_ECC_SHOP.FID` ← `T_ECC_SHOPMD.FEntryID` （R_T_ECC_SHOP_MD）
  - `T_ECC_SHOP.FID` ← `T_ECC_SHOPWB.FEntryID` （R_T_ECC_SHOP_WB）
  - `T_ECC_SHOP.FID` ← `T_ECC_SHOP_L.FID` （R_ECC_SHOP_ECC_SHOP_L）
  - `T_ECC_SHOP.FID` ← `T_ECC_SHOPSTOCK.FID` （R_T_ECC_SHOP_STOCK）

### 5. `T_ECC_AFTERSALEORDER` — T_ECC_AFTERSALEORDER(售后申请单)

- 字段 **28** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_ECC_AFTERSALEORDER_C.FID; 被引用→T_ECC_AFTERSALEORDERENTRY_C.FID; 被引用→T_ECC_AFTERSALEORDERENTRY_S.FID; 被引用→T_ECC_AFTERSALEORDERENTRY.FID |
| 2 | FBILLNO | 单据编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FAPPLYDATE | 申请日期 | datetime | - |  |  |
| 4 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 5 | FSOURCESHOPID | 来源网店 | bigint | - | ✓ |  |
| 6 | FSOURCEAPPLYORDERNO | 来源申请单号 | nvarchar(60) | 60 | ✓ |  |
| 7 | FJOINBILLNO | 关联订单号 | nvarchar(80) | 80 | ✓ |  |
| 8 | FMEMBERID | 会员名称 | bigint | - | ✓ |  |
| 9 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 10 | FBUSINESSSTATUS | 售后状态 | char(1) | 1 | ✓ |  |
| 11 | FSALEORGID | 销售组织 | int | - | ✓ |  |
| 12 | FCUSTOMERID | 客户 | int | - | ✓ |  |
| 13 | FRECEIVEADDRESSID | 收货地址 | bigint | - | ✓ |  |
| 14 | FCREATORID | 创建人 | int | - | ✓ |  |
| 15 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 16 | FMODIFIERID | 最后修改人 | int | - | ✓ |  |
| 17 | FMODIFYDATE | 最后修改日期 | datetime | - |  |  |
| 18 | FAPPROVERID | 审批人 | int | - | ✓ |  |
| 19 | FAPPROVEDATE | 审批时间 | datetime | - |  |  |
| 20 | FONLINECREATEDATE | 线上创建时间 | datetime | - |  |  |
| 21 | FONLINEMODIFYDATE | 线上修改时间 | datetime | - |  |  |
| 22 | FREFUNDSTATUS | 退款状态 | char(1) | 1 | ✓ |  |
| 23 | FSOURCEORDERNUM | 来源订单号 | nvarchar(80) | 80 | ✓ |  |
| 24 | FCHECKSTATUS | 对账状态 | char(1) | 1 | ✓ |  |
| 25 | FREFUNDUSERID | 退款人 | int | - | ✓ |  |
| 26 | FINFORMREFUNDDATE | 退款时间 | datetime | - |  |  |
| 27 | FREFUNDREASON | 售后原因 | nvarchar(2000) | 2000 |  |  |
| 28 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_AFTERSALEORDER.FID` ← `T_ECC_AFTERSALEORDER_C.FID` （Reference_39）
  - `T_ECC_AFTERSALEORDER.FID` ← `T_ECC_AFTERSALEORDERENTRY_C.FID` （Reference_42）
  - `T_ECC_AFTERSALEORDER.FID` ← `T_ECC_AFTERSALEORDERENTRY_S.FID` （Reference_43）
  - `T_ECC_AFTERSALEORDER.FID` ← `T_ECC_AFTERSALEORDERENTRY.FID` （R_ECC_AFTORDER_ENTRY）

### 6. `T_ECC_NETORDER` — T_ECC_NETORDER(订单管理)

- 字段 **50** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_ECC_NETORDERLOGISTICENTRY.FID; 被引用→T_ECC_NETORDERENTRY.FID; 被引用→T_ECC_NETORDER_F.FID; 被引用→T_ECC_NETORDER_C.FID |
| 2 | FNETORDERSOURCE | 来源网店 | bigint | - | ✓ |  |
| 3 | FBILLNO | 订单编号 | nvarchar(60) | 60 | ✓ |  |
| 4 | FNETORDERDATE | 订单日期 | datetime | - |  |  |
| 5 | FUSERTEL | 联系电话 | varchar(100) | 100 | ✓ |  |
| 6 | FUSERREMARKS | 买家备注 | nvarchar(1000) | 1000 | ✓ |  |
| 7 | FTOTALTAXAMT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 8 | FTOTALFARE | 运费 | decimal(23,10) | 23 | ✓ |  |
| 9 | FDISCOUNTFEE | 整单优惠金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FRECEIVEAMT | 应支付金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FBALANCE | 已到帐金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FSETTLEMENTCURRENCY | 结算币别 | int | - | ✓ |  |
| 13 | FPAYMODE | 支付方式 | char(1) | 1 | ✓ |  |
| 14 | FISINVOICE | 是否开票 | char(1) | 1 | ✓ |  |
| 15 | FINVOICETYPE | 发票类型 | char(1) | 1 | ✓ |  |
| 16 | FINVOICETITLE | 抬头 | nvarchar(500) | 500 | ✓ |  |
| 17 | FINVOICECONTENT | 发票内容 | nvarchar(1000) | 1000 | ✓ |  |
| 18 | FDELIVERDATE | 送货时间 | datetime | - |  |  |
| 19 | FUSERLOGISTICS | 物流方式 | bigint | - | ✓ |  |
| 20 | FDELIVERTIMEFRAME | 送货时段 | char(1) | 1 | ✓ |  |
| 21 | FRECEIVERADDRESSSELF | 自提地址 | varchar(100) | 100 | ✓ |  |
| 22 | FSHOPSALEORGID | 网店对应销售组织 | int | - | ✓ |  |
| 23 | FERPCUSTOMERID | 对应ERP客户 | int | - | ✓ |  |
| 24 | FSOURCEORDERNUM | 来源订单号 | varchar(500) | 500 | ✓ |  |
| 25 | FCREATORID | 创建人 | int | - | ✓ |  |
| 26 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 27 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 28 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 29 | FNETORDERMODIFYDATE | 线上订单修改日期 | datetime | - |  |  |
| 30 | FBASECURRENCY | 本位币 | int | - | ✓ |  |
| 31 | FPAYAMT | 已支付金额 | decimal(23,10) | 23 | ✓ |  |
| 32 | FISCONTAINTAX | 是否含税 | char(1) | 1 | ✓ |  |
| 33 | FCOMMISSIONFEE | 交易佣金 | decimal(23,10) | 23 | ✓ |  |
| 34 | FCODFEE | 货到付款服务费 | decimal(23,10) | 23 | ✓ |  |
| 35 | FCOUPONSAMOUNT | 优惠券抵扣金额 | decimal(23,10) | 23 | ✓ |  |
| 36 | FSCOREAMOUNT | 积分券抵扣金额 | decimal(23,10) | 23 | ✓ |  |
| 37 | FYFXID | 运费险订单号 | varchar(50) | 50 | ✓ |  |
| 38 | FYFXAMT | 运费险 | decimal(23,10) | 23 | ✓ |  |
| 39 | FISINCLOUDYFX | 是否包含运费险 | char(1) | 1 | ✓ |  |
| 40 | FWAITPAYAMT | 待支付金额 | decimal(23,10) | 23 | ✓ |  |
| 41 | FNETORDERSTATUS | 交易状态 | varchar(50) | 50 | ✓ |  |
| 42 | FCREDITCARDFEE | 信用卡费 | decimal(23,10) | 23 | ✓ |  |
| 43 | FUSERNAME | 会员名称 | bigint | - | ✓ |  |
| 44 | FRECEIVERADDRESS | 收货地址 | bigint | - | ✓ |  |
| 45 | FTOTALDISCOUNTAMOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 46 | FTOTALTAXAMOUNT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 47 | FTOTALAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 48 | FTOTALBASECURRENCYAMT | 金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 49 | FTOTALBASECURRENCYTAXAMT | 价税合计本位币 | decimal(23,10) | 23 | ✓ |  |
| 50 | FSETTLEMENTORGID | 结算组织 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_NETORDER.FID` ← `T_ECC_NETORDERLOGISTICENTRY.FID` （R_ECC_ORDER_LENTRY）
  - `T_ECC_NETORDER.FID` ← `T_ECC_NETORDERENTRY.FID` （R_ECC_ORDER_ENTRY）
  - `T_ECC_NETORDER.FID` ← `T_ECC_NETORDER_F.FID` （R_ECC_ORDER_F）
  - `T_ECC_NETORDER.FID` ← `T_ECC_NETORDER_C.FID` （R_ECC_ORDER_C）

### 7. `T_MMC_INTEGRALRULE` — T_MMC_INTEGRALRULE( 会员积分规则)

- 字段 **16** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK; 被引用→T_MMC_INTEGRALCALCCOND.FID; 被引用→T_MMC_INTEGRALORG.FID; 被引用→T_MMC_INTEGRALCALCRULE.FID; 被引用→T_MMC_INTEGRALRULE_L.FID |
| 2 | FNUMBER | 编码 | varchar(50) | 50 | ✓ |  |
| 3 | FMEMBERTYPEID | 会员种类 | bigint | - | ✓ |  |
| 4 | FVALIDBEGINDATE | 有效期开始 | datetime | - |  |  |
| 5 | FVALIDENDDATE | 有效期结束 | datetime | - |  |  |
| 6 | FAWARDTYPEID | 积分奖励活动 | nvarchar(36) | 36 | ✓ |  |
| 7 | FPRIORITY | 优先级别 | int | - | ✓ |  |
| 8 | FCALMODE | 积分赠送方式 | char(1) | 1 | ✓ |  |
| 9 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 10 | FACCOUNTTYPEID | 积分账户类型ID | bigint | - | ✓ |  |
| 11 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 12 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 13 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 14 | FCREATORID | 创建人 | int | - | ✓ |  |
| 15 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 16 | FMODIFYDATE | 修改日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MMC_INTEGRALRULE.FID` ← `T_MMC_INTEGRALCALCCOND.FID` （Reference_68）
  - `T_MMC_INTEGRALRULE.FID` ← `T_MMC_INTEGRALORG.FID` （Reference_69）
  - `T_MMC_INTEGRALRULE.FID` ← `T_MMC_INTEGRALCALCRULE.FID` （Reference_70）
  - `T_MMC_INTEGRALRULE.FID` ← `T_MMC_INTEGRALRULE_L.FID` （Reference_67）

### 8. `T_MMC_MARKETINGISSUE` — T_MMC_MARKETINGISSUE(营销卷发放表)

- 字段 **3** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_MMC_MARKETINGISSUE_L.FID; 被引用→T_MMC_MARKETINGISSUEMENTRY.FID; 被引用→T_MMC_MARKETINGISSUETENTRY.FID; 被引用→T_MMC_MARKETINGISSUEYENTRY.FID |
| 2 | FCREATORID | 发放人 | int | - | ✓ |  |
| 3 | FCREATEDATE | 发放日期 | datetime | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MMC_MARKETINGISSUE.FID` ← `T_MMC_MARKETINGISSUE_L.FID` （Reference_88）
  - `T_MMC_MARKETINGISSUE.FID` ← `T_MMC_MARKETINGISSUEMENTRY.FID` （Reference_85）
  - `T_MMC_MARKETINGISSUE.FID` ← `T_MMC_MARKETINGISSUETENTRY.FID` （Reference_84）
  - `T_MMC_MARKETINGISSUE.FID` ← `T_MMC_MARKETINGISSUEYENTRY.FID` （Reference_83）

### 9. `T_ECC_MEMBER` — T_ECC_MEMBER(会员档案)

- 字段 **45** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_ECC_MEMBER_L.FID; 被引用→T_MMC_MEMBERACCOUNT.FID; 被引用→T_ECC_MEMBERADDRESS.FID |
| 2 | FGLOBALID | 全网会员ID | bigint | - | ✓ | FK→T_MMC_GLOBALMEMBER.FGLOBALID |
| 3 | FALIPAYID | 支付宝ID | varchar(50) | 50 | ✓ |  |
| 4 | FFALIPAYACCOUNT | 支付宝帐号 | varchar(255) | 255 | ✓ |  |
| 5 | FEMAIL | 邮件地址 | varchar(255) | 255 | ✓ |  |
| 6 | FSHOP | 网店 | bigint | - | ✓ |  |
| 7 | FNUMBER | 会员编码 | nvarchar(30) | 30 | ✓ |  |
| 8 | FPHONE | 电话 | varchar(100) | 100 |  |  |
| 9 | FMOBILEPHONE | 手机 | varchar(100) | 100 |  |  |
| 10 | FSOURCECHANNELID | 来源渠道 | int | - | ✓ |  |
| 11 | FSOURCESTOREID | 来源门店 | int | - | ✓ |  |
| 12 | FSOURCECUSTID | 来源客户 | int | - | ✓ |  |
| 13 | FDOCUMENTSTATUS | 会员状态 | char(1) | 1 | ✓ |  |
| 14 | FMEMBERTYPEID | 会员种类 | bigint | - | ✓ |  |
| 15 | FMEMBERLEVELID | 会员等级 | bigint | - | ✓ |  |
| 16 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 17 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 18 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 19 | FCREATORID | 创建人 | int | - | ✓ |  |
| 20 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 21 | FMODIFIERID | 最后修改人 | int | - | ✓ |  |
| 22 | FMODIFYDATE | 最后修改日期 | datetime | - |  |  |
| 23 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 24 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 25 | FCARDTYPE | 证件类型 | varchar(36) | 36 |  |  |
| 26 | FCARDNO | 证件号码 | nvarchar(50) | 50 |  |  |
| 27 | FSEX | 性别 | varchar(36) | 36 |  |  |
| 28 | FADDRESS | 住址 | nvarchar(255) | 255 |  |  |
| 29 | FBIRTHDATE | 出生日期 | datetime | - |  |  |
| 30 | FQQ | QQ | varchar(60) | 60 | ✓ |  |
| 31 | FMEMBERSOURCE | 会员来源 | varchar(10) | 10 | ✓ |  |
| 32 | FSALERID | 业务员 | varchar(36) | 36 | ✓ |  |
| 33 | FAGEID | 年龄段 | varchar(36) | 36 | ✓ |  |
| 34 | FBODYSHAPESID | 身形 | varchar(36) | 36 | ✓ |  |
| 35 | FEXERCISEFREQUENCYID | 锻炼频度 | varchar(36) | 36 | ✓ |  |
| 36 | FBRUISEHISTORY | 受伤史 | nvarchar(255) | 255 | ✓ |  |
| 37 | FCOUNTRYID | 国家 | int | - | ✓ |  |
| 38 | FREGIONID | 省份 | int | - | ✓ |  |
| 39 | FCITYID | 城市 | int | - | ✓ |  |
| 40 | FCOUNTYID | 区/县 | int | - | ✓ |  |
| 41 | FSTREETID | 街道/乡镇 | int | - | ✓ |  |
| 42 | FFULLADDRESS | 详细地址 | nvarchar(255) | 255 | ✓ |  |
| 43 | FINTERESTID | 会员喜好ID | nvarchar(500) | 500 | ✓ |  |
| 44 | FINTERESTNAME | 会员喜好名称 | nvarchar(500) | 500 | ✓ |  |
| 45 | FSHOPPINGGOODID | 购买产品型号 | varchar(100) | 100 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_MEMBER.FID` ← `T_ECC_MEMBER_L.FID` （Reference_33）
  - `T_ECC_MEMBER.FID` ← `T_MMC_MEMBERACCOUNT.FID` （Reference_65）
  - `T_ECC_MEMBER.FID` ← `T_ECC_MEMBERADDRESS.FID` （R_ECC_MEM_ADDRESS）
- ⬇️ 引用（作为子表）：
  - `T_ECC_MEMBER.FGLOBALID` → `T_MMC_GLOBALMEMBER.FGLOBALID` （Reference_58）
  - `T_ECC_MEMBER.FGLOBALID` → `T_MMC_GLOBALMEMBER.FGLOBALID` （Reference_62）

### 10. `T_ECC_PICKDELIVERY` — T_ECC_PICKDELIVERY(拣配单)

- 字段 **50** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 调度ID | int | - | ✓ | PK; 被引用→T_ECC_PICKUPRECORDS.FID; 被引用→T_ECC_PICKDELIVERY_E.FID; 被引用→T_ECC_PICKDELIVERYENTRY.FID |
| 2 | FBILLNO | 拣发货任务号 | nvarchar(100) | 100 | ✓ |  |
| 3 | FLOGISTICSTYPEID | 物流公司 | bigint | - | ✓ |  |
| 4 | FUSERLOGISTICSID | 要求物流方式 | bigint | - | ✓ |  |
| 5 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 6 | FMEMBERID | 会员名称 | bigint | - | ✓ |  |
| 7 | FRECEIVEADDRESSID | 收货地址 | bigint | - | ✓ |  |
| 8 | FSTATUS | 关闭状态 | char(1) | 1 | ✓ |  |
| 9 | FPACKAGENO | 包裹号 | nvarchar(30) | 30 | ✓ |  |
| 10 | FCREATORID | 创建人 | int | - | ✓ |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FPRINTERID | 打印人 | int | - | ✓ |  |
| 13 | FPRINTDATE | 打印日期 | datetime | - |  |  |
| 14 | FISFREEZE | 是否冻结 | char(1) | 1 | ✓ |  |
| 15 | FISSTART | 启动拣货波次 | char(1) | 1 | ✓ |  |
| 16 | FPRINTNUMBER | 打印波次号 | nvarchar(30) | 30 | ✓ |  |
| 17 | FISPICKING | 拣货处理 | char(1) | 1 | ✓ |  |
| 18 | FISPRINTPICKINGBILL | 打印拣货单 | char(1) | 1 | ✓ |  |
| 19 | FISPRINTPACKINGBILL | 打印出货单 | char(1) | 1 | ✓ |  |
| 20 | FPICKINGPRINTCOUNT | 拣货单打印次数 | int | - | ✓ |  |
| 21 | FDEVILVERYPRINTCOUNT | 出货单打印次数 | int | - | ✓ |  |
| 22 | FISPRINTWAYBILL | 打印物流单 | char(1) | 1 | ✓ |  |
| 23 | FWAYBILLPRINTCOUNT | 物流单打印次数 | int | - | ✓ |  |
| 24 | FNETORDERSOURCE | 来源网店 | bigint | - | ✓ |  |
| 25 | FSELLERREMARK | 卖家备注 | nvarchar(1000) | 1000 | ✓ |  |
| 26 | FLOGISTICNUM | 物流单号 | varchar(50) | 50 | ✓ |  |
| 27 | FINSPECTIONSTATUS | 验货状态 | char(1) | 1 | ✓ |  |
| 28 | FWEIGHSTATUS | 称重状态 | char(1) | 1 | ✓ |  |
| 29 | FSUTTLEWEIGHT | 净重 | decimal(23,10) | 23 | ✓ |  |
| 30 | FGROSSWEIGHT | 毛重 | decimal(23,10) | 23 | ✓ |  |
| 31 | FACTUALFARE | 实际运费 | decimal(23,10) | 23 | ✓ |  |
| 32 | FORDERFARE | 订单运费 | decimal(23,10) | 23 | ✓ |  |
| 33 | FISCREATESTOCKOUT | 是否生成出库单 | char(1) | 1 | ✓ |  |
| 34 | FIsUploadingStatus | 是否上传状态 | char(1) | 1 | ✓ |  |
| 35 | FINSPECTIONERID | 验货人 | int | - | ✓ |  |
| 36 | FINSPECTIONDATE | 验货日期 | datetime | - |  |  |
| 37 | FWEIGHERID | 称重人 | int | - | ✓ |  |
| 38 | FCREATEOUTSTOCKDATE | 出库单生成日期 | datetime | - |  |  |
| 39 | FWEIGHDATE | 称重日期 | datetime | - |  |  |
| 40 | FSTATUSUPLOADINGDATE | 发货上传日期 | datetime | - |  |  |
| 41 | FBIGPEN | 大头笔信息(作废) | nvarchar(50) | 50 | ✓ |  |
| 42 | FISEXPRESSBILL | 是否电子面单(作废) | char(1) | 1 | ✓ |  |
| 43 | FSENDERADDRESSID | 发货地址 | bigint | - | ✓ |  |
| 44 | FPRINTTYPE | 打印类型 | char(1) | 1 | ✓ |  |
| 45 | FBUSINESSSTATUS | 业务状态 | char(1) | 1 | ✓ |  |
| 46 | FALLOCATIONSTATUS | 库存分配状态 | char(1) | 1 | ✓ |  |
| 47 | FSUMQTY | 数量合计 | decimal(23,10) | 23 | ✓ |  |
| 48 | FSUMAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 49 | FSUMSEQ | 分录数合计 | int | - | ✓ |  |
| 50 | FWEIGHTUNITID | 重量单位ID | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_PICKDELIVERY.FID` ← `T_ECC_PICKUPRECORDS.FID` （R_ECC_PICKING_UP）
  - `T_ECC_PICKDELIVERY.FID` ← `T_ECC_PICKDELIVERY_E.FID` （Reference_53）
  - `T_ECC_PICKDELIVERY.FID` ← `T_ECC_PICKDELIVERYENTRY.FID` （Reference_49）

### 11. `T_MMC_INTEGRALECGRULE` — T_MMC_INTEGRALECGRULE(会员积分兑换规则)

- 字段 **14** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK; 被引用→T_MMC_INTEGRALECGRULE_L.FID; 被引用→T_MMC_INTEGRALECGRULEENTRY.FID; 被引用→T_MMC_INTEGRALECGRULEORG.FID |
| 2 | FNUMBER | 编码 | varchar(50) | 50 | ✓ |  |
| 3 | FMEMBERTYPEID | 会员种类 | bigint | - | ✓ |  |
| 4 | FVALIDBEGINDATE | 有效期开始 | datetime | - |  |  |
| 5 | FVALIDENDDATE | 有效期结束 | datetime | - |  |  |
| 6 | FPRIORITY | 优先级别 | int | - | ✓ |  |
| 7 | FACCOUNTTYPEID | 积分账户类型ID | bigint | - | ✓ |  |
| 8 | FCREATEORGID | 创建组织 | int | - | ✓ |  |
| 9 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 10 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 11 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 12 | FCREATORID | 创建人 | int | - | ✓ |  |
| 13 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 14 | FMODIFYDATE | 修改日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MMC_INTEGRALECGRULE.FID` ← `T_MMC_INTEGRALECGRULE_L.FID` （Reference_71）
  - `T_MMC_INTEGRALECGRULE.FID` ← `T_MMC_INTEGRALECGRULEENTRY.FID` （Reference_72）
  - `T_MMC_INTEGRALECGRULE.FID` ← `T_MMC_INTEGRALECGRULEORG.FID` （Reference_73）

### 12. `T_MMC_PREDEPOSIT_BILL` — T_MMC_PREDEPOSIT_BILL(会员预存单)

- 字段 **16** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键FID | bigint | - | ✓ | PK; 被引用→T_MMC_PREDEPOSIT_DETAIL.FID; 被引用→T_MMC_ORGSCOPE.FID; 被引用→T_MMC_PREDEPOSIT_BILL_L.FID |
| 2 | FBILLNO | 编码 | varchar(30) | 30 | ✓ |  |
| 3 | FMEMBERCARDID | 会员卡号 | bigint | - | ✓ |  |
| 4 | FORDERSOURCE | 原始交易编码 | varchar(50) | 50 | ✓ |  |
| 5 | FMEMBER | 会员账户 | bigint | - | ✓ |  |
| 6 | FORG | 组织 | int | - | ✓ |  |
| 7 | FPREDEPOSITDATETIME | 预存时间 | datetime | - |  |  |
| 8 | FPREDEPOSITRULE | 会员预存款规则 | int | - | ✓ |  |
| 9 | FREMAIN | 主账户余额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FPREDEPOSITAMOUNT | 预存金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FPREDEPOSITACCOUNT | 预存账户 | bigint | - | ✓ |  |
| 12 | FGIFTACCOUNTREMAIN | 赠送账户金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 14 | FPREDEPOSITACCOUNTSCORE | 预存积分账户 | bigint | - | ✓ |  |
| 15 | FAWARDCASH | 本次奖励金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FAWARDSCORE | 本次奖励积分 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MMC_PREDEPOSIT_BILL.FID` ← `T_MMC_PREDEPOSIT_DETAIL.FID` （Reference_82）
  - `T_MMC_PREDEPOSIT_BILL.FID` ← `T_MMC_ORGSCOPE.FID` （Reference_83）
  - `T_MMC_PREDEPOSIT_BILL.FID` ← `T_MMC_PREDEPOSIT_BILL_L.FID` （Reference_72）

### 13. `T_ECC_AFTERSALEORDERENTRY` — T_ECC_AFTERSALEORDERENTRY(售后申请单明细)

- 字段 **36** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; FK→T_ECC_AFTERSALEORDER.FID |
| 2 | FENTRYID | 分录主键 | int | - | ✓ | PK; 被引用→T_ECC_AFTERSALEORDERENTRY_C.FENTRYID; 被引用→T_ECC_AFTERSALEORDERENTRY_S.FENTRYID |
| 3 | FEXCHANGEFLAG | 退换货方向 | char(1) | 1 | ✓ |  |
| 4 | FGOODSKUNAME | 网店商品SKU | nvarchar(300) | 300 | ✓ |  |
| 5 | FGOODSID | 商品编码 | bigint | - | ✓ |  |
| 6 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 7 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 8 | FUNITID | 单位 | int | - | ✓ |  |
| 9 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 11 | FBASEQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FENTRYSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 13 | FENTRYBUSINESSSTATUS | 售后状态 | char(1) | 1 | ✓ |  |
| 14 | FAFTERSALEREASON | 售后原因 | nvarchar(60) | 60 | ✓ |  |
| 15 | FREASONDESCRIPTION | 原因描述 | nvarchar(255) | 255 | ✓ |  |
| 16 | FSUGGESION | 处理意见 | nvarchar(255) | 255 | ✓ |  |
| 17 | FMAPURL | 图片URL | nvarchar(200) | 200 | ✓ |  |
| 18 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 19 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 20 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 | ✓ |  |
| 21 | FOWNERID | 货主 | int | - | ✓ |  |
| 22 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 23 | FSERIALUNITID | 序列号单位 | int | - | ✓ |  |
| 24 | FSERIALQTY | 序列号单位数量 | decimal(23,10) | 23 | ✓ |  |
| 25 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 |  |  |
| 26 | FLOT | 批号 | int | - | ✓ |  |
| 27 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 28 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 29 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 30 | FKEEPERID | 保管者 | int | - | ✓ |  |
| 31 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 32 | FBOMID | BOM版本 | int | - | ✓ |  |
| 33 | FPROJECTNO | 项目编号 | varchar(50) | 50 |  |  |
| 34 | FMTONO | 计划跟踪号 | varchar(255) | 255 |  |  |
| 35 | FISPRESENT | 赠品 | char(1) | 1 | ✓ |  |
| 36 | FSOURCEORDERNUM | B2C来源订单号 | nvarchar(500) | 500 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_AFTERSALEORDERENTRY.FENTRYID` ← `T_ECC_AFTERSALEORDERENTRY_C.FENTRYID` （Reference_40）
  - `T_ECC_AFTERSALEORDERENTRY.FENTRYID` ← `T_ECC_AFTERSALEORDERENTRY_S.FENTRYID` （Reference_41）
- ⬇️ 引用（作为子表）：
  - `T_ECC_AFTERSALEORDERENTRY.FID` → `T_ECC_AFTERSALEORDER.FID` （R_ECC_AFTORDER_ENTRY）

### 14. `T_ECC_SUITE` — T_ECC_SUITE(套件清单)

- 字段 **23** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK; 被引用→T_ECC_SUITE_L.FID; 被引用→T_ECC_SUITEMATERIALS.FID |
| 2 | FMASTERID | MasterID | int | - | ✓ |  |
| 3 | FNUMBER | 套件编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 5 | FFORBIDSTATUS | 启用状态 | char(1) | 1 | ✓ |  |
| 6 | FCREATEORGID | 创建组织ID | int | - | ✓ |  |
| 7 | FUSEORGID | 使用组织ID | int | - | ✓ |  |
| 8 | FSPECIFICATION | 规格型号 | nvarchar(50) | 50 | ✓ |  |
| 9 | FSUITETYPE | 套件类型 | char(1) | 1 | ✓ |  |
| 10 | FPRICE | 套件价格 | decimal(23,10) | 23 | ✓ |  |
| 11 | FUNITID | 计量单位ID | int | - | ✓ |  |
| 12 | FHAVETAX | 含税 | char(1) | 1 | ✓ |  |
| 13 | FCURRENCYID | 币别ID | int | - | ✓ |  |
| 14 | FCREATORID | 创建人ID | int | - | ✓ |  |
| 15 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 16 | FMODIFIERID | 最后修改人ID | int | - | ✓ |  |
| 17 | FMODIFYDATE | 最后修改日期 | datetime | - |  |  |
| 18 | FAPPROVERID | 审核人ID | int | - | ✓ |  |
| 19 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 20 | FSUITECODE | 套件条码 | varchar(50) | 50 | ✓ |  |
| 21 | FSUITEGROUPID | 套件分类ID | int | - | ✓ | FK→T_ECC_SUITE_GROUP.FID |
| 22 | FSALEPRICEID | 销售价目表ID | int | - | ✓ |  |
| 23 | FRALATEMATERIALID | 关联物料 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_SUITE.FID` ← `T_ECC_SUITE_L.FID` （Reference_5）
  - `T_ECC_SUITE.FID` ← `T_ECC_SUITEMATERIALS.FID` （Reference_7）
- ⬇️ 引用（作为子表）：
  - `T_ECC_SUITE.FSUITEGROUPID` → `T_ECC_SUITE_GROUP.FID` （Reference_4）

### 15. `T_ECC_ADDRESS` — T_ECC_ADDRESS(收货地址)

- 字段 **17** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_ECC_ADDRESS_L.FID; 被引用→T_ECC_MEMBERADDRESS.FADDRESS |
| 2 | FRECEIVEPERSON | 收货人 | nvarchar(80) | 80 | ✓ |  |
| 3 | FREGIONID | 省市 | bigint | - | ✓ |  |
| 4 | FCITYID | 城市 | bigint | - | ✓ |  |
| 5 | FCOUNTYID | 区/县 | bigint | - | ✓ |  |
| 6 | FSTREET | 街道/乡镇 | bigint | - | ✓ |  |
| 7 | FPOSTCODE | 邮政编码 | varchar(20) | 20 | ✓ |  |
| 8 | FADDRESS | 街道地址 | nvarchar(1000) | 1000 | ✓ |  |
| 9 | FTELE | 电话号码 | nvarchar(100) | 100 | ✓ |  |
| 10 | FMOBILE | 手机号码 | nvarchar(100) | 100 | ✓ |  |
| 11 | FFULLADDRESS | 收货地址 | nvarchar(1000) | 1000 | ✓ |  |
| 12 | FCOUNTRY | 国家 | bigint | - | ✓ |  |
| 13 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 14 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 15 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 16 | FCREATORID | 创建人 | int | - | ✓ |  |
| 17 | FADDRESSSOURCE | 地址来源 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_ADDRESS.FID` ← `T_ECC_ADDRESS_L.FID` （Reference_34）
  - `T_ECC_ADDRESS.FID` ← `T_ECC_MEMBERADDRESS.FADDRESS` （R_ECC_MEMBER_ADD_ADD）

### 16. `T_ECC_GOODS` — T_ECC_GOODS(商品)

- 字段 **12** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_ECC_GOODS_L.FID; 被引用→T_ECC_GOODSKU.FID |
| 2 | FNUMBER | 商品编码 | varchar(80) | 80 |  |  |
| 3 | FCUSNUMBER | 商家编码 | varchar(255) | 255 | ✓ |  |
| 4 | FAPPROVESTATUS | 商品上传后的状态 | char(1) | 1 | ✓ |  |
| 5 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 7 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 8 | FNETSHOPID | 网店名称 | bigint | - | ✓ |  |
| 9 | FNUMIID | 商品ID | varchar(80) | 80 | ✓ |  |
| 10 | FNSITEMMODIFYDATE | 网店商品修改日期 | datetime | - |  |  |
| 11 | FMATERIALID | 物料编码[废弃] | int | - | ✓ |  |
| 12 | FUNIT | 计量单位[废弃] | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_GOODS.FID` ← `T_ECC_GOODS_L.FID` （R_T_ECC_GOODS_L）
  - `T_ECC_GOODS.FID` ← `T_ECC_GOODSKU.FID` （R_T_ECC_GOODS_SKU）

### 17. `T_ECC_LOGISTICSAREA` — T_ECC_LOGISTICSAREA(物流区域类别)

- 字段 **5** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(36) | 36 | ✓ | PK; 被引用→T_ECC_LOGISTICSAREADETAIL.FTYPEID; 被引用→T_ECC_LOGISTICSAREA_L.FID |
| 2 | FPARENTID | 上级类别 | varchar(36) | 36 | ✓ |  |
| 3 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | FSEQ | 显示顺序 | int | - | ✓ |  |
| 5 | FISSYSPRESET | 系统预置 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_LOGISTICSAREA.FID` ← `T_ECC_LOGISTICSAREADETAIL.FTYPEID` （R_ECC_LOGISTICS_TYPE）
  - `T_ECC_LOGISTICSAREA.FID` ← `T_ECC_LOGISTICSAREA_L.FID` （R_T_ECC_LOGISTICSATYPE_L）

### 18. `T_ECC_SHOPPINGTYPE` — T_ECC_SHOPPINGTYPE(物流方式)

- 字段 **3** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_ECC_ShippingTypeEntry.FID; 被引用→T_ECC_SHOPPINGTYPE_L.FID |
| 2 | FNUMBER | 编码 | varchar(30) | 30 | ✓ |  |
| 3 | FISPRESET | 预置数据 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_SHOPPINGTYPE.FID` ← `T_ECC_ShippingTypeEntry.FID` （R_T_ECC_SHOPPINGTYPE_E）
  - `T_ECC_SHOPPINGTYPE.FID` ← `T_ECC_SHOPPINGTYPE_L.FID` （R_T_ECC_SHOPPINGTYPE_L）

### 19. `T_ECC_SUITE_GROUP` — T_ECC_SUITE_GROUP(套件分类)

- 字段 **7** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 套件分类主键ID | int | - | ✓ | PK; 被引用→T_ECC_SUITE_GROUP_L.FID; 被引用→T_ECC_SUITE.FSUITEGROUPID |
| 2 | FNUMBER | 套件分类编码 | nvarchar(50) | 50 | ✓ |  |
| 3 | FGROUPID | 对应单据编号 | varchar(36) | 36 | ✓ |  |
| 4 | FPARENTID | 父项ID | int | - | ✓ |  |
| 5 | FFULLPARENTID | 父项全称 | varchar(500) | 500 | ✓ |  |
| 6 | FLEFT | 左边距 | int | - | ✓ |  |
| 7 | FRIGHT | 右边距 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_SUITE_GROUP.FID` ← `T_ECC_SUITE_GROUP_L.FID` （Reference_6）
  - `T_ECC_SUITE_GROUP.FID` ← `T_ECC_SUITE.FSUITEGROUPID` （Reference_4）

### 20. `T_MMC_INTEGRALAWARD` — T_MMC_INTEGRALAWARD(会员积分奖励单)

- 字段 **19** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_MMC_INTEGRALAWARD_L.FID; 被引用→T_MMC_INTEGRALAWARDENTRY.FID |
| 2 | FBillNO | 编码 | varchar(50) | 50 | ✓ |  |
| 3 | FMEMBERID | 会员 | bigint | - | ✓ |  |
| 4 | FCARDID | 卡号 | bigint | - | ✓ |  |
| 5 | FACCOUNTTYPEID | 积分账户 | bigint | - | ✓ |  |
| 6 | FORGID | 积分组织 | int | - | ✓ |  |
| 7 | FTRADEDATE | 交易时间 | datetime | - |  |  |
| 8 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 9 | FAMOUNT | 交易总额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FAWARDTYPEID | 积分奖励活动 | nvarchar(36) | 36 | ✓ |  |
| 11 | FINTEGRALRULEID | 积分奖励规则 | bigint | - | ✓ |  |
| 12 | FISAUTOMATCHRULE | 是否自动匹配积分奖励规则 | char(1) | 1 | ✓ |  |
| 13 | FAWARDINTEGRAL | 本次奖励积分 | decimal(23,10) | 23 | ✓ |  |
| 14 | FSOURCEORDER | 原始交始单编码 | varchar(50) | 50 | ✓ |  |
| 15 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 16 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 17 | FCREATORID | 创建人 | int | - | ✓ |  |
| 18 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 19 | FMODIFYDATE | 修改日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MMC_INTEGRALAWARD.FID` ← `T_MMC_INTEGRALAWARD_L.FID` （Reference_76）
  - `T_MMC_INTEGRALAWARD.FID` ← `T_MMC_INTEGRALAWARDENTRY.FID` （Reference_77）

### 21. `T_MMC_INTEGRALEXCHANGE` — T_MMC_INTEGRALEXCHANGE(会员积分兑换单)

- 字段 **16** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_MMC_INTEGRALEXCHANGE_L.FID; 被引用→T_MMC_INTEGRALEXCHANGEENTRY.FID |
| 2 | FBillNO | 编码 | varchar(50) | 50 | ✓ |  |
| 3 | FMEMBERID | 会员 | bigint | - | ✓ |  |
| 4 | FCARDID | 卡号 | bigint | - | ✓ |  |
| 5 | FACCOUNTTYPEID | 兑换账户 | bigint | - | ✓ |  |
| 6 | FEXCHANGEORGID | 兑换组织 | int | - | ✓ |  |
| 7 | FEXCHANGEDATE | 兑换时间 | datetime | - |  |  |
| 8 | FCURRENTINTEGRAL | 当前积分 | decimal(23,10) | 23 | ✓ |  |
| 9 | FCOSTINTEGRAL | 本次消耗积分 | decimal(23,10) | 23 | ✓ |  |
| 10 | FECGRULEID | 积分兑换规则 | bigint | - | ✓ |  |
| 11 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 12 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 13 | FCREATORID | 创建人 | int | - | ✓ |  |
| 14 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 15 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 16 | FSOURCEORDER | 原始交始单编码 | varchar(50) | 50 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MMC_INTEGRALEXCHANGE.FID` ← `T_MMC_INTEGRALEXCHANGE_L.FID` （Reference_74）
  - `T_MMC_INTEGRALEXCHANGE.FID` ← `T_MMC_INTEGRALEXCHANGEENTRY.FID` （Reference_75）

### 22. `T_ECC_LOGISTICSAREADETAIL` — T_ECC_LOGISTICSAREADETAIL(物流区域)

- 字段 **8** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | FDETAILID | bigint | - | ✓ | 被引用→T_ECC_LOGISTICSAREADETAIL_L.FDETAILID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FTYPEID | 类别 | varchar(36) | 36 | ✓ | FK→T_ECC_LOGISTICSAREA.FID |
| 4 | FSEQ | 显示顺序 | int | - | ✓ |  |
| 5 | FISSYSPRESET | 系统预置 | char(1) | 1 | ✓ |  |
| 6 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 7 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 8 | FPARENTID | 上级区域 | bigint | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_LOGISTICSAREADETAIL.FDETAILID` ← `T_ECC_LOGISTICSAREADETAIL_L.FDETAILID` （R_T_ECC_LOGISTICSDT_L）
- ⬇️ 引用（作为子表）：
  - `T_ECC_LOGISTICSAREADETAIL.FTYPEID` → `T_ECC_LOGISTICSAREA.FID` （R_ECC_LOGISTICS_TYPE）

### 23. `T_ECC_NETORDERENTRY_DETAIL` — T_ECC_NETORDERENTRY_DETAIL(订单管理执行信息)

- 字段 **34** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailID | 执行主键 | int | - | ✓ | 被引用→T_ECC_NETORDER_SERIALNUMBER.FDetailID |
| 2 | FEntryID | 分录主键 | int | - | ✓ | FK→T_ECC_NETORDERENTRY.FEntryID |
| 3 | FDetailSeq | 序号 | int | - | ✓ |  |
| 4 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 | ✓ |  |
| 5 | FOWNERID | 货主 | int | - | ✓ |  |
| 6 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 7 | FDETAILSTOCKID | 仓库 | int | - | ✓ |  |
| 8 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 9 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FEXECUBASEQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FSERIALQTY | 序列号单位数量 | decimal(23,10) | 23 | ✓ |  |
| 12 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 |  |  |
| 13 | FLOT | 批号 | int | - | ✓ |  |
| 14 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 15 | FEXPIRYDATE | 有效期至 | datetime | - |  |  |
| 16 | FEXECUSTATUS | 执行状态 | varchar(20) | 20 | ✓ |  |
| 17 | FISOUTSTOCK | 缺货 | char(1) | 1 | ✓ |  |
| 18 | FLOGISTICMODE | 物流公司 | bigint | - | ✓ |  |
| 19 | FLOGISTICNUM | 物流单号 | varchar(50) | 50 | ✓ |  |
| 20 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 21 | FKEEPERID | 保管者 | int | - | ✓ |  |
| 22 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 23 | FBOMID | BOM版本 | int | - | ✓ |  |
| 24 | FPROJECTNO | 项目编号 | varchar(50) | 50 |  |  |
| 25 | FMTONO | 计划跟踪号 | varchar(255) | 255 |  |  |
| 26 | FISLOCK | 冻结 | char(1) | 1 | ✓ |  |
| 27 | FCLOSESTATUS | 关闭状态 | char(1) | 1 | ✓ |  |
| 28 | FLOCKSTOCKSTATUS | 锁库状态 | char(1) | 1 | ✓ |  |
| 29 | FBASECURRENCYTAXAMT | 价税合计本位币 | decimal(23,10) | 23 | ✓ |  |
| 30 | FTAXAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 31 | FDETAILPROCESSSTATUS | 执行明细线下处理状态 | char(1) | 1 | ✓ |  |
| 32 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 33 | FBASECURRENCYAMT | 金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 34 | FBASEJOINSTOCKOUTQTY | 已关联出库基本数量 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_NETORDERENTRY_DETAIL.FDetailID` ← `T_ECC_NETORDER_SERIALNUMBER.FDetailID` （R_ECC_ORDER_ENT_EXE_SN）
- ⬇️ 引用（作为子表）：
  - `T_ECC_NETORDERENTRY_DETAIL.FEntryID` → `T_ECC_NETORDERENTRY.FEntryID` （R_ECC_ORDER_ENTRY_EXE）

### 24. `T_ECC_NETORDERLOGISTICENTRY` — T_ECC_NETORDERLOGISTICENTRY(物流跟踪)

- 字段 **16** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | int | - | ✓ | 被引用→T_ECC_NETORDERTRACEENTRY.FENTRYID |
| 2 | FID | FID | int | - | ✓ | PK; FK→T_ECC_NETORDER.FID |
| 3 | FLOGISTICMODE | 物流公司 | bigint | - | ✓ |  |
| 4 | FLOGISTICNUM | 物流单号 | varchar(50) | 50 | ✓ |  |
| 5 | FFARE | 运费 | decimal(23,10) | 23 | ✓ |  |
| 6 | FLASTUPDATETIME | 物流信息最后更新时间 | datetime | - |  |  |
| 7 | FSUTTLEWEIGHT | 净重 | decimal(23,10) | 23 | ✓ |  |
| 8 | FGROSSWEIGHT | 毛重 | decimal(23,10) | 23 | ✓ |  |
| 9 | FDELIVERYTIME | 上传发货时间 | datetime | - |  |  |
| 10 | FWEIGHTUNITID | 重量单位ID | int | - | ✓ |  |
| 11 | FSCHEDULENO | 拣配单号 | nvarchar(80) | 80 |  |  |
| 12 | FINSPECTIONDATE | 验货日期 | datetime | - |  |  |
| 13 | FWEIGHDATE | 称重日期 | datetime | - |  |  |
| 14 | FCREATEOUTSTOCKDATE | 出库单生成日期 | datetime | - |  |  |
| 15 | FSCHEDULEID | 拣配单ID | int | - | ✓ |  |
| 16 | FPRINTDATE | 打印日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_NETORDERLOGISTICENTRY.FEntryID` ← `T_ECC_NETORDERTRACEENTRY.FENTRYID` （Reference_35）
- ⬇️ 引用（作为子表）：
  - `T_ECC_NETORDERLOGISTICENTRY.FID` → `T_ECC_NETORDER.FID` （R_ECC_ORDER_LENTRY）

### 25. `T_ECC_SHOPSTOCK` — T_ECC_SHOPSTOCK(内部配送网络)

- 字段 **18** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | bigint | - | ✓ | 被引用→T_ECC_SHOPDISTRIBUTIONRULE.FEntryID |
| 2 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_SHOP.FID |
| 3 | FSEQ | FSEQ | int | - | ✓ |  |
| 4 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 5 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 6 | FENABLEINVSYNC | 启用库存同步 | char(1) | 1 | ✓ |  |
| 7 | FSYNCPERCENT | 同步比例 | decimal(19,6) | 19 | ✓ |  |
| 8 | FSENDERNAME | 发件人信息&名称[作废] | nvarchar(50) | 50 | ✓ |  |
| 9 | FCOMPANYNAME | 发件人信息&单位名称[作废] | nvarchar(50) | 50 | ✓ |  |
| 10 | FSENDERADDRESS | 发件人信息&寄件地址[作废] | nvarchar(255) | 255 | ✓ |  |
| 11 | FTELEPHONE | 发件人信息&联系电话[作废] | nvarchar(50) | 50 | ✓ |  |
| 12 | FZIPCODE | 发件人信息&邮政编码[作废] | nvarchar(50) | 50 | ✓ |  |
| 13 | FCARRYADDRESS | 自提地址 | bigint | - | ✓ |  |
| 14 | FSENDADDRESS | 发货地址 | bigint | - | ✓ |  |
| 15 | FRETURNADDRESS | 退货地址 | bigint | - | ✓ |  |
| 16 | FISSUPPORTCARRY | 是否支持自提 | char(1) | 1 | ✓ |  |
| 17 | FISENABLE | 启用 | char(1) | 1 | ✓ |  |
| 18 | FTRANSTYPE | 流转类型 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_SHOPSTOCK.FEntryID` ← `T_ECC_SHOPDISTRIBUTIONRULE.FEntryID` （R_T_ECC_SHOPDIST_MA）
- ⬇️ 引用（作为子表）：
  - `T_ECC_SHOPSTOCK.FID` → `T_ECC_SHOP.FID` （R_T_ECC_SHOP_STOCK）

### 26. `T_MMC_BALANCEDETAILENTRY` — T_MMC_BALANCEDETAILENTRY(会员余额明细分录表)

- 字段 **10** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FENTRYID | bigint | - | ✓ | PK; 被引用→T_MMC_BALANCEDETAILENTRY_L.FENTRYID |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_MMC_BALANCEDETAIL.FID |
| 3 | FMAINCOST | 主账户发生额 | decimal(23,10) | 23 | ✓ |  |
| 4 | FPRESENTCOST | 赠送账户发生额 | decimal(23,10) | 23 | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 7 | FSOURCETYPE | 来源单据类型 | nvarchar(50) | 50 | ✓ |  |
| 8 | FSOURCEID | 来源单据ID | bigint | - | ✓ |  |
| 9 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 10 | FACTION | 操作类型 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MMC_BALANCEDETAILENTRY.FENTRYID` ← `T_MMC_BALANCEDETAILENTRY_L.FENTRYID` （Reference_79）
- ⬇️ 引用（作为子表）：
  - `T_MMC_BALANCEDETAILENTRY.FID` → `T_MMC_BALANCEDETAIL.FID` （Reference_78）

### 27. `T_ECC_ACCOUNT` — T_ECC_ACCOUNT(B2C电商费用项目)

- 字段 **16** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_ECC_ACCOUNT_L.FID |
| 2 | FNUMBER | 编码 | varchar(80) | 80 | ✓ |  |
| 3 | FACCOUNTID | 费用科目编号 | varchar(80) | 80 | ✓ |  |
| 4 | FACCOUNTCODE | 费用科目编码 | varchar(80) | 80 | ✓ |  |
| 5 | FACCOUNTTYPE | 费用科目类型 | int | - | ✓ |  |
| 6 | FRELATEDORDER | 是否订单相关 | char(1) | 1 | ✓ |  |
| 7 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 8 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 9 | FSYSACCOUNTID | 系统费用项目ID | int | - | ✓ |  |
| 10 | FPLATETYPE | 平台类型 | varchar(20) | 20 | ✓ |  |
| 11 | FCREATORID | 创建人 | int | - | ✓ |  |
| 12 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 13 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 14 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 15 | FAUDITOR | 审核人 | int | - | ✓ |  |
| 16 | FAUDITDATE | 审核日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_ACCOUNT.FID` ← `T_ECC_ACCOUNT_L.FID` （R_ECC_ACCOUNT_L）

### 28. `T_ECC_BALANCEOFPROJECT` — T_ECC_BALANCEOFPROJECT(收支项目)

- 字段 **18** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_ECC_BALANCEOFPROJECT_L.FID |
| 2 | FNUMBER | 项目编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FNAME | 项目名称 | nvarchar(255) | 255 | ✓ |  |
| 4 | FACCOUNTBILLTYPEID | 对应账单单据类型 | varchar(36) | 36 | ✓ |  |
| 5 | FPURPOSEID | 对应收付款用途 | int | - | ✓ |  |
| 6 | FBUSINESSTYPE | 业务类型 | char(1) | 1 | ✓ |  |
| 7 | FCONTACTUNITTYPE | 对应往来单位类型 | varchar(36) | 36 | ✓ |  |
| 8 | FCONTACTUNIT | 对应往来单位 | int | - | ✓ |  |
| 9 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 10 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 11 | FISSYSPRESET | 系统预置 | char(1) | 1 | ✓ |  |
| 12 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 13 | FCREATORID | 创建人 | int | - | ✓ |  |
| 14 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 15 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 16 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 17 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 18 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_BALANCEOFPROJECT.FID` ← `T_ECC_BALANCEOFPROJECT_L.FID` （Reference_89）

### 29. `T_ECC_BILLS` — T_ECC_BILLS(账务清单)

- 字段 **37** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_ECC_BILLS_L.FID |
| 2 | FBILLNO | 账单编号 | nvarchar(80) | 80 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FBILLDATE | 账单日期 | datetime | - |  |  |
| 5 | FSHOPID | 来源网店 | bigint | - | ✓ |  |
| 6 | FITEMID | 收支项目 | int | - | ✓ |  |
| 7 | FRECEIVEAMT | 收入金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FPAYAMT | 支出金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FSOURCEBILLNUM | 来源账单号 | varchar(80) | 80 | ✓ |  |
| 10 | FTID | 关联来源订单号 | varchar(80) | 80 | ✓ |  |
| 11 | FRID | 关联来源售后单号 | varchar(80) | 80 | ✓ |  |
| 12 | FDID | 关联来源提现单号 | varchar(80) | 80 | ✓ |  |
| 13 | FASSORDERBILLNO | 关联B2C订单号 | varchar(80) | 80 |  |  |
| 14 | FASSRETURNBILLNO | 关联售后单号 | varchar(80) | 80 |  |  |
| 15 | FDRAWBILLNO | 关联提现单号 | varchar(80) | 80 |  |  |
| 16 | FBILLACCOUNTID | 我方银行账号 | int | - |  |  |
| 17 | FBILLORGID | 收付款组织 | int | - | ✓ |  |
| 18 | FSETORGID | 结算组织 | int | - | ✓ |  |
| 19 | FSALORGID | 销售组织 | int | - | ✓ |  |
| 20 | FCSTYPE | 往来单位类型 | varchar(36) | 36 | ✓ |  |
| 21 | FCSID | 往来单位 | int | - | ✓ |  |
| 22 | FSETCURRENCY | 结算币别 | int | - | ✓ |  |
| 23 | FBASECURRENCY | 本位币 | int | - | ✓ |  |
| 24 | FEXCHANGETYPEID | 汇率类型 | int | - | ✓ |  |
| 25 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 26 | FBILLSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 27 | FVERIFYSTATUS | 对账状态 | char(1) | 1 | ✓ |  |
| 28 | FASSAMT | 已关联收付款金额 | decimal(23,10) | 23 | ✓ |  |
| 29 | FPURPOSEID | 对应收付款用途 | int | - | ✓ |  |
| 30 | FPAYCHANNEL | 支付渠道 | varchar(20) | 20 | ✓ |  |
| 31 | FBUSINESSTYPE | 业务类型 | varchar(20) | 20 | ✓ |  |
| 32 | FCREATORID | 创建人 | int | - | ✓ |  |
| 33 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 34 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 35 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 36 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 37 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_BILLS.FID` ← `T_ECC_BILLS_L.FID` （Reference_92）

### 30. `T_ECC_CARRYADDRESS` — T_ECC_CARRYADDRESS(自提地址)

- 字段 **23** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_ECC_CARRYADDRESS_L.FID |
| 2 | FADDRESSTYPE | 地址类型 | int | - | ✓ |  |
| 3 | FCONTACT | 联系人 | nvarchar(30) | 30 | ✓ |  |
| 4 | FTELE | 联系电话 | varchar(20) | 20 | ✓ |  |
| 5 | FCOUNTRYID | 国家 | bigint | - | ✓ |  |
| 6 | FREGIONID | 省市 | bigint | - | ✓ |  |
| 7 | FCITYID | 城市 | bigint | - | ✓ |  |
| 8 | FCOUNTYID | 区县 | bigint | - | ✓ |  |
| 9 | FSTREETID | 街道/乡镇 | bigint | - | ✓ |  |
| 10 | FCODE | 邮编 | varchar(20) | 20 | ✓ |  |
| 11 | FDETAILADDRESS | 详细地址 | nvarchar(200) | 200 | ✓ |  |
| 12 | FPRINTADDRESS | 打印地址 | nvarchar(500) | 500 | ✓ |  |
| 13 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 14 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 15 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 16 | FCREATORID | 创建人 | int | - | ✓ |  |
| 17 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 18 | FMODIFIERID | 最后修改人 | int | - | ✓ |  |
| 19 | FMODIFYDATE | 最后修改日期 | datetime | - |  |  |
| 20 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 21 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 22 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 23 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_CARRYADDRESS.FID` ← `T_ECC_CARRYADDRESS_L.FID` （R_ECC_CARRYADDRESS_L）

### 31. `T_ECC_DELIVERY` — T_ECC_DELIVERY(发货管理)

- 字段 **21** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 发货任务ID | int | - | ✓ | PK; 被引用→T_ECC_DELIVERYENTRY.FID |
| 2 | FBILLNO | 发货任务号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FISPRINTWAYBILL | 打印物流单 | char(1) | 1 | ✓ |  |
| 4 | FWAYBILLPRINTCOUNT | 物流单打印次数 | int | - | ✓ |  |
| 5 | FLOGISTICSTYPEID | 物流公司 | bigint | - | ✓ |  |
| 6 | FSENDERNAME | 寄件人姓名 | nvarchar(50) | 50 | ✓ |  |
| 7 | FCOMPANYNAME | 单位名称 | nvarchar(50) | 50 | ✓ |  |
| 8 | FSENDERADDRESS | 寄件地址 | nvarchar(255) | 255 | ✓ |  |
| 9 | FTELEPHONE | 寄件人联系电话 | nvarchar(50) | 50 | ✓ |  |
| 10 | FSENDERZIPCODE | 寄件邮编 | nvarchar(50) | 50 | ✓ |  |
| 11 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 12 | FMEMBERID | 会员名称 | bigint | - | ✓ |  |
| 13 | FRECEIVEADDRESSID | 收货地址 | bigint | - | ✓ |  |
| 14 | FPACKAGENO | 包裹号 | nvarchar(30) | 30 | ✓ |  |
| 15 | FPRINTNUMBER | 打印波次号 | nvarchar(30) | 30 | ✓ |  |
| 16 | FCREATORID | 创建人 | int | - | ✓ |  |
| 17 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 18 | FCOMPLETERID | 完成人 | int | - | ✓ |  |
| 19 | FCOMPLETEDATE | 完成日期 | datetime | - |  |  |
| 20 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 21 | FISFREEZE | 是否冻结 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_DELIVERY.FID` ← `T_ECC_DELIVERYENTRY.FID` （Reference_51）

### 32. `T_ECC_DISTRIBUTOR` — T_ECC_DISTRIBUTOR(网上分销商)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_ECC_DISTRIBUTOR_L.FID |
| 2 | FNUMBER | 编码 | varchar(80) | 80 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FCREATORID | 创建人 | int | - | ✓ |  |
| 6 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 7 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 9 | FSHOPID | 网店ID | bigint | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_DISTRIBUTOR.FID` ← `T_ECC_DISTRIBUTOR_L.FID` （R_ECC_DISTRIBUTOR_L）

### 33. `T_ECC_LOG` — T_ECC_LOG(平台交互日志表)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_ECC_LOGENTRY.FID |
| 2 | FSHOPID | 网店 | bigint | - | ✓ |  |
| 3 | FOPRTYPE | 操作类型 | char(1) | 1 |  |  |
| 4 | FOPRBEGIN | 开始时间 | datetime | - |  |  |
| 5 | FOPREND | 结束时间 | datetime | - |  |  |
| 6 | FCREATORID | 操作人 | int | - | ✓ |  |
| 7 | FOPROBJ | 操作对象 | char(1) | 1 | ✓ |  |
| 8 | FLOGTIME | 记录时间 | datetime | - |  |  |
| 9 | FREMARK | 描述 | nvarchar(2000) | 2000 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_LOG.FID` ← `T_ECC_LOGENTRY.FID` （R_ECC_LOG_LOGEN）

### 34. `T_ECC_MEMBERLEVEL` — T_ECC_MEMBERLEVEL(会员等级)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | bigint | - | ✓ | PK; 被引用→T_ECC_MEMBERLEVEL_L.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 6 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 7 | FISSYSPRESET | 系统预置 | char(1) | 1 | ✓ |  |
| 8 | FMEMBERTYPEID | 会员种类 | bigint | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_MEMBERLEVEL.FID` ← `T_ECC_MEMBERLEVEL_L.FID` （Reference_32）

### 35. `T_ECC_MEMBERTYPE` — T_ECC_MEMBERTYPE(会员种类)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | bigint | - | ✓ | PK; 被引用→T_ECC_MEMBERTYPE_L.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FFORBIDDERID | 禁用人 | int | - | ✓ |  |
| 6 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 7 | FISSYSPRESET | 系统预置 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_MEMBERTYPE.FID` ← `T_ECC_MEMBERTYPE_L.FID` （Reference_31）

### 36. `T_ECC_ORDERBILLPROCESS` — T_ECC_ORDERBILLPROCESS(订单集中处理平台)

- 字段 **17** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 订单处理平台ID | int | - | ✓ | PK; 被引用→T_ECC_ORDERBILLPROCESSENTRY.FID |
| 2 | FSOURCEORDERNUM | 来源订单号 | nvarchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 订单编号 | nvarchar(30) | 30 | ✓ |  |
| 4 | FNETORDERSOURCE | 订单来源 | bigint | - | ✓ |  |
| 5 | FNETORDERDATE | 订单日期 | datetime | - |  |  |
| 6 | FUSERREMARKS | 买家备注 | nvarchar(255) | 255 | ✓ |  |
| 7 | FSHOPSALEORGID | 网店对应销售组织 | int | - | ✓ |  |
| 8 | FISBILLOUTSTOCK | 是否缺货 | char(1) | 1 | ✓ |  |
| 9 | FMEMBERID | 会员名称 | bigint | - | ✓ |  |
| 10 | FRECEIVERADDRESS | 收货地址 | bigint | - | ✓ |  |
| 11 | FISCARRY | 是否自提 | char(1) | 1 | ✓ |  |
| 12 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 13 | FISFREEZE | 是否冻结 | char(1) | 1 | ✓ |  |
| 14 | FCREATORID | 创建人 | int | - | ✓ |  |
| 15 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 16 | FCOMPLETERID | 完成人 | int | - | ✓ |  |
| 17 | FCOMPLETEDATE | 完成日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_ORDERBILLPROCESS.FID` ← `T_ECC_ORDERBILLPROCESSENTRY.FID` （Reference_48）

### 37. `T_ECC_ORDERLOG` — T_ECC_ORDERLOG(订单操作日志)

- 字段 **13** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_ECC_ORDERLOG_L.FID |
| 2 | FORDERNO | B2C订单编号 | nvarchar(60) | 60 | ✓ |  |
| 3 | FORDERID | B2C订单ID | int | - | ✓ |  |
| 4 | FSOURCEORDERNO | 来源订单号 | varchar(500) | 500 | ✓ |  |
| 5 | FBILLNAME | 单据名称 | char(1) | 1 | ✓ |  |
| 6 | FORDERBILLNO | 单据编号 | nvarchar(200) | 200 | ✓ |  |
| 7 | FOPERATENAME | 操作名称 | nvarchar(60) | 60 | ✓ |  |
| 8 | FOPERATEDESCRIPTION | 操作描述 | nvarchar(2000) | 2000 | ✓ |  |
| 9 | FOPERATOR | 操作用户 | int | - | ✓ |  |
| 10 | FOPERATETIME | 操作时间 | datetime | - | ✓ |  |
| 11 | FORGANIZATION | 当前组织 | int | - | ✓ |  |
| 12 | FIPADDRESS | IP地址 | varchar(60) | 60 | ✓ |  |
| 13 | FMACHINENAME | 机器名称 | nvarchar(60) | 60 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_ORDERLOG.FID` ← `T_ECC_ORDERLOG_L.FID` （Reference_95）

### 38. `T_ECC_PICKING` — T_ECC_PICKING(拣货管理)

- 字段 **25** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 拣货任务ID | int | - | ✓ | PK; 被引用→T_ECC_PICKINGENTRY.FID |
| 2 | FBILLNO | 拣货任务号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FISPRINTPICKINGBILL | 打印拣货单 | char(1) | 1 | ✓ |  |
| 4 | FISPRINTPACKINGBILL | 打印出货单 | char(1) | 1 | ✓ |  |
| 5 | FPICKINGPRINTCOUNT | 拣货单打印次数 | int | - | ✓ |  |
| 6 | FDEVILVERYPRINTCOUNT | 出货单打印次数 | int | - | ✓ |  |
| 7 | FLOGISTICSTYPEID | 物流公司 | bigint | - | ✓ |  |
| 8 | FSENDERNAME | 寄件人姓名 | nvarchar(50) | 50 | ✓ |  |
| 9 | FCOMPANYNAME | 单位名称 | nvarchar(50) | 50 | ✓ |  |
| 10 | FSENDERADDRESS | 寄件地址 | nvarchar(255) | 255 | ✓ |  |
| 11 | FTELEPHONE | 寄件人联系电话 | nvarchar(50) | 50 | ✓ |  |
| 12 | FSENDERZIPCODE | 寄件邮编 | nvarchar(50) | 50 | ✓ |  |
| 13 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 14 | FISPICKING | 拣货处理 | char(1) | 1 | ✓ |  |
| 15 | FISSTART | 启动拣货波次 | char(1) | 1 | ✓ |  |
| 16 | FMEMBERID | 会员名称 | bigint | - | ✓ |  |
| 17 | FRECEIVEADDRESSID | 收货地址 | bigint | - | ✓ |  |
| 18 | FPACKAGENO | 包裹号 | nvarchar(30) | 30 | ✓ |  |
| 19 | FPRINTNUMBER | 打印波次号 | nvarchar(30) | 30 | ✓ |  |
| 20 | FCREATORID | 创建人 | int | - | ✓ |  |
| 21 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 22 | FCOMPLETERID | 完成人 | int | - | ✓ |  |
| 23 | FCOMPLETEDATE | 完成日期 | datetime | - |  |  |
| 24 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 25 | FISFREEZE | 是否冻结 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_PICKING.FID` ← `T_ECC_PICKINGENTRY.FID` （Reference_50）

### 39. `T_ECC_SELFMANAGEMENT` — T_ECC_SELFMANAGEMENT(自提管理)

- 字段 **20** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 自提任务ID | int | - | ✓ | PK; 被引用→T_ECC_SELFMANAGEMENTENTRY.FID |
| 2 | FBILLNO | 自提任务号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FORDERBILLNUMBER | 订单号 | nvarchar(60) | 60 | ✓ |  |
| 4 | FSELFNUMBER | 自提码 | nvarchar(50) | 50 | ✓ |  |
| 5 | FISPICKING | 拣货处理 | char(1) | 1 | ✓ |  |
| 6 | FISPRINTPICKINGBILL | 打印拣货单 | char(1) | 1 | ✓ |  |
| 7 | FISPRINTPACKINGBILL | 打印出货单 | char(1) | 1 | ✓ |  |
| 8 | FPICKINGPRINTCOUNT | 拣货单打印次数 | int | - | ✓ |  |
| 9 | FDEVILVERYPRINTCOUNT | 出货单打印次数 | int | - | ✓ |  |
| 10 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 11 | FMEMBERID | 会员名称 | int | - | ✓ |  |
| 12 | FSELFADDRESSID | 自提地址 | int | - | ✓ |  |
| 13 | FORDERID | 订单ID | int | - | ✓ |  |
| 14 | FSELFSTATUS | 自提状态 | char(1) | 1 | ✓ |  |
| 15 | FCREATORID | 创建人 | int | - | ✓ |  |
| 16 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 17 | FCOMPLETERID | 完成人 | int | - | ✓ |  |
| 18 | FCOMPLETEDATE | 完成日期 | datetime | - |  |  |
| 19 | FISFREEZE | 是否冻结 | char(1) | 1 | ✓ |  |
| 20 | FNETORDERSOURCE | 来源网店 | bigint | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_SELFMANAGEMENT.FID` ← `T_ECC_SELFMANAGEMENTENTRY.FID` （Reference_37）

### 40. `T_ECC_SHIPPINGTYPEPT` — T_ECC_SHIPPINGTYPEPT(平台物流方式)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_ECC_SHIPPINGTYPEPT_L.FID |
| 2 | FSHOPTYPE | 网店类型 | varchar(30) | 30 | ✓ |  |
| 3 | FNUMBER | 编码 | varchar(30) | 30 | ✓ |  |
| 4 | FNETSHOPID | 网店 | bigint | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_ECC_SHIPPINGTYPEPT.FID` ← `T_ECC_SHIPPINGTYPEPT_L.FID` （R_T_ECC_SHIPPINGTYPEPT_L）

### 41. `T_MMC_BALANCEDETAIL` — T_MMC_BALANCEDETAIL(会员余额明细表)

- 字段 **16** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_MMC_BALANCEDETAILENTRY.FID |
| 2 | FMEMBERID | 会员 | bigint | - | ✓ |  |
| 3 | FCARDID | 会员卡号 | bigint | - | ✓ |  |
| 4 | FACCOUNTTYPEID | 账户名称 | bigint | - | ✓ |  |
| 5 | FMAINAMOUNT | 主账户原始发生额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FMAINBALANCE | 主账户可用余额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FPRESENTAMOUNT | 赠送账户原始发生额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FPRESENTBALANCE | 赠送账户可用余额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FVALIDPERIOD | 有效期类型 | char(1) | 1 | ✓ |  |
| 10 | FBEGINDATE | 有效期始 | datetime | - |  |  |
| 11 | FENDDATE | 有效期至 | datetime | - |  |  |
| 12 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 13 | FCREATORID | 创建人 | int | - | ✓ |  |
| 14 | FBILLSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 15 | FSOURCETYPE | 来源单据类型 | nvarchar(50) | 50 | ✓ |  |
| 16 | FSOURCEID | 来源单据ID | bigint | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MMC_BALANCEDETAIL.FID` ← `T_MMC_BALANCEDETAILENTRY.FID` （Reference_78）

### 42. `T_MMC_BALANCERECORDS` — T_MMC_BALANCERECORDS(会员余额流水表)

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_MMC_BALANCERECORDS_L.FID |
| 2 | FMEMBERID | 会员 | bigint | - | ✓ |  |
| 3 | FCARDID | 会员卡号 | bigint | - | ✓ |  |
| 4 | FACCOUNTTYPEID | 账户名称 | bigint | - | ✓ |  |
| 5 | FTRANTYPE | 事务类型 | varchar(36) | 36 | ✓ |  |
| 6 | FAMOUNT | 发生额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FCREATETIME | 发生时间 | datetime | - |  |  |
| 8 | FSOURCEORDER | 原始单号 | varchar(50) | 50 | ✓ |  |
| 9 | FACTION | 操作类型 | char(1) | 1 | ✓ |  |
| 10 | FVALIDITY | 有效期验证 | char(1) | 1 | ✓ |  |
| 11 | FACCOUNTTYPETYPE | 账户类型类型 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MMC_BALANCERECORDS.FID` ← `T_MMC_BALANCERECORDS_L.FID` （Reference_80）

### 43. `T_MMC_MARKETING` — T_MMC_MARKETING(营销卷)

- 字段 **27** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; 被引用→T_MMC_MARKETING_L.FID |
| 2 | FNUMBER | 营销卷编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FMARKETINGTYPE | 营销卷类型 | varchar(20) | 20 | ✓ |  |
| 4 | FMARKETINGKIND | 营销卷种类 | varchar(20) | 20 | ✓ |  |
| 5 | FSTARTTIME | 有效期始 | datetime | - | ✓ |  |
| 6 | FENDTIME | 有效期至 | datetime | - | ✓ |  |
| 7 | FCOMPILEORGID | 编制组织 | int | - | ✓ |  |
| 8 | FPRESENTPRODUCTID | 赠送产品ID | bigint | - | ✓ |  |
| 9 | FONEROLLPRODUCTQTY | 单卷商品数量 | bigint | - | ✓ |  |
| 10 | FONEROLLPRODUCTAMOUNT | 单卷商品价值 | decimal(23,10) | 23 | ✓ |  |
| 11 | FONEROLLAMOUNT | 单卷价值 | decimal(23,10) | 23 | ✓ |  |
| 12 | FMARKETINGROLLQTY | 营销卷发行总数量 | bigint | - | ✓ |  |
| 13 | FMARKETINGROLLAMOUNT | 营销卷发型总价值 | decimal(23,10) | 23 | ✓ |  |
| 14 | FMARKETINGSTATUS | 营销卷状态 | char(1) | 1 | ✓ |  |
| 15 | FMARKETINGSTARTEFFECTSTATUS | 营销卷生效状态 | char(1) | 1 | ✓ |  |
| 16 | FSETTLECURRID | 营销卷币别 | int | - | ✓ |  |
| 17 | FUNITID | 计量单位 | int | - | ✓ |  |
| 18 | FBASEUNITID | 基本计量单位 | int | - | ✓ |  |
| 19 | FBASEQTY | 基本单位数量 | decimal(23,10) | 23 | ✓ |  |
| 20 | FCREATORID | 创建人 | int | - | ✓ |  |
| 21 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 22 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 23 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 24 | FFORBIDID | 禁用用户 | int | - | ✓ |  |
| 25 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |
| 26 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 27 | FAPPROVERDATE | 审核日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MMC_MARKETING.FID` ← `T_MMC_MARKETING_L.FID` （Reference_82）

### 44. `T_MMC_MEMBERACCOUNTTYPE` — T_MMC_MEMBERACCOUNTTYPE(会员账户类型)

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 会员账户类型ID | bigint | - | ✓ | PK; 被引用→T_MMC_MEMBERACCOUNTTYPE_L.FID |
| 2 | FNUMBER | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FPRESENTID | 账户表现 | char(1) | 1 | ✓ |  |
| 4 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 5 | FREMAINPRECISION | 账户余额精度 | int | - | ✓ |  |
| 6 | FVALIDPERIOD | 有效期管理 | char(1) | 1 | ✓ |  |
| 7 | FSUPPORTGIFT | 支持赠送账户 | char(1) | 1 | ✓ |  |
| 8 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 9 | FVALIDDAYS | 有效期天数 | int | - |  |  |
| 10 | FISSYSPRESET | 系统预设 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MMC_MEMBERACCOUNTTYPE.FID` ← `T_MMC_MEMBERACCOUNTTYPE_L.FID` （Reference_71）

### 45. `T_MMC_MEMBERPRIVILEGE` — T_MMC_MEMBERPRIVILEGE(会员特权)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK; 被引用→T_MMC_MEMBERPRIVILEGE_L.FID |
| 2 | FNUMBER | 编码 | varchar(50) | 50 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |
| 7 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 8 | FMODIFYDATE | 修改日期 | datetime | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MMC_MEMBERPRIVILEGE.FID` ← `T_MMC_MEMBERPRIVILEGE_L.FID` （Reference_66）

### 46. `T_MMC_PREDEPOSITRULE` — T_MMC_PREDEPOSITRULE(会员预存款规则)

- 字段 **16** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_MMC_PREDEPOSITRULE_L.FID |
| 2 | FNUMBER | 编码 | varchar(30) | 30 | ✓ |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 5 | FORG | 组织 | int | - | ✓ |  |
| 6 | FMEMBERTYPE | 会员种类 | int | - | ✓ |  |
| 7 | FSTARTDATE | 有效期始 | datetime | - |  |  |
| 8 | FENDDATE | 有效期止 | datetime | - |  |  |
| 9 | FPREDEPOSITACCOUNT | 预存款账户 | int | - | ✓ |  |
| 10 | FCASHGIVING | 赠送金额 | char(1) | 1 | ✓ |  |
| 11 | FSCOREGIVING | 赠送积分 | char(1) | 1 | ✓ |  |
| 12 | FCASHGIVINGTYPE | 赠送金额类型 | char(1) | 1 | ✓ |  |
| 13 | FSCOREGIVINGTYPE | 赠送积分类型 | char(1) | 1 | ✓ |  |
| 14 | FINMAINACCOUNT | 存入主账户 | char(1) | 1 | ✓ |  |
| 15 | FLEVEL | 优先级 | int | - | ✓ |  |
| 16 | FINMAINACCOUNTSCORE | 积分是否存入主账户 | char(1) | 1 | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_MMC_PREDEPOSITRULE.FID` ← `T_MMC_PREDEPOSITRULE_L.FID` （Reference_73）

### 47. `T_ECC_AFTERSALEORDERENTRY_C` — T_ECC_AFTERSALEORDERENTRY_C(售后申请单明细--财务信息)

- 字段 **17** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; FK→T_ECC_AFTERSALEORDER.FID |
| 2 | FENTRYID | 分录主键 | int | - | ✓ | PK; FK→T_ECC_AFTERSALEORDERENTRY.FENTRYID |
| 3 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 4 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 5 | FACTPRICE | 净价 | decimal(23,10) | 23 | ✓ |  |
| 6 | FDISCOUNTRATE | 折扣率 | decimal(19,6) | 19 | ✓ |  |
| 7 | FDISCOUNTAMT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FTAXCOMBINATION | 税组合 | int | - | ✓ |  |
| 9 | FENTRYTAXRATE | 税率 | decimal(19,6) | 19 | ✓ |  |
| 10 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FALLAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 13 | FRETURNAMT | 应退款金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FTAXAMOUNT_LC | 税额（本位币） | decimal(23,10) | 23 | ✓ |  |
| 15 | FAMOUNT_LC | 金额（本位币） | decimal(23,10) | 23 | ✓ |  |
| 16 | FALLAMOUNT_LC | 价税合计（本位币） | decimal(23,10) | 23 | ✓ |  |
| 17 | FRETURNAMT_LC | 应退款金额（本位币） | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_AFTERSALEORDERENTRY_C.FENTRYID` → `T_ECC_AFTERSALEORDERENTRY.FENTRYID` （Reference_40）
  - `T_ECC_AFTERSALEORDERENTRY_C.FID` → `T_ECC_AFTERSALEORDER.FID` （Reference_42）

### 48. `T_ECC_AFTERSALEORDERENTRY_S` — T_ECC_AFTERSALEORDERENTRY_S(售后申请单明细--反写累计信息表)

- 字段 **12** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; FK→T_ECC_AFTERSALEORDER.FID |
| 2 | FENTRYID | 分录主键ID | int | - | ✓ | PK; FK→T_ECC_AFTERSALEORDERENTRY.FENTRYID |
| 3 | FJOINSOURCEENTRYID | 关联来源申请单行ID | varchar(60) | 60 | ✓ |  |
| 4 | FJOINENTRYID | 关联订单行ID | int | - | ✓ |  |
| 5 | FSOURCEBILLTYPE | 源单单据类型 | varchar(36) | 36 | ✓ |  |
| 6 | FSOURCEBILLNO | 源单编号 | nvarchar(50) | 50 | ✓ |  |
| 7 | FJOINRETURNBASEQTY | 已关联退货基本数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FRETURNBASEQTY | 已退货基本数量 | decimal(23,10) | 23 | ✓ |  |
| 9 | FJOINORDERBASEQTY | 已关联补换货基本数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FORDERBASEQTY | 已补换货基本数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FHASRETURNAMT | 已退款金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FHASRETURNAMT_LC | 已退款金额（本位币） | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_AFTERSALEORDERENTRY_S.FENTRYID` → `T_ECC_AFTERSALEORDERENTRY.FENTRYID` （Reference_41）
  - `T_ECC_AFTERSALEORDERENTRY_S.FID` → `T_ECC_AFTERSALEORDER.FID` （Reference_43）

### 49. `T_ECC_MEMBERADDRESS` — T_ECC_MEMBERADDRESS(会员收获地址)

- 字段 **5** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_MEMBER.FID |
| 2 | FENTRYID | FEntryID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FADDRESS | 收货地址 | bigint | - | ✓ | FK→T_ECC_ADDRESS.FID |
| 5 | FASSOCIATETIME | 关联地址时间 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_MEMBERADDRESS.FID` → `T_ECC_MEMBER.FID` （R_ECC_MEM_ADDRESS）
  - `T_ECC_MEMBERADDRESS.FADDRESS` → `T_ECC_ADDRESS.FID` （R_ECC_MEMBER_ADD_ADD）

### 50. `T_MMC_GLOBALMEMBERACCOUNT` — T_MMC_GLOBALMEMBERACCOUNT(全网会员帐户信息)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录主键 | bigint | - | ✓ |  |
| 2 | FGLOBALID | 全网会员ID | bigint | - | ✓ | FK→T_MMC_GLOBALMEMBER.FGLOBALID |
| 3 | FACCOUNTTYPEID | 帐户类型 | int | - | ✓ |  |
| 4 | FMAINBALANCE | 主帐户余额 | decimal(23,10) | 23 | ✓ |  |
| 5 | FPRESENTBALANCE | 赠送帐户余额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_GLOBALMEMBERACCOUNT.FGLOBALID` → `T_MMC_GLOBALMEMBER.FGLOBALID` （Reference_60）
  - `T_MMC_GLOBALMEMBERACCOUNT.FGLOBALID` → `T_MMC_GLOBALMEMBER.FGLOBALID` （Reference_64）

### 51. `T_MMC_GLOBALMEMBER_L` — T_MMC_GLOBALMEMBER_L(全网会员多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | bigint | - | ✓ |  |
| 2 | FGLOBALID | 单头ID | bigint | - | ✓ | FK→T_MMC_GLOBALMEMBER.FGLOBALID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 全网会员名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_GLOBALMEMBER_L.FGLOBALID` → `T_MMC_GLOBALMEMBER.FGLOBALID` （Reference_57）
  - `T_MMC_GLOBALMEMBER_L.FGLOBALID` → `T_MMC_GLOBALMEMBER.FGLOBALID` （Reference_63）

### 52. `T_ECC_ACCOUNT_L` — T_ECC_ACCOUNT_L(B2C电商费用项目多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | int | - | ✓ |  |
| 2 | FID | 单头ID | int | - | ✓ | PK; FK→T_ECC_ACCOUNT.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_ACCOUNT_L.FID` → `T_ECC_ACCOUNT.FID` （R_ECC_ACCOUNT_L）

### 53. `T_ECC_ADDRESS_L` — T_ECC_ADDRESS_L(收货地址多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | bigint | - | ✓ |  |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_ECC_ADDRESS.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_ADDRESS_L.FID` → `T_ECC_ADDRESS.FID` （Reference_34）

### 54. `T_ECC_AFTERSALEORDER_C` — T_ECC_AFTERSALEORDER_C(售后申请单--财务信息表)

- 字段 **16** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_AFTERSALEORDER.FID |
| 2 | FSETTLEMENTORGID | 结算组织 | int | - | ✓ |  |
| 3 | FSETTLECURRID | 结算币别 | int | - | ✓ |  |
| 4 | FLOCALCURRID | 本位币 | int | - | ✓ |  |
| 5 | FISCONTAINTAX | 是否含税 | char(1) | 1 | ✓ |  |
| 6 | FTOTALDISCOUNTAMOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 7 | FTOTALTAXAMOUNT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FTOTALAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FTOTALALLAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 10 | FTOTALTAXAMOUNT_LC | 税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 11 | FTOTALAMOUNT_LC | 金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 12 | FTOTALALLAMOUNT_LC | 价税合计本位币 | decimal(23,10) | 23 | ✓ |  |
| 13 | FTOTALRETURNAMT_LC | 应退款金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 14 | FTOTALRETURNAMT | 应退款金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FEXCHANGETYPEID | 汇率类型 | int | - | ✓ |  |
| 16 | FRATE | 汇率 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_AFTERSALEORDER_C.FID` → `T_ECC_AFTERSALEORDER.FID` （Reference_39）

### 55. `T_ECC_BALANCEOFPROJECT_L` — T_ECC_BALANCEOFPROJECT_L(收支项目多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_BALANCEOFPROJECT.FID |
| 3 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 5 | FLOCALEID | FLOCALEID | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_BALANCEOFPROJECT_L.FID` → `T_ECC_BALANCEOFPROJECT.FID` （Reference_89）

### 56. `T_ECC_BILLS_L` — T_ECC_BILLS_L(账务清单多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_BILLS.FID |
| 3 | FMEMO | 备注 | nvarchar(255) | 255 | ✓ |  |
| 4 | FLOCALEID | FLOCALEID | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_BILLS_L.FID` → `T_ECC_BILLS.FID` （Reference_92）

### 57. `T_ECC_CARRYADDRESS_L` — T_ECC_CARRYADDRESS_L(自提地址多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | bigint | - | ✓ |  |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_ECC_CARRYADDRESS.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_CARRYADDRESS_L.FID` → `T_ECC_CARRYADDRESS.FID` （R_ECC_CARRYADDRESS_L）

### 58. `T_ECC_DELIVERREGION` — T_ECC_DELIVERREGION(默认配送区域)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_LOGISTICS.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FCOUNTRYID | 国家 | bigint | - | ✓ |  |
| 5 | FREGIONID | 省市 | bigint | - | ✓ |  |
| 6 | FCITYID | 城市 | bigint | - | ✓ |  |
| 7 | FCOUNTYID | 区/县 | bigint | - | ✓ |  |
| 8 | FSTREETID | 街道/乡镇 | bigint | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_DELIVERREGION.FID` → `T_ECC_LOGISTICS.FID` （R_T_ECC_LOGISTICS_DELIV）

### 59. `T_ECC_DELIVERYENTRY` — T_ECC_DELIVERYENTRY((发货管理明细)

- 字段 **22** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 发货任务ID | int | - | ✓ | PK; FK→T_ECC_DELIVERY.FID |
| 2 | FENTRYID | 发货任务明细ID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FORDERBILLNUMBER | 订单编号 | nvarchar(36) | 36 | ✓ |  |
| 5 | FORDERSEQ | 订单行号 | int | - | ✓ |  |
| 6 | FORDERDETAILSEQ | 订单执行明细 | int | - | ✓ |  |
| 7 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 8 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 9 | FUNITID | 计量单位 | int | - | ✓ |  |
| 10 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 12 | FBASEQTY | 基本数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 14 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 15 | FORDERID | 订单ID | varchar(36) | 36 | ✓ |  |
| 16 | FORDERENTRYID | 订单分录ID | varchar(36) | 36 | ✓ |  |
| 17 | FORDERDETAILID | 订单执行明细ID | varchar(36) | 36 | ✓ |  |
| 18 | FSCHEDULEID | 拣发货调度ID | varchar(36) | 36 | ✓ |  |
| 19 | FSCHEDULEENTRYID | 拣发货调度明细ID | varchar(36) | 36 | ✓ |  |
| 20 | FPICKINGID | 拣货管理ID | int | - | ✓ |  |
| 21 | FPICKINGENTRYID | 拣货管理分录ID | int | - | ✓ |  |
| 22 | FISFREEZE | 是否冻结 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_DELIVERYENTRY.FID` → `T_ECC_DELIVERY.FID` （Reference_51）

### 60. `T_ECC_DISTRIBUTOR_L` — T_ECC_DISTRIBUTOR_L(网上分销商多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | bigint | - | ✓ |  |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_ECC_DISTRIBUTOR.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_DISTRIBUTOR_L.FID` → `T_ECC_DISTRIBUTOR.FID` （R_ECC_DISTRIBUTOR_L）

### 61. `T_ECC_GOODSKU` — T_ECC_GOODSKU（商品物料映射）

- 字段 **14** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_GOODS.FID |
| 3 | FGOODSKUID | FGOODSKUID(线上) | varchar(50) | 50 | ✓ |  |
| 4 | FGOODSKUNAME | 网店商品SKU(线下) | nvarchar(300) | 300 | ✓ |  |
| 5 | FSKUNAMEALIAS | 商品SKU别名 | nvarchar(300) | 300 | ✓ |  |
| 6 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 7 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 8 | FUNITID | 计量单位 | int | - | ✓ |  |
| 9 | FNUMBER | 商家编码 | varchar(255) | 255 | ✓ |  |
| 10 | FSUITEID | 套件编码 | int | - | ✓ |  |
| 11 | FISFORBID | 是否禁用 | char(1) | 1 | ✓ |  |
| 12 | FISUPLOADINVENTORY | 是否上传库存 | char(1) | 1 | ✓ |  |
| 13 | FLASTUPLOADQTY | 上次上传库存数 | int | - | ✓ |  |
| 14 | FSKUSTATUS | 商品SKU状态 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_GOODSKU.FID` → `T_ECC_GOODS.FID` （R_T_ECC_GOODS_SKU）

### 62. `T_ECC_GOODS_L` — T_ECC_GOODS_L(商品多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_GOODS.FID |
| 3 | FLOCALEID | FLOCALEID | int | - | ✓ |  |
| 4 | FNAME | 商品名称 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_GOODS_L.FID` → `T_ECC_GOODS.FID` （R_T_ECC_GOODS_L）

### 63. `T_ECC_LOGENTRY` — T_ECC_LOGENTRY(日志明细)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_LOG.FID |
| 3 | FEXCEPTIONTYPE | 异常类型 | char(1) | 1 | ✓ |  |
| 4 | FREMARK | 异常描述 | nvarchar(2000) | 2000 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_LOGENTRY.FID` → `T_ECC_LOG.FID` （R_ECC_LOG_LOGEN）

### 64. `T_ECC_LOGISTICSAREADETAIL_L` — T_ECC_LOGISTICSAREADETAIL_L(物流区域多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FDETAILID | FDETAILID | bigint | - | ✓ | FK→T_ECC_LOGISTICSAREADETAIL.FDETAILID |
| 3 | FLOCALEID | FLOCALEID | int | - | ✓ |  |
| 4 | FDATAVALUE | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FDESCRIPTION | 备注 | nvarchar(100) | 100 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_LOGISTICSAREADETAIL_L.FDETAILID` → `T_ECC_LOGISTICSAREADETAIL.FDETAILID` （R_T_ECC_LOGISTICSDT_L）

### 65. `T_ECC_LOGISTICSAREA_L` — T_ECC_LOGISTICSAREA_L(物流区域类别多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | varchar(36) | 36 | ✓ |  |
| 2 | FID | FID | varchar(36) | 36 | ✓ | PK; FK→T_ECC_LOGISTICSAREA.FID |
| 3 | FLOCALEID | FLOCALEID | int | - | ✓ |  |
| 4 | FNAME | FNAME | nvarchar(100) | 100 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_LOGISTICSAREA_L.FID` → `T_ECC_LOGISTICSAREA.FID` （R_T_ECC_LOGISTICSATYPE_L）

### 66. `T_ECC_LOGISTICSFARE` — T_ECC_LOGISTICSFARE（地区运费）

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_LOGISTICS.FID |
| 3 | FCOUNTRYID | 国家 | bigint | - | ✓ |  |
| 4 | FREGIONID | 省市 | bigint | - | ✓ |  |
| 5 | FCITYID | 城市 | bigint | - | ✓ |  |
| 6 | FCOUNTYID | 区/县 | bigint | - | ✓ |  |
| 7 | FSTREETID | 街道/乡镇 | bigint | - | ✓ |  |
| 8 | FAREAFIRSTWEIGHT | 首重(KG) | decimal(23,10) | 23 | ✓ |  |
| 9 | FAREAFIRSTAMOUNT | 首重费用 | decimal(23,10) | 23 | ✓ |  |
| 10 | FAREANEXTWEIGHT | 续重(KG) | decimal(23,10) | 23 | ✓ |  |
| 11 | FAREANEXTAMOUNT | 续重费用 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_LOGISTICSFARE.FID` → `T_ECC_LOGISTICS.FID` （R_T_ECC_LOGISTICS_FARE）

### 67. `T_ECC_LOGISTICSMAP` — T_ECC_LOGISTICSMAP（映射关系）

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_LOGISTICS.FID |
| 3 | FSHOPTYPE | 映射目标网店类型 | varchar(20) | 20 | ✓ |  |
| 4 | FSHOPID | 目标网店 | bigint | - | ✓ |  |
| 5 | FLOGISTICSCOMPANY | 平台物流公司 | bigint | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_LOGISTICSMAP.FID` → `T_ECC_LOGISTICS.FID` （R_T_ECC_LOGISTICS_MAP）

### 68. `T_ECC_LOGISTICSMATERIALSCOPE` — T_ECC_LOGISTICSMATERIALSCOPE(物料配送范围)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMATERIALGROUPID | 物料分组 | bigint | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_LOGISTICSMATERIALSCOPE.?` → `T_ECC_LOGISTICS.FID` （Reference_89）

### 69. `T_ECC_LOGISTICSSHOPSCOPE` — T_ECC_LOGISTICSSHOPSCOPE(配送网店范围)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FNETSHOPID | 网店 | bigint | - | ✓ |  |
| 5 | FISDEFAULTLOGISTICS | 网店默认物流公司 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_LOGISTICSSHOPSCOPE.?` → `T_ECC_LOGISTICS.FID` （Reference_90）

### 70. `T_ECC_LOGISTICS_L` — T_ECC_LOGISTICS_L(物流公司多语言)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_LOGISTICS.FID |
| 3 | FLOCALEID | FLOCALEID | int | - | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 5 | FSIMPLENAME | 简称 | nvarchar(50) | 50 | ✓ |  |
| 6 | FNAME | 全称 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_LOGISTICS_L.FID` → `T_ECC_LOGISTICS.FID` （R_T_ECC_LOGISTICS_L）

### 71. `T_ECC_LogisticsSTEntry` — T_ECC_LogisticsSTEntry(物流公司-物流方式)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_LOGISTICS.FID |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FSHOPPINGTYPEID | 平台物流方式ID | bigint | - | ✓ |  |
| 4 | FMasterId | FMasterId | bigint | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_LogisticsSTEntry.FID` → `T_ECC_LOGISTICS.FID` （R_T_ECC_SHIPPINGTP_COM）

### 72. `T_ECC_MEMBERLEVEL_L` — T_ECC_MEMBERLEVEL_L(会员等级多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | bigint | - | ✓ |  |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_ECC_MEMBERLEVEL.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_MEMBERLEVEL_L.FID` → `T_ECC_MEMBERLEVEL.FID` （Reference_32）

### 73. `T_ECC_MEMBERTYPE_L` — T_ECC_MEMBERTYPE_L(会员种类多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | bigint | - | ✓ |  |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_ECC_MEMBERTYPE.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_MEMBERTYPE_L.FID` → `T_ECC_MEMBERTYPE.FID` （Reference_31）

### 74. `T_ECC_MEMBER_L` — T_ECC_MEMBER_L(会员档案多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | bigint | - | ✓ |  |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_ECC_MEMBER.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 会员档案名称 | nvarchar(80) | 80 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_MEMBER_L.FID` → `T_ECC_MEMBER.FID` （Reference_33）

### 75. `T_ECC_NETORDERENTRY_A` — T_ECC_NETORDERENTRY_A(订单管理明细扩展表--辅助信息)

- 字段 **11** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键 | int | - | ✓ | PK; FK→T_ECC_NETORDERENTRY.FEntryID |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FPROMOTIONPOLICYID | 促销 | int | - | ✓ |  |
| 4 | FPROMOTIONREMARK | 促销内容 | nvarchar(255) | 255 | ✓ |  |
| 5 | FACTTAXAMOUNT | 实付价税合计 | decimal(23,10) | 23 | ✓ |  |
| 6 | FLOCALACTTAXAMOUNT | 实付价税合计本位币 | decimal(23,10) | 23 | ✓ |  |
| 7 | FACTAMOUNT | 实付金额 | decimal(23,10) | 23 | ✓ |  |
| 8 | FLOCALACTAMOUNT | 实付金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 9 | FACTTAX | 实付税额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FLOCALACTTAX | 实付税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 11 | FACTDISCOUNTAMT | 实际折扣额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_NETORDERENTRY_A.FENTRYID` → `T_ECC_NETORDERENTRY.FEntryID` （Reference_54）

### 76. `T_ECC_NETORDERENTRY_O` — T_ECC_NETORDERENTRY_O(订单管理明细扩展表--O2O信息表)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键 | int | - | ✓ | PK; FK→T_ECC_NETORDERENTRY.FEntryID |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FDISTRIBUTECHANNEL | 配送渠道 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_NETORDERENTRY_O.FENTRYID` → `T_ECC_NETORDERENTRY.FEntryID` （Reference_55）

### 77. `T_ECC_NETORDERENTRY_R` — T_ECC_NETORDERENTRY_R(订单管理明细表--反写信息表)

- 字段 **15** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键 | int | - | ✓ | PK; FK→T_ECC_NETORDERENTRY.FEntryID |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FBASESTOCKOUTQTY | 已出库基本数量 | decimal(23,10) | 23 | ✓ |  |
| 4 | FBASERETURNJOINQTY | 已关联退货基本数量 | decimal(23,10) | 23 | ✓ |  |
| 5 | FBASERETURNQTY | 已退货基本数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FBASEREIMBURSEJOINQTY | 已关联退款基本数量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FBASEREIMBURSEQTY | 已退款基本数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FSOURCEBILLTYPE | 源单类型 | varchar(36) | 36 | ✓ |  |
| 9 | FSOURCEBILLNO | 源单编号 | nvarchar(50) | 50 | ✓ |  |
| 10 | FSRCBILLTYPEID | 源单单据类型 | varchar(36) | 36 | ✓ |  |
| 11 | FSOURCEORDERNUM | 来源订单号 | varchar(500) | 500 | ✓ |  |
| 12 | FENTRYPROCESSSTATUS | 行线下处理状态 | char(1) | 1 | ✓ |  |
| 13 | FSOURCEORDERBILLID | 源订单ID | int | - | ✓ |  |
| 14 | FSOURCEORDERENTRYID | 源订单分录ID | int | - | ✓ |  |
| 15 | FFREEZEREASON | 冻结原因 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_NETORDERENTRY_R.FENTRYID` → `T_ECC_NETORDERENTRY.FEntryID` （Reference_45）

### 78. `T_ECC_NETORDERENTRY_T` — T_ECC_NETORDERENTRY_T(订单明细拆分表--套件相关)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键 | int | - | ✓ | PK; FK→T_ECC_NETORDERENTRY.FEntryID |
| 2 | FID | 订单ID | int | - | ✓ | PK |
| 3 | FSUITEID | 套件ID | int | - | ✓ |  |
| 4 | FSUITEQTY | 套件数量 | decimal(23,10) | 23 | ✓ |  |
| 5 | FSUITEAMOUNT | 套件金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FSUITEUNITID | 套件计量单位 | decimal(23,10) | 23 | ✓ |  |
| 7 | FSUITEPRICE | 套件单价 | decimal(23,10) | 23 | ✓ |  |
| 8 | FSUITEMATERIALID | 套件关联物料 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_NETORDERENTRY_T.FENTRYID` → `T_ECC_NETORDERENTRY.FEntryID` （Reference_52）

### 79. `T_ECC_NETORDERTRACEENTRY` — T_ECC_NETORDERTRACEENTRY(订单物流流转信息表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDETAILID | 主键ID | int | - | ✓ |  |
| 2 | FENTRYID | 父分录ID | int | - | ✓ | PK; FK→T_ECC_NETORDERLOGISTICENTRY.FEntryID |
| 3 | FSTATUSTIME | 跟踪时间 | datetime | - |  |  |
| 4 | FSTATUSDESC | 物流详情 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_NETORDERTRACEENTRY.FENTRYID` → `T_ECC_NETORDERLOGISTICENTRY.FEntryID` （Reference_35）

### 80. `T_ECC_NETORDER_C` — T_ECC_NETORDER_C(订单扩展表)

- 字段 **47** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; FK→T_ECC_NETORDER.FID |
| 2 | FEXCHANGETYPEID | 汇率类型 | int | - | ✓ |  |
| 3 | FEXCHANGERATE | 汇率 | decimal(23,10) | 23 | ✓ |  |
| 4 | FCARRYCODE | 自提码 | varchar(100) | 100 | ✓ |  |
| 5 | FISCARRY | 是否自提 | char(1) | 1 | ✓ |  |
| 6 | FBILLSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 7 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 8 | FISFALSE | 是否刷单 | char(1) | 1 | ✓ |  |
| 9 | FLOCALTOTALTAXAMOUNT | 税额本位币 | decimal(23,10) | 23 | ✓ |  |
| 10 | FCLOSERID | 关闭人 | int | - | ✓ |  |
| 11 | FCLOSEDATE | 关闭日期 | datetime | - |  |  |
| 12 | FBUSINESSTYPE | 业务类型 | varchar(20) | 20 | ✓ |  |
| 13 | FREMARK | 卖家备注 | nvarchar(1000) | 1000 | ✓ |  |
| 14 | FSOURCEPLATFORM | 来源平台 | varchar(10) | 10 | ✓ |  |
| 15 | FSELFADDRESSID | 自提地址 | int | - | ✓ |  |
| 16 | FISHEADBILL | 是否手工新增订单 | char(1) | 1 | ✓ |  |
| 17 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 18 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |
| 19 | FPAYTIME | 付款时间 | datetime | - |  |  |
| 20 | FREMARKFLAG | 卖家备注旗帜 | nvarchar(255) | 255 | ✓ |  |
| 21 | FPAYMENTSTATUS | 付款状态 | char(1) | 1 | ✓ |  |
| 22 | FDELIVERYREMARK | 发货备注 | nvarchar(255) | 255 | ✓ |  |
| 23 | FCLOSESTATUS | 关闭状态 | char(1) | 1 | ✓ |  |
| 24 | FALLOCATIONSTATUS | 库存分配状态 | char(1) | 1 | ✓ |  |
| 25 | FSENDID | 用于分销上传发货状态 | varchar(80) | 80 | ✓ |  |
| 26 | FDISTRIBUTORID | 网上分销商 | bigint | - | ✓ |  |
| 27 | FISPUSHSCHEDULE | 是否已生成拣配单 | char(1) | 1 | ✓ |  |
| 28 | FMEMBERNAME | 会员名称 | nvarchar(80) | 80 | ✓ |  |
| 29 | FRECEIVEPERSON | 收货人 | nvarchar(50) | 50 | ✓ |  |
| 30 | FFULLADDRESS | 收货地址 | nvarchar(1000) | 1000 | ✓ |  |
| 31 | FMOBILE | 手机号码 | varchar(100) | 100 | ✓ |  |
| 32 | FTELE | 电话号码 | varchar(100) | 100 | ✓ |  |
| 33 | FPOSTCODE | 邮政编码 | varchar(20) | 20 | ✓ |  |
| 34 | FENDTIME | 交易结束时间 | datetime | - |  |  |
| 35 | FSENDTIME | 发货时间 | datetime | - |  |  |
| 36 | FCANCELSTATUS | 作废状态 | char(1) | 1 | ✓ |  |
| 37 | FPROCESSSTATUS | 线下处理状态 | char(1) | 1 | ✓ |  |
| 38 | FTIPS | 提示 | varchar(20) | 20 | ✓ |  |
| 39 | FISBILLFREEZE | 是否冻结 | char(1) | 1 | ✓ |  |
| 40 | FISHANDMODIFYADDRESS | 手工修改地址 | char(1) | 1 |  |  |
| 41 | FCHECKSTATUS | 对账状态 | char(1) | 1 | ✓ |  |
| 42 | FDATAUNIQUEFLAG | 订单操作唯一标识 | varchar(80) | 80 | ✓ |  |
| 43 | FISVALIDATEFLAG | 是否执行自定义校验标识 | char(1) | 1 | ✓ |  |
| 44 | FDATAUNIQUEFLAGTIME | 生成订单操作唯一标识时间 | datetime | - |  |  |
| 45 | FINVOICEREQUIREMENT | 发票要求信息 | varchar(20) | 20 | ✓ |  |
| 46 | FLOGISTICSCOMPANY | 指定物流公司 | bigint | - | ✓ |  |
| 47 | FSENDSTOCK | 发货仓类型 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_NETORDER_C.FID` → `T_ECC_NETORDER.FID` （R_ECC_ORDER_C）

### 81. `T_ECC_NETORDER_F` — T_ECC_NETORDER_F(订单扩展表-发票信息)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; FK→T_ECC_NETORDER.FID |
| 2 | FTAXPAYERIDENT | 纳税人识别码 | varchar(30) | 30 | ✓ |  |
| 3 | FDEPOSITBANK | 开户银行 | nvarchar(50) | 50 | ✓ |  |
| 4 | FBANKACCOUNT | 银行账号 | varchar(30) | 30 | ✓ |  |
| 5 | FREGISTEREDPHONE | 电话 | varchar(30) | 30 | ✓ |  |
| 6 | FREGISTEREDADDRESS | 地址 | nvarchar(255) | 255 | ✓ |  |
| 7 | FINVOICEINFOID | 开票信息 | bigint | - | ✓ |  |
| 8 | FISHANDMODIFYINVOICEINFO | 手工修改开票信息 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_NETORDER_F.FID` → `T_ECC_NETORDER.FID` （R_ECC_ORDER_F）

### 82. `T_ECC_NETORDER_SERIALNUMBER` — T_ECC_NETORDER_SERIALNUMBER(序列号)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDDetailID | 序列ID | int | - | ✓ |  |
| 2 | FDetailID | 执行ID | int | - | ✓ | FK→T_ECC_NETORDERENTRY_DETAIL.FDetailID |
| 3 | FSERIALNUM | 序列号 | varchar(50) | 50 | ✓ |  |
| 4 | FSERIALMEMO | 备注 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_NETORDER_SERIALNUMBER.FDetailID` → `T_ECC_NETORDERENTRY_DETAIL.FDetailID` （R_ECC_ORDER_ENT_EXE_SN）

### 83. `T_ECC_ORDERBILLPROCESSENTRY` — T_ECC_ORDERBILLPROCESSENTRY(订单集中处理平台明细)

- 字段 **20** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 处理平台ID | int | - | ✓ | PK; FK→T_ECC_ORDERBILLPROCESS.FID |
| 2 | FENTRYID | 处理平台明细ID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 5 | FSALEUNIT | 单位 | int | - | ✓ |  |
| 6 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 8 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 9 | FBASEQTY | 基本数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 11 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 12 | FISOUTSTOCK | 是否缺货 | char(1) | 1 | ✓ |  |
| 13 | FREMARK | 备注 | nvarchar(255) | 255 |  |  |
| 14 | FORDERID | 订单ID | varchar(36) | 36 | ✓ |  |
| 15 | FORDERENTRYID | 订单分录Id | varchar(36) | 36 | ✓ |  |
| 16 | FORDERDETAILID | 订单执行明细ID | varchar(36) | 36 | ✓ |  |
| 17 | FSERAILUNITID | 序列号单位 | int | - | ✓ |  |
| 18 | FSERIALQTY | 序列号数量 | decimal(23,10) | 23 | ✓ |  |
| 19 | FISPRESENT | 赠品 | char(1) | 1 | ✓ |  |
| 20 | FISFREEZE | 是否冻结 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_ORDERBILLPROCESSENTRY.FID` → `T_ECC_ORDERBILLPROCESS.FID` （Reference_48）

### 84. `T_ECC_ORDERLOG_L` — T_ECC_ORDERLOG_L(订单操作日志多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_ORDERLOG.FID |
| 3 | FLOCALEID | FLOCALEID | int | - | ✓ |  |
| 4 | FOPERATENAME | FOPERATENAME | nvarchar(60) | 60 | ✓ |  |
| 5 | FOPERATEDESCRIPTION | FOPERATEDESCRIPTION | nvarchar(2000) | 2000 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_ORDERLOG_L.FID` → `T_ECC_ORDERLOG.FID` （Reference_95）

### 85. `T_ECC_PICKDELIVERYENTRY` — T_ECC_PICKDELIVERYENTRY(拣配单明细)

- 字段 **49** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 调度ID | int | - | ✓ | PK; FK→T_ECC_PICKDELIVERY.FID |
| 2 | FENTRYID | 调度明细ID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FORDERBILLNUMBER | 订单编号 | nvarchar(36) | 36 | ✓ |  |
| 5 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 6 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 7 | FUNITID | 计量单位 | int | - | ✓ |  |
| 8 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 9 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 10 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 11 | FORDERID | 订单ID | varchar(36) | 36 | ✓ |  |
| 12 | FORDERENTRYID | 订单分录ID | varchar(36) | 36 | ✓ |  |
| 13 | FORDERDETAILID | 订单明细ID | varchar(36) | 36 | ✓ |  |
| 14 | FISPRESENT | 赠品 | char(1) | 1 | ✓ |  |
| 15 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 16 | FBASEQTY | 基本数量 | decimal(23,10) | 23 | ✓ |  |
| 17 | FSERAILUNITID | 序列号单位 | int | - | ✓ |  |
| 18 | FSERIALQTY | 序列号数量 | int | - | ✓ |  |
| 19 | FLOT | 批号 | int | - | ✓ |  |
| 20 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 |  |  |
| 21 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 22 | FEXPIRYDATE | 有效日期至 | datetime | - |  |  |
| 23 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 | ✓ |  |
| 24 | FOWNERID | 货主 | int | - | ✓ |  |
| 25 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 26 | FKEEPERID | 保管者 | int | - | ✓ |  |
| 27 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 28 | FBOMID | BOM版本 | int | - | ✓ |  |
| 29 | FPROJECTNO | 项目编号 | nvarchar(30) | 30 |  |  |
| 30 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 31 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 32 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 33 | FDISCOUNTTAXPRICE | 折后含税单价 | decimal(23,10) | 23 | ✓ |  |
| 34 | FTAXAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 35 | FGOODID | 商品编码 | bigint | - | ✓ |  |
| 36 | FGOODSKUNAME | 商品SKU名称 | nvarchar(300) | 300 | ✓ |  |
| 37 | FDISCOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 38 | FENTRYREMARKS | 卖家备注 | nvarchar(1000) | 1000 | ✓ |  |
| 39 | FSOURCEORDERNUM | 来源订单号 | varchar(80) | 80 | ✓ |  |
| 40 | FUSERREMARKS | 买家备注 | nvarchar(1000) | 1000 | ✓ |  |
| 41 | FISFREEZE | 是否冻结 | char(1) | 1 | ✓ |  |
| 42 | FACTUALQTY | 实际验货数量 | decimal(23,10) | 23 | ✓ |  |
| 43 | FREASON | 冻结/关闭原因 | varchar(36) | 36 | ✓ |  |
| 44 | FISVIRTUALORDER | 是否虚拟订单 | char(1) | 1 | ✓ |  |
| 45 | FCLOSESTATUS | 关闭状态 | char(1) | 1 | ✓ |  |
| 46 | FLOCKSTOCKSTATUS | 锁库状态 | char(1) | 1 | ✓ |  |
| 47 | FISUPLOADENTRYSTATUS | 是否上传发货状态 | char(1) | 1 | ✓ |  |
| 48 | FUPLOADFAILDID | 上传失败原因 | varchar(36) | 36 | ✓ |  |
| 49 | FUPDATEFAILEDREASON | 上传失败原因描述 | nvarchar(1000) | 1000 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_PICKDELIVERYENTRY.FID` → `T_ECC_PICKDELIVERY.FID` （Reference_49）

### 86. `T_ECC_PICKDELIVERY_E` — T_ECC_PICKDELIVERY_E(拣配单拆分表:电子面单)

- 字段 **28** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 调度ID | int | - | ✓ | PK; FK→T_ECC_PICKDELIVERY.FID |
| 2 | FISEXPRESSBILL | 是否电子面单 | char(1) | 1 | ✓ |  |
| 3 | FBIGPEN | 大头笔信息 | nvarchar(50) | 50 | ✓ |  |
| 4 | FBILLPROVIDESITECODE | 始发站点代码 | nvarchar(50) | 50 | ✓ |  |
| 5 | FBILLPROVIDESITE | 始发站点名称 | nvarchar(50) | 50 | ✓ |  |
| 6 | FSORTINGSITECODE | 到达站点代码 | nvarchar(50) | 50 | ✓ |  |
| 7 | FSORTINGSITE | 到达站点名称 | nvarchar(50) | 50 | ✓ |  |
| 8 | FPACKAGECENTERCODE | 集包地代码 | nvarchar(50) | 50 | ✓ |  |
| 9 | FPACKAGECENTER | 集包地名称 | nvarchar(50) | 50 | ✓ |  |
| 10 | FSORTINGCODE | 末端分拣号 | nvarchar(50) | 50 | ✓ |  |
| 11 | FTXLOGISTICIDSUFFIX | 物流订单号后缀 | int | - | ✓ |  |
| 12 | FTBYZNETSHOPID | 菜鸟接入网店主键 | int | - | ✓ |  |
| 13 | FTBYZREALUSERID | 菜鸟用户账号主键 | bigint | - | ✓ |  |
| 14 | FJDPRINTWAYBILLCODE | 京东运单号(打印) | nvarchar(50) | 50 | ✓ |  |
| 15 | FISWAYBILLSEND | 是否推送绑定 | char(1) | 1 | ✓ |  |
| 16 | FRECEIVEAMT | 应支付金额 | decimal(23,10) | 23 | ✓ |  |
| 17 | FPAYMODE | 支付方式 | char(1) | 1 | ✓ |  |
| 18 | FPICKERID | 拣货人 | int | - | ✓ |  |
| 19 | FCREATEPRINTNUMBERDATE | 生成波次号日期 | datetime | - |  |  |
| 20 | FPACKAGECOUNT | 包裹总数 | int | - | ✓ |  |
| 21 | FPACKAGEINDEX | 第几个包裹 | int | - | ✓ |  |
| 22 | FSPLITPACKAGEIDS | 拆分拣配单主键集合 | nvarchar(600) | 600 | ✓ |  |
| 23 | FPRINTSEQ | 打印顺序 | int | - | ✓ |  |
| 24 | FISCNSHIP | 是否菜鸟仓发货 | char(1) | 1 | ✓ |  |
| 25 | FSENDERAREACODE | 寄件区号 | nvarchar(50) | 50 | ✓ |  |
| 26 | FRECEIVERAREACODE | 收件区号 | nvarchar(50) | 50 | ✓ |  |
| 27 | FSHIPPADDRESSID | 电子面单地址订购ID | nvarchar(100) | 100 | ✓ |  |
| 28 | FMAINBILLNO | 母拣配单号 | nvarchar(100) | 100 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_PICKDELIVERY_E.FID` → `T_ECC_PICKDELIVERY.FID` （Reference_53）

### 87. `T_ECC_PICKINGENTRY` — T_ECC_PICKINGENTRY(拣货管理明细)

- 字段 **45** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 拣货任务ID | int | - | ✓ | PK; FK→T_ECC_PICKING.FID |
| 2 | FENTRYID | 拣货任务明细ID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FORDERBILLNUMBER | 订单编号 | nvarchar(36) | 36 | ✓ |  |
| 5 | FORDERSEQ | 订单行号 | int | - | ✓ |  |
| 6 | FORDERDETAILSEQ | 订单执行明细 | int | - | ✓ |  |
| 7 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 8 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 9 | FUNITID | 计量单位 | int | - | ✓ |  |
| 10 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 11 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 12 | FBASEQTY | 基本数量 | decimal(23,10) | 23 | ✓ |  |
| 13 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 14 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 15 | FORDERID | 订单ID | varchar(36) | 36 | ✓ |  |
| 16 | FORDERENTRYID | 订单分录ID | varchar(36) | 36 | ✓ |  |
| 17 | FORDERDETAILID | 订单执行明细ID | varchar(36) | 36 | ✓ |  |
| 18 | FSERAILUNITID | 序列号单位 | int | - | ✓ |  |
| 19 | FSERIALQTY | 序列号数量 | int | - | ✓ |  |
| 20 | FSCHEDULEID | 拣发货调度ID | varchar(36) | 36 | ✓ |  |
| 21 | FSCHEDULEENTRYID | 拣发货调度明细ID | varchar(36) | 36 | ✓ |  |
| 22 | FLOT | 批号 | int | - | ✓ |  |
| 23 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 |  |  |
| 24 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 25 | FEXPIRYDATE | 有效日期至 | datetime | - |  |  |
| 26 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 | ✓ |  |
| 27 | FOWNERID | 货主 | int | - | ✓ |  |
| 28 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 29 | FKEEPERID | 保管者 | int | - | ✓ |  |
| 30 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 31 | FBOMID | BOM版本 | int | - | ✓ |  |
| 32 | FPROJECTNO | 项目编号 | nvarchar(30) | 30 |  |  |
| 33 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 34 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 35 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 36 | FDISCOUNTTAXPRICE | 折后含税单价 | decimal(23,10) | 23 | ✓ |  |
| 37 | FTAXAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 38 | FISFREEZE | 是否冻结 | char(1) | 1 | ✓ |  |
| 39 | FGOODID | 商品编码 | bigint | - | ✓ |  |
| 40 | FGOODSKUNAME | 商品SKU名称 | nvarchar(300) | 300 | ✓ |  |
| 41 | FDISCOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 42 | FENTRYREMARKS | 卖家备注 | nvarchar(255) | 255 | ✓ |  |
| 43 | FSOURCEORDERNUM | 来源订单号 | varchar(80) | 80 | ✓ |  |
| 44 | FUSERREMARKS | 买家备注 | nvarchar(255) | 255 | ✓ |  |
| 45 | FISCNSHIP | 菜鸟仓发货 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_PICKINGENTRY.FID` → `T_ECC_PICKING.FID` （Reference_50）

### 88. `T_ECC_PICKUPRECORDS` — T_ECC_PICKUPRECORDS(上传发货状态记录)

- 字段 **18** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 明细ID | int | - | ✓ | PK |
| 2 | FID | 表头ID | int | - | ✓ | PK; FK→T_ECC_PICKDELIVERY.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FSHOPID | 网店ID | bigint | - | ✓ |  |
| 5 | FSHOPTYPE | 网店类型 | varchar(20) | 20 | ✓ |  |
| 6 | FTID | 来源订单号 | varchar(80) | 80 | ✓ |  |
| 7 | FISSPLIT | 是否拆分 | char(1) | 1 | ✓ |  |
| 8 | FISDUMMYSEND | 是否虚拟发货 | char(1) | 1 | ✓ |  |
| 9 | FCOMPANYCODE | 物流公司编码 | varchar(50) | 50 | ✓ |  |
| 10 | FOUTSID | 运单号 | varchar(80) | 80 | ✓ |  |
| 11 | FSUBTIDS | 子订单号 | varchar(500) | 500 | ✓ |  |
| 12 | FCREATETIME | 记录时间 | datetime | - |  |  |
| 13 | FISOTHERENTRIESSEND | 其他分录是否已发货 | char(1) | 1 | ✓ |  |
| 14 | FISFIRSTGOODS | 支付方式 | char(1) | 1 | ✓ |  |
| 15 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 16 | FISSUCCESS | 是否成功 | char(1) | 1 |  |  |
| 17 | FSENDRESULT | 接口返回 | varchar(255) | 255 |  |  |
| 18 | FSCHEDULENUM | 捡配单号 | varchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_PICKUPRECORDS.FID` → `T_ECC_PICKDELIVERY.FID` （R_ECC_PICKING_UP）

### 89. `T_ECC_SELFMANAGEMENTENTRY` — T_ECC_SELFMANAGEMENTENTRY(自提管理明细表)

- 字段 **37** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 自提任务明细ID | int | - | ✓ | PK |
| 2 | FID | 自提任务ID | int | - | ✓ | PK; FK→T_ECC_SELFMANAGEMENT.FID |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 5 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |
| 6 | FUNITID | 计量单位 | int | - | ✓ |  |
| 7 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FBASEUNITID | 基本单位 | int | - | ✓ |  |
| 9 | FBASEQTY | 基本数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FSTOCKID | 仓库 | int | - | ✓ |  |
| 11 | FORDERENTRYID | 订单分录ID | int | - | ✓ |  |
| 12 | FORDERDETAILID | 订单执行明细ID | int | - | ✓ |  |
| 13 | FSERAILUNITID | 序号号单位 | int | - | ✓ |  |
| 14 | FSERIALQTY | 序列号数量 | int | - | ✓ |  |
| 15 | FLOT | 批号 | int | - | ✓ |  |
| 16 | FLOT_TEXT | 批号文本 | nvarchar(255) | 255 |  |  |
| 17 | FPRODUCEDATE | 生产日期 | datetime | - |  |  |
| 18 | FEXPIRYDATE | 有效日期至 | datetime | - |  |  |
| 19 | FOWNERTYPEID | 货主类型 | varchar(36) | 36 | ✓ |  |
| 20 | FOWNERID | 货主 | int | - | ✓ |  |
| 21 | FKEEPERTYPEID | 保管者类型 | varchar(36) | 36 | ✓ |  |
| 22 | FKEEPERID | 保管者 | int | - | ✓ |  |
| 23 | FSTOCKLOCID | 仓位 | int | - | ✓ |  |
| 24 | FBOMID | BOM版本 | int | - | ✓ |  |
| 25 | FPROJECTNO | 项目编号 | nvarchar(30) | 30 |  |  |
| 26 | FMTONO | 计划跟踪号 | nvarchar(255) | 255 |  |  |
| 27 | FSTOCKSTATUSID | 库存状态 | int | - | ✓ |  |
| 28 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 29 | FDISCOUNTTAXPRICE | 折后含税单价 | decimal(23,10) | 23 | ✓ |  |
| 30 | FTAXAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 31 | FGOODID | 商品编码 | bigint | - | ✓ |  |
| 32 | FGOODSKUNAME | 商品SKU名称 | nvarchar(300) | 300 | ✓ |  |
| 33 | FDISCOUNT | 折扣额 | decimal(23,10) | 23 | ✓ |  |
| 34 | FENTRYREMARKS | 卖家备注 | nvarchar(255) | 255 | ✓ |  |
| 35 | FSOURCEORDERNUM | 来源订单号 | varchar(80) | 80 | ✓ |  |
| 36 | FUSERREMARKS | 买家备注 | nvarchar(255) | 255 | ✓ |  |
| 37 | FISFREEZE | 是否冻结 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_SELFMANAGEMENTENTRY.FID` → `T_ECC_SELFMANAGEMENT.FID` （Reference_37）

### 90. `T_ECC_SHIPPINGTYPEPT_L` — T_ECC_SHIPPINGTYPEPT_L(平台物流方式多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_SHIPPINGTYPEPT.FID |
| 3 | FLOCALEID | FLOCALEID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_SHIPPINGTYPEPT_L.FID` → `T_ECC_SHIPPINGTYPEPT.FID` （R_T_ECC_SHIPPINGTYPEPT_L）

### 91. `T_ECC_SHOPDISTRIBUTIONRULE` — T_ECC_SHOPDISTRIBUTIONRULE(物料地区信息)

- 字段 **9** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailID | FDetailID | bigint | - | ✓ |  |
| 2 | FEntryID | FEntryID | bigint | - | ✓ | FK→T_ECC_SHOPSTOCK.FEntryID |
| 3 | FSEQ | FSEQ | int | - | ✓ |  |
| 4 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 5 | FCOUNTRYID | 国家 | bigint | - | ✓ |  |
| 6 | FREGIONID | 省市 | bigint | - | ✓ |  |
| 7 | FCITYID | 城市 | bigint | - | ✓ |  |
| 8 | FCOUNTYID | 区/县 | bigint | - | ✓ |  |
| 9 | FSTREETID | 街道/乡镇 | bigint | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_SHOPDISTRIBUTIONRULE.FEntryID` → `T_ECC_SHOPSTOCK.FEntryID` （R_T_ECC_SHOPDIST_MA）

### 92. `T_ECC_SHOPGYS` — T_ECC_SHOPGYS(供应商配送网络)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | bigint | - | ✓ | FK→T_ECC_SHOP.FID |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FGYSCHANNEL | 供应商 | int | - | ✓ |  |
| 4 | FGYSKEEPINVQTY | 预留库存 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_SHOPGYS.FEntryID` → `T_ECC_SHOP.FID` （R_T_ECC_SHOP_GYS）

### 93. `T_ECC_SHOPMD` — T_ECC_SHOPMD(门店配送网络)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | bigint | - | ✓ | FK→T_ECC_SHOP.FID |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FMDCHANNEL | 门店 | int | - | ✓ |  |
| 4 | FENABLESYN | 启用库存同步 | char(1) | 1 | ✓ |  |
| 5 | FSYNRATE | 同步比例(%) | decimal(19,6) | 19 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_SHOPMD.FEntryID` → `T_ECC_SHOP.FID` （R_T_ECC_SHOP_MD）

### 94. `T_ECC_SHOPPINGTYPE_L` — T_ECC_SHOPPINGTYPE_L(物流方式多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_SHOPPINGTYPE.FID |
| 3 | FLOCALEID | FLOCALEID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_SHOPPINGTYPE_L.FID` → `T_ECC_SHOPPINGTYPE.FID` （R_T_ECC_SHOPPINGTYPE_L）

### 95. `T_ECC_SHOPWB` — T_ECC_SHOPWB(外部配送网络)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | int | - | ✓ | FK→T_ECC_SHOP.FID |
| 2 | FID | FID | bigint | - | ✓ | PK |
| 3 | FWBCHANNEL | 外部渠道 | int | - | ✓ |  |
| 4 | FWBKEEPINVQTY | 预留库存 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_SHOPWB.FEntryID` → `T_ECC_SHOP.FID` （R_T_ECC_SHOP_WB）

### 96. `T_ECC_SHOP_L` — T_ECC_SHOP_L(网店管理表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_SHOP.FID |
| 3 | FLocaleID | FLocaleID | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(510) | 510 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_SHOP_L.FID` → `T_ECC_SHOP.FID` （R_ECC_SHOP_ECC_SHOP_L）

### 97. `T_ECC_SUITEMATERIALS` — T_ECC_SUITEMATERIALS(套件物料)

- 字段 **18** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 套件ID | int | - | ✓ | PK; FK→T_ECC_SUITE.FID |
| 2 | FENTRYID | 分录主键ID | int | - | ✓ | PK |
| 3 | FSEQ | 序号 | int | - | ✓ |  |
| 4 | FMATERIALID | 物料编码ID | int | - | ✓ |  |
| 5 | FMATERIALUNITID | 计量单位ID | int | - | ✓ |  |
| 6 | AUXPROPID | 辅助属性ID | int | - | ✓ |  |
| 7 | FQTY | 子件数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FUNITPRICE | 子件单价 | decimal(23,10) | 23 | ✓ |  |
| 9 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 10 | FTAX | 税率 | decimal(19,6) | 19 | ✓ |  |
| 11 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 12 | FTAXAMOUNT | 税额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FALLAMOUNT | 价税合计 | decimal(23,10) | 23 | ✓ |  |
| 14 | FSUBAMOUNT | 子件合计 | decimal(23,10) | 23 | ✓ |  |
| 15 | FBASEUNITID | 基本单位ID | int | - | ✓ |  |
| 16 | FBASEQTY | 基本单位数量ID | decimal(23,10) | 23 | ✓ |  |
| 17 | FMATERIALPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 18 | FDONATION | 赠品 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_SUITEMATERIALS.FID` → `T_ECC_SUITE.FID` （Reference_7）

### 98. `T_ECC_SUITE_GROUP_L` — T_ECC_SUITE_GROUP_L(套件分类多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键ID | int | - | ✓ |  |
| 2 | FID | 套件分类主键ID | int | - | ✓ | PK; FK→T_ECC_SUITE_GROUP.FID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FNAME | 套件分类名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_SUITE_GROUP_L.FID` → `T_ECC_SUITE_GROUP.FID` （Reference_6）

### 99. `T_ECC_SUITE_L` — T_ECC_SUITE_L(套件清单多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 多语言主键 | int | - | ✓ |  |
| 2 | FID | 主键ID | int | - | ✓ | PK; FK→T_ECC_SUITE.FID |
| 3 | FLOCALEID | 多语言ID | int | - | ✓ |  |
| 4 | FNAME | 套件名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 套件详情 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_SUITE_L.FID` → `T_ECC_SUITE.FID` （Reference_5）

### 100. `T_ECC_ShippingTypeEntry` — T_ECC_ShippingTypeEntry（物流方式--映射）

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 2 | FID | FID | bigint | - | ✓ | PK; FK→T_ECC_SHOPPINGTYPE.FID |
| 3 | FSHOPPINGTYPEPT | 平台物流方式编码 | bigint | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_ECC_ShippingTypeEntry.FID` → `T_ECC_SHOPPINGTYPE.FID` （R_T_ECC_SHOPPINGTYPE_E）

### 101. `T_MMC_BALANCEDETAILENTRY_L` — T_MMC_BALANCEDETAILENTRY_L(会员余额明细分录多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | bigint | - | ✓ |  |
| 2 | FENTRYID | 单头ID | bigint | - | ✓ | PK; FK→T_MMC_BALANCEDETAILENTRY.FENTRYID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FDESCRIPTION | 说明 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_BALANCEDETAILENTRY_L.FENTRYID` → `T_MMC_BALANCEDETAILENTRY.FENTRYID` （Reference_79）

### 102. `T_MMC_BALANCERECORDS_L` — T_MMC_BALANCERECORDS_L(会员余额流水表多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | bigint | - | ✓ |  |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_MMC_BALANCERECORDS.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FDESCRIPTION | 说明 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_BALANCERECORDS_L.FID` → `T_MMC_BALANCERECORDS.FID` （Reference_80）

### 103. `T_MMC_INTEGRALAWARDENTRY` — T_MMC_INTEGRALAWARDENTRY(会员积分奖励单分录)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FENTRYID | bigint | - | ✓ | PK |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_MMC_INTEGRALAWARD.FID |
| 3 | FGOODSID | 商品 | bigint | - | ✓ |  |
| 4 | FUNITID | 计量单位 | int | - | ✓ |  |
| 5 | FNUM | 数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FGOODSAMOUNT | 交量金额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_INTEGRALAWARDENTRY.FID` → `T_MMC_INTEGRALAWARD.FID` （Reference_77）

### 104. `T_MMC_INTEGRALAWARD_L` — T_MMC_INTEGRALAWARD_L(会员积分奖励单多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | bigint | - | ✓ |  |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_MMC_INTEGRALAWARD.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FDESCRIPTION | 说明 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_INTEGRALAWARD_L.FID` → `T_MMC_INTEGRALAWARD.FID` （Reference_76）

### 105. `T_MMC_INTEGRALCALCCOND` — T_MMC_INTEGRALCALCCOND(会员积分计算条件)

- 字段 **8** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FENTRYID | bigint | - | ✓ | PK |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_MMC_INTEGRALRULE.FID |
| 3 | FLEFTBRACKET | 左括号 | varchar(5) | 5 | ✓ |  |
| 4 | FFIELD | 字段 | varchar(36) | 36 | ✓ |  |
| 5 | FCOMPARE | 比较 | varchar(5) | 5 | ✓ |  |
| 6 | FVALUE | 值 | nvarchar(50) | 50 | ✓ |  |
| 7 | FRIGHTBRACKET | 右括号 | varchar(5) | 5 | ✓ |  |
| 8 | FLOGIC | 逻辑 | varchar(5) | 5 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_INTEGRALCALCCOND.FID` → `T_MMC_INTEGRALRULE.FID` （Reference_68）

### 106. `T_MMC_INTEGRALCALCRULE` — T_MMC_INTEGRALCALCRULE(会员积分计算规则)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键ID | bigint | - | ✓ | PK |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_MMC_INTEGRALRULE.FID |
| 3 | FMEMBERLEVELID | 会员等级ID | bigint | - | ✓ |  |
| 4 | FAMOUNTPERCENT | 交易金比例 | decimal(23,10) | 23 | ✓ |  |
| 5 | FINTEGRALVALUE | 赠送积分 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_INTEGRALCALCRULE.FID` → `T_MMC_INTEGRALRULE.FID` （Reference_70）

### 107. `T_MMC_INTEGRALECGRULEENTRY` — T_MMC_INTEGRALECGRULEENTRY(会员积分兑换规则分录)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FENTRYID | bigint | - | ✓ | PK |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_MMC_INTEGRALECGRULE.FID |
| 3 | FGOODSID | 商品ID | bigint | - | ✓ |  |
| 4 | FGOODSMASTERID | 商品内码 | bigint | - | ✓ |  |
| 5 | FCOSTINTEGRAL | 消耗积分 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_INTEGRALECGRULEENTRY.FID` → `T_MMC_INTEGRALECGRULE.FID` （Reference_72）

### 108. `T_MMC_INTEGRALECGRULEORG` — T_MMC_INTEGRALECGRULEORG(会员积分兑换规则组织范围)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FENTRYID | bigint | - | ✓ | PK |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_MMC_INTEGRALECGRULE.FID |
| 3 | FORGID | 组织 | bigint | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_INTEGRALECGRULEORG.FID` → `T_MMC_INTEGRALECGRULE.FID` （Reference_73）

### 109. `T_MMC_INTEGRALECGRULE_L` — T_MMC_INTEGRALECGRULE_L(会员积分兑换规则多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | bigint | - | ✓ |  |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_MMC_INTEGRALECGRULE.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 说明 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_INTEGRALECGRULE_L.FID` → `T_MMC_INTEGRALECGRULE.FID` （Reference_71）

### 110. `T_MMC_INTEGRALEXCHANGEENTRY` — T_MMC_INTEGRALEXCHANGEENTRY(会员积分兑换单分录)

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | FENTRYID | bigint | - | ✓ | PK |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_MMC_INTEGRALEXCHANGE.FID |
| 3 | FGOODSID | 商品 | bigint | - | ✓ |  |
| 4 | FUNITID | 计量单位 | int | - | ✓ |  |
| 5 | FNUM | 数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FPERCOST | 单个消耗积分 | decimal(23,10) | 23 | ✓ |  |
| 7 | FALLCOST | 总的消耗积分 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_INTEGRALEXCHANGEENTRY.FID` → `T_MMC_INTEGRALEXCHANGE.FID` （Reference_75）

### 111. `T_MMC_INTEGRALEXCHANGE_L` — T_MMC_INTEGRALEXCHANGE_L(会员积分兑换单多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | bigint | - | ✓ |  |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_MMC_INTEGRALEXCHANGE.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FDESCRIPTION | 说明 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_INTEGRALEXCHANGE_L.FID` → `T_MMC_INTEGRALEXCHANGE.FID` （Reference_74）

### 112. `T_MMC_INTEGRALORG` — T_MMC_INTEGRALORG(会员积分组织范围)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录主键 | bigint | - | ✓ | PK |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_MMC_INTEGRALRULE.FID |
| 3 | FORGID | 组织ID | bigint | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_INTEGRALORG.FID` → `T_MMC_INTEGRALRULE.FID` （Reference_69）

### 113. `T_MMC_INTEGRALRULE_L` — T_MMC_INTEGRALRULE_L(会员积分多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | bigint | - | ✓ |  |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_MMC_INTEGRALRULE.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 说明 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_INTEGRALRULE_L.FID` → `T_MMC_INTEGRALRULE.FID` （Reference_67）

### 114. `T_MMC_MARKETINGISSUEMENTRY` — T_MMC_MARKETINGISSUEMENTRY(营销卷发放-按会员发放)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 外键 | int | - | ✓ | PK; FK→T_MMC_MARKETINGISSUE.FID |
| 2 | FMEMBERID | 会员ID | int | - | ✓ |  |
| 3 | FENTRYID | 主键 | int | - | ✓ | PK |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_MARKETINGISSUEMENTRY.FID` → `T_MMC_MARKETINGISSUE.FID` （Reference_85）

### 115. `T_MMC_MARKETINGISSUETENTRY` — T_MMC_MARKETINGISSUETENTRY(营销券发放-按等级发放详细表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | int | - | ✓ | PK |
| 2 | FID | 外键 | int | - | ✓ | PK; FK→T_MMC_MARKETINGISSUE.FID |
| 3 | FMEMBERTYPEID | 会员种类ID | INT | - | ✓ |  |
| 4 | FMEMBERLEVELID | 会员等级ID | int | - | ✓ |  |
| 5 | FISCHECKED | 是否选中 | char(1) | 1 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_MARKETINGISSUETENTRY.FID` → `T_MMC_MARKETINGISSUE.FID` （Reference_84）

### 116. `T_MMC_MARKETINGISSUEYENTRY` — T_MMC_MARKETINGISSUEYENTRY(营销卷发放-营销券详细表)

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 外键 | int | - | ✓ | PK; FK→T_MMC_MARKETINGISSUE.FID |
| 2 | FMARKETINGID | 营销卷ID | int | - | ✓ |  |
| 3 | FENTRYID | 主键 | int | - | ✓ | PK |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_MARKETINGISSUEYENTRY.FID` → `T_MMC_MARKETINGISSUE.FID` （Reference_83）

### 117. `T_MMC_MARKETINGISSUE_L` — T_MMC_MARKETINGISSUE_L(营销卷发放多语言)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FID | 营销券发放ID | bigint | - | ✓ | PK; FK→T_MMC_MARKETINGISSUE.FID |
| 3 | FLOCALEID | 语言标头ID | bigint | - | ✓ |  |
| 4 | FMARKETINGVOLUMENAMES | 营销券发放情况 | nvarchar(500) | 500 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_MARKETINGISSUE_L.FID` → `T_MMC_MARKETINGISSUE.FID` （Reference_88）

### 118. `T_MMC_MARKETING_L` — T_MMC_MARKETING_L(营销卷多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | bigint | - | ✓ |  |
| 2 | FID | 营销卷ID | bigint | - | ✓ | PK; FK→T_MMC_MARKETING.FID |
| 3 | FLOCALEID | 语言标头ID | bigint | - | ✓ |  |
| 4 | FMARKETINGTITLE | 营销卷标题 | nvarchar(255) | 255 | ✓ |  |
| 5 | FMARKETINGCONTENT | 营销卷内容 | nvarchar(500) | 500 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_MARKETING_L.FID` → `T_MMC_MARKETING.FID` （Reference_82）

### 119. `T_MMC_MEMBERACCOUNT` — T_MMC_MEMBERACCOUNT(会员帐户信息)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 分录主键 | bigint | - | ✓ |  |
| 2 | FID | 会员ID | bigint | - | ✓ | PK; FK→T_ECC_MEMBER.FID |
| 3 | FCARDID | 会员卡ID | bigint | - | ✓ |  |
| 4 | FACCOUNTTYPEID | 帐户类型 | int | - | ✓ |  |
| 5 | FMAINBALANCE | 主帐户余额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FPRESENTBALANCE | 赠送帐户余额 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_MEMBERACCOUNT.FID` → `T_ECC_MEMBER.FID` （Reference_65）

### 120. `T_MMC_MEMBERACCOUNTTYPE_L` — T_MMC_MEMBERACCOUNTTYPE_L(会员账户类型_多语言表)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | int | - | ✓ |  |
| 2 | FID | 会员账户类型ID | bigint | - | ✓ | PK; FK→T_MMC_MEMBERACCOUNTTYPE.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(30) | 30 | ✓ |  |
| 5 | FDESCRIPTION | 说明 | nvarchar(255) | 255 | ✓ |  |
| 6 | FUNIT | 账户计量单位 | nvarchar(10) | 10 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_MEMBERACCOUNTTYPE_L.FID` → `T_MMC_MEMBERACCOUNTTYPE.FID` （Reference_71）

### 121. `T_MMC_MEMBERPRIVILEGE_L` — T_MMC_MEMBERPRIVILEGE_L(会员特权多语言表)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键ID | bigint | - | ✓ |  |
| 2 | FID | 单头ID | bigint | - | ✓ | PK; FK→T_MMC_MEMBERPRIVILEGE.FID |
| 3 | FLOCALEID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_MEMBERPRIVILEGE_L.FID` → `T_MMC_MEMBERPRIVILEGE.FID` （Reference_66）

### 122. `T_MMC_ORGSCOPE` — T_MMC_ORGSCOPE(组织范围)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | EntryId | int | - | ✓ | PK |
| 2 | FID | 主体FID | bigint | - | ✓ | PK; FK→T_MMC_PREDEPOSIT_BILL.FID |
| 3 | FOrgScopeID | 编码 | int | - | ✓ |  |
| 4 | FORGENTRY | 名称 | int | - | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_ORGSCOPE.FID` → `T_MMC_PREDEPOSIT_BILL.FID` （Reference_83）

### 123. `T_MMC_PREDEPOSITRULE_L` — T_MMC_PREDEPOSITRULE_L(会员预存款规则_多语言)

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | FPKID | int | - | ✓ |  |
| 2 | FID | 会员预存款FID | int | - | ✓ | PK; FK→T_MMC_PREDEPOSITRULE.FID |
| 3 | FLocaleID | 语言标示 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 | ✓ |  |
| 5 | FDESCRIPTION | 说明 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_PREDEPOSITRULE_L.FID` → `T_MMC_PREDEPOSITRULE.FID` （Reference_73）

### 124. `T_MMC_PREDEPOSIT_BILL_L` — T_MMC_PREDEPOSIT_BILL_L(会员预存单多语言表)

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键FPKID | bigint | - | ✓ |  |
| 2 | FID | 会员预存单FID | bigint | - | ✓ | PK; FK→T_MMC_PREDEPOSIT_BILL.FID |
| 3 | FLocaleID | 语言id | int | - | ✓ |  |
| 4 | FCOMMENT | 备注 | nvarchar(255) | 255 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_PREDEPOSIT_BILL_L.FID` → `T_MMC_PREDEPOSIT_BILL.FID` （Reference_72）

### 125. `T_MMC_PREDEPOSIT_DETAIL` — T_MMC_PREDEPOSIT_DETAIL(规则明细)

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | EntryId | bigint | - | ✓ | PK |
| 2 | FID | 主体FID | int | - | ✓ | PK; FK→T_MMC_PREDEPOSIT_BILL.FID |
| 3 | FDEPOSITGLT | 存款金额>= | decimal(23,10) | 23 | ✓ |  |
| 4 | FDEPOSITLT | 存款金额< | decimal(23,10) | 23 | ✓ |  |
| 5 | FCASHGIVINGENTRY | 赠送固定金额 | decimal(23,10) | 23 | ✓ |  |
| 6 | FSCOREGIVINGENTRY | 赠送固定积分 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_MMC_PREDEPOSIT_DETAIL.FID` → `T_MMC_PREDEPOSIT_BILL.FID` （Reference_82）

### 126. `T_ECC_ACCESSMAC` — T_ECC_ACCESSMAC(可访问Mac)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FSOFTUNIQUECODE | 软件唯一码 | varchar(100) | 100 | ✓ |  |
| 3 | FMAC | Mac地址 | varchar(50) | 50 | ✓ |  |
| 4 | FIPADDRESS | IP地址 | varchar(200) | 200 |  |  |
| 5 | FISENABLE | 是否启用 | char(1) | 1 | ✓ |  |
| 6 | FISPASS | 是否通过认证 | char(1) | 1 | ✓ |  |
| 7 | FSTATUS | 运行状态 | char(1) | 1 | ✓ |  |
| 8 | FLASTRUNTIME | 最后运行时间 | datetime | - |  |  |
| 9 | FRUNNINGIP | 最后运行的IP | varchar(200) | 200 |  |  |
| 10 | FQUEUESTATUS | 队列运行状态 | char(1) | 1 |  |  |
| 11 | FQUEUERUNTIME | 队列最后运行时间 | datetime | - |  |  |

### 127. `T_ECC_ACCOUNTREPORT` — T_ECC_ACCOUNTREPORT(平台对账单)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FBALANCE | 支付宝账户余额 | decimal(23,10) | 23 | ✓ |  |
| 3 | FMEMO | 账号备注 | nvarchar(255) | 255 | ✓ |  |
| 4 | FALIPAYORDERNO | 支付宝订单号 | varchar(80) | 80 | ✓ |  |
| 5 | FOPTUSERID | 对方的支付宝ID | varchar(80) | 80 | ✓ |  |
| 6 | FMERCHANTORDERNO | 商户支付宝订单号 | varchar(255) | 255 | ✓ |  |
| 7 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 8 | FSELFUSERID | 自己的支付宝ID | varchar(80) | 80 | ✓ |  |
| 9 | FBUSINESSTYPE | 子业务类型 | varchar(30) | 30 | ✓ |  |
| 10 | FOUTAMOUNT | 支出金额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FTYPE | 账务类型 | varchar(30) | 30 | ✓ |  |
| 12 | FINAMOUNT | 收入金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FBILLNO | 单据编号 | varchar(80) | 80 | ✓ |  |
| 14 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 | ✓ |  |
| 15 | FSHOPID | 网店 | bigint | - | ✓ |  |

### 128. `T_ECC_AFTERSALEORDERENTRY_LK` — T_ECC_AFTERSALEORDERENTRY_LK（售后申请单关联表）

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLINKID | 关联ID(主键) | int | - | ✓ |  |
| 2 | FENTRYID | 当前分录ID | int | - | ✓ | PK |
| 3 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 4 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 5 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 6 | FSTABLEID | 来源表ID | int | - | ✓ |  |
| 7 | FSTABLENAME | 源单表名 | varchar(30) | 30 | ✓ |  |
| 8 | FSBILLID | 源单单据内码 | int | - | ✓ |  |
| 9 | FSID | 源单单据行内码 | int | - | ✓ |  |
| 10 | FBASEQTY | 控制字段 | decimal(23,10) | 23 | ✓ |  |
| 11 | FBASEQTYOLD | 控制字段旧值 | decimal(23,10) | 23 | ✓ |  |
| 12 | FLNKTRACKERID | 状态图ID | nvarchar(100) | 100 | ✓ |  |
| 13 | FLNKSSTATE | 状态图中状态 | nvarchar(100) | 100 | ✓ |  |
| 14 | FLNKAMOUNT | 控制字段值 | decimal(23,10) | 23 | ✓ |  |

### 129. `T_ECC_AUTOAUDITORDER` — T_ECC_AUTOAUDITORDER(智能审单规则)

- 字段 **23** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FBILLNO | 编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FBILLNAME | 名称 | nvarchar(50) | 50 |  |  |
| 4 | FEXECUTETIMESPAN | 执行时间间隔(分钟) | int | - | ✓ |  |
| 5 | FAUDITORDERRANGE | 审单范围(分钟) | int | - | ✓ |  |
| 6 | FSTARTTIME | 开始时间 | datetime | - | ✓ |  |
| 7 | FENDTIME | 结束时间 | datetime | - | ✓ |  |
| 8 | FEXCUTETIME | 下次执行时间 | datetime | - |  |  |
| 9 | FEXCUTEQTY | 执行次数 | char(1) | 1 | ✓ |  |
| 10 | FCONDITIONS | 过滤条件 | nvarchar(2000) | 2000 |  |  |
| 11 | FCONDITIONSQL | 过滤脚本 | nvarchar(2000) | 2000 |  |  |
| 12 | FREMARKS | 描述 | nvarchar(500) | 500 |  |  |
| 13 | FLASTEXCUTESTATUS | 最近一次处理情况 | nvarchar(255) | 255 |  |  |
| 14 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 15 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 16 | FCREATORID | 创建人 | int | - | ✓ |  |
| 17 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 18 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 19 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 20 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 21 | FAPPROVERDATE | 审核日期 | datetime | - |  |  |
| 22 | FFORBIDID | 禁用用户 | int | - | ✓ |  |
| 23 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |

### 130. `T_ECC_DISTRIBUTIONRULES` — T_ECC_DISTRIBUTIONRULES(配送规则)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FSALEORGID | 销售组织 | int | - | ✓ |  |
| 3 | FSHOPID | 网店编码 | bigint | - | ✓ |  |
| 4 | FMATERIALGROUPID | 物料组编码 | int | - | ✓ |  |
| 5 | FMATERIALID | 物料编码 | int | - | ✓ |  |
| 6 | FCOUNTRYID | 国家 | bigint | - | ✓ |  |
| 7 | FREGIONID | 省市 | bigint | - | ✓ |  |
| 8 | FCITYID | 城市 | bigint | - | ✓ |  |
| 9 | FCOUNTYID | 区县 | bigint | - | ✓ |  |
| 10 | FSTREETID | 街道 | bigint | - | ✓ |  |
| 11 | FSTOCKORGID | 库存组织编码 | int | - | ✓ |  |
| 12 | FSTOCKID | 仓库编码 | int | - | ✓ |  |
| 13 | FLEVEL | 优先级 | int | - | ✓ |  |
| 14 | FBILLSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 15 | FFORBIDDENSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 16 | FCREATORID | 创建人 | int | - | ✓ |  |
| 17 | FCREATEDATE | 创建时间 | datetime | - |  |  |
| 18 | FLASTMODIFIERID | 最后修改人 | int | - | ✓ |  |
| 19 | FLASTMODIFYDATE | 最后修改时间 | datetime | - |  |  |
| 20 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 21 | FAPPROVEDATE | 审核时间 | datetime | - |  |  |
| 22 | FNUMBER | 配送规则编码 | nvarchar(50) | 50 | ✓ |  |

### 131. `T_ECC_DISTRIBUTIONRULESLOG` — T_ECC_DISTRIBUTIONRULESLOG(配送规则修改记录)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FEntryID | FEntryID | bigint | - | ✓ |  |
| 3 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 4 | FDATE | 日期 | datetime | - |  |  |
| 5 | FTIME | 时间 | datetime | - |  |  |
| 6 | FMODIFYCONTENT | 修改内容 | datetime | - |  |  |
| 7 | FMODIFYCONTENT_Tag | FMODIFYCONTENT_Tag | image | - |  |  |

### 132. `T_ECC_DOWNLOADCOMMISSION` — T_ECC_DOWNLOADCOMMISSION(下载佣金表)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FUSERNAME | 会员名称 | int | - |  |  |
| 4 | FCOMMISSIONID | 佣金表ID | nvarchar(20) | 20 | ✓ |  |
| 5 | FSOURCESHOP | 来源网店 | int | - |  |  |
| 6 | FSOURCEORDERNUM | 来源订单号 | nvarchar(500) | 500 | ✓ |  |
| 7 | FSOURCEORDERITEMNUM | 来源订单行号 | nvarchar(500) | 500 | ✓ |  |
| 8 | FGOODNUMIID | 商品数字id | nvarchar(100) | 100 |  |  |
| 9 | FGOODS | 商品 | int | - |  |  |
| 10 | FCUSNUMBER | 商家编码 | nvarchar(200) | 200 |  |  |
| 11 | FONLINECREATEDATE | 线上创建日期 | datetime | - | ✓ |  |
| 12 | FONLINEMODIFYDATE | 线上修改日期 | datetime | - | ✓ |  |
| 13 | FSTATUS | 线上状态 | char(1) | 1 | ✓ |  |
| 14 | FCOMMISSIONAMOUNT | 佣金金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FBASECURRENCY | 币别 | int | - | ✓ |  |
| 16 | FMODIFIERID | 修改人 | int | - |  |  |
| 17 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 18 | FCREATORID | 创建人 | int | - | ✓ |  |
| 19 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 20 | FAPPROVERID | 审核人 | int | - |  |  |
| 21 | FAPPROVERDATE | 审核日期 | datetime | - |  |  |
| 22 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 |  |  |

### 133. `T_ECC_DOWNLOADLOSE` — T_ECC_DOWNLOADLOSE(漏单管理)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FORDERDATE | 订单日期 | datetime | - |  |  |
| 3 | FSHOPID | 网店 | bigint | - | ✓ |  |
| 4 | FCHECKRANG | 检测时间段 | char(1) | 1 | ✓ |  |
| 5 | FLOCALCOUNT | 线下记录数 | bigint | - | ✓ |  |
| 6 | FONLINECOUNT | 线上记录总数 | bigint | - | ✓ |  |
| 7 | FONLINECOUNT1 | 线上记录数(0_6) | bigint | - | ✓ |  |
| 8 | FONLINECOUNT2 | 线上记录数(6_12) | bigint | - | ✓ |  |
| 9 | FONLINECOUNT3 | 线上记录数(12_18) | bigint | - | ✓ |  |
| 10 | FONLINECOUNT4 | 线上记录数(18_24) | bigint | - | ✓ |  |
| 11 | FLOSTCOUNT | 漏单数 | bigint | - | ✓ |  |
| 12 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 13 | FCHECKRANGSTATUS | 时间段内的检测状态 | char(1) | 1 | ✓ |  |
| 14 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 15 | FLASTUPDATE | 最后检测时间 | datetime | - |  |  |
| 16 | FERRORMESSAGE | 异常信息 | varchar(4000) | 4000 |  |  |
| 17 | FCHECKTIME | 检测时间(废弃) | char(1) | 1 | ✓ |  |
| 18 | FCREATE | 时间(废弃) | datetime | - |  |  |

### 134. `T_ECC_DOWNLOADQUEUE` — T_ECC_DOWNLOADQUEUE(下载队列)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FQUEUETYPE | 队列类型 | char(1) | 1 |  |  |
| 3 | FSHOPID | 网店 | bigint | - | ✓ |  |
| 4 | FSHOPTYPE | 网店类型 | varchar(30) | 30 |  |  |
| 5 | FOBJECTID | 下载的对象ID | varchar(255) | 255 | ✓ |  |
| 6 | FOBJECTTIME | 下载对象创建日期 | datetime | - |  |  |
| 7 | FSTATUS | 状态 | char(1) | 1 |  |  |
| 8 | FDOWNLOADCOUNT | 尝试下载次数 | int | - | ✓ |  |
| 9 | FERRORMESSAGE | 出错日志 | varchar(4000) | 4000 |  |  |
| 10 | FOBJECTJSON | 对象JSON | image | - |  |  |
| 11 | FLASTUPDATETIME | 下载时间 | datetime | - |  |  |
| 12 | FSRCTYPE | 下载来源类型 | char(1) | 1 | ✓ |  |
| 13 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 14 | FOBJECTBILLSTATUS | 下载对象状态 | char(1) | 1 |  |  |
| 15 | FOBJECTACTION | 下载对象动作 | char(1) | 1 |  |  |
| 16 | FLOCALPKID | 线下对象ID | varchar(255) | 255 |  |  |
| 17 | FCREATORID | 创建人 | int | - | ✓ |  |
| 18 | FORDERJSON | 订单JSON | ntext | - |  |  |

### 135. `T_ECC_DOWNLOADQUEUELOCK` — T_ECC_DOWNLOADQUEUELOCK(下载队列锁)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | bigint | - | ✓ | PK |
| 2 | FOBJECTID | 下载对象ID | varchar(255) | 255 |  |  |
| 3 | FSHOPID | 网店ID | bigint | - |  |  |
| 4 | FQUEUETYPE | 队列类型 | char(1) | 1 |  |  |
| 5 | FUNIQUEKEY | 读取Key | varchar(255) | 255 |  |  |
| 6 | FCREATETIME | 创建时间 | datetime | - |  |  |

### 136. `T_ECC_DOWNLOADTASK` — T_ECC_DOWNLOADTASK(下载任务)

- 字段 **20** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 任务ID | bigint | - | ✓ | PK |
| 2 | FPARAMBEGINTIME | 任务参数_开始时间(废弃) | datetime | - |  |  |
| 3 | FPARAMENDTIME | 任务参数_结束时间(废弃) | datetime | - |  |  |
| 4 | FPARAMORDERNO | 任务参数_订单编号 | nvarchar(500) | 500 |  |  |
| 5 | FPARAMSHOPID | 任务参数_网店ID | varchar(255) | 255 |  |  |
| 6 | FPARAMSHOPNAME | 任务参数_网店名称 | nvarchar(500) | 500 |  |  |
| 7 | FRECORDCOUNT | 下载总的记录数 | bigint | - | ✓ |  |
| 8 | FRECORDCOMPLETE | 已完成下载的总数 | bigint | - | ✓ |  |
| 9 | FRECORDUPDATE | 更新的记录数 | bigint | - | ✓ |  |
| 10 | FRECORDNEW | 新增的记录数 | bigint | - | ✓ |  |
| 11 | FRECORDEXCEPTION | 异常的记录数 | bigint | - | ✓ |  |
| 12 | FCREATETIME | 任务开始时间 | datetime | - |  |  |
| 13 | FENDTIME | 任务结束时间 | datetime | - |  |  |
| 14 | FSTATUS | 任务状态 | char(1) | 1 | ✓ |  |
| 15 | FCREATORID | 任务创建人 | int | - | ✓ |  |
| 16 | FISEXCEPTION | 是否有异常 | char(1) | 1 | ✓ |  |
| 17 | FRECORDERROR | 出错记录数 | bigint | - | ✓ |  |
| 18 | FERRORMESSAGE | 出错信息 | varchar(4000) | 4000 |  |  |
| 19 | FSRCTYPE | 任务来源 | char(1) | 1 | ✓ |  |
| 20 | FPARAMTIME | 任务参数_下载时间 | varchar(2000) | 2000 |  |  |

### 137. `T_ECC_DRAWBILL` — T_ECC_DRAWBILL(提款申请表)

- 字段 **31** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FBILLNO | 单据编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FALIPAYACCOUNT | 支付宝账号 | nvarchar(100) | 100 | ✓ |  |
| 4 | FUNIONPAY | 银联账号 | nvarchar(100) | 100 | ✓ |  |
| 5 | FWEIXINACCOUNT | 微信账号 | nvarchar(100) | 100 | ✓ |  |
| 6 | FAPPLYDATE | 申请时间 | datetime | - |  |  |
| 7 | FPERSONID | 提现人ID | nvarchar(50) | 50 | ✓ |  |
| 8 | FSOURCEORDERNUM | 来源申请单号 | nvarchar(500) | 500 | ✓ |  |
| 9 | FALIPAYNAME | 支付宝姓名 | nvarchar(100) | 100 | ✓ |  |
| 10 | FUNIONPAYNAME | 银联姓名 | nvarchar(100) | 100 | ✓ |  |
| 11 | FWEIXINNAME | 微信姓名 | nvarchar(100) | 100 | ✓ |  |
| 12 | FONLINECREATEDATE | 线上创建时间 | datetime | - |  |  |
| 13 | FONLINEMODIFYDATE | 线上修改时间 | datetime | - |  |  |
| 14 | FDRAWTYPE | 提现类型 | char(1) | 1 | ✓ |  |
| 15 | FSTATUS | 线上状态 | char(1) | 1 | ✓ |  |
| 16 | FCHECKSTATUS | 对账状态 | char(1) | 1 | ✓ |  |
| 17 | FAMOUNT | 提现金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FBASECURRENCY | 币别 | int | - | ✓ |  |
| 19 | FMODIFYDATE | 修改时间 | datetime | - |  |  |
| 20 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 21 | FCREATORID | 创建人 | int | - | ✓ |  |
| 22 | FCREATEDATE | 创建日期 | datetime | - | ✓ |  |
| 23 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 24 | FAPPROVERDATE | 审核日期 | datetime | - |  |  |
| 25 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 26 | FSOURCESHOP | 来源网店 | int | - | ✓ |  |
| 27 | FREMARKS | 描述 | nvarchar(2000) | 2000 | ✓ |  |
| 28 | FPAYUSERID | 付款人 | int | - | ✓ |  |
| 29 | FPAYDATE | 付款日期 | datetime | - |  |  |
| 30 | FUSERNAME | 会员名称 | nvarchar(100) | 100 | ✓ |  |
| 31 | FPAYSTATUS | 付款状态 | char(1) | 1 | ✓ |  |

### 138. `T_ECC_GOODSINVUPLOADLOG` — T_ECC_GOODSINVUPLOADLOG(商品库存上传日志)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FTRANSID | 事务ID | varchar(36) | 36 | ✓ |  |
| 3 | FUPLOADTYPE | 上传类型 | char(1) | 1 | ✓ |  |
| 4 | FGOODSID | 商品内码 | int | - | ✓ |  |
| 5 | FNETSHOPID | 网店内码 | int | - | ✓ |  |
| 6 | FNUMIID | 商品数字ID | varchar(80) | 80 | ✓ |  |
| 7 | FGOODSKUIDS | SKU数字ID集合 | varchar(1000) | 1000 | ✓ |  |
| 8 | FUPLOADQUANTITIES | 上传数量集合 | varchar(1000) | 1000 | ✓ |  |
| 9 | FISSUCCESS | 上传是否成功 | char(1) | 1 | ✓ |  |
| 10 | FREMARK | 备注 | ntext | - | ✓ |  |
| 11 | FUPLOADUSERID | 上传人 | int | - | ✓ |  |
| 12 | FUPLOADTIME | 上传时间 | datetime | - | ✓ |  |
| 13 | FCREATORID | 创建人 | int | - | ✓ |  |
| 14 | FCREATEDATE | 创建时间 | datetime | - | ✓ |  |

### 139. `T_ECC_INCREMENTDOWN` — T_ECC_INCREMENTDOWN(增量下载日志)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FSHOPID | 网店 | bigint | - | ✓ |  |
| 3 | FOPROBJ | 操作对象 | char(1) | 1 | ✓ |  |
| 4 | FLASTMODIFYDATE | 最后修改时间 | datetime | - |  |  |
| 5 | FMODIFYEND | 修改结束时间 | datetime | - |  |  |

### 140. `T_ECC_INVENTORY` — T_ECC_INVENTORY(电商库存综合查询表)

- 字段 **19** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | bigint | - | ✓ | PK |
| 2 | FTRANSID | 事务ID | varchar(36) | 36 | ✓ |  |
| 3 | FSTOCKORGID | 库存组织 | int | - | ✓ |  |
| 4 | FSTOCKID | 仓库内码 | int | - | ✓ |  |
| 5 | FMATERIALID | 物料内码 | int | - | ✓ |  |
| 6 | FAUXPROPID | 辅助属性内码 | int | - | ✓ |  |
| 7 | FBASEUNITID | 基本单位内码 | int | - | ✓ |  |
| 8 | FBASEQTY | 库存量(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 9 | FBASELOCKQTY | 锁库量(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 10 | FBASEAVBQTY | 可用量(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 11 | FBASETRANSITQTY | 在途量(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 12 | FBASELEDGERQTY | 台账量(基本单位) | decimal(23,10) | 23 | ✓ |  |
| 13 | FSTOCKUNITID | 库存主单位内码 | int | - | ✓ |  |
| 14 | FQTY | 库存量(库存主单位) | decimal(23,10) | 23 | ✓ |  |
| 15 | FLOCKQTY | 锁库量(库存主单位) | decimal(23,10) | 23 | ✓ |  |
| 16 | FAVBQTY | 可用量(库存主单位) | decimal(23,10) | 23 | ✓ |  |
| 17 | FTRANSITQTY | 在途量(库存主单位) | decimal(23,10) | 23 | ✓ |  |
| 18 | FLEDGERQTY | 台账量(库存主单位) | decimal(23,10) | 23 | ✓ |  |
| 19 | FQUERYTIME | 查询时间 | datetime | - | ✓ |  |

### 141. `T_ECC_KD100LOGISTICSCOM` — T_ECC_KD100LOGISTICSCOM(订单100物流公司表)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK |
| 2 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 3 | FCODE | 编码 | nvarchar(100) | 100 | ✓ |  |

### 142. `T_ECC_LOGISTICSCOM` — T_ECC_LOGISTICSCOM(平台物流公司)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FSHOPTYPE | 网店类型 | varchar(20) | 20 | ✓ |  |
| 3 | FSHOPID | 网店 | bigint | - | ✓ |  |
| 4 | FCODE | 代码 | varchar(50) | 50 | ✓ |  |
| 5 | FNAME | 简称 | nvarchar(50) | 50 | ✓ |  |
| 6 | FREGMAILNO | 运单号验证正则表达式 | varchar(500) | 500 | ✓ |  |
| 7 | FCOMID | 物流公司标识 | varchar(50) | 50 | ✓ |  |
| 8 | FPHONE | 电话 | varchar(30) | 30 | ✓ |  |

### 143. `T_ECC_LOSEMANAGER` — T_ECC_LOSEMANAGER(漏单管理)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FSHOPID | 网店 | bigint | - | ✓ |  |
| 3 | FBEGINTIME | 检测开始时间 | datetime | - |  |  |
| 4 | FENDTIME | 检测结束时间 | datetime | - |  |  |
| 5 | FLOCALCOUNT | 线下订单数 | bigint | - |  |  |
| 6 | FONLINECOUNT | 线上订单数 | bigint | - |  |  |
| 7 | FDOWNCOUNT | 自动下载漏单数 | bigint | - |  |  |
| 8 | FERRMSG | 异常信息 | varchar(4000) | 4000 |  |  |
| 9 | FCREATETIME | 创建时间 | datetime | - |  |  |

### 144. `T_ECC_NETORDERENTRY_LK` — T_ECC_NETORDERENTRY_LK(订单关联表)

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLINKID | 关联ID(主键) | int | - | ✓ |  |
| 2 | FENTRYID | 当前分录ID | int | - | ✓ | PK |
| 3 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 4 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 5 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 6 | FSTABLEID | 来源表ID | int | - | ✓ |  |
| 7 | FSTABLENAME | 源单表名 | varchar(30) | 30 | ✓ |  |
| 8 | FSBILLID | 源单单据内码 | int | - | ✓ |  |
| 9 | FSID | 源单单据行内码 | int | - | ✓ |  |
| 10 | FBASEQTY | 控制字段 | decimal(23,10) | 23 | ✓ |  |
| 11 | FBASEQTYOLD | 控制字段旧值 | decimal(23,10) | 23 | ✓ |  |
| 12 | FLNKTRACKERID | 状态图ID | nvarchar(100) | 100 | ✓ |  |
| 13 | FLNKSSTATE | 状态图中状态 | nvarchar(100) | 100 | ✓ |  |
| 14 | FLNKAMOUNT | 控制字段值 | decimal(23,10) | 23 | ✓ |  |

### 145. `T_ECC_ORDERDATAUNIQUE` — T_ECC_ORDERDATAUNIQUE(B2C订单数据唯一表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(900) | 900 | ✓ | PK |
| 2 | FCreateTime | 创建时间 | datetime | - |  |  |

### 146. `T_ECC_PICKDELIVERYENTRY_LK` — T_ECC_PICKDELIVERYENTRY_LK（拣配单关联表）

- 字段 **14** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FLINKID | 关联ID(主键) | int | - | ✓ |  |
| 2 | FENTRYID | 当前分录ID | int | - | ✓ | PK |
| 3 | FFLOWID | 流程图标识 | varchar(36) | 36 | ✓ |  |
| 4 | FFLOWLINEID | 流程图路线标识 | int | - | ✓ |  |
| 5 | FRULEID | 转换规则标识 | varchar(36) | 36 | ✓ |  |
| 6 | FSTABLEID | 来源表ID | int | - | ✓ |  |
| 7 | FSTABLENAME | 源单表名 | varchar(30) | 30 | ✓ |  |
| 8 | FSBILLID | 源单单据内码 | int | - | ✓ |  |
| 9 | FSID | 源单单据行内码 | int | - | ✓ |  |
| 10 | FBASEQTY | 控制字段 | decimal(23,10) | 23 | ✓ |  |
| 11 | FBASEQTYOLD | 控制字段旧值 | decimal(23,10) | 23 | ✓ |  |
| 12 | FLNKTRACKERID | 状态图ID | nvarchar(100) | 100 | ✓ |  |
| 13 | FLNKSSTATE | 状态图中状态 | nvarchar(100) | 100 | ✓ |  |
| 14 | FLNKAMOUNT | 控制字段值 | decimal(23,10) | 23 | ✓ |  |

### 147. `T_ECC_RECEIVEBILL` — T_ECC_RECEIVEBILL(订单收款单)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(60) | 60 | ✓ |  |
| 4 | FNETORDERSOURCE | 来源网店 | bigint | - | ✓ |  |
| 5 | FSOURCEORDERNUM | 来源订单号 | varchar(80) | 80 | ✓ |  |
| 6 | FORDERBILLNO | 订单编号 | nvarchar(60) | 60 | ✓ |  |
| 7 | FCUSTOMERID | 客户 | int | - | ✓ |  |
| 8 | FSHOPSALEORGID | 销售组织 | int | - | ✓ |  |
| 9 | FSETTLEMENTORGID | 结算组织 | int | - | ✓ |  |
| 10 | FDISCOUNTFEE | 退款总额 | decimal(23,10) | 23 | ✓ |  |
| 11 | FDISCOUNTFEE2 | 退款总额本位币 | decimal(23,10) | 23 | ✓ |  |
| 12 | FRECEIVEAMT | 收款总额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FRECEIVEAMT2 | 收款总额本位币 | decimal(23,10) | 23 | ✓ |  |
| 14 | FBALANCE | 实收金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FBALANCE2 | 实收金额本位币 | decimal(23,10) | 23 | ✓ |  |
| 16 | FBILLSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 17 | FPAYSTATUS | 支付状态 | int | - | ✓ |  |
| 18 | FWRITTENOFFSTATUS | 核销状态 | char(1) | 1 | ✓ |  |
| 19 | FWRITTENOFFDATE | 核销日期 | datetime | - |  |  |
| 20 | FSETTLEMENTCURRENCY | 结算币别 | int | - | ✓ |  |
| 21 | FBASECURRENCY | 本位币 | int | - | ✓ |  |
| 22 | FCREATORID | 创建人 | int | - | ✓ |  |
| 23 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 24 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 25 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 26 | FAUDITORID | 审核人 | int | - | ✓ |  |
| 27 | FCREATEDATE2 | 审核日期 | datetime | - |  |  |

### 148. `T_ECC_RECEIVEBILLENTRY` — T_ECC_RECEIVEBILLENTRY(订单收款单分录)

- 字段 **24** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | int | - | ✓ | PK |
| 2 | FID | FID | int | - | ✓ | PK |
| 3 | FBILLID | 账单编号 | varchar(80) | 80 | ✓ |  |
| 4 | FACCOUNTID | 科目编号 | varchar(80) | 80 | ✓ |  |
| 5 | FORDERBILLNO | 订单编号 | varchar(80) | 80 | ✓ |  |
| 6 | FTRADEID | 交易订单编号 | varchar(80) | 80 | ✓ |  |
| 7 | FORDERID | 交易子订单编号 | varchar(80) | 80 | ✓ |  |
| 8 | FDEALAMT | 交易金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FBILLAMT | 账单金额 | decimal(23,10) | 23 | ✓ |  |
| 10 | FRECORDTIME | 记账时间 | datetime | - |  |  |
| 11 | FBIZTIME | 业务时间 | datetime | - |  |  |
| 12 | FRECEIVEAMT | 收款总额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FPAYTIME | 支付时间 | datetime | - |  |  |
| 14 | FALIPAYID | 支付宝账户编号 | varchar(80) | 80 |  |  |
| 15 | FALIPAYMAIL | 支付宝账户名称 | varchar(255) | 255 | ✓ |  |
| 16 | FOBJALIPAYID | 目标支付宝账户编号 | varchar(80) | 80 | ✓ |  |
| 17 | FOBJALIPAYMAIL | 目标支付宝账户名称 | varchar(255) | 255 | ✓ |  |
| 18 | FALIPAYOUTNO | 支付宝商户订单号 | varchar(255) | 255 | ✓ |  |
| 19 | FALIPAYNOTICE | 支付宝备注 | varchar(255) | 255 | ✓ |  |
| 20 | FPAYSTATUS | 支付状态 | char(1) | 1 | ✓ |  |
| 21 | FCREATETIME | 创建时间 | datetime | - |  |  |
| 22 | FMODIFYTIME | 修改时间 | datetime | - |  |  |
| 23 | FNUMIID | 所属商品编号 | varchar(80) | 80 | ✓ |  |
| 24 | FALIPAYNO | 支付宝交易号 | varchar(80) | 80 | ✓ |  |

### 149. `T_ECC_STOCKBILLDATAUNIQUE` — T_ECC_STOCKBILLDATAUNIQUE(电商销售出库单数据唯一表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | varchar(900) | 900 | ✓ | PK |
| 2 | FCreateTime | 创建时间 | datetime | - |  |  |

### 150. `T_ECC_SYSTEMPROFILE` — T_ECC_SYSTEMPROFILE(电商参数)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FSUBSYS | 子系统 | varchar(30) | 30 | ✓ |  |
| 3 | FNAME | 参数名 | varchar(30) | 30 | ✓ |  |
| 4 | FVALUE | 参数值 | varchar(200) | 200 | ✓ |  |

### 151. `T_ECC_TRANMITSTOCKDETAIL` — T_ECC_TRANMITSTOCKDETAIL(在途明细表)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK |
| 2 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 3 | FBILLNO | 单据编号 | nvarchar(60) | 60 | ✓ |  |
| 4 | FENTIRYID | 分录ID | int | - | ✓ |  |
| 5 | FSTOCKORGID | 库存组织ID | int | - | ✓ |  |
| 6 | FSTOCKID | 要货仓库 | int | - | ✓ |  |
| 7 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 8 | FBASEUNITID | 基本单位ID | int | - | ✓ |  |
| 9 | FBASETRANSITQTY | 基本在途数量 | decimal(23,10) | 23 | ✓ |  |
| 10 | FAUXPROPID | 辅助属性 | int | - | ✓ |  |

### 152. `T_ECC_TRANSITSTOCKSUMMARY` — T_ECC_TRANSITSTOCKSUMMARY(在途汇总表)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键ID | int | - | ✓ | PK |
| 2 | FMATERIALID | 物料ID | int | - | ✓ |  |
| 3 | FSTOCKID | 仓库ID | int | - | ✓ |  |
| 4 | FSTOCKORGID | 库存组织ID | int | - | ✓ |  |
| 5 | FBASEUNITID | 基本单位ID | int | - | ✓ |  |
| 6 | FBASETRANSITQTY | 基本在途数量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FSTOCKUNITID | 库存单位ID | int | - | ✓ |  |
| 8 | FSTOREUNITQTY | 库存在途数量 | decimal(23,10) | 23 | ✓ |  |
| 9 | FAUXPROPID | 辅助属性ID | int | - | ✓ |  |

### 153. `T_ECC_UPDATECONFIG` — T_ECC_UPDATECONFIG(状态更新配置表)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FFORMID | 表单标识 | varchar(50) | 50 | ✓ |  |
| 3 | FBILLTYPEID | 单据类型 | varchar(36) | 36 | ✓ |  |
| 4 | FROWTYPE | 行类型 | varchar(20) | 20 | ✓ |  |
| 5 | FUPDATESTATUS | 更新状态值 | char(1) | 1 | ✓ |  |

### 154. `T_ECC_VIRTUALORDERRULE` — T_ECC_VIRTUALORDERRULE(虚拟订单规则)

- 字段 **18** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 虚拟订单规则 | int | - | ✓ | PK |
| 2 | FBILLNO | 编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FBILLNAME | 名称 | nvarchar(50) | 50 |  |  |
| 4 | FSTARTTIME | 开始时间 | datetime | - |  |  |
| 5 | FENDTIME | 结束时间 | datetime | - |  |  |
| 6 | FREMARKS | 描述信息 | nvarchar(500) | 500 |  |  |
| 7 | FDOCUMENTSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 8 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 9 | FCONDITIONS | 过滤条件 | nvarchar(2000) | 2000 | ✓ |  |
| 10 | FCONDITIONSQL | 条件脚本 | nvarchar(2000) | 2000 | ✓ |  |
| 11 | FCREATORID | 创建人 | int | - | ✓ |  |
| 12 | FCREATEDATE | 创建时间 | datetime | - | ✓ |  |
| 13 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 14 | FMODIFYDATE | 修改时间 | datetime | - |  |  |
| 15 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 16 | FAPPROVERDATE | 审核时间 | datetime | - |  |  |
| 17 | FFORBIDID | 禁用人 | int | - | ✓ |  |
| 18 | FFORBIDDATE | 禁用日期 | datetime | - |  |  |

### 155. `T_ECC_WAYBILLLOG` — T_ECC_WAYBILLLOG(电子面单操作日志)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FPACKAGENO | 包裹号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FLOGISTICNUM | 物流单号 | varchar(50) | 50 | ✓ |  |
| 4 | FOPERATETYPE | 操作类型 | char(1) | 1 | ✓ |  |
| 5 | FOPERATESOURCE | 操作来源 | char(1) | 1 | ✓ |  |
| 6 | FLOGISTICSTYPEID | 物流公司 | bigint | - | ✓ |  |
| 7 | FCREATORID | 创建人 | int | - | ✓ |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |

### 156. `T_MMC_GLOBALMEMBERMATCHCOND` — T_MMC_GLOBALMEMBERMATCHCOND(全网会员匹配条件)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FMATCHFIELD | 字段 | varchar(30) | 30 | ✓ |  |
| 3 | FMATCHOP | 逻辑 | varchar(30) | 30 | ✓ |  |

### 157. `T_MMC_MARKETINGISSUEDETAIL` — T_MMC_MARKETINGISSUEDETAIL(营销卷按等级会员发放中间表)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FMARKISSUEFID | 营销卷发放ID | int | - | ✓ |  |
| 3 | FMEMBERID | 会员ID | int | - | ✓ |  |
| 4 | FMEMBERTYPEID | 种类ID | int | - | ✓ |  |
| 5 | FMEMBERLEVELID | 等级ID | int | - | ✓ |  |
| 6 | FMARKETINGID | 营销卷ID | int | - | ✓ |  |
| 7 | FISENABLED | 是否有效 | varchar(20) | 20 | ✓ |  |

### 158. `T_MMC_MEMBERCARD` — T_MMC_MEMBERCARD(会员卡)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 卡ID | bigint | - | ✓ | PK |
| 2 | FNUMBER | 卡编号 | nvarchar(30) | 30 | ✓ |  |
| 3 | FMEMBERID | 会员 | int | - | ✓ |  |
| 4 | FVALIDPERIOD | 卡有限期(天) | int | - | ✓ |  |
| 5 | FEFFECTIVEDATE | 生效日期 | datetime | - |  |  |
| 6 | FEXPIRYDATE | 失效日期 | datetime | - |  |  |
| 7 | FCARDLEVEL | 卡级别 | nvarchar(36) | 36 | ✓ |  |
| 8 | FCARDSTATUS | 卡状态 | nvarchar(36) | 36 | ✓ |  |
| 9 | FCARDTYPE | 卡种类 | nvarchar(36) | 36 | ✓ |  |
| 10 | FCREATORID | 创建人 | int | - | ✓ |  |
| 11 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 12 | FMODIFIERID | 最后修改人 | int | - | ✓ |  |
| 13 | FMODIFYDATE | 最后修改日期 | datetime | - |  |  |
| 14 | FAPPROVERID | 审核人 | int | - | ✓ |  |
| 15 | FAPPROVEDATE | 审核日期 | datetime | - |  |  |

### 159. `T_OOC_DELIVERYTASK` — T_OOC_DELIVERYTASK(O2O配送任务)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | bigint | - | ✓ | PK |
| 2 | FNUMBER | 任务编码 | varchar(30) | 30 | ✓ |  |
| 3 | FORDERID | 订单 | int | - | ✓ |  |
| 4 | FNAME | 任务内容 | nvarchar(255) | 255 | ✓ |  |
| 5 | FSTATUS | 任务状态 | char(1) | 1 | ✓ |  |
| 6 | FORDERTIME | 订单日期 | datetime | - |  |  |
| 7 | FCUSTOMERID | 客户 | int | - | ✓ |  |
| 8 | FRECEIVERADDRESS | 收货地址 | nvarchar(255) | 255 | ✓ |  |
| 9 | FCONTACTPERSON | 联系人 | nvarchar(30) | 30 | ✓ |  |
| 10 | FCONTACTPHONE | 联系人电话 | varchar(30) | 30 | ✓ |  |
| 11 | FDELIVERYTIME | 配送时间 | datetime | - |  |  |
| 12 | FAMOUNT | 配送金额 | decimal(23,10) | 23 | ✓ |  |
| 13 | FLONGITUDE | 经度 | varchar(30) | 30 | ✓ |  |
| 14 | FLATITUDE | 纬度 | varchar(30) | 30 | ✓ |  |
| 15 | FREMARK | 备注 | nvarchar(255) | 255 | ✓ |  |
| 16 | FCREATEDATE | 创建日期 | datetime | - |  |  |

## 三、本模块外键清单

| 约束名 | 父表 | 父列 | 子表 | 子列 |
|---|---|---|---|---|
| R_ECC_LOGISTICS_TYPE | `T_ECC_LOGISTICSAREA` | FID | `T_ECC_LOGISTICSAREADETAIL` | FTYPEID |
| R_T_ECC_LOGISTICSATYPE_L | `T_ECC_LOGISTICSAREA` | FID | `T_ECC_LOGISTICSAREA_L` | FID |
| R_T_ECC_LOGISTICSDT_L | `T_ECC_LOGISTICSAREADETAIL` | FDETAILID | `T_ECC_LOGISTICSAREADETAIL_L` | FDETAILID |
| Reference_32 | `T_ECC_MEMBERLEVEL` | FID | `T_ECC_MEMBERLEVEL_L` | FID |
| R_T_ECC_SHIPPINGTYPEPT_L | `T_ECC_SHIPPINGTYPEPT` | FID | `T_ECC_SHIPPINGTYPEPT_L` | FID |
| Reference_31 | `T_ECC_MEMBERTYPE` | FID | `T_ECC_MEMBERTYPE_L` | FID |
| Reference_48 | `T_ECC_ORDERBILLPROCESS` | FID | `T_ECC_ORDERBILLPROCESSENTRY` | FID |
| Reference_51 | `T_ECC_DELIVERY` | FID | `T_ECC_DELIVERYENTRY` | FID |
| R_ECC_CARRYADDRESS_L | `T_ECC_CARRYADDRESS` | FID | `T_ECC_CARRYADDRESS_L` | FID |
| Reference_6 | `T_ECC_SUITE_GROUP` | FID | `T_ECC_SUITE_GROUP_L` | FID |
| R_ECC_LOG_LOGEN | `T_ECC_LOG` | FID | `T_ECC_LOGENTRY` | FID |
| Reference_4 | `T_ECC_SUITE_GROUP` | FID | `T_ECC_SUITE` | FSUITEGROUPID |
| Reference_5 | `T_ECC_SUITE` | FID | `T_ECC_SUITE_L` | FID |
| Reference_7 | `T_ECC_SUITE` | FID | `T_ECC_SUITEMATERIALS` | FID |
| Reference_37 | `T_ECC_SELFMANAGEMENT` | FID | `T_ECC_SELFMANAGEMENTENTRY` | FID |
| R_ECC_DISTRIBUTOR_L | `T_ECC_DISTRIBUTOR` | FID | `T_ECC_DISTRIBUTOR_L` | FID |
| R_ECC_ACCOUNT_L | `T_ECC_ACCOUNT` | FID | `T_ECC_ACCOUNT_L` | FID |
| Reference_35 | `T_ECC_NETORDERLOGISTICENTRY` | FEntryID | `T_ECC_NETORDERTRACEENTRY` | FENTRYID |
| Reference_57 | `T_MMC_GLOBALMEMBER` | FGLOBALID | `T_MMC_GLOBALMEMBER_L` | FGLOBALID |
| Reference_60 | `T_MMC_GLOBALMEMBER` | FGLOBALID | `T_MMC_GLOBALMEMBERACCOUNT` | FGLOBALID |
| Reference_63 | `T_MMC_GLOBALMEMBER` | FGLOBALID | `T_MMC_GLOBALMEMBER_L` | FGLOBALID |
| Reference_64 | `T_MMC_GLOBALMEMBER` | FGLOBALID | `T_MMC_GLOBALMEMBERACCOUNT` | FGLOBALID |
| Reference_66 | `T_MMC_MEMBERPRIVILEGE` | FID | `T_MMC_MEMBERPRIVILEGE_L` | FID |
| Reference_71 | `T_MMC_INTEGRALECGRULE` | FID | `T_MMC_INTEGRALECGRULE_L` | FID |
| Reference_72 | `T_MMC_INTEGRALECGRULE` | FID | `T_MMC_INTEGRALECGRULEENTRY` | FID |
| Reference_73 | `T_MMC_INTEGRALECGRULE` | FID | `T_MMC_INTEGRALECGRULEORG` | FID |
| Reference_74 | `T_MMC_INTEGRALEXCHANGE` | FID | `T_MMC_INTEGRALEXCHANGE_L` | FID |
| Reference_79 | `T_MMC_BALANCEDETAILENTRY` | FENTRYID | `T_MMC_BALANCEDETAILENTRY_L` | FENTRYID |
| Reference_68 | `T_MMC_INTEGRALRULE` | FID | `T_MMC_INTEGRALCALCCOND` | FID |
| Reference_69 | `T_MMC_INTEGRALRULE` | FID | `T_MMC_INTEGRALORG` | FID |
| Reference_70 | `T_MMC_INTEGRALRULE` | FID | `T_MMC_INTEGRALCALCRULE` | FID |
| Reference_78 | `T_MMC_BALANCEDETAIL` | FID | `T_MMC_BALANCEDETAILENTRY` | FID |
| Reference_75 | `T_MMC_INTEGRALEXCHANGE` | FID | `T_MMC_INTEGRALEXCHANGEENTRY` | FID |
| Reference_76 | `T_MMC_INTEGRALAWARD` | FID | `T_MMC_INTEGRALAWARD_L` | FID |
| Reference_77 | `T_MMC_INTEGRALAWARD` | FID | `T_MMC_INTEGRALAWARDENTRY` | FID |
| Reference_67 | `T_MMC_INTEGRALRULE` | FID | `T_MMC_INTEGRALRULE_L` | FID |
| R_ECC_ORDER_LENTRY | `T_ECC_NETORDER` | FID | `T_ECC_NETORDERLOGISTICENTRY` | FID |
| Reference_80 | `T_MMC_BALANCERECORDS` | FID | `T_MMC_BALANCERECORDS_L` | FID |
| Reference_82 | `T_MMC_PREDEPOSIT_BILL` | FID | `T_MMC_PREDEPOSIT_DETAIL` | FID |
| Reference_83 | `T_MMC_PREDEPOSIT_BILL` | FID | `T_MMC_ORGSCOPE` | FID |
| Reference_72 | `T_MMC_PREDEPOSIT_BILL` | FID | `T_MMC_PREDEPOSIT_BILL_L` | FID |
| Reference_71 | `T_MMC_MEMBERACCOUNTTYPE` | FID | `T_MMC_MEMBERACCOUNTTYPE_L` | FID |
| Reference_88 | `T_MMC_MARKETINGISSUE` | FID | `T_MMC_MARKETINGISSUE_L` | FID |
| Reference_85 | `T_MMC_MARKETINGISSUE` | FID | `T_MMC_MARKETINGISSUEMENTRY` | FID |
| Reference_84 | `T_MMC_MARKETINGISSUE` | FID | `T_MMC_MARKETINGISSUETENTRY` | FID |
| Reference_82 | `T_MMC_MARKETING` | FID | `T_MMC_MARKETING_L` | FID |
| Reference_83 | `T_MMC_MARKETINGISSUE` | FID | `T_MMC_MARKETINGISSUEYENTRY` | FID |
| Reference_73 | `T_MMC_PREDEPOSITRULE` | FID | `T_MMC_PREDEPOSITRULE_L` | FID |
| Reference_89 | `T_ECC_BALANCEOFPROJECT` | FID | `T_ECC_BALANCEOFPROJECT_L` | FID |
| Reference_92 | `T_ECC_BILLS` | FID | `T_ECC_BILLS_L` | FID |
| Reference_50 | `T_ECC_PICKING` | FID | `T_ECC_PICKINGENTRY` | FID |
| R_ECC_ORDER_ENT_EXE_SN | `T_ECC_NETORDERENTRY_DETAIL` | FDetailID | `T_ECC_NETORDER_SERIALNUMBER` | FDetailID |
| R_T_ECC_SHOP_GYS | `T_ECC_SHOP` | FID | `T_ECC_SHOPGYS` | FEntryID |
| R_T_ECC_SHOP_MD | `T_ECC_SHOP` | FID | `T_ECC_SHOPMD` | FEntryID |
| R_T_ECC_SHOP_WB | `T_ECC_SHOP` | FID | `T_ECC_SHOPWB` | FEntryID |
| R_ECC_SHOP_ECC_SHOP_L | `T_ECC_SHOP` | FID | `T_ECC_SHOP_L` | FID |
| R_T_ECC_SHOPPINGTYPE_E | `T_ECC_SHOPPINGTYPE` | FID | `T_ECC_ShippingTypeEntry` | FID |
| R_T_ECC_SHOPPINGTYPE_L | `T_ECC_SHOPPINGTYPE` | FID | `T_ECC_SHOPPINGTYPE_L` | FID |
| Reference_54 | `T_ECC_NETORDERENTRY` | FEntryID | `T_ECC_NETORDERENTRY_A` | FENTRYID |
| Reference_55 | `T_ECC_NETORDERENTRY` | FEntryID | `T_ECC_NETORDERENTRY_O` | FENTRYID |
| R_ECC_ORDER_ENTRY | `T_ECC_NETORDER` | FID | `T_ECC_NETORDERENTRY` | FID |
| Reference_45 | `T_ECC_NETORDERENTRY` | FEntryID | `T_ECC_NETORDERENTRY_R` | FENTRYID |
| R_ECC_ORDER_ENTRY_EXE | `T_ECC_NETORDERENTRY` | FEntryID | `T_ECC_NETORDERENTRY_DETAIL` | FEntryID |
| Reference_33 | `T_ECC_MEMBER` | FID | `T_ECC_MEMBER_L` | FID |
| Reference_58 | `T_MMC_GLOBALMEMBER` | FGLOBALID | `T_ECC_MEMBER` | FGLOBALID |
| Reference_62 | `T_MMC_GLOBALMEMBER` | FGLOBALID | `T_ECC_MEMBER` | FGLOBALID |
| Reference_65 | `T_ECC_MEMBER` | FID | `T_MMC_MEMBERACCOUNT` | FID |
| R_ECC_MEM_ADDRESS | `T_ECC_MEMBER` | FID | `T_ECC_MEMBERADDRESS` | FID |
| R_T_ECC_GOODS_L | `T_ECC_GOODS` | FID | `T_ECC_GOODS_L` | FID |
| R_T_ECC_GOODS_SKU | `T_ECC_GOODS` | FID | `T_ECC_GOODSKU` | FID |
| Reference_40 | `T_ECC_AFTERSALEORDERENTRY` | FENTRYID | `T_ECC_AFTERSALEORDERENTRY_C` | FENTRYID |
| Reference_41 | `T_ECC_AFTERSALEORDERENTRY` | FENTRYID | `T_ECC_AFTERSALEORDERENTRY_S` | FENTRYID |
| R_ECC_PICKING_UP | `T_ECC_PICKDELIVERY` | FID | `T_ECC_PICKUPRECORDS` | FID |
| Reference_53 | `T_ECC_PICKDELIVERY` | FID | `T_ECC_PICKDELIVERY_E` | FID |
| Reference_52 | `T_ECC_NETORDERENTRY` | FEntryID | `T_ECC_NETORDERENTRY_T` | FENTRYID |
| R_ECC_ORDER_F | `T_ECC_NETORDER` | FID | `T_ECC_NETORDER_F` | FID |
| R_T_ECC_LOGISTICS_DELIV | `T_ECC_LOGISTICS` | FID | `T_ECC_DELIVERREGION` | FID |
| R_T_ECC_LOGISTICS_FARE | `T_ECC_LOGISTICS` | FID | `T_ECC_LOGISTICSFARE` | FID |
| R_T_ECC_LOGISTICS_L | `T_ECC_LOGISTICS` | FID | `T_ECC_LOGISTICS_L` | FID |
| R_T_ECC_SHIPPINGTP_COM | `T_ECC_LOGISTICS` | FID | `T_ECC_LogisticsSTEntry` | FID |
| R_T_ECC_LOGISTICS_MAP | `T_ECC_LOGISTICS` | FID | `T_ECC_LOGISTICSMAP` | FID |
| Reference_89 | `T_ECC_LOGISTICS` | FID | `T_ECC_LOGISTICSMATERIALSCOPE` | ? |
| Reference_90 | `T_ECC_LOGISTICS` | FID | `T_ECC_LOGISTICSSHOPSCOPE` | ? |
| R_T_ECC_SHOPDIST_MA | `T_ECC_SHOPSTOCK` | FEntryID | `T_ECC_SHOPDISTRIBUTIONRULE` | FEntryID |
| R_T_ECC_SHOP_STOCK | `T_ECC_SHOP` | FID | `T_ECC_SHOPSTOCK` | FID |
| Reference_39 | `T_ECC_AFTERSALEORDER` | FID | `T_ECC_AFTERSALEORDER_C` | FID |
| Reference_42 | `T_ECC_AFTERSALEORDER` | FID | `T_ECC_AFTERSALEORDERENTRY_C` | FID |
| Reference_43 | `T_ECC_AFTERSALEORDER` | FID | `T_ECC_AFTERSALEORDERENTRY_S` | FID |
| R_ECC_AFTORDER_ENTRY | `T_ECC_AFTERSALEORDER` | FID | `T_ECC_AFTERSALEORDERENTRY` | FID |
| Reference_49 | `T_ECC_PICKDELIVERY` | FID | `T_ECC_PICKDELIVERYENTRY` | FID |
| Reference_34 | `T_ECC_ADDRESS` | FID | `T_ECC_ADDRESS_L` | FID |
| R_ECC_MEMBER_ADD_ADD | `T_ECC_ADDRESS` | FID | `T_ECC_MEMBERADDRESS` | FADDRESS |
| R_ECC_ORDER_C | `T_ECC_NETORDER` | FID | `T_ECC_NETORDER_C` | FID |
| Reference_95 | `T_ECC_ORDERLOG` | FID | `T_ECC_ORDERLOG_L` | FID |
