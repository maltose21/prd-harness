#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

bash "$SCRIPT_DIR/run-prd.sh"
ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

"$SCRIPT_DIR/test-rebuild-structure.sh" "$ROOT"

bash "$SCRIPT_DIR/test-verify-all.sh"
bash "$SCRIPT_DIR/test-prd-focused-writing.sh"
