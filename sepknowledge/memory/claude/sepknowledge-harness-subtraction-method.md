---
name: sepknowledge-harness-subtraction-method
description: harness减法审查方法论——模型变强后给根指令/skill减肥的可复用流程(判别式+L0-L3分层+baseline兜底+棘轮法)，每个模型代际做到期审计时复用
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 33f8e519-ba10-4ffc-852d-64ef1d440560
  modified: 2026-08-11T06:53:38.774Z
---

2026-08-11 读《模型越来越强》(魏依承，讲Anthropic删CC系统提示词80%/OpenAI GPT-5.5减法)后，对本项目 harness 做了一轮减肥。这套方法每个模型代际该重跑一次。

**核心判别式（可grep、二值）**：一条规则「为什么存在」——理由是「模型记不住/不会主动做/容易漏」就是补能力缺口，会过期该删；「无会话记忆的agent读这行行为会怎么变」答不出就删。

**L0-L3分层定该删该留**：
- L0模型本体/L1通用agent机制(core loop/状态/编排) → 平台会吸收，最不保值，别自建
- L2组织流程与工具(内部平台/私有API/模块gotcha) → 不内化但迁移到工具层
- L3判断与授权(价值排序/验收标准/不可逆授权边界/主观oracle) → **永不内化，一字不删**。两条理由：信息不可达(不在公开语料/不在repo) + 责任不可转移(只有人继承后果)

**该删的具体形态**（本项目实测命中）：时间戳元评论(2026-XX定/补)、防御性注释(治XX病灶/重犯/实证/演化史)、防御性否定(纯澄清的"不是XX")、读代码就有的叙述(架构概览/目录结构，读asset-index.yaml就有)、第二事实来源(手写计数skills24实际25)。

**关键纪律（防误删）**：
1. 棘轮法——删除必须能追溯到"它防的失败已不再发生 or 本就不改变行为"，不凭感觉大删
2. 先建baseline兜底再删——`bash tests/run-all.sh`(9 suites)是兜底；但测试不断言CLAUDE.md内容，删根指令需另建grep验收(核心原则14条/自决闸/伊藤必查仍在)
3. 宁少勿错——"删得少但没删错"合格，"删多误伤L3内核"不合格
4. 假阳性要排除：prd-metrics命中"病灶"152次是度量数据字段，非防御注释

**本项目该留的L2/L3护城河**：自决优先闸5关+伊藤必查、Writer-Reviewer+fork隔离、[[sepknowledge-fake-gates-doc-vs-impl]]提到的gate-design-principles"只查客观部件"、不可逆动作授权边界。

首轮成果：CLAUDE.md 29523→27989字符(保守删)，内核零误伤，baseline仍绿。skill层时间戳(步骤4)未做，可续。执行用leader写任务书(见做法[[leader-skill-and-adversarial-acceptance]])。
