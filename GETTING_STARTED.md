# 🚀 Getting Started - Building Your Disease Prediction Chatbot

This guide walks you through building your chatbot from the ground up, starting with local development.

## 📋 Prerequisites

Before you start, ensure you have:
- Python 3.11+ installed
- Git installed with credentials configured
- Docker & Docker Compose (optional, but recommended)
- A text editor or IDE (VS Code recommended)
- Virtual environment knowledge

## Step 1: Initial Setup (15 minutes)

### 1.1 Clone and Configure Your Repository

```powershell
cd "C:\Users\tiann\OneDrive\Projects\DiseasePredictChatBot"

# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -e ".[dev]"

# Copy environment file
cp .env.example .env
```

### 1.2 Configure Environment Variables

Edit `.env` with your settings:
```env
ENVIRONMENT=development
DEBUG=True
DATABASE_URL=postgresql://disease_user:secure_password@localhost:5432/disease_predict_db
OPENAI_API_KEY=your-actual-key-here
JWT_SECRET=your-dev-secret-key
```

### 1.3 Set Up Pre-commit Hooks

```powershell
pre-commit install
```

## Step 2: Database Setup (10 minutes)

### 2.1 Start PostgreSQL with Docker Compose

```powershell
docker-compose -f docker/docker-compose.yml up -d
```

Verify it's running:
```powershell
docker-compose -f docker/docker-compose.yml ps
```

You should see:
- `disease-predict-db` (PostgreSQL)
- `disease-predict-api` (API container - skip this for now)
- `disease-predict-prometheus` (Prometheus)

### 2.2 Verify Database Connection

```powershell
# Test PostgreSQL connection
psql -U disease_user -h localhost -d disease_predict_db -c "SELECT 1;"
```

If successful, you'll see `?column? = 1`

## Step 3: Create Project Structure (5 minutes)

Create the source code directories:

```powershell
# From project root
mkdir src\api\routes
mkdir src\models
mkdir src\chatbot
mkdir src\database
mkdir tests
mkdir scripts
mkdir notebooks
mkdir models
mkdir data\{raw,processed}
```

## Step 4: Create Core API Files (45 minutes)

### 4.1 Create `src/api/main.py` - FastAPI Application

```python
"""
Disease Prediction ChatBot - FastAPI Application
"""

from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.api import routes
from src.database.connection import init_db


@asynccontextmanager
async def lifespan(app: FastAPI) -> Any:
    """Application lifespan context manager"""
    # Startup
    print("Starting up Disease Predict ChatBot...")
    await init_db()
    yield
    # Shutdown
    print("Shutting down...")


# Initialize FastAPI app
app = FastAPI(
    title="Disease Predict ChatBot API",
    description="AI-powered disease risk prediction using Random Forest",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS configuration
origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check endpoint
@app.get("/health", tags=["Health"])
async def health_check() -> dict[str, str]:
    """Health check endpoint"""
    return {"status": "healthy", "service": "disease-predict-api"}


@app.get("/", tags=["Root"])
async def root() -> dict[str, str]:
    """Root endpoint"""
    return {"message": "Disease Prediction ChatBot API", "docs": "/docs"}


# Include routers
app.include_router(routes.health.router, prefix="/api/v1", tags=["Health"])
app.include_router(routes.predict.router, prefix="/api/v1", tags=["Predictions"])
app.include_router(routes.chat.router, prefix="/api/v1", tags=["Chat"])


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### 4.2 Create `src/api/schemas.py` - Pydantic Models

```python
"""
Data validation schemas for the API
"""

from typing import Optional

from pydantic import BaseModel, Field


