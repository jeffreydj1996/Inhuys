# Genereert de aangepaste thema-bestanden voor de fase 2-werkversie uit de originelen (alleen-lezen kopie van het live thema).
import json, re, sys, os, copy
SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
def load_json(rel):
    s = open(f"{SRC}/{rel}", encoding="utf-8").read()
    s = re.sub(r'^/\*.*?\*/\s*', '', s, flags=re.S)
    return json.loads(s)
def dump(rel, data, as_json=True):
    path = f"{OUT}/{rel}"; os.makedirs(os.path.dirname(path), exist_ok=True)
    txt = json.dumps(data, ensure_ascii=False, separators=(",", ":")) if as_json else data
    open(path, "w", encoding="utf-8").write(txt); return txt
LOG = []
def log(f, what): LOG.append((f, what))

ANCHOR_URL = "/pages/interieuradvies#shopify-section-17709804707992f0a4"
ANCHOR = "#shopify-section-17709804707992f0a4"  # formulier-sectie op de Interieuradvies-pagina
TAGLINE = "ontwerp, advies en inrichting"

# ---------------- config/settings_data.json ----------------
sd = load_json("config/settings_data.json"); cur = sd["current"]
cs = cur["color_schemes"]
cs["default"]["settings"].update({"background": "#faf8f5", "background_secondary": "#dfd5c7", "border": "#e4ddd3",
    "price_sale": "#222222", "price_regular": "#222222", "button": "#695b4d", "button_label": "#ffffff",
    "button_hover": "#4f4338", "button_text_hover": "#ffffff", "outline_button_label": "#695b4d", "form_field": "#ffffff"})
cs["footer"]["settings"].update({"background": "#dfd5c7", "background_secondary": "#faf8f5", "text": "#222222", "subtext": "#5a524a",
    "heading_text": "#222222", "button": "#695b4d", "button_label": "#ffffff", "button_hover": "#4f4338", "border": "#cfc5b8", "price_sale": "#222222", "price_regular": "#222222"})
for b in ("badge-hot", "badge-new", "badge-sale"):
    cs[b]["settings"].update({"background": "#695b4d", "text": "#ffffff", "heading_text": "#ffffff", "subtext": "#ffffff"})
cs["scheme-09e5b5b4-774c-4b6c-8025-416ced49cc74"]["settings"].update({"button": "#695b4d", "button_hover": "#4f4338", "price_sale": "#222222", "heading_text": "#222222"})
cs["scheme-cee058e4-58e3-46aa-9af9-219dadc79066"]["settings"].update({"background": "#f4f0ea", "button": "#695b4d", "button_hover": "#4f4338", "price_sale": "#222222"})
cs["scheme-b756afa5-764f-4f80-958d-8afdb78a6ce0"]["settings"].update({"button": "#faf8f5", "button_label": "#222222", "button_hover": "#dfd5c7", "button_text_hover": "#222222", "price_sale": "#f5f5f5"})
log("config/settings_data.json", "Kleurschema's: gebroken wit #faf8f5 als achtergrond, zand #dfd5c7 als tweede vlak en footer, knop #695b4d (hover #4f4338), geen kortingsrood (actieprijs = tekstkleur), badges in merkbruin.")
cur.update({"type_header_font": "ebgaramond_n5", "use_custom_font_heading": False, "custom_heading_weight": "500", "type_header_base_size": 40})
log("config/settings_data.json", "Koppen: EB Garamond 500 uit de Shopify-fontbibliotheek (ebgaramond_n5) in plaats van de eigen Jost-upload; basisgrootte koppen 40 px. Lopende tekst en knoppen blijven Jost.")
for k in list(cur.keys()):
    if k.startswith("social_") and k.endswith("_link") and "whatsapp" not in k: cur[k] = ""
    if k.startswith("social_") and k.endswith("_label"): cur[k] = ""
cur["contact_phone_number"] = ""; cur["contact_email"] = "info@in-huys.nl"  # ronde 10: niet bellen (besluit eigenaar 21 december 2026); het nummer staat alleen nog bij WhatsApp
cur["cookie_consent_theme"] = "white"
cur["cookie_consent_message"] = "We gebruiken cookies om de site te laten werken en om te zien welke pagina's bezocht worden. Geen advertentiecookies zonder je toestemming."
cur["cookie_consent_allow"] = "Akkoord"; cur["cookie_consent_decline"] = "Weigeren"; cur["cookie_consent_learnmore"] = "Privacybeleid"; cur["cookie_consent_learnmore_link"] = "/policies/privacy-policy"
log("config/settings_data.json", "Placeholder-sociallinks en neplabels verwijderd (WhatsApp blijft); e-mail ingevuld, het telefoonnummer is leeg (ronde 10: niet bellen); cookiebanner licht en in het Nederlands.")
cur["popular_search_queries"] = "Eetkamerstoel, Bank, Fauteuil, Eettafel, Vaas"
log("config/settings_data.json", "B5: zoeksuggesties 'T-Shirt, Blue, Jacket' vervangen door Nederlandse categorieen (Eetkamerstoel, Bank, Fauteuil, Eettafel, Vaas).")
# Spoor A 23 november: demo-instellingen
cur.update({"cart_estimate_shipping": False, "show_delivery_days": False, "use_theme_currencies": False, "theme_currencies": "EUR"})
log("config/settings_data.json", "Spoor A: verzendindicatie in het winkelwagentje (cart_estimate_shipping) en 'bezorgdagen' (show_delivery_days) uit: ze rekenen met tarieven die de eigenaar nog niet heeft bevestigd; de checkout toont de echte verzendkosten na het adres. Valutawisselaar (use_theme_currencies, was USD | EUR | GBP | VND) uit en theme_currencies op EUR, want InHuys rekent alleen in euro.")
cur["pcard_image_ratio"] = "1/1"
log("config/settings_data.json", "Productkaart: beeldverhouding 3/4 naar 1/1 (pcard_image_ratio); de productfoto's zijn vierkant en werden links en rechts samen 25% afgesneden (besluit eigenaar 3 december).")
dump("config/settings_data.json", sd)

# ---------------- sections/header-group.json ----------------
hg = load_json("sections/header-group.json")
ann = hg["sections"]["annoucement"]; ann["settings"]["show_announcement"] = False
for bid, b in ann["blocks"].items(): b["settings"]["message"] = "Showroom in Purmerend · bezoek op afspraak"; b["settings"]["message_link"] = "/pages/showroom"
hd = hg["sections"]["header"]["settings"]
hd.update({"logo_text": "InHuys", "logo_max_width": 150, "sticky_logo_max_width": 120, "mobile_logo_max_width": 110, "main_menu": "hoofdmenu-fase-2", "mobile_menu": "hoofdmenu-fase-2", "show_compare_icon": False})
for bid, b in hg["sections"]["header"]["blocks"].items():
    if b["type"] == "topbar":
        b["settings"]["alert_message"] = f'<span>InHuys · {TAGLINE} · <a class="m-link-underline" href="/pages/showroom">Showroom in Purmerend, op afspraak</a></span>'
        b["settings"]["show_email"] = True; b["settings"]["show_phone_numb"] = True; b["settings"]["show_social_links"] = False
log("sections/header-group.json", "Aankondigingsbalk uit (tekst alvast Nederlands); topbalk toont de tagline en de showroom in plaats van 'Open Doors To A World Of Fashion'; logo 150 px; nieuw hoofdmenu 'hoofdmenu-fase-2'.")
dump("sections/header-group.json", hg)

# ---------------- sections/footer-group.json ----------------
fg = load_json("sections/footer-group.json"); ft = fg["sections"]["footer"]
fg["sections"].pop("age-verifier-popup", None); fg["order"] = [x for x in fg["order"] if x != "age-verifier-popup"]
log("sections/footer-group.json", "B5: leeftijdscheck (age-verifier-popup, Engelse tekst 'Confirm your age') uit de footer-groep verwijderd.")
ft["settings"].update({"copyright": f"© InHuys 2026 · {TAGLINE}", "show_social_links": False, "show_payment_icons": True, "show_menu_item_divider": False})
menus_seen = 0
VOET_SHOWROOM = ("<p>InHuys bij Kluster<br>Op afspraak, ook 's avonds</p>"
    '<ul>'
    '<li><a href="https://www.google.com/maps/search/?api=1&amp;query=Netwerk+124%2C+1446+WR+Purmerend">Netwerk 124, 1446 WR Purmerend</a></li>'
    '<li><a href="mailto:info@in-huys.nl">info@in-huys.nl</a></li>'
    '<li><a href="https://wa.me/31612932148">WhatsApp: +31 6 12932148</a></li></ul>'
    "<p>InHuys is een handelsnaam van Kluster<br>KvK 88545857 · btw NL8680053B01</p>")
for bid, b in ft["blocks"].items():
    t = b["type"]; s = b["settings"]
    if t == "newsletter":
        s.update({"title": "Eens per maand", "description": "Eén project, één materiaal, één idee. Geen aanbiedingen, wel inzicht.", "email_placeholder": "Je e-mailadres", "button_label": "Inschrijven", "show_social": False})
    elif t == "menu":
        menus_seen += 1
        if menus_seen == 1: s.update({"menu": "footer-inhuys", "title": "InHuys"})
        else: s.update({"menu": "footer-service", "title": "Service"})
    elif t == "our_store":
        s.update({"title": "Showroom", "description": VOET_SHOWROOM, "show_email": False, "show_phone": False, "show_socials_link": False})
log("sections/footer-group.json", "Spoor C: showroomblok in de voet met adres, e-mail en WhatsApp als tikbare links (kaartlink, mailto:, wa.me; sinds ronde 10 geen telefoonregel en geen tel:-link meer, de WhatsApp-regel toont het nummer) met icoon uit inhuys-icoon (CSS-masker in inhuys.css); de losse instellingen show_phone en show_email staan uit, want de links staan nu in de tekst van het blok.")
log("sections/footer-group.json", "Footer: Nederlandse koppen, nieuwsbrief zonder kortingsbelofte, menu's 'InHuys' en 'Service', showroomadres en bedrijfsgegevens, betaaliconen aan, copyright met tagline.")
dump("sections/footer-group.json", fg)

# ---------------- templates/index.json ----------------
ix = load_json("templates/index.json"); old = ix["sections"]
new = {}
sl = copy.deepcopy(old["1621243260e1af0c20"]); first = copy.deepcopy(sl["blocks"]["1621243260e1af0c20-0"])
first["settings"].update({"background": "shopify://shop_images/Keizersgracht_213A-26.jpg", "content_position": "left middle", "text_color": "white",
    "subheading": f"InHuys · {TAGLINE}", "title": "Een verbouwing is pas af<br>als de ruimte klopt", "description": "<p>Interieurstyling en 3D-ontwerp voor verbouwingen in Amsterdam en omgeving. Showroom in Purmerend.</p>",
    "button_text": "Plan een adviesgesprek", "button_link": "/pages/interieuradvies", "button_style": "m-button--primary", "second_button_text": "Bezoek de showroom", "second_button_link": "/pages/showroom", "second_button_style": "m-button--secondary",
    "show_footer": False, "footer_text": "", "footer_button": "", "enable_preload_image": True})
sl["blocks"] = {"hero": first}; sl["block_order"] = ["hero"]; sl["settings"].update({"show_dots": False, "autorotate": False})
new["1621243260e1af0c20"] = sl
new["werkwijze"] = {"type": "icon-box", "blocks": {
    "stap1": {"type": "iconbox", "settings": {"title": "1 · Gesprek", "description": "<p>Online of in de showroom. Je vertelt, wij luisteren en kijken mee naar plattegrond en foto's.</p>", "button_label": "", "button_link": "", "button_style": "m-button--plain"}},
    "stap2": {"type": "iconbox", "settings": {"title": "2 · Ontwerp in 3D", "description": "<p>Plattegrond, indeling en een 3D-beeld van de ruimte, zodat je ziet hoe het wordt voordat er iets besteld is.</p>", "button_label": "", "button_link": "", "button_style": "m-button--plain"}},
    "stap3": {"type": "iconbox", "settings": {"title": "3 · Materiaal en kleur", "description": "<p>Een moodboard met stalen van bekleding, hout, steen en verf. Alles te zien en te voelen in de showroom.</p>", "button_label": "", "button_link": "", "button_style": "m-button--plain"}},
    "stap4": {"type": "iconbox", "settings": {"title": "4 · Inrichting en begeleiding", "description": "<p>Bestelling, levering en plaatsing, tot en met de laatste vaas. Maatwerk ontwerpen we zelf.</p>", "button_label": "", "button_link": "", "button_style": "m-button--plain"}}},
    "block_order": ["stap1", "stap2", "stap3", "stap4"],
    "settings": {"container": "container", "color_scheme": "", "heading": "Zo werken we", "heading_size": "h3", "subheading": "Van eerste gesprek tot laatste vaas", "description": "", "header_alignment": "center", "item_per_row": 4, "item_gap": 30, "item_gap_mobile": 10, "card_style": "vertical", "image_max_width": "70px", "content_alignment": "left", "enable_slider": False, "show_pagination": False, "show_navigation": False, "use_scroll_mobile": True, "use_grid_column_mb": False, "padding_top": 70, "padding_bottom": 40, "custom_class": "", "animations": "inherit"}}
new["projecten"] = {"type": "multiple-image-with-text", "blocks": {
    "project1": {"type": "image_with_text", "settings": {"image": "shopify://shop_images/Keizersgracht_213A-26.jpg", "title": "[Project 1 · plaats]", "sub_title": "Verbouwing en inrichting", "text": "<p>[Plaatshouder: opgave, keuzes en resultaat in drie zinnen. Wordt vervangen door een echt project zodra de foto's er zijn.]</p>", "text_size": "medium", "text_alignment": "left", "button_label": "Bekijk het project", "button_link": "/pages/projecten", "button_style": "m-button--link"}},
    "project2": {"type": "image_with_text", "settings": {"image": "shopify://shop_images/Kopie_van_Schetsindeling_meubels.jpg", "title": "[Project 2 · plaats]", "sub_title": "3D-ontwerp en maatwerk", "text": "<p>[Plaatshouder: opgave, keuzes en resultaat in drie zinnen.]</p>", "text_size": "medium", "text_alignment": "left", "button_label": "Bekijk het project", "button_link": "/pages/projecten", "button_style": "m-button--link"}}},
    "block_order": ["project1", "project2"],
    "settings": {"heading": "Projecten", "heading_size": "h3", "subheading": "Wat we maken, van plattegrond tot laatste vaas", "header_alignment": "center", "container": "container-fluid", "color_scheme": "", "column_gap": 60, "column_gap_mobile": 16, "show_pagination": False, "show_navigation": True, "autorotate": False, "padding_top": 40, "padding_bottom": 40, "custom_class": "", "animations": "inherit"}}
new["projecten"]["disabled"] = True
log("templates/index.json", "B5: projectenblok met plaatshouders ('[Project 1 · plaats]') uitgeschakeld (disabled) tot er echte projecten en foto's zijn; sectie blijft staan zodat de eigenaar hem later aanzet.")
colls = [("banken", "Banken"), ("stoelen", "Stoelen"), ("fauteuils", "Fauteuils en loungestoelen"), ("barkrukken", "Barkrukken"), ("tafels", "Tafels"), ("vazen", "Vazen"), ("windlichten-en-kaarsenhouders", "Windlichten en kaarsenhouders"), ("decoratie", "Decoratie"), ("kinderkamer", "Kinderkamer")]
cl = copy.deepcopy(old["collection_list_tjXYY7"])
cl["blocks"] = {f"col_{h.replace('-', '_')}": {"type": "collection_block", "settings": {"collection": h, "title": t}} for h, t in colls}
cl["block_order"] = list(cl["blocks"].keys())
cl.pop("custom_css", None)
cl["settings"].update({"heading": "Collectie", "subheading": "", "description": "Stukken uit onze projecten, per categorie. Alles is te zien in de showroom in Purmerend.", "button_label": "Plan een adviesgesprek", "button_link": "/pages/interieuradvies", "show_product_count": False, "count_inline_title": False, "image_rounded": False, "items_per_row": 3, "item_gap": 30, "container": "container-fluid", "header_alignment": "center", "text_alignment": "center", "padding_top": 40, "padding_bottom": 40})
new["collection_list_tjXYY7"] = cl
cc = copy.deepcopy(old["custom_content_KiFzqG"])
cc["blocks"]["text_ADAEHz"]["settings"].update({"title": "Ontwerp dat past", "subheading": "Elk huis vraagt iets anders", "text": "<p>Elke woning heeft een eigen stijl en een eigen licht. Wij vertalen die naar een plan dat klopt in detail: van indeling tot de laatste vaas.</p>", "button_label": "Lees onze werkwijze", "button_link": "/pages/werkwijze"})
cc["blocks"]["image_comparison_fRB8LR"]["settings"].update({"before_heading": "Voor", "after_heading": "Na"})
new["custom_content_KiFzqG"] = cc
sy = copy.deepcopy(old["image_with_text_kLGNNN"]) if "image_with_text_kLGNNN" in old else copy.deepcopy(old["image_with_text_kLGLNN"])
sy["settings"].update({"title": "Ik ben Sylvana", "sub_title": "Interieurstylist en eigenaar van InHuys", "text": "<p>Elke dag help ik mensen hun huis samen te stellen: de indeling, de meubels, de materialen en de laatste laag die een ruimte afmaakt. Ik hou van interieurs die rust geven en kloppen in de details.</p><p>Wil je weten hoe ik werk? Begin met een gesprek, online of in de showroom in Purmerend.</p>", "button_label": "Lees meer over InHuys", "button_link": "/pages/over-inhuys"})
new["image_with_text_kLGLNN"] = sy
new["showroom"] = {"type": "image-with-text", "settings": {"heading": "", "heading_size": "h3", "subheading": "", "container": "container-fluid", "color_scheme": "", "item_gap": 100, "item_gap_mobile": 30, "layout": "right", "image_column_size": "6", "image_overlap": False, "show_image_reverse": False, "hover_effect": False, "image_animation": "none", "image": "shopify://shop_images/Kopie_van_Schetsindeling_meubels.jpg", "link": "/pages/showroom", "second_image_offset_top": 10,
    "title": "Showroom in Purmerend", "sub_title": "Bij Kluster · Netwerk 124", "text": "<p>Een stoel kies je met je rug, niet met je ogen. In de showroom zie en voel je de stoelen, banken en stalen uit de collectie, en bekijk je het 3D-ontwerp van je eigen huis. Op afspraak, ook 's avonds.</p>", "text_size": "medium", "content_alignment": "left", "button_label": "Plan een bezoek", "button_link": "/pages/showroom", "button_style": "m-button--primary", "button_size": "", "padding_top": 50, "padding_bottom": 50, "custom_class": "", "animations": "inherit"}}
bp = copy.deepcopy(old["blog_posts_pyG6yW"]); bp.pop("disabled", None)
bp["settings"].update({"heading": "Inspiratie", "subheading": "", "description": "", "blog": "trends", "limit": 3, "column": 3, "article_show_tags": False, "button_text": "Alle artikelen", "button_link": "/blogs/trends", "show_button_on_header": True})
new["blog_posts_pyG6yW"] = bp
ap = copy.deepcopy(old["apps_6qnUth"])
ap["settings"].update({"heading": "Plan een adviesgesprek", "subheading": "Vul het formulier in; we reageren binnen twee werkdagen."})
for bid, b in ap["blocks"].items(): b["settings"].update({"text_color": "#222222", "button_background_color": "#695b4d", "button_label_color": "#FFFFFF", "links_color": "#695b4d"})
new["apps_6qnUth"] = ap
new["werkwijze"] = {"type": "inhuys-icoonblok", "blocks": {
    "stap1": {"type": "item", "settings": {"icoon": "advies", "title": "1 · Gesprek", "text": "<p>Online of in de showroom. Je vertelt, wij luisteren en kijken mee naar plattegrond en foto's.</p>"}},
    "stap2": {"type": "item", "settings": {"icoon": "maatwerk", "title": "2 · Ontwerp in 3D", "text": "<p>Plattegrond, indeling en een 3D-beeld van de ruimte, zodat je ziet hoe het wordt voordat er iets besteld is.</p>"}},
    "stap3": {"type": "item", "settings": {"icoon": "materiaal", "title": "3 · Materiaal en kleur", "text": "<p>Een moodboard met stalen van bekleding, hout, steen en verf. Alles te zien en te voelen in de showroom.</p>"}},
    "stap4": {"type": "item", "settings": {"icoon": "levering", "title": "4 · Inrichting en begeleiding", "text": "<p>Bestelling, levering en plaatsing, tot en met de laatste vaas. Maatwerk ontwerpen we zelf.</p>"}}},
    "block_order": ["stap1", "stap2", "stap3", "stap4"],
    "settings": {"subheading": "Van eerste gesprek tot laatste vaas", "heading": "Zo werken we", "kolommen": 4, "padding_top": 70, "padding_bottom": 40}}
log("templates/index.json", "Spoor C: 'Zo werken we' is nu een eigen sectie (inhuys-icoonblok) met de iconen advies, maatwerk, materiaal en levering; de grijze plaatshouders van Minimog 'icon-box' zijn weg. Teksten ongewijzigd.")
ix["sections"] = new
ix["order"] = ["1621243260e1af0c20", "werkwijze", "projecten", "collection_list_tjXYY7", "custom_content_KiFzqG", "image_with_text_kLGLNN", "showroom", "blog_posts_pyG6yW", "apps_6qnUth"]
log("templates/index.json", "Homepage in de goedgekeurde volgorde: één slide met projectbeeld en twee knoppen; werkwijze in vier stappen; projectenblok met plaatshouders; collectie in negen categorietegels gekoppeld aan de nieuwe collecties; 'Ontwerp dat past' vertaald; Sylvana in je-vorm met link naar Over InHuys; showroomblok; inspiratie (blog Trends) ingeschakeld; adviesformulier als afsluiter. Verwijderd: 'New Arrivals'-slides, 'The Coastal Edition', productbundels, merkenlijst.")
dump("templates/index.json", ix)

