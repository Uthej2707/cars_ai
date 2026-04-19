from backend.car_service import fetch_cars
from database.db import SessionLocal

def search_cars_api(params):
    db = SessionLocal()

    cars = fetch_cars(
        db,
        brand=params.get("brand"),
        max_price=params.get("max_price"),
        min_mileage=params.get("min_mileage"),
        car_type=params.get("car_type")
    )

    db.close()

    return [
        {
            "brand": car.brand,
            "model": car.model,
            "price": car.price,
            "mileage": car.mileage,
            "car_type": car.car_type
        }
        for car in cars
    ]