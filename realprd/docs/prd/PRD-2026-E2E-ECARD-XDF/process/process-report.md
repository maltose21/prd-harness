# PRD 生成过程复盘 · E卡即买即用下单返-卡中台

复盘对象:2026-12-03 会话(21519e75…jsonl L1~1588 段)中「E卡即买即用交叉其他卡权益(下单返)-卡中台」PRD 的生成过程;产物链 extract/v1 → draft/v1(167行) → draft/v2(79行) → 最终 HTML。

## 一句话总结

一次生成 3.55 小时活跃、29 次互动(纠偏 11/澄清 0/其他 18),初稿文本采纳率 2.4%、语义采纳率 38.7%;11 次纠偏几乎全部指向同一件事——**AI 没划清卡中台的系统边界,盲信主 PRD 把结算中台的活写进来、把透传/复用当新增**,最后收敛到「卡中台唯一真改 = 展示查询多查一次激励」。

## 先讲人话

这次需求其实极小(卡中台只动展示查询一处),但返工极多。核心是四件事反复错:①把「预占」当卡中台动作写进去,实际是结算中台做;②把结算的并行预占/回滚/快照整段塞进卡中台 PRD;③明细页类型标签、落地页路由、查卡接口入参这些「红包中台透传/线上复用」的东西写成卡中台新增;④该查代码能答的(查卡接口入参有没有)却反问用户。前两条根因是同一个——**主 PRD 不是绝对权威,AI 明知道和代码对不上还照抄,没质疑没问**。后两条根因是**没先查线上现状、没穷尽代码自查**。另外初稿用 mermaid 自绘流程图冒充主 PRD 原型图,用户明确要原图。

## 一、提效事实(八项客观指标)

| 顺序 | 指标 | 数值 | 说明 |
|---|---|---|---|
| ① | 耗时 | **3.55 小时**(6 个活跃块;日历跨度 96.45 小时括注——跨 12-03→12-07 四天,含长间隔等待) | 段扫描 L1~1588 |
| ② | token 消耗 | 未缓存输入 16,178,772 / 缓存读 27,292,544 / 输出 179,771 | 缓存读占输入处理量约 62.8% |
| ③ | 对话次数 | **29** | 已过分桶校验 |
| ④ | 纠错次数 | **11** | 系统边界/透传/该查不问/图冒充等 |
| ⑤ | 澄清次数 | **0** | 本次无「AI 合理问、用户填空白」型澄清 |
| ⑥ | 其他对话次数 | **18** | 放行、拍板、环境操作、图片媒体、系统注入 |
| ⑦ | 文本终版/初版采纳率 | **2.4%**(3/124) | 分母=初稿有效内容单元 124 |
| ⑧ | 语义采纳率 | **38.7%**(48/124) | 逐字+语义保留;dropped 57 个主要是越界的「预占」整节 + mermaid 图 |

## 输入完整度

最终用到但初始输入没给的:

1. **「降低赠金」口径**——主 PRD 只说「命中下单返决定是否降低赠金金额」,未给降多少。靠 AskUserQuestion 问出「礼品卡底层两套比例带标记,命中选低比例」。
2. **下单返查询失败降级**——原文标「待卡中台与激励确认」,靠问出「视为未命中,返回原赠金」。
3. **「即买即用预占」归属**——主 PRD 原文写「卡中台预占即买即用」,但实际是结算中台做。这是**主 PRD 原文错误**,不是 AI 能查到的缺口,而是 AI 该质疑没质疑。

## 互动决策路径

三桶+总数:

| 桶 | 次数 | 轮次(行号) |
|---|---|---|
| 纠偏 | 11 | L709 交付链接、L771 流程图、L1134 啰嗦+边界、L1239/L1251 乱、L1375/L1386 预占归属、L1411 透传、L1459 该查不问、L1512 调用方向、L1558 表达不清 |
| 澄清 | 0 | — |
| 其他 | 18 | 放行、拍板、环境操作、图片媒体、系统注入 |
| **总** | **29** | |

