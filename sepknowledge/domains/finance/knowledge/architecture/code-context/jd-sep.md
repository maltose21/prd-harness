# jd-sep 代码知识索引

> 基于 codegraph 索引（5637文件，132123节点，770路由）+ 目录结构分析。最后更新：2026-12-08（master/release 基线 `0fc07665df02`）
> 本地路径：`~/jd-repos/jd-sep`（codegraph 已索引，可实时查询）

## 系统概述

jd-sep 是积分商城**老架构**全功能系统。采用传统分层架构（web → service → dao），通过多个 web 模块对外提供服务（JSF/SOA/MQ/Web/Shop/Worker）。系统功能覆盖完整的积分商城业务：商品管理、活动配置、兑换交易、库存管理、积分账户、商铺运营、物流履约、支付结算、数据统计等。包含 PaaS 扩展层支持多租户 SaaS 化。

## 技术栈

| 维度 | 技术选型 |
|------|---------|
| 语言 | Java (5162 文件) + JavaScript (62 文件) |
| 框架 | Spring MVC |
| RPC | JSF (京东服务框架) |
| 消息 | MQ |
| 存储 | 分库分表 + Redis |
| 搜索 | Elasticsearch |
| 任务调度 | XXL-Job |
| PaaS | 自研扩展点机制(paas-core/paas-ext) |
| 路由 | 770 个 HTTP 路由 |

## 工程结构（22 子模块）

### 核心业务层

| 模块 | 职责 |
|------|------|
| jd-sep-api | 对外 API 接口定义（JSF 接口 + DTO） |
| jd-sep-shop-api | 商铺端 API 接口定义 |
| jd-sep-domain | 领域模型（PO/BO/DTO/枚举） |
| jd-sep-manager | 业务管理层（Manager 门面，105 生产类：ExchangeManager/BusinessManager/CategoryManager 等；依赖链 web→service→manager→dao/es，聚合 dao/es 供 service 与部分 web 控制器调用） |
| jd-sep-service | 业务逻辑层（60+ 业务包） |
| jd-sep-dao | 数据访问层 |
| jd-sep-es | Elasticsearch 服务 |
| jd-sep-log | 日志服务 |
| jd-sep-util | 工具类 |

### Web 接入层

| 模块 | 职责 |
|------|------|
| jd-sep-web-jsf | JSF RPC 服务端（对内系统调用） |
| jd-sep-web-jsf-api | JSF API 定义 |
| jd-sep-web-soa | SOA 网关层（对外 API） |
| jd-sep-web-mq | MQ 消息消费者 |
| jd-sep-web-man | 运营管理后台 |
| jd-sep-web-shop | 商铺管理后台 |
| jd-sep-web-worker | 定时任务工作节点 |
| jd-sep-web-client | 前端客户端 |

### PaaS 扩展层

| 模块 | 职责 |
|------|------|
| jd-sep-paas-core | PaaS 核心框架（扩展点定义、基础设施接口） |
| jd-sep-paas-ext | PaaS 扩展实现（具体业务扩展点） |
| jd-sep-paas-horz | PaaS 水平扩展 |
| jd-sep-paas-midware | PaaS 中间件集成 |
| jd-sep-paas-vert | PaaS 垂直扩展 |

## 业务模块划分（基于 service 层 60+ 包）

### 核心交易模块

| 包名 | 业务域 | 说明 |
|------|--------|------|
| exchange | 兑换交易 | 兑换下单、取消、状态管理 |
| order | 订单管理 | ERP 订单处理 |
| pay | 支付 | 支付流程、回调处理 |
| delivery | 履约配送 | 物流发货 |
| logisticsRecord | 物流记录 | 物流轨迹 |

### 商品与库存模块

| 包名 | 业务域 | 说明 |
|------|--------|------|
| ware | 商品管理 | 商品上架/下架/编辑 |
| activity | 活动管理 | 活动创建/配置/状态 |
| activityRule | 活动规则 | 兑换规则配置 |
| category | 商品分类 | 分类树管理 |
| coupon | 优惠券 | 优惠券发放/核销 |

