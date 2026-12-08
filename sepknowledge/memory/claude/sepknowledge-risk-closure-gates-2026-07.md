---
name: sepknowledge-risk-closure-gates-2026-07
description: "2026-07-27 给 draft/deliver 半段补两个\"风险闭环\"强制闸——治\"读到危险事实却无机制转成风险+处置\"的同类漏。Reviewer 新增 D8、completeness-checker 新增 G 维。"
metadata: 
  node_type: memory
  type: project
  originSessionId: 4c797a43-9e7f-404d-b6ff-235739f511f3
  modified: 2026-07-27T09:09:47.692Z
---

2026-07-27 三份并行任务（A/B/C）给 PRD 流水线补"放大存量坑"类自检闸，我做 C：盘查 draft/deliver 半段还有没有别的**同类漏**（某环节读到危险事实，但无强制机制要求转成风险条目+处置）。

**盘出 4 个同类漏，收敛成 2 个强制闸（各成对跨 2 文件：识别→必须处置→兜底执法，对齐 A/B 模式）：**

1. **闸1（治 draft 翻译时静默丢上游风险）**
   - `draft-pipeline` Step1 加「Layer 7 风险落点闸」：Writer 必须逐条清点 design 的 §4影响面/§5B放大存量坑/§七需确认 风险，每条按"待产研/非功能/边界异常/结论待确认"二选一落到 PRD，只翻译功能丢风险=不合格。
   - `prd-reviewer` 加 **D8 上游风险闭环维**（L1阻塞·不可降级）：打开 design 文件逐条核对落点，无落点=严重、放大坑只标注没缓解=严重。**此前 Reviewer 从不读 design/，是 D8 独有动作**；隔离表补一行说明 design 是上游事实源(同KB)非Writer推理，不破坏三阶段协议。

2. **闸2（治 deliver 精简把风险当啰嗦删）**
   - `deliver-pipeline` 加 Step 1.4 风险硬保留闸：资损/放大坑缓解/跨系统依赖失败处置/产品已拍板风险应对=硬保留白名单，必须迁入 §5 或待确认，不许随 §6 当"技术分析"删；纯技术分析才可删。
   - `completeness-checker` 加 **G 维风险闭环完整性**（命中即不通过·阻塞，非 E 维那种非阻塞 WARNING）：读 draft §6/§7 风险条目逐条核对在 final.md 是否幸存。

**契约同步（死规矩）**：draft.yaml / deliver.yaml 各加一条对应 qualityGate。language-compliance 核查后确认无同类漏（纯术语 linter 不读系统事实）。

**Why**：这是 [[sepknowledge-flow-gate-gaps-2026-07]] 家族的新成员——同一个病根"闸门只卡技术正确性，没卡'看见的风险该谁兜住'"。D1-D7 都在验 PRD 写了的东西对不对，没有一维反过来验"上游标了、PRD 该兜住却丢了"。

**How to apply**：改风险闭环闸时记住每个闸是"识别方+执法方"成对的——draft/deliver 负责识别+处置，prd-reviewer D8 / completeness-checker G 负责兜底打回。缺执法方那条"必须落点"就退化成软建议。三闸都有干净豁免（无design→空过、无draft→G跳过、纯技术分析→可删），不误杀"复用/配置"需求点。基线 tests 9 suites/164/0 fail 持平。
