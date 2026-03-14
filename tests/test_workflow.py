from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_loan_approval_happy_path():

    response = client.post(
        "/workflow/start",
        json={
            "request_id": "loan_test_1",
            "workflow_type": "loan_approval",
            "data": {"credit_score": 750}
        }
    )

    assert response.status_code == 200
    assert response.json()["result"] == "approve"


def test_manual_review():

    response = client.post(
        "/workflow/start",
        json={
            "request_id": "loan_test_2",
            "workflow_type": "loan_approval",
            "data": {"credit_score": 650}
        }
    )

    assert response.status_code == 200
    assert response.json()["result"] == "manual_review"


def test_reject():

    response = client.post(
        "/workflow/start",
        json={
            "request_id": "loan_test_3",
            "workflow_type": "loan_approval",
            "data": {"credit_score": 500}
        }
    )

    assert response.status_code == 200
    assert response.json()["result"] == "reject"


def test_status_endpoint():

    request_id = "status_test"

    client.post(
        "/workflow/start",
        json={
            "request_id": request_id,
            "workflow_type": "loan_approval",
            "data": {"credit_score": 720}
        }
    )

    response = client.get(f"/workflow/status/{request_id}")

    assert response.status_code == 200