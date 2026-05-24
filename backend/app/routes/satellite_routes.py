from fastapi import APIRouter

from app.ml.satellite_analyzer import (
    analyze_satellite_data
)

router = APIRouter()


@router.get("/satellite-analysis")
def satellite_analysis():

    result = analyze_satellite_data()

    return result