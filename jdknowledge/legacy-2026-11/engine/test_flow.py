"""
jdknowledge LangGraph 控制流 mock 冒烟。

本文件必须零真实 spawn：writer 和 gate 的所有外部调用点都在测试里 patch。
覆盖八条路：全通过、失败后修复、三轮熔断、阻塞问题 interrupt/resume、规则拦截、severity 路由、gate fallback、阶段策略。
"""

from __future__ import annotations

import os
import re
import tempfile
from pathlib import Path

import nodes
from graph_real import build_graph
from langgraph.checkpoint.memory import MemorySaver
from langgraph.checkpoint.serde.jsonplus import JsonPlusSerializer
from langgraph.types import Command
from state import Artifact, PRDState


_WRITER_RE = re.compile(r"jdknowledge 的 ([a-z_]+)_writer")
_GATE_RE = re.compile(r"jdknowledge 的 ([a-z_]+)_gate")
_ARTIFACT_ROOT = Path(tempfile.mkdtemp(prefix="jdk-engine-test-flow-"))
_REAL_GATE_RESULT_PATH = nodes._gate_result_path
_REAL_SPAWN_CODEX_OR_FALLBACK = nodes._spawn_codex_or_fallback
_REAL_SPAWN_CLAUDE_GATE = nodes._spawn_claude_gate
_REAL_SHUTIL_WHICH = nodes.shutil.which
_MISSING = object()
nodes._gate_result_path = lambda state, phase: _ARTIFACT_ROOT / "gate-cache" / state.prd_id / phase / nodes.GATE_RESULT_FILENAME

PHASES = [
    "input_intake",
    "routing",
    "outline",
    "draft",
    "review",
    "compress",
    "feedback",
]


def make_writer_mock(script=None):
    """script: phase -> [每次 writer 返回的 open_questions 列表]。"""
    script = script or {}
    calls = {}

    def _mock(prompt, schema, timeout, requested=None):
        phase = _WRITER_RE.search(prompt).group(1)
        call_index = calls.get(phase, 0)
        calls[phase] = call_index + 1
        sequence = script.get(phase)
        open_questions = sequence[min(call_index, len(sequence) - 1)] if sequence else []
        artifact_path = _write_clean_artifact(phase, call_index + 1)
        return {
            "artifact_path": artifact_path,
            "version": call_index + 1,
            "summary": f"{phase} mock v{call_index + 1}",
            "open_questions": open_questions,
            "ready_for_gate": True,
        }

    return _mock


def _write_clean_artifact(phase, version):
    path = _ARTIFACT_ROOT / phase / f"v{version}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "\n".join(
            [
                f"# {phase} mock",
                "本期目标：新增购物返豆黑名单配置，影响运营配置和订单返豆判断。[源码事实] 来源：applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md",
                "关键规则：黑名单命中后预返和实返都不发放，订单维度仍保留可追溯记录。[源码事实] 来源：product-prd-framework/03_domain_packs/shoppingbeans/05_decision_trees.md",
                "异常处理：重复配置、取消配置、失败重试和对账口径需在评审前明确。[需确认] 来源：capability-map/capability-index.yaml",
            ]
        ),
        encoding="utf-8",
    )
    return str(path)


def _write_bad_artifact(name, content):
    path = _ARTIFACT_ROOT / "bad" / name / "v1.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return str(path)


def make_gate_mock(script=None):
    """script: phase -> [每次 gate 调用是否 pass]。缺省全 pass。"""
    script = script or {}
    calls = {}

    def _mock(prompt, schema, timeout, requested=None, phase=None):
        phase = _GATE_RE.search(prompt).group(1)
        call_index = calls.get(phase, 0)
        calls[phase] = call_index + 1
        sequence = script.get(phase, [True])
        passed = sequence[min(call_index, len(sequence) - 1)]
        return {
            "pass": passed,
            "level": "L1" if passed else "L0",
            "review_path": f"docs/prd/TEST/{phase}/gate-{call_index + 1}.md",
            "goal_progress": "mock 推进说明",
            "evidence": "mock 证据",
            "findings": [] if passed else [
                {
                    "id": f"F-{phase}-{call_index + 1}",
                    "severity": "严重",
                    "title": "mock 结果缺口",
                    "suggestion": "补齐后重审",
                }
            ],
            "open_questions": [],
        }, "mock-gate"

    return _mock


