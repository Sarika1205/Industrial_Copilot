# Telemetry

`readings.csv` is synthetic: 14 days at 5-minute intervals for four assets, starting Wednesday 2025-03-05 00:00. Regenerate it with `python scripts/make_telemetry.py` (numpy seed 7).

Columns: `ts, asset_id, temperature_c, pressure_bar, vibration_mm_s`.

Healthy behaviour: load is higher 06:00-22:00 and drops on the weekend; temperature follows load with a lag, and vibration tracks temperature and load, plus sensor noise.

Injected faults, all in the final two to three days:

| Asset  | Fault | Signature |
|--------|-------|-----------|
| PRS-07 | Hydraulic oil overheating | Slow accelerating temperature ramp (up to about +17 C over ~2.6 days), slight vibration rise, small pressure sag |
| CMP-02 | Intermittent pressure spikes | About 22 short (5-15 min) pressure excursions of +1.6 to +3.2 bar in the last 2 days, a couple earlier |
| PMP-11 | Bearing wear | Vibration grows exponentially from ~2.2 days out, with 1x and 2x oscillation content and a mild temperature rise |
| CNV-04 | Healthy, one jam | A single 30-minute event about 17 hours before the end: vibration x3, temperature +4 to +13 C, pressure +0.6 bar |

The anomaly model trains on the first 10 days only, so every fault lands outside its training data.
