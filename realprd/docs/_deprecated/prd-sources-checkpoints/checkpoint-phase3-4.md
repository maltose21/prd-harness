# Phase 3-4 工作 checkpoint

> 保存时间：2026-06-17
> 目的：compact 后恢复工作上下文

## 已完成

### Phase 1: Skill 调优 5 轮 ✅
- skill 文件：skills/prd-thinking-extractor/SKILL.md (277行)
- 核心改进：每模式增加"生成时自问"、模式共现关系、报告严重度分级、agent不得自创模式

### Phase 2: 全量 PRD 深度提取 10 轮 ✅
- 框架文件：docs/prd-sources/thinking-patterns-framework.md (v3)
- 18个思维模式 M1-M17 + M4a子模式
- 7个元特征 + 3个候选元特征
- 颗粒度等级公式（A/B/C级）
- 弱项改进模板（M9/M10/M11/M16）
- 使用流水线（Step 0-7）
- 需求类型→模式快查表
- PM 强弱项雷达图

### Phase 3 Round 1 完成的分析
Phase 3 agent 产出了完整的：
1. **模板Section→M模式映射表**（17个模式×20个section的完整映射）
2. **覆盖差距分析**：模板17个M模式中仅M1充分覆盖，M2/M9/M13/M16部分覆盖，其余12个完全缺失
3. **12个补充写法要求**（M4反向穷举、M4a反直觉例外、M3生命周期、M6选取四要素、M7分支树、M8新旧对照、M10透传加工、M11依赖、M12显式不变、M14就地标注、M15切量、M17失败分类）
4. **4个已有要求改进**（M2时序拆分、M16复用声明、M9职责归属、M3生命周期补充到拆分原则）
5. **18条Reviewer Checklist**（按M1-M17组织） + **7条元特征检查项**

## 待完成

### Phase 3 Round 2-10: 将分析结果写入实际文件
需要修改的文件：
1. knowledge/templates/draft-template.md — 融入12个补充写法要求 + 4个已有改进
2. knowledge/templates/deliver-template.md — 同步轻量版检查点
3. 新建 knowledge/process/thinking-model-checklist.md — reviewer checklist（18+7条）

### Phase 4: 融入生成过程
需要修改的文件：
1. memory/ — 保存框架摘要和PM强弱项
2. CLAUDE.md — 增加思维模式检查规则（引用框架和checklist）
3. skills/draft-pipeline/SKILL.md — 在writer和reviewer loop中集成M1-M17检查
4. agents/prd-reviewer.md — 增加思维模式评估维度
5. agents/prd-writer.md — 增加思维模式引导

## Phase 3 agent 产出的关键内容（需要写入模板）

### 最高优先补充项（不写就必返工）

**M4 反向穷举写法要求**：
- 业务规则区分两部分：先写"不执行条件"（反向穷举），再写"执行逻辑"
- 不执行条件按维度组织：用户/商品/金额/状态
- 每条独立成行，条件间OR/AND显式标注
- 三种范式：完整列举型/继承覆写型/增量迁移型

**M6 选取四要素写法要求**：
- 必须写明四要素缺一不可：比什么/向哪个方向/并列怎么办/无满足条件怎么办
- 区分比较选取 vs 级联降级两种变体

**M17 失败原因分类写法要求**：
- 按调用链环节分组
- 每组区分正常失败（业务拒绝）和异常失败（系统故障）
- 标注对用户的影响

### 高优先补充项（PM弱项需模板强制）

**M8 新旧对照写法要求**：
- "现有|新规则"两列对照逐条分行
- 共存/替代/AB实验关系必填
- 三种可视化：表格/Inline修订/职责迁移表

**M10 透传vs加工写法要求**：
- 每个输出字段标注：透传(来源:XX) / 本系统计算(公式:XX) / 聚合(来源1+来源2)
- 有加工的写出加工逻辑
- 字段缺失时处理方式

**M9 职责归属改进**：
- 每条规则标注执行系统
- 输出字段逐字段标注来源系统
- 多系统协同时功能点末尾用职责分工表汇总

### Reviewer Checklist 18+7 条（完整版）
见 Phase 3 agent 产出的第5部分

## 关键文件列表

| 文件 | 说明 | 状态 |
|------|------|------|
| docs/prd-sources/thinking-patterns-framework.md | 核心框架 v3 | ✅ 完成 |
| skills/prd-thinking-extractor/SKILL.md | 提取skill | ✅ 完成 |
| knowledge/templates/draft-template.md | PRD模板 | 🔄 待更新(Phase 3) |
| knowledge/process/thinking-model-checklist.md | reviewer checklist | 🆕 待创建(Phase 3) |
| skills/draft-pipeline/SKILL.md | 生成pipeline | 🔄 待更新(Phase 4) |
| agents/prd-reviewer.md | reviewer agent | 🔄 待更新(Phase 4) |
| agents/prd-writer.md | writer agent | 🔄 待更新(Phase 4) |
| CLAUDE.md | 项目规则 | 🔄 待更新(Phase 4) |
| memory/ | 持久记忆 | 🆕 待创建(Phase 4) |
