# Bron van waarheid voor de categoriecollecties (fase 2). Genereert het document en de mutatie-variabelen.
import json, sys
OUT_MD, OUT_JSON = sys.argv[1], sys.argv[2]
P = lambda n: f"gid://shopify/Product/{n}"
C = []
def col(title, handle, seo_title, seo_desc, paragraphs, rules=None, disj=True, products=None, note="", beeld=""):
    C.append(dict(title=title, handle=handle, seo_title=seo_title, seo_desc=seo_desc, paragraphs=paragraphs,
                  rules=rules, disj=disj, products=products or [], note=note, beeld=beeld))

col("Banken", "banken", "Design banken en hoekbanken · boucle en stof · InHuys",
    "Banken, hoekbanken en loungebanken van 2,5 tot 6 zits, met of zonder ottoman. Gekozen op zitcomfort, maat en stof. Te zien in de showroom in Purmerend.",
    ["Een bank bepaalt hoe een woonkamer voelt. Niet alleen door de vorm, maar door de verhouding tot de ruimte, de zitdiepte en de stof. Wij kiezen banken die rust brengen: zachte lijnen, een lage rug, bekleding in boucle of een stevige weefstof, en kleuren die het licht in huis volgen.",
     "In deze collectie vind je banken van 2,5 tot 6 zits, hoekbanken en loungebanken met ottoman. Elke serie is er in meerdere opstellingen, zodat de bank past bij de plattegrond in plaats van andersom. Bij elke bank staan de buitenmaten, de zithoogte en de zitdiepte, zodat je thuis kunt uitmeten of hij past.",
     "Twijfel je over de maat of de opstelling? Kom zitten in de showroom in Purmerend, of plan een Flitsadvies. Dan tekenen we de bank in jouw plattegrond en kijken we meteen naar de rest van de ruimte: de looproute, de plek van de tafel en het licht van het raam."],
    rules=[("TYPE","EQUALS","Banken")], note="Regel TYPE EQUALS Banken.", beeld="Sfeerbeeld van een hoekbank in een lichte woonkamer, bij voorkeur uit een eigen project.")

col("Stoelen", "stoelen", "Design eetkamerstoelen · boucle, velvet en staal · InHuys",
    "Eetkamerstoelen per set van twee, met of zonder armleuning, in boucle, velvet en weefstof. Met zithoogte, zitdiepte en combinatie-advies bij elke stoel.",
    ["Een eetkamerstoel moet twee dingen kunnen: lang comfortabel zitten en mooi blijven bij de tafel die je al hebt. Daarom letten we bij elke stoel op zithoogte, zitdiepte, rugsteun en de verhouding tot tafelhoogtes van 75 tot 78 cm.",
     "De collectie bestaat uit eetkamerstoelen per set van twee, in verschillende modellen: met een hoge, zachte rug, met een ronde kuip, met of zonder armleuning. De bekleding varieert van boucle en velvet tot een gladde weefstof; de poten zijn van gepoedercoat staal of hout. Kleuren lopen van crème en beige tot karamel, taupe en zwart, zodat je kunt afstemmen op vloer, tafel en wand.",
     "Bij elke stoel staat met welke tafels hij goed combineert en hoeveel stoelen er om een tafel van 160, 180 of 220 cm passen. Wil je zeker weten dat het klopt? Vraag een Flitsadvies aan of kom proefzitten in de showroom in Purmerend. Neem een foto van je tafel mee; dan kiezen we ter plekke."],
    rules=[("TYPE","EQUALS","Stoelen")], note="Regel TYPE EQUALS Stoelen (eetkamerstoelen; draaistoelen en loungestoelen hebben type Fauteuils).", beeld="Set van twee stoelen aan een ovale tafel bij daglicht.")

