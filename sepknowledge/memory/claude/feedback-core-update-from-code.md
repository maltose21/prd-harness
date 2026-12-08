---
name: feedback-core-update-from-code
description: 更新 core 严格以代码为准不等PM确认；业务变动在release分支(校验在~/jd-repos)；多agent深读+对抗验证+实跑注入缺陷不走捷径
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 06747a6d-e79b-48e2-808a-8a8053247b34
---

更新 `knowledge/core/` 时（PM 说"获取代码变动，更新 core"），遵循三条：

1. **严格以代码为准，直接写入，不走 PM 确认 gate**。
   - **Why:** core 是"代码唯一来源"，置信度 `[from:代码]`，不需要 PM 确认其事实性（见 [[prd-phase-no-knowledge-write]] 区分：PM 确认 gate 只针对 `modules/` 产品沉淀，不针对 core）。PM 在 2026-06-23 明确指令"严格以代码为准"，并用 `/goal` 要求不偷懒、不省略。
   - **How to apply:** 读到代码事实直接 Edit/Write 进 core，附 `[from:代码]` 标记；只有 modules 层变更才需 PM 选择后写入。

2. **业务变动主要在 release/feature 分支，不在 master**。
   - **Why:** 第一轮只 diff master-tip 漏掉约 10 个变动簇，被 `/goal` 纠正。jd-sep/fin-point-mall 的 master 几乎不动，真实功能在 release 累积。
   - **How to apply:** 对比 core 基线 commit（`code-context/index.md` 记录）vs `origin/release`；**release 校验统一在 `~/jd-repos/<repo>` 执行**（`git -C ~/jd-repos/<repo> show origin/release:<path>`）——这是承载 release 分支+codegraph 的唯一真相源。旧 `.repos/` 副本已删（曾是 stale 冻结副本，在其上 git show origin/release 会静默读到旧代码）。

3. **大范围 core 更新用多 agent 并行深读 + 源码逐项交叉验证**。
   - **Why:** 单线浅 diff 会漏；agent 总结描述的是"意图"不是"已验证事实"，必须回源码核实承载性结论（如三层库存SQL、9个handler清单、风控归属纠错）。
   - **How to apply:** 按域派 4 个 agent 用 `git show` 读全部变动文件分类报告 → 主体 Edit 保持编辑一致性 → 写入前 grep/git diff 验证关键 claim。

4. **全项目盘点/harness 改造用"agent-team 对抗验证 + 实跑注入缺陷"，不止静态审**（2026-07-16~17 `/goal` 验证有效）。
   - **Why:** PM 用 `/goal` 要求最大算力+agent-team 对抗+不跳步。静态审只查"接线在不在"，漏运行时故障；每条发现须经独立 skeptic 复现（本次 25 条→17 CONFIRMED/1 被推翻，避免误报）；harness 改造必须实跑注入缺陷才知真的拦得住——本次 Reviewer 改造 run1 漏了"CN5 跳步"缺陷，正是实跑暴露的，加"覆盖点名"步骤后 run2 才抓到。光静态审会漏这个设计 gap。
   - **How to apply:** Workflow 编排 fan-out 扫描 + 每发现独立 skeptic 验证(多数判误报则丢)；harness(Writer/Reviewer)改完，造含已知缺陷的样例实跑一遍，断言它抓到；抓不到→改 harness→重跑。代码接地类结论回 `~/jd-repos` release 逐条核对。