class PatientData(BaseModel):
    """Patient health data for prediction"""

    age: int = Field(..., ge=0, le=150, description="Age in years")
    gender: str = Field(..., pattern="^[MFO]$", description="M, F, or O")
    bmi: float = Field(..., ge=10, le=60, description="Body Mass Index")
    glucose: int = Field(..., ge=50, le=300, description="Blood glucose level")
    blood_pressure: int = Field(..., ge=50, le=200, description="Systolic BP")
    insulin: float = Field(..., ge=0, le=900, description="Insulin level")
    pregnancies: int = Field(default=0, ge=0, description="Number of pregnancies")
    dpf: float = Field(..., ge=0, le=3, description="Diabetes Pedigree Function")

    class Config:
        json_schema_extra = {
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


class PredictionResponse(BaseModel):
    """Disease prediction response"""

    disease_risk: str  # "Low", "Medium", "High"
    risk_score: float = Field(..., ge=0, le=1, description="Risk score 0-1")
    confidence: float = Field(..., ge=0, le=1, description="Model confidence")
    recommendation: str
    model_version: str


class ChatMessage(BaseModel):
    """Chat message"""

    message: str = Field(..., min_length=1, max_length=1000)
    conversation_id: Optional[str] = None


class ChatResponse(BaseModel):
    """Chat response"""

    bot_response: str
    conversation_id: str
    follow_up_questions: Optional[list[str]] = None
```

### 4.3 Create `src/api/routes/health.py`

```python
"""Health check routes"""

from fastapi import APIRouter, status

router = APIRouter()


@router.get("/health/detailed", status_code=status.HTTP_200_OK)
async def detailed_health() -> dict:
    """Detailed health information"""
    return {
        "status": "healthy",
        "service": "disease-predict-api",
        "version": "1.0.0",
        "database": "connected",
    }
```

### 4.4 Create `src/api/routes/predict.py`

```python
"""Disease prediction routes"""

from fastapi import APIRouter, HTTPException, status

from src.api.schemas import PatientData, PredictionResponse
from src.models.random_forest_model import DiseasePredictor

router = APIRouter()

# Initialize predictor (will load model on first use)
predictor = DiseasePredictor()


@router.post(
    "/predict",
    response_model=PredictionResponse,
    status_code=status.HTTP_200_OK,
)
async def predict_disease_risk(patient_data: PatientData) -> PredictionResponse:
    """
    Predict disease risk based on patient data

    - **age**: Patient age (0-150)
    - **gender**: M, F, or O
    - **bmi**: Body Mass Index (10-60)
    - **glucose**: Blood glucose level (50-300)
    - **blood_pressure**: Systolic BP (50-200)
    - **insulin**: Insulin level (0-900)
    - **pregnancies**: Number of pregnancies (0+)
    - **dpf**: Diabetes Pedigree Function (0-3)
    """
    try:
        prediction = predictor.predict(patient_data)
        return prediction
    except FileNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Model not loaded: {str(e)}",
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Prediction error: {str(e)}",
        )
```

### 4.5 Create `src/api/routes/chat.py`

```python
"""Chat routes"""

from fastapi import APIRouter, HTTPException, status

from src.api.schemas import ChatMessage, ChatResponse
from src.chatbot.chain import DiseasePredictChatbot

router = APIRouter()

# Initialize chatbot
chatbot = DiseasePredictChatbot()


@router.post("/chat", response_model=ChatResponse, status_code=status.HTTP_200_OK)
async def chat(message: ChatMessage) -> ChatResponse:
    """
    Chat with the disease prediction assistant

    The chatbot can help collect patient data and provide health insights.
    """
    try:
        response = await chatbot.process_message(
            message.message, message.conversation_id
        )
        return response
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Chat error: {str(e)}",
        )
```

## Step 5: Create Model Files (30 minutes)

### 5.1 Create `src/models/random_forest_model.py`

```python
"""Random Forest disease prediction model"""

import pickle
from pathlib import Path
from typing import Optional

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler

from src.api.schemas import PatientData, PredictionResponse


