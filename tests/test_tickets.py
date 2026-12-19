import pytest

from copilot import config
from copilot.state import TicketDraft
from copilot.tools import tickets


@pytest.fixture(autouse=True)
def tmp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "TICKETS_DB", tmp_path / "tickets.db")


def draft(asset: str = "PRS-07", **kw) -> TicketDraft:
    return TicketDraft(
        asset_id=asset,
        title="Hydraulic pressure drift",
        description="Pressure oscillating outside band.",
        **kw,
    )


def test_round_trip_preserves_fields():
    created = tickets.create(
        draft(priority="P1", loto_required=False, evidence=["[press.md § Relief valve]"])
    )
    (stored,) = tickets.list_tickets()
    assert stored == created
    assert stored.priority == "P1"
    assert stored.loto_required is False
    assert stored.evidence == ["[press.md § Relief valve]"]
    assert stored.status == "submitted"


def test_list_filters_by_asset_newest_first():
    assert tickets.create(draft("PRS-07")).id == "WO-1001"
    tickets.create(draft("CMP-02"))
    tickets.create(draft("PRS-07"))
    got = tickets.list_tickets("PRS-07")
    assert [t.id for t in got] == ["WO-1003", "WO-1001"]
    assert len(tickets.list_tickets(limit=2)) == 2
