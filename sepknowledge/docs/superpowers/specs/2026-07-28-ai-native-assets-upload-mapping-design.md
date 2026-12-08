# 积分商城资产上传到 ai-native-assets — 映射方案

> 目标仓：`git@coding.jd.com:finance_ai/ai-native-assets.git`（共享部门仓，master，PR-only）
> 本地路径：`~/jd-repos/ai-native-assets`
> 日期：2026-07-28

## 一句话原则

**所有内容进 `points-mall/` 命名空间，按目标仓的阶段文件夹归位，绝不改动/覆盖任何已有文件。** 只新增 `points-mall/` 子目录，别人的系统零影响。

依据：
- 冯英龙群内要求「放 skill 请放到各自阶段、各自领域目录下」（截图范式：`domains/finance/skills/02-sub-prd/Invoices/`）
- PM 要求「skill、知识库放我们自己的部分，不影响别人」
- 目标仓 README §更新原则：common/domains 禁放应用专属内容；全部走 PR

## 四个已定决策

1. **按层忠实拆分** → 收敛为：全进 finance 域的 points-mall 角落
2. **common 层方法论**（我的 pipeline skill + 7 通用 knowledge）→ 不进他们 common，进 points-mall 自己角落（避免和他们已有 main-prd-generator/prd-reviewer 打架）
3. **上传范围** = 知识 + 技能 + 直接配套（templates/node-contracts/pipeline）；**不传**插件运行件（commands/hooks.json/rules/仅 hook 逻辑源的 agents/_meta）
4. **交付方式** = 建 feature 分支 → 本地 commit → 停下给你看 diff → 你确认后才 push/PR

## 映射表

### ① 知识库 → `domains/finance/knowledge/points-mall/`

| 源 | 目标 | 文件数 |
|----|------|--------|
| `common/knowledge/*.md` | `domains/finance/knowledge/points-mall/_method/` | 7 |
| `domains/finance/knowledge/**`（保留原子目录 architecture/ 等） | `domains/finance/knowledge/points-mall/**` | 99 |

（我的 `prd-standard.md` 是积分商城 L0/L1/L2 口径，和他们已有的通用 `common/knowledge/requirements/prd/prd-standard.md` 不同 → 隔离进 `_method/`，不覆盖）

### ② 技能 → `domains/finance/skills/<阶段>/points-mall/<skill>/`

24 个 skill 全部落在 finance 域的阶段文件夹里（阶段文件夹目标仓已存在，只在其内新增 `points-mall/` 子目录）。每个 skill = SKILL.md（部分带 template.md），整目录搬。

**00-knowledge/points-mall/**（知识运营类，10 个）
`knowledge-loader`, `chat-parser`, `distill-extractor`（源自我的 common）+ `knowledge-distill`, `chat-intake`, `ground-check`, `knowledge-harvest`, `rule-learning`, `rule-graduation`, `prd-thinking-extractor`（源自我的 domains/finance）

**01-main-prd/points-mall/**（PRD 产出+审查类，13 个）
`extract-pipeline`, `draft-pipeline`, `deliver-pipeline`, `prd-writer`, `completeness-checker`, `language-compliance`, `question-router`（源自我的 common）+ `prd-reviewer`, `extract-reviewer`, `terminology-verifier`, `scope-filter`, `architecture-mapper`, `prototype-generate`（源自我的 domains/finance）

**03-design-trd/points-mall/**（技术方案设计类，1 个）
`solution-design`（证据链技术方案草案 = 天然设计阶段）

### ③ 应用事实 → `applications/points-mall/`

积分商城是一个系统的 3 个模块，合成一个 app：
```
applications/points-mall/
  pack.yaml                  ← 新写（列 3 模块）
  exchange/knowledge/*.md
  ware-stock/knowledge/*.md
  point-pay/knowledge/*.md
```

### ④ 配套契约与流程

| 源 | 目标 |
|----|------|
| `node-contracts/scenario/*.yaml` | `node-contracts/scenario/points-mall/*.yaml` |
| `node-contracts/program/*.yaml` | `node-contracts/program/points-mall/*.yaml` |
| `pipeline-templates/points-prd-flow-v1.yaml` | `pipeline-templates/finance/points-mall-prd-flow-v1.yaml` |

（node-contracts 内部引用 `pack: common, name: extract-pipeline` 等，搬入后按新路径就地订正，使其在 points-mall 内自洽）

## 明确不做

- 不编辑根 `asset-index.yaml`（共享文件，编辑=影响别人的索引）。是否注册留 PR 描述里问维护者，本次不动。
- 不动他们任何已有文件、目录、README、pack.yaml。
- 不传 commands/hooks.json/rules/agents/_meta（目标仓非插件仓，无对应位；这些是本地 Claude 插件运行件）。

## 校验点（写完后自查）

1. `git status` 只出现 `points-mall/` 新增路径 + `applications/points-mall/` + node-contracts/pipeline 新增，**无任何 M（修改）**。
2. skill 目录都在 `<阶段>/points-mall/` 下，无散落。
3. node-contracts YAML 内部 skill 引用路径已订正、无悬空。
4. 停在本地 commit，不 push。

## 交付步骤

1. 在 `~/jd-repos/ai-native-assets` 建分支 `feat/points-mall-assets`
2. 按上表 copy（保留目录结构）
3. 写 `applications/points-mall/pack.yaml`，订正 node-contracts 引用
4. 本地 `git add` + commit（不 push）
5. 展示 `git status` + `git diff --stat` + 文件树，停下等确认
