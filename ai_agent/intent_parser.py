def parse_intent(text):
    text = text.lower()

    intent = "search_cars"
    params = {}

    # Brand detection
    if "toyota" in text:
        params["brand"] = "Toyota"
    elif "honda" in text:
        params["brand"] = "Honda"
    elif "bmw" in text:
        params["brand"] = "BMW"

    # Price detection
    if "under" in text:
        params["max_price"] = 30000

    # Mileage detection
    if "mileage" in text or "best" in text:
        params["min_mileage"] = 25

    # Type detection
    if "suv" in text:
        params["car_type"] = "SUV"

    return intent, params