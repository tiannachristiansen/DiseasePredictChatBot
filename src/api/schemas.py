"""API Schemas - Pydantic models for request/response validation"""

from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator


class PatientData(BaseModel):
    """Patient data for disease prediction"""

    age: int = Field(..., ge=1, le=150)
    gender: str = Field(..., pattern="^[MF]$")
    bmi: float = Field(..., ge=10, le=60)
    glucose: float = Field(..., ge=0, le=300)
    blood_pressure: float = Field(..., ge=0, le=200)
    insulin: float = Field(..., ge=0, le=500)
    pregnancies: int = Field(default=0, ge=0, le=20)
    dpf: float = Field(..., ge=0, le=2.0)

    @field_validator("age")
    @classmethod
    def validate_age(cls, v: int) -> int:
        if v < 18 or v > 120:
            raise ValueError("Age must be between 18 and 120")
        return v

    @field_validator("bmi")
    @classmethod
    def validate_bmi(cls, v: float) -> float:
        if v < 12 or v > 60:
            raise ValueError("BMI must be between 12 and 60")
        return v

    @field_validator("gender")
    @classmethod
    def validate_gender(cls, v: str) -> str:
        if v not in ["M", "F"]:
            raise ValueError("Gender must be 'M' or 'F'")
        return v

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "age": 45,
                "gender": "M",
                "bmi": 28.5,
                "glucose": 120,
                "blood_pressure": 130,
                "insulin": 95,
                "pregnancies": 0,
                "dpf": 0.33,
            }
        }
    )


class PredictionResponse(BaseModel):
    """Prediction response model"""

    disease_risk: str = Field(..., description="Risk level: Low, Medium, High")
    risk_score: float = Field(..., ge=0, le=1, description="Probability score")
    confidence: float = Field(..., ge=0, le=1, description="Model confidence")
    recommendation: str = Field(..., description="Health recommendation")
    model_version: str = Field(default="1.0.0", description="Model version used")

    @field_validator("disease_risk")
    @classmethod
    def validate_risk_level(cls, v: str) -> str:
        if v not in ["Low", "Medium", "High"]:
            raise ValueError("Risk level must be Low, Medium, or High")
        return v

    model_config = ConfigDict(
        protected_namespaces=(),
        json_schema_extra={
            "example": {
                "disease_risk": "Low",
                "risk_score": 0.25,
                "confidence": 0.95,
                "recommendation": "Continue current healthy lifestyle",
                "model_version": "1.0.0",
            }
        },
    )


class ChatMessage(BaseModel):
    """Chat message from user"""

    message: str = Field(..., min_length=1, description="User message")
    conversation_id: Optional[str] = Field(
        default=None, description="Conversation ID for context"
    )

    @field_validator("message")
    @classmethod
    def validate_message(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Message cannot be empty")
        return v.strip()

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "message": "What are the symptoms of diabetes?",
                "conversation_id": "conv-123abc",
            }
        }
    )


class ChatResponse(BaseModel):
    """Chat response from bot"""

    bot_response: str = Field(..., description="Bot response to user")
    conversation_id: str = Field(..., description="Conversation ID")
    follow_up_questions: list[str] = Field(
        default_factory=list, description="Suggested follow-up questions"
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "bot_response": "Diabetes symptoms include increased thirst...",
                "conversation_id": "conv-123abc",
                "follow_up_questions": [
                    "What are risk factors?",
                    "How is it prevented?",
                ],
            }
        }
    )
