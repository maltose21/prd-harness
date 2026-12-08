# AI 自主出方案 + 推理外化 + 证据接地 —— 京豆落地设计

> **来源**：桌面《AI-AUTONOMOUS-DESIGN-UPGRADE》迁移指南，来自同架构孪生项目（卡中台/积分商城 realprd）。
> **本项目**：京豆知识库（Claude Code plugin），5 层资产库架构，PRD 流程 extract→draft→deliver→harvest。
> **本设计**：把迁移指南的三大机制落地到京豆，**锚点全换京豆实证**（去过拟合铁律）。

---

## 一、目标与现状差距

三大机制在京豆的现状（Explore 盘点结论）：

| 机制 | 京豆现状 | 差距 |
|------|---------|------|
| **1 判定闸门**（复用/配置/要改底层三档 + 深查铁律） | 完全没有；仅 prd-writer 有"体量自适应"（追问深度调节，非闸门） | 完全缺失 |
| **2 五段证据链 + 出方案节点** | 完全没有 `/design`、solution-design skill、design-template | 完全缺失（溯源标注可作基础） |
| **3 推理外化+对抗隔离** | Writer-Reviewer loop 完整；无 reasoning.md 独立文件、无两阶段隔离读、无对抗 subagent | 部分有，需增强 |

**升级目标**：让 AI 从"照模板填字"变成"先查证据→判要不要出方案→出带代码实锤的方案→摊开推理→被对抗 subagent 拆台"。

---

## 二、总体架构

**流程变化**：extract 和 draft 之间插入独立 `/design` 节点，extract 末尾加判定闸门。

```
升级前：intake → extract → draft → deliver → harvest

升级后：intake → extract → [判定闸门] → design → draft → deliver → harvest
                              │           ↑
                         判"复用/配置"─────┘（跳过 design，直接进 draft 写文档）
                              │
                         判"要改底层"→ design（五段证据链出方案 + 对抗 subagent）
```

**三大机制落点**：

| 机制 | 落在哪 |
|------|--------|
| 1 判定闸门 | extract 节点末尾（新增 Step）+ 新建 `domains/finance/knowledge/gap-judgment.md` |
| 2 五段证据链 | 新建 `/design` 命令 + `domains/finance/skills/solution-design` skill + `common/templates/prd-design-template.md` + `node-contracts/scenario/design.yaml` |
| 3 推理外化+对抗 | design 与 draft 都产 `xxx.reasoning.md`；draft Reviewer 改两阶段隔离读；design 后起真子 subagent 对抗 |

**关键设计点（防流水线崩）**：
1. 判定闸门是"可选节点开关"——判**复用/配置**直接跳过 design，防过度设计。
2. design 出的是**业务语言方案草案**（落点/数据源/通道/复用判断），代码细节沉 `🔧 待产研讨论`。截断在方案草案，**不生成代码不做测试**（守核心原则1）。
3. 两级 loop + 刹车：洞在方案层→步内重做（≤3轮）；洞在判定层（其实有现成解法）→回弹闸门重判；不收敛→降级标"待人确认"。
4. reasoning 文件只内部流转，deliver/harvest 不带它。

---

## 三、机制1：判定闸门（京豆锚点）

**新建** `domains/finance/knowledge/gap-judgment.md`。三档定性不变：

| 档位 | 含义 | 后续动作 | 强制附带 |
|------|------|---------|---------|
| **复用** | 现状已有能力直接满足 | 跳过 design，直接写文档 | 指出复用哪个具体能力（ClassName.method） |
| **配置/展示** | 配置项/字段级可解决 | 跳过 design，直接写文档 | 指出配置项在哪 |
| **要改底层** | 数据模型/接口/新服务 gap 真实存在 | 走 design | 说清 gap 差哪个维度/字段/能力 |

**深查铁律**（照抄这一条最值）：

> ★判"要改底层"前，必须查全该枚举/接口/能力的完整清单，不能查到一个不匹配就停。

**京豆锚点（去过拟合，替换文档原卡中台 `BIND_MAIN_ACTIVITY_LIMIT` 案例）**：

- **锚点1·逆向退豆**：需求说"支持退豆"，浅查到 `rollback` 就判"要新建回滚"→ 出大方案。深查发现京豆有**三套逆向语义**（回滚=还原原账 / 逆向退豆 reverseChargeback=按有效期补偿新发 / 过期=失效），`reverseChargeback` 命名不直觉但正好干"补偿新发"这事 → 正确档位是**复用**。挂 `domains/finance/knowledge/reverse-semantics.md` CN5 三闸。
- **锚点2·豆种双体系**：普通豆/营销豆同库记账、规则完全不同（有效期/分桶/退款口径），浅判会混写。判前必先确认涉哪类豆种（`bean-types.md`）。

执行动作：①查能力时列全枚举/类全部值；②判"要改底层"前反问"有没有名字不一样但能干这事的现成能力"；③查全 24 仓代码来源（跨应用现成能力）。

---

## 四、机制2：五段证据链（京豆样本）

**新建** `domains/finance/skills/solution-design/SKILL.md` + `common/templates/prd-design-template.md`。

五段结构：
```
第1段·现状层  → 这能力现在怎么实现？（全实锤：承载类/字段/方法/枚举全集）
第2段·gap层   → 诉求 vs 现状，精确差哪一点？（最易错，定位错则全错）
第3段·改造层  → 改这点要动什么？（挖内部依赖，实锤打底、推测标清）
第4段·影响面层 → 改了碰倒什么？（★强制跑 codegraph impact 查 24 仓，禁猜禁抽样）
第5段·验证层  → 方案会不会自崩？（拿失效模式库逐条自审）
```

