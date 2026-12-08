---
name: realprd-reality-grounding-mechanism
description: RealPRD 已落地的两道闸门机制（合理性判断+三档定性+深查铁律+判断卡），及各文件位置
metadata: 
  node_type: memory
  type: project
  originSessionId: af5d28d1-b57d-4411-8309-e5e95b5e3925
---

RealPRD "会质疑的需求分析师"已落地的机制（2026-07-21 建，接在 extract-pipeline Step 4.5）：

**两道闸门**（单一真相源 `knowledge/process/reality-grounding.md`）：
- 闸门1 合理性：`skills/brd-logic-critic/SKILL.md` 查 BRD 内部逻辑（公式vs举例矛盾/条款互斥/定义二义），只审 BRD 自身不查代码。
- 闸门2 要不要改：`skills/reality-gap-checker/SKILL.md` 对每个需求点落三档（复用/配置/真新增），判"真新增"强制走 **★深查铁律**（查全枚举/计算版本清单再判+附深查记录），并查"前提不成立"。

**判断卡**（`knowledge/judgment-cards/`）：介于 Core(全量事实)与源码(全细节)之间的判断依据层，含"现状能力清单+常见误判"。事实来源顺序=判断卡优先→Core→源码兜底。第一张卡=recommendation-recharge-tiers.md(推档位上浮/赠金)。判断卡只从真实判断沉淀，不空想。

**对抗隔离防误报**：两个 agent 独立找茬，主流程做辩护复核，三类误报驳回（讨论区当结论/要求写实现细节/配置合法边界值）。PRD-2026-005 实测：11条指控辩护后砍到3硬伤，驳回率高是正常的。

**地基**：`commands/sync-core.md` 已升级——自动 git fetch 拉代码(内网不可达时明确告警不静默用旧快照)、抽到"判断可用"细粒度、强制更新 freshness.yaml + 扫判断卡失效。

**How to apply**：改这些机制时认准单一真相源 reality-grounding.md，别双写。深查铁律是最硬一条，呼应记忆 [[feedback_dont_ask_what_code_already_answers]]、[[feedback_prd_coverage_factor_instance]]。
