from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.dependencies import get_current_user

from app.schemas.restaurant import (
    RestaurantCreate,
    RestaurantUpdate
)

from app.services.restaurant import *

router = APIRouter(
    prefix="/restaurants",
    tags=["Restaurants"]
)

@router.post("/")
def add_restaurant(
        restaurant: RestaurantCreate,
        db: Session = Depends(get_db),
        user=Depends(get_current_user)
):

    return create_restaurant(
        db,
        restaurant
    )

@router.get("/")
def view_restaurants(
        db: Session = Depends(get_db)
):

    return get_restaurants(db)

@router.get("/{restaurant_id}")
def get_single_restaurant(
        restaurant_id: int,
        db: Session = Depends(get_db)
):

    restaurant = get_restaurant(
        db,
        restaurant_id
    )

    if not restaurant:

        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    return restaurant

@router.put("/{restaurant_id}")
def edit_restaurant(
        restaurant_id: int,
        data: RestaurantUpdate,
        db: Session = Depends(get_db),
        user=Depends(get_current_user)
):

    restaurant = get_restaurant(
        db,
        restaurant_id
    )

    if not restaurant:

        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    return update_restaurant(
        db,
        restaurant,
        data
    )

@router.delete("/{restaurant_id}")
def remove_restaurant(
        restaurant_id: int,
        db: Session = Depends(get_db),
        user=Depends(get_current_user)
):

    restaurant = get_restaurant(
        db,
        restaurant_id
    )

    if not restaurant:

        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    delete_restaurant(
        db,
        restaurant
    )

    return {
        "message":
        "Restaurant deleted successfully"
    }