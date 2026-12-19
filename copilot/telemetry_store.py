from __future__ import annotations

import sqlite3
import threading

import pandas as pd

from copilot import config

DB = config.TICKETS_DB.parent / "telemetry.db"
_lock = threading.Lock()


def _conn() -> sqlite3.Connection:
    DB.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB)
    con.execute("CREATE TABLE IF NOT EXISTS readings(ts TEXT, asset_id TEXT, sensor TEXT, value REAL)")
    con.execute("CREATE INDEX IF NOT EXISTS ix_readings ON readings(asset_id, ts)")
    return con


def insert(rows: list[tuple]) -> None:
    if not rows:
        return
    with _lock, _conn() as con:
        con.executemany("INSERT INTO readings VALUES (?,?,?,?)", rows)
    con.close()


def frame(asset_id: str) -> pd.DataFrame:
    with _lock:
        con = _conn()
        try:
            df = pd.read_sql_query("SELECT ts, sensor, value FROM readings WHERE asset_id=?", con, params=(asset_id,))
        finally:
            con.close()
    if df.empty:
        return pd.DataFrame(columns=["ts"])
    df["ts"] = pd.to_datetime(df["ts"], utc=True, format="ISO8601").dt.tz_localize(None)
    wide = df.pivot_table(index="ts", columns="sensor", values="value", aggfunc="mean").sort_index()
    wide = wide.resample("1min").mean().ffill()
    wide.columns.name = None
    return wide.reset_index()
