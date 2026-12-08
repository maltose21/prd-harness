# fin-point-mall 代码知识索引

> 基于 codegraph 索引（811文件，19412节点）+ 源码深度阅读。最后更新：2026-12-08（master/release 基线 `7a757f6ecbfc`）
> 本地路径：`~/jd-repos/fin-point-mall`（codegraph 已索引，可实时查询）

## 系统概述

fin-point-mall 是积分商城新架构系统，专注于**兑换能力**。采用 DDD 分层架构（app → domain → infra），使用 Saga 状态机管理兑换事务，支持 30+ 种商品类型的积分兑换。系统通过 JSF(RPC) 对外暴露服务，通过 MQ 监听 ERP 订单状态变更，与 jd-sep（老架构）通过 SepDataSync 进行数据同步。

## 技术栈

| 维度 | 技术选型 |
|------|---------|
| 语言 | Java |
| 框架 | Spring |
| RPC | JSF (京东服务框架) |
| 消息 | MQ (BinLake) |
| 事务 | Saga 状态机 (jd-tx-saga) |
| 存储 | 分库分表 + Redis缓存 + ES |
| 搜索 | Elasticsearch |
| 监控 | UMP + DongLog |
| 限流 | Ducc 动态配置 |
| 序列号 | Dongdal (PointmallSequence) |

## 工程结构

| 模块 | 职责 |
|------|------|
| fin-pointmall-app | 应用层：API实现、MQ监听、定时任务、限流 |
| fin-pointmall-domain | 领域层：核心业务逻辑、领域服务、Saga编排 |
| fin-pointmall-infra-api | 基础设施接口定义 |
| fin-pointmall-infra-impl | 基础设施实现：DB、缓存、ES、外部系统调用 |
| fin-pointmall-client | 对外API接口定义（JSF接口 + DTO） |
| fin-pointmall-common | 公共枚举、异常、工具类 |

## 领域模块划分

### exchange（兑换订单 — 核心模块）
- **职责**：兑换单的创建、查询、取消、状态更新
- **核心服务**：
  - `ExchangeOrderDomainService` — 兑换提交/取消（Saga编排）
  - `ExchangeOrderQueryDomainService` — 兑换单查询
  - `ExchangeOrderUpdateService` — 状态更新
  - `ExchangeOrderEsQueryService` — ES搜索查询
  - `ExchangeOrderLogService` — 操作日志
- **设计模式**：
  - 责任链模式：前置校验（CheckChainFactory）
  - Saga状态机：提交/取消事务编排
- **上下游依赖**：point（扣积分）、stock（扣库存）、rights（权益发放）、ware（商品信息）

### activity（活动）
- **职责**：活动配置查询、活动状态管理
- **核心服务**：`ActivityService` / `ActivityServiceImpl`
- **关键逻辑**：活动时间校验、活动类型判断

### activityware（活动商品）
- **职责**：活动与商品的关联管理
- **核心服务**：`ActivityWareService` / `ActivityWareServiceImpl`
- **关键逻辑**：活动商品兑换状态、库存类型

### point（积分）
- **职责**：积分扣减与回滚
- **核心服务**：`PointService` / `PointServiceImpl`
- **上下游**：调用外部积分系统

### rights（权益）
- **职责**：权益商品的领取与核销，覆盖发放(sendRights)、取消(cancelRights)、取消前检查(checkCanCancelRights)、Saga补偿(compensateRights)四类能力
- **核心服务**：`RightsService` / `RightsServiceImpl`
- **设计模式**：策略模式——按商品类型路由到9个 RightsHandler 实现
- **关键逻辑**：权益领取、风控校验、核销状态追踪
- **权益处理器（9种）**：