col("Fauteuils en loungestoelen", "fauteuils", "Fauteuils en loungestoelen · boucle en weefstof · InHuys",
    "Fauteuils, loungestoelen en draaifauteuils voor de leeshoek, de erker of naast de bank. Geselecteerd op zitcomfort en rust in de ruimte.",
    ["Een fauteuil is de plek waar je neerstrijkt met een boek of een kop koffie. Hij hoeft niet bij de bank te passen; hij moet erbij passen. Een andere stof, een andere kleur of een andere vorm geeft de zithoek diepte.",
     "Hier vind je fauteuils met een omsluitende rug, loungestoelen met een lage, brede zit en draaifauteuils voor een hoek met uitzicht. De bekleding is boucle of een stevige weefstof; de onderstellen zijn van staal of hout. Bij elk model staan de buitenmaten en de zithoogte.",
     "Weet je niet of een fauteuil in de hoek past zonder de loop te blokkeren? Stuur de maten van de ruimte mee met een Flitsadvies, dan tekenen we hem in. Een fauteuil heeft rondom minstens 60 cm vrije ruimte nodig om echt uit te nodigen; met een bijzettafel en een lamp ernaast wordt het een plek in plaats van een stoel."],
    rules=[("TYPE","EQUALS","Fauteuils")],
    note="Regel TYPE EQUALS Fauteuils (fauteuils, loungestoelen en draaistoelen; handmatige selectie vervallen).", beeld="Eén fauteuil in een erker of leeshoek.")

col("Barkrukken", "barkrukken", "Barkrukken en keukenbarkrukken · boucle · InHuys",
    "Barkrukken met rugleuning voor keukeneilanden en bars, in twee zithoogtes. Boucle in crème en karamel, poten in gepoedercoat staal.",
    ["Een barkruk zit pas goed als de zithoogte klopt met het blad. Daarom maken we het verschil tussen keukenbarkrukken (voor bladen rond 90 cm) en barkrukken (voor bladen rond 105 cm) in elke productnaam zichtbaar.",
     "De krukken in deze collectie hebben allemaal een rugleuning en een zachte, ronde zitting in boucle, met een stalen onderstel. Ze zijn er in crème en karamel en passen bij een keukeneiland in hout, keramiek of steen.",
     "Hoeveel krukken passen er aan jouw eiland? Reken op 60 cm per kruk en houd aan de kopse kant ruimte vrij om langs te lopen. Bij twijfel helpt een Flitsadvies: we kijken dan meteen naar de looproute rond het eiland, de hoogte van het blad en de plek van het licht erboven. Zo zit je straks goed, ook na een lang etentje aan de bar."],
    rules=[("TYPE","EQUALS","Barkrukken")],
    note="Regel TYPE EQUALS Barkrukken (de typen Barstoel en Keukenbarstoel zijn samengevoegd).", beeld="Twee krukken aan een keukeneiland.")

col("Tafels", "tafels", "Eettafels en salontafels · keramiek en travertijn · InHuys",
    "Eettafels en salontafels met bladen van keramiek met marmerlook of travertijn, rond en ovaal. Met bladmaten en het aantal stoelen dat erbij past.",
    ["Een tafel is het middelpunt van de ruimte: hij bepaalt de loop, het licht en hoeveel mensen er kunnen aanschuiven. Wij kiezen tafels met bladen die tegen het dagelijks leven kunnen: keramiek met marmerlook en travertijn zijn krasvast en makkelijk schoon te houden.",
     "In deze collectie staan ronde en ovale eettafels en salontafels in twee maten. Bij elke tafel vind je de bladmaat, de hoogte en het aantal stoelen dat er comfortabel omheen past. De ronde tafels zijn geschikt voor zes personen; de ovale voor zes tot acht.",
     "Een tafel op maat, in een andere afmeting of met een ander blad? Dat regelen we via Maatwerk. Vraag het na in een adviesgesprek. Houd bij het kiezen rekening met minstens 80 cm tussen de tafelrand en de muur of de kast erachter, zodat iedereen kan aanschuiven zonder te schuiven."],
    rules=[("TYPE","EQUALS","Tafels")], note="Regel TYPE EQUALS Tafels.", beeld="Ovale eettafel met stoelen, van boven of op ooghoogte.")

