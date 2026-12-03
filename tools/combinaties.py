#!/usr/bin/env python3
"""Combinaties voor de pop-up "Maak het compleet" (spoor G).

Leest data/orderchamp/media-<datum>.json (handle, titel, opties, prijs, voorraad), data/ids.json (live_actief)
en, als die bestaat, data/tmp/site-compleet/G-producten.json (verse winkeluitlezing: type, prijs, voorraad,
eerste beeld). Schrijft data/combinaties.json {handle: [handle, ...]} en de snippet
thema/onderdelen/inhuys-compleet/inhuys-compleet-data.liquid.

Gebruik:
  python3 -I tools/combinaties.py              # draaien met de bestaande uitlezing
  python3 -I tools/combinaties.py --ophalen    # eerst https://www.in-huys.nl/products.json verversen
  python3 -I tools/combinaties.py --uitleg HANDLE   # score per kandidaat tonen

Regels (volgorde): 1 zelfde lijn die samen een geheel vormt, 2 logische aanvulling uit een ander type,
3 passend materiaal of dezelfde kleurtoon. Nooit: het product zelf, een andere kleur of maat van hetzelfde
model (UITV_GROEPEN uit tools/theme_build.py en modelfamilie), een product zonder voorraad, Flitsadvies.
Meldingen op stdout: producten zonder (genoeg) suggesties en suggesties die niet meer actief of op voorraad zijn.
"""
import zlib, ast, glob, json, math, os, re, sys, urllib.request
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
TMP = P("data", "tmp", "site-compleet")
UIT = P("data", "combinaties.json")
SNIPPET = P("thema", "onderdelen", "inhuys-compleet", "inhuys-compleet-data.liquid")
MIN_SUGG, MAX_SUGG = 2, 4

# ---------- invoer ----------

def uitv_groepen():
    """UITV_GROEPEN uit theme_build.py (alleen de literal, het script zelf wordt niet uitgevoerd)."""
    src = open(P("tools", "theme_build.py"), encoding="utf-8").read()
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "UITV_GROEPEN" for t in node.targets):
            return [[h for h, _ in g] for g in ast.literal_eval(node.value)]
    return []

