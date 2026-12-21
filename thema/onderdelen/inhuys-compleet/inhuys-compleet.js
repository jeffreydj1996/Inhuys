/* inhuys-compleet.js · "Maak het compleet" in de winkelwagenlade van Minimog 5.7.0 (spoor G). Geen bibliotheken.
   Signaal van het thema (zie plannen/site-compleet/G-popup.md):
   - 'product-ajax:added' op document (assets/theme-global.js, m-product-form onSubmitHandler; detail.product = antwoord van /cart/add.js met o.a. handle en variant_id)
     komt ná MinimogEvents 'cart-update', waarbij m-cart-items de lade al heeft ververst; dit geldt voor de productpagina, de snelle toevoeging en "Voeg toe" hieronder.
   - 'cart:updated' op document (assets/cart.js) na elke verversing van de lade (ook bij aantal wijzigen of verwijderen): hier staat de lade opnieuw opgebouwd.
   - MinimogEvents 'open-cart-drawer' wanneer de lade opent, ook via het winkelwagenicoon.
   Er wordt niets opgehaald of getoond zolang de lade dicht is, en nooit bij het laden van een pagina. */
(function () {
  'use strict';
  if (window.__inhuysCompleet) return;
  window.__inhuysCompleet = true;

  var MAX = 3, TITEL_KNOP = 'Voeg toe', TITEL_KIES = 'Kies uitvoering';
  var tabel = null, cache = {}, laatste = null, teller = 0;

  function leesTabel() {
    if (tabel) return tabel;
    var el = document.getElementById('inhuys-compleet-data');
    try { tabel = el ? JSON.parse(el.textContent) : {}; } catch (e) { tabel = {}; }
    return tabel;
  }
  function ladeOpen() {
    var d = document.querySelector('m-cart-drawer');
    return !!d && d.classList.contains('m-cart-drawer--active');
  }
  function geld(cent) {
    // Ronde 9a: zonder spatie na het valutateken ('€399,95'), zoals de prijzen van het thema; Intl zet er een harde spatie tussen
    try { return new Intl.NumberFormat('nl-NL', { style: 'currency', currency: (window.Shopify && window.Shopify.currency && window.Shopify.currency.active) || 'EUR' }).format(cent / 100).replace(/\s/g, ''); }
    catch (e) { return '€' + (cent / 100).toFixed(2).replace('.', ','); }
  }
  function beeldUrl(src, breedte) {
    if (!src) return '';
    try { var u = new URL(src.indexOf('//') === 0 ? 'https:' + src : src, location.href); u.searchParams.set('width', breedte); return u.href; }
    catch (e) { return src; }
  }
  function maakBox() {
    var box = document.querySelector('[data-inhuys-compleet]');
    if (box) return box;
    // Zonder snippet in cart-drawer.liquid: eigen blok onder de regels (het thema wist het bij elke verversing; cart:updated zet het terug).
    var body = document.getElementById('MinimogCartDrawerBody');
    if (!body) return null;
    box = document.createElement('div');
    box.className = 'inhuys-compleet';
    box.setAttribute('data-inhuys-compleet', '');
    box.hidden = true;
    box.innerHTML = '<h3 class="inhuys-compleet__titel" id="inhuys-compleet-titel">Maak het compleet</h3>' +
      '<ul class="inhuys-compleet__rij" role="list" aria-labelledby="inhuys-compleet-titel" tabindex="-1"></ul><p class="inhuys-compleet__melding" role="status" aria-live="polite"></p>';
    body.appendChild(box);
    return box;
  }
  function wagenHandles(box) {
    if (box.hasAttribute('data-in-wagen')) {
      var s = box.getAttribute('data-in-wagen');
      return Promise.resolve(s ? s.split(',') : []);
    }
    return fetch((window.Shopify && window.Shopify.routes ? window.Shopify.routes.root : '/') + 'cart.js', { headers: { Accept: 'application/json' } })
      .then(function (r) { return r.json(); })
      .then(function (c) { return c.items.map(function (i) { return i.handle; }); });
  }
  function haalProduct(handle) {
    if (!cache[handle]) {
      cache[handle] = fetch('/products/' + encodeURIComponent(handle) + '.js', { headers: { Accept: 'application/json' } })
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .catch(function () { return null; });
    }
    return cache[handle];
  }
  function kaart(p) {
    var li = document.createElement('li');
    li.className = 'inhuys-compleet__kaart';
    var url = p.url || ('/products/' + p.handle);
    var meer = p.variants.length > 1;
    var beeld = p.featured_image || (p.images && p.images[0]);
    var prijs = (p.price_varies ? 'Vanaf ' : '') + geld(p.price_min != null ? p.price_min : p.price);
    var a = document.createElement('a');
    a.className = 'inhuys-compleet__beeld'; a.href = url; a.tabIndex = -1; a.setAttribute('aria-hidden', 'true');
    if (beeld) {
      var img = document.createElement('img');
      img.src = beeldUrl(beeld, 320);
      img.srcset = beeldUrl(beeld, 160) + ' 160w, ' + beeldUrl(beeld, 320) + ' 320w, ' + beeldUrl(beeld, 480) + ' 480w';
      img.sizes = '(min-width: 480px) 140px, 150px';
      img.width = 150; img.height = 150; img.alt = ''; img.loading = 'lazy'; img.decoding = 'async';
      a.appendChild(img);
    }
    li.appendChild(a);
    var t = document.createElement('div'); t.className = 'inhuys-compleet__tekst';
    var n = document.createElement('a'); n.className = 'inhuys-compleet__naam'; n.href = url; var nt = document.createElement('span'); nt.className = 'inhuys-compleet__naam-tekst'; nt.textContent = p.title; n.appendChild(nt);
    var pr = document.createElement('p'); pr.className = 'inhuys-compleet__prijs'; pr.textContent = prijs;
    t.appendChild(n); t.appendChild(pr); li.appendChild(t);
    var knop;
    if (meer) {
      knop = document.createElement('a'); knop.href = url;
      knop.className = 'inhuys-compleet__knop inhuys-compleet__knop--link'; knop.textContent = TITEL_KIES;
      knop.setAttribute('aria-label', TITEL_KIES + ': ' + p.title);
    } else {
      var v = p.variants.filter(function (x) { return x.available; })[0] || p.variants[0];
      knop = document.createElement('button'); knop.type = 'button';
      knop.className = 'inhuys-compleet__knop'; knop.textContent = TITEL_KNOP;
      knop.setAttribute('aria-label', TITEL_KNOP + ': ' + p.title);
      knop.addEventListener('click', function () { voegToe(v.id, p, knop); });
    }
    li.appendChild(knop);
    return li;
  }

  function render(opties) {
    opties = opties || {};
    if (!opties.altijd && !ladeOpen()) return;
    var box = maakBox();
    if (!box) return;
    var mijn = ++teller;
    wagenHandles(box).then(function (inWagen) {
      var kop = laatste || box.getAttribute('data-laatste') || inWagen[0];
      var t = leesTabel();
      var bronnen = [kop].concat(inWagen).filter(function (h, i, arr) { return h && arr.indexOf(h) === i; });
      var kandidaten = [];
      bronnen.forEach(function (h) {
        (t[h] || []).forEach(function (c) { if (kandidaten.indexOf(c) < 0 && inWagen.indexOf(c) < 0) kandidaten.push(c); });
      });
      kandidaten = kandidaten.slice(0, MAX + 3);   // reserve voor producten die niet meer beschikbaar zijn
      if (!kandidaten.length) { box.hidden = true; return; }
      return Promise.all(kandidaten.map(haalProduct)).then(function (lijst) {
        if (mijn !== teller) return;   // een nieuwere aanroep heeft het overgenomen
        var ok = lijst.filter(function (p) { return p && p.available; }).slice(0, MAX);
        var rij = box.querySelector('.inhuys-compleet__rij');
        if (!ok.length || !rij) { box.hidden = true; return; }
        rij.textContent = '';
        ok.forEach(function (p) { rij.appendChild(kaart(p)); });
        box.hidden = false;
      });
    }).catch(function () { var b = document.querySelector('[data-inhuys-compleet]'); if (b) b.hidden = true; });
  }

  function melding(tekst) {
    var m = document.querySelector('[data-inhuys-compleet] .inhuys-compleet__melding');
    if (m) m.textContent = tekst || '';
  }
  // Toevoegen op dezelfde manier als m-product-form: /cart/add.js met de secties die het thema wil verversen,
  // daarna het thema-evenement 'cart-update' (ververst de lade) en 'product-ajax:added'.
  function voegToe(id, p, knop) {
    var d = document.querySelector('m-cart-drawer');
    knop.setAttribute('aria-busy', 'true'); knop.disabled = true; melding('');
    var secties = [];
    document.documentElement.dispatchEvent(new CustomEvent('cart:grouped-sections', { bubbles: true, detail: { sections: secties } }));
    var url = (window.MinimogSettings && window.MinimogSettings.routes && window.MinimogSettings.routes.cart_add_url) || '/cart/add.js';
    fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json', 'X-Requested-With': 'XMLHttpRequest' },
      body: JSON.stringify({ id: id, quantity: 1, sections: secties, sections_url: window.location.pathname })
    }).then(function (r) { return r.json(); }).then(function (antwoord) {
      if (antwoord.status) throw new Error(antwoord.description || antwoord.message || 'fout');
      laatste = p.handle;   // /cart/add.js met 'sections' geeft geen handle terug: het zojuist toegevoegde product is bekend uit de kaart (ronde 3, gevonden bij het testen)
      var T = window.MinimogTheme, E = window.MinimogEvents;
      if (E && T && T.pubSubEvents && antwoord.sections) E.emit(T.pubSubEvents.cartUpdate, { cart: antwoord, productVariantId: id });
      else document.dispatchEvent(new CustomEvent('cart:refresh', { detail: { open: true } }));
      document.dispatchEvent(new CustomEvent('product-ajax:added', { detail: { product: Object.assign({ handle: p.handle }, antwoord) } }));
    }).catch(function () {
      knop.removeAttribute('aria-busy'); knop.disabled = false;
      melding('Toevoegen lukte niet. Probeer het opnieuw of kies het product op zijn eigen pagina.');
    });
    if (d && !ladeOpen() && typeof d.open === 'function') d.open();
  }

  // Signalen van het thema
  document.addEventListener('product-ajax:added', function (e) {
    var pr = e.detail && e.detail.product;
    if (pr && pr.handle) laatste = pr.handle;
    setTimeout(function () { render(); }, 0);
  });
  document.addEventListener('cart:updated', function () { render(); });
  function koppelOpen() {
    var E = window.MinimogEvents, T = window.MinimogTheme;
    if (E && T && T.pubSubEvents && typeof E.subscribe === 'function') { E.subscribe(T.pubSubEvents.openCartDrawer, function () { render(); }); return true; }
    return false;
  }
  function startWaarnemer() {
    var d = document.querySelector('m-cart-drawer');
    if (!d || !window.MutationObserver) return;
    new MutationObserver(function () { if (ladeOpen()) render(); }).observe(d, { attributes: true, attributeFilter: ['class'] });
  }
  function start() { if (!koppelOpen()) startWaarnemer(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
  window.InhuysCompleet = { render: function () { render({ altijd: true }); } };
})();
