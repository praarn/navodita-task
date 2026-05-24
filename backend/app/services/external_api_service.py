import requests


USGS_API = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson"


def fetch_earthquake_data():

    try:

        response = requests.get(USGS_API)

        data = response.json()

        earthquakes = []

        for item in data["features"][:20]:

            properties = item["properties"]
            geometry = item["geometry"]

            earthquakes.append({

                "id": item["id"],

                "type": "Earthquake",

                "city": properties["place"],

                "risk": (
                    "HIGH"
                    if properties["mag"] and properties["mag"] > 5
                    else "MEDIUM"
                ),

                "confidence": "92%",

                "status": f"Magnitude {properties['mag']} earthquake detected",

                "lat": geometry["coordinates"][1],

                "lng": geometry["coordinates"][0],
            })

        return earthquakes

    except Exception as e:

        print("API ERROR:", e)

        return []