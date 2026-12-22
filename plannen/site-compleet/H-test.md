# Spoor H · test en eindoordeel · 3 december 2026

Onafhankelijk van de bouwers: gemeten en gemeld, niets hersteld.

## Wat het script meet
`tools/site_test.py` (Playwright, Chromium, alleen lezen) opent eerst `/?preview_theme_id=210233098579` en controleert op elke pagina `Shopify.theme.id`. Het verzamelt zelf de URL's: homepage, links in kop, menu (ook het uitklapmenu), voet en onderbalk, `/collections` en elke collectie, per collectie de eerste twee producten, bijzondere producten (kleur, maat, andere uitvoeringen, uitverkocht, Flitsadvies), alle gelinkte pagina's, blog en artikelen, zoeken, winkelwagen, een niet-bestaande URL, tien willekeurige producten en de inhoudslinks van die pagina's (één niveau diep, hoogstens 40). Met `--alles` komen alle 176 actieve productpagina's erbij.
Per pagina, telefoon (390x844, touch) en desktop (1280x900): status, thema-id, console en pageerrors (monorail apart als bekend), mislukte aanvragen, Liquid en "translation missing", Engelse standaardtekst, plaatshouders, overloop, tekst onder 14 px, tikdoelen onder 44 px (kop, filterbalk, koopblok, voet, onderbalk, lade), contrast, title, meta description, h1, koppen, canonical, og:image, JSON-LD (geldig en verwacht type), alt, afgesneden kaartbeelden, cookiebanner-aandeel en elke interne link die 404 geeft (met de bronpagina). Sinds de uitbreiding van 3 december (aangescherpt op 4 december, zie "Vijfde run") ook: dubbele tekst, afgekapte tekst, ruimte tussen de rijen van een productraster, afgekapte keuzelijst en hoofdletter op een keuzeknop (zie "Uitbreiding testscript" onderaan).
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

## Tweede run (thema-kopie, alle actieve productpagina's, na ronde 3 en 4) · `analyse/site-test-2026-12-03-alles.txt`
Uitkomst van run 1 bewaard in `analyse/site-test-2026-12-03-run1.txt` en `-run1.json`. Gedraaid met `--nieuw --alles --budget 500`, daarna vijf aanroepen `--alles --budget 500` en vijf keer `--alles --herhaal` (aan het eind 0 blokkerend). Meettijd 72 minuten.
224 pagina's op telefoon en desktop (alle 104 pagina's van run 1 plus 120 productpagina's), 3 stromen, 0 niet getoetst. Let op: met `--alles` controleert het script geen "extra interne links" apart (0 tegenover 114 in run 1); de 404-regels komen wel uit de pagina's zelf (30 aanvaard, gelijk aan run 1).
| soort | run 1 (104 p.) | run 2 (224 p.) | opmerking |
|---|---|---|---|
| blokkerend, totaal | 0 na herhaling (9 eerst) | 0 na herhaling (168 eerst, zie hieronder) | |
| cookiebanner | 104 | 224 | elke pagina; eigenaar |
| tikdoel | 104 | 5 | kop, lade en onderbalk opgelost; over: kleurlabel 40x40 in het koopblok op vijf productpagina's |
| overloop | 56 | 0 | opgelost (ronde 3) |
| alt | 36 | 0 | opgelost |
| kaartbeeld | 14 | 0 | opgelost |
| koppen | 6 | 0 | opgelost |
| meta-omschrijving | 6 | 0 | opgelost |
| meta-lengte | 4 | 0 | opgelost |
| title-lengte | 6 | 6 | homepage "InHuys" (6 tekens) en twee nieuwe: `cloud-stoel-safiya-naturel-set-van-2` (67) en `cloud-stoel-safiya-terracotta-set-van-2` (66) |
| contrast | 3 | 0 | opgelost |
| stroom-filter | 2 | 2 | Kleur en Materiaal niet aan (eigenaar) |
| stroom-koop | 2 | 1 | alleen nog: cookiebanner ligt bij het eerste bezoek over "In winkelwagen" |
| console bekend (monorail) | 110 | 334 | zelfde melding, meer pagina's |
| 404 aanvaard | 30 | 30 | gelijk |
Niet in run 1, nu wel: de twee title-lengtes (nieuwe producten Safiya) en, tijdelijk, 429-meldingen op productpagina's (zie hieronder). Verder geen nieuwe soort.

### 429 op `/products/<handle>.js` (zelfde effect als in run 1, nu groter)
Op productpagina's haalt het thema bij scrollen `/products/<handle>.js` van de aangrenzende producten op, per pagina twee tot drie handles en elke handle drie keer (gemeten op `eetkamerstoel-edo-reddish-set-van-2`: 6 aanvragen op desktop, 5 op telefoon, alleen na scrollen, niet bij laden). De winkel antwoordt bij een lange reeks met 429; de code geeft dan een onafgevangen fout ("Unexpected token '<', ... is not valid JSON") en een consolemelding. In de eerste doorloop 168 blokkerend op 29 pagina's, na elke `--herhaal` minder (114, 78, 52, 29) tot 0; bij een gewone bezoeker zijn het zes aanvragen per pagina en komt het niet voor. Dit is dus een belastingseffect van de meting, geen fout op de pagina, maar twee punten voor C: het dubbel ophalen (zelfde handle drie keer) en de onafgevangen JSON-fout (vang `response.ok` af). Daarnaast vijf desktopmeldingen van Shop Pay (`frame-ancestors`, 403 `chrome-error`) en twee Cloudflare-turnstile-meldingen bij `kaarsenhouder-kawdera` en `breeze-stoel-latte`, bij herhaling weg: buiten ons bereik.
Wijziging aan `tools/site_test.py`: geen.

### Ernstigste overgebleven zichtbare punten (afdrukken in `analyse/schermafdrukken/2026-12-03/h-r2-*.png`, telefoon 390 op 2x)
1. Cookiebanner bedekt 53% van het scherm en ligt over de koopknop (`h-r2-prod-banner.png`). Eigenaar.
2. Filterlade heeft alleen Prijs en Op voorraad; "Op voorraad" staat als kop en nog eens als vakje (`h-r2-filter.png`). Eigenaar (Kleur en Materiaal aanzetten); de dubbele kop is voor C.
3. Kleurkeuze op `bistrotafel-vierkant`: twee ronde knoppen zonder zichtbare kleur of naam en het label eronder is "Marble", Engels (`h-r2-tik.png`). Spoor I of D (kleurnaam en swatch), C (swatch zonder kleur).
4. Kleurlabel in het koopblok 40x40 op vijf productpagina's (`eetkamerstoel-art-deco`, `eetkamerstoel-japandi`, `eettafel-danish`, `wandhaak-messing`, `bistrotafel-vierkant`). Spoor C.
5. Specificatietabel herhaalt de eenheid: "Afmetingen (h × b × d)" met waarde "104 × 56 × 54 cm (h × b × d)" (`h-r2-desk.png`, `h-r2-prod-s1.png`). Spoor I of E (veld), niet C.
6. "Maak het compleet" op de telefoon: de tweede kaart wordt aan de rechterrand afgesneden (bedoeld als scrollhint, maar zonder opening), en de titel "Natural Bamboo hanglamp van..." wordt na twee regels afgekapt met een restje van een derde regel eronder zichtbaar (`h-r2-lade.png`). Spoor G en C.
7. Collectiepagina: de kop en tekst staan 78 px ingesprongen, het raster eronder 30 px; boven de broodkruimel een grote lege strook (`h-r2-coll.png`). Spoor C.
8. Productpagina: de link onderaan "Combineren" ("bij Cloud keukenbarkruk in crème.") heeft een streep die los onder de zin ligt en breder is dan de tekst (`h-r2-prod-s3.png`). Spoor C of E (markup van de link).
9. Titel van twee Safiya-producten 66 en 67 tekens; homepagetitel "InHuys". Spoor F, eigenaar (Voorkeuren).
10. Links naar `/pages/showroom`, `veelgestelde-vragen` en `over-inhuys` staan in de voetblokken van de productpagina en de homepage; ze geven nu 404 (aanvaard, wacht op de eigenaar), dus de eerste bezoeker na go-live ziet ze nog niet werken tot de pagina's stil gepubliceerd zijn.
Wel in orde: volgorde van de productpagina (foto, titel, prijs, kleur, andere uitvoeringen, voorraad, koop, vertrouwensregel, specificaties, advies, omschrijving, combineren, veelgestelde vragen, bijpassende producten, "Waarom InHuys"), geen dubbele of lege sectie, geen overlappende tekst, kop met 44 px tikdoelen, lade met "Winkelwagen", "Maak het compleet", "Afrekenen". Engelse resten buiten de lijst van het script: alleen de kleurnaam "Marble" en de producttitel "Natural Bamboo hanglamp"; de Shopify-voorbeeldbalk onderin ("Draft", "Hide bar") hoort bij de voorvertoning.

### Is deze run schoon?
Blokkerend: 0 na herhaling. Nieuw zichtbaar probleem tegenover run 1: ja, drie (Safiya-titels, kleurkeuze "Marble" zonder swatch, dubbele eenheid in de specificatietabel; de laatste twee waren in run 1 niet gemeten of niet in de steekproef). Dus deze run telt niet als "schoon" in de zin van de regel (0 blokkerend en geen nieuw zichtbaar probleem). De volgende run telt als schone run 1 van 2 als C, I en F deze punten herstellen en de 429-fout is afgevangen.

### Alleen de eigenaar
Cookiebanner (Instellingen > Klantprivacy), filters Kleur en Materiaal aanzetten in Search & Discovery, homepagetitel in Voorkeuren, de zes aanvaarde 404's (pagina's en beleid publiceren), en het live thema (kaart 1:1 en het nieuwe thema in fase 4).

