---
name: jdbean-code-as-truth-rebuild
description: 2026-06-29 京豆KB从20%准确率翻转为Code-as-Truth；24仓代码真相全量重建；2026-07-10全量摸排独立验证98.4%吻合率并精修13处
metadata: 
  node_type: memory
  type: project
  originSessionId: 253872a2-2bb9-43cc-800c-363558acb90c
  modified: 2026-08-12T01:37:02.197Z
---

# 京豆知识库 Code-as-Truth 翻转 + 24 仓重建（2026-06-29）

**触发**：PM 双盲 20 题体检，旧 KB 准确率 ~20%（4/20 准确）。错误两类——沉默盲区（代码有库没有，多数）+ 自信错误（库写错还看着权威：题8优先级栈伪命题/题2幂等空洞编造/题17 ServiceFeeParam死类）。根因=4仓二手蒸馏，既不全又无回归防线。

**Why**：返豆识别自营/POP 那次答错是引子，但问题是系统性的，不是单点。PM 要的是"知识库绝对全面、准确"，不局限 /ask。

**做了什么**：
1. **24 仓代码真相全量重建**（Workflow agent-team，48 agent/520万token/83min）：每仓 audit-rebuild→对抗verify，对照 ~/jd-repos 源码就地重写 business-rules.md。结果：952 BR，纠错12+补漏139+对抗修复95+推翻31，删伪造0（证实错在"漏/不全"非"编造"）。准确率多数 20-78%→95-99%。pop-bean-man 20%→95%(补21条)、bean-deduction-rule 25%→96% 是重灾区。
2. **锚点去行号**：BR 锚点统一 ClassName.method（行号会腐烂）。
3. **product-cognition 全程不动**（PM决策层，代码推不出，唯一不降级的层）。
4. **/ask 改造 Code-as-Truth**：commands/ask.md + node-contracts/program/ask.yaml。代码强制前置=答案唯一源；BR降为导航(定位锚点);product-cognition/domains-finance 可引用;24仓 codegraph MCP 全列入 allowed-tools。
5. **回归 eval**：docs/training/eval-ask-correctness/（README 20题台账 + 5道自信错误gold:题2/7/8/12/17）。与 eval-gap-questions(测追问)互补,这个测回答正确性(Correctness/No-Stale-Echo/Code-Verified)。

**How to apply**：
- /ask 回答京豆问题：先 codegraph/源码确立事实再答，别信 BR 正文当答案。已翻转见 [[knowledge-no-prd-content]] 之外的新规 CLAUDE.md 知识库使用规则第0条。
- 改 /ask 或验证问答质量：跑 eval-ask-correctness 防回归,重点验是否复述"优先级栈/幂等空洞/ServiceFeeParam"等旧错。
- 安全网：applications.snapshot-20260629/（重建前基线，回滚用 rm -rf applications && mv 回去）。审 diff: git diff --no-index applications.snapshot-20260629 applications。
- 代码真相只许 /sync-core 从代码写（见 [[jdbean-no-core-edit-rule]]），本次重建即大规模 sync-core 性质操作。
- 24仓清单/架构见 [[jdbean-repo-inventory-architecture]]；本次坐实 ~/jd-repos 24仓全部代码可读(reposWithoutReadableCode=空)。

**未做（PM 可后续）**：api/events/data-model/responsibilities 同样有行号锚点+少量stale（各仓 residualRisk/otherFileIssues 已记），本轮只重建 business-rules.md；eval 的 .mjs runner 待建（README 有设计）；15道剩余 gold 待补。

---

**后续独立验证 + 精修（2026-07-10）**：PM 要求"以代码为准更新 KB"，先做全量摸排（24 agent 并行，逐条 BR 回 ~/jd-repos 当前源码对撞）。结果证实重建确实准：**整体吻合率 98.4%、0 失效锚点、0 存疑，14/24 仓 100%**。关键结论——**代码时间差对 BR 零影响**（只 7 仓有新 commit 且多为日志埋点，956 锚点无一被改名/删除）。
- **精修 13 处 deviation**（全是措辞/锚点/行为方向偏差，无硬逻辑错，每处回源码核实再改）：典型如 SHOP-017/FPM-22「异常吞掉」被写成「中断」、BAL-011 锚点指错类、JPOS-010/054「XML门面实为DUCC」、SEP-007 三路径三文案。执行 workflow 的 agent 还纠了我给的多处错 suggestedFix（说到做到，非盲改）。
- **建 6 域 glossary**（budget/jobs/board/sep/mall/shoppingbeans，此前只有 finance 有）：agent 回源码逮到种子误标，如 sep 三豆池 JSF 别名给反了（ztcs≠七鲜）——照抄种子就会错。
- **强化 knowledge-loader** 为 24 应用级路由（原 jobs/sep/mall 打包一行，无法精准命中单应用）；CLAUDE.md 术语加载改"finance 无条件+涉及域按需"。
- **建 `_meta/coverage-gaps.md`**：约 70 条 missingRules（源码有 BR 没采，多为边缘/运维/死代码）分 🔴15/🟡35/⚪20，登记不补，PM 做相关 PRD 时按需 /sync-core。
- **对未来会话的意义**：库已经独立验证过一次，可信度基线是 98.4% 而非"历史 20%"。不要再默认怀疑库——除非涉及 coverage-gaps 里的缺口或 product-cognition 层。设计文档 docs/superpowers/specs/2026-07-09-kb-fidelity-refine-design.md。

---

**7 类抽取错误模式**（/sync-core 从代码抽 BR 时要警惕，源自 2026-06-22/23 早期 4 仓审计的经验沉淀，24 仓重建后仍适用）：
1. 把"条件分支"当"默认规则"（如消费分摊 4 层其实只在年底特定日期，默认是 3 层）
2. 把"执行时点"当"固有属性"（普通豆"12/31 过期"误成豆属性，丢 FIFO+次年语义）
3. 把"服务端深层内部类"当"集成点"（POP 入账写成调 IncomeJfDomainService，实际调 JingBeanJsfFacade 且异步）
4. 把"配置值"当"硬编码常量"（100:1 按站点可配、7 天/阈值 1000 都可配）
5. 职责窄化/张冠李戴（marketingbeans 是普通豆+营销豆统一台账；POP 计划"审核"实为接入审批；强制消费校验归错类）
6. 遗漏开关/降级/兜底分支（超发有门闸、过期有当年桶兜底、风控 MQ 每次都发、beanSendWay/beanConsumerRisk/riskIsStop 等开关）
7. **跨层 echo 不同步**：改了代码真相但 domains/common 的同一事实副本仍是旧值，PRD 生成会读到旧副本——改代码真相必须同步扫所有 echo 层
> 有效校准范式：agent-team 逐行核源码 + 主控独立复核关键项 + 集成回归；agent 报告可靠度高。早期审计的完整过程见 [[jdbean-core-extraction-audit]]（已被本次 24 仓重建取代，仅留作历史与本 taxonomy 出处）。
