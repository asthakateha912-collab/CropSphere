import os
import httpx
from dotenv import load_dotenv

load_dotenv()

url = "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070"

params = {
    "api-key": os.getenv("MANDI_API_KEY"),
    "format": "json",
    "limit": 5
}

try:
    response = httpx.get(
        url,
        params=params,
        timeout=60,
        
    )

    print("STATUS:", response.status_code)
    print("RESPONSE:", response.text)

except Exception as e:
    print("ERROR TYPE:", type(e))
    print("ERROR:", repr(e))