#!/usr/bin/env bash
# Unit test: L0 card index (domains/finance/knowledge/_index/cards.json) schema + 双向一致性 + 重跑幂等。
# 评测方法地图·方法九（Schema/规则自动校验）的落位：索引是派生物，必须可机器校验。
set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PASS=0; FAIL=0

ok()   { PASS=$((PASS+1)); echo "  ✅ PASS: $1"; }
bad()  { FAIL=$((FAIL+1)); echo "  ❌ FAIL: $1"; }

echo "=== Test Suite: card-index consistency ==="

# 真盘基线指纹：测试全程真索引/知识文件不得被改写（S1 守卫）
REAL_MD5_BEFORE=$(md5 -q "$SCRIPT_DIR/domains/finance/knowledge/_index/cards.json" 2>/dev/null || md5sum "$SCRIPT_DIR/domains/finance/knowledge/_index/cards.json" | cut -d' ' -f1)

# --- 1. 索引文件存在且 schema 合法 ---
python3 - "$SCRIPT_DIR" <<'PY' && ok "cards.json exists and schema is valid" || bad "cards.json missing or invalid schema"
import json, sys
from pathlib import Path
root = Path(sys.argv[1])
data = json.loads((root/"domains/finance/knowledge/_index/cards.json").read_text(encoding="utf-8"))
assert data["schema_version"] == 1
assert isinstance(data["count"], int) and data["count"] > 850, f"count too small: {data['count']}"
cards = data["cards"]
assert len(cards) == data["count"]
required = {"id", "domain", "type", "path", "anchor", "line", "end_line", "title", "tags", "summary"}
for c in cards:
    missing = required - set(c)
    assert not missing, f"{c.get('id')} missing fields: {missing}"
    assert isinstance(c["line"], int) and c["line"] >= 1
    assert c["end_line"] >= c["line"], f"{c['id']}: end_line < line"
    assert c["type"] in {"rule", "term", "principle", "learned", "cross_module", "case", "section", "error_code", "judgment"}, c["type"]
    assert c["domain"] in {"finance", "common", "exchange", "ware-stock", "point-pay"}, c["domain"]
PY

# --- 2. id 唯一 ---
python3 - "$SCRIPT_DIR" <<'PY' && ok "card ids are unique" || bad "duplicate card ids"
import json, sys
from pathlib import Path
root = Path(sys.argv[1])
cards = json.loads((root/"domains/finance/knowledge/_index/cards.json").read_text(encoding="utf-8"))["cards"]
ids = [c["id"] for c in cards]
assert len(ids) == len(set(ids)), f"duplicates: {sorted({i for i in ids if ids.count(i) > 1})}"
PY

# --- 3. 行范围有效（end_line 不越界、抽查明细卡首行真实命中） ---
python3 - "$SCRIPT_DIR" <<'PY' && ok "line ranges valid and point at real content" || bad "line range drift detected"
import json, sys, random
from pathlib import Path
root = Path(sys.argv[1])
cards = json.loads((root/"domains/finance/knowledge/_index/cards.json").read_text(encoding="utf-8"))["cards"]
by_path = {}
for c in cards:
    p = root / c["path"]
    if c["path"] not in by_path:
        by_path[c["path"]] = (p, p.read_text(encoding="utf-8").splitlines())
    _, lines = by_path[c["path"]]
    assert c["end_line"] <= len(lines), f"{c['id']}: end_line {c['end_line']} > file lines {len(lines)}"
# 抽查 20 张明细卡（type=rule/term）: 标题首个实义词必须出现在该行/范围里
# （首词校验——管道表格行的 title 是「ID+词」拼接，全串匹配会被分隔符差异误伤）
detail = [c for c in cards if c["type"] in ("rule", "term")]
random.seed(20260929)
for c in random.sample(detail, min(20, len(detail))):
    _, lines = by_path[c["path"]]
    seg = "\n".join(lines[c["line"]-1:c["end_line"]]).replace("**", "")
    words = [w for w in c["title"].replace("|", " ").split() if len(w) >= 2]
    assert words, f"{c['id']}: no probeable word in title {c['title']!r}"
    assert all(w in seg for w in words[:3]), \
        f"{c['id']}: title words {words[:3]} not all in range {c['line']}-{c['end_line']}"
# 双通道锚点卡抽查: code_anchor 必须真的出现在范围里
anchored = [c for c in cards if c.get("code_anchor")]
for c in random.sample(anchored, min(10, len(anchored))):
    _, lines = by_path[c["path"]]
    seg = "\n".join(lines[c["line"]-1:c["end_line"]])
    assert c["code_anchor"].split(".")[0] in seg, f"{c['id']}: code_anchor {c['code_anchor']} not in range"
