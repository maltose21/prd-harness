#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VERIFY="$ROOT/hooks/verify-all.sh"
TMP="$(mktemp -d "${TMPDIR:-/tmp}/test-verify-all.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT

fail() {
  echo "FAIL: $*" >&2
  exit 1
}

bash -n "$VERIFY"
! grep -Fq '/Users/' "$VERIFY" || fail "verify-all contains a machine-specific absolute path"
! grep -Fq '/dev/null' "$VERIFY" || fail "verify-all swallows command output"
! grep -Eq '(^|[^[:alnum:]_-])engine/' "$VERIFY" || fail "verify-all still depends on an engine directory"
! grep -Fq 'validate-prd-source-coverage.sh' "$VERIFY" || fail "verify-all still enforces the legacy body Claim Ledger hook"
grep -Fq 'cmp "$ROOT/knowledge/_index/cards.json"' "$VERIFY" || fail "isolated index is not compared with the real index"
grep -Fq 'grep -q '\''WARNING'\'' "$log"' "$VERIFY" || fail "WARNING is not checked explicitly"

grep -Fq 'require_card_index || exit 1' "$VERIFY" || fail "missing or broken real index does not stop auto-rebuilding callers"

EVIDENCE="$ROOT/product-prd-framework/evidence_and_confidence_rules.md"
grep -Fq 'prd-by-type.md' "$EVIDENCE" || fail "current body authority is missing"
grep -Fq 'skills/jdbean-prd-reviewer/SKILL.md' "$EVIDENCE" || fail "current reviewer authority is missing"
grep -Fq 'process/' "$EVIDENCE" || fail "process evidence contract is missing"
! grep -Fq '正文关键结论引用对应 `claim_id`' "$EVIDENCE" || fail "body claim_id is still mandatory"
! grep -Fq '缺 ledger' "$EVIDENCE" || fail "missing ledger is still a rejection reason"

output="$(
  (
    source "$VERIFY"
    ck "visible output" "printf 'stdout-sentinel'; printf 'stderr-sentinel' >&2"
  ) 2>&1
)"
grep -Fq 'stdout-sentinel' <<<"$output" || fail "stdout was swallowed"
grep -Fq 'stderr-sentinel' <<<"$output" || fail "stderr was swallowed"

missing="$TMP/missing"
mkdir -p "$missing/hooks"
cp "$VERIFY" "$missing/hooks/verify-all.sh"
if (cd "$TMP" && bash "$missing/hooks/verify-all.sh") >"$TMP/missing.log" 2>&1; then
  fail "missing real index passed the read-only preflight"
fi
grep -Fq '避免查询脚本重建真实索引' "$TMP/missing.log" || fail "missing-index stop was not explained"
[ ! -e "$missing/knowledge/_index/cards.json" ] || fail "verify-all rebuilt a missing real index"

make_fixture() {
  local fixture="$1"
  mkdir -p "$fixture/hooks" "$fixture/knowledge/_index" \
    "$fixture/applications" "$fixture/capability-map" "$fixture/product-prd-framework" "$fixture/tmp"
  printf 'expected-index\n' >"$fixture/knowledge/_index/cards.json"
  cat >"$fixture/hooks/build-card-index.sh" <<'SH'
#!/usr/bin/env bash
set -uo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
printf '%s\n' "$FAKE_INDEX" >"$root/knowledge/_index/cards.json"
printf 'builder stdout\n'
printf 'builder stderr\n' >&2
if [ "${FAKE_WARNING:-0}" -eq 1 ]; then
  printf 'WARNING: synthetic warning\n' >&2
fi
SH
}

run_index_check() {
  local fixture="$1"
  local warning="$2"
  local generated="$3"
  (
    source "$VERIFY"
    ROOT="$fixture"
    VERIFY_TMP="$fixture/tmp"
    export FAKE_WARNING="$warning" FAKE_INDEX="$generated"
    check_card_index
  ) >"$fixture/result.log" 2>&1
}

clean="$TMP/clean"
make_fixture "$clean"
before="$(stat -f '%m:%z' "$clean/knowledge/_index/cards.json")"
run_index_check "$clean" 0 'expected-index' || {
  cat "$clean/result.log" >&2
  fail "clean isolated build was rejected"
}
after="$(stat -f '%m:%z' "$clean/knowledge/_index/cards.json")"
[ "$before" = "$after" ] || fail "real index metadata changed during isolated build"
grep -Fq 'builder stdout' "$clean/result.log" || fail "builder stdout was swallowed"
grep -Fq 'builder stderr' "$clean/result.log" || fail "builder stderr was swallowed"
grep -Fq 'expected-index' "$clean/knowledge/_index/cards.json" || fail "real index content changed"

warning="$TMP/warning"
make_fixture "$warning"
if run_index_check "$warning" 1 'expected-index'; then
  fail "WARNING build incorrectly passed"
fi
grep -Fq '索引构建包含 WARNING' "$warning/result.log" || fail "WARNING failure was not explained"
grep -Fq 'WARNING: synthetic warning' "$warning/result.log" || fail "WARNING detail was swallowed"

drift="$TMP/drift"
make_fixture "$drift"
if run_index_check "$drift" 0 'different-index'; then
  fail "index drift incorrectly passed"
fi
grep -Fq 'expected-index' "$drift/knowledge/_index/cards.json" || fail "drift check rewrote the real index"

echo "PASS: verify-all wiring, visible output, WARNING and isolated index checks"
