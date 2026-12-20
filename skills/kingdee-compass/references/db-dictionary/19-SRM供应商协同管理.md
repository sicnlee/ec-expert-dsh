# 分类 19：SRM供应商协同管理

> 表数 **71** ｜ 字段总数 **599** ｜ 本模块外键 **2** ｜ 索引：`00-总览与索引.md`
> 定位：供应商协同

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `T_SRM_INQUIRYBILL` | T_SRM_INQUIRYBILL(询价单) | 29 | 1 | 1 | 0 |
| 2 | `T_SRM_QUOTEDPRICEBILL` | T_SRM_QUOTEDPRICEBILL（报价单） | 22 | 1 | 1 | 0 |
| 3 | `T_SRM_INQUIRYPDT` | T_SRM_INQUIRYPDT(询价产品) | 15 | 1 | 0 | 1 |
| 4 | `T_SRM_QUOTEINFO` | T_SRM_QUOTEINFO（报价信息） | 13 | 1 | 0 | 1 |
| 5 | `T_SRM_ANNOUNCEMENT` | T_SRM_ANNOUNCEMENT(企业公告) | 10 | 0 | 0 | 0 |
| 6 | `T_SRM_ARTICLE` | T_SRM_ARTICLE(客服消息) | 6 | 0 | 0 | 0 |
| 7 | `T_SRM_BASACCOUNTCATEGORY` | T_SRM_BASACCOUNTCATEGORY(账号类目) | 6 | 0 | 0 | 0 |
| 8 | `T_SRM_BASCITY` | T_SRM_BASCITY(城市) | 4 | 0 | 0 | 0 |
| 9 | `T_SRM_BASCOUNTRY` | T_SRM_BASCOUNTRY(国家) | 3 | 0 | 0 | 0 |
| 10 | `T_SRM_BASCOUNTRY_L` | T_SRM_BASCOUNTRY_L(国家多语言) | 5 | 0 | 0 | 0 |
| 11 | `T_SRM_BASPRODCATEGORY` | T_SRM_BASPRODCATEGORY(产品类目) | 6 | 0 | 0 | 0 |
| 12 | `T_SRM_BASPRODCATEGORY_L` | T_SRM_BASPRODCATEGORY_L(多语言) | 5 | 0 | 0 | 0 |
| 13 | `T_SRM_BASPROVINCE` | T_SRM_BASPROVINCE(省份) | 4 | 0 | 0 | 0 |
| 14 | `T_SRM_BASREGION` | T_SRM_BASREGION(地区) | 4 | 0 | 0 | 0 |
| 15 | `T_SRM_BASREGION_L` | T_SRM_BASREGION_L(地区多语言) | 5 | 0 | 0 | 0 |
| 16 | `T_SRM_BASTRADE` | T_SRM_BASTRADE(行业) | 6 | 0 | 0 | 0 |
| 17 | `T_SRM_BASTRADE_L` | T_SRM_BASTRADE_L(行业多语言) | 5 | 0 | 0 | 0 |
| 18 | `T_SRM_BUSINESSMSG` | T_SRM_BUSINESSMSG(业务消息) | 5 | 0 | 0 | 0 |
| 19 | `T_SRM_COMPANY` | T_SRM_COMPANY(企业信息) | 37 | 0 | 0 | 0 |
| 20 | `T_SRM_COMPANYADDRESS` | T_SRM_COMPANYADDRESS(公司交货地址) | 13 | 0 | 0 | 0 |
| 21 | `T_SRM_COMPANYCONTACT` | T_SRM_COMPANYCONTACT(公司联系人) | 16 | 0 | 0 | 0 |
| 22 | `T_SRM_COMPANYPERMISSION` | T_SRM_COMPANYPERMISSION(公司权限表) | 2 | 0 | 0 | 0 |
| 23 | `T_SRM_COMPANYTYPE` | T_SRM_COMPANYTYPE(企业类型) | 6 | 0 | 0 | 0 |
| 24 | `T_SRM_CURRENCY` | T_SRM_CURRENCY(币别) | 7 | 0 | 0 | 0 |
| 25 | `T_SRM_CUSTOMER` | T_SRM_CUSTOMER(管理供应商) | 5 | 0 | 0 | 0 |
| 26 | `T_SRM_CUSTPRODCATEGORY` | T_SRM_CUSTPRODCATEGORY(自定义采购产品分类) | 8 | 0 | 0 | 0 |
| 27 | `T_SRM_CUSTSALPRODCATEGORY` | T_SRM_CUSTSALPRODCATEGORY(自定义销售产品分类) | 8 | 0 | 0 | 0 |
| 28 | `T_SRM_FAVORITE` | T_SRM_FAVORITE(收藏夹) | 6 | 0 | 0 | 0 |
| 29 | `T_SRM_FAVORITESUPPLIER` | T_SRM_FAVORITESUPPLIER(收藏夹-供应商) | 6 | 0 | 0 | 0 |
| 30 | `T_SRM_HELPDOCS` | T_SRM_HELPDOCS | 3 | 0 | 0 | 0 |
| 31 | `T_SRM_INQUIRYATTACH` | T_SRM_INQUIRYATTACH(询价附件) | 4 | 0 | 0 | 0 |
| 32 | `T_SRM_INQUIRYSUBATTACH` | T_SRM_INQUIRYSUBATTACH(产品明细询价附件) | 4 | 0 | 0 | 0 |
| 33 | `T_SRM_INQUIRYSUPPLIER` | T_SRM_INQUIRYSUPPLIER（定向询价供应商） | 4 | 0 | 0 | 0 |
| 34 | `T_SRM_INQUIRYSUPPLY` | T_SRM_INQUIRYSUPPLY(询价指定供应商) | 3 | 0 | 0 | 0 |
| 35 | `T_SRM_MENUTYPE` | T_SRM_MENUTYPE(菜单类别) | 7 | 0 | 0 | 0 |
| 36 | `T_SRM_MENUTYPE_L` | T_SRM_MENUTYPE_L(菜单类别多语言) | 4 | 0 | 0 | 0 |
| 37 | `T_SRM_PERMISSIONITEM` | T_SRM_PERMISSIONITEM(权限项目) | 3 | 0 | 0 | 0 |
| 38 | `T_SRM_PERMISSIONTYPE` | T_SRM_PERMISSIONTYPE(权限类别) | 3 | 0 | 0 | 0 |
| 39 | `T_SRM_PURCHASEORDER` | T_SRM_PURCHASEORDER（采购订单） | 25 | 0 | 0 | 0 |
| 40 | `T_SRM_PURCHASEORDERENTRY` | T_SRM_PURCHASEORDERENTRY(采购订单明细) | 27 | 0 | 0 | 0 |
| 41 | `T_SRM_PURPRODATTACH` | T_SRM_PURPRODATTACH(产品附件) | 4 | 0 | 0 | 0 |
| 42 | `T_SRM_PURPRODIMG` | T_SRM_PURPRODIMG(采购产品图片) | 4 | 0 | 0 | 0 |
| 43 | `T_SRM_PURPRODINFO` | T_SRM_PURPRODINFO(采购产品资料) | 22 | 0 | 0 | 0 |
| 44 | `T_SRM_PURPRODPRICE` | T_SRM_PURPRODPRICE(采购产品价格信息) | 5 | 0 | 0 | 0 |
| 45 | `T_SRM_PURPRODPROP` | T_SRM_PURPRODPROP(供应产品属性) | 4 | 0 | 0 | 0 |
| 46 | `T_SRM_PURREQUIREMENT` | T_SRM_PURREQUIREMENT(采购需求单) | 22 | 0 | 0 | 0 |
| 47 | `T_SRM_PURREQUIREMENTENTRY` | T_SRM_PURREQUIREMENTENTRY采购需求产品) | 15 | 0 | 0 | 0 |
| 48 | `T_SRM_PURSUPPLIER` | T_SRM_PURSUPPLIER(管理供应商) | 5 | 0 | 0 | 0 |
| 49 | `T_SRM_PURSUPTYPE` | T_SRM_PURSUPTYPE(自定义供应商类别) | 7 | 0 | 0 | 0 |
| 50 | `T_SRM_QUOTEATTACH` | T_SRM_QUOTEATTACH(报价附件) | 4 | 0 | 0 | 0 |
| 51 | `T_SRM_QUOTEINFOATTACH` | T_SRM_QUOTEINFOATTACH(报价产品附件) | 4 | 0 | 0 | 0 |
| 52 | `T_SRM_RECEIVEINQUIRY` | T_SRM_RECEIVEINQUIRY（报价方接收询价信息表） | 7 | 0 | 0 | 0 |
| 53 | `T_SRM_ROLE` | T_SRM_ROLE(角色) | 4 | 0 | 0 | 0 |
| 54 | `T_SRM_ROLEPERMISSIONITEM` | T_SRM_ROLEPERMISSIONITEM(角色权限关联表) | 2 | 0 | 0 | 0 |
| 55 | `T_SRM_SALCUSTTYPE` | T_SRM_SALCUSTTYPE(自定义客户类别) | 7 | 0 | 0 | 0 |
| 56 | `T_SRM_SALPRODCUST` | T_SRM_SALPRODCUST(销售商品定向发布客户) | 4 | 0 | 0 | 0 |
| 57 | `T_SRM_SALPRODIMG` | T_SRM_SALPRODIMG(销售产品图片信息) | 4 | 0 | 0 | 0 |
| 58 | `T_SRM_SALPRODINFO` | T_SRM_SALPRODINFO(销售产品资料) | 36 | 0 | 0 | 0 |
| 59 | `T_SRM_SALPRODPRICE` | T_SRM_SALPRODPRICE(销售产品价格信息) | 5 | 0 | 0 | 0 |
| 60 | `T_SRM_SALPRODPROP` | T_SRM_SALPRODPROP(产品自定义属性) | 5 | 0 | 0 | 0 |
| 61 | `T_SRM_SHOPPINGCART` | T_SRM_SHOPPINGCART(购物车) | 9 | 0 | 0 | 0 |
| 62 | `T_SRM_SILOG` | T_SRM_SILOG(日志) | 11 | 0 | 0 | 0 |
| 63 | `T_SRM_SUBSYS` | T_SRM_SUBSYS(子系统) | 2 | 0 | 0 | 0 |
| 64 | `T_SRM_SYSTEMMSG` | T_SRM_SYSTEMMSG(系统消息) | 5 | 0 | 0 | 0 |
| 65 | `T_SRM_USERBUSMSGSTATUS` | T_SRM_USERBUSMSGSTATUS(用户业务消息状态表) | 4 | 0 | 0 | 0 |
| 66 | `T_SRM_USERFINDPASS` | T_SRM_USERFINDPASS(用户密码找回) | 7 | 0 | 0 | 0 |
| 67 | `T_SRM_USERINFO` | T_SRM_USERINFO(用户) | 27 | 0 | 0 | 0 |
| 68 | `T_SRM_USERMSGCONFIG` | T_SRM_USERMSGCONFIG(用户消息配置) | 2 | 0 | 0 | 0 |
| 69 | `T_SRM_USERPERMISSION` | T_SRM_USERPERMISSION(用户权限表) | 2 | 0 | 0 | 0 |
| 70 | `T_SRM_USERROLE` | T_SRM_USERROLE(用户角色对应关系) | 2 | 0 | 0 | 0 |
| 71 | `T_SRM_USERSYSMSGSTATUS` | T_SRM_USERSYSMSGSTATUS(用户系统消息状态表) | 4 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `T_SRM_INQUIRYBILL` — T_SRM_INQUIRYBILL(询价单)

