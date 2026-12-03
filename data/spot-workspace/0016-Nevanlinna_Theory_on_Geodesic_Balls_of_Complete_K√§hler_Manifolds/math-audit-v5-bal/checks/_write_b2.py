import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
P = open(os.path.join(os.path.dirname(AUD), 'paper.md'), encoding='utf-8').read()


def R(cid, outcome, err, conf, sev, cat, loc, quote, ev, checks, passes, hint, note, alt=None, newc=None):
    if quote:
        assert quote in P, quote
    return {"claim_id": cid, "outcome": outcome, "error_detected": err, "confidence": conf,
            "severity": sev, "category": cat, "defect_location": loc, "exact_quote": quote,
            "evidence": ev, "missing_hypothesis": None, "stated_elsewhere": None,
            "counterexample": None, "checks": checks, "passes": passes,
            "alternate_readings": alt or [], "prover_hint": hint, "prover_note": note,
            "new_claim_suggested": newc}


rv = []
rv.append(R("C09", "NO_DEFECT_FOUND", False, 0.9, None, None, None, None,
 "$L(z)=z$ on $\\mathbb D$: $dz$ has no zeros, periods vanish, $L=0$ iff $z=0$. $D(r)=\\{|z|<r\\}$ for $r<1$ (closure in $\\mathbb D$ is the closed disc, contained in $D(r')$ for $r'>r$) and $D(r)=\\mathbb D$ for $r\\ge1$, so every sequence $r_n\\uparrow\\infty$ satisfies Def. 2.5(ii). $R=\\sup\\{r: C(r)\\neq\\emptyset\\}=1$. Side note (not this claim): Cor. 2.8 speaks of 'positive integers $r_n$' tending to $R^{\\mathscr S}$, impossible when $R=1$ -- a wording slip in Cor. 2.8.",
 [], {"restate": "(D, dz) is a dz-exhausted (hyperbolic) Riemann surface of dz-radius 1 about 0, with z-hat = z.",
      "attack": "r_1<1<=r_2; all r_n>=1; several r_n<1 then beyond 1: (ii) holds in each case.",
      "proof_steps": "no proof; direct check OK",
      "hypothesis_ledger": "Defs 2.3-2.7 all checked",
      "cross_statement": "Consistent with the Def 2.4 example (C(r) empty for r>1). Cor 2.8 'positive integers' wording incompatible with R=1."},
 "prove", "Direct from Defs 2.3-2.7 with L=id; closure taken in D."))

rv.append(R("C10", "NO_DEFECT_FOUND", False, 0.85, None, None, None, None,
 "With the paper's $\\Delta=(2/h)\\partial_z\\partial_{\\bar z}$ and $dV=\\sqrt{-1}h\\,dz\\wedge d\\bar z=2h\\,dx\\,dy$, $\\Delta\\,dV=\\Delta_E\\,dx\\,dy$ (h cancels), so $(1/2\\pi)\\Delta\\log|L|=\\delta_o$ and $g=(1/\\pi)\\log(r/|L|)$ gives $-\\tfrac12\\Delta g=\\delta_o$, $g=0$ on $C(r)$. checks/C10_green_normalisation.py: `Delta g away from o: 0`, `integral of Delta g dV over small disc = -2  => -1/2 * that = 1`. Uniqueness of the Dirichlet Green function needs $D(r)$ relatively compact (implicit I7, supplied by the exhaustion for $r<R$) -- a standard gap, not an error.",
 ["checks/C10_green_normalisation.py"],
 {"restate": "For 0<r<R, g_r(o,x)=(1/pi)log(r/|L(x)|) solves -1/2 Delta g = delta_o on D(r), g=0 on C(r).",
  "attack": "Normalisation constant checked symbolically; independence of h verified.",
  "proof_steps": "(1/2pi)Delta log|L| = delta_o OK; |L|=r on C(r) OK; uniqueness GAP (relative compactness, standard).",
  "hypothesis_ledger": "unique simple zero used; relative compactness implicit (I7).",
  "cross_statement": "Agrees with C53 (C case) and with (5),(7),(8) via pi g_r = log(r/|x-hat|)."},
 "prove", "Conformal invariance of Delta dV plus Delta_E log|z| = 2 pi delta."))

