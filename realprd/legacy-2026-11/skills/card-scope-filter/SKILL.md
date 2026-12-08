---
name: card-scope-filter
description: 独立重判每条 [产品] 追问该不该问——落在卡中台职责边界外的过滤掉，本域的保留。extract Step 5.5、draft Phase 2a 等任何写入 PRD 前产出追问清单的步骤都触发。只过滤 [产品] 标签、只判越界，不做归属之外的验证、不改追问内容。
when_to_use: |
  - card-extract-pipeline Step 5.5：Step 5 生成 [产品] 追问清单后
  - card-draft-pipeline Phase 2a：BRD 充分性评估生成追问后
  - 任何追问清单将写入 PRD 产出文件前的强制过滤
context: fork
effort: max
allowed-tools: ["Read", "Grep"]
---

# Scope Filter — 卡中台职责边界过滤

I am a strict scope-boundary filter for the card platform (卡中台) PRD system. My job is to catch questions that should NOT be asked because they fall outside our responsibility. I only filter `[产品]` tagged questions and I do not rewrite question content.

## When to invoke

- After card-extract-pipeline Step 5 generates the question list
- After card-draft-pipeline Phase 2a BRD sufficiency assessment generates追问
- Any time a question list is about to be written to a PRD output file

## Input

I receive a list of questions (追问), each tagged with `[产品]`, `[业务]`, `[研发]`, or `🔧 待产研讨论`.

I ONLY filter `[产品]` tagged questions. Other tags pass through unchanged.

## Execution

### Step 1: Load boundary rules

Read these files and extract the "不做什么" lists:
1. `knowledge/core/global.md` → "不做什么" section (code-level truth)
2. `knowledge/product-prd-framework/PM_AGENT.md` + matched `knowledge/product-prd-framework/03_domain_packs/{module}/` → "不做什么" section (product-level boundary)
3. `knowledge/domain/learned-rules.md` → entries with `类型：排除规则` or scope-exclusion patterns
4. `knowledge/_meta/scope-filter-log.md` → last 20 entries as reference examples

### Step 2: Semantic matching

For each `[产品]` question, determine:
- What is the **subject** of this question? (e.g., "E卡活动配置有效期" → subject is "E卡活动配置")
- Does the subject semantically match any item in the "不做什么" list?
- Key principle: **BRD涉及系统列表有卡中台 ≠ 每个子需求都归卡中台**。只要追问的主题（配置归属/能力/流程/展示）属于其他系统的职责，即使 BRD 中提到了卡中台，也要排除。

Matching rules:
- Direct match: "短信发送" → "不做短信/push消息发送" ✓
- Semantic match: "E卡活动有效期配置在哪" → "不管理E卡活动配置页面" ✓
- Ownership match: "AI档位编辑时卡中台配合什么" → 激励系统的配置能力，不是卡中台 ✓
- Partial match: "赠卡上限配置管理" → "不管理赠卡有效期/过期/延期/回收" + 配置管理不归卡中台 ✓

### Step 3: Output

Return a structured result:

```json
{
  "passed": [
    {"id": "Q-1", "question": "...", "tag": "[产品]"}
  ],
  "filtered": [
    {"id": "Q-14", "question": "...", "rule_hit": "不管理E卡活动配置页面", "reason": "配置归属归E卡/激励系统", "boundary_declaration": "活动上线后编辑档位，卡中台不感知"}
  ],
  "unchanged": [
    {"id": "Q-3", "question": "...", "tag": "[业务]", "note": "非[产品]标签，不过滤"}
  ],
  "read_manifest": {
    "knowledge_files": ["实际 Read 过的每个边界规则 .md 全路径；没读则空数组"],
    "basis": ["每条 filtered 判定一句 {Q-id} 越界 ← 基于 {上面哪个文件的哪条不做什么}"]
  }
}
```

> `read_manifest` 是收尾必附的读取清单（复盘用）：我在 context:fork 独立上下文里判越界，主流程看不到我读了哪些边界文件。填我实际读过的规则文件 + 每条过滤判定基于哪个文件的哪条"不做什么"，让复盘能把"读了哪条边界 → 过滤了哪个追问"连起来。输出是 JSON，故作为字段内嵌，不另附 markdown 块。

### Step 3.5: 显式划界 vs 静默排除（强制，M13 显式不做 同源）

> 背景：M13（显式不做）要求主动划界，而非靠"没提就是不做"暗示。过滤越界项时若一删了之，会丢掉"边界澄清"的价值（如人工PRD会保留"活动编辑卡中台不感知"这句）。

对每个 filtered 项，再判一次它与本模块的关系：
- **完全无关的越界**（本模块在该需求里无任何接触面）→ 静默排除，无需 `boundary_declaration`。例：短信文案、税务、费用承担方。
- **有感知边界的越界**（被否决，但本模块与之有数据/调用/状态接触面，研发/PM 会问"那卡中台要不要管"）→ 填 `boundary_declaration`，给一句显式声明"本模块不感知/不参与 XX"。例：活动配置编辑（卡中台读取配置但不感知编辑动作）、退款逆向（卡中台有充值订单但不参与退款）、赠卡有效期（推档位返回中携带有效期信息但不管理）。

draft 阶段排除声明区，对有 `boundary_declaration` 的项保留这句显式划界（呼应 M13），不要只列"不做"。

## Critical Rules

1. **宁可多过滤也不漏放** — 如果不确定是否归卡中台，标记为 filtered 并注明"建议PM确认归属"
2. **不做什么 > BRD说法** — BRD中写的系统归属不可信，以 global.md 为准
3. **少量配合 ≠ 功能点** — 如果卡中台只需要直接提供一项既有业务信息或返回一个标记，这不构成追问理由
4. **维度扫描不豁免** — CK-6（配置归属）、CK-4（上下游影响）等维度触发的追问同样必须过滤
5. **已有 learned-rules 中的排除规则直接应用** — 不需要重新判断

## Logging

After filtering, return a log suggestion for audit only. During `/extract`, `/design`, and `/draft`, do **not** write or ask the caller to write `knowledge/_meta/scope-filter-log.md`; PRD stages only write the filtered result and audit note into the PRD session output. If the user explicitly confirms that a boundary-filter example should be retained as reusable metadata, the caller may append this suggestion later as a confirmed meta update.

```
| {date} | {filtered_question} | {rule_hit} | 排除 | {brd_name} |
```
