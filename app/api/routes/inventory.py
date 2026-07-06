from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.services.inventory_service import InventoryService

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/{product_name}")
def get_inventory(
    product_name: str,
    db: Session = Depends(get_db),
):
    service = InventoryService(db)

    inventory = service.get_inventory(product_name)

    if inventory is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return inventory