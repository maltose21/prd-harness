---
schema_version: 1
id: COMMON-RULE-097
type: business-rule
title: thinking-factors-generic · 透传类因子
domain: common
tags:
- thinking-factors-generic
- 透传类因子
- E1
- G2
- M8
- T4
- TR1
- TR2
summary: 透传类因子
confidence: tentative
source_refs:
- common/knowledge/thinking-factors-generic.md#透传类因子
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-factors-generic.md#透传类因子
  legacy_type: section
  legacy_path: common/knowledge/thinking-factors-generic.md
  legacy_line: 148
  legacy_end_line: 170
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 透传类因子
  conclusion: 透传类因子
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors-generic · 透传类因子

## 定义
透传类因子

## 结构
#### 透传类因子

当 PRD 中出现"透传""传递""返回""携带"等概念时，逐项确认：

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| TR1 | 透传 vs 加工 | 字段是上游直接返回还是积分商城做加工后返回？判定结果是透传上游还是自己判断？ | 数据责任不清 |
| TR2 | 来源系统 | 积分从积分系统、价格从活动配置、商品信息从商品中心——每个字段来源是否明确？涉及新老架构时落哪个仓库？（注：库存是积分商城自管资产，走 STK 族非外部透传）| 研发不知道找谁要 |
| TR3 | 缺值处理 | 上游没返回某字段时怎么办？超时没返回时怎么办？每个上游缺值是否都有降级方案？ | 空指针/展示异常 |
| TR4 | 新增字段 | 新增标识字段会影响现有协议吗？上游是否都能传？ | 接口不兼容 |
| TR5 | 新老接口兼容 | 能力从老架构切到新架构后，旧接口是否保留？调用方何时迁移？过渡期两接口并存怎么处理？ | 调用方不知该用哪个接口 |
| TR6 | 调用方信息完整度 | 商详调用时拿不到哪些信息，需要跳过哪些校验？多次调用的校验范围差异？ | 调用方传空值导致校验报错 |
| TR7 | 下发字段差异化 | 不同场景/不同类型返回的字段集合差异是否明确？ | 前端拿到意外的空字段 |

> **💡 TR2 理想示例**：如果 PM 写了会长这样 —— "返回字段来源：积分价→活动配置(jd-sep加工)，商品信息→商品中心(透传)，库存→积分商城自管(走STK族,jd-sep为主+fin-point-mall分片缓存)，组装后统一返回"。
> **💡 TR5 理想示例**（积分商城新老架构迁移高频）：如果 PM 写了会长这样 —— "兑换能力从 jd-sep 迁至 fin-point-mall 后，jd-sep 旧接口保留 2 个版本周期，调用方按灰度逐步迁移，过渡期双接口结果需一致性校验"。
>
> 🔗关联因子：TR1↔T4（透传vs加工决定换算精度由谁负责），TR3↔E1（缺值处理和异常返回同类），TR2↔G2（判定系统和来源系统同类），TR5↔M8（新老接口兼容是新旧对照的接口版）

> **TR8-10（下游传标 PASS-FLAG：运费标/免邮减免标/出库渠道标/设备标）见 `domains/finance/knowledge/thinking-factors.md`。**

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-factors-generic.md#透传类因子` |