def _fresh_app():
    serializer = JsonPlusSerializer(
        allowed_msgpack_modules=[
            ("state", "Artifact"),
            ("state", "Finding"),
            ("state", "Gate"),
            ("state", "HistoryEntry"),
            ("state", "OpenQuestion"),
            ("engine.state", "Artifact"),
            ("engine.state", "Finding"),
            ("engine.state", "Gate"),
            ("engine.state", "HistoryEntry"),
            ("engine.state", "OpenQuestion"),
        ]
    )
    return build_graph(checkpointer=MemorySaver(serde=serializer))


def _run(app, prd_id):
    config = {"configurable": {"thread_id": prd_id}, "recursion_limit": 80}
    return app.invoke(PRDState(prd_id=prd_id), config), config


def _value(state, key):
    return state.get(key) if isinstance(state, dict) else getattr(state, key)


def _trajectory(state):
    history = _value(state, "history") or []
    return [entry.get("node") if isinstance(entry, dict) else entry.node for entry in history]


def _attempts(state):
    return _value(state, "attempts") or {}


def _patch(writer_mock, gate_mock):
    os.environ[nodes.GATE_ENGINE_ENV] = "claude-self"
    nodes._spawn_claude = writer_mock
    nodes._spawn_codex_or_fallback = gate_mock


def _restore_env(name, value):
    if value is _MISSING:
        os.environ.pop(name, None)
    else:
        os.environ[name] = value


def test_all_pass_to_end():
    _patch(make_writer_mock(), make_gate_mock())
    app = _fresh_app()
    result, _ = _run(app, "TEST-S1")
    trajectory = _trajectory(result)
    expected = [node for phase in PHASES for node in (f"{phase}_writer", f"{phase}_gate")]
    assert _value(result, "next_action") == "can_advance", f"期望 can_advance，实际 {_value(result, 'next_action')}；轨迹 {trajectory}"
    assert _value(result, "current_node") == "done", f"期望 done，实际 {_value(result, 'current_node')}"
    assert trajectory == expected, f"轨迹不符：期望 {expected}，实际 {trajectory}"
    print("✓ 场景1 全pass到底:", " → ".join(trajectory))


def test_repair_then_pass():
    _patch(make_writer_mock(), make_gate_mock({"outline": [False, True]}))
    app = _fresh_app()
    result, _ = _run(app, "TEST-S2")
    trajectory = _trajectory(result)
    attempts = _attempts(result)
    assert _value(result, "next_action") == "can_advance", f"期望 can_advance，实际 {_value(result, 'next_action')}；轨迹 {trajectory}"
    assert trajectory.count("outline_writer") == 2, f"outline_writer 应跑2次，实际 {trajectory.count('outline_writer')}；轨迹 {trajectory}"
    assert trajectory.count("outline_gate") == 2, f"outline_gate 应跑2次，实际 {trajectory.count('outline_gate')}"
    assert attempts.get("outline") == 2, f"attempts[outline] 应为2，实际 {attempts.get('outline')}"
    assert "feedback_gate" in trajectory, "修复后应继续走到 feedback_gate"
    print("✓ 场景2 挂1轮后修复:", " → ".join(trajectory), f"; attempts[outline]={attempts.get('outline')}")


def test_circuit_break():
    _patch(make_writer_mock(), make_gate_mock({"routing": [False, False, False, False]}))
    app = _fresh_app()
    result, _ = _run(app, "TEST-S3")
    trajectory = _trajectory(result)
    attempts = _attempts(result)
    assert _value(result, "next_action") == "blocked", f"期望 blocked，实际 {_value(result, 'next_action')}；轨迹 {trajectory}"
    assert attempts.get("routing") == PRDState.MAX_ATTEMPTS, f"应达 MAX_ATTEMPTS={PRDState.MAX_ATTEMPTS}，实际 {attempts.get('routing')}"
    assert "outline_writer" not in trajectory, "熔断后不应静默推进到 outline"
    print("✓ 场景3 永不过触发熔断:", " → ".join(trajectory), f"; attempts[routing]={attempts.get('routing')} → blocked")


def test_interrupt_then_resume():
    questions = [{"id": "Q1", "owner": "产品", "text": "本次 PRD 的目标用户是否只覆盖京豆域？", "blocking": True}]
    _patch(make_writer_mock({"input_intake": [questions, []]}), make_gate_mock())
    app = _fresh_app()
    config = {"configurable": {"thread_id": "TEST-S4"}, "recursion_limit": 80}

    first = app.invoke(PRDState(prd_id="TEST-S4"), config)
    assert "__interrupt__" in first, f"input_intake 有阻塞问题应 interrupt，实际返回 {list(first.keys())}"
    interrupt_value = first["__interrupt__"]
    payload = interrupt_value[0].value if isinstance(interrupt_value, (list, tuple)) else interrupt_value
    assert any(question["id"] == "Q1" for question in payload.get("questions", [])), "interrupt 应带出 Q1"

    resumed = app.invoke(Command(resume=True), config)
    trajectory = _trajectory(resumed)
    assert "__interrupt__" not in resumed, "PM 答题后 resume 不应再次 interrupt"
    assert _value(resumed, "next_action") == "can_advance", f"resume 后应走完，实际 {_value(resumed, 'next_action')}"
    assert _value(resumed, "current_node") == "done", "resume 后应到 done"
    assert trajectory.count("input_intake_writer") == 1, f"resume 后不应重跑已完成 writer，实际轨迹 {trajectory}"
    assert trajectory.count("input_intake_gate") == 2, f"resume 后应从 gate 断点继续，实际轨迹 {trajectory}"
    print("✓ 场景4 interrupt/resume:", "暂停(Q1) → resume →", " → ".join(trajectory))


def test_deterministic_tech_leak_blocks_before_llm():
    def _must_not_spawn(prompt, schema, timeout, requested=None, phase=None):
        raise AssertionError("确定性校验已命中时不应调用 LLM gate")

    nodes._spawn_codex_or_fallback = _must_not_spawn
    artifact_path = _write_bad_artifact(
        "tech-leak",
        "# 技术泄漏样例\n"
        "本期目标：新增购物返豆黑名单配置。[源码事实] 来源：applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md\n"
        "关键规则：命中 BlackListService 后不发放返豆。[源码事实] 来源：applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md\n"
        "异常处理：失败重试和对账口径需明确。[需确认] 来源：capability-map/capability-index.yaml\n",
    )
    state = PRDState(prd_id="TEST-G1", next_action="can_advance")
    state.artifacts["draft"] = Artifact(path=artifact_path, version=1)
    result = nodes.gate_node(state, "draft")
    gate = result.gates["draft_gate"]
    assert result.next_action == "repair", f"技术泄漏应回炉 repair，实际 {result.next_action}"
    assert gate.engine == "deterministic", f"规则命中时实际 gate 应为 deterministic，实际 {gate.engine}"
    assert not gate.passed, "技术泄漏不应放行"
    assert any("技术泄漏" in finding.title for finding in gate.findings), "finding 应包含技术泄漏"
    print("✓ 场景5 技术泄漏被确定性校验拦截:", gate.findings[0].title, "→", result.next_action)


def test_unresolved_serious_pass_true_routes_repair():
    def _pass_true_with_serious(prompt, schema, timeout, requested=None, phase=None):
        return {
            "pass": True,
            "level": "L1",
            "review_path": "",
            "goal_progress": "mock pass 但仍有严重缺口",
            "evidence": "mock",
            "findings": [
                {
                    "id": "F-SEV-1",
                    "severity": "严重",
                    "title": "未解决严重 finding",
                    "suggestion": "必须补齐后再推进",
                    "resolved": False,
                }
            ],
            "open_questions": [],
        }, "mock-gate"

    nodes._spawn_codex_or_fallback = _pass_true_with_serious
    state = PRDState(prd_id="TEST-G2", next_action="can_advance")
    state.artifacts["draft"] = Artifact(path=_write_clean_artifact("serious-pass", 1), version=1)
    result = nodes.gate_node(state, "draft")
    gate = result.gates["draft_gate"]
    assert result.next_action == "repair", f"未解决严重 finding 必须 repair，实际 {result.next_action}"
    assert not gate.passed, "pass=true 但未解决严重 finding 时 Gate.passed 应为 false"
    print("✓ 场景6 pass=true 但未解决严重 finding:", result.next_action)


