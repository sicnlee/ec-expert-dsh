# 分类 22：CDP协同开发平台

> 表数 **48** ｜ 字段总数 **377** ｜ 本模块外键 **20** ｜ 索引：`00-总览与索引.md`
> 定位：协同开发平台

## 一、表清单（按关联度排序）

| # | 表名 | 中文名 | 字段数 | 相关表 | 被引用(父) | 引用(子) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `T_CDP_HISTORYAUTHORIZE` | 企业认证历史 | 27 | 4 | 4 | 0 |
| 2 | `T_CDP_PublishApp` | 发布应用 | 33 | 3 | 3 | 0 |
| 3 | `T_CDP_Institution` | 机构 | 4 | 2 | 2 | 0 |
| 4 | `T_CDP_Region` | 区域 | 4 | 2 | 2 | 0 |
| 5 | `T_CDP_HISTORYAUTHORIZE_P` | 企业认证-产品类型 | 5 | 2 | 1 | 1 |
| 6 | `T_CDP_COMPANY` | 企业附表 | 17 | 1 | 1 | 0 |
| 7 | `T_CDP_Document` | 平台资料 | 6 | 1 | 1 | 0 |
| 8 | `T_CDP_DynamicNews` | 平台动态 | 7 | 1 | 1 | 0 |
| 9 | `T_CDP_MenuContent` | 菜单内容 | 4 | 1 | 1 | 0 |
| 10 | `T_CDP_MenuDetailContent` | 菜单明细内容 | 5 | 1 | 1 | 0 |
| 11 | `T_CDP_Notice` | 平台公告 | 5 | 1 | 1 | 0 |
| 12 | `T_CDP_Practice` | 申请体验 | 30 | 1 | 1 | 0 |
| 13 | `T_CDP_Qualification` | 个人资质 | 19 | 1 | 1 | 0 |
| 14 | `T_CDP_HISTORYAUTHORIZE_I` | 企业授权范围-机构 | 3 | 2 | 0 | 2 |
| 15 | `T_CDP_HISTORYAUTHORIZE_R` | 企业授权范围-区域 | 3 | 2 | 0 | 2 |
| 16 | `T_CDP_COMPANY_L` | 企业附表多语言 | 7 | 1 | 0 | 1 |
| 17 | `T_CDP_Document_L` | 平台资料多语言 | 4 | 1 | 0 | 1 |
| 18 | `T_CDP_DynamicNews_L` | 平台动态多语言 | 4 | 1 | 0 | 1 |
| 19 | `T_CDP_HISTORYAUTHORIZE_L` | 企业资质多语言 | 4 | 1 | 0 | 1 |
| 20 | `T_CDP_HISTORYAUTHORIZE_M` | 企业认证-领域 | 4 | 1 | 0 | 1 |
| 21 | `T_CDP_Institution_L` | 机构-多语言 | 4 | 1 | 0 | 1 |
| 22 | `T_CDP_MenuContent_L` | 菜单内容多语言 | 4 | 1 | 0 | 1 |
| 23 | `T_CDP_MenuDetailContent_L` | 菜单明细内容多语言 | 4 | 1 | 0 | 1 |
| 24 | `T_CDP_NOTICE_L` | 平台公告多语言 | 4 | 1 | 0 | 1 |
| 25 | `T_CDP_Practice_H` | 申请体验-审批历史 | 17 | 1 | 0 | 1 |
| 26 | `T_CDP_PublishApp_H` | 应用发布-审批历史 | 10 | 1 | 0 | 1 |
| 27 | `T_CDP_PublishApp_I` | 应用发布-行业 | 3 | 1 | 0 | 1 |
| 28 | `T_CDP_PublishApp_R` | 应用发布-领域 | 3 | 1 | 0 | 1 |
| 29 | `T_CDP_Qualification_L` | 个人资质多语言 | 4 | 1 | 0 | 1 |
| 30 | `T_CDP_Region_L` | 区域-多语言 | 4 | 1 | 0 | 1 |
| 31 | `T_CDP_BuildLog` | 构建日志 | 9 | 0 | 0 | 0 |
| 32 | `T_CDP_BusinessObject` | 业务对象 | 9 | 0 | 0 | 0 |
| 33 | `T_CDP_DEVPROJECT` | 项目开发 | 5 | 0 | 0 | 0 |
| 34 | `T_CDP_HISTORYAPPLY` | 企业申请历史 | 10 | 0 | 0 | 0 |
| 35 | `T_CDP_HISTORYINVITE` | 企业邀请历史 | 10 | 0 | 0 | 0 |
| 36 | `T_CDP_HistoryCompany` | 企业服务历史 | 7 | 0 | 0 | 0 |
| 37 | `T_CDP_HistoryInptData` | 导入数据 | 10 | 0 | 0 | 0 |
| 38 | `T_CDP_MENU` | CDP菜单 | 4 | 0 | 0 | 0 |
| 39 | `T_CDP_MENUDETAIL` | CDP菜单明细 | 4 | 0 | 0 | 0 |
| 40 | `T_CDP_MyProject` | 个人项目 | 8 | 0 | 0 | 0 |
| 41 | `T_CDP_ORGTYPEROLE` | 组织类型角色表 | 3 | 0 | 0 | 0 |
| 42 | `T_CDP_PROJECT` | 项目附表 | 7 | 0 | 0 | 0 |
| 43 | `T_CDP_Resource` | 资源 | 4 | 0 | 0 | 0 |
| 44 | `T_CDP_USERROLE` | 项目用户角色 | 3 | 0 | 0 | 0 |
| 45 | `T_CDP_USERS` | 用户附表 | 11 | 0 | 0 | 0 |
| 46 | `T_CDP_VMControl` | 企业虚机数量控制 | 4 | 0 | 0 | 0 |
| 47 | `T_CDP_Workspace` | 工作桌面 | 7 | 0 | 0 | 0 |
| 48 | `t_CDP_Environment` | 项目体验环境 | 10 | 0 | 0 | 0 |

## 二、逐表字段与关系

### 1. `T_CDP_HISTORYAUTHORIZE` — 企业认证历史

