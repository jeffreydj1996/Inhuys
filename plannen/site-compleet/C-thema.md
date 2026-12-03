# Spoor C · thema, huisstijl en telefoon · werklijst

Datum 3 december 2026. Werkversie: thema-kopie `gid://shopify/OnlineStoreTheme/210233098579` (UNPUBLISHED), voorvertoning `https://www.in-huys.nl/?preview_theme_id=210233098579`. Alles via `tools/theme_build.py`; bron van eigen onderdelen in `thema/onderdelen/<naam>/`; elk gewijzigd bestand met reden in `analyse/07-thema-werkversie.md`.
Maten (afspraken.md): kleinste tekst 14 px, tikdoel 44 px, contrast 4,5:1. Meting: Playwright in de voorvertoning (`data/tmp/c/meet.py`: overloop, tekst onder 14 px, tikdoelen, contrast, h1, consolefouten, "translation missing"), telefoon 390 x 844 en desktop 1280 x 900, elf testpagina's. Afdrukken in `analyse/schermafdrukken/2026-12-03/c-*`.
Aanpak: **I** = instelling, **O** = eigen onderdeel (`inhuys-*`, `inhuys.css`, `inhuys.js`), **T** = aangepast themabestand.

## Ronde 1 (nu)

| Nr | Punt (bron) | Bestand of onderdeel | Aanpak | Toets (af als) |
|---|---|---|---|---|
| 1 | Stijlbasis (opdracht a) | `assets/inhuys.css` via `layout/theme.liquid` | O + T | stylesheet geladen op alle elf pagina's; geen `!important` |
| 2 | Iconen inbouwen (D 1 tot 6, opdracht b) | `snippets/inhuys-icoon` | O | `<svg class="inhuys-icoon">` aanwezig op productpagina, homepage, voet |
| 3 | Vertrouwensregel bij de koopknop (D 1) | `snippets/inhuys-vertrouwen`, blok in `templates/product.json` | O + T | drie regels met icoon direct onder de koopknop; retourlink `/policies/refund-policy` |
| 4 | "Waarom InHuys" en "Zo werken we" zonder plaatshouders (D 2) | `sections/inhuys-icoonblok` in `product.json` en `index.json` | O + T | geen `.m-placeholder-svg` in beide blokken; iconen advies, maatwerk, materiaal, levering |
| 5 | Voet: telefoon, e-mail, WhatsApp, plaats met icoon, tikbaar (D 3) | `sections/footer-group.json` (blok showroom) + CSS-maskers | I + O | `tel:`, `mailto:`, `wa.me`, kaartlink aanwezig, elk 44 px hoog |
| 6 | Tikdoelen 44 px op de telefoon: voetlinks, Filter, sorteren, hamburger, zoekknop, kaartknoppen, "Wis alles", "Meer betalingsopties" | `inhuys.css` | O | 0 zichtbare tikdoelen onder 44 px op de elf pagina's |
| 7 | Tekst onder 14 px naar 14 px (merknaam op kaart, aantal in tas, artikelkaart) | `inhuys.css` | O | 0 elementen onder 14 px |
| 8 | Contrast naar 4,5:1: voet en nieuwsbrief (3,96), voorraadmeldingen (2,76; 4,22) | `inhuys.css` | O | contrastmeting 0 onder 4,5 |
| 9 | Drie ronde knoppen (tas, hart, oog) van de foto af op de telefoon | `inhuys.css` | O | alleen hart, 44 px, rechtsboven; niets over de onderkant van de foto |
| 10 | Mobiele onderbalk met tekstlabels (D 6) | `inhuys.css` (labels), sectie `mobile-sticky-bar` ongewijzigd | O | vier labels van minstens 14 px, elk item 44 px |
| 11 | "Scroll to Top", "Submit" en andere Engelse aria-labels in het Nederlands | `snippets/scroll-top-button.liquid`, `assets/inhuys.js` | T + O | geen Engelse `aria-label` in de gerenderde pagina |
| 12 | Desktop: overloop van 30 px op de productpagina (`m-tooltip__content`) | `inhuys.css` | O | `scrollWidth - innerWidth = 0` op 1280, 1366 en 1440 |
| 13 | Productpagina telefoon: vaste koopbalk met echte koopknop, 44 px | `inhuys.css` | O | koopknop zichtbaar en 44 px in de balk, Shop Pay niet dubbel |
| 14 | Koopknop hoger: korte tekst en "Andere uitvoeringen" compacter, prijs onder de titel | `templates/product.json` (volgorde), `inhuys.css` | T + O | koopknop binnen 1,0 schermhoogte (844 px) of zo dicht mogelijk |
| 15 | Levertijd en retour bij de koopknop | punt 3 | O | zie 3 |
| 16 | Beschrijving één keer | `templates/product.json` (blok `description_d6MgGK` weg) | T | tekst van de omschrijving komt één keer voor in de pagina |
| 17 | "Andere uitvoeringen" als knoppen van 44 px | `inhuys.css` | O | `.inhuys-uitv-knop` minstens 44 px hoog |
| 18 | Kleurvarianten: foto wisselt, URL krijgt `?variant=` (gemeten op Ritz) | `templates/product.json` (al hersteld door spoor A: `show_featured_media` uit) | I | tik op elke kleur: actieve slide en `featured_image` gelijk, URL met `?variant=` |
| 19 | "Variant Uitverkocht Of Niet Beschikbaar" in elke kleurtegel | `snippets/product-variant-options.liquid`, `inhuys.css` | T + O | tekst alleen bij echt uitverkochte tegel, gewone schrijfwijze, alleen voor schermlezers |
| 20 | Winkelwagenlade: aantal aanpasbaar, vertrouwensregel, "Afrekenen" | `locales/nl.json`, `assets/inhuys.js` (regel), `inhuys.css` | T + O | plus en min werken, regel zichtbaar, knoptekst "Afrekenen" |
| 21 | Resten: demo-artikelkaarten op /blogs/trends | `templates/blog.json` | T | geen kaart met "MINIMOG" of "De titel van je bericht" |
| 22 | Resten: grijze plaatshouders op de homepage | punt 4; collectietegels tonen pas na publicatie hun beeld (spoor A) | T | "Zo werken we" zonder plaatshouder |
| 23 | Lege h1's op de homepage, één h1 met tekst | al gedaan door spoor A (`slider.liquid`, `header-logo.liquid`) | T | `h1` zonder tekst: 0 |
| 24 | Zwevend "Gratis Adviesgesprek" (Shopify Forms) bedekt koopbalk, lade en onderbalk | `inhuys.css` (stapelvolgorde) | O | pil staat achter koopbalk, lade en onderbalk |
| 25 | Controle: Liquid-fouten, "translation missing", nieuwe consolefouten, elf pagina's | meting | | 0 / 0 / geen nieuwe |