- 字段 **29** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK; 被引用→T_SRM_INQUIRYPDT.FID |
| 2 | FTITLE | 标题 | nvarchar(100) | 100 | ✓ |  |
| 3 | FQUOTEDPRICEENDDATE | 报价截止日期 | datetime | - |  |  |
| 4 | FEXPECTEDRECEIPTDATE | 期望收货日期 | datetime | - |  |  |
| 5 | FISNEEDTAXPRICE | 需要报含税价 | char(1) | 1 | ✓ |  |
| 6 | FRECEIPTPLACE | 收货地 | nvarchar(255) | 255 | ✓ |  |
| 7 | FINVOICEREQS | 发票要求 | nvarchar(20) | 20 | ✓ |  |
| 8 | FISSUPPORTALIPAY | 支持支付宝交易 | char(1) | 1 | ✓ |  |
| 9 | FAREA | 所在地区 | nvarchar(100) | 100 | ✓ |  |
| 10 | FREMARKS | 补充说明 | nvarchar(1000) | 1000 | ✓ |  |
| 11 | FINQUIRYMODE | 询价方式 | nvarchar(20) | 20 | ✓ |  |
| 12 | FORGID | 所在公司 | int | - | ✓ |  |
| 13 | FCONTACTNAME | 联系人 | nvarchar(100) | 100 | ✓ |  |
| 14 | FCONTACTTEL | 联系电话 | nvarchar(100) | 100 | ✓ |  |
| 15 | FDATE | 询价日期 | datetime | - |  |  |
| 16 | FBILLSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 17 | FPRODUCTTYPE | 询价产品类型 | varchar(20) | 20 | ✓ |  |
| 18 | FCOUNTRYID | 国家 | int | - | ✓ |  |
| 19 | FPROVINCEID | 省份 | int | - | ✓ |  |
| 20 | FCITYID | 城市 | int | - | ✓ |  |
| 21 | FREGIONID | 地区 | int | - | ✓ |  |
| 22 | FDETAILADDRESS | 详细地址 | nvarchar(255) | 255 | ✓ |  |
| 23 | FUSERID | 用户 | int | - | ✓ |  |
| 24 | FREADSTATUS | 已读状态 | char(1) | 1 | ✓ |  |
| 25 | FTRADECONDITIONS | 交易方式 | nvarchar(20) | 20 | ✓ |  |
| 26 | FQUOTECOUNT | 报价数量 | int | - | ✓ |  |
| 27 | FORDERSTATUS | 下单状态 | char(1) | 1 | ✓ |  |
| 28 | FBILLTYPE | 单据生成类型 | char(1) | 1 | ✓ |  |
| 29 | FCURRENCYID | 币别 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SRM_INQUIRYBILL.FID` ← `T_SRM_INQUIRYPDT.FID` （Reference_1）

### 2. `T_SRM_QUOTEDPRICEBILL` — T_SRM_QUOTEDPRICEBILL（报价单）

- 字段 **22** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK; 被引用→T_SRM_QUOTEINFO.FID |
| 2 | FINQUIRYPARTY | 询价方 | int | - | ✓ |  |
| 3 | FBIDDER | 报价方 | int | - | ✓ |  |
| 4 | FINQUIRY | 询价信息 | nvarchar(250) | 250 | ✓ |  |
| 5 | FCONTACTNAME | 联系人 | nvarchar(36) | 36 | ✓ |  |
| 6 | FTRADETYPE | 交易方式 | nvarchar(250) | 250 | ✓ |  |
| 7 | FPAYMENTCONDITIONS | 付款条件 | nvarchar(20) | 20 | ✓ |  |
| 8 | FTAXTYPE | 税务发票类型 | nvarchar(20) | 20 | ✓ |  |
| 9 | FOFFERPERIOD | 报价有效期 | datetime | - |  |  |
| 10 | FPRODUCTIONCYCLE | 生产/备货周期 | decimal(23,10) | 23 | ✓ |  |
| 11 | FATTACHADDRESS | 附件地址 | nvarchar(250) | 250 | ✓ |  |
| 12 | FREMARKS | 补充说明 | nvarchar(250) | 250 | ✓ |  |
| 13 | FINQUIRYBILLID | 询价单ID | int | - | ✓ |  |
| 14 | FALLAMOUNT | 报价总金额 | decimal(23,10) | 23 | ✓ |  |
| 15 | FPAYWAY | 付款方式 | nvarchar(20) | 20 | ✓ |  |
| 16 | FDATE | 创建日期 | datetime | - |  |  |
| 17 | FUSERID | 创建用户 | int | - | ✓ |  |
| 18 | FREADSTATUS | 买方阅读状态 | char(1) | 1 | ✓ |  |
| 19 | FORDERPAY | 其它付款方式 | nvarchar(250) | 250 | ✓ |  |
| 20 | FBILLSTATUS | 单据状态 | char(1) | 1 | ✓ |  |
| 21 | FTELPHONE | 联系人电话 | nvarchar(36) | 36 | ✓ |  |
| 22 | FCURRENCYID | 币别 | int | - | ✓ |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_SRM_QUOTEDPRICEBILL.FID` ← `T_SRM_QUOTEINFO.FID` （Reference_2）

### 3. `T_SRM_INQUIRYPDT` — T_SRM_INQUIRYPDT(询价产品)

