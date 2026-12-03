# Spoor A · Structuur, collecties en links · werklijst

Stand 3 december 2026. Alleen gelezen: Shopify (collecties, menu's, pagina's, artikelen, producttellingen), `data/orderchamp/media-2026-12-01.json` (volgt de winkel: 176 actief, 331 totaal, gecontroleerd met `productsCount`), `data/ids.json`, `tools/collections.py`, `tools/theme_build.py`, `data/theme-origineel`, `content/`. Tussenbestanden in `data/tmp/site-compleet/` (`A-producten.json`, `A-linkmatrix.py`, `A-linkmatrix.json`, `A-decoratie-leden.txt`). Daarna uitgevoerd op 3 december (zie "Uitkomst uitvoering" onderaan).

## Wat de uitlezing laat zien (samengevat)

- Shopify heeft **25** collecties (15 oud + 10 nieuw), niet 24.
- De tien nieuwe zijn ongepubliceerd (`resourcePublicationsCount` 0). Negen bestaan op voorwaarden, Maatwerk heeft geen bron en 0 producten. Alle 15 oude zijn gepubliceerd op 5 kanalen, zonder SEO en beeld.
- 175 van 176 actieve producten zitten in minstens één van de tien nieuwe collecties. Het ene product daarbuiten is Flitsadvies (dienst, type Accessoires).
- Geen enkel actief product zit in meer dan twee nieuwe collecties. Twee zitten in twee: `draaistoel-pebble` en `draaistoel-storm` (Stoelen en Fauteuils).
- `draaistoel-atlas` staat alleen in Stoelen, de andere twee draaistoelen ook in Fauteuils: de selectie is met de hand gemaakt en daardoor ongelijk.
- Decoratie (49 actief) bevat 7 lampen en 4 kunstplanten; Windlichten (7) staat ernaast. Samen vormen ze alle 56 actieve producten van type Decoratie.
- De blogregel in de teksten is fout: `content/paginas/inspiratie.md` linkt vier artikelen naar `/blogs/inspiratie/...`; de artikelen staan in blog `trends`. Vier dode links zodra de pagina is geplaatst.
- Het retourbeleid, de verzendvoorwaarden en de algemene voorwaarden staan niet in Shopify (alleen `PRIVACY_POLICY` en `CONTACT_INFORMATION`). `/policies/refund-policy` is gelinkt vanaf vier plekken en geeft nu 404.

## 1. Collectie-indeling

### 1a. Alle 25 collecties in Shopify

Aantal = actieve producten. Soort: "regel" is een voorwaardenbron; bij Vazen, Windlichten en Decoratie bestaat die bron uit een vaste selectie van producten.

| Handle | Titel | Actief | Gepubliceerd | Soort | Beeld | SEO |
|---|---|---|---|---|---|---|
| banken | Banken | 23 | nee | regel: type Banken | ja | ja |
| stoelen | Stoelen | 37 | nee | regel: type Stoelen | ja | ja |
| fauteuils | Fauteuils en loungestoelen | 5 | nee | regel: type Fauteuils + selectie (Pebble, Storm) | ja | ja |
| barkrukken | Barkrukken | 5 | nee | regel: type Barstoel of Keukenbarstoel | ja | ja |
| tafels | Tafels | 17 | nee | regel: type Tafels | ja | ja |
| vazen | Vazen | 20 | nee | selectie | ja | ja |
| windlichten-en-kaarsenhouders | Windlichten en kaarsenhouders | 7 | nee | selectie | ja | ja |
| decoratie | Decoratie | 49 | nee | selectie | ja | ja |
| maatwerk | Maatwerk | 0 | nee | geen bron | nee | ja |
| kinderkamer | Kinderkamer | 14 | nee | regel: merk Jupiduu | ja | ja |
| frontpage | Homepage | 0 | ja | thema-hulp | nee | nee |
| bestsellers | Bestsellers | 34 | ja | regel (prijs) | nee | nee |
| adviezen | Adviezen | 1 | ja | thema-hulp | nee | nee |
| whale | Whale | 2 | ja | model | nee | nee |
| cloud | Cloud | 7 | ja | model | nee | nee |
| eier | Egg | 1 | ja | model | nee | nee |
| boog | Bow | 1 | ja | model | nee | nee |
| rainbow | Rainbow | 1 | ja | model | nee | nee |
| luna | Luna | 3 | ja | model | nee | nee |
| amsterdam | Amsterdam | 8 | ja | model | nee | nee |
| kathmandu | Kathmandu | 0 | ja | model | nee | nee |
| panda | Panda | 1 | ja | model | nee | nee |
| rocking | rocking | 2 | ja | model | nee | nee |
| edo | EDO | 1 | ja | model | nee | nee |
| breeze | Breeze | 3 | ja | model | nee | nee |

