"""Flow Bot pipeline: Listener -> Grader -> Filter -> Sizer -> Executor -> Exit Manager.

Paper trading only. `SyntheticFlow` stands in for a real option-flow feed; swap it
for a class with the same `alerts()` generator to read a real provider.
"""
from __future__ import annotations
import random
from dataclasses import dataclass, asdict
from datetime import date, timedelta

TICKERS = "TSLA NVDA AMD META MSFT AMZN GOOGL AAPL MU PLTR MRNA AVGO INTC HOOD MSTR SNDK ORCL CRM DELL LITE IONQ MRVL".split()
STRATEGIES = ["Custom Grenade", "Custom Grenade #2", "Urgent Repeater", "Sweep Cluster"]


@dataclass
class Alert:
    day: str
    ticker: str
    side: str          # call | put
    strategy: str
    premium: float     # $ premium of the flow print
    vol_oi: float      # volume / open interest
    dte: int
    sweep: bool


@dataclass
class Trade:
    day: str
    ticker: str
    side: str
    strategy: str
    grade: float
    size: float
    pct: float         # return on premium
    pnl: float
    win: bool


class SyntheticFlow:
    """Generates plausible flow alerts. Replace with a real feed adapter."""
    def __init__(self, days=365, per_day=3.2, seed=7, end=None):
        self.rng, self.days, self.per_day = random.Random(seed), days, per_day
        self.end = end or date.today()

    def alerts(self):
        r = self.rng
        for i in range(self.days):
            d = self.end - timedelta(days=self.days - i)
            if d.weekday() >= 5:
                continue
            for _ in range(max(0, int(r.gauss(self.per_day, 1.5)))):
                yield Alert(d.isoformat(), r.choice(TICKERS), r.choice(["call"] * 4 + ["put"]),
                            r.choice(STRATEGIES), r.lognormvariate(12.5, 0.8),
                            r.lognormvariate(0.6, 0.6), r.choice([2, 7, 14, 30, 45]), r.random() < .45)


def grade(a: Alert) -> float:
    """0..1 conviction score from premium, vol/OI, sweep and tenor."""
    s = min(a.premium / 1_000_000, 1) * .35 + min(a.vol_oi / 4, 1) * .30
    s += .15 * a.sweep + .10 * (a.dte <= 14) + .10 * (a.side == "call")
    return round(min(s + 0.35, .99), 2)


def passes_filter(a: Alert, g: float, min_grade=.80, blocked=()) -> bool:
    return g >= min_grade and a.ticker not in blocked and a.premium >= 50_000


def size(g: float, base=2500.0) -> float:
    return base  # flat sizing ("$2,500 per trade"); scale by grade here if desired


class PaperBroker:
    """Fills at flow-implied price; exit manager decides stop / target outcome."""
    STOP, rng = -0.42, random.Random(11)

    def execute_and_exit(self, a: Alert, g: float, usd: float) -> Trade:
        r = self.rng
        p_win = .40 + .18 * (g - .8) / .2 + .08 * a.sweep   # edge is assumed, not proven
        if r.random() < p_win:
            pct = min(r.lognormvariate(-1.2, .9) + .08, 2.5)
        else:
            pct = self.STOP                                   # hard stop at -42%
        return Trade(a.day, a.ticker, a.side, a.strategy, g, usd, round(pct, 4), round(usd * pct, 2), pct > 0)


def run(feed, **kw):
    broker, out = PaperBroker(), []
    for a in feed.alerts():
        g = grade(a)
        if passes_filter(a, g, **kw):
            out.append(broker.execute_and_exit(a, g, size(g)))
    return out


def summary(trades):
    w = sum(t.win for t in trades)
    return {"trades": len(trades), "wins": w, "losses": len(trades) - w,
            "win_pct": round(100 * w / max(1, len(trades)), 1), "pnl": round(sum(t.pnl for t in trades), 2)}
