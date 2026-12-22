/* inhuys.js (spoor C): twee kleine hulpjes voor teksten die in thema-bestanden vastliggen.
   1. Engelse aria-labels (alleen wat niet in een bronbestand kon: de lade en de onderbalk; 'Scroll to Top' en het winkelwagenlabel staan nu in de bron; 'Previous' en 'Next' van de slider blijven hier) die Minimog hard in de HTML zet krijgen een Nederlandse tekst (alleen voor schermlezers).
   2. Ronde 3: galerij lui laden, filterlade, 'Lees meer'. (De vertrouwensregel in de lade staat nu in snippets/cart-drawer.liquid.)
   3. Ronde 8: geen bediening bij een schuiver met één dia; 'Terug naar boven' op de telefoon alleen bij omhoog scrollen.
   4. Ronde 9a: ruimte onder de voet gelijk aan de vaste koopbalk; onder de productfoto geen bolletje bij één foto en een teller bij meer dan acht.
   5. Ronde 9b: het sleepblokje van de voor-na-foto heet 'Sleep om te vergelijken' (label 'Drag'); de knop onder de filters op de zoekpagina telt resultaten.
   6. Ronde 10: een kop met ' · ' in de tekst van de adviespagina krijgt het deel na de punt op een eigen regel. */
(function () {
  var VERTAAL = { 'Previous': 'Vorige', 'Next': 'Volgende', 'Submit': 'Verzenden', 'Close': 'Sluiten', 'product': 'Home', 'collection': 'Collectie', 'wishlist': 'Verlanglijst', 'account': 'Account', 'Drag': 'Sleep om te vergelijken' };
  function vertaal() {
    document.querySelectorAll('[aria-label]').forEach(function (e) {
      var a = e.getAttribute('aria-label');
      if (VERTAAL[a]) e.setAttribute('aria-label', VERTAAL[a]);
    });
  }
  // Collectietekst op de telefoon: langer dan zes regels krijgt 'Lees meer' (ronde 2; het inkorten zelf staat in CSS, zodat er bij het laden niets verspringt); de tekst staat in sections/collection-page-header.liquid
  function meer() {
    document.querySelectorAll('.m-collection-page-header__description').forEach(function (d) {
      var knop = d.parentNode.querySelector('[data-inhuys-meer]');
      if (!knop || knop.dataset.klaar) return;
      knop.dataset.klaar = '1';
      if (!window.matchMedia('(max-width: 767px)').matches) return;
      if (d.scrollHeight - d.clientHeight < 4) return;
      knop.classList.add('is-zichtbaar');
      knop.addEventListener('click', function () {
        var open = d.classList.toggle('is-open');
        knop.textContent = open ? 'Lees minder' : 'Lees meer';
        knop.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
    });
  }
  // Galerijbeelden vanaf de tweede (data-inhuys-lazy, zie snippets/product-thumbnail.liquid): pas laden als de slide bijna in beeld komt
  function lazy() {
    var imgs = document.querySelectorAll('img[data-inhuys-lazy]');
    if (!imgs.length) return;
    function laad(i) { if (i.dataset.srcset) i.srcset = i.dataset.srcset; if (i.dataset.src) i.src = i.dataset.src; i.removeAttribute('data-inhuys-lazy'); }
    if (!('IntersectionObserver' in window)) { imgs.forEach(laad); return; }
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); laad(e.target); } }); }, { rootMargin: '0px 100% 0px 100%' });
    imgs.forEach(function (i) { io.observe(i); });
  }
  // Filterlade: de groep heet 'Beschikbaarheid' (de titel komt uit Search & Discovery; het vakje heet al 'Op voorraad', dus niet twee keer dezelfde tekst), sluitknop toegankelijk, knop 'Toon N producten' onderaan op de telefoon
  function filters() {
    document.querySelectorAll('#CollectionFiltersForm > .m-filter--widget').forEach(function (w) {
      if (w.querySelector('input[name="filter.v.availability"]')) {
        var s = w.querySelector('.m-filter--widget-title span');
        if (s && s.textContent.trim() !== 'Beschikbaarheid') s.textContent = 'Beschikbaarheid';
      }
    });
    document.querySelectorAll('.m-sidebar--close').forEach(function (c) {
      if (c.getAttribute('role')) return;
      c.setAttribute('role', 'button'); c.setAttribute('tabindex', '0'); c.setAttribute('aria-label', 'Filters sluiten');
      c.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); c.click(); } });
    });
    var teller = document.querySelector('#ActiveFacets .inhuys-teller');
    document.querySelectorAll('.m-sidebar--content').forEach(function (sb) {
      var k = sb.querySelector('.inhuys-toon');
      if (!k) {
        k = document.createElement('button'); k.type = 'button'; k.className = 'inhuys-toon m-button m-button--primary';
        k.addEventListener('click', function () { var c = sb.querySelector('.m-sidebar--close'); if (c) c.click(); });
        sb.appendChild(k);
      }
      var n = teller ? parseInt(teller.textContent, 10) : NaN;
      var zoek = document.body.classList.contains('template-search');
      var txt = isNaN(n) ? (zoek ? 'Toon resultaten' : 'Toon producten') : (n === 1 ? (zoek ? 'Toon 1 resultaat' : 'Toon 1 product') : 'Toon ' + n + (zoek ? ' resultaten' : ' producten'));
      if (k.textContent !== txt) k.textContent = txt;
    });
  }
  // Ronde 4: beelden die het thema zelf plaatst (tekst met beeld, hoofdbeeld van een pagina, tekstkaarten) zonder alt: de kop van de sectie is de alt, zonder kop is het versiering
  function alts() {
    document.querySelectorAll('.m-image-with-text img, .m-hero img, .text-card-with-image img').forEach(function (i) {
      if ((i.getAttribute('alt') || '').trim() || i.closest('[aria-hidden="true"]')) return;
      var k = i.closest('.text-card-with-image, section'), h = k && k.querySelector('h1,h2,h3,h4,h5,h6'), tekst = h && h.textContent.trim();
      if (tekst) i.setAttribute('alt', tekst); else { i.setAttribute('alt', ''); i.setAttribute('aria-hidden', 'true'); }
    });
  }
  // Ronde 8: een schuiver met één dia krijgt geen bediening (pijlen en teller '1 / 1'); de stijl staat in inhuys.css (klasse inhuys-een-dia)
  function dias() {
    document.querySelectorAll('.m-slider-controls').forEach(function (c) {
      var tot = c.querySelector('.swiper-pagination-total'), n = NaN;
      if (tot) n = parseInt(tot.textContent, 10);
      else { var bol = c.querySelectorAll('.swiper-pagination-bullet'); if (bol.length) n = bol.length; }
      if (isNaN(n)) return;
      var een = n <= 1;
      if (c.classList.contains('inhuys-een-dia') !== een) c.classList.toggle('inhuys-een-dia', een);
    });
  }
  // Ronde 8: 'Terug naar boven' op de telefoon alleen tonen terwijl je omhoog scrolt en verder dan twee schermen bent; drie seconden na het scrollen verdwijnt de knop weer (stijl in inhuys.css)
  function boven() {
    var k = document.getElementById('scroll-to-top-button');
    if (!k || k.dataset.inhuysBoven) return;
    k.dataset.inhuysBoven = '1';
    var mq = window.matchMedia('(max-width: 767px)'), vorige = window.pageYOffset, omhoog = 0, klok;
    function weg() { k.classList.remove('inhuys-boven-zicht'); }
    document.documentElement.classList.add('inhuys-boven-js');
    window.addEventListener('scroll', function () {
      var y = window.pageYOffset, d = y - vorige;
      vorige = y;
      if (!mq.matches) return;
      if (d < 0) omhoog -= d; else if (d > 0) omhoog = 0;
      if (y > 2 * window.innerHeight && omhoog > 40) {
        k.classList.add('inhuys-boven-zicht');
        clearTimeout(klok); klok = setTimeout(weg, 3000);
      } else if (d > 0 || y <= 2 * window.innerHeight) { clearTimeout(klok); weg(); }
    }, { passive: true });
  }
  // Ronde 9a: de vaste koopbalk op de productpagina. Het thema meet de balk één keer en zet --f-sticky-atc-bar-height (ruimte onder de pagina); gebeurde dat voordat
  // de betaalknop geladen was, dan was de ruimte te klein en lag de balk over de onderste regel van de voet. De maat volgt nu de balk zolang die er is.
  function koopbalk() {
    var b = document.querySelector('.m-sticky-addtocart');
    if (!b || b.dataset.inhuysBalk) return;
    b.dataset.inhuysBalk = '1';
    var de = document.documentElement;
    function zet() {
      var h = getComputedStyle(b).display === 'none' ? 0 : Math.ceil(b.getBoundingClientRect().height);
      if (de.style.getPropertyValue('--f-sticky-atc-bar-height').trim() !== h + 'px') de.style.setProperty('--f-sticky-atc-bar-height', h + 'px');
    }
    zet();
    if ('ResizeObserver' in window) new ResizeObserver(zet).observe(b);
    window.addEventListener('resize', zet);
    window.addEventListener('load', function () { zet(); setTimeout(zet, 1500); });
  }
  // Ronde 9a: bolletjes onder de productfoto (telefoon). Eén foto: geen bolletje. Meer dan acht foto's: een teller ('3 / 25') in plaats van de rij; de stijl staat in inhuys.css
  function fotos() {
    document.querySelectorAll('.m-product-media--slider__pagination').forEach(function (pg) {
      var bol = pg.querySelectorAll('.swiper-pagination-bullet'), n = bol.length;
      if (!n) return;
      if (pg.classList.contains('inhuys-een-foto') !== (n === 1)) pg.classList.toggle('inhuys-een-foto', n === 1);
      if (pg.classList.contains('inhuys-veel-fotos') !== (n > 8)) pg.classList.toggle('inhuys-veel-fotos', n > 8);
      var tel = pg.parentNode.querySelector('.inhuys-fototeller');
      if (n <= 8) { if (tel) tel.parentNode.removeChild(tel); return; }
      if (!tel) { tel = document.createElement('p'); tel.className = 'inhuys-fototeller'; pg.parentNode.insertBefore(tel, pg.nextSibling); }
      var nu = 1;
      for (var i = 0; i < n; i++) if (bol[i].classList.contains('swiper-pagination-bullet-active')) nu = i + 1;
      var txt = nu + ' / ' + n;
      if (tel.textContent !== txt) tel.textContent = txt;
      if (!pg.dataset.inhuysTeller) {
        pg.dataset.inhuysTeller = '1';
        new MutationObserver(fotos).observe(pg, { attributes: true, attributeFilter: ['class'], subtree: true });
      }
    });
  }
  // Ronde 10: een kop in de tekst van de adviespagina met ' · ' ('3D-interieurontwerp compleet · prijs op aanvraag') brak midden in de woordgroep. Het deel na de punt
  // komt op een eigen regel in kleinere letter (klassen inhuys-kop-sub en inhuys-kop-punt, stijl in inhuys.css); de tekst van de kop blijft gelijk.
  function kopsub() {
    document.querySelectorAll('.inhuys-zonder-inleiding .rte h2').forEach(function (h) {
      if (h.dataset.inhuysSub) return;
      h.dataset.inhuysSub = '1';
      var tekst = h.textContent, i = tekst.lastIndexOf(' \u00b7 ');
      if (h.children.length || i < 1) return;
      var sub = document.createElement('span'), punt = document.createElement('span');
      sub.className = 'inhuys-kop-sub'; punt.className = 'inhuys-kop-punt'; punt.textContent = ' \u00b7 ';
      sub.appendChild(punt); sub.appendChild(document.createTextNode(tekst.slice(i + 3)));
      h.textContent = tekst.slice(0, i); h.appendChild(sub);
    });
  }
  var t;
  function plan() { clearTimeout(t); t = setTimeout(function () { vertaal(); meer(); lazy(); filters(); alts(); dias(); boven(); koopbalk(); fotos(); kopsub(); }, 60); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', plan); else plan();
  new MutationObserver(plan).observe(document.documentElement, { childList: true, subtree: true });
})();