col("Vazen", "vazen", "Vazen van travertijn en keramiek · InHuys",
    "Vazen in travertijn en keramiek, van klein tafelformaat tot vloermodel. Met gewicht, maat en of de vaas waterdicht is.",
    ["Een vaas is vaak het laatste wat je neerzet en het eerste wat opvalt. Een stenen vaas brengt gewicht en rust op een dressoir; een set kleine keramische vazen maakt een tafel levendig zonder druk.",
     "Hier vind je vazen van travertijn, gedraaid uit één blok, en keramische vazen in sets. Bij elke vaas staat of hij waterdicht is en hoe je hem onderhoudt; travertijn is poreus en vraagt om droge takken of een glazen inzet.",
     "Wil je weten welke vaas bij jouw dressoir of tafel past? Stuur een foto mee met je Flitsadvies, dan kiezen we samen. Een goede vuistregel: één groot stuk per oppervlak, of een groep van drie in verschillende hoogtes. Meer wordt snel onrustig, zeker op een dressoir dat al een lamp of een schaal draagt."],
    rules=[("TYPE","EQUALS","Vazen")],
    note="Regel TYPE EQUALS Vazen (de typen Vaas en Vaas, pot zijn samengevoegd; handmatige selectie vervallen).", beeld="Travertijn vaas met droge takken op een houten dressoir.")

col("Windlichten en kaarsenhouders", "windlichten-en-kaarsenhouders", "Windlichten en kaarsenhouders · marmer en keramiek · InHuys",
    "Windlichten, lantaarns en kaarsenhouders van marmer en keramiek, voor binnen en op het terras. Met maten en materiaal bij elk stuk.",
    ["Licht maakt een ruimte 's avonds af. Een groot windlicht op de vloer, een lantaarn op het terras of een paar kaarsenhouders van marmer op tafel: kleine stukken met groot effect.",
     "In deze collectie vind je lantaarns in drie maten, kaarsenhouders van marmer en keramische kaarsenhouders per set van twee. Bij elk stuk staan de maat en het materiaal, en of het buiten mag staan.",
     "Combineer een groot windlicht met een lage kaarsenhouder op dezelfde tafel voor hoogteverschil; dat geeft meer rust dan drie dezelfde stukken naast elkaar. Buiten werkt een lantaarn het mooist op de grond naast de deur of aan het eind van het terras, zodat het licht de ruimte afbakent. Binnen kies je liever één groot windlicht dan drie kleine; het oog heeft een rustpunt nodig."],
    rules=[("TYPE","EQUALS","Windlichten")],
    note="Regel TYPE EQUALS Windlichten (handmatige selectie vervallen).", beeld="Lantaarn en kaarsenhouder op een terrastafel in avondlicht.")

col("Decoratie", "decoratie", "Woondecoratie · schalen, manden en objecten · InHuys",
    "Schalen, manden, boekensteunen en objecten van hout, messing en keramiek. De afwerking van een ruimte die al klopt.",
    ["Decoratie is het laatste half procent: de schaal op tafel, de mand naast de bank, de boekensteun op de plank. Het zijn de stukken die een ruimte bewoond laten voelen zonder druk te maken.",
     "Hier vind je schalen in twee maten, manden per set, objecten van messing en een boekensteun van mangohout. We kiezen op materiaal en vorm, niet op trend; alles in deze collectie combineert met de banken, stoelen en tafels uit onze projecten.",
     "Een goede regel: per oppervlak maximaal drie objecten, in verschillende hoogtes. Meer nodig? Laat ons de laatste laag van je interieur verzorgen als onderdeel van een inrichting. We komen dan langs met een selectie, zetten alles op zijn plek en nemen mee wat niet past. Zo blijft het rustig, ook als er meer in huis staat dan je dacht."],
    rules=[("TYPE","EQUALS","Decoratie")],
    note="Regel TYPE EQUALS Decoratie (zonder lampen, kunstplanten en windlichten, die een eigen type hebben; handmatige selectie vervallen).", beeld="Stilleven van schaal, object en boek op een dressoir.")

