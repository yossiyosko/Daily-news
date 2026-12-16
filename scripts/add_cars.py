#!/usr/bin/env python3
"""Merge the day's Yad2 cars into edition.json as the "cars" block.
Usage: add_cars.py <edition.json> <cars.json>
cars.json: {"date": "16/12", "since": "15/12", "checked": N, "blocked": null or text,
            "note": text, "listings": [ {id, model, sub, year, hand, km, price, city,
            engine_cc, private, posted "YYYY-MM-DD", price_dropped, notes_plus, notes_minus,
            sedan, red_flag, img, why, check} ... ],
            "ref_status": {"live": true|false|null, "checked": "16/12 14:00", "price", "km", "hand",
                           "city", "note": one short Hebrew line, own words}}
"ref_status" is the daily re-check of the Swift listing 5j71gcik he is considering (read only).
Each listing is scored here with car_score.py; only those at or above the Swift's score are kept.
"""
import json, re, sys, os, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from car_score import score, THRESHOLD
ed_p, cars_p = sys.argv[1:3]
ed = json.load(open(ed_p, encoding="utf-8"))
c = json.load(open(cars_p, encoding="utf-8"))
today = dt.date.fromisoformat(c["today"]) if c.get("today") else dt.date.today()
items = []
for x in c.get("listings", []):
    if not re.fullmatch(r"[a-z0-9]{8}", x.get("id", "")):
        sys.exit("bad listing id " + str(x.get("id")))
    if x.get("img") and not re.fullmatch(r"img/cars/[a-z0-9]{8}\.jpg", x["img"]):
        sys.exit("bad image path " + x["img"])
    car = dict(x)
    if car.get("posted"):
        car["posted"] = dt.date.fromisoformat(car["posted"])
    s, parts = score(car, today)
    print(x["id"], x["model"], s, parts)
    if s is not None and s >= THRESHOLD:
        items.append({k: x.get(k) for k in ["id", "model", "sub", "year", "hand", "km", "price", "city", "img", "why", "check"]}
                     | {"score": s, "seller": "מוכר פרטי" if x.get("private") else "סוחר",
                        "posted": car["posted"].strftime("%d/%m") if car.get("posted") else None})
items.sort(key=lambda i: -i["score"])
ref = {"name": "סוזוקי סוויפט 2009, 1.5", "id": "5j71gcik"}
rs = c.get("ref_status") or {}
if rs:
    if rs.get("live") not in (True, False, None):
        sys.exit("ref_status.live must be true, false or null")
    ref |= {"live": rs.get("live"), "checked": str(rs.get("checked") or "")[:20]}
    for k in ["price", "km", "hand"]:
        if rs.get(k) is not None:
            ref[k] = int(rs[k])
    for k in ["city", "note"]:
        if rs.get(k):
            ref[k] = str(rs[k])[:140]
ed["cars"] = {"date": c["date"], "since": c.get("since"), "checked": c.get("checked", len(c.get("listings", []))),
              "threshold": THRESHOLD, "ref": ref,
              "blocked": c.get("blocked"), "note": c.get("note"), "items": items}
json.dump(ed, open(ed_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("cars block:", len(items), "at or above", THRESHOLD)
