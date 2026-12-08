# 京豆知识库按部门架构全面重组 — 设计文档

> 日期：2026-06-26 · 状态：已 PM 批准启动（/goal：最大算力、不计 token、agent team、修改/审查分离、每层每文件准确、零丢失）

## 1. 背景与问题

现知识库把京豆系统建模为 **4 仓库 / 6 功能模块**（income/consume/balance/activity/pop-bean + global）。
PM 提供的部门架构实为 **7 域 / ~30 应用 / 24 git 仓库**（多应用同仓）。旧库属"蒸馏不全"，京豆预算/任务/看板/订单抵扣规则/用户服务/商业化SEP/购物返豆等整片区域零覆盖。

代码已全部就位：**24 仓全 clone + codegraph 全索引**（~16500 文件 / ~344k nodes），本地 `~/jd-repos`。

## 2. 目标

知识库符合部门架构，每层每文件准确、可追溯、以真实代码为准、零内容丢失。

## 3. 域 → 仓库映射（canonical）

| 域 | 目录 | 仓库 |
|----|------|------|
| 京豆（核心） | jingbean | jifen-soa, marketingbeans, newadmin.jpos, jingbean-binlake, bean-deduction-rule, jingbean-core |
| 京豆预算 | budget | jingbean_erp |
| 京豆任务 | jobs | newsoa.jpos, jingbean.dataBack.worker, points-expire, jbeanAccount, jpos.work, jingbean-data-work |
| 京豆看板 | board | jpos-board, jpos-board-frontend |
| 积分(商业化/SEP) | sep | jd-sep, jposMiddleware, dispatchsvc |
| 购物返豆 | shoppingbeans | admin.shoppingbeans.jd.local（后台+中间件+work 同仓） |
| POP 营销 | pop | pop-bean, pop-bean-man |
| 表外·待确认归属 | mall | fin-point-mall, point-shop-sep, point-shop-sep-score |

> 共享仓库（marketingbeans/jingbean-binlake/jingbean_erp/jingbean-data-work 跨京豆与商业化）在 `_registry.yaml` 记 `domains: [..]` 多归属，主文件归主域、他域交叉引用。
> 表外 3 仓真实归属由 Phase 1 代码分析判定 + PM 二次确认。

## 4. 目标文件结构

```
knowledge/
  architecture.md          ← 改写：7域/30应用/24仓全景 + 调用关系 + SoT
  core/  (代码真相层，域优先，每条 file:line 引证)
    _registry.yaml         ← 单一真相源：仓库×域×本地×索引×覆盖度
    global.md              ← 改写：域映射不写死 4 仓
    jingbean/  income.md consume.md balance.md activity.md (移入+增强)
               admin.md binlake.md deduction-rule.md core-user.md (新建)
    budget/erp.md   jobs/*.md   board/index.md
    sep/*.md   shoppingbeans/index.md   pop/pop-bean.md(移入+增强)   mall/index.md
  modules/  (产品验证层，同构 7 域)
    global.md + 既有 income/consume/balance/activity 移入 jingbean/、pop-bean 移入 pop/
    新域仅建骨架，标 ⚠️ 待PM沉淀（不编造产品认知）
  code-context/ (业务语言代码摘要，同构 7 域) + 改写 index.md(24仓)
  _meta/  source-registry / freshness / evolution-log 更新 24 仓
```

**零丢失铁律**：现有 5 个 core 内容文件（income/consume/balance/activity/pop-bean，含数十条 BR-XXX file:line 规则）+ 6 个 modules 文件 + global，全部内容**进栈不丢**：移入对应域目录时所有 BR 规则逐条保留，只增不删；reviewer 对 `.kb-backup-20260626/` 做无损 diff。

## 5. Agent-team 执行（Workflow 编排，修改/审查独立上下文）

```
Phase 1 ANALYZE  24 仓 × 1 分析 agent（独立 ctx，codegraph query CLI + Read）
   输出结构化 schema：仓库身份/域/入口/DomainService/状态机/配置开关/跨系统调用/
   业务规则(file:line)/覆盖度自报。jd-sep(132k nodes) 先定位京豆相关子模块再聚焦。
Phase 2 WRITE   8 域 × 1 writer（独立 ctx）
   依本域分析结果写 core/{域}/ + code-context/{域}/；既有内容移入时逐条保留；
   modules/{新域} 仅骨架。不同域写不同目录，无文件冲突。
Phase 3 REVIEW  8 域 × 1 独立 reviewer（与 writer 不同 ctx）
   对抗审查：①准确性(逐条对 codegraph/源码)②完整性(对 backup 无损)
   ③越界(core 是否混入产品判断)④全文业务语言⑤file:line 溯源齐全。产出问题清单。
Phase 3.5 FIX   有问题的域 × 1 fixer 按 reviewer 清单修。
Phase 4 INTEGRATE  主线（我，非 agent）：改写 architecture.md/_registry/global/
   code-context-index/_meta；修 CLAUDE.md/sync-core.md/agents/commands/skills 写死的
   "4 仓/5 模块"与旧路径引用（~46 文件）；最后 1 个一致性 agent 做跨域终审。
```

**"每行代码都要理解"落地标准**：24 仓全索引；每仓入口/服务/核心流程/配置/跨系统调用经 codegraph + 源码读取并 file:line 引证；分析 agent 显式报告已覆盖/未覆盖区。不假装逐字，而是全覆盖、可追溯、有引用、缺口透明。

## 6. 硬约束

- `core/` 只写代码可验证事实（CLAUDE.md 规则#6）；训练/思维内容禁入 core。
- PRD 输出全文业务语言：core 含技术名仅供内部验证，不影响（core 非 PRD 输出）。
- 纯文档改动；git + `.kb-backup-20260626/` 双备份；改前工作区已快照。
- 知识库变更，结构与映射已 PM 确认；执行中遇真实歧义（如表外仓归属）标记待确认，不静默编造。

## 7. 验收

- 24 仓全部在 `_registry.yaml` 且每仓有对应 core 或 code-context 落点。
- 旧 5 core + 6 modules 内容零丢失（diff backup 通过）。
- 无写死"4 仓库"残留；PRD pipeline 引用路径全部更新且可加载。
- 每条 core 事实可追 file:line；表外仓与未覆盖区显式标注。
