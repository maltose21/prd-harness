# 交付版白话与编号修订｜2026-10-29

最新状态：027按用户明确范围更新为v1.2，只保留所有通下请求必传字段及全量切换；028保持v1.1不变。均待评审，不重试独立审核，不视为sepknowledge完整流程完成。

## v1.2 范围修订（本轮最新）

- 用户明确：027不要关联028或通下结果异常。所有调通下的请求必传，包含自营、POP ERP、0元单、指定价格订单，支持所有业务组，无过滤，全量切换。
- 已删除028引用、通下异常处置、历史重下单、退分与其他无关条目；只保留字段、覆盖场景、配送生效验收、必要联调和全量切换方式。
- 未将既有链路分流当字段生效过滤；新老通下链路都必传。只修改027及其Word，不修改028或部署生产环境。
- v1.1的范围/异常及SHA记录以下作为历史保留，不能当当前v1.2正文。修订前临时备份在`/tmp/zero-prd-fullscope.zCqxln/`。
- v1.2已验证全部指定场景/业务组/新老链路/全量切换文字齐全，027无028引用、超时/退分/重下单等无关内容；章节连续，Word与正文一致，ZIP/XML有效，正文脚本返回0。已打开首页缩略图，四章完整可见；未核Microsoft Word原生全分页。
- 028 MD/Word哈希与本轮开始时一致，未重建或修改。neat-freak只同步本轮交付及历史/当前状态；未改知识库、业务代码、模型/权限或启动新的独立审核，既有feedback已通过Zero记忆工具更新。
- v1.2 Markdown SHA256：`90588c58666fdf24b86c86b06999823d4d35ccf131e0ddebf0601b73ecd8cf45`。
- v1.2 Word SHA256：`a4bdb11f56daf841139633b62f25a7b571b953f81b0fbdc4484bd126db958335`。

## v1.1 白话与编号修订（历史）

## 用户反馈与修改

- 用户指出027的简单字段传参被写复杂，边界/异常难懂，章节从1、2跳到4、6，并质疑多SKU验收。
- 027将核心改动直接写成：调用通下时，在本次兑换SKU的库存入参中传canLocateQqdSite=false；具体传法及读取生效仍由联调核定。
- 删除多SKU说明和验收；边界改成“哪些不改”，异常只区分“明确未成单”与“结果未知”，保留历史不自动重新下单及真正配送生效验收。未把未核全的伊藤影响写成已证明无影响。
- 027/028章节均改为1、2、3、4。028除编号、版本及日期外，业务正文逐字未变。
- 027由1358降为737字符；同步两份命名Word，沿用原字体、列表、表格及页脚样式。

## 单SKU核验范围

没有重新fetch。读取本机两仓origin/release，引用基线为jd-sep `8f5e15b7e2dab9bc4415dcdb99acedb6f9728940`、fin-point-mall `d0e737787f8c1833053946e21ae08db188eb62f2`。

- 老：`jd-sep-service/src/main/java/com/jd/sep/service/third/impl/JdPaasSubmitOrderServiceImpl.java:273-276,427-461`，仅构造一个购物项及一个SKU，源码注明“一单一品”。数量来自兑换单的quantity。
- 新：`fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/right/gateway/impl/JdPassSubmitOrderGatewayImpl.java:265-267,425-456`，同样只构造一个购物项及一个SKU，数量单独传入。
- 结论仅限本次涉及的两条通下SKU提单构造：同一SKU可多件，不是不同SKU合并提单。不泛化为积分商城所有业务永远不涉及多SKU。

## 实际检查与neat-freak

- 两份顶层章节均为1、2、3、4；027无多SKU条目。
- 两份Word ZIP/XML结构有效，正文逐项与Markdown一致；正文脚本各返回0。脚本检查不等于独立审核通过。
- 已打开Quick Look首页缩略图：027核心内容及四章均可见，无截断；028首页正文及表格可见。未验证Microsoft Word全分页。
- 枚举本轮交付文件，核对根CLAUDE.md与AGENTS.md均190行且一致；只更新交付产物及过程说明，未改业务代码、知识库、技能、根规则或模型/权限。用户的白话、范围和连续编号反馈通过Zero记忆工具更新既有feedback，未重复新增记忆。
- 修订前两份MD/Word临时备份：`/tmp/zero-prd-revision.todAIH/`。2026-10-28重试记录及旧SHA保留为当日历史证据，不覆盖。

v1.1校验时SHA256（历史）：
- 027 Markdown：`69a45afe55dbdf1dc30661f7861bf24e8b04648437248bd0b6acaf72464cfeed`。
- 027 Word：`a36ae4863469aef91d00bab09aa31af57270badda24e0c8199ddaf894655e5df`。
- 028 Markdown：`3c8ccf24968d29990fc86a3a57e07b7bfce57fcb521742cb36d4d35a6a081267`。
- 028 Word：`2b0c43fbf9b1436b5545103261164c0d77e8bbd7d2b2fbaf93258b9e527ddaa1`。
