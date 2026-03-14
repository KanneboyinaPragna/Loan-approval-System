from fastapi import APIRouter
from pydantic import BaseModel

from ..services.state_manager import create_request
from ..engine.workflow_engine import run_workflow
from ..database import SessionLocal
from ..models import RequestState, AuditLog

router = APIRouter()


class WorkflowRequest(BaseModel):

    request_id: str
    workflow_type: str
    data: dict


@router.post("/workflow/start")
def start(req: WorkflowRequest):

    existing = create_request(req.request_id, req.workflow_type)

    if existing["exists"] and existing["result"]:
        return {
            "status": "duplicate",
            "result": existing["result"]
        }

    result = run_workflow(
        req.request_id,
        req.workflow_type,
        req.data
    )

    return {"result": result}


@router.get("/workflow/status/{request_id}")
def status(request_id: str):

    db = SessionLocal()

    req = db.query(RequestState).filter_by(request_id=request_id).first()

    db.close()

    return req


@router.get("/workflow/audit/{request_id}")
def audit(request_id: str):

    db = SessionLocal()

    logs = db.query(AuditLog).filter_by(request_id=request_id).all()

    db.close()

    return logs