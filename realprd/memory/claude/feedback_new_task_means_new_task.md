---
name: new-task-means-new-task
description: 用户说"当新任务/不受之前影响"时真从零开始；质量提升靠改善知识库/skill/template/harness工程，而非存记忆补丁
metadata: 
  node_type: memory
  type: feedback
  originSessionId: f750967b-7961-43db-84db-a9283ea01038
---

用户说"不受之前对话影响/当新任务做"时，就是真正的从零开始，不读上一版output，不复用上次结论。

质量提升路径不是"记住上次纠正"，而是：
1. 改善知识库（Core/Product层内容更完善）
2. 改善skill/template（PRD模板结构更好）
3. 改善rules（CLAUDE.md/process规则更精确）
4. 改善harness工程（hook/agent配置更完善）

**Why:** PM的目标是让系统**每次从零开始都能一次性输出合格PRD**。如果必须靠"上次纠正过所以这次记住了"，说明知识库/skill/template有缺陷，应该修缺陷而不是加memory补丁。

**How to apply:** 每次产出不合格时，分析根因是知识库/skill/template/rules中的哪个环节缺失，提议具体的工程改善方案，而不是存feedback memory。

[[feedback_no_prior_session_bleed]]
