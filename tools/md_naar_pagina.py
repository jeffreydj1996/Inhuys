#!/usr/bin/env python3
"""Zet een pagina (content/paginas/<handle>.md) of artikel (content/inspiratie/<handle>.md) om naar variabelen voor pageUpdate
respectievelijk articleUpdate in data/out/pageUpdate-<handle>.json en data/out/articleUpdate-<handle>.json.
Variabelen: {"id": gid, "page"|"article": {title, body, [summary], metafields: [global.title_tag, global.description_tag]}}.
Nooit isPublished, handle of templateSuffix. De body is het deel na de eerste regel '---'.
Opmaak: ## ### ####, alinea's, twee spaties aan het regeleinde = <br>, - en 1. lijsten, **vet**, [tekst](/pad), tabellen.
Weigert (exit 1) bij een open [AANVULLEN], een plaatshouder tussen blokhaken, een interne link naar een doel dat niet bestaat of een ontbrekend gid.
Doelen: data/ids.json (collecties, paginas, artikelen), data/orderchamp/media-2026-12-01.json (actieve producthandles), live pagina's en beleid (hieronder).
Gebruik: python3 -I tools/md_naar_pagina.py [--controle] content/paginas/x.md content/inspiratie/y.md ..."""
import html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "out")
MEDIA = os.path.join(ROOT, "data", "orderchamp", "media-2026-12-01.json")
LIVE_PAGINAS = {"contact": "gid://shopify/Page/160458670419", "inspiratie": "gid://shopify/Page/160576635219",
                "collecties": "gid://shopify/Page/160578011475", "interieuradvies": "gid://shopify/Page/160583745875"}
HERROEPEN_GID = "gid://shopify/Page/187418313043"
BELEID = {"refund-policy", "shipping-policy", "terms-of-service", "privacy-policy", "contact-information"}
BLOG = "trends"

def doelen():
    ids = json.load(open(os.path.join(ROOT, "data", "ids.json"), encoding="utf-8"))
    d = {f"/collections/{h}" for h in ids.get("collecties", {})}
    d |= {f"/pages/{h}" for h in list(ids.get("paginas", {})) + list(LIVE_PAGINAS) + ["herroepen"]}
    d |= {f"/blogs/{BLOG}/{h}" for h in ids.get("artikelen", {})} | {f"/blogs/{BLOG}", "/"}
    d |= {f"/policies/{b}" for b in BELEID}
    try:
        for p in json.load(open(MEDIA, encoding="utf-8")).values():
            if p.get("status") == "ACTIVE": d.add(f"/products/{p['handle']}")
    except OSError: pass
    return d, ids

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)

def naar_html(s):
    uit, lijst, alinea, tabel = [], None, [], []
    def sluit():
        nonlocal lijst, alinea, tabel
        if alinea: uit.append("<p>" + inline(" ".join(alinea)) + "</p>"); alinea = []
        if lijst: uit.append(f"</{lijst}>"); lijst = None
        if tabel:
            rijen = [[c.strip() for c in r.strip("|").split("|")] for r in tabel if not re.match(r"^\|[\s|:-]+\|$", r)]
            uit.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rijen[0]) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rijen[1:]) + "</tbody></table>")
            tabel = []
    for r0 in s.split("\n"):
        r = r0.rstrip()
        if not r: sluit(); continue
        if r.startswith("|"):
            if alinea or lijst: sluit()
            tabel.append(r); continue
        if tabel: sluit()
        m = re.match(r"^(#{2,4})\s+(.*)", r)
        if m: sluit(); n = len(m.group(1)); uit.append(f"<h{n}>{inline(m.group(2))}</h{n}>"); continue
        m = re.match(r"^\s*(\d+\.|[-*])\s+(.*)", r)
        if m:
            soort = "ol" if m.group(1)[0].isdigit() else "ul"
            if alinea: sluit()
            if lijst != soort:
                if lijst: uit.append(f"</{lijst}>")
                uit.append(f"<{soort}>"); lijst = soort
            uit.append(f"<li>{inline(m.group(2))}</li>"); continue
        if lijst: sluit()
        alinea.append(r.strip())
    sluit()
    return "".join(uit)

def alinea_naar_html(s):
    """Alinea's met harde regeleinden (twee spaties): <br> alleen daar, andere regeleinden worden een spatie."""
    blokken = []
    for blok in re.split(r"\n\s*\n", s):
        regels = blok.split("\n")
        if len(regels) > 1 and not any(re.match(r"^(#{2,4}\s|\s*(\d+\.|[-*])\s|\|)", r) for r in regels):
            tekst = ""
            for i, r in enumerate(regels):
                tekst += r.strip() + ("\x00" if r.endswith("  ") and i < len(regels) - 1 else (" " if i < len(regels) - 1 else ""))
            blokken.append("<p>" + "<br>".join(inline(x) for x in tekst.split("\x00")) + "</p>")
        else:
            blokken.append(naar_html(blok))
    return "".join(blokken)

