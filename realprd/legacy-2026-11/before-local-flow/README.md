# RealPRD

知识库驱动的需求完整性分析系统。一个 Claude Code / Codex 兼容 plugin（Codex 清单位于 `.codex-plugin/plugin.json`，Claude Code 兼容清单位于 `.claude-plugin/plugin.json`）：喂给它业务输入（BRD / 需求描述 / 会议纪要），产出产品级 PRD，并在过程中把需求里含糊、缺失、越界的地方揪出来；能基于知识库自决的先代拍并留否决，只有必须由 PM 主观意图/业务取舍决定的才追问。

**北极星**：更少纠错、更准确的 PRD——把返工从"评审时被打回"前移到"生成时就暴露并收敛"。

---

## 它解决什么问题

写 PRD 最大的成本不是打字，是**漏想**——边界没定义、异常没覆盖、跨系统职责算错，到研发评审甚至上线才暴露，返工最贵。

RealPRD 用一套卡中台的领域知识库 + 结构化的思维骨架，在生成 PRD 时强制走完这些容易漏的链路：先用 Core/Product 知识自决并标注依据，不能自决才追问；该交叉验证的验证（术语归属、已有能力、职责边界），该先做现状接地与合理性判断的先接地，该按需求类型套的骨架套上（决策/状态流转/消费写/展示聚合各有各的必查项）。

**边界**：只产出**产品级** PRD，不碰研发侧（无类名/接口/表名），不替代产研评审。

---

## 四段 pipeline

```
业务输入 ──/extract──▶ 需求点+改动点+问题点 ──/design──▶ feature list ──/draft──▶ 产品PRD(含分析+溯源) ──/deliver──▶ 交付版(简洁)
           迭代到问题清零              拆功能点+独立审核       Writer-Reviewer loop              裁剪掉分析过程
```

| 命令 | 阶段 | 干什么 |
|------|------|--------|
| `/extract` | Phase 1 | 从材料抽需求点+改动点+问题点，迭代到问题清零 |
| `/design` | Phase 1.5 | 将已收敛需求池拆成产品级 feature list（功能点清单），由独立 reviewer 审核 |
| `/draft` | Phase 2 | Writer-Reviewer 两 skill 多轮协作，照 feature list 生成含分析和来源标注的产品 PRD |
| `/deliver` | Phase 3 | 从 draft 裁剪出简洁交付版，去掉分析和溯源 |

design 阶段的 feature list 是功能点拆分的权威骨架；draft 只照 feature list 写正文，不重复拆功能点。draft 阶段的 PRD 是**中间产物**——带完整推导链和正文级 `@reasoning` 决策注释，供审阅和迭代；deliver 版剥离这些，是给人看的最终稿。

写正文之前还有一道产出物门禁：新建 `draft/vN.md` 或 `deliver/final.md` 前，必须先交同 PRD 的 `process/source-lookup-record.md`（《口径来源与查找记录》= 查找记录 + 与历史同类 PRD 的比对记录 + 没查到的怎么定）。缺文件或第 1 部分只有模板占位 → 写入被硬拦；门禁上线前已存在的历史稿只提示不拦。第 3 部分逐行复制进 §7 待确认清单，由 Reviewer D0 对账——评审不收没有配套清单的 PRD。例行验收：`python3 hooks/check_source_lookup.py --report docs/prd`。

安全网分两层：写入前硬拦正文与 design feature list 技术泄漏、deliver 分析层残留（含 Unicode 全角/零宽绕过规整）、以及缺失或未填写的《口径来源与查找记录》；写入后给 design feature list 结构/功能点来源/`@reasoning` 覆盖、PRD 溯源覆盖（含 §3-§5 表格业务行、验收和非功能条目）、需求类型结构、`@reasoning` 覆盖和模块维度软提醒（结构类检查同样规整全角/零宽线索），并对 `knowledge/` 写入触发知识写后健康检查（格式/边界/图谱/session advisory，不自动改知识）；任务结束时再跑 L0 硬门禁 + 语义验证，其中 L0 会软提醒 draft 与 design feature list 对齐异常。写入前门禁与 L0 共用同一套 PRD 技术词扫描规则，覆盖类名/接口字段/卡平台字段标识/协议中间件/技术去重术语等，避免两处口径漂移。

---

## 其他命令