| 商品类型 | 类型码 | 业务名称 | 可取消性 |
|---------|-------|---------|---------|
| SKU | 1 | 京东商品（ERP实物订单） | 可取消 |
| COUPON | 2 | 内部优惠券 | 不可取消 |
| EXPRESS | 24 | 京东寄件权益 | 仅成功后可检查取消 |
| ASK_DOCTOR | 25 | 京东健康问诊权益 | 仅成功后可检查取消 |
| READ_BOOK | 26 | 京东读书VIP权益 | 仅成功后可检查取消 |
| HEALTH_CHECK | 27 | 爱康国宾体检（外部先发，本系统仅登记，sendRights直接返成功） | 仅成功后可检查取消 |
| JD_PAY_COUPON | 28 | 科技券/京东白条券 | 仅成功后可检查取消 |
| PLUS_COOPERATOR | 29 | PLUS异业权益（appKey按shopId动态路由；发放接口幂等，支持Saga重试补偿） | 仅成功后可检查取消 |
| PLUS_COUPON_PACKAGE | 30 | PLUS券包 | 仅成功后可检查取消 |

### stock（库存）
- **职责**：库存预占、扣减、回滚
- **核心服务**：`StockService` + `StockSliceService`（分片库存）
- **关键逻辑**：库存分片策略、预占机制

### ware（商品）
- **职责**：商品基础信息管理
- **核心服务**：`WareService` / `WareBaseInfoServiceImpl`

### shop（商铺）
- **职责**：商铺信息查询
- **核心服务**：`ShopService` / `ShopServiceImpl`

### exchangeorderlimit（兑换限制）
- **职责**：兑换频次限制（活动级/商品级/用户级）
- **核心服务**：`ExchangeOrderLimitServiceImpl`
- **关键逻辑**：缓存+DB双写限制计数

### transaction（Saga事务编排）[AI提取]
- **职责**：Saga事务的订单管理和持久化
- **核心逻辑**：管理Saga执行上下文的持久化，支持重试和恢复

### limitconfig（限制配置）[AI提取]
- **职责**：兑换限制规则的配置管理
- **关键逻辑**：活动级/商品级/用户级限制规则的CRUD

### businesscounter（商户计数器）[AI提取]
- **职责**：商户维度的业务计数（如兑换量统计）

### statuscause（状态原因追踪）[AI提取]
- **职责**：记录兑换单状态变更的原因

### token（令牌管理）[AI提取]
- **职责**：兑换流程中的防重令牌管理
- **关键逻辑**：SKU和VOP商品需要初始化token

### third（第三方对接）[AI提取]
- **职责**：封装所有第三方系统调用（支付、权益、VOP等）
- **关键服务**：PayPlatformService, JdPay相关

## 外部集成

### 与 jd-sep（老架构）的交互

| 集成点 | 方式 | 说明 |
|--------|------|------|
| `SepDataSyncListener` | MQ监听 | 监听 jd-sep 的数据同步消息 |
| `FinExchangeEsSyncListener` | MQ监听 | ES数据同步 |
| infra/sep/ 包 | RPC调用 | 调用 jd-sep 的商品/库存接口 |
| 共享枚举 | 代码复制 | infra/sep/enums/ 下有从 jd-sep 复制的枚举 |

### 与 ERP/物流系统的交互

| 集成点 | 方式 | 说明 |
|--------|------|------|
| `ErpOrderCancelListener` | MQ | ERP订单取消 → 更新兑换单状态 |
| `ErpOrderCompleteListener` | MQ | ERP订单完成 → 兑换成功 |
| `ErpOrderPopOutStorageListener` | MQ | POP商家出库 → 已发货 |
| `ErpOrderRefundListener` | MQ | ERP退款 → 触发退积分流程 |
| `ErpOrderReconciliationListener` | MQ | ERP对账 |
| `ErpOrderSelfMarketOutStorageListener` | MQ | 自营出库 |

### 与支付系统的交互

| 集成点 | 方式 | 说明 |
|--------|------|------|
| `PayPlatformService` | RPC | 需支付的兑换单生成支付链接 |
| `JdPayTradeStatus` | 枚举 | 京东支付交易状态 |

