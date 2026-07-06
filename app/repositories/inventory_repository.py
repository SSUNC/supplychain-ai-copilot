from sqlalchemy.orm import Session

from app.db.models.inventory import Inventory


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