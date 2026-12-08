---
schema_version: 1
id: COMMON-RULE-098
type: business-rule
title: thinking-factors-generic · 异常类因子
domain: common
tags:
- thinking-factors-generic
- 异常类因子
- E1
- E2
- E3
- E4
- E5
- E6
summary: 异常类因子
confidence: tentative
source_refs:
- common/knowledge/thinking-factors-generic.md#异常类因子
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-factors-generic.md#异常类因子
  legacy_type: section
  legacy_path: common/knowledge/thinking-factors-generic.md
  legacy_line: 171
  legacy_end_line: 194
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 异常类因子
  conclusion: 异常类因子
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors-generic · 异常类因子

## 定义
异常类因子

## 结构
#### 异常类因子

当 PRD 中出现"失败""异常""超时""降级"等概念时，逐项确认：

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| E1 | 返回什么 | 失败时返回错误码还是空？错误码分类（积分相关/库存相关/履约相关/其他）是否完整？ | 研发自行决定 |
| E2 | 是否静默降级 | 某步超时时静默回退（用户无感）还是提示"不可用"？ | 用户体验不一致 |
| E3 | 回滚范围 | 库存已占但积分扣减失败时：已占库存怎么办？提交后部分环节失败时：已预占资源是否释放？ | 数据不一致 |
| E4 | 对用户的影响 | 失败时用户看到什么提示？需要登录/实名但未满足时返回什么？ | 用户困惑 |
| E5 | 重试策略 | 调下游超时重试几次？间隔？最终超时后的降级行为？异步任务投递失败的重试策略？ | 无限重试或静默丢失 |
| E6 | 幂等要求 | 重复点击"兑换"是否安全？提交接口被重复调用会重复扣减吗？MQ重复消费会重复发放吗？幂等key用什么字段？ | 重复扣减/重复发放 |
| E7 | 降级开关 | 功能是否需要配降级开关？算法/推荐是否需要独立开关？各开关关闭后影响哪些链路？ | 故障时无法快速止损 |

> **💡 E3 理想示例**：如果 PM 写了会长这样 —— "兑换先预占库存再扣积分。若扣积分失败，需释放已预占库存；若扣积分成功但履约MQ同步失败，履约侧设补偿任务每5分钟重试，3次后人工介入；用户侧展示'兑换处理中'直到履约确认"。
> **💡 E6 理想示例**：如果 PM 写了会长这样 —— "兑换提交幂等key=pin+商品id+订单号；5分钟内重复提交相同幂等key返回首次结果（不重复扣减）；履约MQ消费端以'订单号+商品id'去重"。
> **💡 E7 理想示例**：如果 PM 写了会长这样 —— "推荐功能配总开关：关闭后不展示推荐楼层。算法推荐独立开关：关闭后回退规则推荐（用户无感）。各开关变更10秒内生效"。
>
> 🔗关联因子：E1↔E4（返回什么错误码决定用户看到什么提示），E3↔SM1（回滚范围取决于状态机当前中间状态），E5↔SM2（重试策略和异步超时同类），E6↔TR4（幂等key通常涉及新增透传字段）

> **E8（跨系统错误码语义白名单 ERRCODE-WHITELIST，产品级裁决放行vs阻断）见 `domains/finance/knowledge/thinking-factors.md`。**

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-factors-generic.md#异常类因子` |
