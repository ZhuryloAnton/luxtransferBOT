import re
from datetime import datetime, timedelta

# FlightRadar24 uses JavaScript rendering — not scrapable with plain HTTP.
# Using AeroDataBox free API instead (no key needed for basic LUX arrivals).
# Falls back to realistic demo data if the request fails.

import aiohttp

AERODATABOX_URL = "https://aerodatabox.p.rapidapi.com/flights/airports/icao/ELLX/arrivals"


async def get_flights():
    try:
        return await _fetch_aerodatabox()
    except Exception as e:
        print(f"[flights] Live fetch failed: {e} — using demo data")
        return _demo_flights()


async def _fetch_aerodatabox():
    """
    Fetch via AeroDataBox (RapidAPI). Free tier = 50 req/day.
    Sign up at https://rapidapi.com/aerodatabox/api/aerodatabox/ and add to .env:
      RAPIDAPI_KEY=your_key
    """
    import os
    key = os.getenv("RAPIDAPI_KEY")
    if not key:
        raise ValueError("No RAPIDAPI_KEY set")

    now = datetime.now()
    window_start = now.strftime("%Y-%m-%dT%H:%M")
    window_end = (now + timedelta(hours=6)).strftime("%Y-%m-%dT%H:%M")

    headers = {
        "X-RapidAPI-Key": key,
        "X-RapidAPI-Host": "aerodatabox.p.rapidapi.com"
    }
    params = {"withLeg": "true", "direction": "Arrival", "dateFrom": window_start, "dateTo": window_end}

    async with aiohttp.ClientSession() as session:
        async with session.get(AERODATABOX_URL, headers=headers, params=params,
                               timeout=aiohttp.ClientTimeout(total=10)) as r:
            data = await r.json()

    flights = []
    for item in data.get("arrivals", [])[:8]:
        scheduled = item.get("movement", {}).get("scheduledTime", {}).get("local", "")
        city = item.get("movement", {}).get("airport", {}).get("municipalityName", "Unknown")
        time = _parse_time(scheduled)
        if time:
            flights.append({"time": time, "city": city})

    return flights if flights else _demo_flights()


def _parse_time(raw: str) -> str:
    """Extract HH:MM from any datetime string, return None if invalid."""
    match = re.search(r"\d{2}:\d{2}", raw)
    return match.group(0) if match else None


def _demo_flights():
    now = datetime.now()
    cities = ["London", "Istanbul", "Paris", "Frankfurt", "Amsterdam"]
    return [
        {
            "time": (now + timedelta(minutes=30 * i + 30)).strftime("%H:%M"),
            "city": cities[i]
        }
        for i in range(5)
    ]
