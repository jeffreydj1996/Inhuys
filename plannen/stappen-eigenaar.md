# Stappen voor de eigenaar · stand 3 december 2026

Wat alleen jij kunt doen voordat de werkversie live kan. In deze volgorde; bij elke stap staat waar het in Shopify zit en wat er klaarligt.
Details: `analyse/20-open-punten-2026-11-23.md`, `plannen/fase-4.md` (draaiboek in sectie 7).

## 1 · Open velden in het beleid aanleveren (10)

Stuur de antwoorden in de chat; wij zetten ze in `content/beleid/*.md` en maken nieuwe HTML. Tot dan: **niet plakken** (zie `content/beleid/html/LEESMIJ.md`).

| Nr | Beleid | Vraag |
|---|---|---|
| 1 | Algemene voorwaarden | Op welke datum gaan de voorwaarden in? |
| 2 | Verzending | Levertijd voor "Overige merken" (€ 4,95 per bestelling in Nederland). Klopt dat bedrag? |
| 3 | Privacy | AI-kamerpreview: welke aanbieder verwerkt de foto en waar? |
| 4 | Privacy | AI-kamerpreview: wordt de foto opgeslagen, waarvoor, en wordt hij gebruikt om modellen te trainen? |
| 5 | Privacy | AI-kamerpreview: bewaartermijn van de foto en van het gegenereerde beeld |
| 6 | Privacy | Namen van de e-mail-, nieuwsbrief- en boekhoudtools |
| 7 | Privacy | Doorgifte buiten de EER: per partij gecontroleerd dat er standaardcontractbepalingen zijn? |
| 8 | Privacy | Bewaartermijn van contactformulieren, e-mail en klachten |
| 9 | Privacy | Bewaartermijn van de gegevens van een adviestraject |
| 10 | Privacy | Bewaartermijn van foto's voor de AI-kamerpreview (zelfde als 5, in de tabel) |

Bevestig ook de bedragen in het retourbeleid: retour pakket € 6,95, retour meubel € 49, retouradres Purmerend.

## 2 · Beleid plakken

Shopify-beheer > Instellingen > Beleid. Per beleid de HTML uit `content/beleid/html/` plakken via de knop "HTML tonen" (`<>`):
retourbeleid = `herroeping-en-retour.html` (nu al volledig), verzendbeleid = `verzending.html`, algemene voorwaarden = `algemene-voorwaarden.html`, privacybeleid = `privacy.html`.
Elke productpagina linkt naar het retourbeleid; dat bestaat nu nog niet (404).

## 3 · Verzending

Instellingen > Verzending en bezorging > Algemeen profiel: alleen Nederland; zones EU en Internationaal uit. Controleer het tarief met een testadres in de checkout.

## 4 · Cookiebanner

Instellingen > Klantprivacy > Cookiebanner: de tekst inkorten tot één of twee zinnen. Op de telefoon beslaat de banner nu 53 % van het scherm (meting 3 december).

## 5 · Herroepknop

De conceptpagina `/pages/herroepen` heeft de tekst en een link in de footer van de werkversie. Nodig: een formulier (Shopify Forms, gratis) of een app, plus de link in de orderbevestiging (Instellingen > Meldingen > Orderbevestiging).

## 6 · Flitsadvies

De winkel toont € 0,00 en een oude demotekst. Geef door: de prijs, en of onze tekst (`content/producten/flitsadvies.md`) erop mag. Dan zetten wij het product onder `live_tekst`.

## 7 · Homepage in Google

Online winkel > Voorkeuren: titel en meta-omschrijving van de homepage. Het voorstel staat in `analyse/07-thema-werkversie.md` onder "Nog te doen buiten het thema".

## 8 · Kleurnamen in Orderchamp

De werkversie vertaalt de namen (Omber → Umber, room → Crème). De checkout, de orderbevestiging en e-mails tonen de Orderchamp-namen. Aanpassen kan alleen in de Orderchamp-app of via de leveranciers. Na de Orderchamp-ronde gaat het om 62 live producten; de lijst staat in `analyse/18-winkelcontrole-2026-12-01.txt`.

## 9 · Besluiten uit fase 4

