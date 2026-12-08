---
name: realprd-skill-observer-card-prefix
description: realprd(卡中台) 23 skill 加 card- 前缀接入 skill-observer 采集；三步机制（前缀+团队库+symlink）
metadata:
  type: reference
---

2026-08-13 把 realprd（卡中台 PRD 系统）的 23 个 skill 接入部门 **skill-observer** 采集客户端，让团队 Grafana 能统计卡中台 skill 使用。

**做了什么：**
- 23 个真 skill（21 个在 `skills/` + 2 个框架 skill 在 `deliverables/`；`_regression-output/` 下的 card-platform/ccs 是回归产物，已排除）全部加 `card-` 前缀（目录名 + frontmatter name + 96 处功能引用同步）。
- 复制进团队库 `~/jd-repos/ai-native-assets`：14 个 PRD 生产类放 `domains/finance/skills/02-sub-prd/card/`，9 个知识运营类放 `00-knowledge/card/`。团队库 push 到分支 feat/sep-assets-on-master（commit f8be53b）。
- symlink 到 `~/.claude/skills/` 让 Claude Code 可调。
- 10 套本地 tests 全过（改了 test-parallel-agents.sh 第 24 行的 agent 列表加前缀）。
- 实测 `card-knowledge-loader` 真实调用 → 采集命中团队库路径 `02-sub-prd/card/card-knowledge-loader` → 上报成功。

**关键事实：**
- realprd 是**非 git 仓库**，本地改动不用 commit。
- realprd 的 skill 平时没被当 plugin 加载，靠 symlink 到 `~/.claude/skills/` 才能被 Skill 工具调用+采集。
- 采集只认团队库里的 name，复制进团队库后要删 `~/.local/share/ai-skill-observer/asset-skill-scope.json` 刷客户端缓存。

**How to apply:** realprd 新增 skill 要被采集，走三步——①加 card- 前缀 ②复制进团队库 ai-native-assets 的 card/ 目录 + 刷缓存 ③symlink 到 ~/.claude/skills/。完整机制与另两项目见 sepknowledge 的 skill-observer memory（同一套，前缀分别 sep-/card-/jdbean-）。
