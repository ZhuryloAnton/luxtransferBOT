import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv

from analytics import build_report
from collectors.events import get_events
from collectors.flights import get_flights
from collectors.trains import get_trains
from scheduler import start_scheduler

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# ─── COMMANDS ────────────────────────────────────────────────────────────────

@dp.message(Command("start"))
async def cmd_start(msg: Message):
    await msg.answer(
        "🚖 <b>Taxi Demand Bot — Luxembourg</b>\n\n"
        "I monitor airport arrivals, trains, and events to help you "
        "position taxis at the right time.\n\n"
        "<b>Commands:</b>\n"
        "/now — current demand report\n"
        "/airport — airport arrivals only\n"
        "/trains — train arrivals only\n"
        "/events — today's events only\n"
        "/today — full day forecast\n"
        "/force_update — send report to dispatch channel\n",
        parse_mode="HTML"
    )


@dp.message(Command("now"))
async def cmd_now(msg: Message):
    await msg.answer("⏳ Fetching data...")
    flights = await get_flights()
    trains = await get_trains()
    events = await get_events()
    await msg.answer(build_report(flights, trains, events))


@dp.message(Command("airport"))
async def cmd_airport(msg: Message):
    await msg.answer("✈️ Fetching airport arrivals...")
    flights = await get_flights()
    if not flights:
        await msg.answer("🛬 No flight data available right now.")
        return
    text = "🛬 <b>Airport Arrivals (LUX)</b>\n\n"
    for f in flights:
        from analytics import taxi_time
        text += f"  {f['time']} {f['city']} → 🚕 ready by {taxi_time(f['time'])}\n"
    await msg.answer(text, parse_mode="HTML")


@dp.message(Command("trains"))
async def cmd_trains(msg: Message):
    await msg.answer("🚆 Fetching train schedule...")
    trains = await get_trains()
    if not trains:
        await msg.answer("🚆 No train data available right now.")
        return
    text = "🚆 <b>Trains — Gare Centrale</b>\n\n"
    for t in trains:
        from analytics import taxi_time
        text += f"  {t['time']} {t['city']} → 🚕 ready by {taxi_time(t['time'])}\n"
    await msg.answer(text, parse_mode="HTML")


@dp.message(Command("events"))
async def cmd_events(msg: Message):
    events = await get_events()
    if not events:
        await msg.answer("🎉 No events today.")
        return
    text = "🎉 <b>Events Today</b>\n\n"
    for e in events:
        text += f"  {e['time']} {e['name']}\n"
    await msg.answer(text, parse_mode="HTML")


@dp.message(Command("today"))
async def cmd_today(msg: Message):
    await msg.answer("📅 Generating full day forecast...")
    flights = await get_flights()
    trains = await get_trains()
    events = await get_events()
    report = build_report(flights, trains, events)
    await msg.answer(f"📅 <b>FULL DAY FORECAST</b>\n\n{report}", parse_mode="HTML")


@dp.message(Command("force_update"))
async def cmd_force_update(msg: Message):
    await msg.answer("🔄 Sending update to dispatch channel...")
    flights = await get_flights()
    trains = await get_trains()
    events = await get_events()
    report = build_report(flights, trains, events)
    await bot.send_message(CHAT_ID, report)
    await msg.answer("✅ Report sent to dispatch channel.")


# ─── MAIN ────────────────────────────────────────────────────────────────────

async def main():
    logger.info("Starting Taxi Demand Bot...")
    start_scheduler(bot, CHAT_ID)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
