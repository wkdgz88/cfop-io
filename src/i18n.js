/* cfop.io translation layer for the app (index.html).
   The app is written in English. On a translated page (es/index.html) the
   build puts the dictionary in window.I18N before this script. Every piece of
   text the app shows is looked up as it appears, before the browser paints:
   - a block of text with inline tags (<b>, <kbd>, <a>...) is looked up whole,
     keyed by its text with the tags kept and attributes dropped, and numbers
     replaced by #. The translation must keep the same tags in the same order;
     its text pieces are written into the existing text nodes, so no element
     (or event handler) is ever replaced.
   - anything else is looked up text node by text node.
   - aria-label, title and placeholder are looked up the same way.
   Untranslated text stays in English. With ?i18n=miss the page logs every
   miss to window.I18N_MISS (used by src/i18n_harvest.js). */
(() => {
  const DICT = (window.I18N && window.I18N.t) || {};
  // keys ending in * match any text that starts with the rest (e.g. 'Alternatives: *')
  const PRE = Object.keys(DICT).filter(k => k.endsWith('*')).map(k => [k.slice(0, -1), DICT[k].replace(/\*$/, '')]).sort((a, b) => b[0].length - a[0].length);
  const get = key => {
    if (key in DICT) return DICT[key];
    for (const [p, t] of PRE) if (key.startsWith(p)) return t + key.slice(p.length);
    return null;
  };
  const MISS = /[?&]i18n=miss/.test(location.search) ? (window.I18N_MISS = new Set()) : null;
  const INL = new Set(['B', 'I', 'EM', 'STRONG', 'KBD', 'A', 'BR', 'SMALL', 'SPAN', 'U', 'CODE', 'SUP', 'SUB', 'MARK', 'S']);
  const SKIP = new Set(['SCRIPT', 'STYLE', 'SVG', 'svg', 'TEXTAREA', 'INPUT', 'CANVAS', 'NOSCRIPT', 'TITLE']);
  const ATTR = ['aria-label', 'title', 'placeholder'];
  const NUM = /\d+(?:[.:,]\d+)*/g;
  const letters = s => /[A-Za-z]{2}/.test(s);
  const ws = s => s.replace(/\s+/g, ' ');

  // fill '#' slots in a translation with the numbers from the original
  const fill = (tr, nums) => { let i = 0; return tr.replace(/#/g, () => nums[i++] ?? '#'); };
  const look = s => {
    const k = ws(s).trim().replace(/#/g, '№');  // a real # in the text is written № in the dictionary
    if (!letters(k)) return null;
    const nums = k.match(NUM) || [];
    const key = k.replace(NUM, '#');
    const tr = get(key);
    if (tr == null) { if (MISS) MISS.add(key); return null; }
    return fill(tr, nums).replace(/№/g, '#');
  };

  function inlineOnly(el) {
    for (const c of el.children) {
      if (!INL.has(c.tagName) || !inlineOnly(c)) return false;
    }
    return true;
  }
  const hasText = el => [...el.childNodes].some(n => n.nodeType === 3 && letters(n.data));
  function texts(el, out = []) {
    for (const n of el.childNodes) {
      if (n.nodeType === 3) { if (n.data.trim()) out.push(n); } else if (n.nodeType === 1 && n.tagName !== 'BR') texts(n, out);
    }
    return out;
  }
  function ser(el) {
    let o = '';
    for (const n of el.childNodes) {
      if (n.nodeType === 3) o += n.data;
      else if (n.nodeType === 1) { const t = n.tagName.toLowerCase(); o += t === 'br' ? '<br>' : `<${t}>${ser(n)}</${t}>`; }
    }
    return o;
  }
  // split a translation like 'Pon <b>esto</b> aquí' into its text pieces
  const pieces = tr => tr.split(/<[^>]+>/).filter(p => p.trim());

  function block(el) {
    const tn = texts(el);
    if (tn.length < 2) return false;
    const src = ws(ser(el)).trim().replace(/#/g, '№');
    if (!letters(src)) return false;
    const nums = src.match(NUM) || [];
    const key = src.replace(NUM, '#');
    const tr = get(key);
    if (tr == null) { if (MISS) MISS.add(key); return false; }
    const p = pieces(fill(tr, nums).replace(/№/g, '#'));
    if (p.length !== tn.length) { console.warn('i18n: tag mismatch', key); return false; }
    tn.forEach((n, i) => {
      const lead = /^\s/.test(n.data) && !/^\s/.test(p[i]) ? ' ' : '', trail = /\s$/.test(n.data) && !/\s$/.test(p[i]) ? ' ' : '';
      const v = lead + p[i] + trail;
      if (n.data !== v) n.data = v;
    });
    return true;
  }

  function attrs(el) {
    for (const a of ATTR) {
      const v = el.getAttribute(a);
      if (v) { const t = look(v); if (t != null && t !== v) el.setAttribute(a, t); }
    }
  }

  function walk(el) {
    if (el.nodeType === 3) { text(el); return; }
    if (el.nodeType !== 1 || SKIP.has(el.tagName) || el.closest('[data-noi18n]')) return;
    attrs(el);
    if (hasText(el) && inlineOnly(el) && block(el)) { el.querySelectorAll('*').forEach(attrs); return; }
    for (const c of [...el.childNodes]) {
      if (c.nodeType === 3) text(c); else walk(c);
    }
  }
  function text(n) {
    if (!n.data.trim()) return;
    const p = n.parentElement;
    if (!p || SKIP.has(p.tagName) || p.closest('svg,[data-noi18n]')) return;
    const t = look(n.data);
    if (t == null) return;
    const v = (/^\s/.test(n.data) ? ' ' : '') + t + (/\s$/.test(n.data) ? ' ' : '');
    if (n.data !== v) n.data = v;
  }
  // the smallest element that should be looked at again after a change
  function unit(n) {
    let el = n.nodeType === 1 ? n : n.parentElement;
    while (el && el.parentElement && INL.has(el.tagName) && inlineOnly(el.parentElement) && el.parentElement !== document.body) el = el.parentElement;
    return el;
  }

  window.i18nWalk = walk;
  const mo = new MutationObserver(ms => {
    const todo = new Set();
    for (const m of ms) {
      if (m.type === 'attributes') { if (m.target.nodeType === 1) attrs(m.target); continue; }
      const u = unit(m.target);
      if (u) todo.add(u);
    }
    mo.takeRecords();
    for (const u of todo) if (u.isConnected) walk(u);
    mo.takeRecords();
  });
  mo.observe(document.documentElement, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ATTR });
  document.addEventListener('DOMContentLoaded', () => walk(document.body));
})();
