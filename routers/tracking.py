from fastapi import APIRouter, Depends, Body
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from schemas import TrackingCreate, TrackingResponse
import crud

router = APIRouter(
    prefix="/tracking",
    tags=["Tracking"]
)

@router.post("/", response_model=TrackingResponse)
def create_tracking(
    tracking: TrackingCreate,
    db: Session = Depends(get_db)
):
    return crud.create_tracking(db, tracking)


@router.get("/", response_model=list[TrackingResponse])
def get_tracking(
    db: Session = Depends(get_db)
):
    return crud.get_tracking(db)

@router.get("/{tracking_id}")
def track_package(
    tracking_id: str,
    db: Session = Depends(get_db)
):
    return crud.get_tracking_by_id(
        db,
        tracking_id
    )
    
@router.put("/{tracking_id}")
def update_location(
    tracking_id: str,
    location: str = Body(...),
    db: Session = Depends(get_db)
):
    return crud.update_tracking_location(
        db,
        tracking_id,
        location
        
    )  
    
@router.get(
    "/history/{shipment_id}",
    response_model=List[TrackingResponse]
)
def shipment_history(
    shipment_id: int,
    db: Session = Depends(get_db)
):
    return crud.get_shipment_history(
        db,
        shipment_id
    )     