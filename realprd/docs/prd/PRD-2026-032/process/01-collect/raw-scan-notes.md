# 原始扫描记录

## 命令

```bash
python3 ~/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py \
  0ed851bb-...-83b0.jsonl 25e5128c-...-bb0e.jsonl   # 汇总+分文件
# --json 存 /tmp/prd032-scan/scan.json (797KB)
```

## 摘要（原始信号，清洗前）

- AskUserQuestion：0（本项目惯例正文文字追问）
- 文字追问候选：11 轮 17 问；真人输入事件 28 条
- 纠错候选：1（误报，剔除）
- 决策断言：44（内容类 40；越权候选 18 原始上限）
- skill：17 次调用 15 个 skill 全 ✅；subagent 0
- 知识文件命中：486 次 / 43 文件（冗余比 0.91）；代码仓 0；code-context 提及 106
- token：input 46.1M（含 cache）、output 432K；跨度 09-20 09:35 → 09-21 08:17（含隔夜）
- hooks：无 block/deny 拦截；41 次非阻断错误
- 污染：S2 L239 起 prd-process-analyzer 注入 → 分析范围截至 L238
- 体检：7 项 ✅，memory 显式提及 ❌、subagent 自报清单 ❌（card- 家族未接入公共约定）

## 取证补充

- S1-L788 PM 形态反馈原文：「整体没什么问题，但是有一些啰嗦，把资损高危部分去掉」
- S1-L795 起 15 次「Prompt is too long · automatic compaction failed: API Error: 400 模型服务调用失败」
- S1-L871~L915 守门纠错重发 6 次（1 次「＞1000」+5 次「≥1000」，全失败）
- deliver/final.md grep「资损高危」= 0 → PM 反馈落实验证 ✅
