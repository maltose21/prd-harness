---
name: sepknowledge-five-layer-architecture
description: 2026-06 将 sepknowledge 插件从 core/modules 布局重构为部门五层 AI Native Assets 架构（common/domains/applications/node-contracts/pipeline-templates）
metadata: 
  node_type: memory
  type: project
  originSessionId: badde7e5-88d7-4cc8-8594-92e1e8f5e6d2
---

# sepknowledge 五层架构迁移（2026-06-25/26）

将积分商城知识库插件从旧的 core/modules 双层布局，重构为部门「AI Native Assets」标准五层架构。提交 `32a22e3`（前有 checkpoint `10992df`）。

**Why:** PM 提供部门整体架构手册（knowledge-base-architecture-manual.html），要求项目对标部门标准结构。这是部门级统一要求，不是项目内部优化。

**How to apply:** 之后所有 sepknowledge 的知识/组件维护都按五层归位（见手册 §9 维护操作清单 + 项目 docs/migration/MIGRATION-DESIGN.md 单一真相源）：
- **common/** — 跨域通用：PRD 方法/标准/产物模板/生成与QA代理(prd-writer等9个)/命令(extract/draft/deliver)/rules/hooks。判据：换到非财经域仍可复用。
- **domains/finance/** — 积分商城域（项目=finance 域）：域规则(constitution/business-rules R001-R083/glossary/cross-module-rules XM/error-codes)、思维框架(requirement-type-spines/thinking-factors域因子/factor-index/checklist/grading)、知识运营技能(distill/harvest/intake/learn/ground-check/thinking-extractor等7个)、审查代理(prd-reviewer/scope-filter等5个)、命令(ask/distill/harvest/intake/learn/ground-check)。
- **applications/{exchange,ware-stock,point-pay}/** — 单模块业务事实，每模块 knowledge/{responsibilities,business-rules,common-risks}.md；系统归属(jd-sep/fin-point-mall)用文件内 `[arch:...]` 行内标注，不按系统建目录。
- **node-contracts/{scenario,program}/** — 节点契约（仅接线：inputs/outputs/skill挂接/质量门禁，禁止知识正文）。
- **pipeline-templates/points-prd-flow-v1.yaml** — 编排，截断在 deliver（app-trd/codegen/test 是有意非目标，项目只产出产品级PRD）。
- **_meta/** — 跨切面 KB 管理（graph/freshness/source-registry等）+ 根级 asset-index.yaml。

**三项关键决策（PM 确认）：** ① applications 按业务模块切+系统拓扑doc集中在 domains/finance/knowledge/architecture/；② 保留 /extract /draft /deliver 等项目命名，不改名为团队节点名(intake/main-prd)，另建契约/编排层对照；③ 完整物理重构含 commands/agents/skills/hooks 移入层级目录。

**关键技术约束：** plugin.json 中 skills 是 additive(加到默认)、agents/commands 是 replace(必须枚举全部目录)、hooks 指向新位置用 `${CLAUDE_PLUGIN_ROOT}`；passive 的 knowledge/template .md 无自动发现约束可任意放。

**拆分：** thinking-factors→通用因子(common)+域因子(domains)；draft-template→通用骨架(common)+域结构块(domains/prd-domain-blocks)；requirements-dimensions/prd-process-rules 各留 common 通用版+domains overlay(域 D4/D7维度、架构路由、模块清单)。

相关：[[sepknowledge-project]] [[three-phase-prd-flow]] [[feedback-core-update-from-code]]
