# Afspraken · gedeelde namen

Sporen bouwen op deze namen zonder op elkaar te wachten. Een naam wijzigen of toevoegen: voorstel op het bord, de hoofdsessie legt hem hier vast.

## Thema
- Thema-kopie: `gid://shopify/OnlineStoreTheme/210233098579` (Minimog 5.7.0, rol UNPUBLISHED). Live thema 200751743315: niet aanraken.
- Eigen onderdelen heten `inhuys-<naam>` (snippets en secties); eigen stijl in `assets/inhuys.css`. Bron in `thema/onderdelen/<naam>/`; inbouwen doet alleen spoor C via `tools/theme_build.py`.
- Bestaand: `inhuys-uitvoeringen`, `inhuys-kleurnaam`, `inhuys-variantnaam`, `inhuys-schema`. Gereserveerd: `inhuys-icoon` (D), `inhuys-compleet` (G, de pop-up), `inhuys-filterbalk` (B), `inhuys-vertrouwen` (C, regel bij de koopknop).
- Maten: lopende tekst 16 px, kleinste tekst 14 px, tikdoel 44 px, contrast 4,5:1. Kleuren en lettertypen: `brand-guide.md` (achtergrond #faf8f5, tweede vlak #dfd5c7, knop #695b4d, hover #4f4338; koppen EB Garamond 500, tekst Jost).

## Collecties (handles)
- Bestaand: `banken`, `stoelen`, `fauteuils`, `barkrukken`, `tafels`, `vazen`, `windlichten-en-kaarsenhouders`, `decoratie`, `kinderkamer`, `maatwerk`. Nieuwe handles legt spoor A hier vast.

## Filters (spoor B legt de waarden vast)
- Metavelden met keuzelijst: `inhuys.kleurfamilie`, `inhuys.materiaalgroep`.

## Iconen (spoor D legt de set vast)
- Aanroep: `{% render 'inhuys-icoon', naam: '<naam>' %}`; namen: `levering`, `retour`, `betalen`, `showroom`, `advies`, `maatwerk`, `materiaal`, `onderhoud`, `afmeting`, `telefoon`, `email`, `whatsapp`, `filter`, `zoeken`.

## Pop-up (spoor G)
- Tabel: `data/combinaties.json` {handle: [handle, ...]}; titel "Maak het compleet".

## Test (spoor H)
- `tools/site_test.py`; uitvoer in `analyse/site-test-<datum>.txt`.
