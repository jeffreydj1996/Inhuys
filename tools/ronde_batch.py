#!/usr/bin/env python3
"""Hulpscript van de Orderchamp-ronde (regel 2g): de vaste stappen van de hoofdsessie rond een batch nieuwe modellen.
De agents doen het werk (feiten, plan, tekst, controle, plaatsen, foto's); dit script doet de registratie en de controles.
Batches staan in data/tmp/ronde/batches.json (lijst van lijsten modellen uit ronde-<datum>-modellen.json).

  python3 -I tools/ronde_batch.py concepten <lezer.output> [tool-results ...]   importteksten -> data/orderchamp/<handle>.json
  python3 -I tools/ronde_batch.py voorbereiden <n> <uitlezing.json>             batch n: gids als concept bekend maken, invoer per model schrijven
  python3 -I tools/ronde_batch.py registreer <n> <uitlezing.json>               na de teksten: plan toetsen, registreren, omzetten, controleren
  python3 -I tools/ronde_batch.py verifieer <n> <uitlezing.json> <logboek ...>  na het plaatsen: byte-voor-byte, kandidaten voor live bepalen
  python3 -I tools/ronde_batch.py naar-live <n>                                 kandidaten onder naar_live zetten en de mutatievariabelen drukken
  python3 -I tools/ronde_batch.py afronden <n>                                  na het live zetten: winkelcontrole, lijsten leeg, status bijwerken
Uitvoer per batch in data/tmp/ronde/: <model>.json (invoer), <model>-plan.json (agent), <model>-fotos.json, batch-<n>-*.json."""
import collections, csv, html, json, os, re, subprocess, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RD = os.path.join(ROOT, "data", "tmp", "ronde"); IDS = os.path.join(ROOT, "data", "ids.json")
DROPSHIP = ("Pole To Pole", "Jupiduu - Designed for Kids")
KANALEN = ["295833895251", "295833928019", "295833993555", "329534734675", "329534996819"]

