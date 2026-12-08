"""Observable failure/recovery tests for shared artifact writes."""
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import artifact_io


class ArtifactWrites(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='artifact paths 空间 ')
        self.root = Path(self.tmp.name)
        self.source = self.root / 'source.md'
        self.source.write_text('source')

    def tearDown(self):
        self.tmp.cleanup()

    def test_source_aliases_and_duplicate_outputs_rejected(self):
        alias = self.root / 'alias'
        alias.symlink_to(self.source)
        hard = self.root / 'hard'
        os.link(self.source, hard)
        for output in [self.source, alias, hard]:
            with self.subTest(output=output), self.assertRaises(ValueError):
                artifact_io.write_outputs([(output, 'damage')], inputs=[self.source])
        output = self.root / 'new'
        with self.assertRaises(ValueError):
            artifact_io.write_outputs([(output, 'first'), (output, 'second')])
        self.assertFalse(output.exists())
        self.assertEqual(self.source.read_text(), 'source')

    def test_second_target_failure_changes_no_output(self):
        first = self.root / 'first'
        first.write_text('old')
        second = self.root / 'second'
        second.mkdir()
        with self.assertRaises(ValueError):
            artifact_io.write_outputs([(first, 'new'), (second, 'new')])
        self.assertEqual(first.read_text(), 'old')
        self.assertFalse(list(self.root.glob('.*.artifact-tmp')))

    def test_mid_commit_failure_rolls_back_and_can_retry(self):
        first, second = self.root / 'first', self.root / 'second'
        first.write_text('original')
        replace = artifact_io.os.replace
        calls = []

        def fail_once(left, right):
            calls.append(right)
            if len(calls) == 2:
                raise OSError('injected second replacement failure')
            return replace(left, right)

        with patch.object(artifact_io.os, 'replace', side_effect=fail_once), self.assertRaises(OSError):
            artifact_io.write_outputs([(first, 'changed'), (second, b'second')])
        self.assertEqual(first.read_text(), 'original')
        self.assertFalse(second.exists())
        self.assertFalse(list(self.root.glob('.*.artifact-tmp')))
        artifact_io.write_outputs([(first, 'changed'), (second, b'second')])
        self.assertEqual(first.read_text(), 'changed')
        self.assertEqual(second.read_text(), 'second')

    def test_source_directory_protection_and_parent_aliases(self):
        source_dir = self.root / 'draft'
        source_dir.mkdir()
        with self.assertRaises(ValueError):
            artifact_io.write_outputs([(source_dir / 'new', 'damage')], protected_roots=[source_dir])
        parent = self.root / 'linked'
        parent.symlink_to(self.root, target_is_directory=True)
        with self.assertRaises(ValueError):
            artifact_io.write_outputs([(self.root / 'new', 'one'), (parent / 'new', 'two')])

    def test_rollback_preserves_new_external_edit_and_retains_recovery_copy(self):
        first, second = self.root / 'first', self.root / 'second'
        first.write_text('original')
        replace = artifact_io.os.replace
        count = []

        def injected(left, right):
            count.append(right)
            if len(count) == 2:
                first.write_text('external edit after first replacement')
                raise OSError('second commit failed')
            return replace(left, right)

        with patch.object(artifact_io.os, 'replace', side_effect=injected), self.assertRaisesRegex(OSError, '保留恢复副本'):
            artifact_io.write_outputs([(first, 'generated'), (second, 'new')])
        self.assertEqual(first.read_text(), 'external edit after first replacement')
        self.assertFalse(second.exists())
        recovery = list(self.root.glob('.first.*.artifact-tmp'))
        self.assertEqual(len(recovery), 1)
        self.assertEqual(recovery[0].read_text(), 'original')

    def test_concurrent_change_aborts_before_replacement(self):
        stage = artifact_io._stage

        def changing_stage(*args, **kwargs):
            staged = stage(*args, **kwargs)
            self.source.write_text('concurrent source')
            return staged

        output = self.root / 'new'
        with patch.object(artifact_io, '_stage', side_effect=changing_stage), self.assertRaises(ValueError):
            artifact_io.write_outputs([(output, 'new')], inputs=[self.source])
        self.assertFalse(output.exists())
        self.assertEqual(self.source.read_text(), 'concurrent source')


if __name__ == '__main__':
    unittest.main()
