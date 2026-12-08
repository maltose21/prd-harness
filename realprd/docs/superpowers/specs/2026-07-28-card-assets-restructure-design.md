# card 资产按部门标准重构上传设计

> 历史参考：本设计是 RealPRD 能力演进记录，不是当前业务事实源、不是当前执行指令源；若要恢复其中方案，必须先回到 `docs/superpowers/README.md` 的边界说明和当前 `commands/`、`skills/`、`hooks/`、`knowledge/` 核验。

日期：2026-07-28
状态：**已实施**（分支 card-import-v2，commit 78c80e4，51文件，已 push 并核实远程）

## ⚠️ 实施修正（最终方案，覆盖下方初稿的 refund 对标）

初稿对标 refund（套 `card-subdomain-prd-skills/` 中间层 + knowledge 塞进 skill 套件内）。实施中经用户两次纠正 + 遍历全仓发现：**refund 是少数派，paydecision 才是主流**。最终方案改为对标 **paydecision**：

1. **skill 平铺**：10 个 skill 直接放 `domains/finance/skills/02-sub-prd/card/<skill>/SKILL.md`，**去掉中间层**（不套 card-subdomain-prd-skills）。
2. **双落点分工**：
   - `domains/finance/skills/02-sub-prd/card/`：10 skill + knowledge(领域燃料:modules/domain/judgment-cards) + process + templates + AGENTS.md + README.md（43文件）
   - `applications/card/`：core 代码事实按 overview/contracts/model/flows/config/risk **六维度** + pack.yaml（8文件）
3. **剔除通用内容**：`sub-prd-skill-generator`/`sub-prd-reviewer` 两个"通用子PRD生成器/评审器"是跨系统通用能力，**不随 card 专属资产走**，连同其 docs 一并移除（用户指令"common相关的不传"）。process/domain 全部保留（甄别确认都是卡中台域内专属，非跨领域通用）。
4. **core 六维度重组**：用 workflow 按维度并行抽取 8 模块+global，无损保留代码锚点（类名/枚举/行号）。model 维度补跑一轮补全前4模块。
5. 分支从 card-assets-import(旧错误结构) 换成新建 **card-import-v2**（基于 master）。

下方初稿的 refund 对标部分已过时，保留仅作决策演进记录。

---

## 【初稿·已被上方修正取代】原对标 refund 双落点

## 背景与问题

上一批把 card 资产传成了 `domains/finance/{knowledge,skills}/card/`（顶层平铺、非 sub-prd 编号、core 与引擎混放），命中 asset-placement-auditor 检查3，且与仓库所有同类先例不一致。分支 `card-assets-import`（79 文件）作废。

遍历 origin/master 全仓 14 个 application + domains/finance/skills 后确认：card 的正确对标不是 ccs，而是 **refund**。

## 核心判断：card 对标 refund 的"双落点"

refund 是仓库里与 card 内容最同构的先例，它分两处各司其职：

| refund 落点 | 内容 | card 对应 |
|---|---|---|
| `domains/finance/skills/02-sub-prd/refund/refund-subdomain-prd-skills/` | 子PRD生成引擎：5个pipeline skill（每个带references）+ 自带knowledge（领域燃料）+ shared共享规则 + AGENTS.md | card 的 10 skill + agent逻辑 + process/domain规则 + templates + judgment-cards + modules产品层 |
| `applications/refund/knowledge/` | 应用代码事实包：overview/contracts/model/risk 五件套 | card 的 core 层（代码真相，7模块+2聚合） |

关键约束（来自 refund 套件 AGENTS.md 原文）：sub-prd 套件的 knowledge "**不适合放代码扫描结果、类名/方法名、实现细节**"——那些属于 application 层。所以 card 的 core 层（代码事实）必须拆到 `applications/card/`，不能塞进 sub-prd 套件。

## 用户已拍板的三个决策

1. **只搬引擎 + core，弃插件件**：agents/commands/hooks/rules 不搬（realprd 插件专属机制，搬去不运行）。11 个 agent 的协作逻辑提炼进套件的 `AGENTS.md`（对标 refund 做法）。
2. **core 重构成 ccs 六维度**：`applications/card/knowledge/` 按 overview/contracts/model/flows/config/risk 组织。
3. **新开干净分支**：从 master 拉 `card-import-v2`（暂定名），只放正确结构；旧分支 `card-assets-import` 作废。