def ids_lees(): return json.load(open(IDS, encoding="utf-8"))
def ids_schrijf(d): open(IDS, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
def batch(n): return json.load(open(os.path.join(RD, "batches.json"), encoding="utf-8"))[int(n) - 1]
def py(*a): return subprocess.run([sys.executable, "-I", *a], capture_output=True, text=True, cwd=ROOT)
def bestand(u): return u.rsplit("/", 1)[-1].split("?")[0].lower() if u else ""

def knopen(paden, sleutel):
    """Productknopen (met het veld `sleutel`) uit lezer-logboeken en los opgeslagen toolresultaten."""
    P = {}
    def vind(o):
        if isinstance(o, dict):
            if str(o.get("id", "")).startswith("gid://shopify/Product/") and sleutel in o:
                # een uitlezing uit Shopify heeft metafields als {nodes: [...]}; een afgedrukt variabelenbestand (lijst) telt niet en overschrijft nooit een uitlezing
                echt = isinstance(o.get("metafields"), dict) or "metafields" not in o
                if echt or o["id"] not in P: P[o["id"]] = o
            for v in o.values(): vind(v)
        elif isinstance(o, list):
            for x in o: vind(x)
        elif isinstance(o, str) and "gid://shopify/Product/" in o and o.lstrip()[:1] in "{[":
            try: vind(json.loads(o))
            except Exception: pass
    def tekst(t):
        m = re.search(r"[\[{].*[\]}]", t, re.S)
        if m:
            try: vind(json.loads(m.group(0)))
            except Exception: pass
    for pad in paden:
        ruw = open(pad, encoding="utf-8", errors="ignore").read()
        try: vind(json.loads(ruw)); continue
        except Exception: pass
        for line in ruw.split("\n"):
            try: d = json.loads(line)
            except Exception: continue
            c = (d.get("message") or {}).get("content")
            for x in c if isinstance(c, list) else []:
                if isinstance(x, dict) and x.get("type") == "tool_result":
                    cc = x.get("content")
                    for t in ([cc] if isinstance(cc, str) else [y.get("text", "") for y in cc if isinstance(y, dict)]): tekst(t)
        if not P: tekst(ruw)
    return P

def concepten(paden):
    P = knopen(paden, "descriptionHtml")
    for g, n in P.items(): json.dump({"product": n}, open(os.path.join(ROOT, "data", "orderchamp", f"{n['handle']}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(P)} concepten geschreven naar data/orderchamp/<handle>.json")

def voorbereiden(n, uitlezing):
    P = json.load(open(uitlezing, encoding="utf-8")); d = ids_lees(); B = batch(n)
    waar = collections.defaultdict(set)
    for g, p in P.items():
        for m in p["media"]["nodes"]: waar[m["id"]].add(g); waar[bestand((m.get("image") or {}).get("url", ""))].add(g)
    rc, mv, be = set(d.get("ronde_concepten", [])), set(d.get("media_varianten", [])), d.setdefault("bestanden_eigen", [])
    bezet = set(d["producten"].values()) | set(d["live_tekst"].values()); over = []
    for m in B:
        prods = []
        for p in m["producten"]:
            g = p["gid"]; k = P.get(g)
            if not k or k["status"] != "DRAFT" or k["vendor"] not in DROPSHIP or g in bezet: over.append((m["model"], p["handle"], "geen DRAFT-concept van een Orderchamp-merk of al geregistreerd")); continue
            if not os.path.exists(os.path.join(ROOT, "data", "orderchamp", f"{k['handle']}.json")): over.append((m["model"], k["handle"], "importtekst ontbreekt")); continue
            rc.add(g); mv.add(g)
            for x in k["media"]["nodes"]:
                if len(waar[x["id"]]) == 1 and len(waar[bestand((x.get("image") or {}).get("url", ""))]) == 1 and x["id"] not in be: be.append(x["id"])
            prods.append({"gid": g, "orderchamp_handle": k["handle"], "titel": k["title"], "voorraad": k.get("totalInventory") or 0,
                          "varianten": [(v["title"], v.get("sku"), v.get("price"), v.get("inventoryQuantity")) for v in k["variants"]["nodes"]],
                          "uitlezing": f"data/orderchamp/{k['handle']}.json"})
        json.dump({"model": m["model"], "naam": m.get("naam"), "categorie": m.get("categorie"), "bestaand": m.get("bestaand"), "bestaand_pad": m.get("bestaand_pad"),
                   "feiten": f"data/feiten/{m['model']}.md", "plan": f"data/tmp/ronde/{m['model']}-plan.json", "producten": prods},
                  open(os.path.join(RD, f"{m['model']}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    d["ronde_concepten"], d["media_varianten"] = sorted(rc), sorted(mv); ids_schrijf(d)
    print(f"batch {n}: {len(B)} modellen, {sum(1 for m in B for _ in m['producten']) - len(over)} producten voorbereid; overgeslagen {over}")
    print(json.dumps([m["model"] for m in B]))

def registreer(n, uitlezing):
    P = json.load(open(uitlezing, encoding="utf-8")); d = ids_lees(); B = batch(n)
    fout, klaar = [], []
    bezet = {**d["producten"], **d["live_tekst"]}
    for m in B:
        pp = os.path.join(RD, f"{m['model']}-plan.json"); inv = json.load(open(os.path.join(RD, f"{m['model']}.json"), encoding="utf-8"))
        if not os.path.exists(pp): fout.append(f"{m['model']}: geen plan"); continue
        try: plan = json.load(open(pp, encoding="utf-8"))
        except Exception as e: fout.append(f"{m['model']}: plan geen geldige JSON ({e})"); continue
        toegestaan = {p["gid"]: p for p in inv["producten"]}
        rijen = [r for r in plan.get("producten", []) if r.get("soort") in ("vol", "kort")]
        rijen.sort(key=lambda r: r["soort"] != "vol")                                  # hoofdproducten eerst
        for r in rijen:
            h, g = r.get("onze_handle", ""), r.get("gid")
            if g not in toegestaan: fout.append(f"{m['model']}: {h} gid hoort niet bij dit model"); continue
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", h): fout.append(f"{m['model']}: ongeldige handle {h!r}"); continue
            if bezet.get(h) not in (None, g): fout.append(f"{m['model']}: handle {h} is al van een ander product"); continue
            md = os.path.join(ROOT, "content", "producten", f"{h}.md")
            if not os.path.exists(md): fout.append(f"{m['model']}: tekst ontbreekt voor {h}"); continue
            if r["soort"] == "kort" and r.get("hoofdproduct") not in bezet: fout.append(f"{m['model']}: hoofdproduct {r.get('hoofdproduct')} van {h} is onbekend"); continue
            x = py("tools/status.py", "set", h, f"gid={g}", f"model={m['model']}", "feiten=klaar", "tekst=klaar")
            if x.returncode: fout.append(f"{m['model']}: status.py {h}: {x.stderr[-200:]}"); continue
            bezet[h] = g
            d = ids_lees(); d.setdefault("orderchamp_handles", {})[h] = toegestaan[g]["orderchamp_handle"]; ids_schrijf(d)
            c = py("tools/check_tekst.py", os.path.relpath(md, ROOT)); v = py("tools/md_naar_vars.py", os.path.relpath(md, ROOT))
            uit = os.path.join(ROOT, "data", "out", f"productSet-{h}.json")
            if "FOUT" in c.stdout or c.returncode: fout.append(f"{h}: check_tekst: " + " | ".join(l for l in c.stdout.split("\n") if "FOUT" in l)[:400]); continue
            if v.returncode or not os.path.exists(uit): fout.append(f"{h}: md_naar_vars: {(v.stdout + v.stderr)[-300:]}"); continue
            a = sorted((str(z.get("sku")), f'{float(z["price"]):.2f}') for z in json.load(open(uit, encoding="utf-8"))["variants"])
            b = sorted((str(z.get("sku")), f'{float(z["price"]):.2f}') for z in P[g]["variants"]["nodes"])
            if a != b: fout.append(f"{h}: varianten in de tekst {a} wijken af van Orderchamp {b}"); continue
            klaar.append({"model": m["model"], "handle": h, "gid": g, "soort": r["soort"], "titel": json.load(open(uit, encoding="utf-8"))["title"]})
        # fotowerk per model
        fotos = {}
        for k in klaar:
            if k["model"] != m["model"]: continue
            node = P[k["gid"]]; eigen = set(ids_lees().get("bestanden_eigen", []))
            fotos[k["gid"]] = {"handle": k["handle"], "titel": k["titel"], "varianten": [{"id": v["id"], "naam": v["title"]} for v in node["variants"]["nodes"]],
                               "media": [{"id": x["id"], "url": (x.get("image") or {}).get("url", ""), "alt_wijzigen": x["id"] in eigen and not (x.get("alt") or "").strip()} for x in node["media"]["nodes"]]}
        json.dump(fotos, open(os.path.join(RD, f"{m['model']}-fotos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump({"klaar": klaar, "fout": fout}, open(os.path.join(RD, f"batch-{n}-klaar.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    per = collections.defaultdict(list)
    for k in klaar: per[k["model"]].append(k["handle"])
    print(f"batch {n}: {len(klaar)} producten klaar om te plaatsen in {len(per)} modellen; {len(fout)} fouten")
    for f in fout[:20]: print("  FOUT", f[:300])
    print(json.dumps([{"model": k, "handles": v} for k, v in per.items()], ensure_ascii=False))

def verifieer(n, uitlezing, logs):
    P = json.load(open(uitlezing, encoding="utf-8")); d = ids_lees()
    K = json.load(open(os.path.join(RD, f"batch-{n}-klaar.json"), encoding="utf-8"))["klaar"]
    N = knopen(logs, "descriptionHtml"); actief = set(d.get("live_actief", []))
    sku_live = collections.defaultdict(set)
    for g, p in P.items():
        if g in actief:
            for v in p["variants"]["nodes"]:
                if v.get("sku"): sku_live[str(v["sku"])].add(g)
    nodes, uit, niet = {}, [], []
    for k in K:
        nd = N.get(k["gid"])
        if not nd or not isinstance(nd.get("metafields"), dict): niet.append((k["handle"], "geen uitlezing na het plaatsen")); continue
        nd = dict(nd); ms = nd["metafields"]["nodes"]; x = [y for y in ms if y["namespace"] == "descriptor" and y["key"] == "short_description"]
        if nd.get("handle") != k["handle"]: niet.append((k["handle"], f"handle in Shopify is {nd.get('handle')}")); continue
        if nd.get("status") != "DRAFT": niet.append((k["handle"], f"status {nd.get('status')}")); continue
        nd["metafield"] = {"value": x[0]["value"]} if x else None; nd["metafields"] = {"nodes": [y for y in ms if y["namespace"] == "inhuys"]}
        nodes[k["gid"]] = nd
    tmp = os.path.join(RD, f"batch-{n}-nodes.json"); json.dump(nodes, open(tmp, "w", encoding="utf-8"), ensure_ascii=False)
    ver = os.path.join(ROOT, "data", "orderchamp", "verificatie", f"verschillen-ronde-batch-{n}.txt"); py("tools/verifieer_overzetting.py", tmp, ver)
    gelijk = {l.split(":")[0] for l in open(ver, encoding="utf-8") if l.rstrip().endswith("gelijk")}
    for k in K:
        if k["gid"] not in nodes: continue
        p = P[k["gid"]]; nd = nodes[k["gid"]]
        voorraad = sum((v.get("inventoryQuantity") or 0) for v in (nd.get("variants") or p["variants"])["nodes"])
        gedeeld = sorted({P[o]["handle"] for v in p["variants"]["nodes"] for o in sku_live.get(str(v.get("sku")), set()) if o != k["gid"]})
        if k["handle"] not in gelijk: niet.append((k["handle"], "tekst niet gelijk (zie verschillenbestand)"))
        elif gedeeld: niet.append((k["handle"], "SKU ook bij live product " + ", ".join(gedeeld)))
        elif voorraad <= 0: niet.append((k["handle"], "geen voorraad: blijft concept met tekst"))
        else: uit.append(dict(k, voorraad=voorraad))
    json.dump({"live": uit, "niet": niet}, open(os.path.join(RD, f"batch-{n}-live.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"batch {n}: {len(nodes)} van {len(K)} uitgelezen, {len(gelijk)} gelijk; {len(uit)} kandidaten voor live; {len(niet)} niet")
    for h, r in niet[:25]: print("  NIET", h, "|", r)

def naar_live(n):
    L = json.load(open(os.path.join(RD, f"batch-{n}-live.json"), encoding="utf-8"))["live"]; d = ids_lees()
    d["naar_live"] = [k["gid"] for k in L]; ids_schrijf(d)
    lijst = os.path.join(RD, f"batch-{n}-live.txt")
    open(lijst, "w", encoding="utf-8").write("".join(f"{k['handle']} {k['gid']}\n" for k in L))
    print(f"batch {n}: {len(L)} gids onder naar_live; lijst voor de uitvoerder (templates/opdracht-golive-producten.md): {os.path.relpath(lijst, ROOT)}")

def afronden(n):
    d = ids_lees(); L = json.load(open(os.path.join(RD, f"batch-{n}-live.json"), encoding="utf-8")); K = json.load(open(os.path.join(RD, f"batch-{n}-klaar.json"), encoding="utf-8"))["klaar"]
    live_ok, mis = [], []
    for k in L["live"]:
        r = subprocess.run(["curl", "-s", "--max-time", "20", f"https://www.in-huys.nl/products/{k['handle']}.js"], capture_output=True, text=True)
        try: j = json.loads(r.stdout)
        except Exception: mis.append((k["handle"], "niet bereikbaar op de winkel")); time.sleep(0.5); continue
        fi = [((v.get("featured_image") or {}).get("src") or "").split("?")[0] for v in j["variants"]]
        if len(j["variants"]) > 1 and (not all(fi) or len(set(fi)) < len(fi)): mis.append((k["handle"], "live, maar niet elke variant heeft een eigen foto"))
        live_ok.append(k); time.sleep(0.5)
    gids_b = {p["gid"] for m in batch(n) for p in m["producten"]}
    d["live_actief"] = sorted(set(d.get("live_actief", [])) | {k["gid"] for k in live_ok}); d["naar_live"] = []
    d["media_varianten"] = [g for g in d.get("media_varianten", []) if g not in gids_b]
    d["ronde_concepten"] = [g for g in d.get("ronde_concepten", []) if g not in gids_b or g not in set(d["producten"].values())]
    ids_schrijf(d)
    live_h = {k["handle"] for k in live_ok}
    for k in K:
        py("tools/status.py", "set", k["handle"], "controle=GOED", "concept=" + ("ACTIVE" if k["handle"] in live_h else "DRAFT"),
           "opmerking=Orderchamp-concept gezet; " + ("live (regel 2g)" if k["handle"] in live_h else "tekst staat erop, niet live"))
    json.dump({"live": [k["handle"] for k in live_ok], "let_op": mis, "niet": L["niet"]}, open(os.path.join(RD, f"batch-{n}-uitkomst.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    d = ids_lees()
    print(f"batch {n}: {len(live_ok)} live en bereikbaar; let op {mis}; live_actief {len(d['live_actief'])}; naar_live {d['naar_live']}; media_varianten {len(d['media_varianten'])}; ronde_concepten {len(d['ronde_concepten'])}")

if __name__ == "__main__":
    a = sys.argv[1:]
    {"concepten": lambda: concepten(a[1:]), "voorbereiden": lambda: voorbereiden(a[1], a[2]), "registreer": lambda: registreer(a[1], a[2]),
     "verifieer": lambda: verifieer(a[1], a[2], a[3:]), "naar-live": lambda: naar_live(a[1]), "afronden": lambda: afronden(a[1])}[a[0]]()