### 商铺端 API（jd-sep-web-shop / jd-sep-shop-api）

| 路径 | 说明 | 新增时间 |
|------|------|---------|
| `POST /api/activity/ware/inventory/returnSurplus` | 归还活动商品盈余库存（下架状态 + 仅支持 CUSTOM/COUPON/SKU + 无分片） | release 2026-06-12 |

### 积分与账户模块

| 包名 | 业务域 | 说明 |
|------|--------|------|
| score | 积分 | 积分扣减/回滚 |
| scoreChannel | 积分渠道 | 积分来源渠道管理 |
| scoreChannelHttp | HTTP积分渠道 | HTTP 方式积分对接 |
| scoreChannelJsf | JSF积分渠道 | JSF 方式积分对接 |
| businessAccount | 商户账户 | 商户积分账户管理 |
| standingbook | 台账 | 积分台账 |
| counter | 计数器 | 兑换次数限制 |

### 商铺与运营模块

| 包名 | 业务域 | 说明 |
|------|--------|------|
| business | 商户管理 | 商户入驻/信息管理 |
| businessGroup | 商户分组 | 商户分组管理 |
| businessTemplate | 商铺模板 | 店铺装修模板 |
| vender | 供应商 | 供应商管理 |
| venderSupplierWhite | 供应商白名单 | 供应商准入控制 |
| customer | 客户 | 用户信息管理 |

### 用户与权限模块

| 包名 | 业务域 | 说明 |
|------|--------|------|
| user | 用户 | 用户管理 |
| userCenter | 用户中心 | 会员中心 |
| permission | 权限 | 后台权限控制 |
| exchangUserScope | 兑换人群 | 人群圈选/白名单 |

### 平台与配置模块

| 包名 | 业务域 | 说明 |
|------|--------|------|
| config | 配置 | 系统配置管理 |
| configProvider | 配置提供 | 配置分发 |
| tenantConfig | 租户配置 | 多租户配置 |
| saas | SaaS | SaaS 平台能力 |
| system | 系统 | 系统管理 |

### 基础设施模块

| 包名 | 业务域 | 说明 |
|------|--------|------|
| cache | 缓存 | Redis 缓存管理 |
| redis | Redis | Redis 操作封装 |
| mq | 消息队列 | MQ 生产者/消费者 |
| task | 任务 | 异步任务 |
| xxlJob | 定时任务 | XXL-Job 调度 |
| event | 事件 | 领域事件 |
| monitor | 监控 | 业务监控 |
| dw | 数据仓库 | 数据同步到 DW |
| fileupload | 文件上传 | 文件/图片上传 |

### 其他模块

| 包名 | 业务域 | 说明 |
|------|--------|------|
| area | 区域 | 地区管理 |
| address | 地址 | 收货地址 |
| article | 文章 | 内容管理 |
| aces | ACES | ACES 对接 |
| third | 第三方 | 第三方系统对接(VOP/优惠券/权益等) |
| back | 退货退款 | 售后退货 |
| rebateInformation | 返利信息 | 返利管理 |
| dashboard | 数据看板 | 统计报表 |
| followchannel | 关注渠道 | 渠道关注管理 |
| stat | 统计 | 数据统计 |
| operate | 运营操作 | 运营工具 |
| key | 密钥 | 密钥管理 |
| activityWareQualificationInfo | 活动商品资质 | 商品资质信息 |
| businessrightsrelation | 商户权益关系 | 商户与权益的关联 |

## 对外 API 层

### jd-sep-web-soa（SOA 网关）
- Handler 模式：每个业务操作对应一个 Handler
- 包含 portal（门户）、shop（商铺）等子路由
- 770 个 HTTP 路由端点

### jd-sep-web-jsf（JSF RPC）
- 对内系统调用接口
- 供 fin-point-mall 等系统调用