# ---------------- templates/product.json ----------------
pj = load_json("templates/product.json"); main = pj["sections"]["main"]
main["blocks"]["variant_picker"]["settings"]["size_title"] = "Maat"
main["blocks"]["inventory_status_wbzGXC"]["settings"].update({"backordered_text": "<p>Op bestelling</p>", "low_text": "", "normal_text": "", "outofstock_text": "<p>Tijdelijk niet leverbaar</p>"})
main["blocks"]["trust_badge_NyBMd4"]["settings"]["trust_badges_text"] = "<p>Veilig afrekenen met iDEAL, creditcard en meer</p>"
SPECS_LIQUID = """{%- assign keys = "afmetingen|zithoogte|zitdiepte|gewicht|materiaal_frame|materiaal_bekleding|afwerking|set_inhoud|onderhoud|herkomst|garantie" | split: "|" -%}
{%- assign labels = "Afmetingen (h × b × d)|Zithoogte|Zitdiepte|Gewicht|Materiaal frame|Materiaal bekleding|Kleur en afwerking|Set-inhoud|Onderhoud|Herkomst|Garantie" | split: "|" -%}
{%- assign has = false -%}
{%- for k in keys -%}{%- assign v = product.metafields.inhuys[k] -%}{%- if v != blank -%}{%- assign has = true -%}{%- endif -%}{%- endfor -%}
{%- if has -%}
<style>.inhuys-specs{margin-top:28px}.inhuys-specs h3{margin-bottom:10px}.inhuys-specs table{width:100%;border-collapse:collapse;font-size:14px}.inhuys-specs th{text-align:left;font-weight:500;padding:8px 0;border-bottom:1px solid #e4ddd3;width:46%;vertical-align:top}.inhuys-specs td{padding:8px 0;border-bottom:1px solid #e4ddd3}</style>
<div class="inhuys-specs"><h3 class="h5">Specificaties</h3><table>
{%- for k in keys -%}{%- assign v = product.metafields.inhuys[k] -%}{%- if v != blank -%}<tr><th>{{ labels[forloop.index0] }}</th><td>{{ v }}</td></tr>{%- endif -%}{%- endfor -%}
</table></div>
{%- endif -%}"""
ADVIES_LIQUID = """{%- if product.metafields.inhuys.advies != blank -%}
<style>.inhuys-advies{margin-top:24px;padding:20px 22px;background:#f4f0ea}.inhuys-advies h3{margin-bottom:8px}.inhuys-advies p:last-child{margin-bottom:0}</style>
<div class="inhuys-advies"><h3 class="h5">Advies van InHuys</h3>{{ product.metafields.inhuys.advies | metafield_tag }}</div>
{%- endif -%}"""
UITVOERINGEN_LIQUID = """{%- assign hoofd = product.metafields.inhuys.hoofdproduct.value -%}
{%- if hoofd != blank and hoofd.id != product.id and hoofd.published_at != blank and hoofd.available -%}
<style>.inhuys-uitvoeringen{margin-top:16px;font-size:14px}.inhuys-uitvoeringen h3{margin-bottom:6px}.inhuys-uitvoeringen p{margin-bottom:0}.inhuys-uitvoeringen a{text-decoration:underline}</style>
<div class="inhuys-uitvoeringen"><h3 class="h5">Andere uitvoeringen</h3><p>Onderdeel van <a href="{{ hoofd.url }}">{{ hoofd.title }}</a></p></div>
{%- endif -%}"""
UITV_GROEPEN = [
    [("bank-londen", "3-zits"), ("bank-londen-3-zits-ottoman-umber", "3-zits met ottoman"), ("bank-londen-6-zits-tan", "6-zits"), ("bank-londen-6-zits-ottoman", "6-zits met ottoman"), ("bank-londen-ottomaan", "Ottomaan"), ("bank-londen-linkerarmdeel", "Linkerarmdeel"), ("bank-londen-middendeel", "Middendeel"), ("bank-londen-rechterarmdeel", "Rechterarmdeel")],
    [("bank-new-york", "2,5-zits lounge"), ("bank-new-york-4-zits-lounge-beige", "4-zits lounge beige"), ("bank-new-york-4-zits-lounge-coco", "4-zits lounge coco"), ("bank-new-york-linkerarm", "Linkerarm"), ("bank-new-york-middendeel", "Middendeel"), ("bank-new-york-rechter-lounge", "Rechter lounge")],
    [("bank-amsterdam", "4-zits"), ("bank-amsterdam-2-5-zits", "2,5-zits"), ("bank-amsterdam-2-5-zits-ottoman", "2,5-zits met ottoman"), ("bank-amsterdam-4-zits-ottoman", "4-zits met ottoman"), ("bank-amsterdam-linksarmbank", "Linksarmbank"), ("bank-amsterdam-rechtsarmbank", "Rechtsarmbank"), ("bank-amsterdam-middendeel", "Middendeel"), ("bank-amsterdam-ottoman", "Ottoman")],
    [("cloud-kitchen-barstoel-creme", "Keukenbarkruk"), ("cloud-barstoel-creme", "Barkruk"), ("cloud-stoel-creme-set-van-2", "Eetkamerstoel")],
    [("eetkamerstoel-japandi", "Eetkamerstoel"), ("barkruk-japandi-tan-set-van-2", "Barkruk tan"), ("keukenbarkruk-japandi-set-van-2", "Keukenbarkruk okura"), ("keukenbarkruk-japandi-umber-set-van-2", "Keukenbarkruk umber")],
    [("eetkamerstoel-ritz", "Zonder armleuningen"), ("eetkamerstoel-ritz-met-armleuningen", "Met armleuningen")],
    [("bistrotafel-rond", "Eethoogte"), ("bistrotafel-rond-keuken", "Keukenhoogte"), ("bistrotafel-rond-bar", "Barhoogte")],
    [("bistrotafel-vierkant", "Eethoogte"), ("bistrotafel-vierkant-keuken", "Keukenhoogte"), ("bistrotafel-vierkant-bar", "Barhoogte")],
    [("springplek-binnen", "Jumpspot binnen"), ("jumpspot-buiten", "Jumpspot buiten"), ("hoes-jumpspot-binnen", "Hoes binnen"), ("hoes-jumpspot-buiten", "Hoes buiten")],
    [("holzrutsche-binnen", "Glijbaan binnen"), ("glijbaan-white-dolphin", "Glijbaan buiten")],
    [("octo-ketting-zwart-wit-s", "Maat S"), ("octo-ketting-black-tiger", "Maat L")],
    [("schelpentoren-standaard-wit", "Wit"), ("schelpentoren-standaard-roze", "Roze")],
    [("schelpenketting-j63", "J63"), ("schelpenketting-j69", "J69"), ("schelpenketting-j47", "J47"), ("schelpenketting-j65", "J65"), ("schelpenketting-j66", "J66"), ("schelpenketting-j37", "J37"), ("schelpenketting-h1", "H1")],
]
UITV_LIQUID_TPL = """{%- comment -%} Knoppen naar andere opstellingen en maten van hetzelfde model; kleuren blijven varianten. Alleen beschikbare, gepubliceerde producten. {%- endcomment -%}
{%- assign groepen = "@@GROEPEN@@" | split: ";" -%}
{%- assign zoek = "|" | append: product.handle | append: "=" -%}
{%- for groep in groepen -%}
  {%- if groep contains zoek -%}
    {%- assign items = groep | split: "|" -%}
    {%- capture knoppen -%}
      {%- assign n = 0 -%}
      {%- for item in items -%}
        {%- if item != blank -%}
          {%- assign dl = item | split: "=" -%}
          {%- assign h = dl[0] -%}
          {%- if h == product.handle -%}
            <span class="inhuys-uitv-knop is-actief" aria-current="true">{{ dl[1] }}</span>{%- assign n = n | plus: 1 -%}
          {%- else -%}
            {%- assign p = all_products[h] -%}
            {%- if p != blank and p.available -%}<a class="inhuys-uitv-knop" href="{{ p.url | within: collection | default: p.url }}">{{ dl[1] }}</a>{%- assign n = n | plus: 1 -%}{%- endif -%}
          {%- endif -%}
        {%- endif -%}
      {%- endfor -%}
    {%- endcapture -%}
    {%- if n > 1 -%}
<style>.inhuys-uitv{margin-top:16px;font-size:14px}.inhuys-uitv h3{margin-bottom:8px}.inhuys-uitv-rij{display:flex;flex-wrap:wrap;gap:8px}.inhuys-uitv-knop{display:inline-block;padding:6px 14px;border:1px solid #695b4d;border-radius:0;color:#695b4d;text-decoration:none;line-height:1.3}a.inhuys-uitv-knop:hover{background:#dfd5c7}.inhuys-uitv-knop.is-actief{background:#695b4d;color:#fff}</style>
<div class="inhuys-uitv"><h3 class="h5">Andere uitvoeringen</h3><div class="inhuys-uitv-rij">{{ knoppen }}</div></div>
    {%- endif -%}
    {%- break -%}
  {%- endif -%}
{%- endfor -%}"""
UITV_LIQUID = UITV_LIQUID_TPL.replace("@@GROEPEN@@", ";".join("|" + "|".join(f"{h}={l}" for h, l in g) for g in UITV_GROEPEN))
UITV_LIQUID = UITV_LIQUID.replace("{{ p.url | within: collection | default: p.url }}", "/products/{{ h }}")
main["blocks"]["short_description_inhuys"] = {"type": "short_description", "settings": {}}
main["blocks"]["specificaties_inhuys"] = {"type": "custom_liquid", "settings": {"custom_liquid": SPECS_LIQUID}}
main["blocks"]["advies_inhuys"] = {"type": "custom_liquid", "settings": {"custom_liquid": ADVIES_LIQUID}}
main["blocks"]["uitvoeringen_inhuys"] = {"type": "custom_liquid", "settings": {"custom_liquid": "{% render 'inhuys-uitvoeringen' %}\n" + UITVOERINGEN_LIQUID}}
dump("snippets/inhuys-uitvoeringen.liquid", UITV_LIQUID, as_json=False)
log("snippets/inhuys-uitvoeringen.liquid", "Nieuw: rij knoppen 'Andere uitvoeringen' voor modelgroepen met een vaste lijst {handle, label} in Liquid (geen metavelden): bank Amsterdam, bank Londen (met 3-zits en losse delen), bank New York (met losse delen), schelpentoren op standaard (wit, roze), Cloud, Japandi (eetkamerstoel, barkruk tan, keukenbarkrukken okura en umber), Ritz, bistrotafel rond en vierkant, Jumpspot met hoezen, glijbanen, octo-kettingen, schelpenkettingen. De knop van het huidige product is gevuld; de andere linken naar /products/<handle> en verschijnen alleen als all_products[handle] bestaat en beschikbaar is; de rij verschijnt bij minstens twee knoppen. Kleuren blijven varianten.")
log("templates/product.json", "Blok 'uitvoeringen_inhuys' rendert eerst snippet inhuys-uitvoeringen (modelgroepen) en daarna de bestaande 'Onderdeel van <hoofdproduct>'-regel.")
main["block_order"] = ["badge_ChqgGj", "title", "short_description_inhuys", "uitvoeringen_inhuys", "price", "variant_picker", "ai_room_preview_dygHXd", "inventory_status_wbzGXC", "buy_buttons", "shipping_VBJFtx", "trust_badge_NyBMd4", "description_d6MgGK", "specificaties_inhuys", "advies_inhuys"]
RETOUR = "Je hebt 14 dagen bedenktijd na ontvangst. Retourneren kost je € 6,95 voor een pakket en € 49 voor een meubel; maatwerk is uitgezonderd. Alle voorwaarden staan in het <a href='/policies/refund-policy'>retourbeleid</a>."
LEVERTIJD_LIQUID = """{%- assign levertijd = product.metafields.inhuys.levertijd -%}
{%- if levertijd != blank -%}
<style>.inhuys-levertijd{margin-top:16px;font-size:14px}.inhuys-levertijd p{margin:0}</style>
<div class="inhuys-levertijd"><p><strong>Levertijd:</strong> {{ levertijd }}</p></div>
{%- endif -%}"""
del main["blocks"]["shipping_VBJFtx"]
main["blocks"]["levertijd_inhuys"] = {"type": "custom_liquid", "settings": {"custom_liquid": LEVERTIJD_LIQUID}}
main["block_order"] = ["levertijd_inhuys" if b == "shipping_VBJFtx" else b for b in main["block_order"]]
log("templates/product.json", "B4: leverdatumblok ('Verwachte levering' met vaste 14 dagen en berekende datum) vervangen door blok 'levertijd_inhuys': toont 'Levertijd: <tekst>' uit het productmetaveld inhuys.levertijd en niets als dat leeg is; geen berekende datum. De rij 'Levertijd' is uit de specificatietabel gehaald om dubbel tonen te voorkomen.")
ib = pj["sections"]["icon_box_9UtNky"]; ib["settings"]["heading"] = "Waarom InHuys"
texts = [("Advies inbegrepen", "<p>Twijfel je over maat, kleur of combinatie? Plan een gratis Flitsadvies, online of in de showroom.</p>", "/pages/interieuradvies"),
         ("Levering via onze merkpartners", "<p>Bij een inrichting via InHuys zijn we bij de levering aanwezig.</p>", "/pages/veelgestelde-vragen"),
         ("Showroom in Purmerend", "<p>Kom proefzitten en voel de stalen. Op afspraak, ook 's avonds. Netwerk 124, bij Kluster.</p>", "/pages/showroom")]
for (bid, b), (t, d, l) in zip(ib["blocks"].items(), texts): b["settings"].update({"title": t, "description": d, "button_label": "Meer", "button_link": l, "link": l})
ct = pj["sections"]["collapsible_tabs_JndiBV"]; ct.pop("disabled", None); ct["settings"].update({"heading": "Veelgestelde vragen", "padding_top": 60, "padding_bottom": 40})
ct["blocks"] = {"faq_product": {"type": "liquid", "settings": {"header": "Over dit product", "custom_liquid": "{%- if product.metafields.inhuys.faq != blank -%}{{ product.metafields.inhuys.faq | metafield_tag }}{%- else -%}<p>Stel je vraag via een gratis Flitsadvies; we antwoorden binnen twee werkdagen.</p>{%- endif -%}"}},
                "faq_algemeen": {"type": "item", "settings": {"header": "Levering, retour en advies", "text_size": "h4", "content": "<p>De levertijd staat bij het product zodra die bekend is. " + RETOUR + " Meer antwoorden vind je op de pagina Veelgestelde vragen.</p>", "open": False}}}
ct["block_order"] = ["faq_product", "faq_algemeen"]
pj["sections"]["product-details-tabs"]["blocks"]["description"]["settings"]["header"] = "Omschrijving"
pj["sections"]["product-details-tabs"]["blocks"]["tab"]["settings"]["header"] = "Levering en retour"
pj["sections"]["product-details-tabs"]["blocks"]["tab"]["settings"]["content"] = "<h3>Levering & retour</h3><p>Dit item wordt geleverd via onze merkpartner. De levertijd staat bij het product zodra die bekend is. " + RETOUR + "</p>"
log("templates/product.json", "B6: tab 'Levering en retour' en FAQ 'Levering, retour en advies' gelijkgetrokken: 14 dagen bedenktijd na ontvangst, retourkosten voor de klant (pakket € 6,95, meubel € 49), maatwerk uitgezonderd, link naar /policies/refund-policy; geen 'in originele staat'; geen 'wettelijke termijn' meer zonder getal.")
pj["sections"]["recent-viewed-products"]["settings"]["heading"] = "Recent bekeken"
pj["sections"]["product-recommendations"]["settings"]["heading"] = "Anderen bekeken ook"
pj["order"] = ["breadcrumb", "main", "product-details-tabs", "collapsible_tabs_JndiBV", "product-recommendations", "icon_box_9UtNky", "recent-viewed-products"]
log("templates/product.json", "Productpagina: labels in het Nederlands ('Maat', 'Op bestelling', 'Verwachte levering', verzendtekst zonder dollars); korte omschrijving onder de titel (metaveld descriptor.short_description); specificatietabel en 'Advies van InHuys' uit de inhuys-metavelden; FAQ-sectie ingeschakeld met productvragen uit metaveld inhuys.faq; 'Why Minimog?' vervangen door drie echte beloftes; 'Recently Viewed Products' → 'Recent bekeken'.")
log("templates/product.json", "Productpagina: blok 'Andere uitvoeringen' onder de korte omschrijving; leest metaveld inhuys.hoofdproduct (product_reference) en toont 'Onderdeel van <titel>' met link, alleen als het hoofdproduct bestaat, een ander product is, gepubliceerd en beschikbaar is; anders niets. Canonical blijft ongemoeid.")
# Spoor A 23 november: variantfoto's en levertijdzin
pj["sections"]["main"]["settings"].update({"show_featured_media": False, "enable_variant_group_images": False})
log("templates/product.json", "Spoor A, variantfoto's: show_featured_media uit (de galerij springt bij het laden naar de featured_media van de gekozen variant in plaats van naar de eerste foto) en enable_variant_group_images uit (geen groepering op alt-tekst of foxecom-metaveld; de koppeling loopt via de featured_media van elke variant, ook als Orderchamp de alt-tekst terugzet).")
LEVERZIN = "{% if product.metafields.inhuys.levertijd != blank %}De levertijd staat bij het product. {% endif %}"
ct["blocks"]["faq_algemeen"] = {"type": "liquid", "settings": {"header": "Levering, retour en advies", "custom_liquid": '<div class="rte"><p>' + LEVERZIN + RETOUR + " Meer antwoorden vind je op de pagina Veelgestelde vragen.</p></div>"}}
pj["sections"]["product-details-tabs"]["blocks"]["tab"] = {"type": "liquid", "settings": {"header": "Levering en retour", "custom_liquid": '<div class="rte"><h3>Levering & retour</h3><p>Dit item wordt geleverd via onze merkpartner. ' + LEVERZIN + RETOUR + "</p></div>"}}
log("templates/product.json", "Spoor A, levertijd: de zin 'De levertijd staat bij het product zodra die bekend is' staat niet meer vast in de tab 'Levering en retour' en de FAQ. Is het metaveld inhuys.levertijd gevuld, dan staat er 'De levertijd staat bij het product.', anders niets. Tab en FAQ-blok zijn daarvoor liquid-blokken geworden.")
# ---- Spoor C (3 december 2026): koopblok, vertrouwensregel, 'Waarom InHuys' met iconen, beschrijving één keer ----
main["blocks"]["vertrouwen_inhuys"] = {"type": "custom_liquid", "settings": {"custom_liquid": "{% render 'inhuys-vertrouwen', product: product %}"}}
for _b in ("trust_badge_NyBMd4", "levertijd_inhuys", "description_d6MgGK"): main["blocks"].pop(_b, None)
main["block_order"] = ["badge_ChqgGj", "title", "price", "short_description_inhuys", "variant_picker", "uitvoeringen_inhuys", "inventory_status_wbzGXC", "buy_buttons", "vertrouwen_inhuys", "ai_room_preview_dygHXd", "specificaties_inhuys", "advies_inhuys"]
log("templates/product.json", "Spoor C: volgorde van het koopblok: titel, prijs direct onder de titel, korte omschrijving, kleurkeuze, andere uitvoeringen, voorraad, koopknop, vertrouwensregel, 'Bekijk dit product in jouw kamer' pas daarna (stond tussen kleurkeuze en koopknop), dan specificaties en advies. Zo komt de koopknop op de telefoon hoger.")
log("templates/product.json", "Spoor C: nieuw blok 'vertrouwen_inhuys' (snippet inhuys-vertrouwen: levering, retour en veilig afrekenen met icoon) direct onder de koopknop; het losse blok 'Veilig afrekenen' (trust_badge) en het losse levertijdblok zijn daarin opgegaan, want de levertijd staat nu in de regel over levering.")
log("templates/product.json", "Spoor C: het beschrijvingsblok onder de koopknop (description_d6MgGK) is verwijderd; de omschrijving staat nu één keer, in de tab 'Omschrijving' van product-details-tabs.")
pj["sections"]["icon_box_9UtNky"] = {"type": "inhuys-icoonblok", "blocks": {
    "advies": {"type": "item", "settings": {"icoon": "advies", "title": "Advies inbegrepen", "text": "<p>Twijfel je over maat, kleur of combinatie? Plan een gratis Flitsadvies, online of in de showroom.</p>", "link": "/pages/interieuradvies", "link_label": "Plan een Flitsadvies"}},
    "levering": {"type": "item", "settings": {"icoon": "levering", "title": "Levering via onze merkpartners", "text": "<p>Bij een inrichting via InHuys zijn we bij de levering aanwezig.</p>", "link": "/pages/veelgestelde-vragen", "link_label": "Lees de veelgestelde vragen"}},
    "showroom": {"type": "item", "settings": {"icoon": "showroom", "title": "Showroom in Purmerend", "text": "<p>Kom proefzitten en voel de stalen. Op afspraak, ook 's avonds. Netwerk 124, bij Kluster.</p>", "link": "/pages/showroom", "link_label": "Bekijk de showroom"}}},
    "block_order": ["advies", "levering", "showroom"],
    "settings": {"subheading": "", "heading": "Waarom InHuys", "kolommen": 3, "padding_top": 50, "padding_bottom": 40}}
log("templates/product.json", "Spoor C: 'Waarom InHuys' is nu een eigen sectie (inhuys-icoonblok) met icoon (advies, levering, showroom), titel, tekst en link; de grijze plaatshouders van Minimog 'icon-box' zijn weg. Teksten en links ongewijzigd.")
dump("templates/product.json", pj)

# ---------------- templates/page.contact.json ----------------
pc = load_json("templates/page.contact.json")
pc["sections"]["contact-form"]["settings"].update({"title": "Neem contact op", "description": "<p>Vragen over een product, de showroom of een adviesgesprek? Stuur een bericht via het formulier of via WhatsApp. We reageren binnen twee werkdagen.</p>", "show_phone": True})
pc["sections"]["main"]["blocks"] = {"showroom": {"type": "textblock", "settings": {"title": "Showroom", "content": "InHuys bij Kluster\nNetwerk 124, 1446 WR Purmerend\nOp afspraak, ook 's avonds\nInHuys is een handelsnaam van Kluster · KvK 88545857 · btw NL8680053B01"}}, "contact": {"type": "textblock", "settings": {"title": "Contact", "content": "WhatsApp: +31 6 12932148\ninfo@in-huys.nl"}}}
pc["sections"]["main"]["block_order"] = ["showroom", "contact"]
log("templates/page.contact.json", "Contactpagina: Nederlandse introductie, veld voor het telefoonnummer van de klant aan, blokken met showroomadres en contactgegevens (deze sectie is in ronde 2 en 9b vervangen door inhuys-pagina; sinds ronde 10 zonder bellen).")
dump("templates/page.contact.json", pc)

# ---------------- templates/page.collecties.json ----------------
pcol = load_json("templates/page.collecties.json")
pcol["sections"]["custom_content_eJNxbn"]["disabled"] = True
cl2 = pcol["sections"]["collection_list_YpVbzr"]
cl2["blocks"] = {f"col_{h.replace('-', '_')}": {"type": "collection_block", "settings": {"collection": h, "title": t}} for h, t in colls}
cl2["block_order"] = list(cl2["blocks"].keys())
cl2["settings"].update({"heading": "Collectie", "text_alignment": "center", "show_product_count": False})
log("templates/page.collecties.json", "Collecties-pagina: vier 'Example collection title'-tegels vervangen door de tien categoriecollecties; blok met de plaatshoudertekst 'lijst met collecties' uitgeschakeld.")
dump("templates/page.collecties.json", pcol)

# ---------------- templates/page.inspiratie.json ----------------
pi = load_json("templates/page.inspiratie.json")
pi["sections"]["blog_posts_hnM7z9"]["settings"].update({"subheading": "Inspiratie", "description": "Elke maand nieuwe tips en inzichten over verbouwen, inrichten en de keuzes die daarbij horen.", "button_text": "Meer artikelen", "blog": "trends", "button_link": "/blogs/trends"})
pi["sections"]["main"].pop("disabled", None)
pi["sections"]["image_with_text_2_bzEN9V"]["disabled"] = True
pi["sections"]["breadcrumb_4A3C6A"]["disabled"] = True
log("templates/page.inspiratie.json", "Inspiratie-pagina: paginasectie 'main' weer aan (toont paginatitel als enige h1 en de paginatekst page.content boven de artikelen; de breadcrumb zit in die sectie); hero-sectie met de letterlijke tekst '{{ page.content }}' en losse breadcrumb uitgeschakeld.")
log("templates/page.inspiratie.json", "Inspiratie-pagina: ontbrekend woord in de introzin hersteld, knop 'View More' → 'Meer artikelen', artikelen uit blog Trends.")
dump("templates/page.inspiratie.json", pi)

# ---------------- templates/page.interieuradvies.json ----------------
pa = load_json("templates/page.interieuradvies.json")
cards = pa["sections"]["custom_content_rVw6MQ"]["blocks"]
cards["text_card_with_image_UQL9Jn"]["settings"].update({"link": ANCHOR_URL, "title": "<strong>3D-interieurontwerp compleet</strong>", "text": "<p>Prijs op aanvraag; het bedrag verrekenen we bij aankoop van de inrichting via InHuys.</p><h4>Opmeting en plattegrond</h4><p>Indeling, looproutes en de plek van elk meubel.</p><h4>Ontwerp in 3D</h4><p>Je ziet hoe de ruimte wordt voordat er iets besteld is.</p><h4>Meubelvoorstel en moodboard</h4><p>Passend bij je wensen en budget, met materiaal- en kleuradvies.</p>", "button_label": "Vraag het 3D-ontwerp aan", })
cards["text_card_with_image_B87UDz"]["settings"].update({"link": ANCHOR_URL, "title": "<strong>Flitsadvies</strong>", "text": "<p>Gratis. Online of in de showroom in Purmerend, in één uur.</p><h4>Eén vraag, direct antwoord</h4><p>Stijl, materiaal, kleur of een meubel dat niet wil passen.</p><h4>2D-vloerplan als dat helpt</h4><p>Een basisplattegrond om een nieuwe indeling te zien.</p>", "button_label": "Plan een Flitsadvies"})
log("templates/page.interieuradvies.json", "Kaarten 3D-ontwerp en Flitsadvies: veld button_link (niet in schema text_card_with_image) vervangen door het bestaande veld link naar het formulier op /pages/interieuradvies.")
pa["sections"]["rich_text_rWADei"]["blocks"]["text_" + list(pa["sections"]["rich_text_rWADei"]["blocks"].keys())[0].split("_", 1)[1]] if False else None
for bid, b in pa["sections"]["rich_text_rWADei"]["blocks"].items():
    if b["type"] == "text": b["settings"]["text"] = "<h3><em>Kies de vorm die bij je vraag past</em></h3>"
for bid, b in pa["sections"]["rich_text_67JWrW"]["blocks"].items():
    if b["type"] == "button": b["settings"].update({"button_label": "Plan een gesprek", "button_link": ANCHOR})
fs = pa["sections"]["favorite_product_slider_ydVL4g"]["settings"]
fs.update({"heading": "Flitsadvies", "subheading": "Kort advies met direct resultaat", "description": "Eén vraag, één uur, online of in de showroom. Persoonlijk advies over stijl, indeling, materiaal en kleur, met als het helpt een beknopt 2D-vloerplan. Gratis.", "button_label": "Plan een Flitsadvies", "button_link": ANCHOR})
pa["sections"]["image_with_text_2_pwc7gk"]["settings"].update({"subtitle": "Flitsadvies en 3D-ontwerp · Amsterdam en omgeving"})
log("templates/page.interieuradvies.json", "Interieuradvies: dienstkaarten herschreven (3D-ontwerp met vanaf-prijs, Flitsadvies gratis), knoppen linken naar het aanvraagformulier op dezelfde pagina in plaats van naar de pagina zelf; 'Shop now' → 'Plan een Flitsadvies'. De paginatekst zelf (live) is niet gewijzigd.")
dump("templates/page.interieuradvies.json", pa)

# ---------------- layout/theme.liquid ----------------
tl = open(f"{SRC}/layout/theme.liquid", encoding="utf-8").read()
tl2 = tl.replace('<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1.0, user-scalable=0">', '<meta name="viewport" content="width=device-width, initial-scale=1">')
tl2 = tl2.replace("{% render 'theme-data' %}", "{% render 'theme-data' %}\n    {% render 'inhuys-schema' %}")
tl2 = tl2.replace('<meta name="theme-color" content="{{ settings.color_primary }}">', '<meta name="theme-color" content="{{ settings.color_primary }}">\n    {% if template contains \'cart\' or template contains \'search\' %}<meta name="robots" content="noindex">{% endif %}')
tl2 = tl2.replace("  </head>", "    {{ 'inhuys.css' | asset_url | stylesheet_tag }}\n  </head>")
tl2 = tl2.replace("  </body>", "    <template id=\"inhuys-vertrouwen-lade\">{% render 'inhuys-vertrouwen', compact: true %}</template>\n    <script src=\"{{ 'inhuys.js' | asset_url }}\" defer=\"defer\"></script>\n  </body>")
assert tl2.count("inhuys.css") == 1 and tl2.count("inhuys.js") == 1
log("layout/theme.liquid", "Spoor C: assets/inhuys.css (eigen stijl) als laatste stylesheet in de head; assets/inhuys.js (aria-labels in het Nederlands, vertrouwensregel in de winkelwagenlade) en het sjabloon voor die regel (<template id='inhuys-vertrouwen-lade'>) voor </body>.")
assert tl2.count('content="noindex"') == 1
assert tl2 != tl
log("layout/theme.liquid", "B7: noindex voor winkelwagen en zoeken (meta robots noindex als template 'cart' of 'search' bevat); zoeken en cart blijven bereikbaar, maar komen niet in de index.")
log("layout/theme.liquid", "Viewport-meta zonder zoomblokkade (toegankelijkheidsfout uit PageSpeed); snippet 'inhuys-schema' gerenderd in de head.")
dump("layout/theme.liquid", tl2, as_json=False)

# ---------------- B7: H1 op de hero van de pagina's (interieuradvies, inspiratie) ----------------
hero = open(f"{SRC}/sections/image-with-text-2.liquid", encoding="utf-8").read()
hero2, n = re.subn(r'<h2( class="m-hero__title[^>]*>\s*\{\{ section\.settings\.title \}\}\s*)</h2>', r'<h1\1</h1>', hero)
assert n == 1, n
log("sections/image-with-text-2.liquid", "B7: de titel van de hero is nu een <h1> in plaats van <h2> (zelfde klassen, dus zelfde opmaak). Dit geeft /pages/interieuradvies ('Interieuradvies') en /pages/inspiratie een H1; op beide pagina's is de 'main'-paginasectie uitgeschakeld en staat er maar één hero aan. Er is geen page.json of andere hero-gebruiker in de kopie.")
dump("sections/image-with-text-2.liquid", hero2, as_json=False)

# ---------------- B3/B5: collectiesjablonen ----------------
cj = load_json("templates/collection.json")
cj["sections"].pop("brands_list_c4BqNb", None); cj["order"] = [x for x in cj["order"] if x != "brands_list_c4BqNb"]
cj["sections"]["recent-viewed"]["settings"]["heading"] = "Recent bekeken"
log("templates/collection.json", "B3: merkenslider (sectie brands-list met mooisa, jesper-home en 28 andere kapotte links) verwijderd; B5: 'Recently Viewed Products' wordt 'Recent bekeken'.")
dump("templates/collection.json", cj)
cm = load_json("templates/collection.merk-collectie.json")
cm["sections"]["recent-viewed"]["settings"]["heading"] = "Recent bekeken"
for _sid, _sec in cm["sections"].items():
    for _bid, _b in list(_sec.get("blocks", {}).items()):
        if _b.get("settings", {}).get("title") == "SALE UP TO 25% OFF":
            del _sec["blocks"][_bid]; _sec["block_order"] = [x for x in _sec.get("block_order", []) if x != _bid]
            log("templates/collection.merk-collectie.json", "Bannerblok 'SALE UP TO 25% OFF' (banner_promotion) verwijderd.")
log("templates/collection.merk-collectie.json", "B5: 'Recently Viewed Products' wordt 'Recent bekeken'.")
dump("templates/collection.merk-collectie.json", cm)

# ---------------- B2: dubbele Organization en WebSite uit de header ----------------
hdr = open(f"{SRC}/sections/header.liquid", encoding="utf-8").read()
hdr2, n1 = re.subn(r'<script type="application/ld\+json">\s*\{\s*"@context": "http://schema.org",\s*"@type": "Organization".*?</script>\s*', '', hdr, count=1, flags=re.S)
hdr2, n2 = re.subn(r"\{% if request\.page_type == 'index' %\}\s*\{% assign potential_action_target.*?\{% endif %\}\s*", '', hdr2, count=1, flags=re.S)
assert (n1, n2) == (1, 1) and "ld+json" not in hdr2, (n1, n2)
log("sections/header.liquid", "B2: Minimog-blokken Organization (met sameAs vol lege social-links) en WebSite uit de header verwijderd; alleen snippet inhuys-schema levert nog Organization/LocalBusiness en WebSite.")
dump("sections/header.liquid", hdr2, as_json=False)

# ---------------- B5: 'Redden' in de locale ----------------
loc = open(f"{SRC}/locales/nl.json", encoding="utf-8").read()
assert loc.count('"save": "Redden"') == 1
dump("locales/nl.json", loc.replace('"save": "Redden"', '"save": "Opslaan"'), as_json=False)
log("locales/nl.json", "B5: winkelwagenlade-knop 'Redden' (letterlijke vertaling van 'Save') wordt 'Opslaan'.")

