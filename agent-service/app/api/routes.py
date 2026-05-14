from fastapi import APIRouter
from fastapi import HTTPException

from app.agent.agent import agent_executor
from app.schemas.chat import ChatRequest
from app.schemas.chat import ChatResponse

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(
    payload: ChatRequest,
):
    try:
        response = agent_executor.invoke(
            {
                "input": payload.message,
            }
        )

        return ChatResponse(
            answer=response["output"],
        )

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=str(exc),
        )