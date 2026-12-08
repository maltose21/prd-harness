# Reviewer 报告 — PRD-2026-008 draft v1（prd-reviewer, context:fork + Explore 独立判定）

> 独立 Reviewer 输出（read-only agent），主流程据此收敛出 v2。三阶段隔离：阶段1(D1-D6+D7独立判定)只读 v1.md；阶段2(D7对照+D8)读 reasoning + design。

## 质量层级：L1（2 项 must-fix 后可冲 L2）

类型判定正确、CN5 边界正确、★放大存量坑已落地且带缓解——无根本性断裂（非 L0）；两个具体缺陷压在 L2 之下。

## D7-A 独立判定表（先落盘，读 reasoning 前 commit）

| FP | 独立类型判定 | 架构 | CN5/备注 |
|----|------------|------|---------|
| §3.1 批量创建 | 决策类(配置型/运营操作)+新增 | jd-sep | 写 N 条配置/任务行，无资产移动，非消费写 |
| §3.2 批次撤销 | 状态流转类(Processing→逻辑删/终态)+新增 | jd-sep | 撤销未执行=移除待执行配置，无资产移动 → 非逆向退，CN5 clean |
| §3.3 结果可见 | 展示聚合类+改造 | jd-sep | 读+放开状态过滤+补字段+worker回写 |

## D1 溯源/事实核验（逐条对 ~/jd-repos/jd-sep）

全部 CONFIRMED：任务表无批次列(`ActivitySupplementRecordMapper.xml:7`)；列表硬编码 PROCESSING(`ShopHandlerUtilService.java:2359`)；update `<set>` 写不了 stock(`.xml:113-133`)；worker 扫描无 LIMIT(`.xml:135-145`)+串行 for(`ActivityWareInventoryServiceImpl.java:153-159`)；clamp 仅内存(`.java:188-191`)、成功分支不落 stock(`.java:223-229`)；量[1,99999999](`AddHandler.java:60`)；时间≥now且∈[startTime,endTime](`.java:74,87,91`)；排序 created DESC(`.xml:38`)。

**❌ 例外（MISATTRIBUTION）**：§3.1 规则4"单条防重沿用'同一活动商品+同一时刻不重复建'"——代码 `repeatCheck:102-116` **只按 uuId 缓存防重**，无按(activity_ware_id+supplement_time)的记录级去重；design §5A 明确该键是"建议"新增（提案），非现状。"沿用"claim 了不存在的现状行为。

## D2/D3/D6 语言/宪法/合规
基本 clean。§8 [from:] 内代码标识合规（PRD 自有溯源格式）。Nit：🏗️架构定位行携带 web-shop/web-soa/worker/handler 技术词在 §8 外——designated 技术定位字段，低severity 不阻塞。CN5 逆向正确辨别，风控/客服 N/A 合理。

## D5 完整性
批量撤销对已执行任务处理**完整**（只撤未执行、已执行保留，对齐 design C4）；clamp/实际量可见**完整**（双列+口径对）。缺陷=D1 的去重误述（同属幂等规则完整性）。

## D7-B 对照（读 reasoning 后）
**零分歧**。Writer 三点类型/架构/CN5 判定与 D7-A 完全一致。CN5 边界推理（撤销未执行=配置移除,无资产移动,不越界）成立。D7 clean。

## D8 上游风险闭环（design → PRD 落点）

| design 风险 | 来源 | PRD 落点 | 状态 |
|-----------|------|---------|------|
| ★放大存量坑 | §5B | §5.2全 + §6.1削峰 + §3.1/§7-D6单批上限+时刻分散 | ✅ 落地+缓解 |
| 存量迁移(新列历史行空) | §4/§5A | §3.3规则6 + §6.4 | ✅ 落地 |
| 并发原子性(撤销vs worker竞态) | §4 | §3.2规则2方向安全 | ✅ 落地 |
| E6幂等(批量需新幂等键) | §5A | §3.1规则4批次级uuId落地；**记录级去重误述为沿用** | ⚠️ 部分(D1错) |
| 建单前置校验一致性 | §七#2 | §6.2 | ✅ 落地 |
| 伊藤批量适用+外部库存扛量 | §七#3/§5B | §6.3 | ✅ 落地 |
| worker削峰策略+单批上限值 | §七#1/§六 | §6.1+§7-D6 | ✅ 落地 |
| **批量建单整批事务回滚对称性**(部分插入失败→半批+批次号不全) | §4+§5A"需补" | **无**——§3.1只覆盖逐条校验跳过，非DB写原子性 | ❌ **未落地(severe)** |

## Must-fix（severity 排序）

1. **[SEVERE / D8]** 补"整批事务回滚对称性"落点（§6 待产研 或 §4 验收）：批量建单部分插入失败须整批回滚，避免半批+批次号不全。
2. **[MEDIUM / D1+D5]** 改写 §3.1 规则4：现状代码无记录级去重（`repeatCheck` 仅 uuId 缓存），(活动商品+时刻)键是 design 提案非"沿用"。

## Nits（不阻塞）
架构定位行技术词；batch_no/actual_stock 建表迁移可显式列为研发确认项。