- 字段 **15** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - |  | PK; FK→T_SRM_INQUIRYBILL.FID |
| 2 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 3 | FPRODID | 产品编码 | int | - | ✓ |  |
| 4 | FPRODNAME | 产品名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FTRADE | 所属行业 | int | - | ✓ |  |
| 6 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 7 | FUNIT | 单位 | nvarchar(10) | 10 | ✓ |  |
| 8 | FPRODDEC | 产品描述 | nvarchar(255) | 255 | ✓ |  |
| 9 | FURI | 附件地址 | nvarchar(255) | 255 | ✓ |  |
| 10 | FFIRSTCATID | 一级分类 | int | - | ✓ |  |
| 11 | FSECONDCATID | 二级分类 | int | - | ✓ |  |
| 12 | FCATEGORYID | 所属分类Id | int | - | ✓ |  |
| 13 | FPRODUCTID | 采购方产品ID | int | - | ✓ |  |
| 14 | FSOURCEENTRYID | 源单(ERP)分录ID | int | - | ✓ |  |
| 15 | FSOURCETYPE | 源单类型 | nvarchar(36) | 36 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SRM_INQUIRYPDT.FID` → `T_SRM_INQUIRYBILL.FID` （Reference_1）

### 4. `T_SRM_QUOTEINFO` — T_SRM_QUOTEINFO（报价信息）

- 字段 **13** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 报价单ID | int | - | ✓ | PK; FK→T_SRM_QUOTEDPRICEBILL.FID |
| 2 | FENTRYID | 分录主键 | int | - | ✓ | PK |
| 3 | FQUOTEPROJECT | 报价项目 | nvarchar(250) | 250 | ✓ |  |
| 4 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 5 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 6 | FISTAX | 含税 | nvarchar(20) | 20 | ✓ |  |
| 7 | FAMOUNT | 小计 | decimal(23,10) | 23 | ✓ |  |
| 8 | FINQUIRYENTRYID | 询价单明细ID | int | - | ✓ |  |
| 9 | FTAXRATE | 税率 | decimal(23,10) | 23 | ✓ |  |
| 10 | FUNIT | 单位 | nvarchar(20) | 20 | ✓ |  |
| 11 | FSALPRODUCTID | 销售方产品ID | int | - | ✓ |  |
| 12 | FPURPRODUCTID | 采购方产品ID | int | - | ✓ |  |
| 13 | FDISCOUNTRATE | 折扣率 | decimal(23,10) | 23 | ✓ |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_SRM_QUOTEINFO.FID` → `T_SRM_QUOTEDPRICEBILL.FID` （Reference_2）

### 5. `T_SRM_ANNOUNCEMENT` — T_SRM_ANNOUNCEMENT(企业公告)

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FTITLE | 标题 | nvarchar(100) | 100 | ✓ |  |
| 3 | FNOTICETYPE | 类别 | char(1) | 1 | ✓ |  |
| 4 | FCONTENT | 内容 | nvarchar(2000) | 2000 | ✓ |  |
| 5 | FPUBLISHER | 发布人 | nvarchar(100) | 100 | ✓ |  |
| 6 | FPUBLISHDATE | 发布日期 | datetime | - |  |  |
| 7 | FPUBLISHSTATUS | 发布状态 | char(1) | 1 | ✓ |  |
| 8 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 9 | FCREATORID | 创建人 | int | - | ✓ |  |
| 10 | FORGID | 企业ID | int | - | ✓ |  |

### 6. `T_SRM_ARTICLE` — T_SRM_ARTICLE(客服消息)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FTITLE | 标题 | nvarchar(100) | 100 | ✓ |  |
| 3 | FCONTENT | 内容 | ntext | - |  |  |
| 4 | FTYPE | 类型 | varchar(20) | 20 | ✓ |  |
| 5 | FCREATEDATE | 日期 | datetime | - |  |  |
| 6 | FCREATORID | 创建人 | int | - | ✓ |  |

### 7. `T_SRM_BASACCOUNTCATEGORY` — T_SRM_BASACCOUNTCATEGORY(账号类目)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCATEGORYID | 主键 | int | - | ✓ |  |
| 2 | FNUMBER | 编码 | varchar(100) | 100 | ✓ |  |
| 3 | FLEVEL | 级数 | int | - | ✓ |  |
| 4 | FPARENTID | 父节点 | int | - | ✓ |  |
| 5 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 6 | FISDETAIL | 是否明细级 | char(1) | 1 | ✓ |  |

### 8. `T_SRM_BASCITY` — T_SRM_BASCITY(城市)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCITYID | 城市 | int | - | ✓ |  |
| 2 | FPROVINCEID | 省份 | int | - | ✓ |  |
| 3 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |

### 9. `T_SRM_BASCOUNTRY` — T_SRM_BASCOUNTRY(国家)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCOUNTRYID | 主键 | int | - | ✓ |  |
| 2 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |

### 10. `T_SRM_BASCOUNTRY_L` — T_SRM_BASCOUNTRY_L(国家多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FCOUNTRYID | 国家主键 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 11. `T_SRM_BASPRODCATEGORY` — T_SRM_BASPRODCATEGORY(产品类目)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCATEGORYID | 主键 | int | - | ✓ |  |
| 2 | FNUMBER | 编码 | varchar(100) | 100 | ✓ |  |
| 3 | FLEVEL | 级数 | int | - | ✓ |  |
| 4 | FPARENTID | 父节点 | int | - | ✓ |  |
| 5 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 6 | FISDETAIL | 是否明细级 | char(1) | 1 | ✓ |  |

### 12. `T_SRM_BASPRODCATEGORY_L` — T_SRM_BASPRODCATEGORY_L(多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FCATEGORYID | 产品类目 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 13. `T_SRM_BASPROVINCE` — T_SRM_BASPROVINCE(省份)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPROVINCEID | 省份 | int | - | ✓ |  |
| 2 | FCOUNTRYID | 国家 | int | - | ✓ |  |
| 3 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |

### 14. `T_SRM_BASREGION` — T_SRM_BASREGION(地区)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FREGIONID | 主键 | int | - | ✓ |  |
| 2 | FNUMBER | 编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FCITYID | 城市 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |

### 15. `T_SRM_BASREGION_L` — T_SRM_BASREGION_L(地区多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FREGIONID | 地区 | int | - | ✓ |  |
| 3 | FLOCALEID | 多语言 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 16. `T_SRM_BASTRADE` — T_SRM_BASTRADE(行业)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTRADEID | 主键 | int | - | ✓ |  |
| 2 | FNUMBER | 编码 | varchar(30) | 30 | ✓ |  |
| 3 | FLEVEL | 级次 | int | - | ✓ |  |
| 4 | FPARENTID | 父节点 | int | - | ✓ |  |
| 5 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 6 | FISDETAIL | 明细级 | char(1) | 1 | ✓ |  |

### 17. `T_SRM_BASTRADE_L` — T_SRM_BASTRADE_L(行业多语言)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FTRADEID | 行业主键 | int | - | ✓ |  |
| 3 | FLOCALEID | 语言主键 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 18. `T_SRM_BUSINESSMSG` — T_SRM_BUSINESSMSG(业务消息)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMSGID | 消息ID | varchar(36) | 36 | ✓ |  |
| 2 | FTITLE | 标题 | nvarchar(255) | 255 | ✓ |  |
| 3 | FCONTENT | 消息内容 | nvarchar(2000) | 2000 | ✓ |  |
| 4 | FSENDDATE | 发送时间 | datetime | - | ✓ |  |
| 5 | FLINK | 链接 | varchar(1000) | 1000 | ✓ |  |

### 19. `T_SRM_COMPANY` — T_SRM_COMPANY(企业信息)

