---
schema_version: 1
id: THINKINGFACTORS-RULE-015
type: business-rule
title: thinking-factors · Top 10 因子关联对
domain: thinking-factors
tags:
- Top
- '10'
- 因子关联对
- thinking-factors
- thinking-factors:Top 10 因子关联对
summary: Top 10 因子关联对 以下关联对在 7 份 PRD 中频繁同时出现或逻辑上必须配对检查： 排名 关联对 关联原因 典型 PRD 场景 ------ -------- --------- ------------- 1 C1↔C4
  取整方式↔展示精度 计算取整和展示取整经常不同，必须同时确认 PRD-02：赠金有效…
confidence: tentative
source_refs:
- knowledge/domain/thinking-factors.md#Top 10 因子关联对
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: thinking-factors:Top 10 因子关联对
  legacy_type: section
  legacy_path: domain/thinking-factors.md
  legacy_line: 364
  legacy_end_line: 382
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: Top 10 因子关联对
  conclusion: Top 10 因子关联对 以下关联对在 7 份 PRD 中频繁同时出现或逻辑上必须配对检查： 排名 关联对 关联原因 典型 PRD 场景 ------ -------- --------- -------------
    1 C1↔C4 取整方式↔展示精度 计算取整和展示取整经常不同，必须同时确认 PRD-02：赠金有效…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors · Top 10 因子关联对

## 定义
Top 10 因子关联对 以下关联对在 7 份 PRD 中频繁同时出现或逻辑上必须配对检查： 排名 关联对 关联原因 典型 PRD 场景 ------ -------- --------- ------------- 1 C1↔C4 取整方式↔展示精度 计算取整和展示取整经常不同，必须同时确认 PRD-02：赠金有效…

## 结构
#### Top 10 因子关联对

以下关联对在 7 份 PRD 中频繁同时出现或逻辑上必须配对检查：

| 排名 | 关联对 | 关联原因 | 典型 PRD 场景 |
|------|--------|---------|-------------|
| 1 | **C1↔C4** 取整方式↔展示精度 | 计算取整和展示取整经常不同，必须同时确认 | PRD-02：赠金有效期按分钟维度计算（向下取整）+展示保留1位小数 |
| 2 | **S2↔P1** 比较方向↔值域范围 | "向上取最近"的选取方向受限于配置的区间上下限 | PRD-01：档位(本+赠)＞应付+n，向上取最近，区间上限1000 |
| 3 | **G1↔G2** 定义标准↔判定系统 | 新人定义决定了需要哪个系统的标签来判定 | PRD-07：E卡新人标从实时营销查，卡中台自己接 |
| 4 | **TR6↔F1** 调用方信息完整度↔屏蔽规则 | 信息不全时哪些屏蔽规则需要跳过 | PRD-02：商详弹层调用跳过支付方式/支付工具/虚拟资产校验 |
| 5 | **CROSS1↔MS3** 跨调用一致性↔策略切换 | 策略切换是跨调用不一致的主要原因 | PRD-01：首次进结算vs非首次进结算的逻辑差异 |
| 6 | **E3↔SM1** 回滚范围↔状态机完整性 | 回滚到哪一步取决于当前处于哪个中间状态 | PRD-05：先调激励预占→再调E卡下单→MQ同步 |
| 7 | **S4↔S5** 无匹配处理↔选取变体 | 级联降级型和比较选最优型的无匹配行为不同 | PRD-06：算法→固定→都不满足→不推 |
| 8 | **C5↔C6** 零值处理↔最小值约束 | 零值和极小值是相邻边界，处理逻辑经常一起定义 | PRD-06：赠金四舍五入为0→推1分购；PRD-04：赠金≤服务费→不推 |
| 9 | **VT1↔P1** 实体类型分叉↔值域范围 | 不同卡种的区间配置经常不同 | PRD-06：E卡[5,1000]新人区间 vs 购物卡[80,1000]区间 |
| 10 | **G5↔CROSS1** 分群边界case↔跨调用一致性 | 用户身份在跨调用间变化导致不一致 | 商详查新人标=新人→结算二次查变非新人→推荐档位变化 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/thinking-factors.md#Top 10 因子关联对` |
