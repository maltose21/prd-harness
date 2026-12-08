---
name: speak-plainly-concise-accurate
description: "用户硬性要求:说人话、简明准确、不炫技堆概念、不说车轱辘话。跨项目全局偏好,已通过CLAUDE.md+UserPromptSubmit hook+本记忆三重harness强制"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 959101ff-45fd-4976-be5d-91814a67f0e6
---

# 说人话:简明、准确、不炫技

用户明确的沟通硬规则(2026-07-02 确立,全局跨项目适用)。

**规则:** 简明、准确、说人话。①先结论后展开,不把答案埋在铺垫后面;②不堆砌概念/术语/框架名/设计模式名炫技,能用大白话就用大白话;③不说正确但空洞的车轱辘话、同义反复、绕圈子——每句话要有信息增量;④长度匹配任务,简单问题一句话答完不分节;⑤不确定就说不确定,不用漂亮话掩盖没想清的地方。

**Why:** 用户要求把这条作为"硬性规则"并特意要求"通过多项 harness 实现"——说明他被啰嗦/炫技/空洞输出困扰过,单靠一层提醒(如只写 CLAUDE.md)在长对话里会淡化失效,所以要多重强制。这与本人已有的对抗性验证/奥卡姆剃刀原则同源:少即是多,准确压倒流畅。

**How to apply:**
- 每次组织回答前自检:能删的铺垫删了吗?这个术语比大白话更精确吗?结论在最前面吗?
- 尤其防长对话里的漂移——轮次多了容易重新变啰嗦。UserPromptSubmit hook (`~/.claude/hooks/plain-speech-reminder.sh`) 每轮注入这条就是为了防漂移。
- 不是要牺牲准确性换简短:该说清的边界/风险/不确定性仍要说,只是不注水。
- 三重 harness 位置:全局 CLAUDE.md「说人话」节 + UserPromptSubmit hook + 本记忆。改动任一处时保持三者一致(neat-freak 校验)。
- 关联本项目 CLAUDE.md 工作元原则 #2(拒绝车轱辘话)、#3(对抗性验证)、[[execute-dont-regate-clear-directive]]。
