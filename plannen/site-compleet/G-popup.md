# G · Pop-up "Maak het compleet"

Stand 3 december 2026. Bronnen: `tools/combinaties.py`, `data/combinaties.json`, `thema/onderdelen/inhuys-compleet/`. Niets geüpload, geen Shopify-schrijfactie, `tools/theme_build.py`, `data/ids.json` en `tools/guard_shopify.py` ongewijzigd.

## 1. De tabel

**Invoer.** `data/ids.json` (`live_actief`, 176 gids) en `data/orderchamp/media-2026-12-01.json` geven handle en titel; prijs, voorraad, producttype en eerste beeld komen uit de verse winkeluitlezing `data/tmp/site-compleet/G-producten.json` (publieke `products.json` van www.in-huys.nl; `python3 -I tools/combinaties.py --ophalen` ververst die). Het type in het mediabestand is verouderd (Barstoel, Vaas, pot); de winkeluitlezing heeft de twaalf typen van spoor A. Het script waarschuwt als `live_actief` en de winkel verschillen (nu niet).

**Regels, in deze volgorde (score; hoger staat eerst).**
1. Zelfde lijn die samen een geheel vormt (score 100+): een bank met zijn losse delen en ottomaan (de groepen uit `UITV_GROEPEN`, ingelezen uit `tools/theme_build.py`; een heel product van een groep is voor een ander heel product van die groep een "andere uitvoering" en valt af, een deel is wel een aanvulling), een jumpspot met zijn hoes (binnen met binnen, buiten met buiten), glijbaan en surfboard, en de lijnen Japandi (stoel en lage eettafel), Scandi (stoel, eettafel, salontafel), Craft en Dubrovnik, salontafel met bijzettafel van één lijn.
2. Logische aanvulling uit een ander type (gewicht 1 tot 9 per paar, zie `COMP` in het script): bank krijgt salontafel, kussen of plaid, lamp, vaas, windlicht; eetkamerstoel krijgt eettafel of bistrotafel op eethoogte, vloerbeschermer, vaas; barkruk krijgt de bistrotafel van dezelfde hoogte (bar, keuken); tafel krijgt stoelen, vaas, windlicht, schaal; bureau krijgt draaistoel en lamp; vaas krijgt een tweede vaas, schaal, kunstplant, windlicht; kinderkamer krijgt kinderkamer.
3. Passend materiaal of kleurtoon op grond van titel en opties (aluminium en brons, rotan, bamboe, microcement, keramiek; licht, warm, metaal, donker, kleur), met een opslag tot 15 punten; alleen voor decoratie en kleine aanvullingen, nooit voor meubelen.

**Altijd.** Nooit het product zelf, nooit een andere kleur of maat van hetzelfde model (modelfamilie uit de handle: Cloud, Breeze, Luna, Mera, Japandi, enzovoort, plus `UITV_GROEPEN`), nooit een product zonder voorraad, nooit Flitsadvies. Maximaal vier suggesties, minimaal twee. Per soort een maximum (twee vazen, twee kussens, twee eetstoelen, twee losse delen, één tafel van de soort salon of bij). De prijs blijft in verhouding: een kandidaat van meer dan vijf keer de prijs van het product (basis minimaal € 30; meubel naar meubel twaalf keer) valt af, en elke verdubbeling kost 5 punten; een goedkoper bijproduct bij een duur product telt half. Een vaste ruis van hoogstens 3 punten (hash van de twee handles) spreidt gelijkwaardige kandidaten, zodat niet elke vaas dezelfde drie vazen krijgt.

**Flitsadvies.** Staat niet in de tabel en komt nergens als suggestie voor. Vraag aan de eigenaar: wil je het als laatste suggestie bij banken en tafels?

## 2. Dekking

175 van 176 actieve producten staan in de tabel met minstens twee suggesties (163 met vier, 12 met drie); Flitsadvies is bewust uitgesloten. Geen product zonder suggestie. 106 verschillende producten komen als suggestie voor; de drie meest voorkomende (plaid Dune 31 keer, vaas Sen 27, kom Shanghai 27) zijn goedkope aanvullingen. Negen actieve producten zijn nu uitverkocht (Walvisbeeld, Artboard, drie Breeze, Cloud karamel, twee Cloud Safiya, Luna mink); ze hebben zelf suggesties, komen nergens als suggestie voor en kunnen niet in de wagen. Het script meldt bij elke draai producten zonder (genoeg) suggesties en suggesties die niet meer actief of op voorraad zijn (vergelijking met de vorige `data/combinaties.json`), en schrijft bij elke draai de snippet opnieuw. De zondagse ronde draait `python3 -I tools/combinaties.py --ophalen`; de snippet moet daarna opnieuw naar het thema.

