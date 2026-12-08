# 采集数据记录 — PRD-2026-027 / source-inventory.md

## 范围锁定
- 复盘对象：PRD-2026-027 订单列表页增加品牌卡&品类卡推卡（变更版）
- 生成全程在单一 session：`3027425f-81de-4c6e-bae3-e96d4908e05b.jsonl`（297命中，压倒性）
- 其他 jsonl 的 1-9 命中为别会话偶然提及旧编号/别需求，剔除
- **污染截断**：L1048 起为复盘请求（PM修订版比对+/prd-process-analyzer），扫描用 `--until-line 1047` 只统计生成

## 扫描命令
`python3 ~/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py 3027425f-...jsonl --until-line 1047`

## 落盘产物
- extract/v1.md、answers.md；draft/v1.md、review-log.md；deliver/final.md；meta.yaml、sources/01、process/metrics.md
- 差异比对基准：桌面【待评】交付版PDF（外部）

## 客观原始信号（未收敛）
- AskUserQuestion 弹窗 3 次（8子问题）；AI文字追问候选 8 轮；真人消息 9 条；纠错候选 **0**
- Skill真invoke：extract/draft/deliver-pipeline 各1；Agent(general-purpose) 7 次
- token：input 1.01亿(含cache)、output 39.3万；跨度 08-17 07:46→08-19 01:59（含隔夜）

## 数据可得性
✅ 提问/真人互动/AI追问/token/skill/hooks/知识库命中；❌ memory显式提及、subagent自报读取清单

## 知识库命中（15文件，Read实证）
core/global(20)、glossary(19)、core/recommendation(16)、modules/global(15)、requirement-type-spines(12)、draft-template(11)、core/shop-display(10)、constitution(10)、thinking-factors(9)、learned-rules(8)、modules/recommendation(8)、core/recharge(6)、meal-card(5)、thinking-model-checklist(5)、core/my-cards(4)。代码仓查询：无（本次纯靠 core 层知识，未下钻源码；闸门2 subagent 自称查源码但主 transcript 无 git/grep 代码痕迹→标下限）
