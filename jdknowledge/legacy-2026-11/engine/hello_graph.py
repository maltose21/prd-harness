"""
jdknowledge LangGraph 最小骨架。

当前只验证确定性图执行能力：先解析输入，再产出交付状态。
后续分册会把节点替换为真实 skill、门禁和续跑逻辑。
"""

from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class PRDState(TypedDict):
    topic: str
    phase: str
    log: list[str]


def intake_node(state: PRDState) -> PRDState:
    return {
        "topic": state["topic"],
        "phase": "intake",
        "log": state["log"] + [f"已接收需求：{state['topic']}"],
    }


def draft_node(state: PRDState) -> PRDState:
    return {
        "topic": state["topic"],
        "phase": "draft",
        "log": state["log"] + ["最小图已进入 PRD 草稿节点"],
    }


def build_graph():
    graph = StateGraph(PRDState)
    graph.add_node("intake", intake_node)
    graph.add_node("draft", draft_node)
    graph.add_edge(START, "intake")
    graph.add_edge("intake", "draft")
    graph.add_edge("draft", END)
    return graph.compile()


if __name__ == "__main__":
    app = build_graph()
    result = app.invoke({"topic": "京豆 PRD 流程引擎", "phase": "start", "log": []})

    print("=== jdknowledge LangGraph hello ===")
    print("topic:", result["topic"])
    print("phase:", result["phase"])
    print("log:")
    for item in result["log"]:
        print("  -", item)

    assert result["phase"] == "draft"
    assert result["log"] == ["已接收需求：京豆 PRD 流程引擎", "最小图已进入 PRD 草稿节点"]
    print("✅ LangGraph 最小图运行成功")
