#!/usr/bin/env python3
"""核对本次报告、官方渲染输出与保护清单；不修改报告或评分。"""
import hashlib
import importlib.util
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path


class ReportHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []
        self.tables = []
        self.row = None
        self.cell = None
        self.ids = []
        self.anchors = []
        self.resources = []
        self.articles = 0
        self.scripts = 0
        self.style_depth = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'a' and attrs.get('href', '').startswith('#'):
            self.anchors.append(attrs['href'][1:])
        if tag in ('script', 'img', 'iframe', 'link'):
            self.resources.append((tag, attrs.get('src', attrs.get('href', ''))))
        if tag == 'script':
            self.scripts += 1
        if tag == 'style':
            self.style_depth += 1
        if tag == 'article' and attrs.get('class') == 'recommendation':
            self.articles += 1
        if tag == 'table':
            self.tables.append([])
        elif tag == 'tr':
            self.row = []
        elif tag in ('th', 'td'):
            self.cell = []

    def handle_endtag(self, tag):
        if tag == 'style':
            self.style_depth -= 1
        if tag in ('th', 'td') and self.cell is not None:
            self.row.append(''.join(self.cell))
            self.cell = None
        if tag == 'tr' and self.row is not None:
            self.tables[-1].append(self.row)
            self.row = None

    def handle_data(self, data):
        if not self.style_depth:
            self.text.append(data)
        if self.cell is not None:
            self.cell.append(data)


def compact(text):
    return re.sub(r'\s+', '', text)


