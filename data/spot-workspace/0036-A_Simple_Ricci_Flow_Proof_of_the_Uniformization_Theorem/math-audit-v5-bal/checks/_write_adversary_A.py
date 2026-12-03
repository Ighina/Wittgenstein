import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
paper = open(os.path.join(os.path.dirname(AUD), "paper.md"), encoding="utf-8").read()


def R(cid, outcome, err, conf, sev, cat, loc, quote, ev, checks, passes, prover, note,
      alt=None, mh=None, se=None, cx=None, ncs=None):
    if quote is not None:
        assert quote in paper, cid
    return dict(claim_id=cid, outcome=outcome, error_detected=err, confidence=conf, severity=sev,
                category=cat, defect_location=loc, exact_quote=quote, evidence=ev,
                missing_hypothesis=mh, stated_elsewhere=se, counterexample=cx, checks=checks,
                passes=passes, alternate_readings=alt or [], prover_hint=prover,
                prover_note=note, new_claim_suggested=ncs)


rv = []
rv.append(R("C01", "NO_DEFECT_FOUND", False, 0.85, None, None, None, None,
 "Under $\\partial_t g=2(1-K)g$ on a surface, $\\partial_t dV=2(1-K)dV$, so $\\frac{d}{dt}\\mathrm{Area}=2\\,\\mathrm{Area}-2\\int K\\,dV=2\\,\\mathrm{Area}-4\\pi\\chi$. With $\\chi=2$ and Area(0)=$4\\pi$ the unique solution is Area$\\equiv4\\pi$. Script: `Ar(t)=2*pi*chi+(4*pi-2*pi*chi)*exp(2t)`; chi=2 -> 4*pi; chi=0 -> 4*pi*exp(2t). The claim holds only for $\\chi=2$. Line 17 says 'a compact surface', but the section is about $S^2$ (l. 25, l. 45, abstract), so under the intended reading there is no error.",
 ["checks/C01_area.py"],
 {"restate": "S^2, g(t) solving (2.1), Area(g(0))=4pi => Area(g(t))=4pi for all t.",
  "attack": "Genus >= 1: area not preserved (4pi e^{2t} for the torus); only under the literal 'compact surface' reading of l.17.",
  "proof_steps": "no proof; standard ODE argument OK",
  "hypothesis_ledger": "needs chi=2 (Gauss-Bonnet int K = 4pi), implicit via the S^2 context",
  "cross_statement": "C06 uses the same Gauss-Bonnet value 4pi; consistent"},
 "prove", "dA/dt = 2A - 8pi via Gauss-Bonnet on S^2; ODE uniqueness gives A = 4pi.",
 alt=["Literal: any compact surface. False for chi != 2 (2(1-K) is not the normalized flow there).",
      "Intended: M = S^2. True."],
 mh="M = S^2 (chi = 2)", se="l. 25 ('on S^2'), l. 45, abstract"))

rv.append(R("C02", "NO_DEFECT_FOUND", False, 0.72, None, None, None, None,
 "This is the Bol-Fiala/Alexandrov inequality (Chavel-Feldman): for a **simply connected** domain $\\Omega$ with $K\\le\\kappa$ on $\\Omega$, $L(\\partial\\Omega)^2\\ge 4\\pi A-\\kappa A^2$, with equality iff $\\Omega$ is a geodesic disk of constant curvature $\\kappa$. The paper states it with no hypotheses. Under the reading of l. 25 that $\\Lambda$ is 'a curve' (a simple closed curve on $S^2$), both sides are disks by Schoenflies, so the inequality applies to either side and there is no error. Under Hamilton's multi-component reading a side can be an annulus and the inequality fails: on a dumbbell sphere with a long thin neck (radius $\\varepsilon$, length $h$), the annular neck region has $L^2=16\\pi^2\\varepsilon^2<8\\pi^2\\varepsilon h-4\\pi^2\\kappa\\varepsilon^2h^2$ for small $\\varepsilon$. That reading is uncharitable, so this is not a finding.",
 [],
 {"restate": "Lambda a simple closed curve on (S^2,g), K <= kappa = max K, A = area of one side => L^2 >= 4piA - kappa A^2; equality iff that side is a geodesic disk of constant curvature kappa.",
  "attack": "kappa large => RHS negative (trivial). Non-simply-connected region (multi-component Lambda): fails (dumbbell neck annulus).",
  "proof_steps": "cited, no proof",
  "hypothesis_ledger": "simple connectivity of the region is needed; supplied by 'a curve' on S^2",
  "cross_statement": "C05 applies it with kappa = global max >= local sup; fine"},
 "prove", "Cite Bol-Fiala/Alexandrov; formalise with the region a disk and K <= kappa (not in Mathlib; axiomatise).",
 alt=["Lambda a simple closed curve: true.",
      "Lambda possibly multi-component, with A the area of a non-simply-connected side: false."],
 mh="the region bounded by Lambda is simply connected (Lambda a simple closed curve)",
 se="l. 25 'a curve Lambda ... dividing the total area into two parts' (implicit)"))

