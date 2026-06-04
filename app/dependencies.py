from app.core.database import SessionLocal
from fastapi import Depends,HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.security import OAuth2PasswordBearer
from jose import jwt,JWTError

from app.core.security import (
    SECRET_KEY,
    ALGORITHM
)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    return payload


# # 
# oauth2_scheme = OAuth2PasswordBearer(
#     tokenUrl="/auth/login"
# )

# def get_current_user(
#     token:str=Depends(oauth2_scheme)):

#     credentials_exception = HTTPException(
#         status_code=401,
#         detail="Could not validate token"
#     )

#     try:

#         payload = jwt.decode(
#             token,
#             SECRET_KEY,
#             algorithms=[ALGORITHM]
#         )

#         username = payload.get("sub")

#         if username is None:
#             raise credentials_exception

#         return username

#     except JWTError:
#         raise credentials_exception