# RealPRD LangGraph 引擎 — 会话交接文档

> 生成于 2026-08-26,2026-08-28 更新(控制流已用 mock 冒烟测试坐实,详见下方「已验证」)。本文档自足,新会话读完即可接手。

## 项目是什么

RealPRD 是知识库驱动的 PRD 生成 Claude Code plugin。**engine/ 目录**是把它从"手动敲 `/extract /design /draft /deliver` 命令"重写成 LangGraph 程序的"路B(真装重写)"。编排层换成图,知识库/skill/hook 内核不动。

- 工作目录:`/Users/cuizhaoming1/Documents/trae_projects/realprd`
- 引擎代码:`engine/`
- 测试用临时 venv(仓外,依赖不入仓):`/tmp/realprd-engine-venv2`,已装 langgraph + langgraph-checkpoint-sqlite。跑法:`/tmp/realprd-engine-venv2/bin/python engine/xxx.py`（注：/tmp 重启会被系统清理，重建：`python3 -m venv /tmp/realprd-engine-venv2 && /tmp/realprd-engine-venv2/bin/pip install langgraph langgraph-checkpoint-sqlite`；2026-09-29 重建过一次并复验四场景全过）
- 迁移方案文档:`docs/langgraph-migration-plan.md`
- 相关 memory:`realprd-langgraph-engine-status`(注:此 memory 写于 writer/gate 重构**之前**,已过时,需按本文档更新)

## 当前架构(writer/gate 分离,结果导向门禁)

**注意:磁盘上的 engine 在上一会话末尾被大改过(不是我改的,是用户或另一进程改的),从"4个门禁节点"变成了下面这套 writer/gate 8节点。这是当前真实状态。**

图形态(graph_real.py):
```
START → extract_writer → extract_gate → design_writer → design_gate
      → draft_writer → draft_gate → deliver_writer → deliver_gate → END
```

- **writer 节点**:spawn Claude Code(`claude -p` 子进程)调对应 card-* skill 产出 artifact
- **gate 节点**:优先 spawn Codex(`codex exec`,本机没有则退回 Claude 独立 gate prompt),独立评审"产物是否足以推进到下一阶段"——结果导向,不审"过程合规"
- gate 没过 → 回同 phase writer 定向修复(带 findings),最多 3 轮(state.attempts),超了 blocked 交人
- extract 特殊:gate 就是"阻塞问题清零",没清零 → `interrupt()` 暂停等 PM
- 续跑:checkpointer(SqliteSaver)+ thread_id=PRD_ID,状态存 `engine/.engine-checkpoints.sqlite`(已 gitignore)

文件分工:
| 文件 | 作用 |
|------|------|
| state.py | 共享状态:Gate(含 level/findings/framework_signals/goal_progress/review_path)、Finding、FrameworkSignal、Artifact、OpenQuestion、attempts |
| nodes.py | writer_node/gate_node + 8个包装函数;spawn claude/codex;WRITER_REPORT_SCHEMA / _gate_report_schema |
| graph_real.py | 图串接 + 4个 route_after_*_gate 路由 + build_graph(checkpointer=) |
| run.py | 入口:`python3 engine/run.py <PRD_ID> [--resume]` |
| status.py | 审计台账:`python3 engine/status.py <PRD_ID>`,看各phase状态/门禁/finding/产物 |
| graph.py | 空壳基线(不接skill),保留可回滚,别删 |
| test_state.py | state 地基单测:门禁/阻塞/存读一致三条命脉 |
| test_flow.py | 控制流 mock 冒烟测试:四场景真跑图(全pass/repair/熔断/interrupt),零 spawn |

## 命令三件套(README.md 已写)
```bash
python3 engine/run.py PRD-XXX          # 首跑,遇阻塞问题 interrupt 暂停打印
python3 engine/status.py PRD-XXX       # 看台账
python3 engine/run.py PRD-XXX --resume # 答题(写 answers.md)后续跑
```

## 已修的 bug(本会话)
1. **nodes.py `_latest_artifact` 正则**:`r"v(d+)"` → `r"v(\d+)"`(原写法匹配字母d不是数字,导致版本号全算1)。✅ 已修。
2. **graph_real.py repair 路由**:给三个 route 函数加了注释说明 `next_action=="repair"` 走 else 回 writer(逻辑本就对,只补注释)。✅ 已改。

## ✅ 已验证(2026-08-28)

### 控制流健全 —— 之前"最紧急 bug"是旧测试自己 mock 错了函数
上一版 HANDOFF 说"mock 冒烟测试失败,design_gate 后置成 blocked、没继续到 draft"。**已定位:不是引擎的 bug,是旧测试脚手架的 bug。** 旧测试只 mock 了 `_spawn_claude`(writer 用),没 mock gate 实际调用的 `_spawn_codex_or_fallback`——于是 design_gate 真去 spawn 了子进程、失败、走 except 分支设成 blocked。

新增 `engine/test_flow.py`,同时 patch 两个 spawn 点,零成本真跑图,四场景全过:
1. 全 pass 到底 → 8 节点走完(含当年失败的 extract→design→…→deliver_gate 轨迹),`can_advance` + `current_node=done`
2. design gate 挂1轮后过 → design_writer/gate 各跑2次,`attempts[design]=2`,继续到 deliver
3. design gate 连挂3轮 → 达 `MAX_ATTEMPTS=3` 熔断 `blocked`,不静默推进到 draft
4. extract 有阻塞问题 → `interrupt()` 暂停带出问题;`Command(resume=True)` 后走完到 done

跑法:`cd engine && /tmp/realprd-engine-venv2/bin/python test_flow.py`

