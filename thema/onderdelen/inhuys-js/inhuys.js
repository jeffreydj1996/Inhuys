/* inhuys.js (spoor C): twee kleine hulpjes voor teksten die in thema-bestanden vastliggen.
   1. Engelse aria-labels die Minimog hard in de HTML zet krijgen een Nederlandse tekst (alleen voor schermlezers).
   2. Vertrouwensregel in de winkelwagenlade, voor de afreken-knop; de lade wordt bij elke wijziging opnieuw opgebouwd. */
(function () {
  var VERTAAL = { 'Scroll to Top': 'Terug naar boven', 'Submit': 'Verzenden', 'Close': 'Sluiten', 'Previous': 'Vorige', 'Next': 'Volgende' };
  function vertaal() {
    document.querySelectorAll('[aria-label]').forEach(function (e) {
      var a = e.getAttribute('aria-label');
      if (VERTAAL[a]) e.setAttribute('aria-label', VERTAAL[a]);
      else if (/^\d+$/.test(a) && e.classList.contains('m-cart-icon-bubble')) e.setAttribute('aria-label', 'Winkelwagen');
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
  var t;
  function plan() { clearTimeout(t); t = setTimeout(function () { vertaal(); lade(); }, 60); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', plan); else plan();
  new MutationObserver(plan).observe(document.documentElement, { childList: true, subtree: true });
})();