SCHEMA = """{%- comment -%} InHuys · Organization/LocalBusiness, WebSite en BreadcrumbList (fase 2) {%- endcomment -%}
{%- liquid
  assign home = shop.url
  assign crumbs = ''
  case request.page_type
    when 'product'
      assign c = collection
      if c == blank
        assign cat_handles = 'banken,stoelen,fauteuils,barkrukken,tafels,vazen,windlichten-en-kaarsenhouders,decoratie,kinderkamer' | split: ','
        for pc in product.collections
          if cat_handles contains pc.handle
            assign c = pc
            break
          endif
        endfor
      endif
      assign t_product = product.title | json
      assign u_product = '/products/' | append: product.handle
      if c != blank
        assign t_collection = c.title | json
        assign crumbs = crumbs | append: '{"@type":"ListItem","position":2,"name":' | append: t_collection | append: ',"item":"' | append: home | append: c.url | append: '"},'
        assign crumbs = crumbs | append: '{"@type":"ListItem","position":3,"name":' | append: t_product | append: ',"item":"' | append: home | append: u_product | append: '"}'
      else
        assign crumbs = crumbs | append: '{"@type":"ListItem","position":2,"name":' | append: t_product | append: ',"item":"' | append: home | append: u_product | append: '"}'
      endif
    when 'collection'
      assign t_collection = collection.title | json
      assign crumbs = crumbs | append: '{"@type":"ListItem","position":2,"name":' | append: t_collection | append: ',"item":"' | append: home | append: collection.url | append: '"}'
    when 'page'
      assign t_page = page.title | json
      assign crumbs = crumbs | append: '{"@type":"ListItem","position":2,"name":' | append: t_page | append: ',"item":"' | append: home | append: page.url | append: '"}'
    when 'article'
      assign t_blog = blog.title | json
      assign t_article = article.title | json
      assign crumbs = crumbs | append: '{"@type":"ListItem","position":2,"name":' | append: t_blog | append: ',"item":"' | append: home | append: blog.url | append: '"},'
      assign crumbs = crumbs | append: '{"@type":"ListItem","position":3,"name":' | append: t_article | append: ',"item":"' | append: home | append: article.url | append: '"}'
  endcase
-%}
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": ["Organization", "LocalBusiness"],
      "@id": "{{ home }}/#organization",
      "name": "InHuys",
      "legalName": "Kluster",
      "alternateName": ["In-Huys", "In Huys", "InHuys · ontwerp, advies en inrichting"],
      "vatID": "NL8680053B01",
      "identifier": {"@type": "PropertyValue", "propertyID": "KvK", "value": "88545857"},
      "description": "Interieurstyling, 3D-interieurontwerp en inrichting voor verbouwingen in Amsterdam en omgeving. Showroom in Purmerend.",
      "url": "{{ home }}",
      "logo": "{{ 'Logo_InHuys.png' | file_url }}",
      "image": "{{ 'Logo_InHuys.png' | file_url }}",
      "email": "info@in-huys.nl",
      "address": {"@type": "PostalAddress", "streetAddress": "Netwerk 124", "postalCode": "1446 WR", "addressLocality": "Purmerend", "addressRegion": "Noord-Holland", "addressCountry": "NL"},
      "areaServed": [{"@type": "City", "name": "Amsterdam"}, {"@type": "City", "name": "Purmerend"}, {"@type": "AdministrativeArea", "name": "Noord-Holland"}],
      "priceRange": "€€€",
      "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "21:00", "description": "Alleen op afspraak, ook 's avonds; zaterdag in overleg"}
    },
    {
      "@type": "WebSite",
      "@id": "{{ home }}/#website",
      "url": "{{ home }}",
      "name": "InHuys",
      "publisher": {"@id": "{{ home }}/#organization"},
      "inLanguage": "nl",
      "potentialAction": {"@type": "SearchAction", "target": "{{ home }}/search?q={search_term_string}", "query-input": "required name=search_term_string"}
    }{%- if crumbs != blank -%},
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": "{{ home }}"},
        {{ crumbs }}
      ]
    }{%- endif -%}
  ]
}
</script>
"""
log("snippets/inhuys-schema.liquid", "B1: breadcrumb-JSON geldig gemaakt: de titels gaan eerst door de json-filter in een eigen variabele (t_product, t_collection, t_page, t_blog, t_article) en worden daarna aan de string toegevoegd; product-URL in de kruimel is altijd /products/<handle>. Geldt voor product, collectie, pagina en artikel.")
log("snippets/inhuys-schema.liquid", "B2: een Organization-blok (type Organization + LocalBusiness) en een WebSite-blok; geen sameAs, want er zijn nog geen echte profielen (toevoegen zodra die er zijn).")
log("snippets/inhuys-schema.liquid", "Nieuw: LocalBusiness-markup (naam, tagline als alternateName, adres showroom, werkgebied; sinds ronde 10 zonder telephone), WebSite met SearchAction en BreadcrumbList voor product-, collectie-, pagina- en artikelpagina's.")
dump("snippets/inhuys-schema.liquid", SCHEMA, as_json=False)

# broodkruimel: categoriecollectie in plaats van eerste (modelcollectie)
bc = open(f"{SRC}/snippets/breadcrumb.liquid", encoding="utf-8").read()
bc_old = """    assign current_collection = null
    if collection
      assign current_collection = collection
    elsif product and product.collections.size > 0
      assign current_collection = product.collections.first
    endif
"""
bc_new = """    assign current_collection = null
    if collection
      assign current_collection = collection
    elsif product and product.collections.size > 0
      assign cat_handles = 'banken,stoelen,fauteuils,barkrukken,tafels,vazen,windlichten-en-kaarsenhouders,decoratie,kinderkamer' | split: ','
      for pc in product.collections
        if cat_handles contains pc.handle
          assign current_collection = pc
          break
        endif
      endfor
    endif
"""
assert bc.count(bc_old) == 1
dump("snippets/breadcrumb.liquid", bc.replace(bc_old, bc_new), as_json=False)
log("snippets/breadcrumb.liquid", "Broodkruimel op productpagina: collectie uit de URL, anders de eerste collectie van het product met een handle uit banken, stoelen, fauteuils, barkrukken, tafels, vazen, windlichten-en-kaarsenhouders, decoratie, kinderkamer; anders alleen Home > (merk) > productnaam. Geen modelcollecties (rocking, whale, cloud, luna) meer.")
log("snippets/inhuys-schema.liquid", "BreadcrumbList op productpagina: zelfde keuze als de zichtbare broodkruimel (URL-collectie, anders eerste categoriecollectie, anders Home > productnaam).")

# ---------------- Spoor A 23 november ----------------
# slider: h1 voor de eerste slide op de homepage
sl_src = open(f"{SRC}/sections/slider.liquid", encoding="utf-8").read()
h2_old = '<h2 class="m-richtext__title m-slide__title m:text-{{ text_color }} {{ heading_text_size }}">\n                          {{ block.settings.title }}\n                        </h2>'
assert sl_src.count(h2_old) == 1
h2_new = "{%- assign slide_h = 'h2' -%}{%- if template.name == 'index' and forloop.first -%}{%- assign slide_h = 'h1' -%}{%- endif -%}\n                        <{{ slide_h }} class=\"m-richtext__title m-slide__title m:text-{{ text_color }} {{ heading_text_size }}\">\n                          {{ block.settings.title }}\n                        </{{ slide_h }}>"
log("sections/slider.liquid", "Spoor A: de titel van de eerste slide is op de homepage een <h1> (elders blijft het <h2>); de homepage had geen h1.")
dump("sections/slider.liquid", sl_src.replace(h2_old, h2_new), as_json=False)

# collection-card: tegel valt terug op collectiebeeld
cc_src = open(f"{SRC}/snippets/collection-card.liquid", encoding="utf-8").read()
cc_old = "{%- liquid\n  assign aspect_ratio = image.aspect_ratio\n"
assert cc_src.count(cc_old) == 1
cc_new = "{%- liquid\n  if image == blank\n    assign image = collection.image\n  endif\n  if image == blank\n    assign image = collection.products.first.featured_image\n  endif\n  assign aspect_ratio = image.aspect_ratio\n"
log("snippets/collection-card.liquid", "Spoor A: een collectietegel zonder eigen beeld toont het collectiebeeld, en anders de hoofdfoto van het eerste product in de collectie, in plaats van de grijze plaatshouder. Het aria-label 'collection' is 'collectie'. De homepagetegels (collection-list) hadden alleen een eigen tegelbeeld en toonden daarom altijd de plaatshouder; ook de kaarten op /collections en de collectiepagina profiteren ervan.")
cc_out = cc_src.replace(cc_old, cc_new).replace('default: "collection"  }}', 'default: "collectie"  }}')
assert cc_out.count('default: "collectie"  }}') == 4
cc_out = cc_out.replace("<h3 class=\"m-collection-card__title", "<{{ kt }} class=\"m-collection-card__title").replace("</h3>", "</{{ kt }}>")
assert cc_out.count("{{ kt }}") == 8
cc_out = "{%- assign kt = 'h3' -%}{%- if template.name == 'list-collections' -%}{%- assign kt = 'h2' -%}{%- endif -%}\n" + cc_out
log("snippets/collection-card.liquid", "Ronde 2 (F): op de hub /collections staat de tegeltitel op h2 (direct onder de h1); op de homepage en op /pages/collecties blijft h3 onder de h2 'Collectie'.")
dump("snippets/collection-card.liquid", cc_out, as_json=False)

# header-logo: het logo is geen h1 meer (de homepage krijgt de h1 van de hero)
hl = open(f"{SRC}/snippets/header-logo.liquid", encoding="utf-8").read()
hl_open = "{% if request.page_type == 'index' and is_in_search != true %}\n<h1 class=\"{{ class | strip_newlines }}\">\n{% else %}\n<div class=\"{{ class | strip_newlines }}\">\n{% endif %}"
hl_close = "{% if request.page_type == 'index' and is_in_search != true %}\n</h1>\n{% else %}\n</div>\n{% endif %}"
assert hl.count(hl_open) == 1 and hl.count(hl_close) == 1
log("snippets/header-logo.liquid", "Spoor A: het logo staat op de homepage niet langer in een <h1> maar in een <div> (alleen met een afbeelding als inhoud, dus een h1 zonder tekst); de homepage heeft nu precies een h1: de titel van de hero.")
dump("snippets/header-logo.liquid", hl.replace(hl_open, '<div class="{{ class | strip_newlines }}">').replace(hl_close, "</div>"), as_json=False)

# /collections
lc = load_json("templates/list-collections.json")
lcs = lc["sections"]["main"]["settings"]
lcs.update({"title": "Collectie", "description": "<p>Van banken en stoelen tot vazen en kinderkamer. Kies een categorie en bekijk wat InHuys voor je heeft geselecteerd. Weet je niet waar je moet beginnen? Plan een adviesgesprek.</p>", "display_type": "selected", "show_product_count": False, "count_inline_title": False})
lc["sections"]["main"]["blocks"] = {f"col_{h.replace('-', '_')}": {"type": "collection_item", "settings": {"collection": h}} for h, t in colls}
lc["sections"]["main"]["block_order"] = list(lc["sections"]["main"]["blocks"].keys())
log("templates/list-collections.json", "Spoor A: /collections heeft kop 'Collectie' en een Nederlandse intro (de demotekst over garderobe is weg) en toont alleen de negen categoriecollecties (banken, stoelen, fauteuils, barkrukken, tafels, vazen, windlichten-en-kaarsenhouders, decoratie, kinderkamer) in plaats van alle collecties, zonder aantal producten.")
dump("templates/list-collections.json", lc)

# winkelwagen: 'Recently Viewed Products'
ct_ = load_json("templates/cart.json")
ct_["sections"]["recent-viewed-products"]["settings"]["heading"] = "Recent bekeken"
log("templates/cart.json", "Spoor A: koptekst van 'Recently Viewed Products' op de winkelwagenpagina wordt 'Recent bekeken' (de sectie nam de Engelse standaardtekst uit het schema over).")
dump("templates/cart.json", ct_)

# blog
bj = load_json("templates/blog.json")
for _sid, _sec in bj["sections"].items():
    st = _sec.get("settings", {})
    if st.get("heading") == "Blog posts": st["heading"] = "Inspiratie"
    if st.get("button_text") == "View More": st["button_text"] = "Meer artikelen"
    for _b in _sec.get("blocks", {}).values():
        _t = _b.get("settings", {}).get("title")
        if _t in ("Categories", "Recent Post", "Tags"): _b["settings"]["title"] = {"Categories": "Categorieën", "Recent Post": "Recente artikelen", "Tags": "Tags"}[_t]
log("templates/blog.json", "Spoor A: blogoverzicht: kop 'Blog posts' wordt 'Inspiratie', knop 'View More' wordt 'Meer artikelen' en de zijbalkkoppen 'Categories' en 'Recent Post' worden 'Categorieën' en 'Recente artikelen'.")
if "blog_posts_eQ4Wtg" in bj["sections"]:
    bj["sections"]["blog_posts_eQ4Wtg"]["disabled"] = True
    log("templates/blog.json", "Spoor C: de tweede sectie 'blog_posts_eQ4Wtg' (blog-posts met blog leeg) uitgezet: ze toonde vier demo-artikelkaarten ('MINIMOG', 'De titel van je bericht', 'Je winkel heeft nog geen blogposts'). Het artikeloverzicht staat in de hoofdsectie.")
dump("templates/blog.json", bj)

# cookiebanner op mobiel compacter
cb = open(f"{SRC}/snippets/cookie-banner.liquid", encoding="utf-8").read()
cb_css = "{{ 'cookie-banner.css' | asset_url | stylesheet_tag }}\n<style>\n@media (max-width: 767px) {\n  .m-cookie-banner { font-size: 13px; line-height: 1.4; }\n  .m-cookie-banner--bottom { padding: 0.75rem 1rem; }\n  .m-cookie-banner--bottom .m-cookie-banner__message { margin-bottom: 0.5rem; }\n  .m-cookie-banner__learn-more { padding: 0; }\n  .m-cookie-banner__buttons { width: 100%; }\n  .m-cookie-banner__buttons > button { flex: 1 1 0; font-size: 13px; padding: 0.5em 0.6em; }\n}\n</style>"
cb_old = "{{ 'cookie-banner.css' | asset_url | stylesheet_tag }}"
assert cb.count(cb_old) == 1
log("snippets/cookie-banner.liquid", "Spoor A: cookiebanner op mobiel compacter: kleinere tekst (13 px), minder vulling, de twee knoppen naast elkaar over de volle breedte.")
dump("snippets/cookie-banner.liquid", cb.replace(cb_old, cb_css), as_json=False)

# locale: u-vorm, Engels en vertaalfouten
loc_txt = open(f"{OUT}/locales/nl.json", encoding="utf-8").read()
_m = re.match(r"^(/\*.*?\*/\s*)?(.*)$", loc_txt, flags=re.S)
loc_head, loc_obj = (_m.group(1) or ""), json.loads(_m.group(2))
def _set(path, val):
    d = loc_obj
    for k in path.split(".")[:-1]: d = d[k]
    assert path.split(".")[-1] in d, path
    d[path.split(".")[-1]] = val
LOC = {
 "customer.register.title": "Account aanmaken",
 "customer.account.dashboard": "Overzicht",
 "customer.register.description": "Maak een account aan om je bestellingen en gegevens op één plek te zien.",
 "customer.recover_password.subtext": "We sturen je een e-mail om je wachtwoord opnieuw in te stellen.",
 "homepage.onboarding.blog_tag": "InHuys",
 "products.product.volume_pricing.each": "{{ money }}/st",
 "products.product.volume_pricing.each_html": "{{ money }}/st",
 "general.notifications.required_field": "Vul alle verplichte velden in (*) voordat je het product aan de winkelwagen toevoegt.",
 "sections.quick_order_list.remove_all_items_confirmation": "Alle {{ quantity }} items uit je winkelwagen verwijderen?",
 "cart.general.gift_wrapping_html": "Voor {{ price }} verpakken we de producten in deze bestelling.",
 "cart.general.cart_error": "Er is een fout opgetreden bij het bijwerken van je winkelwagen. Probeer het opnieuw.",
 "products.product.xr_button": "Bekijk in je ruimte",
 "products.product.xr_button_label": "Bekijk in je ruimte, laadt het product in een augmented reality-venster",
 "products.product.select_variant": "Kies een variant voordat je het product aan de winkelwagen toevoegt.",
 "products.product.inventory_low_quantity_html": "Nog maar <span class =\"m-product-inventory__quantity\"> {{ quantity }} </span> beschikbaar",
 "products.product.quantity_in_cart_html": "<span class =\"quantity-cart\"> {{ quantity }} </span> in je winkelwagen",
 "products.product.zoom_in": "Inzoomen",
 "products.product.product_quantity": "Aantal",
 "general.accessibility.close": "Sluiten",
 "sections.video.play": "Afspelen",
 "layout.back": "Terug",
 "cart.general.checkout": "Afrekenen",
 "products.product.add_to_cart": "In winkelwagen",
 "products.product.include_taxes": "Inclusief btw.",
 "general.breadcrumbs.home": "Home",
 # ronde 8 (H run 5, punt 1): 404-pagina
 "general.404.title": "Pagina niet gevonden",
 "general.404.subtext": "Deze pagina bestaat niet of is verhuisd. Ga verder vanaf de homepage of zoek wat je nodig hebt.",
 "general.404.button": "Naar de homepage",
 # ronde 9a (oogronde 2, 16, 17): één melding bij geen voorraad; 'Kortingscode'; regel onder het subtotaal
 "products.product.out_of_stock": "Tijdelijk niet leverbaar",
 "cart.general.drawer_coupon": "Kortingscode",
 "cart.general.taxes_included_but_shipping_at_checkout": "Inclusief btw. Verzendkosten berekenen we bij het afrekenen.",
 "cart.general.taxes_included_and_shipping_policy_html": "Inclusief btw. <a href=\"{{ link }}\">Verzendkosten</a> berekenen we bij het afrekenen.",
 # ronde 9b (oogronde 4, 21, 22)
 "general.search.popular_searches": "Populaire zoekopdrachten",
 "general.search.results_with_count.one": "{{ count }} resultaat voor \"{{ terms }}\"",
 "general.search.results_with_count.other": "{{ count }} resultaten voor \"{{ terms }}\"",
 "general.search.no_results": "Geen resultaten voor",
 "general.search.no_results_html": "Probeer een andere zoekterm of bekijk de <a href=\"/collections\">collectie</a>.",
 "contact.form.send": "Verstuur bericht",
 "contact.form.post_success": "Bedankt voor je bericht. We reageren binnen twee werkdagen.",
 "customer.account.title": "Mijn account",
 "customer.account.page_title": "Account",
 "customer.login.title": "Inloggen",
 "layout.customer.account": "Account",
 "layout.customer.log_in": "Inloggen",
 # ronde 10 (H run 6, punt 1; niet bellen): knop op de productkaart, snelle weergave, veld in het contactformulier
 "products.product.quick_add": "In winkelwagen",
 "products.product.select_options": "Kies opties",
 "products.product.quick_view": "Snel bekijken",
 "contact.form.phone": "Telefoonnummer (optioneel, voor WhatsApp)",
}
for _k, _v in LOC.items(): _set(_k, _v)
log("locales/nl.json", "Spoor A: u-vorm vervangen door je-vorm en Engelse of foute vertalingen hersteld: 'Register' (nu 'Account aanmaken'), 'Dashboard' ('Overzicht'), demotekst over 'uitverkoop en nieuwkomers' bij registreren, 'Links' voor 'nog beschikbaar', 'in kar', 'In zoomen', 'Product kwantiteit', '/ea' ('/st'), 'Dichtbij' ('Sluiten'), 'Toneelstuk' ('Afspelen'), 'Rug' ('Terug'), 'uw' en 'u' in meldingen, XR-knop en winkelwagenteksten.")
log("locales/nl.json", "Spoor C: knop in de winkelwagenlade en op de winkelwagenpagina 'Uitchecken' wordt 'Afrekenen' (cart.general.checkout).")
log("locales/nl.json", "Spoor C ronde 2: 'Voeg toe aan winkelkar' wordt 'In winkelwagen' (products.product.add_to_cart, geldt voor pagina, vaste balk, kaart en lade), 'Inclusief belasting' wordt 'Inclusief btw' (prijsregel en winkelwagen), kruimelpad 'Thuis' wordt 'Home'.")
dump("locales/nl.json", loc_head + json.dumps(loc_obj, ensure_ascii=False, indent=2) + "\n", as_json=False)

# ---------------- kleurnamen (24 november): machinevertaalde optienamen en -waarden tonen vertaald ----------------
# De gegevens in Shopify/Orderchamp blijven zoals ze zijn; het thema vertaalt alleen de getoonde tekst.
# Waarde die naar formulier of server gaat (input value, data-value, data-option-name, variant-id) blijft de originele naam.
# Checkout, orderbevestiging en e-mails lezen de Shopify-gegevens en zijn niet via het thema te vertalen.
_K = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "orderchamp", "kleurnamen.json"), encoding="utf-8"))
# Ronde 11 (23 december): de vergelijking is ongevoelig voor hoofdletters. Orderchamp levert dezelfde naam in wisselende
# schrijfwijze ('size', 'Size', 'SIZE'); de sleutels gaan in kleine letters de tabel in en de snippet vergelijkt de naam in kleine letters.
_tabel = {}
for _sec in ("waarden", "opties"):
    for _k2, _v2 in _K[_sec].items():
        _k2 = _k2.lower().strip()
        assert _tabel.get(_k2, _v2) == _v2, f"sleutel {_k2!r} dubbel (in kleine letters) met ander resultaat"
        _tabel[_k2] = _v2
def _lq(t):  # Liquid kent geen escapes in tekenreeksen: kies de aanhalingstekens die niet in de tekst voorkomen
    assert "%}" not in t and "{{" not in t, t
    if "'" not in t: return "'" + t + "'"
    assert '"' not in t, f"naam met beide soorten aanhalingstekens: {t!r}"
    return '"' + t + '"'
_kn = ["{%- comment -%}Gegenereerd door tools/theme_build.py uit data/orderchamp/kleurnamen.json. Gebruik: render 'inhuys-kleurnaam' met naam: x. De vergelijking is ongevoelig voor hoofdletters (sleutels in kleine letters). Onbekende naam blijft ongewijzigd. Alleen voor getoonde tekst, nooit voor de waarde die naar het formulier gaat.{%- endcomment -%}",
       "{%- assign naam_tekst = naam | append: '' -%}", "{%- assign naam_klein = naam_tekst | downcase | strip -%}", "{%- case naam_klein -%}"]
for _k2, _v2 in _tabel.items():
    _kn.append("  {%- when " + _lq(_k2) + " -%}" + _v2)
_kn += ["  {%- else -%}{{- naam_tekst -}}", "{%- endcase -%}", ""]
dump("snippets/inhuys-kleurnaam.liquid", "\n".join(_kn), as_json=False)
log("snippets/inhuys-kleurnaam.liquid", f"Nieuw (24 november): vertaaltabel voor machinevertaalde kleur- en optienamen ({len(_K['waarden'])} waarden, {len(_K['opties'])} optienamen) als case/when, gegenereerd uit data/orderchamp/kleurnamen.json. {{% render 'inhuys-kleurnaam', naam: x %}} geeft de vertaling, een onbekende naam blijft ongewijzigd.")
log("snippets/inhuys-kleurnaam.liquid", f"Ronde 11 (23 december): de vergelijking is ongevoelig voor hoofdletters ({len(_tabel)} sleutels in kleine letters, de naam gaat door downcase en strip). Reden: de optie heet bij zeven producten 'Size' met hoofdletter en de tabel kende alleen 'size', waardoor 'Size:' boven de maatknoppen, in de lade en op /cart stond. Geldt voor optienamen en optiewaarden.")
dump("snippets/inhuys-variantnaam.liquid", "{%- comment -%}Gegenereerd door tools/theme_build.py. Vervangt variant.title in getoonde tekst: de optiewaarden van de variant, elk vertaald via inhuys-kleurnaam, met ' / ' ertussen.{%- endcomment -%}\n{%- for optie_waarde in variant.options -%}{%- unless forloop.first %} / {% endunless -%}{%- render 'inhuys-kleurnaam', naam: optie_waarde -%}{%- endfor -%}\n", as_json=False)
log("snippets/inhuys-variantnaam.liquid", "Nieuw: variantnaam opgebouwd uit de vertaalde optiewaarden met ' / ' (vervanger van variant.title in getoonde tekst).")

def _patch(rel, pairs):
    t = open(f"{SRC}/{rel}", encoding="utf-8").read()
    for old, new, n in pairs:
        assert t.count(old) == n, f"{rel}: {old!r} komt {t.count(old)}x voor, verwacht {n}x"
        t = t.replace(old, new)
    dump(rel, t, as_json=False)
_R = "{%- render 'inhuys-kleurnaam', naam: "
_patch("snippets/product-variant-picker.liquid", [
    ('<span class="option-label--title">{{ option_label }}:</span>', '<span class="option-label--title">' + _R + 'option_label -%}:</span>', 1),
    ('<span class="option-label--selected">{{ option.selected_value }}</span>', '<span class="option-label--selected">' + _R + 'option.selected_value -%}</span>', 1)])
log("snippets/product-variant-picker.liquid", "Kleurnamen: label (bijv. 'color:' wordt 'Kleur:') en gekozen waarde in de variantkiezer gaan door inhuys-kleurnaam; data-option-name en data-selected-value (voor de variantlogica) blijven origineel.")
_patch("snippets/product-variant-options.liquid", [
    ("{{ value -}}\n          {{ label_unavailable }}", "{% render 'inhuys-kleurnaam', naam: value -%}\n          {{ label_unavailable }}", 1),
    ("{{- value -}}", _R + "value -%}", 7),
    ('<span class="m:visually-hidden">{{ value | escape }}</span>', "{%- capture kleurnaam_getoond -%}{% render 'inhuys-kleurnaam', naam: value %}{%- endcapture -%}\n          <span class=\"m:visually-hidden\">{{ kleurnaam_getoond | escape }}</span>", 1),
    ('  {%- capture label_unavailable -%}\n    <span class="m:visually-hidden label-unavailable">', '  {%- capture label_unavailable -%}\n    {%- if option_disabled -%}<span class="m:visually-hidden label-unavailable">', 1),
    ("    </span>\n  {%- endcapture -%}\n\n  {%- capture input_dataset -%}", "    </span>{%- endif -%}\n  {%- endcapture -%}\n\n  {%- capture input_dataset -%}", 1)])
log("snippets/product-variant-options.liquid", "Spoor C: de verborgen tekst 'Variant uitverkocht of niet beschikbaar' staat alleen nog bij een kleur of optie die echt niet beschikbaar is (stond in elke tegel, ook bij beschikbare kleuren, en las een schermlezer overal 'uitverkocht' voor); in inhuys.css krijgt die tekst geen hoofdletters meer (text-transform: none).")
log("snippets/product-variant-options.liquid", "Kleurnamen: knoptekst, swatch-label, tooltip, dropdown-optie en verborgen hulptekst tonen de vertaalde waarde; value=, data-value= en id's (variantkeuze) blijven origineel.")
_patch("snippets/swatch-input.liquid", [("{{- value -}}", _R + "value -%}", 1)])
log("snippets/swatch-input.liquid", "Kleurnamen: tooltiptekst van de swatch vertaald; input value blijft origineel.")
_patch("snippets/sticky-atc.liquid", [("{{ variant.title }} - {{ variant.price | money }}", "{% render 'inhuys-variantnaam', variant: variant %} - {{ variant.price | money }}", 1)])
log("snippets/sticky-atc.liquid", "Kleurnamen: de varianten in de sticky-balk (en daarmee de quick view-variant) tonen de vertaalde variantnaam; option value blijft het variant-id.")
_patch("snippets/cart-line-item.liquid", [("<span class=\"m:font-medium\">{{ option.name }}</span>: {{ option.value }}", "<span class=\"m:font-medium\">{% render 'inhuys-kleurnaam', naam: option.name %}</span>: {% render 'inhuys-kleurnaam', naam: option.value %}", 1)])
log("snippets/cart-line-item.liquid", "Kleurnamen: optienaam en -waarde op de winkelwagenpagina vertaald.")
_patch("snippets/cart-drawer-item.liquid", [("{{- option.name -}}", _R + "option.name -%}", 1), ("{{- option.value -}}", _R + "option.value -%}", 1)])
log("snippets/cart-drawer-item.liquid", "Kleurnamen: optienaam en -waarde in de winkelwagenlade vertaald.")

_patch("snippets/product-card-option.liquid", [
    ("{{- value -}}", _R + "value -%}", 9),
    ('<span class="m:visually-hidden">{{ value | escape }}</span>', "{%- capture kleurnaam_getoond -%}{% render 'inhuys-kleurnaam', naam: value %}{%- endcapture -%}<span class=\"m:visually-hidden\">{{ kleurnaam_getoond | escape }}</span>", 1)])
log("snippets/product-card-option.liquid", "Kleurnamen: de kleurswatches in productkaarten (o.a. 'Recent bekeken' op product- en winkelwagenpagina) tonen de vertaalde naam in label en tooltip; data-value (voor de swatch-JS) blijft origineel.")

