from app.models.order import Order
from app.models.order_item import OrderItem


def create_order(
        db,
        customer_id,
        total_amount
):

    order = Order(
        customer_id=customer_id,
        total_amount=total_amount,
        status="Pending"
    )

    db.add(order)

    db.commit()

    db.refresh(order)

    return order

def create_order_item(
        db,
        order_id,
        food_item_id,
        quantity,
        price,
        subtotal
):

    order_item = OrderItem(
        order_id=order_id,
        food_item_id=food_item_id,
        quantity=quantity,
        price=price,
        subtotal=subtotal
    )

    db.add(order_item)

    db.commit()

    db.refresh(order_item)

    return order_item

def get_orders(db):

    return db.query(
        Order
    ).all()

def get_order(
        db,
        order_id
):

    return db.query(
        Order
    ).filter(
        Order.id == order_id
    ).first()

def update_order_status(
        db,
        order,
        status
):

    order.status = status

    db.commit()

    db.refresh(order)

    return order