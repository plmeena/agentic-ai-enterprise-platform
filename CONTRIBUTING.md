# Contributing

1. Open an issue describing the change.
2. Create a focused branch from main.
3. Add tests and documentation.
4. Run the relevant checks.
5. Open a pull request with design context, risks and rollout notes.

## Standards
- Never commit credentials, customer data or production identifiers.
- Validate every tool input and authorize at the service boundary.
- Use bounded retries, deadlines and idempotency for side effects.
- Include structured logs and trace context without exposing sensitive payloads.
- Add an Architecture Decision Record for material design changes.
