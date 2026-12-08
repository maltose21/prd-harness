---
schema_version: 1
id: SEP-RULE-046
type: business-rule
title: 补充执行结果页可按 Processing/Success/Fail…
domain: sep
tags:
- 补充执行结果页可按 Processing/Success/Fail 状态过滤
- 空值查全部
- 其他值显式报参数错误；SQL 总数与列表使用同一状态条件。
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
summary: 追加库存任务有独立执行结果分页查询接口（区别于只查未来待执行任务的任务列表接口），按商品、活动、活动商品、补充时间范围过滤，已撤销任务（yn=0）不在结果页显示，补充时间格式精确到秒；本次增量：补充执行结果页可按 Processing/Success/Fail
  状态过滤，空值查全部，其他值显式报参数错误；SQL 总数…
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R029
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 48
  legacy_end_line: 48
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityWareInventoryJobResultPageHandler.doProcess
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: 追加库存任务有独立执行结果分页查询接口（区别于只查未来待执行任务的任务列表接口），按商品、活动、活动商品、补充时间范围过滤，已撤销任务（yn=0）不在结果页显示，补充时间格式精确到秒；本次增量：补充执行结果页可按 Processing/Success/Fail
    状态过滤，空值查全部，其他值显式报参数错误；SQL 总数…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 补充执行结果页可按 Processing/Success/Fail…

## 定义
追加库存任务有独立执行结果分页查询接口（区别于只查未来待执行任务的任务列表接口），按商品、活动、活动商品、补充时间范围过滤，已撤销任务（yn=0）不在结果页显示，补充时间格式精确到秒；本次增量：补充执行结果页可按 Processing/Success/Fail 状态过滤，空值查全部，其他值显式报参数错误；SQL 总数…

## 结构
- [jd-sep-R029] `ActivityWareInventoryJobResultPageHandler.doProcess`：追加库存任务有独立执行结果分页查询接口（区别于只查未来待执行任务的任务列表接口），按商品、活动、活动商品、补充时间范围过滤，已撤销任务（yn=0）不在结果页显示，补充时间格式精确到秒；本次增量：补充执行结果页可按 Processing/Success/Fail 状态过滤，空值查全部，其他值显式报参数错误；SQL 总数与列表使用同一状态条件。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareInventoryJobResultPageHandler.java:99#ActivityWareInventoryJobResultPageHandler.checkStatus；jd-sep:jd-sep-dao/src/main/resources/mappers/ActivitySupplementRecordMapper.xml:323#ActivitySupplementRecordMapper.resultPage,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
