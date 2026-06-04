from pydantic import BaseModel
from typing import List


class OrderItemRequest(BaseModel):
    food_item_id: int
    quantity: int


class OrderCreate(BaseModel):
    customer_id: int
    items: List[OrderItemRequest]


class OrderStatusUpdate(BaseModel):
    status: str