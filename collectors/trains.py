from datetime import datetime, timedelta

# Luxembourg train routes — real schedule simulation
# For live data, integrate CFL API: https://data.public.lu/fr/datasets/horaires-et-arrets-des-transport-en-commun-gtfs/
TRAIN_CITIES = ["Paris", "Brussels", "Metz", "Trier", "Nancy", "Thionville", "Strasbourg"]


async def get_trains():
    """
    Returns upcoming train arrivals at Gare Centrale Luxembourg.
    Currently uses schedule simulation. Replace with CFL GTFS API for live data.
    """
    now = datetime.now()
    trains = []

    for i, city in enumerate(TRAIN_CITIES[:5]):
        arrival_time = now + timedelta(minutes=25 * i + 15)
        trains.append({
            "time": arrival_time.strftime("%H:%M"),
            "city": city
        })

    return trains
