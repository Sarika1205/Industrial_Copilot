"""Graph state + the small data shapes that cross module boundaries."""

from __future__ import annotations

from typing import Annotated, Literal, TypedDict

from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages
from pydantic import BaseModel, Field


class ManualHit(BaseModel):
    text: str
    source: str            # file name, e.g. "press-line-7-loto.md"
    section: str = ""      # nearest markdown heading
    score: float           # cosine similarity, higher is better


class Reading(BaseModel):
    ts: str
    asset_id: str
    temperature_c: float
    pressure_bar: float
    vibration_mm_s: float


class AnomalyReport(BaseModel):
    asset_id: str
    window: int                       # number of readings examined
    flagged_count: int = 0            # before any trimming for the LLM
    flagged: list[Reading]
    scores: list[float]               # one per flagged reading; more negative = stranger
    worst_signal: Literal["temperature_c", "pressure_bar", "vibration_mm_s", "none"]
    summary: str                      # one plain-English line


class TicketDraft(BaseModel):
    asset_id: str
    title: str
    priority: Literal["P1", "P2", "P3", "P4"] = "P3"
    description: str
    loto_required: bool = True
    evidence: list[str] = Field(default_factory=list)


TicketStatus = Literal["submitted", "approved", "rejected", "assigned", "in_progress", "done"]


class Ticket(TicketDraft):
    id: str                 # e.g. "WO-1042"
    created_at: str
    status: TicketStatus = "submitted"
    assignee: str | None = None
    created_by: str = "copilot"


class CopilotState(TypedDict, total=False):
    messages: Annotated[list[AnyMessage], add_messages]
    pending_ticket: dict | None      # TicketDraft.model_dump() awaiting human decision
    last_anomaly: dict | None        # AnomalyReport.model_dump()
    agent: str                       # "retriever" | "triage" | "guardrail"
    asset_id: str | None
