# PRD-2026-032 证据映射（结论 → 可回溯证据）

## 数字复算命令

```bash
# 转录扫描（提问/互动/决策/skill/hooks/token 全量原始信号）
python3 ~/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py \
  ~/.claude/projects/-Users-cuizhaoming1-Documents-trae-projects-realprd/0ed851bb-daa0-4f95-af4a-94d0a52483b0.jsonl \
  ~/.claude/projects/-Users-cuizhaoming1-Documents-trae-projects-realprd/25e5128c-822e-4d2b-b941-702bfee4bb0e.jsonl

# 会话死亡取证
grep -n "Prompt is too long" <S1.jsonl>   # L795-L919 共 15 次 API 400
# PM 守门重发取证：S1-L871/879/890/897/908/915（6 次）

# PM 反馈落实验证
grep -c "资损高危" docs/prd/PRD-2026-032/deliver/final.md   # = 0

# 守门举例算术复算（例 2）
python3 -c "from fractions import Fraction as F; print(F(360,1560), F(600,2600))"  # 23.08% 并列 → E3(1200)≥1000 → 回退 E1(100)

# 改造点评分复算
python3 ~/.claude/skills/prd-changepoint-scorer/scripts/score.py \
  docs/prd/PRD-2026-032/process/changepoint-score/changepoints.json
```

## 关键结论 ↔ 证据对照

| 结论 | 证据位置 |
|------|---------|
| AI 提问 0 弹窗 + 6 轮实质文字互动 | scan ai_question_events + cleaned-signals.md |
| PM 真实纠错 3 次 | S1-L788（形态）/ S1-L871→S2-L4（守门）/ S2-L193（AI 自查） |
| S1 会话死亡（12 次继续+6 次重发失败） | S1-L795-L919 |
| skill 17 次调用 15 个全成功 | scan skill_sequence + skill_stats |
| ②轮 writer/reviewer 未真调 skill | S2 skill 序列仅 card-draft-pipeline L24 |
| 初始输入覆盖率 ~18%（3/17 细规则） | env0-raw-brd.md vs deliver/final.md §3 |
| 改造点 100/100、需人核 3 | changepoint-score/scored.json |
| 知识库 8 组核心查询全命中 | kb-inventory.md 逐条 |
| 越权代拍 0（候选 18 收敛） | process5-points.md §2 |
| 3 次纠错无一因知识库缺失 | root-cause-table.md |
