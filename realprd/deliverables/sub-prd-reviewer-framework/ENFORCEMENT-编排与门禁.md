# 编排与门禁:loop / 隔离 / hooks 怎么真生效

> **谁读**:把这套"写子PRD生成器 + 评审器"接进 finance repo(或同类平台)的人。
> **解决的问题**:skill(markdown)只能"告诉 agent 该怎么做",没法**强制**它做到。真正让"n轮loop、评审独立、达标才交"生效的,是 skill 之外的三样**平台机制**。本文讲清每样怎么用,并给出可落地的契约草案。

---

## 一句话本质

| 想强制的行为 | 靠 skill 文字(现状) | 靠平台机制(该补) |
|---|---|---|
| 写→评→修 **n轮 loop** | review-loop.md 写了流程,agent 自觉跑 | **pipeline 节点编排 + 循环** |
| 评审器**独立**不被写带跑 | 输入契约(禁读自辩) | **`context: fork`**(已用) |
| **达标才交人 / 终版质量** | "未过自检不得标终稿"(自觉) | **任务结束/写入前 hook + manualConfirmation** |

skill 是"该怎么做",平台机制是"强制做到"。现在只用了 `context: fork` 一个,loop 和门禁还停在自觉层。

---

## 一、n 轮 loop 怎么真生效

### 现实约束(读了真实 pipeline schema 得出)
finance repo 的 `PipelineTemplate.nodes` 是 **DAG**(靠 `dependsOn` 定顺序),**没有原生"循环直到收敛"的节点类型**。所以写-评 loop 不能直接画成"节点A↔节点B循环",得换个落法。三种,按推荐排序:

**落法1(推荐):loop 收进 sub-prd 节点内部,writer+reviewer 作 additionalSkills**
真实 sub-prd 节点契约现在是:
```yaml
skill: { pack: common, name: sub-prd-generator }
additionalSkills:
  - { pack: domains/finance, name: finance-impact-analyzer }
```
改成(把评审器挂进去):
```yaml
skill: { pack: <目标系统>, name: <app>-sub-prd-writer }   # 写子PRD(每系统专属)
additionalSkills:
  - { pack: common, name: sub-prd-reviewer }               # 评审器(通用)
manualConfirmation: true                                    # 达标后停下等人确认
```
- 节点**内部**跑写-评-修 loop(逻辑在 reviewer 的 review-loop.md:最多3轮、可自动修清零才达标)。
- 节点产出 = 达标的子PRD + 待人确认清单。
- 这样 loop 对平台是"一个 sub-prd 节点",符合 DAG;loop 细节由节点内 skill 编排。**代价**:loop 的"最多3轮"仍靠 skill 自觉,平台只保证"这个节点跑完才进下一节点"。

**落法2(更硬):拆成"写节点 → 评审节点(带质量门)",评审不过打回**
```
sub-prd-write  →  sub-prd-review(manualConfirmation + 质量门hook)
```
- 评审节点配 **任务结束 hook**(见三):评审没通过就不让节点"完成",逼回写节点。
- 这样"达标才往下"是**平台强制**,不靠自觉。**代价**:要新增一个 review node-contract + 配 hook,重。

**落法3(最简,不推荐长期):单 sub-prd 节点 + manualConfirmation,人肉当 loop 控制器**
- 节点产出草稿,`manualConfirmation: true` 停下,人看评审报告决定"打回重写"还是"通过"。loop 由**人**驱动。
- 适合起步验证,不适合规模化。

### 推荐
**先落法1**(评审器挂 additionalSkills + manualConfirmation),它改动最小、直接复用现有 sub-prd 节点结构;等 loop 需要平台级强制收敛时,再升到落法2(加评审节点+hook)。

---

## 二、评审独立(`context: fork`)怎么生效

- **已经用了**:评审器 SKILL.md frontmatter 里 `context: fork`。
- **怎么生效**:支持该字段的 harness(claude-code)看到它,把评审器放到**独立上下文**跑,不继承主对话(writer 的 drafting/自辩看不到)。**平台强制,不靠自觉。**
- **注意**:①不支持 fork 的环境会忽略它,退化成同上下文——那时独立性只剩"输入契约"这层软约束。②`context: fork` 和"节点内跑评审"要协调:若评审器作 additionalSkill 在 sub-prd 节点内跑,得确认该 harness 对 additionalSkill 也尊重其 `context: fork`(实现细节,接入时验一下)。

---

## 三、hooks 怎么把"达标才交"变成硬门禁

hooks 是 `settings.json` 里配、由 harness 在**特定事件**触发的**强制 shell 命令**——skill 拦不住的,hook 能拦住。RealPRD 项目本来就有(AGENTS.md / CLAUDE.md 约束下的 `hooks/hooks.json` 两层L0门禁),评审器要生产级该配同类。

**任务结束 hook(最有用):agent 想收尾时校验,不达标打回**
- 场景:写-评 loop 想结束时,hook 跑校验脚本——"评审报告存在吗?可自动修类清零了吗?"没达标 → 打回,不许停。
- 效果:把 review-loop.md 的"可自动修清零才达标、最多3轮"从**说明**变**硬门禁**。
- 草案（概念配置，具体字段名以目标运行时为准）:
```json
{ "任务结束前": "bash validate-review-converged.sh" }
```
`validate-review-converged.sh` 检查:评审报告里"可自动修"类为 0、轮次≤3、剩余只有"需人确认/诚实缺口"两类 → 通过;否则退出码非0,阻止任务结束。

**写入前 hook:写终版前校验结构**
- 场景:写子PRD终版文件前,校验"三块结构齐没/有没有残留占位/deliver版有没有误留内部分析",不合规拦住。
- 效果:PRD 终版质量硬保障,不靠 agent 自检自觉。

**hook 的边界**:hook 是 shell 脚本,判的是**可机械校验的**(文件存在、字段齐、计数)。判"分类对不对、事实真不真"这种语义,hook 做不了——那还得靠评审器(fork 独立跑)。**hook 管硬指标,评审器管语义,两者分工。**

---

## 四、接入清单(落法1,最小可跑)

1. **各系统生成 `<app>-sub-prd-writer`**(用生成器套件)。
2. **评审器 `sub-prd-reviewer` 放 common**(通用,读各系统 writer 当标尺)。
3. **改 sub-prd 节点契约**:主skill=该系统writer,additionalSkills 加 reviewer,`manualConfirmation: true`。
4. **(可选,要硬门禁时)配任务结束 hook**:`validate-review-converged.sh` 卡"达标才停"。
5. **验一次**:跑一个真实需求过 sub-prd 节点,确认 loop 跑起来、fork 隔离生效、manualConfirmation 停下等人。

---

## 五、诚实边界

- **loop 的"最多3轮、收敛判据"在落法1里仍是 skill 自觉**;要平台强制收敛,得上落法2(评审节点+任务结束 hook)。别以为挂了 additionalSkills 就自动强制了 loop。
- **`context: fork` 依赖 harness 支持**;换平台要重验。
- **hooks 只判机械指标**,语义质量仍靠评审器。
- 以上契约草案基于 finance repo 当前 schema(v1)——schema 若升级,字段可能变,接入时对齐真实 schema。
