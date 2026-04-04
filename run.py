from ai_agent.intent_parser import parse_intent
from mcp.router import mcp_router
from ai_agent.agent import format_response

print("🚗 Car AI is ready! Type your query:")

while True:
    user_input = input("\nYou: ")

    intent, params = parse_intent(user_input)

    data = mcp_router(intent, params)

    response = format_response(data)

    print("\nAI:", response)