- 9 live producten hebben geen voorraad (stand 1 december, uitlezing `data/orderchamp/media-2026-12-01.json`): zes zijn dubbelen zonder eigen tekst (drie Breeze-stoelen, twee Safiya, Luna mink); daarnaast Artboard, Cloud karamel set van 2 en Flitsadvies (een dienst). Live laten met "uitverkocht", of naar concept?
- Dunne collecties (Windlichten en kaarsenhouders heeft 2 producten): publiceren of wachten?
- Garantie (alleen wettelijk) en de levertijd per merk.
- Raffles: maat S (€ 129,95) is in Orderchamp duurder dan L (€ 119,95). Klopt dat?
- Dubbele producten verwijderen in de Orderchamp-app (`analyse/11-dubbele-producten.md`).

## 10 · Akkoord op fase 4 (publicatie)

Fase 4 volgt pas als de site compleet is: twee schone testruns en een eigen rondgang op de telefoon (`plannen/site-compleet/plan.md`). Pagina's, collecties, artikelen en beleid worden vooraf stil gepubliceerd zodra ze af zijn (regel 2h). Zeg daarna "akkoord fase 4". Dan volgt per stap van het draaiboek (collecties, pagina's en artikelen, handles en redirects, menu's, thema) een opening in de beveiliging, met een momentopname vóór en na. Daarna: sitemap opnieuw indienen in Search Console.

## 11 · Punten uit de Orderchamp-ronde (30 november tot 2 december)

Er staan nu 176 producten live (was 77). Deze punten kunnen alleen in Orderchamp of door jou worden beslist; de volledige lijst (178 punten bij 102 producten) staat in `analyse/21-orderchamp-afwijkingen-2026-12-01.md`.

- **Krab L of Krab messing:** beide concepten hebben hetzelfde artikelnummer. Welke blijft? De andere kan in de Orderchamp-app weg.
- **Prijs per stuk of per doos:** Orderchamp geeft één prijs per variant, de fabrikant noemt een doosinhoud van meer dan één. Het speelt bij Ritz, Ritz met armleuningen, Art Deco, Oak en Panda (doos van 2) en bij een reeks lampen, vazen en planten (soort (c) in de lijst).
- **Oak stoel:** Orderchamp noemt linnen, de fabrikant 100% polyester. De tekst volgt Orderchamp.
- **Art Deco stoel:** 10 van de 31 beelden tonen bordeaux en groen; die kleuren worden niet verkocht. Weghalen kan alleen in Orderchamp.
- **Eettafel Danish:** Onyx € 2989,95 en Travertine € 2239,95 bij hetzelfde ontwerp en dezelfde maten. Klopt dat?
- **Maten zonder eigen foto:** bij Raffia Resort, Pebble, Uiengras pampas, Lume Ridge, Tierra Gloed en Raffles XL wisselt de foto niet mee met de gekozen maat, omdat Orderchamp geen foto per maat levert.
- **36 concepten wachten op voorraad:** de tekst staat erop; ze gaan vanzelf live in de zondagse ronde zodra Orderchamp voorraad meldt.

## 12 · Site compleet (plan van 3 december)

Wat volgens `plannen/site-compleet/plan.md` op jou wacht en nog niet in de punten 1 tot 11 staat. De stand per spoor staat op `plannen/site-compleet/bord.md`.

- **Eigen foto's** voor Projecten, Showroom en Over InHuys. Zonder eigen beeld blijven deze pagina's leeg.
- **Filters aanzetten** in de app Search & Discovery. De klikroute volgt van ons.
- **Cookiebanner:** op de telefoon bedekt de banner 53 % van het scherm (zie punt 4, daar staat dezelfde meting).
- **Merkenband in het huidige thema:** die linkt naar twee collecties die niet bestaan (`jesper-home`, `mooisa`). Dat verdwijnt met het nieuwe thema; je hoeft niets te doen.

## 13 · Gebundelde vragen van 3 december (avond)

Wat vandaag is gedaan staat op `plannen/site-compleet/bord.md`. Dit zijn de punten die alleen jij kunt beslissen of doen, in volgorde van belang.

