import json, os
AD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(AD, '..', 'paper.md'), encoding='utf-8').read()
q13 = "Henceforth, we assume \\(e > 1\\) and accordingly \\(\\mu > 0\\)."
q14 = "Thus \\(\\mu\\) is an even number \\(2g\\) for some positive integer \\(g\\)."
assert q13 in paper and q14 in paper
CH = ["checks/C12_C16_mu_arith.py"]


def nd(cid, conf, ev, passes, hint, note, alt=None):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False,
            "confidence": conf, "severity": None, "category": None,
            "defect_location": None, "exact_quote": None, "evidence": ev,
            "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None,
            "checks": CH if cid in ("C08", "C12", "C15", "C16") else [],
            "passes": passes, "alternate_readings": alt or [], "prover_hint": hint,
            "prover_note": note, "new_claim_suggested": None}


R = []
R.append(nd("C06", 0.72,
    "Griffiths' theorem as cited: weight-$r$ part $y^r f$, $\\deg f=e(r+1)-(n+1)$, corresponds to pole order $r+1$, hence to $H_0^{n-1-r,r}$; index convention matches Griffiths. **Caveat (cross-statement, not flagged here):** the explicit description at l. 150, $\\phi_C([y^if])=res[(-1)^i i! f\\Omega_x/G^{i+1}]$, is only well defined modulo $F^{n-i}$ and lands in $F^{n-1-i}H_0$, not in $H_0^{n-1-i,i}$ (e.g. $f\\in Jac(G)$, $i\\ge1$: $y^if\\in Jac(S)$ but Griffiths pole reduction gives a generally nonzero residue of lower pole order). So Theorem 2.1 is correct with $\\phi_C$ = Hodge projection $\\circ$ residue (the graded iso onto $Gr_F^{n-1-r}\\cong H_0^{n-1-r,r}$). Theorem 2.3 needs $\\phi_C(y^if)$ pure (the conjugate of an $F^{n-1-i}$ class equals an $F^{i}$ class only if both lie in $H^{i,n-1-i}$), so reviewers of C24/C26/C27 should check that the projected map is used consistently (period matrix $P_X$, Carlson-Griffiths pairing).",
    {"restate": "Iso (A_{c_X}⊗C)/(Jac(S)∩…) ≅ H_0 sending weight r (r≤n−1) onto H_0^{n−1−r,r}.",
     "attack": "Index convention and dimension count (C12 via Euler characteristic) checked. Purity of the literal residue description fails; holds for projected map.",
     "proof_steps": "cited [4]; no proof in paper",
     "hypothesis_ledger": "smoothness ⇒ regular sequence (C05) for Jacobian ring; char 0.",
     "cross_statement": "l.150 residue formula vs 'sends to H_0^{n−1−r,r}': consistent only under the projection reading; passed to C24/C26 reviewers."},
    "unclear", "Citation of Griffiths; not formalisable, treat as axiom with φ_C = projection∘residue.",
    ["φ_C literally the residue map of l.150: then not well defined on the quotient and weight-r image not pure; claim false as literally read.",
     "φ_C = Hodge-graded projection of the residue (standard Griffiths): claim true."]))
R.append(nd("C07", 0.85,
    "$y^rf\\in A_{c_X}$ forces $\\deg f=e(r+1)-(n+1)$. For $r\\ge n$: $\\deg f\\ge (n+1)(e-1)>(n+1)(e-2)$ = socle degree of $k[x]/Jac(G)$ (Hilbert series $((1-t^{e-1})/(1-t))^{n+1}$, using the regular sequence C05), so $f=\\sum a_iG_i$ and $y^rf=\\sum y^{r-1}a_i\\,(yG_i)\\in Jac(S)$; $r\\ge n\\ge1$ makes $y^{r-1}$ legitimate. $e=1$: $G_i$ constants not all 0, $Jac(G)=(1)$, still true.",
    {"restate": "r≥n ⇒ A_{c_X,(r)} ⊂ Jac(S).",
     "attack": "e=1, r=n, n=1 boundaries; all fine.",
     "proof_steps": "degree bound OK (C08); vanishing above socle OK (regular sequence); factor y OK (r≥1)",
     "hypothesis_ledger": "needs smoothness (regular sequence) and n≥1, both standing.",
     "cross_statement": "consistent with Theorem 2.1 (r≤n−1) and C18 socle degree."},
    "prove", "Degree arithmetic (C08) + Milnor algebra zero above (n+1)(e−2) + factor one y."))
R.append(nd("C08", 0.95,
    "$e(r+1)-(n+1)-(n+1)(e-2)\\ge e(n+1)-(n+1)(e-1)=n+1>0$ for $r\\ge n$, $e\\ge0$. Script: `C08 violations: []` over $0\\le e,n\\le 11$, $n\\le r<n+12$.",
    {"restate": "r≥n ⇒ e(r+1)−(n+1) > (n+1)(e−2).",
     "attack": "exhaustive small grid incl. e=0,1, n=0", "proof_steps": "linear arithmetic OK",
     "hypothesis_ledger": "only e≥0, n≥0 needed", "cross_statement": "—"},
    "prove", "nlinarith: difference ≥ n+1 > 0."))
R.append(nd("C12", 0.93,
    "Formula equals the standard $((e-1)^{n+1}+(-1)^{n+1}(e-1))/e$. Script compares with $b_{n-1}$ derived from $\\chi=((1-e)^{n+1}-1)/e+n+1$ minus the primitive correction: `C12 mismatches vs Euler-characteristic formula: []` for $1\\le n,e\\le 8$; spot values cubic curve 2, quartic K3 21, quadric surface 1, quintic threefold 204.",
    {"restate": "dim H^{n−1}_prim = ((e−1)/e)((e−1)^n+(−1)^{n+1}).",
     "attack": "e=1 gives 0; e=2, n even gives 0 (correct: odd-dim quadric); compared with Euler characteristic on 64 cases.",
     "proof_steps": "cited [3, 5.3]", "hypothesis_ledger": "smooth",
     "cross_statement": "its value 0 at e=2, n even contradicts the positivity in C13/C14"},
    "prove", "Matches Euler-characteristic computation; cite as known."))
