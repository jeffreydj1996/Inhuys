export const meta = {
  name: 'orderchamp-ronde-teksten',
  description: 'Orderchamp-ronde: per model feiten zoeken, plan maken, productteksten schrijven en controleren (alleen bestanden, niets in Shopify)',
  phases: [
    { title: 'Feiten', detail: 'onderzoeker per model', model: 'sonnet' },
    { title: 'Plan', detail: 'handles, soort tekst en categorie per product', model: 'sonnet' },
    { title: 'Tekst', detail: 'schrijver per model', model: 'opus' },
    { title: 'Controle', detail: 'feiten- en regelcontrole', model: 'sonnet' },
    { title: 'Revisie', detail: 'één revisieronde waar nodig', model: 'opus' },
  ],
}

const W = '/home/user/Inhuys'
const modellen = args.modellen

const PLAN_SCHEMA = { type: 'object', properties: { aantal_vol: { type: 'integer' }, aantal_kort: { type: 'integer' }, aantal_geen: { type: 'integer' }, opmerking: { type: 'string' } }, required: ['aantal_vol', 'aantal_kort', 'aantal_geen', 'opmerking'] }
const CONTROLE_SCHEMA = { type: 'object', properties: { goed: { type: 'boolean' }, fouten: { type: 'string' } }, required: ['goed', 'fouten'] }

const feiten = m => `Model: ${m} (merk Pole To Pole). Werkmap ${W}. Invoer: data/tmp/ronde/${m}.json (naam, categorie, bestaand, bestaand_pad en de nieuwe Orderchamp-concepten met titel, varianten, voorraad en per concept het pad "uitlezing" met de importtekst descriptionHtml).
Orderchamp is de basis: titel, varianten, SKU's, prijzen, voorraad en de feiten uit de importtekst gaan vóór de fabrikant. De fabrikant vult alleen aan (python3 -I tools/bron_ophalen.py sku <sku> ${m}, per SKU; dealers alleen als de fabrikant niets geeft); een tegenspraak noteer je als afwijking. Een onbruikbare Orderchamp-waarde (bijvoorbeeld een gewicht in grammen zoals "26g") noteer je als onbruikbaar met de fabrikantwaarde ernaast.
Stel vast of de concepten hetzelfde ontwerp zijn (alleen kleur, maat of opstelling verschilt) of verschillende producten, en noteer dat bovenaan.
Uitvoer: data/feiten/${m}.md in de opbouw van data/feiten/craft-salontafel.md (tabel bronproducten met handle, titel, status, prijs, SKU en voorraad per variant; feitentabel met bron-URL en datum; niet gevonden = "niet gevonden"). Bestaat het bestand al (bestaand model): laat de bestaande inhoud ongewijzigd en voeg onderaan een sectie "## Nieuwe Orderchamp-concepten (30 november 2026)" toe met de bronproducten en de feiten per nieuw concept.
Geen zinnen overnemen, alleen feiten. Voer status.py niet uit, wijzig data/ids.json niet, commit niet.
Eindantwoord in hoogstens 8 regels: zelfde ontwerp of verschillende producten, afwijkingen tussen Orderchamp en fabrikant, wat niet gevonden is.`

