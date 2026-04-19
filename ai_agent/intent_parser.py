def parse_intent(user_input):

    text = user_input.lower()
    params = {}

    # ✅ BRAND
    if "toyota" in text:
        params["brand"] = "toyota"
    elif "honda" in text:
        params["brand"] = "honda"
    elif "bmw" in text:
        params["brand"] = "bmw"

    # ✅ PRICE
    if "under" in text or "cheap" in text:
        params["max_price"] = 30000

    # ✅ MILEAGE
    if "mileage" in text or "best" in text:
        params["min_mileage"] = 25

    # ✅ TYPE
    if "suv" in text:
        params["car_type"] = "SUV"

    print("DEBUG INTENT:", params)

    return "search_cars", params