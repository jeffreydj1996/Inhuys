# Plan: de nieuwe InHuys-site compleet maken vóór go-live

## Hervatten · 3 december 16:20 uur (na de gebruikslimiet)

De limiet is vervallen. De sessie staat opnieuw in planmodus (zet de moduskeuze naast het invoerveld op **Auto**, dan gebeurt dit niet meer). Er is niets half live blijven staan: alle tijdelijke lijsten in `data/ids.json` zijn leeg en alleen de ongepubliceerde thema-kopie was in bewerking.

**Sinds 15:30 uur af:** Verlichting en Kunstplanten met beeld stil live (elf zichtbare collecties bereikbaar), nieuw beeld voor Tafels, het mandaat van de eigenaar in `CLAUDE.md`, de uitsneden voor telefoon en deelbeeld.

**Gestopt op de limiet, werk bewaard:**
- Spoor B (filters): waardenlijsten, `tools/filterwaarden.py` en `data/filters/` staan er; nalopen van onzekere producten, definities en bestanden per product nog niet af.
- Spoor G (pop-up): `tools/combinaties.py`, `data/combinaties.json` en het onderdeel `thema/onderdelen/inhuys-compleet/` staan er, met drie proefafdrukken; verslag en verzoek aan C nog niet.
- Spoor C ronde 2 (thema): halverwege; `tools/theme_build.py` en twee onderdelen zijn gewijzigd, upload en meting nog niet bevestigd.

**Nu, na akkoord:**
1. De tussenstand vastleggen (commit en push).
2. De drie agents laten doorgaan waar ze stopten (zelfde agent, zelfde opdracht), met de aanvulling dat ze voor Shopify alleen lezen en schrijven via de twee toegestane hulpmiddelen gebruiken.
3. Hoogstens drie agents tegelijk, om de limiet niet opnieuw te raken; de zoekronde van 19:00 uur loopt met één batch tegelijk zolang thema, filters en pop-up nog lopen.
4. Stopt het werk opnieuw op de limiet, dan staat er een herinnering klaar voor kort na het vervallen en gaat het werk dan vanzelf verder.
5. Daarna volgt de rest van golf 2 en golf 3 zoals hieronder.

## Vervolg · stand 3 december 15:30 uur

De sessie is herstart en staat weer in planmodus. Het goedgekeurde plan hieronder blijft gelden; dit deel zegt wat af is en wat er nu volgt.

### Af (golf 0 en een groot deel van golf 1)

- **Productkaart 1:1** in de werkversie; het live thema zet de eigenaar zelf (de koppeling weigert schrijven naar het live thema).
- **Kapotte links** in twee live productteksten hersteld en op de winkel nagekeken.
- **Beveiliging:** regel 2h (stille publicatie) in `tools/guard_shopify.py`, 57 van 57 tests.
- **Stil gepubliceerd en bereikbaar (status 200):** pagina Werkwijze, de vier artikelen met beeld, en de negen collecties banken, stoelen, fauteuils, barkrukken, tafels, vazen, windlichten-en-kaarsenhouders, decoratie en kinderkamer.
- **Teksten:** nieuwe tekst op de live pagina's Contact, Interieuradvies, Inspiratie en Collecties, en op het concept Veelgestelde vragen. Omzetter `tools/md_naar_pagina.py`.
- **Structuur:** twaalf collecties op één producttype (Verlichting en Kunstplanten nieuw), type gelijkgetrokken op 29 live producten, 175 van 175 producten in precies één collectie, menu's van de werkversie, 14 redirectregels voor go-live.
- **Iconen:** 23 lijniconen in huisstijl, ingebouwd in de werkversie.
- **Thema ronde 1 (telefoon):** tikdoelen onder 44 px van 401 naar 1, tekst onder 14 px van 67 naar 0, contrastfouten naar 0, vertrouwensregel bij de koopknop en in de lade, echte koopknop in de vaste balk, dubbele beschrijving weg, demo-kaarten en grijze plaatshouders weg.
- **SEO:** werklijst en nulmeting (203 adressen ingediend, 0 geïndexeerd).

