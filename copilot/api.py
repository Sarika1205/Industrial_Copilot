from __future__ import annotations

import json
import logging
import os
from contextlib import asynccontextmanager

from fastapi import BackgroundTasks, Depends, FastAPI, File, Form, Header, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from . import auth, graph, integrations, library
from .auth import User, current_user, require
from .config import ROOT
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


class Sensor(BaseModel):
    key: str = Field(min_length=1, max_length=60)
    name: str = Field(min_length=1, max_length=60)
    unit: str = ""
    lo: float
    hi: float


class Mapping(BaseModel):
    tag: str
    asset_id: str
    sensor: str


class IntegrationBody(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    kind: str
    config: dict = {}
    mapping: list[Mapping] = []
    enabled: bool = True


class IntegrationPatch(BaseModel):
    name: str | None = None
    config: dict | None = None
    mapping: list[Mapping] | None = None
    enabled: bool | None = None


class IngestReading(BaseModel):
    ts: str | None = None
    asset_id: str
    sensor: str
    value: float


class IngestBody(BaseModel):
    readings: list[IngestReading]


class TicketPatch(BaseModel):
    status: str | None = None
    assignee: str | None = None
    note: str | None = Field(default=None, max_length=2000)


@asynccontextmanager
async def lifespan(_: FastAPI):
    auth.seed()
    try:
        integrations.start_all()
    except Exception:
        log.exception("could not start integrations")
    yield


app = FastAPI(title="Industrial Copilot", version="0.4.0", lifespan=lifespan)
from .streaming import router as _stream_router  # noqa: E402
app.include_router(_stream_router)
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


def _asset(asset_id: str) -> dict:
    asset = library.get_asset(asset_id)
    if not asset:
        raise HTTPException(404, f"unknown asset {asset_id.upper()}")
    return asset


@app.put("/assets/{asset_id}/sensors")
def put_sensors(asset_id: str, sensors: list[Sensor], _: User = Depends(require("admin"))) -> list[dict]:
    _asset(asset_id)
    keys = [s.key for s in sensors]
    if len(set(keys)) != len(keys):
        raise HTTPException(422, "sensor keys must be unique")
    return library.set_sensors(asset_id, [s.model_dump() for s in sensors])


@app.get("/assets/{asset_id}/bands")
def bands(asset_id: str, _: User = Depends(current_user)) -> dict:
    return {s["key"]: [s["lo"], s["hi"]] for s in _asset(asset_id)["sensors"]}


@app.get("/telemetry/{asset_id}")
def telemetry(asset_id: str, n: int = 288, _: User = Depends(current_user)) -> list[dict]:
    asset = _asset(asset_id)
    df = anomaly.recent(asset["id"], n=max(1, min(n, 5000)))
    if df.empty:
        raise HTTPException(404, f"no telemetry connected for {asset['id']}")
    return df.assign(ts=df["ts"].astype(str)).to_dict(orient="records")


@app.get("/integrations")
def get_integrations(_: User = Depends(require("admin"))) -> list[dict]:
    return integrations.list_all()


def _no_outbound_in_demo() -> None:
    """The public demo shares its admin login, so it must not open connections to
    hosts a visitor chooses (MQTT brokers, OPC UA servers)."""
    if os.getenv("IC_PUBLIC_DEMO"):
        raise HTTPException(403, "Connecting live sensors is turned off in the public demo.")


@app.post("/integrations", status_code=201)
def add_integration(req: IntegrationBody, _: User = Depends(require("admin"))) -> dict:
    _no_outbound_in_demo()
    try:
        return integrations.create(req.model_dump())
    except ValueError as exc:
        raise HTTPException(422, str(exc))


@app.put("/integrations/{iid}")
def put_integration(iid: str, req: IntegrationPatch, _: User = Depends(require("admin"))) -> dict:
    _no_outbound_in_demo()
    try:
        return integrations.update(iid, req.model_dump(exclude_none=True))
    except KeyError:
        raise HTTPException(404, f"no integration {iid}")


@app.delete("/integrations/{iid}", status_code=204)
def del_integration(iid: str, _: User = Depends(require("admin"))) -> None:
    integrations.delete(iid)


@app.post("/integrations/{iid}/test")
def test_integration(iid: str, _: User = Depends(require("admin"))) -> dict:
    _no_outbound_in_demo()
    try:
        return integrations.test(iid)
    except KeyError:
        raise HTTPException(404, f"no integration {iid}")


@app.post("/ingest")
def ingest(req: IngestBody, x_ingest_key: str = Header("")) -> dict:
    if x_ingest_key != os.getenv("IC_INGEST_KEY", "change-me"):
        raise HTTPException(401, "bad ingest key")
    return {"accepted": integrations.ingest([r.model_dump() for r in req.readings])}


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
