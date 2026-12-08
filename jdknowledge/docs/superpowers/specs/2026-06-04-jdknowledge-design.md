# 京豆知识库系统设计

> 日期：2026-06-04
> 状态：v1 初版
> 目标：构建京豆业务知识库 Claude Code Plugin，支持业务问答 + PRD 产出，面向 PM 使用

---

## 1. 系统定位

京豆知识库是一个 Claude Code Plugin，为京豆业务线的产品经理提供：

1. **业务问答**：基于结构化知识库 + codegraph 实时代码分析，准确回答京豆业务问题
2. **PRD 产出**：从需求描述到完整 PRD 的四阶段管道（参考 realprd 验证过的架构）
3. **影响面分析**：给定变更点，沿知识关联图追溯所有影响面

核心原则：**准确性（三角验证 + 溯源链）、可用性（问即答 + 渐进式深入）、自动进化（用即沉淀 + 代码驱动刷新）**。

---

## 2. 代码库画像

| 代码库 | 定位 | 核心能力 | 规模 |
|--------|------|---------|------|
| jifen-soa | 积分核心 SOA 引擎 | 京豆收入/消费/余额/明细/过期/回滚/积分池 | 1115 文件 |
| marketingbeans | 京豆台账系统 | 营销京豆余额查询/交易明细/过期处理/冲销 | 532 文件 |
| pop-bean | POP 商家京豆服务 | 商家账户/发放计划/发送/回收/服务费 | 416 文件 |
| pop-bean-man | POP 京豆运维后台 | 接入审批/网关管理/计划管理/接口测试 | 140 文件 |

代码库存放在项目外部 `~/jd-repos/`，plugin 通过 codegraph 索引指向。

---

## 3. 知识库架构

### 3.1 目录结构

```
jdknowledge/
├── .claude-plugin/plugin.json
├── CLAUDE.md
├── knowledge/
│   ├── index.md                        # 知识源状态总表
│   ├── architecture.md                 # 4 库架构关系 + 数据流
│   ├── _meta/                          # 元数据（进化引擎）
│   │   ├── freshness.yaml              # 保鲜状态机
│   │   ├── source-registry.yaml        # 来源可信度分级
│   │   ├── relation-types.yaml         # 关系类型定义
│   │   ├── graph.md                    # 关联图索引（自动生成）
│   │   ├── conflicts.md               # 矛盾检测结果
│   │   ├── gaps.md                     # 知识缺口追踪
│   │   └── evolution-log.md            # 进化日志
│   ├── modules/                        # 产品认知（按业务能力）
│   │   ├── global.md                   # 京豆全局认知
│   │   ├── income.md                   # 京豆发放/收入
│   │   ├── consume.md                  # 京豆消费/抵扣
│   │   ├── balance.md                  # 余额/过期/台账
│   │   ├── pop-bean.md                 # POP 商家京豆
│   │   └── activity.md                 # 活动/营销京豆
│   ├── domain/                         # 领域知识
│   │   ├── glossary.md                 # 术语表
│   │   ├── business-rules.md           # 业务规则库（带 ID）
│   │   ├── constitution.md             # 京豆业务宪法
│   │   └── learned-rules.md            # PM 纠正沉淀
│   ├── code-context/                   # codegraph 产物（按能力对齐 modules）
│   │   ├── index.md                    # 跨库全景 + commit hash
│   │   ├── income.md                   # 发放相关代码知识
│   │   ├── consume.md                  # 消费相关代码知识
│   │   ├── balance.md                  # 台账相关代码知识
│   │   └── pop-bean.md                 # POP 相关代码知识
│   ├── templates/
│   │   ├── prd-template.md             # PRD 输出模板
│   │   └── source-annotations.md       # 溯源标注规范
│   ├── prd-archive/                    # 历史 PRD
│   └── meetings/                       # 会议纪要
├── commands/                           # /ask, /prd, /impact, /distill, /refresh, /ground-check
├── agents/                             # 见 §5
├── skills/                             # 见 §6
├── hooks/                              # 见 §7
├── rules/                              # 输出规则
└── docs/
    ├── prd/                            # PRD 产出
    └── superpowers/
```

### 3.2 知识层级模型

```
Layer 4: PRD 产出层      — 面向评审的完整 PRD 文档
Layer 3: 业务规则层      — 经 PM 确认的硬规则，带 ID 引用
Layer 2: 产品认知层      — 模块级业务理解（modules/）
Layer 1: 代码实现层      — codegraph 分析产物（code-context/）
Layer 0: 原始代码        — 4 个代码仓库 + codegraph 实时查询
```

