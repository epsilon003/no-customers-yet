from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["customers"] == 0
    assert data["infrastructure_vendors"] == 9


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_waitlist_signup():
    response = client.post("/waitlist/join", json={"email": "real-user@example.com"})
    assert response.status_code == 200
    assert response.json()["total_signups"] >= 1


def test_founder_self_click_tracked():
    response = client.post("/waitlist/join", json={"email": "founder@no-customers-yet.com"})
    assert response.status_code == 200
    assert response.json()["founder_self_clicks"] >= 1


def test_internal_analytics():
    response = client.get("/internal/analytics/weekly-growth")
    assert response.status_code == 200
    assert response.json()["attendees_at_review_meeting"] == 1
