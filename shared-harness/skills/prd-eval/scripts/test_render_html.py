#!/usr/bin/env python3
"""render_html.py 的回归测试。

跑法: python3 test_render_html.py
覆盖(每条都对应真实事故或 011 真实 md 形态):
  1. **加粗**成对转 <b>;跨折行(行A尾**、行B头**)不成对的 ** 兜底删除,不漏星号
  2. 列表项软折行合并成一个 <li>(不碎成多段)
  3. <li> 必包 <ul>(对方 2026-09-24 报告的真实事故:裸 <li>)
  4. 段落软折行合并成一个 <p>
  5. 缩进在列表项内的 ``` 代码块独立成 <pre>(011 计分口径块的真实形态)
  6. md 表格 → .scroll 包裹的 table;分隔行剔除
  7. 引用块 > 合并成单 blockquote 且 ** 跨行成对转换
  8. h2 进 nav.toc + 锚点
  9. 喂 html 进来 → 拒绝(防 html 转来转去)
 10. 代码块内 ** 不转义(保持原样)
 11. 总评节 → .tldr 卡片;计分口径公式折叠挪文末(首屏只见结论)
 12. 证据备查列表 → 折叠,summary 带条数
 13. 非计分口径代码块不折叠(流程简图照常 <pre>)
 14. 正文仅"提到"计分口径不误触公式折叠(对抗探针回归)
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name('render_html.py')
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'scripts'))
# render_html 与模板路径耦合(scripts/../references),直接 import 会以模块跑:
import importlib.util
spec = importlib.util.spec_from_file_location('render_html', SCRIPT)
render_html = importlib.util.module_from_spec(spec)
spec.loader.exec_module(render_html)


class RenderHtmlTest(unittest.TestCase):
    def render_md(self, md_text):
        css = '<style>/*test*/</style>'
        return render_html.render(md_text, css)

    def test_bold_pair_and_unpaired_cleanup(self):
        out = self.render_md('- **加粗**正常\n')
        self.assertIn('<b>加粗</b>', out)

    def test_cross_line_unpaired_bold_deleted(self):
        md = '段落A尾**开了没闭\n段落B头**闭的\n'
        out = self.render_md(md)
        self.assertNotIn('**', out)

    def test_list_item_soft_wrap_single_li(self):
        md = '- **分数**:7/100(毛分 23−噪声 16;\n  复核状态:AI初判)\n'
        out = self.render_md(md)
        self.assertEqual(out.count('<li>'), 1)
        self.assertIn('复核状态', out)

    def test_li_wrapped_in_ul(self):
        out = self.render_md('- 项目一\n- 项目二\n')
        self.assertIn('<ul>', out)
        self.assertGreaterEqual(out.count('<li>'), 2)

    def test_paragraph_soft_wrap_single_p(self):
        md = '这是段落第一行\n  这是同段的第二行\n'
        out = self.render_md(md)
        self.assertEqual(out.count('<p>'), 1)
        self.assertIn('第一行', out)
        self.assertIn('第二行', out)

    def test_indented_fence_inside_list_becomes_pre(self):
        md = ('- **计分口径**:\n'
              '  ```\n'
              '  S = Y - Z\n'
              '  **Y 不转义**\n'
              '  ```\n'
              '- **下一项**\n')
        out = self.render_md(md)
        self.assertIn('<pre>', out)
        # 代码块内 ** 保持字面原样(不转 <b> 也不删除)
        self.assertIn('**Y 不转义**', out)
        self.assertIn('<b>下一项</b>', out)

    def test_table_scroll_wrapped_and_separator_dropped(self):
        md = '| a | b |\n|---|---|\n| 1 | 2 |\n'
        out = self.render_md(md)
        self.assertIn('class="scroll"', out)
        self.assertNotIn('---', out.replace('scroll', ''))
        self.assertIn('<th>a</th>', out)

    def test_quote_joined_and_bold_across_lines(self):
        # md 里第一块引用作 header 副标;先放一个 h1 后的正文段隔开,再测引用
        md = '# 标题\n\n正文段落。\n\n> 引用第一行**跨行加粗\n> 到这里闭合**完了\n'
        out = self.render_md(md)
        self.assertEqual(out.count('<blockquote>'), 1)
        self.assertIn('<b>跨行加粗 到这里闭合</b>', out)

    def test_h2_toc_and_anchors(self):
        md = '# 标题\n\n## 总评\n\n## 一、改造点评分(产物对不对)\n'
        out = self.render_md(md)
        self.assertIn('nav class="toc"', out)
        self.assertIn('href="#总评"', out)
        self.assertIn('<h2 id="一、改造点评分产物对不对">', out)

    def test_html_input_rejected(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            p = Path(tmpdir) / 'fake.html'
            p.write_text('<!DOCTYPE html><html><body>x</body></html>')
            proc = subprocess.run(
                [sys.executable, str(SCRIPT), str(p)],
                capture_output=True, text=True)
            self.assertEqual(proc.returncode, 1)
            self.assertIn('md 源', proc.stderr)

    def test_full_011_shaped_md(self):
        """011 真实形态的组合:引用头+总分弹点+嵌公式+表格。"""
        md = (
            '# PRD-X 生成质量评估\n\n'
            '> 本报告由 prd-eval 总入口合成。**改造点分只代表产物对不对,\n'
            '> 不代表全流程无瑕疵**。\n\n'
            '## 总评\n\n'
            '- **AI 独立贡献分:7 / 100**(毛分 23−噪声 16;\n'
            '  复核状态:AI初判)\n'
            '- **计分口径**:\n'
            '  ```\n'
            '  S = Y - Z\n'
            '  ```\n\n'
            '## 一、改造点评分(产物对不对)\n\n'
            '| 项 | 值 |\n|---|---|\n| **毛分** | **23 / 100** |\n'
        )
        out = self.render_md(md)
        self.assertNotIn('**', out)
        self.assertIn('<b>改造点分只代表产物对不对, 不代表全流程无瑕疵</b>', out)
        self.assertIn('<pre>', out)
        self.assertIn('class="scroll"', out)

    def test_tldr_card_for_zongping(self):
        """总评节 → .tldr 卡片;公式折叠挪文末,不占首屏。"""
        md = (
            '# PRD-X 生成质量评估\n\n'
            '## 总评\n\n'
            '- **AI 独立贡献分:7 / 100**\n'
            '- **计分口径**:\n'
            '  ```\n'
            '  S = Y - Z\n'
            '  ```\n\n'
            '## 一、改造点评分(产物对不对)\n\n'
            '正文。\n'
        )
        out = self.render_md(md)
        # 总评弹点进 .tldr 卡片
        self.assertIn('<div class="tldr">', out)
        tldr = out[out.find('<div class="tldr">'):]
        tldr_card = tldr[:tldr.find('</div>') + 6]
        self.assertIn('独立贡献分', tldr_card)
        # 公式折叠不在卡片内、且在文末(最后一个 h2 之后)
        self.assertNotIn('公式全文', tldr_card)
        self.assertIn('公式全文(点击展开)', out)
        last_h2 = out.rfind('<h2')
        self.assertGreater(out.find('公式全文'), last_h2)
        # 公式 <pre> 在 <details> 里,默认收起
        self.assertLess(out.find('<details class="fold">'), out.find('公式全文'))

    def test_evidence_fold_with_count(self):
        """证据备查列表 → 折叠,summary 带条数。"""
        md = (
            '## 一、改造点评分(产物对不对)\n\n'
            '### 证据备查\n\n'
            '- CP1(big·对):证据一\n'
            '- CP2(rule·对):证据二\n'
            '- CP3(big·对):证据三\n'
        )
        out = self.render_md(md)
        self.assertIn('证据备查 · 3 条(点击展开)', out)
        self.assertIn('<details class="fold">', out)
        # 折叠里的 <ul> 照常完整
        self.assertIn('<li>CP3', out)

    def test_plain_code_not_folded(self):
        """非计分口径的代码块不折叠(如流程简图)。"""
        md = '## 二、生成过程\n\n```\n流程简图\n```\n'
        out = self.render_md(md)
        self.assertIn('<pre>', out)
        self.assertNotIn('details class="fold"', out)

    def test_mention_only_does_not_arm_marker(self):
        """正文里"提到"计分口径的列表(非弹点标记)不误折后续代码块。

        2026-09-24 对抗探针坐实的误折:总评后正文段落提"计分口径的影响",
        后面第二节的流程简图被误折成"公式全文"。修法:marker 只认同节内
        紧邻代码块,段落/表格/引用/换节都熄灭;同组列表不含该词也熄灭。
        """
        md = (
            '## 总评\n\n'
            '- **AI 独立贡献分:7 / 100**\n\n'
            '## 二、生成过程\n\n'
            '- 过程噪声口径里提到计分口径的影响,但没有公式块跟随\n\n'
            '### 生成流程重建\n\n'
            '```\n流程简图\n```\n'
        )
        out = self.render_md(md)
        self.assertNotIn('公式全文', out)
        self.assertIn('<pre>流程简图', out)



    def test_ledger_net_row_big_and_colored(self):
        """「账本」表最后一行净提效分:大号字+正绿负红(负分一眼可见)。"""
        md = (
            '## 一、是否提效(产物对不对,记账制账本)\n\n'
            '### 账本(先看这个)\n\n'
            '| 账目 | 分 | 为什么 |\n|---|---|---|\n'
            '| 做对赚 | 0 | 没有一次做对的大改造点 |\n'
            '| 净提效分 | **-70** | 0−50−15−5,净倒贴 |\n'
        )
        out = self.render_md(md)
        self.assertIn('class="net-big"', out)
        self.assertIn('color:var(--bad)', out)      # 负分红
        self.assertIn('<b>-70</b>', out)
        # 正分绿:再喂一个正账本
        md2 = (
            '### 账本(先看这个)\n\n'
            '| 账目 | 分 | 为什么 |\n|---|---|---|\n'
            '| 做对赚 | 43 | 3 个一次做对 |\n'
            '| 净提效分 | **7** | 43−20−16 |\n'
        )
        out2 = self.render_md(md2)
        self.assertIn('color:var(--good)', out2)

    def test_ledger_not_triggered_for_other_tables(self):
        """非「账本」小节的表不触发大号净分行(总分表等照旧)。"""
        md = (
            '### 总分表\n\n'
            '| 项 | 值 |\n|---|---|\n'
            '| 做对赚 | 0 |\n'
            '| 净提效分 | -70 |\n'
        )
        out = self.render_md(md)
        self.assertNotIn('class="net-big"', out)


    def test_para_marker_arms_formula_fold(self):
        # 普通段落照旧熄灭 marker(防回归到"提到就折叠")
        md = (
            '## 总评\n\n'
            '- **AI 独立贡献分:7 / 100**\n\n'
            '普通段落,没有计分口径字样。\n\n'
            '  ```\n'
            '  某代码\n'
            '  ```\n'
        )
        out = self.render_md(md)
        self.assertNotIn('公式全文', out)
        self.assertIn('某代码', out) and '<pre>' in out


if __name__ == '__main__':
    unittest.main()
