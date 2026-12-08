# corrections-v2-pending — 待并入 v3 的修正

> 本文件记录 **v2 落盘之后** 新发现的问题，**尚未改入 `draft/v2.md`**。
> 为什么不直接改 v2：第 2 轮独立 Reviewer 正在以 `v2.md` 为靶子审核，中途改稿会让它的行号与判定失效。本轮修正统一进 v3。
> 来源：主流程自查（闭合 `v2.reasoning.md` 第零节自承的取证缺口）。日期：2026-11-24。

---

## P-01 §3.4「下游 ERP 订单号」写成了单一字段，实际有两个承载字段 —— 【严重·字段级规格】

### 怎么发现的

`v2.reasoning.md` 第零节我自承了一个取证缺口：*"未覆盖新架构 fin-point-mall 侧是否另有回写路径"*。本轮把这一跳补上，结果不止发现了第四处回写点，而是发现**我对这个字段的建模本身是错的**。

### 独立取证

1. **「是否产生京东 ERP 订单」是活动级的下单类型配置，不是权益类型的属性**
   - 新架构：`OrderTypeEnum` = `ERP(1,"京东ERP订单")` / `SEP(2,"积分商城内部订单")` / `ERP_SEP(3)`（`~/jd-repos/fin-point-mall/.../domain/enums/OrderTypeEnum.java:13-22`）
   - 老架构同样有这套概念，且细分到 `OrderSubTypeEnum` 的 `ERP_POP` / `ERP_SELF`（`~/jd-repos/jd-sep/jd-sep-domain/.../enums/OrderSubTypeEnum.java:55、74`）
   - **关键**：SKU 类型明确参与 ERP 订单校验链 —— `ExchangeWareTypeEnum.isSku(...) && isErpOrder` 用于运费/税费校验（`~/jd-repos/fin-point-mall/.../checkhandler/submit/impl/FreightCheckHandler.java:67`），另有 ERP 订单黑名单省份、混合支付校验（`AreaCheckHandler.java:77-87`、`MixPayCheckHandler.java:85`）

2. **下游订单号在兑换单上有两个承载字段，语义不同**
   - 专门的「下游 ERP 订单号」字段：回写点三处 —— 京东自营实物 / 权益中心 / 权益中心虚拟品卡 的下单任务（`~/jd-repos/jd-sep/jd-sep-service/.../task/processor/handler/SubmitVopOrderHandler.java:140`、`SubmitRightsOrderHandler.java:137`、`SubmitRightsVirtualOrderHandler.java:149`）
   - 「业务单号」字段：走京东 ERP 下单的超时策略里直接写入订单号（`~/jd-repos/jd-sep/jd-sep-service/.../exchange/impl/JdErpExchangeTimeoutStrategy.java:101`）、支付回调里写入订单号（`jd-sep-web-soa/.../controller/pay/PayController.java:92`）
   - ⚠️ **但同一个「业务单号」字段在券类上放的是券码串**，不是订单号（`CmcCouponServiceImpl.java:276-281`、`PayCouponServiceImpl.java:330` 用 `buildBusinessOrderId(券码串, 商品类型, 券类目)` 拼装）

### v2 错在哪（两处）

| v2.md 位置 | 原文 | 问题 |
|---|---|---|
| §3.4 规则"下游 ERP 订单号的实际有值范围" | "该字段只在兑换产生过下游下单动作时回写，现状共三类会写入…⚠️ 这意味着「京东商品」「商羚实物」「积理商品」等其他实物类**现状没有**下游 ERP 订单号" | ❌ **过度推广**。京东商品（SKU）在下单类型配置为 ERP 时**会产生真实京东订单**，订单号落在「业务单号」字段。不能断言"现状没有" |
| §3.4 字段来源表 | "下游 ERP 订单号｜兑换单自身**已有的字段**（有值即取，不需新增写入）｜透传" | ❌ **字段级规格不足**。把两个承载字段当成一个，没定"取哪个、两个都有时取哪个、券类的业务单号不得误当订单号" |

### 这次又是同一个形态

HANDOFF 记的教训是"每一轮自我修正都会制造新的盲区信心"。本条是该形态的**第四次复现，且这次是我自己犯的**：

- v1 写"**SKU 类**才带 ERP 订单号" → 错
- corrections.md 修成"**实物类**才带" → 错得范围更大（我在 v2 抓出了这条）
- 我在 v2 修成"按字段有无值展示 + **三类才有值**" → 核心规则对，但附带的范围断言又错了，而且**把两个字段当成一个**
- 共同根因：每次都在"哪些类型有订单号"这个**错误的问题框架**里打转。正确的问题是"**下游订单号这件事由什么决定**"——答案是**下单类型配置**（ERP / SEP），而不是权益类型

### v3 修复动作

1. §3.4 字段来源表把「下游 ERP 订单号」一行拆开，明确**两个来源字段**，并写死取值优先级与互斥规则
2. 删除"京东商品/商羚实物/积理商品现状没有下游订单号"这句断言
3. 规则里把判定依据从"字段有无值"升级为"**该兑换的下单类型是否为京东 ERP 订单 + 对应承载字段是否有值**"；**券类的「业务单号」承载券码串，禁止当订单号展示**（这是会让客服拿着券码去订单系统查的真实误导）
4. 新增 [研发] 项：两个承载字段的取值优先级、以及新老两条链路写入是否一致，须研发确认
5. 验收 #31 重写：除原四类外，**补一条"下单类型为 ERP 的 SKU 类兑换"**，预期可见订单号；再补一条"券类兑换"，预期**不把券码串展示为订单号**
6. `v2.reasoning.md` 第零节的"自知取证缺口"改为已闭合，并把本条作为第四次复现记入

---

## P-02 §0.6 伊藤自查结论的依据需要降级 —— 【一般】

v2 §0.6 写伊藤归入实物的依据含"有独立的库存预占/归还链路 → 直充形态不会有库存预占"。
核查：库存预占判定 `isPreWareStock` 的范围是"自定义类商品 + 优惠券"（`~/jd-repos/jd-sep/jd-sep-domain/.../enums/ExchangeWareTypeEnum.java:382-387`），而伊藤属自定义类 —— 也就是说**虚拟勋章、NFT、京豆等被我归入"直充"的类型同样在预占范围内**。
→ "直充形态不会有库存预占"这句**不成立**，不能作为伊藤归实物的判据。伊藤归实物仍可成立（有销售价 + 可取消 + 到店提货形态），但该条理由须删除，归类强度维持 ⚠️[推断]。

---

## 待办

- [ ] 等第 2 轮 Review 报告落盘后，与其 findings 合并成 v3 修复清单
- [ ] 观察 Reviewer 是否**独立抓到 P-01**（它的任务书里 B 项点名要查这一跳）。抓到 → 说明闸门有效；没抓到 → 说明"订单号范围"这个点连续四轮都没被独立验证住，须在 metrics 里记为高复发风险点
- [ ] P-01/P-02 并入 v3 后，同步更新 `process/gap-evidence` 与 `process/metrics.md`
