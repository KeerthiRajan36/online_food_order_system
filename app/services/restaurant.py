from app.models.restaurant import Restaurant


def create_restaurant(
        db,
        restaurant
):

    db_restaurant = Restaurant(
        name=restaurant.name,
        address=restaurant.address,
        phone=restaurant.phone
    )

    db.add(db_restaurant)

    db.commit()

    db.refresh(db_restaurant)

    return db_restaurant

def get_restaurants(
        db
):

    return db.query(
        Restaurant
    ).filter(
        Restaurant.is_deleted == False
    ).all()

def get_restaurant(
        db,
        restaurant_id
):

    return db.query(
        Restaurant
    ).filter(
        Restaurant.id == restaurant_id,
        Restaurant.is_deleted == False
    ).first()

def update_restaurant(
        db,
        restaurant,
        data
):

    restaurant.name = data.name
    restaurant.address = data.address
    restaurant.phone = data.phone

    db.commit()

    db.refresh(restaurant)

    return restaurant

def delete_restaurant(
        db,
        restaurant
):

    restaurant.is_deleted = True

    db.commit()