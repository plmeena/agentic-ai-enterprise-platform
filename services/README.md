# Java Services

Java/Spring Boot services own business rules and system-of-record interactions. Agents call authenticated, versioned APIs and must not bypass domain validation.

Planned modules:
- `customer-service-java/`
- `account-service-java/`
- `compliance-service-java/`

Each service should include OpenAPI contracts, authentication/authorization, validation, idempotency for writes, health checks, structured logs and contract tests.
