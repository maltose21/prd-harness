---
name: realprd-langgraph-engine-status
description: "RealPRD 路B(LangGraph真装重写)现状:writer/gate分离8节点+checkpointer/interrupt原生续跑中断+分级finding门禁+Repair精修+status审计台账;控制流mock四场景已坐实,8节点版真agent端到端未跑"
metadata: 
  node_type: memory
  type: project
  originSessionId: 346192e6-1bb9-4f76-8d83-a7513d9ab5a7
  modified: 2026-08-28T10:24:22.902Z
---

RealPRD 正在做"路 B":把插件从"手动敲11个命令的 markdown"重写成 LangGraph 程序(engine/ 目录)。编排层换成图,知识库/skill/hook 内核不动。

**现状(2026-08-28,writer/gate 分离重构后)**:8 节点结果导向图。形态 `START → extract_writer → extract_gate → design_writer → design_gate → draft_writer → draft_gate → deliver_writer → deliver_gate → END`。
- **writer 节点**:spawn `claude -p` 调 card- skill 产 artifact(`_spawn_claude`)。
- **gate 节点**:优先 spawn Codex(`codex exec`)独立评审"产物是否足以推进下一阶段"——结果导向,不审过程合规;本机无 codex 退回 Claude gate prompt(`_spawn_codex_or_fallback`)。回收分级 findings(严重/一般/提醒+L0/L1/L2)+framework_signals。gate 没过→回同 phase writer 定向修复(带 findings),≤3 轮(attempts)熔断 blocked。
- **extract 特殊**:gate 就是"阻塞问题清零",没清零→`interrupt()` 暂停等 PM;拆 writer/gate 避开"interrupt resume 从头重跑重活"的坑。
- 文件:state.py(PRDState/Gate/Finding/FrameworkSignal/attempts)、nodes.py(writer_node/gate_node+8包装)、graph_real.py(图+4个route_after_*_gate)、run.py(入口)、status.py(台账)、graph.py(空壳基线别删)、test_state.py(地基单测)、test_flow.py(控制流mock)。

**控制流已坐实(2026-08-28,mock 冒烟测试 `engine/test_flow.py`)**:同时 patch 两个 spawn 点(`_spawn_claude`+`_spawn_codex_or_fallback`),零成本真跑图,四场景全过:①全pass到底(8节点走完,can_advance+done)②design gate挂1轮后过(design各跑2次,attempts=2,继续到deliver)③连挂3轮熔断blocked不静默推进④extract阻塞interrupt→resume走完。**上一版 HANDOFF 说的"最紧急控制流 bug"是旧测试自己 mock 错函数**(只 mock `_spawn_claude`没 mock gate 用的`_spawn_codex_or_fallback`→gate 真 spawn 子进程失败→except→blocked),不是引擎 bug。设计权衡(非bug):extract interrupt→resume 后 extract_writer 重跑1次(LangGraph interrupt 固有行为),重跑读 answers.md 吸收 PM 回答,语义正确。

**历史需求端到端验证(2026-08-25,PRD-2026-018V 沙箱,重构前的4节点版真跑)**:历史需求 PRD-2026-018(订单列表页推卡)原始 BRD 三方对比(引擎 vs 历史人工 vs PM精修交付版=joyspace y2pyH6DQtTeZAD1GXbFT)。extract 8追问4核心硬伤全命中+多挖2边界;续跑不重跑上游;design/draft 力度口径/tie-break 与精修版一致。**证明引擎产出对得上人工水平。⚠️但这是重构前4节点版;writer/gate 8节点版真agent端到端还没跑过(mock已证控制流,真spawn未验)。**

**draft 双层 loop 真bug(已修,commit 61653cd)**:draft/design skill 内部自带 Writer-Reviewer loop,与引擎门禁重跑构成双层。agent 常在产物已落盘但没走完内部loop时被 timeout 杀→当失败重跑→白烧。修法:writer_node timeout 抛 TimeoutExpired 后用 `_latest_artifact` 查产物,已落盘→信任放行,没落盘→真失败;draft/design/deliver timeout 4800s、extract 2400s。**这类bug只有真跑重节点才暴露,mock发现不了。**

