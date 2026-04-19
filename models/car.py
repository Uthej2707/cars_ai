from sqlalchemy import Column, Integer, String, Boolean, Date
from database.db import Base


class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, index=True)

    # Basic Info
    brand = Column(String)
    model = Column(String)
    transmission = Column(String)

    # Year Info
    make_year = Column(Integer)
    reg_year = Column(Date)

    # Engine & Fuel
    fuel_type = Column(String)
    engine_capacity = Column(Integer)

    # Usage
    km_driven = Column(Integer)
    ownership = Column(String)

    # Pricing
    price = Column(Integer)
    overall_cost = Column(Integer)

    # Features
    has_insurance = Column(Boolean)
    spare_key = Column(Boolean)

    # Registration
    reg_number = Column(String)

    # Title / Description
    title = Column(String)