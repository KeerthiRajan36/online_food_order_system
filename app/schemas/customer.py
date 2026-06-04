from pydantic import BaseModel


class CustomerCreate(BaseModel):

    user_id: int
    full_name: str
    phone: str
    address: str
    role:str


class CustomerResponse(CustomerCreate):

    id: int

    class Config:
        from_attributes = True