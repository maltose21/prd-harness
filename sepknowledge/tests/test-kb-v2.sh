#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REAL_KB="$ROOT/domains/finance/knowledge"
TMP_DIR="$(mktemp -d /tmp/sepknowledge-kb-v2.XXXXXX)"
SANDBOX_KB="$TMP_DIR/knowledge"
REPORT="$TMP_DIR/lint.json"
ARTIFACTS=(index.json slot-map.json _usage/usage.jsonl _usage/usage-agg.json)
trap 'rm -rf "$TMP_DIR"' EXIT

snapshot_real_artifacts() {
  python3 - "$REAL_KB" "${ARTIFACTS[@]}" <<'PY'
import hashlib
import sys
from pathlib import Path

root = Path(sys.argv[1])
for rel in sys.argv[2:]:
    print(f"{hashlib.sha256((root / rel).read_bytes()).hexdigest()}  {rel}")
PY
}

snapshot_real_artifacts >"$TMP_DIR/real.before"
cp -R "$REAL_KB" "$SANDBOX_KB"
python3 "$ROOT/common/hooks/kb_v2.py" rebuild \
  --project-root "$ROOT" --kb-root "$SANDBOX_KB" >/dev/null
python3 "$ROOT/common/hooks/kb_v2.py" lint \
  --project-root "$ROOT" --kb-root "$SANDBOX_KB" >"$REPORT"
snapshot_real_artifacts >"$TMP_DIR/real.after"
if ! cmp -s "$TMP_DIR/real.before" "$TMP_DIR/real.after"; then
  echo "kb-v2: real knowledge artifacts changed during isolated test" >&2
  diff -u "$TMP_DIR/real.before" "$TMP_DIR/real.after" >&2 || true
  exit 1
fi

python3 - "$REPORT" <<'PY'
import json,sys
r=json.load(open(sys.argv[1]))
assert r['ok'], [c for c in r['checks'] if not c['pass']]
assert r['card_count'] > 0
assert len(r['checks']) == 11
print(f"kb-v2: {r['card_count']} cards, 11/11 PASS, {r['warning_count']} legacy wording warnings")
print("kb-v2: real index/slot-map/usage artifacts unchanged")
PY
