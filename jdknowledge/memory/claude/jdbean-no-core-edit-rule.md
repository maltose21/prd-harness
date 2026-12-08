---
name: jdbean-no-core-edit-rule
description: 硬规则——applications 代码真相只以代码为准(唯一入口/sync-core)，所有训练/思维抽取/PM沉淀禁止写或改代码真相文件，只能落 domains-finance/product-cognition/common
metadata: 
  node_type: memory
  type: feedback
  originSessionId: f303df75-c556-43f7-a46e-b04461802356
  modified: 2026-08-12T01:34:44.496Z
---

**硬规则（PM 2026-06-22 明确追加，不可违反）**：代码真相文件只以代码为准。

**Why**：代码真相是代码的快照（来自 /sync-core、代码分析）。训练内容是产品思维的提炼，来源不同。若训练产出写进代码真相，会污染基线，让"代码事实"与"产品推断"混淆，破坏 PRD 生成时"以代码真相为准抛冲突"的可信度。

**How to apply**：任何 PRD 训练 / 思维模式抽取 / 模式提炼 / PM 口述沉淀 / 框架回写，产出**只能**写入：
- `domains/finance/knowledge/`（领域规律/思维因子/术语/registry/cross-app-rules/learned-rules）
- `applications/<repo>/knowledge/product-cognition.md`（产品验证层沉淀，PM 确认的业务规则）
- `common/knowledge/`（通用方法：思维框架/checklist/质量标准/spines）
- `common/templates/` 或 `domains/finance/templates/`（PRD 模板）
- `docs/training/`（训练中间产物）
**禁止**写入或修改 `applications/<repo>/knowledge/` 下的代码真相文件（responsibilities/api/events/data-model/common-risks/business-rules）。

**边界澄清（不是矛盾）**：禁止的是"训练/PM思维/产品推断"写进代码真相。**基于真实代码核实的事实修正**（如读 ~/jd-repos 源码发现抽取错误并改正）恰恰是代码真相的正当维护方式——它本就该跟代码一致。判据：改动依据是"代码这么写的"(✅可改，且唯一入口是 /sync-core) 还是"PM/训练这么想的"(❌禁止)。见 [[jdbean-code-as-truth-rebuild]]。

已写入 CLAUDE.md 知识库使用规则#6（强化版）+ docs/training/extraction/_aggregate.md 顶部 banner。相关：[[jdbean-prd-framework-trained]]、[[knowledge-no-prd-content]]、[[jdbean-core-extraction-audit]]
