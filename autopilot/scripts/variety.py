#!/usr/bin/env python3
"""variety.py <D>: owner's rule 27 Dec, "everything is repetitive". Run by the brain before it pushes. Exit 1 if the posts
of day D (D, Db, Dc) share a format, or if cost per hour appears more than once. Prints the last 21 posts' mix."""
import json, re, sys, collections
from pathlib import Path
Q = Path(__file__).resolve().parents[1] / "queue"; D = sys.argv[1]
def fmt(q):
    p = json.loads((q / "post.json").read_text())
    if p.get("format"): return p["format"]
    return "cost" if re.search(r"an hour", p.get("title", ""), re.I) or p.get("series") == "cost_per_hour" else "other"
days = [q for q in sorted(Q.iterdir()) if re.match(r"20\d\d-\d\d-\d\d[bc]?$", q.name) and not (q / "dry").exists() and (q / "post.json").exists()]
today = {q.name: fmt(q) for q in days if q.name[:10] == D}
print("today:", today); print("last 21:", dict(collections.Counter(fmt(q) for q in [x for x in days if x.name[:10] <= D][-21:])))
dup = [f for f, n in collections.Counter(today.values()).items() if n > 1]
if dup: print(f"VARIETY: FAIL, format used twice on {D}: {dup}. Rewrite one of them."); sys.exit(1)
new = [q for q in days if q.name[:10] == D and D >= "2026-12-28"]
noref = [q.name for q in new if not (json.loads((q / "post.json").read_text()).get("market_ref") or "").strip()]
if noref: print(f"VARIETY: FAIL, no market_ref (which row of research/market.md or outliers.md this idea or structure comes from): {noref}"); sys.exit(1)
print("VARIETY: PASS")
