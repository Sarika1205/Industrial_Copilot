from __future__ import annotations

from pathlib import Path
from typing import Literal

import joblib
import numpy as np
import pandas as pd
from langchain_core.tools import tool
from sklearn.ensemble import IsolationForest

from copilot import config
from copilot.state import AnomalyReport, Reading

SIGNALS = ["temperature_c", "pressure_bar", "vibration_mm_s"]
LABELS = {"temperature_c": "temperature", "pressure_bar": "pressure", "vibration_mm_s": "vibration"}
UNITS = {"temperature_c": "C", "pressure_bar": "bar", "vibration_mm_s": "mm/s"}

TRAIN_DAYS = 10
ROLL = 12
STATUS_WINDOW = 36

Status = Literal["ok", "watch", "alarm"]


def load_readings() -> pd.DataFrame:
    df = pd.read_csv(config.TELEMETRY_CSV, parse_dates=["ts"])
    return df.sort_values(["asset_id", "ts"]).reset_index(drop=True)


def _features(df: pd.DataFrame, base: dict) -> pd.DataFrame:
    z = (df[SIGNALS] - base["mean"]) / base["std"]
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


def _normal_band(train: pd.DataFrame) -> dict[str, tuple[float, float]]:
    band = {}
    for s in SIGNALS:
        lo, hi = train[s].quantile([0.005, 0.995])
        digits = 0 if hi >= 20 else 1
        band[s] = (round(float(lo), digits), round(float(hi), digits))
    return band


def _fit_asset(g: pd.DataFrame) -> dict:
    train = g[g["ts"] < g["ts"].min() + pd.Timedelta(days=TRAIN_DAYS)]
    base = {"mean": train[SIGNALS].mean(), "std": train[SIGNALS].std().replace(0, 1.0)}
    model = IsolationForest(n_estimators=200, contamination=0.01, random_state=7)
    model.fit(_features(train, base))
    return {"model": model, "band": _normal_band(train), **base}


def train(df: pd.DataFrame | None = None) -> Path:
    df = load_readings() if df is None else df
    models = {
        asset: _fit_asset(g.sort_values("ts").reset_index(drop=True))
        for asset, g in df.groupby("asset_id")
    }
    config.MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(models, config.MODEL_PATH)
    return config.MODEL_PATH


def _models() -> dict:
    if not config.MODEL_PATH.exists():
        train()
    return joblib.load(config.MODEL_PATH)


def _scored(asset_id: str) -> tuple[pd.DataFrame, dict]:
    if asset_id not in config.ASSETS:
        raise ValueError(f"unknown asset {asset_id!r}; expected one of {sorted(config.ASSETS)}")
    entry = _models()[asset_id]
    df = load_readings()
    df = df[df["asset_id"] == asset_id].reset_index(drop=True)
    x = _features(df, entry)
    df["score"] = entry["model"].decision_function(x)
    df["flag"] = entry["model"].predict(x) == -1
    return df, entry


def recent(asset_id: str, n: int = 288) -> pd.DataFrame:
    df, _ = _scored(asset_id)
    return df.tail(n).reset_index(drop=True)


def status(asset_id: str) -> Status:
    flagged = int(recent(asset_id, STATUS_WINDOW)["flag"].sum())
    if flagged < 3:
        return "ok"
    return "watch" if flagged / STATUS_WINDOW < 0.3 else "alarm"


def _to_reading(row: pd.Series) -> Reading:
    return Reading(
        ts=row["ts"].isoformat(),
        asset_id=row["asset_id"],
        temperature_c=float(row["temperature_c"]),
        pressure_bar=float(row["pressure_bar"]),
        vibration_mm_s=float(row["vibration_mm_s"]),
    )


def _summarise(asset_id: str, window: int, hits: pd.DataFrame, signal: str, peak: float, band: tuple) -> str:
    lo, hi = band
    return (
        f"{asset_id}: {len(hits)} of {window} readings out of family, mostly {LABELS[signal]} "
        f"(peak {peak:.1f} {UNITS[signal]} vs {lo:g}-{hi:g} normal)"
    )


def detect(asset_id: str, window: int = 288) -> AnomalyReport:
    df, entry = _scored(asset_id)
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

    z = ((hits[SIGNALS] - entry["mean"]) / entry["std"]).abs()
    worst = str(z.max().idxmax())
    peak_row = hits.loc[z[worst].idxmax()]
    return AnomalyReport(
        asset_id=asset_id,
        window=len(tail),
        flagged_count=len(hits),
        flagged=[_to_reading(r) for _, r in hits.iterrows()],
        scores=[float(s) for s in hits["score"]],
        worst_signal=worst,
        summary=_summarise(asset_id, len(tail), hits, worst, float(peak_row[worst]), entry["band"][worst]),
    )


@tool
def detect_anomaly(asset_id: str, window: int = 288) -> str:
    """Check an asset's recent sensor telemetry for abnormal behaviour.

    Uses an unsupervised model trained on that asset's normal operation, so it
    catches combinations of temperature, pressure and vibration that are unusual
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
