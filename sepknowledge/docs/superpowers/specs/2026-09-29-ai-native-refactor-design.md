# sepknowledge AI Native 重构设计（对齐部门 2026-09 标准）

> 依据：桌面《AI Native 落地&实践》（部门培训，W38）+《评测方法地图》+ 团队 jdknowledge/realprd 已落地的 build-card-index 实践 + 本仓 2026-09-03 检索设计研究。
> 性质：施工设计。基线 tests/run-all.sh = 19 suites / 0 failed（本次会话先修复了 3 处测试滞后于 09-14 hook 行为变更的失败，恢复基线后再动工）。

- 日期：2026-09-29
- 范围：知识库结构（卡片化 + 索引）、知识加载（渐进式披露 L0/L1/L2）、skill spec-kit 化约束补强、评测组合落位。不重写知识内容本身。

---

## 一、目标与非目标

**目标**：
1. 知识库从「大段 Markdown 表格」升级为「带机器可读元数据的知识卡片体系」——每卡有 id/type/tags/summary/confidence/source_refs，双语言（业务语言给 RAG 式语义匹配 + 代码字段给 grep 反查）。
2. 知识加载从「整文件全量加载」升级为「L0 索引 → L1 按需节级加载 → L2 沿 related/code_refs 展开」的渐进式披露，对齐部门《落地&实践》§2.3.1 和团队 cards.json 实践。
3. 每次知识加载留痕（命中了什么、依据是什么），对齐 spec-kit 的 retrieval-hits.md 要求。
4. 建立评测组合的落位：Schema 自动校验（方法九）+ 证据反查（方法三）已有雏形，补齐「知识卡片 schema 校验」入 run-all。

**非目标**：
- 不推倒重写知识内容——现有 12602 行知识是资产，只加元数据层，不改动语义。
- 不引入向量库/embedding——本仓规模（1.5万行知识）+ 需要新鲜度管理，按 09-03 研究结论走「索引反查 + agentic 现搜」路线。
- 不新建硬闸 hook——按 gate-design-principles，schema 校验是客观结构检查（可 grep/可数），进测试不进 exit-2 拦截链。

---

## 二、设计决策与理由

### 2.1 卡片化采用「节级锚点索引」而非「拆散成独立卡片文件」

