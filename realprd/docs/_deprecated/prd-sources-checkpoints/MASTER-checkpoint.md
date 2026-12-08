# MASTER 执行 checkpoint（4 阶段大任务）

> 创建：2026-06-18 | 本文件是 compaction 后恢复工作的首要依据
> Goal（用户 /goal 设定，Stop hook 强制）：
> 1) skill 调优 25 轮（用 skill-creator + skill-auditor）
> 2) 全量 PRD 一手深度抽取 50 轮（不靠 joyclaw 总结，反复提炼+查缺补漏）
> 3) PRD 输出框架优化 50 轮
> 4) 把思维融入生成过程（memory/CLAUDE.md/hooks，保证真实生效）
> 约束：最大推理+不计 token；上下文长就压缩；**通用化=覆盖所有卡中台域需求**（不过拟合这 7 份，但也不要求跨业务域）。

## 北极星：防过拟合

当前框架偏向「推卡/推档位」类需求。卡中台域还有这些需求类型，框架必须覆盖：
| 需求类型 | 代表场景 | 当前框架覆盖度 |
|---------|---------|--------------|
| 推荐决策 | 推卡/推档位 | ✅ 强（M4/M6/M7 都为此设计）|
| 逆向流程 | 退卡/退款/回滚 | ⚠️ 弱（仅 M17 沾边，缺状态机/补偿）|
| 核销使用 | 用卡/抵扣/扣减顺序 | ⚠️ 弱（M3 生命周期沾边）|
| 转赠 | 卡转赠/权属变更 | ❌ 缺（权属、领取、撤回）|
| 展示聚合 | 卡包/明细/余额聚合 | ⚠️ 中（M10 透传沾边）|
| 兑换 | 权益兑换/码兑换 | ❌ 缺 |
| 系统分工 | 算法接入/职责迁移 | ✅ 中（M8/M9/M11）|

**通用化判据**：每个 M 模式、每个因子、每条模板写法要求，问"换成退卡/核销/转赠需求还成立吗？" 成立→通用；只对推卡成立→标记为"推荐类特化"，提炼出其背后的通用思维。

## 7 份 PRD 一手清单（已主 agent 通读 verbatim，非 joyclaw 总结）

| PRD | 主题 | 核心模式实证 | 一手关键点 |
|-----|------|------------|-----------|
| prd-01 | 购物卡推卡(商详+结算,即买即用两步调用) | M1场景分治/M2时序拆分/M4反向穷举(9条不推)/M5/M17失败分类 | 第一次调用信息不全(只有商品金额),第二次完整信息;两次调用规则用删除线标"此阶段不适用" |
| prd-02 | 商详卡权益(多卡种,屏蔽,优惠券,赠金有效期) | M4屏蔽穷举/M10透传vs加工(有效期绝对→相对换算)/M9职责/卡种×有效期类型映射 | "位置标识=商详弹层"调整校验范围(部分字段不传则跳过校验);优惠券作副利益点 |
| prd-03 | 算法接入档位推荐(LTV分群,分工,切量) | M9分工表(最佳实证)/M15切量(3实验组)/M8新旧对照(✅/❌→) | 卡中台做资格判断,算法做推荐;逐条标✅卡中台/❌→算法决策 |
| prd-04 | 代我充饭卡(推一个/推多个/推多个+代我充) | M4a反直觉例外(抵扣为0也推)/M6选取/M1按输出形态拆 | 服务费>赠金不下发;1000>本金>(待支付-余额+50)的档位;三种输出形态各自规则 |
| prd-05 | 健康品牌卡(充值/展示/结算用卡 生命周期) | M3生命周期(查/勾/用/回滚)/M10透传(本金→E卡+赠金→红包)/M16复用("同其他卡") | 回滚"暂无改动"也声明;余额聚合标来源;红包侧增类型 |
| prd-06 | 档位逻辑变更(e卡新人1分购,购物卡新人,算法vs固定档) | M8新旧对照(表格两列)/M5(1分购0.01得1.01)/M6级联降级(算法→固定→不推) | 极端值驱动规则:赠金四舍五入为0→发现需1分购;算法档与固定档优先级 |
| prd-07 | e卡加商详卡权益/勾卡进结算/购物车支持e卡 | M16复用("—原购物卡逻辑"逐条标注,最佳实证)/M4屏蔽/M13删除线决策痕迹 | 复用逐条标来源;"仅E卡余额=0才推"特殊规则;购物车推卡优先级 |

