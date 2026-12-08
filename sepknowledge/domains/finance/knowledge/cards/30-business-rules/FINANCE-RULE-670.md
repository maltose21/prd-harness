---
schema_version: 1
id: FINANCE-RULE-670
type: business-rule
title: thinking-model-checklist · PM 系统性…
domain: finance
tags:
- thinking-model-checklist
- PM 系统性盲区（Reviewer 强制
- finance
- finance:thinking-model-checklist.md#PM 系统性盲区（Reviewer 强制追问项）
summary: PM 系统性盲区（Reviewer 强制追问项）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-checklist.md#PM 系统性盲区（Reviewer 强制追问项）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-checklist.md#PM 系统性盲区（Reviewer 强制追问项）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-checklist.md
  legacy_line: 128
  legacy_end_line: 155
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: PM 系统性盲区（Reviewer 强制追问项）
  conclusion: PM 系统性盲区（Reviewer 强制追问项）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-checklist · PM 系统性…

## 定义
PM 系统性盲区（Reviewer 强制追问项）

## 结构
#### PM 系统性盲区（Reviewer 强制追问项）

> 这些是 PM 靠直觉最易遗漏的维度。**逻辑型触发**（按需求类型+概念出现就追问）。
> ⚠️ B 编号是已有因子的**别名**（如 B2=E6，B16=CN5），保留是为了"★高频盲区"快查，**不是新因子编号**。每个 B 后附原 ID，两套体系可互查。B11 已合并入 B16(同指 CN5)，删除 B11。

| # | 因子 | 追问内容 | 触发场景（逻辑型）|
|---|------|---------|---------|
| B1 (=S3) | S3 并列处理 | 多个候选结果完全相同时取哪个？ | 任何"选取最优"——决策类核心 |
| B2 (=E6) | E6 幂等要求 | 同一请求重复发送是否安全？ | 任何写操作——消费写类核心 |
| B3 (=E3) | E3 回滚范围 | 部分成功时已执行的部分怎么办？ | 任何多系统协同写——状态流转/消费写类核心 |
| B4 (=E5) | E5 重试策略 | 失败后重试几次？超限后什么状态？ | 异步任务/MQ消费/定时轮询 |
| B5 (=E7) | E7 降级开关 | 新依赖不可用时走什么兜底？需要配开关吗？ | 新增外部系统依赖 |
| B6 (=G3) | G3 退出后身份 | 退单/退款后用户分群是否改变？ | 涉及新老用户判定 |
| B7 (=T2) | T2 到期精确时间 | 到期日的 00:00 还是 23:59？ | 涉及有效期 |
| B8 (=SM3) | SM3 终态定义 | 哪些状态是终态？终态后能否再变？ | 有状态流转——状态流转类核心 |
| B9 (=MS1) | MS1 互斥/共存 | 多个策略/活动互斥二选一还是可共存叠加？ | 涉及多策略/多活动 |
| B10 (=P1-P7) | P1-P7 配置参数 | 配置项值域范围+边界值是否允许+修改后生效方式？ | 涉及配置/参数 |
| B12 (=架构) | 架构归属 | 该功能点落 jd-sep / fin-point-mall / 协作？迁移期双写？ | 涉及兑换能力新老架构 |
| B13 (=STK2) ★ | STK2 库存扣减校验前置 | 扣减前是否校验库存≥兑换量？为负如何兜底？ | 任何涉库存扣减——积分商城核心 |
| B14 (=STK4) ★ | STK4 活动结束库存归还 | 活动结束归还剩余还是被清零？归还量=分配-已兑换？ | 涉活动周期库存 |
| B15 (=STK5) ★ | STK5 缓存库存一致性 | 缓存与主库同步时机？以谁为准？同步失败？ | 库存有缓存层 |
| B16 (=CN5) ★★ | CN5 逆向路径辨别 | "退/取消"是退积分(本域)还是退款/物流(越界)？含6种退语义？ | 任意含退/取消/回滚——防越界 |
| B17 (=CN8) | CN8 可退窗口 | 什么状态才允许退/取消（券未过期/权益未用/未发货）？ | 涉及取消/退 |
| B18 (=TR9) ★ | TR9 下游传标 | 提单给下游传哪些标？身份×场景映射？误传后果？ | 兑换提单涉运费/免邮/渠道 |
| B19 (=E8) | E8 错误码白名单 | 下游错误码哪些放行哪些阻断？未知码默认？ | 调下游拿错误码 |
| B19b (=E9) | E9 错误码文案映射 | 每个失败码给用户显示什么可读文案(非"系统异常")？文案配置化下放(ducc/shop)不硬编码？后端加工message？ | 调下游拿错误码/逆向失败/多异业对接 |
| B20 (=P8) | P8 配置三层下放 | man配→shop漏出→C端分支三层是否打通？历史空值兜底？ | 涉运营后台配置 |
| B21 (=LIM2) ★ | LIM2 限购计数回滚 | 退单/取消后限购计数-1？与退积分/库存在同一补偿链路？ | 涉及限购+逆向 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-checklist.md#PM 系统性盲区（Reviewer 强制追问项）` |
