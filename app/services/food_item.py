from app.models.food_item import FoodItem


def create_food_item(
        db,
        food
):

    item = FoodItem(
        restaurant_id=food.restaurant_id,
        name=food.name,
        category=food.category,
        price=food.price
    )

    db.add(item)

    db.commit()

    db.refresh(item)

    return item

def get_food_items(
        db,
        skip=0,
        limit=10
):

    return db.query(
        FoodItem
    ).filter(
        FoodItem.is_deleted == False
    ).offset(skip).limit(limit).all()

def get_food_item(
        db,
        item_id
):

    return db.query(
        FoodItem
    ).filter(
        FoodItem.id == item_id,
        FoodItem.is_deleted == False
    ).first()

def update_food_item(
        db,
        item,
        data
):

    item.restaurant_id = data.restaurant_id
    item.name = data.name
    item.category = data.category
    item.price = data.price

    db.commit()

    db.refresh(item)

    return item

def delete_food_item(
        db,
        item
):

    item.is_deleted = True

    db.commit()

def search_food_items(
        db,
        keyword
):

    return db.query(
        FoodItem
    ).filter(
        FoodItem.name.ilike(
            f"%{keyword}%"
        ),
        FoodItem.is_deleted == False
    ).all()