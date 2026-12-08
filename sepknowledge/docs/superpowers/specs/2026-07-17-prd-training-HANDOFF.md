# PRD 训练会话 — HANDOFF（2026-07-17）

> 新会话读这份先接上，别从零摸。目标：用 PM 的历史 PRD 继续训练/校准积分商城思维框架。

## 先读这些（按顺序）
1. 本文件（现状 + 本次盘点带来的变化）
2. 记忆 [[sepknowledge-prd-training-2026-06]] — 上一轮训练怎么做的（数据获取/三阶段/防过拟合/agent-team三遍加固），**方法论仍适用**
3. `.training/TRAINING-PLAN.md` — 150+50+150 三阶段方案 + 域边界硬约束（防过拟合）
4. 记忆 [[three-phase-prd-flow]] — /draft 的 Writer-Reviewer loop **本次刚升级**（见下）

## 训练怎么起（已就绪的资产）
- **语料**：`.training/clean-prds/`（34 篇第一手逐字 PRD，已清洗）。够用；要新 PRD 见下。
- **抓新 PRD**：PM 给 joyspace.jd.com 链接 → `.training/fetch-prd.mjs`（调 **joyclaw bridge**，非 joyspace-api-kit——后者 40003 无权限）→ `clean-prds.mjs` 清洗。逐字提取不要总结。
- **训练工具**：`/extract-thinking`（由 `domains/finance/skills/prd-thinking-extractor/` 提供）——从 PRD 反向提炼思维、评估完整性、把前沿指针晋升为骨架。
- **训练日志**：`.training/findings/phaseN-log.md` 累积；框架改动直接落 `domains/finance/knowledge/`。

## ⚠️ 本次盘点带来的变化（训练前必须知道，否则会踩）

1. **五层架构已迁移，TRAINING-PLAN.md 的路径过时**：
   - `knowledge/process/` → 现在是 `domains/finance/knowledge/`（思维框架）+ `common/knowledge/`（通用因子）
   - `knowledge/core/` → 现在是 `domains/finance/knowledge/architecture/code-context/`（代码来源）+ `applications/{exchange,ware-stock,point-pay}/knowledge/`（模块事实）
   - 读 TRAINING-PLAN 时按此换算；框架文件真身在 `domains/finance/knowledge/`。

2. **/draft 的 Writer-Reviewer loop 刚升级（commit 1d12c91）——影响 Phase 2/3 训练**：
   - Writer 现在产**两个文件**：`draft/v{round}.md`（纯PRD）+ `draft/v{round}.reasoning.md`（推理轨迹：类型判定/架构归属/CN5闸/因子扫描，按类型分层）。
   - Reviewer **三阶段读取**：阶段1 只读纯PRD做独立判定(D7-A commit)，阶段2 才读 reasoning 对照(D7-B)，四条防带偏铁律。
   - **对训练的直接利好**：`prd-thinking-extractor` 已改为**优先直读 reasoning 文件**提炼思维（比从终版反向重扫更准，尤其"为什么没做X"的排除决策）；历史 PRD 无 reasoning 文件时回退反向重扫。Phase 3 生成新 PRD 时，Writer 会自然产出 reasoning，训练可直接采集。

3. **A/B/C 颗粒度单一真相源 = `requirement-type-spines.md §四`**（不是 checklist）。checklist §颗粒度 已改成镜像它（7行）。校准评级时改 spines §四，checklist 跟随。

4. **代码接地校验统一在 `~/jd-repos/<repo>`**（`.repos/` 已删）。训练若要核实代码事实，用 `git -C ~/jd-repos/<repo> show origin/release:<path>`。

## 框架现状（起点）
- 22 类因子族（域专属 STK库存/LIM限购/CN逆向6语义/AMEND改单/OW转赠/AUTH鉴权 + 通用 M/SM/COMP/DISP/TR/E/P 等）。
- 成熟度终评「成熟内核 + 守卫前沿」：单用户+1:1 场景生产可用；N:1聚合(众筹/拼团)/概率抽奖/B端ORG/时段排期 = 前沿，标了指针+守卫，**待真实 PRD 出现再用 /extract-thinking 晋升为骨架**（不臆造骨架=防过拟合）。
- 样本类型分布见 `requirement-type-spines.md §五`（33篇实证，状态流转/逆向+消费写+库存为主）。

## 未尽/观察项（可能是新一轮训练的入口）
- 部分因子 💡 示例是通用写法（语料该场景是模板态），后续更充实 PRD 时回填真实好例/反例。
- 观察项（当年不建、待语料）：时间作为排期/调度轴（非仅效期）、对账/监控作为产品需求、N:1聚合、概率抽奖、B端机构-成员两层。
- reviewer 抽检发现的 core 待补 gap：jd-sep 两套黑名单（风控黑名单/返积分黑名单）是否进 capability-map 黑名单行（见 [[sepknowledge-capability-graph-upgrade]]）。
