# 改造点质量分 · PRD-2026-011

> **判定和扣分均可人工修改后重算**:改 changepoints.json 里对应项(状态/依据/attribution/verdict),重跑 score.py 即可。分不是黑箱——每一分都在下方依据表里有对应行。
> 权重来源:`/Users/cuizhaoming1/.claude/skills/prd-changepoint-scorer/scripts/weights.json`(可调,改完重算)。评分口径:**只看改造点对/错/漏/多余,不含任何文本采纳率**。

## 总分

| 项 | 值 |
|---|---|
| **产物侧净分** | **23**(做对赚 42.86 − 救援费 20 − 终版缺陷 0;主分基座,合并层减②过程噪声得净提效分) |
| **改造点质量分** | **100 / 100** |
| AI 被扣总分 | 0 |
| 评估模式 | **降级:无独立初版,仅评终版改造点本身**(不评初版→终版演进) |
| 大改造点数 | 7 |
| 需人工核 | 1 条 |
| 输入不足(不扣AI) | 1 条 |
| 复核状态 | ⏳ 含 AI 初判项,**最终分以人复核后为准** |

## 依据表(逐条,可改后重算)

| 改造点 | 大/细 | 状态 | 演进 | 扣分 | 依据 | 置信 | 复核 |
|---|---|---|---|---|---|---|---|
| 退款完成消息(MQ)新增识别 fromSource=31(退款不退货) | 大 | 对 | 一次做对 | 0 | 终版 §1/§2 需求范围第一条。源码核:OrderRefundMqListenerImpl.java:77 现状只按 businessType 白名单过滤(DuccWorkerConfig.isRefundBusinessType),RefundInfo.java 无 fromSource 字段——'新增识别3… | high | AI初判 |
| &nbsp;&nbsp;└ 现状只消费 1、2、18、19 四种来源类型(背景事实陈述) | 细 | 对 | — | 0 | sources/01-chat-refund-no-return.md 马存超原话: '咱们接退款消息时看的是 refundFromSource，我们现在只消费 1、2、18、19 这四种类型'。终版 §1 陈述与此一致。 | high | AI初判 |
| &nbsp;&nbsp;└ 实际退款数量 n 沿用现状数量字段(skuNum)承载,消息不新增字段 | 细 | 对 | PM后补 | 0 | PM 2026-09-21 二次确认原话: '字段都没变'。代码: OrderRefundMqListenerImpl.java:90 现状解析 wareNumber→skuNum。终版 §2 不做'消息字段不新增'与 PM 确认一致。 演进=pm_added: 该边界系 AI 首轮提问(C015)后 PM 给的… | high | 已人核 |
| 识别 31 后按实际退款数量 n 推计费消息(供 POP 财务对账) | 大 | 对 | 后来改对 | 0 | 终版 §2 需求范围。PM 09-21 05:48 纠错第3条: '核心就是要识别 31，当 31 退 n 件的时候按 n 件来推计费'——终版与此完全一致。代码侧计费链存在: RefundAccountTaskWorkServiceImpl.sendDeductMqMessage 推 jingbean_bill… | high | AI初判 |
| &nbsp;&nbsp;└ 计费数量随退款件数 n(不摊薄不聚合) | 细 | 对 | — | 0 | PM 原话'当 31 退 n 件的时候按 n 件来推计费'。终版'按实际退款数量 n 推计费消息'。计费 num 与扣豆数联动的机制在代码里成立(sendDeductMqMessage num=JpeasNum)。标 medium: 终版未明写'计费数量=n'的计算口径,只写了推送动作。 | medium | AI初判 |
| MQ 在京豆侧只负责推计费、不触发扣豆;扣豆由退款侧调用驱动 | 大 | 对 | 后来改对 | 0 | PM 2026-09-22 打回原话: '这个只负责推计费，而不是 mq 触发任务扣豆，扣豆是退款来调的'。终版 §1 末句+§2 不做第一条与 PM 口径一致。代码佐证: 扣豆数由聚宝盆调 queryTotalAwardJingBeans(RefundJingBeanJsfFacadeServiceImpl.j… | high | 已人核 |
| 聚宝盆查应退豆接口不改(queryTotalAwardJingBeans 按 type 查,不感知退款来源类型) | 大 | 对 | 一次做对 | 0 | PM 09-21 05:54: '按你路 2 应退豆没有感知类型对吧？所以扣豆只要符合现状就可以了'。代码: RefundJingBeanJsfFacadeServiceImpl.java:117 签名 queryTotalAwardJingBeans(pin,orderId,type),全文无 fromSour… | high | 已人核 |
| B 商城不适配(业务不支持) | 大 | 对 | 一次做对 | 0 | sources/01-chat-refund-no-return.md 罗姗原话: 'B商城非主站的，业务不支持'。终版 §2 保留此排除项,与输入一致。 演进=once_right: 输入原话直接给出,初版即正确保留。 | high | AI初判 |
| 存量来源类型(2=退货)的既有处理不受影响/不改动 | 大 | 需人工核 | — | 0 | 终版未明确写'存量类型不受影响'的回归约束(v3 曾有验收5'不误伤存量2/18/19',PM 手删后此信息不再在终版)。需求侧: PM 09-21 05:48 纠错第1条'存量未2要么不写要么写全'——PM 选择了'不写'。判 needs_human: 新增31识别是否天然不影响存量类型(白名单加值 vs 改过… | medium | AI初判 |
| 多次退款场景的重复消息屏蔽/提前退保护沿用现状 | 大 | 漏 | — | 0(输入不足) | 上游需求明说'一个 skuuid 支持多次退款'(sources/01 L7),多次退款下消息重复/部分退款场景的重复屏蔽是合理关注点;代码有现状机制(RefundTaskWorkServiceImpl 重复订单屏蔽+提前退丢弃)。但 PM 09-22 手删 v3 的风险表(含重复消息/提前退风险)与验收标准,明… | medium | AI初判 |

## 需人工核(AI 判不了,未计入扣分)

- **存量来源类型(2=退货)的既有处理不受影响/不改动**(大):终版未明确写'存量类型不受影响'的回归约束(v3 曾有验收5'不误伤存量2/18/19',PM 手删后此信息不再在终版)。需求侧: PM 09-21 05:48 纠错第1条'存量未2要么不写要么写全'——PM 选择了'不写'。判 needs_human: 新增31识别是否天然不影响存量类型(白名单加值 vs 改过滤逻辑)属实现细节,产品层 PM 已拍'不写',无法从终版+代码判漏与否,缺 PM 复核确认'是否需要回归项'。

## 输入不足(原始需求没提,漏了不扣 AI → 接归因)

- **多次退款场景的重复消息屏蔽/提前退保护沿用现状**:上游需求明说'一个 skuuid 支持多次退款'(sources/01 L7),多次退款下消息重复/部分退款场景的重复屏蔽是合理关注点;代码有现状机制(RefundTaskWorkServiceImpl 重复订单屏蔽+提前退丢弃)。但 PM 09-22 手删 v3 的风险表(含重复消息/提前退风险)与验收标准,明示'PRD 只要说明核心内容就够了'——PM 拍板不要这些章节。判 input_gap 不扣 AI: 这是 PM 对 PRD 粒度的主动裁剪,不是 AI 该做没做。
