"""Prediction endpoint"""

from pathlib import Path

from fastapi import APIRouter, HTTPException, status

from src.api.schemas import PatientData, PredictionResponse
from src.models.preprocessing import get_recommendation, get_risk_category, prepare_features
from src.models.random_forest_model import DiseasePredictor

router = APIRouter(prefix="/api/v1", tags=["predictions"])

# Global model instance
_predictor: DiseasePredictor = None


def get_predictor():
    """Get or initialize predictor instance"""
    global _predictor
    if _predictor is None:
        _predictor = DiseasePredictor()
        # Try to load model from disk
        model_path = Path("models/disease_predictor.pkl")
        if model_path.exists():
            _predictor.load(model_path)
    return _predictor


@router.post("/predict", response_model=PredictionResponse)
async def predict(patient_data: PatientData) -> PredictionResponse:
    """Predict disease risk for a patient

    Args:
        patient_data: Patient health data

    Returns:
        Prediction response with risk assessment
    """
    predictor = get_predictor()

    # Try to load model if not already loaded
    if predictor.model is None:
        model_path = Path("models/disease_predictor.pkl")
        if model_path.exists():
            try:
                predictor.load(model_path)
            except Exception as e:
                raise HTTPException(
                    status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                    detail=f"Failed to load model: {str(e)}",
                )
        else:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Model not found. Please train the model first: python scripts/train_model.py",
            )

    try:
        # Prepare features
        features = prepare_features(patient_data.model_dump())

        # Get prediction
        predictions, probabilities = predictor.predict(features)

        # Extract probability for positive class
        risk_probability = probabilities[0][1]
        risk_category = get_risk_category(risk_probability)
        recommendation = get_recommendation(risk_category)

        return PredictionResponse(
            disease_risk=risk_category,
            risk_score=float(risk_probability),
            confidence=float(max(probabilities[0])),
            recommendation=recommendation,
            model_version=predictor.model_version,
        )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Prediction failed: {str(e)}",
        )