- 字段 **37** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 企业ID | int | - | ✓ |  |
| 2 | FNUMBER | 企业编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FNAME | 企业名称 | nvarchar(255) | 255 | ✓ |  |
| 4 | FCOUNTRYID | 国家 | int | - | ✓ |  |
| 5 | FREGIONID | 地区 | int | - | ✓ |  |
| 6 | FEntryId | 主键（子单据头） | int | - | ✓ |  |
| 7 | FCOMPANYINFO | 公司简介 | nvarchar(2000) | 2000 | ✓ |  |
| 8 | FMAINPRODUCTION | 主营产品或服务 | nvarchar(510) | 510 | ✓ |  |
| 9 | FMAINTRADE | 主营行业 | int | - | ✓ |  |
| 10 | FBUSINESSMODE | 经营模式 | nvarchar(255) | 255 | ✓ |  |
| 11 | FISCUSTOMIZEDSERVICE | 提供加工/定制服务 | char(1) | 1 | ✓ |  |
| 12 | FBUILDYEAR | 公司成立时间 | int | - | ✓ |  |
| 13 | FDETAILADDRESS | 详细地址 | nvarchar(255) | 255 | ✓ |  |
| 14 | FPROVINCEID | 省份 | int | - | ✓ |  |
| 15 | FCITYID | 城市 | int | - | ✓ |  |
| 16 | FREGCURRENCYID | 资产币别 | int | - | ✓ |  |
| 17 | FREGCAPITAL | 资产 | decimal(23,10) | 23 | ✓ |  |
| 18 | FCOMPANYTYPE | 企业类型 | int | - | ✓ |  |
| 19 | FLEGALPERSON | 法人 | nvarchar(50) | 50 | ✓ |  |
| 20 | FBUSINESSREGNO | 工商注册号 | nvarchar(50) | 50 | ✓ |  |
| 21 | FMANAGESYSTEM | 管理认证体系 | nvarchar(255) | 255 | ✓ |  |
| 22 | FFACTORYAREA | 厂房面积 | decimal(23,10) | 23 | ✓ |  |
| 23 | FMONTHOUTPUT | 月产量 | decimal(23,10) | 23 | ✓ |  |
| 24 | FEMPNUMBER | 员工人数 | int | - | ✓ |  |
| 25 | FMAINSALEAREA | 主要销售区域 | nvarchar(255) | 255 | ✓ |  |
| 26 | FMAINCUSTGROUP | 主要客户群体 | nvarchar(255) | 255 | ✓ |  |
| 27 | FYEARTURNOVER | 年营业额 | decimal(23,10) | 23 | ✓ |  |
| 28 | FYEAREXPORT | 年出口额 | decimal(23,10) | 23 | ✓ |  |
| 29 | FDEPOSITBANK | 开户银行 | nvarchar(255) | 255 | ✓ |  |
| 30 | FBANKNO | 开户账号 | nvarchar(100) | 100 | ✓ |  |
| 31 | FHOMEPAGE | 公司主页 | nvarchar(255) | 255 | ✓ |  |
| 32 | FDESCRIPTION | 企业描述 | nvarchar(2000) | 2000 | ✓ |  |
| 33 | FLOGOPATH | 公司Logo | nvarchar(255) | 255 |  |  |
| 34 | FREGDATE | 系统注册日期 | datetime | - | ✓ |  |
| 35 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 | ✓ |  |
| 36 | FCERTIFICATEDSTATUS | 认证状态 | char(1) | 1 | ✓ |  |
| 37 | FDEFAULTTRIALDAYS | 产品试用天数 | int | - | ✓ |  |

### 20. `T_SRM_COMPANYADDRESS` — T_SRM_COMPANYADDRESS(公司交货地址)

- 字段 **13** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 公司 | int | - | ✓ |  |
| 2 | FENTRYID | 分录 | int | - | ✓ | PK |
| 3 | FRECEIVER | 收货人 | nvarchar(50) | 50 | ✓ |  |
| 4 | FPROVINCEID | 省份 | int | - | ✓ |  |
| 5 | FCITYID | 城市 | int | - | ✓ |  |
| 6 | FREGIONID | 地区 | int | - | ✓ |  |
| 7 | FADDRESS | 地址 | nvarchar(255) | 255 | ✓ |  |
| 8 | FPOSTCODE | 邮编 | varchar(20) | 20 | ✓ |  |
| 9 | FTEL_INTER | 电话_国际 | varchar(20) | 20 | ✓ |  |
| 10 | FTEL_CODE | 电话_区号 | varchar(20) | 20 | ✓ |  |
| 11 | FTEL | 电话 | varchar(20) | 20 | ✓ |  |
| 12 | FPHONE | 手机 | varchar(20) | 20 | ✓ |  |
| 13 | FISDEFAULT | 是否默认 | char(1) | 1 | ✓ |  |

### 21. `T_SRM_COMPANYCONTACT` — T_SRM_COMPANYCONTACT(公司联系人)

- 字段 **16** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 企业ID | int | - | ✓ |  |
| 2 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 3 | FCONTACTNAME | 联系人姓名 | nvarchar(50) | 50 | ✓ |  |
| 4 | FTEL_INTER | 固定电话-国别 | varchar(10) | 10 | ✓ |  |
| 5 | FTEL_CODE | 固定电话-区号 | varchar(10) | 10 | ✓ |  |
| 6 | FTEL_D | 固定电话 | varchar(20) | 20 | ✓ |  |
| 7 | FCONTACTMOBILE | 手机 | varchar(50) | 50 | ✓ |  |
| 8 | FFAX_INTER | 传真-国别 | varchar(10) | 10 | ✓ |  |
| 9 | FFAX_CODE | 传真-地区编码 | varchar(10) | 10 | ✓ |  |
| 10 | FFAX_D | 传真 | varchar(20) | 20 | ✓ |  |
| 11 | FADDRESS_C | 国家 | int | - | ✓ |  |
| 12 | FADDRESS_P | 省份 | int | - | ✓ |  |
| 13 | FADDRESS_CITY | 城市 | int | - | ✓ |  |
| 14 | FADDRESS_R | 地区 | int | - | ✓ |  |
| 15 | FADDRESS | 地址 | nvarchar(255) | 255 | ✓ |  |
| 16 | FPOSTCODE | 邮编 | nvarchar(20) | 20 | ✓ |  |

### 22. `T_SRM_COMPANYPERMISSION` — T_SRM_COMPANYPERMISSION(公司权限表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCompanyId | 公司ID | int | - | ✓ |  |
| 2 | FPermissionTypeId | 权限类别ID | int | - | ✓ |  |

### 23. `T_SRM_COMPANYTYPE` — T_SRM_COMPANYTYPE(企业类型)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FTYPEID | 企业类型 | int | - | ✓ |  |
| 2 | FPARENTID | 企业父类型 | int | - | ✓ |  |
| 3 | FNUMBER | 类型编码 | nvarchar(30) | 30 | ✓ |  |
| 4 | FNAME | 类型名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FLEVEL | 级数 | int | - | ✓ |  |
| 6 | FISDETAIL | 是否明细 | char(1) | 1 | ✓ |  |

### 24. `T_SRM_CURRENCY` — T_SRM_CURRENCY(币别)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCURRENCYID | 币别ID | int | - | ✓ |  |
| 2 | FNUMBER | 代码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FNAME | 名称 | nvarchar(30) | 30 | ✓ |  |
| 4 | FSYSMBOL | 符合 | nvarchar(30) | 30 | ✓ |  |
| 5 | FCODE | 缩写 | nvarchar(30) | 30 | ✓ |  |
| 6 | FPRICEDIGITS | 单价精度 | int | - | ✓ |  |
| 7 | FAMOUNTDIGITS | 金额精度 | int | - | ✓ |  |

### 25. `T_SRM_CUSTOMER` — T_SRM_CUSTOMER(管理供应商)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 本公司ID | int | - | ✓ |  |
| 2 | FCUSTORGID | 客户对应公司ID | int | - | ✓ |  |
| 3 | FCUSTTYPEID | 自定义客户类型 | int | - | ✓ |  |
| 4 | FID | GUID | varchar(36) | 36 | ✓ | PK |
| 5 | FERPCUSTID | 企业ERP客户ID | varchar(36) | 36 | ✓ |  |

### 26. `T_SRM_CUSTPRODCATEGORY` — T_SRM_CUSTPRODCATEGORY(自定义采购产品分类)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCATEGORYID | 主键 | int | - | ✓ |  |
| 2 | FNUMBER | 分类编码 | varchar(30) | 30 | ✓ |  |
| 3 | FPARENTID | 父分类 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FORGID | 所属公司 | int | - | ✓ |  |
| 6 | FLEVEL | 级次 | int | - | ✓ |  |
| 7 | FISDETAIL | 明细级 | char(1) | 1 | ✓ |  |
| 8 | FLONGNAME | 全称 | nvarchar(255) | 255 | ✓ |  |

