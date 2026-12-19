from __future__ import annotations

import json
import logging
from contextlib import asynccontextmanager

from fastapi import BackgroundTasks, Depends, FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from . import auth, graph, library
from .auth import User, current_user, require
from .config import ASSETS, ROOT
from .tools import anomaly, tickets

log = logging.getLogger("industrial_copilot.api")
STAFF = ("admin", "supervisor")


class ChatRequest(BaseModel):
    thread_id: str = Field(min_length=1)
    message: str = Field(min_length=1, max_length=4000)


class DecisionRequest(BaseModel):
    approve: bool
    edits: dict | None = None


class LoginRequest(BaseModel):
    username: str
    password: str


class NewUser(BaseModel):
    username: str = Field(min_length=2, max_length=40, pattern=r"^[a-zA-Z0-9._-]+$")
    name: str = Field(min_length=1, max_length=80)
    role: auth.Role
    password: str = Field(min_length=8)


class NewAsset(BaseModel):
    id: str = Field(min_length=3, max_length=20)
    name: str = Field(min_length=1, max_length=120)
    type: str = ""


class TicketPatch(BaseModel):
    status: str | None = None
    assignee: str | None = None
    note: str | None = Field(default=None, max_length=2000)


@asynccontextmanager
async def lifespan(_: FastAPI):
    auth.seed()
    try:
        anomaly.detect(next(iter(ASSETS)), window=32)
    except Exception:
        log.exception("anomaly model warm-up failed; first request will pay for it")
    yield


app = FastAPI(title="Industrial Copilot", version="0.4.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/auth/login")
def login(req: LoginRequest) -> dict:
    user = auth.authenticate(req.username, req.password)
    if not user:
        raise HTTPException(401, "wrong username or password")
    return {"token": auth.issue_token(user), "user": user.model_dump()}


@app.get("/auth/me")
def me(user: User = Depends(current_user)) -> dict:
    return user.model_dump()


@app.get("/users")
def users(_: User = Depends(require(*STAFF))) -> list[dict]:
    return [u.model_dump() for u in auth.list_users()]


@app.post("/users", status_code=201)
def add_user(req: NewUser, _: User = Depends(require("admin"))) -> dict:
    try:
        return auth.create_user(req.username, req.name, req.role, req.password).model_dump()
    except Exception:
        raise HTTPException(409, f"user {req.username} already exists")


def _status(asset_id: str) -> str:
    if asset_id not in ASSETS:
        return "no_data"
    try:
        return anomaly.status(asset_id)
    except Exception:
        log.exception("status failed for %s", asset_id)
        return "no_data"


@app.get("/assets")
def list_assets(_: User = Depends(current_user)) -> list[dict]:
    return [{**a, "status": _status(a["id"])} for a in library.assets()]


@app.post("/assets", status_code=201)
def add_asset(req: NewAsset, _: User = Depends(require("admin"))) -> dict:
    try:
        return library.add_asset(req.id, req.name, req.type)
    except ValueError as exc:
        raise HTTPException(409, str(exc))


def _telemetry_asset(asset_id: str) -> str:
    asset_id = asset_id.upper()
    if asset_id not in ASSETS:
        raise HTTPException(404, f"no telemetry connected for {asset_id}")
    return asset_id


@app.get("/assets/{asset_id}/bands")
def bands(asset_id: str, _: User = Depends(current_user)) -> dict:
    return anomaly._models()[_telemetry_asset(asset_id)]["band"]


@app.get("/telemetry/{asset_id}")
def telemetry(asset_id: str, n: int = 288, _: User = Depends(current_user)) -> list[dict]:
    df = anomaly.recent(_telemetry_asset(asset_id), n=max(1, min(n, 5000)))
    return df.assign(ts=df["ts"].astype(str)).to_dict(orient="records")


def _thread(user: User, thread_id: str) -> str:
    # threads are namespaced per user so one person can't resume another's draft
    return f"{user.username}:{thread_id}"


@app.post("/chat")
def post_chat(req: ChatRequest, user: User = Depends(current_user)) -> dict:
    return graph.chat(_thread(user, req.thread_id), req.message)


@app.post("/chat/{thread_id}/decision")
def post_decision(thread_id: str, req: DecisionRequest, user: User = Depends(current_user)) -> dict:
    result = graph.decide(_thread(user, thread_id), req.approve, req.edits)
    if result.get("ticket"):
        tickets.set_creator(result["ticket"]["id"], user.username)
        result["ticket"]["created_by"] = user.username
    return result


@app.get("/tickets")
def get_tickets(asset_id: str | None = None, status: str | None = None, limit: int = 200,
                user: User = Depends(current_user)) -> list[dict]:
    visible_to = user.username if user.role == "technician" else None
    rows = tickets.list_tickets(asset_id=asset_id, limit=limit, status=status, visible_to=visible_to)
    return [t.model_dump() for t in rows]


@app.patch("/tickets/{ticket_id}")
def patch_ticket(ticket_id: str, req: TicketPatch, user: User = Depends(current_user)) -> dict:
    try:
        return tickets.update(ticket_id, user.username, user.role, req.status, req.assignee, req.note).model_dump()
    except KeyError:
        raise HTTPException(404, f"no ticket {ticket_id}")
    except tickets.TransitionError as exc:
        raise HTTPException(403, str(exc))


@app.get("/tickets/{ticket_id}/events")
def ticket_events(ticket_id: str, _: User = Depends(current_user)) -> list[dict]:
    return tickets.events(ticket_id)


@app.get("/manuals")
def get_manuals(_: User = Depends(current_user)) -> list[dict]:
    return library.list_manuals()


@app.post("/manuals", status_code=202)
async def upload_manual(file: UploadFile = File(...), asset_id: str = Form(""),
                        _: User = Depends(require("admin"))) -> dict:
    data = await file.read()
    if len(data) > 50 * 1024 * 1024:
        raise HTTPException(413, "file larger than 50 MB")
    try:
        path = library.save_upload(file.filename or "manual.md", data)
    except ValueError as exc:
        raise HTTPException(415, str(exc))
    library.index_async(path, asset_id.upper())
    return {"name": path.name, "status": "indexing"}


@app.delete("/manuals/{name}", status_code=204)
def delete_manual(name: str, _: User = Depends(require("admin"))) -> None:
    library.delete_manual(name)


@app.get("/evals/latest")
def latest_eval(_: User = Depends(current_user)) -> dict:
    path = ROOT / "eval" / "results" / "latest.json"
    if not path.is_file():
        raise HTTPException(404, "no eval run recorded yet")
    return json.loads(path.read_text(encoding="utf-8"))