## Ronde 2 (na ronde 1)

| Nr | Punt (bron) | Bestand of onderdeel | Aanpak | Toets |
|---|---|---|---|---|
| 26 | Filters van spoor B: Nederlandse namen, lade op de telefoon met teller en "wis filters", gekozen filters als knoppen, demowaarden weg; icoon `filter` en `sluiten` (D 4) | `sections/main-collection-product-grid`, `snippets/inhuys-filterbalk` (gereserveerd), `locales/nl.json` | O + T | geen Engelse filtertitel; teller telt; gekozen filter is een knop van 44 px |
| 27 | Pop-up "Maak het compleet" van spoor G | `snippets/inhuys-compleet`, uitbreiding winkelwagenlade | O | opent na toevoegen, nooit bij laden; sluit; telefoon: paneel van onderaf |
| 28 | Sjablonen voor pagina's van E: `page.herroepen` met Shopify Forms-blok, beeldplek op pagina's zonder beeld, footer-service met links naar retour-, verzend- en voorwaardenbeleid zodra die bestaan | `templates/page.*.json`, `footer-group.json` | T | pagina toont formulier; beleidslinks geen 404 na publicatie |
| 29 | Contactpagina met iconen telefoon, e-mail, WhatsApp, plaats, klok (D 5) | `templates/page.contact.json` | O + T | vijf regels met icoon, tikbaar |
| 30 | Hoofdbeeld op de telefoon in 4:5 (`mb_background`, D) | `templates/index.json`, `sections/slider.liquid` | T | uitsnede toont de woonkamer, niet het plafond |
| 31 | SEO-verzoeken van F: kopvolgorde (h1 naar h3), FAQPage (vragen als h3), Article-markup, canonical, deelbeeld | `snippets/inhuys-schema.liquid`, sjablonen | T | Rich Results Test zonder fouten; kopniveaus zonder sprong |
| 32 | Huisstijl in elk sjabloon: zoekpagina, lege winkelwagen, 404, accountpagina's | `templates/search.json`, `cart.json`, `404.json`, `customers/*`, `inhuys.css` | O + T | kleuren, EB Garamond en Jost, knoppen in merkbruin op alle vijf |
| 33 | Snelheid: beelden op maat en lui laden, geen verspringende lay-out | `snippets/responsive-image`, `inhuys.css` | T + O | PageSpeed mobiel vóór en na (met F); CLS onder 0,1 |
| 34 | `aria-label="0"` op de winkelwagenknop en andere vaste Engelse labels in de bron aanpassen in plaats van met `inhuys.js` | `snippets/cart.liquid`, `sections/mobile-sticky-bar.liquid`, `sections/slider.liquid` | T | geen vertaling meer nodig in `inhuys.js` |
| 35 | Cookiebanner van Shopify (Klantprivacy) | alleen de eigenaar (Instellingen) | | buiten het thema |

## Stand

Wordt na uitvoering aangevuld onder "Uitkomst" (stap 3).
