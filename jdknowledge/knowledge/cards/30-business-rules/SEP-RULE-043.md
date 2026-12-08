---
schema_version: 1
id: SEP-RULE-043
type: business-rule
title: 月/年限购取消回滚不受当日判断限制，与每日限购回滚口径不同
domain: sep
tags:
- 月/年限购取消回滚不受当日判断限制
- 与每日限购回滚口径不同
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 取消兑换回滚限购缓存时，每人每天限购仅在兑换当日回滚，而每月/每年限购不受当日判断限制，跨月/跨年仍会回滚到对应周期key，取消回滚类PRD需按限购类型分别写回滚口径
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R026
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 45
  legacy_end_line: 45
  last_verified_basis: legacy_last_verified
  code_anchor: LimitCacheRollBackHandler.activityLimitRollback
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: 取消兑换回滚限购缓存时，每人每天限购仅在兑换当日回滚，而每月/每年限购不受当日判断限制，跨月/跨年仍会回滚到对应周期key，取消回滚类PRD需按限购类型分别写回滚口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 月/年限购取消回滚不受当日判断限制，与每日限购回滚口径不同

## 定义
取消兑换回滚限购缓存时，每人每天限购仅在兑换当日回滚，而每月/每年限购不受当日判断限制，跨月/跨年仍会回滚到对应周期key，取消回滚类PRD需按限购类型分别写回滚口径

## 结构
- [jd-sep-R026] `LimitCacheRollBackHandler.activityLimitRollback`：取消兑换回滚限购缓存时，每人每天限购仅在兑换当日回滚，而每月/每年限购不受当日判断限制，跨月/跨年仍会回滚到对应周期key，取消回滚类PRD需按限购类型分别写回滚口径(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
