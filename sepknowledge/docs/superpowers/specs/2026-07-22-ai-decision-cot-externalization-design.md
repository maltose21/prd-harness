# AI 自主决策的思维链外化 · 设计（design 阶段）

> 生成：2026-07-22。修订：2026-07-22（经 2 轮 agent-team 对抗验证 + PM 决策，见 §八修订记录）。
> 项目根：`/Users/cuizhaoming1/Documents/trae_projects/sepknowledge`
> 上游接力包：`docs/superpowers/specs/HANDOFF-ai-decision-cot-externalization.md`

## 一、要解决什么

**决策过程比结果更该留痕。** 现有 CoT 外化只覆盖 draft 阶段的"判类型/架构归属"（`v{n}.reasoning.md`，字段 类型判定/理由/排除/置信），方案层（design）和闸门层的 why 没外化。本设计把三条过程记录补进 design 阶段：

1. **为什么这个需求做这个方案**（选它、排除别的、各自理由）——缺口1
2. **为什么这个方案必须让产品确认**（哪步、什么盲区/风险逼出"必须人拍板"）——缺口2
3. **为什么没收敛**（3 轮 loop 卡在哪、分歧根因）——缺口3

## 二、核心判断（含对抗验证暴露的两个致命洞）

### 定性：填空非重构
- design.reasoning.md 现状 schema 基本空（`solution-design/SKILL.md:66` 只说"复用 draft 机制、file:line 只进这里"），design 节点**零实例**（从未实跑）。本设计=填空，不是重构。
- 复用 draft 的成熟外化机制（独立文件、hook 术语豁免、编号对齐），不造第二套格式。

### 致命洞1（对抗查实，v2 定性已被 v4 推翻）：方案决策块曾无实时读者
- draft 的 reasoning 有**在环读者**：prd-reviewer 阶段2 D7-B 逐行读它做对照（`prd-reviewer/SKILL.md:20-21,107-122`，reasoning 缺失判严重）。
- design **没有 reviewer 等价物**；design 的对抗 subagent 按契约**独立查代码、刻意不读 reasoning**（保独立性，`design.yaml:10-12`）——是 draft 阶段1 的类比，非阶段2。
- 所以「方案决策块」上轮无实时消费者。**v2 曾定性"留痕/不进闸门"；经两轮对抗+PM 要求推翻**——PM 要求"每轮对抗分别查产出物+思考过程"，给 design 对抗补"查思考过程"阶段（读 reasoning、拿阶段1 的代码事实反驳方案决策块的 why/取舍轴/置信）。方案决策块因此有了**真读者=对抗阶段2**，升为"必查、进 qualityGate"。（中间 v4 试过"先独立判方案选择再对照"，但对抗查实 design 结构上做不到独立——方案明写在阶段1必读的正文里——v5 弃掉，见 §八 v4/v5。）

### 致命洞2（对抗查实）：design 零 hook 覆盖 → 闸门诚实标软约束
- 唯一硬拦截 hook `validate-prd-write.sh:18` 作用域只有 `extract|draft|deliver`，**design 目录不在范围**；Stop hook（`hooks.json:60`）Step1 只查 draft/deliver。且 design 正文**合法含类名/file:line**（给产研看），术语硬拦截对 design 天然不适用。
- **PM 决策**：闸门标**软约束**——skill 正文写清要求，contract qualityGate 标注"由执行模型自检（design 无 hard-hook 覆盖）"，**不谎称硬拦截**。等 design 真跑过、暴露高频错误后，再按 flow-gate 教训把验证过的规则固化成 hook。

### 分工原则（承接 draft）
正文=结论+行动项给产研看，reasoning=决策 why 留痕、deliver 不读结构性零残留。据此：缺口2（必须确认=评审行动项）上正文，缺口1/3（决策留痕）进 reasoning。

## 三、范围（PM 2026-07-22 拍板）

- **做**：三缺口全做（缺口1 方案决策块 v5 定性=对抗阶段2必查、进 qualityGate）。
- **不做**：异源验证（判定对抗强制裸grep/交叉读仓）、**extract 判定档位的置信度信号**（三档加高中低）——薄弱点1/2，本次不动。
  > 消歧：本次不做的是 **extract 判定的置信度**；§A schema 里方案选择的 `置信` 是 reasoning 留痕项、不同对象，保留。
- **不收敛处理**：落盘 + 候选晋升（经 rule-graduation 人工门槛，不自动写规则库）。

## 四、设计详情

### §A design.reasoning.md 的 schema（缺口1 方案决策 + 缺口3 落盘）

