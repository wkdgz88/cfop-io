(() => {
  const L = (document.documentElement.lang || 'en').slice(0, 2);
  const menu = document.querySelector('.lang');
  if (!menu) return;
  let pref = null;
  try { pref = localStorage.getItem('cfop-lang'); } catch (e) {}
  const remember = l => { try { localStorage.setItem('cfop-lang', l); } catch (e) {} };
  menu.querySelectorAll('a[hreflang]').forEach(a => {
    if (a.hreflang === L) a.setAttribute('aria-current', 'true');
    // keep the same screen of the app (#oll, #pll-learn...) when switching
    a.addEventListener('click', () => {
      remember(a.hreflang);
      if (a.dataset.app != null && location.hash) a.href = a.getAttribute('href').split('#')[0] + location.hash;
    });
  });
  document.addEventListener('click', e => { if (menu.open && !menu.contains(e.target)) menu.open = false; });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && menu.open) { menu.open = false; e.stopImmediatePropagation(); } }, true);

  // Spanish browser on an English page: offer the Spanish page once, quietly.
  // Never redirect (search engines and people sharing links both need the URL to mean one language).
  if (L !== 'en' || pref) return;
  const want = (navigator.languages || [navigator.language || '']).find(x => /^es\b/i.test(x));
  if (!want) return;
  const es = menu.querySelector('a[hreflang="es"]');
  const calm = () => !location.hash || /^#(home|oll|f2l|pll|beginner)?$/.test(location.hash);
  if (!es || !calm()) return;
  const bar = document.createElement('div');
  bar.className = 'lsug';
  bar.setAttribute('lang', 'es');
  bar.setAttribute('data-noi18n', '');
  bar.innerHTML = '<a>Ver cfop.io en español</a><button type="button" aria-label="Cerrar">×</button>';
  const go = bar.querySelector('a');
  go.href = es.getAttribute('href') + (es.dataset.app != null ? location.hash : '');
  go.addEventListener('click', () => remember('es'));
  const close = () => { bar.remove(); window.removeEventListener('hashchange', hc); };
  const hc = () => { if (!calm()) close(); };
  bar.querySelector('button').addEventListener('click', () => { remember('en'); close(); });
  window.addEventListener('hashchange', hc);
  document.body.appendChild(bar);
})();