### 27. `T_SRM_CUSTSALPRODCATEGORY` — T_SRM_CUSTSALPRODCATEGORY(自定义销售产品分类)

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FCATEGORYID | 主键 | int | - | ✓ |  |
| 2 | FNUMBER | 分类编码 | varchar(30) | 30 | ✓ |  |
| 3 | FPARENTID | 父分类 | int | - | ✓ |  |
| 4 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FORGID | 所属公司 | int | - | ✓ |  |
| 6 | FLEVEL | 级次 | int | - | ✓ |  |
| 7 | FISDETAIL | 明细级 | char(1) | 1 | ✓ |  |
| 8 | FLONGNAME | 全称 | nvarchar(255) | 255 | ✓ |  |

### 28. `T_SRM_FAVORITE` — T_SRM_FAVORITE(收藏夹)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FTYPE | 收藏信息类别 | varchar(20) | 20 |  |  |
| 3 | FPRODUCTID | 收藏产品Id | int | - | ✓ |  |
| 4 | FUSERID | 收藏人 | int | - | ✓ |  |
| 5 | FCREATEDATE | 收藏日期 | datetime | - |  |  |
| 6 | FORGID | 企业ID | int | - | ✓ |  |

### 29. `T_SRM_FAVORITESUPPLIER` — T_SRM_FAVORITESUPPLIER(收藏夹-供应商)

- 字段 **6** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FTYPE | 收藏信息类别 | varchar(20) | 20 |  |  |
| 3 | FSUPPLIERORGID | 收藏的供应商Id | int | - | ✓ |  |
| 4 | FUSERID | 收藏人 | int | - | ✓ |  |
| 5 | FCREATEDATE | 收藏日期 | datetime | - |  |  |
| 6 | FORGID | 企业ID | int | - | ✓ |  |

### 30. `T_SRM_HELPDOCS` — T_SRM_HELPDOCS

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FTITLE | 小标题 | nvarchar(255) | 255 | ✓ |  |
| 3 | FCONTENT | 内容 | nvarchar(2000) | 2000 | ✓ |  |

### 31. `T_SRM_INQUIRYATTACH` — T_SRM_INQUIRYATTACH(询价附件)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 3 | FATTACHURL | 附件地址 | nvarchar(255) | 255 | ✓ |  |
| 4 | FATTACHNAME | 附件名 | nvarchar(100) | 100 | ✓ |  |

### 32. `T_SRM_INQUIRYSUBATTACH` — T_SRM_INQUIRYSUBATTACH(产品明细询价附件)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 父分录ID | int | - | ✓ | PK |
| 2 | FATTACHURL | 附件地址 | nvarchar(255) | 255 | ✓ |  |
| 3 | FATTACHNAME | 附件名 | nvarchar(100) | 100 | ✓ |  |
| 4 | FDETAILID | 内码 | int | - | ✓ |  |

### 33. `T_SRM_INQUIRYSUPPLIER` — T_SRM_INQUIRYSUPPLIER（定向询价供应商）

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FID | 内码FID | int | - | ✓ | PK |
| 3 | FSUPPLIERID | 供应商ID | int | - | ✓ |  |
| 4 | FINQUIRYSTATUS | 询价状态 | char(1) | 1 | ✓ |  |

### 34. `T_SRM_INQUIRYSUPPLY` — T_SRM_INQUIRYSUPPLY(询价指定供应商)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FINQUIRYID | 询价单ID | int | - | ✓ |  |
| 2 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 3 | FSUPPLYORGID | 指定公司 | int | - | ✓ |  |

### 35. `T_SRM_MENUTYPE` — T_SRM_MENUTYPE(菜单类别)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FMENUCODE | 菜单编码 | varchar(30) | 30 | ✓ |  |
| 3 | FPARENTID | 父菜单 | int | - | ✓ |  |
| 4 | FCONTROLLER | 默认Controller | varchar(30) | 30 | ✓ |  |
| 5 | FACTION | 默认Action | varchar(30) | 30 | ✓ |  |
| 6 | FMENUGROUP | 菜单分组 | varchar(10) | 10 | ✓ |  |
| 7 | FPERMISSIONITEM | 权限项目 | int | - | ✓ |  |

### 36. `T_SRM_MENUTYPE_L` — T_SRM_MENUTYPE_L(菜单类别多语言)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 主键 | int | - | ✓ |  |
| 2 | FID | 菜单Id | int | - | ✓ | PK |
| 3 | FLOCALEID | 语言 | int | - | ✓ |  |
| 4 | FMENUNAME | 菜单名称 | nvarchar(100) | 100 | ✓ |  |

### 37. `T_SRM_PERMISSIONITEM` — T_SRM_PERMISSIONITEM(权限项目)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FITEMID | 权限项目ID | int | - | ✓ |  |
| 2 | FPERMISSIONTYPEID | 对象类型 | int | - | ✓ |  |
| 3 | FPERMISSIONNAME | 项目名称 | nvarchar(50) | 50 | ✓ |  |

### 38. `T_SRM_PERMISSIONTYPE` — T_SRM_PERMISSIONTYPE(权限类别)

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPERMISSIONTYPEID | 类型ID | int | - | ✓ |  |
| 2 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |
| 3 | FSUBSYSID | 子系统 | varchar(20) | 20 | ✓ |  |

### 39. `T_SRM_PURCHASEORDER` — T_SRM_PURCHASEORDER（采购订单）

- 字段 **25** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FBILLNO | 订单号 | nvarchar(36) | 36 | ✓ |  |
| 3 | FSUPPLIERID | 供应商 | int | - | ✓ |  |
| 4 | FTELPHONE | 联系电话 | nvarchar(36) | 36 | ✓ |  |
| 5 | FCONTACTNAME | 联系人 | nvarchar(36) | 36 | ✓ |  |
| 6 | FPAYCONDITION | 付款条件 | nvarchar(50) | 50 | ✓ |  |
| 7 | FADDITIONALREMARKS | 补充说明 | nvarchar(250) | 250 | ✓ |  |
| 8 | FALLAMOUNT | 订单总金额 | decimal(23,10) | 23 | ✓ |  |
| 9 | FDATE | 创建日期 | datetime | - |  |  |
| 10 | FUSERID | 创建用户 | int | - | ✓ |  |
| 11 | FORGID | 创建组织（公司） | int | - | ✓ |  |
| 12 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 13 | FBILLSTATUS | 订单状态 | char(1) | 1 | ✓ |  |
| 14 | FSHIPPINGMETHODS | 运输方式 | nvarchar(20) | 20 | ✓ |  |
| 15 | FPREPAIDAMOUNT | 预付金额 | decimal(23,10) | 23 | ✓ |  |
| 16 | FPREPAIDRATE | 预付比例 | decimal(23,10) | 23 | ✓ |  |
| 17 | FDELIVERYADDRESS | 收货地址 | nvarchar(250) | 250 | ✓ |  |
| 18 | FINQUIRYID | 询价单Id | int | - | ✓ |  |
| 19 | FQUOTEID | 报价单ID | int | - |  |  |
| 20 | FORDERTYPEID | 订单生成类型 | char(1) | 1 | ✓ |  |
| 21 | FCUSTCONTACTNAME | 买方联系人 | nvarchar(36) | 36 | ✓ |  |
| 22 | FCUSTELPHONE | 买方电话 | nvarchar(36) | 36 | ✓ |  |
| 23 | FERPPOBILLID | ERP采购订单ID | nvarchar(50) | 50 | ✓ |  |
| 24 | FERPSOBILLID | ERP销售订单ID | nvarchar(50) | 50 | ✓ |  |
| 25 | FCURRENCYNAME | 币别名称（从ERP上传） | nvarchar(50) | 50 | ✓ |  |

