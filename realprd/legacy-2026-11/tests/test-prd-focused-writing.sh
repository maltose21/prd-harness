#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python3 -m unittest discover -s "$ROOT/hooks" -p 'test_prd_focus.py'

PRD_L0_TARGET="$ROOT/tests/fixtures/prd-focused-deliver.md" bash "$ROOT/hooks/validate-prd-l0.sh"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/deliver"
printf '# 空稿\n\n## 1. 背景与本期改动\n只有背景\n' > "$TMP/deliver/final.md"
set +e
PRD_L0_TARGET="$TMP/deliver/final.md" bash "$ROOT/hooks/validate-prd-l0.sh" >/dev/null 2>&1
CODE=$?
set -e
[ "$CODE" -eq 2 ] || { echo '缺功能正文仍应被拦截'; exit 1; }

# Contract wiring is deterministic; actual writing behavior is evaluated separately.
python3 -I - "$ROOT" <<'PY'
from pathlib import Path
import json
import re
import sys
root = Path(sys.argv[1])
contract = (root / 'knowledge/process/prd-writing-contract.md').read_text()
draft = (root / 'knowledge/templates/draft-template.md').read_text()
quality = (root / 'knowledge/process/prd-quality-standard.md').read_text()
features = (root / 'knowledge/templates/feature-list-template.md').read_text()
grounding = (root / 'knowledge/process/reality-grounding.md').read_text()
ids = ['card-prd-writer', 'card-prd-reviewer', 'card-draft-pipeline', 'card-deliver-pipeline', 'card-extract-pipeline']
skills = {sid: (root / 'skills' / sid / 'SKILL.md').read_text() for sid in ids}
deliver = skills['card-deliver-pipeline']
hooks = json.loads((root / 'hooks/hooks.json').read_text())['hooks']
stop = next(h['prompt'] for entry in hooks['Stop'] for h in entry['hooks'] if h.get('type') == 'agent')
checks = [
    ('continuous decisions have inputs, order and fallback', all(x in contract for x in ['连续择一', '判断所需资料', '正常未中继续', '最终兜底'])),
    ('fetch-all is conditional, not a universal gate', '不强制所有决策类一次取全' in contract),
    ('necessary multi-touch repetition remains', all(x in contract for x in ['节内自包含', '必要重复不删'])),
    ('sum, same-tier and first-hit semantics remain', all(x in contract for x in ['多条合计不改成取最大', '同活动同档不拆配', '首个命中不改成跨权益选优'])),
    ('unknown is not silently normal empty', all(x in contract for x in ['失败、未知和部分取得', '不代拍继续或无权益'])),
    ('state, consume and simple fields retain their own spine', all(x in contract for x in ['状态流转', '消费写', '简单字段增补'])),
    ('figures map to rules and are examples', all(x in contract for x in ['映射到对应规则旁', '图例数值只作示意', '实际可读性'])),
    ('partial answers do not confirm supply', all(x in contract for x in ['补充只确认已答部分', '暂定/等确认', '生产供给或上线已确认'])),
    ('draft no longer forces two body blocks', '业务规则区必须分为两部分' not in draft),
    ('quality does not require field headings', '检测对应子字段标题存在' not in quality),
    ('all five skills are versioned and project-bound', all(re.search(r'^version: [0-9]+\.[0-9]+\.[0-9]+$', text, re.M) and '<项目根>/' in text for text in skills.values())),
    ('roles consume current hook output, not missing feedback', all('零候选静默' in skills[sid] and '宿主主流程' in skills[sid] for sid in ids[:4])),
    ('extract and draft apply partial answers', all('未答' in skills[sid] and '补充只确认已答部分' in skills[sid] for sid in ['card-extract-pipeline', 'card-draft-pipeline'])),
    ('delivery validators use actual skill IDs', '| card-language-compliance |' in deliver and '| card-completeness-checker |' in deliver),
    ('delivery preserves trace and snapshot host execution', all(x in deliver for x in ['宿主主流程执行', 'record-artifact', 'compute-adoption', '不能因角色移除Bash而默默跳过'])),
    ('delivery checks actual figures and remote version', all(x in deliver for x in ['正常阅读入口', '云端旧版', '本地与云端版本', '本期原图→规则位置'])),
    ('Stop permits trimmed delivery without risk labels', 'deliver §1~§6契约' not in stop and 'deliver不要求' in stop),
    ('Stop shares the writing contract', 'knowledge/process/prd-writing-contract.md' in stop),
    ('split axis follows the source document structure', all(x in features for x in ['拆分轴默认跟随需求文档自身的组织方式', '开发只读这一节能不能实施', '偏离来源结构轴'])),
    ('source-axis rule keeps the existing anti-oversplit guard', all(x in features for x in ['不自动拆点', '保留原需求→功能节映射'])),
    ('names and quotes follow the source wording', all(x in contract for x in ['沿用来源名称与原话', '不逐字照抄进正文', '不默认采信先出现的一处'])),
    ('corrections are verified across all matching spots before the next version', all(x in contract for x in ['登记本轮纠正项', '未核对不交下一版', '不只改被点名的那一处', '同一纠正再次被提出按返工处理'])),
    ('blocking asks are batched when PM opens the business channel', all(x in grounding for x in ['可以代问业务方', '一次成套提出', '非阻塞项仍留清单'])),
]
for name, passed in checks:
    print(('PASS: ' if passed else 'FAIL: ') + name)
failed = [name for name, passed in checks if not passed]
print(f'Focused contract: {len(checks)-len(failed)} passed, {len(failed)} failed')
assert not failed, failed
PY
