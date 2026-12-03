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

## Uitkomst ronde 1 (3 december 2026)

Meting: `data/tmp/c/meet.py` (`meting-voor.json`, `meting-na3.json`), elf testpagina's, voorvertoning met `Shopify.theme.id` 210233098579 gecontroleerd, 2 seconden tussen pagina's. Tekst onder 14 px telt zonder de kleurtegels met bewust verborgen tekst (`font-size: 0`); tikdoelen tellen zonder de visueel verborgen keuzerondjes (1 x 1 px). Alle geüploade bestanden zijn teruggelezen: MD5 gelijk aan de build.

| Nr | Uitkomst | Voor | Na |
|---|---|---|---|
| 1 | gedaan: `inhuys.css` geladen op alle pagina's, geen `!important` | n.v.t. | 11 van 11 pagina's |
| 2 | gedaan: `inhuys-icoon` rendert in de voorvertoning (Liquid werkt; D kon dat niet testen) | geen iconen | 3 iconen bij de koopknop, 3 bij "Waarom InHuys", 4 bij "Zo werken we", 4 in de voet, 3 in de lade |
| 3 | gedaan | levertijd en retour niet bij de koopknop | drie regels direct onder de koopknop; retourlink `/policies/refund-policy` |
| 4 | gedaan | grijze plaatshouders | 0 plaatshouders in "Zo werken we" en "Waarom InHuys" |
| 5 | gedaan: telefoon, e-mail, WhatsApp, plaats met icoon, tikbaar | links 23 px hoog | 54 px hoog (tel:, mailto:, wa.me, kaartlink) |
| 6 | gedaan op de telefoon | 401 tikdoelen onder 44 px | 1 (afbeeldingslink van het showroomblok die pas na het laden van de foto groot is; geen echte afwijking) |
| 6 | desktop (niet het doel van dit spoor) | 252 | 77: topbalk (telefoon, e-mail 23 px), prijsschuif van de filters (spoor B), tekstlinks |
| 7 | gedaan | 67 elementen onder 14 px (merknaam 12 px, aantal in tas 12 px, datum en tags artikel 11 px) | 0 |
| 8 | gedaan | voet en nieuwsbrief 3,96; voorraad 2,76 en 4,22; aantal in tas 4,41 | 0 onder 4,5:1; uitzondering: gedimde uitverkochte kleurtegel (2,25, bewust uitgegrijsd) |
| 9 | gedaan | drie ronde knoppen over de onderkant van de foto | alleen hart, 44 px, rechtsboven (`c-collectie-na-390.png`) |
| 10 | gedaan: tekstlabels Home, Collectie, Winkelwagen, Zoeken (14 px) | alleen iconen, 4 tikdoelen van 40 px | vier labels, elk item minstens 60 px hoog. Gekozen voor labels, niet voor weglaten: de balk is de duim-route naar winkelwagen en zoeken, en de labels maken de iconen eenduidig. WhatsApp (D 6) staat niet in de balk: het Minimog-blok kent die plek niet; staat in de voet |
| 11 | gedaan | "Scroll to Top", "Submit" e.a. | 0 Engelse aria-labels in de pagina |
| 12 | niet te reproduceren; toch verholpen | 0 px verschil op 1280, 1366, 1440, 1920 | 0 px; tooltip begrensd, horizontale overloop geclipt |
| 13 | gedaan | alleen Shop Pay, koopknop verborgen | koopknop in de balk, 44 px hoog, zichtbaar vanaf het eerste scherm (balk op y 790 van 844) |
| 14 | gedaan, doel niet helemaal gehaald | onderkant koopknop Ritz op y 1244 (1,47 schermhoogte) | Ritz 1044, bank Amsterdam 1006, vaas Sen 876 (844 = één scherm). Hoger kan niet zonder de foto of de kleurkeuze te verkleinen; de echte koopknop zit nu in de vaste balk |
| 15 | gedaan via 3 | | zie 3 |
| 16 | gedaan | beschrijving 2 keer | 1 keer (tab Omschrijving) |
| 17 | gedaan | knoppen 32 px | 44 px |
| 18 | werkt al (spoor A); opnieuw gemeten met touch-tik op Ritz | | Oatly: slide 1, `?variant=56126496899411`; Espresso: slide 12, `?variant=56126496964947`; Ivoor: slide 6, `?variant=56126496932179`; alt-tekst van de actieve foto gelijk aan de gekozen kleur |
| 19 | gedaan | in elke tegel, met hoofdletters | alleen bij echt uitverkochte tegel, gewone schrijfwijze; 0 zichtbaar op Ritz |
| 20 | gedaan: aantal was al aanpasbaar | "Uitchecken" | plus en min werken (1, 2, 1), vertrouwensregel van drie regels, "Afrekenen" |
| 21 | gedaan | 4 demokaarten | 0 |
| 22 | gedaan voor "Zo werken we"; collectietegels op de homepage tonen in de voorvertoning nog een grijs vlak zolang de collecties ongepubliceerd zijn (spoor A: `collection-card` valt terug op het collectiebeeld) | | |
| 23 | al gedaan door spoor A | 0 lege h1 | 0 lege h1 (drie kopieën van dezelfde h1 door de kloon van de slider) |
| 24 | gedaan | pil bedekte koopbalk, afrekenknop en onderbalk | pil achter die onderdelen |
| 25 | gedaan | | 0 Liquid-fouten, 0 "translation missing", consolefouten op de elf pagina's: alleen de bestaande `MonorailRequestError` van Shopify op de productpagina's (was er voor ook), geen nieuwe |

