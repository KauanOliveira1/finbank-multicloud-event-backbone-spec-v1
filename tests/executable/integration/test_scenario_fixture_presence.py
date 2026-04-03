from pathlib import Path


def test_scenario_fixtures_exist():
    scenarios = [
        Path("synthetic/scenarios/scenario-01-cross-cloud-happy-path.yaml"),
        Path("synthetic/scenarios/scenario-02-outage-replay-recovery.yaml"),
        Path("synthetic/scenarios/scenario-03-out-of-order-event.yaml"),
        Path("synthetic/scenarios/scenario-04-duplicate-event.yaml"),
    ]
    assert all(p.exists() for p in scenarios)
