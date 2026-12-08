"""Publish checked process results while the product evaluation is still pending.

This never turns a failed complete-evaluation gate into a passing evaluation.
The fallback is selected only when the product score file is absent; corrupt,
stale or contradictory existing scores still use the strict complete gate.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import sys

from artifact_io import capture_inputs, assert_unchanged, write_outputs
from check_eval_bundle import (analyzer_scripts, check_adoption, recompute_score, adoption_sources,
                               report_body, sha, check_score_binding, replay_collection, check_scope, module_at,
                               analysis_paths, replay_knowledge, freeze_verified_bindings, check_reader_sections,
                               check_output_paths)
from check_process_report import check_report
from evidence_guard import validate_evidence
from metric_validation import load_object, verify_bound_file
from knowledge_report import check_claims
from report_delivery import resolve_policy, deliver

MARKER = '<!-- prd-eval:partial-process-report -->'


def product_score_pending(root):
    root = Path(root)
    # Existing orphaned/malformed ledgers must not become an accidental bypass.
    return not any(os.path.lexists(root / suffix) for suffix in
                   ('changepoint-score/scored.json', 'scored.json'))


def finalize_partial(md, analyzer_dir, local_only=False, publisher=None, config=None,
                     forced=False, new_run=False, publish_only=False):
    md = Path(md).resolve()
    root, scripts = md.parent, analyzer_scripts(analyzer_dir)
    if md.name == 'process-report.md':
        raise ValueError('阶段性综合报告必须使用独立eval-report.md，不能覆盖过程来源')
    source = root / 'process-report.md'
    p_path, ps_path = root / 'process-judgements.json', root / 'process-scored.json'
    records = [source, p_path, ps_path]
    records += [root / '01-collect/scan.json', root / '02-clean/dialogue-summary.json']
    records += list((root / '03-analyze').glob('adoption-*.json'))
    records += [root / 'changepoint-score/changepoints.json', root / 'changepoints.json',
                root / 'changepoint-score/scored.json', root / 'scored.json']
    records += [scripts / name for name in ('verify_collection.py', 'process_score.py', 'render_html.py')]
    records += [scripts.parent / 'references/report-template.html']
    records += analysis_paths(root)
    expected = capture_inputs(records)
    expected.update(capture_inputs(adoption_sources(root)))
    metrics = check_report(root, strict_evidence=True)
    collection = replay_collection(root, scripts)
    knowledge = replay_knowledge(root, scripts, collection)
    freeze_verified_bindings(expected, collection, knowledge)
    p, ps = load_object(p_path), load_object(ps_path)
    prd_id = check_scope(root, p, None)
    evidence = validate_evidence(p, root, required=True)
    expected.update(capture_inputs(evidence['bindings']))
    check_score_binding(p_path, ps, '阶段性过程评分')
    recompute_score(scripts / 'process_score.py', p_path, ps, '阶段性过程评分')
    adoption = check_adoption(root, scripts)
    for binding in metrics['metrics'].get('source_bindings', []):
        verify_bound_file(root, binding, '阶段性指标源')
    text = source.read_text(encoding='utf-8')
    check_reader_sections(text)
    check_claims(text, knowledge.get('report_summary'))
    # Feedback is prepared/verified separately by the full branch. Do not carry
    # a stale managed section into this intentionally limited process snapshot.
    body = report_body(text)
    title_match = re.search(r'^# (.+)$', body, re.M)
    if not title_match:
        raise ValueError('过程报告缺标题，不能生成阶段性报告')
    title = title_match.group(1).replace('过程复盘', '生成质量评估')
    body = re.sub(r'^# .+\n', '', body, count=1, flags=re.M).lstrip()
    pending = ['从原始业务需求正推覆盖账', '产物正确性与演进评分', '两侧费用去重及完整合并',
               '完整知识回流与最终报告复核']
    header = ['# ' + title, '', MARKER, '', '## 评估状态：阶段性结果，评估未完成', '',
              '过程支已完成本地来源与指标核验；产物评分账尚未生成。先同步已核过程结果，避免子任务失败导致整份报告不可见。',
              '此报告不证明PRD业务覆盖完整或正确。过程扣分尚待与产物账复核去重，不是最终综合分。', '',
              '| 账目 | 状态 |', '|---|---|', '| 综合参考分 | 不可算（产物支未完成） |', '',
              '待完成：' + '；'.join(pending) + '。',
              '后续从当前目录继续评分；完整版本沿同一交付入口发布，并保留阶段性执行记录。', '',
              '以下保留过程报告的已核内容；知识回流和完整综合结论另待完整链路核验。', '', body]
    rendered = '\n'.join(header).rstrip() + '\n'
    protected = list(expected)
    protected += list(evidence['bindings']) + metrics['metrics'].get('verified_sources', [])
    record = root / '04-render/eval-check.json'
    html = md.with_suffix('.html')
    renderer = module_at(scripts / 'render_html.py', '_partial_renderer')
    page = renderer.render(rendered, renderer.extract_css(renderer.TEMPLATE))
    md_digest = hashlib.sha256(rendered.encode('utf-8')).hexdigest()
    html_digest = hashlib.sha256(page.encode('utf-8')).hexdigest()
    current_inputs = {str(Path(path).resolve()): sha(path) for path in protected if Path(path).is_file()}
    fixed_outputs = [record, md, html] + [root / '04-render' / name for name in (
        'feedback-check.json', 'report-delivery.json', 'joyspace-upload.json', 'joyspace-upload-error.json')]
    check_output_paths(root, fixed_outputs, protected)
    policy = resolve_policy(md, [Path(__file__).resolve().parent.parent, scripts.parent],
                            local_only, publisher, config, forced)
    if publish_only:
        previous = load_object(record)
        if (previous.get('status') != 'partial_ready' or previous.get('inputs_sha256') != current_inputs or
                previous.get('md_sha256') != md_digest or previous.get('html_sha256') != html_digest or
                sha(md) != md_digest or sha(html) != html_digest):
            raise ValueError('仅恢复发布要求本次仍是上次已核验的同一阶段性报告')
    else:
        outputs = [(md, rendered), (html, page),
                   (root / '04-render/feedback-check.json', json.dumps({
                       'status': 'local_finalized', 'schema': 'prd-process-analyzer/feedback-check/v2', 'mode': 'process',
                       'md_sha256': md_digest, 'html_sha256': html_digest}, ensure_ascii=False, indent=2) + '\n')]
        if md.is_file() and MARKER not in md.read_text(encoding='utf-8'):
            backup = root / '04-render' / ('eval-draft-' + sha(md)[:16] + '.md')
            if not backup.exists():
                outputs.insert(0, (backup, md.read_text(encoding='utf-8')))
        # Check all outputs together against all evidence paths. In particular,
        # the HTML might itself be a source for the process ledger.
        check_output_paths(root, [target for target, _ in outputs], protected)
        write_outputs(outputs, inputs=protected, expected_inputs=expected)
    assert_unchanged(expected)
    for binding in metrics['metrics'].get('source_bindings', []):
        verify_bound_file(root, binding, '阶段性发布前指标源')
    result = {'schema': 'prd-evaluation/finalize/v2', 'status': 'partial_ready', 'prd_id': prd_id,
              'evaluation_complete': False, 'pending': pending, 'publication_owner': 'prd-eval',
              'child_publish_invocations': 0, 'local_check': {'metrics': metrics, 'collection_replay': collection,
                                                              'knowledge_replay': knowledge, 'evidence': evidence,
                                                              'adoption': adoption},
              'publish_status': 'not_requested', 'delivery_complete': False,
              'markdown': str(md), 'html': str(html),
              'md_sha256': md_digest, 'html_sha256': html_digest, 'inputs_sha256': current_inputs,
              'limits': '阶段性过程核验，不是完整评估；未判产物正确性，不给综合分，不代表真实语义已自动证明'}
    def save():
        write_outputs([(record, json.dumps(result, ensure_ascii=False, indent=2) + '\n')],
                      inputs=protected + [md, html])

    save()
    outcome = deliver(md, scripts.parent, policy, 'prd-eval', new_run, expected_hashes=result)
    result.update(publish_status=outcome['publish_status'], delivery_complete=outcome['delivery_complete'], delivery=outcome)
    if outcome.get('publication'):
        result['publication'] = outcome['publication']
    save()
    return result
