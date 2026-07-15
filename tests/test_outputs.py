import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def test_report_exists():
    """The report file should exist."""
    assert REPORT_PATH.exists(), "report.json was not created"


def test_report_is_valid_json():
    """The report should contain valid JSON."""
    with REPORT_PATH.open() as f:
        report = json.load(f)

    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_report_has_required_fields():
    """The report should contain all required fields."""
    with REPORT_PATH.open() as f:
        report = json.load(f)

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_report_values():
    """Verify the computed summary values."""
    with REPORT_PATH.open() as f:
        report = json.load(f)

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"