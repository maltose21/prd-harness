#!/usr/bin/env python3
"""Offline layout and regression checks; does not access a user's PRD or network."""
import argparse
from pathlib import Path
import subprocess
import sys


def main(argv=None):
    argparse.ArgumentParser(description=__doc__).parse_args(argv)
    root = Path(__file__).resolve().parents[1]
    descriptor = 'MODULE.md' if (root / 'MODULE.md').is_file() else 'SKILL.md'
    required = [descriptor, 'references/extraction-guide.md', 'references/judging-guide.md']
    required += ['scripts/' + name for name in ['score.py', 'requirement_coverage.py', 'scoring_policy.py', 'weights.json',
                 'evidence_guard.py', 'artifact_io.py', 'runtime_io.py', 'test_score.py', 'test_scoring_v2.py']]
    missing = [name for name in required if not (root / name).is_file()]
    if missing:
        print('Missing skill files: ' + ', '.join(missing), file=sys.stderr)
        return 2
    result = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'discover', '-s', str(root / 'scripts'), '-p', 'test_*.py'],
                            cwd=str(root.parent), capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(result.stdout + result.stderr)
    return 0 if result.returncode == 0 and 'Ran 0 tests' not in result.stdout + result.stderr else 2


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())
