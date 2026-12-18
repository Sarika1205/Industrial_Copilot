from __future__ import annotations

import json
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from typing import Literal

from langchain_core.tools import tool

from copilot import config
from copilot.state import Ticket, TicketDraft

FIRST_ID = 1001

_SCHEMA = """
CREATE TABLE IF NOT EXISTS tickets (
    num          INTEGER PRIMARY KEY,
    asset_id     TEXT NOT NULL,
    title        TEXT NOT NULL,
    priority     TEXT NOT NULL,
    description  TEXT NOT NULL,
    loto_required INTEGER NOT NULL,
    evidence     TEXT NOT NULL,
    created_at   TEXT NOT NULL,
    status       TEXT NOT NULL DEFAULT 'open'
)
"""


def _connect() -> sqlite3.Connection:
    config.TICKETS_DB.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(config.TICKETS_DB)
    conn.row_factory = sqlite3.Row
    conn.execute(_SCHEMA)
    return conn


def _to_ticket(row: sqlite3.Row) -> Ticket:
    return Ticket(
        id=f"WO-{row['num']}",
        asset_id=row["asset_id"],
        title=row["title"],
        priority=row["priority"],
        description=row["description"],
        loto_required=bool(row["loto_required"]),
        evidence=json.loads(row["evidence"]),
        created_at=row["created_at"],
        status=row["status"],
    )


def create(draft: TicketDraft) -> Ticket:
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with closing(_connect()) as conn, conn:
        (last,) = conn.execute("SELECT MAX(num) FROM tickets").fetchone()
        num = FIRST_ID if last is None else last + 1
        conn.execute(
            "INSERT INTO tickets (num, asset_id, title, priority, description,"
            " loto_required, evidence, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (
                num,
                draft.asset_id,
                draft.title,
                draft.priority,
                draft.description,
                int(draft.loto_required),
                json.dumps(draft.evidence),
                now,
            ),
        )
        row = conn.execute("SELECT * FROM tickets WHERE num = ?", (num,)).fetchone()
    return _to_ticket(row)


def list_tickets(asset_id: str | None = None, limit: int = 50) -> list[Ticket]:
    sql = "SELECT * FROM tickets"
    args: list = []
    if asset_id:
        sql += " WHERE asset_id = ?"
        args.append(asset_id)
    sql += " ORDER BY num DESC LIMIT ?"
    args.append(limit)
    with closing(_connect()) as conn:
        return [_to_ticket(r) for r in conn.execute(sql, args)]


@tool(args_schema=TicketDraft)
def create_ticket(
    asset_id: str,
    title: str,
    description: str,
    priority: Literal["P1", "P2", "P3", "P4"] = "P3",
    loto_required: bool = True,
    evidence: list[str] | None = None,
) -> str:
    """Draft a maintenance work order for an asset. Call this only after an anomaly
    has been confirmed or the engineer asks for a ticket. The engineer reviews
    the draft before anything is filed.

    Put the concrete findings in `evidence`: flagged readings from detect_anomaly
    and manual citations as "[file § section]". Set `loto_required` to true for
    any work that opens, enters or services the machine, unless the manual says
    otherwise.
    """
    draft = TicketDraft(
        asset_id=asset_id,
        title=title,
        description=description,
        priority=priority,
        loto_required=loto_required,
        evidence=evidence or [],
    )
    return create(draft).model_dump_json()
