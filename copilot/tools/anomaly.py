from __future__ import annotations

from pathlib import Path
from typing import Literal

import joblib
import numpy as np
import pandas as pd
from langchain_core.tools import tool
from sklearn.ensemble import IsolationForest

from copilot import config, library, telemetry_store
from copilot.state import AnomalyReport, Reading

TRAIN_DAYS = 10
ROLL = 12
STATUS_WINDOW = 36
MIN_ROWS = 200
CSV_SIGNALS = ["temperature_c", "pressure_bar", "vibration_mm_s"]

Status = Literal["ok", "watch", "alarm", "no_data"]
_cache: dict[str, dict] = {}


def load_readings() -> pd.DataFrame:
    df = pd.read_csv(config.TELEMETRY_CSV, parse_dates=["ts"])
    return df.sort_values(["asset_id", "ts"]).reset_index(drop=True)


def _sensors(asset_id: str) -> list[dict]:
    a = library.get_asset(asset_id)
    return a["sensors"] if a else []


def _data(asset_id: str, signals: list[str]) -> pd.DataFrame:
    parts = []
    if asset_id in config.ASSETS and config.TELEMETRY_CSV.exists():
        csv = load_readings()
        parts.append(csv[csv["asset_id"] == asset_id][["ts", *CSV_SIGNALS]])
    live = telemetry_store.frame(asset_id)
    if len(live):
        parts.append(live)
    if not parts:
        return pd.DataFrame(columns=["ts", "asset_id", *signals])
    df = pd.concat(parts, ignore_index=True).sort_values("ts").drop_duplicates("ts", keep="last")
    for s in signals:
        if s not in df:
            df[s] = np.nan
    df[signals] = df[signals].ffill().bfill()
    df = df.dropna(subset=signals) if signals else df
    df["asset_id"] = asset_id
    return df[["ts", "asset_id", *signals]].reset_index(drop=True)


def _features(df: pd.DataFrame, base: dict, signals: list[str]) -> pd.DataFrame:
    z = (df[signals] - base["mean"]) / base["std"]
    roll = z.rolling(ROLL, min_periods=1)
    return pd.concat(
        [
            z,
            roll.mean().add_suffix("_rmean"),
            roll.std().fillna(0).add_suffix("_rstd"),
            z.diff().fillna(0).add_suffix("_diff"),
        ],
        axis=1,
    )


def _fit_asset(g: pd.DataFrame, signals: list[str], csv_asset: bool) -> dict:
    if csv_asset:
        train = g[g["ts"] < g["ts"].min() + pd.Timedelta(days=TRAIN_DAYS)]
    else:
        train = g.iloc[: int(len(g) * 0.7)]
    base = {"mean": train[signals].mean(), "std": train[signals].std().replace(0, 1.0).fillna(1.0)}
    model = IsolationForest(n_estimators=200, contamination=0.01, random_state=7)
    model.fit(_features(train, base, signals))
    return {"model": model, "signals": signals, "rows": len(g), **base}


def _entry(asset_id: str) -> tuple[pd.DataFrame, dict | None]:
    signals = [s["key"] for s in _sensors(asset_id)]
    df = _data(asset_id, signals)
    if not signals or len(df) < MIN_ROWS:
        return df, None
    entry = _cache.get(asset_id)
    if entry is None and config.MODEL_PATH.exists():
        entry = _load().get(asset_id)
    if entry is None or entry.get("signals") != signals or len(df) >= 2 * entry.get("rows", 0):
        entry = _fit_asset(df, signals, asset_id in config.ASSETS)
        _save(asset_id, entry)
    _cache[asset_id] = entry
    return df, entry


def _load() -> dict:
    try:
        return joblib.load(config.MODEL_PATH)
    except Exception:
        return {}


def _save(asset_id: str, entry: dict) -> None:
    models = _load() if config.MODEL_PATH.exists() else {}
    models[asset_id] = entry
    config.MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(models, config.MODEL_PATH)