### Direct na akkoord (opruimen, 10 minuten)

1. `stil_publiceren` in `data/ids.json` leegmaken (de negen collecties staan al live); commit en push van het werk van spoor C, de momentopnames en het bord.
2. De afdrukken van spoor C bekijken en de belangrijkste naar de eigenaar sturen.
3. De twee nog niet geverifieerde menu-items (derde niveau) uitlezen en registreren; `footer-inhuys` afmaken.

### Golf 2 (hoogstens vier agents tegelijk; de hoofdsessie verdeelt, want agents kunnen zelf geen subagents starten)

| Spoor | Werk | Af als |
|---|---|---|
| B · Filters | Metavelden `inhuys.kleurfamilie` en `inhuys.materiaalgroep` met keuzelijst; vullen uit varianten en bestaande velden (concepten direct, live producten per batch onder regel 2a); klikroute voor Search & Discovery | Elk actief product heeft beide velden; de eigenaar kan de filters aanzetten |
| G · Pop-up | `data/combinaties.json` (twee tot vier bijpassende live producten per product) en het onderdeel `inhuys-compleet` | Tabel dekt alle actieve producten; onderdeel klaar voor C |
| C · Thema ronde 2 | Verzoeken van F (één h1, koppenvolgorde, FAQPage, Article, eigen productmarkering, openingstijden en prijsklasse eruit), body op de contactpagina, artikelbeeld naar 3:2, filterlade met gekozen filters en teller, pop-up inbouwen, bronbestanden van de lade in `data/theme-origineel`, koopknop hoger | Meting op de elf testpagina's schoon; pop-up en filters werken op de telefoon |
| D · Beeld | Collectiebeeld voor Verlichting en Kunstplanten (daarna stil publiceren), hoofdbeeld 4:5 voor de telefoon, deelbeeld 1200 x 630, lege alt op 5 eigen beelden | Geen collectie of artikel zonder beeld |
| E · Inhoud | Eén leesronde door de schrijver (opus) over de tien teksten; Veelgestelde vragen en de RETOUR-tekst in het thema gelijk met het retourbesluit | `check_tekst` en `md_naar_pagina --controle` zonder fouten |
| I · Productgegevens | Vanaf 19:00 uur: tweede zoekronde voor 93 teksten, batches van 10 | Loopt naast de rest, hoogstens twee batches tegelijk |

Na "akkoord retour" van de eigenaar: beleid omzetten, plaatsen onder regel 2h (`stil_beleid`), Veelgestelde vragen stil publiceren.

### Golf 3

Spoor H: `tools/site_test.py` (alle interne links, telefoon en desktop, fouten, teksten, markering), twee schone runs, en een eindronde door een verse agent die als klant op de telefoon bestelt tot aan de checkout. Daarna loopt de eigenaar de werkversie na.

### Wacht op de eigenaar

1. Live thema: Thema-instellingen > Product card > Aspect ratio > 1:1.
2. Retourvoorstel: eigen kosten, ophalen meubel € 125 ("akkoord retour" of een ander bedrag).
3. Showroom: adres, openingstijden en telefoontijden bevestigen; daarna stil publiceren.
4. Foto's: Projecten, Showroom, portret voor Over InHuys. Tot er een project is, gaat Projecten uit het menu van de werkversie.
5. Herroepformulier in Shopify Forms; Flitsadvies (prijs en tekst); de 10 open beleidsvelden; cookiebanner en de zwevende knop "Gratis adviesgesprek" verkleinen.
6. Meldingen in de app toestaan als een agent de Shopify-koppeling wil gebruiken; een geweigerde melding zet die agent stil.

### Verificatie van dit vervolg

- `data/ids.json`: `stil_publiceren`, `stil_beleid`, `naar_live`, `media_varianten` en `fase_ab` leeg; `guard_shopify.py --test` 57 van 57.
- Per spoor de meting uit zijn werklijst in `plannen/site-compleet/`; stand op `plannen/site-compleet/bord.md`.
- Elke golf: commit, push en een verslag van hoogstens 10 regels.

