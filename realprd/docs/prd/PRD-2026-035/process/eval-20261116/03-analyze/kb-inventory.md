# 知识检索与方案落点

## K1 品类卡按什么顺序选

- 经业务裁决采用。商详「可再享」提供四类品类卡的优先顺序。E 卡位置及入选门槛由本期材料单独确定。
- 日志 [5903fab2-2b2b-4e70-b908-b12988d2a67b](<../01-collect/recovery-20261120/5903fab2-2b2b-4e70-b908-b12988d2a67b.jsonl>)，调用第 2373 行，返回第 2374 行。
- 查询命令 `cd /Users/cuizhaoming1/Documents/trae_projects/realprd grep -rn "力度\|赠送比\|赠金比\|活动ID最大\|活动id最大\|选优" knowledge/ 2>/dev/null | head -20 echo "--- 宪法条目 ---" ls knowledge/ 2>/dev/null grep -rln "多卡\|选卡" knowledge/ 2>/dev/null | head`。
- 当时返回的原文

  > knowledge/core/recommendation.md:134:2. **存在余额 > 待支付金额的购物卡时**（coverCards）：品类PK（图书1087>家装1086>健康1085>超市1081）→ 力度PK（赠金/本金比，scale=8 HALF_UP，纯赠金=99999999）→ 最早临期赠金PK → 余额PK → 品牌卡优先 → cardId 最小

- [交付稿](<../../../deliver/final.md>) 第 104 行。

## K2 余额包含哪些钱

- 口径一致。余额完整数值与本金、赠金分项保留。原输入也提供余额语义，无法仅据文案确定该次读取是唯一来源。
- 日志 [5903fab2-2b2b-4e70-b908-b12988d2a67b](<../01-collect/recovery-20261120/5903fab2-2b2b-4e70-b908-b12988d2a67b.jsonl>)，调用第 981 行，返回第 982 行。
- 查询命令 `cd /Users/cuizhaoming1/Documents/trae_projects/realprd && sed -n '10,20p' knowledge/domain/card-platform-constitution.md; echo "=== 宪法7 ==="; grep -n "本金+赠金\|分类明细" knowledge/domain/card-platform-constitution.md | head -5; echo "=== 风控 ==="; grep -n "promotionRisk\|风控" knowledge/core/shop-display.md | head -5`。
- 当时返回的原文

  > 25:7. **余额=本金+赠金** — 对外返回的余额是本金+全部赠金的合计，分类明细作为附加字段返回。[来源:PM确认 PRD-2026-001 Round1]

- [交付稿](<../../../deliver/final.md>) 第 48 行。

## K3 店铺赠金力度怎么比

- 参考后改造。知识给出赠金与充值额之比。现状拿首个有赠金档，终稿按全部有效有赠金档求最大值，不能把整条终稿规则归为现状复用。
- 日志 [5903fab2-2b2b-4e70-b908-b12988d2a67b](<../01-collect/recovery-20261120/5903fab2-2b2b-4e70-b908-b12988d2a67b.jsonl>)，调用第 2379 行，返回第 2380 行。
- 按路径直接读正文，读取参数 `{'offset': 440, 'limit': 70}`。
- 当时返回的原文

  > 458	3. 算力度比 = 赠金 ÷ 充值额（保留 4 位，四舍五入）

- [交付稿](<../../../deliver/final.md>) 第 151 行。

## K4 能否沿用店铺推荐的入会过滤

- 查到后排除。现状的推荐模式做入会过滤，本期业务裁决明确不加。
- 日志 [5903fab2-2b2b-4e70-b908-b12988d2a67b](<../01-collect/recovery-20261120/5903fab2-2b2b-4e70-b908-b12988d2a67b.jsonl>)，调用第 2379 行，返回第 2380 行。
- 按路径直接读正文，读取参数 `{'offset': 440, 'limit': 70}`。
- 当时返回的原文

  > 452	主流程：查卡品牌（推荐模式下做**入会过滤**：卡的入会信息 subMemberInfo 非空才保留）→ 查充值活动 `queryGiftCardRechargeInfoV2` → **风控抹赠金**（见 §17.4）→ DTO 转 VO（回填 vendorId/卡名/开卡信息到 extMap）。

- [交付稿](<../../../deliver/final.md>) 第 327 行。

## K5 风控服务不可用时是否展示充赠

- 查到后反向改造。现状异常时放行，终稿要求风控不通过或不可用均不展示。研发需改造并确认影响面。
- 日志 [5903fab2-2b2b-4e70-b908-b12988d2a67b](<../01-collect/recovery-20261120/5903fab2-2b2b-4e70-b908-b12988d2a67b.jsonl>)，调用第 2379 行，返回第 2380 行。
- 按路径直接读正文，读取参数 `{'offset': 440, 'limit': 70}`。
- 当时返回的原文

  > 489	> 🔧 待产研讨论（语义变更，研发已标"待 PRD 签字"）：**风控 RPC 异常时的兜底语义变了**。老逻辑：风控 RPC 异常会冒泡导致整个查询返回系统异常（查询整体不可用）。新逻辑：helper 内 catch（Throwable），异常时**不抹除、返回原始活动+赠金**（语义=风控不可用≠风控失败，向"业务连续"倾斜）。风控返回 null 时同样保守不抹。此改动使"风控失败"从"查询报错"变为"放行赠金"，需产品确认是否可接受。2026-11 同步确认该 fail-open 方向未回退（catch Throwable 返回 null 时不抹除语义保持）。[core:代码分析 RechargeRiskHelper.java checkAndEraseGift/107-117]

- [交付稿](<../../../deliver/final.md>) 第 294 行。

## K6 大批量查询会不会返回不全

- 成为待核约束。现状有单页截断风险。终稿列出批量规模和性能待核，未把历史的单页容量当本期承诺。
- 日志 [5903fab2-2b2b-4e70-b908-b12988d2a67b](<../01-collect/recovery-20261120/5903fab2-2b2b-4e70-b908-b12988d2a67b.jsonl>)，调用第 2379 行，返回第 2380 行。
- 按路径直接读正文，读取参数 `{'offset': 440, 'limit': 70}`。
- 当时返回的原文

  > 441	1. **查卡品牌**：调礼品卡 `queryStorageManageMidListByVendor(vendorIdList, bizType)` 拿到每个商家下的卡品牌列表，按 vendorId 分组，汇总去重所有卡的 memberId。无卡返回空成功。底层 `IPromotionService.queryStorageManageMidList(QueryStorageCmd{venderIdList, businessType, pageNo=1, pageSize=200(QUERY_STORAGE_MID_PAGE_SIZE), queryCardBrand=true})`，**只取第 1 页、无翻页循环**——单次 vendor 数或品牌数 >200 时结果被静默截断（PRD 边界风险）。[core:代码分析 MyGiftCardServiceRpcImpl.java queryStorageManageMidListByVendor/1050]

- [交付稿](<../../../deliver/final.md>) 第 333 行。
