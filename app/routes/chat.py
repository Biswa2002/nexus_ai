from fastapi import APIRouter
from pydantic import BaseModel

from app.services.llm_service import gemini_service

router = APIRouter()


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
def chat(request: ChatRequest):

    answer = gemini_service.generate_response(
        request.message
    )

    return {
        "response": answer
    }