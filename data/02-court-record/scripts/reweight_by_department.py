"""Holds the Appellate Division department mix fixed at its 1985-2009 shares and recomputes
the 2012-2026 plaintiff-liability (L) and dismissal (D) shares. Reads data/ad-240-runner-wilinski-split.csv.
Weights: each department's share of 1985-2009 decisions (all four outcome codes)."""
import csv, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "data" / "ad-240-runner-wilinski-split.csv"
rows = [r for r in csv.DictReader(open(p)) if r["theory"] == "all" and r["department"] != "all"]
pre = {r["department"]: r for r in rows if r["era"] == "1985-2009"}
post = {r["department"]: r for r in rows if r["era"] == "2012-2026"}
tot = sum(int(r["decisions"]) for r in pre.values())
out = {}
for k in ("L_share_of_classified", "D_share_of_classified"):
    out[k] = round(sum(int(pre[d]["decisions"]) / tot * float(post[d][k]) for d in pre), 1)
mix = {d: (round(100*int(pre[d]["decisions"])/tot,1), round(100*int(post[d]["decisions"])/sum(int(r["decisions"]) for r in post.values()),1)) for d in pre}
print("department share of decisions (1985-2009, 2012-2026):", mix)
print("2012-2026 shares at 1985-2009 department mix:", out)
