import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "audit", "adversary_C.json")
R = []


def rv(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, severity=None, category=None,
                defect_location=None, exact_quote=None, missing_hypothesis=None,
                stated_elsewhere=None, counterexample=None, alternate_readings=[],
                new_claim_suggested=None)
    base.update(k)
    R.append(base)


rv(claim_id="C16", confidence=0.62,
   evidence=("Hypotheses satisfiable: checks/C16_sequence.py with $\\varphi_k(\\zeta)=S(r_k\\zeta)-e^{-1}$, "
             "$S(u)=\\exp(-(1+u)/(1-u))$, $r_k\\uparrow 1$: $\\varphi_k(0)=0$, $\\sup|\\varphi_k|\\le 1.37$, "
             "$\\varphi_k\\to\\varphi_\\infty$ on $\\partial\\mathbb D\\setminus\\{1\\}$ (errors 8e-6, 2e-4, 5e-3 at "
             "$\\theta=0.5,0.1,0.02$, $k=10^6$), boundary values of $\\varphi_\\infty$ oscillate near 1. "
             "$(0,0,1/k)=\\Phi_k(0)\\in DH(X)$ and tends to $(0,0,0)$. The $z_3=0$ argument is correct: $\\alpha$ is a "
             "finite Blaschke product, $\\beta=\\varphi_\\infty\\circ\\alpha$ off $\\alpha^{-1}(1)$, and $\\alpha$ is a "
             "local diffeomorphism on the circle, so $\\beta$ inherits the discontinuity. "
             "Presentation issue, not counted: (5) read literally has no points with $z_3=0$, so it is not closed and "
             "hence not compact, which conflicts with 'Given a compact set X'. The proof itself discusses $z_3=0$ discs "
             "and uses $\\beta(\\zeta)=\\varphi_\\infty(\\alpha(\\zeta))$, so X is meant to be the closure of (5). "
             "Under that reading X is compact because $\\varphi_k$ is uniformly bounded, and the example holds. "
             "Two small gaps, both fillable by the construction: (i) the closure fibre over $z_1\\ne 1$ is the single "
             "point $\\varphi_\\infty(z_1)$ only if the convergence is locally uniform on "
             "$\\overline{\\mathbb D}\\setminus\\{1\\}$, not merely pointwise; (ii) 'continuous except at 1' has to "
             "mean that $\\varphi_\\infty|_{\\partial\\mathbb D\\setminus\\{1\\}}$ has no continuous extension to 1. "
             "A removable jump would not give a contradiction, because the closure fibre over 1 contains the "
             "one-sided limit."),
   checks=["checks/C16_sequence.py"],
   passes={"restate": "For X = closure of the union over k of {(z1, phi_k(z1), 1/k): |z1|=1}, which is compact: "
                      "DH(X) contains (0,0,1/k) for every k but not (0,0,0), so DH(X) is not closed.",
           "attack": "Built a sequence satisfying the hypotheses. The only literal failure is that (5) is not "
                     "compact.",
           "proof_steps": "z3 constant on attached discs OK; Phi_k attached OK; slice z3=1/k equals Phi_k(D) OK "
                          "(alpha is Blaschke, beta = phi_k o alpha by max principle); (0,0,1/k) in DH OK; z3=0: "
                          "alpha Blaschke OK; beta = phi_inf o alpha GAP (needs locally uniform convergence for the "
                          "closure fibre); discontinuity contradiction GAP (needs a non-removable discontinuity at 1); "
                          "closure argument OK",
           "hypothesis_ledger": "phi_k(0)=0 is used for (0,0,1/k); uniform boundedness gives compactness of the "
                                "closure; the discontinuity at 1 gives the contradiction; extension past the circle "
                                "is used in the slice argument (convenience only)",
           "cross_statement": "Consistent with the remark before Lemma 3.8 and with Lemma 3.8 (SADH_q(X) is compact, "
                               "DH(X) need not be)."},
   alternate_readings=["literal (5): X is not compact, so the example does not illustrate 'compact X'",
                       "closure of (5) (intended, matches the z3=0 discussion): the example is correct"],
   prover_hint="unclear",
   prover_note="Not formalisable as stated: phi_k is unspecified and the Blaschke characterisation is not in "
               "Mathlib. If attempted, take X = closure of (5) and assume locally uniform convergence.")

