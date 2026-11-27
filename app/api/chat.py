
from fastapi import APIRouter, HTTPException

from app.schemas.chat_schema import ChatRequest, ChatResponse
from app.services.llm_service import llm_service
from app.core.prompts import KIDSAFE_SYSTEM_PROMPT
import logging

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)# chia aip thành từng model riêng
logger = logging.getLogger(__name__)

@router.post(
    "",
    response_model=ChatResponse
)# khai báo post 



async def chat(request: ChatRequest):
    """
    Receive a user message and generate a KidSafe response.
    """

    try:
        answer = await llm_service.generate_response(
            user_message=request.message,#user_message: Tin nhắn của trẻ. 
            system_prompt=KIDSAFE_SYSTEM_PROMPT #system_prompt: Các quy tắc an toàn và hướng dẫn hành vi của KidSafe
        )# để LLMService sẽ gọi OpenAI Responses API

        return ChatResponse(
            response=answer,
            model=llm_service.model
        )

    except Exception:
        logger.exception("Error while generating chat response")

    raise HTTPException(
        status_code=503,
        detail="Chat service is temporarily unavailable."
    )