R.append({"claim_id": "C13", "outcome": "COUNTEREXAMPLE", "error_detected": True, "confidence": 0.9,
    "severity": "minor", "category": "Counterexample", "defect_location": "§2.2, l. 178", "exact_quote": q13,
    "evidence": "By the paper's own formula (l. 175), $e=2$, $n$ even gives $\\mu=\\tfrac12(1^n-1)=0$. Script: `C13 cases e>1 with mu<=0: [(2, 2, 0), (4, 2, 0), (6, 2, 0), (8, 2, 0)]`. Geometrically a smooth conic ($n=2$) is $\\mathbb P^1$ with $H^1=0$; odd-dimensional smooth quadrics have no middle cohomology. So 'e > 1, accordingly μ > 0' is false; correct: $\\mu>0$ iff $e\\ge3$, or $e=2$ and $n$ odd. Harmless for the main theorem (the case is vacuous), but the stated implication is wrong.",
    "missing_hypothesis": "e ≥ 3 or n odd", "stated_elsewhere": None,
    "counterexample": "n=2, e=2 (smooth conic): μ = 0", "checks": CH,
    "passes": {"restate": "∀ n≥1, e>1: μ(n,e)>0.", "attack": "e=2, n even ⇒ μ=0.",
               "proof_steps": "asserted ('accordingly') without proof; WRONG for e=2, n even",
               "hypothesis_ledger": "e>1 insufficient",
               "cross_statement": "contradicted by the C12 formula itself; propagates to C14"},
    "alternate_readings": ["μ ≥ 0 (nonnegativity): true, but not what is written"],
    "prover_hint": "refute", "prover_note": "Witness n=2, e=2: μ = (1/2)(1−1) = 0 (norm_num).",
    "new_claim_suggested": None})
R.append({"claim_id": "C14", "outcome": "COUNTEREXAMPLE", "error_detected": True, "confidence": 0.88,
    "severity": "minor", "category": "Counterexample", "defect_location": "§2.2, l. 180", "exact_quote": q14,
    "evidence": "For $n=2m+2$, $e=2$: $\\mu=0$, so $g=0$, not positive. Script: `C14 n even, e=2: [(2, 0), (4, 0), (6, 0), (8, 0), (10, 0)]`. Evenness is correct: `C14 n even, e>1: mu odd or non-integer: []` (also follows from the nondegenerate skew form). Positivity rests on C13, which fails at $e=2$. Only the degenerate quadric case is affected (everything is vacuous there), hence minor.",
    "missing_hypothesis": "e ≥ 3", "stated_elsewhere": None,
    "counterexample": "m=0 (n=2), e=2: μ=0, g=0", "checks": CH,
    "passes": {"restate": "n=2m+2, e>1 ⇒ ∃ g∈ℕ, g>0, μ=2g.", "attack": "e=2 ⇒ g=0",
               "proof_steps": "skew nondegenerate ⇒ even: OK; positive: from C13, WRONG at e=2",
               "hypothesis_ledger": "e>1 insufficient for positivity",
               "cross_statement": "inherits the C13 defect"},
    "alternate_readings": ["'positive' read as 'nonnegative': true"],
    "prover_hint": "refute", "prover_note": "Witness m=0, e=2: μ=0 so no positive g; the evenness half is provable.",
    "new_claim_suggested": None})
R.append(nd("C15", 0.92,
    "$|I_q|=h_0^{n-1-q,q}$; Hodge symmetry $h_0^{p,q}=h_0^{q,p}$ gives $|I_q|=|I_{2m+1-q}|$; the involution $q\\mapsto 2m+1-q$ on $\\{0..2m+1\\}$ has no fixed point (odd total) and swaps $\\{0..m\\}$ with $\\{m+1..2m+1\\}$, so the first half sums to $\\mu/2=g$. Exhaustive small check: `C15 half-sum holds: True`.",
    {"restate": "h_q=h_{2m+1−q}, Σh_q=2g ⇒ Σ_{q≤m}h_q=g.",
     "attack": "m=0,1,2 exhaustive with h_q ≤ 3; g=0 case fine", "proof_steps": "pairing argument OK",
     "hypothesis_ledger": "Hodge symmetry on the primitive part (true: conjugation preserves primitivity)",
     "cross_statement": "(2.5) missing from OCR; does not affect the count"},
    "prove", "Reindex by q ↦ 2m+1−q (Finset.sum_range_reflect)."))
R.append(nd("C16", 0.95,
    "$ch(y^if)=-ie+\\deg f=c_X$ ⇒ $\\deg f=c_X+ie=e-(n+1)+ie=e(i+1)-(n+1)$; sympy difference `0`. A negative degree simply means $|I_i|=0$.",
    {"restate": "deg f = c_X + ie = e(i+1) − (n+1).",
     "attack": "symbolic identity; i=0 with e<n+1 gives no elements, consistent", "proof_steps": "OK",
     "hypothesis_ledger": "ch(y)=−e, ch(x_i)=1",
     "cross_statement": "consistent with C21 degree e(n−i)−(n+1) for the partner y^{n−1−i}g"},
    "prove", "ring over ℤ."))
json.dump({"reviews": R}, open(os.path.join(AD, "audit", "adversary_adv2.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("ok", len(R))