Afdrukken (iPhone 390 breed, deviceScaleFactor 2, en desktop 1280) in `analyse/schermafdrukken/2026-12-03/`: `c-product-scherm1-voor|na-390.png`, `c-product-scherm2-voor|na-390.png`, `c-collectie-voor|na-390.png`, `c-collectie-lijst-voor|na-390.png`, `c-voet-voor|na-390.png`, `c-voet-boven-voor|na-390.png`, `c-winkelwagenlade-voor|na-390.png`, `c-home-zowerkenwe-voor|na-390.png`, en 1280: `c-product-scherm1-`, `c-collectie-`, `c-voet-` met `voor|na`.

Open uit ronde 1: de zichtbare tekst "Gratis Adviesgesprek" blijft over het scherm zweven (Shopify Forms, app-embed van de eigenaar); aan de eigenaar om hem in de app te verkleinen of te verbergen op de telefoon. De cookiebanner van Shopify (Klantprivacy) is niet te beïnvloeden vanuit het thema.

## Uitkomst ronde 2 (3 december 2026)

Meting: `data/tmp/c/meet2.py` (zestien pagina's, telefoon 390 en desktop 1280: de elf van ronde 1 plus werkwijze, collectie banken, hub, artikel, contact; `meting2-voor.json`, `meting2-na2.json`), `ld.py` met `jsonld_toets.py` van F, `snelheid.py` (Playwright, 4x CPU, 1,6 Mbit, 150 ms, drie runs, mediaan; `snelheid-voor.json`, `snelheid-na.json`), `koppen.py`. Geüpload en teruggelezen: zie `analyse/07-thema-werkversie.md`, laatste sectie. 0 Liquid-fouten, 0 "translation missing", geen nieuwe consolefouten (alleen de bestaande Monorail op productpagina's), 0 horizontale overloop op alle 32 metingen.

