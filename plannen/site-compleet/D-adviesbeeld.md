# D · Beeld bij interieuradvies (voorstel, 21 december 2026)

Aanleiding: de eigenaar zegt dat voor het interieuradvies andere foto's gebruikt mogen worden; oogronde punt 33 en 43 (`H-oogronde.md`). Dit is een voorstel. Er is niets geplaatst: geen schrijfactie in Shopify, niets aan het thema, geen upload, geen commit.

Contactblad (per plek links het huidige en rechts het voorgestelde beeld): `analyse/schermafdrukken/2026-12-21/d-adviesbeeld-voorstel.png`.

## 1 · Uitkomst in het kort

- In Shopify staan 6 verschillende eigen beelden die voor advies bruikbaar zijn: drie interieurfoto's, één portret, één plattegrond en één moodboard. Er is geen 3D-render, geen foto van de showroom en geen voor- en nafoto van een eigen project.
- Twee plekken krijgen een ander beeld uit wat er is: de hero van de adviespagina (`Keizersgracht_213A-29.jpg`) en "Ontwerp dat past" op de homepage (`IMG_2144.jpg`, als één beeld).
- Twee plekken hebben geen geschikt eigen beeld: de kaart "3D-interieurontwerp compleet" (3D-render nodig) en "Showroom in Purmerend" (showroomfoto nodig).
- Het moodboard staat na dit voorstel nog op één plek van het thema (kaart Flitsadvies) en bij het product Flitsadvies; het portret alleen nog op de homepage bij "Ik ben Sylvana".
- De voor-na-schuif op de homepage toont nu een sfeerbeeld van leverancier MOOISA (Travertine Agano Vaas) als illustratie van eigen ontwerpwerk. Dat past niet bij de regel "geen leveranciersbeeld als eigen project".

## 2 · Beeldplekken, gemeten in de voorvertoning (thema 210233098579)

Bron: `data/out/theme-new/templates/page.interieuradvies.json` en `index.json` (build van 21 december), en de voorvertoning op 1280 en 390 px (`analyse/schermafdrukken/2026-12-21/d-plek-advies-*.png`, `d-plek-home-*.png`, `d-plek-werkwijze-*.png`; metingen in `data/tmp/d/plekken.json`). Over de afdrukken ligt de cookiemelding en de voorvertoningsbalk; de beeldplekken zelf zijn uitgelezen uit de pagina.

| Plek | Sectie en veld | Huidig bestand | Maat op 1280 / 390 px | Verhouding |
|---|---|---|---|---|
| Adviespagina, hero | `image_with_text_2_pwc7gk` · `image` (`hero_size: adapt`, overlay aan, tekst wit linksboven) | `Foto_Syl.jpg` | 1280 × 720 / 390 × 219 | liggend 16:9 (volgt het bestand) |
| Adviespagina, kaart "3D-interieurontwerp compleet" | `custom_content_rVw6MQ` · `text_card_with_image_UQL9Jn` · `image` | `Broers_PNG_1_e4b12141-9843-45e2-8875-8355589fd08b.jpg` | 555 × 370 / 360 × 240 | liggend 3:2 |
| Adviespagina, kaart "Flitsadvies" | `custom_content_rVw6MQ` · `text_card_with_image_B87UDz` · `image` | `Kopie_van_Schetsindeling_meubels.jpg` | 555 × 370 / 360 × 240 | liggend 3:2 |
| Adviespagina, beeld in de tekst | `image_with_text_KnKEWC` | staat sinds ronde 9b uit (moodboard) | niet zichtbaar | n.v.t. |
| Homepage, hero | `1621243260e1af0c20` · blok `hero` · `background` | `Keizersgracht_213A-26.jpg` | 1280 × 720 / 390 × 219 | liggend 16:9 |
| Homepage, "Ontwerp dat past" (voor-na-schuif) | `custom_content_KiFzqG` · `image_comparison_fRB8LR` · `before_image`, `after_image` | `5b571251-56f1-4afc-99c9-63f601a2bc26_1200x1200_fill_2.jpg` (voor) en `..._fill.jpg` (na) | 575 × 575 / 360 × 360 | vierkant 1:1 |
| Homepage, "Ik ben Sylvana" | `image_with_text_kLGLNN` · `image` | `Foto_Syl_2.jpg` | 525 × 420 / 360 × 288 | liggend 5:4 |
| Homepage, "Showroom in Purmerend" | `showroom` · `image` (`tools/theme_build.py` regel 131) | `Kopie_van_Schetsindeling_meubels.jpg` | 525 × 350 / 360 × 240 | liggend 3:2 |
| Homepage, "Plan een adviesgesprek" | `apps_6qnUth` (formulier) | geen beeld | n.v.t. | n.v.t. |
| Homepage, "Zo werken we" | `werkwijze` (`inhuys-icoonblok`) | geen beeld, vier iconen | n.v.t. | n.v.t. |
| `/pages/werkwijze` | `page.json` (`inhuys-pagina`) | geen beeld (0 beelden in de pagina) | n.v.t. | n.v.t. |
| Product Flitsadvies | productbeeld (media van het product) | `Kopie_van_Schetsindeling_meubels.jpg`, alt "Flitsadvies InHuys" | productgalerij | liggend 3:2 (bestand) |

