import sys,json,random,itertools
sys.path.insert(0,'/tmp/oll')
from cube import *
def solved2():
    st=solved()
    for sk in st: sk.append(sk[0])  # origin
    return st
CORN=(1,-1,1); EDGE=(1,0,1)
def tracked_key(st):
    return tuple(sorted((tuple(sk[3]),sk[1],sk[0]) for sk in st if sk[3][1]<=0))
def pair_key(st):
    return tuple(sorted((sk[3],sk[2],sk[0],sk[1]) for sk in st if sk[3] in (CORN,EDGE)))
def f2l_solved(st):
    return all(sk[0]==sk[3] and sk[1]==(lambda:None) or True for sk in st) and all(sk[0]==sk[3] for sk in st if sk[3][1]<=0) and all(sk[1]==tuple(n) for sk,n in [(s,s[1]) for s in st])
def home(st): return all(sk[0]==sk[3] for sk in st if sk[3][1]<=0) and all(sk[2]==FN[sk[1]] for sk in st if sk[3][1]<=0)
def others_home(st): return all(sk[0]==sk[3] and sk[2]==FN[sk[1]] for sk in st if sk[3][1]<=0 and sk[3] not in (CORN,EDGE))
def copy(st): return [list(s) for s in st]
def canon(st):
    best=None
    s=copy(st)
    for k in range(4):
        key=pair_key(s)
        if best is None or key<best[0]: best=(key,k,copy(s))
        apply(s,[('U',1)])
    return best
TRIG=["R U R'","R U' R'","R U2 R'","F' U F","F' U' F","F' U2 F","U","U'","U2","R U R' U' R U R'","R' F R F'"]
cases={}
random.seed(1)
for it in range(40000):
    s=solved2()
    seq=[]
    for _ in range(random.randint(1,6)):
        t=random.choice(TRIG[:9]);seq.append(t);apply(s,parse(t))
    if not others_home(s): continue
    key,k,cs=canon(s)
    if key not in cases: cases[key]=cs
print(len(cases))
import pickle;pickle.dump(list(cases.values()),open('/tmp/oll/f2lcases.pkl','wb'))