层级之间通过统一 ID 体系双向关联。

---

## 4. 统一标识与关联体系

### 4.1 ID 命名规则

| 类型 | 前缀 | 示例 |
|------|------|------|
| 业务规则 | BR- | BR-INC-001（发放类第1条）|
| 模块知识 | MOD- | MOD-income |
| 代码节点 | CODE- | CODE-JIFEN-IncomeJfDomainService |
| PRD | PRD- | PRD-2026-003 |
| 会议 | MTG- | MTG-2026-0415 |
| 宪法条目 | CONST- | CONST-001 |
| 学习规则 | LR- | LR-005 |

### 4.2 关系类型

```yaml
relations:
  # 因果
  caused_by: "A 因为 B 存在"
  constrains: "A 约束了 B 的行为"
  overrides: "A 在特定条件下覆盖 B"
  # 实现
  implemented_by: "业务规则 → 代码实现"
  implements: "代码 → 业务规则"
  # 来源
  derived_from: "知识从何而来"
  confirmed_by: "谁在什么时候确认"
  invalidated_by: "被什么推翻"
  # 组合
  depends_on: "A 依赖 B"
  part_of: "A 是 B 的子项"
  conflicts_with: "A 与 B 矛盾"
```

### 4.3 溯源标注规范

每条知识条目必须携带 provenance block：

```markdown
- **来源**：[代码分析 | 会议纪要 | PM口述 | PRD | 竞品]
- **提取方式**：[AI推断 | 人工录入 | codegraph分析]
- **原始指针**：[文件路径 / commit hash / 会议日期]
- **确认人**：[PM姓名]
- **确认时间**：[绝对日期]
- **关联代码 commit**：[hash]
- **保鲜期**：[天数]
- **置信度**：[confirmed | code_backed | inferred | stale]
```

### 4.4 三角验证规则

```
业务规则（PM确认）  +  代码实现（codegraph验证）  +  历史决策（来源可追溯）
```

- 三角一致 → `[已确认]` 直接应用
- 两角吻合 → `[高置信]` 可输出但标注来源
- 只有一角 → `⚠️ [需验证]` 不作为确定性输出

---

## 5. Plugin 组件设计

### 5.1 Commands（6 个）

| 命令 | 用途 | 核心行为 |
|------|------|---------|
| /ask | 京豆业务问答 | 从知识库检索 → 快速回答 → 可选深入（codegraph） |
| /prd | 需求 → PRD | 四阶段管道：IDENTIFY → EXTRACT → GROUND → STRUCTURE |
| /impact | 影响面分析 | codegraph 追踪调用链 + 关联图追溯业务规则 |
| /distill | 知识蒸馏 | 从材料中提取产品知识 → PM审核 → 写入 |
| /refresh | 代码同步 | git pull → re-index → stale检测 → 变更报告 |
| /ground-check | 知识库健康检查 | 悬空引用/矛盾/过期/coverage检查 |

### 5.2 Agents（6 个）

| Agent | 职责 |
|-------|------|
| knowledge-loader | 根据问题自动判断加载哪些 knowledge 文件 |
| question-router | 追问路由（[产品]/[业务]/[研发]）|
| code-verifier | 用 codegraph 验证业务规则是否有代码支撑 |
| graph-builder | 维护关联图，检测悬空引用和矛盾 |
| source-annotator | PRD 输出时自动添加溯源标注 |
| distill-extractor | 从原始材料中按模板提取知识 |

### 5.3 Skills（5 个）

| Skill | 触发场景 |
|-------|---------|
| prd-pipeline | /prd 命令启动时，四阶段执行指引 |
| knowledge-distill | /distill 命令，蒸馏流程 |
| impact-analysis | /impact 命令，影响面追踪 |
| provenance-check | PRD 输出前，三角验证 |
| auto-evolve | 对话结束后，知识沉淀提议 |

### 5.4 Hooks（4 个）

| Hook | 触发 | 行为 |
|------|------|------|
| SessionStart | 会话开始 | 扫描 freshness.yaml，提醒过期知识 |
| PostWrite(prd) | PRD 文件写入 | 格式校验 + 溯源完整性检查 |
| PostConversation | /ask 或 /prd 结束 | 提取新知识 → 提议写入 → 记录 gap |
| PostEdit(knowledge) | 知识库文件编辑 | 格式校验 + 更新关联图 |

### 5.5 Rules（4 个）

