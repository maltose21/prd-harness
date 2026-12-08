---
name: jdbean-core-extraction-audit
description: 【历史】2026-06-22/23 早期4仓Core审计(67条BR/行号锚点)，已被 06-29 24仓全量重建取代；保留作历史时间线+7类错误模式出处
metadata: 
  node_type: memory
  type: project
  originSessionId: 1016fd01-30eb-4d7a-87d6-7b32a86d4b05
  modified: 2026-08-12T01:37:27.228Z
---

> ⚠️ **已被取代（2026-06-29）**：本文记录的是早期 4 仓 / 67 条 BR / 行号锚点的 Core 审计。当前权威态是 [[jdbean-code-as-truth-rebuild]]（24 仓全量重建，952 BR，锚点已去行号改 ClassName.method，98.4% 验证）。本文所有"BR 条数/行号/core 文件路径"均为历史值，勿当现状引用。7 类抽取错误模式已折叠进 rebuild，此处留作出处。仅当追溯校准方法演进时参考。

# Core 抽取审计（已修正 · 历史记录）

## 2026-06-23 三遍 agent-team 验证（对抗/广度/集成）

**触发**：PM /goal"把审计再做三遍，agent team 多维优化+验证"。报告 `docs/training/eval-gap-questions/AUDIT-3PASS.md`。
- **Pass1 对抗**(6 agent 挑战已应用修正)：~25/32 confirmed-good，**零 refute**，仅 P2 refinement+1 P1(GLB-DEC-04 行号 592/634 是退并转子路径，reverseChargeback 通用主路径在 SingleChargeBackTaskNewServiceImpl:454,478)。修正稳健。
- **Pass2 广度**(8 agent 审 Core 外文件)：发现**模式7=跨层 echo 不同步**——core 改了但 domain/glossary/business-rules/process/skills 的同一事实副本是旧值，25 项已清(两套账本→规则体系、90天/无有效期/独立台账/18种文案/计划审核 全部对齐 core)。
- **Pass3 集成**(corrected KB 实跑 extract)：**4 跑零 stale echo**(从不复述90天/无有效期/独立台账)、无回归(anchor 0.975/holdout-4 0.97/KB-fidelity 0.95-1.0)。修正端到端生效。

**关键教训**：修 Core 必须**同步扫所有 echo 层**(glossary/business-rules/cross-module/process/modules/skills/CLAUDE)，否则 PRD 生成读到旧值副本。已加入 neat-freak 式收尾。

## 2026-06-23 全量 agent team 审计（最新）

**触发**：PM /goal 要求"最大算力、agent team 多维协作、全面更新 core"。**前提事实**：四库 master 均与远程一致，自 2026-06-22 审计以来主干无新提交（唯一增量=jifen-soa PR#147 逆向京豆查询接口，已并 master）。所以这轮本质是"Core 知识 vs 当前 master 的一致性重审"，非消化新 commit。

**方法**：5 个并行 agent（income/consume/balance/pop-bean/activity）逐行核对 ~/jd-repos 源码 → 我独立复核 5 处最关键发现（BR-CSM-002 强制消费张冠李戴、BR-BAL-012 行号150→106、BR-CSM-003 回滚双流水、BR-POP-003 风控等级、黑名单开关）**全部成立** → PM 选"全部写入" → 5 个 core 文件从 53 条 BR 扩到 67 条。

