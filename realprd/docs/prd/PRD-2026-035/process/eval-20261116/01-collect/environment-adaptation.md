# 01-collect / 环境适配记录

| 项 | 本次实况 |
|---|---|
| 宿主 | Zero（Claude Code 内核），模型 Opus 5（1M 上下文） |
| 会话记录格式 | Claude Code JSONL，位于 `~/.claude/projects/-Users-cuizhaoming1-Desktop----/` |
| 被复盘项目 | `/Users/cuizhaoming1/Documents/trae_projects/realprd`（RealPRD，知识库驱动的 PRD 生成系统） |
| PRD 目录 | `docs/prd/PRD-2026-035/` |
| 知识库入口 | 同仓 `knowledge/`（Markdown 章节即知识卡片），含 `core/`、`templates/`、`process/`、`code-context/` |
| 知识库维护方式 | 直接编辑 Markdown；本次**未写入**知识库（meta.yaml `knowledge_write: false`） |
| 程序闸门 | `hooks/validate-prd-l0.sh`（L0 硬门禁）、`hooks/check_prd_focus.py`（聚焦检查，软提醒）、`hooks/validate-prd-source-coverage.sh`（溯源覆盖，慢且有误判） |
| 本次可用能力 | 读写文件 ✅ / Python3 ✅ / Bash ✅ / 子 Agent ✅ / JoySpace 读写 ✅（需 `NODE_EXTRA_CA_CERTS`）/ 慧记检索 ✅ |
| 本次缺失能力 | PIL 不可用（图片处理改用 macOS `sips`）；`validate-prd-source-coverage.sh` 对本稿超时未跑完 |

## 技能执行形态

本次所有 PRD 相关技能（`prd-focused-writing`、`card-prd-reviewer`、`neat-freak`、`read-joyspace`、`pdf` 等）均按会话硬规则用 **Read 工具读取 SKILL.md 后按步骤执行**，不经 Skill 工具调用。因此扫描器的 `skill_calls` / `skill_stats` 为空。

按 prd-process-analyzer SKILL.md「读取 SKILL.md 后按其步骤完成也是技能执行；没有 Skill 工具调用不代表绕过技能」——**空调用序列在此不判为流程偏差**，技能执行证据改由 `knowledge_accesses` 中对 SKILL.md 的 direct_read 与后续动作一致性佐证。
