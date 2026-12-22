"""Runtime settings. Everything is overridable through env vars so the same
image works on a laptop and on the plant's edge box."""

from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _env(key: str, default: str) -> str:
    return os.getenv(key, default)


DATA_DIR = Path(_env("FN_DATA_DIR", str(ROOT / "data")))
MANUALS_DIR = DATA_DIR / "manuals"
TELEMETRY_CSV = DATA_DIR / "telemetry" / "readings.csv"
CHROMA_DIR = Path(_env("FN_CHROMA_DIR", str(ROOT / ".chroma")))
TICKETS_DB = Path(_env("FN_TICKETS_DB", str(ROOT / ".state" / "tickets.db")))
CHECKPOINT_DB = Path(_env("FN_CHECKPOINT_DB", str(ROOT / ".state" / "graph.db")))
MODEL_PATH = Path(_env("FN_MODEL_PATH", str(ROOT / ".state" / "iforest.joblib")))

OLLAMA_URL = _env("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = _env("OLLAMA_MODEL", "llama3.2:3b")
# Optional hosted model (OpenAI-compatible API). Empty LLM_BASE_URL means use Ollama.
LLM_BASE_URL = _env("LLM_BASE_URL", "")
LLM_API_KEY = _env("LLM_API_KEY", "")
LLM_MODEL = _env("LLM_MODEL", "openai/gpt-oss-120b")
EMBED_MODEL = _env("FN_EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
# "st" = sentence-transformers (PyTorch); "onnx" = the same model via ONNX Runtime.
EMBED_BACKEND = _env("FN_EMBED_BACKEND", "st")

COLLECTION = "manuals"
API_URL = _env("FN_API_URL", "http://localhost:8000")

for p in (TICKETS_DB.parent, CHROMA_DIR):
    p.mkdir(parents=True, exist_ok=True)

# The demo plant. Ids show up in manuals, telemetry and tickets, so keep them in sync.
ASSETS = {
    "PRS-07": "Hydraulic press, line 7",
    "CMP-02": "Rotary screw air compressor 2",
    "PMP-11": "Coolant recirculation pump 11",
    "CNV-04": "Conveyor drive, packing hall 4",
}

# Documented in the manuals but not wired to telemetry yet.
OTHER_EQUIPMENT = {
    "HPU-03": "Hydraulic power unit, press lines 5-8",
    "CNC-05": "5-axis machining center",
    "BLR-01": "Fire-tube steam boiler",
    "CHL-02": "Process chiller",
    "AHU-06": "Paint shop air handler",
    "RBT-09": "Robotic MIG welding cell",
    "CRN-01": "10 t overhead crane",
    "GEN-01": "Standby diesel generator",
}
