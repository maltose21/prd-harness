# 五个过程追加点 — PRD-2026-040-order-receiver-pin-masking

> 边界:全是过程刻画,只写"发生了什么"(问没问/谁发起/走没走确认/查了几次/绕了几步),**严禁任何指向"PRD 内容本应如何"的表述**(带不带对错字眼都算越界)。数据来自 `scan_transcript.py --json` 的 autonomy_overview/decision_statements/query_redundancy/key_knowledge_steps/round_topics。

## 1. AI 自决清单(只列不判对错)
`decision_statements` 里 `decision_scope=content_scope` 的,按语义把多轮复述并成一条后列:
| AI 拍的板(大意) | 拍时走没走确认(asked_nearby) | 证据行号 |
|---|---|---|
| 待填写 | 未确认/附近有确认 | 待填写 |

## 2. 越权代拍候选(自决子集,需按决策性质确认)
`autonomy_overview.over_reach_candidates`(content_scope 且没走确认)。逐条判"是否本该只有人能定"(纯运营/主观意图、代码无客观依据→只有人能定=越权;AI 有明确依据→可自决)。**判性质从 transcript,不许翻业务代码**:
| 没走确认就落的口径(大意) | 该决策性质(主观意图/有依据) | 是否算越权 | 证据行号 |
|---|---|---|---|
| 待填写 | 待填写 | 是/否/待确认 | 待填写 |

## 3. 查询冗余/过多(只判啰不啰嗦)
`query_redundancy`:总命中/去重/冗余比、被反复提及的文件、被重复触发的检索。
- 冗余比:待填写
- 反复提及 top:待填写
- 重复检索:待填写

## 4. 关键知识检索步数(检索效率)
`key_knowledge_steps`:每文件 steps_to_first_hit / hit_count / mention_count。关键知识=被反复围绕(mention高)或被决策引用的那条,从过程识别不判重要性:
| 知识文件 | 第几步首命中 | 显式次数 | 提及次数 | 为何算关键(被反复查/被引用) |
|---|---|---|---|---|
| 待填写 | 待填写 | 待填写 | 待填写 | 待填写 |

## 5. 分轮主题(每轮聊了什么)
`round_topics`:按真人消息切轮,每轮过程事件数 + 一句主题(据本轮内容填,不猜):
| 轮 | 谁开头 | 提问/决策/查库/纠错数 | 本轮 skill | 主题一句话 |
|---|---|---|---|---|
| 待填写 | 待填写 | 待填写 | 待填写 | 待填写 |

## 待确认/风险
- 无
