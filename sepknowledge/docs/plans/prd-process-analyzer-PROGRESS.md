# PROGRESS — prd-process-analyzer skill

## 目标
造通用 skill:对一次已完成的多阶段 PRD 生成过程做事后质量+根因复盘,双源(transcript+产物)分析,出 md+html 报告。装 `~/.claude/skills/prd-process-analyzer/`。

## 我替领导拍的板(执行中的调整)
- skill 名 = `prd-process-analyzer`(采纳领导默认,未改)。
- 报告文件名 = `process-report.md` / `process-report.html`(领导未指定具体名,我拍的,落 `docs/prd/<id>/process/`)。
- 试跑样本 = PRD-2026-015(采纳)。发现015生成过程**跨2个会话**(d94c04ce=extract→draft、fff99410=prototype→deliver),skill 因此明确写入"一次PRD可能跨多会话,要找齐"。

## 进度(2026-08-13)
- [x] Task0 摸底:读 skill-creator + skill-auditor 规范(含 references);联网读全4篇(skills官方文档/overview/transformer-circuits/shareai),均读到无假设。
- [x] 定位数据源 + 真实 grep:015 真实生成在 d94c04ce+fff99410。定出稳定计数法 `"name":"AskUserQuestion","input"`(裸grep)+ 脚本语义结构。
- [x] 中途采纳领导补的3框架(deepeval/LangSmith/autogen)→ 提炼归因三铁律(能数先数/上下游对比分桶/挂证据)写进方法论。
- [x] 写 SKILL.md(118行,description 309字符+when_to_use 420,合并729<1536,name合法kebab)。
- [x] 写 scripts/scan_transcript.py(客观信号扫描,真数据测通)。
- [x] 写 references/methodology.md(归因判定树+5桶+计数坑详解)。
- [x] 写 references/report-template.md(含8项自检清单)+ report-template.html(自包含,内联CSS无外链)。
- [x] 试跑015:真出 md(7769B)+html(13245B)到 process/,零占位符残留,html零外链、HTMLParser解析通过。数字全附可复算命令。
- [ ] 跑 skill-auditor 审查,收敛致命项。
- [ ] 终检 3 硬完成条件 + 7 准则。

## 试跑015关键结论(真实数据)
- 原始AUQ调用5次 → 收敛属015真实提问**3个**(起算点/到期机制/原型入口页):合并1次失败重试(空question)+ 剔除4个跨任务子问题(那是"造本skill"的提问混进同会话)。
- 纠错**0轮**(诚实报0,不硬凑)。
- 输入完整度 2/10≈20%(一句话极简需求,8项靠后补:追问2+自决6)。
- 根因100%集中"①输入不全+合理必问"→ 优化指向需求收集模板,非pipeline。
- 两源差异如实报:metrics记2、transcript核3(口径不同)。

## 暴露的核心方法论价值(skill 存在的理由)
裸grep会高估提问数(失败重试+跨任务污染),凭记忆会漏(metrics只记2)。双源交叉+语义收敛才得真相。这三个坑写进了 SKILL.md 和 methodology.md。

## 最终状态(2026-08-13 完成)
- 三条硬完成条件全过:①frontmatter合法+desc是触发条件+md/html模板在references ✅ ②skill-auditor审无致命项 ✅ ③015试跑md+html真出能开数字可复算 ✅。
- **迭代1轮**:skill-auditor 首审报1个致命项(脚本 PHASE_MARKERS 写死sep阶段名,与"通用"承诺冲突)+ 4条高优/建议。全部采纳修复:
  1. 致命项——PHASE_MARKERS 通用化(通用词根优先,sep仅一例),实测非sep样本能识别阶段。
  2. description 删"在同一对话里"(与跨会话前提矛盾会漏触发新会话复盘)。
  3. 泛化前移到 description 尾句。
  4. PROGRESS.md 移出 skill 目录(即本文件,现在 docs/plans/)。
  5. methodology 弱化框架名。
- **复审**:独立 agent 逐文件核+实测,确认致命项消除、四条硬标准(触发/验证闭环/方向非步骤/过拟合)全过、无致命项。
- 无回归:015老样本核心数字(提问5/子问题8/纠错0)+阶段识别不变;脚本语法OK;skill目录仅5个运行资产。
- 文件清单:SKILL.md(118行)+ references/{methodology.md, report-template.md, report-template.html} + scripts/scan_transcript.py。
- 试跑产物:docs/prd/PRD-2026-015/process/process-report.{md,html}。
