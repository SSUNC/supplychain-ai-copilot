from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.schemas.inventory import (
    InventoryCreate, 
    InventoryResponse,
    InventoryUpdate,
    )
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


@router.get(
    "/{product_name}",
    response_model=InventoryResponse
)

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

@router.post(
    "",
    response_model=InventoryResponse,
    status_code=201,
)

def create_inventory(
    inventory: InventoryCreate,
    db: Session = Depends(get_db),
):
    service = InventoryService(db)

    return service.create_inventory(inventory)


@router.put(
    "/{product_name}",
    response_model=InventoryResponse,
)

def update_inventory(
    product_name: str,
    inventory: InventoryUpdate,
    db: Session = Depends(get_db),
):
    service = InventoryService(db)

    updated_inventory = service.update_inventory(
        product_name,
        inventory,
    )

    if not updated_inventory:
        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    return updated_inventory

@router.delete(
    "/{product_name}",
    status_code=204,
)

def delete_inventory(
    product_name: str,
    db: Session = Depends(get_db),
):
    service = InventoryService(db)

    deleted = service.delete_inventory(product_name)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    return None