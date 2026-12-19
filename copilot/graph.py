from __future__ import annotations

import json
import re
import sqlite3
import uuid
from functools import cache
from typing import Literal

from langchain_core.messages import AIMessage, AnyMessage, HumanMessage, ToolMessage
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph
from langgraph.prebuilt import ToolNode
from langgraph.types import Command, interrupt

from copilot import config, guardrails, prompts
from copilot.llm import get_llm
from copilot.state import CopilotState, TicketDraft
from copilot.tools import tickets
from copilot.tools.anomaly import detect_anomaly
from copilot.tools.manuals import search_manuals
from copilot.tools.tickets import create_ticket

MAX_TOOL_ROUNDS = 4
EMPTY_REPLY = "I couldn't produce an answer. Try rephrasing, or name the asset id."

_TRIAGE_HINTS = re.compile(
    r"\b(running|reading|readings|telemetry|anomal|spike|trend|hot|overheat|loud|noisy|"
    r"vibrat\w* (high|up|rising)|last \d+ ?h|today|right now|check|status|ticket|work order|"
    r"what'?s wrong|why is)\b",
    re.IGNORECASE,
)
_RETRIEVER_HINTS = re.compile(
    r"\b(how (do|to)|procedure|steps|loto|lockout|tagout|spec|interval|ppe|alarm code|"
    r"part number|what is the|torque|manual)\b",
    re.IGNORECASE,
)

RETRIEVER_TOOLS = [search_manuals]
SIGNAL_WORDS = {"temperature_c": "temperature", "pressure_bar": "pressure", "vibration_mm_s": "vibration"}
TICKET_THRESHOLD = 0.10  # share of the window flagged before we draft a work order unprompted
TRIAGE_READ_TOOLS = [detect_anomaly, search_manuals]


def _turn(messages: list[AnyMessage]) -> list[AnyMessage]:
    start = 0
    for i, m in enumerate(messages):
        if isinstance(m, HumanMessage):
            start = i
    return messages[start:]


def _question(state: CopilotState) -> str:
    return next(m.content for m in reversed(state["messages"]) if isinstance(m, HumanMessage))


def _called(turn: list[AnyMessage], name: str) -> bool:
    return any(isinstance(m, ToolMessage) and m.name == name for m in turn)


def _tool_rounds(turn: list[AnyMessage]) -> int:
    return sum(1 for m in turn if isinstance(m, AIMessage) and m.tool_calls)


def _forced_call(name: str, args: dict) -> AIMessage:
    # Small local models skip the obvious first tool call often enough that we
    # make it for them. It still shows up in the trace like any other call.
    return AIMessage("", tool_calls=[{"name": name, "args": args, "id": f"call_{uuid.uuid4().hex[:10]}"}])


def guard(state: CopilotState) -> Command[Literal["dispatch", "__end__"]]:
    verdict = guardrails.check_input(_question(state))
    if verdict.allowed:
        return Command(goto="dispatch")
    text = prompts.REFUSAL_BYPASS if verdict.reason == "bypass" else prompts.REFUSAL_OFF_TOPIC
    return Command(goto=END, update={"messages": [AIMessage(text)], "agent": "guardrail"})


def dispatch(state: CopilotState) -> Command[Literal["retriever", "triage"]]:
    question = _question(state)
    asset = guardrails.find_asset(question)
    triage, retriever = bool(_TRIAGE_HINTS.search(question)), bool(_RETRIEVER_HINTS.search(question))

    if triage and not retriever and asset in config.ASSETS:
        target = "triage"
    elif retriever and not triage:
        target = "retriever"
    else:
        answer = get_llm().invoke(prompts.ROUTER.format_messages(question=question)).content
        target = "triage" if "triage" in answer.lower() else "retriever"

    if target == "triage" and asset not in config.ASSETS:
        target = "retriever"  # nothing to read telemetry from
    return Command(goto=target, update={"agent": target, "asset_id": asset})


def retriever(state: CopilotState) -> dict:
    turn = _turn(state["messages"])
    if not _called(turn, "search_manuals"):
        question, asset = _question(state), state.get("asset_id")
        query = prompts.LOTO_QUERY.format(asset=asset) if asset and guardrails.is_loto_request(question) else question
        args = {"query": query, **({"asset_id": asset} if asset else {})}
        return {"messages": [_forced_call("search_manuals", args)]}

    llm = get_llm()
    if _tool_rounds(turn) < MAX_TOOL_ROUNDS:
        llm = llm.bind_tools(RETRIEVER_TOOLS)
    return {"messages": [llm.invoke(prompts.RETRIEVER.format_messages(messages=state["messages"]))]}


