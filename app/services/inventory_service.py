from sqlalchemy.orm import Session

from app.repositories.inventory_repository import InventoryRepository


class InventoryService:
    """
    Service layer for inventory business logic.
    """

    def __init__(self, db: Session):
        self.repository = InventoryRepository(db)

    def get_inventory(self, product_name: str):
        """
        Retrieve inventory information.
        """

        inventory = self.repository.get_inventory(product_name)

        if not inventory:
            return None

        return {
            "product": inventory.product,
            "warehouse": inventory.warehouse,
            "stock": inventory.stock,
            "safety_stock": inventory.safety_stock,
            "reorder_point": inventory.reorder_point,
            "unit": inventory.unit,
            "needs_restock": inventory.stock < inventory.reorder_point,
        }