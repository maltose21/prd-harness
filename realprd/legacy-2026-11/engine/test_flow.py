"""
控制流 mock 冒烟测试 —— 零成本坐实 writer/gate 图的路由,不 spawn 任何真 agent。

关键:gate_node 调的是 _spawn_codex_or_fallback,writer_node 调的是 _spawn_claude。
两个都必须 mock,否则 gate 会真去跑 codex/claude(旧测试只 mock 了 _spawn_claude,
导致 gate 落到真实子进程失败 → except → blocked,误判成"控制流有 bug")。

四场景:
  1. 全 pass 一路到底 → 8 节点走完,can_advance,current_node=done
  2. design gate 先挂后过 → design 定向修复重跑一轮,最终推进
  3. design gate 连挂 3 轮 → 达上限熔断 blocked,不静默推进
  4. extract 有阻塞问题 → interrupt 暂停;PM 答题(第二轮 writer 无问题)后 resume 走完
"""
import re
import nodes
from state import PRDState
from graph_real import build_graph
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import Command

_WRITER_RE = re.compile(r"RealPRD 的 (\w+)_writer")
_GATE_RE = re.compile(r"RealPRD 的 (\w+)_gate")


def make_writer_mock(script=None):
    """script: phase -> [每次调用返回的 open_questions 列表]。缺省无问题。"""
    script = script or {}
    calls = {}

    def _mock(prompt, schema, timeout):
        phase = _WRITER_RE.search(prompt).group(1)
        i = calls.get(phase, 0)
        calls[phase] = i + 1
        seq = script.get(phase)
        oq = seq[min(i, len(seq) - 1)] if seq else []
        return {
            "artifact_path": f"docs/prd/TEST/{phase}/v{i + 1}.md",
            "version": i + 1,
            "summary": f"{phase} mock v{i + 1}",
            "open_questions": oq,
            "ready_for_gate": True,
        }

    return _mock


def make_gate_mock(script=None):
    """script: phase -> [每次 gate 调用是否 pass]。缺省全 pass。"""
    script = script or {}
    calls = {}

    def _mock(prompt, schema, timeout):
        phase = _GATE_RE.search(prompt).group(1)
        i = calls.get(phase, 0)
        calls[phase] = i + 1
        seq = script.get(phase, [True])
        passed = seq[min(i, len(seq) - 1)]
        rep = {
            "pass": passed,
            "level": "L1" if passed else "L0",
            "review_path": "",
            "goal_progress": "mock 推进说明",
            "evidence": "mock 证据",
            "findings": [] if passed else [
                {"id": f"F-{phase}-{i}", "severity": "严重", "title": "mock 结果缺口",
                 "suggestion": "补齐"}
            ],
            "open_questions": [],
            "framework_signals": [],
        }
        return rep, "mock-gate"

    return _mock


def _fresh_app():
    return build_graph(checkpointer=MemorySaver())


def _run(app, prd_id):
    cfg = {"configurable": {"thread_id": prd_id}, "recursion_limit": 50}
    return app.invoke(PRDState(prd_id=prd_id), cfg), cfg


def _trajectory(result):
    return [h.node if hasattr(h, "node") else h.get("node") for h in result.get("history", [])]


def _patch(monkey_writer, monkey_gate):
    nodes._spawn_claude = monkey_writer
    nodes._spawn_codex_or_fallback = monkey_gate


def test_all_pass_to_end():
    _patch(make_writer_mock(), make_gate_mock())
    app = _fresh_app()
    result, _ = _run(app, "TEST-S1")
    traj = _trajectory(result)
    assert result.get("next_action") == "can_advance", f"期望 can_advance,实际 {result.get('next_action')};轨迹 {traj}"
    assert result.get("current_node") == "done", f"期望 done,实际 {result.get('current_node')}"
    expected = ["extract_writer", "extract_gate", "design_writer", "design_gate",
                "draft_writer", "draft_gate", "deliver_writer", "deliver_gate"]
    assert traj == expected, f"轨迹不符:\n期望 {expected}\n实际 {traj}"
    print("✓ 场景1 全pass到底:8节点走完 →", " → ".join(traj))


def test_repair_then_pass():
    _patch(make_writer_mock(), make_gate_mock({"design": [False, True]}))
    app = _fresh_app()
    result, _ = _run(app, "TEST-S2")
    traj = _trajectory(result)
    assert result.get("next_action") == "can_advance", f"期望 can_advance,实际 {result.get('next_action')};轨迹 {traj}"
    assert traj.count("design_writer") == 2, f"design_writer 应跑2次(1次+1次修复),实际 {traj.count('design_writer')};轨迹 {traj}"
    assert traj.count("design_gate") == 2, f"design_gate 应跑2次,实际 {traj.count('design_gate')}"
    assert result["attempts"].get("design") == 2, f"attempts[design] 应为2,实际 {result['attempts'].get('design')}"
    assert "deliver_gate" in traj, "修复后应继续走到 deliver"
    print("✓ 场景2 挂后修复:design 重跑1轮后推进,attempts[design]=2")


def test_circuit_break():
    _patch(make_writer_mock(), make_gate_mock({"design": [False, False, False, False]}))
    app = _fresh_app()
    result, _ = _run(app, "TEST-S3")
    traj = _trajectory(result)
    assert result.get("next_action") == "blocked", f"期望 blocked,实际 {result.get('next_action')};轨迹 {traj}"
    assert result["attempts"].get("design") == 3, f"应达 MAX_ATTEMPTS=3,实际 {result['attempts'].get('design')}"
    assert "draft_writer" not in traj, "熔断后不该继续到 draft"
    print("✓ 场景3 三轮熔断:design 连挂3轮 → blocked,不静默推进")


def test_extract_interrupt_then_resume():
    q = [{"id": "Q1", "owner": "产品", "text": "档位取整方向?", "blocking": True}]
    # 第一轮 extract 抛阻塞问题,第二轮(PM答题后)无问题
    _patch(make_writer_mock({"extract": [q, []]}), make_gate_mock())
    app = _fresh_app()
    cfg = {"configurable": {"thread_id": "TEST-S4"}, "recursion_limit": 50}
    first = app.invoke(PRDState(prd_id="TEST-S4"), cfg)
    assert "__interrupt__" in first, f"extract 有阻塞问题应 interrupt,实际返回 {list(first.keys())}"
    intr = first["__interrupt__"]
    payload = intr[0].value if isinstance(intr, (list, tuple)) else intr
    assert any(item["id"] == "Q1" for item in payload.get("questions", [])), "interrupt 应带出 Q1"

    resumed = app.invoke(Command(resume=True), cfg)
    assert "__interrupt__" not in resumed, "PM 答题后 resume 不该再 interrupt"
    assert resumed.get("next_action") == "can_advance", f"resume 后应走完,实际 {resumed.get('next_action')}"
    assert resumed.get("current_node") == "done", "resume 后应到 done"
    print("✓ 场景4 interrupt/resume:extract 阻塞暂停 → PM答题 → resume 走完")


if __name__ == "__main__":
    test_all_pass_to_end()
    test_repair_then_pass()
    test_circuit_break()
    test_extract_interrupt_then_resume()
    print("\n✅ 控制流四场景全部通过 —— writer/gate 图路由/熔断/中断续跑均正确")
