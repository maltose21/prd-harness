#!/usr/bin/env python3
"""Finalize the single evaluation and automatically deliver via saved configuration.

The analyzer path is explicit. This script does not invoke a model, create
knowledge cards or publish a separate process report.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from contextlib import contextmanager

from artifact_io import write_outputs, capture_inputs, assert_unchanged
from check_eval_bundle import check_bundle, analyzer_scripts, adoption_sources, check_reader_sections, check_output_paths
from metric_validation import load_object
from report_delivery import resolve_policy, deliver


def run_json(command):
    run = subprocess.run(command, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if run.returncode:
        raise ValueError((run.stderr or run.stdout).strip() or '子命令失败: ' + str(command[1]))
    try:
        result = json.loads(run.stdout)
    except ValueError as exc:
        raise ValueError('子命令未返回可复核JSON结果: ' + str(command[1])) from exc
    if not isinstance(result, dict):
        raise ValueError('子命令结果不是JSON对象')
    return result


def save_receipt(path, result, inputs):
    write_outputs([(path, json.dumps(result, ensure_ascii=False, indent=2) + '\n')], inputs=inputs)


@contextmanager
def exclusive_run(root):
    """Do not interleave managed outputs or ask the publisher twice concurrently."""
    path = root / '.eval-finalize.lock'
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise ValueError('本目录已有综合收尾进行中；若进程异常退出，先确认无运行进程再清理锁: ' + str(path)) from exc
    try:
        os.write(fd, ('pid=%d\n' % os.getpid()).encode('ascii'))
        os.close(fd)
        yield
    finally:
        path.unlink(missing_ok=True)


def protected_inputs(root, md):
    paths = [md, md.with_suffix('.html'), root / 'feedback.json', root / 'process-judgements.json',
             root / 'process-scored.json', root / 'process-report.md', root / 'changepoints.json',
             root / 'changepoint-score' / 'changepoints.json', root / 'changepoint-score' / 'scored.json']
    for path in list(paths):
        if path.suffix == '.json' and path.is_file():
            data = load_object(path)
            for source in data.get('sources', []):
                if isinstance(source, dict) and isinstance(source.get('path'), str):
                    paths.append(path.parent / source['path'])
    return paths + adoption_sources(root)


def managed_outputs(root, md):
    outputs = [md, md.with_suffix('.html'), root / 'knowledge-confirmation.md', root / 'apply-feedback-prompt.md']
    outputs += [root / '04-render' / name for name in (
        'eval-check.json', 'feedback-check.json', 'handoff-check.json', 'report-delivery.json',
        'joyspace-upload.json', 'joyspace-upload-error.json')]
    return outputs


def preflight_outputs(root, md, sources):
    check_output_paths(root, managed_outputs(root, md), sources)


def finalize(markdown, analyzer_dir, publish=False, publisher=None, publish_only=False, new_run=False, scorer_dir=None,
             local_only=False, delivery_config=None, local_review=False):
    if local_only and (publish or publish_only):
        raise ValueError('显式仅本地不能同时要求发布')
    if publish_only and new_run:
        raise ValueError('仅恢复发布须沿用上一次执行，不接受新运行参数')
    requested = Path(markdown).expanduser()
    if requested.is_symlink():
        raise ValueError('报告不能是符号链接，请给本次运行中的实际路径')
    md = requested.resolve()
    if md.suffix.lower() != '.md' or not md.parent.is_dir():
        raise ValueError('须提供本次产物目录中的Markdown报告路径')
    with exclusive_run(md.parent):
        if local_review:
            if publish or publish_only or publisher or new_run or delivery_config:
                raise ValueError('本地证据报告不接受发布参数')
            return finalize_local_review(md, analyzer_dir)
        from partial_eval import product_score_pending, finalize_partial
        if product_score_pending(md.parent):
            return finalize_partial(md, analyzer_dir, local_only, publisher, delivery_config,
                                    publish or publish_only or bool(publisher), new_run, publish_only)
        if not md.is_file():
            raise ValueError('完整产物账已存在，须先完成合并正文再收尾')
        return _finalize(md, analyzer_dir, publish, publisher, publish_only, new_run, scorer_dir,
                         local_only, delivery_config)


def finalize_local_review(md, analyzer_dir):
    """Render an explicitly incomplete report without granting publish eligibility."""
    from check_process_report import check_report

    scripts, root = analyzer_scripts(analyzer_dir), md.parent
    if md.name not in ('eval-report.md', 'process-report.md'):
        raise ValueError('本地证据报告须使用 eval-report.md 或 process-report.md')
    if md.is_symlink() or not md.is_file():
        raise ValueError('请先保存本地证据报告正文')
    body = md.read_text(encoding='utf-8')
    if '## 评估状态：本地证据报告，完整评估未通过' not in body.splitlines():
        raise ValueError('本地证据报告须在正文标明完整评估未通过')
    check_reader_sections(body)
    check_report(root, report_path=md, strict_evidence=False)
    html = md.with_suffix('.html')
    receipt = root / '04-render' / (md.stem + '-local-review.json')
    for path in (html, receipt):
        if path.is_symlink() or root not in path.resolve().parents:
            raise ValueError('本地输出链接或路径超出本次目录: ' + str(path))
    source = subprocess.run([sys.executable, '-B', str(scripts / 'render_html.py'), str(md), str(html)],
                            capture_output=True, text=True, encoding='utf-8', errors='replace')
    if source.returncode:
        raise ValueError('本地证据报告渲染失败: ' + (source.stderr or source.stdout).strip())
    result = {'schema': 'prd-evaluation/local-review/v1', 'status': 'local_review_rendered',
              'evaluation_complete': False, 'publish_status': 'not_requested', 'delivery_complete': True,
              'markdown': str(md), 'html': str(html), 'checks': ['report_layout', 'same_source_render'],
              'md_sha256': hashlib.sha256(md.read_bytes()).hexdigest(),
              'html_sha256': hashlib.sha256(html.read_bytes()).hexdigest()}
    save_receipt(receipt, result, [md, html])
    return result


def _finalize(md, analyzer_dir, publish=False, publisher=None, publish_only=False, new_run=False, scorer_dir=None,
              local_only=False, delivery_config=None):
    scripts, root = analyzer_scripts(analyzer_dir), md.parent
    if local_only and (publish or publish_only):
        raise ValueError('显式仅本地不能同时要求发布')
    policy = resolve_policy(md, [Path(__file__).resolve().parent.parent, scripts.parent],
                            local_only, publisher, delivery_config, publish or publish_only or bool(publisher))
    receipt_path = root / '04-render' / 'eval-check.json'
    if md.name == 'process-report.md':
        raise ValueError('综合入口只能收尾最终合并报告；不能把中间process-report当最终评估发布')
    result = {'schema': 'prd-evaluation/finalize/v1', 'status': 'local_incomplete',
              'evaluation_complete': False,
              'publication_owner': 'prd-eval', 'markdown': str(md), 'html': str(md.with_suffix('.html')),
              'publish_status': 'not_requested', 'child_publish_invocations': 0}
    inputs = protected_inputs(root, md)
    preflight_outputs(root, md, inputs[2:])
    intended = {path.resolve() for path in managed_outputs(root, md)}
    checked_outputs = False
    try:
        if not publish_only:
            # All semantic decisions already exist. A bad main number or stale
            # original evidence stops before any managed report replacement.
            initial = check_bundle(root, analyzer_dir, report_path=md, require_feedback_section=False, scorer_dir=scorer_dir)
            preflight_outputs(root, md, [path for path in initial['inputs_sha256'] if Path(path).resolve() not in intended]
                              + initial['protected_sources'])
            checked_outputs = True
            local = run_json([sys.executable, '-B', str(scripts / 'finalize_process.py'), str(md), '--mode', 'full', '--local-only'])
            if local.get('status') != 'local_finalized' or local.get('mode') != 'full':
                raise ValueError('综合报告未完成full本地收尾')
        gate = check_bundle(root, analyzer_dir, report_path=md, require_feedback_section=True, scorer_dir=scorer_dir)
        preflight_outputs(root, md, [path for path in gate['inputs_sha256'] if Path(path).resolve() not in intended]
                          + gate['protected_sources'])
        checked_outputs = True
        if publish_only:
            previous = load_object(receipt_path)
            if (previous.get('status') != 'local_ready' or
                    previous.get('local_check', {}).get('inputs_sha256') != gate['inputs_sha256']):
                raise ValueError('仅恢复发布要求当前产物与上次local_ready完整输入版本一致；有变化须重新本地收尾')
        inputs = list(gate['inputs_sha256']) + gate['protected_sources']
        result.update(status='local_ready', evaluation_complete=gate['assessment_complete'], local_check=gate,
                      md_sha256=gate['inputs_sha256'][str(md)],
                      html_sha256=gate['inputs_sha256'][str(md.with_suffix('.html'))])
        save_receipt(receipt_path, result, inputs)
        if policy['mode'] != 'local':
            frozen = capture_inputs(inputs)
            for path, digest in gate['inputs_sha256'].items():
                if hashlib.sha256(Path(path).read_bytes()).hexdigest() != digest:
                    raise ValueError('发布前输入已变化，请重审: ' + path)
            assert_unchanged(frozen)
            outcome = deliver(md, scripts.parent, policy, 'prd-eval', new_run, expected_hashes=result)
            result.update(publish_status=outcome['publish_status'], delivery=outcome,
                          delivery_complete=outcome['delivery_complete'])
            if outcome.get('publication'):
                result['publication'] = outcome['publication']
            if outcome.get('error'):
                result['publish_error'] = outcome['error']
            save_receipt(receipt_path, result, inputs)
        else:
            outcome = deliver(md, scripts.parent, policy, 'prd-eval', new_run)
            result.update(publish_status=outcome['publish_status'], delivery=outcome,
                          delivery_complete=outcome['delivery_complete'], delivery_reason=policy['reason'])
            save_receipt(receipt_path, result, inputs)
        return result
    except (OSError, ValueError, SystemExit) as exc:
        result.update(status='local_incomplete', evaluation_complete=False, error=str(exc))
        # An invalid input set cannot authorize writing a receipt over an
        # unknown evidence path. Every resume revalidates the old receipt.
        if checked_outputs and not publish_only:
            save_receipt(receipt_path, result, inputs)
        raise ValueError('综合本地收尾未通过: ' + str(exc)) from exc


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('markdown', type=Path)
    parser.add_argument('--analyzer-dir', required=True, type=Path)
    parser.add_argument('--scorer-dir', type=Path, help='默认同级prd-changepoint-scorer')
    delivery = parser.add_mutually_exclusive_group()
    delivery.add_argument('--publish', action='store_true', help='兼容显式发布；已有配置时默认自动同步')
    delivery.add_argument('--local-only', action='store_true', help='明确只做本地，不同步团队空间')
    delivery.add_argument('--local-review', action='store_true', help='渲染已标未完成的本地证据报告，只校验布局，不赋予上报资格')
    parser.add_argument('--delivery-config', type=Path, help='本次已选择的发布配置，默认项目/技能reporting.json')
    parser.add_argument('--publisher', choices=['joyspace'])
    parser.add_argument('--publish-only', action='store_true', help='仅恢复当前已收尾报告发布，不重复分析/生成反馈')
    parser.add_argument('--new-run', action='store_true', help='显式新一轮评估发布；原失败恢复不加')
    args = parser.parse_args(argv)
    try:
        result = finalize(args.markdown, args.analyzer_dir, args.publish, args.publisher, args.publish_only, args.new_run,
                          args.scorer_dir, args.local_only, args.delivery_config, args.local_review)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        print('综合报告收尾失败: ' + str(exc), file=sys.stderr)
        return 2
    return 0 if result.get('delivery_complete') else 2


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())
