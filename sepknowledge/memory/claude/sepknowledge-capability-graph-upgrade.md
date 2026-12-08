---
name: sepknowledge-capability-graph-upgrade
description: "能力全景关联图(capability-graph)升级——两段式指针+八闸校验+三端档案,PRD顺能力线定位改动面"
metadata: 
  node_type: memory
  type: project
  originSessionId: f04bb237-a9b8-4439-83eb-8beb8100aec1
---

sepknowledge 正在做"能力全景关联升级":把知识库从"前端一块、后端一块"升级为**每条能力一条贯通线**(串 man配置→shop设置→C端使用→接口→后端),让 PRD 生成器顺线定位"改哪端/哪页/哪接口/哪段后端/新增还是复用/有何风险"。

**Why:** PM 要 PRD 生成器能顺能力线准确定位跨端改动面,而非人工在前后端知识间来回翻找。

**设计(已定型):** `docs/superpowers/specs/2026-07-15-capability-line-linking-design.md`——薄链接+join图,不物化内容只物化结构索引(奥卡姆)。三层唯一真相源:capability-map.md(能力归属)/cross-calls.md(后端调用图)/frontend-context(前端页面),新增 `capability-graph.yaml` 只存指针。

**核心决策——两段式指针(2026-07-15 四视角对抗+真实限购需求实战定型):**
- 格式 = `<文件> <锚段> →<定位符段>`。锚段=目标文件里**逐字存在**的 `##`/`###` 标题(grep可验);定位符段=该标题章节内**逐字出现**的业务语言关键词(如『扣限购次数』『限制校验』)。
- **禁裸类名/方法名做锚**(违反"PRD不含类名"原则,且方法改名即静默断链)。code-context 粒度只到模块级(`### exchangeorderlimit`)/流程级(`### 兑换提交流程`),写动作/校验点靠"流程标题+步骤关键词"组合表达,不新建方法级锚。
- 缺锚**诚实标** `⚠️[待补/待建]`,绝不编假锚(样板原有4条假锚如`submit saga 8步`/`ExchangeWareStandardServiceImpl`已全修真)。
- **校验脚本** `domains/finance/knowledge/architecture/scripts/validate-capability-graph.py`:八闸(锚段存在/定位符存在/类名lint/arch覆盖/跨层链路/待补诚实/前端档案/索引一致)。铺开前必跑,样板 exchange-submit 已0 error过闸。

**How to apply:** 铺 graph 节点或改指针时,严格执行 capability-graph.yaml 文件头 `★指针规则`,铺完立即跑 validate 脚本。改 code-context/前端档案的标题后要重跑校验防断链(拟接入 sync-core)。

**进度(2026-07-16):** **Phase A/B/C/D 全部完成** ✅。A:schema v0.3+两段式指针+八闸脚本+三端39页档案。B:铺满33条节点(commit 33ac944,status:full,0 hard error),6 agent 并行+主 agent grep 复核+reviewer 对抗抽检。C(commit c748350):接入 PRD 流程3处轻量接线,优雅降级——knowledge-loader 加载 indexes+disambiguation / extract S4 加"能力贯通线命中"(判复用vs新增+消歧) / draft 加 Step5.6"能力贯通线拼装"(顺指针拼三端影响面喂 prd-writer)。D(commit 18aa1ed):sync-core Step7 加断链防腐(跑 validate 脚本,hard error 订正至0才算同步完成)。新会话读 `docs/superpowers/specs/2026-07-16-capability-upgrade-HANDOFF.md`。

**铺节点踩过的坑(后续必避):** ①定位符段禁用 `行:XXX` 跨文件引用别的文件行名(脚本把所有`行:X`当本文件定位符grep致假锚误判)②`『』`只能包目标文件逐字存在的词,不能包自己的注解③引markdown表述做定位符要含反引号/星号原文或选无格式短词④agent易写错code-context模块名(如"数据统计模块"实为"### 其他模块"),锚必grep验。

**reviewer 抽检发现的真gap(待core修):** jd-sep侧两套黑名单(积分风控黑名单 blacklist-manage / 购物返积分黑名单 consume-give-blacklist,shop真实页都落jd-sep web-soa)**未进capability-map ## 四 黑名单行**(jd-sep列=—)。已在blacklist节点backend诚实标⚠️[待补]。补法:codegraph在jd-sep仓核实是本地引擎还是透传sep-score后补入core。

**接入点(供改 PRD 流程时定位):** knowledge-loader Architecture keywords 表"能力贯通线"行 + Process 第9步 / extract-pipeline S4 第3子项 / draft-pipeline Step5.6 + 降级表 / sync-core Step7 第3子项。全部优雅降级(未命中/文件缺→跳过不阻塞)。

关联:[[sepknowledge-project]] · [[feedback-core-update-from-code]](代码唯一来源) · [[sepknowledge-frontend-capability-linking]](总纲)。
