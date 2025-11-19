from sqlalchemy import Column, Integer, String, DateTime, Text, Float
from sqlalchemy.sql import func
from ..database import Base

class FusionLog(Base):
    __tablename__ = "fusion_logs"

    id = Column(Integer, primary_key=True, index=True)
    request_method = Column(String, nullable=False)
    request_url = Column(String, nullable=False)
    request_body = Column(Text)
    response_status = Column(Integer)
    response_body = Column(Text)
    error_message = Column(Text)
    latency_ms = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