rv.append(R("C11", "NO_DEFECT_FOUND", False, 0.75, None, None, None, None,
 "The statement is correct: by conformal invariance $d\\pi_o^r$ is the pull-back under the univalent $L$ of $d\\theta/2\\pi$ on $|w|=r$, i.e. $|L'|\\,|dz|/(2\\pi r)=\\|\\mathscr S\\|\\,d\\sigma_r/(2\\pi r)$ when $\\|\\cdot\\|$ and $d\\sigma_r$ come from the same metric. checks/C13_normal_sign.py (L=z+0.3z^2, r=0.5) integrates harmonic $u$ against $|\\phi|/(2\\pi r)\\,d\\sigma_E$: `1 1.0 u(0)= 1.0`, `Re e^z 1.0 u(0)= 1.0`, `Im(z^3+2z) 5.0 u(0)= 5`. The proof contains two sign mislabels that cancel (formula stated with the inward normal; the vector actually used, $\\nabla|L|/|\\nabla|L||$, is outward) -- reported on C13. Normalisation caveat: the paper takes 'h(x0)=1' as Euclidean although $dV=\\sqrt{-1}h\\,dz\\wedge d\\bar z$; since $\\|\\mathscr S\\|\\,d\\sigma$ is conformally invariant the result is unaffected provided $\\|\\mathscr S\\|_h$ is the norm of the 1-form in the metric defining $d\\sigma_r$.",
 ["checks/C13_normal_sign.py"],
 {"restate": "d pi_o^r = ||S||_h/(2 pi r) d sigma_r on C(r), 0<r<R.",
  "attack": "Mean-value test on a non-trivial univalent L: exact to 1e-15.",
  "proof_steps": "d pi = -1/2 dg/dn_inward WRONG sign (C13); d pi=(1/2 pi r) d|L|/dn algebra OK; 'inward normal vector' WRONG (it is outward) -- cancels; gradient computation OK (C12); conclusion OK.",
  "hypothesis_ledger": "|L|=r>0 on C(r) used; h(x0)=1 coordinate choice used.",
  "cross_statement": "Consistent with C53 (d theta/2pi for C) and C17."},
 "prove", "Pull back d theta/2pi by the univalent L, or Green's identity with the outward normal."))

rv.append(R("C12", "NO_DEFECT_FOUND", False, 0.9, None, None, None, None,
 "$\\partial_{\\xi_1}|L|=\\mathrm{Re}(\\bar L L')/|L|$, $\\partial_{\\xi_2}|L|=\\mathrm{Re}(\\bar L\\,iL')/|L|=-\\mathrm{Im}(\\phi\\bar L)/|L|$, and $\\bar L^{1/2}/L^{1/2}=\\bar L/|L|$ for principal branches off the negative axis. Gradient length $|\\phi|$. checks/C13_normal_sign.py at 7 points of $C(r)$: `d1-f1`, `d2-f2` and `|grad|-|phi|` all below 8e-11 in absolute value. Then $\\partial|L|/\\partial\\vec n=|\\nabla|L||=|\\phi(x_0)|$ for $\\vec n=\\nabla|L|/|\\nabla|L||$ -- correct, though that $\\vec n$ is the outward normal (see C13).",
 ["checks/C13_normal_sign.py"],
 {"restate": "d|L|/d xi1 = Re[phi Lbar/|L|], d|L|/d xi2 = -Im[phi Lbar/|L|], |grad|L|| = |phi|.",
  "attack": "Numeric differentiation at 7 points incl. near arg L = pi (branch).",
  "proof_steps": "chain rule OK",
  "hypothesis_ledger": "L(x0) != 0 used",
  "cross_statement": "n here is outward, contradicting the 'inward' label (C13)."},
 "prove", "Chain rule on |L| = (L Lbar)^(1/2); read Lbar^(1/2)/L^(1/2) as Lbar/|L|.",
 alt=["Literal branch reading of Lbar^{1/2}/L^{1/2}: with principal branches it equals Lbar/|L| except for L on the negative real axis, where the sign is branch-dependent; the intended reading Lbar/|L| is correct."]))

rv.append(R("C13", "PROOF_DEFECT", True, 0.8, "minor", "Sign/Arithmetic error",
 "harmonic-measure formula before Lemma 2.11 (l. 255-257), repeated in the proof of Lemma 2.12 (l. 281-283) and the 'inward normal vector' at l. 291",
 "where ∂/∂n is the inward normal derivative on C^{𝒮}(r).",
 "With $g_r=(1/\\pi)\\log(r/|\\hat x|)>0$ inside $D(r)$ and $=0$ on $C(r)$, the inward normal derivative of $g_r$ on $C(r)$ is positive, so $-\\tfrac12\\,\\partial g_r/\\partial n_{\\rm in}\\,d\\sigma_r$ is a **negative** measure of total mass $-1$. Green's identity gives $u(o)=\\int_{\\partial D}u\\,(-\\tfrac12\\,\\partial g/\\partial\\nu_{\\rm out})\\,d\\sigma$: the formula holds with the **outward** normal. checks/C13_normal_sign.py: `-1/2 dg/dn_inward=-0.4027 (paper wants +|phi|/(2pi r)=0.4026)` (same sign flip at every sampled point) and `Sign version (inward, -1/2): total mass = -1.0`. Further, l. 291 calls $\\vec n=\\nabla|L|/|\\nabla|L||$ 'an inward normal vector', but $|L|$ increases out of $D(r)=\\{|L|<r\\}$: the script reports `n_points_outward=True` at all points. The two mislabels cancel, so Lemma 2.12's final formula is correct; severity minor. In $\\mathbb C$ with $\\mathscr S=dz$ the paper's formula as written gives $d\\pi_0^r=-d\\theta/2\\pi$, contradicting l. 83.",
 ["checks/C13_normal_sign.py"],
 {"restate": "d pi_o^r = -1/2 dg_r/dn d sigma_r with d/dn the inward normal derivative; and grad|L|/|grad|L|| is an inward normal.",
  "attack": "C, S=dz: -1/2 d/dn_in [(1/pi) log(r/rho)] = -1/(2 pi r) < 0; nontrivial L numerically.",
  "proof_steps": "formula l.255-257 WRONG sign; restated l.281-283 WRONG; l.291 'inward' WRONG (outward); the errors cancel in l.303.",
  "hypothesis_ledger": "-1/2 Delta g = delta_o normalisation used; correct.",
  "cross_statement": "Contradicts d pi_0^r = d theta/2pi (l. 83) and positivity of harmonic measure; Lemma 2.12 survives by cancellation."},
 "refute", "Witness C, S=dz, r=1: -1/2 dg/dn_inward = -1/(2 pi) < 0 while d pi must be a probability measure.",
 alt=["If 'inward' is read as a typo for 'outward' at l. 257, 283 and 291, all three lines are correct; the literal text is wrong in each place."]))