### 与权益中心的交互

| 集成点 | 方式 | 说明 |
|--------|------|------|
| `RightsService` | RPC | 权益商品领取/核销 |
| `RightExpireListener` | MQ | 权益过期通知 |

## 关键枚举 / 错误码

| 枚举类 | 位置 | 说明 |
|--------|------|------|
| `ResultCodeEnum` | `fin-pointmall-common/.../enums/ResultCodeEnum.java` | 全量错误码（`P-xxx` 字符串体系，200+条），三字段 code/internalMessage/message。全量清单见 → `domains/finance/knowledge/error-codes.md` 第一部分 |
| `PayCouponResultEnum` | `fin-pointmall-common/.../enums/PayCouponResultEnum.java` | 权益发放状态（1成功/2失败/3未知） |
| `ErrorCode` | `fin-pointmall-common/.../enums/ErrorCode.java` | 错误码接口（getCode/getMessage），ResultCodeEnum 实现它 |

> ⚠️ 新架构错误码是 **`P-xxx` 字符串**，与 jd-sep 老架构的数字 code 完全独立，引用须标明系统。

## 关键流程

### 兑换提交流程（Saga 编排）
1. 初始化上下文（SubmitCheckContext）
2. 前置校验链（责任链模式）：幂等校验 → 活动校验 → 库存校验 → 限制校验 → ...
3. 生成兑换单ID（PointmallSequence）
4. 构建 Saga 上下文
5. 执行 Saga 状态机（创建兑换单 → 扣库存缓存 → 扣限购次数 → 扣积分 → 添加促销token → 发放权益 → 删除token → 更新结果）
6. 后置处理（需支付的生成支付链接）
7. 返回结果

### 兑换取消流程（Saga 编排）
1. 初始化取消上下文
2. 前置校验（是否可取消、状态校验）
3. 执行取消 Saga（**6 步**：更新为取消中 → **取消权益** → 回滚积分 → **回滚限购次数** → 回滚库存 → 更新为已取消）[from:代码 SagaStateMachineFactory.java:136-152 buildCancelStateMachine：dealCancelExchangeAction→cancelRightsAction→rollbackUserPointAction→rollbackUserLimitCountCacheAction→rollbackStockCacheAction→cancelExchangeAction]
4. 返回结果

### 库存同步流程
- `SyncStockJob`（定时任务）：定期从 jd-sep 同步商品库存数据

### 订单状态流转
- ERP 订单完成/取消/退款/出库 → MQ 消息 → Listener 处理 → 更新兑换单状态

## 兑换单状态机

| 状态码 | 状态 | 说明 |
|--------|------|------|
| 1 | 兑换中(WAIT_PRODUCE) | 提交后等待生产 |
| 2 | 兑换成功(PRODUCE_SUCCESS) | 商品/权益发放成功 |
| 3 | 兑换失败(PRODUCE_FAILED) | 发放失败 |
| 4 | 兑换失败已回滚(HAS_ROLL_BACK) | 失败且库存已回滚 |
| 5 | 取消中(CANCEL_PROCESSING) | 取消请求处理中 |
| 6 | 已取消(HAS_CANCEL) | 取消完成 |
| 7 | 待支付(WAIT_PAY) | 需支付的订单等待支付 |
| 8 | 核销过期(WRITE_OFF_EXPIRE) | 历史状态 |
| 9 | 已发货(SHIPPED) | 实物商品已发货 |

## 商品类型（27种活跃）

