# 知识卡片模板

> 单一真相源：卡片 = 一卡一问题，是知识库最小按需加载单元。适用 `knowledge/judgment-cards/*.md` 全部卡片及后续新增卡片型知识（术语卡/规则卡/集成卡等）。
> 来源方法论：《AI Native 落地&实践》知识卡六条标准（一主题/双向边界/双语言/可执行/可追溯/可维护）+《评测方法地图》方法九（Schema 校验为入库闸门）。
> 与 `source-annotations.md`（PRD 正文溯源标注）分工不同：本模板管知识库侧卡片格式；PRD 输出侧溯源标注不变。

## frontmatter 元信息（grep 侧，必填）

```yaml
---
schema_version: 1
id: REC-JDG-001              # {域缩写}-{类型缩写}-{序号}，全库唯一，不改不复用
type: judgment                # 枚举见下
title: 判断点/问题一句话
domain: recommendation       # 8 域之一或 global（见 knowledge/modules/global.md 模块地图）
tags: [推档位, 上浮]          # 检索关键词，业务语言
summary: 一句话概述            # L0 索引展示用，≤100 字
confidence: code_backed       # 枚举：confirmed | code_backed | inferred | stale（对齐 _meta/source-registry.yaml 四级）
source_refs:                  # 证据锚点，证据反查（评测方法三）目标
  - "knowledge/core/recommendation.md#E卡与购物卡推档位核心差异"
last_verified: 2026-09-22    # 上一次证据反查/PM 确认日期（绝对日期）
related: []                   # 卡片 ID 列表，L2 展开入口；引用必须存在（悬空引用会被校验拦）
code_refs:                    # 系统语言（可选，判断卡/集成卡必填）
  - symbol: doDecideCalMode
    grep_hint: "doDecideCalMode|supportAlgorithm"
---
```

### ID 规则

| 域缩写 | 域 |
|--------|-----|
| SET / MYC / REC / TRA / CLM / SHD / MEA / GLB | 结算 / 我的 / 推荐 / 转赠 / 认款 / 店铺展示 / 饭卡 / 全局 |

| 类型缩写 | 类型 |
|----------|------|
| JDG / GLS / RUL / INT / CASE / FAQ / LR | 判断卡 / 术语卡 / 业务规则卡 / 集成卡 / 历史案例卡 / FAQ / 学习规则卡 |

序号三位，域×类型内自增。id 不改不复用——内容演化升 last_verified，语义变了新建卡 + related 指旧卡。

### confidence 语义（对齐 _meta/source-registry.yaml）

- `confirmed`：PM 亲口确认或评审会决议 → source_refs 必须指向 PM 确认场景（PRD session/评审记录）
- `code_backed`：代码/研发文档验证存在对应实现 → source_refs 必须指向 Core 层文件
- `inferred`：AI 从代码/文档推断，待 PM 确认 → 可输出但带 `⚠️ [AI推断:待确认]`
- `stale`：关联代码已变更，需重新确认 → 不可作为确定性输出

## 正文五段（RAG 侧）

按需取用，判断卡至少有「结构」和「边界」：

```markdown
# {标题}

## 定义
1-2 句话回答"这是什么"。含核心术语和限定词，不写步骤，不写表格。

## 结构
信息主体。判断卡 = 现状能力清单 + 定性依据 + 证据；规则卡 = 条件/动作/例外/影响。

## 边界
"什么不是 / 什么时候不适用"。用「错误 → 正确」对照或「条件 → 结论」格式。

## 动作
"该怎么做"。编号步骤，每步明确输入 → 输出。没有操作时省略。

## 路由
"接下来去哪"。related 卡 ID 或字段表。没有扩展时省略。
```

## 校验

`hooks/validate-card-schema.sh` 入库/改卡时校验：必填字段齐全、枚举合法、ID 全库唯一、confirmed/code_backed 必带 source_refs、related 无悬空引用。advisory 报告，修复需 PM 确认。
