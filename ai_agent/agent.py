from ai_agent.intent_parser import parse_intent
from mcp.router import mcp_router
from openai import OpenAI


# ✅ OpenRouter Client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"
)


# 🔹 Generate AI response (IMPROVED PROMPT)
def generate_answer(query, cars):

    if not cars:
        return "No relevant cars found."

    context = ""

    for car in cars:
        brand = car.get("brand", "")
        model = car.get("model", "")
        year = car.get("year") or ""
        price = car.get("price") or ""
        mileage = car.get("mileage") or ""
        car_type = car.get("type") or ""

        context += (
            f"{brand} {model} {year}, "
            f"price ${price}, mileage {mileage} mpg, "
            f"type {car_type}.\n"
        )
    prompt = f"""
You are an expert car advisor.

Based on the following cars:

{context}

Answer the question:
"{query}"

Give:
- Best recommendations
- Explain WHY each car is good
- Keep it natural and user-friendly
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b:free",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


# 🔹 Detect semantic queries
def is_semantic_query(user_input):
    keywords = ["best", "comfortable", "long", "family", "luxury", "road", "trip"]

    return any(word in user_input.lower() for word in keywords)


# 🔹 MAIN AGENT
def run_agent(user_input):

    # Step 1: Intent Parsing
    intent, params = parse_intent(user_input)
    print("DEBUG INTENT:", intent, params)

    # Step 2: Smart Routing
    if is_semantic_query(user_input):
        print("DEBUG: Using HYBRID SEARCH")

        results = mcp_router("hybrid_search", {
            "query": user_input,
            "filters": params
        })

    else:
        print("DEBUG: Using DB SEARCH")

        results = mcp_router("search_cars", params)

    # Step 3: No results case
    if not results:
        return "No cars found based on your request."

    # Step 4: Generate LLM response
    answer = generate_answer(user_input, results)

    return answer