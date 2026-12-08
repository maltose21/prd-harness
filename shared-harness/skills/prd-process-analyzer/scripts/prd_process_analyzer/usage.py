"""Count message-level usage snapshots once, retaining a reproducible ledger.

A stable message id identifies snapshots, not separate model invocations. Never
deduplicate unkeyed records by their token numbers or by similar message text.
"""
FIELDS = ('input_tokens_fresh', 'input_tokens_cache_read',
          'input_tokens_cache_creation', 'input_tokens_total',
          'output_tokens_total', 'thinking_tokens_total')


def observe_usage(message, result, line, add_usage):
    if message.get('model') == '<synthetic>':
        if message.get('usage') is not None:
            result['synthetic_usage_records'] = result.get('synthetic_usage_records', 0) + 1
        return True
    scratch = dict.fromkeys(FIELDS, 0)
    scratch['usage_turns'] = 0
    valid = add_usage(message, scratch, line)
    for key in ('invalid_usage_lines', 'partial_usage_lines', 'conversion_warnings'):
        result.setdefault(key, []).extend(scratch.get(key, []))
    if not valid:
        return False
    record = {key: scratch[key] for key in FIELDS}
    record.update(message_id=message.get('id'), model=message.get('model'),
                  line=line, file=result['file'])
    result.setdefault('_usage_observations', []).append(record)
    return True


def select_usage(records):
    selected, repeated, changes = {}, 0, []
    for ordinal, record in enumerate(records):
        ident = record.get('message_id')
        model = record.get('model')
        key = ('id', model if isinstance(model, str) else None, ident) if isinstance(ident, str) and ident else ('unkeyed', ordinal)
        if key in selected:
            repeated += 1
            previous = selected[key]
            if any(previous[field] != record[field] for field in FIELDS):
                changes.append({'message_id': ident, 'previous_file': previous['file'],
                                'previous_line': previous['line'], 'selected_file': record['file'],
                                'selected_line': record['line']})
        selected[key] = record
    selected = list(selected.values())
    return selected, {'policy': 'stable-message-id/latest-valid-snapshot/v1',
                      'observed_records': len(records), 'counted_messages': len(selected),
                      'duplicate_snapshots_excluded': repeated,
                      'unkeyed_records': sum(not isinstance(r.get('message_id'), str) or not r['message_id'] for r in records),
                      'changed_snapshots': changes}


def finish_usage(result):
    records, receipt = select_usage(result.pop('_usage_observations', []))
    result['usage_records'], result['usage_deduplication'] = records, receipt
    result['usage_turns'] = len(records)
    for field in FIELDS:
        result[field] = sum(record[field] for record in records)


def aggregate_usage(results):
    # Old callers may still pass summaries without the new ledger.
    if not all('usage_records' in result for result in results):
        return {}
    records, receipt = select_usage([r for result in results for r in result['usage_records']])
    receipt['within_file_duplicate_snapshots_excluded'] = sum(
        result['usage_deduplication']['duplicate_snapshots_excluded'] for result in results)
    receipt['across_file_duplicate_snapshots_excluded'] = receipt['duplicate_snapshots_excluded']
    receipt['duplicate_snapshots_excluded'] += receipt['within_file_duplicate_snapshots_excluded']
    receipt['observed_records'] += receipt['within_file_duplicate_snapshots_excluded']
    receipt['synthetic_usage_records_excluded'] = sum(
        result.get('synthetic_usage_records', 0) for result in results)
    return dict({field: sum(r[field] for r in records) for field in FIELDS},
                usage_deduplication=receipt)
