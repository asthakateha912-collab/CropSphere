
from fastapi import APIRouter, Depends
from starlette import status

from src.schema.irrigation_schema import (
    IrrigationRequest,
    IrrigationResponse
)

from src.service.irrigation_service import IrrigationService
from src.dependency.service_dependency import get_irrigation_service
from src.dependency.repo_dependency import authenticate

router = APIRouter(
    prefix="/irrigation",
    tags=["Irrigation"]
)

@router.post(
    "/recommend",
    status_code=status.HTTP_200_OK,
    response_model=IrrigationResponse
)
async def recommend_irrigation(
    request: IrrigationRequest,
    irrigation_service: IrrigationService = Depends(
        get_irrigation_service
    ),
    current_user=Depends(authenticate)
):
    return await irrigation_service.recommend(request)

