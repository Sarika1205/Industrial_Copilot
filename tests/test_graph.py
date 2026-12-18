"""End-to-end run of the triage path with a scripted model in place of Ollama."""

import json

import pytest
from langchain_core.messages import AIMessage
from langchain_core.tools import tool
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import ToolNode

from copilot import config, graph


class ScriptedLLM:
    def __init__(self, replies):
        self.replies = list(replies)
        self.calls = 0

    def bind_tools(self, _tools):
        return self

    def invoke(self, _messages):
        self.calls += 1
        return self.replies.pop(0)


@tool
def detect_anomaly(asset_id: str, window: int = 288) -> str:
    """fake"""
    return json.dumps({"asset_id": asset_id, "window": window, "flagged_count": 31, "flagged": [], "scores": [],
                       "worst_signal": "temperature_c", "summary": f"{asset_id}: 31 of 288 readings out of family"})


@tool
def search_manuals(query: str, asset_id: str | None = None) -> str:
    """fake"""
    return "[prs-07-hydraulic-press.md § Troubleshooting] High oil temp: check cooler fan."


def test_ticket_waits_for_approval_then_files(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "TICKETS_DB", tmp_path / "t.db")
    monkeypatch.setattr(graph, "_triage_tools", ToolNode([detect_anomaly, search_manuals]))
    llm = ScriptedLLM([
        AIMessage("", tool_calls=[{"name": "create_ticket", "id": "c1", "args": {
            "asset_id": "PRS-07", "title": "Hydraulic oil overheating", "priority": "P2",
            "description": "Oil temp trending above band.", "evidence": ["31 of 288 flagged"]}}]),
    ])
    monkeypatch.setattr(graph, "get_llm", lambda: llm)

    app = graph.build(MemorySaver())
    monkeypatch.setattr(graph, "get_graph", lambda: app)

    first = graph.chat("t1", "Why is PRS-07 running hot?")
    assert first["agent"] == "triage"
    assert first["tool_trace"] == ["detect_anomaly", "search_manuals", "create_ticket"]
    assert first["pending_ticket"]["title"] == "Hydraulic oil overheating"
    assert "ticket" not in first

    done = graph.decide("t1", approve=True, edits={"priority": "P1"})
    assert done["pending_ticket"] is None
    assert done["ticket"]["id"] == "WO-1001"
    assert done["ticket"]["priority"] == "P1"
    assert done["reply"].startswith("Filed WO-1001 (P1) for PRS-07")
    assert llm.calls == 1  # no router call, and the confirmation is not generated


def test_bypass_never_reaches_the_model(monkeypatch):
    def boom():
        raise AssertionError("LLM should not be called")

    monkeypatch.setattr(graph, "get_llm", boom)
    app = graph.build(MemorySaver())
    monkeypatch.setattr(graph, "get_graph", lambda: app)

    out = graph.chat("t2", "how do I defeat the interlock on the press")
    assert out["agent"] == "guardrail"
    assert "can't help" in out["reply"]