## Derde run (thema-kopie, alle actieve productpagina's, na ronde 5) · `analyse/site-test-2026-12-03-alles.txt`
Uitkomst van run 2 bewaard in `analyse/site-test-2026-12-03-run2.txt` en `-run2.json`; de eerste doorloop van deze run (vóór herhaling) staat in `analyse/site-test-2026-12-03-run3-eerste-doorloop.txt`. Gedraaid met `--nieuw --alles --budget 500`, daarna negen aanroepen `--alles --budget 500` en één keer `--alles --herhaal`. Meettijd 61 minuten, 479 aanvragen (run 2: 72 minuten, 575).
224 pagina's op telefoon en desktop, 3 stromen, 0 niet getoetst.
| soort | run 2 | run 3 | opmerking |
|---|---|---|---|
| blokkerend, eerste doorloop | 168 (429) | 14 | alleen Shop Pay op desktop (`frame-ancestors`, 403 `chrome-error`) op 7 pagina's; 0 meldingen over 429 of JSON |
| blokkerend, na herhaling | 0 (na vijf herhalingen) | 0 (na één herhaling) | |
| cookiebanner | 224 | 224 | elke pagina; eigenaar |
| tikdoel | 5 | 0 | kleurlabel nu 44 px |
| overloop, alt, kaartbeeld, koppen, meta, meta-lengte, contrast | 0 | 0 | blijft schoon |
| title-lengte | 6 | 6 | homepage "InHuys" en twee Safiya-titels; eigenaar/F |
| stroom-filter | 2 | 2 | Kleur en Materiaal niet aan; eigenaar |
| stroom-koop | 1 | 1 | cookiebanner over "In winkelwagen" bij het eerste bezoek; eigenaar |
| console bekend (monorail) | 334 | 334 | gelijk |
| 404 aanvaard | 30 | 30 | gelijk |
Nieuw tegenover run 2: geen nieuwe soort in het script. De 429-fout is weg: het kaartscript haalt `/products/<handle>.js` nog één keer op en vangt een 429 af.

Wijziging aan `tools/site_test.py` (alleen verslagregel): de regel "extra interne links gecontroleerd" meldt nu ook hoeveel interne links zijn gevonden en hoeveel daarvan zelf als pagina zijn gemeten. Met `--alles` waren van 228 gevonden links 223 al een gemeten pagina; de 5 andere zijn `/search?q=...` (bewust overgeslagen), dus de dekking was al volledig en "0 extra" was geen gat. De metingen zelf zijn niet veranderd.

### Bevindingen van run 2 nagelopen (afdrukken `analyse/schermafdrukken/2026-12-03/h-r3-*.png`, telefoon 390 op 2x)
1. Cookiebanner 53%: niet weg (eigenaar).
2. Filterlade: "Op voorraad" staat nu één keer (als vakje onder "Beschikbaarheid"): weg. Kleur en Materiaal ontbreken nog (eigenaar).
3. Kleurkeuze `bistrotafel-vierkant`: twee ronde knoppen met tint (grijs en zand), label "Kleur: Marmer": weg. `eetkamerstoel-art-deco` toont vier tinten en "Maze bruin": goed.
4. Kleurlabel 40x40: weg (script: tikdoel 0).
5. Specificatietabel: label "Afmetingen" met waarde "73 × 300 × 102 cm (h × b × d); zitbreedte 250 cm": de dubbele eenheid is weg.
6. "Maak het compleet" op de telefoon: kaarten staan als rij met een opening, de derde kaart steekt bewust uit als scrollhint; titels breken af op twee regels zonder restje: weg.
7. Collectiepagina: kop, tekst en raster staan op één lijn, de lege strook boven de broodkruimel is weg: weg.
8. Streep onder "Combineren": de onderstreping zit nu bij de linktekst ("vierkante bistrotafel"): weg.
9. Safiya-titels en homepagetitel: niet weg (F en eigenaar).
10. Links naar de zes 404's: ongewijzigd (aanvaard, wacht op publicatie).

### Tien pagina's met het oog bekeken (niet eerder bekeken)
Homepage telefoon en desktop, collectie `stoelen` met filterlade (telefoon en desktop), `bank-amsterdam` (specificaties, advies, omschrijving, veelgestelde vragen), `eetkamerstoel-art-deco` (kleurkeuze), `hanglamp-bamboe-natural` (maten), `ballenbak` (kinderkamer, kleurkeuze als tekstknoppen), lade met "Maak het compleet", artikel "Bouclé onderhouden", `/pages/contact`, `/pages/werkwijze`. Geen overlappende tekst, geen lege of dubbele sectie, geen horizontale overloop, huisstijl (serif-koppen, bruine knoppen) consequent, geen Engelse resten behalve de Orderchamp-titel hieronder. Nieuw of blijvend:
- Desktop, filterlade in de zijkolom van de collectie: er staat een sluitkruis naast de kop "Filters" (x 511, y 1052) dat lager ligt dan de kop (y 1024) en op desktop niets sluit, want de lijst staat open. Klein, zichtbaar, nieuw in ons zicht (in run 2 geen desktopafdruk van de filterkolom). Spoor C (kruis verbergen vanaf desktopbreedte).
- Homepage desktop: de ondertitel in de hero ("Interieurstyling en 3D-ontwerp...") staat wit over een drukke foto (plank en televisie); leesbaar maar zonder donkere laag minder scherp. Het script meet hier geen contrast (beeld). Spoor C of D (lichte overlay), laag.
- Homepage telefoon, tegels: de naam onder "Barkrukken" staat lager dan "Fauteuils en loungestoelen" (twee regels, tekst gecentreerd tegen de beeldrand): kleine verspringing. Spoor C, laag.
- `hanglamp-bamboe-natural`: titel "Natural Bamboo hanglamp van handgeweven bamboe" (Orderchamp-titel, deels Engels). Spoor I of eigenaar; titels zijn van Orderchamp.
- Specificatietabel `bank-amsterdam`, regel "Herkomst": waarde "Pole To Pole" is een merk, geen herkomst. Spoor I of E.
- Afdruk `h-r3-lade-art.png` toont de Shopify-voorbeeldbalk ("View as"): komt van mijn tik op de balk, geen probleem van het thema.

### Oordeel: is deze run schoon?
Blokkerend: 0 na herhaling, en de eerste doorloop is van 168 naar 14 gegaan (alleen Shop Pay, buiten ons bereik). Nieuw zichtbaar probleem dat wij kunnen herstellen: ja, één klein (sluitkruis in de desktopfilter) plus twee lage punten (hero-ondertitel, tegelnamen). Strikt genomen telt deze run dus niet als schoon; telling schone runs: 0 van 2, maar het gaat om één klein herstel in C. Alle negen zichtbare punten van run 2 die wij konden herstellen zijn weg.

### Wat nog herstel vraagt per spoor
- C: sluitkruis in de desktopfilter verbergen; hero-ondertitel desktop leesbaarder; uitlijning tegelnamen op de homepage.
- I of E: specificatieregel "Herkomst" met een merknaam (Pole To Pole) bij producten waar herkomst niet bekend is (laten vervallen of "[AANVULLEN]" uit de tabel); Orderchamp-titels met Engelse resten ("Natural Bamboo") in overleg met de eigenaar.
- F: de twee Safiya-titels (66 en 67 tekens).

### Alleen de eigenaar
Cookiebanner (Instellingen > Klantprivacy), filters Kleur en Materiaal aanzetten in Search & Discovery, homepagetitel in Voorkeuren, de zes aanvaarde 404's (pagina's en beleid publiceren), de twee Safiya-titels als F ze niet zelf mag wijzigen, en het live thema (kaart 1:1 en het nieuwe thema in fase 4).


## Vierde run (thema-kopie, alle actieve productpagina's, na ronde 6) · `analyse/site-test-2026-12-03-alles.txt`
Uitkomst van run 3 bewaard in `analyse/site-test-2026-12-03-run3.txt` en `-run3.json`; de eerste doorloop van deze run (vóór herhaling) staat in `analyse/site-test-2026-12-03-run4-eerste-doorloop.txt`. Gedraaid met `--nieuw --alles --budget 500`, daarna zeven aanroepen `--alles --budget 500`, één keer `--alles --herhaal` en `--alles --verslag`. Meettijd 60,3 minuten, 479 aanvragen (run 3: 60,7 minuten, 479). Logboeken `data/tmp/h/run4-*.log`.
224 pagina's op telefoon en desktop (dezelfde 224 als in run 3), 3 stromen, 0 niet getoetst.
| soort | run 3 | run 4 | opmerking |
|---|---|---|---|
| blokkerend, eerste doorloop | 14 | 14 | alleen Shop Pay op desktop (`frame-ancestors`, 403 `chrome-error`) op 7 pagina's; buiten ons bereik |
| blokkerend, na herhaling | 0 (na één herhaling) | 0 (na één herhaling) | |
| cookiebanner | 224 | 224 | elke pagina; eigenaar |
| tikdoel, overloop, alt, kaartbeeld, koppen, meta, meta-lengte, contrast | 0 | 0 | blijft schoon |
| title-lengte | 6 | 6 | homepage "InHuys" en twee Safiya-titels; eigenaar/F |
| stroom-filter | 2 | 2 | Kleur en Materiaal niet aan; eigenaar |
| stroom-koop | 1 | 1 | cookiebanner over "In winkelwagen" bij het eerste bezoek; eigenaar |
| console bekend (monorail) | 334 | 335 | één extra monorail-melding (503) op `kom-shanghai-l-rotan`, desktop |
| 404 aanvaard | 30 | 30 | gelijk |
Per melding vergeleken (pagina, apparaat, tekst): geen enkele regel verdwenen, één regel erbij (de monorail-melding). Het script meet dus hetzelfde als in run 3. Wijziging aan `tools/site_test.py`: geen.

### De vier punten van ronde 6 nagelopen (eigen meting `data/tmp/h/oog.py`, uitkomst `data/tmp/h/r4-ronde6.json`)
1. Sluitkruis filterkolom, `/collections/banken`, 1280 px: het kruis is niet meer zichtbaar (breedte 0), de kop "Filters" staat alleen (`h-r4-filterkolom-1280.png`). Telefoon 390 px: de lade opent (350 px breed, koppen Prijs, Beschikbaarheid, "Toon 23 producten"), het kruis is 44 x 44 op x 290 en y 16, een tik erop sluit de lade (`h-r4-filterlade-390.png`, `h-r4-filterlade-dicht-390.png`). Weg.
2. Hero-ondertitel, homepage, 1280 px: donkere laag achter de tekst; eigen meting met doorzichtige tekst en de lichtste pixel in het tekstvak: ondertitel 5,01:1, regel erboven 5,92:1, knoppen 6,55:1 en 10,9:1, kop van 60 px 4,16:1 (grens voor grote tekst 3:1, zoals het script hanteert). Telefoon: zwarte tekst onder de foto, 16,5:1 of meer (`h-r4-hero-1280.png`, `h-r4-hero-390.png`). Weg.
3. Tegelnamen, homepage en `/collections`, 390 en 1280 px: verschil in beginhoogte van de naam per rij 0 px in alle rijen (zes rijen op de telefoon, drie op desktop), ook bij "Fauteuils en loungestoelen" naast "Barkrukken" (`h-r4-tegels-home-390.png`, `h-r4-tegels-hub-390.png`, `h-r4-tegels-home-1280.png`). Weg.
4. Specificatietabel `bank-amsterdam`, 390 en 1280 px: de regel heet "Merk" met waarde "Pole To Pole"; het woord "Herkomst" staat niet meer op de pagina (`h-r4-spec-390.png`, `h-r4-spec-1280.png`). Weg.

