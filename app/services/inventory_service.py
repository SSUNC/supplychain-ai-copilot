from sqlalchemy.orm import Session

from app.repositories.inventory_repository import InventoryRepository
from app.schemas.inventory import (
    InventoryCreate, 
    InventoryResponse,
    InventoryUpdate,)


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

        return InventoryResponse(
            product=inventory.product,
            warehouse=inventory.warehouse,
            stock=inventory.stock,
            safety_stock=inventory.safety_stock,
            reorder_point=inventory.reorder_point,
            unit=inventory.unit,
            needs_restock=inventory.stock < inventory.reorder_point,
        )
    
    def create_inventory(self, inventory_data: InventoryCreate):
        """
        Create a new inventory record.
        """

        inventory = self.repository.create_inventory(inventory_data)

        return InventoryResponse(
            product=inventory.product,
            warehouse=inventory.warehouse,
            stock=inventory.stock,
            safety_stock=inventory.safety_stock,
            reorder_point=inventory.reorder_point,
            unit=inventory.unit,
            needs_restock=inventory.stock < inventory.reorder_point,
        )

    def update_inventory(
        self,
        product_name: str,
        inventory: InventoryUpdate,
    ):
        """
        Update an existing inventory record.
        """
        updated_inventory = self.repository.update_inventory(
            product_name,
            inventory
        )

        if not updated_inventory:
            return None

        return InventoryResponse(
            product=updated_inventory.product,
            warehouse=updated_inventory.warehouse,
            stock=updated_inventory.stock,
            safety_stock=updated_inventory.safety_stock,
            reorder_point=updated_inventory.reorder_point,
            unit=updated_inventory.unit,
            needs_restock=(
                updated_inventory.stock
                < updated_inventory.reorder_point
            ),
        )


    def delete_inventory(self, product_name: str):
        """
        Delete an inventory record.
        """

        return self.repository.delete_inventory(product_name)