# Feiten · sycomore (Pole To Pole)
Datum: 2026-12-01

Ontwerpvaststelling: 1 Orderchamp-concept (`eettafel-sycomore-l`, SKU 871917285650), identiek aan het bestaande model `eettafel-sycomore` (zelfde handle, zelfde SKU). Geen tweede ontwerp, geen kleur- of maatvariant. Het enige product heeft één variant (Default Title).
Bestaand feitenbestand `data/feiten/eettafel-sycomore.md` (2026-11-04) blijft ongewijzigd; de feiten hieronder zijn daaruit overgenomen en met Orderchamp afgestemd.

## Bronproducten (eigen export / Orderchamp-uitlezing)
| bronhandle | titel | status | prijs | sku | voorraad | variant |
|---|---|---|---|---|---|---|
| `eettafel-sycomore-l` | Eettafel Sycomore L | DRAFT | € 599,90 | 871917285650 | 0 | Default Title |

## Feiten
| feit | waarde | bron | datum |
|---|---|---|---|
| titel / variant / prijs / voorraad | Eettafel Sycomore L; Default Title; 599,90; voorraad 0 | data/orderchamp/eettafel-sycomore-l.json | 2026-11-30 |
| afmetingen (h × b × d) | Orderchamp-importtekst: breedte 79 cm, hoogte 78 cm, lengte 79 cm. Dealer: 79 × 79 × 78 cm (LxBxH). Geen afwijking. Uitschuifmaat ("In- en uitklappen" volgens dealer): niet gevonden. Maat "L" in de titel: niet op een bron teruggevonden | data/orderchamp/eettafel-sycomore-l.json; https://www.gigameubel.nl/pole-to-pole-eettafel-sycomore-aluminium-bruin | 2026-11-30; 2026-11-04 |
| zithoogte | niet van toepassing (eettafel) | - | - |
| zitdiepte | niet van toepassing (eettafel) | - | - |
| gewicht | 18 kg (tafel); verpakking doos 1: 22 kg, 83 × 81 × 13 cm. Orderchamp: zwijgt | https://www.gigameubel.nl/pole-to-pole-eettafel-sycomore-aluminium-bruin | 2026-11-04 |
| materiaal frame | Aluminium (onderstel). Orderchamp: zwijgt | https://www.gigameubel.nl/pole-to-pole-eettafel-sycomore-aluminium-bruin | 2026-11-04 |
| materiaal bekleding | niet van toepassing (eettafel) | - | - |
| bladmateriaal | Aluminium (tafelblad) | https://www.gigameubel.nl/pole-to-pole-eettafel-sycomore-aluminium-bruin | 2026-11-04 |
| kleuren / afwerkingen | Bruin (blad en onderstel). Afwerking (lak, poeder, anodisatie): niet gevonden | https://www.gigameubel.nl/pole-to-pole-eettafel-sycomore-aluminium-bruin | 2026-11-04 |
| vorm | Organisch (dealer). Orderchamp-importtekst: "geïnspireerd op natuurlijke vormen" (zelfde richting, geen tegenspraak) | https://www.gigameubel.nl/pole-to-pole-eettafel-sycomore-aluminium-bruin; data/orderchamp/eettafel-sycomore-l.json | 2026-11-04; 2026-11-30 |
| aantal personen | 1-2 personen (dealer) | https://www.gigameubel.nl/pole-to-pole-eettafel-sycomore-aluminium-bruin | 2026-11-04 |
| set-inhoud | niet gevonden (1 tafel per SKU) | - | - |
| montage | Vereist montage: ja (dealer) | https://www.gigameubel.nl/pole-to-pole-eettafel-sycomore-aluminium-bruin | 2026-11-04 |
| onderhoud | niet gevonden | - | - |
| levertijd (leverancier) | niet gevonden (Orderchamp: "levertijd kan per item verschillen") | data/orderchamp/eettafel-sycomore-l.json | 2026-11-30 |
| garantie | niet gevonden | - | - |
| bijzonderheden | EAN 8719172856507 (Orderchamp-importtekst). Stijl modern (dealer). Orderchamp-retour: standaard voorwaarden, maatwerk uitgezonderd. Fabrikant: SKU niet op poletopole.nl | data/orderchamp/eettafel-sycomore-l.json; https://www.gigameubel.nl/pole-to-pole-eettafel-sycomore-aluminium-bruin | 2026-11-30; 2026-11-04 |

## Opmerkingen
- Tegenspraak Orderchamp tegen dealer: geen. Fabrikantbron ontbreekt; alle technische feiten komen uit één dealerpagina.
- Onbruikbare Orderchamp-waarden: geen (importtekst is generiek; alleen maten bruikbaar).

## Bronnen
- data/orderchamp/eettafel-sycomore-l.json · titel, variant, prijs, voorraad, importtekst met maten en EAN · gelezen 2026-12-01
- `python3 -I tools/bron_ophalen.py sku 871917285650 sycomore` · "niet op poletopole.nl" · 2026-12-01
- https://www.gigameubel.nl/pole-to-pole-eettafel-sycomore-aluminium-bruin · dealerpagina (maten, gewicht, aluminium, bruin, 1-2 personen, montage, verpakking) · geraadpleegd 2026-11-04 (via data/feiten/eettafel-sycomore.md; niet opnieuw opgehaald)

## Zoekronde 3 december 2026 (spoor I, batch 6)
- Dealerpagina opnieuw gelezen (Art.nr. 871917285650 gelijk aan onze SKU): specificatietabel noemt materiaal aluminium, kleur bruin, geen veld bewerking of afwerking; geen onderhoudstekst (alleen de claim "onderhoudsgemak").
- Extra bron: https://www.kunstplaza.de/en/shop/elegant-dining-table-sycomore-l-in-organic-design/ (3 december 2026): merk Pole to Pole, materiaal "cast aluminum" (gietaluminium), oppervlak getextureerd, maten 79 × 78 × 79 cm (W × H × D), EAN 8719172856507 (gelijk aan onze SKU + controlecijfer). Geen soort afwerking (lak, poeder, anodisatie) en geen onderhoud.
- afwerking (soort): niet opgegeven door de fabrikant (gezocht 3 december 2026: gigameubel.nl, kunstplaza.de, websearch).
- onderhoud: niet opgegeven door de fabrikant (gezocht 3 december 2026: gigameubel.nl, kunstplaza.de, websearch).
