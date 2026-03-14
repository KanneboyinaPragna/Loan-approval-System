from fastapi import HTTPException

from ..services.audit_service import log_audit
from ..services.state_manager import update_state
from ..external import bank_services
from .retry_handler import retry
from .rule_engine import evaluate_rules


def run_workflow(request_id, workflow_type, data):

    try:

        # KYC step
        log_audit(request_id, "kyc_check", "starting KYC verification")

        retry(bank_services.kyc_service)

        log_audit(request_id, "kyc_check", "KYC passed")

        # Credit check step
        log_audit(request_id, "credit_check", "starting credit check")

        retry(bank_services.credit_service)

        log_audit(request_id, "credit_check", "credit service passed")

        # Decision step
        decision = evaluate_rules(data)

        log_audit(request_id, "decision", decision)

        update_state(request_id, "COMPLETED", decision)

        return decision

    except Exception as e:

        log_audit(request_id, "failure", str(e))

        update_state(request_id, "FAILED", "error")

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )