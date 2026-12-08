"""Bounded, versioned component accounting. Weights are heuristics, not work hours."""
import math

POLICIES = ('normalized-v2', 'legacy-v1')
DEFAULT_NORMALIZED = {
    'root_fraction': 0.5,
    'earn': {'once_right': 1.0, 'incomplete_later': 0.8, 'fixed_later': 0.5, 'pm_added': 0.0},
    'repair': {'once_right': 0.0, 'incomplete_later': 0.02, 'fixed_later': 0.10, 'pm_added': 0.0},
    'defect': {'wrong': 1.0, 'missed': 1.0, 'redundant': 0.25},
}


def configuration(weights):
    given = weights.get('normalized', {})
    if not isinstance(given, dict):
        raise ValueError('weights.normalized must be an object')
    result = dict(DEFAULT_NORMALIZED, **given)
    for key in ('earn', 'repair', 'defect'):
        result[key] = dict(DEFAULT_NORMALIZED[key], **given.get(key, {}))
    values = [result['root_fraction']] + [value for key in ('earn', 'repair', 'defect') for value in result[key].values()]
    if any(isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value)
           or not 0 <= value <= 1 for value in values):
        raise ValueError('normalized weights must be finite ratios between 0 and 1')
    if not 0 < result['root_fraction'] < 1:
        raise ValueError('root_fraction must be strictly between 0 and 1')
    if result['repair']['incomplete_later'] >= result['repair']['fixed_later']:
        raise ValueError('incomplete_later repair rate must be below fixed_later')
    return result


def rounded(value):
    return int(value + .5) if value >= 0 else -int(-value + .5)


def normalized_score(data, weights, full_score):
    config = configuration(weights)
    components, buckets, unknown = [], {}, []
    per_big = full_score / len(data['changepoints'])
    for cp in data['changepoints']:
        rules = cp.get('rules', [])
        root_budget = per_big * config['root_fraction'] if rules else per_big
        budgets = [(cp, root_budget, False)] + [(rule, (per_big - root_budget) / len(rules), True) for rule in rules]
        for item, budget, child in budgets:
            status, evolution = item['status'], item.get('evolution')
            if status == 'needs_human' or status == 'correct' and (evolution not in config['earn'] or data['mode'] == 'final_only'):
                unknown.append(item['id'])
            earn = budget * config['earn'].get(evolution, 0) if status == 'correct' else 0.0
            nominal = budget * config['repair'].get(evolution, 0)
            if status == 'needs_human':
                nominal = 0.0
            group = item.get('repair_group') or cp['id']
            defect = budget * config['defect'].get(status, 0)
            if status == 'missed' and item.get('attribution') == 'input_gap':
                defect = 0.0
            component = {'id': item['id'], 'parent_id': cp['id'] if child else None,
                         'budget': budget, 'status': status, 'evolution': evolution,
                         'earn': earn, 'rescue_nominal': nominal, 'rescue_charged': 0.0,
                         'defect': defect, 'repair_group': group}
            components.append(component)
            if evolution in ('fixed_later', 'incomplete_later'):
                bucket = buckets.setdefault(group, {}).setdefault(cp['id'], {'root': 0., 'children': 0., 'members': []})
                bucket['children' if child else 'root'] += nominal
                bucket['members'].append(component)
    charges = []
    for group, root_groups in buckets.items():
        root_candidates = [(max(b['root'], b['children']), big, b) for big, b in root_groups.items()]
        amount, _, selected = max(root_candidates, key=lambda x: (x[0], x[1]))
        members = [member for b in root_groups.values() for member in b['members']]
        # One causal group receives one charge; keep all members for cross-ledger review.
        representative = selected['members'][0]
        representative['rescue_charged'] = amount
        charges.append({'repair_group': group, 'member_ids': [m['id'] for m in members],
                        'charged_id': representative['id'], 'amount': amount,
                        'rule': 'max across big groups; each big candidate=max(parent, sum(child shares))'})
    earn = sum(c['earn'] for c in components)
    rescue = sum(charge['amount'] for charge in charges)
    defect = sum(c['defect'] for c in components)
    warnings = []
    net = rounded(earn - rescue - defect)
    if unknown:
        net = None
        warnings.append('产物侧净分不可算：组件演进缺失/unknown、终版待核或final_only无独立初版：' + ', '.join(unknown))
    detail = {'earn': round(earn, 6), 'rescue': round(rescue, 6), 'defect': round(defect, 6),
              'net': net, 'components': components, 'repair_charges': charges,
              'unknown_evolution_ids': unknown, 'configuration': config,
              'limits': 'Versioned heuristic accounting; not measured time, cost, quality certification or comparable to legacy-v1'}
    return net, detail, warnings
