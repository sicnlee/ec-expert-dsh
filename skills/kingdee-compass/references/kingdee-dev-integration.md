# 金蝶云星空《开发学习资料包》知识提炼

> **包内运行时资料（kingdee-compass / F 域）**：本文件为金蝶云星空域参考契约，由 `yecai-kingdee-representative` 承接；文中凭据与账号均已脱敏，禁止写入任何真实账号 / 密码 / 密钥。

> 资料来源：`<资料目录>/云星空开发学习资料/`（7 份：6 PDF + 1 PPT，约 10MB）
> 提炼日期：2026-12-15。用途：金蝶云星空（K3Cloud）专家团 **开发集成层** 资料。
> 三层资料定位：本册＝开发集成层（怎么开发与对接）｜`财务模块实操手册-知识提炼.md`＝业务知识层（业务怎么走账）｜两个代码工程 docs＝代码实现层（易仓侧代码怎么实现）。

## 0. 资料清单与定位

| # | 文件 | 规模 | 核心价值 |
|---|---|---|---|
| 01 | BOS开发资料汇总.pdf | 220KB/9页 | BOS 平台 14 天学习地图 + 11 场中级课索引（链接清单） |
| 02 | 插件开发培训.ppt | 2.1MB/64页 | K/3 Cloud 分层架构 + 插件分类概览 + 代码示例 |
| 03 | 动态表单插件示例代码.pdf | 654KB/1656行 | 动态表单插件全部事件（生命周期）与案例 |
| 04 | 单据转换插件示例代码.pdf | 860KB/2931行 | 下推/选单转换插件全部事件与案例（**易仓推单最相关**） |
| 05 | WebAPI接口说明书V5.0.pdf | 1.8MB/36页 | WebAPI 20+ 接口的权威定义（**对接契约**） |
| 06 | BOS中级课系统集成.pdf | 3.4MB/54页 | 系统集成接口速查 + 常见问题 + 最佳实践 |
| 08 | 插件开发百问百答.pdf | 1.4MB/2007行 | 8 类插件创建启用 + Web/App 层调用操作服务 + 排障 |

> ⚠️ 05 标题在文本提取时显示为乱码（`!"#$% WebAPI...`），是原 PDF 字体编码问题，**正文接口定义完整正常**。图片（架构图/流程图/截图）共 200+ 张未逐张核对，文字结论已覆盖。

---

## 1. BOS 平台与插件体系（02/01）

### K/3 Cloud 分层架构（PPT P5）
展示层（移动/WPF/Silverlight Web/Office 客户端）→ 服务层（动态表单控制服务、业务服务、Web 服务器、UI 生成服务）→ 内核层（动态表单控制器/视图模型/数据模型、表单动态生成引擎、编程接口）→ **扩展逻辑层**（业务插件、缺省值计算函数、表单操作/逻辑服务、校验规则、表单生成插件、服务端插件）→ 数据库（元数据 + 业务数据）。
要点：插件位于**扩展逻辑层**，通过客户端公共编程模型 + 客户端插件 + 第三方设备集成接口对接。

### 插件分类（PPT P9-11 / 08 §1.1）
- 四大类：**表单插件、列表插件、服务插件**（配置入口：操作列表→编辑操作）、**表单构建插件**。
- 百问百答细化为 8 类创建方式：动态表单 / 单据编辑 / 基础资料编辑 / 列表 / 操作 / 账表取数 / 单据转换 / 反写插件。
- 动态表单插件是单据、基础资料、列表、过滤界面插件的**基类**；公共属性 `Context`（语言/用户/组织/数据库类型/连接信息）、`Model`（IDynamicFormModel）、`View`（IDynamicFormView）。

### 动态表单插件加载生命周期（03，按触发顺序）
`PreOpenForm`（打开前，可取消展示/设表单参数）→ `OnInitializeService`（初始化 View/Model 前，取服务对象）→ `OnSetBusinessInfo` / `OnSetLayoutInfo`（渲染前改元数据、动态增删字段/列/控件）→ `OnCreateDataBinder`（自定义数据绑定器）→ `OnInitialize`（Model 仍空、View 已初始化）→ `OnBillInitialize`（单据模型专用初始化）→ `CreateNewData`（自定义数据包，接管平台默认值）→ `BeforeCreateNewEntryRow` / `AfterCreateNewEntryRow`（分录行创建前后）→ `AfterCreateNewData` / `AfterCreateModelData`（字段默认值）→ `OnLoad` → `BeforeBindData` / `AfterBindData`（绑定前后，设可见性/可用性/颜色）。

