from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.dependencies import (
    get_db,
    get_current_user
)

from app.models.restaurant import Restaurant

from app.schemas.food_item import (
    FoodItemCreate,
    FoodItemUpdate
)

from app.services.food_item import *

router = APIRouter(
    prefix="/food-items",
    tags=["Food Items"]
)

@router.post("/")
def add_food_item(
        food: FoodItemCreate,
        db: Session = Depends(get_db),
        user=Depends(get_current_user)
):

    restaurant = db.query(
        Restaurant
    ).filter(
        Restaurant.id ==
        food.restaurant_id
    ).first()

    if not restaurant:

        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    return create_food_item(
        db,
        food
    )

@router.get("/")
def view_food_items(
        skip: int = 0,
        limit: int = 10,
        db: Session = Depends(get_db)
):

    return get_food_items(
        db,
        skip,
        limit
    )

@router.get("/search")
def search_food(
        keyword: str,
        db: Session = Depends(get_db)
):

    return search_food_items(
        db,
        keyword
    )

@router.get("/{item_id}")
def get_single_food(
        item_id: int,
        db: Session = Depends(get_db)
):

    item = get_food_item(
        db,
        item_id
    )

    if not item:

        raise HTTPException(
            status_code=404,
            detail="Food item not found"
        )

    return item

@router.put("/{item_id}")
def edit_food_item(
        item_id: int,
        data: FoodItemUpdate,
        db: Session = Depends(get_db),
        user=Depends(get_current_user)
):

    item = get_food_item(
        db,
        item_id
    )

    if not item:

        raise HTTPException(
            status_code=404,
            detail="Food item not found"
        )

    return update_food_item(
        db,
        item,
        data
    )

@router.delete("/{item_id}")
def remove_food_item(
        item_id: int,
        db: Session = Depends(get_db),
        user=Depends(get_current_user)
):

    item = get_food_item(
        db,
        item_id
    )

    if not item:

        raise HTTPException(
            status_code=404,
            detail="Food item not found"
        )

    delete_food_item(
        db,
        item
    )

    return {
        "message":
        "Food item deleted successfully"
    }