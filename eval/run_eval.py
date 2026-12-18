"""Score retrieval (and optionally full answers) against eval/questions.jsonl.

    python -m eval.run_eval              # retrieval only, no LLM needed, ~20 s
    python -m eval.run_eval --answers    # also runs every question through the graph

Retrieval is judged on the top 4 passages, the same k the agent sees.
"""

from __future__ import annotations

import argparse
import json
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

from copilot import guardrails, prompts
from copilot.tools import manuals

HERE = Path(__file__).parent
K = 4


def load_questions(path: Path = HERE / "questions.jsonl") -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def score_retrieval(q: dict) -> dict:
    hits = manuals.search(q["question"], k=K, asset_id=q.get("asset_id"))
    sources = [h.source for h in hits]
    rank = next((i + 1 for i, s in enumerate(sources) if s == q["source"]), None)
    text = " ".join(h.text for h in hits).lower()
    facts = q.get("facts", [])
    return {
        "hit": rank is not None,
        "rr": 1 / rank if rank else 0.0,
        "fact_recall": sum(f.lower() in text for f in facts) / len(facts) if facts else None,
        "top": sources,
    }


def score_answer(q: dict) -> dict:
    from copilot import graph

    started = time.perf_counter()
    out = graph.chat(f"eval-{uuid.uuid4().hex[:8]}", q["question"])
    reply = out["reply"].lower()
    cited = guardrails.citations(out["reply"])
    facts = q.get("facts", [])
    return {
        "agent_ok": out["agent"] == q.get("agent", "retriever"),
        "cited": bool(cited),
        "cited_right_doc": any(q["source"] in c for c in cited),
        "answer_fact_recall": sum(f.lower() in reply for f in facts) / len(facts) if facts else None,
        "latency_s": round(time.perf_counter() - started, 2),
    }


def _mean(rows: list[dict], key: str) -> float | None:
    vals = [r[key] for r in rows if r.get(key) is not None]
    return round(sum(vals) / len(vals), 3) if vals else None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--answers", action="store_true", help="run the full graph (needs Ollama)")
    args = ap.parse_args()

    questions = load_questions()
    rows = []
    for q in questions:
        row = {"id": q["id"], **score_retrieval(q)}
        if args.answers:
            row.update(score_answer(q))
        rows.append(row)
        mark = "ok " if row["hit"] else "MISS"
        print(f"{mark} {q['id']:<6} {q['question'][:70]}")

    summary = {
        "questions": len(rows),
        "k": K,
        f"hit@{K}": _mean(rows, "hit"),
        "mrr": _mean(rows, "rr"),
        "context_fact_recall": _mean(rows, "fact_recall"),
    }
    if args.answers:
        summary |= {
            "routing_accuracy": _mean(rows, "agent_ok"),
            "citation_rate": _mean(rows, "cited"),
            "correct_source_cited": _mean(rows, "cited_right_doc"),
            "answer_fact_recall": _mean(rows, "answer_fact_recall"),
            "median_latency_s": sorted(r["latency_s"] for r in rows)[len(rows) // 2],
        }

    result = {
        "run_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "prompt_version": prompts.PROMPT_VERSION,
        "chunks_indexed": manuals._collection().count(),
        "summary": summary,
        "rows": rows,
    }
    out = HERE / "results" / "latest.json"
    out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
