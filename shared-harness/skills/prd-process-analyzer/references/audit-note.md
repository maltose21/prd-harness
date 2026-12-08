# Skill Audit: prd-process-analyzer

> 审查方=skill-auditor（本机 v）。审查日 2026-08-13。这是原造 skill 任务的完成条件2，执行者漏做，验收时补跑。
>
> 2026-08-17 追加说明：本文件是**历史审查快照**，不参与运行时流程；下方字数/行数/能力清单不代表当前实现。当前脚本/模板已扩展 hooks、memory、subagent 溯源、skill/agent 流程重建和回归测试，扫描器已拆为 `scripts/prd_process_analyzer/` 可测内核 + `scripts/scan_transcript.py` 兼容 CLI。现状以 `SKILL.md`、`references/methodology.md`、`scripts/prd_process_analyzer/`、`scripts/test_scan_transcript.py` 为准。

## 规范合规 ✅
- `name` = `prd-process-analyzer`：小写+连字符，合法。
- `description` 398 字符 ≤ 1024 ✅；`description`+`when_to_use` 合计 835 ≤ 1536 ✅（有截断余量）。
- 无自创非法字段。frontmatter 仅 name/description/when_to_use，合法。
- 目录结构合理：SKILL.md 约 215 行 < 500；references/ 三文件从 SKILL.md 一层引用；scripts/scan_transcript.py 现已扩展到 hooks/memory/subagent 结构化扫描，含 `--json`。

## 触发诊断 ✅
- description **是触发条件不是简介**：主体是"当用户认可 PRD 后要求复盘'这次怎么生成的/问了几次/纠错几次/根因'时触发"，达标。
- 同时说清"做什么"（过程质量+根因复盘出 md+html）和"何时触发"（认可后追加/新开会话回溯）。
- 近误排除充分且硬：明确划清 vs PRD pipeline（写/改 PRD）、vs postmortem（事故/代码）、vs PRD reviewer（产物内容质量）、vs skill-auditor（skill 触发准不准）。四个相邻域全部点名，这是最容易误触发的四个方向。
- 泛化边界写清：不限 PRD，任意"多阶段 LLM 流水线生成交付文档"的过程复盘。
- 轻微 undertrigger 风险：description 偏被动（"用户要求复盘时"）。可选加一句主动触发场景"PRD 定稿后主动问是否要复盘生成过程"，但过程复盘本就该用户发起、不宜自动触发，当前保守是合理的，不改。

## 内容效能 ✅
- 无教 Claude 已知知识——全是这个 skill 特有的：双源交叉、三条归因铁律、5 根因桶判据、计数坑（失败重试/跨任务污染/子问题/用户主动互动）。这些不说 Claude 确实会做错（会凭记忆数、会拍脑袋归因、会把失败重试算成多次）。
- **给方向非死步骤**：桶判据是方向性的（"上游没给→输入不全"），"数据在哪"明确"不写死路径、用主题词 grep 找齐"。耐场景变化。
- **验证闭环齐**：铁律一"能数先数"（脚本客观计数）+ 铁律三"每条挂证据、数字附可复算命令" + 工作流第8步自检清单。多步流程有自校验。
- **诚实原则**成段写明（零纠错报0不编、两源打架如实报差异、根因拿不准标待确认）——防"为丰满报告编内容"，是过程分析类 skill 的关键防线。
- 脚本设计精准：只认 tool_use 形态的 AskUserQuestion（不用最裸的 `grep AskUserQuestion` 字符串计数，避免被系统提示/工具定义污染高估；结构化键名 grep 只能作对照，不能替代 JSON block 类型校验），且诚实标注"纠错候选是下限、需人工通读兜底"——不假装关键词召回是全集。

## 改进方案

### 高优先级 — 0 项
无触发问题、无规范违规。

### 建议改进 — 1 项（已修）
1. **脚本裸跑（无参数）应给友好用法提示而非 traceback**。~~[已修 2026-08-13]~~
   - 实际复核：零参数分支本就有（`if not args: print(__doc__); sys.exit(1)`），之前的 traceback 是验收者传参带了换行符所致，非脚本 bug。
   - 已补：`main()` 开头加 `--help`/`-h` 识别（退 0 打印用法），避免 `--help` 被当文件名 open 报错。已验证 `--help` 退 0、带参正常出 JSON。

### 可选优化 — 1 项
1. SKILL.md 的"实测:015..."括号示例（多处）随时间会变旧。可考虑把具体样本数字移到 methodology.md，SKILL.md 只留方法。当前不改也可——具体数字反而帮理解，且 015 是首个真实样本有锚定价值。

## 触发测试集（10 条）
应触发：
1. "复盘一下这次 PRD 是怎么生成的" ✅
2. "这次问了产品几次、纠错了几轮？根因是什么" ✅
3. "PRD 定稿了，分析下生成过程质量" ✅
4. "为什么这次来回改了这么多次" ✅
5. "哪些提问是输入没给全导致的" ✅
6. "复盘上次那个需求文档的生成流程"（跨会话回溯）✅
不应触发（近误）：
7. "帮我写一份 PRD" → PRD pipeline ❌
8. "审一下这份 PRD 写得好不好" → PRD reviewer ❌
9. "线上出事故了复盘一下" → postmortem ❌
10. "分析下这个 skill 触发准不准" → skill-auditor ❌

description 对 6 条正例覆盖到位、4 条近误全部显式排除，触发准确性高。

## 健康度评估
**4.6 / 5**
- 触发准确性 35%：4.7（正例覆盖+四近误排除，仅轻微 undertrigger 保守）
- 内容效能 25%：4.7（全特有知识、给方向、诚实原则）
- 渐进披露 20%：4.6（SKILL 121 行精简，重方法论下沉 references）
- 规范合规 10%：5.0
- 输出可验证 10%：4.3（有自检清单+可复算命令；脚本裸跑体验小瑕疵）

总分 > 4.0，无需输出改写版。1 项建议改进（脚本零参数提示）可择机修，不阻塞使用。