逐轮纠偏链(按 issue 归并):①deliverable-link(L709):交付本地路径不是可点链接;②prototype-source(L771):mermaid 图冒充主 PRD 原型;③system-boundary-overreach(L1134→L1239→L1251→L1375→L1386,五轮):越界写结算 + 盲信主 PRD 把预占当卡中台;④real-vs-passthrough(L1411):透传/复用当新增;⑤ask-what-code-answers(L1459):代码能答却反问;⑥expression-unclear(L1512→L1558):调用方向没说清 + 漏写即买即用不改。

## 提问后方案落点

AskUserQuestion 两子问全部实质影响方案:「降低赠金口径」锁定两套比例选一的机制,「失败降级」锁定视为未命中返回原赠金。这两个是真正的知识缺口,问得对。缺的是「预占归谁」这一问——但这不是该问的,是代码能查的,AI 查了却没用(见建议 1)。

## 纠错/补充盘点

| 轮 | 指正 | 初稿错在哪 | 根因档位 | 修正落点 |
|---|---|---|---|---|
| L709 | 打不开,给可点链接 | 交付本地文件路径 | ③无约定(交付形态) | 起本地 server + 最终发布 JoySpace |
| L771 | 要主 PRD 交互,不要流程图 | mermaid 自绘流程图 | ③无约定(图来源) | 换主 PRD 真实原型图 |
| L1134 | 太啰嗦,哪些是卡中台做的 | 越界写结算并行预占/回滚/快照 | ②代码已查但未关联边界 | 删结算编排,收敛到卡中台 |
| L1386 | 主 PRD 就一定对吗,预算是结算中台做 | 盲信主 PRD 把预占当卡中台 | ①输入(代码)有答案没接住 | 删预占,归结算中台 |
| L1411 | 明细页/路由/查卡入参为什么写,和线上比 | 把透传/复用写成新增 | ②代码能查没查到底 | 改定性:透传/复用/补字段 |
| L1459 | 为什么要问我 | 该查代码却反问用户 | ②代码能查没查 | 自查代码,mv/卡种线上已有 |
| L1558 | 选中刷新不懂,即买即用不改 | 表述不清+漏写即买即用不改 | ③无约定(表达粒度) | 补即买即用不改,讲清调用方向 |

## 真实生成流程

1. joyclaw 读主 PRD 卡中台章节 → 2. card-extract-pipeline 抽 7 条需求 → 3. 查 knowledge/core + 源码(E卡不预占/查档位调谁) → 4. 渲染 draft/v1(167行,越界含预占+结算编排) → 5. 用户纠啰嗦+边界 → draft/v2(79行) → 6. 用户纠预占归属 → 删预占 → 7. 用户纠透传/复用 → 收敛到「唯一真改展示查询」→ 8. 取主 PRD 原型图(dong 读图) → 9. 渲染 HTML → 10. 发布 JoySpace。

skill 调用:joyclaw、card-extract-pipeline、card-knowledge-loader、card-prd-writer 各 1 次(读 SKILL 后执行);无子任务。理想 vs 实际偏差:首轮查代码已知 E卡不预占,却没把「主 PRD 写的预占」判为输入错误,少问一句「这跟代码矛盾,是不是主 PRD 写错了」可省 L1134~L1386 共 6 轮纠错。

## 知识库查询

| 疑问 | 入口 | 检索/读取 | 定位 | 查到什么 | 影响 | 缺口 |
|---|---|---|---|---|---|---|
| E卡即买即用现状 | knowledge/core/recharge.md + 源码 | RechargeActivityTypeEnum | ECARD_NORMAL_RECHARGE actCode=null、操作集合空 | 不预占、查档位走礼品卡促销不碰激励 | 支持「即买即用不改、预算是结算中台做」 | 查到但没据此质疑主 PRD 原文 |
| E卡查档位调谁 | 源码 QueryGiftCardPromotionInfoStrategy | grep queryGiftCardPromotionInfo | 只调礼品卡、不调激励 | 展示查询多查一次激励是真改 | R1 落点 | — |
| 明细页赠金流水字段 | 源码 HongBaoConvertUtil | grep sendType | 只读 sendType 判月卡代我充 | 购物返/充值返/活动赠卡类型字段不存在 | 支持「明细页是红包中台透传」 | — |
| 查卡接口入参现状 | 源码 RechargeInfoQueryParam | grep memberId/subType | memberId(mid)、subType(卡种)现成 | mid/卡种线上已有,只补场景标识+中文名 | 支持「补字段非新增」 | — |
| 落地页 URL 拼接 | 源码 QueryVirtualCardRechargeInfoService | grep fillRechargeUrl | 已按 subType 拼落地页 | 落地页路由是复用 | 支持「复用+加卡种」 | — |