Uitgeschakelde secties verwijzen nog naar `Foto_Syl.jpg` (`image_with_text_2_jYyKkc`, `image_with_text_BrRBYf`), naar het moodboard (`image_with_text_KnKEWC`, homepage `projecten` · `project2`) en naar `Keizersgracht_213A-26.jpg` (`projecten` · `project1`). Ze zijn niet zichtbaar; als C er één aanzet, geldt dit voorstel ook daar.

## 3 · Wat er is

Uitlezing: `files(query: "media_type:IMAGE -used_in:product")`, één pagina, 43 bestanden (`data/tmp/d/bestanden.json`). Het filter `-used_in:product` haalt de productbeelden er aan de kant van Shopify uit; vergeleken met `data/orderchamp/media-2026-12-20.json` staat geen van de 43 onder een product. Daarbij komt het enige eigen beeld dat wél aan een product hangt: het moodboard bij Flitsadvies. Alle 44 zijn bekeken op 480 px, de kandidaten ook op 1400 px en `IMG_2144.jpg` op ware grootte.

### Eigen beeld, bruikbaar (10 bestanden, 6 verschillende beelden)

| Bestand | MediaImage | Maat | Wat erop staat | Scherp en groot genoeg |
|---|---|---|---|---|
| `Keizersgracht_213A-26.jpg` | `gid://shopify/MediaImage/54838765388115` | 2000 × 1125 | Woonkamer met wandmeubel, televisie, haard, gele fauteuil en ronde salontafel | Scherp; hero ja (16:9) |
| `Keizersgracht_213A-29.jpg` | `gid://shopify/MediaImage/55214457487699` | 2000 × 1333 | Dezelfde woonkamer vanuit de andere hoek: hanglampen, hoge glazen pui, grijze bank, ronde salontafel | Scherp; hero ja (3:2) |
| `IMG_2144.jpg` | `gid://shopify/MediaImage/54838708502867` | 6000 × 3375 | Woonkamer met een wand van donker marmer, haard en televisie tussen donkere maatwerkkasten, bruine bank; rechts op de plank twee fotolijstjes | Tot 2000 px breed scherp; op ware grootte zacht (bestand van 1 MB). Hero en kaart ja |
| `Foto_Syl.jpg` | `gid://shopify/MediaImage/54839125442899` | 1668 × 938 | Gezinsportret, liggend: twee volwassenen met twee kinderen, gitaar en plant links | Scherp; hero ja |
| `Foto_Syl_2.jpg` | `gid://shopify/MediaImage/54893290717523` | 1173 × 938 | Hetzelfde portret, uitsnede 5:4 | Scherp; kaart ja, hero nee |
| `Foto_Syl_e4b5dbc3-947b-4165-b627-bef3c99cb95b.jpg` | `gid://shopify/MediaImage/54978569240915` | 750 × 938 | Hetzelfde portret, staande uitsnede 4:5 | Scherp; te klein voor hero en kaart (750 breed) |
| `Broers_PNG_1_e4b12141-9843-45e2-8875-8355589fd08b.jpg` | `gid://shopify/MediaImage/55215647424851` | 6141 × 4095 | Plattegrond in kleur (2D) van een woonkamer met open keuken: bank, eettafel, kookeiland | Scherp; kaart ja (3:2) |
| `Broers_PNG_1.jpg` | `gid://shopify/MediaImage/55215627862355` | 6667 × 3751 | Dezelfde plattegrond, 16:9 met meer rand | Scherp; hero-maat, maar een tekening is geen hero |
| `Broers_PNG_1.png` | `gid://shopify/MediaImage/55215575335251` | 991 × 900 | Dezelfde plattegrond, krap uitgesneden | Te klein voor een kaart (991 breed) |
| `Kopie_van_Schetsindeling_meubels.jpg` | `gid://shopify/MediaImage/55215028994387` (productbeeld Flitsadvies) | 4961 × 3308 | Moodboard: schetsplattegrond met pijlen naar bank, wandplank, barkruk, stoel, hanglamp, eettafel | Scherp; kaart ja (3:2) |

