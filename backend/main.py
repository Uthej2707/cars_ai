from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from models.car import Car

# ✅ FIRST create app
app = FastAPI()

# ✅ THEN add CORS (if you added earlier)
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ THEN import router
from backend.ai_api import router as ai_router

# ✅ THEN include router
app.include_router(ai_router)


# DB Dependency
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