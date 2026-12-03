# Claim 4.12: inter-bag edges of one type X in {L,F,B} whose H-edges lie in one queue H_h
# must be split into two queues X^s_h, X^l_h. Global order (l.401): layer, then bag by <_H,
# then u before v inside a bag-layer. Bag x <_H y; the x-endpoint is in layer i, the
# y-endpoint in layer i+k (k=0 L, k=1 F, k=-1 B), as in l.425.
import itertools
L='uv'
def pos(bag,letter,layer,Hrank):   # global key
    return (layer,Hrank[bag],0 if letter=='u' else 1)
def nests(e,f):
    a,b=sorted(e); c,d=sorted(f)
    return a<c<d<b or c<a<b<d
def edges_conf(conf,k):
    # conf: list of H-edges (x,y) in one H-queue; return all G-edges (x,a,y,b)
    return [(x,a,y,b) for (x,y) in conf for a in L for b in L]
def key(edge,Hrank,k,i=5):
    x,a,y,b=edge
    return (pos(x,a,i,Hrank),pos(y,b,i+k,Hrank))
configs={
 'case1 x=x2,y=y2':  ({'x':0,'y':1},[('x','y')]),
 'case2 x=x2,y2<y':  ({'x':0,'y2':1,'y':2},[('x','y'),('x','y2')]),
 'case3 x<x2,y=y2':  ({'x':0,'x2':1,'y':2},[('x','y'),('x2','y')]),
}
# H-edges in each config pairwise do not nest in <_H (share an endpoint)
for name,(Hr,conf) in configs.items():
    for (p,q),(r,s) in itertools.combinations(conf,2):
        assert not nests((Hr[p],Hr[q]),(Hr[r],Hr[s]))
rules=list(itertools.product('sl',repeat=4))  # colour of (u,u),(u,v),(v,u),(v,v)
idx={('u','u'):0,('u','v'):1,('v','u'):2,('v','v'):3}
for k,X in [(0,'L'),(1,'F'),(-1,'B')]:
    good=[]
    for r in rules:
        ok=True; why=None
        for name,(Hr,conf) in configs.items():
            E=edges_conf(conf,k)
            for e,f in itertools.combinations(E,2):
                ke,kf=key(e,Hr,k),key(f,Hr,k)
                if len({ke[0],ke[1],kf[0],kf[1]})<4: continue
                if nests(ke,kf) and r[idx[(e[1],e[3])]]==r[idx[(f[1],f[3])]]:
                    ok=False; why=(name,e,f); break
            if not ok: break
        if ok: good.append(r)
    print(X,'letter-only rules avoiding all nestings:',len(good),'of',len(rules))
# example: the natural rule 'l = (u^x,v^y), s = rest' on case 2 / case 3, type L
r={('u','v'):'l'}
for name in ['case2 x=x2,y2<y','case3 x<x2,y=y2']:
    Hr,conf=configs[name]; E=edges_conf(conf,0)
    for e,f in itertools.combinations(E,2):
        ke,kf=key(e,Hr,0),key(f,Hr,0)
        if len({ke[0],ke[1],kf[0],kf[1]})<4: continue
        if nests(ke,kf) and r.get((e[1],e[3]),'s')==r.get((f[1],f[3]),'s'):
            print('  ',name,'nesting same-queue pair:',e,f); break
# max rainbow per configuration (DJMMUW-style bound): should be <= 2 = layered width
def maxrainbow(keys):
    best=1
    for m in range(2,len(keys)+1):
        found=False
        for comb in itertools.combinations(keys,m):
            cs=sorted(comb,key=lambda e:min(e))
            if all(nests(cs[j],cs[j+1]) and min(cs[j])<min(cs[j+1]) for j in range(m-1)): found=True;break
        if found: best=m
        else: break
    return best
for k,X in [(0,'L'),(1,'F'),(-1,'B')]:
    for name,(Hr,conf) in configs.items():
        keys=[key(e,Hr,k) for e in edges_conf(conf,k)]
        print(X,name,'max rainbow',maxrainbow(keys))
