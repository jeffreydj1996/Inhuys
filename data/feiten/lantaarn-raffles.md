# Feiten · lantaarn-raffles (Pole To Pole)
Datum: 2026-12-01

Ontwerp: één ontwerp (Raffles Lantern) in meerdere maten (S, M, L, XL). Dit bestand gaat over het nieuwe Orderchamp-concept maat M (`loterijen-lantaarn-m`). Feiten voor S, L en XL: `data/feiten/lantaarns.md` (2026-11-05). Titel "Loterijen Lantaarn M" is de Orderchamp-titel; fabrikantnaam is "Raffles Lantern".

## Bronproducten (Orderchamp-concept)
| bronhandle | titel | status | prijs | sku | voorraad | beelden |
|---|---|---|---|---|---|---|
| `loterijen-lantaarn-m` (gid://shopify/Product/10447097233747) | Loterijen Lantaarn M | DRAFT | € 109,90 | 871917285786 (variant Default Title) | 0 | 3 |

## Feiten
| feit | waarde | bron | datum |
|---|---|---|---|
| afmetingen (b × d × h) | 25 × 25 × 40 cm (alleen dealer; Orderchamp zwijgt; fabrikant: SKU niet op poletopole.nl) | https://www.gigameubel.nl/pole-to-pole-lantaarn-raffles-rotan-m | 2026-12-01 |
| zithoogte / zitdiepte | niet van toepassing | - | - |
| gewicht | niet gevonden | - | - |
| materiaal frame | Rotan (dealer, alleen "Rotan"); Orderchamp noemt geen materiaal | https://www.gigameubel.nl/pole-to-pole-lantaarn-raffles-rotan-m | 2026-12-01 |
| materiaal bekleding | niet van toepassing | - | - |
| kleuren / afwerkingen | niet gevonden voor M (S/L: Natural, zie lantaarns.md) | - | - |
| set-inhoud | 1 lantaarn (Orderchamp: één variant, Default Title) | data/orderchamp/loterijen-lantaarn-m.json | 2026-12-01 |
| onderhoud | niet gevonden voor M (S/L: afnemen met vochtige, niet natte doek, zie lantaarns.md) | - | - |
| levertijd (leverancier) | Orderchamp: levertijd kan per item verschillen (geen termijn) | data/orderchamp/loterijen-lantaarn-m.json | 2026-12-01 |
| garantie | niet gevonden | - | - |
| bijzonderheden | Orderchamp-importtekst: handgemaakt, uit Myanmar; verder geen maten of materiaal. Orderchamp: voorraad 0. | data/orderchamp/loterijen-lantaarn-m.json | 2026-12-01 |

## Opmerkingen
- Fabrikant: SKU 871917285786 niet op poletopole.nl (script exit 1). Dealer gigameubel.nl gebruikt (1 pagina). huismerken.nl en homka-living.de: geen Raffles-pagina's.
- Maten M komen uit één dealerbron: nog te verifiëren; gigameubel-tabel noemt geen gewicht.
- Afwijkingen Orderchamp versus fabrikant: geen vast te stellen (Orderchamp noemt geen maten).
- Onbruikbare Orderchamp-waarden: geen.
- Bestaande productpagina `content/producten/lantaarn-raffles.md` noemt alleen S en L; M is nieuw en heeft voorraad 0.

## Bronnen
- data/orderchamp/loterijen-lantaarn-m.json · titel, variant, prijs, voorraad, importtekst · 2026-12-01
- https://www.gigameubel.nl/pole-to-pole-lantaarn-raffles-rotan-m · dealer: afmetingen 25x25x40 cm, materiaal rotan · geraadpleegd 2026-12-01
- `python3 -I tools/bron_ophalen.py sku 871917285786 lantaarn-raffles` · niet op poletopole.nl · 2026-12-01
