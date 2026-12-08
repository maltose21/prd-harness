---
name: jdbean-draft-pipeline
description: |
  京豆 PRD Phase 2 产品PRD 的迭代收敛执行指引。/draft 命令启动时调用，基于 extract(或 design)收敛结果，经 prd-writer + prd-reviewer 多轮 Writer-Reviewer loop 产含分析+溯源的产品级 PRD。
  loop 需共享主对话上下文(writer/reviewer 角色切换、知识接地产物传递)，不 fork。
  不做需求提取(extract)、方案设计(design)、交付版裁剪(deliver)、不写知识库。
when_to_use: |
  - /draft 命令启动，且 extract 已标"可进入 Phase 2"或 design 方案草案已确认
  - 需求点已收敛、[产品]问题已清零，要产出结构化产品 PRD 时
  - ⚠️ 前置硬条件:仅在 extract 已收敛后触发。用户冷启动直接说"写PRD/做个PRD"而 extract 尚未执行时,应先路由到 extract(Phase 1),不要直接进 draft
  - 不用于:需求未收敛(先 extract)、要改底层需出方案(先 design)、终版裁剪(deliver)
effort: max
---

# Draft Pipeline — Phase 2 产品PRD（Writer-Reviewer Loop）

## 北极星指标
更少纠错 + 更准确PRD。通过 AI 内部 review loop 在交给 PM 之前消灭可发现的问题。

## 前置
extract 阶段问题清零（[产品]问题全部回答）。读取 docs/prd/{prd_id}/extract/ 最新版本 + answers.md。

## 衔接入口：来自 prd-structurizer

当 `docs/prd/{prd_id}/grounded.md` 存在时，说明 Phase 0-2 由 prd-structurizer 完成（识别→提取→接地），Phase 3 衔接到 draft-pipeline。

### 识别
- `grounded.md` 存在 → **衔接模式**（来自 prd-structurizer）
- `grounded.md` 不存在 → **标准模式**（来自 /extract 命令）

### Phase 2a 调整（衔接模式避免重复劳动）

prd-structurizer Phase 2 已做知识查询。衔接模式下 Phase 2a 做**增量补充**：

| Step | 标准模式 | 衔接模式 |
|------|---------|---------|
| 知识接地 | 完整 7 层 | 增量补充 — 读 grounded.md 获取已接地结果，仅补充 Constitution、Core-Modules 冲突检测 |
| BRD 充分性评估 | 完整 | 完整（prd-structurizer 无此步，不可跳过） |
| 隐式关联扫描 | 完整 | 完整 |
| Core-Modules 冲突检测 | 完整 | 增量补充 |

Phase 2b (Writer-Reviewer Loop) 和 Phase 2c (PM 审阅) 不受衔接模式影响，完整执行。

## Goal 持续验证（全程生效）
> Goal: "PRD 工作区中不含任何 Java 类名、HTTP 状态码、数据库表名。每条业务规则有 [from:xxx] 溯源或 ⚠️ [需确认:产品] 标记。"

---

## 执行流程

### Phase 2a: 知识准备（主 agent 执行）

#### Step 1: 知识接地（7层查询）
```
Layer 0: domains/finance/knowledge/learned-rules.md — 命中直接应用
Layer 1: domains/finance/knowledge/glossary.md + business-rules-registry.md — 高置信度填入
Layer 2: domains/finance/knowledge/constitution.md — 硬约束直接应用
Layer 3a: applications/<repo>/knowledge/（responsibilities/business-rules/data-model 等，code-truth） — 代码真相（首要来源）
Layer 3b: applications/<repo>/knowledge/product-cognition.md — 产品验证（交叉验证）
Layer 3c: core-modules 冲突检测（code-truth vs product-cognition）
Layer 4: applications/<repo>/knowledge/（api/events/common-risks） — 现有能力验证
Layer 5: codegraph MCP — 实时调用链/影响面（可用时）
```

#### Step 2: BRD 充分性评估（Phase 0.5）
按 `common/knowledge/requirements-dimensions.md` 执行：
1. 加载模块的「需求分析必确认维度」
2. 逐维度检查 extract 结果是否已覆盖
3. 未覆盖的 → 生成追问，等 PM 确认
4. 确认后输出维度覆盖表

#### Step 2.5: 追问职责边界过滤（强制，不可跳过）
对 Step 2 生成的追问列表，调用 **jdbean-scope-filter** skill（见 `domains/finance/skills/jdbean-scope-filter`）执行过滤：
- `passed` 项作为有效追问展示给 PM
- `filtered` 项标记 `⛔ 已过滤` 写入 review-log.md，不展示为追问
- 将过滤记录追加到 `_meta/scope-filter-log.md`

