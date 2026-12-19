"""Manual uploads and the asset register."""

from __future__ import annotations

import json
import re
import threading
from datetime import datetime, timezone
from pathlib import Path

from copilot import config
from copilot.tools import manuals

ASSETS_FILE = config.TICKETS_DB.parent / "assets.json"
ALLOWED = {".pdf", ".md", ".txt"}

_status: dict[str, dict] = {}
_lock = threading.Lock()


def _slug(name: str) -> str:
    stem = re.sub(r"[^a-z0-9]+", "-", Path(name).stem.lower()).strip("-")
    return f"{stem or 'manual'}.md"


def _pdf_to_markdown(data: bytes, title: str) -> str:
    from io import BytesIO

    from pypdf import PdfReader

    pages = PdfReader(BytesIO(data)).pages
    body = "\n\n".join(f"## Page {i}\n\n{(p.extract_text() or '').strip()}" for i, p in enumerate(pages, 1))
    return f"# {title}\n\n{body}\n"


def save_upload(filename: str, data: bytes) -> Path:
    ext = Path(filename).suffix.lower()
    if ext not in ALLOWED:
        raise ValueError(f"unsupported file type {ext}; use PDF, Markdown or text")
    title = Path(filename).stem.replace("_", " ")
    text = _pdf_to_markdown(data, title) if ext == ".pdf" else data.decode("utf-8", errors="replace")
    if ext == ".txt":
        text = f"# {title}\n\n{text}"
    path = config.MANUALS_DIR / _slug(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def index_async(path: Path, asset_id: str = "") -> None:
    _status[path.name] = {"status": "indexing", "uploaded_at": _now(), "asset_id": asset_id}

    def run() -> None:
        try:
            with _lock:
                n = manuals.index_file(path, asset_id)
            _status[path.name].update(status="indexed", chunks=n)
        except Exception as exc:  # surfaced in the library table
            _status[path.name].update(status="failed", error=str(exc)[:200])

    threading.Thread(target=run, daemon=True).start()


def list_manuals() -> list[dict]:
    indexed = manuals.catalogue()
    names = sorted({*indexed, *_status})
    out = []
    for name in names:
        st = _status.get(name, {})
        path = config.MANUALS_DIR / name
        out.append({
            "name": name,
            "asset_id": st.get("asset_id") or indexed.get(name, {}).get("asset_id", ""),
            "chunks": indexed.get(name, {}).get("chunks", st.get("chunks", 0)),
            "status": st.get("status", "indexed"),
            "uploaded_at": st.get("uploaded_at") or (_mtime(path) if path.exists() else ""),
        })
    return out


def delete_manual(name: str) -> None:
    manuals.remove(name)
    (config.MANUALS_DIR / name).unlink(missing_ok=True)
    _status.pop(name, None)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _mtime(path: Path) -> str:
    return datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).isoformat(timespec="seconds")


def assets() -> list[dict]:
    if ASSETS_FILE.exists():
        return json.loads(ASSETS_FILE.read_text(encoding="utf-8"))
    seeded = [{"id": k, "name": v, "type": _guess_type(v)} for k, v in
              {**config.ASSETS, **config.OTHER_EQUIPMENT}.items()]
    _write_assets(seeded)
    return seeded


def add_asset(asset_id: str, name: str, type_: str) -> dict:
    items = assets()
    asset_id = asset_id.upper().strip()
    if any(a["id"] == asset_id for a in items):
        raise ValueError(f"{asset_id} already exists")
    item = {"id": asset_id, "name": name.strip(), "type": type_.strip() or "General"}
    _write_assets([*items, item])
    return item


def _write_assets(items: list[dict]) -> None:
    ASSETS_FILE.parent.mkdir(parents=True, exist_ok=True)
    ASSETS_FILE.write_text(json.dumps(items, indent=2), encoding="utf-8")


def _guess_type(name: str) -> str:
    for word, kind in [("compressor", "Compressor"), ("hydraulic power", "Hydraulics"), ("press", "Press"),
                       ("pump", "Pump"), ("conveyor", "Conveyor"), ("boiler", "Boiler"),
                       ("chiller", "HVAC"), ("air hand", "HVAC"), ("crane", "Lifting"),
                       ("weld", "Robotics"), ("generator", "Power"), ("machining", "CNC")]:
        if word in name.lower():
            return kind
    return "General"