class DiseasePredictor:
    """Disease prediction using Random Forest"""

    def __init__(self, model_path: str = "models/random_forest_model.pkl"):
        self.model_path = Path(model_path)
        self.model: Optional[RandomForestClassifier] = None
        self.scaler: Optional[StandardScaler] = None
        self.feature_names = [
            "age",
            "gender",
            "bmi",
            "glucose",
            "blood_pressure",
            "insulin",
            "pregnancies",
            "dpf",
        ]

    def load_model(self) -> None:
        """Load trained model from disk"""
        if not self.model_path.exists():
            raise FileNotFoundError(f"Model not found at {self.model_path}")

        with open(self.model_path, "rb") as f:
            model_data = pickle.load(f)
            self.model = model_data["model"]
            self.scaler = model_data["scaler"]

    def predict(self, patient_data: PatientData) -> PredictionResponse:
        """Make prediction for patient"""
        if self.model is None:
            self.load_model()

        # Prepare features
        features = np.array(
            [
                patient_data.age,
                1 if patient_data.gender == "M" else 0,
                patient_data.bmi,
                patient_data.glucose,
                patient_data.blood_pressure,
                patient_data.insulin,
                patient_data.pregnancies,
                patient_data.dpf,
            ]
        ).reshape(1, -1)

        # Scale features
        scaled_features = self.scaler.transform(features)

        # Make prediction
        prediction = self.model.predict(scaled_features)[0]
        probabilities = self.model.predict_proba(scaled_features)[0]

        # Determine risk level
        risk_score = probabilities[1]  # Probability of disease
        if risk_score < 0.3:
            risk_level = "Low"
            recommendation = (
                "Continue current healthy lifestyle. Annual checkups recommended."
            )
        elif risk_score < 0.7:
            risk_level = "Medium"
            recommendation = (
                "Consider lifestyle modifications. More frequent monitoring recommended."
            )
        else:
            risk_level = "High"
            recommendation = "Consult with healthcare provider immediately."

        return PredictionResponse(
            disease_risk=risk_level,
            risk_score=float(risk_score),
            confidence=float(max(probabilities)),
            recommendation=recommendation,
            model_version="1.0.0",
        )

    def train(self, X_train: np.ndarray, y_train: np.ndarray) -> None:
        """Train the model"""
        self.scaler = StandardScaler()
        X_scaled = self.scaler.fit_transform(X_train)

        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=15,
            random_state=42,
            n_jobs=-1,
        )
        self.model.fit(X_scaled, y_train)

    def save_model(self) -> None:
        """Save trained model to disk"""
        if self.model is None:
            raise ValueError("Model not trained yet")

        self.model_path.parent.mkdir(parents=True, exist_ok=True)

        with open(self.model_path, "wb") as f:
            pickle.dump({"model": self.model, "scaler": self.scaler}, f)
```

### 5.2 Create `src/models/preprocessing.py`

```python
"""Data preprocessing utilities"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split


def load_and_prepare_data(
    csv_path: str, test_size: float = 0.2
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Load and prepare training data"""
    df = pd.read_csv(csv_path)

    # Assuming last column is target
    X = df.iloc[:, :-1].values
    y = df.iloc[:, -1].values

    # Handle missing values
    X = np.nan_to_num(X, nan=np.nanmean(X, axis=0))

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42
    )

    return X_train, X_test, y_train, y_test


def normalize_features(data: pd.DataFrame) -> pd.DataFrame:
    """Normalize features for model input"""
    return (data - data.mean()) / data.std()
```

## Step 6: Create Chatbot Files (30 minutes)

### 6.1 Create `src/chatbot/chain.py`

```python
"""LLM chatbot chain for disease prediction"""

import uuid
from typing import Optional

from langchain_openai import ChatOpenAI

from src.api.schemas import ChatResponse
from src.chatbot.prompts import get_system_prompt, get_conversation_starter


