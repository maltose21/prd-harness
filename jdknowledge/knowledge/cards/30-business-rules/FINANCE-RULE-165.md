---
schema_version: 1
id: FINANCE-RULE-165
type: business-rule
title: marketingbeans · business-rules ·…（8）
domain: finance
tags:
- business-rules
- 代码同步2026-11-marketingbeans
- finance
- marketingbeans:business-rules#代码同步2026-11-marketingbeans
summary: '[代码同步2026-11-marketingbeans] - [marketingbeans-R030] SingleChargeBackTaskNewServiceImpl.checkChargeBackData ：退单任务校验阶段在线消费明细汇总与主流水不一致时，自动回查历史库（已归档明细）合并后再比对，归档拆库…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#代码同步2026-11-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:business-rules#代码同步2026-11-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 56
  legacy_end_line: 63
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: marketingbeans
  rule_type: section
  trigger: 代码同步2026-11-marketingbeans
  conclusion: '[代码同步2026-11-marketingbeans] - [marketingbeans-R030] SingleChargeBackTaskNewServiceImpl.checkChargeBackData
    ：退单任务校验阶段在线消费明细汇总与主流水不一致时，自动回查历史库（已归档明细）合并后再比对，归档拆库…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · business-rules ·…（8）

## 定义
[代码同步2026-11-marketingbeans] - [marketingbeans-R030] SingleChargeBackTaskNewServiceImpl.checkChargeBackData ：退单任务校验阶段在线消费明细汇总与主流水不一致时，自动回查历史库（已归档明细）合并后再比对，归档拆库…

## 结构
#### [代码同步2026-11-marketingbeans]

- [marketingbeans-R030] `SingleChargeBackTaskNewServiceImpl.checkChargeBackData`：退单任务校验阶段在线消费明细汇总与主流水不一致时，自动回查历史库（已归档明细）合并后再比对，归档拆库任务可自动兜底通过，不再无限重试；PRD 写退单链路时须包含"明细归档后在线查不全"的兜底口径(last_verified:2026-11-02)。
- [marketingbeans-R031] `SingleChargeBackTaskNewServiceImpl.queryRetiredMarketingAmount`：退款超发校验的"已退额"在明细被归档时需在线表+历史库合并统计（archived 信号为 true 才补查历史库，正常单子零历史库开销），否则漏算已退额导致超发校验失效多退；在线表 SQL 带 ifnull 防全量归档空集 NPE。仅 New 冲正链路生效，老链路/退款链路仍只查在线表(last_verified:2026-11-02)。
- [marketingbeans-R032] `SingleChargeBackTaskNewServiceImpl.calculateChargeBackTask`：退单计算阶段在线未退明细查空且命中归档（archived=true）时，应退余额全额计入过期额 expiredAmount（过期不发豆），保证 charge_back_task/charge_back_detail/MQ 三处过期额统计准确；整批归档一批到位，部分归档由两批处理自愈(last_verified:2026-11-02)。
- [marketingbeans-R033] `ReverseMarketingExpireServiceImpl.calcExpiredMarketingBean`：退款前预估过期数须与真实退款选中相同批次——遍历完整未退明细（与真实退款同序，长有效期批次只占额度不计入即将过期），保证前台展示的已过期/即将过期金额与最终入账一致，不再系统性高估 soonExpiredAmount(last_verified:2026-11-02)。
- [marketingbeans-R034] `ToolContronller.repairChargeBackWithHis`：归档退款修数后门按固定 token 验签，仅处理 status=INIT 的退单任务，触发主链路重跑（分布式锁由主链路内部负责，后门不加锁防互锁）；PRD 涉及归档退单卡单修数时应以此入口为口径，不新增旁路退款逻辑(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#代码同步2026-11-marketingbeans` |
