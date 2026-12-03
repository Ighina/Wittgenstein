import json, os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(base, "..", "paper.md"), encoding="utf8").read()
q22 = "∪ {z ∈ ℂ² : |z₁| ≤ 2, |z₂| = 1, and Im z₂ ≤ 0}.   (9)"
q24 = "It is not hard to see that similar reasoning holds also for approximately attached discs, and moreover we find that every disc shrinks to the origin. Hence, we have a set X' for which SADH₀(X') = DH(X') and SADH₀(SADH₀(X')) = DH²(X')."
for q in (q22, q24):
    assert q in paper, q
R = []
R.append(dict(claim_id="C22", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.9, severity="minor",
 category="Counterexample", defect_location="Example 3.13, eq. (9) vs eq. (8) (l. 163-171)", exact_quote=q22,
 evidence=r"In (8), $X_2=\{|z_1|=2,|z_2|=1,\operatorname{Im} z_2<0\}$ (strict). Any attached disc has connected boundary image, so it lies in $X_1$ or $X_2$ (they are at distance $\ge 1$ in $z_1$). $|\varphi_2|=1$ on $\partial\mathbb D$ with image in a half circle forces $\varphi_2\equiv c$ (a nonconstant finite Blaschke product is onto the circle). For $X_2$ this gives $\operatorname{Im} c<0$, so the second piece of DH(X) is $\{|z_1|\le2,|z_2|=1,\operatorname{Im} z_2<0\}$, not $\le 0$. Witness: $(1.5,1)$ lies in the RHS of (9) but on no disc attached to X (a disc in $X_1$ has $|\varphi_1|\le1$; a disc in $X_2$ has $\operatorname{Im}\varphi_2<0$). Script output: `((1.5+0j), (1+0j)) in RHS of (9): True  in DH(X): False`; `((2+0j), (-1+0j)) in RHS of (9): True  in DH(X): False`. Either (8) should read $\operatorname{Im} z_2\le 0$ (as the analogue (10) does) or (9) should read $<0$. Downstream conclusions (torus in DH(X), bidisc not in DH(X), bidisc in $DH^2(X)$) survive with the corrected set, hence minor.",
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="z = (1.5, 1) (also (z1, ±1) for any 1 < |z1| <= 2): in RHS of (9), not in DH(X) for X as in (8)",
 checks=["checks/C22_eq9_boundary.py"],
 passes=dict(restate="DH(X) for X = X1 ∪ X2 of (8) equals the union in (9).",
  attack="Boundary slice Im z2 = 0 of the second piece: z2 = ±1, |z1| in (1,2]. Not reachable.",
  proof_steps="connected boundary -> X1 or X2: OK; phi2 constant: OK (Blaschke); 'fills |z1| <= 2': OK but only with Im c < 0; (9) with <= 0: WRONG",
  hypothesis_ledger="Strictness of Im z2 < 0 in (8) is dropped in (9).",
  cross_statement="(10), the X' analogue, uses Im z2 <= 0 in the second piece, consistent with (9) but not (8)."),
 alternate_readings=["If (8) is read with Im z2 <= 0 (as in (10)), (9) is correct; as printed, (8) and (9) disagree on {|z2|=1, z2 real, 1<|z1|<=2}."],
 prover_hint="refute", prover_note="Witness (1.5, 1): every disc attached to X with boundary in X2 has phi2 constant with Im < 0.",
 new_claim_suggested=None))
R.append(dict(claim_id="C23", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.9, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=r"For $|a|,|b|<1$ the disc $\zeta\mapsto(M_a(\zeta),M_b(\zeta))$, $M_c(\zeta)=(\zeta+c)/(1+\bar c\zeta)$, is attached to $\mathbb T^2$ and passes through $(a,b)$ at $\zeta=0$; if $|a|=1$ (or $|b|=1$) use the constant coordinate. Reverse inclusion by the maximum principle. Script: `C23 max ||M|-1| on circle: 1.99e-14`.",
 missing_hypothesis=None, stated_elsewhere="assumptions.md: 𝔻² read as closed bidisc", counterexample=None,
 checks=["checks/C23_C26_checks.py"],
 passes=dict(restate="closed bidisc ⊆ DH(T²) (and equality).", attack="Boundary points |a|=1 and/or |b|=1: constant coordinates handle them; the centre maps to (a,b), so the open/closed-domain reading of 'through' does not matter.",
  proof_steps="No proof given ('routine'); Möbius construction OK.", hypothesis_ledger="none", cross_statement="Consistent with C24 use (T² ⊂ DH(X) -> bidisc ⊂ DH²(X))."),
 alternate_readings=["If 𝔻² meant the open bidisc, DH(T²) = 𝔻² is false (DH(T²) contains T²); the closed reading is intended."],
 prover_hint="prove", prover_note="Möbius maps in each coordinate; constant coordinate when modulus is 1.", new_claim_suggested=None))
