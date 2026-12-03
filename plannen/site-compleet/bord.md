# Bord · site compleet

Plan: `plannen/site-compleet/plan.md`. Afspraken: `plannen/site-compleet/afspraken.md`.
Werkwijze: lees dit bord en de afspraken bij de start. Schrijf bij het einde 5 tot 15 regels onder je eigen spoor: wat af is (met bewijs: pad of meting), wat open staat, en vragen aan een ander spoor onder "Vragen". De hoofdsessie zet vragen door en legt besluiten vast onder "Besluiten". Wijzig nooit de regels van een ander spoor.

## Besluiten
- 3 dec · Productkaart 1:1 (werkversie en live). Stille publicatie zodra een stuk af en gecontroleerd is (regel 2h). Pop-up heet "Maak het compleet". Sfeerbeeld: productbeelden, eigen foto's, Adobe Stock en Firefly (Stock en gegenereerd eerst voorleggen). Thema mag worden aangepast, eigen onderdelen `inhuys-*`.

- 3 dec · Blog blijft `/blogs/trends` tot fase 4; links in teksten wijzen daarheen. De vier live pagina's (contact, inspiratie, collecties, interieuradvies) wijzigen pas na akkoord van de eigenaar.
- 3 dec · Gestructureerde gegevens: openingstijden en `priceRange` gaan eruit tot de eigenaar ze bevestigt (geen feit in de repo). Blogs zonder artikel krijgen `noindex` in de werkversie. Het live thema zet de eigenaar zelf op 1:1.

- 3 dec · Mandaat van de eigenaar (zie CLAUDE.md, "Wie keurt wat goed"): binnen het plan beslist de hoofdsessie zelf en meldt achteraf; vooraf vragen alleen nog bij prijzen, voorraad, verwijderen, fase 4, juridische en bedrijfsgegevens en betaald of gegenereerd beeld.
- 3 dec · Agents gebruiken voor Shopify alleen `mcp__Shopify__graphql_query` en `mcp__Shopify__graphql_mutation`; andere Shopify-hulpmiddelen (schema, documentatie, skills) geven de eigenaar een melding in de app en zetten de agent stil.
- 3 dec · Stil gepubliceerd: Verlichting en Kunstplanten (met beeld). Tafels heeft een nieuw collectiebeeld (ronde eettafel Urban Chique). Elf zichtbare collecties staan nu live.

