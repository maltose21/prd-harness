#!/usr/bin/env bash
# Test: shell scripts and workflow JS files remain parseable.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PASS=0
FAIL=0

check() {
  local desc="$1" cmd="$2"
  if eval "$cmd" >/dev/null 2>&1; then
    echo "  ✅ PASS: $desc"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc"
    FAIL=$((FAIL + 1))
  fi
}

echo "=== Test Suite: script syntax ==="

check "all shell scripts parse" "bad=0; while IFS= read -r file; do bash -n \"\$file\" || bad=1; done < <(find '$SCRIPT_DIR/hooks' '$SCRIPT_DIR/tests' -type f -name '*.sh' | sort); [ \"\$bad\" -eq 0 ]"

check "test entry scripts are executable" "python3 - <<'PY'
from pathlib import Path

bad = [str(path) for path in sorted(Path('$SCRIPT_DIR/tests').glob('*.sh')) if not (path.stat().st_mode & 0o111)]
bad.extend(str(path) for path in sorted(Path('$SCRIPT_DIR/hooks/__tests__').glob('*.sh')) if not (path.stat().st_mode & 0o111))
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"

check "test entry scripts use strict errexit mode" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
bad = []
for path in sorted((root / 'tests').glob('*.sh')):
    text = path.read_text(errors='ignore')
    if 'set -euo pipefail' not in text:
        bad.append(str(path.relative_to(root)))
for path in sorted((root / 'hooks' / '__tests__').glob('*.sh')):
    text = path.read_text(errors='ignore')
    if 'set -euo pipefail' not in text:
        bad.append(str(path.relative_to(root)))
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"

check "hook command scripts are executable" "python3 - <<'PY'
from pathlib import Path
import json
import re

root = Path('$SCRIPT_DIR')
hooks = json.loads((root / 'hooks' / 'hooks.json').read_text())
bad: list[str] = []

def walk(value):
    if isinstance(value, dict):
        if value.get('type') == 'command' and isinstance(value.get('command'), str):
            yield value['command']
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)

for command in sorted(set(walk(hooks))):
    # 命令统一为 PLUGIN_ROOT 环境变量回退定位，脚本名从 PLUGIN_ROOT/hooks/xxx 中提取
    if 'PLUGIN_ROOT' not in command:
        bad.append(f'not PLUGIN_ROOT-located: {command[:60]}')
        continue
    names = re.findall(r'PLUGIN_ROOT/hooks/([A-Za-z0-9_.-]+)', command)
    if not names:
        bad.append(f'no script name: {command[:60]}')
        continue
    for name in names:
        command_path = root / 'hooks' / name
        if not command_path.is_file():
            bad.append(f'missing: {name}')
        elif command_path.suffix == '.sh' and not (command_path.stat().st_mode & 0o111):
            bad.append(f'not executable: {name}')

if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"

check "test scripts avoid raw backtick command substitution" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
bad = []
for path in sorted((root / 'tests').glob('*.sh')) + sorted((root / 'hooks' / '__tests__').glob('*.sh')):
    text = path.read_text(errors='ignore')
    for line_no, line in enumerate(text.splitlines(), 1):
        index = 0
        while True:
            index = line.find(chr(96), index)
            if index == -1:
                break
            if index == 0 or line[index - 1] != chr(92):
                bad.append(f'{path.relative_to(root)}:{line_no}: raw backtick')
                break
            index += 1
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"

check "embedded Python snippets parse" "python3 - <<'PY'
from pathlib import Path
import ast
import re

root = Path('$SCRIPT_DIR')
targets = sorted((root / 'hooks').glob('*.sh')) + sorted((root / 'tests').glob('*.sh'))
bad = []


def is_python_heredoc_delimiter(line: str) -> bool:
    return line.strip() in {'PY', 'PY' + chr(34)}


def normalize_embedded_python(code: str) -> str:
    return code.replace(chr(92) + chr(34), chr(34))

def check_code(path: Path, line_no: int, label: str, code: str) -> None:
    try:
        ast.parse(code)
        return
    except SyntaxError as exc:
        original_exc = exc

    # Snippets embedded inside shell double-quoted check strings escape Python
    # quotes for the shell. Real hook heredocs are already raw Python, so keep
    # the original source authoritative and only fall back to de-escaping after
    # the raw parse fails.
    normalized = normalize_embedded_python(code)
    if normalized != code:
        try:
            ast.parse(normalized)
            return
        except SyntaxError:
            pass

    bad.append(f'{path.relative_to(root)}:{line_no}: {label}: {original_exc.msg}')

for path in targets:
    text = path.read_text(errors='ignore')
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        if \"<<'PY'\" not in lines[index]:
            index += 1
            continue
        start = index + 1
        end = start
        while end < len(lines) and not is_python_heredoc_delimiter(lines[end]):
            end += 1
        if end >= len(lines):
            bad.append(f'{path.relative_to(root)}:{index + 1}: unterminated Python heredoc')
            break
        check_code(path, start + 1, 'python heredoc', '\n'.join(lines[start:end]))
        index = end + 1

    for match in re.finditer(r\"python3\\s+-c\\s+'\\n(?P<code>.*?)\\n\\s*'\", text, flags=re.S):
        line_no = text[:match.start('code')].count('\\n') + 1
        check_code(path, line_no, 'python -c block', match.group('code'))

if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"

if command -v node >/dev/null 2>&1; then
  check "workflow JS files parse" "bad=0; while IFS= read -r file; do node --check \"\$file\" || bad=1; done < <(find '$SCRIPT_DIR/.claude/workflows' '$SCRIPT_DIR/tests' -type f \( -name '*.js' -o -name '*.workflow.js' \) | sort); [ \"\$bad\" -eq 0 ]"
else
  echo "  ℹ️ SKIP: workflow JS parse check (node not installed)"
fi

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
