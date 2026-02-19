from datetime import datetime

# Static list of known recurring venues/events in Luxembourg.
# Extend this by scraping https://www.luxembourg.lu/en/events/ or similar.
KNOWN_EVENTS = [
    {"time": "19:00", "name": "Rockhal Concert", "days": list(range(7))},
    {"time": "18:30", "name": "LuxExpo Event", "days": [1, 2, 3, 4, 5]},  # Mon–Fri
    {"time": "20:00", "name": "Philharmonie Luxembourg", "days": [3, 4, 5, 6]},  # Thu–Sun
    {"time": "14:00", "name": "Casino Luxembourg", "days": [5, 6]},  # Sat–Sun
]


async def get_events():
    """
    Returns today's events in Luxembourg.
    Currently uses a curated static schedule.
    Integrate with a live events API for production use.
    """
    today_weekday = datetime.now().weekday()  # 0=Mon, 6=Sun
    today_events = [
        {"time": e["time"], "name": e["name"]}
        for e in KNOWN_EVENTS
        if today_weekday in e["days"]
    ]
    return today_events
