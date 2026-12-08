# 真实生成流程分析 — PRD-2026-027

## 输入
- `scan_transcript.py --until-line 1047 --json` 的 `skill_sequence`、`skill_stats`、`agent_stats`、`flow_analysis`、`knowledge_accesses`、hooks/memory 扫描结果。
- `process/metrics.md` 的阶段小结、writer 失败、Writer-Reviewer loop 和 deliver 语言/结构检查记录。

## 实际执行账本

| 步骤 | 阶段 | 执行形态 | 名称 | 真 invoke? | 次数/成功率 | 成败 | 产出/影响 | loop/偏差 | 证据 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | extract | Skill 工具 | `card-extract-pipeline` | 是 | 1/100% | ✅ | 启动提取阶段 | 符合理想主链 | transcript L18；skill_stats |
| 2 | extract | Read/Bash 命令 | 直接 Read 核心知识库 + 关键词检索 | N/A | 知识库访问 27 条中的主体部分 | ✅ | 查 core/modules/process/domain 文件；搜“事业部、品类卡、cardType、buId”等词 | 支撑判断旧材料不能照搬；但没查到真实调用方 | Read L62-L132/L174；Bash L163/L168 |
| 3 | extract | Agent 工具 | `general-purpose` ×3 | 是 | extract 3 次；总 agent 7/100% | ✅ | 逻辑批判、现状定性、旧材料/新规则收敛 | 逻辑审查曾超时后重跑成功，属于内部恢复 | transcript L152/L157/L249；metrics.md |
| 4 | extract | AskUserQuestion/主流程 | 变更点、新编号、活动力度、SKU/活动/链路确认 | 是/主流程 | 弹窗 3 次；实质 4 批问题 | ✅ | 把旧材料转成“先余额、后活动、只推一张”的方案 | 漏问真实调用方、批量粒度 | cleaned-signals；interaction-analysis |
| 5 | draft | Skill 工具 | `card-draft-pipeline` | 是 | 1/100% | ✅ | 启动 draft 阶段，读宪法和模板 | 符合理想主链 | transcript L378；Read L386/L391 |
| 6 | draft | Agent 工具 | writer / reviewer / clean-context 对抗复核 | 是 | draft 3 次；总 agent 7/100% | ✅ | 产出 draft v1，reviewer 抓矛盾，对抗复核抓实现风险 | writer 子助手内部 API 失败 2 次，主流程按 writer 规则兜底写 v1 | transcript L402/L476/L614；metrics.md |
| 7 | draft | Bash 命令 | 章节、术语、残留、review-log 检查 | N/A | 多次命令自检 | ✅ | 检查 draft 完整性、语言合规、残留待确认项 | 质量自检，不是用户返工 | Bash L429/L447/L546/L604/L631/L690/L839/L902 |
| 8 | deliver | Skill 工具 | `card-deliver-pipeline` | 是 | 1/100% | ✅ | 裁剪 draft→final | 符合理想主链 | transcript L952；skill_stats |
| 9 | deliver | Bash 命令 + Agent 工具 | 交付洁净度检查 + 两类验证子助手 | 是/部分N/A | deliver agent 1 次；工具层 100% | ✅ | 查语言和结构，发现 1 处小语言问题后修掉 | 正常收尾校验 | Bash L975；Agent L980；metrics.md |

## skill/agent 统计

| 名称 | 类型 | 调用次数 | 成功 | 失败 | 成功率 | 备注 |
|---|---|---:|---:|---:|---:|---|
| `card-extract-pipeline` | Skill | 1 | 1 | 0 | 100% | 真调用，提取阶段成功 |
| `card-draft-pipeline` | Skill | 1 | 1 | 0 | 100% | 真调用，draft 阶段成功 |
| `card-deliver-pipeline` | Skill | 1 | 1 | 0 | 100% | 真调用，交付阶段成功 |
| `general-purpose` | Agent | 7 | 7 | 0 | 100% | 工具层均返回成功；内部失败需看 metrics/review-log |

## loop / 重试 / 失败恢复
- **PM 返工 loop：0**。生成会话内没有“PM 指出错了→AI 重写”的循环。
- **AI 内部失败恢复：2 类**。extract 逻辑审查曾超时后重跑成功；draft writer 子助手两次 API 失败后由主流程兜底写 v1。
- **正常质量闭环：2 类**。draft 的 Writer-Reviewer loop 收敛到 L1，并做 clean-context 对抗复核；deliver 做语言+结构两类验证并修掉 1 处小语言问题。
- **工具层成功率边界**：`agent_stats=100%` 只说明 Agent 工具最终返回成功，不能覆盖子助手内部 API 失败、超时、降级、主流程兜底。

## 真实流程图

```text
旧 BRD + 新任务说明
  → Skill: extract-pipeline 真调用
  → Read/Bash: 查核心知识库、按关键词查旧材料疑点
  → Agent: 逻辑批判/现状定性，含一次超时恢复
  → AskUserQuestion: 确认新编号、新选卡顺序、力度/SKU/活动口径
  → Skill: draft-pipeline 真调用
  → Agent: writer 失败两次 → 主流程兜底 → reviewer → 对抗复核
  → Bash: draft 完整性/语言/残留检查
  → Skill: deliver-pipeline 真调用
  → Bash + Agent: 交付洁净度检查 + 语言和结构两类验证
```

## 理想 vs 实际偏差
- **阶段真 invoke**：extract/draft/deliver 三段均真调用，没有“只读说明手写绕过”的主阶段。
- **顺序偏差**：大顺序符合 extract → draft → deliver；旧 BRD 与旧版 PRD 冲突导致前置出现“新编号/新规则”确认。
- **失败恢复**：writer 子助手失败后主流程兜底写稿，是最大内部摩擦；没有导致 PM 过程返工。
- **数据可得性偏差**：card 系列子助手没有 `[读取清单]`，知识库/代码明细只能由主 transcript、metrics、review-log 还原。

## hooks/memory 流程影响
- hooks 有结构化生效记录，但结构化真拦截为 0；因此只能说“可追踪工具生命周期”，不能说“拦下了错误”。
- memory 显式命中为 0；不能声称记忆影响了本次方案。

## 待确认/风险
- 子助手内部 Read/grep 明细不可得；报告将知识库查询标为下限。
