import json, os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(base, '..', 'paper.md'), encoding='utf-8').read()
R = []
R.append(dict(claim_id="C08", outcome="PROOF_DEFECT", error_detected=True, confidence=0.8, severity="critical",
 category="Misapplied result",
 defect_location="Method, l. 51 (recursion paragraph), first sentence",
 exact_quote="the P(α)_L gate execution in Eq. (4) is transversal",
 evidence=("The recursion's fault tolerance is justified by the transversality of Eq. (4). Eq. (4) is false: for Steane's code (the paper's own instance) "
  "a transversal $\\otimes_j P(\\alpha v_j)$ acts as $P(\\alpha)_L$ for all $\\alpha$ iff $v\\cdot x=\\ell+\\theta$ for every ket $x$ of $|\\ell\\rangle_L$ in Eq. (5). "
  "checks/C08_eq4_steane.py: the 16x8 real system has rank A = 8, rank [A|b] = 9 -> NO real v exists. For the paper's Eq. (6) $v=(-1,1,0,0,0,0,1)$ the exponent $v\\cdot x-\\ell$ takes values 0 and 2 on the kets of $|0\\rangle_L$ ((a,b,c)=(0,1,1),(1,0,1) give 2) and 0 and -2 on $|1\\rangle_L$, so Eq. (6) is not a logical gate for generic $\\alpha$ (only for $\\alpha\\in\\pi\\mathbb Z$). "
  "Independently, a transversal $P(\\alpha)_L$ for every $\\alpha$ together with the transversal $H_L$, CNOT$_L$ of Steane-like codes would be a transversal universal set, contradicting Eastin-Knill. "
  "The dependence is load-bearing: (i) the FT verification of $|\\Theta(\\alpha)\\rangle_L$ (l. 17) measures $P(\\alpha)_LX_LP(-\\alpha)_L = e^{-i\\alpha}P(2\\alpha)_LX_L$ (identity checked in checks/C14_teleport.py) controlled on a cat state, which needs a transversal $P(\\alpha)_L$ / $P(2\\alpha)_L$; for $2\\alpha=\\pi/4$ (T) and finer angles no transversal implementation exists on the Steane code. (ii) If Eq. (4) held, the recursion would be unnecessary. "
  "Secondary: the cost 'in O(n) times' ignores the recursion depth $m-1$ (each level is one teleportation plus a possible correction), so the cost is at least $\\Omega(m)$ logical steps, not $O(n)$ independent of $m$. "
  "The statement itself (FT implementability of dyadic phase gates) is true by standard Clifford-hierarchy teleportation with distilled magic states; the paper's argument does not establish it."),
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="Steane code: no real v satisfies Eq. (4); Eq. (6) gives relative phase e^{2iα} on the kets with (a,b,c)=(0,1,1),(1,0,1) of |0>_L.",
 checks=["checks/C08_eq4_steane.py", "checks/C14_teleport.py"],
 passes=dict(restate="For m,l in Z+, l<2^m, P(pi l/2^m)_L can be implemented FT via the teleportation recursion P(pi l/2^m) <= ... <= P(pi l/4), base correction S^l FT; cost O(n).",
  attack="Teleportation recursion with P(2a) correction verified (C14 script). Transversal step Eq.(4) refuted by linear algebra on the Steane code.",
  proof_steps="S FT: OK (cited). Teleportation with P(2a) correction: OK. Magic-state FT verification: WRONG (needs FT P(a)_L, supplied only by false Eq.(4)). Eq.(4) transversal: WRONG. Cost O(n): WRONG/GAP (ignores depth m).",
  hypothesis_ledger="Uses C05 (Eq. 4) and C06 (Eq. 6) as given; both false for generic alpha. FT S cited, fine.",
  cross_statement="If C05 held, P(alpha)_L would be directly transversal and the recursion and Fig. 2 would be pointless; the paper asserts both. Contradicts Eastin-Knill."),
 alternate_readings=["'O(n) times' = O(n) physical gates per recursion level: then total O(mn), still not O(n).",
                     "Reading the FT magic-state preparation as distillation instead of the described cat-state verification would rescue the statement, but that is not the paper's argument."],
 prover_hint="unclear", prover_note="Not formalisable (FT cost model, figures); its formalisable core (Eq. 4/6) is refutable: no real v on the Steane code.",
 new_claim_suggested="Magic-state verification step (l. 17): measuring P(α)_L X_L P(−α)_L requires an FT/transversal P(α)_L (equivalently controlled-P(2α)_L), which is unavailable for 2α=π/4 on Steane-like codes."))
