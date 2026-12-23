"""Build the Project 240 source index from the report website's data.js.

Usage: python3 build_sources.py <data.js or decoded .json> <out_dir>
Re-run after each update to the report so the index matches it.
"""
import base64, csv, gzip, html, json, re, sys, collections, os

src, out = sys.argv[1], sys.argv[2]
raw = open(src, encoding="utf-8").read()
if raw.lstrip().startswith("{"):
    d = json.loads(raw)
else:
    d = json.loads(gzip.decompress(base64.b64decode(re.search(r'"([A-Za-z0-9+/=]+)"', raw).group(1))))
os.makedirs(out, exist_ok=True)
KIND = {"case": "Court decision", "report": "Report or study", "statute": "Statute or regulation",
        "our-analysis": "Our own research", "our-conclusion": "A conclusion we drew", "dataset": "Public dataset",
        "bill": "Bill", "government": "Government document", "news": "News", "constitution": "Constitution"}

# The report's data marks many different things "report". These rules give each its own label.
# The first match wins; anything unmatched stays "Report or study".
RELABEL = [(label_, re.compile(pattern)) for label_, pattern in [
    ("A conclusion we drew", r"^A conclusion we drew|^And compare uninsured-employer claims|^Because rates already assume"),
    ("Our own research", r"by our calculation$"),
    ("Explanatory note", r"^(Where the worker’s conduct is the sole|These bills leave that|The only recorded committee vote"
        r"|The 1910 law, Labor Law|Injuries 603|Deaths 12|Stop-work orders 11,313|Each suit, its court|The other exception is"
        r"|Smaller firms “would|\$75 in 1992|No unit stated|Chubb publishes no|Construction comp claims per worker"
        r"|Comp rates are built|No public liability price|Baldwin: the primary layer|Its wrap-up cost ran|Only the owner of a one-"
        r"|NYSIF does not publish|The NAIC basis does not|Claims experience, investment|Four installments"
        r"|The Fund paid all but|These were reserves for|We found no published)"),
    ("Bill", r"^S\.?\d+[-/ ]|^Construction Insurance Transparency Act"),
    ("Jury instruction", r"^PJI |Pattern Jury Instructions"),
    ("Statute or regulation", r"^(Workers['’] Compensation Law|Labor Law|Insurance Law|Financial Services Law|Penal Law|WCL|GOL|CPLR"
        r"|L \d{4}, ch|P\.L\. |\d+ NYCRR|§)"),
    ("Court record", r"complaint|docket$|^Court records|^2d Cir\., No\. [\d-]+$|and docket"),
    ("Court decision", r"(E\.D\.N\.Y\.|S\.D\.N\.Y\.|2d Cir\.|Second Circuit).*(opinion|order)"),
    ("Company filing", r"Form (10-K|8-K)|^Enstar FY"),
    ("Broadcast", r"Fresh Air, WHYY|^Saturday Night Live"),
    ("News", r"^(ABC7 New York|NBC News|ISHN|Insurance Journal)"),
    ("Public dataset", r"unionstats\.com|^U\.S\. Bureau of Labor Statistics, Quarterly|^BLS |^BLS, Census|American Community Survey"
        r"|^National Weather Service|R\.C\. 2(438|659)|Loss Cost Multipliers|^A\. Damodaran"),
    ("Government document", r"District Attorney|^Manhattan DA|Attorney General, press release|Department of Investigation|press release"
        r"|^House Judiciary Committee|^DFS, Report on Examination|MTA (Finance Committee|Board)|^WCB, |Council Res\.|^Advisory Committee on Judicial"),
]]

def kind(s):
    k = KIND.get(s.get("k"), s.get("k"))
    if s.get("k") == "report":
        for label_, pattern in RELABEL:
            if pattern.search(s.get("t", "")):
                return label_
    return k

def label(c):
    return f"Appendix {chr(ord('A') + c['n'] - 10)}" if c["n"] >= 10 else f"Chapter {c['n']}"

order, first_ch = [], {}
for c in d["chapters"]:
    seen = []
    for m in re.findall(r'data-n="(\d+)"', c["html"]):
        if m not in seen:
            seen.append(m)
    for m in seen:
        order.append((c, m))
        first_ch.setdefault(m, c)

