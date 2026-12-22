"""Manual ingestion and semantic search over the plant's markdown documents."""

from __future__ import annotations

import re
from functools import lru_cache

import chromadb
from langchain_core.tools import tool

from copilot import config
from copilot.state import ManualHit

CHUNK_CHARS = 300
OVERLAP_CHARS = 80
SECTION_CAP = 1600  # chars of a section handed to the model per hit
_SKIP = re.compile(r"revision history|document control|change log", re.IGNORECASE)

_HEADING = re.compile(r"^(#{1,4})\s+(.+?)\s*$")
_ASSET = re.compile(r"\b([A-Z]{3}-\d{2})\b")
# Alarm codes, part numbers, isolation points: things embeddings blur together.
_CODE = re.compile(r"\b(?:[A-Z]{1,4}-)+[A-Z0-9]*\d[A-Z0-9-]*\b")


@lru_cache(maxsize=1)
def _embedder():
    if config.EMBED_BACKEND == "onnx":
        # Same all-MiniLM-L6-v2 weights through ONNX Runtime: no PyTorch, so the
        # demo fits a small CPU box. Vectors come back L2-normalised.
        from chromadb.utils.embedding_functions import ONNXMiniLM_L6_V2

        return ONNXMiniLM_L6_V2()
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(config.EMBED_MODEL)


@lru_cache(maxsize=1)
def _client() -> chromadb.ClientAPI:
    return chromadb.PersistentClient(path=str(config.CHROMA_DIR))


def _collection():
    return _client().get_or_create_collection(
        config.COLLECTION, metadata={"hnsw:space": "cosine"}
    )


def _embed(texts: list[str]) -> list[list[float]]:
    model = _embedder()
    if config.EMBED_BACKEND == "onnx":
        return [[float(x) for x in v] for v in model(texts)]
    return model.encode(texts, normalize_embeddings=True).tolist()


def _sections(markdown: str) -> list[tuple[str, str, str]]:
    """Split a document into (heading, breadcrumb, body). The breadcrumb is
    the title plus parent headings, which the embedder sees but the user doesn't."""
    out: list[tuple[str, str, list[str]]] = [("Preamble", "", [])]
    stack: list[tuple[int, str]] = []
    for line in markdown.splitlines():
        m = _HEADING.match(line)
        if not m:
            out[-1][2].append(line)
            continue
        level, title = len(m.group(1)), m.group(2)
        stack = [(lvl, t) for lvl, t in stack if lvl < level]
        crumb = " > ".join(t for _, t in stack)
        stack.append((level, title))
        out.append((title, crumb, []))
    return [(h, c, "\n".join(b).strip()) for h, c, b in out if "".join(b).strip()]


def _split(body: str) -> list[str]:
    """Pack lines into ~CHUNK_CHARS pieces, carrying a short tail into the next."""
    chunks: list[str] = []
    cur: list[str] = []
    size = 0
    for line in body.splitlines():
        if size + len(line) > CHUNK_CHARS and cur:
            chunks.append("\n".join(cur))
            tail: list[str] = []
            n = 0
            for prev in reversed(cur):
                if n + len(prev) > OVERLAP_CHARS:
                    break
                tail.insert(0, prev)
                n += len(prev)
            cur, size = tail, n
        cur.append(line)
        size += len(line) + 1
    if cur:
        chunks.append("\n".join(cur))
    return [c.strip() for c in chunks if c.strip()]


def _asset_of(name: str, text: str) -> str:
    """Equipment manuals carry their tag in the file name or title block.
    Plant-wide procedures get "" and match every asset filter."""
    known = config.ASSETS.keys() | config.OTHER_EQUIPMENT.keys()
    for source in (name.upper().replace("_", "-"), text[:400]):
        m = _ASSET.search(source)
        if m and m.group(1) in known:
            return m.group(1)
    return ""


def _file_chunks(path) -> tuple[list[str], list[str], list[dict]]:
    return _load_chunks([path])


