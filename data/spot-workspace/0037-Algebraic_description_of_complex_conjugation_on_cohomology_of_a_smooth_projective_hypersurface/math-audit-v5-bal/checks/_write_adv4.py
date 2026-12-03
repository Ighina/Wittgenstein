import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
P = open(os.path.join(os.path.dirname(AUD), 'paper.md'), encoding='utf-8').read()
q24 = r"Let us choose any polynomial \( y^{n-1-i} g_{j_i}(x) \in A_{cX} \) such that \( f_{j_i}(x) \cdot g_{j_i}(x) \) does not belong to the Jacobian ideal \( \mathrm{Jac}(G) \)."
q25 = r"amounts to finding \(h_{j_i}(x)\) such that \(R(y^i f_{j_i}, y^{n-1-i}h_{j_i}) = U_{k,\gamma}\)"
for q in (q24, q25):
    assert q in P, q

out24 = (
    "Fermat quartic $G=x_0^4+x_1^4+x_2^4$ ($n=2$, $m=0$, $e=4$, genus 3), $U_k=f=x_0$ ($i=0$). Script output:\n"
    "```\n|I_0| = dim Jac-ring deg 1 = 3\nr_{f g1} = 1/1728  r_{f g2} = 1/1728\n"
    "g2-g1 mod Jac(G) = x0**2*x1**2*x2\n(f~1 - f~2)/C mod Jac(G) = -1728*x0**2*x1**2*x2\n"
    "functional row [0, 0, 1/1728] kernel dim 2\n```\n"
    "With $g_1=x_0x_1^2x_2^2$ and $g_2=g_1+x_0^2x_1^2x_2$, both satisfy the hypothesis ($fg\\notin\\mathrm{Jac}(G)$, "
    "$r_{fg_1}=r_{fg_2}=1/1728$). (2.10) gives $\\tilde f^{(1)}-\\tilde f^{(2)}=-1728\\,C\\,x_0^2x_1^2x_2$ with "
    "$C=b_{0,1}U_{k,\\gamma}/((2\\pi i)e(e-1)^2)$. $U_{k,\\gamma}=\\int_X\\omega\\wedge\\bar\\omega\\neq0$ for the nonzero "
    "holomorphic form $\\omega=\\varphi_C(x_0)$ (Hodge-Riemann), so $C\\neq0$. The weight-1 part of "
    "$\\mathrm{Jac}(S)\\cap A_{c_X}$ is $y\\,\\mathrm{Jac}(G)$ (because $G\\in\\mathrm{Jac}(G)$ by Euler), so "
    "$[y\\tilde f^{(1)}]\\neq[y\\tilde f^{(2)}]$. Since $\\varphi_C$ is injective, the two choices give different classes, "
    "and both cannot equal $\\overline{\\varphi_C(U_k)}$. The theorem therefore fails whenever $|I_i|\\ge2$. "
    "The root cause is proof step C25: one scalar condition cannot determine a vector in the "
    "$|I_i|$-dimensional space $H_0^{i,n-1-i}$.")

