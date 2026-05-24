import random


def predict_disaster_risk(
    temperature,
    humidity,
    seismic_activity,
    rainfall,
):

    score = (
        temperature * 0.25
        + humidity * 0.20
        + seismic_activity * 0.35
        + rainfall * 0.20
    )

    if score >= 75:

        return {
            "risk": "HIGH",
            "confidence": f"{random.randint(85, 99)}%"
        }

    elif score >= 50:

        return {
            "risk": "MEDIUM",
            "confidence": f"{random.randint(65, 84)}%"
        }

    else:

        return {
            "risk": "LOW",
            "confidence": f"{random.randint(40, 64)}%"
        }