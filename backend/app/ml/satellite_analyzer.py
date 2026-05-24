import numpy as np


def analyze_satellite_data():

    # Simulated satellite raster values
    satellite_grid = np.random.randint(
        0,
        255,
        (10, 10)
    )

    heat_zones = []

    for i in range(len(satellite_grid)):

        for j in range(len(satellite_grid[i])):

            value = satellite_grid[i][j]

            if value > 220:

                heat_zones.append({

                    "x": i,

                    "y": j,

                    "intensity": int(value),

                    "risk": "HIGH"
                })

            elif value > 170:

                heat_zones.append({

                    "x": i,

                    "y": j,

                    "intensity": int(value),

                    "risk": "MEDIUM"
                })

    return {

        "total_hotspots": len(heat_zones),

        "hotspots": heat_zones
    }