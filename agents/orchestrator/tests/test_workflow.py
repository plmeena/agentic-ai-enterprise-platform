from orchestrator.workflow import WorkflowInput, run_workflow


def test_workflow_returns_review_state():
    result = run_workflow(WorkflowInput(
        request_id="req-1",
        user_id="user-1",
        tenant_id="tenant-1",
        task="Summarize approved policy documents",
    ))
    assert result.status == "needs_review"
    assert result.request_id == "req-1"
    assert "request_validated" in result.steps