### jd-sep-web-mq（MQ 消费）
- 订单状态变更消息
- 库存变更消息
- 数据同步消息

## 关键枚举 / 错误码

| 枚举类 | 位置 | 说明 |
|--------|------|------|
| `SepFacadeResponseEnum` | `jd-sep-web-client/.../client/domain/enums/SepFacadeResponseEnum.java` | API 返回错误码（数字 code 体系，约100条）。含内嵌 `SepSoaResponseEnum`（SOA→Facade code 映射）。全量清单见 → `domains/finance/knowledge/error-codes.md` 第二部分 |
| `ShopResponseEnum` | `jd-sep-shop-api/.../api/shop/enums/ShopResponseEnum.java` | 商铺端错误码（数字 code），仅在 jd-sep Shop 接口（`/api/`）返回，与 SepFacadeResponseEnum 独立。如 6049/6050/6051（活动商品库存归还）。见 → `domains/finance/knowledge/error-codes.md` 第三部分 |

> ⚠️ 老架构错误码是**数字 code**（7001/3001/9999），与 fin-point-mall 的 `P-xxx` 体系完全独立，引用须标明系统。

## 与 fin-point-mall 的交互点

| 交互类型 | jd-sep 侧 | 说明 |
|----------|-----------|------|
| JSF 接口 | jd-sep-web-jsf | fin-point-mall 调用 jd-sep 的商品/库存/活动接口 |
| 数据同步 | MQ 生产者 | jd-sep 发送数据变更消息给 fin-point-mall |
| 共享 DB | 部分表共享 | 可能存在共享数据库表 |
| 共享枚举 | domain/enums | fin-point-mall 的 infra/sep/enums 复制自 jd-sep |
| **反向 JSF 消费** 🏗️ | jd-sep-web-soa（+ web-man） | **老架构 jd-sep 开始消费新架构 fin-point-mall 的兑换单命令/查询接口**（ExchangeOrderCommandApi、ExchangeOrderQueryApi client/shop）。真实使用方：web-soa 12 个类（CancelExchangeHandler/ExchangeWareHandler/QueryExchangeDetailHandler/QueryPayUrlHandler 等 handler，提交/取消转发 + 反向查询）+ web-man 1 个类（ExchangeOrderLogApiController 兑换单日志查询）。注：web-mq 的 spring-config-jsf.xml 里有 3 个同名 consumer bean 声明，但**零 Java 使用、web-soa 也不依赖它们（web-soa 自带整套 consumer 声明），是冗余 XML**。这是新老架构跨系统协作的新方向 |

> 🏗️ 架构信号：在此 release 之前，跨系统调用方向是 fin-point-mall → jd-sep（新调老取主数据）。本次新增了 jd-sep → fin-point-mall（老调新取兑换单数据）的反向消费，说明部分兑换单数据权威源正在向新架构迁移。涉及跨仓调用关系记录见 → `domains/finance/knowledge/architecture/cross-calls.md`

### release 2026-06 其他业务变动（jd-sep）

| 变动 | 说明 |
|------|------|
| 促销「启动」状态打通 | 促销审批状态枚举新增「启动」(17→内部促销状态1生效)；促销审批 MQ 消费过滤逻辑改写——从「只处理审核通过(3)/不通过(4)」改为「凡枚举可识别的 operateType 都处理」，等效放行「启动」消息 |
| 兑换单游标分页 | 兑换单查询新增 minId/maxId 游标分页（id 区间 + 升序 + limit），后台导出改用此底座避免深分页；下载翻页遇失败/空页即中断，防导出残缺 |
| 伊藤业务组特殊路由 | 活动商品更新时，伊藤业务组用入参业务类型定位活动（其他用上下文业务类型），且跳过成本分摊录入链路 |
| 商品库存全量回写 | 商品表(se_ware)、优惠券商品、自定义商品 DAO 各新增 updateAllStock（整体覆盖 pre_stock/stock/already_exchange_qty/activity_already_exchange_qty 四字段），支撑库存归还落库；活动表新增「更新已兑换数量」方法 |
| JSF 限流空值兜底 | 租户配置查询、当前订单查询在依赖服务因 JSF 限流返回空时，统一抛「此时排队兑换的人太多~」提示，避免空指针 |
| 新增 JSF 消费方 | 除上述 fin-point-mall 兑换单接口外，还新增：汽车用户车型查询(按pin)、限购策略元数据服务、人群包校验服务 |