R.append(dict(claim_id="C09", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.9, severity="critical",
 category="Counterexample",
 defect_location="Conclusions, l. 53, third sentence",
 exact_quote="one obtains a computational efficient method to approximate any single qubit gate to an accuracy of ϵ using O(ϵ log[1/ϵ] log log[1/ϵ] ···) gates",
 evidence=("The gate count $O(\\epsilon\\log(1/\\epsilon)\\log\\log(1/\\epsilon)\\cdots)$ tends to 0 as $\\epsilon\\to0$, yet approximating a generic gate needs at least one gate, and by the paper's own cited lower bound (l. 15) $\\Omega(\\log 1/\\epsilon)$ gates. checks/C09_gatecount.py: $\\epsilon L(\\epsilon)$ = 2.6e-1 at $\\epsilon=10^{-2}$, 9.4e-3 at $10^{-4}$, 3.3e-6 at $10^{-8}$ (fewer than one gate). "
  "It also contradicts the Abstract/Introduction count $O(\\log[1/\\epsilon]\\log\\log[1/\\epsilon]\\cdots)$ (C11). "
  "Further, the same paragraph asks for each phase angle 'accurate to ϵ log_2(1/ϵ) log_2 log_2(1/ϵ)' - a tolerance larger than $\\epsilon$ for every $\\epsilon<1/2$ (0.58 vs 0.1 at $\\epsilon=0.1$), so by C01 it does not give operator-norm accuracy $\\epsilon$; it is also inconsistent with the preceding sentence's $\\delta\\le\\epsilon/\\lceil\\log_2(1/\\epsilon)\\rceil$ (2.5e-2 at $\\epsilon=0.1$). Minor: three phase-gate errors add, so each needs $\\epsilon/3$ (constant only)."),
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="eps=1e-4: claimed count eps*log2(1/eps)*log2log2(1/eps)*... ~ 9.4e-3 < 1 gate; the Omega(log 1/eps) lower bound of l. 15 is violated asymptotically.",
 checks=["checks/C09_gatecount.py"],
 passes=dict(restate="Approximating each of three phase angles to delta (or to eps*log*loglog...) and implementing dyadic P via recursion approximates any U in U(2) to eps using O(eps log(1/eps) loglog(1/eps)...) gates.",
  attack="Asymptotics: count -> 0. Angle tolerance eps*L(eps) > eps.",
  proof_steps="Phase-angle tolerance via C01: OK for delta<=eps/3. 'accurate to eps log...': WRONG (multiplied instead of divided). Gate count: WRONG (factor eps; no derivation).",
  hypothesis_ledger="Relies on C01, C08 (defective), C13.",
  cross_statement="Contradicts C11 (Abstract count) and C12 (Omega(log 1/eps) lower bound)."),
 alternate_readings=["Typo reading: the leading 'ϵ' should be absent and the angle accuracy should be ϵ/(log...); under that reading the count equals C11's, which is still not derived anywhere."],
 prover_hint="refute", prover_note="eps*log2(1/eps)*... tends to 0, below the one-gate (and Omega(log 1/eps)) lower bound.",
 new_claim_suggested=None))