| Punt | Uitkomst | Voor | Na |
|---|---|---|---|
| a h1 homepage | gedaan (`assets/slideshow.js`: lus alleen bij >1 slide) | 3 h1 in de DOM | 1 |
| a h1 `/pages/collecties` | gedaan (`inhuys-pagina` met alleen de kop) | 0 h1 | 1 ("Collecties"); h2 "Collectie" erna, tegels h3 |
| a kopreeks | product: h1, h2, h3 zonder sprong (Andere uitvoeringen, Specificaties, Advies nu h2); collectie: verborgen h2 "Producten in ..." tussen h1 en Filters en kaarten; hub: tegels h2 onder h1. **Open**: blogoverzicht (h1 "Trends", kaarten h3: `blog-template.liquid` niet in de bronmap), filtertitel en `/search` | h1 naar h3 op product en collectie | geen sprong op product, collectie, home, pagina's, artikel |
| a title/meta | 404 "Pagina niet gevonden – InHuys" (29), blog "Inspiratie en woontips – InHuys" (31, omschrijving 126), /collections/all "Alle meubels en decoratie – InHuys" (34), hub "Collecties voor je woonkamer en inrichting – InHuys" (51), omschrijving-terugval voor collecties zonder SEO-veld; og:image `https` | "404 niet gevonden", "Trends", `http:` | zie links |
| b structuur | gedaan: Product (name per offer, gtin als tekst, itemCondition, 3 tot 6 beelden, korte description, hasMerchantReturnPolicy), FAQPage op producten (5 vragen op Bank Amsterdam), Article met dateModified, BreadcrumbList op blog en artikel, openingstijden en priceRange weg. `jsonld_toets.py` op home, drie producten, artikel, collectie, blog, contact: 0 FOUT, 0 "let op" (alleen advies: sameAs, priceValidUntil, shippingDetails). FAQPage op `/pages/veelgestelde-vragen`: code staat, **niet te toetsen** (pagina is concept, 404) | geen FAQ, geen name per offer | zie links |
| c sjablonen | contact (tekst plus tikbare regels met iconen, WhatsApp omdat het nummer in het thema staat), leespagina (Werkwijze, `c2-werkwijze-390.png`), `page.herroepen` (plek voor app-blok; tot dan e-mailverwijzing), collectietekst met "Lees meer" (zes regels), hub met elf tegels 1:1. Tegels: sommige collectiebeelden zijn zelf ruim bijgesneden (spoor D) | contact zonder tekst | zie afdrukken |
| d productpagina | kruimelpad "Home > Stoelen > product" zonder merk, inkortend met "..." op de telefoon; "In winkelwagen" (pagina, balk, kaart, lade: één locale-sleutel); "Inclusief btw"; korte tekst onder de koopknop; galerij begrensd op 84 vw. Koopknop Ritz: onderkant op y 1044 (ronde 1); de echte knop zit in de vaste balk | "Voeg toe aan winkelkar", "Inclusief belasting", "Thuis" | gedaan |
| e lade en balken | `cart.liquid`: aria-label "Winkelwagen" in de bron; slider-labels en "Scroll to Top" waren al of blijven in de bron/JS; **open**: `mobile-sticky-bar.liquid` en `cart-drawer.liquid` (labels, vertrouwensregel) blijven JS en CSS | | |
| f snelheid (telefoon, mediaan van 3) | slideshow zonder dubbele lading (22 beelden, 4 niet lazy; was 6); **niet gedaan**: galerij lazy (`product-media.liquid` niet beschikbaar; de pagina laadt nu al 6 van 40 beelden eager), hCaptcha en Forms (app-embed en nieuwsbrief, niet in het thema), kaart-`sizes` staan al goed | home LCP 3,07 s, CLS 0,0005, 1360 KB, 187 aanvragen; collectie 5,00 s, 0,017, 1547 KB; product 4,28 s, 0,024, 2602 KB | home 2,74 s, 0,0005, 1359 KB; collectie 5,12 s, 0,029, 1623 KB; product 4,22 s, 0,014, 2576 KB. Eerste run met het inkorten via JS gaf CLS 0,186 op de collectie; verholpen door het inkorten in CSS |
| g resten | tikdoelen: topbalk, tekstlinks en tekstlinks in kaartteksten op desktop 44 px; desktop 77 naar 1 op home en 2 per collectiepagina (prijsschuif van B, 296 x 5); telefoon: 1 (afbeeldingslink home). Pil "Gratis Adviesgesprek" blijft: Shopify Forms (shadow DOM), staat achter koopbalk en onderbalk | desktop 252 (ronde 1: 77) | zie links |

