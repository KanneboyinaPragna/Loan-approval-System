from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_audit_logs_created():

    request_id = "audit_test_case"

    client.post(
        "/workflow/start",
        json={
            "request_id": request_id,
            "workflow_type": "loan_approval",
            "data": {"credit_score": 720}
        }
    )

    response = client.get(f"/workflow/audit/{request_id}")

    assert response.status_code == 200
    assert len(response.json()) > 0