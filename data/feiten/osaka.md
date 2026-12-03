# Feiten · osaka (Pole To Pole)
Datum: 2026-11-05

## Bronproducten (eigen export)
Geen rijen. `python3 -I tools/varianten.py osaka` gaf alleen een lege tabel; `grep` op "osaka" in `data/raw/products-*.json` geeft geen treffers. De drie Orderchamp-concepten (`osaka-stoel`, `osaka-stoel-1`, `osaka-stoel-2`) staan dus niet in de export; SKU's komen uit de opdracht.

| handle | SKU | kleur | status |
|---|---|---|---|
| osaka-stoel | 871974353310 | Tan | Orderchamp-concept (opdracht) |
| osaka-stoel-1 | 871974353305 | Okura | Orderchamp-concept (opdracht) |
| osaka-stoel-2 | 871974353309 | Umber | Orderchamp-concept (opdracht) |

## Feiten
Alle waarden uit de productpagina's van de fabrikant (Engelstalige tabel, vertaald naar de feitnaam). Zelfde waarde op alle drie de SKU's, tenzij anders vermeld.

| feit | waarde | bron | datum |
|---|---|---|---|
| afmetingen (h × b × d) | 75,5 × 58 × 57,5 cm | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ (Okura en Umber: zelfde waarde op hun pagina) | 2026-11-05 |
| zithoogte | 48 cm | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ | 2026-11-05 |
| zitdiepte | 45,5 cm | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ | 2026-11-05 |
| zitbreedte | 52 cm | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ | 2026-11-05 |
| zitdikte (bron: "zitdikte") | 6,5 cm | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ | 2026-11-05 |
| armleuninghoogte | 68,5 cm | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ | 2026-11-05 |
| armleuningbreedte | 5,5 cm | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ | 2026-11-05 |
| rugleuninghoogte | 29,5 cm | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ | 2026-11-05 |
| gewicht | 7,45 kg | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ | 2026-11-05 |
| maximale belasting | 120 kg (bron: "Maximum Weight Support 120 KG") | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ | 2026-11-05 |
| materiaal frame | Niet expliciet toegewezen. Bron somt op: "Ply Wood, Metal, Powder Coated Q195 Steel". Welk onderdeel uit welk materiaal bestaat: te verifiëren | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ | 2026-11-05 |
| materiaal zitting/vulling | Schuim, 25 kg/m³ (bron: "Foam 25KG /M3") | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ | 2026-11-05 |
| materiaal bekleding | 100% polyester (stof en samenstelling: "Tan 100% Polyester"; Okura en Umber: 100% polyester) | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ | 2026-11-05 |
| kleuren / afwerkingen | Tan (SKU 871974353310), Okura (SKU 871974353305), Umber (SKU 871974353309). Bovendien Oatly (SKU 872160652009) op de fabrikantsite; niet in de eigen export en niet in de opdracht | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ · https://poletopole.nl/en/product/871974353305/osaka-chair-okura/ · https://poletopole.nl/en/product/871974353309/osaka-chair-umber/ · https://poletopole.nl/en/product/872160652009/osaka-chair-oatly/ | 2026-11-05 |
| set-inhoud | Niet gevonden als set (aantal stoelen per verpakking). Bron vermeldt "doosinhoud: 2" zonder toelichting: te verifiëren | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ | 2026-11-05 |
| onderhoud | Schoonmaken met een vochtige, niet natte doek; geen harde chemicaliën en het materiaal niet laten doorweken (bron is Engelstalig, hier in eigen woorden) | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ | 2026-11-05 |
| levertijd (leverancier) | niet gevonden | - | - |
| garantie | niet gevonden | - | - |
| bijzonderheden | Herkomst: China (land van herkomst). Brandvertragend: nee. Montage vereist: ja. Stapelbaar: nee. Hoogte verstelbaar: nee. GSPR-conform: ja. EUDR-conform: ja. Verpakking: 99 × 59 × 44 cm, 18,3 kg, 0,257 m³. Fabrikant plaatst het model in de Japandi-lijn als armstoel-versie van de Japandi Chair | https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ · https://poletopole.nl/en/product/872160652009/osaka-chair-oatly/ | 2026-11-05 |

## Bronnen
- https://poletopole.nl/en/product/871974353310/osaka-chair-tan/ · productpagina Tan (SKU 871974353310), alle specificaties · geraadpleegd 2026-11-05
- https://poletopole.nl/en/product/871974353305/osaka-chair-okura/ · productpagina Okura (SKU 871974353305), alle specificaties · geraadpleegd 2026-11-05
- https://poletopole.nl/en/product/871974353309/osaka-chair-umber/ · productpagina Umber (SKU 871974353309), alle specificaties · geraadpleegd 2026-11-05
- https://poletopole.nl/en/product/872160652009/osaka-chair-oatly/ · productpagina Oatly (SKU 872160652009), alleen kleurvermelding en productomschrijving · geraadpleegd 2026-11-05

## Zoekronde 3 december 2026 (spoor I, batch 6)
- set_inhoud (Okura 871974353305, Umber 871974353309): niet opnieuw gezocht; doosinhoud 2 (fabrikant) tegenover één prijs per variant (Orderchamp) ligt bij de eigenaar.