### Niet bruikbaar voor advies (34 bestanden)

- Gegenereerd trendbeeld, 2: `Greige_Bold_Seventies_house.png` (1536 × 1024) en de 16:9-versie (1536 × 864); in `D-beeld.md` al als AI-beeld benoemd. Niet gebruiken.
- Beeld van leveranciers, 19: de twee sfeerbeelden van MOOISA bij de Travertine Agano Vaas (`5b571251..._fill_2.jpg` nis met planken, `c5d135b1..._fill.png` vazen op tafel), stoel Yanai (5), marmeren waxinelichthouder (3), vaas, tafel, placemats, lantaarns en bank op een kleurvlak (5), Jupiduu-beelden met Duitse tekst (4).
- Logo's, 13: InHuys (3), Kluster (3), merken (MOOISA, Brut Homeware, House Nordic, Jesper Home, Rivièra Maison, Pole To Pole), iDEAL/Wero.

## 4 · Voorstel per plek

| Plek | Nu | Voorstel | Waarom |
|---|---|---|---|
| Adviespagina, hero | `Foto_Syl.jpg` (gezinsportret; hetzelfde portret staat op de homepage) | **`Keizersgracht_213A-29.jpg`** · `https://cdn.shopify.com/s/files/1/0965/8128/8275/files/Keizersgracht_213A-29.jpg?v=1751882546` · `gid://shopify/MediaImage/55214457487699` · 2000 × 1333 | Een echt interieur boven de pagina over ontwerp en inrichting. Het beeld staat nog op geen zichtbare plek van de nieuwe site. Het portret blijft op de homepage en staat dan niet meer dubbel. |
| Adviespagina, kaart "3D-interieurontwerp compleet" | `Broers_PNG_1_e4b12141-...jpg` (plattegrond in kleur, geen 3D) | **Geen geschikt eigen beeld.** Aanleveren: een 3D-render van een eigen ontwerp. Tot die er is blijft de plattegrond staan (`gid://shopify/MediaImage/55215647424851`). | De kaart belooft een ruimte in 3D en toont een platte tekening. De plattegrond is wel de eerste stap van dat ontwerp en staat nergens anders, dus hij kan tijdelijk blijven. |
| Adviespagina, kaart "Flitsadvies" | `Kopie_van_Schetsindeling_meubels.jpg` (moodboard met plattegrond) | **Houden.** `https://cdn.shopify.com/s/files/1/0965/8128/8275/files/Kopie_van_Schetsindeling_meubels.jpg?v=1751886568` · `gid://shopify/MediaImage/55215028994387` · 4961 × 3308 | Een moodboard met plattegrond is wat je bij een Flitsadvies bespreekt, en het is het beeld van het product Flitsadvies. Hier hoort het; van de andere plek gaat het weg. |
| Homepage, hero | `Keizersgracht_213A-26.jpg` | **Houden.** `gid://shopify/MediaImage/54838765388115` · 2000 × 1125 | Echt interieur, past 16:9 zonder uitsnede, staat alleen hier. |
| Homepage, "Ontwerp dat past" (voor-na-schuif) | sfeerbeeld van MOOISA bij de Travertine Agano Vaas, met en zonder vaas | **`IMG_2144.jpg` als één beeld, uitsnede 1:1** · `https://cdn.shopify.com/s/files/1/0965/8128/8275/files/IMG_2144.jpg?v=1749823709` · `gid://shopify/MediaImage/54838708502867` · 6000 × 3375; uitsnede x 1500 tot 4875 over de volle hoogte. Voor een echte schuif: aanleveren. | De tekst gaat over een plan dat klopt tot in het detail; de marmeren wand met ingebouwde haard tussen maatwerkkasten laat dat zien. Het huidige beeld is van een leverancier en stelt geen eigen project voor. Een eigen paar voor en na is er niet. |
| Homepage, "Ik ben Sylvana" | `Foto_Syl_2.jpg` | **Houden.** `gid://shopify/MediaImage/54893290717523` · 1173 × 938 | Het portret hoort bij de persoon. Na de wissel van de adviespagina staat het één keer op de site. |
| Homepage, "Showroom in Purmerend" | `Kopie_van_Schetsindeling_meubels.jpg` (moodboard) | **Geen geschikt eigen beeld.** Aanleveren: een foto van de showroom. Tot die er is: het blok zonder beeld. | Er bestaat geen foto van de showroom. Elk ander interieur zou de bezoeker laten denken dat hij de showroom ziet. |
| Homepage, "Plan een adviesgesprek" | geen beeld | Geen beeld. | Het blok is een formulier; een beeld erbij duwt het formulier op de telefoon omlaag. |
| `/pages/werkwijze` | geen beeld | Nu geen beeld. Levert de eigenaar twee renders, dan past de tweede bij stap 2 "Ontwerp in 3D". | Het eerdere voorstel (moodboard bij stap 2, `D-beeld.md` §10) vervalt: het moodboard blijft bij Flitsadvies. |
| Product Flitsadvies | `Kopie_van_Schetsindeling_meubels.jpg`, alt "Flitsadvies InHuys" | **Houden.** | Productbeeld en kaart horen bij dezelfde dienst. Beelden van een live product wijzigen wij niet (regel 2a). |