Retourtekst "€ 6,95 voor een pakket en € 49 voor een meubel" (RETOUR in `tools/theme_build.py`) staat nog op twee plekken in `templates/product.json`: tab "Levering en retour" en blok "Levering, retour en advies" in de veelgestelde vragen van elk product. De vertrouwensregel, de BreadcrumbList en de Product-markup noemen geen bedragen (alleen 14 dagen en "kosten voor de klant").

Telefoonbeeld `thema/onderdelen/beeld/hoofdbeeld-telefoon-4x5.jpg` (900 x 1125) voor `mb_background` (punt 30): niet ingebouwd. `mb_background` is een beeldkiezer en neemt alleen een bestand uit Shopify Bestanden (`shopify://shop_images/...`), geen thema-asset. Nodig: het beeld in Bestanden zetten (fileCreate of de eigenaar in Inhoud > Bestanden; valt onder regel 2) en dan één regel in `tools/theme_build.py` (`mb_background` in de slide). Als thema-asset kan het ook, maar dan moet `sections/slider.liquid` (35 KB) het beeld via `asset_url` lezen en gaat het beeld als base64 door de sessie; liever Bestanden.

Open voor ronde 3 of de eigenaar: kopreeks blogoverzicht en zoekpagina; `mobile-sticky-bar`, `cart-drawer`, `product-media`, `main-collection-product-grid`, `blog-template` en `product-card-1` in `data/theme-origineel` zetten; filterlade (B) en "Maak het compleet" (G); `/pages/herroepen` heeft het sjabloon pas in Shopify als de pagina suffix `herroepen` krijgt; FAQPage-toets na publicatie van de FAQ-pagina; Rich Results Test op de gepubliceerde pagina's.

## Uitkomst ronde 3 (3 december 2026)

Meting: dezelfde scripts als ronde 2 (`data/tmp/c/meet2.py`, `snelheid.py`, `koppen.py`, `ld.py`) plus `popup.py`, `popup2.py`, `popup4.py` (lade) en `shots3.py` tot `shots5.py` (afdrukken); 2 seconden tussen paginaladingen. Zestien testpagina's, telefoon en desktop: 0 Liquid-fouten, 0 "translation missing", geen nieuwe consolefouten, 0 overloop, 0 elementen onder 14 px (behalve de bewust verborgen kleurtegeltekst), tikdoelen op de telefoon 1 (afbeeldingslink op de homepage), desktop 1 of 2 per pagina (prijsschuif van de filters, 296 x 5).

