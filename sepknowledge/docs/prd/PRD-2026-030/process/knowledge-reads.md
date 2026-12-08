# 知识实际读取台账（续行补齐）

日期：2026-10-28。前序已读全局/框架/模块/架构材料及范围继承[原文读取清单](knowledge-read-manifest.md)与[原文快照哈希清单](knowledge-snapshot-manifest.json)，不重复倾倒。同一范围复用此前已完成读取，不算本次新增阅读。

下表只记本轮实际Read，未读不打勾。路径均相对于sepknowledge项目根。

| 文件 | 实际范围 | 命中需求 | 层/新鲜度 | 取证或适用限制 |
| --- | --- | --- | --- | --- |
| domains/finance/knowledge/architecture/code-context/index.md | 全文1–220 | 架构、兑换路由、多后端积分 | 代码摘要/TTL到期 | 只作指针，不把本次读取当release验证 |
| domains/finance/knowledge/architecture/code-context/jd-sep.md | 全文1–223 | 老兑换及部署单元 | 代码摘要/TTL到期 | 老仓基线8f5e15…8940；完整深查未闭合 |
| domains/finance/knowledge/architecture/code-context/fin-point-mall.md | 全文1–269 | 新兑换、查询、取消、库存限购 | 代码摘要/TTL到期 | 新仓基线d0e737…62f2；新退款报告和GE-08/09/10提供局部补证 |
| domains/finance/knowledge/architecture/code-context/jifen-soa.md | 全文1–173 | 门面、退款与多积分路由 | 代码摘要/TTL到期 | 部分退分契约尚未实时核验，不按摘要判无能力 |
| domains/finance/knowledge/architecture/code-context/jingbean-core.md | 全文1–110 | 京豆账本/退款/统一支付 | 代码摘要/TTL到期 | 与门面摘要中的新老链路表述不完全闭合，远端契约待核验 |
| domains/finance/knowledge/architecture/code-context/jpos.work.md | 全文1–193 | 用户京豆与业务预算池区别 | 代码摘要/TTL到期 | 预算池不是用户余额；本需求不展开预算池改造 |
| domains/finance/knowledge/architecture/cross-calls.md | 全文1–265 | 入口、多后端、ERP消息 | 代码摘要/TTL到期 | 精确依实际链路补证；现金退款全局摘要已与老代码冲突 |
| domains/finance/knowledge/architecture/capability-graph.yaml | 72–182、490–523、728–772 | 兑换提交/查询/取消/限购、退款、库存节点 | 能力图/TTL到期 | 继承已读索引/消歧941–1252；refund节点的老现金概括不能作全局事实 |
| domains/finance/knowledge/thinking-factors.md | 182–227 | LIM1–6、STK1–10 | 方法框架 | 命中库存/限购；不将理想示例数值当产品既定要求 |
| domains/finance/knowledge/thinking-factors.md | 250–267 | INT1–5、伊藤自查 | 方法框架 | 外部提单/消息/积分后端需按实际契约校验 |
| common/knowledge/thinking-factors-generic.md | 171–194、232–256 | E1–7/幂等、DISP1–11 | 方法框架 | 沿用现有排序/分页，不擅自新增页面 |
| domains/finance/knowledge/product-scope.md | 全文1–28，复读 | 再核职责 | 产品层/待确认或AI推断部分 | 复读原因：建立职责清单；用当前需求和已验证代码约束推断 |

截至2026-10-28尚未补齐：积分扣减节点完整展开、相关判断卡按需闭环、各远端契约实时证据。当日尚未进入写作阶段，不能记为已执行Writer–Reviewer。

## 2026-10-29 OCS与当前稿补充

新增实际读取、指定release基线、版本、源码范围和网络失败完整记录见[OCS取证附件第7节](gap-evidence-ocs-v1.md#7-本次实际读取清单)。此前同版本同范围复用，不重复算新增读取。

已补读bean-deduction-rule代码上下文、OCS关联请求/调用及费项/资产分摊原文，及业务语言、来源规范、PRD标准、writer-step和纯后端对照表。OCS官方JoySpace正文因NETWORK_ERROR未取得，不能记为已读。独立Writer调用429未产稿；主流程V0.2修订不等于正式Writer–Reviewer完成。
