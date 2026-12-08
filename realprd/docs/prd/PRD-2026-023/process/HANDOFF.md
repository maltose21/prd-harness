# PRD-2026-023 交接文档（供新会话冷启动接手）

> 写于 2026-08-17。原会话因模型调用不稳定中断。新会话读完本文即可续接。

## 一、任务是什么

基于桌面 BRD `【BRD】购物车场景购物卡露出策略优化.pdf`（路径已脱敏），用 **realprd 项目的 card- 系列 skill**（不是手动）生成产品级 PRD。

**硬规则（用户两次强调）**：realprd 做 PRD 必须走 skill（`/extract`→`/draft`→`/deliver` = card-extract-pipeline / card-draft-pipeline / card-deliver-pipeline），禁止用 Read/Write 手动复刻——手动会丢质量闸门 + skill-observer 采集不到。已存记忆 `use-project-skills-not-manual-for-prd.md`。

## 二、需求一句话

购物车品牌购物卡入口从静态文案「充购物卡」→ 勾选后动态露出档位「充xxx送yy」，试金石 AB 三组选档（组1最接近档/组2向下取最高档/组3不选档）。一期仅品牌购物卡。需求类型=决策类-选取型+策略变更overlay。

## 三、已完成

1. **手动版**（第一版，用户指出违规）已归档：`docs/prd/PRD-2026-023_manual-draft-deprecated/`，仅作对照，别用。
2. **skill 版 extract 完成**：`docs/prd/PRD-2026-023/extract/v1.md`（+answers.md+process/metrics.md）。真实调了 card-extract-pipeline→brd-logic-critic→reality-gap-checker→question-router→scope-filter 全链，采集已命中。
3. **skill 版 draft v1 完成**：`docs/prd/PRD-2026-023/draft/v1.md`（345行，card-prd-writer 产出）。
4. **card-prd-reviewer 已审**：判 **L1 通过**，6 个重点核验全对，只有 4 条提醒级 polish。
5. **polish 已改 1/4**：line 234 异常场景 `[from:Constitution#8 / LR-001]` → 已改为 `[from:LR-001]`。

## 四、剩余任务（已全部完成 2026-08-17）

> 以下 A/B/C 均已收尾。新会话若接手，直接看 draft/v2.md（评审稿）+ meta.yaml + draft/review-log.md。

### A. draft v1 的 3 条 Reviewer polish —— ✅ 已改，另存 draft/v2.md

改完后另存为 `draft/v2.md`（或原地改 v1 也可，但建议 v2 留迭代痕迹），并更新 `draft/review-log.md` 记录本轮收敛。

**完成情况**：
1. ✅ 溯源区 `Constitution#8 / LR-001` → `LR-001`（v2 line 316）。PD-2 幂等处 Constitution#8 未动。
2. ✅ `19 套档位计算规则` → `20 个档位计算版本（0–10,12–18,101,102，无11）`（v2 line 310 + extract/v1.md CH-1/PD-1/坍缩说明 3 处同步）。
3. ✅ 组2③并列 → 补 LR-011 多值择一 ⚠️ 提示（v2 line 188）。
4. ✅ 上浮额（第4条）登记归并 PQ-2，未单独改。

### B. 更新 meta.yaml + review-log.md —— ✅ 已完成

- `meta.yaml`：已重写（旧手动版内容清掉），按 PRD-024 完整格式，标 status=phase2_draft_done、stages（extract v1/draft v2/deliver 未开始）、key_findings、三方待确认、skill_findings。
- `draft/review-log.md`：已建，存 Reviewer Round 1（6 重点核验 + 4 条 polish 收敛表 + 结论）。

### C. 是否进 deliver —— ✅ 结论：不进

**不能进**。draft §10 判定 ❌：BQ-1/BQ-2（组1方向+防坍缩）是致命阻塞，须业务方确认。deliver 要等业务回填。可以先把 draft v2 作为评审稿交出。

## 五、关键事实（新会话别重查，已坐实）

- **组2"向下取档"=真新增**：Reviewer 独立读源码确认，现状 20 个计算版本全部向上取≥当单档（`biggerThanWithNullAsMin`），V17 是 clamp 非向下、V18 按力度非方向，grep 向下取零命中。技术实现归研发（🔧 PD-1）。
- **组1方向必须留占位不填死**：BRD 描述"已达门槛"与举例"勾选900→充1000"矛盾（BQ-1）；且若按"已达门槛"口径会与组2坍缩成同一组、AB失效（BQ-2）。这是致命阻塞，业务方拍板。
- **越界项**（已正确划界，别再当卡中台功能点）：文案渲染→购物车中台；档位/赠金配置→激励系统；AB切量/指标→试金石+业务方；勾选金额聚合口径（店铺小计vs整车）→购物车中台（scope-filter 判越界，留了边界声明）。
- **现状是否分新老**：不能写成"替代新老差异化"结论，是 RQ-1 待研发核实（购物车可能走轻量策略，本就不分新老、切量可能是新增）。

## 六、三方待确认清单（PRD §7 已列全）

- [业务] BQ-1 组1方向 / BQ-2 组1防坍缩 / BQ-3 超档边界 / BQ-4 等距取档 / BQ-5 AB指标
- [产品] PQ-2 组2取档口径（本金 vs 本金+赠金）
- [研发] RQ-1 购物车走哪个策略+切量挂载层
- 🔧 PD-1 组2向下取档改造范围 / PD-2 幂等
- 已排除：PQ-1 勾选金额口径（越界归购物车中台）

## 七、收尾提醒

- 全程用 skill，别手动复刻（用户硬规则）。
- 结束前跑 `/neat-freak` 同步 memory（全局要求）。
- 别建议 harvest（PRD 没上线，知识不沉淀）。