def triage(state: CopilotState) -> dict:
    turn = _turn(state["messages"])
    asset = state["asset_id"]
    if not _called(turn, "detect_anomaly"):
        return {"messages": [_forced_call("detect_anomaly", {"asset_id": asset})]}

    report = state.get("last_anomaly") or {}
    signal = report.get("worst_signal", "none")
    if signal != "none" and not _called(turn, "search_manuals"):
        query = prompts.TROUBLESHOOT_QUERY.format(asset=asset, signal=SIGNAL_WORDS.get(signal, signal.replace("_", " ")))
        return {"messages": [_forced_call("search_manuals", {"query": query, "asset_id": asset})]}

    llm = get_llm()
    if _tool_rounds(turn) < MAX_TOOL_ROUNDS:
        llm = llm.bind_tools([*TRIAGE_READ_TOOLS, create_ticket])
    reply = llm.invoke(prompts.TRIAGE.format_messages(messages=state["messages"]))

    if not reply.tool_calls and _needs_ticket(turn, report):
        reply = AIMessage(guardrails.enforce_citations(reply.content, _sources(turn)), id=reply.id)
        return {"messages": [reply, _forced_call("create_ticket", _draft_from(report, reply.content, turn))]}
    return {"messages": [reply]}


def _sources(turn: list[AnyMessage]) -> list[str]:
    tags = [t for m in turn if isinstance(m, ToolMessage) and m.name == "search_manuals"
            for t in guardrails.citations(m.content)]
    return list(dict.fromkeys(tags))[:4]


def _needs_ticket(turn: list[AnyMessage], report: dict) -> bool:
    if _called(turn, "create_ticket") or not report.get("window"):
        return False
    return report.get("flagged_count", 0) / report["window"] >= TICKET_THRESHOLD


def _draft_from(report: dict, analysis: str, turn: list[AnyMessage]) -> dict:
    """The model often stops short of filing. Draft from the evidence instead;
    a person still approves or edits it before anything is written."""
    share = report["flagged_count"] / report["window"]
    return {
        "asset_id": report["asset_id"],
        "title": f"{report['asset_id']}: {SIGNAL_WORDS.get(report['worst_signal'], report['worst_signal'].replace('_', ' '))} out of normal band",
        "priority": "P1" if share >= 0.5 else "P2",
        "description": analysis.strip()[:1200],
        "loto_required": True,
        "evidence": [report["summary"], *_sources(turn)][:4],
    }


_retriever_tools = ToolNode(RETRIEVER_TOOLS)
_triage_tools = ToolNode(TRIAGE_READ_TOOLS)


def retriever_tools(state: CopilotState) -> dict:
    return _retriever_tools.invoke(state)


def triage_tools(state: CopilotState) -> dict:
    out = _triage_tools.invoke(state)
    update: dict = {"messages": out["messages"]}
    for msg in out["messages"]:
        if msg.name == "detect_anomaly" and msg.status != "error":
            try:
                update["last_anomaly"] = json.loads(msg.content)
            except (TypeError, json.JSONDecodeError):
                pass
    return update


def review(state: CopilotState) -> dict:
    calls = state["messages"][-1].tool_calls
    ticket_call = next(c for c in calls if c["name"] == "create_ticket")
    args = {"asset_id": state.get("asset_id"), **ticket_call["args"]}
    draft = TicketDraft(**args)

    decision = interrupt(draft.model_dump())

    replies = [
        _resolve_ticket(call["id"], draft, decision)
        if call is ticket_call
        else ToolMessage("Skipped: the ticket request was handled first.", tool_call_id=call["id"], name=call["name"])
        for call in calls
    ]
    return {"messages": [*replies, AIMessage(_confirmation(replies[calls.index(ticket_call)]))], "pending_ticket": None}


def _confirmation(msg: ToolMessage) -> str:
    # No model call here: a small model asked to "confirm" tends to re-summarise
    # the wrong thing. The facts are already known.
    t = msg.artifact
    if not t:
        return "Sent back, nothing filed. Tell me what to change and I'll redraft it."
    loto = "LOTO required before work starts." if t["loto_required"] else "No LOTO needed."
    return f"Filed {t['id']} ({t['priority']}) for {t['asset_id']}: {t['title']}. {loto}"


def _resolve_ticket(call_id: str, draft: TicketDraft, decision: dict) -> ToolMessage:
    if not decision.get("approve"):
        return ToolMessage(
            "The engineer sent this ticket back. Nothing was filed; ask what to change.",
            tool_call_id=call_id,
            name="create_ticket",
        )
    merged = TicketDraft(**{**draft.model_dump(), **(decision.get("edits") or {})})
    ticket = tickets.create(merged)
    return ToolMessage(
        f"Ticket {ticket.id} filed for {ticket.asset_id}.",
        tool_call_id=call_id,
        name="create_ticket",
        artifact=ticket.model_dump(),
    )


