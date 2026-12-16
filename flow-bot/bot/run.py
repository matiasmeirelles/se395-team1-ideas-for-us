import argparse, json
from .pipeline import SyntheticFlow, run, summary, asdict

p = argparse.ArgumentParser(description="Run Flow Bot on paper and export trades for the dashboard")
p.add_argument("--days", type=int, default=365)
p.add_argument("--seed", type=int, default=7)
p.add_argument("--min-grade", type=float, default=.80)
p.add_argument("--out", default="trades.json")
a = p.parse_args()
trades = run(SyntheticFlow(a.days, seed=a.seed), min_grade=a.min_grade)
json.dump([asdict(t) for t in trades], open(a.out, "w"))
print(summary(trades), "->", a.out)
