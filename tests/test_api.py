"""Smoke tests for the Algorithm Playground JSON API."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import app as playground  # noqa: E402


def client():
    playground.app.config["TESTING"] = True
    return playground.app.test_client()


def test_health():
    r = client().get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "healthy"


def test_info_counts_match_catalog():
    data = client().get("/api/info").get_json()
    db = playground.ALGORITHMS_DATABASE
    assert data["algorithms_total"] == sum(len(v) for v in db.values())
    assert data["categories"] == len(db)


def test_every_algorithm_has_required_fields():
    required = {"name", "complexity", "space", "desc", "category", "difficulty"}
    for category, algos in playground.ALGORITHMS_DATABASE.items():
        for key, info in algos.items():
            missing = required - info.keys()
            assert not missing, f"{category}/{key} is missing {missing}"


def test_category_and_algorithm_lookup():
    c = client()
    assert c.get("/api/algorithms/sorting").status_code == 200
    assert c.get("/api/algorithms/sorting/bubble").status_code == 200
    assert c.get("/api/algorithms/sorting/not-real").status_code == 404
    assert c.get("/api/algorithms/not-a-category").status_code == 404


def test_statistics():
    data = client().get("/api/statistics").get_json()
    assert data["total_categories"] == len(playground.ALGORITHMS_DATABASE)