---

## Context

De eigenaar wil pas live met de nieuwe site als die compleet is: vindbaar (SEO), in de huisstijl, met goede foto's, alle pagina's aanwezig en onderling gelinkt, juiste collecties, duidelijke filters, goed leesbaar op de telefoon, iconen waar ze helpen, een pop-up met bijpassende producten, en zonder foutmeldingen. Meerdere agents werken tegelijk en stemmen af.

Aanleiding waren twee vragen: welke pagina's in het nieuwe format geven 404, en waarom lijken de foto's in de lijst niet volledig. Beide zijn gemeten (3 december, alleen lezen).

## Wat de metingen laten zien

- **404 in de werkversie (21):** 10 collecties, 6 pagina's (Over InHuys, Werkwijze, Showroom, Projecten, Veelgestelde vragen, Herroepen), 4 artikelen en het retourbeleid. Ze bestaan allemaal, maar zijn niet gepubliceerd; Shopify toont ongepubliceerde pagina's ook niet in de voorvertoning. Er zijn geen verkeerde handles gevonden.
- **404 op de live winkel (4 in klantzichtbare links):** twee productteksten linken naar een conceptproduct (`eetkamerstoel-panda-set-van-2`, `barkruk-cloud`); de merkenband van het live thema linkt naar twee collecties die niet bestaan (`jesper-home`, `mooisa`).
- **Foto's in de lijst:** de productkaart staat op 3:4 (`pcard_image_ratio`), de foto's zijn vierkant (1.199 van 1.200). Links en rechts valt samen 25% weg, op live en in de werkversie, in collecties, zoekresultaten en "Anderen bekeken ook". Geen kapotte beelden.
- **Thema:** Minimog 5.7.0. Winkelwagenlade aan; geen upsell of pop-up; de bouwstenen (blok `complementary`, `product-bundles`) bestaan. `icon-box` zonder beelden, vertrouwensregel alleen tekst. Filters: alleen standaardgroepen met Engelse namen ("Product type, Brand, Vendor, Size"); onze eigen metavelden zijn vrije tekst en dus niet als filter bruikbaar. Search & Discovery is geïnstalleerd.
- **Collecties:** de tien geplande bestaan en 175 van de 176 live producten zitten erin; 15 oude demo- en modelcollecties staan wel gepubliceerd, zonder SEO en beeld. Geen collectie voor verlichting of kunstplanten.
- **Pagina's:** alle tien bestaan in Shopify; `projecten` en `herroepen` bevatten plaatshouders, `contact` heeft een lege body. Beleid: alleen privacy en contact staan in Shopify.
- **Bestellingen:** 0. "Vaak samen gekocht" is nog niet uit cijfers te onderbouwen.
- **Controles:** beveiliging 37 van 37, redirects schoon, `check_tekst.py` 0 fouten.
- **Telefoon (390 px):** geen horizontale overloop; lopende tekst 16 px en goed leesbaar. Wel: de cookiebanner bedekt 53% van het scherm; de vaste koopbalk toont alleen Shop Pay (de koopknop erin is verborgen); de koopknop staat pas op 1,2 schermhoogte; alle voetlinks, "Filter", sorteren en de kaartknop zijn kleiner dan 44 px; merknaam op de kaart 12 px; voettekst heeft te weinig contrast (3,96). De beschrijving staat dubbel op de productpagina, de levertijd staat niet bij de koopknop, en bij kleurvarianten wisselt de foto niet bij tikken (gemeten op Ritz).
- **Filters in gebruik:** Producttype, Merk, Prijs, Beschikbaarheid. Geen kleur of materiaal; rommelige typen ("Vaas", "Vaas, pot", "Vazen"); geen knoppen met gekozen filters, geen teller; "Naar Naar"; de sorteerlijst begint met de taalkeuze.
- **SEO:** homepage heeft titel "InHuys" en drie h1 (twee leeg); omschrijving ontbreekt op `/collections/all` en de blog; FAQPage ontbreekt terwijl de productpagina een FAQ toont; kopvolgorde springt van h1 naar h3.
- **Zichtbare resten:** demo-artikelkaarten en grijze plaatshouders op de blog, de homepage ("Zo werken we") en "Waarom InHuys"; Engelse resten ("Scroll to Top", "Submit"); op desktop loopt de productpagina 30 px over. Geen Liquid-fouten, geen kapotte aanvragen.

