from fastapi import APIRouter

from app.services.disaster_service import get_disaster_data
from app.services.external_api_service import fetch_earthquake_data

router = APIRouter()


@router.get("/disasters")
def fetch_disasters():

    local_data = get_disaster_data()

    earthquake_data = fetch_earthquake_data()

    return local_data + earthquake_data