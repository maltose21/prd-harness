# 判断卡模板（judgment card）

> 单一真相源：判断卡 = 一卡一个判断点，知识库最小按需加载单元。适用 `domains/finance/knowledge/judgment-cards/*.md` 全部卡片及后续新增。格式对齐部门《AI Native 落地&实践》知识卡六条标准（一主题/双向边界/双语言/可执行/可追溯/可维护），样式与团队卡中台（realprd）判断卡同构。
> 与 `common/knowledge/source-annotation-standard.md`（PRD 正文溯源标注）分工不同：本模板管知识库侧卡片格式；PRD 输出侧溯源标注不变。

## frontmatter（必填，grep 侧）

```yaml
---
schema_version: 1
id: finance-JDG-001              # ^finance-JDG-\d{3}$，全库唯一，不改不复用；文件名 = id 小写（finance-jdg-001.md）
type: judgment                   # 固定值
title: 判断点一句话               # 覆盖什么判断
domain: finance                  # 复用 L0 索引 5 值枚举（finance/common/exchange/ware-stock/point-pay）
tags: [假流水, 待生效效期]        # 检索关键词，业务语言
summary: ≤100字一句话             # L0 索引展示用
confidence: pm_confirmed         # 枚举：pm_confirmed（评审/沟通记录沉淀）| code_backed（代码机制验证，须带 code_refs）
source_refs:                     # 证据锚点（repo 相对路径 + # + 目标文件里的节标题原文），可解析校验；无则 []
  - "domains/finance/knowledge/business-rules.md#订单状态规则"
last_verified: 2026-06-24        # 来源记录的原始日期（绝对日期），不造新日期
related: []                      # 卡 id 列表，L2 展开入口；悬空引用被索引 dangling 过滤
code_refs:                       # 可选；confidence=code_backed 时必填
  - symbol: ExchangeOrderStatus
    grep_hint: "ExchangeOrderStatus|produceFailed"
---
```

### id 规则

`finance-JDG-NNN`：三位序号在判断卡内自增。id 不改不复用——内容演化升 `last_verified`，判断语义变了新建卡 + `related` 指旧卡。文件名 = id 全小写 + `.md`。

### confidence 语义

- `pm_confirmed`：PM 参与的评审/沟通记录沉淀（判断类知识的主通道）
- `code_backed`：判断依据含代码机制验证 → `source_refs` 指向 core 知识文件 + `code_refs` 给出可 grep 的符号

## 正文骨架（RAG 侧）

```markdown
# 判断卡：{title}

> **覆盖判断**：一句话——这张卡回答什么判断问题
> **来源**：{评审/沟通记录+日期+参与人} · {沉淀自哪里}
> ⚠️ 快照可能落后当前代码，涉及关键改动前回源码复核

## 原始诉求
对方最初怎么说的（保留模糊和自带方案的原样，别美化）。

## 判断依据（思考回放）
从诉求到方案，中间每一步怎么想的——这是要学的主体。

## 能搬走的
这段思路在别处也成立的部分（一句话，别拔成口号）。

## 常见误判（防跑偏）        ← 仅当判断过程含明确反面警告才单列；迁移真实案例时不造新内容

## 关联
- 案例库路由文件：requirement-judgment-cases.md
- 同族判断卡：[[finance-JDG-NNN]]
```

## 写卡规则

1. **只从真实判断沉淀**，不空想、不预先造框架（判断点数量不预设）
2. **正文保真**：迁移真实案例逐字保留判断过程，只加包装不重写
3. **引用不复制**：案例里涉及的积分商城业务事实引用域/模块知识文件，不复制进卡；冲突时以代码来源知识为准并更新卡
4. **入库校验**：frontmatter 必填字段、id 唯一、`^finance-JDG-\d{3}$`、source_refs 锚点子串在目标文件可解析——写入后跑 `bash common/hooks/build-card-index.sh` 重建索引，`tests/test-card-index-consistency.sh` 守卫
5. **落卡入口**：新判断经 `/intake`（对话摄入）、`/extract-thinking`（思维提炼）以卡文件追加到 `judgment-cards/`
