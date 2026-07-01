
from sqlalchemy import Column, String, Integer
from database import Base

class Drink(Base):
    __tablename__ = "drinks"
    id = Column(Integer, primary_key=True, index=True) # primary key means to auto increment
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)