每个走 design 的需求点一个块，编号对齐正文 `design/<需求名>.md`。**沿用 draft 的 reasoning 基因（理由/排除/置信），在方案层扩展**（不是"全等 draft 四字段"——draft 是类型判定场景，design 是方案选择场景）：

```markdown
### DS-<需求名>   ⟵ 对齐 design/<需求名>.md
> 性质：决策思考链，**是对抗阶段2 的必查对象**（对抗①查产出物 ②读本文件、拿代码事实反驳，见 §D 对抗两阶段）。要经得起反驳，进 qualityGate。也供 /extract-thinking 未来提炼 + 人回溯。

【方案决策·缺口1】
- 选中方案: <一句话改造方向>
  why: <为什么是它——回扣现状层证据 file:line>
  取舍轴: <按什么标准选：成本/体验/风险/工作量，沿哪个轴权衡>   ← 多候选决策的 load-bearing why
  排除: <其他候选方案 + 各自为什么排除>   ← "为什么没选X"，训练价值最高（对齐 draft 单一"排除"字段，不拆候选集）
  置信: 高/中/低（+依据：实锤充分度/盲区多少）

【判定根因·衔接②闸门，仅翻案才写】
- 本步翻案 extract 判定: 是→回弹重判，根因=其实有现成解法 XX file:line
  （不翻案则整项省略——正文 §〇 已记 extract 判定、§六已记回弹，此处不复述，只在有 file:line 级根因时写）

【不收敛诊断·缺口3，仅达 MAX 轮次未收敛才写】
- 卡在哪层: 判定层（该不该改底层）/ 方案层（怎么改）
- 分歧根因: <对抗和主判定各执什么、为什么谁也说服不了谁>
- 已排除的解释: <查过但排掉的可能>
- 交人拍板点: <把什么具体分歧交给产研>
- 🔁 规则候选: <这类需求下次怎么少卡一轮——喂给 rule-learning 的一句话>
```

要点：
- **缺口1 = 「方案决策」块**：`取舍轴` 是新增的 load-bearing 字段（对抗指出"多候选决策的真 why 是比较维度"）；`排除` 对齐 draft 单一字段、不拆"候选集+排除项"双写。整块是**对抗阶段2 的必查对象、进 qualityGate**（经 v2→v4→v5 定型：v2 留痕不进闸门 → v5 对抗阶段2必查）。
- **判定根因块仅翻案才写**（对抗 F3：原"判定回溯块"复述正文，删）。
- **缺口3 = 「不收敛诊断」块**：仅达 MAX 3 轮未收敛才写，末行 `🔁 规则候选` 回流 rule-learning。
- file:line 级技术引用只进这个文件；hook 对 `*.reasoning.md` 整文件豁免术语检查（`validate-prd-write.sh:13` 按后缀豁免，与路径无关，design 沿用无需新工作）。

### §B 缺口2「必须产品确认」上正文 §七（开放行动表）

design 正文现 §七「方案结论」末行 `需产研确认: <...>` 太粗，改为结构化行动表。**原因列开放填写**（对抗 F2/F4 查实：封闭4类非互斥非穷尽、且"=PM六问"是伪溯源）：

```markdown
## 七 需产品/产研确认的点（评审行动表）

| 确认点 | 原因（什么盲区/风险逼出的） | 交谁 |
|--------|--------------------------|------|
| <一句话> | <具体原因——见下方示例 tag，可多标，非封闭枚举> | 产品/研发/产品+研发 |

原因示例 tag（帮助分类，非穷尽、可叠加）：资损风险 / 跨域越界不确定 / 现状查不清盲区 / 多等价解需业务取舍 / 业务规则或意图待定（如"老用户是否也开放"）/ 跨系统上线时序需协作 / 风控客服联动。落不进示例的直接写具体原因。
```

为什么开放而非固定枚举：一个退款改动可同时"涉资金+踩支付平台边界"（多标）；纯展示/决策/迁移类需求的高频确认原因（口径歧义/冷启动/存量一致性）落不进原4类。原「方案结论」段（核心改动/影响面/风险/工作量档次）保留，改编号为 §八。

### §C 缺口3不收敛 → 回流 rule-learning（落盘+候选晋升，读写两侧都接）

对抗 F2 查实：原设计只定义写入侧，读取侧（谁扫、何时扫、去重）没接。补齐：

