"""Telemetry sources: simulator, MQTT, OPC UA, and HTTP push."""

from __future__ import annotations

import json
import logging
import random
import threading
import time
import uuid
from datetime import datetime, timezone

from copilot import config, library, telemetry_store

log = logging.getLogger("industrial_copilot.integrations")
FILE = config.TICKETS_DB.parent / "integrations.json"
KINDS = {"simulator", "mqtt", "opcua", "http"}

_lock = threading.RLock()
_stops: dict[str, threading.Event] = {}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _load() -> list[dict]:
    return json.loads(FILE.read_text(encoding="utf-8")) if FILE.exists() else []


def _save(items: list[dict]) -> None:
    FILE.parent.mkdir(parents=True, exist_ok=True)
    FILE.write_text(json.dumps(items, indent=2), encoding="utf-8")


def _patch(iid: str, **fields) -> None:
    with _lock:
        items = _load()
        for it in items:
            if it["id"] == iid:
                it.update(fields)
        _save(items)


def _store(iid: str, rows: list[tuple]) -> None:
    telemetry_store.insert(rows)
    _patch(iid, status="running", last_seen=_now(), error="")


def _bounds(asset_id: str, sensor: str) -> tuple[float, float]:
    a = library.get_asset(asset_id)
    s = next((x for x in (a or {}).get("sensors", []) if x["key"] == sensor), None)
    return (float(s["lo"]), float(s["hi"])) if s else (0.0, 100.0)


def _simulator(it: dict, stop: threading.Event) -> None:
    state: dict[tuple, float] = {}
    while not stop.wait(5):
        rows, ts = [], _now()
        for m in it["mapping"]:
            key = (m["asset_id"], m["sensor"])
            lo, hi = _bounds(*key)
            span = hi - lo
            v = state.get(key, (lo + hi) / 2)
            v = min(max(v + random.gauss(0, span * 0.03), lo + span * 0.05), hi - span * 0.05)
            state[key] = v
            out = v + span * random.uniform(0.3, 0.6) if random.random() < 0.01 else v
            rows.append((ts, m["asset_id"], m["sensor"], round(out, 3)))
        _store(it["id"], rows)


def _parse(payload: bytes) -> float | None:
    try:
        data = json.loads(payload)
        return float(data["value"] if isinstance(data, dict) else data)
    except (ValueError, KeyError, TypeError):
        return None


def _mqtt_client(cfg: dict, on_message=None):
    import paho.mqtt.client as mqtt

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_message = on_message
    client.connect(cfg["host"], int(cfg.get("port", 1883)), 10)
    return client


def _mqtt(it: dict, stop: threading.Event) -> None:
    cfg = it["config"]
    prefix = cfg.get("topic_prefix", "").rstrip("/")
    tags = {m["tag"]: m for m in it["mapping"]}

    def on_message(_c, _u, msg) -> None:
        m = tags.get(msg.topic[len(prefix):].lstrip("/"))
        v = _parse(msg.payload)
        if m and v is not None:
            _store(it["id"], [(_now(), m["asset_id"], m["sensor"], v)])

    while not stop.is_set():
        try:
            client = _mqtt_client(cfg, on_message)
            client.subscribe(f"{prefix}/#")
            client.loop_start()
            _patch(it["id"], status="running", error="")
            stop.wait()
            client.loop_stop()
            client.disconnect()
        except Exception as exc:
            _patch(it["id"], status="error", error=str(exc)[:200])
            stop.wait(10)


def _opcua(it: dict, stop: threading.Event) -> None:
    from asyncua.sync import Client

    cfg = it["config"]
    while not stop.is_set():
        try:
            with Client(cfg["endpoint"]) as client:
                nodes = [(m, client.get_node(m["tag"])) for m in it["mapping"]]
                while not stop.is_set():
                    ts = _now()
                    rows = [(ts, m["asset_id"], m["sensor"], float(n.read_value())) for m, n in nodes]
                    _store(it["id"], rows)
                    stop.wait(float(cfg.get("interval_s", 5)))
        except Exception as exc:
            _patch(it["id"], status="error", error=str(exc)[:200])
            stop.wait(10)


_RUNNERS = {"simulator": _simulator, "mqtt": _mqtt, "opcua": _opcua}


def stop(iid: str) -> None:
    with _lock:
        ev = _stops.pop(iid, None)
    if ev:
        ev.set()


def start(it: dict) -> None:
    stop(it["id"])
    runner = _RUNNERS.get(it["kind"])
    if not it["enabled"] or runner is None:
        if it["kind"] == "http":
            _patch(it["id"], status="listening" if it["enabled"] else "stopped")
        else:
            _patch(it["id"], status="stopped")
        return
    ev = threading.Event()
    with _lock:
        _stops[it["id"]] = ev
    _patch(it["id"], status="starting", error="")

    def run() -> None:
        try:
            runner(it, ev)
        except Exception as exc:
            log.exception("integration %s crashed", it["id"])
            _patch(it["id"], status="error", error=str(exc)[:200])

    threading.Thread(target=run, daemon=True, name=f"integration-{it['id']}").start()


def start_all() -> None:
    for it in _load():
        start(it)


def list_all() -> list[dict]:
    return _load()


def create(body: dict) -> dict:
    if body["kind"] not in KINDS:
        raise ValueError(f"unknown kind {body['kind']}")
    it = {"id": uuid.uuid4().hex[:8], "status": "stopped", "last_seen": None, "error": "", **body}
    with _lock:
        _save([*_load(), it])
    start(it)
    return next(i for i in _load() if i["id"] == it["id"])


def update(iid: str, body: dict) -> dict:
    with _lock:
        items = _load()
        it = next((i for i in items if i["id"] == iid), None)
        if it is None:
            raise KeyError(iid)
        it.update({k: v for k, v in body.items() if k not in ("id", "status", "last_seen", "error")})
        _save(items)
    start(it)
    return next(i for i in _load() if i["id"] == iid)


def delete(iid: str) -> None:
    stop(iid)
    with _lock:
        _save([i for i in _load() if i["id"] != iid])


def test(iid: str) -> dict:
    it = next((i for i in _load() if i["id"] == iid), None)
    if it is None:
        raise KeyError(iid)
    try:
        if it["kind"] == "mqtt":
            client = _mqtt_client(it["config"])
            client.disconnect()
        elif it["kind"] == "opcua":
            from asyncua.sync import Client

            with Client(it["config"]["endpoint"], timeout=5):
                pass
    except Exception as exc:
        return {"ok": False, "message": str(exc)[:200]}
    return {"ok": True, "message": "connected" if it["kind"] in ("mqtt", "opcua") else "nothing to connect for this kind"}


def ingest(readings: list[dict]) -> int:
    rows = []
    for r in readings:
        ts = r.get("ts") or _now()
        rows.append((str(ts), str(r["asset_id"]).upper(), r["sensor"], float(r["value"])))
    telemetry_store.insert(rows)
    with _lock:
        items = _load()
        for it in items:
            if it["kind"] == "http" and it["enabled"]:
                it.update(status="listening", last_seen=_now(), error="")
        _save(items)
    return len(rows)
