# PRD 质量评估卡片

- 域: jdbean
- 域包版本: 2026-09-15
- 域包状态: valid（有效）
- golden PRD 数量: 4
- 降级标签: 三层完整
- 可比性: same_domain_same_version_only（仅同域同版本可比）；仅允许同域同版本比较
- 算分策略: 允许同域、同版本或兼容版本内比较
- 综合分: 72.4
- 等级: B
- 基础等级: B
- 降档规则: 无
- 公式版本: references/_fallback/scoring-rubric.md@2026-09-10, references/_fallback/impact-radius-standard.md@2026-09-10, references/_fallback/quality-check-matrix.md@2026-09-10, references/_fallback/complexity-rules.md@2026-09-10, score.py:p1-p22-deterministic
- 语义影响分布: critical（致命） 1个/25.0%；major（重要） 1个/25.0%；normal（一般） 1个/25.0%；minor（轻微） 1个/25.0%
- 改进优先级: critical（致命）

## 分层结果
- input（输入层）: 100.0 (evaluable（可评）)
- decision（决策层）: 90.0 (evaluable（可评）)
- result（结果层）: 38.5 (evaluable（可评）)

## 跨层降档信号
- result: [red（严重）/critical（致命）] 终版删除风险与异常章节,资损兜底口径仅剩一句 (ISSUE-001)
- result: [yellow（一般）/normal（一般）] 核心判定用文字/ASCII描述,无正式流程图 (ISSUE-002)
- result: [green（提醒）/minor（轻微）] §6数据表定价币种行说明与术语轻微错位 (ISSUE-003)
- result: [yellow（一般）/major（重要）] 实返按结算/支付币种口径两处用词不一,待收敛 (ISSUE-004)

## 算分明细
- input（输入层）: coverage_raw=100.0；coverage_score=100.0；effectiveness_raw=100.0；effectiveness_score=100.0；average_rounds=1.0；efficiency_score=100.0
- decision（决策层）: mode=collaborative；proposal_quality_score=80.0；pm_adoption_score=100.0
- result（结果层）: base_score=100；total_deduct=61.5

## 结果层扣分
- ISSUE-001: 部分缺失 / critical（致命） / 扣 30.0 分（基础 10.0 × 权重 3.0）
- ISSUE-002: 部分缺失 / normal（一般） / 扣 10.0 分（基础 10.0 × 权重 1.0）
- ISSUE-003: 表述问题 / minor（轻微） / 扣 1.5 分（基础 3.0 × 权重 0.5）
- ISSUE-004: 部分缺失 / major（重要） / 扣 20.0 分（基础 10.0 × 权重 2.0）

## 评估项激活
- 需求类型: decision
- 必检项: 范围准确、无遗漏、字段定义清晰、流程图、三流/风控、决策逻辑、过度设计、知识接地（没编造事实）、术语统一、来源标注、按模板输出、没出现研发内容、预返实返口径一致、幂等键必检、资损保守默认
- 可选项: 无

## 纠偏成本
- 纠正次数: 2；方向性纠正: 0；致命问题: 1；成本等级: high

## 问题清单
- [red（严重）] 终版删除风险与异常章节,资损兜底口径仅剩一句: 决策型涉及京豆/积分发放(资损),jdbean域包 quality-check-matrix 要求资损保守默认必检。终版删除风险异常整节,只在数据表留取空保守屏蔽一句,误发/误屏蔽两类资损方向缺显式兜底。注:此为PM交付版主动精简取舍,域包因命中'资损'关键词自动上抬为critical,可能偏重。 （归因: writer_behavior（写作过程问题））
  - 证据: docs/prd/PRD-2026-009-multicurrency-rebate-shield/PRD.md §6数据表+缺失§8风险 — 币种=CNY视为人民币;其余币种及取空均视为非人民币→屏蔽
- [yellow（一般）] 核心判定用文字/ASCII描述,无正式流程图: jdbean域包对决策型要求流程图必检。终版判断树与预返实返链路为文字/ASCII表达,逻辑清晰但非正式流程图。 （归因: writer_behavior（写作过程问题））
  - 证据: docs/prd/PRD-2026-009-multicurrency-rebate-shield/PRD.md §4.1判断树 — 开始(返豆试算/订单完成计算)├─解析展示币种
- [green（提醒）] §6数据表定价币种行说明与术语轻微错位: 定价币种行说明填成实返订单锁定币种,与SKU定价币种概念轻微错位,读者需回上文对齐。不影响判定逻辑。 （归因: writer_behavior（写作过程问题））
  - 证据: docs/prd/PRD-2026-009-multicurrency-rebate-shield/PRD.md §6数据表 — 定价币种\|实返:订单锁定币种(提单时写入订单,不实时调取)
- [yellow（一般）] 实返按结算/支付币种口径两处用词不一,待收敛: §3场景B写结算币种、§4.1判断树写订单支付币种,两处用词不完全一致;源码返豆侧无币种字段,属开放问题。终版已体现待确认意识。注:域包因命中'结算币种'关键词上抬为major。 （归因: input_gap（输入缺口））
  - 证据: docs/prd/PRD-2026-009-multicurrency-rebate-shield/PRD.md §3.1场景B vs §4.1判断树 — 场景B实返屏蔽:订单结算币种非人民币/实返取订单支付币种

## 未知项
- 输入层/决策层评估基于事后追认的过程记录: 过程记录2026-09-15事后补记,非生成当时实时落盘,违反不从正文反推原则;decision-record顶部已声明；绕过: 输入/决策层分数标低可信;下次应生成当时实时产出过程记录

## 反作弊与下一步
- 反作弊标记: raw_layer_scores_ignored（已忽略 judge 直接给分）