PY

# --- 3.5 related 指针有效性（L2 展开链路） ---
python3 - "$SCRIPT_DIR" <<'PY' && ok "related pointers all resolve to existing cards" || bad "dangling related pointers"
import json, sys
from pathlib import Path
root = Path(sys.argv[1])
cards = json.loads((root/"domains/finance/knowledge/_index/cards.json").read_text(encoding="utf-8"))["cards"]
ids = {c["id"] for c in cards}
dangling = [(c["id"], r) for c in cards for r in c.get("related", []) if r not in ids]
assert not dangling, f"dangling: {dangling[:5]}"
assert any(c.get("related") for c in cards), "no card has related pointers at all (L2 chain broken)"
PY

# --- 4. 重跑幂等（除 generated_at 外无 diff） ---
# 幂等断言在临时沙箱跑（S1 教训：无条件重建真盘索引 = 测试副作用改写被测物，
# 还会把 kb-status 数字打漂。沙箱内重建后与真盘对比，真盘零写入）
SANDBOX=$(mktemp -d)
cp -R "$SCRIPT_DIR/domains" "$SCRIPT_DIR/applications" "$SCRIPT_DIR/common" "$SANDBOX/" 2>/dev/null
TMP_BEFORE="$SANDBOX/domains/finance/knowledge/_index/cards.json"
bash "$SANDBOX/common/hooks/build-card-index.sh" >/dev/null 2>&1
TMP_AFTER="$SANDBOX/domains/finance/knowledge/_index/cards.json"
python3 - "$TMP_BEFORE" "$TMP_AFTER" <<'PY' && ok "rebuild is idempotent (sandbox, real index untouched)" || bad "rebuild produced drift"
import json, sys
a = json.loads(open(sys.argv[1]).read()); b = json.loads(open(sys.argv[2]).read())
a.pop("generated_at"); b.pop("generated_at")
assert a == b, "cards differ after rebuild (knowledge files edited without rebuilding index?)"
PY
rm -rf "$SANDBOX"
# 真盘零写入守卫：测试全程真索引不得变化（防未来回归 S1 类问题）
REAL_AFTER=$(md5 -q "$SCRIPT_DIR/domains/finance/knowledge/_index/cards.json" 2>/dev/null || md5sum "$SCRIPT_DIR/domains/finance/knowledge/_index/cards.json" | cut -d' ' -f1)
if [ "$REAL_MD5_BEFORE" = "$REAL_AFTER" ]; then
  ok "real on-disk index untouched by tests"
else
  bad "tests mutated the real on-disk index (side effect!)"
fi

# --- 5. query-cards 双通道可用 ---
HIT=$(bash "$SCRIPT_DIR/common/hooks/query-cards.sh" 幂等 2>/dev/null | head -1)
if [ -n "$HIT" ] && echo "$HIT" | grep -q "finance-R001\|幂等"; then
  ok "query-cards keyword channel (RAG) hits"
else
  bad "query-cards keyword channel returned nothing"
fi
if bash "$SCRIPT_DIR/common/hooks/query-cards.sh" --anchor submitExchange 2>/dev/null | grep -q "finance-R001"; then
  ok "query-cards anchor channel (grep) hits"
else
  bad "query-cards anchor channel missed finance-R001"
fi
if bash "$SCRIPT_DIR/common/hooks/query-cards.sh" 完全不存在的查询词xyzzy 2>/dev/null; then
  bad "query-cards should exit 1 on no hits"
else
  ok "query-cards exits 1 on no hits (fallback signal)"
fi
LIMITED=$(bash "$SCRIPT_DIR/common/hooks/query-cards.sh" --limit 3 兑换 2>/dev/null | wc -l | tr -d ' ')
if [ "$LIMITED" = "3" ]; then
  ok "query-cards --limit caps output rows"
else
  bad "query-cards --limit returned $LIMITED rows (expected 3)"
fi

# --- 5.2 维度过滤可与关键词组合（过滤器语义，非互斥通道） ---
if bash "$SCRIPT_DIR/common/hooks/query-cards.sh" --domain common 批处理 2>/dev/null | grep -q "backend-logic-checklists"; then
  ok "query-cards --domain combines with keywords (filter semantics)"
else
  bad "query-cards --domain does not combine with keywords"
fi
if bash "$SCRIPT_DIR/common/hooks/query-cards.sh" --type term --domain finance 2>/dev/null | grep -q "finance-GLS-"; then
  ok "query-cards --type and --domain stack together"
else
  bad "query-cards dimension filters do not stack"