| Punt | Uitkomst |
|---|---|
| 1 Hub en homepagetegels | gedaan: beeld 1:1 volledig zichtbaar op wit, titel eronder, hele tegel één tikdoel, twee kolommen op de telefoon (172 px), vier op desktop (265 px), `aspect-ratio` vast dus geen verspringen. Kaartstijl 'standard' op de hub. Afdrukken `c3-hub-390.png`, `c3-hub-1280.png`, `c3-home-tegels-390.png`. Sommige collectiebeelden zelf zijn bijgesneden (spoor D). |
| 2 Pop-up "Maak het compleet" | ingebouwd en getest op telefoon, tablet (lade 460 px, drie kaarten van 119 px, geen overloop) en desktop. Vaas Sen (één variant), Ritz (kleurkeuze) en Bank New York middendeel: lade opent, drie suggesties, niet al in de wagen, "Voeg toe" ververst de lade en de suggesties volgen het laatst toegevoegde product, "Kies uitvoering" gaat naar de productpagina, Afrekenen op y 731 tot 776 van 844 (zichtbaar), kaartknoppen 44 px, tekst 14 px, geen netwerkverzoek naar `/products/*.js` voor het openen, wagen leegmaken en aantal wijzigen laten het blok staan, toetsenbord (Tab komt op de knoppen), snel toevoegen vanaf een kaart (desktop) werkt, geen consolefouten. Gevonden en opgelost: `/cart/add.js` met `sections` geeft geen `handle` terug (suggesties bleven bij het vorige product); het blok viel op de telefoon half achter de voet (nu compacter). `cart.items.first` is het nieuwste product (bevestigd). Echte lettertypen (EB Garamond en Jost) zichtbaar in `c3-lade-390.png`. |
| 3 Filterlade | gedaan met de filters die er zijn: Merk en Producttype weg, volgorde Kleur, Materiaal, Prijs, Op voorraad (Kleur en Materiaal verschijnen vanzelf zodra de eigenaar ze aanzet; niet te testen zolang ze er niet zijn), 'Op voorraad' zonder 'Niet op voorraad', gekozen filter als knop van 44 px met kruisje, teller '23 producten', 'Wis alles' 44 px, 'Van ... Tot ...', demowaarden komen niet uit het thema maar uit Search & Discovery (er stond geen Gingham of flannel meer in de lade), knop 'Toon N producten' onderaan op de telefoon. **Open**: de sorteerlijst heeft geen taalkeuze in de bron die ik zag (sorteeropties staan al in het Nederlands); prijsschuif 296 x 5 px (component van B); "Toon N producten" werkt op de teller, niet op een apart telverzoek. Afdrukken `c3-filterlade-390.png`, `c3-filterlade-gekozen-390.png`, `c3-collectie-filter-390.png`. |
| 4 Snelheid | zie tabel hieronder; galerij-lazy geprobeerd en teruggedraaid (LCP +1,9 s), collectie 24 per pagina. |
| 5 Koppen en aria | blogoverzicht: h1 'Inspiratie', h2 (verborgen) 'Artikelen', kaarten h3; zoekpagina: h1, h2 (verborgen) 'Producten', h3. Aria: lade 'Sluiten' en winkelwagenknop 'Winkelwagen' in de bron; `Previous`, `Next` (slider), `product`, `collection`, `wishlist`, `account` (onderbalk) blijven in `assets/inhuys.js` omdat `mobile-sticky-bar.liquid` en `slider.liquid` te veel SVG en JSON bevatten om per bestand door de sessie te halen. |
| 6 Verzoeken van H | op het bord stond nog niets van H voor C. |
| mb_background | niet gelukt: `stagedUploadsCreate` geweigerd door de hook (`INHUYS_GOLIVE=1`); niet op een andere weg geprobeerd. Nodig: het bestand `thema/onderdelen/beeld/hoofdbeeld-telefoon-4x5.jpg` in Shopify Bestanden (eigenaar, Inhoud > Bestanden), daarna zet C de regel `mb_background` in `tools/theme_build.py`. |

Snelheid, telefoon, mediaan van drie runs (LCP, CLS, overdracht, aanvragen):

| Pagina | Voor ronde 2 | Na ronde 2 | Na ronde 3 |
|---|---|---|---|
| Home | 3,07 s, 0,0005, 1360 KB, 187 | 2,74 s, 0,0005, 1359 KB, 187 | 3,46 s, 0,0005, 1359 KB, 189 |
| Collectie banken | 5,00 s, 0,017, 1547 KB, 153 | 5,12 s, 0,029, 1623 KB, 161 | 5,43 s, 0,029, 1599 KB, 161 |
| Product Ritz | 4,28 s, 0,024, 2602 KB, 212 | 4,22 s, 0,014, 2576 KB, 210 | 4,64 s, 0,014, 2581 KB, 215 |

De run-tot-run spreiding is groot (zie F: plus of min 1 s); de pop-up voegt twee aanvragen toe (stijl en script) en de huisstijl-CSS is groter. Doelen van F (LCP 2,5 s, product 1,5 MB, collectie 1,2 MB) niet gehaald. Wat nog kan: een kleinere pagina met minder kaarten (12 per pagina), WebP-bronnen van kleinere beelden bij Orderchamp-imports en het uitstellen van Shopify Forms (app-embed); de galerij-lazy kan alleen als de galerij-JS (`product-media.js`, niet in de bronmap) niet op alle beelden wacht.

