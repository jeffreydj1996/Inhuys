#!/usr/bin/env python3
"""Orderchamp-ronde (regel 2g): vergelijkt een verse uitlezing van alle producten met data/ids.json en onze variabelenbestanden
en zegt wat er te doen is. Wijzigt niets in Shopify. Schrijft alleen een rapport en, met --bijwerken, de lijst live_actief (regel 2f).

Invoer: {gid: productknoop} met id handle title status vendor productType totalInventory variants{nodes{title sku price inventoryQuantity}}
(uit het logboek van de lezer: python3 -I tools/orderchamp_ronde.py --uit-logboek <lezer.output> <uit.json> [tool-results/*.txt ...];
slaat de harness grote resultaten los op, geef die bestanden dan mee; controleer het aantal tegen het rapport van de lezer).
Gebruik: python3 -I tools/orderchamp_ronde.py <uitlezing.json> <JJJJ-MM-DD> [--bijwerken]
Uitvoer: analyse/orderchamp-ronde-<datum>.md en data/orderchamp/ronde-<datum>.json met de lijsten
  nieuw            concept van een Orderchamp-merk zonder onze inhoud en zonder SKU die al bij een product met onze inhoud of een live product hoort
  nieuw_dubbel     als nieuw, maar met zo'n gedeelde SKU (geen pagina maken; meestal een losse kleur van een samengevoegd product)
  gewijzigd        product met onze inhoud waarvan de varianten (SKU, prijs) afwijken van data/out/productSet-<handle>.json
  verwijderd       gid uit ids.json (producten, live_tekst, live_actief) dat niet meer in de uitlezing staat
  kandidaat_live   concept met onze inhoud, Orderchamp-koppeling, voorraad > 0, varianten gelijk aan ons bestand, geen SKU gedeeld met een live product
                   (vóór het live zetten nog: verifieer_overzetting.py gelijk en check_tekst.py zonder fout)
  wacht_op_voorraad concept met onze inhoud dat alleen op voorraad wacht
  oud_concept_dubbel concept met onze inhoud dat een SKU deelt met een live product (geen kandidaat; alleen melden, de eigenaar kiest welke blijft)
  live_uitverkocht actief product zonder voorraad (ter info)
  type_buiten_twaalf actief product met een producttype buiten de twaalf (site compleet, spoor A; alleen verslag): zo valt het in geen enkele collectie
Veiligheid: ontbreekt meer dan 10% van de bekende gids in de uitlezing, dan stopt het script (uitlezing onvolledig) en schrijft het niets."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DROPSHIP = ("Pole To Pole", "Jupiduu - Designed for Kids")
TWAALF_TYPEN = ("Banken", "Stoelen", "Fauteuils", "Barkrukken", "Tafels", "Vazen", "Windlichten", "Verlichting", "Kunstplanten", "Decoratie", "Kinderkamer", "Advies")   # elke collectie heeft regel TYPE EQUALS <type>
BEHEER = "https://admin.shopify.com/store/in-huys/products/"

def uit_logboek(pad, uit, extras=()):
    P = {}
    def vind(o):
        if isinstance(o, dict):
            if str(o.get("id", "")).startswith("gid://shopify/Product/") and "variants" in o and "status" in o: P[o["id"]] = o
            for v in o.values(): vind(v)
        elif isinstance(o, list):
            for x in o: vind(x)
    for line in open(pad, encoding="utf-8", errors="ignore"):
        try: d = json.loads(line)
        except Exception: continue
        c = (d.get("message") or {}).get("content")
        for x in c if isinstance(c, list) else []:
            if not isinstance(x, dict) or x.get("type") != "tool_result": continue
            cc = x.get("content")
            for t in ([cc] if isinstance(cc, str) else [y.get("text", "") for y in cc if isinstance(y, dict)]):
                m = re.search(r"\{.*\}", t, re.S)
                if not m: continue
                try: vind(json.loads(m.group(0)))
                except Exception: continue
    for extra in extras:                                                         # grote resultaten die de harness als los bestand heeft opgeslagen
        t = open(extra, encoding="utf-8", errors="ignore").read()
        try: o = json.loads(t)
        except Exception:
            m = re.search(r"\{.*\}", t, re.S); o = None
            if m:
                try: o = json.loads(m.group(0))
                except Exception: o = None
        def diep(o):
            if isinstance(o, str) and "gid://shopify/Product/" in o:
                try: diep(json.loads(o))
                except Exception: pass
            elif isinstance(o, dict):
                vind(o)
                for v in o.values():
                    if isinstance(v, (str, list)): diep(v)
            elif isinstance(o, list):
                for x in o: diep(x)
        if o is not None: diep(o)
    json.dump(P, open(uit, "w", encoding="utf-8"), ensure_ascii=False)
    st = {}
    for n in P.values(): st[n["status"]] = st.get(n["status"], 0) + 1
    print(f"{len(P)} producten -> {uit}; " + ", ".join(f"{k} {v}" for k, v in sorted(st.items())))

def main():
    if sys.argv[1] == "--uit-logboek": return uit_logboek(sys.argv[2], sys.argv[3], sys.argv[4:])
    pad, datum, bijwerken = sys.argv[1], sys.argv[2], "--bijwerken" in sys.argv
    P = json.load(open(pad, encoding="utf-8"))
    ids_pad = os.path.join(ROOT, "data", "ids.json")
    ids = json.load(open(ids_pad, encoding="utf-8"))
    prod, live_tekst, oc = ids.get("producten", {}), ids.get("live_tekst", {}), ids.get("orderchamp_handles", {})
    onze = {g: h for h, g in {**prod, **live_tekst}.items()}                     # gid -> onze handle
    bekend = set(onze) | set(ids.get("live_actief", []))
    weg = sorted(g for g in bekend if g not in P)
    if len(weg) > max(3, len(bekend) // 10):
        raise SystemExit(f"GESTOPT: {len(weg)} van {len(bekend)} bekende producten ontbreken in de uitlezing; de uitlezing is waarschijnlijk onvolledig. Niets geschreven.")
    var = lambda n: n["variants"]["nodes"]
    voorraad = lambda n: n.get("totalInventory") or 0
    skus = lambda n: {str(v["sku"]) for v in var(n) if v.get("sku")}
    actief = {g for g, n in P.items() if n["status"] == "ACTIVE"}
    sku_live, sku_onze = {}, {}
    for g, n in P.items():
        for s in skus(n):
            if g in actief: sku_live.setdefault(s, set()).add(g)
            if g in onze: sku_onze.setdefault(s, set()).add(g)
    def ons_bestand(g):
        p = os.path.join(ROOT, "data", "out", f"productSet-{onze[g]}.json")
        if not os.path.exists(p): return None
        return sorted((str(a.get("sku")), f'{float(a["price"]):.2f}') for a in json.load(open(p, encoding="utf-8"))["variants"])
    winkel = lambda n: sorted((str(v.get("sku")), f'{float(v["price"]):.2f}') for v in var(n))
    rij = lambda g, extra="": {"gid": g, "handle": P[g]["handle"], "titel": P[g]["title"], "status": P[g]["status"], "merk": P[g]["vendor"],
                               "voorraad": voorraad(P[g]), "varianten": [(v["title"], v.get("sku"), v.get("price"), v.get("inventoryQuantity")) for v in var(P[g])], "reden": extra}
    gp = os.path.join(ROOT, "data", "orderchamp", "ronde-geen-pagina.json")
    GEEN = json.load(open(gp, encoding="utf-8")) if os.path.exists(gp) else {}
    L = {k: [] for k in ("geen_pagina", "nieuw", "nieuw_dubbel", "gewijzigd", "verwijderd", "kandidaat_live", "kandidaat_onderling_dubbel", "wacht_op_voorraad", "oud_concept_dubbel", "live_uitverkocht", "type_buiten_twaalf")}
    for g, n in sorted(P.items(), key=lambda kv: kv[1]["handle"]):
        if g not in onze:
            if n["vendor"] not in DROPSHIP: continue
            gedeeld = sorted({P[o]["handle"] for s in skus(n) for o in (sku_onze.get(s, set()) | sku_live.get(s, set())) if o != g})
            if gedeeld: L["nieuw_dubbel"].append(rij(g, "SKU ook bij " + ", ".join(gedeeld)))
            elif n["status"] == "DRAFT":
                # eerder besloten: geen eigen pagina zolang er geen voorraad is (nieuwe kleur of maat van een model dat al een pagina heeft)
                if g in GEEN and voorraad(n) <= 0: L["geen_pagina"].append(rij(g, GEEN[g].get("reden", "")[:80]))
                else: L["nieuw"].append(rij(g, "met voorraad" if voorraad(n) > 0 else "zonder voorraad"))
            continue
        h = onze[g]; md = ons_bestand(g)
        if md is not None and md != winkel(n): L["gewijzigd"].append(rij(g, f"ons bestand {md}"))
        if n["status"] == "ACTIVE":
            if voorraad(n) <= 0: L["live_uitverkocht"].append(rij(g))
            continue
        if n["status"] != "DRAFT" or n["vendor"] not in DROPSHIP or h not in oc or h.endswith("-eigen") or md is None: continue
        dubbel_live = sorted({P[o]["handle"] for s in skus(n) for o in sku_live.get(s, set()) if o != g})
        if dubbel_live:                                                             # een live product draagt deze SKU al: geen kandidaat, wel melden
            L["oud_concept_dubbel"].append(rij(g, "SKU ook bij live " + ", ".join(dubbel_live))); continue
        if md != winkel(n): continue                                                # eerst de tekst bijwerken (staat onder gewijzigd)
        (L["kandidaat_live"] if voorraad(n) > 0 else L["wacht_op_voorraad"]).append(rij(g))
    # kandidaten die onderling een SKU delen zijn dubbelen van elkaar: geen van beide gaat live, de eigenaar kiest
    kand_sku = {}
    for x in L["kandidaat_live"]:
        for s in skus(P[x["gid"]]): kand_sku.setdefault(s, []).append(x["handle"])
    onderling = {h for hs in kand_sku.values() if len(hs) > 1 for h in hs}
    L["kandidaat_onderling_dubbel"] = [dict(x, reden="deelt een SKU met een andere kandidaat") for x in L["kandidaat_live"] if x["handle"] in onderling]
    L["kandidaat_live"] = [x for x in L["kandidaat_live"] if x["handle"] not in onderling]
    # dekkingscontrole (alleen verslag): elk actief product heeft een type uit de twaalf, anders valt het uit elke collectie
    if all("productType" in n for n in P.values()):
        for g in sorted(actief, key=lambda x: P[x]["handle"]):
            t = P[g].get("productType") or ""
            if t not in TWAALF_TYPEN: L["type_buiten_twaalf"].append(rij(g, f"type '{t}'" if t else "type leeg"))
    else: print("LET OP: de uitlezing bevat geen productType; de dekkingscontrole (type_buiten_twaalf) is overgeslagen")
    for g in weg: L["verwijderd"].append({"gid": g, "handle": onze.get(g, ""), "was_live": g in set(ids.get("live_actief", []))})
    L["actief"] = sorted(actief)
    oc_dir = os.path.join(ROOT, "data", "orderchamp")
    json.dump(L, open(os.path.join(oc_dir, f"ronde-{datum}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    kop = {"nieuw": "Nieuw: productpagina maken", "nieuw_dubbel": "Nieuw, maar dubbel (geen pagina)", "gewijzigd": "Gewijzigd: tekst en foto's bijwerken",
           "verwijderd": "Verwijderd in Shopify: opruimen", "kandidaat_live": "Kandidaat voor live (na tekstverificatie)", "kandidaat_onderling_dubbel": "Kandidaten die onderling een SKU delen (eigenaar kiest)", "wacht_op_voorraad": "Tekst klaar, wacht op voorraad",
           "oud_concept_dubbel": "Concept met tekst, zelfde artikelnummer als een live product (eigenaar kiest)",
           "live_uitverkocht": "Live en uitverkocht (ter info)", "geen_pagina": "Geen eigen pagina zolang er geen voorraad is (data/orderchamp/ronde-geen-pagina.json)",
           "type_buiten_twaalf": "Actief, producttype buiten de twaalf (valt in geen collectie; type zetten)"}
    R = [f"# Orderchamp-ronde · {datum}", "", f"Uitlezing: `{os.path.relpath(pad, ROOT)}` ({len(P)} producten, {len(actief)} actief). Regel 2g in CLAUDE.md.", ""]
    R += ["| Lijst | Aantal |", "|---|---|"] + [f"| {kop[k]} | {len(L[k])} |" for k in kop] + [""]
    for k in kop:
        if not L[k]: continue
        R += [f"## {kop[k]}", ""]
        if k == "verwijderd":
            R += ["| Onze handle | Was live | Gid |", "|---|---|---|"] + [f"| `{x['handle']}` | {'ja' if x['was_live'] else 'nee'} | {x['gid']} |" for x in L[k]]
        else:
            R += ["| Handle | Status | Voorraad | Varianten | Opmerking | Beheer |", "|---|---|---|---|---|---|"]
            R += [f"| `{x['handle']}` | {x['status']} | {x['voorraad']} | {len(x['varianten'])} | {x['reden']} | {BEHEER}{x['gid'].split('/')[-1]} |" for x in L[k]]
        R.append("")
    open(os.path.join(ROOT, "analyse", f"orderchamp-ronde-{datum}.md"), "w", encoding="utf-8").write("\n".join(R) + "\n")
    if bijwerken:
        voor = set(ids.get("live_actief", [])); ids["live_actief"] = sorted(actief)
        open(ids_pad, "w", encoding="utf-8").write(json.dumps(ids, ensure_ascii=False, indent=2) + "\n")
        print(f"live_actief bijgewerkt: {len(voor)} -> {len(actief)} (erbij {len(actief - voor)}, eraf {len(voor - actief)})")
    print(f"{len(P)} producten, {len(actief)} actief; " + ", ".join(f"{k} {len(L[k])}" for k in kop))

if __name__ == "__main__": main()
