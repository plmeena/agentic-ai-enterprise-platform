"""Minimal MCP server exposing a safe, read-only example tool."""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("enterprise-policy-tools")


@mcp.tool()
def get_policy_summary(policy_id: str) -> dict[str, str]:
    """Return a synthetic policy summary for local development only."""
    if not policy_id or len(policy_id) > 80:
        raise ValueError("policy_id must contain 1 to 80 characters")
    return {
        "policy_id": policy_id,
        "summary": "Synthetic example policy. Replace with an authorized policy service.",
        "source": "demo-fixture",
    }


if __name__ == "__main__":
    mcp.run()
