
from pydantic import BaseModel


class IrrigationRequest(BaseModel):
    crop: str
    soil_moisture: str
    rainfall: str
    temperature: float
    water_availability: str


class IrrigationResponse(BaseModel):
    recommendation: str
    reason: str

