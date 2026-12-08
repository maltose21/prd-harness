# PRD 蓝图阶段 + @reasoning 决策注释 设计方案

> 历史参考：本设计是 RealPRD 能力演进记录，不是当前业务事实源、不是当前执行指令源；若要恢复其中方案，必须先回到 `docs/superpowers/README.md` 的边界说明和当前 `commands/`、`skills/`、`hooks/`、`knowledge/` 核验。

> 日期：2026-07-09
> 范围：给 draft PRD 增加前置蓝图 + 决策点推理注释，deliver 版剥离
> 方案：轻量（模板 + Writer 指令扩展，不新建 agent/skill/command）

---

## 1. 背景与问题

PRD 是"直接结果数据"——只有结论，没有推导过程。

对照代码：代码有注释（解释为什么这么写），所以可被理解、可被优化、生成质量高。PRD 没有这层——它直接给结果，把思考方式/思维链/决策依据丢掉了。这导致两个问题：

1. **生成质量**：Writer 不写"为什么"，推理容易走不完整（跳步、早退）。
2. **后续优化/训练**：只看得到答案，看不到怎么推出来的，中间态 PRD 难做训练优化。

用户的诉求（原话意译）：像写代码一样写 PRD——先有设计文档，再实际生成，每个决策带注释写清为什么。**主要服务于生成质量**，中间态（draft）承载这层，最终简洁版（deliver）不需要。

### 探索发现（现状，决定"轻量扩展"而非"新建实体"）

- **已有部分机器**，但都不是"推导链"：
  - `[from:xxx]` 源标注（`templates/source-annotations.md`）说的是**来源 where**，不是**为什么 why**。
  - reviewer 的 `review-log.md` 说的是**审查时质疑了什么**，不是**决策时怎么推的**。
  - Writer 的 Rule 2 置信度表格（`agents/prd-writer.md`）本来就在判置信度，只是没显性落成字段。
- **@reasoning 是第三样东西**：决策本身的推导链（判类型/拆功能点/选骨架/排除某选项/为什么没追问）。
- **draft 已有前置分析章节**：§0 充分性评估、§0.5 维度分解。蓝图（§0.6）是同一序列的自然延伸，不需要新文件。
- **两个 hook 会误伤**（关键约束，见 §4）：
  - `hooks/validate-prd-write.sh`（PreWrite 硬拦截）+ `hooks/validate-prd-l0.sh`（Stop 门禁）都扫 draft 正文的技术术语。目前只豁免 §8/§9。@reasoning 的 `alt-rejected` 字段极易出现类名/透传字段，不豁免会频繁 BLOCK。

**结论**：真正要做的是 **draft 加一个前置蓝图章节 + 决策点加结构化推理注释 + hook 豁免 @reasoning + deliver 裁剪时剥离**。复用现有 Writer/模板/hook 机制，不新建 agent/command/skill（符合 CLAUDE.md 奥卡姆剃刀）。

---

## 2. 目标与非目标

### 目标（可验证成功标准）

1. draft PRD 含 §0.6 功能点蓝图（一张骨架表 + 每个拆分决策的 @reasoning）。
2. draft 正文的决策点带 @reasoning 块（5 字段：decision/why/alt-rejected/trade-off/confidence）。
3. 只注决策点，不逐条注（有判据，防噪音）。
4. deliver 版无 §0.6、无任何 @reasoning 块（裁剪规则 + L0 全文扫描双保险）。
5. 两个 hook 不因 @reasoning 内的技术术语误 BLOCK。

### 非目标（奥卡姆边界，明确不做）

- 不新建 agent（不做 blueprint-writer / reasoning-auditor）。
- 不新建 command / skill。
- 不逐字段全注（纯转录字段的 why 就是 [from:core]，再写是同义反复噪音）。
- 不给 deliver 版加推理层。
- §0.6 蓝图**不进 L0 硬门禁**（见 §5 决策记录）。

---

## 3. 核心机制

### 3.1 只注决策点（防退化闸门）

判据同代码注释：**这条推导删掉，读者/训练能否自己还原？能→不注，不能→注**。

| 注（决策点） | 不注 |
|---|---|
| 为什么判这个需求类型 | 纯转录字段（`本金=当单×比例`，why 即 [from:core]） |
| 为什么这么拆功能点 | 显然的业务规则 |
| 为什么选这个骨架 | KB 直接命中、无推导的内容 |
| 为什么排除某个"看似该做"的点 | |
| **为什么没追问**（KB 已答/宪法已定） | |
| 非唯一解方案为什么这么选（M-IMPACT 推导） | |

"为什么没做 X"这类反向决策是结果数据里最缺、训练价值最高的信号，重点注。

### 3.2 @reasoning 块结构（5 固定字段）

```
<!-- @reasoning
decision: {做了什么决策，一句话}
why: {为什么，回溯到 KB事实/宪法/BRD举例}
alt-rejected: {排除了什么看似合理的选项 + 为什么排除}
trade-off: {本次选择牺牲/保留了什么，便于 Reviewer 对抗验证}
confidence: 高/中/低（+依据）
-->
```

字段设计理由：
- `decision` + `why` = 推导本身（CoT 核心）
- `alt-rejected` = 最高训练价值字段。结果数据永远看不到"没选什么"，这是决策质量关键信号。
- `trade-off` = 暴露取舍轴，避免方案只写结论不写代价。
- `confidence` = 已有置信度体系的显性落地。

