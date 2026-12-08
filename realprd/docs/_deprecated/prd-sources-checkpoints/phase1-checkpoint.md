# Phase 1 (skill 调优 25 轮) — 设计与进度

> 创建 2026-06-18。compaction 后恢复 Phase 1 的依据。配合 MASTER-checkpoint.md。

## 核心诊断（3 个独立审计一致结论）

因子库 thinking-factors.md 已通用化（有 SM 状态机/COMP 补偿/DISP 展示/E6 幂等类）。
但"生成骨架"仍是推卡专用，没用上这些因子：
1. prd-thinking-extractor：M1-M17 偏推卡，Phase 2 锁死扫描("不得自创模式")→ 退卡/核销 PRD 被强行套推卡视角
2. prd-writer Rule 4 Step 0-7：Step 2 硬编码"先反向穷举不推条件"(假设推/不推决策)，状态机思维被降级到 Step 7(失败)；"因子覆盖兜底"只列 5/11 类（漏 SM/COMP/DISP/E）
3. prd-reviewer D7：严重档是 M4/M5/M6(推卡)，而幂等/状态机/补偿根本不是 M 模式 → 核销漏幂等(双重扣款)只算"提醒"
4. draft-template 写法要求：全是推卡形状；缺 状态机/补偿链路/幂等/展示降级/抵扣顺序 写法要求
5. extract-pipeline：无需求类型识别，不引用 thinking-factors

## 解法：需求类型路由（保留推卡路径不回归）

### 两个正交轴

**轴1 — 核心动作类型（决定 Step 2-3 构造骨架）**，4 值 MECE：
| 类型 | 卡中台场景 | Step2-3 构造骨架 | A级模式锚点 |
|------|-----------|-----------------|-----------|
| 决策类 | 推卡/推档位/屏蔽/选优/即买即用 | 反向穷举不做条件→反直觉例外→条件分支树→选取/排序四要素 | M4/M4a/M6/M7,F1,S1-5,C1-7 |
| 状态流转类 | 充值生命周期/退卡/退款/认款/膨胀金转充 | 状态全枚举→合法转移→终态定义→无悬空中间态→回滚范围→补偿链路 | SM1-3,COMP1-3,E3,M7 |
| 消费/写类 | 核销/用卡/抵扣/扣次数/提单 | 幂等键→重复请求处理→抵扣/扣减顺序→部分成功补偿 | E6,COMP1,抵扣顺序,M9 |
| 展示/聚合类 | 卡包/余额聚合/明细/店铺展示 | 多源来源标注→透传vs加工→排序/分页/空状态→部分失败降级 | DISP1-4,M9,M10,M12 |

**转移变体**（状态流转类的子型，转赠/收礼/退回）：在状态流转骨架上+权属转移+领取/撤回幂等+过期回收+双方可见性(SM,T3,E6,COMP)

**轴2 — 变更性质（overlay，决定 Step 4 强度）**，3 值：
| overlay | 触发 | 强化模式 |
|---------|------|---------|
| 新增能力 | 新卡种/新场景 | M16复用精确+VT1卡种差异矩阵 |
| 迁移/分工 | 接口迁移/职责迁移/算法接入 | M8新旧对照+M9职责+M11依赖+M12显式不变 |
| 策略变更 | 改已有策略 | M8新旧对照+MS1互斥/共存 |

**通用骨架（所有类型都走）**：Step0 定边界 / Step1 拆分 / Step5 协同 / Step6 不确定 / Step7 失败。
只有 Step2-3(核心规则塑形) 按轴1路由，Step4 按轴2叠加。
**一个 PRD 可混合**：每个功能点独立判类型（如 prd-05 充值=状态流转 + 展示卡=展示类）。

### 单一真相源
新建 `knowledge/process/requirement-type-spines.md` 为唯一权威定义。
被引用：prd-writer Rule4 / prd-reviewer D7 / draft-template / extract-pipeline / prd-thinking-extractor。
其他文件只引用不复制（防 4 文件漂移——审计已警告 M 定义在 4 处重复）。

## 25 轮计划（✅ 已完成）
- R1-3: ✅ 建 requirement-type-spines.md（单一真相源：4主类型+3overlay+通用骨架+类型颗粒度+样本标注）
- R4-8: ✅ 通用化 prd-thinking-extractor（解锁扫描锁+泛化M4/M6/M7触发+SM/COMP/IDEM/DISP/OWN升为可扫描动作类模式+类型路由）
- R9-13: ✅ 通用化 prd-writer Rule4（Step0前置判类型+Step2-3按4类型路由表+兜底扩到11类）+ writer-step-checklist按类型重构
- R14-17: ✅ 通用化 prd-reviewer D7（类型感知严重度：消费写类漏幂等=严重）+ checklist动作类模式+grading.md补SM/COMP/IDEM/DISP/OWN量化
- R18-21: ✅ draft-template加5个写法要求（状态机/补偿/幂等/展示降级/抵扣顺序）+泛化业务规则/拆分原则 + deliver-template/pipeline保留槽位 + extract-pipeline Step2.5类型识别 + framework快查表加4类型行
- R22-25: ✅ 独立双 agent re-audit + 修复
  - 推卡回归：**INTACT 无回归**（决策类=推卡，M4/M6/M7全保留）
  - 通用化压测：退卡/核销/展示**三类均 ROUTES CORRECTLY**
  - 修复3缺陷：①术语漂移统一(消费写类/展示聚合类) ②grading.md补动作类量化 ③A/B/C颗粒度表对齐4类型(核销原无评级位)

## 验证结论
- 通用性达成：4主类型端到端路由正确，覆盖卡中台8模块+逆向流
- 推卡无回归；跨文件术语+模式编码一致；单一真相源 requirement-type-spines.md

## 不变的约束
- 卡中台词汇保留（不做领域无关泛化）；类型都是卡中台真实场景
- 推卡路径=决策类，行为不变（防回归）
- 类型是"加思维"不是"分桶"；通用骨架对所有类型生效
