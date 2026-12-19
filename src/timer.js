(() => {
  const J = window.TIMER_TXT, KEY = 'cfop-timer', $ = id => document.getElementById(id);
  const pad = $('tpad'), out = $('ttime'), hint = $('thint'), scr = $('tscr');
  const H = matchMedia('(pointer:coarse)').matches ? J.touchHint : J.startHint;
  let solves = [], st = 'idle', t0 = 0, raf = 0, holdT = 0, insp = false, i0 = 0, ipen = 0, cur = '';
  try { solves = JSON.parse(localStorage.getItem(KEY)) || []; insp = !!JSON.parse(localStorage.getItem(KEY + '-insp')); } catch (e) {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(solves.slice(-1000))); } catch (e) {} };

  // 20 random moves: never the same face twice in a row, never three on one axis (like R L R)
  function scramble() {
    const F = 'URFDLB', S = ['', "'", '2'], ax = f => 'URFDLB'.indexOf(f) % 3, m = [];
    while (m.length < 20) {
      const f = F[Math.random() * 6 | 0], a = m[m.length - 1], b = m[m.length - 2];
      if (a && a[0] === f) continue;
      if (a && b && ax(a[0]) === ax(f) && ax(b[0]) === ax(f)) continue;
      m.push(f + S[Math.random() * 3 | 0]);
    }
    return m.join(' ');
  }
  const fmt = ms => {
    if (ms === Infinity) return 'DNF';
    const c = Math.floor(ms / 10), s = Math.floor(c / 100), m = Math.floor(s / 60);
    const cs = String(c % 100).padStart(2, '0');
    return m ? m + ':' + String(s % 60).padStart(2, '0') + '.' + cs : s + '.' + cs;
  };
  const val = x => x.p < 0 ? Infinity : x.t + x.p;
  const show = x => x.p < 0 ? 'DNF' : fmt(x.t + x.p) + (x.p ? '+' : '');
  function ao(n) {
    if (solves.length < n) return '–';
    const v = solves.slice(-n).map(val).sort((a, b) => a - b).slice(1, -1);
    return v.some(x => x === Infinity) ? 'DNF' : fmt(v.reduce((a, b) => a + b, 0) / v.length);
  }
  function newScr() { cur = scramble(); scr.textContent = cur; }
  function stats() {
    const best = solves.length ? Math.min(...solves.map(val)) : null;
    $('tbest').textContent = best === null ? '–' : fmt(best);
    $('tao5').textContent = ao(5); $('tao12').textContent = ao(12); $('tn').textContent = solves.length;
    const ul = $('tlist'); ul.textContent = '';
    solves.slice(-50).reverse().forEach((x, i) => { const li = document.createElement('li'); li.textContent = show(x); li.title = x.s; ul.appendChild(li); });
    $('tlast').hidden = !solves.length || st !== 'idle';
    $('tclearw').hidden = !solves.length;
    if (solves.length) { const l = solves[solves.length - 1]; $('tp2').setAttribute('aria-pressed', l.p === 2000); $('tdnf').setAttribute('aria-pressed', l.p < 0); }
  }
  function set(s) { st = s; pad.dataset.s = s; document.body.classList.toggle('timing', s === 'run' || s === 'insp' || s === 'ready'); $('tlast').hidden = s !== 'idle' || !solves.length; }
  const tick = () => { out.textContent = fmt(performance.now() - t0); raf = requestAnimationFrame(tick); };
  const itick = () => {
    const e = (performance.now() - i0) / 1000, left = Math.ceil(15 - e);
    ipen = e > 17 ? -1 : e > 15 ? 2000 : 0;
    out.textContent = left > 0 ? left : ipen < 0 ? 'DNF' : '+2';
    raf = requestAnimationFrame(itick);
  };
  function down() {
    if (st === 'run') return stop();
    if (st === 'stopped') set('idle');
    if (st !== 'idle' && st !== 'insp') return;
    pad.dataset.h = 'hold';
    holdT = setTimeout(() => { pad.dataset.h = 'go'; }, 300);
  }
  function up() {
    if (st === 'stopped') { set('idle'); stats(); return; }
    const ready = pad.dataset.h === 'go';
    clearTimeout(holdT); pad.dataset.h = '';
    if (st === 'idle' && insp && ready) { set('insp'); i0 = performance.now(); ipen = 0; cancelAnimationFrame(raf); itick(); hint.textContent = J.inspHint; return; }
    if (!ready) return;
    cancelAnimationFrame(raf);
    if (st === 'insp' && ipen < 0) { finish(0, -1); return; }
    set('run'); t0 = performance.now(); hint.textContent = J.stopHint; tick();
  }
  function stop() { cancelAnimationFrame(raf); finish(performance.now() - t0, st === 'run' && insp ? ipen : 0); }
  function finish(t, p) {
    solves.push({ t: Math.round(t), p, s: cur, d: Date.now() }); save();
    out.textContent = p < 0 ? 'DNF' : fmt(t + p) + (p ? '+' : '');
    set('stopped'); hint.textContent = H; newScr(); stats();
  }
  const isKey = e => e.code === 'Space' && !/INPUT|BUTTON|A|SUMMARY|SELECT|TEXTAREA/.test(document.activeElement.tagName);
  addEventListener('keydown', e => {
    if (st === 'run') { e.preventDefault(); stop(); return; }
    if (e.code === 'Escape' && st === 'insp') { cancelAnimationFrame(raf); set('idle'); out.textContent = '0.00'; hint.textContent = H; return; }
    if (isKey(e)) { e.preventDefault(); if (!e.repeat) down(); }
  });
  addEventListener('keyup', e => { if (isKey(e) || (st === 'stopped' && e.code === 'Space')) { e.preventDefault(); up(); } else if (st === 'stopped') set('idle'); });
  pad.addEventListener('pointerdown', e => { e.preventDefault(); down(); });
  pad.addEventListener('pointerup', e => { e.preventDefault(); up(); });
  pad.addEventListener('pointercancel', () => { clearTimeout(holdT); pad.dataset.h = ''; });
  document.addEventListener('pointerdown', e => { if (st === 'run' && !pad.contains(e.target)) stop(); });
  pad.addEventListener('contextmenu', e => e.preventDefault());
  $('tnew').addEventListener('click', newScr);
  const pen = p => { const l = solves[solves.length - 1]; if (!l) return; l.p = l.p === p ? 0 : p; save(); out.textContent = show(l); stats(); };
  $('tp2').addEventListener('click', () => pen(2000));
  $('tdnf').addEventListener('click', () => pen(-1));
  $('tdel').addEventListener('click', () => { solves.pop(); save(); out.textContent = '0.00'; stats(); });
  const cl = $('tclear');
  cl.addEventListener('click', () => {
    if (cl.dataset.sure) { solves = []; save(); out.textContent = '0.00'; delete cl.dataset.sure; cl.textContent = J.clear; stats(); return; }
    cl.dataset.sure = 1; cl.textContent = J.sure; setTimeout(() => { delete cl.dataset.sure; cl.textContent = J.clear; }, 3000);
  });
  const ib = $('tinsp'); ib.checked = insp;
  ib.addEventListener('change', () => { insp = ib.checked; ib.blur(); try { localStorage.setItem(KEY + '-insp', insp); } catch (e) {} });
  hint.textContent = H;
  document.addEventListener('click', e => { const b = e.target.closest('#timer button'); if (b) b.blur(); });
  newScr(); set('idle'); stats();
})();
