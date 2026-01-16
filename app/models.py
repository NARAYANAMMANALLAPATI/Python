from sqlalchemy import Column, Integer, String
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True)
    password = Column(String)

class GenericModel(Base):
    __tablename__ = "generic_data"
    id = Column(Integer, primary_key=True, index=True)
    module = Column(String)
    title = Column(String)
    description = Column(String)
