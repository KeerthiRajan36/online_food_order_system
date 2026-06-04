from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.dependencies import (
    get_db,
    get_current_user
)

from app.models.customer import Customer
from app.models.food_item import FoodItem

from app.schemas.order import (
    OrderCreate,
    OrderStatusUpdate
)

from app.services.order import *

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)

@router.post("/")
def place_order(order: OrderCreate,db: Session = Depends(get_db)):
    customer = db.query(Customer).filter(Customer.id ==order.customer_id).first()

    if not customer:

        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )
    total_amount = 0

    food_records = []

    for item in order.items:

        food = db.query(
            FoodItem
        ).filter(
            FoodItem.id ==
            item.food_item_id,
            FoodItem.is_deleted == False
        ).first()

        if not food:

            raise HTTPException(
                status_code=404,
                detail=f"Food Item {item.food_item_id} not found"
            )

        subtotal = (
            food.price *
            item.quantity
        )

        total_amount += subtotal

        food_records.append(
            {
                "food_id": food.id,
                "quantity": item.quantity,
                "price": food.price,
                "subtotal": subtotal
            }
        )
        new_order = create_order(
                    db,
                    order.customer_id,
                    total_amount
                )
        for item in food_records:

            create_order_item(
                db,
                new_order.id,
                item["food_id"],
                item["quantity"],
                item["price"],
                item["subtotal"]
            )

            return {
                "order_id": new_order.id,
                "customer_id": order.customer_id,
                "total_amount": total_amount,
                "status": "Pending"
            }
        
@router.get("/")
def view_orders(
        db: Session = Depends(get_db)
):

    return get_orders(db)

@router.get("/{order_id}")
def view_order(
        order_id: int,
        db: Session = Depends(get_db)
):

    order = get_order(
        db,
        order_id
    )

    if not order:

        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order

@router.put("/{order_id}/cancel")
def cancel_order(order_id: int,db: Session = Depends(get_db)):
    
    order = get_order(db,order_id )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )
    if order.status == "Delivered":

        raise HTTPException(
            status_code=400,
            detail="Delivered orders cannot be cancelled"
        )
    order.status = "Cancelled"

    db.commit()

    return {
        "message":
        "Order cancelled successfully"
    }

@router.put("/{order_id}/status")
def update_status(
        order_id: int,
        data: OrderStatusUpdate,
        db: Session = Depends(get_db),
        user=Depends(get_current_user)):
    order = get_order(db, order_id)

    if not order:

        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )
    if order.status == "Cancelled":

        raise HTTPException(
            status_code=400,
            detail="Cancelled orders cannot be modified"
        )
    allowed_status = [
                "Pending",
                "Preparing",
                "Out For Delivery",
                "Delivered",
                "Cancelled"
            ]
    
    if data.status not in allowed_status:

        raise HTTPException(
            status_code=400,
            detail="Invalid status"
        )
    return update_order_status(
                db,
                order,
                data.status
            )