def test_codex_requested_but_missing_records_claude_self():
    old_env = os.environ.get(nodes.GATE_ENGINE_ENV)
    nodes._spawn_codex_or_fallback = _REAL_SPAWN_CODEX_OR_FALLBACK

    def _fake_which(command, path=None):
        if command == "codex":
            return None
        return _REAL_SHUTIL_WHICH(command, path=path)

    def _fake_claude_gate(prompt, schema, timeout):
        return {
            "pass": True,
            "level": "L1",
            "review_path": "",
            "goal_progress": "mock fallback pass",
            "evidence": "mock",
            "findings": [],
            "open_questions": [],
        }

    try:
        os.environ[nodes.GATE_ENGINE_ENV] = "codex"
        nodes.shutil.which = _fake_which
        nodes._resolve_executable.cache_clear()
        nodes._spawn_claude_gate = _fake_claude_gate
        state = PRDState(prd_id="TEST-G3", next_action="can_advance")
        state.artifacts["draft"] = Artifact(path=_write_clean_artifact("codex-missing", 1), version=1)
        result = nodes.gate_node(state, "draft")
    finally:
        if old_env is None:
            os.environ.pop(nodes.GATE_ENGINE_ENV, None)
        else:
            os.environ[nodes.GATE_ENGINE_ENV] = old_env
        nodes.shutil.which = _REAL_SHUTIL_WHICH
        nodes._resolve_executable.cache_clear()
        nodes._spawn_claude_gate = _REAL_SPAWN_CLAUDE_GATE

    gate = result.gates["draft_gate"]
    assert result.next_action == "can_advance", f"fallback pass 应推进，实际 {result.next_action}"
    assert result.gate_engine_requested == "codex", f"请求引擎应记录 codex，实际 {result.gate_engine_requested}"
    assert result.gate_engine == "claude-self", f"codex 不存在时实际引擎应记录 claude-self，实际 {result.gate_engine}"
    assert gate.requested_engine == "codex" and gate.engine == "claude-self", "Gate 内引擎记录必须与实际一致"
    print("✓ 场景7 codex 缺失如实 fallback:", gate.requested_engine, "→", gate.engine)


def test_phase_gate_policy_defaults_review_only():
    old_global = os.environ.get(nodes.GATE_ENGINE_ENV, _MISSING)
    old_policy = os.environ.get(nodes.GATE_POLICY_ENV, _MISSING)
    calls = []

    def _gate_mock(prompt, schema, timeout, requested=None, phase=None):
        phase_name = _GATE_RE.search(prompt).group(1)
        calls.append((phase_name, requested))
        return {
            "pass": True,
            "level": "L1",
            "review_path": "",
            "goal_progress": "mock review-only pass",
            "evidence": "mock",
            "findings": [],
            "open_questions": [],
        }, "mock-gate"

    try:
        os.environ.pop(nodes.GATE_ENGINE_ENV, None)
        os.environ.pop(nodes.GATE_POLICY_ENV, None)
        nodes._spawn_codex_or_fallback = _gate_mock

        draft_state = PRDState(prd_id="TEST-G4-DRAFT", next_action="can_advance")
        draft_state.artifacts["draft"] = Artifact(path=_write_clean_artifact("phase-policy-draft", 1), version=1)
        draft_result = nodes.gate_node(draft_state, "draft")
        draft_gate = draft_result.gates["draft_gate"]
        assert draft_result.next_action == "can_advance", f"draft 确定性 gate 应放行，实际 {draft_result.next_action}"
        assert draft_gate.engine == "deterministic", f"draft 默认应为 deterministic，实际 {draft_gate.engine}"
        assert draft_gate.requested_engine == "deterministic", f"draft requested 应为 deterministic，实际 {draft_gate.requested_engine}"
        assert not calls, f"draft 默认不应调用语义 gate，实际调用 {calls}"

        review_state = PRDState(prd_id="TEST-G4-REVIEW", next_action="can_advance")
        review_state.artifacts["review"] = Artifact(path=_write_clean_artifact("phase-policy-review", 1), version=1)
        review_result = nodes.gate_node(review_state, "review")
        review_gate = review_result.gates["review_gate"]
        assert review_result.next_action == "can_advance", f"review 语义 gate 应放行，实际 {review_result.next_action}"
        assert review_gate.engine == "mock-gate", f"review 应调用语义 gate，实际 {review_gate.engine}"
        assert review_gate.requested_engine == "claude-self", f"review requested 应为 claude-self，实际 {review_gate.requested_engine}"
        assert calls == [("review", "claude-self")], f"只应调用 review 语义 gate，实际 {calls}"
    finally:
        _restore_env(nodes.GATE_ENGINE_ENV, old_global)
        _restore_env(nodes.GATE_POLICY_ENV, old_policy)
        nodes._spawn_codex_or_fallback = _REAL_SPAWN_CODEX_OR_FALLBACK

    print("✓ 场景8 默认阶段策略:", "draft=deterministic, review=claude-self")


if __name__ == "__main__":
    test_all_pass_to_end()
    test_repair_then_pass()
    test_circuit_break()
    test_interrupt_then_resume()
    test_deterministic_tech_leak_blocks_before_llm()
    test_unresolved_serious_pass_true_routes_repair()
    test_codex_requested_but_missing_records_claude_self()
    test_phase_gate_policy_defaults_review_only()
    print("\n✅ jdknowledge 控制流与书8 gate 场景全部通过：推进/回炉/熔断/等人/规则拦截/severity/fallback/阶段策略")
