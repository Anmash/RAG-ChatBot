from fastapi import APIRouter, HTTPException
from langchain_core.messages import HumanMessage
from app.agent.graph import run_agent
from app.schemas.chat import ChatRequest, ChatResponse
from app.core.logging_config import get_logger

router = APIRouter(prefix="/chat", tags=["Chat"])
logger = get_logger(__name__)

@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest):
    logger.info("Chat request received | thread_id=%s", request.thread_id)

    try:
        result = run_agent(messages=[HumanMessage(content=request.message)],thread_id=request.thread_id,)
        answer = result["messages"][-1].content
        if not isinstance(answer, str):
            raise ValueError("Agent returned a non-text response.")
        logger.info("Chat request completed | thread_id=%s", request.thread_id)
        return ChatResponse(answer=answer,thread_id=request.thread_id,)

    except Exception:
        logger.exception("Chat request failed | thread_id=%s",request.thread_id,)
        raise HTTPException(status_code=500,detail="The assistant could not process your request. Please try again.",) from None