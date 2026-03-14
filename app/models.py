from sqlalchemy import Column, String, Integer, DateTime
from datetime import datetime, UTC
from .database import Base


# helper function for UTC timestamp
def utc_now():
    return datetime.now(UTC)


class RequestState(Base):

    __tablename__ = "requests"

    request_id = Column(String, primary_key=True)
    workflow = Column(String)
    state = Column(String)
    result = Column(String)

    # timezone-aware timestamp
    created_at = Column(
        DateTime(timezone=True),
        default=utc_now
    )


class AuditLog(Base):

    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    request_id = Column(String)
    step = Column(String)
    message = Column(String)

    # timezone-aware timestamp
    timestamp = Column(
        DateTime(timezone=True),
        default=utc_now
    )