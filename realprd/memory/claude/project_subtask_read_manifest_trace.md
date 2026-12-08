---
name: project-subtask-read-manifest-trace
description: "RealPRD 流水线复盘留痕的\"另一半\"——子任务读取清单已落地到所有派 fork 子任务的环节;概念区分+落点选型"
metadata: 
  node_type: memory
  type: project
  originSessionId: 28813646-3057-4bf7-8da7-d86a59f36617
  modified: 2026-09-20T08:47:51.165Z
---

RealPRD 的 PRD 生成留痕分**两半**,2026-09-20 补齐第二半:
- **第一半(早已有,保持)**:PRD 正文里每条业务规则带 `[from:xxx]` 溯源标记(规范见 `knowledge/templates/source-annotations.md`)——记"这条结论来自哪"。
- **第二半(本次补)**:派出去的独立上下文(context:fork)子任务,收尾附「读取清单」——记"我这轮总共读了哪些知识库/代码文件、每条结论基于哪个文件"。两者不互相替代。

**缺口来源**:`docs/prd/PRD-2026-024/process/process-report.md`(prd-process-analyzer 复盘产物)早已诊断出——subagent 只回传结论、不报读了哪些文件,复盘只能靠主 transcript 还原+标"待确认"。它还给了现成的读取清单 prompt 格式,本次直接沿用,没另造。

**落地范围**:所有会派 fork 子任务读资料的环节都加了。
- 被派方 skill(在各自 Output Format 末尾加固定「读取清单」块,这是根治点——无论从 skill 层还是 engine 层调都产出):`card-prd-reviewer`/`card-solution-reviewer`/`card-reality-gap-checker`/`card-brd-logic-critic`/`card-prd-writer`/`card-scope-filter`/`card-language-compliance`/`card-completeness-checker`。
- 派方 pipeline(加"要求子任务附清单+并入台账"):`card-extract-pipeline`(→ 产出文件"六子任务读取清单"section)/`card-solution-design`(→ review-v{N}.md)/`card-draft-pipeline`(→ review-log.md)/`card-deliver-pipeline`(→ process/ 验证记录)。
- engine 层(`engine/nodes.py`):writer/gate 的 spawn prompt 加了模块级常量 `_READ_MANIFEST_REQUIREMENT`,强制 spawn 出的 agent 别只回 JSON 结论、要把清单落到磁盘产物文件。

**Why(选型取向,非显而易见)**:
- 根治点选"改被派方 skill 的 Output Format"而非"改 engine 的 JSON schema"——因为 engine 的 gate/writer 就是调同一批 skill,改 skill 输出格式两个入口都继承;改 schema 要连带动 state.py 加 dataclass,违反奥卡姆剃刀且超出"只补这一半"的边界。engine 的磁盘产物文件(review-log.md 等)本就是复盘落点,prompt 强化产出即可,清单不必进 checkpoint。
- 特例:`card-prd-writer` 的产物是 PRD 正文本身,读取清单**不能塞进正文**(会污染业务语言、且 deliver 会裁剪),放在给主流程的回报里、由主流程摘进 review-log.md。`card-scope-filter` 输出是 JSON,读取清单作为 `read_manifest` 字段内嵌,不另附 markdown 块。
- 没新建单一真相源文件:格式沿用 process-report 现成的,8 处内联已一致,再抽文件反而多一层维护。

**How to apply**:未来若改这些 reviewer/复核 skill 的输出格式,别删「读取清单」块——它是复盘依赖的留痕。若新增会派 fork 子任务读资料的环节,同样在被派方输出末尾加清单块 + 派方指定台账落点。相关:[[realprd-langgraph-engine-status]](engine 层)、[[project-writer-reviewer-loop-design]](draft 的 Writer-Reviewer)。
