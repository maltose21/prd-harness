"""
hello-world 最小图 — 验证 LangGraph 引擎能跑通"节点→条件边→节点"最小闭环。

这不是真流程,是机制验证:证明你机器上 LangGraph 能按"状态驱动、条件转移"的方式跑。
形状刻意对齐真 PRD 流程:extract 节点 → 判断问题清没清(条件边) → 要么回炉要么进 design。
真节点(spawn agent 调 card- skill)以后再接。
"""
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# ---- 共享状态(以后会长成真正的 state.json:当前节点/各产物路径/闸门过没过) ----
class PRDState(TypedDict):
    phase: str          # 当前走到哪
    open_questions: int  # 模拟"未决问题数",用来演示条件边
    log: list[str]       # 走过的节点轨迹


# ---- 节点1:模拟 extract(每跑一次消化掉一些问题) ----
def extract_node(state: PRDState) -> PRDState:
    remaining = max(0, state["open_questions"] - 2)
    return {
        "phase": "extract",
        "open_questions": remaining,
        "log": state["log"] + [f"extract跑了一轮,剩余问题 {remaining}"],
    }


# ---- 节点2:模拟 design ----
def design_node(state: PRDState) -> PRDState:
    return {
        "phase": "design",
        "open_questions": state["open_questions"],
        "log": state["log"] + ["问题清零,进入 design"],
    }


# ---- 条件边:问题清零没有?这就是你散文里"问题清零→下一步"的显式化 ----
def gate_questions_cleared(state: PRDState) -> str:
    return "design" if state["open_questions"] == 0 else "extract"


def build_graph():
    g = StateGraph(PRDState)
    g.add_node("extract", extract_node)
    g.add_node("design", design_node)
    g.add_edge(START, "extract")
    # 条件边:extract 跑完看闸门,没清零就回 extract(loop),清零就去 design
    g.add_conditional_edges("extract", gate_questions_cleared,
                            {"extract": "extract", "design": "design"})
    g.add_edge("design", END)
    return g.compile()


if __name__ == "__main__":
    app = build_graph()
    result = app.invoke({"phase": "start", "open_questions": 5, "log": []})
    print("=== 最终状态 ===")
    print("phase:", result["phase"])
    print("open_questions:", result["open_questions"])
    print("轨迹:")
    for step in result["log"]:
        print("  -", step)
    # 验证:5个问题,每轮-2,应跑3轮(5→3→1→0是3轮减到0? 5-2=3,3-2=1,1-2=0 → 3轮)才进 design
    assert result["phase"] == "design", "应该走到 design"
    assert result["open_questions"] == 0, "问题应清零"
    print("\n✅ 引擎验证通过:节点→条件边→loop→下一节点,闭环跑通")
