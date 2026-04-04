from ai_agent.intent_parser import parse_intent
from mcp.router import mcp_router
from ai_agent.agent import format_response
from ai_agent.memory import save_context, get_context

print("🚗 Car AI with Memory Ready!")

while True:
    user_input = input("\nYou: ")

    # Get previous context
    context = get_context()

    intent, params = parse_intent(user_input)

    # 🔥 Context logic
    if "cheaper" in user_input.lower() and context["last_results"]:
        params["max_price"] = min(car["price"] for car in context["last_results"])

    data = mcp_router(intent, params)

    save_context(user_input, data)

    response = format_response(data)

    print("\nAI:", response)