# Feiten · kathmandu (Pole To Pole)
Datum: 2026-11-30

Ontwerp: dezelfde ontwerp, alleen kleur verschilt (Amon Naturel en Amon Terracotta, beide 3-zitsbank, zelfde prijs). Let op: de bestaande modellen "kathmandu-loungestoel" (fauteuil, `data/feiten/kathmandu-loungestoel.md`) en "fauteuil-kathmandu" zijn een ander producttype (fauteuil) in dezelfde Kathmandu-Amon-lijn; deze 3-zitsbank is een apart product. Er bestond nog geen `data/feiten/kathmandu.md`; dit is een nieuw bestand.

## Bronproducten (eigen export / Orderchamp-concept)
| bronhandle | titel | status | prijs | sku | voorraad |
|---|---|---|---|---|---|
| `bank-kathmandu-3-zits-amon-naturel` | Bank Kathmandu 3 zits Amon Naturel | DRAFT | € 1.910,00 | 871917285955 | 0 (variant Default Title) |
| `bank-kathmandu-3-zits-amon-terracotta` | Bank Kathmandu 3 zits Amon Terracotta | DRAFT | € 1.910,00 | 871917285956 | 0 (variant Default Title) |

## Feiten
| feit | waarde | bron | datum |
|---|---|---|---|
| afmetingen (h × b × d) | 75 cm × 275 cm × 105 cm (Giga Meubel "BxDxH 275x105x75"); Orderchamp zwijgt; poletopole.nl: niet gevonden | https://www.gigameubel.nl/pole-to-pole-bank-kathmandu-amon-3-zits-naturel en https://www.gigameubel.nl/pole-to-pole-bank-kathmandu-amon-3-zits-terra | 2026-11-30 |
| zithoogte | 40 cm | idem | 2026-11-30 |
| zitdiepte | 80 cm | idem | 2026-11-30 |
| zitbreedte | 275 cm (dealer; gelijk aan de totale breedte, te verifiëren) | idem | 2026-11-30 |
| hoogte rugleuning | 75 cm | idem | 2026-11-30 |
| gewicht | niet gevonden | - | 2026-11-30 |
| materiaal frame | beukenhout | idem | 2026-11-30 |
| materiaal bekleding | stof/textiel; vulling foam (schuim) | idem | 2026-11-30 |
| kleuren / afwerkingen | Naturel (SKU 871917285955) en Terracotta (SKU 871917285956; dealer: "terra"); Orderchamp-tekst: "naturel tinten met hout" resp. "terracotta tinten met hout" | data/orderchamp/bank-kathmandu-3-zits-amon-naturel.json, data/orderchamp/bank-kathmandu-3-zits-amon-terracotta.json; dealer-URL's hierboven | 2026-11-30 |
| set-inhoud | 1 bank (3 zits) per SKU | Orderchamp-titels | 2026-11-30 |
| montage | vereist montage: ja (dealer) | dealer-URL's hierboven | 2026-11-30 |
| onderhoud | niet gevonden (dealerpagina bevat alleen de menukop) | - | 2026-11-30 |
| levertijd (leverancier) | niet gevonden; Orderchamp-importtekst: levering via geselecteerde partner, levertijd kan per item verschillen | data/orderchamp/bank-kathmandu-3-zits-amon-naturel.json | 2026-11-30 |
| garantie | niet gevonden | - | 2026-11-30 |
| bijzonderheden | Orderchamp: retour volgens standaardvoorwaarden, maatwerk uitgezonderd; ontwerp geïnspireerd op Kathmandu (importtekst). Beide dealerpagina's identiek in specificaties. poletopole.nl: beide SKU's niet in de product-sitemap (script, exit 1). Afwijking Orderchamp/fabrikant: geen (Orderchamp noemt geen maten). | data/orderchamp/*.json; poletopole.nl (script) | 2026-11-30 |

## Opmerkingen
- Fabrikantpagina niet beschikbaar; maten komen alleen van dealer Giga Meubel (één bron): te verifiëren.
- Orderchamp-importtekst bevat geen maten, gewicht of materialen.

## Bronnen
- https://www.gigameubel.nl/pole-to-pole-bank-kathmandu-amon-3-zits-naturel · dealer; maten, zit, materialen, montage · geraadpleegd op 2026-11-30
- https://www.gigameubel.nl/pole-to-pole-bank-kathmandu-amon-3-zits-terra · dealer; identieke specificaties · geraadpleegd op 2026-11-30
- `python3 -I tools/bron_ophalen.py sku 871917285955|871917285956 kathmandu` · niet op poletopole.nl · 2026-11-30
- `python3 -I tools/bron_ophalen.py dealer kathmandu` · gigameubel.nl 4 URL's (2 banken, 2 fauteuils); huismerken.nl en homka-living.de 0 · 2026-11-30
- data/orderchamp/bank-kathmandu-3-zits-amon-naturel.json en ...-terracotta.json · Orderchamp-uitlezing · 2026-11-30
- Letterlijke teksten: data/bron-teksten/kathmandu.txt
