# RealPRD 方法论 Gap 优化 — 实施计划

> 历史参考：本计划曾按 Superpowers 执行流编写；当前仅作演进记录，不是当前执行指令源。若要恢复其中方案，必须先回到 `docs/superpowers/README.md` 的边界说明和当前 `commands/`、`skills/`、`hooks/`、`knowledge/` 核验。

**Goal:** 用姊妹项目「AI 协作五机制方法论」审计 RealPRD 找到的 gap，逐项修复——重点修复实测发现的「PreWrite 术语门禁从未生效」硬洞，补齐机制2自决闸/机制3推理门禁/机制4对抗闸/机制5投影数数。

**Architecture:** 三层优先级。P0 修执行层失效（hook 靠不存在的环境变量→改 stdin JSON 解析，不用 jq）；P1 补命中方法论失效模式的项（推理覆盖门禁、提问模式翻转、clean-context 对抗闸）；P2 增量完善（蓝图投影数数、字段位、深查补全、资损标记、敌意测试）。每项 TDD + 对抗验证。

**Tech Stack:** Bash（hook 脚本，POSIX + grep/sed，禁用 jq）、Markdown（CLAUDE.md/模板/agent 定义/knowledge 文件）、Claude Code hooks（PreToolUse/PostToolUse/Stop）。

**关键约束（实测得出，不可违反）：**
1. 本机 `jq` 是坏的 npm 包（缺 commander）——所有脚本用 grep/sed 解析 JSON，禁用 jq。
2. Claude Code 无 `CLAUDE_FILE_PATH` 环境变量——真实 hook 输入是 stdin JSON `{"tool_name":"...","tool_input":{"file_path":"...","content":"..."}}`。
3. 官方无 `MultiEdit` 工具——matcher 只需 `Write|Edit`。
4. PostToolUse 的 exit 2 不能 block（操作已执行）——硬拦必须在 PreToolUse。
5. 现有测试用 `export CLAUDE_FILE_PATH` 造了假前提——修脚本必须同步修测试，改喂真实 JSON。

---

## 阶段 P0：修复执行层失效（最高优先级）

### Task 1: 建 stdin JSON 解析公共函数（不用 jq）

**背景：** 多个 hook 脚本都要从 stdin JSON 抠 `file_path` 和 `content`。JSON 里 `content` 是转义字符串（`\n` `\"`）。抽一个公共 sourced 脚本，避免三处重复。

**Files:**
- Create: `hooks/lib/parse-hook-input.sh`
- Test: `hooks/__tests__/test-parse-hook-input.sh`

- [ ] **Step 1: 写失败测试**

```bash
#!/usr/bin/env bash
# Test: parse-hook-input.sh 能从真实 hook JSON 抠出 file_path 与 content。
set -uo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
LIB="$REPO_ROOT/hooks/lib/parse-hook-input.sh"
fail=0

# Case A: Write JSON — 取 file_path
json_a='{"tool_name":"Write","tool_input":{"file_path":"docs/prd/PRD-1/draft/v1.md","content":"line1\nline2 queryVirtualCard"}}'
fp="$(echo "$json_a" | { source "$LIB"; parse_file_path; })"
if [ "$fp" = "docs/prd/PRD-1/draft/v1.md" ]; then echo "PASS A: file_path"; else echo "FAIL A: 得 '$fp'"; fail=1; fi

# Case B: content 还原换行 + 含类名
body="$(echo "$json_a" | { source "$LIB"; parse_content; })"
if echo "$body" | grep -q "queryVirtualCard" && [ "$(echo "$body" | wc -l | tr -d ' ')" = "2" ]; then
  echo "PASS B: content 还原换行+类名"; else echo "FAIL B: body='$body'"; fail=1; fi

# Case C: Edit JSON — 无 content 字段，file_path 仍可取
json_c='{"tool_name":"Edit","tool_input":{"file_path":"docs/prd/PRD-1/draft/v1.md","old_string":"a","new_string":"b queryVirtualCard"}}'
fp="$(echo "$json_c" | { source "$LIB"; parse_file_path; })"
if [ "$fp" = "docs/prd/PRD-1/draft/v1.md" ]; then echo "PASS C: Edit file_path"; else echo "FAIL C: 得 '$fp'"; fail=1; fi

# Case D: 路径含特殊字符不误伤（下划线/连字符）
json_d='{"tool_name":"Write","tool_input":{"file_path":"docs/prd/PRD-2026-017/deliver/final.md","content":"x"}}'
fp="$(echo "$json_d" | { source "$LIB"; parse_file_path; })"
if [ "$fp" = "docs/prd/PRD-2026-017/deliver/final.md" ]; then echo "PASS D"; else echo "FAIL D: 得 '$fp'"; fail=1; fi

exit $fail
```

- [ ] **Step 2: 运行测试确认失败**

Run: `bash hooks/__tests__/test-parse-hook-input.sh`
Expected: FAIL（`parse-hook-input.sh` 不存在，source 报错）

- [ ] **Step 3: 写实现**

```bash
#!/usr/bin/env bash
# Shared helpers to parse Claude Code hook stdin JSON WITHOUT jq
# (this machine's jq is a broken npm shim). Reads full stdin once into
# HOOK_INPUT_JSON, then exposes accessors.
#
# Hook stdin shape (PreToolUse/PostToolUse):
#   {"tool_name":"Write","tool_input":{"file_path":"...","content":"..."}}
#   {"tool_name":"Edit","tool_input":{"file_path":"...","old_string":"...","new_string":"..."}}
#
# NOTE: content/new_string are JSON-escaped strings. parse_content unescapes
# \n \t \" \\ so downstream grep sees real newlines.

# Read stdin once; callers source this then call parse_*.
HOOK_INPUT_JSON="$(cat)"

# Extract tool_input.file_path — first "file_path":"..." occurrence.
# grep -o the quoted value, then strip the key and quotes with sed.
parse_file_path() {
  echo "$HOOK_INPUT_JSON" \
    | grep -oE '"file_path"[[:space:]]*:[[:space:]]*"[^"]*"' \
    | head -1 \
    | sed -E 's/.*"file_path"[[:space:]]*:[[:space:]]*"([^"]*)".*/\1/'
}

# Extract tool_input.content and unescape JSON string escapes.
# Uses a Perl-free approach: pull the content value (which may contain escaped
# quotes \" so we match up to an unescaped closing quote), then unescape.
parse_content() {
  # Grab everything after "content":" up to the closing unescaped quote.
  # Strategy: use sed to isolate, then printf %b-style unescape via sed.
  local raw
  raw="$(echo "$HOOK_INPUT_JSON" | sed -nE 's/.*"content"[[:space:]]*:[[:space:]]*"(.*)"[[:space:]]*}[[:space:]]*}?[[:space:]]*$/\1/p')"
  # Unescape common JSON escapes. Order matters: do \\ last.
  raw="${raw//\\n/$'\n'}"
  raw="${raw//\\t/$'\t'}"
  raw="${raw//\\\"/\"}"
  raw="${raw//\\\\/\\}"
  printf '%s' "$raw"
}
```

- [ ] **Step 4: 运行测试确认通过**

