---
name: jdbean-ground-check
description: |
  京豆知识库健康检查流程。/ground-check 命令、新 session 开始或季度回顾时调用,查 8 维度:文件完整性/格式规范/内容质量/过期/图谱一致性/关联触发规则/概念覆盖/产品认知成熟度。
  过期项需询问 PM(有交互),不 fork。只读检查+报告(仅追加 _meta),不改知识内容、不写业务规则。
when_to_use: |
  - /ground-check 命令、新 session 开始想确认知识库状态、季度回顾
  - 用户说"检查知识库健康/有没有过期/格式对不对/图谱一致吗"
  - 不用于:写入知识(harvest/distill)、矛盾检测(contradiction-detector)、PRD 验证(completeness-checker)
effort: max
---

# Ground Check — 知识库健康检查

## 检查维度

### 1. 文件完整性

读取 `asset-index.yaml` 的 24 应用清单与 `applications/_overview.md` 的模块/应用地图，检查每个应用是否有对应的 knowledge 文件。

应用列表以 `asset-index.yaml` 中 `type: application` 的 24 个应用为准（finance/budget/jobs/board/sep/shoppingbeans/mall 全覆盖），不得只检查默认 4 仓。

```
对每个应用：
  applications/<repo>/knowledge/ 存在且含 code-truth 六件套（responsibilities.md / api.md / events.md / data-model.md / common-risks.md / business-rules.md）+ product-cognition.md → ✅
  不存在 → ❌ 标记缺失
```

额外检查：
- `applications/_overview.md` 是否存在（跨应用调用关系总览）
- 各层 `pack.yaml` + 根 `asset-index.yaml` 是否存在
- `_meta/` 下元数据文件是否齐全：conflicts.md, evolution-log.md, freshness.yaml, gaps.md, graph.md, relation-types.yaml, source-registry.yaml

### 2. 格式规范

**全局/概览层（applications/_overview.md）必须包含**：
- [ ] 定位与边界（一句话定位、做什么、不做什么、组织位置）
- [ ] 核心概念（表格：术语/含义/易混淆点）
- [ ] 不可违反原则（编号列表，每条有 why）
- [ ] 模块/应用地图（表格：应用/职责/状态）
- [ ] 关键历史决策（列表，每条有 reason 和日期）

**应用产品认知层（applications/<repo>/knowledge/product-cognition.md）必须包含**：
- [ ] 模块概述（职责/服务对象/输入/输出）
- [ ] 业务规则（编号列表，每条有来源标注）
- [ ] 业务流程（主流程 + 异常分支）
- [ ] 上下游依赖（表格）
- [ ] 历史坑与已排除方案（至少 2 条）
- [ ] 待定事项

**概览文件必须包含**：
- [ ] 系统定位
- [ ] 能力矩阵
- [ ] 关键约束

### 3. 内容质量

- 不可违反原则没有 why → ⚠️ 缺少理由
- 业务规则没有 `[来源:xxx]` → ⚠️ 缺少来源
- 产品认知层出现代码类名/接口名 → ❌ 不应包含技术细节（应在代码事实层）
- 历史坑少于 2 条 → ⚠️ 可能遗漏

### 4. 过期检查

读取 `_meta/freshness.yaml` 和 `asset-index.yaml` 中的保鲜期。对到期项询问 PM。

### 5. 图谱一致性

读取 `_meta/graph.md`，交叉验证关联关系的有效性：

```
检查清单：

1. Dangling Nodes（断链节点）
   graph.md 中引用的每个规则 ID（BR-xxx, R-xxx）→ 在 domains/finance/knowledge/business-rules-registry.md 或 applications/<repo>/knowledge/business-rules.md 中 grep
   找不到 → ❌ Error: "graph.md 引用 {ID} 但 business-rules 中不存在"

2. Orphan Rules（孤立规则）
   business-rules 中的每个规则 ID → 在 graph.md 中 grep
   找不到 → ⚠️ Warning: "{ID} 在 business-rules 中存在但 graph.md 中无关联"

3. Broken Code Links（断裂代码链接）
   graph.md 中引用的每个 CODE-xxx → 检查对应文件是否存在：
     CODE-xxx → applications/<repo>/knowledge 的代码事实文件中有对应内容
   文件不存在 → ❌ Error: "graph.md 引用 {CODE-ID} 但代码知识文件不存在"

4. Stale Mappings（过期映射）
   graph.md 中标记 [代码验证] 的映射 → 检查对应知识源在 asset-index.yaml 中的状态
   如果对应知识源状态为过期 → ⚠️ Warning: "{映射} 的代码验证可能已过期"

5. Constitution Coverage（宪法覆盖）
   domains/finance/knowledge/constitution.md 中的每个原则 ID（C1, C2, CONST-xxx）→ 在 graph.md 中 grep
   找不到关联 → ⚠️ Warning: "宪法原则 {ID} 在 graph.md 中未关联到任何业务规则"
```