**Doen (een paar minuten per stuk)**
1. Live thema: Online winkel > Thema's > Aanpassen > Thema-instellingen > Product card > Aspect ratio > 1:1. Dan zien klanten de hele productfoto in de lijsten.
2. Search & Discovery: de filters Kleur en Materiaal aanzetten (klikroute in `plannen/site-compleet/B-filters.md`, sectie 5). De gegevens staan op alle 175 producten.
3. Cookiebanner inkorten (Instellingen > Klantprivacy): hij bedekt 53% van het telefoonscherm en bij een eerste bezoek ook de koopknop.
4. Het bestand `thema/onderdelen/beeld/hoofdbeeld-telefoon-4x5.jpg` uploaden in Inhoud > Bestanden; daarna stellen wij het in als hoofdbeeld op de telefoon. Het deelbeeld `thema/onderdelen/beeld/deelbeeld-1200x630.jpg` en de homepagetitel zet je in Online winkel > Voorkeuren.
5. Shopify Forms: de zwevende knop "Gratis adviesgesprek" kleiner of alleen op de homepage; en het herroepformulier aanmaken (zes velden, zie `content/paginas/herroepen.md`). Aanvulling 4 december: op de telefoon steekt het venster "Gratis Adviesgesprek" boven de onderbalk uit; zet de knop in de app op de telefoon uit of verplaats hem, of zeg dat wij hem op de telefoon verbergen. Het formulier "Startgesprek" op de adviespagina spreekt de bezoeker met "u" aan; pas dat aan naar "je".

**Beslissen**
6. Retour: "akkoord retour" op het voorstel in `content/beleid/herroeping-en-retour.md` (terugsturen op eigen kosten binnen 14 dagen na de melding; ophalen van een meubel € 125), of een ander bedrag. Daarna plaatsen wij het beleid en gaat Veelgestelde vragen live.
7. Showroom: kloppen het adres (Netwerk 124, Purmerend) en de openingstijden? Daarna gaat de pagina Showroom live. (Besluit 21 december: niet bellen, alleen WhatsApp, formulier en e-mail; het nummer +31 6 12932148 staat alleen nog bij WhatsApp. In Shopify zelf staat het nummer nog bij de contactgegevens van de winkel; dat pas je daar zelf aan als je wilt.)
8. Levering: verstuurt de leverancier altijd rechtstreeks, of soms een vervoerder die jullie inschakelen? En klopt "Flitsadvies binnen een week gepland" naast "reactie binnen twee werkdagen"?
9. Flitsadvies: blijft het gratis (€ 0,00) en mag onze tekst erop? De winkel toont nu nog de demotekst. Mag het als laatste suggestie in "Maak het compleet" bij banken en tafels?
10. Projecten: tot er een project met foto's is, halen wij Projecten uit het menu van de werkversie. Akkoord?
11. De 10 open velden in verzending, voorwaarden en privacy (punt 1 van dit bestand).

**Aanleveren**
12. Foto's: Projecten (6 tot 10 per project, liggend), Showroom (gevel, overzicht, zithoek, stalenwand), en een staand portret voor Over InHuys.

**Nalopen in Orderchamp** (uit de zoekronde, `plannen/site-compleet/I-productgegevens.md`)
13. Krab L: het artikelnummer in de variant hoort bij een kleinere krab. Schelpenketting H1: gewicht en twee kettingen als één product. Lantaarn Peninsula: herkomst Indonesië of Myanmar. Wing-stoel: 6,6 of 17 kg. Fjord-stoel: zitdiepte 47 of 60 cm. Set-inhoud bij Oak, Panda, Ritz, Osaka en Sake (doos van 2 tegenover één prijs).

## 14 · Uit de oogronde van 4 december

Een verse tester heeft elk sjabloon op telefoon en desktop bekeken (`plannen/site-compleet/H-oogronde.md`, 46 punten, geen enkele ernstig). Het thema en de productgegevens pakken wij zelf op. Deze vijf zijn van jou:

