# 京豆知识库两套体系阶段映射契约

> 本契约只记录当前权威映射，不包含实施改造动作。阶段、skill、命令映射以 `engine/nodes.py` 中 `WRITER_SKILLS`、`COMMAND_GUIDES`、`UPSTREAM_PHASES` 三个字典为一手真相源；产物目录以当前引擎 `_artifact_dir()`、`_next_artifact_path()` 和样板 `docs/prd/PRD-2026-008-plus-shop-blacklist-e2e/` 为依据。

## 1. 阶段对照表

| 引擎阶段名 | jdbean skill | A 套命令 | 产物目录名 | 产出文件 |
|---|---|---|---|---|
| `input_intake` | `jdbean-extract-pipeline` | `commands/intake.md + commands/extract.md` | `input_intake/` | `vN.md`；样板另有 `_input.md`、`answers.md` 作为原始输入/补充回答 |
| `routing` | `jdbean-knowledge-loader` | `commands/ask.md + commands/extract.md` | `routing/` | `vN.md` |
| `outline` | `jdbean-prd-writer` | `commands/design.md + commands/draft.md` | `outline/` | `vN.md` |
| `draft` | `jdbean-draft-pipeline` | `commands/draft.md` | `draft/` | `vN.md`、`vN.reasoning.md`、`review-log.md`；gate 后有 `gate-result.json` |
| `review` | `jdbean-prd-reviewer` | `commands/ground-check.md + commands/draft.md` | `review/` | `vN.md`；gate 后有 `gate-result.json` |
| `compress` | `jdbean-deliver-pipeline` | `commands/deliver.md` | `deliver/` | `final.md`；后续版本为 `final-vN.md`；gate 后有 `gate-result.json` |
| `feedback` | `jdbean-rule-learning` | `commands/learn.md + commands/harvest.md` | `feedback/` | `vN.md` |

补充：`routing` 阶段的 `jdbean-knowledge-loader` 只读取当前总账、能力地图、域知识包和 `applications/<仓>/system_facts/`；TRD 灌料事实以 `TRD-批次N` 来源标记进入 `system_facts` 后，按已验证业务事实加载。旧 `applications/<仓>/knowledge/`、旧 `domains/*/knowledge/`、旧 `common/knowledge/` 不再是当前 routing 数据源。

## 2. 产物契约

标准落点为 `docs/prd/<PRD-ID>/`，主线 7 阶段对应目录如下：

```text
docs/prd/<PRD-ID>/
├── input_intake/
│   ├── _input.md
│   ├── answers.md
│   └── vN.md
├── routing/
│   └── vN.md
├── outline/
│   └── vN.md
├── draft/
│   ├── vN.md
│   ├── vN.reasoning.md
│   ├── review-log.md
│   └── gate-result.json
├── review/
│   ├── vN.md
│   └── gate-result.json
├── deliver/
│   ├── final.md
│   ├── final-vN.md
│   └── gate-result.json
└── feedback/
    └── vN.md
```

- 普通阶段正文版本命名为 `vN.md`；当前引擎对非 `compress` 阶段的下一版路径生成规则是 `docs/prd/<PRD-ID>/<phase>/vN.md`。
- `compress` 阶段 → `deliver/` 目录，阶段名与目录名不一致；首版交付文件为 `final.md`，后续版本为 `final-vN.md`。
- `gate-result.json` 是引擎 gate 缓存文件名，路径落在当前阶段的产物目录；样板中已出现 `draft/gate-result.json` 与 `review/gate-result.json`。
- `draft` 阶段同时产 `vN.reasoning.md`，用于内部推理轨迹；`review` 阶段读取 draft reasoning 做两阶段隔离读，当前未见 `review/vN.reasoning.md` 的代码证据。
- `input_intake/_input.md`、`input_intake/answers.md`、`review/answers.md` 是当前样板中的输入/补充回答文件，不是 `WRITER_SKILLS` 或 `COMMAND_GUIDES` 的阶段映射键。

## 3. 阶段依赖

