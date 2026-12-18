from __future__ import annotations

import json
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from . import graph
from .config import ASSETS, ROOT
from .tools import anomaly, tickets

log = logging.getLogger("fieldnote.api")


class ChatRequest(BaseModel):
    thread_id: str = Field(min_length=1)
    message: str = Field(min_length=1, max_length=4000)


class DecisionRequest(BaseModel):
    approve: bool
    edits: dict | None = None


@asynccontextmanager
async def lifespan(_: FastAPI):
    try:
        anomaly.detect(next(iter(ASSETS)), window=32)
    except Exception:
        log.exception("anomaly model warm-up failed; first request will pay for it")
    yield


app = FastAPI(title="Fieldnote", version="0.1.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def _require_asset(asset_id: str) -> str:
    asset_id = asset_id.upper()
    if asset_id not in ASSETS:
        raise HTTPException(404, f"unknown asset {asset_id}")
    return asset_id


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/assets")
def list_assets() -> list[dict]:
    out = []
    for asset_id, name in ASSETS.items():
        try:
            status = anomaly.status(asset_id)
        except Exception:
            log.exception("status failed for %s", asset_id)
            status = "ok"
        out.append({"id": asset_id, "name": name, "status": status})
    return out


@app.get("/telemetry/{asset_id}")
def telemetry(asset_id: str, n: int = 288) -> list[dict]:
    asset_id = _require_asset(asset_id)
    df = anomaly.recent(asset_id, n=max(1, min(n, 5000)))
    df = df.assign(ts=df["ts"].astype(str))
    return df.to_dict(orient="records")


@app.post("/chat")
def post_chat(req: ChatRequest) -> dict:
    return graph.chat(req.thread_id, req.message)


@app.post("/chat/{thread_id}/decision")
def post_decision(thread_id: str, req: DecisionRequest) -> dict:
    return graph.decide(thread_id, req.approve, req.edits)


@app.get("/evals/latest")
def latest_eval() -> dict:
    path = ROOT / "eval" / "results" / "latest.json"
    if not path.is_file():
        raise HTTPException(404, "no eval run recorded yet")
    return json.loads(path.read_text(encoding="utf-8"))


@app.get("/tickets")
def get_tickets(asset_id: str | None = None, limit: int = 50) -> list[dict]:
    rows = tickets.list_tickets(asset_id=asset_id, limit=limit)
    return [t.model_dump() for t in rows]
