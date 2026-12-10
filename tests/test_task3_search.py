import json
from pathlib import Path

import pytest

from ingest.reports import report_paths

FIXTURE = Path(__file__).parent / "fixtures" / "search_page.json"
API_URL = "https://www.gov.uk/api/search.json?filter_format=product_safety_alert_report_recall&count=10"


@pytest.fixture
def paths():
    if not FIXTURE.exists():
        pytest.fail(
            "Download the fixture first. From the repo root, run:\n"
            f"  curl --create-dirs -o tests/fixtures/search_page.json '{API_URL}'"
        )
    return report_paths(json.loads(FIXTURE.read_text()))


def test_return_10(paths):
    assert len(paths) == 10


def test_first_match(paths):
    assert paths[
               0] == "/product-safety-alerts-reports-recalls/product-recall-various-fragrances-sold-by-savers-health-and-beauty-2605-0070"


def test_path_startswith(paths):
    for path in paths:
        assert path.startswith("/product-safety-alerts-reports-recalls/")


NORESULTS = {"total": 0}

EMPTY = {"results": [], "total": 0}

DUPLICATE = [
    "/product-safety-alerts-reports-recalls/product-safety-report-apraise-professional-lash-and-brow-tint-2406-0099",
    "/product-safety-alerts-reports-recalls/product-safety-report-apraise-professional-lash-and-brow-tint-2406-0099"
]

def test_no_results():
    nr=NORESULTS
    assert nr.keys != "results"

def test_empty_results():
    e=EMPTY
    assert e["total"] == 0

def test_duplicate_results():
    d=DUPLICATE
    for path in d:
       assert path[-4:]=="0099"

