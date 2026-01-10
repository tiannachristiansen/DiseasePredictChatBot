"""Chatbot tests"""

import pytest


@pytest.mark.unit
def test_chat_message_schema():
    """Test chat message schema"""
    from src.api.schemas import ChatMessage

    message = ChatMessage(message="Hello, I need help")
    assert message.message == "Hello, I need help"
    assert message.conversation_id is None


@pytest.mark.unit
def test_chat_message_with_id():
    """Test chat message with conversation ID"""
    from src.api.schemas import ChatMessage

    message = ChatMessage(
        message="Follow-up question",
        conversation_id="conv-123",
    )
    assert message.conversation_id == "conv-123"


@pytest.mark.unit
def test_chat_message_empty():
    """Test empty chat message validation"""
    from pydantic import ValidationError

    from src.api.schemas import ChatMessage

    with pytest.raises(ValidationError):
        ChatMessage(message="")  # Empty message should fail


@pytest.mark.unit
def test_chat_response_schema():
    """Test chat response schema"""
    from src.api.schemas import ChatResponse

    response = ChatResponse(
        bot_response="I'm here to help!",
        conversation_id="conv-123",
        follow_up_questions=["Question 1?", "Question 2?"],
    )
    assert response.bot_response == "I'm here to help!"
    assert response.conversation_id == "conv-123"
    assert len(response.follow_up_questions) == 2
