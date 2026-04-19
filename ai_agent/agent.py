from ai_agent.intent_parser import parse_intent
from mcp.router import mcp_router
from openai import OpenAI


# ✅ OpenRouter Client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=""   # ⚠️ don't expose publicly
)


# 🔹 Generate AI response (STRICT + DEBUG + SAFE)
def generate_answer(query, cars):

    if not cars:
        return "No relevant cars found."

    # Build clean structured context
    context = ""
    for i, car in enumerate(cars[:10], 1):
        context += (
            f"{i}. {car.get('brand')} {car.get('model')} "
            f"(Year: {car.get('year')}, Price: ${car.get('price')}, "
            f"Mileage: {car.get('mileage')}, Fuel: {car.get('fuel_type')})\n"
        )

    prompt = f"""
You are a STRICT car assistant.

RULES:
- ONLY use cars from the list below
- DO NOT add new cars
- DO NOT guess or hallucinate
- If data missing → say "Not available"

User Query:
{query}

Cars:
{context}

Task:
- Recommend best cars
- Explain briefly WHY
- Keep answer short
"""

    try:
        print("🚀 Calling LLM...")

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b:free",   # ✅ your model
            messages=[{"role": "user", "content": prompt}]
        )

        print("✅ LLM SUCCESS")

        return response.choices[0].message.content

    except Exception as e:
        print("❌ LLM ERROR:", e)

        # 🔥 fallback (VERY IMPORTANT)
        return fallback_response(cars)


# 🔹 Fallback (NO LLM)
def fallback_response(cars):

    response = "Here are some cars:\n\n"

    for i, car in enumerate(cars[:10], 1):
        response += (
            f"{i}. {car['brand']} {car['model']} - "
            f"${car['price']} | {car['mileage']} km driven\n"
        )

    return response


# 🔹 Detect semantic queries
def is_semantic_query(user_input):
    keywords = ["best", "comfortable", "long", "family", "luxury", "trip"]

    return any(word in user_input.lower() for word in keywords)


# 🔹 MAIN AGENT
def run_agent(user_input):

    # Step 1: Intent Parsing
    intent, params = parse_intent(user_input)
    print("DEBUG INTENT:", intent, params)

    # Step 2: Smart Routing
    if is_semantic_query(user_input):
        print("DEBUG: Using HYBRID SEARCH")

        # ✅ FIX: remove "filters"
        results = mcp_router("hybrid_search", {
            "query": user_input,
            **params
        })

    else:
        print("DEBUG: Using DB SEARCH")

        results = mcp_router("search_cars", params)

    # Step 3: No results
    if not results:
        return "No cars found based on your request."

    # Step 4: Generate answer
    return generate_answer(user_input, results)