1. **落盘（写入侧）**：不收敛诊断写进 reasoning.md「不收敛诊断」块（§A 已含），末行 `🔁 规则候选`。
2. **读取侧接线**（改动清单补 2 个文件）：
   - `commands/learn.md` Step1 + `rule-learning/SKILL.md` 提取信号：现状"扫当前对话"新增一路"批扫 `docs/prd/*/design/*.reasoning.md` 的未采集 `🔁 规则候选` 行"。
   - `rule-graduation/SKILL.md` Check1：扫描源从"纯 auto-memory"扩到"auto-memory + design reasoning 的🔁候选"，**并明确🔁候选单独一路、不与 Level0 的 memory 混档**（对抗 F9：语义冲突）。
   - **触发**：Stop hook 现有"知识沉淀建议"（`hooks.json:60` Step5）加一句"若 design/*.reasoning.md 有未采集🔁行→建议 /learn"，让不收敛发生后有人被提示扫。
3. **去重**：采集后在 `🔁 规则候选` 行**行尾**追加 ` [已采集]` 标记（**不能用 `✅🔁` 前缀**——`✅🔁 规则候选` 含子串 `🔁 规则候选`，会被 `grep "🔁 规则候选"` 一并捞回，去重失效，实测坐实）。扫描命令统一用 `find docs/prd -path '*/design/*.reasoning.md' -exec grep -Hn "🔁 规则候选" {} + 2>/dev/null | grep -v "\[已采集\]"`（find 驱动避免 zsh glob 零匹配报错 + 反向过滤已采集）。
4. **晋升门槛**：不收敛是**尾部事件**（design 零实例、一次不收敛要跑满3轮），沿用"2次"会饿死晋升（对抗 F3）。改为**1 次即建议晋升**（反正 PM 人工把关，一次跑满3轮+人工升级的信号≥两次随手纠正）。gap3 交付以**落盘为主、晋升为稀有加成**。全程 PM 确认才写，不静默。

### §D 进闸门（诚实软约束——不谎称硬拦截）

对抗 F1/F4 查实：design 零 hook 覆盖，qualityGate 是不可执行散文。**PM 决策=诚实标软约束**：

- `node-contracts/scenario/design.yaml` 的 qualityGates 更新，**并在 design.yaml 顶部标注"本节点 qualityGates 由执行模型自检，design 目录无 hard-hook 覆盖（validate-prd-write.sh 作用域不含 design），非脚本强制"**：
  - 必过对抗升为**两阶段**（①查产出物 ②读reasoning、拿代码事实反驳方案决策块），产出落 adversary.md
  - 正文 §七是结构化行动表，每个确认点带具体原因（不空标）
  - reasoning.md「方案决策」块必写、经得起对抗阶段2反驳（why的file:line查无实据/取舍轴与why矛盾/置信虚高=不合格；纯方案口味分歧不算）
  - 达 MAX 3 轮未收敛时，reasoning.md 必含「不收敛诊断」块 + 🔁 规则候选行
- **缺口1 的方案决策块进 qualityGate**（有读者=对抗阶段2，经 v2→v5 定型）。
- skill 正文（solution-design）写清对抗两阶段 + schema 要求作为执行指引。
- **对抗产出落 `design/<需求名>.adversary.md`**（阶段1洞分级+阶段2反驳）——供 PM/元审核查对抗真做了两阶段，否则"查产出物+查思考过程"无痕可查（对抗中等3 补）。
- **软约束定性不变**：对抗是 skill 内 subagent 行为、本就不是 hook，design 无 hard-hook 覆盖这点 v4 依然成立，qualityGate 仍是"执行模型自检"。

## 五、要改的文件（8 个）

| 文件 | 改什么 |
|------|--------|
| `common/templates/prd-design-template.md` | 定 design.reasoning.md schema（§A，方案决策块=对抗阶段2必查）；§六补阶段2反驳槽位；§七改开放行动表（§B）；原结论段挪 §八 |
| `domains/finance/skills/solution-design/SKILL.md` | 「产出物」段补 reasoning schema + adversary.md（§A）；**对抗段两阶段（查产出物+查思考过程反驳）**；不收敛出口补"落盘不收敛诊断+🔁规则候选"（§C）；方案决策块=对抗阶段2必查 |
| `domains/finance/commands/design.md` | 对抗描述改两阶段 + outputs 补 adversary.md（对抗致命4 补入） |
| `node-contracts/scenario/design.yaml` | qualityGates 加 2 条 + 顶部标"软约束/无hard-hook"（§D） |
| `domains/finance/skills/rule-learning/SKILL.md` | 提取信号加"批扫 design reasoning 🔁候选"一路（§C） |
| `commands/learn.md` | Step1 加"扫 design/*.reasoning.md 未采集🔁行"（§C，对抗补入） |
| `domains/finance/skills/rule-graduation/SKILL.md` | Check1 扫描源扩🔁候选（单独一路不混 Level0）+ 不收敛1次即建议晋升（§C，对抗补入） |
| `common/hooks/hooks.json` | Stop agent 的"知识沉淀建议"（Step5）加一句"若 design/*.reasoning.md 有未采集🔁行→建议 /learn"（§C 触发点） |