# ---------------- Spoor C: eigen onderdelen en stijl (bron: thema/onderdelen/<naam>/) ----------------
_OND = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "thema", "onderdelen")
def _bron(*p): return open(os.path.join(_OND, *p), encoding="utf-8").read()
dump("snippets/inhuys-icoon.liquid", _bron("inhuys-icoon", "inhuys-icoon.liquid"), as_json=False)
log("snippets/inhuys-icoon.liquid", "Nieuw (spoor D, ingebouwd door C): 23 lijniconen in huisstijl, aanroep {% render 'inhuys-icoon', naam: 'levering', maat: 24 %}.")
dump("snippets/inhuys-vertrouwen.liquid", _bron("inhuys-vertrouwen", "inhuys-vertrouwen.liquid"), as_json=False)
log("snippets/inhuys-vertrouwen.liquid", "Nieuw (spoor C): vertrouwensregel met drie regels (levering, retour, veilig afrekenen) met icoon; op de productpagina onder de koopknop en in de winkelwagenlade (compact).")
dump("sections/inhuys-icoonblok.liquid", _bron("inhuys-icoonblok", "inhuys-icoonblok.liquid"), as_json=False)
log("sections/inhuys-icoonblok.liquid", "Nieuw (spoor C): iconenblok met titel en tekst per onderdeel, voor 'Zo werken we' (homepage) en 'Waarom InHuys' (productpagina).")
dump("assets/inhuys.js", _bron("inhuys-js", "inhuys.js"), as_json=False)
log("assets/inhuys.js", "Nieuw (spoor C): Engelse aria-labels van Minimog in het Nederlands; vertrouwensregel in de winkelwagenlade.")
import urllib.parse
_css = _bron("inhuys-css", "inhuys.css")
for _naam, _sel in (("email", 'a[href^="mailto:"]'), ("whatsapp", 'a[href*="wa.me"]'), ("plaats", 'a[href*="google.com/maps"]')):
    _svg = open(os.path.join(_OND, "inhuys-icoon", "svg", _naam + ".svg"), encoding="utf-8").read().replace("currentColor", "#000").replace(' width="24" height="24"', "").strip()
    _uri = "url(\"data:image/svg+xml," + urllib.parse.quote(_svg, safe="/:=,;()' ") + "\")"
    _css += f"body .m-footer .rte ul {_sel}::before {{ --ih-m: {_uri}; -webkit-mask-image: var(--ih-m); mask-image: var(--ih-m); }}\n"
_kop = "/* inhuys.css (InHuys, spoor C): bron thema/onderdelen/inhuys-css/inhuys.css, gebouwd door tools/theme_build.py (verkleind). */\n"
_min = re.sub(r"/\*.*?\*/", "", _css, flags=re.S)
_min = re.sub(r"\s+", " ", _min)
_min = re.sub(r" ?([{};,>]) ?", r"\1", _min).replace(";}", "}").replace(": ", ":").strip()
_min = re.sub(r"\}", "}\n", _min)
dump("assets/inhuys.css", _kop + _min + "\n", as_json=False)
log("assets/inhuys.css", "Nieuw (spoor C): eigen stijl: tikdoelen van 44 px, kleine tekst naar 14 px, contrast, koopblok en koopbalk op de telefoon, vertrouwensregel, iconenblok, voet, productkaart (alleen hart op de telefoon), onderbalk met tekstlabels, tooltip op desktop.")
_scroll = open(f"{SRC}/snippets/scroll-top-button.liquid", encoding="utf-8").read()
assert _scroll.count('aria-label="Scroll to Top"') == 1
dump("snippets/scroll-top-button.liquid", _scroll.replace('aria-label="Scroll to Top"', 'aria-label="Terug naar boven"'), as_json=False)
log("snippets/scroll-top-button.liquid", "Spoor C: aria-label 'Scroll to Top' wordt 'Terug naar boven'.")

# ---------------- Spoor C · ronde 2 (3 december 2026) ----------------
def _out(rel): return open(f"{OUT}/{rel}", encoding="utf-8").read()
def _patch_out(rel, pairs):
    s = _out(rel)
    for old_, new_, n_ in pairs:
        assert s.count(old_) == n_, f"{rel}: {old_!r} komt {s.count(old_)}x voor, verwacht {n_}x"
        s = s.replace(old_, new_)
    dump(rel, s, as_json=False)

colls11 = colls + [("verlichting", "Verlichting"), ("kunstplanten", "Kunstplanten")]
# --- nieuwe onderdelen uit thema/onderdelen
dump("snippets/inhuys-categorie.liquid", _bron("inhuys-categorie", "inhuys-categorie.liquid"), as_json=False)
log("snippets/inhuys-categorie.liquid", "Nieuw (ronde 2): handle van de hoofdcollectie bij het producttype (tabel A-structuur punt 9, twaalf typen); gebruikt door het kruimelpad en de BreadcrumbList.")
dump("sections/inhuys-pagina.liquid", _bron("inhuys-pagina", "inhuys-pagina.liquid"), as_json=False)
log("sections/inhuys-pagina.liquid", "Nieuw (ronde 2): rustige leespagina voor gewone pagina's: kruimelpad, één h1, optioneel beeld 3:2, tekst in leesbreedte, optioneel contactgegevens met iconen en plek voor een Shopify Forms-blok (app-blok) met tot dan een verwijzing naar e-mail.")
dump("sections/inhuys-artikel.liquid", _bron("inhuys-artikel", "inhuys-artikel.liquid"), as_json=False)
log("sections/inhuys-artikel.liquid", "Nieuw (ronde 2): artikelpagina met kruimelpad, beeld liggend 3:2 (object-fit cover), h1, datum, tekst in leesbreedte en 'Meer inspiratie'; vervangt sections/article.liquid van Minimog (dat een eigen Article-markup zonder dateModified meegaf).")
dump("snippets/inhuys-schema.liquid", _bron("inhuys-schema", "inhuys-schema.liquid"), as_json=False)
log("snippets/inhuys-schema.liquid", "Ronde 2: openingstijden en priceRange eruit (geen bevestigd feit); BreadcrumbList ook op blog en artikel (blog 'trends' heet Inspiratie) en op producten via het producttype; eigen Product-markup (name per offer, gtin als tekst, itemCondition, tot 6 beelden, korte description zonder aan elkaar geplakte koppen, hasMerchantReturnPolicy 14 dagen met kosten voor de klant, geen aggregateRating); FAQPage uit metaveld inhuys.faq en uit de pagina veelgestelde-vragen (vragen als h3); Article met dateModified en https.")

# --- page-templates
dump("templates/page.json", {"sections": {"main": {"type": "inhuys-pagina", "settings": {}}}, "order": ["main"]})
log("templates/page.json", "Ronde 2: gewone pagina's (Werkwijze, Showroom, Over InHuys, Projecten, Veelgestelde vragen) gebruiken de leespagina inhuys-pagina met kruimelpad in plaats van Minimog 'page' met losse breadcrumb-sectie.")
pc2 = load_json("templates/page.contact.json") if False else json.loads(_out("templates/page.contact.json"))
pc2["sections"] = {"main": {"type": "inhuys-pagina", "settings": {"toon_contact": True}}, "contact-form": pc2["sections"]["contact-form"]}
pc2["order"] = ["main", "contact-form"]
dump("templates/page.contact.json", pc2)
log("templates/page.contact.json", "Ronde 2: de contactpagina toont nu de tekst van de pagina (stond alleen in Shopify), daarna e-mail, WhatsApp, adres en 'op afspraak' als tikbare regels met iconen (sinds ronde 10 zonder telefoonregel) (inhuys-pagina met toon_contact) en het formulier; de oude blokken van Minimog 'page-contact' zijn vervallen.")
dump("templates/page.herroepen.json", {"sections": {"main": {"type": "inhuys-pagina", "settings": {"toon_formulier_plek": True}}}, "order": ["main"]})
log("templates/page.herroepen.json", "Nieuw (ronde 2): sjabloon voor de herroepingspagina: tekst plus een plek voor het Shopify Forms-blok (app-blok in de sectie); zonder blok staat er een verwijzing naar info@in-huys.nl. De pagina krijgt dit sjabloon in Shopify (suffix herroepen) zodra de eigenaar of E dat zet.")
dump("templates/article.json", {"sections": {"main": {"type": "inhuys-artikel", "settings": {}}}, "order": ["main"]})
log("templates/article.json", "Ronde 2: artikelen gebruiken de eigen sectie inhuys-artikel (zie daar).")

# --- layout/theme.liquid: titel, omschrijving, noindex voor lege blogs
HEAD_PRE = """{%- liquid
      assign inh_title = page_title
      assign inh_desc = page_description
      if template == '404'
        assign inh_title = 'Pagina niet gevonden'
      elsif template.name == 'blog'
        assign inh_title = 'Inspiratie en woontips'
        if inh_desc == blank
          assign inh_desc = 'Inspiratie en woontips van InHuys: onderhoud, combineren en inrichten na een verbouwing, geschreven door een interieurstylist.'
        endif
      elsif template.name == 'list-collections'
        assign inh_title = 'Collecties voor je woonkamer en inrichting'
        if inh_desc == blank
          assign inh_desc = 'Alle collecties van InHuys op een rij: banken, stoelen, fauteuils, barkrukken, tafels, vazen, decoratie en kinderkamer.'
        endif
      elsif template.name == 'collection'
        if collection.handle == 'all'
          assign inh_title = 'Alle meubels en decoratie'
        endif
        if inh_desc == blank
          assign inh_desc = 'Bekijk alle banken, stoelen, tafels, vazen en decoratie van InHuys en kom ze zien in de showroom in Purmerend, op afspraak.'
          if collection.handle != 'all'
            assign inh_desc = collection.title | append: ' van InHuys: een selectie voor je woonkamer en inrichting, te zien in de showroom in Purmerend, op afspraak.'
          endif
        endif
      endif
    -%}
    <title>"""
_patch_out("layout/theme.liquid", [
    ("    <title>", "    " + HEAD_PRE, 1),
    ("      {{- page_title -}}\n      {%- if current_tags -%}", "      {{- inh_title -}}\n      {%- if current_tags -%}", 1),
    ("{%- unless page_title contains shop.name %}", "{%- unless inh_title contains shop.name %}", 1),
    ("{%- if page_description -%}\n      <meta name=\"description\" content=\"{{ page_description | escape }}\">", "{%- if inh_desc != blank -%}\n      <meta name=\"description\" content=\"{{ inh_desc | escape }}\">", 1),
    ("render 'social-meta-tags'\n", "render 'social-meta-tags', inh_title: inh_title, inh_desc: inh_desc\n", 1),
    ("{% if template contains 'cart' or template contains 'search' %}<meta name=\"robots\" content=\"noindex\">{% endif %}", "{% if template contains 'cart' or template contains 'search' %}<meta name=\"robots\" content=\"noindex\">{% endif %}{% if template.name == 'blog' and blog.articles_count == 0 %}<meta name=\"robots\" content=\"noindex\">{% endif %}", 1)])
log("layout/theme.liquid", "Ronde 2 (F): Nederlandse titel op de 404-pagina ('Pagina niet gevonden'), 'Inspiratie en woontips' op het blogoverzicht, eigen titel en omschrijving voor /collections/all en de hub /collections, een omschrijving voor collecties zonder SEO-omschrijving (A's eigen SEO-veld gaat voor), en noindex op blogs zonder artikel (nieuws, woontips, woontips-1). Dezelfde waarden gaan naar og:title en og:description.")
smt = open(f"{SRC}/snippets/social-meta-tags.liquid", encoding="utf-8").read()
smt_pairs = [("assign og_title = page_title | default: shop.name", "assign og_title = inh_title | default: page_title | default: shop.name", 1),
    ("assign og_description = page_description | default: shop.description | default: shop.name", "assign og_description = inh_desc | default: page_description | default: shop.description | default: shop.name", 1),
    ('<meta property="og:image" content="http:{{ page_image | image_url }}">', '<meta property="og:image" content="https:{{ page_image | image_url }}">', 1)]
for o_, n_, c_ in smt_pairs:
    assert smt.count(o_) == c_, o_
    smt = smt.replace(o_, n_)
dump("snippets/social-meta-tags.liquid", smt, as_json=False)
log("snippets/social-meta-tags.liquid", "Ronde 2 (F): og:image als https (stond als http:); og:title en og:description volgen de titel en omschrijving uit theme.liquid.")

# --- product-data: het Product-blok in JSON-LD vervalt (eigen markup in inhuys-schema); de scriptgegevens voor het thema blijven
pd = open(f"{SRC}/snippets/product-data.liquid", encoding="utf-8").read()
pd2, n_ = re.subn(r'<script type="application/ld\+json">.*?</script>\s*', '', pd, count=1, flags=re.S)
assert n_ == 1 and "ld+json" not in pd2
dump("snippets/product-data.liquid", pd2, as_json=False)
log("snippets/product-data.liquid", "Ronde 2 (F): Minimog-Product-markup (offers zonder name, gtin als getal, één beeld, aan elkaar geplakte omschrijving) verwijderd; snippet inhuys-schema levert de Product-markup. De window._themeProducts-gegevens voor de variantkiezer zijn ongewijzigd.")

# --- breadcrumb: zonder merk, collectie via producttype, blog 'trends' heet Inspiratie
bc3 = bc
bc3 = bc3.replace(bc_old, """    assign current_collection = null
    capture type_handle
      render 'inhuys-categorie', product: product
    endcapture
    assign type_handle = type_handle | strip
    if type_handle != blank and collections[type_handle].handle != blank
      assign current_collection = collections[type_handle]
    elsif collection and collection.handle != 'all'
      assign current_collection = collection
    endif
""")
VENDOR = """  {% if product.vendor != blank %}
    {{ separator }}
    <a href="{{ product.vendor | url_for_vendor }}" class="m-breadcrumb--item">
      {{ product.vendor | escape }}
    </a>
  {% endif %}

"""
assert bc3.count(VENDOR) == 1 and bc3.count("{{ blog.title }}") == 3
bc3 = bc3.replace(VENDOR, "")
bc3 = bc3.replace("""          <a href="{{ blog.url }}" class="m-breadcrumb--item">{{ blog.title }}</a>

        {% elsif template == 'customers/addresses' %}""", """          <a href="{{ blog.url }}" class="m-breadcrumb--item">{{ blog.title }}</a>
          {{ separator }}
          <span class="m-breadcrumb--item-current m-breadcrumb--item">{{ article.title }}</span>

        {% elsif template == 'customers/addresses' %}""")
bc3 = bc3.replace("{{ blog.title }}", "{% if blog.handle == 'trends' %}Inspiratie{% else %}{{ blog.title }}{% endif %}")
assert "assign current_collection = null\n    capture type_handle" in bc3 and "<span class=\"m-breadcrumb--item-current m-breadcrumb--item\">{{ article.title }}</span>" in bc3
dump("snippets/breadcrumb.liquid", bc3, as_json=False)
log("snippets/breadcrumb.liquid", "Ronde 2: kruimelpad op de productpagina zonder merk ('Home > Stoelen > product'); de collectie volgt het producttype (snippet inhuys-categorie, ook Verlichting en Kunstplanten) en valt terug op de collectie uit de URL; 'Thuis' wordt 'Home' (locale); blog 'trends' heet Inspiratie; op een artikel staat de titel als laatste stap. Verfijning van de oorspronkelijke wijziging van 23 november (negen vaste handles).")

# --- collectiepagina: verborgen h2 voor een kopreeks zonder sprong, en 'Lees meer' bij lange tekst op de telefoon
cph = open(f"{SRC}/sections/collection-page-header.liquid", encoding="utf-8").read()
cph_old = """              {{ collection_desc }}
            </div>
          {% endif %}
"""
assert cph.count(cph_old) == 1
cph_new = """              {{ collection_desc }}
            </div>
            <button type="button" class="inhuys-meer" data-inhuys-meer aria-expanded="false">Lees meer</button>
          {% endif %}
          <h2 class="m:visually-hidden">Producten in {{ collection.title | escape }}</h2>
"""
dump("sections/collection-page-header.liquid", cph.replace(cph_old, cph_new), as_json=False)
log("sections/collection-page-header.liquid", "Ronde 2: (F) onder de h1 een visueel verborgen h2 'Producten in <collectie>', zodat Filters en kaarttitels (h3) op de h1 volgen zonder sprong; (C) knop 'Lees meer' onder de collectietekst, door assets/inhuys.js getoond op de telefoon als de tekst langer is dan zes regels.")

# --- slideshow: geen lus bij één slide (de lus kloonde de slide, met de h1 en het beeld, twee keer)
ss = open(f"{SRC}/assets/slideshow.js", encoding="utf-8").read()
assert ss.count("        loop: true,\n") == 1
dump("assets/slideshow.js", ss.replace("        loop: true,\n", '        loop: this.sliderContainer.querySelectorAll(".swiper-slide").length > 1,\n'), as_json=False)
log("assets/slideshow.js", "Ronde 2 (F, snelheid): lus alleen bij meer dan één slide. Bij één slide kloonde de lus de slide twee keer: drie h1's op de homepage en het beeld driemaal geladen. (Bron toegevoegd aan data/theme-origineel.)")
cart_src = open(f"{SRC}/snippets/cart.liquid", encoding="utf-8").read()
assert cart_src.count('aria-label="{{ cart.item_count }}"') == 1
dump("snippets/cart.liquid", cart_src.replace('aria-label="{{ cart.item_count }}"', 'aria-label="{{ \'layout.cart.title\' | t }}"'), as_json=False)
log("snippets/cart.liquid", "Ronde 2: winkelwagenknop heeft aria-label 'Winkelwagen' in plaats van het aantal ('0'); stond in assets/inhuys.js. Bron toegevoegd aan data/theme-origineel.")

# --- product.json: koppen, volgorde (korte tekst onder de koopknop)
pj2 = json.loads(_out("templates/product.json").split("*/", 1)[-1]) if _out("templates/product.json").lstrip().startswith("/*") else json.loads(_out("templates/product.json"))
_m = pj2["sections"]["main"]
for _bid, _b in _m["blocks"].items():
    _cl = _b.get("settings", {}).get("custom_liquid")
    if _cl:
        _b["settings"]["custom_liquid"] = _cl.replace('<h3 class="h5">', '<h2 class="h5">').replace('</h3>', '</h2>').replace(".inhuys-specs h3", ".inhuys-specs h2").replace(".inhuys-advies h3", ".inhuys-advies h2").replace(".inhuys-uitvoeringen h3", ".inhuys-uitvoeringen h2")
_m["block_order"] = ["badge_ChqgGj", "title", "price", "variant_picker", "uitvoeringen_inhuys", "inventory_status_wbzGXC", "buy_buttons", "short_description_inhuys", "vertrouwen_inhuys", "ai_room_preview_dygHXd", "specificaties_inhuys", "advies_inhuys"]
dump("templates/product.json", pj2)
log("templates/product.json", "Ronde 2: korte omschrijving staat nu onder de koopknop (koopknop hoger op de telefoon); kopjes 'Specificaties', 'Advies van InHuys' en 'Andere uitvoeringen' zijn h2 in plaats van h3 (kopreeks h1, h2, h3 zonder sprong).")
_patch_out("snippets/inhuys-uitvoeringen.liquid", [('<h3 class="h5">Andere uitvoeringen</h3>', '<h2 class="h5">Andere uitvoeringen</h2>', 1), (".inhuys-uitv h3{margin-bottom:8px}", ".inhuys-uitv h2{margin-bottom:8px}", 1)])
log("snippets/inhuys-uitvoeringen.liquid", "Ronde 2: kopje 'Andere uitvoeringen' is een h2 (was h3: sprong h1 naar h3).")

# --- /pages/collecties: h1 uit inhuys-pagina (kop en tekst los van elkaar), tegels met elf collecties
_pcol = json.loads(_out("templates/page.collecties.json"))
_pcol["sections"] = {"kop": {"type": "inhuys-pagina", "settings": {"toon_tekst": False}}, **{k: v for k, v in _pcol["sections"].items() if k.startswith("collection_list")}, "tekst": {"type": "inhuys-pagina", "settings": {"toon_kop": False, "toon_kruimel": False}}}
_cl_id = [k for k in _pcol["sections"] if k.startswith("collection_list")][0]
_pcol["sections"][_cl_id]["blocks"] = {f"col_{h.replace('-', '_')}": {"type": "collection_block", "settings": {"collection": h, "title": t_}} for h, t_ in colls11}
_pcol["sections"][_cl_id]["block_order"] = list(_pcol["sections"][_cl_id]["blocks"].keys())
_pcol["order"] = ["kop", _cl_id, "tekst"]
dump("templates/page.collecties.json", _pcol)
log("templates/page.collecties.json", "Ronde 2 (F): /pages/collecties krijgt een h1 ('Collecties', uit de paginatitel) met kruimelpad boven de tegels (inhuys-pagina met alleen de kop), de tegels met elf collecties (Verlichting en Kunstplanten erbij) en daaronder de paginatekst van E (inhuys-pagina met alleen de tekst); de sectiekop 'Collectie' blijft een h2.")

# --- homepage, hub: elf collecties
_lc = json.loads(_out("templates/list-collections.json").split("*/", 1)[-1]) if _out("templates/list-collections.json").lstrip().startswith("/*") else json.loads(_out("templates/list-collections.json"))
_lc["sections"]["main"]["blocks"] = {f"col_{h.replace('-', '_')}": {"type": "collection_item", "settings": {"collection": h}} for h, t in colls11}
_lc["sections"]["main"]["block_order"] = list(_lc["sections"]["main"]["blocks"].keys())
dump("templates/list-collections.json", _lc)
_ixx = json.loads(_out("templates/index.json"))
_clx = _ixx["sections"]["collection_list_tjXYY7"]
_clx["blocks"] = {f"col_{h.replace('-', '_')}": {"type": "collection_block", "settings": {"collection": h, "title": t_}} for h, t_ in colls11}
_clx["block_order"] = list(_clx["blocks"].keys())
dump("templates/index.json", _ixx)
log("templates/index.json", "Ronde 2 (A-verzoek): de collectietegels op de homepage van negen naar elf (Verlichting en Kunstplanten erbij).")
log("templates/list-collections.json", "Ronde 2: de hub /collections toont de elf collecties (Verlichting en Kunstplanten erbij); de tegels krijgen een vierkant beeld via assets/inhuys.css.")

# ---------------- Spoor C · ronde 3 (3 december 2026) ----------------
# --- "Maak het compleet" (spoor G): twee snippets, twee assets; blok in de lade, script en stijl in de layout
for _s, _d, _l in (("inhuys-compleet-data.liquid", "snippets/inhuys-compleet-data.liquid", "De tabel data/combinaties.json als compacte JSON voor de pop-up (gegenereerd door tools/combinaties.py; opnieuw uploaden na elke zondagse ronde)."),
                   ("inhuys-compleet.liquid", "snippets/inhuys-compleet.liquid", "Het blok 'Maak het compleet' in de winkelwagenlade (hoogstens drie suggesties, verborgen tot het script het vult)."),
                   ("inhuys-compleet.js", "assets/inhuys-compleet.js", "Script van de pop-up: haalt de suggesties op bij het laatst toegevoegde product, tekent de kaarten, voegt toe en ververst de lade; doet niets bij het laden van een pagina."),
                   ("inhuys-compleet.css", "assets/inhuys-compleet.css", "Stijl van de pop-up (alle selectoren beginnen met body .inhuys-compleet).")):
    dump(_d, _bron("inhuys-compleet", _s), as_json=False)
    log(_d, "Nieuw (spoor G, ingebouwd door C in ronde 3): " + _l)
_patch_out("layout/theme.liquid", [
    ("    {{ 'inhuys.css' | asset_url | stylesheet_tag }}\n", "    {{ 'inhuys.css' | asset_url | stylesheet_tag }}\n    {{ 'inhuys-compleet.css' | asset_url | stylesheet_tag }}\n", 1),
    ("    <template id=\"inhuys-vertrouwen-lade\">{% render 'inhuys-vertrouwen', compact: true %}</template>\n    <script src=\"{{ 'inhuys.js' | asset_url }}\" defer=\"defer\"></script>\n",
     "    {% render 'inhuys-compleet-data' %}\n    <script src=\"{{ 'inhuys.js' | asset_url }}\" defer=\"defer\"></script>\n    <script src=\"{{ 'inhuys-compleet.js' | asset_url }}\" defer=\"defer\"></script>\n", 1)])
log("layout/theme.liquid", "Ronde 3: stijl en script van 'Maak het compleet' en de data-snippet erbij; het <template> voor de vertrouwensregel in de lade vervalt (de regel staat nu in snippets/cart-drawer.liquid).")
cd_src = open(f"{SRC}/snippets/cart-drawer.liquid", encoding="utf-8").read()
_cd_pairs = [('aria-label="Close"', 'aria-label="Sluiten"', 1),
    ("        </form>\n      </m-cart-items>", "        </form>\n        {% render 'inhuys-compleet' %}\n      </m-cart-items>", 1),
    ("          <div class=\"m:flex m:flex-col m:items-center\">\n            {% assign show_terms = false %}", "          {% render 'inhuys-vertrouwen', compact: true %}\n          <div class=\"m:flex m:flex-col m:items-center\">\n            {% assign show_terms = false %}", 1)]
for o_, n_, c_ in _cd_pairs:
    assert cd_src.count(o_) == c_, o_
    cd_src = cd_src.replace(o_, n_)
dump("snippets/cart-drawer.liquid", cd_src, as_json=False)
log("snippets/cart-drawer.liquid", "Ronde 3: (G) blok 'Maak het compleet' direct na het formulier, binnen de scrollende body (de voet met 'Afrekenen' blijft staan); (C) de vertrouwensregel staat nu in de bron vóór de afrekenknop in plaats van via assets/inhuys.js; aria-label 'Close' wordt 'Sluiten'.")

# --- galerij: beelden vanaf de tweede pas laden als de slide bijna in beeld komt
pt = open(f"{SRC}/snippets/product-thumbnail.liquid", encoding="utf-8").read()
pt_old = """      {% else %}
        {{
          media.preview_image
          | image_url: width: 1946
          | image_tag:
            loading: loading,
            fetchpriority: fetchpriority,
            sizes: sizes,
            widths: '400, 620, 690, 810, 980, 1240, 1380, 1620, 1960',
            alt: media_alt
        }}
      {% endif %}"""
assert pt.count(pt_old) == 1
pt_new = """      {% else %}
        {%- capture galerij_beeld -%}
          {{
            media.preview_image
            | image_url: width: 1946
            | image_tag:
              loading: loading,
              fetchpriority: fetchpriority,
              sizes: sizes,
              widths: '400, 620, 690, 810, 980, 1240, 1380, 1620, 1960',
              alt: media_alt
          }}
        {%- endcapture -%}
        {%- if index > 0 -%}
          {{ galerij_beeld | replace: ' srcset=', ' data-srcset=' | replace: ' src=', ' data-src=' | replace: '<img ', '<img data-inhuys-lazy ' }}
          <noscript>{{ galerij_beeld }}</noscript>
        {%- else -%}
          {{ galerij_beeld }}
        {%- endif -%}
      {% endif %}"""
_pt_load_old = """  assign loading = 'lazy'
  assign fetchpriority = 'low'
  if index < 1
    assign loading = 'eager'
    assign fetchpriority = 'high'
  endif
"""
assert pt.count(_pt_load_old) == 1
_pt_load_new = """  assign start_media = product.selected_or_first_available_variant.featured_media.id | default: product.media.first.id
  assign loading = 'lazy'
  assign fetchpriority = 'low'
  if thumbnail
    if index < 1
      assign loading = 'eager'
      assign fetchpriority = 'high'
    endif
  elsif media.id == start_media or index < 1
    assign loading = 'eager'
    assign fetchpriority = 'high'
  endif
"""
pt_new = pt_new.replace("{%- if index > 0 -%}", "{%- if media.id != start_media and index > 0 -%}")
GALERIJ_LAZY = False   # Gemeten in ronde 3: bytes -29% (product 2576 naar 1836 KB) maar LCP +1,9 s (4,2 naar 6,1 s): het thema toont de galerij pas als alle slide-beelden geladen zijn. Daarom uit; zet op True om het opnieuw te proberen.
dump("snippets/product-thumbnail.liquid", pt.replace(pt_old, pt_new).replace(_pt_load_old, _pt_load_new) if GALERIJ_LAZY else pt, as_json=False)
log("snippets/product-thumbnail.liquid", "Ronde 3 (F, snelheid) UITGESCHAKELD (GALERIJ_LAZY = False, bestand gelijk aan het origineel; reden: LCP +1,9 s bij -29% bytes): het eerste galerijbeeld en het beeld van de gekozen (of eerste beschikbare) variant zijn eager met fetchpriority high (de galerij toont eerst beeld 1 en springt daarna naar het variantbeeld); de overige galerijbeelden krijgen data-srcset en data-src en worden door assets/inhuys.js pas geladen als de slide bijna in beeld komt (IntersectionObserver, een slide vooruit); met <noscript>-terugval. Bespaart de beelden van slides die niemand ziet.")

# --- filterlade: teller in de actieve filters
cf = open(f"{SRC}/snippets/collection-filters-facets.liquid", encoding="utf-8").read()
cf_old = """{%- assign has_filters = false -%}\n"""
assert cf.count(cf_old) == 1
cf_new = """{%- assign inh_n = results.products_count | default: results.results_count -%}
  <p class="inhuys-teller" role="status">{{ inh_n }} {% if inh_n == 1 %}product{% else %}producten{% endif %}</p>
  {%- assign has_filters = false -%}\n"""
