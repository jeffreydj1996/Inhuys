# InHuys · werkafspraken

Shopify-winkel www.in-huys.nl van InHuys (handelsnaam van Kluster). Werktaal Nederlands. Branch `claude/happy-noether-f2jyyd`.
De hoofdsessie doet regie en beoordeling en delegeert via de skills in `.claude/skills/` aan de agents in `.claude/agents/`.

## Harde regels (gelden voor elke sessie en elke agent)
1. Niets gaat live. Alleen DRAFT-producten, ongepubliceerde pagina's, collecties en artikelen en de thema-kopie `gid://shopify/OnlineStoreTheme/210233098579` mogen wijzigen.
2. Verboden zonder `INHUYS_GOLIVE=1` van de eigenaar: themePublish, elke publish of unpublish, urlRedirect*, elke delete of archivering, `status: ACTIVE`, prijzen, voorraad, kortingen, het live thema, de live menu's. `tools/guard_shopify.py` blokkeert dit; omzeil de hook nooit.
2a. Uitzondering (besluit eigenaar 19 november 2026): op de live producten onder `live_tekst` in `data/ids.json` mag `productUpdate` alleen titel, tekst, SEO, type, tags, categorie en metavelden zetten; handle, status, varianten, prijzen en beelden blijven verboden. Momentopname vóór en na.
2b. Uitzondering (besluit eigenaar 19 november 2026): live producten zonder Orderchamp-koppeling mogen naar concept. Alleen de gids onder `live_naar_concept` in `data/ids.json`, alleen `productUpdate` met `id` en `status: DRAFT`; na afloop gaat het gid weer uit die lijst. Gedaan voor `travertine-agano-vaas`, `marmer-waxinelichthouder` en `boekhouder`; Flitsadvies blijft live.
2c. Uitzondering (besluit eigenaar 19 november 2026, plan "producten live, rest voorbereiden"): de concepten onder `naar_live` in `data/ids.json` (onze tekst, voorraad, geen dubbel; lijst in `analyse/12-live-gezet-2026-11-19.md`) mogen op `status: ACTIVE` en gepubliceerd worden op de kanalen van de bestaande live producten; dubbelen die live stonden gaan via `live_naar_concept` naar concept. Na afloop gaan beide lijsten weer leeg. Thema, menu's, collecties, pagina's, artikelen en redirects blijven onder regel 2.
2d. Uitzondering (besluit eigenaar 23 november 2026, /goal "fase A en B uitvoeren" uit `reports/Inrichting website InHuys.md`): alleen de mutaties onder `fase_ab.mutaties` in `data/ids.json` mogen live, en `themeFilesUpsert` op het live thema alleen voor de bestanden onder `fase_ab.live_thema_bestanden`. Per stap een momentopname vóór en na; na afloop gaat de lijst weer leeg. Verwijderen, archiveren, prijzen, voorraad en kortingen blijven verboden.
2e. Uitzondering (besluit eigenaar 23 november 2026, plan "foto's per kleur en kleurnamen"): voor de producten onder `media_varianten` in `data/ids.json` mogen alleen nieuwe beelden worden toegevoegd (`productCreateMedia` of `productUpdate` met alleen `id` en `media`, met een eigen Nederlandse alt), beelden aan varianten gekoppeld (`productVariantAppendMedia`) of een foute koppeling losgemaakt (`productVariantDetachMedia`; het beeld blijft op het product, aanvulling eigenaar 23 november) en optie- en optiewaardenamen gewijzigd (`productOptionUpdate`, geen toevoegen of verwijderen). Bestaande beelden en hun alt blijven (regel 4). Na afloop gaat de lijst weer leeg.
2f. Elk actief product staat onder `live_actief` in `data/ids.json` en telt als live, ook als zijn gid nog onder `producten` staat (besluit eigenaar 23 november 2026); alleen de uitzonderingen 2a tot en met 2e gelden ervoor. Bij elke nieuwe uitlezing wordt de lijst bijgewerkt.
2g. Staand besluit (eigenaar 30 november 2026, Orderchamp-ronde): Orderchamp importeert, wijzigt en verwijdert producten automatisch. Voor producten van de Orderchamp-merken geldt, via de skill `/orderchamp-ronde` en alleen op grond van de uitvoer van `tools/orderchamp_ronde.py`: (a) een nieuw geïmporteerd concept krijgt onze productpagina (regel 7); (b) het gaat live via het mechanisme van 2c (`naar_live`, alleen `id` en `status: ACTIVE`, daarna publiceren op de vijf kanalen) als het voorraad heeft, onze tekst byte-voor-byte gelijk is, geen SKU deelt met een live product en `check_tekst.py` geen fout geeft; zonder voorraad blijft het concept; (c) wijzigt Orderchamp een live product, dan mag de tekst bij onder 2a en de foto per variant onder 2e, met het gid alleen tijdens de ronde op die lijsten; (d) een verwijderd product gaat uit `data/ids.json`, onze links, de knoppengroepen van de thema-kopie, en krijgt een regel in `analyse/redirects.csv`. Elke ronde (zondag) verwerkt alle modellen die klaarstaan, volledig uitgewerkt, in batches van 10; het werk gebeurt door de agents, de hoofdsessie doet regie, verificatie en het live zetten (besluit eigenaar 30 november 2026). Prijzen, voorraad, verwijderen, handles, collecties, menu's, het live thema en redirects in Shopify blijven onder regel 2. Na elke ronde zijn `naar_live` en `media_varianten` leeg.
2h. Staand besluit (eigenaar 3 december 2026, plan "site compleet", `plannen/site-compleet/plan.md`): stille publicatie. Alleen de gids onder `stil_publiceren` in `data/ids.json` (pagina's, collecties, artikelen) mogen gepubliceerd worden (`pageUpdate` en `articleUpdate` met alleen `id` en `isPublished: true`; `publishablePublish` voor een collectie op de kanalen van de bestaande live producten), en `shopPolicyUpdate` alleen voor een beleidstype onder `stil_beleid` waarvan `tools/beleid_naar_html.py` geen open velden meldt. Voorwaarde per stuk: controleur GOED, momentopname vóór en na; na afloop gaan beide lijsten weer leeg. Een stil gepubliceerd stuk blijft daarna als concept bij te werken zolang zijn gid in `data/ids.json` staat. Het nieuwe thema, de live menu's, handles, redirects, prijzen, voorraad en verwijderen blijven onder regel 2 tot "akkoord fase 4".
2i. Productkaart 1:1 (besluit eigenaar 3 december 2026): in de werkversie gezet. De Shopify-koppeling weigert elke schrijfactie op het live thema, dus het live thema zet de eigenaar zelf in de thema-editor (Thema-instellingen > Product card > Aspect ratio > 1:1). Wij schrijven nooit naar het live thema.
3. Raad nooit een ID. Alle concept-ID's staan in `data/ids.json`; nieuwe ID's registreer je met `python3 -I tools/status.py set <handle> gid=<gid>`.
4. Alt-tekst van een bestaand beeldbestand nooit wijzigen of weglaten: Shopify deelt bestanden tussen producten. Geef de huidige alt ongewijzigd mee (`md_naar_vars.py` doet dat).
5. Redirects blijven in `analyse/redirects.csv` tot de eigenaar go-live geeft.
6. Alle informatie van fabrikanten is alleen een bron voor feiten. Nooit een zin overnemen; `check_tekst.py` controleert op 7-woord-overlap.
7. Producten van leveranciers via Orderchamp (Pole To Pole, Jupiduu) worden nooit zelf aangemaakt: de eigenaar importeert het concept in de Orderchamp-app, wij zetten de inhoud erop met `productUpdate`. Varianten, SKU's, prijzen, voorraad en beelden blijven van Orderchamp; de hook blokkeert `productSet`/`productCreate` voor deze merken. Zie `analyse/10-orderchamp-koppeling.md`.

## Schrijfregels
- Je-vorm, nooit u. Merknaam altijd `InHuys`. Tagline: `InHuys · ontwerp, advies en inrichting`.
- Eén gedachte per zin; effect in de ruimte eerst, dan product, dan specificaties; materiaal en maten concreet; geen superlatieven zonder reden.
- Maten en materialen verweef je in een zin over gebruik of effect ("met zijn 78,5 cm hoogte blijft de fauteuil laag in het beeld"), nooit als losse mededeling ("Hij is 78,5 cm hoog.") en nooit als onderwerp van de zin; hoogstens één maat per zin.
- Geen hedge-woorden in lopende tekst: circa, ongeveer, zo'n, ca. Een feit uit één bron staat gewoon in de zin; het voorbehoud hoort in de specificatietabel of onder "Opmerking". Ook de hoofdsessie zet zulke woorden nooit in een opdracht.
- Alleen feiten uit `data/feiten/<model>.md` (met bron). Onvindbaar blijft `[AANVULLEN]` in de specificatietabel en gaat niet naar Shopify.
- Orderchamp is de basis (besluit eigenaar 19 november 2026): titel, varianten, set-inhoud, prijs, voorraad en de feiten uit de importtekst van het Orderchamp-concept zijn correct. Spreekt de fabrikant of een dealer Orderchamp tegen, dan volgt de tekst Orderchamp en staat de afwijking in één regel onder "Opmerking"; de fabrikant vult alleen aan waar Orderchamp zwijgt. Zinnen worden nooit overgenomen (regel 6).
- Productteksten volgen `templates/productpagina-template.md` in de md-opbouw van `content/producten/eetkamerstoel-luna-set-van-2.md` (koppen en tabellen exact, anders werkt `md_naar_vars.py` niet).
- Details in `brand-guide.md`; alleen openen als je schrijft.

## Site compleet (besluit eigenaar 3 december 2026)
- De nieuwe site gaat pas live als hij compleet is; het plan en de sporen staan in `plannen/site-compleet/plan.md`, de stand en de vragen tussen sporen in `plannen/site-compleet/bord.md`, de gedeelde namen in `plannen/site-compleet/afspraken.md`. Elke agent leest bord en afspraken bij de start en schrijft 5 tot 15 regels op het bord bij het einde.
- Het Minimog-thema is niet heilig: in de werkversie mogen themabestanden worden aangepast en eigen HTML, Liquid en CSS (`inhuys-*`, `inhuys.css`) worden ingevoegd. Altijd via `tools/theme_build.py`; elk gewijzigd themabestand met reden in `analyse/07-thema-werkversie.md`.
- Eén eigenaar per bestand: alleen het thema-spoor (C) wijzigt `tools/theme_build.py` en uploadt naar de thema-kopie; andere sporen leveren onderdelen in `thema/onderdelen/<naam>/` met een verzoek op het bord.
- Telefoon eerst: tekst minstens 14 px, tikdoelen minstens 44 px, contrast minstens 4,5:1, geen horizontale overloop. De pop-up met bijpassende producten heet "Maak het compleet".

## Wie keurt wat goed
- Hoofdagent zelf: teksten binnen template en brand-guide, onderzoek, concepten aanmaken of bijwerken, controles, metingen, documenten, commits op de werkbranch, herstel van eigen fouten in concepten.
- Eigenaar, vooraf: alles wat live gaat, prijzen, voorraad, kortingen, bedrijfs- of juridische gegevens, de merknaam, verwijderen of archiveren, nieuwe of verruimde agents, hooks of skills met schrijfrechten, het faseplan, batches groter dan het faseplan, uitgaven buiten de raming. Twijfel = één alinea met de keuze aan de eigenaar.
- Elke fase begint met een goedgekeurd `plannen/fase-<n>.md` (skill `/faseplan`), met een toets of de agents nog passen.

## Zuinig werken
1. Grote resultaten naar bestand; in de sessie nooit meer dan 50 regels (jq, head, grep).
2. Agents krijgen paden, geen bestandsinhoud; ze lezen zelf met Grep eerst en Read met offset/limit.
3. Agentrapporten 5 tot 15 regels; details in bestanden.
4. `data/raw/` is de bron; geen nieuwe exports zonder reden.
5. Mutaties met aliassen batchen (max 5); producten één per aanroep.
6. Scripts in `tools/` hergebruiken (zie `tools/README.md`); teksten nooit in Python.
7. Opus alleen voor de eindtekst, batches van max 5 modellen, max één revisieronde.
8. `/clear` tussen batches; de stand staat in `data/status.csv` en `data/ids.json`.
9. Na twee mislukte toolaanroepen stoppen en rapporteren.
10. `analyse/0x-*.md` alleen openen als de taak erom vraagt.

## Vaste plekken
`content/` teksten · `templates/` template · `data/` bron en status · `tools/` scripts · `analyse/` naslag en metingen · `plannen/` faseplannen · `analyse/loop/` analyse-loop.
Commit per batch, in het Nederlands; push alleen op verzoek van de eigenaar.