class DiseasePredictChatbot:
    """Disease prediction chatbot using LangChain"""

    def __init__(self):
        self.llm = ChatOpenAI(
            model="gpt-4",
            temperature=0.7,
        )
        self.conversations = {}  # Store conversation history

    async def process_message(
        self, user_message: str, conversation_id: Optional[str] = None
    ) -> ChatResponse:
        """Process user message and return chatbot response"""

        # Create new conversation if needed
        if not conversation_id:
            conversation_id = str(uuid.uuid4())
            self.conversations[conversation_id] = []

        # Initialize conversation history if new ID
        if conversation_id not in self.conversations:
            self.conversations[conversation_id] = []

        # Get system prompt
        system_prompt = get_system_prompt()

        # Build message history
        messages = [{"role": "system", "content": system_prompt}]

        # Add conversation history
        for msg in self.conversations[conversation_id]:
            messages.append(msg)

        # Add current user message
        messages.append({"role": "user", "content": user_message})

        # Get response from LLM
        response = self.llm.invoke(messages)
        bot_response = response.content

        # Store messages
        self.conversations[conversation_id].append(
            {"role": "user", "content": user_message}
        )
        self.conversations[conversation_id].append(
            {"role": "assistant", "content": bot_response}
        )

        # Generate follow-up questions
        follow_up = self._generate_follow_ups(bot_response)

        return ChatResponse(
            bot_response=bot_response,
            conversation_id=conversation_id,
            follow_up_questions=follow_up,
        )

    def _generate_follow_ups(self, response: str) -> list[str]:
        """Generate follow-up questions based on response"""
        # Simple implementation - can be enhanced
        return [
            "Can you explain more about this?",
            "What should I do next?",
            "Is this serious?",
        ]
```

### 6.2 Create `src/chatbot/prompts.py`

```python
"""Chatbot system prompts and templates"""


def get_system_prompt() -> str:
    """Get system prompt for the chatbot"""
    return """You are a helpful health assistant chatbot for disease risk prediction.

Your role is to:
1. Collect patient health information (age, BMI, glucose levels, blood pressure, etc.)
2. Help users understand their disease risk
3. Provide general health recommendations
4. Encourage users to consult healthcare professionals

Important guidelines:
- Be empathetic and non-judgmental
- Never provide medical diagnosis
- Always recommend consulting a healthcare provider
- Ask clarifying questions to gather complete health information
- Explain concepts in simple, understandable language

Start by greeting the user and asking about their health concerns."""


def get_conversation_starter() -> str:
    """Get conversation starter message"""
    return """Hello! I'm your health assistant. I'm here to help you understand your health risks.

To get started, I'd like to know a bit about you. Could you share:
1. Your age
2. Your height and weight (so I can calculate BMI)
3. Any current health concerns

This information will help me provide more personalized guidance."""
```

## Step 7: Create Database Files (20 minutes)

### 7.1 Create `src/database/connection.py`

```python
"""Database connection and initialization"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.pool import NullPool
import os

DATABASE_URL = os.getenv("DATABASE_URL", 
    "postgresql://disease_user:secure_password@localhost:5432/disease_predict_db"
)

# Create engine
engine = create_engine(
    DATABASE_URL,
    poolclass=NullPool,  # Disable pooling for development
    echo=False,
)

# Session maker
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()


async def init_db() -> None:
    """Initialize database tables"""
    Base.metadata.create_all(bind=engine)
    print("Database initialized")


def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### 7.2 Create `src/database/models.py`

```python
"""SQLAlchemy database models"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship

from src.database.connection import Base


class Patient(Base):
    """Patient profile"""

    __tablename__ = "patients"

    id = Column(Integer, primary_key=True)
    external_id = Column(String, unique=True)
    age = Column(Integer)
    gender = Column(String(10))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    predictions = relationship("Prediction", back_populates="patient")
    chat_history = relationship("ChatHistory", back_populates="patient")


class Prediction(Base):
    """Prediction results"""

    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    disease_type = Column(String(100))
    risk_score = Column(Float)
    confidence = Column(Float)
    model_version = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)

    patient = relationship("Patient", back_populates="predictions")


class ChatHistory(Base):
    """Chat conversation history"""

    __tablename__ = "chat_history"

    id = Column(Integer, primary_key=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    user_message = Column(String)
    bot_response = Column(String)
    conversation_turn = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)

    patient = relationship("Patient", back_populates="chat_history")
