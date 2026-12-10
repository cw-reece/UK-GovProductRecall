"""Task 2: turn one GOV.UK Content API response into clean metadata.

The fixture is the real API response for the Tesla Powerwall 2 report.
Expected values come from the published page and GOV.UK's finder schema.
"""

import json
from datetime import date
from pathlib import Path

import pytest

from ingest.reports import parse_metadata

FIXTURE = Path(__file__).parent / "fixtures" / "2609-0219.json"
PAGE_PATH = "/product-safety-alerts-reports-recalls/product-safety-report-tesla-powerwall-2-2609-0219"
API_URL = "https://www.gov.uk/api/content" + PAGE_PATH


@pytest.fixture
def tesla():
    if not FIXTURE.exists():
        pytest.fail(
            "Download the fixture first. From the repo root, run:\n"
            f"  curl --create-dirs -o tests/fixtures/2609-0219.json {API_URL}"
        )
    return parse_metadata(json.loads(FIXTURE.read_text()))


def test_psd_reference(tesla):
    assert tesla["psd_reference"] == "2609-0219"


def test_title(tesla):
    assert tesla["title"] == "Product Safety Report: Tesla Powerwall 2 (2609-0219)"


def test_url(tesla):
    assert tesla["url"] == "https://www.gov.uk" + PAGE_PATH


def test_marketplace(tesla):
    assert tesla["marketplace"] is None


def test_alert_type(tesla):
    assert tesla["alert_type"] == "product-safety-report"


def test_risk_level(tesla):
    assert tesla["risk_level"] == "not-provided"


def test_category(tesla):
    assert tesla["category"] == "other"


def test_measure_types(tesla):
    assert tesla["measure_types"] == ["modification-programme"]


def test_alert_date_is_a_date(tesla):
    assert tesla["alert_date"] == date(2026, 9, 28)


# Hand-made, not real: a report with most metadata missing.
# 3,800 reports means some will be incomplete. Don't crash on them.
MINIMAL = {
    "base_path": "/product-safety-alerts-reports-recalls/product-recall-example-kettle",
    "title": "Product Recall: Example Kettle",
    "details": {"metadata": {"product_alert_type": "product-recall"}},
}


def test_missing_fields_become_none_or_empty():
    m = parse_metadata(MINIMAL)
    assert m["alert_type"] == "product-recall"
    assert m["psd_reference"] is None
    assert m["risk_level"] is None
    assert m["category"] is None
    assert m["measure_types"] == []
    assert m["alert_date"] is None
