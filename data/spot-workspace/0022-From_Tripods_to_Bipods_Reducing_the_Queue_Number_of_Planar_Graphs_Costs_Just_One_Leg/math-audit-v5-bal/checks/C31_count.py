qnH=6; ell=2
inter=3*ell*qnH          # types {L,F,R} x {s,l} x H_1..H_6
intra=2                  # Q_b^l, Q_b^i
print('total',inter+intra,'(claimed 38)')
print('intra-layer |L u Q_b^l| =',2*qnH+1,'(claimed 13)')
print('Lemma 4.8 bound 3*l*qn(H)+floor(3l/2) =',3*ell*qnH+(3*ell)//2,'(paper says 39)')
print('38-13 =',38-13,'(Theorem 1.7 claims 25)')
