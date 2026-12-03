import json, os
A = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = open(os.path.join(A, "paper.md"), encoding="utf8").read()
q21 = r"\mathbb{E}_o[u(X_{\tau_D})] - u(o) = \frac{1}{2} \mathbb{E}_o\left[\int_0^{\tau_D} \Delta u(X_t)\, dt\right]"
assert q21 in P


def nd(cid, conf, ev, checks, passes, hint, note, alt=None):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": conf,
            "severity": None, "category": None, "defect_location": None, "exact_quote": None,
            "evidence": ev, "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None,
            "checks": checks, "passes": passes, "alternate_readings": alt or [], "prover_hint": hint,
            "prover_note": note, "new_claim_suggested": None}


coef = "checks/C15_C16_C19_C20_coeffs.py"
R = []
R.append(nd("C14", 0.95,
    "Fubini kernel: for $s=|\\hat x|<r$, $\\int_{r_0}^r t^{-1}\\mathbf 1[s<t]dt=\\log(r/\\max(s,r_0))=\\log(r/s)-\\log(r_0/s)\\mathbf 1[s<r_0]$. Script: `kernel mismatches: 0` over 2000 random $(r_0,r,s)$ incl. $s\\ge r$. Boundary terms correct (the $r_0$ term arises because $T$ starts at $r_0$). 'Integration by part' is really Fubini/Tonelli; $f^*\\omega_{FS}\\ge0$ so Tonelli applies.",
    ["checks/C14_kernel.py"],
    {"restate": "For a positive (1,1)-form w and 0<r0<r: int_{r0}^r dt/t int_{D(t)} w = int_{D(r)} log(r/|x|) w - int_{D(r0)} log(r0/|x|) w",
     "attack": "cases s<r0, r0<=s<r, s>=r; random numerics; no failure",
     "proof_steps": "Tonelli OK; kernel OK",
     "hypothesis_ledger": "0<r0<r; w>=0 (true for f*omega_FS)",
     "cross_statement": "same kernel reused in C18, C20 - consistent"},
    "prove", "Tonelli + piecewise kernel identity log(r/max(s,r0)) = log(r/s) - 1[s<r0] log(r0/s)."))
R.append(nd("C15", 0.95,
    "Coefficient of $dz\\wedge d\\bar z$: $dd^cu=\\frac{i}{2\\pi}u_{z\\bar z}$; $\\frac1{4\\pi}\\Delta u\\,dV=\\frac1{4\\pi}\\frac2h u_{z\\bar z}\\cdot ih=\\frac{i}{2\\pi}u_{z\\bar z}$. Sympy: `C15 ddc - (1/4pi) Lap dV: 0`. The conventions are mutually consistent: $dV=ih\\,dz\\wedge d\\bar z=2h\\,dx\\wedge dy$ is the area form of the metric $2h|dz|^2$, whose Laplace-Beltrami operator is $\\Delta_E/(2h)=\\frac2h\\partial_z\\partial_{\\bar z}$ (`C15 Delta consistency: 0`).",
    [coef],
    {"restate": "dd^c u = (1/4pi) Delta u dV with the stated local formulas",
     "attack": "factor 2 / pi checks; metric consistency of dV and Delta",
     "proof_steps": "coefficient comparison OK",
     "hypothesis_ledger": "h>0",
     "cross_statement": "consistent with Lemma 2.11 Green normalisation (Green mass = 1)"},
    "prove", "Coefficient identity (I/(2pi))*a = (1/(4pi))*(2/h)*a*(I*h) for h != 0; field_simp; ring."))
