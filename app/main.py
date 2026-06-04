from fastapi import FastAPI

from app.core.database import (
    Base,
    engine
)

from app.routers import (
    auth,
    restaurant,
    food_item,
    customer,
    order
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Online Food Ordering System",
    version="1.0"
)

app.include_router(auth.router)
app.include_router(restaurant.router)
app.include_router(food_item.router)
app.include_router(customer.router)
app.include_router(order.router)