### release 2026-07~10 增量（2ac90a1d→4841d4baa1，2026-11-03 同步）

> 254 提交增量（含 merge），多 agent 切片提取 + 对抗核验（110+ 事实全 CONFIRMED）。以下均为代码可验证事实，行号以 origin/release 4841d4baa1 当前态为准。

#### 定时追加库存任务批量化（feature_20260920_batchstock，PRD-2026-005 落地）

能力面从单条版 3 接口扩展为「单条 + 批量」双轨 **7 接口**（均在 web-shop ActivityWareController `/api/activity/ware` 前缀下）[from:代码 ActivityWareController.java:277-329]：

| 接口 | 说明 |
|------|------|
| `POST /inventory/job/batchAddJob` | 批量创建：一套规则（多商品×日期范围×每日时刻×每商品每日追加量）展开成 N 条定时任务。上限：商品 100 个、日期范围 30 自然日、每天 2 个时刻（HH:mm 且不可重复）、追加量 1~99999999。幂等键 uuId（缓存 60s incrByEx>1 拒绝）。五层前置校验全过才落库：活动存在且状态正常→活动商品存在/归属该活动/入参 wareId 与库中一致→整批补充时间窗落在各活动可兑时间内→起始日期不早于当天→最早补充时刻不早于当前。落库按 10 条/片分片，失败粒度=片；创建时点已过的任务剔除记失败明细 [from:代码 ActivityWareInventoryJobBatchAddHandler.java:75-100,341-436,441-458] |
| `POST /inventory/job/batchCancel` | 批量撤销：仅按任务 id 列表（不限条数），只撤状态=待执行的任务（软删 yn=0），已执行的跳过计入 skipCount；撤 0 条不报错（曾加异常后又移除，净效果）[from:代码 ActivityWareInventoryJobBatchCancelHandler.java:33-58；ActivityWareInventoryJobServiceImpl.java:124-142] |
| `POST /inventory/job/pageList` | 执行结果查询页：全状态分页（区别于存量 list 只查未来 Processing 任务，两接口并存），支持 skuid/活动商品id/活动id/补充时间范围筛选，排序补充时间倒序；已撤销任务过滤（yn=1）；查询链路从 JOIN 重构为分页后内存补全商品信息（去链表）。⚠️ 入参 skuid 搜索字段保留但重构后 SQL 无该过滤条件，**按 skuid 搜索当前不生效** [from:代码 ActivityWareInventoryJobResultPageHandler.java:57-67；ActivitySupplementRecordMapper.xml:285-328] |
| `POST /inventory/job/queryWareForBatch` | 批量选品查询：按活动商品 id 列表（最多 100）查可追加库存的活动商品，只返回活动状态正常（进行中/未开始）的，未命中 id 回显 skipped 清单；返回 skuid/活动商品id/活动id/商品主键id（供 batchAddJob 原样回传）/活动名称/当前可追加数量(=可用库存-预占库存)。分页参数先加后删，**最终态无分页、一次全量返回** [from:代码 ActivityWareQueryWareForBatchHandler.java:46-115] |

