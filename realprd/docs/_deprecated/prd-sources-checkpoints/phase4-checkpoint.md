# Phase 4（融入生成过程 — 保证真实生效）— 设计与进度

> 创建 2026-06-18。配合 MASTER-checkpoint.md。

## 目标
让需求类型路由在真实生成中**真的会触发**，不是惰性文档。4 个杠杆点：
1. CLAUDE.md（永远在上下文）— 规则5(按类型选拆分轴)+规则12(按类型路由骨架)+加载规则+引用索引
2. hooks — PostWrite类型结构软提醒 + Stop类型完整性检查
3. memory — 跨会话持久（project_requirement_type_routing.md）
4. （agents/skills/templates Phase1-3 已改）

## 已落地
- CLAUDE.md：规则5/12 重写为按类型路由；加载规则加 requirement-type-spines必读+thinking-factors 14类；引用索引加单一真相源；XM-1~8→XM-1~9
- hooks.json：PostToolUse 加"需求类型输出结构检查"(软提醒,状态转移表/幂等抵扣/字段来源降级/CN5逆向辨别/OWN/CN2)；Stop 加 Step5"需求类型完整性检查"
- memory：新建 project_requirement_type_routing.md + MEMORY.md 索引

## 端到端审计发现（独立 agent）+ 修复
审计结论：ISSUES FOUND — routing fires 但 orchestrator 传了过期的 baton。
1. **关键断链**：draft-pipeline SKILL 仍指向旧框架§零线性流水线("Step0→7"+"18条模式")，没引 requirement-type-spines → 已修：改为"先判类型+Step2-3按类型路由"+"D7类型路由+动作类checklist"
2. OWN转赠/CN2不可逆写未列severe → 已修：reviewer D7 severe 加 OW1/OW2/CN2 + CN5未辨别=严重；hooks PostWrite+Stop 加 OWN/CN2
3. SSOT自相矛盾：spines§四状态A级漏SM4 → 已修：spines/writer/checklist 状态A级统一含SM4
4. XM-1~8 过期(漏XM-9退款越界) → 已修：CLAUDE.md+writer 改 XM-1~9

## 验证（机械+语义）
- hooks.json valid JSON；PostToolUse 2 hooks；Stop 6 steps
- 所有引用文件存在；所有新因子码(SM4-6/CN1-5/OW1-4/MG1-7/DISP5-10)各定义1次
- requirement-type-spines 被 9 个消费者引用
- 术语零漂移(消费写类/展示聚合类 13文件统一)
- 断链已修(draft-pipeline 引spines, 旧§零引用清零)
- 推卡回归guard intact(默认决策类兜底)

## 状态：4 修复完成，待最终 re-audit 确认