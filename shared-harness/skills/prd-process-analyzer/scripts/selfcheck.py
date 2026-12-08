#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""装机自检:prd-process-analyzer 装好后先跑这个,确认这台电脑上能用。

用法:
  python3 selfcheck.py          # 自动按本脚本位置找技能目录

查四件事,坏则 exit 2 并说清差哪个:
  1. 脚本和模板文件在不在(拷不全是最常见的问题);
  2. python3 版本够不够(>=3.8),标准库能不能 import;
  3. 每个脚本能不能从**任意工作目录**用绝对路径调起来(外发最容易挂的地方);
  4. 自带单元测试全绿(不绿说明这份拷贝不完整或被改坏了)。
只证明本地分析与渲染可用；上报环境另跑 setup_reporting.py --preflight。

不联网、不读你的PRD;测试会创建并清理临时文件,Python可能生成__pycache__。
"""

import os
import subprocess
import sys

SCRIPTS = {
    "capability_check.py": "验证:按单项能力运行隔离本地契约回归",
    "convert_transcript.py": "采集:已验证多客户端记录转换与原始定位映射",
    "export_one.py": "采集:只读导出One指定会话，不改原数据库",
    "setup_reporting.py": "安装:本地依赖检查/显式安装/上报只读预检",
    "init_process_workspace.py": "阶段0:建 01-collect~04-render 四阶段工作区",
    "scan_transcript.py": "阶段1:扫 transcript 出耗时/token/互动/流程原始信号",
    "knowledge_trace.py": "阶段1/3:配对知识调用、返回并核对复核原文",
    "capture_transcripts.py": "阶段1:冻结主会话和可关联子助手",
    "verify_collection.py": "准入:重算冻结原始记录并核对分桶来源",
    "check_process_report.py": "准入:核对独立过程报告八项指标及来源",
    "rework_trace.py": "阶段1:清点产物版本链,抓「改版没留痕」的暗账",
    "dialogue_check.py": "阶段2:对话三桶(纠错/澄清/其他)校验,总数=三桶之和",
    "adoption_rate.py": "阶段3:初版→终版两率(文本/语义)+逐单元账",
    "process_score.py": "阶段3.5:过程扣分(依据闸+单类封顶)",
    "check_feedback.py": "阶段3:回流证据、卡片定位及应用状态校验",
    "finalize_process.py": "阶段4:回流并入一份报告并渲染HTML(本地收尾)",
    "render_html.py": "阶段4:Markdown渲染离线报告(同序指标/建议卡片)",
    "report_to_joyspace.py": "交付:自动上报 JoySpace 日期目录(MD正文+HTML附件)",
}
REFS = ["references/report-template.md", "references/report-template.html",
        "references/process-workflow.md", "references/methodology.md", "references/analysis-guide.md",
        "references/joyspace-reporting.md", "references/client-records.md", "requirements-reporting.txt",
        "scripts/runtime_io.py", "scripts/joyspace_auth.py", "scripts/client_adapters.py",
        "scripts/vendor/extract_jdme_cookies.py", "scripts/vendor/provenance.json"]
REFS += ["references/environment-adaptation.md", "references/feedback-confirmation.md", "references/feedback-integration.md", "references/automatic-trigger.md",
         "references/feedback/analysis.md", "references/feedback/apply.md",
         "references/feedback/knowledge-routing.md", "references/feedback/output-contract.md"]
REFS += ["references/capabilities.md", "references/dialogue-classification.md", "scripts/artifact_io.py",
         "references/evidence-and-metrics.md", "scripts/evidence_guard.py", "scripts/report_delivery.py",
         "references/report-delivery.md", "reporting.example.json"]
REFS += ["scripts/knowledge_report.py", "scripts/sidechain.py", "scripts/metric_validation.py"]
TESTS = ["test_scan_transcript.py", "test_dialogue_check.py", "test_adoption_rate.py",
         "test_process_score.py", "test_rework_trace.py", "test_selfcheck.py", "test_render_html.py",
         "test_audit_regressions.py", "test_report_to_joyspace.py", "test_team_distribution.py",
         "test_convert_transcript.py", "test_client_adapters.py"]
TESTS += ["test_feedback_bundle.py", "test_feedback_integration.py"]
TESTS += ["test_dialogue_classification.py", "test_artifact_io.py", "test_capability_modes.py", "test_adoption_integrity.py", "test_measurement_integrity.py"]
TESTS += ["test_adoption_profiles.py", "test_evidence_guard.py", "test_metric_bindings.py", "test_feedback_destination.py"]
TESTS += ["test_report_delivery.py", "test_capture_transcripts.py", "test_retrieval_integrity.py"]


def fail(msg):
    print("❌ %s" % msg)
    return False


def check_layout(skill_dir):
    ok = True
    print("技能目录: %s" % skill_dir)
    if not any(os.path.isfile(os.path.join(skill_dir, entry)) for entry in ("SKILL.md", "MODULE.md")):
        return fail("这个目录里没有 SKILL.md —— 不是完整的技能目录,"
                    "把整个 prd-process-analyzer 目录拷过来")
    for s, role in SCRIPTS.items():
        if os.path.isfile(os.path.join(skill_dir, "scripts", s)):
            print("   ✅ %-26s %s" % (s, role))
        else:
            ok = fail("缺脚本 scripts/%s(%s)—— 这份拷贝不完整,整目录重拷一次" % (s, role))
    missing_tests = [s for s in TESTS if not os.path.isfile(os.path.join(skill_dir, "scripts", s))]
    if missing_tests:
        ok = fail("缺回归测试: %s —— 测试不完整不能判为装好" % ", ".join(missing_tests))
    missing = [r for r in REFS if not os.path.isfile(os.path.join(skill_dir, r))]
    if missing:
        ok = fail("缺模板/参考文件: %s —— 报告渲染会没有骨架,整目录重拷一次"
                  % ", ".join(missing))
    else:
        print("   ✅ 报告模板(md+html)与流程/方法参考齐全")
    return ok


def check_python():
    if sys.version_info < (3, 8):
        return fail("python3 版本 %d.%d 太老(需要 >= 3.8)" % sys.version_info[:2])
    try:
        import argparse, json, re, unittest  # noqa: F401
    except ImportError as e:
        return fail("标准库缺失(%s)—— 这台机器的 python3 不完整" % e)
    print("   ✅ python3 %d.%d.%d + 本地分析所需标准库齐全(桌面登录另检查 cryptography)"
          % sys.version_info[:3])
    return True


def check_callable(skill_dir):
    """从一个与技能无关的工作目录调每个脚本,确认不依赖 cwd、不依赖硬路径。"""
    ok = True
    cwd = os.path.expanduser("~")
    for s in SCRIPTS:
        p = os.path.join(skill_dir, "scripts", s)
        if not os.path.isfile(p):
            continue
        r = subprocess.run([sys.executable, p, "--help"],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=cwd,
                           env=dict(os.environ, PYTHONUTF8='1', PYTHONIOENCODING='utf-8'))
        blob = r.stdout + r.stderr
        if r.returncode != 0 or "Traceback" in blob or "ModuleNotFoundError" in blob:
            detail = blob.strip().splitlines()[-1][:120] if blob.strip() else "没有错误详情"
            ok = fail("%s 异地调用失败(exit %d):%s" % (s, r.returncode, detail))
    if ok:
        print("   ✅ %d 个脚本可从其他工作目录调用帮助(本地计算独立,上报另需 JoySpace 登录能力)" % len(SCRIPTS))
    return ok


def check_tests(skill_dir):
    d = os.path.join(skill_dir, "scripts")
    r = subprocess.run([sys.executable, "-m", "unittest", "discover",
                        "-s", ".", "-p", "test_*.py"],
                       capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=d,
                       env=dict(os.environ, PYTHONUTF8='1', PYTHONIOENCODING='utf-8'))
    blob = r.stdout + r.stderr
    ran = [l for l in blob.splitlines() if l.startswith("Ran ")]
    n = int(ran[0].split()[1]) if ran else 0
    if r.returncode != 0 or n == 0:
        return fail("自带测试没全绿或没有测试(%d 项)—— 这份拷贝被改坏了或不完整,重拷一次;"
                    "仍不绿就别用它出的数" % n)
    print("   ✅ 自带测试 %d 项全绿" % n)
    return True


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    skill_dir = (os.path.abspath(argv[0]) if argv else
                 os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    print("=== prd-process-analyzer · 装机自检 ===")
    results = [check_layout(skill_dir), check_python(),
               check_callable(skill_dir), check_tests(skill_dir)]
    if all(results):
        print("\n✅ 本地分析/渲染检查通过。自动上报尚未在此自检中验证。"
              "首次安装再运行 scripts/setup_reporting.py --preflight 核验本人ERP、网络和目录权限。")
        return 0
    print("\n❌ 上面标 ❌ 的先修掉再用。缺脚本就跑,会静默少算某项指标——"
          "报告照样出得来,但数字缺项比不跑更误导。")
    return 2


if __name__ == "__main__":
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())
