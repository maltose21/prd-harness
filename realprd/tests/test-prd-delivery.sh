#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python3 - "$ROOT" <<'PY'
from pathlib import Path
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(sys.argv[1])
CHECKERS = ['hooks/validate-prd-delivery.sh', 'hooks/validate-prd-l0.sh', 'hooks/validate-prd-source-coverage.sh', 'hooks/lib-prd-tech-scan.sh', 'hooks/lib-prd-deliver-scan.sh']

class DeliveryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        self.root = ROOT
        self.draft = self.base/'docs/prd/test/draft/v1.md'
        self.final = self.base/'docs/prd/test/deliver/final.md'
        self.report = self.base/'review-log.md'
        self.source = self.base/'original-brd.md'
        self.draft.parent.mkdir(parents=True)
        self.final.parent.mkdir(parents=True)
        self.source.write_text('沙箱业务输入：查询余额，无候选返回空。')
        self.draft.write_text('''## 0. BRD充分性
内部分析。
## 0.5 维度分解
### 组合矩阵
| 场景 | 功能 |
|---|---|
| 查询 | 3.1 |
## 1. 背景
查询余额。
## 2. 流程
本方查询。
## 3. 功能需求
### 3.1 查询余额
- 返回余额；无候选时返回空。[from:原始BRD]
## 4. 验收标准
- 验收：无候选返回空。[from:原始BRD]
## 5. 性能要求
- 失败只影响对应对象。[from:原始BRD]
## 6. 待产研讨论
批量规模待确认。
## 7. 问题
无。
## 8. 溯源记录
真实来源为沙箱original-brd.md。
## 9. 知识变更
不写库。
## 10. 迭代状态
仅程序回归样本，不代表业务独立通过。
''')
        self.final.write_text('## 1. 背景\n查询余额。\n## 2. 功能需求\n返回余额，无候选返回空。\n')
        self.bind()

    def tearDown(self):
        self.tmp.cleanup()

    def entry(self, path):
        return dict(path=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest())

    def bind(self, mutate=None):
        prefix='程序回归报告样本；不是正式 PRD 独立审查记录。\n'
        data=dict(schema_version=1, status='passed',
                  independent_review=dict(status='passed', independent=True, reviewer='fixture-only', scope='full-current-draft'),
                  format_equivalence=dict(status='passed', evidence='fixture conversion check', checked=['conditions','amounts','objects','negations','order','outputs']),
                  draft=self.entry(self.draft), final=self.entry(self.final),
                  report_sha256=hashlib.sha256(prefix.encode()).hexdigest(),
                  sources=[self.entry(self.source)], checkers=[dict(path=rel,sha256=self.entry(self.root/rel)['sha256']) for rel in CHECKERS])
        if mutate: mutate(data)
        self.report.write_text(prefix+'<!-- realprd-review-binding\n'+json.dumps(data)+'\n-->\n')

    def run_gate(self, expected, env=None):
        proc=subprocess.run(['bash',str(self.root/'hooks/validate-prd-delivery.sh'),str(self.draft),str(self.report),str(self.final)],capture_output=True,text=True,timeout=45,env=env)
        self.assertEqual(proc.returncode,expected,proc.stdout+proc.stderr)
        result=json.loads(proc.stdout)
        self.assertEqual(result['status'],'passed' if expected==0 else 'failed')
        return result

    def test_same_version_passes(self): self.run_gate(0)
    def test_missing_report_blocks(self): self.report.unlink(); self.run_gate(2)
    def test_missing_draft_blocks(self): self.draft.unlink(); self.run_gate(2)
    def test_rule_edit_invalidates_review(self): self.draft.write_text(self.draft.read_text().replace('返回空','返回余额')); self.run_gate(2)
    def test_final_edit_invalidates_review(self): self.final.write_text(self.final.read_text()+'修改金额。'); self.run_gate(2)
    def test_source_edit_invalidates_review(self): self.source.write_text('新业务回答'); self.run_gate(2)
    def test_checker_version_invalidates_review(self): self.bind(lambda d:d['checkers'][0].update(sha256='0'*64)); self.run_gate(2)
    def test_report_edit_invalidates_review(self): self.report.write_text('改报告。'+self.report.read_text()); self.run_gate(2)
    def test_main_check_is_not_independent_review(self): self.bind(lambda d:d['independent_review'].update(independent=False)); self.run_gate(2)
    def test_partial_review_blocks(self): self.bind(lambda d:d['independent_review'].update(scope='changed-only')); self.run_gate(2)
    def test_incomplete_conversion_blocks(self): self.bind(lambda d:d['format_equivalence'].update(status='pending')); self.run_gate(2)
    def test_missing_sources_blocks(self): self.bind(lambda d:d.update(sources=[])); self.run_gate(2)
    def test_refreshed_hash_cannot_hide_source_failure(self):
        self.draft.write_text(self.draft.read_text().replace('[from:原始BRD]','')); self.bind()
        result=self.run_gate(2); self.assertTrue(any(c['check']=='strict sources' and c['exit_code']==2 for c in result['checks']))
    def test_refreshed_hash_cannot_hide_language_failure(self):
        self.final.write_text(self.final.read_text()+'返回状态码：404。'); self.bind()
        self.run_gate(2)
    def test_environment_cannot_redirect_target(self):
        env=dict(os.environ,PRD_L0_TARGET='/missing/other/draft/v1.md'); self.run_gate(0,env)
    def test_timeout_is_unfinished_not_passed(self):
        self.root=self.base/'isolated-root'; shutil.copytree(ROOT/'hooks',self.root/'hooks')
        gate=self.root/'hooks/validate-prd-l0.sh'
        marker=self.base/'called'
        gate.write_text(f'#!/usr/bin/env bash\nif [ ! -f "{marker}" ]; then touch "{marker}"; sleep 31; fi\nexit 0\n')
        self.bind(); result=self.run_gate(2)
        self.assertTrue(any(c.get('status')=='timeout' for c in result['checks']))

unittest.main(argv=['delivery-regressions'],verbosity=2)
PY
