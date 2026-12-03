
from fastapi import UploadFile, HTTPException
from PIL import Image
from io import BytesIO

from src.ml.disease_model import predict_disease


class DiseaseService:

    async def detect_disease(self, file: UploadFile):

        if not file.content_type or not file.content_type.startswith("image/"):
            raise HTTPException(
                status_code=400,
                detail="Please upload a valid image file."
            )

        image_data = await file.read()

        if not image_data:
            raise HTTPException(
                status_code=400,
                detail="Image file is empty."
            )

        try:
            image = Image.open(
                BytesIO(image_data)
            ).convert("RGB")
        except Exception:
            raise HTTPException(
                status_code=400,
                detail="Invalid image file."
            )

        result = predict_disease(image)

        disease = result["disease"]
        confidence = result["confidence"]

        if confidence < 50:
            return {
                "disease": "Unable to detect",
                "confidence": confidence,
                "recommendation": (
                    "The uploaded image does not appear to be a clear "
                    "crop leaf image. Please upload a clear image of a "
                    "crop leaf."
                )
            }

        if "healthy" in disease.lower():
            recommendation = (
                "The plant appears healthy. Continue proper watering, "
                "nutrition and regular monitoring."
            )
        else:
            recommendation = (
                "Disease symptoms were detected. Remove severely infected "
                "leaves, maintain proper field hygiene and consult an "
                "agriculture expert for suitable treatment."
            )

        return {
            "disease": disease,
            "confidence": confidence,
            "recommendation": recommendation
        }