## 目标结构

### 落点 A：sub-prd 生成引擎

```
domains/finance/skills/02-sub-prd/card/card-subdomain-prd-skills/
├── README.md                      # 套件总览
├── AGENTS.md                      # 目录职责约定 + 11个agent协作逻辑提炼
├── knowledge/                     # PRD生成引擎的"燃料"（产品层+领域规则，非代码事实）
│   ├── modules/                   # 9个产品验证层文件（global+8模块）
│   ├── domain/                    # business-rules/constitution/cross-module/glossary/learned-rules/thinking-factors
│   ├── judgment-cards/            # README + 2判断卡
│   └── (process规则见下)
├── process/                       # 10个过程规则（requirement-type-spines等）
├── templates/                     # draft/deliver/source-annotations
├── extract-pipeline/SKILL.md      # 10个原生skill，每个保持自身references/
├── draft-pipeline/SKILL.md
├── deliver-pipeline/SKILL.md
├── chat-intake/SKILL.md
├── ground-check/SKILL.md
├── knowledge-distill/SKILL.md
├── knowledge-harvest/SKILL.md
├── prd-thinking-extractor/SKILL.md
├── rule-graduation/SKILL.md
├── rule-learning/SKILL.md
├── sub-prd-skill-generator/       # 2个工具skill（从上批带过来）
└── sub-prd-reviewer/
```

（process/knowledge/templates 的确切嵌套层级在实施时对齐 refund：refund 把领域知识放 `knowledge/`、跨skill规则放 `shared/references/`、单skill模板放各自 `references/`。card 的 process 规则属"跨skill共享"，归 `shared/references/` 或独立 `process/`，实施时定。）

### 落点 B：应用代码事实包

```
applications/card/
├── pack.yaml                      # 对标 ccs：id=card, type=application
└── knowledge/
    ├── overview/
    │   └── responsibilities.md    # 卡中台职责+上下游边界（从core各文件"域职责"段+global提炼）
    ├── contracts/
    │   ├── api.md                 # 各模块"对外接口入参出参"段汇总
    │   └── events.md              # RPC依赖/MQ/调用链（从core各文件"RPC依赖"段+_aggregate/call-chains）
    ├── model/
    │   └── data-model.md          # 各模块枚举/常量/领域模型
    ├── flows/
    │   └── flows.md               # 各模块主流程（核销/回滚/推档位等）
    ├── config/
    │   └── configs.md             # 从 _aggregate/config-and-rules 提炼
    └── risk/
        └── common-risks.md        # 各模块"失败处理与降级"段汇总
```

映射可行性已抽验：core 文件章节结构本就接近六维度（如 settlement.md 的 `0.域职责`→overview、`1.对外接口`→contracts、`10-12枚举常量`→model、`3-8主流程`→flows、`9失败降级`→risk），横切重组不需硬造内容。

## 不做什么（YAGNI）

- 不动本地 realprd（用户明确：改动大就只在 /tmp 重组上传，本地保持插件形态可用）。
- 不搬 code-context（918文件源码镜像）。
- 不登记 asset-index.yaml / pack.yaml 不挂 pipeline（延续"零影响别人加载"策略；pack.yaml 仅作应用包自描述，对标 ccs 有但不进 index）。
- 不搬 agents/commands/hooks/rules 原文件。

## 风险

1. **core 六维度重组是内容再加工**，非纯搬运——可能丢失模块粒度的细节。缓解：applications/card/knowledge 各维度文件内保留"按模块分节"，不是抹平成一锅。
2. **agent 逻辑提炼进 AGENTS.md 会损失可执行性**——但用户已确认 agent 是插件专属、搬去本就不运行，AGENTS.md 只需说明协作关系供人读。
3. **路径引用改写**：skill 内引用的 `knowledge/xxx`、`agents/xxx` 需全部改写到新结构，且 core 引用要指向 `applications/card/knowledge/`。抽验命令见实施计划。

## 验证标准

- `git ls-tree` 确认两落点文件都在远程（延续铁律：不只看 push success）。
- 跑 asset-placement-auditor 相关检查项（检查3非编号目录应通过、检查1/7/8/10/12/14 保持通过）。
- 路径引用抽验：套件内无指向旧 `domains/finance/skills/card/` 的残留。
