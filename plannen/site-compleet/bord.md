# Bord · site compleet

Plan: `plannen/site-compleet/plan.md`. Afspraken: `plannen/site-compleet/afspraken.md`.
Werkwijze: lees dit bord en de afspraken bij de start. Schrijf bij het einde 5 tot 15 regels onder je eigen spoor: wat af is (met bewijs: pad of meting), wat open staat, en vragen aan een ander spoor onder "Vragen". De hoofdsessie zet vragen door en legt besluiten vast onder "Besluiten". Wijzig nooit de regels van een ander spoor.

## Besluiten
- 3 dec · Productkaart 1:1 (werkversie en live). Stille publicatie zodra een stuk af en gecontroleerd is (regel 2h). Pop-up heet "Maak het compleet". Sfeerbeeld: productbeelden, eigen foto's, Adobe Stock en Firefly (Stock en gegenereerd eerst voorleggen). Thema mag worden aangepast, eigen onderdelen `inhuys-*`.

## Vragen
(spoor → spoor · vraag · stand)

## Stap 0
- 3 dec · Regel 2h staat in `tools/guard_shopify.py` (57 van 57 tests). Lijsten `stil_publiceren` en `stil_beleid` in `data/ids.json` vult alleen de hoofdsessie.
- 3 dec · Twee kapotte links in live teksten hersteld (`eetkamerstoel-panda-blauw-van-coco`, `keukenbarkruk-japandi-set-van-2`); op de winkel nagelopen; gids weer van `live_tekst` af. Momentopnames in `data/snapshots/snapshot-2026-12-03-*-linkcorrectie.txt`.
- 3 dec · Administratie gelijkgetrokken (`data/status.csv`, `plannen/stappen-eigenaar.md`, `plannen/fase-4.md`); `tools/orderchamp_ronde.py` toont nu 29 oude concepten met een artikelnummer dat ook bij een live product hoort.
- 3 dec · Productkaart 1:1 staat in de werkversie (`pcard_image_ratio`); gemeten op vier lijsten: 0 kaarten met afsnijding. Afdrukken vóór en na in `analyse/schermafdrukken/2026-12-03/kaart-*`. Live thema: de koppeling staat schrijven naar het live thema niet toe; de eigenaar zet het zelf (Product card > Aspect ratio > 1:1). Voor C: de drie ronde actieknoppen op de kaart staan op de telefoon over de onderkant van de foto.
- Let op voor A en C: het metaveld `inhuys.hoofdproduct` van `eetkamerstoel-panda-blauw-van-coco` verwijst naar het concept `eetkamerstoel-panda-set-van-2`; toont het thema daar een link, dan is dat een 404. `tools/links_live.py` werkt alleen met een verse varianten-uitlezing (de laatste is van 19 november).

## A · Structuur, collecties en links

## B · Filters

## C · Thema, huisstijl en telefoon

## D · Beeld en iconen

## E · Inhoud en pagina's

## F · SEO en techniek

## G · Pop-up "Maak het compleet"

## H · Test en eindoordeel

## I · Productgegevens
