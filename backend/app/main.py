from fastapi import WebSocket

from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from app.routes.disaster_routes import router as disaster_router

from app.routes.auth_routes import router as auth_router

from app.routes.ivs_routes import router as ivs_router

from app.routes.social_routes import router as social_router

from app.routes.evacuation_routes import router as evacuation_router

from app.routes.satellite_routes import router as satellite_router

from app.database.db import engine, Base

from app.models.disaster_model import Disaster

from app.models.user_model import User

from app.services.disaster_service import seed_disaster_data

Base.metadata.create_all(bind=engine)

seed_disaster_data()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(disaster_router)

app.include_router(auth_router)

app.include_router(ivs_router)

app.include_router(social_router)

app.include_router(evacuation_router)

app.include_router(satellite_router)


@app.get("/")
def home():
    return {
        "message": "AI Disaster Prediction Backend Running"
    }
    
@app.websocket("/ws/alerts")
async def websocket_alerts(websocket: WebSocket):

    await websocket.accept()

    while True:

        alert_data = {

            "message": "⚠️ High Risk Disaster Alert",

            "status": "ACTIVE",

            "severity": "HIGH"
        }

        await websocket.send_json(alert_data)