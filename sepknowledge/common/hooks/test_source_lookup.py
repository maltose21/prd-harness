import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from check_source_lookup import (analyze, check, check_body_coverage,
                                 record_for)

SCRIPT = Path(__file__).resolve().parent / 'check_source_lookup.py'

GOOD = '''# 口径来源与查找记录 — 测试需求

## 第 1 部分 · 查找记录（查了什么，查到没有）

| 要确定的口径 | 在哪查的 | 查到了吗 | 结果 |
|---|---|---|---|
| 组套校验粒度 | knowledge/core/card.md §3.2 | 查到 | 按子单判断 |
| 放行条件 | core + product-facts + BRD 全文 | 没查到 | 需求未定义 |

## 第 2 部分 · 比对记录（有先例的，和先例差在哪）

| 本次方案 | 对标的先例 | 一致还是不同 | 不同的理由 |
|---|---|---|---|
| 按子单判断取消 | docs/prd/PRD-2026-001 组套校验 | 一致 | 沿用 |

## 第 3 部分 · 没查到的怎么处理

| 没查到的口径 | 本期怎么定 | 谁来确认 | 阻塞排期吗 |
|---|---|---|---|
| 放行条件 | 按普通场景类推：全部子单取消 | BRD 作者 | 是 |
'''

TEMPLATE_ONLY = GOOD.replace(
    '| 组套校验粒度 | knowledge/core/card.md §3.2 | 查到 | 按子单判断 |',
    '| {例：组套校验粒度} | {例：core §X} | 查到 | {例：按子单} |').replace(
    '| 放行条件 | core + product-facts + BRD 全文 | 没查到 | 需求未定义 |', '')


def run(args, stdin='', cwd=None):
    return subprocess.run([sys.executable, str(SCRIPT)] + args, input=stdin,
                          capture_output=True, text=True, cwd=cwd)


def hook_payload(path):
    return json.dumps({'tool_input': {'file_path': path, 'content': '# PRD'}})


def seed_project(root):
    """建出 GOOD 清单里声称查过的那些来源，让「路径真实性」校验有东西可查。"""
    (root / 'knowledge' / 'core').mkdir(parents=True, exist_ok=True)
    (root / 'knowledge' / 'core' / 'card.md').write_text(
        '# 餐卡\n\n## 3.1 推荐\n推荐链路不查活动。\n\n## 3.2 组套校验\n'
        '组套取消按子单判断。\n', encoding='utf-8')
    (root / 'docs' / 'prd' / 'PRD-2026-001').mkdir(parents=True, exist_ok=True)


class AnalyzeTests(unittest.TestCase):
    def test_filled_record_passes(self):
        self.assertEqual(analyze(GOOD), [])

    def test_placeholder_rows_do_not_count_as_filled(self):
        problems = analyze(TEMPLATE_ONLY)
        self.assertTrue(any('第 1 部分没有任何已填写' in p for p in problems), problems)

    def test_empty_where_column_blocks(self):
        bad = GOOD.replace('| knowledge/core/card.md §3.2 |', '|  |')
        self.assertTrue(any('在哪查的' in p for p in analyze(bad)), analyze(bad))

    def test_missing_hit_verdict_blocks(self):
        bad = GOOD.replace('| 查到 | 按子单判断 |', '|  | 按子单判断 |')
        self.assertTrue(any('查到了吗' in p for p in analyze(bad)), analyze(bad))

    def test_hit_without_result_blocks(self):
        bad = GOOD.replace('| 查到 | 按子单判断 |', '| 查到 |  |')
        self.assertTrue(any('结果」为空' in p for p in analyze(bad)), analyze(bad))

    def test_miss_without_result_is_allowed(self):
        ok = GOOD.replace('| 没查到 | 需求未定义 |', '| 没查到 |  |')
        self.assertEqual(analyze(ok), [])

    def test_unhandled_miss_blocks(self):
        bad = GOOD.replace(
            '| 放行条件 | 按普通场景类推：全部子单取消 | BRD 作者 | 是 |', '')
        self.assertTrue(any('第 3 部分只有 0 行' in p for p in analyze(bad)), analyze(bad))

    def test_empty_comparison_section_blocks(self):
        bad = GOOD.replace(
            '| 按子单判断取消 | docs/prd/PRD-2026-001 组套校验 | 一致 | 沿用 |', '')
        self.assertTrue(any('第 2 部分为空' in p for p in analyze(bad)), analyze(bad))

    def test_missing_section_heading_blocks(self):
        bad = GOOD.replace('## 第 3 部分 · 没查到的怎么处理', '## 其他')
        self.assertTrue(any('缺少「第 3 部分」' in p for p in analyze(bad)), analyze(bad))

    def test_pending_owner_required(self):
        bad = GOOD.replace('| BRD 作者 | 是 |', '|  | 是 |')
        self.assertTrue(any('谁来确认' in p for p in analyze(bad)), analyze(bad))


class HookTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.prd = self.root / 'docs' / 'prd' / 'PRD-2026-999'
        (self.prd / 'draft').mkdir(parents=True)
        (self.prd / 'process').mkdir(parents=True)
        self.draft = self.prd / 'draft' / 'v1.md'
        self.record = self.prd / 'process' / 'source-lookup-record.md'
        seed_project(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def test_missing_record_blocks_new_draft(self):
        out = run(['--hook'], hook_payload(str(self.draft)))
        self.assertEqual(out.returncode, 2, out.stderr)
        self.assertIn('缺少《口径来源与查找记录》', out.stderr)

    def test_legacy_draft_without_record_warns_only(self):
        """门禁上线前就有的稿：缺清单不拦，只提示，否则历史 PRD 全不可编辑。"""
        self.draft.write_text('# 历史 PRD', encoding='utf-8')
        out = run(['--hook'], hook_payload(str(self.draft)))
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn('历史稿豁免', out.stderr)

    def test_legacy_draft_with_bad_record_still_blocks(self):
        """老稿也不放水：清单在但没填好照样拦。"""
        self.draft.write_text('# 历史 PRD', encoding='utf-8')
        self.record.write_text(TEMPLATE_ONLY, encoding='utf-8')
        self.assertEqual(run(['--hook'], hook_payload(str(self.draft))).returncode, 2)

    def test_filled_record_allows_draft_write(self):
        self.record.write_text(GOOD, encoding='utf-8')
        out = run(['--hook'], hook_payload(str(self.draft)))
        self.assertEqual(out.returncode, 0, out.stderr)

    def test_unfilled_record_blocks_draft_write(self):
        self.record.write_text(TEMPLATE_ONLY, encoding='utf-8')
        out = run(['--hook'], hook_payload(str(self.draft)))
        self.assertEqual(out.returncode, 2, out.stderr)
        self.assertIn('没真填', out.stderr)

    def test_deliver_final_also_gated(self):
        (self.prd / 'deliver').mkdir()
        final = self.prd / 'deliver' / 'final.md'
        out = run(['--hook'], hook_payload(str(final)))
        self.assertEqual(out.returncode, 2, out.stderr)

    def test_non_prd_path_is_out_of_scope(self):
        other = self.root / 'README.md'
        other.write_text('# readme', encoding='utf-8')
        self.assertEqual(run(['--hook'], hook_payload(str(other))).returncode, 0)

    def test_sidecar_is_out_of_scope(self):
        sidecar = self.prd / 'draft' / 'v1.reasoning.md'
        sidecar.write_text('# reasoning', encoding='utf-8')
        self.assertEqual(run(['--hook'], hook_payload(str(sidecar))).returncode, 0)

    def test_record_itself_is_out_of_scope(self):
        self.assertEqual(run(['--hook'], hook_payload(str(self.record))).returncode, 0)

    def test_direct_mode_reports_missing_record(self):
        out = run([str(self.draft)])
        self.assertEqual(out.returncode, 2)
        self.assertIn('source-lookup-record.md', out.stderr)

    def test_record_for_maps_draft_to_process(self):
        self.assertEqual(record_for(self.draft), self.record)

    def test_check_returns_zero_for_filled(self):
        self.record.write_text(GOOD, encoding='utf-8')
        self.assertEqual(check(self.record)[0], 0)

    def test_broken_payload_blocks(self):
        """fail-open 已修：非法 JSON 必须报错，不能静默放行。"""
        out = run(['--hook'], 'not json')
        self.assertEqual(out.returncode, 2, out.stderr)
        self.assertIn('解析失败', out.stderr)

    def test_empty_payload_blocks(self):
        """fail-open 已修：空 payload 必须报错，不能静默放行。"""
        out = run(['--hook'], '')
        self.assertEqual(out.returncode, 2, out.stderr)
        self.assertIn('解析失败', out.stderr)


class ReportTests(unittest.TestCase):
    """方案 v3 第五节验收三个数。"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / 'docs' / 'prd'
        done = self.root / 'PRD-A'
        (done / 'process').mkdir(parents=True)
        (done / 'draft').mkdir()
        (done / 'process' / 'source-lookup-record.md').write_text(
            GOOD.replace('docs/prd/PRD-2026-001 组套校验', 'docs/prd/PRD-B 组套校验'),
            encoding='utf-8')
        # 清单第 3 部分那条口径「放行条件」真的出现在正文待确认清单里
        (done / 'draft' / 'v1.md').write_text(
            '## 7. 待确认清单\n- 放行条件：按普通场景类推，待 BRD 作者确认\n', encoding='utf-8')
        (self.root / 'PRD-B' / 'draft').mkdir(parents=True)
        (Path(self.tmp.name) / 'knowledge' / 'core').mkdir(parents=True)
        (Path(self.tmp.name) / 'knowledge' / 'core' / 'card.md').write_text(
            '真实知识', encoding='utf-8')

    def tearDown(self):
        self.tmp.cleanup()

    def test_report_counts_records_and_exposure(self):
        out = run(['--report', str(self.root)])
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn('交了配套清单：1 / 2', out.stdout)
        self.assertIn('共 1 行，其中 1 行', out.stdout)
        self.assertIn('无清单', out.stdout)

    def test_report_counts_unexposed_pending_row(self):
        """第 3 部分有行但正文没抄过去 → 暴露数要降下来，这是验收第 2 条。"""
        (self.root / 'PRD-A' / 'draft' / 'v1.md').write_text('## 7. 待确认清单\n- 无\n',
                                                             encoding='utf-8')
        out = run(['--report', str(self.root)])
        self.assertIn('共 1 行，其中 0 行', out.stdout)

    def test_report_rejects_non_directory(self):
        self.assertEqual(run(['--report', str(self.root / 'nope')]).returncode, 2)


class ClaimedPathTests(unittest.TestCase):
    """编来源的情况：声称查了某个文件，但文件不存在。"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.prd = self.root / 'docs' / 'prd' / 'PRD-C'
        (self.prd / 'process').mkdir(parents=True)
        (self.prd / 'draft').mkdir()
        (self.root / 'knowledge' / 'core').mkdir(parents=True)
        (self.root / 'knowledge' / 'core' / 'card.md').write_text(
            '# 餐卡\n\n## 3.2 组套校验\n组套取消按子单判断。\n', encoding='utf-8')
        (self.root / 'docs' / 'prd' / 'PRD-2026-001').mkdir(parents=True)
        self.record = self.prd / 'process' / 'source-lookup-record.md'

    def tearDown(self):
        self.tmp.cleanup()

    def test_real_path_passes(self):
        self.record.write_text(GOOD, encoding='utf-8')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_fabricated_source_path_blocks(self):
        bad = GOOD.replace('knowledge/core/card.md §3.2',
                           'knowledge/core/根本不存在.md §9')
        self.record.write_text(bad, encoding='utf-8')
        code, msg = check(self.record)
        self.assertEqual(code, 2)
        self.assertIn('编出来的来源比没查更坏', msg)

    def test_fabricated_precedent_path_blocks(self):
        bad = GOOD.replace('docs/prd/PRD-2026-001 组套校验',
                           'docs/prd/PRD-9999-fake 组套校验')
        self.record.write_text(bad, encoding='utf-8')
        self.assertEqual(check(self.record)[0], 2)

    def test_non_file_source_not_required_to_exist(self):
        """「BRD 全文」「慧记逐字稿」这类非文件来源不该被当成路径误拦。"""
        ok = GOOD.replace('knowledge/core/card.md §3.2', 'BRD 全文 §2.4 + 慧记逐字稿')
        self.record.write_text(ok, encoding='utf-8')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_glob_path_accepted_when_matches(self):
        ok = GOOD.replace('knowledge/core/card.md §3.2', 'knowledge/core/*.md')
        self.record.write_text(ok, encoding='utf-8')
        self.assertEqual(check(self.record)[0], 0)

    def test_glob_path_blocks_when_no_match(self):
        bad = GOOD.replace('knowledge/core/card.md §3.2', 'knowledge/nowhere/*.md')
        self.record.write_text(bad, encoding='utf-8')
        self.assertEqual(check(self.record)[0], 2)

    def test_slash_in_chinese_phrase_not_treated_as_path(self):
        """「决策类/状态流转类」「jd-sep/fin-point-mall」不是路径，不能误拦。"""
        ok = GOOD.replace('knowledge/core/card.md §3.2',
                          'BRD 全文（决策类/状态流转类 都看了，jd-sep/fin-point-mall 两侧）')
        self.record.write_text(ok, encoding='utf-8')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_shorthand_path_tolerated(self):
        """少写前缀的简写（core/card.md 实为 knowledge/core/card.md）不误拦。"""
        ok = GOOD.replace('knowledge/core/card.md §3.2', 'core/card.md §3.2')
        self.record.write_text(ok, encoding='utf-8')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_chinese_filename_fabrication_still_blocks(self):
        """中文文件名也要能抓到，不能因为正则退化就放行。"""
        bad = GOOD.replace('knowledge/core/card.md §3.2', 'knowledge/core/根本不存在.md §9')
        self.record.write_text(bad, encoding='utf-8')
        self.assertEqual(check(self.record)[0], 2)


class ReadEvidenceTests(unittest.TestCase):
    """标了「查到」但账本里没有读取记录 = 没查就写查到了。"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.prd = self.root / 'docs' / 'prd' / 'PRD-E'
        (self.prd / 'process').mkdir(parents=True)
        seed_project(self.root)
        self.record = self.prd / 'process' / 'source-lookup-record.md'
        self.record.write_text(GOOD, encoding='utf-8')
        self.ledger = self.root / '.prd-runtime' / 'read-ledger.jsonl'
        self.ledger.parent.mkdir(parents=True)

    def tearDown(self):
        self.tmp.cleanup()

    def write_ledger(self, *paths):
        self.ledger.write_text(
            '\n'.join(json.dumps({'at': '2026-11-24T10:00:00', 'path': p})
                      for p in paths) + '\n', encoding='utf-8')

    def test_no_ledger_warns_but_passes(self):
        """账本不存在（hook 未生效）→ 不锁死，但必须把「这层没生效」说出来。"""
        code, msg = check(self.record)
        self.assertEqual(code, 0)
        self.assertIn('读取账本为空', msg)
        self.assertIn('未校验', msg)

    def test_claimed_hit_without_read_record_blocks(self):
        self.write_ledger('knowledge/domain/glossary.md')  # 读了别的，没读 card.md
        code, msg = check(self.record)
        self.assertEqual(code, 2)
        self.assertIn('自己蒙', msg)

    def test_claimed_hit_with_read_record_passes(self):
        self.write_ledger('knowledge/core/card.md', 'docs/prd/PRD-2026-001/deliver/final.md')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_absolute_path_in_ledger_still_matches(self):
        self.write_ledger(str(self.root / 'knowledge' / 'core' / 'card.md'))
        self.assertEqual(check(self.record)[0], 0)

    def test_miss_rows_need_no_read_record(self):
        """「没查到」的行不要求账本记录（它本来就是查不到）。"""
        only_miss = GOOD.replace(
            '| 组套校验粒度 | knowledge/core/card.md §3.2 | 查到 | 按子单判断 |', '')
        self.record.write_text(only_miss, encoding='utf-8')
        self.write_ledger('knowledge/domain/glossary.md')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_non_file_source_not_blocked_by_ledger(self):
        """BRD/慧记这类非文件来源，账本核不了，不该因此拦。"""
        verbal = GOOD.replace('knowledge/core/card.md §3.2', 'BRD 全文 §2.4')
        self.record.write_text(verbal, encoding='utf-8')
        self.write_ledger('knowledge/domain/glossary.md')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)


class RecordReadTests(unittest.TestCase):
    """账本记录脚本本身。"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.script = SCRIPT.parent / 'record_read.py'

    def tearDown(self):
        self.tmp.cleanup()

    def run_hook(self, payload):
        env = dict(os.environ, CLAUDE_PROJECT_DIR=str(self.root),
                   PYTHONDONTWRITEBYTECODE='1')
        return subprocess.run([sys.executable, str(self.script), '--hook'],
                              input=payload, capture_output=True, text=True, env=env)

    def test_records_read_path(self):
        target = self.root / 'knowledge' / 'core' / 'card.md'
        target.parent.mkdir(parents=True)
        target.write_text('x', encoding='utf-8')
        out = self.run_hook(json.dumps({'tool_input': {'file_path': str(target)}}))
        self.assertEqual(out.returncode, 0, out.stderr)
        ledger = (self.root / '.prd-runtime' / 'read-ledger.jsonl').read_text()
        self.assertIn('knowledge/core/card.md', ledger)

    def test_grep_path_recorded(self):
        out = self.run_hook(json.dumps({'tool_input': {'path': 'knowledge/',
                                                       'pattern': '组套'}}))
        self.assertEqual(out.returncode, 0)
        self.assertIn('knowledge/', (self.root / '.prd-runtime' / 'read-ledger.jsonl').read_text())

    def test_broken_payload_never_blocks(self):
        self.assertEqual(self.run_hook('not json').returncode, 0)

    def test_empty_payload_never_blocks(self):
        self.assertEqual(self.run_hook('').returncode, 0)


class ContentEvidenceTests(unittest.TestCase):
    """第 4 层：打开了文件但结论是编的。"""

    CORE = '''# 餐卡模块

## 3.1 即买即用推荐
推荐链路不查活动。

## 3.2 组套校验
组套取消按子单判断，单用户上限 200 元，赠金保留 1 位小数向上取整。

## 7 佐证
余额抵扣不查活动，阈值为大于 0.5 元。
'''

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.prd = self.root / 'docs' / 'prd' / 'PRD-F'
        (self.prd / 'process').mkdir(parents=True)
        (self.root / 'knowledge' / 'core').mkdir(parents=True)
        (self.root / 'knowledge' / 'core' / 'card.md').write_text(self.CORE, encoding='utf-8')
        (self.root / 'docs' / 'prd' / 'PRD-2026-001').mkdir(parents=True)
        self.record = self.prd / 'process' / 'source-lookup-record.md'
        # 账本齐备，把第 3 层排除掉，单独验第 4 层
        ledger = self.root / '.prd-runtime' / 'read-ledger.jsonl'
        ledger.parent.mkdir(parents=True)
        ledger.write_text(json.dumps({'at': 'x', 'path': 'knowledge/core/card.md'}) + '\n'
                          + json.dumps({'at': 'x', 'path': 'docs/prd/PRD-2026-001'}) + '\n',
                          encoding='utf-8')

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, where, result):
        self.record.write_text(
            GOOD.replace('| knowledge/core/card.md §3.2 | 查到 | 按子单判断 |',
                         '| %s | 查到 | %s |' % (where, result)), encoding='utf-8')

    def test_real_section_and_number_passes(self):
        self.write('knowledge/core/card.md §3.2', '单用户上限 200 元')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_fabricated_section_blocks(self):
        self.write('knowledge/core/card.md §9.9', '按子单判断')
        code, msg = check(self.record)
        self.assertEqual(code, 2)
        self.assertIn('找不到这一节', msg)

    def test_out_of_range_line_number_blocks(self):
        self.write('knowledge/core/card.md L900-950', '按子单判断')
        code, msg = check(self.record)
        self.assertEqual(code, 2)
        self.assertIn('行号是编的', msg)

    def test_number_not_in_cited_section_blocks(self):
        """数字在文件里别的节有，但不在声称的那一节 → 位置写错或结论是编的。"""
        self.write('knowledge/core/card.md §3.1', '阈值为大于 0.5 元')
        code, msg = check(self.record)
        self.assertEqual(code, 2)
        self.assertIn('找不到这些数', msg)

    def test_fabricated_number_blocks(self):
        self.write('knowledge/core/card.md §3.2', '单用户上限 999 元')
        code, msg = check(self.record)
        self.assertEqual(code, 2)
        self.assertIn('999', msg)

    def test_derived_number_exempt_by_marker(self):
        """标了 [推算] 的归纳结论不拦——但得自己标，不是默认放过。"""
        self.write('knowledge/core/card.md §3.2', '单用户上限折算后 999 元 [推算]')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_no_anchor_falls_back_to_whole_file(self):
        self.write('knowledge/core/card.md', '阈值为大于 0.5 元')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_date_and_rule_id_not_treated_as_number(self):
        """2026-11-24、LR-001、§3.2 这些不该被当成要对账的数字。"""
        self.write('knowledge/core/card.md §3.2',
                   '按子单判断（2026-11-24 确认，依据 LR-001、XM-9、core §3.2）')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_text_only_result_not_checked(self):
        self.write('knowledge/core/card.md §3.2', '组套取消按子单判断，不按整单')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_miss_row_content_not_checked(self):
        """「没查到」的行不做内容对账。"""
        self.record.write_text(
            GOOD.replace('| 放行条件 | core + product-facts + BRD 全文 | 没查到 | 需求未定义 |',
                         '| 放行条件 | knowledge/core/card.md §9.9 | 没查到 | 需求未定义 |'),
            encoding='utf-8')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_directory_level_source_section_found(self):
        """真实引用常只写到目录级（`core §3.2`）——该目录下有这节就放行。"""
        self.write('knowledge 的 core 目录 §3.2', '按子单判断')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_directory_level_source_section_missing_blocks(self):
        self.write('knowledge 的 core 目录 §99', '按子单判断')
        code, msg = check(self.record)
        self.assertEqual(code, 2)
        self.assertIn('写到具体文件', msg)

    def test_directory_level_skips_number_check(self):
        """目录级来源下 scope 是几十个文件，数字对账无意义，显式跳过而不是假装校验。"""
        self.write('knowledge 的 core 目录 §3.2', '上限 987654 元')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_top_level_knowledge_hint_recurses_into_subdirs(self):
        """真实样本里有只写 `knowledge §17.3` 的——必须递归子目录才能找到。"""
        self.write('BPRD 触点4 step2 + knowledge §3.2', '按子单判断')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_top_level_knowledge_hint_still_blocks_fake_section(self):
        self.write('BPRD 触点4 step2 + knowledge §99', '按子单判断')
        self.assertEqual(check(self.record)[0], 2)


