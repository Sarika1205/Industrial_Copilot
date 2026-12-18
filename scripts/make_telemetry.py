import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from copilot import config  # noqa: E402

DAYS = 14
STEP_MIN = 5
PER_DAY = 24 * 60 // STEP_MIN
N = DAYS * PER_DAY
START = pd.Timestamp("2025-03-05 00:00")  # a Wednesday, so the weekends fall mid-series

# (lo, hi) per signal: temperature_c, pressure_bar, vibration_mm_s
RANGES = {
    "PRS-07": ((40, 55), (180, 210), (1.5, 3.5)),
    "CMP-02": ((70, 90), (7, 9.5), (2, 4.5)),
    "PMP-11": ((25, 40), (3, 5), (1, 2.8)),
    "CNV-04": ((30, 50), (0.5, 1.5), (2, 5)),
}


def load_profile(ts: pd.DatetimeIndex) -> np.ndarray:
    hour = ts.hour.to_numpy() + ts.minute.to_numpy() / 60
    up = 1 / (1 + np.exp(-(hour - 6.0) * 2.5))
    down = 1 / (1 + np.exp((hour - 22.0) * 2.5))
    day = 0.2 + 0.8 * up * down
    weekend = ts.day_of_week.to_numpy() >= 5
    return np.where(weekend, 0.2 + 0.4 * (day - 0.2), day)


def ar1(rng: np.random.Generator, n: int, phi: float, sigma: float) -> np.ndarray:
    out = np.zeros(n)
    eps = rng.normal(0, sigma, n)
    for i in range(1, n):
        out[i] = phi * out[i - 1] + eps[i]
    return out


def healthy(rng: np.random.Generator, asset: str, load: np.ndarray) -> np.ndarray:
    (t_lo, t_hi), (p_lo, p_hi), (v_lo, v_hi) = RANGES[asset]
    thermal = ar1(rng, N, 0.98, 0.012)
    # temperature lags load a little: it's thermal mass, not a switch
    lagged = pd.Series(load).ewm(span=18).mean().to_numpy()
    t_frac = 0.2 + 0.5 * lagged + thermal
    v_frac = 0.12 + 0.35 * load + 0.4 * (t_frac - 0.45) + rng.normal(0, 0.035, N)
    p_frac = 0.45 + 0.12 * load + ar1(rng, N, 0.9, 0.012) + rng.normal(0, 0.012, N)
    t_frac += rng.normal(0, 0.012, N)
    return np.column_stack([
        t_lo + (t_hi - t_lo) * t_frac,
        p_lo + (p_hi - p_lo) * p_frac,
        v_lo + (v_hi - v_lo) * v_frac,
    ])


def press_overheat(x: np.ndarray) -> None:
    start = N - int(2.6 * PER_DAY)
    k = np.arange(N - start)
    ramp = (k / k[-1]) ** 1.6
    x[start:, 0] += 17 * ramp
    x[start:, 2] += 0.5 * ramp
    x[start:, 1] -= 2.5 * ramp


def compressor_spikes(rng: np.random.Generator, x: np.ndarray) -> None:
    lo = N - 2 * PER_DAY
    starts = np.sort(rng.choice(np.arange(lo, N - 3), size=22, replace=False))
    for s in starts:
        width = int(rng.integers(1, 4))
        x[s:s + width, 1] += rng.uniform(1.6, 3.2)
        x[s:s + width, 2] += rng.uniform(0.4, 1.0)
    for s in rng.choice(np.arange(PER_DAY * 9, lo), size=2, replace=False):
        x[s, 1] += 1.8


def pump_bearing_wear(rng: np.random.Generator, x: np.ndarray) -> None:
    start = N - int(2.2 * PER_DAY)
    k = np.arange(N - start)
    growth = np.expm1(1.6 * k / k[-1]) / np.expm1(1.6)
    base = x[start:, 2]
    # 1x and 2x shaft-frequency content shows up as a growing, beating oscillation
    fundamental = np.sin(2 * np.pi * k / 7.3 + rng.uniform(0, 6))
    harmonic = 0.5 * np.sin(2 * np.pi * k / 3.6 + rng.uniform(0, 6))
    x[start:, 2] = base * (1 + 1.1 * growth) + 1.1 * growth * (fundamental + harmonic)
    x[start:, 0] += 5 * growth


def conveyor_jam(x: np.ndarray) -> None:
    s = N - int(0.7 * PER_DAY)
    x[s:s + 6, 2] *= 3.0
    x[s:s + 6, 0] += np.linspace(4, 13, 6)
    x[s:s + 6, 1] += 0.6


def build_asset(rng: np.random.Generator, asset: str, ts: pd.DatetimeIndex) -> pd.DataFrame:
    x = healthy(rng, asset, load_profile(ts))
    if asset == "PRS-07":
        press_overheat(x)
    elif asset == "CMP-02":
        compressor_spikes(rng, x)
    elif asset == "PMP-11":
        pump_bearing_wear(rng, x)
    else:
        conveyor_jam(x)
    return pd.DataFrame({
        "ts": ts,
        "asset_id": asset,
        "temperature_c": x[:, 0].round(2),
        "pressure_bar": x[:, 1].round(2),
        "vibration_mm_s": np.clip(x[:, 2], 0.05, None).round(3),
    })


def main() -> None:
    rng = np.random.default_rng(7)
    ts = pd.date_range(START, periods=N, freq=f"{STEP_MIN}min")
    frames = [build_asset(rng, a, ts) for a in config.ASSETS]
    out = pd.concat(frames, ignore_index=True)
    config.TELEMETRY_CSV.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(config.TELEMETRY_CSV, index=False)
    print(f"wrote {len(out)} rows to {config.TELEMETRY_CSV}")


if __name__ == "__main__":
    main()