```

## Step 8: Create Tests (20 minutes)

### 8.1 Create `tests/test_api.py`

```python
"""API endpoint tests"""

import pytest
from fastapi.testclient import TestClient

from src.api.main import app

client = TestClient(app)


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_predict_endpoint_missing_model():
    """Test prediction endpoint"""
    patient_data = {
        "age": 45,
        "gender": "M",
        "bmi": 28.5,
        "glucose": 120,
        "blood_pressure": 130,
        "insulin": 95,
        "pregnancies": 0,
        "dpf": 0.33,
    }
    response = client.post("/api/v1/predict", json=patient_data)
    # Will fail if model not trained, that's expected
    assert response.status_code in [200, 503]
```

### 8.2 Create `tests/test_models.py`

```python
"""Model tests"""

import pytest
import numpy as np

from src.models.random_forest_model import DiseasePredictor
from src.api.schemas import PatientData


def test_predictor_initialization():
    """Test predictor initialization"""
    predictor = DiseasePredictor()
    assert predictor.model is None
    assert predictor.scaler is None


def test_patient_data_validation():
    """Test patient data validation"""
    valid_data = PatientData(
        age=45,
        gender="M",
        bmi=28.5,
        glucose=120,
        blood_pressure=130,
        insulin=95,
        pregnancies=0,
        dpf=0.33,
    )
    assert valid_data.age == 45
    assert valid_data.gender == "M"


def test_patient_data_invalid_age():
    """Test invalid age validation"""
    with pytest.raises(ValueError):
        PatientData(
            age=200,  # Too high
            gender="M",
            bmi=28.5,
            glucose=120,
            blood_pressure=130,
            insulin=95,
            pregnancies=0,
            dpf=0.33,
        )
```

## Step 9: Run Your Application (10 minutes)

### 9.1 Train a Simple Model

Create `scripts/train_model.py`:

```python
"""Train Random Forest model"""

import numpy as np
from src.models.random_forest_model import DiseasePredictor

# Generate sample training data
X_train = np.random.rand(100, 8) * 100  # 100 samples, 8 features
y_train = np.random.randint(0, 2, 100)  # Binary classification

predictor = DiseasePredictor()
predictor.train(X_train, y_train)
predictor.save_model()
print("Model trained and saved!")
```

Run it:
```powershell
python scripts/train_model.py
```

### 9.2 Start Development Server

```powershell
# Activate virtual environment
venv\Scripts\activate

# Start server
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

### 9.3 Test Your API

Visit:
- **API Documentation**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

### 9.4 Run Tests

```powershell
pytest -v
```

## Step 10: Next Steps

### Enhancements to Make:

1. **Train on Real Data**
   - Use Kaggle diabetes dataset or similar
   - Implement data preprocessing pipeline
   - Create data validation

2. **Improve Chatbot**
   - Add conversation context awareness
   - Implement appointment scheduling
   - Add multi-language support

3. **Add Frontend**
   - Create React dashboard
   - Build patient forms
   - Add visualization charts

4. **Production Features**
   - Add authentication (JWT)
   - Implement rate limiting
   - Add request logging
   - Setup error monitoring

5. **Deploy**
   - Push to GitHub
   - Setup CI/CD workflows
   - Deploy to AWS/Railway/Render

## Helpful Commands

```powershell
# Development
make run                    # Start server
make test                   # Run tests
make lint                   # Format & lint

# Database
make docker-up             # Start Docker
make db-migrate            # Run migrations

# Code Quality
black src tests            # Format
ruff check src --fix       # Lint
mypy src                   # Type check
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Module not found | Ensure virtual env is activated: `venv\Scripts\activate` |
| Database error | Verify Docker is running: `docker ps` |
| Port 8000 in use | Change port in command or kill process: `lsof -i :8000` |
| Missing dependencies | Reinstall: `pip install -r requirements.txt` |

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [scikit-learn Random Forest](https://scikit-learn.org/)
- [LangChain Documentation](https://python.langchain.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)

---

**Happy coding! 🚀**