R.append(dict(claim_id="C24", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.85, severity="critical",
 category="Counterexample", defect_location="Example 3.13, paragraph after eq. (10) (l. 180)", exact_quote=q24,
 evidence=r"Exactly attached discs have $\varphi_3$ constant, so $DH(X')$ at the slice $z_3=s>0$ requires $|z_2|=s$; in particular $(0,0,1/2)\notin DH(X')$. But approximately attached discs can switch between the two pieces of (10) near the origin, where they meet. Explicit disc: $\varphi_3(\zeta)=\tfrac12(1+\tanh(c\,L(-\zeta^2)))$ with $L(u)=\log\frac{1+u}{1-u}$ (boundary values within $O(c)$ of $[0,1]$, $\varphi_3(\pm1)=0$, $\varphi_3(0)=1/2$); $k=\exp(\tfrac{a}{2}+\tfrac{ia}{\pi}L(\zeta))$, $a=\log 2$, so $|k|=1$ on the upper arc, $2$ on the lower arc, $|k|\le2$ inside; $\varphi=(\zeta k\varphi_3,\ \zeta\varphi_3,\ \varphi_3)$. On the upper arc the boundary is within $O(c)$ of the first piece ($|z_1|\approx|z_2|\approx\operatorname{Re}z_3$, $\operatorname{Im}z_2\ge -O(c)$), on the lower arc within $O(c)$ of the second ($|z_1|\approx2\operatorname{Re}z_3$, $\operatorname{Im}z_2\le O(c)$); continuity at $\zeta=\pm1$ holds because $\varphi_3\to0$ there and $|k|\le 2$. $\varphi(0)=(0,0,1/2)$. Since $X'$ is invariant under $z\mapsto tz$, $t\in[0,1]$, the family $\varphi_t=t\varphi$ has $\varphi_0\equiv0=q$, boundaries in $X'_\varepsilon$, $\|\varphi_t(0)\|=t/2$ strictly increasing. Script output: `c=0.01: max boundary distance to X' = 0.0106`, `c=0.005: max boundary distance to X' = 0.0050; phi(0) = (0,0,0.5)`, `near-switch checks passed; max |k| inside disc = 1.99993`. Hence $(0,0,1/2)\in SADH_0(X')\setminus DH(X')$: the equality $SADH_0(X')=DH(X')$ is false, and the conclusion $SADH_0(SADH_0(X'))\ne SADH_0(X')$, which rests on it, is unsupported ($SADH_0(X')$ already contains points of $DH^2(X')\setminus DH(X')$). The step 'similar reasoning holds also for approximately attached discs' fails because approximate attachment does not force $\varphi_3$ to be (approximately) constant, and the two pieces of $X'$ meet at the origin.",
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="(0,0,1/2) ∈ SADH_0(X') via phi_t = t(ζkφ3, ζφ3, φ3) above, but (0,0,1/2) ∉ DH(X')",
 checks=["checks/C24_sadh_mixing_disc.py"],
 passes=dict(restate="DH(X) ⊉ closed bidisc, DH²(X) ⊇ it; for X' of (10): SADH_0(X') = DH(X'), SADH_0²(X') = DH²(X'), hence SADH_0²(X') ≠ SADH_0(X').",
  attack="Approximate discs whose z3 sweeps a thin neighbourhood of [0,1] and returns near 0 at two boundary points, switching pieces there.",
  proof_steps="DH(X) ⊉ bidisc: OK (|z2|=1 on DH(X)); T² ⊂ DH(X): OK; DH²(X) ⊇ bidisc: OK via C23 + monotonicity; X' connected compact: OK; z3 constant for exact discs: OK; 'similar reasoning for approximately attached discs': WRONG; SADH_0(X') = DH(X'): WRONG (counterexample); final ≠: unsupported.",
  hypothesis_ledger="The reduction to slices needs φ3 constant, which holds only for exactly attached discs.",
  cross_statement="Relies on C22's (9) only for the X part; the C22 defect is independent. Def 3.3 used as stated."),
 alternate_readings=["Reading 'through z' as z ∈ φ1(𝔻) (remark after Def 3.3) changes nothing: the witness is the centre."],
 prover_hint="refute", prover_note="The ℂ² part (DH(X) ⊉ bidisc ⊆ DH²(X)) is provable; refute SADH_0(X') = DH(X') with the explicit disc through (0,0,1/2).",
 new_claim_suggested="Split: (a) DH(X) ⊉ closed bidisc and DH²(X) ⊇ closed bidisc (true); (b) SADH_0(X') = DH(X') (false, witness (0,0,1/2))."))
