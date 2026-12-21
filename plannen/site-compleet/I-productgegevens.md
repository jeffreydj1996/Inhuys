# Spoor I · tweede zoekronde specificaties · 3 december 2026

Opdracht: `templates/opdracht-zoekronde-specificaties.md`. Lijst en batches: `data/tmp/spoor-i/batches.json` (92 teksten, 10 batches). Uitkomst per batch: `data/tmp/spoor-i/batch-<n>-uitkomst.json`; momentopnames: `data/snapshots/spoor-i-batch-<n>-*.json`.

## Uitkomst (volgens de verslagen van de agents)

| Batch | Inhoud | Open | Gevonden | Geplaatst op |
|---|---|---|---|---|
| 1 | Banken Amsterdam en Londen | 17 | 17 | 10 live producten |
| 2 | Banken New York, zeegras, kinderkamer | 28 | 5 | 3 live producten |
| 3 | Kinderkamer (Jupiduu), twee stoelen | 22 | 0 | niets |
| 4 | Eetkamerstoelen en tafels | 11 | 3 | 3 live producten |
| 5 | Salontafel, banken Cairo, Londen, New York, stoel Boog | 25 | 13 | 4 concepten |
| 6 | Eetkamerstoelen Breeze, Olifant, Osaka | 17 | 5 | 1 concept |
| 7 | Kunstplanten, lampen, schelpen | 17 | 4 | 1 live product |
| 8 | Beelden van messing en mozaïek | 18 | 0 | niets |
| 9 | Manden, lampenkap, krab | 32 | 0 | niets |
| 10 | Wanddecoratie Juju Rasta (Flitsadvies overgeslagen) | 5 | 2 | 1 concept |
| Totaal | | 192 | 49 | 17 live, 6 concept |

Wat niet gevonden is staat in het feitenbestand als "niet opgegeven door de fabrikant (gezocht 3 december 2026: ...)" en wordt niet opnieuw gezocht. De vaakste oorzaak: de leverancier voert de artikelcode niet op zijn site (kleine decoratie, beelden, kinderkamer), of bronnen spreken elkaar tegen.

## Nazorg

Voor de schrijver of de hoofdsessie:
- `eetkamerstoel-breeze-set-van-2` (concept): de tekst noemt een onderstel "gespoten in een tint die bij de bekleding past"; de dealer noemt het onderstel zwart bij alle kleuren. De geplaatste zitdiepte (62 cm) is gelijk aan de totale diepte en het gewicht (10 kg) is zonder "per stoel" of "per set": nalopen voordat het product live gaat.
- `eetkamerstoel-boog-set-van-2` (concept): de tabel noemt herkomst "Pole To Pole, Nederland", de fabrikant China; het onderhoud in de tabel wijkt af van de fabrikant.

Voor de eigenaar (in `plannen/stappen-eigenaar.md`):
- Set-inhoud bij Oak, Panda, Ritz, Ritz met armleuningen, Osaka en Sake: doos van 2 tegenover één prijs per variant.
- `eetkamerstoel-wing-set-van-2`: gewicht 6,6 kg (fabrikant) tegenover 17 kg (dealer). `eetkamerstoel-fjord`: zitdiepte 47 cm (fabrikant) tegenover 60 cm (dealer).
- `lantaarn-peninsula`: herkomst Indonesië (fabrikant) tegenover Myanmar (Orderchamp).
- `schelpenketting-h1`: gewicht 0,50 kg in onze tabel, 1 kg bij de fabrikant, 1,2 kg bij Orderchamp; het concept voegt twee kettingen samen als maat M en L.
- `krab-l`: het artikelnummer in onze variantentabel (871974353389) hoort bij de kleinere krab H20; Orderchamp geeft 871974353388.
- Banken Amsterdam met ottoman: zitdiepte 66 cm (Orderchamp) tegenover 65 cm (leverancier).

## Oogronde 4 december

Voorbereid, niet geplaatst: alleen md-bestanden en variabelenbestanden, geen schrijfactie in Shopify. Punten 34, 36, 38, 40, 41 en 42 uit `H-oogronde.md`. 110 md-bestanden gewijzigd; `check_tekst.py` op alle 110: 0 fouten; `md_naar_vars.py` op alle 110 gedraaid. De tabellen, het vervangscript en het logboek staan in `data/tmp/oog/` (`tekst.tsv`, `spec.tsv`, `herkomst.csv`, `opmerking.tsv`, `vervang.py`, `vervang-log-run1.tsv`).

Plaatsen (voor de hoofdsessie, regel 2a): `data/tmp/oog/plaatsen.csv`, 110 regels, 89 ACTIVE en 21 DRAFT. Per product staat er een smal variabelenbestand `data/out/oog/<handle>.json` in de vorm van `data/out/filters/` (`{"p": {"id", alleen de gewijzigde velden}}`): bij 89 producten alleen metavelden, bij 21 ook `descriptionHtml` of `seo` (20 daarvan ACTIVE). Het volledige bestand van `md_naar_vars.py` (`data/out/productSet-<handle>.json`) staat erbij, maar draagt `status: DRAFT`, varianten en beelden en is op een live product niet bruikbaar. De 89 actieve gids moeten voor de plaatsing onder `live_tekst`. Steekproef op 7 actieve producten (New York middendeel, Tierra Gloed, Dubrovnik, walvis, hooibundel, ballenbak, Kawdera): herkomst, afwerking, afmetingen, materiaal en SEO-omschrijving in Shopify waren gelijk aan de oude waarde in het md-bestand.

