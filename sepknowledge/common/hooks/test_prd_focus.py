import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from check_prd_focus import analyze, hook_input

RULE = '同一请求已经处理成功时直接返回首次结果，不重复扣减积分或库存。'

class FocusTests(unittest.TestCase):
    def test_duplicate_has_both_locations(self):
        out=analyze('## 3. 功能需求\n- '+RULE+'\n## 4. 输出\n- '+RULE)
        self.assertEqual(len(out),1)
        self.assertEqual([p['line'] for p in out[0]['locations']],[2,4])

    def test_source_markers_do_not_hide_duplicate(self):
        self.assertEqual(len(analyze(RULE+' [from:core]\n'+RULE+' [from:BRD]')),1)

    def test_negation_difference_not_a_duplicate(self):
        self.assertEqual(analyze(RULE+'\n'+RULE.replace('不重复','重复')),[])

    def test_value_difference_not_a_duplicate(self):
        a='自动查询结果未知时每隔10分钟重试一次，达到次数上限后告警并转人工处理。'
        self.assertEqual(analyze(a+'\n'+a.replace('10','30')),[])

    def test_ledger_and_code_are_not_business_repetition(self):
        self.assertEqual(analyze(RULE+'\n## 9. Claim Ledger\n'+RULE+'\n## 12. 引用依据\n'+RULE),[])
        self.assertEqual(analyze(RULE+'\n```text\n'+RULE+'\n```'),[])

    def test_scope_resumes_after_internal_appendix(self):
        self.assertEqual(len(analyze('## 溯源记录\n'+RULE+'\n## 3. 功能需求\n'+RULE+'\n'+RULE)),1)

    def test_short_phrases_not_reported(self):
        self.assertEqual(analyze('正常返回\n正常返回\n|---|---|\n|---|---|'),[])

    def test_write_reads_full_new_content(self):
        name='docs/prd/T/draft/v1.md'
        self.assertEqual(hook_input(json.dumps({'tool_name':'Write','tool_input':{'file_path':name,'content':RULE}})),(name,RULE))

    def test_edit_and_post_read_final_disk_not_delta(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'docs/prd/T/deliver/final.md';p.parent.mkdir(parents=True);p.write_text(RULE)
            for tool in ('Edit','MultiEdit','Write'):
                result=hook_input(json.dumps({'cwd':td,'hook_event_name':'PostToolUse','tool_name':tool,'tool_input':{'file_path':'docs/prd/T/deliver/final.md','content':'片段','new_string':'片段'}}))
                self.assertEqual(result[1],RULE)

    def test_reasoning_and_unrelated_files_skipped(self):
        for p in ('docs/prd/T/draft/v1.reasoning.md','knowledge/rules.md','docs/prd/T/extract/v1.md'):
            self.assertIsNone(hook_input(json.dumps({'tool_name':'Write','tool_input':{'file_path':p,'content':RULE}})))

    def test_findings_are_advisory_not_gate(self):
        script=Path(__file__).with_name('check_prd_focus.py')
        payload={'tool_name':'Write','tool_input':{'file_path':'docs/prd/T/deliver/final.md','content':RULE+'\n'+RULE}}
        r=subprocess.run([sys.executable,str(script),'--hook'],input=json.dumps(payload),capture_output=True,text=True)
        self.assertEqual(r.returncode,0);self.assertIn('重复候选',r.stderr)

    def test_post_hook_returns_nonblocking_model_context(self):
        script=Path(__file__).with_name('check_prd_focus.py')
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'docs/prd/T/deliver/final.md';p.parent.mkdir(parents=True);p.write_text(RULE+'\n'+RULE)
            payload={'hook_event_name':'PostToolUse','tool_name':'Edit','tool_input':{'file_path':str(p),'new_string':'片段'}}
            r=subprocess.run([sys.executable,str(script),'--hook'],input=json.dumps(payload),capture_output=True,text=True)
            self.assertEqual(r.returncode,0)
            output=json.loads(r.stdout)
            self.assertNotIn('decision',output)
            self.assertEqual(output['hookSpecificOutput']['hookEventName'],'PostToolUse')
            self.assertIn('重复候选',output['hookSpecificOutput']['additionalContext'])
            self.assertIn('L1',output['hookSpecificOutput']['additionalContext'])

    def test_clean_post_hook_stays_quiet(self):
        script=Path(__file__).with_name('check_prd_focus.py')
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'docs/prd/T/deliver/final.md';p.parent.mkdir(parents=True);p.write_text(RULE)
            payload={'hook_event_name':'PostToolUse','tool_name':'Write','tool_input':{'file_path':str(p)}}
            r=subprocess.run([sys.executable,str(script),'--hook'],input=json.dumps(payload),capture_output=True,text=True)
            self.assertEqual((r.returncode,r.stdout,r.stderr),(0,'',''))

    def test_unreadable_hook_does_not_block_other_gates(self):
        script=Path(__file__).with_name('check_prd_focus.py')
        r=subprocess.run([sys.executable,str(script),'--hook'],input='invalid',capture_output=True,text=True)
        self.assertEqual(r.returncode,0);self.assertIn('未执行',r.stderr)

if __name__=='__main__': unittest.main()