R.append(dict(claim_id="C10", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.93, severity="critical",
 category="Counterexample",
 defect_location="Conclusions, l. 53, definition of m",
 exact_quote="where m = ⌈ϵ/ [log_2(1/ϵ) log_2 log_2(1/ϵ)···]⌉",
 evidence=("For every $\\epsilon\\in(0,1/2]$ the first factor $\\log_2(1/\\epsilon)\\ge1$ and each retained factor is $\\ge1$, so the ratio lies in $(0,1/2]$ and $m=1$. The gate set is then $\\{H,P(\\pi\\ell/2):\\ell\\in\\mathbb Z^+,\\ell<2\\}=\\{H,S\\}$, Clifford only, which generates a finite group and cannot approximate a generic phase gate. checks/C10_m_value.py: for eps in {0.5,0.1,0.01,1e-3,1e-6,1e-12}: m=1, grid=[1.5708], worst gap over alpha in (0,2pi) = 4.71 > eps. "
  "Contradicts the preceding sentence, which needs $|\\alpha-\\pi\\ell/2^m|<\\delta$ with $\\delta\\le\\epsilon/\\lceil\\log_2(1/\\epsilon)\\rceil$, forcing $\\pi 2^{-m}\\lesssim 2\\delta$, i.e. $m\\approx\\log_2(\\pi/\\delta)\\to\\infty$. The formula should be of order $\\lceil\\log_2(1/\\delta)\\rceil$."),
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="eps=0.01: m=ceil(0.01/26.3)=1; available phase angles {pi/2}; alpha=pi/4 is at distance pi/4 > 0.01.",
 checks=["checks/C10_m_value.py"],
 passes=dict(restate="For eps in (0,1], the needed phase gates are P(pi l/2^m), 0<l<2^m, with m=ceil(eps/L(eps)), L the iterated-log product; these suffice to approximate any phase to eps.",
  attack="Evaluated m for eps in (0,1/2]: always 1.",
  proof_steps="No proof; formula WRONG.",
  hypothesis_ledger="eps in (0,1] standing; L>=1 holds for eps<=1/2.",
  cross_statement="Inconsistent with the delta-condition in the same paragraph and with recursion depth m in C08."),
 alternate_readings=["If l may be 0 the grid is {0, pi/2}: gap still > eps.",
                     "For eps in (1/2,1] the termination of the log product is unclear, but m stays 1 or 2; the claim fails for all small eps regardless."],
 prover_hint="refute", prover_note="For eps<=1/2 and L>=1, ceil(eps/L)=1; alpha=pi/4 is not within eps of pi/2.",
 new_claim_suggested=None))
