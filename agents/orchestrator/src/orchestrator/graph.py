"""LangGraph workflow example with an explicit approval boundary.

The graph intentionally stops for review rather than executing side effects.
"""
from typing import TypedDict, Literal
from langgraph.graph import StateGraph, END


class AgentState(TypedDict, total=False):
    request_id: str
    user_id: str
    tenant_id: str
    task: str
    decision: Literal["allow", "deny", "review"]
    status: Literal["completed", "rejected", "needs_review"]
    messages: list[str]


def validate_request(state: AgentState) -> AgentState:
    task = state.get("task", "").strip()
    if not task:
        return {"decision": "deny", "status": "rejected", "messages": ["empty_task"]}
    return {"decision": "review", "messages": ["request_validated"]}


def route_after_validation(state: AgentState) -> str:
    return "reject" if state.get("decision") == "deny" else "approval_gate"


def approval_gate(state: AgentState) -> AgentState:
    # Production implementation: persist a review task and wait for a trusted
    # human decision. Never infer approval from model output.
    return {"status": "needs_review", "messages": state.get("messages", []) + ["awaiting_human_approval"]}


def reject(state: AgentState) -> AgentState:
    return {"status": "rejected", "messages": state.get("messages", []) + ["request_rejected"]}


def build_graph():
    graph = StateGraph(AgentState)
    graph.add_node("validate", validate_request)
    graph.add_node("approval_gate", approval_gate)
    graph.add_node("reject", reject)
    graph.set_entry_point("validate")
    graph.add_conditional_edges(
        "validate",
        route_after_validation,
        {"reject": "reject", "approval_gate": "approval_gate"},
    )
    graph.add_edge("approval_gate", END)
    graph.add_edge("reject", END)
    return graph.compile()
