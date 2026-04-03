from pathlib import Path


def test_asyncapi_file_exists():
    assert Path("events/asyncapi.yaml").exists()