### 40. `T_SRM_PURCHASEORDERENTRY` — T_SRM_PURCHASEORDERENTRY(采购订单明细)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - |  | PK |
| 2 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 3 | FPURPRODUCTID | 买方产品ID | int | - | ✓ |  |
| 4 | FSALPRODUCTID | 卖方产品ID | int | - | ✓ |  |
| 5 | FPRODUCTNUMBER | 产品编码 | nvarchar(36) | 36 | ✓ |  |
| 6 | FPRODUCTNAME | 产品名称 | nvarchar(100) | 100 | ✓ |  |
| 7 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 8 | FUNIT | 单位 | nvarchar(10) | 10 | ✓ |  |
| 9 | FPRODUCTDESCRIPTION | 产品描述 | nvarchar(255) | 255 | ✓ |  |
| 10 | FFIRSTCATID | 一级分类 | int | - | ✓ |  |
| 11 | FSECONDCATID | 二级分类 | int | - | ✓ |  |
| 12 | FCATEGORYID | 所属分类Id | int | - | ✓ |  |
| 13 | FTAXPRICE | 含税单价 | decimal(23,10) | 23 | ✓ |  |
| 14 | FDISCOUNTRATE | 折扣率 | decimal(23,10) | 23 | ✓ |  |
| 15 | FDELIVERYDATE | 交货日期 | datetime | - |  |  |
| 16 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 17 | FAMOUNT | 金额 | decimal(23,10) | 23 | ✓ |  |
| 18 | FBILLROWSTATUS | 订单行状态 | char(1) | 1 | ✓ |  |
| 19 | FTAXRATE | 税率 | decimal(23,10) | 23 | ✓ |  |
| 20 | FORDERDATE | 下达日期 | datetime | - |  |  |
| 21 | FREJECTDATE | 拒绝日期 | datetime | - |  |  |
| 22 | FCONFIRMDATE | 确认日期 | datetime | - |  |  |
| 23 | FSENDDATE | 发货日期 | datetime | - |  |  |
| 24 | FRECEIPTDATE | 收货日期 | datetime | - |  |  |
| 25 | FCLOSEDATE | 关闭日期 | datetime | - |  |  |
| 26 | FERPSOEntryId | ERP销售订单分录ID | varchar(36) | 36 | ✓ |  |
| 27 | FERPPOEntryId | ERP采购订单分录ID | varchar(36) | 36 | ✓ |  |

### 41. `T_SRM_PURPRODATTACH` — T_SRM_PURPRODATTACH(产品附件)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPRODUCTID | 产品ID | int | - | ✓ |  |
| 2 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 3 | FATTACHURL | 附件地址 | nvarchar(255) | 255 | ✓ |  |
| 4 | FATTACHNAME | 附件名 | nvarchar(100) | 100 | ✓ |  |

### 42. `T_SRM_PURPRODIMG` — T_SRM_PURPRODIMG(采购产品图片)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPRODUCTID | 产品ID | int | - | ✓ |  |
| 2 | FSMALLIMGPATH | 小图路径 | nvarchar(255) | 255 | ✓ |  |
| 3 | FLARGEIMGPATH | 大图路径 | nvarchar(255) | 255 | ✓ |  |
| 4 | FENTRYID | 分录ID | int | - | ✓ | PK |

### 43. `T_SRM_PURPRODINFO` — T_SRM_PURPRODINFO(采购产品资料)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPRODUCTID | 主键 | int | - | ✓ |  |
| 2 | FNUMBER | 产品编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FCATEGORYID | 所属分类Id | int | - | ✓ |  |
| 4 | FUNIT | 单位 | nvarchar(30) | 30 | ✓ |  |
| 5 | FIMG | 图片 | image | - |  |  |
| 6 | FIMGPATH | 图片Path | nvarchar(255) | 255 | ✓ |  |
| 7 | FSPECIFICATION | 规格型号 | nvarchar(255) | 255 | ✓ |  |
| 8 | FORGID | 企业ID | int | - | ✓ |  |
| 9 | FCUSTOMCATEGORYID | 自定义分类 | int | - | ✓ |  |
| 10 | FFIRSTCATID | 一级分类 | int | - | ✓ |  |
| 11 | FSECONDCATID | 二级分类 | int | - | ✓ |  |
| 12 | FNAME | 产品名称 | nvarchar(255) | 255 | ✓ |  |
| 13 | FBRAND | 品牌 | nvarchar(100) | 100 | ✓ |  |
| 14 | FDETAILDESC | 补充说明 | nvarchar(255) | 255 | ✓ |  |
| 15 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 16 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 17 | FRCENTORDERDATE | 最新采购日期 | datetime | - |  |  |
| 18 | FCREATORID | 创建人 | int | - | ✓ |  |
| 19 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 20 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 21 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 22 | FERPPRODID | 企业ERP产品ID | varchar(36) | 36 | ✓ |  |

### 44. `T_SRM_PURPRODPRICE` — T_SRM_PURPRODPRICE(采购产品价格信息)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | int | - | ✓ | PK |
| 2 | FPRODUCTID | 产品ID | int | - | ✓ |  |
| 3 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 4 | FQUOTEPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 5 | FINTERVAL | 数量段 | nvarchar(100) | 100 | ✓ |  |

### 45. `T_SRM_PURPRODPROP` — T_SRM_PURPRODPROP(供应产品属性)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | int | - | ✓ | PK |
| 2 | FPRODUCTID | 产品ID | int | - | ✓ |  |
| 3 | FPROPNAME | 属性名 | nvarchar(100) | 100 | ✓ |  |
| 4 | FPROPVALUE | 属性值 | nvarchar(100) | 100 | ✓ |  |

### 46. `T_SRM_PURREQUIREMENT` — T_SRM_PURREQUIREMENT(采购需求单)

- 字段 **22** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - | ✓ | PK |
| 2 | FTITLE | 标题 | nvarchar(100) | 100 | ✓ |  |
| 3 | FEXPIRYDATE | 截止日期 | datetime | - |  |  |
| 4 | FRECEIPTPLACE | 收货地 | nvarchar(255) | 255 | ✓ |  |
| 5 | FINVOICEREQS | 发票要求 | nvarchar(20) | 20 | ✓ |  |
| 6 | FAREA | 所在地区 | nvarchar(100) | 100 | ✓ |  |
| 7 | FREMARKS | 详细(补充)说明 | nvarchar(1000) | 1000 | ✓ |  |
| 8 | FORGID | 所在公司 | int | - | ✓ |  |
| 9 | FCONTACTNAME | 联系人 | nvarchar(100) | 100 | ✓ |  |
| 10 | FCONTACTTEL | 联系电话 | nvarchar(100) | 100 | ✓ |  |
| 11 | FDATE | 采购需求日期 | datetime | - |  |  |
| 12 | FBILLSTATUS | 状态 | char(1) | 1 | ✓ |  |
| 13 | FCOUNTRYID | 国家 | int | - | ✓ |  |
| 14 | FPROVINCEID | 省份 | int | - | ✓ |  |
| 15 | FCITYID | 城市 | int | - | ✓ |  |
| 16 | FREGIONID | 地区 | int | - | ✓ |  |
| 17 | FDETAILADDRESS | 详细地址 | nvarchar(255) | 255 | ✓ |  |
| 18 | FUSERID | 创建人(用户) | int | - | ✓ |  |
| 19 | FTRADECONDITIONS | 交易方式 | nvarchar(20) | 20 | ✓ |  |
| 20 | FPAYCONDITION | 付款条件 | nvarchar(50) | 50 | ✓ |  |
| 21 | FBILLTYPE | 单据生成类型 | char(1) | 1 | ✓ |  |
| 22 | FCURRENCYID | 币别 | int | - | ✓ |  |

### 47. `T_SRM_PURREQUIREMENTENTRY` — T_SRM_PURREQUIREMENTENTRY采购需求产品)

- 字段 **15** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | FID | int | - |  | PK |
| 2 | FENTRYID | FENTRYID | int | - | ✓ | PK |
| 3 | FPRODID | 产品编码 | int | - | ✓ |  |
| 4 | FPRODNAME | 产品名称 | nvarchar(100) | 100 | ✓ |  |
| 5 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 6 | FUNIT | 单位 | nvarchar(10) | 10 | ✓ |  |
| 7 | FPRODDEC | 产品描述 | nvarchar(255) | 255 | ✓ |  |
| 8 | FFIRSTCATID | 一级分类 | int | - | ✓ |  |
| 9 | FSECONDCATID | 二级分类 | int | - | ✓ |  |
| 10 | FCATEGORYID | 所属分类Id | int | - | ✓ |  |
| 11 | FPRODUCTID | 采购方产品ID | int | - | ✓ |  |
| 12 | FSPECIFICATION | 规格型号 | nvarchar(255) | 255 | ✓ |  |
| 13 | FPLANAMOUNT | 计划采购金额 | decimal(23,10) | 23 | ✓ |  |
| 14 | FSOURCEENTRYID | (ERP)源单分录ID | int | - | ✓ |  |
| 15 | FSOURCETYPE | 源单(ERP)类型 | nvarchar(36) | 36 | ✓ |  |