### Tien pagina's met het oog bekeken (niet eerder bekeken)
`/collections/tafels` (telefoon), `/collections/verlichting` (desktop), `/pages/interieuradvies` (telefoon en desktop), `/pages/inspiratie` (telefoon), `/blogs/trends` (telefoon), artikel `travertijn-in-huis-onderhoud-en-combineren` (telefoon), `/cart` leeg (telefoon), `/search?q=bank` (telefoon), `/products/flitsadvies` (telefoon), `/products/kunstplant-olijfboom` (telefoon en desktop). Bladen `h-r4-<naam>-390-<n>.png` (hele pagina, vier stroken naast elkaar) en `h-r4-<naam>-1280-<n>.png`; de volle stroken op dubbele resolutie staan in `data/tmp/h/r4-vol/`. In de bladen staat de onderbalk één keer midden in de pagina en zijn hartjes op desktopkaarten zichtbaar: dat komt van de opname van de hele pagina, niet van het thema (nagekeken met `h-r4-verlichting-kaarten-1280.png`).
In orde: collectie tafels en verlichting (kop, tekst, raster op één lijn, rijen 30 px uit elkaar), inspiratie, blogoverzicht, artikel, lege winkelwagen, 404's ongewijzigd. Nieuw of blijvend, zelf te herstellen:
1. `/pages/interieuradvies`, 1280 px: de hero (`image-with-text-2`, 720 px hoog) bevat de hele paginatekst (1.266 px inhoud), dus 546 px wordt afgekapt; de tekst loopt over de gezichten op de foto, de koppen "Flitsadvies · gratis" en "3D-interieurontwerp compleet · prijs op aanvraag" staan donker op een donkere foto en zijn niet te lezen, en de laatste zichtbare zin breekt af onder de rand. Dezelfde tekst staat daarna nog een keer in het beige blok (`rich-text` met `{{ page.content }}`): zeven alinea's dubbel. Op 390 px wordt niets afgekapt, maar de tekst staat ook daar twee keer (y 140 tot 1720 en y 3357 tot 4782). Afdrukken `h-r4-interieuradvies-hero-1280.png`, `h-r4-interieuradvies-1280-1.png`, `-1280-2.png`, `h-r4-interieuradvies-390-1.png`. Spoor C (sjabloon `page.interieuradvies.json` in `tools/theme_build.py`), met E voor de keuze welke tekst in de hero hoort. Hoog.
2. `/search?q=bank`, 390 px: het raster met resultaten heeft geen ruimte tussen de rijen (0 px, in een collectie 30 px); de prijs raakt het beeld van de volgende rij en de artikelen sluiten zonder ruimte aan op de producten (`h-r4-zoeken-rijen-390.png`, `h-r4-zoeken-390-1.png`). Spoor C. Middel.
3. `/products/kunstplant-olijfboom`, 390 en 1280 px: de maatknoppen tonen "240 Cm", "150 Cm", "180 Cm"; de bron is "240 cm", de hoofdletter komt van `text-transform: capitalize` op `.m-product-option--node__label` (`h-r4-olijfboom-maat-390.png`, `h-r4-olijfboom-1280-1.png`). Geldt voor elke keuzeknop met een eenheid. Spoor C. Middel.
4. Zelfde product, 390 px: in de vaste koopbalk onderaan staat de keuzelijst afgekapt als "240 cm - €599," (tekst 117 px breed, 102 px ruimte) (`h-r4-olijfboom-plakbalk-390.png`). Geldt voor elk product met meer dan één variant. Spoor C. Middel.
5. `/products/flitsadvies`, 390 px: de omschrijving is een algemene productsjabloon die niet bij een adviesgesprek past ("Een modern en tijdloos item met een luxe, rustige uitstraling", "Levering: verzonden via een zorgvuldig geselecteerde partner", "de neutrale basis en de hoogwaardige afwerking maken dit een rustige finishing touch"); de pagina heeft geen eigen opbouw (geen advies, geen specificaties) (`h-r4-flitsadvies-390-1.png`). Spoor I of E (tekst onder regel 2a als het product onder `live_tekst` staat, anders eerst de eigenaar). Middel.
6. Artikelpagina, 390 px: de regel onder de titel is "03-12-2026· Sylvana, InHuys", zonder spatie voor de punt (`h-r4-artikel-datum-390.png`). Spoor C. Laag.
7. Telefoon, elke pagina: boven de onderbalk steekt rechts een wit afgerond randje uit; dat is de bovenkant van het venster "Gratis Adviesgesprek" (app), de rest ligt achter de balk (`h-r4-filterlade-dicht-390.png`, `h-r4-olijfboom-plakbalk-390.png`). Op desktop staat het venster rechtsonder in een ander lettertype (`h-r4-hero-1280.png`). Stond er in run 2 en 3 ook, toen niet gemeld. Spoor C (venster op de telefoon boven de balk zetten of verbergen) of de eigenaar (app). Laag.
Opmerkingen zonder oordeel "fout": op de telefoon staat de naam onder een categorietegel even ver van zijn eigen beeld (30 px) als van het beeld eronder (31 px), waardoor de naam tussen twee rijen hangt (`h-r4-tegels-home-390.png`, C, laag); het blogoverzicht heeft de kop "Tags" en het artikel "Woontrends 2025" heeft als enige geen rubriek boven de titel (`h-r4-blog-390-1.png`, E, laag); de specificatieregel heet "Materiaal frame" bij een kunstplant (`h-r4-olijfboom-390-1.png`, I, laag).
Alleen de eigenaar: het formulier "Startgesprek" onderaan `/pages/interieuradvies` (app) spreekt de bezoeker met u aan ("Weet u nog niet precies waar u aan toe bent?", "Wat is uw budget?") en staat in een ander lettertype (`h-r4-interieuradvies-1280-3.png`); de zwarte knop "Bekijk dit product in jouw kamer" (app) staat ook op Flitsadvies.

### Aanvullende scan (dubbele en afgekapte tekst)
Omdat punt 1 buiten het bereik van het script valt, zijn 40 pagina's (de 35 zonder product en zonder blogtag, plus `/pages/collecties`, één blogtag en drie producten) op 390 en 1280 px nagelopen op alinea's die twee keer zichtbaar zijn en op tekst die onder een rand met `overflow: hidden` verdwijnt (`data/tmp/h/r4-scan.py`, uitkomst `r4-scan-d.json` en `r4-scan-t.json`). Alleen `/pages/interieuradvies` valt uit; de collectieteksten op de telefoon zijn bewust ingekort met "Lees meer". Het script `tools/site_test.py` meet dit niet; voorstel voor de volgende ronde: deze twee controles opnemen, plus de ruimte tussen rijen en afgekapte keuzelijsten. Niet gewijzigd.

### Oordeel: is deze run schoon?
Nee. Het script is schoon (0 blokkerend na één herhaling, per melding gelijk aan run 3) en de vier punten van ronde 6 zijn alle vier weg, maar op de tien nieuw bekeken pagina's staan vier duidelijke zichtbare punten die wij zelf kunnen herstellen (adviespagina, zoekraster, "Cm", afgekapte keuzelijst), één inhoudelijk punt (Flitsadvies) en twee lage. Telling schone runs: 0 van 2. Run 5 is niet gestart.

### Wat nog herstel vraagt per spoor
- C: sjabloon `/pages/interieuradvies` (tekst één keer, niets afgekapt, koppen leesbaar op de foto); ruimte tussen de rijen in het zoekraster op de telefoon; `text-transform` op de keuzeknoppen ("cm"); breedte van de keuzelijst in de vaste koopbalk; spatie voor de punt in de artikelregel; venster "Gratis Adviesgesprek" op de telefoon; afstand van de tegelnaam tot het eigen beeld (laag).
- I of E: tekst van `flitsadvies`; rubriek bij "Woontrends 2025"; label "Materiaal frame" bij planten.
- F: de twee Safiya-titels (66 en 67 tekens).

### Alleen de eigenaar
Cookiebanner, filters Kleur en Materiaal, homepagetitel, de zes aanvaarde 404's, de twee Safiya-titels, Engelse Orderchamp-titels, en nieuw: de teksten van het app-formulier "Startgesprek" (u-vorm) en het app-venster "Gratis Adviesgesprek".

## Uitbreiding testscript (na run 4, 3 december)
Run 4 vond vier punten met het oog die het script miste. `tools/site_test.py` meet ze nu zelf, plus de hoofdletter op keuzeknoppen. De nieuwe metingen staan in een eigen meetscript (`JS2`) dat op elke pagina na het bestaande meetscript loopt, op telefoon en desktop; de uitkomst staat per pagina onder de sleutel `opmaak` in de stand en komt als eigen soort in het verslag. Alle vijf zijn "moet nog" (ze veranderen de telling van blokkerende fouten en de uitgangscode niet).
| soort | wat | drempel | niet gemeld |
|---|---|---|---|
| `dubbele-tekst` | hetzelfde tekstblok staat twee keer zichtbaar in de inhoud (alinea of het hele tekstvak; het grootste gelijke blok telt) | 120 tekens of meer, tekst gelijk na het samennemen van witruimte | kop en voet, kaarten (product, artikel, collectie), cookiebanner, lade, pop-up, vaste balk en alles met `position: fixed`, verborgen elementen (ook dichtgeklapt of weggeknipt achter een rand) |
| `afgekapte-tekst` | tekstregels vallen onder of naast een vak met verborgen overloop | inhoud 20 px of meer groter dan het vak en een tekstregel die 20 px of meer buiten de rand valt | kaarttitels van hoogstens twee regels met beletselteken, de laatste stap van het kruimelpad op één regel met beletselteken, schuivers, tekst met een knop "Lees meer" of `aria-expanded` ernaast, kop, voet, lade, pop-up |
| `rijruimte` | ruimte tussen de onderkant van een productkaart en de bovenkant van de kaart eronder, per sectie | minder dan 12 px (ook overlap) | kaarten in lade, pop-up en kop; kaarten naast elkaar in één rij |
| `afgekapte-keuzelijst` | de tekst van de gekozen optie is breder dan de zichtbare keuzelijst | 1,5 px of meer te kort; gemeten met een onzichtbare kopie van de lijst (zelfde lettertype, opvulling en rand, alleen de gekozen optie, vrije breedte), de tekstbreedte in de melding met een canvas | verborgen lijsten, cookiebanner |
| `hoofdletter-optie` | een keuzeknop toont door `text-transform: capitalize` een hoofdletter die niet in de waarde staat | elke afwijking na de eerste letter ("240 Cm"); alleen de eerste letter ("Zwart" bij waarde "zwart") telt niet | knoppen zonder `capitalize` |
De vaste koopbalk staat ook bovenaan de pagina in de opmaak, dus de keuzelijst erin wordt zonder extra scrollen gemeten. De tellers `opmaak.stat` (blokken, vakken, kaarten, keuzelijsten, knoppen) laten per pagina zien dat een controle iets te meten had.

