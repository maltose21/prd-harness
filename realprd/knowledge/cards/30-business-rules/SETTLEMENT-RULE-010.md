---
schema_version: 1
id: SETTLEMENT-RULE-010
type: business-rule
title: settlement · 9. 失败处理与降级
domain: settlement
tags:
- '9.'
- 失败处理与降级
- settlement
- settlement:9. 失败处理与降级
summary: 9. 失败处理与降级 场景 行为 来源 ------ ------ ------ 参数校验失败 Preconditions 抛异常 → AbstractApiService 捕获转 finish=false AbstractApiService.java
  L55-64 策略不存在/降级 批量场景返回 finish=t…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#9. 失败处理与降级
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:9. 失败处理与降级
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 250
  legacy_end_line: 267
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 9. 失败处理与降级
  conclusion: 9. 失败处理与降级 场景 行为 来源 ------ ------ ------ 参数校验失败 Preconditions 抛异常 → AbstractApiService 捕获转 finish=false AbstractApiService.java
    L55-64 策略不存在/降级 批量场景返回 finish=t…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 9. 失败处理与降级

## 定义
9. 失败处理与降级 场景 行为 来源 ------ ------ ------ 参数校验失败 Preconditions 抛异常 → AbstractApiService 捕获转 finish=false AbstractApiService.java L55-64 策略不存在/降级 批量场景返回 finish=t…

## 结构
#### 9. 失败处理与降级

| 场景 | 行为 | 来源 |
|------|------|------|
| 参数校验失败 | Preconditions 抛异常 → AbstractApiService 捕获转 `finish=false` | AbstractApiService.java L55-64 |
| 策略不存在/降级 | 批量场景返回 `finish=true`(跳过)；单卡场景 errorMsg 追加 | BatchUseVirtualCardService.java L50-54; UseVirtualCardService.java L102-105 |
| 单卡核销部分成功 | resultSets 含 false → 整体 `finish=false`；**失败的卡不加入 resultList**，回滚时需结算页复用调用参数，否则空回滚 | UseVirtualCardService.java L114-127 注释 |
| 并行子任务失败 | 全部成功才成功，否则取首个失败码 | UseGiftCardStrategy.java L361-376 |
| 选卡红包失败 | 提前返回失败，不再查卡 | QueryGiftCardStrategy.java L190-195 |
| 选卡 E卡失败 | 以 E卡结果为准（贴合线上） | QueryGiftCardStrategy.java L220-225 |
| 回滚部分失败 | 不阻塞，结算页 MQ 兜底最终一致 | RollbackCardGCAServiceImpl.java L320 注释 |
| 灰度五路回滚任一失败 | 五路均先提交；逐路最长等 1000ms，空结果/失败/异常/超时均使整体 flag=false；仍由结算页 MQ 兜底 | RollbackCardGCAServiceImpl.java:240-309（2026-12，872c5a57a6a1） |
| 下游 RPC 异常 | 各 RPC 内 catch 转 `ResultDTO(finish=false)`，不抛 | HongBaoConsumeServiceRpcImpl.java L91-97 |

**跨系统对账闸**：核销涉及 礼品卡订单服务(本金) + 红包交易(普通赠金) + 红包发放(即买即用) + 资产账户(月卡) + 礼品卡促销token 五方写操作；并行下发后聚合成败，**最终一致由结算页回滚 MQ 兜底**，卡中台同步接口为加速层。[core:代码分析 UseGiftCardStrategy.java asyncUseCardAndSubAsset; RollbackCardGCAServiceImpl.java L320]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#9. 失败处理与降级` |