配套 worker 侧变更 [from:代码]：
- **回扫窗口**：新配置 `inventoryJobScanBacktrackMinutes`（Laf，0=只扫当前分钟与存量一致；>0 捞取(当前-N分钟,当前] 区间未处理任务，上限硬编码 60 分钟），覆盖创建竞态与单轮超时漏网 [from:代码 SepConfig.java:41-64；ActivityWareInventoryServiceImpl.java:107-146]
- **执行前校验**：到点补库存前逐条校验活动/活动商品状态，6 种预期业务态（空ID/活动不存在/活动终止结束/商品不存在/不可兑换状态/库存为0）置任务失败并落备注，不触发 UMP 报警（活动商品不存在曾误报警已修）[from:代码 ActivityWareInventoryServiceImpl.java:179-235,311-315]
- **实际追加量回写**：任务表新增 actual_stock 字段，执行成功回写实际追加量（库存不足截断时与计划量不同），失败路径统一回写 0 [from:代码 ActivityWareInventoryServiceImpl.java:247,293,305,328]
- **父子店硬限制**：库存类型=共享父库存（stockType=2 且挂 parentActivityWareId）的活动商品禁止创建定时追加任务，命中整批拦截——这类商品库存实时读父店、定时追加不生效 [from:代码 ActivityWareInventoryJobBatchAddHandler.java:175-181]
- **未存活的中途方案**（防误记）：批次号机制、活动终止/商品删除联动清理、每日可兑时刻校验三个中途方案最终全部未存活（8309 错误码与专属 UMP key 亦未存活，分片 500→10）[from:代码 c321076d6d 净效果]
- ⚠️ **已知缺陷**（verify 发现）：主取消链路 `CancelExchangeTaskHandler.buildRollBackTask` L306-307 活动商品维度月/年限购回滚比对误用活动维度枚举 code 5/6（商品维度实际为 6/7）——年限购商品在该方法永不触发商品维度回滚（`buildRollBackTaskWithoutStock` L357-358 用对枚举，两态均生效），属遗留缺陷 [from:代码 CancelExchangeTaskHandler.java:306-307]

#### 兑换限制扩展（feature_20260930_exchange_limit）

- 活动维度与活动商品维度各新增「每人每月」「每人每年」限购类型（枚举码：活动 5/6、活动商品 6/7）；活动商品月/年限购下发到门店后降为无限制 [from:代码 ActivityLimitTypeEnum.java:30,34；ActivityWareLimitTypeEnum.java:77,82,189-193]
- 重置周期落库 varchar(32) 格式 `00-mm-dd HH:MM:SS`（se_activity.activity_limit_reset_cycle / se_activity_ware.limit_reset_cycle），初版 int(yyyyMM) 方案被推翻 [from:代码 doc/sql/20260916-activity-limit-reset-cycle.sql]
- 新增 `ResetCycleKeyGenerator`：按自定义重置周期生成限购缓存 key（周期段=当前时间所属周期起点 yyyyMMddHHmmss，早于重置点归上一周期，小月/2月自动收敛 min(day,当月最大日)）[from:代码 ResetCycleKeyGenerator.java:13,47-123]
- 配置校验四规则：非月/年限购不得配周期、月/年限购**仅 plus 业务组支持**、月/年限购时周期必填、周期类型须与限购类型一致；非月/年限购类型最终态是挡板直接跳过校验（曾加『不支持的限购类型』抛错三天后移除）[from:代码 ShopHandlerUtilService.java:2315-2426；SepConfig.java:3665-3668]
- 取消兑换时月/年限购缓存次数回滚，且**不受『取消与兑换须同一天』限制**（区别于每日限购跨天不回滚）[from:代码 CancelExchangeTaskHandler.java:306-312；LimitCacheRollBackHandler.java:160-161]
- 绑定主活动限购在子活动 ext 冗余存储主活动限购类型+重置周期，查询限购次数时免查库从 ext 还原父活动，ext 缺周期字段时报错 [from:代码 ShopHandlerUtilService.java:1844；ActivityServiceImpl.java:667,709-740]
- 新增 shop 端 UI 组件配置接口 `POST /website/ui/component/config`：下发『手动发分有效天数』『活动月/年限购』两个前端控件可见性（后者按业务组=plus 判断，实现前端门控）[from:代码 WebsiteController.java:72-81；UIComponentConfigHandler.java:35-76]

