# E · Niet bellen (21 december 2026)

Besluit eigenaar 21 december 2026 (`CLAUDE.md`, schrijfregels, "Contact"): InHuys wil niet gebeld worden. Vragen gaan via WhatsApp, het formulier of e-mail. Het nummer +31 6 12932148 staat alleen nog bij WhatsApp; geen `tel:`-link, ook niet in het thema of in gestructureerde gegevens.

Stand: de teksten in de repo zijn aangepast en de variabelenbestanden staan klaar. Er is niets in Shopify geplaatst en niets aan het thema gewijzigd. Deel B is werk voor het thema-spoor (C).

## A. Gewijzigd in de teksten

Tien bestanden, veertien regels. Koppen en opbouw zijn gelijk gebleven, op één kop na (contact, regel 12).

### Pagina's (`content/paginas/`, 6 bestanden)

| Bestand | Regel | Oud | Nieuw |
|---|---|---|---|
| `contact.md` | 10 | Stuur een bericht via het formulier, of bel of app ons. | Stuur een bericht via het formulier, of stuur ons een WhatsApp. |
| `contact.md` | 12 | `## Adres, telefoon en e-mail` | `## Adres, WhatsApp en e-mail` |
| `contact.md` | 16 | +31 6 12932148 (bellen en appen) · info@in-huys.nl | WhatsApp: +31 6 12932148 · info@in-huys.nl |
| `showroom.md` | 30 | Bel, app of mail om een moment te kiezen, of stuur een bericht via de pagina Contact. | Stuur een WhatsApp of mail om een moment te kiezen, of stuur een bericht via de pagina Contact. |
| `showroom.md` | 32 | - Telefoon en WhatsApp: +31 6 12932148 | - WhatsApp: +31 6 12932148 |
| `veelgestelde-vragen.md` | 36 | Bel, app of mail en we plannen een moment, ook buiten kantoortijden. | Stuur een WhatsApp of mail en we plannen een moment, ook buiten kantoortijden. |
| `over-inhuys.md` | 34 | +31 6 12932148 · info@in-huys.nl | WhatsApp: +31 6 12932148 · info@in-huys.nl |
| `interieuradvies.md` | 30 | Vul het formulier in of bel +31 6 12932148. | Vul het formulier in of stuur een WhatsApp naar +31 6 12932148. |
| `herroepen.md` | 46 | Mail naar info@in-huys.nl of bel +31 6 12932148. | Mail naar info@in-huys.nl of stuur een WhatsApp naar +31 6 12932148. |

### Artikelen (`content/inspiratie/`, 0 bestanden)

Geen treffers in de vier artikelen.

### Beleid (`content/beleid/`, 4 bestanden; concepten, niet geplaatst)

| Bestand | Regel | Oud | Nieuw |
|---|---|---|---|
| `herroeping-en-retour.md` | 102 | Mail naar info@in-huys.nl of bel +31 6 12932148. | Mail naar info@in-huys.nl of stuur een WhatsApp naar +31 6 12932148. |
| `verzending.md` | 51 | Mail naar info@in-huys.nl of bel +31 6 12932148. | Mail naar info@in-huys.nl of stuur een WhatsApp naar +31 6 12932148. |
| `algemene-voorwaarden.md` | 16 | - Telefoon: +31 6 12932148 | - WhatsApp: +31 6 12932148 |
| `algemene-voorwaarden.md` | 64 | per e-mail naar info@in-huys.nl of telefonisch. | per e-mail naar info@in-huys.nl of via WhatsApp op +31 6 12932148. |
| `privacy.md` | 16 | Netwerk 124, 1446 WR Purmerend · info@in-huys.nl · +31 6 12932148 | Netwerk 124, 1446 WR Purmerend · info@in-huys.nl · WhatsApp: +31 6 12932148 |

Bewust niet gewijzigd:

- `algemene-voorwaarden.md` regel 24: "elke overeenkomst op afstand tussen jou en ons via www.in-huys.nl, per e-mail of telefonisch". Dit biedt geen bellen aan maar bepaalt waarvoor de voorwaarden gelden; het woord schrappen maakt de reikwijdte smaller. Keuze voor de eigenaar.
- `privacy.md` regels 25 en 51 en `verzending.md` regel 42: het telefoonnummer van de klant (gegevens die worden verwerkt; de vervoerder die een leverdag afspreekt).
- `content/beleid/html/*.html`: de oude HTML van 23 november bevat nog "of bel +31 6 12932148" (herroeping regel 41, verzending regel 26), "Telefoon:" en "of telefonisch" (algemene voorwaarden regels 6 en 32) en het losse nummer (privacy regel 4). Die map mag volgens `LEESMIJ.md` niet geplakt worden; `beleid_naar_html.py` maakt nieuwe HTML uit de md zodra de open velden zijn ingevuld. Voor `herroeping-en-retour.md` werkt het script nu al, maar de nieuwe uitvoer wijkt ook op andere regels af van de oude HTML, dus die is niet overschreven.

