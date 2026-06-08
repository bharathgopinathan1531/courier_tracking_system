from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas import PackageCreate, PackageResponse
import crud

router = APIRouter(
    prefix="/packages",
    tags=["Packages"]
)


@router.post("/", response_model=PackageResponse)
def create_package(
    package: PackageCreate,
    db: Session = Depends(get_db)
):
    return crud.create_package(db, package)


@router.get("/")
def get_packages(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    return crud.get_packages(db, skip, limit)

@router.put("/{package_id}")
def update_package(
    package_id: int,
    package: PackageCreate,
    db: Session = Depends(get_db)
):
    return crud.update_package(
        db,
        package_id,
        package
    )


@router.delete("/{package_id}")
def delete_package(
    package_id: int,
    db: Session = Depends(get_db)
):
    return crud.delete_package(
        db,
        package_id
    )