用 HTML 注释 `<!-- -->`：Markdown 渲染天然隐藏，人读正文不碍眼，机器可提取。

**放置位置**：紧贴被决策内容上方。功能点级注在 `### 3.N` 上方；功能点内细节决策（如选取规则）注在该规则上方。

### 3.3 §0.6 功能点蓝图

draft 新增章节，位置：§0.5 维度分解之后、§1 之前。Writer 先产出蓝图（只有骨架无正文）→ 再展开 §1-§10。

形态：一张表 + 每个拆分决策一个 @reasoning。

```markdown
## 0.6 功能点蓝图

| # | 功能点 | 需求类型 | 主拆分轴 | in（核心入参） | out（核心出参） |
|---|--------|---------|---------|--------------|--------------|
| 3.1 | 结算页新人推档位 | 决策类-选取型 | 场景×人群 | 订单金额+用户标 | 推荐档位 |
| 3.2 | 商详页新人推档位 | 决策类-选取型 | 场景×人群 | 商品价+用户标 | 推荐档位 |

<!-- @reasoning
decision: 拆 4 个功能点（结算/商详 × 新/老），不拆 8 个
why: 场景×人群是决策类主拆分轴；上浮vs固定是同一功能点内互斥配置，不拆 [from:draft-template 拆分原则]
alt-rejected: 按策略拆 8 个—排除，策略是配置项非独立单元
trade-off: 可读性优先，牺牲按策略逐项列举的细粒度
confidence: 高
-->
```

价值：结构性错误（漏功能点/拆错轴/判错类型）前移到"只写了一张表"时暴露，避免等 §3 全文写完才返工（最贵的后置推翻）。

---

## 4. 改动清单（5 个文件）

| # | 文件 | 改什么 |
|---|------|--------|
| 1 | `knowledge/templates/draft-template.md` | 加 §0.6 蓝图章节定义 + @reasoning 块规范（5字段、放置位置、只注决策点判据表） |
| 2 | `agents/prd-writer.md` | 加指令：先产出 §0.6 蓝图 → 再展开正文；正文决策点同步产出 @reasoning；给注/不注判据 |
| 3 | `knowledge/templates/deliver-template.md` | 裁剪规则加两条：删 §0.6、删所有 `<!-- @reasoning ... -->` 块 |
| 4 | `hooks/validate-prd-write.sh` | strip `<!-- @reasoning ... -->` 再查技术术语 |
| 5 | `hooks/validate-prd-l0.sh` | 同上 strip；§0.6 不进 L0-1 硬门禁 |

### 4.1 hook 修改细节（关键）

两个脚本都在提取 body 后、grep 技术术语前，先删除 @reasoning 块。按 `<!-- @reasoning` 到 `-->` 的行区间 skip：

```awk
/<!-- @reasoning/{skip=1}
skip{if(/-->/){skip=0}; next}
{print}
```

叠加方式（实现细节，plan 阶段定）：`validate-prd-write.sh` 现无 §8/§9 awk（它扫全文），直接在 `content=$(cat)` 后加一道 @reasoning strip 管道即可；`validate-prd-l0.sh` 已有 §8/§9 skip 的 awk 块，把上面两行并入那个 awk（同一 skip 变量复用）或串联第二个 awk 都可。

### 4.2 deliver 剥离双保险

- **主保险**：deliver-template 裁剪规则显式删 §0.6 + @reasoning 块，Writer 执行裁剪时移除。
- **兜底保险**：`validate-prd-l0.sh` 对 deliver/final.md 是**全文扫描**技术术语（不豁免任何区）。万一 @reasoning 泄漏到 deliver，其中的类名会被 L0 门禁自动抓出并 BLOCK。无需额外加校验。

---

## 5. 决策记录（关键选择 + 理由）

| 决策 | 选择 | 理由 |
|------|------|------|
| 设计文档形态 | 新增 §0.6 蓝图阶段 | 结构性错误前置暴露；draft 已有 §0/§0.5 前置分析，自然延伸 |
| 注释捕捉什么 | 只注决策点，不逐条 | 逐条全注=同义反复噪音，撞"拒绝车轱辘话"；决策点才是思维链 |
| 注释形态 | 结构化 5 字段 | 用户要服务训练，机器可提取是真实考量；补 `trade-off` 暴露取舍轴，减少 Reviewer 被结论带偏 |
| 谁写、何时写 | Writer 写正文时同步产出 | 决策当下理由最新鲜；写 why 倒逼推理严谨=提升质量（本质目的） |
| 改动深度 | 轻量（模板+指令） | 奥卡姆剃刀，不新建 agent/skill |
| §0.6 进硬门禁？ | 不进 | 蓝图是流程前置检查，非可机器验证的质量红线；硬卡违背"section存在性才硬门禁、语义留给agent"的现有哲学；deliver 泄漏已有 L0 兜底 |

---

## 6. 验证方式

1. **正向**：跑一个含多功能点的 draft，确认 §0.6 蓝图先出、决策点有 @reasoning、纯转录字段无 @reasoning（不过度注）。
2. **hook 不误伤**：@reasoning 里故意放"透传"类词，确认 PreWrite 不 BLOCK。
3. **deliver 剥离**：从该 draft 跑 /deliver，确认 final.md 无 §0.6、无 @reasoning。
4. **兜底**：手动往 deliver 塞一个含类名的 @reasoning，确认 L0 门禁 BLOCK。
