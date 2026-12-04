# Thema-werkversie · wijzigingslogboek (fase 2, stap 3)

Datum: 26 oktober 2026 · Status: **werkversie, niet gepubliceerd**. Het live thema (Minimog 5.7.0, ID 200751743315) is niet aangeraakt.

| Onderdeel | Waarde |
|---|---|
| Thema-kopie | `InHuys · fase 2 werkversie (niet publiceren)` · `gid://shopify/OnlineStoreTheme/210233098579` · rol UNPUBLISHED |
| Voorvertoning | `https://www.in-huys.nl/?preview_theme_id=210233098579` (alleen ingelogd als eigenaar; conceptpagina's en conceptproducten geven in de voorvertoning een 404 tot ze gepubliceerd zijn) |
| Gekoppeld menu | `hoofdmenu-fase-2` (345749160275), `footer-inhuys` (345749225811), `footer-service` (345749258579); het live hoofdmenu is ongewijzigd |
| Generator | scratchpad `scripts/theme_build.py`; elk bestand is als geheel opnieuw gegenereerd uit het live bestand plus de wijzigingen hieronder, JSON-gevalideerd vóór `themeFilesUpsert` |
| Publiceren | Pas na een aparte 'publiceer'-opdracht van de eigenaar (`themePublish` is in fase 2 niet gebruikt) |

## Doorgevoerde huisstijl (goedgekeurd 26 oktober 2026)

| Sectie huisstijlvoorstel | Waar in het thema | Status |
|---|---|---|
| 0 Opruimen | header-group, footer-group, product.json, page.contact/collecties/inspiratie, settings_data | Gedaan |
| 1 Positionering en homepage-volgorde | index.json, hoofdmenu-fase-2 | Gedaan; projectenblok met plaatshouders tot er foto's zijn |
| 2 Naam en tagline `InHuys · ontwerp, advies en inrichting` | topbalk, footer, homepage-titel, LocalBusiness-markup | Gedaan |
| 3 Kleur | settings_data (kleurschema's) | Gedaan |
| 4 Typografie | settings_data: koppen EB Garamond 500, lopende tekst Jost, regelafstand 1,6 | Gedaan; zie opmerking lettertype |
| 5 Beeld | logo 150 px desktop; AI-kamerpreview blijft, gelabeld | Gedaan |
| 6 Assortimentslagen | collectie-per-categorie op homepage en collecties-pagina | Gedaan, gekoppeld aan de tien conceptcollecties |
| 7 Vertrouwen | footer met bedrijfsgegevens; snippet inhuys-schema (LocalBusiness, WebSite, BreadcrumbList) | Gedaan |
| 8 Tone of voice | alle thematekst in je-vorm, Nederlands, zonder kortingstaal | Gedaan |

## Wijzigingen per bestand (voor → na)

| Bestand | Wijziging |
|---|---|
| `config/settings_data.json` | Kleurschema's: gebroken wit #faf8f5 als achtergrond, zand #dfd5c7 als tweede vlak en footer, knop #695b4d (hover #4f4338), geen kortingsrood (actieprijs = tekstkleur), badges in merkbruin. |
| `config/settings_data.json` | Koppen: EB Garamond 500 uit de Shopify-fontbibliotheek (ebgaramond_n5) in plaats van de eigen Jost-upload; basisgrootte koppen 40 px. Lopende tekst en knoppen blijven Jost. |
| `config/settings_data.json` | Placeholder-sociallinks en neplabels verwijderd (WhatsApp blijft); telefoonnummer en e-mail ingevuld; cookiebanner licht en in het Nederlands. |
| `sections/header-group.json` | Aankondigingsbalk uit (tekst alvast Nederlands); topbalk toont de tagline en de showroom in plaats van 'Open Doors To A World Of Fashion'; logo 150 px; nieuw hoofdmenu 'hoofdmenu-fase-2'. |
| `sections/footer-group.json` | Footer: Nederlandse koppen, nieuwsbrief zonder kortingsbelofte, menu's 'InHuys' en 'Service', showroomadres en bedrijfsgegevens, betaaliconen aan, copyright met tagline. |
| `templates/index.json` | Homepage in de goedgekeurde volgorde: één slide met projectbeeld en twee knoppen; werkwijze in vier stappen; projectenblok met plaatshouders; collectie in negen categorietegels gekoppeld aan de nieuwe collecties; 'Ontwerp dat past' vertaald; Sylvana in je-vorm met link naar Over InHuys; showroomblok; inspiratie (blog Trends) ingeschakeld; adviesformulier als afsluiter. Verwijderd: 'New Arrivals'-slides, 'The Coastal Edition', productbundels, merkenlijst. |
| `templates/product.json` | Productpagina: labels in het Nederlands ('Maat', 'Op bestelling', 'Verwachte levering', verzendtekst zonder dollars); korte omschrijving onder de titel (metaveld descriptor.short_description); specificatietabel en 'Advies van InHuys' uit de inhuys-metavelden; FAQ-sectie ingeschakeld met productvragen uit metaveld inhuys.faq; 'Why Minimog?' vervangen door drie echte beloftes; 'Recently Viewed Products' → 'Recent bekeken'. |
| `templates/page.contact.json` | Contactpagina: Nederlandse introductie, telefoonveld aan, blokken met showroomadres en contactgegevens. |
| `templates/page.collecties.json` | Collecties-pagina: vier 'Example collection title'-tegels vervangen door de tien categoriecollecties; blok met de plaatshoudertekst 'lijst met collecties' uitgeschakeld. |
| `templates/page.inspiratie.json` | Inspiratie-pagina: ontbrekend woord in de introzin hersteld, knop 'View More' → 'Meer artikelen', artikelen uit blog Trends. Paginasectie 'main' weer aan: de paginatitel is de enige h1 en `page.content` staat boven het artikeloverzicht; de hero (letterlijke tekst `{{ page.content }}`, titel leeg) en de losse breadcrumb (zit al in de paginasectie) staan uit. De tekst komt later uit `content/paginas/inspiratie.md` op de Shopify-pagina. Toets 23 november 2026 (Playwright, voorvertoning, `Shopify.theme.id` 210233098579): één h1 'Inspiratie', `.m-page-content` aanwezig, blog-artikelen zichtbaar, geen lege thema-sectie (alleen de bestaande mobile-sticky-bar), geen `{{` in de tekst; consolefouten alleen van shop.app (CSP-frame) en een 403, niet van het thema. |
| `templates/page.interieuradvies.json` | Interieuradvies: dienstkaarten herschreven (3D-ontwerp met vanaf-prijs, Flitsadvies gratis), knoppen linken naar het aanvraagformulier op dezelfde pagina in plaats van naar de pagina zelf; 'Shop now' → 'Plan een Flitsadvies'. De paginatekst zelf (live) is niet gewijzigd. |
| `layout/theme.liquid` | Viewport-meta zonder zoomblokkade (toegankelijkheidsfout uit PageSpeed); snippet 'inhuys-schema' gerenderd in de head. |
| `snippets/inhuys-schema.liquid` | Nieuw: LocalBusiness-markup (naam, tagline als alternateName, adres showroom, telefoon, werkgebied), WebSite met SearchAction en BreadcrumbList voor product-, collectie-, pagina- en artikelpagina's. |

## Aanvulling 26 oktober 2026 (besluiten eigenaar)

| Bestand | Wijziging |
|---|---|
| `templates/page.interieuradvies.json` | Kaart 3D-interieurontwerp: "Prijs op aanvraag; het bedrag verrekenen we bij aankoop van de inrichting via InHuys." in plaats van de plaatshouder voor de vanaf-prijs |
| `sections/footer-group.json` | Showroomblok: regel "InHuys is een handelsnaam van Kluster" boven KvK en btw |
| `snippets/inhuys-schema.liquid` | LocalBusiness: `legalName` Kluster, `vatID`, KvK als `identifier`; openingstijden "alleen op afspraak, ook 's avonds; zaterdag in overleg" |

## Aanvulling 19 november 2026

| Bestand | Wijziging |
|---|---|
| `templates/product.json` | Nieuw blok 'Andere uitvoeringen' onder de korte omschrijving: leest `inhuys.hoofdproduct` en toont "Onderdeel van <titel>" met link, alleen als het hoofdproduct gepubliceerd en beschikbaar is; canonical ongewijzigd |

## Aanvulling 23 november 2026 (fase B, B1 t/m B7; alleen gebouwd, nog niet geüpload)

| Bestand | Wijziging |
|---|---|
| `config/settings_data.json` | B5: zoeksuggesties 'T-Shirt, Blue, Jacket' vervangen door Nederlandse categorieen (Eetkamerstoel, Bank, Fauteuil, Eettafel, Vaas). |
| `sections/footer-group.json` | B5: leeftijdscheck (age-verifier-popup, Engelse tekst 'Confirm your age') uit de footer-groep verwijderd. |
| `templates/index.json` | B5: projectenblok met plaatshouders ('[Project 1 · plaats]') uitgeschakeld (disabled) tot er echte projecten en foto's zijn; sectie blijft staan zodat de eigenaar hem later aanzet. |
| `templates/product.json` | B4: leverdatumblok ('Verwachte levering' met vaste 14 dagen en berekende datum) vervangen door blok 'levertijd_inhuys': toont 'Levertijd: <tekst>' uit het productmetaveld inhuys.levertijd en niets als dat leeg is; geen berekende datum. De rij 'Levertijd' is uit de specificatietabel gehaald om dubbel tonen te voorkomen. |
| `templates/product.json` | B6: tab 'Levering en retour' en FAQ 'Levering, retour en advies' gelijkgetrokken: 14 dagen bedenktijd na ontvangst, retourkosten voor de klant (pakket € 6,95, meubel € 49), maatwerk uitgezonderd, link naar /policies/refund-policy; geen 'in originele staat'; geen 'wettelijke termijn' meer zonder getal. |
| `layout/theme.liquid` | B7: noindex voor winkelwagen en zoeken (meta robots noindex als template 'cart' of 'search' bevat); zoeken en cart blijven bereikbaar, maar komen niet in de index. |
| `sections/image-with-text-2.liquid` | B7: de titel van de hero is nu een <h1> in plaats van <h2> (zelfde klassen, dus zelfde opmaak). Dit geeft /pages/interieuradvies ('Interieuradvies') en /pages/inspiratie een H1; op beide pagina's is de 'main'-paginasectie uitgeschakeld en staat er maar één hero aan. Er is geen page.json of andere hero-gebruiker in de kopie. |
| `templates/collection.json` | B3: merkenslider (sectie brands-list met mooisa, jesper-home en 28 andere kapotte links) verwijderd; B5: 'Recently Viewed Products' wordt 'Recent bekeken'. |
| `templates/collection.merk-collectie.json` | B5: 'Recently Viewed Products' wordt 'Recent bekeken'. |
| `sections/header.liquid` | B2: Minimog-blokken Organization (met sameAs vol lege social-links) en WebSite uit de header verwijderd; alleen snippet inhuys-schema levert nog Organization/LocalBusiness en WebSite. |
| `locales/nl.json` | B5: winkelwagenlade-knop 'Redden' (letterlijke vertaling van 'Save') wordt 'Opslaan'. |
| `snippets/inhuys-schema.liquid` | B1: breadcrumb-JSON geldig gemaakt: de titels gaan eerst door de json-filter in een eigen variabele (t_product, t_collection, t_page, t_blog, t_article) en worden daarna aan de string toegevoegd; product-URL in de kruimel is altijd /products/<handle>. Geldt voor product, collectie, pagina en artikel. |
| `snippets/inhuys-schema.liquid` | B2: een Organization-blok (type Organization + LocalBusiness) en een WebSite-blok; geen sameAs, want er zijn nog geen echte profielen (toevoegen zodra die er zijn). |

Nog te doen buiten het thema, voor de eigenaar of de pagina-inhoud:

- **Homepage-titel en -omschrijving (B7).** Het thema neemt ze uit Online Store, Voorkeuren; ze staan niet in `templates/index.json` of de config. Voorstel titel (51 tekens): `InHuys · interieuradvies en inrichting in Amsterdam`; omschrijving (136 tekens): `Gratis Flitsadvies en 3D-interieurontwerp voor je verbouwing. Meubels en decoratie bekijk je in onze showroom in Purmerend, op afspraak.`
- **H1 op /pages/interieuradvies (B7).** Opgelost in het thema (hero-titel `Interieuradvies` is nu een H1); de pagina-inhoud hoeft niet te wijzigen.
- **Retourtekst op de pagina Veelgestelde vragen.** Aangepast op 23 november 2026 in `content/paginas/veelgestelde-vragen.md` (r. 41): veertien dagen bedenktijd, retourkosten voor de klant (pakket € 6,95, meubel € 49), geen eis "in originele staat", link naar `/policies/refund-policy`. Als `pageUpdate` (alleen body) op `gid://shopify/Page/185596477779` gezet; de pagina is niet gepubliceerd.
- **Breadcrumb op pagina en artikel (B1).** De kopie bevat geen `templates/page.json` en geen artikelsectie; de snippet bedient beide pagina-typen met de gerepareerde JSON, maar de eigen JSON-LD van de artikelsectie (`Article`) kon niet worden nagekeken.
- **sameAs (B2).** Weggelaten; toevoegen zodra er echte profielen zijn.
- **B4.** Het blok toont alleen iets als het metaveld `inhuys.levertijd` per product gevuld is; de eigenaar moet de waarden per merk bevestigen.
- **Upload.** Nieuwe of gewijzigde bestanden voor `themeFilesUpsert`: zie `data/out/theme-vars-4.json` (nieuw) en de bestaande batches 1 tot en met 3.

## Opmerkingen

- **Lettertype koppen.** Het voorstel noemde Cormorant Garamond als eerste keus. Die familie is niet als Shopify-fonthandle te verifiëren vanuit deze omgeving; EB Garamond (`ebgaramond_n5`, gewicht 500) staat wel in de Shopify-bibliotheek en is in de kopie ingesteld. Wil je Cormorant Garamond, dan is dat in de thema-editor een keuze van één klik onder Thema-instellingen → Typografie.
- **Plaatshouders.** Vervallen op 26 oktober 2026: het 3D-ontwerp staat op "prijs op aanvraag" tot de eigenaar de vanaf-prijs doorgeeft, en de showroom is alleen op afspraak.
- **Productpagina.** Het blok met specificaties leest de metavelden `inhuys.*` (afmetingen, zithoogte, zitdiepte, gewicht, materiaal frame, materiaal bekleding, kleur en afwerking, set-inhoud, onderhoud, herkomst, levertijd, garantie) en toont alleen gevulde rijen; 'Advies van InHuys' en de product-FAQ komen uit `inhuys.advies` en `inhuys.faq`. De korte zin onder de titel komt uit `descriptor.short_description`.
- **Controle.** Alle `themeFilesUpsert`-aanroepen gaven geen `userErrors`; de kopie heeft rol UNPUBLISHED; het live thema heeft dezelfde `updatedAt` als in de momentopname vóór fase 2 (zie `analyse/04-voorstel-fase-2.md`, statusblok).

- **Kaarten Interieuradvies en merkcollectie (23 november 2026).** `templates/page.interieuradvies.json`: het veld `button_link` staat niet in het schema van `text_card_with_image` (alleen `link`); beide kaarten (3D-ontwerp, Flitsadvies) gebruiken nu `link` naar `/pages/interieuradvies#shopify-section-17709804707992f0a4` (het formulier). `templates/collection.merk-collectie.json`: bannerblok "SALE UP TO 25% OFF" verwijderd. Beide bestanden met `themeFilesUpsert` naar de kopie (rol voor en na UNPUBLISHED, geen `userErrors`) en teruggelezen; de `link`-waarden staan erin.

- **Uitvoeringen per modelgroep (23 november 2026).** Nieuw snippet `snippets/inhuys-uitvoeringen.liquid` met een vaste lijst modelgroepen in Liquid (geen metavelden), gerenderd door het blok `uitvoeringen_inhuys` in `templates/product.json` (de oude regel 'Onderdeel van <hoofdproduct>' blijft eronder staan). Kleuren blijven varianten; andere opstellingen of maten zijn knoppen naar `/products/<handle>`. De knop van het huidige product is gevuld; andere knoppen verschijnen alleen als `all_products[handle]` bestaat en `available` is; de rij verschijnt bij minstens twee knoppen. Groepen (alleen ACTIEVE producten):
  - Bank Londen: `bank-londen` (3-zits, vooraan), `bank-londen-3-zits-ottoman-umber` (3-zits met ottoman), `bank-londen-6-zits-tan` (6-zits), `bank-londen-6-zits-ottoman` (6-zits met ottoman)
  - Bank New York: `bank-new-york` (2,5-zits lounge), `bank-new-york-4-zits-lounge-beige`, `bank-new-york-4-zits-lounge-coco`
  - Cloud: `cloud-kitchen-barstoel-creme` (Keukenbarkruk), `cloud-barstoel-creme` (Barkruk), `cloud-stoel-creme-set-van-2` (Eetkamerstoel)
  - Japandi: `eetkamerstoel-japandi` (Eetkamerstoel), `barkruk-japandi-tan-set-van-2` (Barkruk tan), `keukenbarkruk-japandi-set-van-2` (Keukenbarkruk okura), `keukenbarkruk-japandi-umber-set-van-2` (Keukenbarkruk umber); Sake, Osaka en Fuji zijn eigen modellen en staan niet in een groep
  - Ritz (30 november): `eetkamerstoel-ritz` (Zonder armleuningen), `eetkamerstoel-ritz-met-armleuningen` (Met armleuningen)
  - Bistrotafel rond en vierkant (30 november): `bistrotafel-rond`/`-vierkant` (Eethoogte), `-keuken` (Keukenhoogte), `-bar` (Barhoogte); verschijnen pas als de producten actief zijn
  - Jumpspot: `springplek-binnen`, `jumpspot-buiten`, `hoes-jumpspot-binnen`, `hoes-jumpspot-buiten`
  - Glijbanen: `holzrutsche-binnen` (binnen), `glijbaan-white-dolphin` (buiten)
  - Octo-kettingen: `octo-ketting-zwart-wit-s` (Maat S), `octo-ketting-black-tiger` (Maat L)
  - Schelpenkettingen: `schelpenketting-j63`, `-j69`, `-j47`, `-j65`, `-j66`, `-j37`, `-h1` (label = code)
  Avena, Mera en Nox zijn aparte modellen en staan er niet in. Groep wijzigen: `UITV_GROEPEN` in `tools/theme_build.py`.

## Spoor A · werkplan werkversie (23 november 2026, uitgevoerd op de kopie 210233098579)

Alle wijzigingen staan in `tools/theme_build.py` (log-regel per wijziging in `data/out/theme-changelog.json`), zijn als bestand geüpload met `themeFilesUpsert` (userErrors leeg) en teruggelezen via `checksumMd5`. Rol van het thema bij elke stap: UNPUBLISHED. Niets gepubliceerd, geen producten, collecties of menu's gewijzigd. Voorheen bewaard in `data/out/theme-vorig`.

### 1 · Variantfoto's (T5, nr 8)

- **Oorzaak.** Het wisselen zelf werkt: bij het kiezen van een variant zet `product-media.js` (`setActiveMediaForSlider`) de slide op `variant.featured_media.position`. Het ging mis bij het laden: `show_featured_media` stond aan in `templates/product.json`, waardoor `product-info.js` bij het laden `updateMedia` overslaat en de galerij de eerste foto van het product toont in plaats van de foto van de gekozen standaardvariant. Dat verklaart bank Londen (Umber toont de tan-foto), bank New York (Coco toont de beige foto), Raffles S (toont de L-foto) en Ballenbak (roos toont beige). Voor de gekozen kleur zelf is geen alt-tekst nodig: de galerij leest `featured_media`. `enable_variant_group_images` (groeperen op het metaveld `foxecom-bs-kit.variant-images`) stond wel aan maar het metaveld bestaat niet, dus die route werd nooit gebruikt.
- **Wijziging.** `templates/product.json`, sectie `main`: `show_featured_media` uit en `enable_variant_group_images` uit.
- **Toets** (Playwright, voorvertoning, `Shopify.theme.id` 210233098579, desktop 1366 en mobiel iPhone 13). Bank Londen 6-zits, bank New York, lantaarn Raffles, Ballenbak en eetkamerstoel Sake: bij het laden en na het kiezen van elke variant (heen en terug) is het grote beeld het `featured_image` van die variant: bij vier producten kloppen alle varianten, bij Raffles S en L (XL: zie hieronder); mobiel Ballenbak (10 van 10) en bank New York (4 van 4) gelijk. Uitzondering: **Raffles XL heeft in Shopify geen `featured_image`** (`/products/lantaarn-raffles.js`); het thema laat dan de vorige foto staan. Dat is een gegevensgat in het product (beeld koppelen aan XL, regel 2e), niet te verhelpen in het thema.

### 2 · Homepage (T2/T4, T11, nr 20)

- `templates/index.json`: de negen tegels verwijzen naar `banken`, `stoelen`, `fauteuils`, `barkrukken`, `tafels`, `vazen`, `windlichten-en-kaarsenhouders`, `decoratie`, `kinderkamer` (was `maatwerk` in plaats van `kinderkamer`). `templates/page.collecties.json`: dezelfde negen.
- **Echte oorzaak plaatshouders.** De tegel nam alleen het tegelbeeld uit de sectie (`item_image`) en viel nooit terug op het collectiebeeld: ook na publicatie van de collecties bleef de grijze plaatshouder staan. `snippets/collection-card.liquid` valt nu terug op het collectiebeeld en anders op de hoofdfoto van het eerste product. In de voorvertoning tonen ze nog de plaatshouder, omdat de collecties ongepubliceerd zijn (`collections['banken']` is dan leeg); dit is dus pas na publicatie te zien.
- **Lege links.** Vier lege `button_link` (stappen werkwijze) en één lege `link`: de stappen hebben ook geen `button_label`, dus er wordt geen knop of link gerenderd; `image_link` en `footer_link` van de hero en `link`/`link_2` van Sylvana zijn leeg zonder dat er een element mee wordt gemaakt. Niets te verbergen of in te vullen.
- **h1.** `sections/slider.liquid`: de titel van de eerste slide op de homepage is een `<h1>`. `snippets/header-logo.liquid`: het logo was op de homepage de h1 (een afbeelding zonder tekst, vandaar "h1 leeg"); het is nu een `<div>`. De server-HTML heeft één h1: "Een verbouwing is pas af als de ruimte klopt". (In de browser staan door de kloon van de slider drie kopieën; dat is gedrag van de slider.)

### 3 · /collections (T3, nr 5)

`templates/list-collections.json`: kop "Collectie", intro "Van banken en stoelen tot vazen en kinderkamer. Kies een categorie en bekijk wat InHuys voor je heeft geselecteerd. Weet je niet waar je moet beginnen? Plan een adviesgesprek.", weergave "Geselecteerd" met de negen categoriecollecties, geen aantal producten. Getoetst: h1 "Collectie", negen kaarten, geen demotekst. De oude live collecties (Adviezen, Amsterdam, Bestsellers ...) staan er niet meer op. De kaarten tonen na publicatie het collectiebeeld (zie 2).

### 4 · Engelse en demotekst (T7, nr 21)

- `templates/cart.json`: "Recently Viewed Products" kwam uit de schema-standaardtekst; nu "Recent bekeken". Winkelwagen getoetst.
- `templates/blog.json`: "Blog posts" wordt "Inspiratie", "View More" wordt "Meer artikelen", zijbalk "Categories" en "Recent Post" worden "Categorieën" en "Recente artikelen".
- `locales/nl.json`: u-vorm naar je-vorm en foute vertalingen: "Register" (nu "Account aanmaken"), "Dashboard" ("Overzicht"), demotekst bij registreren over uitverkoop en nieuwkomers, "Links" ("beschikbaar"), "in kar", "In zoomen", "Product kwantiteit", "/ea", "Dichtbij" ("Sluiten"), "Toneelstuk" ("Afspelen"), "Rug" ("Terug"), Minimog in de blogtag, XR-knop, kortingsmeldingen. Nog u-vorm in schermen die InHuys niet gebruikt (account, adressen, cadeaubon, reactieformulier, contactformulier-melding); die staan niet in de winkelroute en zijn niet aangepast.
- Gescand: alle JSON-templates, `locales/nl.json` tegenover `en.default.json` en de gerenderde voorvertoning (home, collecties, product, blog, zoeken, contact, login, registreren, winkelwagen, 404, interieuradvies, inspiratie). Niet aangepast: harde aria-labels in snippets ("Previous", "Next", "Close", niet zichtbaar), "Shop Pay" (merknaam), sectienamen in de editor.
- **Demo-instellingen** (`config/settings_data.json`): `cart_estimate_shipping` en `show_delivery_days` uit (ze tonen tarieven en bezorgdagen die de eigenaar nog niet heeft bevestigd; de checkout toont de echte verzendkosten na het adres); `use_theme_currencies` uit en `theme_currencies` "EUR" (was "USD | EUR | GBP | VND"; de valutawisselaar werd niet getoond).

### 5 · Levertijdzin (T8, nr 10)

`templates/product.json`: de tab "Levering en retour" en de FAQ "Levering, retour en advies" zijn liquid-blokken geworden. De zin "De levertijd staat bij het product." staat er alleen als `inhuys.levertijd` gevuld is; anders ontbreekt hij. De toevoeging "zodra die bekend is" is vervallen, want als het metaveld gevuld is, is de tijd bekend. Getoetst op bank New York en Raffles (metaveld leeg): zin niet aanwezig, retourtekst wel.

### 6 · Cookiebanner mobiel (T13, nr 13)

De banner zit in het thema (`snippets/cookie-banner.liquid`, tekst in `config/settings_data.json`), niet in Customer privacy. `snippets/cookie-banner.liquid`: onder 768 px tekst 13 px, minder vulling, de knoppen naast elkaar over de volle breedte. Gemeten op iPhone 13: banner 122 px hoog van 664 px (18 procent van het scherm; eerder meer dan de helft). De zwarte voorbeeldbalk van de voorvertoning blijft op desktop de knoppen afdekken (geen themafout). Of de banner ook uit Shopify Customer privacy komt, is niet te zien vanuit het thema.

### Gewijzigde bestanden (spoor A)

`config/settings_data.json`, `locales/nl.json`, `templates/index.json`, `templates/page.collecties.json`, `templates/product.json`, `templates/list-collections.json`, `templates/cart.json`, `templates/blog.json`, `sections/slider.liquid`, `snippets/collection-card.liquid`, `snippets/header-logo.liquid`, `snippets/cookie-banner.liquid`. Bronkopieën van ongewijzigde Minimog-bestanden voor de bouw staan nu ook in `data/theme-origineel/` (`sections/slider.liquid` bestond al; nieuw: `templates/cart.json`, `snippets/collection-card.liquid`, `snippets/cookie-banner.liquid`).

### Broodkruimel op productpagina (23 november)

`snippets/breadcrumb.liquid` en `snippets/inhuys-schema.liquid`: de broodkruimel en de BreadcrumbList kiezen op een productpagina eerst de collectie uit de URL (klant komt via een collectie), anders de eerste collectie van het product met een handle uit `banken`, `stoelen`, `fauteuils`, `barkrukken`, `tafels`, `vazen`, `windlichten-en-kaarsenhouders`, `decoratie`, `kinderkamer`; staat het product in geen van die negen, dan alleen Home, (merk) en productnaam. Voorheen `product.collections.first`, vaak een modelcollectie (rocking, whale, cloud, luna). Geüpload naar de kopie (userErrors leeg, teruggelezen, rol UNPUBLISHED). Getoetst in de voorvertoning (Shopify.theme.id 210233098579) op schommel-play-chill, whale-stoel-coco-set-van-2 en bank-new-york: geen modelcollectie meer; omdat de categoriecollecties nog ongepubliceerd zijn staat er Home, merk, productnaam en in de JSON-LD Home, productnaam; geen Liquid-fouten. De merkschakel (vendor) in de zichtbare kruimel is niet gewijzigd. Na publicatie van de collecties verschijnt de categorie vanzelf.

## Kleurnamen vertaald in het thema (24 november)

**Besluit eigenaar 24 november.** Orderchamp zet machinevertaalde kleur- en optienamen steeds terug (Omber, Bruinen, room, Nerts, Kokos, LATTE, Zand Wit, color, kleur, Materiaal/farbe, roos, BLAUW, KAMEEL, OLIJF, `Weiß - "Witte Olifant"` enz.; 22 actieve producten). De gegevens in Shopify en Orderchamp blijven zoals ze zijn; de werkversie toont de Nederlandse namen. Alleen de thema-kopie `210233098579` is gewijzigd (rol UNPUBLISHED), niets is gepubliceerd en er zijn geen producten of opties aangeraakt.

**Tabel.** `tools/theme_build.py` genereert `snippets/inhuys-kleurnaam.liquid` uit `data/orderchamp/kleurnamen.json` (`waarden` en `opties`, 24 + 5 namen, dezelfde tabel als `tools/winkel_controle.py`) als `case`/`when`. `{% render 'inhuys-kleurnaam', naam: x %}` geeft de vertaling en anders de naam ongewijzigd. Namen met aanhalingstekens (`Weiß - "Witte Olifant"`) staan tussen enkele aanhalingstekens; het script stopt als een naam beide soorten bevat. `snippets/inhuys-variantnaam.liquid` bouwt een variantnaam op uit de vertaalde optiewaarden met ` / ` (vervangt `variant.title` in getoonde tekst). Wijzigt de tabel, draai dan `theme_build.py` opnieuw en upload alleen de gewijzigde snippets.

**Waar de snippet staat** (alleen getoonde tekst; `value=`, `data-value`, `data-option-name`, `data-selected-value`, `data-option-value-id` en het variant-id blijven origineel, anders werkt variantkeuze niet):

| Bestand | Wat wordt vertaald |
|---|---|
| `snippets/product-variant-picker.liquid` | label ("color:" wordt "Kleur:") en gekozen waarde |
| `snippets/product-variant-options.liquid` | knoptekst, swatch-label, tooltip, dropdownoptie, verborgen hulptekst (alle pickertypes) |
| `snippets/swatch-input.liquid` | tooltip van de swatch |
| `snippets/sticky-atc.liquid` | variantlijst in de sticky balk (ook gebruikt door de quick view) |
| `snippets/cart-line-item.liquid` | optienaam en -waarde op de winkelwagenpagina |
| `snippets/cart-drawer-item.liquid` | optienaam en -waarde in de winkelwagenlade |
| `snippets/product-card-option.liquid` | kleurswatches in productkaarten (o.a. "Recent bekeken" op product- en winkelwagenpagina; die toonde na de eerste toets nog "Kokos") |

**Niet nodig of niet van toepassing.** Collectiefilters: het thema rendert op `/collections/all` geen kleurwaarden (gemeten). JSON-LD: de Product-markup in `snippets/product-data.liquid` bevat geen variantnamen (alleen prijs, sku en beschikbaarheid), dus daar is niets vertaald. JavaScript: variantkiezer, sticky-atc en quick view tonen namen uit de met Liquid gerenderde sectie; het thema-JS schrijft nergens een variantnaam uit product-JSON in de zichtbare tekst (`option-label--selected` wordt alleen leeggemaakt), dus er is geen vertaalkaart in een `<script>` nodig. De JSON in `product-data.liquid`, `sticky-atc.liquid` en `ai-room-preview-button.liquid` (variant-titel voor de AI-kamervoorbeeld-tekst) is niet zichtbaar en blijft origineel. `product-card-1` t/m `-5` gebruiken allemaal `product-card-option`; stijl 1 is de enige in gebruik.

**Blijvend punt voor Orderchamp: checkout en e-mails.** De checkout, de orderbevestiging, verzendmails, facturen en het klantaccount lezen de Shopify-gegevens rechtstreeks en zijn niet via het thema te vertalen. Daar blijven de machinenamen staan zolang Orderchamp ze terugzet. Oplossing blijft aan de kant van Orderchamp (kleurnamen in de import vertalen of vastzetten).

**Toets 24 november (Playwright, voorvertoning, `Shopify.theme.id` 210233098579, 1-2 s tussen pagina's).** `eetkamerstoel-sake`, `ballenbak`, `holzrutsche-binnen`, `draaistoel-storm`, `artboard`, `cloud-barstoel-creme`: geen enkele sleutel uit de tabel in de zichtbare tekst (ook niet in de opties van de sticky balk), wel de vertalingen (Kleur: Tan, Kameel, Roze, Wit, Groen, Coco, Crème, Uitvoering: Wit enz.). Elke variant is kiesbaar (4/4, 5/5, 4/4, 2/2, 2/2, 2/2 verschillende hoofdfoto's), de formulierwaarde blijft de originele naam. Toevoegen aan de winkelwagen: lade en winkelwagenpagina tonen de vertaalde naam. Quick view (ballenbak): vertaald. Consolefouten: alleen derden (shop.app-frame door CSP, een 403 en Monorail "Failed to fetch" in de sandbox); geen fouten van het thema. Een eerdere `TypeError` in `theme-global.js` (`updateQuantityRules`) kwam door een 429 van Shopify bij te snel achter elkaar klikken en kwam bij langzamer testen niet terug.

**`tools/winkel_controle.py --thema 210233098579`** (nieuw): opent de voorvertoning, controleert `Shopify.theme.id` en haalt de productpagina's op van de actieve producten met machinenamen (22). Een sleutel telt als treffer als een regel in de zichtbare tekst (`innerText` plus de opties van selecteerlijsten) de sleutel is, met `sleutel:` begint, of de sleutel tussen ` / ` of voor ` - €` heeft; het gewone Nederlandse woord "kleur" in lopende tekst geeft zo geen valse treffer. Uitkomst 24 november: 22 pagina's, 0 fouten (`data/orderchamp/winkel-controle-thema-2026-11-24.txt`). De gegevens-controle via `.js` meldt nog steeds 22 producten met machinenamen: dat is het blijvende signaal voor Orderchamp en geen fout van het thema.

**Bronbestanden.** De zeven ontbrekende thema-bestanden zijn uit de werkversie (`210233098579`) gelezen en in `data/theme-origineel/snippets/` gezet (MD5 en grootte gelijk aan de werkversie vóór de wijziging); `theme_build.py` patcht ze met een controle dat elke vervangen tekst precies het verwachte aantal keer voorkomt.

**Gewijzigde bestanden (24 november).** Nieuw: `snippets/inhuys-kleurnaam.liquid`, `snippets/inhuys-variantnaam.liquid`. Gewijzigd: `snippets/product-variant-picker.liquid`, `snippets/product-variant-options.liquid`, `snippets/swatch-input.liquid`, `snippets/sticky-atc.liquid`, `snippets/cart-line-item.liquid`, `snippets/cart-drawer-item.liquid`, `snippets/product-card-option.liquid`. Alle negen geüpload met `themeFilesUpsert`, `userErrors` leeg, MD5 en grootte na teruglezen gelijk aan `data/out/theme-new/`.

**30 november.** Uitvoeringsgroepen uitgebreid (Ritz, bistrotafels, bank Londen 3-zits, Japandi-keukenbarkrukken) en `snippets/inhuys-kleurnaam.liquid` opnieuw gebouwd (ESPRESSO en Ivory erbij; 26 + 5 namen). Alleen `snippets/inhuys-uitvoeringen.liquid` en `snippets/inhuys-kleurnaam.liquid` geüpload met `themeFilesUpsert`, userErrors leeg, thema-rol UNPUBLISHED, MD5 en grootte na teruglezen gelijk aan `data/out/theme-new/`. Toets in de voorvertoning: Shopify.theme.id 210233098579; bank-londen, keukenbarkruk-japandi-set-van-2 en eetkamerstoel-japandi tonen de juiste rij met de actieve knop; geen Liquid-fouten.

**2 december.** Uitvoeringsgroepen uitgebreid in `snippets/inhuys-uitvoeringen.liquid`: nieuwe groep Bank Amsterdam (4-zits, 2,5-zits, 2,5-zits met ottoman, 4-zits met ottoman, Linksarmbank, Rechtsarmbank, Middendeel, Ottoman), bank Londen erbij Ottomaan, Linkerarmdeel, Middendeel, Rechterarmdeel, bank New York erbij Linkerarm, Middendeel, Rechter lounge, nieuwe groep Schelpentoren op standaard (Wit, Roze); de rij loopt om met `flex-wrap`. `snippets/inhuys-kleurnaam.liquid` opnieuw gebouwd uit `data/orderchamp/kleurnamen.json`: Natural, Black, Copper, Witte symbolen (Wit met symbolen), Sand Bouclé (Zand bouclé) en optienaam size (Maat) erbij; merk- en maatnamen blijven. Alleen die twee bestanden naar `210233098579` (rol UNPUBLISHED), userErrors leeg; MD5 van de uitvoeringen-snippet gelijk bij teruglezen, kleurnaam-snippet alleen zonder slotnieuwregel. Voorvertoning getoetst (bank-amsterdam, bank-londen-ottomaan, bank-new-york-middendeel, schelpentoren-standaard-wit, hooibundel-small): knoppen kloppen, actieve knop is het huidige product, vertaalde optienamen zichtbaar, geen Liquid-fouten. `tools/winkel_controle.py` meldt nog de brontaal-namen die de snippet vertaalt (geen nieuwe gaten); foto's zonder koppeling: hanglamp-raffia-resort, kaarsenhouder-pebble, kunstplant-uiengras-pampas, lamp-lume-ridge (+1).

**3 december.** Productkaart op beeldverhouding 1/1 (`pcard_image_ratio` in `config/settings_data.json`, was 3/4; besluit eigenaar): de productfoto's zijn vierkant en verloren links en rechts samen 25%. Alleen `config/settings_data.json` geüpload naar de kopie (userErrors leeg, teruggelezen: 1/1). Meting na: 0 van 24 kaarten op /collections/all, 0 van 8 op /collections/amsterdam, 0 van 11 op /search?q=bank en 0 van 18 onder "Anderen bekeken ook" op /products/bank-amsterdam met meer dan 5% afsnijding. Afdrukken in `analyse/schermafdrukken/2026-12-03/`. Het live thema volgt na akkoord (voorbereid in `data/out/live-settings_data-kaart.json`).

## Spoor C · site compleet, ronde 1 (3 december 2026, uitgevoerd op de kopie 210233098579)

Alles staat in `tools/theme_build.py` (log-regel per wijziging in `data/out/theme-changelog.json`); bron van eigen onderdelen in `thema/onderdelen/<naam>/` (`inhuys-css`, `inhuys-js`, `inhuys-vertrouwen`, `inhuys-icoonblok`; `inhuys-icoon` komt van spoor D). Geüpload met `themeFilesUpsert` (userErrors leeg) en teruggelezen: MD5 en grootte van elk bestand gelijk aan de build. Thema-rol bij elke stap UNPUBLISHED; niets gepubliceerd, geen producten, collecties of menu's gewijzigd. Werklijst en uitkomst per punt: `plannen/site-compleet/C-thema.md`.

| Bestand | Wijziging en reden |
|---|---|
| `assets/inhuys.css` (nieuw) | Eigen stijl: tikdoelen van 44 px, kleine tekst naar 14 px, contrast van voet en voorraadmelding, koopblok en koopbalk op de telefoon, vertrouwensregel, iconenblok, voet met contacticonen, productkaart (alleen hart op de telefoon), onderbalk met tekstlabels, tooltip op desktop. Selectoren beginnen met `body` in plaats van `!important`. Bron verkleind meegeleverd. |
| `assets/inhuys.js` (nieuw) | Engelse aria-labels van Minimog ("Scroll to Top", "Submit", "Close", "Previous", "Next", `aria-label="0"` op de winkelwagenknop) krijgen Nederlandse tekst; vertrouwensregel in de winkelwagenlade vóór de afrekenknop (de lade wordt bij elke wijziging opnieuw opgebouwd). Reden voor JS: die bestanden (`cart.liquid`, `mobile-sticky-bar.liquid`, `cart-drawer.liquid`) staan niet in `data/theme-origineel`; de nette oplossing staat als punt 34 in `C-thema.md`. |
| `layout/theme.liquid` | `inhuys.css` als laatste stylesheet in de head; `inhuys.js` en het sjabloon voor de vertrouwensregel in de lade voor `</body>`. |
| `snippets/inhuys-icoon.liquid` (nieuw, spoor D) | 23 lijniconen in huisstijl. |
| `snippets/inhuys-vertrouwen.liquid` (nieuw) | Vertrouwensregel: levering (met levertijd uit `inhuys.levertijd` als die gevuld is), retour (14 dagen bedenktijd, link `/policies/refund-policy`), veilig afrekenen. Teksten uit wat al op de productpagina stond. |
| `sections/inhuys-icoonblok.liquid` (nieuw) | Iconenblok met titel, tekst en optionele link per onderdeel; vervangt de grijze plaatshouders van Minimog `icon-box`. |
| `templates/product.json` | Volgorde koopblok: titel, prijs, korte omschrijving, kleurkeuze, andere uitvoeringen, voorraad, koopknop, vertrouwensregel, "Bekijk dit product in jouw kamer", specificaties, advies. Het beschrijvingsblok onder de koopknop is weg (de omschrijving staat nog in de tab). Het losse blok "Veilig afrekenen" en het levertijdblok zijn opgegaan in de vertrouwensregel. "Waarom InHuys" is een `inhuys-icoonblok` met icoon, tekst en link. |
| `templates/index.json` | "Zo werken we" is een `inhuys-icoonblok` met de iconen advies, maatwerk, materiaal en levering; teksten ongewijzigd. |
| `templates/blog.json` | Tweede sectie `blog_posts_eQ4Wtg` (blog leeg) uitgezet: ze toonde vier demo-artikelkaarten ("MINIMOG", "De titel van je bericht"). |
| `sections/footer-group.json` | Showroomblok: telefoon, e-mail, WhatsApp (`wa.me`, hetzelfde nummer als "bellen of WhatsApp" op de contactpagina) en adres (kaartlink) als tikbare links in de tekst van het blok; `show_phone` en `show_email` uit. De iconen komen uit CSS-maskers die `theme_build.py` uit de SVG's van spoor D maakt (de rijke-tekstvelden laten geen `class` of `<svg>` toe). |
| `snippets/product-variant-options.liquid` | De verborgen tekst "Variant uitverkocht of niet beschikbaar" stond in elke kleurtegel (ook bij beschikbare kleuren; een schermlezer las overal "uitverkocht"); nu alleen bij een echt niet-beschikbare optie. De hoofdletters ("Variant Uitverkocht Of Niet Beschikbaar") kwamen van `text-transform: capitalize` op het label; in `inhuys.css` uit voor die tekst. |
| `snippets/scroll-top-button.liquid` (bron toegevoegd aan `data/theme-origineel`) | `aria-label` "Scroll to Top" wordt "Terug naar boven". |
| `locales/nl.json` | `cart.general.checkout`: "Uitchecken" wordt "Afrekenen" (lade en winkelwagenpagina). |

**Niet gewijzigd, wel onderzocht.** Foto bij kleurkeuze en `?variant=` in de URL: werken al sinds de ingreep van spoor A (23 november: `show_featured_media` uit; `enable_history_state` staat aan). Gemeten op Ritz met tikken (touch): Oatly toont de Oatly-foto en `?variant=56126496899411`, Espresso de Espresso-foto, Ivoor weer de Ivoor-foto; het laden begint op de foto van de eerste beschikbare kleur, zoals A het bewust heeft gezet. De overloop van 30 px op desktop is niet te reproduceren (verschil `scrollWidth - innerWidth` is 0 op 1280, 1366, 1440 en 1920 px); `m-tooltip__content` is toch begrensd in breedte en de pagina clipt horizontale overloop (`overflow-x: clip` op `body`, alleen vanaf 768 px).

## Spoor C · site compleet, ronde 2 (3 december 2026, uitgevoerd op de kopie 210233098579)

Alles via `tools/theme_build.py` (log per wijziging in `data/out/theme-changelog.json`), geüpload met `themeFilesUpsert` (userErrors leeg), teruggelezen met `checksumMd5`: 17 van 25 bestanden byte-gelijk aan de build; 7 bestanden 1 byte korter (slotnieuwregel, `assets/inhuys.css`, `assets/inhuys.js`, `layout/theme.liquid`, `sections/collection-page-header.liquid`, `snippets/breadcrumb.liquid`, `snippets/product-data.liquid`, `snippets/social-meta-tags.liquid`); `templates/index.json` bewaart Shopify pretty-printed met het ontbrekende `animations`-veld van de apps-sectie eruit (inhoud gelijk). Thema-rol bij elke stap UNPUBLISHED; niets gepubliceerd, geen producten gewijzigd. Bronnen opgehaald naar `data/theme-origineel`: `snippets/cart.liquid` en `assets/slideshow.js`; beide MD5-gelijk aan het live thema 200751743315 (alleen gelezen).

| Bestand | Wijziging en reden |
|---|---|
| `snippets/inhuys-categorie.liquid` (nieuw) | Handle van de hoofdcollectie bij het producttype (twaalf typen, A punt 9); gebruikt door kruimelpad en BreadcrumbList. |
| `snippets/breadcrumb.liquid` | Product: "Home > Stoelen > product" zonder merk, collectie via producttype (Verlichting en Kunstplanten inbegrepen), terugval op de URL-collectie; blog `trends` heet Inspiratie; artikel toont de titel als laatste stap. Op de telefoon inkortend in CSS. |
| `locales/nl.json` | "Voeg toe aan winkelkar" naar "In winkelwagen" (pagina, vaste balk, kaart, lade), "Inclusief belasting" naar "Inclusief btw" (prijsregel en winkelwagen), "Thuis" naar "Home". |
| `snippets/inhuys-schema.liquid` | Openingstijden en priceRange eruit; BreadcrumbList op blog en artikel; eigen Product-markup (name per offer, gtin als tekst, itemCondition, tot 6 beelden, korte description, hasMerchantReturnPolicy 14 dagen met kosten voor de klant, geen shippingDetails, geen aggregateRating); FAQPage uit `inhuys.faq` en uit `/pages/veelgestelde-vragen` (nog niet getest: pagina is concept); Article met `dateModified`, `https`, zonder `articleBody`. |
| `snippets/product-data.liquid` | Minimog-Product-JSON-LD verwijderd; scriptgegevens voor de variantkiezer ongewijzigd. |
| `sections/inhuys-artikel.liquid`, `templates/article.json` | Eigen artikelpagina: kruimelpad, beeld liggend 3:2 (object-fit cover), h1, datum, leesbreedte, "Meer inspiratie". Vervangt `sections/article.liquid` (die zelf een Article zonder dateModified uitgaf). |
| `sections/inhuys-pagina.liquid`, `templates/page.json`, `page.contact.json`, `page.herroepen.json`, `page.collecties.json` | Leespagina voor gewone pagina's; contact toont de paginatekst plus tel, e-mail, WhatsApp, adres en "op afspraak" als tikbare regels met iconen; herroepen heeft een plek voor het Shopify Forms-blok (app-blok), tot dan een verwijzing naar info@in-huys.nl; `/pages/collecties` krijgt h1 "Collecties", de tegels en daaronder de tekst van E. |
| `layout/theme.liquid`, `snippets/social-meta-tags.liquid` | Titel 404 "Pagina niet gevonden", blog "Inspiratie en woontips", `/collections/all` "Alle meubels en decoratie", hub "Collecties voor je woonkamer en inrichting"; omschrijving voor /collections/all, hub, blog en collecties zonder eigen SEO-omschrijving (A's veld gaat voor); `noindex` op blogs zonder artikel; `og:image` als https. |
| `sections/collection-page-header.liquid` | Visueel verborgen h2 "Producten in <collectie>" (h1, h2, h3 zonder sprong met Filters en kaarten); knop "Lees meer" bij collectietekst, inkorten tot zes regels in CSS (geen verspringing). |
| `snippets/collection-card.liquid` | Op de hub staat de tegeltitel op h2 (onder de h1); elders h3. |
| `templates/list-collections.json`, `templates/index.json` | Hub en homepage: elf collecties (Verlichting en Kunstplanten erbij). |
| `templates/product.json`, `snippets/inhuys-uitvoeringen.liquid` | Korte tekst onder de koopknop; "Specificaties", "Advies van InHuys", "Andere uitvoeringen" h2 in plaats van h3. |
| `assets/slideshow.js` | `loop` alleen bij meer dan één slide: de lus kloonde de slide twee keer (drie h1's, beeld driemaal). |
| `snippets/cart.liquid` | aria-label "Winkelwagen" in plaats van het aantal. |
| `assets/inhuys.css`, `assets/inhuys.js` | Kruimelpad inkortend, leespagina, artikel, contact, hub 1:1, blogkaart 3:2, galerij op de telefoon begrensd (84 vw), tikdoelen op desktop (tekstlinks, topbalk), "Lees meer". JS: aria-labels van lade en onderbalk blijven; winkelwagenlabel en "Scroll to Top" staan nu in de bron. |

Niet gedaan: `sections/mobile-sticky-bar.liquid` (aria-labels en tekstlabels blijven JS en CSS: bestand is voor een groot deel SVG en niet in `data/theme-origineel`), `snippets/cart-drawer.liquid`, `snippets/product-media.liquid`, `sections/main-collection-product-grid.liquid`, `sections/blog-template.liquid`, `snippets/product-card-1.liquid` (niet in de bronmap; ophalen via de beschikbare hulpmiddelen kost per bestand een volledige kopie door de sessie). Telefoonbeeld 4:5 voor `mb_background`: zie `C-thema.md` punt 30.

## Spoor C · site compleet, ronde 3 (3 december 2026, uitgevoerd op de kopie 210233098579)

Alles via `tools/theme_build.py`; geüpload met `themeFilesUpsert` (userErrors leeg) en teruggelezen met `checksumMd5`: alle bestanden byte-gelijk aan de build, behalve vier die één byte korter zijn (slotnieuwregel: `assets/inhuys.css`, `assets/inhuys.js`, `layout/theme.liquid`, `snippets/inhuys-compleet-data.liquid`) en `templates/index.json` (Shopify slaat het opgemaakt op). Rol UNPUBLISHED, niets gepubliceerd. Opgehaald naar `data/theme-origineel` (elk MD5-gelijk aan het live thema 200751743315, alleen gelezen): `snippets/cart-drawer.liquid`, `snippets/product-thumbnail.liquid`, `snippets/collection-filters-facets.liquid`, `sections/blog-template.liquid`, `sections/page-search.liquid`. Bewust niet opgehaald: `sections/mobile-sticky-bar.liquid` (grotendeels SVG, labels blijven in `assets/inhuys.js`), `snippets/product-media.liquid` (bevat geen beeldtags; de beelden staan in product-thumbnail), `sections/main-collection-product-grid.liquid` (geen filtermarkup erin; de filters staan in snippets), `snippets/product-card-1.liquid` (kaartbeelden hebben al `sizes` en lui laden).

| Bestand | Wijziging en reden |
|---|---|
| `assets/inhuys.css` | Hubtegels: beeld 1:1 volledig zichtbaar (`object-fit: contain` op wit), titel eronder, de hele tegel één tikdoel (titellink rekt over de tegel). Filterlade: Merk en Producttype weg, volgorde Kleur, Materiaal, Prijs, Op voorraad (met `:has()` op de veldnamen `inhuys.kleurfamilie` en `inhuys.materiaalgroep`, dus goed zodra de eigenaar ze in Search & Discovery aanzet), 'Niet op voorraad' weg, gekozen filters als knoppen van 44 px zonder hoofdletters, teller, sluitknop 44 px, knop 'Toon N producten' (telefoon). |
| `assets/inhuys.js` | Filterlade: 'Beschikbaarheid' heet 'Op voorraad' (titel komt uit Search & Discovery), sluitknop als knop met toetsenbord, knop 'Toon N producten' uit de teller; galerij-lazy-loader (nu niet in gebruik, zie product-thumbnail). De vertrouwensregel in de lade (vroeger via JS) is vervallen. |
| `snippets/cart-drawer.liquid` | `{% render 'inhuys-compleet' %}` na het formulier (binnen de scrollende body, de voet met Afrekenen blijft staan), vertrouwensregel in de bron vóór Afrekenen, aria-label 'Sluiten'. |
| `layout/theme.liquid` | Stijl en script van 'Maak het compleet' en de data-snippet; het `<template>` voor de vertrouwensregel is weg. |
| `snippets/inhuys-compleet.liquid`, `inhuys-compleet-data.liquid`, `assets/inhuys-compleet.js`, `.css` (nieuw, spoor G) | De pop-up. Aanpassingen door C bij het testen: `laatste` wordt gezet uit de kaart (`/cart/add.js` met `sections` geeft geen `handle`, waardoor de suggesties bij het vorige product bleven); beelden `contain`; op de telefoon compacter en de derde vertrouwensregel (betalen) weg in de lade, zodat de kaarten met knop boven Afrekenen passen; `line-height` van de knop. |
| `snippets/collection-filters-facets.liquid` | Teller 'N producten' bovenaan de actieve filters (ververst met de filters). |
| `locales/nl.json` | Prijsfilter 'Van ... Tot ...' (was 'Naar ... Naar') en 'Wis alles' (was 'WIS ALLES'). |
| `sections/blog-template.liquid` | h1 'Inspiratie' voor blog trends; verborgen h2 'Artikelen' tussen h1 en de kaarten (h3). |
| `sections/page-search.liquid` | Verborgen h2 'Producten' tussen h1 en filters/kaarten. |
| `templates/list-collections.json`, `index.json`, `page.collecties.json` | Hub met titel onder het beeld (kaartstijl 'standard'); homepage en `/pages/collecties` vier tegels per rij op desktop en twee kolommen op de telefoon. |
| `templates/collection.json` | 24 in plaats van 32 producten per pagina. |
| `snippets/product-thumbnail.liquid` | Uitgeschakeld (`GALERIJ_LAZY = False`): beelden vanaf de tweede via data-src gaf product 2576 naar 1836 KB maar LCP 4,2 naar 6,1 s (het thema toont de galerij pas na het laden van de slide-beelden); bestand teruggezet op het origineel. |

Niet gelukt: telefoonbeeld 4:5 in Shopify Bestanden: `stagedUploadsCreate` is door `tools/guard_shopify.py` geweigerd (INHUYS_GOLIVE=1); niet op een andere manier geprobeerd.

## Spoor C · site compleet, ronde 4 (3 december 2026, uitgevoerd op de kopie 210233098579)

Bron: testverslag van spoor H (`analyse/site-test-2026-12-03.txt`). Alles via `tools/theme_build.py`; geüpload met `themeFilesUpsert` (userErrors leeg, rol van de kopie UNPUBLISHED vooraf en achteraf gecontroleerd) en teruggelezen met `checksumMd5`: alle bestanden byte-gelijk aan de build, behalve `assets/inhuys.css` en `layout/theme.liquid` (slotnieuwregel, 1 byte korter) en `config/settings_data.json` (Shopify slaat dit bestand zelf opgemaakt op, met commentaarkop).

| Bestand | Wijziging en reden |
|---|---|
| `assets/inhuys.css` | Hamburger 44 x 44 (`.m-hamburger-box` 44 x 44 met het icoon op dezelfde plek, `.m-menu-button` minstens 44 hoog; was 90 x 28 en 20 x 28). Lade: sluitknop 44 x 44; beeldlink 60 x 60 (was een inline link van 23 hoog); titellink 44 hoog via padding en negatieve marge; aantalveld 44 x 44 (`.m-quantity` 148 breed, veld minstens 44). Label 'Kleur: ...' (`.option-label`) 44 hoog via padding en negatieve marge (telefoon, Ritz en Bank New York). `.m-product-recommendations { overflow-x: clip }`: de pijl van de slider staat in rust op `right: -80px` buiten de houder (30 px overloop op desktop); bij hover staat hij binnen beeld. Kaartbeelden `object-fit: contain` (niet-vierkante beelden volledig zichtbaar). `.inhuys-sticky-titel`. |
| `assets/inhuys-compleet.css` | Productnaam in 'Maak het compleet' minstens 44 px hoog (padding en negatieve marge; was 118 x 38). |
| `assets/inhuys.js` | `alts()`: beelden die het thema zelf plaatst (tekst met beeld, hoofdbeeld van een pagina, tekstkaarten in custom-content) zonder alt: de kop van de sectie is de alt, zonder kop een lege alt met aria-hidden. Via JS omdat `sections/custom-content.liquid` 170 KB is en `image-with-text.liquid` en `image-with-text-2.liquid` samen 32 KB zijn die dan de sessie door moesten; het bestand in Shopify Bestanden houdt zijn eigen alt (regel 4). |
| `config/settings_data.json` | Kleurschema `scheme-09e5b5b4` (zand): `subtext` #666666 (3,96:1) wordt #5a524a (5,1:1): 'Ik ben Sylvana' op de homepage en de artikelkaarten op /pages/inspiratie. |
| `locales/nl.json` | `cart.general.title`: 'Winkelmand' wordt 'Winkelwagen' (lade en kop van /cart; de onderbalk, de pagina-titel en de aria-label zeiden al Winkelwagen); `cart_quantity_error_html` in je-vorm. |
| `layout/theme.liquid` | Omschrijving voor /cart, /search (stond op de winkelomschrijving) en beleidspagina's (privacy, contactgegevens, overige met titel); titel van blogtags 'Inspiratie – Getagd met ... – InHuys' (50 tekens, was 62); visueel verborgen h2 'Informatie, service en contact' boven de voet (h1 naar h3 op /cart en /policies/contact-information). De titel 'InHuys' van de homepage is van de eigenaar en blijft. |
| `sections/cart-template.liquid` (bron toegevoegd aan `data/theme-origineel`, MD5 fdf0d9b9) | Lege staat van /cart: h2 in plaats van h3. |
| `snippets/sticky-atc.liquid` | Productnaam in de vaste koopbalk is een div met dezelfde opmaak, geen h3 (desktop, Luna Chair en Flitsadvies: h1 naar h3). |
| `sections/inhuys-artikel.liquid` | De beeldjes van 'Meer inspiratie' (lege alt, titel staat ernaast) staan in een span met aria-hidden. |

**Snelheid, galerij (ronde 4, één poging, niet doorgevoerd).** Oorzaak gevonden in `assets/product-media.js`: Swiper 6 staat op `preloadImages: true` (standaard) en laadt via `new Image()` elk beeld van de galerij, ook als de `<img>` `loading="lazy"` heeft; de slider wacht niet op het laden (`opacity: 1` bij `init`), de galerij verschijnt direct. Proef: `preloadImages: false` en `updateOnImagesReady: false` in `product-media.js` (in de voorvertoning ingeschoven via een netwerkroute, niets geüpload). Telefoon, 4x CPU, 1,6 Mbit, 150 ms, mediaan van 3: Ritz 4264 naar 4388 ms LCP (+3%), 2601 naar 2189 KB (-16%; negen van 34 galerijbeelden geladen in beide); Bank Amsterdam 5896 naar 6008 ms, 1857 naar 1861 KB; keukenbarkruk 5496 naar 5536 ms, 1702 naar 1691 KB. Het grootste beeld verschijnt dus niet eerder, op elke pagina iets later (+1 tot +3%) en de winst in bytes zit alleen op producten met veel beelden. Daarom teruggedraaid (er is niets geüpload); het eigen thema-asset `product-media.js` had ook onderhoud gekost. Meetscript `data/tmp/c/r4-snel.py`, uitkomsten `r4-snel-*.json`. Het LCP-beeld op de telefoon is het eerste galerijbeeld (Bank Amsterdam) of een tekstblok (Ritz); de duur komt van de totale overdracht op 1,6 Mbit, niet van de galerij.

## Spoor C · site compleet, ronde 5 (3 december 2026, uitgevoerd op de kopie 210233098579)

Bron: testverslag van spoor H, run 2 (`plannen/site-compleet/H-test.md`). Alles via `tools/theme_build.py`; geüpload met `themeFilesUpsert` (userErrors leeg, rol van de kopie UNPUBLISHED) en teruggelezen met `checksumMd5`: alle negen bestanden byte-gelijk aan de build, behalve de slotnieuwregel van `snippets/inhuys-kleurnaam.liquid` en `snippets/inhuys-kleurtint.liquid` (Shopify bewaart die zonder). Daarnaast `data/orderchamp/kleurnamen.json` (vijf waarden erbij). Niet gepubliceerd, geen productmutaties.

| Bestand | Wijziging en reden |
|---|---|
| `assets/product-card-swatch.js` | Minimog-script van de kleurkiezer op productkaarten. Haalde per kaart `/products/<handle>.js` op (de lus van de slider kloont kaarten, dus dezelfde handle drie keer) en gaf bij een 429 een onafgevangen JSON-fout. Nu: antwoord per handle onthouden (`window.__inhuysProductJson`), `!response.ok` en fouten stil afgevangen, geen nieuwe poging, `initializeData` stopt dan voor die kaart. Uitgangspunt is de door Shopify verkleinde versie (thema/onderdelen/inhuys-kaartswatch/product-card-swatch.cdn.js, 8,2 KB), twee vervangingen. |
| `snippets/inhuys-kleurtint.liquid` (nieuw) | Geeft de CSS-tint bij een kleurnaam: thema-instelling `product_colors` (hele naam, dan laatste woord), Nederlandse basiskleuren, de 148 CSS-kleurnamen; anders niets. Gegenereerd door `theme_build.py`. |
| `snippets/product-variant-options.liquid` | Kleurknop (type color) zonder bekende tint (ook niet via de vertaalde naam) kreeg een leeg rondje (`background-color: marble`). Nu klasse `inhuys-kleur-tekst` en de vertaalde naam als tekstknop; met tint blijft het een rondje. |
| `snippets/inhuys-kleurnaam.liquid` | Vijf waarden erbij uit `kleurnamen.json`: Marble = Marmer, Travertine = Travertijn, Pineapple = Ananas, Maze Beige = Maze beige, Maze Brown = Maze bruin. |
| `templates/product.json` | Label "Afmetingen (h × b × d)" in de specificatietabel wordt "Afmetingen": de waarde van het metaveld noemt zelf de volgorde (188 keer "(h × b × d)", 20 keer een andere volgorde); het vaste label herhaalde de eenheid en klopte bij die 20 niet. |
| `assets/inhuys.css` | Kleurknop 44 x 44 (de thema-regel met `variant-picker` en attribuut gaf 40); tekstknop voor kleuren zonder tint; collectiekop zonder extra inspringing (padding links en rechts 0, boven 8, onder 16); de onderlijn van het thema onder links in lopende tekst staat weer direct onder de tekst (onze padding voor het tikvlak schoof hem 11 px omlaag). |
| `assets/inhuys-compleet.css`, `assets/inhuys-compleet.js` | Telefoon: kaarten van 132 px, de rij loopt door tot de rand van de lade (derde kaart voor een deel zichtbaar, 16 px ruimte aan het eind); titel in een span met `line-clamp: 2`, het tikvlak van 44 px zit in de link (het restje van de derde regel zat in de padding van de link). |
| `assets/inhuys.js` | Filterlade: de groep heet "Beschikbaarheid" in plaats van "Op voorraad" (het vakje heet al "Op voorraad"). |

Ronde 5b (besluit hoofdsessie): `snippets/inhuys-kleurtint.liquid` kent eigen rustige tinten toe aan materiaal- en kleurnamen zonder CSS-naam (Marmer, Travertijn, Naturel, Karamel, Kameel, Taupe, Espresso, Latte, Umber, Oatly, Onyx, Coco, Reddish, Pastelroze, Mink, Multiplex, Wit met symbolen, Zand bouclé; waarden in `C-thema.md`). `snippets/product-card-option.liquid` (swatch_color/color en de standaardtak) gebruikt de tint en toont geen rondje zonder tint; `assets/inhuys.css` verbergt een kaartkiezer zonder rondjes. Teruggelezen, MD5 gelijk aan de build.

## Spoor C · site compleet, ronde 6 (3 december 2026, uitgevoerd op de kopie 210233098579)

Bron: testverslag van spoor H, run 3 (bord, regels "H → C · run 3" en "H → I, E · run 3"). Alles via `tools/theme_build.py`; de build verschilt in precies twee bestanden van ronde 5. Geüpload met `themeFilesUpsert` (userErrors leeg, rol van de kopie UNPUBLISHED) en teruggelezen met `checksumMd5`: beide byte-gelijk aan de build (`assets/inhuys.css` fc03f01a, 20.930 bytes; `templates/product.json` 8f9e22a1, 9.281 bytes). Vóór de upload was de kopie gelijk aan de build van ronde 5 (ea08154e en f3a1eac2).

| Bestand | Wijziging en reden |
|---|---|
| `assets/inhuys.css` (bron `thema/onderdelen/inhuys-css/inhuys.css`, sectie 19) | (1) Sluitkruis van de filterlade vanaf 1280 px verborgen. Het thema verbergt het daar zelf (`xl:m:hidden`), maar onze regel voor het tikdoel uit ronde 3 (`body .m-sidebar--close { display: flex }`) zette het terug: het stond naast de kop "Filters" in de vaste zijkolom, 16 px lager dan de kop, en sloot niets. In de lade (tot 1279 px) blijft het 44 x 44. (2) Hero met witte tekst over de foto (vanaf 768 px; op de telefoon staat de tekst donker onder de foto): laag `rgba(31, 26, 21, 0.52)` als `::after` van `.m-slide__overlay`, vol tot `max(72%, 760px)` en daarna uitlopend naar doorzichtig; alleen op slides met witte tekst (`:has(.m\:text-white)`). Wit op de lichtste pixel achter de tekst ging van 1,62:1 naar 4,99:1. Beeld en tekst ongewijzigd. (3) Tegels van de collecties: de link krijgt `align-items: flex-start`, `padding: 8px 0` en `box-sizing: border-box`. De link centreerde de naam in zijn tikvlak van 44 px, waardoor een naam van één regel (27 px hoog) 8,5 px lager begon dan de eerste regel van een naam van twee regels; de beelden waren al gelijk (172 x 172). Tikvlak blijft 44 px hoog. |
| `templates/product.json` (blok `specificaties_inhuys`) | De regel "Herkomst" in de specificatietabel heet "Merk" als de waarde van `inhuys.herkomst` gelijk is aan `product.vendor` (beide `downcase` en `strip`). In 75 productteksten staat in dat veld alleen de merknaam. Elke andere waarde houdt het label "Herkomst". Geen productgegevens gewijzigd. |

## Spoor C · site compleet, ronde 7 (3 december 2026, uitgevoerd op de kopie 210233098579)

Bron: testverslag van spoor H, run 4 (bord, regel "H → C · run 4"). Alles via `tools/theme_build.py` (blok "ronde 7"); de build verschilt in precies vijf bestanden van ronde 6. Geüpload met `themeFilesUpsert`, één bestand per aanroep (userErrors leeg, rol van de kopie voor en na UNPUBLISHED) en teruggelezen met `checksumMd5`: alle vijf byte-gelijk aan de build (`assets/inhuys.css` 288d8d61, 22.280 bytes; `templates/page.interieuradvies.json` 2e9661b0, 10.137; `sections/image-with-text-2.liquid` c5a4cf0a, 17.203; `sections/rich-text.liquid` 11f90706, 11.103; `sections/inhuys-artikel.liquid` b72340bd, 2.284). `assets/inhuys.css` en het sjabloon zijn twee keer geüpload (eerste versie zonder de heroregels en de tussenkop).

| Bestand | Wijziging en reden |
|---|---|
| `sections/image-with-text-2.liquid` | Met de klasse `inhuys-hero-inleiding` in het bestaande veld `custom_class` toont de hero van zijn tekst alleen de eerste alinea (`split: '</p>' \| first`); zonder die klasse doet de sectie wat ze deed. Begint de tekst niet met een alinea, dan toont de hero geen tekst. Reden: de hero van `/pages/interieuradvies` kreeg de hele paginatekst (`{{ page.content }}`); op 1280 px viel 546 px onder de rand weg en twee koppen stonden donker op de foto. |
| `sections/rich-text.liquid` (nieuw in de build; bron MD5-gelijk aan de kopie op de afsluitende regel na) | Met de klasse `inhuys-zonder-inleiding` in `custom_class` laat het tekstblok de eerste alinea weg (`remove_first`), dezelfde alinea die de hero toont; zonder die klasse ongewijzigd. Zo staat de paginatekst één keer in de broncode, niet alleen één keer zichtbaar. |
| `templates/page.interieuradvies.json` | Hero met `custom_class` `inhuys-hero-inleiding`, tekstblok `rich_text_67JWrW` met `inhuys-zonder-inleiding`. De tussenkop "Kies de vorm die bij je vraag past" is een h2 in plaats van een h3 (blok `rich_text_rWADei`, klasse `inhuys-tussenkop`): zonder de h2's van de paginatekst in de hero volgde de h3 direct op de h1. De paginatekst in Shopify is niet gewijzigd. `theme_build.py` controleert nu dat geen enkel paginasjabloon de paginatekst in twee ingeschakelde secties toont. |
| `sections/inhuys-artikel.liquid` (bron `thema/onderdelen/inhuys-artikel/`) | Regel onder de titel: de spatie voor het middenpunt stond achter een Liquid-tag met `-%}` en werd opgegeten ("03-12-2026· Sylvana"); het middenpunt komt nu uit `{{ ' · ' }}`. |
| `assets/inhuys.css` (bron `thema/onderdelen/inhuys-css/inhuys.css`, sectie 20) | (1) Adviespagina: de inleiding in de hero is vanaf 768 px hoogstens `min(540px, calc(50vw - 45px))` breed en blijft zo links van de mensen op de foto (die beginnen op de helft van de breedte); daarachter dezelfde donkere laag als in de hero van de homepage (`rgba(31, 26, 21, 0.52)` tot 47%, uitlopend tot 57%, als `::after` van `.m-hero`). Zonder de regels liep de alinea over de witte kleding (1,78:1 tot 2,45:1); nu 6,02:1 of meer op de lichtste pixel. Het tekstblok eronder heeft leesbreedte (760 px in plaats van 1.170 px). De tussenkop (h2) houdt de maat van een h3 (`--font-h3-*`). (2) Zoekresultaten: `row-gap: 30px` op `.m-search-result` op elke breedte (het thema gaf die alleen vanaf 768 px). (3) Keuzeknoppen: `text-transform: none` op `.m-product-option--button .m-product-option--node__label` (het thema zette `capitalize`: "240 Cm"). (4) Vaste koopbalk op de telefoon: de keuzelijst is zo breed als zijn langste regel (`flex: 1 1 auto; min-width: auto`, opvulling links 12 px), de knop krimpt tot 128 px en gaat pas naar een eigen regel als hij er niet naast past (`flex-wrap`). Op desktop `align-items: center`: keuzelijst, aantal en knop rekten mee met de kolom van Shop Pay (104 px hoog), nu 46 en 48 px. |

Niet gewijzigd (punt 6, venster "Gratis Adviesgesprek" van Shopify Forms): het venster zit in een gesloten stijl van de app (schaduw-DOM, `position: fixed; bottom: 0` als inline stijl). Boven de onderbalk zetten kan alleen via de interne variabelen van de app (`--app-embed-padding-*`) en botst dan met de knop "Terug naar boven" en met de vaste koopbalk; dat is geen nette oplossing. Keuze voor de eigenaar, zie `plannen/site-compleet/C-thema.md`, uitkomst ronde 7.

- `templates/page.interieuradvies.json` (hoofdsessie, na ronde 7): in de kaart "Flitsadvies" is "ongeveer een uur" vervangen door "in één uur" (schrijfregel: geen hedge-woorden). Geüpload en met checksum teruggelezen.