def lees(path):
    md = open(path, encoding="utf-8").read()
    kop, sep, body = md.partition("\n---\n")
    fouten = []
    if not sep: return None, [f"geen scheidingsregel '---' tussen kopblok en tekst"]
    m = re.match(r"# (.+)", kop); titel = m.group(1).strip() if m else None
    mt = re.search(r"^Meta-titel \(\d+\): (.*?)\s*$", kop, re.M)
    md_ = re.search(r"^(?:Meta-description \(\d+\)|Samenvatting / meta-description): (.*?)\s*$", kop, re.M)
    handle = re.search(r"^Handle: `/(pages|blogs/" + BLOG + r")/([^`]+)`", kop, re.M)
    if not (titel and mt and md_ and handle): return None, ["kopblok mist titel, Meta-titel, omschrijving of Handle"]
    soort = "pagina" if handle.group(1) == "pages" else "artikel"
    return {"titel": titel, "seo_titel": mt.group(1).strip(), "seo_desc": md_.group(1).strip(), "handle": handle.group(2), "soort": soort, "body": body.strip("\n")}, fouten

def controleer(d, ids, bestaan):
    f = []
    b = d["body"]
    for i, r in enumerate(b.split("\n"), 1):
        if "[AANVULLEN" in r: f.append(f"open veld [AANVULLEN] in regel {i} van de tekst")
    for m in re.finditer(r"\[([^\]]*)\](?!\()", b): f.append(f"plaatshouder tussen blokhaken: [{m.group(1)[:50]}]")
    for m in re.finditer(r"\]\((/[^)\s]*)\)", b):
        if m.group(1) not in bestaan: f.append(f"interne link naar een doel dat niet bestaat: {m.group(1)}")
    for m in re.finditer(r"\]\((?!/)([^)\s]*)\)", b): f.append(f"link zonder interne pad: {m.group(1)}")
    n = len(re.findall(r"\]\(/", b))
    if n < 3: f.append(f"{n} interne links (minstens 3)")
    if len(d["seo_titel"]) > 60: f.append(f"SEO-titel {len(d['seo_titel'])} tekens (max 60)")
    if len(d["seo_desc"]) > 155: f.append(f"SEO-omschrijving {len(d['seo_desc'])} tekens (max 155)")
    return f

def gid_voor(d, ids):
    if d["soort"] == "pagina":
        g = ids.get("paginas", {}).get(d["handle"]) or LIVE_PAGINAS.get(d["handle"]) or (HERROEPEN_GID if d["handle"] == "herroepen" else None)
    else:
        g = ids.get("artikelen", {}).get(d["handle"])
    return g

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    alleen = "--controle" in sys.argv
    if not args: sys.exit(__doc__)
    bestaan, ids = doelen(); rc = 0
    os.makedirs(OUT, exist_ok=True)
    for p in args:
        d, f = lees(p)
        if d:
            f += controleer(d, ids, bestaan)
            g = gid_voor(d, ids)
            if not g: f.append(f"geen gid bekend voor {d['handle']} (data/ids.json en live pagina's)")
        if f:
            rc = 1; print(f"FOUT {p}:\n" + "".join(f"  - {x}\n" for x in f), end=""); continue
        body = alinea_naar_html(d["body"])
        mf = [{"namespace": "global", "key": "title_tag", "type": "single_line_text_field", "value": d["seo_titel"]},
              {"namespace": "global", "key": "description_tag", "type": "single_line_text_field", "value": d["seo_desc"]}]
        if d["soort"] == "pagina":
            naam, inp = "pageUpdate", {"title": d["titel"], "body": body, "metafields": mf}
            v = {"id": g, "page": inp}
        else:
            naam, inp = "articleUpdate", {"title": d["titel"], "body": body, "summary": "<p>" + html.escape(d["seo_desc"], quote=False) + "</p>", "metafields": mf}
            v = {"id": g, "article": inp}
        if alleen: print(f"OK   {p} ({naam}, {len(body)} tekens HTML)"); continue
        uit = os.path.join(OUT, f"{naam}-{d['handle']}.json")
        json.dump(v, open(uit, "w", encoding="utf-8"), ensure_ascii=False)
        print(f"OK   {p} -> {os.path.relpath(uit, ROOT)} ({len(body)} tekens HTML)")
    sys.exit(rc)
