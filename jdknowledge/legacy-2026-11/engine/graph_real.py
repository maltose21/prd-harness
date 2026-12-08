"""
jdknowledge 真图骨架。

控制流遵循 PRD 生成协议：
input_intake → routing → outline → draft → review → compress → feedback。
每个阶段拆成 writer/gate 两个节点；gate 后只有三类出口：通过推进、失败修复、熔断结束。
"""

from __future__ import annotations

from langgraph.graph import END, START, StateGraph

try:
    from .state import PRDState
    from .nodes import (
        compress_gate,
        compress_writer,
        draft_gate,
        draft_writer,
        feedback_gate,
        feedback_writer,
        input_intake_gate,
        input_intake_writer,
        outline_gate,
        outline_writer,
        review_gate,
        review_writer,
        routing_gate,
        routing_writer,
    )
except ImportError:  # 支持 `python engine/test_flow.py` 直接运行。
    from state import PRDState
    from nodes import (
        compress_gate,
        compress_writer,
        draft_gate,
        draft_writer,
        feedback_gate,
        feedback_writer,
        input_intake_gate,
        input_intake_writer,
        outline_gate,
        outline_writer,
        review_gate,
        review_writer,
        routing_gate,
        routing_writer,
    )


def _route_after_gate(state: PRDState, phase: str) -> str:
    if state.next_action == "blocked":
        return "blocked"
    if state.next_action == "retry_gate":
        return "retry_gate"
    if state.next_action == "repair":
        return "blocked" if state.exhausted(phase) else "repair"
    if state.can_advance_from(phase):
        return "advance"
    if state.exhausted(phase):
        return "blocked"
    return "repair"


def route_after_input_intake_gate(state: PRDState) -> str:
    return _route_after_gate(state, "input_intake")


def route_after_routing_gate(state: PRDState) -> str:
    return _route_after_gate(state, "routing")


def route_after_outline_gate(state: PRDState) -> str:
    return _route_after_gate(state, "outline")


def route_after_draft_gate(state: PRDState) -> str:
    return _route_after_gate(state, "draft")


def route_after_review_gate(state: PRDState) -> str:
    return _route_after_gate(state, "review")


def route_after_compress_gate(state: PRDState) -> str:
    return _route_after_gate(state, "compress")


def route_after_feedback_gate(state: PRDState) -> str:
    return _route_after_gate(state, "feedback")


def build_graph(checkpointer=None):
    """构建 jdknowledge PRD 图；checkpointer 由 run.py 在后续分册注入。"""
    graph = StateGraph(PRDState)

    graph.add_node("input_intake_writer", input_intake_writer)
    graph.add_node("input_intake_gate", input_intake_gate)
    graph.add_node("routing_writer", routing_writer)
    graph.add_node("routing_gate", routing_gate)
    graph.add_node("outline_writer", outline_writer)
    graph.add_node("outline_gate", outline_gate)
    graph.add_node("draft_writer", draft_writer)
    graph.add_node("draft_gate", draft_gate)
    graph.add_node("review_writer", review_writer)
    graph.add_node("review_gate", review_gate)
    graph.add_node("compress_writer", compress_writer)
    graph.add_node("compress_gate", compress_gate)
    graph.add_node("feedback_writer", feedback_writer)
    graph.add_node("feedback_gate", feedback_gate)

    graph.add_edge(START, "input_intake_writer")
    graph.add_edge("input_intake_writer", "input_intake_gate")
    graph.add_conditional_edges("input_intake_gate", route_after_input_intake_gate, {
        "advance": "routing_writer",
        "repair": "input_intake_writer",
        "retry_gate": "input_intake_gate",
        "blocked": END,
    })

    graph.add_edge("routing_writer", "routing_gate")
    graph.add_conditional_edges("routing_gate", route_after_routing_gate, {
        "advance": "outline_writer",
        "repair": "routing_writer",
        "retry_gate": "routing_gate",
        "blocked": END,
    })

    graph.add_edge("outline_writer", "outline_gate")
    graph.add_conditional_edges("outline_gate", route_after_outline_gate, {
        "advance": "draft_writer",
        "repair": "outline_writer",
        "retry_gate": "outline_gate",
        "blocked": END,
    })

    graph.add_edge("draft_writer", "draft_gate")
    graph.add_conditional_edges("draft_gate", route_after_draft_gate, {
        "advance": "review_writer",
        "repair": "draft_writer",
        "retry_gate": "draft_gate",
        "blocked": END,
    })

    graph.add_edge("review_writer", "review_gate")
    graph.add_conditional_edges("review_gate", route_after_review_gate, {
        "advance": "compress_writer",
        "repair": "review_writer",
        "retry_gate": "review_gate",
        "blocked": END,
    })

    graph.add_edge("compress_writer", "compress_gate")
    graph.add_conditional_edges("compress_gate", route_after_compress_gate, {
        "advance": "feedback_writer",
        "repair": "compress_writer",
        "retry_gate": "compress_gate",
        "blocked": END,
    })

    graph.add_edge("feedback_writer", "feedback_gate")
    graph.add_conditional_edges("feedback_gate", route_after_feedback_gate, {
        "advance": END,
        "repair": "feedback_writer",
        "retry_gate": "feedback_gate",
        "blocked": END,
    })

    return graph.compile(checkpointer=checkpointer)