cf_out = cf.replace("  " + cf_old, "  " + cf_new.lstrip("\n").replace("{%- assign inh_n", "{%- assign inh_n", 1)) if False else cf.replace(cf_old, cf_new, 1)
assert cf_out.count("inhuys-teller") == 1
dump("snippets/collection-filters-facets.liquid", cf_out, as_json=False)
log("snippets/collection-filters-facets.liquid", "Ronde 3 (B, filterlade): teller 'N producten' bovenaan de actieve filters (de teller telt de gefilterde lijst en wordt met de filters ververst); 'Wis alles' en de filterknoppen staan op 44 px in assets/inhuys.css.")

# --- locale: prijsveld en 'Wis alles'
_loc3 = _out("locales/nl.json")
_m3 = re.match(r"^(/\*.*?\*/\s*)?(.*)$", _loc3, flags=re.S)
_h3, _o3 = (_m3.group(1) or ""), json.loads(_m3.group(2))
assert _o3["sections"]["collection_template"]["to"] == "Naar" and _o3["sidebar"]["clear_all"] == "WIS ALLES"
_o3["sections"]["collection_template"]["to"] = "Tot"; _o3["sidebar"]["clear_all"] = "Wis alles"
dump("locales/nl.json", _h3 + json.dumps(_o3, ensure_ascii=False, indent=2) + "\n", as_json=False)
log("locales/nl.json", "Ronde 3: prijsfilter 'Van ... Naar ...' wordt 'Van ... Tot ...' (sections.collection_template.to); 'WIS ALLES' (sidebar.clear_all) wordt 'Wis alles'.")

# --- hub, homepage en collectiepagina's
_lc3 = json.loads(_out("templates/list-collections.json"))
_lc3["sections"]["main"]["settings"]["card_style"] = "standard"
dump("templates/list-collections.json", _lc3)
log("templates/list-collections.json", "Ronde 3: hubtegels met de titel onder het beeld (kaartstijl 'standard' in plaats van 'inside-2', waar de titel als knop over de onderkant van het beeld lag); beeld 1:1 volledig zichtbaar via assets/inhuys.css; twee kolommen op de telefoon, vier op desktop.")
_ix3 = json.loads(_out("templates/index.json"))
_ix3["sections"]["collection_list_tjXYY7"]["settings"].update({"items_per_row": 4, "use_scroll_mobile": False, "mobile_gap": 16})
dump("templates/index.json", _ix3)
log("templates/index.json", "Ronde 3: homepage-tegels vier per rij op desktop en twee kolommen (geen zijwaarts scrollen) op de telefoon.")
_pcl = json.loads(_out("templates/page.collecties.json"))
_pcl["sections"]["collection_list_YpVbzr"]["settings"].update({"items_per_row": 4, "use_scroll_mobile": False, "mobile_gap": 16})
dump("templates/page.collecties.json", _pcl)
_cj3 = json.loads(_out("templates/collection.json"))
_cj3["sections"]["main"]["settings"]["pagination_limit"] = 24
dump("templates/collection.json", _cj3)
log("templates/collection.json", "Ronde 3 (F, snelheid): 24 in plaats van 32 producten per pagina.")

# --- blogoverzicht en zoekpagina: kopreeks zonder sprong
bt = open(f"{SRC}/sections/blog-template.liquid", encoding="utf-8").read()
_bt_pairs = [("{% render 'page-title', title: blog.title, size: 'large', container: section.settings.container %}",
              "{%- assign blog_kop = blog.title -%}\n{%- if blog.handle == 'trends' -%}{%- assign blog_kop = 'Inspiratie' -%}{%- endif -%}\n{% render 'page-title', title: blog_kop, size: 'large', container: section.settings.container %}", 1),
             ('          <div class="m-blog__list m:grid', '          <h2 class="m:visually-hidden">Artikelen</h2>\n          <div class="m-blog__list m:grid', 1)]
for o_, n_, c_ in _bt_pairs:
    assert bt.count(o_) == c_, o_
    bt = bt.replace(o_, n_)
dump("sections/blog-template.liquid", bt, as_json=False)
log("sections/blog-template.liquid", "Ronde 3 (F): de h1 van het blogoverzicht is 'Inspiratie' voor blog trends (was 'Trends', het kruimelpad zei al Inspiratie); een visueel verborgen h2 'Artikelen' tussen h1 en de artikelkaarten (h3), dus geen sprong.")
ps = open(f"{SRC}/sections/page-search.liquid", encoding="utf-8").read()
_ps_old = """    {% if search.performed %}
      <div class="{{ container }}">
        <div class="m-collection--wrapper m-sidebar--leftColumn">"""
assert ps.count(_ps_old) == 1
ps = ps.replace(_ps_old, """    {% if search.performed %}
      <div class="{{ container }}">
        <h2 class="m:visually-hidden">{{ 'general.search.products' | t }}</h2>
        <div class="m-collection--wrapper m-sidebar--leftColumn">""")
dump("sections/page-search.liquid", ps, as_json=False)
log("sections/page-search.liquid", "Ronde 3 (F): op de zoekpagina een visueel verborgen h2 'Producten' tussen de h1 en de filters en kaarten (h3), dus geen sprong.")

# ================= Ronde 4 (spoor C, testverslag H van 3 december 2026) =================
# --- contrast: sectiekleurschema met zand als achtergrond (subtext #666 gaf 3,96:1)
_sd4 = _out("config/settings_data.json")
_m4 = re.match(r"^(/\*.*?\*/\s*)?(.*)$", _sd4, flags=re.S)
_h4, _o4 = (_m4.group(1) or ""), json.loads(_m4.group(2))
_o4["current"]["color_schemes"]["scheme-09e5b5b4-774c-4b6c-8025-416ced49cc74"]["settings"]["subtext"] = "#5a524a"
dump("config/settings_data.json", _o4)
log("config/settings_data.json", "Ronde 4 (H, contrast): kleurschema scheme-09e5b5b4 (zand #dfd5c7, 'Ik ben Sylvana' op de homepage en de artikelkaarten op /pages/inspiratie): tekstkleur subtext #666666 (3,96:1) wordt #5a524a, de subtekstkleur van de voet (5,1:1 op zand).")

# --- locale: Winkelwagen overal, je-vorm in de voorraadmelding
_loc4 = _out("locales/nl.json")
_m5 = re.match(r"^(/\*.*?\*/\s*)?(.*)$", _loc4, flags=re.S)
_h5, _o5 = (_m5.group(1) or ""), json.loads(_m5.group(2))
assert _o5["cart"]["general"]["title"] == "Winkelmand"
_o5["cart"]["general"]["title"] = "Winkelwagen"
_q = _o5["cart"]["general"]["cart_quantity_error_html"]
assert _q.startswith("U kunt slechts") and "uw winkelwagen" in _q
_o5["cart"]["general"]["cart_quantity_error_html"] = _q.replace("U kunt slechts", "Je kunt slechts").replace("uw winkelwagen", "je winkelwagen")
dump("locales/nl.json", _h5 + json.dumps(_o5, ensure_ascii=False, indent=2) + "\n", as_json=False)
log("locales/nl.json", "Ronde 4 (H): 'Winkelmand' (titel van de lade, kop van /cart) wordt 'Winkelwagen' (cart.general.title); melding bij te hoog aantal in je-vorm ('Je kunt slechts ... aan je winkelwagen toevoegen', stond in u-vorm).")

# --- titel en omschrijving: blogtags, winkelwagen, zoeken, beleid
_patch_out("layout/theme.liquid", [
    ("        assign inh_title = 'Inspiratie en woontips'\n",
     "        assign inh_title = 'Inspiratie en woontips'\n        if current_tags != blank\n          assign inh_title = 'Inspiratie'\n        endif\n", 1),
    ("      elsif template.name == 'collection'\n        if collection.handle == 'all'",
     "      elsif template.name == 'cart'\n"
     "        if inh_desc == blank\n"
     "          assign inh_desc = 'Bekijk je winkelwagen bij InHuys, controleer je bestelling en reken veilig af. Heb je een vraag? We helpen je graag verder.'\n"
     "        endif\n"
     "      elsif template.name == 'search'\n"
     "        assign inh_desc = 'Zoek in het assortiment van InHuys: banken, stoelen, tafels, vazen en meer voor je woonkamer en inrichting.'\n"
     "      elsif request.page_type == 'policy'\n"
     "        if inh_desc == blank\n"
     "          if request.path contains 'contact-information'\n"
     "            assign inh_desc = 'Contactgegevens van InHuys: stuur een WhatsApp, een e-mail of een bericht. Je kunt ook langskomen in de showroom in Purmerend, op afspraak.'\n"
     "          elsif request.path contains 'privacy-policy'\n"
     "            assign inh_desc = 'Privacybeleid van InHuys: lees welke gegevens we verzamelen, waarom we dat doen en welke rechten je hebt.'\n"
     "          else\n"
     "            assign inh_desc = page_title | append: ' van InHuys: lees wat je van ons mag verwachten. Heb je een vraag, neem dan contact met ons op.'\n"
     "          endif\n"
     "        endif\n"
     "      elsif template.name == 'collection'\n        if collection.handle == 'all'", 1)])
log("layout/theme.liquid", "Ronde 4 (H, F): omschrijving voor /cart, /search (de standaard was de winkelomschrijving) en beleidspagina's (privacy, contactgegevens, overige met titel); titel van blogtags 'Inspiratie – Getagd met ... – InHuys' (was 62 tekens met 'Inspiratie en woontips', nu 50). De homepagetitel 'InHuys' (6 tekens) is van de eigenaar en blijft.")

# --- koppen: lege winkelwagen h2, verborgen h2 boven de voet, sticky-balk geen kop
_patch("sections/cart-template.liquid", [('<h3 class="m:text-center m:text-xl">', '<h2 class="m:text-center m:text-xl">', 1), ("                </a>\n              </h3>", "                </a>\n              </h2>", 1)])
log("sections/cart-template.liquid", "Ronde 4 (H): de lege staat van /cart ('Je winkelwagen is momenteel leeg.') is een h2 in plaats van h3 (h1, h2 zonder sprong). Bron toegevoegd aan data/theme-origineel (uit de kopie, MD5 fdf0d9b9).")
_patch_out("layout/theme.liquid", [("    {%- liquid\n      sections 'footer-group'\n", "    <h2 class=\"m:visually-hidden\">Informatie, service en contact</h2>\n    {%- liquid\n      sections 'footer-group'\n", 1)])
log("layout/theme.liquid", "Ronde 4 (H): visueel verborgen h2 'Informatie, service en contact' boven de voet (de voettitels zijn h3); op pagina's met alleen een h1 (/cart, /policies/*) sprong de reeks van h1 naar h3.")
_patch_out("snippets/sticky-atc.liquid", [('<div class="m-sticky-addtocart--title">\n          <h3 class="m:text-base">\n            {{ product.title }}\n          </h3>',
    '<div class="m-sticky-addtocart--title">\n          <div class="m:text-base inhuys-sticky-titel">\n            {{ product.title }}\n          </div>', 1)])
log("snippets/sticky-atc.liquid", "Ronde 4 (H): de productnaam in de vaste koopbalk is geen h3 meer maar een div met dezelfde opmaak (inhuys.css .inhuys-sticky-titel): de balk is bediening, geen kop, en gaf op Luna Chair en Flitsadvies een sprong h1 naar h3.")

# --- alt voor beelden die het thema zelf plaatst
log("sections/inhuys-artikel.liquid", "Ronde 4 (H, alt): de beeldjes van 'Meer inspiratie' (lege alt, de titel staat ernaast als linktekst) staan in een span met aria-hidden: versiering.")
log("assets/inhuys.js", "Ronde 4 (H, alt): beelden die het thema zelf plaatst (tekst-met-beeld op de homepage en /pages/interieuradvies, hoofdbeeld van die pagina, tekstkaarten in custom-content) zonder alt (bestand in Shopify zonder alt, of geen alt-attribuut): de kop van de sectie is de alt, zonder kop een lege alt met aria-hidden. Via JS omdat sections/custom-content.liquid 170 KB is en de twee sectiebestanden 32 KB; de alt van het Shopify-bestand zelf blijft ongemoeid (regel 4).")
log("assets/inhuys.css", "Ronde 4 (H): hamburger 44 x 44 (was 90 x 28 en 20 x 28), lade: sluitknop 44, aantalveld 44 x 44 (veld 44 breed), productbeeld- en titellink 44 hoog; sectie 'Anderen bekeken ook' knipt zijwaarts (de pijl stond in rust 80 px buiten de houder: 30 px overloop op desktop); kaartbeelden object-fit contain (niet-vierkante beelden volledig zichtbaar); .inhuys-sticky-titel.")
log("assets/inhuys-compleet.css", "Ronde 4 (H, G): productnaam in 'Maak het compleet' minstens 44 px hoog (was 118 x 38).")

# ---------------- Spoor C · ronde 5 (3 december 2026, bron: testverslag H run 2) ----------------
# 9: specificatietabel. De waarde van het metaveld `afmetingen` noemt zelf de volgorde van de maten ("104 × 56 × 54 cm (h × b × d)", ook "(h × b × l)", "(b × d × h)");
# het label met vaste "(h × b × d)" herhaalde dat en sprak bij 20 producten de waarde tegen. Het label is nu "Afmetingen".
_patch_out("templates/product.json", [("Afmetingen (h × b × d)|Zithoogte", "Afmetingen|Zithoogte", 1)])
log("templates/product.json", "Ronde 5 (H, punt 9): label 'Afmetingen (h × b × d)' in de specificatietabel wordt 'Afmetingen'. De waarde van het metaveld noemt zelf de volgorde van de maten (188 keer '(h × b × d)', 20 keer een andere volgorde zoals '(h × b × l)'); het vaste label herhaalde de eenheid en klopte bij die 20 niet.")

# 7b: kleurknop met een tint die de browser kent blijft een rondje, anders staat de naam als tekstknop (geen leeg rondje).
_CSSKLEUREN = ("aliceblue antiquewhite aqua aquamarine azure beige bisque black blanchedalmond blue blueviolet brown burlywood cadetblue chartreuse chocolate coral cornflowerblue cornsilk crimson cyan "
    "darkblue darkcyan darkgoldenrod darkgray darkgreen darkgrey darkkhaki darkmagenta darkolivegreen darkorange darkorchid darkred darksalmon darkseagreen darkslateblue darkslategray darkslategrey "
    "darkturquoise darkviolet deeppink deepskyblue dimgray dimgrey dodgerblue firebrick floralwhite forestgreen fuchsia gainsboro ghostwhite gold goldenrod gray green greenyellow grey honeydew hotpink "
    "indianred indigo ivory khaki lavender lavenderblush lawngreen lemonchiffon lightblue lightcoral lightcyan lightgoldenrodyellow lightgray lightgreen lightgrey lightpink lightsalmon lightseagreen "
    "lightskyblue lightslategray lightslategrey lightsteelblue lightyellow lime limegreen linen magenta maroon mediumaquamarine mediumblue mediumorchid mediumpurple mediumseagreen mediumslateblue "
    "mediumspringgreen mediumturquoise mediumvioletred midnightblue mintcream mistyrose moccasin navajowhite navy oldlace olive olivedrab orange orangered orchid palegoldenrod palegreen paleturquoise "
    "palevioletred papayawhip peachpuff peru pink plum powderblue purple rebeccapurple red rosybrown royalblue saddlebrown salmon sandybrown seagreen seashell sienna silver skyblue slateblue slategray "
    "slategrey snow springgreen steelblue tan teal thistle tomato turquoise violet wheat white whitesmoke yellow yellowgreen").split()
_NL_KLEUR = [("wit", "white"), ("zwart", "black"), ("grijs", "gray"), ("blauw", "blue"), ("lichtblauw", "lightblue"), ("groen", "green"), ("roze", "pink"), ("rood", "red"),
    ("geel", "yellow"), ("oranje", "orange"), ("paars", "purple"), ("zilver", "silver"), ("ivoor", "ivory"), ("olijf", "olive"), ("koper", "#b87333"), ("creme", "#f1f2e2")]
# Ronde 12 (23 december, testrun 8 punt 3): 'goud' en 'bruin' gaven de CSS-kleuren gold (felgeel, 255 215 0) en brown (roodbruin, 165 42 42); de stof op de foto's is oker en zacht bruin.
# Goud: gemeten in het midden van de stof op de foto van de Egg in Goud (rug 153 111 64, zitting 169 123 72; het midden is #a17544). Bruin: het zachte bruin dat het thema al aan 'brown' geeft (product_colors).
_NL_KLEUR += [("goud", "#a17544"), ("gold", "#a17544"), ("bruin", "#836953")]
# Hele namen die op een basiskleur eindigen en daardoor de verkeerde tint kregen ('Zand Wit' werd wit; de stof van de Rainbow is zandkleurig: rug 143 125 110, zitting 167 148 130, het midden is #9b8978)
_HELE_NAAM = [("zand wit", "#9b8978"), ("zandwit", "#9b8978")]
# Tinten voor namen van materiaal of kleur zonder CSS-naam (besluit hoofdsessie 3 december): rustige waarden binnen het palet; de sleutel is het laatste woord van de (vertaalde) naam
_EIGEN_TINT = [("marble", "#e6e8ea"), ("marmer", "#e6e8ea"), ("travertine", "#d8c6a6"), ("travertijn", "#d8c6a6"), ("natural", "#e0d3b8"), ("naturel", "#e0d3b8"),
    ("karamel", "#b7814b"), ("caramel", "#b7814b"), ("kameel", "#c19a6b"), ("taupe", "#8c7b6b"), ("espresso", "#3d2c25"), ("latte", "#c9b59c"), ("umber", "#6f5742"), ("omber", "#6f5742"),
    ("oatly", "#d9ccb5"), ("onyx", "#2e2d30"), ("kokos", "#8a6a50"), ("coco", "#8a6a50"), ("reddish", "#9a5b4b"), ("roodachtig", "#9a5b4b"), ("pastelroze", "#efd5da"), ("mink", "#a1907f"), ("multiplex", "#cdb48c"), ("symbolen", "#f3f0ea"), ("boucle", "#dccfb6"),
    ("pistache", "#b9c4a0"), ("pistachio", "#b9c4a0")]  # ronde 9a (aanvulling hoofdsessie 21 december): zacht pistachegroen binnen het palet
_NL_KLEUR += _EIGEN_TINT
_tint = ["{%- comment -%}Gegenereerd door tools/theme_build.py (ronde 5). Geeft de CSS-tint bij een kleurnaam: eerst de namen uit de thema-instelling product_colors (de hele naam, dan het laatste woord; zo wordt 'brown' het zachte bruin van het thema in plaats van het rode bruin van CSS), dan de Nederlandse basiskleuren, dan de kleurnamen die CSS kent; anders niets (de kleurkiezer toont dan de naam als tekstknop). Gebruik: render 'inhuys-kleurtint', naam: x.{%- endcomment -%}",
    "{%- liquid", "  assign alles = naam | downcase | strip", "  assign w = alles | split: ' ' | last | handle", "  assign tint = ''",
    "  assign pcs = settings.product_colors | split: ','", "  for pc in pcs", "    assign delen = pc | strip | split: ':'", "    assign pn = delen.first | downcase | strip",
    "    if pn == alles", "      assign tint = delen.last | strip", "      break", "    endif", "  endfor",
    "  if tint == ''", "    for pc in pcs", "      assign delen = pc | strip | split: ':'", "      assign pn = delen.first | downcase | strip",
    "      if pn == w", "        assign tint = delen.last | strip", "        break", "      endif", "    endfor", "  endif",
    "  if tint == ''", "    case alles"] + [f"      when '{_n}'\n        assign tint = '{_t}'" for _n, _t in _HELE_NAAM] + ["    endcase", "  endif",
    "  if tint == ''", "    case w"]
for _nl, _en in _NL_KLEUR: _tint.append(f"      when '{_nl}'\n        assign tint = '{_en}'")
_tint += ["      else", "        assign zoek = '|' | append: w | append: '|'", "        assign css = '|" + "|".join(_CSSKLEUREN) + "|'",
          "        if css contains zoek", "          assign tint = w", "        endif", "    endcase", "  endif", "  echo tint", "-%}", ""]
dump("snippets/inhuys-kleurtint.liquid", "\n".join(_tint), as_json=False)
log("snippets/inhuys-kleurtint.liquid", "Nieuw (ronde 5, H punt 7b): geeft de CSS-tint bij een kleurnaam (thema-instelling product_colors, Nederlandse basiskleuren, de 148 kleurnamen van CSS); onbekende naam geeft niets terug.")
_patch_out("snippets/product-variant-options.liquid", [
    ("    {%- when 'color' -%}\n      {% liquid\n        assign style = 'background-color: ' | append: selected_color | append: ';'\n      %}\n      <div\n        class=\"m-product-option--node m-tooltip m-tooltip--top{% if option_disabled %} m-product-option--node__unavailable{% endif %}\"",
     "    {%- when 'color' -%}\n"
     "      {%- capture inh_tint -%}{%- render 'inhuys-kleurtint', naam: value -%}{%- endcapture -%}\n"
     "      {%- if inh_tint == blank -%}\n"
     "        {%- capture inh_vertaald -%}{%- render 'inhuys-kleurnaam', naam: value -%}{%- endcapture -%}\n"
     "        {%- capture inh_tint -%}{%- render 'inhuys-kleurtint', naam: inh_vertaald -%}{%- endcapture -%}\n"
     "      {%- endif -%}\n"
     "      {% liquid\n        assign style = nil\n        assign inh_tint = inh_tint | strip\n        if inh_tint != ''\n          assign style = 'background-color: ' | append: inh_tint | append: ';'\n        endif\n      %}\n"
     "      <div\n        class=\"m-product-option--node m-tooltip m-tooltip--top{% if option_disabled %} m-product-option--node__unavailable{% endif %}{% if inh_tint == '' %} inhuys-kleur-tekst{% endif %}\"", 1)])
log("snippets/product-variant-options.liquid", "Ronde 5 (H punt 7b): een kleurknop zonder bekende tint (naam niet in product_colors, geen Nederlandse basiskleur, geen CSS-kleurnaam; ook niet de vertaalde naam) kreeg een leeg rondje (bijv. 'Marble': background-color: marble is ongeldig). Nu krijgt de knop de klasse inhuys-kleur-tekst en toont de (vertaalde) naam als tekstknop (stijl in inhuys.css); bekende tinten blijven een rondje, ook via de vertaalde naam (bijv. 'Beige (bestseller)' wordt 'Beige').")

# 6: de kaartkiezer (Anderen bekeken ook, Recent bekeken) haalt /products/<handle>.js op voor elke kaart; de lus van de slider kloont kaarten, dus dezelfde handle kwam drie keer langs en een 429 gaf een onafgevangen JSON-fout.
_swatch = open(os.path.join(_OND, "inhuys-kaartswatch", "product-card-swatch.cdn.js"), encoding="utf-8").read()
_sw_pairs = [
    ('return productUrl=productUrl.replace("//","/"),fetch(productUrl).then(function(response){return response.json()})',
     'productUrl=productUrl.replace("//","/");const inhCache=window.__inhuysProductJson||(window.__inhuysProductJson={});return inhCache[productUrl]||(inhCache[productUrl]=fetch(productUrl).then(function(response){if(!response.ok)throw new Error("status "+response.status);return response.json()}).catch(function(){return void 0}))'),
    ('this.productData=await this.fetchProductJson(),this.activeOptionNodeByPosition={}',
     'this.productData=await this.fetchProductJson();if(!this.productData)return;this.activeOptionNodeByPosition={}')]
for _o, _n in _sw_pairs:
    assert _swatch.count(_o) == 1, _o
    _swatch = _swatch.replace(_o, _n)
dump("assets/product-card-swatch.js", _swatch, as_json=False)
log("assets/product-card-swatch.js", "Ronde 5 (H punt 6): Minimog-script van de kleurkiezer op productkaarten (Anderen bekeken ook, Recent bekeken). Het haalde bij elke kaart /products/<handle>.js op, en de slider kloont kaarten, dus dezelfde handle drie keer; bij een 429 (geen JSON) gaf response.json() een onafgevangen fout in de console. Nu: elke handle hoogstens één keer per paginabezoek (antwoord of mislukking onthouden in window.__inhuysProductJson), een mislukt antwoord wordt stil afgevangen en niet opnieuw geprobeerd; de kaart blijft dan zoals hij is (zonder swatch-logica). Uitgangspunt is de door Shopify verkleinde versie van het bestand (thema/onderdelen/inhuys-kaartswatch/product-card-swatch.cdn.js), met twee vervangingen.")
log("assets/inhuys-compleet.css", "Ronde 5 (H punt 2): op de telefoon kaarten van 132 px met een rij die doorloopt tot de rand van de lade (derde kaart voor een deel zichtbaar, 16 px ruimte aan het eind); titel in een span met line-clamp 2 zonder restje van een derde regel (het tikvlak van 44 px zit in de link, de afkapping in de span).")
log("assets/inhuys-compleet.js", "Ronde 5 (H punt 2): de productnaam staat in een span (inhuys-compleet__naam-tekst) binnen de link, zodat de afkapping op twee regels in de span zit en het tikvlak van 44 px in de link.")
log("assets/inhuys.js", "Ronde 5 (H punt 5): de filtergroep 'Beschikbaarheid' heet niet meer 'Op voorraad' (het vakje heet al 'Op voorraad (27)'): één keer.")
log("assets/inhuys.css", "Ronde 5 (H): kleurknop 44 x 44 (was 40 x 40; vak van 50 blijft), tekstknop voor kleuren zonder tint, collectiekop zonder extra inspringing (padding links en rechts 0: titel, tekst en raster op dezelfde lijn) en minder lege strook boven het kruimelpad en onder de tekst (padding 8 en 16 in plaats van 36 en 40), streep van het thema onder links in lopende tekst weer direct onder de tekst (de padding voor het tikvlak schoof hem 11 px omlaag).")

_patch_out("snippets/product-card-option.liquid", [
    ("                    assign style = 'background-color: ' | append: selected_color | append: ';'\n                  %}\n                  {%- if forloop.index0 < values_limit -%}\n                    <div class=\"m-product-option--node m-tooltip m-tooltip--top\">",
     "                    assign style = 'background-color: ' | append: selected_color | append: ';'\n                  %}\n"
     "                  {%- capture inh_tint -%}{%- render 'inhuys-kleurtint', naam: value -%}{%- endcapture -%}\n"
     "                  {%- if inh_tint == blank -%}\n"
     "                    {%- capture inh_vertaald -%}{%- render 'inhuys-kleurnaam', naam: value -%}{%- endcapture -%}\n"
     "                    {%- capture inh_tint -%}{%- render 'inhuys-kleurtint', naam: inh_vertaald -%}{%- endcapture -%}\n"
     "                  {%- endif -%}\n"
     "                  {%- assign inh_tint = inh_tint | strip -%}\n"
     "                  {%- if inh_tint != '' -%}{%- assign style = 'background-color: ' | append: inh_tint | append: ';' -%}{%- endif -%}\n"
     "                  {%- if forloop.index0 < values_limit and inh_tint != '' -%}\n                    <div class=\"m-product-option--node m-tooltip m-tooltip--top\">", 1)])
_patch_out("snippets/product-card-option.liquid", [
    ("                      assign style = style | append: 'background-color: ' | append: selected_color | append: ';'\n                    endif\n                  %}\n                  {%- if forloop.index0 < values_limit -%}\n                    <div class=\"m-product-option--node m-tooltip m-tooltip--top\">\n                      <div class=\"m-product-option--swatch\">",
     "                      assign style = style | append: 'background-color: ' | append: selected_color | append: ';'\n                    endif\n                  %}\n"
     "                  {%- capture inh_tint -%}{%- render 'inhuys-kleurtint', naam: value -%}{%- endcapture -%}\n"
     "                  {%- if inh_tint == blank -%}\n"
     "                    {%- capture inh_vertaald -%}{%- render 'inhuys-kleurnaam', naam: value -%}{%- endcapture -%}\n"
     "                    {%- capture inh_tint -%}{%- render 'inhuys-kleurtint', naam: inh_vertaald -%}{%- endcapture -%}\n"
     "                  {%- endif -%}\n"
     "                  {%- assign inh_tint = inh_tint | strip -%}\n"
     "                  {%- if inh_tint != '' and selected_image == blank -%}{%- assign style = 'background-color: ' | append: inh_tint | append: ';' -%}{%- endif -%}\n"
     "                  {%- if forloop.index0 < values_limit and inh_tint != '' -%}\n                    <div class=\"m-product-option--node m-tooltip m-tooltip--top\">\n                      <div class=\"m-product-option--swatch\">", 1)])