### Productteksten (`content/producten/`, 0 bestanden)

Geen treffers op `bel`, `bellen`, `telefoon`, `12932148` of `tel:` (alleen het woord "titel:" in de vaste regel "Zin onder de titel:").

### Controle

- `check_tekst.py`: de zes pagina's en `verzending.md` zijn OK. De drie andere beleidsteksten geven dezelfde zes meldingen als vóór deze wijziging (meta-omschrijving korter dan 120 tekens, drie keer; open veld `[AANVULLEN]`, twee keer; de u-vorm in het wettelijke modelformulier voor herroeping). Geen nieuwe melding.
- `md_naar_pagina.py --controle`: vijf pagina's OK. `herroepen.md` wordt geweigerd om de plaatshouder voor het formulier op regel 36, die er al stond; daarvoor is geen variabelenbestand gemaakt.
- Plaatslijst: `data/tmp/e/plaatsen-niet-bellen.csv`, zes regels. Gepubliceerd (uitgelezen 21 december): `contact` en `interieuradvies`. Concept: `showroom`, `veelgestelde-vragen`, `over-inhuys`, `herroepen`. De variabelenbestanden staan in `data/out/pageUpdate-<handle>.json`.

## B. Voor het thema-spoor: plekken met bellen of het telefoonnummer

Niets hiervan is gewijzigd. Gezocht in `tools/theme_build.py`, `thema/onderdelen/` en `tools/pages.py` op `bel`, `bellen`, `telefoon`, `tel:`, `12932148`, `telephone` en `phone`. Treffers met "op de telefoon" in de betekenis van het kleine scherm (CSS, JS en logregels) zijn weggelaten.

### B1. `tools/theme_build.py` (8 plekken in de bouw)

| Nr | Regel | Plek | Wat er nu staat | Voorstel |
|---|---|---|---|---|
| 1 | 39 | Thema-instelling | `cur["contact_phone_number"] = "+31 6 12932148"` | Leegmaken; deze instelling voedt het nummer in de bovenbalk en in themablokken met `show_phone`. |
| 2 | 62 | Bovenbalk (topbar) | `show_email = True; show_phone_numb = True` | `show_phone_numb` uit, zodat het nummer niet in de bovenbalk staat. |
| 3 | 75 | Voet, showroomblok (`VOET_SHOWROOM`) | `<li><a href="tel:+31612932148">+31 6 12932148</a></li>` | Regel weg; de WhatsApp-regel op 77 (`https://wa.me/31612932148`) blijft en kan het nummer als tekst krijgen. |
| 4 | 283 | Contactpagina, inleiding van het themaformulier | "Stuur een bericht, of bel of app +31 6 12932148. We reageren binnen twee werkdagen." en `"show_phone": True` (telefoonveld in het formulier) | Tekst: "Stuur een bericht, of stuur een WhatsApp naar +31 6 12932148." Het veld: zie de vraag onder B5. |
| 5 | 284 | Contactpagina, tekstblok "Contact" | "+31 6 12932148 (bellen of WhatsApp)\ninfo@in-huys.nl" | "WhatsApp: +31 6 12932148". In ronde 2 (regel 735) is dit blok vervangen door `inhuys-pagina`; nagaan of het nog in de uitvoer komt. |
| 6 | 432 | Gestructureerde gegevens, LocalBusiness | `"telephone": "+31612932148",` | Regel weg (geen `telephone` in de markup). |
| 7 | 695 | CSS-masker voor iconen bij links | `("telefoon", 'a[href^="tel:"]')` in de lijst naast e-mail, WhatsApp en plaats | Het paar voor `tel:` weg zodra er geen `tel:`-link meer bestaat. |
| 8 | 1074 | Meta-omschrijving van `/policies/contact-information` | "Contactgegevens van InHuys: bel, mail of stuur een bericht. Je kunt ook langskomen in de showroom in Purmerend, op afspraak." | "Contactgegevens van InHuys: stuur een WhatsApp, een e-mail of een bericht. ..." |

Ter informatie, geen wijziging nodig: regel 88 zet in het voetblok `show_phone` al op `False`; regel 37 houdt de WhatsApp-link van het thema aan.

Logregels die bellen of het nummer beschrijven en na de wijziging niet meer kloppen (ook in `analyse/07-thema-werkversie.md` bij te werken): 43 ("telefoonnummer en e-mail ingevuld"), 89 ("showroomblok in de voet met telefoon ... (tel:, mailto:, wa.me, kaartlink)"), 286 ("telefoonveld aan, blokken met showroomadres en contactgegevens"), 461 ("LocalBusiness-markup (naam, ..., telefoon, werkgebied)"), 738 ("daarna telefoon, e-mail, WhatsApp, adres en 'op afspraak' als tikbare regels met iconen"), 1508 ("de lijst met iconen (telefoon, e-mail, WhatsApp, adres, showroom)").

