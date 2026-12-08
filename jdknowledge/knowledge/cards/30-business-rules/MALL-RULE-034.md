---
schema_version: 1
id: MALL-RULE-034
type: business-rule
title: 物流地址敏感字段加密存储+存量明文二阶段回填
domain: mall
tags:
- 物流地址敏感字段加密存储+存量明文二阶段回填
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: 兑换订单物流地址敏感字段改为加密存储（新增密文字段），存量明文地址二阶段回填——先仅加密写入不清明文，定时比对密文一致后再清除明文并补加密其他字段；管理后台支持全量/分库分表/单条回填和仅查询回显模式，地址隐私类需求需沿用该分阶段口径
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R030
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 46
  legacy_end_line: 46
  last_verified_basis: legacy_last_verified
  code_anchor: CompareAddressEncryptJob.execute
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-11-fin-point-mall
  conclusion: 兑换订单物流地址敏感字段改为加密存储（新增密文字段），存量明文地址二阶段回填——先仅加密写入不清明文，定时比对密文一致后再清除明文并补加密其他字段；管理后台支持全量/分库分表/单条回填和仅查询回显模式，地址隐私类需求需沿用该分阶段口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 物流地址敏感字段加密存储+存量明文二阶段回填

## 定义
兑换订单物流地址敏感字段改为加密存储（新增密文字段），存量明文地址二阶段回填——先仅加密写入不清明文，定时比对密文一致后再清除明文并补加密其他字段；管理后台支持全量/分库分表/单条回填和仅查询回显模式，地址隐私类需求需沿用该分阶段口径

## 结构
- [fin-point-mall-R030] `CompareAddressEncryptJob.execute`：兑换订单物流地址敏感字段改为加密存储（新增密文字段），存量明文地址二阶段回填——先仅加密写入不清明文，定时比对密文一致后再清除明文并补加密其他字段；管理后台支持全量/分库分表/单条回填和仅查询回显模式，地址隐私类需求需沿用该分阶段口径(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall` |
