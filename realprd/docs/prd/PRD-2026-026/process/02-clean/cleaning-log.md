# 加工/清洗记录 — PRD-2026-026

## 输入
- `01-collect/raw-scan-notes.md`
- `scan_transcript.py` JSON 输出

## 处理动作
- 使用 `--exclude-contamination` 排除 L1004 之后的 prd-process-analyzer 自污染内容。
- 将 `AskUserQuestion=0` 保留为“0 次弹窗”，不等价为“0 提问”。
- 将 assistant 正文追问纳入 AI 问题：L47 补材料、L211 三个产品口径问题、L512 严口径二次拍板、L678 交付放行、L745 收尾提议。
- 将 L745 的 Artifact/Word 收尾提议标为 `handoff_offer`，不把 L751 的“不卡余额”误配成它的回答。
- 将 L751 “我想了下，不卡余额了，重新生成”纳入纠错候选和真实纠错。

## 输出
- 清洗后事实写入 `02-clean/cleaned-signals.md`。

## 证据/命令
- `suggested_scan_ranges`: L1004 污染，安全范围 L1-L1003。

## 待确认/风险
- L47 的“你倾向哪个”实际是补材料请求，不是产品口径问题，报告中单独写“群聊原文/截图能不能补上”。