| 类型 | 代码 | 可取消 | 需支付 | 说明 |
|------|------|--------|--------|------|
| 京东商品(SKU) | 1 | 是 | 是 | 实物商品 |
| 优惠券(COUPON) | 2 | 否 | 否 | 内部优惠券 |
| 京东自营实物(VOP) | 3 | 否 | 是 | VOP下单 |
| 自定义商品(CUSTOM) | 6 | 是 | 是 | 商家自定义 |
| 权益中心(RIGHTS_PRODUCT) | 7 | 否 | 是 | 选品市场SaaS |
| 权益虚拟品卡 | 8 | 否 | 是 | 虚拟卡密 |
| 商羚实物(SELLING_SKU) | 10 | 是 | 是 | 商羚平台 |
| 虚拟勋章 | 11 | 否 | 是 | |
| NFT数字藏品 | 12 | 否 | 是 | |
| 京豆(JING_BEAN) | 18 | 否 | 是 | 京豆发放 |
| 超市卡红包 | 23 | 否 | 是 | |
| 科技券(JD_PAY_COUPON) | 28 | 否 | 是 | |
| PLUS异业(PLUS_COOPERATOR) | 29 | 否 | 是 | 落表 se_ware_custom，权益处理器路由 |
| PLUS券包(PLUS_COUPON_PACKAGE) | 30 | 否 | 是 | 落表 se_ware_custom |
| ... | ... | ... | ... | 共27种活跃（代码值4/5/9已废弃） |

## 对外 API

### ExchangeOrderCommandApi（写操作）
- `submitExchange()` — 提交兑换
- `cancelExchange()` — 取消兑换
- `updateOrderStatus()` — 更新订单状态
- `generateTestToken()` — 生成压测 Token（内部压测用）

### ExchangeOrderQueryApi（读操作）
- `queryExchangeOrderList()` — 查询兑换单列表
- `queryExchangeOrderDetail()` — 查询单个兑换单详情
- `queryExchangePayUrl()` — 查询支付链接

### ShopExchangeOrderQueryApi（商铺端）
- 商铺侧的订单查询接口（带权限校验）

### AdminOptApi（管理端）
- 运营后台管理操作

## 权益处理器风控扩展（release 2026-06~10 增量，216945b→d0e737787，2026-11-03 同步）

> 139 提交增量，多 agent 切片提取 + 对抗核验。行号以 origin/release d0e737787 当前态为准。

### 五类权益兑换前置风控（feature_20260920_yiyerisk，需求ID 4858077）

- PLUS券包(30)/京东寄件(24)/京东健康问诊(25)/京东读书(26)/爱康国宾体检(27) 五类权益的兑换前置校验（preVerify）从无条件放行统一接入营销风控（RiskControlService.checkRiskForSubmitExchange），命中风控即拦截提单。接入带三层前置条件：降级开关开启则跳过、店铺为空或业务组不在该权益的风控白名单内则跳过、其余走真实风控；**风控超时/异常一律放行不拦截** [from:代码 CouponPackageHandlerImpl.java:169-177 等 5 个 handler]
- 五类权益各有独立 Ducc 降级开关（degrade.coupon.package/express/jd.health/jd.read/health.check.check.risk），**默认 false 不降级（风控默认生效）**——与既有优惠券/ERP/支付券/异业开关默认 true 降级方向相反；另有五个业务组白名单配置，默认均只含生活服务包业务组 7007 [from:代码 DuccConfiguration.java:820-848,887-911]
- 既有 ERP/异业/支付券三个风控白名单从仅 5901 扩容为 5901+7007（生活服务包的京东内单/异业/支付券兑换纳入风控）[from:代码 DuccConfiguration.java:860-883]
- 风控营销资源类型映射从 4 种扩到 9 种（新增 PLUS券包=7/京东寄件=8/京东健康问诊=9/京东读书=10/爱康体检=11）；未映射类型抛异常被上层捕获按"风控异常放行"处理（等效跳过校验）[from:代码 RiskServiceGatewayImpl.java:157-197]
- 风控查询双通道路由：生活服务包业务组（ducc life.service.businessGroup 默认 7007）且非优惠券走 `plusPointTransaction` 专用通道，其余走 `simple_activity` [from:代码 RiskServiceGatewayImpl.java:42-48]
- 风控请求参数新增手机号/sku/业务组三字段并统一全场景传递；IP 获取优化：多 IP 串取第一个 [from:代码 QueryStrategyParam.java:56-71；RiskControlService.java:39-44]

