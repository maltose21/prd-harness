# 真实生成流程 · PRD-2026-028

## 实际序列（按时间，证据为 skill_events 行号）

| # | 时间 | 节点 | 工具形态 | 结果 |
|---|---|---|---|---|
| 1 | 10-22T08:06 | 知识加载 | Skill: sep-knowledge-loader | ok（a7a6f013 L23） |
| 2 | 10-23T03:22 | 需求提取 | Skill: sep-extract-pipeline | ok（L266）→ extract/v1.md、v2.md、clist-review-v1/v2.md |
| 3 | 10-23T03:29 | 代码探查 | Agent: Explore | ok（L392） |
| 4 | 10-23T03:39 | 取证 | Agent: general-purpose | ok（L671） |
| 5 | 10-23T06:55 | 方案设计 | Skill: sep-solution-design | ok（L906）→ design/*.md + adversary + reasoning |
| 6 | 10-23T06:56 | 知识加载（再调） | Skill: sep-knowledge-loader | ok（L914） |
| 7 | 10-23T07:07 | 取证 | Agent: general-purpose | ok（L1062） |
| 8 | 10-27T12:44 | 代码探查 | Agent: Explore | ok（b786c64f L103） |
| 9 | 10-27T12:57 | **交付稿 v1.0 落盘** | 主流程直接 Write | deliver/final.md（L240） |
| 10 | 10-27T13:56~14:22 | 现状取证×4 | Agent: general-purpose | ok → extract/v3.md、gap-evidence-v3.md |
| 11 | 10-28T07:44~08:07 | 独立审核重试×9 | Agent: general-purpose | 6 ok / 3 fail（429／Stream ended，L840/842/874）；**0 份完整报告** |
| 12 | 10-29 | v1.1 修订 | 主流程 Edit×3 | deliver/final.md |
| 13 | 10-30T10:15 | 核对链路 | Agent: general-purpose | 启动 ok，后台终止 |
| 14 | 11-02T07:30 | 源事实 | Agent（后台） | **499 终止，无产出** |
| 15 | 11-02T07:36 | Writer | Agent（后台） | **429 终止，仅返回执行意向** |
| 16 | 11-02T07:36+ | Reviewer | Agent（后台） | **429 终止，仅返回审核意向** |
| 17 | 11-02T07:34 | v1.2 落稿 | 主流程 Write candidate.md | 2610 字符 |
| 18 | 11-02T09:19 | v1.3 压缩落稿 | 主流程 Write candidate.md | 1492 字符 |

## 次数与成功率

| 工具 | 调用 | 口径 |
|---|---|---|
| Skill: sep-knowledge-loader | 2 | 全 ok |
| Skill: sep-extract-pipeline | 1 | ok |
| Skill: sep-solution-design | 1 | ok |
| Agent: Explore | 2 | 全 ok |
| Agent: general-purpose | 18 | 脚本记 15 ok／3 fail；**但 seg2 的 3 次是后台 agent，tool_result 仅"Async agent launched successfully"，脚本据此判 ok。实际完整产出 0 份** |

**修正口径**：按完整产出算，独立审核相关节点共尝试 13 次（10-28 的 10 次重试预算 + 11-02 的 3 次），完整报告 0 份。不采用脚本 success_rate。

## 理想流程 vs 实际

| 阶段 | 理想 | 实际 | 偏差 |
|---|---|---|---|
| knowledge-loader | Skill | Skill ×2 | 无 |
| extract | Skill + 独立 extract-reviewer | Skill ok；**独立 extract 审核未执行**（extract/v3.md 自标"待独立审核"） | 闸门缺 |
| design | Skill（按需） | Skill ok，产 adversary + reasoning | 无 |
| draft（Writer→Reviewer 三阶段隔离） | 独立 Writer 出稿、独立 Reviewer 出 D1–D9 | **全部失败**：10-28 十次预算耗尽 0 报告；11-02 三节点 499/429/429 | 核心闸门缺 |
| prototype | 纯后端豁免 | 未做（合规豁免） | 无 |
| deliver（语言合规 + 完整性两维独立检查） | 独立双维检查 + canonical final.docx | **未启动**（前置 Reviewer 不可用）；只有中文名 Word，无 canonical final.docx | 交付闸门缺 |

**结论**：028 的前半段（knowledge→extract→design）是真走了 skill 的，这点优于此前笼统说的"流程没跑通"；真正断掉的是 draft 的 Writer/Reviewer 与 deliver 的双维检查。阅读稿 v1.0~v1.3 全部由主流程直接撰写与自检，主流程自检不能替代独立审核。

## 循环与失败恢复

- 10-28 独立审核：两次真人授权"重试 10 次"；第一次授权后实际发起 0 次（协调暂停），第二次真人重申后 9 次 agent 启动 + 1 次恢复第 9 上下文，共 10 次，预算耗尽，第 9/10 次仅得部分表（independent-review-partial-attempt9/10）。
- 11-02 三节点：各 1 次，均 API 错误，未重启旧预算（execution-status.json: original_ten_attempt_review_budget_reopened=false）。
- 上下文失败恢复：4 次续聊摘要 + 9 条自动重试「继续」，其中 1 次导致真人重发优化诉求（回合 24）。