log("snippets/product-card-option.liquid", "Ronde 5 (hoofdsessie): een kleurrondje op de productkaart zonder bekende tint (zelfde regels als inhuys-kleurtint) wordt niet getoond (geen leeg rondje); met tint wordt die gebruikt.")
log("snippets/inhuys-kleurtint.liquid", "Ronde 5 (hoofdsessie): eigen tinten voor namen van materiaal of kleur zonder CSS-naam (Marmer, Travertijn, Naturel, Karamel, Kameel, Taupe, Espresso, Latte, Umber, Oatly, Onyx, Coco, Reddish, Pastelroze, Mink, Multiplex, Wit met symbolen, Zand bouclé), rustige waarden in het palet.")

# ---------------- Spoor C · ronde 6 (3 december 2026, bron: testverslag H run 3) ----------------
# 4: het metaveld `herkomst` bevat bij 75 producten alleen de merknaam (bijv. "Pole To Pole"). Is de waarde gelijk aan product.vendor (hoofdletterongevoelig, spaties eraf),
# dan heet de regel "Merk"; bij elke andere waarde ("Indonesië", "Pole To Pole; gemaakt in China") blijft het "Herkomst". De productgegevens blijven ongewijzigd.
_patch_out("templates/product.json", [
    ("{%- if v != blank -%}<tr><th>{{ labels[forloop.index0] }}</th>",
     "{%- if v != blank -%}{%- assign inh_label = labels[forloop.index0] -%}"
     "{%- if k == 'herkomst' -%}{%- assign inh_hk = v.value | downcase | strip -%}{%- assign inh_merk = product.vendor | downcase | strip -%}"
     "{%- if inh_hk == inh_merk -%}{%- assign inh_label = 'Merk' -%}{%- endif -%}{%- endif -%}"
     "<tr><th>{{ inh_label }}</th>", 1)])
log("templates/product.json", "Ronde 6 (H run 3, punt 4): de specificatieregel 'Herkomst' heet 'Merk' als de waarde van het metaveld inhuys.herkomst precies de merknaam is (gelijk aan product.vendor, hoofdletterongevoelig, spaties eraf); bij 75 producten staat in dat veld alleen het merk (bijv. 'Pole To Pole' op bank-amsterdam). Elke andere waarde ('Indonesië', 'Pole To Pole; gemaakt in China') houdt het label 'Herkomst'. De productgegevens zijn niet gewijzigd.")
log("assets/inhuys.css", "Ronde 6 (H run 3): (1) het sluitkruis van de filterlade is vanaf 1280 px verborgen (de kolom is daar geen lade; onze regel voor het tikdoel zette het kruis terug naast de kop 'Filters'), in de lade tot 1279 px blijft het 44 x 44; (2) hero met witte tekst over de foto (vanaf 768 px): donkere laag rgba(31, 26, 21, 0.52) achter de tekst die naar rechts uitloopt, wit op de lichtste plek van de foto komt boven 4,5:1; (3) tegels: de naam begint in elke tegel op dezelfde hoogte (de link centreerde een naam van één regel in het tikvlak van 44 px, 8,5 px lager dan de eerste regel van een naam van twee regels).")

# ---------------- Spoor C · ronde 7 (3 december 2026, bron: testverslag H run 4) ----------------
# 1: /pages/interieuradvies. De hero (image-with-text-2) en het tekstblok eronder (rich-text) kregen allebei de hele paginatekst ({{ page.content }}):
# op desktop liep 546 px tekst onder de rand van de hero weg en stond alles twee keer. De hero toont nu alleen de inleiding (de eerste alinea),
# het tekstblok de rest. Beide secties luisteren naar een eigen klasse in het bestaande veld custom_class; zonder die klasse doen ze wat ze deden.
# Begint de paginatekst niet met een alinea, dan toont de hero geen tekst en het blok alles (nooit dubbel, nooit iets kwijt).
_patch_out("sections/image-with-text-2.liquid", [
    ("              {{ section.settings.text }}\n",
     "              {%- if section.settings.custom_class contains 'inhuys-hero-inleiding' -%}\n"
     "                {%- assign inh_eerste = section.settings.text | strip | split: '</p>' | first -%}\n"
     "                {%- assign inh_begin = inh_eerste | slice: 0, 2 -%}\n"
     "                {%- if inh_begin == '<p' -%}{{ inh_eerste }}</p>{%- endif -%}\n"
     "              {%- else -%}\n"
     "                {{ section.settings.text }}\n"
     "              {%- endif -%}\n", 1)])
log("sections/image-with-text-2.liquid", "Ronde 7 (H run 4, punt 1): met de klasse 'inhuys-hero-inleiding' in het veld custom_class toont de hero van de tekst alleen de eerste alinea (de inleiding); zonder die klasse ongewijzigd. Begint de tekst niet met een alinea, dan toont de hero geen tekst.")
_rt = open(f"{SRC}/sections/rich-text.liquid", encoding="utf-8").read()
_rt_oud = "                {{ block.settings.text }}\n"
assert _rt.count(_rt_oud) == 1
_rt = _rt.replace(_rt_oud,
    "                {%- if section.settings.custom_class contains 'inhuys-zonder-inleiding' -%}\n"
    "                  {%- assign inh_tekst = block.settings.text | strip -%}\n"
    "                  {%- assign inh_eerste = inh_tekst | split: '</p>' | first -%}\n"
    "                  {%- assign inh_begin = inh_eerste | slice: 0, 2 -%}\n"
    "                  {%- if inh_begin == '<p' -%}{%- assign inh_weg = inh_eerste | append: '</p>' -%}{{ inh_tekst | remove_first: inh_weg }}{%- else -%}{{ inh_tekst }}{%- endif -%}\n"
    "                {%- else -%}\n"
    "                  {{ block.settings.text }}\n"
    "                {%- endif -%}\n")
dump("sections/rich-text.liquid", _rt, as_json=False)
log("sections/rich-text.liquid", "Ronde 7 (H run 4, punt 1): met de klasse 'inhuys-zonder-inleiding' in het veld custom_class laat een tekstblok de eerste alinea weg (die staat dan in de hero erboven); zonder die klasse ongewijzigd. Bron gelijk aan de kopie (MD5 7267a442..., op de afsluitende regel na).")
_pa7 = json.loads(_out("templates/page.interieuradvies.json"))
assert _pa7["sections"]["image_with_text_2_pwc7gk"]["settings"]["text"] == "{{ page.content }}"
_pa7["sections"]["image_with_text_2_pwc7gk"]["settings"]["custom_class"] = "inhuys-hero-inleiding"
assert [b for b in _pa7["sections"]["rich_text_67JWrW"]["blocks"].values() if b["type"] == "text"][0]["settings"]["text"] == "{{ page.content }}"
_pa7["sections"]["rich_text_67JWrW"]["settings"]["custom_class"] = "inhuys-zonder-inleiding"
# kopreeks: zonder de h2's van de paginatekst in de hero volgde de h3 'Kies de vorm die bij je vraag past' direct op de h1; het wordt een h2 met de maat van een h3 (klasse inhuys-tussenkop, inhuys.css sectie 20)
_tk = [b for b in _pa7["sections"]["rich_text_rWADei"]["blocks"].values() if b["type"] == "text"][0]["settings"]
assert _tk["text"] == "<h3><em>Kies de vorm die bij je vraag past</em></h3>"
_tk["text"] = "<h2><em>Kies de vorm die bij je vraag past</em></h2>"
_pa7["sections"]["rich_text_rWADei"]["settings"]["custom_class"] = "inhuys-tussenkop"
# geen ander sjabloon mag de paginatekst in twee ingeschakelde secties tonen
for _rel in sorted(os.listdir(f"{OUT}/templates")):
    if not _rel.startswith("page.") or not _rel.endswith(".json"): continue
    _t = json.loads(re.sub(r"^/\*.*?\*/\s*", "", _out("templates/" + _rel), flags=re.S)) if _rel != "page.interieuradvies.json" else _pa7
    _n = 0
    for _sid in _t.get("order", []):
        _s = _t["sections"][_sid]
        if _s.get("disabled"): continue
        _vol = "page.content" in json.dumps(_s) or _s["type"] == "page" or (_s["type"] == "inhuys-pagina" and _s.get("settings", {}).get("toon_tekst") is not False)
        if _vol and "inhuys-zonder-inleiding" not in _s.get("settings", {}).get("custom_class", "") and "inhuys-hero-inleiding" not in _s.get("settings", {}).get("custom_class", ""): _n += 1
    assert _n <= 1, f"{_rel}: paginatekst in {_n} secties"
dump("templates/page.interieuradvies.json", _pa7)
log("templates/page.interieuradvies.json", "Ronde 7 (H run 4, punt 1): hero met klasse 'inhuys-hero-inleiding' (bovenregel, h1 en alleen de eerste alinea van de paginatekst), tekstblok met klasse 'inhuys-zonder-inleiding' (de rest van de paginatekst, één keer); de tussenkop 'Kies de vorm die bij je vraag past' is een h2 in plaats van een h3 (zelfde maat via klasse 'inhuys-tussenkop'), zodat de kopreeks h1, h2, h3 blijft. De paginatekst zelf is niet gewijzigd.")
log("sections/inhuys-artikel.liquid", "Ronde 7 (H run 4, punt 5): spatie voor het middenpunt in de regel onder de titel ('03-12-2026 · Sylvana'); de Liquid-tag at de spatie op.")
log("assets/inhuys.css", "Ronde 7 (H run 4): (1) adviespagina: de inleiding in de hero blijft vanaf 768 px links van de mensen op de foto (max-width) met dezelfde donkere laag als de hero van de homepage, de rest van de tekst in leesbreedte (760 px), de tussenkop als h2 met de maat van een h3; (2) zoekresultaten 30 px tussen de rijen op elke breedte; (3) keuzeknoppen zonder text-transform ('240 cm'); (4) vaste koopbalk op de telefoon: keuzelijst zo breed als zijn langste regel, de knop gaat naar een eigen regel als hij er niet naast past; op desktop houden keuzelijst, aantal en knop hun eigen hoogte (rekten mee tot 104 px).")

# ---------------- Spoor C · ronde 8 (4 december 2026, bron: testverslag H run 5) ----------------
# 1: 404-pagina: de teksten staan in LOC bovenaan (general.404.*); de maat van de regel onder de kop staat in inhuys.css sectie 21.
log("locales/nl.json", "Ronde 8 (H run 5, punt 1): 404-pagina: knop 'Ga naar huis' wordt 'Naar de homepage'; kop 'Oeps!' wordt 'Pagina niet gevonden' en de regel eronder ('Pagina niet gevonden!') een gewone zin in je-vorm die zegt wat je kunt doen.")
# 3: 'Recent bekeken' op de productpagina: kop links en even groot als 'Anderen bekeken ook', kaarten met de merkregel zoals alle andere productkaarten.
_pj8 = json.loads(_out("templates/product.json"))
_rv8 = _pj8["sections"]["recent-viewed-products"]["settings"]
assert _rv8["text_align"] == "center" and _rv8["show_vendor"] is False and _rv8["heading_size"] == "h3"
_rv8.update({"text_align": "left", "show_vendor": True, "heading_size": "h2"})
# 7: specificatietabel. (a) 'Materiaal frame' heet 'Materiaal' bij producttypen die geen meubel zijn (tabel A-structuur: Vazen, Windlichten, Verlichting, Kunstplanten, Decoratie, Kinderkamer),
# behalve als het product ook 'Materiaal bekleding' heeft (dan zegt 'frame' iets) of als een product uit Kinderkamer een meubelwoord in titel of handle heeft (twijfel: blijft 'Materiaal frame').
# (b) 'Herkomst': begint de waarde met de merknaam en daarna ';' of '·', dan toont de tabel alleen het deel erna, met een hoofdletter ('Handgemaakt in Indonesië').
# Een komma telt niet als scheidingsteken: 'Pole To Pole, Nederland' is de vestigingsplaats van het merk, niet het land waar het product is gemaakt. De productgegevens blijven ongewijzigd.
_sp8 = _pj8["sections"]["main"]["blocks"]["specificaties_inhuys"]["settings"]
_sp8_oud = ("{%- assign inh_label = labels[forloop.index0] -%}"
            "{%- if k == 'herkomst' -%}{%- assign inh_hk = v.value | downcase | strip -%}{%- assign inh_merk = product.vendor | downcase | strip -%}"
            "{%- if inh_hk == inh_merk -%}{%- assign inh_label = 'Merk' -%}{%- endif -%}{%- endif -%}"
            "<tr><th>{{ inh_label }}</th><td>{{ v }}</td></tr>")
_sp8_nieuw = ("{%- assign inh_label = labels[forloop.index0] -%}{%- assign inh_waarde = '' -%}"
              "{%- if k == 'herkomst' -%}"
              "{%- assign inh_ruw = v.value | append: '' | strip -%}{%- assign inh_hk = inh_ruw | downcase -%}{%- assign inh_merk = product.vendor | downcase | strip -%}"
              "{%- if inh_hk == inh_merk -%}{%- assign inh_label = 'Merk' -%}"
              "{%- elsif inh_merk != '' -%}"
              "{%- assign inh_n = inh_merk | size -%}{%- assign inh_kop = inh_hk | slice: 0, inh_n -%}"
              "{%- if inh_kop == inh_merk -%}"
              "{%- assign inh_rest = inh_ruw | slice: inh_n, 500 | strip -%}{%- assign inh_teken = inh_rest | slice: 0, 1 -%}"
              "{%- if inh_teken == ';' or inh_teken == '·' -%}"
              "{%- assign inh_rest = inh_rest | slice: 1, 500 | strip -%}"
              "{%- if inh_rest != '' -%}{%- assign inh_eerste = inh_rest | slice: 0, 1 | upcase -%}{%- assign inh_waarde = inh_rest | slice: 1, 500 | prepend: inh_eerste -%}{%- endif -%}"
              "{%- endif -%}{%- endif -%}{%- endif -%}"
              "{%- elsif k == 'materiaal_frame' -%}"
              "{%- assign inh_typen = 'Vazen|Windlichten|Verlichting|Kunstplanten|Decoratie|Kinderkamer' | split: '|' -%}"
              "{%- if inh_typen contains product.type and product.metafields.inhuys.materiaal_bekleding == blank -%}"
              "{%- assign inh_label = 'Materiaal' -%}"
              "{%- if product.type == 'Kinderkamer' -%}{%- assign inh_titel = product.title | append: ' ' | append: product.handle | downcase -%}{%- assign inh_meubels = 'bank|stoel|tafel|bed|kruk|kast|fauteuil|poef|zitzak|bureau' | split: '|' -%}"
              "{%- for inh_m in inh_meubels -%}{%- if inh_titel contains inh_m -%}{%- assign inh_label = 'Materiaal frame' -%}{%- endif -%}{%- endfor -%}{%- endif -%}"
              "{%- endif -%}"
              "{%- endif -%}"
              "<tr><th>{{ inh_label }}</th><td>{%- if inh_waarde != '' -%}{{ inh_waarde | escape }}{%- else -%}{{ v }}{%- endif -%}</td></tr>")
assert _sp8["custom_liquid"].count(_sp8_oud) == 1
_sp8["custom_liquid"] = _sp8["custom_liquid"].replace(_sp8_oud, _sp8_nieuw)
dump("templates/product.json", _pj8)
log("templates/product.json", "Ronde 8 (H run 5, punt 3): sectie 'Recent bekeken': kop links (text_align left) en even groot als 'Anderen bekeken ook' (heading_size h2), kaarten met de merkregel (show_vendor aan), zoals de andere productkaarten.")
log("templates/product.json", "Ronde 8 (hoofdsessie, uit 'H → I' run 5): specificatietabel. (a) Het label 'Materiaal frame' is 'Materiaal' bij de producttypen Vazen, Windlichten, Verlichting, Kunstplanten, Decoratie en Kinderkamer; het blijft 'Materiaal frame' als het product ook 'Materiaal bekleding' heeft of als een product uit Kinderkamer een meubelwoord (bank, stoel, tafel, bed, kruk, kast, fauteuil, poef, zitzak, bureau) in titel of handle heeft. (b) 'Herkomst': begint de waarde met de merknaam gevolgd door ';' of '·', dan toont de tabel alleen het deel erna met een hoofdletter ('Pole To Pole · handgemaakt in Indonesië' wordt 'Handgemaakt in Indonesië'); precies de merknaam blijft 'Merk' (ronde 6); elke andere waarde blijft zoals hij is, ook 'Pole To Pole, Nederland' (vestigingsplaats van het merk, geen land van herkomst). De productgegevens zijn niet gewijzigd.")
# 6: blogtagpagina: kruimelpad 'Home > Inspiratie > Bouclé' en een h1 die zegt welke selectie de bezoeker ziet ('Inspiratie: bouclé'); de schrijfwijze van de tag komt uit het snippet inhuys-tagnaam.
dump("snippets/inhuys-tagnaam.liquid", _bron("inhuys-tagnaam", "inhuys-tagnaam.liquid"), as_json=False)
log("snippets/inhuys-tagnaam.liquid", "Nieuw (ronde 8, H run 5, punt 6): schrijfwijze van een blogtag voor getoonde tekst: de naam uit blog.all_tags met een hoofdletter, en 'Bouclé' voor de tag 'boucle'. De tag in Shopify blijft ongewijzigd.")
_patch_out("snippets/breadcrumb.liquid", [
    ("            <a href=\"{{ blog.url }}\" class=\"m-breadcrumb--item\">{% if blog.handle == 'trends' %}Inspiratie{% else %}{{ blog.title }}{% endif %}</a>\n            {{ separator }}\n            <span class=\"m-breadcrumb--item m-breadcrumb--item-current\">{{ current_tags | join: ' + ' }}</span>\n",
     "            <a href=\"{{ blog.url }}\" class=\"m-breadcrumb--item\">{% if blog.handle == 'trends' %}Inspiratie{% else %}{{ blog.title }}{% endif %}</a>\n            {{ separator }}\n            <span class=\"m-breadcrumb--item m-breadcrumb--item-current\">{%- for inh_tag in current_tags -%}{%- unless forloop.first %} + {% endunless -%}{%- render 'inhuys-tagnaam', tag: inh_tag -%}{%- endfor -%}</span>\n", 1)])
log("snippets/breadcrumb.liquid", "Ronde 8 (H run 5, punt 6): op een blogtagpagina toont het laatste deel van het kruimelpad de tag met een hoofdletter en in de juiste schrijfwijze ('Bouclé' in plaats van 'boucle'), via snippet inhuys-tagnaam.")
_patch_out("sections/blog-template.liquid", [
    ("{%- if blog.handle == 'trends' -%}{%- assign blog_kop = 'Inspiratie' -%}{%- endif -%}\n",
     "{%- if blog.handle == 'trends' -%}{%- assign blog_kop = 'Inspiratie' -%}{%- endif -%}\n"
     "{%- if current_tags != blank -%}\n"
     "  {%- capture blog_tags -%}{%- for inh_tag in current_tags -%}{%- unless forloop.first %}, {% endunless -%}{%- render 'inhuys-tagnaam', tag: inh_tag -%}{%- endfor -%}{%- endcapture -%}\n"
     "  {%- assign blog_kop = blog_tags | downcase | prepend: ': ' | prepend: blog_kop -%}\n"
     "{%- endif -%}\n", 1)])
log("sections/blog-template.liquid", "Ronde 8 (H run 5, punt 6): op een blogtagpagina zegt de h1 welke selectie de bezoeker ziet ('Inspiratie: bouclé'); zonder tag blijft de kop 'Inspiratie'. Eén h1.")
log("assets/inhuys.js", "Ronde 8 (H run 5, punten 2 en 5): (2) een schuiver met één dia krijgt de klasse inhuys-een-dia op zijn bediening (teller '1 / 1' of één bolletje), voor elk blok met deze bediening; (5) 'Terug naar boven' krijgt op de telefoon de klasse inhuys-boven-zicht alleen terwijl de bezoeker omhoog scrolt en verder dan twee schermen is, en verliest hem drie seconden na het scrollen.")
log("assets/inhuys.css", "Ronde 8 (H run 5): (1) 404-pagina: de regel onder de kop is gewone leestekst van 16 px (stond op de maat van een h1 in het tekstlettertype); (2) bediening van een schuiver met één dia verborgen; (4) lijsten in lopende tekst (.rte li: beleid, leespagina's, artikelen, productteksten) krijgen de regelhoogte van de alinea's (het thema zette 2, dus 32 px naast 24 px) met 0,25 em tussen de punten; (5) 'Terug naar boven' op de telefoon (tot 767 px) alleen zichtbaar met de klasse inhuys-boven-zicht; maat 44 x 44 en plek ongewijzigd, desktop ongewijzigd.")

# ---------------- Spoor C · ronde 9a (21 december 2026, bron: oogronde H-oogronde.md, punten 1, 2, 3, 5, 6, 11 tot en met 18, 38, 39) ----------------
# Teksten: LOC bovenaan (out_of_stock, drawer_coupon, de regel onder het subtotaal). Stijl: inhuys.css sectie 22. Script: inhuys.js (koopbalk, teller onder de foto).
log("locales/nl.json", "Ronde 9a (oogronde 2, 16, 17): 'Geen voorraad meer' wordt 'Tijdelijk niet leverbaar' (products.product.out_of_stock, de statusregel bij een product zonder voorraad); 'Coupon' wordt 'Kortingscode' (cart.general.drawer_coupon); de regel onder het subtotaal wordt 'Inclusief btw. Verzendkosten berekenen we bij het afrekenen.' (ook de variant met een link naar het verzendbeleid).")
_pj9 = json.loads(_out("templates/product.json"))
_m9 = _pj9["sections"]["main"]
# 2: één melding bij geen voorraad. De statusregel van het thema zegt het nu zelf (LOC); de extra tekst van het blok vervalt, anders stond het er twee keer in twee lettertypen.
assert _m9["blocks"]["inventory_status_wbzGXC"]["settings"]["outofstock_text"] == "<p>Tijdelijk niet leverbaar</p>"
_m9["blocks"]["inventory_status_wbzGXC"]["settings"]["outofstock_text"] = ""
# 3: 'Andere uitvoeringen' één keer: de kop staat alleen boven de knoppen (snippet inhuys-uitvoeringen); 'Onderdeel van ...' is een gewone regel zonder kop.
_u9 = _m9["blocks"]["uitvoeringen_inhuys"]["settings"]
_u9_oud = '<div class="inhuys-uitvoeringen"><h2 class="h5">Andere uitvoeringen</h2><p>Onderdeel van '
assert _u9["custom_liquid"].count(_u9_oud) == 1 and _u9["custom_liquid"].count(".inhuys-uitvoeringen h2{margin-bottom:6px}") == 1
_u9["custom_liquid"] = _u9["custom_liquid"].replace(_u9_oud, '<div class="inhuys-uitvoeringen"><p>Onderdeel van ').replace(".inhuys-uitvoeringen h2{margin-bottom:6px}", "")
# 3: de knoppen in de stijl van de keuzeknoppen erboven (gemeten: 44 px hoog, 10 px opvulling, rand #e4ddd3, hoek 5 px, tekst 16 px; gekozen: vulling #4f4338, witte tekst)
_patch_out("snippets/inhuys-uitvoeringen.liquid", [
    (".inhuys-uitv-knop{display:inline-block;padding:6px 14px;border:1px solid #695b4d;border-radius:0;color:#695b4d;text-decoration:none;line-height:1.3}a.inhuys-uitv-knop:hover{background:#dfd5c7}.inhuys-uitv-knop.is-actief{background:#695b4d;color:#fff}",
     ".inhuys-uitv-knop{display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;min-width:45px;min-height:44px;padding:10px;border:1px solid #e4ddd3;border-radius:5px;background:transparent;color:#222;font-size:16px;line-height:1.3;text-decoration:none}a.inhuys-uitv-knop:hover{border-color:#4f4338;color:#222}.inhuys-uitv-knop.is-actief{background:#4f4338;border-color:#4f4338;color:#fff}", 1),
    (".inhuys-uitv-rij{display:flex;flex-wrap:wrap;gap:8px}", ".inhuys-uitv-rij{display:flex;flex-wrap:wrap;gap:10px}", 1)])
log("snippets/inhuys-uitvoeringen.liquid", "Ronde 9a (oogronde 3): de knoppen 'Andere uitvoeringen' hebben de stijl van de keuzeknoppen (Kleur, Maat) erboven: afgerond (5 px), 44 px hoog, lichte rand, tekst 16 px; de knop van het huidige product donker gevuld met witte tekst. Stonden recht met een bruine rand.")
log("templates/product.json", "Ronde 9a (oogronde 3): de kop 'Andere uitvoeringen' staat één keer, boven de knoppen; de regel 'Onderdeel van <hoofdproduct>' staat er zonder eigen kop onder (ook bij een product zonder knoppen).")
log("templates/product.json", "Ronde 9a (oogronde 2): de extra tekst 'Tijdelijk niet leverbaar' van het voorraadblok vervalt (outofstock_text leeg); de statusregel van het thema zegt het nu zelf, één keer en in één lettertype.")
# 5: geen verlanglijstpagina, dus geen hartje: op de productpagina (naast de titel, op de foto op de telefoon, in de vaste koopbalk) en op de kaarten (settings_data).
assert _m9["settings"]["show_atwl"] is True and _m9["settings"]["sticky_atc_wishtlist"] is True
_m9["settings"].update({"show_atwl": False, "sticky_atc_wishtlist": False})
log("templates/product.json", "Ronde 9a (oogronde 5): het hartje (verlanglijst) staat uit op de productpagina: naast de titel, op de foto (telefoon) en in de vaste koopbalk (show_atwl en sticky_atc_wishtlist uit). Er is geen verlanglijstpagina.")
_sd9 = json.loads(_out("config/settings_data.json"))
assert "show_wishlist_button" not in _sd9["current"] and "pcard_show_lowest_prices" not in _sd9["current"]
_sd9["current"]["show_wishlist_button"] = False
# 6: 'Vanaf' op de kaart bij verschillende prijzen per variant. Het thema heeft de instelling zelf (snippets/product-prices.liquid: laagste prijs met products.product.from_text_html als product.price_varies); één prijs blijft kaal.
_sd9["current"]["pcard_show_lowest_prices"] = True
dump("config/settings_data.json", _sd9)
log("config/settings_data.json", "Ronde 9a (oogronde 5 en 6): show_wishlist_button uit (geen hartje op productkaarten; er is geen verlanglijstpagina) en pcard_show_lowest_prices aan (de kaart toont 'Vanaf €49,95' als de varianten verschillende prijzen hebben; bij één prijs staat er geen 'Vanaf').")
# 11: sectiekop 'Veelgestelde vragen' links, zoals de andere sectiekoppen; de uitklapregels kleiner (inhuys.css sectie 22). 'Waarom InHuys' links: inhuys.css.
_ct9 = _pj9["sections"]["collapsible_tabs_JndiBV"]["settings"]
assert _ct9["header_alignment"] == "center"
_ct9["header_alignment"] = "left"
log("templates/product.json", "Ronde 9a (oogronde 11): de sectiekop 'Veelgestelde vragen' staat links (header_alignment left), op één lijn met de andere sectiekoppen.")
# 15: geen voorraadregel bij een adviesgesprek (producttype Advies). Het blok staat in snippets/main-product-blocks.liquid (63 kB, verder ongewijzigd);
# de regel gaat daarom uit via een stijlregel die alleen bij dit producttype in de pagina staat, in het eigen blok direct onder de koopknop.
_v9 = _m9["blocks"]["vertrouwen_inhuys"]["settings"]
assert _v9["custom_liquid"] == "{% render 'inhuys-vertrouwen', product: product %}"
_v9["custom_liquid"] = "{%- if product.type == 'Advies' -%}<style>.main-product__block-inventory_status{display:none}</style>{%- endif -%}" + _v9["custom_liquid"]
log("templates/product.json", "Ronde 9a (oogronde 15): bij producttype 'Advies' (Flitsadvies) geen voorraadregel: het voorraadblok is verborgen via een stijlregel die alleen bij dit type wordt meegegeven (in het blok 'vertrouwen_inhuys').")
# 38: specificatietabel. Geen zitmeubel en wel twee materiaalregels: één rij 'Materiaal' met beide waarden onder elkaar. Zitmeubels (Banken, Stoelen, Fauteuils, Barkrukken, Barstoel,
# en een product uit Kinderkamer met een meubelwoord in titel of handle, zelfde lijst als ronde 8) houden 'Materiaal frame' en 'Materiaal bekleding'.
_sp9 = _m9["blocks"]["specificaties_inhuys"]["settings"]
_sp9_a = "{%- for k in keys -%}{%- assign v = product.metafields.inhuys[k] -%}{%- if v != blank -%}{%- assign inh_label = labels[forloop.index0] -%}{%- assign inh_waarde = '' -%}"
_sp9_b = "<tr><th>{{ inh_label }}</th><td>{%- if inh_waarde != '' -%}{{ inh_waarde | escape }}{%- else -%}{{ v }}{%- endif -%}</td></tr>{%- endif -%}{%- endfor -%}"
assert _sp9["custom_liquid"].count(_sp9_a) == 1 and _sp9["custom_liquid"].count(_sp9_b) == 1
_sp9["custom_liquid"] = _sp9["custom_liquid"].replace(_sp9_a,
    "{%- assign inh_samen = false -%}"
    "{%- if product.metafields.inhuys.materiaal_frame != blank and product.metafields.inhuys.materiaal_bekleding != blank -%}"
    "{%- assign inh_samen = true -%}{%- assign inh_zit = 'Banken|Stoelen|Fauteuils|Barkrukken|Barstoel' | split: '|' -%}"
    "{%- if inh_zit contains product.type -%}{%- assign inh_samen = false -%}{%- endif -%}"
    "{%- if product.type == 'Kinderkamer' -%}{%- assign inh_titel = product.title | append: ' ' | append: product.handle | downcase -%}{%- assign inh_meubels = 'bank|stoel|tafel|bed|kruk|kast|fauteuil|poef|zitzak|bureau' | split: '|' -%}"
    "{%- for inh_m in inh_meubels -%}{%- if inh_titel contains inh_m -%}{%- assign inh_samen = false -%}{%- endif -%}{%- endfor -%}{%- endif -%}"
    "{%- endif -%}"
    "{%- for k in keys -%}{%- assign v = product.metafields.inhuys[k] -%}{%- if inh_samen and k == 'materiaal_bekleding' -%}{%- assign v = '' -%}{%- endif -%}{%- if v != blank -%}{%- assign inh_label = labels[forloop.index0] -%}{%- assign inh_waarde = '' -%}"
    "{%- if inh_samen and k == 'materiaal_frame' -%}{%- assign inh_label = 'Materiaal' -%}{%- endif -%}").replace(_sp9_b,
    "<tr><th>{{ inh_label }}</th><td>{%- if inh_waarde != '' -%}{{ inh_waarde | escape }}{%- else -%}{{ v }}{%- endif -%}"
    "{%- if inh_samen and k == 'materiaal_frame' -%}<br>{{ product.metafields.inhuys.materiaal_bekleding }}{%- endif -%}</td></tr>{%- endif -%}{%- endfor -%}")