rv.append(R("C03", "NO_DEFECT_FOUND", False, 0.95, None, None, None, None,
 "Cap of geodesic radius $\\rho\\in(0,\\pi)$ on the unit sphere: $A=2\\pi(1-\\cos\\rho)$, $L=2\\pi\\sin\\rho$. sympy: `round cap L^2-(4piA-A^2): 0`. $A$ is strictly increasing ($dA/d\\rho=2\\pi\\sin\\rho>0$) from 0 to $4\\pi$, so every $A\\in(0,4\\pi)$ is attained. Caps with $\\rho<\\pi$ are geodesic disks (injectivity radius $\\pi$).",
 ["checks/C03_caps.py"],
 {"restate": "For all A in (0,4pi) there is a cap with area A and L^2 = 4piA - A^2 on the unit round sphere.",
  "attack": "endpoints excluded; checked symbolically",
  "proof_steps": "direct computation OK",
  "hypothesis_ledger": "kappa = 1 for the round area-4pi sphere",
  "cross_statement": "consistent with the C02 equality case"},
 "prove", "rho := arccos(1 - A/(2pi)); sin^2 = 1 - cos^2 gives the identity by field_simp/ring."))

rv.append(R("C04", "NO_DEFECT_FOUND", False, 0.8, None, None, None, None,
 "Small geodesic disk of radius $r$ at a max point $x$ of $K$: $L=2\\pi r-\\tfrac{\\pi}{3}K(x)r^3+O(r^5)$ and $A=\\pi r^2-\\tfrac{\\pi}{12}K(x)r^4+O(r^6)$ (odd-order terms involve $\\nabla K(x)=0$). This gives $L^2=4\\pi A-\\kappa A^2+o(A^2)$; in the constant-curvature model it is exact (sympy: `K-cap L^2-(4piA-KA^2): 0`). Hence $I_A^2-\\frac{4\\pi A-\\kappa A^2}{4\\pi A-A^2}=o(A)$ as $A\\to0$, and the claim (tightness in the ratio sense, even with an $o(A)$ gap) is true.\n\n**Note for downstream (C17, other batch):** the tightness holds only to this order. $1-\\text{bound}=\\frac{(\\kappa-1)A}{4\\pi-A}$ (sympy `1-bound = -A*(kappa - 1)/(A - 4*pi)`) is of order $A$. It does NOT give the exponentially small closeness $1-f_T\\approx e^{-B(A)T}(\\kappa_0-1)A/4\\pi$ that l. 91-93 needs. Combining C04 with Prop. 3.1 as instantiated at l. 87-91 forces $\\kappa(T)\\le1$ for every $T>0$, i.e. instant roundness. So the failure is in Prop. 3.1/C12 or C17, not in C04.",
 ["checks/C03_caps.py", "checks/C05_C07_algebra.py"],
 {"restate": "lim_{A->0} I_A^2 / [(4piA - kappa A^2)/(4piA - A^2)] = 1 (indeed the difference is o(A)).",
  "attack": "no failure; the tightness is only weak",
  "proof_steps": "geodesic disk expansion at the max point OK",
  "hypothesis_ledger": "smoothness of g; max of K attained (compactness)",
  "cross_statement": "later used (C17) in a far stronger sense than proved here; the defect belongs to C17"},
 "prove", "Taylor-expand geodesic-disk length/area; o(A^2) error since grad K = 0 at the max."))