## Uitkomst ronde 4 (3 december 2026, bron: testverslag H)

Meting: `data/tmp/c/r4-meet.py` gebruikt de meetfunctie van `tools/site_test.py` zelf (`site_test.JS`) op 18 pagina's, telefoon 390 en desktop 1280 (homepage, /collections, banken, Bank Amsterdam, Ritz, Vaas Sen, inspiratie, /cart, /search?q=bank, privacy, contactgegevens, interieuradvies, artikel travertijn, blogtag, Flitsadvies, Luna Chair, barkrukken, Bank New York); `r4-lade.py` voor de lade na toevoegen; uitkomsten `r4-meet-voor.json` en `r4-meet-na2.json`, 2 s tussen ladingen. Totaal voor naar na: tikdoelen telefoon 38 naar 0 (op 18 pagina's), overloop 6 naar 0, contrast 8 naar 0, Liquid en 'translation missing' 0 en 0, consolefouten (zonder Monorail) 0 en 0, 'winkelmand' 2 naar 0, tekst onder 14 px 0 en 0. Het volledige testscript is niet opnieuw gedraaid (28 minuten, de winkel remde de eerste proef af); de 36 stroomstappen van H zijn niet herhaald behalve de lade.

| Punt | Uitkomst | Voor | Na |
|---|---|---|---|
| 1 Tikdoelen | gedaan. Hamburger: `.m-hamburger-box` 44 x 44 (het icoon blijft op zijn plek), `.m-menu-button` 44 hoog. Lade: sluitknop 44, aantalveld 44 x 44 (`.m-quantity` 148 breed), beeldlink 60 x 60, titellink 44 hoog, naam in 'Maak het compleet' 44 hoog (padding en negatieve marge, indeling gelijk); plus en min waren al 44. De verwijderlink van H (60 x 23) was de beeldlink van het product, niet 'Verwijderen' (die was 72 x 44). Extra gevonden en opgelost: label 'Kleur: Ivoor' (81 x 24, `label.option-label`) op Ritz en Bank New York | hamburger 90 x 28 en 20 x 28 op alle telefoonpagina's; lade: 40 x 40, 20 x 44, 60 x 23, 217 x 24, 118 x 38 | alles minstens 44 x 44; lade: 0 kleine doelen |
| 2 Overloop desktop | gedaan bij de bron: de pijl staat in rust op `right: -80px` (1265 tot 1310 px); `overflow-x: clip` op `.m-product-recommendations`; bij hover staat de pijl binnen beeld (x 1145 tot 1190) | 30 px op Bank Amsterdam, Ritz, Vaas Sen, Flitsadvies, Luna, Bank New York | 0 px |
| 3 Contrast | gedaan: de teksten staan in kleurschema `scheme-09e5b5b4` (zand #dfd5c7), subtext #666666; nu #5a524a | 3,96:1 ('Elke dag help ik mensen', 'Wil je weten hoe ik werk', artikelintro's) | 5,1:1; 0 teksten onder 4,5:1 |
| 4 Koppen | gedaan: h2 in de lege staat van /cart (`sections/cart-template.liquid` uit de kopie gehaald), verborgen h2 'Informatie, service en contact' boven de voet (/policies/contact-information sprong naar de voettitels), sticky-balktitel geen kop (Luna en Flitsadvies, desktop). Privacy had al h2's | h1 naar h3 op /cart, contactgegevens, Luna, Flitsadvies | 0 sprongen op 18 pagina's |
| 5 Titel en omschrijving | gedaan: omschrijving voor /cart (110 tekens), /search (111, de standaard was de winkelomschrijving), beleid (privacy 107, contactgegevens 124, overige beleid terugval met titel); titel blogtag 'Inspiratie – Getagd met ... – InHuys'. **Open**: homepagetitel 'InHuys' (6 tekens) is van de eigenaar; omschrijving van 159 tekens op `bank-new-york` en `draaistoel-atlas` komt uit het productveld (F) | /cart, privacy, contactgegevens zonder omschrijving; blogtag 62 tekens | omschrijving aanwezig; blogtag 50 tekens |
| 6 Kaartbeeld | gedaan: `object-fit: contain` op alle kaartbeelden; Kopie_van_Schetsindeling_meubels.jpg verliest niets meer, vierkante beelden zien er hetzelfde uit | 34% verlies (desktop 33%) op 8 pagina's | 0 kaartbeelden met verlies |
| 7 Winkelwagen | gedaan in `locales/nl.json` (`cart.general.title`: lade en kop van /cart); onderbalk, pagina-titel, aria-labels en lege staat zeiden al Winkelwagen; melding bij te hoog aantal in je-vorm | 'Winkelmand' in lade en h1 van /cart | 0 keer 'winkelmand' in tekst en labels |
| 8 Stromen | stroom-koop: (a) lade-tikdoelen opgelost (punt 1); (b) cookiebanner over de koopknop: de banner is Shopify Klantprivacy (`#shopify-pc__banner`, 450 px op 844 px), niet in het thema, laat ik staan (compact maken van een toestemmingsvenster is aan de eigenaar). stroom-filter: Kleur en Materiaal bestaan niet in Search & Discovery, niets in het thema te herstellen | 2 + 2 meldingen | 0 voor de lade; 3 voor eigenaar |
| 9 Alt | thema-beelden opgelost (via `assets/inhuys.js`: kop van de sectie als alt, anders lege alt met aria-hidden): `Foto_Syl_2.jpg` (home, alt 'Ik ben Sylvana'), `Foto_Syl.jpg` en `Broers_PNG_1_...` (interieuradvies); beeldjes van 'Meer inspiratie' (aria-hidden). **Voor D (productbeelden met lege alt):** `59e38816-608c-4dac-a9a5-11bd25792055_1200x1200_fill.jpg` (kaart op /collections/barkrukken en op bijzettafel-urban-chique, cloud-barstoel-creme, cloud-kitchen-barstoel-creme, kaarsenhouder-kawdera, kaarsenhouder-tame, hanglamp-bamboe-natural, lamp-lume-ridge, vaas-anyar; galerij van keukenbarkruk-japandi-umber-set-van-2 en keukenbarkruk-japandi-set-van-2), `880d3895-ab09-4752-b1c0-c4b1b58b0091`, `c051a44b-4b52-498f-a478-e5504ab36a4f`, `8c9951d9-97b1-456a-b027-5d0fc57f0c8d`, `dc240aa9-52fa-4063-a9d5-a314d4c81e75` (galerij keukenbarkruk-japandi-umber-set-van-2) | 36 meldingen op 19 pagina's | 2 meldingen op 10 pagina's, alleen nog `59e38816-...` (productbeeld; telt op barkrukken in 2 van de 18) |
| 10 Snelheid | één poging, niet doorgevoerd: Swiper 6 `preloadImages: true` (`new Image()` voor elk galerijbeeld, ook bij `loading="lazy"`); de slider wacht niet op de beelden. Uitzetten: Ritz LCP 4264 naar 4388 ms, 2601 naar 2189 KB; Bank Amsterdam 5896 naar 6008 ms; keukenbarkruk 5496 naar 5536 ms (telefoon, mediaan van 3): het grootste beeld komt op elke pagina iets later, dus teruggedraaid (niets geüpload). Details in `analyse/07` | LCP product 4,2 tot 5,9 s | ongewijzigd |

Open voor de eigenaar of andere sporen: homepagetitel (eigenaar), cookiebanner (eigenaar), filters Kleur en Materiaal (eigenaar), productbeelden zonder alt (D), omschrijving 159 tekens (F), de vier 404's op beleid en pagina's die op publicatie wachten (aanvaard).
