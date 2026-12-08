---
name: sep-ground-check
description: 积分商城知识库健康检查——8 维度扫文件完整性、架构目录、_meta 元数据、格式规范、内容质量、过期、图谱一致性（断链/孤立/断裂代码链）、关联触发规则（循环/矛盾/过期），出健康报告。/ground-check 命令、新 session 开始、或季度回顾时用。只做知识库自身的健康体检，不校验 PRD（那是 sep-prd-reviewer/completeness-checker）、不写入或修复（只报告+建议）。
when_to_use: |
  - /ground-check 命令，或新 session 开始时体检知识库
  - 季度回顾、或怀疑知识库有缺文件/过期/图谱断链/格式不规范时
  - 大批量知识写入后，核对 graph.md 与 business-rules.md 是否一致
effort: max
---

# Ground Check — 知识库健康检查

## 检查维度

### 1. 文件完整性

读取 `domains/finance/knowledge/system-overview.md` 的模块地图，检查每个列出的模块是否有对应的 `.md` 文件。

```
检查清单：
  domains/finance/knowledge/system-overview.md → 必须存在
  applications/exchange/knowledge/responsibilities.md → 必须存在
  applications/exchange/knowledge/business-rules.md → 必须存在
  applications/exchange/knowledge/common-risks.md → 必须存在
  applications/ware-stock/knowledge/responsibilities.md → 必须存在
  applications/ware-stock/knowledge/business-rules.md → 必须存在
  applications/ware-stock/knowledge/common-risks.md → 必须存在
  applications/point-pay/knowledge/responsibilities.md → 必须存在
  applications/point-pay/knowledge/business-rules.md → 必须存在
  applications/point-pay/knowledge/common-risks.md → 必须存在
  domains/finance/knowledge/constitution.md → 必须存在
  domains/finance/knowledge/glossary.md → 必须存在
  domains/finance/knowledge/business-rules.md → 必须存在
  domains/finance/knowledge/learned-rules.md → 必须存在

对每个文件：
  文件存在 → ✅
  文件不存在 → ❌ 标记缺失
```

### 2. 架构目录检查

检查 `domains/finance/knowledge/architecture/` 目录下必需文件：

```
检查清单：
  domains/finance/knowledge/architecture/overview.md → 必须存在（架构全景）
  domains/finance/knowledge/architecture/capability-map.md → 必须存在（能力矩阵）
  domains/finance/knowledge/architecture/cross-calls.md → 必须存在（跨系统调用）
  domains/finance/knowledge/architecture/migration-status.md → 必须存在（迁移状态）

对每个文件：
  文件存在 → ✅
  文件不存在 → ❌ 标记缺失
```

### 3. _meta 文件健康检查

检查 `_meta/` 目录下的元数据文件：

```
检查清单：
  _meta/freshness.yaml → 必须存在（保鲜策略）
  _meta/source-registry.yaml → 必须存在（来源注册）
  _meta/graph.md → 必须存在（关联图索引）
  _meta/conflicts.md → 必须存在（矛盾检测）
  _meta/relation-types.yaml → 必须存在（关系类型）
  _meta/gaps.md → 必须存在（空白分析）
  _meta/evolution-log.md → 必须存在（演化日志）

内容检查：
  graph.md 中的规则ID是否与 business-rules.md 一致 → 不一致标 ⚠️
  conflicts.md 中有未裁决项（状态非✅） → 标 ⚠️
  source-registry.yaml 是否包含 confidence_levels → 缺失标 ⚠️
  freshness.yaml 是否包含 4-state 状态机 → 缺失标 ⚠️
```

### 4. 格式规范

**全局层（domains/finance/knowledge/system-overview.md）必须包含**：
- [ ] 一句话定位
- [ ] 做什么 / 不做什么
- [ ] 核心概念
- [ ] 不可违反原则（编号列表，引用 domains/finance/knowledge/constitution.md）
- [ ] 模块地图（覆盖 fin-point-mall + jd-sep）
- [ ] 关键历史决策（列表，每条有 reason 和日期）

**模块层（applications/exchange|ware-stock|point-pay/knowledge/）必须包含**：
- [ ] 模块概述（职责/所在系统/输入/输出）
- [ ] 业务规则（编号列表，每条有来源标注）
- [ ] 业务流程（主流程 + 异常分支）
- [ ] 上下游依赖（表格，含交互方式）
- [ ] 历史坑与已排除方案（至少 2 条）
- [ ] 待定事项

缺失任何章节 → 标记 ⚠️

### 5. 内容质量

- 宪法条目没有 why → ⚠️ 缺少理由
- 业务规则没有来源标注（`[from:xxx]` 或 `来源` 列） → ⚠️ 缺少来源
- 出现代码类名/接口名但不在 `domains/finance/knowledge/architecture/code-context/`、`domains/finance/knowledge/system-overview.md` 的「代码级硬约束/代码依据」列、或 design reasoning 证据区 → ❌ 不应包含技术细节。允许区也必须配业务语言解释，不能只有类名/方法名
- 术语表缺少 `别名/易混淆` 列 → ⚠️ 不完整
- 历史坑少于 2 条 → ⚠️ 可能遗漏
- 能力矩阵没有覆盖 jd-sep 和 fin-point-mall 双列 → ⚠️ 不完整

