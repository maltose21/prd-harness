# Extract 清单审核报告 — Round 1

## Verdict: 清单通过（无严重 findings）

> 独立取证说明：本轮受限流影响，代码核验采用「已读代码内容交叉核 + 关键点独立复读」混合方式——encryptUserPin 过滤器、BaseOrder/MixedOrder 列表列、详情小眼睛机制、ProduceStatusEnum、checkDownloadLimit/exportFile 均已独立 Read/git-show 复验；其余依据 gap-evidence-v1.md 的 file:line 交叉核。

### 阶段1 独立判定表（看主流程依据前落盘，不得回改）

| 需求点 | 我判类型 | 我独立查后判的gap档 | 我判边界该怎么圈 | 我核代拍依据成不成立 | 有无越界/破边界 |
|--------|---------|-------------------|----------------|-------------------|---------------|
| R1 订单管理 tab 列表隐藏 pin | 展示聚合类 | 配置/展示 | 只改列表「用户ID」列展示，不动接口/搜索 | 成立（现状已脱敏，需求「隐藏」=不展示） | 无 |
| R2 兑换优惠价订单 tab 列表隐藏 pin | 展示聚合类 | 配置/展示 | 同 R1 | 成立 | 无 |
| R3 兑换优惠价订单详情加小眼睛看真实 pin | 展示聚合类 | 配置/展示 | 复用现有 datasec 明文切换，不改接口契约 | 成立（现状联系方式/地址已有同机制） | 无 |
| R4 订单管理 tab 导出仅限兑换中 | 展示聚合类+策略变更 overlay | 配置/展示 | 导出查询条件加 status=兑换中 限制 | 成立（兑换中=status=1 已核） | 无 |

### 阶段2 对照表（读主流程依据后填）

| 需求点 | 主流程判/我判 | 主流程写的依据 vs 我核的 | 主流程漏判此点? | 分歧? | 以谁为准+处置 |
|--------|-------------|----------------------|---------------|-------|-------------|
| R1 | 配置/展示 / 配置/展示 | GE-1-1 encryptUserPin=`****`+后2位；我复读 filters/index.js:4 确认一致 | 否 | 无 | 一致 |
| R2 | 配置/展示 / 配置/展示 | 同 R1；MixedOrder:188 确认一致 | 否 | 无 | 一致 |
| R3 | 配置/展示 / 配置/展示 | GE-1-2/1-3 详情 pin 无小眼睛、联系方式/地址有 datasec 小眼睛；我复读 orderDetail:81/346-402/569-577 确认一致 | 否 | 无 | 一致 |
| R4 | 配置/展示 / 配置/展示 | GE-1-4/1-5 checkDownloadLimit 不校验状态、兑换中=status=1；我复读确认一致 | 否 | 无 | 一致 |

### 阶段3 上游材料闭环表（读原始输入材料+answers.md 后填；D2 完整性专用）

| 上游诉求（来源：材料/answers 行） | 清单对应需求点 | 落点? | 处置 |
|--------------------------------|--------------|-------|------|
| 订单管理 tab 隐藏收件人 pin | R1 | 是 | — |
| 兑换优惠价订单 tab 隐藏收件人 pin | R2 | 是 | — |
| 兑换优惠价订单详情加小眼睛看真实 pin | R3 | 是 | — |
| 订单管理 tab 导出仅限兑换中订单 | R4 | 是 | — |

### Findings（按严重度排序，严重在前）

| ID | 维度 | 严重度 | 需求点/位置 | Finding | KB/代码来源 |
|----|------|--------|-----------|---------|-----------|
| F1 | D0.5 | 提醒 | R3 | pin 是否在 datasec 网关脱敏范围内未在 jd-sep 应用代码确认（datasec 是网关层，应用代码无该字样），清单已作为 [研发] 非阻塞项列出，闭环合理 | datasec-harden-plain 仅出现在 fed.shop-brand/src/api/index.js:217 |
| F2 | D2 | 一般 | R1/R2 代拍 D2 | 列表隐藏 userPin 列后，搜索表单仍保留「用户ID」输入框，搜出的列表看不到 pin，交互一致性存疑；清单已代拍并留「不对就改」，建议 PM 关注 | BaseOrder:62 搜索框 vs :306 列表列 |
| F3 | D2 | 提醒 | R4 代拍 D4 | 需求只提「订单管理 tab 导出」，但两个 tab 导出都含收货人敏感信息，不对称可能是需求遗漏；清单按最小改动代拍「仅改订单管理 tab」，建议 PM 确认 | MixedOrder:490 downloadDetailFile 同样导出收货人信息 |

### Summary
- 需求点数：清单 4 / 我核出应有 4（差 0 = 无漏需求点）
- D0 需求成立性：四问一致 4 / 判错 0；现状断言缺入口穷举 0 / 判据缺覆盖面 0（本需求无分类判据）
- D1 判定档：Match 4 / Mismatch 0 / 漏现成能力 0
- D2 遗漏：漏需求点 0 / 未落判定 0 / 🔴因子缺 0（展示聚合类 A 级 M10/DISP/M12 已在提取覆盖，无🔴硬缺）
- D3 反作弊未堵：0（无带达标指标的需求点）
- D4 取舍未标：0（需求点间无冲突、无资损）
- D5 越界/破边界：0（不涉退款/物流/积分扣减/库存）
- 阶段2 分歧：主流程漏判 0 / 判定档分歧 0
- 阶段3 上游闭环：上游诉求 4 / 清单有落点 4 / 漏需求点 0
- Verdict: 清单通过（L1）
- 回修项（严重）：0 项

### [读取清单]
- `~/jd-repos/fed.shop-brand/src/filters/index.js:4`（encryptUserPin=`****`+后2位）
- `~/jd-repos/fed.shop-brand/src/views/sepExchangeManage/components/BaseOrder/index.vue:62/306-308`（搜索框+列表 userPin 列）
- `~/jd-repos/fed.shop-brand/src/views/sepExchangeManage/components/MixedOrder/index.vue:36/188-190`（同上）
- `~/jd-repos/fed.shop-brand/src/views/sepDiscountedPrice/orderDetail/index.vue:81/346-402/569-577`（详情 pin 脱敏无小眼睛；联系方式/地址有 datasec 小眼睛）
- `~/jd-repos/fed.shop-brand/src/api/index.js:217`（datasec-harden-plain header）
- `~/jd-repos/jd-sep` origin/release `jd-sep-domain/.../ProduceStatusEnum.java:16`（兑换中=status=1）
- `~/jd-repos/jd-sep` origin/release `jd-sep-web-shop/.../DownloadExchangeListServiceImpl.java:299-325`（checkDownloadLimit 不校验状态）
- 关键判断依据：4 个需求点均为「前端展示改动 + 导出查询条件收紧」，无数据模型/接口契约新改，gap 三档全部「配置/展示」成立，不触发 /design；架构归属 shop 端正确。
