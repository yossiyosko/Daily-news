#!/usr/bin/env python3
"""Turn edition.json into SQL for publishing to Supabase (table news_editions), for runs that cannot push to GitHub.
Usage: python3 scripts/publish_supabase.py edition.json OUTDIR
Writes OUTDIR/00-clear.sql, OUTDIR/01.sql ... (one chunk each), OUTDIR/99-finish.sql and OUTDIR/check.txt.
Send each .sql file, in order, unchanged, to the Supabase execute_sql tool (project xrrvtqthsgpsciulbsxj).
99-finish.sql answers ok=true only when the stored edition is byte-identical to this one; if it says false,
run the query in check.txt, resend every chunk whose md5 differs, then send 99-finish.sql again.
Car photos given as img/cars/<id>.jpg are inlined as small data URLs, because this path cannot upload files.
"""
import json, sys, os, re, io, base64, hashlib, time
ed_p, out = sys.argv[1:3]
root = os.path.dirname(os.path.abspath(ed_p))
ed = json.load(open(ed_p, encoding="utf-8"))
ed.setdefault("rev", int(time.time()))
def inline(path):
    f = os.path.join(root, path)
    if not os.path.exists(f):
        return None
    data = open(f, "rb").read()
    try:
        from PIL import Image
        im = Image.open(f).convert("RGB")
        if im.size[0] > 560:
            im = im.resize((560, round(im.size[1] * 560 / im.size[0])), Image.LANCZOS)
        b = io.BytesIO(); im.save(b, "JPEG", quality=62, optimize=True); data = b.getvalue()
    except Exception:
        pass
    return "data:image/jpeg;base64," + base64.b64encode(data).decode()
for it in (ed.get("cars") or {}).get("items", []):
    if re.fullmatch(r"img/cars/[a-z0-9]{8}\.jpg", it.get("img") or ""):
        it["img"] = inline(it["img"])
body = json.dumps(ed, ensure_ascii=False, separators=(",", ":"))
assert "$ed$" not in body
E = ed["edition"]; assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", E)
os.makedirs(out, exist_ok=True)
for f in os.listdir(out):
    if f.endswith(".sql") or f == "check.txt":
        os.remove(os.path.join(out, f))
open(f"{out}/00-clear.sql", "w").write(f"delete from public.news_edition_parts where edition='{E}';")
N = 9000
parts = [body[i:i + N] for i in range(0, len(body), N)]
md5s = []
for n, p in enumerate(parts, 1):
    md5s.append(hashlib.md5(p.encode()).hexdigest())
    open(f"{out}/{n:02d}.sql", "w", encoding="utf-8").write(
        f"insert into public.news_edition_parts(edition,n,body) values ('{E}',{n},$ed${p}$ed$) "
        f"on conflict (edition,n) do update set body=excluded.body returning n, md5(body)='{md5s[-1]}' as ok;")
full = hashlib.md5(body.encode()).hexdigest()
open(f"{out}/99-finish.sql", "w").write(
    f"insert into public.news_editions(edition,body,md5) select '{E}', string_agg(body,'' order by n), md5(string_agg(body,'' order by n)) "
    f"from public.news_edition_parts where edition='{E}' and n<={len(parts)} on conflict (edition) do update set body=excluded.body, md5=excluded.md5, at=now() "
    f"returning edition, md5='{full}' as ok, length(body);")
open(f"{out}/check.txt", "w").write(
    f"select n, md5(body) from public.news_edition_parts where edition='{E}' order by n;\nexpected:\n" +
    "\n".join(f"{i} {m}" for i, m in enumerate(md5s, 1)) + "\n")
print(f"{len(parts)} chunks, {len(body)} chars, md5 {full}, rev {ed['rev']}")