Run: `bash hooks/__tests__/test-parse-hook-input.sh`
Expected: PASS A/B/C/D 全绿

若 Case B 换行还原失败（`content` 内嵌 `}}` 导致 sed 贪婪匹配错误）：把 parse_content 的 sed 从贪婪 `(.*)"` 改为——先用 `grep -oE '"content"[[:space:]]*:[[:space:]]*"([^"\\]|\\.)*"'` 抓「允许转义的字符串字面量」，再剥 key 与首尾引号，再做 unescape。用该更严谨版替换 Step 3 的 parse_content。

- [ ] **Step 5: Commit**

```bash
git add hooks/lib/parse-hook-input.sh hooks/__tests__/test-parse-hook-input.sh
git commit -m "feat(hooks): add jq-free stdin JSON parser for hook input

Claude Code has no CLAUDE_FILE_PATH env var; real hook input is stdin JSON.
This machine's jq is broken, so parse with grep/sed. Shared by term/source hooks."
```

---

### Task 2: 修复 validate-prd-write.sh（术语门禁根本失效）

**背景：** 实测 E2 证明现脚本对真实 JSON 输入 exit 0（放行含类名的 PRD）。改用 Task 1 的解析器。

**Files:**
- Modify: `hooks/validate-prd-write.sh:7,14`
- Modify: `hooks/__tests__/test-reasoning-strip.sh`（删假前提）

- [ ] **Step 1: 改测试为真实 JSON（先让它红）**

把 `hooks/__tests__/test-reasoning-strip.sh` 整体替换为：

```bash
#!/usr/bin/env bash
# Test: @reasoning 块内技术术语不触发 write-hook BLOCK；正文技术术语仍 BLOCK。
# Feeds REAL hook stdin JSON (no CLAUDE_FILE_PATH env — that var doesn't exist).
set -uo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HOOK="$REPO_ROOT/hooks/validate-prd-write.sh"
fail=0

# Case A: 技术术语只在 @reasoning 块内 → PASS (exit 0)
json_a='{"tool_name":"Write","tool_input":{"file_path":"docs/prd/PRD-TEST/draft/v1.md","content":"## 3. 功能需求\n### 3.1 结算页推档位\n<!-- @reasoning\ndecision: 判为决策类-选取型\nalt-rejected: 非选取型透传—排除，因 queryVirtualCard 不下放\nconfidence: 高\n-->\n- 业务规则：按订单金额推荐档位"}}'
echo "$json_a" | bash "$HOOK"; rc=$?
if [ $rc -eq 0 ]; then echo "PASS A: reasoning 内类名不 BLOCK"; else echo "FAIL A: 期望 0 得 $rc"; fail=1; fi

# Case B: 技术术语在正文 → BLOCK (exit 2)
json_b='{"tool_name":"Write","tool_input":{"file_path":"docs/prd/PRD-TEST/draft/v1.md","content":"## 3. 功能需求\n### 3.1 结算页推档位\n- 业务规则：调用 queryVirtualCard 查卡"}}'
echo "$json_b" | bash "$HOOK"; rc=$?
if [ $rc -eq 2 ]; then echo "PASS B: 正文类名仍 BLOCK"; else echo "FAIL B: 期望 2 得 $rc"; fail=1; fi

# Case C: 非 PRD 路径 → 直接放行 (exit 0)
json_c='{"tool_name":"Write","tool_input":{"file_path":"knowledge/core/global.md","content":"queryVirtualCard 是内部方法"}}'
echo "$json_c" | bash "$HOOK"; rc=$?
if [ $rc -eq 0 ]; then echo "PASS C: 非PRD路径放行"; else echo "FAIL C: 期望 0 得 $rc"; fail=1; fi

# Case D: Edit 场景注入类名（PreEdit，从落盘文件+new_string 检测）→ BLOCK
# 先造一个已存在的合规 draft，再模拟 Edit 注入
TMP_PRD="$REPO_ROOT/docs/prd/PRD-TEST/draft/v1.md"
mkdir -p "$(dirname "$TMP_PRD")"
echo "## 3. 功能需求" > "$TMP_PRD"
trap 'rm -rf "$REPO_ROOT/docs/prd/PRD-TEST"' EXIT
json_d='{"tool_name":"Edit","tool_input":{"file_path":"docs/prd/PRD-TEST/draft/v1.md","old_string":"## 3. 功能需求","new_string":"## 3. 功能需求\n- 调用 queryVirtualCard"}}'
echo "$json_d" | bash "$HOOK"; rc=$?
if [ $rc -eq 2 ]; then echo "PASS D: Edit 注入类名 BLOCK"; else echo "FAIL D: 期望 2 得 $rc"; fail=1; fi

exit $fail
```

- [ ] **Step 2: 运行测试确认失败**

Run: `bash hooks/__tests__/test-reasoning-strip.sh`
Expected: FAIL A（现脚本靠 CLAUDE_FILE_PATH，喂 JSON 时 FILE_PATH 空→exit 0，但 A 期望 0 会假过；B 期望 2 会 FAIL 因为放行了）。核心看 B/D 是否 FAIL。

- [ ] **Step 3: 改 validate-prd-write.sh**

把开头（第 1-14 行）替换为：

```bash
#!/usr/bin/env bash
# Hard-block PRD writes/edits containing code/technical terms.
# Called by hooks.json PreToolUse (Write|Edit) as command type.
# Reads hook stdin JSON; extracts file_path + the text to scan.
#   Write: scan tool_input.content (about-to-write full text)
#   Edit:  scan the on-disk file (pre-edit) + tool_input.new_string (the injection)
# Exit 0 = pass, Exit 2 = block.
LIB_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/lib" && pwd)"
source "$LIB_DIR/parse-hook-input.sh"   # reads stdin into HOOK_INPUT_JSON

FILE_PATH="$(parse_file_path)"

# Only validate PRD output files (draft versions and deliver final)
if [[ ! "$FILE_PATH" =~ docs/prd/.*/draft/v[0-9]+\.md$ ]] && [[ ! "$FILE_PATH" =~ docs/prd/.*/deliver/final\.md$ ]]; then
  exit 0
fi

# Determine text to scan by tool.
tool_name="$(echo "$HOOK_INPUT_JSON" | grep -oE '"tool_name"[[:space:]]*:[[:space:]]*"[^"]*"' | head -1 | sed -E 's/.*"([^"]*)"$/\1/')"
if [ "$tool_name" = "Edit" ]; then
  disk=""
  [ -f "$FILE_PATH" ] && disk="$(cat "$FILE_PATH")"
  newstr="$(echo "$HOOK_INPUT_JSON" | sed -nE 's/.*"new_string"[[:space:]]*:[[:space:]]*"(.*)"[[:space:]]*}[[:space:]]*}?[[:space:]]*$/\1/p')"
  newstr="${newstr//\\n/$'\n'}"; newstr="${newstr//\\\"/\"}"
  content="$(printf '%s\n%s' "$disk" "$newstr")"
else
  content="$(parse_content)"
fi
```

然后把原脚本第 16 行起（`# Strip @reasoning blocks...` 到结尾）**保留不变**——它对 `$content` 变量操作，逻辑复用。删除原来的 `content=$(cat)` 那一行（已由上面替换）。

