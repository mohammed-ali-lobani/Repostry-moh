from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, Integer, String, Text
from database import Base


class Issue(Base):
    __tablename__ = "issues"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String(30), nullable=False, default="open")
    priority = Column(String(20), nullable=False, default="medium")
    created_at = Column(
        DateTime, default=lambda: datetime.now(timezone.utc), nullable=False
    )