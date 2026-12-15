import re, json, sys
N=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
FN={(1,0,0):'R',(-1,0,0):'L',(0,1,0):'U',(0,-1,0):'D',(0,0,1):'F',(0,0,-1):'B'}
def solved():
    st=[]
    for x in (-1,0,1):
        for y in (-1,0,1):
            for z in (-1,0,1):
                p=(x,y,z)
                for i in range(3):
                    if p[i]!=0:
                        n=[0,0,0]; n[i]=p[i]; n=tuple(n)
                        st.append([p,n,FN[n]])
    return st
def rot(v,axis,s):  # s=+1: +90deg
    x,y,z=v
    if axis==0: return (x,-s*z,s*y)
    if axis==1: return (s*z,y,-s*x)
    return (-s*y,s*x,z)
# move: axis, sign(+1 = +90), layer predicate
M={}
def L(a,s,pred): return (a,s,pred)
M['R']=(0,-1,lambda c:c==1); M['L']=(0,1,lambda c:c==-1); M['M']=(0,1,lambda c:c==0)
M['r']=(0,-1,lambda c:c>=0); M['l']=(0,1,lambda c:c<=0); M['x']=(0,-1,lambda c:True)
M['U']=(1,-1,lambda c:c==1); M['D']=(1,1,lambda c:c==-1); M['E']=(1,1,lambda c:c==0)
M['u']=(1,-1,lambda c:c>=0); M['d']=(1,1,lambda c:c<=0); M['y']=(1,-1,lambda c:True)
M['F']=(2,-1,lambda c:c==1); M['B']=(2,1,lambda c:c==-1); M['S']=(2,-1,lambda c:c==0)
M['f']=(2,-1,lambda c:c>=0); M['b']=(2,1,lambda c:c<=0); M['z']=(2,-1,lambda c:True)
TOK=re.compile(r"([RLUDFBMESxyzrludfb])w?(2?)('?)")
def parse(s):
    out=[]
    for m in TOK.finditer(s):
        f,two,pr=m.groups()
        n=2 if two else 1
        if pr and not two: n=3
        out.append((f,n))
    return out
def apply(st,moves):
    for f,n in moves:
        a,s,pred=M[f]
        for _ in range(n):
            for sk in st:
                if pred(sk[0][a]):
                    sk[0]=rot(sk[0],a,s); sk[1]=rot(sk[1],a,s)
    return st
def inv(moves): return [(f,(4-n)%4) for f,n in reversed(moves)]
def centers(st): return {sk[1]:sk[2] for sk in st if sum(map(abs,sk[0]))==1}
def f2l_ok(st):
    c=centers(st)
    return all(sk[2]==c[sk[1]] for sk in st if sk[0][1]<=0)
def pattern(st):
    c=centers(st); Y=c[(0,1,0)]
    # 5x5 grid: rows z=-2..2 (back to front), cols x=-2..2
    g=[[0]*5 for _ in range(5)]
    for sk in st:
        p,n,col=sk
        if p[1]!=1 or col!=Y: continue
        if n==(0,1,0): g[p[2]+2][p[0]+2]=1
        else:
            g[p[2]+n[2]+2][p[0]+n[0]+2]=1
    return g
def rotg(g): # rotate pattern for a U move applied before? just 90 deg grid rot
    return [list(r) for r in zip(*g[::-1])]
def case_of(alg):
    mv=parse(alg); st=apply(solved(),inv(mv))
    return f2l_ok(st), pattern(st), apply(st,mv)
def oriented(st):
    c=centers(st); Y=c[(0,1,0)]
    return all(sk[2]==Y for sk in st if sk[1]==(0,1,0))
