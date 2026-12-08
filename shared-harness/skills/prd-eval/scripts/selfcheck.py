#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""装机自检:三个技能并列放置，核脚本、单测与离线综合fixture。

用法:
  python3 selfcheck.py                 # 自动按本脚本位置找技能根目录
  python3 selfcheck.py <技能根目录>     # 三个 prd-* 技能并列放的目录

查四件事,坏则 exit 2 并说清差哪个:
  1. 三个技能目录齐不齐(采集器是可选能力，不作为安装准入);
  2. python3 版本够不够(>=3.8),标准库 json/re/argparse 能不能 import;
  3. 所需脚本能不能从无关的干净工作目录用绝对路径调起来;
  4. 自带测试及真正运行生产脚本的综合fixture全绿。

不联网、不读真实PRD或知识库；fixture只在临时目录生成合成资料和Fake发布记录。
"""

import os
import subprocess
import sys
import tempfile

SKILLS = {
    "prd-process-analyzer": ["init_process_workspace.py", "scan_transcript.py",
                             "capture_transcripts.py", "verify_collection.py", "knowledge_trace.py",
                             "dialogue_check.py", "adoption_rate.py",
                             "process_score.py", "rework_trace.py", "finalize_process.py", "check_feedback.py"],
    "prd-changepoint-scorer": ["score.py"],
    "prd-eval": ["check_process_report.py", "check_eval_bundle.py", "finalize_eval.py", "render_html.py"],
}
ROLE = {"prd-collector": "①采集:找齐初版/终版/transcript",
        "prd-process-analyzer": "②过程分析:八项客观指标+根因建议",
        "prd-changepoint-scorer": "③改造点评分:产物对不对",
        "prd-eval": "总入口:串②③出合并报告"}
REQUIRED = {
    'prd-eval': ['scripts/metric_validation.py', 'scripts/evidence_guard.py', 'scripts/artifact_io.py',
                 'scripts/runtime_io.py', 'scripts/test_eval_integration.py', 'scripts/test_metric_validation.py',
                 'references/evaluation-contract.md', 'references/merge-template.md',
                 'scripts/report_delivery.py', 'scripts/partial_eval.py'],
    'prd-process-analyzer': ['scripts/test_report_to_joyspace.py', 'scripts/report_to_joyspace.py',
                             'scripts/artifact_io.py', 'scripts/evidence_guard.py',
                             'references/report-template.html', 'scripts/report_delivery.py',
                             'scripts/test_report_delivery.py', 'references/report-delivery.md', 'reporting.example.json'],
    'prd-changepoint-scorer': ['scripts/scoring_policy.py', 'scripts/requirement_coverage.py',
                             'scripts/evidence_guard.py', 'scripts/artifact_io.py', 'scripts/weights.json'],
}


def fail(msg):
    print("❌ %s" % msg)
    return False


def find_root(argv):
    if argv:
        return os.path.abspath(argv[0])
    # 本脚本在 <根>/prd-eval/scripts/selfcheck.py
    return os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def check_layout(root):
    ok = True
    print("技能根目录: %s" % root)
    for name in SKILLS:
        d = os.path.join(root, name)
        if not any(os.path.isfile(os.path.join(d, entry)) for entry in ("SKILL.md", "MODULE.md")):
            ok = fail("缺技能 %s(%s)—— 综合包所需三项要齐全;"
                      "把整个目录拷到 %s/ 下" % (name, ROLE[name], root))
            continue
        missing = [s for s in SKILLS[name]
                   if not os.path.isfile(os.path.join(d, "scripts", s))]
        missing += [path for path in REQUIRED.get(name, []) if not os.path.isfile(os.path.join(d, path))]
        if missing:
            ok = fail("%s 缺脚本: %s —— 这份拷贝不完整,重新整目录拷一次"
                      % (name, ", ".join(missing)))
        else:
            print("   ✅ %-24s %s" % (name, ROLE[name]))
    return ok


def check_python():
    if sys.version_info < (3, 8):
        return fail("python3 版本 %d.%d 太老(需要 >= 3.8)"
                    % sys.version_info[:2])
    try:
        import argparse, json, re, unittest  # noqa: F401
    except ImportError as e:
        return fail("标准库缺失(%s)—— 这台机器的 python3 不完整" % e)
    print("   ✅ python3 %d.%d.%d + 标准库齐全" % sys.version_info[:3])
    return True


def check_callable(root):
    """从一个与技能无关的工作目录调每个脚本,确认不依赖 cwd、不依赖硬路径。"""
    ok = True
    scratch = tempfile.TemporaryDirectory(prefix='prd-eval-selfcheck-')
    cwd = scratch.name
    for name, scripts in SKILLS.items():
        for s in scripts:
            p = os.path.join(root, name, "scripts", s)
            if not os.path.isfile(p):
                continue
            r = subprocess.run([sys.executable, '-B', p, "--help"],
                               capture_output=True, text=True, cwd=cwd)
            blob = r.stdout + r.stderr
            if r.returncode != 0 or "Traceback" in blob or "ModuleNotFoundError" in blob:
                ok = fail("%s/%s 从别的目录调用就崩了:%s"
                          % (name, s, blob.strip().splitlines()[-1][:120]))
    if ok:
        print("   ✅ %d 个脚本在其他工作目录可调用帮助" % sum(map(len, SKILLS.values())))
    scratch.cleanup()
    return ok


def check_tests(root):
    ok = True
    total = 0
    for name in SKILLS:
        d = os.path.join(root, name, "scripts")
        if not os.path.isdir(d):
            continue
        r = subprocess.run([sys.executable, '-B', "-m", "unittest", "discover",
                            "-s", ".", "-p", "test_*.py"],
                           capture_output=True, text=True, cwd=d)
        blob = r.stdout + r.stderr
        ran = [l for l in blob.splitlines() if l.startswith("Ran ")]
        n = int(ran[0].split()[1]) if ran else 0
        total += n
        if r.returncode != 0 or n == 0:
            ok = fail("%s 自带测试没全绿(%d 项)—— 这份拷贝被改坏了或不完整,"
                      "重新拷一次;仍不绿就别用这份结果" % (name, n))
        else:
            print("   ✅ %-24s 自检 %d 项全绿" % (name, n))
    if ok:
        print("   合计 %d 项全绿" % total)
    return ok


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    root = find_root(argv)
    internal = all(os.path.isfile(os.path.join(root, name, 'MODULE.md')) for name in SKILLS)
    print("=== PRD复盘主技能 · 本包内部步骤自检 ===" if internal else "=== PRD 评估三件套 · 离线装机自检 ===")
    results = [check_layout(root), check_python(),
               check_callable(root), check_tests(root)]
    if all(results):
        print("\n✅ 本地脚本、依赖和离线合成验证通过。" +
              ("入口:主技能根SKILL.md；内部步骤无需独立注册。" if internal else "入口:读取prd-eval/SKILL.md。") +
              "此结果不证明真实宿主调度、业务语义判断、登录权限或远端发布已经通过。")
        return 0
    print("\n❌ 上面标 ❌ 的先修掉再用。装不全就跑,等于拿半套流水线出数——"
          "数字会缺项或静默降级,比不跑更误导。")
    return 2


if __name__ == "__main__":
    sys.exit(main())
