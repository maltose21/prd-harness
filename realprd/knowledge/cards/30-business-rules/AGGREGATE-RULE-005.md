---
schema_version: 1
id: AGGREGATE-RULE-005
type: business-rule
title: config-and-rules · 2. 硬编码计算规则（改需发…
domain: aggregate
tags:
- '2.'
- 硬编码计算规则
- 改需发版
- aggregate
- config-and-rules:2. 硬编码计算规则（改需发版）
summary: 2. 硬编码计算规则（改需发版） 2.1 推档位计算版本库（calculateVersion 版本分发） 「算什么/怎么算」由 calculateVersion 决定，每个版本是独立计算函数。 卡种↔版本不硬编码绑定 ，走哪个版本由
  DUCC 场景配置 + 试金石实验决定。四类归并： 计算策略 代表版本 核心行为 返…
confidence: tentative
source_refs:
- knowledge/core/_aggregate/config-and-rules.md#2. 硬编码计算规则（改需发版）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: config-and-rules:2. 硬编码计算规则（改需发版）
  legacy_type: section
  legacy_path: core/_aggregate/config-and-rules.md
  legacy_line: 74
  legacy_end_line: 135
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 2. 硬编码计算规则（改需发版）
  conclusion: 2. 硬编码计算规则（改需发版） 2.1 推档位计算版本库（calculateVersion 版本分发） 「算什么/怎么算」由 calculateVersion 决定，每个版本是独立计算函数。 卡种↔版本不硬编码绑定
    ，走哪个版本由 DUCC 场景配置 + 试金石实验决定。四类归并： 计算策略 代表版本 核心行为 返…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# config-and-rules · 2. 硬编码计算规则（改需发…

## 定义
2. 硬编码计算规则（改需发版） 2.1 推档位计算版本库（calculateVersion 版本分发） 「算什么/怎么算」由 calculateVersion 决定，每个版本是独立计算函数。 卡种↔版本不硬编码绑定 ，走哪个版本由 DUCC 场景配置 + 试金石实验决定。四类归并： 计算策略 代表版本 核心行为 返…

## 结构
#### 2. 硬编码计算规则（改需发版）

##### 2.1 推档位计算版本库（calculateVersion 版本分发）

> 「算什么/怎么算」由 `calculateVersion` 决定，每个版本是独立计算函数。**卡种↔版本不硬编码绑定**，走哪个版本由 DUCC 场景配置 + 试金石实验决定。四类归并：

| 计算策略 | 代表版本 | 核心行为 | 返回档数 |
|---------|---------|---------|---------|
| 固定档（取最接近） | V1/V2/V5/V8/V14/V15 | 过滤无赠金档，选"本金+赠金 ≥ 计算金额 且 充值额最小"一档 | 1 |
| 固定档（返回全部/筛选） | V0/V3/V4/V9/V25 | V0 原样全返；V3 多重过滤返回多档；V4 仅留有赠金档；V25 保留正赠金或 type=3 算法档，保持原顺序/金额，算法档赠金 null/0/负数也保留 | 多 |
| 贴边档（algorithm 计算） | V12/V16/V101/V102 | 取贴边策略档，按比例实时算赠金，贴合待支付额 | 1 |
| 算法外调（实时 RPC） | 1024 | 调外部算法服务返回定档 | 算法定 |

**特殊版本**：
- **月卡专用（V10/V13）**：仅返回支持代我充（`supportCreditRecharge=true`）的档；互斥卡有余额返回空；V13 全不覆盖时返回最大档
- **V25（2026-12 新增）**：静态表注册 25；保留 `totalGiftAmount>0` 或 `rechargePriceType=3` 的档，不改金额或顺序，V4 不变
- **V26 月卡升档（2026-12 新增）**：活动须支持月卡；候选须支持代我充、赠金>0、过实名且本赠金覆盖计算金额，空候选返回空而非 V13 最大档。另从全部有赠金且支持代我充档按 `gift/(recharge+gift)`（scale=4 HALF_EVEN）compareTo 去重升序取第二小，唯一比例取唯一值、同比例取最小本金。第二小不在候选集直接回退候选集最小本金且跳过守门；在候选集时本金 >= 本金阈值或比例 > 比例阈值任一命中才回退，不二次守门 [core:recommendation.md §关键计算细节]
- **可再享楼层（V17）**：不校验赠金/实名，按"待支付-余额"找大于该值的最小档，越界返回最大/最小档
- **最大折扣力度（V18，2026-07 新增）**：只从有赠金档选，逐档算「折扣力度 = 本金 ÷（本金+赠金），**scale=10 HALF_UP**」取力度最大档；力度并列取充值本金最低档；不校验实名、不做金额贴合

> 完整版本表和计算细节 → [core:recommendation.md §档位计算方法 + §关键计算细节]

##### 2.2 选卡 PK 规则（购物卡覆盖场景，代码固化优先级链）