R.append(dict(claim_id="C11", outcome="PROOF_DEFECT", error_detected=True, confidence=0.75, severity="critical",
 category="Invalid inference",
 defect_location="Introduction l. 15 (statement) vs. Method l. 51 and Conclusions l. 53 (the only supporting argument)",
 exact_quote="using O(log[1/ε] log log[1/ε] log log log[1/ε] ··· ) gates",
 evidence=("The paper never derives the count $O(\\log(1/\\epsilon)\\log\\log(1/\\epsilon)\\cdots)$. The only place a count is stated in the derivation (Conclusions, C09) gives a different and impossible bound $O(\\epsilon\\log\\cdots)$, and the gate-set index $m$ (C10) evaluates to 1, so the procedure as specified cannot reach accuracy $\\epsilon$. The fault-tolerance part rests on the transversality of Eq. (4) (C05/C08), which fails for the Steane code (checks/C08_eq4_steane.py: no real v exists) and would contradict Eastin-Knill. The origin of the iterated-log factors is not explained (the recursion of l. 51 has depth $m\\approx\\log_2(1/\\delta)$ with O(1) logical gates per level, which would give $O(\\log 1/\\delta)$, not the stated product). "
  "The statement itself is not refuted: FT Clifford+T synthesis with $O(\\log 1/\\epsilon)$ gates is known from the literature; the defect is that the paper's argument does not establish it."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None,
 checks=["checks/C08_eq4_steane.py", "checks/C09_gatecount.py", "checks/C10_m_value.py"],
 passes=dict(restate="For every U in SU(2), eps in (0,1]: an efficient FT procedure approximates U to eps with O(log(1/eps) loglog(1/eps) ...) gates from a finite eps-dependent set.",
  attack="Not refutable as stated (true via known synthesis results); attacked the derivation.",
  proof_steps="Euler decomposition (C13): OK. Phase perturbation (C01): OK. Transversal Eq. (4): WRONG. Recursion FT (C08): depends on WRONG step. Gate count: absent / WRONG (C09 says O(eps...)). Gate set m (C10): WRONG.",
  hypothesis_ledger="eps in (0,1]; Steane-like code; FT S. Uses an unproved (false) transversal P(alpha)_L.",
  cross_statement="Abstract/Intro count vs Conclusions count O(eps log...) inconsistent; m=1 inconsistent with needing fine angles."),
 alternate_readings=["Reading the Conclusions' 'O(ϵ log...)' as a typo for 'O(log...)' removes the inconsistency but leaves the count underived and the FT argument resting on Eq. (4)."],
 prover_hint="unclear", prover_note="Not formalisable (FT cost model); true by external results but unsupported by the paper's proof.",
 new_claim_suggested=None))
R.append(dict(claim_id="C12", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.9, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=("Standard volume-counting bound (Nielsen-Chuang Sec. 4.5): a finite set of $g$ gates yields at most $g^{\\ell}$ words of length $\\le\\ell$ (up to a constant); covering SU(2) (3-dimensional) by $\\epsilon$-balls needs $\\Omega(\\epsilon^{-3})$ balls, so $g^{\\ell}\\ge c\\,\\epsilon^{-3}$, i.e. $\\ell=\\Omega(\\log 1/\\epsilon)$. Correct as cited, for approximating every (generic) SU(2) operator."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="Worst case over U in SU(2) of the minimal word length over a fixed finite set achieving ||U-S||<eps is Omega(log 1/eps).",
  attack="Specific U (e.g. a generator) need length 1; the bound is worst-case, as intended ('a general SU(2) operator').",
  proof_steps="Cited counting argument: OK.",
  hypothesis_ledger="Fixed finite set independent of eps - essential; the paper's own scheme uses an eps-dependent set.",
  cross_statement="Contradicted by C09's O(eps log...) count; that is C09's defect."),
 alternate_readings=["Per-operator reading (every U needs Omega(log 1/eps)) is false for U in the gate set; the worst-case reading is the intended one."],
 prover_hint="prove", prover_note="Counting: g^l words vs Theta(eps^-3) disjoint eps/2-balls in SU(2).", new_claim_suggested=None))
R.append(dict(claim_id="C14", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.6, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=("Teleportation identity verified symbolically (checks/C14_teleport.py): with ancilla $|\\Theta(\\alpha)\\rangle=(|0\\rangle+e^{i\\alpha}|1\\rangle)/\\sqrt2$, CNOT (ancilla control, data target), measuring data: outcome 0 leaves $P(\\alpha)\\psi$; outcome 1 leaves, after X, $P(-\\alpha)\\psi$, and a $P(2\\alpha)$ correction gives $P(\\alpha)\\psi$ - all True. So 'FT if P(2α)_L is FT' is right for the gadget given an FT magic state. "
  "Gap (reported as a finding under C08, new_claim_suggested there): the FT verification of $|\\Theta(\\alpha)\\rangle_L$ measures $P(\\alpha)_LX_LP(-\\alpha)_L=e^{-i\\alpha}P(2\\alpha)_LX_L$ (identity verified), which needs an FT controlled $P(2\\alpha)_L$; for $\\alpha\\le\\pi/8$ this is not transversal on Steane-like codes and the paper supplies it only via the false Eq. (4). Figures 1-2 are images, so the circuits cannot be traced."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C14_teleport.py"],
 passes=dict(restate="Fig.1 prepares |Theta(alpha)>_L FT; Fig.2 teleports P(alpha)_L with a P(2alpha)_L correction; FT if P(2alpha)_L FT.",
  attack="Checked both measurement branches symbolically; correction is P(2alpha) as claimed.",
  proof_steps="Eq.(3) state: OK (definition). Teleportation correctness: OK. FT of gadget given FT P(2alpha)_L: OK. FT verification of the magic state: GAP (needs FT P(alpha)_L).",
  hypothesis_ledger="Assumes FT CNOT_L, X_L, measurement (true for Steane-like codes) and FT P(2alpha)_L (recursive hypothesis).",
  cross_statement="Verification step implicitly depends on C05 (Eq. 4)."),
 alternate_readings=["If Fig. 2 uses CNOT with data as control, the branch phases swap but the correction is still P(2alpha) up to Pauli frame."],
 prover_hint="prove", prover_note="Symbolic 4-dim computation of both measurement branches.",
 new_claim_suggested=None))
for r in R:
    q = r["exact_quote"]
    if q is not None:
        assert q in paper, (r["claim_id"], q)
json.dump({"reviews": R}, open(os.path.join(base, 'audit', 'adversary_B.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("ok", len(R))
