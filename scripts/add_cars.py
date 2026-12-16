#!/usr/bin/env python3
"""Merge the day's Yad2 cars into edition.json as the "cars" block.
Usage: add_cars.py <edition.json> <cars.json>
cars.json: {"date": "16/12", "since": "15/12", "checked": N, "blocked": null or text,
            "note": text, "listings": [ {id, model, sub, year, hand, km, price, city,
            engine_cc, private, posted "YYYY-MM-DD", price_dropped, notes_plus, notes_minus,
            sedan, red_flag, img, why, check} ... ]}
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
ed["cars"] = {"date": c["date"], "since": c.get("since"), "checked": c.get("checked", len(c.get("listings", []))),
              "threshold": THRESHOLD, "ref": {"name": "סוזוקי סוויפט 2009, 1.5"},
              "blocked": c.get("blocked"), "note": c.get("note"), "items": items}
json.dump(ed, open(ed_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("cars block:", len(items), "at or above", THRESHOLD)