| 命令 | 用途 |
|------|------|
| `/ask` | 卡平台业务问答（基于知识库 + 本地代码上下文；codegraph 可用时辅助深查） |
| `/distill` | 从原始材料蒸馏产品认知，填充知识库 |
| `/sync-core` | 从代码库同步最新代码事实到 Core 层 |
| `/harvest` | 终版 PRD 评审通过并上线落地后，提取知识沉淀到知识库（PM 确认后执行） |
| `/learn` | 从当前对话提取可沉淀的业务规则 |
| `/intake` | 从外部对话（截图/文档/聊天）提取知识 |
| `/ground-check` | 检查知识库健康度（格式/来源边界/技术口径边界/陈旧命令引用/过期/缺失/图谱一致性），并按告警类型和证据来源分流到 `/sync-core`、`/learn`、`/distill`、`/intake`；只有终版 PRD 评审通过并上线落地后才分流到 `/harvest` |

---

## 知识库：双层架构

PRD 的准确性靠知识库兜底，分两层：

- **Core 层**（`knowledge/core/`）—— 代码真相，从代码/研发文档提取，生成 PRD 时的**首要事实来源**
- **Product 层** —— 产品验证，PM 确认/口述/已上线终版 PRD 沉淀的业务规则。读取走 `knowledge/product-prd-framework/`（域包 `03_domain_packs/`），写入落 `knowledge/product-facts/`

同一现状事实以 Core 核验；本期明确目标按原始 BRD/最新裁决定义，未决就地标红。目标不同于代码不自动判错，也不写成已上线，具体见 [现状/目标/未决约定](knowledge/process/reality-grounding.md)。

跨模块领域知识（术语表、业务宪法、已学规则、联动规则）在 `knowledge/domain/`；过程规则（需求类型骨架、思维 checklist、现状接地闸门）在 `knowledge/process/`；判断“现状有没有某能力”时优先读 `knowledge/judgment-cards/`（卡片带 frontmatter 元信息，规范见 `knowledge/templates/card-template.md`），卡没覆盖或过时才下钻 Core/源码；`knowledge/_index/cards.json` 是 L0 卡片索引（判断卡 + Core/Product/domain 文件节级锚点，每条带起止行），加载器按 L0→L1→L2 渐进式披露实现最小精确读取，索引由 `bash hooks/build-card-index.sh` 生成、`bash hooks/query-cards.sh` 查询、写入后自动刷新。

---

## 快速上手

1. 在 Claude Code / Codex 兼容环境里加载本 plugin。
2. 把一份 BRD 或需求描述发给它，运行 `/extract`。
3. 处理它输出的 `[产品]` 追问与 `⚠️ [代拍:...]` 项：代拍不对就改，真追问需确认，迭代到问题清零。
4. `/design` 拆 feature list，确认功能点清单已审核收敛。
5. `/draft` 照 feature list 生成产品 PRD，审阅、纠错。
6. 满意后 `/deliver` 出交付版。

**规则来源**：项目所有硬规则来自 PM 的明确纠正和确认；Codex 入口看 [AGENTS.md](AGENTS.md)，Claude Code 入口看 [CLAUDE.md](CLAUDE.md)，两份项目规则保持同步。想了解 AI 协作时遵循的完整约束（核心原则、追问路由、知识库加载），优先看与你运行环境匹配的入口文件。

---

## 质量自检

交付当前稿须显式执行 L0、严格来源和版本绑定检查，不能依赖 Hook 注册或旧稿通过；调用、审核记录和资源定位见 [当前稿交付检查](docs/prd-delivery-checks.md)。

修改 commands、skills、hooks、knowledge 元数据或公开文档后，在完整隔离副本运行全量回归（包含现有未提交内容；测试会重建知识索引，不在用户原库裸跑）：

```bash
bash tests/run-all.sh
```

这套测试会覆盖双 plugin 清单同步、命令与 skill 路由、PRD 写入/L0 门禁、知识库格式/边界/图谱一致性、脚本语法和可执行位等基础契约。若只改单个门禁，可先跑对应的 `tests/test-*.sh`，最后仍以 `tests/run-all.sh` 为准。

---

## 目录速览

```
commands/    11 个斜杠命令
skills/      23 个 skill（加载/审查/写作/编排全由 skill 执行）
agents/      _deprecated/ 历史归档（已全量迁移为 skill）
hooks/       PRD 写入硬拦截 + L0 质量门禁 + 知识库格式/边界/图谱/session 检查
rules/       知识格式规则
knowledge/   双层知识库 + 领域知识 + 判断卡 + 过程规则
docs/        共享说明、设计/评估材料、历史 PRD（非当前业务事实源）
deliverables/ 历史交付物和子 PRD skill 原型（非当前运行入口）
.claude/workflows/ 可选只读研究/评估 workflow（advisory，不写知识库）
```

组件和规则的详细说明见 [AGENTS.md](AGENTS.md) / [CLAUDE.md](CLAUDE.md) 的「硬规则」「知识库加载」和「引用索引」。