## Besluiten van de eigenaar (3 december)

1. Productkaart 1:1 in de werkversie én in het live thema.
2. Pagina's, collecties, artikelen en beleid worden stil gepubliceerd zodra ze af en gecontroleerd zijn: bereikbaar via het eigen adres, niet in het huidige menu. Het nieuwe thema en de nieuwe menu's gaan pas live op "akkoord fase 4".
3. De pop-up heet "Maak het compleet"; bij genoeg bestellingen wordt het "Vaak samen gekocht".
4. Sfeerbeeld mag uit onze productbeelden, eigen foto's van de eigenaar, Adobe Stock en Adobe Firefly. Stock en gegenereerd beeld leggen wij eerst voor; gegenereerd beeld nooit als project of productfoto.
5. Tweede zoekronde voor de open specificaties start vanavond 19:00 uur; bij de gebruikslimiet gaat het werk verder zodra dat kan.
6. Het Minimog-thema is niet heilig: in de werkversie mogen themabestanden zelf worden aangepast en eigen HTML, Liquid en CSS worden ingevoegd.

**Wat besluit 6 voor het werk betekent**
- Waar een thema-instelling niet volstaat, bouwen wij een eigen onderdeel in plaats van om het thema heen te werken: eigen secties en snippets met de naam `inhuys-*` (koopblok op de telefoon, winkelwagenlade met "Maak het compleet", filterlade met gekozen filters en teller, voet, vertrouwensregel met iconen, blogkaarten), en één eigen stylesheet `inhuys.css` voor maten, contrast en tikdoelen.
- Bestaande Minimog-bestanden passen wij alleen aan waar een eigen onderdeel niet kan (bijvoorbeeld de kaart, de kop, de koppenvolgorde). Elk gewijzigd themabestand staat met reden in `analyse/07-thema-werkversie.md`, zodat een latere thema-update na te lopen is.
- Alles loopt via `tools/theme_build.py`, zodat de werkversie altijd opnieuw uit het origineel te bouwen is. Alleen de thema-kopie; het live thema krijgt uitsluitend de ene kaartinstelling uit stap 0.

## Organisatie

De hoofdsessie doet regie, verificatie en alles wat live raakt. Het werk gebeurt in sporen; per spoor één leidende agent (sonnet), die deeltaken aan eigen subagents geeft. Opus alleen voor eindteksten. Hoogstens vier sporen tegelijk in uitvoering.

**Afstemming tussen de agents**
- `plannen/site-compleet/bord.md`: per spoor de stand, vragen aan andere sporen en genomen besluiten. Elke agent leest het bord bij de start en schrijft bij het einde 5 tot 15 regels. Een vraag aan een ander spoor zet de hoofdsessie door naar die agent.
- `plannen/site-compleet/afspraken.md`: de gedeelde namen waar sporen op bouwen zonder op elkaar te wachten: collectie-handles, filtervelden en hun waarden, icoonnamen, namen van snippets en secties, kleuren en maten uit `brand-guide.md`.
- Eén eigenaar per bestand. Alleen spoor C wijzigt `tools/theme_build.py` en uploadt naar de thema-kopie. Andere sporen leveren onderdelen als losse bestanden in `thema/onderdelen/<naam>/` en een verzoek op het bord; spoor C bouwt ze in. `data/ids.json` wijzigt alleen via `tools/status.py` of de hoofdsessie.
- Elk spoor begint met een eigen controle van zijn gebied en een werklijst in `plannen/site-compleet/<spoor>.md` met per punt een toets waaraan het af is. De hoofdsessie keurt de werklijst; daarna uitvoering.

