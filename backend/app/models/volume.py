from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON
from sqlalchemy.sql import func
from ..database import Base

class Volume(Base):
    __tablename__ = "volumes"

    id = Column(Integer, primary_key=True, index=True)
    fusion_volume_id = Column(String, unique=True, index=True)
    name = Column(String, index=True, nullable=False)
    size_gb = Column(Integer, nullable=False)
    performance_class = Column(String, nullable=False)
    protection_policy = Column(String, nullable=False)
    environment = Column(String, nullable=False)
    tags = Column(JSON)
    status = Column(String, nullable=False)
    placement = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
