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
for k, v in [('__DATA__', raw('oll.json')), ('__PLL__', dump(pll)), ('__SHORT__', raw('short.json')),
             ('__F2L__', dump(ren(f2l))), ('__PLLC__', raw('pll_cases.json'))]:
    html = html.replace(k, v)
open(os.path.join(R, 'index.html'), 'w').write(html)
print('index.html', len(html))
