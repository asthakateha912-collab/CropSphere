from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.cors import CORSMiddleware

from src.router.weather_router import router as weather_router
from src.router.user_router import router as user_router
from src.router.prediction_router import router as prediction_router
from src.router.irrigation_router import router as irrigation_router
from src.router.mandi_routers import router as mandi_router
from src.router.disease_router import router as disease_router
from src.router.assistant_router import router as assistant_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/audio", StaticFiles(directory="audio"), name="audio")

app.include_router(user_router)
app.include_router(prediction_router)
app.include_router(weather_router)
app.include_router(irrigation_router)
app.include_router(disease_router)
app.include_router(mandi_router)
app.include_router(assistant_router)