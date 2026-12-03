# Spoor F · SEO en techniek · werklijst

Stand 3 december 2026. Alles hieronder is gemeten op de winkel (alleen lezen) of gelezen uit Shopify; geen mutaties. Ruwe gegevens in `data/tmp/site-compleet/`: `crawl-preview.json` en `crawl-live.json` (kop, meta, JSON-LD per URL), `jsonld-toets.txt` en `jsonld_toets.py` (toets op verplichte velden), `robots.txt`, `sitemap.xml` en `sm_*.xml`, `snelheid-2026-12-03.json`, `gsc-rapport-2026-12-03.md` met `gsc/`.

Bevindingen bovenop de meting van 3 december (nieuw, door dit spoor gevonden):
- `/pages/collecties` heeft geen h1 (de kop "Collectie" is een h2 uit de sectie).
- De drie h1's op de homepage zijn één slide: de slideshow herhaalt hem twee keer als "duplicate" voor de lus.
- De h2 vóór de h1 is Shopify's cookiebanner ("Cookietoestemming", `#shopify-pc__banner`), direct na `<body>`; het thema kan dat niet verplaatsen.
- Productmarkup: `gtin12/13` staat als getal (moet tekst), alle offers zonder `name`, één beeld, `description` met koppen die aan de tekst vastgeplakt zijn ("ruimteIn crème"), geen `itemCondition`, verzend- en retourgegevens.
- De LocalBusiness-markup noemt openingstijden maandag t/m vrijdag 09:00 tot 21:00 en `priceRange` "€€€". Dat staat niet als feit in de repo (alleen "op afspraak, ook 's avonds; zaterdag in overleg", en de eigenaar moet dat nog bevestigen, vraag 3 in `E-inhoud.md`). Eruit tot bevestiging.
- Op de live winkel zijn `/cart` (21 vertoningen) en `/search` (3) en de demo-collecties `bestsellers`, `breeze`, `rocking`, `panda` en `/products/artboard` bij Google bekend.
- De deelafbeelding is overal dezelfde (`Keizersgracht_213A-29.jpg`, 19 van 24 gemeten pagina's) en het thema schrijft hem als `http:` (met een `secure_url` ernaast).

## 1 · Per sjabloon

Het thema zet de titel als `<SEO-titel> – InHuys`, tenzij de titel "InHuys" al bevat; de omschrijving komt uit het SEO-veld; `og:description` valt terug op de winkelomschrijving als het SEO-veld leeg is (dus dezelfde tekst op elke pagina zonder SEO-veld). Eén regel per sjabloon: gemeten (werkversie, 3 december) → gewenst.

| Sjabloon | Titel nu | Titel gewenst (voorbeeld, lengte) | Omschrijving | h1 en koppen | Canonical, og, robots |
|---|---|---|---|---|---|
| Homepage | `InHuys` (6) | `InHuys · interieuradvies en inrichting in Amsterdam` (51) | 78 tekens, Shopify-standaard ("Doe inspiratie op, vraag advies of shop direct de nieuwste trends voor in Huis"); voorstel onder punt 9 | 3 h1 (één slide, twee herhalingen) → 1 h1; daarna h2 per blok, h3 daaronder | canonical `/` goed; og:image de standaardfoto; geen robots-tag (goed) |
| Collectie | `Amsterdam – InHuys` (18); demo-titels | `Banken voor de woonkamer · InHuys` (33): `<naam> <zoekterm> · InHuys`, 30 tot 60 tekens | SEO-veld van de collectie (spoor A schrijft, 70 tot 155 tekens); demo-collecties 320 tekens met "uw"; `/collections/all` heeft er geen | 1 h1 goed; nu h2 → h1 → h3 (cookie-h2 voor, kaarten als h3 zonder h2 ertussen) → h1, dan h2 per blok, kaarttitels h3 | canonical zelf; og:type `product.group`; og:image standaardfoto, beter het collectiebeeld |
| Product | `<SEO-titel>` van 50 tot 60 tekens met `· InHuys` (goed, 159 van 176 uit onze md, max 60) | zoals nu | 138 tot 151 tekens uit het SEO-veld (goed) | 1 h1 goed; sprong h1 → h3 door de verborgen AR-blok (`h2` verborgen) en de kaarten; moet h1 → h2 (Specificaties, Advies, Veelgestelde vragen, Anderen bekeken) → h3 | canonical `/products/<handle>` (ook via `?variant=` en via `/collections/x/products/y`, gemeten goed); og:image eerste productbeeld (goed); `og:price` aanwezig |
| Pagina | `Contact – InHuys` (16), `Collecties – InHuys` | uit de md van `content/paginas/*` (41 tot 59 tekens, bestaan al) | `contact` en `veelgestelde-vragen`: leeg of kort tot het SEO-veld gezet is; `collecties` 20 tekens; `interieuradvies` 127 | 1 h1; `/pages/collecties` heeft er 0 | canonical zelf; og:type website |
| Blog (overzicht) | `Trends – InHuys` (15) | `Inspiratie en woontips · InHuys` (31) | geen | 1 h1 goed | canonical zelf; geen BreadcrumbList; de lege blogs `nieuws`, `woontips`, `woontips-1` staan wel in de sitemap |
| Artikel | `Woontrends 2025: van Greige tot Bold Seventies – InHuys` (55); ons eigen artikel: titel uit `content/inspiratie/*.md` (45 tot 56) | zoals de md | demo-artikel 92 en 320 tekens; eigen artikelen krijgen 140 tot 155 | 1 h1 goed; h2 per alinea | canonical zelf; og:type `article`; og:image artikelbeeld (goed); JSON-LD `Article` aanwezig, zie punt 2 |
| Zoeken | `Zoeken: 77 resultaten gevonden voor 'bank' – InHuys` (51) | zoals nu | de winkelomschrijving | 1 h1 goed | `noindex` goed (gemeten); in robots.txt staat `/search` niet geblokkeerd, wat nodig is zodat Google de noindex leest |
| 404 | `404 niet gevonden – InHuys` (26) | `Pagina niet gevonden · InHuys` (29) | geen (hoeft niet) | 1 h1 goed | status 404 goed; canonical `/404` is Shopify-standaard en onschadelijk |
| Winkelwagen | `Je winkelwagen – InHuys` (23) | zoals nu | geen (hoeft niet) | 1 h1 goed | `noindex` goed; in de live winkel (oude thema) nog niet, daar staat `/cart` bij Google |

Wat op 3 december nog niet gemeten was, nu wel (werkversie):

| Geval | Resultaat | Oordeel |
|---|---|---|
| Artikelpagina | `Article` in JSON-LD, `BreadcrumbList`, h1 en og:type `article` aanwezig; `Article` zonder `dateModified`, `@context` op `http://`, `articleBody` met de hele tekst | werkt; `dateModified` en `https` toevoegen |
| 404 | status 404, titel "404 niet gevonden – InHuys", 1 h1, markup Organization en WebSite | goed, titel Nederlandser |
| `/collections/all?page=2` | status 200, titel `Producten – Pagina 2 – InHuys`, canonical naar zichzelf, `rel=prev` en `rel=next` aanwezig, geen robots-tag, geen eigen omschrijving | goed; pagina 2 mag in de index blijven; `prev` van pagina 2 wijst naar `?page=1` in plaats van de collectie zelf (Google negeert prev/next, geen actie) |
| Gefilterde collectie (`?filter.p.product_type=Banken`, `?filter.v.availability=1`, `?sort_by=price-ascending`) | canonical wijst naar de collectie zonder filter; titel ongewijzigd; geen robots-tag | geen indexeerbare dubbelen; robots.txt blokkeert bovendien `sort_by`, `+` in de URL en twee filters tegelijk |
| Twee filters (`...Banken&filter...Stoelen`) | canonical naar de collectie; robots.txt blokkeert de URL | goed |
| Variant (`/products/luna-stoelcreme-set-van-2?variant=...`) | canonical zonder `?variant=`; titel en markup gelijk aan het product | goed |
| Product via collectiepad (`/collections/cloud/products/luna-...`) | canonical `/products/luna-...` | goed |
| Console | `monorail` op productpagina's (Shopify-statistiek) | niet te verhelpen in het thema; telt niet mee als thema-fout |

Toets "af" voor punt 1: `tools/site_test.py` (spoor H) meldt voor elke URL in de lijst: titel 30 tot 60 tekens en uniek, omschrijving 70 tot 155 tekens en uniek (uitgezonderd zoeken, winkelwagen en 404), precies één zichtbare h1, geen sprong groter dan één niveau in de zichtbare koppen (de cookiebanner uitgezonderd), canonical zonder filter, `variant` en `page` (behalve `page` op eigen pagina), `noindex` alleen op zoeken en winkelwagen.

## 2 · Gestructureerde gegevens

Gemeten met `jsonld_toets.py` op drie productpagina's (Luna, Bank Londen 6-zits, Ballenbak), één artikel, collecties, pagina's en blog. Alle blokken zijn geldige JSON; er is geen verplicht veld dat ontbreekt (nul fouten). De bevindingen zijn aanbevelingen of regels van de repo.

| Type | Nu | Moet er staan | Actie |
|---|---|---|---|
| Organization + LocalBusiness | Overal, uit `snippets/inhuys-schema.liquid`: naam, legalName, vatID, KvK, adres Purmerend, telefoon, e-mail, logo, werkgebied | Zelfde, zonder wat niet in de repo staat | Weg: `openingHoursSpecification` met 09:00 tot 21:00 en `priceRange`. Terug zodra de eigenaar tijden bevestigt (vraag 3 in `E-inhoud.md`). Toevoegen: `sameAs` pas bij echte profielen. |
| WebSite | Overal, met SearchAction | Hetzelfde | Geen actie |
| BreadcrumbList | Collecties, producten, pagina's, artikelen (nul op de live winkel) | Ook op bloggen (Home > Inspiratie) | Blogoverzicht toevoegen in `inhuys-schema` |
| Product | Aanwezig, uit `snippets/product-data.liquid` van het thema: een `offers` per variant met prijs, EUR, beschikbaarheid, `sku`, `gtin` en `url` met `?variant=`; merk = leverancier; geen `aggregateRating` (goed, er zijn geen beoordelingen) | Per variant `name` (titel van de variant), `gtin12/13/14` als tekst, `itemCondition` NewCondition, 3 tot 6 beelden, korte `description` zonder samengeplakte koppen, `shippingDetails` en `hasMerchantReturnPolicy` | Eigen blok `inhuys-product-schema` in plaats van het themablok, met de gegevens uit de variant. Verzendkosten en retour alleen uit de repo: retour 14 dagen bedenktijd, kosten voor de klant (pakket € 6,95, meubel € 49, zie `analyse/07`). Verzending: pas na antwoord op de open beleidsvelden. |
| FAQPage | Ontbreekt, terwijl de productpagina de FAQ toont (metaveld `inhuys.faq`, rich text: één alinea per vraag, vetgedrukte vraag, daarna het antwoord) | Op elke productpagina met `inhuys.faq`, en op `/pages/veelgestelde-vragen` | Productpagina: Liquid leest `product.metafields.inhuys.faq.value`, per `paragraph` is `children[0]` de vraag en de rest het antwoord. Pagina: de koppen en alinea's van de pagina zelf; zonder vragen niets uitgeven. Alleen vragen die ook zichtbaar op de pagina staan. |
| Article | Aanwezig (Minimog), `@context` http, `articleBody` = hele tekst, geen `dateModified` | `headline`, `image`, `datePublished`, `dateModified`, `author`, `publisher` (Organization) | Eigen `inhuys-artikel-schema` of de themasectie aanpassen; de ruwe tekst eruit |
| ItemList op collecties | Ontbreekt | Eerste pagina met producten: naam, url, positie | Optioneel; zonder Product-markup op de lijst geeft Google er weinig voor. Pas na de rest. |
| Blog | Niets | `Blog` met de artikelen | Overslaan |

Toets "af": `python3 -I data/tmp/site-compleet/jsonld_toets.py` (uit te breiden met de vier nieuwe regels hierboven; opnemen in `tools/site_test.py`) geeft op drie productpagina's, één artikel en `/pages/veelgestelde-vragen` nul `FOUT` en nul `let op`; bovendien de Rich Results Test (Google) op een product, een artikel en de FAQ-pagina zonder fouten, door de eigenaar of de hoofdsessie gedaan op de gepubliceerde pagina (de voorvertoning is voor Google niet bereikbaar).

## 3 · Productgegevens voor zoekmachines

Bron: Shopify, `products(query: "status:active")`, 176 producten in drie pagina's van 50, 100 en 26, veld `seo { title description }`; lengtes uit onze md (`content/producten/*.md`, het bronbestand van het SEO-veld) voor de 159 producten waar die bestaan; alt-teksten uit `data/orderchamp/media-2026-12-01.json` (1.200 beelden).

| Meting | Aantal |
|---|---|
| Actieve producten met SEO-titel en -omschrijving ingevuld | 176 van 176 |
| Waarvan onze eigen tekst | 169 |
| Waarvan de Orderchamp-standaard ("Ontdek … hoogwaardige afwerking …", afgekapt met "…" of "design stoel \| InHuys") | 7: `flitsadvies`, `breeze-stoel-beige-set-van-2`, `breeze-stoel-latte-set-van-2`, `breeze-stoel-pistache-set-van-2`, `luna-chair-mink-set-van-2`, `cloud-stoel-safiya-terracotta-set-van-2`, `cloud-stoel-safiya-naturel-set-van-2` |
| Titels langer dan 60 tekens | 0 in onze md (maximum 60); 2 van de standaardtitels zijn afgekapt op 60 met "…" |
| Omschrijvingen langer dan 155 tekens | 8, maximum 159: `bank-new-york`, `vaas-kristal`, `schaal-sharu`, `wanddecoratie-fatima-hand-xl`, `eetkamerstoel-fuji`, `eetkamerstoel-sake`, `bistrotafel-vierkant-bar`, `draaistoel-atlas` |
| Lege titel of omschrijving | 0 |
| Dubbele titels of omschrijvingen | 0 onder de 159 md-teksten; de drie Breeze-producten verschillen alleen in de kleur |
| Beelden met lege alt | 5 van 1.200, alle bij `keukenbarkruk-japandi-umber-set-van-2` (plan Stap 0 en spoor D noemen dezelfde 5) |

Niet gemeten: de 17 actieve producten zonder md (waaronder `luna-stoelcreme-set-van-2`, `cloud-*`, `holzrutsche-binnen`, `springplek-binnen`) zijn op titel en omschrijving gelezen, niet op lengte per teken; de tool `tools/check_tekst.py` doet dat per md en moet de SEO-velden van die 17 uit Shopify lezen. Het SEO-veld van de nieuwe collecties is niet gelezen: de Shopify-koppeling vroeg bij de laatste twee vragen om goedkeuring; spoor A weet de stand.

Opdracht: de 7 standaardteksten vervangen door onze eigen titel en omschrijving (schrijver, controleur, uitvoerder; vier ervan zijn demo-model-kleuren die in `redirects.csv` staan en misschien niet blijven, eerst de 3 die blijven: `flitsadvies` en de twee Safiya; `luna-chair-mink` en de Breeze-producten volgen A). Live producten alleen via regel 2a (alleen SEO-velden; gids per batch tijdelijk onder `live_tekst`). De 8 lange omschrijvingen inkorten naar 155 of minder (zelfde route). Alt van de 5 beelden: eigen alt, regel 2e (nieuwe beelden) is hier niet van toepassing; een bestaande alt wijzigen blijft verboden (regel 4), dus alleen na besluit van de eigenaar of door een nieuw beeld met alt toe te voegen en het lege los te koppelen.

## 4 · Sitemap en robots

`/sitemap.xml` (index) verwijst naar: producten 176 URL's, pagina's 4 (`contact`, `inspiratie`, `collecties`, `interieuradvies`), collecties 15, blogs 4 (`nieuws`, `trends`, `woontips`, `woontips-1`), artikelen 2, en `agents.md`. Search Console: 203 ingediend, 0 geïndexeerd, 0 fouten, laatst gelezen 27 november.

| Moment | Collecties | Pagina's | Blogs | Artikelen | Producten |
|---|---|---|---|---|---|
| Nu | 15 (alle demo) | 4 | 4 | 2 (demo) | 176 |
| Na stille publicatie | 25 (de 10 nieuwe erbij) | 10 (6 erbij) | 4 | 6 (4 erbij) | 176 |
| Na go-live | zelfde, min de demo-collecties die A van publicatie haalt | zelfde | zelfde | zelfde min demo-artikelen | 176 plus wat de zondagse ronde live zet |

Beleidspagina's staan nooit in de sitemap (Shopify), ook niet na publicatie. Menu's en thema veranderen de sitemap niet.

Wat er staat en er niet hoort:
- 15 demo-collecties: `frontpage`, `bestsellers`, `adviezen`, `whale`, `cloud`, `eier`, `boog`, `rainbow`, `luna`, `amsterdam`, `kathmandu`, `panda`, `rocking`, `edo`, `breeze`. Zeven ervan hebben vertoningen bij Google (`breeze` 13, `bestsellers` 29, `rocking` 10, `panda` 6, `edo` 4, `whale` 4, `kathmandu` 3).
- 2 demo-artikelen: `woontrends-2025-van-greige-tot-bold-seventies` (met "Shopidee") en `stijlvol-wonen-met-kinderen-...` in `woontips-1` (formele "uw"-tekst, 320 tekens omschrijving).
- Drie blogs zonder artikelen (`nieuws`, `woontips`, `woontips-1`): lege pagina's in de index. Blogs zijn niet te depubliceren; in het thema `noindex` zetten als `blog.articles_count == 0`, of de blogs verwijderen (alleen met toestemming eigenaar).
- `/pages/contact` met lege body en `/pages/collecties` zonder h1 zijn gepubliceerd en dus in de sitemap; E vult de eerste, C de tweede.

`/robots.txt` is de Shopify-standaard en klopt: `/admin`, `/cart/`, `/checkout`, `/orders`, `/account`, `/*sort_by*`, filters met twee waarden, `+`-combinaties en `?preview_theme_id=` zijn geblokkeerd; `Sitemap:` wijst naar `/sitemap.xml`. Geen aanpassing nodig (`robots.txt.liquid` niet toevoegen).

## 5 · Redirects

`analyse/redirects.csv`: 141 regels (117 naar een productgids, 24 naar een collectie), `tools/redirects_check.py`: zelfverwijzing 0, keten 0, onbekend doel 0, één melding (`flitsadvies` heeft geen geplande handle; het product blijft actief, geen redirect nodig).

Wat de nieuwe plannen veranderen: stille publicatie wijzigt geen handles en maakt geen redirect nodig; de CSV blijft zoals hij is tot go-live (regel 5). Wat spoor A moet aanleveren als collecties van publicatie gaan: per demo-collectie die weggaat een regel `path;doel` in `analyse/redirects.csv` met een nieuw doel op de nieuwe indeling (de CSV bevat nu alleen oude producthandles, geen oude collectiepaden). Dat zijn vijftien paden `/collections/<handle>`; minimaal de zeven met vertoningen bij Google (lijst bij punt 4). Voor `breeze`, `rainbow`, `whale`, `cloud`, `luna`, `boog`, `edo`, `panda`, `eier`, `kathmandu` is het doel de collectie van het producttype (`stoelen`), `amsterdam` en `rocking`: `banken` en `kinderkamer` na keuze van A; `bestsellers`, `frontpage`, `adviezen`: `/collections/all` of de homepage. Ook de twee demo-artikelen (`/blogs/trends/woontrends-...`, `/blogs/woontips-1/stijlvol-...`) en `/products/artboard`, als dat product wordt verplaatst. Voor elk van de verplaatste URL's geldt: na go-live `urlRedirectCreate` door de hoofdsessie (regel 2), 301, nooit een keten. Toets: `redirects_check.py` schoon plus `curl -sI` op elk oud pad geeft 301 en het doel 200.

## 6 · Snelheid op de telefoon

De PageSpeed-API weigert zonder sleutel (statuscode 429, dagquotum van de gedeelde sleutel). Gemeten met Playwright en Chrome: 390 px breed, 2x schaal, vier keer vertraagde processor, 1,6 Mbit/s met 150 ms vertraging, lege cache, één run per pagina, daarna na zes seconden uitgelezen. Waarden zijn onderling vergelijkbaar, niet gelijk aan Lighthouse; de run-tot-run spreiding is groot (±1 s).

| Pagina | LCP live | LCP werkversie | FCP live | FCP werkversie | CLS live | CLS werkversie | Overdracht live | Overdracht werkversie | Aanvragen live | Aanvragen werkversie |
|---|---|---|---|---|---|---|---|---|---|---|
| Homepage | 3,0 s | 2,1 s | 1,1 s | 1,3 s | 0,038 | 0,003 | 1,6 MB | 1,8 MB | 191 | 220 |
| `/collections/all` | 4,7 s | 5,0 s | 1,4 s | 1,3 s | 0,000 | 0,001 | 2,3 MB | 2,1 MB | 228 | 277 |
| Product (Luna) | 6,3 s | 4,1 s | 1,9 s | 1,3 s | 0,052 | 0,051 | 3,1 MB | 3,0 MB | 397 | 353 |

Vergelijking met `analyse/pagespeed-2026-10-26.md` (alleen homepage, PageSpeed mobiel): prestaties 80, LCP 3,9 s, FCP 2,2 s, CLS 0,031, TBT 30 ms. Mijn homepage-meting op de live winkel (3,0 s) valt in dezelfde orde; de werkversie is niet slechter en op de homepage en het product sneller, op de collectiepagina gelijk. CLS blijft onder 0,1 overal. Render-blokkerend: 2 tot 3 aanvragen per pagina (hoofdstijl `main.css`, `vendor.css`, het koplettertype), de overige thema-stijlen laden per sectie.

De vijf grootste winstpunten:

| # | Winst | Waar | Schatting |
|---|---|---|---|
| 1 | Productgalerij: 882 KB beelden bij het openen, 46 `img` op de pagina; alleen het eerste beeld direct, de rest en de miniaturen met `loading="lazy"`, en `sizes` voor 390 px | `sections/main-product.liquid` en `snippets/product-media*.liquid` (spoor C) | 500 tot 700 KB minder, LCP 0,5 tot 1 s sneller |
| 2 | hCaptcha (219 KB) en Shopify Forms (228 KB `index.js`) laden op de homepage voor het nieuwsbriefformulier en de adviesformulieren | Thema-editor, App-embeds: Forms; nieuwsbrief in `sections/footer-group.json`; formulier pas laden na tikken | 450 KB minder op de homepage |
| 3 | Homepageslideshow: de eerste foto is de LCP-afbeelding op 800 px breed als JPEG; duplicaten voor de lus laden hem nog twee keer | `templates/index.json` (één slide: lus uit), beeld als WebP op 800 px voor 390 px-schermen met `fetchpriority=high` (staat al) | LCP 0,3 tot 0,6 s |
| 4 | Collectie- en zoekpagina: 66 kaartbeelden waarvan 5 niet lazy; breedtes via `sizes="(max-width:749px) 50vw, 25vw"`, 24 producten per pagina in plaats van meer | `sections/main-collection*.liquid`, `snippets/product-card.liquid` | 300 tot 500 KB minder |
| 5 | Shopify-voorlaad van de kassa-scripts (±150 `prefetch`-aanvragen, ruim 600 KB) en `wpm`-pixel (120 KB): platform, niet in het thema uit te zetten; wel meten met `rel=prefetch` uitgesloten zodat de score niet vertekent | Geen actie; in `tools/site_test.py` aanvragen van `checkout-web` buiten de telling laten | meetruis wegnemen |

De reststof (render-blokkerende CSS, ongebruikte JS 244 KiB uit oktober, 4 preconnects) gaat mee met punt 3. Meting "af": dezelfde Playwright-run (script in de scratchpad van de hoofdsessie; opslaan als `tools/snelheid.py` door spoor H) geeft na de wijzigingen op telefoon LCP ≤ 2,5 s op homepage en product, overdracht product ≤ 1,5 MB, collectie ≤ 1,2 MB, CLS ≤ 0,1, en een PageSpeed-run door de eigenaar mobiel ≥ 90 op de drie pagina's.

## 7 · Search Console

Toegang werkt (serviceaccount via de omgevingsproxy). Nulmeting voor de site-compleet-ronde gedraaid op 3 december, zonder de repo te wijzigen: uitvoer in `data/tmp/site-compleet/gsc-rapport-2026-12-03.md` en `gsc/2026-12-03-*.csv` (het script schreef naar de tijdelijke map; verplaatsen naar `analyse/gsc/` doet de hoofdsessie bij de commit).

- Periode 3 tot 30 november (28 dagen): 0 klikken (vorige: 1), 1.186 vertoningen (+22), 36 zoekopdrachten, 32 pagina's met vertoning (+7).
- `interieuradvies` 858 vertoningen, gemiddelde positie 81,6 (vorige 87,4); `online interieuradvies` 55 op 81,9; `in-huys` 4 op 3,5; `in huys` 13 op 11,7. De pagina `/pages/interieuradvies` krijgt 1.205 vertoningen, de homepage 135. De overige doelzoekwoorden (producten, collecties) hebben 0 vertoningen.
- Sitemap: 203 ingediend (web), 178 (afbeeldingen), 0 geïndexeerd, geen fouten, laatst gelezen 27 november.
- Op mobiel 171 vertoningen, op desktop 1.186 (positie 33,7 tegen 69,9).
- Bij Google bekend en niet bedoeld: `/cart`, `/search`, `/collections/bestsellers`, `/collections/breeze`, `/collections/rocking`, `/products/artboard` (zie punt 4 en 5).

Toets voor "af" (na go-live, `/meting`): sitemap opnieuw ingediend; aantal geïndexeerde pagina's groter dan 0; vertoningen van `/cart` en `/search` dalen naar 0 binnen vier weken; elke nieuwe collectie en pagina krijgt vertoningen.

## 8 · Interne links en ankerteksten (wat A en E moeten weten)

- Collectieteksten (A): elke collectie linkt in de tekst naar één tot drie verwante collecties (bijvoorbeeld `banken` naar `fauteuils` en `tafels`) en naar het artikel dat erbij hoort, met een beschrijvend anker ("eetkamerstoelen bij een ronde tafel"), nooit "klik hier" of "meer".
- Artikelen (E): elk artikel linkt naar de collectie van het onderwerp en naar `/pages/interieuradvies`; de vier eigen artikelen bevatten die links nog niet allemaal (nalopen met `tools/links_live.py` of `grep`).
- Productteksten linken al naar collecties en andere producten; links naar concepten geven 404 (twee hersteld op 3 december). Nieuwe links alleen naar gids die gepubliceerd zijn of op `stil_publiceren` staan.
- Kruimelpad staat op elk sjabloon behalve het blogoverzicht (C voegt de blog-kruimel toe).
- `/pages/collecties`, de homepage-tegels en het menu moeten dezelfde handles gebruiken als `afspraken.md`; de nieuwe collecties zijn pas bereikbaar na stille publicatie.
- De demo-collecties en -artikelen krijgen na verwijdering een redirect (punt 5): intern nergens naartoe linken.

## 9 · Homepagetitel, -omschrijving en deelafbeelding

De eigenaar zet ze in Online Store, Voorkeuren; het thema neemt ze daar uit.
- Titel (51): `InHuys · interieuradvies en inrichting in Amsterdam`. Waarom: de doelzoekterm `interieuradvies` heeft 858 vertoningen op positie 82; de tagline blijft herkenbaar; werkgebied Amsterdam staat in de merkgegevens.
- Omschrijving (136): `Gratis Flitsadvies en 3D-interieurontwerp voor je verbouwing. Meubels en decoratie bekijk je in onze showroom in Purmerend, op afspraak.` Het woord "gratis" volgt `content/paginas/interieuradvies.md`; verandert de eigenaar de prijs van het Flitsadvies, dan hier ook.
- Standaard-deelafbeelding: 1200 × 630 pixels, de hoogste kwaliteit van een eigen interieurfoto (de hero uit `Keizersgracht_213A-26.jpg` bijgesneden) met het logo links onder; spoor D maakt hem, de eigenaar zet hem in Voorkeuren, Afbeelding voor delen op sociale media. Nu staat de projectfoto `Keizersgracht_213A-29.jpg` ingesteld, zonder merknaam. Voor producten, collecties en artikelen blijft het eigen beeld gelden.

## 10 · Wie, toets en volgorde

| Nr | Punt | Wie | Toets waaraan het af is |
|---|---|---|---|
| 1 | Eén h1 op de homepage (slideshow zonder lus bij één slide, of kop als `p` in de duplicaten) | Spoor C (`templates/index.json`, `sections/slideshow*`) | Playwright: 1 h1 op `/` |
| 2 | h1 op `/pages/collecties`; h2 voor de sectiekop "Collectie" blijft | Spoor C | 1 h1 op die pagina |
| 3 | Koppenvolgorde op product en collectie (h1 → h2 → h3, verborgen AR-blok eruit of `div`) | Spoor C | `site_test.py`: geen sprong; één h1 |
| 4 | `inhuys-schema`: openingstijden en `priceRange` eruit; blog-kruimel erbij | Spoor C | JSON-LD-toets zonder `let op` op Organization |
| 5 | Eigen productmarkup (`name` per offer, gtin als tekst, `itemCondition`, 3 tot 6 beelden, korte description, verzend/retour) | Spoor C, gegevens van F | `jsonld_toets.py`: 0 `let op` op drie producten |
| 6 | FAQPage op product en op `/pages/veelgestelde-vragen` | Spoor C | Zelfde toets plus Rich Results Test |
| 7 | Article: `dateModified`, `https`, geen `articleBody` | Spoor C | Zelfde toets op één artikel |
| 8 | `noindex` op blogs zonder artikel | Spoor C | `<meta robots>` op `/blogs/nieuws` |
| 9 | Nederlandse titel op 404, `Inspiratie en woontips` op het blogoverzicht | Spoor C (`locales/nl.json`) of de eigenaar (Voorkeuren) | Titels gemeten |
| 10 | SEO-titel en -omschrijving van de 10 collecties en `/collections/all`: eigen tekst, 30 tot 60 en 70 tot 155 tekens | Spoor A (schrijver, `collectionUpdate`), F levert de eisen | `site_test.py` |
| 11 | SEO-velden van 7 producten met Orderchamp-standaard en 8 lange omschrijvingen | Schrijver en uitvoerder; live via regel 2a | Shopify-uitlezing opnieuw: 0 standaardteksten, 0 langer dan 155 |
| 12 | Pagina-omschrijvingen (`contact`, `veelgestelde-vragen`, `collecties`) en SEO van de 4 artikelen | Spoor E | omschrijving 70 tot 155 op alle pagina's |
| 13 | Productgalerij lazy, Forms/hCaptcha later laden, slideshowbeeld, kaartbeelden (zie punt 6) | Spoor C | Snelheidsmeting punt 6 |
| 14 | Deelafbeelding 1200 × 630 | Spoor D maakt; eigenaar zet | og:image op `/` is het nieuwe bestand en `https` |
| 15 | Homepagetitel en -omschrijving | Eigenaar | titel 51 en omschrijving 136 tekens op `/` |
| 16 | Redirects voor demo-collecties en -artikelen in `analyse/redirects.csv` | Spoor A levert; hoofdsessie voert uit na go-live (regel 2) | `redirects_check.py` schoon; 301 en 200 |
| 17 | Search Console: sitemap opnieuw indienen, `/meting` wekelijks eerste vier weken | Hoofdsessie, eigenaar bij verificatie | Punt 7 |

Volgorde: eerst 1, 2, 3 en 4 (klein thema-werk, geen afhankelijkheden); dan 5 tot 9 (markup in `thema/onderdelen/inhuys-schema/`, F levert de Liquid-bestanden als losse bestanden, C bouwt ze in); 10 tot 12 parallel met A en E; 13 na 1 tot 9, omdat C dezelfde bestanden raakt; 14 en 15 parallel door D en eigenaar; 16 bij het faseplan voor go-live; 17 na go-live.

## 11 · Vragen aan de eigenaar (hoogstens vijf)

1. Mag ik de openingstijden (09:00 tot 21:00) en `priceRange` uit de zoekmachine-markup halen tot jij de tijden hebt bevestigd? Voorstel: ja, eruit.
2. Zet jij de homepagetitel `InHuys · interieuradvies en inrichting in Amsterdam` en de omschrijving uit punt 9 in Voorkeuren? Voorstel: ja, in dezelfde sessie als het filteren aanzetten.
3. Mogen de 15 demo-collecties en de 2 demo-artikelen na go-live van publicatie af, met een redirect per pad? Voorstel: ja, met de doelen uit punt 5.
4. Mogen de drie lege blogs (`nieuws`, `woontips`, `woontips-1`) worden verwijderd, of liever op `noindex`? Voorstel: `noindex` tot er een artikel in staat; verwijderen kan later.
5. Wil je de PageSpeed-score mobiel zelf laten meten (de gratis API weigert zonder sleutel) of een sleutel aanmaken voor Google Cloud? Voorstel: jij meet met de PageSpeed-site na de bouw, op drie pagina's (homepage, collectie, product).
