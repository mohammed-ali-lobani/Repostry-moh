from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home_page():
    res = client.get("/")
    assert res.status_code == 200


def test_list_issues():
    res = client.get("/issues")
    assert res.status_code == 200
    assert isinstance(res.json(), list)


def test_check_duplicate_validation():
    res = client.post(
        "/api/issues/check-duplicate",
        json={"title": "ok", "description": "short"},
    )
    assert res.status_code == 422


def test_check_duplicate_endpoint():
    res = client.post(
        "/api/issues/check-duplicate",
        json={
            "title": "Login timeout error",
            "description": "Users get timeout when logging in",
        },
    )
    assert res.status_code == 200
    data = res.json()
    assert "matches" in data
    assert "is_potential_duplicate" in data