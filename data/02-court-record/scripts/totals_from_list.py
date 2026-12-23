"""Recomputes the totals by department and the overall shares from
appellate-decision-list/appellate-decisions.csv. No database needed."""
import collections, csv, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(root / "appellate-decision-list" / "appellate-decisions.csv", encoding="utf-8")))
groups = {"all": rows}
for r in rows:
    groups.setdefault("department " + r["department"], []).append(r)
print("group,decisions,L,D,F,U,L_share,D_share,F_share")
for name in sorted(groups):
    c = collections.Counter(r["outcome_code"] for r in groups[name])
    n = c["L"] + c["D"] + c["F"]
    print(name, len(groups[name]), *(c[k] for k in "LDFU"), *(round(100 * c[k] / n, 1) for k in "LDF"), sep=",")
