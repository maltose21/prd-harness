---
name: leader-task-book-lessons
description: 用 leader skill 写任务书给冷启动执行 agent 时的两条踩坑教训——改动区不能∈验证区(规格自相矛盾)、精细定点删除自己动手比派agent准(agent对自己清单都会漂号)
metadata: 
  node_type: memory
  type: feedback
  originSessionId: ee5c31f8-ccd7-497f-99fb-6beef67dd91a
  modified: 2026-08-14T09:00:45.629Z
---

# leader 任务书写作教训（2026-08-14，realprd harness 减法实战）

## 教训1：改动区不能被验证区包含，否则规格自相矛盾
写任务书 A（删 CLAUDE.md 两段+压缩第34行）时，任务2要求"改第34行"，任务3的反向验证却要求"第1-106行逐字未动"——而34行∈1-106，两条规矩字面上不可能同时成立。执行 agent 靠"反向验证的真实意图"自行消解了（先证删除段落没波及正文，再单独证除34行外未动），但这是我写书的瑕疵。

**Why**：冷启动执行者把任务书当唯一真理、一字不差执行，中途没人可问。自相矛盾的验收会让它要么卡死要么被迫自行裁量（这次侥幸裁对了）。
**How to apply**：写"某区域逐字未动"的反向验证时，先把已授权改动的行/块从验证范围里挖掉——验证区 = 全文 − 改动区。或改成"diff 只显示 N 处预期变化"而非"某范围为空"。

## 教训2：精细定点删除，自己动手比派 agent 准
21 个 skill 核查派了 4 个并行 agent，报回的"该删清单"行号大量漂移、措辞对不上、还把该留的防误报负例判成该删、把真实存在的文件当坏路径。最终 8 处删除我全部逐条 grep 核实真实行号后自己用 Edit 改的，没派 agent 执行删除。

**Why**：agent 读文件有窗口/缓存，报的 file:line 会漂；它对着自己刚写的清单删都会删错位置。而定点删除量小、要求精确，主 agent 手改反而更快更准。
**How to apply**：核查/调研用并行 agent（省上下文、可并行）；但"删这8处具体行"这种精细定点执行，自己动手。且永远 trust-but-verify——agent 报的行号/路径/判定，落地前必 grep 坐实。关联 [[clean-context-verification-for-prd]]。
