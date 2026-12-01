# Feiten · schaal-babi (Pole To Pole)
Datum: 2026-11-30

Ontwerp: Bowl Babi L en Bowl Babi M zijn hetzelfde ontwerp (gegoten aluminium schaal, organische vorm; alleen de maat verschilt). Eén modelpagina (`schaal-babi`) met twee varianten/producten is mogelijk; de Orderchamp-concepten zijn aparte producten.

## Bronproducten (eigen export en Orderchamp-concepten)
| handle | titel | status | prijs | sku | voorraad | bron |
|---|---|---|---|---|---|---|
| `bowl-babi-l` | Bowl Babi L | DRAFT | € 79,95 | 871917285392 | niet vastgesteld (geen Orderchamp-uitlezing in invoer) | data/feiten/vazen.md (export 2026-11-05) |
| `bowl-babi-m` | Bowl Babi M | DRAFT | € 43,95 | 871917285393 (variant Default Title) | 0 | data/orderchamp/bowl-babi-m.json |

Opmerking: het bestaande concept `schaal-babi` (gid ...10447094186323, status.csv) is de Bowl Babi L; Bowl Babi M (gid ...10447094251859) is het nieuwe Orderchamp-concept.

## Feiten
| feit | waarde | bron | datum |
|---|---|---|---|
| afmetingen L (h × b × d) | 18,5 × 40 × 40 cm | https://poletopole.nl/en/product/871917285392/bowl-babi-l/ (via data/feiten/vazen.md) | 2026-11-05 |
| afmetingen M (h × b × d) | niet gevonden (Orderchamp zwijgt; fabrikantpagina 404) | - | 2026-11-30 |
| zithoogte / zitdiepte | niet van toepassing (accessoire) | - | - |
| gewicht L | 2,46 kg | https://poletopole.nl/en/product/871917285392/bowl-babi-l/ | 2026-11-05 |
| gewicht M | niet gevonden | - | 2026-11-30 |
| materiaal | gegoten aluminium (M: Orderchamp; L: fabrikant "aluminium") | data/orderchamp/bowl-babi-m.json; https://poletopole.nl/en/product/871917285392/bowl-babi-l/ | 2026-11-30 |
| vorm | organisch (Orderchamp M) | data/orderchamp/bowl-babi-m.json | 2026-11-30 |
| kleuren / afwerkingen | L: bronze (fabrikant); M: niet gevonden (Orderchamp noemt geen kleur; "neutrale basis" is geen kleurnaam) | https://poletopole.nl/en/product/871917285392/bowl-babi-l/ | 2026-11-05 |
| set-inhoud | 1 stuk per SKU (L: veld doosinhoud = 4, betekenis onbekend, te verifiëren) | vazen.md; Orderchamp M: één variant | 2026-11-30 |
| onderhoud | L: vochtige, niet natte doek; geen agressieve middelen, niet laten weken. M: niet gevonden | https://poletopole.nl/en/product/871917285392/bowl-babi-l/ | 2026-11-05 |
| levertijd (leverancier) | Orderchamp: verzending via partner, levertijd per item verschillend (geen waarde); fabrikant: niet gevonden | data/orderchamp/bowl-babi-m.json | 2026-11-30 |
| garantie | niet gevonden | - | - |
| bijzonderheden | Orderchamp: retour volgens standaardvoorwaarden, maatwerk uitgezonderd. L: herkomst Indonesië; doos 42 × 42 × 22 cm, 3,16 kg | data/orderchamp/bowl-babi-m.json; poletopole.nl L-pagina | 2026-11-30 |

## Afwijkingen Orderchamp en fabrikant
- Geen tegenspraak; Orderchamp (M) geeft geen maten, gewicht of kleur. Geen onbruikbare Orderchamp-waarden.

## Bronnen
- data/orderchamp/bowl-babi-m.json · titel, variant, prijs, SKU, importtekst · 2026-11-30
- https://poletopole.nl/en/product/871917285392/bowl-babi-l/ · maten, gewicht, materiaal, kleur, onderhoud L (overgenomen uit data/feiten/vazen.md, niet opnieuw geopend) · 2026-11-05
- https://poletopole.nl/en/product/871917285393/bowl-babi-m/ · HTTP 404 (SKU niet in sitemap) · 2026-11-30
- `bron_ophalen.py dealer babi` · gigameubel.nl, huismerken.nl, homka-living.de: 0 resultaten · 2026-11-30
