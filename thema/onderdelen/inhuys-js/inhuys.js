/* inhuys.js (spoor C): twee kleine hulpjes voor teksten die in thema-bestanden vastliggen.
   1. Engelse aria-labels (alleen wat niet in een bronbestand kon: de lade en de onderbalk; 'Scroll to Top' en het winkelwagenlabel staan nu in de bron; 'Previous' en 'Next' van de slider blijven hier) die Minimog hard in de HTML zet krijgen een Nederlandse tekst (alleen voor schermlezers).
   2. Ronde 3: galerij lui laden, filterlade, 'Lees meer'. (De vertrouwensregel in de lade staat nu in snippets/cart-drawer.liquid.) */
(function () {
  var VERTAAL = { 'Previous': 'Vorige', 'Next': 'Volgende', 'Submit': 'Verzenden', 'Close': 'Sluiten', 'product': 'Home', 'collection': 'Collectie', 'wishlist': 'Verlanglijst', 'account': 'Account' };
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
      var txt = isNaN(n) ? 'Toon producten' : (n === 1 ? 'Toon 1 product' : 'Toon ' + n + ' producten');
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
  var t;
  function plan() { clearTimeout(t); t = setTimeout(function () { vertaal(); meer(); lazy(); filters(); alts(); }, 60); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', plan); else plan();
  new MutationObserver(plan).observe(document.documentElement, { childList: true, subtree: true });
})();
