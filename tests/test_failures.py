from fastapi.testclient import TestClient
from unittest.mock import patch
from app.main import app

client = TestClient(app)


import uuid

def test_credit_service_failure():

    unique_id = str(uuid.uuid4())

    with patch("app.external.bank_services.credit_service") as mock_credit, \
         patch("app.external.bank_services.kyc_service") as mock_kyc:

        mock_kyc.return_value = True
        mock_credit.side_effect = Exception("service unavailable")

        response = client.post(
            "/workflow/start",
            json={
                "request_id": unique_id,
                "workflow_type": "loan_approval",
                "data": {"credit_score": 750}
            }
        )
        assert response.status_code >= 400

def test_retry_success():

    call_count = {"count": 0}

    def failing_then_success():
        call_count["count"] += 1

        if call_count["count"] < 3:
            raise Exception("temporary failure")

        return True

    with patch(
        "app.external.bank_services.credit_service",
        side_effect=failing_then_success
    ), patch(
        "app.external.bank_services.kyc_service",
        return_value=True
    ):

        response = client.post(
            "/workflow/start",
            json={
                "request_id": "retry_test",
                "workflow_type": "loan_approval",
                "data": {"credit_score": 720}
            }
        )

        assert response.status_code == 200