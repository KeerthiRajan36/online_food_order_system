from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.dependencies import get_db

from app.models.user import User

from app.schemas.customer import CustomerCreate

from app.services.customer import *

router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)

@router.post("/")
def add_customer(
        customer: CustomerCreate,
        db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.id == customer.user_id
    ).first()

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return create_customer(
        db,
        customer
    )

@router.get("/")
def view_customers(
        db: Session = Depends(get_db)
):

    return get_customers(db)

@router.get("/{customer_id}")
def get_single_customer(
        customer_id: int,
        db: Session = Depends(get_db)
):

    customer = get_customer(
        db,
        customer_id
    )

    if not customer:

        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer

