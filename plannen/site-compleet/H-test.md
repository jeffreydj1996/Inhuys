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
