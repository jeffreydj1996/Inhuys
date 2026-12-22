#!/usr/bin/env python3
"""Site-test (spoor H): meet de voorvertoning van de thema-kopie (of met --live de live winkel) op telefoon en desktop.
Alleen lezen: geen Shopify-mutaties; de winkelwagen van een wegwerpbrowser is het enige dat verandert.

Gebruik (hervatbaar; elke aanroep stopt na --budget seconden en bewaart de stand in data/tmp/h/):
  python3 -I tools/site_test.py --nieuw --budget 500      # eerste deel
  python3 -I tools/site_test.py --budget 500              # volgende delen, tot "klaar"
  python3 -I tools/site_test.py --verslag                 # alleen het verslag opnieuw schrijven
  python3 -I tools/site_test.py --alles                   # ook alle actieve productpagina's
  python3 -I tools/site_test.py --live                    # live winkel zonder voorvertoning
  python3 -I tools/site_test.py --herhaal                 # pagina's met blokkerende fouten opnieuw meten (bevestigt of weerlegt)
  python3 -I tools/site_test.py --afdruk /pad naam [--desktop] [--klik <css>] [--naar <css>] [--zonder-banner] [--hele]   # schermafdruk analyse/schermafdrukken/<datum>/h-<naam>.png
Uitgang 0 zonder blokkerende fouten, 1 met, 2 bij een fout in het script zelf."""
import os, sys, re, json, time, random, datetime, collections, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THEMA = "210233098579"
BASE = "https://www.in-huys.nl"
CHROME = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"
if not os.path.exists(CHROME): CHROME = "/usr/bin/google-chrome"
DATUM = datetime.date.today().isoformat()
TMP = os.path.join(ROOT, "data", "tmp", "h")
AANVAARD = os.path.join(ROOT, "data", "site-test-aanvaard.json")
_OC = os.path.join(ROOT, "data", "orderchamp")
MEDIA = os.path.join(_OC, sorted(f for f in os.listdir(_OC) if re.fullmatch(r"media-\d{4}-\d{2}-\d{2}\.json", f))[-1])  # nieuwste uitlezing (was vast media-2026-12-01.json)
NIETBESTAAND = "/pagina-bestaat-niet-h-test"

ENGELS = ["Add to cart", "Sold out", "Sort by", "Scroll to Top", "Scroll to top", "Your cart", "Continue shopping", "Read more", "Learn more",
          "Shop now", "Add to wishlist", "Quick view", "Out of stock", "In stock", "Skip to content", "Page not found", "Not Found", "Free shipping",
          "View all", "Load more", "Clear all", "Your email", "Email address", "Sign in", "Log in", "Create account", "Shipping calculated",
          "Subscribe to our", "Related products", "You may also like", "Recently viewed", "Customer reviews", "Write a review", "Product description"]
ENGELS_REGEL = ["Search", "Submit", "Cart", "Close", "Next", "Previous", "Share", "Reviews", "Description", "Price", "Reset", "Apply", "Remove",
                "Login", "Subscribe", "Checkout", "Quantity", "Subtotal", "Sale", "Sold", "Vendor", "Availability", "Color", "Size", "Quick shop",
                "Add", "Buy now", "Menu close", "Filter by", "Sort", "Continue", "Back", "Send", "Name", "Message", "Collection", "Collections", "Products", "Shop"]
PLAATSHOUDERS = [r"Collection title", r"Your text here", r"De titel van je bericht", r"lorem ipsum", r"Image caption", r"Example product",
                 r"Product title", r"Your heading here", r"Heading text", r"Tell your brand", r"Add a (?:short )?description", r"Click here to edit", r"Sample product", r"Voorbeeldproduct"]

# ---------------------------------------------------------------- meetscript in de pagina
JS = r"""(mobiel) => {
 const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width>0 && r.height>0 && s.visibility!=='hidden' && s.display!=='none' && s.opacity!=='0'; };
 const sel = e => { let s = e.tagName.toLowerCase(); if (e.id) s += '#'+e.id; const c=[...e.classList].slice(0,2).join('.'); if(c) s+='.'+c; return s; };
 const banner = e => e.closest('#shopify-pc__banner,.m-cookie-banner,#preview-bar-iframe,#PBarNextFrameWrapper');
 const out = {};
 const de = document.documentElement;
 out.overflowX = de.scrollWidth - innerWidth;
 // overloop-veroorzaker
 if (out.overflowX > 1) { let w = null, m = 0; const klem = e => { for (let x = e.parentElement; x && x !== de; x = x.parentElement) { if (/hidden|auto|scroll|clip/.test(getComputedStyle(x).overflowX)) return true; } return false; };
   for (const e of document.body.querySelectorAll('*')) { if (!vis(e) || klem(e)) continue; const r = e.getBoundingClientRect(); if (r.right - innerWidth > m) { m = r.right - innerWidth; w = sel(e) + ' ' + (e.textContent||'').trim().slice(0,20); } } out.overflowEl = (w || 'niet te vinden (alleen ingeklemde elementen)') + ' +' + Math.round(m); }
 out.shopifyTheme = (typeof Shopify !== 'undefined' && Shopify.theme) ? String(Shopify.theme.id) : null;
 out.title = document.title;
 const md = document.querySelector('meta[name=description]'); out.metaDesc = md ? md.content : null;
 out.canonical = (document.querySelector('link[rel=canonical]')||{}).href || null;
 out.ogImage = (document.querySelector('meta[property="og:image"]')||{}).content || null;
 out.robots = (document.querySelector('meta[name=robots]')||{}).content || null;
 const h1 = [...document.querySelectorAll('h1')].filter(h => !banner(h)); out.h1 = h1.length; out.h1Tekst = h1.map(h=>h.textContent.trim().slice(0,60)); out.h1Leeg = h1.filter(h=>!h.textContent.trim()).length;
 const hs = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(h => !banner(h) && vis(h) && !h.closest('.m-cart-drawer,.m-sidebar,.m-megamenu-mobile'));
 out.koppen = hs.map(h => +h.tagName[1]); out.sprongen = [];
 for (let i = 1; i < hs.length; i++) if (+hs[i].tagName[1] > +hs[i-1].tagName[1] + 1) out.sprongen.push('h'+hs[i-1].tagName[1]+' > h'+hs[i].tagName[1]+' ('+hs[i].textContent.trim().slice(0,30)+')');
 // JSON-LD
 out.ld = []; out.ldFout = [];
 for (const s of document.querySelectorAll('script[type="application/ld+json"]')) {
   try { const j = JSON.parse(s.textContent); const items = Array.isArray(j) ? j : (j['@graph'] ? j['@graph'] : [j]);
     for (const it of items) { const t = it['@type']; (Array.isArray(t)?t:[t]).forEach(x => out.ld.push(String(x))); }
   } catch (e) { out.ldFout.push(String(e).slice(0,80) + ' :: ' + s.textContent.slice(0,60).replace(/\s+/g,' ')); }
 }
 out.faqZichtbaar = [...document.querySelectorAll('[class*="faq" i],details')].filter(vis).length > 1 || /veelgestelde/i.test(location.pathname);
 // tekst
 out.tekst = document.body.innerText;
 out.attrTekst = [...document.querySelectorAll('[aria-label],[placeholder],[title],input[type=submit],input[type=button]')].map(e => e.getAttribute('aria-label')||e.getAttribute('placeholder')||e.getAttribute('title')||e.value||'').filter(Boolean);
 out.svgPlaats = [...document.querySelectorAll('svg')].filter(s => vis(s) && /placeholder/i.test(s.getAttribute('class')||'') ).length + [...document.querySelectorAll('[class*="placeholder-svg"]')].filter(vis).length;
 // kleine tekst, tikdoelen, contrast
 out.small = {}; out.tap = {}; out.contrast = {};
 for (const e of document.body.querySelectorAll('*')) {
   if (!vis(e) || banner(e)) continue;
   if (e.closest('script,style,noscript,svg')) continue;
   const own = [...e.childNodes].some(n => n.nodeType===3 && n.textContent.trim().length>0);
   if (!own) continue;
   const fs = parseFloat(getComputedStyle(e).fontSize);
   if (fs >= 1 && fs < 13.99) { const k = sel(e)+' '+fs+' ("'+e.textContent.trim().slice(0,20)+'")'; out.small[k] = (out.small[k]||0)+1; }
 }
 if (mobiel) {
   const regio = {kop:'.m-header', filterbalk:'.m-collection-toolbar--wrapper', koopblok:'.main-product__block-buy_buttons,.main-product__block-variant_picker,.main-product__block-quantity', voet:'.m-footer', onderbalk:'.m-mobile-sticky-bar', vertrouwen:'.inhuys-vertrouwen'};
   for (const [naam, q] of Object.entries(regio)) {
     for (const root of document.querySelectorAll(q)) {
       for (const e of root.querySelectorAll('a[href],button,input:not([type=hidden]),select,summary,[role=button],label,.m-menu-button,.m-hamburger-box')) {
         out.tapGetest = (out.tapGetest||0) + (vis(e) ? 1 : 0);
         if (!vis(e) || banner(e)) continue;
         if (e.matches('.m\\:visually-hidden,.visually-hidden')) continue;
         const r = e.getBoundingClientRect(); if (r.width <= 1) continue;
         if (r.height < 43.5 || r.width < 43.5) {
           const k = naam+' '+sel(e)+' '+Math.round(r.width)+'x'+Math.round(r.height); out.tap[k] = (out.tap[k]||0)+1;
         }
       }
     }
   }
   const bn = document.querySelector('#shopify-pc__banner,.m-cookie-banner');
   if (bn && vis(bn)) out.bannerAandeel = +(bn.getBoundingClientRect().height / innerHeight).toFixed(2);
 }
 const parse = c => { const m = c.match(/rgba?\(([^)]+)\)/); if(!m) return null; const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1}; };
 const lum = ({r,g,b}) => { const f = v => { v/=255; return v<=0.03928? v/12.92 : Math.pow((v+0.055)/1.055,2.4); }; return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b); };
 const bgOf = e => { let layers=[]; for(let x=e; x; x=x.parentElement){ const c=parse(getComputedStyle(x).backgroundColor); if(c&&c.a>0){ layers.push(c); if(c.a>=1) break; } } let base={r:255,g:255,b:255}; for(const c of layers.reverse()){ base={r:c.r*c.a+base.r*(1-c.a), g:c.g*c.a+base.g*(1-c.a), b:c.b*c.a+base.b*(1-c.a)}; } return base; };
 const beeldAchter = e => { for (let x=e; x && x!==document.body; x=x.parentElement) { if (/url\(/.test(getComputedStyle(x).backgroundImage)) return true; } return false; };
 for (const e of document.body.querySelectorAll('*')) {
   if (!vis(e) || banner(e)) continue;
   const own = [...e.childNodes].some(n => n.nodeType===3 && n.textContent.trim().length>0);
   if (!own || e.closest('script,style,noscript,svg')) continue;
   if (getComputedStyle(e).backgroundImage !== 'none' || beeldAchter(e)) continue;
   if (e.closest('.m-slideshow,.m-hero,[class*=slideshow],[class*=hero],[class*=banner]') && e.closest('section') && e.closest('section').querySelector('img,video')) continue; // tekst op beeld: niet meetbaar
   let fg = parse(getComputedStyle(e).color); if(!fg) continue;
   const bg = bgOf(e);
   let op = 1; for (let x=e;x;x=x.parentElement) op *= parseFloat(getComputedStyle(x).opacity);
   if (op < 0.95) continue; const a = fg.a*op; const f2 = {r:fg.r*a+bg.r*(1-a), g:fg.g*a+bg.g*(1-a), b:fg.b*a+bg.b*(1-a)};
   const l1=lum(f2), l2=lum(bg); const cr=(Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05);
   const fs=parseFloat(getComputedStyle(e).fontSize), fw=parseInt(getComputedStyle(e).fontWeight);
   if (fs < 1) continue;
   const need = (fs>=24 || (fs>=18.66 && fw>=700)) ? 3 : 4.5;
   if (cr < need) { const k = sel(e)+' '+cr.toFixed(2)+' ("'+e.textContent.trim().slice(0,24)+'")'; out.contrast[k]=(out.contrast[k]||0)+1; }
 }
 // beelden zonder alt
 out.altOntbreekt = []; out.altLeeg = [];
 for (const i of document.querySelectorAll('img')) {
   if (!vis(i) || banner(i) || i.closest('[aria-hidden=true],.m-cart-drawer')) continue;
   const r = i.getBoundingClientRect(); if (r.width < 40 || r.height < 40) continue;
   if (i.getAttribute('role') === 'presentation') continue;
   const src = (i.currentSrc || i.src || '').split('?')[0].split('/').pop();
   if (!i.hasAttribute('alt')) out.altOntbreekt.push(src); else if (!i.getAttribute('alt').trim()) out.altLeeg.push(src);
 }
 // afgesneden kaartbeelden
 out.kaarten = 0; out.kaartWeg = [];
 for (const c of document.querySelectorAll('.m-product-card__main-image')) {
   const img = c.querySelector('img'); if (!img || !vis(img) || !img.complete || !img.naturalWidth) continue;
   const cr = img.getBoundingClientRect(); const cw = cr.width, ch = cr.height; if (cw < 20 || ch < 20) continue;
   out.kaarten++;
   const fit = getComputedStyle(img).objectFit; if (fit !== 'cover') continue;
   const nw = img.naturalWidth, nh = img.naturalHeight; const s = Math.max(cw/nw, ch/nh);
   const lost = 1 - (cw*ch)/(nw*s*nh*s);
   if (lost > 0.05) out.kaartWeg.push(Math.round(lost*100) + '% ' + (img.currentSrc||img.src).split('?')[0].split('/').pop().slice(0,40));
 }
 // links
 out.links = [];
 for (const a of document.querySelectorAll('a[href]')) {
   let reg = 'inhoud';
   if (a.closest('.m-footer')) reg = 'voet'; else if (a.closest('.m-megamenu-mobile,.m-mobile-menu')) reg = 'menu-mobiel'; else if (a.closest('.m-header')) reg = 'kop';
   else if (a.closest('.m-mobile-sticky-bar')) reg = 'onderbalk'; else if (a.closest('.m-product-card')) reg = 'kaart'; else if (a.closest('nav')) reg = 'menu';
   else if (a.closest('.m-cart-drawer,.m-sidebar')) reg = 'lade';
   out.links.push([a.getAttribute('href'), reg, (a.textContent||a.getAttribute('aria-label')||'').trim().slice(0,40)]);
 }
 out.kaartLinks = [...document.querySelectorAll('.m-product-card__link')].map(a => a.getAttribute('href'));
 return out;
}"""