R.append(nd("C16", 0.93,
    "$\\log\\frac r{|\\hat x|}dd^cu=\\pi g_r\\cdot\\frac1{4\\pi}\\Delta u\\,dV=\\frac14g_r\\Delta u\\,dV$ (sympy `C16: 0`). Also verified that Lemma 2.11's $g_r=\\frac1\\pi\\log\\frac r{|\\hat x|}$ is the Green function of $\\frac12\\Delta$ under these conventions: $\\int\\Delta g\\,dV=\\int\\Delta_E g\\,dxdy=-2$, so $-\\frac12\\Delta g$ has mass 1 (script: `Green mass ... = 1`). With C14 and C15, (5) follows. $\\Delta\\log\\|f\\|^2$ is smooth because $f_0,f_1$ have no common zeros.",
    [coef],
    {"restate": "(5): T_f(r) = 1/4 int_{D(r)} g_r Delta log||f||^2 dV - 1/4 int_{D(r0)} g_{r0} Delta log||f||^2 dV",
     "attack": "coefficient 1/4 recomputed; Green normalisation recomputed",
     "proof_steps": "C14 OK, C15 OK, substitution OK",
     "hypothesis_ledger": "reduced representation f=[f0:f1] (exists on a noncompact Riemann surface)",
     "cross_statement": "C10 (Lemma 2.11) normalisation consistent with the Delta/2 convention"},
    "prove", "Coefficient identity log(r/s)*(1/(4pi))*X = (1/4)*((1/pi)*log(r/s))*X; field_simp; ring."))
R.append(nd("C18", 0.9,
    "Poincare-Lelong: $dd^c[\\log|\\langle f;a\\rangle|^2]=\\sum\\mathrm{ord}_p\\,\\delta_p$ over the zeros of $a_0f_1-a_1f_0$, which are exactly the $a$-points of $f$ (the poles when $a=[0:1]$). So $\\int_{D(t)}dd^c[\\cdot]=n_f(t,a)$ for a.e. $t$. (7) then follows from the C14 kernel and the C15/C16 coefficients applied distributionally, with the same 1/4. No coefficient issue.",
    [coef],
    {"restate": "N_f(r,a) = int_{r0}^r dt/t int_{D(t)} dd^c[log|<f;a>|^2], and (7)",
     "attack": "a = infinity; zero at o (harmless since N starts at r0); multiplicities",
     "proof_steps": "P-L OK (cited); Fubini kernel OK; coefficient OK",
     "hypothesis_ledger": "f !== a needed so <f;a> !== 0 - stated at l.356",
     "cross_statement": "consistent with (5) and with the Dynkin normalisation"},
    "unclear", "Not formalisable (currents); only the coefficient part reduces to the C16 identity."))
R.append(nd("C19", 0.95,
    "$2\\mathcal R=-\\frac{i}{\\pi}(\\log h)_{z\\bar z}$ and $K\\alpha=-\\frac1h(\\log h)_{z\\bar z}\\cdot\\frac i\\pi h$ agree (sympy `C19 2R-K alpha: 0`). Also $K=-\\frac12\\Delta\\log h=-\\frac1h\\partial\\bar\\partial\\log h$ is the true Gauss curvature of the metric $2h|dz|^2$ implied by $dV$ (`K equals true Gauss curv: 0`).",
    [coef],
    {"restate": "R = -dd^c log h, alpha = (i/pi) h dz^dzbar, K = -(1/h)(log h)_{z zbar}  =>  2R = K alpha",
     "attack": "factor 2, pi, sign",
     "proof_steps": "coefficient comparison OK",
     "hypothesis_ledger": "h>0",
     "cross_statement": "alpha = dV/pi, consistent with C15's dV"},
    "prove", "Coefficient identity 2*(-(I/(2pi))*b) = (-b/h)*((I/pi)*h) for h != 0; field_simp; ring."))
R.append(nd("C20", 0.93,
    "$\\mathcal R=\\frac K2\\alpha=\\frac{K}{2\\pi}dV$, so $\\log\\frac r{|\\hat x|}\\mathcal R=\\pi g_r\\frac K{2\\pi}dV=\\frac12g_rK\\,dV$ (sympy `C20: 0`). With the C14 kernel, (8) follows with coefficient 1/2.",
    [coef],
    {"restate": "(8) with coefficient 1/2",
     "attack": "coefficient recomputed",
     "proof_steps": "C14 for the signed smooth form R (integrable on relatively compact D(r)) OK; C19 OK",
     "hypothesis_ledger": "D(r) relatively compact (I7), so the integrals are finite",
     "cross_statement": "consistent with C16 normalisation"},
    "prove", "Coefficient identity log(r/s)*(K/2)*((I/pi)h) = (1/2)*((1/pi)log(r/s))*K*(I h); ring."))