> 此步骤防止维度扫描触发的追问越界。BRD涉及系统列表有京豆 ≠ 每个子需求都归京豆（定价/活动规则/前端展示/支付结算/等级归其他系统）。注意：逆向退豆（聚宝盆调用、京豆执行）在京豆域内，不要误判越界。

#### Step 3: 隐式关联扫描
读取 domains/finance/knowledge/learned-rules.md 中所有 `类型：关联触发` 的规则，检查是否需要关联。

#### Step 4: Core-Modules 冲突检测
对每个涉及模块比对 applications/<repo>/knowledge/（code-truth）和 product-cognition.md 对同一概念的描述，标记冲突。冲突以 code-truth 为准，标注差异。

---

### Phase 2b: Writer-Reviewer Loop（核心机制）

#### Writer 首轮写入

调用 **jdbean-prd-writer** skill（见 `domains/finance/skills/jdbean-prd-writer`），传入：
- extract 收敛结果
- 知识接地结果（7 层查询产出）
- BRD 充分性评估 + 维度覆盖表
- 冲突检测结果
- **按需求类型路由的思维骨架**（`common/knowledge/requirement-type-spines.md` 单一真相源）：writer 每个功能点先判类型（决策/状态流转/消费写/展示聚合），通用骨架 Step 0/1/5/6/7 一样，**Step 2-3 按类型分流**（见 prd-writer Rule 4 路由表）。含"退/回滚/退豆/冲正"先过 CN5 三条逆向语义辨别闸（回滚vs逆向退豆vs过期，见 domains/finance/knowledge/reverse-semantics.md）。

Writer 按 `common/templates/draft-prd.md`（+ `domains/finance/templates/jingbean-blocks.md` 京豆专属块：F2/双时钟/豆种/SN/CN5）输出 PRD v1。模板的写法要求 + 结构化输出块模板（状态流转表/扣减顺序表+幂等/字段来源表）是各需求类型思维的落地。非决策类核心内容必须成结构化块，不写散文。

**推理外化（产两个文件）**：Writer 除 PRD 正文 `draft/v{n}.md` 外，同步产 `draft/v{n}.reasoning.md`（推理轨迹），强制写：
- **why**：每个功能点为什么这么判（规则塑形/取整方向/边界闭合的推理）
- **alt-rejected**：为什么没选另一种写法（暴露真正权衡了什么，训练价值最高）
- 证据三态清单：哪些 `[from:core]` 实锤 / 哪些 `⚠️[需验证:无代码佐证]` 推测 / 哪些 `⚠️[需确认:研发]` 盲区

> 若上游 design 已产 `design/v{n}.reasoning.md`，draft 的 reasoning 承接它（引用方案推理，不重复），重点补"方案→PRD 翻译层"的推理。正文保持纯业务语言，推理细节全进 reasoning.md。reasoning 只内部流转，deliver/harvest 不带。

#### Reviewer 审查

调用 **jdbean-prd-reviewer** skill（见 `domains/finance/skills/jdbean-prd-reviewer`），传入：
- Writer 输出的 PRD 文件路径
- 涉及的模块列表（让 Reviewer 知道加载哪些 KB）
- **按需求类型路由的 checklist**（`common/knowledge/thinking-model-checklist.md`）：Reviewer 在 D1-D6 之外，按 D7 类型路由检查——决策类查 M1-M17，状态流转/消费/展示类额外查动作类模式（SM/COMP/IDEM/DISP/OWN），严重度按类型动态调整（消费写类漏幂等SN=严重）

Reviewer 独立读取 KB，按 8 个维度（D1-D8）输出 Review Report，含质量层级判定。

**两阶段隔离读（存在 reasoning.md 时强制）**：Reviewer 先只读正文 `v{n}.md`【不看 reasoning】独立跑 D1-D8、把独立判定落盘钉死；再读 `v{n}.reasoning.md` 对照——Writer 标了 from 但阶段1没验到=虚标，Writer 跳过该写的推理步骤（该辨 CN5 没辨/该查 SN 没查）=扣级。**分歧才是信号**。（见 jdbean-prd-reviewer skill「两阶段隔离读」。）Report 包含：
- 原有 D1-D6 维度审查
- **D7 思维完整性审查（类型感知）**：先判每个功能点需求类型，按类型必扫对应模式集，逐条标注 ✅/⚠️/❌/—，按 `common/knowledge/thinking-model-checklist.md` + `common/knowledge/thinking-model-grading.md` 判级，对照 `common/knowledge/thinking-factors.md` + `domains/finance/knowledge/jingbean-factors.md`（15类因子）检查覆盖率
- **D8 独立底线追问（兜盲区）**：不看 checklist，用第一性追问（重复/失败/取空/改共用/边界/未声明不做）兜 D7 checklist 可能漏的盲区；查出 checklist 本该覆盖却没有的 → 记"框架可疑信号"随 Report 输出，供 /learn 反哺。D8 发现不进 L0/L1/L2 门禁（不阻塞），但必须显式列出

