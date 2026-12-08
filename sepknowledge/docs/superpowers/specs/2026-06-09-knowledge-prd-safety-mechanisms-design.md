# 知识库安全 & PRD 准确性保障机制设计

> 适用项目：sepknowledge / jdknowledge / realprd
> 日期：2026-06-09
> 状态：待实施
> 同步策略：sepknowledge 先试点每波 → 验证后同步 jdknowledge / realprd

---

## 背景

三个项目已具备完整的保障体系（4 hooks + 4 rules + ~6 agents + ~6 skills + 7 meta files），但存在以下系统性 gaps：

1. **hooks 全是 prompt 类型** — Claude 自审自，遵守率 ~70%，不是硬拦截
2. **没有自动化矛盾检测** — conflicts.md 存在但手动维护，三个项目都是空的
3. **知识新鲜度没接入 SessionStart** — freshness.yaml 有完整 TTL 定义但没被读取
4. **没有 PostToolUse 反馈注入** — PRD 写入后不会立即告知缺失项
5. **溯源标注只查格式不查内容** — `[from:业务规则库]` 但 business-rules.md 里没有这条规则也不报错
6. **没有并行验证子 agent** — 串行 2 维验证，同一上下文有实现偏见
7. **learned-rules 三个项目都是空的** — PM 纠正停留在 memory，不会自动沉淀

## 方案：渐进式三波补齐

---

## Wave 1 — 硬拦截 + 反馈注入

> ROI 最高，改动集中在 hooks.json 层面，不影响现有 skills/agents/commands

### 1.1 PreToolUse/Write 硬拦截（prompt → command）

**变更**：将现有 PreToolUse Write hook 从 `prompt` 类型改为 `command` 类型。

**新增文件**：`hooks/validate-prd-write.sh`

**脚本逻辑**：
- 仅拦截 `docs/prd/*/output.md` 的写入，其他文件直接 exit 0
- 用 grep 检测违禁模式，匹配任一即 exit 2 + stderr 输出违规行号

**检测项**：

| 检查项 | grep 模式 | 触发条件 |
|--------|----------|---------|
| Java 类名/方法名 | `[A-Z][a-z]+Service\|Strategy\|Controller\|DAO\|DO\b` | 匹配 = block |
| HTTP 状态码 | `\b(200\|400\|401\|403\|404\|500)\b` | 匹配 = block |
| 数据库表名 | `\b[a-z_]+_(order\|account\|record\|log\|config)\b` + 项目特定表名 | 匹配 = block |
| 接口路径 | `/api/\|/rpc/\|HTTP\s+(GET\|POST\|PUT\|DELETE)` | 匹配 = block |

**退出码**：exit 0 = 通过，exit 2 = 硬拦截

**作用范围**：仅 PRD 输出文件，非 PRD 文件全部放行

**三项目差异**：grep 模式相同，各项目可追加项目特有禁词（如 sepknowledge 追加 `ExchangeStrategy`、jdknowledge 追加 `BeanWriteService`）

### 1.2 PostToolUse/Write 反馈注入（新增 hook）

**变更**：hooks.json 新增 PostToolUse Write hook，`prompt` 类型。

**触发条件**：写入 `docs/prd/*/output.md` 后。

**prompt 指令**：
1. 读取刚写入的 PRD 文件
2. 识别所有业务规则、边界条件、异常场景行
3. 检查每行是否有 `[from:xxx]` 或 `⚠️ [需确认:产品]`
4. 生成反馈注入："第 42、78、103 行缺少溯源标注"
5. 永远 exit 0（不拦截，只通过 additionalContext 反馈）

**为什么用 prompt 不用 command**：溯源标注检查需要理解上下文语义（区分"业务规则行"和"普通描述行"），纯 grep 无法做到。

### 1.3 Stop hook 升级（prompt → agent）

**变更**：将现有 Stop hook 从 `prompt` 类型改为 `agent` 类型。

**触发条件**：本次会话中写入过 `docs/prd/*/output.md`。

**agent 执行流程**：
1. 读取本次生成的 PRD 文件
2. 读取 `knowledge/domain/constitution.md` 全量原则
3. 读取 `knowledge/modules/global.md` "不可违反原则" 章节
4. 逐条检查宪法原则是否被违反
5. 检查溯源标注完整性（格式级）
6. 有未通过项 → exit 2 阻止收工，输出未通过项列表
7. 全部通过 → exit 0 + additionalContext "✅ 宪法验证通过"

**工具限制**：Read, Grep only

**安全阀**：Claude Code 内置 —— 连续 8 次 exit 2 后自动放行

### 1.4 SessionStart 新鲜度告警（增强现有 hook）

**变更**：在现有 SessionStart hook 的 prompt 中追加新鲜度检查指令。

**新增检查步骤**：
1. 读取 `knowledge/_meta/freshness.yaml` 获取 TTL 规则
2. 读取 `knowledge/index.md` 获取每个知识源的 `last_update`
3. 计算是否超过 TTL
4. 存在 stale/expired 条目 → 注入警告："⚠️ 以下知识源已过期：{列表}。建议先运行 /ground-check"
5. 保留现有功能（`[AI提取]` 未确认条目扫描）

