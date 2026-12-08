#!/usr/bin/env bash
# Test: card schema validator (hooks/validate-card-schema.sh) and card index builder (hooks/build-card-index.sh)
# Uses a temp knowledge root with fixture cards to test pass/fail paths deterministically.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PASS=0
FAIL=0

TMP_ROOT="$(mktemp -d)"
trap 'rm -rf "$TMP_ROOT"' EXIT

K="$TMP_ROOT/knowledge"
mkdir -p "$K/judgment-cards" "$K/core"

check() {
  local desc="$1" cmd="$2"
  if eval "$cmd" >/dev/null 2>&1; then
    echo "  ✅ PASS: $desc"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc"
    FAIL=$((FAIL + 1))
  fi
}

echo "=== Test Suite: card schema & index ==="

# ---------- fixtures ----------
cat > "$K/core/recommendation.md" <<'EOF'
# Core 知识：推荐域

> 来源：代码分析

## E卡与购物卡推档位核心差异

正文内容。

## 推档位前置条件

正文内容。
EOF

GOOD_CARD='---
schema_version: 1
id: REC-JDG-001
type: judgment
title: 推档位·上浮与赠金
domain: recommendation
tags: [推档位, 上浮]
summary: 测试用合法卡。
confidence: code_backed
source_refs:
  - "knowledge/core/recommendation.md#推档位前置条件"
last_verified: __TODAY__ # keep fresh for staleness scan
related: []
code_refs:
  - symbol: doDecideCalMode
    grep_hint: "doDecideCalMode"
---

# 判断卡：测试

## 结构
内容
'

TODAY="$(date +%F)"
GOOD_CARD="${GOOD_CARD/__TODAY__/$TODAY}"
printf '%s\n' "$GOOD_CARD" > "$K/judgment-cards/good.md"

# ---------- validator: pass case ----------
out="$(bash "$REPO_ROOT/hooks/validate-card-schema.sh" "$K" 2>&1)" && rc=0 || rc=$?
check "validator passes valid card" "[ '$rc' -eq 0 ] && echo \"\$out\" | grep -q '未发现 Schema 问题'"

# ---------- validator: freshness boundary remains 30 days ----------
BOUNDARY_DATE="$(python3 -I -c 'from datetime import date, timedelta; print((date.today() - timedelta(days=30)).isoformat())')"
BOUNDARY_CARD="${GOOD_CARD/last_verified: $TODAY/last_verified: $BOUNDARY_DATE}"
printf '%s\n' "$BOUNDARY_CARD" > "$K/judgment-cards/good.md"
out="$(bash "$REPO_ROOT/hooks/validate-card-schema.sh" "$K" 2>&1)" && rc=0 || rc=$?
check "validator accepts exactly 30-day-old card" "[ '$rc' -eq 0 ] && echo \"\$out\" | grep -q '未发现 Schema 问题'"
STALE_DATE="$(python3 -I -c 'from datetime import date, timedelta; print((date.today() - timedelta(days=31)).isoformat())')"
STALE_CARD="${GOOD_CARD/last_verified: $TODAY/last_verified: $STALE_DATE}"
printf '%s\n' "$STALE_CARD" > "$K/judgment-cards/good.md"
out="$(bash "$REPO_ROOT/hooks/validate-card-schema.sh" "$K" 2>&1)" && rc=0 || rc=$?
check "validator warns on 31-day-old card" "[ '$rc' -eq 3 ] && echo \"\$out\" | grep -q 'last_verified 已超 30 天'"
printf '%s\n' "$GOOD_CARD" > "$K/judgment-cards/good.md"

# ---------- validator: orphan list-item crash (list value in enum set) ----------
printf '%s\n' '---
schema_version: 1
id: REC-JDG-004
type: judgment
title: t
domain: recommendation
tags: [a]
summary: s.
confidence:
source_refs:
  - "knowledge/core/recommendation.md#推档位前置条件"
last_verified: 2026-09-28
related: []
---
x' > "$K/judgment-cards/orphan.md"
out="$(bash "$REPO_ROOT/hooks/validate-card-schema.sh" "$K" 2>&1)" && rc=0 || rc=$?
check "validator reports schema error on orphan list values (no traceback)" "[ '$rc' -eq 2 ] && echo \"\$out\" | grep -q '键值结构被破坏'"

# ---------- builder: fenced code block headings are not anchors ----------
FENCE="$(printf '\140\140\140')"   # three backticks, escaped for the raw-backtick lint
cat > "$K/core/fenced.md" <<EOF
# Core 知识：围栏测试

## 真节

正文。

${FENCE}text
## 围栏里的假标题
${FENCE}

## 第二真节

正文。
EOF
bash "$REPO_ROOT/hooks/build-card-index.sh" "$K" >/dev/null
check "builder skips fenced ## headings" "! grep -q '围栏里的假标题' '$K/_index/cards.json' && grep -q '真节' '$K/_index/cards.json'"

