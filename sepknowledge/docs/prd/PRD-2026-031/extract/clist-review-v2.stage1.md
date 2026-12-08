## 阶段1 独立判定表

靶子：extract/v2.md；SHA256=88b19fe59abb657defa70369bcaf69d06ecde6e243a1338443d4e810089b9604。独立读了两仓工作副本字段/查询转换、codegraph状态与符号，前端工作副本成功回跳片段；未运行跨仓Git，不声明亲自核验release。

| 需求点 | 我判类型 | 独立gap档 | 我判边界 | 代拍判断 | 越界/破边界 |
|---|---|---|---|---|---|
| R1 兑换成功回跳PLUS | 决策类（地址选择）+字段来源核验；rules；不是消费写/完整状态机 | 配置/展示（字段级C端回跳改造）；既有详情有三字段，提单返回不全三字段，暂无新增模型/服务必要证据 | 只在既有成功回跳环节选择传入地址、保留原参数、追加同笔字段；不提前替代收银，未传returnUrl维持原分支；不改扣分/库存/发券/PLUS内部展示 | 未传新入参保持原分支可按最小改动自决；时间URL格式不能从Date或显示格式自行定为秒/毫秒，属研发联调 | 未发现越界；不应把空字段约束扩成异常页/重试/退款 |

独立证据：jd-sep ExchangeOrderDto.java:14/30/84定义三字段；OutSepServiceImpl.java:272-285/308-313以本次exchangeId+业务类型+用户查询并可能返回null；ApiHandlerUtilService.java:72-77使exchangeTime=created；fin-point-mall ExchangeOrderQueryApiImpl.java:450-452/500-501保持oldExchangeId/内部ID、created与业务订单号；两仓提单结果全文仅直接有exchangeId、没有后两字段；前端ErpSettlement.js:975-1013区分零元成功回跳与非零元收银、1180-1187按本次ID查业务订单号、1191-1215固定PLUS链接/旧分支。两codegraph status显示索引up to date，不据此推断等于release或线上。

A级适用性：M4限成功回跳/不提前付费成功；M1/M2本期入参→既有成功环节→回跳；M6单一指定地址，无多候选比较或并列，核指定地址优先和未传分支；M16复用既有同笔详情，不把字段存在说成returnUrl已经实现。E/字段可空仅核交易结果真实性。LIM/STK/CN/INT外部写回调不因结算背景强套。