- 字段 **27** ｜ 相关表 4 ｜ ⬆️被引用(作为父表) 4 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 内码 | int | - | ✓ | 被引用→T_CDP_HISTORYAUTHORIZE_P.FID; 被引用→T_CDP_HISTORYAUTHORIZE_R.FID; 被引用→T_CDP_HISTORYAUTHORIZE_I.FID; 被引用→T_CDP_HISTORYAUTHORIZE_L.FId |
| 2 | FQUALIFICATIONTYPE | 认证类型 | nvarchar(50) | 50 |  |  |
| 3 | FAppliantId | 申请人内码 | int | - |  |  |
| 4 | FApplyTime | 申请日期 | datetime | - |  |  |
| 5 | FCOMPANY | 申请企业 | int | - |  |  |
| 6 | FApplyRemark | 申请说明 | nvarchar(255) | 255 |  |  |
| 7 | FApproverId | 审批人 | int | - |  |  |
| 8 | FApproveTime | 审批日期 | datetime | - |  |  |
| 9 | FApproveRemark | 审批说明 | nvarchar(255) | 255 |  |  |
| 10 | FStatus | 状态 | nvarchar(50) | 50 |  |  |
| 11 | FRank | 企业等级 | nvarchar(50) | 50 |  |  |
| 12 | FNo | 资质证书编号 | nvarchar(50) | 50 |  |  |
| 13 | FStartTime | 资质生效日期 | datetime | - |  |  |
| 14 | FEndTime | 资质失效日期 | datetime | - |  |  |
| 15 | FAUTHORIZEID | 企业认证信息内码 | int | - |  |  |
| 16 | FInfoStatus | 信息状态 | nvarchar(50) | 50 |  |  |
| 17 | FDEVELOPERNUMBER | 开发技术人数 | int | - |  |  |
| 18 | FDEVELOPERNUMBER2 | 开发交付人数 | int | - |  |  |
| 19 | FImplementNumber | 实施交付人数 | int | - |  |  |
| 20 | FPREMIUM | 保证金 | nvarchar(50) | 50 |  |  |
| 21 | FCONTRACTENDDATE | 合同到期日期 | datetime | - |  |  |
| 22 | FRANGE | 企业业务授权范围 | int | - |  |  |
| 23 | FRegion | 企业所属区域 | int | - |  |  |
| 24 | FInstitution | 企业所属机构 | int | - |  |  |
| 25 | FNOTES | 认证备注 | nvarchar(255) | 255 |  |  |
| 26 | FBILLNO | 编码 | nvarchar(50) | 50 |  |  |
| 27 | FPRODUCT | 产品简介 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CDP_HISTORYAUTHORIZE.FId` ← `T_CDP_HISTORYAUTHORIZE_P.FID` （Reference_11）
  - `T_CDP_HISTORYAUTHORIZE.FId` ← `T_CDP_HISTORYAUTHORIZE_R.FID` （Reference_12）
  - `T_CDP_HISTORYAUTHORIZE.FId` ← `T_CDP_HISTORYAUTHORIZE_I.FID` （Reference_13）
  - `T_CDP_HISTORYAUTHORIZE.FId` ← `T_CDP_HISTORYAUTHORIZE_L.FId` （Reference_9）

### 2. `T_CDP_PublishApp` — 发布应用

- 字段 **33** ｜ 相关表 3 ｜ ⬆️被引用(作为父表) 3 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_CDP_PublishApp_I.FID; 被引用→T_CDP_PublishApp_R.FID; 被引用→T_CDP_PublishApp_H.FID |
| 2 | FNumber | 应用简称 | nvarchar(50) | 50 |  |  |
| 3 | FNAME | 应用名称 | nvarchar(50) | 50 |  |  |
| 4 | FAPPLYTIME | 申请日期 | datetime | - |  |  |
| 5 | FAPPLIANTID | 申请人 | int | - |  |  |
| 6 | FAPPLICANTNAME | 申请人姓名 | nvarchar(50) | 50 |  |  |
| 7 | FPROJECTID | 项目内码 | int | - |  |  |
| 8 | FDEVELOPETYPE | 应用来源 | char(1) | 1 |  |  |
| 9 | FCONTACTID | 联系人内码 | int | - |  |  |
| 10 | FCONTACTIDMOBLE | 联系人手机 | nvarchar(50) | 50 |  |  |
| 11 | FCONTACTNAME | 联系人姓名 | nvarchar(50) | 50 |  |  |
| 12 | FPKGID | 构建版本 | nvarchar(50) | 50 |  |  |
| 13 | FPRODUCT | 产品类型 | nvarchar(50) | 50 |  |  |
| 14 | FVERSION | 适用版本 | nvarchar(50) | 50 |  |  |
| 15 | FNOTE | 版本说明 | nvarchar(50) | 50 |  |  |
| 16 | FREMARKS | 应用简介 | nvarchar(100) | 100 |  |  |
| 17 | FCANPRACTICE | 是否可以体验 | char(1) | 1 |  |  |
| 18 | FTITLE | 标题 | nvarchar(50) | 50 |  |  |
| 19 | FKEYWORDS | 关键字 | nvarchar(50) | 50 |  |  |
| 20 | FDESCRIPTION | 描述 | nvarchar(255) | 255 |  |  |
| 21 | FDETAIL | 应用详细 | nvarchar(255) | 255 |  |  |
| 22 | FORGID | 所属企业 | int | - |  |  |
| 23 | FAPPORGNAME | 应用提供商 | nvarchar(80) | 80 |  |  |
| 24 | FINFOSTATUS | 信息状态 | nvarchar(50) | 50 |  |  |
| 25 | FAPPROVEDATE | 审批日期 | datetime | - |  |  |
| 26 | FSTATUS | 审批结果 | nvarchar(50) | 50 |  |  |
| 27 | FAPPROVEID | 审批人 | nvarchar(50) | 50 |  |  |
| 28 | FAPPROVENAME | 审批人姓名 | nvarchar(50) | 50 |  |  |
| 29 | FAPPROVEREMARKS | 审批意见 | nvarchar(255) | 255 |  |  |
| 30 | FSTARTDATE | 应用生效日期 | datetime | - |  |  |
| 31 | FENDDATE | 应用失效日期 | datetime | - |  |  |
| 32 | FAPPROVENOTE | 审批备注 | nvarchar(255) | 255 |  |  |
| 33 | FLOGO | 应用LOGO | nvarchar(400) | 400 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CDP_PublishApp.FID` ← `T_CDP_PublishApp_I.FID` （Reference_17）
  - `T_CDP_PublishApp.FID` ← `T_CDP_PublishApp_R.FID` （Reference_18）
  - `T_CDP_PublishApp.FID` ← `T_CDP_PublishApp_H.FID` （Reference_19）

