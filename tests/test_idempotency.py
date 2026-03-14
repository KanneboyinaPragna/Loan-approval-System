from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_duplicate_request():

    payload = {
        "request_id": "duplicate_test",
        "workflow_type": "loan_approval",
        "data": {"credit_score": 720}
    }

    first = client.post("/workflow/start", json=payload)

    second = client.post("/workflow/start", json=payload)

    assert first.status_code == 200
    assert second.json()["status"] == "duplicate"