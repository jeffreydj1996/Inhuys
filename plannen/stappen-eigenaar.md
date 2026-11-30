# Stappen voor de eigenaar · stand 30 november 2026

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

Instellingen > Klantprivacy > Cookiebanner: de tekst inkorten tot één of twee zinnen. Op de telefoon beslaat de banner nu 68 % van het scherm.

## 5 · Herroepknop

De conceptpagina `/pages/herroepen` heeft de tekst en een link in de footer van de werkversie. Nodig: een formulier (Shopify Forms, gratis) of een app, plus de link in de orderbevestiging (Instellingen > Meldingen > Orderbevestiging).

## 6 · Flitsadvies

De winkel toont € 0,00 en een oude demotekst. Geef door: de prijs, en of onze tekst (`content/producten/flitsadvies.md`) erop mag. Dan zetten wij het product onder `live_tekst`.

## 7 · Homepage in Google

Online winkel > Voorkeuren: titel en meta-omschrijving van de homepage. Het voorstel staat in `analyse/07-thema-werkversie.md` onder "Nog te doen buiten het thema".

## 8 · Kleurnamen in Orderchamp

De werkversie vertaalt de namen (Omber → Umber, room → Crème). De checkout, de orderbevestiging en e-mails tonen de Orderchamp-namen. Aanpassen kan alleen in de Orderchamp-app of via de leveranciers. Het gaat nu om 28 producten; de lijst staat in `analyse/18-winkelcontrole-2026-11-30.txt`.

## 9 · Besluiten uit fase 4

- 8 live producten zijn uitverkocht (Artboard, Cloud karamel, twee Safiya, drie Breeze, Luna mink): live laten met "uitverkocht", of naar concept?
- Dunne collecties (Windlichten en kaarsenhouders heeft 2 producten): publiceren of wachten?
- Garantie (alleen wettelijk) en de levertijd per merk.
- Raffles: maat S (€ 129,95) is in Orderchamp duurder dan L (€ 119,95). Klopt dat?
- Dubbele producten verwijderen in de Orderchamp-app (`analyse/11-dubbele-producten.md`).

## 10 · Akkoord op fase 4 (publicatie)

Zeg "akkoord fase 4". Dan volgt per stap van het draaiboek (collecties, pagina's en artikelen, handles en redirects, menu's, thema) een opening in de beveiliging, met een momentopname vóór en na. Daarna: sitemap opnieuw indienen in Search Console.

## Loopt vanzelf

Elke zondag 07:44 uur draait de Orderchamp-ronde (regel 2g): alle nieuwe imports krijgen een volledige productpagina, in batches van 10 modellen, en gaan live als ze voorraad hebben; gewijzigde producten worden bijgewerkt; verwijderde opgeruimd. Je krijgt een kort verslag.
