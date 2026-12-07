# Security Threat Model

## Assets
Identity tokens, business records, workflow state, prompts/context, tool credentials, model responses and audit records.

## Threats
- Prompt injection in user input, retrieved documents or tool output.
- Excessive tool permissions and confused-deputy behavior.
- Data leakage through prompts, logs or model responses.
- Unauthorized or duplicate side effects.
- Cross-tenant data exposure and unsafe agent delegation.
- Denial of service from unbounded loops, oversized context or retry storms.

## Controls
- Authenticate callers and authorize every tool invocation.
- Bind permissions to user, tenant, purpose and resource scope.
- Treat model output as a proposal, never as an authorization decision.
- Use allowlisted tools, strict schemas, output validation and egress controls.
- Require human approval for high-impact actions.
- Redact sensitive data and secrets before model calls and logging.
- Enforce request, token, time, concurrency and cost budgets.
- Audit tool calls and test injection and tenant-isolation scenarios.

This scaffold is not a compliance certification. Complete organization-specific privacy, legal, model-risk and security reviews before production.