#### B+ 业务组成本分摊

- B+ 业务组（ducc `bPlus.businessGroup`）获得促销成本分摊校验：基准金额≥兑换价（6052）+ 兑换价+分摊总和精确等于基准金额（6053），基准金额为空跳过；分摊部门枚举新增 SUPPLIER（供应商），明细长度校验按业务组分：京豆通 2 项、bPlus 3 项 [from:代码 CostDetailValidator.java:35-90；CostDetailDepartNameEnum.java:16,52；ShopResponseEnum.java:167-168]
- 成本分摊写入订单 XML 仅京豆通业务组执行，B+ 录入校验落库但不透传下游订单系统 [from:代码 JdPaasSubmitOrderServiceImpl.java:465-473]
- costShareBaseAmount 落库方案整体回退：最终仅作新增时校验透传参数，不落活动商品表（防按中间提交误记）[from:代码 ActivityWareAddParam.java:73 当前态]
- 业务信息返回新增 `allowRiskDelete` 标识（促销是否允许被价格风控删除，白名单业务组默认京豆通不允许）[from:代码 BusinessDto.java:364；ShopHandlerUtilService.java:875]

#### 积分有效期

- 积分默认过期天数统一为公共常量 `Constants.DEFAULT_POINTS_EXPIRED_DAYS=180`（中途曾定 10 天后改 180），供 shop 手动发分、批量导入、soa 发放三处共用 [from:代码 Constants.java:357]
- 手动发分支持指定有效天数（Long 型，1-365 校验），未传且业务类型在白名单 `support.valid.days.business.types.list` 内时默认 180 天；soa 发放链路同样注入默认值并经 `ScoreAdapterNewSupplier` 透传积分系统 [from:代码 ScoreChangeStaController.java:332,350-356；ScoreOperateIncomeHandler.java:103-107]
- 伊藤注销扣分场景曾因有效期参数 null 抛 NPE 无限重试已修（补判空）[from:代码 ScoreAdapterNewSupplier.java:375-377]

#### PLUS 异业合作商

- 账号类型枚举唯一真相源是 `PlusCooperatorAccountTypeEnum`（8 种模式，含 input/real 双账号体系语义）；中途新造的 PlusCooperatorSkuTypeEnum 创建当天即废弃删除 [from:代码 PlusCooperatorAccountTypeEnum.java:14-58]
- 商品账号类型存 `se_ware_custom.ext_param` JSON 的 `plusCooperatorSkuType` 字段，兑换链路读取后作 accountType 传 PLUS 系统；存量 7→1 刷数迁移工具用完已删，类型修改收敛到后门接口 `POST /api/ware/edit/util/update/plusCooperator/model`（固定 token 鉴权，仅限 PLUS 异业商品，走标准更新处理器）[from:代码 PlusCooperatorServiceImpl.java:122-124；WareEditUtilController.java:68-102]

#### 用户身份与鉴权

- C 端兑换 eid 获取收敛为 `UserHelper.getEid()` 三级降级：请求参数 `x-api-eid-token` → 备用 Cookie `3AB9D23F7A4B3CSS` → 老 Cookie `sepCJSToken`（注意：代码注释称 header 但实现取 parameter）；同时新增设备 IP 透传给 soa 风控 [from:代码 UserHelper.java:41-53；ExchangeController.java:184-192]
- shop 端删除活动商品接口补上数据权限校验 checkAuth（长安工单），按业务线分派（兑鸥/商羚/小理ERP/伊藤/小程序）；配套全局降级开关 `checkAuthDegrade` [from:代码 ActivityWareController.java:136-137；SepConfig.java:3402-3404]
- shop 登录拦截器的免登录后门（myTestPin）整体清除 [from:代码 SepLoginHandlerInterceptor.java:59,281-286]
- SSO 升级 3.0：拦截器基类包名迁移 + 全量新增 sso 配置；CORS Origin 为 null 不再设响应头 [from:代码 SepLoginInterceptor.java:4；sso.properties；CrosInterceptor.java:20-30]
- 积分文字规则更新接口新增资源归属校验拦截水平越权；man 端手动积分回滚后门补业务权限校验（逐兑换单校验 businessType 归属）[from:代码 ScorePrivateController.java:208-240；BackDoorController.java:133-166]

