# Flow Bot

Dashboard and paper-trading bot modelled on the "FLOW BOT // Setup C" reference video.

- `index.html` – open in a browser. Replays a simulated year of trades: P&L header, AI mindstream, pipeline strip (Listener → Grader → Filter → Sizer → Executor → Exit Mgr), equity + monthly P&L, trade tape. "load trades.json" replays output from the Python bot.
- `bot/pipeline.py` – the same pipeline in Python. `SyntheticFlow` is a stand-in feed; `PaperBroker` simulates fills with a -42% hard stop.
- `python -m bot.run --out trades.json` – run the bot and export trades for the dashboard.

**Simulation only.** Flow data is synthetic and the win rate/payoffs are assumptions, so the P&L is not evidence of a real edge. To go live you would implement a real flow feed (same `alerts()` interface) and a broker adapter, and paper trade for a long time first.
