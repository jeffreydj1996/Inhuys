# inhuys-compleet

"Maak het compleet": onder de regels van de winkelwagenlade staan hoogstens drie bijpassende producten met een knop "Voeg toe" (één variant) of "Kies uitvoering" (meer varianten). Bron van spoor G; alleen spoor C bouwt het in (`tools/theme_build.py`). De titel wordt "Vaak samen gekocht" zodra er verkoopcijfers zijn: wijzig dan alleen `assign titel` in `inhuys-compleet.liquid` en de titel in `inhuys-compleet.js` (zoek op "Maak het compleet", alleen de terugvaloptie).

## Bestanden en waar ze heen gaan

| Bron | Naar het thema | Reden |
|---|---|---|
| `inhuys-compleet-data.liquid` | `snippets/inhuys-compleet-data.liquid` | De tabel `data/combinaties.json` als compacte JSON in `<script type="application/json" id="inhuys-compleet-data">`; gegenereerd door `python3 -I tools/combinaties.py` (19 KB, niet met de hand wijzigen). |
| `inhuys-compleet.liquid` | `snippets/inhuys-compleet.liquid` | Het blok zelf: container met `data-laatste` en `data-in-wagen` (uit `cart`), titel als `h3`, lege lijst. Verborgen tot het script het vult. |
| `inhuys-compleet.js` | `assets/inhuys-compleet.js` | Haalt de suggesties op, tekent de kaarten, voegt toe. Geen bibliotheken. |
| `inhuys-compleet.css` | `assets/inhuys-compleet.css` | Stijl. Alle selectoren beginnen met `body .inhuys-compleet`. Of achter `assets/inhuys.css` plakken. |

## Wat C moet invoegen

1. `layout/theme.liquid`: in de head `{{ 'inhuys-compleet.css' | asset_url | stylesheet_tag }}` (naast `inhuys.css`); vóór `</body>` bij `inhuys.js`: `{% render 'inhuys-compleet-data' %}` en `<script src="{{ 'inhuys-compleet.js' | asset_url }}" defer="defer"></script>`. De tabel staat zo één keer per pagina en niet in de serverantwoorden van de lade.
2. `snippets/cart-drawer.liquid`: direct na `</form>` (regel 66 van de bron, einde van `cart-drawer-form`) en vóór `</m-cart-items>`: `{% render 'inhuys-compleet' %}`. Dat is binnen `#MinimogCartDrawerBody`: het blok scrolt met de regels en de voet met "Afrekenen" blijft staan. Het thema vervangt die body bij elke wijziging door de serversectie `cart-drawer`; omdat de snippet er deel van is, staat de actuele wagen er altijd in. Zet het blok niet in `#MinimogCartDrawerFooter`: de voet is een flex-rij met vaste hoogte en het blok zou de knop "Afrekenen" omhoog duwen.
3. Zonder stap 2 werkt het ook: het script maakt dan zelf een blok onder de regels (`MinimogCartDrawerBody`) en leest de wagen uit `/cart.js`. Stap 2 is de nette weg (geen extra verzoek, geen flits).
4. Geen sectie of template nodig, geen themasetting. Nooit iets bij het laden van een pagina: het script haalt pas gegevens op als de lade open is.
5. Toets na het bouwen of de `h3` in de lade niet dubbel de stijl van `.m-cart-drawer__title` krijgt (die klasse hoort alleen bij de titel "Winkelwagen"); `inhuys-compleet__titel` heeft eigen maten.
6. `tools/theme_build.py`: regel per bestand in `analyse/07-thema-werkversie.md` (nieuw: twee snippets, twee assets; gewijzigd: `layout/theme.liquid`, `snippets/cart-drawer.liquid`).

## Signaal van het thema (details in `plannen/site-compleet/G-popup.md`)

`product-ajax:added` op `document` (productpagina, snel toevoegen en onze knop) met `detail.product.handle`; `cart:updated` na elke verversing van de lade; `open-cart-drawer` via `MinimogEvents` bij openen. Het script doet render alleen als `m-cart-drawer` de klasse `m-cart-drawer--active` heeft.

## Testen in het thema (op de kopie, 390 px breed en 1280 px)

1. Geen netwerkverzoek naar `/products/*.js` bij het laden van een pagina en bij een dichte lade.
2. Productpagina Bank New York "In winkelwagen": lade opent, onder de regel staat "Maak het compleet" met drie kaarten, geen kaart voor een product dat al in de wagen ligt.
3. Snel toevoegen vanaf een collectiekaart: zelfde gedrag. Wagen leegmaken: blok verdwijnt.
4. Aantal wijzigen of verwijderen in de lade: het blok blijft staan (`cart:updated`) en hoort bij het laatst toegevoegde product.
5. "Voeg toe" bij een suggestie: wagen en teller kloppen, lade blijft open, suggesties wisselen naar die van het nieuwe product, het toegevoegde product staat er niet meer tussen.
6. "Kies uitvoering" gaat naar de productpagina.
7. Toetsenbord: Tab door kaarten en knoppen, Enter voegt toe; focusrand zichtbaar; schermlezer leest "Voeg toe: <productnaam>".
8. Telefoon: "Afrekenen" blijft in beeld bij 1 en bij 4 regels in de wagen; de rij veegt zijwaarts, geen horizontale overloop van de pagina (`document.documentElement.scrollWidth` = breedte).
9. Contrast en maat: tekst minstens 14 px, knop 44 px, titel EB Garamond (het script zet niets, het thema levert de koppenfont). Alleen in het thema te toetsen: de echte lettertypen, de werkelijke breedte van de lade op tablet, de Shopify-sectieverversing, `cart.items.first` als nieuwste regel, en de snelle toevoeging in de quickview.
10. Draai na een zondagse ronde `python3 -I tools/combinaties.py --ophalen`; het script meldt suggesties die niet meer actief of op voorraad zijn; de snippet wordt opnieuw geschreven en moet opnieuw naar het thema.
