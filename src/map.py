import sys,json,pickle
sys.path.insert(0,'/tmp/oll')
exec(open('/tmp/oll/ext.py').read().split("TOKS=")[0])
cases=pickle.load(open('/tmp/oll/f2lcases.pkl','rb'))
keys=[canon(c)[0] for c in cases]
found=json.load(open('/tmp/oll/pdfalgs.json'))
bycase={}
for fn,alg,sl in found:
    if sl!='FR': continue
    s=solved2();apply(s,inv(faceonly(parse(alg))))
    k=canon(s)[0]
    if k not in keys: print('??',alg);continue
    bycase.setdefault(keys.index(k),[]).append((fn,alg))
solvedk=[i for i,c in enumerate(cases) if others_home(c) and all(sk[0]==sk[3] and sk[2]==FN[sk[1]] for sk in c if sk[3][1]<=0)]
print('solved idx',solvedk)
miss=[i for i in range(len(cases)) if i not in bycase and i not in solvedk]
print('covered',len(bycase),'missing',miss)
for i in sorted(bycase): print(i,bycase[i][:3])
pickle.dump((bycase,solvedk),open('/tmp/oll/bycase.pkl','wb'))
PRE={'FL':'y ','BR':"y' ",'BL':'y2 '}
for fn,alg,sl in found:
    if sl=='FR': continue
    a2=PRE[sl]+alg
    if classify(a2)!='FR': print('rot fail',sl,alg);continue
    s=solved2();apply(s,inv(faceonly(parse(a2))));k=canon(s)[0]
    i=keys.index(k)
    bycase.setdefault(i,[]).append((fn+':'+sl,alg))
miss=[i for i in range(len(cases)) if i not in bycase and i not in solvedk]
print('after rot missing',miss)
pickle.dump((bycase,solvedk),open('/tmp/oll/bycase.pkl','wb'))
