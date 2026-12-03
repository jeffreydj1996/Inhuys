# Spoor B · Filters (site compleet)

Stand 3 december 2026. Doel: in elke collectie filteren op Kleur, Materiaal, Prijs en Op voorraad, met korte Nederlandse waarden. De filters zet de eigenaar aan in Search & Discovery; deze pagina levert de gegevens, de lijsten en de klikroute.

## 1. Waardenlijsten

Gekozen op wat het assortiment werkelijk heeft (176 actieve producten, 155 concepten).

**Kleur** (`inhuys.kleurfamilie`, 11 waarden; een product kan er één tot vier hebben, meer dan vier wordt Meerkleurig)

| Waarde | Valt eronder | Actieve producten |
|---|---|---|
| Wit en crème | wit, witte parel, crème, ivoor, zandwit, marmerwit | 48 |
| Beige en zand | beige, zand, latte, oatly, okura, taupe, travertijn, naturel bij stof of keramiek | 72 |
| Bruin | bruin, tan, umber, coco, karamel, kameel, espresso, mink, walnoot | 48 |
| Grijs | grijs, pigeon | 8 |
| Zwart | zwart | 12 |
| Groen | olijf, pistache, sage, groen | 5 |
| Blauw | blauw, lichtblauw | 4 |
| Roze en terracotta | roze, roos, pastelroze, terracotta, reddish | 6 |
| Naturel hout | naturel bij hout, riet, bamboe, eiken | 9 |
| Goud en messing | goud, messing, brons, koper | 19 |
| Meerkleurig | retro, meer dan vier families | 6 |

Vergelijking met het voorstel: "Beige en zand" en "Bruin" blijven; "Naturel hout" bleef staan omdat de houten kinderproducten, mand en wanddecoratie er duidelijk in vallen. Er is geen aparte rode of gele familie nodig (alleen Reddish, bij Roze en terracotta).

**Materiaal** (`inhuys.materiaalgroep`, 12 waarden; één tot drie per product)

Hout, Metaal, Keramiek, Steen, Glas, Stof, Bouclé, Rotan en riet, Bamboe, Kunststof, Leer, Schelp.

Aantallen actief: Metaal 82, Stof 81, Keramiek 40, Hout 19, Schelp 16, Kunststof 13, Rotan en riet 10, Steen 7, Glas 5, Bamboe 3, Leer 2, Bouclé 1.

Afspraken in de afleiding (staan in `data/filters/materiaalgroepen.json` en `tools/filterwaarden.py`):
- Een "look" telt niet: marmerlook, travertijnlook en houtlook geven geen Steen of Hout.
- Multiplex telt alleen als Hout als het frame geen metaal noemt; bij de Pole To Pole-stoelen (staal en multiplex) is het frame Metaal.
- Bij banken en fauteuils telt het houten frame onder de bekleding niet mee.
- Bouclé vervangt Stof; acryl in een stofmengsel telt niet als Kunststof.
- Voor Orderchamp-stoelen en -banken zonder eigen productbestand valt het script terug op het producttype (stoel: Stof en Metaal; bank: Stof).

## 2. Bronnen, script en dekking

- `tools/filterwaarden.py` (alleen lezen en afleiden) leest de uitlezing met opties en varianten, de metavelden in `content/producten/<handle>.md` (materiaal_frame, materiaal_bekleding, afwerking), de ruwe export als terugval, `data/orderchamp/kleurnamen.json`, `data/filters/kleurfamilies.json` en `data/filters/materiaalgroepen.json`, plus `data/filters/handmatig.json` (met het oog bepaald, wint van het script).
- Uitvoer: `data/filters/filterwaarden.json` (per product gid, handle, status, waarden en de bron per waarde) en `data/filters/onzeker.json` (producten waar de waarde alleen uit titel, tag, beschrijving of producttype komt, of waar een waarde ontbreekt).
- Dekking: 175 van 176 actieve producten hebben minstens één kleurfamilie en één materiaalgroep. Uitzondering: Flitsadvies (dienst, geen fysiek product; staat in geen collectie) krijgt geen waarden. Bij de concepten hebben alle 155 beide velden.
- Met het oog bepaald (eerste productbeeld op 300 tot 400 px, contactbladen in `data/tmp/site-compleet/filters/`): 39 producten, waarvan 13 actief; vooral eettafels met marmerblad, schelpenkettingen, de kinderproducten, de Mink- en Okura-stoelen en de Retro-stoel. Per product staat de reden in `data/filters/handmatig.json`. Mink is hier Bruin (de stoelen zijn grijsbruin), Okura Beige en zand (lichtgemêleerd), met uitzondering van Mera in mink (roze-beige, Beige en zand).
- Zwakker onderbouwd: 17 actieve producten zonder eigen productbestand hebben hun materiaal uit titel, tag of producttype (stoelen: Stof en Metaal). Controle bij het volgende product-ronde-gesprek met `data/filters/onzeker.json`.

## 3. Metavelddefinities in Shopify