**证据三态**：复用京豆现有溯源标注体系，不另造：
- `[from:core]` / `[from:代码分析]` = 实锤
- `⚠️[需验证:无代码佐证]` = 推测
- `⚠️[需确认:研发]` = 盲区

> 核心原则：方案质量天花板由"代码事实保真度"决定，不由"推理聪明度"决定。查不到宁可断链交半成品，绝不编。

**影响面层禁止抽样**：跑 codegraph impact，65 个受影响点就写 65 个，"列 3 个说还有 62 个"会被对抗环节抓。

**京豆样本（替换文档原积分商城 PRD-2026-003）**：用 **PRD-2026-004（POP 京豆计划余额预警）**——PM 2026-07-16 骂过"流水账不是方案"的那个。五段证据链产出必须能回答"方案落点四问"：①预警规则配在哪存哪 ②计划和豆池什么关系、现有豆池预警能否复用 ③触达手机/邮件从哪获取 ④发短信/邮件依赖什么、怎么对接。

**失效模式库去过拟合**：第5段自审从京豆训练数据 `docs/training/extraction/_synthesis-pass1.md` 归纳，京豆 0 达标缺口是 M17 失败分类 / SN 幂等 / M5 取整方向 / M7 分支闭合——不抄卡中台清单。

---

## 五、机制3：推理外化 + 对抗隔离

### 动作 A：推理外化（design 与 draft 都产）

每个节点产两个文件：
- `xxx.md` —— 干净正文（方案 / PRD，纯业务语言）
- `xxx.reasoning.md` —— 推理轨迹，强制写 `why` 和 `alt-rejected`（为什么没选另一个方案）+ 证据三态

拆两文件的理由：混一起时推理要么被省略、要么污染正文。拆开后推理被强制写全、正文保持干净。

### 动作 B：Reviewer 两阶段隔离读（改 draft）

```
阶段1（独立核验）：Reviewer 只读正文 xxx.md，【不看】reasoning
                  → 独立判：类型对不对、证据锚点在不在、边界漏没漏
                  → 独立判定【落盘钉死，不许回改】
阶段2（对照）：才允许读 xxx.reasoning.md
              → 把 Writer 推理和自己阶段1独立判定对照
              → 【分歧才是信号】：Writer 说查了但没验到=虚标；跳过该写的推理步骤=扣级
```

京豆现有 prd-reviewer 的"指令隔离"（不看 Writer protocol）升级为**时序隔离**（先蒙眼判、钉死、再对答案）。

### 动作 C：对抗 subagent（design 后起真子进程）

design 方案产出后，起一个**干净上下文、带 codegraph 工具的 subagent**，交代"你是挑剔的资深研发，默认方案有错，尽力打穿"：
- 独立查代码验证方案里的"实锤"是否真实；
- 揪"冒充实锤的推测"和"没查就标的盲区"；
- 产致命/中等/小洞分级，每洞附证据。

发现致命洞就回退（回弹判定闸门或步内重做）。

---

## 六、完整改动清单（9 处）

| # | 动作 | 文件 |
|---|------|------|
| 1 | 新建判据 | `domains/finance/knowledge/gap-judgment.md` |
| 2 | 新建 skill | `domains/finance/skills/solution-design/SKILL.md` |
| 3 | 新建模板 | `common/templates/prd-design-template.md` |
| 4 | 新建命令 | `commands/design.md` |
| 5 | 新建契约 | `node-contracts/scenario/design.yaml` |
| 6 | 改 extract | `domains/finance/skills/extract-pipeline/SKILL.md`（加闸门 Step）+ `node-contracts/scenario/extract.yaml` |
| 7 | 改 draft | `domains/finance/skills/draft-pipeline/SKILL.md` + `domains/finance/skills/prd-reviewer/SKILL.md`（两阶段隔离读 + reasoning） |
| 8 | 改编排 | `pipeline-templates/jingbean-prd-v1.yaml`（插 design 节点） |
| 9 | 改 CLAUDE.md | 命令列表 +/design、流程说明、组件计数（commands 10→11、scenario 契约 4→5、finance skills 7→8） |

---

## 七、去过拟合铁律（本次升级贯穿）

搬 realprd 机制**必去过拟合**——机制通用，锚点/示例是卡中台的，照搬会长成卡中台形状。本设计已换：
- 深查铁律案例：`BIND_MAIN_ACTIVITY_LIMIT` → 京豆逆向退豆 CN5 / 豆种双体系
- 五段证据链样本：积分商城 PRD-2026-003 批量库存 → 京豆 PRD-2026-004 POP 预警
- 失效模式库：卡中台清单 → 京豆 `_synthesis-pass1.md`（M17/SN/M5/M7）
- 证据三态：不另造标签，复用京豆现有 `[from:core]`/`⚠️[需验证]`/`⚠️[需确认:研发]`

---

## 八、一句话总结

三个朴素动作：先查证据再下判断（判定闸门+五段证据链）、把推理摊开可审（外化+三态）、让另一个 AI 拆台（隔离+对抗）。核心信念——**产出质量天花板由"事实保真度"决定，不由"推理聪明度"决定**。
