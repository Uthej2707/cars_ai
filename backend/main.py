from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from models.car import Car

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/cars")
def get_cars(
    brand: str = None,
    max_price: int = None,
    min_mileage: int = None,
    car_type: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(Car)

    if brand:
        query = query.filter(Car.brand.ilike(f"%{brand}%"))

    if max_price:
        query = query.filter(Car.price <= max_price)

    if min_mileage:
        query = query.filter(Car.mileage >= min_mileage)

    if car_type:
        query = query.filter(Car.type.ilike(f"%{car_type}%"))

    return query.all()