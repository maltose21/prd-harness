---
schema_version: 1
id: FINANCE-RULE-557
type: business-rule
title: requirement-type-spines · 决策类（DEC…
domain: finance
tags:
- requirement-type-spines
- 决策类（DECIDE）
- finance
- finance:requirement-type-spines.md#决策类（DECIDE）
summary: 决策类（DECIDE）
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-type-spines.md#决策类（DECIDE）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-type-spines.md#决策类（DECIDE）
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-type-spines.md
  legacy_line: 47
  legacy_end_line: 70
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 决策类（DECIDE）
  conclusion: 决策类（DECIDE）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-type-spines · 决策类（DEC…

## 定义
决策类（DECIDE）

## 结构
##### 决策类（DECIDE）
**核心动作**：系统对"要不要做某动作 / 做哪个"产出决策。
**积分商城场景**：商品推荐、兑换资格判定、屏蔽过滤、多权益选优、活动准入、限购判定。
**Step 2-3 构造骨架**：
1. **反向穷举"不做条件"**（M4）——先写什么情况不执行，按相关维度分类（推荐是用户/商品/积分/状态；其他决策按其相关维度，维度是示例非铁律）
2. **反直觉例外**（M4a）——"虽命中不做条件但仍做"的加粗标注
3. **条件分支树**（M7）——分群/区间/状态的完整映射，边界闭合，显式 else
4. **选取/排序四要素**（M6）——多候选时：比什么/方向/并列/无匹配。三变体：比较选最优 / 级联降级 / 顺序排列
5. **数值精确三件套**（M5）——涉及计算时：公式+取整+举例
**A级锚点**（判级以 §四 颗粒度表为单一真相源）：M4完整 + M1/M2拆分 + M6四要素(含并列) + M16无模糊复用；M7条件分支穷尽、M5计算三件套是决策类常配骨架步骤，按需求是否含分支/计算叠加。
**对应因子**：F1屏蔽、S1-S5选取、C1-C7计算、P1-P10配置(含P8三层下放/P10校验时机)、G1-G5分群、MS1-MS8多策略(含MS7指定价绕过/MS8会员叠加)

> **配置型需求怎么归类（积分商城高频，曾考虑设第5类型）**：活动建档/商品CRUD/采销工作台/抵扣规则配置等"配置型需求"在积分商城反复出现。**结论：不设第5类 MECE 类型**——配置本质是"为某个决策/状态流转/消费写提供参数"，单独成类会与四类重叠。改为：配置型需求归入其服务的主类型（多数是决策类），但走下面的**配置型专属 Step 2-3 清单**（不空转 M4/M6）。
>
> **配置型专属 Step 2-3 清单**（运营后台建档/配置类直接走这个，替代决策类的 M4/M7/M6）：
> 1. **运营端鉴权**（AUTH1-5）：权限主体/自营vs供应商双身份/跳转鉴权时序/补登录兜底/降级灰度
> 2. **配置三层下放**（P8）：每个配置项 man端配什么→shop端漏出什么(只读/可改)→C端走什么分支
> 3. **配置值域**（P1-7）：每项的值域/精度/边界是否允许/最大条目/上线后可编辑范围/进行中订单走原配置
> 4. **历史空值兼容**（P9）：新增配置项后历史活动该项为空的兜底逻辑
> 5. **校验时机**（P10）：值域合法性=保存时；库存=分配+提交时；限购=提交时
> 6. **⚠️ 逐配置项回扫领域因子**（关键，易漏）：配置项里若含——**时间**(展示时间/兑换时间)→回扫 T 系列（尤其展示时间≠兑换时间的四象限语义）；**⚠️ 定时执行的运营动作**(库存定时追加/活动定时启停)→回扫 T6（幂等只执行一次/过期不补/触发时资源校验，周期化前沿）；**库存/商品池**→回扫 STK（活动库存从基础库存分配 STK4/8；⚠️归还配置先判名额型vs物理产能型 STK3）；**金额/比例**→回扫 C 计算；**运费/标**→回扫 TR8-10 传标；**错误码/失败文案**→回扫 E8放行裁决 + E9文案映射配置化；**生效方式**→是否有审批态（回扫"状态×操作准入"+E8）；**⚠️ 活动间互斥/排期/时段占位**→MS1二值不够，组合回扫 P10时机+E8放行语义+P5/CROSS1重检范围+P9/STK10存量（见 MS1 因子升级指针）
> 7. **C端可调参数**（P11）：若配置最终暴露为 C 端用户可调（滑块/输入），走 P11
> 纯运营后台 CRUD（无 C 端决策）弱化 M4/M6，以上 1-6 为主干。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-type-spines.md#决策类（DECIDE）` |