rv.append(R("C05", "NO_DEFECT_FOUND", False, 0.88, None, None, None, None,
 "$I_A^2=(\\inf L)^2/(\\inf\\bar L)^2$. By C02 with $\\kappa=1$ plus C03, $(\\inf\\bar L)^2=4\\pi A-A^2>0$ on $(0,4\\pi)$. By C02, $(\\inf L)^2\\ge 4\\pi A-\\kappa A^2$ (trivially if the RHS is negative, since $L\\ge0$). Dividing: $I_A^2-\\text{bound}=((\\inf L)^2-(4\\pi A-\\kappa A^2))/(4\\pi A-A^2)\\ge0$. As in C02, this requires the competing curves to bound simply connected regions.",
 ["checks/C05_C07_algebra.py"],
 {"restate": "A in (0,4pi) => I_A^2 >= (4piA - kappa A^2)/(4piA - A^2).",
  "attack": "A > 4pi/kappa: RHS negative, trivially true",
  "proof_steps": "inf of squares = square of inf (L >= 0) OK; division by a positive number OK",
  "hypothesis_ledger": "C02 hypotheses (simple closed curves); Levy isoperimetry on the round sphere",
  "cross_statement": "consistent with C02/C03"},
 "prove", "Real-number implication: divide L^2 >= 4piA - kappa A^2 by Lbar^2 = 4piA - A^2 > 0."))

rv.append(R("C06", "NO_DEFECT_FOUND", False, 0.93, None, None, None, None,
 "Area $=4\\pi$ (C01) and $\\int K=4\\pi$ give mean$(K)=1$. If $K\\le1$ everywhere, then $\\int(1-K)=0$ with a continuous nonnegative integrand forces $K\\equiv1$, i.e. the round (standard) metric. So non-round implies $\\max K>1$.",
 [],
 {"restate": "(S^2,g), Area 4pi, K not identically 1 => kappa > 1.",
  "attack": "none; needs continuity of K (smooth metric)",
  "proof_steps": "averaging argument OK",
  "hypothesis_ledger": "area 4pi, chi = 2, K continuous",
  "cross_statement": "consistent with C01"},
 "prove", "int (K-1) dV = 0 and K <= 1 => K = 1 by continuity."))

rv.append(R("C07", "NO_DEFECT_FOUND", False, 0.96, None, None, None, None,
 "$1-\\frac{4\\pi A-\\kappa A^2}{4\\pi A-A^2}=\\frac{(\\kappa-1)A}{4\\pi-A}>0$ for $\\kappa>1$ and $A\\in(0,4\\pi)$. sympy factor confirms; 20000 random instances: `C07 random violations: 0`.",
 ["checks/C05_C07_algebra.py"],
 {"restate": "kappa > 1, 0 < A < 4pi => (4piA - kappa A^2)/(4piA - A^2) < 1.",
  "attack": "boundaries A->0, A->4pi, kappa->1+: still strict",
  "proof_steps": "OK", "hypothesis_ledger": "kappa > 1 from C06", "cross_statement": "OK"},
 "prove", "div_lt_one with a positive denominator; nlinarith on (kappa-1)A^2 > 0."))

rv.append(R("C08", "COUNTEREXAMPLE", True, 0.93, "minor", "Counterexample", "Remark 2.2 (l. 47)",
 "\\(L = \\sqrt{4\\pi A - \\kappa A^2} = \\sqrt{4\\pi A - \\frac{\\kappa A^3}{4\\sqrt{\\pi}}} + o(A^2)\\)",
 "The correct expansion is $\\sqrt{4\\pi A-\\kappa A^2}=\\sqrt{4\\pi A}-\\frac{\\kappa A^{3/2}}{4\\sqrt\\pi}+O(A^{5/2})$. The paper puts the correction inside the square root: $\\sqrt{4\\pi A-\\frac{\\kappa A^3}{4\\sqrt\\pi}}=\\sqrt{4\\pi A}+O(A^{5/2})$. The difference is therefore $\\sim-\\frac{\\kappa}{4\\sqrt\\pi}A^{3/2}$, not $o(A^2)$. mpmath (kappa=1): `A=1e-8 (lhs-rhs)/A^2=-1410.474 (lhs-rhs)/A^1.5=-0.1410474` ($=-1/(4\\sqrt\\pi)$), so the ratio to $A^2$ diverges like $A^{-1/2}$. With the correct form, `(lhs-correct)/A^2=-2.8e-7` goes to 0. Same for kappa=2. The failure holds for every kappa > 0, so the stated expansion is false. Severity is minor because the paper says it does not use the remark.",
 ["checks/C08_expansion.py"],
 {"restate": "kappa > 0: sqrt(4piA - kappa A^2) - sqrt(4piA - kappa A^3/(4 sqrt pi)) = o(A^2) as A -> 0+.",
  "attack": "numeric: the ratio to A^2 blows up; the ratio to A^{3/2} tends to -kappa/(4 sqrt pi)",
  "proof_steps": "asserted only; WRONG",
  "hypothesis_ledger": "n/a",
  "cross_statement": "not used later (l. 47 'we only need the original version')"},
 "refute", "Witness kappa=1: (f(A)-g(A))/A^{3/2} -> -1/(4 sqrt pi) != 0, hence not o(A^2); in Lean refute IsLittleO via this limit.",
 cx="kappa = 1, A = 1e-8: difference ~ -1.41e-13 while A^2 = 1e-16 (ratio -1410, and it grows as A -> 0)."))

