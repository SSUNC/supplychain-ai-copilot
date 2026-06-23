from fastapi import APIRouter

from app.services.inventory_service import InventoryService

router = APIRouter(tags=["Inventory"])

inventory_service = InventoryService()


@router.get("/inventory/{product_name}")
def get_inventory(product_name: str):
    """
    Get inventory details for a product.
    """
    return inventory_service.get_inventory(product_name)