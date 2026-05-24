from fastapi import APIRouter

from app.ml.social_pulse_analyzer import (
    analyze_social_pulse
)

router = APIRouter()


@router.post("/analyze-social-pulse")
def analyze_social(data: dict):

    texts = data["texts"]

    result = analyze_social_pulse(texts)

    return result