rv.append(R("C09", "PROOF_DEFECT", True, 0.7, "critical", "Misapplied result",
 "Theorem 2.3, display (2.5) (l. 53) and the transfer claim at l. 57",
 "\\frac{\\partial}{\\partial t}\\ln I_A^2 = \\frac{\\partial^2}{\\partial r^2}\\ln I_A^2 + \\frac{A^2 + (4\\pi - A)^2}{A(4\\pi - A)}[1-I_A^2]",
 "(1) $I_A(t)$ in (2.2) is an infimum over curves, so it is a function of $(A,t)$ only. The term $\\partial^2_r\\ln I_A^2$, with $r$ 'the normal direction of the curve $\\Lambda$', is not defined for it; it only makes sense as a second variation along a minimising curve.\n\n(2) The time derivative of an infimum over a time-dependent family need not exist. Hamilton's method (the maximum principle at a minimising curve) yields a one-sided differential **inequality** in the barrier/Dini sense, valid at a minimiser. It does not give an exact PDE in $(A,t)$ for every $A$. The paper states an equality, and at l. 57 asserts the normalized-flow version without proof.\n\n(3) Consistency check showing that (2.5) cannot be used the way Prop. 3.1 uses it. By C04/C05, $1-I_A^2=\\frac{(\\kappa(t)-1)A}{4\\pi}+o(A)$ as $A\\to0$. Then $\\partial_t\\ln I_A^2=O(A)\\to0$, while the reaction term $B(1-I_A^2)\\to\\kappa(t)-1>0$. So the second-order term must tend to $-(\\kappa-1)<0$: it is neither negligible nor of favourable sign. Treating (2.5) as a reaction equation with a maximum principle (C10/C12) leads to $\\kappa(T)\\le1$ for all $T>0$, which is false for any non-round initial metric.\n\nThe defect is in how a cited result is formulated and transferred; the decisive collapse is in C10/C12/C17.",
 ["checks/C05_C07_algebra.py"],
 {"restate": "For every A in (0,4pi) and t >= 0 under (2.1): d_t ln I_A^2 = d_r^2 ln I_A^2 + B(A)(1 - I_A^2).",
  "attack": "small-A asymptotics force the d_r^2 term -> -(kappa-1); an equality for an infimum is not differentiable in general",
  "proof_steps": "cited + 'easily verify' (l.57): GAP; equality vs inequality: WRONG as a statement of what the method yields; d_r of I_A: ill-defined",
  "hypothesis_ledger": "regularity of I_A in t and A never established; existence/regularity of a minimiser assumed",
  "cross_statement": "with C04 and the Prop 3.1 usage it gives kappa(T) <= 1 for all T > 0, inconsistent with non-round flows"},
 "unclear", "Not formalisable (no Ricci flow in Mathlib); at most a cited axiom, and then as a barrier-sense inequality at minimisers.",
 alt=["Equality for the profile in (A,t), with d_r read as a derivative in A: unproved, and its use in Prop 3.1 needs the second-order term, which has no controlled sign.",
      "Barrier-sense inequality at a minimising curve (Hamilton's form): plausible but weaker than stated."]))

json.dump({"reviews": rv}, open(os.path.join(AUD, "audit", "adversary_A.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("ok", len(rv))
