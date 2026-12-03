# Spoor H · test en eindoordeel · 3 december 2026

Onafhankelijk van de bouwers: gemeten en gemeld, niets hersteld.

## Wat het script meet
`tools/site_test.py` (Playwright, Chromium, alleen lezen) opent eerst `/?preview_theme_id=210233098579` en controleert op elke pagina `Shopify.theme.id`. Het verzamelt zelf de URL's: homepage, links in kop, menu (ook het uitklapmenu), voet en onderbalk, `/collections` en elke collectie, per collectie de eerste twee producten, bijzondere producten (kleur, maat, andere uitvoeringen, uitverkocht, Flitsadvies), alle gelinkte pagina's, blog en artikelen, zoeken, winkelwagen, een niet-bestaande URL, tien willekeurige producten en de inhoudslinks van die pagina's (één niveau diep, hoogstens 40). Met `--alles` komen alle 176 actieve productpagina's erbij.
Per pagina, telefoon (390x844, touch) en desktop (1280x900): status, thema-id, console en pageerrors (monorail apart als bekend), mislukte aanvragen, Liquid en "translation missing", Engelse standaardtekst, plaatshouders, overloop, tekst onder 14 px, tikdoelen onder 44 px (kop, filterbalk, koopblok, voet, onderbalk, lade), contrast, title, meta description, h1, koppen, canonical, og:image, JSON-LD (geldig en verwacht type), alt, afgesneden kaartbeelden, cookiebanner-aandeel en elke interne link die 404 geeft (met de bronpagina).
Stromen op de telefoon: hamburgermenu; product met kleurkeuze (foto wisselt, `?variant=`), uitverkochte kleur, In winkelwagen, lade, aantal, "Maak het compleet", winkelwagenpagina, knop naar de checkout (niet doorgeklikt); filterlade, filter kiezen, aantal, gekozen filter zichtbaar, "Wis alles", sorteren.

