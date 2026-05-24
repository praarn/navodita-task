def calculate_ivs(
    age,
    medical_condition,
    distance_to_hospital,
    flood_zone,
    building_age,
):

    score = 0

    # Age Risk
    if age >= 60:
        score += 25

    elif age >= 40:
        score += 15

    else:
        score += 5

    # Medical Risk
    if medical_condition:
        score += 25

    # Hospital Distance Risk
    if distance_to_hospital > 10:
        score += 20

    elif distance_to_hospital > 5:
        score += 10

    # Flood Zone Risk
    if flood_zone:
        score += 20

    # Building Age Risk
    if building_age > 30:
        score += 15

    elif building_age > 15:
        score += 10

    # Final Classification
    if score >= 70:

        risk = "HIGH"

    elif score >= 40:

        risk = "MEDIUM"

    else:

        risk = "LOW"

    return {

        "ivs_score": score,

        "risk_level": risk
    }