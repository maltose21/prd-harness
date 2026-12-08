# BRD→PRD 生态调研 · 执行摘要

> 调研范围:GitHub 高星开源项目、AI 编码/agent 生态、中文社区三条线。方法:两轮多源检索,共 213 个检索 agent、47 个源、228 条断言,经 3 票对抗验证后确认 44 条。数据快照 2026-07-01。
> **历史边界**:本文是 2026-07-01 的外部生态调研快照，用于解释 RealPRD 早期设计取舍；不是当前执行指令源、不是当前缺口清单。当前事实以 `README.md`、`AGENTS.md` / `CLAUDE.md`、`commands/`、`skills/`、`hooks/`、`knowledge/` 和 `tests/` 为准。

---

## 一句话结论

"需求→PRD"赛道里,**绝大多数高星工具把 PRD 当作通往代码的中间产物,而非终点产品**。RealPRD 定位于终版业务级 PRD,在被调研范围内**没有直接竞品**;其五项核心机制(代码真相层、逐字段溯源、需求类型路由、三方追问、硬阻断门禁)组合起来**无人匹配**。最该补的一个洞:Writer/Reviewer loop 的**停机条件未显式化**。

---

## 一、生态全景

赛道分两大阵营。**关键事实:PRD 在主流工具里只是脚手架,不是交付物。**

| 项目 | Star | 定位 | 输入→输出 | 方法论一句话 |
|------|-----:|------|-----------|-------------|
| **Spec-Kit**(GitHub 官方) | ~117k | SDD 流水线 | 想法→spec→**代码** | 顺序命令 `constitution→specify→clarify→plan→tasks→implement`,宪法先行 |
| **OpenSpec** | ~58k | SDD(存量代码) | 一句话→变更→**代码** | 显式拒绝刚性阶段门,澄清融入读代码 |
| **BMAD-METHOD** | ~50k | 多 agent SDLC | 想法→全周期文档→代码 | 多角色 persona 交接(默认~6,扩展 12+) |
| **Kiro**(AWS) | 闭源 IDE | SDD IDE | 自然语言→三文件 | 唯一用神经符号(SMT 求解器)做需求缺口检测 |
| **Task Master** | 高星 | 任务分解 | **手写 PRD**→任务 | 反向:消费 PRD,不生成 |
| **MetaGPT** | 高星 | 多 agent 软件公司 | 一句话→固定模板 PRD→代码 | `Code=SOP(Team)`,PM 角色一次性产出 PRD |
| ProductHive / prd-creator | ~6 / ~25 | 纯 PRD 生成器 | 想法→PRD(终点) | 6-agent 辩论 / 单次生成,成熟度低 |

**方法论四轴归纳**:
- **澄清追问**:专用命令(Spec-Kit `/clarify`)> 强制写前门禁(ai-dev-tasks)> 嵌入发现循环(OpenSpec)> 形式化缺口检测(Kiro)> 不问(Task Master)
- **质量保证**:形式化/SMT(Kiro)> checklist"unit tests for English"(Spec-Kit,**建议性不阻断**)> 普通 reviewer > 无
- **上下文注入**:宪法/原则文档 > 读代码库 > **知识库(仅 RealPRD)**
- **多 agent**:辩论/persona 少见(BMAD、MetaGPT、ProductHive),顺序产物链是主流

---

## 二、最值得深看的参考:MetaGPT

被调研系统里 PRD 化程度最高、可借鉴点最集中。

- **固定模板**(源码硬编码有序章节):原始需求→产品目标→用户故事→竞品分析→需求分析→**需求池(带 P0/P1/P2)**→UI 草图→**Anything UNCLEAR(歧义标注槽)**
- **每章节量化输出约束**:不是"写目标",而是"≤3 个正交目标";不是"列需求",而是"top 5-7 带优先级"。把输出形态写死进提示词。
- **局限**:一次性生成、无交互澄清、无知识库、无逐字段溯源、无需求类型分型。`Anything UNCLEAR` 只是静态标注,不触发追问。

