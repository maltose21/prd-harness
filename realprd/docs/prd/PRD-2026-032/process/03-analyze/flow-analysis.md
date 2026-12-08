# PRD-2026-032 真实生成流程重建

## 真实执行序列（skill 真调用 17 次 / 15 个 / 全成功；subagent 0 次——全部主流程执行）

| # | 阶段 | 执行形态 | 用了什么 | 产出/影响 |
|---|------|---------|---------|----------|
| 1 | extract | Skill 调用 | card-extract-pipeline | 进入 Phase 1 |
| 2 | extract | Skill 调用 | card-knowledge-loader | 双层知识注入（Core+Product+判断卡） |
| 3 | extract | Skill 调用 | card-brd-logic-critic | **第一次误读 PRD-031 同名需求文件 → 显式指定后重跑**（S1-L177/210） |
| 4 | extract | Skill 调用 | card-reality-gap-checker | 三档定性：CH-1 真新增 / CH-2 配置；纠正 V1→V10/V13 |
| 5 | extract | Skill 调用 | card-question-router | Q1/Q2/Q4 → [产品]，Q3 → [研发] |
| 6 | extract | Skill 调用 | card-scope-filter | 零过滤，全部在界内 |
| — | **PM 互动 | 文字 | Q1 命门回答（现状口径+新规则完整定义）** | extract v1 → 收敛 |
| 7 | design | Skill 调用 | card-solution-design | feature list（F1+F2，不按触点拆） |
| 8 | design | Skill 调用 | card-solution-reviewer | 1 一般（六触点显式不变声明）+3 提醒，1 轮过 |
| — | **PM 互动 | 文字 | 「好的」确认进 draft** | |
| 9 | draft | Skill 调用 | card-draft-pipeline | 进入 Phase 2 |
| 10 | draft | Skill 调用 | card-prd-writer | v1（含 @reasoning+溯源+读取清单） |
| 11 | draft | Skill 调用 | card-prd-reviewer | **F-1 假等式发现（取第二小≠让利第二多，7 处）** |
| — | **PM 互动 | 文字 | Q-A 方向冲突拍板「A」** | v1 修正定稿 |
| 12 | deliver | Skill 调用 | card-deliver-pipeline | 裁交付版 |
| 13 | deliver | Skill 调用 | card-language-compliance | 技术标识 0 命中 |
| 14 | deliver | Skill 调用 | card-completeness-checker | 6 节齐全 |
| — | **PM 互动 | 文字 | 「整体没什么问题，但啰嗦，把资损高危部分去掉」** | |
| — | ⚠️ **会话死亡 | 环境故障 | Prompt too long + 自动压缩失败（API 400），12 次「继续」+6 次守门纠错重发全失败** | S1 报废 |
| 15 | 纠错 | Skill 调用 | card-draft-pipeline（S2 重进） | Phase 2c：corrections 录入 |
| 16 | 纠错 | **主流程手写** | writer 修正（v2）+ reviewer 复验 | 未再真调 card-prd-writer/reviewer skill |
| 17 | 纠错 | **主流程手写** | 守门深查（判断卡+Core grep）+ deliver 重裁 | 含 AI 自查修复残留段落 |

## 与理想链的偏差

| 偏差点 | 事实 | 影响 |
|--------|------|------|
| ②writer/reviewer 二轮未真调 skill | S2 只调 card-draft-pipeline 一次，writer 修正/reviewer 复验按 skill 正文手写执行 | 内建闸门逻辑照样执行（v2 质量达标），但埋点采不到 writer/reviewer 的 skill 调用记录 |
| Phase 2b.5 clean-context 对抗闸未走 | draft 阶段未真调 card-reality-gap-checker 做独立复核（skill 流程里的 2b.5） | 守门深查由主流程 grep 完成，结论一致但少一道独立上下文 |
| 会话死亡导致纠错跨 session | PM Round4 反馈+守门规则在 S1 死亡后由 S2 接手 | 过程摩擦（详见 root-cause-table ⑤桶） |
| AI 内部消灭 vs 流到 PM | reviewer 揪出 F-1 假等式（未流到 PM 的方案错误）、R4-1 唯一档×守门交互——内部 loop 消灭；流到 PM 的仅 3 次互动 | 内部消灭率 2/3 的实质问题（假等式若流出=方向错误 PRD） |

## loop/失败恢复

- brd-logic-critic ×2：第一次误读同名目录（031）→ 显式指定重跑。属输入歧义摩擦，非逻辑错误。
- S1 会话死亡：15 次 API 400（Prompt too long + compaction failed）→ PM 开新会话恢复。环境故障。
- 无 skill 调用失败（17/17 成功）。
