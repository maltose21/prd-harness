"""离线报告的排版与内容保真回归，不依赖浏览器或第三方库。"""
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

SCRIPT = Path(__file__).with_name('render_html.py')
spec = importlib.util.spec_from_file_location('local_report_renderer', SCRIPT)
renderer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(renderer)


class Document(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.links, self.rows, self.labels = [], [], [], []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'a':
            self.links.append(attrs.get('href', ''))
        if tag == 'tr' and 'metric' in attrs.get('class', '').split():
            self.rows.append(attrs['data-index'])


class TestEditorialRenderer(unittest.TestCase):
    def render(self, text):
        return renderer.render(text, '<style>/* offline */</style>')

    def test_evidence_relative_links_are_clickable_and_unsafe_schemes_are_text(self):
        out = self.render('# 证据\n\n[读取记录](<../证据 目录/read.jsonl>) '
                          '[危险](javascript:alert) [也不跳转](//untrusted.example/a)\n')
        doc = Document(out)
        self.assertIn('../证据 目录/read.jsonl', doc.links)
        self.assertFalse(any(link.startswith(('javascript:', '//')) for link in doc.links))

    def metric_md(self, values=None):
        values = values or ['2.5小时', '445万/11.3万', '6', '3', '0', '3', '0.0%', '38.0%']
        return ('# 标题\n\n## 一、提效事实\n\n| 指标 | 数值 | 怎么读 / 取数边界 |\n'
                '|---|---|---|\n' + '\n'.join('| %s | **%s** | 边界保留 |' % (k, v)
                                              for k, v in zip(renderer.METRICS, values)))

    def test_unindented_soft_wrap_single_paragraph(self):
        out = self.render('第一行\n第二行\n第三行\n')
        self.assertEqual(out.count('<p>'), 1)
        self.assertIn('第一行 第二行 第三行', out)

    def test_blank_line_is_paragraph_boundary(self):
        self.assertEqual(self.render('第一段\n\n第二段').count('<p>'), 2)

    def test_wrapped_table_is_single_complete_table(self):
        md = '| 指标A | 数值 | 边界 |\n|---|---|---|\n| 耗时 | 2.5 | 第一半；\n  第二半 |\n| 对话 | 6 | 完整 |'
        out = self.render(md)
        self.assertEqual(out.count('<table '), 1)
        self.assertIn('<td>第一半； 第二半</td>', out)

    def test_escaped_pipe_is_not_extra_column(self):
        self.assertEqual(renderer.split_cells('| grep人群包\\|P-1062 | 有码 |'), ['grep人群包|P-1062', '有码'])

    def test_pipe_inside_inline_code_not_extra_column(self):
        self.assertEqual(renderer.split_cells('| `甲|乙` | 结果 |'), ['`甲|乙`', '结果'])

    def test_empty_last_cell_preserved(self):
        self.assertEqual(renderer.split_cells('| a | |'), ['a', ''])

    def test_bad_table_columns_rejected(self):
        with self.assertRaisesRegex(ValueError, '表格'):
            self.render('| a | b |\n|---|---|\n| 1 | 2 | 3 |')

    def test_html_comments_not_in_body(self):
        out = self.render('内容\n\n<!--\nL625 内部证据 secret\n-->\n\n后文')
        self.assertNotIn('secret', out)
        self.assertIn('后文', out)

    def test_inline_comment_only_removed(self):
        out = self.render('前半<!--内注-->后半')
        self.assertIn('前半后半', out)

    def test_comment_literal_in_code_preserved(self):
        self.assertIn('&lt;!--示例--&gt;', self.render('```\n<!--示例-->\n```'))

    def test_unclosed_comment_rejected(self):
        with self.assertRaisesRegex(ValueError, '注释未闭合'):
            self.render('<!--缺闭合')

    def test_unclosed_fence_rejected(self):
        with self.assertRaisesRegex(ValueError, '围栏未闭合'):
            self.render('```\n内容')

    def test_horizontal_rule_not_literal_dashes(self):
        out = self.render('前文\n\n---\n\n后文')
        self.assertIn('<hr>', out)
        self.assertNotIn('<p>---</p>', out)

    def test_first_quote_after_h1_becomes_subtitle(self):
        out = self.render('# 标题\n\n> 需求副标\n\n## 一节\n\n正文')
        self.assertIn('<div class="sub">需求副标</div>', out)
        self.assertNotIn('<blockquote>需求副标', out)

    def test_summary_keeps_heading_and_valid_anchor(self):
        out = self.render('# 标题\n\n## 总评\n\n- 事实\n\n## 一、提效事实\n\n说明')
        doc = Document(out)
        self.assertIn('总评', doc.ids)
        self.assertIn('<div class="tldr">', out)
        self.assertIn('<h2 id="总评">总评</h2>', out)
        self.assertTrue(all(link[1:] in doc.ids for link in doc.links))

    def test_process_summary_card(self):
        out = self.render('## 一句话总结\n\n统计值2.5\n\n## 先讲人话\n\n术语')
        card = out.split('<div class="tldr">', 1)[1].split('</div>', 1)[0]
        self.assertIn('统计值2.5', card)
        self.assertNotIn('术语', card)

    def test_short_nav_not_changed_body_heading(self):
        title = '互动决策路径：我为什么问、该不该问、问完方案怎么变'
        out = self.render('## ' + title + '\n\n内容')
        self.assertIn('>互动决策</a>', out)
        self.assertIn('>' + title + '</h2>', out)

    def test_all_metrics_same_order_and_zero_retained(self):
        out = self.render(self.metric_md())
        self.assertEqual(Document(out).rows, ['%02d' % i for i in range(1, 9)])
        self.assertEqual(out.count('class="metric adoption"'), 2)
        self.assertIn('<b>0.0%</b>', out)
        self.assertIn('<b>38.0%</b>', out)
        self.assertEqual(out.count('class="metric-note"'), 8)

    def test_unavailable_rates_both_retained(self):
        out = self.render(self.metric_md(['不可得', '不可得', '0', '0', '0', '0', '不可算', '不可算']))
        self.assertEqual(out.count('<b>不可算</b>'), 2)
        self.assertEqual(len(Document(out).rows), 8)

    def test_wrong_metric_order_rejected(self):
        md = self.metric_md().replace('| 耗时 |', '| 暂换 |').replace('| token 消耗 |', '| 耗时 |')
        with self.assertRaisesRegex(ValueError, '固定八项'):
            self.render(md)

    def test_recommendation_paragraphs_are_separate_cards(self):
        out = self.render('## 四、优化建议\n\n第一根因：事实；原因；改法；验收。\n\n第二根因：完整内容。')
        self.assertEqual(out.count('<article class="recommendation">'), 2)
        self.assertIn('第一根因：事实；原因；改法；验收。', out)

    def test_recommendation_heading_and_list_share_card(self):
        out = self.render('## 下次怎么少走弯路\n\n**根因甲**\n- 事实：一\n- 怎么验：二\n\n**根因乙**\n- 事实：三')
        first = out.split('<article class="recommendation">', 1)[1].split('</article>', 1)[0]
        self.assertIn('根因甲', first)
        self.assertIn('怎么验：二', first)
        self.assertNotIn('根因乙', first)

    def test_formulas_preserved_at_end_after_last_section(self):
        out = self.render('## 二、提效参考\n\n**计分口径**（公式）：\n\n```\nS = P - Z\n```\n\n## 四、优化建议\n\n建议')
        self.assertGreater(out.index('公式全文'), out.index('四、优化建议</h2>'))
        self.assertIn('S = P - Z', out)

    def test_no_scripts_or_external_assets(self):
        out = self.render(self.metric_md())
        self.assertNotIn('<script', out)
        self.assertNotIn('<link ', out)
        self.assertNotIn('<img ', out)
        self.assertNotIn('https://', out)

    def test_cli_explicit_output_preserves_source(self):
        with tempfile.TemporaryDirectory(prefix='报告 带空格') as td:
            src, dest = Path(td)/'原文.md', Path(td)/'美化.html'
            src.write_text(self.metric_md(), encoding='utf-8')
            before = src.read_bytes()
            result = subprocess.run([sys.executable, str(SCRIPT), str(src), str(dest)], capture_output=True, text=True, cwd='/tmp')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(src.read_bytes(), before)
            self.assertIn('metrics-table', dest.read_text())

    def test_cli_invalid_input_does_not_overwrite_output(self):
        with tempfile.TemporaryDirectory() as td:
            src, dest = Path(td)/'坏.md', Path(td)/'既有.html'
            src.write_text('| a | b |\n|---|---|\n| 1 | 2 | 3 |')
            dest.write_text('原有文件')
            result = subprocess.run([sys.executable, str(SCRIPT), str(src), str(dest)], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(dest.read_text(), '原有文件')


if __name__ == '__main__':
    unittest.main()