#### Loop 逻辑

```
round = 1
while true:
    if round == 1:
        writer 产出 PRD v{round}
    else:
        writer 根据 reviewer 反馈修正 → PRD v{round}

    reviewer 审查 PRD v{round} → Review Report（含 D1-D8 + 层级判定）

    # 入闸条件：L1+ 且 无 D7 类型核心模式严重缺失（L1-6）
    if report.level >= L1 且 无 D7-severe 未决:
        break  # 通过，进入 PM 审阅

    if round >= 3:
        # 区分可降级 vs 不可降级
        对每条【可降级】L1 fail（L1-1~L1-5）: 执行降级（标⚠️/标🔧）
        if 仍有 L0 fail 或 D7-severe（L1-6 核心模式缺失）:
            # 不可降级——L0=不可交付, D7核心模式缺失=灾难性(漏SN双重发放/漏SM任务卡死)
            输出诊断报告 + 标 "❌ 不可交付,需 PM 决断" → 不放行 Phase3
        break

    round += 1
```

**关键规则**：
- Writer 每轮只修被标记的问题，不全局重写
- Reviewer 复验轮只查上轮标记 + 修复是否引入新问题
- 最多 3 轮，防止无限循环
- 每轮 Reviewer 输出质量层级判定（L0/L1/L2 + D7 思维完整性，见 `common/knowledge/prd-quality-standard.md`）
- **D7 类型核心模式缺失（L1-6）不可降级**——决策类漏 M4/M7/M17、消费写漏 SN(E6)、状态流转漏 SM、含退/回滚漏 CN5 = 严重，必须 Writer 补全
- **L0 fail 不可降级**（缺 section/技术泄漏/缺来源）——3 轮后仍 L0 → 阻断 + 升 PM
- L2 缺口不阻塞，标注后 L1 交付
- 仅 L1-1~L1-5 的 fail 可在 3 轮后执行降级表

#### 发现数递减硬规则（防空转，不只是指标）

**每轮"可修正"发现数应递减**——若第 2 轮 ≥ 第 1 轮，或**同一个问题改了又犯**，说明不是 Writer 没修好，而是那条规则/checklist 标准本身有歧义 → **停 loop，别耗到 3 轮上限**，把它当"标尺歧义"升级为 [产品] 待确认（"这条规则 Writer 反复实现不对，可能标准表述不清，需 PM 确认真实规则"）+ 记框架可疑信号。（指标表已把"逐轮递减"列为目标；这里把它升级为**停止条件**。）

#### 分歧谁赢（Writer 和 Reviewer 各执一词时）

写-评是对抗对，难免撞：Reviewer 说"这处不对"，Writer 按 KB 说"这处对"。**谁赢？** 别硬掰，按下面判：

- **Reviewer 依据客观可查**（漏 from 但事实能在 code-truth 核到、算错数、正文混进类名/表名 TRD）→ **Reviewer 赢**，Writer 改。
- **两个都在解读同一条规则、读出不同结论**（都引 KB 同一处，理解不同）→ **谁都不赢，是标尺歧义**：停 ping-pong，标"⚠️ {规则}有歧义，需 PM 澄清真实规则"，升级 [产品] + 记框架可疑信号（喂 `/learn` 改规则表述）。
- **Reviewer 用 D8 挑出 checklist 根本没有的点** → 不是 Writer 违反 checklist（checklist 没这条），是 **checklist 漏了**：发现成立（第一性上该做），但不算 Writer 的错 → 记 PRD §7 待办 + 框架可疑信号。

> 核心：**两个 skill 自己解不了的分歧，根子都在"共享的那把尺不清或有洞"——不硬判对错，而是把尺的问题暴露出来交人 / 交 `/learn`。** 这是共享标尺（Writer/Reviewer 同读 KB + checklist）这对的宿命：标尺层的问题，对抗对自己兜不住，必须向外抛。

#### loop 异常处理（别一遇岔子就崩或硬跑假报告）

