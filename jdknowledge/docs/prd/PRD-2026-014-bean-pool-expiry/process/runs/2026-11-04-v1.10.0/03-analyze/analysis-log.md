# 分析与八项对账

执行1.10.0新版：转换、扫描、版本链、互动校验、初终稿compare及aggregate、process_score均已实际运行。
完整首稿和终稿已复读；55个新单元中54个非逐字单元逐项重判，5个changed二次对照全文并写difference，没有沿用旧ID判定。

| 指标 | 来源 | 结果及边界 |
|---|---|---|
| 耗时 | scan.summary.time_cost | 活跃估算0.57小时、2块，日历跨度1.30小时；稀疏投影片段 |
| token | token_usage_availability、metric_record_coverage | unavailable；唯一助手记录没有usage，四类及子助手均不可得 |
| 对话 | dialogue-summary | 2，排除首条；另有归档弹窗选择不造回合 |
| 纠错 | dialogue-summary | 1，交付意图纠偏，不是业务规则被打回 |
| 澄清 | dialogue-summary | 聊天0，不等于没有范围澄清 |
| 其他 | dialogue-summary | 1，普通豆首稿前主动补充 |
| 文本采纳 | 新adoption-summary | 1/55=1.8%，排除3条；唯一逐字命中为标题 |
| 语义采纳 | 新adoption-summary | (1+31)/55=58.2%，changed5、dropped18；含模型判断 |

新版仍采用units-2026-10-24，55/17单元、体量比30.9%，并未自动修复11个纯圆括号来源指针。
18个dropped为11个纯来源指针和7个审计/结构单元；不是18条独立需求丢失。
5个changed中的4个为同一非天/自定义待核验命题的不同出现位置，另1个为异常限定的显式承接缩写；不是5轮PM纠错。

过程账实际产出扣分6：5个env_failure原价30、类封顶6；必问记录1，不折分。单技能不填mapped_to，不使用旧综合+94。
覆盖字段与转换警告已读：message_records=4/time=4、assistant=1/usage=0。observed只针对安全投影，不代表原生会话全覆盖。
新报告移除由空工具序列推定“手写执行”及“改版未留痕”的表述，只写归档事实和待确认缺口。

新版报告仅复盘过程，不重新核验业务代码或判PRD对错；没有人工成本基线、用户手改或明确接受，真实提效和用户接受率不可算。
