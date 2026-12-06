from __future__ import annotations

import calendar
from datetime import datetime, timezone

import pytest

from subway_access import analysis, models
from tests.test_helpers import build_snapshot_bundle


def test_generate_catchments_and_accessibility_scores_from_real_slice() -> None:
    bundle = build_snapshot_bundle()

    radius_by_station = bundle.catchments.radius_by_station_id()
    assert radius_by_station["21"] == pytest.approx(800.0)
    assert len(bundle.catchments.features[0].polygon) == 25

    scores_by_tract = {record.tract_id: record for record in bundle.scores.records}
    assert scores_by_tract["36061001300"].has_accessible_station is True
    assert scores_by_tract["36061001300"].nearest_accessible_station_id == "21"
    assert scores_by_tract["36061001501"].nearest_accessible_station_id == "105"


def test_compute_reliability_uses_real_availability_slice() -> None:
    bundle = build_snapshot_bundle()
    reliability_by_station = {
        record.station_id: record for record in bundle.reliability.records
    }

    assert reliability_by_station["105"].outage_minutes == 1240
    # Two elevators, one observed month each: 1240 / (44,639 + 40,319) minutes.
    assert reliability_by_station["105"].reliability_score == pytest.approx(
        1 - 1240 / (44_639 + 40_319)
    )
    assert reliability_by_station["105"].reliability_label == "strong"
    assert reliability_by_station["21"].reliability_score == 1.0
    assert reliability_by_station["23"].reliability_label == "not_accessible"


def test_build_station_metrics_aggregates_real_snapshot_outputs() -> None:
    bundle = build_snapshot_bundle()
    metrics_by_station = {
        record.station_id: record for record in bundle.station_metrics.records
    }

    assert metrics_by_station["21"].covered_population == 29577
    assert metrics_by_station["105"].covered_population == 24206
    assert metrics_by_station["21"].daytime_routes == ("R", "W")
    assert metrics_by_station["21"].structure == "Subway"


def _monthly_record(
    equipment_id: str, equipment_type: str, month: int, outage_minutes: int
) -> models.OutageRecord:
    start = datetime(2025, month, 1, tzinfo=timezone.utc)
    last_day = calendar.monthrange(2025, month)[1]
    end = start.replace(day=last_day, hour=23, minute=59, second=59)
    return models.OutageRecord(
        station_id="S1",
        equipment_id=equipment_id,
        equipment_type=equipment_type,  # type: ignore[arg-type]
        status="resolved",
        started_at=start,
        ended_at=end,
        outage_minutes_override=outage_minutes,
    )


def test_compute_reliability_averages_across_equipment() -> None:
    """Many units with long escalator outages must not drive uptime to 0.

    Regression test for the 0.5.x bug that summed outage minutes across every
    unit and divided by one window (59 St-Columbus Circle showed 0.0%).
    """
    month_minutes = {m: calendar.monthrange(2025, m)[1] * 24 * 60 for m in (1, 2)}
    records = []
    for month in (1, 2):
        # Two escalators fully out, three elevators fully up.
        records.append(_monthly_record("ES1", "escalator", month, month_minutes[month]))
        records.append(_monthly_record("ES2", "escalator", month, month_minutes[month]))
        records.extend(
            _monthly_record(unit, "elevator", month, 0)
            for unit in ("EL1", "EL2", "EL3")
        )
    outages = models.OutageDataset(records=tuple(records))
    stations = models.AccessibilityDataset(
        statuses=(models.AccessibilityStatus(station_id="S1", ada_status="accessible"),)
    )
    window = models.TimeWindow(days=365)

    all_units = analysis.compute_reliability(stations, outages, window).records[0]
    assert all_units.reliability_score == pytest.approx(3 / 5)

    elevators = analysis.compute_reliability(
        stations, outages, window, equipment_types=("elevator",)
    ).records[0]
    assert elevators.reliability_score == pytest.approx(1.0)
    assert elevators.reliability_label == "full_service"
