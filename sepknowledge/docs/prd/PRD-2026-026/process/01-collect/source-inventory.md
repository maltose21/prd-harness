# 来源清单

## Transcript（2 个，均已验存在）

| 文件 | 角色 | 扫描范围 | 依据 |
|------|------|---------|------|
| 3a4f19bc-fa72-4427-b661-ecef0e07e4cd.jsonl | 主生成会话（全流程：慧记输入→代码取证→draft→deliver→三轮精简） | L1→L753（--until-line 753，压缩摘要从 L754 起） | L5 首条真人消息=本次需求原话；L753 前为生成+评估启动 |
| 9ea0aec2-4922-47d0-8746-ce991a9f015d.jsonl | joyclaw 临时会话（慧记内容获取，本次 PRD 的输入采集） | 全文 | L38 tool_result 含慧记完整内容整理；--reset-after 一次性会话 |

## 排除的 session（含"人群包"关键词但非本次生成）

- 1f86bb36（安全 review 任务，2026-09-29，0 次汪贝）
- bec262ee / ac2f4618（2026-09-16 旧任务，0 次汪贝）

## 污染处理

主会话扫描脚本自报污染标记（L322/L497 skill 注入），但这两处是 **sep-draft-pipeline / sep-deliver-pipeline 的 Skill 调用注入**，本身就是本次 PRD 生成流程的一部分（不是复盘污染——本次复盘发生在 L754 之后的压缩新段）。故用 --until-line 753 截断（天然截在压缩边界），不做 --exclude-contamination。

## 落盘产物

- draft/v1.md + v1.reasoning.md + review-report-v1.md + v2.md + v2.reasoning.md
- deliver/final.md（33 行终版）+ final.docx
- process/gap-evidence-v1.md（代码取证存档）
- process/metrics.md（Phase 3 指标，注意：写于 105 行版，行数已过时）

## 扫描命令（可复算）

```bash
cd ~/.claude/projects/-Users-cuizhaoming1-Documents-trae-projects-sepknowledge
python3 ~/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py 3a4f19bc-fa72-4427-b661-ecef0e07e4cd.jsonl --until-line 753
python3 ~/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py 9ea0aec2-4922-47d0-8746-ce991a9f015d.jsonl
```
