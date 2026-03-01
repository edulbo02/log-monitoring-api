from sqlalchemy import Column, Integer, String, DateTime
from app.database import Base
from datetime import datetime

class Log(Base):
    __tablename__ = "logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime)
    service = Column(String)
    severity = Column(String)
    message = Column(String)
    received_at = Column(DateTime, default=datetime.utcnow)