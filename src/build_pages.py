"""Build the static guide pages, FAQ, sitemap.xml and robots.txt.

Run from the repo root:  python3 src/build_pages.py
Add --preview to write links that end in index.html (for previews that
can't serve folder URLs). Never commit a --preview build.

Every algorithm shown comes from src/*.json (the same data the trainer uses,
checked with src/cube.py), except the three 2-look OLL edge algs, which are
checked in check_pages() below.
"""
import json, os, sys, html, math
from datetime import date

S = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(S)
sys.path.insert(0, S)
import cube

PREVIEW = '--preview' in sys.argv
SITE = 'https://cfop.io'
TODAY = date.today().isoformat()
OLL = {c['n']: c for c in json.load(open(os.path.join(S, 'oll.json')))['cases']}
PLLC = {c['n']: c for c in json.load(open(os.path.join(S, 'pll_cases.json')))}
PLL = json.load(open(os.path.join(S, 'pll.json')))
F2L = {c['n']: c for c in json.load(open(os.path.join(S, 'f2l.json')))}

# 2-look OLL edge algs (not in oll.json as edge-only cases)
LINE = "F R U R' U' F'"
ELL = "F U R U' R' F'"          # same alg as OLL 44 in the trainer
DOT = "F R U R' U' F' f R U R' U' f'"

# ---------- pictures (ported from the trainer's svg / pllSvg / f2lSvg) ----------
CC = {'g': '#2f9e5b', 'r': '#e23b2e', 'b': '#2f6fd6', 'o': '#f08a24', 'y': '#ffd21f', 'w': '#f4f4f0', 'x': '#4a4d57', 'k': '#4a4d57'}


def top_svg(p, fill, label):
    s, g, t = 20, 3, 7
    W = 3 * s + 2 * t + 4 * g
    pos = lambda k: 0 if k == 0 else t + g + 3 * (s + g) if k == 4 else t + g + (k - 1) * (s + g)
    o = ''
    for r in range(5):
        for c in range(5):
            ir, ic = 0 < r < 4, 0 < c < 4
            if not ir and not ic:
                continue
            o += f'<rect x="{pos(c)+g/2:g}" y="{pos(r)+g/2:g}" width="{s if ic else t}" height="{s if ir else t}" rx="3" fill="{fill(p[r*5+c])}"/>'
    return f'<svg viewBox="{-g} {-g} {W+2*g:g} {W+2*g:g}" role="img" aria-label="{html.escape(label)}">{o}</svg>'


def oll_svg(p, label):
    return top_svg(p, lambda ch: '#ffd21f' if ch == '1' else '#2c2f36' if ch == 'x' else '#464953', label)


def pll_svg(p, label):
    return top_svg(p, lambda ch: CC.get(ch, CC['x']), label)


def f2l_svg(d, label):
    c, s = math.cos(math.pi / 6), .5
    P = lambda x, y, z: ((x - z) * c, (-y + (x + z) * s))
    pt = lambda a: ' '.join(f'{q[0]*10:.2f},{q[1]*10:.2f}' for q in a)
    o = []
    quad = lambda pts, col: o.append(f'<polygon points="{pt(pts)}" fill="{CC[col]}" stroke="#16171b" stroke-width=".9" stroke-linejoin="round"/>')
    for r in range(3):
        for q in range(3):
            z0, x0 = -1.5 + r, -1.5 + q
            quad([P(x0, 1.5, z0), P(x0+1, 1.5, z0), P(x0+1, 1.5, z0+1), P(x0, 1.5, z0+1)], d[r*3+q])
    for r in range(3):
        for q in range(3):
            y0, x0 = 1.5 - r, -1.5 + q
            quad([P(x0, y0, 1.5), P(x0+1, y0, 1.5), P(x0+1, y0-1, 1.5), P(x0, y0-1, 1.5)], d[9+r*3+q])
    for r in range(3):
        for q in range(3):
            y0, z0 = 1.5 - r, 1.5 - q
            quad([P(1.5, y0, z0), P(1.5, y0, z0-1), P(1.5, y0-1, z0-1), P(1.5, y0-1, z0)], d[18+r*3+q])
    return f'<svg viewBox="-30 -32 60 63" role="img" aria-label="{html.escape(label)}">{"".join(o)}</svg>'


# 2-look OLL edge pictures (5x5, back row first): 1 yellow, 0 not yellow,
# x = a corner sticker, which doesn't matter yet
P_LINE = 'xx1xx' 'xx0xx' '01110' 'xx0xx' 'xx1xx'
P_ELL = 'xx0xx' 'xx1xx' '01101' 'xx0xx' 'xx1xx'
P_DOT = 'xx1xx' 'xx0xx' '10101' 'xx0xx' 'xx1xx'


def check_pages():
    """The edge algs must orient the edges shown in their picture."""
    def flipped(alg):
        st = cube.apply(cube.solved(), cube.inv(cube.parse(alg)))
        Y = cube.centers(st)[(0, 1, 0)]
        nm = {(1, 1, 0): 'R', (-1, 1, 0): 'L', (0, 1, 1): 'F', (0, 1, -1): 'B'}
        return sorted(nm[sk[0]] for sk in st if sk[0] in nm and sk[2] == Y and sk[1] != (0, 1, 0))
    def from_pic(p):  # edges with a yellow side sticker
        return sorted(k for k, i in (('B', 2), ('L', 10), ('R', 14), ('F', 22)) if p[i] == '1')
    assert flipped(LINE) == from_pic(P_LINE) == ['B', 'F'], flipped(LINE)
    assert flipped(ELL) == from_pic(P_ELL) == ['F', 'R'], flipped(ELL)
    assert flipped(DOT) == from_pic(P_DOT) == ['B', 'F', 'L', 'R'], flipped(DOT)
    assert OLL[44]['alg'] == ELL