Taak 1, kleurnamen gelijk aan de knoppen (punt 34), 24 bestanden:
- New York (4): middendeel, linkerarm en rechter lounge van "kokos" naar "coco" en van "sand bouclé" naar "zand bouclé" in meta-tekst, zin onder de titel, beschrijving, advies en vragen; in de specificaties "Coco" en "Zand bouclé"; `bank-new-york` alleen afwerking "Beige of Coco". De variantentabel houdt de Orderchamp-namen (Kokos, Sand Bouclé) en de tags blijven (`kokos`, `sand boucle` zijn zoekwoorden).
- Overige sleutels uit `kleurnamen.json` (20): bistrotafels (6) en `eettafel-danish` Marble en Travertine naar Marmer en Travertijn; `hooibundel-small` Natural, Black, Copper naar naturel, zwart, koper; `decoratieve-veer-hay-plume` zonder Engelse naam tussen haakjes; `draaistoel-atlas` Maze beige en Maze bruin; `ballenbak`, `hoes-jumpspot-binnen`, `jumpspot-binnen`, `schommel-play-chill` en `houten-glijbaan-binnen` roos naar roze; `wandhaak-messing` Pineapple naar Ananas; `bank-amsterdam-middendeel` en `-ottoman` "wit met symbolen" in de opsommingen; `bank-zeegras-klein` en `eettafel-japandi-laag` Natural naar naturel in de afwerking.
- Afwijking van "kleine letter in lopende tekst": Marmer, Travertijn en Ananas houden hun hoofdletter, omdat het de naam van de uitvoering is; "marmer past in een keuken" zou een materiaal beloven dat het keramische blad niet is.
- Niet gewijzigd (lijst): "een stof met witte symbolen" in de lopende tekst van de twee Amsterdam-delen (beschrijving van de stof, geen kleurnaam); `hanglamp-bamboe-natural` ("Natural Bamboo") en `octo-ketting-black-tiger`, `octo-ketting-zwart-wit-s` ("Black Tiger"): modelnaam, geen kleur.

Taak 2, voorbehoud uit de lopende tekst (punt 36), 5 bestanden: `beeld-walvis-messing` en `beeld-messing-zeeschildpad` (bijzin over welk onderdeel van welk materiaal is geschrapt), `schaal-sharu` en `schaal-sheru` ("Over de vaatwasser geeft de leverancier geen informatie" geschrapt, het advies blijft), `vaas-sagres` ("De maker vermeldt niet of de vaas waterdicht is" geschrapt; het antwoord op de vraag over verse bloemen is nu alleen het advies voor droge takken). Het voorbehoud stond in alle vijf al onder "Opmerking".
- Niet gewijzigd (lijst): bronvermelding bij veiligheid of belasting ("volgens de fabrikant", "volgens Pole To Pole") in `bank-amsterdam`, `bank-amsterdam-2-5-zits-ottoman`, `bank-londen-6-zits-ottoman`, `eetkamerstoel-avena-mink-set-van-2`, `eetkamerstoel-scandi-umber-set-van-2`, `fauteuil-plancha`, `glijbaan-white-dolphin`, `hoes-jumpspot-binnen`, `hoes-jumpspot-buiten`, `krab-messing`, `slide-surf-way`, `wanddecoratie-hooi-j29`; "in de opgave van Orderchamp" in het antwoord van `kandelaar-garis` (vraagt een herschreven antwoord); "materiaalopgave" in `kussen-sunset` en `beeld-mosaic-panda`.

Taak 3, bronnotities uit specificatiewaarden (punt 38), 28 bestanden en 37 waarden (`spec.tsv`): "(opgave fabrikant)", "(opgave dealer, te verifiëren)", "(fabrikant)", "(volgens Orderchamp)", "(Orderchamp: keramiek, steen)" en dergelijke geschrapt; de bron stond al onder "Opmerking", behalve bij `eetkamerstoel-boog-set-van-2` (gewicht) en `eettafel-japandi-laag` (kleur), die één regel kregen. Een voorbehoud zonder bron blijft in de tabel ("per stuk of per set niet vermeld").
- Niet gewijzigd (lijst): `beeld-mosaic-body` "massief goud (opgave Orderchamp)": zonder de notitie belooft de tabel massief goud; garantie "5 jaar (fabrikant)" op 14 Jupiduu-producten (juridisch gegeven); de voorbehouden zonder bron in `ballenbak`, `beeld-dodo-messing-m`, `bureau-urban-chique`, `lamp-lume-ridge`, `schelpenketting-h109`, walvis en zeeschildpad; "niet van toepassing" bij zithoogte en zitdiepte van `eettafel-scandi-microcement`, `salontafel-scandi-microcement` en `vaas-anyar`.

