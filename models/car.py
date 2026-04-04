from sqlalchemy import Column, Integer, String
from database.db import Base

class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    brand = Column(String)
    price = Column(Integer)
    mileage = Column(Integer)
    type = Column(String)