- **余额 > 待支付时**（coverCards）：品类PK（图书1087>家装1086>健康1085>超市1081）→ 力度PK（赠金/本金比，scale=8 HALF_UP，纯赠金=99999999，见§2.3）→ 最早临期赠金PK → 余额PK → 品牌卡优先 → cardId 最小
- **余额 ≤ 待支付时**：品类PK →（待支付<120元：过滤余额>3元的纯赠金卡优先、赠金最大取胜；≥120元：直接余额PK）→ 品牌卡优先 → cardId 最小

> [core:recommendation.md §可再享楼层选卡规则]

##### 2.3 金额/余额组成规则

| 规则 | 公式 | 溯源 |
|------|------|------|
| 总余额 | 余额 = 本金余额 + 赠金余额 | [core:shop-display.md §9] [core:my-cards.md §10.2] |
| 本金余额组成 | 本金余额**直接取本金余额字段**；canRefundAmount(可退)/canNotRefundAmount(不可退) **各自独立取值，非"本金=可退+不可退"加总**（旧库曾误记为加总，以 core 为准） | [core:shop-display.md §9 principalBalance] |
| 膨胀金分→元 | `divide(100, 2, HALF_DOWN)`；balance = payAmount + freeAmount，subBalance = freeAmount | [core:my-cards.md §5.3] |
| 核销折扣金额 | 折扣 = 所选月卡 subAssetTotalDiscountAmount 求和 × 100 | [core:settlement.md §4.5] |

**力度比/折扣力度精度矩阵（PRD 高频引用，各场景 scale 不同，勿混用）**：

| 场景 | 公式 | 精度/取整 | 并列打破 | 溯源 |
|------|------|----------|---------|------|
| PDP 可再享楼层选卡力度PK（覆盖场景） | 力度 = 赠金 ÷ 本金（纯赠金=99999999） | **scale=8 HALF_UP** | 最早临期赠金→余额→品牌卡→cardId 最小 | [core:recommendation.md §可再享楼层] |
| 最大折扣力度档位版本 V18 | 折扣力度 = 本金 ÷（本金+赠金） | **scale=10 HALF_UP** | 力度并列取充值本金最低档 | [core:recommendation.md §V18] |
| 商详卡权益楼层 CardRight 每类卡PK | 力度比 =（赠金+本次活动赠金）÷（本金+本次充值本金） | 取 max | 力度相同取 actId 更大 | [core:recommendation.md §商详卡权益楼层] |
| vendor 按商家查充值推荐选优 pickBest | 力度比 = 赠金 ÷ 充值额 | **保留 4 位四舍五入** | 力度相同取活动ID字典序最大 | [core:shop-display.md §17.3] |
| vendor 档位折扣率（展示用，写档位 extMap.discountRate） | 折扣率 = 充值额 ÷（充值额+赠金） | **保留 2 位向下取整** | 档位按充值额升序 | [core:shop-display.md §17.3] |
| 贴边档位赠金取整 | rechargeAmount=round(计算金额)、totalGiftAmount=round(计算金额×rewardRate÷100) | `round=setScale(0, HALF_UP)`（取整到元） | — | [core:recommendation.md §关键计算细节] |

##### 2.4 状态机门禁与幂等（防重复/防越权推进）

| 机制 | 逻辑 | 溯源 |
|------|------|------|
| 充值操作双重门控（checkOptAvailable） | ①活动类型静态配置含该操作 ②当前状态 `nextOptSet` 含该操作。既裁剪流程也防重复执行（操作级幂等） | [core:recharge.md §7] |
| **提单档位校验（checkRechargeInfo，落库前 DUCC 门控）** | **双开关都开才校验**：`submitCheckRechargeInfoSwitch`（默认 **false**）+ extMap 带功能标 `FUNCTION_MARK_CHECK_RECHARGE_INFO_ON_SUBMIT`；否则直接放过。校验时反查激励/礼品卡档位，按 activityId 匹配活动，比对本金/赠金/信用充服务费/赠品明细（stepId\|amount\|type 三元组 multiset 比较）；任一不匹配→出参 subCode=**4001** 直接 FAIL。月卡/余额转赠跳过整段，自定义档位(rechargePriceType=2)跳过金额比对 | [core:recharge.md §4.1] |
| 充值请求幂等键 | uuid（拼接调用方 appName）+ request_idempotent 表 | [core:recharge.md §12] |
| 认款业务级幂等（checkRepeat） | 查进行中单，恰好 1 条则返回其 claimFundId 不重复建单 | [core:claim-fund.md §2.3] |
| 认款审批幂等 | flowResult 已审批 → 直接 SUCCESS | [core:claim-fund.md §12] |
| 灰度单卡回滚幂等与协议 | grayTag=1 时订单回滚仍 rfType=301/rfId=301_订单号，但 giftCardAmount 固定 1（协议值，非真实回滚本金）；仅复制 authPin 不复制 authCode，内部红包 DTO uuid 不等于已传给下游 | [core:settlement.md §5.1, §6.2] |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/_aggregate/config-and-rules.md#2. 硬编码计算规则（改需发版）` |
