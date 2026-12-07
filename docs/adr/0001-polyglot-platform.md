# ADR 0001: Polyglot Agent Platform

- Status: Accepted
- Date: 2026-12-06

## Context
The platform needs Python ecosystem support for agent orchestration while preserving enterprise Java domain services.

## Decision
Use Python for agent workflow orchestration and Java/Spring Boot for business capabilities. Connect them through versioned APIs and protocol adapters such as MCP. Use A2A when independent agents need to collaborate across ownership boundaries.

## Consequences
- Python supports graph orchestration and evaluation libraries.
- Java remains authoritative for domain rules and transactions.
- API contracts, identity propagation, tracing and schema compatibility are critical.
- Language diversity requires standardized CI, telemetry and operational practices.
