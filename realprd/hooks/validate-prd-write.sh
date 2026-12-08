#!/usr/bin/env bash
# Hard-block PRD/design writes containing code/technical terms.
# Called by hooks.json PreToolUse/Write as command type.
# Reads real hook JSON from stdin (tool_input.file_path/content). Legacy tests
# may still pass CLAUDE_FILE_PATH plus raw stdin content.
# Exit 0 = pass, Exit 2 = block.

FILE_PATH="${CLAUDE_FILE_PATH:-}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=/dev/null
. "$SCRIPT_DIR/lib-hook-input.sh"
. "$SCRIPT_DIR/lib-prd-tech-scan.sh"
. "$SCRIPT_DIR/lib-prd-deliver-scan.sh"
payload="$(hook_read_stdin)"
FILE_PATH="$(hook_extract_file_path "$payload" "$FILE_PATH")"

# Only validate product-facing PRD artifacts (design feature list, draft versions,
# and deliver final). Sidecars such as draft reasoning files stay out of scope.
if ! hook_is_prd_design_feature_list_artifact_path "$FILE_PATH" && ! hook_is_prd_draft_artifact_path "$FILE_PATH" && ! hook_is_prd_deliver_artifact_path "$FILE_PATH"; then
  exit 0
fi

content="$(hook_extract_write_content "$payload")"
content="$(normalize_prd_text "$content")"
KIND="draft"
case "$FILE_PATH" in
  */design/feature-list-v*.md) KIND="design" ;;
  */deliver/final.md) KIND="deliver" ;;
esac

if [ "$KIND" = "deliver" ]; then
  deliver_leaks="$(scan_prd_deliver_leaks "$content")"

  if [ -n "$deliver_leaks" ]; then
    echo -e "BLOCK: deliver版PRD包含draft分析层内容，请剥离后再写入：\n${deliver_leaks}" >&2
    exit 2
  fi
fi

# Strip @reasoning blocks before draft term checks: their alt-rejected field
# may legitimately name internal verification anchors in draft-only analysis.
# Design feature lists are business-language source artifacts, so their
# @reasoning blocks stay in scope and must not contain technical identifiers.
if [ "$KIND" = "draft" ]; then
  content=$(echo "$content" | awk '
    /<!--[[:space:]]*@reasoning/{skip=1}
    skip{if(/-->/){skip=0}; next}
    {print}
  ')
fi
violations=""

# §8 溯源记录 / §9 知识库变更提议 legitimately cite code class names as internal
# verification anchors (allowed by CLAUDE.md "技术信息仅供内部验证"). Exempt those
# two sections from the business-language term checks; §0-§7 and §10 stay in scope.
# (deliver/final.md has no §8/§9, so this is a no-op there — whole doc stays in scope.)
if [ "$KIND" = "draft" ]; then
  body=$(echo "$content" | awk '
    /^## 8[\. ]/{skip=1}
    /^## 9[\. ]/{skip=1}
    /^## 10[\. ]/{skip=0}
    /^## [0-7]([\. ]|$)/{skip=0}
    !skip{print}
  ')
else
  body="$content"
fi

violations="$(scan_prd_tech_terms "$body")"

if [ -n "$violations" ]; then
  echo -e "BLOCK: PRD中包含技术细节，请使用业务语言重写：\n${violations}" >&2
  exit 2
fi

exit 0