# ---------- page shell ----------
LOGO = ('<svg viewBox="0 0 26 26" aria-hidden="true"><rect width="26" height="26" rx="6" fill="#1c1e24"/><g fill="#ffd21f">'
        '<rect x="4" y="4" width="5" height="5" rx="1"/><rect x="10.5" y="4" width="5" height="5" rx="1" fill="#464953"/>'
        '<rect x="17" y="4" width="5" height="5" rx="1"/><rect x="4" y="10.5" width="5" height="5" rx="1" fill="#464953"/>'
        '<rect x="10.5" y="10.5" width="5" height="5" rx="1"/><rect x="17" y="10.5" width="5" height="5" rx="1" fill="#464953"/>'
        '<rect x="4" y="17" width="5" height="5" rx="1"/><rect x="10.5" y="17" width="5" height="5" rx="1" fill="#464953"/>'
        '<rect x="17" y="17" width="5" height="5" rx="1"/></g></svg>')

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#f3f1eb,#111216);--ink:light-dark(#16171b,#ecebe6);--mute:light-dark(#6a6c73,#9a9ca5);--line:light-dark(#e0ddd4,#272930);--card:light-dark(#fff,#1a1c21);--soft:light-dark(#ebe8e0,#22242b);--body:light-dark(#33353b,#c9cad0);--pl:#1c1e24;--y:#ffd21f}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 Rubik,system-ui,sans-serif}
a{color:inherit}:focus-visible{outline:3px solid #e23b2e;outline-offset:2px}
.bar{border-bottom:1px solid var(--line)}.bar>div{max-width:1080px;margin:0 auto;padding:12px max(3vw,16px);display:flex;align-items:center;gap:20px;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:8px;font-weight:700;text-decoration:none}.logo svg{width:22px;height:22px}
nav{display:flex;gap:2px;flex-wrap:wrap}nav a{color:var(--mute);text-decoration:none;padding:6px 10px;border-radius:8px;font-size:15px}nav a:hover,nav a[aria-current]{color:var(--ink)}nav a[aria-current]{background:var(--soft)}
main{max-width:1080px;margin:0 auto;padding:clamp(20px,4vw,48px) max(3vw,16px) 40px}
article{max-width:680px}article.wide{max-width:none}.wide>p,.wide>ul,.wide>ol,.wide>.note,.wide>.go,.wide>h2{max-width:680px}
.case[id]{scroll-margin-top:16px}.cases.one{grid-template-columns:minmax(150px,200px)}.bigalg .alg{white-space:normal;font-size:20px;line-height:1.7;padding:4px 10px}.case small{color:var(--mute);font-size:13px;line-height:1.4}.case .alt{font-size:13px;color:var(--mute);margin:0}
.crumbs{font-size:14px;color:var(--mute);margin:0 0 14px}.crumbs a{text-decoration:none}.crumbs a:hover{color:var(--ink)}
h1{font-size:clamp(30px,4.4vw,42px);line-height:1.12;margin:0 0 14px;letter-spacing:-.015em}
.lede{font-size:clamp(18px,2vw,20px);color:var(--body);margin:0 0 8px}
h2{font-size:22px;line-height:1.25;margin:44px 0 8px;letter-spacing:-.005em}h3{font-size:18px;margin:26px 0 4px}
p,li{color:var(--body)}li{margin:4px 0}
.alg{font-weight:500;word-spacing:.2em;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:2px 8px;white-space:nowrap;font-size:.95em}
.cases{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;margin:18px 0 8px}
.case{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px;display:flex;flex-direction:column;gap:8px;box-shadow:0 1px 2px #0000000a,0 8px 24px -18px #0003}
.case .pic{background:var(--pl);border-radius:12px;padding:14px;width:112px;align-self:center}.case .pic.iso{background:none;padding:0;width:120px}
.case .pic svg,.case .pic img{display:block;width:100%;height:auto}
.case b{font-size:16px}.case p{margin:0;font-size:15px}.case .alg{white-space:normal;display:block;font-size:15px;padding:6px 10px}
.go{margin:30px 0;background:var(--pl);color:#f0efe9;border-radius:20px;padding:22px 24px;display:flex;gap:16px 24px;align-items:center;flex-wrap:wrap;box-shadow:0 18px 40px -28px #000c}
.go div{flex:1 1 260px}.go strong{display:block;font-size:19px;margin-bottom:2px}.go p{margin:0;color:#b9bbc3;font-size:15px}
.go .btns{display:flex;gap:8px;flex-wrap:wrap;flex:0 1 auto}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 18px;border-radius:12px;text-decoration:none;font-weight:700;background:var(--y);color:#16171b;white-space:nowrap}
.btn:hover{filter:brightness(1.05)}.btn.alt{background:#2b2e36;color:#f0efe9;font-weight:500}.btn.alt:hover{background:#353944}
.note{background:var(--soft);border-radius:14px;padding:14px 18px;margin:20px 0;font-size:16px}.note p{margin:0}
.list{list-style:none;padding:0;display:grid;gap:12px;margin:24px 0}.list a{display:block;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 20px;text-decoration:none;box-shadow:0 1px 2px #0000000a}
.list a:hover{border-color:var(--mute)}.list b{display:block;font-size:18px}.list span{color:var(--mute);font-size:15px}
details{border-bottom:1px solid var(--line);padding:4px 0}summary{cursor:pointer;font-weight:500;font-size:18px;padding:12px 0;list-style:none;display:flex;justify-content:space-between;gap:16px}
summary::-webkit-details-marker{display:none}summary:after{content:"+";color:var(--mute);font-weight:400}details[open] summary:after{content:"\\2212"}
details div{padding:0 0 12px}details div p{margin:0 0 10px}
.next{margin-top:48px;padding-top:20px;border-top:1px solid var(--line);font-size:16px}
.foot{margin-top:64px;padding:20px 0 8px;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px 24px;font-size:13px;color:var(--mute)}.foot .fl{display:flex;flex-wrap:wrap;gap:6px 20px}.foot a{text-decoration:none}.foot a:hover{color:var(--ink)}
.grow{flex:1}.lang{position:relative;margin-left:auto}.lang summary{list-style:none;cursor:pointer;width:38px;height:38px;display:grid;place-items:center;border-radius:10px;color:var(--mute)}.lang summary::-webkit-details-marker{display:none}
.lang summary:hover,.lang[open] summary{color:var(--ink);background:var(--soft)}
.lmenu{position:absolute;right:0;top:calc(100% + 6px);z-index:20;min-width:150px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:6px;box-shadow:0 1px 2px #0000000d,0 14px 34px -14px #0000004d;animation:lmin .16s ease-out}
.lmenu a{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:9px 12px;border-radius:9px;text-decoration:none;font-size:15px}.lmenu a:hover{background:var(--soft)}
.lmenu a[aria-current]::after{content:"";width:7px;height:7px;border-radius:50%;background:var(--ink)}
@keyframes lmin{from{opacity:0;transform:translateY(-4px)}}
.lsug{position:fixed;left:50%;bottom:max(18px,env(safe-area-inset-bottom));transform:translateX(-50%);z-index:30;display:flex;align-items:center;gap:4px;background:#1c1e24;color:#f0efe9;border-radius:999px;padding:5px 5px 5px 16px;box-shadow:0 14px 34px -12px #000a;font-size:15px;white-space:nowrap;animation:lsin .5s .6s both cubic-bezier(.2,.8,.2,1)}
.lsug a{color:inherit;text-decoration:none;font-weight:500;padding:6px 4px}.lsug a:hover{text-decoration:underline}
.lsug button{all:unset;cursor:pointer;width:30px;height:30px;display:grid;place-items:center;border-radius:50%;color:#9a9ca5;font-size:18px}.lsug button:hover{background:#2b2e36;color:#fff}
@keyframes lsin{from{opacity:0;transform:translate(-50%,10px)}}
.lang summary{width:auto!important;height:auto;min-height:36px;padding:0 10px 0 9px;gap:6px;display:flex!important;align-items:center;border:1px solid var(--line);border-radius:999px;font-size:14px;font-weight:500;letter-spacing:.02em;color:var(--ink)}.lang summary::after{content:none!important}.lang summary .lchev{opacity:.55;transition:transform .2s}.lang[open] summary .lchev{transform:rotate(180deg)}@media(max-width:480px){.lang summary{padding:0 7px;gap:4px}.lang summary .lchev{display:none}}
.tbl{border-collapse:collapse;width:100%;margin:16px 0;font-size:15px}.tbl th,.tbl td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top}.tbl th{font-size:13px;color:var(--mute);font-weight:500}.tbl td{color:var(--body)}
@media(prefers-reduced-motion:reduce){.lmenu,.lsug{animation:none}}
@media(max-width:560px){.go{padding:18px}.go .btns,.go .btn{width:100%}}
"""


UI = {
    'en': {'home_path': '', 'Home': 'Home', 'Beginner': 'Beginner', 'Guides': 'Guides', 'FAQ': 'FAQ', 'About': 'About',
           'Privacy': 'Privacy', 'Feedback': 'Feedback', 'Next': 'Next', 'locale': 'en_US', 'guides': 'guides/', 'faq': 'faq/',
           'Language': 'Language', 'site': 'cfop.io home'},
    'es': {'home_path': 'es/', 'Home': 'Inicio', 'Beginner': 'Principiante', 'Guides': 'Guías', 'FAQ': 'Preguntas', 'About': 'Acerca de',
           'Privacy': 'Privacidad', 'Feedback': 'Comentarios', 'Next': 'Siguiente', 'locale': 'es_ES', 'guides': 'es/guias/',
           'faq': 'es/preguntas-frecuentes/', 'Language': 'Idioma', 'site': 'Inicio de cfop.io'},
}
UI['hi'] = {'home_path': 'hi/', 'Home': 'होम', 'Beginner': 'शुरुआत', 'Guides': 'गाइड', 'FAQ': 'सवाल', 'About': 'About', 'Privacy': 'Privacy',
            'Feedback': 'Feedback', 'Next': 'आगे', 'locale': 'hi_IN', 'guides': 'hi/guides/', 'faq': 'hi/faq/', 'Language': 'भाषा', 'site': 'cfop.io होम'}
UI['fil'] = {'home_path': 'fil/', 'Home': 'Home', 'Beginner': 'Baguhan', 'Guides': 'Mga guide', 'FAQ': 'FAQ', 'About': 'About', 'Privacy': 'Privacy',
             'Feedback': 'Feedback', 'Next': 'Susunod', 'locale': 'fil_PH', 'guides': 'fil/guides/', 'faq': 'fil/faq/', 'Language': 'Wika', 'site': 'cfop.io home'}
UI['pt'] = {'home_path': 'pt/', 'Home': 'Início', 'Beginner': 'Iniciante', 'Guides': 'Guias', 'FAQ': 'Dúvidas', 'About': 'Sobre', 'Privacy': 'Privacidade',
            'Feedback': 'Sugestões', 'Next': 'Próximo', 'locale': 'pt_BR', 'guides': 'pt/guias/', 'faq': 'pt/perguntas-frequentes/', 'Language': 'Idioma', 'site': 'Início do cfop.io'}
UI['id'] = {'home_path': 'id/', 'Home': 'Beranda', 'Beginner': 'Pemula', 'Guides': 'Panduan', 'FAQ': 'FAQ', 'About': 'Tentang', 'Privacy': 'Privasi',
            'Feedback': 'Masukan', 'Next': 'Berikutnya', 'locale': 'id_ID', 'guides': 'id/panduan/', 'faq': 'id/faq/', 'Language': 'Bahasa', 'site': 'Beranda cfop.io'}
UI['cs'] = {'home_path': 'cs/', 'Home': 'Domů', 'Beginner': 'Začátečník', 'Guides': 'Návody', 'FAQ': 'Otázky', 'About': 'O webu', 'Privacy': 'Soukromí',
            'Feedback': 'Zpětná vazba', 'Next': 'Další', 'locale': 'cs_CZ', 'guides': 'cs/navody/', 'faq': 'cs/caste-dotazy/', 'Language': 'Jazyk', 'site': 'cfop.io domů'}
UI['fr'] = {'home_path': 'fr/', 'Home': 'Accueil', 'Beginner': 'Débutant', 'Guides': 'Guides', 'FAQ': 'FAQ', 'About': 'À propos', 'Privacy': 'Confidentialité',
            'Feedback': 'Avis', 'Next': 'Suivant', 'locale': 'fr_FR', 'guides': 'fr/guides/', 'faq': 'fr/faq/', 'Language': 'Langue', 'site': 'Accueil cfop.io'}
LANG_NAMES = {'en': 'English', 'es': 'Español', 'fr': 'Français', 'pt': 'Português', 'hi': 'हिन्दी', 'fil': 'Filipino', 'id': 'Indonesia', 'cs': 'Čeština'}
HL = {'fil': 'tl'}  # hreflang wants ISO 639-1: Filipino is listed as Tagalog (tl)
GLOBE = ('<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true">'
         '<circle cx="12" cy="12" r="9.3"/><path d="M2.9 12h18.2M12 2.7c2.5 2.6 3.7 5.7 3.7 9.3s-1.2 6.7-3.7 9.3c-2.5-2.6-3.7-5.7-3.7-9.3s1.2-6.7 3.7-9.3z"/></svg>')
LANG_JS = open(os.path.join(S, 'lang.js')).read()


def esc(s):
    return html.escape(s, quote=True)


class Page:
    def __init__(self, path, title, desc, h1, crumb=None, ld=None, nav=None, lang='en', alts=None, wide=False):
        self.path, self.title, self.desc, self.h1, self.crumb, self.ld, self.nav, self.wide = path, title, desc, h1, crumb, ld or [], nav, wide
        self.lang = lang
        self.ui = UI[lang]
        self.home = UI[lang]['home_path']
        # alts: {lang: path} of every language version of this page (hreflang)
        self.alts = alts or {lang: path}
        depth = path.count('/')
        self.root = '../' * depth

    def url(self):
        return SITE + '/' + self.path

    def link(self, path):
        """Link from this page to another page path ('' = home, 'faq/' ...)."""
        if PREVIEW and (path == '' or path.endswith('/')):
            path += 'index.html'
        if not PREVIEW and path in ('about.html', 'privacy.html', 'contact.html'):
            path = path[:-5]        # Cloudflare serves /about and redirects /about.html there
        return (self.root + path) or './'

    def app(self, hash_, ess=False):
        return self.link(self.home) + ('?set=ess' if ess else '') + '#' + hash_


def go_box(pg, title, text, buttons):
    b = ''.join(f'<a class="btn{" alt" if i else ""}" href="{esc(h)}">{esc(t)}</a>' for i, (t, h) in enumerate(buttons))
    return f'<aside class="go"><div><strong>{esc(title)}</strong><p>{esc(text)}</p></div><div class="btns">{b}</div></aside>'


def case_card(pic, name, text, alg, iso=False, id=None, alt=None, or_='Or'):
    a = f'<span class="alg">{esc(alg)}</span>' if alg else ''
    t = f'<p>{text}</p>' if text else ''
    o = f'<p class="alt">{or_}: {esc(alt)}</p>' if alt else ''
    i = f' id="{id}"' if id else ''
    return f'<div class="case"{i}><div class="pic{" iso" if iso else ""}">{pic}</div><b>{esc(name)}</b>{t}{a}{o}</div>'


def a(s):
    return f'<span class="alg">{esc(s)}</span>'


CONTACT_L = {'es': 'Contacto', 'pt': 'Contato', 'fr': 'Contact', 'hi': 'संपर्क', 'fil': 'Contact', 'id': 'Kontak', 'cs': 'Kontakt'}
ADS = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-3593326267271250" crossorigin="anonymous"></script>'


def ads_ok(pg):
    """AdSense code only on hand-written English articles (Google: no ad code on
    auto-generated or templated pages). Every page keeps the account meta tag."""
    return pg.lang == 'en' and (pg.path in ('faq/', 'learn-algorithms/') or
                                (pg.path.startswith('guides/') and pg.path != 'guides/'))


def render(pg, body, nxt=''):
    crumbs = ''
    ld = list(pg.ld)
    if pg.crumb:
        items = [(pg.ui['Home'], pg.home)] + pg.crumb
        crumbs = '<p class="crumbs">' + ' › '.join(
            f'<a href="{pg.link(p)}">{esc(n)}</a>' for n, p in items) + '</p>'
        ld.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + '/' + p}
            for i, (n, p) in enumerate(items + [(pg.h1, pg.path)])]})
    ldjson = json.dumps({'@context': 'https://schema.org', '@graph': ld}, ensure_ascii=False, separators=(',', ':')) if ld else ''
    u = pg.ui
    nav = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if pg.nav == k else ""}>{n}</a>' for k, n, h in [
        ('beginner', u['Beginner'], pg.app('beginner')), ('f2l', 'F2L', pg.app('f2l')), ('oll', 'OLL', pg.app('oll')), ('pll', 'PLL', pg.app('pll')),
        ('guides', u['Guides'], pg.link(u['guides'])), ('faq', u['FAQ'], pg.link(u['faq']))])
    alts = ''.join(f'<link rel="alternate" hreflang="{HL.get(l, l)}" href="{SITE}/{p}">' for l, p in pg.alts.items())
    if len(pg.alts) > 1 and 'en' in pg.alts:
        alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}/{pg.alts["en"]}">'
    # every language is listed; a language without this page links to its home
    menu = ''.join(f'<a href="{pg.link(pg.alts.get(l, UI[l]["home_path"]))}" hreflang="{l}" lang="{l}">{n}</a>' for l, n in LANG_NAMES.items())
    menu = f'<details class="lang"><summary aria-label="{u["Language"]}" title="{u["Language"]}">{GLOBE}<span class="lcode">{pg.lang.upper()}</span><svg class="lchev" width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></summary><div class="lmenu">{menu}</div></details>'
    og = SITE + '/og.png'
    return f'''<!DOCTYPE html>
<html lang="{pg.lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(pg.title)}</title>
<meta name="description" content="{esc(pg.desc)}">
<link rel="canonical" href="{pg.url()}">{alts}
<meta name="google-adsense-account" content="ca-pub-3593326267271250">{ADS if ads_ok(pg) else ""}
<meta property="og:type" content="article"><meta property="og:site_name" content="cfop.io"><meta property="og:url" content="{pg.url()}"><meta property="og:locale" content="{pg.ui['locale']}">
<meta property="og:title" content="{esc(pg.title)}"><meta property="og:description" content="{esc(pg.desc)}">
<meta property="og:image" content="{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pg.link('favicon.svg')}" type="image/svg+xml"><link rel="icon" href="{pg.link('favicon-192.png')}" sizes="192x192" type="image/png"><link rel="icon" href="{pg.link('favicon-32.png')}" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="{pg.link('apple-touch-icon.png')}">
<link rel="preload" href="/fonts/rubik-latin.woff2" as="font" type="font/woff2" crossorigin><style>@font-face{{font-family:Rubik;font-style:normal;font-weight:300 900;font-display:swap;src:url(/fonts/rubik-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}}@font-face{{font-family:Rubik;font-style:normal;font-weight:300 900;font-display:swap;src:url(/fonts/rubik-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF}}</style>
<style>{CSS.strip()}</style>
{f'<script type="application/ld+json">{ldjson}</script>' if ldjson else ''}
</head><body>
<header class="bar"><div><a class="logo" href="{pg.link(pg.home)}" aria-label="{u['site']}">{LOGO}<span>cfop.io</span></a><nav aria-label="Site">{nav}</nav><span class="grow"></span>{menu}</div></header>
<main><article{' class="wide"' if pg.wide else ''}>
{crumbs}<h1>{esc(pg.h1)}</h1>
{body}
{nxt}
</article>
<footer class="foot"><span>© 2026 cfop.io</span><span class="fl"><a href="{pg.link(u['guides'])}">{u['Guides']}</a><a href="{pg.link(u['faq'])}">{u['FAQ']}</a><a href="{pg.link('about.html')}">{u['About']}</a><a href="{pg.link('contact.html')}">{CONTACT_L.get(pg.lang, 'Contact')}</a><a href="{pg.link('privacy.html')}">{u['Privacy']}</a></span></footer>
</main><script>{LANG_JS}</script></body></html>
'''


def article_ld(pg):
    return {'@type': 'Article', 'headline': pg.h1, 'description': pg.desc, 'url': pg.url(), 'image': SITE + '/og.png',
            'inLanguage': pg.lang, 'dateModified': TODAY, 'author': {'@type': 'Organization', 'name': 'cfop.io', 'url': SITE + '/'},
            'publisher': {'@type': 'Organization', 'name': 'cfop.io', 'url': SITE + '/', 'logo': SITE + '/favicon.svg'}}


def nxt(pg, path, title):
    return f'<p class="next">{pg.ui["Next"]}: <a href="{pg.link(path)}">{esc(title)}</a></p>'


# ---------- guides ----------
GUIDES = []


def guide(path, title, desc, h1, blurb):
    def deco(fn):
        GUIDES.append((path, title, desc, h1, blurb, fn))
        return fn
    return deco


# ---------- beginner guide (text mirrors the app's #beginner written guide; pictures captured from it) ----------
BEG_PARTS = [
    ('The daisy', 'Hold the cube with yellow on top. Bring the four white edges up around the yellow centre, white facing up. It looks like a flower.', [
        ('In the middle layer', 'F', 'Turn the side that lifts it straight up to the top, with white facing up. If a petal is already in that spot, turn the top first to make room.'),
        ('On the bottom, white facing down', 'F2', 'Turn the top so the spot above it is empty. Then turn that side twice.'),
        ('On the bottom, white facing out', "F L' F'", 'Turn that side once to bring it into the middle layer. Lift it up like a middle edge. Then turn the first side back.'),
        ('On top, white facing out', "F U' R", 'Turn that side once to push it into the middle layer. Turn the top to make room, then lift it up.')]),
    ('White cross', 'Turn each white petal down to the bottom, one at a time, to make a white cross.', [
        ('Each petal', 'U F2', 'Pick a petal. Turn the top until its other colour matches the centre below it. Then turn that side twice, and the petal drops to the bottom. Do this for all four petals.')]),
    ('White corners', "Fill in the four white corners. One short pattern, R U R' U', does almost all the work. You just repeat it.", [
        ('Corner on the top layer', "R U R' U'", 'Its other two colours tell you where it goes: between the two centres with those colours. Turn the top until the corner sits right above that spot. Then turn the whole cube so that spot is at the front right. Repeat until it drops in: 1, 3 or 5 times.'),
        ('In its spot, but twisted', "R U R' U'", 'Hold it at the front right and repeat the same 4 moves until white is on the bottom. It takes 2 or 4 times.'),
        ('On the bottom, in the wrong spot', "R U R' U'", 'Hold that corner at the front right and do the 4 moves once. It pops up to the top. Now it is a top corner.')]),
    ('Middle layer', 'Put in the four edges of the middle layer. Find an edge on top with no yellow, line it up, and send it left or right.', [
        ('It goes to the right', "U R U' R' U' F' U F", 'Its top colour matches the right side. Do these 8 moves.'),
        ('It goes to the left', "U' L' U L U F U' F'", 'Its top colour matches the left side. These 8 moves are the mirror of the right ones.'),
        ('Every top edge has yellow', "U R U' R' U' F' U F", 'A middle edge is stuck in the wrong spot, or flipped. Hold it at the front right and do the "goes right" moves. It pops up to the top. Then look again.')]),
    ('Yellow cross', 'Now the top. Ignore the corners and look at the yellow edges. They make a dot, an L, a line or a cross.', [
        ('Dot', "F R U R' U' F'", 'Hold the cube any way and do these 6 moves once. Then look again.'),
        ('L shape', "F R U R' U' F'", 'Turn the top so the L points to the back and to the left, like the picture. Then do these 6 moves.'),
        ('Line', "F R U R' U' F'", 'Turn the top so the line goes from left to right, like the picture. Then do these 6 moves.')]),
    ('Yellow face', 'Make the whole top yellow. One 7-move pattern does it. Where you hold the cube depends on how many corners already show yellow on top.', [
        ('No corners yellow on top', "R U R' U R U2 R'", 'Turn the top until the front-left corner has yellow on its left side, like the picture. Then do these 7 moves and look again.'),
        ('One corner yellow on top', "R U R' U R U2 R'", 'Turn the top until the yellow-up corner is at the front left, like the picture. Then do these 7 moves. You may need to do them twice.'),
        ('Two corners yellow on top', "R U R' U R U2 R'", 'Turn the top until the front-left corner has yellow facing you, like the picture. Then do these 7 moves and look again.')]),
    ('Yellow corners', 'Move the top corners to their spots. Look for two corners on one side that match.', [
        ('One side has a matching pair', "R' F R' B2 R F' R' B2 R2", 'Turn the whole cube so the matching pair is at the back. Do these 9 moves. Then turn the top until the corners match their sides.'),
        ('No matching pair', "R' F R' B2 R F' R' B2 R2", 'Do these 9 moves once from anywhere. Then you will find a matching pair.')]),
    ('Yellow edges', 'Last part! Swap the top edges around until every side is done.', [
        ('One side is finished', "F2 U L R' F2 L' R U F2", 'Turn the whole cube so the finished side is at the back. Do these 9 moves. If it is not solved yet, do them once more.'),
        ('No side is finished', "F2 U L R' F2 L' R U F2", 'Do these 9 moves once from anywhere. Then one side will be done.')]),
]


def img(pg, src, alt, w=120):
    return f'<img src="{pg.link(src)}" alt="{esc(alt)}" width="{w}" height="{w}" loading="lazy" decoding="async">'


@guide('guides/how-to-solve-a-rubiks-cube/', 'How to solve a Rubik\'s Cube: easy beginner method in 8 steps · cfop.io',
       'Solve a Rubik\'s Cube with the beginner method: 8 simple steps with pictures, from the daisy to the last yellow edges. No long lists to memorise. Written so kids can follow it.',
       'How to solve a Rubik\'s Cube', 'The beginner method in 8 steps with pictures. Start here if you have never solved it.')
def g_beginner(pg):
    o = f'''
<p class="lede">The easiest way to solve a Rubik's Cube is the beginner method. You build the cube one layer at a time, like a house from the floor up: first a white cross, then the white corners, then the middle layer, then the yellow top. It takes 8 steps and only a few short sets of moves.</p>
<p>Most people solve it for the first time in under an hour. Hold the cube with <b>yellow on top</b> and <b>white on the bottom</b> the whole time. New to letters like {a("R")} and {a("U'")}? Read <a href="{pg.link('guides/cube-notation/')}">how to read cube moves</a> first. It takes two minutes.</p>
{go_box(pg, 'Want help with your own cube?', 'The guided solve on cfop.io asks what you see, shows a 3D picture, and gives you just the moves you need. It saves your place.', [('Do a guided solve', pg.app('beginner'))])}
<h2>The 8 steps</h2>
<ol>''' + ''.join(f'<li><a href="#step-{i+1}">{esc(t)}</a></li>' for i, (t, _, _) in enumerate(BEG_PARTS)) + '</ol>'
    for i, (t, intro, cases) in enumerate(BEG_PARTS):
        o += f'<h2 id="step-{i+1}">Step {i+1}: {esc(t)}</h2><p>{esc(intro)}</p><div class="cases">'
        for j, (l, mv, d) in enumerate(cases):
            o += case_card(img(pg, f'img/beginner/p{i+1}-{j+1}.webp', f'{t}: {l}'), l, esc(d), mv, iso=True)
        o += '</div>'
    o += f'''
<div class="note"><p><b>Solved it?</b> Well done. Now you're ready to get faster. The method most fast cubers use is called CFOP. Read <a href="{pg.link('guides/what-is-cfop/')}">what CFOP is</a> to see where to go next.</p></div>
<h2>Common questions</h2>
<h3>How long does it take to learn?</h3><p>Most people finish their first solve in 30 to 60 minutes with a guide. After a week of practice, many can do it from memory in 2 to 3 minutes.</p>
<h3>Do I need to memorise lots of moves?</h3><p>No. The beginner method uses about 6 short patterns, and you learn them by doing them. The rest is turning the right side to the front.</p>
<h3>What if I mess up in the middle?</h3><p>Go back to the first step that isn't finished and carry on from there. Nothing you did before is lost for good.</p>
'''
    return o


g_beginner.howto = ('How to solve a Rubik\'s Cube with the beginner method', '3x3 Rubik\'s Cube', 'step', lambda: BEG_PARTS)


@guide('guides/what-is-cfop/', 'What is CFOP? The Rubik\'s Cube speed method, explained step by step · cfop.io',
       'CFOP is the most popular way to solve a Rubik\'s Cube fast. Learn the four steps (Cross, F2L, OLL, PLL) in plain words, how many algorithms you need, what to learn first, and practice each step free.',
       'What is CFOP?', 'The four steps in plain words, how many algorithms you really need, and where to start.')
def g_what(pg):
    sune, tperm = OLL[27], PLLC['T']
    return f"""
<p class="lede">CFOP is the most popular way to solve a Rubik's Cube fast. It solves the cube in four steps: <b>Cross, F2L, OLL and PLL</b>. The name is just the first letter of each step.</p>
<p>Most of the fastest cubers in the world use it. It is the natural next step once you can solve the cube with a beginner method. Can't solve it yet? Start with <a href="{pg.link('guides/how-to-solve-a-rubiks-cube/')}">how to solve a Rubik's Cube</a>, or do a <a href="{pg.app('beginner')}">guided solve</a> on your own cube.</p>

<h2>The four steps at a glance</h2>
<ol>
<li><b>Cross.</b> Make a white plus sign on the bottom, with each edge matching the centre next to it. No algorithms, you work it out.</li>
<li><b>F2L (First Two Layers).</b> Pair a corner with its edge on top, then drop the pair into its slot. Four pairs and the bottom two layers are done.</li>
<li><b>OLL (Orient the Last Layer).</b> Make the whole top yellow. The sides can still be mixed up.</li>
<li><b>PLL (Permute the Last Layer).</b> Move the top pieces to their right places. Solved.</li>
</ol>
<div class="note"><p>Cubers hold the cube with the white cross on the <b>bottom</b> and yellow on <b>top</b>. Every guide on this site uses that hold.</p></div>

<h2>Step 1: Cross</h2>
<p><b>Goal:</b> the four white edges on the bottom, each one matching the centre beside it.</p>
<p><b>Why straight on the bottom?</b> In the beginner method you make a daisy on top first, then turn each petal down. In CFOP you skip the daisy and build the cross right on the bottom. It saves moves, and the top stays in view while you look for your F2L pieces.</p>
<p><b>How to get better at it:</b></p>
<ul>
<li>Find all four white edges before you turn anything. In competitions you get 15 seconds to look first.</li>
<li>Solve two edges at a time when they are already next to each other.</li>
<li>A good cross takes 8 moves or fewer. If yours takes 15, slow down and plan.</li>
<li>It feels strange at first because you can't see the bottom. That passes after a few days.</li>
</ul>
<p>More in <a href="{pg.link('guides/how-to-plan-the-cross/')}">how to plan the cross</a>.</p>

<h2>Step 2: F2L (First Two Layers)</h2>
<div class="cases one">{case_card(f2l_svg(F2L[1]['d'], 'F2L basic insert'), 'A ready pair', 'Corner and edge joined on top. Drop it in:', F2L[1]['alg'], iso=True)}</div>
<p><b>Goal:</b> solve the bottom two layers together, one corner and one edge at a time.</p>
<p><b>Why it's faster:</b> the beginner method puts in four corners, then four edges: eight separate jobs. F2L joins each corner to its edge first, so it's four jobs instead, with far fewer moves.</p>
<p><b>How to learn it:</b> start with the 4 basic inserts, then learn to pair pieces by understanding them, not by memorising. Most cubers solve F2L this way, called intuitive F2L. <a href="{pg.link('guides/how-to-learn-f2l/')}">How to learn F2L</a> walks you through it, and <a href="{pg.link('f2l-algorithms/')}">all 41 F2L cases</a> are there when you want them.</p>
<p><b>Try it now:</b> <a href="{pg.app('f2l-unl', ess=True)}">drill the 4 basic inserts</a> with endless scrambles.</p>

<h2>Step 3: OLL (Orient the Last Layer)</h2>
<div class="cases one">{case_card(oll_svg(sune['p'], 'OLL 27 Sune'), 'Sune (OLL 27)', 'The first OLL most people learn:', sune['alg'])}</div>
<p><b>Goal:</b> make the whole top yellow in one go.</p>
<p><b>How to learn it:</b> there are 57 OLL cases, but you start with <a href="{pg.link('guides/2-look-oll/')}">2-look OLL</a>: 3 algs for a yellow cross, then 7 to finish the top. That's 10 algs and it handles every case. Later, swap it for <a href="{pg.link('oll-algorithms/')}">full OLL</a> a few cases at a time.</p>
<p><b>Try it now:</b> <a href="{pg.app('unl', ess=True)}">drill the 7 corner cases</a>, or let <a href="{pg.app('learn')}">Learn mode</a> teach you a few a day.</p>

<h2>Step 4: PLL (Permute the Last Layer)</h2>
<div class="cases one">{case_card(pll_svg(tperm['p'], 'T perm'), 'T perm', 'The best-known PLL:', tperm['alg'])}</div>
<p><b>Goal:</b> move the yellow pieces to their right places so every side matches.</p>
<p><b>How to learn it:</b> start with <a href="{pg.link('guides/2-look-pll/')}">2-look PLL</a>: 2 algs for the corners and 4 for the edges. Then learn <a href="{pg.link('pll-algorithms/')}">all 21 PLLs</a>. Most people learn full PLL before full OLL, because there are fewer cases and you use one in almost every solve.</p>
<p><b>Try it now:</b> <a href="{pg.app('pll-unl', ess=True)}">drill the 6 essential PLLs</a>.</p>

{go_box(pg, 'Practice every step', 'cfop.io teaches a few cases a day and brings them back just before you forget. Free, no account.', [('Practice F2L', pg.app('f2l')), ('OLL', pg.app('oll')), ('PLL', pg.app('pll'))])}

<h2>How many algorithms do you need?</h2>
<p>An algorithm (or "alg") is a short list of moves, like {a("R U R' U'")}, that does one job. Full CFOP has 57 OLL and 21 PLL algs. You don't need them all to start.</p>
<ul>
<li><b>To start:</b> 2-look OLL (10) and 2-look PLL (6). That's 16 algs, and some are very short.</li>
<li><b>Next:</b> full PLL, 21 algs.</li>
<li><b>Then:</b> full OLL, 57 algs.</li>
<li><b>F2L:</b> 41 cases, but you can solve most of them by understanding instead of memorising.</li>
</ul>

<h2>Your path, with rough times</h2>
<p>Everyone moves at their own pace. These are typical times people reach at each stage with regular practice.</p>
<ol>
<li><b>Beginner method:</b> your first solves take a few minutes. With practice, 1 to 2 minutes.</li>
<li><b>Cross on the bottom, intuitive F2L, 2-look OLL and PLL:</b> under a minute, then down towards 30 seconds.</li>
<li><b>Full PLL and better F2L:</b> often 20 to 30 seconds.</li>
<li><b>Full OLL and good look-ahead:</b> under 20 seconds, and faster with time.</li>
</ol>
<p>Speed mostly comes from F2L. Looking for your next pair while you solve the current one (look-ahead) saves more time than learning new algs. The best solvers in the world average under 5 seconds. For a plan at every level, see <a href="{pg.link('guides/how-to-get-faster/')}">how to get faster</a>, and track your times with the free <a href="{pg.link('timer/')}">cube timer</a>.</p>

<h2>CFOP vs Roux and ZZ</h2>
<p>CFOP isn't the only speed method. The other two big ones are:</p>
<ul>
<li><b>Roux</b> builds two 1x2x3 blocks on the left and right, then finishes with the middle layer and top. It uses fewer moves and fewer algorithms, but more turns of the middle slice (M moves).</li>
<li><b>ZZ</b> starts by fixing all the edges' orientation, so you can solve the rest with only left, right and top turns.</li>
</ul>
<p>All three can get you under 10 seconds. CFOP is the best place to start for most people, because it has by far the most tutorials, algorithms and practice tools.</p>

<h2>Who made CFOP?</h2>
<p>CFOP is often called the <b>Fridrich method</b>, after Jessica Fridrich. She published her version online in 1997 and helped make it popular. Many cubers came up with the ideas behind its steps.</p>

<h2>Common questions</h2>
<h3>Is CFOP the fastest method?</h3><p>It's the most popular method among the fastest cubers, and many world records were set with it. Other methods like Roux and ZZ are also very fast. For most people, CFOP has the most help available, so it's the easiest to learn.</p>
<h3>Is CFOP hard to learn?</h3><p>No harder than the beginner method, just longer. Start with 16 algs and intuitive F2L. You can learn the rest a few cases a day.</p>
<h3>Can kids learn CFOP?</h3><p>Yes. Many of the fastest cubers started as kids. If you can solve the cube with the beginner method, you're ready.</p>
<h3>What should I learn after CFOP?</h3><p>Many fast solvers add COLL or ZBLL, which solve more of the last layer at once. They are big sets, so learn them only once full OLL and PLL are solid.</p>
"""


@guide('guides/cube-notation/', 'How to read Rubik\'s Cube notation (R, U, F, R\' and more) · cfop.io',
       'A simple guide to cube notation: what R, U, F, L, D, B mean, what the \' and 2 mean, plus wide moves, M slices and x, y, z rotations.',
       'How to read cube moves', 'What R, U, F and R\' mean, plus wide moves and rotations.')
def g_notation(pg):
    return f'''
<p class="lede">Algorithms are written as letters. Each letter is one turn of one side of the cube. Once you know six letters and two symbols, you can read almost any alg.</p>

<h2>Hold the cube first</h2>
<p>Hold the cube so one side faces you. That side is the <b>front</b>. The letters are named from where you are looking. In CFOP you usually hold yellow on top.</p>

<h2>The six sides</h2>
<ul>
<li>{a("R")} Right side</li>
<li>{a("L")} Left side</li>
<li>{a("U")} Up (the top)</li>
<li>{a("D")} Down (the bottom)</li>
<li>{a("F")} Front (the side facing you)</li>
<li>{a("B")} Back</li>
</ul>
<p>A letter on its own means: turn that side a quarter turn <b>clockwise</b>, as if you were looking straight at that side.</p>
<div class="note"><p>Easy check for {a("R")}: the front of the right side moves <b>up</b>, away from you over the top. For {a("U")}: the front of the top moves to the <b>left</b>.</p></div>

<h2>The two symbols</h2>
<ul>
<li><b>' (say "prime")</b> means turn the other way, anticlockwise. {a("R'")} moves the front of the right side <b>down</b>.</li>
<li><b>2</b> means turn it twice (half a turn). {a("U2")} is the same as {a("U U")}. Direction doesn't matter.</li>
</ul>
<p>So {a("R U R' U'")} means: right side up, top to the left, right side down, top to the right. Cubers call this one the "sexy move", and it is in lots of algs.</p>
{go_box(pg, 'Try it on a real case', 'Pick any case on cfop.io, read the alg, and do it slowly on your cube.', [('Start with OLL', pg.app('oll'))])}

<h2>Wide moves</h2>
<p>A lowercase letter means turn two layers together: the side and the middle layer next to it.</p>
<ul>
<li>{a("r")} is R plus the middle layer. Some sites write it as {a("Rw")}.</li>
<li>{a("f")} is F plus the middle layer behind it. You will see it in 2-look OLL.</li>
</ul>

<h2>Middle slice</h2>
<ul>
<li>{a("M")} turns the middle layer between L and R. It turns the same way as {a("L")}: the front goes <b>down</b>.</li>
<li>{a("E")} is the middle layer between U and D, and {a("S")} is between F and B. You won't need them much.</li>
</ul>

<h2>Turning the whole cube</h2>
<ul>
<li>{a("x")} turns the whole cube like {a("R")}.</li>
<li>{a("y")} turns the whole cube like {a("U")}.</li>
<li>{a("z")} turns the whole cube like {a("F")}.</li>
</ul>
<p>Rotations don't change the puzzle. They just change which side is facing you.</p>
'''


@guide('guides/2-look-oll/', '2-look OLL: all 10 algorithms with pictures · cfop.io',
       'Learn 2-look OLL: 3 algorithms to make the yellow cross, then 7 to finish the yellow top. Pictures, easy explanations and a free trainer.',
       '2-look OLL', 'Make the top yellow with 10 algs. Start here before full OLL.')
def g_oll(pg):
    ess = [27, 26, 21, 22, 23, 24, 25]
    nick = {27: 'Sune', 26: 'Antisune', 21: 'H', 22: 'Pi', 23: 'U', 24: 'T', 25: 'L'}
    cards = ''.join(case_card(oll_svg(OLL[n]['p'], f'OLL {n} {OLL[n]["name"]}'), f'{nick[n]} (OLL {n})', f'<a href="{pg.link(oll_slug(n))}">More about it →</a>', OLL[n]['alg']) for n in ess)
    return f'''
<p class="lede">OLL is the step where you make the whole top yellow. Full OLL has 57 cases. 2-look OLL does it in two smaller steps with only 10 algorithms.</p>
<ol><li><b>Step 1:</b> make a yellow cross (3 algs).</li><li><b>Step 2:</b> make the yellow corners face up (7 algs).</li></ol>
<p>Hold the cube with yellow on top. In the pictures you are looking down at the top. Yellow squares are yellow stickers. Grey ones are any other colour. Strips around the edge are stickers on the sides, facing out.</p>

<h2>Step 1: the yellow cross</h2>
<p>Only look at the four <b>edges</b> on top (the middle of each side). Ignore the corners for now, they are faded out in the pictures. You will see one of three shapes.</p>
<div class="cases">
{case_card(oll_svg(P_LINE, 'Yellow line'), 'Line', 'Hold the line left to right.', LINE)}
{case_card(oll_svg(P_ELL, 'Yellow L shape'), 'L shape', 'Hold the L at the back-left, like the picture.', ELL)}
{case_card(oll_svg(P_DOT, 'Yellow dot'), 'Dot', 'Do the Line alg once. Now you have an L or a line, so do that one.', DOT)}
</div>
<p>For the dot you can also do the long alg under it in one go. It is just the Line alg followed by the same thing with a wide {a("f")}.</p>
<p>All three algs use the same idea: {a("F")}, a short move, then {a("F'")}. If you know {a("R U R' U'")}, you already know most of them.</p>
{go_box(pg, 'Got the cross?', 'Drill the 7 corner cases next. cfop.io gives you endless scrambles of just these 7.', [('Drill the essential 7', pg.app('unl', ess=True)), ('Learn them one by one', pg.app('learn'))])}

<h2>Step 2: the yellow top (7 cases)</h2>
<p>Now you have a yellow cross. Count how many corners already have yellow facing up: <b>none</b>, <b>one</b> or <b>two</b>. That tells you which group to look in.</p>
<ul>
<li><b>One corner up:</b> Sune or Antisune. These are the first two to learn.</li>
<li><b>No corners up:</b> H or Pi. Look at where the yellow side stickers are.</li>
<li><b>Two corners up:</b> U, T or L.</li>
</ul>
<p>Turn the top (with {a("U")}) until it matches a picture, then do the alg.</p>
<div class="cases">{cards}</div>
<div class="note"><p><b>Stuck?</b> If you only learn one alg, learn Sune. You can solve any of these 7 cases by doing Sune, looking again, and repeating. It just takes longer.</p></div>

<h2>What next?</h2>
<p>Once 2-look OLL feels easy, learn <a href="{pg.link('guides/2-look-pll/')}">2-look PLL</a>. After that, most people learn <a href="{pg.link('pll-algorithms/')}">full PLL</a> before <a href="{pg.link('oll-algorithms/')}">full OLL</a>, because there are fewer cases and it saves more time per alg.</p>
{go_box(pg, 'Practice 2-look OLL now', 'Learn mode starts with these exact 7 cases, a few a day, and brings them back before you forget.', [('Start learning', pg.app('learn')), ('See all 57 OLLs', pg.app('library'))])}
'''


@guide('guides/2-look-pll/', '2-look PLL: the 6 algorithms you need, with pictures · cfop.io',
       'Learn 2-look PLL: swap the corners with T perm or Y perm, then fix the edges with Ua, Ub, H or Z perm. Pictures, simple steps and a free trainer.',
       '2-look PLL', 'Finish the cube with 6 algs: 2 for corners, 4 for edges.')
def g_pll(pg):
    pic = lambda n: pll_svg(PLLC[n]['p'], PLLC[n]['name'])
    corners = (case_card(pic('T'), 'T perm', 'Headlights on one side only. Hold them on the <b>left</b>.', PLL['T']) +
               case_card(pic('Y'), 'Y perm', 'No headlights anywhere. Do it from any side.', PLL['Y']))
    edges = (case_card(pic('Ua'), 'Ua perm', 'One side is all solved. Hold it at the <b>back</b>.', PLL['Ua']) +
             case_card(pic('Ub'), 'Ub perm', 'One side solved, at the back. The edges go round the other way.', PLL['Ub']) +
             case_card(pic('H'), 'H perm', 'No side solved. Each edge is across from where it belongs.', PLL['H']) +
             case_card(pic('Z'), 'Z perm', 'No side solved. Edges swap with their neighbours. Hold it like the picture.', PLL['Z']))
    pages = '<p>Each one has its own page with recognition tips: ' + ', '.join(f'<a href="{pg.link(pll_slug(k))}">{k} perm</a>' for k in ('T', 'Y', 'Ua', 'Ub', 'H', 'Z')) + '.</p>'
    return f'''
<p class="lede">PLL is the last step. The top is already yellow, and now you move the top pieces into the right places. Full PLL has 21 cases. 2-look PLL does it in two steps with just 6 algs.</p>
<ol><li><b>Step 1:</b> put the corners in place (2 algs).</li><li><b>Step 2:</b> put the edges in place (4 algs).</li></ol>
<p>The pictures show the top from above, with the side stickers of the top layer around the edge.</p>

<h2>Step 1: the corners</h2>
<p>Look at the sides of the top layer for <b>headlights</b>: two corners on the same side with the same colour. Turn the top to check all four sides.</p>
<ul>
<li><b>Headlights on every side:</b> the corners are done. Go to step 2.</li>
<li><b>Headlights on one side:</b> hold them on the left and do the T perm.</li>
<li><b>No headlights:</b> do the Y perm.</li>
</ul>
<div class="cases">{corners}</div>
<p>After this step you may need to turn the top with {a("U")} to line the corners up with the sides.</p>

<h2>Step 2: the edges</h2>
<p>Now every side has headlights. Look for a side that is <b>fully solved</b> (all three stickers match).</p>
<ul>
<li><b>One solved side:</b> a U perm. Hold the solved side at the back.</li>
<li><b>No solved side:</b> H perm or Z perm.</li>
</ul>
<div class="cases">{edges}</div>
{pages}
<p>At the end, turn the top with {a("U")} if it needs it, and you're done.</p>
<div class="note"><p><b>Can't tell Ua from Ub?</b> Just do Ua. If the cube isn't solved, do Ua one more time. Two Ua perms make a Ub perm.</p></div>
{go_box(pg, 'Practice 2-look PLL', 'Drill just these 6 cases with endless scrambles, or learn them a few at a time.', [('Drill the 6 essentials', pg.app('pll-unl', ess=True)), ('Learn them one by one', pg.app('pll-learn'))])}

<h2>What next?</h2>
<p>Learn the rest of <a href="{pg.link('pll-algorithms/')}">PLL</a> a few at a time. Good next ones are Aa, Ab, Jb and Ja, because they are short and show up often. The trainer's Learn mode goes in that kind of order.</p>
{go_box(pg, 'All 21 PLLs', 'See every case with its algorithm, then pick the ones you want to drill.', [('Open the PLL library', pg.app('pll-lib'))])}
'''


@guide('guides/how-to-learn-f2l/', 'How to learn F2L: the 4 basic inserts and how to pair pieces · cfop.io',
       'A simple F2L guide for beginners: what F2L is, the 4 basic inserts, how to pair a corner and edge, and how to practice all 41 cases.',
       'How to learn F2L', 'The 4 basic inserts, how pairing works, and how to practice.')
def g_f2l(pg):
    cards = ''.join(case_card(f2l_svg(F2L[n]['d'], F2L[n]['name']), F2L[n]['name'].replace('F2L', 'Insert'),
                              esc(F2L[n]['desc'].replace('Corner on top, ', 'Corner on top with ').replace('. Edge on top.', '.')), F2L[n]['alg'], iso=True)
                    for n in (1, 2, 3, 4))
    return f'''
<p class="lede">F2L means First Two Layers. After the cross, you solve the bottom two layers together, one corner and one edge at a time. It is the biggest step in CFOP, and where most of your time goes.</p>

<h2>The idea</h2>
<p>Each slot between two side centres needs one corner (with white on it) and one edge. Instead of putting them in one at a time, you:</p>
<ol><li>find the corner and its matching edge,</li><li>join them together on the top into a <b>pair</b>,</li><li>drop the pair into its slot.</li></ol>
<p>Do that four times and the first two layers are done.</p>

<h2>Start with the 4 basic inserts</h2>
<p>These are the cases where the pair is already made, or nearly. Learn them first. Most other F2L cases end with one of them. The pictures show the front-right slot.</p>
<div class="cases">{cards}</div>
<p>{a("y'")} at the start of an alg means turn the whole cube before you start, so a different slot is at the front-right. Some cubers do {a("F' U' F")} instead of {a("y' R' U' R")}. Both are fine.</p>
{go_box(pg, 'Drill the 4 basic inserts', 'cfop.io shows you the pair, you insert it. Endless scrambles, any slot.', [('Drill the basic inserts', pg.app('f2l-unl', ess=True)), ('Learn F2L', pg.app('f2l-learn'))])}

<h2>Pairing the pieces yourself</h2>
<p>Most F2L cases can be solved by thinking instead of memorising. A few tips:</p>
<ul>
<li><b>Move the edge out of the way.</b> Turn the top so the edge isn't sitting above the slot you want to use.</li>
<li><b>Use an empty slot.</b> Lift a pair out with {a("R U R'")} or {a("R U' R'")}, place it, and put it back.</li>
<li><b>Make a basic insert.</b> Your goal is always to turn the case into one of the 4 above.</li>
<li><b>Go slow.</b> Slow and smooth with no pauses is faster than fast with long stops. This is called look-ahead.</li>
</ul>

<h2>When to learn F2L algorithms</h2>
<p>There are 41 F2L cases. You don't need to memorise them all. Once you can pair pieces on your own, look up the cases that feel slow or awkward, like when both pieces are already in a slot. See <a href="{pg.link('f2l-algorithms/')}">all 41 F2L algorithms</a> with pictures.</p>
{go_box(pg, 'See all 41 cases', 'Each one has an alg, a picture, and works in any of the four slots.', [('Open the F2L library', pg.app('f2l-lib')), ('Learn F2L', pg.app('f2l-learn'))])}
'''


# ---------- getting faster (answers to exact questions people search and ask AI) ----------
@guide('guides/how-to-get-faster/', 'How to get faster at the Rubik\'s Cube: a simple plan for every level · cfop.io',
       'How to get faster at the Rubik\'s Cube: cut pauses, plan the cross, learn 2-look then full CFOP, and drill algs until they\'re automatic. A clear plan for every time.',
       'How to get faster at the Rubik\'s Cube', 'Where your time really goes, and what to learn next at every level.')
def g_faster(pg):
    return f'''
<p class="lede">Most of your time is lost in <b>pauses</b>, not slow turning. To get faster, learn CFOP one step at a time, plan your cross before you start, look for the next piece while you turn, and drill your algorithms until you don't have to think about them.</p>

<h2>Where your time goes</h2>
<p>Film one of your solves and watch it back. You'll see moments where your hands stop while your eyes search for the next piece. Those stops add up to more time than the turning itself. So the fastest way to get faster is not to turn faster. It's to stop less.</p>

<h2>What to learn next, by your time</h2>
<h3>Over 1 minute</h3>
<p>Get really smooth with the <a href="{pg.link('guides/how-to-solve-a-rubiks-cube/')}">beginner method</a>, then switch the last layer to <a href="{pg.link('guides/2-look-oll/')}">2-look OLL</a> and <a href="{pg.link('guides/2-look-pll/')}">2-look PLL</a>. That's 16 short algs, and it's the biggest single jump you'll make.</p>
<h3>1 minute to 40 seconds</h3>
<p>Replace the beginner first layers with <a href="{pg.link('guides/how-to-learn-f2l/')}">F2L</a>: pair a corner with its edge and insert them together. Start solving the cross on the bottom so you can see the pieces you need next.</p>
<h3>40 to 25 seconds</h3>
<p>Learn <a href="{pg.link('pll-algorithms/')}">full PLL</a> (21 algs). It comes up in every solve, so it pays off fast. Work on <a href="{pg.link('guides/how-to-plan-the-cross/')}">planning the whole cross</a> in inspection.</p>
<h3>25 to 15 seconds</h3>
<p>Learn <a href="{pg.link('oll-algorithms/')}">full OLL</a> a few cases at a time, and practice look-ahead in F2L: turn slowly enough that you never stop.</p>
<h3>Under 15 seconds</h3>
<p>Now small things matter: better F2L algs for awkward cases, fewer cube rotations, and solving with any colour on the bottom.</p>

<h2>Five habits that make you faster at any level</h2>
<ol>
<li><b>Slow down to speed up.</b> Do a few solves at half speed with no pauses at all. It feels slow, but your times drop.</li>
<li><b>Use inspection.</b> In competition you get 15 seconds to look before you start. Use it to plan the cross.</li>
<li><b>Drill, don't just watch.</b> Watching an alg once teaches it. Recalling it again and again is what makes it stick. See <a href="{pg.link('learn-algorithms/')}">why videos aren't enough</a>.</li>
<li><b>Practice the slow part.</b> Time each step. If F2L takes half your solve, drill F2L.</li>
<li><b>Get a speedcube.</b> A magnetic speedcube turns smoothly and doesn't lock up. It won't make you fast on its own, but an old stiff cube holds you back.</li>
</ol>
{go_box(pg, 'Drill the step that slows you down', 'Learn mode teaches a few cases a day and brings them back before you forget. Free, no account.', [('Drill F2L', pg.app('f2l')), ('Drill OLL', pg.app('oll')), ('Drill PLL', pg.app('pll'))])}

<h2>Common questions</h2>
<h3>How long does it take to get sub-1 minute?</h3><p>With a few short practice sessions a week, most people go from their first solve to under a minute in a few weeks, once they learn 2-look OLL and PLL.</p>
<h3>Do I need to learn all the algorithms to get fast?</h3><p>No. With 2-look OLL, full PLL and intuitive F2L, many people get under 20 seconds. Full OLL helps most after that.</p>
<h3>Does a better cube make you faster?</h3><p>A bit. A magnetic speedcube is smoother and more stable than a store cube, which helps you turn without locking up. Practice still matters far more.</p>
<p>Want to track your progress? Use the free <a href="{pg.link('timer/')}">cube timer</a>.</p>
'''


@guide('guides/how-to-plan-the-cross/', 'How to plan the cross on a Rubik\'s Cube (in 8 moves or less) · cfop.io',
       'How to plan and solve the white cross faster: plan it in inspection, solve it on the bottom, and do it in 8 moves or less. Simple tips and drills for beginners.',
       'How to plan the cross', 'Plan it before you start, solve it on the bottom, in 8 moves or less.')
def g_cross(pg):
    return f'''
<p class="lede">The cross is the first step of CFOP: the four white edges around the white centre, each matching the centre on its side. Every cross can be solved in <b>8 moves or less</b>, and good cubers plan the whole thing before they start turning.</p>

<h2>Solve it on the bottom</h2>
<p>Beginners often make the cross on top so they can see it. In CFOP you build it on the <b>bottom</b>, because the next step, F2L, happens on top of it. If you always put white on the bottom, you never have to flip the cube over after the cross. It feels hard for a few days, then it feels normal.</p>

<h2>How to plan it, step by step</h2>
<ol>
<li><b>Find the four white edges.</b> Before you turn anything, spot where each one is.</li>
<li><b>Plan the first two.</b> Pick two edges that are easy to bring down, and work out the moves in your head.</li>
<li><b>Track the others.</b> Notice where the last two edges end up after your first moves.</li>
<li><b>Solve it without stopping.</b> Do the whole cross in one smooth go, with your eyes already looking for the first F2L pair.</li>
</ol>
<p>Don't worry about planning all four at first. Planning two is a great start. In competition you get 15 seconds to look at the cube before you start. That's called inspection, and it's when you plan the cross.</p>

<h2>Tips for a shorter cross</h2>
<ul>
<li><b>Place edges relative to each other.</b> If two white edges are next to each other in the right order, you can put them in together.</li>
<li><b>Fix the centres at the end.</b> You can build the cross with edges in the right order and turn the bottom layer once at the end to line them up.</li>
<li><b>Count your moves.</b> If your cross often takes more than 8 moves, there was a shorter way. Try the same scramble again and look for it.</li>
</ul>

<h2>A simple drill</h2>
<p>Scramble, look for 15 seconds, then close your eyes and try to solve the cross without looking. Open your eyes and check. You'll get it wrong a lot at first, and that's the point: it trains you to plan instead of react.</p>
{go_box(pg, 'Next: the first two layers', 'After the cross comes F2L, where most of your solve time goes. Drill it with endless scrambles.', [('Learn F2L', pg.app('f2l-learn')), ('F2L guide', pg.link('guides/how-to-learn-f2l/'))])}

<h2>Common questions</h2>
<h3>How many moves should the cross take?</h3><p>Every cross can be solved in 8 moves or less, and the shortest white cross is about 6 moves on average. If yours often take 10 or more, practice planning it.</p>
<h3>Should I solve the cross on the bottom?</h3><p>Yes, for CFOP. With the cross on the bottom you can see the pieces you need for F2L, and you don't need to flip the cube after the cross.</p>
<h3>What colour should I start with?</h3><p>Most people start with white, which is fine. Some fast cubers can start with any colour, which gives them an easier cross more often. Learn that later.</p>
'''


@guide('guides/good-rubiks-cube-time/', 'What is a good Rubik\'s Cube time? Average solve times by level · cfop.io',
       'What is a good Rubik\'s Cube solve time? Under 1 minute is good for a beginner, under 30 seconds is fast, under 20 is very good. See average times by level and how to get there.',
       'What is a good Rubik\'s Cube time?', 'Average solve times by level, and what to learn to reach the next one.')
def g_goodtime(pg):
    rows = [('First solve ever', 'often 5 to 30 minutes', 'Completely normal. You\'re following steps for the first time.'),
            ('Beginner method', '1 to 2 minutes', 'You can solve it without looking anything up.'),
            ('2-look OLL and PLL', '40 seconds to 1 minute', 'You use the first CFOP steps.'),
            ('Full PLL, some F2L', '25 to 40 seconds', 'Fast for most people you\'ll meet.'),
            ('Full CFOP', 'under 20 seconds', 'Very good. Many hobby cubers aim for "sub-20".'),
            ('Top competitors', 'under 7 seconds average', 'Years of daily practice.')]
    tbl = ''.join(f'<tr><td>{esc(a_)}</td><td><b>{esc(b)}</b></td><td>{esc(c)}</td></tr>' for a_, b, c in rows)
    return f'''
<p class="lede">For a beginner, solving the cube in <b>under 1 minute</b> is a good time. Under 30 seconds is fast, and under 20 seconds is very good. The world's best can solve it in under 3 seconds, but that takes years.</p>

<h2>Solve times by level</h2>
<p>These are rough, typical times. Everyone learns at their own speed.</p>
<div style="overflow-x:auto"><table class="tbl"><thead><tr><th>Level</th><th>Typical time</th><th>What it means</th></tr></thead><tbody>{tbl}</tbody></table></div>

<h2>What "sub-20" and "ao5" mean</h2>
<p><b>Sub-20</b> means "under 20 seconds". Cubers use it for goals: sub-1 (minute), sub-30, sub-20, sub-10.</p>
<p><b>ao5</b> means "average of 5". You do 5 solves, drop the best and the worst, and average the middle 3. That's how competitions rank people, because one lucky solve doesn't count for much. <b>ao12</b> is the same with 12 solves.</p>

<h2>How to get to the next level</h2>
<p>The jump from beginner to fast is mostly about learning <a href="{pg.link('guides/what-is-cfop/')}">CFOP</a> step by step and practicing without pauses. See <a href="{pg.link('guides/how-to-get-faster/')}">how to get faster</a> for a plan for every level.</p>
{go_box(pg, 'Find out your time', 'A free cube timer with scrambles, ao5 and ao12. Your times stay on your device.', [('Open the timer', pg.link('timer/')), ('Get faster', pg.link('guides/how-to-get-faster/'))])}

<h2>Common questions</h2>
<h3>What is a good Rubik's Cube time for a beginner?</h3><p>Under 1 minute is a good goal for a beginner. Under 2 minutes with the beginner method is already solid.</p>
<h3>What is the average Rubik's Cube solve time?</h3><p>Most people who learn to solve the cube with the beginner method take 1 to 2 minutes. Cubers who learn CFOP usually get under 30 seconds.</p>
<h3>Is 30 seconds good for a Rubik's Cube?</h3><p>Yes. Solving in 30 seconds is faster than almost everyone who can solve a cube. The next goal is sub-20.</p>
'''


@guide('guides/finger-tricks/', 'Rubik\'s Cube finger tricks for beginners: turn faster without regrips · cfop.io',
       'Simple finger tricks for the Rubik\'s Cube: how to hold the cube, how to do R, U, U\', F and D with your fingers, and drills to make R U R\' U\' fast and smooth.',
       'Finger tricks for beginners', 'How to hold the cube and turn R, U, F and D with your fingers instead of your whole hand.')
def g_fingers(pg):
    return f'''
<p class="lede">Finger tricks are ways to turn the cube with <b>one flick of a finger</b> instead of grabbing a face with your whole hand. They matter because every time you let go of the cube to grab it again (a <b>regrip</b>), you lose time. Learn the five moves below and most algorithms become one smooth motion.</p>

<h2>How to hold the cube</h2>
<p>Hold the cube with both hands, <b>thumbs on the front</b> and your other fingers on the back. Your hands should touch the left and right faces lightly, not squeeze them. This is called the <b>home grip</b>. Almost every finger trick starts here, and after each algorithm your hands should end up back here.</p>
<p>Keep your wrists loose. If your hands get tired after a few solves, you are holding too hard.</p>

<h2>The five moves to learn first</h2>
<h3>R and R'</h3>
<p>Turn your <b>right wrist</b>, not your fingers. For {a("R")}, roll your wrist so the right face turns away from you. For {a("R'")}, roll it back toward you. Your thumb stays on the front the whole time.</p>
<h3>U</h3>
<p>Flick the back right corner of the top layer to the left with your <b>right index finger</b>. It is a short push, like flicking a crumb off a table. Your other fingers keep holding the cube.</p>
<h3>U'</h3>
<p>The same flick on the other side: your <b>left index finger</b> pushes the back left corner of the top layer to the right.</p>
<h3>F</h3>
<p>There are a few ways. A simple one: from the home grip, your right index finger pushes the front face clockwise from the top. Many cubers also choose algorithms that avoid F, because R and U are easier to do fast.</p>
<h3>D and D'</h3>
<p>The bottom layer is turned with your <b>ring fingers</b>. For {a("D")}, your left ring finger pulls the bottom layer to the right. For {a("D'")}, your right ring finger pulls it to the left.</p>

<h2>Put it together: R U R' U'</h2>
<p>{a("R U R' U'")} is the most common pattern in CFOP. Cubers call it the "sexy move". With finger tricks it goes like this:</p>
<ol>
<li>{a("R")}: right wrist turns away.</li>
<li>{a("U")}: right index finger flicks.</li>
<li>{a("R'")}: right wrist turns back.</li>
<li>{a("U'")}: left index finger flicks.</li>
</ol>
<p>Your hands never let go. Do it 6 times in a row and the cube is back where it started, which makes it a perfect drill.</p>

<h2>Drills</h2>
<ul>
<li><b>Six in a row.</b> Do {a("R U R' U'")} six times without stopping. Count how long it takes. Try to make it smooth, not fast. Speed comes by itself.</li>
<li><b>One algorithm, ten times.</b> Pick one algorithm you use every solve, like your favourite PLL. Do it ten times slowly with the finger tricks above, then ten times at normal speed.</li>
<li><b>No regrips.</b> During a slow solve, notice every time you let go of the cube. Each one is a spot where a finger trick would help.</li>
</ul>
{go_box(pg, 'Drill algorithms with your new finger tricks', 'Endless scrambles for the cases you pick, so you can repeat the same algorithm until it is smooth.', [('Drill PLL', pg.app('pll-unl')), ('Drill F2L', pg.app('f2l-unl'))])}

<h2>Common questions</h2>
<h3>Do finger tricks really make you faster?</h3><p>Yes. Most of the speed in an algorithm comes from not stopping between moves. Finger tricks let you go from one move to the next without letting go of the cube.</p>
<h3>Should I learn finger tricks before CFOP?</h3><p>Learn them at the same time. Use them for {a("R U R' U'")} while you learn the beginner method, then for every new algorithm you learn.</p>
<h3>My cube catches when I flick. Why?</h3><p>Usually the layer below is not lined up. Finish each turn fully before the next one. A smooth speedcube also helps. See <a href="{pg.link('guides/how-to-choose-a-speedcube/')}">how to choose a speedcube</a>.</p>
'''


@guide('guides/f2l-look-ahead/', 'F2L look-ahead: how to stop pausing between pairs · cfop.io',
       'What look-ahead is and how to practise it: find your next F2L pair while you insert the current one, turn slower to stop pausing, and use simple drills that work.',
       'How to look ahead in F2L', 'Find the next pair while you insert this one, so your hands never stop.')
def g_lookahead(pg):
    return f'''
<p class="lede"><b>Look-ahead</b> means finding your next F2L pair while your hands are still solving the current one. It is the main skill that separates a 40-second solver from a 20-second one, and you don't need to learn a single new algorithm for it.</p>

<h2>Why you pause</h2>
<p>Watch a beginner solve F2L. They insert a pair, stop, look around the cube for the next pair, then start again. Those stops are often a whole second each, four times per solve. The fix is not to turn faster. It is to <b>look while you turn</b>, so that when one pair goes in, you already know where the next one is.</p>

<h2>How to start</h2>
<ol>
<li><b>Turn slowly.</b> Slower than feels natural. Your eyes need time to search while your hands work. If your hands are faster than your eyes, you will always stop.</li>
<li><b>Look away from the pair you are solving.</b> Once you know the moves for the current pair, your hands can finish without your eyes. Move your eyes to the rest of the top layer.</li>
<li><b>Track only one piece at first.</b> You don't need the whole next pair. Spot one piece, the corner or the edge, and remember where it goes after the current insert.</li>
<li><b>Keep the cross on the bottom.</b> With the cross on the bottom you can see the whole top layer, which is where most of the F2L pieces are. See <a href="{pg.link('guides/how-to-plan-the-cross/')}">how to plan the cross</a>.</li>
</ol>

<h2>Three drills that work</h2>
<h3>The no-pause solve</h3>
<p>Do a full solve at a speed where you <b>never stop</b>, not even for a moment. It will feel very slow. Do five of these, then do five normal solves. Most people are faster on the normal ones.</p>
<h3>Pair, then predict</h3>
<p>Before you insert a pair, say out loud where the next piece is and where it will be after the insert. Then insert and check. It feels silly, but it trains your eyes to search early.</p>
<h3>Time the gaps, not the solve</h3>
<p>Film a solve on your phone and count the pauses in F2L. Try to get one fewer each day. The time goes down by itself.</p>

<h2>Things that make look-ahead easier</h2>
<ul>
<li><b>Fewer cube rotations.</b> Every time you turn the whole cube, the pieces you were tracking move. Learn to insert pairs in the back slots too.</li>
<li><b>Short, known inserts.</b> If you already know the best way to solve a case, your eyes are free. Drill the cases that slow you down.</li>
<li><b>A smooth cube.</b> If you have to watch your hands to stop the cube from catching, you can't look ahead.</li>
</ul>
{go_box(pg, 'Make the inserts automatic', 'When your hands know every F2L case, your eyes are free to look ahead. Drill the cases with endless scrambles.', [('Drill F2L', pg.app('f2l-unl')), ('F2L guide', pg.link('guides/how-to-learn-f2l/'))])}

<h2>Common questions</h2>
<h3>When should I start working on look-ahead?</h3><p>As soon as you use F2L, even a slow one. It is easier to build the habit early than to fix pausing later.</p>
<h3>Is look-ahead more important than learning algorithms?</h3><p>Around 30 to 20 seconds, usually yes. Full OLL helps, but most people lose more time pausing in F2L than they save with extra algorithms.</p>
<h3>Why am I slower when I try to look ahead?</h3><p>Because you are turning slower on purpose. That is normal for a week or two. Once the habit sticks, you can turn faster again without the pauses coming back.</p>
'''


@guide('guides/cubing-practice-routine/', 'A 20-minute Rubik\'s Cube practice routine that actually works · cfop.io',
       'A simple daily cubing routine: warm up, drill a few algorithms, do slow solves, then time yourself. How to split 20 minutes, and how to change it as you get faster.',
       'A 20-minute practice routine', 'Warm up, drill, slow solves, then timed solves. What to do each day and why.')
def g_routine(pg):
    rows = [('Warm up', '2 min', 'A few relaxed solves or six R U R\' U\' in a row. Just get your hands moving.'),
            ('Drill', '6 min', 'Practise a few algorithms you are learning, from scrambles, until each one is smooth.'),
            ('Slow solves', '5 min', 'Full solves at a speed where you never pause. This builds look-ahead.'),
            ('Timed solves', '7 min', 'Normal solves with a timer. Write down your average of 12.')]
    tbl = ''.join(f'<tr><td><b>{esc(a_)}</b></td><td>{esc(b)}</td><td>{esc(c)}</td></tr>' for a_, b, c in rows)
    return f'''
<p class="lede">Twenty focused minutes a day beats two hours once a week. The routine below works at almost any level: <b>warm up, drill a few algorithms, do slow solves, then time yourself</b>. Each part trains something different.</p>

<h2>The routine</h2>
<div style="overflow-x:auto"><table class="tbl"><thead><tr><th>Part</th><th>Time</th><th>What to do</th></tr></thead><tbody>{tbl}</tbody></table></div>

<h2>Why each part matters</h2>
<h3>Drill before you solve</h3>
<p>Your memory is freshest at the start. Use it on the hard part: new algorithms. Practise them from a scramble, not just by repeating the moves on a solved cube. Being able to <b>recognise</b> a case is half of knowing it. See <a href="{pg.link('learn-algorithms/')}">why drilling beats watching videos</a>.</p>
<h3>Slow solves are not wasted time</h3>
<p>Slow solves feel like you're not improving. But they are where look-ahead grows. If you only ever solve fast, you practise pausing. See <a href="{pg.link('guides/f2l-look-ahead/')}">how to look ahead in F2L</a>.</p>
<h3>Time yourself last</h3>
<p>Timed solves show you if the work is paying off. Use an <b>average of 12</b>, not your best single solve, because one lucky solve tells you very little. See <a href="{pg.link('guides/good-rubiks-cube-time/')}">what a good time is</a>.</p>

<h2>Change the drill part as you improve</h2>
<ul>
<li><b>Learning the cube:</b> drill the steps of the <a href="{pg.link('guides/how-to-solve-a-rubiks-cube/')}">beginner method</a> you keep forgetting.</li>
<li><b>Around 1 minute:</b> drill <a href="{pg.link('guides/2-look-oll/')}">2-look OLL</a> and <a href="{pg.link('guides/2-look-pll/')}">2-look PLL</a>.</li>
<li><b>40 to 25 seconds:</b> drill F2L cases and full PLL, two or three new cases at a time.</li>
<li><b>Under 25 seconds:</b> drill full OLL and your slowest F2L cases.</li>
</ul>
<p>Learn only <b>2 or 3 new algorithms a day</b>, and review the old ones. Learning 10 at once feels productive, but most of them are gone a week later.</p>

<h2>Tips that keep you going</h2>
<ul>
<li><b>Practise at the same time every day,</b> for example after school or after dinner. A habit is easier than willpower.</li>
<li><b>Stop before you get bored.</b> It is better to want to come back tomorrow.</li>
<li><b>Track one number.</b> Your average of 12, once a week. Small changes are easier to see over weeks than days.</li>
</ul>
{go_box(pg, 'Your daily drill, ready to go', 'Learn mode picks a few new cases a day and brings old ones back right before you forget them. Free, no account.', [('Drill OLL', pg.app('learn')), ('Drill PLL', pg.app('pll-learn')), ('Open the timer', pg.link('timer/'))])}

<h2>Common questions</h2>
<h3>How long should I practise the Rubik's Cube each day?</h3><p>15 to 30 minutes is plenty for most people. Practising a little every day helps more than one long session a week.</p>
<h3>Should I do lots of fast solves to get faster?</h3><p>Not only fast solves. Mix in drills and slow solves. Fast solves alone mostly train the habits you already have, including the pauses.</p>
<h3>How many algorithms should I learn per day?</h3><p>Two or three new ones, plus reviewing the ones you learned before. That way they stick.</p>
'''


@guide('guides/how-to-choose-a-speedcube/', 'How to choose a speedcube: what actually matters for beginners · cfop.io',
       'What to look for in your first speedcube: magnets, size, weight, and tension. Why you don\'t need the most expensive cube, and how to set up a new one.',
       'How to choose a speedcube', 'Magnets, size and tension in plain words, and why the most expensive cube isn\'t the one you need.')
def g_cube(pg):
    return f'''
<p class="lede">A <b>speedcube</b> is a Rubik's-style cube built to turn fast and smoothly. For a beginner, the most important thing is simple: get a <b>magnetic 3x3 speedcube</b> from a known cubing brand. You don't need the most expensive model. A mid-range cube is enough to go well under 20 seconds.</p>

<h2>Why a speedcube helps</h2>
<p>A regular toy-store cube is stiff, and its layers catch on each other if they are not lined up perfectly. That makes finger tricks hard and can even pop pieces out. A speedcube turns with a light touch and <b>cuts corners</b>, which means it still turns when a layer is slightly off. It won't make you fast by itself, but it stops the cube from holding you back.</p>

<h2>What to look for</h2>
<h3>Magnets</h3>
<p>Small magnets inside the pieces help each layer click into place when it lines up. This makes turning more stable and stops overshooting. Almost every good speedcube today has them, and they are worth it.</p>
<h3>Size</h3>
<p>Most 3x3 speedcubes are about 55 to 57 millimetres wide. If you have small hands, look for a slightly smaller cube. Many brands sell a "mini" or "M" version.</p>
<h3>Weight and feel</h3>
<p>Some cubes feel light and fast, others heavier and more controlled. Neither is better. It's personal. If you can, try a friend's cube before you buy.</p>
<h3>Adjustable settings</h3>
<p>Many speedcubes let you change the <b>tension</b> (how tight or loose the layers are) and sometimes the <b>magnet strength</b>. As a beginner, leave the factory settings alone until you've used the cube for a week or two.</p>

<h2>What you can skip</h2>
<ul>
<li><b>The flagship model.</b> Top-of-the-range cubes have extras like magnetic cores or maglev (magnets instead of springs). They're nice, but the difference is small compared with practice.</li>
<li><b>Extra lube right away.</b> New speedcubes come lubricated. Only add lube once the cube starts to feel dry or scratchy.</li>
<li><b>Lots of cubes.</b> One good 3x3 that you know well is better than five you switch between.</li>
</ul>

<h2>Setting up a new cube</h2>
<ol>
<li><b>Break it in.</b> Do a few dozen solves. Most cubes get smoother after a day of use.</li>
<li><b>Check the tension.</b> If the layers wobble or pieces pop, tighten it a little. If turning feels heavy, loosen it a little. Follow the maker's instructions.</li>
<li><b>Keep it clean.</b> Wash your hands before long sessions, and keep the cube away from sand and crumbs.</li>
</ol>
<p>Not sure where to buy? Our <a href="{pg.link('resources/')}">resources page</a> lists well-known cube shops.</p>
{go_box(pg, 'Got your cube? Learn to turn it fast', 'Finger tricks let you use a speedcube properly. Then drill algorithms with endless scrambles.', [('Finger tricks', pg.link('guides/finger-tricks/')), ('Drill F2L', pg.app('f2l-unl'))])}

<h2>Common questions</h2>
<h3>Is a magnetic cube better for beginners?</h3><p>Yes. Magnets make the cube more stable and easier to control, which helps you learn finger tricks without the cube catching.</p>
<h3>Does an expensive cube make you faster?</h3><p>Only a little. Going from a toy-store cube to any good speedcube is a big jump. Going from a good speedcube to the most expensive one is a small one.</p>
<h3>How often should I lube my cube?</h3><p>Only when it starts to feel dry, scratchy or noisy. For many cubers that is every few months.</p>
'''


@guide('guides/when-to-learn-full-oll-and-pll/', 'Full OLL and PLL: when to learn them, and in what order · cfop.io',
       'When should you learn full OLL and full PLL? Why most cubers learn full PLL first, how many algorithms each has, how often you skip them, and a simple learning order.',
       'When to learn full OLL and PLL', 'Why full PLL usually comes first, what each one saves, and how to learn them without burning out.')
def g_fullll(pg):
    return f'''
<p class="lede">Most cubers learn <b>full PLL first</b> (21 algorithms), usually somewhere around 30 to 40 seconds, and <b>full OLL later</b> (57 algorithms), usually once they are under 25 seconds. With 2-look OLL and PLL you need two algorithms for each step. With the full sets you need one.</p>

<h2>What "2-look" and "full" mean</h2>
<p>The last layer has two steps: <b>OLL</b> makes the top face one colour, and <b>PLL</b> moves the top pieces to their right places. With <a href="{pg.link('guides/2-look-oll/')}">2-look OLL</a> (10 algorithms) and <a href="{pg.link('guides/2-look-pll/')}">2-look PLL</a> (6 algorithms), you do each step in two parts. With full OLL and full PLL, you recognise the exact case and solve it with one algorithm. That saves a look and an algorithm each time.</p>

<h2>Why full PLL usually comes first</h2>
<ul>
<li><b>Fewer algorithms.</b> 21 instead of 57.</li>
<li><b>You already know some.</b> 2-look PLL teaches 6 of the 21.</li>
<li><b>Many are short and fun to do.</b> Cases like the T-perm and U-perms are fast once you know the finger tricks.</li>
<li><b>Recognition is learnable in a few weeks.</b> You look at two sides of the cube and spot patterns like headlights.</li>
</ul>

<h2>When to start full OLL</h2>
<p>Full OLL saves time too, but it's a big set. Most people get more from fixing <a href="{pg.link('guides/f2l-look-ahead/')}">F2L pauses</a> first. A good rule: start full OLL when your F2L is smooth and your times have stopped dropping. Learn it in small groups, by shape, two or three cases a day.</p>

<h2>A simple learning order</h2>
<ol>
<li><b>2-look OLL and 2-look PLL.</b> 16 algorithms. The biggest single jump.</li>
<li><b>The rest of PLL.</b> Start with the ones that come up most and feel easiest, like the T-perm and the J-perms.</li>
<li><b>OLL cases you already half-know.</b> The 7 cases where the yellow cross is already done are in 2-look OLL. They're also part of full OLL.</li>
<li><b>The rest of OLL, by shape.</b> Groups like the "L shapes" or "lines" are easier to learn together.</li>
</ol>

<h2>How often you skip a step</h2>
<p>Sometimes the cube is already in the right state after F2L, and you skip a step for free. A PLL skip happens about 1 time in 72 solves. An OLL skip is rarer, about 1 in 216. Fun when it happens, but not something to plan around.</p>
{go_box(pg, 'Learn them a few at a time', 'Learn mode adds a few new cases a day and reviews the old ones before you forget them.', [('Learn PLL', pg.app('pll-learn')), ('All PLL algs', pg.link('pll-algorithms/')), ('All OLL algs', pg.link('oll-algorithms/'))])}

<h2>Common questions</h2>
<h3>How long does it take to learn full PLL?</h3><p>Learning 2 or 3 cases a day, most people know all 21 in two to four weeks. Recognising them quickly takes a bit longer.</p>
<h3>Do I need full OLL to get sub-20?</h3><p>No. Many cubers get under 20 seconds with 2-look OLL, full PLL and good F2L.</p>
<h3>Should I learn COLL or ZBLL instead?</h3><p>Not yet. Those are advanced sets that come after full OLL and PLL. Get the basics automatic first.</p>
'''


# ---------- algorithm sheets (all cases, from the trainer's own data) ----------
ALGPAGES = []


def algpage(path, title, desc, h1, blurb):
    def deco(fn):
        ALGPAGES.append((path, title, desc, h1, blurb, fn))
        return fn
    return deco


def groups(cases, key, order, names=None):
    out = []
    for g in order:
        cs = sorted((c for c in cases if c[key] == g), key=lambda c: c['_o'])
        if cs:
            out.append(((names or {}).get(g, g), cs))
    assert sum(len(c) for _, c in out) == len(cases), 'a case has no group'
    return out


@algpage('oll-algorithms/', 'OLL algorithms: all 57 with pictures + free OLL trainer · cfop.io',
         'All 57 OLL algorithms for the Rubik\'s Cube, with a picture of each case, grouped by shape. Every alg is checked with a cube simulator. Free trainer included.',
         'OLL algorithms', 'All 57 cases with pictures, grouped by shape.')
def p_oll(pg):
    cs = [dict(c, _o=c['n']) for c in OLL.values()]
    order = ['Cross (OCLL)', 'Corners done', 'T', 'P', 'C', 'W', 'Square', 'Lightning', 'Fish', 'Knight move', 'Awkward', 'L', 'I', 'Dot']
    names = {'Cross (OCLL)': 'Yellow cross already made (OCLL)', 'Corners done': 'All corners already face up',
             'T': 'T shapes', 'P': 'P shapes', 'C': 'C shapes', 'W': 'W shapes', 'Square': 'Squares', 'Lightning': 'Lightning bolts',
             'Fish': 'Fish', 'Knight move': 'Knight moves', 'Awkward': 'Awkward shapes', 'L': 'L shapes', 'I': 'I shapes (lines)', 'Dot': 'Dot cases (no yellow edges)'}
    notes = {'Cross (OCLL)': 'These are the 7 cases from step 2 of <a href="{0}">2-look OLL</a>. Learn them first.',
             'Corners done': 'Only the edges are left to flip.',
             'Dot': 'No top edge is yellow yet. These are usually the longest algs, so most people learn them last.'}
    body = f'''
<p class="lede">OLL (Orient the Last Layer) is the third step of CFOP. It makes the whole top of the cube yellow in one algorithm. There are 57 OLL cases, and this page shows one algorithm for each.</p>
<p>New to OLL? Don't start here. Learn <a href="{pg.link('guides/2-look-oll/')}">2-look OLL</a> first. It needs only 10 algs and solves every case in two steps.</p>
<p>Want them on paper? Get the <a href="{pg.link('oll-algorithms/printable/')}">one-page OLL cheat sheet</a> to print or save as a PDF.</p>
<div class="note"><p><b>How to read the pictures.</b> You are looking down at the top, with yellow on top. Yellow squares are yellow stickers. The strips around the edge are yellow stickers on the sides of the top layer. Turn the top until your cube matches the picture, then do the alg. Not sure what the letters mean? See <a href="{pg.link('guides/cube-notation/')}">how to read cube moves</a>.</p></div>
<p>The groups are named after the shape the yellow stickers make on top. Jump to: ''' + ', '.join(f'<a href="#{n.split()[0].lower()}">{esc(names[n])}</a>' for n in order) + '.</p>'
    for g, cases in groups(cs, 'fam', order):
        body += f'<h2 id="{g.split()[0].lower()}">{esc(names[g])}</h2>'
        if g in notes:
            body += '<p>' + notes[g].format(pg.link('guides/2-look-oll/')) + '</p>'
        body += '<div class="cases">' + ''.join(case_card(oll_svg(c['p'], f'OLL {c["n"]} {c["name"]}'), f'OLL {c["n"]} · {c["name"]}', f'<a href="{pg.link(oll_slug(c["n"]))}">How to recognise it →</a>', c['alg'], id=f'oll-{c["n"]}') for c in cases) + '</div>'
        if g == 'Cross (OCLL)':
            body += go_box(pg, 'Drill OLL, not just read it', 'Learn mode teaches a few cases a day and brings them back before you forget. Unlimited gives endless scrambles for the cases you pick.', [('Start learning OLL', pg.app('learn')), ('Endless scrambles', pg.app('unl'))])
    body += '''<h2>Common questions</h2>
<h3>How many OLL algorithms are there?</h3><p>There are 57 OLL cases, so 57 algorithms. One more situation, where the top is already all yellow, is called an OLL skip and needs no alg.</p>
<h3>Do I need to learn all 57?</h3><p>No. 2-look OLL solves every case with just 10 algs, in two steps. Many people stay with 2-look OLL until they are under about 20 seconds, then learn full OLL a few cases at a time.</p>
<h3>Which OLL should I learn first?</h3><p>Start with the 7 cases where the yellow cross is already made, because you also use them in 2-look OLL. Then learn short ones like OLL 45 (T) and OLL 44 (P), which are only 6 moves.</p>
'''
    body += go_box(pg, 'Practice all 57', 'Pick any cases from the library and drill them with real scrambles. Free, no account.', [('Open the OLL trainer', pg.app('oll')), ('Library', pg.app('library'))])
    return body


@algpage('pll-algorithms/', 'PLL algorithms: all 21 with pictures + free PLL trainer · cfop.io',
         'All 21 PLL algorithms for the Rubik\'s Cube, from the A perm to the Z perm, with pictures and simple ways to recognise each one. Checked with a cube simulator.',
         'PLL algorithms', 'All 21 cases with pictures, grouped by how they look.')
def p_pll(pg):
    cs = [dict(c, _o=i) for i, c in enumerate(PLLC.values())]
    order = ['Edges only', 'Corners only', 'Adjacent swap', 'Diagonal swap', 'G perms']
    names = {'Edges only': 'Edges only', 'Corners only': 'Corners only', 'Adjacent swap': 'Two corners next to each other swap',
             'Diagonal swap': 'Two corners across from each other swap', 'G perms': 'G perms'}
    notes = {'Edges only': 'The corners are already in place: you can see headlights (two matching corner stickers) on every side. Only edges move.',
             'Corners only': 'The edges are already in place. Only corners move.',
             'Adjacent swap': 'Headlights on exactly one side. Two corners swap, plus some edges.',
             'Diagonal swap': 'No headlights anywhere. Two opposite corners swap, plus some edges.',
             'G perms': 'Corners and edges both cycle around. These are the hardest to tell apart, so most people learn them last.'}
    body = f'''
<p class="lede">PLL (Permute the Last Layer) is the last step of CFOP. The top is already yellow, and PLL moves the top pieces into their right places to solve the cube. There are 21 PLL cases, each named after a letter, like the T perm or the Ua perm.</p>
<p>New to PLL? Start with <a href="{pg.link('guides/2-look-pll/')}">2-look PLL</a>. It solves every case with just 6 algs. Most cubers learn full PLL before full OLL, because there are fewer cases and they come up in every solve.</p>
<p>Want them on paper? Get the <a href="{pg.link('pll-algorithms/printable/')}">one-page PLL cheat sheet</a> to print or save as a PDF.</p>
<div class="note"><p><b>How to read the pictures.</b> You are looking down at the top. The coloured strips around the edge are the side stickers of the top layer. Turn the top until your cube matches, then do the alg. At the end, you may need one more turn of the top.</p></div>'''
    for g, cases in groups(cs, 'fam', order):
        body += f'<h2>{esc(names[g])}</h2><p>{notes[g]}</p>'
        body += '<div class="cases">' + ''.join(case_card(pll_svg(c['p'], c['name']), c['name'], f'<a href="{pg.link(pll_slug(c["n"]))}">How to recognise it →</a>', c['alg'], id=c['n'].lower() + '-perm') for c in cases) + '</div>'
        if g == 'Edges only':
            body += go_box(pg, 'Drill PLL, not just read it', 'Learn mode teaches a few PLLs a day. Unlimited gives endless scrambles for the ones you pick.', [('Start learning PLL', pg.app('pll-learn')), ('Endless scrambles', pg.app('pll-unl'))])
    body += '''<h2>Common questions</h2>
<h3>How many PLL algorithms are there?</h3><p>There are 21 PLL cases, each with its own alg. Sometimes the cube is already solved after OLL, apart from turning the top. That is called a PLL skip.</p>
<h3>Which PLL should I learn first?</h3><p>Learn the 6 from 2-look PLL first: T, Y, Ua, Ub, H and Z. Then add short, common ones like Aa, Ab, Ja and Jb. Leave the G perms for last.</p>
<h3>How long does it take to learn full PLL?</h3><p>Learning 2 or 3 new cases a day and reviewing the old ones, most people know all 21 in a few weeks.</p>
'''
    body += go_box(pg, 'Practice all 21', 'Drill any PLLs with real scrambles, or time your solves. Free, no account.', [('Open the PLL trainer', pg.app('pll')), ('Library', pg.app('pll-lib'))])
    return body


@algpage('f2l-algorithms/', 'F2L algorithms: all 41 with pictures + free F2L trainer · cfop.io',
         'All 41 F2L algorithms for the Rubik\'s Cube, with a 3D picture of each case and alternatives without cube rotations. Plus how to learn F2L by understanding it.',
         'F2L algorithms', 'All 41 cases with pictures, grouped by where the pieces are.')
def p_f2l(pg):
    cs = [dict(c, _o=c['n']) for c in F2L.values()]
    order = ['Basic inserts', 'Both on top, white to the side', 'Both on top, white facing up', 'Corner in place, edge in U face',
             'Edge in place, corner in U face', 'Edge and corner in place']
    names = {'Basic inserts': 'Basic inserts', 'Both on top, white to the side': 'Both pieces on top, white sticker to the side',
             'Both on top, white facing up': 'Both pieces on top, white sticker facing up', 'Corner in place, edge in U face': 'Corner in the slot, edge on top',
             'Edge in place, corner in U face': 'Edge in the slot, corner on top', 'Edge and corner in place': 'Both pieces in the slot'}
    notes = {'Basic inserts': 'The pair is ready, or nearly. Almost every other case ends with one of these, so learn them first.',
             'Edge and corner in place': 'Both pieces are stuck in the slot, the wrong way round. These are the ones most worth memorising.'}
    body = f'''
<p class="lede">F2L (First Two Layers) is the second step of CFOP, right after the cross. You pair a corner with its edge and put the pair into its slot, four times. There are 41 F2L cases, and this page shows an algorithm for each one.</p>
<p>You don't need to memorise all 41. Most cubers solve F2L by understanding how the pieces move, then look up only the cases that feel slow. <a href="{pg.link('guides/how-to-learn-f2l/')}">How to learn F2L</a> explains how.</p>
<div class="note"><p><b>How to read the pictures.</b> Every case is shown in the front-right slot, with the cross on the bottom. Look at the top and the front-right corner of your cube. If an alg starts with {a("y")} or {a("y'")}, turn the whole cube first. The "Or" line is another way to do it, often without turning the cube.</p></div>'''
    for g, cases in groups(cs, 'g', order):
        body += f'<h2>{esc(names[g])}</h2>' + (f'<p>{notes[g]}</p>' if g in notes else '')
        body += '<div class="cases">' + ''.join(case_card(f2l_svg(c['d'], c['name']), c['name'], esc(c['desc']), c['alg'], iso=True, id=f'f2l-{c["n"]}',
                                                          alt=(c['fo'] if c['fo'] != c['alg'] else (c['alts'][0] if c['alts'] else None))) for c in cases) + '</div>'
        if g == 'Basic inserts':
            body += go_box(pg, 'Drill F2L, not just read it', 'cfop.io shows you a case in any slot and you solve it. Endless scrambles, a few new cases a day.', [('Start learning F2L', pg.app('f2l-learn')), ('Endless scrambles', pg.app('f2l-unl'))])
    body += '''<h2>Common questions</h2>
<h3>How many F2L cases are there?</h3><p>There are 41 F2L cases for one slot. The same cases come up in all four slots, just from a different side.</p>
<h3>Should I memorise F2L algorithms?</h3><p>Not at first. Most cubers learn F2L by understanding how to pair a corner and edge, which is called intuitive F2L. Learn algs only for cases that feel slow, like when both pieces are stuck in the slot.</p>
<h3>Why are my F2L times slow?</h3><p>Usually it's the pauses, not the turning. Practice turning slower and looking for your next pair while you solve the current one. This is called look-ahead.</p>
'''
    body += go_box(pg, 'Practice all 41', 'Every case works in all four slots. Free, no account.', [('Open the F2L trainer', pg.app('f2l')), ('Library', pg.app('f2l-lib'))])
    return body


# ---------- resources (linked only from the FAQ, at Wesley's ask) ----------
RES = [
    ('Timers', 'A timer is how you see yourself getting faster. These are all free.', [
        ('csTimer', 'https://cstimer.net/', 'The timer most cubers use on a computer. Press Space to start and stop. It gives you official-style scrambles, keeps every time, and shows your averages (ao5, ao12).'),
        ('CubeDesk', 'https://cubedesk.io/', 'A modern web timer with stats, sessions and the option to race friends online.'),
        ('Twisty Timer', 'https://play.google.com/store/apps/details?id=com.aricneto.twistytimer', 'A simple, clean timer app for Android phones.'),
    ]),
    ('Where to buy a speedcube', 'A cheap magnetic speedcube turns far better than an old store cube, and it makes algs much easier. You don\'t need an expensive one to start. These shops sell only cubes and know them well.', [
        ('TheCubicle', 'https://www.thecubicle.com/', 'A big US cube shop with a huge range, from budget cubes to flagships, plus timers and mats.'),
        ('SpeedCubeShop', 'https://speedcubeshop.com/', 'Another big US cube shop with a wide range and lots of helpful guides on choosing a cube.'),
        ('Cubelelo', 'https://www.cubelelo.com/', 'A cube shop based in India.'),
        ('Kewbz', 'https://kewbz.co.uk/', 'A cube shop based in the UK.'),
    ]),
    ('Learn more', 'Great places to keep learning once you know the basics.', [
        ('J Perm', 'https://www.youtube.com/@JPerm', 'Friendly, clear YouTube tutorials on everything from the beginner method to full CFOP and beyond.'),
        ('CubeSkills', 'https://www.cubeskills.com/', 'Lessons and algorithm sheets from world-record holder Feliks Zemdegs.'),
        ('SpeedCubeDB', 'https://speedcubedb.com/', 'A big database of algorithms for every case and set, with many alternatives to choose from.'),
        ('Speedsolving wiki', 'https://www.speedsolving.com/wiki/', 'An encyclopedia of methods, alg sets and cubing words.'),
    ]),
    ('Competitions', 'Cubing competitions are friendly, and anyone can enter, kids included.', [
        ('World Cube Association', 'https://www.worldcubeassociation.org/', 'The official body for cubing competitions. Find a competition near you, and look up records and results.'),
    ]),
]


def p_resources(pg):
    o = f'<p class="lede">The best free timers, trusted cube shops and places to learn more, picked by cfop.io. We don\'t get paid for any of these links.</p>'
    o += '<p>Jump to: ' + ', '.join(f'<a href="#{t.split()[0].lower()}">{esc(t)}</a>' for t, _, _ in RES) + '.</p>'
    for t, intro, items in RES:
        o += f'<h2 id="{t.split()[0].lower()}">{esc(t)}</h2><p>{esc(intro)}</p><ul class="list">'
        o += ''.join(f'<li><a href="{esc(u)}" rel="noopener"><b>{esc(n)}</b><span>{esc(d)}</span></a></li>' for n, u, d in items)
        o += '</ul>'
    o += f'''<h2>Common questions</h2>
<h3>What is the best timer for speedcubing?</h3><p>On a computer, csTimer is the most popular. It's free, runs in your browser and works offline. For competitions, cubers use a stackmat timer with touch pads.</p>
<h3>What speedcube should a beginner buy?</h3><p>Any budget magnetic 3x3 from a cube shop. They usually cost about the same as a toy-store cube but turn much more smoothly. Save expensive flagship cubes for later.</p>
<h3>Where can I practice algorithms?</h3><p>Right here. cfop.io drills <a href="{pg.link('oll-algorithms/')}">OLL</a>, <a href="{pg.link('pll-algorithms/')}">PLL</a> and <a href="{pg.link('f2l-algorithms/')}">F2L</a> with spaced repetition and endless scrambles, for free.</p>
'''
    return o


# ---------- one page per PLL case (recognition facts are computed from the picture) ----------
PLL_ODDS = {'H': 72, 'E': 36, 'Na': 36, 'Nb': 36, 'Z': 36}  # everything else: 1 in 18
PLL_ORDER = [c['n'] for c in PLLC.values()]


PRINT_CSS = '''<style>
.ps{display:grid;grid-template-columns:repeat(auto-fill,minmax(var(--w,128px),1fr));gap:8px;margin:14px 0}
.ps>div{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:8px;display:flex;gap:8px;align-items:center;break-inside:avoid}
.ps .pp{background:var(--pl);border-radius:8px;padding:5px;width:52px;flex:none}.ps .pp svg{display:block;width:100%;height:auto}
.ps b{display:block;font-size:12px;line-height:1.2}.ps span{display:block;font-size:12px;line-height:1.3;word-spacing:.15em;font-weight:500}
.ps h2{grid-column:1/-1;font-size:13px;margin:6px 0 0;text-transform:uppercase;letter-spacing:.06em;color:var(--mute)}
.pbar{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0}.pfoot{font-size:12px;color:var(--mute)}
@media print{@page{margin:9mm}
:root{color-scheme:light}body{background:#fff!important;color:#000}
.bar,.foot,.crumbs,.np,.next,.go{display:none!important}main,article{padding:0!important;margin:0!important;max-width:none!important}
h1{font-size:18px;margin:0 0 4px}.ps{gap:4px;margin:4px 0;grid-template-columns:repeat(var(--pc),1fr)}
.ps>div{background:#fff;border:1px solid #ccc;border-radius:6px;padding:3px 5px;gap:5px;box-shadow:none}
.ps .pp{background:#fff;border:1px solid #bbb;width:var(--pw,40px);padding:2px}.ps b{font-size:var(--pf,9px)}.ps span{font-size:var(--pf,9px)}.ps h2{font-size:9px;margin:2px 0 0;color:#555}
.ps rect[fill="#464953"]{fill:#e4e4e4}.ps rect[fill="#2c2f36"]{fill:#f2f2f2}.pfoot{font-size:9px;color:#555;margin:2px 0 0}}
</style>'''


def print_sheet(pg, intro, cells, cols, pw, pf, back, back_t):
    js = "<script>document.getElementById('pr').addEventListener('click',function(){print()})</script>"
    return (PRINT_CSS + f'<div class="np"><p class="lede">{intro}</p>'
            f'<div class="pbar"><button class="btn" id="pr" type="button">Print or save as PDF</button>'
            f'<a class="btn alt" href="{pg.link(back)}">{esc(back_t)}</a></div>'
            '<p>On a phone or computer, press the button and pick <b>Save as PDF</b> to keep a copy. The sheet fits on one page. '
            'Free to print and share, as long as the cfop.io line at the bottom stays on it.</p></div>'
            f'<div class="ps" style="--pc:{cols};--pw:{pw}px;--pf:{pf}px">{cells}</div>'
            f'<p class="pfoot">Free from cfop.io · learn and drill every case at {SITE.replace("https://", "")} · every alg checked with a cube simulator</p>{js}')


def pcell(pic, name, alg):
    return f'<div><div class="pp">{pic}</div><div><b>{esc(name)}</b><span>{esc(alg)}</span></div></div>'


@algpage('oll-algorithms/printable/', 'Printable OLL cheat sheet: all 57 algorithms on one page (free PDF) · cfop.io',
         'A free one-page OLL cheat sheet with all 57 OLL algorithms and a picture of each case. Print it or save it as a PDF. Every alg is checked with a cube simulator.',
         'OLL cheat sheet', 'All 57 OLL algs with pictures on one printable page.')
def p_oll_print(pg):
    cs = [dict(c, _o=c['n']) for c in OLL.values()]
    order = ['Cross (OCLL)', 'Corners done', 'T', 'P', 'C', 'W', 'Square', 'Lightning', 'Fish', 'Knight move', 'Awkward', 'L', 'I', 'Dot']
    cells = ''.join(pcell(oll_svg(c['p'], f'OLL {c["n"]} {c["name"]}'), f'{c["n"]} {c["name"]}', c['alg'])
                    for g, cases in groups(cs, 'fam', order) for c in cases)
    return print_sheet(pg, 'All 57 OLL algorithms on one page, grouped by shape, with a picture of each case. Yellow is on top. Turn the top until your cube matches the picture, then do the alg.',
                       cells, 4, 46, 10, 'oll-algorithms/', 'Full OLL page with tips')


@algpage('pll-algorithms/printable/', 'Printable PLL cheat sheet: all 21 algorithms on one page (free PDF) · cfop.io',
         'A free one-page PLL cheat sheet with all 21 PLL algorithms, from the A perm to the Z perm, with a picture of each case. Print it or save it as a PDF.',
         'PLL cheat sheet', 'All 21 PLL algs with pictures on one printable page.')
def p_pll_print(pg):
    cs = [dict(c, _o=i) for i, c in enumerate(PLLC.values())]
    order = ['Edges only', 'Corners only', 'Adjacent swap', 'Diagonal swap', 'G perms']
    cells = ''.join(pcell(pll_svg(c['p'], c['name']), c['name'], c['alg'])
                    for g, cases in groups(cs, 'fam', order) for c in cases)
    return print_sheet(pg, 'All 21 PLL algorithms on one page, with a picture of each case. The top is already yellow. Turn the top until your cube matches the picture, do the alg, then turn the top once more if needed.',
                       cells, 3, 72, 13, 'pll-algorithms/', 'Full PLL page with tips')


def pll_slug(n, lang='en'):
    return ('es/' if lang == 'es' else '') + 'pll/' + n.lower() + '-perm/'


def pll_sides(p):
    return {'back': p[1:4], 'left': p[5] + p[10] + p[15], 'right': p[9] + p[14] + p[19], 'front': p[21:24]}


def pll_facts(c):
    s = pll_sides(c['p'])
    hl = [k for k, v in s.items() if v[0] == v[2]]
    bars = [k for k, v in s.items() if v[0] == v[1] == v[2]]
    blocks = [k for k, v in s.items() if (v[0] == v[1]) != (v[1] == v[2])]
    return hl, bars, blocks


PLL_T = {
    'en': dict(
        title='{n} perm: algorithm, how to recognise it and practice it · cfop.io',
        desc='The {n} perm PLL algorithm for the Rubik\'s Cube, with a picture, an easy way to recognise it, how often it comes up, and a free trainer to drill it.',
        h1='{n} perm', blurb='Algorithm, recognition and practice.',
        side={'back': 'back', 'left': 'left', 'right': 'right', 'front': 'front'},
        fam={'Edges only': 'Only edges move. The corners are already in place.', 'Corners only': 'Only corners move. The edges are already in place.',
             'Adjacent swap': 'Two corners next to each other swap places, and some edges move too.',
             'Diagonal swap': 'Two corners across from each other swap places, and some edges move too.',
             'G perms': 'Three corners and three edges cycle around. It\'s one of the four G perms, the hardest PLLs to tell apart.'},
        lede='The {n} perm is one of the 21 PLL cases, the last step of CFOP. {fam}',
        alg='The algorithm', hold='Hold the cube so the top looks like the picture, then do:',
        rec='How to recognise it', look='Look at the side stickers of the top layer, all the way round.',
        hl0='There are <b>no headlights</b> on any side. (Headlights are two matching corner stickers on the same side.)',
        hl1='There are <b>headlights on one side only</b>, on the {s} in the picture.',
        hl4='There are <b>headlights on every side</b>.',
        bar='One side is <b>fully solved</b> (all three stickers match), on the {s} in the picture.',
        block='Two stickers next to each other match, a <b>block</b>, on the {s}.',
        odds='How often it comes up', odds_t='About <b>1 in {k}</b> solves.',
        two='Is it in 2-look PLL?', two_y='Yes. It\'s one of the 6 cases in <a href="{u}">2-look PLL</a>, so learn it early.',
        two_n='No, it\'s a full-PLL case. Before you learn it, make sure you know the 6 cases in <a href="{u}">2-look PLL</a>.',
        all='See all 21 PLLs', prev='Previous', next='Next',
        go=('Practice the {n} perm', 'Drill it with real scrambles until your hands know it. Free, no account.', 'Practice PLL', 'All 21 PLLs'),
        sides_word=lambda xs, side: ' and '.join(side[x] for x in xs),
        crumb=('PLL algorithms', 'pll-algorithms/'), twolook='guides/2-look-pll/', faq_h='Common questions',
        q1='What does the {n} perm do?', q2='How do I recognise the {n} perm?'),
    'es': dict(
        title='{n} perm: algoritmo, cómo reconocerla y practicarla · cfop.io',
        desc='El algoritmo de la {n} perm (PLL) del cubo de Rubik, con imagen, una forma fácil de reconocerla, cada cuánto sale y un entrenador gratis para practicarla.',
        h1='{n} perm', blurb='Algoritmo, cómo reconocerla y práctica.',
        side={'back': 'lado de atrás', 'left': 'lado izquierdo', 'right': 'lado derecho', 'front': 'lado de delante'},
        fam={'Edges only': 'Solo se mueven aristas. Las esquinas ya están en su sitio.', 'Corners only': 'Solo se mueven esquinas. Las aristas ya están en su sitio.',
             'Adjacent swap': 'Se cambian dos esquinas vecinas, y también se mueven algunas aristas.',
             'Diagonal swap': 'Se cambian dos esquinas opuestas, y también se mueven algunas aristas.',
             'G perms': 'Tres esquinas y tres aristas giran en ciclo. Es una de las cuatro G perms, las PLL más difíciles de distinguir.'},
        lede='La {n} perm es uno de los 21 casos de PLL, el último paso de CFOP. {fam}',
        alg='El algoritmo', hold='Sujeta el cubo para que la cara de arriba se vea como en la imagen y haz:',
        rec='Cómo reconocerla', look='Mira las pegatinas de los lados de la capa de arriba, dando toda la vuelta.',
        hl0='<b>No hay faros</b> en ningún lado. (Los faros son dos pegatinas de esquina iguales en el mismo lado.)',
        hl1='Hay <b>faros en un solo lado</b>: el {s} en la imagen.',
        hl4='Hay <b>faros en todos los lados</b>.',
        bar='Un lado está <b>completo</b> (las tres pegatinas iguales): el {s} en la imagen.',
        block='Dos pegatinas vecinas coinciden, un <b>bloque</b>, en el {s}.',
        odds='Cada cuánto sale', odds_t='Más o menos <b>1 de cada {k}</b> resoluciones.',
        two='¿Está en la PLL en 2 pasos?', two_y='Sí. Es uno de los 6 casos de la <a href="{u}">PLL en 2 pasos</a>, así que apréndela pronto.',
        two_n='No, es un caso de la PLL completa. Antes de aprenderla, asegúrate de saber los 6 casos de la <a href="{u}">PLL en 2 pasos</a>.',
        all='Ver las 21 PLL', prev='Anterior', next='Siguiente',
        go=('Practica la {n} perm', 'Practícala con mezclas reales hasta que tus manos se la sepan. Gratis y sin cuenta.', 'Practicar PLL', 'Las 21 PLL'),
        sides_word=lambda xs, side: ' y '.join(side[x] for x in xs),
        crumb=('Algoritmos PLL', 'es/algoritmos-pll/'), twolook='es/guias/pll-2-look/', faq_h='Preguntas comunes',
        q1='¿Qué hace la {n} perm?', q2='¿Cómo reconozco la {n} perm?'),
}
TWO_LOOK_PLL = {'T', 'Y', 'Ua', 'Ub', 'H', 'Z'}


def pll_case_body(pg, c, lang):
    T = PLL_T[lang]
    n = c['n']
    hl, bars, blocks = pll_facts(c)
    side = T['side']
    rec = [T['look'], T['hl0'] if not hl else T['hl4'] if len(hl) == 4 else T['hl1'].format(s=side[hl[0]])]
    if bars:
        rec.append(T['bar'].format(s=side[bars[0]]))
    elif blocks and len(hl) != 4:
        rec.append(T['block'].format(s=T['sides_word'](blocks, side)))
    two = T['two_y' if n in TWO_LOOK_PLL else 'two_n'].format(u=pg.link(T['twolook']))
    i = PLL_ORDER.index(n)
    pv, nx = PLL_ORDER[i - 1], PLL_ORDER[(i + 1) % len(PLL_ORDER)]
    o = f'''<p class="lede">{T['lede'].format(n=n, fam=T['fam'][c['fam']])}</p>
<div class="cases one">{case_card(pll_svg(c['p'], c['name']), c['name'], '', '')}</div>
<h2>{T['alg']}</h2><p>{T['hold']}</p><p class="bigalg">{a(c['alg'])}</p>
<h2>{T['rec']}</h2><ul>{''.join(f'<li>{x}</li>' for x in rec)}</ul>
<h2>{T['odds']}</h2><p>{T['odds_t'].format(k=PLL_ODDS.get(n, 18))}</p>
<h2>{T['two']}</h2><p>{two}</p>
{go_box(pg, T['go'][0].format(n=n), T['go'][1], [(T['go'][2], pg.app('pll-unl')), (T['go'][3], pg.link(T['crumb'][1]))])}
<p class="next">{T['prev']}: <a href="{pg.link(pll_slug(pv, lang))}">{pv} perm</a> · {T['next']}: <a href="{pg.link(pll_slug(nx, lang))}">{nx} perm</a> · <a href="{pg.link(T['crumb'][1])}">{T['all']}</a></p>
<h2>{T['faq_h']}</h2>
<h3>{T['q1'].format(n=n)}</h3><p>{T['fam'][c['fam']]}</p>
<h3>{T['q2'].format(n=n)}</h3><p>{' '.join(strip_tags(x) for x in rec[1:])}</p>
'''
    return o


# ---------- one page per OLL case (shape facts are computed from the picture) ----------
OLL_ORDER = sorted(OLL)
OLL_2LOOK = {21, 22, 23, 24, 25, 26, 27}       # step 2 of 2-look OLL
OLL_SAME = {45: 'line', 44: 'L'}                # same alg as a 2-look step-1 alg


def oll_slug(n, lang='en'):
    return ('es/' if lang == 'es' else '') + f'oll/{n}/'


def _rot(p):
    g = [p[i * 5:i * 5 + 5] for i in range(5)]
    return ''.join(g[4 - c][r] for r in range(5) for c in range(5))


def oll_odds(p):
    s, q = {p}, p
    for _ in range(3):
        q = _rot(q)
        s.add(q)
    return 216 // len(s)        # 216 ways the top can be oriented; a case covers 1, 2 or 4 of them


def oll_facts(p):
    e = [p[i] == '1' for i in (7, 11, 13, 17)]          # back, left, right, front edge
    k = sum(e)
    edges = 'dot' if k == 0 else 'cross' if k == 4 else ('line' if e[0] == e[3] else 'L') if k == 2 else 'odd'
    corners = sum(p[i] == '1' for i in (6, 8, 16, 18))
    return edges, corners


def _es_dict():
    """English->Spanish lines from the app dictionary (numbers written as #)."""
    d = {}
    for line in open(os.path.join(S, 'i18n', 'es.txt'), encoding='utf-8'):
        if '\t' in line and not line.startswith('//'):
            en, es_ = line.rstrip('\n').split('\t', 1)
            d[en] = es_
    return d


def tr_es(s, d):
    import re
    nums = re.findall(r'\d+', s)
    k = re.sub(r'\d+', '#', s)
    if k not in d:
        return None
    it = iter(nums)
    return re.sub('#', lambda m: next(it), d[k])


OLL_T = {
    'en': dict(
        title='OLL {n} ({name}): algorithm and how to recognise it · cfop.io',
        desc='The OLL {n} algorithm ({name}) for the Rubik\'s Cube: {alg}. With a picture, how to recognise it, a memory tip and a free trainer to drill it.',
        h1='OLL {n}: {name}',
        lede='OLL {n}, often called <b>{name}</b>, is one of the 57 OLL cases. OLL is the third step of CFOP: one algorithm that makes the whole top yellow.',
        alg='The algorithm', hold='Turn the top until your cube looks like the picture (yellow on top), then do:',
        tip='Memory tip', setup='Want to try it on a solved cube? Do this first to set it up:',
        rec='How to recognise it',
        edges={'dot': 'No top edge is yellow, just the centre: a <b>dot</b>.', 'line': 'Two edges and the centre make a yellow <b>line</b>.',
               'L': 'Two edges and the centre make a small yellow <b>L</b>.', 'cross': 'The <b>yellow cross</b> is already made.'},
        corners=['None of the 4 corners show yellow on top.', '<b>1</b> of the 4 corners shows yellow on top.', '<b>2</b> of the 4 corners show yellow on top.',
                 '<b>3</b> of the 4 corners show yellow on top.', 'All <b>4</b> corners show yellow on top.'],
        group='It\'s in the <a href="{u}">{g} group</a>, named after the shape the yellow makes.',
        fam={'Cross (OCLL)': 'cross', 'Corners done': 'corners-done', 'T': 'T shape', 'P': 'P shape', 'C': 'C shape', 'W': 'W shape', 'Square': 'square',
             'Lightning': 'lightning bolt', 'Fish': 'fish', 'Knight move': 'knight move', 'Awkward': 'awkward', 'L': 'L shape', 'I': 'I shape', 'Dot': 'dot'},
        odds='How often it comes up', odds_t='About <b>1 in {k}</b> solves.',
        two='Is it in 2-look OLL?',
        two_y='Yes. It\'s one of the 7 cases in step 2 of <a href="{u}">2-look OLL</a>, so learn it early.',
        two_s={'line': 'Not as a case, but you already know the alg: it\'s the yellow-line alg from step 1 of <a href="{u}">2-look OLL</a>.',
               'L': 'Not as a case, but you already know the alg: it\'s the L-shape alg from step 1 of <a href="{u}">2-look OLL</a>.'},
        two_n='No, it\'s a full-OLL case. Before you learn it, make sure you know <a href="{u}">2-look OLL</a> (10 algs).',
        all='See all 57 OLLs', prev='Previous', next='Next',
        go=('Practice OLL {n}', 'Drill it with real scrambles until your hands know it. Free, no account.', 'Practice OLL', 'All 57 OLLs'),
        crumb=('OLL algorithms', 'oll-algorithms/'), twolook='guides/2-look-oll/', faq_h='Common questions',
        q1='What is the algorithm for OLL {n}?', q2='How do I recognise OLL {n}?', q3='How often does OLL {n} come up?'),
    'es': dict(
        title='OLL {n} ({name}): algoritmo y cómo reconocerla · cfop.io',
        desc='El algoritmo de la OLL {n} ({name}) del cubo de Rubik: {alg}. Con imagen, cómo reconocerla, un truco para recordarla y un entrenador gratis.',
        h1='OLL {n}: {name}',
        lede='La OLL {n}, a menudo llamada <b>{name}</b>, es uno de los 57 casos de OLL. La OLL es el tercer paso de CFOP: un algoritmo que pone toda la cara de arriba amarilla.',
        alg='El algoritmo', hold='Gira la cara de arriba hasta que tu cubo se vea como en la imagen (amarillo arriba) y haz:',
        tip='Truco para recordarla', setup='¿Quieres probarla con un cubo resuelto? Haz esto primero para prepararla:',
        rec='Cómo reconocerla',
        edges={'dot': 'Ninguna arista de arriba es amarilla, solo el centro: un <b>punto</b>.', 'line': 'Dos aristas y el centro forman una <b>línea</b> amarilla.',
               'L': 'Dos aristas y el centro forman una pequeña <b>L</b> amarilla.', 'cross': 'La <b>cruz amarilla</b> ya está hecha.'},
        corners=['Ninguna de las 4 esquinas tiene el amarillo arriba.', '<b>1</b> de las 4 esquinas tiene el amarillo arriba.', '<b>2</b> de las 4 esquinas tienen el amarillo arriba.',
                 '<b>3</b> de las 4 esquinas tienen el amarillo arriba.', 'Las <b>4</b> esquinas tienen el amarillo arriba.'],
        group='Está en el grupo <a href="{u}">{g}</a>, que se llama así por la forma que hace el amarillo.',
        fam={'Cross (OCLL)': 'cruz', 'Corners done': 'esquinas hechas', 'T': 'forma de T', 'P': 'forma de P', 'C': 'forma de C', 'W': 'forma de W', 'Square': 'cuadrado',
             'Lightning': 'rayo', 'Fish': 'pez', 'Knight move': 'salto de caballo', 'Awkward': 'formas raras', 'L': 'forma de L', 'I': 'forma de I', 'Dot': 'punto'},
        odds='Cada cuánto sale', odds_t='Más o menos <b>1 de cada {k}</b> resoluciones.',
        two='¿Está en la OLL en 2 pasos?',
        two_y='Sí. Es uno de los 7 casos del paso 2 de la <a href="{u}">OLL en 2 pasos</a>, así que apréndela pronto.',
        two_s={'line': 'No como caso, pero ya te sabes el alg: es el alg de la línea amarilla del paso 1 de la <a href="{u}">OLL en 2 pasos</a>.',
               'L': 'No como caso, pero ya te sabes el alg: es el alg de la forma de L del paso 1 de la <a href="{u}">OLL en 2 pasos</a>.'},
        two_n='No, es un caso de la OLL completa. Antes de aprenderla, asegúrate de saber la <a href="{u}">OLL en 2 pasos</a> (10 algs).',
        all='Ver las 57 OLL', prev='Anterior', next='Siguiente',
        go=('Practica la OLL {n}', 'Practícala con mezclas reales hasta que tus manos se la sepan. Gratis y sin cuenta.', 'Practicar OLL', 'Las 57 OLL'),
        crumb=('Algoritmos OLL', 'es/algoritmos-oll/'), twolook='es/guias/oll-2-look/', faq_h='Preguntas comunes',
        q1='¿Cuál es el algoritmo de la OLL {n}?', q2='¿Cómo reconozco la OLL {n}?', q3='¿Cada cuánto sale la OLL {n}?'),
}
OLL_GROUP_ID = {'en': lambda g: g.split()[0].lower(), 'es': lambda g: 'g-' + g.split()[0].lower()}


def oll_case_body(pg, c, lang, esd=None):
    T = OLL_T[lang]
    n = c['n']
    edges, corners = oll_facts(c['p'])
    tip = c.get('tip') or ''
    if lang == 'es' and tip:
        tip = tr_es(tip, esd) or ''
    gurl = pg.link(T['crumb'][1]) + '#' + OLL_GROUP_ID[lang](c['fam'])
    rec = [T['edges'][edges], T['corners'][corners], T['group'].format(u=gurl, g=T['fam'][c['fam']])]
    if n in OLL_2LOOK:
        two = T['two_y']
    elif n in OLL_SAME:
        two = T['two_s'][OLL_SAME[n]]
    else:
        two = T['two_n']
    two = two.format(u=pg.link(T['twolook']))
    i = OLL_ORDER.index(n)
    pv, nx = OLL_ORDER[i - 1], OLL_ORDER[(i + 1) % len(OLL_ORDER)]
    k = oll_odds(c['p'])
    name = esc(c['name'])
    o = f'''<p class="lede">{T['lede'].format(n=n, name=name)}</p>
<div class="cases one">{case_card(oll_svg(c['p'], f'OLL {n} {c["name"]}'), f'OLL {n}', '', '')}</div>
<h2>{T['alg']}</h2><p>{T['hold']}</p><p class="bigalg">{a(c['alg'])}</p>
{f'<p><b>{T["tip"]}:</b> {esc(tip)}</p>' if tip else ''}
<p>{T['setup']} {a(c['setup'])}</p>
<h2>{T['rec']}</h2><ul>{''.join(f'<li>{x}</li>' for x in rec)}</ul>
<h2>{T['odds']}</h2><p>{T['odds_t'].format(k=k)}</p>
<h2>{T['two']}</h2><p>{two}</p>
{go_box(pg, T['go'][0].format(n=n), T['go'][1], [(T['go'][2], pg.app('unl')), (T['go'][3], pg.link(T['crumb'][1]))])}
<p class="next">{T['prev']}: <a href="{pg.link(oll_slug(pv, lang))}">OLL {pv}</a> · {T['next']}: <a href="{pg.link(oll_slug(nx, lang))}">OLL {nx}</a> · <a href="{pg.link(T['crumb'][1])}">{T['all']}</a></p>
<h2>{T['faq_h']}</h2>
<h3>{T['q1'].format(n=n)}</h3><p>{esc(c['alg'])}</p>
<h3>{T['q2'].format(n=n)}</h3><p>{' '.join(strip_tags(x) for x in rec[:2])}</p>
<h3>{T['q3'].format(n=n)}</h3><p>{strip_tags(T['odds_t'].format(k=k))}</p>
'''
    return o


# ---------- cube timer (a working timer first, then short answers) ----------
TIMER_JS = open(os.path.join(S, 'timer.js')).read()
TIMER_CSS = """<style>
#timer{margin:8px 0 28px}.tscr{display:flex;gap:10px;align-items:flex-start;justify-content:space-between;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 14px;font-weight:500;word-spacing:.25em;font-size:clamp(16px,2.2vw,19px);line-height:1.5}
.tscr button,.tlast button,.tfoot button{all:unset;cursor:pointer;color:var(--mute);font-size:14px;word-spacing:normal;padding:4px 8px;border-radius:8px;white-space:nowrap}.tscr button:hover,.tlast button:hover,.tfoot button:hover{color:var(--ink);background:var(--soft)}
.tpad{margin:12px 0 0;background:var(--pl);color:#f0efe9;border-radius:22px;min-height:clamp(220px,38vh,340px);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;cursor:pointer;user-select:none;-webkit-user-select:none;touch-action:none;-webkit-touch-callout:none;box-shadow:0 18px 40px -28px #000c;transition:box-shadow .25s}
.ttime{font-size:clamp(64px,14vw,120px);font-weight:500;font-variant-numeric:tabular-nums;letter-spacing:-.02em;line-height:1;transition:color .15s}
.thint{color:#9a9ca5;font-size:15px;transition:opacity .2s}.tpad[data-h=hold] .ttime{color:#e23b2e}.tpad[data-h=go] .ttime{color:#3ccf7a}.tpad[data-s=run] .thint{opacity:.5}
.tpad[data-s=insp] .ttime{color:var(--y)}
.tstats{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:12px 0 0}.tstats div{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px 12px}
.tstats span{display:block;font-size:13px;color:var(--mute)}.tstats b{font-size:20px;font-weight:500;font-variant-numeric:tabular-nums}
.tlast{display:flex;gap:4px;justify-content:center;margin:8px 0 0}.tlast button[aria-pressed=true]{color:var(--ink);background:var(--soft)}
.tlist{list-style:none;padding:0;margin:12px 0 0;display:flex;flex-wrap:wrap;gap:6px}.tlist li{margin:0;font-size:14px;font-variant-numeric:tabular-nums;background:var(--soft);border-radius:8px;padding:3px 9px;color:var(--body)}
.tfoot{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:10px;font-size:14px;color:var(--mute)}.tfoot label{display:flex;gap:6px;align-items:center;cursor:pointer}
body .bar,body .foot,body .tx,body .crumbs,body h1,.tscr,.tstats,.tfoot,.tlist{transition:opacity .25s}
body.timing .bar,body.timing .foot,body.timing .tx,body.timing .crumbs,body.timing h1,body.timing .tscr,body.timing .tstats,body.timing .tfoot,body.timing .tlist{opacity:.06;pointer-events:none}
@media(max-width:560px){.tstats{grid-template-columns:repeat(2,1fr)}}
@media(prefers-reduced-motion:reduce){.tpad,.ttime,.thint{transition:none}}
</style>"""

TIMER = {
    'en': dict(
        path='timer/', title='Rubik\'s Cube timer: free, with scrambles, ao5 and ao12 · cfop.io',
        desc='A free, simple Rubik\'s Cube timer. Hold space (or the timer on your phone), let go to start, and get a new scramble every solve. Tracks your best, ao5 and ao12.',
        h1='Rubik\'s Cube timer', crumb=('Guides', 'guides/'),
        js=dict(startHint='Hold space, let go to start', touchHint='Hold the timer, let go to start', stopHint='Any key or tap stops',
                inspHint='Inspecting. Hold, then let go to start', clear='Clear times', sure='Tap again to clear'),
        scr='Scramble', new='New scramble', best='Best', ao5='ao5', ao12='ao12', n='Solves', p2='+2', dnf='DNF', dl='Delete',
        insp='15s inspection', saved='Saved on this device only.',
        text='''<h2>How to use the timer</h2>
<ol><li>Scramble your cube with the moves at the top, white on top and green in front.</li>
<li>Hold the space bar (on a phone, hold the timer). When the time turns green, you're ready.</li>
<li>Let go to start. Solve. Press any key, or tap, to stop.</li></ol>
<p>Your times stay on this device. Nothing is sent anywhere, and there's no account.</p>
<h2>What do ao5 and ao12 mean?</h2>
<p><b>ao5</b> is your average of 5: the last 5 solves, with the best and worst dropped, averaged. <b>ao12</b> is the same over 12 solves. Competitions use averages because one lucky solve doesn't count for much. See <a href="{good}">what a good time is</a>.</p>
<h2>What is inspection?</h2>
<p>In competition you get 15 seconds to look at the cube before you start. Starting after 15 seconds adds 2 seconds (+2), and after 17 seconds the solve doesn't count (DNF). Turn on inspection above to practice like a competition, and use it to <a href="{cross}">plan your cross</a>.</p>
<h2>About the scrambles</h2>
<p>Each scramble is 20 random moves. Competitions use computer-made scrambles that pick a random position, but for practice, 20 random moves mix the cube just as well.</p>''',
        go=('Getting slower in one step?', 'Time tells you how fast you are. Drills make you faster. Practice F2L, OLL and PLL with endless scrambles, free.', 'Drill F2L', 'How to get faster'),
        good='guides/good-rubiks-cube-time/', cross='guides/how-to-plan-the-cross/', faster='guides/how-to-get-faster/'),
    'es': dict(
        path='es/cronometro/', title='Cronómetro para cubo de Rubik: gratis, con mezclas, ao5 y ao12 · cfop.io',
        desc='Un cronómetro gratis y sencillo para el cubo de Rubik. Mantén la barra espaciadora (o el cronómetro en el móvil), suelta para empezar y recibe una mezcla nueva cada vez. Mejor, ao5 y ao12.',
        h1='Cronómetro para cubo de Rubik', crumb=('Guías', 'es/guias/'),
        js=dict(startHint='Mantén espacio, suelta para empezar', touchHint='Mantén el cronómetro, suelta para empezar', stopHint='Cualquier tecla o toque lo para',
                inspHint='Inspección. Mantén y suelta para empezar', clear='Borrar tiempos', sure='Toca otra vez para borrar'),
        scr='Mezcla', new='Nueva mezcla', best='Mejor', ao5='ao5', ao12='ao12', n='Resoluciones', p2='+2', dnf='DNF', dl='Borrar',
        insp='Inspección de 15 s', saved='Se guarda solo en este dispositivo.',
        text='''<h2>Cómo usar el cronómetro</h2>
<ol><li>Mezcla el cubo con los movimientos de arriba, con el blanco arriba y el verde delante.</li>
<li>Mantén pulsada la barra espaciadora (en el móvil, mantén el cronómetro). Cuando el tiempo se ponga verde, estás listo.</li>
<li>Suelta para empezar. Resuelve. Pulsa cualquier tecla, o toca, para parar.</li></ol>
<p>Tus tiempos se quedan en este dispositivo. No se envía nada y no hace falta cuenta.</p>
<h2>¿Qué significan ao5 y ao12?</h2>
<p><b>ao5</b> es tu media de 5: las últimas 5 resoluciones, quitando la mejor y la peor, en media. <b>ao12</b> es lo mismo con 12. En competición se usan medias porque una resolución con suerte no cuenta mucho. Mira <a href="{good}">qué es un buen tiempo</a>.</p>
<h2>¿Qué es la inspección?</h2>
<p>En competición tienes 15 segundos para mirar el cubo antes de empezar. Si empiezas pasados los 15 segundos se suman 2 segundos (+2), y pasados los 17 la resolución no cuenta (DNF). Activa la inspección arriba para practicar como en competición y úsala para <a href="{cross}">planear la cruz</a>.</p>
<h2>Sobre las mezclas</h2>
<p>Cada mezcla son 20 movimientos al azar. En competición se usan mezclas hechas por ordenador que eligen una posición al azar, pero para practicar, 20 movimientos al azar mezclan el cubo igual de bien.</p>''',
        go=('¿Te atascas en un paso?', 'El cronómetro te dice lo rápido que eres. Practicar te hace más rápido. Practica F2L, OLL y PLL con mezclas sin fin, gratis.', 'Practicar F2L', 'Cómo ser más rápido'),
        good='es/guias/buen-tiempo-cubo-de-rubik/', cross='es/guias/como-planear-la-cruz/', faster='es/guias/como-ser-mas-rapido/'),
}

TIMER['hi'] = dict(
    path='hi/timer/', title="Rubik's Cube timer (Hindi): फ्री टाइमर, स्क्रैम्बल, ao5 और ao12 के साथ · cfop.io",
    desc="रूबिक क्यूब के लिए फ्री और आसान टाइमर। स्पेस (या फ़ोन पर टाइमर) दबाकर रखें, छोड़ते ही शुरू, और हर solve पर नया स्क्रैम्बल। आपका बेस्ट, ao5 और ao12 दिखाता है।",
    h1='रूबिक क्यूब टाइमर', crumb=('गाइड', 'hi/guides/'),
    js=dict(startHint='स्पेस दबाकर रखें, छोड़ें तो शुरू', touchHint='टाइमर दबाकर रखें, छोड़ें तो शुरू', stopHint='कोई भी की या टैप रोक देगा',
            inspHint='इंस्पेक्शन। दबाकर रखें, छोड़ें तो शुरू', clear='टाइम मिटाएँ', sure='मिटाने के लिए फिर टैप करें'),
    scr='स्क्रैम्बल', new='नया स्क्रैम्बल', best='बेस्ट', ao5='ao5', ao12='ao12', n='Solve', p2='+2', dnf='DNF', dl='हटाएँ',
    insp='15 सेकंड इंस्पेक्शन', saved='सिर्फ़ इसी डिवाइस पर सेव होता है।',
    text='''<h2>टाइमर कैसे इस्तेमाल करें</h2>
<ol><li>ऊपर दिए मूव से क्यूब स्क्रैम्बल करें: सफ़ेद ऊपर, हरा सामने।</li>
<li>स्पेस बार दबाकर रखें (फ़ोन पर टाइमर दबाकर रखें)। टाइम हरा हो जाए तो आप तैयार हैं।</li>
<li>छोड़ें तो टाइमर शुरू। solve करें। रोकने के लिए कोई भी की दबाएँ या टैप करें।</li></ol>
<p>आपके टाइम इसी डिवाइस पर रहते हैं। कुछ भी कहीं नहीं भेजा जाता, और अकाउंट की ज़रूरत नहीं।</p>
<h2>ao5 और ao12 का मतलब क्या है?</h2>
<p><b>ao5</b> आपके आखिरी 5 solve का औसत है, सबसे अच्छा और सबसे खराब हटाकर। <b>ao12</b> यही है, 12 solve पर। कॉम्पिटिशन में औसत इसलिए गिना जाता है ताकि एक लकी solve ज़्यादा न गिने। देखें <a href="{good}">अच्छा टाइम क्या है</a>।</p>
<h2>इंस्पेक्शन क्या है?</h2>
<p>कॉम्पिटिशन में शुरू करने से पहले क्यूब देखने के लिए 15 सेकंड मिलते हैं। 15 सेकंड के बाद शुरू करें तो 2 सेकंड जुड़ते हैं (+2), और 17 सेकंड के बाद solve नहीं गिना जाता (DNF)। कॉम्पिटिशन जैसी प्रैक्टिस के लिए ऊपर इंस्पेक्शन चालू करें, और उसमें <a href="{cross}">क्रॉस प्लान करें</a>।</p>
<h2>स्क्रैम्बल के बारे में</h2>
<p>हर स्क्रैम्बल 20 रैंडम मूव का है। कॉम्पिटिशन में कंप्यूटर रैंडम पोज़िशन चुनकर स्क्रैम्बल बनाता है, पर प्रैक्टिस के लिए 20 रैंडम मूव भी क्यूब को उतना ही अच्छे से मिक्स कर देते हैं।</p>''',
    go=('किसी एक स्टेप में अटकते हैं?', 'टाइमर बताता है आप कितने तेज़ हैं। प्रैक्टिस आपको तेज़ बनाती है। F2L, OLL और PLL की अनगिनत स्क्रैम्बल से फ्री प्रैक्टिस करें।', 'F2L प्रैक्टिस', 'तेज़ कैसे बनें'),
    good='hi/guides/achha-time-kya-hai/', cross='hi/guides/cross-kaise-banaye/', faster='hi/guides/tez-kaise-bane/')
TIMER['fil'] = dict(
    path='fil/timer/', title="Rubik's Cube timer: libre, may scramble, ao5 at ao12 · cfop.io",
    desc="Libre at simpleng timer para sa Rubik's Cube. Pindutin nang matagal ang space (o ang timer sa phone), bitawan para magsimula, at may bagong scramble bawat solve. May best, ao5 at ao12.",
    h1="Rubik's Cube timer", crumb=('Mga guide', 'fil/guides/'),
    js=dict(startHint='Pindutin nang matagal ang space, bitawan para magsimula', touchHint='Pindutin nang matagal ang timer, bitawan para magsimula', stopHint='Kahit anong key o tap ay titigil',
            inspHint='Inspection. Pindutin nang matagal, bitawan para magsimula', clear='Burahin ang oras', sure='I-tap ulit para burahin'),
    scr='Scramble', new='Bagong scramble', best='Best', ao5='ao5', ao12='ao12', n='Solves', p2='+2', dnf='DNF', dl='Burahin',
    insp='15s inspection', saved='Naka-save lang sa device na ito.',
    text='''<h2>Paano gamitin ang timer</h2>
<ol><li>I-scramble ang cube gamit ang moves sa itaas, puti sa itaas at berde sa harap.</li>
<li>Pindutin nang matagal ang space bar (sa phone, pindutin ang timer). Kapag naging berde ang oras, handa ka na.</li>
<li>Bitawan para magsimula. Mag-solve. Pindutin ang kahit anong key, o i-tap, para tumigil.</li></ol>
<p>Nasa device na ito lang ang oras mo. Walang ipinapadala kahit saan, at walang account.</p>
<h2>Ano ang ao5 at ao12?</h2>
<p>Ang <b>ao5</b> ay average ng huling 5 solve mo, tinanggal ang pinakamabilis at pinakamabagal. Ang <b>ao12</b> ay pareho, sa 12 solve. Average ang ginagamit sa competition para hindi masyadong bumilang ang isang suwerteng solve. Tingnan kung <a href="{good}">ano ang magandang oras</a>.</p>
<h2>Ano ang inspection?</h2>
<p>Sa competition, may 15 segundo kang tingnan ang cube bago magsimula. Kapag nagsimula ka lagpas 15 segundo, may dagdag na 2 segundo (+2), at lagpas 17 segundo ay hindi bibilang ang solve (DNF). I-on ang inspection sa itaas para mag-practice na parang competition, at gamitin ito para <a href="{cross}">i-plano ang cross</a>.</p>
<h2>Tungkol sa scrambles</h2>
<p>Ang bawat scramble ay 20 random na moves. Sa competition, computer ang pumipili ng random na posisyon, pero para sa practice, kasing-gulo rin ng cube ang 20 random na moves.</p>''',
    go=('Bumabagal sa isang step?', 'Sinasabi ng timer kung gaano ka kabilis. Ang drills ang nagpapabilis sa iyo. I-practice ang F2L, OLL at PLL nang walang katapusang scramble, libre.', 'I-drill ang F2L', 'Paano bumilis'),
    good='fil/guides/magandang-oras/', cross='fil/guides/paano-mag-plano-ng-cross/', faster='fil/guides/paano-bumilis/')


def timer_body(pg, T):
    js = json.dumps(T['js'], ensure_ascii=False)
    return f'''{TIMER_CSS}
<section id="timer" aria-label="{esc(T['h1'])}">
<div class="tscr"><span id="tscr" aria-label="{esc(T['scr'])}" aria-live="polite"></span><button id="tnew" type="button">{esc(T['new'])}</button></div>
<div class="tpad" id="tpad" data-s="idle" role="button" tabindex="-1"><div class="ttime" id="ttime" aria-live="off">0.00</div><div class="thint" id="thint"></div></div>
<div class="tlast" id="tlast" hidden><button id="tp2" type="button" aria-pressed="false">{T['p2']}</button><button id="tdnf" type="button" aria-pressed="false">{T['dnf']}</button><button id="tdel" type="button">{esc(T['dl'])}</button></div>
<div class="tstats"><div><span>{esc(T['best'])}</span><b id="tbest">–</b></div><div><span>{T['ao5']}</span><b id="tao5">–</b></div><div><span>{T['ao12']}</span><b id="tao12">–</b></div><div><span>{esc(T['n'])}</span><b id="tn">0</b></div></div>
<ul class="tlist" id="tlist"></ul>
<div class="tfoot"><label><input type="checkbox" id="tinsp"> {esc(T['insp'])}</label><span>{esc(T['saved'])} <span id="tclearw" hidden><button id="tclear" type="button">{esc(T['js']['clear'])}</button></span></span></div>
</section>
<div class="tx">{T['text'].format(good=pg.link(T['good']), cross=pg.link(T['cross']))}
{go_box(pg, T['go'][0], T['go'][1], [(T['go'][2], pg.app('f2l')), (T['go'][3], pg.link(T['faster']))])}</div>
<script>window.TIMER_TXT={js};{TIMER_JS}</script>'''


# ---------- article: videos vs. a trainer (linked only from the FAQ) ----------
ARTICLE = {
    'en': ('learn-algorithms/', 'How to memorize Rubik\'s Cube algorithms: why videos aren\'t enough · cfop.io',
           'Watching alg videos teaches you an algorithm, but it rarely makes it stick. Here\'s why, and the simple practice routine that does: recall, spaced review and real reps.',
           'Why watching videos won\'t make algorithms stick'),
    'es': ('es/aprender-algoritmos/', 'Cómo memorizar algoritmos del cubo de Rubik: por qué los vídeos no bastan · cfop.io',
           'Ver vídeos de algoritmos te enseña un alg, pero casi nunca hace que se te quede. Te contamos por qué y la rutina sencilla que sí funciona: recordar, repasar espaciado y repetir de verdad.',
           'Por qué ver vídeos no basta para memorizar algoritmos'),
}


def article_body(pg, lang):
    if lang == 'es':
        return f'''
<p class="lede">Los vídeos son geniales para <b>aprender</b> un algoritmo. Pero para que se te <b>quede</b>, tienes que practicarlo tú: recordarlo sin mirar, repasarlo justo antes de olvidarlo y hacerlo con mezclas reales.</p>
<h2>Los vídeos enseñan</h2>
<p>Un buen vídeo te muestra el caso, los movimientos y los trucos de dedos mejor que cualquier texto. Para la primera vez que ves un alg, son perfectos.</p>
<h2>Pero ver no es lo mismo que saber</h2>
<p>Cuando sigues un vídeo, el alg está en la pantalla. Lo haces bien, así que parece que ya te lo sabes. Al día siguiente, en mitad de una resolución, no te sale. Reconocer algo no es lo mismo que recordarlo tú solo.</p>
<h2>Lo que hace que un alg se quede</h2>
<ul>
<li><b>Recordar sin mirar.</b> Intentar sacar el alg de memoria, aunque falles, lo fija mucho más que volver a verlo.</li>
<li><b>Repasar en el momento justo.</b> Repasar un caso justo cuando está a punto de olvidarse funciona mejor que repetirlo veinte veces seguidas. Se llama repetición espaciada.</li>
<li><b>Reconocer el caso.</b> En una resolución real nadie te dice qué caso es. Tienes que verlo en tu cubo y saber qué alg toca.</li>
<li><b>Pocos casos a la vez.</b> 2 o 3 casos nuevos al día, bien aprendidos, son más que 20 vistos de pasada.</li>
</ul>
<h2>Una rutina sencilla</h2>
<ol>
<li>Mira un vídeo o la imagen del caso para aprender el alg.</li>
<li>Hazlo despacio unas cuantas veces en tu cubo.</li>
<li>Al día siguiente, intenta recordarlo sin mirar.</li>
<li>Practícalo con mezclas reales hasta que lo reconozcas al instante.</li>
</ol>
<p>Eso es justo lo que hace cfop.io. El modo Aprender te da unos pocos casos al día y te los repasa antes de que se te olviden. Sin límite te da mezclas reales de los casos que elijas.</p>
{go_box(pg, 'Prueba con unos pocos casos hoy', 'Gratis y sin cuenta.', [('Aprender PLL', pg.app('pll-learn')), ('Aprender OLL', pg.app('learn'))])}
<h2>Preguntas comunes</h2>
<h3>¿Cuál es la forma más rápida de memorizar algoritmos?</h3><p>Aprende pocos casos a la vez, intenta recordarlos sin mirar y repásalos al día siguiente y unos días después. Practicarlos con mezclas reales te ayuda a reconocer el caso, no solo los movimientos.</p>
<h3>¿Entonces no debo ver vídeos?</h3><p>Sí, míralos. Son la mejor forma de aprender un alg nuevo y sus trucos de dedos. Solo no te quedes ahí: después, practícalo.</p>
'''
    return f'''
<p class="lede">Videos are great for <b>learning</b> an algorithm. But to make it <b>stick</b>, you have to practice it yourself: recall it without looking, review it just before you'd forget it, and do it from real scrambles.</p>
<h2>Videos teach</h2>
<p>A good video shows you the case, the moves and the fingertricks better than any text can. For the first time you see an alg, they're perfect.</p>
<h2>But watching isn't knowing</h2>
<p>When you follow a video, the alg is right there on the screen. You get it right, so it feels like you know it. The next day, in the middle of a solve, it's gone. Recognising something isn't the same as remembering it on your own.</p>
<h2>What actually makes an alg stick</h2>
<ul>
<li><b>Recall without looking.</b> Trying to pull the alg from memory, even if you get it wrong, locks it in far better than watching it again.</li>
<li><b>Review at the right time.</b> Going over a case just as you're about to forget it works better than doing it twenty times in a row. This is called spaced repetition.</li>
<li><b>Recognise the case.</b> In a real solve nobody tells you which case it is. You have to spot it on your cube and know which alg it needs.</li>
<li><b>A few cases at a time.</b> 2 or 3 new cases a day, learned properly, beat 20 you watched once.</li>
</ul>
<h2>A simple routine</h2>
<ol>
<li>Watch a video or look at the case picture to learn the alg.</li>
<li>Do it slowly a few times on your cube.</li>
<li>The next day, try to recall it without looking.</li>
<li>Practice it from real scrambles until you spot the case instantly.</li>
</ol>
<p>That's exactly what cfop.io does. Learn mode gives you a few cases a day and brings them back before you forget. Unlimited gives you real scrambles of the cases you pick.</p>
{go_box(pg, 'Try a few cases today', 'Free, no account.', [('Learn PLL', pg.app('pll-learn')), ('Learn OLL', pg.app('learn'))])}
<h2>Common questions</h2>
<h3>What's the fastest way to memorize algorithms?</h3><p>Learn a few cases at a time, try to recall them without looking, and review them the next day and again a few days later. Practicing from real scrambles teaches you to recognise the case, not just the moves.</p>
<h3>So should I stop watching videos?</h3><p>No, keep watching them. They're the best way to learn a new alg and its fingertricks. Just don't stop there: practice it afterwards.</p>
'''


# ---------- FAQ ----------
def faq_items(pg):
    L = pg.link
    return [
        ('What does CFOP stand for?',
         f'<p>Cross, F2L (First Two Layers), OLL (Orient the Last Layer) and PLL (Permute the Last Layer). Those are the four steps of the method, in order. <a href="{L("guides/what-is-cfop/")}">More about CFOP</a>.</p>'),
        ('Is CFOP good for beginners?',
         f'<p>Yes, once you can solve the cube with a beginner method. Start with the cross on the bottom, the 4 basic F2L inserts, then <a href="{L("guides/2-look-oll/")}">2-look OLL</a> and <a href="{L("guides/2-look-pll/")}">2-look PLL</a>. That is only 16 algs to start.</p>'),
        ('How many algorithms are in CFOP?',
         '<p>Full CFOP has 57 OLL cases and 21 PLL cases, so 78 last-layer algs. F2L has 41 cases, but most people solve them by understanding instead of memorising. The short version, 2-look OLL plus 2-look PLL, needs 16 algs.</p>'),
        ('Where can I find all the OLL, PLL and F2L algorithms?',
         f'<p>Every case is on its own page with a picture: <a href="{L("oll-algorithms/")}">all 57 OLL algorithms</a>, <a href="{L("pll-algorithms/")}">all 21 PLL algorithms</a> and <a href="{L("f2l-algorithms/")}">all 41 F2L algorithms</a>. Each alg is checked with a cube simulator.</p>'),
        ('What is 2-look OLL?',
         f'<p>A way to do OLL in two steps instead of one: first make a yellow cross (3 algs), then make the corners yellow (7 algs). <a href="{L("guides/2-look-oll/")}">See all 10 with pictures</a>.</p>'),
        ('What is 2-look PLL?',
         f'<p>PLL in two steps: first the corners (T perm or Y perm), then the edges (Ua, Ub, H or Z perm). 6 algs in total. <a href="{L("guides/2-look-pll/")}">See the guide</a>.</p>'),
        ('Should I learn full OLL or full PLL first?',
         '<p>Most cubers learn full PLL first. There are only 21 cases, they come up in every solve, and the algs are easy to recognise. Then learn full OLL bit by bit.</p>'),
        ('What is the difference between OLL and PLL?',
         '<p>OLL makes the top all one colour (yellow). PLL then moves those yellow pieces into the right places, so the sides match and the cube is solved.</p>'),
        ('How long does it take to learn CFOP?',
         '<p>It depends on how much you practice. Many people learn 2-look OLL and PLL in a week or two of short daily sessions. Full OLL and PLL often take a few months. Learning 2 or 3 new cases a day and reviewing old ones works better than cramming.</p>'),
        ('What is a good time with CFOP?',
         '<p>Getting under a minute is a great first goal. With 4-look last layer and smooth F2L, many people reach under 30 seconds. The best solvers in the world average around 4 to 5 seconds.</p>'),
        ('Do I need a speedcube?',
         f'<p>No, but it helps a lot. A cheap magnetic speedcube turns much more smoothly than an old store-bought cube, so algs are easier to do. See <a href="{L("resources/")}">where to buy one</a>.</p>'),
        ('Can I learn algorithms just by watching videos?',
         f'<p>Videos are great for learning an alg, but watching alone rarely makes it stick. You also need to recall it without looking and review it over a few days. <a href="{L("learn-algorithms/")}">Why videos aren\'t enough</a>.</p>'),
        ('What timer should I use?',
         f'<p>csTimer is the free timer most cubers use on a computer. cfop.io has a timer built into each step too. More timers and other good sites are on our <a href="{L("resources/")}">resources page</a>.</p>'),
        ('What do R, U and R\' mean?',
         f'<p>They are moves. R turns the right side, U turns the top. A \' (prime) means turn it the other way, and a 2 means turn it twice. <a href="{L("guides/cube-notation/")}">Full notation guide</a>.</p>'),
        ('How do I solve a Rubik\'s Cube for the first time?',
         f'<p>Use a beginner method: solve it one layer at a time, starting with a white cross. The <a href="{pg.app("beginner")}">beginner lessons on cfop.io</a> walk you through it step by step on your own cube, with a 3D cube showing each move.</p>'),
        ('What is F2L?',
         f'<p>F2L means First Two Layers. It is the second step of CFOP. You pair up a corner and an edge on top, then put the pair into its slot, four times. <a href="{L("guides/how-to-learn-f2l/")}">How to learn F2L</a>.</p>'),
        ('What is a PLL "perm"?',
         '<p>"Perm" is short for permutation, which means moving pieces to new places. Each PLL case has a name and an alg, like the T perm or the Ua perm. They are named after letters that look a bit like how the pieces move.</p>'),
        ('What is the best order to learn CFOP?',
         '<p>Beginner method, then cross on the bottom, then F2L by pairing pieces, then 2-look OLL and 2-look PLL, then full PLL, then full OLL. After that, work on look-ahead and fingertricks.</p>'),
        ('What comes after CFOP?',
         '<p>Many fast solvers add COLL or ZBLL, which solve more of the last layer at once. They are big sets, so learn them only once full OLL and PLL are solid.</p>'),
        ('Is cfop.io free? Do I need an account?',
         '<p>Yes, it is free, and there is no account or sign-up. Your progress is saved in your browser on the device you use.</p>'),
        ('How does cfop.io help me learn?',
         f'<p>You solve the cross on your own. cfop.io trains the three steps after it: F2L, OLL and PLL. <b>Learn</b> mode teaches a few new cases a day and brings old ones back just before you would forget them (this is called spaced repetition). <b>Unlimited</b> gives endless scrambles for the cases you pick. <b>Time</b> is a timer that shows the solution after each solve. <a href="{pg.app("oll")}">Try it</a>.</p>'),
        ('Can I use cfop.io on a phone or tablet?',
         '<p>Yes. Tap instead of using the keyboard. On a computer, Space does the main action and Esc goes back.</p>'),
        ('Where does my progress go?',
         f'<p>It stays in your browser on this device. If you clear your browser data, it is gone. See the <a href="{L("privacy.html")}">privacy policy</a>.</p>'),
    ]


def strip_tags(s):
    import re
    return html.unescape(re.sub(r'<[^>]+>', '', s))


def faq_ld(pg, body):
    """FAQPage data for a page's visible "Common questions" section (h3 question + p answer)."""
    import re
    i = max(body.find(f'<h2>{h}</h2>') for h in ('Common questions', 'Preguntas comunes', 'आम सवाल', 'Mga karaniwang tanong', 'Perguntas comuns', 'Pertanyaan umum', 'Časté otázky', 'Questions fréquentes'))
    if i < 0:
        return []
    qa = re.findall(r'<h3>(.*?)</h3>\s*<p>(.*?)</p>', body[i:], re.S)
    return [{'@type': 'FAQPage', 'url': pg.url(), 'mainEntity': [
        {'@type': 'Question', 'name': strip_tags(q), 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a_).strip()}} for q, a_ in qa]}]


def howto_ld(pg, fn):
    """HowTo data for a guide function marked with .howto = (name, supply, anchor word, steps())."""
    if not hasattr(fn, 'howto'):
        return []
    name, supply, anchor, steps = fn.howto
    return [{'@type': 'HowTo', 'name': name, 'url': pg.url(), 'inLanguage': pg.lang, 'totalTime': 'PT45M',
             'supply': [{'@type': 'HowToSupply', 'name': supply}],
             'step': [{'@type': 'HowToStep', 'position': i + 1, 'name': t, 'url': pg.url() + f'#{anchor}-{i+1}',
                       'text': intro + ' ' + ' '.join(f'{l}: {mv}. {d}' for l, mv, d in cs),
                       'image': SITE + f'/img/beginner/p{i+1}-1.webp'} for i, (t, intro, cs) in enumerate(steps())]}]


def build():
    check_pages()
    import pages_es as ES, pages_hi, pages_fil, pages_pt, pages_id, pages_cs, pages_fr
    ES.LANG, ES.CRUMB, ES.INDEX_NAME = 'es', 'Guías', 'Guías de cfop.io'
    ES.LLMS = ('En español', 'cfop.io en español: el mismo entrenador, en español', 'Preguntas frecuentes')
    MODS = [ES, pages_pt, pages_hi, pages_fil, pages_id, pages_cs, pages_fr]
    for M in MODS:  # a language module may bring its own timer page
        if hasattr(M, 'TIMER'):
            TIMER[M.LANG] = M.TIMER
    # every page's language versions, for hreflang: {en path: {lang: path}}
    ALTS = {'': {'en': ''}, 'guides/': {'en': 'guides/'}, 'faq/': {'en': 'faq/'}}
    for M in MODS:
        ALTS[''][M.LANG] = M.LANG + '/'
        ALTS['guides/'][M.LANG] = M.INDEX[0]
        ALTS['faq/'][M.LANG] = M.FAQ_PAGE[0]
        for g in M.GUIDES:
            ALTS.setdefault(g[0], {'en': g[0]})[M.LANG] = g[1]
    out = {}
    # guides
    for path, title, desc, h1, blurb, fn in GUIDES:
        pg = Page(path, title, desc, h1, crumb=[('Guides', 'guides/')], nav='guides', alts=ALTS.get(path))
        pg.ld = [article_ld(pg)]
        order = [g[0] for g in GUIDES]
        i = order.index(path)
        n = GUIDES[(i + 1) % len(GUIDES)]
        body = fn(pg)
        pg.ld += faq_ld(pg, body)
        pg.ld += howto_ld(pg, fn)
        out[path] = render(pg, body, nxt(pg, n[0], n[3]))
    # algorithm sheets
    for i, (path, title, desc, h1, blurb, fn) in enumerate(ALGPAGES):
        pg = Page(path, title, desc, h1, crumb=[('Guides', 'guides/')], wide=True, alts=ALTS.get(path))
        pg.ld = [article_ld(pg)]
        n = ALGPAGES[(i + 1) % len(ALGPAGES)]
        body = fn(pg)
        pg.ld += faq_ld(pg, body)
        out[path] = render(pg, body, nxt(pg, n[0], n[3]))
    # resources (only linked from the FAQ)
    pg = Page('resources/', 'Best cube timers, speedcube shops and cubing resources · cfop.io',
              'The best free cube timers (csTimer and more), trusted speedcube shops like TheCubicle and SpeedCubeShop, and the best places to learn CFOP.',
              'Cubing resources', crumb=[('FAQ', 'faq/')])
    pg.ld = [article_ld(pg)]
    body = p_resources(pg)
    pg.ld += faq_ld(pg, body)
    out['resources/'] = render(pg, body)
    # guides index
    pg = Page('guides/', 'CFOP guides: notation, F2L, 2-look OLL and PLL · cfop.io',
              'Short, simple guides to the CFOP method for the Rubik\'s Cube: what CFOP is, how to read moves, F2L, 2-look OLL and 2-look PLL.',
              'Guides', crumb=[], nav='guides', alts=ALTS['guides/'])
    items = ''.join(f'<li><a href="{pg.link(p)}"><b>{esc(h)}</b><span>{esc(b)}</span></a></li>' for p, t, d, h, b, f in GUIDES)
    pg.ld = [{'@type': 'CollectionPage', 'name': 'cfop.io guides', 'url': pg.url(), 'description': pg.desc,
              'hasPart': [{'@type': 'Article', 'headline': h, 'url': SITE + '/' + p} for p, t, d, h, b, f in GUIDES]}]
    algs = ''.join(f'<li><a href="{pg.link(p)}"><b>{esc(h)}</b><span>{esc(b)}</span></a></li>' for p, t, d, h, b, f in ALGPAGES)
    pg.ld[0]['hasPart'] += [{'@type': 'Article', 'headline': h, 'url': SITE + '/' + p} for p, t, d, h, b, f in ALGPAGES]
    out['guides/'] = render(pg, f'<p class="lede">Short guides to the CFOP method, written so anyone can follow them. Each one ends with a button that takes you straight to practice.</p><ul class="list">{items}</ul>'
                            f'<h2>Every algorithm</h2><p>All the cases for each step, with pictures. Every alg is checked with a cube simulator.</p><ul class="list">{algs}</ul>'
                            f'<h2>Tools</h2><ul class="list"><li><a href="{pg.link("timer/")}"><b>Cube timer</b><span>A free timer with scrambles, ao5 and ao12.</span></a></li></ul>'
                            f'<p>Have a quick question? Try the <a href="{pg.link("faq/")}">FAQ</a>.</p>')
    # FAQ
    pg = Page('faq/', 'CFOP FAQ: algorithms, 2-look OLL and PLL, times and more · cfop.io',
              'Quick answers about the CFOP method: what it stands for, how many algorithms it has, 2-look OLL and PLL, what to learn first, and how cfop.io works.',
              'Frequently asked questions', crumb=[], nav='faq', alts=ALTS['faq/'])
    qa = faq_items(pg)
    pg.ld = [{'@type': 'FAQPage', 'url': pg.url(), 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(ans).strip()}} for q, ans in qa]}]
    body = '<p class="lede">Quick answers about CFOP and about this site. For step-by-step help, see the <a href="' + pg.link('guides/') + '">guides</a>.</p>'
    body += ''.join(f'<details{" open" if i < 3 else ""}><summary>{esc(q)}</summary><div>{ans}</div></details>' for i, (q, ans) in enumerate(qa))
    body += go_box(pg, 'Ready to practice?', 'Pick a step and start. No account needed.', [('F2L', pg.app('f2l')), ('OLL', pg.app('oll')), ('PLL', pg.app('pll'))])
    out['faq/'] = render(pg, body)

    # ---- article (only linked from the FAQ) ----
    for lang in ('en', 'es'):
        path, title, desc, h1 = ARTICLE[lang]
        pg = Page(path, title, desc, h1, crumb=[(UI[lang]['FAQ'], UI[lang]['faq'])], lang=lang,
                  alts={l: ARTICLE[l][0] for l in ARTICLE})
        pg.ld = [article_ld(pg)]
        body = article_body(pg, lang)
        pg.ld += faq_ld(pg, body)
        out[path] = render(pg, body)
    # ---- one page per PLL case, English and Spanish ----
    for lang in ('en', 'es'):
        T = PLL_T[lang]
        for c in PLLC.values():
            path = pll_slug(c['n'], lang)
            pg = Page(path, T['title'].format(n=c['n']), T['desc'].format(n=c['n']), T['h1'].format(n=c['n']),
                      crumb=[T['crumb']], lang=lang, alts={'en': pll_slug(c['n']), 'es': pll_slug(c['n'], 'es')})
            pg.ld = [article_ld(pg)]
            if lang == 'es':
                pg.ld[0]['inLanguage'] = 'es'
            body = pll_case_body(pg, c, lang)
            pg.ld += faq_ld(pg, body)
            out[path] = render(pg, body)
    # ---- cube timer, every language ----
    for lang in TIMER:
        T = TIMER[lang]
        pg = Page(T['path'], T['title'], T['desc'], T['h1'], crumb=[T['crumb']], lang=lang,
                  alts={l: TIMER[l]['path'] for l in TIMER})
        pg.ld = [{'@type': 'WebApplication', 'name': T['h1'], 'url': pg.url(), 'description': T['desc'], 'inLanguage': lang,
                  'applicationCategory': 'UtilitiesApplication', 'operatingSystem': 'Any', 'isAccessibleForFree': True,
                  'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}}]
        out[T['path']] = render(pg, timer_body(pg, T))
    # ---- one page per OLL case, English and Spanish ----
    esd = _es_dict()
    for lang in ('en', 'es'):
        T = OLL_T[lang]
        for c in OLL.values():
            path = oll_slug(c['n'], lang)
            f = dict(n=c['n'], name=c['name'].replace(' (edges only)', ''), alg=c['alg'])
            pg = Page(path, T['title'].format(**f), T['desc'].format(**f), T['h1'].format(**f),
                      crumb=[T['crumb']], lang=lang, alts={'en': oll_slug(c['n']), 'es': oll_slug(c['n'], 'es')})
            pg.ld = [article_ld(pg)]
            body = oll_case_body(pg, c, lang, esd)
            pg.ld += faq_ld(pg, body)
            out[path] = render(pg, body)
    # ---- other languages (src/pages_<lang>.py) ----
    for ES in MODS:
        L = ES.LANG
        for en, path, title, desc, h1, blurb, fn in ES.GUIDES:
            pg = Page(path, title, desc, h1, crumb=[(ES.CRUMB, ES.INDEX[0])], nav=None if getattr(fn, 'wide', False) else 'guides', lang=L, alts=ALTS[en], wide=getattr(fn, 'wide', False))
            pg.ld = [article_ld(pg)]
            i = [g[1] for g in ES.GUIDES].index(path)
            n = ES.GUIDES[(i + 1) % len(ES.GUIDES)]
            body = fn(pg)
            pg.ld += faq_ld(pg, body) + howto_ld(pg, fn)
            out[path] = render(pg, body, nxt(pg, n[1], n[4]))
        ipath, ititle, idesc, ih1, ilede, imore = ES.INDEX
        pg = Page(ipath, ititle, idesc, ih1, crumb=[], nav='guides', lang=L, alts=ALTS['guides/'])
        items = ''.join(f'<li><a href="{pg.link(p)}"><b>{esc(h)}</b><span>{esc(b)}</span></a></li>' for e, p, t, d, h, b, f in ES.GUIDES)
        pg.ld = [{'@type': 'CollectionPage', 'name': ES.INDEX_NAME, 'url': pg.url(), 'description': pg.desc, 'inLanguage': L,
                  'hasPart': [{'@type': 'Article', 'headline': h, 'url': SITE + '/' + p} for e, p, t, d, h, b, f in ES.GUIDES]}]
        TOOLS = {'es': ('Herramientas', 'Cronómetro', 'Un cronómetro gratis con mezclas, ao5 y ao12.'),
                 'hi': ('टूल', 'क्यूब टाइमर', 'स्क्रैम्बल, ao5 और ao12 वाला फ्री टाइमर।'),
                 'fil': ('Mga tool', 'Cube timer', 'Libreng timer na may scramble, ao5 at ao12.')}
        if hasattr(ES, 'TOOLS'):
            TOOLS[L] = ES.TOOLS
        tools = (f'<h2>{TOOLS[L][0]}</h2><ul class="list"><li><a href="{pg.link(TIMER[L]["path"])}"><b>{TOOLS[L][1]}</b><span>{TOOLS[L][2]}</span></a></li></ul>') if L in TOOLS else ''
        out[ipath] = render(pg, f'<p class="lede">{esc(ilede)}</p><ul class="list">{items}</ul>{tools}<p>{imore.format(faq=pg.link(ES.FAQ_PAGE[0]))}</p>')
        fpath, ftitle, fdesc, fh1, flede, (gt, gx) = ES.FAQ_PAGE
        pg = Page(fpath, ftitle, fdesc, fh1, crumb=[], nav='faq', lang=L, alts=ALTS['faq/'])
        qa = ES.faq_items(pg)
        pg.ld = [{'@type': 'FAQPage', 'url': pg.url(), 'inLanguage': L, 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(ans).strip()}} for q, ans in qa]}]
        body = '<p class="lede">' + flede.format(guides=pg.link(ES.INDEX[0])) + '</p>'
        body += ''.join(f'<details{" open" if i < 3 else ""}><summary>{esc(q)}</summary><div>{ans}</div></details>' for i, (q, ans) in enumerate(qa))
        body += go_box(pg, gt, gx, [('F2L', pg.app('f2l')), ('OLL', pg.app('oll')), ('PLL', pg.app('pll'))])
        out[fpath] = render(pg, body)

    for path, doc in out.items():
        d = os.path.join(R, path)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(doc)
        print(path + 'index.html', len(doc))

    urls = ['', 'guides/'] + [g[0] for g in GUIDES] + [g[0] for g in ALGPAGES] + ['faq/', 'resources/', 'about', 'contact', 'privacy']
    urls.append(ARTICLE['en'][0])
    ALTS[ARTICLE['en'][0]] = {l: ARTICLE[l][0] for l in ARTICLE}
    for c in PLLC.values():
        urls.append(pll_slug(c['n']))
        ALTS[pll_slug(c['n'])] = {'en': pll_slug(c['n']), 'es': pll_slug(c['n'], 'es')}
    urls.append(TIMER['en']['path'])
    ALTS[TIMER['en']['path']] = {l: TIMER[l]['path'] for l in TIMER}
    for n in OLL_ORDER:
        urls.append(oll_slug(n))
        ALTS[oll_slug(n)] = {'en': oll_slug(n), 'es': oll_slug(n, 'es')}
    urls += [l for k in urls for g, l in ALTS.get(k, {}).items() if g != 'en']
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    alt_of = {p: alts for alts in ALTS.values() for p in alts.values()}
    def sm_alts(u):
        al = alt_of.get(u)
        if not al:
            return ''
        x = ''.join(f'<xhtml:link rel="alternate" hreflang="{HL.get(l, l)}" href="{SITE}/{p}"/>' for l, p in al.items())
        return x + f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/{al["en"]}"/>'
    sm += ''.join(f'  <url><loc>{SITE}/{u}</loc><lastmod>{TODAY}</lastmod>{sm_alts(u)}</url>\n' for u in urls)
    sm += '</urlset>\n'
    open(os.path.join(R, 'sitemap.xml'), 'w').write(sm)
    open(os.path.join(R, 'robots.txt'), 'w').write(
        '# Everyone, including search engines and AI assistants, may read the whole site.\n'
        'User-agent: *\nContent-Signal: search=yes, ai-input=yes, ai-train=yes\nAllow: /\n\nSitemap: ' + SITE + '/sitemap.xml\n')
    llms = ('# cfop.io\n\n> Free, no-account trainer for the CFOP method on the 3x3 Rubik\'s Cube. '
            'Beginner lessons, then F2L (41 cases), OLL (57) and PLL (21) with spaced-repetition Learn mode, '
            'endless scrambles (Unlimited), a timer (Time) and a full case library. Every alg and scramble is checked with a cube simulator.\n\n'
            '## Guides\n\n' + ''.join(f'- [{g[3]}]({SITE}/{g[0]}): {g[4]}\n' for g in GUIDES) +
            f'- [FAQ]({SITE}/faq/): quick answers about CFOP and the site\n'
            f'- [Resources]({SITE}/resources/): the best free cube timers, speedcube shops and places to learn\n\n'
            '## Algorithms\n\n' + ''.join(f'- [{g[3]}]({SITE}/{g[0]}): {g[4]}\n' for g in ALGPAGES) + '\n'
            '## Case pages\n\n'
            f'- OLL 1 to 57, one page each with the alg, a picture, recognition and how often it comes up: {SITE}/oll/1/ to {SITE}/oll/57/ (e.g. [OLL 27 Sune]({SITE}/oll/27/))\n'
            f'- All 21 PLLs, one page each: e.g. [T perm]({SITE}/pll/t-perm/), [J perm]({SITE}/pll/ja-perm/)\n\n'
            '## Tools\n\n'
            f'- [Rubik\'s Cube timer]({SITE}/timer/): free timer with scrambles, ao5, ao12 and optional 15s inspection. Times stay on the device.\n\n'
            '## Trainer\n\n'
            f'- [Beginner lessons]({SITE}/#beginner)\n- [F2L]({SITE}/#f2l)\n- [OLL]({SITE}/#oll)\n- [PLL]({SITE}/#pll)\n\n' +
            ''.join(f'## {M.LLMS[0]}\n\n- [{M.LLMS[1]}]({SITE}/{M.LANG}/)\n' +
                    ''.join(f'- [{g[4]}]({SITE}/{g[1]}): {g[5]}\n' for g in M.GUIDES) + f'- [{M.LLMS[2]}]({SITE}/{M.FAQ_PAGE[0]})\n\n' for M in MODS))
    open(os.path.join(R, 'llms.txt'), 'w').write(llms)
    print('sitemap.xml', len(urls), 'urls')


if __name__ == '__main__':
    build()
