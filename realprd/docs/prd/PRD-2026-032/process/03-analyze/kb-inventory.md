# PRD-2026-032 知识库查询盘点

> 数据源：scan_transcript --json 的 knowledge_accesses / path_hit_evidence（提及下限，非全部真 Read）。S1 期间 subagent 自报读取清单约定未接入 card- 家族 → 机制标注部分还原、部分实据（S2 的 draft v2/review-log 自带 [读取清单]）。

| 要回答什么问题 | 先查哪个入口/规则 | 怎么找到（机制+证据） | 文件/证据全名 | 查到什么 | 对方案影响 | 缺口 |
|---|---|---|---|---|---|---|
| 现状选档到底按什么选 | extract 流程知识接地 Layer 3a | 流程必读：card-knowledge-loader 注入双层知识（S1-L40 skill 调用后按其指引 Read） | knowledge/core/meal-card.md + knowledge/core/recommendation.md | 现状=金额最小档，V10/V13 月卡专用族 | 消除 BRD「最低折扣档位」口径冲突，锁 Q1 命门 | 无 |
| 「倒数第二折扣力度」是不是已有能力 | 判断卡层优先 | 顺指针：loader 注入判断卡列表 → Read（S1-L71） | knowledge/judgment-cards/recommendation-recharge-tiers.md | 现状能力清单无此逻辑；赠金按比例=有、固定档选取=有 | CH-1 真新增定性 | 无 |
| 超级月卡代我充走哪套选档版本 | Core 层交叉 | 流程必读 + grep（S1-L92 找 CommonRechargeInfoServiceImpl 知识条目） | knowledge/core/_aggregate/config-and-rules.md | 月卡专用 V10/V13 族，非 V1 | 纠正了 AI 初判 V1 的错误 | 无 |
| 全 20 版本有没有「取倒数第二」 | Core 全版本扫描 | 闸门2 深查（card-reality-gap-checker，S1-L224） | knowledge/core/recommendation.md §四类计算策略 | 零命中；V18=本金/(本+赠) 取最大 | 真新增实锤 + V18 勿照搬警示 | 无 |
| V18 陷阱（重复值时选不同档） | Core + extract §五对抗自检 | 关键词检索：S1-L92 grep discount/Comparator | knowledge/core/recommendation.md §V18:1774-1826 | 力度口径与 PM 口径在重复值时分岔 | 钉进待产研讨论第 1 条（防研发踩坑） | 无 |
| 六触点枚举 | Core 层 | 流程必读（loader 指引） | knowledge/core/meal-card.md §8 | 门详/购物车/购物车到手价/商详到手价/到手价/结算即买即用 | F2 生效范围 + 显式不变声明 | 无 |
| 守门（本金≥1000 回退）是不是已有机制 | 判断卡 + Core 全版本 grep（S2 深查铁律） | 关键词检索：S2 grep "1000\|大额\|封顶\|上限\|守门"（raw-scan-notes 记录） | knowledge/judgment-cards/recommendation-recharge-tiers.md + knowledge/core/recommendation.md | 零命中；rechargeAmountThreshold=实名贴边档压制（不同机制） | 守门真新增定性，且排除「误判已有能力」 | 无 |
| 月卡次数分配/多单元是否相关 | 判断卡 | 顺指针（loader 注入列表 → Read S1-L70） | knowledge/judgment-cards/monthly-card-multi-unit.md | 次数分配现状逻辑 | 排除声明「不改次数分配」 | 无 |

## 健康度小结

- **零命中转兜底：0 次**——8 组核心查询全部命中且被采纳（知识库对本次需求覆盖完整）。
- **判断卡层两次定性关键**（现状口径复用 / 守门真新增）都靠它，且都先于下钻 Core 完成——分层生效。
- **冗余比 0.91**（同文件反复提及）：core/recommendation.md 34 次、spines 33 次——主要为多轮引用与 @reasoning 溯源复读，属合理交叉引用，非检索过量（显式检索 31 次去重 30，重复查询仅 1 种×2）。
- **检索步数**：meal-card.md 第 2 步、判断卡第 4-5 步、product-facts 第 6 步首命中——loader 前置注入使关键知识 2-6 步内到位，效率高。
- **建议入库**（终版上线后 /harvest）：超级月卡代我充「赠金占比第二小+大额守门」选档规则 → 判断卡 recommendation-recharge-tiers 增补条目。