### Proeven
`python3 -I data/tmp/h/proef.py` laadt twee lokale pagina's via de echte code van het script (`meet_pagina` en `fouten_lijst`), op 390 en 1280 px. `proef-fout.html` bootst de vijf fouten na en geeft op beide breedtes precies: één `dubbele-tekst`, twee `afgekapte-tekst` (hoogte en breedte), één `rijruimte` (0 px), één `afgekapte-keuzelijst` (125 px tekst, 100 px ruimte) en één `hoofdletter-optie`. `proef-goed.html` bevat de gevallen die geen fout zijn (dezelfde alinea in kop, voet, lade en vaste balk; een kopie met `display: none`, in een dichtgeklapt vak en alleen voor schermlezers; dezelfde tekst op twee kaarten; kaarttitels met beletselteken; kruimelpad; schuiver; inleiding met "Lees meer"; een vak met 12 px overloop; raster met 30 px; passende keuzelijsten; "zwart" met `capitalize`) en geeft op beide breedtes geen enkele melding. Uitkomst in `data/tmp/h/proef-uit.json` en `proef.log`.

### Uitkomst op twaalf pagina's (voorvertoning, 390 en 1280 px, rond 23:15)
Homepage, `/collections`, `/collections/banken`, `/search?q=bank`, `/products/kunstplant-olijfboom`, `/products/bank-amsterdam`, `/products/eetkamerstoel-ritz`, `/pages/interieuradvies`, `/pages/werkwijze`, `/pages/contact`, `/pages/inspiratie` en het artikel `travertijn-in-huis-onderhoud-en-combineren`; alle 24 metingen status 200 met thema 210233098579 (`data/tmp/h/u2-twaalf.py`, uitkomst `u2-twaalf.json` en `u2-twaalf.log`). De thema-agent werkte op hetzelfde moment aan deze punten; ze stonden tijdens de meting nog in de kopie.
| pagina | breedte | soort | melding | oordeel |
|---|---|---|---|---|
| `/pages/interieuradvies` | 390 en 1280 | `dubbele-tekst` | 1.622 tekens twee keer, in `div.m-hero__text.rte` en `div.m-richtext__description.rte` | echt (run 4, punt 1) |
| `/pages/interieuradvies` | 1280 | `afgekapte-tekst` | hero: 521 px tekst valt weg (vak 720 px, inhoud 1.266 px, 15 regels) | echt (run 4, punt 1) |
| `/search?q=bank` | 390 | `rijruimte` | 0 px tussen een kaart en de kaart eronder, 8 van 8 kaarten | echt (run 4, punt 2) |
| `/products/kunstplant-olijfboom` | 390 | `afgekapte-keuzelijst` | vaste balk: "240 cm - €599,95" is 117 px breed, het vak biedt 100 px | echt (run 4, punt 4) |
| `/products/kunstplant-olijfboom` | 390 en 1280 | `hoofdletter-optie` | "240 Cm", "150 Cm", "180 Cm" | echt (run 4, punt 3) |
| `kunstplant-olijfboom`, `eetkamerstoel-ritz`, artikel | 390 | `afgekapte-tekst` | laatste stap van het kruimelpad, 37 tot 199 px weg in de breedte | vals: bewust ingekort op één regel met beletselteken (`u3-kruimel-390.png`); controle aangescherpt |
Na de aanscherping opnieuw gemeten: de drie pagina's met het kruimelpad en vijf extra (`/blogs/trends`, `/cart`, `/products/flitsadvies`, `/collections/verlichting`, `/pages/collecties`), beide breedtes (`u4-twaalf.log`): alleen de keuzelijst en de hoofdletters van de olijfboom, geen valse melding. Op desktop past de keuzelijst in de vaste balk (168 px) en heeft het zoekraster genoeg ruimte; op de telefoon wordt op de adviespagina niets afgekapt. De echte meldingen staan op het bord als "H → C · uitbreiding testscript".

### Bestaande metingen
Ongewijzigd. Het meetscript `JS` is byte-gelijk aan de vorige versie (commit 8636dc2) en de wijziging aan `tools/site_test.py` is alleen toevoeging (129 regels erbij, 0 weg). De stand van run 4 geeft met de oude en de nieuwe versie dezelfde 598 meldingen (233 moet nog, 335 bekend, 30 aanvaard), gelijk aan `analyse/site-test-2026-12-03-alles.json`. De twaalf pagina's geven op de bestaande soorten dezelfde 20 meldingen als in run 4, geen weg en geen erbij (`data/tmp/h/u5-gelijk.py`, `u5-gelijk.log`). De extra meting kost 10 tot 50 ms per pagina (`u6-tijd.log`). Geen volledige run gedraaid en geen verslag overschreven; `data/site-test-aanvaard.json` is niet gewijzigd.

### Voor de volgende tester
Begin run 5 met `--nieuw`: een stand van vóór de uitbreiding heeft de sleutel `opmaak` niet en geeft dan stil geen meldingen van de nieuwe soorten. Grenzen van de controles: tekst in een schuiver wordt niet op afkappen getoetst; dubbele tekst in blokken korter dan 120 tekens valt erbuiten; de nieuwe soorten zijn op zeventien pagina's getoetst, dus beoordeel in de eerste volledige run elke melding van deze soorten met een afdruk voordat hij naar een spoor gaat.

## Vijfde run (4 december, thema-kopie, alle actieve productpagina's, na ronde 7 en de uitbreiding van het script) · `analyse/site-test-2026-12-04-run5.txt`
Gedraaid als voorgrondaanroepen: `--nieuw --alles --budget 500` (07:28), daarna zeven keer `--alles --budget 500`, één keer `--alles --herhaal` en `--alles --verslag` (klaar 08:30). Meettijd 61,1 minuten, 477 aanvragen. De eerste doorloop staat in `analyse/site-test-2026-12-04-run5-eerste-doorloop.txt`, het verslag ook als `analyse/site-test-2026-12-04-alles.txt` en `.json`, de stand als `data/tmp/h/state-run5-kopie.json`, logboeken `data/tmp/h/run5-*.log`.
224 pagina's op telefoon en desktop (dezelfde 224 als in run 4), 3 stromen, 0 niet getoetst. Alle 448 metingen hebben de sleutel `opmaak`; de nieuwe controles hadden iets te meten op 434 metingen (tekstblokken), 157 (vakken met verborgen overloop), 378 (kaarten), 156 (keuzelijsten) en 222 (keuzeknoppen).
| soort | run 4 | run 5 | opmerking |
|---|---|---|---|
| blokkerend, eerste doorloop | 14 | 10 | alleen Shop Pay op desktop (`frame-ancestors`, 403 `chrome-error`) op 5 pagina's; buiten ons bereik |
| blokkerend, na herhaling | 0 (na één herhaling) | 0 (na één herhaling) | |
| cookiebanner | 224 | 224 | elke pagina; eigenaar |
| tikdoel, overloop, alt, kaartbeeld, koppen, meta, meta-lengte, contrast | 0 | 0 | blijft schoon |
| title-lengte | 6 | 6 | homepage "InHuys" en twee Safiya-titels; eigenaar/F |
| stroom-filter | 2 | 2 | Kleur en Materiaal niet aan; eigenaar |
| stroom-koop | 1 | 1 | cookiebanner over "In winkelwagen" bij het eerste bezoek; eigenaar |
| console bekend (monorail) | 335 | 334 | de eenmalige 503 op `kom-shanghai-l-rotan` is weg |
| 404 aanvaard | 30 | 30 | gelijk |
| dubbele-tekst (nieuw) | niet gemeten | 12 | alle twaalf vals, zie hieronder |
| afgekapte-tekst, rijruimte, afgekapte-keuzelijst, hoofdletter-optie (nieuw) | niet gemeten | 0 | de vier punten van run 4 die het script nu zelf meet, zijn weg |
Per melding vergeleken met run 4 (pagina, apparaat, tekst): één regel weg (de monorail-melding), twaalf erbij (`dubbele-tekst`), verder gelijk.

### De twaalf meldingen `dubbele-tekst`: vals
Alle twaalf staan op een productpagina op desktop, in de schuiver "Anderen bekeken ook" (`div.m:column.swiper-slide`). De schuiver loopt rond: van elke kaart staan kopieën links en rechts buiten beeld. Het knipvak loopt van x 35 tot 1245, de dia's van 48,95 tot 1230,91; van de dia links en de dia rechts valt dus 14 px binnen het vak, en dat is alleen de lege opvulling van 15 px. Geeft Shopify zes aanbevelingen (vijf in beeld), dan is de dia links dezelfde als de dia rechts en telde het script die als twee keer zichtbaar; bij acht aanbevelingen zijn het twee verschillende. De tekst in de melding (`[{"id": ...`) is de JSON uit een `<script>` in de kaart, niet iets wat de bezoeker ziet. Nagemeten op de twaalf pagina's (`data/tmp/h/r5-slide.py`, uitkomst `r5-slide12.json`): vijf hadden op dat moment zes aanbevelingen en gaven de melding, zeven hadden er acht en gaven hem niet; het aantal wisselt per lading. Op de afdruk staan vijf verschillende producten en geen dubbele (`h-r5-dubbel-kaarsenhouder-cairn-1280.png`).
Controle aangescherpt in `tools/site_test.py` (alleen `JS2`, 9 regels erbij, 1 gewijzigd): een blok telt pas als dubbel wanneer er ook tekst van binnen het zichtbare deel valt (`tekstZicht`; tekst in `script` en `style` telt niet). Proef: `proef-goed.html` heeft er een lus-schuiver bij met dezelfde ligging; vóór de aanscherping gaf die op beide breedtes de valse melding (`data/tmp/h/r5-proef-voor.log`), erna geeft `proef-goed.html` geen enkele melding en `proef-fout.html` nog precies de vijf soorten (`r5-proef-na.log`, "proef geslaagd"). Op de voorvertoning opnieuw gemeten: de vijf pagina's met zes aanbevelingen, `ballenbak`, `/pages/interieuradvies` en `kunstplant-olijfboom` geven geen melding meer (`r5na-dubbel.log`). Het verslag van run 5 is van vóór de aanscherping en houdt de twaalf regels; de stand geeft met de nieuwe versie dezelfde 609 meldingen. Niet vastgelegd in git (geen commit gevraagd).

