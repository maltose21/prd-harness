#!/usr/bin/env python3
"""Replay the current scanner and dialogue checks against explicitly frozen sources."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from dialogue_check import (reconcile, collect_scan_rounds, summarize, validate,
                            DialogueCheckError)
from prd_process_analyzer.scanner import scan_file, summarize_scans
from prd_process_analyzer.usage import FIELDS


def load(path):
    value = json.loads(Path(path).read_text(encoding='utf-8-sig'))
    if not isinstance(value, dict):
        raise ValueError('%s 须为JSON对象' % path)
    return value


def verify_dialogue_anchors(rounds, current, scopes, root):
    """Tie each label to the observed user turn and the actual prior AI source."""
    by_round = {row['round']: row for row in current['round_topics']['rounds']}
    raw = {Path(row['source_path']): row for row in scopes}
    lines = {path: path.read_bytes().splitlines() for path in raw}
    bindings = {}
    for row in rounds:
        turn = by_round[row['round']]
        path = Path(turn['file']).resolve()

        def position(value):
            match = re.fullmatch(r'(.+\.jsonl):L?(\d+)', value)
            if not match:
                raise ValueError('逐轮证据须给原记录文件及行号: ' + value)
            name = match[1]
            candidates = [candidate for candidate in raw if Path(name).resolve() == candidate or candidate.name == name]
            if len(candidates) != 1:
                raise ValueError('逐轮证据不属于唯一已冻结会话: ' + name)
            source, number = candidates[0], int(match[2])
            if not raw[source]['from_line'] <= number <= raw[source]['until_line']:
                raise ValueError('逐轮证据超出冻结范围: ' + value)
            return source, number

        loc = position(row['evidence'])
        if loc != (path, turn['start_line']):
            raise ValueError('用户证据没有指向当前轮的原始发言: ' + row['evidence'])
        prior = row['classification']['prior_ai']
        if prior['stance'] not in ('settled', 'open_question'):
            continue
        artifact = prior.get('artifact')
        if artifact is not None:
            # A frozen draft can encode the prior stance when it was never
            # repeated in chat. The reviewer still owns temporal attribution.
            src = (Path(root) / artifact['path']).resolve()
            content = src.read_bytes()
            if hashlib.sha256(content).hexdigest() != artifact['sha256'] or not artifact.get('version_note'):
                raise ValueError('前置稿件版本未绑定或缺时序说明: ' + str(src))
            quote = artifact.get('quote')
            if not isinstance(quote, str) or not quote.strip() or quote not in content.decode('utf-8'):
                raise ValueError('前置稿件缺可定位原话: ' + str(src))
            bindings[str(src)] = artifact['sha256']
            continue
        source, number = position(prior['evidence'])
        msg = json.loads(lines[source][number - 1]).get('message', {})
        if source != path or number >= turn['start_line'] or msg.get('role') != 'assistant':
            raise ValueError('前置AI证据需在同一会话用户发言之前，并指向AI消息: ' + prior['evidence'])
    return bindings


def replay(scan_path, dialogue_path=None):
    scan_path = Path(scan_path).resolve()
    scan = load(scan_path)
    scopes = scan.get('files')
    if not isinstance(scopes, list) or not scopes:
        raise ValueError('扫描没有可重放的冻结来源')
    files, seen = [], set()
    for entry in scopes:
        if not isinstance(entry, dict):
            raise ValueError('扫描来源须为对象')
        path = (scan_path.parent / (entry.get('source_path') or entry.get('file') or '')).resolve()
        start, end = entry.get('from_line'), entry.get('until_line')
        if type(start) is not int or type(end) is not int or not 1 <= start <= end or not entry.get('range_sha256'):
            raise ValueError('每条来源须绑定精确主会话行范围与SHA256')
        if path in seen or any(path.samefile(old) for old in seen):
            raise ValueError('原会话文件重复纳入，会虚增互动或用量: ' + str(path))
        seen.add(path)
        actual = scan_file(str(path), from_line=start, until_line=end)
        if any(actual.get(key) != entry.get(key) for key in
               ('from_line', 'until_line', 'range_sha256', 'metadata_sha256')):
            raise ValueError('重放时冻结来源或截取范围不一致: ' + str(path))
        files.append(actual)
    actual = summarize_scans(files)['summary']
    expected = scan.get('summary') or {}
    for key in FIELDS + ('time_cost', 'message_time_availability', 'token_usage_availability', 'usage_deduplication'):
        if actual.get(key) != expected.get(key):
            raise ValueError('scan.json 与冻结会话重算不一致: ' + key)
    def round_projection(summary):
        return [(row.get('round'), row.get('start_line'), str(Path(row['file']).resolve()), row.get('human_opening'))
                for row in ((summary.get('round_topics') or {}).get('rounds') or [])]
    if round_projection(actual) != round_projection(expected):
        raise ValueError('扫描轮次与原会话重放不一致')
    result = {'status': 'recomputed_from_frozen_transcripts', 'source_count': len(files),
              'knowledge_actions_observed': any(
                  any(kind in ('business_knowledge', 'knowledge_method_or_index') for kind in e['resource_kinds'])
                  for f in files for e in f['retrieval_events']),
              'sidechain_calls_observed': any(e.get('kind') == 'Agent' for f in files for e in f['skill_events']),
              'dialogue': 'unavailable', 'limits': '校验采集后数据可复算，未证明会话范围已穷尽或语义分类正确'}
    if dialogue_path is None:
        return result
    dialogue_path = Path(dialogue_path).resolve()
    dialogue = load(dialogue_path)
    bindings = dialogue.get('input_bindings') or []
    bucket_files = [b for b in bindings if b.get('role') == 'buckets']
    if len(bucket_files) != 1:
        raise ValueError('对话摘要须有唯一原分桶绑定')
    buckets = load(dialogue_path.parent / bucket_files[0]['path'])
    rounds, excluded = validate(buckets, require_classification=True)
    reconcile(rounds, excluded, collect_scan_rounds({'summary': actual}))
    result['bindings'] = verify_dialogue_anchors(rounds, actual, files, dialogue_path.parent.parent)
    if (dialogue.get('rounds') != rounds or dialogue.get('excluded') != excluded
            or dialogue.get('counts') != summarize(rounds)):
        raise ValueError('对话摘要与逐轮分类重新校验不一致')
    result.update(dialogue='reconciled_with_replayed_rounds', included_rounds=len(rounds), excluded_rounds=len(excluded))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scan', type=Path)
    parser.add_argument('--dialogue', type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(replay(args.scan, args.dialogue), ensure_ascii=False))
    except (OSError, ValueError, KeyError, TypeError, DialogueCheckError) as exc:
        parser.exit(2, '原始采集重放失败: ' + str(exc) + '\n')


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    main()