### 3. `T_CDP_Institution` — 机构

- 字段 **4** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_CDP_Institution_L.FID; 被引用→T_CDP_HISTORYAUTHORIZE_I.FInstitutionID |
| 2 | FNUMBER | 编码 | nvarchar(50) | 50 |  |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CDP_Institution.FID` ← `T_CDP_Institution_L.FID` （Reference_10）
  - `T_CDP_Institution.FID` ← `T_CDP_HISTORYAUTHORIZE_I.FInstitutionID` （Reference_16）

### 4. `T_CDP_Region` — 区域

- 字段 **4** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 2 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK; 被引用→T_CDP_Region_L.FID; 被引用→T_CDP_HISTORYAUTHORIZE_R.FRegionID |
| 2 | FNUMBER | 编码 | nvarchar(50) | 50 |  |  |
| 3 | FDOCUMENTSTATUS | 数据状态 | char(1) | 1 |  |  |
| 4 | FFORBIDSTATUS | 禁用状态 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CDP_Region.FID` ← `T_CDP_Region_L.FID` （Reference_5）
  - `T_CDP_Region.FID` ← `T_CDP_HISTORYAUTHORIZE_R.FRegionID` （Reference_15）

### 5. `T_CDP_HISTORYAUTHORIZE_P` — 企业认证-产品类型

- 字段 **5** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 企业认证内码 | int | - |  | PK; FK→T_CDP_HISTORYAUTHORIZE.FId |
| 2 | FEntryID | 产品表内码 | int | - | ✓ | 被引用→T_CDP_HISTORYAUTHORIZE_M.FEntryID |
| 3 | FPRODUCTTYPE | 产品辅助资料内码 | nvarchar(50) | 50 |  |  |
| 4 | FPROJECTNUMBER | 从事产品人数 | int | - |  |  |
| 5 | FISSELECTED | 是否申请该产品认证 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CDP_HISTORYAUTHORIZE_P.FEntryID` ← `T_CDP_HISTORYAUTHORIZE_M.FEntryID` （Reference_14）
- ⬇️ 引用（作为子表）：
  - `T_CDP_HISTORYAUTHORIZE_P.FID` → `T_CDP_HISTORYAUTHORIZE.FId` （Reference_11）

### 6. `T_CDP_COMPANY` — 企业附表

- 字段 **17** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 分录内码 | int | - | ✓ | 被引用→T_CDP_COMPANY_L.FEntryId |
| 2 | FORGID | 组织内码 | int | - |  |  |
| 3 | FType | 企业类别 | nvarchar(50) | 50 |  |  |
| 4 | FRegCapital | 注册资本 | nvarchar(50) | 50 |  |  |
| 5 | FCONTACTID | 联系人内码 | nvarchar(50) | 50 |  |  |
| 6 | FPROVINCE | 省份 | nvarchar(50) | 50 |  |  |
| 7 | FCity | 城市 | nvarchar(50) | 50 |  |  |
| 8 | FDESCRIPTION | 业务描述 | nvarchar(2000) | 2000 |  |  |
| 9 | FRegisterTime | 注册日期 | datetime | - |  |  |
| 10 | FSize | 人员规模 | nvarchar(50) | 50 |  |  |
| 11 | FEQUITYSTRUCTURE | 公司股权构成 | nvarchar(50) | 50 |  |  |
| 12 | FISKINGDEER | 企业法人是金蝶离职员工 | char(1) | 1 |  |  |
| 13 | FWEBSITE | 企业网址 | nvarchar(255) | 255 |  |  |
| 14 | FLICENSE | 企业营业执照 | image | - |  |  |
| 15 | FCDPPOSTCODE | 邮政编码 | nvarchar(50) | 50 |  |  |
| 16 | FCDPFAX | 传真号码 | nvarchar(50) | 50 |  |  |
| 17 | FHASHISTORY | 企业与金蝶有合作历史 | char(1) | 1 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CDP_COMPANY.FEntryId` ← `T_CDP_COMPANY_L.FEntryId` （Reference_4）

### 7. `T_CDP_Document` — 平台资料

- 字段 **6** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDocumentID | 内码 | int | - | ✓ | 被引用→T_CDP_Document_L.FDocumentID |
| 2 | FType | 资料类型 | nvarchar(50) | 50 |  |  |
| 3 | FContent | 内容 | nvarchar(Max) | - |  |  |
| 4 | FPublisherID | 发布人 | int | - |  |  |
| 5 | FPublishTime | 发布日期 | datetime | - |  |  |
| 6 | FInfoStatus | 信息状态 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CDP_Document.FDocumentID` ← `T_CDP_Document_L.FDocumentID` （Reference_2）

### 8. `T_CDP_DynamicNews` — 平台动态

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDynamicID | 内码 | int | - | ✓ | 被引用→T_CDP_DynamicNews_L.FDynamicID |
| 2 | FDynamicType | 动态类型 | nvarchar(50) | 50 |  |  |
| 3 | FProductType | 产品类型 | nvarchar(50) | 50 |  |  |
| 4 | FContent | 内容 | nvarchar(Max) | - |  |  |
| 5 | FPublisherID | 发布人 | int | - |  |  |
| 6 | FPublishTime | 发布日期 | datetime | - |  |  |
| 7 | FInfoStatus | 信息状态 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CDP_DynamicNews.FDynamicID` ← `T_CDP_DynamicNews_L.FDynamicID` （Reference_1）

