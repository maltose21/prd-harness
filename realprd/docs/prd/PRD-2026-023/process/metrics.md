# PRD-2026-023 过程指标

## Phase 1 extract（skill 版，2026-08-17）

| 轮次 | 需求点 | 问题总数 | 知识库自动回答/自决 | scope过滤 | 剩余人工确认 |
|------|--------|---------|-------------------|----------|-------------|
| v1 | 1 | 9候选 | 1(组3默认态自决) | 1(PQ-1越界) | 7([业务]5+[产品]1+[研发]1)+🔧1 |

**子 skill 调用链**（本次真实走通，采集命中）：
card-extract-pipeline → card-brd-logic-critic（闸门1，找出2致命3中等逻辑硬伤）→ card-reality-gap-checker（闸门2，深查19个计算版本，实锤组2向下取档=真新增）→ card-question-router（三方路由）→ card-scope-filter（过滤越界PQ-1）

**对比手动版（PRD-2026-023_manual-draft-deprecated）**：
- skill 多挖出：组1/组2坍缩致命硬伤、组1等距取档、组2取档口径(本金vs本金+赠金)
- skill 纠正：手动版误把"勾选金额口径"当卡中台边界，scope-filter 判为越界归购物车中台
- 结论：走 skill 的工程化闸门比手动复刻更严、覆盖更全
