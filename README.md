# Enterprise Agentic AI Platform

A hands-on reference implementation for enterprise agentic systems, emphasizing architecture, governance and interoperability across Python and Java.

## Architecture

```mermaid
flowchart TB
  U[Enterprise User / App] --> G[API Gateway and Identity]
  G --> O[Python LangGraph Orchestrator]
  O --> P[Policy and Human Approval]
  O <--> S[Specialist Agents]
  O <--> M[MCP Tool Servers]
  O <--> A[A2A Agent Network]
  M --> J[Java Spring Boot Domain Services]
  J --> D[(Systems of Record)]
  O --> L[Model Gateway / Bedrock]
  O --> T[OpenTelemetry and Audit]
```

## Repository structure

| Directory | Purpose |
|---|---|
| `agents/orchestrator` | Python workflow orchestration and tests |
| `services/customer-service-java` | Spring Boot domain-service example |
| `protocols/mcp/server` | MCP server starter |
| `protocols/a2a/contracts` | A2A task envelope schema |
| `platform` | Shared identity, policy, registry and telemetry concepts |
| `infrastructure` | Local dependencies and AWS deployment scaffold |
| `evaluations` | Agent quality and safety evaluation guidance |
| `docs` | Architecture, ADRs, diagrams, security and roadmap |

## Quick start

### Python orchestrator

```bash
cd agents/orchestrator
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev,langgraph]"
pytest
```

### MCP server

```bash
cd protocols/mcp/server
python -m venv .venv
source .venv/bin/activate
pip install -e .
python server.py
```

### Java customer service

```bash
cd services/customer-service-java
mvn spring-boot:run
```

The customer API listens on port 8081. The in-memory store is for local demonstration only; replace it with a persistent repository and enforce authentication/authorization before production.

### Local infrastructure

```bash
docker compose -f infrastructure/docker/compose.yaml up -d
```

## Engineering principles

1. Least-privilege tools and authorization at every service boundary.
2. Bounded workflows, typed state, deadlines and retry budgets.
3. Human approval for consequential or irreversible actions.
4. Domain services remain authoritative for business rules and transactions.
5. Traceability across requests, agent steps and tool calls.
6. Evaluation gates for quality, safety, latency and cost.

## 90-day roadmap

See [docs/roadmap/90-day-plan.md](docs/roadmap/90-day-plan.md).

## Security

See [Threat Model](docs/security/threat-model.md) and [Agent Governance](docs/governance/agent-governance.md). Never commit credentials, customer data or production identifiers. Configure secrets using environment variables or a secrets manager.

## License

See [LICENSE](LICENSE).
