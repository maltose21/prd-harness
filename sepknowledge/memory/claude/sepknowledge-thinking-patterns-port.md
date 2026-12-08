---
name: sepknowledge-thinking-patterns-port
description: 从 realprd 移植「思维模式」harness 到 sepknowledge（积分商城），2026-06-18；占位已于 2026-06-22 起用 33+18 篇历史 PRD 训练回填完成
metadata: 
  node_type: memory
  type: project
  originSessionId: 58d8d111-233a-4b30-8f7c-fdc456e1ba43
---

# 积分商城移植思维模式 harness（realprd → sepknowledge）

2026-06-18 完成：把 realprd（卡中台 PRD 系统）的「产品思维模式」升级层移植进 sepknowledge。

**移植了什么**：realprd 在 Writer-Reviewer loop 之上长出的一整层 harness——18 种思维模式（M1-M17+M4a）、7 元特征、14 类思考因子，按**需求类型**（决策/状态流转/消费写/展示聚合）路由到不同构造骨架。把"PM 凭直觉写好的东西"变成 Writer/Reviewer 可机械执行的清单。

**新建 11 文件**：knowledge/process/ 下 7 个（thinking-patterns-framework / requirement-type-spines[单一真相源] / thinking-factors / thinking-model-checklist / thinking-model-grading / writer-step-checklist / requirements-dimensions）+ core/domain/cross-module-rules.md + agents/scope-filter.md + skills/prd-thinking-extractor/SKILL.md（训练器）+ _meta/scope-filter-log.md。
**改造 7 文件**：prd-writer(Rule4类型路由) / prd-reviewer(新增D7) / draft-template(结构化输出块) / prd-quality-standard(L0-2类型感知+L1-6) / draft-pipeline(类型路由+scope-filter) / extract-pipeline(Step2.5+5.5) / CLAUDE.md。

**两个关键决策（PM 拍板）**：
1. **通用骨架+占位待训练**：模式定义/类型路由/因子分类是领域通用的，原样移植（仅卡中台词汇→积分商城词汇）；卡中台专属的强度评分(★6/7 PRD)、好例子、样本标注，标 `⚠️ [待训练校准]` 占位。
2. **双架构完整保留并融合**：积分商城是 jd-sep(老)+fin-point-mall(新) 双架构，realprd 单架构。判需求类型与标架构归属是**两个正交动作并存**，architecture-mapper/🏗️架构决策/capability-map 全部保留。

**关键适配**：realprd 用 `knowledge/domain/` + `global.md`，sep 用 `knowledge/core/domain/` + `system-overview.md`+`product-scope.md`（无 global.md）。CN5/XM-9 退款边界从"聚宝盆"改为"京东支付平台退款+ERP物流，不经积分商城域"。

**✅ 下一步已完成（2026-06-22 起）**：三处占位已回填——PM 用 33 篇积分商城历史 PRD 完成 Phase1/2/3 训练+agent-team 三轮加固，STK/CN/AMEND/OW/AUTH 等专属因子入库、样本分布按积分商城校准；2026-07 Phase4 又追加 18 篇 plus生活服务包 PDF 深化。详见 [[sepknowledge-prd-training-2026-06]]。

**验证**：tests/run-all.sh 7 套件全过；卡中台残留/global.md/realprd路径 grep 清零（范围外的 5 个 global.md 引用是预存问题：knowledge-loader/knowledge-harvest/rule-learning/ground-check/prd-rules-detail 引用了 sep 不存在的 global.md，本次未动）。

**Why**：让积分商城 PRD 生成具备类型感知的思维完整性，不再用"推卡"的尺子量"退单/兑换提交"。
**How to apply**：下次 PM 给 PRD 就跑 /extract-thinking 训练；写 PRD 时 Writer 先判类型走骨架。相关 [[three-phase-prd-flow]] [[sepknowledge-project]]。
