#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
COMMAND="${1:-lint}"
if [ "$#" -gt 0 ]; then shift; fi
ARGS=(--project-root "$ROOT" --kb-root "$ROOT/domains/finance/knowledge")
if [ "$COMMAND" = "migrate" ]; then
  ARGS+=(--legacy-index "$ROOT/domains/finance/knowledge/_index/cards.json")
fi
exec python3 "$ROOT/common/hooks/kb_v2.py" "$COMMAND" "${ARGS[@]}" "$@"
