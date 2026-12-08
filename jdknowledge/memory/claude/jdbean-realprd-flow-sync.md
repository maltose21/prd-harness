---
name: jdbean-realprd-flow-sync
description: realprd(卡中台)是jdknowledge(京豆)的同架构上游孪生项目；PRD流程机制改进从realprd学、但搬运必须去过拟合(换京豆锚点)；2026-07-13首次同步4处机制
metadata: 
  node_type: memory
  type: reference
  originSessionId: 7e383b7c-bc0e-4a53-aee8-49d562f1cc81
---

**realprd（`~/Documents/trae_projects/realprd`，卡中台 PRD 知识库）是 jdknowledge（京豆）的同架构孪生项目。** 两者同一套 Claude Code plugin 架构（commands/skills/hooks/rules + knowledge 层 + PRD 三阶段 extract→draft→deliver + 对抗式 writer-reviewer）。jdknowledge 于 2026-06-26 从 realprd fork 了整套 PRD 生成机制，之后各自演进。

**用途**：realprd 是京豆 PRD **流程机制层**改进的参考上游。用户说"拉齐 realprd 标准/看 realprd 最新优化"时来这里对照。注意区分两类改进：
- **流程机制层**（reviewer 维度/loop 协议/失效模式库/门禁）→ 从 realprd 学，本记忆管这层。
- **PRD 思维框架内容层**（M1-M17/因子/骨架）→ 已一手训练收敛，见 [[jdbean-prd-framework-trained]]，不从 realprd 抄。

**Why 值得记**：realprd 不是 git 仓无 commit 历史，只能靠文件 mtime 判断"fork 后改了啥"。realprd 把优化打包成 `deliverables/` 生成器框架（generator 生成 per-domain writer skill + 通用 reviewer），但**对单域京豆是过度设计，不引入**（用户 2026-07-13 明确选"只搬具体机制"）。

**How to apply（铁律）**：搬 realprd 机制**必去过拟合**——机制通用，但锚点/示例是卡中台的（XM-9/聚宝盆越界/costSubType/E卡购物卡/档位/011-Q编号），照搬会"长成卡中台形状"。必须换京豆等价物：CN5 三闸(回滚/逆向退豆/过期，全域内)、普通豆/营销豆双体系、SN 幂等、sep/mall 下游消费方边界。失效模式库尤其要**从 jd 自己训练数据 `docs/training/extraction/_synthesis-pass1.md` 归纳**，不抄卡中台清单——京豆实证 0 达标缺口是 M17 失败分类/SN 幂等/M5 取整方向/M7 分支闭合。

**注意 jd 已比 realprd 强的地方**：jd 已有 PostWrite D7 快检 hook + Stop hook（realprd 的 ENFORCEMENT 只是"建议配"未落地）——别反向从 realprd"补"这些。

**2026-07-13 首次流程同步（4 处机制，未提交）**：
1. 新建 `common/knowledge/requirement-analysis-spines.md` — 环0 失效模式库（证伪视角，10 条京豆种子，挂 extract Step 2.6）
2. `prd-reviewer/SKILL.md` +D8 独立底线追问（兜"写审共用一把尺"盲区）+ "什么不该报"反噪音 gate + 框架可疑信号回流 /learn
3. `draft-pipeline/SKILL.md` +分歧裁决(客观赢/标尺歧义抛人/D8盲区记待办) + 发现数递减升级为停止条件 + loop 异常处理表
4. `writer-step-checklist.md` +交稿前 G1-G6 gate(G3取整/G5 SN 是京豆缺口重点) + M-IMPACT 前提扫描 + 逐格因子枚举(LR-010)

**2026-07-23 第二次同步（三大机制，桌面《AI-AUTONOMOUS-DESIGN-UPGRADE》迁移指南，已提交 d08a1e7）**：从孪生项目搬"AI 自主出方案+推理外化+证据接地"三大机制，**新增独立 `/design` 节点**（流程变 extract→design→draft→deliver→harvest）：
1. **判定闸门**（防过度设计）：`domains/finance/knowledge/gap-judgment.md` 三档定性(复用/配置/要改底层)+深查铁律，挂 extract Step 4.7。锚点去过拟合=逆向退豆CN5/豆种双体系（替原卡中台 BIND_MAIN_ACTIVITY_LIMIT）。
2. **五段证据链**：`domains/finance/skills/solution-design` + `/design` 命令 + design.yaml + prd-design-template。证据三态**复用现有溯源标注不另造**；影响面禁抽样；样本=京豆 PRD-2026-004 POP预警落点四问（替原积分商城 PRD-2026-003）。
3. **推理外化+对抗**：design/draft 都产 `v{n}.reasoning.md`(why+alt-rejected)；prd-reviewer 加**两阶段隔离读**(先读正文钉死→再读reasoning对照)；design 后起**真子 subagent** 对抗(非角色切换)。
- 关键决策（PM 全权授权、未逐节确认）：范围=三大机制全上；方案能力放独立 /design 节点(非融进 draft)；对抗用真子进程；reasoning 覆盖 design+draft 两节点。截断在方案草案不生成代码(守核心原则1)。
- 与 [[prd-must-be-solution-not-flow]] 呼应：五段证据链+落点四问正是治"draft流水账"的机制化。

相关：[[jdbean-5layer-restructure]]（jd 的 5 层架构，realprd 是 2 层 core/modules，结构已分叉但流程机制可互通）
