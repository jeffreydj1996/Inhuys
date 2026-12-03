/* inhuys.js (spoor C): twee kleine hulpjes voor teksten die in thema-bestanden vastliggen.
   1. Engelse aria-labels (alleen wat niet in een bronbestand kon: de lade en de onderbalk; 'Scroll to Top' en het winkelwagenlabel staan nu in de bron; 'Previous' en 'Next' van de slider blijven hier) die Minimog hard in de HTML zet krijgen een Nederlandse tekst (alleen voor schermlezers).
   2. Vertrouwensregel in de winkelwagenlade, voor de afreken-knop; de lade wordt bij elke wijziging opnieuw opgebouwd. */
(function () {
  var VERTAAL = { 'Previous': 'Vorige', 'Next': 'Volgende', 'Submit': 'Verzenden', 'Close': 'Sluiten', 'product': 'Home', 'collection': 'Collectie', 'wishlist': 'Verlanglijst', 'account': 'Account' };
  function vertaal() {
    document.querySelectorAll('[aria-label]').forEach(function (e) {
      var a = e.getAttribute('aria-label');
      if (VERTAAL[a]) e.setAttribute('aria-label', VERTAAL[a]);
    });
  }
  function lade() {
    var tpl = document.getElementById('inhuys-vertrouwen-lade');
    if (!tpl || !tpl.content) return;
    document.querySelectorAll('m-cart-drawer .m-cart-drawer__footer').forEach(function (f) {
      if (f.querySelector('.inhuys-vertrouwen')) return;
      var knop = f.querySelector('button[name="checkout"]');
      if (!knop || !knop.parentElement || !knop.parentElement.parentNode) return;
      knop.parentElement.parentNode.insertBefore(tpl.content.cloneNode(true), knop.parentElement);
    });
  }
  // Collectietekst op de telefoon: langer dan zes regels krijgt 'Lees meer' (ronde 2); de tekst staat in sections/collection-page-header.liquid
  function meer() {
    document.querySelectorAll('.m-collection-page-header__description').forEach(function (d) {
      var knop = d.parentNode.querySelector('[data-inhuys-meer]');
      if (!knop || knop.dataset.klaar) return;
      knop.dataset.klaar = '1';
      if (!window.matchMedia('(max-width: 767px)').matches) return;
      d.classList.add('is-ingekort');
      if (d.scrollHeight - d.clientHeight < 4) { d.classList.remove('is-ingekort'); return; }
      knop.classList.add('is-zichtbaar');
      knop.addEventListener('click', function () {
        var open = d.classList.toggle('is-ingekort') === false;
        knop.textContent = open ? 'Lees minder' : 'Lees meer';
        knop.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
    });
  }
  var t;
  function plan() { clearTimeout(t); t = setTimeout(function () { vertaal(); lade(); meer(); }, 60); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', plan); else plan();
  new MutationObserver(plan).observe(document.documentElement, { childList: true, subtree: true });
})();