R.append({
    "claim_id": "C21", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.7,
    "severity": "minor", "category": "Misapplied result",
    "defect_location": "proof of Lemma 3.1, the probabilistic Dynkin formula display and the occupation-time identity after it (l. ~428-436)",
    "exact_quote": q21,
    "evidence": "The Lemma's *statement* is true: it is the Green-Jensen formula, with $\\Delta u$ read as a distribution. The proof, however, does not cover the case the Lemma is stated for, $u$ with polar singularities. Theorem 3.2 uses exactly that case: $u=\\log\\|f,a\\|^{-1}$ is singular at the $a$-points. Ito's formula ([4], p. 6) needs $u\\in C^2$. Planar Brownian motion a.s. never hits a polar set, so $\\int_0^{\\tau_D}\\Delta u(X_t)dt$ sees only the pointwise part of $\\Delta u$ and misses its point masses.\n\nWitness: $M=\\mathbb C$ with the flat metric, $D$ the unit disc, $o=0$, and $u=\\log|z-c|$ with $0<|c|<1$. Then $u$ is $C^2$ off the polar set $\\{c\\}$, and $u(o)=\\log|c|$ is finite. Pointwise $\\Delta u=0$ off $c$, so the right side of the displayed 'probabilistic Dynkin formula' is $0$. Its left side is $\\frac1{2\\pi}\\int\\log|e^{i\\theta}-c|d\\theta-\\log|c|=-\\log|c|>0$, because $u(X_t)$ is a strict local martingale. The Lemma's distributional statement does hold: $\\frac12\\langle g_D,2\\pi\\delta_c\\rangle=\\log(1/|c|)$.\n\nScript output:\n```\nc=0.5:        LHS=0.69314718056  distributional RHS=0.69314718056  pointwise (Ito) RHS=0\nc=0.3+0.4i:   LHS=0.69314718056  distributional RHS=0.69314718056  pointwise (Ito) RHS=0\nc=-0.9+0.1i:  LHS=0.099225468972 distributional RHS=0.0992254693619 pointwise (Ito) RHS=0\n```\nSo the proof's 'probabilistic Dynkin formula' step is false as written for singular $u$. The next identity, $\\mathbb E_o\\int_0^{\\tau_D}\\Delta u(X_t)dt=\\int_D g_D\\Delta u\\,dV$ with distributional $\\Delta u$, also fails, since its left side cannot see delta masses. The two errors cancel only if the expectation is reinterpreted as the Green potential of the distribution, and that is the content of the Lemma itself.\n\nRepair: Green's identity with small discs excised around the singularities (Green-Jensen; Remark 3.3 points to it), or the generalized Dynkin formula for delta-subharmonic functions. Severity is minor because the Lemma and Theorem 3.2 survive.\n\nSecondary remark, outside this batch (l. 255 / Lemma 2.12): $d\\pi_o^r=-\\frac12\\partial g_r/\\partial n\\,d\\sigma_r$ with $\\partial/\\partial n$ the *inward* normal is a negative measure, because $g_r$ increases inward. The Lemma 2.12 proof then actually uses the outward normal $\\nabla|L|/|\\nabla|L||$. This is a sign-convention slip.",
    "missing_hypothesis": None,
    "stated_elsewhere": "Remark 3.3 offers the Green-Jensen route as an alternative",
    "counterexample": "M=C flat, D=unit disc, o=0, u=log|z-1/2|: probabilistic-Dynkin LHS = log 2, pointwise (Ito) RHS = 0",
    "checks": ["checks/C21_singular_u.py"],
    "passes": {
        "restate": "u C^2 off a polar set, implicitly u in L^1_loc (so Delta u is a distribution), D relatively compact with piecewise smooth boundary, u(o) finite  =>  int_{dD} u dpi - u(o) = 1/2 <Delta u, g_D>",
        "attack": "statement survives under the distributional reading; ill-posed for u not in L^1_loc (e.g. |z-c|^-3), which 'understood as a distribution' implicitly excludes",
        "proof_steps": "Ito/Dynkin for C^2 u: OK | applied to u with polar singularities: WRONG (witness) | occupation-density identity with distributional Delta u: WRONG | harmonic measure = exit distribution: OK",
        "hypothesis_ledger": "'polar set' is used only to make the singular set invisible to BM, which is exactly why the pointwise formula loses the singular mass; u(o) finite used; u in L^1_loc unstated but needed",
        "cross_statement": "Thm 3.2 uses Lemma 3.1 with singular u (the defective case); the dpi sign convention at l.255 is inconsistent (out of batch)"},
    "alternate_readings": ["If E_o int Delta u(X_t) dt is *defined* as the Green potential int g_D Delta u of the distribution, both displays hold, but then the first display is the Lemma itself rather than what Ito's formula gives"],
    "prover_hint": "unclear",
    "prover_note": "The statement is true (Green-Jensen) but not formalisable here; a correct proof uses Green's identity with excised discs, not Ito.",
    "new_claim_suggested": None})
