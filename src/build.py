"""Build index.html from src/page2.html and the JSON data files.
Run from the repo root: python3 src/build.py"""
import json, os
S = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(S)
j = lambda f: json.load(open(os.path.join(S, f)))
raw = lambda f: open(os.path.join(S, f)).read().strip()
dump = lambda o: json.dumps(o)
pll = {k: v for k, v in j('pll.json').items() if k not in ('E', 'H', 'Z')}
f2l = j('f2l.json')
def ren(o):
    if isinstance(o, list): return [ren(x) for x in o]
    if isinstance(o, dict):
        o = {k: ren(v) for k, v in o.items()}
        if 'g' in o: o['fam'] = o.pop('g')
        return o
    return o
html = open(os.path.join(S, 'page2.html')).read()
html = html.replace('__LANGJS__', raw('lang.js')).replace('__FONTS__', raw('fonts.html')).replace('/*__THEME__*/', raw('theme.css'))
for k, v in [('__DATA__', raw('oll.json')), ('__PLL__', dump(pll)), ('__SHORT__', raw('short.json')),
             ('__F2L__', dump(ren(f2l))), ('__PLLC__', raw('pll_cases.json'))]:
    html = html.replace(k, v)
open(os.path.join(R, 'index.html'), 'w').write(html)
print('index.html', len(html))

# ---------- translated copies of the app (es/index.html ...) ----------
# Same app, plus src/i18n.js and the language's dictionary src/i18n/<lang>.json.
# Head tags (lang, title, description, canonical, og) come from the "meta" part
# of the dictionary; hreflang tags link every language version together.
import re
LANGS = ['es', 'fr', 'pt', 'hi', 'fil', 'id', 'cs']
NAMES = {'en': 'English', 'es': 'Español', 'fr': 'Français', 'pt': 'Português', 'hi': 'हिन्दी', 'fil': 'Filipino', 'id': 'Indonesia', 'cs': 'Čeština'}
HL = {'fil': 'tl'}  # hreflang wants ISO 639-1: Filipino is listed as Tagalog (tl)
HOME_ALT = ''.join(f'<link rel="alternate" hreflang="{HL.get(l, l)}" href="https://cfop.io/{l}/">' for l in LANGS)
HOME_ALT = '<link rel="alternate" hreflang="en" href="https://cfop.io/">' + HOME_ALT + '<link rel="alternate" hreflang="x-default" href="https://cfop.io/">'
def langmenu(here):
    up = '' if here == 'en' else '../'
    return ''.join(f'<a href="{(up or "./") if l == "en" else up + l + "/"}" data-app hreflang="{l}" lang="{l}">{n}</a>'.replace(f'href="../{here}/"', 'href="./"') for l, n in NAMES.items())