rows = []
for c, n in order:
    note = d["notes"].get(n)
    if not note:
        continue
    for i, s in enumerate(note.get("s", []), 1):
        rows.append({"part": label(c), "chapter_title": c["title"], "note": n, "seq": i,
                     "kind": kind(s), "title": s.get("t", ""),
                     "citation": s.get("c", ""), "url": s.get("u", ""), "pin": s.get("pin", ""),
                     "passage": s.get("p", "")})

cols = list(rows[0].keys())
with open(os.path.join(out, "sources.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
json.dump({"built": d.get("built"), "updated": d.get("updated"), "rows": rows},
          open(os.path.join(out, "sources.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# unique documents
docs = collections.OrderedDict()
for r in rows:
    key = r["url"] or r["title"]
    e = docs.setdefault(key, {"title": r["title"], "kind": r["kind"], "url": r["url"], "parts": [], "notes": []})
    if r["part"] not in e["parts"]: e["parts"].append(r["part"])
    tag = f'{r["part"]} n{r["note"]}'
    if tag not in e["notes"]: e["notes"].append(tag)
with open(os.path.join(out, "documents.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["kind", "title", "url", "cited_in", "times_cited"])
    for e in sorted(docs.values(), key=lambda e: (e["kind"], e["title"].lower())):
        w.writerow([e["kind"], e["title"], e["url"], "; ".join(e["parts"]), len(e["notes"])])

def esc(t): return t.replace("|", "\\|").replace("\n", " ")
L = [f"# Project 240: sources by chapter\n",
     f"Built from the report website as of {d.get('updated')} (build {d.get('built')}). "
     f"{len(set(n for _, n in order))} source notes, {len(rows)} source entries, {len(docs)} distinct documents.\n",
     "Each numbered note is the source marker in the text. Entries marked *Our own research* or *A conclusion we drew* "
     "are Project 240's own work; the data and method behind them are in `data/`. An *Explanatory note* is our comment on the "
     "sources beside it.\n"]
cur = None
for c, n in order:
    if c is not cur:
        cur = c; L.append(f"\n## {label(c)}: {html.unescape(c['title'])}\n")
    note = d["notes"].get(n)
    if not note: continue
    L.append(f"**Note {n}**\n")
    for s in note.get("s", []):
        line = f"- {kind(s)}: {esc(s.get('c') or s.get('t'))}"
        if s.get("pin"): line += f", {esc(s['pin'])}"
        if s.get("u") and not s["u"].startswith("#"): line += f". <{s['u']}>"
        L.append(line)
        if s.get("p"): L.append(f'  > "{esc(s["p"])}"')
    L.append("")
open(os.path.join(out, "SOURCES.md"), "w", encoding="utf-8").write("\n".join(L))

# checks
used = set(n for _, n in order)
C = ["# Source checks (internal to-do list; not part of the public release)\n", f"Site build {d.get('built')}.\n"]
bad = [(n, d["notes"][n]["st"]) for n in sorted(used, key=int) if d["notes"].get(n, {}).get("st") in ("fix", "link-only")]
C.append(f"## Notes the site marks for attention ({len(bad)})\n")
C += [f"- Note {n} ({first_ch[n] and label(first_ch[n])}): status `{st}`" for n, st in bad] + [""]
nourl = [r for r in rows if not r["url"] and r["kind"] not in ("Our own research", "A conclusion we drew")]
C.append(f"## Outside sources with no link ({len(nourl)})\n")
C += [f"- {r['part']} note {r['note']}: {esc(r['citation'] or r['title'])}" for r in nourl] + [""]
own = collections.OrderedDict()
for r in rows:
    if r["kind"] in ("Our own research", "A conclusion we drew"):
        own.setdefault(r["title"], []).append(f"{r['part']} n{r['note']}")
C.append(f"## Our own research: each needs a pointer to its data file ({len(own)} distinct)\n")
C += [f"- {esc(t)} ({'; '.join(dict.fromkeys(v))})" for t, v in own.items()] + [""]
unused = sorted(set(d["notes"]) - used, key=lambda x: (len(x), x))
C.append(f"## Notes in the site data that no chapter cites ({len(unused)}): not in this index\n")
C.append(", ".join(unused) + "\n")
open(os.path.join(out, "CHECKS.md"), "w", encoding="utf-8").write("\n".join(C))
print(len(used), "notes", len(rows), "entries", len(docs), "docs", len(bad), "flagged", len(nourl), "no-url", len(own), "own")
