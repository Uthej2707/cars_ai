from mcp.tools import search_cars_api
from backend.car_service import hybrid_search
from database.db import get_db


def mcp_router(intent, params):

    print("DEBUG MCP:", intent, params)

    # 🔹 DB Search
    if intent == "search_cars":
        print("DEBUG: DB search triggered")
        return search_cars_api(params)

    # 🔹 Hybrid Search (DB + Pinecone)
    elif intent == "hybrid_search":
        print("DEBUG: Hybrid search triggered")

        db = next(get_db())

        return hybrid_search(
            db,
            params.get("query"),
            brand=params.get("brand"),
            max_price=params.get("max_price"),
            min_mileage=params.get("min_mileage"),
            fuel_type=params.get("fuel_type")   # ✅ FIX HERE
        )

    return []