其他高频事件：`ToolBarItemClick`/`BarItemClick`/`ButtonClick`（菜单/按钮点击，Before/After 区别是是否进入业务逻辑）、`EntryBarItemClick`（分录菜单）、`AfterDeleteRow`、`BeforeF7Select`（F8/模糊查询选基础资料前**加过滤条件**）、`BeforeUpdateValue`（值更新前检查合法性）、`DataChanged`（值更新后级联改其他字段）、`EntityRowClick`/`EntityRowDoubleClick`、`TabItemSelectedChange`、`CustomEvents`（客户端插件↔服务端插件通信）、`BeforeClosed`。

### 单据转换插件事件链（04，下推/选单场景 ★易仓推单最相关）
下推主线：`OnInitVariable`（元数据就绪、处理前）→ `OnQueryBuilderParemeter`（取源单字段与表信息）→ `OnInSelectedRow`（构建 IN 语句）→ `OnParseFilter`（解析过滤策略）→ `OnBeforeGetSourceData` / `OnGetSourceData`（查源单前/后）→ `OnBeforeGroupBy`（分组前）→ `OnCreateTarget`（建目标实体后）→ `OnBeforeFieldMapping` / `OnFieldMapping` / `OnAfterFieldMapping`（字段映射前/中/后）→ `OnCreateLink` / `OnAfterCreateLink`（建上下游对应关系前/后）→ `OnGetConvertBusinessService`（执行表单服务前）→ `AfterConvert`（转换完成取结果前）。
选单额外：`OnParseFilterOptions`、`OnGetDrawSourceData`、`OnCreateDrawTarget`、`OnShowConvertOpForm`（点下推/选单弹路线窗前）、`OnGetConvertRule`。
典型案例：收货单下推退货单追加「可退数量>0」（OnInSelectedRow）、采购订单入库追加「收料组织非空」（OnParseFilter）、BOM 展开按供应组织强制分单（OnBeforeGroupBy）、采购订单变更按选项定价格来源（OnFieldMapping）。

### 插件排障与字段概念（08）
**插件不起作用四步查**：① dll 输出到 `website\bin` → ② 插件类注册到表单并保存（注册时找 website\bin 下组件）→ ③ **重启 IIS**（新组件才生效）→ ④ 附加 `w3wp.exe` 调试，不能命中说明组件与代码不匹配需重编译重启。
**三个字段概念**：`FieldName`＝数据库物理字段名（**仅 SQL 用**）；`PropertyName`＝ORM 属性名（`DynamicObject["xxx"]` 直接读值用）；`Key`＝字段标识（模型内唯一，其余运行时方法如 `View.Model.SetValue("YYY",100)` 都用 Key）。
其他：调单据操作服务区分 **Web 层 / App 服务层**两套写法；给字段赋值后不触发「值更新服务」是常见坑；插件启用前需理解 `BeforeSetItemValueByNumber` 重写（过滤/审核状态 `IsShowApproved`/`IsShowUsed`）。

---

## 2. WebAPI 接口体系（05 + 06）★对接契约核心

### 2.1 技术架构与协议
- HTTP + JSON（RESTful），.NET Framework 4.0 / C#；三个组件：`Kingdee.BOS.WebApi.FormService.dll`（接口实现，应用层）、`ServicesStub.dll`（接口定义/扩展/登录，应用层）、`Client.dll`（客户端封装，C# 调用需拷贝到客户端，非 C# 不用）。
- **服务地址格式**：`http://ServerIp/K3Cloud/Kingdee.BOS.WebApi.ServicesStub.<服务>.<方法>.common.kdsvc`
- **请求外壳**（无 SDK 时，05 §登录示例）：POST，`Content-Type: application/json`，用 `CookieContainer` 保持会话；body = `{"format":1,"useragent":"ApiClient","rid":<hash>,"parameters":<JSON数组字符串>,"timestamp":<now>,"v":"1.0"}`。响应若以 `response_error:` 开头表示错误。
- **自定义接口**：`http://ServerIp/K3Cloud/<命名空间>.<类名>.<方法>,<组件名>.common.kdsvc`，须继承 `AbstractWebApiBusinessService`。