Reserve voor de hero van de adviespagina: `IMG_2144.jpg` (16:9, past in de plek zonder uitsnede). Dan staat de tekst beter rechts, over de donkere kast; links hangt een fel verlicht gordijn. In dat geval gaat `Keizersgracht_213A-29.jpg` als vierkante uitsnede naar "Ontwerp dat past", en staat dezelfde kamer twee keer op de homepage. Daarom is dit de tweede keus.

### Alt-teksten (voorstel; de eerste vijf bestanden hebben nu een lege alt, het moodboard heeft er een)

| Bestand | Alt nu | Voorstel |
|---|---|---|
| `Keizersgracht_213A-29.jpg` | leeg | "Woonkamer met hanglampen, een hoge glazen pui en een ronde salontafel, ingericht door InHuys" |
| `IMG_2144.jpg` | leeg | "Woonkamer met een wand van donker marmer, haard en televisie tussen donkere maatwerkkasten" |
| `Broers_PNG_1_e4b12141-9843-45e2-8875-8355589fd08b.jpg` | leeg | "Plattegrond in kleur van een woonkamer met open keuken, met bank, eettafel en kookeiland ingetekend" |
| `Keizersgracht_213A-26.jpg` | leeg | zie `D-beeld.md` §3 ("Woonkamer in een grachtenpand, ingericht door InHuys") |
| `Foto_Syl_2.jpg` | leeg | zie `D-beeld.md` §3 |
| `Kopie_van_Schetsindeling_meubels.jpg` | "Flitsadvies InHuys" | blijft ongewijzigd (regel 4) |

"Ingericht door InHuys" kan alleen blijven staan als de eigenaar bevestigt dat het project van InHuys is (vraag 1 hieronder). Het thema vult nu bij een lege alt de kop van het blok in ("Interieuradvies", "3D-interieurontwerp compleet").

## 5 · Voor spoor C (niet uitgevoerd)

