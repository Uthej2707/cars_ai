from models.car import Car
from vector_db.pinecone_service import upsert_cars, semantic_search


# 🔹 DB Search
def fetch_cars(db, brand=None, max_price=None, min_mileage=None, fuel_type=None):
    query = db.query(Car)

    if brand:
        query = query.filter(Car.brand.ilike(f"%{brand}%"))

    if max_price is not None:
        query = query.filter(Car.price <= max_price)

    if min_mileage is not None:
        query = query.filter(Car.km_driven >= min_mileage)

    if fuel_type:
        query = query.filter(Car.fuel_type.ilike(f"%{fuel_type}%"))

    return query.all()


# 🔹 Convert DB object → dictionary
def car_to_dict(car):
    return {
        "id": str(car.id),
        "brand": car.brand,
        "model": car.model,
        "price": car.price,
        "mileage": car.km_driven,
        "year": car.make_year or 0,
        "fuel_type": car.fuel_type
    }


# 🔹 Ranking Logic (🔥 MOST IMPORTANT ADDITION)
def rank_cars(cars):
    scored = []

    for car in cars:
        price = car.get("price") or 0
        mileage = car.get("mileage") or 0
        year = car.get("year") or 0

        # Normalize
        price_score = (2000000 - price) / 2000000
        mileage_score = (100000 - mileage) / 100000
        year_score = (year - 2000) / 25

        # 🔥 NEW LOGIC: prioritize quality over cheapness
        score = (
            year_score * 0.6 +      # newest cars dominate
            mileage_score * 0.25 +  # low usage
            price_score * 0.15      # price matters less
        )

        scored.append((score, car))

    scored.sort(reverse=True, key=lambda x: x[0])

    return [car for _, car in scored]

# 🔹 Load all DB data → Pinecone
def load_data_to_pinecone(db):
    cars = db.query(Car).all()

    if not cars:
        print("❌ No cars found in DB")
        return

    car_dicts = [car_to_dict(car) for car in cars]

    upsert_cars(car_dicts)

    print(f"✅ Inserted {len(car_dicts)} cars into Pinecone")


# 🔹 Hybrid Search (DB + Pinecone + Ranking)
def hybrid_search(db, query, brand=None, max_price=None, min_mileage=None, fuel_type=None):

    # Step 1: DB results
    db_results = fetch_cars(db, brand, max_price, min_mileage, fuel_type)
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

    # 🔥 Step 4: Rank results (IMPORTANT)
    final_results = rank_cars(final_results)

    return final_results