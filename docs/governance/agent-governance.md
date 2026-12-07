# Agent Governance

Every production agent needs a named owner, business purpose, approved data sources, tool inventory, risk tier, model configuration, evaluation suite and disable/rollback procedure.

## Lifecycle
1. Register owner, purpose, tenant scope, data classification and dependencies.
2. Review threat model, tool permissions, privacy and regulatory implications.
3. Evaluate task success, groundedness, refusal behavior, injection resistance, latency and cost.
4. Release versioned prompts, workflows and tool contracts using staged rollout.
5. Operate with monitoring for drift, errors, unusual tool use and cost.
6. Retire by revoking credentials and applying retention/deletion policies.

High-impact or irreversible actions require explicit authorization and human approval.