### 9. `T_CDP_MenuContent` — 菜单内容

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMenuContentID | 菜单内容内码 | nvarchar(50) | 50 | ✓ | 被引用→T_CDP_MenuContent_L.FMenuContentID |
| 2 | FNUMBER | 编码 | nvarchar(50) | 50 |  |  |
| 3 | FPARAM | 参数 | nvarchar(50) | 50 |  |  |
| 4 | FSEQ | 顺序 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CDP_MenuContent.FMenuContentID` ← `T_CDP_MenuContent_L.FMenuContentID` （Reference_6）

### 10. `T_CDP_MenuDetailContent` — 菜单明细内容

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailContentID | 明细内码 | nvarchar(50) | 50 | ✓ | 被引用→T_CDP_MenuDetailContent_L.FDetailContentID |
| 2 | FMenuContentID | 菜单内容内码 | nvarchar(50) | 50 |  |  |
| 3 | FNUMBER | 编码 | nvarchar(50) | 50 |  |  |
| 4 | FPARAM | 参数 | nvarchar(255) | 255 |  |  |
| 5 | FSEQ | 顺序 | int | - |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CDP_MenuDetailContent.FDetailContentID` ← `T_CDP_MenuDetailContent_L.FDetailContentID` （Reference_7）

### 11. `T_CDP_Notice` — 平台公告

- 字段 **5** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FNOTICEID | 内码 | int | - | ✓ | 被引用→T_CDP_NOTICE_L.FNOTICEID |
| 2 | FContent | 内容 | nvarchar(Max) | - |  |  |
| 3 | FPublisherID | 发布人 | int | - |  |  |
| 4 | FPublishTime | 发布日期 | datetime | - |  |  |
| 5 | FInfoStatus | 信息状态 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CDP_Notice.FNOTICEID` ← `T_CDP_NOTICE_L.FNOTICEID` （Reference_3）

### 12. `T_CDP_Practice` — 申请体验

- 字段 **30** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 申请内码 | int | - | ✓ | PK; 被引用→T_CDP_Practice_H.FID |
| 2 | FBILLNO | 申请单号 | nvarchar(50) | 50 |  |  |
| 3 | FAPPLICATIONID | 应用名称 | int | - |  |  |
| 4 | FAPPLYTIME | 申请日期 | datetime | - |  |  |
| 5 | FAPPLYREMARKS | 申请说明 | nvarchar(1000) | 1000 |  |  |
| 6 | FAPPLICANTID | 申请人 | int | - |  |  |
| 7 | FAPPLICANTNAME | 申请人姓名 | nvarchar(50) | 50 |  |  |
| 8 | FMOBILEH | 申请人手机 | nvarchar(50) | 50 |  |  |
| 9 | FEMAILH | 申请人邮箱 | nvarchar(50) | 50 |  |  |
| 10 | FAPPLYORGID | 所属企业 | nvarchar(50) | 50 |  |  |
| 11 | FORGNAME | 所属企业名称 | nvarchar(50) | 50 |  |  |
| 12 | FCPROVINCEH | 所属企业所在省份 | nvarchar(50) | 50 |  |  |
| 13 | FCCITYH | 所属企业所在城市 | nvarchar(50) | 50 |  |  |
| 14 | FCTYPEH | 所属企业类型 | nvarchar(50) | 50 |  |  |
| 15 | FINFOSTATUS | 信息状态 | nvarchar(50) | 50 |  |  |
| 16 | FSTATUS | 审批结果 | nvarchar(50) | 50 |  |  |
| 17 | FPRACTICESITE | 体验环境地址 | nvarchar(50) | 50 |  |  |
| 18 | FPRACTICEDB | 体验账套 | nvarchar(50) | 50 |  |  |
| 19 | FPRACTICEUSER | 体验账号 | nvarchar(50) | 50 |  |  |
| 20 | FPRACTICEPASSWORD | 密码 | nvarchar(50) | 50 |  |  |
| 21 | FREMOTEADDRESS | 远程连接地址 | nvarchar(50) | 50 |  |  |
| 22 | FREMOTEUSER | 远程连接账号 | nvarchar(50) | 50 |  |  |
| 23 | FREMOTEPASSWORD | 远程连接密码 | nvarchar(50) | 50 |  |  |
| 24 | FAPPROVEDATE | 审批日期 | datetime | - |  |  |
| 25 | FSTARTDATE | 体验开始日期 | datetime | - |  |  |
| 26 | FENDDATE | 体验结束日期 | datetime | - |  |  |
| 27 | FAPPROVEREMARKS | 审批意见 | nvarchar(1000) | 1000 |  |  |
| 28 | FAPPROVENOTE | 审批备注 | nvarchar(1000) | 1000 |  |  |
| 29 | FAPPROVEID | 审批人 | nvarchar(50) | 50 |  |  |
| 30 | FAPPROVENAME | 审批人姓名 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CDP_Practice.FID` ← `T_CDP_Practice_H.FID` （Reference_20）

### 13. `T_CDP_Qualification` — 个人资质

- 字段 **19** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 1 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 内码 | int | - | ✓ | 被引用→T_CDP_Qualification_L.FId |
| 2 | FApplicantId | 申请人内码 | int | - |  |  |
| 3 | FQUALIFICATIONTYPE | 认证类型 | nvarchar(50) | 50 |  |  |
| 4 | FProductTYPE | 产品类型 | nvarchar(50) | 50 |  |  |
| 5 | FMODULE | 领域 | nvarchar(50) | 50 |  |  |
| 6 | FCAPABILITY | 实施能力 | nvarchar(50) | 50 |  |  |
| 7 | FType | 资质类型 | nvarchar(50) | 50 |  |  |
| 8 | FApplyTime | 申请日期 | datetime | - |  |  |
| 9 | FApplyRemark | 申请说明 | nvarchar(255) | 255 |  |  |
| 10 | FStatus | 状态 | nvarchar(50) | 50 |  |  |
| 11 | FScore | 认证分数 | decimal(10,2) | 10 |  |  |
| 12 | FQualificationNo | 资质证书编号 | nvarchar(50) | 50 |  |  |
| 13 | FEffectiveTime | 生效日期 | datetime | - |  |  |
| 14 | FExpirationTime | 失效日期 | datetime | - |  |  |
| 15 | FApproverId | 审批人内码 | int | - |  |  |
| 16 | FApproveTime | 审批日期 | datetime | - |  |  |
| 17 | FApproveRemark | 审批说明 | nvarchar(255) | 255 |  |  |
| 18 | FAPPLYORGID | 申请企业 | int | - |  |  |
| 19 | FInfoStatus | 信息状态 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬆️ 被引用（作为父表）：
  - `T_CDP_Qualification.FId` ← `T_CDP_Qualification_L.FId` （Reference_8）