const plan = m => `Werkmap ${W}. Maak het plaatsingsplan voor model ${m}: welke nieuwe Orderchamp-concepten krijgen welke productpagina. Je schrijft alleen data/tmp/ronde/${m}-plan.json; niets in Shopify, geen status.py, data/ids.json niet wijzigen, niet committen.
Lees: data/tmp/ronde/${m}.json (de concepten), data/feiten/${m}.md (let op: zelfde ontwerp of verschillende producten), data/tmp/ronde/categorie-tabel.md, de bestaande teksten van het model als die er zijn (veld bestaand_pad, en ls content/producten | grep op de modelnaam), en zoek in data/ids.json met python3 -I (niet het hele bestand in je context) welke handles al bestaan (sleutels producten en live_tekst: handle -> gid) en welke gids live zijn (live_actief).
Regels:
1. Per concept één regel met soort "vol" (volledige pagina), "kort" (korte variant die naar een hoofdproduct verwijst) of "geen" (geen tekst).
2. Bestaat het model al met een eigen pagina (een handle in data/ids.json met een tekst in content/producten/): de nieuwe concepten zijn andere opstellingen, delen of kleuren en krijgen soort "kort" met hoofdproduct = die bestaande handle (kies de handle met de volledige tekst; bij meer kandidaten de handle waarvan het gid in live_actief staat). Is een nieuw concept volgens de feiten een ander ontwerp, dan krijgt het "vol".
3. Nieuw model: het concept met voorraad en de meeste voorraad krijgt "vol"; andere concepten van hetzelfde ontwerp met voorraad krijgen "kort" met dat product als hoofdproduct; verschillende ontwerpen krijgen elk "vol".
4. Een concept zonder voorraad krijgt "geen" als een ander concept van het model een pagina krijgt of het model al een pagina heeft. Heeft het hele model geen voorraad en geen bestaande pagina: één concept (dat met de meeste varianten) krijgt "vol", de rest "geen".
5. onze_handle: Nederlands, kleine letters, cijfers en koppeltekens, in de stijl van de bestaande handles (eetkamerstoel-ritz, bank-londen-6-zits-tan, salontafel-craft, vaas-bubble, lantaarn-raffles, schelpenketting-j63, fauteuil-cairo); een korte variant heet <handle van het hoofdproduct of model>-<opstelling of kleur>. De handle mag niet al bestaan in data/ids.json en moet binnen dit plan uniek zijn. Geen "set-van-2" tenzij de Orderchamp-titel een set noemt.
6. titel: volledige pagina in de stijl "<Model> <soort> ..." zoals de bestaande titels; korte variant "<Model> · <opstelling of kleur>".
7. producttype, categorie_gid en collectie_gid uit data/tmp/ronde/categorie-tabel.md (of de gid van een bestaand product van dezelfde soort; verzin geen gid). zoekwoord: het Nederlandse zoekwoord waarop de pagina gevonden moet worden.
Schrijf data/tmp/ronde/${m}-plan.json: {"model": "${m}", "producten": [{"gid", "orderchamp_handle", "onze_handle", "soort", "hoofdproduct", "titel", "zoekwoord", "producttype", "categorie_gid", "collectie_gid", "reden"}]} met elk concept uit de invoer precies één keer (bij soort "geen" blijven onze_handle, titel en zoekwoord leeg; hoofdproduct is leeg bij "vol"). Controleer met python3 -I dat het geldige JSON is en dat elk gid uit de invoer erin staat.
Geef terug: de aantallen per soort en in opmerking één of twee zinnen over de keuze.`

