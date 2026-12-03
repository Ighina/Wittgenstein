from sympy import symbols, cyclotomic_poly, expand, div, Poly, resultant, totient, factorint, LC, degree
T,x=symbols('T x')
ok=True
for p in [2,3,5,7]:
    for n in range(1,4 if p<5 else 3):
        wn=expand((1+T)**(p**n)-1); wn1=expand((1+T)**(p**(n-1))-1)
        q,r=div(wn,wn1,T)
        phi=expand(cyclotomic_poly(p**n,x).subs(x,1+T))
        c01 = (r==0 and expand(q-phi)==0)
        # C04: palindromic: x^deg Phi(1/x) == Phi(x)
        P=cyclotomic_poly(p**n,x); d=degree(P,x)
        c04 = expand(x**d*P.subs(x,1/x)-P)==0
        # C11: omega_n monic of degree p^n => Z_p[T]/omega_n free
        c11 = Poly(wn,T).LC()==1 and Poly(wn,T).degree()==p**n
        ok &= c01 and c04 and c11
        print(f"p={p} n={n}: C01 {c01}, C04 palindromic {c04}, C11 omega monic deg p^n {c11}")
# C27: resultant(Phi_c(1+T), omega_n) nonzero for c>n>=0 => quotient finite
for p in [2,3,5]:
    for n in range(0,3):
        for c in range(n+1,n+3):
            if p**c>130: continue
            Pc=expand(cyclotomic_poly(p**c,x).subs(x,1+T)); wn=expand((1+T)**(p**n)-1)
            R=resultant(Pc,wn,T)
            print(f"p={p} n={n} c={c}: Res={R} factor={factorint(abs(R))}")
            ok &= R!=0
# boundary c<=n: Phi_c divides omega_n
for p in [3]:
    for n in range(0,3):
        for c in range(0,n+1):
            Pc = T if c==0 else expand(cyclotomic_poly(p**c,x).subs(x,1+T))
            print("c<=n divides:",p,n,c, div(expand((1+T)**(p**n)-1),Pc,T)[1]==0)
# Phi_0 = T: iota(T)=(1+T)^-1 - 1 = -T/(1+T)
print("ALL OK" if ok else "FAIL")