#### 地址加密（二阶段）

- 兑换单详细地址新增密文列 `address_detail_encrypt`（se_exchange + se_exchange_address_history），读取 IFNULL 透明解密、插入双写明密文，上层无感 [from:代码 doc/sql/20260616-address-detail-encrypt.sql；ExchangeMapper.xml:47,142]
- 存量回填运维接口（主表→200分表→历史表三段串行，线程池批并发+限速）+ 比对置空定时任务（解密比对一致才清明文，UPDATE 带乐观防护条件防并发误置空）[from:代码 AddressDetailEncryptBackfillController.java:61-89；AddressDetailEncryptCompareJobHandler.java:43-78]

#### 其他

- 商品自营/POP 判断服务化：新增 WareTypeService（灰度开关控制，flbusimodel 商品标优先 + 号段 SDK 降级兜底，号段解耦改造）[from:代码 WareTypeServiceImpl.java:62-136]
- POP 商品装吧样式 SKU/SPU 维度判断：商品描述 html 含 `zhuangBaDim="1"` 传 skuId 否则传 popPid（3 处调用点同步）[from:代码 Constants.java:362；WareQueryDetailHandler.java:98]
- 企业购用户兑换资格校验错误码 1063 双侧落地（客户端错误映射位置从链中段移到链尾）[from:代码 SepApiResponseEnum.java:88；OutSepServiceImpl.java:1186-1188]
- 用户取消订单发用户中心 MQ 收口到 `enableUserCenter` 开关（含 horz 层第三处）[from:代码 CancelExchangeServiceImpl.java:173；ExchangeServiceImpl.java:443]
- 兑换链路业务校验日志系统性降噪：去堆栈、改结构化字段、多数点 error 降 warn；兑换主流程/转发日志改中文短文案（判断链逻辑不变）[from:代码 AbstractCommonSepApiService.java:88-95；ExchangeWareHandler.java:126-211]
- 优惠券 SPU 化：查询参数新增真实 SPU ID（realSpuId 优先）+ flbusimodel 商品标透传 [from:代码 CouponServiceImpl.java:310,488-498]
- 商品描述兜底读取 pcWdis（PC 与 M 合一场景）[from:代码 SkuWareServiceImpl.java:77-82]

## PaaS 扩展机制

jd-sep 通过 PaaS 层实现多租户 SaaS 化：
- **paas-core**：定义扩展点接口（如 StockCache.exchange）
- **paas-ext**：具体业务扩展实现（如兑换库存扣减的不同策略）
- **paas-horz**：水平扩展（跨业务线复用）
- **paas-vert**：垂直扩展（业务线定制）

这意味着同一个兑换流程在不同租户下可能有不同的行为。

## 2026-12-08 sync-core 增量（4841d4baa1f0→0fc07665df02）

> 以下 9 项均为 origin/master 静态代码事实；origin/release 与 origin/master 同点。行号按所列 commit 最终树读取，不代表线上配置或运行时结果。

### B-JD-01 · 异常 Saga 运维入口（与 fin-point-mall 交互）
- web-man 新增 `/api/exchangeOrder/recovery` 下的积压 Saga 游标查询与单事务手动恢复入口，转发 fin-point-mall；查询默认 10 条、上限 50 条；业务成功码与恢复布尔结果分开返回。[from:代码 jd-sep @ `2313604472` `jd-sep-web-man/src/main/java/com/jd/sep/man/api/controller/pointmall/ExchangeOrderRecoveryController.java:44-150`]

