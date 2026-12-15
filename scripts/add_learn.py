#!/usr/bin/env python3
"""Merge one learning unit into edition.json as the "learn" block.
Usage: add_learn.py <edition.json> <unit.json> <curriculum.json>
The unit file holds the day's content (explain, svg, video, exercise, quiz, reading).
Titles, minutes and the plan come from the curriculum, so the page can draw progress.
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
v = u.get("video") or {}
if v and not re.fullmatch(r"[A-Za-z0-9_-]{11}", v.get("id", "")):
    sys.exit("bad video id")
for d in [u.get("deep")]:
    if d and not re.fullmatch(r"[A-Za-z0-9_-]{11}", d.get("id", "")):
        sys.exit("bad deep video id")
svg = u.get("svg", "")
if re.search(r"<script|on\w+\s*=|javascript:|<foreignObject", svg, re.I):
    sys.exit("unsafe svg")
qs = u.get("quiz", [])
if not 2 <= len(qs) <= 3 or any(not 0 <= q["answer"] < len(q["options"]) for q in qs):
    sys.exit("quiz must have 2-3 questions with a valid answer index")
ed["learn"] = {
    "name": cur["name"],
    "unit": uid, "title": meta["title"], "minutes": meta["min"],
    "topic_no": topic["n"], "topic": topic["name"], "unit_no": idx + 1, "topic_units": len(topic["units"]),
    "plan": [{"n": t["n"], "name": t["name"], "units": [x["id"] for x in t["units"]]} for t in cur["topics"]],
    **{k: u.get(k) for k in ["repeat", "lead", "ask", "explain", "svg", "svg_caption", "video", "deep", "exercise", "quiz", "reading"]},
}
json.dump(ed, open(ed_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("learn block added:", uid, meta["title"])
