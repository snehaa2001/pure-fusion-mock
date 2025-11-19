from pydantic import BaseModel, Field
from datetime import datetime
from typing import Dict, Optional

class VolumeCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    size_gb: int = Field(..., ge=10, le=5000)
    performance_class: str = Field(..., pattern="^(gold|silver|bronze)$")
    protection_policy: str = Field(..., pattern="^(daily_snapshot|hourly_snapshot|none)$")
    environment: str = Field(..., pattern="^(dev|test|prod)$")
    tags: Optional[Dict[str, str]] = {}

class VolumeResponse(BaseModel):
    id: int
    fusion_volume_id: Optional[str]
    name: str
    size_gb: int
    performance_class: str
    protection_policy: str
    environment: str
    tags: Optional[Dict[str, str]]
    status: str
    placement: Optional[str]
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
