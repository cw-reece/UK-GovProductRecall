"""Task 1: pull facts out of report titles. No downloads needed.

The first seven titles are real, copied from the GOV.UK finder in October 2026.
"""

import pytest

from ingest.reports import marketplace, product_name, psd_reference

TESLA = "Product Safety Report: Tesla Powerwall 2 (2609-0219)"
HAMAX = "Product Recall: HAMAX Buddy Baby Seat (2610-0181)"
WATER_BEADS = "Product Safety Report: 20,000pcs Runfeng Water Beads (2607-0041)"
JOOM = "Product Safety Report: Blue Starfish Shaped Baby Sleeping Bag sold via Joom (2610-0186)"
AMAZON = "Product Safety Report: Baby Sleeping Bags sold via Amazon (2610-0176)"
ALIEXPRESS = "Product Safety Report: Baby Sleeping Bags sold via AliExpress (2610-0182)"
WISH = "Product Safety Report: Goose Patting Baby Sleep Pillow sold via Wish (2610-0177)"
FORD = "Product Recall: Ford Kuga 2019-2021 (2610-0123)"
TIKTOK = "Product Safety Report: LED Strip Lights sold via TikTok Shop (2610-0999)"
AMAZON_NO_REF = "Product Safety Report: Baby Sleeping Bags sold via Amazon"
NO_MARKETPLACE_NAME = "Product Safety Report: Broken Title sold via (2610-0001)"
NO_PREFIX = "Tesla Powerwall 2 (2609-0219)"
KETTLE = "Product Recall: Kettle (2 litre) (2610-0001)"


# --- psd_reference ---------------------------------------------------------


@pytest.mark.parametrize(
    "title, expected",
    [
        (TESLA, "2609-0219"),
        (HAMAX, "2610-0181"),
        (WATER_BEADS, "2607-0041"),
        (JOOM, "2610-0186"),
    ],
)
def test_psd_reference(title, expected):
    assert psd_reference(title) == expected


def test_psd_reference_missing():
    assert psd_reference("Product Recall: Example Kettle") is None


def test_psd_reference_ignores_other_brackets():
    # Made-up title. Brackets that don't hold a reference must not fool you.
    assert psd_reference("Product Recall: Kettle (2 litre) (2610-0001)") == "2610-0001"
    assert psd_reference("Product Recall: Kettle (2 litre)") is None


# --- marketplace -------------------------------------------------------------

@pytest.mark.parametrize(
    "title, expected",
    [
        (JOOM, "Joom"),
        (AMAZON, "Amazon"),
        (ALIEXPRESS, "AliExpress"),
        (WISH, "Wish"),
        (TESLA, None),
        (HAMAX, None),
    ],
)
def test_marketplace(title, expected):
    assert marketplace(title) == expected


# --- product_name ------------------------------------------------------------


@pytest.mark.parametrize(
    "title, expected",
    [
        (TESLA, "Tesla Powerwall 2"),
        (HAMAX, "HAMAX Buddy Baby Seat"),
        (WATER_BEADS, "20,000pcs Runfeng Water Beads"),
        (JOOM, "Blue Starfish Shaped Baby Sleeping Bag"),
        (AMAZON, "Baby Sleeping Bags"),
    ],
)
def test_product_name(title, expected):
    assert product_name(title) == expected
# --- Edge cases ---------------------------------------------------------------


@pytest.mark.parametrize(
    "title, expected",
    [
        (FORD, "2610-0123"),
        (KETTLE, "2610-0001"),
        (NO_PREFIX, "2609-0219"),
    ],
)
def test_psd_reference_edge_cases(title, expected):
    assert psd_reference(title) == expected


@pytest.mark.parametrize(
    "title, expected",
    [
        (TIKTOK, "TikTok Shop"),
        (AMAZON_NO_REF, "Amazon"),
        (NO_MARKETPLACE_NAME, None),
        (KETTLE, None),
    ],
)
def test_marketplace_edge_cases(title, expected):
    assert marketplace(title) == expected


@pytest.mark.parametrize(
    "title, expected",
    [
        (FORD, "Ford Kuga 2019-2021"),
        (TIKTOK, "LED Strip Lights"),
        (AMAZON_NO_REF, "Baby Sleeping Bags"),
        (NO_PREFIX, "Tesla Powerwall 2"),
        (KETTLE, "Kettle (2 litre)"),
    ],
)
def test_product_name_edge_cases(title, expected):
    assert product_name(title) == expected