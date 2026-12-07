# Model Context Protocol (MCP)

MCP servers expose narrowly scoped tools/resources to approved agent runtimes.

- Define strict JSON schemas with required fields and bounds.
- Separate read-only tools from mutations.
- Authenticate workloads and authorize each call against user/tenant context.
- Return minimal data with provenance and stable error codes.
- Apply timeouts, rate limits, audit logging and output-size limits.
- Treat tool descriptions and returned content as untrusted data.

A production write tool must independently verify authorization; model intent is not authorization.
