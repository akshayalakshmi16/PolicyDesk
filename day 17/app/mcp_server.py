"""Read-only stdio MCP server scoped to a single configured PolicyDesk user."""

import os

from dotenv import load_dotenv
from mcp.server.mcpserver import MCPServer

from app import repo
from app.config import load_settings
from app.domain import User
from app.services import Services, build_services
from app.tickets import TicketService


def build_server(services: Services, user: User) -> MCPServer:
    """Create an MCPServer exposing read-only tools bounded by `user`'s permissions."""
    server = MCPServer(
        "policydesk", instructions="Search company policy and list tickets. Read-only."
    )

    @server.tool()
    def search_documents(query: str) -> str:
        """Search policy documents this user is allowed to read."""
        hits = services.rag.find(user, query[:500])
        return (
            "\n".join(f"{h.chunk.doc_title} / {h.chunk.section}: {h.chunk.text}" for h in hits)
            or "Nothing found."
        )

    @server.tool()
    def list_my_tickets() -> str:
        """List support tickets visible to this user."""
        rows = TicketService(services.db, services.clock).list_for(user)
        return (
            "\n".join(f"{r['id']} {r['title']} [{r['status']}]" for r in rows) or "No tickets."
        )

    return server


def main() -> None:
    """Load settings, resolve `MCP_USER_EMAIL`, and serve MCP tools over stdio."""
    load_dotenv()
    services = build_services(load_settings())
    email = os.environ.get("MCP_USER_EMAIL", "")
    with services.db.session() as conn:
        found = repo.get_login_row(conn, email)
    if not found:
        raise SystemExit("Set MCP_USER_EMAIL to an existing user. Run the seed script first.")
    build_server(services, found[0]).run("stdio")


if __name__ == "__main__":
    main()
