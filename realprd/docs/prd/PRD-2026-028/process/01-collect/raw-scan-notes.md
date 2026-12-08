# 01-collect · 原始扫描记录

## 扫描命令
`scan_transcript.py b937f6e8…jsonl --exclude-contamination`

## 原始信号（未收敛，客观计数）
| 信号 | 值 |
|------|-----|
| AskUserQuestion 弹窗 | 0 次 / 0 子问题 |
| AI 文字追问候选（ai_question_events） | **3 轮 / 11 个问题**（全文字，无弹窗） |
| human_input_events | 2 条（1 业务/规则补充、1 方向/决策） |
| 真人文本消息 | 2 条 |
| 纠错候选 | 0 条 |
| 时间跨度 | 2026-08-17 09:39 → 2026-08-18 03:09（约17.5h，含隔夜） |
| input token | 13,536,259（含缓存） |
| output token | 242,222 |
| Skill 调用 | card-extract-pipeline ×1、card-brd-logic-critic ×1 |
| subagent | general-purpose ×2（≈230s、≈553s；token NaN/40） |
| 阶段关键词命中 | extract 86 / design 3 / draft 16 / prototype 1 / deliver 6 |

## skill/agent 执行序列（timestamp 排序，全 ✅）
1. L15 card-extract-pipeline ✅
2. L163 card-brd-logic-critic ✅
3. L170 general-purpose ✅（逻辑闸门）
4. L174 general-purpose ✅（事实闸门）
- 成功率均 100%，无失败重试

## AI 文字追问 3 轮原始落点
- L203：Q1 计算归属"成品 vs 原始系数"（提取正文第一阻塞问题）
- L264：收尾复述 Q1 为总闸 + 主动 offer 整理发群话术
- L278：把 6 问题整理成发 Mason/Ingrid/研发的话术

## 污染
L286 起 `prd_process_analyzer_skill_injection` → 已截到 L285。单文件无需分段。

## 待确认/风险
- ai_question_events 是候选，需在 02-clean 剔除客套/收尾 offer，判真实追问轮次。