## Draaien
```
python3 -I tools/site_test.py --nieuw --budget 500   # eerste deel (hervatbaar; elke aanroep houdt zich aan het budget)
python3 -I tools/site_test.py --budget 500           # herhalen tot "stand: KLAAR"
python3 -I tools/site_test.py --herhaal              # pagina's met blokkerende fouten opnieuw meten (bevestigt of weerlegt)
python3 -I tools/site_test.py --verslag              # alleen het verslag
python3 -I tools/site_test.py --afdruk /pad naam [--desktop] [--klik css] [--naar css] [--zonder-banner]
```
Uitgang 0 zonder blokkerende fouten, 1 met, 2 bij een scriptfout. Tempo: minstens 2 s tussen paginaladingen, bij 429 wachten 10, 30 en 60 s; blijft 429 staan dan telt de pagina als "niet getoetst". Stand in `data/tmp/h/`. Bekend en aanvaard: `data/site-test-aanvaard.json` (monorail en de zes 404's die op de eigenaar wachten; elke regel met reden). Een volledige steekproefrun duurt ongeveer 28 minuten (344 aanvragen, vier aanroepen van hoogstens 9 minuten); met `--alles` naar schatting 60 tot 70 minuten.

## Eerste run (thema-kopie, steekproef) · `analyse/site-test-2026-12-03.txt`
104 pagina's op beide apparaten, 114 extra links, 3 stromen, 0 niet getoetst.
| ernst | aantal |
|---|---|
| blokkerend | 0 (de eerste run had 9: 8 consolemeldingen en een pageerror, bij herhaling niet terug) |
| moet nog | 343 (cookiebanner 104, tikdoel 104, overloop 55, alt 36, kaartbeeld 14, koppen 6, meta 6, title 6, meta-lengte 4, contrast 3, stroom 4) |
| bekend | 110 (monorail) |
| aanvaard | 30 (404 op showroom, veelgestelde-vragen, over-inhuys, projecten, herroepen, refund-policy) |
Geen 404 op een pagina die er al hoort, geen Engelse tekst, geen plaatshouder, elke pagina een h1, JSON-LD geldig en van het verwachte type. Het blokkerende van de eerste run kwam van de winkel die aanvragen afremde (429 op `/products/<handle>.js`, aangeroepen door de productpagina zelf) en een Shop-Pay-frame op desktop; herhaling is schoon. Spoor C werkte tijdens de run door aan ronde 3: de eerste twee runs liepen deels voor de pop-up en de filterlade, de laatste staat op de ingebouwde versie. Twee schone runs op rij moeten nog: de volgende meting is "opnieuw meten na ronde 2 en 3".

## De tien belangrijkste bevindingen
1. Cookiebanner bedekt 53% van het telefoonscherm op elke pagina en ligt bij het eerste bezoek over de koopknop (`h-cookiebanner-390.png`). Eigenaar (Instellingen > Klantprivacy).
2. Filters Kleur en Materiaal staan niet in de filterlade; er is alleen Prijs en Op voorraad (`h-filterlade-390.png`, `/collections/stoelen`). Eigenaar (aanzetten in Search & Discovery); daarna B/C.
3. Hamburger op de telefoon is 90x28 (icoon 20x28) op alle pagina's (`h-menuknop-390.png`). Spoor C.
4. Winkelwagenlade: sluitknop 40x40, aantalveld "updates[]" 20x44, verwijderlink 60x23 en de naam in "Maak het compleet" 118x38. Spoor C en G.
5. Desktop: 30 px horizontale overloop op 55 productpagina's door de pijlknop van de slider "Anderen bekeken ook" (x 1278 tot 1298). Spoor C.
6. Homepage-title is "InHuys" (6 tekens). Eigenaar (Voorkeuren) of F.
7. Beelden met lege alt: 36 meldingen op 19 pagina's (`Foto_Syl_2.jpg` op de homepage, vier artikelbeelden, `59e38816-...` op barkrukken en kaarsenhouders, `Foto_Syl.jpg` zonder alt op /pages/interieuradvies). Spoor D.
8. Contrast onder 4,5:1 (3,96): homepage "Elke dag help ik mensen..." en artikelintro's op /pages/inspiratie. Spoor C.
9. Koppen en meta: /cart en /policies/contact-information springen van h1 naar h3; /cart, /policies/contact-information en /policies/privacy-policy missen een meta description; `bank-new-york` en `draaistoel-atlas` hebben 159 tekens; twee blogtags een title van 62 tekens. Spoor F (cart en beleid: C).
10. Kaartbeeld in "Anderen bekeken ook" verliest 34% bij `Kopie_van_Schetsindeling_meubels.jpg` (8 productpagina's). Spoor D. Daarnaast: sortering zet `sort_by` pas na enkele seconden in de URL (spoor C, laag).

## Stromen (telefoon)
Alles geslaagd behalve de punten hierboven: kleur kiezen zet `?variant=`, de foto wisselt, uitverkochte kleur toont "Uitverkocht", de lade opent, aantal omhoog en omlaag, "Maak het compleet" staat erin en voegt toe, winkelwagenpagina en knop AFREKENEN aanwezig, filter kiezen verandert het aantal (34 naar 27), gekozen filter staat boven de lijst, "Wis alles" werkt, sorteren op prijs ordent de lijst.

## Nog niet te testen
Filters Kleur en Materiaal en hun waarden (niet aangezet); niet gepubliceerde pagina's (showroom, veelgestelde-vragen, over-inhuys, projecten, herroepen) en beleid refund; de live winkel met het nieuwe thema (`--live` meet nu het oude thema); PageSpeed; de eindronde door een verse agent als klant (alleen wij tikten tot de checkout, niet verder); alle 176 producten (`--alles` niet gedraaid); de extra tikdoelen in de filterlade zodra Kleur en Materiaal bestaan; 13 inhoudslinks boven de grens van 40.
