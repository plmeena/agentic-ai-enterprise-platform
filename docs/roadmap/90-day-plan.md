# 90-Day Enterprise Agentic AI Architect Roadmap

## Days 1–30: Architecture foundations
- Define agent patterns: routing, tool use, planning, reflection, state and human approval.
- Learn LangGraph state, nodes, edges, checkpoints and interrupts.
- Study MCP tool/resource contracts and A2A task lifecycle.
- Produce context, container and sequence diagrams.
- Deliverable: architecture baseline and ADR set.

## Days 31–60: Build the platform
- Implement a typed Python orchestrator with bounded state transitions.
- Add a Spring Boot domain API and contract tests.
- Add an MCP server with read-only tools and scoped authorization.
- Add an A2A agent handoff with identity propagation.
- Deliverable: end-to-end local demo with traces and synthetic data.

## Days 61–90: Production architecture
- Add policy enforcement, human approval and audit events.
- Add evaluations for task success, groundedness, injection resistance, latency and cost.
- Deploy a sandbox environment on AWS using managed identity and secrets.
- Add CI quality gates, runbooks, failure tests and cost budgets.
- Deliverable: portfolio-ready reference implementation and architecture presentation.

## Suggested weekly allocation (15 hours)
- 5 hours architecture and design
- 6 hours implementation
- 2 hours testing/evaluation
- 2 hours documentation and review

## Capstone scenarios
1. Operations assistant: diagnose a simulated service incident using approved read-only tools.
2. Compliance assistant: retrieve policy evidence and draft a review packet with citations.
3. Enterprise workflow agent: coordinate specialist agents while requiring approval before any write action.
