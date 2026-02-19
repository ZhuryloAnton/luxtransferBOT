import logging
from datetime import datetime

from apscheduler.schedulers.asyncio import AsyncIOScheduler

from analytics import build_report, demand_score
from collectors.events import get_events
from collectors.flights import get_flights
from collectors.trains import get_trains
from database import log_demand

logger = logging.getLogger(__name__)


async def job(bot, chat_id: str):
    try:
        flights = await get_flights()
        trains = await get_trains()
        events = await get_events()

        msg = build_report(flights, trains, events)
        level = demand_score(flights, trains, events)

        await bot.send_message(chat_id, msg)

        # Log to DB
        log_demand(datetime.now().isoformat(), level)
        logger.info(f"[scheduler] Report sent. Demand: {level}")

    except Exception as e:
        logger.error(f"[scheduler] Job failed: {e}")


def start_scheduler(bot, chat_id: str):
    scheduler = AsyncIOScheduler()
    # Run every 3 hours
    scheduler.add_job(job, "interval", hours=3, args=[bot, chat_id])
    scheduler.start()
    logger.info("[scheduler] Started — running every 3 hours")
    return scheduler