旁证:**AutoGen 官方把 Writer+Reviewer 列为一等设计模式(Reflection)** → 证明 RealPRD 双 agent loop 是业界既有原语,设计合理、非独创。

---

## 三、RealPRD 对标

### 差异化优势:5 项在被调研系统中均未出现

| RealPRD 机制 | 外部现状 |
|-------------|---------|
| 双层 Core(代码真相)/Product 知识库 | **无**。别人只有宪法/约定层,没有从代码提取、可交叉验证需求的真相层 |
| 逐字段溯源标注 | **无**。没有系统给字段打来源 |
| 按需求类型路由思维骨架 | **无**。MetaGPT/Spec-Kit/Kiro 全是单一模板拍平 |
| 三方追问路由(产品/业务/研发) | **无** |
| **强制硬阻断 L0 门禁** | **无**。Spec-Kit 是建议性、Kiro 人工审批、MetaGPT 纯提示词——全是软约束 |

### 可借鉴机制(按价值排序)

1. **【最该补】双条件停机** — AutoGen 标准做法:loop 终止 = `达到最大轮数 OR Reviewer 显式 approve`。RealPRD 未定义"达上限时强制交付还是标记未收敛"。
2. **每章节量化输出约束**(MetaGPT)— 模板从"写什么"升级到"写成什么形态"(目标≤N、必列 P0/P1/P2)。
3. **checklist + gap 标记呈现**(Spec-Kit)— Reviewer 输出做成可勾选 `[Gap]` 清单,而非叙述性反馈。
4. **Analyze Requirements 前置质检**(Kiro)— design 前专门捕获不一致/歧义/缺口,两选项流式追问。
5. **message pool + 依赖门控**(MetaGPT)— **仅未来扩展多角色时参考**,现在勿引入(奥卡姆剃刀)。

---

## 四、行动建议

| 优先级 | 动作 | 依据 |
|-------|------|------|
| P0 | Writer/Reviewer loop 显式写死双条件停机 | AutoGen Reflection |
| P1 | 模板补每章节量化输出约束 | MetaGPT SOP |
| P1 | Reviewer 输出改为可勾选 gap 清单 | Spec-Kit checklist |
| P2 | 保持并对外讲清五项差异化(尤其硬门禁+知识库) | 差异化确认 |
| — | 中文国产工具:公开方法论价值密度低,暂不再投入检索 | 见下 |

---

## 附:可信度与边界(诚实标注)

- **中文社区/国产工具几乎零可验证产出**:墨刀/PingCode/ONES/飞书/Coze bot/掘金知乎文章等**全部未过对抗验证**,唯一活下来的是字节 TRAE(且只覆盖 rules 组织,不涉 PRD 方法论)。两种可能:(a) 确实缺公开方法论;(b) 中文一手来源未被穿透。**不能断言其无方法论,但可确定公开价值密度远低于英文 SDD 生态。**
- **6 条被证伪的说法(勿引用)**:① Spec-Kit `/specify` ≠ PRD;② Kiro 三产物 ≠ RealPRD 三阶段(不同构,勿映射);③ "MetaGPT 靠提示词=RealPRD L0"被否(反证 RealPRD 硬门禁是真实差异);④ ai-dev-tasks 非"仅三 md 文件";⑤ BMAD 产物链顺序未获支持;⑥ IBM 教程三角色 ≠ canonical MetaGPT 五角色体系。
- **未穿透**:Cursor `.mdc`/Cline/Windsurf/Copilot/Devin/LangGraph 的 PRD 专门实现无确认断言。
- **时效**:命令名churn(Spec-Kit 已改 `/speckit.*`,OpenSpec 改 `/opsx:`);AutoGen 进 maintenance;ChatDev 2.0 转零代码平台。
