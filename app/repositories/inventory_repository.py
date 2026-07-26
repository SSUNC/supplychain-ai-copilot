from sqlalchemy.orm import Session

from app.db.models.inventory import Inventory
from app.schemas.inventory import InventoryCreate,InventoryUpdate


class InventoryRepository:
    """
    Repository responsible for inventory data access.
    """

    def __init__(self, db: Session):
        self.db = db

    def get_inventory(self, product_name: str):
        """
        Return inventory details for the requested product.
        """

        return (
            self.db.query(Inventory)
            .filter(Inventory.product.ilike(product_name))
            .first()
        )
    
    def create_inventory(self, inventory: InventoryCreate):
        """
        Create a new inventory record.
        """

        db_inventory = Inventory(
            product=inventory.product,
            warehouse=inventory.warehouse,
            stock=inventory.stock,
            safety_stock=inventory.safety_stock,
            reorder_point=inventory.reorder_point,
            unit=inventory.unit,
        )

        self.db.add(db_inventory)
        self.db.commit()
        self.db.refresh(db_inventory)

        return db_inventory

    def update_inventory(
        self,
        product_name: str,
        inventory: InventoryUpdate,
    ):

        db_inventory = self.get_inventory(product_name)

        if not db_inventory:
            return None

        db_inventory.warehouse = inventory.warehouse
        db_inventory.stock = inventory.stock
        db_inventory.safety_stock = inventory.safety_stock
        db_inventory.reorder_point = inventory.reorder_point
        db_inventory.unit = inventory.unit

        self.db.commit()
        self.db.refresh(db_inventory)

        return db_inventory

    def delete_inventory(self, product_name: str):
        """
        Delete an inventory record by product name.
        """

        db_inventory = self.get_inventory(product_name)

        if not db_inventory:
            return False

        self.db.delete(db_inventory)
        self.db.commit()

        return True