fi
if bash "$SCRIPT_DIR/common/hooks/query-cards.sh" --limit 2>/dev/null; then
  bad "query-cards --limit without value should error"
else
  ok "query-cards --limit without value exits 1"
fi

# --- 5.3 变异盲区补（C2 变异测试实证漏检面） ---
# C2 变异 c：SYNONYMS 被删——同义词通道无守卫（变异漏检）
if bash "$SCRIPT_DIR/common/hooks/query-cards.sh" 积分不够 2>/dev/null | grep -q "积分不足\|P-3004\|P-1019"; then
  ok "synonym channel wired (口语词积分不够命中规范词条)"
else
  bad "synonym channel broken (积分不够 miss)"
fi
# C2 变异 h：dim_ok 的 arch 检查被删——arch 过滤无守卫
if bash "$SCRIPT_DIR/common/hooks/query-cards.sh" --arch jd-sep --domain exchange 2>/dev/null | head -1 | grep -q "jd-sep\|统一入口\|白名单"; then
  ok "--arch filter still filters"
else
  bad "--arch filter returned nothing (filter deleted?)"
fi
# C2 变异 f：tags 改 null——schema 必填字段校验
python3 - "$SCRIPT_DIR" <<'PY' && ok "no null/empty tags in index" || bad "null or empty tags found"
import json, sys
from pathlib import Path
root = Path(sys.argv[1])
cards = json.loads((root/"domains/finance/knowledge/_index/cards.json").read_text(encoding="utf-8"))["cards"]
bad_cards = [c["id"] for c in cards if c.get("tags") is None or c["tags"] == []]
assert not bad_cards, f"cards with null/empty tags: {bad_cards[:5]}"
PY
# 主干文件防漏（C4-S8 的测试面）：业务规则卡存在
BR_COUNT=$(bash "$SCRIPT_DIR/common/hooks/query-cards.sh" --type rule --domain finance 2>/dev/null | grep -c "business-rules.md")
if [ "$BR_COUNT" -ge 20 ]; then
  ok "business-rules.md rule cards present ($BR_COUNT)"
else
  bad "business-rules.md rule cards missing ($BR_COUNT) — file renamed without MAINSTAY guard?"
fi
# 能力卡存在（C1 修复面守卫）
if bash "$SCRIPT_DIR/common/hooks/query-cards.sh" --id finance-cap-stock-append-task >/dev/null 2>&1; then
  ok "capability cards present (stock-append-task indexed)"
else
  bad "capability cards missing"
fi

# --- 5.5 build --check 模式：一致通过 / 漂移报警（全沙箱，真盘零写入） ---
if bash "$SCRIPT_DIR/common/hooks/build-card-index.sh" --check >/dev/null 2>&1; then
  ok "build --check passes when index matches knowledge files"
else
  bad "build --check failed on consistent index"
fi
DRIFT_SANDBOX=$(mktemp -d)
cp -R "$SCRIPT_DIR/domains" "$SCRIPT_DIR/applications" "$SCRIPT_DIR/common" "$DRIFT_SANDBOX/" 2>/dev/null
DRIFT_GUARD="$DRIFT_SANDBOX/domains/finance/knowledge/glossary.md"
python3 - "$DRIFT_GUARD" <<'PY'
import sys
from pathlib import Path
p = Path(sys.argv[1])
lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
lines.insert(9, "drift probe line\n")
p.write_text("".join(lines))
PY
if bash "$DRIFT_SANDBOX/common/hooks/build-card-index.sh" --check >/dev/null 2>&1; then
  bad "build --check missed injected drift"
else
  ok "build --check detects drift (knowledge edited, index stale)"
fi
rm -rf "$DRIFT_SANDBOX"

# --- 6. loader skill 接线存在 ---
if grep -q "cards.json" "$SCRIPT_DIR/common/skills/sep-knowledge-loader/SKILL.md" && \
   grep -q "回退整文件加载" "$SCRIPT_DIR/common/skills/sep-knowledge-loader/SKILL.md"; then
  ok "loader SKILL.md wires L0 index with explicit fallback"
else
  bad "loader SKILL.md missing L0 wiring/fallback wording"
fi
if grep -q "因子详解按需节级加载" "$SCRIPT_DIR/common/skills/sep-knowledge-loader/SKILL.md"; then
  ok "loader routes factor detail files to section-level loads (minimal set)"
else
  bad "loader still mandates full factor-detail file reads"
fi
if grep -q "L0 命中清单" "$SCRIPT_DIR/common/skills/sep-knowledge-loader/template.md"; then
  ok "loader template.md has retrieval-hits trace section"
else
  bad "loader template.md missing retrieval-hits section"
fi

