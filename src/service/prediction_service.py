import joblib
import numpy as np


class PredictionService:

    def __init__(self):
        self.model = joblib.load(
            "src/ml/crop_recommendation_model.pkl"
        )

    def recommend_crop(self, request):

        data = np.array([[
            request.nitrogen,
            request.phosphorus,
            request.potassium,
            request.temperature,
            request.humidity,
            request.ph,
            request.rainfall
        ]])

        prediction = self.model.predict(data)

        return prediction[0]