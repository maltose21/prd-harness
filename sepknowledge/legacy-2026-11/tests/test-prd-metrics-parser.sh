#!/usr/bin/env bash
# Test: sep-prd-metrics review-report parser handles real reviewer report variants.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "=== Test Suite: prd-metrics parser ==="

python3 - <<'PY'
import sys
import tempfile
from pathlib import Path

root = Path.cwd()
sys.path.insert(0, str(root / 'common' / 'skills' / 'sep-prd-metrics' / 'scripts'))
import _lib  # noqa: E402


def write_report(tmpdir, name, text):
    path = tmpdir / name
    path.write_text(text.strip() + "\n", encoding='utf-8')
    return path


def assert_equal(actual, expected, message):
    if actual != expected:
        raise AssertionError(f"{message}: expected {expected!r}, got {actual!r}")


def assert_true(value, message):
    if not value:
        raise AssertionError(message)


with tempfile.TemporaryDirectory(prefix='sep-prd-metrics-parser-') as tmp:
    tmpdir = Path(tmp)

    standard = write_report(tmpdir, 'standard.md', r'''
# Review Report

## Quality Judgment: **L1**

| ID | Dimension | Severity | Finding |
|----|-----------|----------|---------|
| F1 | D1 | 🔴 High | 关键事实虚标，建议补齐来源链 |
| F2 | D2 | 🟢 Low | 轻微措辞可换业务语言 |
''')
    rep = _lib.parse_review_report(str(standard))
    assert_equal(rep['level'], 'L1', 'standard table level')
    assert_equal(rep['parse_strategy'], 'table', 'standard table strategy')
    assert_equal(len(rep['findings']), 2, 'standard table finding count')
    assert_equal([f['severity'] for f in rep['findings']], ['red', 'green'], 'standard table severity')

    chinese_variant_table = write_report(tmpdir, 'chinese-variant-table.md', r'''
# Review Report

## Quality Judgment: L1

| 编号 | 等级 | 维度 | 问题 | 建议 |
|------|------|------|------|------|
| 1 | 高 | D1 | 字段来源虚标 | 改为代拍决策并补依据 |
| 二 | P2 | D4 | 异常态缺少失败反馈 | 补失败行 |
| C-3 | 低 | D2 | 措辞不够业务化 | 替换成用户可理解表达 |
''')
    rep = _lib.parse_review_report(str(chinese_variant_table))
    assert_equal(rep['parse_strategy'], 'table', 'Chinese variant table strategy')
    assert_equal(len(rep['findings']), 3, 'Chinese variant table finding count')
    assert_equal([f['id'] for f in rep['findings']], ['1', '二', 'C-3'], 'Chinese variant table IDs')
    assert_equal([f['severity'] for f in rep['findings']], ['red', 'yellow', 'green'], 'Chinese variant table severity aliases')
    assert_equal(rep['findings'][0]['fix_suggestion'], '改为代拍决策并补依据', 'Chinese variant table suggestion column')

    result_column_finding = write_report(tmpdir, 'result-column-finding.md', r'''
# Review Report

## Quality Judgment: L1

| ID | 维度 | 严重度 | 位置 | 结论 |
|----|------|--------|------|------|
| F1 | D7 | 一般 | §3.1 | 类型骨架未覆盖失败路由，建议补齐。 |
''')
    rep = _lib.parse_review_report(str(result_column_finding))
    assert_equal(rep['parse_strategy'], 'table', '结论 column findings strategy')
    assert_equal(len(rep['findings']), 1, '结论 column findings count')
    assert_equal(rep['findings'][0]['dimension'], 'D7', '结论 column dimension')

    round_recheck = write_report(tmpdir, 'round-recheck.md', r'''
# Review Report — Round 2

## Quality Judgment: L2

### 上轮 Finding 复核结论

| ID | 严重度 | 上轮问题 | v2 落点 | 结论 |
|----|-------|---------|---------|------|
| F1 | 严重 | 技术词泄漏 | 已改业务语言 | ✅ 修好 |
| F2 | 一般 | 风险无落点 | 已补风险表 | ✅ 修好 |

### Findings
| ID | Severity | Location | Finding |
|----|----------|----------|---------|
| P1 | 提醒 | §9 | 建议补知识库变更提议或标“无”。 |
| P2 | 提醒 | §0.5 | 维度分解未单列，可忽略。 |
''')
    rep = _lib.parse_review_report(str(round_recheck))
    assert_equal(rep['parse_strategy'], 'table', 'round recheck should parse real Findings table')
    assert_equal(len(rep['findings']), 2, 'round recheck fixed rows must not count')
    assert_true(all('修好' not in f['text'] for f in rep['findings']), 'fixed rows must be ignored')

    audit_findings = write_report(tmpdir, 'audit-findings.md', r'''
# Review Report

## Quality Judgment: L1

### Findings
| ID | Dimension | Severity | Location | Finding |
|----|-----------|----------|----------|---------|
| F1 | D5 提醒 | 提醒 | §3.2 | 撤销与执行竞态已标 [研发]，属合理待产研，非缺陷 |
| F2 | D6 | 已修复 | 全文 | 首版技术锚点已降为仓库级，正文现零技术术语 |
| F3 | D1 | must-fix（已修） | §3.1 | v1 把执行时兜底误写成创建时现状，v2 已修正。 |
''')
    rep = _lib.parse_review_report(str(audit_findings))
    assert_equal(rep['parse_strategy'], 'table', 'audit findings strategy')
    assert_equal(len(rep['findings']), 1, 'audit non-findings must be ignored but fixed must-fix counted')
    assert_equal(rep['findings'][0]['id'], 'F3', 'must-fix fixed row remains counted')
    assert_equal(rep['findings'][0]['severity'], 'red', 'must-fix fixed severity')

    dimension_table = write_report(tmpdir, 'dimension-table.md', r'''
# Review Report

**质量层级：L1**

| 维度 | 结论 |
|------|------|
| D1 溯源 | ⚠️ **must-fix（已修）**：v1 把创建时库存校验标成现状，实为执行时兜底。 |
| D2 语言合规 | ⚠️ should（已修）：泄漏技术词，已换成业务语言。 |
| D3 宪法 | PASS（无严重问题，CN5 边界守住） |
| D4 完整性 | 基本覆盖，未出现显式严重度标签 |
''')
    rep = _lib.parse_review_report(str(dimension_table))
    assert_equal(rep['level'], 'L1', 'dimension table level')
    assert_equal(rep['parse_strategy'], 'dimension_table', 'dimension table strategy')
    assert_equal(len(rep['findings']), 2, 'dimension table finding count')
    assert_equal([f['severity'] for f in rep['findings']], ['red', 'green'], 'dimension table severity')
    assert_true(all('PASS' not in f['text'] for f in rep['findings']), 'PASS rows must not become findings')

    inline = write_report(tmpdir, 'inline.md', r'''
# Review Report

## Quality Judgment: L1

## D1 findings
- **[一般] BR-3.3 实际量承载措辞需精确。** 建议写清现状成功后不回填，需要新增业务记录。

## D2 完整性
- **[提醒] 批量创建 0 条可展开空态未显式。** 建议异常表补一行。

## 总判
- **[一般] BR-3.3** 总结复述，不应重复计数。
- **[提醒]** 汇总复述，不应重复计数。
''')
    rep = _lib.parse_review_report(str(inline))
    assert_equal(rep['level'], 'L1', 'inline severity level')
    assert_equal(rep['parse_strategy'], 'inline_severity', 'inline severity strategy')
    assert_equal(len(rep['findings']), 2, 'inline severity must ignore summary recap')
    assert_equal([f['severity'] for f in rep['findings']], ['yellow', 'green'], 'inline severity levels')
    assert_equal([f['dimension'] for f in rep['findings']], ['D1', 'D2'], 'inline severity inherits heading dimensions')

    emoji = write_report(tmpdir, 'emoji.md', r'''
# Review Report

## 质量层级判定：L1

### 🔴 HIGH-1 — 规则4"复用现状防重"是 code-fact 误读（D1）
- **建议**：改判为新增校验。

### 🟡 MEDIUM-2 — 批量执行侧风险未闭环（D5/D7）
- **建议**：补执行窗口和失败路由。
''')
    rep = _lib.parse_review_report(str(emoji))
    assert_equal(rep['parse_strategy'], 'emoji', 'emoji heading strategy')
    assert_equal(len(rep['findings']), 2, 'emoji heading finding count')
    assert_equal([f['dimension'] for f in rep['findings']], ['D1', 'D5/D7'], 'emoji headings infer dimensions from title')

    keyword_dims = write_report(tmpdir, 'keyword-dims.md', r'''
# Review Report

## 层级判定：L1

## 建议修复（非阻塞）
1. **[措辞]** 普通活动订单注明含义，避免当成单一枚举。
2. 划清保存按钮边界，避免研发误改。
3. 补 §9 知识库变更提议或标“无”。
4. §0.5 维度分解未单列，可忽略。
''')
    rep = _lib.parse_review_report(str(keyword_dims))
    assert_equal(rep['parse_strategy'], 'prose', 'keyword fallback strategy')
    assert_equal([f['dimension'] for f in rep['findings']], ['D2', 'D9', 'D6', 'D4'], 'keyword fallback dimensions')

    no_severe = write_report(tmpdir, 'no-severe.md', r'''
# Review Report

## Quality Judgment: L1

### Findings
| ID | Dimension | Severity | Location | Finding |
|----|-----------|----------|----------|---------|
| F1 | D5 | 提醒 | §3.2 | 已标 [研发]，属合理待产研，非缺陷 |

无 severe finding。
''')
    rep = _lib.parse_review_report(str(no_severe))
    assert_equal(rep['level'], 'L1', 'no severe level')
    assert_equal(rep['parse_status'], 'no_active_findings', 'non-finding table rows must count as a real zero')

    verdict = write_report(tmpdir, 'verdict.md', r'''
# Review Report — Round 2

## Verdict: **L1（无新增 finding）**

判定：上轮 findings 全部修复，无新增严重/一般 finding。
''')
    rep = _lib.parse_review_report(str(verdict))
    assert_equal(rep['level'], 'L1', 'Verdict level')
    assert_equal(rep['parse_status'], 'no_active_findings', 'Verdict-only no-new report is a real zero')

    ambiguous = write_report(tmpdir, 'ambiguous.md', r'''
# Review Report

## Quality Judgment: L1

## Findings
- D5 漏掉异常态，需要补充失败反馈。
''')
    rep = _lib.parse_review_report(str(ambiguous))
    assert_equal(rep['parse_status'], 'findings_unparsed', 'unparsed findings section must not become zero')

    bare_level = write_report(tmpdir, 'bare-level.md', r'''
# Review Report

## 层级判定：**L2**（可进 PM 审阅）

## 建议修复（非阻塞）
1. 划清两个入口边界，避免研发误改。
2. 红字展示宜产品复核。
''')
    rep = _lib.parse_review_report(str(bare_level))
    assert_equal(rep['level'], 'L2', 'bare 层级判定 level')
    assert_equal(rep['parse_strategy'], 'prose', 'bare 层级判定 prose strategy')
    assert_equal(len(rep['findings']), 2, 'bare 层级判定 prose findings')

print('  ✅ PASS: parser variants covered')
PY
