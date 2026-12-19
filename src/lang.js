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

  // Browser in a language we have, on an English page: offer that page once, quietly.
  // Never redirect (search engines and people sharing links both need the URL to mean one language).
  if (L !== 'en' || pref) return;
  const SAY = { es: 'Ver cfop.io en español', hi: 'cfop.io हिन्दी में देखें', fil: 'Tingnan ang cfop.io sa Filipino', pt: 'Ver o cfop.io em português', id: 'Lihat cfop.io dalam bahasa Indonesia', cs: 'Zobrazit cfop.io česky', fr: 'Voir cfop.io en français' };
  const code = x => (/^(fil|tl)\b/i.test(x) ? 'fil' : x.slice(0, 2).toLowerCase());
  const want = (navigator.languages || [navigator.language || '']).map(code).find(c => c === 'en' || SAY[c]);
  if (!want || want === 'en') return;
  const es = menu.querySelector(`a[hreflang="${want}"]`);
  const calm = () => !location.hash || /^#(home|oll|f2l|pll|beginner)?$/.test(location.hash);
  if (!es || !calm()) return;
  const bar = document.createElement('div');
  bar.className = 'lsug';
  bar.setAttribute('lang', want);
  bar.setAttribute('data-noi18n', '');
  bar.innerHTML = '<a></a><button type="button" aria-label="×">×</button>';
  bar.querySelector('a').textContent = SAY[want];
  const go = bar.querySelector('a');
  go.href = es.getAttribute('href') + (es.dataset.app != null ? location.hash : '');
  go.addEventListener('click', () => remember(want));
  const close = () => { bar.remove(); window.removeEventListener('hashchange', hc); };
  const hc = () => { if (!calm()) close(); };
  bar.querySelector('button').addEventListener('click', () => { remember('en'); close(); });
  window.addEventListener('hashchange', hc);
  document.body.appendChild(bar);
})();
