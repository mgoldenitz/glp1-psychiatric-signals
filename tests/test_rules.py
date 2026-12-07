"""Unit tests for drug name matching, comparator naming and term grouping.

These import the real functions from scripts/common.py and use only
short inline strings, so they need no network and no raw data.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import common  # noqa: E402


def test_brand_names_match_their_ingredient():
    # Combination brands have no generic name in the drug string.
    assert common.match_drugs("XULTOPHY") == {"liraglutide"}
    assert common.match_drugs("SYNJARDY") == {"empagliflozin"}


def test_match_is_whole_word_only():
    # A name must not match inside a longer word, and an empty string matches nothing.
    assert common.match_drugs("SEMAGLUTIDEX") == set()
    assert common.match_drugs("") == set()


def test_base_drug_names_the_comparator():
    assert common.base_drug("semaglutide: weight management") == "semaglutide"
    assert common.base_drug("tirzepatide") == "tirzepatide"
    # The SGLT2 class counts as one comparator, named after its first drug.
    assert common.base_drug(common.SGLT2_CLASS_EXPOSURE) == common.COMPARATORS[0]


def test_is_compounded_only_for_compounded_names():
    assert common.is_compounded("Semaglutide (compounded)")
    assert not common.is_compounded("OZEMPIC")
    assert not common.is_compounded(None)


def test_quarters_cross_a_year_boundary():
    assert list(common.quarters("2022Q4", "2023Q2")) == ["2022Q4", "2023Q1", "2023Q2"]


def test_target_terms_hold_every_group_and_term():
    keys = common.target_terms()
    assert "SUICIDAL IDEATION" in keys
    assert "GROUP: DEPRESSION" in keys
    assert all(k == k.upper() for k in keys)


def test_each_term_sits_in_one_group():
    # A term in two groups would be counted twice in the group totals.
    seen = {}
    for group, terms in common.TERM_GROUPS.items():
        for term in terms:
            assert term not in seen, f"{term} is in {seen.get(term)} and {group}"
            seen[term] = group
