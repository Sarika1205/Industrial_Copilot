"""Expose the copilot's three tools over MCP so other plant systems (CMMS,
historian dashboards, another agent) can use them without going through chat.

    python -m copilot.mcp_server                 # stdio, for desktop clients
    python -m copilot.mcp_server --http 8765     # streamable HTTP on the LAN
"""

from __future__ import annotations

import argparse

from mcp.server.fastmcp import FastMCP

from copilot import guardrails
from copilot.state import TicketDraft
from copilot.tools import anomaly, manuals, tickets

mcp = FastMCP("industrial-copilot")


@mcp.tool()
def search_manuals(query: str, asset_id: str | None = None, k: int = 4) -> list[dict]:
    """Search plant equipment manuals and procedures. Returns the top-k passages
    with source file and section so the caller can cite them."""
    k = max(1, min(k, 10))
    return [hit.model_dump() for hit in manuals.search(query, k=k, asset_id=asset_id)]


@mcp.tool()
def detect_anomaly(asset_id: str, window: int = 288) -> dict:
    """Score the most recent telemetry for an asset with its Isolation Forest.
    window is the number of 5-minute readings to examine (288 = 24 h)."""
    report = anomaly.detect(asset_id, window=max(12, min(window, 2016)))
    data = report.model_dump()
    data["flagged"] = data["flagged"][:10]
    data["scores"] = data["scores"][:10]
    return data


@mcp.tool()
def create_ticket(
    asset_id: str,
    title: str,
    description: str,
    priority: str = "P3",
    loto_required: bool = True,
    evidence: list[str] | None = None,
    confirmed: bool = False,
) -> dict:
    """Draft a maintenance work order. Nothing is filed unless confirmed=true,
    which the calling system should only set after a person has reviewed the draft."""
    draft = TicketDraft(
        asset_id=asset_id,
        title=title,
        description=description,
        priority=priority,
        loto_required=loto_required,
        evidence=evidence or [],
    )
    if not confirmed:
        return {"status": "draft", "draft": draft.model_dump(),
                "note": "Not filed. Resend with confirmed=true after human review."}
    if guardrails.check_input(f"{title} {description}").reason == "bypass":
        return {"status": "rejected", "reason": "Work order text asks to bypass a safety device."}
    return {"status": "filed", "ticket": tickets.create(draft).model_dump()}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--http", type=int, metavar="PORT")
    args = parser.parse_args()
    if args.http:
        mcp.settings.host = "0.0.0.0"
        mcp.settings.port = args.http
        mcp.run(transport="streamable-http")
    else:
        mcp.run()


if __name__ == "__main__":
    main()
