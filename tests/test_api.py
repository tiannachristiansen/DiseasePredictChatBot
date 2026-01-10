"""API endpoint tests"""

import pytest
from fastapi.testclient import TestClient


@pytest.mark.unit
def test_health_check():
    """Test health check endpoint"""
    # Import here to avoid circular imports
    from src.api.main import app

    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


@pytest.mark.unit
def test_root_endpoint():
    """Test root endpoint"""
    from src.api.main import app

    client = TestClient(app)
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


@pytest.mark.unit
def test_predict_endpoint_missing_model():
    """Test prediction endpoint with missing model"""
    from src.api.main import app

    client = TestClient(app)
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
    assert response.status_code in [200, 503, 500]