### 14. `T_CDP_HISTORYAUTHORIZE_I` — 企业授权范围-机构

- 字段 **3** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 内码 | int | - | ✓ |  |
| 2 | FID | 认证表内码 | int | - |  | PK; FK→T_CDP_HISTORYAUTHORIZE.FId |
| 3 | FInstitutionID | 机构内码 | int | - |  | FK→T_CDP_Institution.FID |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_HISTORYAUTHORIZE_I.FID` → `T_CDP_HISTORYAUTHORIZE.FId` （Reference_13）
  - `T_CDP_HISTORYAUTHORIZE_I.FInstitutionID` → `T_CDP_Institution.FID` （Reference_16）

### 15. `T_CDP_HISTORYAUTHORIZE_R` — 企业授权范围-区域

- 字段 **3** ｜ 相关表 2 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 2

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 内码 | int | - | ✓ |  |
| 2 | FID | 认证表内码 | int | - |  | PK; FK→T_CDP_HISTORYAUTHORIZE.FId |
| 3 | FRegionID | 区域代码 | int | - |  | FK→T_CDP_Region.FID |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_HISTORYAUTHORIZE_R.FID` → `T_CDP_HISTORYAUTHORIZE.FId` （Reference_12）
  - `T_CDP_HISTORYAUTHORIZE_R.FRegionID` → `T_CDP_Region.FID` （Reference_15）

### 16. `T_CDP_COMPANY_L` — 企业附表多语言

- 字段 **7** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FEntryId | 分录内码 | int | - |  | FK→T_CDP_COMPANY.FEntryId |
| 3 | FLocaleID | 地区内码 | int | - |  |  |
| 4 | FCertification | 企业资质 | nvarchar(50) | 50 |  |  |
| 5 | FLEGALPERSON | 企业法人 | nvarchar(50) | 50 |  |  |
| 6 | FCDPADDRESS | 企业地址 | nvarchar(255) | 255 |  |  |
| 7 | FREGISTERADDRESS | 企业注册地址 | nvarchar(255) | 255 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_COMPANY_L.FEntryId` → `T_CDP_COMPANY.FEntryId` （Reference_4）

### 17. `T_CDP_Document_L` — 平台资料多语言

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FDocumentID | 平台资料内码 | int | - |  | FK→T_CDP_Document.FDocumentID |
| 3 | FLocaleID | 地区内码 | int | - |  |  |
| 4 | FSUBJECT | 公告标题 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_Document_L.FDocumentID` → `T_CDP_Document.FDocumentID` （Reference_2）

### 18. `T_CDP_DynamicNews_L` — 平台动态多语言

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FDynamicID | 平台动态内码 | int | - |  | FK→T_CDP_DynamicNews.FDynamicID |
| 3 | FLocaleID | 地区内码 | int | - |  |  |
| 4 | FSUBJECT | 公告标题 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_DynamicNews_L.FDynamicID` → `T_CDP_DynamicNews.FDynamicID` （Reference_1）

### 19. `T_CDP_HISTORYAUTHORIZE_L` — 企业资质多语言

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FId | 资质内码 | int | - |  | FK→T_CDP_HISTORYAUTHORIZE.FId |
| 3 | FLocaleID | 地区内码 | int | - |  |  |
| 4 | FName | 名称 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_HISTORYAUTHORIZE_L.FId` → `T_CDP_HISTORYAUTHORIZE.FId` （Reference_9）

### 20. `T_CDP_HISTORYAUTHORIZE_M` — 企业认证-领域

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 产品表内码 | int | - |  | FK→T_CDP_HISTORYAUTHORIZE_P.FEntryID |
| 2 | FDetailID | 领域表内码 | int | - | ✓ |  |
| 3 | FMODULESELECTED | 是否选择该领域 | char(1) | 1 |  |  |
| 4 | FMODULE | 领域辅助资料内码 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_HISTORYAUTHORIZE_M.FEntryID` → `T_CDP_HISTORYAUTHORIZE_P.FEntryID` （Reference_14）

### 21. `T_CDP_Institution_L` — 机构-多语言

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 机构内码 | int | - |  | PK; FK→T_CDP_Institution.FID |
| 3 | FLocaleID | 多语言内码 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_Institution_L.FID` → `T_CDP_Institution.FID` （Reference_10）

### 22. `T_CDP_MenuContent_L` — 菜单内容多语言

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | nvarchar(50) | 50 | ✓ |  |
| 2 | FMenuContentID | 菜单内容内码 | nvarchar(50) | 50 |  | FK→T_CDP_MenuContent.FMenuContentID |
| 3 | FLocaleID | 地区内码 | int | - |  |  |
| 4 | FNAME | 名字 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_MenuContent_L.FMenuContentID` → `T_CDP_MenuContent.FMenuContentID` （Reference_6）

### 23. `T_CDP_MenuDetailContent_L` — 菜单明细内容多语言

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | nvarchar(50) | 50 | ✓ |  |
| 2 | FDetailContentID | 明细内码 | nvarchar(50) | 50 |  | FK→T_CDP_MenuDetailContent.FDetailContentID |
| 3 | FLocaleID | 地区内码 | int | - |  |  |
| 4 | FNAME | 名字 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_MenuDetailContent_L.FDetailContentID` → `T_CDP_MenuDetailContent.FDetailContentID` （Reference_7）