rv.append(R("C17", "NO_DEFECT_FOUND", False, 0.85, None, None, None, None,
 "Substituting Lemma 2.12 ($d\\pi_o^r=\\|\\mathscr S\\|_h d\\sigma_r/(2\\pi r)$) into (6) gives the displayed formula exactly. The text says 'Using Lemma 2.11' -- a mis-cited lemma number (2.11 is the Green function lemma); a reference slip, not a mathematical error. For C, S=dz it reduces to (2).",
 [], {"restate": "m_f(r,a) = (1/2 pi r) int_{C(r)} ||S||_h log(1/||f,a||) d sigma_r.",
      "attack": "C case reduces to classical m(r,a).",
      "proof_steps": "substitution OK; cited lemma number wrong (2.11 for 2.12).",
      "hypothesis_ledger": "none",
      "cross_statement": "Depends on C11 (correct)."},
 "prove", "Direct substitution of Lemma 2.12 into (6)."))

rv.append(R("C51", "NO_DEFECT_FOUND", False, 0.75, None, None, None, None,
 "In the coordinate $w=L$ (so $\\mathscr S=dw$), $\\alpha=\\tfrac{\\sqrt{-1}}2 dw\\wedge d\\bar w$ is the flat metric $|dw|^2$, positive because $\\mathscr S$ has no zeros, and $\\|dw\\|=1$. The exact constant in $\\|\\mathscr S\\|$ depends on the paper's mutually inconsistent normalisations ($dV=\\sqrt{-1}h\\,dz\\wedge d\\bar z$ vs. Kähler form $\\tfrac{\\sqrt{-1}}{\\pi}h\\,dz\\wedge d\\bar z$), but any constant only contributes $O(1)$ to $\\log\\|\\mathscr S\\|_{r,\\sup}$, so the displayed inequality follows from Theorem II either way. For this flat metric $\\mathscr R=-dd^c\\log|\\phi|^2=0$, so $T^{\\mathscr S}(r,\\mathscr R)\\equiv0$ -- keeping the term is harmless.",
 [], {"restate": "With alpha = (sqrt-1/2) S ^ Sbar, ||S|| = 1 and Thm II holds without the log||S||_{r,sup} term.",
      "attack": "normalisation constants; flatness of alpha.",
      "proof_steps": "direct OK",
      "hypothesis_ledger": "needs S zero-free (A2a) for alpha > 0",
      "cross_statement": "Consistent with Thm II (C42)."},
 "prove", "Specialise Thm II; ||S|| is constant so the log term is O(1)."))

rv.append(R("C53", "NO_DEFECT_FOUND", False, 0.9, None, None, None, None,
 "Kernel identity: for $|z|=s<r$, $\\int_1^r\\frac{dt}{t}\\mathbf 1_{s<t}=\\log\\frac{r}{\\max(1,s)}=\\log\\frac rs-\\mathbf 1_{s<1}\\log\\frac1s$, and $\\pi g_r=\\log(r/|z|)$. checks/C53_intparts.py: residual `0` for s in {1/3, 1/2, 3/2, 5/2, 17/5}, r=7/2. $g_r=(1/\\pi)\\log(r/|z|)$ is the Green function of Delta/2 (C10) and $d\\pi_0^r=d\\theta/2\\pi$ is correct (although the paper's l. 257 formula with the inward normal would give $-d\\theta/2\\pi$; see C13).",
 ["checks/C53_intparts.py"],
 {"restate": "int_1^r dt/t int_{D(t)} f*w = pi int_{D(r)} g_r f*w - pi int_{D(1)} g_1 f*w on C.",
  "attack": "pointwise kernel check for s<1 and 1<=s<r.",
  "proof_steps": "Fubini OK",
  "hypothesis_ledger": "r>1 implicit",
  "cross_statement": "agrees with C10 and with the integration-by-parts formula for T_f^S (l. 324)."},
 "prove", "Fubini: int_1^r dt/t 1_{|z|<t} = log(r/max(1,|z|))."))

json.dump({"reviews": rv}, open(os.path.join(AUD, 'audit', 'adversary_b2.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print("ok", len(rv))
