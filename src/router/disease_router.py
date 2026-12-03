
from fastapi import APIRouter, Depends, UploadFile, File
from starlette import status

from src.service.disease_service import DiseaseService
from src.schema.disease_schema import DiseaseResponse
from src.dependency.repo_dependency import authenticate

router = APIRouter(
    prefix="/disease",
    tags=["Disease Detection"]
)


def get_disease_service():
    return DiseaseService()


@router.post(
    "/predict",
    status_code=status.HTTP_200_OK,
    response_model=DiseaseResponse
)
async def predict_disease(
    file: UploadFile = File(...),
    disease_service: DiseaseService = Depends(get_disease_service),
    current_user=Depends(authenticate)
):
    return await disease_service.detect_disease(file)

