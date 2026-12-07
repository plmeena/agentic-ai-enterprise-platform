# Python Agents

- `orchestrator/`: workflow state, routing, checkpoints and approval gates.
- `operations-agent/`: planned operational support agent.
- `compliance-agent/`: planned policy/compliance assistant.
- `research-agent/`: planned retrieval and synthesis agent.

Specialist agents should expose narrow typed interfaces, declare their data/tool access and return structured results with provenance. Avoid direct database credentials and unrestricted network access.
