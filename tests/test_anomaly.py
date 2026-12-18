import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def _load_generator():
    spec = importlib.util.spec_from_file_location("make_telemetry", ROOT / "scripts" / "make_telemetry.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def anomaly(tmp_path_factory):
    from copilot import config
    from copilot.tools import anomaly as an

    tmp = tmp_path_factory.mktemp("telemetry")
    csv = tmp / "readings.csv"
    model = tmp / "iforest.joblib"

    mp = pytest.MonkeyPatch()
    mp.setattr(config, "TELEMETRY_CSV", csv)
    mp.setattr(config, "MODEL_PATH", model)
    _load_generator().main()

    an.train()
    yield an
    mp.undo()


def test_hydraulic_press_overheats(anomaly):
    rep = anomaly.detect("PRS-07")
    assert anomaly.status("PRS-07") in ("watch", "alarm")
    assert rep.worst_signal == "temperature_c"
    assert "PRS-07" in rep.summary


def test_conveyor_mostly_ok(anomaly):
    # CNV-04 only has one brief jam; outside it the asset should look normal.
    assert anomaly.status("CNV-04") in ("ok", "watch")


def test_pump_bearing_wear_shows_in_vibration(anomaly):
    rep = anomaly.detect("PMP-11")
    assert rep.flagged
    assert rep.worst_signal == "vibration_mm_s"
    assert len(rep.scores) == len(rep.flagged)
