from app.repositories.inventory_repository import InventoryRepository


class InventoryService:
    """
    Business logic related to inventory.
    """

    def __init__(self):
        self.repository = InventoryRepository()

    def get_inventory(self, product_name: str):
        """
        Returns inventory details along with inventory status.
        """

        product = self.repository.get_inventory(product_name)

        if product is None:
            return {
                "message": f"Product '{product_name}' not found."
            }

        # -------- Business Logic --------
        if product["stock"] <= product["reorder_point"]:
            inventory_status = "REORDER REQUIRED"
        else:
            inventory_status = "STOCK SUFFICIENT"

        return {
            **product,
            "inventory_status": inventory_status
        }