en = html.replace('__LCODE__', 'EN').replace('__LANGMENU__', langmenu('en'))
en = en.replace('<link rel="canonical" href="https://cfop.io/">', '<link rel="canonical" href="https://cfop.io/">' + HOME_ALT)
open(os.path.join(R, 'index.html'), 'w').write(en)
JS = open(os.path.join(S, 'i18n.js')).read()
for lang in LANGS:
    d = json.load(open(os.path.join(S, 'i18n', lang + '.json')))
    for ln in open(os.path.join(S, 'i18n', lang + '.txt'), encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln.strip() or ln.startswith('//'):
            continue
        k, v = ln.split('\t')
        assert k not in d['t'] or d['t'][k] == v, ('duplicate', k)
        # same tags, same order: the translation fills the English text nodes one by one
        assert re.findall(r'<(/?[a-z]+)', k) == re.findall(r'<(/?[a-z]+)', v), ('tags differ', k)
        assert k.count('#') == v.count('#'), ('numbers differ', k)
        pieces = lambda x: [q for q in re.split(r'<[^>]+>', x.replace('*', '')) if q.strip()]
        assert len(pieces(k)) == len(pieces(v)), ('text pieces differ', lang, k)
        d['t'][k] = v
    m = d['meta']
    h = html.replace('__LCODE__', lang.upper()).replace('__LANGMENU__', langmenu(lang)).replace('<link rel="canonical" href="https://cfop.io/">', '<link rel="canonical" href="https://cfop.io/">' + HOME_ALT)
    h = h.replace('<html lang="en">', f'<html lang="{lang}">', 1)
    # AdSense code stays on the English home only (Google: no ad code on translated/templated copies)
    h = re.sub(r'<script async src="https://pagead2\.googlesyndication\.com/[^"]*" crossorigin="anonymous"></script>', '', h, count=1)
    h = re.sub(r'<title>[^<]*</title>', f'<title>{m["title"]}</title>', h, count=1)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{m["desc"]}">', h, count=1)
    h = h.replace('<link rel="canonical" href="https://cfop.io/">', f'<link rel="canonical" href="https://cfop.io/{lang}/">', 1)
    h = h.replace('<meta property="og:url" content="https://cfop.io/">', f'<meta property="og:url" content="https://cfop.io/{lang}/"><meta property="og:locale" content="{m["locale"]}">', 1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{m["ogtitle"]}">', h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{m["desc"]}">', h, count=1)
    # structured data: language, URL and description
    h = h.replace('"url":"https://cfop.io/","applicationCategory"', f'"url":"https://cfop.io/{lang}/","inLanguage":"{lang}","applicationCategory"', 1)
    h = h.replace('"operatingSystem":"Any (web browser)"', f'"operatingSystem":"{m["os"]}"', 1)
    h = re.sub(r'("@type":"WebApplication".*?"description":")[^"]*"', lambda x: x.group(1) + m['lddesc'] + '"', h, count=1)
    # links: shared files live one folder up; translated pages use their own slugs
    for a, b in m['links'].items():
        h = h.replace(f'href="{a}"', f'href="{b}"')
    # the static intro that search engines read before the app starts, in this language
    pre = re.search(r'<div class="home2 pre">.*?</div></main>', h, re.S)
    if pre and 'pre' in m:
        h = h.replace(pre.group(0), m['pre'] + '</main>', 1)
    # English-only pages (no translation yet) live one folder up
    for f in ('oll-algorithms/', 'pll-algorithms/', 'f2l-algorithms/', 'guides/how-to-solve-a-rubiks-cube/', 'resources/'):
        if f not in m['links']:  # translated pages may keep the English slug under their own folder
            h = h.replace(f'href="{f}"', f'href="../{f}"')
    for f in ('favicon.svg', 'favicon-192.png', 'favicon-32.png', 'apple-touch-icon.png', 'about.html', 'privacy.html', 'contact.html'):
        h = h.replace(f'href="{f}"', f'href="../{f}"')
    # crawlers that don't run JS should still see this language: translate plain one-text elements
    # (nav, buttons, headings) at build time. Scripts and styles are left alone; i18n.js does the rest live.
    def pretr(mm):
        t = mm.group(3)
        k = ' '.join(t.split())
        v = d['t'].get(k)
        if not k or '&' in k or v is None or '#' in k or '<' in v:
            return mm.group(0)
        return mm.group(1) + t[:len(t) - len(t.lstrip())] + v + t[len(t.rstrip()):] + mm.group(4)
    segs = re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<head>.*?</head>)', h, flags=re.S)
    h = ''.join(x if i % 2 else re.sub(r'(<(\w+)\b[^>]*>)([^<>]+)(</\2>)', pretr, x) for i, x in enumerate(segs))
    def preattr(mm):
        v = d['t'].get(mm.group(2))
        return mm.group(0) if v is None or '#' in mm.group(2) or '<' in v or '"' in v else f'{mm.group(1)}="{v}"'
    segs = re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<head>.*?</head>)', h, flags=re.S)
    h = ''.join(x if i % 2 else re.sub(r'\b(aria-label|title|placeholder)="([^"<>&]+)"', preattr, x) for i, x in enumerate(segs))
    dj = json.dumps({'t': d['t']}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    h = h.replace('</head>', f'<script>window.I18N={dj};\n{JS}</script></head>', 1)
    os.makedirs(os.path.join(R, lang), exist_ok=True)
    open(os.path.join(R, lang, 'index.html'), 'w').write(h)
    print(lang + '/index.html', len(h), len(d['t']), 'strings')
