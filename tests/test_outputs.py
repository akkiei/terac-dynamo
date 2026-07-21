import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    return json.loads(REPORT.read_text())


def test_report_written():
    """Criterion 1: a JSON object is written to /app/report.json."""
    assert REPORT.exists(), "no /app/report.json found"
    data = load_report()
    assert isinstance(data, dict), "report.json must contain a single JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of request lines (6)."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs (3)."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path is the most-requested path (/index.html)."""
    assert load_report()["top_path"] == "/index.html"
