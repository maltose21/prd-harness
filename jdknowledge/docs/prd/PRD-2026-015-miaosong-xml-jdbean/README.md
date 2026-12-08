# 自营秒送 XML 架构升级：京豆 PRD

本目录只覆盖京豆的订单结构识别、返豆流水 O2O 销品取数、计费 B2C 供品取数。不改返豆业务规则，不包含卡中台或其他系统的完整需求。

## 最终交付

- [京豆最终 PRD](deliver/final.md)：65行、4章、3张表；先按规则选商品，再取该记录的字段，独立关联信息另列。
- [最新表达与核验](process/readability-2026-11-02.md)：17条claim、来源与渲染检查；实际服务及计费映射仍待对接。
- [初次字段补全核验（历史）](process/xml-field-audit.md)。
- [此前40行修订（历史）](process/revision-2026-10-30.md)。
- [首版验证（历史）](deliver/final-validation.md)：36行版本的检查记录，不代表最新计数。
- [阶段1原始材料回查](draft/review-stage1.md)、[阶段2与复验记录](draft/review-log.md)：主对话Writer–Reviewer角色分工，不fork，不是独立子会话盲审。

独立子任务审核因服务异常未完成，[历史阻塞记录](draft/review-blocker.md)保留，不计为通过。按技能主对话角色分工完成审查后形成final.md。

## 工作材料与历史版本

- [最新带来源工作稿 v4](draft/v4.md)、[v4编写理由](draft/v4.reasoning.md)、[字段版阶段1审查](draft/review-v4-stage1.md)；[独立初版](draft/v1.md)、[v2](draft/v2.md)、[v3](draft/v3.md)保留。
- [历史阅读草稿](deliver/review-draft.md)、[当时主流程检查](deliver/validation.md)：不是最新最终状态。
- [需求提取](extract/v1.md)：需求、改动定档、三方问题与范围过滤。
- [最小方案说明](design/v1.md)：新旧分流及销售/供品身份分离，工程承载仍待核。
- [知识与源码核验](process/grounding.md)。
- [执行记录](process/log.md)、[neat-freak 对账](process/neat-freak.md)。

## 原始材料

- [主 PRD](https://joyspace.jd.com/pages/XeCiGX3HK0nxkhaT9xEy)，[本地快照](source/main-prd.md)。
- [新版 XML 示例](https://joyspace.jd.com/pages/pNOWlKu0shJuc8Faa1sF)，[本地快照](source/new-xml-example.md)。
- [结构升级示例](https://joyspace.jd.com/pages/ifeRBu6mI01dLCtfoYmv)，[本地快照](source/xml-upgrade-example.md)。

研发仍需核实实际订单服务中标识/销供映射的承载，以及自营秒送实际计费入口与供品字段。文档产出不等于生产实现、技术方案审批或PM采纳；不记录人工accept/complete，不自动发布JoySpace或写入知识库。
