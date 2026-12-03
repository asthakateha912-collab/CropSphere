import os
import httpx
from fastapi import APIRouter, HTTPException
from dotenv import load_dotenv

load_dotenv()

router = APIRouter(prefix="/mandi", tags=["Mandi"])

API_URL = "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070"


@router.get("/")
async def get_mandi_prices(
    state: str,
    district: str = "",
    commodity: str = ""
):
    api_key = os.getenv("MANDI_API_KEY")

    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="MANDI_API_KEY not configured"
        )

    params = {
        "api-key": api_key,
        "format": "json",
        "limit": 100,
        "filters[State]": state
    }

    if district:
        params["filters[District]"] = district

    if commodity:
        params["filters[Commodity]"] = commodity

    try:
        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.get(API_URL, params=params)

        if response.status_code != 200:
            raise HTTPException(
                status_code=502,
                detail="Mandi service is temporarily unavailable"
            )

        data = response.json()

        return {
            "total": data.get("total", 0),
            "records": data.get("records", [])
        }

    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="Mandi service is taking too long to respond"
        )

    except httpx.RequestError:
        raise HTTPException(
            status_code=502,
            detail="Unable to connect to Mandi service"
        )