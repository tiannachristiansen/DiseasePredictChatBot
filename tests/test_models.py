"""Model and data validation tests"""

import numpy as np
import pytest
from pydantic import ValidationError


@pytest.mark.unit
def test_patient_data_validation():
    """Test patient data validation"""
    from src.api.schemas import PatientData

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
    assert valid_data.bmi == 28.5


@pytest.mark.unit
def test_patient_data_invalid_age():
    """Test invalid age validation"""
    from src.api.schemas import PatientData

    with pytest.raises(ValidationError):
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


@pytest.mark.unit
def test_patient_data_invalid_bmi():
    """Test invalid BMI validation"""
    from src.api.schemas import PatientData

    with pytest.raises(ValidationError):
        PatientData(
            age=45,
            gender="M",
            bmi=100,  # Too high
            glucose=120,
            blood_pressure=130,
            insulin=95,
            pregnancies=0,
            dpf=0.33,
        )


@pytest.mark.unit
def test_predictor_initialization():
    """Test predictor initialization"""
    from src.models.random_forest_model import DiseasePredictor

    predictor = DiseasePredictor()
    assert predictor.model is None
    assert predictor.scaler is None


@pytest.mark.unit
def test_patient_data_invalid_gender():
    """Test invalid gender validation"""
    from src.api.schemas import PatientData

    with pytest.raises(ValidationError):
        PatientData(
            age=45,
            gender="X",  # Invalid
            bmi=28.5,
            glucose=120,
            blood_pressure=130,
            insulin=95,
            pregnancies=0,
            dpf=0.33,
        )


@pytest.mark.unit
def test_prediction_response_schema():
    """Test prediction response schema"""
    from src.api.schemas import PredictionResponse

    response = PredictionResponse(
        disease_risk="Low",
        risk_score=0.25,
        confidence=0.95,
        recommendation="Continue current lifestyle",
        model_version="1.0.0",
    )
    assert response.disease_risk == "Low"
    assert 0 <= response.risk_score <= 1
    assert 0 <= response.confidence <= 1
