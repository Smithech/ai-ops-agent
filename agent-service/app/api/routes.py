from fastapi import APIRouter
from fastapi import HTTPException
from langchain_core.messages import AIMessage
from langchain_core.messages import HumanMessage

from app.agent.agent import agent_executor
from app.agent.memory import memory_service
from app.core.logging import logger
from app.schemas.chat import ChatRequest
from app.schemas.chat import ChatResponse

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(
    payload: ChatRequest,
):
    logger.info(
        "chat_request_received",
        session_id=payload.session_id,
    )

    try:
        history = memory_service.get_recent_messages(
            payload.session_id
        )

        chat_history = []

        for msg in history:
            if msg["role"] == "user":
                chat_history.append(
                    HumanMessage(content=msg["content"])
                )

            else:
                chat_history.append(
                    AIMessage(content=msg["content"])
                )

        response = agent_executor.invoke(
            {
                "input": payload.message,
                "chat_history": chat_history,
            }
        )

        answer = response["output"]

        memory_service.save_message(
            session_id=payload.session_id,
            role="user",
            message=payload.message,
        )

        memory_service.save_message(
            session_id=payload.session_id,
            role="assistant",
            message=answer,
        )

        logger.info(
            "chat_request_completed",
            session_id=payload.session_id,
        )

        return ChatResponse(
            success=True,
            answer=answer
        )

    except Exception as exc:

        logger.error(
            "chat_request_failed",
            error=str(exc),
        )

        raise HTTPException(
            status_code=500,
            detail="Internal agent error",
        )