**已知设计权衡(非 bug)**:extract interrupt→resume 后 `extract_writer` 会重跑1次(LangGraph interrupt 的固有行为,官方明写的坑)。这正是当初"extract 拆 writer/gate"的意图——重跑的是 writer(重新读 answers.md 吸收 PM 回答),语义正确,不会重复 interrupt、不死循环。代价是真实环境多一次 spawn。

## ⚠️ 未完成 / 待办(新会话从这里接)

### 1. ~~8节点版还没端到端真跑过~~（✅ 2026-09-28 已跑：PRD-2026-027V 沙箱全链路走完含 deliver，见文末 027V 补记；遗留疑点=deliver_gate 无 review-outcome 落盘、读取清单强制未验证生效）
历史背景：控制流先经 mock 坐实，8 节点版曾未真跑；9/28 用 027V 真跑打通。下次真跑需验证：`_READ_MANIFEST_REQUIREMENT` 是否让产物带上读取清单、deliver_gate 的评审落盘。

### 2. Retrospective 复盘环未做
参照的 Graph Engineer 方法论(见下)强调的 8-agent 里,Retrospective(diff正确版→找认知缺口→归因→沉淀)这一环没实现。用户纠正不会自动变成下次能力。属可选增强,非阻塞。

### 3. draft 双层 loop 成本问题(已缓解未根治)
draft 的 skill(card-draft-pipeline)内部自带 Writer-Reviewer loop,和引擎 gate 重跑叠成双层。上一会话已修"timeout后先查产物落盘,落了当成功不重跑"(writer_node 里的 TimeoutExpired 分支)。但根本上 draft 单节点仍可能 30-50分钟。timeout 设的是 4800s(design/draft/deliver)、2400s(extract)。

## 验证结论(用真实历史需求 PRD-2026-018 跑过,重构前的4节点版)
- extract/design/draft 产出**对得上人工精修版**(JoySpace 那篇 y2pyH6DQtTeZAD1GXbFT,已存 `docs/prd/PRD-2026-018V/_manual-refined-reference.md`)
- extract 8个追问,4个核心硬伤全命中(事业部映射拿不到/跳转与文案反向/力度口径5种/多店铺无品牌卡分支),还多挖2个边界
- 续跑/interrupt/checkpointer/门禁/熔断机制全真实工作
- 沙箱:`docs/prd/PRD-2026-018V/`(extract v1/v2、design feature-list-v1、draft v1 都在;deliver 没跑完)
- **注意:上面是 writer/gate 重构之前的4节点版验证。重构后的8节点版还没端到端真跑过。**

## 成本现实(如实告诉用户)
每节点 spawn 一个 max-effort agent,20-40分钟/节点,一个完整 PRD 3-4小时/几十美元。慢和贵是 skill 本身重,不是 LangGraph。

## 外部对比(用户关心的三方)
- **Graph Engineer 方法论**(某同事的 JoySpace 文档,CCS PRD 复盘):理念全但 loop 没真跑起来(原文承认"多agent协作有断点")。我方向一致,缺 Retrospective。
- **GitHub/LangGraph 官方**:研究过一手文档。三处手搓两处已换原生(checkpointer换current_node、interrupt换END跳出);attempts每节点熔断保留(官方recursion_limit只有全图粒度)。interrupt resume 会让节点从头重跑(官方明写的坑),所以 extract 拆 writer/gate 避开。
- **Reddit**:反爬全封,7条路都失败,**没查到真料,如实空着**。想要的话需用户本机浏览器导出 HTML 再解析。

## 用户偏好(重要)
- 硬规则:说人话、简明准确、不炫技堆概念、不说车轱辘话、先结论后展开。
- 对抗性验证:既质疑用户前提也质疑自己结论,给方案前先想哪里会错。
- trust-but-verify:落地前必 grep/读代码坐实,不凭记忆/印象断言。断言"是不是官方"必查一手文档,不拿搜索摘要当准。
- 明确指令后提完实质质疑就直接执行,别加二次许可门。
- 验证用真实历史需求,不造假BRD;mock验控制流(零成本),别为验逻辑烧钱spawn真agent。
- 完成实质工作后跑 /neat-freak 同步 memory/文档。

---
## 2026-09-29 补记：9/28 未提交的三处 nodes.py 修复（工作树 M 状态，git 里是 8/28 版）

工作树 `engine/nodes.py` 相对 HEAD 有 +45/-6 的三处 bugfix，**未提交**（等 PM 决定何时 commit）：
1. **interrupt resume 死循环修复**（resume 路径相关）
2. **attempts 不被 PM 澄清耗尽**（`nodes.py:419-424`：PM 答题轮不消耗熔断配额，只有 gate 真判过/不过才累加——否则 PM 多轮拍板会把好产物误杀 blocked）
3. **writer 带阻塞问题落 blocked 绕过 interrupt 的修复**

**验证状态（2026-09-29）**：`/tmp/realprd-engine-venv2/bin/python engine/test_flow.py` 四场景全过（全pass推进/挂后修复+attempts 语义/三轮熔断/interrupt-resume）。重建 venv：`python3 -m venv /tmp/realprd-engine-venv2 && /tmp/realprd-engine-venv2/bin/pip install langgraph langgraph-checkpoint-sqlite`。

**027V 沙箱补记**：`docs/prd/PRD-2026-027V/` 是 9/28 19:16 engine 端到端真跑产物（8 节点走完含 deliver，checkpoint 库 step 15）——README 旧文"8节点未真跑"已过时。**遗留疑点**：deliver_gate 无 review-outcome 落盘，下次真跑时验证 `_READ_MANIFEST_REQUIREMENT` 是否让产物带上读取清单（本次 027V 全产物 grep"读取清单"零命中，强制项未验证生效）。