reviews = [
 {"claim_id": "C24", "outcome": "COUNTEREXAMPLE", "error_detected": True, "confidence": 0.9, "severity": "critical",
  "category": "Counterexample",
  "defect_location": "Theorem 2.3 statement ('choose any polynomial') and its proof's final step (l. 472)",
  "exact_quote": q24, "evidence": out24, "missing_hypothesis": None, "stated_elsewhere": None,
  "counterexample": "Fermat quartic curve x0^4+x1^4+x2^4 (n=2, e=4), U_k=x0, g1=x0x1^2x2^2, g2=g1+x0^2x1^2x2: both admissible, same r_{fg}, different classes [y f~].",
  "checks": ["checks/C24_fermat_quartic_nonuniqueness.py"],
  "passes": {
   "restate": "For n=2m+2, U_k=y^i f, and any g with fg notin Jac(G): conj phi_C([y^i f]) = phi_C([y^{n-1-i} f~]) with f~ = (b U_{k,gamma}/(r_{fg}(2 pi i)^{n-1} e (e-1)^n)) g. The OCR lost the overline on the LHS (l. 312); it is read as the conjugate.",
   "attack": "|I_i|=1 (e.g. Example 2.4, elliptic curves): the statement holds. |I_i|>=2 (plane quartic, |I_0|=3): it fails, because two admissible g give non-proportional f~ and the class depends on g.",
   "proof_steps": "periods/diagram (C26) OK; Lemma 2.5 (C27) taken as cited; 'amounts to finding h with R(...)=U_{k,gamma}' WRONG for |I_i|>=2 (one linear equation on an |I_i|-dim space); 'clearly f~ satisfies' OK (f~ is a solution, not the unique one)",
   "hypothesis_ledger": "fg notin Jac(G) is used only to make r_{fg} nonzero. Determining the class needs the pairings with every U_l of the same weight (the off-diagonal entries of P_X Q conj(P_X)^T), and the proof never uses them.",
   "cross_statement": "Corollary 2.7 uses f~_{j_i} for every j_i in I_i, so it inherits the defect. Example 2.4 has |I_i|=1 and is consistent."},
  "alternate_readings": ["Reading the conclusion as only 'f~ solves R(y^i f, y^{n-1-i}h)=U_{k,gamma}' makes it true, but then it no longer says conj phi_C(U_k)=phi_C(...). Under the literal reading (equality of classes) it fails for |I_i|>=2."],
  "prover_hint": "refute",
  "prover_note": "Linear model W=Fin d->C, d>=2, l nonzero, c nonzero: take g1 with l(g1) nonzero and k in ker l, k nonzero; then (c/l(g1))g1 differs from (c/l(g1+k))(g1+k).",
  "new_claim_suggested": None},
 {"claim_id": "C25", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.88, "severity": "critical",
  "category": "Invalid inference", "defect_location": "proof of Theorem 2.3, last paragraph (l. 472)",
  "exact_quote": q25,
  "evidence": ("$\\overline{\\varphi_C(U_k)}\\in H_0^{i,n-1-i}$, a space of dimension $|I_i|$. The proof imposes a single scalar condition, "
               "$\\mathcal C(\\varphi_C(U_k),\\varphi_C(y^{n-1-i}h))=U_{k,\\gamma}$, i.e. $\\ell(h)=c$ with "
               "$\\ell(h)=b(2\\pi i)^{n-1}e(e-1)^n r_{fh}$. For $|I_i|\\ge2$ its solution set is an affine hyperplane, not a point. "
               "On the Fermat quartic (script) the functional $h\\mapsto r_{x_0h}$ on the 3-dim degree-5 Jacobian-ring piece has a "
               "2-dim kernel, and two different $\\tilde f$ both satisfy $r_{f\\tilde f}=1$. Determining the class requires "
               "$\\mathcal C(\\varphi_C(U_l),\\overline{\\varphi_C(U_k)})=(P_XQ\\overline{P_X}^T)_{lk}$ for every $U_l$ of weight $i$. "
               "These off-diagonal entries are ignored."),
  "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": "see C24 (Fermat quartic, |I_0|=3)",
  "checks": ["checks/C24_fermat_quartic_nonuniqueness.py"],
  "passes": {"restate": "Claim: conj phi_C(U_k)=phi_C([y^{n-1-i}h]) iff R(y^i f, y^{n-1-i}h)=U_{k,gamma}.",
             "attack": "The <= direction fails when dim >= 2.",
             "proof_steps": "=> OK (from C26 and C27); <= WRONG unless |I_i|=1",
             "hypothesis_ledger": "needs |I_i|=1, which is never stated",
             "cross_statement": "The odd case (section 2.4) claims the 'same argument', so it has the same gap."},
  "alternate_readings": [], "prover_hint": "refute",
  "prover_note": "A nonzero functional on Fin d->C with d>=2 has a nonzero kernel, so l(h)=c has two distinct solutions.",
  "new_claim_suggested": None},
 {"claim_id": "C26", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.8, "severity": None,
  "category": None, "defect_location": None, "exact_quote": None,
  "evidence": ("Let $p_i=\\int_{\\gamma_i}\\omega$. With dual basis $\\gamma_i^*$ and PD classes $\\eta_\\gamma$, "
               "$\\gamma_i^*=\\sum_k(Q^{-1})_{ik}\\eta_{\\gamma_k}$, so $\\int\\gamma_i^*\\wedge\\gamma_j^*=(Q^{-T})_{ij}$. "
               "For the standard symplectic $Q$, $Q^{-T}=Q$ (script, g=1..4), hence $\\int\\omega\\wedge\\eta=p^TQq$. This is the "
               "Riemann bilinear relation and it matches Definition 2.2."),
  "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": ["checks/C31_C29_constants.py"],
  "passes": {"restate": "int_X w^w' = sum p_i Q_ij p'_j for periods in a canonical basis",
             "attack": "Q vs Q^{-1}: they agree up to transpose for the standard symplectic Q",
             "proof_steps": "OK", "hypothesis_ledger": "canonical basis (l. 180)",
             "cross_statement": "In the odd case P has det +-e, so P^{-T} != P and the 'same argument' would need P^{-1}. That is outside this batch and only noted."},
  "alternate_readings": [], "prover_hint": "prove", "prover_note": "Matrix identity Q^{-T}=Q for Q=[[0,I],[-I,0]].",
  "new_claim_suggested": None},
 {"claim_id": "C27", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.65, "severity": None,
  "category": None, "defect_location": None, "exact_quote": None,
  "evidence": ("The chain (2.17)->(2.14)->(2.15)->(2.16) is internally consistent. Its scalar steps check symbolically (script): "
               "$c_{ij}(-1)^{i+j}i!j!=b_{ij}e$ and $\\frac{be}{2\\pi i}(2\\pi i)^n(e-1)^nr=b(2\\pi i)^{n-1}e(e-1)^nr$. "
               "The $(-1)^ii!$ normalisation matches the Griffiths map (l. 148). The diagram itself was lost in OCR, and "
               "the constants rest on cited [1, Thm 3] and [6] (C28, C30)."),
  "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": ["checks/C31_C29_constants.py"],
  "passes": {"restate": "C(phi_C a, phi_C b) = R(a,b)",
             "attack": "R vanishes off i+j=n-1, consistent with Hodge types. It is well defined on the quotient because the weight-i part of Jac(S) is y^i Jac(G).",
             "proof_steps": "(2.17) cited; (2.14) cited; (2.15) OK; (2.16) OK", "hypothesis_ledger": "e>1",
             "cross_statement": "consistent with C28-C31"},
  "alternate_readings": [], "prover_hint": "unclear", "prover_note": "Only the arithmetic chain can be formalised. The constants are cited.",
  "new_claim_suggested": None},
 {"claim_id": "C28", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.55, "severity": None,
  "category": None, "defect_location": None, "exact_quote": None,
  "evidence": ("This is a cited result ([1, Thm 3], [6]). The exact sign exponent and the factor $e$ in $c_{ij}$ cannot be checked from the manuscript. "
               "$\\mathrm{Res}_0\\{h/\\prod G_i\\}=(e-1)^{n+1}r_h$ agrees with the standard fact that the residue of the Jacobian (the Hessian $D$) "
               "over $\\prod G_i$ equals $\\prod\\deg G_i=(e-1)^{n+1}$, so $r_D=1$ is consistent. The paper uses it consistently."),
  "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": [],
  "passes": {"restate": "delta(res . res) = c_ij AB Omega / prod G_i; Res_0 formula; integral formula",
             "attack": "Res_0(D/prod G_i) = (e-1)^{n+1} matches the degree count", "proof_steps": "cited",
             "hypothesis_ledger": "i+j=n-1, degrees as stated", "cross_statement": "used consistently in C27 and C29"},
  "alternate_readings": [], "prover_hint": "unclear", "prover_note": "Citation check only.", "new_claim_suggested": None},
 {"claim_id": "C29", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.92, "severity": None,
  "category": None, "defect_location": None, "exact_quote": None,
  "evidence": "$\\frac{(2\\pi i)^n}{e-1}(e-1)^{n+1}r_h-(2\\pi i)^n(e-1)^nr_h=0$ (sympy). The division needs $e\\neq1$, which the standing assumption $e>1$ (l. 178) gives.",
  "missing_hypothesis": None, "stated_elsewhere": "e>1, l. 178", "counterexample": None, "checks": ["checks/C31_C29_constants.py"],
  "passes": {"restate": "substitute l. 378 into l. 392", "attack": "e=1 is excluded", "proof_steps": "OK",
             "hypothesis_ledger": "e>1 used for the division", "cross_statement": "consistent with the final (2.16) line"},
  "alternate_readings": [], "prover_hint": "prove", "prover_note": "field_simp with e-1 != 0, then ring.", "new_claim_suggested": None},
 {"claim_id": "C30", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.6, "severity": None,
  "category": None, "defect_location": None, "exact_quote": None,
  "evidence": ("'$m(\\mu)$' and '$m!$' are OCR for $\\eta_!$. Being built from two Poincare dualities and $\\eta_*$, the Gysin map preserves integrals of "
               "top classes: $\\int_X\\mu=\\int_{\\mathbb P^n}\\eta_!\\mu$. The relation $\\delta=2\\pi i\\,\\eta_!$ matches the residue normalisation "
               "$\\int_\\gamma\\mathrm{res}\\,\\omega=\\frac1{2\\pi i}\\int_{T\\gamma}\\omega$ (l. 135) up to a sign convention cited from [6, Prop 11.4]. "
               "There is no concrete defect."),
  "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": [],
  "passes": {"restate": "int_X mu = (2 pi i)^{-1} int delta(mu) for mu in H^{2n-2}(X)",
             "attack": "degrees: k=2n makes H^{2n-2}(X) the top class, consistent", "proof_steps": "GAP (cited normalisation)",
             "hypothesis_ledger": "-", "cross_statement": "consistent with the 2 pi i on l. 135"},
  "alternate_readings": ["the OCR 'm' stands for eta_!"], "prover_hint": "unclear",
  "prover_note": "Not formalisable. Citation check only.", "new_claim_suggested": None},
 {"claim_id": "C31", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.95, "severity": None,
  "category": None, "defect_location": None, "exact_quote": None,
  "evidence": "The exponent is $\\frac{i(i+1)}2+\\frac{j(j+1)}2+j^2+(n-1)+(i+j)$ with $(n-1)+(i+j)=2(n-1)$ even, so $c_{ij}(-1)^{i+j}i!j!=b_{ij}e$. An exhaustive check over all $n\\le13$ returns True.",
  "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": ["checks/C31_C29_constants.py"],
  "passes": {"restate": "c_ij (-1)^{i+j} i! j! = b_ij e for i+j=n-1", "attack": "all i, j for n<=13", "proof_steps": "OK",
             "hypothesis_ledger": "i+j=n-1 used for the parity", "cross_statement": "b_ij matches (2.11)"},
  "alternate_readings": [], "prover_hint": "prove", "prover_note": "Rewrite n-1+i+j=2(n-1), then Even.neg_one_pow and field_simp.",
  "new_claim_suggested": None},
]
json.dump({"reviews": reviews}, open(os.path.join(AUD, 'audit', 'adversary_adv4.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print("ok", len(reviews))