### 风控统一错误码与优惠券状态码处理

- 新增统一风控拦截错误码 **P-7017**（"活动太火爆啦没抢到，请看一下其他权益吧~"，文案对外委婉化不暴露"被风控"）；优惠券/京东内单/支付券/PLUS异业四类既有风控拦截错误码统一换为 P-7017。中途曾为异业新增专属码 P-3179 后删除，最终态不存在（防误记）[from:代码 ResultCodeEnum.java:323]
- 优惠券活动系统返回 205/316 识别为风控拦截映射 P-7017；券已领完(203)维持 P-7016——验资失败开始区分错误类型 [from:代码 OtherMarketCouponCheckUseStrategy.java:60-65]
- 发券结果判定排除 205 状态码：`resultCode<303 且 ≠205` 才判明确失败回滚（205 风控类失败不立即回滚，等待后续状态确认），与下单前把 205 识别为风控拦截形成闭环 [from:代码 CouponGatewayImpl.java:157]
- 优惠券可用校验策略接口返回结构从 boolean 统一改为 GatewayResult 包装，验资失败可携带具体错误码透传到校验链（用户能看到验资失败真实原因而非笼统文案）[from:代码 CouponCheckUseStrategy.java:20；CouponHandlerImpl.java:309-333]
- 区域限购新增特定 sku 专属错误文案 P-8025（"当前地址尚未覆盖该服务"，ducc limit.error.sku.list 命中生效），区别于通用 P-8024 [from:代码 ResultCodeEnum.java:244；AreaCheckHandler.java:241-244]

### 读书资格校验与白条券验资

- PLUS 生活服务包读书资格校验最终落在**京东读书权益处理器**的兑换前置校验（先读书资格、再营销风控；中途曾在 PLUS 合作方处理器后迁移）：ducc `reading.qualification.sku.list` 命中的 sku 才校验，调 PLUS 网关 rightQualification（场景码 POINTS_CENTER_EX）；判定规则 fail-closed——接口异常/超时一律判不通过（防资损），资格项列表为空视为通过；不通过返回 P-3177 [from:代码 JdReadRightsHandlerImpl.java:201-226,264-287；PlusGatewayImpl.java:264-310]
- 白条券取消前验资从『默认允许取消』重构为真实验资：查商品取 baiTiaoActivityId 后调白条营销 `CouponResource#cancelCouponVerify`，全部活动验资通过才允许取消，失败/异常分别返回 P-2000210/P-2000211；配套独立降级开关 `check.cancel.pay.coupon.switch`（开启直接放行取消），JD_PAY_COUPON(28) 的可取消性语义从"仅成功后可检查取消"升级为"验资通过才可取消" [from:代码 PayCouponHandlerImpl.java:237-289；PayCouponGatewayImpl.java:280-368]

### BPinPlus 企业购双校验与下单打标

- BPinPlus 业务组（ducc `bPinPlus.businessGroup.list`）提单资格双校验：先 PLUS 会员身份（非 PLUS 返回 P-1061）再企业购 Bpin 身份（用户中心 identities 含 biguser，非企业购返回 **P-1063**）；校验接口异常时按非 Bpin 处理不放行 [from:代码 UserCheckHandler.java:97-118；PinGroupCheckGateWayImpl.java:81-92]
- 下单 sendpay 打标：BPinPlus 业务组 40位=6(Bpin下单)/516位=1(企业购用户下单)/72位=1(政企集中开票)，1129位 0元单打5非0元打6 [from:代码 JdPassSubmitOrderGatewayImpl.makeOrderSendPayAboutBPin；SepSendPayBitEnum.java:12]
- 积分回退豁免业务组配置化：ERP 取消退款"会员有效期中断不回滚积分"的门控从固定 plus 业务组改为 ducc 清单 `jing.bean.not.back.business.group.list`（bplus 纳入）[from:代码 PointServiceImpl.java:74-88；DuccConfiguration.java:97]

