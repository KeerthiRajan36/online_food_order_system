from sqlalchemy import Column,String,Integer
from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer,primary_key=True,index=True)
    username = Column(String(100),unique=True)
    email = Column(String(100),unique=True)
    password = Column(String(255))
    role = Column(String(50),default="Customer")
