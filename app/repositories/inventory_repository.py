from sqlalchemy.orm import Session

from app.db.models.inventory import Inventory
from app.schemas.inventory import InventoryCreate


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