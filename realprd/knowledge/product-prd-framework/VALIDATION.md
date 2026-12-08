# 产品知识层验收说明

> 验收分两类：血泪规则只做逐字 diff；非血泪产品文档做技术标识扫描。不要用 `\b` 词边界扫技术标识，中文相邻场景可能漏检。

## 结构完整

```bash
find knowledge/product-prd-framework -type f -name "*.md" | wc -l
```

## 血泪规则零篡改

```bash
diff knowledge/domain/learned-rules.md knowledge/product-prd-framework/08_feedback_loop/learned_rules.md && echo PASS
for f in knowledge/judgment-cards/*.md; do
  b=$(basename "$f")
  diff "$f" "knowledge/product-prd-framework/08_feedback_loop/judgment_cards/$b" || exit 1
done

diff knowledge/domain/cross-module-rules.md knowledge/product-prd-framework/04_decision_trees/module_boundary.md && echo PASS
```

## 非血泪产品文档技术标识扫描

排除范围：`08_feedback_loop/` 与 `04_decision_trees/module_boundary.md` 是原样迁移的血泪规则；`system_fact_links.md` 只允许写 Core 路径。

```bash
grep -RInE 'subType|memberSubBusinessType|PropertyTypeEnum|supportMonthlyCard|\.java|RPC|MID' \
  knowledge/product-prd-framework/PM_AGENT.md \
  knowledge/product-prd-framework/01_input_intake \
  knowledge/product-prd-framework/02_requirement_taxonomy \
  knowledge/product-prd-framework/03_domain_packs \
  knowledge/product-prd-framework/04_decision_trees/human_decision_required.md \
  --exclude='system_fact_links.md'
```

期望：无输出。
