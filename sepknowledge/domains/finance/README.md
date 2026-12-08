# domains/finance — 积分商城域规则与事实

> **定位**：domains/finance = 积分商城域规则与事实。core 知识以代码为准（代码唯一来源），业务变动主要在 release 分支非 master。域层放跨模块规则；单模块事实在 applications/；通用方法在 common/。

积分商城是 finance-asset-group 旗下产品（fin-point-mall = finance-asset-group/fin-point-mall）。其域规则（积分/兑换/逆向/限购/改单/转赠）作为 finance 域内容沉淀。本 pack 承载积分商城的**域级事实、跨模块联动规则、域思维框架、知识运营技能与审查代理**。

## 治理规则（不可丢失）

| 层 | 来源 | 更新机制 | 权威性 |
|----|------|---------|--------|
| **域事实/架构（代码层）** | **只有代码**（codegraph 索引 + 大模型代码阅读） | 只来源于代码变更：代码变更 → 重新分析 → 更新 | **生成 PRD 的事实基础**；与 PM 沉淀不一致时以代码事实为准并抛出确认 |
| 跨模块规则 / learned-rules / product-scope | 产品确认沉淀（PM 口述、PRD 确认、`/learn`、`/intake`、`/harvest`） | 需 PM 确认后生效 | 辅助参考；与代码事实矛盾时以代码为准并路由 [产品] 追问 |

> ⚠️ **更新代码层事实时业务变动主要在 `release`/`feature` 分支，master 几乎不动**：必须对比 core 基线 commit（见 `architecture/code-context/index.md`）vs `origin/release`，只 diff master 会漏掉大量功能。本地工作区固定在 master，release-only 代码用 `git show origin/release:<path>` 读取。
> 代码层内容置信度标记为 `[from:代码]`，不需要 PM 额外确认其事实性；PM 沉淀内容必须标注沉淀来源和确认人。

## 目录结构

| 路径 | 内容 | 性质 |
|------|------|------|
| `knowledge/system-overview.md` | 系统全景：核心概念、模块地图、商品类型体系、外部系统依赖 | 代码事实 |
| `knowledge/constitution.md` | 业务宪法 C1-C4（不可违反原则） | 代码事实 |
| `knowledge/business-rules.md` | 业务规则注册表 R001-R083（代码验证） | 代码事实 |
| `knowledge/glossary.md` | 领域术语表 | 代码事实 |
| `knowledge/cross-module-rules.md` | 跨模块联动规则 XM-1..9 + 兑换订单6子域模型 | 域规则（PRD训练校准） |
| `knowledge/product-scope.md` | 产品定位（做什么/不做什么/历史决策，越界过滤真相源） | PM 沉淀 |
| `knowledge/learned-rules.md` | 已学习规则 LR-001..004（module: exchange） | PM 沉淀 |
| `knowledge/error-codes.md` | 全量错误码（fin P-xxx / jd-sep 数字 / ShopResponseEnum） | 代码事实 |
| `knowledge/requirement-type-spines.md` | 需求类型骨架路由（单一真相源） | 域思维框架 |
| `knowledge/requirement-analysis-spines.md` | 需求失效模式库（Phase 0 证伪视角） | 域思维框架 |
| `knowledge/requirement-judgment-cases.md` | 需求类型判定案例 | 域思维框架 |
| `knowledge/gap-judgment.md` | extract Step4.5 gap 判定闸门（复用/配置/要改底层） | 域思维框架 |
| `knowledge/thinking-factors.md` | 域专属因子族（STK/LIM/CN/AMEND/OW/AUTH 等） | 域思维框架 |
| `knowledge/factor-index.md` | 因子统一索引（指向 common 通用 + domain 域因子） | 域思维框架 |
| `knowledge/thinking-model-checklist.md` | Reviewer D7 思维完整性检查 | 域思维框架 |
| `knowledge/thinking-model-grading.md` | 思维模式量化评分 | 域思维框架 |
| `knowledge/writer-step-checklist.md` | Writer Step 自检清单 | 域思维框架 |
| `knowledge/architecture/` | 架构全景、能力矩阵、能力贯通线、跨系统调用、23 仓注册、前后端档案、代码索引 | 代码事实 |
| `knowledge/decisions/` | 产品决策记录（按时间积累） | PM 沉淀 |
| `knowledge/meetings/` | 会议纪要 | PM 沉淀 |
| `knowledge/prd-archive/` | 终版 PRD 归档（`/harvest` 回采） | 产物归档 |
| `templates/prd-domain-blocks.md` | 域结构块（库存治理/传标矩阵/改单/转赠/配置下放/限购/错误码白名单/显式不做） | 域产物格式 |
| `skills/` | 知识运营技能（distill/harvest/intake/rule-learning/rule-graduation/ground-check/prd-thinking-extractor/solution-design/prototype-generate）+ 审查技能（sep-prd-reviewer/scope-filter/terminology-verifier context:fork 独立判定、architecture-mapper 纯干活） | 域技能 |
| `agents/` | 仅剩 constitution-checker（hooks.json 内联逻辑源；sep-prd-reviewer/terminology-verifier/scope-filter/architecture-mapper 已转 skills/） | 域代理 |
| `commands/` | 知识运营 + 业务问答 + PRD 辅助命令（ask/design/prototype/sync-core/distill/harvest/intake/learn/ground-check） | 域命令 |

## 层边界

- **域层（本 pack）**：跨模块规则、积分商城域级事实、域思维框架、知识运营。
- **单模块事实** → `applications/exchange|ware-stock|point-pay/`（系统归属 jd-sep/fin-point-mall 行内标注）。
- **通用方法/标准/产物格式** → `common/`（PRD 流水线、通用因子、通用模板）。

## 加载规则

1. PRD 生成流程中，`knowledge/system-overview.md` 每次必加载；按需求涉及模块加载 `applications/<module>/`。
2. 涉及系统边界/架构问题加载 `architecture/`；涉及功能归属查 `architecture/capability-map.md`。
3. PRD Phase 2 自动加载 `constitution.md` + `business-rules.md`；术语验证时加载 `glossary.md`。
4. PRD 涉及多模块时加载 `cross-module-rules.md`；涉及产品定位/边界加载 `product-scope.md`。
5. 写每个功能点前先读 `requirement-type-spines.md` 判类型选骨架；用 `factor-index.md` 定位该扫的因子。
6. 域层内容不在 PRD session 中修改；终版 PRD 确认后用 `/harvest` 回采沉淀。