### 2.2 服务地址速查（06 P10）
| 接口 | 方法名 |
|---|---|
| 登录 | `AuthService.ValidateUser` |
| 登出 | `AuthService.Logout` |
| 保存 / 批量保存 / 暂存 | `DynamicFormService.Save` / `BatchSave` / `Draft` |
| 提交 / 审核 / 反审核 | `DynamicFormService.Submit` / `Audit` / `UnAudit` |
| 查看 / 删除 / 下推 / 分配 | `DynamicFormService.View` / `Delete` / `Push` / `Allocate` |
| 单据查询 | `DynamicFormService.ExecuteBillQuery` |
| 弹性域保存 / 工作流审批 | `DynamicFormService.FlexSave` / `WorkflowAudit` |
| 通用操作 / 切换组织 | `DynamicFormService.ExecuteOperation` / `SwitchOrg` |

### 2.3 关键接口参数
**登录（ValidateUser）**：`acctID`（账套 Id，查 `select FDATACENTERID from T_BAS_DATACENTER`）+ `username` + `password` + `lcid`（中文 2052 / 英文 1033 / 繁体 3076，引用 SDK 辅助类时必填）。返回 `LoginResultType`：**1=成功、-5=登录警告（管理员可视为成功，代码常判断 `==1||==-5`）**、0=PWError、-1=Failure、-2/-3=密码验证不通过、-6/-7=云通行证/激活类。

**保存（Save）**：`formid`（必）+ `data{Model`（必，主键有值＝修改、无值＝新增）`, NeedUpDateFields, NeedReturnFields, IsDeleteEntry(默认true), IsVerifyBaseDataField(默认false), IsEntryBatchFill(默认true), ValidateFlag(默认true), NumberSearch(默认true), InterationFlags}`。批量保存多一个 `BatchCount`（服务端线程数，数据包数应大于该值才生效）。
返回 `Result.ResponseStatus{IsSuccess, ErrorCode, Errors[{FieldName,Message,DIndex}], SuccessEntitys[{Id,Number,DIndex}], SuccessMessages, MsgCode}` + `Id` + `Number` + `NeedReturnData`。

**提交/审核**：`formid` + `data{CreateOrgId, Numbers`（按编码，必）`或 Ids`（按内码，必）, SelectedPostId, NetworkCtrl(默认false)}`；审核另有 `InterationFlags`。

**单据查询（ExecuteBillQuery）**：`data{FormId, FieldKeys`（必，逗号分隔；单据体内码要加 `FEntryKey_FEntryId`）`, FilterString, OrderString, TopRowCount(0=不限), StartRow(0起), Limit(**≤2000**)}；返回 `FValue1..N` 二维数组。
特殊字段查法：辅助属性 `FAuxPropId.FF100001.FDataValue`、仓位 `FStockLocId.FF100001.FName`、核算维度 `FDetailID.FFlex4.FNumber`、枚举标题查 `FormId=BOS_EnumBill` + 元数据 EnumType 的 FID。

**通用操作（ExecuteOperation）**：`formid` + `opNumber`（操作编码，必）+ `data{Parameters, Numbers, Ids, Model}`——任意操作走此接口。
**工作流审批（WorkflowAudit）**：`UserId` + `ApprovalType`（1通过/2驳回/3终止）+ `Ids`/`Numbers` + `PostId`/`PostNumber`。
**切换组织（SwitchOrg）**：`OrgNumber`。

### 2.4 错误码（05 §6 / MsgCode）
`0` 默认｜`1` 上下文丢失（**需重新登录**）｜`2` 没有权限｜`3` 操作标识为空｜`4` 异常｜`5` 单据标识为空｜`6` 数据库操作失败｜`7` 许可错误｜`8` 参数错误｜`9` 指定字段/值不存在｜`10` 未找到对应数据｜`11` 配置错误。`MsgCode=1` 即会话丢失需重登，`=0` 其他。

