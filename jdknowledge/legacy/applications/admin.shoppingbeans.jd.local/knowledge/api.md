# admin.shoppingbeans.jd.local 接口契约（api）

> 单应用真实接口事实层。来源：docs/training/arch-analysis/19-admin_shoppingbeans_jd_local.md（§3/§7）+ soa-web/worker spring-config-jsf.xml + 源码 file:line 验证。
> 技术名仅作 file:line 证据出现，供内部验证；PRD 输出用业务语言。

## 核心 Service 入口（对外 JSF provider，soa-web 暴露）

> spring-config-jsf.xml:17-97（soa-web）

| 入口（JSF provider） | 职责 | 关联规则 |
|------|------|---------|
| ShoppingBeansRpcService | 预返查询 / 查发豆数 | BR-SHOP-034 |
| ShoppingBeansManualCollectService | 手动领取（列表/明细/批量领取/待领总数）+ 预返 | BR-SHOP-030, BR-SHOP-034 |
| ShoppingBeansSelfService | 自调用（手动领取过期处理 / 订单任务） | BR-SHOP-031 |
| ShoppingBeansAwardConfigService | 送积分规则配置与命中检测 | BR-SHOP-041 |
| ShoppingBeansRebateService | 京豆多倍返活动管理 | BR-SHOP-025, BR-SHOP-026 |
| ShoppingJingBensService | 京豆查询/服务 | — |
| RefundJingBeanJsfFacade | 退款京豆查询 | BR-SHOP-019 |
| BlackListSoaService | 黑名单查询/校验（内部 soa） | BR-SHOP-027, BR-SHOP-028 |

> Worker 应用无对外 JSF，仅 MQ 消费 + 定时 Job（见 events.md）；admin 后台为 Velocity Action 页面（比率/黑名单/活动管理）。

## 订单完成返豆主流程调用链（实返）

> OrderTaskWorkServiceImpl.java:557-868（handleTaskV2）

```
订单完成 MQ（topic ODC_L_nn / OrderCompleteV2MqListener）
  → 入库去重（OrderMqWorkServiceImpl：HBase+ACF 双写防重表、双读校验）  [BR-SHOP-002]
  → orgId=0 校验（开关控制，丢弃）  [BR-SHOP-001]
  → 计算 Job 取任务，按 PIN 加分布式锁串行  [BR-SHOP-003]
  → 订单维度校验链：订单类型 + 支付渠道(sendPay) + 发货信息 + 发票类型  [BR-SHOP-04/05]
  → BU 白名单校验（仅白名单 BU 发豆，无站点 bu=-1 不发）  [BR-SHOP-006]
  → 商品维度校验：黑名单(SKU/店铺) + 京享值阈值  [BR-SHOP-007]
  → 算比率（自营/POP 类目比率，未配置用兜底）  [BR-SHOP-011/12/13/14]
  → 算基础豆 = 优惠后SKU金额 × 送豆比例 × 100，向下取整  [BR-SHOP-008]
      门槛/上限校验  [BR-SHOP-009/10]
  → PLUS 合并（userMark 判 PLUS，走流水合并扩展点）  [BR-SHOP-029]
  → 算额外豆 + 算多倍返（命中独立豆池）  [BR-SHOP-025/26]
  → 退款剔除（订单完成前已退款商品按件均摊剔除）  [BR-SHOP-018]
  → 返豆价值监控（占实付比超阈值报警+抛异常）  [BR-SHOP-017]
  → 落待发放任务表（OrderJpeasTask）
  → 派发 Job（OrderJpeasTaskWorkServiceImpl:344-378）取任务，限流后调发放接口  [BR-SHOP-015/16]
      成功 → 写台账 + 删任务；失败 → 即时还原 / 交守护 work
```

## 售后退款逆向扣豆调用链

> RefundTaskWorkServiceImpl.java:334-516

```
退款 MQ（topic RefundFinishMessage / OrderRefundMqListenerImpl，仅退款 businessType 命中才处理）
  → 入库（RefundMqTask）
  → 退款计算 Job：
      校验重复扣（命中人工标记重复订单→置 99 不扣）  [BR-SHOP-023]
      校验提前退（退款时间早于订单完成→丢弃）  [BR-SHOP-020]
      自营 SKU 跳过（自营返豆成本不逆向）  [BR-SHOP-022]
  → 从发豆台账按豆类型聚合：商家承担(base/addi) + 平台承担(ext) + 多倍返  [BR-SHOP-021]
  → 按件均摊算扣豆数 = 发放豆数 / 发放商品数 × 退货商品数（除法后置，整数运算）  [BR-SHOP-019]
  → 落扣豆任务（RefundJpeasTask）
  → 平台承担部分（仅 POP）发财智对账 MQ  [BR-SHOP-021]
  → 同步更新手动领取台账（待领可扣减/已过期写过期账/已领取抛异常）  [BR-SHOP-031]
```

