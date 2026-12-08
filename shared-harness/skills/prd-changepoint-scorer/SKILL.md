---
name: prd-changepoint-scorer
description: 对照原始需求、初稿、终稿及可核原文，评估PRD改造点的正确性、遗漏和演进，输出有来源的覆盖账、判定和版本化参考分。用于只评改造点或方案正确性；综合生成质量评估由prd-eval编排。支持缺初稿/缺权限时如实降级，不生成PRD，不以文本留存率判方案质量。
metadata:
  version: "2.1.0"
---

# PRD 改造点核验与评分

先从原始需求正推要回答什么，再把初稿和终稿逐条对上；不能只把终稿自己写出的内容当作应有全集。评分只量化本次判定，在明确的政策/权重下复算，不代表真实工时、费用或未来效果。

## 输入与环境

优先用户指定范围及现有采集清单，核对来源、版本和真实路径。没有prd-collector时可直接核对原始需求/BRD、初终稿和必要的实现证据，不把另一个skill当必需后台服务。目录、阶段名和客户端不预设。

对现状能力的断言优先用适用版本的实现/原始材料；本期目标设计用原需求和决策，不把代码现状当未来方案唯一真理。review-log、过程报告及旧分析是检索线索，必须回其原始来源核实。看不到定义页或原稿就标needs_human，不能把未读当无要求或无能力。

原稿的“知道但交付没表达”与“当时判断错”分开；不能从用户后来纠正了什么，反推AI此前没查过、没理解。方法见[核验与演进](references/judging-guide.md)。

## 1. 先建立原需求覆盖账

按[正向提取](references/extraction-guide.md)逐条列出原始需求的独立业务要求、约束、边界和阻塞项，再与终稿及改造点映射。功能需求、验收条件和非功能章节都可能包含实质要求，不能仅因标题把它丢掉；相同业务规则只计一个单元。

requirement_coverage使用schema=prd-changepoint-scorer/coverage/v1，包括scope=complete/partial、原需求全集定位inventory_evidence_refs及逐条requirements：

```json
{
  "id": "REQ1",
  "text": "一条从原始需求提取的可核要求",
  "source_evidence_refs": ["E-REQ1"],
  "state": "covered",
  "changepoint_ids": ["CP1", "CP1-R1"],
  "result_evidence_refs": ["E-FINAL1"],
  "rationale": "原要求如何对应到终版判定"
}
```

state为covered（已对照终稿，映射到correct/wrong/redundant判定，不保证内容正确）、missed、needs_human或not_applicable。漏/待核须映射到相同状态的真实改造点，不可写空映射蒙混；not_applicable给原要求和不适用理由，不赚分。所有big/rule都应被覆盖账引用。partial给具体gaps并保留needs_human占位。缺覆盖账、零漏零待核只说明尚未发现，不能写成完整性通过。

## 2. 判终版状态与演进

status与evolution是两个维度：

| status | 本次含义 |
|---|---|
| correct | 终版该独立断言正确；不代表初版一次完成，也不替子规则背书 |
| wrong | 终版断言与适用原始证据冲突 |
| missed | 原要求应覆盖而终版未覆盖；区分ai/input_gap归因 |
| redundant | 有证据证明不该出现的额外内容；不能只因终版删了就判多余 |
| needs_human | 证据、权限或业务决定不足，列具体待核事项 |

每个correct组件要核演进：once_right=初版已完整正确；incomplete_later=方向/核心规则正确，但必需细节后补才完整；fixed_later=初/中稿确有错误判断或错误规则，后来改正；pm_added=原输入没有的后置新增；unknown=无法核实。不能把“被追问/后来加字段”直接等同fixed_later，也不能把缺必需细节都写成once_right。

无独立初稿走final_only；可评终版状态，但初版贡献净分为不可算。查不到初稿时不能用终稿或用户后来的反馈补造初版事实。

## 3. 原文证据与支持复核

顶层sources保存明确本地快照的id/path/SHA256/编码，evidence保存id/source_id、明确行范围或JSON Pointer和原文quote。每条判定保留人话evidence，并给evidence_refs。来源或其证据明细标 role 为 requirements、initial、intermediate 或 final。原需求全集和逐条来源须有 requirements，覆盖结果须有 final。once_right 用 initial 对照 final，incomplete_later 和 fixed_later 用 initial 或 intermediate 对照 final。历史会话如引用同一文件中的不同版本，在证据明细标角色并给独立定位。

逐条核对“原文究竟是否支持这个断言”，再记support_review={verdict:supported,rationale,binding}。binding用随包evidence_guard.review_binding(item,data)对已补完字段的条目和所引证据生成；改断言、归因或证据后要重新核对，不能机械刷新摘要冒充复审。引用真实存在但推论不成立时保留待核，不扣分或给无证据正向收益。

脚本只核原文引用、哈希、定位和复核声明绑定，不判语义蕴含；关键词出现在原文中不等于原文支持整条断言。

## 4. 本地算分与交付

```bash
python3 "<本技能目录>/scripts/score.py" "<本次目录>/changepoints.json" --require-coverage --require-evidence
```

脚本生成scored.json及changepoint-score.md；新报告要求两道严格参数。输入/来源变更、证据或覆盖不成立时拒绝，不覆盖旧结果。输出记录原输入SHA、权重摘要、覆盖/证据收据和政策；不是“终稿100分就无遗漏”的证明。

默认normalized-v2：每big固定预算，父判断和细规则共享，细规则也有正确收益；修正费按预算比率、同因组去重，不随细规则数量无限累加。incomplete_later的修正比率显著低于fixed_later。未知演进或终版待核使净分null，不能当0。完整公式见[计分政策](references/judging-guide.md#版本化计分政策)。

历史复算显式加--policy legacy-v1，只复现旧账，不套新档位或与normalized-v2横比；不得把旧scored.json当新政策结果。模型只判定与给证据，分由脚本算。权重是可调启发式，没有科学工时基准，报告必须写政策和局限。

repair_group用于关联同一修正原因；父子同因不重复收费，组内全部成员包括实扣0成员仍保留。prd-eval另外审查过程扣分与这些成员是否同因，不凭相似标题自动mapped_to。仅做本项不自动发布、写知识库或修改PRD。
