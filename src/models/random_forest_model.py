"""Random Forest Disease Predictor Model"""

import pickle
from pathlib import Path
from typing import Optional

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler


class DiseasePredictor:
    """Disease prediction using Random Forest classifier"""

    def __init__(self):
        """Initialize the predictor"""
        self.model: Optional[RandomForestClassifier] = None
        self.scaler: Optional[StandardScaler] = None
        self.feature_names = [
            "age",
            "gender_encoded",
            "bmi",
            "glucose",
            "blood_pressure",
            "insulin",
            "pregnancies",
            "dpf",
        ]
        self.model_version = "1.0.0"

    def train(
        self,
        X_train: np.ndarray,
        y_train: np.ndarray,
        random_state: int = 42,
        n_estimators: int = 100,
    ) -> None:
        """Train the Random Forest model

        Args:
            X_train: Training features
            y_train: Training labels
            random_state: Random seed for reproducibility
            n_estimators: Number of trees in forest
        """
        # Initialize scaler and fit on training data
        self.scaler = StandardScaler()
        X_scaled = self.scaler.fit_transform(X_train)

        # Initialize and train Random Forest
        self.model = RandomForestClassifier(
            n_estimators=n_estimators,
            random_state=random_state,
            max_depth=10,
            min_samples_split=5,
            min_samples_leaf=2,
            class_weight="balanced",
            n_jobs=-1,
        )
        self.model.fit(X_scaled, y_train)

    def predict(self, X: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Make predictions

        Args:
            X: Features to predict on

        Returns:
            predictions: Class predictions
            probabilities: Prediction probabilities
        """
        if self.model is None or self.scaler is None:
            raise RuntimeError("Model not trained. Call train() first.")

        X_scaled = self.scaler.transform(X)
        predictions = self.model.predict(X_scaled)
        probabilities = self.model.predict_proba(X_scaled)

        return predictions, probabilities

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        """Get prediction probabilities

        Args:
            X: Features to predict on

        Returns:
            probabilities: Prediction probabilities for each class
        """
        if self.model is None or self.scaler is None:
            raise RuntimeError("Model not trained. Call train() first.")

        X_scaled = self.scaler.transform(X)
        return self.model.predict_proba(X_scaled)

    def save(self, filepath: Path) -> None:
        """Save model and scaler to disk

        Args:
            filepath: Path to save the model
        """
        if self.model is None or self.scaler is None:
            raise RuntimeError("Model not trained. Nothing to save.")

        model_data = {
            "model": self.model,
            "scaler": self.scaler,
            "feature_names": self.feature_names,
            "model_version": self.model_version,
        }

        filepath.parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, "wb") as f:
            pickle.dump(model_data, f)

    def load(self, filepath: Path) -> None:
        """Load model and scaler from disk

        Args:
            filepath: Path to load the model from
        """
        with open(filepath, "rb") as f:
            model_data = pickle.load(f)

        self.model = model_data["model"]
        self.scaler = model_data["scaler"]
        self.feature_names = model_data.get("feature_names", self.feature_names)
        self.model_version = model_data.get("model_version", "1.0.0")

    def get_feature_importance(self) -> dict[str, float]:
        """Get feature importance scores

        Returns:
            Dictionary mapping feature names to importance scores
        """
        if self.model is None:
            raise RuntimeError("Model not trained.")

        importances = self.model.feature_importances_
        return dict(zip(self.feature_names, importances))