1. Vaas Hana: titel en tekst zeggen "bruin", alle foto's tonen een witte vaas met roze bloesem en een bruine tak. Klopt de kleur in Orderchamp, of horen er andere foto's bij?
2. De zwarte knop "Bekijk dit product in jouw kamer" (app) staat ook bij de klimkoepel en bij Flitsadvies en heeft een andere stijl dan onze bruine knoppen. In de app: kleur aanpassen en alleen tonen waar het zin heeft.
3. Contactgegevens in Shopify (Instellingen > Beleid of Winkelgegevens): er staat "Handelsnummer: 88545857" en "+31612932148"; de voet schrijft "KvK 88545857" en "+31 6 12932148".
4. Inlogpagina (Instellingen > Klantaccounts): het vinkje "Stuur mij een e-mail met nieuws en aanbiedingen" staat vooraf aan. Zet het vooraf uit.
5. Showroom op de homepage: er staat nu het moodboard, omdat er nog geen foto van de showroom is (hoort bij punt 13.12, foto's aanleveren).

## 15 · Uit de Orderchamp-ronde van 20 december

1. Cloud eetkamerstoel in crème: Orderchamp heeft de variant "Caramel" toegevoegd voor € 249,95, terwijl de set van twee € 439,80 kost. Hetzelfde artikelnummer (871917285925) staat ook op het aparte product Cloud eetkamerstoel in karamel. Hoort dit zo, of moet de variant er in Orderchamp weer af?
2. Pebble draaistoel: pistache is terug als derde kleur (geen voorraad) en heeft geen foto. Ook Caramel bij de Cloud heeft geen eigen foto. Foto's komen uit Orderchamp.
3. Blijft liggen: de twee krabben met één artikelnummer (punt 13.13) en 29 oude concepten die een artikelnummer delen met een live product (lijst in `analyse/orderchamp-ronde-2026-12-20.md`); jij kiest welke blijft.
4. Zes live producten hebben geen voorraad: Brass Dog XL, walvisbeeld, bureau Urban Chique, Cloud karamel set van 2, Fuji eetkamerstoel en de ronde eettafel Urban Chique. Live laten met "Tijdelijk niet leverbaar", of naar concept?

## 16 · Niet bellen en ander beeld (22 december)

1. De live contactpagina toont in het huidige thema een Engelse demotekst ("We would love to hear from you ...") en de knop "Bevestig nu": het oude thema laat onze paginatekst daar niet zien. In de werkversie is dat opgelost; op de huidige site kun jij het alleen zelf aanpassen in de thema-editor (pagina Contact > sectie met het formulier), of het verdwijnt bij "akkoord fase 4".
2. `/policies/contact-information` toont "Telefoonnummer: +31612932148" uit de winkelgegevens van Shopify (Instellingen > Winkelgegevens). Wil je daar niet gebeld worden, haal het nummer daar dan weg of zet er "WhatsApp" bij.
3. De conceptpagina Herroepen noemt nog "of bel"; die tekst wacht op het herroepformulier in Shopify Forms (punt 13.5) en gaat dan mee.
4. Foto's: zijn `Keizersgracht_213A-26`, `-29` en `IMG_2144` eigen projecten die op de site mogen (bewoners en fotograaf akkoord)? Ze staan nu in de werkversie; zonder bevestiging gaan ze er vóór fase 4 weer uit. Aanleveren voor de lege plekken: een 3D-render, een foto van de showroom, en een voor- en nafoto van dezelfde kamer.

## 17 · Uit testrun 8 (23 december)

1. Vaas Kiko: Orderchamp noemt de kleur "Beige", de foto's tonen een donker grijsbruine vaas (de fabrikant zegt "Brown, Beige"). Onze tekst volgt Orderchamp. Klopt de naam, of horen er andere foto's bij?
2. Vaas Kiko, maat S (€ 249,95) en L (€ 299,95): Orderchamp geeft voor beide dezelfde afmetingen (44 × 35 × 35 cm); de fabrikant geeft voor L 32 × 32 × 55 cm. Welke maten kloppen?
3. In de collectie Stoelen zijn 8 van de 34 producten niet op voorraad. In de werkversie krijgen zulke producten het label "Uitverkocht" op de kaart; ze blijven zichtbaar. Wil je ze liever verbergen of achteraan zetten, zeg het dan.

## Loopt vanzelf

Elke zondag 07:44 uur draait de Orderchamp-ronde (regel 2g): alle nieuwe imports krijgen een volledige productpagina, in batches van 10 modellen, en gaan live als ze voorraad hebben; gewijzigde producten worden bijgewerkt; verwijderde opgeruimd. Je krijgt een kort verslag.
