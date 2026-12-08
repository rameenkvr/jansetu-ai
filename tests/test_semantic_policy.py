"""Regression tests for the experimental semantic acceptance policy.

Recorded scores are rounded to four decimals; these tests exercise the
decision rule, not the embedding model or multilingual retrieval accuracy.
"""
import pytest
from backend import ai
from backend.main import app, SERVICES
from fastapi.testclient import TestClient

@pytest.mark.parametrize("score,margin,accepted", [
    (0.5352, 0.2006, True),   # pensioner life certificate
    (0.5304, 0.0215, False),  # digital documents: ambiguous, known false negative
    (0.7086, 0.3550, True),   # larger Android text
    (0.3138, 0.0460, False),  # cricket
    (0.3417, 0.0206, False),  # cooking
    (0.3931, 0.0302, False),  # Python programming
    (0.4872, 0.0001, False),  # passport renewal
    (0.5806, 0.0745, False),  # pension payment status
])
def test_calibration_policy(score, margin, accepted):
    services = ["runner-up", "top"]
    assert ai.select_semantic([(score-margin, 0), (score, 1)], services) == (["top"] if accepted else [])

def test_empty_tied_and_invalid_scores():
    assert ai.select_semantic([], []) == []
    assert ai.select_semantic([(0.7, 0), (0.7, 1)], ["a", "b"]) == []
    assert ai.select_semantic([(float("nan"), 0)], ["a"]) == []

@pytest.mark.parametrize("top,expected", [(0.5352, "semantic"), (0.35, "keyword")])
def test_api_semantic_policy(monkeypatch, top, expected):
    monkeypatch.setenv("JANSETU_EMBED_MODEL", "test")
    monkeypatch.delenv("JANSETU_MODEL", raising=False)
    life_index = next(i for i,s in enumerate(SERVICES) if s["id"] == "life")
    monkeypatch.setattr(ai, "vectors", lambda *args: [[1,0]])
    monkeypatch.setattr(ai, "index", lambda *args: [[1,0] if i == life_index else [0,1] for i in range(len(SERVICES))])
    monkeypatch.setattr(ai, "cosine", lambda q,v: top if v == [1,0] else 0.30)
    data = TestClient(app).post("/api/ask", json={"question":"How can retired people prove they are still alive?","language":"en"}).json()
    assert data["retrieval"] == expected
    assert data["status"] == ("matched" if expected == "semantic" else "no_match")
    assert [a["id"] for a in data["answers"]] == (["life"] if expected == "semantic" else [])
