from ..database import SessionLocal
from ..models import RequestState


def create_request(request_id, workflow):

    db = SessionLocal()

    existing = db.query(RequestState).filter_by(request_id=request_id).first()

    if existing:
        result = existing.result
        db.close()

        return {
            "exists": True,
            "result": result
        }

    req = RequestState(
        request_id=request_id,
        workflow=workflow,
        state="RECEIVED"
    )

    db.add(req)
    db.commit()
    db.close()

    return {
        "exists": False,
        "result": None
    }


def update_state(request_id, state, result=None):

    db = SessionLocal()

    req = db.query(RequestState).filter_by(request_id=request_id).first()

    req.state = state

    if result:
        req.result = result

    db.commit()
    db.close()