### B-JD-02 · 定时追加库存单条失败重试（商铺端 API）
- 新增 `/api/activity/ware/inventory/job/retry`；仅 Fail 任务可通过条件更新抢占为 Processing，再复用 worker 补库存链路，返回最新状态、实际追加量和失败原因。[from:代码 jd-sep @ `810829dac3`,`77437dc086` `jd-sep-web-shop/src/main/java/com/jd/sep/shop/controller/gw/ActivityWareController.java:285-292`；`jd-sep-service/src/main/java/com/jd/sep/service/activity/impl/ActivityWareInventoryServiceImpl.java:114-140`]

### B-JD-03 · 执行结果状态筛选与分页补全（批量库存）
- 执行结果新增 Processing/Success/Fail 状态筛选，非法状态显式拒绝；分页后补商品信息时按 ids 数量写入 pageSize。[from:代码 jd-sep @ `810829dac3` `jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareInventoryJobResultPageHandler.java:66,99-120`；`jd-sep-dao/src/main/resources/mappers/ActivitySupplementRecordMapper.xml:311-318,334-341`]

### B-JD-04 · 批量创建防重标识占用时机
- 批量创建改为活动、商品、时间窗等业务校验全部通过后才占用 60 秒防重标识；校验失败后修改重提不会仅因前次失败被误报重复。[from:代码 jd-sep @ `77437dc086` `jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareInventoryJobBatchAddHandler.java:72-88`]

### B-JD-05 · worker 商品缺失与失败回写
- 商品不存在时明确将任务置失败并写入「没有对应商品」；所有失败分支回写 actualStock=0，重试异常也不会让任务滞留 Processing。[from:代码 jd-sep @ `77437dc086` `jd-sep-service/src/main/java/com/jd/sep/service/activity/impl/ActivityWareInventoryServiceImpl.java:273-281,291-310`]

### B-JD-06 · 活动商品 extInfo 与人群包限制（商品模型）
- 活动商品 API 模型携带 extInfo；编辑时开关为 null 不修改，开启保留 exchangeRestriction，明确关闭删除该 key；extInfo 为空也写 `{}` 防残留，其他 key 保留。[from:代码 jd-sep @ `518a79b2dc`,`b106c037f8`,`6afdc21249` `jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/utilService/ShopHandlerUtilService.java:516-548`；`jd-sep-api/src/main/java/com/jd/sep/api/result/po/ActivityWare.java:326-329`]

### B-JD-07 · 商品查询保护（ShopResponseEnum）
- 商品列表 pageSize>50 返回新错误码 6110；同页按 businessType+categoryId 缓存类目，保留优惠券扩展查询。[from:代码 jd-sep @ `49be2b9053` `jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/WareCommonQueryListHandler.java:50-51,68-70`；`jd-sep-shop-api/src/main/java/com/jd/sep/api/shop/enums/ShopResponseEnum.java:170`]

### B-JD-08 · 第三方下单秒送站点定位约束
- 所有业务组和 ERP 订单类型默认向库存域传 `canLocateQqdSite=0`；`can.locate.qqd.site.enable=false` 可停止构建该入参。此处仅记录代码默认值与开关读取，实际 DUCC 值未核验。[from:代码 jd-sep @ `87dda5e046`,`e2c8248fb7` `jd-sep-service/src/main/java/com/jd/sep/service/third/impl/JdPaasSubmitOrderServiceImpl.java:296-356`；`jd-sep-domain/src/main/java/com/jd/sep/domain/config/SepConfig.java:3165-3178`]

### B-JD-09 · web-mq 活动商品 ES 同步一致性
- 批内按 activityId+wareBusinessId+yn 只保留最后一条；冲突重试调整为 10 次，NOOP 不重复写；版本冲突记 warn 后视为成功，活动商品不存在则跳过。[from:代码 jd-sep @ `68e850b9a5` `jd-sep-web-mq/src/main/java/com/jd/sep/mq/handler/ActivityWareEsSyncHandler.java:48-67`；`jd-sep-es/src/main/java/com/jd/sep/es/service/impl/ActivityWareEsServiceImpl.java:396-421`]