rm -f "$K/core/fenced.md" "$K/judgment-cards/orphan.md"
bash "$REPO_ROOT/hooks/build-card-index.sh" "$K" >/dev/null 2>&1 || true

# ---------- validator: missing frontmatter ----------
printf '# 判断卡：无 frontmatter\n\n## 结构\n内容\n' > "$K/judgment-cards/nofm.md"
out="$(bash "$REPO_ROOT/hooks/validate-card-schema.sh" "$K" 2>&1)" && rc=0 || rc=$?
check "validator flags missing frontmatter" "[ '$rc' -eq 2 ] && echo \"\$out\" | grep -q '缺 frontmatter'"
rm "$K/judgment-cards/nofm.md"

# ---------- validator: duplicate id ----------
printf '%s\n' "$GOOD_CARD" > "$K/judgment-cards/dup.md"
out="$(bash "$REPO_ROOT/hooks/validate-card-schema.sh" "$K" 2>&1)" && rc=0 || rc=$?
check "validator flags duplicate id" "[ '$rc' -eq 2 ] && echo \"\$out\" | grep -q 'id 重复'"
rm "$K/judgment-cards/dup.md"

# ---------- validator: bad confidence enum ----------
sed 's/confidence: code_backed/confidence: maybe/' "$K/judgment-cards/good.md" > "$K/judgment-cards/badconf.md"
out="$(bash "$REPO_ROOT/hooks/validate-card-schema.sh" "$K" 2>&1)" && rc=0 || rc=$?
check "validator flags bad confidence enum" "[ '$rc' -eq 2 ] && echo \"\$out\" | grep -q 'confidence 枚举不合法'"
rm "$K/judgment-cards/badconf.md"

# ---------- validator: missing source_refs on code_backed ----------
sed '/^source_refs:/,+1d' "$K/judgment-cards/good.md" > "$K/judgment-cards/nosrc.md"
out="$(bash "$REPO_ROOT/hooks/validate-card-schema.sh" "$K" 2>&1)" && rc=0 || rc=$?
check "validator flags code_backed without source_refs" "[ '$rc' -eq 2 ] && echo \"\$out\" | grep -q 'code_backed 卡必须带 source_refs'"
rm "$K/judgment-cards/nosrc.md"

# ---------- validator: anchor not found ----------
sed 's/#推档位前置条件/#不存在的锚点/' "$K/judgment-cards/good.md" > "$K/judgment-cards/badanchor.md"
out="$(bash "$REPO_ROOT/hooks/validate-card-schema.sh" "$K" 2>&1)" && rc=0 || rc=$?
check "validator flags unresolved anchor" "[ '$rc' -eq 2 ] && echo \"\$out\" | grep -q '锚点未命中'"
rm "$K/judgment-cards/badanchor.md"

# ---------- validator: dangling related ref ----------
sed 's/^related: \[\]/related: [REC-JDG-999]/' "$K/judgment-cards/good.md" > "$K/judgment-cards/badrel.md"
out="$(bash "$REPO_ROOT/hooks/validate-card-schema.sh" "$K" 2>&1)" && rc=0 || rc=$?
check "validator flags dangling related ref" "[ '$rc' -eq 2 ] && echo \"\$out\" | grep -q '悬空引用'"
rm "$K/judgment-cards/badrel.md"

# ---------- builder: code_refs merge survives when code_refs is NOT the last key ----------
printf '%s\n' '---
schema_version: 1
id: REC-JDG-004
type: judgment
title: midkey
domain: recommendation
tags: [a]
summary: s.
confidence: code_backed
source_refs:
  - "knowledge/core/recommendation.md#推档位前置条件"
last_verified: 2026-09-28
related: []
code_refs:
  - symbol: doA
    grep_hint: doA
  - symbol: doB
    grep_hint: doB
---
x' > "$K/judgment-cards/midkey.md"
bash "$REPO_ROOT/hooks/build-card-index.sh" "$K" >/dev/null
MID_OK="$(python3 - "$K/_index/cards.json" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
j = [c for c in d["cards"] if c["id"] == "REC-JDG-004"]
ok = j and j[0]["code_refs"] == ["symbol: doA | grep_hint: doA", "symbol: doB | grep_hint: doB"]
print("OK" if ok else "BAD:" + repr(j[0]["code_refs"] if j else None))
PY
)"
check "builder merges code_refs pairs even when not last key" "grep -qx 'OK' <<< \"\$MID_OK\""
rm "$K/judgment-cards/midkey.md"
bash "$REPO_ROOT/hooks/build-card-index.sh" "$K" >/dev/null

# ---------- index builder ----------
bash "$REPO_ROOT/hooks/build-card-index.sh" "$K" >/dev/null
check "index builds cards.json" "[ -f '$K/_index/cards.json' ]"
python3 - "$K/_index/cards.json" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
cards = d["cards"]
assert any(c["id"] == "REC-JDG-001" and c["confidence"] == "code_backed" for c in cards), "card entry missing"
assert any(c["type"] == "section" and c["anchor"] == "推档位前置条件" for c in cards), "section anchor missing"
assert any(c["type"] == "section" and c["anchor"] == "推档位前置条件" and c["line"] == 9 for c in cards), "anchor line wrong"
PY
check "index contains judgment card + section anchors with correct lines" "true"