col("Verlichting", "verlichting", "Design verlichting · tafellampen en hanglampen · InHuys",
    "Tafellampen, lampvoeten en hanglampen van keramiek, bamboe en raffia. Gekozen op vorm, materiaal en het licht dat ze in de ruimte geven.",
    ["Licht bepaalt hoe een ruimte 's avonds voelt. Een tafellamp met een keramische voet en een geweven kap geeft een warme gloed op het dressoir, en een hanglamp van bamboe of raffia brengt het licht omhoog, naar het midden van de kamer.",
     "In deze collectie vind je tafellampen met een keramische voet, losse keramische lampvoeten in wit en zandwit en hanglampen van handgeweven bamboe of raffia. Een deel van de lampen is er in drie maten, zodat je de hoogte kiest die past bij een dressoir of een bijzettafel. Bij elke lamp staan de afmetingen en het materiaal van voet en kap.",
     "Een goede vuistregel: zet de onderkant van de kap op ooghoogte van wie zit, dan geeft de lamp licht zonder te verblinden. Kies per hoek één lichtpunt laag en één hoger, dan blijft de kamer zacht verlicht. Wil je het licht meetekenen in je plattegrond? Vraag een Flitsadvies aan of kom kijken in de showroom in Purmerend, dan kijken we ook naar de plek van de stopcontacten."],
    rules=[("TYPE","EQUALS","Verlichting")], note="Regel TYPE EQUALS Verlichting (nieuw, 3 december 2026).", beeld="Tafellamp op een dressoir in avondlicht, bij voorkeur uit een productbeeld of eigen project.")

col("Kunstplanten", "kunstplanten", "Kunstplanten in groot formaat · palm en olijfboom · InHuys",
    "Grote kunstplanten: reizigerspalm, bananenboom, olijfboom en uiengras met pampaspluimen, in meerdere hoogtes. Met hoogte en gewicht bij elke plant.",
    ["Een grote plant haalt een kale hoek of een lege plek naast de bank tot leven, zonder gieten en zonder dat het daglicht ertoe doet. Een kunstplant zet je neer waar een echte plant het niet zou redden: in de hoek zonder raam, achter de bank of naast een kast.",
     "In deze collectie staan een reizigerspalm, een bananenboom, een olijfboom en uiengras met pampaspluimen in beige. Alle planten zijn van kunststof. Elke plant is er in twee of drie hoogtes, van een plant naast de bank tot een hoge plant in de hoek, en bij elke plant staan de hoogte en het gewicht van de maat die je kiest.",
     "Combineer één grote plant met een lage schaal of een vaas op het dressoir; dat geeft hoogteverschil zonder dat het onrustig wordt. Zet een plant liever in een hoek dan midden in de ruimte, zodat de looproute vrij blijft. Wil je weten welke maat bij jouw ruimte past? Vraag een Flitsadvies aan, of kom kijken in de showroom in Purmerend."],
    rules=[("TYPE","EQUALS","Kunstplanten")], note="Regel TYPE EQUALS Kunstplanten (nieuw, 3 december 2026).", beeld="Grote plant in een hoek naast een bank of dressoir.")

