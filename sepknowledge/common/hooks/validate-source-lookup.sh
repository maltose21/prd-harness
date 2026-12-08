#!/usr/bin/env bash
# Hard-block PRD 正文写入: 《口径来源与查找记录》缺失或没真填就不许写正文。
# Called by hooks.json PreToolUse/Write|Edit as command type.
# Reads real hook JSON from stdin (tool_input.file_path). Exit 0 = pass, Exit 2 = block.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 "$SCRIPT_DIR/check_source_lookup.py" --hook
