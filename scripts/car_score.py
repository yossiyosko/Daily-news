"""Car score (0-10) for Yossi's first car. Same method every day.
Criteria from his own words (Dec 14-15): the car itself, its condition, reliability,
how trustworthy the deal is, closeness to Beit Meir / Bnei Brak, price, time on sale,
chance of a price cut, fit as a first car for a new driver. Constraints: automatic,
small, up to 12,000 NIS for the car only, no suspicious deals.
"""
import re, datetime as dt

# reliability of the model and its automatic gearbox (0-3)
MODEL = {
 "דייהטסו סיריון":2.6, "סוזוקי ספלאש":2.6, "סוזוקי סוויפט":2.35, "טויוטה יאריס":2.7,
 "הונדה ג'אז":2.6, "הונדה ג׳אז":2.6, "מאזדה 2":2.1, "יונדאי i20":2.25, "יונדאי i10":2.3,
 "קיה פיקנטו":2.3, "קיה ריו":2.1, "ניסאן מיקרה":2.1, "ניסאן נוט":2.1, "מיצובישי קולט":2.0,
 "מיצובישי ספייס סטאר":2.1, "סוזוקי אלטו":2.0, "סוזוקי SX4":2.0, "שברולט ספארק":1.8,
 "אופל קורסה":1.6, "סקודה פאביה":1.5, "פולקסווגן פולו":1.5, "רנו קליאו":1.4,
 "פיג'ו 207":1.3, "פיג'ו 208":1.6, "סיטרואן C3":1.4, "שברולט סוניק":1.4, "שברולט אווו":1.3,
 "סיאט איביזה":1.4, "פיאט פונטו":1.3, "דאצ'יה סנדרו":1.6, "סוזוקי באלנו":2.2,
}
# robotic gearboxes or known gearbox trouble: never shown
EXCLUDED = ["טויוטה אייגו","סיטרואן C1","פיג'ו 107","פיג'ו 108","סקודה סיטיגו","פולקסווגן אפ",
            "פיאט 500","אופל אדם","סמארט","פורד פיאסטה","פורד פוקוס","פורד קה"]
SMALL = {"דייהטסו סיריון":1.0,"סוזוקי ספלאש":1.0,"יונדאי i10":1.0,"קיה פיקנטו":1.0,"ניסאן מיקרה":1.0,
         "שברולט ספארק":1.0,"הונדה ג'אז":0.95,"הונדה ג׳אז":0.95,"טויוטה יאריס":0.95,"סוזוקי אלטו":1.0,
         "מיצובישי ספייס סטאר":1.0,"סוזוקי סוויפט":0.9}
# closeness to Beit Meir or Bnei Brak (0-0.8)
NEAR = {"בני ברק":0.8,"רמת גן":0.8,"גבעתיים":0.8,"בית מאיר":0.8,"ירושלים":0.75,"מבשרת ציון":0.8,
        "בית שמש":0.75,"קרית יערים":0.8,"אבו גוש":0.8,"מעלה אדומים":0.65,"תל אביב יפו":0.7,
        "תל אביב":0.7,"פתח תקווה":0.7,"חולון":0.65,"בת ים":0.6,"ראשון לציון":0.6,"אור יהודה":0.75,
        "קרית אונו":0.75,"גבעת שמואל":0.75,"אלעד":0.6,"מודיעין":0.65,"מודיעין עילית":0.6,
        "ביתר עילית":0.6,"לוד":0.6,"רמלה":0.6,"הרצליה":0.5,"רעננה":0.45,"כפר סבא":0.45,
        "הוד השרון":0.45,"ראש העין":0.55,"יהוד":0.7,"שוהם":0.6,"רחובות":0.5,"נס ציונה":0.5}
FAR_DEFAULT = 0.2   # Haifa, north, south: shown only if everything else is excellent

def score(car, today=None):
    """car: dict with model, engine_cc, year, hand, km, price, city, posted (date),
    private (bool), price_dropped (bool), notes_plus / notes_minus (lists of short Hebrew),
    sedan (bool), red_flag (str or None). Returns (score or None, parts)."""
    today = today or dt.date.today()
    m = car["model"]
    if any(m.startswith(x) for x in EXCLUDED) or car.get("red_flag"):
        return None, {"excluded": car.get("red_flag") or "גיר רובוטי או בעייתי"}
    M = next((v for k,v in MODEL.items() if m.startswith(k)), 1.5)
    cc = car.get("engine_cc") or 1400
    E = 0.3 if cc < 1100 else 0.9 if cc < 1250 else 1.0 if cc <= 1650 else 0.8
    S = next((v for k,v in SMALL.items() if m.startswith(k)), 0.8) - (0.2 if car.get("sedan") else 0)
    km = car.get("km") or 200000
    C = 2.5 - max(0,(km-150000)/80000) - max(0,car.get("hand",3)-2)*0.3 \
        + min(0.5,max(0,car.get("year",2009)-2009)*0.08) \
        + 0.1*len(car.get("notes_plus",[])) - 0.1*len(car.get("notes_minus",[]))
    C = max(0, min(2.5, C))
    p = car["price"]
    P = 1.5 if p <= 9000 else max(0.0, 1.5 - (p-9000)/3000*0.9)
    D = next((v for k,v in NEAR.items() if car.get("city","").startswith(k)), FAR_DEFAULT)
    days = (today - car["posted"]).days if car.get("posted") else 0
    N = 0.4 if (days > 30 or car.get("price_dropped")) else 0.25 if days > 7 else 0.1
    T = 0.3 if car.get("private") else 0.15
    total = M+E+S+C+P+D+N+T
    return round(total*10/10.55, 1), dict(M=M,E=E,S=S,C=round(C,2),P=round(P,2),D=D,N=N,T=T)

THRESHOLD = 7.8   # the Swift 2009 1.5 (yad2 5j71gcik) under this same method