col("Maatwerk", "maatwerk", "Maatwerk meubels · ontwerp en productie via InHuys",
    "Tafels, kasten en zitmeubels op maat, ontworpen door InHuys en gemaakt door onze partners. Van schets tot plaatsing, in Amsterdam en omgeving.",
    ["Soms past geen enkel standaardmeubel. Een kast die precies tussen twee muren moet, een tafel voor een nis, een bank voor een erker met een schuine hoek. Dan ontwerpen we het zelf en laten we het maken.",
     "Maatwerk begint bij een gesprek en een opmeting. Daarna maken we een ontwerp in 3D, kiezen we materiaal en afwerking, en begeleiden we de productie en de plaatsing. Je ziet vooraf precies wat je krijgt.",
     "Deze pagina toont voorbeelden uit onze projecten zodra die zijn gefotografeerd. Wil je weten wat er kan? Vraag een adviesgesprek aan; maatwerk is altijd onderdeel van een inrichting via InHuys. We werken met meubelmakers in de regio, in eiken, noten, gelakt mdf en staal. De levertijd ligt doorgaans tussen zes en tien weken na akkoord op het ontwerp, afhankelijk van materiaal en drukte in de werkplaats."],
    products=[], note="Handmatig, nog leeg. Wordt gevuld met projectfoto's en maatwerkvoorbeelden in fase 3.", beeld="Maatwerk kast of tafel uit een eigen project.")

col("Kinderkamer", "kinderkamer", "Kinderkamer · speelmeubels van Jupiduu · InHuys",
    "Speelmeubels voor de kinderkamer: ballenbak, glijbaan en speelplek van Jupiduu, in rustige kleuren die passen in een ontworpen interieur.",
    ["Een kinderkamer hoort bij het huis, niet erbuiten. Daarom kiezen we speelmeubels in rustige kleuren en zachte materialen, die mooi blijven staan als de kamer verder is ingericht.",
     "In deze collectie vind je de speelmeubels van Jupiduu: een ballenbak, een glijbaan voor binnen en buiten, en speelplekken met verwisselbare hoezen. Bij elk stuk staan de maten en de leeftijd waarvoor het geschikt is.",
     "Deze collectie staat bewust los van de rest van het assortiment. Wil je een complete kinderkamer laten ontwerpen? Dat kan als onderdeel van een inrichting. We kijken dan naar opbergruimte, een rustige kleurbasis en een speelplek die meegroeit, zodat de kamer over een paar jaar nog steeds klopt. Ook als de ballenbak al lang is vervangen door een bureau."],
    rules=[("TYPE","EQUALS","Kinderkamer")], note="Regel TYPE EQUALS Kinderkamer (was: merk Jupiduu). Staat in het submenu Collectie; geen plek op de homepage.", beeld="Ballenbak in een rustige kinderkamer.")

# ---- document ----
L = ["# Collectiestructuur · fase 2", "", "Versie 1.0 · 26 oktober 2026 · bron van waarheid: `scripts/collections.py` in de scratchpad (teksten hieronder zijn identiek aan wat in Shopify als concept is aangemaakt).", "",
     "Tien categoriecollecties vervangen de huidige modelcollecties als ingang voor bezoekers en Google. Ze zijn in Shopify aangemaakt als **ongepubliceerd** concept; ze verschijnen pas na akkoord. Producten zijn er niet voor gewijzigd: automatische collecties werken op het bestaande producttype of merk, handmatige collecties verwijzen naar product-ID's.", "",
     "## Overzicht", "", "| Collectie | Handle | Vulling | Aantal nu | Menu |", "|---|---|---|---|---|"]
menu = {"banken":"Collectie","stoelen":"Collectie","fauteuils":"Collectie","barkrukken":"Collectie","tafels":"Collectie","vazen":"Collectie","windlichten-en-kaarsenhouders":"Collectie","decoratie":"Collectie","maatwerk":"Collectie + Interieuradvies","kinderkamer":"alleen via Collectie-overzicht, niet in hoofdmenu"}
count = {"banken":25,"stoelen":78,"fauteuils":"circa 12","barkrukken":3,"tafels":6,"vazen":4,"windlichten-en-kaarsenhouders":7,"decoratie":11,"maatwerk":0,"kinderkamer":14}
for c in C:
    vul = ("automatisch: " + (" OF " if c["disj"] else " EN ").join(f"{a} {b} '{v}'" for a,b,v in c["rules"])) if c["rules"] else f"handmatig: {len(c['products'])} producten"
    L.append(f"| {c['title']} | `{c['handle']}` | {vul} | {count[c['handle']]} | {menu[c['handle']]} |")