**A类纠错(写错)**：①BR-BAL-012 `getPinExpireCountRealTime` 行号 150→实际106；`IncomeServiceImpl.setExpireDateAndAmount` 归属 jifen-soa→实际 marketingbeans。②operate_type 误写"1收入2消费"→实际"1发豆INCOME/2扣豆CONSUMER"。③bean_state 漏 4=作废(CANCEL)。④BR-CSM-003 回滚"改记一笔过期明细"→实际每笔先记 ROLLBACK(3)、过期批次再记 EXPIRE(4) 双流水对冲。
**B类纠误导(框架)**：①BR-CSM-002 把活动/站点校验归给只做扣减的 EnforceConsumeServiceImpl（实际在独立扩展点 Ability），漏"普通消费有黑名单 isBlackPinSwitch、强制没有"。②BR-POP-003 "16=不校验/0-5-10并存"→实际 11=none1最严~16=risk2最松、旧枚举已废、漏 beanConsumerRisk 主开关。③BR-POP-008 "异步入账"是 beanSendWay 开关默认值非固有。④BR-CSM-012 风控MQ证据指错文件(不在 ChargeBackServiceImpl，在3个异步worker)。
**C类新增21条**：CSM-016幂等/017拆分路径/018退豆前置门槛/019黑名单；INC-011用户群体校验(海外)/012 DB升级补偿；BAL-014负账户抵扣任务/015余额缓存层；POP-009计划类型5型/010备案闸门/011主副账户/012频控/013营销豆分流；ACT-009监控开关/010 JD-BQ白名单差异/011兑换无幂等。
**code-context 纠错**：income.md 虚构方法名 `incomeJfDomainService.income()`→实际只有 check/risk/verifyUserGroup 三方法；补 Ability 层和 ForwardJsf 华冠路由。
**pop-bean 4个待定项全部代码解答**（风控划分/服务费/状态流转/账户冻结），index.md pop-bean 标记升级为"代码深度验证"。

## 2026-06-22 首轮审计

**事实**：以 PM 提的"普通豆过期"为切入，读 ~/jd-repos 真实源码全量审计 6 个 core 模块 61 条规则，查出 **22 处问题（1 wrong / 13 misleading / 7 incomplete）**，已全部修正。报告在 `docs/training/eval-gap-questions/CORE-AUDIT.md`。

**两个 P0**：①BR-BAL-012 普通豆过期表述错（见 [[jdbean-kb-contradiction-putong-expire]]）②`core/consume.md` 此前是**0字节空文件**——消费模块（退豆/扣减/回滚，资损最高频区）当时没有任何 Core 真相基线，已用代码事实补全 55 行。

**真实源码位置**：`~/jd-repos/`（jifen-soa / marketingbeans / pop-bean / pop-bean-man，8142 个 java 文件）。这是代码真相唯一来源，**不是项目内 `repos/`（那是空壳目录）**。code-context/index.md 也指向 ~/jd-repos。

**7 类抽取错误模式**（/sync-core 抽取时要警惕）：
1. 把"条件分支"当"默认规则"（如消费分摊4层其实只在年底特定日期，默认是3层）
2. 把"执行时点"当"固有属性"（普通豆"12/31过期"误成豆属性，丢FIFO+次年语义）
3. 把"服务端深层内部类"当"集成点"（POP入账写成调IncomeJfDomainService，实际调JingBeanJsfFacade且异步）
4. 把"配置值"当"硬编码常量"（100:1按站点可配、7天阈值1000都可配）
5. 职责窄化/张冠李戴（marketingbeans其实是普通豆+营销豆统一台账；POP计划"审核"实为接入审批；强制消费校验归错类）
6. 遗漏开关/降级/兜底分支（超发校验有门闸、过期有当年桶兜底、风控MQ每次都发、beanSendWay/beanConsumerRisk/riskIsStop 等开关）
7. **跨层 echo 不同步**（Pass2 暴露）：改了 core/ 但 domain/glossary/business-rules/process/skills 的同一事实副本仍是旧值，PRD 生成会读到旧副本——修 Core 必须同步扫所有 echo 层

> 2026-06-23 复核结论：模式 1-6 依然高频复发（B类4处全部命中#5/#6，A类多处命中#2/#3）；模式7由三遍验证的 Pass2 新增。**agent team 逐行核源码 + 主控独立复核关键项 + 集成回归**是有效的 core 校准范式，agent 报告可靠度高（5/5 抽查成立）。

相关：[[jdbean-no-core-edit-rule]]、[[jdbean-gap-question-eval]]、[[jdbean-kb-contradiction-putong-expire]]
