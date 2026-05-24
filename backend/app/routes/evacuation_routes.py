from fastapi import APIRouter

from app.ml.evacuation_router import (
    calculate_safe_route
)

router = APIRouter()


@router.post("/evacuation-route")
def generate_route(data: dict):

    result = calculate_safe_route(

        start=data["start"],

        destination=data["destination"]
    )

    return result