# 真实生成流程 vs 理想流程 · PRD-2026-033

理想流程（sepknowledge 流水线）：knowledge-loader → extract → design(按需) → draft(Writer 独立 fork) → reviewer(独立 fork) → deliver → 2 维验证。

实际流程（由 scan skill_sequence + 产物重建）：
1. 首轮手工写稿（读 sepknowledge 材料但未走 skill），R2 被质疑后补走流水线
2. extract：v1 被并行会话（同编号）误删，v2/v3 重建；清单审核独立 fork 出 10 严重项
3. 取证：未跑 codegraph 全调用链，用 git grep/git show 直读 origin/release 替代（gap-evidence-v3，推翻 v1/v2 三处判定）
4. draft：v1→v2→v3 三次重写；Writer 未起独立 fork（子 agent 连接不稳，主流程代写）
5. Reviewer：context:fork 独立审 draft/v2，出 10 严重+11 一般（L0 未通过）；终版未经复审
6. deliver：出 md+docx+html；语言合规/完整性 2 维验证 FAIL 后处置，处置后未二次独立验证
7. 环境：7 次 agent 调用 2 次断连；会话最后因 claude-opus-5 不可用坏掉，接手补完收敛

偏差：①首轮没走 skill ②Writer 未独立 fork ③codegraph 未跑 ④终版未经复审 ⑤2 维验证处置后未复核 ⑥会话坏掉需接手。