## 阶段进度

- [x] Phase 0: 通读+grounding ✅
- [x] Phase 1: skill 调优 25 轮 ✅（建需求类型路由结构，单一真相源 requirement-type-spines.md）
- [x] Phase 2: PRD 一手深抽取 50 轮 ✅（3路并行一手深挖，因子库 11→14 类，无 fabrication）
- [x] Phase 3: 输出框架优化 50 轮 ✅（结构化输出块模板+L0-2/L1-6 类型感知，mock验证）
- [x] Phase 4: 融入生成过程 ✅（CLAUDE.md规则5/12+hooks+memory，端到端审计修4断链+2残留）

## 最终成果（2026-06-18 大改造完成）
核心：**需求类型路由**解决推卡过拟合。4 主类型（决策/状态流转/消费写/展示聚合）+转移变体，各走思维骨架；通用骨架Step0/1/5/6/7一样，Step2-3按类型分流；CN5逆向路径辨别闸防越界。
- 单一真相源 `knowledge/process/requirement-type-spines.md`，被 9 消费者引用不复制
- 因子库 14 类（加 CN消费/OW转移/MG迁移分工/SM4-6/DISP5-10），全部 grounded 无 fabrication
- 全链路类型感知：extract Step2.5 → writer Rule4 → reviewer D7 → draft/deliver template → hooks PostWrite+Stop
- 验证：推卡无回归(双agent确认) + 退卡/核销/展示路由正确(mock生成) + 端到端无断链 + 零术语漂移
- 通用化达成且不过度：覆盖卡中台 8 模块全部需求类型，保留卡中台词汇，不跨业务域

## 验证产物（checkpoint 文件）
phase1/2/3/4-checkpoint.md + phase2-findings.md（一手深挖 ~46 findings 全记录）

## 关键文件清单

| 文件 | 角色 |
|------|------|
| skills/prd-thinking-extractor/SKILL.md | 思维模式提取 skill（292行,M1-M17）|
| skills/draft-pipeline/SKILL.md | Phase2 Writer-Reviewer loop |
| skills/extract-pipeline/SKILL.md | Phase1 提取 |
| skills/deliver-pipeline/SKILL.md | Phase3 裁剪 |
| agents/prd-writer.md | 正向构建(Rule1-6,含Step0-7流水线)|
| agents/prd-reviewer.md | 反向验证(D1-D7)|
| knowledge/domain/thinking-factors.md | 52因子,10类（最大,34KB）|
| knowledge/process/thinking-model-checklist.md | reviewer 18+7 checklist |
| knowledge/process/thinking-model-grading.md | 量化评分 |
| knowledge/process/writer-step-checklist.md | writer step 自检 |
| knowledge/templates/draft-template.md | PRD 模板+写法要求 |
| docs/prd-sources/thinking-patterns-framework.md | 核心框架 v3(444行)|
| knowledge/domain/cross-module-rules.md | 跨模块 XM-1~8 |

## 防过拟合执行原则（贯穿所有阶段）

1. 不删除卡中台实证（它们是证据），但每个模式/因子要分两层：**通用思维**（领域内任何需求都适用）+ **场景特化举例**（推卡/退卡/核销等具体）
2. 主动补齐非推卡需求类型的模式：逆向流程(状态机/补偿)、核销(扣减顺序/幂等)、转赠(权属)、兑换
3. checklist 盲区从"统计型(7份PRD零覆盖)"改为"逻辑型(因子重要性)"
4. 每轮产出标注"这条对退卡/核销/转赠成立吗"的通用性自检
