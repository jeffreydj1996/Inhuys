# Feiten · ritz (Pole To Pole)
Datum: 2026-11-30

## Bronproducten (eigen export)
Twee verschillende producten: stoel (zonder armleuning) en fauteuil (met armleuningen); eigen SKU's, maten, gewicht en prijs. Bron: data/orderchamp/ritz-chair.json en data/orderchamp/ritz-fauteuil.json (Orderchamp-concepten, uitgelezen 2026-11-30). tools/varianten.py vindt ze niet (niet in data/raw).

| bronhandle | titel | status | prijs | variant | sku | voorraad | beelden |
|---|---|---|---|---|---|---|---|
| `ritz-chair` (gid://shopify/Product/11180334252371) | Ritz Chair | DRAFT | € 249,95 | Oatly | 872160652021 | 251 | 16 |
| `ritz-chair` | | | € 249,95 | Ivory | 872160652019 | 269 | |
| `ritz-chair` | | | € 249,95 | Espresso | 872160652020 | 214 | |
| `ritz-fauteuil` (gid://shopify/Product/11180341133651) | Ritz fauteuil | DRAFT | € 279,95 | Oatly | 872160652024 | 145 | 15 |
| `ritz-fauteuil` | | | € 279,95 | Ivoor | 872160652022 | 142 | |
| `ritz-fauteuil` | | | € 279,95 | ESPRESSO | 872160652023 | 100 | |

Optienaam chair: "color" (Oatly, Ivory, Espresso); fauteuil: "Kleur" (Oatly, Ivoor, ESPRESSO). Totale voorraad 734 (chair) en 387 (fauteuil).

## Feiten
OC = Orderchamp-concept (importtekst), bron-pad: data/orderchamp/ritz-chair.json resp. ritz-fauteuil.json. PTP = poletopole.nl.

| feit | waarde | bron | datum |
|---|---|---|---|
| afmetingen stoel (h × b × d) | OC: 79 × 55 × 53 cm (alle kleuren); fabrikant wijkt af: 78,5 × 54,5 × 53 cm | OC data/orderchamp/ritz-chair.json; https://poletopole.nl/en/product/872160652021/ritz-chair-oatly/ | 2026-11-30 |
| afmetingen fauteuil (h × b × d) | OC: 79 × 52 × 54 cm (alle kleuren); fabrikant gelijk | OC data/orderchamp/ritz-fauteuil.json; https://poletopole.nl/en/product/872160652024/ritz-arm-chair-oatly/ | 2026-11-30 |
| zithoogte | stoel 49 cm; fauteuil 49 cm | https://poletopole.nl/en/product/872160652021/ritz-chair-oatly/ ; https://poletopole.nl/en/product/872160652024/ritz-arm-chair-oatly/ | 2026-11-30 |
| zitdiepte | stoel 45 cm; fauteuil 45 cm | idem | 2026-11-30 |
| zitbreedte | stoel 49 cm; fauteuil 47 cm | idem | 2026-11-30 |
| zitdikte | stoel 8,5 cm; fauteuil 8,5 cm | idem | 2026-11-30 |
| rugleuninghoogte | stoel 29,5 cm; fauteuil 30,5 cm | idem | 2026-11-30 |
| armleuning (alleen fauteuil) | hoogte 77,5 cm; breedte 7 cm | https://poletopole.nl/en/product/872160652024/ritz-arm-chair-oatly/ | 2026-11-30 |
| gewicht | stoel 7,7 kg (OC en fabrikant gelijk); fauteuil 9,7 kg (OC en fabrikant gelijk) | OC-bestanden; PTP-pagina's hierboven | 2026-11-30 |
| max. belasting | 120 kg (beide) | PTP-pagina's hierboven | 2026-11-30 |
| materiaal frame | Metal, Powder coated Q195 steel, Ply wood (beide) | PTP-pagina's hierboven | 2026-11-30 |
| materiaal bekleding | Fabric, 100% polyester in Oatly, Ivory en Espresso; vulling Foam 25KG/M3 (beide). OC: volledig gestoffeerd, van poten tot rug (en armleuningen bij fauteuil) | PTP-pagina's; OC-bestanden | 2026-11-30 |
| kleuren / afwerkingen | Oatly, Ivory (fauteuil in OC: Ivoor), Espresso; OC-importtekst noemt ook "kleuren: Bruin" (merkkleurfilter) | OC-bestanden | 2026-11-30 |
| set-inhoud | Doosinhoud 2 stuks per SKU (PTP, beide modellen). OC-prijs per variant: onduidelijk of per stuk of per twee; niet vastgesteld: te verifiëren door hoofdsessie met Orderchamp-listing | https://poletopole.nl/en/product/872160652021/ritz-chair-oatly/ ; https://poletopole.nl/en/product/872160652024/ritz-arm-chair-oatly/ | 2026-11-30 |
| onderhoud | Afnemen met vochtige (niet natte) doek; geen agressieve middelen, niet laten weken (eigen woorden) | PTP-pagina's | 2026-11-30 |
| levertijd (leverancier) | niet gevonden | - | - |
| garantie | niet gevonden | - | - |
| bijzonderheden | Montage vereist: ja. Niet stapelbaar. Hoogte niet verstelbaar. Brandvertragend: nee. Herkomst China. GSPR en EUDR compliant: ja. Doos stoel: 88 × 61,5 × 59 cm, 21,1 kg, 0,32 m³. Doos fauteuil: 98,5 × 63 × 53 cm, 25,3 kg, 0,33 m³. EAN stoel: 8721606520212 (Oatly), 8721606520199 (Ivory), 8721606520205 (Espresso). EAN fauteuil: 8721606520243 (Oatly), 8721606520229 (Ivoor), 8721606520236 (Espresso). Collectie Japandi, de OC-tekst noemt Ritz-collectie. | OC-bestanden; PTP-pagina's | 2026-11-30 |

## Opmerkingen
- Fabrikant wijkt af van Orderchamp: stoel 54,5 × 78,5 × 53 cm tegenover 55 × 79 × 53 cm. Orderchamp geldt.
- OC-concept stoel is Engelstalig, fauteuil Nederlandstalig; optienamen verschillen (color/Kleur, Ivory/Ivoor, ESPRESSO in hoofdletters).
- Dealerstap niet nodig: alle zes SKU's staan op poletopole.nl.

## Bronnen
- data/orderchamp/ritz-chair.json · titel, 3 varianten, prijs, voorraad, importtekst met maten · uitgelezen 2026-11-30
- data/orderchamp/ritz-fauteuil.json · idem voor fauteuil · uitgelezen 2026-11-30
- https://poletopole.nl/en/product/872160652021/ritz-chair-oatly/ (ook 872160652019 ritz-chair-ivory, 872160652020 ritz-chair-espresso) · maten, materiaal, doos, onderhoud · 2026-11-30
- https://poletopole.nl/en/product/872160652024/ritz-arm-chair-oatly/ (ook 872160652022 ritz-arm-chair-ivory, 872160652023 ritz-arm-chair-espresso) · idem fauteuil · 2026-11-30
Set-inhoud (3 december 2026): niet opnieuw gezocht; de tegenstelling doosinhoud 2 (fabrikant) tegenover één prijs per variant (Orderchamp) ligt bij de eigenaar.