### 48. `T_SRM_PURSUPPLIER` — T_SRM_PURSUPPLIER(管理供应商)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 本公司ID | int | - | ✓ |  |
| 2 | FSUPORGID | 供应商对应公司ID | int | - | ✓ |  |
| 3 | FSUPTYPEID | 自定义供应商类型 | int | - | ✓ |  |
| 4 | FID | GUID | varchar(36) | 36 | ✓ | PK |
| 5 | FERPSUPPLIERID | 企业ERP供应商ID | varchar(36) | 36 | ✓ |  |

### 49. `T_SRM_PURSUPTYPE` — T_SRM_PURSUPTYPE(自定义供应商类别)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 本公司ID | int | - | ✓ |  |
| 2 | FTYPEID | 类型ID | int | - | ✓ |  |
| 3 | FTYPENAME | 类型名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FLEVEL | 级次 | int | - | ✓ |  |
| 5 | FISDETAIL | 是否明细 | char(1) | 1 | ✓ |  |
| 6 | FPARENTID | 父节点 | int | - | ✓ |  |
| 7 | FLONGNAME | 全称 | nvarchar(255) | 255 | ✓ |  |

### 50. `T_SRM_QUOTEATTACH` — T_SRM_QUOTEATTACH(报价附件)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FID | 内码FID | int | - | ✓ | PK |
| 3 | FATTACHURL | 附件地址 | nvarchar(255) | 255 | ✓ |  |
| 4 | FATTACHNAME | 附件名 | nvarchar(100) | 100 | ✓ |  |

### 51. `T_SRM_QUOTEINFOATTACH` — T_SRM_QUOTEINFOATTACH(报价产品附件)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 分录ID | int | - | ✓ | PK |
| 2 | FID | 内码FID | int | - | ✓ | PK |
| 3 | FATTACHURL | 附件地址 | nvarchar(255) | 255 | ✓ |  |
| 4 | FATTACHNAME | 附件名 | nvarchar(100) | 100 | ✓ |  |

### 52. `T_SRM_RECEIVEINQUIRY` — T_SRM_RECEIVEINQUIRY（报价方接收询价信息表）

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FQUOTEID | 报价方(组织公司) | int | - | ✓ |  |
| 3 | FINQUIRYID | 询价方(组织公司) | int | - | ✓ |  |
| 4 | FDATE | 创建日期 | datetime | - |  |  |
| 5 | FUSERID | 创建用户 | int | - | ✓ |  |
| 6 | FORGID | 创建组织（公司） | int | - | ✓ |  |
| 7 | FINQUIRYBILLID | 询价ID | int | - | ✓ |  |

### 53. `T_SRM_ROLE` — T_SRM_ROLE(角色)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FROLEID | 角色ID | int | - | ✓ |  |
| 2 | FNUMBER | 角色编码 | nvarchar(30) | 30 | ✓ |  |
| 3 | FNAME | 名称 | nvarchar(80) | 80 | ✓ |  |
| 4 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |

### 54. `T_SRM_ROLEPERMISSIONITEM` — T_SRM_ROLEPERMISSIONITEM(角色权限关联表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FROLEID | 角色ID | int | - | ✓ |  |
| 2 | FPERMISSIONID | 权限ID | int | - | ✓ |  |

### 55. `T_SRM_SALCUSTTYPE` — T_SRM_SALCUSTTYPE(自定义客户类别)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FORGID | 本公司ID | int | - | ✓ |  |
| 2 | FTYPEID | 类型ID | int | - | ✓ |  |
| 3 | FTYPENAME | 类型名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FLEVEL | 级次 | int | - | ✓ |  |
| 5 | FISDETAIL | 是否明细 | char(1) | 1 | ✓ |  |
| 6 | FPARENTID | 父节点 | int | - | ✓ |  |
| 7 | FLONGNAME | 全称 | nvarchar(255) | 255 | ✓ |  |

### 56. `T_SRM_SALPRODCUST` — T_SRM_SALPRODCUST(销售商品定向发布客户)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPRODUCTID | 产品ID | int | - | ✓ |  |
| 2 | FCUSTORGID | 客户ID | int | - | ✓ |  |
| 3 | FCREATEDATE | 发布日期 | datetime | - |  |  |
| 4 | FCREATOR | 发布者 | int | - | ✓ |  |

### 57. `T_SRM_SALPRODIMG` — T_SRM_SALPRODIMG(销售产品图片信息)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | int | - | ✓ | PK |
| 2 | FPRODUCTID | 产品ID | int | - | ✓ |  |
| 3 | FSMALLIMGPATH | 小图路径 | nvarchar(255) | 255 | ✓ |  |
| 4 | FLARGEIMGPATH | 大图路径 | nvarchar(255) | 255 | ✓ |  |

### 58. `T_SRM_SALPRODINFO` — T_SRM_SALPRODINFO(销售产品资料)

- 字段 **36** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPRODUCTID | 主键 | int | - | ✓ |  |
| 2 | FNUMBER | 产品编码 | nvarchar(80) | 80 | ✓ |  |
| 3 | FCATEGORYID | 所属分类Id | int | - | ✓ |  |
| 4 | FUNIT | 销售单位 | nvarchar(30) | 30 | ✓ |  |
| 5 | FIMG | 图片 | image | - |  |  |
| 6 | FIMGPATH1 | 图片Path1 | nvarchar(255) | 255 | ✓ |  |
| 7 | FIMGPATH2 | 图片Path2 | nvarchar(255) | 255 | ✓ |  |
| 8 | FIMGPATH | 图片Path | nvarchar(255) | 255 | ✓ |  |
| 9 | FSPECIFICATION | 规格型号 | nvarchar(255) | 255 | ✓ |  |
| 10 | FCUSTOMCATEGORYID | 自定义分类 | int | - | ✓ |  |
| 11 | FFIRSTCATID | 一级分类 | int | - | ✓ |  |
| 12 | FSECONDCATID | 二级分类 | int | - | ✓ |  |
| 13 | FPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |
| 14 | FNAME | 名称 | nvarchar(255) | 255 | ✓ |  |
| 15 | FBRAND | 品牌 | nvarchar(100) | 100 | ✓ |  |
| 16 | FDETAILDESC | 说明 | nvarchar(255) | 255 | ✓ |  |
| 17 | FORGID | 所在公司 | int | - | ✓ |  |
| 18 | FRELEASESTATUS | 发布状态 | varchar(20) | 20 | ✓ |  |
| 19 | FPUBLISHSET | 产品种类 | varchar(20) | 20 | ✓ |  |
| 20 | FMAXQTY | 可售数量 | decimal(23,10) | 23 | ✓ |  |
| 21 | FVALIDPERIOD | 信息有效期 | varchar(20) | 20 | ✓ |  |
| 22 | FHTML | HTML | nvarchar(2000) | 2000 |  |  |
| 23 | FPACKAGE | 封装 | nvarchar(100) | 100 | ✓ |  |
| 24 | FTYPE | 类型 | nvarchar(100) | 100 | ✓ |  |
| 25 | FCURRENCYID | 币别 | int | - | ✓ |  |
| 26 | FRELEASEMODE | 发布方式 | varchar(1) | 1 | ✓ |  |
| 27 | FCREATORID | 创建人 | int | - | ✓ |  |
| 28 | FCREATEDATE | 创建日期 | datetime | - |  |  |
| 29 | FMODIFYDATE | 修改日期 | datetime | - |  |  |
| 30 | FMODIFIERID | 修改人 | int | - | ✓ |  |
| 31 | FPUBLISHDATE | 发布日期 | datetime | - |  |  |
| 32 | FPUBLISHERID | 发布人 | int | - | ✓ |  |
| 33 | FENDDATE | 到期日 | datetime | - |  |  |
| 34 | FHTML_TAG | htmlimage | image | - |  |  |
| 35 | FERPPRODID | 企业ERP产品ID | varchar(36) | 36 | ✓ |  |
| 36 | FMINQTY | 最小批量 | decimal(23,10) | 23 | ✓ |  |

### 59. `T_SRM_SALPRODPRICE` — T_SRM_SALPRODPRICE(销售产品价格信息)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | int | - | ✓ | PK |
| 2 | FPRODUCTID | 产品ID | int | - | ✓ |  |
| 3 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 4 | FINTERVAL | 数量段 | nvarchar(100) | 100 | ✓ |  |
| 5 | FQUOTEPRICE | 单价 | decimal(23,10) | 23 | ✓ |  |

