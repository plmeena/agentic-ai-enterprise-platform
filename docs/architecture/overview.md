# Architecture Overview

## Logical architecture

- **API and identity:** authenticates callers, validates requests, applies quotas and propagates correlation IDs.
- **Agent orchestrator:** owns workflow state, routing, bounded execution, retries and handoffs.
- **Policy and approval:** evaluates user identity, tenant, purpose, data classification and action risk.
- **MCP servers:** expose narrowly scoped tools and resources with typed schemas.
- **A2A agents:** exchange typed tasks across independently owned agent boundaries.
- **Domain services:** Java services remain authoritative for business rules and transactions.
- **Model gateway:** centralizes provider selection, credentials, redaction, rate limits and usage accounting.
- **Telemetry/evaluation:** traces agent steps and measures quality, safety, latency and cost.

## Request lifecycle

```mermaid
sequenceDiagram
  participant C as Client
  participant G as API Gateway
  participant O as Orchestrator
  participant P as Policy
  participant M as MCP Tool
  participant S as Java Domain Service
  C->>G: Authenticated request
  G->>O: Validated request + trace context
  O->>P: Authorize proposed action
  P-->>O: Allow / deny / approval required
  O->>M: Typed tool invocation
  M->>S: Authorized business API call
  S-->>M: Domain result
  M-->>O: Tool result
  O-->>G: Response + audit reference
  G-->>C: Result
```

## Non-functional requirements
- Least privilege and tenant isolation.
- Bounded loops, deadlines, cancellation and retry budgets.
- Durable workflow checkpoints and idempotent side effects.
- Human approval for consequential actions.
- Traceability across user, workflow, agent and tool calls.
- Explicit data retention, redaction and deletion policies.
