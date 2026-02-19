from datetime import datetime, timedelta


def taxi_time(time: str) -> str:
    """Returns the time taxi drivers should be ready (1 hour before arrival)."""
    try:
        t = datetime.strptime(time, "%H:%M")
        return (t - timedelta(hours=1)).strftime("%H:%M")
    except ValueError:
        return "N/A"


def demand_score(flights: list, trains: list, events: list) -> str:
    score = len(flights) + len(trains) + len(events)
    if score >= 12:
        return "VERY HIGH 🔥🔥"
    if score >= 8:
        return "HIGH 🔥"
    if score >= 4:
        return "MEDIUM 🟡"
    return "LOW 🟢"


def build_report(flights: list, trains: list, events: list) -> str:
    now = datetime.now().strftime("%d.%m.%Y %H:%M")
    msg = f"🚖 TAXI DEMAND UPDATE — Luxembourg\n📅 {now}\n\n"

    msg += "🛬 AIRPORT (next arrivals)\n"
    if flights:
        for f in flights:
            msg += f"  {f['time']} {f['city']} → 🚕 ready by {taxi_time(f['time'])}\n"
    else:
        msg += "  No flights data available\n"

    msg += "\n🚆 TRAINS (Gare Centrale)\n"
    if trains:
        for t in trains:
            msg += f"  {t['time']} {t['city']} → 🚕 ready by {taxi_time(t['time'])}\n"
    else:
        msg += "  No trains data available\n"

    msg += "\n🎉 EVENTS TODAY\n"
    if events:
        for e in events:
            msg += f"  {e['time']} {e['name']}\n"
    else:
        msg += "  No events today\n"

    level = demand_score(flights, trains, events)
    msg += f"\n{'─' * 30}\n🔥 DEMAND LEVEL: {level}"

    return msg
