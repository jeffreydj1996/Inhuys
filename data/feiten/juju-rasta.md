# Feiten · juju-rasta (Pole To Pole)
Datum: 2026-12-01

Ontwerp: één Orderchamp-concept, één product (Juju Rasta, één variant). Geen vergelijking tussen concepten nodig. Bestaand model: nee.

## Bronproducten (eigen export)
| bronhandle | titel | status | prijs | sku | voorraad | beelden |
|---|---|---|---|---|---|---|
| `juju-rasta` | Juju Rasta | DRAFT | € 39,90 | 871917285747 | 0 | 2 |

## Feiten
| feit | waarde | bron | datum |
|---|---|---|---|
| afmetingen (b × h × d) | 60 cm × 60 cm × 4,5 cm (importtekst: breedte 60, hoogte 60, "lengte" 4.5; lengte gelezen als diepte) | data/orderchamp/juju-rasta.json (importtekst) | 2026-12-01 |
| zithoogte | niet van toepassing (wanddecoratie) | - | - |
| zitdiepte | niet van toepassing (wanddecoratie) | - | - |
| gewicht | niet gevonden | - | - |
| materiaal frame | niet gevonden | - | - |
| materiaal bekleding | niet gevonden | - | - |
| kleuren / afwerkingen | niet gevonden (importtekst noemt alleen "neutrale basis"; geen kleurnaam) | data/orderchamp/juju-rasta.json | 2026-12-01 |
| set-inhoud | 1 stuk (één variant "Default Title") | data/orderchamp/juju-rasta.json | 2026-12-01 |
| onderhoud | niet gevonden | - | - |
| levertijd (leverancier) | niet gevonden (importtekst: levertijd kan per item verschillen) | data/orderchamp/juju-rasta.json | 2026-12-01 |
| garantie | niet gevonden | - | - |
| bijzonderheden | Type: decoratieve wanddecoratie; productType Accessoires; EAN 8719172857474; voorraad 0 | data/orderchamp/juju-rasta.json | 2026-12-01 |

## Opmerkingen
- Fabrikant: SKU 871917285747 staat niet in de productsitemap van poletopole.nl (exit 1). Dealerzoek (gigameubel.nl, huismerken.nl, homka-living.de) op "juju-rasta", "juju" en "rasta": 0 treffers. Geen afwijkingen vast te stellen.
- Importtekst is afgekapt ("sku: 87191728574…"); geen gewicht of materiaal erin.

## Bronnen
- data/orderchamp/juju-rasta.json · titel, variant, SKU, prijs, voorraad, importtekst met maten · geraadpleegd op 2026-12-01
- `python3 -I tools/bron_ophalen.py sku 871917285747 juju-rasta` · niet op poletopole.nl · 2026-12-01
- `python3 -I tools/bron_ophalen.py dealer juju-rasta|juju|rasta` · 0 treffers op de drie dealers · 2026-12-01