## 预返查询调用链（购物车/商详）

> ShoppingBeansManualCollectServiceImpl.java:116-241（getPredictBeans）

```
购物车/商详 JSF 调入
  → 预返接口降级开关校验（关→返0，code 1111）  [BR-SHOP-034]
  → 订单类型/渠道校验
  → 多来源并行预估（大盘/品牌/PLUS/汽车/多倍返）
  → 单SKU优惠后价≤0 不返豆
  → 返回预估返豆数
```

## 核心入参/出参（业务语言）

| 流程 | 核心入参 | 核心出参 |
|------|---------|---------|
| 订单完成返豆计算 | 订单号 + 用户标识(pin) + 订单完整信息（SKU 列表/金额/支付渠道/发货/发票/机构号） | 待发放任务（按 SKU+豆类型的应返豆数） |
| 京豆发放（派发） | 待发放任务（订单号+SKU+豆类型+豆数+用户标识） | 发放成功/失败；成功写台账 |
| 售后退款扣豆 | 退货单号(backId) + 用户标识 + 退货商品与件数 | 扣豆任务（按 SKU 的应扣豆数+承担方拆分） |
| 预返查询 | 用户标识 + 商品列表（SKU/金额/类目） | 各来源预估返豆数合计 |
| 手动领取 | 用户标识 + 订单号（批量领取时为订单列表） | 领取结果 + 实际到账豆数 |

## 跨系统接口（收）

> 我作为被调方 / MQ 消费方。详见 events.md（MQ）。

| 调用方 | 入口 | 场景 | 来源 |
|--------|------|------|------|
| 购物车/商详 | ShoppingBeansRpcService / ShoppingBeansManualCollectService | 预返京豆查询 | spring-config-jsf.xml:17-97 |
| 营销/活动方 | ShoppingBeansAwardConfigService / ShoppingBeansRebateService | 送积分配置/多倍返管理 | spring-config-jsf.xml |
| 自身(worker) | ShoppingBeansSelfService | 手动领取过期/订单任务自调用 | worker jsf:85 |

## 跨系统接口（发）

> 我作为调用方（JSF consumer，spring-config-jsf.xml）。[arch-analysis §7]

| 被调方系统 | 接口 | 场景 | 来源 |
|-----------|------|------|------|
| 京豆运营平台（JPos） | JingBeanJsfFacade（发放/扣除/回滚/查流水；jingBeanJsfFacade 主、cfbJingBeanJsfFacade 财付通别名） | 京豆发放/强扣/普改增重算 | JposServiceImpl 全量；spring-config-jsf.xml |
| 京豆活动规则 | ActivityRuleJsfFacade | 减碳值豆池动态配置 | JposServiceImpl.java:1345 |
| 京豆逆向 | JingBeanReverseJsfFacade | 逆向查询 | spring-config-jsf.xml:53 |
| 订单中心 | OrderMiddlewareJSFService / OrderMiddlewareCBDExport | 取订单/pin/orgId | spring-config-jsf.xml |
| 订单计算（OCS） | OrderCalculationQueryServiceJsf | 取 SKU 金额 | worker jsf:32 |
| 售后退款 | IRefundQueryFacade / RefundOrderService | 计算时校验提前退 | spring-config-jsf.xml |
| 用户中心 | UserInfoExportService / UserDataExportService | userMark/PLUS 标识 | spring-config-jsf.xml |
| 京享值 | JoyvScoreExportService | 手动领取有效期天数 getDays | OrderTaskWorkServiceImpl.java:755-765 |
| 商品（GMS） | ProductRpc | 取类目/venderId | spring-config-jsf.xml |
| 返利 | RebateRpcBaseService | 返利相关 | spring-config-jsf.xml |

## 关联知识

- 业务规则（权威）→ business-rules.md
- 事件契约 → events.md
- 数据模型与状态机 → data-model.md
- 职责边界 → responsibilities.md
