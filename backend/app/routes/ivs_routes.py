from fastapi import APIRouter

from app.ml.ivs_predictor import calculate_ivs

router = APIRouter()


@router.post("/calculate-ivs")
def generate_ivs(data: dict):

    result = calculate_ivs(

        age=data["age"],

        medical_condition=data["medical_condition"],

        distance_to_hospital=data["distance_to_hospital"],

        flood_zone=data["flood_zone"],

        building_age=data["building_age"]
    )

    return result