"""LangChain chatbot integration"""

from typing import Optional

from src.chatbot.prompts import FOLLOWUP_TEMPLATES, SYSTEM_PROMPT


class DiseasePredictChatbot:
    """Chatbot for disease prediction and health information"""

    def __init__(self):
        """Initialize chatbot"""
        self.system_prompt = SYSTEM_PROMPT
        self.conversation_history = []
        self.model_name = "gpt-3.5-turbo"

    def add_message(self, role: str, content: str) -> None:
        """Add message to conversation history

        Args:
            role: Message role (user or assistant)
            content: Message content
        """
        self.conversation_history.append({"role": role, "content": content})

    def get_followup_questions(self, context: Optional[str] = None) -> list[str]:
        """Generate follow-up questions

        Args:
            context: Optional context for generating questions

        Returns:
            List of follow-up questions
        """
        if context and "symptom" in context.lower():
            return [
                FOLLOWUP_TEMPLATES["duration"],
                FOLLOWUP_TEMPLATES["family_history"],
                FOLLOWUP_TEMPLATES["risk_factors"],
            ]

        return [
            FOLLOWUP_TEMPLATES["symptoms"],
            FOLLOWUP_TEMPLATES["prevention"],
            FOLLOWUP_TEMPLATES["consultation"],
        ]

    def reset_conversation(self) -> None:
        """Reset conversation history"""
        self.conversation_history = []

    def get_context(self) -> dict:
        """Get current conversation context

        Returns:
            Dictionary with conversation context
        """
        return {
            "model": self.model_name,
            "message_count": len(self.conversation_history),
            "system_prompt": self.system_prompt,
        }