### 2.5 常见问题与最佳实践（06 P26-49）
- **保存报「某基础资料必填」即便已赋值**，六大原因：① 该基础资料值根本不存在；② 组织隔离时**使用组织字段必须先于基础资料字段赋值**；③ 共享型按编码查到多条默认取第一条、业务组织校验不过→重写 `BeforeSetItemValueByNumber` 加过滤；④ 登录用户无该组织权限；⑤ 编码规则无审核操作、默认只查已审核非禁用→重写设 `IsShowApproved`/`IsShowUsed`；⑥ 用创建组织赋值（默认取上下文组织）易失权。
- **无 SDK 访问 HTTPS** 报「SSL/TLS 安全通道创建失败」→ 设 `ServicePointManager.SecurityProtocol` 含 `Tls12`（客户端 .NET ≥4.0）。
- **保存后提交审核**：分步调用并逐步判成功；**不要用 `IsAutoSubmitAndAudit`**（大事务与子事务冲突致事务终止异常）。
- **超时**：客户端 `request.Timeout=300000`（5分钟），服务端 web.config `<httpRuntime executionTimeout="300"/>`。
- **性能**：不要每次调接口都登录、不要在循环里调接口；80 万单据实测——无并行单客户 70s、单客户并行 20s、**多客户并行 12s**（依赖 CPU）；批量保存用 `BatchCount` 多线程但需按服务器调优。用 Postman 调试 + Fiddler 抓包定位。

---

## 3. 与已有资料 / 代码工程的对应关系（专家团价值定位）

| 本册概念 | 代码工程触点（已读） | 关系 |
|---|---|---|
| WebAPI 保存/审核/查询/下推/通用操作 | 老工程 `ec-fcs` 的 `KdOperateUtils`、`K3Service`、KD-SDK 封装；新工程 `ec-saas-fcs` 单一 `ec-fcs-kd-galaxy` SDK | 本册＝**金蝶侧接口权威契约**；代码＝**易仓侧调用实现**，接口↔调用方 |
| 审核是唯一开关、保存→提交→审核分步 | `ReceiptFactory` + 11 handlers 推单链路、`syncK3BillStatus` 状态回写 | 解释代码里为何推单后要审核、状态回查 |
| 单据转换（下推/选单）插件、字段映射、拆单 | `BillTypeMappingEnum` 15 条单据映射+MQ 路由、`addKingdeeXxxInfo` 字段组装 | 金蝶侧转换规则 ↔ 易仓侧推单字段组装 |
| 基础资料必填项六因、组织隔离赋值顺序 | 授权 `FcsAuthorization`、基础资料同步 8 类 dispatcher | 排「推单报必填项」类问题的知识依据 |
| 元数据查询/单据查询 Limit≤2000 | 库存明细账查预汇总表 `fcs_ads_*_daily_summary` | 理解为何走预汇总而非逐单实时查 |
| BOS 版本 V7.5/8.2、账套 acctID | `FinanceVersion`: `jdy`=云星辰 / `k3cloud`=云星空 | 铁律：本册全部是 **K3Cloud**，不可套用到金蝶云星辰（JDY） |

---

## 4. 学习状态

- [x] 7 份资料全部学习：6 PDF（正文/事件/接口/排障）+ 1 PPT（64 页架构与分类）
- [x] 与财务业务层、两个代码工程建立对应关系
- [ ] 200+ 张图（架构图/流程图/界面截图）未逐张核对——文字结论已覆盖；需引用原图时用 `当前环境可用的 PDF 渲染工具（如 pdftoppm）` 渲染对应页
- [ ] 08 百问百答中 Web 层/App 层各操作的具体代码模板未逐行抄录（已在骨架层掌握两套写法差异，用时有原文可查）
- [ ] 专家团仍未创建——本轮按用户要求「学习资料、后面集成时用」，未动任何专家包

> 原文位置：6 份 PDF 的提取 md 在 `<临时目录>/k3cloud-dev/`（临时目录，重启可清理）；原始资料在 `<资料目录>/云星空开发学习资料/`。PDF 内页码见各节标注。
