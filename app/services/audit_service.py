from ..database import SessionLocal
from ..models import AuditLog


def log_audit(request_id, step, message):

    db = SessionLocal()

    log = AuditLog(
        request_id=request_id,
        step=step,
        message=message
    )

    db.add(log)
    db.commit()
    db.close()