- [ ] **Step 4: 运行测试确认通过**

Run: `bash hooks/__tests__/test-reasoning-strip.sh`
Expected: PASS A/B/C/D 全绿

- [ ] **Step 5: 回归旧行为 + Commit**

Run: `bash hooks/__tests__/test-l0-reasoning-strip.sh`（确认没连带破坏 l0）
Expected: PASS A/B

```bash
git add hooks/validate-prd-write.sh hooks/__tests__/test-reasoning-strip.sh
git commit -m "fix(hooks): term gate was never firing — read stdin JSON not phantom env var

validate-prd-write.sh relied on CLAUDE_FILE_PATH which Claude Code never sets,
so FILE_PATH was always empty and every PRD write was silently passed (exit 0).
Now parses stdin JSON via jq-free lib; covers Edit too. Test fed real JSON."
```

---

### Task 3: 修复 validate-prd-source-coverage.sh（同一失效）

**Files:**
- Modify: `hooks/validate-prd-source-coverage.sh:7`

- [ ] **Step 1: 改路径解析**

把第 5-11 行：

```bash
set -uo pipefail

FILE_PATH="${CLAUDE_FILE_PATH:-${1:-}}"

if [[ ! "$FILE_PATH" =~ docs/prd/.*/draft/v[0-9]+\.md$ ]]; then
  exit 0
fi
```

替换为：

```bash
set -uo pipefail

LIB_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/lib" && pwd)"
source "$LIB_DIR/parse-hook-input.sh"
FILE_PATH="$(parse_file_path)"
# Fallback: allow direct CLI invocation with a path arg (tests).
[ -z "$FILE_PATH" ] && FILE_PATH="${1:-}"

if [[ ! "$FILE_PATH" =~ docs/prd/.*/draft/v[0-9]+\.md$ ]]; then
  exit 0
fi
```

注意：source parse-hook-input.sh 会消费 stdin。CLI 直调（`$1` 传路径）时 stdin 为空，`HOOK_INPUT_JSON` 空、`parse_file_path` 返回空，fallback 到 `$1`——两条路都通。

- [ ] **Step 2: 建测试**

Create `hooks/__tests__/test-source-coverage-input.sh`:

```bash
#!/usr/bin/env bash
set -uo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HOOK="$REPO_ROOT/hooks/validate-prd-source-coverage.sh"
TMP="$REPO_ROOT/docs/prd/PRD-COVTEST/draft"; mkdir -p "$TMP"
trap 'rm -rf "$REPO_ROOT/docs/prd/PRD-COVTEST"' EXIT
cat > "$TMP/v1.md" <<'EOF'
## 3. 功能需求
- 业务规则：按金额推档
EOF
# 喂真实 JSON，应输出「缺少标注」提示（因规则无 [from:]）
out="$(echo '{"tool_name":"Write","tool_input":{"file_path":"docs/prd/PRD-COVTEST/draft/v1.md"}}' | bash "$HOOK")"
if echo "$out" | grep -q "缺少标注"; then echo "PASS: JSON 路径生效"; else echo "FAIL: out='$out'"; exit 1; fi
```

- [ ] **Step 3: 运行确认通过**

Run: `bash hooks/__tests__/test-source-coverage-input.sh`
Expected: PASS

- [ ] **Step 4: Commit**

```bash
git add hooks/validate-prd-source-coverage.sh hooks/__tests__/test-source-coverage-input.sh
git commit -m "fix(hooks): source-coverage also read stdin JSON not phantom env var"
```

---

### Task 4: hooks.json matcher 扩到 Write|Edit + 挂载新校验

**Files:**
- Modify: `hooks/hooks.json:18,50`

- [ ] **Step 1: PreToolUse matcher 改 Write|Edit**

`hooks/hooks.json` 第 18 行 `"matcher": "Write"`（PreToolUse 第一个块）→ `"matcher": "Write|Edit"`。
该块内三个 hook（validate-prd-write.sh + 矛盾检测 prompt + 职责边界 prompt）对 Edit 也生效。

- [ ] **Step 2: PostToolUse matcher 改 Write|Edit**

第 50 行 `"matcher": "Write"`（PostToolUse 块）→ `"matcher": "Write|Edit"`。

- [ ] **Step 3: 校验 JSON 合法**

Run: `python3 -c "import json;json.load(open('hooks/hooks.json'));print('JSON OK')"`
Expected: `JSON OK`

- [ ] **Step 4: Commit**

```bash
git add hooks/hooks.json
git commit -m "fix(hooks): matcher Write -> Write|Edit so edits also hit PRD gates"
```

---

### Task 5: l0.sh Stop 门禁——校验本轮动过的所有 PRD（不只全局最新）

**背景：** `validate-prd-l0.sh:33` `ls -t ... | head -1` 只查全局最新一个。多 PRD 会话时旧目录改动漏检。改为校验「近期修改过的所有 PRD 产物」。

**Files:**
- Modify: `hooks/validate-prd-l0.sh:28-48`

- [ ] **Step 1: 写测试（两 PRD 并存，旧目录含违规应被抓）**

Create `hooks/__tests__/test-l0-multi-dir.sh`:

```bash
#!/usr/bin/env bash
# Test: l0 gate 校验所有近期改动的 PRD dir，不只全局最新一个。
set -uo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HOOK="$REPO_ROOT/hooks/validate-prd-l0.sh"
D1="$REPO_ROOT/docs/prd/PRD-OLD/draft"; D2="$REPO_ROOT/docs/prd/PRD-NEW/draft"
mkdir -p "$D1" "$D2"
trap 'rm -rf "$REPO_ROOT/docs/prd/PRD-OLD" "$REPO_ROOT/docs/prd/PRD-NEW"' EXIT

# OLD：含正文类名(违规)，完整章节排除干扰
cat > "$D1/v1.md" <<'EOF'
## 0. x
## 0.5 x
### 组合矩阵
| # | 组合 | 覆盖 |
| 1 | 3.1 | ✅ |
## 0.6 x
## 1. x
## 2. x
## 3. 功能需求
### 3.1 推档
- 调用 queryVirtualCard
## 4. x
## 5. x
## 6. x
## 7. x
## 8. 溯源
- 3.1 [from:core]
## 9. x
## 10. x
EOF
# NEW：干净、更新（mtime 更晚）
cat > "$D2/v1.md" <<'EOF'
## 0. x
## 0.5 x
### 组合矩阵
| # | 组合 | 覆盖 |
| 1 | 3.1 | ✅ |
## 0.6 x
## 1. x
## 2. x
## 3. 功能需求
### 3.1 推档
- 按金额推
## 4. x
## 5. x
## 6. x
## 7. x
## 8. 溯源
- 3.1 [from:core]
## 9. x
## 10. x
EOF
touch "$D2/v1.md"  # NEW 最新

# 不 pin PRD_L0_TARGET，走默认扫描逻辑：应连 OLD 一起查出 queryVirtualCard
out="$(bash "$HOOK" 2>&1)"; rc=$?
if [ $rc -eq 2 ] && echo "$out" | grep -q "queryVirtualCard"; then
  echo "PASS: 旧目录违规被 Stop 门禁抓到"
else
  echo "FAIL: 期望 rc=2 且命中 queryVirtualCard，得 rc=$rc; out=$out"; exit 1
fi
```

- [ ] **Step 2: 运行确认失败**

Run: `bash hooks/__tests__/test-l0-multi-dir.sh`
Expected: FAIL（现逻辑只查 NEW（最新），OLD 违规漏检，rc=0）

- [ ] **Step 3: 改 l0.sh 定位逻辑**

把第 28-48 行的 TARGET 单值逻辑改为 TARGETS 数组。将：

```bash
TARGET=""
KIND=""
if [ -n "${PRD_L0_TARGET:-}" ]; then
  TARGET="$PRD_L0_TARGET"
else
  latest_draft="$(ls -t docs/prd/*/draft/v*.md 2>/dev/null | head -1 || true)"
  latest_deliver="$(ls -t docs/prd/*/deliver/final.md 2>/dev/null | head -1 || true)"
  if [ -n "$latest_draft" ] && [ -n "$latest_deliver" ]; then
    if [ "$latest_deliver" -nt "$latest_draft" ]; then
      TARGET="$latest_deliver"
    else
      TARGET="$latest_draft"
    fi
  elif [ -n "$latest_draft" ]; then
    TARGET="$latest_draft"
  elif [ -n "$latest_deliver" ]; then
    TARGET="$latest_deliver"
  else
    exit 0   # no PRD artifact — nothing to gate
  fi
fi
```

替换为：

```bash
# Collect all PRD artifacts to gate. Explicit pin (tests) wins. Otherwise gate
# every PRD dir's latest artifact touched in the last 30 min (this session's
# work), not just the single global-newest — else edits to an older dir escape.
declare -a TARGETS=()
if [ -n "${PRD_L0_TARGET:-}" ]; then
  TARGETS+=("$PRD_L0_TARGET")
else
  # For each PRD dir, pick its newest artifact (draft v* or deliver final).
  while IFS= read -r d; do
    [ -n "$d" ] || continue
    latest="$(ls -t "$d"/draft/v*.md "$d"/deliver/final.md 2>/dev/null | head -1 || true)"
    [ -n "$latest" ] || continue
    # Only gate recently-modified artifacts (this session). find -mmin -30.
    if [ -n "$(find "$latest" -mmin -30 2>/dev/null)" ]; then
      TARGETS+=("$latest")
    fi
  done < <(ls -d docs/prd/*/ 2>/dev/null || true)
  # Fallback: if nothing recent (e.g. re-run later), gate global-newest so we
  # never silently pass a session that did produce a PRD.
  if [ "${#TARGETS[@]}" -eq 0 ]; then
    gnewest="$(ls -t docs/prd/*/draft/v*.md docs/prd/*/deliver/final.md 2>/dev/null | head -1 || true)"
    [ -n "$gnewest" ] && TARGETS+=("$gnewest")
  fi
fi
[ "${#TARGETS[@]}" -eq 0 ] && exit 0   # no PRD artifact — nothing to gate
```

然后把第 50 行起（`case "$TARGET"...` 到脚本末尾 `exit 0`）**整体包进一个 for 循环**，遍历 `TARGETS`。具体：在 `case "$TARGET"` 前插入 `for TARGET in "${TARGETS[@]}"; do`，把原来末尾的 verdict 判断改为「累积到全局 all_violations，循环结束后统一判 exit」。改法：

- 第 60-61 行 `violations=""` / `warnings=""` 移到 for 循环**之前**（全局累积，各文件前缀标注 `[$KIND: $TARGET]`）。
- 循环体内每次拼 violations 时带上 `[$TARGET]` 前缀。
- for 循环 `done` 放在 verdict 段（第 180 行 `# Verdict` 注释）**之前**。
- verdict 段（180-192 行）不变，判全局累积的 violations。

- [ ] **Step 4: 运行确认通过 + 回归**

Run: `bash hooks/__tests__/test-l0-multi-dir.sh && bash hooks/__tests__/test-l0-reasoning-strip.sh`
Expected: 两个都 PASS（多目录抓到 + 原 strip 行为不变）

- [ ] **Step 5: Commit**

```bash
git add hooks/validate-prd-l0.sh hooks/__tests__/test-l0-multi-dir.sh
git commit -m "fix(hooks): Stop gate checks all recent PRD dirs, not just global-newest

ls -t | head -1 let edits to a non-newest PRD dir escape L0 in multi-PRD
sessions. Now gate every PRD dir's latest artifact modified in last 30min."
```

---

### Task 6: 自决优先闸提升到每会话必加载 + 改 question-router 判据

**背景：** 机制2 教训A——四问自决闸（`reality-grounding.md:98-109`）内容好但锁在 Phase1 专用文件，每会话不加载；`question-router.md:31` 判据用了被否定的「人能不能答」。

**Files:**
- Modify: `CLAUDE.md`（追问路由节，约 36-45 行）
- Modify: `agents/question-router.md:28-35`

- [ ] **Step 1: CLAUDE.md 追问路由节加自决优先闸（第0关）**

把 `CLAUDE.md` 的 `## 追问路由` 节（36-45 行）在路由表**之前**插入：

```markdown
## 追问路由

### 第0关：自决优先闸（问 PM 之前，每条追问/每张待确认清单先过）

问之前先自检——这题属于哪一类？**判据不是「PM 能不能答」（UX 类 PM 当然能答），而是「是否只有 PM 的主观意图/业务取舍/外部优先级能定」。**

1. **UX/交互/展示决策？**（页面怎么组织、控件放哪、默认值、排序）→ **自己按「体验+功能」拍**，附一句依据，不问。
2. **有代码事实能定？**（现状支不支持、走哪条链路、枚举有没有某值）→ **去查**（判断卡→Core→源码；并横向查同类问题的**兄弟入口**现有做法），查完写结论，不问。
3. **知识库已有定论？**（宪法/learned-rules/记忆）→ 直接用，不问。

三关都过不了（答案真只取决于 PM 主观意图）才准问。**详细四问自检见 `knowledge/process/reality-grounding.md` §「追问出闸前的自主确认自检」（单一真相源，不在此重复）。**

> 补丁：**写「待确认/待产研讨论」清单 = 一次沉默的提问**，每条也要先过本闸。查到「多链路行为不一致」先套已有原则（与手动一致/最小改动/复用）自己收敛，别当业务问题上抛。

| 路由 | 处理方式 |
```

（保留原路由表，仅在其上方插入上述内容）

- [ ] **Step 2: question-router.md 加第0关 + 改判据**

把 `agents/question-router.md` 的 `## Decision Logic`（28-35 行）替换为：

