---
name: jdbean-5layer-restructure
description: jdknowledge 从单层 KB 重构为部门 5 层资产库（common/domains/applications/node-contracts/pipeline-templates）；2026-06-26 完成
metadata: 
  node_type: memory
  type: project
  originSessionId: 8eff18b1-2fc7-44db-aaa2-31560e30cfb9
---

# jdknowledge 部门 5 层资产库重构（2026-06-26）

项目从「单领域京豆 PRD plugin（双层 KB：core 代码真相 + modules 产品认知）」重构为**部门标准 5 层 AI Native Assets 资产库**。架构手册来源：团队 `knowledge-base-architecture-manual.html`。

**Why**：对齐部门统一资产库形态（drawio 定义的 common/domains/finance/applications/node-contracts/pipeline-templates + pack.yaml + asset-index.yaml），便于跨域复用与流程编排。

**How to apply**：再触及本项目结构时，遵循 5 层边界——
- `common/` = 跨域通用方法（PRD 方法论/标准/通用 skill/模板），**禁止出现代码标识符或应用专属内容**（已做 code→业务语言解码）。
- `domains/finance/` = 京豆/财经领域规则（豆种/逆向语义 CN5/宪法/术语/跨应用规则 + 域 reviewer/模板）。
- `applications/{jifen-soa,marketingbeans,pop-bean,pop-bean-man}/` = 4 仓库=4 应用的代码真相（responsibilities/api/events/data-model/common-risks/business-rules/product-cognition）。能力→仓库投影：income/activity→jifen-soa；consume 扣减+balance→marketingbeans；POP→pop-bean(审批 pop-bean-man)。
- `node-contracts/{scenario,program}/` + `pipeline-templates/jingbean-prd-v1.yaml` = 只编排 PRD 段（intake→extract→draft→deliver→harvest），**不含 TRD/codegen/test**（项目硬原则：只产出 PRD）。
- `_meta/` 移到根；Claude Code 运行机制（commands/hooks/rules/plugin.json）保留为**适配层**，正文已 canonical 化到资产层。

**关键决策**（PM 确认）：领域命名 = `domains/finance`（非 jingbean 独立域）。**应用粒度演化**：初次重构=4 仓库=4 应用；2026-06-26 同会话**扩展为 24 应用 / 7 域**（部门完整架构，见 [[jdbean-repo-inventory-architecture]]）——finance(8: 上述4核心 + jingbean-core/bean-deduction-rule/jingbean-binlake/newadmin.jpos) / budget(jingbean_erp) / jobs(6 任务仓) / board(jpos-board+frontend) / sep(jd-sep/jposMiddleware/dispatchsvc，京豆消费方) / shoppingbeans(admin.shoppingbeans) / mall(fin-point-mall/point-shop-sep/point-shop-sep-score，表外下游消费方)。BR 前缀全局去冲突，每应用独占（jifen-soa+marketingbeans 共享 INC/CSM/BAL、pop±man 共享 POP 为设计内共享）；新增 769 条 BR(全 file:line)。asset-index.yaml/`_overview.md`/settings codegraph/source-registry 均已扩到 24。

**硬规则演化**：原「Core 只读」规则现表述为「`applications/<repo>` 代码真相只能由 /sync-core 从代码写入；训练/思维抽取/PM 沉淀只能写 product-cognition.md / domains/finance / common」。见 [[jdbean-no-core-edit-rule]]。

**执行方式**：agent team 分波。初次重构 W1-W5（67 BR 零丢失/层纯度 0 泄漏/测试 8/8）。24 应用扩展（同会话）：Phase1 ANALYZE(24仓 codegraph+源码分析,file:line) → Phase2 WRITE(20 app-writer+6 domain-writer 并行,独立上下文) → Phase3 REVIEW(20 独立 reviewer 对抗审查,抽查≥6 BR 核码) → Phase3.5 FIX(20 fixer,119 处修复,改前回代码核证) → Phase4 INTEGRATE(主线收 asset-index/_overview/settings/cross-app-rules)。修改/审查严格分离、独立上下文。tar 备份 `docs/restructure/_backup/`，迁移规范 `docs/restructure/MIGRATION-PLAN.md`，24仓扩展工件 `docs/training/arch-analysis/`。
