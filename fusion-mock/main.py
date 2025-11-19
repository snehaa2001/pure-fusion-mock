from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import Dict, Optional
import uuid
import asyncio
from datetime import datetime

app = FastAPI(
    title="Pure Fusion Mock API",
    description="Mock API simulating Pure Fusion storage endpoints",
    version="1.0.0"
)

volumes_store: Dict[str, dict] = {}

class VolumeCreate(BaseModel):
    name: str = Field(..., min_length=1)
    size_gb: int = Field(..., ge=10, le=5000)
    performance_class: str
    protection_policy: str
    environment: str
    tags: Optional[Dict[str, str]] = {}

class VolumeResponse(BaseModel):
    id: str
    name: str
    size_gb: int
    performance_class: str
    protection_policy: str
    environment: str
    tags: Dict[str, str]
    status: str
    placement: str
    created_at: str

async def update_volume_status(volume_id: str):
    await asyncio.sleep(5)
    if volume_id in volumes_store:
        volumes_store[volume_id]["status"] = "ready"

@app.post("/v1/volumes", response_model=VolumeResponse, status_code=status.HTTP_201_CREATED)
async def create_volume(volume: VolumeCreate):
    if volume.size_gb < 10 or volume.size_gb > 5000:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Volume size must be between 10 and 5000 GB"
        )

    if volume.performance_class not in ["gold", "silver", "bronze"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid performance class. Must be gold, silver, or bronze"
        )

    for existing_volume in volumes_store.values():
        if existing_volume["name"] == volume.name:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Volume with name '{volume.name}' already exists"
            )

    if "error" in volume.name.lower():
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Simulated internal server error"
        )

    volume_id = str(uuid.uuid4())

    placements = {
        "gold": "array-01/zone-a",
        "silver": "array-02/zone-b",
        "bronze": "array-03/zone-c"
    }

    new_volume = {
        "id": volume_id,
        "name": volume.name,
        "size_gb": volume.size_gb,
        "performance_class": volume.performance_class,
        "protection_policy": volume.protection_policy,
        "environment": volume.environment,
        "tags": volume.tags,
        "status": "creating",
        "placement": placements.get(volume.performance_class, "array-01/zone-a"),
        "created_at": datetime.utcnow().isoformat()
    }

    volumes_store[volume_id] = new_volume

    asyncio.create_task(update_volume_status(volume_id))

    return new_volume

@app.get("/v1/volumes")
def get_volumes():
    return list(volumes_store.values())

@app.get("/v1/volumes/{volume_id}", response_model=VolumeResponse)
def get_volume(volume_id: str):
    if volume_id not in volumes_store:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Volume not found"
        )
    return volumes_store[volume_id]

@app.delete("/v1/volumes/{volume_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_volume(volume_id: str):
    if volume_id not in volumes_store:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Volume not found"
        )

    del volumes_store[volume_id]
    return None

@app.get("/")
def root():
    return {
        "message": "Pure Fusion Mock API",
        "version": "1.0.0",
        "volumes_count": len(volumes_store)
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}
