---
name: jdknowledge-skill-observer-jdbean-prefix
description: jdknowledge(京豆) 24 skill 加 jdbean- 前缀接入 skill-observer 采集；三步机制（前缀+团队库+symlink）
metadata:
  type: reference
---

2026-08-13 把 jdknowledge（京豆 PRD 系统）的 24 个 skill 接入部门 **skill-observer** 采集客户端，让团队 Grafana 能统计京豆 skill 使用。

**做了什么：**
- 24 个 skill（common/skills 16 + domains/finance/skills 8）全部加 `jdbean-` 前缀（目录名 + frontmatter name + 功能引用同步）。
- 复制进团队库 `~/jd-repos/ai-native-assets`：15 个 PRD 生产类放 `domains/finance/skills/02-sub-prd/jdbean/`，9 个知识运营类放 `00-knowledge/jdbean/`。团队库 push 到分支 feat/sep-assets-on-master（commit bc602df）。
- symlink 到 `~/.claude/skills/` 让 Claude Code 可调。
- 本地是 git 仓库，改名已本地 commit（8e6c33e，只提改名相关，docs 遗留未提）。
- 实测 `jdbean-knowledge-loader` 真实调用 → 采集命中团队库路径 `02-sub-prd/jdbean/jdbean-knowledge-loader` → 上报成功。

**遗留（诚实交代）：**
- `tests/test-parallel-agents.sh` 有 1 条**既有失败**（断言 grep 英文 "verification"，但 skill 正文写中文"并行验证"）——改名前就失败，与前缀无关，没篡改 skill 正文去凑测试。

**How to apply:** jdknowledge 新增 skill 要被采集，走三步——①加 jdbean- 前缀 ②复制进团队库 ai-native-assets 的 jdbean/ 目录 + 删 `~/.local/share/ai-skill-observer/asset-skill-scope.json` 刷缓存 ③symlink 到 ~/.claude/skills/。本地是 git 仓库改名后要 commit。完整机制与另两项目（sep-/card-）同一套。
