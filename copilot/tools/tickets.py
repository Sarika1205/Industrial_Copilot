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
    status       TEXT NOT NULL DEFAULT 'submitted',
    assignee     TEXT,
    created_by   TEXT NOT NULL DEFAULT 'copilot'
);
CREATE TABLE IF NOT EXISTS ticket_events (
    num     INTEGER NOT NULL,
    at      TEXT NOT NULL,
    by      TEXT NOT NULL,
    action  TEXT NOT NULL,
    note    TEXT
);
"""

# who may move a ticket from one status to the next
TRANSITIONS = {
    "submitted": {"approved": "supervisor", "rejected": "supervisor", "assigned": "supervisor"},
    "approved": {"assigned": "supervisor", "rejected": "supervisor"},
    "assigned": {"in_progress": "assignee", "assigned": "supervisor"},
    "in_progress": {"done": "assignee"},
}


class TransitionError(ValueError):
    pass


def _connect() -> sqlite3.Connection:
    config.TICKETS_DB.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(config.TICKETS_DB)
    conn.row_factory = sqlite3.Row
    conn.executescript(_SCHEMA)
    cols = {r["name"] for r in conn.execute("PRAGMA table_info(tickets)")}
    for col, ddl in (("assignee", "TEXT"), ("created_by", "TEXT NOT NULL DEFAULT 'copilot'")):
        if col not in cols:  # databases from before the approval workflow
            conn.execute(f"ALTER TABLE tickets ADD COLUMN {col} {ddl}")
    conn.execute("UPDATE tickets SET status = 'submitted' WHERE status = 'open'")
    return conn


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _log(conn: sqlite3.Connection, num: int, by: str, action: str, note: str | None = None) -> None:
    conn.execute("INSERT INTO ticket_events VALUES (?, ?, ?, ?, ?)", (num, _now(), by, action, note))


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
        assignee=row["assignee"],
        created_by=row["created_by"],
    )


def create(draft: TicketDraft, created_by: str = "copilot") -> Ticket:
    now = _now()
    with closing(_connect()) as conn, conn:
        (last,) = conn.execute("SELECT MAX(num) FROM tickets").fetchone()
        num = FIRST_ID if last is None else last + 1
        conn.execute(
            "INSERT INTO tickets (num, asset_id, title, priority, description,"
            " loto_required, evidence, created_at, created_by, status)"
            " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'submitted')",
            (
                num,
                draft.asset_id,
                draft.title,
                draft.priority,
                draft.description,
                int(draft.loto_required),
                json.dumps(draft.evidence),
                now,
                created_by,
            ),
        )
        _log(conn, num, created_by, "submitted")
        row = conn.execute("SELECT * FROM tickets WHERE num = ?", (num,)).fetchone()
    return _to_ticket(row)


def list_tickets(
    asset_id: str | None = None,
    limit: int = 50,
    status: str | None = None,
    visible_to: str | None = None,
) -> list[Ticket]:
    where, args = [], []
    if asset_id:
        where.append("asset_id = ?")
        args.append(asset_id)
    if status:
        where.append("status = ?")
        args.append(status)
    if visible_to:
        where.append("(assignee = ? OR created_by = ?)")
        args += [visible_to, visible_to]
    sql = "SELECT * FROM tickets" + (" WHERE " + " AND ".join(where) if where else "")
    sql += " ORDER BY num DESC LIMIT ?"
    args.append(limit)
    with closing(_connect()) as conn:
        return [_to_ticket(r) for r in conn.execute(sql, args)]


def _num(ticket_id: str) -> int:
    return int(ticket_id.upper().removeprefix("WO-"))


def get(ticket_id: str) -> Ticket | None:
    with closing(_connect()) as conn:
        row = conn.execute("SELECT * FROM tickets WHERE num = ?", (_num(ticket_id),)).fetchone()
    return _to_ticket(row) if row else None


def set_creator(ticket_id: str, username: str) -> None:
    with closing(_connect()) as conn, conn:
        conn.execute("UPDATE tickets SET created_by = ? WHERE num = ?", (username, _num(ticket_id)))
        conn.execute("UPDATE ticket_events SET by = ? WHERE num = ? AND action = 'submitted'",
                     (username, _num(ticket_id)))


def update(ticket_id: str, by: str, role: str, status: str | None = None,
           assignee: str | None = None, note: str | None = None) -> Ticket:
    current = get(ticket_id)
    if current is None:
        raise KeyError(ticket_id)
    num = _num(ticket_id)
    with closing(_connect()) as conn, conn:
        if assignee:
            status = status or "assigned"
        if status and status != current.status:
            needs = TRANSITIONS.get(current.status, {}).get(status)
            if needs is None:
                raise TransitionError(f"cannot go from {current.status} to {status}")
            allowed = role == "admin" or (needs == "supervisor" and role == "supervisor") or (
                needs == "assignee" and current.assignee == by)
            if not allowed:
                raise TransitionError(f"{role} cannot move a ticket to {status}")
            conn.execute("UPDATE tickets SET status = ? WHERE num = ?", (status, num))
            _log(conn, num, by, status, None)
        if assignee:
            conn.execute("UPDATE tickets SET assignee = ? WHERE num = ?", (assignee, num))
            _log(conn, num, by, f"assigned to {assignee}", None)
        if note:
            _log(conn, num, by, "note", note)
    return get(ticket_id)


def events(ticket_id: str) -> list[dict]:
    with closing(_connect()) as conn:
        rows = conn.execute("SELECT at, by, action, note FROM ticket_events WHERE num = ? ORDER BY rowid",
                            (_num(ticket_id),)).fetchall()
    return [dict(r) for r in rows]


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
