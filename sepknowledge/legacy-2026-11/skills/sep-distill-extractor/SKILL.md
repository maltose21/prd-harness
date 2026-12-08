---
name: sep-distill-extractor
description: 从原始材料按蒸馏模板提取结构化产品知识——每条标来源、区分 [AI提取]/[待PM补充]、绝不编造、纯业务语言。是 /distill 与 /sync-core 代码事实提取的提取引擎。不做 PM 审核（那是 knowledge-distill 流程）、不写知识库（提取完由上游落库）。
when_to_use: |
  - /distill 命令：用户带文档/会议纪要/需求规格要求提取知识入库
  - /sync-core：从 release 分支源码提取代码事实（枚举/状态机/策略路由/数据模型/调用链/幂等键/扣减顺序），标 [from:代码]
  - 用户提供产品文档/业务规格，要求结构化提取知识条目
user-invocable: false
effort: max
allowed-tools: ["Read", "Grep", "Bash"]
---

# distill-extractor — 知识提取

读原始材料，按蒸馏模板提取结构化产品知识。提取引擎，不做 PM 审核、不写知识库。

## 模板结构

### 全局层 (domains/finance/knowledge/system-overview.md)
提取：一句话定位, 做什么, 不做什么, 组织位置, 核心概念, 不可违反原则, 模块地图, 关键历史决策

### 模块层 (applications/{module}/knowledge/)
提取：模块概述, 业务规则, 业务流程, 上下游依赖, 历史坑与已排除方案, 待定事项

### 架构层 (domains/finance/knowledge/architecture/)
提取：仓库定位, 能力分布, 调用关系, 迁移状态, 架构原则

## 提取规则

1. `[AI提取]` — AI 从材料中推断，待 PM 确认
2. `[待PM补充]` — AI 无法从材料推断
3. 绝不编造 — 无法推断留 `[待PM补充]`，不猜
4. 每条规则必须引用来源材料
5. 只用业务语言 — 无代码细节（代码细节进 architecture/code-context/）
6. 架构信息 — 明确归属 jd-sep 或 fin-point-mall
7. 代码事实提取按来源仓进 `domains/finance/knowledge/architecture/code-context/jd-sep.md` 或 `fin-point-mall.md`

## 输出格式

```markdown
# 产品认知：{产品名}

## {Section}
- **{Field}**：{content} [AI提取]
...

## 架构认知（如涉及）
- **仓库归属**：{jd-sep/fin-point-mall/两者} [AI提取]
- **能力描述**：{content} [AI提取]
...

## 提取状态摘要
- AI 提取完成：{N} 个字段
- 待 PM 确认：{N} 个字段
- 待 PM 补充：{N} 个字段
```