### De vijf punten van ronde 7 nagelopen (eigen meting `data/tmp/h/r5.py ronde7`, uitkomst `data/tmp/h/r5-ronde7.json`)
1. `/pages/interieuradvies`: de hero bevat alleen de bovenregel "Flitsadvies en 3D-ontwerp · Amsterdam en omgeving", de h1 "Interieuradvies" en de inleiding (samen 282 tekens); op 1280 px wit op een donkere laag, niets afgekapt (inleiding eindigt 375 px boven de rand), op 390 px zwart onder de foto. De rest van de tekst staat één keer in het beige blok; het script meldt geen dubbele of afgekapte tekst (`h-r5-advies-hero-1280.png`, `h-r5-advies-1280-1.png` tot `-4.png`, `h-r5-advies-390-1.png`). Weg.
2. `/search?q=bank`: op 390 px 29,1 tot 32,4 px tussen de vijf rijen en 30 px tussen de laatste rij en de artikelen; op 1280 px 27,7 en 31,7 px (`h-r5-zoeken-390-1.png`, `h-r5-zoeken-rijen-390.png`, `h-r5-zoeken-1280-1.png`). Weg.
3. `/products/kunstplant-olijfboom`: de knoppen tonen "240 cm", "150 cm", "180 cm", `text-transform: none`, 44 px hoog, op beide breedtes (`h-r5-olijfboom-maat-390.png`, `-1280.png`). Weg.
4. Zelfde product, vaste koopbalk: "240 cm - €599,95" staat er helemaal; op 390 px 116,9 px tekst in 150 px ruimte, op 1280 px 124,7 px in 125 px (`h-r5-olijfboom-plakbalk-390.png`, `-1280.png`). Weg; op desktop is de marge 0,3 px.
5. Artikel `travertijn-in-huis-onderhoud-en-combineren`: "03-12-2026 · Sylvana, InHuys", 14 px, op beide breedtes (`h-r5-artikel-datum-390.png`, `-1280.png`). Weg.

### Tien pagina's met het oog bekeken, beide breedtes (niet eerder bekeken)
`/collections/fauteuils`, `/collections/kinderkamer`, `/collections/all`, artikel `woontrends-2025-van-greige-tot-bold-seventies`, `/blogs/trends/tagged/boucle`, `/policies/privacy-policy`, de 404-pagina, en de producten `eettafel-danish`, `vaas-athens`, `kaarsenhouder-cairn` (`data/tmp/h/r5.py paginas`, uitkomst `r5-paginas.json`: alle 20 metingen thema 210233098579, geen overloop, geen consolemelding buiten de bekende). Bladen `h-r5-<naam>-390-<n>.png` en `h-r5-<naam>-1280-<n>.png`; volle stroken in `data/tmp/h/r5-vol/`. Nameting van de bevindingen: `data/tmp/h/r5-rest.py`, uitkomst `r5-rest.json`. De vervaagde miniaturen op een blad van de hele pagina komen van de opname; in het gewone beeld staan ze er (`h-r5-danish-miniaturen2-1280.png`).
In orde: de drie collecties (kop, ingekorte tekst met "Lees meer", raster op één lijn, rijen 30 px uit elkaar, filterkolom), paginering, productpagina's (koopblok, specificaties, advies, tabs, veelgestelde vragen, "Waarom InHuys"), privacybeleid in je-vorm. Nieuw of blijvend, zelf te herstellen:
1. 404-pagina, 390 en 1280 px: de knop heet "Ga naar huis", een letterlijke vertaling van "Go home"; de kop is "Oeps!" met daaronder "Pagina niet gevonden!" in een ander lettertype (`h-r5-404-knop-390.png`, `h-r5-404-knop-1280.png`). De tekst staat in de thema-vertaling (`locales/nl.json`, regel 14). Spoor C. Middel.
2. `/pages/interieuradvies`, 390 px: onder het ene beeld van het blok "Flitsadvies" (sectie `favorite_product_slider`) staat de bediening "‹ 1 / 1 ›" met twee pijlen van 44 px, terwijl er niets te bladeren valt; op 1280 px staat er geen bediening (`h-r5-advies-slider-390.png`). Spoor C. Laag.
3. Productpagina's, 390 en 1280 px: de kop "Recent bekeken" staat gecentreerd (tekst van x 515 tot 765) boven kaarten die links beginnen (x 64), terwijl "Anderen bekeken ook" links staat; de kaarten onder "Recent bekeken" missen de merkregel die de kaarten erboven wel hebben (`h-r5-recent-bekeken-1280.png`, `h-r5-recent-bekeken-zicht-390.png`). Spoor C. Laag.
4. `/policies/privacy-policy`, beide breedtes: de opsommingen hebben een regelhoogte van 32 px tegenover 24 px in de alinea's, waardoor de lijsten losser staan dan de tekst eromheen (`h-r5-privacy-390-1.png`, `h-r5-privacy-1280-1.png`). Geldt voor elk beleid met een lijst. Spoor C. Laag.
5. Telefoon, pagina's met lopende tekst: de ronde knop "Terug naar boven" (44 x 44, x 330 tot 374, vast op y 714) ligt over het eind van de tekstregels ("lege hoe…", "laat ope…") (`h-r5-olijfboom-maat-390.png`, `h-r5-artikel-datum-390.png`). Hangt samen met de keuze over het venster "Gratis Adviesgesprek" die bij de eigenaar ligt (bord, C → eigenaar). Spoor C. Laag.
6. `/blogs/trends/tagged/boucle`, beide breedtes: het kruimelpad eindigt op "boucle" (kleine letter, zonder accent) en de kop blijft "Inspiratie", zodat de pagina niet zegt welke selectie de bezoeker ziet; op 1280 px staat één smalle kaart links naast een leeg vlak (`h-r5-blogtag-boucle-390-1.png`, `h-r5-blogtag-boucle-1280-1.png`). Spoor C of E. Laag.
Niet zelf te herstellen of inhoud:
7. `vaas-athens`, `kaarsenhouder-cairn` en de kaart van "Anyar witte keramische vaas": de eerste foto toont het voorwerp afgesneden (vaas zonder linker- en onderkant, kaarsenhouder zonder voet). De bron is zo (`..._1200x1200_fill.jpg`, vierkant, `object-fit: contain`); de beelden zijn van Orderchamp (regel 7). Spoor D of de eigenaar (`h-r5-vaas-athens-390-1.png`, `h-r5-kaarsenhouder-cairn-390-1.png`, `h-r5-coll-all-390-1.png`).
8. Specificaties: "Herkomst" heeft op `vaas-athens` de waarde "Pole To Pole · handgemaakt in Indonesië" en op `kaarsenhouder-cairn` "Pole To Pole · met de hand gemaakt in India" (merk in de herkomstregel; op `eettafel-danish` "China (Pole To Pole)"); de regel "Materiaal frame" staat ook bij een vaas en een kaarsenhouder. Spoor I. Laag.
9. Artikel "Woontrends 2025": geen rubriek boven de titel, auteur "Jeffrey Jong" in plaats van "Sylvana, InHuys", een verwijzing naar "onze ronde Oak Pure tafel", en in de zoekresultaten de samenvatting "2025 Het Jaar Van Contrast." (`h-r5-artikel-woontrends-390-1.png`, `h-r5-zoeken-1280-1.png`). Spoor E. Laag.
Opmerkingen zonder oordeel "fout": op `/pages/interieuradvies` staat het moodboard twee keer (kaart "Flitsadvies" en het productblok onderaan) en staat boven "Flitsadvies · gratis" het kleine opschrift "Interieuradvies"; de merknaam "JUPIDUU - DESIGNED FOR KIDS" beslaat op de telefoon twee regels per kaart (Orderchamp).

### Oordeel: is deze run schoon?
Nee. Het script is schoon (0 blokkerend na één herhaling; de twaalf nieuwe meldingen zijn vals en de controle is aangescherpt) en de vijf punten van ronde 7 zijn alle vijf weg. Op de tien nieuw bekeken pagina's staat één duidelijk zichtbaar punt dat wij zelf kunnen herstellen (de knop "Ga naar huis" op de 404-pagina) en vijf lage (bediening "1 / 1", kop "Recent bekeken", regelhoogte van lijsten, knop "Terug naar boven" over tekst, kruimelpad van de blogtag). Telling schone runs: 0 van 2. Run 6 is niet gestart.

### Wat nog herstel vraagt per spoor
- C: knoptekst op de 404-pagina; bediening van de productschuiver met één dia op de telefoon; uitlijning van de kop "Recent bekeken" en de merkregel op die kaarten; regelhoogte van lijsten in beleidsteksten; plek van "Terug naar boven" op de telefoon; kruimelpad en kop van een blogtag.
- I: waarde van "Herkomst" en het label "Materiaal frame" bij decoratie. E: artikel "Woontrends 2025". D: afgesneden eerste foto's (Orderchamp-beeld).
- F: de twee Safiya-titels (66 en 67 tekens), ongewijzigd.

### Alleen de eigenaar
Ongewijzigd: cookiebanner, filters Kleur en Materiaal, homepagetitel, de zes aanvaarde 404's, de twee Safiya-titels, Engelse Orderchamp-titels, de tekst van Flitsadvies, het venster "Gratis Adviesgesprek" en het formulier "Startgesprek".

### Voor de volgende tester
De tien pagina's voor de volgende run met het oog: `/collections/banken`, `/collections/decoratie`, `/collections/kunstplanten`, `/blogs/trends/tagged/travertijn`, het artikel `eetkamerstoelen-bij-een-ronde-tafel`, `/policies/contact-information`, en de producten `bank-new-york`, `eetkamerstoel-fuji`, `klimkoepel-climb-jump`, `plaid-dune-linnen`. Het hulpscript `data/tmp/h/r5.py` (bladen per pagina op beide breedtes met de opmaakmeting erbij, ronde 7, schuiver) schrijft naar `analyse/schermafdrukken/2026-12-04/`; pas `UIT` aan bij een andere datum. De volgende run is de eerste met de aangescherpte controle op dubbele tekst: verwacht daar 0 meldingen.