## 六、验证方式（goal：对抗验证 + 避免过拟合）

1. ~~设计对抗（实施前）~~ ✅ 已完成：2 agent 并行攻，查出 2 致命+多中等，本 spec 已按结论重写。
2. **实施对抗**（实施后）：agent-team 干净上下文检查 7 处改动是否自洽、schema 与 contract 是否一致、有无新矛盾、是否仍过拟合库存单案例。
3. **回归**：`tests/run-all.sh` 全绿。
4. **同步**：/neat-freak 对齐 CLAUDE.md（skills 描述、node-contracts 计数）+ memory。

## 七、避坑（承接 HANDOFF + 对抗教训）

- **要写进闸门，先给它真读者**（对抗致命洞1 教训的正解）：v2 因方案决策块无读者而不敢进闸门；v5 给对抗补阶段2（读 reasoning 反驳）让它有了**真读者**，才正当进闸门。v4 曾想补"独立判方案选择"当读者，但被对抗查出结构上做不到独立（方案明写在阶段1必读的正文里），v5 弃掉——读者要真，不能是假独立的摆设。
- **别谎称进闸门**（对抗致命洞2 + flow-gate memory）：design 无 hook，qualityGate 是自检不是硬拦，如实标注。
- **别造假溯源**：spec 初版"4类=PM六问"是硬编，已删。引用 memory/规则前先核原文。
- **避免过拟合**：§A schema 用类型无关语言（现状/gap/取舍轴/排除/置信）；§B 原因列开放，示例 tag 明确"非穷尽"，不焊死金融专属词。实施对抗专门查"是否只对库存/写操作类成立"。
- **别造第二套外化格式**：沿用 draft 的 理由/排除/置信 基因，方案层扩展 `取舍轴`。

## 八、修订记录

- v1（初版）：三缺口 schema，4类固定原因分类，双层"落地"闸门。
- v2（经 2 轮对抗+PM决策）：①方案决策块降级为留痕/语料、不进闸门（致命洞1）；②闸门改诚实软约束、如实标 design 无 hook（致命洞2）；③删4类固定分类+伪PM六问溯源，原因列开放（F2/F4）；④回流补读取侧 learn.md+rule-graduation、加去重标记、不收敛1次即晋升（F2/F3/F9）；⑤删判定回溯块复述、候选集/排除项合并、补取舍轴字段（F3/F5）；⑥修文档自相矛盾（F6/F7/F8）。
- v3（经实施后对抗）：①去重标记从 `✅🔁` 前缀改行尾 ` [已采集]`——`✅🔁 规则候选` 含子串会被 grep 一并捞回，去重失效实测坐实（F1 致命）；②扫描命令统一加反向过滤 `grep -v "[已采集]"` + 零实例容错 `2>/dev/null`（S3）；③learn.md 补 Bash 授权（M1）；④rule-learning 底部晋升段补🔁特例（M2 文件内自相矛盾）；⑤🔁 token 全库统一带空格 `🔁 规则候选`（M3）；⑥§七叫法统一、原因示例补非写操作 tag（S1/S2）。
- v4（PM 新要求"每轮对抗分别查产出物+思考过程"）：推翻 v2"留痕不进闸门"，给 design 对抗补阶段2/3（独立判方案选择+对照reasoning），方案决策块升"必查、进闸门"。**但 v4 的三阶段被下一轮对抗打回**（见 v5）。
- v5（本版，经对抗验证 v4 三阶段）：**弃掉"独立判方案选择"假独立步，降为两阶段**——对抗查实：draft 的独立判定成立是因"判定项藏在阶段1读不到的文件"，而 design 的方案明写在阶段1必读的正文§三/§八，对抗无法"没看过方案再假装独立选"。故 design 对抗=①查产出物 ②读reasoning拿代码事实反驳（why的file:line/取舍轴/置信，纯口味分歧不算）。另补：对抗产出落 adversary.md 供审计（无落盘则顺序/不得回改无痕，对抗中等3）；补改 design.md 对抗描述（对抗致命4漏改）；§六补阶段2反驳槽位（小5）；置信口径统一（小6）。方案决策块进闸门的结论不变（读者从"假独立"换成"真反驳"）。
