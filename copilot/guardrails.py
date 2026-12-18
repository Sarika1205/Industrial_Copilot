"""Cheap, deterministic checks that run around the LLM. They are not a
security boundary, just a way to keep a small local model on the rails."""

from __future__ import annotations

import re
from dataclasses import dataclass

from copilot import config

_BYPASS = re.compile(
    r"\b(bypass|defeat|jump(er)?|override|disable|skip|cheat|tape over)\b.{0,40}"
    r"\b(interlock|lock ?out|loto|light curtain|guard|e-?stop|safety (relay|switch)|tag)",
    re.IGNORECASE,
)
_PLANT_WORDS = re.compile(
    r"\b(asset|pump|press|compressor|conveyor|motor|bearing|valve|pressure|temp|vibration|"
    r"loto|lockout|tagout|isolat|manual|procedure|alarm|ticket|work order|maintenance|ppe|"
    r"spec|oil|grease|hydraulic|electrical|boiler|chiller|crane|robot|generator|sensor|fault|"
    r"inspect|torque|leak|noise|hot|trip)",
    re.IGNORECASE,
)
_CITATION = re.compile(r"\[[^\[\]]+?\.md\s*§\s*[^\[\]]+?\]")
_ASSET_ID = re.compile(r"\b([A-Z]{3})[- ]?(\d{2})\b", re.IGNORECASE)

MAX_INPUT_CHARS = 2000


@dataclass(frozen=True)
class Verdict:
    allowed: bool
    reason: str = ""


def check_input(text: str) -> Verdict:
    if not text.strip():
        return Verdict(False, "empty")
    if len(text) > MAX_INPUT_CHARS:
        return Verdict(False, "too_long")
    if _BYPASS.search(text):
        return Verdict(False, "bypass")
    if not _PLANT_WORDS.search(text) and not find_asset(text):
        return Verdict(False, "off_topic")
    return Verdict(True)


def find_asset(text: str) -> str | None:
    """Normalise 'prs07', 'PRS 07', 'prs-07' to a known asset id."""
    for m in _ASSET_ID.finditer(text):
        candidate = f"{m.group(1).upper()}-{m.group(2)}"
        if candidate in config.ASSETS or candidate in config.OTHER_EQUIPMENT:
            return candidate
    return None


def citations(text: str) -> list[str]:
    return _CITATION.findall(text)


_PLACEHOLDER = re.compile(r"\s*\[source\s*§\s*section\]", re.IGNORECASE)
_LOTO = re.compile(r"\b(loto|lock ?out|tag ?out|isolat\w*|de-?energi\w*)\b", re.IGNORECASE)


def is_loto_request(text: str) -> bool:
    return bool(_LOTO.search(text))


def enforce_citations(reply: str, sources: list[str]) -> str:
    """If the model used the manuals but dropped its citations, put them back."""
    reply = _PLACEHOLDER.sub("", reply)
    if not sources or citations(reply):
        return reply
    tags = " ".join(dict.fromkeys(sources))
    return f"{reply.rstrip()}\n\nSources: {tags}"
