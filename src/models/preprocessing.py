"""Data preprocessing utilities"""

import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder


def encode_categorical_features(data: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Encode categorical features

    Args:
        data: DataFrame with categorical features

    Returns:
        Encoded DataFrame and mapping of encoders
    """
    encoders = {}
    df = data.copy()

    categorical_cols = df.select_dtypes(include=["object"]).columns

    for col in categorical_cols:
        le = LabelEncoder()
        df[f"{col}_encoded"] = le.fit_transform(df[col])
        encoders[col] = le

    return df, encoders


def prepare_features(data: dict) -> np.ndarray:
    """Prepare features for prediction

    Args:
        data: Dictionary with patient data

    Returns:
        Array of features ready for model prediction
    """
    # Map gender to numeric
    gender_map = {"M": 1, "F": 0}
    gender_encoded = gender_map.get(data.get("gender", "M"), 1)

    features = np.array(
        [
            data.get("age", 0),
            gender_encoded,
            data.get("bmi", 0),
            data.get("glucose", 0),
            data.get("blood_pressure", 0),
            data.get("insulin", 0),
            data.get("pregnancies", 0),
            data.get("dpf", 0),
        ],
        dtype=float,
    ).reshape(1, -1)

    return features


def get_risk_category(probability: float) -> str:
    """Categorize risk based on probability

    Args:
        probability: Risk probability score

    Returns:
        Risk category (Low, Medium, High)
    """
    if probability < 0.33:
        return "Low"
    elif probability < 0.67:
        return "Medium"
    else:
        return "High"


def get_recommendation(risk_category: str) -> str:
    """Get health recommendation based on risk level

    Args:
        risk_category: Risk category (Low, Medium, High)

    Returns:
        Health recommendation
    """
    recommendations = {
        "Low": "Continue current healthy lifestyle and schedule regular check-ups.",
        "Medium": "Consider lifestyle modifications and consult with a healthcare provider.",
        "High": "Seek immediate medical consultation for detailed evaluation and management.",
    }

    return recommendations.get(risk_category, "Consult with a healthcare provider.")