def _load_chunks(paths=None) -> tuple[list[str], list[str], list[dict]]:
    ids, docs, metas = [], [], []
    for path in paths or sorted(config.MANUALS_DIR.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        asset = _asset_of(path.name, text)
        for heading, crumb, body in _sections(text):
            if _SKIP.search(heading):
                continue
            label = f"{crumb} > {heading}" if crumb else heading
            for piece in _split(body):
                ids.append(f"{path.stem}:{len(ids)}")
                docs.append(f"{label}\n{piece}")
                metas.append({"source": path.name, "section": heading, "asset_id": asset})
    return ids, docs, metas


def ingest(rebuild: bool = False) -> int:
    """Index every manual under MANUALS_DIR. Returns the number of chunks stored."""
    if rebuild and config.COLLECTION in [c.name if hasattr(c, "name") else c for c in _client().list_collections()]:
        _client().delete_collection(config.COLLECTION)
    ids, docs, metas = _load_chunks()
    if not docs:
        return 0
    _collection().upsert(
        ids=ids, documents=docs, metadatas=metas, embeddings=_embed(docs)
    )
    return len(ids)


def index_file(path, asset_id: str = "") -> int:
    """(Re)index one manual. Re-uploading a revision replaces the old chunks."""
    remove(path.name)
    ids, docs, metas = _file_chunks(path)
    if asset_id:
        for m in metas:
            m["asset_id"] = asset_id
    for i in range(0, len(docs), 256):
        _collection().upsert(ids=ids[i:i + 256], documents=docs[i:i + 256],
                             metadatas=metas[i:i + 256], embeddings=_embed(docs[i:i + 256]))
    _doc_sections.cache_clear()
    return len(ids)


def remove(source: str) -> None:
    _collection().delete(where={"source": source})


def catalogue() -> dict[str, dict]:
    """source -> {chunks, asset_id} for everything in the index."""
    out: dict[str, dict] = {}
    for meta in _collection().get(include=["metadatas"])["metadatas"]:
        entry = out.setdefault(meta["source"], {"chunks": 0, "asset_id": meta.get("asset_id", "")})
        entry["chunks"] += 1
    return out


def _query(col, vec: list[float], k: int, asset_id: str | None):
    where = {"asset_id": {"$in": [asset_id, ""]}} if asset_id else None
    return col.query(query_embeddings=[vec], n_results=k, where=where)


def _codes(query: str) -> list[str]:
    known = config.ASSETS.keys() | config.OTHER_EQUIPMENT.keys()
    return [c for c in _CODE.findall(query.upper()) if c not in known]


def _rows(res) -> list[tuple[str, str, dict, float]]:
    return list(zip(res["ids"][0], res["documents"][0], res["metadatas"][0], res["distances"][0]))


def search(query: str, k: int = 4, asset_id: str | None = None) -> list[ManualHit]:
    col = _collection()
    if col.count() == 0:
        ingest()
    vec = _embed([query])[0]

    exact = []
    for code in _codes(query):
        found = col.query(query_embeddings=[vec], n_results=k, where_document={"$contains": code})
        exact += _rows(found)

    semantic = _rows(_query(col, vec, k, asset_id))
    if asset_id:
        # The asset's own manual beats plant-wide guidance; keep one slot for the latter.
        own = _rows(col.query(query_embeddings=[vec], n_results=k - 1, where={"asset_id": asset_id}))
        semantic = own + semantic if own else _rows(_query(col, vec, k, None))

    seen: set[str] = set()
    hits = []
    for id_, doc, meta, dist in exact + semantic:
        if id_ in seen:
            continue
        seen.add(id_)
        body = doc.split("\n", 1)[1] if "\n" in doc else doc
        hits.append(
            ManualHit(
                text=body,
                source=meta["source"],
                section=meta.get("section", ""),
                score=round(1.0 - dist, 4),
            )
        )
    return hits[:k]


@tool
def search_manuals(query: str, asset_id: str | None = None) -> str:
    """Search the plant's technical manuals and lockout/tagout (LOTO) procedures.

    Use this for any question about how to isolate, service, inspect or
    troubleshoot a machine, its normal operating ranges, required PPE, or what a
    symptom such as high temperature, a pressure spike or excess vibration
    usually means. Pass asset_id (for example PRS-07, PMP-11, HPU-03, CRN-01)
    whenever the user names a specific machine; plant-wide procedures are
    always included. Returns the best matching passages, each tagged [file § section];
    cite those tags in your answer and never invent steps that are not listed.
    """
    hits = search(query, k=4, asset_id=asset_id or None)
    if not hits:
        return "No matching manual content found."
    blocks = []
    for h in dict(((h.source, h.section), h) for h in reversed(hits)).values():
        blocks.append(f"[{h.source} § {h.section}]\n{section_text(h.source, h.section) or h.text}")
    return "\n\n".join(reversed(blocks))


@lru_cache(maxsize=64)
def _doc_sections(source: str) -> dict[str, str]:
    text = (config.MANUALS_DIR / source).read_text(encoding="utf-8")
    return {heading: body for heading, _, body in _sections(text)}


def section_text(source: str, section: str) -> str:
    """Small-to-big: rank on chunks, but give the model the whole section,
    so a numbered procedure is never cut in half."""
    body = _doc_sections(source).get(section, "")
    return body if len(body) <= SECTION_CAP else body[:SECTION_CAP].rsplit("\n", 1)[0] + "\n[...]"
