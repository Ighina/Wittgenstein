import sympy as sp
t,B,C=sp.symbols('t B C',real=True)
f=1/(1+sp.exp(-B*t-C))
print("d/dt ln f - B(1-f) =", sp.simplify(sp.diff(sp.log(f),t)-B*(1-f)))
print("f(0) - 1/(1+e^-C) =", sp.simplify(f.subs(t,0)-1/(1+sp.exp(-C))))
