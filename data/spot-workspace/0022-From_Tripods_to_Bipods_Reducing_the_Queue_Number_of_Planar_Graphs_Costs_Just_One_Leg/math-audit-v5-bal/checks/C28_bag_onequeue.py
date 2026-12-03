# Claim 4.10: an acyclic bipod (two vertical paths + one cross edge, |layer diff|<=1)
# laid out layer-major with u_i before v_i is a 1-queue layout.
import itertools
def nest(e,f,pos):
    a,b=sorted((pos[e[0]],pos[e[1]])); c,d=sorted((pos[f[0]],pos[f[1]]))
    return (a<c<d<b) or (c<a<b<d)
bad=0; tested=0
N=7
for s in range(N):
  for t in range(s,N):
    for sg in range(N):
      for tau in range(sg,N):
        U=[('u',i) for i in range(s,t+1)]; V=[('v',i) for i in range(sg,tau+1)]
        pos={}
        for (p,i) in U+V: pos[(p,i)]=2*i+(0 if p=='u' else 1)
        path=[(U[k],U[k+1]) for k in range(len(U)-1)]+[(V[k],V[k+1]) for k in range(len(V)-1)]
        # any single cross edge with layer difference <=1 (covers root at shallow end, deep end, anywhere)
        for a in range(s,t+1):
          for b in range(sg,tau+1):
            if abs(a-b)>1: continue
            E=path+[(('u',a),('v',b))]; tested+=1
            for e,f in itertools.combinations(E,2):
              if nest(e,f,pos): bad+=1; print('NEST',s,t,sg,tau,a,b,e,f)
print('configurations tested',tested,'nestings found',bad)
# literal reading of l.393 (alpha_i < beta_j for i<=j, any alpha,beta) is not antisymmetric:
print('literal rule gives u_i<v_i and v_i<u_i for i=j -> charitable reading i<j')