log("templates/product.json", "Ronde 9a (oogronde 38): specificatietabel: heeft een product dat geen zitmeubel is (tafel, lamp, decoratie) zowel 'materiaal_frame' als 'materiaal_bekleding', dan staat er één rij 'Materiaal' met beide waarden onder elkaar. Zitmeubels (Banken, Stoelen, Fauteuils, Barkrukken, Barstoel, en het meubel uit Kinderkamer) houden 'Materiaal frame' en 'Materiaal bekleding'. De productgegevens zijn niet gewijzigd.")
dump("templates/product.json", _pj9)
# 17: /cart: knop 'Afrekenen' zonder hoofdletters (het filter upcase weg); dezelfde regel over btw en verzendkosten in de lade, onder het subtotaal.
_patch_out("sections/cart-template.liquid", [("<span>{{ 'cart.general.checkout' | t | upcase }}</span>", "<span>{{ 'cart.general.checkout' | t }}</span>", 1)])
log("sections/cart-template.liquid", "Ronde 9a (oogronde 17): de knop op /cart heet 'Afrekenen' zoals in de lade (het filter upcase is weg; stond er in hoofdletters).")
_patch_out("snippets/cart-drawer.liquid", [
    ("              </span>\n            </div>\n          </div>\n          {% render 'inhuys-vertrouwen', compact: true %}\n",
     "              </span>\n            </div>\n"
     "            <div class=\"m-cart__shipping-note inhuys-lade-btw m:text-sm m:text-color-subtext\">\n"
     "              {%- if cart.taxes_included and shop.shipping_policy.body != blank -%}\n"
     "                {{ 'cart.general.taxes_included_and_shipping_policy_html' | t: link: shop.shipping_policy.url }}\n"
     "              {%- elsif cart.taxes_included -%}\n"
     "                {{ 'cart.general.taxes_included_but_shipping_at_checkout' | t }}\n"
     "              {%- elsif shop.shipping_policy.body != blank -%}\n"
     "                {{ 'cart.general.taxes_and_shipping_policy_at_checkout_html' | t: link: shop.shipping_policy.url }}\n"
     "              {%- else -%}\n"
     "                {{ 'cart.general.taxes_and_shipping_at_checkout' | t }}\n"
     "              {%- endif -%}\n"
     "            </div>\n"
     "          </div>\n          {% render 'inhuys-vertrouwen', compact: true %}\n", 1)])
log("snippets/cart-drawer.liquid", "Ronde 9a (oogronde 17): onder het subtotaal in de lade staat dezelfde regel als op /cart: 'Inclusief btw. Verzendkosten berekenen we bij het afrekenen.' (zelfde keuze uit de vier vertaalsleutels als sections/cart-template.liquid).")
# 39: maatknoppen oplopend. Snippet inhuys-optievolgorde geeft per optie de volgorde van de waarden als oorspronkelijke posities; de keuzeknoppen en de keuzelijst
# van de vaste koopbalk lopen in die volgorde. Waarde-id's (sectie-optie-positie), value=, variant-id's en de gekozen variant blijven zoals ze waren.
dump("snippets/inhuys-optievolgorde.liquid", _bron("inhuys-optievolgorde", "inhuys-optievolgorde.liquid"), as_json=False)
log("snippets/inhuys-optievolgorde.liquid", "Nieuw (ronde 9a, oogronde 39): geeft voor een optie de volgorde van de waarden als oorspronkelijke posities ('1,2,0'): lettermaten (XXS tot XXXL) en waarden die met een getal beginnen ('120 cm', '2,5-zits') oplopend, elke andere optie (kleur, materiaal) in de volgorde van Shopify.")
_patch_out("snippets/product-variant-options.liquid", [
    ("{%- for value in option.values -%}\n", _bron("inhuys-optievolgorde", "lus-keuzeknoppen.liquid"), 1),
    ("{{ section.id }}-{{ option.position }}-{{ forloop.index0 -}}", "{{ section.id }}-{{ option.position }}-{{ inh_i -}}", 1)])
log("snippets/product-variant-options.liquid", "Ronde 9a (oogronde 39): de keuzeknoppen van een optie staan in de volgorde van snippet inhuys-optievolgorde (S, M, L; 120, 180, 240 cm). Het id van elke knop houdt de oorspronkelijke positie van de waarde, dus de koppeling met varianten, ?variant= en de foto per variant verandert niet; kleuren houden hun volgorde.")
_patch_out("snippets/sticky-atc.liquid", [
    ("                {% for variant in product.variants %}\n                  {% liquid\n",
     _bron("inhuys-optievolgorde", "lus-koopbalk.liquid") + "                  {% liquid\n                    assign inh_vi = inh_v | split: ':' | last | minus: 1000\n                    assign variant = product.variants[inh_vi]\n", 1)])
log("snippets/sticky-atc.liquid", "Ronde 9a (oogronde 39): de keuzelijst in de vaste koopbalk toont de varianten in dezelfde oplopende volgorde als de keuzeknoppen (gesorteerd op de plek van elke optiewaarde volgens inhuys-optievolgorde); de waarde van elke regel blijft het variant-id en de gekozen variant blijft die van Shopify. Zonder maatoptie blijft de volgorde ongewijzigd.")
# Aanvulling hoofdsessie (21 december): kleurnamen 'Caramel' wordt 'Karamel' en 'Pistachio' wordt 'Pistache' (data/orderchamp/kleurnamen.json, snippet inhuys-kleurnaam hierboven); tint voor Pistache in _EIGEN_TINT.
log("snippets/inhuys-kleurnaam.liquid", "Ronde 9a (aanvulling hoofdsessie, Orderchamp-ronde 20 december): twee vertalingen erbij uit data/orderchamp/kleurnamen.json: 'Caramel' wordt 'Karamel', 'Pistachio' wordt 'Pistache'.")
log("snippets/inhuys-kleurtint.liquid", "Ronde 9a (aanvulling hoofdsessie): eigen tint voor 'Pistache' en 'Pistachio' (#b9c4a0, zacht pistachegroen), zodat de kleurknop en de kaartswatch een rondje tonen in plaats van een tekstknop.")
log("snippets/inhuys-compleet-data.liquid", "Ronde 9a (aanvulling hoofdsessie, 21 december): tabel opnieuw gegenereerd door spoor G met drie nieuwe live producten (beeld-messing-zeeschildpad, beeld-struisvogel-messing, kussen-luuma); ongewijzigd overgenomen uit thema/onderdelen/inhuys-compleet/.")
log("assets/inhuys-compleet.js", "Ronde 9a (oogronde 18): prijzen in 'Maak het compleet' zonder spatie na het euroteken ('€399,95', 'Vanaf €1.119,95'), zoals overal op de site.")
log("assets/inhuys-compleet.css", "Ronde 9a (oogronde 18): de knoppen 'Kies uitvoering' en 'Voeg toe' staan op één regel, gecentreerd en even hoog (44 px), ook in de smalle kaarten van de lade op desktop.")
log("assets/inhuys.js", "Ronde 9a (oogronde 1 en 14): (1) de hoogte van de vaste koopbalk wordt bijgehouden in --f-sticky-atc-bar-height (het thema mat één keer, soms voordat de betaalknop geladen was: 76 in plaats van 132 px), zodat de ruimte onder de voet altijd gelijk is aan de balk; (14) onder de productfoto op de telefoon: geen bolletje bij één foto, en bij meer dan acht foto's een teller ('3 / 25') in plaats van de rij bolletjes.")
log("assets/inhuys.css", "Ronde 9a (oogronde 5, 11, 12, 13, 14, 16, 17): productkaart zonder hartje; uitklapregels op de productpagina kleiner dan de sectiekoppen en 'Waarom InHuys' links; omschrijving in een kolom van hoogstens 780 px, links; tekst van de knop in de vaste koopbalk gecentreerd als er geen keuzelijst is; teller onder de productfoto; 'Opmerking' en 'Kortingscode' met tekst op de telefoon (tikdoel 44 px); regel over btw en verzendkosten in de lade.")

# ---------------- Spoor C · ronde 9b (21 december 2026, bron: oogronde H-oogronde.md, punten 4, 7 tot en met 10, 19 tot en met 30, 32, 33, 37, kaartswatches) ----------------
# Stijl: inhuys.css sectie 23 (en de leeskolom in sectie 10). Script: inhuys.js (label van het sleepblokje, knop onder de filters op de zoekpagina). Bronnen: thema/onderdelen/inhuys-kop, inhuys-pagina, inhuys-artikel.
# 7, 9: één paginakop. Snippet page-title (winkelwagen, blog, /collections, account) zet het kruimelpad linksboven en de h1 links eronder; stond gecentreerd met het kruimelpad onder de h1.
dump("snippets/page-title.liquid", _bron("inhuys-kop", "page-title.liquid"), as_json=False)
log("snippets/page-title.liquid", "Ronde 9b (oogronde 7 en 9): één paginakop voor winkelwagen, blog, /collections en de accountpagina's: kruimelpad linksboven, daaronder de h1 links op dezelfde linkerrand als de inhoud (stond gecentreerd met het kruimelpad onder de h1). /collections krijgt ook een kruimelpad. Vervangt de versie van Minimog; bron thema/onderdelen/inhuys-kop/.")
log("sections/inhuys-pagina.liquid", "Ronde 9b (oogronde 7, 9, 29, 32): kruimelpad en inhoud op de linkerrand van de site (container-fluid) met de tekst in een kolom van hoogstens 780 px; nieuwe instelling tekst_deel (alles, alleen de eerste alinea, alles na de eerste alinea) voor /pages/collecties en contact; nieuw: het contactformulier in de kolom (toon_contactformulier), met de kop 'Stuur een bericht' als h2, zonder inleiding en zonder het vinkje van blogreacties.")
log("sections/inhuys-artikel.liquid", "Ronde 9b (oogronde 9 en 30): kruimelpad en inhoud op de linkerrand van de site, tekst in een kolom van hoogstens 780 px; 'Meer inspiratie' gebruikt de artikelkaart van het thema (snippet article-card), dezelfde als op de blog en de homepage (titel in de schreefletter).")
# 37: blog heet 'Alle artikelen'; kruimelpad Home > Inspiratie (pagina) > Alle artikelen, artikel Home > Inspiratie > titel; zoeken: 'Zoeken' in plaats van de zoekkop met de term
_bc_oud = "{% if blog.handle == 'trends' %}Inspiratie{% else %}{{ blog.title }}{% endif %}"
_patch_out("snippets/breadcrumb.liquid", [
    ("        {% elsif template.name == 'blog' %}\n          {{ separator }}\n",
     "        {% elsif template.name == 'blog' %}\n          {{ separator }}\n          {% if blog.handle == 'trends' %}<a href=\"/pages/inspiratie\" class=\"m-breadcrumb--item\">Inspiratie</a>{{ separator }}{% endif %}\n", 1),
    ("            <a href=\"{{ blog.url }}\" class=\"m-breadcrumb--item\">" + _bc_oud + "</a>\n            {{ separator }}\n            <span class=\"m-breadcrumb--item m-breadcrumb--item-current\">",
     "            <a href=\"{{ blog.url }}\" class=\"m-breadcrumb--item\">{% if blog.handle == 'trends' %}Alle artikelen{% else %}{{ blog.title }}{% endif %}</a>\n            {{ separator }}\n            <span class=\"m-breadcrumb--item m-breadcrumb--item-current\">", 1),
    ("            <span class=\"m-breadcrumb--item-current m-breadcrumb--item\">" + _bc_oud + "</span>\n",
     "            <span class=\"m-breadcrumb--item-current m-breadcrumb--item\">{% if blog.handle == 'trends' %}Alle artikelen{% else %}{{ blog.title }}{% endif %}</span>\n", 1),
    ("          <a href=\"{{ blog.url }}\" class=\"m-breadcrumb--item\">" + _bc_oud + "</a>\n          {{ separator }}\n          <span class=\"m-breadcrumb--item-current m-breadcrumb--item\">{{ article.title }}</span>",
     "          <a href=\"{% if blog.handle == 'trends' %}/pages/inspiratie{% else %}{{ blog.url }}{% endif %}\" class=\"m-breadcrumb--item\">" + _bc_oud + "</a>\n          {{ separator }}\n          <span class=\"m-breadcrumb--item-current m-breadcrumb--item\">{{ article.title }}</span>", 1),
    ("        {% elsif template contains 'search' %}\n", "        {% elsif template.name == 'list-collections' %}\n          {{ separator }}\n          <span class=\"m-breadcrumb--item-current m-breadcrumb--item\">Collectie</span>\n\n        {% elsif template contains 'search' %}\n", 1),
    ("          <span class=\"m-breadcrumb--item-current m-breadcrumb--item\">\n            {{- 'general.search.heading' | t: count: search.results_count, terms: search.terms -}}\n          </span>\n",
     "          <span class=\"m-breadcrumb--item-current m-breadcrumb--item\">Zoeken</span>\n", 1)])
log("snippets/breadcrumb.liquid", "Ronde 9b (oogronde 37 en 9): blog 'trends': Home > Inspiratie > Alle artikelen, met Inspiratie als link naar /pages/inspiratie (met een tag: Home > Inspiratie > Alle artikelen > tag); artikel: Home > Inspiratie > titel, Inspiratie naar /pages/inspiratie; zoekpagina: 'Zoeken' als laatste kruimel; /collections: 'Collectie', gelijk aan de h1 en het menu.")
_patch_out("sections/blog-template.liquid", [
    ("{%- if blog.handle == 'trends' -%}{%- assign blog_kop = 'Inspiratie' -%}{%- endif -%}",
     "{%- if blog.handle == 'trends' -%}{%- assign blog_kop = 'Alle artikelen' -%}{%- if current_tags != blank -%}{%- assign blog_kop = 'Artikelen' -%}{%- endif -%}{%- endif -%}", 1)])
log("sections/blog-template.liquid", "Ronde 9b (oogronde 37): de h1 van /blogs/trends is 'Alle artikelen' (was 'Inspiratie', net als de pagina /pages/inspiratie); met een tag 'Artikelen: <tag>'.")
# 20, 21: zoekpagina
_patch_out("sections/page-search.liquid", [
    ("    <div class=\"{{ container }}\">\n      <div class=\"m-page-header m:flex m:flex-col m:items-center\">\n        {% if search.performed %}\n          <h1 class=\"m-page-header__title\">\n            {{ 'general.search.results_with_count' | t: terms: search.terms, count: search.results_count }}\n          </h1>\n        {% else %}\n",
     "    {%- liquid\n      assign inh_filter_actief = false\n      for filter in search.filters\n        if filter.active_values.size > 0 or filter.min_value.value != nil or filter.max_value.value != nil\n          assign inh_filter_actief = true\n        endif\n      endfor\n      assign inh_toon_raster = false\n      if search.performed\n        if search.results_count > 0 or inh_filter_actief\n          assign inh_toon_raster = true\n        endif\n      endif\n    -%}\n"
     "    <div class=\"m-page-header inhuys-kop m:text-left\">\n      {%- render 'breadcrumb', container: container, justify: 'start', animated: false, animation_effect: 'none' -%}\n      <div class=\"{{ container }}\">\n        {% if search.performed and search.results_count == 0 %}\n          <h1 class=\"m-page-header__title\">{{ 'general.search.no_results' | t }} \"{{ search.terms | escape }}\"</h1>\n        {% elsif search.performed %}\n          <h1 class=\"m-page-header__title\">\n            {{ 'general.search.results_with_count' | t: terms: search.terms, count: search.results_count }}\n          </h1>\n        {% else %}\n", 1),
    ("            placeholder=\"{{ 'general.search.placeholder_short' | t }}\"\n", "            value=\"{{ search.terms | escape }}\"\n            placeholder=\"{{ 'general.search.placeholder_short' | t }}\"\n", 1),
    ("          </button>\n        </form>\n      </div>\n    </div>\n    {% if search.performed %}\n",
     "          </button>\n        </form>\n        {% if search.performed and search.results_count == 0 %}\n          <p class=\"inhuys-zoek-leeg\">{{ 'general.search.no_results_html' | t: terms: search.terms }}</p>\n        {% endif %}\n      </div>\n    </div>\n    {% if inh_toon_raster %}\n", 1),
    ("  {% if section.settings.show_sorting %}\n    {%- render 'sort-by-mobile', results: search -%}\n  {% endif %}\n{% endpaginate %}\n<script>\n",
     "  {% if section.settings.show_sorting and inh_toon_raster %}\n    {%- render 'sort-by-mobile', results: search -%}\n  {% endif %}\n{% endpaginate %}\n{% if inh_toon_raster %}\n<script>\n", 1),
    ("                        <span class=\"m-search-item-page--badge\">Page</span>\n", "                        <span class=\"m-search-item-page--badge\">Pagina</span>\n", 1),
    ("  }\n</script>\n{% schema %}", "  }\n</script>\n{% endif %}\n{% schema %}", 1)])
log("sections/page-search.liquid", "Ronde 9b (oogronde 9, 20, 21): kop van de zoekpagina als op de andere sjablonen (kruimelpad linksboven, h1 en zoekveld links); het zoekveld houdt de zoekterm; bij nul resultaten de kop 'Geen resultaten voor \"...\"' met een regel en een link naar /collections, zonder Filter, sortering en '0 producten' (met een actief filter blijven de filters staan, zodat je ze kunt wissen); het script van de filters laadt alleen als er resultaten zijn (gaf op de lege zoekpagina 'Cannot read properties of null (reading addEventListener)'). Het label bij een gevonden pagina heet 'Pagina' (was 'Page').")
# 21: zoeklade bij nul resultaten: dezelfde melding
_patch("sections/predictive-search.liquid", [
    ("    data-search-items-wrapper\n    class=\"m-search-result\"\n  >\n",
     "    data-search-items-wrapper\n    class=\"m-search-result\"\n  >\n    {%- assign inh_totaal = first_column_results_size | plus: predictive_search.resources.products.size -%}\n    {%- if inh_totaal == 0 -%}\n      <p class=\"inhuys-zoek-leeg\">{{ 'general.search.no_results' | t }} \"{{ predictive_search.terms | escape }}\". {{ 'general.search.no_results_html' | t: terms: predictive_search.terms }}</p>\n    {%- endif -%}\n", 1)])
log("sections/predictive-search.liquid", "Ronde 9b (oogronde 21): de zoeklade toont bij nul resultaten dezelfde melding als de zoekpagina ('Geen resultaten voor \"...\"' met een link naar /collections); stond alleen 'Resultaten voor \"...\"'. Bron toegevoegd aan data/theme-origineel.")
# 23: onderbalk: 'Collectie' naar /collections (zoals in het menu); labels voor schermlezers in het Nederlands in de bron
_patch("sections/mobile-sticky-bar.liquid", [
    ("        <a href=\"{{ routes.root_url }}\" aria-label=\"product\">", "        <a href=\"{{ routes.root_url }}\" aria-label=\"Home\">", 1),
    ("        <a href=\"{{ routes.all_products_collection_url }}\" aria-label=\"collection\">", "        <a href=\"{{ routes.collections_url }}\" aria-label=\"Collectie\">", 1)])
log("sections/mobile-sticky-bar.liquid", "Ronde 9b (oogronde 23): 'Collectie' in de onderbalk gaat naar /collections, zoals 'Collectie' in het menu (ging naar /collections/all); de labels voor schermlezers staan in de bron ('Home', 'Collectie'). Bron toegevoegd aan data/theme-origineel.")
# 25: de sectie voor app-blokken kan een regel onder de kop tonen (de snippet index-section-header kende 'description' al)
_patch("sections/apps.liquid", [
    ("      \"id\": \"subheading\",\n      \"label\": \"Subheading\"\n    },\n",
     "      \"id\": \"subheading\",\n      \"label\": \"Subheading\"\n    },\n    {\n      \"type\": \"richtext\",\n      \"id\": \"description\",\n      \"label\": \"Description\"\n    },\n", 1)])
log("sections/apps.liquid", "Ronde 9b (oogronde 25): nieuwe instelling 'description' (regel onder de kop), zodat de zin bij 'Plan een adviesgesprek' onder de kop kan staan in plaats van als bovenregel. Bron toegevoegd aan data/theme-origineel.")
# Kaartswatches: de kleurrondjes op de kaart lazen alleen een optie die gelijk is aan de instelling pcard_option_name ('Color', hoofdletterongevoelig); 'Kleur' en 'kleur' tellen nu ook
_patch_out("snippets/product-card-option.liquid", [
    ("assign option_name = option.name | downcase\n",
     "assign option_name = option.name | downcase\n    if option_name == 'kleur' and pcard_option_name_setting_downcase == 'color'\n      assign option_name = 'color'\n    endif\n", 2)])
log("snippets/product-card-option.liquid", "Ronde 9b (kaartswatches): de kleurrondjes op de productkaart lezen ook een optie die 'Kleur' of 'kleur' heet (naast 'Color' en 'color'); bij draaistoel-pebble stonden daardoor geen rondjes.")
# 7: beleidspagina's (opbouw van Shopify) krijgen het kruimelpad boven de titel
_patch_out("layout/theme.liquid", [
    ("      {{ content_for_layout }}\n",
     "      {%- if request.page_type == 'policy' -%}{%- render 'breadcrumb', container: 'container-fluid', justify: 'start' -%}{%- endif -%}\n      {{ content_for_layout }}\n", 1)])