**决策**：保持 domains/finance/knowledge/*.md、applications/*/knowledge/*.md 现有文件结构不动，新建 `knowledge/_index/cards.json` 作为派生索引——每个规则行/术语行/章节头作为一个卡片条目，带精确 line/end_line 范围。

**理由**：
- 部门文档要求「每张卡片只回答一个稳定问题」「卡片是最小按需加载单元」——L1 按节 Read 已满足这个语义，不必物理拆文件。
- 团队 jdknowledge（839 卡）/realprd（284 卡）都采用这个模式，对齐团队习惯。
- 拆散成独立文件会破坏现有大量 grep 锚点（skill/测试/pack-consistency 里几十处引用现有路径+章节名），改动面不可控（违 Karpathy 手术原则）。
- 索引是**派生物**（build 脚本可随时重建），知识本体仍单文件可人读——「让人看得懂，也让 AI 找得准」。

**代价**：frontmatter 只在文件级，行级元数据（置信度、last_verified）用表格列已有值，索引从表格列抽取。

### 2.2 索引 schema（对齐 jdknowledge，字段微调）

```json
{
  "schema_version": 1,
  "generated_at": "2026-09-29T10:00:00",
  "count": N,
  "cards": [
    {
      "id": "finance-R001",            // {domain}-{类型前缀}{编号}
      "domain": "finance",             // finance / exchange / ware-stock / point-pay
      "type": "rule",                  // rule / term / principle / section / case / risk
      "path": "domains/finance/knowledge/business-rules.md",
      "anchor": "兑换规则",             // 所在节标题
      "line": 12, "end_line": 12,     // 精确行范围，L1 按此 Read
      "title": "兑换请求必须幂等",
      "tags": ["兑换", "幂等", "requestId"],
      "summary": "相同requestId重复请求返回已有兑换单",
      "confidence": "code_verified",   // code_verified / learned / product / to_confirm
      "code_anchor": "ExchangeOrderDomainService.submitExchange",  // grep 通道
      "arch": "fin-point-mall",        // 系统归属（jd-sep/fin-point-mall/both/multi）
      "last_verified": "2026-06-09",
      "related": ["finance-R002"]      // L2 展开指针（从 graph.md 抽取）
    }
  ]
}
```

**双语言通道**（部门文档 §2.2 结论）：业务关键词（title/tags/summary/anchor/domain）是 RAG 通道；`--anchor` 代码符号（code_anchor）是 grep 通道。

### 2.3 加载流程改造（sep-knowledge-loader）

现有流程第 0-12 步保留（新鲜度状态表、固定必加载清单、模块关键词路由——它们是 L1 该不该无条件给层的「固定清单」，09-03 研究确认这层要的就是绝不漏），**在第 5/6 步之间插入 L0 索引查询**：

```
现有: 0 新鲜度 → 1 system-overview → 2 learned-rules → 3/4 模块路由 → 5 加载模块 → 6 术语 → ...
新增: 模块路由后 → L0: 读 cards.json 按查询词匹配 → L1: 命中条目按 line/end_line Read（不整文件）→ L2: 沿 related/code_refs 按需展开
降级: cards.json 缺失/损坏/无命中 → 回退整文件加载（现有行为，不阻塞）
```

关键点：
- **只在现有整文件加载前做「收窄」**，不改变「该加载什么」的判断（那是关键词表+固定清单的职责，保持不变）。
- L0 查询工具：`hooks/query-cards.sh`（对齐 jdknowledge，命令行环境直接跑；loader skill 里写明 agent 可用 Read+Grep 替代）。
- 命中留痕：loader 输出模板（template.md）加「L0 命中清单」节——命中卡 id/行范围/命中词，对齐 spec-kit retrieval-hits 要求。

### 2.4 spec-kit 八问覆盖度补强（skill 层）

部门文档要求 skill 回答八问：触发场景/输入/步骤/何时查哪类知识/什么必须停下问人/输出物/怎么检查合格/过程产物在哪。

现状盘点：25 个 skill 大多已有 1-6（frontmatter description + when_to_use + 流程步骤），**普遍缺 7（验收标准）落位到可执行检查、8（过程产物+纠偏记录位置）**。

改动（最小化）：
- **不逐个 skill 大改**。只给 pipeline 主 skill（sep-extract-pipeline / sep-draft-pipeline / sep-deliver-pipeline）补「过程产物清单」节——实际上已有 v{N}.md/review-report 留痕，补一段明示「本 skill 过程产物落哪里」即可。
- 评测方法落位见 §2.5。

### 2.5 评测组合落位（评测方法地图）

部门推荐组合 = Schema 自动校验 + 证据反查 + 抽样人工质检 + 小金标 + 历史回放。现状 vs 落位：

| 方法 | 现状 | 本次落位 |
|---|---|---|
| 方法九 Schema 校验 | 无 | 新增 `tests/test-card-index-consistency.sh`：cards.json 与知识文件双向一致性（索引条目行范围有效、id 不重复、build 脚本可重跑无 diff） |
| 方法三 证据反查 | 已有（溯源标注 PostToolUse 检查、confidence 列） | 不动 |
| 方法二 抽样质检 | 已有（Reviewer 独立验证体系） | 不动 |
| 方法七 历史回放 | 已有（sep-prd-metrics repeat_error/quality） | 不动 |
| 方法一 小金标 | 部分（fixtures 是玩具样本，08-12 已有教训） | 不动（玩具 fixture 问题已有 F1.5 教训在案） |

### 2.6 命名与目录

- `hooks/build-card-index.sh` + `hooks/query-cards.sh` 放 `common/hooks/`（对齐现有 hooks 布局；团队仓在根 hooks/，本仓 hooks 都在 common/hooks/）。
- 索引产物 `domains/finance/knowledge/_index/cards.json`（知识在哪层索引就在哪层，finance 知识的派生物放 finance 下）。

---

## 三、实施步骤（依 Karpathy 原则最小化）

1. **build-card-index.sh**：扫描 domains/finance/knowledge/*.md（business-rules/glossary/cross-module-rules/constitution/requirement-judgment-cases）+ applications/*/knowledge/*.md，抽取规则行（\| Rxxx |）术语行（表格行）章节锚点，生成 cards.json。行号对齐规则：**从 1 开始数，含标题行**（与 Read 的 offset/limit 语义一致）。
2. **query-cards.sh**：关键词 AND 匹配 + --id/--anchor/--domain 通道，输出 TSV（path/line/end_line/id/title）。
3. **sep-knowledge-loader SKILL.md + template.md**：插入 L0/L1/L2 流程与降级规则、输出模板加命中留痕节。
4. **tests/test-card-index-consistency.sh**：schema 校验 + 双向一致性 + 重跑幂等。挂进 run-all.sh。
5. **CLAUDE.md 引用索引**：加 _index/cards.json + query-cards 行。
6. **三个 pipeline skill 补「过程产物」一段**（spec-kit 第8问）。

## 四、验收标准（可执行）

- [ ] cards.json 生成，count > 200（现有规则行 R001-R083 + 术语 60+ + constitution C1-C4 + 模块规则）
- [ ] `bash hooks/query-cards.sh 幂等` 命中 R001 等；`--anchor submitExchange` 命中同卡（双通道验证）
- [ ] 重跑 build 脚本 diff 为空（幂等）
- [ ] test-card-index-consistency 过：行范围有效（end_line ≤ 文件行数、标题与实际行内容一致抽查）、id 唯一
- [ ] run-all.sh 19+1 suites / 0 failed
- [ ] loader SKILL.md 含 L0/L1/L2 + 降级 + 留痕措辞；pack-consistency 对应断言更新（若其检查 loader 内容）
- [ ] CLAUDE.md 索引更新

## 五、风险与对策

- **行号漂移**：知识文件被编辑后 cards.json 过期 → 测试里做「build 重跑无 diff」断言 + kb-status 登记索引 last_generated；钩子不强制（按 gate-principles，派生索引过期不拦写入，靠测试+纪律）。
- **关键词路由静默失败**（09-03 研究已指出）：L0 无命中时 loader 必须显式输出「未命中索引，回退整文件」而非静默——写进 skill。
- **测试滞后再次发生**：本次先修的 3 处失败就是测试没跟上 09-14 hook 变更。build 索引的 schema 变更时同步改 test-card-index-consistency，把「schema 变更→测试同步」写进 build 脚本头注释。
