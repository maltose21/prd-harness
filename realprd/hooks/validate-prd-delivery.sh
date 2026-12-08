#!/usr/bin/env bash
# Explicit delivery preflight: draft, independent review report, reading copy.
# The binding is appended to the existing report; hashes prove version identity,
# not the truth of claims or the authenticity of an independent review.
set -uo pipefail
HOOK_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [[ $# == 3 && -f "$(dirname "$1")/../process/run.json" ]]; then
  prd_dir="$(cd "$(dirname "$1")/.." && pwd)"
  python3 - "$HOOK_DIR" "$prd_dir" "$@" <<'CHECK_PATHS' || exit 2
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from prd_flow import ROOT, latest
prd, draft, review, final = map(lambda name: Path(name).resolve(), sys.argv[2:])
if prd.parent != ROOT/'docs/prd' or (draft,review,final) != (
        latest(prd,'draft'), prd/'draft/review-log.md', prd/'deliver/final.md'):
    sys.exit('需要本项目同一需求的当前草稿、评审记录和终稿')
CHECK_PATHS
  exec python3 "$HOOK_DIR/prd_flow.py" verify "$(basename "$prd_dir")"
fi
python3 - "$HOOK_DIR/.." "$@" <<'PY'
from pathlib import Path
import hashlib
import json
import os
import re
import subprocess
import sys

root = Path(sys.argv[1]).resolve()
errors = []
checks = []
required_checkers = [
    'hooks/validate-prd-delivery.sh', 'hooks/validate-prd-l0.sh',
    'hooks/validate-prd-source-coverage.sh', 'hooks/lib-prd-tech-scan.sh',
    'hooks/lib-prd-deliver-scan.sh',
]

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def bound_path(entry):
    path = Path(entry['path'])
    return (root / path).resolve() if not path.is_absolute() else path.resolve()

def verify(entry, label, expected=None):
    path = bound_path(entry)
    if expected is not None and path != expected:
        raise ValueError(label + ': 绑定的文件不是指定当前稿')
    if not path.is_file() or digest(path) != entry['sha256']:
        raise ValueError(label + ': 文件缺失或内容已变化，旧审核过期')
    return path

def gate(label, command):
    env = dict(os.environ)
    env.pop('PRD_L0_TARGET', None)
    try:
        proc = subprocess.run(command, cwd=root, env=env, capture_output=True, text=True, timeout=30)
        checks.append(dict(check=label, exit_code=proc.returncode, output=proc.stdout + proc.stderr))
        if proc.returncode:
            errors.append(label + ': 检查未通过')
    except subprocess.TimeoutExpired:
        checks.append(dict(check=label, status='timeout'))
        errors.append(label + ': 超时，未完成')

try:
    if len(sys.argv) != 5:
        raise ValueError('用法：bash hooks/validate-prd-delivery.sh <draft> <review-report> <final>')
    draft, report, final = (Path(arg).resolve() for arg in sys.argv[2:])
    for path in (draft, report, final):
        if not path.is_file():
            raise ValueError('指定文件不存在：' + str(path))
    report_text = report.read_text(encoding='utf-8')
    blocks = list(re.finditer(r'<!-- realprd-review-binding\s*\n(.*?)\n-->', report_text, flags=re.S))
    if len(blocks) != 1 or report_text[blocks[0].end():].strip():
        raise ValueError('缺少唯一的末尾审核绑定记录，不能沿用旧 pass')
    block = blocks[0]
    binding = json.loads(block.group(1))
    if binding['schema_version'] != 1 or binding['status'] != 'passed':
        raise ValueError('审核/转换尚未完成或失败')
    review = binding['independent_review']
    if (review['status'] != 'passed' or review['independent'] is not True
            or not review['reviewer'].strip() or review['scope'] != 'full-current-draft'):
        raise ValueError('未完成当前完整稿独立审查；主流程补核不等于独立通过')
    conversion = binding['format_equivalence']
    if (conversion['status'] != 'passed' or not conversion['evidence'].strip()
            or set(conversion['checked']) != {'conditions', 'amounts', 'objects', 'negations', 'order', 'outputs'}):
        raise ValueError('缺少裁剪前后业务等价核验，纯格式改动也不能口头豁免')
    if hashlib.sha256(report_text[:block.start()].encode()).hexdigest() != binding['report_sha256']:
        raise ValueError('审核报告正文已变化')
    verify(binding['draft'], 'draft', draft)
    verify(binding['final'], 'final', final)
    if not binding['sources']:
        raise ValueError('缺少实际来源/回答与规则读取清单')
    for entry in binding['sources']:
        verify(entry, '来源')
    recorded = {entry['path']: entry for entry in binding['checkers']}
    for rel in required_checkers:
        verify(recorded[rel], '校验版本', (root / rel).resolve())
    gate('L0 draft', ['bash', str(root/'hooks/validate-prd-l0.sh'), str(draft)])
    gate('strict sources', ['bash', str(root/'hooks/validate-prd-source-coverage.sh'), '--strict', str(draft)])
    gate('L0 final', ['bash', str(root/'hooks/validate-prd-l0.sh'), str(final)])
    # Recheck after execution as well, so edits during preflight do not inherit pass.
    verify(binding['draft'], 'draft', draft)
    verify(binding['final'], 'final', final)
    if report.read_text(encoding='utf-8') != report_text:
        raise ValueError('检查期间审核报告变化')
    for entry in binding['sources'] + binding['checkers']:
        verify(entry, '来源/校验版本')
except (OSError, UnicodeError, ValueError, KeyError, TypeError, AttributeError) as exc:
    errors.append(str(exc))

print(json.dumps(dict(status='failed' if errors else 'passed', checks=checks, errors=errors), ensure_ascii=False, indent=2))
raise SystemExit(2 if errors else 0)
PY
