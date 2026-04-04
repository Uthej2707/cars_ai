import requests

def search_cars_api(params):
    response = requests.get(
        "http://localhost:8000/cars",
        params=params
    )
    return response.json()