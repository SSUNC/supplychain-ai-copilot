from pydantic import BaseModel,Field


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
    stock: int = Field(..., ge=0)
    safety_stock: int = Field(..., ge=0)
    reorder_point: int = Field(..., ge=0)
    unit: str

class InventoryUpdate(BaseModel):
    warehouse: str
    stock: int = Field(..., ge=0)
    safety_stock: int = Field(..., ge=0)
    reorder_point: int = Field(..., ge=0)
    unit: str