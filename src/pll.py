import sys,json
sys.path.insert(0,'/tmp/oll')
from cube import *
exec(open('/tmp/oll/ext.py').read().split("SLOTS=")[0].split("from cube import *")[1])
P=[("Aa","Corners only","x R' U R' D2 R U' R' D2 R2 x'"),("Ab","Corners only","x R2 D2 R U R' D2 R U' R x'"),("E","Corners only","x' R U' R' D R U R' D' R U R' D R U' R' D' x"),
("H","Edges only","M2 U M2 U2 M2 U M2"),("Ua","Edges only","R U' R U R U R U' R' U' R2"),("Ub","Edges only","R2 U R U R' U' R' U' R' U R'"),("Z","Edges only","M' U M2 U M2 U M' U2 M2"),
("T","Adjacent swap","R U R' U' R' F R2 U' R' U' R U R' F'"),("F","Adjacent swap","R' U' F' R U R' U' R' F R2 U' R' U' R U R' U R"),("Ja","Adjacent swap","L' U' L F L' U' L U L F' L2 U L"),("Jb","Adjacent swap","R U R' F' R U R' U' R' F R2 U' R'"),
("Ra","Adjacent swap","R U' R' U' R U R D R' U' R D' R' U2 R'"),("Rb","Adjacent swap","R2 F R U R U' R' F' R U2 R' U2 R"),
("Ga","G perms","R2 U R' U R' U' R U' R2 U' D R' U R D'"),("Gb","G perms","R' U' R U D' R2 U R' U R U' R U' R2 D"),("Gc","G perms","R2 U' R U' R U R' U R2 U D' R U' R' D"),("Gd","G perms","R U R' U' D R2 U' R U' R' U R' U R2 D'"),
("V","Diagonal swap","R' U R' U' R D' R' D R' U D' R2 U' R2 D R2"),("Y","Diagonal swap","F R U' R' U' R U R' F' R U R' U' R' F R F'"),("Na","Diagonal swap","R U R' U R U R' F' R U R' U' R' F R2 U' R' U2 R U' R'"),("Nb","Diagonal swap","R' U R U' R' F' U' F R U R' F R' F' R U' R")]
COL={'F':'g','R':'r','B':'b','L':'o','U':'y','D':'w'}
fmt=lambda mv:' '.join(f+('' if n==1 else '2' if n==2 else "'") for f,n in mv)
out=[];seen=set()
for name,grp,alg in P:
    fo=faceonly(parse(alg))
    st=apply(solved(),inv(fo))
    c=centers(st)
    ok=f2l_ok(st) and oriented(st) and c[(0,1,0)]=='U' and c[(0,0,1)]=='F'
    # pattern 5x5 colors: side stickers of top layer + top all yellow
    g=[['.']*5 for _ in range(5)]
    for p,n,col in st:
        if p[1]!=1: continue
        if n==(0,1,0): g[p[2]+2][p[0]+2]='y'
        else: g[p[2]+n[2]+2][p[0]+n[0]+2]=COL[col]
    pat=''.join(''.join(r) for r in g)
    # check uniqueness up to rotation & recolor later; scramble = inverse face-only trimmed of U
    mv=fo
    while mv and mv[0][0]=='U': mv=mv[1:]
    while mv and mv[-1][0]=='U': mv=mv[:-1]
    out.append(dict(n=name,name=name+' perm',fam=grp,alg=alg,scr=fmt(inv(mv)),p=pat))
    print(name,ok,pat)
json.dump(out,open('/tmp/oll/pll_cases.json','w'))
