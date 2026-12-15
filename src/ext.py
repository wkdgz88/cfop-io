import sys,re,json,pickle
sys.path.insert(0,'/tmp/oll')
from cube import *
exec(open('/tmp/oll/f2l.py').read().split("TRIG=")[0])
ROT={'x':('U','F','D','B'),'y':('F','R','B','L'),'z':('U','L','D','R')}
def rotm(m,ax,n):
    a,b,c,dd=ROT[ax]
    for _ in range(n%4): m={**m,a:m[b],b:m[c],c:m[dd],dd:m[a]}
    return m
WIDE={'r':[('L',1),('x',1)],'l':[('R',1),('x',3)],'M':[('R',1),('L',3),('x',3)],'f':[('B',1),('z',1)],'b':[('F',1),('z',3)],'u':[('D',1),('y',1)],'d':[('U',1),('y',3)],'S':[('F',3),('B',1),('z',1)],'E':[('U',1),('D',3),('y',3)]}
def faceonly(mv):
    m={f:f for f in 'URFDLB'};out=[]
    for f,n in mv:
        if f in 'URFDLB': out.append((m[f],n))
        elif f in 'xyz': m=rotm(m,f,n)
        else:
            for _ in range(n):
                for g,k in WIDE[f]:
                    if g in 'xyz': m=rotm(m,g,k)
                    else: out.append((m[g],k))
    return out
SLOTS={'FR':((1,-1,1),(1,0,1)),'FL':((-1,-1,1),(-1,0,1)),'BR':((1,-1,-1),(1,0,-1)),'BL':((-1,-1,-1),(-1,0,-1))}
def classify(alg):
    mv=faceonly(parse(alg))
    if not mv: return None
    s=solved2();apply(s,inv(mv))
    bad=set(sk[3] for sk in s if sk[3][1]<=0 and not(sk[0]==sk[3] and sk[2]==FN[sk[1]]))
    if not bad: return None
    for name,(c,e) in SLOTS.items():
        if bad<= {c,e}: return name
    return None
TOKS=re.compile(r"([RLUDFBMESxyzrludfb])\s*(2)?\s*(')?\s*(2)?\s*(')?")
def toks(line):
    line=line.replace('(',' ').replace(')',' ')
    out=[]
    for m in TOKS.finditer(line):
        f=m.group(1);two=m.group(2) or m.group(4);pr=m.group(3) or m.group(5)
        out.append(f+('2' if two else '')+("'" if pr and not two else ''))
    return out
found=[]
for fn in ['slots.txt','useful.txt']:
    for line in open('/tmp/oll/'+fn):
        if not re.search(r"[RUF] *'",line) and not re.search(r"\bR U\b|R  U",line): continue
        if re.search(r"[a-km-qs-tv-wz]{3}",line.replace(' ','')) : 
            # text-heavy lines skip unless moves dominate
            pass
        t=toks(line)
        n=len(t)
        if n<3: continue
        # DP segmentation: best = fewest segments covering all
        best=[None]*(n+1);best[0]=[]
        for i in range(n):
            if best[i] is None: continue
            for j in range(i+1,min(n,i+22)+1):
                seg=' '.join(t[i:j]);sl=classify(seg)
                if sl and (best[j] is None or len(best[j])>len(best[i])+1):
                    best[j]=best[i]+[(seg,sl)]
        if best[n] is None: continue
        for seg,sl in best[n]: found.append((fn,seg,sl))
print(len(found))
json.dump(found,open('/tmp/oll/pdfalgs.json','w'))
from collections import Counter;print(Counter(x[2] for x in found))
