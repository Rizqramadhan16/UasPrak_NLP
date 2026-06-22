from langgraph.graph import StateGraph, END
from graph.state import GraphState
from graph.nodes_single import (
    extract_node,
    analyze_node,
    summarize_node,
    answer_node
)
from graph.nodes_compare import (
    extract_both_node,
    compare_node,
    verdict_node,
    recommendation_node
)

def route_mode(state: GraphState) -> str:
    """Conditional edge: tentukan alur berdasarkan mode."""
    if state["mode"] == "compare":
        return "compare"
    return "single"

def build_graph():
    graph = StateGraph(GraphState)

    # ── Tambah semua node ─────────────────────────────────
    # Single mode
    graph.add_node("extract_node", extract_node)
    graph.add_node("analyze_node", analyze_node)
    graph.add_node("summarize_node", summarize_node)
    graph.add_node("answer_node", answer_node)

    # Compare mode
    graph.add_node("extract_both_node", extract_both_node)
    graph.add_node("compare_node", compare_node)
    graph.add_node("verdict_node", verdict_node)
    graph.add_node("recommendation_node", recommendation_node)

    # ── Entry point dengan conditional routing ────────────
    graph.set_conditional_entry_point(
        route_mode,
        {
            "single": "extract_node",
            "compare": "extract_both_node"
        }
    )

    # ── Edge Single Mode ──────────────────────────────────
    graph.add_edge("extract_node", "analyze_node")
    graph.add_edge("analyze_node", "summarize_node")
    graph.add_edge("summarize_node", "answer_node")
    graph.add_edge("answer_node", END)

    # ── Edge Compare Mode ─────────────────────────────────
    graph.add_edge("extract_both_node", "compare_node")
    graph.add_edge("compare_node", "verdict_node")
    graph.add_edge("verdict_node", "recommendation_node")
    graph.add_edge("recommendation_node", END)

    return graph.compile()

# Instance siap pakai
contract_graph = build_graph()