Sortering staat overal op `MANUAL` (nieuwe tien) of `MOST_RELEVANT`/`BEST_SELLING` (oude). Handmatig sorteren op een regelcollectie heeft geen betekenis.

### 1b. Voorstel eindindeling: twaalf collecties, elf zichtbaar

Telling met het voorgestelde type (punt 2). Regel is `TYPE EQUALS <type>`, voor alle twaalf dezelfde vorm, zodat de zondagse ronde een product plaatst door het type te zetten.

| Handle | Titel | Actief nu (met nieuw type) | Regel | Sortering |
|---|---|---|---|---|
| banken | Banken | 23 | type Banken | nieuwste eerst |
| stoelen | Stoelen | 34 | type Stoelen | nieuwste eerst |
| fauteuils | Fauteuils en loungestoelen | 6 | type Fauteuils (selectie vervalt) | nieuwste eerst |
| barkrukken | Barkrukken | 5 | type Barkrukken | nieuwste eerst |
| tafels | Tafels | 17 | type Tafels | nieuwste eerst |
| vazen | Vazen | 20 | type Vazen | nieuwste eerst |
| windlichten-en-kaarsenhouders | Windlichten en kaarsenhouders | 7 | type Windlichten | nieuwste eerst |
| verlichting (nieuw) | Verlichting | 7 | type Verlichting | nieuwste eerst |
| kunstplanten (nieuw) | Kunstplanten | 4 | type Kunstplanten | nieuwste eerst |
| decoratie | Decoratie | 38 | type Decoratie | nieuwste eerst |
| kinderkamer | Kinderkamer | 14 | type Kinderkamer | nieuwste eerst |
| maatwerk | Maatwerk | 0 | geen; handmatig | handmatig |

Som 23 + 34 + 6 + 5 + 17 + 20 + 7 + 7 + 4 + 38 + 14 = 175. Elk product zit in precies één hoofdcollectie.

