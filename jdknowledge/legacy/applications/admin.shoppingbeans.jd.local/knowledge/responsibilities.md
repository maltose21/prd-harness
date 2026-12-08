# admin.shoppingbeans.jd.local 职责边界（购物返京豆系统）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/19-admin_shoppingbeans_jd_local.md（§1/§2/§3/§7/§10）+ 源码 file:line 验证。
> 本应用为"代码真相"，保留代码级标识符（类名/服务名/扩展点/topic）。

## 一句话定位

购物返京豆系统：用户订单完成后，按商品类目返豆比率计算应返京豆并发放到用户账户；售后退款时按件均摊逆向扣回。同时支撑黑名单屏蔽、自营/POP 返豆比率管理、京豆多倍返活动、手动领取、商品赠豆、普票改增票返豆重算，以及青绿/茅台/酒水/减碳值/PLUS 等多种积分类型的发放与逆向扣除。[arch-analysis §1]

> **关键归属**：本仓是购物返豆的**计算与发放编排方**，**不是京豆账户记账方**。京豆余额/有效期/过期在下游京豆运营平台（JPos / JingBeanJsfFacade），本仓只产生发放/扣除指令并维护自身台账（发豆/扣豆明细、手动领取台账）。[arch-analysis §10.1]

## Source of Truth

| 维度 | SoT 归属 | 说明 | 来源 |
|------|---------|------|------|
| 购物返豆计算结果 | admin.shoppingbeans | 发豆/扣豆台账明细（HBase+ACF 双写），含 base/addi/ext 分项 | ShoppingJpeasAccountGeneralServiceImpl.java:84-106 |
| 自营/POP 类目返豆比率 | admin.shoppingbeans | 一/二级类目比率+金额配置，OA 审批后生效 | SelfRatioAdminServiceImpl.java:86-182 |
| 购物返豆黑名单 | admin.shoppingbeans | SKU/店铺维度屏蔽返豆，两级缓存 | BlackListSoaServiceImpl.java:113-244 |
| 手动领取台账 | admin.shoppingbeans | 待领/已领/过期状态、领取有效期 | ShoppingBeansManualCollectServiceImpl.java:435-529 |
| 送积分规则配置（AwardConfig） | admin.shoppingbeans | 多维白/黑名单（SKU/采销岗/sendPay/订单类型，共 7 类）配置，本仓持久化增删改 + 命中检测；配置变更经 MQ 回灌本仓缓存 | 持久化 AwardConfigServiceImpl.java:94（saveOrUpdate→insert/updateById）,132（deleteByIds）；命中检测 AwardConfigServiceImpl.java:139-176 |
| 京豆多倍返活动规则（命中计算侧） | admin.shoppingbeans | 倍率/数量/金额比例三类规则命中计算 | OrderTaskWorkServiceImpl.java:955-1002 |

> **非本仓 SoT（下游持有）**：京豆账户余额、京豆有效期/过期、京豆收支流水 → 京豆运营平台（JPos）/ jifen-soa / marketingbeans。本仓仅为发放来源之一。[arch-analysis §10.1]

## 做什么（职责清单）