### 24. `T_CDP_NOTICE_L` — 平台公告多语言

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FNOTICEID | 平台公告内码 | int | - |  | FK→T_CDP_Notice.FNOTICEID |
| 3 | FLocaleID | 地区内码 | int | - |  |  |
| 4 | FSUBJECT | 公告标题 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_NOTICE_L.FNOTICEID` → `T_CDP_Notice.FNOTICEID` （Reference_3）

### 25. `T_CDP_Practice_H` — 申请体验-审批历史

- 字段 **17** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 申请内码 | int | - |  | PK; FK→T_CDP_Practice.FID |
| 2 | FEntryID | 内码 | int | - | ✓ |  |
| 3 | FSTATUSH | 审批结果 | nvarchar(50) | 50 |  |  |
| 4 | FAPPROVEREMARKSH | 审批意见 | nvarchar(1000) | 1000 |  |  |
| 5 | FAPPROVENOTEH | 审批备注 | nvarchar(1000) | 1000 |  |  |
| 6 | FAPPROVEDATEH | 审批日期 | datetime | - |  |  |
| 7 | FSTARTDATEH | 体验开始日期 | datetime | - |  |  |
| 8 | FENDDATEH | 体验结束日期 | datetime | - |  |  |
| 9 | FPRACTICESITEH | 体验环境地址 | nvarchar(50) | 50 |  |  |
| 10 | FPRACTICEDBH | 体验账套 | nvarchar(50) | 50 |  |  |
| 11 | FPRACTICEUSERH | 体验账号 | nvarchar(50) | 50 |  |  |
| 12 | FPRACTICEPASSWORDH | 密码 | nvarchar(50) | 50 |  |  |
| 13 | FREMOTEADDRESSH | 远程连接地址 | nvarchar(50) | 50 |  |  |
| 14 | FREMOTEUSERH | 远程连接账号 | nvarchar(50) | 50 |  |  |
| 15 | FREMOTEPASSWORDH | 远程连接密码 | nvarchar(50) | 50 |  |  |
| 16 | FAPPROVEIDH | 审批人 | nvarchar(50) | 50 |  |  |
| 17 | FAPPROVENAMEH | 审批人姓名 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_Practice_H.FID` → `T_CDP_Practice.FID` （Reference_20）

### 26. `T_CDP_PublishApp_H` — 应用发布-审批历史

- 字段 **10** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryID | 内码 | int | - | ✓ |  |
| 2 | FID | 应用发布内码 | int | - |  | PK; FK→T_CDP_PublishApp.FID |
| 3 | FSTATUSH | 审批结果 | nvarchar(50) | 50 |  |  |
| 4 | FAPPROVEREMARKSH | 审批意见 | nvarchar(255) | 255 |  |  |
| 5 | FAPPROVEDATEH | 审批时间 | datetime | - |  |  |
| 6 | FAPPROVENOTEH | 审批备注 | nvarchar(255) | 255 |  |  |
| 7 | FAPPROVEIDH | 审批人 | nvarchar(50) | 50 |  |  |
| 8 | FAPPROVENAMEH | 审批人姓名 | nvarchar(50) | 50 |  |  |
| 9 | FSTARTDATEH | 应用生效日期 | datetime | - |  |  |
| 10 | FENDDATEH | 应用失效日期 | datetime | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_PublishApp_H.FID` → `T_CDP_PublishApp.FID` （Reference_19）

### 27. `T_CDP_PublishApp_I` — 应用发布-行业

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 应用发布内码 | int | - |  | PK; FK→T_CDP_PublishApp.FID |
| 3 | FIndustry | 行业内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_PublishApp_I.FID` → `T_CDP_PublishApp.FID` （Reference_17）

### 28. `T_CDP_PublishApp_R` — 应用发布-领域

- 字段 **3** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 应用发布内码 | int | - |  | PK; FK→T_CDP_PublishApp.FID |
| 3 | FDomain | 领域内码 | int | - |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_PublishApp_R.FID` → `T_CDP_PublishApp.FID` （Reference_18）

### 29. `T_CDP_Qualification_L` — 个人资质多语言

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FId | 资质内码 | int | - |  | FK→T_CDP_Qualification.FId |
| 3 | FLocaleID | 地区内码 | int | - |  |  |
| 4 | FName | 名称 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_Qualification_L.FId` → `T_CDP_Qualification.FId` （Reference_8）

### 30. `T_CDP_Region_L` — 区域-多语言

- 字段 **4** ｜ 相关表 1 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 1

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FPKID | 内码 | int | - | ✓ |  |
| 2 | FID | 区域内码 | int | - |  | PK; FK→T_CDP_Region.FID |
| 3 | FLocaleID | 语言内码 | int | - |  |  |
| 4 | FNAME | 名称 | nvarchar(50) | 50 |  |  |

**关系：**
- ⬇️ 引用（作为子表）：
  - `T_CDP_Region_L.FID` → `T_CDP_Region.FID` （Reference_5）

### 31. `T_CDP_BuildLog` — 构建日志

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 主键ID | int | - | ✓ |  |
| 2 | FRemark | 构建描述 | nvarchar(255) | 255 |  |  |
| 3 | FStartTime | 构建发起时间 | datetime | - |  |  |
| 4 | FStatus | 构建状态 | int | - |  |  |
| 5 | FPackageName | 本次构建的包名称 | nvarchar(255) | 255 |  |  |
| 6 | FVersion | 本次构建的包版本 | nvarchar(50) | 50 |  |  |
| 7 | FBuildId | 构建编号 | nvarchar(50) | 50 |  |  |
| 8 | FProjectId | 项目内码 | int | - |  |  |
| 9 | FMessage | 日志信息 | ntext | - |  |  |

### 32. `T_CDP_BusinessObject` — 业务对象

- 字段 **9** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FProjectID | 项目内码 | int | - |  |  |
| 3 | FKey | key | nvarchar(50) | 50 |  |  |
| 4 | FName | 名称 | nvarchar(50) | 50 |  |  |
| 5 | FSubSystemKey | 子系统key | nvarchar(50) | 50 |  |  |
| 6 | FDescription | 描述 | nvarchar(255) | 255 |  |  |
| 7 | FModelType | 模式类型 | nvarchar(50) | 50 |  |  |
| 8 | FBaseObjectKey | 基对象key | nvarchar(50) | 50 |  |  |
| 9 | FDevTypeValue | 开发类型 | int | - |  |  |

### 33. `T_CDP_DEVPROJECT` — 项目开发

