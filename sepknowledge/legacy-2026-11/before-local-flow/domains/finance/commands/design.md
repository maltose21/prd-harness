---
description: 对 extract 判定为"要改底层"的需求点出技术方案草案（证据链+codegraph实锤+对抗），供产研评审。不替代评审、不生成代码。
argument-hint: PRD id + 需求点（或指定 extract 里标了 🔧建议走/design 的需求点）
allowed-tools: ["Read", "Grep", "Bash", "Agent", "AskUserQuestion", "Skill", "Write"]
---

# /design — 技术方案设计（Phase 2.5，按需）

对 **extract Step 4.5 判定为"要改底层"** 的需求点出方案草案。判"复用/配置"的需求点不该调本命令（那是过度设计）。

## 执行方式

先调用 sep-knowledge-loader skill（`common/skills/sep-knowledge-loader/`）加载本需求相关的 gap 判定、失效模式、架构/code-context 与模块知识，作为 /design 五段证据链的上下文底盘。
必须消费 loader 输出的「新鲜度告警」：过期 code-context/架构知识只能作为查证线索，现状层的实锤必须来自 codegraph 或 `~/jd-repos/<repo>` + `origin/release` 实时取证；若无法补证，方案草案标盲区，不能把过期知识写成 `[from:代码]` 实锤。

加载 sep-solution-design skill（`domains/finance/skills/sep-solution-design/`）执行**五段证据链 + 对抗**。核心不可省略项：
- 五段：现状（codegraph query，两仓都查）→ gap → 改造（callees）→ **影响面（impact，强制查不许猜）** → 验证（失效模式库审）。
- 每个技术判断标 `[from:]`：实锤 / 推测 / 盲区 严格分开。
- **强制对抗（两阶段）**：产出后起干净 subagent（带 codegraph）——①查产出物：打穿方案五段实锤/影响面；②查思考过程：读 reasoning「方案决策」块，拿代码事实反驳（why 的 file:line 查无实据/取舍轴与 why 矛盾/置信虚高）。致命洞→回退（方案层重做 or 回弹 extract 重判）。对抗产出落 `design/<需求名>.adversary.md` 供审计。
- 降级：查不到先查全两仓+裸grep，仍无才标 `🔧 待产研确认`，严禁没查就标盲区。

## 前置

- 依赖 extract 产出（需求点已判"要改底层"）。若需求点还没判定，先跑 /extract。
- 判据见 `domains/finance/knowledge/gap-judgment.md`；契约见 `node-contracts/scenario/design.yaml`。

## 产出

- `docs/prd/<id>/design/<需求名>.md`（方案草案，供产研评审）
- `docs/prd/<id>/design/<需求名>.reasoning.md`（推理轨迹，对抗阶段2 必查）
- `docs/prd/<id>/design/<需求名>.adversary.md`（对抗报告：阶段1洞分级+阶段2 reasoning反驳，供审计）

## 边界（红线）

- **供产研评审的草案，不替代评审、不担终责**；不生成代码（不做 codegen/test）。
- 技术细节留 design 文件，**不进产品 PRD 正文**（draft 只读它翻译成产品语言）。
