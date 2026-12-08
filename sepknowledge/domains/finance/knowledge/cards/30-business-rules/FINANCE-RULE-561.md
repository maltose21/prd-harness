---
schema_version: 1
id: FINANCE-RULE-561
type: business-rule
title: requirement-type-spines · 转移变体（OW…
domain: finance
tags:
- requirement-type-spines
- 转移变体（OWNERSHIP-TRANS
- finance
- finance:requirement-type-spines.md#转移变体（OWNERSHIP-TRANSFER，状态流转类子型，第四种运动：跨用户横向权属转移）
summary: 转移变体（OWNERSHIP-TRANSFER，状态流转类子型，第四种运动：跨用户横向权属转移）
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-type-spines.md#转移变体（OWNERSHIP-TRANSFER，状态流转类子型，第四种运动：跨用户横向权属转移）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-type-spines.md#转移变体（OWNERSHIP-TRANSFER，状态流转类子型，第四种运动：跨用户横向权属转移）
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-type-spines.md
  legacy_line: 123
  legacy_end_line: 140
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 转移变体（OWNERSHIP-TRANSFER，状态流转类子型，第四种运动：跨用户横向权属转移）
  conclusion: 转移变体（OWNERSHIP-TRANSFER，状态流转类子型，第四种运动：跨用户横向权属转移）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-type-spines · 转移变体（OW…

## 定义
转移变体（OWNERSHIP-TRANSFER，状态流转类子型，第四种运动：跨用户横向权属转移）

## 结构
##### 转移变体（OWNERSHIP-TRANSFER，状态流转类子型，第四种运动：跨用户横向权属转移）
**核心动作**：一笔资产/权益的**归属在用户之间横向转移**（转赠/送礼/收礼/退回），区别于：正向流转(提交→履约)、逆向退(CN5)、就地改单(AMEND)。是**第四种运动**。
**积分商城场景**：已兑权益转赠好友、送礼、收礼领取、超时退回、主动撤回（如视频会员卡转赠）。
**⚠️ 第一道闸——这不是退积分**：转赠的"自动退回/撤回"是**权属回归**（权益归属指针拨回发起方），**不转积分、不退款**——CN5 第6语义。别套退积分逻辑。通知发送归消息系统（越界，仅提供"待领取"标识）。
**Step 2-3 构造骨架**：
1. **权属状态机**（OW1+SM1）——持有→转赠中(托管态)→已领取(归属转移) / →已退回 / →已撤回；中间态"权益属谁"必须明确（待领期锁发起方不可用、未属好友）
2. **跨账户守恒律**（OW5★最严重）——扣发起方一份 = 增接收方一份，**复式记账不变量**：多扣=资产消失，少扣=权益复制(一份变两份=套现/资损)。失败下守恒仍成立
3. **权属预占-实扣-释放**（OW6，类比 STK1/3）——发起=权属预占/锁定；领取=实扣转移；超时/撤回=预占释放。扣减发生在发起瞬间还是领取瞬间？待领期发起方能否主动撤回？
4. **claim/revoke 幂等**（E6）——领取幂等、退回/撤回幂等；48h 临界点"领取 vs 自动退回"竞态裁决（CN10）
5. **领取时限≠资产有效期**（OW3+CN8）——48h 领取窗口与权益自身有效期是两个时钟；待领期内权益到期的碰撞处理
6. **转赠风控族**（OW7★整类，价值搬运=套现/洗钱/黑产载体）——好友关系校验(真好友/关系时长)、受赠方收敛检测(一号大量收=归集套现)、同实名/同设备(左手倒右手)、频次图谱、转赠次数限制(OW4)
7. **双方可见性**（OW8）——发起方镜像状态(转赠中/已领/已退)、接收方待领入口；各端各看到什么
**A级锚点**：OW1权属状态机 + OW5跨账户守恒律 + OW6权属预占实扣释放 + claim/revoke幂等 + OW7风控 + OW3领取时限
**对应因子**：OW1-OW8、SM1-6状态机、CN5(第6语义权属回归)、CN8可领窗口、CN10竞态、E6幂等、T有效期碰撞
**为什么独立**：跨用户权属转移既非正向、非逆向退、非改单。守恒律破坏=权益复制套现，是这类需求的灾难性风险，其他类型骨架都不覆盖。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-type-spines.md#转移变体（OWNERSHIP-TRANSFER，状态流转类子型，第四种运动：跨用户横向权属转移）` |
