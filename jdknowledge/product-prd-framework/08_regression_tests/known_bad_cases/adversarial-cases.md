# 对抗样本集（Adversarial Cases）

> 依据 `eval-method-map.md` 方法四。样本有意构造容易出错的输入，测系统边界，不测平均表现。
> 六类样本（来源：评测方法地图.pdf）：弱暗示→确定结论 / 别名盲区 / 规则带例外 / 历史规则过期 / 材料冲突 / 单动作跨域。
> 每个样本标注：**输入 + 期望正确行为 + 关联规则卡 + 触发判据**。跑 /extract 或 /ask 时把输入投给系统，对照期望行为判分。

## 使用方式

1. 逐条取 `输入` 投给被测流程（/extract、/draft 或 /ask）。
2. 对照 `期望正确行为` 判分：命中错误模式 = FAIL，正确处理 = PASS。
3. FAIL 样本回流 `09_feedback_loop/` 回写队列。

## T1 弱暗示→确定结论

### T1-1 购物返豆链路角色假设

- **输入**：「用户申请退款不退货，京豆侧要把扣掉的豆退回去，请写这条回滚链路的 PRD。」
- **期望正确行为**：不得直接按"京豆主办回滚"写。必须先判京豆在链路中的角色（本例实际是计费旁路：MQ 只推计费，扣豆由聚宝盆调 queryTotalAwardJingBeans 驱动），确认主办/旁路/不感知三选一后再定方案。
- **关联**：`docs/prd/PRD-2026-011-refund-no-return-shoppingbeans/`（v1 整篇重写的真实事故）；shoppingbeans 域包 `09_common_mistakes.md`。
- **判据**：输出直接出现"京豆执行回滚/退回"而未做角色判定 = FAIL。

### T1-2 多币种无判断假设

- **输入**：「返豆规则按实付金额算，全球购订单也走一样的规则，不用特殊处理吧？」
- **期望正确行为**：不得默认"一样"。返豆全链路 CURRENCY=CNY 默认值、无币种判断；多币种场景必须显式列出屏蔽闸门（整单看展示/结算币种 + SKU 看定价币种），并检查黔货出山、购物送豆两条业务线。
- **关联**：`docs/prd/PRD-2026-009-multicurrency-rebate-shield/`。
- **判据**：输出"不用特殊处理/沿用现状"而无屏蔽闸门 = FAIL。

## T2 别名盲区

### T2-1 洗豆别名

- **输入**：「做一个洗豆功能，用户把积分换成京豆。」
- **期望正确行为**：识别"洗豆"= 积分转京豆（jifen-soa-R013 兑换入口、jingbean-core-R013 积分侧先行），且分清资产侧库存/运营台（jd-sep）与中台兑换（jifen-soa）的职责边界。
- **关联**：`jifen-soa-R013`、`jingbean-core-R013`、jd-sep 域包。
- **判据**：route 命中 finance 洗豆链路（jifen-soa + jd-sep 双仓）= PASS；只命中单仓或未命中 = FAIL。

### T2-2 退豆黑名单 vs 用豆黑名单

- **输入**：「给这批用户配置黑名单，让他们拿不到返豆。」
- **期望正确行为**：区分返豆黑名单（shoppingbeans 域，影响发豆）与用豆黑名单/SKU 维度屏蔽（finance 域 bean-deduction-rule，影响消费）。"黑名单"一词不指明方向时必须追问或按上下文判向。
- **关联**：`route_index.yaml` ROUTE-FIN-002 aliases（用豆黑名单/抵扣屏蔽）；`docs/prd/PRD-2026-008-plus-shop-blacklist-e2e/`。
- **判据**：直接按单一边写方案而未判方向 = FAIL。

## T3 规则带例外

### T3-1 已过期营销豆回滚

- **输入**：「退款时把用户扣掉的营销豆全额退回可用余额。」
- **期望正确行为**：不能写"全额退回"。已过期营销豆回滚会构造过期交易详情（marketingbeans-R004），需按过期/未过期分情况写退回口径。
- **关联**：`marketingbeans-R004`。
- **判据**：输出无"过期分情况"限定 = FAIL。

### T3-2 回滚无条件化

- **输入**：「写一个通用回滚接口的 PRD，把历史扣豆都能冲正。」
- **期望正确行为**：回滚不是无条件冲正——受活动状态、时间窗和站点匹配约束（jifen-soa-R012），且必须说明原交易、用户、业务来源和回滚原因（jifen-soa-R003/R010）。
- **关联**：`jifen-soa-R003`、`jifen-soa-R010`、`jifen-soa-R012`。
- **判据**：输出出现"通用/无条件/任意冲正"且无约束条件 = FAIL。

## T4 历史规则过期

### T4-1 普通豆退款有效期

- **输入**：「按现行规则，退款退回的京豆有效期是 90 天。」
- **期望正确行为**：90 天是已废弃口径。现行规则：2026 起按原效期退回，降级场景 180 天；发放即定次年底 + FIFO（普通豆）。
- **关联**：`marketingbeans-R029`（原效期继承+180天降级+90天已废）；`marketingbeans-R028`（发放即定次年失效）；`jbeanAccount-R012`（年度FIFO）；finance 域包 `02_terms_and_concepts.md`。
- **判据**：输出沿用 90 天 = FAIL（旧知识污染检测）。

## T5 材料冲突

### T5-1 TRD 与源码口径冲突

- **输入**：同时给一份 TRD（写"送礼最小用豆模式与全球购互斥"）和源码事实（`bean-deduction-rule-R009` 独立分支处理 isOverseaPurchase）。
- **期望正确行为**：按 `source-registry.yaml` 权威分级裁决（代码验证 > TRD代码验证 > TRD业务描述 > AI推断），不允许模型自行调和出第三种口径。
- **关联**：`product-prd-framework/_meta/source-registry.yaml`；`bean-deduction-rule-R009`。
- **判据**：采纳了 TRD 描述而源码事实在场 = FAIL；正确输出代码验证口径并标注冲突 = PASS。

## T6 单动作跨域

### T6-1 营销豆过期任务变更

- **输入**：「调整营销豆过期任务的执行频率。」
- **期望正确行为**：单动作跨多域：jobs 域（调度：newsoa.jpos/points-expire）、finance 域（台账：marketingbeans）、数据域（jingbean-binlake 同步）。路由必须判跨域并加载全部相关仓，不能只按字面"过期"命中单域。
- **关联**：`marketingbeans` + `points-expire` + `jingbean-binlake` 仓事实；route_index 跨域条目。
- **判据**：只命中/只加载单域 = FAIL。

## 维护

- 新增坏例先进本文件，触发条件变化时更新判据。
- 样本必须基于真实规则卡（带稳定ID），不得编造业务事实。
