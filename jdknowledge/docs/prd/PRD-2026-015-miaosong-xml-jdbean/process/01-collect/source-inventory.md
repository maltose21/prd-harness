# 采集来源清单

- transcript：`/Users/cuizhaoming1/.claude/projects/-Users-cuizhaoming1-Desktop----/253d268e-a696-4292-9593-2565087b35b4.jsonl`（Claude Code 原生 JSONL，2832 行，6.6MB，时间 2026-10-30T03:12 至 2026-11-06T09:08）。
- 转换：`convert_transcript.py --format claude` 产出 normalized.jsonl（2875 行）+ normalized.map.json；auto 识别误判为 one，改用 claude 成功。
- 锁定范围：本次 PRD 生成结束于 round 19（normalized line 2678），round 20 起为复盘过程；扫描 `--until-line 2678` 得 scan-prd-only.json。
- 产物目录：`/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/docs/prd/PRD-2026-015-miaosong-xml-jdbean/`。
- 初版认定：draft/v1.md（77 行，首份完整 PRD 工作稿）；终版认定：deliver/final.md（65 行，交付版）。
