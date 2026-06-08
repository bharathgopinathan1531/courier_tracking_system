from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas import ShipmentCreate, ShipmentResponse
import crud

router = APIRouter(
    prefix="/shipments",
    tags=["Shipments"]
)


@router.post("/", response_model=ShipmentResponse)
def create_shipment(
    shipment: ShipmentCreate,
    db: Session = Depends(get_db)
):
    return crud.create_shipment(db, shipment)


@router.get("/", response_model=list[ShipmentResponse])
def get_shipments(
    db: Session = Depends(get_db)
):
    return crud.get_shipments(db)

@router.put("/{shipment_id}")
def update_shipment(
    shipment_id: int,
    shipment: ShipmentCreate,
    db: Session = Depends(get_db)
):
    return crud.update_shipment(
        db,
        shipment_id,
        shipment
    )