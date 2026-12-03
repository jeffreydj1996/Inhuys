#!/usr/bin/env python3 -I
"""Leidt per product kleurfamilies en materiaalgroepen af voor de filters (spoor B, site compleet).

Alleen lezen en afleiden; er staan geen teksten in. Bronnen:
  data/orderchamp/media-2026-12-01.json  (producten, opties, varianten, titel)
  content/producten/<handle>.md          (metavelden materiaal_frame, materiaal_bekleding, afwerking, tags)
  data/raw/products-*.json               (terugval: tags en beschrijving als er geen productbestand is)
  data/orderchamp/kleurnamen.json        (vertaling variantkleuren)
  data/filters/kleurfamilies.json, data/filters/materiaalgroepen.json (tabellen)
  data/filters/handmatig.json            (optioneel: met het oog bepaalde waarden, wint van het script)
Schrijft data/filters/filterwaarden.json en data/filters/onzeker.json.
Gebruik: python3 -I tools/filterwaarden.py [--media pad]
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
MEDIA = 'data/orderchamp/media-2026-12-01.json'
if '--media' in sys.argv:
    MEDIA = sys.argv[sys.argv.index('--media') + 1]
TYPE_STANDAARD = {'Banken': ['Stof'], 'Fauteuils': ['Stof'], 'Stoelen': ['Stof', 'Metaal'], 'Barstoel': ['Stof', 'Metaal'], 'Keukenbarstoel': ['Stof', 'Metaal']}
KLEUROPTIES = {'kleur', 'color', 'materiaal/farbe', 'uitvoering'}


def laad(pad, standaard=None):
    return json.load(open(pad)) if os.path.exists(pad) else standaard


def spec(handle):
    pad = f'content/producten/{handle}.md'
    if not os.path.exists(pad):
        return None
    t = open(pad, encoding='utf-8').read()
    d = {}
    for k in ('materiaal_frame', 'materiaal_bekleding', 'afwerking'):
        r = re.search(r'^\| ' + k + r' \| (.*?) \|\s*$', t, re.M)
        v = r.group(1) if r else ''
        d[k] = '' if '[AANVULLEN]' in v and len(v) < 14 else v
    r = re.search(r'^Tags: (.*)$', t, re.M)
    d['tags'] = r.group(1) if r else ''
    return d


def woorden_zoeken(tekst, tabel):
    """Langste trefwoord eerst; treffer uit de tekst halen. Geeft [(familie, trefwoord)]."""
    tekst = ' ' + tekst.lower() + ' '
    gevonden = []
    for w in sorted(tabel, key=len, reverse=True):
        pat = r'(?<![\wé])' + re.escape(w) + r'(?![\wé])'
        if re.search(pat, tekst):
            gevonden.append((tabel[w], w))
            tekst = re.sub(pat, ' ', tekst)
    return gevonden


def main():
    media = laad(MEDIA)
    kn = laad('data/orderchamp/kleurnamen.json', {})
    kt = laad('data/filters/kleurfamilies.json')
    mt = laad('data/filters/materiaalgroepen.json')
    hand = laad('data/filters/handmatig.json', {})
    raw = {}
    for f in sorted(glob.glob('data/raw/products-*.json')):
        for e in json.load(open(f))['data']['products']['edges']:
            raw[e['node']['id']] = e['node']
    waarden = kn.get('waarden', {})
    pats = {g: [re.compile(p) for p in ps] for g, ps in mt['patronen'].items()}
    uit, onzeker = {}, {}

    for gid, p in media.items():
        h = p['handle']
        s = spec(h)
        r = raw.get(gid)
        bron_k, bron_m = {}, {}
        # kleur
        varkleuren = []
        for o in p.get('options', []):
            if o['name'].lower() in KLEUROPTIES:
                for ov in o['optionValues']:
                    n = waarden.get(ov['name'], ov['name'])
                    if n != 'Default Title':
                        varkleuren.append(n)
        fam = {}
        for n in varkleuren:
            for f, w in woorden_zoeken(n, kt['woorden']):
                fam.setdefault(f, f'variant "{n}"')
        if not fam and s and s['afwerking']:
            for f, w in woorden_zoeken(s['afwerking'], kt['woorden']):
                fam.setdefault(f, f'afwerking "{w}"')
        if not fam:
            for f, w in woorden_zoeken(p['title'], kt['woorden']):
                fam.setdefault(f, f'titel "{w}"')
        if not fam:
            tags = (s['tags'] if s else ' '.join(r['tags']) if r else '').replace(',', ' ').replace('-', ' ')
            for f, w in woorden_zoeken(tags, kt['woorden']):
                fam.setdefault(f, f'tag "{w}"')
        # materiaal
        frame = s['materiaal_frame'] if s else ''
        bekl = s['materiaal_bekleding'] if s else ''
        tekst = ' '.join([frame, bekl]).lower()
        grp = {}

        def scan(txt, label, multiplex_ok=True):
            for g, ps in pats.items():
                for pt in ps:
                    m = pt.search(txt)
                    if m:
                        grp.setdefault(g, f'{label} "{m.group(0)}"')
                        break
        scan(tekst, 'materiaalveld')
        if re.search(r'multiplex', tekst) and 'Hout' not in grp and 'Metaal' not in grp:
            grp['Hout'] = 'materiaalveld "multiplex"'
        if re.search(r'kunstleer|imitatieleer', tekst):
            pass
        if re.search(r'bouclé|boucle', ' '.join([p['title']] + varkleuren).lower()) and ('Stof' in grp or not grp):
            grp.pop('Stof', None)
            grp['Bouclé'] = 'titel of variant "bouclé"'
        if 'Bouclé' in grp:
            grp.pop('Stof', None)
        if not grp:
            scan(p['title'].lower(), 'titel')
        if not grp:
            extra = ''
            if r:
                extra = ' '.join(r['tags']).replace('-', ' ') + ' ' + re.sub(r'<[^>]+>', ' ', r.get('descriptionHtml') or '')
            elif s:
                extra = s['tags']
            scan(extra.lower(), 'tag of beschrijving')
        if grp and all(v.startswith('tag of beschrijving') for v in grp.values()) and p.get('productType') in TYPE_STANDAARD:
            grp = {}  # beschrijving van de oude importtekst is te los voor stoelen en banken
        if p.get('productType') in ('Banken', 'Fauteuils') and ({'Stof', 'Bouclé'} & set(grp)):
            grp.pop('Hout', None)  # het houten frame onder de bekleding telt niet als materiaal om op te filteren
        if not grp:
            tl = p['title'].lower()
            if re.search(r'\bbank|zitsbank|hoekbank|ottoman|poef|zitter', tl):
                grp['Stof'] = 'titel (bank, standaard)'
            elif re.search(r'stoel|barkruk|fauteuil', tl):
                grp = {'Stof': 'titel (stoel, standaard)', 'Metaal': 'titel (stoel, standaard)'}
        if not grp and p.get('productType') in TYPE_STANDAARD:
            for g in TYPE_STANDAARD[p['productType']]:
                grp[g] = f"producttype {p['productType']} (standaard)"
        if 'Naturel hout' in fam and not (set(grp) & {'Hout', 'Rotan en riet', 'Bamboe'}):
            # 'naturel' bij stof of keramiek is een lichte kleur, geen hout
            fam = {('Beige en zand' if k == 'Naturel hout' else k): v for k, v in fam.items()}
        if len(fam) > 4:
            fam = {'Meerkleurig': 'meer dan vier families: ' + ', '.join(fam)}
        rec = {'handle': h, 'status': p['status'], 'titel': p['title'],
               'kleurfamilies': sorted(fam), 'materiaalgroepen': sorted(grp),
               'bron': {'kleur': fam, 'materiaal': grp}}
        hm = hand.get(h)
        if hm:
            if 'kleurfamilies' in hm:
                rec['kleurfamilies'] = hm['kleurfamilies']; rec['bron']['kleur'] = {f: 'oog: ' + hm.get('reden', '') for f in hm['kleurfamilies']}
            if 'materiaalgroepen' in hm:
                rec['materiaalgroepen'] = hm['materiaalgroepen']; rec['bron']['materiaal'] = {f: 'oog: ' + hm.get('reden', '') for f in hm['materiaalgroepen']}
        uit[gid] = rec
        probleem = []
        if not rec['kleurfamilies']:
            probleem.append('geen kleurfamilie')
        if not rec['materiaalgroepen']:
            probleem.append('geen materiaalgroep')
        zwak = [k for k, v in rec['bron']['kleur'].items() if v.startswith(('tag', 'titel'))] if not hm else []
        zwakm = [k for k, v in rec['bron']['materiaal'].items() if v.startswith(('tag', 'titel', 'producttype'))] if not hm else []
        if zwak:
            probleem.append('kleur alleen uit titel of tag')
        if zwakm:
            probleem.append('materiaal alleen uit titel, tag of beschrijving')
        if not hm and not s:
            probleem.append('geen productbestand')
        if probleem:
            onzeker[gid] = {'handle': h, 'status': p['status'], 'titel': p['title'], 'redenen': probleem,
                            'kleurfamilies': rec['kleurfamilies'], 'materiaalgroepen': rec['materiaalgroepen']}
    json.dump(uit, open('data/filters/filterwaarden.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(onzeker, open('data/filters/onzeker.json', 'w'), ensure_ascii=False, indent=1)
    act = [g for g, v in uit.items() if v['status'] == 'ACTIVE']
    both = sum(1 for g in act if uit[g]['kleurfamilies'] and uit[g]['materiaalgroepen'])
    print(f'{len(uit)} producten; actief {len(act)}, met beide {both}; onzeker {len(onzeker)}')


main()
