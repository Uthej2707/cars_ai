def rank_cars(cars):
    return sorted(cars, key=lambda x: (-x.get("mileage", 0), x.get("price", 0)))

def format_response(data):
    if not data:
        return "No cars found."

    ranked = rank_cars(data)

    result = "\n🚗 Top Recommended Cars:\n"

    for car in ranked[:5]:
        result += f"{car['name']} ({car['brand']}) - ${car['price']} | {car['mileage']} MPG\n"

    return result