# ---------------------------------------------------------------- opmaakcontroles (los van JS, zodat de bestaande metingen gelijk blijven)
# dubbel: tekstblok van 120 tekens of meer dat twee keer zichtbaar staat; kap: tekst die 20 px of meer onder of naast een rand met verborgen overloop valt;
# rij: minder dan 12 px tussen een productkaart en de kaart eronder; keuze: gekozen optie breder dan de keuzelijst; hoofdletter: keuzeknop met capitalize.
JS2 = r"""() => {
 const U = {dubbel: [], kap: [], rij: [], keuze: [], hoofdletter: [], stat: {blokken: 0, klemmen: 0, kaarten: 0, keuzelijsten: 0, knoppen: 0}};
 const de = document.documentElement, body = document.body;
 const main = document.querySelector('main') || body;
 const stijl = e => getComputedStyle(e);
 const norm = t => (t || '').replace(/\s+/g, ' ').trim();
 const sel = e => { let s = e.tagName.toLowerCase(); if (e.id) s += '#'+e.id; const c=[...e.classList].slice(0,2).join('.'); if(c) s+='.'+c; return s; };
 const BANNER = '#shopify-pc__banner,.m-cookie-banner,#preview-bar-iframe,#PBarNextFrameWrapper';
 const BUITEN = 'header,footer,.m-header,.m-footer,' + BANNER + ',.m-cart-drawer,.m-sidebar,.m-megamenu-mobile,.m-search-popup,.m-mobile-sticky-bar,.m-sticky-addtocart,[class*=drawer],[class*=popup],[class*=modal],[class*=sticky-bar],[class*=sticky-atc],[role=dialog],script,style,noscript,template,svg,select,iframe';
 const KAART = '.m-product-card,[class*=product-card],[class*=article-card],[class*=collection-card],[class*=blog-card]';
 const SCHUIF = '[class*=slider],[class*=swiper],[class*=carousel],[class*=slideshow],[class*=flickity],[class*=marquee],[class*=scrolling],[class*=ticker],[class*=scroller]';
 // per element: knipt het af (x, y), positie, en is het een houder voor absoluut geplaatste inhoud
 const INFO = new Map();
 const info = x => { let i = INFO.get(x); if (!i) { const s = stijl(x); i = {x: /hidden|clip/.test(s.overflowX), y: /hidden|clip/.test(s.overflowY), pos: s.position, cb: s.position !== 'static' || s.transform !== 'none', op: parseFloat(s.opacity) < 0.05}; INFO.set(x, i); } return i; };
 const vak = e => { const i = info(e); if (!i.v) { const r = e.getBoundingClientRect(); i.v = {l: r.left + e.clientLeft, t: r.top + e.clientTop, r: r.left + e.clientLeft + e.clientWidth, b: r.top + e.clientTop + e.clientHeight}; } return i.v; };
 const doorz = e => { for (let x = e; x && x !== de; x = x.parentElement) if (info(x).op) return true; return false; };
 // het deel van rechthoek q dat de afknippende voorouders vanaf 'start' tot aan 'tot' doorlaten (null: niets); los = absoluut geplaatst ten opzichte van iets hogers
 const door = (start, q, tot, los) => { const r = {l: q.left, t: q.top, r: q.right, b: q.bottom};
   for (let x = start; x && x !== tot && x !== de && x !== body; x = x.parentElement) { const i = info(x);
     if (!los || i.cb) { los = false; if (i.x || i.y) { const v = vak(x); if (i.x) { r.l = Math.max(r.l, v.l); r.r = Math.min(r.r, v.r); } if (i.y) { r.t = Math.max(r.t, v.t); r.b = Math.min(r.b, v.b); } if (r.r - r.l < 1 || r.b - r.t < 1) return null; } }
     if (i.pos === 'fixed') return {r, los: true, vast: true};
     if (i.pos === 'absolute') los = true; }
   return {r, los}; };
 const zicht = e => { const q = e.getBoundingClientRect(); if (q.width < 2 || q.height < 2) return false;
   const s = stijl(e); if (s.visibility !== 'visible' || s.display === 'none' || doorz(e)) return false;
   if (q.right < 1 || q.left > Math.max(de.scrollWidth, innerWidth) - 1 || q.bottom + scrollY < 1) return false;
   if (s.position === 'fixed') return true;
   return !!door(e.parentElement, q, de, s.position === 'absolute'); };
 const vast = e => { for (let x = e; x && x !== de; x = x.parentElement) if (info(x).pos === 'fixed') return true; return false; };

 // 1. dubbele tekst
 // aanscherping 21 december (run 6): tekst in script, style, noscript en template telt niet mee voor de lengte en de vergelijking; een kaart met variantgegevens als JSON haalde daardoor de drempel van 120 tekens
 const GEENCODE = {acceptNode: n => n.nodeType === 1 ? (/^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE)$/.test(n.tagName) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_SKIP) : NodeFilter.FILTER_ACCEPT};
 const zonderCode = e => { if (!e.querySelector('script,style,noscript,template')) return e.textContent;
   let s = ''; const w = document.createTreeWalker(e, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT, GEENCODE); let n; while ((n = w.nextNode())) s += n.nodeValue; return s; };
 const groepen = new Map();
 for (const e of main.querySelectorAll('*')) {
   const ruw = e.textContent; if (ruw.length < 120 || ruw.length > 40000) continue;
   const t = norm(zonderCode(e)); if (t.length < 120) continue;
   if (e.closest(BUITEN) || e.closest(KAART) || vast(e) || !zicht(e)) continue;
   const k1 = e.querySelector(KAART); if (k1 && norm(zonderCode(k1)) === t) continue;   // aanscherping 21 december: omhulsel van precies één kaart (dia, of lijst met één kaart) telt als kaart
   U.stat.blokken++;
   if (!groepen.has(t)) groepen.set(t, []); groepen.get(t).push(e);
 }
 const dubbel = [];
 // aanscherping 4 december (run 5): een blok telt alleen mee als er tekst van binnen het zichtbare deel valt; in een lus-schuiver valt van de kopie links en rechts alleen lege opvulling in het knipvak
 const tekstZicht = e => { const q = e.getBoundingClientRect(), s = stijl(e);
   const d = s.position === 'fixed' ? {r: {l: q.left, t: q.top, r: q.right, b: q.bottom}} : door(e.parentElement, q, de, s.position === 'absolute'); if (!d) return false;
   const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); let n;
   while ((n = w.nextNode())) { if (!n.nodeValue.trim() || !n.parentElement || n.parentElement.closest('script,style,noscript,template')) continue;
     const rg = document.createRange(); rg.selectNodeContents(n);
     for (const r of rg.getClientRects()) if (Math.min(r.right, d.r.r) - Math.max(r.left, d.r.l) >= 1 && Math.min(r.bottom, d.r.b) - Math.max(r.top, d.r.t) >= 1) return true; }
   return false; };
 for (const [t, els] of groepen) { if (els.length < 2) continue; const top = els.filter(e => !els.some(o => o !== e && o.contains(e))).filter(tekstZicht); if (top.length > 1) dubbel.push({t, els: top}); }
 dubbel.sort((a, b) => b.t.length - a.t.length);
 const grootste = [];
 for (const d of dubbel) { if (d.els.every(e => grootste.some(g => g.els.some(o => o !== e && o.contains(e))))) continue; grootste.push(d); }
 U.dubbel = grootste.slice(0, 20).map(d => ({n: d.els.length, len: d.t.length, t: d.t.slice(0, 50), waar: d.els.slice(0, 2).map(e => sel(e).slice(0, 40)), y: d.els.slice(0, 2).map(e => Math.round(e.getBoundingClientRect().top + scrollY))}));

 // 2. afgekapte tekst
 const MEER = /^(lees|toon|bekijk|zie) (meer|verder|alles|minder)|^meer (lezen|tonen|weergeven)/i;
 const schakelaar = e => { const o = e.parentElement; if (!o) return false;
   return [...o.querySelectorAll(':scope > button, :scope > [role=button], :scope > summary, :scope > label, :scope > a:not([href]), :scope > a[href^="#"], :scope > * > button, :scope > * > [role=button]')].some(b => !e.contains(b) && (b.hasAttribute('aria-expanded') || MEER.test(norm(b.textContent)))); };
 const gemeld = [];
 for (const e of main.querySelectorAll('*')) {
   const i = info(e); if (!i.x && !i.y) continue;
   const opY = i.y && e.scrollHeight - e.clientHeight >= 20, opX = i.x && e.scrollWidth - e.clientWidth >= 20; if (!opY && !opX) continue;
   if (e.clientWidth < 10 || e.clientHeight < 10) continue;
   if (e.closest(BUITEN) || e.closest(SCHUIF) || !zicht(e) || gemeld.some(k => k.contains(e))) continue;
   U.stat.klemmen++;
   const s = stijl(e); const regels = s.webkitLineClamp && s.webkitLineClamp !== 'none' ? parseInt(s.webkitLineClamp) : 0;
   if ((regels ? regels <= 2 : s.textOverflow === 'ellipsis') && e.closest(KAART)) continue;   // bewust: kaarttitel van hoogstens twee regels met beletselteken
   if (!regels && s.textOverflow === 'ellipsis' && s.whiteSpace === 'nowrap' && e.closest('[class*=breadcrumb]')) continue;   // bewust: laatste stap van het kruimelpad op één regel met beletselteken
   if (schakelaar(e)) continue;                                                              // bewust: ingekort met een knop "Lees meer"
   const v = vak(e); let weg = 0, n = 0, vb = '', as = '';
   const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
   for (let t = w.nextNode(); t; t = w.nextNode()) {
     if (t.textContent.trim().length < 2) continue; const p = t.parentElement;
     if (!p || p.closest('script,style,noscript,template,select,svg') || stijl(p).visibility !== 'visible' || doorz(p)) continue;
     const rg = document.createRange(); rg.selectNodeContents(t);
     for (const q of rg.getClientRects()) { if (q.width < 2 || q.height < 2) continue;
       const d = door(p, q, e, false); if (!d || d.vast || (d.los && !i.cb)) continue;
       const y = opY ? Math.max(d.r.b - v.b, v.t - d.r.t) : 0, x = opX ? Math.max(d.r.r - v.r, v.l - d.r.l) : 0, m = Math.max(x, y);
       if (m >= 6) { n++; if (!vb) vb = norm(t.textContent).slice(0, 40); if (m > weg) { weg = m; as = y >= x ? 'hoogte' : 'breedte'; } } } }
   if (n && weg >= 20) { gemeld.push(e); U.kap.push({el: sel(e).slice(0, 70), as, zicht: as === 'hoogte' ? e.clientHeight : e.clientWidth, inhoud: as === 'hoogte' ? e.scrollHeight : e.scrollWidth, weg: Math.round(weg), regels: n, vb}); }
 }

 // 3. ruimte tussen de rijen van een productraster
 const kaarten = [...document.querySelectorAll('.m-product-card')].filter(c => !c.closest(BUITEN) && zicht(c)).map(c => { const q = c.getBoundingClientRect(); return {c, l: q.left, r: q.right, t: q.top + scrollY, b: q.bottom + scrollY, w: q.width, h: q.height}; }).filter(k => k.w > 50 && k.h > 50);
 U.stat.kaarten = kaarten.length;
 const rasters = new Map();
 for (const k of kaarten) { const g = k.c.closest('.shopify-section') || k.c.closest('section') || main; if (!rasters.has(g)) rasters.set(g, []); rasters.get(g).push(k); }
 for (const [g, ks] of rasters) { let min = null, onder = 0, paren = 0, vb = '';
   for (const a of ks) { let b = null;
     for (const x of ks) { if (x === a || x.t < a.t + a.h / 2) continue; if (Math.min(a.r, x.r) - Math.max(a.l, x.l) < Math.min(a.w, x.w) * 0.5) continue; if (!b || x.t < b.t) b = x; }
     if (!b) continue; paren++; const gat = b.t - a.b; if (gat < 12) onder++;
     if (min === null || gat < min) { min = gat; vb = norm((a.c.querySelector('[class*=title],h3,h2') || a.c).textContent).slice(0, 30); } }
   if (paren && min < 12) U.rij.push({raster: sel(g).slice(0, 70), min: Math.round(min * 10) / 10, onder, paren, vb}); }

 // 4. afgekapte keuzelijst: een kopie met alleen de gekozen optie en vrije breedte geeft de breedte die de tekst vraagt
 for (const s of document.querySelectorAll('select')) {
   if (s.closest(BANNER) || s.multiple || s.size > 1 || !zicht(s)) continue;
   const o = s.options[s.selectedIndex]; if (!o || !norm(o.text)) continue;
   U.stat.keuzelijsten++;
   const cs = stijl(s); const k = document.createElement('select'); const ko = document.createElement('option'); ko.textContent = o.text; k.appendChild(ko);
   for (const p of ['fontFamily','fontSize','fontWeight','fontStyle','fontStretch','letterSpacing','wordSpacing','textTransform','textIndent','paddingLeft','paddingRight','borderLeftWidth','borderRightWidth','borderLeftStyle','borderRightStyle','boxSizing','appearance']) k.style[p] = cs[p];
   k.style.setProperty('position', 'absolute', 'important'); k.style.setProperty('left', '-9999px', 'important'); k.style.setProperty('top', '0', 'important'); k.style.setProperty('visibility', 'hidden', 'important');
   k.style.setProperty('display', 'inline-block', 'important'); k.style.setProperty('width', 'auto', 'important'); k.style.setProperty('min-width', '0', 'important'); k.style.setProperty('max-width', 'none', 'important'); k.style.setProperty('margin', '0', 'important');
   body.appendChild(k); const nodig = k.getBoundingClientRect().width; k.remove();
   const heeft = s.getBoundingClientRect().width; if (nodig - heeft < 1.5) continue;
   const c = document.createElement('canvas').getContext('2d'); c.font = cs.fontStyle + ' ' + cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
   let t = norm(o.text); if (cs.textTransform === 'uppercase') t = t.toUpperCase();
   const tb = c.measureText(t).width + (parseFloat(cs.letterSpacing) || 0) * t.length;
   U.keuze.push({el: sel(s).slice(0, 50) + (s.closest('.m-sticky-addtocart,[class*=sticky]') ? ' (vaste balk)' : ''), tekst: norm(o.text).slice(0, 40), tekstbreedte: Math.round(tb), ruimte: Math.round(tb - (nodig - heeft)), vak: Math.round(heeft)});
 }

 // 5. keuzeknop die door text-transform: capitalize een hoofdletter toont die niet in de waarde staat (de eerste letter telt niet mee)
 const gezien = new Set();
 for (const e of document.querySelectorAll('.m-product-option--node__label, .main-product__block-variant_picker label, .main-product__block-variant_picker button, .m-product-option--button label')) {
   if (e.closest(BUITEN) || !zicht(e) || ![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue;
   U.stat.knoppen++;
   if (stijl(e).textTransform !== 'capitalize') continue;
   const bron = norm(e.textContent), toon = norm(e.innerText);
   if (toon.toLowerCase() !== bron.toLowerCase() || toon.slice(1) === bron.slice(1) || gezien.has(bron)) continue;
   gezien.add(bron); U.hoofdletter.push('"' + toon.slice(0, 30) + '" (waarde "' + bron.slice(0, 30) + '")');
 }

 // 6. Engelse optienaam in het label van een productoptie of in een regel van winkelwagen of lade (uitbreiding 22 december, run 7 punt 2: "Size: 150 cm").
 // De regelcontrole in Python (ENGELS_REGEL) kent "Size" en "Color" alleen als hele regel en mist de naam met een waarde erachter.
 // Regel: binnen een optieblok of een winkelwagenregel begint een naamlabel met het woord als los woord, of begint een ander tekstelement met het woord en een dubbele punt, of is het precies het woord.
 // Niet gemeld: product- en merknamen (titel, link naar het product, kop, merkregel), optiewaarden (behalve "Default Title"), verborgen elementen, tekst in script, style, template en svg.
 U.label = []; U.stat.labels = 0; U.breedte = innerWidth;
 const WOORD = '(?:default title|size|colou?r|material|style|title)';
 const RE_DP = new RegExp('^' + WOORD + '\\s*:', 'i'), RE_LOS = new RegExp('^' + WOORD + '\\s*:?$', 'i'), RE_BEGIN = new RegExp('^' + WOORD + '(?=\\s|:|$)', 'i'), RE_DT = /^default title(?![\p{L}\p{N}])/iu;
 const OPTIE = 'variant-picker,.main-product__block-variant_picker,.m-product-option,[class*=product-option],[class*=variant-picker],[class*=variant_picker],.m-sticky-addtocart,[class*=sticky-atc]';
 const REGEL = '.m-cart-item,[class*=cart-item],[class*=cart__item],[class*=line-item],.m-cart-drawer,[class*=cart-drawer],.m-cart__items';
 const NAAMLABEL = '.m-product-option--label,.option-label,[class*=option-label],[class*=option__label],[class*=option--label],legend,.m-cart-item__option,.m-cart-item__property,[data-cart-item-option],[class*=item__option],[class*=item__variant]';
 const WAARDE = '.m-product-option--node,.m-product-option--content,[class*=option--node],[class*=option__value],.option-label--selected';
 const NAAM = 'a[href*="/products/"],h1,h2,h3,h4,h5,h6,[data-role=product-title],[class*=item__title],[class*=item__name],[class*=product__title],[class*=product-title],[class*=product-name],[class*=card__name],[class*=card__title],[class*=vendor]';
 const kand = new Set();
 for (const sc of document.querySelectorAll(OPTIE + ',' + REGEL)) { if (sc.closest(BANNER)) continue; kand.add(sc); for (const e of sc.querySelectorAll('*')) kand.add(e); }
 const treffers = [];
 for (const e of kand) {
   if (e.closest('script,style,noscript,template,svg,select')) continue;
   const naamlabel = e.matches(NAAMLABEL);
   if (!naamlabel && ![...e.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim())) continue;
   if (!naamlabel && !e.closest(NAAMLABEL) && e.closest(NAAM)) continue;
   if (!zicht(e)) continue;
   const t = norm(e.innerText); if (!t || t.length > 200) continue;
   if (naamlabel && !e.parentElement.closest(NAAMLABEL)) U.stat.labels++;
   if (RE_DT.test(t) || (!e.closest(WAARDE) && (naamlabel ? RE_BEGIN.test(t) : (RE_DP.test(t) || RE_LOS.test(t))))) treffers.push(e);
 }
 const plek = e => e.closest('.m-cart-drawer,[class*=cart-drawer]') ? 'lade' : e.closest(REGEL) ? 'winkelwagen' : e.closest('.m-sticky-addtocart,[class*=sticky-atc]') ? 'vaste koopbalk' : e.closest(KAART) ? 'productkaart' : 'productoptie';
 const labelGezien = new Set();
 const meldLabel = (e, t) => { const waar = plek(e), k = waar + '|' + t; if (labelGezien.has(k)) return; labelGezien.add(k); U.label.push({t: t.slice(0, 60), waar, el: sel(e).slice(0, 50)}); };
 for (const e of treffers) { if (treffers.some(o => o !== e && o.contains(e))) continue; meldLabel(e, norm(e.innerText)); }
 for (const s of document.querySelectorAll('select')) {   // gekozen optie "Default Title" in een zichtbare keuzelijst
   if (s.closest(BANNER) || !zicht(s)) continue; const o = s.options[s.selectedIndex]; if (o && RE_DT.test(norm(o.text))) meldLabel(s, norm(o.text)); }
 U.label = U.label.slice(0, 20);

 // 7. tikdoel op de productkaart (uitbreiding 22 december, run 7 punt 1: ronde knop van 34 x 34 px over de foto).
 // De tikdoelmeting in JS loopt alleen over vaste regio's (kop, filterbalk, koopblok, voet, onderbalk, vertrouwen); de productkaart zit in geen daarvan.
 // Regel: elke zichtbare knop of link binnen .m-product-card met een raakvlak onder 43,5 px in breedte of hoogte (dezelfde grens als de bestaande meting).
 // Niet gemeld: de kaartlink zelf (link om het beeld, titellink), een link binnen een al getelde knop, verborgen knoppen. Een absoluut geplaatst ::before of ::after telt mee in het raakvlak.
 U.kaartknop = []; U.stat.kaartknoppen = 0; U.stat.kaartknoppenKlein = 0; U.stat.kaartenTik = 0; U.stat.kaartenKlein = 0;
 const DOEL = 'a[href],button,input:not([type=hidden]),select,summary,[role=button]';
 const KAARTLINK = '.m-product-card__link,.m-product-card__name,[class*=card__link],[class*=card__name],[class*=card__title]';
 const kaartlink = e => e.tagName === 'A' && (e.matches(KAARTLINK) || !!e.closest('[class*=card__name],[class*=card__title],h2,h3,h4') || !!e.querySelector('img,picture,video'));
 const px = v => parseFloat(v) || 0;
 const raakvlak = e => { const q = e.getBoundingClientRect(); const r = {l: q.left, t: q.top, r: q.right, b: q.bottom};
   if (stijl(e).position !== 'static') for (const ps of ['::before', '::after']) { const c = getComputedStyle(e, ps);
     if (!c.content || c.content === 'none' || c.content === 'normal' || c.position !== 'absolute' || c.display === 'none' || c.visibility !== 'visible' || c.pointerEvents === 'none') continue;
     const rand = c.boxSizing === 'border-box' ? [0, 0] : [px(c.paddingLeft) + px(c.paddingRight) + px(c.borderLeftWidth) + px(c.borderRightWidth), px(c.paddingTop) + px(c.paddingBottom) + px(c.borderTopWidth) + px(c.borderBottomWidth)];
     const l = parseFloat(c.left), t = parseFloat(c.top), w = parseFloat(c.width) + rand[0], h = parseFloat(c.height) + rand[1];
     if (![l, t, w, h].every(Number.isFinite) || w < 1 || h < 1) continue;
     const x = q.left + e.clientLeft + l, y = q.top + e.clientTop + t;
     r.l = Math.min(r.l, x); r.t = Math.min(r.t, y); r.r = Math.max(r.r, x + w); r.b = Math.max(r.b, y + h); }
   return {w: r.r - r.l, h: r.b - r.t}; };
 const kleineKnoppen = new Map(), kleineKaarten = new Set();
 for (const c of document.querySelectorAll('.m-product-card')) {
   if (c.closest(BANNER) || c.parentElement.closest('.m-product-card') || !zicht(c)) continue;
   U.stat.kaartenTik++;
   const ds = [...c.querySelectorAll(DOEL)].filter(e => !kaartlink(e) && !e.matches('.m\\:visually-hidden,.visually-hidden') && zicht(e));
   for (const e of ds) { if (ds.some(o => o !== e && o.contains(e))) continue;
     U.stat.kaartknoppen++; const v = raakvlak(e); if (v.w >= 43.5 && v.h >= 43.5) continue;
     U.stat.kaartknoppenKlein++; kleineKaarten.add(c);
     const naam = norm(e.getAttribute('aria-label') || e.innerText || e.getAttribute('title') || e.value || '').slice(0, 30);
     const k = sel(e).slice(0, 50) + ' ' + Math.round(v.w) + 'x' + Math.round(v.h) + (naam ? ' "' + naam + '"' : '');
     kleineKnoppen.set(k, (kleineKnoppen.get(k) || 0) + 1); } }
 U.stat.kaartenKlein = kleineKaarten.size;
 U.kaartknop = [...kleineKnoppen].sort((a, b) => b[1] - a[1]).slice(0, 10).map(([el, n]) => ({el, n}));
 return U;
}"""


