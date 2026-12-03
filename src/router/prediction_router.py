from fastapi import APIRouter, Depends

from src.schema.prediction_schema import CropRecommendationRequest
from src.service.prediction_service import PredictionService
from src.dependency.repo_dependency import authenticate


router = APIRouter(
    prefix="/prediction",
    tags=["Prediction"]
)

prediction_service = PredictionService()


@router.post("/recommend")
async def recommend_crop(
    request: CropRecommendationRequest,
    current_user: dict = Depends(authenticate)
):

    crop = prediction_service.recommend_crop(request)

    return {
        "recommended_crop": crop
    }