## Stap 0 · Direct (hoofdsessie en twee agents)

1. **Productkaart 1:1.** Werkversie: `pcard_image_ratio` op `1/1` in `tools/theme_build.py`, bouwen, uploaden, schermafdrukken vóór en na op telefoon en desktop. Live thema: eenmalige opening onder regel 2d (`themeFilesUpsert`, alleen `config/settings_data.json`); het live bestand wordt gelezen, alleen deze ene waarde wijzigt, momentopname vóór en na, daarna is de lijst weer leeg.
2. **Twee kapotte links in live productteksten.** `eetkamerstoel-panda-blauw-van-coco` en `keukenbarkruk-japandi-set-van-2`: link weg, tekst blijft (`tools/links_live.py`), gids tijdelijk onder `live_tekst` (regel 2a), byte-voor-byte verificatie.
3. **Administratie rechtzetten:** `plannen/stappen-eigenaar.md` (9 live producten zonder voorraad, niet 2), `data/status.csv` gelijk met `live_actief`, verslagregel in `tools/orderchamp_ronde.py` voor de 21 oude concepten met een gedeeld artikelnummer, `tools/README.md`, `plannen/fase-4.md` secties 2 en 4.
4. **Regel 2h en de beveiliging** (zie "Openingen").
5. Bord, afspraken en de werklijsten per spoor.

## De sporen

**A · Structuur, collecties en links**
- Collectie-indeling vastleggen: de tien bestaande, plus Verlichting en Kunstplanten als die genoeg producten hebben; beelden blijven onder Decoratie. Producttypen gelijktrekken ("Vaas", "Vaas, pot", "Barstoel", "Keukenbarstoel").
- Elke collectie op regels (type of tag), zodat de zondagse ronde nieuwe producten vanzelf plaatst; sortering, beeld, tekst en SEO per collectie. Maatwerk: vullen of uit de structuur.
- De 15 oude demo- en modelcollecties: per stuk behouden, samenvoegen of op de lijst voor go-live (van publicatie halen en redirect); verwijderen blijft verboden.
- Menu's van de werkversie (`hoofdmenu-fase-2`, `footer-inhuys`, `footer-service`) en de pagina `/collections`.
- Linkmatrix: elke pagina, collectie en elk artikel is vanaf minstens twee andere plekken bereikbaar; kruimelpad overal.

**B · Filters**
- Filterset per collectie: Kleur (kleurfamilies, geen 60 losse namen), Materiaal, Soort, Maat of zitplaatsen waar zinvol, Prijs, Op voorraad.
- Bron: nieuwe metavelden met keuzelijst (`inhuys.kleurfamilie`, `inhuys.materiaalgroep`), gevuld door een script uit de bestaande velden en varianten, nagelopen door een agent. Live producten: gids per batch tijdelijk onder `live_tekst` (regel 2a, alleen metavelden).
- Search & Discovery: welke filters aan staan kan alleen in de app. Wij leveren de klikroute; de eigenaar zet ze aan (10 minuten), of geeft aan dat wij het via zijn scherm doen.
- Thema: Nederlandse namen, lade op de telefoon met teller en "wis filters", gekozen filters als knoppen boven de lijst; demowaarden ("Gingham, flannel, floral", Engelse kleurenlijst) weg.

**C · Thema, huisstijl en telefoon**
- Werklijst uit de telefoonmeting: tikdoelen naar 44 px (voet, filterknop, sorteren, kaartknop, hamburger), kleine tekst op de kaart naar 14 px, contrast van voet en voorraadmelding naar 4,5:1, overloop op desktop weg.
- Productpagina op de telefoon: koopknop hoger, de vaste koopbalk met de echte koopknop, levertijd en retour bij de koopknop, de dubbele beschrijving weg, foto wisselt mee met de gekozen kleur, "Andere uitvoeringen" als knoppen van 44 px.
- Winkelwagenlade: aantal aanpasbaar, levertijd zichtbaar, vertrouwensregel.
- Mobiele onderbalk: tekst bij de vier iconen of weg.
- Engelse standaardteksten, plaatshouders, Liquid- en consolefouten: nul.
- Huisstijl doorgevoerd in elk sjabloon (kleuren, EB Garamond en Jost, witruimte, knoppen), ook zoekpagina, lege winkelwagen, 404-pagina en wachtwoordloze accountpagina's.
- Snelheid: beelden op maat en lui laden, geen verspringende lay-out.
- Inbouwen van wat D, G en B aanleveren.