以下依赖逐项来自 `UPSTREAM_PHASES`，顺序保持字典原文顺序：

| 当前阶段 | 依赖的上游产物 | 人读说明 |
|---|---|---|
| `input_intake` | 无 `UPSTREAM_PHASES` 条目 | 入口阶段；优先读取 `docs/prd/<PRD-ID>/input_intake/_input.md` 等原始需求材料。 |
| `routing` | `input_intake`、`extract` | 依赖输入澄清产物和 A 套 `/extract` 产物/材料。 |
| `outline` | `routing`、`design`、`extract`、`input_intake` | 依赖路由结果、A 套 `/design` 与 `/extract` 产物/材料，以及输入澄清。 |
| `draft` | `outline`、`design`、`extract`、`routing`、`input_intake` | 依赖大纲、A 套方案/提取材料、路由结果和输入澄清后再起草正文。 |
| `review` | `draft`、`outline`、`extract` | 依赖草稿、大纲和 A 套 `/extract` 材料做独立评审。 |
| `compress` | `review`、`draft` | 依赖评审结论和草稿，输出到 `deliver/`。 |
| `feedback` | `compress`、`review`、`draft` | 依赖终版交付、评审结论和草稿回写反馈。 |

说明：`UPSTREAM_PHASES` 中的 `extract`、`design` 是按字典原文保留的上游名，不属于 B 套 7 个引擎阶段名；引擎查找上游时会按这些名字到 `docs/prd/<PRD-ID>/<upstream>/` 下找最新 `vN.md`。

## 4. 对不上的命令

以下命令存在于 `commands/*.md`，但未出现在 `COMMAND_GUIDES` 任一阶段映射中，标记为“仅 A 套”：

| 命令 | 标记 | 职责 | 不在主线 7 阶段的原因 |
|---|---|---|---|
| `commands/distill.md` | 仅 A 套 | P5 知识蒸馏入口：从确认材料沉淀域包候选，不读 `legacy/`。 | 它服务知识沉淀候选，不是单份 PRD 从输入到反馈的主线阶段。 |
| `commands/extract-thinking.md` | 仅 A 套 | P5 思维提炼入口：从真实 PRD 提炼需求判断和评审模式。 | 它服务模式/训练材料提炼，不是主线 PRD 产物阶段。 |
| `commands/sync-core.md` | 仅 A 套 | P5 源码事实同步入口：从权威源码刷新 `system_facts` 与能力候选。 | 它服务源码事实与能力地图维护，不是单份 PRD 生成链路阶段。 |

## 待领导定

- 已澄清：故意设计，非 bug。`compress` 阶段与 `deliver/` 目录名不一致；原理：`engine/nodes.py` 三处特判把 `compress` 对到 `deliver/` 目录、用 `final*.md` 匹配最新产物，并产出 `final.md` / `final-vN.md`，其中 `final.md` 表达终版命名。
- 已澄清：故意设计，非 bug。`UPSTREAM_PHASES` 当前包含 `extract`、`design` 这两个非 B 套 7 阶段名；原理：`engine/nodes.py` 的 `_upstream_material` 遍历上游，并到 `docs/prd/<PRD-ID>/<上游>/` 读取 A 套人工命令 `/extract`、`/design` 的可选前置产物。
- 已澄清：故意设计，非 bug。`jdbean-extract-pipeline` skill 文本仍出现 `extract/vN.md` 产物写法，而引擎 `input_intake` 阶段落点为 `input_intake/vN.md`；原理：被引擎 `input_intake` 阶段调用时，`engine/nodes.py` 的 `_writer_prompt` 会注入 `input_intake/vN.md` 落点并覆盖 skill 文本里的 `extract/` 默认，被 A 套 `/extract` 调用时仍落 `extract/`。
- 存疑观察，待代码佐证。当前代码与样板能确认 `draft/vN.reasoning.md`，review 阶段读取该 reasoning；未见 `review/vN.reasoning.md` 的代码证据。
- 本轮阻塞：无。