def nu(): return time.time()


class Test:
    def __init__(self, a):
        self.a = a
        self.live = "--live" in a
        self.naam = "live" if self.live else "voorvertoning"
        self.pad = os.path.join(TMP, f"state-{self.naam}{'-alles' if '--alles' in a else ''}.json")
        os.makedirs(TMP, exist_ok=True)
        self.s = None
        self.laatste = 0.0
        self.t0 = nu()
        self.budget = float(a[a.index("--budget") + 1]) if "--budget" in a else 500.0

    # ---------- stand
    def laad(self):
        if "--nieuw" in self.a or not os.path.exists(self.pad):
            self.s = {"urls": {}, "meting": {}, "linkstatus": {}, "stroom": {}, "niet": {}, "begin": datetime.datetime.now().isoformat(timespec="seconds"),
                      "duur": 0.0, "paginaladingen": 0, "klaar_ontdekking": False, "eerder": {}}
            self.zaai()
        else:
            self.s = json.load(open(self.pad, encoding="utf-8"))

    def bewaar(self):
        json.dump(self.s, open(self.pad, "w", encoding="utf-8"), ensure_ascii=False)

    def voeg(self, pad, bron, soort=None, diep=0):
        pad = self.norm(pad)
        if not pad: return
        u = self.s["urls"].setdefault(pad, {"bron": [], "diep": diep})
        if bron not in u["bron"] and len(u["bron"]) < 6: u["bron"].append(bron)

    def norm(self, href):
        if not href: return None
        href = href.strip()
        if re.match(r"^(mailto:|tel:|javascript:|#|sms:|whatsapp:|data:)", href): return None
        p = urllib.parse.urlparse(href)
        if p.netloc and p.netloc not in ("www.in-huys.nl", "in-huys.nl"): return None
        path = p.path or "/"
        if re.search(r"\.(jpg|jpeg|png|gif|webp|svg|pdf|css|js|json|xml|ico|woff2?)$", path, re.I): return None
        if path.startswith(("/cdn/", "/cart/add", "/cart/change", "/checkout", "/account", "/apps/", "/cart/", "/customer_authentication")) and path != "/cart": return None
        if len(path) > 1: path = path.rstrip("/")
        if path == "/search" and p.query:
            q = urllib.parse.parse_qs(p.query).get("q", [""])[0]
            return f"/search?q={urllib.parse.quote(q)}"
        if path == "/search": return None
        return path

    @staticmethod
    def soort(pad):
        if pad == "/": return "home"
        if pad == "/collections": return "collectiehub"
        if pad.startswith("/collections/"): return "collectie"
        if pad.startswith("/products/"): return "product"
        if re.match(r"^/blogs/[^/]+(/tagged/[^/]+)?$", pad): return "blog"
        if pad.startswith("/blogs/"): return "artikel"
        if pad.startswith("/pages/"): return "pagina"
        if pad.startswith("/search"): return "zoeken"
        if pad == "/cart": return "winkelwagen"
        if pad == NIETBESTAAND: return "404"
        if pad.startswith("/policies/"): return "beleid"
        return "overig"

    def zaai(self):
        for p, b in (("/", "seed"), ("/collections", "seed"), ("/blogs/trends", "seed"), ("/search?q=bank", "seed"), ("/cart", "seed"), (NIETBESTAAND, "seed")):
            self.voeg(p, b)
        ids = json.load(open(os.path.join(ROOT, "data", "ids.json"), encoding="utf-8"))
        med = json.load(open(MEDIA, encoding="utf-8"))
        act = [v for v in med.values() if v.get("status") == "ACTIVE"]
        self.s["actief"] = sorted(v["handle"] for v in act)
        def opt(v, namen):
            return [o for o in v["options"] if o["name"].lower() in namen and len(o["optionValues"]) > 1]
        bijzonder = {}
        for v in act:
            h = v["handle"]
            if v["totalInventory"] > 0 and "kleur" not in bijzonder and opt(v, ("kleur", "color")): bijzonder["kleur"] = h
            if v["totalInventory"] > 0 and "maat" not in bijzonder and opt(v, ("maat", "size")): bijzonder["maat"] = h
            if v["totalInventory"] <= 0 and "uitverkocht" not in bijzonder and "flits" not in h and h != "artboard": bijzonder["uitverkocht"] = h
            if "flitsadvies" in h: bijzonder["flitsadvies"] = h
        for h in ("bank-amsterdam", "eetkamerstoel-ritz"):
            if h in self.s["actief"]: bijzonder.setdefault("uitvoeringen", h); break
        self.s["bijzonder"] = bijzonder
        for k, h in bijzonder.items(): self.voeg(f"/products/{h}", f"bijzonder:{k}")
        if "--alles" in self.a:
            for h in self.s["actief"]: self.voeg(f"/products/{h}", "alles")
        else:
            rnd = random.Random(20261203)
            for h in rnd.sample(self.s["actief"], 10): self.voeg(f"/products/{h}", "steekproef")

    # ---------- browser
    def start(self, p):
        self.b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        self.ctx = {}
        for dev in ("telefoon", "desktop"):
            if dev == "telefoon":
                c = self.b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True,
                                       user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1")
            else:
                c = self.b.new_context(viewport={"width": 1280, "height": 900}, device_scale_factor=1)
            c.set_default_timeout(20000)
            self.ctx[dev] = c

    def nieuwe_pagina(self, dev):
        pg = self.ctx[dev].new_page()
        pg._logs = []
        host = lambda u: urllib.parse.urlparse(u).netloc
        eigen = lambda u: host(u) in ("www.in-huys.nl", "in-huys.nl", "cdn.shopify.com")
        def con(m):
            if m.type == "error": pg._logs.append(("console", (m.text[:160] + " @ " + (m.location or {}).get("url", "")[:90])))
        pg.on("console", con)
        pg.on("pageerror", lambda e: pg._logs.append(("pageerror", str(e)[:200])))
        def rf(r):
            if eigen(r.url) and "ERR_ABORTED" not in (r.failure or ""): pg._logs.append(("aanvraag", f"{r.failure} {r.url[:110]}"))
        pg.on("requestfailed", rf)
        def rs(r):
            if r.status >= 400 and eigen(r.url) and r.request.resource_type != "document" and "monorail" not in r.url:
                pg._logs.append(("aanvraag", f"HTTP {r.status} {r.url[:110]}"))
        pg.on("response", rs)
        return pg

    def wacht(self, min_s):
        d = nu() - self.laatste
        if d < min_s: time.sleep(min_s - d)
        self.laatste = nu()

    def ga(self, pg, pad, wacht=1.2):
        """Laadt een pad; geeft (status, niet_getoetst_reden)."""
        for w in (0, 10, 30, 60):
            if w: time.sleep(w)
            self.wacht(2.0)
            try:
                r = pg.goto(BASE + pad, wait_until="load"); self.s["paginaladingen"] += 1
            except Exception as e:
                r = None; fout = str(e)[:100]
                if w == 10: return None, f"laden mislukt: {fout}"
                continue
            if r is not None and r.status == 429: continue
            time.sleep(wacht)
            return (r.status if r else None), None
        return None, "status 429 blijft (winkel remt aanvragen af)"

    def voorvertoning(self, pg):
        if self.live: return
        r = pg.goto(f"{BASE}/?preview_theme_id={THEMA}", wait_until="load"); self.s["paginaladingen"] += 1
        tid = str(pg.evaluate("typeof Shopify!=='undefined'&&Shopify.theme?Shopify.theme.id:null"))
        if tid != THEMA: raise RuntimeError(f"voorvertoning toont thema {tid} in plaats van {THEMA}")

    # ---------- meten
    def meet_pagina(self, dev, pg, pad):
        pg._logs.clear()
        st, niet = self.ga(pg, pad)
        key = f"{pad}|{dev}"
        if niet:
            self.s["niet"][key] = niet; return
        try: pg.evaluate("document.querySelectorAll('.m-cookie-banner,#preview-bar-iframe,#PBarNextFrameWrapper').forEach(e=>e.style.display='none')")
        except Exception: pass
        try:  # lui laden en scroll-animaties laten lopen
            h = pg.evaluate("document.documentElement.scrollHeight")
            for y in range(0, min(h, 9000), 700):
                pg.evaluate(f"window.scrollTo(0,{y})"); time.sleep(0.15)
            pg.evaluate("window.scrollTo(0,0)"); time.sleep(0.5)
        except Exception: pass
        try: m = pg.evaluate(JS, dev == "telefoon")
        except Exception as e: m = {"meetfout": str(e)[:150]}
        try: m["opmaak"] = pg.evaluate(JS2)   # na de bestaande meting: verandert niets aan wat JS teruggeeft
        except Exception as e: m["opmaak"] = {"meetfout": str(e)[:150]}
        m["status"] = st; m["logs"] = list(pg._logs); m["soort"] = self.soort(pad); m["t"] = round(nu(), 0)
        tx = m.get("tekst") or ""
        m["tekst_lengte"] = len(tx)
        regels = [x.strip() for x in tx.split("\n") if x.strip()]
        m["engels"] = sorted({e for e in ENGELS if e in tx} | {r for r in regels if r in ENGELS_REGEL} | ({m["title"]} if re.search(r"Page not found|404 Not Found", m.get("title") or "") else set()))
        m["engels_attr"] = sorted({x for x in (m.get("attrTekst") or []) if x in ENGELS_REGEL or x in ENGELS})
        m["plaats"] = sorted({q for q in PLAATSHOUDERS if re.search(q, tx, re.I)})
        m["liquid"] = bool(re.search(r"Liquid (syntax )?error|Liquid error", tx, re.I))
        m["vertaling"] = "translation missing" in tx.lower()
        m["tekst_begin"] = tx[:80].replace("\n", " ")
        del m["tekst"]; del m["attrTekst"]
        self.s["meting"][key] = m
        self.ontdek(dev, pad, m)

    def ontdek(self, dev, pad, m):
        soort = m["soort"]; links = m.get("links") or []
        for href, reg, _ in links:
            n = self.norm(href)
            if not n: continue
            lb = self.s.setdefault("linksbron", {}).setdefault(n, [])
            if pad not in lb and len(lb) < 4: lb.append(pad)
        if soort == "home":
            for href, reg, _ in links:
                if reg in ("kop", "menu", "menu-mobiel", "voet", "onderbalk"): self.voeg(href, f"home:{reg}")
        if soort == "collectiehub":
            for href, reg, _ in links:
                if (href or "").startswith("/collections/"): self.voeg(href, "hub")
        if soort == "collectie":
            ks = []
            for h in m.get("kaartLinks") or []:
                n = self.norm(h)
                if n and n not in ks: ks.append(n)
            for n in ks[:2]: self.voeg(n, f"kaart:{pad}")
            self.s.setdefault("kaarten_per_collectie", {})[pad] = len(ks)
        if soort in ("pagina", "artikel", "blog", "collectie", "product", "collectiehub", "home"):
            for href, reg, _ in links:
                if reg == "inhoud":
                    n = self.norm(href)
                    if n and n not in self.s["urls"] and self.soort(n) in ("pagina", "artikel", "blog", "collectie", "product", "beleid"):
                        self.voeg(n, f"inhoud:{pad}", diep=1)

    def volgende_pagina(self):
        diep = 0
        for pad, u in self.s["urls"].items():
            for dev in ("telefoon", "desktop"):
                if f"{pad}|{dev}" not in self.s["meting"] and f"{pad}|{dev}" not in self.s["niet"]:
                    if u.get("diep") and not any(f"{pad}|{d}" in self.s["meting"] for d in ("telefoon", "desktop")):
                        diep_gedaan = sum(1 for q, x in self.s["urls"].items() if x.get("diep") and (f"{q}|telefoon" in self.s["meting"] or f"{q}|telefoon" in self.s["niet"]))
                        if diep_gedaan >= 40 and "--alles" not in self.a: continue
                    return pad, dev
        return None

    def tijd_over(self, marge=25):
        return nu() - self.t0 < self.budget - marge

    def menu_stroom(self, pg):
        """Hamburger op de telefoon: opent het uitklapmenu en staan de links er in?"""
        res = []
        self.ga(pg, "/")
        pg.evaluate("document.querySelectorAll('.m-cookie-banner,#shopify-pc__banner,#preview-bar-iframe,#PBarNextFrameWrapper').forEach(e=>e.style.display='none')")
        try:
            # aanscherping 21 december (run 6): tik op het icoon zelf (.m-hamburger-box, 44 x 44; het midden van de omhullende span van 90 px opent niets)
            # en tel alleen links die echt in beeld staan (de gesloten lade heeft ook links met een maat, maar verborgen en buiten beeld)
            pg.locator(".m-header__mobile .m-hamburger-box").first.tap(timeout=8000, force=True); time.sleep(1.5)
            zichtbaar = pg.evaluate("document.querySelector('.m-menu-drawer.open')?[...document.querySelectorAll('.m-menu-drawer a')].filter(a=>{const r=a.getBoundingClientRect();return r.width>0&&r.height>0&&r.left>=0&&r.right<=innerWidth&&getComputedStyle(a).visibility==='visible'}).length:0")
            res.append(("hamburger opent het menu", zichtbaar > 3, f"{zichtbaar} zichtbare menulinks"))
            hrefs = pg.evaluate("[...document.querySelectorAll('.m-megamenu-mobile a')].map(a=>a.getAttribute('href'))")
            for h in hrefs: self.voeg(h, "home:menu-telefoon-open")
            res.append(("menulinks gevonden", len(hrefs) > 3, f"{len(hrefs)} links"))
        except Exception as e:
            res.append(("hamburger opent het menu", False, str(e)[:100]))
        return res

    # ---------- stromen op de telefoon
    def stap(self, lst, naam, ok, detail=""): lst.append({"stap": naam, "ok": bool(ok), "detail": str(detail)[:160]})

    def cart_n(self, pg):
        try: return pg.evaluate("fetch('/cart.js').then(r=>r.json()).then(j=>[j.item_count,j.items.map(i=>i.quantity)])")
        except Exception: return None

    def kleurproduct_op_voorraad(self):
        """Actief product met een kleuroptie waarvan elke variant voorraad heeft (anders is 'In winkelwagen' niet te toetsen)."""
        med = json.load(open(MEDIA, encoding="utf-8"))
        for v in med.values():
            if v.get("status") != "ACTIVE": continue
            if any(o["name"].lower() in ("kleur", "color") and len(o["optionValues"]) > 1 for o in v["options"]) and all((x.get("inventoryQuantity") or 0) > 0 for x in v["variants"]["nodes"]):
                return v["handle"]
        return None

    def actief_beeld(self, pg):
        return pg.evaluate("""(()=>{let best=null,ov=-1;for(const e of document.querySelectorAll('.m-product-media--item')){const r=e.getBoundingClientRect();const o=Math.min(r.right,innerWidth)-Math.max(r.left,0);if(o>ov&&r.height>0){ov=o;best=e}}const i=best&&best.querySelector('img');return i?(i.currentSrc||i.src).split('?')[0].split('/').pop():''})()""")

    def label_stroom(self, pg, waar):
        """Engelse optienaam in de open lade of de gevulde winkelwagen (controle 6 van JS2). Geen stap: de stappen van de stroom en hun uitkomst blijven gelijk."""
        try: self.s.setdefault("stroom_label", {})[waar] = [x for x in (pg.evaluate(JS2) or {}).get("label", []) if x.get("waar") in ("lade", "winkelwagen")]   # het optielabel van de pagina achter de lade is al op de productpagina gemeten
        except Exception as e: self.s.setdefault("stroom_label", {})[waar] = [{"meetfout": str(e)[:120]}]

    def stroom_koop(self, pg):
        L = []; h = self.kleurproduct_op_voorraad() or self.s["bijzonder"].get("kleur") or "bank-amsterdam"
        st, niet = self.ga(pg, f"/products/{h}", 2.0)
        if niet: self.stap(L, "productpagina openen", False, niet); return L
        self.stap(L, "productpagina openen", st == 200, f"{h} status {st}")
        HIDE = "document.querySelectorAll('.m-cookie-banner,#shopify-pc__banner,#preview-bar-iframe,#PBarNextFrameWrapper,.m-announcement-bar').forEach(e=>e.style.display='none')"
        # bedekt de cookiebanner de koopknop (eerste bezoek)?
        try:
            pg.locator("button[name=add]").first.scroll_into_view_if_needed(); time.sleep(0.8)
            bedekt = pg.evaluate("(()=>{const b=document.querySelector('button[name=add]');const r=b.getBoundingClientRect();const e=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return !!(e&&e.closest('#shopify-pc__banner,.m-cookie-banner'))})()")
            self.stap(L, "cookiebanner bedekt de koopknop niet", not bedekt, "de cookiebanner ligt over de knop 'In winkelwagen' bij het eerste bezoek" if bedekt else "")
            pg.evaluate("window.scrollTo(0,0)")
        except Exception as e:
            self.stap(L, "cookiebanner bedekt de koopknop niet", None, "niet te meten: " + str(e)[:80])
        pg.evaluate(HIDE)
        img0 = self.actief_beeld(pg)
        try:
            opts = pg.locator(".m-product-option--node__label")
            n = opts.count()
            self.stap(L, "kleurkeuzes aanwezig", n >= 2, f"{n} keuzeknoppen")
            for i in range(n):
                el = opts.nth(i)
                if el.is_visible() and not pg.evaluate("e=>e.previousElementSibling&&e.previousElementSibling.checked", el.element_handle()):
                    el.tap(timeout=6000, force=True); break
            for _ in range(8):
                time.sleep(0.7)
                if "variant=" in pg.url: break
            time.sleep(1.5)
            img1 = self.actief_beeld(pg)
            self.stap(L, "kleur kiezen zet ?variant= in de URL", "variant=" in pg.url, pg.url.replace(BASE, "")[:100])
            self.stap(L, "foto wisselt bij kleur", img0 != img1 and bool(img1), f"{img0[:24]} naar {img1[:24]}")
        except Exception as e:
            self.stap(L, "kleur kiezen", False, str(e)[:140])
        try:  # een uitverkochte kleur? Dan een kleur zoeken die te koop is
            def knop(): return pg.evaluate("(()=>{const b=document.querySelector('button[name=add]');return b?[b.disabled,b.innerText.trim()]:[true,'']})()")
            k = knop()
            if k[0]:
                self.stap(L, "uitverkochte kleur toont 'Uitverkocht'", bool(re.search(r"uitverkocht", k[1], re.I)), f"knoptekst: {k[1]}")
                opts = pg.locator(".m-product-option--node__label")
                for i in range(opts.count()):
                    opts.nth(i).tap(timeout=6000, force=True); time.sleep(2.0)
                    if not knop()[0]: break
                self.stap(L, "een leverbare kleur gevonden", not knop()[0], f"knoptekst: {knop()[1]}")
        except Exception as e:
            self.stap(L, "leverbare kleur zoeken", False, str(e)[:120])
        before = self.cart_n(pg)
        try:
            pg.locator("button[name=add]").first.scroll_into_view_if_needed(); pg.locator("button[name=add]").first.tap(timeout=8000, force=True)
            time.sleep(3.0)
            open_ = pg.evaluate("(()=>{const d=document.querySelector('.m-cart-drawer');if(!d)return false;const r=d.getBoundingClientRect();return d.classList.contains('m-cart-drawer--active')&&r.width>200})()")
            self.stap(L, "In winkelwagen opent de lade", open_, "")
            na = self.cart_n(pg)
            self.stap(L, "product staat in de winkelwagen", bool(na) and na[0] >= 1, f"{before} naar {na}")
            if open_:
                self.label_stroom(pg, "lade")
                tapjes = pg.evaluate("[...document.querySelectorAll('.m-cart-drawer button,.m-cart-drawer a,.m-cart-drawer input')].filter(e=>{const r=e.getBoundingClientRect();return r.width>1&&r.height>1&&(r.height<43.5||r.width<43.5)}).map(e=>(e.getAttribute('name')||e.className.toString().split(' ')[0])+' '+Math.round(e.getBoundingClientRect().width)+'x'+Math.round(e.getBoundingClientRect().height))")
                self.stap(L, "lade: tikdoelen minstens 44 px", not tapjes, ", ".join(sorted(set(tapjes)))[:150])
                try:
                    pg.locator(".m-cart-drawer .m-quantity__button[name=plus]").first.tap(timeout=6000, force=True); time.sleep(2.5)
                    q = self.cart_n(pg)
                    self.stap(L, "aantal in de lade verhogen", bool(q) and q[1] and q[1][0] == 2, f"{q}")
                    pg.locator(".m-cart-drawer .m-quantity__button[name=minus]").first.tap(timeout=6000, force=True); time.sleep(2.5)
                    q = self.cart_n(pg)
                    self.stap(L, "aantal in de lade verlagen", bool(q) and q[1] and q[1][0] == 1, f"{q}")
                except Exception as e:
                    self.stap(L, "aantal in de lade aanpassen", False, str(e)[:140])
                blok = pg.evaluate("(()=>{const e=[...document.querySelectorAll('.m-cart-drawer [class*=\"compleet\"],.m-cart-drawer [id*=\"compleet\"]')].filter(x=>{const r=x.getBoundingClientRect();return r.width>0&&r.height>0});const t=/Maak het compleet/i.test(document.querySelector('.m-cart-drawer').innerText);return [e.length,t]})()")
                if not (blok[0] or blok[1]):
                    self.stap(L, "blok 'Maak het compleet' in de lade", None, "nog niet ingebouwd")
                else:
                    self.stap(L, "blok 'Maak het compleet' in de lade", True, f"{blok}")
                    vooraf = self.cart_n(pg)
                    try:
                        pg.locator(".m-cart-drawer [class*=compleet] button:visible").first.tap(timeout=6000, force=True); time.sleep(3.0)
                        na2 = self.cart_n(pg)
                        self.stap(L, "suggestie toevoegen", bool(na2 and vooraf and na2[0] > vooraf[0]), f"{vooraf} naar {na2}")
                    except Exception as e:
                        self.stap(L, "suggestie toevoegen", False, str(e)[:140])
        except Exception as e:
            self.stap(L, "In winkelwagen tikken", False, str(e)[:140])
        st, niet = self.ga(pg, "/cart", 1.5)
        if niet: self.stap(L, "winkelwagenpagina", False, niet); return L
        pg.evaluate(HIDE)
        self.label_stroom(pg, "winkelwagen")
        info = pg.evaluate("(()=>{const k=[...document.querySelectorAll('[name=checkout],button[type=submit],a[href*=\"/checkout\"],input[type=submit]')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&/afreken|checkout|bestel/i.test((e.innerText||e.value||e.getAttribute('aria-label')||'')+(e.name||''))});return [k.length,k[0]?(k[0].innerText||k[0].value||'').trim().slice(0,30):'',document.querySelectorAll('.m-cart-item, .cart-item, [class*=cart-item]').length]})()")
        self.stap(L, "winkelwagenpagina toont het product", st == 200 and info[2] > 0, f"status {st}, {info[2]} regels")
        self.stap(L, "knop naar de checkout aanwezig", info[0] > 0, f"{info[0]} knop(pen): {info[1]}")
        return L

    def stroom_filter(self, pg):
        L = []; pad = "/collections/stoelen"
        HIDE = "document.querySelectorAll('.m-cookie-banner,#shopify-pc__banner,#preview-bar-iframe,#PBarNextFrameWrapper').forEach(e=>e.style.display='none')"
        FILT = r"filter\.[pv]\.[^=&]+=[^&]"
        schoon = lambda u: u.replace("filter.v.price.gte=&", "").replace("filter.v.price.lte=&", "")
        st, niet = self.ga(pg, pad, 2.0)
        if niet: self.stap(L, "collectie openen", False, niet); return L
        self.stap(L, "collectie openen", st == 200, f"{pad} status {st}")
        pg.evaluate(HIDE)
        tel = lambda: pg.evaluate("document.querySelectorAll('.m-product-card').length")
        n0 = tel()
        try:
            pg.locator(".m-sidebar--open").first.tap(timeout=8000, force=True); time.sleep(1.5)
            tekst = pg.evaluate("document.querySelector('.m-sidebar').innerText")
            self.stap(L, "filterlade opent", pg.evaluate("(()=>{const e=document.querySelector('.m-sidebar--content');const r=e.getBoundingClientRect();return r.width>100&&r.height>100})()"),
                      "koppen: " + str([x.strip() for x in tekst.split("\n") if x.strip() and not re.search(r"\(\d+\)|^\d|^€|^Tot$", x.strip())][:8]))
            for naam in ("Kleur", "Materiaal"):
                ok = bool(re.search(rf"^{naam}\s*$", tekst, re.M))
                self.stap(L, f"filter {naam} aanwezig", ok, "" if ok else "ontbreekt: de eigenaar moet het filter aanzetten in Search & Discovery")
            boxes = pg.evaluate("[...document.querySelectorAll('.m-sidebar input[type=checkbox]')].map((e,i)=>{const l=e.closest('label');const r=l?l.getBoundingClientRect():{width:0};const m=(l?l.innerText:'').match(/\\((\\d+)\\)/);return [i,e.name,e.value,(l?l.innerText:'').replace(/\\s+/g,' ').trim(),r.width>0,m?+m[1]:null]})")
            zicht = [b for b in boxes if b[4]]
            keuze = next((b for b in zicht if "kleur" in b[1] or "materiaal" in b[1]), None) or (sorted([b for b in zicht if b[5]], key=lambda b: b[5])[:1] or zicht[:1] or [None])[0]
            self.stap(L, "filterwaarden om te kiezen", keuze is not None, f"{len(boxes)} keuzevakjes, {len(zicht)} zichtbaar; gekozen: {keuze[3] if keuze else None}")
            knop0 = pg.evaluate("(()=>{const b=[...document.querySelectorAll('.m-sidebar button,.m-sidebar a,.m-sidebar span')].find(e=>/Toon \\d+ product/i.test(e.innerText)&&e.children.length<2);return b?b.innerText.trim():null})()")
            if keuze:
                lab = pg.locator(".m-sidebar input[type=checkbox]").nth(keuze[0]).locator("xpath=ancestor::label[1]")
                lab.tap(timeout=6000, force=True)
                for _ in range(10):
                    time.sleep(0.8)
                    if re.search(FILT, schoon(pg.url)): break
                time.sleep(1.5)
                knoptekst = pg.evaluate("(()=>{const b=[...document.querySelectorAll('.m-sidebar button,.m-sidebar a')].find(e=>/Toon \\d+ product/i.test(e.innerText));return b?b.innerText.trim():null})()")
                n1 = tel()
                self.stap(L, "filter kiezen zet het filter in de URL", bool(re.search(FILT, schoon(pg.url))), pg.url.replace(BASE, "")[:110])
                self.stap(L, "aantal resultaten verandert", (n1 != n0) or bool(knoptekst and knop0 and knoptekst != knop0), f"{n0} naar {n1} kaarten op de eerste pagina; knop in de lade: {knop0} naar {knoptekst}")
                try:
                    pg.evaluate("(()=>{const b=[...document.querySelectorAll('button,a,span')].find(e=>/Toon \\d+ product/i.test(e.innerText)&&e.children.length<2);if(b)b.click()})()"); time.sleep(2.0)
                except Exception: pass
                label = keuze[3].split("(")[0].strip()
                zichtbaar = pg.evaluate("(l)=>{const e=[...document.querySelectorAll('body *')].filter(x=>{const r=x.getBoundingClientRect();return r.width>0&&r.height>0&&!x.closest('.m-sidebar')&&!x.closest('.m-product-card')&&x.children.length<4&&x.innerText&&x.innerText.trim().toLowerCase().includes(l.toLowerCase())&&x.innerText.length<60&&!/^(SCRIPT|STYLE|OPTION|SELECT)$/.test(x.tagName)});return [e.length,e.map(x=>x.tagName+'.'+x.className.toString().slice(0,30)+' '+x.innerText.trim().slice(0,30)).slice(0,3)]}", label)
                self.stap(L, "gekozen filter zichtbaar boven de lijst (knop met kruisje)", zichtbaar[0] > 0, f"'{label}': {zichtbaar[1]}")
                wis = pg.get_by_text(re.compile(r"^\s*(wis alles|alles wissen|filters wissen|wis filters|alles verwijderen)\s*$", re.I))
                if wis.count() and any(wis.nth(i).is_visible() for i in range(wis.count())):
                    wis.first.tap(timeout=6000, force=True)
                    for _ in range(8):
                        time.sleep(0.8)
                        if not re.search(FILT, schoon(pg.url)): break
                    time.sleep(1.2)
                    self.stap(L, "'Wis alles' haalt de filters weg", not re.search(FILT, schoon(pg.url)) and tel() == n0, f"{pg.url.replace(BASE,'')[:80]}; {tel()} kaarten")
                else:
                    self.stap(L, "'Wis alles' haalt de filters weg", False, "knop 'Wis alles' niet zichtbaar in de pagina na het kiezen van een filter (boven de lijst of in de lade)")
            # sorteren (telefoon: lade 'Sorteer op')
            try:
                pg.locator(".m-sortby--open").first.tap(timeout=6000, force=True); time.sleep(1.2)
                pg.locator(".m-sortby-mobile--item", has_text="Prijs: laag naar hoog").first.tap(timeout=6000, force=True)
                time.sleep(3.0)
                prijzen = pg.evaluate("[...document.querySelectorAll('.m-product-card')].slice(0,8).map(c=>{const m=c.innerText.match(/€\\s*([\\d.]+,\\d{2})/g);return m?parseFloat(m[m.length-1].replace(/[^\\d,]/g,'').replace(',','.')):null}).filter(x=>x!==null)")
                self.stap(L, "sorteren op prijs ordent de lijst", len(prijzen) >= 3 and prijzen == sorted(prijzen), f"eerste prijzen: {prijzen}")
                self.stap(L, "sortering staat in de URL (deelbaar)", "sort_by=price-ascending" in pg.url, pg.url.replace(BASE, "")[:90])
            except Exception as e:
                self.stap(L, "sorteren op prijs", False, str(e)[:120])
        except Exception as e:
            self.stap(L, "filterstroom", False, str(e)[:160])
        return L

    # ---------- linkcontrole (interne links die niet als pagina gemeten zijn)
    def linkcheck(self, p):
        ctx = self.ctx["desktop"]
        gemeten = {pad: m.get("status") for k, m in self.s["meting"].items() for pad in [k.split("|")[0]]}
        todo = [l for l in self.s.get("linksbron", {}) if l not in gemeten and l not in self.s["linkstatus"] and not l.startswith("/search")]
        for l in todo:
            if not self.tijd_over(15): return False
            st = None
            for w in (0, 10, 30, 60):
                if w: time.sleep(w)
                self.wacht(1.2)
                try:
                    r = ctx.request.get(BASE + l, timeout=20000, max_redirects=5); st = r.status; self.s["paginaladingen"] += 1
                except Exception as e: st = "fout"
                if st != 429: break
            self.s["linkstatus"][l] = st
        return True

    # ---------- hoofdlus
    def draai(self):
        from playwright.sync_api import sync_playwright
        self.laad()
        if "--herhaal" in self.a:
            self.herhaal_voorbereiden()
        with sync_playwright() as p:
            self.start(p)
            try:
                self.pg = {d: self.nieuwe_pagina(d) for d in ("telefoon", "desktop")}
                for d in self.pg:
                    if not self.live: self.voorvertoning(self.pg[d])
                    self.laatste = nu()
                while self.tijd_over():
                    nxt = self.volgende_pagina()
                    if not nxt: break
                    pad, dev = nxt
                    self.meet_pagina(dev, self.pg[dev], pad); self.bewaar()
                klaar_pag = self.volgende_pagina() is None
                if klaar_pag and "menu" not in self.s["stroom"] and self.tijd_over(60):
                    self.s["stroom"]["menu"] = self.menu_naar_lijst(self.pg["telefoon"]); self.bewaar()
                    klaar_pag = self.volgende_pagina() is None
                if klaar_pag and self.tijd_over(30):
                    if not self.linkcheck(p): pass
                    self.bewaar()
                for naam, fn in (("koop", self.stroom_koop), ("filter", self.stroom_filter)):
                    if klaar_pag and naam not in self.s["stroom"] and self.tijd_over(60):
                        ctx = self.b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True,
                                                 user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1")
                        ctx.set_default_timeout(20000)
                        old = self.ctx["telefoon"]; self.ctx["telefoon"] = ctx
                        pg = self.nieuwe_pagina("telefoon")
                        try:
                            if not self.live: self.voorvertoning(pg)
                            self.s["stroom"][naam] = fn(pg)
                        except Exception as e:
                            self.s["stroom"][naam] = [{"stap": naam, "ok": False, "detail": "stroom afgebroken: " + str(e)[:120]}]
                        self.ctx["telefoon"] = old; ctx.close(); self.bewaar()
            finally:
                self.b.close()
        self.s["duur"] += nu() - self.t0
        self.bewaar()

    def menu_naar_lijst(self, pg):
        return [dict(stap=a, ok=b, detail=c) for a, b, c in self.menu_stroom(pg)]

    def herhaal_voorbereiden(self):
        er = self.fouten_lijst()
        slecht = sorted({(f["pagina"], f["apparaat"]) for f in er if f["ernst"] == "blokkerend" and f["soort"] not in ("404-link", "stroom")})
        for pad, dev in slecht:
            key = f"{pad}|{dev}"
            if key in self.s["meting"]:
                self.s["eerder"][key] = [(f["soort"], f["voorbeeld"][:60]) for f in er if f["pagina"] == pad and f["apparaat"] == dev and f["ernst"] == "blokkerend"]
                del self.s["meting"][key]
        print(f"herhaal: {len(slecht)} pagina's opnieuw te meten")

    # ---------- beoordelen
    def aanvaard(self):
        if not os.path.exists(AANVAARD): return []
        return json.load(open(AANVAARD, encoding="utf-8")).get("aanvaard", [])

    def fouten_lijst(self):
        F = []; s = self.s
        def f(soort, ernst, pad, dev, vb, doel=None):
            F.append({"soort": soort, "ernst": ernst, "pagina": pad, "apparaat": dev, "voorbeeld": str(vb)[:200], "doel": doel})
        for key, m in s["meting"].items():
            pad, dev = key.split("|"); soort = m.get("soort")
            if "meetfout" in m: f("meetfout", "moet nog", pad, dev, m["meetfout"]); continue
            st = m.get("status")
            if soort == "404":
                if st != 404: f("status", "blokkerend", pad, dev, f"niet-bestaande URL geeft status {st} in plaats van 404")
            elif st is None or st >= 500: f("status", "blokkerend", pad, dev, f"status {st}")
            elif st >= 400: f("404-link", "blokkerend", pad, dev, f"pagina geeft status {st}", doel=pad)
            if not self.live and st == 200 and m.get("shopifyTheme") != THEMA: f("thema", "blokkerend", pad, dev, f"Shopify.theme.id = {m.get('shopifyTheme')}")
            for kind, txt in m.get("logs", []):
                if kind == "console" and st == 404 and "status of 404" in txt: continue
                if kind == "pageerror": f("pageerror", "blokkerend", pad, dev, txt)
                elif kind == "console": f("console", "blokkerend", pad, dev, txt)
                else: f("aanvraag-mislukt", "moet nog", pad, dev, txt)
            if m.get("liquid"): f("liquid", "blokkerend", pad, dev, "Liquid-fout in de zichtbare tekst")
            if m.get("vertaling"): f("vertaling-ontbreekt", "blokkerend", pad, dev, "'translation missing' in de zichtbare tekst")
            for e in m.get("engels", []): f("engels", "blokkerend", pad, dev, e)
            for e in m.get("engels_attr", []): f("engels", "moet nog", pad, dev, f"in een attribuut (aria-label, placeholder of title): {e}")
            for e in m.get("plaats", []): f("plaatshouder", "blokkerend", pad, dev, e)
            if m.get("svgPlaats"): f("plaatshouder", "blokkerend", pad, dev, f"{m['svgPlaats']} grijze svg-plaatshouder(s) van Shopify zichtbaar")
            if m.get("overflowX", 0) > 1: f("overloop", "blokkerend" if dev == "telefoon" else "moet nog", pad, dev, f"{m['overflowX']} px te breed ({m.get('overflowEl')})")
            kl = sum(m.get("small", {}).values())
            if kl: f("kleine-tekst", "moet nog", pad, dev, f"{kl} elementen onder 14 px, bijv. " + "; ".join(list(m["small"])[:3]))
            tp = sum(m.get("tap", {}).values())
            if tp: f("tikdoel", "moet nog", pad, dev, f"{tp} tikdoelen onder 44x44 px, bijv. " + "; ".join(list(m["tap"])[:3]))
            ct = sum(m.get("contrast", {}).values())
            if ct: f("contrast", "moet nog", pad, dev, f"{ct} teksten onder 4,5:1, bijv. " + "; ".join(list(m["contrast"])[:3]))
            if m.get("bannerAandeel", 0) > 0.3: f("cookiebanner", "moet nog", pad, dev, f"de cookiebanner bedekt {int(m['bannerAandeel']*100)}% van het scherm")
            o = m.get("opmaak") or {}   # opmaakcontroles (JS2); een stand van voor de uitbreiding heeft deze sleutel niet
            if o.get("meetfout"): f("meetfout", "moet nog", pad, dev, "opmaakcontroles: " + o["meetfout"])
            if o.get("dubbel"):
                d = o["dubbel"]; f("dubbele-tekst", "moet nog", pad, dev, f"{len(d)} tekstblokken staan twee keer zichtbaar (samen {sum(x['len'] for x in d)} tekens), bijv. \"{d[0]['t']}\" in {' en '.join(d[0]['waar'])}")
            for x in o.get("kap", []): f("afgekapte-tekst", "moet nog", pad, dev, f"{x['el']}: {x['weg']} px tekst valt weg in de {x['as']} (vak {x['zicht']} px, inhoud {x['inhoud']} px, {x['regels']} regels), bijv. \"{x['vb']}\"")
            for x in o.get("rij", []): f("rijruimte", "moet nog", pad, dev, f"{x['min']} px tussen een kaart en de kaart eronder in {x['raster']} ({x['onder']} van {x['paren']} kaarten onder 12 px), bijv. onder \"{x['vb']}\"")
            for x in o.get("keuze", []): f("afgekapte-keuzelijst", "moet nog", pad, dev, f"{x['el']}: de gekozen optie \"{x['tekst']}\" is {x['tekstbreedte']} px breed, het vak biedt {x['ruimte']} px")
            if o.get("hoofdletter"): f("hoofdletter-optie", "moet nog", pad, dev, f"{len(o['hoofdletter'])} keuzeknoppen tonen een hoofdletter die niet in de waarde staat (text-transform: capitalize), bijv. " + "; ".join(o["hoofdletter"][:3]))
            for x in o.get("label", []): f("engels-label", "moet nog", pad, dev, f"Engelse optienaam in een label: \"{x['t']}\" ({x['waar']}, {x['el']}, {o.get('breedte')} px breed)")
            if dev == "telefoon" and o.get("kaartknop"):   # alleen op de telefoon: op desktop geldt de grens van 44 px niet
                sta = o.get("stat") or {}
                f("tikdoel-kaart", "moet nog", pad, dev, f"{sta.get('kaartknoppenKlein')} knoppen of links op {sta.get('kaartenKlein')} van {sta.get('kaartenTik')} productkaarten onder 44x44 px, bijv. " + "; ".join(f"{x['el']} ({x['n']}x)" for x in o["kaartknop"][:3]))
            if soort != "404" and st == 200:
                t = m.get("title") or ""; d = m.get("metaDesc")
                if not t: f("title", "blokkerend", pad, dev, "title ontbreekt")
                elif not (15 <= len(t) <= 60): f("title-lengte", "moet nog", pad, dev, f"title {len(t)} tekens: {t[:70]}")
                if d is None or not d.strip(): f("meta-omschrijving", "moet nog" if soort in ("winkelwagen", "beleid", "zoeken") else "blokkerend", pad, dev, "meta description ontbreekt")
                elif not (50 <= len(d) <= 155): f("meta-lengte", "moet nog", pad, dev, f"omschrijving {len(d)} tekens")
                if m.get("h1", 0) != 1 or m.get("h1Leeg"): f("h1", "blokkerend", pad, dev, f"{m.get('h1')} h1-koppen, {m.get('h1Leeg')} leeg: {m.get('h1Tekst')}")
                if m.get("sprongen"): f("koppen", "moet nog", pad, dev, "; ".join(m["sprongen"][:3]))
                if not m.get("canonical"): f("canonical", "moet nog", pad, dev, "canonical ontbreekt")
                if not m.get("ogImage"): f("og-image", "moet nog", pad, dev, "og:image ontbreekt")
                elif m["ogImage"].startswith("http:"): f("og-image", "moet nog", pad, dev, "og:image begint met http:")
                for x in m.get("ldFout", []): f("json-ld-ongeldig", "blokkerend", pad, dev, x)
                ld = set(m.get("ld", []))
                verwacht = {"home": ["Organization"], "product": ["Product", "BreadcrumbList"], "artikel": ["Article"], "blog": ["BreadcrumbList"], "collectie": ["BreadcrumbList"]}.get(soort, [])
                for t in verwacht:
                    if t not in ld and not (t == "Article" and ld & {"BlogPosting", "NewsArticle"}) and not (t == "Organization" and ld & {"LocalBusiness", "Store", "FurnitureStore", "HomeGoodsStore"}):
                        f("json-ld-type", "blokkerend" if soort in ("product", "artikel", "home") else "moet nog", pad, dev, f"{t} ontbreekt (gevonden: {sorted(ld) or 'niets'})")
                if m.get("faqZichtbaar") and "FAQPage" not in ld and soort in ("pagina", "product"): f("json-ld-type", "moet nog", pad, dev, f"FAQ zichtbaar, FAQPage ontbreekt (gevonden: {sorted(ld) or 'niets'})")
                if m.get("altOntbreekt"): f("alt", "moet nog", pad, dev, f"{len(m['altOntbreekt'])} beelden zonder alt-attribuut, bijv. {m['altOntbreekt'][:2]}")
                if m.get("altLeeg"): f("alt", "moet nog", pad, dev, f"{len(m['altLeeg'])} beelden met lege alt, bijv. {m['altLeeg'][:2]}")
                if m.get("kaartWeg"): f("kaartbeeld", "moet nog", pad, dev, f"{len(m['kaartWeg'])} van {m['kaarten']} kaartbeelden verliezen meer dan 5%, bijv. {m['kaartWeg'][:2]}")
        for l, st in s["linkstatus"].items():
            if st != 200 and not (isinstance(st, int) and 300 <= st < 400):
                for bron in s.get("linksbron", {}).get(l, ["?"])[:3]:
                    f("404-link", "blokkerend", bron, "beide", f"link {l} geeft {st}", doel=l)
        # linken naar paden die als pagina een 404 gaven
        gemeten404 = {k.split("|")[0] for k, m in s["meting"].items() if m.get("status") == 404 and m.get("soort") != "404"}
        for l in gemeten404:
            for bron in s.get("linksbron", {}).get(l, [])[:3]:
                if bron != l: f("404-link", "blokkerend", bron, "beide", f"link {l} geeft 404", doel=l)
        for naam, lst in s["stroom"].items():
            for x in lst:
                if x["ok"] is False:
                    kern = not (x["stap"].startswith("filter ") and "ontbreekt" in x["detail"])
                    soort = "stroom-filter" if naam == "filter" else ("stroom-menu" if naam == "menu" else "stroom-koop")
                    f(soort, "blokkerend" if kern and x["stap"] not in ("lade: tikdoelen minstens 44 px", "sortering staat in de URL (deelbaar)", "cookiebanner bedekt de koopknop niet") else "moet nog", "stroom " + naam, "telefoon", f"{x['stap']}: {x['detail']}")
                elif x["ok"] is None:
                    f("stroom-compleet", "moet nog", "stroom " + naam, "telefoon", f"{x['stap']}: {x['detail']}")
        for waar, lst in (s.get("stroom_label") or {}).items():   # lade en gevulde winkelwagen, gemeten in de koopstroom
            for x in lst:
                if x.get("t"): f("engels-label", "moet nog", "stroom koop", "telefoon", f"Engelse optienaam in een label: \"{x['t']}\" ({waar}, {x['el']}, 390 px breed)")
        # herhaling
        for fl in F:
            e = s["eerder"].get(f"{fl['pagina']}|{fl['apparaat']}")
            if e is not None and fl["ernst"] == "blokkerend": fl["herhaald"] = any(fl["soort"] == a for a, _ in e)
        # aanvaard
        for fl in F:
            for a in self.aanvaard():
                if a["soort"] != fl["soort"]: continue
                if a.get("doel") and a["doel"] != fl.get("doel"): continue
                if a.get("patroon") and not re.search(a["patroon"], fl["voorbeeld"]): continue
                if a.get("pagina") and not re.search(a["pagina"], fl["pagina"]): continue
                fl["ernst"] = a.get("ernst", "aanvaard"); fl["reden"] = a["reden"]; break
        seen = set(); U = []
        for fl in F:
            k = (fl["soort"], fl["pagina"], fl["apparaat"], fl["voorbeeld"])
            if k not in seen: seen.add(k); U.append(fl)
        return U

    # ---------- verslag
    def verslag(self):
        s = self.s; F = self.fouten_lijst()
        ERN = ["blokkerend", "moet nog", "bekend", "aanvaard"]
        tel = collections.defaultdict(lambda: collections.Counter())
        for fl in F: tel[fl["soort"]][fl["ernst"]] += 1
        paden = sorted({k.split("|")[0] for k in s["meting"]})
        n_tel = sum(1 for k in s["meting"] if k.endswith("|telefoon")); n_desk = sum(1 for k in s["meting"] if k.endswith("|desktop"))
        wacht = [] if self.volgende_pagina() is None else [self.volgende_pagina()[0]]
        overslaan = [k for k in s["urls"] if f"{k}|telefoon" not in s["meting"] and f"{k}|telefoon" not in s["niet"]] if not wacht else []
        niet = s["niet"]
        out = []
        out.append(f"SITE-TEST {DATUM} · {'live winkel' if self.live else 'voorvertoning thema ' + THEMA} · {'alle productpagina' + chr(39) + 's' if '--alles' in self.a else 'steekproef'}")
        out.append(f"Begin {s['begin']}; meettijd {s['duur']/60:.1f} minuten in {s['paginaladingen']} aanvragen; stand: {'KLAAR' if not wacht and 'koop' in s['stroom'] and 'filter' in s['stroom'] else 'ONVOLLEDIG (nog ' + str(len(wacht)) + ' pagina' + chr(39) + 's of stroom te meten; draai opnieuw)'}")
        out.append(f"Getoetst: {len(paden)} pagina's ({n_tel} metingen telefoon, {n_desk} desktop), {len(s['linkstatus'])} extra interne links gecontroleerd (van {len(s.get('linksbron', {}))} gevonden interne links zijn {sum(1 for l in s.get('linksbron', {}) if l in paden)} zelf als pagina gemeten), {len(s['stroom'])} stromen. Niet getoetst: {len(niet)}; {len(overslaan)} links uit de inhoud (één niveau diep) overgeslagen boven de grens van 40 (met --alles geen grens).")
        by = collections.Counter(fl["ernst"] for fl in F)
        out.append("")
        out.append(f"{'soort':<22}" + "".join(f"{e:>13}" for e in ERN))
        out.append("-" * (22 + 13 * len(ERN)))
        for soort in sorted(tel, key=lambda x: (-tel[x]["blokkerend"], -tel[x]["moet nog"], x)):
            out.append(f"{soort:<22}" + "".join(f"{tel[soort][e]:>13}" for e in ERN))
        out.append("-" * (22 + 13 * len(ERN)))
        out.append(f"{'totaal':<22}" + "".join(f"{by[e]:>13}" for e in ERN))
        out.append("")
        out.append("Blokkerend voor go-live = eindcriteria van het plan (404, console, Engels, titel/omschrijving/h1, gestructureerde gegevens, stroom). Een rij is een unieke combinatie van pagina, apparaat en melding.")
        soorten_gevolgd = {fl["soort"] for fl in F}
        for ern in ERN:
            sub = [fl for fl in F if fl["ernst"] == ern]
            if not sub: continue
            out.append(""); out.append("=" * 100); out.append(f"{ern.upper()} ({len(sub)})"); out.append("=" * 100)
            for soort in sorted({fl["soort"] for fl in sub}):
                ss = [fl for fl in sub if fl["soort"] == soort]
                # groepeer op voorbeeld zonder getallen om dezelfde melding samen te nemen
                grp = collections.OrderedDict()
                for fl in ss: grp.setdefault(re.sub(r"\d+", "#", fl["voorbeeld"])[:90], []).append(fl)
                out.append(f"\n[{soort}] {len(ss)} meldingen op {len({fl['pagina'] for fl in ss})} pagina's")
                for k, g in list(grp.items())[:12]:
                    pg = sorted({fl["pagina"] for fl in g}); dv = sorted({fl["apparaat"] for fl in g})
                    rep = " (herhaald)" if any(fl.get("herhaald") for fl in g) else (" (eenmalig; opnieuw meten na ronde 2)" if any(fl.get("herhaald") is False for fl in g) else "")
                    out.append(f"  - {g[0]['voorbeeld'][:170]}{rep}")
                    out.append(f"      pagina's ({len(pg)}): {', '.join(pg[:5])}{' ...' if len(pg) > 5 else ''}; apparaat: {', '.join(dv)}" + (f"; reden: {g[0]['reden']}" if g[0].get("reden") else ""))
                if len(grp) > 12: out.append(f"  ... en {len(grp) - 12} andere meldingen van deze soort (zie het JSON-bestand)")
        out.append(""); out.append("=" * 100); out.append("STROMEN OP DE TELEFOON"); out.append("=" * 100)
        for naam, lst in s["stroom"].items():
            out.append(f"\n[{naam}]")
            for x in lst: out.append(f"  {'ok  ' if x['ok'] else ('n.v.t' if x['ok'] is None else 'FOUT')} {x['stap']}: {x['detail']}")
        if niet:
            out.append(""); out.append("NIET GETOETST (geen fout)")
            for k, r in sorted(niet.items()): out.append(f"  {k}: {r}")
        out.append(""); out.append("GETOETSTE PAGINA'S")
        for p_ in paden:
            m = s["meting"].get(f"{p_}|telefoon") or s["meting"].get(f"{p_}|desktop") or {}
            out.append(f"  {m.get('status')}  {p_}  <- {', '.join(s['urls'].get(p_, {}).get('bron', [])[:2])}")
        txt = "\n".join(out) + "\n"
        uit_txt = os.path.join(ROOT, "analyse", f"site-test-{DATUM}{'-alles' if '--alles' in self.a else ''}{'-live' if self.live else ''}.txt")
        open(uit_txt, "w", encoding="utf-8").write(txt)
        data = {"datum": DATUM, "modus": self.naam, "paginas": len(paden), "tellingen": {k: dict(v) for k, v in tel.items()}, "totaal": dict(by),
                "stromen": s["stroom"], "niet_getoetst": niet, "fouten": F, "paginaladingen": s["paginaladingen"], "meettijd_minuten": round(s["duur"] / 60, 1),
                "onvolledig": bool(wacht), "getoetst": paden}
        json.dump(data, open(uit_txt[:-4] + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("\n".join(out[:out.index("") + 4 + len(tel) + 6]))
        print(f"\nverslag: {uit_txt}")
        return by["blokkerend"]


def afdruk(a):
    from playwright.sync_api import sync_playwright
    pad, naam = a[a.index("--afdruk") + 1], a[a.index("--afdruk") + 2]
    desk = "--desktop" in a
    uitmap = os.path.join(ROOT, "analyse", "schermafdrukken", DATUM); os.makedirs(uitmap, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        c = b.new_context(viewport={"width": 1280, "height": 900} if desk else {"width": 390, "height": 844}, device_scale_factor=2, is_mobile=not desk, has_touch=not desk)
        pg = c.new_page(); pg.goto(f"{BASE}/?preview_theme_id={THEMA}", wait_until="load"); time.sleep(2)
        pg.goto(BASE + pad, wait_until="load"); time.sleep(3)
        if "--zonder-banner" in a: pg.evaluate("document.querySelectorAll('#shopify-pc__banner,.m-cookie-banner').forEach(e=>e.style.display='none')")
        if "--klik" in a:
            pg.evaluate("document.querySelectorAll('#shopify-pc__banner,.m-cookie-banner').forEach(e=>e.style.display='none')")
            pg.locator(a[a.index("--klik") + 1]).first.tap(force=True) if not desk else pg.locator(a[a.index("--klik") + 1]).first.click(force=True); time.sleep(1.8)
        if "--naar" in a:
            pg.evaluate("window.scrollTo(0,document.body.scrollHeight/2)"); time.sleep(1.5)
            pg.evaluate("(s)=>{const e=document.querySelector(s);if(e)e.scrollIntoView({block:'center'})}", a[a.index("--naar") + 1]); time.sleep(1.5)
        if "--scroll" in a:
            pg.evaluate(f"window.scrollTo(0,{int(a[a.index('--scroll') + 1])})"); time.sleep(1.5)
        f = os.path.join(uitmap, f"h-{naam}.png"); pg.screenshot(path=f, full_page="--hele" in a); b.close()
    print(f)


def main():
    a = sys.argv[1:]
    if "--afdruk" in a: return afdruk(a)
    t = Test(a)
    if "--verslag" in a:
        t.laad(); return 1 if t.verslag() else 0
    t.draai()
    return 1 if t.verslag() else 0


if __name__ == "__main__":
    try: sys.exit(main())
    except SystemExit: raise
    except Exception as e:
        import traceback; traceback.print_exc(); sys.exit(2)