**不需要新文件**：直接修改 hooks.json 中 SessionStart 的 prompt 内容。

---

## Wave 2 — 知识库安全

> 知识库从"格式正确"升级为"内容正确"

### 2.1 Pre-ingestion 矛盾检测 agent（新增）

**新增文件**：`agents/contradiction-detector.md`

**触发方式**：通过 PreToolUse/Write hook（`agent` 类型）接入。

**触发路径**：
- `knowledge/modules/*.md`
- `knowledge/domain/business-rules.md`
- `knowledge/domain/constitution.md`

**agent 执行流程**：
1. 提取待写入内容中的所有业务规则/原则（逐条分解）
2. 读取目标文件的现有内容
3. 读取 `knowledge/domain/business-rules.md` 全量规则
4. 读取 `knowledge/domain/constitution.md` 宪法原则
5. 对每条新规则做语义级矛盾检测：
   - 直接矛盾（A 说"必须"，B 说"禁止"同一事项）
   - 隐含冲突（A 的前提与 B 的结论不兼容）
   - 覆盖冲突（新规则范围包含旧规则但结论不同）
6. 发现矛盾 → 输出冲突对 + 建议处理，exit 2 阻止写入
7. 无矛盾 → exit 0 放行
8. 所有检出矛盾追加到 `knowledge/_meta/conflicts.md`

**工具限制**：Read, Grep only（纯验证不修改）

### 2.2 溯源内容级验证（source-annotator 升级）

**变更**：升级现有 `agents/source-annotator.md`，新增"内容回查"章节。

**新增检查逻辑**：

| 溯源类型 | 验证方式 | 结果 |
|---------|---------|------|
| `[from:业务规则库]` | Grep business-rules.md 确认语义匹配 | Match / No Match |
| `[from:术语表]` | Grep glossary.md 确认术语存在 | Match / No Match |
| `[from:宪法]` | Grep constitution.md 确认原则存在 | Match / No Match |
| `[from:learned-rules]` | Grep learned-rules.md 确认规则存在 | Match / No Match |
| `[from:*代码]` | 读取对应 code-context/ 目录确认描述 | Match / Weak Match / No Match |
| `[from:PM确认]` / `[from:会议纪要]` | 无法自动验证 | Skip |

**验证结果分级**：
- **Match** — 源文件中找到匹配内容
- **Weak Match** — 源文件有相关但不完全一致的内容，输出偏差说明
- **No Match** — 源文件中找不到 → 标记 `⚠️ [溯源存疑]`
- **Skip** — 人工来源，跳过自动验证

**输出**：在 source-annotator 原有报告末尾追加"内容级验证"章节。

### 2.3 知识图谱一致性检查（ground-check 升级）

**变更**：升级现有 `skills/ground-check/SKILL.md`，新增第 5 维度"图谱一致性"。

**新增检查项**：

| 检查项 | 实现 | 严重级 |
|--------|------|--------|
| Dangling nodes | graph.md 引用的 rule ID 在 business-rules.md 中不存在 | Error |
| Orphan rules | business-rules.md 中的规则在 graph.md 中没有关联 | Warning |
| Broken code links | graph.md 引用的 CODE-xxx 在 code-context/ 目录中不存在 | Error |
| Stale mappings | graph.md 中 `[代码验证]` 的映射但 freshness 状态 expired | Warning |
| Constitution coverage | constitution.md 原则在 graph.md 中没有关联到任何 business rule | Warning |

**输出**：ground-check 健康报告新增"图谱一致性"评分维度（10 分制），总分从 4 维变 5 维。

---

## Wave 3 — 并行验证 + 自演化

> PRD 从 2 维验证升级为 5 维验证，规则系统自我演化

### 3.1 PRD 并行验证子 agent（新增）

**新增文件**：
- `agents/terminology-verifier.md`
- `agents/completeness-checker.md`
- `agents/language-compliance.md`

**调用方式**：prd-pipeline Phase 3 末尾，`parallel()` 同时启动三个 agent。

| Agent | 维度 | 检查内容 | 工具 |
|-------|------|---------|------|
| `terminology-verifier` | 术语一致性 | 每个术语与 glossary.md 一致；无同义词混用；术语归属系统正确 | Read, Grep |
| `completeness-checker` | 完整性 | 9 章节全部存在且非空；功能点有验收标准；边界/异常非空；待确认已路由 | Read, Grep |
| `language-compliance` | 语言合规 | 零技术词汇，覆盖软性技术表达（"调用链路"、"异步回调"、"降级兜底"等） | Read, Grep |

**与现有 agent 的关系**：
- constitution-checker 保留（宪法原则 + 架构合规）
- source-annotator 保留（Wave 2 已升级）
- 新增 3 个 agent 覆盖盲区

**总验证维度**：2 → 5（宪法合规、溯源完整性、术语一致性、章节完整性、语言合规）

### 3.2 Rule Graduation 自演化（新增 skill）

