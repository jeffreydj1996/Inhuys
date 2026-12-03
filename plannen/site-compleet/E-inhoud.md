# Werklijst spoor E · inhoud en pagina's

Stand 3 december 2026. Alleen gelezen: Shopify (pages, articles, blogs, shopPolicies, menu's, collecties, vier producten), `content/`, `data/ids.json`, `tools/`. Er is niets gewijzigd. Bewijs per regel: Shopify-uitlezing van 3 december.

**Hoe de body-vergelijking is gedaan.** Ik kon de Shopify-body niet naar een bestand schrijven (de query-tool geeft alleen tekst in de sessie). Vergelijking dus per alinea en zin met ons bestand, niet byte voor byte: showroom, projecten, herroepen, werkwijze, over-inhuys en veelgestelde-vragen zijn gelijk aan hun md; de vier artikelen zijn gelijk aan `data/tmp/artikel-*-soll.html` (begin en einde en kopstructuur). De byte-controle komt bij de uitvoering (`verifieer_overzetting.py`-stijl, door de lezer).

## 0 · Wat de uitlezing laat zien

- **Vier pagina's staan al live en gepubliceerd, met oude tekst of leeg:** `contact` (body leeg, geen SEO), `collecties` (body is letterlijk "lijst met collecties"), `interieuradvies` (125 tekens, "laat u inspireren": u-vorm), `inspiratie` (oude tekst). Een wijziging daarvan is een wijziging aan de live winkel: dat valt nu onder regel 2 en niet onder 2h (zie vraag 1).
- **Zes pagina's bestaan als concept** (werkwijze, showroom, over-inhuys, projecten, veelgestelde-vragen, herroepen), allemaal met een md-bestand. Alle tien pagina's in Shopify zijn dus bekend; er is geen onbekende pagina.
- **`data/ids.json` kent maar vijf pagina-gids** (`paginas`). Ontbrekend: herroepen (`gid://shopify/Page/187418313043`), contact (`.../160458670419`), inspiratie (`.../160576635219`), collecties (`.../160578011475`), interieuradvies (`.../160583745875`). De hoofdsessie moet ze registreren voordat `stil_publiceren` of een opening ze kan noemen.
- **Er is geen omzetter voor pagina's en artikelen.** `tools/pages.py` bevat de tekst nog in Python en kent alleen de eerste vijf pagina's; `articles_build.py` is regressiebron. `tools/beleid_naar_html.py` werkt wel op `content/paginas/*.md` (neemt het deel na de eerste `---`), maar maakt van de adresregels met twee spaties één regel zonder `<br>` (showroom, over-inhuys) en kent het artikelformaat niet (kopblok zonder `---`). Voorstel: een klein script `tools/md_naar_pagina.py` (hergebruik van de beleid-omzetter plus `<br>`), geschreven en getest door de hoofdsessie. Zonder dat is "body byte-gelijk" niet af te dwingen.
- **De blog.** Artikelen staan in blog `trends` (5: het demo-artikel en onze vier concepten). Onze pagina `inspiratie` en het hele artikelplan gaan uit van `/blogs/inspiratie/...`, die bestaat niet: elke link in `inspiratie.md` geeft 404, ook na publicatie. Besluit nodig (zie §8 en bord): blog `trends` hernoemen naar Inspiratie (titel en handle) of de links op `/blogs/trends/` zetten.
- **Beleid in Shopify:** alleen CONTACT_INFORMATION en PRIVACY_POLICY (Shopify-standaardtekst, "laatst bijgewerkt 26 november 2026", niet onze tekst). Retour-, verzend- en voorwaardenbeleid bestaan niet: `/policies/refund-policy` (gelinkt vanaf elke productpagina, de FAQ en `herroepen`), `/policies/shipping-policy` en `/policies/terms-of-service` geven nu 404.
- **Tekstregel overtreden, door `check_tekst.py` niet gezien:** hedge-woord "ongeveer" in lopende tekst: `showroom.md` regel 26 ("ongeveer een half uur"), `werkwijze.md` regels 38 en 42 ("ongeveer een uur"), `veelgestelde-vragen.md` (eerste vraag). Een uur is een vaste duur: schrijf "een uur"; de reistijd naar de specificatie of "een half uur rijden". `check_tekst.py` meldt op alle tien pagina's en vier artikelen OK.

---

## 1 · Pagina's

Afkortingen: PUB = gepubliceerd in Shopify, SEO = titel en omschrijving in `global.title_tag` en `global.description_tag`, TPL = `templateSuffix`.

### 1.1 Werkwijze (concept)
1. **Stand:** bestaat, PUB nee, TPL leeg (standaard `page`), body 2.922 tekens (507 woorden), SEO titel en omschrijving gevuld, beeld nee. Body = md (per alinea).
2. **Ontbreekt:** geen plaatshouders, geen open velden, geen Engels. Wel: "ongeveer een uur" (2×) weg; nul interne links in de tekst; geen verwijzing naar Flitsadvies als product.
3. **Links nu:** geen. Doelen die er moeten komen: `/pages/interieuradvies` (live), `/products/flitsadvies` (live), `/pages/showroom`, `/pages/over-inhuys`, `/pages/veelgestelde-vragen`, `/pages/contact`. Collectie-link: `/collections/banken` of `/collections/tafels` bij "meubelvoorstel". Voorstel aan A: werkwijze krijgt minstens drie van deze zes.
4. **Beeld:** één hoofdbeeld (zithoek of plattegrond met materiaalstalen). Eerst onze productbeelden (bank plus tafel in een ruimte); anders Stock-voorstel "plattegrond en stalen op tafel" ter goedkeuring. Geen gegenereerd beeld nodig.
5. **Eigenaar:** de tarieven staan nu als "prijs op aanvraag" en "gratis": bevestigen dat dit zo blijft (vraag 5 dekt het Flitsadvies; de 3D-prijs hoeft niet).
6. **Zonder eigenaar af:** ja. Keten: schrijver (links plus "ongeveer" weg), controleur, omzetten, uitvoerder. Klein.
7. **Toets:** check zonder fouten; zes interne links waarvan minstens drie gekozen; SEO gevuld (is al); body byte-gelijk; beeld gekoppeld; telefoon 390 px zonder overloop (spoor H).

### 1.2 Showroom Purmerend (concept)
1. **Stand:** bestaat, PUB nee, TPL standaard, body 1.390 tekens, SEO gevuld, beeld nee. Body = md.
2. **Ontbreekt:** knop of route naar een afspraak (nu alleen tekst met telefoon en e-mail), WhatsApp-link, kaart of routelink, "ongeveer een half uur" weg, nul interne links. Feiten die de eigenaar nog moet bevestigen staan in het md-kopblok: openingstijden (op afspraak, werkdagen overdag en 's avonds, zaterdag in overleg) en "bedrijventerrein Baanstee, parkeren voor de deur".
3. **Links:** `/pages/contact` (afspraak), `/pages/interieuradvies`, `/collections/stoelen`, `/collections/banken`, `/pages/werkwijze`, `/pages/veelgestelde-vragen`. Het doel `contact` is live en leeg.
4. **Beeld:** eigen foto's van de eigenaar (gevel, zithoek met stoelen, stalenboek; 3 tot 5, minstens 2000 px breed, daglicht). Geen Stock of Firefly: het is een echte plek.
5. **Eigenaar:** "Kloppen openingstijden, Baanstee en parkeren, en aanleveren van 3 tot 5 foto's van de showroom?" (vraag 3.)
6. **Zonder eigenaar af:** nee, de feiten en foto's. Tekstwerk zelf is klein (links, hedge, afspraakzin). Keten daarna: schrijver, controleur, omzetten, uitvoerder.
7. **Toets:** de standaard, plus: elk feit over tijden en route door de eigenaar bevestigd; ten minste één eigen foto.

### 1.3 Over InHuys (concept)
1. **Stand:** bestaat, PUB nee, TPL standaard, body 1.726 tekens, SEO gevuld, beeld nee. Body = md.
2. **Ontbreekt:** geen plaatshouders. Het md-kopblok meldt dat de persoonlijke alinea's ("Ik ben Sylvana", kinderen, werkwijze) een voorzet in haar stem zijn; zij moet ze goedkeuren. Merkenlijst ("Pole To Pole, MOOISA, Jesper Home en Kluster") moet kloppen met de assortimentslijst: Jesper Home en MOOISA staan nog als dode collecties in het live thema (merkenband, twee 404's), controleer of de merken echt voorraad hebben. Nul interne links.
3. **Links:** `/pages/werkwijze`, `/pages/interieuradvies`, `/pages/showroom`, `/pages/projecten` (zodra gevuld), `/collections/stoelen`.
4. **Beeld:** portret van Sylvana en eventueel een werkplek-foto: eigen foto's, geen alternatief.
5. **Eigenaar:** Sylvana keurt de eerste persoon goed en levert een foto; bevestigt de merkenlijst.
6. **Zonder eigenaar af:** nee (goedkeuring en foto). Daarna: klein.
7. **Toets:** standaard, plus akkoord van Sylvana op de ik-alinea's.

### 1.4 Projecten (concept)
1. **Stand:** bestaat, PUB nee, TPL standaard, body 869 tekens, SEO gevuld, beeld nee. Body = md.
2. **Ontbreekt:** alles tussen de intro en de slotkop: drie plaatshouder-blokken ("[PROJECT 1 · naam of straat, plaats]", "[Opgave: ...]", "[Keuzes: ...]", "[Resultaat: ...]", "[Foto's: 6 tot 10 beelden]", twee keer "[Zelfde opbouw.]"). Bij publicatie zou dat letterlijk zichtbaar worden.
3. **Links:** nu nul. Naar `/pages/interieuradvies`, `/pages/werkwijze`, `/pages/showroom`, relevante collecties per project.
4. **Beeld:** alleen eigen projectfoto's; gegenereerd beeld nooit (besluit 4). Per project 6 tot 10 foto's, minstens 2000 px, daglicht.
5. **Eigenaar:** per project: wie of welke straat (met toestemming van de bewoner), opgave, gekozen meubels, resultaat, foto's. (Vraag 2.)
6. **Zonder eigenaar af:** nee. Er is niets dat wij kunnen verzinnen. Na aanlevering: middel per project (schrijver, controleur, omzetten, uitvoerder).
7. **Toets:** geen haakjes in de body; per project minstens twee eigen foto's met Nederlandse alt; drie interne links; akkoord eigenaar per project. Staat de eigenaar er niet voor de menu-datum klaar, dan niet publiceren en `Projecten` uit het hoofdmenu van de werkversie (voorstel aan A).

### 1.5 Veelgestelde vragen (concept)
1. **Stand:** bestaat, PUB nee, TPL standaard, body 2.547 tekens, SEO gevuld, beeld nee. Laatst bijgewerkt 23 november. Body = md.
2. **Ontbreekt:** geen plaatshouders. Vragen die een bezoeker verwacht en ontbreken: garantie, wat ik doe bij een beschadigd product, verzendkosten (staan in het verzendbeleid), betaalmethoden concreet ("de andere betaalmethoden" is vaag), "kan ik een product reserveren of bekijken in de showroom". "ongeveer een uur" in de eerste vraag weg. De levertijden in de FAQ (stoelen twee tot drie weken, banken vier tot acht) moeten kloppen met `verzending.md` (Pole To Pole 1 tot 3 werkdagen na verzending, Jupiduu 2 tot 5): controle door de schrijver. De link `/policies/refund-policy` is 404 tot het retourbeleid in Shopify staat.
3. **Links:** nu alleen het retourbeleid. Erbij: `/pages/herroepen`, `/pages/werkwijze`, `/pages/showroom`, `/pages/contact`, `/pages/interieuradvies`, `/collections/maatwerk` (zodra gevuld; nu 0 producten, dus niet linken), verzendbeleid en voorwaarden.
4. **Beeld:** geen nodig; een icoon per koptje uit de iconenset van D (levering, retour, betalen, advies, maatwerk).
5. **Eigenaar:** de garantie-regel (wat InHuys toezegt) en de betaalmethoden die aan staan. Geen aparte eigenaarsvraag; ik leg het mee voor bij vraag 5 van de hoofdsessie: de wettelijke garantie benoemen, zonder eigen termijn, tenzij de eigenaar er een heeft.
6. **Zonder eigenaar af:** bijna: ja voor de links, het hedge-woord en de consistentie; nee voor de garantie. Keten: schrijver, controleur, omzetten, uitvoerder. Klein.
7. **Toets:** standaard; vijf onderwerpen aanwezig (levering, retour, betalen, garantie, advies); drie links of meer; koppen zo dat F er FAQPage-markup van kan maken (vraag als `h3`); levertijden gelijk aan het verzendbeleid.

### 1.6 Bestelling herroepen (concept)
1. **Stand:** bestaat, PUB nee, TPL standaard, body 1.984 tekens, SEO nee (titel en omschrijving staan wel in md), beeld nee. Body = md, inclusief de plaatshouder.
2. **Ontbreekt:** het formulier: het blok "[Hier komt het herroepingsformulier. Koppel een app ...]" staat letterlijk in de body. Verder SEO in Shopify, en een knop "Herroepen" in footer en orderbevestiging (stappen-eigenaar punt 5; footer-service in het werkversie-menu heeft hem al). Er is geen "Herroepen" in het live menu.
3. **Links:** nu alleen `/policies/refund-policy` (404 tot gepubliceerd). Erbij: `/pages/veelgestelde-vragen`, `/pages/contact`. Het formulierblok: de app Shopify Forms is al geïnstalleerd (het sjabloon `page.interieuradvies` gebruikt twee Forms-blokken); een formulier maakt de eigenaar in die app, spoor C plaatst het blok in een sjabloon `page.herroepen`.
4. **Beeld:** geen; icoon `retour`.
5. **Eigenaar:** het formulier maken met de zes velden (naam, e-mail, bestelnummer, besteldatum, producten, datum ontvangst), met bevestigingspagina en bevestigingsmail. (Vraag 4.)
6. **Zonder eigenaar af:** nee. Tot het formulier er is, publiceren we de pagina niet. Keten daarna: schrijver haalt de plaatshouder weg, C bouwt het sjabloon, omzetten, uitvoerder. Klein.
7. **Toets:** geen haakjes; formulier werkt (testverzending geeft bevestiging met datum en tijd en een mail); retourbeleid gepubliceerd zodat de link werkt; SEO gevuld; byte-gelijk.

### 1.7 Contact (live, gepubliceerd, body leeg)
1. **Stand:** bestaat, PUB ja (live), TPL `contact`, body 0 tekens, SEO nee, beeld nee. Het sjabloon heeft een contactformulier-sectie en blokken met adres en gegevens; de body-tekst ontbreekt.
2. **Ontbreekt:** onze tekst (262 tekens) heeft adres, telefoon, e-mail en "showroom op afspraak". Wat een bezoeker verwacht en nog mist: bereikbaarheid per telefoon (uren), WhatsApp-link (`https://wa.me/31612932148`), route en parkeren (feiten staan al op showroom), een afspraakzin, en de reactietermijn (staat: twee werkdagen). KvK en btw hoort in de voet of op over-inhuys. Formulier: aanwezig in het sjabloon, test nodig of het mails aflevert.
3. **Links:** nu nul. `/pages/showroom`, `/pages/interieuradvies`, `/pages/veelgestelde-vragen`, `/pages/herroepen`.
4. **Beeld:** gevelfoto of showroomfoto van de eigenaar; iconen `telefoon`, `email`, `whatsapp`, `showroom` van D.
5. **Eigenaar:** telefonische bereikbaarheid, WhatsApp ja of nee op dit nummer (vraag 3).
6. **Zonder eigenaar af:** ja voor de uitbreiding met bestaande feiten; schrijver, controleur, omzetten, uitvoerder; klein. Live-wijziging: alleen na vraag 1.
7. **Toets:** body gevuld, SEO gevuld, adres, telefoon, e-mail, WhatsApp, route, formulier getest; drie links; leesbaar op 390 px.

### 1.8 Inspiratie (live, gepubliceerd)
1. **Stand:** bestaat, PUB ja, TPL `inspiratie`, body 690 tekens (oude tekst, "Welkom thuis"), SEO: omschrijving gevuld (oude tekst), titel nee. Het sjabloon toont de artikelen uit blog Trends: daar staat het demo-artikel.
2. **Ontbreekt:** ons md (1.622 tekens) is af en voldoet aan check; maar alle vier de artikellinks gaan naar `/blogs/inspiratie/...` en die blog bestaat niet. Daarnaast: de kaarten van het sjabloon tonen straks naast onze vier artikelen het demo-artikel.
3. **Links:** vier artikelen, `/pages/interieuradvies`. Erbij `/pages/showroom` en `/collections/banken`. Afhankelijk van het blogbesluit (§0).
4. **Beeld:** hero uit onze productbeelden; elk artikel krijgt een eigen beeld (zie §2).
5. **Eigenaar:** niets.
6. **Zonder eigenaar af:** ja, maar pas na het blogbesluit en na vraag 1 (live pagina). Keten: schrijver past links aan, controleur, omzetten, uitvoerder. Klein.
7. **Toets:** vier werkende artikellinks in de voorvertoning; SEO titel én omschrijving; drie links of meer; geen demo-kaart zichtbaar.

### 1.9 Collecties (live, gepubliceerd)
1. **Stand:** bestaat, PUB ja, TPL `collecties`, body 22 tekens ("<p>lijst met collecties</p>"), SEO nee, beeld nee. Dit is nu zichtbaar op `/pages/collecties`. Het sjabloon toont zelf een collectielijst.
2. **Ontbreekt:** onze tekst (2.503 tekens, check OK) bestaat; nog niet in Shopify. Hij is geschreven voor negen collecties en moet kloppen met de definitieve indeling van A (Verlichting en Kunstplanten komen er mogelijk bij; Maatwerk heeft 0 producten en staat bewust niet in de tekst). Interne tegenstrijdigheid: de tekst noemt boucle bij banken en stoelen terwijl het artikel over boucle zegt dat boucle niet in het assortiment staat (de enige boucle-bank, Cairo 6 zits, staat op concept): controleren bij de producten.
3. **Links:** negen collecties, `/pages/interieuradvies`, `/pages/werkwijze`: voldoet. De collecties zijn nu zelf nog niet gepubliceerd (404); dit stuk gaat dus pas samen met of na A.
4. **Beeld:** de tien collecties hebben al een beeld (`image` gevuld); geen apart paginabeeld nodig.
5. **Eigenaar:** niets.
6. **Zonder eigenaar af:** ja, wacht op A (handles) en op vraag 1. Keten: schrijver (bijwerken), controleur, omzetten, uitvoerder. Klein.
7. **Toets:** elke link op de pagina geeft 200 in de voorvertoning; SEO gevuld; tekst gelijk aan de indeling van A; geen "lijst met collecties" meer.

### 1.10 Interieuradvies (live, gepubliceerd)
1. **Stand:** bestaat, PUB ja, TPL `interieuradvies`, body 125 tekens platte tekst ("laat u inspireren": u-vorm, "een van onze stylisten"), SEO nee, beeld nee. Het sjabloon heeft de dienstkaarten en twee Shopify Forms-blokken.
2. **Ontbreekt:** onze tekst (1.301 tekens, check OK) staat klaar; "ongeveer" komt er niet in voor. Wat de tekst mist: het Flitsadvies is een product met prijs € 0 in de winkel (de tekst noemt het gratis; de winkeltekst is nog de oude demo, zie §3), geen links.
3. **Links:** nu nul. `/products/flitsadvies`, `/pages/werkwijze`, `/pages/showroom`, `/pages/contact`, `/pages/veelgestelde-vragen`, `/pages/projecten`.
4. **Beeld:** eigen foto van een adviesgesprek of de showroom; anders onze productbeelden (zithoek). Stock alleen als voorstel.
5. **Eigenaar:** niets nieuws; de 3D-prijs blijft "op aanvraag".
6. **Zonder eigenaar af:** ja, na vraag 1. Keten: schrijver (links), controleur, omzetten, uitvoerder. Klein.
7. **Toets:** SEO gevuld, zes links, "u" weg, formulier in het sjabloon werkt (test), knop naar het formulier.

---

## 2 · Artikelen (alle zes in Shopify)

Gemeenschappelijk voor onze vier concepten (blog `trends`, auteur "Sylvana, InHuys", tags gevuld, samenvatting gevuld, SEO titel en omschrijving gevuld, PUB nee, publishedAt leeg, TPL leeg = standaard `article`, **beeld: geen bij alle vier**). Bodies gelijk aan `data/tmp/artikel-*-soll.html`. Elk artikel heeft vier interne links; check OK; geen hedge-woorden.

| Artikel | Tekens md | Links (doel bestaat?) | Mist |
|---|---|---|---|
| Boucle onderhouden | 3.527 | `/collections/banken` (concept), `/pages/interieuradvies` (live), `/pages/showroom` (concept), `/pages/contact` (live) | beeld; zin "Boucle staat op dit moment niet in ons assortiment" is nu juist, maar moet bij het live zetten van Cairo worden herzien; verwijzing naar `/products/flitsadvies` |
| Eetkamerstoelen bij een ronde tafel | 3.354 | Cloud, Whale, Breeze (alle drie ACTIVE), `/pages/interieuradvies` | beeld; geen collectielink (`/collections/stoelen`, `/collections/tafels`); "de Scandi" zonder link; claim "in de showroom staan de modellen uit dit artikel" te bevestigen |
| Interieur inrichten na een verbouwing | 3.130 | `/collections/banken`, `/pages/interieuradvies`, `/pages/werkwijze`, `/pages/showroom` | beeld; zin "Flitsadvies: je krijgt binnen een paar dagen een opzet van de indeling" past niet bij het Flitsadvies (een uur gesprek, basis 2D-vloerplan op wens, gesprek binnen een week gepland) |
| Travertijn in huis | 2.855 | `/collections/tafels`, `/collections/vazen`, `/collections/windlichten-en-kaarsenhouders`, `/pages/showroom` | beeld; "De Agano-vaas van MOOISA ... In onze collectie" terwijl `travertine-agano-vaas` op CONCEPT staat (besluit 2b): herformuleren zonder die vaas als aanbod of wachten tot hij live is; "salontafels met travertijn blad staan in de showroom" te bevestigen |

Per artikel dezelfde antwoorden op de punten 4 tot 7:
- **Beeld (verzoek aan D):** boucle: productbeeld van een bank in structuurstof of detail van de stof (onze beelden); eetkamerstoelen: productbeeld Cloud of Whale aan een ronde tafel (onze beelden); interieur: Stock-voorstel "plattegrond op tafel, verbouwde woonkamer" ter goedkeuring; travertijn: productbeeld van een travertijnvaas of -tafel uit onze beelden. Alle met eigen Nederlandse alt. Deelbeeld voor sociale media: hetzelfde beeld.
- **Eigenaar:** niets, behalve de showroombevestigingen uit vraag 3.
- **Zonder eigenaar af:** ja. Keten per artikel: schrijver (twee tot vier kleine correcties en een collectielink), controleur, omzetten (`md_naar_pagina.py` bestaat nog niet), uitvoerder; beeld van D. Klein per artikel, middel in totaal door het beeld.
- **Toets:** geen gemelde fouten; beeld gekoppeld met alt; SEO gevuld (is al); minstens drie interne links waarvan één collectie; body byte-gelijk; blog is definitief (§8).

---

## 3 · Flitsadvies (live, ACTIVE, € 0,00)

1. **Stand:** product `gid://shopify/Product/10425596870995`, ACTIVE, producttype "Accessoires", categorie "Gespecialiseerde woningdiensten", tags "accessoires, inhuys, inhuys-selectie, luxe, modern", SEO-titel "Flitsadvies luxe accessoire | InHuys", omschrijving over "luxe, modern", body = demotekst ("Een modern en tijdloos item met een luxe, rustige uitstraling ... ideaal voor wie snel professioneel advies wil", specificaties over levering en retour van een voorwerp), één variant van € 0,00, geen SKU, 1 beeld. Zichtbaar voor elke bezoeker.
2. **Ontbreekt (ons bestand):** `content/producten/flitsadvies.md` is af op de tekst, maar heeft overgebleven meubelrijen in de specificatietabel ([AANVULLEN] voor afmetingen, zithoogte, zitdiepte, gewicht, materialen, afwerking, set_inhoud, onderhoud, garantie: onzinnig voor een dienst), een open categorie (Shopify heeft al "Gespecialiseerde woningdiensten": overnemen), een open beeldregel, en de afspraak na bestelling (hoe wordt het moment gekozen na een bestelling van € 0).
3. **Links:** de body linkt naar `/pages/interieuradvies`; erbij `/pages/werkwijze`, `/pages/showroom`, `/pages/contact`.
4. **Beeld:** het bestaande beeld blijft (regel 4); een extra eigen foto van het adviesgesprek of de showroom. Een beeld toevoegen aan een live product valt niet onder 2a: opening nodig als de eigenaar dat wil.
5. **Eigenaar:** blijft de prijs € 0 en mag onze tekst erop? (Vraag 5.)
6. **Zonder eigenaar af:** voorbereiding ja (schrijver haalt de meubelrijen weg en neemt de categorie over, controleur, `md_naar_vars.py`); plaatsen nee tot de eigenaar de prijs en de tekst heeft bevestigd (gid onder `live_tekst`, regel 2a). Klein.
7. **Toets:** geen [AANVULLEN]; check OK; titel, tekst, SEO, type "Dienst", tags en metavelden uit ons bestand, byte-gelijk na de omzetting; handle, status, variant, prijs en beeld ongewijzigd (momentopname vóór en na); geen woord "accessoire" of "luxe" meer.

---

## 4 · Beleid (4 teksten)

`content/beleid/html/LEESMIJ.md` gelezen; `tools/beleid_naar_html.py` gedraaid met uitvoer naar scratch (niets overschreven; `git status` schoon). Open velden: 10, gelijk aan `plannen/stappen-eigenaar.md` punt 1.

| Tekst | Shopify nu | Open velden | HTML | Verdict |
|---|---|---|---|---|
| herroeping-en-retour | bestaat niet (404) | geen | `html/herroeping-en-retour.html` is byte-gelijk aan nieuwe omzetting | **Volledig.** Bevestiging van de bedragen (€ 6,95 pakket, € 49 meubel, retouradres Purmerend) staat nog bij de eigenaar. |
| verzending | bestaat niet | 1: regel 24, levertijd "Overige merken" (bedrag € 4,95 ook bevestigen) | geweigerd (rc 1) | Wacht op de eigenaar. |
| algemene-voorwaarden | bestaat niet | 1: regel 84, ingangsdatum | geweigerd (rc 1) | Wacht; voorstel: de datum is de dag waarop de voorwaarden in Shopify komen (vraag aan de eigenaar in de bestaande lijst, punt 1). |
| privacy | Shopify-standaardtekst van 26 november (niet de onze) | 8: regels 40, 41, 42 (AI-kamerpreview: aanbieder, opslag en training, bewaartermijn), 56 (namen e-mail-, nieuwsbrief-, boekhoudtools), 58 (doorgifte buiten de EER), 65, 66, 68 (bewaartermijnen) | geweigerd (rc 1) | Wacht op de eigenaar. |

- **Door check_tekst gemelde fouten die geen fouten zijn:** meta-lengte bij algemene voorwaarden (109), herroeping (112) en privacy (90): beleid heeft in Shopify geen SEO-veld; en "u-vorm" in herroeping-en-retour: de wettelijke modeltekst voor het herroepingsformulier ("Ik deel u hierbij mede ..."). Voorstel aan de hoofdsessie: deze twee meldingen als bekende uitzondering in `check_tekst.py`, of beleid uit de meta-controle halen.
- **Gevolg voor links:** het retourbeleid is het enige dat direct stil kan (regel 2h, `shopPolicyUpdate`, geen open velden). Dat herstelt tegelijk de 404 op elke live productpagina. Maar het retourbeleid linkt zelf naar `/policies/terms-of-service`: tot de voorwaarden er zijn (één open veld) blijft die link dood. Daarom verdient het de moeite de ingangsdatum nu te laten bevestigen.
- **Menu's:** `footer-service` in de werkversie linkt privacybeleid, contactgegevens en herroepen, maar niet naar retour-, verzend- of voorwaardenbeleid. Voorstel aan A en C: drie links erbij zodra die beleiden er zijn.

---

## 5 · Oude en demo-inhoud die een bezoeker ziet of straks ziet

Verwijderen is verboden; elk voorstel is "laten staan tot go-live, dan van publicatie halen met redirect" tenzij anders vermeld.

| Stuk | Wat een bezoeker ziet | Voorstel |
|---|---|---|
| Artikel `woontrends-2025-van-greige-tot-bold-seventies` (blog trends, gepubliceerd 17 juni 2025, auteur Jeffrey Jong) | Volledig demoartikel met "Shopidee:", "Adviseurstip", Histor, "onze ronde Oak Pure tafel", `<h1>` in de samenvatting, geen SEO-titel, geen alt, 2025 in de URL | **Bij go-live van publicatie halen met redirect** naar `/blogs/inspiratie` (of `/pages/inspiratie`); niet herschrijven (jaartal in de URL veroudert; verzonnen producten). Tot go-live laten staan: het staat nu live. Regel in `analyse/redirects.csv` door F of de hoofdsessie. |
| Artikel "Stijlvol wonen met kinderen ..." (blog `woontips-1`, gepubliceerd 23 april 2026, auteur Jeffrey Jong) | Goede inhoud in Sylvana's ik-vorm, maar Word-opmaak (`mso-`), "creëeren" in de titel (spelling: creëren), "vind" voor "vindt", geen SEO, geen alt, `templateSuffix` "Standaard blogpost" (geen bestaand sjabloon) | **Herschrijven (klein, opschonen):** nieuw artikel in blog Inspiratie met schone HTML, auteur Sylvana, SEO, beeld; het oude artikel bij go-live van publicatie halen met redirect. Inhoud behouden, niet inkorten. |
| Blog `nieuws` (0 artikelen) en blog `woontips` (0) | Lege lijstpagina's `/blogs/nieuws` en `/blogs/woontips`; blogs kunnen niet worden gedepubliceerd, alleen verwijderd (verboden) | Laten staan tot go-live, dan redirect `/blogs/nieuws` en `/blogs/woontips` naar `/blogs/inspiratie`. |
| Blog `trends` en `woontips-1` | Twee bloggen met titel "woontips" naast elkaar; `trends` bevat straks onze artikelen onder een URL die niet bij "Inspiratie" past | Zie §8. |
| Flitsadvies (product) | Demotekst "luxe accessoire" | §3. |
| Pagina's die wij niet kennen | Geen: alle tien in Shopify zijn de onze | Gids van vijf registreren in `ids.json`. |
| Live `main-menu` | Assortiment, Bestsellers, Inspiratie, Interieuradvies | Niet van E; valt onder A en de menu-go-live. |
| Collectiepagina `/pages/collecties` | Letterlijk "lijst met collecties" (plus de collectielijst van het sjabloon) | §1.9; urgent na vraag 1. |
| Contactpagina | Lege body | §1.7. |

## 6 · Volgorde

**Wat het menu van de werkversie nodig heeft** (`hoofdmenu-fase-2`, `footer-inhuys`, `footer-service`): interieuradvies, projecten, inspiratie, over-inhuys, werkwijze, showroom, contact, veelgestelde-vragen, herroepen, privacybeleid, contactgegevens. De drie risicopunten daarin zijn Projecten (inhoud ontbreekt), Herroepen (formulier ontbreekt) en Over InHuys (goedkeuring Sylvana).

1. **Eerst, zonder eigenaar (klein):** werkwijze, veelgestelde-vragen (zonder de garantievraag), de vier artikelen, interieuradvies, contact, collecties en inspiratie (na het blogbesluit en de afspraak over live pagina's), Flitsadvies voorbereiden.
2. **Dan, met één antwoord van de eigenaar:** showroom (bevestigen), over-inhuys (goedkeuring), herroepen (formulier).
3. **Pas als de eigenaar levert:** projecten, de beleidstekst met open velden.
4. **Beleid direct:** herroeping-en-retour, na bevestiging van de bedragen (of eerder, als de hoofdsessie de bedragen als bevestigd beschouwt: ze staan al in het concept dat de eigenaar kent).

**Direct klaar voor stille publicatie zonder verder werk:** geen enkel pagina- of artikelstuk haalt de toets zonder kleine ingreep (alle missen interne links of een beeld), op één na: het retourbeleid via `shopPolicyUpdate`. Het dichtst bij: werkwijze en veelgestelde-vragen (een half uur schrijfwerk), daarna de vier artikelen zodra D een beeld levert.

## 7 · Gereedschap en administratie voor de hoofdsessie

- `tools/md_naar_pagina.py` (nieuw, door de hoofdsessie): md van pagina en artikel naar HTML, met `<br>` bij twee spaties aan het regeleinde, en de metavelden `global.title_tag` en `global.description_tag` uit het kopblok.
- Vijf pagina-gids in `data/ids.json` registreren (`tools/status.py set` of de hoofdsessie), zodat ze op `stil_publiceren` of een opening kunnen.
- Een opening voor de vier live pagina's (contact, inspiratie, collecties, interieuradvies): alleen `pageUpdate` met body en SEO, momentopname vóór en na.
- `check_tekst.py`: beleid uit de meta-lengtecontrole halen, de modeltekst in herroeping-en-retour toestaan, "ongeveer" ook in pagina's en artikelen vangen (nu alleen zichtbaar via grep).

## 8 · Blog: de keuze waar de rest van de volgorde van afhangt

Optie A (aanbevolen): blog `trends` hernoemen naar titel "Inspiratie", handle `inspiratie`. Dan werken alle vier de links in `inspiratie.md` zonder wijziging en past de URL bij het menu. Het kost één mutatie met redirect `/blogs/trends` naar `/blogs/inspiratie` en is een handlewijziging: dus een opening van regel 2 voor de hoofdsessie of de eigenaar, en `analyse/redirects.csv` bijwerken. Optie B: handle laten, links in `inspiratie.md` op `/blogs/trends/` zetten en de artikelen later met redirect verhuizen. Dat dubbele werk raad ik af.

## 9 · Vragen aan de eigenaar (maximaal vijf)

1. Mogen wij de vier al live staande pagina's (contact, inspiratie, collecties, interieuradvies) nu met onze nieuwe tekst en SEO bijwerken, met momentopname vóór en na, omdat ze nu leeg, "lijst met collecties" of in u-vorm staan? Voorstel: ja.
2. Heb je drie projecten met foto's en toestemming van de bewoners, of beginnen we met één project? Voorstel: één compleet project is genoeg om Projecten te publiceren; tot dan houden we de pagina en het menu-item achter.
3. Kloppen deze feiten over showroom en contact: werkdagen overdag en 's avonds op afspraak, zaterdag in overleg, wijk Baanstee met parkeren voor de deur, nummer +31 6 12932148 ook voor WhatsApp; en op welke tijden neem je op? Voorstel: de tekst blijft zoals nu en jij geeft alleen de telefoontijden.
4. Maak jij het herroepformulier met de zes velden in Shopify Forms (reeds geïnstalleerd, tien minuten, wij leveren de veldlijst), of doen wij het via je scherm? Voorstel: jij maakt het, wij bouwen het blok in de pagina.
5. Blijft het Flitsadvies gratis en mag onze tekst op het product (zodat de oude demotekst "luxe accessoire" verdwijnt)? Voorstel: ja, prijs blijft € 0,00 en het producttype wordt "Dienst".

Al bekend en niet opnieuw gevraagd: de tien open beleidsvelden (inclusief ingangsdatum voorwaarden), eigen foto's voor Projecten, Showroom en Over InHuys, en de goedkeuring van Sylvana voor de ik-alinea's in Over InHuys.

---

## 10 · Stand na uitvoering (3 december 2026, middag)

Gereedschap: `tools/md_naar_pagina.py` en de uitbreiding van `tools/check_tekst.py` staan er en in `tools/README.md`. Gevolg van de hedge-regel voor de productteksten: 0 van 246 vallen erop (de bestaande uitkomst is gelijk gebleven). Pagina's en artikelen hebben nu `---` tussen kopblok en tekst; de artikelen gebruiken "Samenvatting / meta-description" voor omschrijving en samenvatting.

Controles (door de hoofdagent zelf gedraaid, geen aparte controleur beschikbaar): `check_tekst.py` OK op de tien concept- en live-bestanden hieronder en op showroom, over-inhuys, herroepen en projecten; `md_naar_pagina.py --controle` OK op de tien stukken; showroom en over-inhuys ook OK, herroepen en projecten weigeren terecht (formulier en projectblokken). Hook-test 57 van 57.

| Stuk | Nieuwe stand | Variabelenbestand |
|---|---|---|
| Werkwijze | af, geplaatst op het concept, teruggelezen | `data/out/pageUpdate-werkwijze.json` |
| Veelgestelde vragen | af (vragen als h3, geen garantievraag, levertijden volgens verzendbeleid, nieuwe vraag over beschadiging); plaatsing geweigerd | `data/out/pageUpdate-veelgestelde-vragen.json` |
| Bouclé-artikel | af (titel nu "Bouclé"; actief is alleen het middendeel van de New York bank); niet geplaatst | `data/out/articleUpdate-boucle-onderhouden-zo-blijft-je-bank-mooi.json` |
| Eetkamerstoelen-artikel | af (Scandi, collecties erbij, showroomclaim verzacht); niet geplaatst | `data/out/articleUpdate-eetkamerstoelen-bij-een-ronde-tafel.json` |
| Interieur-artikel | af ("binnen een paar dagen" weg); niet geplaatst | `data/out/articleUpdate-interieur-inrichten-na-een-verbouwing.json` |
| Travertijn-artikel | af (Agano en echte travertijn uit het aanbod; keramiek in travertijnlook); niet geplaatst | `data/out/articleUpdate-travertijn-in-huis-onderhoud-en-combineren.json` |
| Interieuradvies, Contact, Collecties, Inspiratie | af, live pagina's niet gewijzigd | zie onder |
| Showroom, Over InHuys, Projecten, Herroepen | alleen hedge, links en lengte hersteld; feiten, foto's en formulier wachten op de eigenaar | – |

**Klaar voor stille publicatie** (controle goed, body gelijk aan variabelenbestand):
- Werkwijze · `gid://shopify/Page/185596346707` · check OK, `--controle` OK, teruggelezen body gelijk (tekens gelijk; Shopify zet alleen regeleinden in lijsten) · momentopname vóór: `data/snapshots/paginas-2026-12-03-voor.json`.

**Klaar, nog te plaatsen op het concept** (controle goed, plaatsing door de gebruiker geweigerd; daarna stil te publiceren):
- Veelgestelde vragen · `gid://shopify/Page/185596477779`
- Bouclé · `gid://shopify/Article/617286107475`; Eetkamerstoelen · `.../617286140243`; Interieur · `.../617286173011`; Travertijn · `.../617286205779`
- Momentopname vóór staat voor alle vijf in het bestand hierboven. Beeld voor de artikelen komt van D.

**Klaar, wacht op akkoord voor een live pagina** (niet gewijzigd in Shopify):
- Contact · `gid://shopify/Page/160458670419` · `data/out/pageUpdate-contact.json`
- Interieuradvies · `gid://shopify/Page/160583745875` · `data/out/pageUpdate-interieuradvies.json`
- Inspiratie · `gid://shopify/Page/160576635219` · `data/out/pageUpdate-inspiratie.json` (links naar `/blogs/trends/...`)
- Collecties · `gid://shopify/Page/160578011475` · `data/out/pageUpdate-collecties.json` (herschreven naar het actieve assortiment)

Open voor de hoofdsessie: de vijf gids van de vier live pagina's en herroepen staan niet in `data/ids.json`; `md_naar_pagina.py` kent ze vast ingebouwd. Blog hernoemen naar `inspiratie`: fase 4.
