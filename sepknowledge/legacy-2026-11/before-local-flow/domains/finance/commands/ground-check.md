---
description: 检查知识库的健康状态（格式、过期、缺失、架构完整性）
argument-hint: 留空检查全部，或指定模块名（exchange/ware-stock/point-pay）
allowed-tools: ["Read", "Grep", "Bash", "AskUserQuestion", "Skill"]
---

# /ground-check — 知识库健康检查

扫描积分商城知识库，检查格式规范、内容过期、字段缺失、架构完整性。

## 执行方式

加载 sep-ground-check skill（`domains/finance/skills/sep-ground-check/`）执行**完整 8 维检查**。下面列出的检查项 1-6 是本命令的核心维度；**维度 7（图谱一致性）+ 维度 8（关联触发规则检查）由 skill 提供，不可省略**——不加载 skill 会漏掉 dangling nodes / broken code links / 循环关联等断链检测（契约 node-contracts/program/ground-check.yaml 明列为 qualityGates）。

## 检查项

### 1. 文件存在性
- `domains/finance/knowledge/system-overview.md` 是否存在
- 模块地图中列出的每个模块文件是否存在（applications/exchange|ware-stock|point-pay/knowledge/）
- `domains/finance/knowledge/` 下 constitution/glossary/business-rules/learned-rules 是否存在

### 2. 架构目录完整性
- `domains/finance/knowledge/architecture/overview.md` — 架构全景
- `domains/finance/knowledge/architecture/capability-map.md` — 能力矩阵
- `domains/finance/knowledge/architecture/cross-calls.md` — 跨系统调用
- `domains/finance/knowledge/architecture/migration-status.md` — 迁移状态

缺失任何文件 → 标记 ❌

### 3. _meta 文件健康
- `_meta/freshness.yaml` — 保鲜策略（含4-state状态机）
- `_meta/source-registry.yaml` — 来源注册（含confidence_levels）
- `_meta/graph.md` — 关联图索引
- `_meta/conflicts.md` — 矛盾检测
- `_meta/relation-types.yaml` — 关系类型
- `_meta/gaps.md` — 空白分析
- `_meta/evolution-log.md` — 演化日志

graph.md 中规则ID与 business-rules.md 不一致 → 标 ⚠️

### 4. 格式规范
每个知识库文件必须包含：
- **全局层**：一句话定位、做什么/不做什么、核心概念、不可违反原则、模块地图、关键历史决策
- **模块层**：模块概述、业务规则、业务流程、上下游依赖、历史坑与已排除方案、待定事项

缺失任何章节 → 标记 ⚠️

### 5. 内容质量
- 宪法条目是否都有 why
- 业务规则是否都有来源标注
- 历史坑与已排除方案是否至少 2 条
- 是否包含代码/技术细节（applications 模块知识和 domains/finance 域知识中不应出现）
- 能力矩阵是否覆盖 jd-sep 和 fin-point-mall 双列

### 6. 过期检查
- 读取 `_meta/freshness.yaml` 的保鲜期字段
- 对过期项只在健康报告中给处置建议，不强制当场追问、不静默写知识库：代码/架构/前端过期 → 建议 `/sync-core` 或 `/ground-check` 复核；产品决策/业务规则过期 → 建议 PM 后续确认 [仍然有效] / [标记过期] / [需要更新]

### 7. 图谱一致性（由 skill 提供）
- Dangling Nodes：graph.md 引用的规则 ID 在 business-rules.md 中不存在 → ❌
- Orphan Rules：business-rules.md 规则 ID 在 graph.md 中无关联 → ⚠️
- Broken Code Links：graph.md 引用的 CODE-xxx 对应 code-context 条目缺失 → ❌
- 宪法覆盖：constitution 原则未在 graph.md 关联 → ⚠️

### 8. 关联触发规则检查（由 skill 提供）
- 概念定义完整性 / 循环关联 / 矛盾关联 / 过期（详见 sep-ground-check skill）

## 输出格式

```
## 知识库健康报告

### 文件状态
| 目录 | 文件 | 状态 | 问题 |
|------|------|------|------|

### 格式问题
| 文件 | 缺失章节 |

### 质量问题
| 文件 | 问题类型 | 详情 |

### 过期检查
| 知识源 | 最后更新 | 保鲜期 | 状态 |

### 图谱一致性（维度 7）
| 检查项 | 结果 | 详情 |
|--------|------|------|
| Dangling Nodes | ✅/❌ | ... |
| Broken Code Links | ✅/❌ | ... |
| 关联触发规则（维度 8）| ✅/⚠️ | ... |

### 建议操作
1. {action}
```