### 兑换限制月/年维度（与 jd-sep 同 feature 双侧落地）

- 活动维度新增每人每月(5)/每人每年(6)，活动商品维度新增每人每月(6)/每人每年(7)；数据模型新增限购重置周期字段（varchar 00-mm-dd HH:MM:SS 格式），绑定主活动场景父活动重置周期存子活动 ext JSON [from:代码 ActivityLimitTypeEnum.java:30,34；ActivityWareLimitTypeEnum.java:76,81]
- 新增 ResetCycleKeyGenerator 周期重置 Key 生成器（支持"每月N号HH点""每年M月N日HH点"任意时刻重置，小月兼容）；月/年限购缓存 Key 模板 4 个（JimDB）新增 [from:代码 ResetCycleKeyGenerator.java:144-233；CacheEnum.java:49-60]
- **缓存 Key 时间段口径修复**：月/年 Key 标识从当前时间改为**下单时间**计算——修复跨周期边界后取消回刷拼出与下单时不同的 key（新老积分商城同步兑换限制/切量回刷场景），取消链路同步统一用 ResetCycleKeyGenerator [from:代码 ActivityWareServiceImpl.java:158,163,204,209]
- 限制 Key 全链路日志上线（key 打印含活动id），限购拦截时提示含 JimDB 实例号与 smembers 查询命令，用于客诉/资损排查 [from:代码 ActivityWareServiceImpl.java:119,167,213；ExchangeOrderCacheImpl.java:118-127]
- 永不过期 Key 清理工具对月/年限购类型显式跳过（新 key 下单时经 Lua 按活动结束时间自带过期）[from:代码 SyncExchangeOrderLimitHandler.java]
- 取消校验资格逻辑重构：拆出私有 check() 方法统一出口日志，判定规则不变（ERP 订单非已取消即可取消——ERP 单只能从主站 app 取消；WAIT_PRODUCE 按商品类型；PRODUCE_SUCCESS 仅 plus 业务组店铺+优惠券+自营销券类目可取消）[from:代码 ExchangeOrderQueryDomainService.java:248-283,116-127]
- 对账完成消息增加状态防回退：已领先于目标状态的订单（如已进入兑换中）静默跳过不再抛异常，防对账消息把状态重置回退 [from:代码 OrderReconciliationGatewayImpl.java:73-77,121-141]
- 提交兑换加密验签新增 pin 维度白名单（ducc crypto.pin.white.list 命中跳过验签，用于灰度/问题用户放通）；同时固化现行规则：默认全部验签，配置 cryptoActivityWareIdList 命中的商品才豁免 [from:代码 EncryptedDataValidator.java:44-66]

### PLUS异业与其他