R.append(dict(claim_id="C25", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.97, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=r"$z_3=e^{\pm i\pi t}=-1$ with $t\in[0,1]$ forces $t=1$, then $|z_1|=1$ (first piece) or $|z_2|=1$ (second), so $(0,0,-1)\notin X$. Script: `solutions t in [0,1] of e^{i pi t} = -1: {1}`. Also $(0,0,-1)$ is in (12) at $t=1,\zeta=0$.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C23_C26_checks.py"],
 passes=dict(restate="(0,0,-1) ∉ X of (11).", attack="none possible", proof_steps="trivial computation OK", hypothesis_ledger="none", cross_statement="consistent with (12)."),
 alternate_readings=[], prover_hint="prove", prover_note="cos(πt) = -1 on [0,1] iff t = 1; then the norm of z1 (or z2) is 1.", new_claim_suggested=None))
R.append(dict(claim_id="C26", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.95, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=r"$\varphi_t(0)=(0,0,e^{\pm i\pi t})$, $\|\varphi_t(0)-q\|=|e^{i\pi t}-1|=2\sin(\pi t/2)$, derivative $\pi\cos(\pi t/2)>0$ on $[0,1)$, so strictly increasing on $[0,1]$; $\varphi_0\equiv q$; boundaries exactly in X; family continuous in t. Points of (12) with $t<1$ are reached by the reparametrised family $s\mapsto\varphi_{st}$.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C23_C26_checks.py"],
 passes=dict(restate="the two families satisfy Def 3.3 with q=(0,0,1).", attack="t near 1: sin(πt/2) still strictly increasing up to t=1.", proof_steps="OK", hypothesis_ledger="all conditions of (4) checked", cross_statement="consistent with Def 3.3."),
 alternate_readings=[], prover_hint="prove", prover_note="|exp(iπt)-1| = 2 sin(πt/2), strictly monotone on [0,1].", new_claim_suggested=None))
R.append(dict(claim_id="C27", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=r"Each piece of (11) is a cone over a circle collapsing to q at t=0 (a closed disc); the pieces meet only at q (z1=z2=0 forces t=0), so X is contractible. |z3|=1 on X, so a thin simply connected neighbourhood avoids z3=0 and carries a branch of √z3 with value 1 near q. On piece 1 the branch equals $e^{i\pi t/2}$ on the circle of parameter t, on piece 2 $e^{-i\pi t/2}$. If F were CR_H on SADH_q(X) ⊇ (12) extending it, then on each disc slice F is holomorphic in ζ with constant boundary values, so $F(0,0,e^{i\pi t})=e^{i\pi t/2}$ and $F(0,0,e^{-i\pi t})=e^{-i\pi t/2}$; at t=1 both are values at (0,0,-1): i ≠ -i. The argument is sound (it does not even need the Kontinuitätssatz).",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="A branch of √z3 near X is in CR_H(X) but has no CR_H extension to SADH_q(X).", attack="Simple connectivity of X: pieces are discs meeting at one point - OK; thickening avoiding z3=0 - OK since |z3|=1 on X.",
  proof_steps="branch exists: OK (GAP: existence of a simply connected thickening is asserted, standard for this semi-algebraic set); continuation values i vs -i: OK; contradiction: OK",
  hypothesis_ledger="CR_H on a set per Remark 2.2: local holomorphic extensions; used to make F holomorphic on disc slices.",
  cross_statement="uses C25, C26, both sound."),
 alternate_readings=["'cannot extend to CR_H on SADH_q(X)' vs 'to a holomorphic function on a neighbourhood of SADH_q(X)': the obstruction holds under both."],
 prover_hint="unclear", prover_note="Monodromy of √ around 0: values i and -i at (0,0,-1) from the two disc families; analytic continuation is not in Mathlib.", new_claim_suggested=None))
json.dump({"reviews": R}, open(os.path.join(base, "audit", "adversary_D.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("ok")