const tekst = m => `Werkmap ${W} (Shopify-winkel InHuys). Lees brand-guide.md en templates/productpagina-template.md. Schrijf de productteksten voor model ${m} volgens het plan data/tmp/ronde/${m}-plan.json: voor elke regel met soort "vol" een volledige productpagina en voor elke regel met soort "kort" een korte variant, in content/producten/<onze_handle>.md. Regels met soort "geen" krijgen geen bestand.
Voorbeelden van de md-opbouw (koppen en tabellen exact, anders werkt de omzetting niet): volledige pagina content/producten/eetkamerstoel-luna-set-van-2.md of het voorbeeld van de soort in data/tmp/ronde/categorie-tabel.md; korte variant content/producten/bank-new-york-4-zits-lounge-coco.md (één alinea per kop, eigen specificatietabel, drie FAQ's, verwijzing naar het hoofdproduct in "Combineren" en "Advies" met een markdown-link naar /products/<hoofdproduct>, en in de specificatietabel de rij "| hoofdproduct | <handle van het hoofdproduct> |").
Feiten uitsluitend uit data/feiten/${m}.md; varianten, SKU's en prijzen uit de uitlezing van het concept (data/orderchamp/<orderchamp_handle>.json). Orderchamp is de basis: variantnamen in de variantentabel letterlijk zoals Orderchamp ze geeft, maar in titel, meta-regels, lopende tekst, advies en FAQ gebruik je de gewone Nederlandse kleurnaam in kleine letters volgens data/orderchamp/kleurnamen.json (sleutel waarden: Bruinen is tan, Omber is umber, Kokos is coco, room is crème, Nerts is mink, Ivory is ivoor en zo verder; staat een naam er niet in, gebruik dan de Orderchamp-naam); spreekt de fabrikant Orderchamp tegen, dan volgt de tekst Orderchamp en staat de afwijking in één regel onder "Opmerking"; een onbruikbare Orderchamp-waarde mag de fabrikantwaarde krijgen met vermelding onder "Opmerking". Noemt de fabrikant een doosinhoud van 2 terwijl Orderchamp één prijs per variant geeft: noem geen set en zet de vraag onder "Opmerking". Concepten met soort "geen" en varianten zonder voorraad noem je alleen in één regel onder "Opmerking" van het hoofdproduct, als dat hoofdproduct in dit plan staat; wijzig geen bestaande bestanden van andere producten.
Gebruik uit het plan: titel (mag je aanscherpen), zoekwoord, producttype, categorie_gid, collectie_gid en onze_handle (Handle-regel bovenaan: /products/<onze_handle>, status concept (DRAFT), merk Pole To Pole). Laatste kolom van de variantentabel: de orderchamp_handle. Velden zonder feit: [AANVULLEN] in de specificatietabel.
Elke bewering in de tekst heeft een bron in het feitenbestand: geen aantallen personen, stoelen of borden, geen beweringen over kinderen, ouderen of huisdieren, geen werkbladhoogtes of andere vuistregels tenzij ze als "vuistregel van InHuys" in één regel onder "Opmerking" staan. Noem geen kleur die Orderchamp tegenspreekt. Interne links alleen naar producten uit dit plan of naar het hoofdproduct; noem geen ander product als boucle. Geen prijzen in lopende tekst of FAQ; geen belofte over levertijd, garantie of voorraad; geen circa, ongeveer, zo'n of ca.; maten verweven in een zin over gebruik of effect, nooit als losse mededeling of als onderwerp, hoogstens één maat per zin; meta-titel hoogstens 60 tekens en eindigend op " · InHuys"; meta-description 120 tot 160 tekens (tel ze).
Eindantwoord in hoogstens 6 regels: de geschreven bestanden met titel, en wat onder "Opmerking" staat.`

const controle = m => `Werkmap ${W}. Je wijzigt niets. Controleer alle productteksten van model ${m}: het plan staat in data/tmp/ronde/${m}-plan.json (regels met soort "vol" of "kort"; tekst in content/producten/<onze_handle>.md), de feiten in data/feiten/${m}.md, de Orderchamp-uitlezing in data/orderchamp/<orderchamp_handle>.json.
1. Draai per bestand python3 -I tools/check_tekst.py content/producten/<onze_handle>.md en neem elke FOUT-regel over. Ontbreekt een bestand uit het plan: fout.
2. Volledig, niet steekproefsgewijs: elk getal, elke maat, elk gewicht, materiaal, kleur en elke eigenschap in de lopende tekst, het advies, de FAQ en de specificatietabel staat zo in het feitenbestand of in de uitlezing. Waar fabrikant en Orderchamp verschillen volgt de tekst Orderchamp en staat de afwijking onder "Opmerking" (een onbruikbare Orderchamp-waarde zoals een gewicht in grammen mag de fabrikantwaarde krijgen, met vermelding). Elke bewering zonder bron is een fout (aantallen personen of stoelen, gebruik door kinderen of ouderen, werkbladhoogtes en andere vuistregels), tenzij ze als vuistregel van InHuys onder "Opmerking" staat.
3. Variantentabel: namen, prijzen en SKU's exact gelijk aan de uitlezing.
4. Buiten de variantentabel en "Opmerking" staat geen machinevertaalde kleurnaam die als sleutel in data/orderchamp/kleurnamen.json (waarden) staat, zoals Bruinen, Omber, Kokos, room of Nerts: daar hoort de gewone kleurnaam (tan, umber, coco, crème, mink). Geen prijs in lopende tekst of FAQ; geen circa, ongeveer, zo'n, ca.; geen zin met een maat als losse mededeling of als onderwerp; hoogstens één maat per zin; je-vorm; merknaam InHuys; geen belofte over levertijd, garantie of voorraad.
5. Interne links: elke /products/<handle> is een onze_handle uit het plan of een handle die in data/ids.json onder producten of live_tekst staat (zoek met python3 -I). Korte varianten: rij "| hoofdproduct | <handle> |" aanwezig en gelijk aan het plan, met een link naar het hoofdproduct.
Schrijf je bevindingen ook naar data/tmp/ronde/${m}-controle.txt. Geef terug: goed = true als geen enkel bestand een fout heeft, anders false; fouten = per fout één regel met bestand, citaat, wat er mis is en wat de bron zegt (leeg als alles goed is).`