L += ["", "**Verlichting** is bewust nog niet aangemaakt: er zijn geen lampen in het assortiment. Zodra die er zijn, komt de collectie erbij volgens hetzelfde patroon.", "",
      "## Wat er met de bestaande 15 collecties gebeurt (voorstel, nog niet uitgevoerd)", "",
      "- De twaalf modelcollecties (Amsterdam, Bow, Breeze, Cloud, EDO, Egg, Kathmandu, Luna, Panda, Rainbow, rocking, Whale) blijven bestaan als hulpmiddel voor 'Anderen bekeken ook', maar verdwijnen uit elk menu en krijgen in fase 3 een Nederlandse titel en een korte eigen tekst in je-vorm.",
      "- 'Bestsellers' (prijsfilter € 490 tot € 3.000) wordt gedepubliceerd zodra de categoriecollecties live zijn; een echte bestsellerlijst komt terug zodra er verkoopdata is.",
      "- 'Adviezen' en 'Homepage' zijn hulpcollecties van het thema; ongewijzigd laten tot het nieuwe thema live is, daarna opruimen.", "",
      "## Menu-voorstel (nieuw hoofdmenu, alleen in de thema-kopie)", "",
      "Interieuradvies · Projecten · Collectie (Banken, Stoelen, Fauteuils en loungestoelen, Barkrukken, Tafels, Vazen, Windlichten en kaarsenhouders, Decoratie, Maatwerk) · Inspiratie · Over InHuys", "",
      "## Per collectie", ""]
for c in C:
    L += [f"### {c['title']}", "", f"- Handle: `/collections/{c['handle']}`", f"- Vulling: {c['note']}", f"- Meta-titel ({len(c['seo_title'])} tekens): {c['seo_title']}", f"- Meta-description ({len(c['seo_desc'])} tekens): {c['seo_desc']}", f"- Beeldadvies: {c['beeld']}", "", "**Inleiding (boven het productraster):**", ""]
    L += [p for p in c["paragraphs"]] and [f"{p}\n" for p in c["paragraphs"]]
    L.append("")
open(OUT_MD, "w", encoding="utf-8").write("\n".join(L))

# ---- mutatie-variabelen ----
V = {}
for i, c in enumerate(C, 1):
    inp = {"title": c["title"], "handle": c["handle"], "descriptionHtml": "".join(f"<p>{p}</p>" for p in c["paragraphs"]),
           "seo": {"title": c["seo_title"], "description": c["seo_desc"]}, "sortOrder": "MANUAL" if not c["rules"] else "CREATED_DESC"}
    if c["rules"]:
        # API 2026-10: ruleSet is verouderd; regels staan in sources[].source.inclusion.conditions (alleen TYPE EQUALS), sortering nieuwste eerst
        assert all(a == "TYPE" and b == "EQUALS" for a,b,v in c["rules"])
        inp["sources"] = [{"source": {"title": c["title"], "inclusion": {"matchType": "ANY", "conditions": [{"productType": {"matchType": "ANY", "relation": "EQUALS", "values": [v for a,b,v in c["rules"]]}}]}}}]
    else:
        inp["products"] = [P(n) for n in c["products"]]   # alleen Maatwerk: leeg en handmatig
    V[f"c{i}"] = inp
json.dump(V, open(OUT_JSON, "w", encoding="utf-8"), ensure_ascii=False)
print("collecties:", len(C)); 
for c in C: print(f"  {c['title']:32} seo_title={len(c['seo_title'])} seo_desc={len(c['seo_desc'])} woorden={sum(len(p.split()) for p in c['paragraphs'])}")