| Rule | 约束 |
|------|------|
| prd-output-format | PRD 必须使用业务语言，无代码 |
| source-annotation | 每条结论必须有溯源 |
| knowledge-format | 知识文件必须带 provenance block |
| no-hallucination | 无来源的信息标记为 ⚠️ 而非直接输出 |

---

## 6. codegraph 集成设计

### 6.1 双模式运行

**静态索引**（知识蒸馏时）：
- 对 4 个代码库运行 codegraph 分析
- 产出按业务能力组织的 code-context/*.md 文件
- 记录关联的 git commit hash

**实时查询**（MCP server）：
- 配置在 `.claude/settings.json` 的 mcpServers 中
- PRD Phase 2（GROUND）阶段实时调用：
  - `codegraph_explore`：结构性问题解答
  - `codegraph_callers`/`codegraph_callees`：调用链追踪
  - `codegraph_impact`：变更影响面分析
  - `codegraph_search`：符号定位

### 6.2 索引配置

```json
// .codegraph/config.json
{
  "projects": [
    {"name": "jifen-soa", "path": "~/jd-repos/jifen-soa"},
    {"name": "marketingbeans", "path": "~/jd-repos/marketingbeans"},
    {"name": "pop-bean", "path": "~/jd-repos/pop-bean"},
    {"name": "pop-bean-man", "path": "~/jd-repos/pop-bean-man"}
  ],
  "crossProjectRefs": true
}
```

### 6.3 代码知识与业务知识对齐

code-context/ 文件结构与 modules/ 一一对齐：

```
modules/income.md      ← 业务视角："京豆发放是什么、规则、边界"
    ↕ 双向链接
code-context/income.md ← 代码视角："发放代码在哪、调用链、接口签名"
```

每个 code-context 文件包含：
1. 涉及的代码入口（跨库聚合）
2. 完整调用路径（codegraph 生成）
3. 业务规则 ↔ 代码映射表
4. 影响面标记

---

## 7. 自动进化引擎

### 7.1 三条进化管道

**管道 1：代码变更驱动**
```
/refresh → git pull 4 repos → codegraph re-index →
diff against last commit hash →
标记 stale 知识 → 生成变更提议 → PM 确认后更新
```

**管道 2：对话沉淀**
```
每次 /ask 或 /prd 结束 →
新发现规则 → 提议写入 learned-rules（需PM确认）
PM 纠正 → 自动记录 learned-rules
未答出的问题 → 记录 gaps.md
```

**管道 3：codegraph 主动发现**
```
re-index 时发现新增接口/模块 →
生成代码知识草稿（inferred 级别）→
等待 PM 确认后升级置信度
```

### 7.2 保鲜策略

| 知识类型 | 保鲜期 | 过期信号 |
|---------|--------|---------|
| 代码知识 | 30天 or 关联 commit 变更 | git diff |
| 业务规则 | 180天未引用 | 引用计数 |
| 宪法 | 不过期 | 仅 PM 手动修改 |
| 术语表 | 不过期 | PM 手动修改 |
| 学习规则 | 180天未引用 | 引用计数 |
| 会议决议 | 不过期 | PM 标记废弃 |

---

## 8. PRD Pipeline（复用 realprd 四阶段）

### Phase 0: IDENTIFY — 识别输入、聚焦模块
### Phase 1: EXTRACT — 提取需求项（7维度）
### Phase 2: GROUND — 知识库消歧 + codegraph 验证 + 三角验证
### Phase 3: STRUCTURE — 结构化输出 + 溯源标注

Phase 2 强化点（相比 realprd）：
- codegraph 实时验证"代码是否已有该能力"
- 跨库影响面自动追踪
- 三角验证标记置信度

---

## 9. 渐进式建设路径

| 阶段 | 产出 | 预期 |
|------|------|------|
| Phase 1 | plugin 骨架 + codegraph 索引 + global 知识蒸馏 | 可运行 /ask 基础问答 |
| Phase 2 | 全部 modules + code-context 填充 + PRD pipeline | 可运行 /prd |
| Phase 3 | 关联图 + 三角验证 + 自动进化 | 完整闭环 |

---

## 10. 成功标准

- [ ] `/ask 京豆发放限额是什么` → 3s 内给出准确答案 + 溯源
- [ ] `/prd 新增批量发放` → 产出完整 PRD，所有结论有来源
- [ ] `/impact 修改过期规则` → 展示跨库影响面 + 受影响的业务规则
- [ ] 代码变更后 `/refresh` → 自动标记过期知识
- [ ] PM 纠正一次 → 自动沉淀为 learned-rule
