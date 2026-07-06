from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Inventory(Base):
    """
    Inventory table.
    """

    __tablename__ = "inventory"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    product: Mapped[str] = mapped_column(String(100), nullable=False)

    warehouse: Mapped[str] = mapped_column(String(50), nullable=False)

    stock: Mapped[int] = mapped_column(Integer, nullable=False)

    safety_stock: Mapped[int] = mapped_column(Integer, nullable=False)

    reorder_point: Mapped[int] = mapped_column(Integer, nullable=False)

    unit: Mapped[str] = mapped_column(String(20), nullable=False)