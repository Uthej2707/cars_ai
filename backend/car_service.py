from models.car import Car
from vector_db.pinecone_service import upsert_cars, semantic_search


# 🔹 DB Search
def fetch_cars(db, brand=None, max_price=None, min_mileage=None, car_type=None):
    query = db.query(Car)

    if brand:
        query = query.filter(Car.brand.ilike(f"%{brand}%"))

    if max_price is not None:
        query = query.filter(Car.price <= max_price)

    if min_mileage is not None:
        query = query.filter(Car.mileage >= min_mileage)

    if car_type:
        query = query.filter(Car.car_type.ilike(f"%{car_type}%"))

    return query.all()


# 🔹 Convert DB object → dictionary
def car_to_dict(car):
    return {
        "id": str(car.id),   # 🔥 IMPORTANT: Pinecone needs string IDs
        "brand": car.brand,
        "model": car.model,
        "price": car.price,
        "mileage": car.mileage,
        "year": car.year or 0,
        "type": car.car_type or ""
    }


# 🔹 Load all DB data → Pinecone (RUN THIS ONCE)
def load_data_to_pinecone(db):
    cars = db.query(Car).all()

    if not cars:
        print("❌ No cars found in DB")
        return

    car_dicts = [car_to_dict(car) for car in cars]

    upsert_cars(car_dicts)

    print(f"✅ Inserted {len(car_dicts)} cars into Pinecone")


# 🔹 Hybrid Search (DB + Pinecone)
def hybrid_search(db, query, brand=None, max_price=None, min_mileage=None, car_type=None):

    # Step 1: DB results
    db_results = fetch_cars(db, brand, max_price, min_mileage, car_type)
    db_results_dict = [car_to_dict(car) for car in db_results]

    # Step 2: Pinecone results
    vector_results = semantic_search(query) or []

    # Step 3: Merge results
    seen_ids = set()
    final_results = []

    # Add DB results first
    for car in db_results_dict:
        final_results.append(car)
        seen_ids.add(car["id"])

    # Add semantic results (avoid duplicates)
    for car in vector_results:
        if str(car.get("id")) not in seen_ids:
            final_results.append(car)

    return final_results