rv(claim_id="C17", confidence=0.88,
   evidence=("checks/C17_levi.py: the complex Hessian of "
             "$\\rho=\\varepsilon(|z_1|^2+|z_2|^2)+|z_1|^4-|z_2|^4$ is "
             "$\\mathrm{diag}(\\varepsilon+4|z_1|^2,\\ \\varepsilon-4|z_2|^2)$, which is $\\varepsilon I$ at 0. It is "
             "positive definite for every $\\varepsilon>0$, so $M_\\varepsilon$ is strictly pseudoconvex at 0. "
             "For $\\varepsilon=0$, the affine discs $(a,r\\zeta,w_0)$ with $\\operatorname{Im}w_0=|a|^4-r^4$ are "
             "attached (residual ~1e-18). They fill $\\{\\operatorname{Im}w<|z_1|^4-|z_2|^4\\}$ near 0 and shrink as "
             "$r\\to0$. The symmetric family $(r\\zeta,b,w_0)$ fills the other side."),
   checks=["checks/C17_levi.py"],
   passes={"restate": "Levi form of M_eps at 0 is eps*I > 0; for eps=0, affine discs fill a neighbourhood of 0 "
                      "and shrink to 0.",
           "attack": "Checked the sign of the Levi form and the attachment of the affine discs.",
           "proof_steps": "Levi computation OK; affine discs OK; 'strictly pseudoconvex implies attached discs lie "
                          "on one side' is standard, OK",
           "hypothesis_ledger": "eps>0 is used for definiteness",
           "cross_statement": "none"},
   prover_hint="prove",
   prover_note="Compute the complex Hessian of rho at 0 and show it equals eps*I, which is positive definite.")

rv(claim_id="C18", confidence=0.9,
   evidence=("checks/C18_C19_C20.py: the tangent vectors are $V_x=\\partial_xP$ and $V_y=\\partial_yP$. The first "
             "coordinates are $1$ and $i$, so complex dependence forces $V_y=iV_x$. Then $V_y-iV_x$ has second "
             "coordinate $2y-2ix$, which vanishes only at $x=y=0$. So M is totally real away from 0. At 0 the "
             "third coordinate is $-if(0)=0$ because $f(0)=0$, so $T_0M$ is a complex line, which is the CR "
             "singularity. M is a smooth graph over $\\mathbb C$, so it has real dimension 2. The hypothesis "
             "$f(0)=0$ is stated and is needed for the CR singularity."),
   checks=["checks/C18_C19_C20.py"],
   passes={"restate": "M = graph z -> (|z|^2, |z|^2 + f(|z|^2) Re z), a 2-dimensional submanifold; T_zM is a "
                      "complex line iff z=0.",
           "attack": "z=0 with f(0)!=0 (excluded by the hypothesis); points with f(|z|^2)=0 (still totally real "
                     "because of the w1 coordinate).",
           "proof_steps": "no proof given; direct computation OK",
           "hypothesis_ledger": "f(0)=0 is used for the CR singularity at 0",
           "cross_statement": "Consistent with C20."},
   prover_hint="prove",
   prover_note="Show that V_y - i V_x has second coordinate 2y - 2ix, which is zero iff z=0, and that at 0 the "
               "vectors are (1,0,0) and (i,0,0).")

rv(claim_id="C19", confidence=0.95,
   evidence=("checks/C18_C19_C20.py: the maximum residual of $\\varphi_n(\\partial\\mathbb D)\\subset M$ over "
             "$n\\le 29$ is 3.3e-16, using $f(t)=e^{-1/t^2}\\sin(\\pi/t)$, whose zeros are exactly at $t=1/n$ and "
             "$0$. Exactly: $|\\zeta/\\sqrt n|^2=1/n$ and $f(1/n)=0$."),
   checks=["checks/C18_C19_C20.py"],
   passes={"restate": "For |zeta|=1, (zeta/sqrt n, 1/n, 1/n) satisfies w1=|z|^2 and w2=|z|^2+f(|z|^2)Re z.",
           "attack": "Scaling 1/sqrt n vs 1/n: correct.",
           "proof_steps": "substitution OK", "hypothesis_ledger": "f(1/n)=0", "cross_statement": "none"},
   prover_hint="prove",
   prover_note="Direct substitution: norm of zeta/sqrt n squared = 1/n, then f(1/n)=0 and simp.")