- 字段 **5** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FOrgId | 项目内码 | int | - | ✓ |  |
| 2 | FPackageName | 构建包名称 | nvarchar(50) | 50 |  |  |
| 3 | FVersionMajor | 构建包主版本 | int | - |  |  |
| 4 | FVersionMinor | 构建包子版本 | int | - |  |  |
| 5 | FVMId | 开发虚拟机Id | nvarchar(50) | 50 |  |  |

### 34. `T_CDP_HISTORYAPPLY` — 企业申请历史

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 内码 | int | - | ✓ |  |
| 2 | FApplicantId | 用户内码 | int | - |  |  |
| 3 | FApplyTime | 申请日期 | datetime | - |  |  |
| 4 | FCompany | 申请企业 | int | - |  |  |
| 5 | FApplyRemark | 申请说明 | nvarchar(255) | 255 |  |  |
| 6 | FApproverId | 审批人 | int | - |  |  |
| 7 | FApproveTime | 审批日期 | datetime | - |  |  |
| 8 | FApproveRemark | 审批说明 | nvarchar(255) | 255 |  |  |
| 9 | FStatus | 状态 | nvarchar(50) | 50 |  |  |
| 10 | FInfoStatus | 信息状态 | nvarchar(50) | 50 |  |  |

### 35. `T_CDP_HISTORYINVITE` — 企业邀请历史

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 内码 | int | - | ✓ |  |
| 2 | FApplicantId | 被邀请人内码 | int | - |  |  |
| 3 | FInviteTime | 邀请日期 | datetime | - |  |  |
| 4 | FCompany | 邀请企业 | int | - |  |  |
| 5 | FInviteRemark | 邀请说明 | nvarchar(255) | 255 |  |  |
| 6 | FInviterID | 邀请人 | int | - |  |  |
| 7 | FApproveTime | 接受日期 | datetime | - |  |  |
| 8 | FApproveRemark | 接受说明 | nvarchar(255) | 255 |  |  |
| 9 | FStatus | 状态 | nvarchar(50) | 50 |  |  |
| 10 | FInfoStatus | 信息状态 | nvarchar(50) | 50 |  |  |

### 36. `T_CDP_HistoryCompany` — 企业服务历史

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FHistoryid | 内码 | int | - | ✓ |  |
| 2 | FUserId | 用户内码 | int | - |  |  |
| 3 | ForgId | 企业内码 | int | - |  |  |
| 4 | Role | 角色 | nvarchar(255) | 255 |  |  |
| 5 | FStartTime | 服务开始时间 | datetime | - |  |  |
| 6 | FEndTime | 服务结束时间 | datetime | - |  |  |
| 7 | FID | 其他表内码 | int | - |  | PK |

### 37. `T_CDP_HistoryInptData` — 导入数据

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FUSERFILE | 用户文件 | nvarchar(50) | 50 |  |  |
| 3 | FCOMPANYFILE | 公司文件 | nvarchar(50) | 50 |  |  |
| 4 | FQUALIFICATIONFILE | 个人认证文件 | nvarchar(50) | 50 |  |  |
| 5 | FCERTIFICATIONFILE | 企业认证文件 | nvarchar(50) | 50 |  |  |
| 6 | FOUTPUTPATH | 输出目录 | nvarchar(50) | 50 |  |  |
| 7 | FMINNO | 产生的最小编码 | nvarchar(50) | 50 |  |  |
| 8 | FINPUTUSERID | 数据导入人 | int | - |  |  |
| 9 | FINPUTDATE | 导入日期 | datetime | - |  |  |
| 10 | FRESULT | 导入结果 | nvarchar(50) | 50 |  |  |

### 38. `T_CDP_MENU` — CDP菜单

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMENUID | 内码 | int | - | ✓ |  |
| 2 | FWorkspaceID | 工作桌面内码 | int | - |  |  |
| 3 | FMenuContentID | 菜单内码 | nvarchar(50) | 50 |  |  |
| 4 | FVISIBLE | 可见性 | nvarchar(50) | 50 |  |  |

### 39. `T_CDP_MENUDETAIL` — CDP菜单明细

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FMenuDetailID | 内码 | int | - | ✓ |  |
| 2 | FMENUID | 菜单内码 | int | - |  |  |
| 3 | FDetailContentID | 菜单明细内码 | nvarchar(50) | 50 |  |  |
| 4 | FVISIBLE | 可见性 | nvarchar(50) | 50 |  |  |

### 40. `T_CDP_MyProject` — 个人项目

- 字段 **8** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FId | 内码 | int | - | ✓ |  |
| 2 | FUserId | 用户内码 | int | - |  |  |
| 3 | FCompany | 企业名称 | nvarchar(255) | 255 |  |  |
| 4 | FProjectName | 项目名称 | nvarchar(255) | 255 |  |  |
| 5 | FRemark | 项目描述 | nvarchar(2000) | 2000 |  |  |
| 6 | FRole | 担当角色 | nvarchar(50) | 50 |  |  |
| 7 | FStartTime | 开始日期 | datetime | - |  |  |
| 8 | FEndTime | 结束日期 | datetime | - |  |  |

### 41. `T_CDP_ORGTYPEROLE` — 组织类型角色表

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FORGTYPE | 组织类型 | nvarchar(50) | 50 |  |  |
| 3 | FROLE | 角色 | int | - |  |  |

### 42. `T_CDP_PROJECT` — 项目附表

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntryId | 内码 | int | - | ✓ |  |
| 2 | FOrgID | 项目内码 | int | - |  |  |
| 3 | FDescription | 项目描述 | nvarchar(2000) | 2000 |  |  |
| 4 | FSTARTDATE | 计划开始日期 | datetime | - |  |  |
| 5 | FENDDATE | 计划结束日期 | datetime | - |  |  |
| 6 | FSTATUS | 项目状态 | int | - |  |  |
| 7 | FCLOSEDATE | 结束日期 | datetime | - |  |  |

### 43. `T_CDP_Resource` — 资源

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FProjectID | 项目内码 | int | - |  |  |
| 3 | FName | 资源名称 | nvarchar(255) | 255 |  |  |
| 4 | FRESOURCETYPE | 资源类型 | nvarchar(50) | 50 |  |  |

