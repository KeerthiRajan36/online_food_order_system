from pydantic import BaseModel


class RestaurantCreate(BaseModel):

    name: str
    address: str
    phone: str


class RestaurantUpdate(BaseModel):

    name: str
    address: str
    phone: str


class RestaurantResponse(RestaurantCreate):

    id: int

    class Config:
        from_attributes = True