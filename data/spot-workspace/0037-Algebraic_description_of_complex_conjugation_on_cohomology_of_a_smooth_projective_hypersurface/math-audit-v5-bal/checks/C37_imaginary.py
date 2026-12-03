# Model: H_0 = C^2 with real structure = componentwise conjugation (g=1, n=2).
import numpy as np
v=np.array([1,1j])            # a class in H^{1,0}-like position, v and conj(v) independent
vb=v.conj()
w=(v+vb)/2
iw=1j*w
print("w =",w," real? ",np.allclose(w,w.conj()))
print("sqrt(-1) w =",iw," real? ",np.allclose(iw,iw.conj()))
# RHS = R w + R iw = C w ; H_R = R^2
M=np.column_stack([np.r_[w.real,w.imag],np.r_[iw.real,iw.imag]])
print("real rank of R w + R(i w) inside C^2=R^4:",np.linalg.matrix_rank(M))
Hr=np.column_stack([np.r_[1,0,0,0],np.r_[0,1,0,0]])
print("rank of [RHS | H_R] (=2 iff equal):",np.linalg.matrix_rank(np.column_stack([M,Hr])))
w2=(1j*v-1j*vb)/2
print("correct second generator Re[sqrt(-1) v] =",w2, " real?",np.allclose(w2,w2.conj()))