### B2. `thema/onderdelen/` (5 plekken)

| Nr | Bestand en regel | Plek | Wat er nu staat | Voorstel |
|---|---|---|---|---|
| 9 | `inhuys-pagina/inhuys-pagina.liquid:38` | Contactlijst met iconen | `<li><a href="tel:+31612932148">{%- render 'inhuys-icoon', naam: 'telefoon', maat: 24 -%}<span>+31 6 12932148</span></a></li>` | Regel weg; op regel 40 de WhatsApp-regel het nummer als tekst geven ("WhatsApp: +31 6 12932148"). |
| 10 | `inhuys-pagina/inhuys-pagina.liquid:55` | Contactformulier, veld telefoon | `<input type="tel" ... name="contact[phone]" autocomplete="tel" ...>` | Zie de vraag onder B5 (het nummer van de klant). |
| 11 | `inhuys-schema/inhuys-schema.liquid:182` | Gestructureerde gegevens, LocalBusiness | `"telephone": "+31612932148",` | Regel weg. |
| 12 | `inhuys-icoon/inhuys-icoon.liquid:28` | Icoon | `when 'telefoon'` | Mag blijven als ongebruikt icoon, of weg samen met `svg/telefoon.svg`. |
| 13 | `inhuys-icoon/LEESMIJ.md:23` | Iconenlijst | "telefoon: telefoonnummer (voet, contact)" | Bijwerken; ook `plannen/site-compleet/afspraken.md` regel 18 noemt het icoon `telefoon`. |

### B3. `tools/pages.py` (7 regels; de fase 2-bron van de paginateksten)

De md-bestanden in `content/paginas/` zijn nu de bron. Wie dit script opnieuw draait, zet de oude zinnen terug.

| Nr | Regel | Pagina | Wat er nu staat |
|---|---|---|---|
| 14 | 40 | showroom | "... Bel, app of mail om een moment te kiezen ..." |
| 15 | 41 | showroom | "Telefoon en WhatsApp: +31 6 12932148" |
| 16 | 57 | over-inhuys | "... btw NL8680053B01<br>+31 6 12932148 · info@in-huys.nl" |
| 17 | 84 | veelgestelde-vragen | "Bel, app of mail en we plannen een moment, ook buiten kantoortijden." |
| 18 | 108 | interieuradvies | "Vul het formulier in of bel +31 6 12932148." |
| 19 | 111 | contact | "Stuur een bericht via het formulier, of bel of app ons." |
| 20 | 112 | contact | "InHuys bij Kluster<br>Netwerk 124, 1446 WR Purmerend<br>+31 6 12932148 · info@in-huys.nl<br>Showroom op afspraak" |

### B4. Nagekeken, geen treffer in de bronnen van de repo

- Vertrouwensregel (`thema/onderdelen/inhuys-vertrouwen/inhuys-vertrouwen.liquid`): bedenktijd, retourbeleid en veilig afrekenen; geen bellen, geen nummer.
- Tekst bij levering en retour op de productpagina (`theme_build.py` regels 247 en 262, "Levering, retour en advies"): verwijst naar de veelgestelde vragen; geen bellen, geen nummer.
- Kaarten van de adviespagina (`theme_build.py` regels 312 tot 323): knoppen "Vraag het 3D-ontwerp aan", "Plan een Flitsadvies", "Plan een gesprek"; geen bellen, geen nummer.
- Aankondigingsbalk (regel 56): "Showroom in Purmerend · bezoek op afspraak"; geen nummer.

Dit is de stand van de bronnen. Themabestanden die `theme_build.py` niet schrijft (de oorspronkelijke Minimog-secties en de taalbestanden) zijn hier niet doorzocht; het thema-spoor kan na de bouw in de uitvoer zoeken op `tel:` en `12932148`.

### B5. Vraag bij de uitvoering

Het contactformulier vraagt de klant om een telefoonnummer (`show_phone: True` op regel 283 en het veld in `inhuys-pagina.liquid:55`). Dat is het nummer van de klant en valt strikt genomen buiten het besluit. Wie niet belt, heeft het veld alleen nodig voor WhatsApp; het kan dan "WhatsApp-nummer (niet verplicht)" heten of vervallen. Keuze voor de hoofdsessie.

## C. Nog buiten de repo

- De live pagina's `contact` en `interieuradvies` tonen de oude zinnen tot de klaargezette tekst is geplaatst.
- Het live thema (voet, bovenbalk, contactpagina) zet de eigenaar zelf of het gaat mee in fase 4; wij schrijven niet naar het live thema (regel 2i).
- Thema-instellingen, het Shopify-contactadres en de winkelgegevens (Instellingen > Winkelgegevens > Telefoon) voeden `/policies/contact-information`; dat nummer beheert de eigenaar.