const revisie = (m, fouten) => `Werkmap ${W} (Shopify-winkel InHuys). Eén revisieronde op de productteksten van model ${m} (plan: data/tmp/ronde/${m}-plan.json; feiten: data/feiten/${m}.md). De controleur vond deze fouten:
${fouten}
Herstel alleen deze punten in de genoemde bestanden in content/producten/; laat de rest van de tekst, de koppen, de tabelopbouw en de meta-regels staan (tenzij een fout over een meta-regel gaat). Een bewering zonder bron haal je weg of je herschrijft de zin zodat alleen het bronfeit in een zin over gebruik blijft staan. Regels: je-vorm, geen hedge-woorden, hoogstens één maat per zin, maten nooit als losse mededeling, geen prijzen in lopende tekst.
Eindantwoord in hoogstens 5 regels: per bestand wat je hebt gewijzigd.`

const uit = await pipeline(
  modellen,
  m => agent(feiten(m), { agentType: 'onderzoeker', model: 'sonnet', phase: 'Feiten', label: `feiten:${m}` }),
  (r, m) => agent(plan(m), { model: 'sonnet', phase: 'Plan', label: `plan:${m}`, schema: PLAN_SCHEMA }),
  async (p, m) => {
    if (!p) return { model: m, plan: null }
    if (p.aantal_vol + p.aantal_kort === 0) return { model: m, plan: p, tekst: false }
    await agent(tekst(m), { agentType: 'schrijver', model: 'opus', phase: 'Tekst', label: `tekst:${m}` })
    return { model: m, plan: p, tekst: true }
  },
  async (s, m) => {
    if (!s || !s.tekst) return s
    const c = await agent(controle(m), { agentType: 'controleur', model: 'sonnet', phase: 'Controle', label: `controle:${m}`, schema: CONTROLE_SCHEMA })
    if (c && !c.goed && c.fouten) {
      await agent(revisie(m, c.fouten), { agentType: 'schrijver', model: 'opus', phase: 'Revisie', label: `revisie:${m}` })
      return { ...s, controle: 'gereviseerd', fouten: c.fouten.slice(0, 600) }
    }
    return { ...s, controle: c ? 'goed' : 'geen uitkomst' }
  }
)
const klaar = uit.filter(Boolean)
log(`${klaar.length} van ${modellen.length} modellen door de keten`)
return { batch: args.batch, modellen: modellen.map((m, i) => uit[i] ? { model: m, vol: uit[i].plan ? uit[i].plan.aantal_vol : null, kort: uit[i].plan ? uit[i].plan.aantal_kort : null, geen: uit[i].plan ? uit[i].plan.aantal_geen : null, controle: uit[i].controle || (uit[i].tekst === false ? 'geen tekst nodig' : 'onvolledig'), opmerking: uit[i].plan ? uit[i].plan.opmerking.slice(0, 200) : '' } : { model: m, controle: 'mislukt' }) }
