---
name: sepknowledge-realprd-alignment
description: 2026-07-13 拉齐 realprd PRD方法论三步大任务的进度与决策——阶段A完成，B/C待续
metadata: 
  node_type: memory
  type: project
  originSessionId: 7079a03b-9e5e-4d33-adaa-f1dffc0643c7
---

# 拉齐 realprd 方法论 + 四仓源码重读 + 全项目检查（三步大任务）

PM 2026-07-13 用 /goal 下的三步任务，跨多会话。plan 落盘在 `~/.claude/plans/wobbly-puzzling-hollerith.md`。

## 三个已锁定范围决策（PM 亲自回答）
- **拉齐范围 = 只移植方法论内核**，不动本项目五层架构。**Why**：本项目五层（common/domains-finance/applications/node-contracts/pipeline-templates）比 realprd 扁平结构先进，照搬结构会倒退。
- **代码研究深度 = 全量重读核心模块**，从源码逐个交叉验证重写，不信任现有 code-context。**Why**：与 [[feedback-core-update-from-code]] 一致（core 从代码写、不走捷径）。
- **交付节奏 = 先写 plan 再分阶段执行**。

## realprd 定位（跨会话有用）
- realprd 在 `~/Documents/trae_projects/realprd`，**非 git 仓**，卡中台域，扁平结构，跑过 14 篇真实 PRD（本项目当时只 2 篇）。
- realprd 领先本项目的是 **6 项流程方法论**；本项目反在五层架构/23仓 code-context/12 hooks 上更强。
- realprd `deliverables/` 是**自举生成器**（给别系统生成 sub-prd skill），本项目已有 prd-writer/reviewer agent，**不移植**。

## 阶段 A 已完成（2026-07-13，本会话）—— 6 项方法论移植
1. 工作元原则 → CLAUDE.md 顶部（第一性原理/对抗性验证/奥卡姆/最强配置）
2. `/sync-core` 命令 + node-contracts 契约（代码→code-context 同步，release 双基线）
3. 横切聚合层 `domains/finance/knowledge/architecture/_aggregate/`（call-chains 薄指针→cross-calls + config-and-rules 真聚合）
4. draft 模板 §0.6 功能点蓝图 + @reasoning 注释 + hook strip 逻辑（validate-prd-write.sh draft剥离/deliver不剥离，实测三场景过）
5. writer-step-checklist 补交稿前 G Gate（G1-G4通用 + G5-G7域专属STK/LIM/架构归属）
6. `requirement-analysis-spines.md` 证伪失效模式库（8条，与建构视角 requirement-type-spines 互补）
- 验收：清单计数 commands10/node-contracts10/思维框架9 与实际一致；全套 tests 7套件0失败。

## 阶段 B 已完成（2026-07-13）—— 四仓源码重读（3 Explore subagent，release 双基线）
关键订正（全带 file:line，已回写 code-context + applications + cross-calls + capability-map + overview）：
1. **"29步硬编排"是误传**——实为代码注释编号上限，happy path 约 34 个方法调用（ExchangeWareStandardServiceImpl:238-435）。全库 6 处已统一。
2. **兑换分流不是"activityWareId 白名单"单一机制**——实为双判断链：提交走 checkSwitchRule(新路径 businessType 白名单+活动商品黑名单兜底) / checkSwitchRuleOld(旧路径 activityWareId 白名单)，逻辑方向相反；取消按兑换单 ID 长度==16 分流(ForwardUtil:22-26)。
3. **fin-pm 取消 Saga 是 6 步**（补"取消权益"+"回滚限购"），code-context 原写 3 步已订正（business-rules R003 本就对）。
4. **防腐层 supplier 只 5 类**(ScoreSupplierEnum:HTTP/JSF/POINTS/CRM/WANJIA)，无独立"京豆"项(走POINTS)、商羚是 auth 非积分下游；两代supplier并行；addChannelScore命名反语义(实为回滚)；冻结仅京东积分。
5. **sep-score 发放 9 步**(补规则预处理/异常兜底/0积分分支)；se_score_user 表待废弃；京兑 sourceGroup 硬编码兑鸥。
6. jd-sep release 191 增量**多为基建**(dongdal/灰度切量/BizLog)，兑换核心无大改——比预设工作量小。

## 阶段 C 已完成（2026-07-13）—— 全项目彻底检查
- C1 结构：五层齐全，组件计数全对(commands10/agents14/skills10/node-contracts10/tests8)。
- C2 一致性：subagent 全库扫描抓 **5真冲突+4口径**全修。关键：CLAUDE.md"扣减都落京豆账本"过度泛化已改真多后端；4处旧分流表述同步双判断链；26仓→23仓统一(实际23仓)；商羚 identity→auth。
- C3 落地：发现 @reasoning/蓝图/失效库原是**孤立文件**，已补接线(draft Step5.5 + prd-writer Step-1 + extract Step2.4)。
- capability-map L44 矛盾核查：**非真矛盾**——cancel saga(主动取消)6步回滚 vs submit saga 失败补偿"权益已发强制成功跳补偿"是两个不同 Saga，措辞误导已订正。
- C4 tests：7套件0失败，全程无回归。
- **三阶段全部完成**。evolution-log 已记 2026-07-13 条目。