**关键成本事实**:每节点 spawn 一个 max-effort agent 20-40分钟,一个完整 PRD 3-4小时/几十美元。慢和贵是 skill 本身重不是 LangGraph。控制流验证全走 mock,别为验逻辑烧钱spawn真agent。

**Why**:PM 选路B(要"目标导向入口+看得见的门禁/进度")。曾拿别人《Graph Engineer 方法论》(JoySpace,CCS PRD 复盘)当参照,据它补了分级finding/Repair/审计台账。Retrospective复盘环未做(该文档自身也标未完全解决,不硬凑)。

**How to apply**:动 engine/ 前先看 docs/langgraph-migration-plan.md 和 engine/HANDOFF.md。剩余:**8节点版全链路真跑(PM有真BRD时按README三条命令跑)**、Retrospective复盘环、依赖版本pin。测试用临时venv `/tmp/realprd-engine-venv`(仓外,依赖不入仓)。改控制流后跑 `cd engine && /tmp/realprd-engine-venv/bin/python test_flow.py` 回归。相关:[[project_requirement_analysis_engine_corrected_direction]](分析逻辑方向,与本条编排架构不同)。

**graph engineering 调研结论(2026-08-28,五路一手+两路对抗,存 docs/research/01-07)**:调研 Claude/Codex/DeepSeek 官方+反思/verifier论文+GitHub高星/LangGraph,经对抗 team 校正后的引擎优化优先级(**别再按调研初版的"调 gate 参数"排**):
- **第0优先=把想象变观测**:引擎从没真跑过8节点(0个state.json,沙箱都停extract);先真跑一次 + 用018V精修版做金样本回归(一次性证伪/证实"gate自评偏见"这个未证实假设)。
- **第一实质优先=还债+真缺陷(证据硬不靠外推)**:①接回 hooks/ 的12+确定性校验器当规则前置门禁(迁移时护栏整个丢了,`grep hooks engine/*.py`空,gate现在兼任规则警察既慢又不准);②severity分级形同虚设(nodes.py:397算了severe只写日志不参与放行,放行只看rep["pass"]布尔)——让"严重"finding真的挡放行;③gate_node except一律blocked不区分"判不过vs评审器崩",一次抖动停一个PRD;④厘清/合并双层loop(draft skill内部已writer-reviewer多轮 SKILL.md:76,引擎gate再套一层=重复评审,成本大头嫌疑)。
- **挂起(依赖"gate自评偏见"证实,证实前不投入)**:给gate喂reference、装codex换模型补多样性——对抗指出这可能在解一个我未必有的病(自我偏好偏见测的是成对比较二选一,我的gate是单产物判定)。
- 官方交叉验证的正确设计(别动):3轮熔断+单writer单gate+别扩多agent委员会(契合奥卡姆);interrupt等人=引入唯一可靠外部反馈;手搓attempts不是待重构(gate→writer属evaluator-optimizer,LangGraph官方也只能条件边+计数,真正该换RetryPolicy的是超时级重试)。
- 方法论教训见 [[research-extrapolation-confirmation-bias]]。

**2026-09-29 第七轮 engine 复核补充**：
- engine 已于 9/28 真跑通端到端（027V 沙箱全链含 deliver，checkpoint step 15）；"8节点未真跑"是旧状态。
- 工作树 nodes.py 有三个未提交 bugfix（interrupt resume 死循环/attempts 不被 PM 澄清耗尽/writer 阻塞绕过 interrupt），四场景复验全过；git HEAD 是 8/28 版——commit 前勿 checkout 丢弃。
- 测试 venv：/tmp/realprd-engine-venv2（tmp 会被清理，重建命令在 HANDOFF）；test_state.py 已进 run-all（38 suites）无依赖直跑。
- 遗留验证点：_READ_MANIFEST_REQUIREMENT 是否真让产物带读取清单（027V 全产物零命中）；deliver_gate 无 review-outcome 落盘。