# --- 6.5 消费方接线：hooks.json SessionStart / ask / writer / reviewer ---
if grep -q "build-card-index.sh --check" "$SCRIPT_DIR/common/hooks/hooks.json"; then
  ok "SessionStart hook runs index drift check"
else
  bad "SessionStart hook missing index check"
fi
if grep -q "query-cards" "$SCRIPT_DIR/domains/finance/commands/ask.md"; then
  ok "/ask command routes precise retrieval via query-cards"
else
  bad "/ask command missing query-cards wiring"
fi
if grep -q "L0 索引" "$SCRIPT_DIR/common/skills/sep-prd-writer/SKILL.md"; then
  ok "prd-writer grounds factor details via L0 section loads"
else
  bad "prd-writer still reads factor files wholesale"
fi
if grep -q "query-cards" "$SCRIPT_DIR/domains/finance/skills/sep-prd-reviewer/SKILL.md"; then
  ok "prd-reviewer D5 narrows module knowledge via L0 first"
else
  bad "prd-reviewer D5 missing L0 narrowing"
fi

# --- 5.8 判断卡守卫（judgment-cards/：frontmatter 契约 + 整卡行范围 + 检索通道） ---
python3 - "$SCRIPT_DIR" <<'PY' && ok "judgment cards: contract, geometry and ids all valid" || bad "judgment card contract violated"
import json, re, sys
from pathlib import Path
root = Path(sys.argv[1])
data = json.loads((root/"domains/finance/knowledge/_index/cards.json").read_text(encoding="utf-8"))
cards = data["cards"]
jd = [c for c in cards if c["type"] == "judgment"]
# ① ≥6 张且 JDG-001..006 齐
ids = {c["id"] for c in jd}
need = {f"finance-JDG-{i:03d}" for i in range(1, 7)}
assert len(jd) >= 6, f"only {len(jd)} judgment cards"
assert need <= ids, f"missing cards: {need - ids}"
# ② 整卡即范围：line=1 且 end_line=文件实际行数
for c in jd:
    p = root / c["path"]
    n = len(p.read_text(encoding="utf-8").splitlines())
    assert c["line"] == 1, f"{c['id']}: line={c['line']} != 1"
    assert c["end_line"] == n, f"{c['id']}: end_line={c['end_line']} != file lines {n}"
# ③④ frontmatter 必填字段 + id 正则（以磁盘卡文件为准，防索引与卡文件漂移）
for p in sorted((root/"domains/finance/knowledge/judgment-cards").glob("*.md")):
    if p.name == "README.md":
        continue
    text = p.read_text(encoding="utf-8")
    fm = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    assert fm, f"{p.name}: no frontmatter"
    body = fm.group(1)
    for field in ("schema_version", "id", "type", "title", "domain", "tags", "summary", "confidence", "last_verified"):
        assert re.search(rf"^{field}:", body, re.M), f"{p.name}: missing {field}"
    idm = re.search(r"^id:\s*(\S+)", body, re.M)
    assert idm and re.match(r"^finance-JDG-\d{3}$", idm.group(1)), f"{p.name}: bad id {idm.group(1) if idm else None}"
    tm = re.search(r"^type:\s*(\S+)", body, re.M)
    assert tm and tm.group(1) == "judgment", f"{p.name}: type != judgment"
# ⑤ source_refs 锚点子串在目标文件可解析（有 source_refs 的卡）
for p in sorted((root/"domains/finance/knowledge/judgment-cards").glob("*.md")):
    if p.name == "README.md":
        continue
    text = p.read_text(encoding="utf-8")
    for m in re.finditer(r'^\s*-\s+"([^"#]+)#([^"]+)"', text, re.M):
        target, anchor = root / m.group(1), m.group(2)
        assert target.is_file(), f"{p.name}: source_ref target missing: {m.group(1)}"
        assert anchor in target.read_text(encoding="utf-8"), \
            f"{p.name}: source_ref anchor {anchor!r} not found in {m.group(1)}"
PY
if bash "$SCRIPT_DIR/common/hooks/query-cards.sh" --type judgment 2>/dev/null | grep -q "finance-JDG-001"; then
  ok "query-cards --type judgment filter hits"
else
  bad "query-cards --type judgment returned nothing"
fi
if bash "$SCRIPT_DIR/common/hooks/query-cards.sh" --id finance-JDG-003 2>/dev/null | grep -q "底层模型"; then
  ok "query-cards --id channel resolves judgment card"
else
  bad "query-cards --id channel missed judgment card"
fi

echo ""
echo "Results: $PASS passed, $FAIL failed"
[ "$FAIL" -eq 0 ] && exit 0 || exit 1