def train(df: pd.DataFrame | None = None) -> Path:
    for asset_id in config.ASSETS:
        _cache.pop(asset_id, None)
        data, _ = _entry(asset_id)
    return config.MODEL_PATH


def _scored(asset_id: str) -> tuple[pd.DataFrame, dict | None]:
    df, entry = _entry(asset_id)
    if entry is None:
        df["score"] = 0.0
        df["flag"] = False
        return df, None
    x = _features(df, entry, entry["signals"])
    df["score"] = entry["model"].decision_function(x)
    df["flag"] = entry["model"].predict(x) == -1
    return df, entry


def recent(asset_id: str, n: int = 288) -> pd.DataFrame:
    df, _ = _scored(asset_id)
    return df.tail(n).reset_index(drop=True)


def status(asset_id: str) -> Status:
    df, entry = _scored(asset_id)
    if entry is None:
        return "no_data"
    flagged = int(df.tail(STATUS_WINDOW)["flag"].sum())
    if flagged < 3:
        return "ok"
    return "watch" if flagged / STATUS_WINDOW < 0.3 else "alarm"


def _to_reading(row: pd.Series, signals: list[str]) -> Reading:
    return Reading(
        ts=row["ts"].isoformat(),
        asset_id=row["asset_id"],
        values={s: float(row[s]) for s in signals},
    )


def _summarise(asset_id: str, window: int, hits: pd.DataFrame, meta: dict, peak: float) -> str:
    return (
        f"{asset_id}: {len(hits)} of {window} readings out of family, mostly {meta['name'].lower()} "
        f"(peak {peak:.1f} {meta['unit']} vs {meta['lo']:g}-{meta['hi']:g} normal)"
    )


def detect(asset_id: str, window: int = 288) -> AnomalyReport:
    df, entry = _scored(asset_id)
    if entry is None:
        return AnomalyReport(asset_id=asset_id, window=0, flagged=[], scores=[], worst_signal="none",
                             summary=f"{asset_id}: not enough telemetry yet to judge")
    signals = entry["signals"]
    tail = df.tail(window)
    hits = tail[tail["flag"]]
    if hits.empty:
        return AnomalyReport(
            asset_id=asset_id,
            window=len(tail),
            flagged=[],
            scores=[],
            worst_signal="none",
            summary=f"{asset_id}: all {len(tail)} readings within the normal operating family",
        )

    z = ((hits[signals] - entry["mean"]) / entry["std"]).abs()
    worst = str(z.max().idxmax())
    peak_row = hits.loc[z[worst].idxmax()]
    meta = next(s for s in _sensors(asset_id) if s["key"] == worst)
    return AnomalyReport(
        asset_id=asset_id,
        window=len(tail),
        flagged_count=len(hits),
        flagged=[_to_reading(r, signals) for _, r in hits.iterrows()],
        scores=[float(s) for s in hits["score"]],
        worst_signal=worst,
        summary=_summarise(asset_id, len(tail), hits, meta, float(peak_row[worst])),
    )


@tool
def detect_anomaly(asset_id: str, window: int = 288) -> str:
    """Check an asset's recent sensor telemetry for abnormal behaviour.

    Uses an unsupervised model trained on that asset's normal operation, so it
    catches combinations of its sensor signals that are unusual
    even when no single value crosses a fixed limit. Call this when the user asks
    whether a machine is healthy, running hot, vibrating, or behaving oddly.

    Args:
        asset_id: Asset tag such as PRS-07, CMP-02, PMP-11 or CNV-04.
        window: How many of the latest 5-minute readings to examine (288 = 24 hours).

    Returns JSON with the summary line, the worst-affected signal, and up to the
    10 most abnormal readings.
    """
    report = detect(asset_id, window)
    order = np.argsort(report.scores)[:10]
    trimmed = report.model_copy(
        update={
            "flagged": [report.flagged[i] for i in order],
            "scores": [report.scores[i] for i in order],
        }
    )
    return trimmed.model_dump_json()
