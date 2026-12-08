---
schema_version: 1
id: FINANCE-RULE-524
type: business-rule
title: gap-judgment · 三、怎么用 codegraph 取尺…
domain: finance
tags:
- gap-judgment
- 三、怎么用 codegraph 取尺子（
- finance
- finance:gap-judgment.md#三、怎么用 codegraph 取尺子（可执行查法）
summary: 三、怎么用 codegraph 取尺子（可执行查法）
confidence: tentative
source_refs:
- domains/finance/knowledge/gap-judgment.md#三、怎么用 codegraph 取尺子（可执行查法）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:gap-judgment.md#三、怎么用 codegraph 取尺子（可执行查法）
  legacy_type: section
  legacy_path: domains/finance/knowledge/gap-judgment.md
  legacy_line: 39
  legacy_end_line: 64
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 三、怎么用 codegraph 取尺子（可执行查法）
  conclusion: 三、怎么用 codegraph 取尺子（可执行查法）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# gap-judgment · 三、怎么用 codegraph 取尺…

## 定义
三、怎么用 codegraph 取尺子（可执行查法）

## 结构
#### 三、怎么用 codegraph 取尺子（可执行查法）

**尺子 = 代码事实。取尺子分三步查：**

```bash
### ① 定位能力：诉求关键词 → 找到承载它的类/接口/枚举
cd ~/jd-repos/fin-point-mall && codegraph query "<能力关键词>"   # 如 ExchangeOrderLimit / DailyExchangeTime
cd ~/jd-repos/jd-sep && codegraph query "<能力关键词>"           # 老架构也查

### ② 查全清单：找到枚举/规则类 → 读全部值（深查铁律）
grep -rn "enum\|Enum" <定位到的模块目录>                          # 找枚举类
### 读全枚举，确认现有维度/类型的完整集合，别抽样

### ③ 判能力边界：这个能力支持到什么程度、覆不覆盖诉求
### 读关键方法签名（如 isInExchangeTime(List<String>) 说明支持多时段）
### 读字段注释（如 limitType 注释"限制类型" + limitKey 编码维度）
```

判据：
- ①查到 + ②清单里有直接匹配 → **复用**（extract 正文附业务能力名+证据编号，raw codegraph file:line 入 `process/gap-evidence-v{N}.md`）
- ①查到 + 只需配置/传参就能用 → **配置**
- ①查到但②清单里没有、且方法/模型不支持 → **要改底层**（gap = 缺的那个维度/能力）
- ①两个仓都查不到 + 裸grep兜底也无 → 才可能是真新建（但先确认不是越界，见 product-scope）

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/gap-judgment.md#三、怎么用 codegraph 取尺子（可执行查法）` |