def ophalen():
    os.makedirs(TMP, exist_ok=True)
    out, page = [], 1
    while True:
        req = urllib.request.Request(f"https://www.in-huys.nl/products.json?limit=250&page={page}", headers={"User-Agent": "inhuys-combinaties"})
        d = json.load(urllib.request.urlopen(req, timeout=60))["products"]
        if not d:
            break
        for x in d:
            out.append(dict(handle=x["handle"], title=x["title"], type=x["product_type"], vendor=x["vendor"], tags=x["tags"],
                            prijs=min(float(v["price"]) for v in x["variants"]), voorraad=any(v["available"] for v in x["variants"]),
                            nvar=len(x["variants"]), opties=[(o["name"], o["values"]) for o in x["options"]],
                            beeld=(x["images"][0]["src"] if x["images"] else None)))
        page += 1
    json.dump(out, open(os.path.join(TMP, "G-producten.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    return out

def laad():
    ids = json.load(open(P("data", "ids.json"), encoding="utf-8"))
    gid2h = {g: h for h, g in ids["producten"].items()}
    media = json.load(open(sorted(glob.glob(P("data", "orderchamp", "media-*.json")))[-1], encoding="utf-8"))
    prod = {}
    for g in ids["live_actief"]:
        h = gid2h.get(g) or (media.get(g) or {}).get("handle")
        if not h:
            print(f"! live_actief zonder handle: {g}")
            continue
        m = media.get(g)
        d = dict(handle=h, title="", type="", prijs=None, voorraad=None, opties=[], beeld=None, nvar=1, bron="ids")
        if m:
            v = m["variants"]["nodes"]
            d.update(title=m["title"], type=m.get("productType", ""), prijs=min(float(x["price"]) for x in v),
                     voorraad=(m.get("totalInventory") or 0) > 0, nvar=len(v),
                     opties=[(o["name"], [w["name"] for w in o["optionValues"]]) for o in m["options"]],
                     beeld=(m["media"]["nodes"][0]["image"]["url"] if m["media"]["nodes"] else None), bron="media")
        prod[h] = d
    # verse uitlezing van de winkel gaat voor (type, prijs, voorraad, beeld)
    fp = os.path.join(TMP, "G-producten.json")
    winkel = {x["handle"]: x for x in json.load(open(fp, encoding="utf-8"))} if os.path.exists(fp) else {}
    for h, x in winkel.items():
        if h in prod:
            prod[h].update(title=x["title"], type=x["type"], prijs=x["prijs"], voorraad=x["voorraad"], nvar=x["nvar"],
                           opties=[tuple(o) for o in x["opties"]], beeld=x["beeld"], bron="winkel")
        else:
            print(f"! in de winkel maar niet in live_actief: {h}")
    for h in prod:
        if winkel and h not in winkel:
            print(f"! in live_actief maar niet in de winkel: {h}")
    return prod

# ---------- soort, model, materiaal ----------

def soort(h, t, typ=""):
    s = h + " " + t.lower()
    if h == "flitsadvies": return "advies"
    if h.startswith("hoes-"): return "hoes"
    if "vloerbeschermer" in h: return "vloerbeschermer"
    if h.startswith("bank-"):
        if h == "bank-zeegras-klein" or "zits" in h or "zits" in t.lower(): return "bank"
        if "ottoman" in h or "ottomaan" in h: return "deel_ottoman"
        if "midden" in h: return "deel_midden"
        if "links" in h or "linker" in h: return "deel_links"
        return "deel_rechts"
    if "bistrotafel" in h: return "bistro_bar" if h.endswith("-bar") else "bistro_keuken" if h.endswith("-keuken") else "bistro_eet"
    if "eettafel" in h: return "eettafel"
    if "salontafel" in h: return "salontafel"
    if "bijzettafel" in h: return "bijzettafel"
    if h.startswith("bureau"): return "bureau"
    if "barkruk" in h or "barstoel" in h: return "barkruk_keuken" if "keuken" in h else "barkruk_bar"
    if "draaistoel" in h: return "draaistoel"
    if "fauteuil" in h: return "fauteuil"
    if "stoel" in h: return "eetstoel"
    if h.startswith("vaas") or h.startswith("pot-"): return "vaas"
    if h.startswith("schaal") or h.startswith("kom-"): return "schaal"
    if any(k in h for k in ("kaarsenhouder", "kandelaar", "lantaarn")): return "windlicht"
    if "hanglamp" in h: return "hanglamp"
    if "lamp" in h: return "lamp"
    if "kunstplant" in h: return "kunstplant"
    if "kussen" in h or "plaid" in h: return "kussen"
    if "wanddecoratie" in h or "wandhaak" in h: return "wand"
    if h.startswith("beeld"): return "beeld"
    if any(k in h for k in ("schelpenketting", "schelpentoren", "octo-ketting")): return "ketting"
    if "vloerbeschermer" in h: return "vloerbeschermer"
    if typ == "Kinderkamer": return "kind"
    return "accessoire"

FAM = [  # (regex op handle, modelfamilie): kleuren en uitvoeringen van een model delen een familie
    (r"^cloud-", "cloud"), (r"^breeze-", "breeze"), (r"^luna-", "luna"), (r"^boogstoel", "boog"), (r"^whale-", "whale"),
    (r"^scandi-stoel", "scandi-stoel"), (r"japandi", "japandi-zit"),
]

def familie(h):
    for rx, naam in FAM:
        if re.search(rx, h): return naam
    m = re.match(r"^(eetkamerstoel|draaistoel|fauteuil)-([a-z]+)", h)
    return m.group(1) + "-" + m.group(2) if m else h

SERIES = [  # rule 1: lijnen die samen een geheel vormen (naast de modelgroepen uit UITV_GROEPEN)
    ("japandi", r"japandi"), ("scandi", r"(^scandi-stoel|-scandi-)"), ("urban-chique", r"urban-chique"),
    ("slide-surf", r"^(surfboard|slide-surf-way)$"), ("travertijn", r"^(eettafel-dubrovnik|salontafel-craft)"),
]
AFFIN = {"bureau", "bijzettafel", "salontafel", "eettafel", "bank", "eetstoel", "barkruk_bar", "barkruk_keuken", "fauteuil", "draaistoel"}

def serie(h):
    return [n for n, rx in SERIES if re.search(rx, h)]

# aanvullingen per soort: soort -> {aanvulling: gewicht 1-9}
BANK = {"salontafel": 8, "bijzettafel": 5, "kussen": 6, "lamp": 5, "vaas": 4, "windlicht": 4, "kunstplant": 4, "fauteuil": 3, "schaal": 3, "wand": 2}
KIND = {"kind": 8}
COMP = {
    "bank": BANK,
    "deel_ottoman": {**BANK, "deel_midden": 7, "deel_links": 7, "deel_rechts": 7},
    "deel_midden": {**BANK, "deel_ottoman": 7, "deel_links": 7, "deel_rechts": 7},
    "deel_links": {**BANK, "deel_ottoman": 7, "deel_midden": 7, "deel_rechts": 7},
    "deel_rechts": {**BANK, "deel_ottoman": 7, "deel_midden": 7, "deel_links": 7},
    "eetstoel": {"eettafel": 8, "bistro_eet": 7, "vloerbeschermer": 5, "vaas": 4, "kunstplant": 3, "hanglamp": 2, "windlicht": 2},
    "barkruk_bar": {"bistro_bar": 9, "vloerbeschermer": 3, "hanglamp": 3, "vaas": 2},
    "barkruk_keuken": {"bistro_keuken": 9, "vloerbeschermer": 3, "hanglamp": 3, "vaas": 2},
    "fauteuil": {"salontafel": 6, "bijzettafel": 5, "kussen": 6, "lamp": 5, "kunstplant": 4, "vaas": 3, "schaal": 2},
    "draaistoel": {"salontafel": 5, "bijzettafel": 5, "kussen": 6, "lamp": 5, "kunstplant": 4, "vaas": 3, "bureau": 3},
    "eettafel": {"eetstoel": 9, "hanglamp": 5, "vaas": 5, "windlicht": 4, "schaal": 4, "kunstplant": 3},
    "bistro_eet": {"eetstoel": 9, "vaas": 3, "windlicht": 4, "hanglamp": 3},
    "bistro_bar": {"barkruk_bar": 9, "windlicht": 4, "vaas": 3, "hanglamp": 3},
    "bistro_keuken": {"barkruk_keuken": 9, "windlicht": 4, "vaas": 3, "hanglamp": 3},
    "salontafel": {"vaas": 6, "schaal": 6, "fauteuil": 6, "windlicht": 5, "kunstplant": 4, "bijzettafel": 4, "kussen": 3, "lamp": 3, "bank": 3},
    "bijzettafel": {"lamp": 6, "vaas": 5, "windlicht": 4, "salontafel": 4, "fauteuil": 4, "kunstplant": 3},
    "bureau": {"lamp": 8, "draaistoel": 8, "vaas": 4, "kunstplant": 4, "schaal": 3},
    "vaas": {"vaas": 6, "schaal": 5, "kunstplant": 5, "windlicht": 4, "beeld": 3, "bijzettafel": 2, "salontafel": 2, "wand": 1},
    "schaal": {"vaas": 6, "windlicht": 5, "schaal": 3, "kunstplant": 3, "beeld": 3, "salontafel": 3},
    "windlicht": {"vaas": 5, "windlicht": 5, "schaal": 5, "kunstplant": 3, "salontafel": 2},
    "lamp": {"vaas": 4, "bijzettafel": 4, "lamp": 3, "kussen": 3, "fauteuil": 3, "kunstplant": 3},
    "hanglamp": {"eettafel": 6, "bistro_eet": 5, "windlicht": 4, "vaas": 4, "kunstplant": 3, "hanglamp": 2},
    "kunstplant": {"vaas": 6, "kunstplant": 4, "windlicht": 3, "schaal": 3, "kussen": 2},
    "kussen": {"kussen": 6, "fauteuil": 3, "vaas": 3, "windlicht": 3, "lamp": 3, "bank": 2},
    "wand": {"wand": 6, "vaas": 3, "beeld": 3, "kussen": 2, "lamp": 2},
    "beeld": {"beeld": 5, "vaas": 4, "schaal": 4, "windlicht": 3, "wand": 3, "kunstplant": 3},
    "ketting": {"ketting": 5, "schaal": 5, "vaas": 4, "beeld": 3, "wand": 3, "windlicht": 3},
    "vloerbeschermer": {"eetstoel": 6, "windlicht": 3, "vaas": 2},
    "accessoire": {"vaas": 5, "beeld": 4, "schaal": 4, "windlicht": 3, "kunstplant": 3, "wand": 3},
    "kind": KIND, "hoes": KIND,
}
def cat(soort):
    return "deel" if soort.startswith("deel_") else "tafel" if soort in ("salontafel", "bijzettafel") else soort

MAXPERSOORT = {"deel": 2, "tafel": 1, "kind": 3, "hoes": 1, "vaas": 2, "windlicht": 2, "kussen": 2, "eetstoel": 2, "bank": 1}
MEUBEL = {"bank", "deel_ottoman", "deel_midden", "deel_links", "deel_rechts", "eetstoel", "barkruk_bar", "barkruk_keuken", "fauteuil",
          "draaistoel", "eettafel", "bistro_eet", "bistro_bar", "bistro_keuken", "salontafel", "bijzettafel", "bureau"}

MAT = {"keramiek": 1, "aluminium": 3, "brons": 2, "messing": 3, "rotan": 3, "bamboe": 3, "raffia": 3, "hout": 2, "walnoot": 2,
       "microcement": 3, "marmer": 3, "travertijn": 3, "glas": 2, "linnen": 1, "katoen": 1, "corduroy": 2, "stro": 2, "hooi": 2, "bouclé": 2, "boucle": 2}
TOON = {"licht": "wit crème creme beige zand latte mink coco naturel natural oatly parel zandwit".split(),
        "warm": "karamel tan umber okura bruin terracotta".split(), "metaal": "brons messing goud".split(),
        "donker": "zwart grijs antraciet".split(), "kleur": "blauw roze pistache".split()}

def tokens(d):
    tekst = (d["title"] + " " + d["handle"].replace("-", " ") + " " + " ".join(w for _, ws in d["opties"] for w in ws)).lower()
    mat = {m for m in MAT if m in tekst}
    toon = {t for t, ws in TOON.items() if any(re.search(r"\b" + w, tekst) for w in ws)}
    return mat, toon

# ---------- scoring ----------

def basis(prijs):
    return max(prijs or 0, 30.0)

def maak(prod, groepen):
    groep_van = {}
    for i, g in enumerate(groepen):
        for h in g: groep_van[h] = i
    info = {}
    for h, d in prod.items():
        d["soort"] = soort(h, d["title"], d["type"]); d["fam"] = familie(h); d["mat"], d["toon"] = tokens(d)
        d["serie"] = serie(h); d["groep"] = groep_van.get(h)
    def zelfde_model(a, b):
        if a["handle"] == b["handle"]: return True
        if a["groep"] is not None and a["groep"] == b["groep"]:
            sa, sb = a["soort"], b["soort"]
            ddeel, edeel = sa.startswith("deel_") or sa == "hoes", sb.startswith("deel_") or sb == "hoes"
            if not ddeel and not edeel: return True       # twee hele producten van één model: andere uitvoering
            if ddeel and edeel and sa == sb: return True   # twee keer hetzelfde deel
            return False                                    # hoofdproduct met zijn losse delen of hoes: aanvulling
        return a["fam"] == b["fam"] and a["soort"] == b["soort"] and a["groep"] is None and b["groep"] is None and a["fam"] != a["handle"]
    def score(p, c):
        """(score, reden) of None als niet toegestaan."""
        if c["handle"] == p["handle"] or c["soort"] == "advies" or not c["voorraad"] or zelfde_model(p, c): return None
        if p["groep"] is not None and p["groep"] == c["groep"]:
            if ("binnen" in p["handle"] and "buiten" in c["handle"]) or ("buiten" in p["handle"] and "binnen" in c["handle"]): return None  # hoes binnen past niet op jumpspot buiten
            if p["soort"].startswith("deel_") and c["soort"] == "bank": return None   # een los deel krijgt geen complete bank als aanvulling
        w = COMP.get(p["soort"], {}).get(c["soort"], 0)
        tier1 = False
        if p["groep"] is not None and p["groep"] == c["groep"]: tier1, w = True, max(w, 9)       # hoofdproduct met delen of hoes
        elif set(p["serie"]) & set(c["serie"]) and p["soort"] == c["soort"] == "kind":
            tier1, w = True, 9
        elif set(p["serie"]) & set(c["serie"]) and p["soort"] != c["soort"] and w and p["soort"] in AFFIN | {"bistro_eet"} and c["soort"] in AFFIN | {"bistro_eet"}:
            tier1 = True
        elif set(p["serie"]) & set(c["serie"]) and {p["soort"], c["soort"]} == {"salontafel", "bijzettafel"}:
            tier1, w = True, max(w, 4)
        s = (100 + w) if tier1 else w * 10
        reden = "1 lijn" if tier1 else ("2 aanvulling" if w else "3 materiaal/toon")
        mb = sum(MAT[m] for m in p["mat"] & c["mat"]) + 1.5 * len(p["toon"] & c["toon"])
        s += min(mb, 15) * (1.0 if w else 1.0)
        if not w and not tier1:
            # alleen op materiaal/kleur: toegestaan voor decoratie en kleine aanvullingen
            if c["soort"] in MEUBEL or p["soort"] in MEUBEL or mb < 3: return None
            s += 5
        pb, cb = basis(p["prijs"]), basis(c["prijs"])
        ratio = max(pb, cb) / min(pb, cb)
        cap = 12 if p["soort"] in MEUBEL and c["soort"] in MEUBEL else 5
        if cb > cap * pb and not tier1: return None
        if p["soort"] not in ("kind",) and cb < pb: ratio = max(1, ratio / 2)  # goedkoper bijwerk bij een duur product is normaal
        s -= 5 * math.log2(ratio)
        if not tier1: s += (zlib.crc32((p["handle"] + c["handle"]).encode()) % 100) / 100 * 3   # vaste ruis: spreidt gelijkwaardige kandidaten
        return s, reden
    return score

def kies(p, kand, score):
    """Top MAX_SUGG: eerst sterkste per soort (met maximum per soort), daarna aanvullen."""
    rij = []
    for c in kand:
        r = score(p, c)
        if r: rij.append((r[0], r[1], c))
    rij.sort(key=lambda x: (-x[0], x[2]["handle"]))
    gek, tel = [], Counter()
    gezien_fam = set()
    for pas in (0, 1):
        for s, r, c in rij:
            if c in [x[2] for x in gek] or len(gek) >= MAX_SUGG: continue
            if s < (18 if len(gek) >= MIN_SUGG else -1e9) and pas == 0: continue
            if c["fam"] in gezien_fam and c["fam"] != c["handle"]: continue   # één kleur of uitvoering per model
            if pas == 0 and tel[cat(c["soort"])] >= MAXPERSOORT.get(cat(c["soort"]), 1): continue
            if pas == 1 and len(gek) >= MIN_SUGG: continue
            gek.append((s, r, c)); tel[cat(c["soort"])] += 1; gezien_fam.add(c["fam"])
    return gek

def main():
    args = sys.argv[1:]
    if "--ophalen" in args: ophalen()
    prod = laad()
    groepen = uitv_groepen()
    score = maak(prod, groepen)
    kand = list(prod.values())
    tabel = {}
    for h, p in sorted(prod.items()):
        if p["soort"] == "advies": continue
        tabel[h] = [c["handle"] for _, _, c in kies(p, kand, score)]
    if "--uitleg" in args:
        h = args[args.index("--uitleg") + 1]; p = prod[h]
        print(h, p["soort"], p["prijs"], sorted(p["mat"]), sorted(p["toon"]))
        for s, r, c in kies(p, kand, score): print(f"  {s:6.1f} {r:16} {c['handle']} ({c['soort']}, {c['prijs']})")
        return
    oud = json.load(open(UIT, encoding="utf-8")) if os.path.exists(UIT) else {}
    # meldingen
    zonder = [h for h, v in tabel.items() if not v]; weinig = [h for h, v in tabel.items() if 0 < len(v) < MIN_SUGG]
    print(f"producten: {len(prod)} actief; in tabel: {len(tabel)}; minstens {MIN_SUGG} suggesties: {sum(len(v) >= MIN_SUGG for v in tabel.values())}")
    print("zonder suggestie:", zonder or "geen"); print("met één suggestie:", weinig or "geen")
    weg = {}
    for h, v in oud.items():
        for s in v:
            if s not in prod: weg.setdefault(s, []).append(h)
            elif not prod[s]["voorraad"]: weg.setdefault(s + " (geen voorraad)", []).append(h)
    for s, hs in weg.items(): print(f"! suggestie niet meer actief of op voorraad: {s} (in {len(hs)} lijsten)")
    for h in tabel:
        if h in oud: continue
    nieuw = [h for h in tabel if h not in oud]
    if nieuw: print("nieuw in de tabel:", ", ".join(nieuw[:20]), "..." if len(nieuw) > 20 else "")
    print("soorten:", dict(Counter(p["soort"] for p in prod.values())))
    json.dump(tabel, open(UIT, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
    compact = json.dumps(tabel, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    os.makedirs(os.path.dirname(SNIPPET), exist_ok=True)
    open(SNIPPET, "w", encoding="utf-8").write(
        "{%- comment -%} Gegenereerd door tools/combinaties.py uit data/combinaties.json. Niet met de hand wijzigen. {%- endcomment -%}\n"
        '<script type="application/json" id="inhuys-compleet-data">{% raw %}' + compact + "{% endraw %}</script>\n")
    print(f"geschreven: {UIT} en {SNIPPET} ({len(compact)} tekens)")

if __name__ == "__main__":
    main()
