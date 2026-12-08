#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REPORT="$(mktemp /tmp/sepknowledge-kb-v2-lint.XXXXXX.json)"
trap 'rm -f "$REPORT"' EXIT
bash "$ROOT/common/hooks/kb-v2.sh" rebuild >/dev/null
bash "$ROOT/common/hooks/kb-v2.sh" lint >"$REPORT"
python3 - "$REPORT" <<'PY'
import json,sys
r=json.load(open(sys.argv[1]))
assert r['ok'], [c for c in r['checks'] if not c['pass']]
assert r['card_count'] > 0
assert len(r['checks']) == 11
print(f"kb-v2: {r['card_count']} cards, 11/11 PASS, {r['warning_count']} legacy wording warnings")
PY
