from backend.car_service import fetch_cars
from database.db import SessionLocal


def search_cars_api(params):
    db = SessionLocal()

    cars = fetch_cars(
        db,
        brand=params.get("brand"),
        max_price=params.get("max_price"),
        min_mileage=params.get("min_mileage"),
        fuel_type=params.get("fuel_type")   # ✅ FIX
    )

    db.close()

    return [
        {
            "brand": car.brand,
            "model": car.model,
            "price": car.price,
            "mileage": car.km_driven,       # ✅ FIX
            "year": car.make_year,          # ✅ FIX
            "fuel_type": car.fuel_type      # ✅ NEW
        }
        for car in cars
    ]