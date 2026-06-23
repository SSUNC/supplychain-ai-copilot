class InventoryRepository:
    """
    Repository responsible for inventory data access.
    """

    def __init__(self):
        self.inventory = [
            {
                "product": "Milk",
                "warehouse": "WH-001",
                "stock": 120,
                "safety_stock": 50,
                "reorder_point": 80,
                "unit": "Litre",
            },
            {
                "product": "Bread",
                "warehouse": "WH-001",
                "stock": 45,
                "safety_stock": 30,
                "reorder_point": 50,
                "unit": "Pack",
            },
            {
                "product": "Rice",
                "warehouse": "WH-002",
                "stock": 500,
                "safety_stock": 200,
                "reorder_point": 300,
                "unit": "Kg",
            },
            {
                "product": "Ice Cream",
                "warehouse": "WH-003",
                "stock": 18,
                "safety_stock": 25,
                "reorder_point": 40,
                "unit": "Box",
            },
        ]

    def get_inventory(self, product_name: str):
        """
        Return inventory details for the requested product.
        """

        for item in self.inventory:
            if item["product"].lower() == product_name.lower():
                return item

        return None