### 44. `T_CDP_USERROLE` — 项目用户角色

- 字段 **3** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FDetailID | 内码 | int | - | ✓ |  |
| 2 | FENTITYID | 角色内码 | int | - |  |  |
| 3 | FUSERID | 用户内码 | int | - |  |  |

### 45. `T_CDP_USERS` — 用户附表

- 字段 **11** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEntityID | 内码 | int | - | ✓ |  |
| 2 | FUserId | 用户内码 | int | - |  |  |
| 3 | FSex | 性别 | smallint | - |  |  |
| 4 | FSFZ | 身份证 | nvarchar(50) | 50 |  |  |
| 5 | FMobile | 手机 | nvarchar(50) | 50 |  |  |
| 6 | FMail | 邮箱 | nvarchar(255) | 255 |  |  |
| 7 | FPhone | 办公电话 | nvarchar(50) | 50 |  |  |
| 8 | FStartWorkTime | 参加工作时间 | datetime | - |  |  |
| 9 | FEducation | 最高学历 | nvarchar(50) | 50 |  |  |
| 10 | FQQ | QQ | nvarchar(50) | 50 |  |  |
| 11 | FExperience | 工作经验 | nvarchar(2000) | 2000 |  |  |

### 46. `T_CDP_VMControl` — 企业虚机数量控制

- 字段 **4** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FID | 内码 | int | - | ✓ | PK |
| 2 | FRank | 企业等级 | nvarchar(50) | 50 |  |  |
| 3 | FDevProjectNumber | 开发项目数量 | int | - |  |  |
| 4 | FTestVmNumber | 测试虚机数量 | int | - |  |  |

### 47. `T_CDP_Workspace` — 工作桌面

- 字段 **7** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FWorkspaceID | 内码 | int | - | ✓ |  |
| 2 | FORGID | 组织编码 | int | - |  |  |
| 3 | FROLE | 角色 | int | - |  |  |
| 4 | FType | 认证类型 | nvarchar(50) | 50 |  |  |
| 5 | FWorkspace | 工作桌面 | int | - |  |  |
| 6 | Fdescription | 描述 | nvarchar(50) | 50 |  |  |
| 7 | FMethod | 方法 | nvarchar(50) | 50 |  |  |

### 48. `t_CDP_Environment` — 项目体验环境

- 字段 **10** ｜ 相关表 0 ｜ ⬆️被引用(作为父表) 0 ｜ ⬇️引用(作为子表) 0

| # | 字段编码 | 中文名 | 类型 | 长度 | 必填 | 键/关联 |
|---:|---|---|---|---|---|---|
| 1 | FEnvironmentID | 内码 | int | - | ✓ |  |
| 2 | FPROJECTID | 项目内码 | int | - |  |  |
| 3 | FBUILDERNUMBER | 环境使用的包 | nvarchar(255) | 255 |  |  |
| 4 | FENVCREATORID | 环境者内码 | int | - |  |  |
| 5 | FENVCREATEDATE | 环境创建时间 | datetime | - |  |  |
| 6 | FENVCLOSEDATE | 环境关闭时间 | datetime | - |  |  |
| 7 | FSTATUS | 环境状态 | int | - |  |  |
| 8 | FDescription | 测试体验环境描述 | nvarchar(255) | 255 |  |  |
| 9 | FVMID | 虚机内码 | nvarchar(50) | 50 |  |  |
| 10 | FPkgID | 构建包内码 | nvarchar(50) | 50 |  |  |

## 三、本模块外键清单

| 约束名 | 父表 | 父列 | 子表 | 子列 |
|---|---|---|---|---|
| Reference_1 | `T_CDP_DynamicNews` | FDynamicID | `T_CDP_DynamicNews_L` | FDynamicID |
| Reference_2 | `T_CDP_Document` | FDocumentID | `T_CDP_Document_L` | FDocumentID |
| Reference_3 | `T_CDP_Notice` | FNOTICEID | `T_CDP_NOTICE_L` | FNOTICEID |
| Reference_8 | `T_CDP_Qualification` | FId | `T_CDP_Qualification_L` | FId |
| Reference_6 | `T_CDP_MenuContent` | FMenuContentID | `T_CDP_MenuContent_L` | FMenuContentID |
| Reference_7 | `T_CDP_MenuDetailContent` | FDetailContentID | `T_CDP_MenuDetailContent_L` | FDetailContentID |
| Reference_4 | `T_CDP_COMPANY` | FEntryId | `T_CDP_COMPANY_L` | FEntryId |
| Reference_10 | `T_CDP_Institution` | FID | `T_CDP_Institution_L` | FID |
| Reference_5 | `T_CDP_Region` | FID | `T_CDP_Region_L` | FID |
| Reference_11 | `T_CDP_HISTORYAUTHORIZE` | FId | `T_CDP_HISTORYAUTHORIZE_P` | FID |
| Reference_12 | `T_CDP_HISTORYAUTHORIZE` | FId | `T_CDP_HISTORYAUTHORIZE_R` | FID |
| Reference_13 | `T_CDP_HISTORYAUTHORIZE` | FId | `T_CDP_HISTORYAUTHORIZE_I` | FID |
| Reference_14 | `T_CDP_HISTORYAUTHORIZE_P` | FEntryID | `T_CDP_HISTORYAUTHORIZE_M` | FEntryID |
| Reference_15 | `T_CDP_Region` | FID | `T_CDP_HISTORYAUTHORIZE_R` | FRegionID |
| Reference_16 | `T_CDP_Institution` | FID | `T_CDP_HISTORYAUTHORIZE_I` | FInstitutionID |
| Reference_9 | `T_CDP_HISTORYAUTHORIZE` | FId | `T_CDP_HISTORYAUTHORIZE_L` | FId |
| Reference_20 | `T_CDP_Practice` | FID | `T_CDP_Practice_H` | FID |
| Reference_17 | `T_CDP_PublishApp` | FID | `T_CDP_PublishApp_I` | FID |
| Reference_18 | `T_CDP_PublishApp` | FID | `T_CDP_PublishApp_R` | FID |
| Reference_19 | `T_CDP_PublishApp` | FID | `T_CDP_PublishApp_H` | FID |
