from app.models.customer import Customer


def create_customer(
        db,
        customer
):

    new_customer = Customer(
        user_id=customer.user_id,
        full_name=customer.full_name,
        phone=customer.phone,
        address=customer.address
    )

    db.add(new_customer)

    db.commit()

    db.refresh(new_customer)

    return new_customer

def get_customers(db):

    return db.query(
        Customer
    ).all()

def get_customer(
        db,
        customer_id
):

    return db.query(
        Customer
    ).filter(
        Customer.id == customer_id
    ).first()

