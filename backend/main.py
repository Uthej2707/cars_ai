from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal

# ✅ Create FastAPI app
app = FastAPI()

# ✅ Add CORS Middleware
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Import routers
from backend.ai_api import router as ai_router

# ✅ Include routers
app.include_router(ai_router)


# ✅ DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ✅ Import service layer (IMPORTANT)
from backend.car_service import fetch_cars


# ✅ Cars API (Clean + Structured)
@app.get("/cars")
def get_cars(
    brand: str = None,
    max_price: int = None,
    min_mileage: int = None,
    car_type: str = None,
    db: Session = Depends(get_db)
):
    cars = fetch_cars(
        db,
        brand=brand,
        max_price=max_price,
        min_mileage=min_mileage,
        car_type=car_type
    )

    # ✅ Convert DB objects → JSON response
    return [
        {
            "id": car.id,
            "brand": car.brand,
            "model": car.model,
            "year": car.year,
            "price": car.price,
            "mileage": car.mileage,
            "car_type": car.car_type
        }
        for car in cars
    ]