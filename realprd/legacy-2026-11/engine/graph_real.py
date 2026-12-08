"""
真图入口 —— writer/gate 分离的结果导向 LangGraph。

形态：
START → extract_writer → extract_gate → design_writer → design_gate → draft_writer → draft_gate → deliver_writer → deliver_gate → END

- writer：Claude Code 产出阶段 artifact。
- gate：Codex 优先独立评审，判断结果是否足以推进目标；失败则回 writer 定向修复。
- interrupt：只有出现真正需要 PM 拍板的阻塞问题才暂停。
"""
from __future__ import annotations
from langgraph.graph import StateGraph, START, END

from state import PRDState
from nodes import (
    extract_writer,
    extract_gate,
    design_writer,
    design_gate,
    draft_writer,
    draft_gate,
    deliver_writer,
    deliver_gate,
)


def route_after_extract_gate(state: PRDState) -> str:
    if state.next_action == "blocked":
        return "end"
    return "design_writer" if state.can_advance_from("extract") else "extract_writer"


def route_after_design_gate(state: PRDState) -> str:
    if state.can_advance_from("design"):
        return "draft_writer"
    if state.next_action == "blocked" or state.exhausted("design"):
        return "end"
    # next_action == "repair":gate 未过、未达上限 → 回 writer 定向修复
    return "design_writer"


def route_after_draft_gate(state: PRDState) -> str:
    if state.can_advance_from("draft"):
        return "deliver_writer"
    if state.next_action == "blocked" or state.exhausted("draft"):
        return "end"
    return "draft_writer"


def route_after_deliver_gate(state: PRDState) -> str:
    if state.can_advance_from("deliver"):
        return "end"
    if state.next_action == "blocked" or state.exhausted("deliver"):
        return "end"
    return "deliver_writer"


def build_graph(checkpointer=None):
    """checkpointer 由调用方注入(run.py 用 SqliteSaver)。不注入则无持久化。"""
    g = StateGraph(PRDState)
    g.add_node("extract_writer", extract_writer)
    g.add_node("extract_gate", extract_gate)
    g.add_node("design_writer", design_writer)
    g.add_node("design_gate", design_gate)
    g.add_node("draft_writer", draft_writer)
    g.add_node("draft_gate", draft_gate)
    g.add_node("deliver_writer", deliver_writer)
    g.add_node("deliver_gate", deliver_gate)

    g.add_edge(START, "extract_writer")
    g.add_edge("extract_writer", "extract_gate")
    g.add_conditional_edges("extract_gate", route_after_extract_gate, {
        "design_writer": "design_writer",
        "extract_writer": "extract_writer",
        "end": END,
    })

    g.add_edge("design_writer", "design_gate")
    g.add_conditional_edges("design_gate", route_after_design_gate, {
        "draft_writer": "draft_writer",
        "design_writer": "design_writer",
        "end": END,
    })

    g.add_edge("draft_writer", "draft_gate")
    g.add_conditional_edges("draft_gate", route_after_draft_gate, {
        "deliver_writer": "deliver_writer",
        "draft_writer": "draft_writer",
        "end": END,
    })

    g.add_edge("deliver_writer", "deliver_gate")
    g.add_conditional_edges("deliver_gate", route_after_deliver_gate, {
        "deliver_writer": "deliver_writer",
        "end": END,
    })
    return g.compile(checkpointer=checkpointer)
