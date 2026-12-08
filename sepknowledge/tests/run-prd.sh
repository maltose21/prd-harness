#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../common/hooks"
exec python3 -B -m unittest -q test_prd_flow test_source_lookup test_prd_focus test_kb_v2