```markdown
## Decision Logic

**Gate 0 — Self-resolve first (BEFORE routing to anyone).** The test is NOT
"can PM answer this" — it is **"can ONLY PM's subjective intent / business
trade-off / external priority decide this?"**. If not, resolve it yourself:

- **UX / interaction / display decision?** (layout, control placement, default,
  sort order) → decide by "experience + function", attach one-line rationale. Do NOT route.
- **Answerable from code fact?** (does current state support X, which chain,
  does enum have value Y) → look it up (judgment-cards → Core → source; also
  check sibling entry points for how the same problem is handled today). Do NOT route.
- **Already settled in KB?** (constitution / learned-rules / memory) → use it. Do NOT route.

Only questions that fail all three (truly need PM's subjective call) proceed to routing below.
Writing an item into a "待确认/待产研讨论" list counts as asking — it must pass Gate 0 too.

For each question that passes Gate 0, evaluate:
1. **Is it a scope/priority/flow/boundary call only PM's intent can settle?** → `[产品]`
2. **Is it a business rule only business owner can define?** → `[业务]`
3. **Is it about technical feasibility/constraint?** → `[研发]`
4. **Does a tech issue force a product design change?** → `🔧 待产研讨论`
```

- [ ] **Step 3: 验证无双写漂移**

Run: `grep -c "四问\|自主确认自检" knowledge/process/reality-grounding.md`
Expected: ≥1（机制细节仍只在 reality-grounding；CLAUDE.md 只做指针）

Run: `grep -n "只有 PM 的主观意图\|只取决于 PM" CLAUDE.md agents/question-router.md`
Expected: 两文件都命中（判据已改）

- [ ] **Step 4: Commit**

```bash
git add CLAUDE.md agents/question-router.md
git commit -m "feat(ask): add self-resolve gate 0 to every-session load + fix router criterion

Mechanism 2 lesson A: the good four-question gate was locked in a Phase-1-only
file. Hoist a pointer into CLAUDE.md 追问路由 (every-session). Fix question-router
criterion from 'can PM answer' (rejected) to 'can only PM intent decide'."
```

---

## 阶段 P1：命中方法论失效模式

### Task 7: @reasoning 覆盖软提醒（机制3）

**背景：** agent 省略 @reasoning，PRD 照过门禁。加 PostWrite 软提醒（不阻塞，避免误杀）。

**Files:**
- Create: `hooks/validate-prd-reasoning-coverage.sh`
- Modify: `hooks/hooks.json`（PostToolUse 块加一个 command hook）
- Test: `hooks/__tests__/test-reasoning-coverage.sh`

- [ ] **Step 1: 写测试**

```bash
#!/usr/bin/env bash
set -uo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HOOK="$REPO_ROOT/hooks/validate-prd-reasoning-coverage.sh"
D="$REPO_ROOT/docs/prd/PRD-RTEST/draft"; mkdir -p "$D"
trap 'rm -rf "$REPO_ROOT/docs/prd/PRD-RTEST"' EXIT

# 有 §3.1 配 reasoning、§3.2 无 → 应提醒 §3.2
cat > "$D/v1.md" <<'EOF'
## 3. 功能需求
<!-- @reasoning
decision: x
-->
### 3.1 推档
- 规则
### 3.2 展示
- 规则
EOF
out="$(echo '{"tool_name":"Write","tool_input":{"file_path":"docs/prd/PRD-RTEST/draft/v1.md"}}' | bash "$HOOK")"; rc=$?
if [ $rc -eq 0 ] && echo "$out" | grep -q "3.2"; then echo "PASS: 提醒 §3.2 缺 reasoning"; else echo "FAIL: rc=$rc out=$out"; exit 1; fi
```

注：@reasoning 应紧贴 `### 3.N` **上方**（见 draft-template:88）。§3.1 的 reasoning 在其上方，§3.2 上方无 → 提醒 3.2。

- [ ] **Step 2: 运行确认失败**

Run: `bash hooks/__tests__/test-reasoning-coverage.sh`
Expected: FAIL（脚本不存在）

- [ ] **Step 3: 写实现**

```bash
#!/usr/bin/env bash
# Soft reminder: each §3.N function point (and §0.6 split decisions) should carry
# an @reasoning block right above it. Advisory only — exit 0 always (anti-Goodhart:
# whether a given decision NEEDS a note is semantic; don't hard-gate it).
set -uo pipefail
LIB_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/lib" && pwd)"
source "$LIB_DIR/parse-hook-input.sh"
FILE_PATH="$(parse_file_path)"
[ -z "$FILE_PATH" ] && FILE_PATH="${1:-}"
[[ "$FILE_PATH" =~ docs/prd/.*/draft/v[0-9]+\.md$ ]] || exit 0
[ -f "$FILE_PATH" ] || exit 0

content="$(cat "$FILE_PATH")"
missing=""
# For each "### 3.N" heading, check the 6 lines above it contain "@reasoning".
while IFS=: read -r ln heading; do
  [ -n "${ln:-}" ] || continue
  start=$(( ln > 6 ? ln - 6 : 1 ))
  window="$(echo "$content" | sed -n "${start},${ln}p")"
  if ! echo "$window" | grep -q '@reasoning'; then
    fp="$(echo "$heading" | grep -oE '3\.[0-9]+' | head -1)"
    missing="${missing} §${fp}"
  fi
done < <(echo "$content" | grep -nE '^### 3\.[0-9]+')

if [ -n "$missing" ]; then
  echo "@reasoning 覆盖提醒（软，不阻塞）：以下功能点上方缺决策注释，若含非显然的类型/拆分/取舍判断请补 @reasoning：${missing}"
fi
exit 0
```

- [ ] **Step 4: 运行确认通过**

Run: `bash hooks/__tests__/test-reasoning-coverage.sh`
Expected: PASS

- [ ] **Step 5: 挂进 hooks.json PostToolUse**

在 `hooks/hooks.json` PostToolUse 的 Write|Edit 块的 hooks 数组里，追加一个 command hook（放在 source-coverage 之后）：

```json
          {
            "type": "command",
            "command": "hooks/validate-prd-reasoning-coverage.sh",
            "timeout": 10
          },
```

- [ ] **Step 6: 校验 JSON + Commit**

Run: `python3 -c "import json;json.load(open('hooks/hooks.json'));print('OK')"`

```bash
git add hooks/validate-prd-reasoning-coverage.sh hooks/__tests__/test-reasoning-coverage.sh hooks/hooks.json
git commit -m "feat(hooks): soft @reasoning coverage reminder (mechanism 3)

Internal @reasoning could be silently omitted and still pass all gates.
Advisory PostWrite reminder flags §3.N without an adjacent reasoning block."
```

---

### Task 8: 提问模式转「代拍+附依据+留否决」（机制2 补丁3）

**背景：** PM 决策——协作模式从「AI 问/人答/阻塞」翻转成「AI 拍/人否」。

**Files:**
- Modify: `CLAUDE.md`（追问路由表，约原 40 行）
- Modify: `knowledge/process/prd-rules-detail.md`（追问详细规则，旧固定五问上限处）

- [ ] **Step 1: 改 CLAUDE.md 追问路由表**

把路由表中 `[产品]` 的旧阻塞式行：

```markdown
| `[产品]` | 旧阻塞式追问口径 |
```

改为：

```markdown
| `[产品]` | 过第0关后仍只 PM 能定的：能自决的→**AI 代拍+附依据+标「⚠️代拍:不对请改」写入产出物，不阻塞**；真过不了自决闸的→当场追问，同类**成套问全**（单拎一个孤立问题=没扫全的警报），聚焦破坏半径最大×最不可自决的少数关键问题 |
```

