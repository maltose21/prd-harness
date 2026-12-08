"""state.py 自测 —— 坐实门禁驱动、阻塞拦截、存读一致三条命脉。"""
import tempfile
from pathlib import Path
from state import PRDState, Gate, OpenQuestion, Artifact


def test_blocking_gate():
    """有阻塞问题时 extract 不放行,清零后放行。"""
    s = PRDState(prd_id="T-1")
    s.open_questions = [OpenQuestion(id="Q1", owner="产品", text="x", blocking=True)]
    assert s.can_advance_from("extract") is False, "有阻塞问题不该放行"
    s.open_questions = []
    assert s.can_advance_from("extract") is True, "问题清零该放行"
    print("✓ extract 门禁:阻塞拦截 + 清零放行")


def test_gate_driven_routing():
    """design/draft/deliver 各自靠对应 gate 放行。"""
    s = PRDState(prd_id="T-2")
    assert s.can_advance_from("draft") is False, "gate 未过不该放行"
    s.gates["draft_outcome_gate"] = Gate(passed=True, evidence="review-log L1")
    assert s.can_advance_from("draft") is True, "gate 过了该放行"
    print("✓ draft 门禁:gate 驱动路由")


def test_save_load_roundtrip():
    """存到 json 再读回,内容一致(嵌套 Gate/Question/Artifact 都要还原)。"""
    s = PRDState(prd_id="T-3", current_node="draft", next_action="await_pm")
    s.gates["draft_outcome_gate"] = Gate(passed=False, evidence="仍有1个L0", goal_progress="目标风险待修")
    s.open_questions = [OpenQuestion(id="Q3", owner="产品", text="档位取整?")]
    s.artifacts = {"extract": Artifact(latest="extract/v3.md", version=3),
                   "deliver": None}
    with tempfile.TemporaryDirectory() as d:
        prd_dir = Path(d) / "PRD-T-3"
        s.save(prd_dir)
        s2 = PRDState.load(prd_dir)
    assert s2.prd_id == "T-3"
    assert s2.current_node == "draft"
    assert s2.gates["draft_outcome_gate"].passed is False
    assert s2.gates["draft_outcome_gate"].evidence == "仍有1个L0"
    assert s2.gates["draft_outcome_gate"].goal_progress == "目标风险待修"
    assert s2.open_questions[0].id == "Q3"
    assert s2.artifacts["extract"].version == 3
    assert s2.artifacts["deliver"] is None
    print("✓ 存读一致:嵌套结构完整还原")


if __name__ == "__main__":
    test_blocking_gate()
    test_gate_driven_routing()
    test_save_load_roundtrip()
    print("\n✅ state 地基三条命脉全部验证通过")