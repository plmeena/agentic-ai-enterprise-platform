from orchestrator.graph import build_graph


def test_valid_request_stops_for_human_review():
    result = build_graph().invoke({
        "request_id": "r-1",
        "user_id": "u-1",
        "tenant_id": "t-1",
        "task": "Prepare a policy summary",
    })
    assert result["status"] == "needs_review"
    assert "awaiting_human_approval" in result["messages"]


def test_blank_request_is_rejected():
    result = build_graph().invoke({
        "request_id": "r-2",
        "user_id": "u-1",
        "tenant_id": "t-1",
        "task": "   ",
    })
    assert result["status"] == "rejected"