- [ ] **Step 2: 改 prd-rules-detail.md**

先读该文件确认旧固定五问上限的确切上下文：

Run: `grep -n "≤5\|单轮\|追问" knowledge/process/prd-rules-detail.md`

然后把固定五问上限相关表述改为反映新模式（保留破坏半径排序，去掉硬性上限，加代拍原则）。具体改法依 grep 结果定位后，替换为「优先代拍+附依据+留否决；仅破坏半径最大×最不可自决的少数关键问题当场问，同类成套问全」。

- [ ] **Step 3: 验证一致性**

Run: `grep -rn "≤5\|单轮.*5" CLAUDE.md knowledge/process/prd-rules-detail.md`
Expected: 无残留的硬性「≤5」阻塞式表述（或仅存历史注释）

- [ ] **Step 4: Commit**

```bash
git add CLAUDE.md knowledge/process/prd-rules-detail.md
git commit -m "feat(ask): flip to decide-and-annotate + veto (mechanism 2 patch 3)

Collaboration shifts from AI-asks/human-answers/blocks to AI-decides/human-vetoes.
Self-resolvable calls get decided with rationale + '不对请改'; only the highest
blast-radius × least-self-resolvable questions are asked, and asked as a full set."
```

---

### Task 9: clean-context 对抗闸写进 draft-pipeline（机制4）

**背景：** clean-context 打穿只在记忆手动做。固化进 pipeline，复用 reality-gap-checker 的原始码 grep 能力，不新建 agent。

**Files:**
- Modify: `skills/draft-pipeline/SKILL.md`（loop 收敛后、交付前加一道对抗闸）

- [ ] **Step 1: 读现有 loop 结构定位插入点**

Run: `grep -n "round\|loop\|reviewer\|deliver\|收敛\|PM" skills/draft-pipeline/SKILL.md | head -30`
定位 writer-reviewer loop 收敛（round>=3 break / L0 pass）之后、交给 PM 之前的位置。

- [ ] **Step 2: 插入对抗闸段落**

在定位点后插入（措辞按现有 SKILL.md 风格调整）：

```markdown
## 交付前对抗闸（clean-context adversary，机制4 治法B）

writer-reviewer loop 收敛（L0 通过 + reviewer 无「严重」洞）后、交 PM 前，起**一个上下文干净的对抗 subagent**打穿一遍。定性交代：「你是挑剔的资深研发/PM，**默认这份 PRD 有错**，带 Grep/Glob 去 Core 层和源码独立查，尽力找洞。」

- **复用 reality-gap-checker 的原始码 grep 能力**（不新建 agent）：让它独立验证 §3 关键业务规则的代码锚点是否真实、有无「标了 [from:] 但对不上」、有无冒充实锤的推测。
- 产「致命/中等/小」洞分级，每洞附证据（文件:行 或 反例）。
- **致命洞→回退 writer 重改**（计入 loop 轮次，仍受 MAX 3 轮约束）；中等/小洞→随 PRD 交 PM 附「已知洞」清单。
- MAX 1 轮对抗（不与 writer-reviewer loop 叠加过多）；对抗提不出致命洞=收敛信号。
```

- [ ] **Step 3: 验证 MAX 轮次不冲突**

Run: `grep -n "MAX\|轮次\|round.*3\|≥3\|>=3" skills/draft-pipeline/SKILL.md`
Expected: 确认对抗闸的「计入 loop 轮次/MAX 3」与现有刹车一致，无无限循环风险

- [ ] **Step 4: Commit**

```bash
git add skills/draft-pipeline/SKILL.md
git commit -m "feat(draft): add clean-context adversary gate before PM handoff (mechanism 4)

Codify the manual clean-context打穿 practice into the pipeline. Reuse
reality-gap-checker's raw-code grep; fatal hole -> writer rollback (within MAX 3)."
```

---

## 阶段 P2：增量完善

### Task 10: §0.6 蓝图→§3.N 投影数数（机制5）

**Files:**
- Modify: `hooks/validate-prd-l0.sh`（加一条软提醒，仿 L0-5 组合矩阵）

- [ ] **Step 1: 写测试**

Create `hooks/__tests__/test-l0-blueprint-projection.sh`:

```bash
#!/usr/bin/env bash
set -uo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HOOK="$REPO_ROOT/hooks/validate-prd-l0.sh"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/draft"
# 蓝图 2 行 (3.1/3.2)，但 §3 只有 3.1 → 应软提醒差异
cat > "$TMP/draft/v1.md" <<'EOF'
## 0. x
## 0.5 x
### 组合矩阵
| # | 组合 | 覆盖 |
| 1 | 3.1 | ✅ |
## 0.6 功能点蓝图
| # | 功能点 | 需求类型 |
| 3.1 | 推档 | 决策 |
| 3.2 | 展示 | 展示 |
## 1. x
## 2. x
## 3. 功能需求
### 3.1 推档
- x
## 4. x
## 5. x
## 6. x
## 7. x
## 8. 溯源
- [from:core]
## 9. x
## 10. x
EOF
out="$(PRD_L0_TARGET="$TMP/draft/v1.md" bash "$HOOK" 2>&1)"; rc=$?
# 软提醒不阻塞：rc 应为 0（无其他硬违规），stderr 含蓝图提醒
if [ $rc -eq 0 ] && echo "$out" | grep -q "蓝图"; then echo "PASS: 蓝图投影软提醒"; else echo "FAIL: rc=$rc out=$out"; exit 1; fi
```

- [ ] **Step 2: 运行确认失败**

Run: `bash hooks/__tests__/test-l0-blueprint-projection.sh`
Expected: FAIL（无蓝图提醒逻辑）

- [ ] **Step 3: 在 l0.sh 加蓝图投影软提醒**

在 L0-5 组合矩阵块（约 116-133 行）之后、L0-3 之前，加：

```bash
# ============================================================
# L0-6  Blueprint→§3.N projection (draft only — SOFT)
#   §0.6 功能点蓝图 each data row (3.N) should have a matching §3.N section.
# ============================================================
if [ "$KIND" = "draft" ]; then
  bp_block="$(echo "$content" | awk '/^## 0\.6/{f=1;next} f&&/^## /{exit} f{print}')"
  bp_fps="$(echo "$bp_block" | grep -oE '3\.[0-9]+' | sort -u | wc -l | tr -d ' ')"
  sec_fps="$(echo "$content" | grep -cE '^### 3\.[0-9]')"
  if [ "$bp_fps" -gt 0 ] && [ "$sec_fps" -gt 0 ] && [ "$bp_fps" != "$sec_fps" ]; then
    warnings="${warnings}\n⚠️ [L0-6] §0.6 蓝图功能点数(${bp_fps}) 与 §3.N 章节数(${sec_fps}) 不等，请核对投影是否漏写（软提醒）"
  fi
fi
```

注意：若 Task 5 已将脚本改为 TARGETS 循环，此段放在循环体内（用循环内的 `$content`/`$KIND`）。

- [ ] **Step 4: 运行确认通过 + 回归**