- **订单完成返豆计算（实返-计算）**：订单完成 MQ 入库去重 → 按 PIN 加分布式锁串行 → 订单维度校验（订单类型/支付渠道/发票/发货/BU 白名单）→ 商品维度校验（黑名单/京享值）→ 算比率 → 算基础豆 → PLUS 合并 → 算额外豆 → 算多倍返 → 退款剔除 → 落待发放任务表。`OrderTaskWorkServiceImpl.java:557-868`（handleTaskV2 主流程）
- **京豆发放（实返-派发）**：派发 Job 取待发放任务，限流后调京豆运营平台发放接口，成功写台账删任务，失败按开关即时还原或交守护 work。`OrderJpeasTaskWorkServiceImpl.java:344-378`；发放实现 `JposServiceImpl.java:180-273`
- **售后退款逆向扣豆**：退款 MQ 入库 → 校验提前退/重复扣/自营跳过 → 从发豆台账按豆类型聚合商家承担/平台承担/多倍返三部分 → 按件均摊算扣豆数 → 落扣豆任务；平台承担部分（仅 POP）发财智对账 MQ。`RefundTaskWorkServiceImpl.java:334-516`
- **购物车/订单预返京豆查询（JSF）**：购物车/商详调用，按多来源（大盘/品牌/PLUS/汽车/多倍返）并行预估返豆数。`ShoppingBeansManualCollectServiceImpl.java:116-241`（getPredictBeans）
- **商品赠豆（GiveList）独立发放**：独立 MQ + 独立豆池配置，按订单+商品维度发放。`JposServiceImpl.java:275-359`（giveListAwardJpeas）
- **手动领取京豆**：待领取列表/明细/批量领取/PIN 维度待领总数；按京享值定领取有效期天数；过期自动处理。`ShoppingBeansManualCollectServiceImpl.java:435-529`
- **黑名单管理与校验**：SKU/店铺维度屏蔽返豆，本地 Caffeine（30min）+ JIMDB 两级缓存，大数据分页（1000 桶）；预返与实返各有降级开关。`BlackListSoaServiceImpl.java:113-244`
- **自营/POP 返豆比率管理**：一/二级类目配置比率，自营与 POP 分库，含 OA 审批流与缓存同步。`SelfRatioAdminServiceImpl.java:86-182`；POP 比率变更 MQ `PopRatioMqListenerImpl`
- **京豆多倍返活动**：三种规则类型（倍率/数量/金额比例），区分采销活动（ps）与商家活动（merchant），命中后用独立豆池单独发放。`OrderTaskWorkServiceImpl.java:955-1002`
- **送积分规则配置（AwardConfig）命中检测**：多维白/黑名单（SKU 白/黑、采销岗白、sendPay 白/黑、订单类型白/黑，共 7 类）配置与命中检测，命中编排黑名单优先、白名单兜底。命中检测 `ShoppingBeansAwardConfigServiceImpl.java:111-138,180-213`；命中编排 `AwardConfigServiceImpl.java:139-176`
- **多积分类型发放/逆向扣除**：青绿/茅台/酒水/PLUS/黔货出山积分发放（incomeBeans）及强扣（enforceConsumeBeans）；减碳值按豆池动态查配置强扣。`JposServiceImpl.java:366-1196`
- **普票改增票返豆重算**：监听发票变更 MQ，查发豆/扣豆流水，重算并调整已发京豆。`JposServiceImpl.java:1489-1620`
- **成本核算台账（发豆/扣豆台账）**：按订单+SKU 维度记录明细，HBase 与 ACF 双写双读（ACF 优先、HBase 兜底）。`ShoppingJpeasAccountGeneralServiceImpl.java:84-106`

## 不做什么（边界）

- 不做京豆账户记账/余额/有效期/过期计算（委托京豆运营平台 JPos）[arch-analysis §10.1]
- 不做京豆余额查询的真值持有（本仓预返/查发豆数为计算结果，非账户余额）
- 不做青绿/茅台/酒水/减碳值/PLUS/黔货出山等积分的账户记账（本仓仅产生发放/强扣指令，记账在各积分域；这些与京豆是不同 pointsType、不同豆池）[arch-analysis §10.2]
- 不做财智对账、风控监控、订单中心、OCS、GMS、用户中心、京享值的实现（均为外部依赖系统，本仓为调用方）[arch-analysis §10.3]
- 不做发票变更系统的发票管理（普改增重算仅消费其变更消息，跨发票域联动）[arch-analysis §10.4]

## 在组织中的位置

- **上游（触发方 / MQ 生产方）**：订单中心（订单完成消息）、售后退款系统（退款消息）、POP 商家系统（POP 比率变更消息）、发票变更系统（普改增消息）、大数据（黑名单同步）、活动管理（多倍返活动/送积分配置同步）
- **上游（JSF 调入方）**：购物车/商详（预返查询）、营销/活动方（送积分配置、多倍返管理）
- **下游（被调方 / 我调用）**：
  - 京豆运营平台 JPos（`JingBeanJsfFacade` 发放/扣除/回滚/查流水）— 京豆账户真值持有方
  - 京豆活动规则查询 `ActivityRuleJsfFacade`（减碳值豆池动态配置）
  - 京豆逆向 `JingBeanReverseJsfFacade`
  - 订单中心 `OrderMiddlewareJSFService` / OCS `OrderCalculationQueryServiceJsf` / 售后 `IRefundQueryFacade`
  - 用户中心 `UserInfoExportService`（PLUS 标识）、京享值 `JoyvScoreExportService`、商品 `ProductRpc`（GMS）、返利 `RebateRpcBaseService`
- **下游（其他方式）**：财智对账 MQ、风控监控 MQ、HBase/ACF（台账）、JIMDB/Redis（锁/缓存/防重）、JSS（活动 SKU 文件）、OA 审批（JoySky）

## 三应用同仓结构

三应用共用 service/domain/dao，通过三个启动模块分别部署：[arch-analysis §2]

| 启动模块 | 应用 | 承载 |
|---------|------|------|
| shoppingbeans-web | admin 后台 | 比率/黑名单/活动后台管理（Velocity Action） |
| shoppingbeans-soa-web | soa 中间件 | 对外 JSF 服务（预返/手动领取/送积分配置/多倍返管理） |
| shoppingbeans-worker | worker 任务 | MQ 消费 + 定时 Job（计算/派发/退款/缓存刷新/守护） |

## 关联知识

- 接口契约 → api.md
- 事件契约（MQ） → events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
