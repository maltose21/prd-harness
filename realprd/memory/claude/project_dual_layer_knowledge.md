---
name: dual-layer-knowledge-architecture
description: 知识库双层架构(Core代码真相+Product产品验证)，Core优先，冲突时标注差异
metadata: 
  node_type: memory
  type: project
  originSessionId: 182e5385-7ced-4b17-bd6c-a0fdb62a1d95
  modified: 2026-08-31T07:37:14.719Z
---

知识库双层架构（2026-06-12 建立，2026-08-31 Product 层重构）：

- **Core 层**（`knowledge/core/`）：从代码/研发文档提取的事实，PRD 生成的首要来源
- **Product 层**：2026-08-31 起一分为二——
  - **读取/生成 PRD 时**读 `knowledge/product-prd-framework/`：全局 `PM_AGENT.md`、模块 `03_domain_packs/{module}/`（剥技术标识的产品边界视角）
  - **写入/沉淀时**落 `knowledge/product-facts/{module}.md`（PM 确认/口述/终版 PRD 沉淀，保留技术标识当验证锚点）
  - `knowledge/modules/global.md` 仍是模块清单单一真相源；原 `modules/{8域}.md` 已归档 `modules/_deprecated/`（只移不删）

**Why:** ①PM 口述可能有误（如曾错记"结算传入新人标"），Core/Product 分层可结构性区分可信度、自动检测冲突。②2026-08-31 重构：原 `modules/{域}.md` 是代码事实的口语化复述、和研发知识没区别，故拆出 framework 域包（精炼产品视角、剥技术标识）供读取，product-facts 承接写入（保留技术标识当锚点）。

**How to apply:**
- PRD 生成时 Core 优先；两层冲突时以 Core 为准，差异标注到 §7 待确认
- 别再按旧的单层 `knowledge/modules/{域}.md` 找产品知识——8域已归档，活路径是 framework（读）/ product-facts（写）
- `card-knowledge-loader` 同时加载两层：core/global + PM_AGENT（mandatory）+ 匹配模块的 core/ + 03_domain_packs/
- 知识写入按来源分流：代码事实 → core/（走 `/sync-core`），PM 确认 → product-facts/
- 详见 [[realprd-slimming-pattern]]（本次归档遵循的"先查引用再归档、_deprecated 留档"套路）
