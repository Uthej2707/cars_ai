from fastapi import APIRouter
from pydantic import BaseModel
from ai_agent.agent import run_agent

router = APIRouter()

# ✅ Request model
class QueryRequest(BaseModel):
    query: str


@router.post("/ask-ai")
def ask_ai(request: QueryRequest):
    print("Incoming request:", request)  # 🔥 debug

    response = run_agent(request.query)

    return {"response": response}