# common — 跨域通用 PRD 方法/标准/产物格式

> **定位**：common = 跨域通用 PRD 方法/标准/产物格式，换到非财经域仍可复用。域规则在 `domains/finance/`，单模块事实在 `applications/`。

本 pack 承载与具体业务域无关的 PRD 生产方法论：质量标准、过程规则、思维模式框架、通用因子族、需求维度、业务语言指南、溯源标注规范，以及 PRD 产物模板（draft/deliver）。任何换到非财经域的项目都应能直接复用本层，只需替换 `domains/<domain>` 和 `applications/<module>`。

## 层边界（什么放这里，什么不放）

| 放 common（✅） | 不放 common（→ 去向） |
|----------------|----------------------|
| 跨域通用的 PRD 质量标准 / 过程规则 / 思维模式 | 积分商城域专属因子族（STK/LIM/CN/AMEND/OW/AUTH 等）→ `domains/finance/knowledge/thinking-factors.md` |
| 领域通用因子族（C/S/P1-7/G/T/MS1-6/TR1-7/E1-7/SM/DISP/MG/COMP/CROSS/VT/F1）| 类型骨架/检查清单/评分/因子索引（含域判断）→ `domains/finance/knowledge/` |
| PRD 通用骨架模板（§0-§11）+ 通用结构块 | 域结构块（库存治理/传标矩阵/改单/转赠/配置下放/限购/错误码白名单/显式不做）→ `domains/finance/templates/prd-domain-blocks.md` |
| 业务语言指南、溯源标注规范 | 域事实/宪法/术语/架构拓扑 → `domains/finance/knowledge/` |
| PRD 撰写守卫 rules（pattern 自激活）| 单模块业务事实 → `applications/<module>/knowledge/` |

## 目录结构

| 路径 | 内容 | ← 旧位置 |
|------|------|---------|
| `knowledge/prd-standard.md` | L0/L1/L2 分层质量标准（机器可验证）| process/prd-quality-standard.md |
| `knowledge/prd-process-rules.md` | 三方问题路由 + 全流程单问题上限 + 知识库交叉验证（强制）+ 模块聚焦 | process/prd-rules-detail.md |
| `knowledge/requirements-dimensions.md` | 需求分析必确认维度（通用兜底 D1-D7 + 模块维度结构规范）| process/requirements-dimensions.md |
| `knowledge/thinking-patterns-framework.md` | 产品思维模式 M1-M17 + M4a + 7 元特征（领域通用）| process/thinking-patterns-framework.md |
| `knowledge/thinking-factors-generic.md` | 通用因子族定义详解（C/S/P1-7/G/T/MS1-6/TR1-7/E1-7/SM/CROSS/VT/F1/DISP/MG/COMP）| process/thinking-factors.md（通用半）|
| `knowledge/business-language-guide.md` | 业务语言 vs 代码语言边界 + 入参出参写法 | modules/process-guidance.md |
| `knowledge/source-annotation-standard.md` | 溯源标注 + 置信度标注规范 | templates/source-annotations.md |
| `knowledge/action-entry-path-matrix.md` | 写操作入口/路径矩阵，避免入口串联与动作错位 | 新增 |
| `knowledge/backend-logic-checklists.md` | 后台逻辑类需求通用检查清单 | 新增 |
| `knowledge/interaction-path-matrix.md` | 交互路径完整性矩阵，覆盖进入→提交→反馈→异常 | 新增 |
| `templates/prd-draft-template.md` | 产品版 PRD 骨架 §0-§11 + 通用写法要求 + 通用结构块 | templates/draft-template.md（骨架半）|
| `templates/prd-design-template.md` | Phase 2.5 技术方案草案模板（供产研评审，不进 PRD 正文） | 新增 |
| `templates/prd-deliver-template.md` | 交付版 PRD 模板（简洁，无分析过程）| templates/deliver-template.md |
| `rules/no-code-in-prd.local.md` | 守卫：PRD 全文业务语言，禁类名/HTTP码/表名 | rules/ |
| `rules/prd-output-format.local.md` | 守卫：PRD 9 大标准章节完整性 | rules/ |
| `rules/source-annotation.local.md` | 守卫：每条规则/边界/异常有溯源标注 | rules/ |

> skills（sep-extract-pipeline/sep-draft-pipeline/sep-deliver-pipeline + sep-question-router/sep-chat-parser/sep-knowledge-loader/sep-distill-extractor/sep-prd-writer/sep-language-compliance/sep-completeness-checker/sep-prd-metrics，多为原 agent 转 skill）、agents（仅剩 source-annotator/contradiction-detector 两个 hooks.json 内联逻辑源）、commands（extract/draft/deliver）落于 `common/skills`、`common/agents`、`common/commands`，已在 `pack.yaml` 的 contains 中声明；design/prototype/sync-core 是 finance 域扩展节点。

## 跨层引用约定

- common 文件引用域内容时，统一指向 `domains/finance/knowledge/...`（如类型骨架、域因子、检查清单）。
- common 文件引用单模块事实时，统一指向 `applications/<module>/knowledge/...`。
- 通用因子与域因子互为补集：通用半在本层 `thinking-factors-generic.md`，域半在 `domains/finance/knowledge/thinking-factors.md`，统一导航在 `domains/finance/knowledge/factor-index.md`。