Aangemaakt op 3 december 2026 (alleen definities, geen live producten):

| Veld | Gid | Type |
|---|---|---|
| Kleur, `inhuys.kleurfamilie` | `gid://shopify/MetafieldDefinition/861469868371` | `list.single_line_text_field`, keuzelijst (choices) van de 11 waarden |
| Materiaal, `inhuys.materiaalgroep` | `gid://shopify/MetafieldDefinition/861469901139` | `list.single_line_text_field`, keuzelijst van de 12 waarden |

Beide met `access.storefront = PUBLIC_READ` (nodig voor filters in de winkel), `adminFilterable` aan en vastgezet. De waarde is een lijst als JSON-tekst, bijvoorbeeld `["Bruin","Wit en crème"]`.

## 4. Waarden op producten

- Concepten: 80 concepten die in `data/ids.json` staan (waaronder de modelconcepten Cloud, Panda, Edo en de New York-banken) kregen één `productUpdate` met alleen de twee metavelden; geen userErrors. Teruggelezen: vijf concepten en een zoekopdracht op `metafields.inhuys.kleurfamilie:Bruin`. Lijst en waarden: `data/out/filters/concept/concept.txt`, per product `data/out/filters/concept/<handle>.json`. De overige 75 concepten uit de uitlezing staan niet in `data/ids.json` (de hook weigert ze); ze krijgen hun waarden in de ronde als ze worden geregistreerd.
- Live: 175 variabelenbestanden `data/out/filters/<handle>.json` met `{"p": {"id": gid, "metafields": [...]}}` en de lijst `data/out/filters/live.txt` (handle en gid). Niet uitgevoerd. Uitvoeren door de hoofdsessie met `productUpdate(product: $p)` onder regel 2a: de gids tijdelijk onder `live_tekst`, momentopname vóór en na, daarna de lijst weer leeg.
- Let op bij uitvoeren: dit zijn nieuwe velden, dus bij de momentopname na afloop controleren dat titel, tekst, SEO, status en varianten onveranderd zijn.

## 5. Klikroute voor de eigenaar (Search & Discovery)

Benamingen kunnen per versie van de app licht verschillen; het resultaat blijft hetzelfde.

1. Shopify-beheer > Apps > **Search & Discovery** openen.
2. Tabblad **Filters** kiezen.
3. Onder "Collectiepagina's en zoekresultaten" **Filter toevoegen** > bij Type kiezen voor "Metaveld van product" (Product metafield) > **Kleur** (`inhuys.kleurfamilie`) > Opslaan.
4. Nog een keer **Filter toevoegen** > "Metaveld van product" > **Materiaal** (`inhuys.materiaalgroep`) > Opslaan.
5. Controleer dat **Prijs** en **Beschikbaarheid** in de lijst staan; zo niet, via **Filter toevoegen** > Prijs en Beschikbaarheid. Geef Beschikbaarheid het label "Op voorraad" (via de filter zelf, potlood-icoon) en de waarden "Op voorraad" en "Uitverkocht".
6. **Merk** (Leverancier/Vendor) en **Producttype** uitzetten of verwijderen: kies het filter, dan **Verwijderen**; wil je ze houden, sleep ze dan onder aan de lijst (sleepgreep links). Aanbevolen volgorde: Kleur, Materiaal, Prijs, Op voorraad.
7. Sleep de filters in deze volgorde en controleer bovenaan dat de waardenlijst bij Kleur de 11 en bij Materiaal de 12 waarden toont. Waarden hernoemen kan hier per filter (potlood naast de waarde), bijvoorbeeld "Wit en crème" laten staan.
8. Opslaan en openen: www.in-huys.nl/collections/banken (of de werkversie) en kijk of Kleur en Materiaal verschijnen. Producten zonder waarde verschijnen niet onder een filterwaarde; de live producten krijgen hun waarde pas als de hoofdsessie de bestanden heeft uitgevoerd (stap 4 hierboven), dus doe stap 8 daarna.

Wil de eigenaar het liever niet zelf doen, dan kunnen wij het samen via zijn scherm doen.

## 6. Dekking in de zondagse ronde

Voorstel (skill `/orderchamp-ronde` niet aangepast): in de ronde `python3 -I tools/filterwaarden.py` draaien na het plaatsen van de tekst en `data/filters/onzeker.json` nalopen; een nieuw product krijgt daarmee zijn twee velden in dezelfde `productUpdate` als zijn tekst, en een nieuwe kleurnaam of materiaalwoord gaat eerst in `data/filters/kleurfamilies.json` of `materiaalgroepen.json`.

## 7. Open punten

- Filters aanzetten in de app (eigenaar) en de live waarden uitvoeren (hoofdsessie) zijn nog niet gedaan.
- De hoofdsessie registreert de twee definitie-gids in `data/ids.json` (`metafield_definities`).
- Keuzelijst verandert alleen via `metafieldDefinitionUpdate`; een nieuwe kleurfamilie moet dus eerst daar toegevoegd worden.
