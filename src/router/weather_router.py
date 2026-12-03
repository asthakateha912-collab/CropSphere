from fastapi import APIRouter, Depends

from src.service.weather_service import get_weather
from src.schema.weather_schema import WeatherResponse
from src.dependency.repo_dependency import authenticate


router = APIRouter(
    prefix="/weather",
    tags=["Weather"]
)


@router.get(
    "/{city}",
    response_model=WeatherResponse
)
def weather(
    city: str,
    current_user: dict = Depends(authenticate)
):

    return get_weather(city)