## 3. Tien voorbeelden

| Product | Suggesties |
|---|---|
| Bank New York (2,5-zits) | rechter lounge, linkerarm, Scandi salontafel, plaid Dune |
| Londen ottomaan | middendeel, linkerarmdeel, Scandi salontafel, plaid Dune |
| Eetkamerstoel Oak | ronde eettafel Urban Chique, bistrotafel vierkant, vaas Kiko, vaas Sen |
| Lage eettafel Japandi | eetkamerstoel Japandi, Wave-stoelen, vaas Santorini, vaas Rome |
| Bistrotafel rond, barhoogte | barkruk Japandi tan, lantaarn Raffles, lantaarn Peninsula, vaas Rome |
| Salontafel Craft | vaas Sen, vaas Kiko, fauteuil Japandi, schaal Sharu |
| Vaas Jelly (aluminium, brons) | vaas Meduse, vaas Bubble, schaal Babi, kandelaar Lumière |
| Kunstplant olijfboom | vaas Anyar, vaas Sorano, kunstplant reizigerspalm, schaal Sharu |
| Jumpspot buiten | hoes Jumpspot buiten, glijbaan binnen, glijbaan White Dolphin, zwembad |
| Kussen Sunset | kussen Stuco, plaid Dune, kaarsenhouder Tame, vaas Mars |

## 4. Wat ik met het oog heb bijgesteld

Dertig producten over alle typen nagelopen op contactbladen (eerste beeld van product en suggesties, 300 px breed; bladen in `data/tmp/site-compleet/combi/m1.png` tot `m10.png`). Bijgesteld:
- Een bank dook op als "andere uitvoering" van zichzelf (Bank New York, 2,5-zits, werd als een los deel gezien omdat "zits" niet in de handle staat): soort nu ook uit de titel.
- Een vloerbeschermer werd als eetkamerstoel gezien (de handle bevat "stoel"): soort eerst op vloerbeschermer.
- Een hoes voor de Jumpspot binnen kreeg de Jumpspot buiten: binnen en buiten sluiten elkaar uit; een hoes komt alleen nog uit zijn eigen groep, niet meer bij tekenbord of surfboard.
- Een heel Londen-deel kreeg een complete bank als aanvulling: een los deel krijgt geen complete bank.
- Een bank kreeg vier losse delen: delen nu maximaal twee, daarna salontafel en kussen of plaid; salontafel en bijzettafel samen maximaal één.
- Een hanglamp kreeg eetstoelen als eerste suggestie: eetstoelen eruit; nu vaas, windlicht, bistrotafel. Bij een eetkamerstoel is de hanglamp laag gewogen (anders kreeg elke van de 33 stoelen dezelfde lamp).
- Een eettafel van Urban Chique kreeg bureau en bijzettafel van dezelfde lijn als eerste: nu eerst stoelen. Lijnregel voor tafels geldt alleen voor salontafel met bijzettafel.
- "natural" en "naturel" tellen nu als dezelfde kleurtoon.
Niet bijgesteld, wel opgemerkt: bij banken en fauteuils komt vaak dezelfde salontafel en plaid terug (maar twee salontafels in de beige tint en één plaid in het assortiment); het eerste beeld van de plaid en enkele vazen is een detail (uitsnede), geen vrijstaand beeld (spoor D).

## 5. Het signaal van het thema (Minimog 5.7.0, thema-kopie 210233098579, gelezen)

