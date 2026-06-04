from pydantic import BaseModel


class FoodItemCreate(BaseModel):

    restaurant_id: int
    name: str
    category: str
    price: float


class FoodItemUpdate(BaseModel):

    restaurant_id: int
    name: str
    category: str
    price: float


class FoodItemResponse(FoodItemCreate):

    id: int

    class Config:
        from_attributes = True