1. Adviespagina, hero: `image` van `image_with_text_2_pwc7gk` naar `shopify://shop_images/Keizersgracht_213A-29.jpg`. De plek staat op `hero_size: adapt` en volgt het bestand: met dit beeld (3:2) wordt de hero 1280 × 853 op desktop en 390 × 260 op de telefoon, nu 720 en 219 hoog. Wil je de hoogte van nu houden, kies dan een vaste hero-hoogte of gebruik de uitsnede 16:9 (`data/tmp/d/uitsneden/advies-hero-keizersgracht-29-16x9.jpg`, 2000 × 1125, y 104 tot 1229; die moet dan eerst in Bestanden staan). Het beeld is lichter dan het portret: meet het contrast van de witte tekst linksboven na de wissel.
2. Homepage, "Showroom in Purmerend": het veld `image` leeg tot de showroomfoto er is (`tools/theme_build.py` regel 131).
3. Homepage, "Ontwerp dat past": het blok `image_comparison_fRB8LR` vervangen door één beeld. De vierkante uitsnede ligt klaar als `data/tmp/d/uitsneden/ontwerp-dat-past-img2144-1x1.jpg` (1600 × 1600, 279 kB); kan het blok zelf vierkant uitsnijden, dan volstaat `shopify://shop_images/IMG_2144.jpg` met het brandpunt op de haard. De uitsnede laat de fotolijstjes rechts buiten beeld.
4. De kaarten op de adviespagina en "Ik ben Sylvana" blijven zoals ze zijn.

Uploaden naar Bestanden doe ik niet (`stagedUploadsCreate` is eerder door de hook geweigerd); dat is aan de hoofdsessie of de eigenaar.

## 6 · Aanleveren door de eigenaar

1. Een 3D-render van een eigen ontwerp, liggend 3:2, minstens 1600 × 1067 px, voor de kaart "3D-interieurontwerp compleet". Het sterkst is een render van de woning van de plattegrond, of een render met de foto van hetzelfde vertrek erbij.
2. Een foto van de showroom in Purmerend, liggend 3:2, minstens 1600 × 1067 px, met meubels en stalen in beeld en zonder herkenbare bezoekers.
3. Een voorfoto en een nafoto van dezelfde kamer vanaf hetzelfde standpunt, elk minstens 1200 × 1200 px bruikbaar in een vierkant, voor de schuif bij "Ontwerp dat past". Een render en de foto van het resultaat vanuit dezelfde hoek kan ook.
4. Een tweede render of een foto van een werkmoment (stalen op tafel, inmeten), liggend 3:2, voor `/pages/werkwijze`. Dit is een wens, geen gat.

## 7 · Vragen aan de eigenaar (gebundeld, via de hoofdsessie)

1. Zijn de drie interieurfoto's (`Keizersgracht_213A-26`, `-29` en `IMG_2144`) eigen projecten van InHuys of Kluster, en mogen ze op de site (toestemming van de bewoners, rechten van de fotograaf)?
2. Op `IMG_2144.jpg` staan rechts twee fotolijstjes van de bewoners. In de vierkante uitsnede vallen ze weg; in de reserve als hero (16:9) zijn ze klein zichtbaar. Mag dat?
3. Akkoord met "Ontwerp dat past" als één beeld tot er een eigen voor- en nafoto is, en met "Showroom in Purmerend" zonder beeld tot de showroomfoto er is?

## 8 · Bestanden van deze ronde

- `analyse/schermafdrukken/2026-12-21/d-adviesbeeld-voorstel.png` (contactblad; bron `data/tmp/d/contactblad.html`)
- `analyse/schermafdrukken/2026-12-21/d-plek-{advies,home,werkwijze}-{1280,390}.png` (drie ladingen van de voorvertoning, elke pagina één keer geladen en op twee breedtes afgedrukt)
- `data/tmp/d/bestanden.json` (43 bestanden), `data/tmp/d/plekken.json` (metingen), `data/tmp/d/uitsneden/` (twee uitsneden, alleen bijgesneden en verkleind, kwaliteit 85), hulpscripts `data/tmp/d/*.py`
