# Isometries of real l1^2 map extreme points {+-e1,+-e2} to extreme points: finite group (8 signed perms).
# Check none of them equals sI+tJ for any J with J^2=-I and s=cos th, t=sin th in (0,pi) except finitely many th.
import itertools, numpy as np
mats=[]
for p in itertools.permutations(range(2)):
    for sg in itertools.product([1,-1],repeat=2):
        M=np.zeros((2,2));
        for i in range(2): M[p[i],i]=sg[i]
        mats.append(M)
# verify each is isometry & count
print("number of linear isometries of l1^2:",len(mats))
# A continuum {sI+tJ: th in [0,2pi)} of distinct operators (distinct since J != scalar) cannot lie in a finite set.
J=np.array([[0,-1],[1,0]])
ths=np.linspace(0,2*np.pi,50,endpoint=False)
distinct=len({tuple(np.round(np.cos(t)*np.eye(2)+np.sin(t)*J,9).ravel()) for t in ths})
print("distinct sI+tJ over 50 angles:",distinct,"> 8 -> impossible for any J (J not scalar since J^2=-I)")
