from fastapi import APIRouter
from ai_agent.intent_parser import parse_intent
from mcp.router import mcp_router
from ai_agent.agent import format_response

router = APIRouter()

@router.post("/ask-ai")
def ask_ai(request: dict):
    user_input = request.get("query")

    intent, params = parse_intent(user_input)

    data = mcp_router(intent, params)

    return {
        "cars": data
    }