## 耗时消耗明细

活跃 3.55h ÷ 6 块;日历跨度 96.45h(12-03 生成,跨四天含长间隔等待)。token 见八项表②;缓存读占输入处理量约 62.8%。输出 18 万。无子助手。

## hooks/memory 效果

本段 hooks 观测到 PreToolUse/PostToolUse(Read/Bash/Write/Edit/Skill/AskUserQuestion)、UserPromptSubmit、SessionStart 等;无阻断级 hook 命中。memory 无结构化命中记录(本次未触发「多系统需求先划边界」类既有记忆)。

## 数据可得性

| 项 | 状态 | 说明 |
|---|---|---|
| transcript | ✅ | 21519e75…jsonl 在盘(1777 行,冻结 L1~1588) |
| token | ✅ observed | 见八项表② |
| 时间戳 | ✅ | 首末时间戳齐全 |
| 产物版本链 | ✅ | extract/v1 → draft/v1 → draft/v2 → HTML(rework_trace 识别 3 版 md) |
| 分桶校验 | ✅ | 总29=纠偏11+澄清0+其他18 |

## 下次怎么少走弯路

1. **多系统需求,先逐条核对「每条改动归哪个系统」,再核对「真改 vs 透传 vs 复用」**(对应 L1134~L1411 共 8 轮纠错):主 PRD 涉及多系统时,不许照抄其「新增/修改」表述,先把每条改动对到代码现状判「本系统改/别系统改/透传/复用」。触发条件=BRD 主 PRD 含多系统职责表时。验收:下次同类 PRD 一次划清边界,不再把结算的预占写进卡中台、不再把透传当新增。
2. **代码查到与主 PRD 矛盾时,优先质疑输入,不照抄**(对应 L1386):已知代码事实与需求原文冲突,先把冲突摆出来问一句「是不是主 PRD 写错了」,不硬写。触发条件=代码现状与需求原文矛盾。验收:矛盾点当场暴露,无后续「主 PRD 就一定对吗」式纠错。
3. **代码能查证的事实(入参是否已有、是否预占)先查代码,不反问用户**(对应 L1459):涉及「新增字段/入参/能力」且代码可查时,先 grep 再决定问不问。验收:AI 自查代码,不再出现「为什么要问我」。
4. **交付原图而非自绘图**(对应 L771):需求明确「要 XX 里的图/交互」时,先取原图,不拿 mermaid/自绘图顶替。验收:原型图来自原文,无「我要的不是流程图」纠错。

## 过程扣分

共扣 60(wrong_decision ×4 递增计价 5/10/15/20、should_not_ask ×1=5、ai_expression_corrected ×1=3、env_failure ×1=2),依据见 process-score.md。无 KB 缺口(预占归属是主 PRD 原文错误,不是知识库缺)。

## 数据来源

- transcript:/Users/cuizhaoming1/.claude/projects/-Users-cuizhaoming1-Documents-trae-projects-realprd/21519e75-cf9c-4bd1-9b1c-f18c005137f4.jsonl(L1~1588,全会话 1777 行)
- 产物:extract/v1.md、draft/v1.md、draft/v2.md、最终 HTML(/private/tmp/realprd-ecard/xdf-prd.html)
- 脚本:capture_transcripts.py、rework_trace.py、dialogue_check.py、adoption_rate.py(--aggregate)、process_score.py
- 阶段记录:01-collect/{source-manifest,scan,source-inventory,artifact-inventory}.json/md、02-clean/{rework-trace,dialogue-buckets,dialogue-summary}.json、03-analyze/{adoption-units,adoption-judgements,adoption-summary,analysis-log}.json/md、process-{judgements,score}.json/md
