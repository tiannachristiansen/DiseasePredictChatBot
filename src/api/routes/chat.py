"""Chat endpoint"""

from fastapi import APIRouter

from src.api.schemas import ChatMessage, ChatResponse

router = APIRouter(prefix="/api/v1", tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
async def chat(message: ChatMessage) -> ChatResponse:
    """Chat endpoint for disease-related questions

    Args:
        message: Chat message from user

    Returns:
        Chat response with bot reply
    """
    # Placeholder implementation - will be replaced with LangChain integration
    follow_up_questions = [
        "Do you have any of the mentioned symptoms?",
        "When did these symptoms start?",
        "Would you like to schedule a consultation?",
    ]

    return ChatResponse(
        bot_response="I'm here to help with your health questions. Please provide more details about your symptoms.",
        conversation_id=message.conversation_id or "new-conversation",
        follow_up_questions=follow_up_questions,
    )