- PLUS异业商品账号模式枚举 8 种落地（fin-pm 侧 PlusCooperatorSkuTypeEnum，1手机号-手机号等），手机号-手机号模式提单必须传手机号（缺失 P-3178）并适配物流记录 [from:代码 PlusCooperatorSkuTypeEnum.java:18-42；WareCheckHandler.java:96-104]
- PLUS异业兑换 409 状态码（上游重试拦截）按未知结果处理走 saga 重试，避免错误回滚积分 [from:代码 PlusCooperatorGatewayImpl.java 409 判定段]
- 物流收货地址敏感字段加密二阶段：阶段1管理接口只加密回填不清明文（四范围：单条/按表/按库/全量，游标分页+线程池限速）；阶段2定时任务解密比对一致才清明文+三字段补加密合并一条 UPDATE [from:代码 AdminOptApiImpl.java:56-62,155；CompareAddressEncryptJob.java:41,57,109,175]
- dongdal 分库路由方法新增物理数据源序号参数；数据同步与 ES 比对任务路由由传 null 改为补传实际物理数据源 key，修复路由错误 [from:代码 DongdalHelperImpl.java:104-131；SyncDataGatewayImpl.java:141-160]
- 促销计算请求新增商品扩展属性注入（flbusimodel 一级经营模式等 5 属性，号段解耦）[from:代码 OutProductBaseFieldEnum.java:54-59；PromotionGatewayImpl.java:118-146]
- 创建兑换订单扩展信息携带来源编码 sourceCode [from:代码 CreateExchangeOrderActionImpl.java]
- error 日志治理：分布式锁竞争失败专用错误码 P-0003，MQ 消费抢锁失败降噪不记 UMP [from:代码 ResultCodeEnum.java:14；SepDataSyncListener.java:33-40；MqBinLakeConsumerBase.java:52-70]
- 非京豆通业务组成本分摊不写入订单 XML（与 jd-sep 侧同规则）[from:代码 JdPassSubmitOrderGatewayImpl.writeCostInProductXML]

## 运维工具能力（release 216945b，2026-06 新增）

> ⚠️ 这些是内部运维/运维工具接口，不对 C 端开放，用于 JimDB 缓存治理。

### 兑换限购缓存清理（ExchangeOrderLimitCacheCleanApi）
- **目的**：清理历史遗留的「永不过期（TTL=-1）」JimDB Key，包括兑换限制 Key（活动创建时未设过期）和库存操作幂等 Key（兑换下单时未设过期）
- **前置约束**：活动状态必须为已终止(STOP)或已结束(FINISH)，运行中活动禁止清理
- **操作模式**：`query`（试跑，只打日志）/ `delete`（正式删除）双模式
- **执行机制**：线程池并发处理全部 DB 分组，按 shopId+activityWareId+maxOrderId 游标翻页（每页500条），每页间隔可配（默认100ms）
- **返回**：清理的兑换限制 Key 数 + 库存幂等 Key 数

### JimDB Key 正则扫描工具（ScanJimDBKeyToolApi）
- **目的**：不停机按正则扫描 stockCluster 的 Key，按过期策略过滤摸底（为清理提供依据）
- **过期策略枚举（JimdbExpireStrategyEnum）**：NEVER（永不过期，TTL=-1）/ SPECIFIED（有指定过期，TTL>0）/ FULL（全量）
- **参数约束**：searchKey 不能为 `*`（禁全量裸扫）；最大收集数受 Ducc `jimDB.max.scan.total.count`（默认1000）限制；每批 10~500
- **输出**：扫描结果仅打 INFO 日志，不返回 Key 列表给调用方

### 相关 Ducc 配置项
| 配置 key | 默认值 | 用途 |
|---------|-------|------|
| `countdown.await.timeout.minutes` | 5分钟 | 清理/扫描的并发等待超时 |
| `order.next.page.never.expire.clean.delay` | 100ms | 清理每翻页休眠，控写入速率 |
| `jimDB.max.scan.total.count` | 1000 | 单次扫描最大收集 Key 数上限 |

## 2026-12-08 sync-core 增量（d0e737787f8c→7a757f6ecbfc）

> 以下 8 项均为 origin/master 静态代码事实；origin/release 与 origin/master 同点。DongJob/DUCC 仅记录仓内实现与代码兜底，不代表线上调度或实际配置已生效。

### B-FIN-01 · 异常 Saga 对外运维契约（shop-api / transaction）
- shop-api 新增积压查询、单事务/单库/动态分片/全库恢复；查询跨库并发归并，默认及最大 50，支持事务类型、兑换单、积压分钟和游标。[from:代码 fin-point-mall @ `b097c0762`,`8bcb5da98` `fin-pointmall-client/fin-pointmall-shop-api/src/main/java/com/jd/fin/pointmall/shop/exchange/api/ExchangeOrderRecoveryApi.java:8-37`；`fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/service/ExchangeOrderRecoveryDomainService.java:52-107`]

