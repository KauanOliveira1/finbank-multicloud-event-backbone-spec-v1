from pathlib import Path


def test_api_surface_contains_core_routes():
    main_py = Path("apps/api/app/main.py")
    assert main_py.exists()
    content = main_py.read_text(encoding="utf-8")
    assert "transactions" in content
    assert "event-processing" in content
    assert "replay-jobs" in content
    assert "accounts" in content
