"""Forward requirement accounting; this checks declared links, not completeness by NLP."""
from pathlib import Path


class CoverageError(ValueError):
    pass


def _text(value, where):
    if not isinstance(value, str) or not value.strip():
        raise CoverageError(where + ' must be nonempty text')


def _refs(value, where, known, nonempty=True):
    if not isinstance(value, list) or (nonempty and not value):
        raise CoverageError(where + ' must be ' + ('a nonempty' if nonempty else 'a') + ' reference list')
    if any(not isinstance(ref, str) or ref not in known for ref in value):
        raise CoverageError(where + ' contains unknown evidence reference')
    if len(set(value)) != len(value):
        raise CoverageError(where + ' contains duplicate references')


def review_coverage(data, required=False):
    coverage = data.get('requirement_coverage')
    rows = [item for cp in data['changepoints'] for item in [cp] + cp.get('rules', [])]
    items = {item['id']: item for item in rows}
    if not coverage:
        if required:
            raise CoverageError('缺少原始需求正推requirement_coverage；不能从终版倒推后宣称零漏')
        warnings = ['完整性未核验：缺少原始需求正推覆盖账，missed=0不证明无遗漏。']
        if not any(item['status'] in ('missed', 'needs_human') for item in rows):
            warnings.append('零漏/零待核警告：疑似仅从终版提取，请从原始需求逐条正推复核。')
        return {'status': 'not_provided', 'scope': 'unknown', 'requirements': None,
                'unmapped_items': list(items), 'limits': 'No forward inventory; zero misses is unverified'}, warnings
    if not isinstance(coverage, dict) or coverage.get('schema') != 'prd-changepoint-scorer/coverage/v1':
        raise CoverageError('requirement_coverage schema must be prd-changepoint-scorer/coverage/v1')
    scope = coverage.get('scope', 'complete')
    if scope not in ('complete', 'partial'):
        raise CoverageError('requirement_coverage.scope must be complete or partial')
    evidence = {e.get('id') for e in data.get('evidence', []) if isinstance(e, dict)}
    _refs(coverage.get('inventory_evidence_refs'), 'coverage.inventory_evidence_refs', evidence)
    requirements = coverage.get('requirements')
    if not isinstance(requirements, list) or not requirements:
        raise CoverageError('requirement_coverage.requirements must be a nonempty forward inventory')
    if scope == 'partial':
        gaps = coverage.get('gaps')
        if not isinstance(gaps, list) or not gaps or any(not isinstance(g, str) or not g.strip() for g in gaps):
            raise CoverageError('partial requirement coverage needs concrete gaps')
    seen, mapped = set(), set()
    counts = {key: 0 for key in ('covered', 'missed', 'needs_human', 'not_applicable')}
    for i, req in enumerate(requirements):
        where = 'requirement_coverage.requirements[%d]' % i
        if not isinstance(req, dict):
            raise CoverageError(where + ' must be an object')
        for key in ('id', 'text', 'rationale'):
            _text(req.get(key), where + '.' + key)
        if req['id'] in seen:
            raise CoverageError(where + ' duplicate requirement id')
        seen.add(req['id'])
        state = req.get('state')
        if state not in counts:
            raise CoverageError(where + ' invalid state')
        counts[state] += 1
        _refs(req.get('source_evidence_refs'), where + '.source_evidence_refs', evidence)
        targets = req.get('changepoint_ids')
        if not isinstance(targets, list) or any(not isinstance(t, str) or t not in items for t in targets):
            raise CoverageError(where + ' unknown changepoint_ids')
        if len(set(targets)) != len(targets):
            raise CoverageError(where + ' duplicate changepoint_ids')
        if state != 'not_applicable' and not targets:
            raise CoverageError(where + ' must map to a real correct/wrong/missed/needs_human item')
        statuses = {items[target]['status'] for target in targets}
        if state == 'covered' and not statuses <= {'correct', 'wrong', 'redundant'}:
            raise CoverageError(where + ' covered cannot hide missed or needs_human items')
        if state in ('missed', 'needs_human') and state not in statuses:
            raise CoverageError(where + ' needs a matching ' + state + ' changepoint')
        if state == 'not_applicable' and targets:
            raise CoverageError(where + ' not_applicable must not claim a scored item')
        _refs(req.get('result_evidence_refs', []), where + '.result_evidence_refs', evidence,
              nonempty=state == 'covered')
        mapped.update(targets)
    unmapped = sorted(set(items) - mapped)
    if unmapped:
        raise CoverageError('改造点没有原始需求覆盖映射: ' + ', '.join(unmapped))
    if scope == 'partial' and not counts['needs_human']:
        raise CoverageError('partial coverage must account for gaps as needs_human, not claim zero unknowns')
    warnings = []
    if scope == 'partial':
        warnings.append('原始需求覆盖仅为partial；缺口已列待核，不能宣称完整或无遗漏。')
    return {'status': 'declared_coverage_consistent', 'scope': scope, 'requirements': len(requirements),
            'counts': counts, 'unmapped_items': [],
            'limits': 'Only source/target declarations checked; original inventory completeness and semantics require review'}, warnings


def check_evidence_roles(data, base):
    """Prevent a final excerpt from standing in for original scope or an earlier version."""
    sources = {row['id']: row for row in data['sources']}
    evidence = {row['id']: row for row in data['evidence']}
    coverage = data['requirement_coverage']

    def select(refs, allowed, label):
        keys = set()
        found = set()
        for ref in refs:
            row = evidence[ref]
            source = sources[row['source_id']]
            role = row.get('role', source.get('role'))
            if role in allowed:
                found.add(role)
            path = (Path(base) / source['path']).resolve()
            locator = row['locator']
            span = tuple(locator['lines']) if 'lines' in locator else None
            keys.add((path, span))
        if not found:
            raise CoverageError(label + '缺少明确的来源角色: ' + ', '.join(sorted(allowed)))
        return keys

    def overlapping(left, right):
        return any(a == b and (first is None or second is None or
                               max(first[0], second[0]) <= min(first[1], second[1]))
                   for a, first in left for b, second in right)

    original = select(coverage['inventory_evidence_refs'], {'requirements'}, '原需求全集')
    for row in coverage['requirements']:
        original |= select(row['source_evidence_refs'], {'requirements'}, '原要求 ' + row['id'])
    for row in coverage['requirements']:
        if row['state'] == 'covered':
            current = select(row['result_evidence_refs'], {'final'}, '终稿结果 ' + row['id'])
            if overlapping(original, current):
                raise CoverageError('同一原文定位不能同时证明原要求和终稿结果: ' + row['id'])
    for cp in data['changepoints']:
        for row in [cp] + cp.get('rules', []):
            evolution = row.get('evolution')
            if evolution not in ('once_right', 'fixed_later', 'incomplete_later'):
                continue
            before_roles = {'initial'} if evolution == 'once_right' else {'initial', 'intermediate'}
            before = select(row.get('before_evidence_refs', []), before_roles, '修订前 ' + row['id'])
            after = select(row.get('after_evidence_refs', []), {'final'}, '修订后 ' + row['id'])
            if overlapping(before, after):
                raise CoverageError('同一原文定位不能同时代表修订前与修订后: ' + row['id'])