| 异常 | 处理 |
|------|------|
| **PRD 明显是半成品**（大段空、只写标题） | 别逐项挑一堆"缺"——先退回："这份看着没写完（X/Y 章节空着），评半成品还是写完再评？"评半成品会淹没在噪声里 |
| **发现数爆炸**（一份 PRD 上百个发现） | 多半是 PRD 和当前需求/阶段不匹配，或 PRD 是早期草稿。先核对"这份真是本次需求、本阶段的吗"，别埋头逐条报 |
| **拿不到原始 BRD/KB** | 准确性的"溯源核对"降级为"只查有没有标 from"，标注"from 真伪未核"。别因核不了就当它对，也别当它错 |
| **Reviewer 拿不准某处对不对** | 别猜。标"⚠️ Reviewer 无法判定（原因）"，归"需人确认"交 PM。不确定时保守——宁可多问，不放过也不误判 |

#### 降级路径总览

| 场景 | 降级方案 | 交付层级 |
|------|---------|---------|
| KB 无记录 | 标 `⚠️ [需确认:产品]` | L1（已标记） |
| 依赖 Core 层不存在 | 标 `🔧 待产研讨论` | L1（已升级） |
| Writer-Reviewer 3轮未收敛(仅L1可降级项) | 剩余 L1 fail 执行降级表 | 降级后 L1 |
| 自洽性断裂无法修复 | 标 `⚠️ [链路待确认]` | L1（L2 缺口） |
| **L0 fail / D7 核心模式缺失** | **不可降级,必须补全** | ❌ 阻断,不放行 Phase3 |

#### 输出

写 `docs/prd/{prd_id}/draft/v{N}.md`（N = loop 最终轮次）。
同时写 `docs/prd/{prd_id}/draft/v{N}.reasoning.md`（推理轨迹：why + alt-rejected + 证据三态；仅内部流转，deliver/harvest 不带）。
同时写 `docs/prd/{prd_id}/draft/review-log.md`（各轮 review report 存档，含阶段1独立判定钉死 + 阶段2对照）。

#### 并行专项校验（进入 PM 审阅前）

Writer-Reviewer Loop 达到 L1+ 后，启动 2 个 read-only checker，报告回流给主流程，不改 PRD：

| Skill | 维度 | 失败处理 |
|-------|------|----------|
| common/skills/jdbean-terminology-verifier | 术语一致性 / 同义词冲突 / 系统归属 | 若有 ❌ 归属错误或普通豆/营销豆混写，回 Writer 修正 |
| common/skills/jdbean-constitution-checker | 财经宪法 + CLAUDE.md 核心原则 | 若违反硬原则，回 Writer 修正；若仅来源缺失，按 source-annotation hook 补齐 |

两项通过后，才标记「可进入 Phase 2c / PM 审阅」。

---

### Phase 2c: PM 审阅迭代

1. PM 审阅 draft 最终版，纠错录入 `draft/corrections.md`
2. 重新进入 Writer-Reviewer Loop：应用纠错 → writer 修正 → reviewer 复验
3. 若仍有纠错 → 写 `draft/v{N+1}.md`，继续
4. 若纠错清零且 reviewer report 全 pass → 标注 "✅ 可进入 Phase 3 (/deliver)"

---

## 指标跟踪

| 指标 | 含义 | 目标 |
|------|------|------|
| AI-loop 轮次 | Writer-Reviewer 内部迭代次数 | ≤ 2 |
| Reviewer 发现数 | 每轮 review 的发现总数 | 逐轮递减 |
| PM 纠错数 | PM 审阅后的纠错 | 逐版递减 |
| KB 覆盖率 | PRD 业务规则中有 KB 来源的比例 | > 80% |
| 冗余追问率 | 被 Reviewer 标记为"KB 已有"的追问占比 | < 10% |

---

## 与原流程的变化对比

| 环节 | 原流程 | 新流程 |
|------|--------|--------|
| PRD 撰写 | 主 agent 一次性生成 | jdbean-prd-writer skill 正向构建 |
| 验证 | 格式/结构类 linter 检查 | jdbean-prd-reviewer skill 做 D1-D8 反向验证正确性 |
| 迭代驱动 | PM 纠错驱动 | AI 内部 loop + PM 纠错双驱动 |
| 正确性保障 | 依赖交叉验证 + PM 纠错 | Writer 正向 + Reviewer 反向 + PM 纠错 |
| 完整性保障 | jdbean-completeness-checker | Reviewer D5 遗漏检测（从 KB 出发） |
| 质量标准 | 无分层 | L0/L1/L2 分层，可机器验证 |

**保留不变**：
- Phase 3 deliver 裁剪流程不变
- 知识库不写入约束不变
- 全文业务语言约束不变

## 约束
- 此阶段不写入知识库
- 全文业务语言，每个字段有溯源标注
- Writer 和 Reviewer 读同一份知识库，但指令独立
- Reviewer 不看 Writer 的 protocol，只从 KB 事实出发
