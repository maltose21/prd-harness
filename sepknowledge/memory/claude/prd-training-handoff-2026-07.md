---
name: prd-training-handoff-2026-07
description: PRD训练会话接续指引——新会话起点、本次盘点带来的变化(五层路径/reasoning外化/spines§四真相源)、已就绪训练资产
metadata: 
  node_type: memory
  type: project
  originSessionId: ddb1111c-a42d-4c21-8dc3-ac24c592983a
---

PM 计划新起会话继续用历史 PRD 训练积分商城思维框架。接续指引全文见 `docs/superpowers/specs/2026-07-17-prd-training-HANDOFF.md`。

**新会话起点（速览）：**
- 语料已备：`.training/clean-prds/`（34篇逐字PRD）；抓新PRD走 joyclaw bridge（非 joyspace-api-kit，后者无权限），脚本在 `.training/`。
- 训练工具：`/extract-thinking`（prd-thinking-extractor skill）从PRD反向提炼思维+晋升前沿指针为骨架。
- 方法论仍用上一轮（见 [[sepknowledge-prd-training-2026-06]]）：三阶段150+50+150、留一法防过拟合、agent-team多遍加固。

**本次盘点(2026-07-16~17)带来的、训练前必须知道的变化：**
1. TRAINING-PLAN.md 的 `knowledge/process/`、`knowledge/core/` 路径已过时（五层迁移）→ 现在框架在 `domains/finance/knowledge/`、代码来源在 `architecture/code-context/` + `applications/*/knowledge/`。
2. /draft Writer-Reviewer loop 升级（见 [[three-phase-prd-flow]]）：Writer 产 v.md + v.reasoning.md 两文件；prd-thinking-extractor 已改为优先直读 reasoning 提炼思维（比反向重扫准）。Phase 3 生成新 PRD 会自然产 reasoning 可采集。
3. A/B/C 颗粒度单一真相源 = `requirement-type-spines.md §四`（checklist 镜像它）；校准评级改 §四。
4. 代码接地校验在 `~/jd-repos/<repo>`（`.repos/` 已删）。

**框架现状：** 22类因子族，「成熟内核+守卫前沿」，单用户1:1生产可用；N:1聚合/概率抽奖/B端ORG/时段排期是前沿待真实PRD晋升。

**How to apply:** 新会话第一步读 HANDOFF 文件 + 本记忆 + [[sepknowledge-prd-training-2026-06]]，即可接上训练，不必从零摸索。