### B-FIN-02 · 取消 Saga 三层恢复策略（transaction）
- 当前仅实现 cancel_exchange：仅取消中、重试节点为 CancelRightsAction、商品为 JD_PAY_COUPON(28) 时，将订单取消中改成功、Saga uic 改 A；其他类型、节点和商品跳过。该恢复语义及覆盖范围待 PM 裁决，见 `_meta/conflicts.md` PM-01；不得扩展为三种事务均可恢复。[from:代码 fin-point-mall @ `bd614efd2`,`070572277` `fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/saga/recovery/handler/CancelExchangeSagaExceptionHandler.java:47-96`；`fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/saga/recovery/waretype/JdPayCouponWareTypeRecoveryStrategy.java:51-84`]

### B-FIN-03 · 异常事务自动恢复（定时任务 / Ducc）
- DongJob 按调度分片扫描，只扫 cancel_exchange，且重试次数严格大于配置才恢复；积压阈值和重试阈值走 DUCC，缺重试配置时不选事务。getStuckDuration 缺配置返回 3600，SQL 按分钟解释，但方法注释写「默认1h（3600分钟）」；实际 DUCC 值与预期单位待 PM-02 裁决，不得写成默认 1 小时。[from:代码 fin-point-mall @ `60af12825`,`99eb42714`,`713c38c77` `fin-pointmall-app/src/main/java/com/jd/fin/pointmall/app/exchange/job/ExceptionExchangeOrderSagaAutoRecoveryJob.java:20-41`；`fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/service/ExchangeOrderRecoveryDomainService.java:184-227`；`fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/ducc/gateway/impl/DuccGatewayImpl.java:694-710`；`fin-pointmall-infra-impl/src/main/resources/com/jd/fin/pointmall/infra/exchange/mapper/BusinessActivityMapper.xml:140-142`]

### B-FIN-04 · 权益过期消息终态排除（权益中心 MQ）
- 除已取消外，同时排除兑换失败/已回滚，以及积分已回滚或无需回滚的订单，避免终态订单重复进入取消链。[from:代码 fin-point-mall @ `e31f1a2fa` `fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/mq/impl/OrderRightExpireGatewayImpl.java:50-73`]

### B-FIN-05 · 风控设备信息缺失处理
- 营销风控和 RCS 对空设备对象显式跳过并告警，设备字段不填；eid 为空也告警。延续异常放行，不新增拦截。[from:代码 fin-point-mall @ `ae9f30000`,`fc374f31b` `fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/rights/service/impl/RiskControlService.java:81-121,113-155`]

### B-FIN-06 · shop 兑换单 ES 创建时间边界
- 创建时间双空默认查近三个月；只有一端时向另一端补三个月窗口，再执行 created range 查询。[from:代码 fin-point-mall @ `f402bc85a` `fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/exchange/repository/converter/QueryBuilderConverter.java:84-107`]

### B-FIN-07 · 新链路 ERP 下单秒送定位
- 与 jd-sep 同样默认传 `canLocateQqdSite=0`，覆盖所有业务组和订单类型；同名 DUCC 可关闭。实际配置未读取，不据此声称线上已生效。[from:代码 fin-point-mall @ `a2eed26e6` `fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/right/gateway/impl/JdPassSubmitOrderGatewayImpl.java:289-310,492-511`]

### B-FIN-08 · point 积分回滚追溯标识
- 回滚请求 businessBill1 恢复为兑换单标识加 `_BACK`，与扣减时的兑换单标识形成可追踪对应；不改变 Saga 回滚顺序。[from:代码 fin-point-mall @ `657e912e9` `fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/score/converter/ScoreParamConverter.java:40-46,68-82`]
