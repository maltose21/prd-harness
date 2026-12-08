from pathlib import Path
from html.parser import HTMLParser
import hashlib
import json
import re
import sys

root = Path(sys.argv[1])

class Inspect(HTMLParser):
    def __init__(self):
        super().__init__()
        self.body = False
        self.ignore = 0
        self.text = []
        self.remote = []
        self.details = []
        self.ids = []
        self.links = []
        self.tables = []
        self.table = None
        self.row = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'body':
            self.body = True
        if tag in ('script', 'style'):
            self.ignore += 1
        if tag == 'details':
            self.details.append(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'a' and attrs.get('href', '').startswith('#'):
            self.links.append(attrs['href'][1:])
        if tag in ('script', 'img', 'link', 'iframe'):
            if any(attrs.get(key, '').startswith(('http:', 'https:', '//')) for key in ['src', 'href']):
                self.remote.append(attrs)
        if tag == 'table':
            self.table = {'columns': int(attrs['data-columns']), 'rows': []}
            self.tables.append(self.table)
        if tag == 'tr' and self.table is not None:
            self.row = []
            self.table['rows'].append(self.row)
        if tag in ('th', 'td') and self.row is not None:
            self.row.append('')

    def handle_endtag(self, tag):
        if tag == 'body':
            self.body = False
        if tag in ('script', 'style'):
            self.ignore -= 1
        if tag == 'table':
            self.table = None
        if tag == 'tr':
            self.row = None

    def handle_data(self, text):
        if self.body and not self.ignore:
            self.text.append(text)
        if self.row:
            self.row[-1] += text


def normalize(text):
    return re.sub(r'\s+', '', text).replace('`', '')


def load(name):
    return json.loads((root / name).read_text())

cp = load('changepoint-score/scored.json')
ps = load('process-scored.json')
adoption = load('03-analyze/adoption-summary.json')
usage = load('02-clean/usage-dedup.json')
dialogue = load('02-clean/dialogue-summary.json')['counts']
merge = load('04-render/merge-check.json')
assert dialogue['对话总次数'] == dialogue['纠偏次数'] + dialogue['澄清次数'] + dialogue['其他对话次数'] == 3
assert adoption['schema'].endswith('/v2') and adoption['excluded_non_content_count'] == 3
assert abs(adoption['文本采纳率'] - 3 / 29) < 0.0001
assert abs(adoption['语义采纳率'] - 27 / 29) < 0.0001
assert usage['raw_usage_records'] == usage['unique_responses'] + usage['removed_duplicate_records'] == 173
assert usage['unique_responses'] == 84 and not usage['conflicting_response_groups']
assert usage['missing_response_ids'] == 0
assert sum(usage['totals'][key] for key in ['input_tokens_fresh', 'input_tokens_cache_read', 'input_tokens_cache_creation']) == 11733184
assert cp['independent_gross'] == -15 and ps['total_deduction'] == 61
assert merge['net_efficiency_reference'] == cp['independent_gross'] - ps['total_deduction'] == -76
assert not cp['all_human_reviewed'] and len(cp['rows']) == 13 and len(ps['mapped_items']) == 1
assert (root / '04-render/process-gate.txt').read_text().startswith('EXIT=0')

reports = {}
for name in ['process-report', 'eval-report']:
    md = (root / (name + '.md')).read_text()
    html = (root / (name + '.html')).read_text()
    assert max(map(len, md.splitlines())) <= 200
    parsed = Inspect()
    parsed.feed(html)
    text = ''.join(parsed.text)
    assert not parsed.remote and not set(parsed.links) - set(parsed.ids)
    assert '&lt;details&gt;' not in html and '**' not in html
    for table in parsed.tables:
        assert all(len(row) == table['columns'] for row in table['rows'])
    for value in ['1.69', '60,349', '74,014', '10,992,204', '680,631', '10.3%', '93.1%', '11,733,184', '38,377']:
        assert value in md and value in text, (name, value)
    assert '100 / 100' not in md and '100/100' not in md
    assert any(table['columns'] == 7 and len(table['rows']) == 39 for table in parsed.tables)
    if name == 'eval-report':
        assert len(parsed.details) == 2 and all('open' not in attrs for attrs in parsed.details)
        for row in cp['rows']:
            assert normalize(row['title']) in normalize(text), row['id'] + ' title'
            assert normalize(row['evidence']) in normalize(text), row['id'] + ' evidence'
        assert any(table['columns'] == 5 and len(table['rows']) == 14 for table in parsed.tables)
        assert html.index('公式全文(点击展开)') > html.rindex('四、优化建议')
        assert '@media print' in html and 'overflow-x:auto' in html
        assert '.fold::details-content{content-visibility:visible;height:auto}' in html
    reports[name] = {
        'max_line_characters': max(map(len, md.splitlines())),
        'table_shapes': [(table['columns'], len(table['rows'])) for table in parsed.tables],
        'details_count': len(parsed.details),
        'remote_dependencies': len(parsed.remote),
        'broken_anchor_links': list(set(parsed.links) - set(parsed.ids)),
        'markdown_sha256': hashlib.sha256(md.encode()).hexdigest(),
        'html_sha256': hashlib.sha256(html.encode()).hexdigest(),
    }

protected = []
for item in load('01-collect/protected-baseline.json'):
    path = Path(item['path'])
    unchanged = path.exists() == item['exists'] and hashlib.sha256(path.read_bytes()).hexdigest() == item['sha256']
    assert unchanged, str(path)
    protected.append({'path': str(path), 'unchanged': unchanged})

result = {
    'numeric_checks': 'PASS',
    'reports': reports,
    'protected_files': protected,
    'visual_evidence': 'screenshots/ and render-log.md; visual observation is separate from this script',
    'printing': 'CSS verified; physical pagination not verified',
    'business_review': 'AI initial evaluation only; not a substitute for independent PRD review',
}
(root / '04-render/static-verification.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(result, ensure_ascii=False, indent=2))
