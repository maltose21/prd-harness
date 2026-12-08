# 完整性检查输出格式

```
## Completeness Check Report

### Section Status
| Section | Status | Issue |
|---------|--------|-------|

### Feature Completeness
| Feature | Acceptance | Boundary | Exception | Source |
|---------|-----------|----------|-----------|--------|

### Question Routing
| Question | Route | Status |
|---------|-------|--------|

### Implicit Association Warnings
| Trigger | Required | Rule | Status |
|---------|----------|------|--------|

### Entry-Anchor Grounding (F1)
| Check | §3A 入口/图 | frontend-context / capability-graph 真锚 | Status |
|-------|------------|------------------------------------------|--------|
| 文字入口有真锚 (F1.1-2) | | | |
| 入口与贯通线一致 (F1.3) | | | |
| 有入口上下文图 (F1.4a) | | | |
| 入口图页面正确 (F1.4b) | | | |
| html 含入口页结构 (F1.4c) | | | |

### Four-Action Entry Grounding (F1.5)
> 半自动人工核（非阻塞）：先声明适用动作(建/查/改/撤)；对每个适用动作核判据 A-D，对照 action-entry-path-matrix。判据B需 Explore 解引用"同上/同任务列表"后语义判、非机械 grep（"齿轮"在现状痛点语境不算挂齿轮）。全部产出人工必核项，不替人拍通过。
| 动作 | A 有入口交代 | B 查看入口独立(解引用后≠创建载体) | C 查看路径分步 | D 查看按SKU | 人工必核结论 |
|------|-------------|-----------------------------------|----------------|-------------|--------------|
| 建 | | — | — | — | |
| 查 | | | | | |
| 改 | | — | — | — | |
| 撤 | | — | — | — | |

### Prototype Self-Consistency (H)
| Check | 类型 | 核对点 | Status |
|-------|------|--------|--------|
| H1 字段无凭空冒出 | 可 grep·阻塞 | §3A 字段逐个回 §3 找来源 | |
| H2 帧间数据流自洽 | 人工必核 | 列成对帧(操作前→后)+核对点 | |
| H3 交互粒度与需求一致 | 人工必核 | §3 定义粒度 vs §3A 呈现粒度对照 | |

### Backend-Logic Completeness (I) — 仅纯后端功能点
> 仅当功能点标「⚠️ 本需求无页面变更」时走本维（F 维跳过后不空放过）。先判形态(计算/批处理/集成/迁移/bug)，逐条对照 backend-logic-checklists.md。★资损硬校验(计算)/伊藤影响自查(集成) 缺失=阻塞；其余=WARNING。诚实不建形态(算法概率/通知/文案合规/Kano)标⚠️不套判据。
| 功能点 | 形态 | 缺失判据(列"缺X（类第N条）") | 阻塞/WARN |
|--------|------|-------------------------------|-----------|

Summary: {complete}/{total} sections complete, {feature_issues} feature gaps, {unrouted} unrouted questions, {association_warnings} implicit association warnings, {entry_anchor_issues} entry-anchor issues, {prototype_consistency_issues} prototype-consistency issues ({manual_review_items} 人工必核项), {backend_logic_issues} backend-logic gaps ({backend_blocking} 阻塞)
```
