from pydantic import BaseModel


class InventoryResponse(BaseModel):
    product: str
    warehouse: str
    stock: int
    safety_stock: int
    reorder_point: int
    unit: str
    needs_restock: bool

class InventoryCreate(BaseModel):
    product: str
    warehouse: str
    stock: int
    safety_stock: int
    reorder_point: int
    unit: str