def main():
    run = Path(sys.argv[1]).resolve()
    renderer_path = Path(sys.argv[2]).resolve()
    spec = importlib.util.spec_from_file_location('official_renderer', renderer_path)
    renderer = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(renderer)
    md = (run / 'process-report.md').read_text(encoding='utf-8')
    html = (run / 'process-report.html').read_text(encoding='utf-8')
    parsed = ReportHTML()
    parsed.feed(html)
    blocks = renderer.parse_blocks(md.splitlines())
    checks = {}
    checks['no_template_placeholders'] = not re.search(r'INSERT_|\{\{|待填写', md)
    checks['no_script_or_remote_resources'] = parsed.scripts == 0 and not any(
        re.match(r'(?:https?:)?//', resource) for _, resource in parsed.resources)
    checks['no_remote_css'] = not re.search(r'@import|url\(\s*[\"\']?(?:https?:)?//', html)
    checks['no_bold_marker_leak'] = '**' not in ''.join(parsed.text)
    checks['toc_anchors_valid'] = bool(parsed.anchors) and all(a in parsed.ids for a in parsed.anchors)
    checks['ids_unique'] = len(parsed.ids) == len(set(parsed.ids))
    expected_tables = []
    visible = compact(' '.join(parsed.text))
    missing = []
    advice = False
    advice_lines = []
    for kind, value in blocks:
        pieces = []
        if kind == 'heading':
            pieces = [value[1]]
        elif kind in ('quote', 'list'):
            pieces = value
        elif kind in ('para', 'code'):
            pieces = [value] if kind == 'para' else ['\n'.join(value)]
        elif kind == 'table':
            rows = [renderer.split_cells(row) for row in value]
            rows = [row for row in rows if not all(re.fullmatch(r':?-{3,}:?', cell) for cell in row)]
            normalized_rows = []
            for row in rows:
                normalized_row = []
                for cell in row:
                    plain = ReportHTML()
                    plain.feed(renderer.inline_format(cell))
                    normalized_row.append(compact(' '.join(plain.text)))
                normalized_rows.append(normalized_row)
            expected_tables.append(normalized_rows)
        for piece in pieces:
            plain = ReportHTML()
            plain.feed(renderer.inline_format(piece))
            text = compact(' '.join(plain.text))
            if text and text not in visible:
                missing.append(piece[:160])
    actual_tables = [[[compact(cell) for cell in row] for row in table] for table in parsed.tables]
    checks['all_tables_and_cells_equal'] = expected_tables == actual_tables
    checks['all_non_table_content_preserved'] = not missing
    checks['five_recommendation_cards'] = parsed.articles == 5
    for line in md.splitlines():
        if line.startswith('## '):
            advice = '少走弯路' in line
        elif advice:
            advice_lines.append(line)
    checks['recommendation_lines_at_most_200_chars'] = all(len(line) <= 200 for line in advice_lines)
    scan = json.loads((run / '01-collect/scan.json').read_text())['summary']
    counts = json.loads((run / '02-clean/dialogue-summary.json').read_text())['counts']
    score = json.loads((run / 'process-scored.json').read_text())
    metrics = expected_tables[0]
    checks['eight_metrics_same_order'] = [row[0] for row in metrics[1:]] == [compact(x) for x in renderer.METRICS]
    checks['active_hours_match'] = str(scan['time_cost']['active_hours']) in metrics[1][1]
    checks['token_unavailable_explicit'] = scan['token_usage_availability'] == 'unavailable' and metrics[2][1] == '不可得'
    checks['dialogue_buckets_match'] = [row[1] for row in metrics[3:7]] == [str(counts[key]) for key in ('对话总次数', '纠偏次数', '澄清次数', '其他对话次数')]
    checks['both_adoption_rates_not_calculable'] = all(row[1] == '不可算' for row in metrics[7:9])
    checks['reference_deduction_matches'] = ('参考扣分：%g' % score['total_deduction']) in md
    fingerprints = json.loads((run / '01-collect/preexisting-file-fingerprints.json').read_text())
    prd = run.parent.parent
    changed = [name for name, digest in fingerprints.items() if not (prd / name).is_file() or hashlib.sha256((prd / name).read_bytes()).hexdigest() != digest]
    checks['preexisting_files_unchanged'] = not changed
    checks['no_official_final_created'] = not (prd / 'deliver/final.md').exists()
    checks['original_full_run_still_blocked'] = json.loads((prd / 'process/full-run/status.json').read_text())['status'] == 'blocked'
    links = re.findall(r'\[[^\]\n]+\]\(([^)\n]+)\)', md)
    # 结果文件由本次成功运行写出；最终交付前另确认包括它在内的全部链接。
    unresolved = [link for link in links if link != '04-render/check-results.json' and not re.match(r'(?:[a-z]+:|#)', link) and not (run / link.split('#')[0]).exists()]
    checks['markdown_source_links_exist'] = not unresolved
    authorization = json.loads((run / '04-render/upload-authorization.json').read_text())
    checks['publication_authorization_recorded'] = authorization.get('publication_authorized') is True and authorization.get('folder_id') == '7WqARMTwC6dS2OjiaGiI'
    upload_path = run / '04-render/joyspace-upload.json'
    upload = json.loads(upload_path.read_text()) if upload_path.exists() else {}
    result = {
        'all_static_checks_passed': all(checks.values()), 'checks': checks,
        'missing_content': missing, 'changed_preexisting_files': changed,
        'unresolved_markdown_links': unresolved,
        'table_rows': [len(table) - 1 for table in expected_tables],
        'table_columns': [len(table[0]) for table in expected_tables],
        'recommendation_cards': parsed.articles, 'protected_file_count': len(fingerprints),
        'markdown_bytes': len(md.encode()), 'html_bytes': len(html.encode()),
        'visual_checks_performed': False,
        'publication_performed': upload.get('status') == 'success' and upload.get('phase') == 'verified',
        'html_evidence_links': '官方渲染器保留Markdown链接文本，目录锚点可点；未手工替换HTML',
        'markdown_sha256': hashlib.sha256(md.encode()).hexdigest(),
        'html_sha256': hashlib.sha256(html.encode()).hexdigest(),
    }
    (run / '04-render/check-results.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result['all_static_checks_passed'] else 1


if __name__ == '__main__':
    sys.exit(main())
