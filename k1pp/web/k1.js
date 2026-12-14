/* k1 family web script: turns .k1-tabs into working tabs. Without it every panel simply shows.
   Tabs are buttons with role="tab" and aria-controls pointing at a .k1-panel. The url hash picks the tab. */
(function () {
  document.documentElement.classList.add('k1-js');
  function init() {
    var list = document.querySelector('.k1-tabs');
    if (!list) return;
    var tabs = Array.prototype.slice.call(list.querySelectorAll('[role="tab"]'));
    var panels = tabs.map(function (t) { return document.getElementById(t.getAttribute('aria-controls')); });

    function show(i, focus) {
      tabs.forEach(function (t, j) {
        var on = i === j;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        panels[j].hidden = !on;
      });
      if (focus) tabs[i].focus();
      tabs[i].scrollIntoView({ block: 'nearest', inline: 'center' });
    }
    function indexForHash() {
      var id = decodeURIComponent(location.hash.slice(1));
      if (!id) return 0;
      var el = document.getElementById(id);
      for (var j = 0; el && j < panels.length; j++) if (panels[j].contains(el)) return j;
      return 0;
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () {
        show(i, false);
        history.replaceState(null, '', '#' + panels[i].id);
        window.scrollTo(0, Math.min(window.scrollY, list.offsetTop));
      });
      t.addEventListener('keydown', function (e) {
        var n = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
        if (e.key === 'Home') n = -i;
        if (e.key === 'End') n = tabs.length - 1 - i;
        if (n === undefined) return;
        e.preventDefault();
        show((i + n + tabs.length) % tabs.length, true);
      });
    });
    window.addEventListener('hashchange', function () {
      var i = indexForHash(); show(i, false);
      var el = document.getElementById(decodeURIComponent(location.hash.slice(1)));
      if (el) el.scrollIntoView();
    });
    show(indexForHash(), false);
    document.documentElement.classList.add('k1-ready');
    var target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (target) target.scrollIntoView();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
