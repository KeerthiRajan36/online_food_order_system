from sqlalchemy import Column, Integer, String
from sqlalchemy import Float, ForeignKey
from sqlalchemy import Boolean

from app.core.database import Base


class FoodItem(Base):

    __tablename__ = "food_items"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    restaurant_id = Column(
        Integer,
        ForeignKey("restaurants.id")
    )

    name = Column(
        String(100),
        nullable=False
    )

    category = Column(
        String(50),
        nullable=False
    )

    price = Column(
        Float,
        nullable=False
    )

    is_deleted = Column(
        Boolean,
        default=False
    )