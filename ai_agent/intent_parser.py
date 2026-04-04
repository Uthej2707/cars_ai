import os
import json

try:
    from openai import OpenAI
    client = OpenAI(api_key="your-api-key")  # keep or remove later
    USE_LLM = True
except:
    USE_LLM = False


def parse_intent(user_input):

    if USE_LLM:
        try:
            prompt = f"""
            Extract car search parameters from this query:

            Query: "{user_input}"

            Return ONLY JSON:
            {{
              "brand": null or string,
              "max_price": null or number,
              "min_mileage": null or number,
              "car_type": null or string
            }}
            """

            response = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[{"role": "user", "content": prompt}]
            )

            content = response.choices[0].message.content.strip()

            return "search_cars", json.loads(content)

        except Exception as e:
            print("LLM failed, using fallback:", e)

    # 🔥 FALLBACK LOGIC (always works)
    text = user_input.lower()
    params = {}

    if "toyota" in text:
        params["brand"] = "Toyota"
    if "honda" in text:
        params["brand"] = "Honda"
    if "bmw" in text:
        params["brand"] = "BMW"

    if "under" in text or "cheap" in text:
        params["max_price"] = 30000

    if "mileage" in text or "best" in text:
        params["min_mileage"] = 25

    if "suv" in text:
        params["car_type"] = "SUV"

    return "search_cars", params