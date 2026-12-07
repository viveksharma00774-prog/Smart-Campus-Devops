
from app import app

def test_homepage():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200

def test_admin():
    client = app.test_client()
    response = client.get("/admin")
    assert response.status_code == 200

def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"

def test_complaint_submission():
    client = app.test_client()
    response = client.post("/submit", data={
        "name": "Test Student",
        "block": "Block 37",
        "issue": "Test maintenance issue"
    })
    assert response.status_code == 302