log("layout/theme.liquid", "Ronde 9b (oogronde 7 en 9): beleidspagina's (/policies/...) krijgen het kruimelpad linksboven, boven de titel; de opbouw van de pagina zelf komt van Shopify, de stijl staat in inhuys.css sectie 23.")
# Teksten
# Teksten: LOC bovenaan (zoeken, contactformulier, account)
log("locales/nl.json", "Ronde 9b (oogronde 4, 21, 22): 'Verstuur bericht' op de knop van het contactformulier (was 'Bevestig nu'); de melding na het versturen in de je-vorm ('Bedankt voor je bericht. We reageren binnen twee werkdagen.'); 'Mijn account', 'Account' en 'Inloggen' (waren 'Mijn rekening', 'Rekening', 'Log in'); zoeken: 'Populaire zoekopdrachten' met hoofdletter, '85 resultaten voor \"bank\"', 'Geen resultaten voor' en de regel 'Probeer een andere zoekterm of bekijk de collectie.' met een link naar /collections.")
# 22: geen keuzelijst voor taal en land in het menu op de telefoon (één taal, één land)
_hg9 = json.loads(_out("sections/header-group.json"))
assert _hg9["sections"]["header"]["settings"]["mb_show_language_switcher"] is True
_hg9["sections"]["header"]["settings"].update({"mb_show_language_switcher": False, "mb_show_country_selector": False})
dump("sections/header-group.json", _hg9)
log("sections/header-group.json", "Ronde 9b (oogronde 22): geen keuzelijst voor taal en land onder in het menu op de telefoon (mb_show_language_switcher en mb_show_country_selector uit): de winkel heeft één taal en één land.")
# 8, 25: homepage
_ix9 = json.loads(_out("templates/index.json"))
assert _ix9["sections"]["blog_posts_pyG6yW"]["settings"]["container"] == "w-full"
_ix9["sections"]["blog_posts_pyG6yW"]["settings"]["container"] = "container-fluid"
_ap9 = _ix9["sections"]["apps_6qnUth"]["settings"]
assert _ap9["subheading"] == "Vul het formulier in; we reageren binnen twee werkdagen."
_ap9["description"] = "<p>" + _ap9["subheading"] + "</p>"
_ap9["subheading"] = "Online of in de showroom"
dump("templates/index.json", _ix9)
log("templates/index.json", "Ronde 9b (oogronde 8 en 25): de sectie 'Inspiratie' heeft dezelfde breedte als de andere secties (container-fluid, was volle breedte); boven 'Plan een adviesgesprek' staat de korte bovenregel 'Online of in de showroom' en de zin 'Vul het formulier in; we reageren binnen twee werkdagen.' staat onder de kop. De koppen krijgen één maat in inhuys.css.")
# 32: contact: elk gegeven één keer. Keuze: van de paginatekst alleen de eerste alinea (de inleiding), daarna de lijst met iconen en het formulier in dezelfde kolom; de sectie contact-form van het thema vervalt
_pc9 = json.loads(_out("templates/page.contact.json"))
assert _pc9["order"] == ["main", "contact-form"]
_pc9["sections"] = {"main": {"type": "inhuys-pagina", "settings": {"tekst_deel": "inleiding", "toon_contact": True, "toon_contactformulier": True}}}
_pc9["order"] = ["main"]
dump("templates/page.contact.json", _pc9)
log("templates/page.contact.json", "Ronde 9b (oogronde 4 en 32): elk gegeven één keer: h1, de eerste alinea van de paginatekst als inleiding, de lijst met iconen (e-mail, WhatsApp, adres, showroom; sinds ronde 10 zonder telefoonregel) en het formulier 'Stuur een bericht' in dezelfde kolom. De rest van de paginatekst (adres, 'Showroom bezoeken', 'Advies voor je huis') toont dit sjabloon niet meer en de sectie contact-form van het thema (eigen inleiding met telefoonnummer, vinkje 'Bewaar mijn naam ...') is weg. De paginatekst in Shopify is niet gewijzigd.")
# 7: /pages/inspiratie op de leespagina (was sectie 'page' van Minimog: h1 gecentreerd, h2 groter dan h1, tekst over de volle breedte, zwarte links)
_pi9 = json.loads(_out("templates/page.inspiratie.json"))
assert _pi9["sections"]["main"]["type"] == "page"
_pi9["sections"]["main"] = {"type": "inhuys-pagina", "settings": {}}
dump("templates/page.inspiratie.json", _pi9)
log("templates/page.inspiratie.json", "Ronde 9b (oogronde 7): /pages/inspiratie gebruikt de leespagina inhuys-pagina: kruimelpad linksboven, h1 links (40 px) en groter dan de h2 (28 px), tekst in een kolom van hoogstens 780 px, links in het merkbruin.")
# 29: /pages/collecties: inleiding (eerste alinea) onder de h1, dan de tegels zonder tweede kop, dan de rest van de tekst
_pk9 = json.loads(_out("templates/page.collecties.json"))
assert _pk9["sections"]["kop"]["settings"] == {"toon_tekst": False} and _pk9["sections"]["tekst"]["settings"] == {"toon_kop": False, "toon_kruimel": False}
_pk9["sections"]["kop"]["settings"] = {"tekst_deel": "inleiding"}
_pk9["sections"]["tekst"]["settings"] = {"toon_kop": False, "toon_kruimel": False, "tekst_deel": "rest"}
_cl9 = [v for k, v in _pk9["sections"].items() if k.startswith("collection_list")][0]["settings"]
assert _cl9["heading"] == "Collectie" and _cl9["padding_top"] == 50
_cl9.update({"heading": "Alle collecties", "custom_class": "inhuys-kop-verborgen", "padding_top": 16})
dump("templates/page.collecties.json", _pk9)
log("templates/page.collecties.json", "Ronde 9b (oogronde 29): de eerste alinea van de paginatekst staat als inleiding direct onder de h1, daarna de tegels zonder de zichtbare tweede kop 'Collectie' en zonder de lege ruimte (de kop 'Alle collecties' blijft verborgen staan voor schermlezers en de kopreeks, klasse inhuys-kop-verborgen), daarna de rest van de tekst (één keer).")
# 33, 28: adviespagina: één uitleg per dienst, één knopstijl, koppen in één gewicht
_pa9 = json.loads(_out("templates/page.interieuradvies.json"))
assert _pa9["sections"]["breadcrumb_4A3C6A"]["settings"]["container"] == "w-full"
_pa9["sections"]["breadcrumb_4A3C6A"]["settings"]["container"] = "container-fluid"
_k3d = _pa9["sections"]["custom_content_rVw6MQ"]["blocks"]["text_card_with_image_UQL9Jn"]["settings"]
_kfl = _pa9["sections"]["custom_content_rVw6MQ"]["blocks"]["text_card_with_image_B87UDz"]["settings"]
assert _k3d["title"] == "<strong>3D-interieurontwerp compleet</strong>" and _kfl["title"] == "<strong>Flitsadvies</strong>"
_k3d.update({"title": "3D-interieurontwerp compleet", "text": "<p>Een ruimte of een heel huis in 3D, prijs op aanvraag.</p>"})
_kfl.update({"title": "Flitsadvies", "text": "<p>Eén vraag, één uur, gratis.</p>"})
assert _k3d["button_style"] == "m-button--primary" and _kfl["button_style"] == "m-button--primary"
_rt9 = _pa9["sections"]["rich_text_67JWrW"]
assert _rt9["blocks"]["button_fUXDbx"]["settings"]["button_style"] == "m-button--link"
del _rt9["blocks"]["button_fUXDbx"]
_rt9["block_order"] = [b for b in _rt9["block_order"] if b != "button_fUXDbx"]
assert _pa9["sections"]["favorite_product_slider_ydVL4g"].get("disabled") is not True
_pa9["sections"]["favorite_product_slider_ydVL4g"]["disabled"] = True
_fm9 = _pa9["sections"]["17709804707992f0a4"]["blocks"]["forms_inline_HLjiQR"]["settings"]
assert _fm9["button_background_color"] == "#202020"
_fm9.update({"button_background_color": "#695b4d", "links_color": "#695b4d"})
dump("templates/page.interieuradvies.json", _pa9)
log("templates/page.interieuradvies.json", "Ronde 9b (oogronde 9, 28, 33): kruimelpad op de linkerrand van de site; de twee kaarten zijn een korte verwijzing (titel zonder vet, één regel, knop naar het formulier); het blok 'Kort advies met direct resultaat' onderaan staat uit (Flitsadvies stond er drie keer, het moodboard twee keer); de knop 'Plan een gesprek' direct boven het formulier vervalt; de knop van het formulier is gevuld bruin (#695b4d, was #202020), zoals de twee knoppen in de kaarten. De paginatekst staat één keer en is niet gewijzigd.")
log("assets/inhuys.js", "Ronde 9b: het sleepblokje van de voor-na-foto op de homepage heet 'Sleep om te vergelijken' (label voor schermlezers, was 'Drag'); de knop onder de filters op de zoekpagina zegt 'Toon N resultaten'.")
log("assets/inhuys.css", "Ronde 9b (oogronde 7 tot en met 10, 19 tot en met 30, 32, 33): één linkerrand (de smalle houder van het thema krijgt de maat van de brede); één paginakop (h1 links, 40 px en 32 px op de telefoon) voor winkelwagen, blog, /collections, zoeken, collectie, leespagina's en beleid; collectietitel in gewone letters; beleidspagina's in een kolom van 780 px met bruine links en een h2 kleiner dan de h1; laatste rij tegels gecentreerd; homepagekoppen één maat; streep in de bovenbalk direct onder de tekst; adres in de voet met de regelhoogte van de tekst eromheen; geen taalkeuze bij één taal; onderbalk met vier even grote iconen; paginering op één regel op de telefoon met de actieve pagina in het merkbruin; zoekpagina en zoeklade (ruimte onder het veld, melding bij nul resultaten, één telling); contactformulier in de leeskolom; koppen van de kaarten op de adviespagina niet vet.")

# ---------------- Spoor C · ronde 10 (22 december 2026, opdracht data/tmp/c/opdracht-10.md: niet bellen, ander beeld bij interieuradvies, testrun 6) ----------------
# Stijl: inhuys.css sectie 24. Script: inhuys.js (kop met ' · '). Bronnen: thema/onderdelen/inhuys-beeldtekst (nieuw), inhuys-pagina, inhuys-schema.
# A: niet bellen (besluit eigenaar 21 december 2026). Bovenaan dit bestand: contact_phone_number leeg, de voet zonder tel:-regel, het masker voor tel: weg.
# Bovenbalk: waar het telefoonnummer stond staat 'WhatsApp' met het icoon, als link naar wa.me; e-mail blijft. De schakelaar show_phone_numb van het thema blijft aan en toont nu deze link.
_tb10 = open(f"{SRC}/snippets/header__topbar.liquid", encoding="utf-8").read()
assert _tb10.count("tel:") == 1
_i10 = _tb10.index('<a href="tel:{{ settings.contact_phone_number }}"'); _j10 = _tb10.index("</a>", _i10) + len("</a>")
_tb10 = (_tb10[:_i10] + '<a href="https://wa.me/31612932148" class="m-topbar__link m-topbar__whatsapp">\n'
         "                {%- render 'inhuys-icoon', naam: 'whatsapp', maat: 16, klasse: 'm-svg-icon' -%}\n"
         "                <span>WhatsApp</span>\n              </a>" + _tb10[_j10:])
assert "tel:" not in _tb10 and "contact_phone_number" not in _tb10
dump("snippets/header__topbar.liquid", _tb10, as_json=False)
log("snippets/header__topbar.liquid", "Ronde 10 (niet bellen): in de bovenbalk staat 'WhatsApp' met het WhatsApp-icoon (inhuys-icoon) als link naar https://wa.me/31612932148 op de plek van het telefoonnummer met tel:-link; het e-mailadres blijft. Nieuw in de build (bron stond al in data/theme-origineel).")
log("config/settings_data.json", "Ronde 10 (niet bellen): contact_phone_number leeg; het nummer staat alleen nog bij WhatsApp. (H run 6, punt 1) de oogknop op de productkaart uit (show_quickview_button) en de knop 'Kies opties' gaat naar de productpagina (select_option_button_action: link) in plaats van naar de snelle weergave.")
log("sections/footer-group.json", "Ronde 10 (niet bellen): de telefoonregel met tel:-link is weg uit het showroomblok; de WhatsApp-regel toont 'WhatsApp: +31 6 12932148' (link naar wa.me).")
log("sections/inhuys-pagina.liquid", "Ronde 10 (niet bellen): de contactlijst heeft geen telefoonregel meer; de WhatsApp-regel toont 'WhatsApp: +31 6 12932148'. Het veld voor het telefoonnummer van de klant in het formulier blijft als vrij veld, met het label 'Telefoonnummer (optioneel, voor WhatsApp)' (locales/nl.json).")
log("snippets/inhuys-schema.liquid", "Ronde 10 (niet bellen): geen telephone meer in de LocalBusiness-markup.")
log("layout/theme.liquid", "Ronde 10 (niet bellen): meta-omschrijving van /policies/contact-information zonder 'bel': 'Contactgegevens van InHuys: stuur een WhatsApp, een e-mail of een bericht. ...'.")
_sd10 = json.loads(_out("config/settings_data.json"))
assert _sd10["current"]["contact_phone_number"] == ""
_sd10["current"].update({"show_quickview_button": False, "select_option_button_action": "link"})
dump("config/settings_data.json", _sd10)

# B: ander beeld bij interieuradvies (voorstel plannen/site-compleet/D-adviesbeeld.md). De alt staat in het sjabloon; de alt van het bestand in Shopify blijft ongemoeid (regel 4).
dump("sections/inhuys-beeldtekst.liquid", _bron("inhuys-beeldtekst", "inhuys-beeldtekst.liquid"), as_json=False)
log("sections/inhuys-beeldtekst.liquid", "Nieuw (ronde 10): sectie met tekst en één vierkant beeld ernaast (eigen alt-tekst en brandpunt van de uitsnede in het sjabloon), of alleen tekst als er geen beeld is; de tekst gebruikt de klassen van Minimog 'image-with-text'. Bron thema/onderdelen/inhuys-beeldtekst/.")
_ix10 = json.loads(_out("templates/index.json"))
_od10 = _ix10["sections"]["custom_content_KiFzqG"]["blocks"]["text_ADAEHz"]["settings"]
assert _ix10["sections"]["custom_content_KiFzqG"]["type"] == "custom-content" and _od10["title"] == "Ontwerp dat past"
_ix10["sections"]["custom_content_KiFzqG"] = {"type": "inhuys-beeldtekst", "settings": {
    "image": "shopify://shop_images/IMG_2144.jpg", "beeld_alt": "Woonkamer met een wand van donker marmer, haard en televisie tussen donkere maatwerkkasten", "beeld_x": 57, "beeld_rechts": False,
    "sub_title": _od10["subheading"], "title": _od10["title"], "text": _od10["text"], "button_label": _od10["button_label"], "button_link": _od10["button_link"], "button_style": "m-button--link",
    "padding_top": 40, "padding_bottom": 40}}
_sh10 = _ix10["sections"]["showroom"]["settings"]
assert _ix10["sections"]["showroom"]["type"] == "image-with-text" and _sh10["image"].endswith("Kopie_van_Schetsindeling_meubels.jpg")
_ix10["sections"]["showroom"] = {"type": "inhuys-beeldtekst", "settings": {
    "beeld_alt": "", "beeld_x": 50, "beeld_rechts": False,
    "sub_title": _sh10["sub_title"], "title": _sh10["title"], "text": _sh10["text"], "button_label": _sh10["button_label"], "button_link": _sh10["button_link"], "button_style": "m-button--primary",
    "padding_top": 40, "padding_bottom": 40}}
dump("templates/index.json", _ix10)
log("templates/index.json", "Ronde 10 (beeld bij interieuradvies): 'Ontwerp dat past' is de sectie inhuys-beeldtekst met IMG_2144.jpg als één vierkant beeld (brandpunt 57 %, zodat de fotolijstjes rechts buiten beeld vallen; alt in het sjabloon) in plaats van de voor-na-schuif met een sfeerbeeld van een leverancier; de tekst staat links uitgelijnd naast de foto op de lijnen van 'Ik ben Sylvana' (H run 6, punt 4: de tekst begon 7 px naast de foto). 'Showroom in Purmerend' is dezelfde sectie zonder beeld: het moodboard is weg en het blok is een gecentreerd tekstblok tot er een showroomfoto is. Teksten en knoppen ongewijzigd.")
_pa10 = json.loads(_out("templates/page.interieuradvies.json"))
_he10 = _pa10["sections"]["image_with_text_2_pwc7gk"]["settings"]
assert _he10["image"] == "shopify://shop_images/Foto_Syl.jpg" and _he10["custom_class"] == "inhuys-hero-inleiding" and _he10["text_alignment_mobile"] == "center"
_he10.update({"image": "shopify://shop_images/Keizersgracht_213A-29.jpg", "image_alt": "Woonkamer met hanglampen, een hoge glazen pui en een ronde salontafel",
              "custom_class": "inhuys-hero-inleiding inhuys-hero-16x9", "text_alignment_mobile": "left"})
# C3 (H run 6, punt 3): de tussenkop niet cursief; de tekst in het zandkleurige blok links
_tk10 = _pa10["sections"]["rich_text_rWADei"]["blocks"]["text_ndthVd"]["settings"]
assert _tk10["text"] == "<h2><em>Kies de vorm die bij je vraag past</em></h2>"
_tk10["text"] = "<h2>Kies de vorm die bij je vraag past</h2>"
assert _pa10["sections"]["rich_text_67JWrW"]["settings"]["content_alignment"] == "center"
_pa10["sections"]["rich_text_67JWrW"]["settings"]["content_alignment"] = "left"
dump("templates/page.interieuradvies.json", _pa10)
log("templates/page.interieuradvies.json", "Ronde 10: (beeld) de hero toont Keizersgracht_213A-29.jpg in plaats van het gezinsportret, met de alt in het sjabloon (image_alt) en de klasse inhuys-hero-16x9, zodat de hero de hoogte van 16:9 houdt (het bestand is 3:2). (H run 6, punt 3) de tussenkop 'Kies de vorm die bij je vraag past' is niet meer cursief; de inleiding in de hero staat op de telefoon links (text_alignment_mobile) en de tekst in het zandkleurige blok links (content_alignment), zoals op de andere tekstpagina's.")
_patch_out("sections/image-with-text-2.liquid", [
    ("    assign aspect_ratio_mobile = background_image_mobile.aspect_ratio | default: 1\n",
     "    assign aspect_ratio_mobile = background_image_mobile.aspect_ratio | default: 1\n    if section.settings.custom_class contains 'inhuys-hero-16x9'\n      assign aspect_ratio = 1.778\n      assign aspect_ratio_mobile = 1.778\n    endif\n", 1),
    ("                    alt: background_image.alt\n", "                    alt: inh_alt\n", 1),
    ("                  assign image_height = background_image.width | divided_by: background_image.aspect_ratio | round\n",
     "                  assign image_height = background_image.width | divided_by: background_image.aspect_ratio | round\n                  assign inh_alt = section.settings.image_alt | default: background_image.alt\n", 1),
    ('    {\n      "type": "image_picker",\n      "id": "image",\n      "label": "Image"\n    },\n',
     '    {\n      "type": "image_picker",\n      "id": "image",\n      "label": "Image"\n    },\n    {\n      "type": "text",\n      "id": "image_alt",\n      "label": "Image alt text"\n    },\n', 1)])
log("sections/image-with-text-2.liquid", "Ronde 10 (beeld bij interieuradvies): nieuwe instelling image_alt (alt-tekst van het beeld in het sjabloon; leeg = de alt van het bestand); met de klasse inhuys-hero-16x9 in custom_class houdt de hero de verhouding 16:9, ook als het bestand een andere verhouding heeft (het beeld vult het vlak met object-fit cover).")

# C (H run 6): 1 productkaart: teksten in LOC bovenaan, oogknop uit (hierboven), stijl in inhuys.css. 5: /cart: kaarten onder 'Recent bekeken' met merkregel. 10: label 'Materiaal'.
log("locales/nl.json", "Ronde 10: (H run 6, punt 1) knop op de productkaart 'In winkelwagen' (was 'Snel toevoegen') en 'Kies opties' (was 'selecteer opties'); de snelle weergave heet 'Snel bekijken' (was 'Snelle kijk'; de oogknop staat uit). (niet bellen) het veld in het contactformulier heet 'Telefoonnummer (optioneel, voor WhatsApp)'.")
_ct10 = json.loads(_out("templates/cart.json"))
assert "show_vendor" not in _ct10["sections"]["recent-viewed-products"]["settings"]
_ct10["sections"]["recent-viewed-products"]["settings"]["show_vendor"] = True
dump("templates/cart.json", _ct10)
log("templates/cart.json", "Ronde 10 (H run 6, punt 5): de kaarten onder 'Recent bekeken' op de winkelwagenpagina hebben de merkregel (show_vendor aan), zoals op de productpagina.")
_pj10 = json.loads(_out("templates/product.json"))
_sp10 = _pj10["sections"]["main"]["blocks"]["specificaties_inhuys"]["settings"]
_sp10_oud = "{%- assign inh_label = 'Materiaal frame' -%}{%- endif -%}{%- endfor -%}{%- endif -%}{%- endif -%}{%- endif -%}<tr><th>{{ inh_label }}</th>"
_sp10_nieuw = ("{%- assign inh_label = 'Materiaal frame' -%}{%- endif -%}{%- endfor -%}{%- endif -%}{%- endif -%}"
               "{%- elsif k == 'materiaal_bekleding' -%}"
               "{%- assign inh_typen = 'Vazen|Windlichten|Verlichting|Kunstplanten|Decoratie|Kinderkamer' | split: '|' -%}"
               "{%- if inh_typen contains product.type and product.metafields.inhuys.materiaal_frame == blank -%}"
               "{%- assign inh_label = 'Materiaal' -%}"
               "{%- if product.type == 'Kinderkamer' -%}{%- assign inh_titel = product.title | append: ' ' | append: product.handle | downcase -%}{%- assign inh_meubels = 'bank|stoel|tafel|bed|kruk|kast|fauteuil|poef|zitzak|bureau' | split: '|' -%}"
               "{%- for inh_m in inh_meubels -%}{%- if inh_titel contains inh_m -%}{%- assign inh_label = 'Materiaal bekleding' -%}{%- endif -%}{%- endfor -%}{%- endif -%}"
               "{%- endif -%}"
               "{%- endif -%}<tr><th>{{ inh_label }}</th>")
assert _sp10["custom_liquid"].count(_sp10_oud) == 1
_sp10["custom_liquid"] = _sp10["custom_liquid"].replace(_sp10_oud, _sp10_nieuw)
dump("templates/product.json", _pj10)
log("templates/product.json", "Ronde 10 (H run 6, punt 10): specificatietabel: heeft een product alleen 'Materiaal bekleding' (geen 'Materiaal frame') en is het geen meubel (producttypen Vazen, Windlichten, Verlichting, Kunstplanten, Decoratie en Kinderkamer zonder meubelwoord in titel of handle), dan heet het label 'Materiaal' (kussen-luuma: 'Materiaal: Katoen'). Meubels houden 'Materiaal bekleding'.")
log("assets/inhuys.js", "Ronde 10 (H run 6, punt 3): een kop met ' · ' in de tekst van de adviespagina ('3D-interieurontwerp compleet · prijs op aanvraag') krijgt het deel na de punt op een eigen regel in kleinere letter; de tekst van de kop blijft gelijk.")
log("assets/inhuys.css", "Ronde 10: bovenbalk met het WhatsApp-icoon; het masker voor tel:-links in de voet is weg; sectie inhuys-beeldtekst (vierkant beeld naast tekst, of alleen tekst); hero van de adviespagina met een iets donkerder laag (0,58) achter de witte tekst; productkaart in zweeftoestand: één bruine knop op één regel in plaats van een wit vlak; geen lichte strook onder het zandkleurige blok op /pages/inspiratie en /pages/interieuradvies (het formulier van de adviespagina staat op hetzelfde zand); tekst in het zandkleurige blok van de adviespagina links in een kolom van 780 px; 'Opmerking' en 'Kortingscode' op /cart op desktop met het icoon vóór de tekst.")

# ---------------- Spoor C · ronde 12 (23 december 2026, bron: testrun 8, `H-test.md` "Achtste run", punt 1 tot en met 3) ----------------
# 1: de zoeklade riep snippets/product-prices aan met use_variant (prijs van de eerste leverbare variant, nooit 'Vanaf'); de kaart (snippets/product-card-1.liquid) roept
#    dezelfde snippet aan met is_product_card (laagste prijs, 'Vanaf' als de prijzen verschillen, doorgestreepte prijs van het product). De lade doet nu dezelfde aanroep als de kaart.
# 2: 'Uitverkocht' in de lade als eigen regel onder de prijs (het beeld is 70 px breed); stond als label van het thema over het beeld.
_patch_out("sections/predictive-search.liquid", [
    ("                    {% unless product.available %}\n                      <span class=\"m:flex m-product-tag m-product-tag--soldout m-gradient m-color-{{ settings.soldout_badge_color_scheme }}\">\n                        {{ 'products.product.sold_out' | t }}\n                      </span>\n                    {% endunless %}\n                  </div>\n",
     "                  </div>\n", 1),
    ("                      {% render 'product-prices', product: product, use_variant: true, show_badges: false %}\n                    </div>\n",
     "                      {% render 'product-prices', product: product, is_product_card: true %}\n                    </div>\n                    {%- unless product.available -%}\n                      <span class=\"inhuys-uitverkocht\">{{ 'products.product.sold_out' | t }}</span>\n                    {%- endunless -%}\n", 1)])
log("sections/predictive-search.liquid", "Ronde 12 (H run 8, punt 1 en 2): de prijs in de zoeklade komt uit dezelfde aanroep als op de productkaart (render 'product-prices' met is_product_card): de laagste prijs met 'Vanaf' als de varianten in prijs verschillen, één bedrag als ze gelijk zijn; stond op de prijs van de eerste leverbare variant zonder 'Vanaf' (Cloud €439,80 tegenover 'Vanaf €249,95' op de kaart). Een product zonder leverbare variant krijgt 'Uitverkocht' als regel onder de prijs (klasse inhuys-uitverkocht); het label van het thema over het beeld van 70 px is weg.")
# 2: label 'Uitverkocht' op de productkaart: de instelling van het thema (snippets/product-card-1.liquid toont het label als product.available false is); de vorm staat in inhuys.css sectie 25.
_sd12 = json.loads(_out("config/settings_data.json"))
assert _sd12["current"]["show_badge_soldout"] is False and "soldout_badge_color_scheme" not in _sd12["current"]
_sd12["current"]["show_badge_soldout"] = True
dump("config/settings_data.json", _sd12)
log("config/settings_data.json", "Ronde 12 (H run 8, punt 2): show_badge_soldout aan: de productkaart van een product zonder leverbare variant toont het label 'Uitverkocht' op het beeld (collectie, zoeken, 'Recent bekeken', homepage, aanbevolen producten). Een product waarvan een deel van de varianten op is krijgt geen label. 'Maak het compleet' toont alleen leverbare producten en heeft geen label nodig.")
log("assets/inhuys.css", "Ronde 12 (H run 8, punt 2): het label 'Uitverkocht' van het thema staat linksboven op het beeld van de kaart als vlak in zand met donkere tekst van 14 px (was een rondje van 54 px midden op de foto met hoofdletters van 10 px); in de zoeklade staat 'Uitverkocht' als regel onder de prijs.")
log("snippets/inhuys-kleurtint.liquid", "Ronde 12 (H run 8, punt 3): 'Goud' en 'Gold' geven oker #a17544, gemeten in het midden van de stof op de foto van de Egg in Goud (was de CSS-kleur gold, felgeel); 'Bruin' geeft het zachte bruin #836953 dat het thema al aan 'brown' gaf (was de CSS-kleur brown, roodbruin; Rock eetkamerstoel); de hele naam 'Zand Wit' geeft zand #9b8978, gemeten op de foto van de Rainbow (werd wit door het laatste woord).")

# ---------------- batches ----------------
files = {}
for rel in ["snippets/header__topbar.liquid", "sections/inhuys-beeldtekst.liquid", "config/settings_data.json", "sections/header-group.json", "sections/footer-group.json", "layout/theme.liquid", "snippets/inhuys-schema.liquid", "snippets/inhuys-uitvoeringen.liquid", "snippets/breadcrumb.liquid",
            "templates/index.json", "templates/page.contact.json", "templates/page.collecties.json", "templates/page.inspiratie.json", "templates/page.interieuradvies.json", "templates/product.json",
            "sections/image-with-text-2.liquid", "sections/header.liquid", "templates/collection.json", "templates/collection.merk-collectie.json", "locales/nl.json",
            "sections/slider.liquid", "snippets/collection-card.liquid", "snippets/header-logo.liquid", "templates/list-collections.json", "templates/cart.json", "templates/blog.json", "snippets/cookie-banner.liquid",
            "snippets/inhuys-kleurnaam.liquid", "snippets/inhuys-variantnaam.liquid", "snippets/product-variant-picker.liquid", "snippets/product-variant-options.liquid", "snippets/swatch-input.liquid", "snippets/sticky-atc.liquid", "snippets/cart-line-item.liquid", "snippets/cart-drawer-item.liquid", "snippets/product-card-option.liquid",
            "snippets/inhuys-icoon.liquid", "snippets/inhuys-vertrouwen.liquid", "sections/inhuys-icoonblok.liquid", "assets/inhuys.js", "assets/inhuys.css", "snippets/scroll-top-button.liquid",
            "snippets/page-title.liquid", "sections/predictive-search.liquid", "sections/mobile-sticky-bar.liquid", "sections/apps.liquid", "snippets/inhuys-categorie.liquid", "sections/inhuys-pagina.liquid", "sections/inhuys-artikel.liquid", "templates/page.json", "templates/page.collecties.json", "templates/index.json", "templates/page.herroepen.json", "templates/article.json", "snippets/social-meta-tags.liquid", "snippets/product-data.liquid", "sections/collection-page-header.liquid", "assets/slideshow.js", "snippets/cart.liquid", "snippets/inhuys-compleet-data.liquid", "snippets/inhuys-compleet.liquid", "assets/inhuys-compleet.js", "assets/inhuys-compleet.css", "snippets/cart-drawer.liquid", "snippets/product-thumbnail.liquid", "snippets/collection-filters-facets.liquid", "templates/collection.json", "sections/blog-template.liquid", "sections/page-search.liquid", "sections/rich-text.liquid", "snippets/inhuys-tagnaam.liquid", "snippets/inhuys-optievolgorde.liquid", "snippets/inhuys-kleurtint.liquid", "sections/cart-template.liquid"]:
    files[rel] = open(f"{OUT}/{rel}", encoding="utf-8").read()
batches = [["config/settings_data.json", "sections/header-group.json", "sections/footer-group.json", "layout/theme.liquid", "snippets/inhuys-schema.liquid"],
           ["templates/index.json", "templates/page.contact.json", "templates/page.collecties.json", "templates/page.inspiratie.json"],
           ["snippets/inhuys-uitvoeringen.liquid", "templates/page.interieuradvies.json", "templates/product.json"],
           ["sections/image-with-text-2.liquid", "sections/header.liquid", "templates/collection.json", "templates/collection.merk-collectie.json", "locales/nl.json"],
           ["sections/slider.liquid", "snippets/collection-card.liquid", "snippets/header-logo.liquid"],
           ["templates/list-collections.json", "templates/cart.json", "templates/blog.json", "snippets/cookie-banner.liquid"],
           ["snippets/inhuys-kleurnaam.liquid", "snippets/inhuys-variantnaam.liquid", "snippets/product-variant-picker.liquid", "snippets/product-variant-options.liquid", "snippets/swatch-input.liquid"],
           ["snippets/sticky-atc.liquid", "snippets/cart-line-item.liquid", "snippets/cart-drawer-item.liquid"],
           ["snippets/product-card-option.liquid"],
           ["snippets/inhuys-icoon.liquid", "snippets/inhuys-vertrouwen.liquid", "sections/inhuys-icoonblok.liquid", "assets/inhuys.js", "assets/inhuys.css", "snippets/scroll-top-button.liquid"]]
for i, b in enumerate(batches, 1):
    v = {"files": [{"filename": f, "body": {"type": "TEXT", "value": files[f]}} for f in b]}
    json.dump(v, open(f"{OUT}/../theme-vars-{i}.json", "w", encoding="utf-8"), ensure_ascii=False)
    print(f"batch {i}: {b} -> {sum(len(files[f]) for f in b)} tekens")
# JSON-validatie van alle json-bestanden
for rel, txt in files.items():
    if rel.endswith(".json"): json.loads(re.sub(r"^/\*.*?\*/\s*", "", txt, flags=re.S))
print("alle JSON valide")
open(f"{OUT}/../theme-changelog.json", "w", encoding="utf-8").write(json.dumps(LOG, ensure_ascii=False, indent=1))