Gelezen met `theme_bash` (alleen lezen) op de thema-kopie; regelnummers uit die bestanden, vóór de uploads van spoor C.
- `sections/cart-drawer.liquid` regel 1: `{% render 'cart-drawer' %}`. `snippets/cart-drawer.liquid`: `<m-cart-drawer id="MinimogCartDrawer">` regel 20; `#MinimogCartDrawerHeader` regel 36 (titel, daarin `<m-cart-items id="MinimogCartDrawerBody" data-section-name="cart-drawer">` regel 44 met het formulier `cart-drawer-form` regel 49 tot 66 en de lege wagen); voet `#MinimogCartDrawerFooter` regel 68 (gift wrapping, subtotaal, knop `checkout`).
- Na "In winkelwagen" (`assets/theme-global.js`, element `m-product-form`, `onSubmitHandler` rond regel 1535 tot 1660): het formulier gaat als POST naar `MinimogSettings.routes.cart_add_url` (regel 1579) met `sections` (de lijst die elk element via het evenement `cart:grouped-sections` aanlevert; `MCartDrawer.getSectionToRender`, `assets/cart.js` regel 17 voegt `cart-drawer` toe) en `sections_url`. Bij `MinimogSettings.use_ajax_atc`: `this.cart.open()` (regel ~1631), dan `MinimogEvents.emit('cart-update', { cart, productVariantId })` (regel ~1641), dan `document.dispatchEvent(new CustomEvent('product-ajax:added', { detail: { product: response } }))` (regel 1648). `response` is het antwoord van `/cart/add.js` en bevat `handle`, `variant_id` en `sections`.
- `MCartDrawer` (`assets/cart.js` regel 1 tot 79): `open()` regel 52 zet klasse `m-cart-drawer--active` en roept na twee animatieframes `MinimogEvents.emit('open-cart-drawer')`; het winkelwagenicoon (`.m-cart-icon-bubble`) opent hem (regel 46).
- `MCartItems` (`assets/cart.js` regel 112 tot 301): luistert op `MinimogEvents` 'cart-update' (`onCartUpdate`, regel ~207) en vervangt `innerHTML` van `#MinimogCartDrawerHeader`, `#MinimogCartDrawerBody` en `#MinimogCartDrawerFooter` (`getSectionsToRender`, regel ~270) met de teruggekomen sectie `cart-drawer`; daarna `document` evenement `cart:updated` (regel 212). Ook aantal wijzigen (`updateQuantity`, `/cart/change`) loopt zo. `cart:refresh` (regel 122, `onCartRefresh`) haalt `?sections[]=cart-drawer` op en opent de lade bij `detail.open`.
- Quick add: geen eigen pad; de snelle toevoeging gebruikt hetzelfde `m-product-form` (er is in `assets/*.js` maar één `cart_add_url`-aanroep voor producten, plus `product-bundles.js` regel 122 voor bundels).
- Gevolg voor het ontwerp: alles wat in de drie vervangen delen staat wordt bij elke wijziging gewist. Daarom staat het blok als snippet in `#MinimogCartDrawerBody` (server tekent het opnieuw met de actuele wagen als `data-in-wagen`) en vult het script het na `product-ajax:added` en `cart:updated`. "Voeg toe" in het blok volgt hetzelfde pad als het thema: `cart/add.js` met de gevraagde secties, dan `MinimogEvents.emit('cart-update')` en `product-ajax:added`; zonder `MinimogEvents` valt het terug op `cart:refresh` met `open: true`. Kennelijk voorbehoud: dat de nieuwste regel `cart.items.first` is (Shopify zet nieuwe regels bovenaan) en de breedte van de lade op tablet zijn alleen in het thema te zien.

## 6. Het onderdeel en de test

Bestanden in `thema/onderdelen/inhuys-compleet/` (zie `LEESMIJ.md`): `inhuys-compleet-data.liquid` (gegenereerd), `inhuys-compleet.liquid`, `inhuys-compleet.js`, `inhuys-compleet.css`.

Proef zonder thema: `data/tmp/site-compleet/combi/proef.html` met een nagebootste lade (zelfde events als Minimog, serversectie nagebootst met `data-in-wagen`), de echte `products/<handle>.js`-gegevens van www.in-huys.nl (opgeslagen in `combi/products/`) en `combi/run.py` (Playwright, 390 px, deviceScaleFactor 2). Afdrukken: `analyse/schermafdrukken/2026-12-03/g-compleet-proef-390.png` (na Bank New York), `-na-toevoegen.png`, `-vaas.png`; desktop `combi/desktop.png`.
Gemeten: 0 verzoeken naar `/products/*.js` vóór de lade opent; kop is h3 "Maak het compleet"; drie kaarten; knoppen 44 px hoog met aria-label "Voeg toe: <naam>" en "Kies uitvoering: <naam>"; kleinste tekst 14 px; beeld 148 × 148 vierkant, `loading="lazy"`, vaste breedte en hoogte; "Afrekenen" op 828 van 844 px; `scrollWidth` 390 (geen horizontale overloop); de rij veegt zijwaarts (474 binnen 350); Enter op "Voeg toe" voegt toe, de lade ververst en de suggesties wisselen naar die van het nieuwe product zonder het toegevoegde; niet beschikbare producten worden overgeslagen; zonder snippet in de lade maakt het script zelf een blok; geen consolefouten van het script.
Pas in het thema te testen: zie het blok "Testen in het thema" in `LEESMIJ.md`.
