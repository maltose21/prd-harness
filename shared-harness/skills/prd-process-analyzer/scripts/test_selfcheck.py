"""安装自检必须能拒绝缺测试、零测试与非零退出码。"""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import selfcheck


class TestSelfcheck(unittest.TestCase):
    def test_missing_tests_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / 'SKILL.md').write_text('skill')
            for name in list(selfcheck.SCRIPTS) + selfcheck.TESTS:
                p = root / 'scripts' / name
                p.parent.mkdir(exist_ok=True)
                p.write_text('pass')
            for name in selfcheck.REFS:
                p = root / name
                p.parent.mkdir(exist_ok=True)
                p.write_text('template')
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertTrue(selfcheck.check_layout(td))
                (root / 'scripts' / selfcheck.TESTS[0]).unlink()
                self.assertFalse(selfcheck.check_layout(td))

    def test_nonzero_help_rejected_without_traceback(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'scripts' / 'scan_transcript.py'
            p.parent.mkdir()
            p.write_text('pass')
            result = SimpleNamespace(returncode=2, stdout='', stderr='blocked')
            with patch.object(selfcheck.subprocess, 'run', return_value=result), \
                    contextlib.redirect_stdout(io.StringIO()):
                self.assertFalse(selfcheck.check_callable(td))

    def test_zero_tests_rejected(self):
        result = SimpleNamespace(returncode=0, stdout='', stderr='Ran 0 tests\n\nOK')
        with patch.object(selfcheck.subprocess, 'run', return_value=result), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertFalse(selfcheck.check_tests('/tmp'))
