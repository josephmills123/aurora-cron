import json, sys

d = json.load(open(sys.argv[1]))
print("TOP KEYS:", list(d.keys()))
for k in ("success", "ranAt", "source", "style", "engineMode", "dispatchedTrades",
          "dispatched", "blocked", "reason", "error", "message", "scanSummary"):
    if k in d:
        print(k, "=", json.dumps(d[k])[:600])

cp = d.get("checkedPairs") or d.get("pairs") or []
print("checkedPairs:", len(cp) if isinstance(cp, list) else type(cp))
if isinstance(cp, list):
    for p in cp:
        if not isinstance(p, dict):
            continue
        slim = {k: p.get(k) for k in ("symbol", "status", "outcome", "reason", "error",
                                       "strategy", "engine", "strategyId", "blockedBy",
                                       "setup", "confidence", "rr", "riskReward",
                                       "note", "detail", "score", "grade")
                if p.get(k) is not None}
        print(" -", slim)
        extra = {k: v for k, v in p.items() if k not in slim and isinstance(v, (str, int, float, bool))}
        if extra:
            print("     extra:", json.dumps(extra)[:400])
