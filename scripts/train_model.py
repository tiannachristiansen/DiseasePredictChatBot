"""Train Random Forest model"""

import numpy as np
from src.models.random_forest_model import DiseasePredictor

# Generate sample training data
X_train = np.random.rand(100, 8) * 100  # 100 samples, 8 features
y_train = np.random.randint(0, 2, 100)  # Binary classification

predictor = DiseasePredictor()
predictor.train(X_train, y_train)

# Save model to disk
from pathlib import Path
model_path = Path("models/disease_predictor.pkl")
predictor.save(model_path)

print("✓ Model trained successfully")
print(f"✓ Model saved to {model_path}")
print(f"✓ Feature importance: {predictor.get_feature_importance()}")