**D · Beeld en iconen (Adobe)**
- Eén iconenset in huisstijl als SVG (één lijndikte, merkbruin): levering, retour, veilig betalen, showroom, advies, maatwerk, materiaal, onderhoud, afmeting, telefoon, e-mail, WhatsApp, filter, zoeken. Gemaakt via de Adobe-koppeling waar tekenen met de hand tekortschiet; geleverd als snippet `inhuys-icoon`. Plaatsen: vertrouwensregel bij de koopknop, "Waarom InHuys", voet, contact, filters.
- Sfeerbeeld per plek (homepage, collecties, pagina's, artikelen, deelbeeld voor sociale media): eerst uit onze productbeelden; wat ontbreekt als voorstel uit Stock of Firefly, met het beeld erbij, aan de eigenaar.
- Lijst van eigen foto's die de eigenaar moet aanleveren (Projecten, Showroom, Over InHuys).
- Producten met minder dan drie beelden (20) en de 5 lege alt-teksten.

**E · Inhoud en pagina's**
- Alle tien pagina's af: plaatshouders weg (`projecten`, `herroepen`), `contact` gevuld, `inspiratie` en `interieuradvies` op lengte; vier artikelen met beeld; het oude demo-artikel ("Shopidee") en het losse artikel in `woontips-1` op de lijst voor de eigenaar.
- Beleid: retourbeleid is volledig; de andere drie wachten op de 10 open velden.
- Flitsadvies: prijs en tekst (eigenaar).
- Per stuk: schrijver, controleur, `md_naar_vars.py`, uitvoerder; daarna stille publicatie door de hoofdsessie (regel 2h).

**F · SEO en techniek**
- Per sjabloon: titel, omschrijving, één h1, koppenvolgorde, canonical, deelbeeld.
- Gestructureerde gegevens: Product, BreadcrumbList, Organization, FAQPage, Article; toets met de Rich Results Test.
- Alt-teksten, interne links (met A), `analyse/redirects.csv` bijgewerkt voor alles wat verandert.
- Snelheid op de telefoon (PageSpeed) vóór en na; Search Console-nulmeting (`/meting`, seo-meter).
- Homepagetitel en -omschrijving: voorstel klaar; de eigenaar zet ze in Voorkeuren.

**G · Pop-up "Maak het compleet"**
- Combinaties in `data/combinaties.json`: per live product twee tot vier bijpassende live producten met voorraad. Regels eerst (zelfde lijn: bank met ottomaan en delen, stoel met tafel, zelfde materiaal of kleurfamilie), daarna nagelopen door een agent. Geen wijziging aan producten: de tabel gaat als snippet in de thema-kopie, zoals `inhuys-uitvoeringen`.
- Gedrag: na "In winkelwagen" opent de lade met het toegevoegde product en daaronder "Maak het compleet" met een knop per product. Op de telefoon een paneel van onderaf, te sluiten, nooit bij het laden van de pagina.
- De zondagse ronde werkt de tabel bij (stap in `/orderchamp-ronde`). Zodra er bestellingen zijn: aanvullen uit verkoopcijfers en de titel wijzigen.

**H · Test en eindoordeel (onafhankelijk van de bouwers)**
- `tools/site_test.py`: loopt in de voorvertoning alle interne links na, op telefoon en desktop, en meldt 404's, consolefouten, Engelse of ontbrekende teksten, overloop, kleine tekst en tikdoelen, ontbrekende titel, h1 of gestructureerde gegevens, afgesneden kaartbeelden.
- Draait na elke golf; twee schone runs op rij is de eis voor "compleet".
- Eindronde door een tweede, verse agent die de site als klant doorloopt op de telefoon (zoeken, filteren, product kiezen, in winkelwagen, pop-up, tot aan de checkout) en schermafdrukken levert.

**I · Productgegevens (vanaf 19:00 uur)**
- Tweede zoekronde voor de 93 teksten met open specificaties, meubels eerst, batches van 10 met de bestaande keten (onderzoeker, schrijver, controleur, uitvoerder). Wat onvindbaar blijft krijgt de aantekening "niet opgegeven door de fabrikant" in het feitenbestand, zodat het niet opnieuw wordt gezocht.

## Volgorde

| Golf | Tegelijk | Af als |
|---|---|---|
| 0 | Stap 0, werklijsten per spoor | Kaart 1:1 live en in de werkversie; links hersteld; bord en afspraken staan |
| 1 | A, C (telefoon), D (iconen), E, F | Collectie-indeling vast; pagina's af; iconenset klaar |
| 2 | B, G, D (sfeerbeeld), stille publicatie | Filters werken; pop-up werkt; 0 × 404 in de werkversie |
| 3 | H, herstel, tweede test | Twee schone testruns; eindronde als klant |
| 4 | Eigenaar loopt de werkversie na op zijn telefoon | "akkoord fase 4": publicatie volgens `plannen/fase-4.md` |

Elke golf eindigt met commit en push en een verslag van hoogstens 10 regels. Stopt het werk op de gebruikslimiet, dan staat er een herinnering klaar voor kort na het vervallen van de limiet.

## Openingen in de beveiliging (akkoord met dit plan)

- **Regel 2d, eenmalig:** `themeFilesUpsert` op het live thema, alleen `config/settings_data.json`, alleen `pcard_image_ratio`.
- **Regel 2a, tijdelijk per batch:** live producten onder `live_tekst` voor de twee links en voor de filtermetavelden.
- **Nieuwe regel 2h, stille publicatie:** alleen de gids onder `stil_publiceren` in `data/ids.json` (pagina's, collecties, artikelen) mogen gepubliceerd worden, en `shopPolicyUpdate` voor een beleid waarvan de HTML geen open velden heeft. Voorwaarde per stuk: controleur GOED en momentopname vóór en na. Thema, live menu's, handles, redirects, prijzen, voorraad en verwijderen blijven onder regel 2. `tools/guard_shopify.py` krijgt hiervoor tests.
- **Agents:** de spoorleiders zijn algemene agents met een vaste opdracht per spoor in `templates/`; er komen geen nieuwe agents met eigen schrijfrechten bij.

## Wat op de eigenaar wacht

1. De 10 open beleidsvelden (verzending, voorwaarden, privacy).
2. Eigen foto's voor Projecten, Showroom en Over InHuys.
3. Filters aanzetten in Search & Discovery (klikroute volgt), homepagetitel in Voorkeuren, cookiebanner inkorten (Instellingen > Klantprivacy; bedekt nu 53% van het telefoonscherm).
4. Flitsadvies: prijs en tekst. Herroepformulier (Shopify Forms).
5. De punten uit de Orderchamp-ronde (`plannen/stappen-eigenaar.md`, punt 11) en de merkenband in het live thema (twee dode links; verdwijnt met het nieuwe thema).

## Verificatie

- Na stap 0: schermafdruk van een collectie op live en in de werkversie toont de hele foto; de twee productpagina's hebben geen link naar een concept meer.
- Per golf: `tools/site_test.py` op de voorvertoning; `guard_shopify.py --test`; `redirects_check.py`; `check_tekst.py`.
- Eind: 0 × 404, 0 consolefouten, 0 Engelse teksten, elke pagina titel, omschrijving en één h1, gestructureerde gegevens geldig, PageSpeed mobiel gemeten vóór en na, filters en pop-up doorlopen op de telefoon; alle tijdelijke lijsten in `data/ids.json` leeg.