# anchor line regression: recompute and compare
LINE="$(grep -n '^## 推档位前置条件' "$K/core/recommendation.md" | cut -d: -f1)"
IDX_OUT="$TMP_ROOT/idx_line.txt"
python3 - "$K/_index/cards.json" > "$IDX_OUT" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
print([c for c in d["cards"] if c["anchor"] == "推档位前置条件"][0]["line"])
PY
IDX_LINE="$(cat "$IDX_OUT")"
check "anchor line matches grep" "[ '$IDX_LINE' = '$LINE' ]"

# ---------- real repo: current cards must pass ----------
out="$(bash "$REPO_ROOT/hooks/validate-card-schema.sh" 2>&1)" && rc=0 || rc=$?
check "real repo judgment cards pass schema (no hard findings)" "[ '$rc' -eq 0 ] || [ '$rc' -eq 3 ]"

bash "$REPO_ROOT/hooks/build-card-index.sh" >/dev/null
check "real repo index builds" "[ -f '$REPO_ROOT/knowledge/_index/cards.json' ]"

# ---------- query-cards: keyword / id / domain / miss ----------
out="$(bash "$REPO_ROOT/hooks/query-cards.sh" 推档位 上浮 2>/dev/null)" && rc=0 || rc=$?
check "query-cards keyword AND hit returns judgment card" "[ '$rc' -eq 0 ] && echo \"\$out\" | grep -q 'REC-JDG-001' && echo \"\$out\" | grep -q 'recommendation-recharge-tiers.md'"

out="$(bash "$REPO_ROOT/hooks/query-cards.sh" --id REC-JDG-003 2>/dev/null)" && rc=0 || rc=$?
check "query-cards id lookup hits cart-group card" "[ '$rc' -eq 0 ] && echo \"\$out\" | grep -q 'cart-group-recommend-vs-jmjy'"

out="$(bash "$REPO_ROOT/hooks/query-cards.sh" --domain meal-card 2>/dev/null)" && rc=0 || rc=$?
check "query-cards domain filter returns meal-card entries" "[ '$rc' -eq 0 ] && echo \"\$out\" | grep -q 'core/meal-card.md' && echo \"\$out\" | grep -q 'MEA-JDG-002'"

out="$(bash "$REPO_ROOT/hooks/query-cards.sh" 完全不存在的关键词 2>/dev/null)" && rc=0 || rc=$?
check "query-cards miss exits 1" "[ '$rc' -eq 1 ]"

# ---------- query-cards: grep body fallback + empty query rejection ----------
out="$(bash "$REPO_ROOT/hooks/query-cards.sh" --grep 信用充 2>/dev/null)" && rc=0 || rc=$?
check "query-cards grep fallback resolves body hits to sections" "[ '$rc' -eq 0 ] && echo \"\$out\" | grep -q 'core/global.md' && echo \"\$out\" | grep -q 'core/meal-card.md'"

out="$(bash "$REPO_ROOT/hooks/query-cards.sh" --grep doDecideCalMode 2>/dev/null)" && rc=0 || rc=$?
check "query-cards grep fallback hits judgment card and core section" "[ '$rc' -eq 0 ] && echo \"\$out\" | grep -q 'REC-JDG-00' && echo \"\$out\" | grep -q 'core/recommendation.md'"

out="$(bash "$REPO_ROOT/hooks/query-cards.sh" --grep "" 2>/dev/null)" && rc=0 || rc=$?
check "query-cards rejects empty grep query" "[ '$rc' -eq 1 ]"

# output line count matches index entries for domain mode
NIDX_OUT="$TMP_ROOT/nidx.txt"
python3 - "$REPO_ROOT/knowledge/_index/cards.json" > "$NIDX_OUT" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
print(sum(1 for c in d["cards"] if c["domain"] == "meal-card"))
PY
n_idx="$(cat "$NIDX_OUT")"
n_out="$(bash "$REPO_ROOT/hooks/query-cards.sh" --domain meal-card 2>/dev/null | wc -l)"
n_out="${n_out// /}"
check "query-cards domain output count matches index" "[ '$n_idx' -eq '$n_out' ]"

# ---------- postwrite hook triggers card-index refresh on indexed layers ----------
out="$(bash "$REPO_ROOT/hooks/check-knowledge-postwrite.sh" knowledge/judgment-cards/monthly-card-multi-unit.md 2>&1)" && rc=0 || rc=$?
check "postwrite hook rebuilds card index on judgment card write" "echo \"\$out\" | grep -q '\[card-index\]' && echo \"\$out\" | grep -q '已重生成 knowledge/_index/cards.json'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
