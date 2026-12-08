---
schema_version: 1
id: COMMON-RULE-019
type: business-rule
title: business-language-guide · 业务语言边界
domain: common
tags:
- business-language-guide
- 业务语言边界
- common
- common:business-language-guide.md#业务语言边界
summary: 业务语言边界
confidence: tentative
source_refs:
- common/knowledge/business-language-guide.md#业务语言边界
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:business-language-guide.md#业务语言边界
  legacy_type: section
  legacy_path: common/knowledge/business-language-guide.md
  legacy_line: 32
  legacy_end_line: 60
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 业务语言边界
  conclusion: 业务语言边界
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# business-language-guide · 业务语言边界

## 定义
业务语言边界

## 结构
#### 业务语言边界

以下表达属于业务语言（可出现在 PRD）：
- "调积分系统扣减积分"
- "创建兑换单"
- "回滚库存"
- "重复提交时只处理一次，向用户返回同一笔处理结果"
- "先冻结库存，再扣减积分；任一步失败时释放已冻结资源"
- "外部服务不可用时展示兜底提示，并保留用户可重试入口"

以下表达属于代码语言（不可出现在 PRD）：
- "调用 ExchangeOrderDomainService"
- "走 SagaStateMachine 通道"
- "执行 CheckChainFactory 校验"

以下技术概念可用于知识库/code-context/design reasoning，但进入 PRD 正文必须翻译成业务后果：

| 技术表达 | PRD 正文写法 |
|----------|--------------|
| Saga / 状态机 | 分步骤处理，每一步成功/失败后的业务状态和补偿动作 |
| 事务 | 同一业务动作要么全部完成，要么恢复到未生效状态 |
| BFF | 某端页面服务 / 用户侧页面服务 / 商家后台页面服务 |
| 缓存分片 | 高频访问下按用户/活动分散读取，避免单点拥堵 |
| worker / handler | 后台任务 / 对应处理步骤 |
| MQ / RPC / JSF / JMQ | 系统间通知 / 系统间查询 / 对外或对内能力调用（按业务含义改写） |
| Redis / Tair / MySQL | 临时保存的数据 / 业务记录 / 历史记录（按用户或业务后果改写） |
| HTTP 状态码 | 成功/失败/无权限/参数不符合要求等业务结果 |
| Java 类名 / 方法名 / DTO / Facade / Provider | 兑换下单能力、库存预占能力、积分扣减能力等业务能力 |
| 软删 / 逻辑删除 / 物理删除 | 撤销后保留历史记录、从列表隐去、不再执行 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/business-language-guide.md#业务语言边界` |