### 6. 过期检查

读取 `_meta/kb-status.md` + `_meta/freshness.yaml`。`kb-status` 的「状态」列优先于日期计算：状态含 `TTL到期` / `过期` / `stale` / `expired` / `需 /sync-core` / `需 /ground-check` / `可能过期` 的行，即使最后更新日期解析失败，也必须进入过期检查报告；禁止输出“全部在保鲜期”假绿。

再读取 `_meta/freshness.yaml` 中的保鲜期配置，对每个知识文件补充日期计算：

```
对每个知识源：
  kb-status 状态列命中过期/需复核关键词 → 标记 stale/needs_review
  当前日期 - 最后更新日期 > TTL → 标记 stale
  stale 超过 30 天 → 标记 expired
  expired 项 → 只在报告中给处置建议，不静默写入/不强制当场追问：
    - 代码事实/架构事实过期 → 建议 /sync-core 重新对 release 双基线取证
    - 产品决策/业务规则过期 → 建议 PM 确认 [仍然有效] / [标记过期] / [需要更新]
    - 知识缺口 → 提议记录 _meta/gaps.md，须用户确认后写入
```

### 7. 图谱一致性

读取 `_meta/graph.md`，交叉验证关联关系的有效性：

```
检查清单：

1. Dangling Nodes（断链节点）
   graph.md 中引用的每个规则 ID（R001 格式：R+3位数字，见 relation-types.yaml）→ 在 business-rules.md 中 grep
   找不到 → ❌ Error: "graph.md 引用 {ID} 但 business-rules.md 中不存在"

2. Orphan Rules（孤立规则）
   business-rules.md 中的每个规则 ID → 在 graph.md 中 grep
   找不到 → ⚠️ Warning: "{ID} 在 business-rules.md 中存在但 graph.md 中无关联"

3. Broken Code Links（断裂代码链接）
   graph.md 的「实现位置」列引用的每个代码符号（自由文本，如 `fin-point-mall: ExchangeOrderDomainService.submitExchange`）→ 检查对应仓的 code-context 文件是否有该符号：
     jd-sep: Xxx → domains/finance/knowledge/architecture/code-context/jd-sep.md 中有对应条目
     fin-point-mall: Xxx → domains/finance/knowledge/architecture/code-context/fin-point-mall.md 中有对应条目
     其余仓（point-shop-sep/jingbean-core/jifen-soa 等）→ 对应 code-context/<repo>.md
   文件/符号不存在 → ❌ Error: "graph.md 引用代码符号 {符号} 但代码知识文件无对应条目"

4. Stale Mappings（过期映射）
   graph.md「验证状态」列标 ✅（已代码验证）的映射 → 检查对应知识源在 _meta/kb-status.md 中的状态
   如果对应知识源状态为过期 → ⚠️ Warning: "{映射} 的代码验证可能已过期"

5. Constitution Coverage（宪法覆盖）
   constitution.md 中的每个原则 ID（C1-C4，当前仅 4 条）→ 在 graph.md 中 grep
   找不到关联 → ⚠️ Warning: "宪法原则 {ID} 在 graph.md 中未关联到任何业务规则"
```

### 8. 关联触发规则检查

读取 `domains/finance/knowledge/learned-rules.md` 中所有 `类型：关联触发` 的规则：

```
检查清单：

1. 概念定义完整性
   每条规则的 触发概念 和 必须关联 → 在 glossary.md 中 grep
   无定义 → ⚠️ Warning: "关联触发规则 {ID} 的概念「{concept}」未在术语表中定义"

2. 循环关联检测
   如果存在 A→B 且 B→A → ⚠️ Warning: "存在循环关联：{ID1} 和 {ID2}"

3. 矛盾关联检测
   如果存在 A→B 且 A→非B → ❌ Error: "存在矛盾关联：{ID1} 和 {ID2}"

4. 过期检查
   最后引用日期距今超过 180 天 → ⚠️ Warning: "关联规则 {ID} 已 {N} 天未被触发，疑似过期"
```

## 输出报告模板

```
## 知识库健康报告 — {date}

总体评分：{N}/10（8 个维度各占权重）

### ✅ 通过项（{N}）
### ⚠️ 警告项（{N}）
### ❌ 错误项（{N}）

### 文件状态
| 目录 | 文件 | 状态 | 问题 |
|------|------|------|------|

### 格式问题
| 文件 | 缺失章节 |
|------|---------|

### 质量问题
| 文件 | 问题类型 | 详情 |
|------|---------|------|

### 过期检查
| 知识源 | 最后更新 | 保鲜期 | 状态 |
|--------|---------|--------|------|

### 图谱一致性
| 检查项 | 状态 | 详情 |
|--------|------|------|
| Dangling Nodes | ✅/❌ | {N} 个断链 |
| Orphan Rules | ✅/⚠️ | {N} 个孤立规则 |
| Broken Code Links | ✅/❌ | {N} 个断裂链接 |
| Stale Mappings | ✅/⚠️ | {N} 个过期映射 |
| Constitution Coverage | ✅/⚠️ | {N} 个未覆盖原则 |

### 建议操作
1. {action1}
2. {action2}
```
