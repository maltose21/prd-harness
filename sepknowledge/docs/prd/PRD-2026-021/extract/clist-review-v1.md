# Extract 清单审核报告 — PRD-2026-021 Round 1

> 由 sep-extract-reviewer（context:fork 独立上下文）出具。三阶段隔离 + jd-sep/fed.shop-brand 独立 codegraph 复核。
> 上游材料：extract/v1.md L3-7 的 PM 需求原文 4 点（无独立 answers.md）。

## Verdict: 有严重需回修（1 项严重 F1 + 3 项一般 F2/F3/F4 + 2 提醒 F5/F6）

核心：4 个改进点的 **gap 档判定全部准确**（点2 要改底层✓ 无漏现成能力，点1/3/4 配置展示档✓，对抗降级点3 方向正确）。无遗漏需求点、无越界。必须回修 F1（指定价格/0元单不创建促销，与点2 覆盖范围矛盾）。

## Findings

| ID | 维度 | 严重度 | 位置 | Finding | 代码来源 |
|----|-----|--------|------|---------|---------|
| F1 | D1 | **严重** | 点2 覆盖范围 | 清单称"自营erp/pop erp/指定价格活动…这些才创建促销"，但代码 `checkNeedSkipCreatePromotion` 对**指定价格订单、0元单、非ERP订单**都 return true **跳过建促销**。风控删除开关在指定价格/0元单活动上是**无促销可保护的空操作**。**已实锤属实**（见下）。 | `ActivityWareServiceImpl.java:735-751`（0元单:740 return true、非ERP:745、指定价格:748 return true）|
| F2 | D1 | 一般 | 点3 复用锚点 | 对抗把 `checkPrice`(:754) 当"已在做兑换价<京东价比较、复用即可"，但该函数校**划线价 linePrice**（报错文案"划线价不可低于京东前台价"）、且 `:860` **被注释未启用**。gap 档不变（frontPrice 确为提交前表单字段），但点3 是**新增**兑换价×0.8 校验、非复用现成 checkPrice。**已实锤属实**。 | `activityShopManage/index.vue:754-761`、`:860 注释`、`:825/1333 frontPrice`|
| F3 | D2/D3 | 一般 | 点3 第二入口 | 点3 覆盖"老版+兑换优惠价"，但改动点只给老版 `frontPrice`/`payAmountStr`。兑换优惠价入口(`sepDiscountedPrice`)用不同字段 `jdPrice`/`payAmount`、现有校验是"不可大于京东价"。第二入口 80% 校验口径未落。涉资损（防定价过低），只做一个入口=反作弊未堵。 | `sepDiscountedPrice/components/DPZYGood/index.vue:240-245`|
| F4 | D1 | 一般 | 点2 语义 | 需求"开启=允许其他人删"，但代码两个标志位：`promoOtherSourceDeletable` **恒"0"防删无条件**、`promoRiskSourceDeletable` 才受业务组门控。开关只控风控删还是也含其他来源删，需 design/PM 厘清。 | `PromotionManangerImpl.java:447-449`|
| F5 | D1 | 提醒 | 点3 边界 | `frontPrice` 默认 0，下柜商品京东价可能 0/-1（GE-1-1）。frontPrice≤0 时 `兑换价<frontPrice×0.8` 恒不触发、弹窗静默失效。draft 应明确 frontPrice≤0 处置。 | `:825`；`WareRightsServiceImpl.java:488`|
| F6 | D1 | 提醒 | 点2 存储复用 | 对抗称复用 ctlFlag 空闲位"零迁移"，但未逐位枚举确认有空闲位。design 落地前核实。 | `ActivityWareFlagBitEnum.java`|

## 强正信号（非 finding）
- 点2 存量坑排查主动识别"白名单外商品原默认可删、新默认改防删=行为变化"并交 design，遵循资损第一（默认关闭=防删=偏安全侧）。审核认可。

## Summary
- 需求点数 4/应有 4（漏 0）；gap 档 Match 4/4；越界 0；漏现成能力 0。
- 阶段2 分歧：主流程漏核 1（F1 指定价格建不建促销）+ 证据锚点分歧 2（F2/F3）。
- 回修项（严重，交 extract 出 v2）：F1；建议一并纠正 F2/F3/F4（交 draft/design 收敛）。

## 主流程复核结论（本轮已实锤 F1/F2）
- F1 实锤：`checkNeedSkipCreatePromotion` 四跳过条件（无订单类型/0元单/非ERP/指定价格）确认，仅真 ERP 订单+提单价<京东价才建促销。→ v2 改写点2 覆盖范围。
- F2 实锤：checkPrice 校 linePrice 且已注释；frontPrice 确为提交前表单字段。→ v2 纠正点3 为"新增校验"、锚点改 frontPrice。
