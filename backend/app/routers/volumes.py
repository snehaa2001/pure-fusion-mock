from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.user import User
from ..models.volume import Volume
from ..schemas.volume import VolumeCreate, VolumeResponse
from ..auth import get_current_user
from ..fusion_client import FusionClient
import httpx

router = APIRouter(prefix="/api/volumes", tags=["volumes"])

@router.post("", response_model=VolumeResponse, status_code=status.HTTP_201_CREATED)
async def create_volume(
    volume: VolumeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    existing_volume = db.query(Volume).filter(Volume.name == volume.name).first()
    if existing_volume:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Volume with name '{volume.name}' already exists"
        )

    fusion_client = FusionClient(db)

    fusion_data = {
        "name": volume.name,
        "size_gb": volume.size_gb,
        "performance_class": volume.performance_class,
        "protection_policy": volume.protection_policy,
        "environment": volume.environment,
        "tags": volume.tags
    }

    try:
        fusion_response = await fusion_client.create_volume(fusion_data)

        new_volume = Volume(
            fusion_volume_id=fusion_response.get("id"),
            name=volume.name,
            size_gb=volume.size_gb,
            performance_class=volume.performance_class,
            protection_policy=volume.protection_policy,
            environment=volume.environment,
            tags=volume.tags,
            status=fusion_response.get("status", "creating"),
            placement=fusion_response.get("placement"),
            user_id=current_user.id
        )
        db.add(new_volume)
        db.commit()
        db.refresh(new_volume)
        return new_volume

    except httpx.HTTPStatusError as e:
        if e.response.status_code == 400:
            raise HTTPException(status_code=400, detail="Invalid volume parameters")
        elif e.response.status_code == 409:
            raise HTTPException(status_code=409, detail="Volume already exists in Fusion")
        elif e.response.status_code == 500:
            raise HTTPException(status_code=500, detail="Fusion API internal error")
        else:
            raise HTTPException(status_code=500, detail="Failed to create volume in Fusion")

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create volume: {str(e)}"
        )

@router.get("", response_model=List[VolumeResponse])
async def get_volumes(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    volumes = db.query(Volume).filter(Volume.user_id == current_user.id).all()

    fusion_client = FusionClient(db)
    for volume in volumes:
        if volume.fusion_volume_id and volume.status == "creating":
            try:
                fusion_volume = await fusion_client.get_volume(volume.fusion_volume_id)
                if fusion_volume.get("status") != volume.status:
                    volume.status = fusion_volume.get("status")
                    volume.placement = fusion_volume.get("placement")
                    db.commit()
                    db.refresh(volume)
            except:
                pass

    return volumes

@router.delete("/{volume_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_volume(
    volume_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    volume = db.query(Volume).filter(
        Volume.id == volume_id,
        Volume.user_id == current_user.id
    ).first()

    if not volume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Volume not found"
        )

    if volume.fusion_volume_id:
        fusion_client = FusionClient(db)
        try:
            await fusion_client.delete_volume(volume.fusion_volume_id)
        except httpx.HTTPStatusError as e:
            if e.response.status_code != 404:
                raise HTTPException(
                    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                    detail="Failed to delete volume from Fusion"
                )

    db.delete(volume)
    db.commit()
    return None