def finalize(state: CopilotState) -> dict:
    """Output guardrail: retrieval answers must carry their citations."""
    turn = _turn(state["messages"])
    last = turn[-1]
    if not isinstance(last, AIMessage) or not last.content:
        return {}
    fixed = guardrails.enforce_citations(last.content, _sources(turn))
    if fixed == last.content:
        return {}
    return {"messages": [AIMessage(fixed, id=last.id)]}


def _after_retriever(state: CopilotState) -> Literal["retriever_tools", "finalize"]:
    return "retriever_tools" if state["messages"][-1].tool_calls else "finalize"


def _after_triage(state: CopilotState) -> Literal["triage_tools", "review", "finalize"]:
    names = {c["name"] for c in state["messages"][-1].tool_calls}
    if "create_ticket" in names:
        return "review"
    return "triage_tools" if names else "finalize"


def build(checkpointer=None):
    g = StateGraph(CopilotState)
    g.add_node("guard", guard)
    g.add_node("dispatch", dispatch)
    g.add_node("retriever", retriever)
    g.add_node("retriever_tools", retriever_tools)
    g.add_node("triage", triage)
    g.add_node("triage_tools", triage_tools)
    g.add_node("review", review)
    g.add_node("finalize", finalize)

    g.add_edge(START, "guard")
    g.add_conditional_edges("retriever", _after_retriever)
    g.add_edge("retriever_tools", "retriever")
    g.add_conditional_edges("triage", _after_triage)
    g.add_edge("triage_tools", "triage")
    g.add_edge("review", END)
    g.add_edge("finalize", END)
    return g.compile(checkpointer=checkpointer)


@cache
def get_graph():
    config.CHECKPOINT_DB.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(config.CHECKPOINT_DB, check_same_thread=False)
    return build(SqliteSaver(conn))


def _summarise(thread_id: str) -> dict:
    snap = get_graph().get_state({"configurable": {"thread_id": thread_id}})
    turn = _turn(snap.values.get("messages", []))

    trace = [c["name"] for m in turn if isinstance(m, AIMessage) for c in m.tool_calls]
    pending = next((i.value for t in snap.tasks for i in t.interrupts), None)
    reply = next((m.content for m in reversed(turn) if isinstance(m, AIMessage) and m.content), "")
    if pending and not reply:
        reply = "I've drafted a work order. Check it over before it goes in."

    result = {
        "reply": reply or EMPTY_REPLY,
        "agent": snap.values.get("agent", "retriever"),
        "citations": guardrails.citations(reply),
        "pending_ticket": pending,
        "tool_trace": trace,
    }
    ticket = next((m.artifact for m in turn if isinstance(m, ToolMessage) and m.artifact), None)
    if ticket:
        result["ticket"] = ticket
    return result


def chat(thread_id: str, text: str) -> dict:
    cfg = {"configurable": {"thread_id": thread_id}}
    get_graph().invoke({"messages": [HumanMessage(text)]}, cfg)
    return _summarise(thread_id)


def decide(thread_id: str, approve: bool, edits: dict | None = None) -> dict:
    cfg = {"configurable": {"thread_id": thread_id}}
    get_graph().invoke(Command(resume={"approve": approve, "edits": edits}), cfg)
    return _summarise(thread_id)


_STATUS = {
    "search_manuals": "Searching manuals",
    "detect_anomaly": "Checking telemetry",
    "create_ticket": "Drafting work order",
}
_ANSWER_NODES = {"retriever", "triage"}


def chat_stream(thread_id: str, text: str):
    """Yield events while the graph runs: status lines, answer tokens, then the
    same summary chat() returns. Tokens from the router are not shown."""
    cfg = {"configurable": {"thread_id": thread_id}}
    for mode, payload in get_graph().stream(
        {"messages": [HumanMessage(text)]}, cfg, stream_mode=["messages", "updates"]
    ):
        if mode == "messages":
            chunk, meta = payload
            if meta.get("langgraph_node") in _ANSWER_NODES and isinstance(chunk.content, str) and chunk.content:
                yield {"type": "token", "text": chunk.content}
        else:
            for update in payload.values():
                for msg in (update or {}).get("messages", []) if isinstance(update, dict) else []:
                    for call in getattr(msg, "tool_calls", None) or []:
                        if call["name"] in _STATUS:
                            yield {"type": "status", "text": _STATUS[call["name"]]}
    yield {"type": "done", **_summarise(thread_id)}