### 60. `T_SRM_SALPRODPROP` — T_SRM_SALPRODPROP(产品自定义属性)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FENTRYID | 主键 | int | - | ✓ | PK |
| 2 | FPRODUCTID | 产品id | int | - | ✓ |  |
| 3 | FPROPNAME | 属性名称 | nvarchar(100) | 100 | ✓ |  |
| 4 | FPROPVALUE | 属性值 | nvarchar(100) | 100 | ✓ |  |
| 5 | FPROPTYPE | 属性类型 | varchar(20) | 20 | ✓ |  |

### 61. `T_SRM_SHOPPINGCART` — T_SRM_SHOPPINGCART(购物车)

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FPRODUCTID | 商品id | int | - | ✓ |  |
| 3 | FUNITID | 单位 | nvarchar(30) | 30 | ✓ |  |
| 4 | FQTY | 数量 | decimal(23,10) | 23 | ✓ |  |
| 5 | FPRICE | 单价 | decimal(19,6) | 19 | ✓ |  |
| 6 | FUSERID | 购买人 | int | - | ✓ |  |
| 7 | FDATE | 购买日期 | datetime | - |  |  |
| 8 | FCOMPANYID | 卖方公司 | int | - | ✓ |  |
| 9 | FORGID | 买方公司 | int | - | ✓ |  |

### 62. `T_SRM_SILOG` — T_SRM_SILOG(日志)

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | varchar(36) | 36 | ✓ | PK |
| 2 | FUSERID | 用户ID | int | - | ✓ |  |
| 3 | FORGID | 组织ID | int | - | ✓ |  |
| 4 | FDATETIME | 时间 | datetime | - |  |  |
| 5 | FCOMPUTERNAME | 计算机名 | navarchar(100) | 100 | ✓ |  |
| 6 | FSUBSYSTEMID | 子系统 | varchar(36) | 36 | ✓ |  |
| 7 | FIPADDRESS | IP地址 | nvarchar(100) | 100 | ✓ |  |
| 8 | FDESCRIPTION | 描述 | nvarchar(2000) | 2000 | ✓ |  |
| 9 | FENVIRONMENT | 环境 | char(1) | 1 | ✓ |  |
| 10 | FOBJECTTYPEID | 对象 | nvarchar(50) | 50 | ✓ |  |
| 11 | FOPERATENAME | 操作 | nvarchar(50) | 50 | ✓ |  |

### 63. `T_SRM_SUBSYS` — T_SRM_SUBSYS(子系统)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FSUBSYSID | 系统ID | varchar(20) | 20 | ✓ |  |
| 2 | FNAME | 名称 | nvarchar(100) | 100 | ✓ |  |

### 64. `T_SRM_SYSTEMMSG` — T_SRM_SYSTEMMSG(系统消息)

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMSGID | 消息ID | varchar(36) | 36 | ✓ |  |
| 2 | FTITLE | 标题 | nvarchar(255) | 255 | ✓ |  |
| 3 | FCONTENT | 消息内容 | nvarchar(2000) | 2000 | ✓ |  |
| 4 | FSENDDATE | 发送时间 | datetime | - | ✓ |  |
| 5 | FSENDTYPE | 发送类型 | char(1) | 1 | ✓ |  |

### 65. `T_SRM_USERBUSMSGSTATUS` — T_SRM_USERBUSMSGSTATUS(用户业务消息状态表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 用户ID | int | - | ✓ |  |
| 2 | FMSGID | 消息ID | varchar(36) | 36 | ✓ |  |
| 3 | FHASREAD | 已读 | char(1) | 1 | ✓ |  |
| 4 | FHASDELETE | 已删除 | char(1) | 1 | ✓ |  |

### 66. `T_SRM_USERFINDPASS` — T_SRM_USERFINDPASS(用户密码找回)

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 主键 | int | - | ✓ | PK |
| 2 | FUSERID | 用户ID | int | - | ✓ |  |
| 3 | FMEMO | 识别码 | varchar(255) | 255 | ✓ |  |
| 4 | FFINDDATE | 日期 | datetime | - |  |  |
| 5 | FEMAIL | 邮箱 | varchar(80) | 80 | ✓ |  |
| 6 | FMOBILE | 手机 | varchar(30) | 30 | ✓ |  |
| 7 | FSTATUS | 状态 | char(1) | 1 | ✓ |  |

### 67. `T_SRM_USERINFO` — T_SRM_USERINFO(用户)

- 字段 **27** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 用户ID | int | - | ✓ |  |
| 2 | FENTRYID | ENTRYID | int | - | ✓ | PK |
| 3 | FDESCRIPTION | 描述 | nvarchar(255) | 255 | ✓ |  |
| 4 | FORGID | 公司ID | int | - | ✓ |  |
| 5 | FISMAINUSER | 是否主账户 | char(1) | 1 | ✓ |  |
| 6 | FTEL | 固定电话 | nvarchar(100) | 100 | ✓ |  |
| 7 | FPHONE | 手机 | nvarchar(100) | 100 | ✓ |  |
| 8 | FEMAIL | 电子邮箱 | nvarchar(100) | 100 | ✓ |  |
| 9 | FUSERNAME | 真实姓名 | nvarchar(100) | 100 | ✓ |  |
| 10 | FFAX | 传真 | nvarchar(100) | 100 | ✓ |  |
| 11 | FUSERACCOUNT | 会员账号 | nvarchar(100) | 100 | ✓ |  |
| 12 | FSEX | 性别 | char(1) | 1 | ✓ |  |
| 13 | FUSERTYPE | 会员身份 | char(1) | 1 | ✓ |  |
| 14 | FPOSITION | 职位 | nvarchar(100) | 100 | ✓ |  |
| 15 | FDEPTNAME | 部门 | nvarchar(100) | 100 | ✓ |  |
| 16 | FPOSTCODE | 邮编 | varchar(20) | 20 | ✓ |  |
| 17 | FFax_Code | 传真区号 | varchar(20) | 20 | ✓ |  |
| 18 | FFax_Inter | 传真国际号 | varchar(20) | 20 | ✓ |  |
| 19 | FTel_Inter | 电话国际号 | varchar(20) | 20 | ✓ |  |
| 20 | FTel_Code | 电话区号 | varchar(20) | 20 | ✓ |  |
| 21 | FDEFROLE | 默认角色 | varchar(20) | 20 | ✓ |  |
| 22 | FPURATTPROD | 采购关注的产品 | nvarchar(255) | 255 | ✓ |  |
| 23 | FPURATTTRADE | 采购关注的行业 | nvarchar(255) | 255 | ✓ |  |
| 24 | FSALATTPROD | 销售关注的产品 | nvarchar(255) | 255 | ✓ |  |
| 25 | FSALATTTRADE | 销售关注的行业 | nvarchar(255) | 255 | ✓ |  |
| 26 | FACCESSTOKEN | TOKEN | varchar(36) | 36 | ✓ |  |
| 27 | FCUSTOMCATEGORY | 账户类别 | varchar(100) | 100 | ✓ |  |

### 68. `T_SRM_USERMSGCONFIG` — T_SRM_USERMSGCONFIG(用户消息配置)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 用户ID | int | - | ✓ |  |
| 2 | FACCEPT | 接收消息配置 | varchar(10) | 10 | ✓ |  |

### 69. `T_SRM_USERPERMISSION` — T_SRM_USERPERMISSION(用户权限表)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 用户ID | int | - | ✓ |  |
| 2 | FPERMISSIONID | 权限ID | int | - | ✓ |  |

### 70. `T_SRM_USERROLE` — T_SRM_USERROLE(用户角色对应关系)

- 字段 **2** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 用户ID | int | - | ✓ |  |
| 2 | FROLEID | 角色ID | int | - | ✓ |  |

### 71. `T_SRM_USERSYSMSGSTATUS` — T_SRM_USERSYSMSGSTATUS(用户系统消息状态表)

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FUSERID | 用户ID | int | - | ✓ |  |
| 2 | FMSGID | 消息ID | varchar(36) | 36 | ✓ |  |
| 3 | FHASREAD | 已读 | char(1) | 1 | ✓ |  |
| 4 | FHASDELETE | 已删除 | char(1) | 1 | ✓ |  |

## 三、本模块外键清单

| 约束名 | 父表 | 父列 | 子表 | 子列 |
|---|---|---|---|---|
| Reference_2 | `T_SRM_QUOTEDPRICEBILL` | FID | `T_SRM_QUOTEINFO` | FID |
| Reference_1 | `T_SRM_INQUIRYBILL` | FID | `T_SRM_INQUIRYPDT` | FID |