R.append(nd("C22", 0.8,
    "Apply Dynkin on $D(r)$ to $u=\\log\\|f,a\\|^{-1}=\\frac12\\log\\|f\\|^2+\\log\\|a\\|-\\frac12\\log|\\langle f;a\\rangle|^2$. Then $\\int u\\,d\\pi_r=m(r,a)$, and $\\frac12\\int g_r\\Delta u=\\frac14\\int g_r\\Delta\\log\\|f\\|^2-\\frac14\\int g_r\\Delta\\log|\\langle f;a\\rangle|^2=(T(r)+c_1)-(N(r)+c_2)$ by (5),(7), where $c_1,c_2$ are the $r_0$-terms. Hence $T=m+N+u(o)+c_2-c_1$, which is $O(1)$ (constant in $r$, depending on $r_0,a,f$), and the coefficients match.\n\nGAP: Lemma 3.1 needs $u(o)\\neq\\infty$, i.e. $f(o)\\neq a$, and the one-line proof does not treat $f(o)=a$. The standard fix: apply Dynkin to $v=u+k\\log|\\hat x|$, where $k$ is the multiplicity at $o$. Then $v(o)$ is finite, $\\Delta v$ has no mass at $o$, and $\\int\\log|\\hat x|d\\pi_r=\\log r$. The term $k\\log(r/r_0)$ that $N(r,a)$ (counted from $r_0$) assigns to $o$ absorbs the difference. So the theorem is true as stated for every $f\\not\\equiv a$.\n\nThe proof also inherits C21's Ito issue; the Green-Jensen route of Remark 3.3 avoids it. Typo: l. 376 says 'Using Lemma 2.11' for the formula for $m$; it should cite Lemma 2.12.",
    [],
    {"restate": "f !== a  =>  T_f(r) = m_f(r,a) + N_f(r,a) + O(1) for r0<r<R",
     "attack": "f(o)=a (u(o)=infinity); a=infinity; coefficient bookkeeping 1/2 vs 1/4 - all survive",
     "proof_steps": "Dynkin applicability: GAP when f(o)=a (fillable) | identification with (5)-(7): OK | O(1) constant: OK",
     "hypothesis_ledger": "f !== a used so <f;a> !== 0; f(o) != a used implicitly, removable",
     "cross_statement": "relies on C21 (true statement, defective proof); (5) and (7) consistent"},
    "unclear", "Not formalisable here; informally true via Green-Jensen on D(r), removing the zero at o with k*log|x|."))
for x in R:
    if x["exact_quote"]:
        assert x["exact_quote"] in P
out = os.path.join(A, "math-audit-v5-bal", "audit", "adversary_b3.json")
json.dump({"reviews": R}, open(out, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("ok", out)