class VerbatimTests(unittest.TestCase):
    """第 6 层：引号原话必须逐字可查；项目外来源没留原话要提示。"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.prd = self.root / 'docs' / 'prd' / 'PRD-H'
        (self.prd / 'process').mkdir(parents=True)
        seed_project(self.root)
        (self.root / 'knowledge' / 'core' / 'card.md').write_text(
            '# 餐卡\n\n## 3.2 组套校验\n组套取消按子单判断，单用户上限 200 元。\n',
            encoding='utf-8')
        ledger = self.root / '.prd-runtime' / 'read-ledger.jsonl'
        ledger.parent.mkdir(parents=True)
        ledger.write_text(json.dumps({'at': 'x', 'path': 'knowledge/core/card.md'}) + '\n'
                          + json.dumps({'at': 'x', 'path': 'docs/prd/PRD-2026-001'}) + '\n',
                          encoding='utf-8')
        self.record = self.prd / 'process' / 'source-lookup-record.md'

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, where, result):
        self.record.write_text(
            GOOD.replace('| knowledge/core/card.md §3.2 | 查到 | 按子单判断 |',
                         '| %s | 查到 | %s |' % (where, result)), encoding='utf-8')

    def test_real_quote_passes(self):
        self.write('knowledge/core/card.md §3.2', '原话「组套取消按子单判断」')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_rewritten_quote_blocks(self):
        """改写过的话不能当原话——这正是「打开了文件但结论是编的」那一类。"""
        self.write('knowledge/core/card.md §3.2', '原话「组套取消一律按整单判断」')
        code, msg = check(self.record)
        self.assertEqual(code, 2)
        self.assertIn('逐字找不到', msg)

    def test_quote_found_in_prd_process_material(self):
        """BRD 原话落盘在 process/ 下就能核。"""
        (self.prd / 'process' / 'original-input.md').write_text(
            'BRD §2.4：权益自然年内最多兑换 4 次，未使用到期自动退回。', encoding='utf-8')
        self.write('BRD 全文 §2.4', '原话「权益自然年内最多兑换 4 次」')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)

    def test_quote_not_in_any_material_blocks(self):
        self.write('BRD 全文 §2.4', '原话「权益自然年内最多兑换 9 次」')
        self.assertEqual(check(self.record)[0], 2)

    def test_outside_source_without_quote_warns(self):
        self.write('慧记逐字稿', '会上确认按子单判断')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)
        self.assertIn('没法复核', msg)
        self.assertIn('慧记', msg)

    def test_file_source_without_quote_is_silent(self):
        """引了项目内文件的行不强制原话（前几层已能核），不刷无用提示。"""
        self.write('knowledge/core/card.md §3.2', '按子单判断')
        code, msg = check(self.record)
        self.assertEqual(code, 0, msg)
        self.assertNotIn('没法复核', msg)

    def test_punctuation_and_space_differences_tolerated(self):
        self.write('knowledge/core/card.md §3.2', '原话「组套取消 按子单判断，」')
        self.assertEqual(check(self.record)[0], 0)


class BodyCoverageTests(unittest.TestCase):
    """第 5 层：正文里有口径、清单里没列（前四层管不到的维度）。"""

    def record_with(self, *items):
        rows = '\n'.join('| %s | knowledge/core/card.md §3.2 | 查到 | 见来源 |' % k
                         for k in items)
        return ('## 第 1 部分\n| 要确定的口径 | 在哪查的 | 查到了吗 | 结果 |\n|---|---|---|---|\n'
                + rows + '\n## 第 2 部分\n## 第 3 部分\n')

    def test_uncovered_threshold_reported(self):
        body = '## 3. 功能需求\n- 单用户每自然年兑换上限 4 次，超过不予放行。\n'
        note = check_body_coverage(self.record_with('组套校验粒度'), body)
        self.assertIn('找不到对应条目', note)
        self.assertIn('兑换上限', note)

    def test_covered_threshold_not_reported(self):
        body = '## 3. 功能需求\n- 单用户每自然年兑换上限 4 次，超过不予放行。\n'
        self.assertEqual(check_body_coverage(self.record_with('兑换上限次数'), body), '')

    def test_long_keyword_tail_still_matches(self):
        """keywords 必须在整段汉字上滑窗，否则长词尾部 bigram 丢失→系统性误报。"""
        body = '## 3. 功能需求\n- 赠金按比例计算后向上取整到元。\n'
        self.assertEqual(check_body_coverage(self.record_with('赠金比例与精度取整'), body), '')

    def test_example_lines_are_not_treated_as_rules(self):
        body = '## 3. 功能需求\n- 举例：用户购买 105 元商品，上浮比例 15%，赠金 1.05 元。\n'
        self.assertEqual(check_body_coverage(self.record_with('无关口径'), body), '')

    def test_unchanged_declaration_not_treated_as_rule(self):
        body = '## 3. 功能需求\n- 本次不改充值状态机的重试 3 次上限与超时阈值。\n'
        self.assertEqual(check_body_coverage(self.record_with('无关口径'), body), '')

    def test_dependency_table_row_not_treated_as_rule(self):
        body = '## 5. 依赖\n| 礼品卡系统 | 下游数据源 | 提供活动档位与有效期信息 |\n'
        self.assertEqual(check_body_coverage(self.record_with('无关口径'), body), '')

    def test_empty_body_is_silent(self):
        self.assertEqual(check_body_coverage(self.record_with('任意口径'), ''), '')

    def test_coverage_never_blocks(self):
        """第 5 层只给 WARN：模糊匹配不能硬拦，否则合法正文会被拦死。"""
        tmp = tempfile.TemporaryDirectory()
        root = Path(tmp.name)
        prd = root / 'docs' / 'prd' / 'PRD-G'
        (prd / 'process').mkdir(parents=True)
        seed_project(root)
        ledger = root / '.prd-runtime' / 'read-ledger.jsonl'
        ledger.parent.mkdir(parents=True)
        ledger.write_text(json.dumps({'at': 'x', 'path': 'knowledge/core/card.md'}) + '\n'
                          + json.dumps({'at': 'x', 'path': 'docs/prd/PRD-2026-001'}) + '\n',
                          encoding='utf-8')
        record = prd / 'process' / 'source-lookup-record.md'
        record.write_text(GOOD, encoding='utf-8')
        code, msg = check(record, '- 单用户上限 4 次，不予放行。\n')
        self.assertEqual(code, 0, msg)
        self.assertIn('WARN', msg)
        tmp.cleanup()


class DoctorTests(unittest.TestCase):
    """门禁自检：把「hook 到底有没有生效」变成可观测。"""

    PRE = {'matcher': 'Write|Edit|MultiEdit',
           'hooks': [{'type': 'command', 'command': 'hooks/validate-source-lookup.sh'}]}
    POST = {'matcher': 'Read|Grep|Glob',
            'hooks': [{'type': 'command', 'command': 'python3 hooks/record_read.py --hook'}]}

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / 'hooks').mkdir()
        for name in ('check_source_lookup.py', 'record_read.py'):
            (self.root / 'hooks' / name).write_text('# stub', encoding='utf-8')

    def tearDown(self):
        self.tmp.cleanup()

    def config(self, pre=True, post=True):
        hooks = {}
        if pre:
            hooks['PreToolUse'] = [self.PRE]
        if post:
            hooks['PostToolUse'] = [self.POST]
        (self.root / 'hooks' / 'hooks.json').write_text(
            json.dumps({'hooks': hooks}, ensure_ascii=False), encoding='utf-8')

    def ledger(self):
        path = self.root / '.prd-runtime' / 'read-ledger.jsonl'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({'at': '2026-11-24T10:00:00',
                                    'path': 'knowledge/core/card.md'}) + '\n',
                        encoding='utf-8')

    def run_doctor(self):
        return subprocess.run([sys.executable, str(SCRIPT), '--doctor', str(self.root)],
                              capture_output=True, text=True)

    def test_all_wired_passes(self):
        self.config()
        self.ledger()
        out = self.run_doctor()
        self.assertEqual(out.returncode, 0, out.stdout)
        self.assertIn('PreToolUse 清单门禁 已注册', out.stdout)
        self.assertIn('读取账本有 1 条记录', out.stdout)

    def test_missing_post_hook_reported(self):
        self.config(post=False)
        self.ledger()
        out = self.run_doctor()
        self.assertEqual(out.returncode, 2)
        self.assertIn('PostToolUse 读取账本 未注册', out.stdout)

    def test_missing_pre_hook_reported(self):
        self.config(pre=False)
        self.ledger()
        out = self.run_doctor()
        self.assertEqual(out.returncode, 2)
        self.assertIn('PreToolUse 清单门禁 未注册', out.stdout)

    def test_empty_ledger_means_post_hook_never_ran(self):
        self.config()
        out = self.run_doctor()
        self.assertEqual(out.returncode, 2)
        self.assertIn('从未跑过', out.stdout)

    def test_manual_verification_hint_always_printed(self):
        self.config()
        self.ledger()
        self.assertIn('手工验一次', self.run_doctor().stdout)


if __name__ == '__main__':
    unittest.main()
