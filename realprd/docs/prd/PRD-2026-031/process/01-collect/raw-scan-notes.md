# 01-collect/raw-scan-notes.md — 扫描原始信号（脚本输出，未收敛）

## 原始计数（生成段 L1-1091）

- AskUserQuestion 调用：**1 次**（含 1 子问题）——design 阶段"实验落单堆还是商品分堆"（后来 PM 答不上、降级研发核实）
- 正文文字提问事件：**13 次**（含 24 个子问）
- 真人消息：**15 条**（其中"继续"类 6 条、context-continuation 2 条、实质输入 7 条）
- 纠错候选（脚本原始）：2（均为 continuation/命令注入噪音，非真纠错）
- hook_blocks：0；hook_nonblocking_errors：40；permission allow：31
- memory 显式提及：cart-push-no-algorithm-only-jmjy ×1（PM 纠错"购物车没算法"之后写入、当场复述）
- subagent 自报读取清单：0（card- 家族 skill 未接入公共约定——本次分析的已知天花板，但主流程各 skill 调用结果里手写了[读取清单]段，031 的 reviewer/对抗闸/语言合规/completeness 均有落盘，可从产物侧取）

## skill/agent 时序（24 步全成功，1 步无结果）

| 步 | 行 | 时间(09-20~22) | 类型 | 名称 | 结果 |
|----|----|------|------|------|------|
| 1 | 24 | 09-20 09:40 | Skill | card-extract-pipeline | ✅ |
| 2 | 113 | 09:45 | Agent | Explore（代码深查） | ✅ |
| 3 | 146 | 09:47 | Skill | card-brd-logic-critic | ✅ |
| 4 | 228 | 09:56 | Skill | card-reality-gap-checker | ✅ |
| 5 | 273 | 10:00 | Skill | card-question-router | ✅ |
| 6-7 | 287/294 | 10:01-10:02 | Skill | card-scope-filter ×2 | ✅ |
| 8 | 436 | 09-21 02:32 | Skill | card-solution-design | ✅ |
| 9 | 494 | 02:36 | Skill | card-solution-reviewer | ✅ |
| 10 | 577 | 05:48 | Skill | card-draft-pipeline | ✅ |
| 11 | 597 | 05:49 | Skill | card-prd-writer | ✅ |
| 12 | 604 | 06:03 | Skill | card-prd-reviewer | ✅(假成功) |
| 13 | 704 | 07:33 | Skill | card-prd-reviewer | ·（模型错误，无结果） |
| 14 | 720 | 07:36 | Skill | card-prd-reviewer | ✅（重试成功=Round1） |
| 15 | 764 | 08:40* | Skill | card-prd-writer | ✅（v2） |
| 16 | 771 | 08:27 | Skill | card-prd-reviewer | ✅（Round2） |
| 17 | 810 | 08:40 | Skill | card-reality-gap-checker | ✅（对抗闸） |
| 18 | 823 | 08:57 | Skill | card-prd-writer | ✅（v3） |
| 19 | 835 | 09:33 | Skill | card-prd-reviewer | ✅（Round3） |
| 20 | 886 | 09:47 | Skill | card-deliver-pipeline | ✅ |
| 21 | 949 | 09:49 | Skill | card-language-compliance | ✅（deliver 第一轮） |
| 22 | 954 | 10:05 | Skill | card-completeness-checker | ✅ |
| 23 | 980 | 10:12 | Skill | card-language-compliance | ✅（复检） |

*步骤12-14 时间乱序：L704（07:33 失败调用）在 L720（07:36 重试）前，L604/L704/L720 三次 card-prd-reviewer 调用中 L704 无结果（本会话摘要记录的模型错误"Claude-Opus-4.8-joybuilder may not exist"），语义上是"一次失败重试"，收敛为 Round1 审查 = L720。

## 数据可得性体检（7 项）

| 项 | 状态 | 说明 |
|----|------|------|
| 提问（AskUserQuestion+正文问句） | ✅ | 1 弹窗 + 13 正文事件 |
| token/耗时 | ✅（粗） | input 36.3M / output 234K；4 个 subagent 有独立 token/时长 |
| skill/agent 调用 | ✅ | 23 步 Skill + 1 Agent 全序列 |
| hooks 生效记录 | ✅ | UserPromptSubmit 19 次注入"说人话"硬规则等；**真拦截 0 次** |
| memory 显式提及 | ✅（下限） | 1 条（cart-push-no-algorithm-only-jmjy） |
| subagent 自报读取清单 | ❌ 脚本未识别 | card- 家族未接公共约定；**但主流程把各 fork skill 返回的[读取清单]段落手动归档进了 review-log.md/metrics.md**，产物侧可取，transcript 侧不识别 |
| 知识库文件命中 | ✅ | 37 个文件 512 次提及 |