**新增文件**：`skills/rule-graduation/SKILL.md`

**四级晋升路径**：

```
auto-memory（memory 目录记录）
  ↓ 同类纠正出现 2 次
learned-rules.md（知识库沉淀）
  ↓ 同条规则被引用 3+ 次
rules/*.local.md（文件级强制规则）
  ↓ 影响全局 + PM 确认
CLAUDE.md（项目级不可违反原则）
```

**触发时机**：
- `/learn` 执行时：自动检查是否有 learned rule 达到晋升条件
- Stop hook：本次 PM 做了纠正且 memory 中已有同类记录 → 建议 `/learn`

**晋升检查逻辑**：
- memory → learned-rules：/learn 写入时扫描 memory 目录同类记录计数
- learned-rules → rules/：/learn 写入时检查 graph.md 引用计数 ≥ 3
- rules/ → CLAUDE.md：仅 PM 主动确认

**关键约束**：每级晋升都需 PM 确认。agent 负责"发现并建议"，PM 做最终决定。

### 3.3 /goal 持续验证条件（接入）

**变更**：在 prd-pipeline 和 knowledge-harvest 的 SKILL.md 中新增 goal 定义。

**/prd 期间 goal**：
> "PRD 输出中不含任何 Java 类名、方法名、HTTP 状态码、数据库表名。每条业务规则有 [from:xxx] 溯源标注或 ⚠️ [需确认:产品] 标记。"

**/harvest 期间 goal**：
> "每条待写入知识条目有来源标注和置信度。不存在与 business-rules.md 现有规则的直接矛盾。"

**实现方式**：skill Phase 0 设定 goal，Phase 结束自动清除。goal evaluator 在独立上下文运行。

---

## 实施清单

### Wave 1（立即可做）

| # | 改动 | 文件 | 类型 |
|---|------|------|------|
| 1.1 | PreToolUse/Write prompt → command | `hooks/hooks.json` + 新增 `hooks/validate-prd-write.sh` | 修改 + 新增 |
| 1.2 | PostToolUse/Write 反馈注入 | `hooks/hooks.json` 新增条目 | 修改 |
| 1.3 | Stop hook prompt → agent | `hooks/hooks.json` 修改条目 | 修改 |
| 1.4 | SessionStart 新鲜度告警 | `hooks/hooks.json` 修改条目 | 修改 |

### Wave 2（Wave 1 验证后）

| # | 改动 | 文件 | 类型 |
|---|------|------|------|
| 2.1 | 矛盾检测 agent + hook | 新增 `agents/contradiction-detector.md` + `hooks/hooks.json` 新增条目 | 新增 + 修改 |
| 2.2 | 溯源内容级验证 | 修改 `agents/source-annotator.md` | 修改 |
| 2.3 | 图谱一致性检查 | 修改 `skills/ground-check/SKILL.md` | 修改 |

### Wave 3（Wave 2 验证后）

| # | 改动 | 文件 | 类型 |
|---|------|------|------|
| 3.1 | 并行验证子 agent | 新增 `agents/terminology-verifier.md` + `agents/completeness-checker.md` + `agents/language-compliance.md`，修改 `skills/prd-pipeline/SKILL.md` | 新增 + 修改 |
| 3.2 | Rule graduation | 新增 `skills/rule-graduation/SKILL.md`，修改 `/learn` 命令 | 新增 + 修改 |
| 3.3 | /goal 持续验证 | 修改 `skills/prd-pipeline/SKILL.md` + `skills/knowledge-harvest/SKILL.md` | 修改 |

### 三项目同步

- sepknowledge 先试点每波所有改动
- 验证通过后，jdknowledge 和 realprd 复制同步
- 各项目差异点：禁词表（项目特有类名/表名）、knowledge 路径、constitution 内容

---

## 参考来源

| 来源 | 用途 |
|------|------|
| [Claude Code Hooks 官方文档](https://code.claude.com/docs/en/hooks) | command/agent/prompt 类型、exit code 语义、PostToolUse 反馈注入 |
| [Claude Code Skills 官方文档](https://code.claude.com/docs/en/skills) | 动态上下文注入、skill 内 hook |
| [Claude Code Subagents 官方文档](https://code.claude.com/docs/en/sub-agents) | 独立上下文验证、工具限制 |
| [Claude Code Best Practices](https://code.claude.com/docs/en/best-practices) | adversarial review、/goal 机制 |
| [datarootsio/knowledgebase_guardian](https://github.com/datarootsio/knowledgebase_guardian) | 矛盾检测架构模式 |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | self-improving-agent rule graduation 模式 |
| [9-Subagent Review Pattern](https://hamy.xyz/blog/2026-02_code-reviews-claude-subagents) | 并行独立验证模式 |
| [Knowledge Conflicts Survey (EMNLP 2024)](https://github.com/pillowsofwind/Knowledge-Conflicts-Survey) | 知识矛盾检测学术基础 |
| [SemanticCite (arxiv 2511.16198)](https://arxiv.org/html/2511.16198v1) | citation 内容级验证模式 |
