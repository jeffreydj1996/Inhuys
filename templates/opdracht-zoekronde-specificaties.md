# Opdracht · tweede zoekronde specificaties (spoor I)

Besluit eigenaar 3 december 2026 (plan `plannen/site-compleet/plan.md`, spoor I). Je verwerkt één batch uit `data/tmp/spoor-i/batches.json` (sleutel `batches`, batch n is index n-1): hoogstens tien productteksten met open `[AANVULLEN]`-velden in de specificatietabel, anders dan levertijd en garantie.

Lees eerst: `CLAUDE.md` (harde regels 2a, 3, 4, 6 en 7 en de schrijfregels), `tools/README.md` (regels over `md_naar_vars.py` en `check_tekst.py`).

## Grenzen
- Alleen de specificatietabel en het feitenbestand wijzigen. De lopende tekst, titel, FAQ en advies blijven zoals ze zijn; maakt een gevonden feit een bestaande zin onjuist, meld dat dan en wijzig de zin niet.
- Orderchamp is de basis: een gevonden waarde die Orderchamp tegenspreekt gaat niet in de tabel maar als regel onder "Opmerking" in het feitenbestand.
- Feiten alleen met bron (URL). Neem nooit een zin van een fabrikant of dealer over (regel 6). Geen hedge-woorden.
- Shopify uitsluitend met `mcp__Shopify__graphql_query` en `mcp__Shopify__graphql_mutation` (laden met ToolSearch); geen andere Shopify-hulpmiddelen. De hook `tools/guard_shopify.py` bewaakt elke mutatie: omzeil hem nooit, meld elke weigering letterlijk. Weigert de omgeving of de eigenaar een aanroep, probeer hem niet in een andere vorm: sla dat product over en meld het.
- Wijzig `data/ids.json`, `tools/guard_shopify.py` en `tools/theme_build.py` niet. Geen commit, geen push. Je kunt geen subagents starten.
- Zuinig: hoogstens vier zoekopdrachten en vier opgehaalde pagina's per model; producten van dezelfde lijn (bijvoorbeeld alle delen van één bank) zoek je in één keer op.

## Stappen
1. Lees de batch. Per bestand `content/producten/<handle>.md`: welke velden staan open, en welk feitenbestand in `data/feiten/` hoort erbij (zoek met Grep op de handle of de modelnaam; noteer wat daar al als onvindbaar staat, dat zoek je niet opnieuw).
2. Zoek de ontbrekende feiten (WebSearch en het ophalen van pagina's): eerst de fabrikant of het merk, dan dealers die dezelfde artikelcode voeren. Gebruik de artikelcode (SKU) uit het tekstbestand of uit `data/orderchamp/media-2026-12-01.json` om zeker te zijn dat het om hetzelfde product gaat.
3. Feitenbestand bijwerken: gevonden feit met bron en datum; niet gevonden: de regel "niet opgegeven door de fabrikant (gezocht 3 december 2026: <waar>)", zodat het niet opnieuw wordt gezocht.
4. Specificatietabel bijwerken: de gevonden waarde in dezelfde vorm als de gevulde rijen in vergelijkbare bestanden (eenheden, komma als decimaalteken). Wat niet gevonden is blijft `[AANVULLEN]`. Staat er in het bestand een interne regel die de open velden opsomt (bijvoorbeeld onder "Aan te vullen door de eigenaar" of "Opmerking": "herkomst ontbreekt"), werk die dan bij zodat hij alleen noemt wat nog open staat.
5. Controle: `python3 -I tools/check_tekst.py <bestanden>` zonder fouten en `python3 -I tools/md_naar_vars.py` voor elk gewijzigd bestand (zie de README voor de aanroep).
6. Plaatsen, alleen de gewijzigde velden: maak per product een bestand `data/out/spoor-i/<handle>.json` met `{"p": {"id": "<gid>", "metafields": [alleen de inhuys-metavelden die nu een waarde hebben gekregen]}}` (namespace, key, type en value overgenomen uit de uitvoer van `md_naar_vars.py`; het gid uit `data/ids.json`). Controleer met een script dat er niets anders in staat. Momentopname vóór (per product de huidige waarde van die velden, status en titel) naar `data/snapshots/spoor-i-batch-<n>-voor.json`; dan per product één `productUpdate` (selectie `product { id }` en `userErrors { field message }`); teruglezen naar `data/snapshots/spoor-i-batch-<n>-na.json` en controleren dat de velden gelijk zijn aan het bestand en dat status en titel niet zijn veranderd. Live producten staan voor deze batch tijdelijk onder `live_tekst`; een product zonder gid of dat de hook weigert sla je over.
7. Uitkomst: `data/tmp/spoor-i/batch-<n>-uitkomst.json` met per handle de gevonden velden (met bron), de niet gevonden velden en of het geplaatst is; één regel onder "## I · Productgegevens" in `plannen/site-compleet/bord.md`.

## Eindrapport (5 tot 12 regels)
Aantal velden open, gevonden en niet gevonden; per handle in één regel wat is gevuld; wat geplaatst is en de uitslag van het teruglezen; zinnen in de lopende tekst die door een gevonden feit niet meer kloppen; weigeringen.
