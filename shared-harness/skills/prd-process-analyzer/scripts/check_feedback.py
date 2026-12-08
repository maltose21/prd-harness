#!/usr/bin/env python3
"""Validate a local PRD feedback bundle. Read-only; no semantic/approval verdict."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


KINDS = {'transcript', 'artifact', 'knowledge', 'project_rule', 'summary', 'context_excerpt'}
ENCODINGS = {'utf-8', 'utf-8-sig', 'utf8', 'utf-16', 'utf-16-le', 'utf-16-be', 'gb18030', 'gbk'}
EVENTS = {'correction', 'clarification', 'decision', 'scope_change', 'preference', 'positive_pattern'}
CATEGORIES = {'business_knowledge', 'project_decision', 'writing_rule', 'workflow', 'retrieval', 'validation', 'evidence_capture'}
STATES = {'candidate', 'needs_evidence', 'conflict', 'duplicate', 'ready', 'applied', 'rejected', 'superseded'}


def strings(value):
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [s for v in value for s in strings(v)]
    if isinstance(value, dict):
        return [s for v in value.values() for s in strings(v)]
    return []


def pointer(value, path):
    if not isinstance(path, str) or (path and not path.startswith('/')):
        raise ValueError('JSON pointer must be empty or start with /')
    if not path:
        return value
    for token in path[1:].split('/'):
        if re.search(r'~(?![01])', token):
            raise ValueError('invalid JSON pointer escape')
        token = token.replace('~1', '/').replace('~0', '~')
        if isinstance(value, list):
            if not re.fullmatch(r'0|[1-9][0-9]*', token):
                raise ValueError('invalid array index')
            value = value[int(token)]
        elif isinstance(value, dict):
            value = value[token]
        else:
            raise ValueError('pointer crosses scalar')
    return value


def validate(data, base, require_destination=False):
    errors = []
    if not isinstance(data, dict):
        return ['root must be an object']

    def fail(where, message):
        errors.append('%s: %s' % (where, message))

    def text_fields(obj, fields, where):
        for key in fields:
            if not isinstance(obj.get(key), str) or not obj[key].strip():
                fail(where, '%s must be nonempty text' % key)

    def enum(obj, key, choices, where):
        if not isinstance(obj.get(key), str) or obj[key] not in choices:
            fail(where, '%s must be one of %s' % (key, ', '.join(sorted(choices))))

    def table(key):
        values = data.get(key)
        if not isinstance(values, list):
            fail(key, 'must be a list')
            return {}
        result = {}
        for i, obj in enumerate(values):
            where = '%s[%d]' % (key, i)
            if not isinstance(obj, dict):
                fail(where, 'must be an object')
                continue
            ident = obj.get('id')
            if not isinstance(ident, str) or not ident.strip():
                fail(where, 'id must be nonempty text')
            elif ident in result:
                fail(where, 'duplicate id %s' % ident)
            else:
                result[ident] = obj
        return result

    def refs(obj, key, ids, where, required=True):
        value = obj.get(key)
        if not isinstance(value, list) or (required and not value):
            fail(where, '%s must be %sa list' % (key, 'a nonempty ' if required else ''))
            return
        seen = set()
        for item in value:
            if not isinstance(item, str) or item not in ids:
                fail(where, '%s has unknown reference %r' % (key, item))
            elif item in seen:
                fail(where, '%s repeats %s' % (key, item))
            else:
                seen.add(item)

    def obj_field(obj, key, where):
        value = obj.get(key)
        if not isinstance(value, dict):
            fail(where, '%s must be an object' % key)
            return {}
        return value

    if data.get('schema_version') not in ('1.0', '1.1'):
        fail('schema_version', 'expected 1.0 or 1.1')
    scope = obj_field(data, 'scope', 'root')
    text_fields(scope, ['topic'], 'scope')
    enum(scope, 'coverage', {'full', 'partial', 'artifacts_only'}, 'scope')
    gaps = scope.get('gaps')
    if not isinstance(gaps, list) or any(not isinstance(v, str) or not v.strip() for v in gaps):
        fail('scope', 'gaps must be a list of nonempty strings')
    elif scope.get('coverage') != 'full' and not gaps:
        fail('scope', 'incomplete coverage needs explicit gaps')

    sources, evidence, events, actions = [table(k) for k in ('sources', 'evidence', 'events', 'actions')]
    source_text = {}
    for ident, source in sources.items():
        text_fields(source, ['path', 'sha256', 'scope'], ident)
        enum(source, 'kind', KINDS, ident)
        if not isinstance(source.get('path'), str) or not source['path'].strip():
            continue
        encoding = source.get('encoding', 'utf-8-sig')
        if not isinstance(encoding, str) or encoding.lower() not in ENCODINGS:
            fail(ident, 'unsupported or unknown source encoding; provide an observed text encoding or snapshot')
            continue
        try:
            raw = (base / source['path']).read_bytes()
            if hashlib.sha256(raw).hexdigest() != source.get('sha256'):
                fail(ident, 'source hash mismatch; recheck evidence after source changed')
            source_text[ident] = raw.decode(encoding)
        except (OSError, UnicodeError, ValueError) as exc:
            fail(ident, 'unreadable source: %s' % exc)

    for ident, entry in evidence.items():
        text_fields(entry, ['source_id', 'quote'], ident)
        source_id = entry.get('source_id')
        if not isinstance(source_id, str) or source_id not in sources:
            fail(ident, 'unknown source_id')
            continue
        locator = obj_field(entry, 'locator', ident)
        if set(locator) not in ({'lines'}, {'json_pointer'}):
            fail(ident, 'locator needs exactly lines or json_pointer')
            continue
        if source_id not in source_text:
            continue
        content = source_text[source_id]
        try:
            if 'lines' in locator:
                span = locator['lines']
                lines = content.splitlines()
                if (not isinstance(span, list) or len(span) != 2 or
                        any(type(v) is not int for v in span) or not 1 <= span[0] <= span[1] <= len(lines)):
                    raise ValueError('invalid original source line range')
                excerpt = '\n'.join(lines[span[0]-1:span[1]])
                pieces = [excerpt]
                for line in lines[span[0]-1:span[1]]:
                    try:
                        pieces.extend(strings(json.loads(line)))
                    except ValueError:
                        pass
            else:
                value = pointer(json.loads(content), locator['json_pointer'])
                pieces = strings(value) + [json.dumps(value, ensure_ascii=False, sort_keys=True)]
            quote = entry.get('quote')
            if isinstance(quote, str) and quote.strip() and not any(quote in p for p in pieces):
                fail(ident, 'quote not found at original locator')
        except (ValueError, TypeError, KeyError, IndexError) as exc:
            fail(ident, 'bad locator: %s' % exc)

    for ident, event in events.items():
        text_fields(event, ['before', 'signal', 'resolution', 'disposition'], ident)
        enum(event, 'kind', EVENTS, ident)
        enum(event, 'status', {'verified', 'unverified', 'unresolved'}, ident)
        refs(event, 'evidence_ids', evidence, ident)
        refs(event, 'result_evidence_ids', evidence, ident, event.get('status') == 'verified')
        cause = obj_field(event, 'root_cause', ident)
        text_fields(cause, ['label'], ident + '.root_cause')
        enum(cause, 'certainty', {'supported', 'hypothesis', 'unknown'}, ident + '.root_cause')
        refs(cause, 'evidence_ids', evidence, ident + '.root_cause', cause.get('certainty') != 'unknown')

    for ident, action in actions.items():
        text_fields(action, ['content', 'applies_when', 'exceptions', 'disposition_reason'], ident)
        enum(action, 'category', CATEGORIES, ident)
        enum(action, 'status', STATES, ident)
        refs(action, 'event_ids', events, ident)
        refs(action, 'evidence_ids', evidence, ident)
        target = obj_field(action, 'target', ident)
        text_fields(target, ['section', 'rationale'], ident + '.target')
        enum(target, 'mode', {'existing', 'new', 'unresolved'}, ident + '.target')
        if 'path' not in target or (target['path'] is not None and
                                   (not isinstance(target['path'], str) or not target['path'].strip())):
            fail(ident, 'target.path must be nonempty text or null')
        if target.get('mode') in ('existing', 'new') and not target.get('path'):
            fail(ident, 'resolved target requires path')
        if target.get('mode') == 'existing' and isinstance(target.get('path'), str):
            if not (base / target['path']).is_file():
                fail(ident, 'existing target file not found')
        comparison = obj_field(action, 'comparison', ident)
        enum(comparison, 'state', {'new', 'duplicate', 'conflict', 'resolved', 'not_checked'}, ident + '.comparison')
        text_fields(comparison, ['note'], ident + '.comparison')
        refs(comparison, 'evidence_ids', evidence, ident + '.comparison', comparison.get('state') in ('duplicate', 'conflict', 'resolved'))
        if comparison.get('state') == 'resolved':
            refs(comparison, 'resolution_evidence_ids', evidence, ident + '.comparison')
        state = action.get('status')
        if state in ('duplicate', 'conflict') and comparison.get('state') != state:
            fail(ident, 'status and comparison disagree')
        checks = action.get('checks')
        if not isinstance(checks, list) or not checks:
            fail(ident, 'checks must contain a reproducible given/expect case')
        else:
            for check in checks:
                if not isinstance(check, dict):
                    fail(ident, 'check must be an object')
                else:
                    text_fields(check, ['given', 'expect'], ident + '.checks')
        if state in ('ready', 'applied'):
            refs(action, 'authorization_evidence_ids', evidence, ident)
            refs(action, 'prerequisite_evidence_ids', evidence, ident)
            if not target.get('path') or target.get('mode') == 'unresolved':
                fail(ident, 'ready/applied needs resolved target')
            if comparison.get('state') not in ('new', 'resolved'):
                fail(ident, 'ready/applied requires completed comparison without unresolved conflict or duplicate')
        destination = action.get('destination_proof')
        executable_target = (state in ('candidate', 'ready', 'applied') and target.get('path') and
                             target.get('mode') != 'unresolved' and comparison.get('state') in ('new', 'resolved'))
        if destination is not None or (require_destination and executable_target):
            destination = obj_field(action, 'destination_proof', ident)
            where = ident + '.destination_proof'
            text_fields(destination, ['audience', 'consumer_entry', 'reason'], where)
            enum(destination, 'knowledge_kind', {'business_rule', 'methodology', 'project_decision'}, where)
            enum(destination, 'repository_kind', {'business_domain', 'methodology', 'mixed', 'project_decisions'}, where)
            enum(destination, 'storage_kind', {'local_file', 'remote_record'}, where)
            refs(destination, 'entry_evidence_ids', evidence, where)
            if action.get('category') in ('writing_rule', 'workflow', 'validation', 'evidence_capture'):
                if destination.get('knowledge_kind') != 'methodology' or destination.get('repository_kind') == 'business_domain':
                    fail(where, 'method/workflow knowledge cannot silently use a product/domain-only repository')
            if action.get('category') == 'business_knowledge' and destination.get('knowledge_kind') != 'business_rule':
                fail(where, 'business fact and methodology destination roles disagree')
            if action.get('category') == 'project_decision' and destination.get('knowledge_kind') != 'project_decision':
                fail(where, 'project decision destination role disagrees')
            metadata = obj_field(destination, 'metadata_selection', where)
            enum(metadata, 'mode', {'explicit', 'unassociated', 'not_applicable'}, where + '.metadata_selection')
            if metadata.get('mode') == 'explicit':
                if not isinstance(metadata.get('values'), dict) or not metadata['values']:
                    fail(where, 'explicit native metadata needs actual selected values, not the first/default node')
                refs(metadata, 'evidence_ids', evidence, where + '.metadata_selection')
            elif metadata.get('mode') == 'unassociated':
                if metadata.get('supported') is not True or metadata.get('values'):
                    fail(where, 'unassociated metadata needs observed native support and no guessed values')
                refs(metadata, 'evidence_ids', evidence, where + '.metadata_selection')
            elif metadata.get('mode') == 'not_applicable' and destination.get('storage_kind') != 'local_file':
                fail(where, 'remote native metadata cannot be silently declared not applicable')
        if state == 'applied':
            application = obj_field(action, 'application', ident)
            text_fields(application, ['note'], ident + '.application')
            for key in ('before_evidence_ids', 'after_evidence_ids', 'validation_evidence_ids'):
                refs(application, key, evidence, ident + '.application', key != 'before_evidence_ids' or target.get('mode') != 'new')
        if state == 'superseded':
            successor = action.get('superseded_by')
            if not isinstance(successor, str) or successor not in actions or successor == ident:
                fail(ident, 'superseded_by must point to another action in this bundle')
        if 'knowledge_routing' in action or (data.get('schema_version') == '1.1' and action.get('category') == 'business_knowledge'):
            route = obj_field(action, 'knowledge_routing', ident)
            where = ident + '.knowledge_routing'
            text_fields(route, ['subject', 'reason'], where)
            enum(route, 'decision', {'merge', 'reuse', 'new_card', 'ambiguous', 'no_match', 'not_searched'}, where)
            decision = route.get('decision')
            searches = route.get('searches')
            if not isinstance(searches, list) or (decision != 'not_searched' and not searches):
                fail(where, 'searches must record actual lookup except when not_searched')
            else:
                for search in searches:
                    if not isinstance(search, dict):
                        fail(where, 'search must be an object')
                        continue
                    text_fields(search, ['entry'], where + '.searches')
                    terms = search.get('terms')
                    if not isinstance(terms, list) or not terms or any(not isinstance(t, str) or not t.strip() for t in terms):
                        fail(where, 'search terms must be nonempty strings')
                    refs(search, 'evidence_ids', evidence, where + '.searches')
            candidates = route.get('candidates')
            selected = []
            if not isinstance(candidates, list):
                fail(where, 'candidates must be a list')
            else:
                for card in candidates:
                    if not isinstance(card, dict):
                        fail(where, 'candidate must be an object')
                        continue
                    text_fields(card, ['path', 'section', 'reason'], where + '.candidates')
                    enum(card, 'decision', {'selected', 'related', 'excluded'}, where + '.candidates')
                    refs(card, 'evidence_ids', evidence, where + '.candidates')
                    if card.get('decision') == 'selected':
                        selected.append(card)
                        has_body = False
                        for eid in card.get('evidence_ids', []) if isinstance(card.get('evidence_ids'), list) else []:
                            ev = evidence.get(eid, {}) if isinstance(eid, str) else {}
                            source = sources.get(ev.get('source_id'), {}) if isinstance(ev.get('source_id'), str) else {}
                            source_path = source.get('origin_path', source.get('path'))
                            if source.get('kind') == 'knowledge' and isinstance(source_path, str) and isinstance(card.get('path'), str):
                                has_body |= (base / source_path).resolve() == (base / card['path']).resolve()
                        if not has_body:
                            fail(where, 'selected candidate needs evidence from its knowledge body or origin_path snapshot')
            if decision in ('merge', 'reuse'):
                if len(selected) != 1:
                    fail(where, 'merge/reuse needs exactly one selected card')
                elif (not isinstance(target.get('path'), str) or not isinstance(selected[0].get('path'), str) or
                      (base / target['path']).resolve() != (base / selected[0]['path']).resolve() or
                      target.get('section') != selected[0].get('section')):
                    fail(where, 'selected card and target path/section disagree')
                if target.get('mode') != 'existing':
                    fail(where, 'merge/reuse needs an existing target')
            elif selected:
                fail(where, 'only merge/reuse may select a card')
            if decision == 'reuse' and (comparison.get('state') != 'duplicate' or state != 'duplicate'):
                fail(where, 'reuse must record duplicate without writing')
            if decision in ('ambiguous', 'no_match', 'not_searched'):
                if target.get('mode') != 'unresolved' or state in ('ready', 'applied'):
                    fail(where, 'unresolved knowledge routing cannot be ready/applied or have resolved target')
            if decision in ('merge', 'new_card'):
                proposal = obj_field(route, 'proposal', where)
                text_fields(proposal, ['after'], where + '.proposal')
                if not isinstance(proposal.get('before'), str) or (decision == 'merge' and not proposal['before'].strip()):
                    fail(where, 'proposal.before required; merge must preserve actual prior text')
            if decision == 'new_card':
                refs(route, 'creation_basis_evidence_ids', evidence, where)
                if target.get('mode') != 'new':
                    fail(where, 'new_card requires target.mode=new')
            consumer = obj_field(route, 'consumer', where)
            enum(consumer, 'status', {'passed', 'failed', 'not_run', 'unavailable'}, where + '.consumer')
            text_fields(consumer, ['note'], where + '.consumer')
            if 'entry' not in consumer or (consumer['entry'] is not None and
                    (not isinstance(consumer['entry'], str) or not consumer['entry'].strip())):
                fail(where, 'consumer.entry must be nonempty text or null')
            observed = consumer.get('status') in ('passed', 'failed')
            refs(consumer, 'evidence_ids', evidence, where + '.consumer', observed)
            if observed and not consumer.get('entry'):
                fail(where, 'observed consumer result needs actual entry')
            if state == 'applied' and consumer.get('status') == 'not_run':
                fail(where, 'applied business knowledge must disclose consumer result or unavailability')
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bundle', type=Path)
    parser.add_argument('--require-destination', action='store_true', help='新提议/应用前核读者、真实入口、库类型和显式原生元数据选择')
    args = parser.parse_args(argv)
    try:
        def reject_constant(value):
            raise ValueError('invalid JSON constant %s' % value)
        data = json.loads(args.bundle.read_text(encoding='utf-8-sig'), parse_constant=reject_constant)
        errors = validate(data, args.bundle.resolve().parent, require_destination=args.require_destination)
    except (OSError, ValueError, TypeError) as exc:
        errors = [str(exc)]
    if errors:
        for error in errors:
            print('ERROR: ' + error, file=sys.stderr)
        return 2
    print('PASS: structure and source references checked; semantic judgments and authorizations require review.')
    if data.get('schema_version') == '1.0' and any(a.get('category') == 'business_knowledge' for a in data['actions']):
        print('NOTE: legacy v1.0 business actions do not provide the v1.1 knowledge-routing guarantee.')
    return 0


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())