Taak 4, `tafellamp-tierra-gloed` (punt 40), 1 bestand: afmetingen nu "S 43 × 25 × 25 cm; L 55 × 30 × 30 cm; XL 123 × 30 × 30 cm (h × b × d)". De gewichten kloppen met de bron: de Orderchamp-importtekst geeft 3500 g, 2500 g en 4500 g en de fabrikant hetzelfde in kg (`data/feiten/tierra-gloed.md`); niets gewijzigd, de regel staat al onder "Opmerking".
- Lijst: tien andere producten met een andere maatvolgorde dan (h × b × d): `beeld-brass-hammer-shark-xxl`, `beeld-wild-zwijn-messing`, `decoratie-opiumpijp-messing`, `kom-shanghai-l-rotan`, `kussen-luuma`, `kussen-sunset`, `plaid-dune-linnen`, `plaid-thin-linnen`, `vloerbeschermer-stoelpoot-zwart`, `wanddecoratie-juju-rasta`.

Taak 5, herkomst in één vorm (punt 42), 83 bestanden volgens `data/tmp/oog/herkomst.csv` (16 oude vormen in `herkomst-vormen.tsv`): 44 keer "China", 24 keer "Indonesië, handgemaakt", 6 keer "India, handgemaakt", 3 keer "India", 2 keer "Indonesië", 2 keer "Myanmar, handgemaakt", 1 keer "China, handgemaakt" (`salontafel-bamboe`, de importtekst noemt handgemaakt door ambachtslieden). Ongewijzigd: 75 keer alleen "Pole To Pole", 37 "Indonesië", 20 "China", 11 `[AANVULLEN]`, 10 Jupiduu, MOOISA (2), Kluster en InHuys.
- Twijfelgevallen, niet gewijzigd: `eetkamerstoel-boog-set-van-2` en `eetkamerstoel-breeze-set-van-2` "Pole To Pole, Nederland" en `fauteuil-cairo` "Pole To Pole, Rotterdam" (vestigingsplaats van het merk, geen productieland); `schelpenketting-h1` "Indonesië (maat M)"; `schelpenketting-j62` "Indonesië (ontwerp)"; `schelpenketting-h109` "Handgemaakt; ontwerp geïnspireerd op Indonesië (productieland niet vermeld)".

Taak 6, producttitels per reeks (punt 41), alleen een voorstel: `data/tmp/oog/titels-voorstel.csv`, 24 titels. 18 met een eigen pagina: Amsterdam 1, Londen 5, New York 4, Bistrotafel 2, Cloud 2, Mera 1, Ritz 1, Japandi keukenbarkruk 1, Urban Chique 1; de huidige titel van deze 18 is in Shopify nagelezen en gelijk aan het md-bestand. 6 actieve producten zonder eigen pagina met de Orderchamp-titel (Cloud Safiya 2, Breeze 3, Luna Chair Mink 1; gid alleen onder `live_actief`). De banken krijgen "Bank <Reeks> · <uitvoering>"; bij stoelen, krukken en Urban Chique blijft de woordvolgorde van de reeks ("<Reeks> <soort> · <uitvoering>"), omdat "<Soort> <Reeks>" daar alle stoeltitels zou raken. De overige titels komen uit de md-bestanden (169 actieve producten met pagina, `data/tmp/oog/titels-actief-md.csv`).
- Buiten het voorstel, wel gezien: los van de reeksen begint een twintigtal titels met de soort ("Vaas Jelly", "Draaistoel Atlas", "Eettafel Dubrovnik", "Kandelaar Lumiére", "Kunstplant uiengras", "Schelpenketting J78") terwijl de rest met het model begint; de delen heten per reeks anders (linksarmbank, linkerarmdeel, linkerarm).

Voor de eigenaar:
- `tafellamp-tierra-gloed`: de L (2,5 kg) is volgens Orderchamp en fabrikant lichter dan de S (3,5 kg); niet verklaard.
- `beeld-mosaic-body`: Orderchamp noemt "massief goud", de fabrikant glas en kunststof.
- Garantie "5 jaar (fabrikant)" op 14 Jupiduu-producten: blijft de bron in de waarde staan, of wordt het "5 jaar"?
- `zwembad`: de tabel noemt nu 8,0 kg voor alle maten; de fabrikant noemt 10,0 kg voor 250 cm.
- Zes actieve producten zonder eigen pagina staan live met de Orderchamp-titel (Cloud Safiya terracotta en naturel, Breeze beige, latte en pistache, Luna Chair Mink).

### Banktitels in één vorm (21 december, regel 2a, alleen titel)

Tien titels van Amsterdam, Londen en New York staan nu in de vorm "Bank <Reeks> · <uitvoering>" (bijvoorbeeld "Bank Londen · middendeel" in plaats van "Londen · middendeel"). Vooraf en achteraf uitgelezen: handle, status en SEO-titel ongewijzigd. De titels van stoelen en tafels zijn niet gewijzigd (besluit hoofdsessie: die staan niet zichtbaar ongelijk naast elkaar).
