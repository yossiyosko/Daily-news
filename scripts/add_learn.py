#!/usr/bin/env python3
"""Merge one learning unit into edition.json as the "learn" block.
Usage: add_learn.py <edition.json> <unit.json> <curriculum.json>
The unit file holds the day's content split into short parts (5-15 minutes each):
parts = [{n, title, minutes, explain?, svg?, svg_caption?, video?, deep?, exercise?, quiz?}].
Each part gets its own "done" button on the page. Titles and the plan come from the curriculum.
"""
import json, re, sys
ed_p, unit_p, cur_p = sys.argv[1:4]
ed = json.load(open(ed_p, encoding="utf-8"))
u = json.load(open(unit_p, encoding="utf-8"))
cur = json.load(open(cur_p, encoding="utf-8"))
uid = u["unit"]
meta = topic = None
for t in cur["topics"]:
    for i, x in enumerate(t["units"]):
        if x["id"] == uid:
            meta, topic, idx = x, t, i
if not meta:
    sys.exit(f"unit {uid} not in curriculum")
parts = u.get("parts") or []
if not 3 <= len(parts) <= 8:
    sys.exit("a unit needs 3-8 parts")
for k, p in enumerate(parts, 1):
    p["n"] = k
    m = p.get("minutes")
    if not isinstance(m, (int, float)) or not 5 <= m <= 15:
        sys.exit(f"part {k}: minutes must be 5-15")
    if not p.get("title"):
        sys.exit(f"part {k}: missing title")
    if not any(p.get(f) for f in ["explain", "svg", "video", "exercise", "quiz"]):
        sys.exit(f"part {k}: empty")
    for f in ["video", "deep"]:
        v = p.get(f)
        if v and not re.fullmatch(r"[A-Za-z0-9_-]{11}", v.get("id", "")):
            sys.exit(f"part {k}: bad {f} id")
        if v:
            pts = (v.get("summary") or {}).get("points") or []
            if not pts:
                print(f"WARNING part {k}: {f} has no Hebrew summary yet; add one from its transcript, or from its title, description and the publisher's pages with a basis line that says so")
            elif not 4 <= len(pts) <= 12 or any(not (x.get("h") or x.get("p")) or len(x.get("p", "")) > 500 for x in pts):
                sys.exit(f"part {k}: {f} summary must have 4-12 points, each with h or p (p up to 500 chars)")
    if re.search(r"<script|on\w+\s*=|javascript:|<foreignObject", p.get("svg") or "", re.I):
        sys.exit(f"part {k}: unsafe svg")
    q = p.get("quiz") or []
    if q and (len(q) > 3 or any(not 0 <= x["answer"] < len(x["options"]) for x in q)):
        sys.exit(f"part {k}: quiz must have 1-3 questions with a valid answer index")
ed["learn"] = {
    "name": cur["name"],
    "unit": uid, "title": meta["title"], "minutes": sum(p["minutes"] for p in parts),
    "topic_no": topic["n"], "topic": topic["name"], "unit_no": idx + 1, "topic_units": len(topic["units"]),
    "plan": [{"n": t["n"], "name": t["name"], "units": [x["id"] for x in t["units"]]} for t in cur["topics"]],
    **{k: u.get(k) for k in ["repeat", "lead", "ask", "reading", "parts"]},
}
json.dump(ed, open(ed_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("learn block added:", uid, meta["title"], len(parts), "parts")
