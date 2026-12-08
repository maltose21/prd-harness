"""
真图骨架 —— 把 state.py 接进 LangGraph,画出 extract→design→draft→deliver 完整流程。

现在节点是空壳(只改状态、记轨迹,不接真 skill),目的是先验证:
  路由对不对、门禁拦不拦、loop 回炒对不对。
真节点(spawn agent 调 card- skill)在阶段3接。

设计:LangGraph 的 state 直接用 state.py 的 PRDState(dataclass 可当 LangGraph state),
节点收 state→改 state→返回,条件边调 PRDState.can_advance_from(),门禁逻辑不重写。
"""
from __future__ import annotations
from dataclasses import replace
from langgraph.graph import StateGraph, START, END

from state import PRDState, Gate, HistoryEntry


# ---- 4 个空壳节点:每个只做"记一笔轨迹 + 推进 current_node",不接 skill ----
# 真实现里,这里会 spawn 一个 agent 调对应 card- skill,回收产物,更新 gates/artifacts。

def extract_node(state: PRDState) -> PRDState:
    state.history.append(HistoryEntry(node="extract", at="T", result="(空壳)提取一轮"))
    # 空壳:假装消化掉一个阻塞问题(真实现里是 agent 提取+PM回答后清零)
    if state.open_questions:
        state.open_questions.pop()
    return state


def design_node(state: PRDState) -> PRDState:
    state.history.append(HistoryEntry(node="design", at="T", result="(空壳)拆功能点"))
    state.gates["design_reviewed"] = Gate(passed=True, evidence="(空壳)reviewer过")
    return state


def draft_node(state: PRDState) -> PRDState:
    state.history.append(HistoryEntry(node="draft", at="T", result="(空壳)写正文"))
    state.gates["draft_reached_L1"] = Gate(passed=True, evidence="(空壳)达L1")
    return state


def deliver_node(state: PRDState) -> PRDState:
    state.history.append(HistoryEntry(node="deliver", at="T", result="(空壳)裁交付版"))
    state.gates["deliver_verified"] = Gate(passed=True, evidence="(空壳)2维校验过")
    state.current_node = "done"
    return state


# ---- 条件边:每个节点跑完,问 can_advance_from() 决定往下走还是回炒 ----

def route_after_extract(state: PRDState) -> str:
    return "design" if state.can_advance_from("extract") else "extract"

def route_after_design(state: PRDState) -> str:
    return "draft" if state.can_advance_from("design") else "design"

def route_after_draft(state: PRDState) -> str:
    return "deliver" if state.can_advance_from("draft") else "draft"


def build_graph():
    g = StateGraph(PRDState)
    g.add_node("extract", extract_node)
    g.add_node("design", design_node)
    g.add_node("draft", draft_node)
    g.add_node("deliver", deliver_node)

    g.add_edge(START, "extract")
    # 每道门禁:过了去下一节点,没过回本节点(loop 收敛)
    g.add_conditional_edges("extract", route_after_extract,
                            {"design": "design", "extract": "extract"})
    g.add_conditional_edges("design", route_after_design,
                            {"draft": "draft", "design": "design"})
    g.add_conditional_edges("draft", route_after_draft,
                            {"deliver": "deliver", "draft": "draft"})
    g.add_edge("deliver", END)
    return g.compile()


if __name__ == "__main__":
    app = build_graph()
    # 起点:2 个阻塞问题,extract 要 loop 2 轮消化掉才放行
    init = PRDState(prd_id="DRYRUN")
    from state import OpenQuestion
    init.open_questions = [
        OpenQuestion(id="Q1", owner="产品", text="档位取整?"),
        OpenQuestion(id="Q2", owner="产品", text="缺值兜底?"),
    ]
    result = app.invoke(init)
    # LangGraph 返回 dict,但 history 元素仍是 dataclass,用 . 取属性
    history = result["history"]
    gates = result["gates"]
    print("=== 空跑轨迹 ===")
    for h in history:
        print(f"  → {h.node}: {h.result}")
    print("=== 终态 ===")
    print("current_node:", result["current_node"])
    print("门禁:", {k: v.passed for k, v in gates.items()})

    # 验证:extract 跑2轮(消化2问题)→design→draft→deliver→done
    nodes = [h.node for h in history]
    assert nodes.count("extract") == 2, f"extract 应 loop 2 轮,实际 {nodes.count('extract')}"
    assert nodes[-1] == "deliver", "最后应到 deliver"
    assert result["current_node"] == "done", "终态应 done"
    print("\n✅ 图骨架验证:extract loop 2轮→design→draft→deliver→done,门禁全过")
