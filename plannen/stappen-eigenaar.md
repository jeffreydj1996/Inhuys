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

## Loopt vanzelf

Elke zondag 07:44 uur draait de Orderchamp-ronde (regel 2g): alle nieuwe imports krijgen een volledige productpagina, in batches van 10 modellen, en gaan live als ze voorraad hebben; gewijzigde producten worden bijgewerkt; verwijderde opgeruimd. Je krijgt een kort verslag.