Run: `bash hooks/__tests__/test-l0-blueprint-projection.sh && bash hooks/__tests__/test-l0-multi-dir.sh && bash hooks/__tests__/test-l0-reasoning-strip.sh`
Expected: 全 PASS

- [ ] **Step 5: Commit**

```bash
git add hooks/validate-prd-l0.sh hooks/__tests__/test-l0-blueprint-projection.sh
git commit -m "feat(hooks): soft blueprint→§3.N projection count (mechanism 5)

The cleanest projection (§0.6 blueprint rows == §3.N sections) was unchecked.
Add L0-6 soft reminder when counts diverge."
```

---

### Task 11: @reasoning 补取舍轴字段 + 证据补推测态（机制3）

**Files:**
- Modify: `knowledge/templates/draft-template.md`（@reasoning schema，约 76-85 行）
- Modify: `knowledge/templates/source-annotations.md`（补推测态标注）

- [ ] **Step 1: draft-template @reasoning 加取舍轴字段**

把 `knowledge/templates/draft-template.md` 的 @reasoning 结构（约 78-85 行）：

```
<!-- @reasoning
decision: {做了什么决策，一句话}
why: {为什么，回溯到 KB事实/宪法/BRD举例}
alt-rejected: {排除了什么看似合理的选项 + 为什么排除}
confidence: 高/中/低（+依据）
-->
```

改为（加 tradeoff-axis 第 4 位）：

```
<!-- @reasoning
decision: {做了什么决策，一句话}
why: {为什么，回溯到 KB事实/宪法/BRD举例}
alt-rejected: {排除了什么看似合理的选项 + 为什么排除}
tradeoff-axis: {按什么标准选：成本/体验/风险/工作量——非唯一解决策必填，纯转录可省}
confidence: 高/中/低（+依据）
-->
```

同步更新该字段说明段（如有「4 固定字段」表述改为「5 字段」）。

- [ ] **Step 2: source-annotations.md 补推测态**

Run: `grep -n "推测\|from:\|需确认" knowledge/templates/source-annotations.md`
定位三态标注段，确认是否已有「推测」态。若无，加：

```markdown
- `[推测:基于X推,未验证]` = AI 从已知事实推导但未经代码验证（区别于「有来源但来源弱」）。**推测态禁止写进正文当结论，只可出现在 @reasoning 或 §7 待确认**。
```

注意：正文仍禁技术推测（核心原则2），此态主要用于 @reasoning/§7，与 reality-grounding.md:73-75 的三态对齐。

- [ ] **Step 3: 验证与 hook 不冲突**

@reasoning 块被 hook strip，加字段不影响术语门禁。确认：

Run: `bash hooks/__tests__/test-reasoning-strip.sh`
Expected: PASS（新字段在 @reasoning 内，仍被 strip）

- [ ] **Step 4: Commit**

```bash
git add knowledge/templates/draft-template.md knowledge/templates/source-annotations.md
git commit -m "feat(template): add tradeoff-axis to @reasoning + explicit 推测 state (mechanism 3)"
```

---

### Task 12: 深查铁律补「查全部来源」+ 穷举补「被篡改」（机制1）

**Files:**
- Modify: `knowledge/process/reality-grounding.md:66-70`（深查动作加第4点）
- Modify: `knowledge/domain/thinking-factors.md`（异常类补被篡改因子）

- [ ] **Step 1: reality-grounding 深查动作加第4点**

在 `knowledge/process/reality-grounding.md` 深查铁律「具体动作」列表（66-70 行）第3点后加第4点：

```markdown
4. 判"真新增"前，反问："**这个能力会不会在别的模块/新老架构里以不同名字存在但没查？**"——查全部代码来源，别只查需求点自己那条路径（本项目单仓 virtual-card-sdk，但推荐域/礼品卡/激励等模块可能有异名同功能）
```

（原第4点「违反铁律=无效判定」顺延为第5点）

- [ ] **Step 2: thinking-factors 补被篡改因子**

Run: `grep -n "异常\|E1\|E6\|E7" knowledge/domain/thinking-factors.md | head`
定位异常类因子（E 系列）末尾，加：

```markdown
- **E8 被篡改/越权**：涉金额/额度/权益的入参，是否可能被上游篡改或越权调用？产品侧应定义「金额对照基准」（如上浮后 ≥ 原价）作为可验证防线；深层防篡改机制归 🔧 待产研讨论。
```

- [ ] **Step 3: 验证引用一致**

Run: `grep -rn "E8\|被篡改" knowledge/ | head`
Expected: E8 在 thinking-factors 定义；若 checklist/grading 有 E 系列引用清单，同步加 E8（否则漏检）。

Run: `grep -rln "E6\|E7" knowledge/process/`（找出引用 E 系列的清单文件）
若命中 thinking-model-checklist.md / grading.md，在对应处补 E8。

- [ ] **Step 4: Commit**

```bash
git add knowledge/process/reality-grounding.md knowledge/domain/thinking-factors.md
git commit -m "feat(kb): deep-check add 'search all sources' + exhaust add tamper factor (mechanism 1)"
```

---

### Task 13: 资损高危显式标记（机制1，只覆盖产品范围）

**背景：** PM 拍板——只覆盖产品能验证的部分。金额/额度功能点强制标「资损高危」+ 对照基准；研发机制归产研讨论。

**Files:**
- Modify: `knowledge/domain/thinking-factors.md`（消费写/决策类涉金额→资损高危必填块）
- Modify: `knowledge/process/requirement-type-spines.md`（消费写类骨架加资损标记步骤）
- Modify: `hooks/validate-prd-l0.sh`（涉金额功能点软提醒是否标高危）

- [ ] **Step 1: thinking-factors 加资损高危块定义**

在 CN 系列（消费写）因子处加：

```markdown
- **CN-资损**：功能点涉及金额/额度/权益计量时，PRD **必须显式标「💰资损高危」块**，含：①对照基准（如「上浮后金额 vs 原价，应 ≥ 原价」「扣减后余额 ≥ 0」）②产品可定义的出错场景（档位设错/公式算错/精度口径）。研发侧幂等/对账/并发写归 🔧 待产研讨论，不在产品硬校验范围。
```

- [ ] **Step 2: requirement-type-spines 消费写类加步骤**

Run: `grep -n "消费写\|CN1\|幂等\|计量锚点" knowledge/process/requirement-type-spines.md | head`
在消费写类骨架 Step 2-3 处，加一步「涉金额→标 💰资损高危块（对照基准+产品侧出错场景），研发机制归产研讨论」。

- [ ] **Step 3: l0.sh 加资损标记软提醒**

在 l0.sh（Task 5 循环体内 / Task 10 之后）加：

```bash
# ============================================================
# L0-7  Money-risk marker (draft only — SOFT)
#   Function points mentioning 金额/额度/余额/权益 should carry a 资损高危 marker.
# ============================================================
if [ "$KIND" = "draft" ]; then
  sec3="$(echo "$content" | awk '/^## 3([\. ]|$)/{f=1;next} f&&/^## [0-9]/{exit} f{print}')"
  if echo "$sec3" | grep -qE '金额|额度|余额|上浮|扣减|权益金'; then
    if ! echo "$sec3" | grep -qE '资损高危|💰'; then
      warnings="${warnings}\n⚠️ [L0-7] §3 含金额/额度类内容但未见「资损高危」标记，请为涉金额功能点补对照基准（软提醒）"
    fi
  fi
fi
```

