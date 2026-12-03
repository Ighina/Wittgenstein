import json, os
AUD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def R(cid, conf, ev, checks, passes, hint, note, alts=None):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False,
            "confidence": conf, "severity": None, "category": None, "defect_location": None,
            "exact_quote": None, "evidence": ev, "missing_hypothesis": None,
            "stated_elsewhere": None, "counterexample": None, "checks": checks,
            "passes": passes, "alternate_readings": alts or [], "prover_hint": hint,
            "prover_note": note, "new_claim_suggested": None}


br = "checks/C18_branching.py"
red = "checks/C23_reduction.py"
revs = [
    R("C17", 0.9,
      "Degree-1 part of $H^\\bullet(V_a)\\otimes H^\\bullet(V_b)$ is $H^0(V_a)\\otimes H^1(V_b)\\oplus H^1(V_a)\\otimes H^0(V_b)$; by Eichler-Shimura $H^0(V_\\ell)\\neq0$ iff $\\ell=0$ and $H^1(V_\\ell)\\neq0$ iff $\\ell>0$ even (it always contains $\\mathbb Q(-1-\\ell)$). So $H^1(U_{a,b})\\neq0$ iff one index is 0 and the other $>0$ even, i.e. $U_{a,0}$ (unordered pair). For $U_a^\\pm$ the degree-1 part of $\\mathrm{Sym}^2$ / $\\wedge^2$ is $H^0(V_a)\\otimes H^1(V_a)$, which needs $a=0$ and $a>0$ at once: zero.",
      [],
      {"restate": "H^1(A_{1,1},U) != 0 for an irreducible summand U in {U_{a,b}, U_a^+-} iff U = U_{a,0}, a>0 even.",
       "attack": "a=0, odd a, U_a^+- for all a: H^1=0; U_{a,0}, a even >0, contains Q(-1-a).",
       "proof_steps": "Kunneth degree bookkeeping OK; Sym^2/wedge^2 degree 1 OK",
       "hypothesis_ledger": "uses only C15/C16 as stated",
       "hypothesis_ledger_note": None,
       "cross_statement": "consistent with C20 (H^1 = H^1(U_{a-b,0})(-b))."},
      "prove", "Degree-1 component of graded tensor/Sym^2/wedge^2 of the Eichler-Shimura groups."),
    R("C18", 0.88,
      "Independent check. (i) Weyl-character branching $Sp_4\\to SL_2\\times SL_2$ for all $0\\le b\\le a\\le 12$: multiplicity of $V_0\\boxtimes V_0$ is 1 iff $a=b$ (else 0), and the only $V_c\\boxtimes V_0$ with $c>0$ is $c=a-b$, multiplicity 1. Output: `checked a<=12; mismatches: 0`; `V_{1,1} branching: {(1, 1): 1, (0, 0): 1}`. (ii) $\\Sigma_2$-sign of the invariant: via $Sp_4\\cong Spin_5$, $V_{b,b}$ is the degree-$b$ harmonic rep of $SO(5)$ and the swap acts as $x_5\\mapsto -x_5$ times a reflection of $\\mathbb R^4$ (on $\\wedge^2_0$ it is $-1$ on $\\omega_1-\\omega_2$); the $O(4)$-zonal harmonic has parity $(-1)^b$, so the trivial summand is $U_0^+$ iff $b$ even (by hand: $b=1$ gives $\\omega_1-\\omega_2$, anti-invariant, so $U_0^-$; $b=2$ invariant). Twist: weight $a+b=(a-b)+2k$ gives $k=b$.",
      [br],
      {"restate": "V_{a,b}|A_{1,1} contains exactly one U_{c,0}, c>0, namely c=a-b with twist (-b) (none if a=b); contains U_0^+ iff a=b even.",
       "attack": "computed branching for a<=12; Sigma_2 sign at b=1,2",
       "proof_steps": "citation [Pet13 Prop 3.4]; reproduced independently",
       "hypothesis_ledger": "a>=b>=0",
       "cross_statement": "feeds C19, C20 consistently"},
      "unclear", "Branching not in Mathlib; reproduced by Weyl character and SO(5) > O(4) Gelfand-Tsetlin."),
    R("C19", 0.88,
      "From C18 the restriction contains $U_0^+(-b)$ exactly once iff $a=b$ even, and $H^0(U)\\neq0$ only for $U=U_0^+$ ($U_{c,d}$ with $(c,d)\\neq(0,0)$: $H^0=0$; $U_0^-$: $\\wedge^2\\mathbb Q=0$; $U_a^+$, $a>0$: $H^0=0$). Hence $H^0=\\mathbb Q(-b)$, one-dimensional. Holds also at $\\lambda=0$. Odd $a=b$ gives $U_0^-$, so $H^0=0$, matching the statement.",
      [br],
      {"restate": "lambda=(a,b) even: H^0(A_{1,1},V_lambda)=Q(-b) if a=b even, else 0.",
       "attack": "(0,0), (1,1), (2,2): correct",
       "proof_steps": "OK (via C18)",
       "hypothesis_ledger": "lambda even only excludes odd cases; harmless",
       "cross_statement": "Q(-b)(-1)=Q(-1-b) matches the target twist in C21"},
      "prove", "Multiplicity-one trivial summand U_0^+(-b) from the branching formula."),
    R("C20", 0.9,
      "For $a>b$ with $\\lambda$ even, $a-b$ is even and $>0$, so by C17/C18 the only $H^1$ contribution is $H^1(U_{a-b,0})(-b)=(S_{a-b+2}\\oplus\\mathbb Q(-1-(a-b)))(-b)=S_{a-b+2}(-b)\\oplus\\mathbb Q(-1-a)$; for $a=b$ there is no $U_{c,0}$ with $c>0$, so $H^1=0$. Twist identity $-1-(a-b)-b=-1-a$ asserted in the script.",
      [br, red],
      {"restate": "lambda even: H^1(A_{1,1},V_lambda)=S_{a-b+2}(-b)+Q(-1-a) if a>b, 0 if a=b.",
       "attack": "a=b; a-b=2 (S_4=0, Eisenstein part only); lambda=0",
       "proof_steps": "parity OK, twist OK",
       "hypothesis_ledger": "lambda even needed for a-b even: used",
       "cross_statement": "consistent with 3.9: H^1(A_{1,1})(-1)=S_{a-b+2}(-1-b)+Q(-2-a)"},
      "prove", "a+b even and a>b imply a-b even positive; -1-(a-b)-b = -1-a."),
    R("C21", 0.7,
      "Citation of [Pet15, Thm 2.1]; not recomputable. Internal checks: $\\mathbb Q(-1-b)$ has weight $2b+2=|\\lambda|+2$, the lowest weight allowed in $H^2$, and equals the twist of the Gysin source $H^0(A_{1,1},V_\\lambda)(-1)=\\mathbb Q(-1-b)$, so the comparison in 3.7 is coherent. Boundary: at $\\lambda=(0,0)$ (even, $a=b\\equiv0$) the formula gives $\\mathbb Q(-1)^{\\oplus s_4}=0$, while $H^2(A_2,\\mathbb Q)=\\mathbb Q(-1)$. The section set-up (3.2, 'for λ ≠ 0') and Petersen's theorem exclude $\\lambda=0$, so this is a hypothesis stated elsewhere, not an error; Theorem 3.8 remains true at $\\lambda=0$.",
      [red],
      {"restate": "lambda even, lambda != 0: H^2(A_2,V_lambda)=Q(-1-b)^{s_{a+b+4}} if a=b even, else 0.",
       "attack": "lambda=0 fails literally (excluded by the 3.2 set-up); weights and twist consistent",
       "proof_steps": "citation only",
       "hypothesis_ledger": "lambda != 0 implicit (3.2)",
       "cross_statement": "twist matches C19 shifted by (-1)"},
      "unclear", "Citation of Petersen 2015; if formalised, add lambda != 0 as hypothesis.",
      alts=["Literal reading including lambda=0: false (H^2(A_2,Q)=Q(-1)); section reading lambda != 0 (3.2): consistent with [Pet15]."]),
    R("C22", 0.8,
      "Domain nonzero iff $a=b$ even (C19); target nonzero iff $a=b$ even and $s_{a+b+4}>0$ (C21); so 'possibility of a nonzero Gysin map precisely when ...' follows. The domain $\\mathbb Q(-1-b)$ is 1-dimensional, so nonzero is equivalent to injective. Outline: $A_1\\times A_1$ is connected and the Satake compactification is normal, so $j'_*\\mathbb Q=\\mathbb Q$ and $H^0\\to(R^0j'_*\\mathbb Q)_\\xi$ is an isomorphism; by commutativity, nonvanishing of the stalk map gives nonvanishing of the global map. The stalk nonvanishing (Harder's formula) is cited to [Pet16, Section 5] and not reproduced; no defect visible.",
      [],
      {"restate": "Gysin H^0(A_{1,1},V_lambda)(-1) -> H^2(A_2,V_lambda) is nonzero iff a=b even and s_{a+b+4}>0.",
       "attack": "a=b odd (domain 0), s=0 (target 0)",
       "proof_steps": "comparison OK; left vertical iso OK; stalk nonvanishing cited (external GAP)",
       "hypothesis_ledger": "lambda != 0 implicit",
       "cross_statement": "consistent with C19, C21"},
      "unclear", "Comparison part is trivial; nonvanishing is a citation to Petersen 2016."),
    R("C23", 0.85,
      "Gysin LES: $0\\to H^1(A_2,V_\\lambda)\\to H^1(M_2,V_\\lambda)\\to H^0(A_{1,1},V_\\lambda)(-1)\\to H^2(A_2,V_\\lambda)$. With $H^1(A_2,V_\\lambda)=0$ for $\\lambda\\neq0$ ([Pet15]: $H^k$ vanishes outside $k\\in\\{2,3,4\\}$; implicit in 3.2 'only need to consider two Gysin homomorphisms'), $H^1(M_2)=\\ker(\\text{Gysin})$, nonzero iff $a=b$ even and $s_{2b+4}=0$. Script over all even $\\lambda\\neq0$, $a<400$: `[(2, 2, 'Q(-3)')]` only ($s_8=0$; for even $b\\ge4$, $2b+4\\ge12$ and $\\neq14$, so $s>0$). Twist $-1-b=-3$. Odd $\\lambda$: $-1$ acts by $-1$, so cohomology vanishes; $\\lambda=0$: $H^1(M_2,\\mathbb Q)=0$. So 'otherwise 0' holds for every $\\lambda$.",
      [red],
      {"restate": "H^1(M_2,V_lambda) = Q(-3) if lambda=(2,2), else 0.",
       "attack": "lambda=0, odd lambda, all even lambda with a<400",
       "proof_steps": "LES OK; H^1(A_2)=0 GAP (implicitly cited, true); case reduction OK",
       "hypothesis_ledger": "needs H^1(A_2,V_lambda)=0 and the [Pet16] nonvanishing",
       "cross_statement": "consistent with C19, C21, C22"},
      "prove", "Core: a=b even, b>0, s_{2b+4}=0 iff b=2, using s_k=0 iff k<12 or k=14 (even k)."),
]
for r in revs:
    r["passes"].pop("hypothesis_ledger_note", None)
with open(os.path.join(AUD, "audit", "adversary_C.json"), "w", encoding="utf-8") as f:
    json.dump({"reviews": revs}, f, ensure_ascii=False, indent=1)
print("ok", len(revs))
