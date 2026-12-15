import sys,json,pickle,re
sys.path.insert(0,'/tmp/oll')
exec(open('/tmp/oll/ext.py').read().split("TOKS=")[0])
cases=pickle.load(open('/tmp/oll/f2lcases.pkl','rb'))
bycase,solvedk=pickle.load(open('/tmp/oll/bycase.pkl','rb'))
bycase[11]=[('search',"R U R' F R' F' R")]
fmt=lambda mv:' '.join(f+('' if n==1 else '2' if n==2 else "'") for f,n in mv)
def merge(mv):
    o=[]
    for f,k in mv:
        if o and o[-1][0]==f:
            o[-1]=(f,(o[-1][1]+k)%4)
            if o[-1][1]==0:o.pop()
        else:o.append((f,k))
    return o
def pretty(a):
    a=re.sub(r"\s+"," ",a.strip());return a.replace("2'","2")
COL={'F':'g','R':'r','B':'b','L':'o','U':'y','D':'w'}
def diagram(st):
    # faces U (rows z=-1..1, cols x=-1..1), F (rows y=1..-1, cols x=-1..1), R (rows y=1..-1, cols z=1..-1)
    U=[['x']*3 for _ in range(3)];F=[['x']*3 for _ in range(3)];R=[['x']*3 for _ in range(3)]
    for p,n,col,o in st:
        target=o in (CORN,EDGE)
        tracked=o[1]<=0
        c=COL[col] if (target or tracked) else 'x'
        if n==(0,1,0): U[p[2]+1][p[0]+1]=c
        elif n==(0,0,1): F[1-p[1]][p[0]+1]=c
        elif n==(1,0,0): R[1-p[1]][1-p[2]]=c
    return ''.join(''.join(r) for f in (U,F,R) for r in f)
def info(st):
    cs=[sk for sk in st if sk[3]==CORN];es=[sk for sk in st if sk[3]==EDGE]
    cp=cs[0][0];ep=es[0][0]
    white=[sk[1] for sk in cs if sk[2]=='D'][0]
    return cp,ep,white,cs,es
DIRN={(0,1,0):'up',(0,0,1):'front',(1,0,0):'right',(-1,0,0):'left',(0,0,-1):'back',(0,-1,0):'down'}
out=[]
for i,c in enumerate(cases):
    if i in solvedk: continue
    algs=bycase[i]
    PRE={'FL':'y ','BR':"y' ",'BL':'y2 '}
    cand=[]
    for f,a in algs:
        full=(PRE[f.split(':')[1]]+a) if ':' in f else a
        fo_=merge(faceonly(parse(full)))
        pen=0 if f=='slots.txt' else 2 if f.startswith('useful') or ':' in f else 3
        nface=len([m for m in parse(full) if m[0] not in 'xyz'])
        if nface>len(fo_)+0 and f=='slots.txt': pen+=5  # segmentation artifact with cancelling moves
        cand.append((len(fo_)+pen,pen,f,a,fo_))
    firsts=[c for c in cand if c[2]=='slots.txt' and c[1]==0]
    mn=min(len(c[4]) for c in cand)
    cand.sort(key=lambda x:(x[0],x[1]))
    pick=firsts[0] if firsts and len(firsts[0][4])<=mn+3 else cand[0]
    cand.remove(pick);cand.insert(0,pick)
    L0,_,f0,a0,fo=pick
    alg=pretty(a0) if (f0=='slots.txt') else fmt(fo)
    fr=[1] if f0=='slots.txt' else []
    st=solved2();apply(st,inv(fo))
    assert others_home(st)
    s2=copy(st);apply(s2,fo);assert all(sk[0]==sk[3] and sk[2]==FN[sk[1]] for sk in s2 if sk[3][1]<=0)
    cp,ep,white,cs,es=info(st)
    cU=cp[1]==1;eU=ep[1]==1
    if not cU and not eU: g='Edge and corner in place'
    elif not cU: g='Corner in place, edge in U face'
    elif not eU: g='Edge in place, corner in U face'
    elif white==(0,1,0): g='Both on top, white facing up'
    elif len(fo)<=4: g='Basic inserts'
    else: g='Both on top, white to the side'
    desc=('Corner on top' if cU else 'Corner in the slot')+', white facing '+DIRN[white]+'. '+('Edge on top.' if eU else ('Edge in the slot, '+('correct.' if all(sk[2]==FN[sk[1]] for sk in es) else 'flipped.')))
    alts=[]
    for c in cand:
        p=pretty(c[3]) if c[2]=='slots.txt' and c[1]<5 else fmt(c[4])
        if p!=alg and p not in alts and len(c[4])<=len(fo)+3: alts.append(p)
    out.append(dict(g=g,alg=alg,fo=fmt(fo),alts=alts[:2],desc=desc,d=diagram(st),src='CubeSkills sheet' if fr else ('CubeSkills useful-cases sheet' if f0.startswith('useful') else 'CubeSkills sheet, other-slot version, written for front-right' if f0!='search' else 'Computer search')))
ORDER=['Basic inserts','Both on top, white to the side','Both on top, white facing up','Corner in place, edge in U face','Edge in place, corner in U face','Edge and corner in place']
out.sort(key=lambda x:(ORDER.index(x['g']),len(x['fo'].split())))
cnt={}
for k,c in enumerate(out):
    c['n']=k+1;cnt[c['g']]=cnt.get(c['g'],0)+1;c['name']=f"F2L {k+1}"
from collections import Counter;print(Counter(c['g'] for c in out),len(out))
for c in out: print(c['n'],c['g'],'|',c['alg'],'|',c['fo'],'|',c['src'])
json.dump(out,open('/tmp/oll/f2l.json','w'))
