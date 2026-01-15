from fastapi import APIRouter
from services.graph_rag import graph_rag_answer

router = APIRouter(prefix="/rag", tags=["GraphRAG"])


@router.post("/ask")
def ask_question(payload: dict):
    question = payload.get("question", "")
    user_goal = payload.get("goal")
    max_budget = payload.get("max_budget")

    return graph_rag_answer(
        question=question,
        user_goal=user_goal,
        max_budget=max_budget
    )
