from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from app.core.security import create_access_token, verify_password
from app.dependencies import get_db
from app.models.user import User
from app.services.auth import register_user
from app.schemas.auth import *

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/register")
def register(user:RegisterUser,db :Session =Depends(get_db)):

    exist_user = db.query(User).filter(User.username == user.username).first()

    if exist_user:
        raise HTTPException(
            status_code=400,
            detail="User Already exists"
        )

    return register_user(db,user)

@router.post("/login")
def user_login(user:UserLogin,db:Session=Depends(get_db)):
    exist_user =  db.query(User).filter(User.email == user.email).first()

    if not exist_user:
        raise HTTPException(
            status_code=400,
            detail="Invalid Credentials"
        )
    if not verify_password(user.password,exist_user.password):
        raise HTTPException(
            status_code=401,
            detail="Invalid Credentials"
        )
    
    token = create_access_token({"sub":exist_user.username})

    return{
        "access_token":token,
        "token_type":"bearer"
    }