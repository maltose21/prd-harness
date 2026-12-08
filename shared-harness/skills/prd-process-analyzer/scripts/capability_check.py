#!/usr/bin/env python3
"""Run isolated local contract checks for one capability or the whole skill.

Does not invoke an AI, read a user's PRD, log in, or publish. Semantic choices,
real client versions and knowledge-store permissions need separate forward tests.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys


CHECKS = {
    'ingest': ['test_convert_transcript', 'test_client_adapters', 'test_measurement_integrity'],
    'process': ['test_scan_transcript', 'test_dialogue_check', 'test_dialogue_classification', 'test_adoption_rate',
                'test_adoption_integrity', 'test_adoption_profiles', 'test_metric_bindings', 'test_evidence_guard',
                'test_process_score', 'test_rework_trace', 'test_audit_regressions'],
    'feedback': ['test_feedback_bundle', 'test_feedback_destination'],
    'classification': ['test_dialogue_check', 'test_dialogue_classification'],
    'handoff': ['test_capability_modes.LocalModes.test_handoff_without_process_report_and_without_approval',
                'test_feedback_integration.Integration.test_edited_confirmation_is_preserved_before_any_report_replacement',
                'test_feedback_integration.Integration.test_changed_plan_refreshes_unedited_prompt_instead_of_reusing_old_hash'],
    'apply-selected': ['test_feedback_bundle', 'test_feedback_destination'],
    'render': ['test_render_html', 'test_capability_modes.LocalModes.test_render_refuses_source_path_without_damage'],
    'compose': ['test_feedback_integration', 'test_capability_modes', 'test_artifact_io'],
    'publish': ['test_report_to_joyspace', 'test_team_distribution', 'test_report_delivery'],
}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', choices=['all'] + list(CHECKS), default='all')
    parser.add_argument('--list', action='store_true', help='show plan only')
    args = parser.parse_args(argv)
    selected = CHECKS if args.mode == 'all' else {args.mode: CHECKS[args.mode]}
    result = {'mode': args.mode, 'checks': selected,
              'limits': '仅本地契约回归；apply-selected检查状态/证据约束，不执行任意知识库编辑；'
                        '不证明语义正确、真实客户端端到端、完成事件已接入或远端上报通过'}
    if args.list:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    modules = list(dict.fromkeys(name for names in selected.values() for name in names))
    run = subprocess.run([sys.executable, '-B', '-m', 'unittest'] + modules,
                         cwd=str(Path(__file__).resolve().parent), capture_output=True,
                         text=True, encoding='utf-8', errors='replace')
    result.update(status='local_contract_tests_passed' if run.returncode == 0 else 'failed',
                  exit_code=run.returncode, test_output=run.stdout + run.stderr)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if run.returncode == 0 else 2


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())