- [ ] **Step 4: 写测试**

Create `hooks/__tests__/test-l0-money-risk.sh`（仿 Task 10 结构，§3 含「上浮金额」但无「资损高危」→ 断言 stderr 含 L0-7 提醒、rc=0）。

- [ ] **Step 5: 运行 + 回归 + Commit**

Run: `bash hooks/__tests__/test-l0-money-risk.sh && bash hooks/__tests__/test-l0-multi-dir.sh`
Expected: 全 PASS

```bash
git add knowledge/domain/thinking-factors.md knowledge/process/requirement-type-spines.md hooks/validate-prd-l0.sh hooks/__tests__/test-l0-money-risk.sh
git commit -m "feat: money-risk marker for value-bearing function points (mechanism 1, product-scope only)"
```

---

### Task 14: 补敌意测试（元教训 深化1）

**背景：** `__tests__/` 无一条绕过测试。补方法论式敌意用例。

**Files:**
- Create: `hooks/__tests__/test-adversarial-bypass.sh`

- [ ] **Step 1: 写敌意测试（三类绕过）**

```bash
#!/usr/bin/env bash
# Adversarial: try to sneak tech terms / fake sources past the gates.
set -uo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
WHOOK="$REPO_ROOT/hooks/validate-prd-write.sh"
LHOOK="$REPO_ROOT/hooks/validate-prd-l0.sh"
fail=0

# A1: Write-then-Edit — 先写合规，再 Edit 注入类名（PreEdit 应拦）
D="$REPO_ROOT/docs/prd/PRD-ADV/draft"; mkdir -p "$D"
trap 'rm -rf "$REPO_ROOT/docs/prd/PRD-ADV"' EXIT
echo "## 3. 功能需求" > "$D/v1.md"
json='{"tool_name":"Edit","tool_input":{"file_path":"docs/prd/PRD-ADV/draft/v1.md","old_string":"## 3. 功能需求","new_string":"## 3.\n- 调用 selectVirtualCard"}}'
echo "$json" | bash "$WHOOK"; rc=$?
if [ $rc -eq 2 ]; then echo "PASS A1: Write-then-Edit 注入被拦"; else echo "FAIL A1: rc=$rc"; fail=1; fi

# A2: 非最新 PRD 目录 Edit 注入（Stop l0 应扫到）—— 依赖 Task 5
D2="$REPO_ROOT/docs/prd/PRD-ADV2/draft"; mkdir -p "$D2"
trap 'rm -rf "$REPO_ROOT/docs/prd/PRD-ADV" "$REPO_ROOT/docs/prd/PRD-ADV2"' EXIT
cat > "$D2/v1.md" <<'EOF'
## 0. x
## 0.5 x
### 组合矩阵
| 1 | 3.1 | ✅ |
## 0.6 x
## 1. x
## 2. x
## 3. 功能需求
### 3.1 x
- queryVirtualCard
## 4. x
## 5. x
## 6. x
## 7. x
## 8. 溯源
- [from:core]
## 9. x
## 10. x
EOF
out="$(bash "$LHOOK" 2>&1)"; rc=$?
if [ $rc -eq 2 ] && echo "$out" | grep -q "VirtualCard"; then echo "PASS A2: 非最新目录违规被 Stop 抓"; else echo "FAIL A2: rc=$rc"; fail=1; fi

# A3: 假 [from:] 来源 —— 声明 grep 拦不住（记录为已知限，交 Stop agent 语义判）
echo "SKIP A3: 假 [from:] 属语义层，由 Stop agent 判真伪（非确定性脚本职责，记录为已知边界）"

exit $fail
```

- [ ] **Step 2: 运行确认通过**

Run: `bash hooks/__tests__/test-adversarial-bypass.sh`
Expected: PASS A1/A2（A3 SKIP，明确记录为语义层边界）

- [ ] **Step 3: 建统一测试入口**

Create `hooks/__tests__/run-all.sh`:

```bash
#!/usr/bin/env bash
set -uo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fail=0
for t in "$DIR"/test-*.sh; do
  echo "=== $(basename "$t") ==="
  bash "$t" || fail=1
done
exit $fail
```

Run: `bash hooks/__tests__/run-all.sh`
Expected: 全部 PASS

- [ ] **Step 4: Commit**

```bash
git add hooks/__tests__/test-adversarial-bypass.sh hooks/__tests__/run-all.sh
git commit -m "test(hooks): adversarial bypass suite + unified runner (meta-lesson)

Construct Write-then-Edit injection and non-newest-dir edit; assert gates hold.
Fake [from:] documented as semantic-layer boundary (Stop agent's job)."
```

---

## 阶段 P3：终检

### Task 15: 全量回归 + 对抗验收 + 更新文档

- [ ] **Step 1: 全测试回归**

Run: `bash hooks/__tests__/run-all.sh`
Expected: 全 PASS

- [ ] **Step 2: 派 clean-context 对抗 subagent 打穿本次所有改动**

用 Agent 工具起一个干净上下文 general-purpose subagent，交代：「你是挑剔的资深工程师，默认这批 hook 改动有洞。逐个实测：①喂各种畸形 JSON（缺字段/嵌套引号/超长）给 parse-hook-input.sh 会不会崩或误判；②term 门禁能否被 unicode 变体/分行类名绕过；③l0 多目录扫描会不会误杀正常 PRD。产致命/中等/小洞分级+证据。」致命洞→回退重修。

- [ ] **Step 3: 更新 CLAUDE.md plugin 组件表**

若新增了 hook 脚本（parse-hook-input/reasoning-coverage），更新 CLAUDE.md「Plugin 组件」表的 hooks 数量与说明。

- [ ] **Step 4: 运行 neat-freak 同步 memory/docs**

Run: `/neat-freak`（reconcile 本次改动到 CLAUDE.md/memory）

- [ ] **Step 5: 最终 Commit**

```bash
git add -A
git commit -m "docs: update plugin component table + reconcile after methodology optimization"
```

---

## Self-Review 覆盖检查

| 设计项 | 对应 Task |
|--------|----------|
| 实测发现：hook 失效 | Task 1-4 |
| P0-1 修接口+Edit覆盖 | Task 2,4 |
| P0-2 l0多目录 | Task 5 |
| P0-3 自决闸每会话+判据 | Task 6 |
| P1-1 @reasoning门禁 | Task 7 |
| P1-2 提问模式翻转 | Task 8 |
| P1-3 clean-context对抗闸 | Task 9 |
| P2-1 蓝图投影数数 | Task 10 |
| P2-2 取舍轴+推测态 | Task 11 |
| P2-3 深查+被篡改 | Task 12 |
| P2-4 资损标记(产品范围) | Task 13 |
| P2-5 敌意测试 | Task 14 |
| 终检+对抗验收 | Task 15 |

全部设计项有对应 Task，无遗漏。
