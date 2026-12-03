
from src.schema.irrigation_schema import IrrigationRequest


class IrrigationService:

    async def recommend(self, request: IrrigationRequest):

        if request.water_availability == "Not Available":

            return {
                "recommendation": "Irrigation is not possible currently.",
                "reason": "Water is not available."
            }

        if (
            request.soil_moisture == "Low"
            and request.rainfall == "Low"
        ):

            return {
                "recommendation": "Irrigation is recommended today.",
                "reason": "Soil moisture is low and rainfall is insufficient."
            }

        if (
            request.soil_moisture == "Low"
            and request.rainfall == "Medium"
        ):

            return {
                "recommendation": "Light irrigation is recommended.",
                "reason": "Soil moisture is low but some rainfall is available."
            }

        if request.soil_moisture == "High":

            return {
                "recommendation": "Irrigation is not required.",
                "reason": "Soil moisture is already high."
            }

        if (
            request.soil_moisture == "Medium"
            and request.rainfall == "Low"
            and request.temperature >= 30
        ):

            return {
                "recommendation": "Light irrigation is recommended.",
                "reason": "Moderate soil moisture, low rainfall and high temperature may increase water requirement."
            }

        if request.soil_moisture == "Medium":

            return {
                "recommendation": "Irrigation may be required soon.",
                "reason": "Soil moisture is at a moderate level."
            }

        return {
            "recommendation": "Irrigation is not required at this time.",
            "reason": "Current field conditions do not indicate an immediate irrigation requirement."
        }

