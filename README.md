# 🚖 Taxi Demand Bot — Luxembourg

Telegram bot that monitors LUX Airport arrivals, Gare Centrale trains, and local events to help taxi dispatchers position drivers at the right time.

## 🚀 Quick Start

### 1. Clone & configure
```bash
cp .env .env  # fill in your values
```

Edit `.env`:
```
BOT_TOKEN=your_telegram_bot_token
CHAT_ID=your_dispatch_group_chat_id
```

### 2. Run with Docker
```bash
docker-compose up -d --build
```

Or without Docker:
```bash
pip install -r requirements.txt
python bot.py
```

---

## 📦 Project Structure

```
taxi-demand-bot/
├── bot.py              # Main bot + command handlers
├── scheduler.py        # Auto-sends report every 3 hours
├── analytics.py        # Demand scoring + report builder
├── database.py         # SQLite logging
├── collectors/
│   ├── flights.py      # LUX Airport arrivals
│   ├── trains.py       # Gare Centrale arrivals
│   └── events.py       # Luxembourg events
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── .env
```

---

## 🤖 Bot Commands

| Command | Description |
|---|---|
| `/start` | Welcome message + command list |
| `/now` | Current demand report |
| `/airport` | Airport arrivals only |
| `/trains` | Train arrivals only |
| `/events` | Today's events only |
| `/today` | Full day forecast |
| `/force_update` | Send report to dispatch channel immediately |

---

## 🔧 Getting Your Tokens

**BOT_TOKEN** — Create a bot via [@BotFather](https://t.me/BotFather) on Telegram.

**CHAT_ID** — Add [@userinfobot](https://t.me/userinfobot) to your group, it will show the group's chat ID (starts with `-`).

---

## 📡 Data Sources

| Source | Status |
|---|---|
| LUX Airport flights | Scraped via FlightRadar24 (with demo fallback) |
| Gare Centrale trains | Simulated schedule (integrate CFL GTFS for live data) |
| Luxembourg events | Curated static list (extend with events API) |
# luxtransferBOT
# luxtransferBOT
