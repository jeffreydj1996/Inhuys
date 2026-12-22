# inhuys-beeldtekst

Sectie voor de homepage (spoor C, ronde 10, 22 december 2026): tekst met één vierkant beeld ernaast, of alleen tekst als er geen beeld gekozen is.

- Beeld: `image` (verwijzing `shopify://shop_images/<bestand>`), altijd vierkant uitgesneden met `object-fit: cover`; `beeld_x` is het brandpunt van links (0) naar rechts (100).
- Alt: `beeld_alt` in het sjabloon. De alt van het bestand in Shopify blijft ongemoeid (regel 4).
- Zonder beeld: gecentreerd tekstblok van hoogstens 720 px, geen lege beeldkolom.
- Tekst: klassen van Minimog `image-with-text`, dus gelijk aan "Ik ben Sylvana". Stijl van de rij en het beeld: `assets/inhuys.css` sectie 24.
- Gebruik: "Ontwerp dat past" (`IMG_2144.jpg`, brandpunt 57) en "Showroom in Purmerend" (zonder beeld tot er een showroomfoto is).
