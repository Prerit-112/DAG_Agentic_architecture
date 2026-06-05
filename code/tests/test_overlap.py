"""Unit tests for Jaccard skill-overlap logic used by the Coder prompt."""

from __future__ import annotations


def jaccard_pct(a: set[str], b: set[str]) -> float:
    if not a and not b:
        return 0.0
    union = a | b
    if not union:
        return 0.0
    return round(100.0 * len(a & b) / len(union), 1)


def test_jaccard_full_overlap():
    skills = {"python", "sql", "spark"}
    assert jaccard_pct(skills, skills) == 100.0


def test_jaccard_partial_overlap():
    de = {"sql", "spark", "python", "etl", "airflow"}
    ml = {"python", "pytorch", "tensorflow", "mlops", "statistics"}
    assert jaccard_pct(de, ml) == round(100.0 * 1 / 9, 1)


def test_jaccard_disjoint():
    assert jaccard_pct({"sql"}, {"design"}) == 0.0


def test_jaccard_empty_sets():
    assert jaccard_pct(set(), set()) == 0.0