### 6. 关联触发规则检查

读取 `domains/finance/knowledge/learned-rules.md` 中所有 `类型：关联触发` 的规则：

```
检查清单：

1. 概念定义完整性
   每条规则的 触发概念 和 必须关联 → 在 domains/finance/knowledge/glossary.md 中 grep
   无定义 → ⚠️ Warning: "关联触发规则 {ID} 的概念「{concept}」未在术语表中定义"

2. 循环关联检测
   如果存在 A→B 且 B→A → ⚠️ Warning: "存在循环关联：{ID1} 和 {ID2}"

3. 矛盾关联检测
   如果存在 A→B 且 A→非B → ❌ Error: "存在矛盾关联：{ID1} 和 {ID2}"

4. 过期检查
   最后引用日期距今超过 180 天 → ⚠️ Warning: "关联规则 {ID} 已 {N} 天未被触发，疑似过期"
```

### 7. 概念覆盖检查

对照 `domains/finance/knowledge/glossary.md`、各非 finance 域 `domains/<domain>/knowledge/glossary.md`、`domains/finance/knowledge/business-rules-registry.md` 与 24 个应用 `business-rules.md`：

```
检查清单：

1. 规则概念可解释
   business-rules 中高频业务名词（豆种/账户/回滚/逆向/过期/豆池/积分/预算/看板等）→ 对应域 glossary 有定义
   无定义 → ⚠️ Warning: "概念 {concept} 在规则中高频出现但术语表无定义"

2. 跨域黑话归属
   命中非 finance 应用时 → 对应 domains/<domain>/knowledge/glossary.md 存在且被加载
   缺失 → ⚠️ Warning: "应用 {app} 属 {domain} 域，但域黑话表缺失或未覆盖"

3. 模糊同义词
   回滚/退豆/退款/冲正/过期、普通豆/营销豆/POP豆、豆池/预算/活动资金 等易混词 → glossary 或 reverse-semantics 有辨析
   无辨析 → ❌ Error: "高风险概念 {concept} 缺少辨析，可能污染 PRD 口径"
```

### 8. 产品认知成熟度检查

读取 24 个 `applications/<repo>/knowledge/product-cognition.md`，识别产品验证层是否只是骨架或待沉淀清单：

```
检查清单：

1. Stub / 空洞识别
   命中 "暂无 PM 确认"、"stub"、"待 PM 沉淀骨架"、正文 < 800 字 → ⚠️ Warning: "产品认知层偏空，PRD 前需补 PM 口径或只按 code-truth 输出"

2. 待确认密度
   统计 ⚠️/待PM/需确认/待沉淀；待确认条目 ≥ 5 → ⚠️ Warning，高于 10 → ❌ Error（PRD 生成前需先追问或降置信输出）

3. 代码推导冒充 PM 认知
   product-cognition 中出现 "代码推导/代码实证候选/待 PM 确认" 的条目 → 必须保持 ⚠️ 标识，不得输出为 [已确认]

4. 路由建议
   缺 PM 口径 → 建议 /intake 或 /distill；代码事实过期/冲突 → 建议 /sync-core；终版 PRD 可沉淀 → 建议 /harvest。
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

### 概念覆盖
| 检查项 | 状态 | 详情 |
|--------|------|------|
| Glossary Coverage | ✅/⚠️/❌ | {N} 个未定义/未辨析概念 |

### 产品认知成熟度
| 应用 | 状态 | 待确认数 | 成熟度 | 建议 |
|------|------|----------|--------|------|

### 建议操作
1. {action1}
2. {action2}
```