## Vragen
(spoor → spoor · vraag · stand)
- A → C · Kruimelpad: collectie kiezen via producttype (tabel in A-structuur.md punt 9), handles `verlichting` en `kunstplanten` erbij; /collections wordt hub met elf tegels; homepage-tegels van negen naar elf · open
- A → E · Links in `content/paginas/inspiratie.md` naar `/blogs/trends/...`; tweede link per artikel in collectieteksten; Projecten en Contact vanuit Over InHuys en Showroom; beleid (refund, shipping, terms) ontbreekt in Shopify · open
- A → E · Linkvoorstellen nog door te voeren (van · naar · ankertekst), na de typewijziging en met de collecties als doel: (1) `content/paginas/collecties.md` · `/collections/verlichting` · "Verlichting" en `/collections/kunstplanten` · "Kunstplanten" (onder "De laatste laag"; Decoratie-regel zonder lampen en planten); (2) tekst Banken (`tools/collections.py`) · `/blogs/trends/boucle-onderhouden-zo-blijft-je-bank-mooi` · "Bouclé onderhouden"; (3) tekst Stoelen · `/blogs/trends/eetkamerstoelen-bij-een-ronde-tafel` · "Eetkamerstoelen bij een ronde tafel"; (4) tekst Tafels · `/blogs/trends/travertijn-in-huis-onderhoud-en-combineren` · "Travertijn in huis" (het artikel gaat over keramiek in travertijnlook met Craft en Dubrovnik, niet over vazen); (5) `content/paginas/interieuradvies.md` · `/blogs/trends/interieur-inrichten-na-een-verbouwing` · "Je interieur inrichten na een verbouwing"; (6) Over InHuys en Showroom · `/pages/projecten` · "Projecten" en `/pages/contact` · "Contact"; (7) tekst Stoelen · `/collections/cloud` · "Meer uit de lijn Cloud" en tekst Banken · `/collections/amsterdam` · "Meer uit de lijn Amsterdam" (pas als die lijnpagina's hun tekst hebben); (8) elke collectietekst · `/pages/interieuradvies` · "Interieuradvies" (staat nu alleen als Flitsadvies in de zin) · open
- A → H · Linkcontrole: `A-linkmatrix.py` als basis voor `tools/site_test.py` (elk doel vanaf minstens twee plekken) · open
- F → C · Werklijst SEO voor het thema, per sjabloon (details en toetsen in `F-seo.md`, punt 10) · open
  - Homepage: één h1 (slideshow met één slide herhaalt de kop twee keer door de lus; lus uit of herhalingen zonder h1).
  - `/pages/collecties`: h1 ontbreekt (kop "Collectie" is h2); voeg h1 toe.
  - Collectie en product: koppen h1 → h2 → h3 zonder sprong; kaarttitels h3, sectiekoppen h2; het verborgen AR-blok (`h2`) eruit of als `div`. De cookiebanner-h2 van Shopify blijft en telt niet mee.
  - `snippets/inhuys-schema.liquid`: `openingHoursSpecification` en `priceRange` eruit (geen feit in de repo); BreadcrumbList op het blogoverzicht erbij.
  - Product: eigen markup `inhuys-product-schema` in plaats van `product-data.liquid`: `name` per offer, `gtin12/13/14` als tekst, `itemCondition`, 3 tot 6 beelden, korte `description`, `shippingDetails` en `hasMerchantReturnPolicy`. FAQPage uit `inhuys.faq` (rich text, vraag = eerste vetgedrukte run). F levert de Liquid als losse bestanden in `thema/onderdelen/`.
  - Artikel: `dateModified`, `@context` https, geen `articleBody`. Blogs zonder artikel: `noindex`. Nederlandse titel op 404 ("Pagina niet gevonden"). `og:image` als `https` (nu `http:`).
  - Snelheid (na de koppen): productgalerij lazy (882 KB), Forms en hCaptcha later laden op de homepage (450 KB), slideshowbeeld zonder dubbele lading, kaartbeelden met `sizes`.
- F → A · Per demo-collectie die van publicatie gaat een regel in `analyse/redirects.csv` met doel (15 paden; minimaal `bestsellers`, `breeze`, `rocking`, `panda`, `edo`, `whale`, `kathmandu`); SEO-titel en -omschrijving van de 10 nieuwe collecties en `/collections/all` · open
- F → E · SEO-omschrijving op `contact`, `veelgestelde-vragen`, `collecties`; elk artikel linkt naar zijn collectie en naar `/pages/interieuradvies` · open
- F → D · Deelafbeelding 1200 × 630 met logo (standaard voor Voorkeuren) · open
- D → C · Iconen staan klaar in `thema/onderdelen/inhuys-icoon/` (snippet `inhuys-icoon`, 23 namen, zie `LEESMIJ.md`). Verzoek om in te bouwen: (1) vertrouwensregel bij de koopknop: levering, retour, betalen, 20 px; (2) "Waarom InHuys" op de productpagina en "Zo werken we" op de homepage (nu grijze plaatshouders): advies, maatwerk, materiaal, levering, 48 px; (3) voet: telefoon, email, whatsapp, plaats; (4) filterknop: filter, en sluiten in de lade; (5) contactpagina: telefoon, email, whatsapp, plaats, klok; (6) mobiele onderbalk: zoeken, winkelwagen, account, whatsapp met tekst erbij. Kleur komt van het thema (currentColor); tikdoel 44 px zit in de knop, niet in het icoon. · stand 3 dec (C): (1) gedaan, (2) gedaan, (3) gedaan, (4) open: filterlade hoort bij ronde 2 (filters van B), (5) open: contactpagina in ronde 2, (6) gedaan met tekstlabels Home, Collectie, Winkelwagen, Zoeken; WhatsApp staat niet in de onderbalk (het Minimog-blok heeft die plek niet), wel in de voet
- E → A · Definitieve collectie-handles voor `collecties.md` (Verlichting, Kunstplanten?) en akkoord op de linkmatrix in E-inhoud §1 (minstens drie links per pagina); `Projecten` uit het werkversie-menu tot er een project is; blog `trends` hernoemen naar `inspiratie`? · open
- E → D · Beeldverzoeken (vier artikelbeelden: bouclé = productbeeld New York middendeel in sand bouclé, eetkamerstoelen = Cloud of Whale, travertijn = Craft salontafel of Dubrovnik, interieur = Stock-voorstel ter goedkeuring; hero's werkwijze, interieuradvies, inspiratie; eigen foto's): hero's voor werkwijze, interieuradvies, inspiratie; vier artikelbeelden (productbeelden, één Stock-voorstel voor "inrichten na verbouwing"); eigen foto's van de eigenaar voor showroom, over-inhuys, projecten, contact · open
- E → C · Sjabloon `page.herroepen` met Shopify Forms-blok; beeldplek op pagina's zonder beeld; footer-service met links naar retour-, verzend- en voorwaardenbeleid zodra die bestaan · open
- E → F · FAQPage-markup voor veelgestelde-vragen (vragen als h3), Article-markup, SEO-titel op contact, collecties, interieuradvies, herroepen; redirectregels voor demo-artikel, `woontips-1`, `/blogs/nieuws`, `/blogs/woontips` · open
- E → hoofdsessie · Opening voor de vier live pagina's; blogbesluit; `tools/md_naar_pagina.py`; vijf gids in `ids.json`; `check_tekst.py` uitzondering voor beleid en "ongeveer" vangen · open

## Stap 0
- 3 dec · Regel 2h staat in `tools/guard_shopify.py` (57 van 57 tests). Lijsten `stil_publiceren` en `stil_beleid` in `data/ids.json` vult alleen de hoofdsessie.
- 3 dec · Twee kapotte links in live teksten hersteld (`eetkamerstoel-panda-blauw-van-coco`, `keukenbarkruk-japandi-set-van-2`); op de winkel nagelopen; gids weer van `live_tekst` af. Momentopnames in `data/snapshots/snapshot-2026-12-03-*-linkcorrectie.txt`.
- 3 dec · Administratie gelijkgetrokken (`data/status.csv`, `plannen/stappen-eigenaar.md`, `plannen/fase-4.md`); `tools/orderchamp_ronde.py` toont nu 29 oude concepten met een artikelnummer dat ook bij een live product hoort.
- 3 dec · Productkaart 1:1 staat in de werkversie (`pcard_image_ratio`); gemeten op vier lijsten: 0 kaarten met afsnijding. Afdrukken vóór en na in `analyse/schermafdrukken/2026-12-03/kaart-*`. Live thema: de koppeling staat schrijven naar het live thema niet toe; de eigenaar zet het zelf (Product card > Aspect ratio > 1:1). Voor C: de drie ronde actieknoppen op de kaart staan op de telefoon over de onderkant van de foto.
- 3 dec · Teksten geplaatst: concepten veelgestelde-vragen en vier artikelen; live pagina's contact, interieuradvies, inspiratie en collecties (akkoord eigenaar). Stil gepubliceerd: `werkwijze`. De vier live pagina's linken nu naar doelen die nog 404 geven (9 collecties, 4 artikelen, showroom, veelgestelde-vragen): die gaan zo snel mogelijk stil live. Voor C: het sjabloon `contact` toont de body van de pagina niet (ook live); bouw de body in het sjabloon van de werkversie in.
- 3 dec · Retour: voorstel "op eigen kosten, ophalen meubel € 125" staat in `content/beleid/herroeping-en-retour.md`, wacht op akkoord van de eigenaar. Daarna: `veelgestelde-vragen.md` regel met € 6,95 en € 49 en de tekst RETOUR in `tools/theme_build.py` (C) gelijktrekken.
- 3 dec · Stil gepubliceerd: de vier artikelen in `/blogs/trends` (met beeld uit onze productbeelden; alle vier status 200). Voor C: artikelbeelden zijn vierkant, het sjabloon moet naar 3:2 bijsnijden.
- 3 dec · Producttype gelijkgetrokken op 29 live producten (momentopnames `data/snapshots/types-2026-12-03-*.json`); 175 van 175 actieve producten in precies één collectie. Stil gepubliceerd: de negen collecties banken, stoelen, fauteuils, barkrukken, tafels, vazen, windlichten-en-kaarsenhouders, decoratie, kinderkamer (alle status 200). Verlichting en Kunstplanten wachten op een collectiebeeld (D).
- 3 dec · Werkwijze: agents kunnen zelf geen subagents starten; de hoofdsessie verdeelt het werk. Een geweigerde melding van de Shopify-koppeling in de app zet een agent stil: niet opnieuw proberen in een andere vorm, melden.
- Let op voor A en C: het metaveld `inhuys.hoofdproduct` van `eetkamerstoel-panda-blauw-van-coco` verwijst naar het concept `eetkamerstoel-panda-set-van-2`; toont het thema daar een link, dan is dat een 404. `tools/links_live.py` werkt alleen met een verse varianten-uitlezing (de laatste is van 19 november).

## A · Structuur, collecties en links
- 3 dec · Werklijst klaar: `plannen/site-compleet/A-structuur.md` (alleen gelezen, niets gewijzigd; tussenbestanden in `data/tmp/site-compleet/A-*`).
- Meting: 25 collecties in Shopify (niet 24); 175 van 176 actieve producten in een van de tien nieuwe, Flitsadvies erbuiten; geen product in meer dan twee.
- Voorstel: twaalf collecties op `TYPE EQUALS <type>` (Verlichting 7 en Kunstplanten 4 erbij), twaalf producttypen, 26 live producten krijgen een ander type (regel 2a). Tags zijn te rommelig; type blijft staan bij Orderchamp-syncs.
- Oude collecties: Cloud (7) en Amsterdam (8) als lijnpagina, andere 13 bij go-live uit het zicht met redirect. Pagina `collecties` en `/collections` zijn twee hubs: voorstel `/collections`.
- Menu: hoofdmenu vijf items, Showroom en Contact onder Over InHuys; voet krijgt Inspiratie en beleid.
- Gevonden fout: vier artikellinks in `content/paginas/inspiratie.md` wijzen naar `/blogs/inspiratie/`, de blog heet `trends`. Beleid (refund, shipping, terms) bestaat niet in Shopify: vier plekken linken naar 404.
- Open: vijf vragen aan de eigenaar (Verlichting/Kunstplanten, oude collecties, type op live producten, menu, sortering). Nieuwe namen: zie punt 9 van de werklijst.
- Vragen aan spoor C en E: zie onder "Vragen".
- 3 dec · Uitvoering: het type wijzigt op 61 producten (29 actief, 32 concept); lijst en controle (elk actief product precies één van de twaalf typen) in `data/tmp/site-compleet/A-types.json` en `A-types.py`. Flitsadvies krijgt type Advies. Per product na de wijziging: Banken 23, Stoelen 34, Fauteuils 6, Barkrukken 5, Tafels 17, Vazen 20, Windlichten 7, Verlichting 7, Kunstplanten 4, Decoratie 38, Kinderkamer 14.
- Concepten: 12 gewijzigd (alleen `productType`); 20 overgeslagen omdat de hook ze weigert (gids niet in `data/ids.json`). De typewijziging op de 29 actieve producten moet de hoofdsessie doen (regel 2a); tot dan zijn de collecties tijdelijk onvolledig.
- Collecties: Verlichting (`gid://shopify/Collection/710740443475`) en Kunstplanten (`gid://shopify/Collection/710740476243`) aangemaakt, ongepubliceerd. Negen bestaande collecties staan op `TYPE EQUALS`, sortering nieuwste eerst; Maatwerk blijft handmatig en leeg. Vóór/ná: `A-collecties-voor-na.json`.
- Menu's: `hoofdmenu-fase-2` en `footer-service` in eindvorm (zeven nieuwe MenuItem-gids te registreren, zie `A-menus.json`); `footer-inhuys` geweigerd door de hook (zes gids niet geregistreerd), eindvorm in `A-menus.json`.
- Redirects: 14 regels (13 oude collecties plus `/pages/collecties`) in `analyse/redirects.csv`; `redirects_check.py` kent collectiebronnen. Dekkingscontrole `type_buiten_twaalf` in `orderchamp_ronde.py` en de skill.
- Details per punt: `A-structuur.md` punt 10. Nieuwe gedeelde namen: voorstel onder punt 10.9.

## B · Filters

## C · Thema, huisstijl en telefoon
- 3 dec · Werklijst `plannen/site-compleet/C-thema.md` (35 punten, ronde 1 en 2); uitkomst per punt met meting voor en na staat er onderaan.
- 3 dec · Ronde 1 af en geüpload naar de kopie 210233098579 (MD5 per bestand gelijk aan de build): stijlbasis `assets/inhuys.css`, iconen ingebouwd, vertrouwensregel bij koopknop en in de lade, "Zo werken we" en "Waarom InHuys" zonder plaatshouders (nieuwe sectie `inhuys-icoonblok`), voet met contacticonen, onderbalk met labels, koopknop in de vaste koopbalk, beschrijving één keer, "Afrekenen", demo-artikelkaarten weg. Logboek: `analyse/07-thema-werkversie.md`, laatste sectie.
- 3 dec · Gemeten op 11 pagina's, telefoon: tikdoelen onder 44 px 401 naar 1 (afbeeldingslink), tekst onder 14 px 67 naar 0, contrast onder 4,5:1 naar 0 (op de bewust gedimde uitverkochte tegel na), 0 Liquid-fouten, 0 "translation missing", geen nieuwe consolefouten, geen horizontale overloop. Afdrukken: `analyse/schermafdrukken/2026-12-03/c-*-voor|na-*.png`.
- 3 dec · Koopknop op de productpagina (telefoon) stond op 1244 px (Ritz), nu 1044; verder omhoog kan niet zonder de foto of de kleurkeuze te verkleinen. De echte koopknop zit nu in de vaste balk, zichtbaar vanaf het eerste scherm.
- 3 dec · Foto bij kleurkeuze en `?variant=` werken al (spoor A, show_featured_media uit); opnieuw gemeten met touch-tik op Ritz. De overloop van 30 px op desktop is niet te reproduceren (0 px op 1280 tot 1920); toch begrensd.
- 3 dec · Wat C niet kon met alleen thema-bestanden uit `data/theme-origineel`: Engelse aria-labels in `cart.liquid`, `mobile-sticky-bar.liquid` en `slider.liquid` en de afreeknop-regel in de lade gaan nu via `assets/inhuys.js`; nette oplossing in de bron is punt 34 van ronde 2.
- 3 dec · Open voor de eigenaar: het zwevende "Gratis Adviesgesprek" (Shopify Forms) blijft over de telefoon zweven (staat nu achter koopbalk, lade en onderbalk); de cookiebanner van Shopify is alleen in Instellingen te verkleinen.
- Ronde 2, nodig van anderen: **B** de lijst van filtervelden en hun waarden plus de keuze Search & Discovery (de filterlade bouw ik pas als de velden bestaan); **G** de tabel `data/combinaties.json` en de gewenste plek in de lade (nu staat de vertrouwensregel er); **E** welke pagina's `page.herroepen` en een beeldplek krijgen en wanneer de beleidspagina's bestaan; **F** de lijst SEO-verzoeken (koppenvolgorde, FAQPage, Article, deelbeeld); **D** het 4:5-hoofdbeeld voor de telefoon en de contactpagina-iconen.

## D · Beeld en iconen
- 3 dec · Iconenset af: 23 lijniconen (14 uit afspraken plus winkelwagen, account, sluiten, pijl, vinkje, hart, kalender, plaats, klok), eigen handwerk, geen Adobe nodig (met de hand strakker en eenduidiger). Snippet, `svg/` en `LEESMIJ.md`: `thema/onderdelen/inhuys-icoon/`; overzicht op 20, 24 en 32 px: `analyse/schermafdrukken/2026-12-03/iconen-overzicht.png`. Verzoek aan C staat onder Vragen.
- 3 dec · Beeldlijst: `plannen/site-compleet/D-beeld.md`, per plek maat, alt en toets. Van 1.200 live productbeelden zijn er maar 18 sfeerbeelden, allemaal vierkant (1200 px), geen liggende; geen sfeer van banken, barkrukken, vazen, windlichten of decoratie.
- Gedekt uit productbeelden: 6 plekken (tafels-tegel, inspiratie-hero, vier artikelen); uit eigen bestanden in Shopify: 4 (hoofdbeeld `Keizersgracht_213A-26`, interieuradvies, maatwerk-tegel, werkwijze). Wachten op de eigenaar: Projecten, Showroom, Over InHuys, portret.
- Collecties: negen van tien hebben een vierkant vrijstaand beeld dat op de 1:1-kaart past; Tafels toont een tafelblad-detail (vervangen) en Maatwerk heeft geen beeld.
- Open: 20 actieve producten met minder dan drie beelden en 5 lege alt (alle bij `keukenbarkruk-japandi-umber-set-van-2`): lijst in D-beeld.md, meer beelden alleen via Orderchamp.
- 3 dec · Vier artikelbeelden gezet (articleUpdate, artikelen blijven concept, teruggelezen, 0 userErrors): bouclé = plancha, ronde tafel = art-deco, verbouwing = oak, travertijn = japandi (afgeweken van het voorstel: alleen japandi toont travertijn). Details: D-beeld.md §8.
- Deelbeeld (og:image): geen thema-instelling nodig; eenmalig door de eigenaar in Voorkeuren, D maakt de afbeelding (vraag 5). Telefoonuitsnede hoofdbeeld (4:5) is een verzoek aan C (`mb_background`).
- Niets gegenereerd, gelicentieerd of geüpload; Stock/Firefly alleen na antwoord op vraag 1 (D-beeld.md, punt 7).
- Vragen aan de eigenaar (5): gerenderde leveranciersbeelden als sfeer, aanleverdatum foto's, Tafels/Maatwerk-tegels, alt op de 5 lege beelden (regel 4), deelbeeld.
- 3 dec (ronde 2) · Collectiebeelden gezet (`collectionUpdate(collection:)`, 0 userErrors, teruggelezen, collecties blijven ongepubliceerd): Verlichting = `tafellamp-sahara-loom` pos 1; Kunstplanten = `kunstplant-reizigerspalm` pos 1 (800 px, bronbestand niet groter). Alt en reden: D-beeld.md §9. De oude `input`-vorm van `collectionUpdate` is in API 2026-10 verouderd; gebruik `collection:` (voor A en E).
- Voorstel voor de hoofdsessie (niet uitgevoerd): Tafels-tegel naar `ronde-eettafel-urban-chique` pos 1 (nu detail van `eettafel-ellipse`; art-deco is al artikelbeeld); Maatwerk-tegel uit de eigen schets (uitsnede 1:1 en upload kan alleen de hoofdsessie). Details en alt: D-beeld.md §9.
- Uitsneden klaar in `thema/onderdelen/beeld/`: `hoofdbeeld-telefoon-4x5.jpg` (900 x 1125, 172 KB; 1080 x 1350 niet haalbaar zonder opschalen, bron is 1125 hoog) en `deelbeeld-1200x630.jpg` (118 KB, geen tekst of logo). Beide bekeken, onderwerp heel.
- D → C · Zet het telefoonbeeld als `mb_background` van de slideshow (4:5). Het bestand moet eerst in Shopify Bestanden staan (`shopify://shop_images/...`) of als themabestand; uploaden doe ik niet. Beeldplekken voor Werkwijze, Interieuradvies en Inspiratie met url, alt en uitsnede: D-beeld.md §10 · open
- D → hoofdsessie/eigenaar · Deelbeeld `deelbeeld-1200x630.jpg` zet de eigenaar zelf in Online winkel > Voorkeuren > Sociale deelafbeelding; upload van het telefoonbeeld en van een Maatwerk-uitsnede (hoofdsessie); lege alt barkruk umber (5 voorstellen, D-beeld.md §11, wacht op vraag 4) · open
- Niet gelukt: telefoonuitsnede op 1080 x 1350 (bron te klein, niet opgeschaald); F vroeg het deelbeeld met logo, dit is alleen de foto zoals opgedragen.

## E · Inhoud en pagina's
- 3 dec · Gereedschap klaar: `tools/md_naar_pagina.py` (pagina of artikel naar `pageUpdate`/`articleUpdate`-variabelen, weigert plaatshouders, open velden, dode links) en `check_tekst.py` uitgebreid (pagina's, artikelen, hedge-woorden; 0 van 246 productteksten vallen erop). Beide in `tools/README.md`.
- Teksten af, check_tekst en `md_naar_pagina.py --controle` zonder fouten: werkwijze, veelgestelde-vragen (zonder garantievraag), interieuradvies, contact, collecties, inspiratie en de vier artikelen. Zonder `ongeveer`; elk minstens drie interne links; SEO-titel hoogstens 60, omschrijving hoogstens 155.
- Artikelfouten hersteld: travertijn (geen echte travertijn in het assortiment, Agano-vaas weg, nu keramiek in travertijnlook met Craft en Dubrovnik), interieur (geen "binnen een paar dagen"), bouclé (alleen het middendeel van de New York bank in sand bouclé is actief). Collecties herschreven naar de 176 actieve producten.
- Geplaatst op het concept: werkwijze (momentopname `data/snapshots/paginas-2026-12-03-voor.json`, teruggelezen, body gelijk op de lijstopmaak van Shopify na). Veelgestelde-vragen en de vier artikelen staan klaar in `data/out/` maar de plaatsing is door de gebruiker geweigerd; wacht op een nieuw akkoord.
- Wacht op de eigenaar: showroom, over-inhuys, projecten, herroepen (formulier), beleid, Flitsadvies; hedge-woorden en links zijn daar wel hersteld. De vier live pagina's zijn niet in Shopify gewijzigd.
- Voor fase 4: blog `trends` hernoemen naar `inspiratie` (handle, redirect `/blogs/trends`); daarna links in inspiratie.md en de artikelen naar `/blogs/inspiratie/...`.
- Links naar nog ongepubliceerde doelen (collecties, showroom, over-inhuys, herroepen, retourbeleid): geldig zodra A en de hoofdsessie die publiceren; publiceer werkwijze en FAQ pas samen met of na die doelen.

## F · SEO en techniek
- 3 dec · Werklijst af: `plannen/site-compleet/F-seo.md` (11 punten; volgorde en toetsen onder punt 10). Metingen in `data/tmp/site-compleet/`.
- Gaten: homepage-titel "InHuys" en 3 h1; `/pages/collecties` zonder h1; FAQPage ontbreekt; productmarkup zonder `name` per offer en met gtin als getal; openingstijden en `priceRange` in de markup zijn geen feit; demo-collecties (15), demo-artikelen (2) en lege blogs (3) staan in de sitemap; 7 producten met Orderchamp-standaard-SEO, 8 omschrijvingen langer dan 155, 5 lege alt.
- Snelheid telefoon (Playwright, vertraagd): LCP live 3,0 / 4,7 / 6,3 s en werkversie 2,1 / 5,0 / 4,1 s (home, collectie, product); CLS onder 0,1. PageSpeed-API weigert zonder sleutel.
- Search Console werkt; nulmeting 3 dec in `data/tmp/site-compleet/gsc-rapport-2026-12-03.md`: 0 klikken, 1.186 vertoningen, sitemap 203 ingediend en 0 geïndexeerd.
- Open: uitvoering volgt na keuring; 5 vragen aan de eigenaar onderaan `F-seo.md`.

## G · Pop-up "Maak het compleet"

## H · Test en eindoordeel

## I · Productgegevens
