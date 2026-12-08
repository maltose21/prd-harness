#!/usr/bin/env bash
# Shared helpers for Claude/Codex hook command input.
# Supports both legacy tests (CLAUDE_FILE_PATH + raw stdin content) and real
# hook payloads on stdin: {"tool_input":{"file_path":"...","content":"..."}}
# or {"toolInput":{"filePath":"...","content":"..."}}.
# Accepts both snake_case and camelCase tool fields because different hook
# producers may emit file_path/old_string/new_string or filePath/oldString/newString.
# Also reconstructs Edit/MultiEdit payloads from old/new edit pairs.

hook_read_stdin() {
  cat
}

hook_extract_file_paths() {
  local payload="$1"
  local fallback="${2:-}"
  printf '%s' "$payload" | python3 -c '
from __future__ import annotations

import json
import re
import sys

fallback = sys.argv[1]
raw = sys.stdin.read()
paths = []
try:
    data = json.loads(raw)
except Exception:
    data = None
if isinstance(data, dict):
    tool_input = data.get("tool_input")
    if not isinstance(tool_input, dict):
        tool_input = data.get("toolInput")
    input_data = tool_input if isinstance(tool_input, dict) else data
    direct = input_data.get("file_path") or input_data.get("filePath") or input_data.get("path")
    if isinstance(direct, str) and direct:
        paths.append(direct)
    if not paths and input_data is not data:
        for key in ("file_path", "filePath", "path"):
            value = data.get(key)
            if isinstance(value, str) and value:
                paths.append(value)
                break
    for key in ("patch", "input", "command"):
        value = input_data.get(key)
        if isinstance(value, list):
            value = "\n".join(str(item) for item in value)
        if not isinstance(value, str):
            continue
        paths += re.findall(r"^\*\*\* (?:Add|Update|Delete) File: (.+)$", value, re.M)
        paths += re.findall(r"^\*\*\* Move to: (.+)$", value, re.M)
if not paths and fallback:
    paths.append(fallback)
for path in dict.fromkeys(paths):
    print(path)
' "$fallback"
}

hook_extract_file_path() {
  local payload="$1"
  local fallback="${2:-}"
  local path
  while IFS= read -r path; do
    printf '%s' "$path"
    return 0
  done < <(hook_extract_file_paths "$payload" "$fallback")
}

hook_resolve_file_path() {
  local path="$1"
  if [ -z "$path" ]; then
    return 0
  fi
  case "$path" in
    /*) printf '%s' "$path" ;;
    *)
      if [ -n "${CLAUDE_PROJECT_DIR:-}" ]; then
        printf '%s/%s' "${CLAUDE_PROJECT_DIR%/}" "$path"
      else
        printf '%s' "$path"
      fi
      ;;
  esac
}

hook_is_prd_draft_artifact_path() {
  local path="$1"
  [[ "$path" =~ (^|/)docs/prd/.*/draft/v[0-9]+([.][0-9]+)?[.]md$ ]]
}

hook_is_prd_design_feature_list_artifact_path() {
  local path="$1"
  [[ "$path" =~ (^|/)docs/prd/.*/design/feature-list-v[0-9]+([.][0-9]+)?[.]md$ ]]
}

hook_is_prd_deliver_artifact_path() {
  local path="$1"
  [[ "$path" =~ (^|/)docs/prd/.*/deliver/final[.]md$ ]]
}

hook_extract_write_content() {
  local payload="$1"
  printf '%s' "$payload" | python3 -c '
from __future__ import annotations

import json
import os
import sys
from pathlib import Path


def resolve_path(value: str) -> Path:
    path = Path(value)
    if path.is_absolute():
        return path
    project_dir = os.environ.get("CLAUDE_PROJECT_DIR")
    if project_dir:
        return Path(project_dir) / path
    return path

raw = sys.stdin.read()
try:
    data = json.loads(raw)
except Exception:
    sys.stdout.write(raw)
    raise SystemExit(0)

content = None
if isinstance(data, dict):
    tool_input = data.get("tool_input")
    if not isinstance(tool_input, dict):
        tool_input = data.get("toolInput")
    input_data = tool_input if isinstance(tool_input, dict) else data
    content = input_data.get("content")
    if content is None:
        path = input_data.get("file_path") or input_data.get("filePath") or input_data.get("path")
        old = input_data.get("old_string") if input_data.get("old_string") is not None else input_data.get("oldString")
        new = input_data.get("new_string") if input_data.get("new_string") is not None else input_data.get("newString")
        edits = input_data.get("edits")
        if isinstance(path, str) and isinstance(edits, list):
            try:
                file_content = resolve_path(path).read_text(errors="ignore")
            except OSError:
                file_content = ""
            missing_new_values = []
            for edit in edits:
                if not isinstance(edit, dict):
                    continue
                old_value = edit.get("old_string") if edit.get("old_string") is not None else edit.get("oldString")
                new_value = edit.get("new_string") if edit.get("new_string") is not None else edit.get("newString")
                if not isinstance(old_value, str) or not isinstance(new_value, str):
                    continue
                if old_value in file_content:
                    if edit.get("replace_all") is True or edit.get("replaceAll") is True:
                        file_content = file_content.replace(old_value, new_value)
                    else:
                        file_content = file_content.replace(old_value, new_value, 1)
                else:
                    missing_new_values.append(new_value)
            if missing_new_values:
                file_content = file_content + "\n" + "\n".join(missing_new_values)
            content = file_content
        elif isinstance(path, str) and isinstance(old, str) and isinstance(new, str):
            try:
                file_content = resolve_path(path).read_text(errors="ignore")
            except OSError:
                file_content = ""
            if old in file_content:
                content = file_content.replace(old, new, 1)
            else:
                content = new
        elif isinstance(path, str) and resolve_path(path).is_file():
            try:
                content = resolve_path(path).read_text(errors="ignore")
            except OSError:
                content = None

if content is None:
    sys.stdout.write(raw)
elif isinstance(content, str):
    sys.stdout.write(content)
else:
    sys.stdout.write(str(content))
'
}