rv(claim_id="C20", confidence=0.8,
   evidence=("Every step checks out. $w_1,w_2$ are real on $\\partial\\mathbb D$, hence constant. $|z|^2=c$ on "
             "the circle. If z is nonconstant then $\\operatorname{Re}z$ is nonconstant on the circle (otherwise "
             "the harmonic function Re z is constant, so z is constant). $f(c)\\operatorname{Re}z$ is constant, so "
             "$f(c)=0$, so $c\\in\\{0\\}\\cup\\{1/n\\}$, and $c=0$ forces z constant. Hence $z=B/\\sqrt n$ with B a "
             "finite Blaschke product, and $w_1=w_2=1/n$. Literally 'only the discs (7)' is true only up to "
             "reparametrisation. checks/C18_C19_C20.py shows that the degree-3 disc "
             "$(B(\\zeta)/\\sqrt3,1/3,1/3)$ is also attached (residual 3.9e-16) but has the same image as "
             "$\\varphi_3$. All the paper's uses are about images (DH(M), no continuous shrinking), so this is "
             "not a finding."),
   checks=["checks/C18_C19_C20.py"],
   passes={"restate": "Every nonconstant attached disc has image phi_n(D) for some n.",
           "attack": "Blaschke reparametrisations (same image); c=0 (gives a constant disc).",
           "proof_steps": "w real implies constant OK; |z| constant OK; Re z nonconstant OK; f(c)=0 OK; c=1/n OK",
           "hypothesis_ledger": "zero set of f = {0} u {1/n}, used",
           "cross_statement": "Consistent with C19 and C18."},
   alternate_readings=["discs as maps: false (z = B/sqrt n for any finite Blaschke product B)",
                       "discs up to reparametrisation or image: true"],
   prover_hint="unclear",
   prover_note="Prove the image-level version: w1 and w2 are constant (real-valued boundary values) and f(c)=0. "
               "The map-level version is refuted by z = zeta^2/sqrt n.")

rv(claim_id="C21", confidence=0.75,
   evidence=("The same argument as C20 applies with the zero set $Z(f)$ finite. Nonconstant attached discs need "
             "$c\\in Z(f)\\cap(0,\\infty)$, which is finite, so there are finitely many images "
             "$\\{|z|=\\sqrt c\\}\\times\\{(c,c)\\}$. M is a real-analytic graph over $\\mathbb C\\cong\\mathbb R^2$, "
             "so it has the topology of a ball. As with C20, 'finitely many attached discs' must be read as "
             "nonconstant discs up to reparametrisation, since constant discs and Blaschke reparametrisations are "
             "infinitely many. Note that if $f(0)\\ne0$, M is totally real at 0 (see C18). The example does not "
             "claim a CR singularity, so that is not a defect."),
   checks=["checks/C18_C19_C20.py"],
   passes={"restate": "With f real-analytic with finitely many zeros, M is real-analytic, homeomorphic to R^2, "
                      "and has finitely many nonconstant attached disc images.",
           "attack": "Constant discs, reparametrisations, f(0)!=0.",
           "proof_steps": "inherits C20 OK",
           "hypothesis_ledger": "finiteness of Z(f)",
           "cross_statement": "Relies on the C20 argument, which uses only continuity of f."},
   alternate_readings=["literal count of maps: false", "nonconstant up to reparametrisation: true"],
   prover_hint="unclear",
   prover_note="Image-level version follows from the C20 argument with Z(f) finite; the literal count is false.")

with open(OUT, "w", encoding="utf-8") as fh:
    json.dump({"reviews": R}, fh, ensure_ascii=False, indent=1)
print("ok", len(R), os.path.abspath(OUT))