- **Verlichting** (7): `tafellamp-sahara-loom`, `tafellamp-tierra-gloed`, `lamp-lume-ridge`, `lampvoet-keramiek-wit-zand`, `lampvoet-luz`, `hanglamp-raffia-resort`, `hanglamp-bamboe-natural`. Genoeg voor een eigen pagina; het assortiment groeit (Orderchamp levert lampen mee).
- **Kunstplanten** (4): `kunstplant-reizigerspalm`, `kunstplant-bananenboom`, `kunstplant-olijfboom`, `kunstplant-uiengras-pampas`. Dun, maar het zijn grote stukken met voorraad (41 tot 174 per stuk) en een eigen zoekterm. Voorstel: aanmaken, in het submenu, niet op de homepage.
- **Maatwerk**: blijft ongepubliceerd tot er projectfoto's zijn en minstens één product; niet in het menu (besluit eigenaar 30 november).
- **Beelden** van Verlichting en Kunstplanten komen van spoor D (eerst uit productbeelden). Teksten en SEO schrijft de schrijver in dezelfde opbouw als `tools/collections.py` (drie alinea's, SEO-titel en omschrijving).
- **Sortering**: nieuwste eerst tot er bestellingen zijn (0 nu); daarna `BEST_SELLING`. Negen actieve producten hebben geen voorraad (7 stoelen, `artboard`, Flitsadvies); die laten we niet naar achteren sorteren (Shopify kent dat niet), spoor B vangt dit met het filter "Op voorraad".

### 1c. Subcollecties

Cijfers (actief): bankdelen 11 van 23 banken (Amsterdam 4, New York 3, Londen 4); eettafels 7 (6 + ronde eettafel); bistrotafels 6; salon- en bijzettafels 3; eetkamerstoelen 34 (gelijk aan Stoelen na het verplaatsen van de draaistoelen); draaistoelen 3.

Voorstel: **geen subcollecties nu**. Alleen bankdelen haalt een bruikbare omvang, en daarvoor is een eigen tag nodig die Orderchamp niet kent. Dit is de taak van het filter "Soort" (spoor B). Heroverwegen bij 15 of meer actieve producten in één soort.

## 2. Producttypen

### 2a. Waarden bij actieve producten (176)

| Type | Actief | Concept |
|---|---|---|
| Decoratie | 56 | 32 |
| Stoelen | 37 | 63 |
| Banken | 23 | 24 |
| Vazen | 18 | 2 |
| Tafels | 17 | 3 |
| Kinderkamer | 14 | 0 |
| Fauteuils | 3 | 4 |
| Barstoel | 3 | 4 |
| Keukenbarstoel | 2 | 0 |
| Vaas | 1 | 0 |
| Vaas, pot | 1 | 0 |
| Accessoires | 1 (Flitsadvies) | 9 |
| (leeg) | 0 | 14 |

### 2b. Voorstel: twaalf waarden, één per collectie

Banken, Stoelen, Fauteuils, Barkrukken, Tafels, Vazen, Windlichten, Verlichting, Kunstplanten, Decoratie, Kinderkamer, Advies.

| Wijziging | Handles (actief) |
|---|---|
| Vaas en Vaas, pot naar Vazen | `vaas-mars`, `vaas-trotol-wit` |
| Barstoel en Keukenbarstoel naar Barkrukken | `cloud-kitchen-barstoel-creme`, `cloud-barstoel-creme`, `barkruk-japandi-tan-set-van-2`, `keukenbarkruk-japandi-set-van-2`, `keukenbarkruk-japandi-umber-set-van-2` |
| Stoelen naar Fauteuils (draaistoelen) | `draaistoel-atlas`, `draaistoel-pebble`, `draaistoel-storm` |
| Decoratie naar Verlichting | de zeven lampen uit 1b |
| Decoratie naar Kunstplanten | de vier planten uit 1b |
| Decoratie naar Windlichten | `lantaarn-raffles`, `lantaarn-peninsula`, `kaarsenhouder-pebble`, `kaarsenhouder-tame`, `kaarsenhouder-cairn`, `kandelaar-lumiere`, `kaarsenhouder-kawdera` |
| Accessoires naar Advies | `flitsadvies` |

Concepten volgen in de zondagse ronde: de negen concepten met type Accessoires gaan naar Decoratie (`bowl-babi-m`, `j72-shell-toren-parel-s`, `messing-dodo-s`, `boekhouder`, `boekensteun-mangohout`), Windlichten (`loterijen-lantaarn-m`, `marmer-waxinelichthouder`, `waxinelichthouder-marmer`) of Banken (`londen-6-zitter-ottoman-umber`). De 14 concepten zonder type (nieuwe Orderchamp-imports) krijgen hun type bij het plaatsen van de productpagina. De barkrukconcepten (`wolkenbar-stoel-karamel`, `wolkenkeukenbar-stoel-karamel`, `barkruk-cloud`, `barkruk-japandi`, `japandi-keukenbarstoel`) krijgen type Barkrukken.

Het type wijzigt op **26 actieve producten**, waarvan er 2 al onder `live_tekst` staan; de andere 24 moeten per batch tijdelijk op die lijst (regel 2a, alleen het veld `productType`; handle, status, varianten en beelden blijven ongemoeid). Momentopname vóór en na.

### 2c. Type, tag of metaveld

- **Tags zijn de zwakste basis.** De tags komen van Orderchamp en zijn rommelig: "boucl", "bouclé" en "boucle" naast elkaar, en `lampvoet-luz` heeft geen enkele lamptag ("lamp", "tafellamp"). Een collectie op tag mist dan producten.
- **Producttype is stevig genoeg.** Orderchamp laat het type leeg bij een nieuwe import (14 concepten), maar zet het niet terug: alle 176 actieve producten hebben na de synchronisaties van 23 en 30 november nog hun type. Wat Orderchamp wel terugzet zijn optie- en optiewaardenamen (22 van 77 producten op 23 november).
- **Een eigen metaveld (`inhuys.productgroep`)** is het stevigst, want Orderchamp raakt de namespace `inhuys` niet. Het kost een definitie met de voorwaarden-eigenschap en 331 schrijfacties, en het levert nu niets op dat het type niet al levert.
- **Voorstel:** regels op producttype, plus een dekkingscontrole in `/orderchamp-ronde`: elk actief product heeft een type uit de lijst van twaalf en valt in precies één hoofdcollectie. Zet Orderchamp ooit een type terug, dan schakelen we over op het metaveld (de controle meldt dat de eerste ronde dat gebeurt).

## 3. Dekking: elk actief product in minstens één eindcollectie

| Meting | Nu (tien nieuwe collecties) | Na voorstel |
|---|---|---|
| Actief, in geen enkele collectie | 1 (`flitsadvies`) | 0 producten; Flitsadvies is een dienst en hoort bij `/pages/interieuradvies` |
| In meer dan twee collecties | 0 | 0 |
| In twee collecties | 2 (`draaistoel-pebble`, `draaistoel-storm`) | 0 |

Alle drie de draaistoelen vallen straks op type Fauteuils, en alleen daar. De dekking van de oude collecties is hier niet meegeteld: die verdwijnen uit het zicht (punt 4).

## 4. De 15 oude collecties

Actieve producten via `productsCount` per collectie. "Gelinkt" betreft de winkel: het live thema (`data/theme-origineel`), het live menu en de productteksten in `content/`. Productpagina's in het live thema tonen als kruimelpad de eerste collectie van het product, dus de modelcollecties worden daarop wel gelinkt (het nieuwe thema doet dat niet meer).

| Collectie | Actief | Gelinkt vanaf | Voorstel |
|---|---|---|---|
| frontpage | 0 | pagina-sjabloon Inspiratie (3 tegels) | depubliceren, redirect naar /collections |
| bestsellers | 34 | live hoofdmenu | depubliceren, redirect naar /collections (0 bestellingen, dus geen echte lijst) |
| adviezen | 1 | geen | depubliceren, redirect naar /pages/interieuradvies |
| cloud | 7 | kruimelpad | behouden als lijnpagina: titel, tekst, SEO, beeld |
| amsterdam | 8 | kruimelpad | behouden als lijnpagina: titel, tekst, SEO, beeld |
| luna | 3 | kruimelpad | depubliceren, redirect naar /collections/stoelen |
| breeze | 3 | kruimelpad | depubliceren, redirect naar /collections/stoelen |
| whale | 2 | kruimelpad | depubliceren, redirect naar /collections/stoelen |
| rocking | 2 | kruimelpad | depubliceren, redirect naar /collections/stoelen |
| eier | 1 | kruimelpad | depubliceren, redirect naar /collections/stoelen |
| boog | 1 | kruimelpad | depubliceren, redirect naar /collections/stoelen |
| rainbow | 1 | kruimelpad | depubliceren, redirect naar /collections/stoelen |
| panda | 1 | kruimelpad | depubliceren, redirect naar /collections/stoelen |
| edo | 1 | kruimelpad | depubliceren, redirect naar /collections/fauteuils |
| kathmandu | 0 | kruimelpad | depubliceren, redirect naar /collections/banken |

- Reden voor Cloud en Amsterdam: zeven en acht producten over meerdere categorieën (Cloud: stoelen en barkrukken; Amsterdam: bank met losse delen), en "Amsterdam bank" en "Cloud stoel" zijn zoektermen. De andere twaalf hebben drie producten of minder en voegen niets toe aan de categoriepagina.
- Een lijnpagina is pas af als hij van twee plekken bereikbaar is: een link "Meer uit de lijn Cloud" op de productpagina (spoor C, via `inhuys-uitvoeringen`) en een link in de tekst van Stoelen respectievelijk Banken (schrijver). Titel, tekst en SEO in je-vorm; de huidige teksten gebruiken "u" en Engelse resten ("Cloud-Inspired Dining Chair").
- Depubliceren en redirects vallen onder regel 2 en gaan pas bij go-live. Nu: regels voorbereiden in `analyse/redirects.csv`. Let op: `tools/redirects_check.py` kent alleen productgrepen als bron (kolom `oude_handle`); voor collectiebronnen moet de hoofdsessie een bronvorm `collections/<handle>` toevoegen aan de controle. Verwijderen blijft verboden.
- Pagina `collecties` (gepubliceerd, template `page.collecties`): hierover punt 7.

## 5. Menu's van de werkversie

Doelen die niet bestaan of ongepubliceerd zijn, staan in de laatste kolom. Het live `main-menu` (Assortiment, Bestsellers, Inspiratie, Interieuradvies) en `footer` (alleen Zoekopdracht) blijven ongemoeid.

**hoofdmenu-fase-2, nu (5 items)**

| Item | Doel | Bestaat | Gepubliceerd |
|---|---|---|---|
| Interieuradvies | /pages/interieuradvies | ja | ja |
| Projecten | /pages/projecten | ja | nee |
| Collectie | /collections/all | ja | ja |
| ... Banken, Stoelen, Fauteuils en loungestoelen, Barkrukken, Tafels, Vazen, Windlichten en kaarsenhouders, Decoratie, Kinderkamer | negen collecties | ja | nee (alle negen) |
| ... Alle producten | /collections/all | ja | ja |
| Inspiratie | /pages/inspiratie | ja | ja |
| Over InHuys | /pages/over-inhuys | ja | nee |

**footer-inhuys, nu (6 items)**: Interieuradvies (ja, gepubliceerd), Werkwijze (nee), Showroom Purmerend (nee), Projecten (nee), Over InHuys (nee), Contact (ja, gepubliceerd; body leeg).

**footer-service, nu (5 items)**: Veelgestelde vragen (nee), Kinderkamer (nee), Privacybeleid (ja, beleid bestaat), Contactgegevens (ja), Herroepen (nee).

**Voorstel eindvorm**

- **Hoofdmenu, 5 items:** Collectie (submenu) · Interieuradvies · Projecten · Inspiratie · Over InHuys (submenu: Werkwijze, Showroom Purmerend, Contact).
- **Submenu Collectie** in drie groepen om een lange lijst te vermijden: *Meubels* (Banken, Stoelen, Fauteuils en loungestoelen, Barkrukken, Tafels), *Wonen* (Vazen, Windlichten en kaarsenhouders, Verlichting, Kunstplanten, Decoratie), Kinderkamer, daarna Alle producten. Menu's kennen drie niveaus; dit past. Kinderkamer volgt `plannen/fase-4.md` (stap 4).
- **Showroom en Contact:** niet los in het hoofdmenu (maximaal zes items; zes zou het eerste scherm op de telefoon vullen). Showroom staat al in de topbalk, in de voet en op de homepage; Contact staat onder Over InHuys en in de voet.
- **footer-inhuys (7):** Interieuradvies, Werkwijze, Showroom Purmerend, Projecten, Inspiratie, Over InHuys, Contact. Nieuw: Inspiratie.
- **footer-service (6):** Veelgestelde vragen, Verzending, Retourneren en herroepen, Herroepen (formulier), Algemene voorwaarden, Privacybeleid. Kinderkamer verhuist naar het submenu Collectie. Verzending, Retourneren en Algemene voorwaarden worden pas toegevoegd zodra het beleid in Shopify staat (spoor E, eigenaar levert de 10 open velden).
- Maatwerk komt in geen menu tot het is gevuld (besluit eigenaar).

Menu's wijzigen is `menuUpdate` op de drie werkmenu's; geen openingen nodig, het live thema leest ze niet.

## 6. Linkmatrix

Gemeten met `data/tmp/site-compleet/A-linkmatrix.py` op: de drie werkmenu's, `tools/theme_build.py` (homepage, topbalk, productpagina-blokken, cookiebanner), `content/paginas`, `content/inspiratie`, `content/beleid` en `content/producten`. Detail per doel in `A-linkmatrix.json`. Een "plek" is een soort bron: menu, voet, homepage, productpagina, een andere pagina of een artikel.

| Doel | Plekken | Bronnen |
|---|---|---|
| /pages/interieuradvies | 10 | menu, voet, homepage, productpagina, 6 andere |
| /pages/showroom | 7 | voet, topbalk, homepage, productpagina, 3 artikelen |
| /pages/werkwijze | 4 | voet, homepage, collecties, 2 artikelen |
| /pages/over-inhuys | 3 | menu, voet, homepage |
| /pages/herroepen | 3 | voet, 2 beleidstukken |
| /pages/projecten | 2 | menu, voet |
| /pages/veelgestelde-vragen | 2 | voet, productpagina |
| /pages/contact | 2 | voet, artikel |
| **/pages/inspiratie** | **1** | menu |
| **/pages/collecties** | **0** | niets |
| /collections/banken | 5 | menu, homepage, collecties, 2 artikelen |
| overige acht collecties | 3 of 4 | menu, homepage, collecties-pagina (kinderkamer ook de voet) |
| **/collections/maatwerk** | **0** | niets (hoort zo, ongepubliceerd) |
| **elk van de 4 artikelen** | **1** | alleen de pagina Inspiratie, en met een foute blogpad |

Productteksten linken één keer (naar `interieuradvies`, in 1 van 247 bestanden); dat is bewust zo: een link in een live productbeschrijving is een wijziging onder regel 2a.

**Ontbrekend en voorstel**

| Doel | Voorstel (plek) | Wie |
|---|---|---|
| /pages/inspiratie | voet `footer-inhuys`; homepage-knop "Alle artikelen" blijft naar de blog | uitvoerder (menu) |
| /pages/collecties | zie punt 7: één hub, daarna menu "Collectie" naar die hub | spoor C en E |
| 4 artikelen | Elk artikel krijgt een tweede plek in de inleiding van de passende collectie: boucle onderhouden in Banken; eetkamerstoelen bij ronde tafel in Stoelen; travertijn in Vazen; interieur na verbouwing in de tekst van `interieuradvies`. De blogindex en het homepageblok (laatste drie) komen daar bovenop. | schrijver, uitvoerder |
| artikelpad | De artikelen staan in blog `trends`. Voorstel: de vier links in `content/paginas/inspiratie.md` en de pagina-inleiding aanpassen naar `/blogs/trends/...` en de bloktitel (niet de handle) wijzigen naar "Inspiratie". Hernoemen van de handle verandert het adres van het live artikel Woontrends 2025 en is een go-live-stap. | schrijver, hoofdsessie |
| /pages/projecten | link vanuit Over InHuys en Interieuradvies (spoor E) | schrijver |
| /pages/contact | link vanuit Showroom en Over InHuys; body nu leeg (spoor E) | schrijver |
| /policies/refund-policy, shipping-policy, terms-of-service | bestaan niet in Shopify; vier plekken linken er al naar (FAQ, Herroepen, Algemene voorwaarden, retourtekst in `theme_build.py`) | hoofdsessie, eigenaar |
| verlichting, kunstplanten | menu, collecties-pagina, `/collections`, homepage-tegels (nu negen) | uitvoerder, spoor C |

**Kruimelpad.** In de werkversie aanwezig op: productpagina, collectiepagina (`layout inside`), `page.collecties`, `page.interieuradvies`, merk-collectie. Ontbreekt of staat uit op: artikel (`blog_show_breadcrumb: false`), blogindex, `/collections`, pagina Inspiratie (sectie uitgezet), de gewone pagina's (Werkwijze, Showroom, Over InHuys, Projecten, Veelgestelde vragen, Herroepen, Contact) en zoeken. De bronmap `data/theme-origineel` heeft maar 13 sjablonen; het standaardsjabloon `page` en `search` zijn daarin niet aanwezig, dus de test in de voorvertoning (spoor H) beslist. Het broodkruimelsnippet kent een vaste lijst van negen handles; Verlichting en Kunstplanten moeten erbij. Voorstel: het snippet kiest de collectie via het producttype (tabel in `afspraken.md`) in plaats van "de eerste collectie van het product".

## 7. De pagina /collections

- **Nu in het live thema:** kop "All collection", Engelse demotekst ("Here is your chance to upgrade your wardrobe"), toont alle gepubliceerde collecties, dus de 15 oude, met productaantallen.
- **Nu in de werkversie:** kop "Collectie" en een Nederlandse inleiding, negen geselecteerde tegels. Alle negen zijn ongepubliceerd, dus Shopify toont de pagina nu leeg in de voorvertoning; hij vult zich zodra de collecties stil zijn gepubliceerd.
- **Moet tonen:** de elf zichtbare eindcollecties in de volgorde van het submenu (Meubels, Wonen, Kinderkamer), zonder aantallen, met de SEO-inleiding uit `content/paginas/collecties.md` en een link naar Interieuradvies; Cloud en Amsterdam niet als tegel (alleen via de categorie of het kruimelpad).
- **Twee hubs is een fout:** er is een pagina `collecties` (gepubliceerd; body nog "lijst met collecties", sjabloon `page.collecties` met tien tegels) naast `/collections`. Voorstel: `/collections` wordt de hub (Shopify houdt hem altijd actueel), het menu-item "Collectie" gaat naar `/collections`, de SEO-tekst verhuist naar de inleiding van het sjabloon, en de pagina `collecties` krijgt bij go-live een regel in `analyse/redirects.csv` naar `/collections`. Tot die tijd staat hij live zonder inbound links.

## 8. Toetsen, uitvoerder en besluiten

| Punt | Toets | Uitvoerder |
|---|---|---|
| 1 Indeling | 175 van 175 productactieve producten (alles behalve Flitsadvies) in precies één hoofdcollectie; 12 collecties aanwezig met regel `TYPE EQUALS`; 11 met beeld, SEO en tekst; 0 handmatige selecties behalve Maatwerk | uitvoerder (`collectionUpdate`, `collectionCreate` als concept); schrijver (tekst en SEO Verlichting en Kunstplanten); spoor D (beeld) |
| 2 Producttypen | 12 waarden over alle 331 producten; 0 actieve producten met een ander type; dekkingscontrole draait in `/orderchamp-ronde` | uitvoerder (type op 26 live en 28 concepten); hoofdsessie (zet gids per batch onder `live_tekst`, regel 2a) |
| 3 Dekking | `productsCount(status:active AND collection_id)` per collectie telt op tot 175 zonder dubbels | uitvoerder (meting), hoofdsessie (oordeel) |
| 4 Oude collecties | Cloud en Amsterdam hebben titel, tekst in je-vorm, SEO, beeld en 2 plekken; 13 regels in `analyse/redirects.csv` voor de rest; `redirects_check.py` slaagt | schrijver (twee teksten); hoofdsessie (CSV, controle, en bij go-live depubliceren) |
| 5 Menu's | Elk doel in de drie werkmenu's bestaat en is gepubliceerd (0 doden van 22 doelen na stille publicatie); hoofdmenu 5 items | uitvoerder (`menuUpdate`) |
| 6 Linkmatrix | Elke pagina, collectie en elk artikel bereikbaar vanaf minstens 2 plekken; 0 dode interne links (`tools/site_test.py`); het script `A-linkmatrix.py` verhuist naar `tools/linkmatrix.py` | schrijver (links in tekst); uitvoerder; spoor H (meting) |
| 6 Kruimelpad | Op alle sjablonen behalve home, winkelwagen en 404; Verlichting en Kunstplanten in de lijst | spoor C |
| 7 /collections | 11 tegels, 0 Engelse tekst, 1 h1, canonical naar zichzelf; pagina `collecties` zonder link | spoor C (sjabloon), schrijver (inleiding) |

**Vragen aan de eigenaar (vijf)**

1. Mogen Verlichting (7 producten) en Kunstplanten (4) eigen collecties en producttypen worden, zodat Decoratie krimpt van 49 naar 38? Voorstel: ja.
2. Mogen bij go-live de 13 oude collecties (alles behalve Cloud en Amsterdam) en de pagina Collecties uit het zicht met een redirect naar de categorie? Voorstel: ja; verwijderen doen we niet.
3. Mag het producttype op 26 live producten gelijkgetrokken worden (alleen het type, geen prijs, handle of tekst; regel 2a)? Voorstel: ja, in vier batches met momentopname.
4. Hoofdmenu van vijf items met Showroom en Contact onder Over InHuys, en Kinderkamer in het submenu Collectie? Voorstel: ja.
5. Sortering "nieuwste eerst" tot er bestellingen zijn, daarna "best verkocht"? Voorstel: ja.

## 9. Voorstel voor `afspraken.md`

**Collecties (handles)**
- Bestaand, zichtbaar: `banken`, `stoelen`, `fauteuils`, `barkrukken`, `tafels`, `vazen`, `windlichten-en-kaarsenhouders`, `decoratie`, `kinderkamer`.
- Nieuw: `verlichting`, `kunstplanten`. Ongepubliceerd tot gevuld: `maatwerk`.
- Behouden lijnpagina's na punt 4 (mits goedgekeurd): `cloud`, `amsterdam`.
- Hub: `/collections`; de pagina `collecties` verdwijnt bij go-live.

**Producttypen (één per collectie; de collectieregel is `TYPE EQUALS <type>`)**

| Type | Collectie |
|---|---|
| Banken | banken |
| Stoelen | stoelen |
| Fauteuils | fauteuils (ook draaistoelen) |
| Barkrukken | barkrukken |
| Tafels | tafels |
| Vazen | vazen |
| Windlichten | windlichten-en-kaarsenhouders |
| Verlichting | verlichting |
| Kunstplanten | kunstplanten |
| Decoratie | decoratie |
| Kinderkamer | kinderkamer |
| Advies | geen (Flitsadvies) |

**Tags en metavelden:** geen nieuwe tags. Gereserveerd, nog niet gebruikt: metaveld `inhuys.productgroep` (zelfde twaalf waarden), alleen in te zetten als Orderchamp een type terugzet.

**Menu's:** `hoofdmenu-fase-2`, `footer-inhuys`, `footer-service`; vorm uit punt 5.

**Blog:** adres `/blogs/trends` (titel "Inspiratie"); artikelpad dus `/blogs/trends/<handle>`.


## 10. Uitkomst uitvoering (3 december 2026)

Gereedschap en lijsten in `data/tmp/site-compleet/`: `A-types.py` (bouwt en controleert), `A-types.json`, `A-collecties-voor-na.py` en `.json`, `A-selecties-voor.json`, `A-menus.json`.

1. **Typelijst** (`A-types.json`): het type wijzigt op **61** producten: **29 actief** (28 plus Flitsadvies; de werklijst telde 26, de tabel in punt 2b noemt er 28 en Flitsadvies erbij) en **32 concept**. Van de 29 staan er 2 onder `live_tekst`. Controle (`python3 -I data/tmp/site-compleet/A-types.py`): na de wijziging heeft elk van de 176 actieve producten precies één van de twaalf typen (Banken 23, Stoelen 34, Fauteuils 6, Barkrukken 5, Tafels 17, Vazen 20, Windlichten 7, Verlichting 7, Kunstplanten 4, Decoratie 38, Kinderkamer 14, Advies 1) en blijft er geen type buiten de twaalf over. Flitsadvies krijgt **Advies**: het is een dienst en hoort in geen productcollectie; Decoratie zou de dekking van Decoratie vervuilen. Daarnaast 14 concepten zonder type (`uitgesteld_leeg_type`): die krijgen hun type bij de zondagse ronde.
2. **Concepten**: 12 van de 32 gewijzigd (alleen `productType`, 0 userErrors): kaarsenhouder-atlas-keramiek, lantaarn-raffles-s, kandelaar-garis, kaarsenhouder-soleil-set-van-2 en waxinelichthouder-marmer naar Windlichten; lampenkap-ulu naar Verlichting; barkruk-cloud en barkruk-japandi naar Barkrukken; draaistoel-storm-bruin, draaistoel-storm-coco en draaistoel-pebble-beige naar Fauteuils; boekensteun-mangohout naar Decoratie. De overige 20 concepten staan niet onder `producten` in `data/ids.json` (Orderchamp-imports); de hook weigert ze (`.p.id gid://shopify/Product/10447092121939 staat niet in data/ids.json als concept`), dus overgeslagen. Ze staan met hun nieuwe type in `A-types.json`.
3. **Nieuwe collecties** aangemaakt, ongepubliceerd (0 kanalen), slim op `TYPE EQUALS`, sortering nieuwste eerst: Verlichting `gid://shopify/Collection/710740443475` (bron `gid://shopify/CollectionConditionsSource/57215451475`) en Kunstplanten `gid://shopify/Collection/710740476243` (bron `gid://shopify/CollectionConditionsSource/57215484243`). Tekst, SEO-titel en -omschrijving staan in `tools/collections.py` (er is geen `content/collecties/`; de tien bestaande teksten staan daar).
4. **Tien bestaande collecties** omgezet naar regel `TYPE EQUALS <type>`, sortering `CREATED_DESC`, handmatige selecties verwijderd: banken, stoelen, fauteuils, barkrukken (nu `Barkrukken`), tafels, vazen (nu `Vazen`), windlichten-en-kaarsenhouders (`Windlichten`), decoratie, kinderkamer (was merk Jupiduu, nu `Kinderkamer`). Maatwerk blijft handmatig, leeg en MANUAL (geen bron). Vóór/ná per collectie in `A-collecties-voor-na.json`: 0 actieve producten vallen uit de collecties zonder elders te landen; Stoelen verliest 3 (de draaistoelen, naar Fauteuils) en Decoratie 11 (7 lampen naar Verlichting, 4 planten naar Kunstplanten). Dekking na de typewijziging: 175 van 175 in precies één hoofdcollectie, Flitsadvies erbuiten. **Let op:** zolang de 29 actieve producten hun oude type houden, zijn de collecties (ongepubliceerd) tijdelijk onvolledig (alle producten, ook concepten, geteld: Barkrukken 7 in plaats van 10, Vazen 18 in plaats van 22, Windlichten 3 van 14, Verlichting 1 van 8 en Kunstplanten 0 van 4). De typewijziging op de actieve producten doet de hoofdsessie.
5. **Menu's**: `hoofdmenu-fase-2` en `footer-service` uitgevoerd (0 userErrors); `footer-inhuys` geweigerd door de hook (zes MenuItem-gids niet geregistreerd), eindvorm in `A-menus.json`. Hoofdmenu: Collectie [/collections] met Meubels, Wonen, Kinderkamer en Alle producten; Interieuradvies; Projecten; Inspiratie; Over InHuys met Werkwijze, Showroom Purmerend en Contact. Zeven nieuwe MenuItem-gids staan in `A-menus.json` en horen onder `menu_items`.
6. **Links**: de vier artikellinks in `content/paginas/inspiratie.md` wijzen naar `/blogs/trends/...` (gecontroleerd). Open linkvoorstellen staan als lijst voor E op het bord.
7. **Redirects**: `tools/redirects_check.py` kent collectie- en paginabronnen (`/collections/<handle>`, `/pages/<handle>`) en controleert dat de dertien oude collecties en de pagina collecties een regel hebben; 14 regels toegevoegd aan `analyse/redirects.csv` (alleen de CSV, niets in Shopify). De check is schoon op de nieuwe controles; de bestaande melding `ontbrekend: flitsadvies (geen geplande handle)` staat er al sinds voor deze ronde.
8. **Dekkingscontrole**: `tools/orderchamp_ronde.py` meldt de lijst `type_buiten_twaalf` (alleen verslag); proefdraai op de uitlezing van 1 december: 8 actieve producten (de 5 bar- en keukenbarstoelen, 2 vazen, Flitsadvies), allemaal op de lijst van de typewijziging. Eén zin in `.claude/skills/orderchamp-ronde/SKILL.md`.
9. **Nieuwe gedeelde namen** (voorstel voor `afspraken.md`): collecties `verlichting` en `kunstplanten` (ongepubliceerd tot go-live); twaalf producttypen Banken, Stoelen, Fauteuils, Barkrukken, Tafels, Vazen, Windlichten, Verlichting, Kunstplanten, Decoratie, Kinderkamer, Advies (collectieregel `TYPE EQUALS <type>`, sortering `CREATED_DESC`); hub `/collections`; menu-groepen `Meubels` en `Wonen` onder `Collectie`; oude collecties via `OUDE_COLLECTIES` in `tools/redirects_check.py`.
