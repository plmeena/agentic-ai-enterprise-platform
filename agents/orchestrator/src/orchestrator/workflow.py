"""Safe deterministic workflow scaffold; no model or external tools are called."""
from typing import Literal
from pydantic import BaseModel, Field


class WorkflowInput(BaseModel):
    request_id: str
    user_id: str
    tenant_id: str
    task: str = Field(min_length=1, max_length=8000)


class WorkflowResult(BaseModel):
    request_id: str
    status: Literal["completed", "needs_review", "rejected"]
    summary: str
    steps: list[str] = Field(default_factory=list)


def run_workflow(payload: WorkflowInput) -> WorkflowResult:
    """Validate a request and return an explicit review state."""
    if not payload.task.strip():
        return WorkflowResult(
            request_id=payload.request_id,
            status="rejected",
            summary="Task must contain non-whitespace text.",
        )
    return WorkflowResult(
        request_id=payload.request_id,
        status="needs_review",
        summary="Workflow scaffold is ready for policy and planner integration.",
        steps=["request_validated", "awaiting_policy_and_planner_configuration"],
    )