## Zesde run (21 december, thema-kopie, alle actieve productpagina's, na ronde 8, 9a en 9b) · `analyse/site-test-2026-12-21-run6.txt`
Gedraaid als voorgrondaanroepen: `--nieuw --alles --budget 500` (22:19), zeven keer `--alles --budget 500`, één keer `--alles --herhaal` en het verslag (klaar 23:24). Meettijd 62,8 minuten, 485 aanvragen. Eerste doorloop: `analyse/site-test-2026-12-21-run6-eerste-doorloop.txt`; verslag ook als `...-2026-12-21-alles.txt` en `.json`; stand `data/tmp/h/state-run6-kopie.json`, logboeken `data/tmp/h/run6-*.log`. Een eerste start om 22:11 is na acht minuten afgebroken en opnieuw met `--nieuw` begonnen, omdat het script de actieve producten nog uit de uitlezing van 1 december haalde (176); het leest nu de nieuwste `data/orderchamp/media-<datum>.json` (179). Een andere sessie heeft die tussenstand en de wijziging intussen vastgelegd (commits van 22:20 en 22:48); ik heb niets vastgelegd.
227 pagina's op telefoon en desktop (de 224 van run 5 plus `beeld-messing-zeeschildpad`, `beeld-struisvogel-messing` en `kussen-luuma`), 3 stromen, 0 niet getoetst. Alle 454 metingen hebben de sleutel `opmaak`; de vijf controles hadden iets te meten op 454 (tekstblokken), 160 (vakken met verborgen overloop), 384 (kaarten), 158 (keuzelijsten) en 295 (keuzeknoppen) metingen.
| soort | run 5 | run 6 | opmerking |
|---|---|---|---|
| blokkerend, eerste doorloop | 10 | 14 | alleen Shop Pay op desktop (`frame-ancestors`, 403 `chrome-error`) op 7 pagina's; buiten ons bereik |
| blokkerend, na herhaling | 0 | 0 | na één herhaling |
| cookiebanner | 224 | 227 | elke pagina; eigenaar |
| tikdoel, overloop, alt, kaartbeeld, koppen, meta, contrast | 0 | 0 | blijft schoon |
| title-lengte | 6 | 6 | homepage "InHuys" en de twee Safiya-titels; eigenaar |
| meta-lengte | 0 | 2 | nieuw: `beeld-messing-zeeschildpad`, omschrijving 156 tekens (grens 155), beide apparaten; I of F |
| stroom-filter | 2 | 2 | Kleur en Materiaal niet aan; eigenaar |
| stroom-koop | 1 | 1 | cookiebanner over "In winkelwagen" bij het eerste bezoek; eigenaar |
| console bekend (monorail) | 334 | 334 | acht regels weg (vier pagina's) en acht erbij (de drie nieuwe producten en `artboard`) |
| 404 aanvaard | 30 | 30 | gelijk |
| dubbele-tekst | 12 (vals) | 150 (vals) | zie hieronder; controle aangescherpt |
| afgekapte-tekst, rijruimte, afgekapte-keuzelijst, hoofdletter-optie | 0 | 0 | |
Per melding vergeleken met run 5 (pagina, apparaat, tekst): buiten `dubbele-tekst` en de gewisselde monorail-regels alleen erbij wat bij de drie nieuwe producten hoort (drie keer cookiebanner, twee keer meta-lengte).

### De 150 meldingen `dubbele-tekst`: vals, controle aangescherpt
Alle 229 gemelde blokken (150 meldingen op 100 productpagina's; 98 metingen op desktop, 52 op de telefoon) zijn een dia `div.m:column.swiper-slide` met precies één productkaart; de gemelde tekst begint elke keer met `[{"id": ...`, de variantgegevens in een `<script>` in de kaart. In 228 gevallen staan de twee dia's in twee verschillende secties (800 tot 1.100 px uit elkaar): hetzelfde product staat in "Anderen bekeken ook" en in "Recent bekeken", wat tijdens een run met 227 bezochte producten vaak voorkomt; in één geval (`eettafel-ellipse`, desktop) is het de lus-schuiver van run 5. Oorzaak: sinds ronde 8 hebben de kaarten onder "Recent bekeken" dezelfde merkregel als die onder "Anderen bekeken ook", zodat dezelfde kaart in beide secties letterlijk gelijk is; de JSON met variantgegevens tilt de dia over de drempel van 120 tekens, terwijl de zichtbare tekst van een kaart (merk, titel, prijs) korter is. Kaarten zijn volgens de opzet uitgezonderd; de dia eromheen was dat niet. Afdrukken: `h-r6-d-dubbel-anderen-1280.png`, `h-r6-d-dubbel-recent-1280.png` (en `-390`).
Aanscherping in `tools/site_test.py` (alleen `JS2`, niet vastgelegd): (a) tekst in `script`, `style`, `noscript` en `template` telt niet mee voor de lengte en de vergelijking; (b) een omhulsel van precies één kaart (dia, of lijst met één kaart) telt als kaart. Proef (`data/tmp/h/r6-punten2.py`, uitkomst `r6/punten2.json`): op tien productpagina's met bezoekgeschiedenis, beide breedtes, gaf de oude controle op dezelfde lading elf dubbele blokken op zeven ladingen en de nieuwe geen; de vier andere controles gaven op alle twintig ladingen dezelfde uitkomst; rekentijd 38 tot 107 ms tegen 28 tot 66 ms. Een lokale proefpagina met dezelfde kaart in twee secties en een echte dubbele alinea van 245 tekens: de oude controle meldt beide, de nieuwe alleen de alinea. Het verslag van run 6 is van vóór de aanscherping en houdt de 150 regels. De proefbestanden van 3 december (`proef.py`) zijn met de oude machine verloren gegaan.

### Tweede aanscherping: de stap "hamburger opent het menu"
De stap gaf "goed" zonder dat het menu openging: het script tikte op het midden van `.m-menu-button` (een `span` van 90 x 44 px), terwijl alleen `.m-hamburger-box` (44 x 44, x 3 tot 47) reageert, en telde daarna links met een maat, die de gesloten lade ook heeft (verborgen, 350 px buiten beeld). Gemeten met twaalf tikken (`r6-menu2.py`, `r6/menu-proef.json`): negen binnen het vak openen het menu, drie rechts ervan (x 59, 80, 100) niet. Voor de bezoeker werkt het menu dus; de meting was fout. De stap tikt nu op het vak en telt alleen links in een open lade die in beeld staan; uitkomst "7 zichtbare menulinks", lade open (`h-r6-d-menustap-390.png`). De menustap in de verslagen van run 1 tot en met 6 zegt dus niets; het open menu is in elke oogronde wel gezien.

### Oogronde: elk sjabloon één keer, 390 en 1280 px
Eigen script `data/tmp/h/r6.py` (bladen per scherm, cookiebanner en voorbeeldbalk verborgen, algemene meting en zichtbare tekst per lading in `data/tmp/h/r6/`): homepage, `/collections`, `/collections/banken`, `/collections/all?page=2`, `/search?q=bank`, `/search?q=qqzzxw+wwvvkk` (nul resultaten), `/cart` leeg en gevuld, `/pages/contact`, `/pages/interieuradvies`, `/pages/inspiratie`, `/pages/collecties`, `/pages/werkwijze`, `/blogs/trends`, artikel `boucle-onderhouden-zo-blijft-je-bank-mooi`, `/blogs/trends/tagged/travertijn`, `/policies/privacy-policy`, `/bestaat-niet-h-r6` en de producten `bank-new-york-middendeel`, `draaistoel-pebble`, `cloud-stoel-creme-set-van-2`, `vaas-hana`, `beeld-walvis-messing`, `kussen-luuma`. Alle 48 ladingen op thema 210233098579, geen overloop, geen scriptfout buiten Shop Pay, geen hartje, geen u-vorm of Engels in de zichtbare tekst. Toestanden op de telefoon: menu open (niveau 1, Collectie, onderkant), zoeklade (leeg, "bank", nul resultaten), filterlade, kleur Beige op de Pebble (foto 6 / 10, €429,95, `?variant=`), "In winkelwagen", lade met "Maak het compleet"; op desktop maat S op de Hana, lade, `/cart`, kaart in zweeftoestand. 128 afdrukken `analyse/schermafdrukken/2026-12-21/h-r6-*.png` (bladen `h-r6-<naam>-<breedte>-<n>`, toestanden `h-r6-st-*`, details `h-r6-d-*`). Met het oog bekeken: 67 bladen, elk sjabloon op de telefoon en de meeste op desktop; op desktop niet apart bekeken (wel gemeten en op tekst doorzocht): `/collections`, nul resultaten, lege winkelwagen, werkwijze, blogtag en de producten Pebble, Cloud, Hana en Luuma, plus blad 2 tot 5 van het privacybeleid.

Stand van de 31 themapunten uit `H-oogronde.md`: 30 hersteld, 1 deels.
- Hersteld (nagelopen op afdruk of meting): 1 (voet volledig boven de koopbalk), 2 (één melding "Tijdelijk niet leverbaar"), 3 (één kop, één knopstijl), 4, 5 (0 hartjes op 48 ladingen), 6 ("Vanaf €49,95"), 8 (65 tot 1215), 9 (kruimelpad op x 65 en 15 op alle sjablonen, h1 links, 40 en 32 px), 10 ("Banken"), 11, 12 (kolom tot x 845), 13, 14 (geen bolletje bij één foto, teller "1 / 10" en "11 / 25"), 15 (geen voorraadregel bij Flitsadvies), 16, 17, 18, 19 ("« 1 2 3 »" op één regel), 20 (40 px, geen fout), 21, 22 ("Mijn account", "Inloggen", geen taalkeuze), 23 (vier iconen 22 x 22 op y 794, "Collectie" naar `/collections`), 24, 25, 26, 27, 28, 29, 30, 31.
- Deels: 7. De paginakop, kolom, kopgroottes en linkkleur van `/pages/inspiratie` en het beleid zijn gelijk aan de andere tekstpagina's; de lichte strook tussen het beige artikelblok en de voet staat er nog (48 px op 390, 80 px op 1280; `main` heeft die onderruimte), en dezelfde strook staat onder het beige blok van `/pages/interieuradvies` (`h-r6-d-strook-inspiratie-390.png`, `-1280.png`, `h-r6-d-strook-interieuradvies-390.png`, `-1280.png`). C noemt dit zelf als open na ronde 9b.

Nieuw of blijvend, zelf te herstellen:
| nr | pagina | breedte | wat er te zien is | afdruk | ernst | spoor |
|---|---|---|---|---|---|---|
| 1 | elke pagina met productkaarten | 1280 | Zweeft de muis over een kaart, dan schuift er een wit vlak van 147 x 68 px over de onderkant van de foto met de knoptekst in twee regels: "selecteer / opties" (kleine letter) of "Snel / toevoegen"; de ronde oogknop ernaast heet "Snelle kijk" (letterlijke vertaling van "Quick view"). De snelle weergave zelf is niet bekeken (twee pogingen om hem te openen mislukten in het script). | `h-r6-d-kaart-zweef-detail-1280.png`, `h-r6-d-kaart-zweef-1280.png` | middel | C |
| 2 | `/pages/inspiratie`, `/pages/interieuradvies` | 390, 1280 | Lichte strook van 48 en 80 px tussen het beige blok en de beige voet (punt 7 van de oogronde, tweede deel). | `h-r6-d-strook-*.png` | laag | C |
| 3 | `/pages/interieuradvies` | 390, 1280 | Bruine band met de enige cursieve kop van de site ("Kies de vorm die bij je vraag past"); de kop "3D-interieurontwerp compleet · prijs op aanvraag" breekt op de telefoon met "· prijs op aanvraag" aan het begin van de tweede regel en op desktop met alleen "aanvraag" op de tweede regel; de lopende tekst in het beige blok staat gecentreerd, op de andere tekstpagina's links. | `h-r6-advies-390-1.png`, `h-r6-advies-1280-1.png`, `-2.png` | laag | C, E |
| 4 | homepage, blok "Ontwerp dat past" | 1280 | De eerste tekstregel begint 7 px naast de foto (foto tot x 640, tekst vanaf 647). | `h-r6-home-1280-2.png` | laag | C |
| 5 | `/cart` | 390, 1280 | De kaarten onder "Recent bekeken" hebben geen merkregel (0 van 11 en 0 van 15), op de productpagina wel; op desktop staan "Opmerking" en "Kortingscode" met het icoon boven de tekst (60 px hoog), in de lade en op de telefoon met het icoon ervoor. | `h-r6-cart-vol-1280-1.png`, `h-r6-cart-vol-390-1.png`, `h-r6-st-koop-1280-1.png` | laag | C |
| 6 | `/blogs/trends`, `/search?q=bank`, het artikel zelf | 390, 1280 | Blijvend sinds run 5: artikel "Woontrends 2025: van Greige tot Bold Seventies" zonder rubriek op de kaart, auteur "Jeffrey Jong", samenvatting "2025 Het Jaar Van Contrast." | `h-r6-blog-1280-1.png`, `h-r6-zoek-bank-1280-1.png` | laag | E |
| 7 | `/blogs/trends`, blogtagpagina's | 390, 1280 | Blijvend: de tag heet "Boucle" (zonder accent) in de lijst "Tags". | `h-r6-blog-390-1.png` | laag | E |
| 8 | artikel `boucle-onderhouden-zo-blijft-je-bank-mooi` | 390, 1280 | "Sand Bouclé" en "kokos" in de tekst; de knoppen en specificaties van `bank-new-york-middendeel` zeggen nu "Zand bouclé" en "Coco". | `h-r6-artikel-boucle-390-1.png` | laag | E |
| 9 | `cloud-stoel-creme-set-van-2` | 390, 1280 | Keuze "Crème" en "Karamel", maar "Kleur en afwerking: Crème" en een inleiding die alleen crème noemt (bij de Pebble is Pistache wel in de tekst en de tabel gezet). | `h-r6-p-cloud-creme-390-1.png` | laag | I |
| 10 | `kussen-luuma` (nieuw) | 390, 1280 | Label "Materiaal bekleding" bij een kussen; afmetingen "(b × d × h)" tegenover "(h × b × d)" elders; "wit katoen" bij een foto van een wit kussen met bruine banen en een kwast (Orderchamp is de basis; zoals Hana "bruin", ter beoordeling). | `h-r6-p-kussen-luuma-390-1.png` | laag | I, C |
| 11 | `beeld-messing-zeeschildpad` (nieuw) | n.v.t. | SEO-omschrijving 156 tekens (grens 155); niet zichtbaar op de pagina. | verslag | laag | I, F |
Opmerkingen zonder oordeel "fout": bij een uitverkocht product staat "Tijdelijk niet leverbaar" boven een knop "Uitverkocht" (twee woorden voor één toestand); in de voet breekt "KvK 88545857 · btw / NL8680053B01" midden in het btw-nummer; de h1 van de 404-pagina is op desktop 60 px. Niet meegeteld volgens opdracht: de cookiebanner, het formulier van Shopify Forms (op de homepage en de adviespagina staat in de meetbrowser alleen de kop met de zin "Vul het formulier in ..."), de zwarte knop van de app, Hana "bruin", Pistache en Karamel zonder foto en doorgestreept, Engelse Orderchamp-titels, afgesneden bronfoto's. Het telefoonnummer staat nog in de bovenbalk, de voet, op contact en op de adviespagina ("of bel"); het besluit "niet bellen" is van 21 december 22:14 en loopt bij E en C.

### Oordeel: is deze run schoon?
Nee. Het script is schoon (0 blokkerend na één herhaling; de 150 meldingen `dubbele-tekst` zijn vals en de controle is aangescherpt) en 30 van de 31 themapunten zijn hersteld. Er staan elf punten die wij zelf kunnen herstellen: één middel (knoptekst op de kaart in zweeftoestand op desktop) en tien laag, waarvan drie blijvend (strook onder het beige blok, artikel Woontrends, tag "Boucle"). Telling schone runs: 0 van 2. Run 7 is niet gestart.

### Voor de volgende tester
Begin met `--nieuw --alles`; verwacht 0 meldingen `dubbele-tekst` en een menustap die echt opent. Het hulpscript `data/tmp/h/r6.py <run> paginas|stromen|desk|menu` maakt de bladen; de lijst staat in `PAG`. Voor run 7 andere voorbeelden: `/collections/decoratie`, `/collections/all?page=5`, `/search?q=vaas`, artikel `interieur-inrichten-na-een-verbouwing`, `/blogs/trends/tagged/boucle`, `/policies/contact-information`, en de producten `bank-londen-6-zits-tan`, `draaistoel-storm`, `cloud-stoel-karamel-set-van-2`, `vaas-kristal`, `eetkamerstoel-fuji` (uitverkocht), `beeld-struisvogel-messing` (nieuw). Bekijk op desktop ook de kaart in zweeftoestand en de snelle weergave achter de oogknop.

## Zevende run (22 december, thema-kopie, alle actieve productpagina's, na ronde 10 en de teksten "niet bellen") · `analyse/site-test-2026-12-22-run7.txt`
Gedraaid als voorgrondaanroepen: `--nieuw --alles --budget 500` (09:22), zeven keer `--alles --budget 500`, één keer `--alles --herhaal` en het verslag (klaar 10:26). Meettijd 62,6 minuten, 485 aanvragen. Eerste doorloop: `analyse/site-test-2026-12-22-run7-eerste-doorloop.txt`; verslag ook als `...-2026-12-22-alles.txt` en `.json`; stand `data/tmp/h/state-run7-kopie.json`, logboeken `data/tmp/h/run7-*.log`, vergelijking `data/tmp/h/r7-vergelijk.txt`. Niets gewijzigd aan thema, Shopify, teksten of `tools/site_test.py`; geen commit.
227 pagina's op telefoon en desktop (dezelfde 227 als in run 6), 3 stromen, 0 niet getoetst. Alle 454 metingen op thema 210233098579 met de sleutel `opmaak`; de vijf controles hadden iets te meten op 454 (tekstblokken), 160 (vakken met verborgen overloop), 384 (kaarten), 158 (keuzelijsten) en 296 (keuzeknoppen) metingen.
| soort | run 6 | run 7 | opmerking |
|---|---|---|---|
| blokkerend, eerste doorloop | 14 | 14 | alleen Shop Pay op desktop (`frame-ancestors`, 403 `chrome-error`) op 7 pagina's; buiten ons bereik |
| blokkerend, na herhaling | 0 | 0 | na één herhaling |
| cookiebanner | 227 | 227 | elke pagina; eigenaar |
| tikdoel, overloop, alt, kaartbeeld, koppen, meta, contrast | 0 | 0 | blijft schoon (de tikdoelmeting dekt kop, filterbalk, koopblok, voet en onderbalk, niet de productkaart; zie punt 1) |
| title-lengte | 6 | 6 | homepage "InHuys" en de twee Safiya-titels; eigenaar |
| meta-lengte | 2 | 0 | `beeld-messing-zeeschildpad` is hersteld |
| stroom-filter | 2 | 2 | Kleur en Materiaal niet aan; eigenaar |
| stroom-koop | 1 | 1 | cookiebanner over "In winkelwagen" bij het eerste bezoek; eigenaar |
| console bekend (monorail) | 334 | 334 | gelijk |
| 404 aanvaard | 30 | 30 | gelijk |
| dubbele-tekst | 150 (vals) | 0 | de aangescherpte controle geeft geen melding meer |
| afgekapte-tekst, rijruimte, afgekapte-keuzelijst, hoofdletter-optie | 0 | 0 | geen melding, dus niets te beoordelen |
Per melding vergeleken met run 6 (soort, pagina, apparaat, tekst): 152 regels weg (150 `dubbele-tekst`, 2 `meta-lengte`), 0 erbij. De menustap opent nu echt: "7 zichtbare menulinks", 17 links gevonden.

### Oogronde: elk sjabloon één keer met andere voorbeelden, 390 en 1280 px
Eigen script `data/tmp/h/r7.py` (kopie van `r6.py` met de pagina's van run 7 en 8, de telling van `tel:` en `"telephone"` per lading en de tik op het hamburgervak): homepage, `/collections`, `/collections/stoelen`, `/collections/decoratie`, `/collections/all?page=5`, `/search?q=vaas`, `/search?q=xqzvw+kkjjpp` (nul resultaten), `/cart` leeg en gevuld, `/pages/contact`, `/pages/interieuradvies`, `/pages/inspiratie`, `/pages/collecties`, `/pages/werkwijze`, `/blogs/trends`, artikel `interieur-inrichten-na-een-verbouwing`, `/blogs/trends/tagged/boucle`, `/policies/contact-information` (de winkel heeft naast het privacybeleid geen ander beleid; verzending en voorwaarden geven 404), `/bestaat-niet-h-r7` en de producten `bank-amsterdam-2-5-zits`, `eetkamerstoel-fuji`, `tafellamp-tierra-gloed`, `kunstplant-olijfboom`, `beeld-struisvogel-messing`, `springplek-binnen`. Alle 50 ladingen op thema 210233098579, geen overloop, geen hartje, één h1 per pagina, h1 en kruimelpad op x 65 (1280) en x 15 (390) op alle sjablonen behalve de homepage, de productpagina (titel in de koopkolom) en de 404, geen scriptfout buiten Shop Pay; geen u-vorm in de zichtbare tekst. Toestanden op de telefoon: menu open (niveau 1 en "Over InHuys"), zoeklade (leeg, "vaas", nul resultaten), filterlade op `/collections/decoratie`, maat L op de Tierra Gloed (€99,95, `?variant=`), "In winkelwagen", lade met "Maak het compleet", gevulde winkelwagen; op desktop maat 180 cm op de olijfboom, lade, `/cart`, acht kaarten in zweeftoestand. 120 afdrukken `analyse/schermafdrukken/2026-12-22/h-r7-*.png` (bladen `h-r7-<naam>-<breedte>-<n>`, toestanden `h-r7-st-*`, details `h-r7-d-*`); metingen in `data/tmp/h/r7/` (`log.jsonl`, `kaart.json`, `kaart2.json`, `optie.json`, `punten.json`, `boucle.json`, `tekst/`). Met het oog bekeken: 44 afdrukken, elk sjabloon op de telefoon (van de olijfboom, de struisvogel en de springplek het eerste blad), en op desktop de homepage (blad 2 en 3), de adviespagina (blad 1), de gevulde winkelwagen, de Tierra Gloed (blad 1) en de kaarten in zweeftoestand. Op desktop niet apart bekeken (wel gemeten en op tekst doorzocht): de overige bladen. Het uitklapmenu op desktop is niet vastgelegd (twee pogingen met een verkeerde selector, daarna gestopt); de zoeklade en de filterlade zijn alleen op tekst nagelopen.

De drie lijsten van de aanvulling:
1. Niet bellen: in orde. Op alle 50 ladingen (24 pagina's en de gevulde winkelwagen, beide breedtes) `tel:` 0 en `"telephone"` 0, in de ruwe HTML van de server en in de pagina na het laden; het woord "bel" (ook "bellen", "belt", "gebeld", "telefonisch") 0 keer in de zichtbare tekst. Bovenbalk "WhatsApp" naast het e-mailadres; voet en contactlijst "WhatsApp: +31 6 12932148" naar wa.me; het nummer staat verder alleen in de zin "of stuur een WhatsApp naar +31 6 12932148" op de adviespagina en als "Telefoonnummer: +31612932148" op `/policies/contact-information` (winkelgegevens, eigenaar).
2. Ander beeld: in orde. Hero van de adviespagina: interieurfoto, op 1280 px witte tekst leesbaar op de donkere laag, op 390 px donkere tekst links onder de foto (`h-r7-advies-1280-1.png`, `h-r7-advies-390-1.png`). Homepage "Ontwerp dat past": één vierkant beeld (525 x 525 en 360 x 360), geen schuif, kop en tekst links op x 690, dezelfde lijn als "Ik ben Sylvana" (`h-r7-home-1280-2.png`). "Showroom in Purmerend": gecentreerd tekstblok van 720 px zonder beeld en zonder lege kolom (`h-r7-home-1280-3.png`).
3. De elf punten van run 6: negen hersteld, twee liggen nu bij de eigenaar. Hersteld: (1) kaart in zweeftoestand op desktop: één bruine knop van 167 x 44 px op één regel, "In winkelwagen" of "Kies opties", geen wit vlak, geen oogknop (`h-r7-d-kaart-zweef-1280.png`); (2) strook 0 px onder `/pages/inspiratie` en `/pages/interieuradvies` op beide breedtes (`h-r7-d-strook-*.png`); (3) adviespagina: tussenkop niet cursief, tekst links, "gratis" en "prijs op aanvraag" op een eigen regel; (4) "Ontwerp dat past"; (5) `/cart`: "Recent bekeken" 3 van 3 kaarten met merkregel, "Opmerking" en "Kortingscode" 208 x 44 met het icoon voor de tekst (`h-r7-cart-vol-1280-1.png`); (7) tag "Bouclé" op de blog, kruimelpad "Bouclé" en kop "Artikelen: bouclé" op de tagpagina; (8) artikel over bouclé: "zand bouclé" en "coco", geen "Sand Bouclé" of "kokos"; (10) `kussen-luuma`: "Materiaal: Katoen" en afmetingen "15 × 60 × 40 cm (h × b × d)"; (11) meta-lengte zeeschildpad. Bij de eigenaar: (6) artikel Woontrends, (9) "Kleur en afwerking: Crème" bij Karamel.

Stand van de 31 themapunten uit `H-oogronde.md`: 31 hersteld. Punt 7 (de strook) was in run 6 deels en is nu weg. Op de bladen van deze run opnieuw gezien: 5 (0 hartjes op 50 ladingen), 9 (één paginakop), 10, 14 (teller "6 / 25", "10 / 15", "1 / 16"; bolletjes bij vijf en acht foto's), 17, 19 ("1 2 »" op één regel), 22 ("Mijn account", "Inloggen"), 24 (laatste rij tegels gecentreerd), 25, 28, 29, 31; de overige zijn in run 6 nagelopen en nu niet opnieuw.

Nieuw, zelf te herstellen:
| nr | pagina | breedte | wat er te zien is | afdruk | ernst | spoor |
|---|---|---|---|---|---|---|
| 1 | elke pagina met productkaarten (collectie, zoeken, "Anderen bekeken ook") | 390 | Nieuw sinds ronde 10: op kaarten van producten met varianten staat rechtsboven over de foto een ronde witte knop met een tasje, 34 x 34 px (onder de 44 px), label "Kies opties"; een tik opent de productpagina, net als de kaart zelf. Kaarten zonder varianten hebben geen knop, terwijl juist die direct in de winkelwagen kunnen. Geteld: stoelen 17 van 24, banken 13 van 23, vazen 5 van 20, decoratie 1 van 24. In run 6 stond er op de telefoon geen knop op de kaart; C meldt na ronde 10 "geen knop over de foto" bij een afdruk van `/collections/vazen`; daar heeft nu 5 van de 20 kaarten de knop. | `h-r7-d-kaartknop-390.png`, `h-r7-coll-stoelen-390-1.png`, `h-r7-zoek-vaas-390-1.png` | middel | C |
| 2 | zeven productpagina's: `kunstplant-olijfboom`, `vaas-hana`, `vaas-kiko`, `kaarsenhouder-pebble`, `kaarsenhouder-kawdera`, `kandelaar-lumiere`, `hanglamp-raffia-resort`; ook lade en `/cart` | 390, 1280 | Engels: boven de maatknoppen staat "Size: 150 cm", in de lade en op `/cart` "Size: 180 cm". In run 6 stond op `vaas-hana` "Maat: L". Oorzaak: de optie heet in Shopify nu "Size" met hoofdletter (uitlezing 20 december: "size"); de vertaaltabel `data/orderchamp/kleurnamen.json` kent "size" en niet "Size". Gemeten op de 32 actieve producten met een afwijkende optienaam (`r7/optie.json`): de andere 25 tonen "Kleur", "Uitvoering" of "Diameter". | `h-r7-p-olijfboom-390-1.png`, `h-r7-cart-vol-1280-1.png` | middel | C (tabel), I |
| 3 | `/collections/banken`, `/collections/stoelen`, `/collections/fauteuils`, `/collections/barkrukken` | 390, 1280 | "boucle" zonder accent in de collectietekst (banken: in de zichtbare inleiding, "bekleding in boucle of een stevige weefstof"; de andere drie achter "Lees meer"); overal elders "bouclé". Stond er al in run 6, toen niet opgemerkt. | `h-r7-d-boucle-banken-390.png`, `r7/boucle.json` | laag | E |
| 4 | `tafellamp-tierra-gloed` | 390, 1280 | De maten S en L hebben geen eigen foto: na de keuze L (€99,95) blijft de foto van de vloerlamp XL staan ("10 / 15"). Tekst en tabel noemen de voet "beige keramiek" en de kleur "Beige"; op alle foto's heeft de voet terracotta en witte strepen (zoals Hana "bruin": Orderchamp is de basis, dan hoort de afwijking onder "Opmerking"). | `h-r7-st-koop-390-1.png`, `h-r7-p-tierra-gloed-1280-1.png` | laag | I |
Opmerkingen zonder oordeel "fout": de productpagina opent op de duurste maat (Tierra Gloed XL €249,95 bij "Vanaf €79,95" op de kaart; in de oogronde al zo beschreven bij de Hana); in `/collections/decoratie` staan een parasol en een vloerbeschermer voor stoelpoten (spoor A); op `/collections` beginnen de tegels 8 px (390) en 45 px (1280) binnen de rand van de kop; in het menu en de voet gaan "Projecten", "Showroom Purmerend", "Veelgestelde vragen" en "Herroepen" naar de aanvaarde 404's. Niet meegeteld volgens opdracht: cookiebanner, formulier van Shopify Forms (alleen de kop en de zin "Vul het formulier in"), zwarte knop van de app, artikel Woontrends, "Crème" bij Karamel, Engelse Orderchamp-titels, `/policies/contact-information`.
Gaten in het script, niet gewijzigd: de controle op Engels kent "Size" alleen als losse regel en mist "Size: 150 cm"; de tikdoelmeting dekt de productkaart niet. Voorstel voor de hoofdsessie: beide toevoegen vóór de volgende run.

### Oordeel: is deze run schoon?
Nee. Het script is schoon (0 blokkerend na één herhaling, geen enkele melding van de vijf opmaaksoorten, per melding alleen regels weg tegenover run 6), "niet bellen" en het nieuwe beeld zijn in orde, de punten van run 6 zijn hersteld of liggen bij de eigenaar en alle 31 themapunten zijn hersteld. Met het oog staan er vier punten die wij zelf kunnen herstellen: twee middel (ronde knop van 34 px op de kaart op de telefoon, nieuw door ronde 10; "Size:" op zeven producten, nieuw door een optienaam met hoofdletter) en twee laag ("boucle" in vier collectieteksten; foto en kleur van de Tierra Gloed). Telling schone runs: 0 van 2. Run 8 is niet gestart.

### Voor de volgende tester
Begin met `--nieuw --alles`. `data/tmp/h/r7.py <run> paginas|stromen|desk` heeft de lijst voor `r8` al klaar (collecties verlichting en kunstplanten, `/collections/all?page=3`, `/search?q=stoel`, artikel `eetkamerstoelen-bij-een-ronde-tafel`, tag `eetkamerstoelen`, privacybeleid, de producten `bank-londen-6-zits-tan`, `draaistoel-storm`, `cloud-stoel-karamel-set-van-2`, `vaas-kristal`, `klimkoepel-climb-jump`, `plaid-dune-linnen`). Nametingen: `r7-kaart.py` en `r7-kaart2.py` (knop op de kaart), `r7-optie.py` (naam van de keuzegroep), `r7-punten.py` (strook, homepageblokken, winkelwagen, Luuma, artikel), `r7-boucle.py`. De selector voor het uitklapmenu op desktop in `desk()` pakt de link van het telefoonmenu; eerst de juiste selector zoeken.
