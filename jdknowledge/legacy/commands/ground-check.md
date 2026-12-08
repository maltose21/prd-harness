---
description: 检查知识库的健康状态（格式、过期、缺失）
argument-hint: 留空检查全部，或指定模块名
allowed-tools: ["Read", "Grep", "Bash", "AskUserQuestion", "Skill"]
---

# /ground-check — 知识库健康检查

> 适配层薄入口 · 节点契约：`node-contracts/program/ground-check.yaml` · 详细检查流程见 `common/skills/jdbean-ground-check` skill

扫描京豆知识库，检查格式规范、内容过期、字段缺失、图谱一致性、概念覆盖与产品认知成熟度。

## 检查项

### 1. 文件存在性
- `applications/_overview.md`（跨应用调用关系总览）是否存在
- `asset-index.yaml` 中 24 个应用的 `applications/<repo>/knowledge/product-cognition.md` 与 code-truth 文件是否存在
- 各层 `pack.yaml` + 根 `asset-index.yaml` 是否存在且一致
- `_meta/` 下元数据文件是否齐全（freshness.yaml / source-registry.yaml / graph.md 等）

### 2. 格式规范
每个知识库文件必须包含：
- **全局/概览层（applications/_overview.md）**：定位与边界、核心概念、不可违反原则、模块/应用地图、关键历史决策
- **应用产品认知层（product-cognition.md）**：模块概述、业务规则、业务流程、上下游依赖、历史坑与已排除方案、待定事项

缺失任何章节 → 标记 ⚠️

### 3. 内容质量
- 不可违反原则是否都有 why
- 业务规则是否都有来源标注 `[来源:xxx]`
- 历史坑与已排除方案是否至少 2 条（没有坑的模块不存在）
- 是否包含代码/技术细节（产品认知层不应出现；代码事实属 `applications/<repo>/knowledge/` 的 responsibilities/api/events/data-model/common-risks/business-rules）

### 4. 过期检查
- 读取 `_meta/freshness.yaml` 与 `asset-index.yaml` 的保鲜期字段
- 对过期项询问 PM：[仍然有效] / [标记过期] / [需要更新]

### 5. 产品认知成熟度
- 识别 `product-cognition.md` 中的 stub/待 PM 沉淀骨架/高密度待确认条目
- 待确认高的应用输出建议：先 `/intake` 或 `/distill` 补 PM 口径；涉及代码事实则 `/sync-core`

## 执行流程

调用 `common/skills/jdbean-ground-check` skill 执行详细检查（8 个维度：文件完整性/格式/质量/过期/图谱一致性/关联触发规则/概念覆盖/产品认知成熟度）。

## 输出格式

```
## 知识库健康报告

### 文件状态
| 文件 | 状态 | 问题 |
|------|------|------|

### 格式问题
| 文件 | 缺失章节 |

### 质量问题
| 文件 | 问题类型 | 详情 |

### 过期检查
| 知识源 | 最后更新 | 保鲜期 | 状态 |

### 产品认知成熟度
| 应用 | 待确认数 | 成熟度 | 建议 |
```
