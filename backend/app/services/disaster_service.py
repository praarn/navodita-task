from random import randint

from sqlalchemy.orm import Session

from app.database.db import SessionLocal

from app.models.disaster_model import Disaster

from app.ml.risk_predictor import predict_disaster_risk


def seed_disaster_data():

    db: Session = SessionLocal()

    existing = db.query(Disaster).count()

    if existing > 0:
        db.close()
        return

    disaster_data = []

    sample_data = [
        {
            "type": "Flood",
            "city": "Bangalore",
            "status": "Water levels rising rapidly",
            "lat": 12.9716,
            "lng": 77.5946,
            "temperature": 82,
            "humidity": 91,
            "seismic": 20,
            "rainfall": 95
        },
        {
            "type": "Wildfire",
            "city": "Delhi",
            "status": "Dry heat conditions detected",
            "lat": 28.7041,
            "lng": 77.1025,
            "temperature": 96,
            "humidity": 30,
            "seismic": 10,
            "rainfall": 5
        },
        {
            "type": "Earthquake",
            "city": "Mumbai",
            "status": "Minor seismic anomalies detected",
            "lat": 19.0760,
            "lng": 72.8777,
            "temperature": 55,
            "humidity": 65,
            "seismic": 95,
            "rainfall": 15
        },
        {
            "type": "Cyclone",
            "city": "Chennai",
            "status": "Strong coastal pressure changes detected",
            "lat": 13.0827,
            "lng": 80.2707,
            "temperature": 88,
            "humidity": 95,
            "seismic": 15,
            "rainfall": 90
        }
    ]

    for item in sample_data:

        prediction = predict_disaster_risk(
            item["temperature"],
            item["humidity"],
            item["seismic"],
            item["rainfall"]
        )

        disaster_data.append({
            "type": item["type"],
            "city": item["city"],
            "risk": prediction["risk"],
            "confidence": prediction["confidence"],
            "status": item["status"],
            "lat": item["lat"],
            "lng": item["lng"]
        })

    for item in disaster_data:

        disaster = Disaster(**item)

        db.add(disaster)

    db.commit()

    db.close()


def get_disaster_data():

    db: Session = SessionLocal()

    disasters = db.query(Disaster).all()

    result = []

    for item in disasters:

        result.append({
            "id": item.id,
            "type": item.type,
            "city": item.city,
            "risk": item.risk,
            "confidence": item.confidence,
            "status": item.status,
            "lat": item.lat,
            "lng": item.lng
        })

    db.close()

    return result